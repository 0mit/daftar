#!/usr/bin/env python3
"""now — where the work stands: the open sessions, what waits on the gardener, the open courses and the latest
handover, read from the garden each time it is asked and never stored (MODEL.md: readings; manifesto: once).

    python3 bin/now.py [--json]
    python3 bin/now.py --brief        # what a session is given as it begins

(`python` on Windows.) Each part is read from what the garden already says, by the reader of what waits
(bin/leads.py) where it reads it, so no second list can disagree with the garden:

  sessions   each agent's session left open: a worktree of the garden on a `session/<slug>` branch, as bin/session.py
             opens it, with what its bean in that worktree says it is for and when it was opened
  waiting    what waits on the gardener: each need not met on the bean it concerns that is the gardener's, as
             bin/waiting.py reads it, by its bean and id, its class, what it asks and how badly; and how many entries
             of log/pending.md are still open and not moved to needs
  expected   what is expected and not so, for the gardener: how many members of each expectation no person has answered
             (core/expect.py), the first of them named; `python3 bin/waiting.py --expected` reads every one
  courses    each course on a walk at a step that is not final, and whose part it waits for
  handover   the latest session closed in this copy: its bean's title and body, which is its handover — a session's
             handover is its bean's body, never a loose file

A harness that runs daftar's hooks is given this in brief as a session begins (`bin/hook.py start`): the open sessions
whole, since a session works beside them; of what waits on the gardener, what is expected and the open courses, how many,
each with the command that reads them, since they are the gardener's to answer and not the session's; and of the latest
handover its bean, when it closed and its title, the bean being where its body is read. Every one of them is read whole
on asking: `python3 bin/now.py`. An agent whose harness runs no hook reads that first (AGENTS.md).
"""
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import parse as dmparse  # noqa: E402 — its import sets UTF-8 on stdout and stderr
import garden as dmgarden  # noqa: E402 — the one reader of the garden's documents
import leads as dmleads  # noqa: E402 — the reader of what waits, and for whom
import waiting as dmwaiting  # noqa: E402 — the reader of the needs that wait
import importlib  # noqa: E402
dmpass = importlib.import_module('pass')  # noqa: E402 — `pass` is a keyword: imported by name


def _front(path):
    """(front matter, body) of a bean on disk, or ({}, '') where it cannot be read (the gate's to judge)."""
    if not os.path.isfile(path):
        return {}, ''
    d = dmgarden.document(path)
    return (d.fm if isinstance(d.fm, dict) else {}), d.body or ''


def _statements(fm):
    """[(verb, roles)] of a bean in statements."""
    out = []
    for s in fm.get('statements') or []:
        if isinstance(s, dict) and len(s) == 1:
            verb, roles = next(iter(s.items()))
            out.append((verb, roles if isinstance(roles, dict) else {}))
    return out


def sessions(root):
    """[{slug, branch, path, ahead, title, opened}]: each session's worktree of the garden, as git lists it."""
    out = subprocess.run(['git', 'worktree', 'list', '--porcelain'], cwd=root, capture_output=True, text=True,
                         encoding='utf-8', errors='replace').stdout
    main = (re.findall(r'(?m)^HEAD ([0-9a-f]{40})$', out) or ['HEAD'])[0]     # the main working copy is listed first
    found = []
    for block in out.split('\n\n'):
        path = re.search(r'(?m)^worktree (.+)$', block)
        branch = re.search(r'(?m)^branch refs/heads/(session/\S+)$', block)
        if not (path and branch):
            continue
        slug = branch.group(1)[len('session/'):]
        ahead = subprocess.run(['git', 'rev-list', '--count', f'{main}..{branch.group(1)}'], cwd=root,
                               capture_output=True, text=True, encoding='utf-8', errors='replace').stdout.strip()
        fm, _body = _front(os.path.join(path.group(1), 'beans', f'session-{slug}.md'))
        opened = next((str(r.get('at')) for v, r in _statements(fm) if v == 'open' and r.get('at')), '')
        found.append({'slug': slug, 'branch': branch.group(1), 'path': path.group(1), 'ahead': ahead or '?',
                      'title': str(fm.get('title') or ''), 'opened': opened})
    return found


def handover(root):
    """{bean, title, closed, body} of the session closed last in this copy — the end of its presence (`be … as:
    presence`, written as it closes) — or None where no session has closed."""
    best = None
    for path in dmgarden.paths(root, ('beans',)):
        if not os.path.basename(path).startswith('session-'):
            continue
        fm, body = _front(path)
        for v, r in _statements(fm):
            at = str(r.get('at') or '')
            if v == 'be' and r.get('as') == 'presence' and '/' in at:
                closed = at.split('/', 1)[1]
                if best is None or closed > best['closed']:
                    best = {'bean': str(fm.get('bean') or os.path.basename(path)[:-3]),
                            'title': str(fm.get('title') or ''), 'closed': closed, 'body': body.strip()}
    return best


def read(root=ROOT):
    """Where the work stands in the garden at root: {gardener, sessions, waiting, expected, courses, handover}."""
    gardener = dmpass.gardener_of(root)
    leads = dmleads.read(root)
    named = {(x['about'], x['need']): x for x in dmwaiting.read(root)[0]}
    waiting = [{'id': f"{x['about']}#{x['need']}", 'class': x.get('class') or '',
                'title': named[(x['about'], x['need'])]['what'], 'strength': x['strength'],
                'blocked_by': x['blocked_by']}
               for x in leads if x['kind'] == 'decision' and x['for'] == gardener]
    courses = [{k: x.get(k) for k in ('about', 'course', 'step', 'walk', 'since', 'overdue', 'for')}
               for x in leads if x['kind'] == 'case']
    told, unread = dmwaiting.expected(root)
    mine = [x for x in told if gardener in x['for']]
    expected = [{'expectation': n, 'count': sum(1 for x in mine if x['expectation'] == n),
                 'first': [x['ref'] or x['place'] for x in mine if x['expectation'] == n][:3]}
                for n in dict.fromkeys(x['expectation'] for x in mine)]
    return {'gardener': gardener, 'sessions': sessions(root), 'waiting': waiting, 'queue_left': dmwaiting.open_left(root),
            'expected': expected, 'expected_unread': unread, 'courses': courses, 'handover': handover(root)}


def text(now, brief=False):
    """The reading, as a person or a model reads it; `brief`, as a session begins (bin/hook.py start): the open sessions
    whole, of what waits, is expected and is on a course how many, each with the command that reads them, and the latest
    handover by its bean and title."""
    say = dmparse.said
    out = ["now — where the work stands, read from the garden now and never stored"
           + ("; in brief, as a session begins (`python3 bin/now.py` reads it whole)" if brief else ''), ""]
    out.append(f"open sessions: {len(now['sessions'])}")
    for s in now['sessions']:
        out.append(say(f"  session-{s['slug']} ({s['branch']}, {s['ahead']} commit(s) not yet in the main copy"
                       + (f", opened {s['opened']}" if s['opened'] else '') + f"), at {s['path']}"))
        if s['title']:
            out.append(say(f"    {s['title']}"))
    out.append("")
    out.append(f"waiting on the gardener ({now['gardener'] or 'none named'}): {len(now['waiting'])} need(s) not met "
               f"(`python3 bin/waiting.py` reads them all)")
    held = {'contingent': ' — parked: it does not block', 'impossible': ' — it cannot be met'}
    for w in ([] if brief else now['waiting']):
        out.append(say(f"  {w['id']}" + (f" (class {w['class']})" if w['class'] else '')
                       + (f" · {w['title']}" if w['title'] else '') + held.get(w['strength'], '')
                       + (f" — blocked by {', '.join(w['blocked_by'])}" if w['blocked_by'] else '')))
    if now['queue_left']:
        out.append(f"  log/pending.md still holds {now['queue_left']} open entr{'y' if now['queue_left'] == 1 else 'ies'} "
                   f"not moved to needs: `python3 bin/waiting.py migrate` counts them")
    if now['expected'] or now['expected_unread']:
        out.append("")
        if brief:
            out.append(f"expected, and not so: {sum(x['count'] for x in now['expected'])} member(s) of "
                       f"{len(now['expected'])} expectation(s)"
                       + (f", and {len(now['expected_unread'])} not read here" if now['expected_unread'] else '')
                       + " (`python3 bin/waiting.py --expected` reads each, and how it is answered)")
        else:
            out.append("expected, and not so (told, never refused; `python3 bin/waiting.py --expected` reads each, and how "
                       "it is answered)")
        for x in ([] if brief else now['expected']):
            out.append(say(f"  {x['expectation']}: {x['count']} — {', '.join(x['first'])}"
                           + (' …' if x['count'] > len(x['first']) else '')))
        for n, why in ([] if brief else sorted(now['expected_unread'].items())):
            out.append(say(f"  {n}: not read here — {why}"))
    out.append("")
    out.append(f"open courses: {len(now['courses'])}"
               + (" (`python3 bin/now.py` reads them)" if brief and now['courses'] else ''))
    for c in ([] if brief else now['courses']):
        out.append(say(f"  {c['about']} at {c['step']} of {c['walk'] or 'its walk'}, for {c['for']}"
                       + (f", since {c['since']}" if c.get('since') else '')
                       + (", past its usual time" if c.get('overdue') else '')))
    out.append("")
    h = now['handover']
    if h:
        out.append(say(f"the latest handover: {h['bean']}, closed {h['closed']}"
                       + (" (its bean's body, which `python3 bin/now.py` reads whole)" if brief else '')))
        if h['title']:
            out.append(say(f"  {h['title']}"))
        if not brief:
            out += [say(f"  {ln}") if ln else '' for ln in h['body'].splitlines()]
    else:
        out.append("the latest handover: none — no session has closed in this copy")
    return '\n'.join(out).rstrip()


def main(argv):
    if argv[:1] in (['-h'], ['--help']):
        print(__doc__)
        return 0
    now = read(ROOT)
    if '--json' in argv:
        print(json.dumps(now, ensure_ascii=False, indent=1))
    else:
        print(text(now, brief='--brief' in argv))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
