#!/usr/bin/env python3
"""Several beans written as ONE write through the view's one write path (assets/view/lib/view_write.py `write_many`):
every bean's ops read and opened as one bean's are, every edit made, every bean read back and judged, then one save
with one journal entry naming each bean; a refusal of any op of any bean undoes them all.

A garden of the core is grown here (test/grow.py) taking the view profile: Sam keeps it, with a site, a plan of it and a
room. Then, each through `write_many` and the gate:

  whole         three beans — the plan given a point, a new hall made in the site, and the room placed in the hall by
                the hall's `ref` — saved as one commit with one journal entry naming the three, each known by Sam's say
  read          the second of three names a statement it does not hold: refused there, naming its write and its bean,
                and nothing written
  judged        the second of three places the room where no being is: refused by the judge AFTER the first bean's edit
                was made in its file, and every bean taken back — the plan as it was, the new being's file gone
  rights        the third of three is closed to the writer: refused, naming it, and nothing written
  once          a bean named twice, and a `ref` given to a bean that is not new, are refused before anything is read
  one bean      `write` answers as it did: {ok, bean, commit, refusals, output}, each refusal {op, fact, message}

Run: python3 test/view_write_many.py   (0 = green)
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
        "r = view_write.write_many('.', 'sam', q['writes'], may=may) if 'writes' in q else "
        "view_write.write('.', 'sam', q['bean'], q['ops']); "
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


def ask(q):
    """The one write path, as a served page's Save calls it, for Sam; and the entry it saved, where it saved one."""
    rc, out = run(PY, '-c', CODE, stdin=json.dumps(q))
    try:
        res = json.loads(out.strip().splitlines()[-1])
    except (ValueError, IndexError):
        res = {'ok': False, 'output': out[-1500:]}
    res['entry'] = (read('log/journal.md') or '').rstrip().rsplit('\n## ', 1)[-1] if res.get('ok') else ''
    return res


def head():
    return run('git', 'rev-parse', 'HEAD')[1].strip()


def commits():
    return int(run('git', 'rev-list', '--count', 'HEAD')[1].strip())


def clean():
    return run('git', 'status', '--porcelain', '-uall')[1].strip() == ''


def files():
    return sorted(os.listdir(os.path.join(G, 'beans')))


def point(p):
    return {'op': 'add', 'verb': 'be', 'id': p, 'roles': {'by': 'self', 'at': 'site', 'as': 'place'}}


def placed(where, sid='in'):
    return {'op': 'add', 'verb': 'be', 'id': sid, 'roles': {'by': 'self', 'at': where, 'as': 'place'}}


T = tempfile.mkdtemp(prefix='view-write-many-')
REL, G = os.path.join(T, 'release'), os.path.join(T, 'garden-sam')

try:
    grow.release(REL)
    rc, o = run(PY, os.path.join(REL, 'seed', 'germinate.py'), G, '--gardener', 'sam', '--gardener-name', 'Sam',
                '--profile', 'view', cwd=T)
    check("a garden of the core grows taking the view profile, kept by Sam", rc == 0, o[-800:])
    run(PY, 'bin/install.py')
    for bean, kind, title in (('site', 'site', 'A site'), ('room', 'site', 'A room')):
        put(f'beans/{bean}.md', f'''---
bean: {bean}
kind: {kind}
title: "{title}"
statements:
  - say: {{ by: sam, at: now }}
  - own: {{ by: sam, of: self }}
---
{title}.
''')
    put('beans/plan.md', '''---
bean: plan
kind: design
title: "A plan of the site"
statements:
  - say: { by: sam, at: now }
  - be:  { id: p-1, by: self, at: site, as: place }
---
A plan.
''')
    rc, o = run(PY, 'bin/save.py', 'sam', 'a site, a plan of it and a room', '--body',
                '- action: wrote [[site]], [[plan]] and [[room]]')
    check("the site, its plan and a room are saved through the core's gate", rc == 0 and '0 error(s)' in o, o[-1500:])

    # WHOLE: three beans, one of them new and named by the others by its ref, as one commit with one entry
    n0, plan0, room0 = commits(), read('beans/plan.md'), read('beans/room.md')
    res = ask({'writes': [
        {'bean': 'plan', 'ops': [point('p-2')]},
        {'bean': None, 'kind': 'site', 'ref': 'hall', 'ops': [{'op': 'change', 'header': 'title', 'value': 'A hall'},
                                                               placed('site')]},
        {'bean': 'room', 'ops': [placed('new:hall')]}]})
    beans = res.get('beans') or [None, None, None]
    hall = beans[1] or ''
    check("three beans, one of them new, are written as one write through the gate",
          res.get('ok') is True and beans[0] == 'plan' and hall.startswith('site-') and beans[2] == 'room', res)
    check("...as ONE commit", commits() == n0 + 1 and res.get('commit') == head() and clean(), (commits(), n0))
    check("...with ONE journal entry naming each bean",
          all(f'[[{b}]]' in res['entry'] for b in ('plan', hall, 'room')) and res['entry'].count('\n## ') == 0
          and '3 beans written together' in res['entry'], res['entry'])
    room = read('beans/room.md') or ''
    check("...the room placed in the new hall by its ref, `new:hall` the hall's minted id",
          f'at: {hall}' in room and 'new:hall' not in room, room)
    check("...each bean known by Sam's own say of what it added",
          'say: { by: sam, of: [p-2]' in (read('beans/plan.md') or '') and 'say: { by: sam, of: [in]' in room
          and 'say: { by: sam' in (read(f'beans/{hall}.md') or ''), (read('beans/plan.md'), room))

    # READ: the second of three names a statement it does not hold
    n0, h0, f0, plan0 = commits(), head(), files(), read('beans/plan.md')
    res = ask({'writes': [{'bean': 'plan', 'ops': [point('p-3')]},
                          {'bean': 'room', 'ops': [{'op': 'remove', 'key': 'be#nothing'}]},
                          {'bean': 'site', 'ops': [placed('room', 'near')]}]})
    why = (res.get('refusals') or [{}])[0]
    check("the second of three, naming a statement it does not hold, is refused there, naming its write and its bean",
          res.get('ok') is False and why.get('write') == 1 and why.get('bean') == 'room' and why.get('fact') == 'be#nothing'
          and len(res.get('refusals') or []) == 1, res)
    check("...and nothing is written: the same head, the garden clean, the plan as it was",
          head() == h0 and commits() == n0 and clean() and files() == f0 and read('beans/plan.md') == plan0)

    # JUDGED: the second of three refused by the judge after the first bean's edit is in its file; every bean taken back
    res = ask({'writes': [{'bean': 'plan', 'ops': [point('p-3')]},
                          {'bean': None, 'kind': 'site', 'ops': [placed('site')]},
                          {'bean': 'room', 'ops': [placed('no-such-place', 'lost')]}]})
    why = next((x for x in res.get('refusals') or [] if x.get('write') == 2), {})
    check("a bean placed where no being is is refused by the judge, naming its write, its bean and its op",
          res.get('ok') is False and why.get('bean') == 'room' and why.get('op') == 0 and why.get('fact') == 'be#lost', res)
    check("...and every bean of the write taken back: the plan's edit undone, the new being's file gone, the same head",
          head() == h0 and commits() == n0 and clean() and files() == f0 and read('beans/plan.md') == plan0,
          (files(), f0))

    # RIGHTS: the third of three closed to the writer
    res = ask({'writes': [{'bean': 'plan', 'ops': [point('p-3')]}, {'bean': 'site', 'ops': [placed('room', 'near')]},
                          {'bean': 'room', 'ops': [placed('site', 'by-site')]}], 'closed': ['room']})
    why = next((x for x in res.get('refusals') or [] if x.get('write') == 2), {})
    check("the third of three, closed to the writer, is refused naming it, and nothing is written",
          res.get('ok') is False and why.get('bean') == 'room' and 'closed by default' in why.get('message', '')
          and head() == h0 and clean() and read('beans/plan.md') == plan0, res)

    # ONCE: a bean twice; a ref on a bean that is not new
    res = ask({'writes': [{'bean': 'plan', 'ops': [point('p-3')]}, {'bean': 'plan', 'ops': [point('p-4')]}]})
    res2 = ask({'writes': [{'bean': 'plan', 'ref': 'again', 'ops': [point('p-3')]}]})
    check("a bean named twice, and a ref on a bean that is not new, are refused, and nothing is written",
          res.get('ok') is False and (res.get('refusals') or [{}])[0].get('write') == 1
          and res2.get('ok') is False and '`ref`' in (res2.get('refusals') or [{}])[0].get('message', '')
          and head() == h0 and clean(), (res, res2))

    # ONE BEAN: `write` answers as it did
    res = ask({'bean': 'plan', 'ops': [point('p-3')]})
    res.pop('entry', None)
    bad = ask({'bean': 'plan', 'ops': [{'op': 'remove', 'key': 'be#nothing'}]})
    bad.pop('entry', None)
    check("`write` of one bean answers {ok, bean, commit, refusals, output}, each refusal {op, fact, message}",
          res.get('ok') is True and sorted(res) == ['bean', 'commit', 'ok', 'output', 'refusals'] and res['bean'] == 'plan'
          and bad.get('ok') is False and [sorted(x) for x in bad['refusals']] == [['fact', 'message', 'op']], (res, bad))
    rc, o = run(PY, 'bin/check.py')
    check("the garden passes its gate after every write", rc == 0 and '0 error(s)' in o, o[-1500:])
finally:
    if TRACES:
        print("TRACEBACKS:\n" + "\n---\n".join(TRACES[:3]))
    shutil.rmtree(T, ignore_errors=True)

print(f"\nview_write_many: {len(FAILS)} failed" + (": " + ", ".join(FAILS) if FAILS else ""))
sys.exit(1 if FAILS or TRACES else 0)
