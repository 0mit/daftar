#!/usr/bin/env python3
"""core_scopes — a name given once within a scope (core 4.28): a namespace whose row says `once: at` gives a name once
within the being or the feature the name is `at`, and one whose row says `"true"` once in the whole garden, as before.

- the law: `name` takes `at`, a being or a feature; a namespace's `once` is one of three; none of the core's own is scoped;
- the gate (rule names): one label in two racks, one twice in one rack, written new or changed to, by a being or a
  feature of one; a label equal to a tag; a name that says no scope where its namespace asks one, or says one where none
  is asked; a scope nobody said, nobody names, or that is no being; nothing named within itself, through others, by one
  namespace, and two namespaces each the other way;
- a name within names read whole by following the scopes, one for each way up, and stored nowhere;
- a store: a row's scope judged at its put and at its check, small and large; a name given twice in one scope, and a
  being named within itself, through git and a store; a store whose names were kept before a name had a scope;
- the readers: the cursor prints the whole name; a proposal, a hub's identity and a card take no scoped name for an
  identity, and a proposal carries the scope; a crosswalk looks no being up by one; none is sealed without its scope.

Run: python3 test/core_scopes.py   (0 = green)
"""
import os, shutil, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for _p in (ROOT, os.path.join(ROOT, 'bin')):
    sys.path.insert(0, _p)
sys.path.append(os.path.join(ROOT, 'test'))           # after the root: test/core.py is a suite, not the core
from core import engine, read  # noqa: E402
from core.law import Law, shapes_of  # noqa: E402
import core_rehearse  # noqa: E402 — a row written into a garden's VOCAB.md
import grow  # noqa: E402
import store  # noqa: E402

FAILS = []
PY = sys.executable
CASES = read.data(os.path.join(ROOT, 'test', 'core-cases.yaml'))      # its VOCAB holds `label` (once: at) and `tag`
VOCAB = dict(CASES['vocab'], namespaces=CASES['vocab']['namespaces'] + [{'namespace': 'alias', 'once': 'at'}])
LAW = Law.load(('VOCAB.md', VOCAB))
T = tempfile.mkdtemp(prefix='core-scopes-')
SAY = {'say': {'by': 'sam', 'at': 'now'}}


def check(name, cond, detail=""):
    print(("PASS  " if cond else "FAIL  ") + name + ("" if cond else "  — " + str(detail)[-1500:]))
    if not cond:
        FAILS.append(name)


def bean(bid, *statements, kind='rack'):
    return engine.Bean(bid, header={'bean': bid, 'kind': kind, 'title': bid, 'statements': [SAY, *statements]})


def garden(*beans):
    base = {bid: engine.Bean(bid, header={'bean': bid, 'kind': b['kind'], 'title': bid, 'statements': b['statements']})
            for bid, b in CASES['garden'].items()}
    return engine.Garden(dict(base, **{b.id: b for b in beans}), CASES['zone'],
                         files=['VOCAB.md', 'GARDEN.md', 'log/journal.md'], manifest={'gardener': 'sam'})


BASE = {tuple(f) for f in engine.Judge(LAW, garden()).run()}


def found(*beans):
    return [f for f in engine.Judge(LAW, garden(*beans)).run() if tuple(f) not in BASE]


def label(as_, at=None, of='self', by='label', **more):
    return {'name': dict({'by': by, 'of': of, 'as': as_}, **({} if at is None else {'at': at}), **more)}


def alone(f, rule, says):
    """One refusal, by `rule`, saying `says`."""
    return len(f) == 1 and f[0][0] == rule and says in f[0][2]


try:
    # ---- THE LAW
    roles = LAW.verbs['name']['roles']
    check("the law: a name takes a scope, `at`, a being or a feature, and needs none by its verb",
          sorted(shapes_of(roles['at'])) == ['being', 'feature'] and 'at' not in LAW.verbs['name']['required'], roles)
    check("...a namespace's `once` is one of three, and none of the core's own gives a name within a scope",
          LAW.namespace_shape['once'] == ['true', 'at', 'false']
          and sorted(n for n in LAW.namespaces if LAW.scoped(n)) == ['alias', 'label'], LAW.namespace_shape)
    odd = Law.load(('VOCAB.md', dict(VOCAB, namespaces=[{'namespace': 'plate', 'once': 'sometimes'}]))).problems()
    check("...and a fourth is refused", any('`once: sometimes` is not how a namespace gives a name' in str(p) for p in odd),
          odd[:3])

    # ---- THE GATE: once within one scope
    r1, r2 = bean('rack-1', label('R7', 'shop')), bean('rack-2', label('R8', 'shop'))
    p1, p2 = bean('panel-1', label('P2', 'rack-1')), bean('panel-2', label('P2', 'rack-2'))
    f = found(r1, r2, p1, p2)
    check("one label in two racks stands", not f, f)
    f = found(r1, r2, p1, bean('panel-2', label('P2', 'rack-1')))
    check("...and twice in one rack is refused, once, where the last is given", alone(
        f, 'names', "label gives 'P2' at rack-1 once, and it names panel-1, panel-2") and f[0][1].startswith('panel-2['), f)
    f = found(bean('rack-1', label('P2', 'self', 'panel-2')), r2, p1, bean('panel-2'))
    check("...by whichever bean says it, `self` the scope it is", alone(f, 'names', "'P2' at rack-1 once"), f)
    f = found(r1, r2, p1, bean('panel-2', label('P2', 'rack-1', by='tag')), bean('panel-3', label('P2', by='tag')),
              bean('panel-4', label('P2', by='tag')))
    check("...a tag is no label: one equal to a label is taken, and so is one given twice; what says a scope is refused",
          alone(f, 'names', 'and tag is no such namespace') and f[0][1].startswith('panel-2['), f)
    f = found(r1, p1, bean('panel-1', label('P2', 'rack-1'), label('P2', 'rack-1', id='again'), label('P9', 'rack-1')))
    check("...and one being may be named twice in one scope, by one name or by two", not f, f)
    ports = [{'specify': {'of': f'{b}#{n}', 'feature': 'jack'}} for b in ('panel-1',) for n in ('3', '5')]
    f = found(r1, r2, p2, bean('panel-1', label('P2', 'rack-1'), *ports, label('03', 'self', 'panel-1#3'),
                               label('05', 'panel-1', 'panel-1#5')), bean('plug', label('A', 'panel-1#3')))
    check("a port is named within its panel, and a being within a port", not f, f)
    f = found(r1, bean('panel-1', label('P2', 'rack-1'), *ports, label('03', 'self', 'panel-1#3'),
                       label('03', 'self', 'panel-1#5')))
    check("...two ports by one label in one panel are refused", alone(f, 'names', 'it names panel-1#3, panel-1#5'), f)

    # ---- THE GATE: the scope a name says, or does not
    for what, st, rule, says in (
            ("a name of such a namespace that says no scope", label('P2'), 'names', 'say which'),
            ("a scope on a name given once in the garden", label('box.example.org', 'rack-1', by='dns'), 'names',
             'and dns is no such namespace: leave it out'),
            ("...on one a being gives", label('the old box', 'rack-1', by='sam'), 'names', 'and sam is no such namespace'),
            ("...and where nobody said who gives it", label('P2', 'rack-1', by='unknown'), 'names', 'unknown is no such namespace'),
            ("a scope nobody said, on a name that has none", label('box.example.org', 'unknown', by='dns'), 'valency', '`at: unknown`'),
            ("a name out of its namespace's form, its scope said", label('p 2', 'rack-1'), 'names', 'is not a name label gives'),
            ("a moment for a scope", label('P2', '2026-12-01'), 'valency', 'is no bean of this garden'),
            ("...and `now`", label('P2', 'now'), 'valency', 'is no bean of this garden'),
            ("a feature its body does not specify", label('P2', 'rack-1#9'), 'valency', 'rack-1 specifies no feature `9`'),
            ("two scopes for one name", label('P2', ['rack-1', 'shop']), 'valency', 'takes one filler'),
            ("a name that is no text, which names nobody", label({'no': 'text'}, 'rack-1', by='alias'), 'valency',
             'text is written as a string')):
        f = [x for x in found(r1, bean('panel-1', st)) if not (x[0] == 'names' and what.startswith('a scope nobody'))]
        check(f"refused, once: {what}", alone(f, rule, says), f)
    f = found(bean('panel-1', label('P2', 'unknown')), bean('panel-2', label('P2', 'unknown')),
              bean('panel-3', label('P2', {'someone': 'rack', 'at': 'shop'})), bean('panel-4', label('unknown', 'shop')),
              bean('panel-5', label('P2', {'someone': 'rack', 'at': 'shop'})), bean('panel-6', label('unknown', 'shop')))
    check("a scope nobody said, a scope nobody names, and a label nobody read are compared with no other", not f, f)

    # ---- THE GATE: nothing is named within itself
    f = found(bean('rack-1', label('R7', 'self')))
    check("a being named within itself is refused", alone(f, 'names', 'rack-1 → rack-1: label names rack-1 within itself: '), f)
    loop = [bean('a-1', label('A', 'c-1')), bean('b-1', label('B', 'a-1')), bean('c-1', label('C', 'b-1'))]
    f = found(*loop, bean('d-1', label('D', 'a-1')))
    check("...and through others, told once, where the last of its names is given", alone(
        f, 'names', 'a-1 → c-1 → b-1 → a-1: label names a-1 within itself, through others') and f[0][1].startswith('c-1['), f)
    f = found(bean('a-1', label('A', 'b-1')), bean('b-1', label('B', 'a-1', by='alias')))
    check("...by one namespace: two may each name one being within the other", not f, f)

    # ---- A NAME WITHIN NAMES, READ WHOLE
    J = engine.Judge(LAW, garden(r1, r2, bean('floor-2'), bean(
        'panel-1', label('P2', 'rack-1'), *ports, label('03', 'self', 'panel-1#3'), label('X1', 'unlabelled', by='alias'),
        label('P9', 'rack-2'), label('unknown', 'shop'))))
    whole = lambda x, ns='label', J=J: [' · '.join(nm for nm, _of, _at in way) for way in J.composed(x, ns)]   # noqa: E731
    check("a name within names is read whole, the widest scope first, one for each way up",
          whole('panel-1') == ['R7 · P2', 'R8 · P9'] and whole('panel-1#3') == ['R7 · P2 · 03', 'R8 · P9 · 03']
          and J.composed('panel-1', 'label')[0] == [('R7', 'rack-1', 'shop'), ('P2', 'panel-1', 'rack-1')],
          (whole('panel-1'), whole('panel-1#3')))
    check("...by one namespace, and none for a being or a port it gives no name", whole('panel-1', 'alias') == ['X1']
          and not whole('floor-2') and not whole('panel-1#5'), (whole('panel-1', 'alias'), whole('floor-2')))
    J2 = engine.Judge(LAW, garden(*loop))
    check("...and one named within itself, which the gate refuses, is read to where it comes back",
          whole('a-1', J=J2) == ['B · C · A'], whole('a-1', J=J2))

    # ---- A STORE
    git = garden(r1, r2, p1)
    own = {tuple(f) for f in engine.Judge(LAW, git).run()}

    def opened(name, law=LAW, on=git):
        s = store.Store(os.path.join(T, name), law=law, garden=on)
        s.put('scan-0', 'say', {'id': 's0', 'by': 'sam', 'at': '2026-10-01T09:00:00+03:30'}, judge=False)
        return s

    def put(s, being, roles, judge=True):
        try:
            return s.put(being, 'name', dict({'of': 'self'}, **roles), act='scan-0#s0', judge=judge), None
        except store.StoreError as e:
            return None, str(e)

    def checks(s, on=git, law=LAW):
        """What the check says of a name, the union judged whole and as a large one."""
        keep, out = store.UNION_ROWS, []
        for rows in (keep, -1):
            store.UNION_ROWS = rows
            with store.one_snapshot([s]):
                out.append([tuple(f) for f in store._check([s], on, law, own) if f[0] == 'names'])
        store.UNION_ROWS = keep
        return out
    s = opened('net.sqlite')
    for b in ('u-1', 'u-2', 'u-3', 'u-4'):
        s.being(b, 'rack')
    got = [put(s, 'u-1', {'id': 'l', 'by': 'label', 'as': 'U1', 'at': 'rack-1'}),
           put(s, 'u-2', {'id': 'l', 'by': 'label', 'as': 'U1', 'at': 'u-1'}),
           put(s, 'u-3', {'id': 'l', 'by': 'label', 'as': 'U1', 'at': 'unknown'})]
    back = {b: next(r for _v, r, _a in s.get(b)) for b in ('u-1', 'u-2')}
    check("a store: a label is kept with its scope, in git or in the store, and read back", all(i and not e for i, e in got)
          and [back[b].get('at') for b in ('u-1', 'u-2')] == ['rack-1', 'u-1'], (got, back))
    no = [put(s, 'u-4', {'by': 'label', 'as': 'U9'}), put(s, 'u-4', {'by': 'dns', 'as': 'u.example.org', 'at': 'rack-1'})]
    check("...and refused at the put: no scope where its namespace asks one, and one where none is asked",
          'say which' in (no[0][1] or '') and 'dns is no such namespace' in (no[1][1] or ''), no)
    small, large = checks(s)
    check("...the check of the union finds nothing in them, small or large", small == large == [], (small, large))
    put(s, 'u-4', {'id': 'dup', 'by': 'label', 'as': 'P2', 'at': 'rack-1'}, judge=False)      # panel-1's, in git
    put(s, 'u-4', {'id': 'none', 'by': 'label', 'as': 'U7'}, judge=False)
    put(s, 'u-4', {'id': 'odd', 'by': 'dns', 'as': 'u.example.org', 'at': 'rack-1'}, judge=False)
    put(s, 'u-4', {'id': 'elsewhere', 'by': 'label', 'as': 'P2', 'at': 'rack-2'}, judge=False)
    small, large = checks(s)
    says = ["label gives 'P2' at rack-1 once, and it names panel-1, u-4", 'say which', 'dns is no such namespace']
    check("...what a load kept unjudged: a label twice in one scope across git and the store, one with no scope and one "
          "that should have none, each named once, small and large alike",
          sorted(small) == sorted(large) and len(small) == 3 and all(sum(x in m for _r, _w, m in small) == 1 for x in says),
          (small, large))
    s.close()
    up = garden(bean('rack-1', label('R7', 'u-1')), r2, p1)
    own = {tuple(f) for f in engine.Judge(LAW, up).run()}
    s = opened('loop.sqlite', on=up)
    s.being('u-1', 'rack'), s.being('u-2', 'rack'), s.being('u-3', 'rack')
    put(s, 'u-1', {'id': 'l', 'by': 'label', 'as': 'U1', 'at': 'u-2'}, judge=False)
    put(s, 'u-2', {'id': 'l', 'by': 'label', 'as': 'U2', 'at': 'rack-1'}, judge=False)
    put(s, 'u-3', {'id': 'l', 'by': 'label', 'as': 'U3', 'at': 'u-1'}, judge=False)
    small, large = checks(s, up)
    want = [m for _r, _w, m in small if 'rack-1 → u-1 → u-2 → rack-1: label names rack-1 within itself' in m]
    check("...and a rack named within itself through git and the store, told once, small and large alike",
          len(want) == 1 and [x for x in small if 'within itself' in x[2]] == [x for x in large if 'within itself' in x[2]],
          (small, large))
    s.close()
    own = {tuple(f) for f in engine.Judge(LAW, git).run()}
    older = Law.load(('VOCAB.md', VOCAB))                    # the law as it was before a name had a scope
    older.verbs['name'] = dict(older.verbs['name'], roles={k: v for k, v in roles.items() if k != 'at'})
    s = opened('older.sqlite', law=older)
    s.being('u-1', 'rack')
    put(s, 'u-1', {'id': 'l', 'by': 'label', 'as': 'U1'}, judge=False)
    put(s, 'u-1', {'id': 'd', 'by': 'dns', 'as': 'u.example.org'}, judge=False)
    s.close()
    s = store.Store(os.path.join(T, 'older.sqlite'), law=LAW, garden=git, readonly=True)
    small, large = checks(s)
    check("...and a store whose names were kept before a name had a scope is read: its label is asked for one, and no "
          "other", small == large and len(small) == 1 and 'say which' in small[0][2], (small, large))
    s.close()

    # ---- THE READERS
    G, R = os.path.join(T, 'g'), os.path.join(T, 'release')
    grow.release(R)
    grow.garden(R, G)
    core_rehearse.fragment(G, 'namespaces:\n  - { namespace: label, once: at, meaning: "a label, once within what holds '
                              'it" }\n')

    def put_bean(bid, *statements):
        lines = '\n'.join('  - ' + x for x in statements)
        with open(os.path.join(G, 'beans', bid + '.md'), 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(f'---\nbean: {bid}\nkind: component\ntitle: "{bid}"\nstatements:\n  - say: {{ by: sam, at: now }}\n'
                     f'{lines}\n---\nWords.\n')
    put_bean('hall')
    put_bean('rack-1', 'name: { by: label, of: self, as: R7, at: hall }')
    put_bean('panel-1', 'name: { by: label, of: self, as: P2, at: rack-1 }', 'specify: { of: "panel-1#3", feature: jack }',
             'name: { by: label, of: "panel-1#3", as: "03", at: self }', 'name: { by: dns, of: self, as: "p.example.org" }')
    r = subprocess.run([PY, 'core/check.py'], cwd=G, capture_output=True, text=True, encoding='utf-8')
    check("a garden with a rack, a panel and a port, each labelled within the next, passes the gate", r.returncode == 0,
          r.stdout + r.stderr)

    def tool(*a):
        r = subprocess.run([PY, *a], cwd=G, capture_output=True, text=True, encoding='utf-8')
        return r.stdout + r.stderr
    a, b = tool('bin/cursor.py', 'panel-1'), tool('bin/cursor.py', 'panel-1#3')
    check("the cursor prints the whole name, the being's and a feature's", 'label R7 · P2   [at hall → rack-1]' in a
          and '03' not in a and 'label R7 · P2 · 03   [of panel-1#3]   [at hall → rack-1 → panel-1]' in b, (a, b))
    check("...and the rules' list says how the namespace gives a name", 'label (once within its scope)' in tool(
        'bin/rules.py', '--terms'))
    import hub as dmhub
    import propose as dmpropose
    from core import check as core_check, crosswalk
    L, G_ = core_check.garden_law(G), engine.Garden.read(G)
    fm = G_.beans['panel-1'].header
    once = {n for n, row in L.namespaces.items() if row.get('once') == 'true'}
    ids = dmhub._anchors(fm, once)
    check("no reader takes a label for an identity: a proposal knows the panel by its domain name alone, and so does a hub",
          dmpropose.core_names(fm, L) == [('dns', 'p.example.org')] and len(ids) == 1 and 'p.example.org' in ids[0],
          (dmpropose.core_names(fm, L), ids))
    moved = dmpropose.core_rewrite('name', {'by': 'label', 'of': 'self', 'as': 'P2', 'at': 'rack-1'}, {'rack-1': 'their-rack'}, L)
    check("...a proposal carries a label's scope with the being it names, renamed with it",
          'rack-1' in dmpropose.core_refs(fm, L, set(G_.beans)) and moved['at'] == 'their-rack', moved)
    sys.path.insert(0, os.path.join(ROOT, 'assets', 'view', 'lib'))
    import view_core
    core = view_core.Garden(G)
    shown = {x['key']: x['establishing'] for x in (core.today('panel-1').get('identity') or {}).get('anchors') or []}
    check("...and a card shows it as a name that establishes nothing", shown.get('label') is False
          and shown.get('fqdn') is True, shown)
    said = []
    for ns in ('label', 'dns'):
        try:
            crosswalk.Carry(L, 'xbrl-fact', given_names={'*': ns})
            said.append('')
        except crosswalk.Refused as e:
            said.append(str(e))
    check("a crosswalk looks no being up by a label, which names none by itself", 'label gives a name once only within a '
          'scope' in said[0] and said[1] == '', said)
    import held as dmheld
    try:
        dmheld.seal_core('panel-1', 'name', 'l', {'by': 'label', 'of': 'self', 'as': 'P3'}, fm, root=G)
        why = ''
    except ValueError as e:
        why = str(e)
    check("and none is sealed without its scope, since no gate reads it again", 'say which' in why
          and 'Nothing was sealed' in why, why)
finally:
    shutil.rmtree(T, ignore_errors=True)

print(f"\ncore_scopes: {len(FAILS)} failed")
sys.exit(1 if FAILS else 0)
