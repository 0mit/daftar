#!/usr/bin/env python3
"""core_features — a feature of a body as a subject (core 4.27): `<body>#<feature>`, the shape `feature`, taken by the
roles whose row admits it, under the four rules the face writes once. (What a product's type gives its units is
test/core_type_features.py's.)

- the law: the shape; the roles that take it (`name`'s `of` and `at`, `specify`'s, `declare`'s and `measure`'s `of`,
  `carry`'s `by` and `to`) and no other; the four connecting rows of `features`, each citing codes of ETIM's schemes in those schemes' own forms, and rows of the fetched
  copy where this machine has one;
- the gate (rules valency and room): a feature named, wired and linked port to port, across two beans; a face of one, at
  any depth; one its body does not specify, one of a sayable, one written by `self`, and one said of in another bean than
  its body's, refused once each; a feature with no owner, answerer, acquisition, coming or place of its own; a name that
  is a statement's id; a name its namespace gives once, given to a feature and to a body; a body placed at a feature in
  that feature's body's room, through any number of steps, and two bodies in one slot refused;
- a store: a body's features specified in git or in its rows; a row that names a feature kept, read back as it was
  written, and judged by the check as by the put; a row of another being than the feature's body refused;
- the readers: a name given to a feature is never read as its body's (an export's field, a machine's host name, what a
  hub compares as an identity, a crosswalk's path); the cursor shows what a body at a feature inherits from that feature's body; a proposal
  carries a feature with its body's bean, renamed with it; the pass log asks no pass for one; a page's form keeps one
  as written.

Run: python3 test/core_features.py   (0 = green)
"""
import os, re, shutil, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for _p in (ROOT, os.path.join(ROOT, 'bin')):
    sys.path.insert(0, _p)
sys.path.append(os.path.join(ROOT, 'test'))           # after the root: test/core.py is a suite, not the core
from core import engine, read  # noqa: E402
from core.law import Law, shapes_of  # noqa: E402
import grow  # noqa: E402
import store  # noqa: E402

FAILS = []
PY = sys.executable
CASES = read.data(os.path.join(ROOT, 'test', 'core-cases.yaml'))
LAW = Law.load(('VOCAB.md', CASES['vocab']))
T = tempfile.mkdtemp(prefix='core-features-')
SAY = {'say': {'by': 'sam', 'at': 'now'}}
JACK = {'feature': 'jack', 'designation': 'T568B'}


def check(name, cond, detail=""):
    print(("PASS  " if cond else "FAIL  ") + name + ("" if cond else "  — " + str(detail)[-1500:]))
    if not cond:
        FAILS.append(name)


def bean(bid, kind, *statements):
    return engine.Bean(bid, header={'bean': bid, 'kind': kind, 'title': bid, 'statements': [SAY, *statements]})


def garden(*beans):
    base = {bid: engine.Bean(bid, header={'bean': bid, 'kind': b['kind'], 'title': bid, 'statements': b['statements']})
            for bid, b in CASES['garden'].items()}
    return engine.Garden(dict(base, **{b.id: b for b in beans}), CASES['zone'],
                         files=['VOCAB.md', 'GARDEN.md', 'log/journal.md'], manifest={'gardener': 'sam'})


BASE = {tuple(f) for f in engine.Judge(LAW, garden()).run()}


def found(*beans):
    return [f for f in engine.Judge(LAW, garden(*beans)).run() if tuple(f) not in BASE]


def panel(*statements, bid='panel'):
    """A patch panel, two of its jacks specified."""
    return bean(bid, 'rack', {'specify': {'of': f'{bid}#3', **JACK}}, {'specify': {'of': f'{bid}#5', 'feature': 'jack'}},
                *statements)


def alone(f, rule, says):
    """One refusal, by `rule`, saying `says`."""
    return len(f) == 1 and f[0][0] == rule and says in f[0][2]


try:
    # ---- THE LAW
    face = read.data(os.path.join(ROOT, 'core', 'law', 'core.yaml'))
    takes = sorted((v, k) for v, row in LAW.verbs.items() for k, s in dict(row.get('roles') or {},
                                                                         **(row.get('qualifiers') or {})).items()
                   if 'feature' in shapes_of(s))
    check("the law: `feature` is a shape of the face, and seven roles take one — a name's `of` and its scope `at`, the `of` of "
          "`specify`, `declare` and `measure`, and both ends of a `carry`", 'feature' in {s['shape'] for s in face['shapes']}
          and takes == [('carry', 'by'), ('carry', 'to'), ('declare', 'of'), ('measure', 'of'), ('name', 'at'), ('name', 'of'),
                        ('specify', 'of')], takes)
    rows = LAW.mech_rows['features']
    schemes = {s['scheme']: s for s in read.data(os.path.join(ROOT, 'core', 'law', 'registries.yaml'))['knowledge_schemes']}
    cited = {f: engine.listed(r.get('etim')) for f, r in rows.items() if r.get('etim')}
    odd = [(f, c) for f, cs in cited.items() for c in cs
           if not any(re.match(schemes[s]['code_pattern'], c) for s in ('etim-feature', 'etim-value'))]
    check("...and `features` holds the connecting ones, each citing ETIM's codes in its schemes' own forms",
          sorted(cited) == ['connector', 'jack', 'slot', 'terminal'] and all(cited.values()) and not odd, (cited, odd))

    # ---- THE GATE: named, wired, linked
    switch = bean('switch', 'host', {'specify': {'of': 'switch#7', 'feature': 'jack'}})
    whole = panel({'name': {'by': 'sam', 'of': 'panel#5', 'as': 'A-05'}},
                  {'name': {'by': 'ieee-eui48', 'of': 'panel#3', 'as': 'aa:bb:cc:dd:ee:03'}},
                  {'carry': {'by': 'panel#3/front', 'through': 'ethernet', 'to': 'switch#7'}},
                  {'carry': {'by': 'panel#3', 'through': 'ethernet', 'to': 'panel#5'}},
                  {'carry': {'by': 'panel#3/back/pair-1', 'through': 'ethernet', 'to': 'switch'}})
    f = found(whole, switch)
    check("a port's wiring, its name, its address, and links from port to port, to another body's port and from a face of "
          "a face, all stand", not f, f)
    for what, st, rule, says in (
            ("a name of a feature its body does not specify", {'name': {'by': 'sam', 'of': 'panel#9', 'as': 'x'}},
             'valency', 'panel specifies no feature `9`'),
            ("...and of a face of one it does not", {'name': {'by': 'sam', 'of': 'panel#9/back', 'as': 'x'}},
             'valency', 'panel specifies no feature `9/back`'),
            ("a link to a feature the far body does not specify", {'carry': {'by': 'panel#3', 'to': 'switch#8'}},
             'valency', 'switch specifies no feature `8`'),
            ("a feature written by `self`", {'name': {'by': 'sam', 'of': 'self#3', 'as': 'x'}},
             'valency', 'a feature is written by its bean, `panel#<feature>`'),
            ("what is said of another body's feature", {'name': {'by': 'sam', 'of': 'switch#7', 'as': 'x'}},
             'valency', "is said in its body's bean, switch"),
            ("...a link from it", {'carry': {'by': 'switch#7', 'to': 'panel#3'}},
             'valency', "is said in its body's bean, switch"),
            ("...a name of a feature of a body kept only in a store",
             {'name': {'by': 'sam', 'of': 'store:component:ap-9#lan', 'as': 'x'}}, 'valency', "is said in its body's bean, ap-9"),
            ("a face with no word", {'carry': {'by': 'self', 'to': 'switch#7/'}}, 'valency', 'specifies no feature `7/`'),
            ("...and what it is", {'specify': {'of': 'switch#7', 'feature': 'port'}},
             'valency', "is said in its body's bean, switch"),
            ("a feature of a sayable", {'carry': {'by': 'self', 'to': 'pot#front'}}, 'valency', 'a sayable'),
            ("a feature's name that is the id of a statement", {'name': {'id': '5', 'by': 'sam', 'of': 'self', 'as': 'x'}},
             'valency', 'are one set of words'),
            ("a feature's owner", {'own': {'by': 'sam', 'of': 'panel#3'}}, 'valency', '`panel#3` is a feature of panel'),
            ("...its answerer", {'answer': {'by': 'ben', 'of': 'panel#3', 'as': 'keeping'}}, 'valency',
             '`panel#3` is a feature of panel'),
            ("...whom it came from", {'acquire': {'of': 'panel#3', 'from': 'shop'}}, 'valency',
             '`panel#3` is a feature of panel'),
            ("...its coming", {'come': {'by': 'panel#3', 'through': ['nas-maker']}}, 'valency',
             '`panel#3` is a feature of panel'),
            ("...and its place", {'be': {'by': 'panel#3', 'at': 'home-rack#u9', 'as': 'location'}}, 'valency',
             '`panel#3` is a feature of panel')):
        f = found(panel(st), switch)
        check(f"refused, once: {what}", alone(f, rule, says), f)
    f = found(panel({'name': {'by': 'ieee-eui48', 'of': 'panel#3', 'as': 'aa:bb:cc:dd:ee:03'}},
                    {'name': {'by': 'ieee-eui48', 'of': 'self', 'as': 'aa:bb:cc:dd:ee:03'}}))
    check("a name its namespace gives once names one feature, or one body: never the two", alone(f, 'names', 'panel#3'), f)
    for bad, says in (('compliance', "the body's, and `of` names a feature of it"), ('section', "the body's")):
        f = found(bean('panel', 'part', {'specify': {'of': 'panel#3', 'feature': 'jack',
                                                    bad: {'compliance': 'rigid', 'section': 'round'}[bad]}}))
        check(f"a designation is a feature's too, and a {bad} stays the body's alone", alone(f, 'valency', says), f)

    # ---- THE ROOM: what is at a feature is at its body
    spot = {'at': 'hall#row-1', 'as': 'location'}
    key = bean('key', 'part', {'be': {'by': 'self', 'at': 'panel#3', 'as': 'location'}}, {'be': {'by': 'self', **spot}})
    plug = bean('plug', 'part', {'specify': {'of': 'plug#tip', 'feature': 'seat'}}, {'be': {'by': 'self', **spot}},
                {'be': {'by': 'self', 'at': 'key#hole/back', 'as': 'location'}})
    key2 = bean('key', 'part', {'specify': {'of': 'key#hole', 'feature': 'slot'}},
                {'be': {'by': 'self', 'at': 'panel#3', 'as': 'location'}}, {'be': {'by': 'self', **spot}})
    f = found(panel({'be': {'by': 'self', **spot}}), key)
    check("a jack in the panel's slot is in the panel's room: the two at one place stand", not f, f)
    f = found(panel({'be': {'by': 'self', **spot}}), key2, plug)
    check("...through any number of steps, and by a face of a feature", not f, f)
    f = found(bean('panel', 'rack', {'be': {'by': 'self', **spot}}), key)
    check("...and only by a feature: at a position the body does not specify, two bodies at one place are refused",
          alone(f, 'room', 'two beings are not in one room at once'), f)
    f = found(panel(), bean('a', 'part', {'be': {'by': 'self', 'at': 'panel#3', 'as': 'location'}}),
              bean('b', 'part', {'be': {'by': 'self', 'at': 'panel#3', 'as': 'location'}}))
    check("two bodies in one slot are refused, as before", alone(f, 'room', 'panel#3'), f)

    # ---- A STORE
    git = garden(panel(), switch)
    s = store.Store(os.path.join(T, 'net.sqlite'), law=LAW, garden=git)
    s.being('vol-a', 'volume')
    s.put('vol-a', 'read', {'id': 'scan', 'by': 'nas', 'from': 'vol-a', 'at': '2026-12-01T10:00:00+03:00'})
    act = 'vol-a#scan'

    def put(being, verb, roles):
        try:
            return s.put(being, verb, roles, act=act), None
        except store.StoreError as e:
            return None, str(e)
    for b in ('ap-1',):
        s.being(b, 'host')
    got = [put('panel', 'name', {'id': 'n5', 'by': 'sam', 'of': 'panel#5', 'as': 'A-05'}),
           put('panel', 'carry', {'id': 'c1', 'by': 'panel#3', 'through': 'ethernet', 'to': 'panel#5'}),
           put('ap-1', 'specify', {'id': 's1', 'of': 'ap-1#lan', 'feature': 'jack'}),
           put('ap-1', 'carry', {'id': 'c2', 'by': 'ap-1#lan', 'through': 'ethernet', 'to': 'switch#7/front'}),
           put('panel', 'carry', {'id': 'c3', 'by': 'panel#5', 'through': 'ethernet', 'to': 'ap-1#lan'}),
           put('panel', 'carry', {'id': 'c4', 'by': 'self', 'through': 'ethernet', 'to': 'c1'})]
    check("a store: rows that name a feature its body specifies — in git, in the store — are kept",
          all(i and not e for i, e in got), got)
    back = {r['id']: r for _v, r, _a in s.get('panel')}
    wrote = {i: s.denormalize('panel', 'carry', {k: v for k, v in r.items() if k != 'id'}) for i, r in back.items()
             if i != 'n5'}
    check("...and written back as the bean writes them: a feature of its own whole, a statement of its own by its id",
          wrote.get('c1') == {'by': 'panel#3', 'through': 'ethernet', 'to': 'panel#5'}
          and wrote.get('c4', {}).get('to') == 'c1', wrote)
    no = [put('ap-1', 'name', {'by': 'sam', 'of': 'panel#5', 'as': 'x'}),
          put('ap-1', 'name', {'by': 'sam', 'of': 'ap-1#wan', 'as': 'x'}),
          put('ap-1', 'specify', {'of': 'panel#5', 'feature': 'port'})]
    check("...and refused at the put: a feature said of by another being's row, and one its body does not specify",
          all(e for _i, e in no) and "body's bean, panel" in no[0][1] and 'specifies no feature' in no[1][1]
          and "body's bean, panel" in no[2][1], no)
    keep, small = store.UNION_ROWS, store.check([s], law=LAW, garden=git)
    store.UNION_ROWS = -1
    big = store.check([s], law=LAW, garden=git)
    store.UNION_ROWS = keep
    s.bulk('name', [('ap-1', {'by': 'sam', 'of': 'panel#5', 'as': 'x'})], act=act, beings=(), judge_every=0)
    store.UNION_ROWS = -1
    worse = store.check([s], law=LAW, garden=git)
    store.UNION_ROWS = keep
    tell = lambda fs: [x for x in fs if x[0] != 'size' and x not in BASE]                      # noqa: E731
    check("...the check, small and large, finds nothing in what was kept, and names a row a load kept unjudged",
          not tell(small) and not tell(big) and any(r == 'valency' and "body's bean, panel" in m for r, _w, m in worse),
          (tell(small), tell(big), worse))
    s.close()

    # ---- THE READERS
    G = os.path.join(T, 'g')
    R = os.path.join(T, 'release')
    grow.release(R)
    grow.garden(R, G)

    def put_bean(bid, kind, *statements):
        lines = '\n'.join('  - ' + s for s in statements)
        with open(os.path.join(G, 'beans', bid + '.md'), 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(f'---\nbean: {bid}\nkind: {kind}\ntitle: "{bid}"\nstatements:\n  - say: {{ by: sam, at: now }}\n{lines}\n'
                     f'---\nWords.\n')
    put_bean('core-switch', 'host', 'specify: { of: "core-switch#1", feature: jack }',
             'name: { by: dns, of: "core-switch#1", as: "ge-1.sw.example.org" }',
             'name: { by: dns, of: self, as: "sw.example.org" }',
             'can: { id: off, by: self, of: "switched off in the day" }',
             'forbidden: { of: off, through: sam, why: "the phones are on it" }')
    put_bean('sfp', 'component', 'be: { by: self, at: "core-switch#1", as: location }')
    r = subprocess.run([PY, 'core/check.py'], cwd=G, capture_output=True, text=True, encoding='utf-8')
    check("a garden with a switch, a port named, and a module in the port passes the gate", r.returncode == 0,
          r.stdout + r.stderr)
    import export as dmexport
    import garden as dmgarden
    import hub as dmhub
    import propose as dmpropose
    G_ = engine.Garden.read(G)
    x = dmexport.Export.__new__(dmexport.Export)
    x.root, x._garden, x.stores = G, G_, []
    check("an export's field that writes a being's name never writes its port's", x.named_as('core-switch', 'dns') ==
          'sw.example.org', x.named_as('core-switch', 'dns'))
    from core import crosswalk
    sw = G_.beans['core-switch']
    check("...nor does a path of a crosswalk, unless its filter names the port",
          crosswalk.read_step(sw, 'name[by=dns].as') == 'sw.example.org'
          and crosswalk.read_step(sw, 'name[by=dns].as', every=True) == ['sw.example.org']
          and crosswalk.read_step(sw, 'name[of=core-switch#1].as') == 'ge-1.sw.example.org',
          (crosswalk.read_step(sw, 'name[by=dns].as', every=True), crosswalk.read_step(sw, 'name[of=core-switch#1].as')))
    terms = dmgarden.terms(G_.beans['core-switch'], G_.beans)
    anchors = (terms.get('identity') or {}).get('anchors')
    check("...a machine is not called by its port's name", [a['value'] for a in anchors or []] == ['sw.example.org'], anchors)
    ids = dmhub._anchors(G_.beans['core-switch'].header, once={'dns'})
    check("...and a hub compares a being's identity by its own names alone", len(ids) == 1 and 'sw.example.org' in ids[0]
          and 'ge-1' not in ids[0], ids)
    r = subprocess.run([PY, 'bin/cursor.py', 'sfp'], cwd=G, capture_output=True, text=True, encoding='utf-8')
    check("the cursor: what is at a port inherits what its switch forbids", r.returncode == 0
          and 'core-switch' in r.stdout.split('INHERITED', 1)[-1] and 'the phones are on it' in r.stdout, r.stdout + r.stderr)
    fm = {'bean': 'sfp', 'kind': 'component', 'statements': [{'carry': {'by': 'self', 'to': 'core-switch#1'}}]}
    refs = dmpropose.core_refs(fm, LAW, {'core-switch': {}, 'sfp': {}})
    moved = dmpropose.core_rewrite('carry', {'by': 'self', 'to': 'core-switch#1'}, {'core-switch': 'their-switch'}, LAW)
    named = dmpropose.core_rewrite('name', {'by': 'sam', 'of': 'core-switch#1', 'as': 'x'}, {'core-switch': 'their-switch'}, LAW)
    check("a proposal carries the body of a feature it names, and a feature goes by its body's new name there",
          refs == ['core-switch'] and moved['to'] == 'their-switch#1' and named['of'] == 'their-switch#1',
          (refs, moved, named))
    import importlib
    flows = importlib.import_module('pass').CoreFlows(LAW)
    said = flows.said_values({'bean': 'panel', 'kind': 'rack', 'statements': [SAY, {'specify': {
        'id': 'w', 'of': 'panel#3', **JACK}}, {'name': {'id': 'n', 'by': 'sam', 'of': 'panel#3', 'as': 'A-03'}}]}, {'sam'})
    check("a session's pass log: what a name and a wiring say are values that pass, and the feature they are of is none, as "
          "a being is none", {p for p, _v in said} == {'specify#w.designation', 'name#n.as'}, said)
    node = shutil.which('node')
    js = open(os.path.join(ROOT, 'assets', 'view', 'lib', 'view_sheet.js'), encoding='utf-8').read()
    fn = re.search(r'function featured\(.*?\}\n', js)
    check("a page's form keeps a feature as it is written: both readers of a role's value ask it",
          bool(fn) and js.count('featured(shapes, v)') == 3, js.count('featured(shapes, v)'))
    if node and fn:
        r = subprocess.run([node, '-e', fn.group(0) + "process.stdout.write(JSON.stringify([featured(['being','feature'],"
                            "'panel#3'),featured(['being','feature'],'panel'),featured(['being','statement'],'panel#3'),"
                            "featured(['being','feature'],undefined)]))"], capture_output=True, text=True, encoding='utf-8')
        check("...and only a feature, in a role that takes one", r.stdout == '[true,false,false,false]', r.stdout + r.stderr)
finally:
    shutil.rmtree(T, ignore_errors=True)

print(f"\ncore_features: {len(FAILS)} failed")
sys.exit(1 if FAILS else 0)
