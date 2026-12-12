"""commit — the rules only a commit can show, judged from the index against the last commit (core spec §12).

The engine judges a bean's statements wherever they stand. What a change says of itself is seen only between two
commits, and is judged here:

  knowing  Every bean the commit changes is named by the journal entry it adds, and the entry's heading is one the clock
           wrote (bin/journal.py registers each heading it writes), naming its writer by a being the garden holds — a
           person, the session an agent works in, a host that writes as itself (core 3.5, V.1: `## <moment> · <bean> ·
           <what>`; which being a signer may name is the hub's, once the writers' keys exist). A knowing act the commit adds carries that
           heading's moment, which the save (bin/save.py, through journal) writes in place of its `now`: a `now`
           left is a write not saved, and a moment typed there is refused, since only the clock supplies it. A
           statement the commit adds or changes is known by an act of this commit, because whoever wrote it now said it
           now: an old act's moment is older than the statement. A STATEMENT ENDED (core 4.30) is changed in its window
           alone, `during`: an act that names that window, `<id>.during`, knows the end, and the act that knew the
           statement goes on knowing the rest. An act names the window of a statement only where one is, or was, said.
  measured A commit states no window's end still to come (core 4.30): the `from` and the `to` of a `during` it writes have
           come by the moment of its entry.
           THE ADOPTION, ONCE (ratified 2026-10-01): the commit that makes the core a garden's language — it moves
           GARDEN.md's `extends` from a std-vocab pin to the core's (`core@<version>`) — and says RULE-CHANGE, which a
           person ratifies, carries the garden's acts translated with the moments history recorded; the gate grants it
           those moments (a heading of the journal as committed, or a commit's own moment), and no other commit. A
           garden receives core/ itself from v0.49.0 on, beside today's gate, so receiving it adopts nothing.
           A MERGE (MERGE.md §5, v1 part 3) brings the other side's entries, beans and acts, each judged when
           it was committed. What the merge commit adds of its own is judged: its own entry is the clock's, and names
           each bean the merge made (one that is neither parent's); a statement neither parent holds is known by an act
           at that entry's moment; and an act a parent held with no `of`, given one by the merge, is known as it was.
           A RENAME (core 3.5, II.1) is read as a merge reads a parent: a commit that takes bean X out and adds bean Y,
           its entry saying `- renamed: [[X]] → [[Y]]`, counts the statements HEAD:X held as old for Y, known as they
           were (bean-rename-keeps-moments: git's rename, listed as a deletion and an addition, made every one fresh).
  ratify   A change to a file of the law (one the law's standing places in `law` or `manifesto`, the core's own law
           files, or one a release keeps by seed/LANGUAGE) is a RULE-CHANGE, ratified by a person, and the entry says
           so. A garden's first commit, its germination, has no HEAD and is exempt: it brings the law, decided by nobody
           here yet (v1 part 4, as today's gate held).
  harm     No private-key block in any file the commit stages, the whole file read; and a statement the commit seals or
           unseals is said in its entry, one line, `- held: <bean> <id> added` or `erased`.
  consent  A bean the commit writes places no person who is not the gardener somewhere in the future: a happening it
           holds wholly after the commit's moment, attended by such a person, keeps its location sealed.
  kept     The journal is appended, never rewritten, and a line the commit adds to it holds no character a reader takes
           for a line break and no template's `(fill in`; a part under series/ is written once; a header key or a
           statement the commit takes out of a bean is named in its entry, none it keeps is emptied, and every bean it
           writes keeps a body. (These were today's gate's, bin/check.py; v1 took them over, 2026-10-01.)
  layers   A SESSION'S PASS LOG (v1 part 10): a file under captures/passes/ is the log a session bean names in its
           `details` (`pass_log: { <name>: { holds: "file:<path>" } }`), and only grows. A commit that stages one claims
           that session, and owes: each pass the log gains is a pass in the core's form, `{from, to, through, as?,
           metadata}`, that the flow table grants (Law.decide); each said value the commit adds — a role of a statement a
           `say` knows, `<verb>#<id>.<role>` — has a granted pass into it; and a `say` by a person it adds has a pass
           from `words` or `instructions` into its bean. A commit that claims nothing owes none of it.

    findings(root, law, changes=None, garden=None, register=True) -> [(rule, where, message)]
                                    # register False: a hub replaying a commit, which holds no clone's register of headings"""
import collections
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, 'bin'))
from core import engine, frame, measures, read  # noqa: E402
from core.law import listed  # noqa: E402
import journal as dmjournal  # noqa: E402 — the register of the headings the clock wrote
import check as dmcheck  # noqa: E402 — bin/check.py (bin/ stands first above), the one reader of a garden's pin
import importlib
dmpass = importlib.import_module('pass')     # noqa: E402 — the one reader of seed/LANGUAGE, and the one matcher of a path

JOURNAL = 'log/journal.md'
MANIFEST = 'GARDEN.md'             # its `extends` names the law a garden runs: moved to the core, the garden adopts it
RULED = ('law', 'manifesto')
# RULE-CHANGE said, and not denied: "not a RULE-CHANGE" says the opposite (as bin/check.py reads it)
RULE_CHANGE = re.compile(r'(?<!(?i:not a ))(?<!(?i:not an ))(?<!(?i:not ))(?<!(?i:no ))(?<!(?i:non-))\bRULE-CHANGE\b')


def git(root, *args):
    r = subprocess.run(['git', '-C', root, *args], capture_output=True)
    return r.stdout.decode('utf-8', 'replace') if r.returncode == 0 else None


def staged(root):
    """[(status, path)] the index changes against HEAD: A, M or D, renames read as a deletion and an addition."""
    out = git(root, 'diff', '--cached', '--name-status', '--no-renames', '-z') or ''
    parts = [p for p in out.split('\0') if p]
    return [(parts[i][0], parts[i + 1]) for i in range(0, len(parts) - 1, 2)]


def added_lines(root, path):
    raw = git(root, 'diff', '--cached', '--unified=0', '--', path) or ''
    return [ln[1:] for ln in raw.split('\n') if ln.startswith('+') and not ln.startswith('+++')]


def statements_of(root, ref, path):
    """[(index, verb, roles)] of the bean at `ref:path` (`HEAD` or the index, ''), [] where there is none or it does not
    read: the engine says why it does not."""
    text = git(root, 'show', f"{ref}:{path}")
    if text is None:
        return []
    import parse as dmparse
    head, _body = dmparse.split_front_matter(text)
    try:
        fm = read.loads(head or '') or {}
    except read.Unread:
        return []
    out = []
    for i, s in enumerate(fm.get('statements') or [] if isinstance(fm, dict) else []):
        if isinstance(s, dict) and len(s) == 1 and isinstance(next(iter(s.values())), dict):
            (verb, roles), = s.items()
            out.append((i, verb, roles))
    return out


def history(root):
    """The moments history holds: every heading of the journal as last committed, in the one form, and every commit's
    own moment (git's clock reading, `%cI`)."""
    j = git(root, 'show', f"HEAD:{JOURNAL}") or ''
    out = {frame.one_form(ln[3:].split(' · ', 1)[0].strip()) for ln in j.split('\n') if ln.startswith('## ')}
    return out | set((git(root, 'log', '--format=%cI', 'HEAD') or '').split())


def canon(verb, roles):
    return json.dumps({verb: roles}, sort_keys=True, ensure_ascii=False)


def kept_by_release(root, law):
    """The patterns of the files a release keeps: seed/LANGUAGE as staged, a profile's line read for every profile the
    law offers (core/law/profiles.yaml, v1 part 11)."""
    text = git(root, 'show', ':seed/LANGUAGE')
    if text is None:
        return []
    return dmpass.expand(dmpass.language(text), sorted(law.profiles))


def ruled(path, law, kept):
    if path.startswith('core/law/'):
        return True
    if any(dmpass.matches(p, path) for p in kept):
        return True
    return any(s.get('layer') in RULED and any(dmpass.matches(h, path) for h in listed(s.get('holds')))
               for s in law.standing)


def merging(root):
    """The other parents of the commit being made, [] where it has one: MERGE_HEAD's, for a merge committed by `git
    commit` (after a conflict, or `git merge --no-commit`); else the GITHEAD_<sha> git sets for the pre-merge-commit hook
    of a merge it commits itself, which runs before MERGE_HEAD is written."""
    p = (git(root, 'rev-parse', '--git-path', 'MERGE_HEAD') or '').strip()
    p = p if not p or os.path.isabs(p) else os.path.join(root, p)
    if p and os.path.isfile(p):
        with open(p, encoding='utf-8') as fh:
            return [ln.strip() for ln in fh if ln.strip()]
    env = [k[8:] for k in os.environ if k.startswith('GITHEAD_') and re.fullmatch(r'[0-9a-f]{40}|[0-9a-f]{64}', k[8:])]
    return sorted(h for h in env if git(root, 'cat-file', '-e', h + '^{commit}') is not None)


def writer(heading):
    """Who an entry's heading names as its writer: `## <moment> · <who> · <what>` (bin/journal.py `heading`)."""
    parts = heading[3:].split(' · ')
    return parts[1].strip() if len(parts) >= 3 else ''


def findings(root, law, changes=None, garden=None, register=True):
    out = []
    changes = staged(root) if changes is None else changes
    if not changes:
        return out
    added = added_lines(root, JOURNAL) if any(p == JOURNAL for _s, p in changes) else []
    # A MERGE (MERGE.md §5) brings what the other side committed, judged when it was committed: its entries,
    # its beans, its statements and the acts that knew them. What the merge commit adds of its own is what neither parent
    # holds: its own entry, which is the clock's and names each bean the merge made, and what that bean holds new.
    others = merging(root)
    brought = set()
    for h in others:
        brought |= set((git(root, 'show', f"{h}:{JOURNAL}") or '').split('\n'))
    own = [ln for ln in added if ln not in brought]
    heads = [ln.rstrip() for ln in own if ln.startswith('## ')]
    entry = '\n'.join(added)
    named_by = '\n'.join(own)
    moments = {h[3:].split(' · ', 1)[0].strip() for h in heads}
    stamped = dmjournal.registered(root) if register else None      # a hub replaying the commit holds no clone's register
    for h in heads:
        if stamped is not None and h not in stamped:
            out.append(('knowing', JOURNAL, f"the heading {h[:60]!r} was not written by the clock in this clone: a heading "
                                            f"is written by `bin/save.py` (or bin/journal.py), never typed"))
        who = writer(h)
        if garden is not None and who not in garden.beans:
            out.append(('knowing', JOURNAL, f"the heading {h[:60]!r} names its writer {who!r}, which is no being this "
                                            f"garden holds: an entry names who wrote it by a bean's id — a person's "
                                            f"(`{garden.gardener or '<id>'}`), or the session an agent works in "
                                            f"(`session-<slug>`, bin/session.py open) — `bin/save.py <bean> \"<what>\"`"))
    said = ' or '.join(sorted(moments)) or 'none: this commit adds no entry'
    M, when = measures.Measures(law, garden.zone if garden is not None else None), _entry_moment(moments, law)
    # (an entry's moment is the clock's to the second, so what came within that second has come)
    ahead = lambda r, k: M.ahead(r.get(k), when + 999) if when is not None and k in r else []            # noqa: E731
    adopting = any(p == MANIFEST for _s, p in changes) and bool(RULE_CHANGE.search(entry)) \
        and dmcheck.pin(root, 'HEAD').startswith('std-vocab@') and dmcheck.pin(root, '').startswith('core@')
    past = history(root) if adopting else set()
    renamed = _renamed(own, changes)
    for status, path in changes:
        if not (path.startswith(tuple(d + '/' for d in engine.DOCUMENTS)) and path.endswith('.md')):
            continue
        bid = os.path.basename(path)[:-3]
        blob = (git(root, 'rev-parse', '-q', '--verify', f":{path}") or '').strip()
        if others and any((git(root, 'rev-parse', '-q', '--verify', f"{h}:{path}") or '').strip() == blob for h in others):
            continue                                        # the other side's bean, as it committed it
        if not re.search(r'(?<![\w-])' + re.escape(bid) + r'(?![\w-])', named_by):
            out.append(('knowing', path, (f"merged by this commit, and named by no entry of its own: the merge is "
                                          f"committed with the entry that names what it merged (MERGE.md §5) — "
                                          f"`git merge --no-commit`, then bin/save.py, its entry naming `{bid}`")
                        if others else (f"changed by this commit, and named by no journal entry it adds: save it with "
                                        f"bin/save.py, its entry naming `{bid}`")))
        if status == 'D':
            continue
        new = statements_of(root, '', path)
        # A BEAN RENAMED (II.1) reads the bean it was as a merge reads a parent: its statements at HEAD are old here
        was_path = renamed.get(path, path)
        before = statements_of(root, 'HEAD', was_path) if status != 'A' or path in renamed else []
        old = collections.Counter(canon(v, r) for _i, v, r in before)
        given = set()                                       # a parent's knowing act with no `of`, which a merge gives one
        for h in others:
            theirs = statements_of(root, h, path)
            old |= collections.Counter(canon(v, r) for _i, v, r in theirs)
        if others:
            given = {canon(v, r) for _i, v, r in statements_of(root, 'HEAD', path) + [x for h in others for x in
                     statements_of(root, h, path)] if v in law.knowing and 'of' not in r}
        fresh = []                                          # the statements this commit adds or changes
        # A STATEMENT SEALED is the statement it was, held off git (v1 part 8): its verb and id are HEAD's, and rule
        # harm judges the seal by the entry's `- held:` line; it asks no new act
        was_ids = {(v, r.get('id')) for _i, v, r in before if isinstance(r.get('id'), str) and 'held' not in r}
        was = {r['id']: (v, r) for _i, v, r in before if isinstance(r.get('id'), str)}
        for i, verb, r in new:
            c = canon(verb, r)
            if 'held' in r and (verb, r.get('id')) in was_ids:
                continue
            if old[c]:
                old[c] -= 1
            elif verb in law.knowing and 'of' in r and canon(verb, {k: x for k, x in r.items() if k != 'of'}) in given:
                continue                                    # the merge wrote its `of` (MERGE.md §3): known as it was
            else:
                fresh.append((i, verb, r))
        # THE ACTS OF THIS COMMIT are the knowing acts it adds. Not every act whose moment is this entry's: two saves in
        # one minute share a moment, and an act the last commit holds knows only what it knew then.
        acts = [r for _i, verb, r in fresh if verb in law.knowing]
        now = {r['id']: r for _i, _v, r in new if isinstance(r.get('id'), str)}
        for i, verb, r in fresh:
            where = f"{bid}[{i}] {verb}"
            at = r.get('at')
            for k, end in ahead(r, 'during'):
                out.append(('measured', f"{where}.during", f"`{k}: {end}` is still to come: a statement's window is "
                                                           f"written when it opens or ends, never before — what is "
                                                           f"known ahead is said where the law holds a window ahead "
                                                           f"(a clause's `during`, a grant's `window`)"))
            if verb in law.knowing:
                for sid in sorted(engine.own_windows(r.get('of'), bid)):
                    if sid in now and 'during' not in now[sid] and 'during' not in was.get(sid, ('', {}))[1]:
                        out.append(('knowing', where, f"names the window of `{sid}`, `{sid}{engine.WINDOW}`, and "
                                                      f"`{sid}` says none: an act names the end of a statement in the "
                                                      f"commit that writes it, or after"))
            if at == 'now' or (isinstance(at, list) and 'now' in at):
                out.append(('knowing', where, "`at: now` is still `now`: the save writes the moment in its place — "
                                              "commit with bin/save.py, its entry naming the bean"))
                continue
            if verb in law.knowing:
                # KNOWN IN ANOTHER GARDEN (v1 part 8): its moment is that garden's, and this commit takes it from there
                # — from the last garden its `at` names, the one it came through (V.5: the hops, oldest first)
                there = [x for x in listed(at) if isinstance(x, str) and garden is not None and x in garden.beans
                         and garden.beans[x].kind == 'garden']
                if there:
                    if not any(v == 'take' and rr.get('from') == there[-1] for _j, v, rr in fresh):
                        out.append(('knowing', where, f"known in {there[0]}, another garden, at {at[0] if isinstance(at, list) else at}"
                                                      + (f", and come through {', '.join(there[1:])}" if there[1:] else '')
                                                      + f": what a garden knew comes here only taken from the garden it "
                                                      f"came through, in the commit that takes it — `take: {{ by: <the "
                                                      f"gardener>, of: self, from: {there[-1]}, through: <the proposal's "
                                                      f"fingerprint>, at: now }}` (python3 bin/propose.py take)"))
                    continue
                if at not in moments and not (adopting and at in past):
                    out.append(('knowing', where, f"`at: {at}` is no moment this commit's entry was written at ({said}): "
                                                  f"the moment of a knowing act is the save's — write `now`. Only the "
                                                  f"commit that adopts the core, a RULE-CHANGE, carries history's "
                                                  f"moments" + (", and history holds no such moment" if adopting else "")))
                continue
            sid = r.get('id') if isinstance(r.get('id'), str) else None
            if any('of' not in rr or (sid is not None and sid in engine.own_ids(rr.get('of'), bid)) for rr in acts):
                continue
            # ITS WINDOW ALONE CHANGED (core 4.30): the statement as it was, but for when it ended
            v_, r_ = was.get(sid, (None, {}))
            if v_ == verb and canon(v_, _unwindowed(r_)) == canon(verb, _unwindowed(r)):
                if not any(sid in engine.own_windows(rr.get('of'), bid) for rr in acts):
                    out.append(('knowing', where, f"its window alone is changed by this commit, and no act it adds knows "
                                                  f"it: whoever ended it says so now — a knowing act at `now` whose "
                                                  f"`of` names the window, `{sid}{engine.WINDOW}`; the act that knew "
                                                  f"the statement stays as it is, and knows the rest"))
                continue
            out.append(('knowing', where, "added or changed by this commit, and known by no act it adds: whoever "
                                          "wrote it says, reads, makes or derives it now — a knowing act at `now` "
                                          "whose `of` names it, or one with no `of`, which covers the rest"))
    out += guarded(root, law, changes, entry, added, moments, garden, adopting, merge=bool(others))
    out += held_to_pin(root, changes, entry, others)
    out += claimed(root, law, changes, garden)
    kept = kept_by_release(root, law)
    rc = [p for _s, p in changes if ruled(p, law, kept)]
    # A GARDEN'S FIRST COMMIT, its germination, has no HEAD: it brings the law, and nothing in it was decided by anyone
    # yet (as today's gate held). Its identity is that commit, so it carries no entry to say RULE-CHANGE in.
    germinating = git(root, 'rev-parse', '-q', '--verify', 'HEAD') is None
    if rc and not germinating and not RULE_CHANGE.search(entry):
        out.append(('ratify', ', '.join(rc[:4]) + (' …' if len(rc) > 4 else ''),
                    "a change to the law is a RULE-CHANGE, which a person ratifies: the journal entry this commit adds "
                    "says RULE-CHANGE, and who ratified it"))
    return out


RENAMED = re.compile(r'^- renamed: \[\[([^\]\s]+)\]\] → \[\[([^\]\s]+)\]\]\s*$')     # `- renamed: [[X]] → [[Y]]`


def _unwindowed(roles):
    """A statement's roles without its window: what the act that knew it before it ended goes on knowing."""
    return {k: x for k, x in roles.items() if k != 'during'}


def _entry_moment(moments, law):
    """The moment of the entry the commit adds (one of `moments`, its headings'), in milliseconds, or None."""
    when = None
    for m in moments:
        try:
            when = frame.read(frame.one_form(m), law.std.systems, None).moment
        except frame.Refused:
            pass
    return when


def _renamed(lines, changes):
    """{the path added: the path taken out} of each bean the commit's own entry says is renamed, `- renamed: [[X]] →
    [[Y]]`, where the commit takes X out and adds Y, both documents of the garden (II.1)."""
    docs = tuple(d + '/' for d in engine.DOCUMENTS)
    of = lambda st: {os.path.basename(p)[:-3]: p for s, p in changes if s == st and p.startswith(docs)  # noqa: E731
                     and p.endswith('.md')}
    gone, added = of('D'), of('A')
    return {added[m.group(2)]: gone[m.group(1)] for ln in lines for m in [RENAMED.match(ln.rstrip())]
            if m and m.group(1) in gone and m.group(2) in added}


PEM = re.compile('-----BEGIN ' + r'[A-Z0-9 ]*PRIVATE KEY-----')    # in two parts, so that this file never matches it
LINE_BREAKS = '\x0b\x0c\x1c\x1d\x1e\x85\u2028\u2029'               # what some readers take for the end of a line
SERIES = 'series/'


def _front(root, ref, path):
    """(front matter, body) of the document at `ref:path`, or (None, None) where there is none or it does not read."""
    text = git(root, 'show', f"{ref}:{path}")
    if text is None:
        return None, None
    import parse as dmparse
    head, body = dmparse.split_front_matter(text)
    try:
        fm = read.loads(head or '') or {}
    except read.Unread:
        return None, None
    return (fm if isinstance(fm, dict) else None), body


def _named(word, entry):
    return re.search(r'(?<![\w-])' + re.escape(str(word)) + r'(?![\w-])', entry) is not None


def guarded(root, law, changes, entry, added, moments, garden=None, adopting=False, merge=False):
    """The commit's halves of `harm`, `consent` and `kept`. The adoption writes every bean anew in statements, and the
    translator's count is its proof that nothing was lost: what it takes out of a bean it need not name."""
    out = []
    for status, path in changes:                              # HARM: no private key, in any file, the whole of it
        if status != 'D':
            text = git(root, 'show', f":{path}")
            if text and PEM.search(text):
                out.append(('harm', path, "a private-key block is staged. Take it out and keep it in your vault, and "
                                          "ROTATE it: a key that reached a commit, even one never pushed, may already "
                                          "be copied. Journal the rotation, never the key"))
    for status, path in changes:                              # KEPT: the journal grows; a series' part stays
        if path == JOURNAL and status == 'M' and not merge:
            was, now = git(root, 'show', f"HEAD:{path}") or '', git(root, 'show', f":{path}") or ''
            if not (now.startswith(was) or (not was.endswith('\n') and now.startswith(was + '\n'))):
                line = next((n for n, (a, b) in enumerate(zip(was.split('\n'), now.split('\n')), 1) if a != b), 0)
                out.append(('kept', f"{path}:{line}", "a line the journal held is changed or taken out: a journal is "
                                                      "appended and never rewritten — restore it, and append what "
                                                      "corrects it as an entry of its own"))
        if path.startswith(SERIES) and status in ('M', 'D'):
            out.append(('kept', path, "a series' part this garden holds is changed or taken out: a part is written once, "
                                      "and what is new is a part of its own"))
    for ln in added:
        odd = sorted({repr(c) for c in ln.rstrip('\r') if c in LINE_BREAKS})
        if odd:
            out.append(('kept', JOURNAL, f"an added line holds {', '.join(odd)}, which some readers take for the end of "
                                         f"a line: a journal line ends only at a newline"))
        if '(fill in' in ln:
            out.append(('kept', JOURNAL, "the entry still holds a template's `(fill in`: say what was done"))
    g = (garden.gardener if garden is not None else None)
    when = _entry_moment(moments, law)
    closes = _closes(garden) if garden is not None and not adopting else []
    for status, path in changes:
        if closes and status in ('M', 'D') and path.endswith('.md') \
                and path.startswith(tuple(d + '/' for d in engine.DOCUMENTS)):    # KEPT: what closed books read stays
            out += _closed(root, garden, closes, path, statements_of(root, 'HEAD', path),
                           [] if status == 'D' else statements_of(root, '', path))
        if status == 'D' or not (path.startswith(tuple(d + '/' for d in engine.DOCUMENTS)) and path.endswith('.md')):
            continue
        bid = os.path.basename(path)[:-3]
        now, body = _front(root, '', path)
        if now is None:
            continue                                          # the engine says why it does not read
        was = _front(root, 'HEAD', path)[0] if status == 'M' else None
        st_now = [(i, v, r) for i, v, r in statements_of(root, '', path)]
        st_was = [(i, v, r) for i, v, r in statements_of(root, 'HEAD', path)] if was is not None else []
        if not (body or '').strip():                          # KEPT: a bean reads on paper
            out.append(('kept', path, "the bean has no body: a bean reads on paper — write what it is, in prose, below "
                                      "its front matter"))
        if was is not None and not adopting:
            for k in sorted(set(was) - set(now)):             # KEPT: what is taken out is said
                if not _named(k, entry):
                    out.append(('kept', path, f"`{k}` is taken out of the bean, and the entry does not say so: name it"))
            for k in sorted(set(was) & set(now)):
                if was[k] not in (None, '', [], {}) and now[k] in (None, '', [], {}):
                    out.append(('kept', path, f"`{k}` is emptied and kept: take it out and say so, or keep what it held"))
            ids_was = {r.get('id') for _i, _v, r in st_was if isinstance(r.get('id'), str)}
            ids_now = {r.get('id') for _i, _v, r in st_now if isinstance(r.get('id'), str)}
            for sid in sorted(ids_was - ids_now):
                if not _named(sid, entry):
                    out.append(('kept', path, f"the statement `{sid}` is taken out, and the entry does not say so: name "
                                              f"it"))
            count = lambda sts, v: sum(1 for _i, x, r in sts if x == v and not isinstance(r.get('id'), str))
            for v in sorted({x for _i, x, _r in st_was}):
                if count(st_now, v) < count(st_was, v) and not _named(v, entry):
                    out.append(('kept', path, f"a `{v}` statement is taken out, and the entry does not say so: name "
                                              f"the verb, or the statement's id"))
        sealed = lambda sts: {r.get('id') for _i, _v, r in sts if 'held' in r and isinstance(r.get('id'), str)}
        for sid, how in [(x, 'added') for x in sorted(sealed(st_now) - sealed(st_was))] + \
                        [(x, 'erased') for x in sorted(sealed(st_was) - sealed(st_now))]:
            if f"- held: {bid} {sid} {how}" not in [ln.strip() for ln in added]:   # HARM: sealing is journalled
                out.append(('harm', path, f"`{sid}` is {'sealed' if how == 'added' else 'unsealed or erased'} in this "
                                          f"commit, and the entry does not say so: add the line `- held: {bid} {sid} "
                                          f"{how}`"))
        if garden is None or when is None or bid not in garden.beans:
            continue
        b = garden.beans[bid]                                 # CONSENT: no future whereabouts of another person
        judge = engine.Judge(law, garden)
        times = [judge._span(x) for _i, v, r in b.current if v == 'be' and 'held' not in r for x in listed(r.get('at'))]
        times = [t for t in times if t]
        others = [x for _i, v, r in b.current if v in ('attend', 'concern') and 'held' not in r
                  for x in judge._beans_in(r.get('by') if v == 'attend' else r.get('of'), b)
                  if x != g and judge._is_person(x)]
        placed = [r for _i, v, r in b.current if v == 'be' and 'held' not in r and r.get('as') == 'location']
        if times and all(lo > when for lo, _hi in times) and others and placed:
            out.append(('consent', path, f"places {', '.join(sorted(set(others)))} somewhere in the future, in git: a "
                                         f"future whereabouts of a person who is not the gardener is held off git "
                                         f"whatever they agreed to — seal its location (bin/held.py put)"))
    return out


def _release(root, ref):
    """GARDEN.md's `daftar_release` at `ref` (`HEAD`, or the index ''), as written; '' where none."""
    fm = _front(root, ref, MANIFEST)[0]
    return str(fm.get('daftar_release') or '') if isinstance(fm, dict) else ''


RELEASED = re.compile(r'(?m)^- release: (\S+) at ([0-9a-f]{40,64}), its digests sha256:([0-9a-f]{64})\s*$')


def held_to_pin(root, changes, entry, others=()):
    """KEPT, the language held to its pin (core 3.5, II.2): after a commit, each file the release keeps that the commit
    adds or changes holds the SHA-256 its release carries for it (seed/LANGUAGE.sha256, bin/pass.py `digests_of`), and
    the digests themselves change only with the release, in the commit that adopts one — it moves GARDEN.md's
    `daftar_release` and says RULE-CHANGE — whose entry names the release it lays, as bin/dmupgrade.py proved it against
    its tag (`- release: <tag> at <commit>, its digests sha256:<…>`): the tag GARDEN.md records, and these digests' own
    SHA-256. So the adoption brings the release as its tag holds it, and no file and digest patched together (II.2's
    second edge). No commit takes out a file the garden receives from its release — what seed/LANGUAGE gives a garden of
    its profiles; what a release no longer gives it, the adoption or a move of its profiles removes (II.2's first edge).
    A garden's first commit brings the release, and a garden whose release carries no digests has none to be held to.
    Only what the commit stages is read: the commits before it were judged when they were made, and a hub replays each
    (bin/hub.py); and a merge brings a file as the other side committed it, judged then."""
    text = git(root, 'show', ':' + dmpass.DIGESTS)
    if text is None or git(root, 'rev-parse', '-q', '--verify', 'HEAD') is None:
        return []
    adopting = _release(root, 'HEAD') != _release(root, '') and bool(RULE_CHANGE.search(entry))
    blob = lambda ref, p: (git(root, 'rev-parse', '-q', '--verify', f"{ref}:{p}") or '').strip()   # noqa: E731
    changes = [(s, p) for s, p in changes if not (others and any(blob(h, p) == blob('', p) for h in others))]
    out = []
    if any(p == dmpass.DIGESTS for _s, p in changes):
        tag, m = _release(root, ''), RELEASED.search(entry)
        own = dmpass.sha256_of(data=subprocess.run(['git', '-C', root, 'show', ':' + dmpass.DIGESTS],
                                                   capture_output=True).stdout)
        if not adopting:
            out.append(('kept', dmpass.DIGESTS, f"the digests of the release change, and this commit adopts no release: "
                                                f"they are the release's, and change only with the release GARDEN.md "
                                                f"records (bin/dmupgrade.py <tag>) — restore them (`git checkout HEAD -- "
                                                f"{dmpass.DIGESTS}`)"))
        elif not m or m.group(1) != tag or m.group(3) != own:
            out.append(('kept', dmpass.DIGESTS, f"the digests change with the release this commit adopts ({tag}), and its "
                                                f"entry does not name them as the release laid them: the adoption brings "
                                                f"the release as its tag holds it, which bin/dmupgrade.py proves as it "
                                                f"lays it and writes in the entry — `- release: {tag} at <its commit>, "
                                                f"its digests sha256:{own}`" + (f" (it names {m.group(1)}, sha256:"
                                                                                f"{m.group(3)[:12]}…)" if m else '')))
    want = dmpass.digests_of(text)
    gets = None
    for status, path in changes:
        if path not in want:
            continue
        if status == 'D':
            if gets is None:
                gets = _received(root)
            if path in gets(path):
                out.append(('kept', path, f"is taken out, and the garden receives it from its release "
                                          f"({_release(root, '') or 'the release'}): a file the release keeps is as its "
                                          f"release made it — restore it (`git checkout HEAD -- {path}`); what a "
                                          f"release no longer gives a garden, the commit that adopts it, or moves the "
                                          f"profiles the garden takes, removes (bin/dmupgrade.py)"))
            continue
        r = subprocess.run(['git', '-C', root, 'show', f":{path}"], capture_output=True)
        if r.returncode == 0 and dmpass.sha256_of(data=r.stdout) != want[path]:
            out.append(('kept', path, f"differs from the release's own ({_release(root, '') or 'the release'}): a file "
                                      f"the release keeps is as its release made it — restore it (`git checkout HEAD -- "
                                      f"{path}`), and bring a change to it through a release of daftar"))
    return out


def _received(root):
    """A function of a path giving [path] where the garden, as the commit leaves it, receives that file from its release
    — seed/LANGUAGE's lines, the placeholder read as each profile VOCAB.md takes that the law offers — else []."""
    read = lambda p: git(root, 'show', ':' + p)   # noqa: E731
    lines = dmpass.language(read('seed/LANGUAGE') or '')
    vocab = _front(root, '', 'VOCAB.md')[0]
    takes, offers = dmpass.extended(vocab if isinstance(vocab, dict) else {}), dmpass.offered_in(read)
    return lambda path: dmpass.received([path], lines, takes, offers)


def _closes(garden):
    """[(day, commit, entity, chart)]: each period whose books are closed — a `pin` of a reading whose step is `books`
    (the accounting profile's), through its `to`, at a commit: the entity is the step's, else the gardener; the chart the
    step's, else None (the garden's one)."""
    from core.lines import GRAPH
    import stale as dmstale
    readings, out = {}, []
    for b in garden.beans.values():
        for _i, v, r in b.items:
            if v == 'reckon' and isinstance(r.get('id'), str) and isinstance(r.get('reading'), dict) and 'held' not in r:
                for st in listed(r['reading'].get('steps')):
                    if isinstance(st, dict) and st.get('op') == 'books' and st.get('to') is not None:
                        try:
                            readings[f"{b.id}#{r['id']}"] = (dmstale.day_of(st['to']), str(st.get('entity') or
                                                                                           garden.gardener or ''),
                                                             st.get('chart'))
                        except ValueError:
                            pass
    for b in garden.beans.values():
        for _i, v, r in b.items:
            if v != 'pin' or 'held' in r:
                continue
            refs = [x if '#' in str(x) else f"{b.id}#{x}" for x in listed(r.get('of')) + listed(r.get('from'))]
            hit = next((readings[x] for x in refs if x in readings), None)
            sha = next((m.group(2) for a in listed(r.get('at')) for m in [GRAPH.match(str(a))] if m), None)
            if hit is not None and sha:
                out.append((hit[0], sha, hit[1], hit[2]))
    return sorted(out)


def _closed(root, garden, closes, path, st_was, st_now):
    """KEPT, the books' half (the accounting profile): a period closed is the books' reading pinned at a commit. What the
    closed books read — a payment the entity paid, received, bears a share of or booked; a booking or a match of the
    entity's — that was in its bean at that commit, on a day on or before the closed one (a booking's own, else the day
    of what it books), is never taken out or changed: a correction is the move's reverse and a booking after that day.
    Exact by the commit: nothing is compared by moments, and nothing of the books is kept at closing — the commit is."""
    import stale as dmstale
    bid = os.path.basename(path)[:-3]
    now = {r.get('id'): canon(v, r) for _i, v, r in st_now if isinstance(r.get('id'), str)}
    gone = [(v, r) for _i, v, r in st_was if v in ('pay', 'book', 'match') and isinstance(r.get('id'), str)
            and now.get(r['id']) != canon(v, r)]
    if not gone:
        return []
    g = garden.gardener or ''
    by = lambda r: str(r.get('by') or g)
    here = lambda x: x if '#' in str(x) else f"{bid}#{x}"
    booked = {}                                        # the payments each entity booked, wherever the booking is
    for b in garden.beans.values():
        for _i, v, r in b.items:
            if v == 'book' and isinstance(r.get('of'), str):
                booked.setdefault(by(r), set()).add(r['of'] if '#' in r['of'] else f"{b.id}#{r['of']}")
    bears = {}
    for _i, v, r in st_was:
        if v == 'bear' and isinstance(r.get('of'), str):
            bears.setdefault(here(r['of']), set()).add(str(r.get('by')))

    from core import shares as dmshares
    whole = {str(r.get('by')) for r in dmshares.of_agreement(garden, bid)}   # who bears what the agreement holds

    def read_by(v, r, entity, chart):
        if v == 'pay':
            ref = f"{bid}#{r['id']}"
            return entity in (str(r.get('by')), str(r.get('to'))) or entity in bears.get(ref, ()) \
                or (not bears.get(ref) and entity in whole) \
                or ref in booked.get(entity, ())
        if by(r) != entity:
            return False
        codes = [str(x) for x in (r.get('from'), r.get('to')) if isinstance(x, str) and ':' in x]
        return v == 'match' or chart is None or not codes or any(c.split(':', 1)[0] == chart for c in codes)

    def day_of(v, r):
        at = listed(r.get('at'))
        if not at and v == 'book' and isinstance(r.get('of'), str):          # booked on the day of what it books
            ob, _h, oid = here(r['of']).rpartition('#')
            o = garden.beans.get(ob)
            hit = o.ids.get(oid) if o is not None else None
            if hit is None and ob == bid:
                hit = next(((i, x, y) for i, x, y in st_was if y.get('id') == oid), None)
            at = listed(hit[2].get('at')) if hit else []
        try:
            return dmstale.day_of(at[0]) if at else None
        except ValueError:
            return None

    out, said = [], set()
    for d, sha, entity, chart in closes:
        then = None
        for v, r in gone:
            if r['id'] in said or not read_by(v, r, entity, chart):
                continue
            day = day_of(v, r)
            if day is None or day > d:
                continue
            if then is None:
                then = {canon(x, y) for _i, x, y in statements_of(root, sha, path)}
            if canon(v, r) in then:
                said.add(r['id'])
                out.append(('kept', path, f"`{r['id']}` is read by the books of {entity} closed through "
                                          f"{_day_text(d)} (pinned at {sha[:12]}): it is not taken out or changed — "
                                          f"book its reverse, and anew, after that day"))
    return out


def _day_text(n):
    import datetime
    return datetime.date.fromordinal(n).isoformat()


# ------------------------------------------------------------------------------------------ a session's pass log (v1 10)
PASS_KEYS = ('from', 'to', 'through', 'metadata')            # and `as`, where a pass into the estate names its act
OID = re.compile(r'(?:[0-9a-f]{40}|[0-9a-f]{64})')
WORD = re.compile(r'[a-z][a-z0-9-]*')


def _logs_named(root, garden):
    """{path: session bean} of every log a session bean names in its `details.pass_log`, in the index."""
    beans = garden.beans.values() if garden is not None else []
    out = {}
    for b in beans:
        details = b.header.get('details') if isinstance(b.header.get('details'), dict) else {}
        log = details.get('pass_log') if isinstance(details.get('pass_log'), dict) else {}
        for e in log.values():
            h = e.get('holds') if isinstance(e, dict) else None
            if isinstance(h, str) and h.startswith('file:'):
                out[h[5:]] = b.id
    return out


def _endpoint(e, layer_of, files_held):
    """The layer a pass's `from` or `to` names — `{file}` by the map, `{bean, at?}` the estate, `{garden}` another
    garden, `{layer}` one that holds no files — or a str beginning `!`: why it is none."""
    if not isinstance(e, dict) or not e:
        return f"!{e!r} is none of a pass's ends: {{file}}, {{bean, at?}}, {{garden}} or {{layer}}"
    keys = set(e)
    if keys == {'file'} and isinstance(e['file'], str):
        return layer_of(e['file']) or f"!the file {e['file']!r} stands in no layer, and a pass from it cannot be judged"
    if 'bean' in keys and keys <= {'bean', 'at'} and isinstance(e['bean'], str):
        return 'estate'
    if keys == {'garden'} and isinstance(e['garden'], str):
        return 'other-garden'
    if keys == {'layer'} and isinstance(e['layer'], str):
        return e['layer'] if e['layer'] not in files_held else \
            f"!{e['layer']} holds files: a pass from it names the file, a bean or a garden"
    return f"!{e!r} is none of a pass's ends: {{file}}, {{bean, at?}}, {{garden}} or {{layer}}"


def _metadata_problems(md, law, garden):
    out = []
    for k, v in md.items():
        kind = (law.pass_metadata.get(k) or {}).get('in')
        ok = (kind == 'count' and isinstance(v, int) and not isinstance(v, bool) and v >= 0
              or kind == 'oid' and isinstance(v, str) and OID.fullmatch(v)
              or kind == 'form' and isinstance(v, str) and WORD.fullmatch(v)
              or kind == 'bean' and isinstance(v, str) and (garden is None or v in garden.beans))
        if kind is None:
            out.append(f"metadata `{k}` is no key a logged pass carries (core/law/flows.yaml `metadata`): counts, "
                       f"locators and object ids, never the material")
        elif not ok:
            out.append(f"metadata `{k}`: {v!r} is not a{'n' if kind == 'oid' else ''} {kind}")
    return out


def claimed(root, law, changes, garden=None):
    """LAYERS at a commit: a session's pass log only grows, and a commit that stages one owes what the claim owes."""
    out = []
    folder = str((getattr(law, 'pass_logs', None) or {}).get('session', {}).get('folder') or '')   # the flow law's row
    logs = [(s, p) for s, p in changes if folder and p.startswith(folder)]
    if not logs:
        return out
    named = _logs_named(root, garden)
    m = dmpass.Map.here(root)
    layer_of = lambda p: m.layer_of(p)[0]                                             # noqa: E731
    files_held = {s.get('layer') for s in law.standing if isinstance(s, dict)}     # a layer some file stands in
    methods = set(law.methods) | set(law.knowing) | {'take', 'serve', 'hold'}
    granted = []                                              # (source's layer, its `to`)
    for status, p in logs:
        if p not in named:
            out.append(('layers', p, "a pass log no session bean names: a log is a session's, and says whose — its bean "
                                     "names it in `details`, `pass_log: { requests: { holds: \"file:" + p + "\" } }`"))
            continue
        was, now = git(root, 'show', f"HEAD:{p}") or '', git(root, 'show', f":{p}") or ''
        if status == 'D' or not now.startswith(was):
            out.append(('layers', p, f"the log does not extend its copy at HEAD — a session's pass log only grows: "
                                     f"restore it (`git checkout HEAD -- {p}`) and append"))
            continue
        n0 = was.count('\n')
        for i, line in enumerate(now[len(was):].split('\n')):
            if not line.strip():
                continue
            at = f"{p}:{n0 + i + 1}"
            try:
                ps = json.loads(line)
            except ValueError:
                out.append(('layers', at, "not one JSON object: a log holds one pass to a line"))
                continue
            if not isinstance(ps, dict) or not set(PASS_KEYS) <= set(ps) <= set(PASS_KEYS) | {'as'}:
                out.append(('layers', at, f"a pass is `{{from, to, through, as?, metadata}}` and nothing else"
                                          + (f"; this one holds {sorted(ps)}" if isinstance(ps, dict) else '')
                                          + (" — today's `method` is the core's `through`" if isinstance(ps, dict)
                                             and 'method' in ps else '')))
                continue
            bad = [] if ps['through'] in methods else [f"`through: {ps['through']}` is no method of the flow law and "
                                                        f"no knowing verb"]
            if 'as' in ps and ps['as'] not in law.knowing:
                bad.append(f"`as: {ps['as']}` is no knowing act")
            md = ps['metadata'] if isinstance(ps['metadata'], dict) else None
            bad += ["`metadata` is not a map"] if md is None else _metadata_problems(md, law, garden)
            src, dst = (_endpoint(ps[k], layer_of, files_held) for k in ('from', 'to'))
            bad += [f"{k}: {e[1:]}" for k, e in (('from', src), ('to', dst)) if e.startswith('!')]
            if bad:
                out.append(('layers', at, "not a pass — " + '; '.join(bad)))
                continue
            keeper = 'release' if 'file' in ps['from'] and m.keeper_of(ps['from']['file']) == 'release' else None
            ok, grant, rows = law.decide(src, dst, ps['through'], ps.get('as'), keeper, md.get('party'))
            if not ok:
                why = next((r.get('why') for r in law.flows if r.get('flow') in rows), None)
                out.append(('layers', at, f"{src} → {dst} through {ps['through']}"
                                          + (f" as {ps['as']}" if 'as' in ps else '')
                                          + (f": {', '.join(rows)} {'refuses' if grant != 'ratified' else 'asks a party a garden row grants, and none does for'} it"
                                             if rows else ": no row of the flow table holds it, so it is refused")
                                          + (f" — {why}" if why else '')))
                continue
            granted.append((src, ps['to']))
    if not any(p in named for _s, p in logs):
        return out
    into = {(str(d.get('bean')), str(d.get('at'))) for _s, d in granted if 'at' in d}
    from_person = {str(d.get('bean')) for s, d in granted if s in ('words', 'instructions') and 'bean' in d}
    flows = dmpass.CoreFlows(law)
    ids = set(garden.beans) if garden is not None else set()
    person = lambda x: garden is not None and x in garden.beans and \
        law.at_rung(garden.beans[x].kind, 'reason')                                         # noqa: E731
    for status, path in changes:                              # what the claim owes, of every bean the commit stages
        if status == 'D' or not (path.startswith(tuple(d + '/' for d in engine.DOCUMENTS)) and path.endswith('.md')):
            continue
        bid = os.path.basename(path)[:-3]
        new = _front(root, '', path)[0] or {}
        old = (_front(root, 'HEAD', path)[0] or {}) if status != 'A' else {}
        for vat, v in sorted(flows.said_values(new, ids) - flows.said_values(old, ids)):
            if (bid, vat) not in into:
                out.append(('layers', path, f"{vat} = {v[:60]} is a said value this claimed commit adds, and no granted "
                                            f"pass in its log has it for destination — a said value is someone's words: "
                                            f"log the pass {{from, to: {{bean: {bid}, at: {vat}}}, through: say, as: say, "
                                            f"metadata}} (the save traces it, bin/save.py)"))
        says = lambda fm: collections.Counter(canon(v, r) for v, r in                                  # noqa: E731
                                              ((next(iter(x)), next(iter(x.values()))) for x in fm.get('statements') or []
                                               if isinstance(x, dict) and len(x) == 1) if v == 'say' and isinstance(r, dict)
                                              and person(r.get('by')))
        if +(says(new) - says(old)) and bid not in from_person:
            out.append(('layers', path, f"a `say` by a person this claimed commit adds has no pass from `words` or "
                                        f"`instructions` into {bid} — a person's word is shown by the pass that "
                                        f"carried it"))
    return out
