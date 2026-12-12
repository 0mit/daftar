#!/usr/bin/env python3
"""session — open, list and close daftar sessions that can run SIDE BY SIDE on one host.

THE PROBLEM THIS SOLVES, stated because the fix looks like bureaucracy until you have hit it. Two
sessions working one clone share one git INDEX. `git add -A` from either stages the other's
half-finished edits, and the gate reads the STAGED blobs — so session A can be refused for session B's
mistake, or worse, commit B's unfinished bean under A's message with A's journal entry attached. Nothing
in the ledger's own rules catches that: both writes are individually legal.

A git WORKTREE gives each session its own working copy and its OWN INDEX while sharing one object store.
So the sessions cannot stage over each other, and they can still see and merge one another's branches
without a network round trip — which is the "sync / pass ability between sessions" half of the ask.

Hooks are shared from the common git directory, so the gate installed by bin/install.sh applies in every
worktree automatically. That is checked by `open`, not assumed: a session running without the gate is
worse than no session, and this tool refuses to create one.

    python3 bin/session.py open  <slug> --purpose "..."   # branch + worktree + session bean
    python3 bin/session.py list                           # what is open, where, and how far along
    python3 bin/session.py close <slug>                   # gate, merge back, retire the worktree

IN A GARDEN OF THE CORE (v1 part 5) the session bean is written in statements, and an agent's acts are `by` it: the
bean the session ran in, whose start and stop hold the act's moment (MODEL.md). `open` writes it with the
moment it was opened, read from the clock (`open`), its owner (`own`), the machine it runs on (`be`, as habitat), and
the act that made it (`make`, `at: now`, which the session's first save writes); its working copy and branch stay in
`details`. `close` writes when it was present, from that opening to the clock's reading as it closes (`be`, as
presence, derived from the opening), saves that in the session's own copy, and then merges the session back as a merge
in a garden of the core is committed: `git merge --no-commit`, then bin/save.py, its entry naming every bean the merge
brings (MERGE.md §5). (`bin/session.py`, today's name, runs this too until v1's part 13.)
"""
import argparse
import datetime
import json
import os
import re
import shlex
import subprocess
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import parse as dmparse

def _main_working_copy():
    """The MAIN working copy, never whichever one this script happens to be sitting in.

    ROOT used to be derived from `__file__`, which is wrong the moment somebody runs
    `python3 bin/session.py close <slug>` from inside the session worktree — the natural thing to do,
    since that is where they have been working. Every git call then operated on the WORKTREE: the merge
    became the branch merging into itself ("already up to date", exit 0, nothing merged), and
    `worktree remove` deleted the caller's own current directory out from under them. Recovered by
    merging by hand; the branch had the commit, so nothing was lost but the trust.
    `git worktree list` names the main copy first, always, whichever copy asks.
    """
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    out = subprocess.run(('git', 'worktree', 'list', '--porcelain'),
                         cwd=here, capture_output=True, text=True, encoding='utf-8')
    for line in out.stdout.splitlines():
        if line.startswith('worktree '):
            return line[len('worktree '):]
    return here


ROOT = _main_working_copy()
SESSIONS_DIR = os.path.abspath(os.path.join(ROOT, os.pardir, 'daftar-sessions'))
SLUG = re.compile(r'^[a-z0-9]+(-[a-z0-9]+)*$')
# EVERY COMMAND PRINTED HERE RUNS AS PRINTED in a Unix shell, cmd.exe and Windows PowerShell 5.1 alike: one command a
# line, never joined by `&&`, which 5.1 cannot parse; `git -C <copy>` rather than `cd` first; `python` on Windows, where
# `python3` may be the Store's alias; and a path quoted where it holds a space.
PY = 'python' if os.name == 'nt' else 'python3'


def shown(path):
    """A path as all three shells take it: bare where it is plain, else double-quoted (read alike by each for a path
    holding no `"`, `$`, `%` or backquote), else in the quoting of the shell this runs under."""
    s = str(path)
    if re.fullmatch(r'[\w./\\:-]+', s) and not s.startswith('-'):
        return s
    if not re.search(r'["$%`]', s):
        return f'"{s}"'
    return "'" + s.replace("'", "''") + "'" if os.name == 'nt' else shlex.quote(s)


def git(*args, cwd=ROOT, check=True):
    """BOTH STREAMS ON FAILURE. This reported `r.stderr` alone, and git writes `CONFLICT (content):
    ...` to STDOUT — so the one failure this tool can actually cause printed
    `git merge --no-ff session/beta -m close session beta failed:` and then NOTHING. An operator was
    told a command failed and not one word about what, where, or that their main working copy was now
    sitting mid-merge. Measured 2026-08-08 in a sandbox; the empty line is the whole reason `close`
    was undiagnosable."""
    r = subprocess.run(('git',) + args, cwd=cwd, capture_output=True, text=True, encoding='utf-8')
    if check and r.returncode:
        detail = '\n'.join(s.strip() for s in (r.stdout, r.stderr) if s.strip())
        sys.exit(f"git {' '.join(args)} failed:\n{detail or '(git said nothing on either stream)'}")
    return r.stdout.strip()


def worktrees():
    """Every worktree this repository has, as {path: branch}."""
    out, cur = {}, None
    for line in git('worktree', 'list', '--porcelain').splitlines():
        if line.startswith('worktree '):
            cur = line[len('worktree '):]
        elif line.startswith('branch ') and cur:
            out[cur] = line[len('branch refs/heads/'):]
    return out


def gate_is_installed():
    """The gate is a shared hook, but SHARED IS NOT INSTALLED — a fresh clone has no .git/hooks content
    at all, which is exactly why bin/hooks/pre-commit is versioned. Checked rather than believed."""
    common = git('rev-parse', '--git-common-dir')
    if not os.path.isabs(common):
        common = os.path.join(ROOT, common)
    return os.path.exists(os.path.join(common, 'hooks', 'pre-commit'))


def runs_core(root=None):
    """True where the garden runs the core: GARDEN.md's `extends` read by bin/check.py, the one reader of the pin."""
    import check
    return check.runs_core(check.pin(root or ROOT))


def _bean_genos(bean):
    """The kind of beans/<bean>.md in the main copy — its `kind` in statements, its `genos` in today's words — or None
    when there is no such bean."""
    path = os.path.join(ROOT, 'beans', f'{bean}.md')
    if not os.path.isfile(path):
        return None
    fm = dmparse.loads(dmparse.read(path)[0] or '') or {}
    return fm.get('kind' if runs_core() else 'genos') if isinstance(fm, dict) else None


def resolve_edge(flag, name, want_genos=None):
    """Which bean the session bean names as its `host` or its `owner`: the flag, else this clone's
    `git config daftar.<name>`, else a refusal.

    NO DEFAULT, AND NO GUESS. This template once wrote one operator and one machine into every session bean, which was
    right for one clone of one garden and five dangling-ref errors in every other: a germinated garden
    opened its first session already red. The host is a fact about the MACHINE this clone lives on, so it
    is kept in the clone's own git config, set once per clone, and never in text every clone shares."""
    value = flag or git('config', '--get', f'daftar.{name}', check=False)
    if not value:
        sys.exit(f"REFUSING: the session bean needs a {name} and none is known. Pass --{name} <bean>, or set it\n"
                 f"once for this clone: git config daftar.{name} <bean>")
    genos = _bean_genos(value)
    if genos is None:
        sys.exit(f"REFUSING: {name} '{value}' has no bean in beans/ — the session bean would open with a dangling "
                 f"ref. Name an existing bean, or write that one first.")
    if want_genos and genos not in (want_genos if isinstance(want_genos, tuple) else (want_genos,)):
        sys.exit(f"REFUSING: {name} '{value}' is a {genos}, not a {' or '.join(want_genos) if isinstance(want_genos, tuple) else want_genos}.")
    return value


def cmd_open(a):
    if not SLUG.match(a.slug):
        sys.exit(f"'{a.slug}' is not kebab-case. A session is named for its PURPOSE — "
                 "'split-api-for-multi-version-support', not a date and a host.")
    if not gate_is_installed():
        sys.exit(f"REFUSING: no pre-commit hook in the shared git dir. Run `{PY} bin/install.py` first — "
                 "a session that can commit past the gate is worse than no session.")
    branch = f'session/{a.slug}'
    path = os.path.join(SESSIONS_DIR, a.slug)
    if branch in worktrees().values():
        sys.exit(f"REFUSING: {branch} is already checked out. `list` shows where.")
    if os.path.exists(path):
        sys.exit(f"REFUSING: {path} already exists — it is another session's copy or its leftovers.")
    dirty = git('status', '--porcelain')
    if dirty:
        sys.exit("REFUSING: the main working copy has uncommitted changes.\n"
                 f"{dirty}\n"
                 "A worktree branches from HEAD, so the new session would start WITHOUT them and its first\n"
                 "commit would silently revert nothing while missing everything. Found the hard way: the\n"
                 "first session this tool opened branched past an unstaged vocabulary change and wrote a\n"
                 "bean using a term its own copy of the law did not yet have. Commit or stash, then open.")
    host = resolve_edge(a.host, 'host', want_genos=('host', 'virtual-host'))      # before anything is created
    owner = resolve_edge(a.owner, 'owner')
    os.makedirs(SESSIONS_DIR, exist_ok=True)
    git('worktree', 'add', '-b', branch, path)
    bean = os.path.join(path, 'beans', f'session-{a.slug}.md')
    through, comes = harness() if runs_core() else (None, False)
    if not os.path.exists(bean):
        with open(bean, 'w', encoding='utf-8', newline='\n') as f:       # LF on every platform: a bean is one text
            f.write(_bean_statements(a.slug, a.purpose, owner, host, through if comes else None) if runs_core()
                    else _bean_template(a.slug, a.purpose, owner, host))
    claimed = claim(a.slug)
    print(f"opened  {branch}\n"
          f"  at    {path}\n"
          + (f"  agent the {', '.join(claimed)} session that opened it works in it: its door reads its writes against "
             f"this worktree (the guard own-worktree)\n" if claimed else "") +
          f"  bean  beans/session-{a.slug}.md (skeleton — "
          + ("fill its summary and body, and save it with your first entry, which names it" if runs_core()
             else "fill `owns.opened_with` before working") + ")\n"
          + (f"  signs as {through}, whose own coming its bean does not say: the session does not come through it, "
             f"and a hub reports its headings (V.1) until the gardener says how {through} came (`come: {{ by: self, "
             f"through: [<who set it up>] }}` on its bean)\n" if runs_core() and through and not comes else '') +
          f"  gate  shared hook confirmed present\n\n"
          f"  cd {shown(path)}\n"
          f"  {PY} bin/check.py")


def claim(slug, release=False):
    """The harness sessions this session is the work of, as bin/hook.py records them for its door: the one whose
    command opens it (its id in the environment the harness gives its commands), recorded; on close, released.
    [harness]: those recorded. A door that cannot be read records nothing, and says so."""
    try:
        import hook
        return hook.claim(ROOT, slug, release=release)
    except Exception as e:      # noqa: BLE001 — the session opens or closes whether or not its door can be told
        print(f"  agent not recorded for the door ({type(e).__name__}: {e})", file=sys.stderr)
        return []


def harness(root=ROOT):
    """THE BEING THIS CLONE SIGNS AS (V.1): the bean that names, by `ssh`, the key this clone signs its commits with
    (`user.signingkey`, `gpg.format` ssh) — an agents' harness, whose key signs every agent's commit here; None where
    the clone signs with no SSH key, or no bean names it, or it is the gardener's own. A hub reads each heading against
    the key (bin/hub.py `reported`): a session's heading passes where its bean comes through that being — which rule
    `life` takes only where the harness's own coming is said (a made being comes through hands, or through a tool
    whose own coming goes on): (the harness, whether its bean says its own `come`)."""
    if git('config', 'gpg.format', check=False) != 'ssh':
        return None, False
    k = git('config', 'user.signingkey', check=False)
    k = os.path.expanduser(k[5:] if k.startswith('file:') else k) if k and not k.startswith('key::') else None
    pub = k if k and k.endswith('.pub') else (k + '.pub' if k and os.path.isfile(k + '.pub') else k)
    if not pub or not os.path.isfile(pub):
        return None, False
    r = subprocess.run(['ssh-keygen', '-l', '-E', 'sha256', '-f', pub], capture_output=True, text=True,
                       encoding='utf-8', errors='replace')
    m = re.search(r'(SHA256:[A-Za-z0-9+/]{43})', r.stdout) if r.returncode == 0 else None
    if not m:
        return None, False
    import importlib
    dmpass = importlib.import_module('pass')
    beans = dmpass.beans_here(root)
    for bid, fm in sorted(beans.items()):
        for _i, v, r in dmpass.current(fm):           # a key given up names nobody
            if v == 'name' and 'held' not in r and r.get('by') == 'ssh' and str(r.get('as')) == m.group(1) \
                    and r.get('of') in (None, 'self', bid):
                if bid == dmpass.gardener_of(root):
                    return None, False
                return bid, any(vv == 'come' and 'held' not in rr and rr.get('by') in ('self', bid)
                                for _j, vv, rr in dmpass.statements(fm))
    return None, False


def _bean_statements(slug, purpose, owner, host, through=None):
    """The session bean in statements (a garden of the core): opened at the clock's reading, to the second; and where
    the clone signs as a harness (`harness`), the session comes through it."""
    opened = datetime.datetime.now().astimezone().isoformat(timespec='seconds')
    return f"""---
bean: session-{slug}
kind: session
title: {json.dumps(purpose or slug, ensure_ascii=False)}
summary: "OPENED AND NOT YET DESCRIBED. Replace this line with what the session is actually for — a summary that still says 'opened and not yet described' at close is the session admitting it never knew."
statements:
  - make: {{ by: self, at: now, note: "opened by bin/session.py; the session's acts are by this bean" }}
  - open: {{ id: opened, of: self, at: "{opened}" }}
  - own: {{ id: own, by: {owner}, of: self }}
  - be: {{ id: lives-in, by: self, at: {host}, as: habitat }}
{f'  - come: {{ id: came, by: self, through: [{through}] }}' + chr(10) if through else ''}details:
  status: active
  workspace:
    system: {'windows-filesystem' if os.name == 'nt' else 'unix-filesystem'}
    at: "root:daftar-sessions/{slug}"
    branch: "session/{slug}"
---

Opened by `bin/session.py`. Replace this body before the session closes: a session bean is how the
next one learns what happened, and a skeleton left in place teaches it nothing.
"""


def _bean_template(slug, purpose, owner, host):
    now = int(time.time() * 1000)
    return f"""---
bean: session-{slug}
genos: session
title: "{purpose or slug}"
status: active
summary: "OPENED AND NOT YET DESCRIBED. Replace this line with what the session is actually for — a summary that still says 'opened and not yet described' at close is the session admitting it never knew."
nature: lekton
identity:
  status: confirmed
  anchors:
    - {{ key: identifier, value: "session:{slug}", class: logical, establishing: true, observed: now }}
provenance: {{ src: observed, by: "agent (fill in), opened by bin/session.py", as_of: now }}
owned_by: {{ owner: {{ bean: {owner} }} }}
workspace:
  host: {{ bean: {host} }}
  system: {'windows-filesystem' if os.name == 'nt' else 'unix-filesystem'}
  at: "root:daftar-sessions/{slug}"
  branch: "session/{slug}"
  opened_at: {now}
timing:
  start:
    system: unix-epoch
    at: "{now}"
    unit: millisecond
    by: "bin/session.py open — stamped by the tool, not typed by a reader. A session's own start time is the one moment nobody should be estimating."
open:
  - "OPENED, NOT DESCRIBED. Fill `summary`, `owns.opened_with` and `owns.what_it_did` before closing."
---

Opened by `bin/session.py`. Replace this body before the session closes: a session bean is how the
next one learns what happened, and a skeleton left in place teaches it nothing.
"""


def cmd_list(a):
    wt = worktrees()
    main = git('rev-parse', '--show-toplevel')
    print(f"{'BRANCH':<44} {'AHEAD':>5}  PATH")
    for path, branch in sorted(wt.items(), key=lambda kv: kv[1]):
        base = 'master' if branch != 'master' else '@{u}'
        try:
            ahead = git('rev-list', '--count', f'{base}..{branch}', check=False) or '?'
        except SystemExit:
            ahead = '?'
        tag = '  (main)' if os.path.abspath(path) == os.path.abspath(main) else ''
        print(f"{branch:<44} {ahead:>5}  {path}{tag}")
    if len(wt) == 1:
        print("\nonly the main working copy — no side sessions open")


def main_copy_is_mid_merge():
    """A merge left half-finished in the MAIN copy — by a previous failed close, or by a hand-merge.

    Checked because `close` merges INTO the main copy, which is shared by every session on the host:
    stacking a second merge onto an unresolved one is how one session's conflict becomes everybody's.
    """
    d = git('rev-parse', '--git-dir')
    if not os.path.isabs(d):
        d = os.path.join(ROOT, d)
    return os.path.exists(os.path.join(d, 'MERGE_HEAD'))


def cmd_close(a):
    branch = f'session/{a.slug}'
    wt = worktrees()
    path = next((p for p, b in wt.items() if b == branch), None)
    if path is None:
        sys.exit(f"no open worktree for {branch}. `list` shows what is open.")
    # THE GUARD `open` HAS AND `close` DID NOT. `open` refuses a dirty main copy because a worktree
    # branching from HEAD would start without its changes. `close` MERGES INTO that same copy and
    # checked only the worktree it was closing — so it could land on top of somebody's uncommitted work,
    # or on top of the half-merge a previous failed close left behind, and the main copy is shared.
    if main_copy_is_mid_merge():
        sys.exit(f"REFUSING: the main copy at {ROOT} is MID-MERGE — a previous close or a hand-merge\n"
                 f"stopped at a conflict and nothing finished it. Merging onto that would stack this\n"
                 f"session's work on an unresolved one. Finish or abandon it first:\n"
                 f"  git -C {shown(ROOT)} status          # what is unresolved\n"
                 f"  git -C {shown(ROOT)} merge --abort   # or resolve, git add, git commit\n"
                 f"Nothing here is lost: {branch} and its worktree are untouched.")
    dirty_main = git('status', '--porcelain')
    if dirty_main:
        sys.exit(f"REFUSING: the main copy at {ROOT} has uncommitted changes.\n"
                 f"{dirty_main}\n"
                 f"A merge lands in that tree, so somebody else's unsaved work would be mixed into this\n"
                 f"session's close and attributed to it. Commit or stash there, then close.")
    if os.path.abspath(os.getcwd()).startswith(os.path.abspath(path)):
        sys.exit(f"REFUSING: you are standing INSIDE {path}, which this command deletes.\n"
                 f"Even with ROOT resolved correctly, removing the caller's own working directory leaves\n"
                 f"a shell whose cwd no longer exists and every later command failing with 'Unable to\n"
                 f"read current working directory'. Run it from the main copy:\n"
                 f"  cd {shown(ROOT)}\n"
                 f"  {PY} bin/session.py close {a.slug}")
    # THIS interpreter runs the session's gate: `python3` may be no Python at all on Windows (the Store's alias)
    r = subprocess.run([sys.executable, os.path.join('bin', 'check.py')], cwd=path, capture_output=True, text=True,
                       encoding='utf-8', errors='replace')
    print(r.stdout.strip())
    if r.returncode:
        sys.exit("REFUSING to close: the session's own gate does not pass. Fix it in the worktree first.")
    if git('status', '--porcelain', cwd=path):
        sys.exit("REFUSING to close: the worktree has uncommitted changes. A session closes on a commit, "
                 "not on a working tree — otherwise what merges back is whatever happened to be saved.")
    went = unguarded(a.slug)
    if went and not said_unguarded(path, a.slug):
        sys.exit(f"REFUSING to close: {len(went)} command(s) of {', '.join(sorted({w.get('tool') or '?' for w in went}))} "
                 f"went unguarded in this session — no adapter of bin/hook.py reads that shell's grammar, so no guard of "
                 f"the gardener's judged them. The session's bean says so before it closes: `details: {{ unguarded: "
                 f"\"{len(went)} command(s) of the PowerShell tool, which no guard read\" }}` in "
                 f"beans/session-{a.slug}.md, saved; then close again.")
    core = runs_core()
    if core:
        present(a.slug, path)
    m = subprocess.run(('git', 'merge', '--no-ff', *(('--no-commit',) if core else ()), branch, '-m',
                        f'close session {a.slug}'), cwd=ROOT, capture_output=True, text=True, encoding='utf-8',
                       errors='replace')
    if m.returncode == 0 and core:
        m = merged_and_saved(a.slug, branch)
    if m.returncode:
        # NOT AUTO-ABORTED, deliberately. The merge state IS the information — both sides sit in the
        # index and `git status` names every unresolved file — and MERGE.md §10's principle is lossless
        # capture first, human choice after. Aborting would make that choice for them and hand back a
        # clean tree that says nothing about what disagreed. What was missing was never the abort; it
        # was being TOLD. So: say what happened, name the files, print both ways out, and stop.
        conflicted = subprocess.run(('git', 'diff', '--name-only', '--diff-filter=U'), cwd=ROOT, capture_output=True,
                                    text=True, encoding='utf-8', errors='replace').stdout.strip()
        said = '\n'.join(s.strip() for s in (m.stdout, m.stderr) if s.strip())
        sys.exit(f"MERGE DID NOT COMPLETE — {branch} is NOT closed and NOTHING IS LOST.\n"
                 f"{said}\n\n"
                 + (f"unresolved:\n" + '\n'.join('  ' + f for f in conflicted.splitlines()) + "\n\n"
                    if conflicted else "")
                 + f"The main copy at {ROOT} is now mid-merge, and it is shared — every other session\n"
                 f"on this host is blocked until it is settled. Two ways out, in the MAIN copy — back to before, to\n"
                 f"decide later:\n"
                 f"  git -C {shown(ROOT)} merge --abort\n"
                 + (f"or finish it by hand: resolve each file named above, then save it there, the entry naming every bean "
                    f"the merge brings:\n  {PY} bin/save.py \"<who>\" \"close session {a.slug}\" --body \"- action: …\"\n"
                    if core else
                    f"or finish it by hand: resolve each file named above, then\n"
                    f"  git -C {shown(ROOT)} add -A\n"
                    f"  git -C {shown(ROOT)} commit\n") +
                 f"Either way {branch} and its worktree at\n  {path}\nare untouched — re-run "
                 f"`close {a.slug}` once the main copy is clean.\n\n"
                 f"If the conflict is in log/journal.md or a bean, check first that this clone HAS the\n"
                 f"merge dispatch: `git check-attr merge -- log/journal.md beans/<any>.md` must say\n"
                 f"union and daftar. Both were missing from 2026-08-07 to 2026-08-08 and every\n"
                 f"additive close conflicted for that reason alone.")
    git('worktree', 'remove', path)
    git('branch', '-d', branch)
    claim(a.slug, release=True)
    unguarded(a.slug, release=True)
    print(f"closed {branch}: merged into master, worktree removed, branch deleted.\n"
          "The session BEAN survives — it is the record. Only its working copy is gone.")


def unguarded(slug, release=False):
    """[record] of each command a shell no adapter reads ran in this session, as bin/hook.py records it beside the
    claims (`unguarded`, nv-s2-open 8); with `release`, the record forgotten, the session closed."""
    try:
        import hook
        d = hook._claims(ROOT)
        f = os.path.join(d, hook.UNGUARDED.format(slug=hook._sid(slug))) if d else None
    except Exception:        # noqa: BLE001 — a door that cannot be read records nothing
        return []
    if not f or not os.path.isfile(f):
        return []
    if release:
        os.remove(f)
        return []
    with open(f, encoding='utf-8') as fh:
        return [json.loads(ln) for ln in fh if ln.strip()]


def said_unguarded(path, slug):
    """Whether the session's bean, as committed in its worktree, says its unguarded commands (`details.unguarded`)."""
    try:
        head = dmparse.loads(dmparse.read(os.path.join(path, 'beans', f'session-{slug}.md'))[0] or '') or {}
    except Exception:        # noqa: BLE001
        return False
    return bool(isinstance(head.get('details'), dict) and head['details'].get('unguarded'))


def present(slug, path):
    """A garden of the core: the session bean says when it was present, from its opening to the clock's reading now
    (`be`, as presence, derived from the opening), saved in the session's own copy before it is merged back. A bean that
    says when it was present already, or not when it was opened, is left as it is, and that is said."""
    bean = os.path.join(path, 'beans', f'session-{slug}.md')
    try:
        head = dmparse.loads(dmparse.read(bean)[0] or '') or {}
    except Exception:
        head = {}
    items = [next(iter(x.items())) for x in head.get('statements') or [] if isinstance(x, dict) and len(x) == 1]
    if any(v == 'be' and isinstance(r, dict) and r.get('as') == 'presence' for v, r in items):
        print(f"  beans/session-{slug}.md says when it was present already: left as it is")
        return
    opened = next((r for v, r in items if v == 'open' and isinstance(r, dict) and r.get('of') == 'self'), None)
    if not opened or not opened.get('at') or not opened.get('id'):
        print(f"  beans/session-{slug}.md says no moment it was opened (`open`, with an id): its presence is not written")
        return
    stop = datetime.datetime.now().astimezone().isoformat(timespec='seconds')
    block = (f"- be: {{ id: present, by: self, at: \"{opened['at']}/{stop}\", as: presence }}\n"
             f"- derive: {{ by: self, of: [present], from: [{opened['id']}], at: now, "
             f"note: \"closed by bin/session.py: from its opening to the clock's reading\" }}\n")
    r = subprocess.run([sys.executable, os.path.join(path, 'bin', 'safe.py'), 'add', bean],
                       input=block, capture_output=True, text=True, encoding='utf-8', errors='replace')
    if r.returncode == 0:
        r = subprocess.run([sys.executable, os.path.join(path, 'bin', 'save.py'), f'session-{slug}',
                            f'session {slug} closed', '--body',
                            f"- action: [[session-{slug}]] was present from {opened['at']} to {stop}, written as it "
                            f"closes (bin/session.py)"], cwd=path, capture_output=True, text=True, encoding='utf-8',
                           errors='replace')
    if r.returncode:
        subprocess.run(('git', 'checkout', '--', '.'), cwd=path, capture_output=True)
        sys.exit(f"REFUSING to close: the session's presence could not be saved in its copy, which is as it was:\n"
                 f"{(r.stdout + r.stderr).strip()}")
    print(f"  beans/session-{slug}.md: present from {opened['at']} to {stop}, saved in its copy")


def merged_and_saved(slug, branch):
    """A garden of the core: the merge git left uncommitted is saved with its entry, which names every bean it brings.
    Returns the save's result; refused, the main copy is left mid-merge, as a conflict leaves it."""
    names = git('diff', '--cached', '--name-only', 'HEAD', '--', 'beans', 'mappings').split()
    beans = [os.path.basename(n)[:-3] for n in names if n.endswith('.md')]
    if not git('diff', '--cached', '--name-only', 'HEAD') and not os.path.exists(
            os.path.join(ROOT, git('rev-parse', '--git-dir'), 'MERGE_HEAD')):
        return subprocess.CompletedProcess((), 0, '', '')        # already merged: nothing to save
    return subprocess.run([sys.executable, os.path.join(ROOT, 'bin', 'save.py'), f'session-{slug}',
                           f'close session {slug}', '--body',
                           f"- action: merged {branch} back: " + (', '.join(f'[[{b}]]' for b in beans) or 'no bean')],
                          cwd=ROOT, capture_output=True, text=True, encoding='utf-8', errors='replace')


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = p.add_subparsers(dest='cmd', required=True)
    o = sp.add_parser('open'); o.add_argument('slug'); o.add_argument('--purpose', default='')
    o.add_argument('--host', help='host bean this session runs on (default: git config daftar.host)')
    o.add_argument('--owner', help='bean that owns and answers for the session (default: git config daftar.owner)')
    o.set_defaults(fn=cmd_open)
    l = sp.add_parser('list'); l.set_defaults(fn=cmd_list)
    c = sp.add_parser('close'); c.add_argument('slug'); c.set_defaults(fn=cmd_close)
    args = p.parse_args()
    args.fn(args)
