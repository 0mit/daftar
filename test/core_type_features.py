#!/usr/bin/env python3
"""core_type_features — a type's features (core 4.32): a product declares them once (`declare` of `<product>#<feature>`), and
each unit of it reads them as its own, until it specifies one itself, as built.

- the law: `declare` and `measure` take a feature; `declare` says what one is in the words `specify` says it in;
- the gate (rules valency, bearer and room): a port its type declares named, wired, linked, measured and filled with no
  `specify` of the unit's, through any chain of `refine`, the nearest that declares it standing; a value declared of a
  feature, a feature's words of a product, a body's own declared, one declared twice or in another bean, refused once each;
  a name that is a statement's id, in the product's bean and in each unit's; a quantity measured of a feature, held where its
  body holds it; what was said of a port of the model a unit had, kept when the model ends;
- a reading: `describe`'s columns of a feature, and a qualifier's value read as it stands, never as the statement whose id
  it spells;
- the expectation `as-built`: each difference told, once, at the unit's statement; none where the two agree, where one
  says nothing, or where the type declares nothing; a count in `item` against one in `1`; silent once a person answers;
- a store: a unit kept as rows reads its type in git; the check, small and large, agrees with the gate; a garden's rule over
  a feature's columns gives one answer by the reckoner and by the SQL;
- the readers: a drawing fits a concept by its type's features; the cursor shows them; a garden older than core 4.22 that
  wrote its own `declare` still gives it up to the law's.

Run: python3 test/core_type_features.py   (0 = green)
"""
import os, shutil, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for _p in (ROOT, os.path.join(ROOT, 'bin')):
    sys.path.insert(0, _p)
sys.path.append(os.path.join(ROOT, 'test'))           # after the root: test/core.py is a suite, not the core
from core import engine, expect, features, read, reckon, translate  # noqa: E402
from core.law import Law, shapes_of  # noqa: E402
import grow  # noqa: E402
import store  # noqa: E402

FAILS = []
PY = sys.executable
CASES = read.data(os.path.join(ROOT, 'test', 'core-cases.yaml'))
T = tempfile.mkdtemp(prefix='core-type-features-')
SAY = {'say': {'by': 'sam', 'at': 'now'}}
ENDED = {'of': 'time', 'to': '2026-12-01'}


def check(name, cond, detail=""):
    print(("PASS  " if cond else "FAIL  ") + name + ("" if cond else "  — " + str(detail)[-1500:]))
    if not cond:
        FAILS.append(name)


def law(**rows):
    return Law.load(('VOCAB.md', dict(CASES['vocab'], **rows)))


LAW = law()


def bean(bid, kind, *statements):
    return engine.Bean(bid, header={'bean': bid, 'kind': kind, 'title': bid, 'statements': [SAY, *statements]})


def garden(*beans):
    base = {bid: engine.Bean(bid, header={'bean': bid, 'kind': b['kind'], 'title': bid, 'statements': b['statements']})
            for bid, b in CASES['garden'].items()}
    return engine.Garden(dict(base, **{b.id: b for b in beans}), CASES['zone'],
                         files=['VOCAB.md', 'GARDEN.md', 'log/journal.md'], manifest={'gardener': 'sam'})


BASE = {tuple(f) for f in engine.Judge(LAW, garden()).run()}


def found(*beans, L=LAW):
    return [f for f in engine.Judge(L, garden(*beans)).run() if tuple(f) not in BASE]


def told(*beans):
    """[(the name an answer is of, the words)] of each unit not built as its type declares it."""
    out, unread = expect.told(reckon.Judged(engine.Judge(LAW, garden(*beans))), only=('as-built',))
    return [(t.ref, t.words) for t in out] + sorted(unread.items())


def declare(of, **r):
    return {'declare': dict({'by': 'hpe', 'of': of}, **r)}


def specify(of, **r):
    return {'specify': dict({'of': of}, **r)}


def panel24(*statements):
    """A panel's model: ports 1 to 3 declared one each, and its earth studs as one position of two alike."""
    return bean('panel-24', 'product', declare('panel-24#1', feature='jack', designation='T568B'),
                declare('panel-24#2', feature='jack', designation='T568B'), declare('panel-24#3', feature='jack'),
                declare('panel-24#earth', feature='terminal', count={'count': '2', 'unit': '1'}), *statements)


def unit(*statements, of='panel-24', bid='unit-a'):
    return bean(bid, 'rack', {'embody': {'id': 'model', 'by': 'self', 'of': of}}, *statements)


def alone(f, rule, says):
    """One refusal, by `rule`, saying `says`."""
    return len(f) == 1 and f[0][0] == rule and says in f[0][2]


try:
    # ---- THE LAW
    takes = {v: shapes_of((LAW.verbs[v]['roles'])['of']) for v in ('declare', 'measure', 'specify')}
    words = [set(LAW.verbs[v]['qualifiers']) & {'feature', 'side', 'profile', 'designation', 'count'} for v in ('declare', 'specify')]
    check("the law: a value is declared, and a reading taken, of a being or of a feature; what a type's feature is, is said in "
          "the words a body's is", takes['declare'] == takes['measure'] == takes['specify'] == ['being', 'feature']
          and words[0] == words[1] and len(words[0]) == 5, (takes, words))

    # ---- THE GATE: a unit reads its type's
    switch = bean('sw1', 'host', specify('sw1#7', feature='jack'), {'embody': {'by': 'self', 'of': 'sw-x'}})
    swx = bean('sw-x', 'product', declare('sw-x#sfp', feature='slot', count='4'))
    whole = unit({'name': {'by': 'sam', 'of': 'unit-a#1', 'as': 'A-01'}},
                 specify('unit-a#2', feature='jack', designation='T568A'),
                 {'carry': {'by': 'unit-a#1/front', 'through': 'ethernet', 'to': 'sw1#7'}},
                 {'carry': {'by': 'unit-a#3', 'through': 'ethernet', 'to': 'sw1#sfp'}},
                 {'measure': {'id': 'test-1', 'by': 'sam', 'of': 'unit-a#1', 'as': 'length', 'at': '2026-12-01',
                              'value': {'count': '42.3', 'unit': 'm'}}})
    f = found(panel24(), whole, switch, swx)
    check("a port its type declares is named, linked, at a face too, and measured, with no `specify` of the unit's", not f, f)
    f = found(bean('p-line', 'product', declare('p-line#1', feature='port'), declare('p-line#2', feature='port')),
              bean('p-series', 'product', {'refine': {'by': 'self', 'of': 'p-line'}}, declare('p-series#2', feature='jack')),
              bean('p-24', 'product', {'refine': {'by': 'self', 'of': 'p-series'}}),
              unit({'name': {'by': 'sam', 'of': 'unit-a#1', 'as': 'x'}}, {'name': {'by': 'sam', 'of': 'unit-a#2', 'as': 'y'}}, of='p-24'))
    check("...and one a broader product declares, through any chain of `refine`", not f, f)

    for what, beans, rule, says in (
            ("a name of a feature neither the unit nor its type has", [panel24(), unit({'name': {'by': 'sam', 'of': 'unit-a#9', 'as': 'x'}})],
             'valency', "unit-a specifies no feature `9`, nor does its type declare it: say what it is in its bean first"),
            ("a product's feature in a role that takes a body's", [panel24({'name': {'by': 'sam', 'of': 'panel-24#1', 'as': 'x'}})],
             'valency', 'panel-24 is a product, a sayable'),
            ("...and specified, as a body's is", [panel24(specify('panel-24#5', feature='jack'))], 'valency', 'a sayable'),
            ("a body's own feature declared", [bean('r1', 'rack', declare('r1#3', feature='jack'))], 'valency',
             "this role takes a feature of a product, as its type has it, and r1 is a rack"),
            ("a product's feature declared in another bean", [panel24(), bean('note', 'document', declare('panel-24#1', feature='jack'))],
             'valency', "what is said of a feature is said in its body's bean, panel-24"),
            ("...or by `self`", [bean('p-9', 'product', declare('self#1', feature='jack'))], 'valency', '`p-9#<feature>`'),
            ("a feature declared twice", [panel24(declare('panel-24#1', feature='port'))], 'valency', 'is declared at [1] already'),
            ("a value of a property declared of a feature", [panel24(declare('panel-24#1', **{'as': 'length'}, value={'count': '1', 'unit': 'm'}))],
             'valency', "`as`, `value`: a product's, and `of` names a feature of it"),
            ("what a feature is, said of the product itself", [bean('p-9', 'product', declare('self', feature='jack'))], 'valency',
             "`feature`: a feature's, and `of` names the product"),
            ("...a word of it beside a value", [bean('p-9', 'product', declare('self', **{'as': 'length'}, value={'count': '1', 'unit': 'm'},
                                                                               designation='X'))], 'valency', "`designation`: a feature's"),
            ("a value of no property named", [bean('p-9', 'product', declare('self', value={'count': '1', 'unit': 'm'}))], 'valency',
             '`as` is required of a value'),
            ("neither a value nor what a feature is", [bean('p-9', 'product', declare('self', **{'as': 'length'}))], 'valency',
             'one of value, result, feature, and only one'),
            ("a side of a kind that takes none", [bean('p-9', 'product', declare('p-9#1', feature='jack', side='int'))], 'valency',
             'a feature of kind jack takes none'),
            ("a type's feature named by a word a statement of its bean has", [bean('p-9', 'product', {'declare': {
                'id': 'lan', 'by': 'hpe', 'of': 'p-9#lan', 'feature': 'jack'}})], 'valency', 'are one set of words'),
            ("...and by a word a statement of a unit's bean has", [panel24(), unit({'name': {'id': 'earth', 'by': 'sam', 'of': 'self', 'as': 'x'}})],
             'valency', "its id `earth` is the name of a feature unit-a has by its type, `panel-24#earth`"),
            ("bytes measured of a machine's port: a feature bears what its body bears",
             [swx, bean('sw1', 'host', {'embody': {'by': 'self', 'of': 'sw-x'}},
                        {'measure': {'of': 'sw1#sfp', 'as': 'information', 'value': {'count': '2', 'unit': 'MBy'}}})],
             'bearer', 'is stated of sw1#sfp')):
        f = found(*beans)
        check(f"refused, once: {what}", alone(f, rule, says), f)
    f = found(panel24(), unit(specify('unit-a#1', id='1', feature='jack')))
    check("...and once where the unit's own `specify` has the word for its id", alone(f, 'valency', 'is the id of statement [2]'), f)
    J = engine.Judge(LAW, garden(panel24()))
    check("a bean judged before it is the garden's has its type's features too", set(J.features('unit-a', unit(specify('unit-a#x', feature='port'))))
          == {'1', '2', '3', 'earth', 'x'}, J.features('unit-a', unit()))
    f = found(bean('p-9', 'product', declare('self', **{'as': 'unknown'}, value={'count': '1', 'unit': 'm'})))
    check("...the property nobody said is `unknown`, as a required role is", not f, f)
    was = unit({'embody': {'id': 'old', 'by': 'self', 'of': 'sw-x', 'during': ENDED}}, {'name': {'by': 'sam', 'of': 'unit-a#sfp', 'as': 'up',
                                                                                         'during': ENDED}})
    f = found(panel24(), swx, was)
    check("what was said of a port of the model a unit had is kept when that model ends", not f, f)

    spot = {'at': 'hall#row-1', 'as': 'location'}
    key = bean('key', 'part', {'be': {'by': 'self', 'at': 'unit-a#3', 'as': 'location'}}, {'be': {'by': 'self', **spot}})
    f = found(panel24(), unit({'be': {'by': 'self', **spot}}), key)
    check("what is in a slot its type declares is in the unit's room: the two at one place stand", not f, f)
    f = found(panel24(), bean('unit-a', 'rack', {'be': {'by': 'self', **spot}}), key)
    check("...and at a position neither says, they are refused", alone(f, 'room', 'two beings are not in one room at once'), f)

    # ---- A READING: a feature's columns
    g = garden(panel24(), unit(specify('unit-a#2', feature='jack'), specify('unit-a#x', feature='port', count={'count': '24', 'unit': 'item'}),
                               specify('unit-a#long', feature='port', count={'count': '3', 'unit': 'm'})))
    F = engine.Judge(LAW, g).featured(now=True)
    got = {x: tuple(F.columns(x).values()) for x in ('unit-a#1', 'unit-a#2', 'unit-a#2/back/pair-1', 'unit-a#x', 'unit-a#long', 'unit-a#earth',
                                                     'panel-24#earth', 'unit-a#nine', 'unit-a', 'home-rack#u3', 'unit-a#2/', None)}
    none = (None,) * 4
    check("`describe` gives a feature, the body it is of, the type's it answers to, and how many alike it is, as a plain number",
          features.COLUMNS == ('feature', 'body', 'declared', 'count') and got == {
              'unit-a#1': ('unit-a#1', 'unit-a', 'panel-24#1', '1'), 'unit-a#2': ('unit-a#2', 'unit-a', 'panel-24#2', '1'),
              'unit-a#2/back/pair-1': ('unit-a#2', 'unit-a', 'panel-24#2/back/pair-1', '1'), 'unit-a#x': ('unit-a#x', 'unit-a', None, '24'),
              'unit-a#long': ('unit-a#long', 'unit-a', None, None), 'unit-a#earth': ('unit-a#earth', 'unit-a', 'panel-24#earth', '2'),
              'panel-24#earth': ('panel-24#earth', 'panel-24', None, '2'), 'unit-a#nine': none, 'unit-a': none, 'home-rack#u3': none,
              'unit-a#2/': none, None: none}, got)
    g2 = garden(swx, panel24(), unit({'embody': {'id': 'old', 'by': 'self', 'of': 'sw-x', 'during': ENDED}}))
    J = engine.Judge(LAW, g2)
    check("...as the garden says it now: the model a unit had gives it nothing", J.featured(now=True).columns('unit-a#sfp') == dict.fromkeys(
        features.COLUMNS) and J.body_of('unit-a#sfp', None) == 'unit-a', J.featured(now=True).of('unit-a'))

    # ---- AS BUILT
    check("a unit built as its type declares it is told of nothing: the same said again, less said, a face specified, a count in "
          "`item` beside one in `1`", not told(panel24(), unit(
              specify('unit-a#1', id='a', feature='jack', designation='T568B'), specify('unit-a#2', id='b', feature='jack'),
              specify('unit-a#3', id='c', feature='jack', designation='T568A'), specify('unit-a#3/back', id='d', feature='terminal'),
              specify('unit-a#earth', id='e', feature='terminal', count={'count': '2', 'unit': 'item'}))),
          told(panel24(), unit(specify('unit-a#earth', id='e', feature='terminal', count={'count': '2', 'unit': 'item'}))))
    ring = bean('ring', 'product', declare('ring#g', feature='groove', side='ext', profile='rect'), declare('ring#t', feature='thread', side='ext'))
    got = told(panel24(), ring, unit(
        specify('unit-a#1', id='p1', feature='jack', designation='T568A'), specify('unit-a#2', id='p2', feature='port'),
        specify('unit-a#4', id='p4', feature='jack'), specify('unit-a#earth', id='studs', feature='terminal', count={'count': '0', 'unit': 'item'})),
        bean('r1', 'part', {'embody': {'by': 'self', 'of': 'ring'}}, specify('r1#g', id='g1', feature='groove', side='int', profile='round'),
             specify('r1#t', id='t1', feature='thread', side='ext')))
    want = [('unit-a#p4.as-built', 'as built, unit-a#4 is a jack, and its type declares no feature of that name'),
            ('unit-a#p2.as-built', 'as built, unit-a#2 is a port, and its type declares panel-24#2 a jack'),
            ('r1#g1.as-built', 'as built, r1#g is on the side `int`, and its type declares ring#g on the side `ext`'),
            ('r1#g1.as-built', 'as built, r1#g has the profile `round`, and its type declares ring#g with the profile `rect`'),
            ('unit-a#p1.as-built', 'as built, unit-a#1 is designated `T568A`, and its type declares panel-24#1 `T568B`'),
            ('unit-a#studs.as-built', 'as built, unit-a#earth names 0 alike, and its type declares panel-24#earth as 2')]
    check("...and one built otherwise is told at its statement, each difference in its words: a feature its type has not, "
          "another kind, side, profile, designation, and a count of none", got == want, got)
    line = bean('p-line', 'product', declare('p-line#1', feature='port'))
    near = bean('p-24', 'product', {'refine': {'by': 'self', 'of': 'p-line'}}, declare('p-24#1', feature='jack'))
    check("...against the nearest product that declares it", not told(line, near, unit(specify('unit-a#1', id='a', feature='jack'), of='p-24'))
          and told(line, near, unit(specify('unit-a#1', id='a', feature='port'), of='p-24')) ==
          [('unit-a#a.as-built', 'as built, unit-a#1 is a port, and its type declares p-24#1 a jack')],
          told(line, near, unit(specify('unit-a#1', id='a', feature='port'), of='p-24')))
    got = told(line, bean('p-x', 'product', {'refine': {'by': 'self', 'of': 'p-line'}}), unit(specify('unit-a#7', id='a', feature='port'), of='p-x'))
    check("...and where only a broader one declares any", got == [('unit-a#a.as-built', 'as built, unit-a#7 is a port, and its type declares no '
                                                                   'feature of that name')], got)
    plain = bean('p-9', 'product', declare('self', **{'as': 'length'}, value={'count': '1', 'unit': 'm'}))
    check("...and nothing of a unit whose type declares no feature, nor of a body of no type",
          not told(plain, unit(specify('unit-a#1', id='a', feature='jack'), of='p-9'), bean('r2', 'rack', specify('r2#1', id='a', feature='jack'))))
    check("...nor against the model a unit had, nor for what it was specified as and is no more", not told(
        panel24(), swx, bean('unit-a', 'rack', {'embody': {'by': 'self', 'of': 'panel-24', 'during': ENDED}}, {'embody': {'by': 'self', 'of': 'sw-x'}},
                             specify('unit-a#sfp', id='a', feature='slot', count='4'), specify('unit-a#1', id='b', feature='port', during=ENDED))))
    # A QUALIFIER'S VALUE IS NO NAME: both beans hold statements whose ids are the words compared
    ids = [{'name': {'id': i, 'by': 'sam', 'of': 'self', 'as': i + '-x'}} for i in ('jack', '6203')]
    twin = bean('panel-24', 'product', declare('panel-24#1', feature='jack', designation='6203'), *ids)
    check("a kind and a designation are compared as they stand, though a statement has the word for its id",
          not told(twin, unit(specify('unit-a#1', id='a', feature='jack', designation='6203')))
          and not told(panel24(), unit(specify('unit-a#1', id='a', feature='jack'), *ids)),
          (told(twin, unit(specify('unit-a#1', id='a', feature='jack', designation='6203')))))
    # WHAT A STEP GAVE, AND A BEAN'S HEADER, ARE NOT READ AGAIN AS NAMES: here each bean holds a statement whose id is a bean's
    mine = {'name': {'id': 'unit-a', 'by': 'sam', 'of': 'self', 'as': 'x'}}
    got = told(panel24(), unit(specify('unit-a#9', id='p9', feature='jack'), mine))
    check("a column a step gives is read as it stands, though a statement of the bean has the word for its id",
          [r for r, _w in got] == ['unit-a#p9.as-built'], got)
    zed = bean('zed', 'person', {'own': {'by': 'theone', 'of': 'self'}}, {'name': {'id': 'zed', 'by': 'sam', 'of': 'self', 'as': 'Z'}})
    word = bean('lease', 'contract', {'agree': {'by': ['ada', 'zed'], 'of': 'self', 'through': 'spoken', 'at': '2026-10-01'}})
    J = engine.Judge(LAW, garden(zed, word))
    check("...and so is a bean's own id: a person whose word holds is not told of by `consent-holds`",
          not [t for t in expect.told(reckon.Judged(J), only=('consent-holds',))[0] if t.bean == 'zed'])
    loop = [bean('a1', 'rack', {'own': {'of': 'self', 'from': 'b1'}}),
            bean('b1', 'rack', {'own': {'id': 'b1', 'of': 'self', 'from': 'a1'}}), bean('c1', 'rack', {'own': {'of': 'b1', 'from': 'a1'}})]
    f = [x for x in found(*loop) if x[0] == 'order']
    check("...and an edge's ends: one loop written twice is told once each way", len(f) == 2, f)
    steps = [{'id': 'names', 'op': 'select', 'entries': 'name', 'where': [{'path': 'id', '=': 'zed'}]},
             {'id': 'own', 'op': 'describe', 'of': 'names', 'as': 'st'}, {'id': 'ids', 'op': 'gather', 'of': 'own', 'path': 'st.id', 'as': 'i'},
             {'id': 'whom', 'op': 'describe', 'of': 'names', 'at': 'of', 'as': 'w'},
             {'id': 'all', 'op': 'gather', 'of': 'whom', 'path': 'w.being', 'as': 'g'},
             {'id': 'each', 'op': 'describe', 'of': 'all', 'at': 'g.values', 'as': 'who'}]
    got = [w for _m, _p, w in reckon.told(reckon.Judged(J), {'steps': steps, 'tell': [
        {'of': 'ids', 'message': '{i.values:list}'}, {'of': 'each', 'message': '{who.being} is a {who.kind}, said at {who.place}'}]}, 'tell')[1]]
    check("...and a statement's own column, and what a `gather` gathered; what a `describe` describes is a name still, `self` its bean",
          got == ['zed', 'zed is a person, said at None'], got)
    OWN = law(verbs=(CASES['vocab'].get('verbs') or []) + [{'verb': 'guard', 'meaning': 'to watch over a thing', 'roles': {
        'by': {'shape': 'being'}}, 'qualifiers': {'watched': {'shape': 'being'}}, 'required': ['by']}])
    J = engine.Judge(OWN, garden(bean('r3', 'rack', {'guard': {'id': 'g', 'by': 'sam', 'watched': 'self'}})))
    steps = [{'id': 'g', 'op': 'select', 'entries': 'guard'}, {'id': 'all', 'op': 'gather', 'of': 'g', 'path': 'watched', 'as': 'w'}]
    got = [w for _m, _p, w in reckon.told(reckon.Judged(J), {'steps': steps, 'tell': [{'of': 'all', 'message': '{w.values:list}'}]}, 'tell')[1]]
    check("...but a qualifier that takes a being, as a garden's own verb may have, names one", got == ['r3'], got)
    odd = specify('unit-a#1', id='p1', feature='jack', designation='T568A')
    stays = {'contingent': {'id': 'stays', 'of': 'p1.as-built', 'why': 'wired so by its maker'}}
    check("it is silent once a person says it stays so, and told again when that word ends",
          not told(panel24(), unit(odd, stays)) and len(told(panel24(), unit(odd, {'contingent': dict(stays['contingent'], during=ENDED)}))) == 1
          and not found(panel24(), unit(odd, stays)), (told(panel24(), unit(odd, stays)), found(panel24(), unit(odd, stays))))

    # ---- A STORE: a unit kept as rows
    rule = {'rule': 'one-in-a-slot', 'says': 'one module is in a slot', 'reading': {'steps': [
        {'id': 'placed', 'op': 'select', 'entries': 'be'}, {'id': 'where', 'op': 'describe', 'of': 'placed', 'at': 'at', 'as': 'slot'},
        {'id': 'slots', 'op': 'select', 'of': 'where', 'where': [{'path': 'slot.declared', '∃': 'true'}]},
        {'id': 'pairs', 'op': 'overlap', 'of': 'slots', 'by': 'slot.feature', 'as': ['one', 'other']}],
        'refuse': [{'of': 'pairs', 'message': '{other.slot.body}: {one.by} and {other.by} in {other.slot.feature}, '
                                              '{other.slot.declared} × {other.slot.count}'}]}}
    kinds = {'rule': 'no-jack-here', 'says': 'a unit writes no jack its type has', 'reading': {'steps': [
        {'id': 'built', 'op': 'select', 'entries': 'specify'}, {'id': 'declared', 'op': 'select', 'entries': 'declare'},
        {'id': 'same', 'op': 'join', 'of': 'built', 'with': 'declared', 'on': {'feature': 'feature'}, 'keep': 'matched'}],
        'refuse': [{'of': 'same', 'message': '{of} is a {feature}'}]}}
    RL = law(rules=[rule, kinds])
    git = garden(panel24(*ids), unit(specify('unit-a#3', id='three', feature='jack'), *ids), bean('k1', 'part', {'be': {'by': 'k1', 'at': 'ap-1#3/front', 'as': 'order'}}),
                 bean('k2', 'part', {'be': {'by': 'k2', 'at': 'ap-1#3/back', 'as': 'order'}}))
    check("a garden's rule reads a feature's columns", not RL.problems(), RL.problems())
    s = store.Store(os.path.join(T, 'net.sqlite'), law=RL, garden=git)
    s.being('vol-a', 'volume')
    s.put('vol-a', 'read', {'id': 'scan', 'by': 'nas', 'from': 'vol-a', 'at': '2026-12-01T10:00:00+03:00'})
    s.being('ap-1', 'component')

    def put(being, verb, roles):
        try:
            return s.put(being, verb, roles, act='vol-a#scan'), None
        except store.StoreError as e:
            return None, str(e)
    early = put('ap-1', 'name', {'id': 'n0', 'by': 'sam', 'of': 'ap-1#1', 'as': 'x'})
    got = [put('ap-1', 'embody', {'id': 'model', 'by': 'ap-1', 'of': 'panel-24'}),
           put('ap-1', 'name', {'id': 'n1', 'by': 'sam', 'of': 'ap-1#1', 'as': 'x'}),
           put('ap-1', 'specify', {'id': 's2', 'of': 'ap-1#2', 'feature': 'jack'}),
           put('ap-1', 'measure', {'id': 'm1', 'by': 'sam', 'of': 'ap-1#2/front', 'as': 'length', 'value': {'count': '9', 'unit': 'm'}}),
           put('unit-a', 'carry', {'id': 'c1', 'by': 'unit-a#1', 'through': 'ethernet', 'to': 'ap-1#3'})]
    no = [put('ap-1', 'name', {'id': 'n2', 'by': 'sam', 'of': 'ap-1#9', 'as': 'x'}),
          put('panel-24', 'declare', {'id': 'd9', 'by': 'hpe', 'of': 'panel-24#1', 'as': 'length', 'value': {'count': '1', 'unit': 'm'}})]
    check("a store: a unit kept as rows has its type's features once a row says what it is one of, and no other",
          early[1] and 'specifies no feature' in early[1] and all(i and not e for i, e in got)
          and 'nor does its type declare it' in str(no[0][1]) and "a product's, and `of` names" in str(no[1][1]), (early, got, no))
    tell = lambda fs: sorted(tuple(x) for x in fs if x[0] != 'size' and tuple(x) not in BASE)       # noqa: E731
    keep, small = store.UNION_ROWS, store.check([s], law=RL, garden=git)
    store.UNION_ROWS = -1
    big = store.check([s], law=RL, garden=git)
    both = [('no-jack-here', 'ap-1[3] specify', 'ap-1#2 is a jack'), ('no-jack-here', 'unit-a[2] specify', 'unit-a#3 is a jack'),
            ('one-in-a-slot', 'k2[1] be', 'ap-1: k1 and k2 in ap-1#3, panel-24#3/back × 1')]
    check("...the check, small and large, finds there what the gate finds, by the rule over a feature's columns",
          tell(small) == tell(big) == both, (tell(small), tell(big)))
    s.bulk('declare', [('panel-24', {'by': 'hpe', 'of': 'panel-24#2', 'as': 'length', 'value': {'count': '1', 'unit': 'm'}})],
           act='vol-a#scan', beings=(), judge_every=0)
    worse = store.check([s], law=RL, garden=git)
    store.UNION_ROWS = keep
    check("...and names a row a load kept unjudged, its value declared of a feature",
          any(r == 'valency' and "a product's, and `of` names a feature of it" in m for r, _w, m in worse), worse)
    s.close()

    # ---- THE READERS
    bolt = bean('m8', 'product', declare('m8#shank', feature='thread', side='ext', count={'count': '1', 'unit': 'item'}))
    D = LAW.garden_drawing(garden(bolt, bean('b1', 'part', {'embody': {'by': 'self', 'of': 'm8'}}),
                                  bean('b2', 'part', {'embody': {'by': 'self', 'of': 'm8'}}, specify('b2#shank', feature='seat'))))
    check("a drawing holds the features a body's type declares, until the body specifies its own",
          D.nodes['b1'].features == {'shank': {'kind': 'thread', 'side': 'ext', 'count': '1'}}
          and D.nodes['b2'].features == {'shank': {'kind': 'seat'}}, (D.nodes['b1'].features, D.nodes['b2'].features))
    G, R = os.path.join(T, 'g'), os.path.join(T, 'release')
    grow.release(R)
    grow.garden(R, G)

    def put_bean(bid, kind, *statements):
        lines = '\n'.join('  - ' + x for x in statements)
        with open(os.path.join(G, 'beans', bid + '.md'), 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(f'---\nbean: {bid}\nkind: {kind}\ntitle: "{bid}"\nstatements:\n  - say: {{ by: sam, at: now }}\n{lines}\n'
                     f'---\nWords.\n')
    put_bean('panel-24', 'product', *[f'declare: {{ of: "panel-24#{n}", feature: jack }}' for n in range(1, 25)])
    put_bean('unit-a', 'component', 'embody: { by: self, of: panel-24 }', 'specify: { id: p3, of: "unit-a#3", feature: jack, designation: T568A }')
    r = subprocess.run([PY, 'bin/cursor.py', 'unit-a'], cwd=G, capture_output=True, text=True, encoding='utf-8')
    p = subprocess.run([PY, 'bin/cursor.py', 'panel-24'], cwd=G, capture_output=True, text=True, encoding='utf-8')
    check("the cursor shows a unit's features, those it reads of its type beside its own, and a type's",
          '  features #3 jack T568A\n' in r.stdout and 'and 11 more   [read of its type, panel-24]' in r.stdout
          and 'and 12 more\n' in p.stdout, r.stdout + r.stderr + p.stdout)
    with open(os.path.join(G, 'VOCAB.md'), 'w', encoding='utf-8', newline='') as fh:
        fh.write('---\nverbs:\n  - verb: declare\n    meaning: "a value a maker gives"\n    roles: { by: { shape: being }, of: { shape: being }, '
                 'as: { shape: row, table: properties } }\n    qualifiers: { value: { shape: quantity } }\n    required: [of, as]\n---\n# rows\n')
    moved = translate.between('4.21', '4.22', G)
    check("a garden older than core 4.22 gives its own `declare` up to the law's, whose `of` takes more now",
          moved == ['VOCAB.md'] and 'verb: declare' not in open(os.path.join(G, 'VOCAB.md'), encoding='utf-8').read(), moved)
finally:
    shutil.rmtree(T, ignore_errors=True)

print(f"\ncore_type_features: {len(FAILS)} failed")
sys.exit(1 if FAILS else 0)
