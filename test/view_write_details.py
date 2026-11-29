#!/usr/bin/env python3
"""One entry of a bean's details written through the view's one write path (assets/view/lib/view_write.py, the op
`{op: change, details: <a.b…>, value}`): rewritten where it is, else made under the nearest entry that holds it, or
taken out by `null`; known by the journal entry that names it, since what it holds is no statement.

A garden of the core is grown here (test/grow.py) taking the view profile: Sam keeps it, with a site that lends two lines
in its details, a room with details and no lines, and a plan with no details. Then, each through `write_many` and the
gate:

  new           a new rack made with its details.lines.u-top, and a panel placed along that line by the rack's `ref`
                (`new:rack/u-top+0.0889`), as one commit with one journal entry naming the entry written
  where it is   the site's line `west` changed in place: its one line rewritten, every other line of the bean byte for
                byte as it was
  under         the room's details given `lines` and its first line under the entries it holds; the plan given its
                `details` whole
  out           the site's line `west` taken out by `null`, its neighbour kept
  same          a value the bean holds already: nothing to write, said
  refused       a path that is not one to four words; a value nested, or not text or a number; an entry that holds
                entries of its own; a key under a value; `null` for an entry the bean does not hold; one entry twice; a
                bean closed to the writer — each refused, naming its op, and nothing written

Run: python3 test/view_write_details.py   (0 = green)
"""
import json, os, shutil, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'test'))
import grow  # noqa: E402

PY = sys.executable
FAILS, TRACES = [], []
CODE = ("import json, os, sys; sys.path[:0] = [os.path.join('.', 'assets', 'view', 'lib'), 'bin']; import view_write; "
        "q = json.load(sys.stdin); closed = set(q.get('closed') or []); "
        "may = (lambda act, bean, positions=None, held=False: bean not in closed) if closed else None; "
        "r = view_write.write_many('.', 'sam', q['writes'], may=may); "
        "print(json.dumps(r, default=str))")


def check(name, cond, detail=""):
    print(("PASS  " if cond else "FAIL  ") + name + ("" if cond else "  — " + str(detail)[-1500:]))
    if not cond:
        FAILS.append(name)


def run(*a, cwd=None, stdin=None):
    r = subprocess.run(list(a), capture_output=True, text=True, encoding='utf-8', errors='replace', cwd=cwd or G,
                       env=grow.ENV, input=stdin)
    out = r.stdout + r.stderr
    if 'Traceback' in out:
        TRACES.append(out[-1200:])
    return r.returncode, out


def put(rel, text):
    p = os.path.join(G, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(text)


def read(rel):
    p = os.path.join(G, rel)
    if not os.path.exists(p):
        return None
    with open(p, encoding='utf-8') as fh:
        return fh.read()


def ask(writes, closed=None):
    """The one write path, as a served page's Save calls it, for Sam; and the entry it saved, where it saved one."""
    rc, out = run(PY, '-c', CODE, stdin=json.dumps({'writes': writes, 'closed': closed or []}))
    try:
        res = json.loads(out.strip().splitlines()[-1])
    except (ValueError, IndexError):
        res = {'ok': False, 'output': out[-1500:]}
    res['entry'] = (read('log/journal.md') or '').rstrip().rsplit('\n## ', 1)[-1] if res.get('ok') else ''
    return res


def details(bean):
    sys.path[:0] = [p for p in (os.path.join(G, 'bin'),) if p not in sys.path]
    import safe
    return (safe.parse(read(f'beans/{bean}.md'))[0] or {}).get('details')


def head():
    return run('git', 'rev-parse', 'HEAD')[1].strip()


def commits():
    return int(run('git', 'rev-list', '--count', 'HEAD')[1].strip())


def clean():
    return run('git', 'status', '--porcelain', '-uall')[1].strip() == ''


def op(path, value):
    return {'op': 'change', 'details': path, 'value': value}


def refused(writes, n_fact, said, closed=None):
    """A write refused at its first op, naming the fact `n_fact` and saying `said`, and nothing written."""
    h0, n0, site0 = head(), commits(), read('beans/site.md')
    res = ask(writes, closed)
    why = (res.get('refusals') or [{}])[0]
    return (res.get('ok') is False and why.get('fact') == n_fact and said in why.get('message', '')
            and head() == h0 and commits() == n0 and clean() and read('beans/site.md') == site0), res


T = tempfile.mkdtemp(prefix='view-write-details-')
REL, G = os.path.join(T, 'release'), os.path.join(T, 'garden-sam')

try:
    grow.release(REL)
    rc, o = run(PY, os.path.join(REL, 'seed', 'germinate.py'), G, '--gardener', 'sam', '--gardener-name', 'Sam',
                '--profile', 'view', cwd=T)
    check("a garden of the core grows taking the view profile, kept by Sam", rc == 0, o[-800:])
    run(PY, 'bin/install.py')
    put('beans/site.md', '''---
bean: site
kind: site
title: "A site"
statements:
  - say: { by: sam, at: now }
  - own: { by: sam, of: self }
details:
  lines:
    south: { from: "the corner at the bottom left", runs: "along the south wall", ends_m: 11.04 }
    west: { from: "the corner at the bottom left", runs: "along the west wall", ends_m: 26.8 }
  plan: "drawn on paper"
---
A site.
''')
    put('beans/room.md', '''---
bean: room
kind: site
title: "A room"
statements:
  - say: { by: sam, at: now }
  - own: { by: sam, of: self }
details:
  plan: "drawn on paper"
  sizes:
    floor: "tiled"
---
A room.
''')
    put('beans/plan.md', '''---
bean: plan
kind: design
title: "A plan of the site"
statements:
  - say: { by: sam, at: now }
  - own: { by: sam, of: self }
---
A plan.
''')
    rc, o = run(PY, 'bin/save.py', 'sam', 'a site, a room and a plan', '--body',
                '- action: wrote [[site]], [[room]] and [[plan]]')
    check("the site, the room and the plan are saved through the core's gate", rc == 0 and '0 error(s)' in o, o[-1500:])

    # NEW: a rack made with its line, and a panel placed along it by the rack's ref, in one write
    n0 = commits()
    line = {'from': 'the rack\'s top', 'runs': 'downward', 'ends_m': 2.0}
    res = ask([{'bean': None, 'kind': 'site', 'ref': 'rack', 'ops': [
                   {'op': 'change', 'header': 'title', 'value': 'A rack'},
                   {'op': 'add', 'verb': 'be', 'id': 'in', 'roles': {'by': 'self', 'at': 'site', 'as': 'place'}},
                   op('lines.u-top', line)]},
               {'bean': None, 'kind': 'site', 'ref': 'panel', 'ops': [
                   {'op': 'change', 'header': 'title', 'value': 'A panel'},
                   {'op': 'add', 'verb': 'be', 'id': 'in-rack',
                    'roles': {'by': 'self', 'at': 'new:rack/u-top+0.0889', 'as': 'place'}}]}])
    rack, panel = (res.get('beans') or [None, None])[:2]
    check("a new rack is made with its details.lines.u-top, and a panel placed along it by the rack's ref, through the gate",
          res.get('ok') is True and details(rack) == {'lines': {'u-top': line}}
          and f'at: {rack}/u-top+0.0889' in (read(f'beans/{panel}.md') or ''), res)
    check("...as ONE commit, its ONE journal entry naming the entry written",
          commits() == n0 + 1 and clean() and f'[[{rack}]]' in res['entry'] and f'[[{panel}]]' in res['entry']
          and 'wrote `details.lines.u-top`' in res['entry'], res['entry'])

    # WHERE IT IS: one line changed, the rest of the bean byte for byte
    site0 = read('beans/site.md')
    west = {'from': 'the corner at the bottom left', 'runs': 'along the west wall', 'ends_m': 26.85}
    res = ask([{'bean': 'site', 'ops': [op('lines.west', west)]}])
    site1 = read('beans/site.md') or ''
    changed = [(a, b) for a, b in zip(site0.splitlines(), site1.splitlines()) if a != b]
    check("the site's line west changed where it is: one line rewritten, the others byte for byte",
          res.get('ok') is True and details('site')['lines']['west'] == west and len(changed) == 1
          and len(site0.splitlines()) == len(site1.splitlines()) and changed[0][1].startswith('    west: {')
          and 'changed `details.lines.west`' in res['entry'], (res, changed))

    # UNDER: a key made under the entries a bean holds; a bean with no details given them
    room0 = read('beans/room.md')
    res = ask([{'bean': 'room', 'ops': [op('lines.across', {'from': 'the door', 'runs': 'to the window'})]},
               {'bean': 'plan', 'ops': [op('scale', '1:50')]}])
    check("the room given lines under its details, and the plan given details whole, in one write",
          res.get('ok') is True and details('room') == {'plan': 'drawn on paper', 'sizes': {'floor': 'tiled'},
                                                        'lines': {'across': {'from': 'the door', 'runs': 'to the window'}}}
          and details('plan') == {'scale': '1:50'} and 'wrote `details.lines.across`' in res['entry']
          and 'wrote `details.scale`' in res['entry'], (res, read('beans/room.md'), read('beans/plan.md')))
    check("...every line the room held kept", all(l in (read('beans/room.md') or '') for l in room0.splitlines()),
          read('beans/room.md'))

    # OUT: an entry taken out by null
    res = ask([{'bean': 'site', 'ops': [op('lines.west', None)]}])
    check("the site's line west taken out by null, its neighbour and the plan's words kept",
          res.get('ok') is True and details('site') == {'lines': {'south': {'from': 'the corner at the bottom left',
                                                                            'runs': 'along the south wall',
                                                                            'ends_m': 11.04}}, 'plan': 'drawn on paper'}
          and 'took out `details.lines.west`' in res['entry'], (res, read('beans/site.md')))

    # SAME: a value the bean holds already
    h0 = head()
    res = ask([{'bean': 'plan', 'ops': [op('scale', '1:50')]}])
    check("a value the bean holds already is nothing to write, said, and nothing written",
          res.get('ok') is False and 'nothing to write' in ((res.get('refusals') or [{}])[0].get('message') or '')
          and head() == h0 and clean(), res)

    # REFUSED, each naming its op, nothing written
    for name, writes, fact, said, closed in (
            ("a path of five keys", [{'bean': 'site', 'ops': [op('a.b.c.d.e', 'x')]}], 'details:a.b.c.d.e', 'one to four keys', None),
            ("a path with a space", [{'bean': 'site', 'ops': [op('lines.north wall', 'x')]}], 'details:lines.north wall', 'one to four keys', None),
            ("a value nested", [{'bean': 'site', 'ops': [op('lines.north', {'from': {'a': 'b'}})]}], 'details:lines.north', 'flat', None),
            ("a value that is a list", [{'bean': 'site', 'ops': [op('lines.north', ['a'])]}], 'details:lines.north', 'one line of text', None),
            ("a value of two lines", [{'bean': 'site', 'ops': [op('plan', 'two\nlines')]}], 'details:plan', 'line break', None),
            ("an entry that holds entries of its own", [{'bean': 'site', 'ops': [op('lines', 'none')]}], 'details:lines', 'holds entries of its own', None),
            ("a key under a value", [{'bean': 'site', 'ops': [op('plan.scale', '1:50')]}], 'details:plan.scale', 'is a value, not a mapping', None),
            ("null for an entry the bean does not hold", [{'bean': 'site', 'ops': [op('lines.north', None)]}], 'details:lines.north', 'holds no details.lines.north', None),
            ("one entry twice", [{'bean': 'site', 'ops': [op('lines.north', 'a'), op('lines.north', 'b')]}], 'details:lines.north', 'changed once', None),
            ("a bean closed to the writer", [{'bean': 'site', 'ops': [op('lines.north', 'a')]}], 'details:lines.north', 'no grant opens details.lines.north', ['site'])):
        ok, res = refused(writes, fact, said, closed)
        if name == "one entry twice":            # the first op is read, the second refused
            why = (res.get('refusals') or [{}])[0]
            ok = res.get('ok') is False and why.get('op') == 1 and 'changed once' in why.get('message', '') and clean()
        check(f"refused, naming its op, nothing written: {name}", ok, res)
    rc, o = run(PY, 'bin/check.py')
    check("the garden passes its gate after every write", rc == 0 and '0 error(s)' in o, o[-1500:])
finally:
    if TRACES:
        print("TRACEBACKS:\n" + "\n---\n".join(TRACES[:3]))
    shutil.rmtree(T, ignore_errors=True)

print(f"\nview_write_details: {len(FAILS)} failed" + (": " + ", ".join(FAILS) if FAILS else ""))
sys.exit(1 if FAILS or TRACES else 0)
