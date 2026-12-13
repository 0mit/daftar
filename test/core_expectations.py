#!/usr/bin/env python3
"""core_expectations — one grammar, one evaluator, and the two kinds a garden declares (core 4.31).

- the grammar: a garden's reading takes the columns `describe`, `gather`, `either`, `join`, `overlap`, `cycle` and `reach`
  give, as the law's rules do; a path no step gives is refused, in a bean's reading and in a rule's alike;
- the evaluator: one reading read by the gate's door and by bin/reckon.py gives the same members, in the same order, with
  the same columns — of a statement, of a being, of the manifest, at a commit, in a folder of its own, of a garden's unit;
- a rule a garden declares (VOCAB.md `rules`): the gate refuses by it, at its place, with its proof; over a store's union,
  small and large; a row that is no rule is refused by the law;
- an expectation (VOCAB.md `expectations`, and the law's): never a refusal; told by waiting, now and leads, for whoever
  keeps the being; silent once a person's own `meet`, `repair` or `contingent` of its name answers it, and told again when
  that answer has ended;
- the law's own, `consent-holds`: whom it tells, and whom it does not;
- rule order: a body placed at a feature is placed at that feature's body.

Run: python3 test/core_expectations.py   (0 = green)
"""
import copy, json, os, shutil, sqlite3, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for _p in (ROOT, os.path.join(ROOT, 'bin')):
    sys.path.insert(0, _p)
sys.path.append(os.path.join(ROOT, 'test'))           # after the root: test/core.py is a suite, not the core
import machine  # noqa: E402
machine.ensure()
import yaml  # noqa: E402
from core import engine, expect, lines, read, reckon  # noqa: E402
from core.law import Law  # noqa: E402
import grow  # noqa: E402
import store  # noqa: E402

FAILS = []
PY = sys.executable
CASES = read.data(os.path.join(ROOT, 'test', 'core-cases.yaml'))
T = tempfile.mkdtemp(prefix='core-expectations-')
SAY = {'say': {'by': 'sam', 'at': 'now'}}
OVER = {'of': 'time', 'to': '2026-11-30'}


def check(name, cond, detail=""):
    print(("PASS  " if cond else "FAIL  ") + name + ("" if cond else "  — " + str(detail)[-1800:]))
    if not cond:
        FAILS.append(name)


# ---------------------------------------------------------------------------------------------- what a garden declares
TWICE = {'rule': 'one-label', 'says': "a word is given as a nickname to one being alone in this garden",
         'reading': {'steps': [
             {'id': 'names', 'op': 'select', 'entries': 'name', 'where': [{'path': 'by', '=': 'nickname'}]},
             {'id': 'st', 'op': 'describe', 'of': 'names', 'as': 'st'},
             {'id': 'given', 'op': 'gather', 'of': 'st', 'by': 'as', 'path': 'of', 'as': 'held', 'last': 'true'},
             {'id': 'twice', 'op': 'select', 'of': 'given', 'where': [{'path': 'held.count', '≥': {'count': '2', 'unit': 'item'}}]}],
             'refuse': [{'of': 'twice', 'at': 'as', 'message': '{as} names {held.values:set}, told at {st.place}'}]}}
KNOWN = {'expectation': 'known-by-a-person', 'says': "where a machine is, a person said or read it themselves",
         'reading': {'steps': [
             {'id': 'places', 'op': 'select', 'entries': 'be', 'where': [{'path': 'as', '=': 'place'}]},
             {'id': 'st', 'op': 'describe', 'of': 'places', 'as': 'st'},
             {'id': 'says', 'op': 'select', 'entries': 'say'},
             {'id': 'named', 'op': 'describe', 'of': 'says', 'at': 'of', 'as': 'what'},
             {'id': 'unknown', 'op': 'join', 'of': 'st', 'with': 'named', 'on': {'st.place': 'what.place'}, 'keep': 'unmatched'}],
             'tell': [{'of': 'unknown', 'message': '{by} is at {at}, and no person has said so'}]}}
VOCAB = dict(CASES['vocab'], rules=[TWICE], expectations=[KNOWN])


def law_of(**more):
    return Law.load(('VOCAB.md', dict(CASES['vocab'], **more)))


LAW = Law.load(('VOCAB.md', VOCAB))


def bean(bid, *statements, kind='host', say=True, title=None):
    return engine.Bean(bid, header={'bean': bid, 'kind': kind, 'title': title or bid,
                                    'statements': ([SAY] if say else []) + list(statements)})


def garden(*beans):
    base = {bid: engine.Bean(bid, header={'bean': bid, 'kind': b['kind'], 'title': bid, 'statements': b['statements']})
            for bid, b in CASES['garden'].items()}
    return engine.Garden(dict(base, **{b.id: b for b in beans}), CASES['zone'],
                         files=['VOCAB.md', 'GARDEN.md', 'log/journal.md'], manifest={'gardener': 'sam'})


BASE = {tuple(f) for f in engine.Judge(LAW, garden()).run()}


def judged(*beans, law=LAW):
    return [f for f in engine.Judge(law, garden(*beans)).run() if tuple(f) not in BASE]


def told(*beans, law=LAW, only=None):
    """What the expectations tell of a garden in memory: its beans read as the engine's judge holds them."""
    return expect.told(reckon.Judged(engine.Judge(law, garden(*beans))), only)


try:
    # ------------------------------------------------------------------------------------------------ the grammar
    check("the law holds together with a garden's own rule and expectation",
          not [p for p in LAW.problems() if 'one-label' in str(p) or 'known-by' in str(p) or 'VOCAB.md' in p[1]
               or p[1] == 'core.yaml'], [p for p in LAW.problems()][:4])
    view = lines.law_view(LAW)
    base = [{'id': 'n', 'op': 'select', 'entries': 'need'}]

    def wrong(*steps, reading=None):
        r = reading or {'what': 'x', 'steps': base + list(steps)}
        return [m for _w, m in lines.reading_problems('v: reckon', r, view, LAW.verbs, LAW)]
    good = ({'id': 'w', 'op': 'describe', 'of': 'n', 'at': 'by', 'as': 'who'},
            {'id': 'p', 'op': 'select', 'of': 'w', 'where': [{'path': 'who.kind', '=': 'host'}, {'path': 'who.rung', '∄': 'true'}]},
            {'id': 'st', 'op': 'describe', 'of': 'p', 'as': 'st'},
            {'id': 'g', 'op': 'gather', 'of': 'st', 'by': 'st.bean', 'path': 'of', 'as': 'all', 'last': 'true'},
            {'id': 'f', 'op': 'select', 'of': 'g', 'where': [{'path': 'all.count', '≥': {'count': '1', 'unit': 'item'}}]},
            {'id': 'e', 'op': 'either', 'of': 'f', 'paths': ['interval', 'note'], 'as': 'found'},
            {'id': 'j', 'op': 'join', 'of': 'e', 'with': 'w', 'on': {'st.place': 'who.being'}, 'keep': 'both', 'as': ['a', 'b']},
            {'id': 'k', 'op': 'select', 'of': 'j', 'where': [{'path': 'a.found', '∃': 'true'}, {'path': 'b.who.kind', '∃': 'true'}]},
            {'id': 'o', 'op': 'overlap', 'of': 'st', 'by': 'by', 'as': ['x', 'y'], 'first': 'true'},
            {'id': 'ox', 'op': 'select', 'of': 'o', 'where': [{'path': 'x.st.place', '∃': 'true'}]},
            {'id': 'beans', 'op': 'select'},
            {'id': 'c', 'op': 'cycle', 'of': 'st', 'from': 'by', 'to': 'of', 'within': 'beans'},
            {'id': 'cs', 'op': 'select', 'of': 'c', 'where': [{'path': 'start', '∃': 'true'}, {'path': 'st.bean', '∃': 'true'}]},
            {'id': 'r', 'op': 'reach', 'of': 'st', 'at': 'by', 'through': 'n', 'from': 'by', 'to': 'of'},
            {'id': 'rs', 'op': 'select', 'of': 'r', 'where': [{'path': 'reached', '∃': 'true'}]},
            {'id': 'u', 'op': 'union', 'of': 'st', 'with': 'p'},
            {'id': 'us', 'op': 'select', 'of': 'u', 'where': [{'path': 'who.kind', '∃': 'true'}]},
            {'id': 'deep', 'op': 'describe', 'of': 'st', 'at': 'st.bean>own.by', 'as': 'owner'})
    check("a garden's reading takes the columns every step gives, under the names it gives them", wrong(*good) == [], wrong(*good))
    for name, step, says in (
            ("a column `describe` does not give", dict(good[1], where=[{'path': 'who.age', '=': 'x'}]), '`age` is no column of `who`'),
            ("what `describe` describes", dict(good[0], at='bty'), '`bty` is no role or key'),
            ("what `gather` groups by", dict(good[3], of='n', by='st.bean'), '`st.bean` is no role or key'),
            ("...and gathers", dict(good[3], of='n', by='by', path='off'), '`off` is no role or key'),
            ("a path of `either`", dict(good[5], of='n', paths=['note', 'nott']), '`nott` is no role or key'),
            ("a column of the first of two sets they are joined on", dict(good[6], of='n', on={'bye': 'by'}, **{'with': 'n'}), '`bye` is no role or key'),
            ("...and of the second", dict(good[6], of='n', on={'by': 'wo.being'}, **{'with': 'n'}), '`wo.being` is no role or key'),
            ("an end of a walk's edge", dict(good[11], of='n', to='off', within='n'), '`off` is no role or key'),
            ("what `first` groups by", {'id': 'w', 'op': 'first', 'of': 'n', 'by': 'whose'}, '`whose` is no role or key'),
            ("a bean's word of today's", {'id': 'w', 'op': 'describe', 'of': 'n', 'at': 'by>genos', 'as': 'x'}, "reads today's words")):
        steps = ([good[0]] if name.startswith('a column `describe`') else []) + [step]
        got = wrong(*steps)
        check(f"...and one no step gives is refused: {name}", any(says in m for m in got), got)
    got = wrong({'id': 'r', 'op': 'reach', 'of': 'n', 'at': 'by', 'through': 'n', 'from': 'by', 'to': 'of'},
                {'id': 'x', 'op': 'select', 'of': 'r', 'where': [{'path': 'by', '∃': 'true'}]})
    check("...and what `reach` gives holds its own columns and no statement's", any('and no `by`' in m for m in got), got)
    rule = {'steps': TWICE['reading']['steps'], 'refuse': [{'of': 'twice', 'message': '{held.valeus}'}]}
    got = [t for _l, t in reckon.check_rule('r.reading', rule, view, LAW)]
    check("a rule's reading is judged alike, and the words of its refusal too", any('`valeus` is no column of `held`' in t for t in got), got)
    broken = copy.deepcopy(LAW.readings['order'])
    broken['steps'][3]['at'] = 'byy'
    got = [t for _l, t in reckon.check_rule('rules[order].reading', broken, view, LAW)]
    check("...and the law's own rules", any('`byy`' in t for t in got) and not [
        t for _l, t in reckon.check_rule('rules[order].reading', LAW.readings['order'], view, LAW)], got)

    # ------------------------------------------------------------------------------------------------ a garden's rule
    nick = lambda bid, sid='nick', **k: {'name': dict({'id': sid, 'by': 'nickname', 'of': 'self', 'as': 'pot-one'}, **k)}
    got = judged(bean('y1', nick('y1')), bean('y2', nick('y2')))
    check("a rule a garden declares refuses in the gate, at its place and in its words",
          [tuple(f) for f in got] == [('one-label', 'y2[1] name.as', 'pot-one names y1, y2, told at y2[1] name')], got)
    check("...with the statements it rests on", got and set(got[0].proof) == {'y1[1] name', 'y2[1] name'}, got and got[0].proof)
    check("...and says nothing where none is, nor of a name that has ended", not judged(bean('y1', nick('y1'))) and not judged(
        bean('y1', nick('y1', during=OVER)), bean('y2', nick('y2'))), judged(bean('y1', nick('y1', during=OVER)), bean('y2', nick('y2'))))
    for name, more, says in (
            ("a rule of a name the law has", {'rules': [dict(TWICE, rule='order')]}, 'is a rule or an expectation already'),
            ("two rows of one name", {'rules': [TWICE], 'expectations': [dict(KNOWN, expectation='one-label')]}, 'is a rule or an expectation already'),
            ("an expectation of a name a statement's key has", {'expectations': [dict(KNOWN, expectation='during')]}, 'is a key a statement carries'),
            ("a name that is no word", {'rules': [dict(TWICE, rule='One Label')]}, 'is one word in kebab-case'),
            ("a rule with no reason", {'rules': [{k: v for k, v in TWICE.items() if k != 'says'}]}, 'holds its reason'),
            ("a field no rule has", {'rules': [dict(TWICE, severity='warning')]}, 'severity: no field of a row of `rules`'),
            ("a rule that tells and refuses nothing", {'rules': [dict(TWICE, reading=KNOWN['reading'])]}, "is not what a rule's reading holds"),
            ("an expectation that refuses", {'expectations': [dict(KNOWN, reading=TWICE['reading'])]}, "is not what an expectation's reading holds"),
            ("a rule of the clock", {'rules': [dict(TWICE, reading=dict(TWICE['reading'], inputs=[
                {'name': 'today', 'origin': {'act': 'read', 'nature': 'soma', 'by': 'reader'}}]))]}, "takes the law's tables"),
            ("a rule of a store", {'rules': [dict(TWICE, reading={'steps': [{'id': 'x', 'op': 'select', 'kind': 'host', 'store': 'any'}],
                                                                  'refuse': [{'of': 'x', 'message': 'x'}]})]}, 'the same on every host'),
            ("a refusal with no place to tell it at", {'rules': [dict(TWICE, reading={'steps': TWICE['reading']['steps'] + [
                {'id': 'r', 'op': 'reach', 'of': 'names', 'at': 'of', 'through': 'names', 'from': 'of', 'to': 'by'}],
                'refuse': [{'of': 'r', 'message': '{start}'}]})]}, 'no place to tell them at')):
        got = law_of(**more).problems()
        check(f"the law refuses {name}", any(f[0] == 'law' and says in f[2] for f in got), [f for f in got if 'VOCAB' in f[1]][:3])
    clock = dict(KNOWN, reading=dict(KNOWN['reading'], inputs=[{'name': 'today', 'origin': {'act': 'read', 'nature': 'soma', 'by': 'reader'}}]))
    check("...and an expectation may read the clock, which refuses nothing", not [f for f in law_of(expectations=[clock]).problems()
                                                                                if 'VOCAB' in f[1]])
    later = dict(TWICE, rule='after-it', reading={'inputs': [{'name': 'twice', 'from': {'rule': 'one-label', 'step': 'twice'}}],
                                                  'steps': [{'id': 'again', 'op': 'select', 'of': 'twice'}],
                                                  'refuse': [{'of': 'again', 'message': 'again {as} {held.count}'}]})
    L2 = law_of(rules=[TWICE, later])
    got = judged(bean('y1', nick('y1')), bean('y2', nick('y2')), law=L2)
    check("a garden's rule takes a step of a rule before it, its columns known", not [p for p in L2.problems() if 'after-it' in str(p)]
          and [f[:2] for f in got if f[0] == 'after-it'] == [('after-it', 'y2[1] name')], (got, [p for p in L2.problems() if 'after' in str(p)]))

    stone = {'unit': '[stone_av]', 'name': 'stone', 'quantity': 'mass', 'factor': ['635029318', '100000000']}
    LM = law_of(units=[stone], rules=[{'rule': 'not-so-heavy', 'says': 'what a shelf bears', 'reading': {'steps': [
        {'id': 'm', 'op': 'select', 'entries': 'measure', 'where': [{'path': 'value', '>': {'count': '12', 'unit': 'kg'}}]}],
        'refuse': [{'of': 'm', 'message': 'too heavy for the shelf'}]}}])
    heavy = lambda n: bean('y7', {'measure': {'of': 'self', 'as': 'mass', 'value': {'count': n, 'unit': '[stone_av]'}}})
    got = [judged(heavy(n), law=LM) for n in ('2', '1')]
    check("a garden's rule weighs by the garden's own units, whatever garden this tool is of", [[f[0] for f in g] for g in got]
          == [['not-so-heavy'], []], got)

    # ------------------------------------------------------------------------------------------------ an expectation
    box = lambda *more, **k: bean('y3', {'be': dict({'id': 'where', 'by': 'self', 'at': 'home-rack', 'as': 'place'}, **k)}, *more)
    only = {'known-by-a-person'}
    got, unread = told(box(), only=only)
    mine = [t for t in got if t.bean == 'y3']
    check("what is not as expected is told, by the name an answer is of, at its place, with what it rests on; and the gate "
          "refuses nothing for it", [(t.ref, t.place, t.words, t.proof[0]) for t in mine] == [
              ('y3#where.known-by-a-person', 'y3[1] be', 'self is at home-rack, and no person has said so', 'y3[1] be')]
          and not unread and not judged(box()), (mine, judged(box())))
    say = {'say': {'by': 'sam', 'of': ['where'], 'at': 'now'}}
    check("...and met as the garden comes to be as it expects: a person says it", not [
        t for t in told(box(say), only=only)[0] if t.bean == 'y3'])
    for verb, roles in (('meet', {'by': 'sam'}), ('repair', {'by': 'sam'}), ('contingent', {})):
        ans = {verb: dict(roles, id='seen', of='where.known-by-a-person')}
        mine_ = {'say': {'by': 'sam', 'of': ['seen'], 'at': 'now'}}
        agents = {'derive': {'by': 'ada', 'from': ['y3#where'], 'of': ['seen'], 'at': 'now'}}
        n = [t for t in told(box(ans, mine_), only=only)[0] if t.bean == 'y3']
        ended = [t for t in told(box({verb: dict(ans[verb], during=OVER)}, mine_), only=only)[0] if t.bean == 'y3']
        ref = judged(box(ans, mine_))
        check(f"a person's own `{verb}` of its name answers it, the gate takes it, and it is told again once that has ended",
              not n and not ref and len(ended) == 1, (n, ref, ended))
        if verb != 'meet':                # a need met by a person is known by their say (rule knowing)
            n = [t for t in told(box(ans, agents), only=only)[0] if t.bean == 'y3']
            check(f"...and one only an agent's act knows answers nothing, and is said beside it", len(n) == 1 and n[0].answered == (
                (verb, 'y3[2] ' + verb),), n)
    other = bean('y4', {'contingent': {'id': 'seen', 'of': 'y3#where.known-by-a-person'}})
    check("...and one in another bean names it whole", not [t for t in told(box(), other, only=only)[0] if t.bean == 'y3']
          and not judged(box(), other), judged(box(), other))
    got = judged(box({'contingent': {'of': 'where.known-by-nobody'}}))
    check("an answer to what no expectation expects is refused, naming those there are",
          len(got) == 1 and got[0][0] == 'valency' and 'no expectation' in got[0][2] and 'consent-holds' in got[0][2], got)
    got = judged(box({'contingent': {'of': 'wher.known-by-a-person'}}))
    check("...and one of no statement", len(got) == 1 and got[0][0] == 'valency', got)
    got = judged(box({'say': {'by': 'sam', 'of': ['where.known-by-a-person'], 'at': 'now'}}))
    check("...and the name in a role that is no answer", got and got[0][0] == 'valency', got)
    n = [t for t in told(bean('y3', {'be': {'by': 'self', 'at': 'home-rack', 'as': 'place'}}), only=only)[0] if t.bean == 'y3']
    check("a statement with no id is told, with no name to answer it by", len(n) == 1 and n[0].ref is None, n)
    bad = law_of(expectations=[dict(KNOWN, reading={'steps': [
        {'id': 'm', 'op': 'select', 'entries': 'measure'}, {'id': 'least', 'op': 'min', 'of': 'm', 'path': 'value'},
        {'id': 'all', 'op': 'select', 'entries': 'be'}], 'tell': [{'of': 'all', 'message': 'x'}]})])
    got, unread = told(box(), law=bad)
    check("an expectation whose reading cannot be read is said so, and the others are read", set(unread) <= {'known-by-a-person'}
          and not [f for f in judged(box(), law=bad) if f[0] == 'known-by-a-person'], unread)

    # ------------------------------------------------------------------------------------------------ the law's own
    C = {'consent-holds'}
    person = lambda bid, *st, **k: bean(bid, *st, kind='person', **k)
    word = lambda who, **k: {'agree': dict({'id': f'{who}-word', 'by': [who], 'as': 'kept'}, **k)}
    deal = lambda *st: bean('deal', *st, kind='contract')
    who = lambda *b: [t.ref for t in told(*b, only=C)[0] if t.bean in ('cal', 'p-0a1b2c3d', 'sam')]
    check("consent-holds tells nobody whose word holds, nor the gardener", who(person('cal'), deal(word('cal'))) == [],
          who(person('cal'), deal(word('cal'))))
    got = told(person('cal'), deal(word('cal', during=OVER)), only=C)[0]
    got = [t for t in got if t.bean == 'cal']
    check("...it tells who is kept by name once their every word has ended, whole, and the gate refuses nothing",
          [(t.ref, t.place) for t in got] == [('cal.consent-holds', 'cal')] and 'no word of theirs holds now' in got[0].words
          and not judged(person('cal'), deal(word('cal', during=OVER))), (got, judged(person('cal'), deal(word('cal', during=OVER)))))
    check("...and not one who agrees again, or agrees to another", who(person('cal'), deal(
        word('cal', during=OVER), {'agree': {'id': 'again', 'by': ['ben', 'cal'], 'as': 'kept'}})) == [])
    check("...but one whose other word they declined", who(person('cal'), deal(
        word('cal', during=OVER), {'agree': {'id': 'again', 'by': ['cal'], 'as': 'kept'}}, {'decline': {'by': 'cal', 'of': 'again'}})) == ['cal.consent-holds'])
    check("...and not the gardener of a garden met here", who(person('cal'), deal(word('cal', during=OVER)), bean(
        'theirs', {'own': {'by': 'cal', 'of': 'self'}}, kind='garden')) == [])
    check("...but once that garden is theirs no more", who(person('cal'), bean(
        'theirs', {'own': {'by': 'cal', 'of': 'self', 'during': OVER}}, kind='garden')) == ['cal.consent-holds'])
    check("...and not one written under an opaque id", who(person('p-0a1b2c3d'), deal(word('p-0a1b2c3d', during=OVER))) == [])
    check("...but one whose title under it says a name", who(person('p-0a1b2c3d', title='Cal'), deal(
        word('p-0a1b2c3d', during=OVER))) == ['p-0a1b2c3d.consent-holds'])
    stay = bean('note', {'contingent': {'id': 'stays', 'of': 'cal.consent-holds', 'why': 'an ended job of a public builder'}}, kind='document')
    check("...and a person says they stay as they are: a bean whole is answered by `<bean>.<expectation>`",
          who(person('cal'), deal(word('cal', during=OVER)), stay) == [] and not judged(person('cal'), deal(
              word('cal', during=OVER)), stay), judged(person('cal'), deal(word('cal', during=OVER)), stay))

    # ------------------------------------------------------------------------------------------------ rule order, a feature
    slot = {'specify': {'of': 'y5#bay', 'feature': 'slot'}}
    at = lambda bid, x: {'be': {'by': 'self', 'at': x, 'as': 'place'}}
    got = judged(bean('y5', slot, at('y5', 'y5#bay'), kind='rack'))
    check("a body placed at a feature of its own is at itself", [f[:2] for f in got] == [('order', 'y5[2] be')], got)
    got = judged(bean('y5', slot, at('y5', 'y6'), kind='rack'), bean('y6', at('y6', 'y5#bay/front'), kind='rack'))
    check("...and two, one at a face of the other's feature, are at themselves through each other",
          sorted(f[:2] for f in got if f[0] == 'order') == [('order', 'y5[2] be'), ('order', 'y6[1] be')], got)
    got = judged(bean('y5', slot, kind='rack'), bean('y6', at('y6', 'y5#bay'), kind='rack'))
    check("...and one at another's feature is at that body, which is no loop", not got, got)

    # ------------------------------------------------------------------------------------------------ a garden on disk
    REL = grow.release(os.path.join(T, 'release'))
    G = os.path.join(T, 'garden')
    r = grow.garden(REL, G, 'sam', '--gardener-name', 'Sam')
    check("a garden grows, kept by sam", r.returncode == 0, r.out[-600:])

    def write(rel, text):
        p = os.path.join(G, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(text)

    def doc(bid, kind, *statements, rel=None):
        write(rel or f'beans/{bid}.md', '---\n' + yaml.safe_dump(
            {'bean': bid, 'kind': kind, 'title': f'{bid} — a thing', 'statements': list(statements)}, allow_unicode=True,
            sort_keys=False, width=1000) + f'---\n{bid}, in the test.\n')

    def daftar(*a):
        return grow.run(PY, *a, cwd=G)

    def save(what, *body):
        return grow.run(PY, 'bin/save.py', 'sam', what, '--body', *body, cwd=G)
    vocab = read.document(os.path.join(G, 'VOCAB.md'))[0] or {}
    vocab.update(namespaces=[{'namespace': 'nickname', 'meaning': 'what a house calls a thing'}], rules=[TWICE], expectations=[KNOWN],
                 units=[{'unit': '[stone_av]', 'name': 'stone', 'quantity': 'mass', 'factor': ['635029318', '100000000']}])
    write('VOCAB.md', '---\n' + yaml.safe_dump(vocab, allow_unicode=True, sort_keys=False, width=1000) + '---\nThe rows.\n')
    doc('shelf', 'host', SAY, {'own': {'by': 'sam', 'of': 'self'}}, nick('shelf'))
    doc('box', 'host', SAY, {'own': {'by': 'firm', 'of': 'self'}}, {'be': {'id': 'where', 'by': 'self', 'at': 'shelf', 'as': 'place'}})
    doc('crate', 'host', SAY, {'own': {'by': 'sam', 'of': 'self'}}, {'need': {'id': 'bottles', 'by': 'self', 'of': {'count': '2', 'unit': '[stone_av]'}}},
        rel='beans/kitchen/crate.md')
    STEPS = {'what': 'the statements of a place, each with its columns', 'steps': [
        {'id': 'own', 'op': 'select', 'entries': 'own'},
        {'id': 'st', 'op': 'describe', 'of': 'own', 'as': 'st'},
        {'id': 'who', 'op': 'describe', 'of': 'st', 'at': 'by', 'as': 'who'},
        {'id': 'all', 'op': 'gather', 'of': 'who', 'by': 'by', 'path': 'st.bean', 'as': 'all', 'last': 'true'}]}
    MORE = {'what': 'the gardener, as the manifest names them, and a need weighed in a unit of the garden', 'inputs': [
        {'name': 'manifest', 'origin': {'act': 'say', 'nature': 'sayable', 'by': 'law'}}], 'steps': [
        {'id': 'keeper', 'op': 'select', 'of': 'manifest', 'where': [{'path': 'key', '=': 'gardener'}, {'path': 'value', '=': 'sam'}]},
        {'id': 'needs', 'op': 'select', 'entries': 'need'},
        {'id': 'many', 'op': 'select', 'of': 'needs', 'where': [{'path': 'of', '≥': {'count': '12', 'unit': 'kg'}}]},
        {'id': 'both', 'op': 'union', 'of': 'many', 'with': 'keeper'}]}
    doc('firm', 'org', SAY, {'answer': {'by': 'sam', 'of': 'self', 'as': 'keeping'}})
    doc('readings', 'document', SAY, {'reckon': {'id': 'owned', 'reading': STEPS}}, {'reckon': {'id': 'more', 'reading': MORE}})
    r = save('the garden, its rule, what it expects and its readings',
             '- action: RULE-CHANGE, [[shelf]], [[box]], [[crate]], [[firm]], [[readings]], a rule, an expectation and a unit of the garden\n'
             '- ratified_by: sam, for this test')
    check("a garden with a rule, an expectation and a reading of every column is saved by its own gate", r.returncode == 0, r.out[-1500:])

    ask = os.path.join(T, 'ask.py')
    with open(ask, 'w', encoding='utf-8') as fh:
        fh.write('''import json, os, sys
R = sys.argv[1]
sys.path[:0] = [R, os.path.join(R, 'bin')]
from core import engine, judge, lines, reckon
import subprocess
out = {}
J = engine.Judge(judge.garden_law(R), engine.Garden.read(R))
g = reckon.Garden(R)
head = subprocess.run(['git', '-C', R, 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()
at = reckon.Garden(R, reckon.Pin(head, '2026-12-01T00:00Z', None))
row = lambda ms: [[m.id, m.place, m.bean, {k: v for k, v in m.node.items() if k != 'note'}, list(m.proof)] for m in map(reckon.as_row, ms)]
for key in ('owned', 'more'):
    entry = next(r['reading'] for _i, v, r in J.G.beans['readings'].items if v == 'reckon' and r['id'] == key)
    for name, garden in (('gate', reckon.Judged(J)), ('tool', g), ('pinned', at)):
        rk = reckon.Reckoner(garden)
        rk.every = True
        rk.run(lines.as_read(entry))
        out[key + ' ' + name] = row(rk.env['all' if key == 'owned' else 'both'])
    out[key + ' door'] = reckon.select(f'readings#{key}', root=R)
print(json.dumps(out))
''')
    r = grow.run(PY, ask, G, cwd=G)
    got = json.loads(r.out[r.out.index('{'):]) if r.returncode == 0 else {}
    own = got.get('owned gate') or []
    check("one evaluator: a reading gives the gate's door, the tool's and a commit's the same members, places and columns",
          own and own == got['owned tool'] == got['owned pinned']
          and any((m[3].get('st') or {}).get('place') == m[1] and m[3]['who']['kind'] == 'person' for m in own),
          (r.out[-900:] if not got else '', got.get('owned door'), [m[0] for m in own], own == got.get('owned tool'),
           [(a, b) for a, b in zip(own, got.get('owned pinned') or []) if a != b][:1]))
    last = next((m for m in own if m[3].get('by') == 'sam'), None)
    check("...a group's last member standing for it, a bean in a folder of its own among them",
          last and last[3]['all']['values'] == ['agents-work', 'shelf', 'crate'] and last[1].startswith('crate['),
          last and (last[1], last[3]['all']))
    check("...and a bean's own reading begins at the documents of `beans/` itself, as it did: what a grant of it covers is no wider",
          got.get('owned door') == ['shelf:own[0]', 'box:own[0]', 'sam:own[0]'], got.get('owned door'))
    more = got.get('more gate') or []
    check("...and the manifest's value and a unit of the garden's own, read alike",
          [m[0] for m in more] == ['crate:need[bottles]', 'law:manifest[gardener]'] and more == got['more tool'] == got['more pinned'],
          (more == got.get('more tool'), got.get('more pinned')))

    r = daftar('bin/waiting.py', '--expected', '--json')
    got = json.loads(r.out[r.out.index('['):]) if '[' in r.out else None
    check("waiting reads what is expected and not so, for whoever keeps the being, of an organisation's whoever keeps that", got and [(x['ref'], x['for']) for x in got] == [
        ('box#where.known-by-a-person', ['sam'])], r.out[-800:])
    r = daftar('bin/waiting.py')
    check("...and says it after the needs, with how it is answered", 'expected, and not so: known-by-a-person, 1' in r.out
          and '`contingent`' in r.out, r.out[-900:])
    r = daftar('bin/waiting.py', '--expected', 'known-by-nobody')
    check("...and refuses a name no expectation has", r.returncode != 0 and 'is no expectation' in r.out, r.out[-400:])
    r = daftar('bin/now.py')
    check("now says how many, and names the first", 'known-by-a-person: 1 — box#where.known-by-a-person' in r.out, r.out[-900:])
    r = daftar('bin/leads.py', '--json')
    got = [x for x in json.loads(r.out[r.out.index('['):]) if x['kind'] == 'expectation']
    check("leads gives one lead an expectation, with each member", [(x['for'], x['about'], x['count'], x['members'][0]['ref']) for x in got]
          == [('sam', 'known-by-a-person', 1, 'box#where.known-by-a-person')], got)
    r = daftar('bin/why.py', 'known-by-a-person', 'box[2] be')
    check("why says what is told rests on, and the expectation's reason", r.returncode == 0 and 'box[2] be: {' in r.out
          and 'a person said or read it' in r.out, r.out[-700:])
    r = daftar('bin/rules.py')
    check("rules lists a garden's rule and what is expected, the law's and the garden's", all(x in r.out for x in (
        'one-label', 'known-by-a-person', 'consent-holds')), r.out[-600:])

    doc('tray', 'host', SAY, {'own': {'by': 'sam', 'of': 'self'}}, nick('tray'))
    r = save('a second one of that name', '- action: [[tray]]')
    check("the gate refuses a commit its garden's own rule refuses", r.returncode != 0 and 'one-label' in r.out and 'pot-one names' in r.out, r.out[-900:])
    r = daftar('bin/why.py', 'one-label', 'tray[2] name.as')
    check("...and why says what the refusal rests on", r.returncode == 0 and 'shelf[2] name: {' in r.out and 'to one being alone' in r.out, r.out[-700:])
    os.remove(os.path.join(G, 'beans', 'tray.md'))

    text = open(os.path.join(G, 'beans', 'box.md'), encoding='utf-8').read()
    write('beans/box.md', text.replace('---\nbox, in', '- contingent:\n    id: stays\n    of: where.known-by-a-person\n    why: the shelf is in plain sight\n'
                                       '- say:\n    by: sam\n    of: [stays]\n    at: now\n---\nbox, in'))
    r = save('seen, and kept', '- action: [[box]] stays, as sam says')
    check("a person's answer is saved by the gate", r.returncode == 0, r.out[-900:])
    r = daftar('bin/waiting.py', '--expected')
    r2 = daftar('bin/now.py')
    check("...and it is told no more", 'expected, and so' in r.out and 'known-by-a-person' not in r2.out, (r.out[-400:], r2.out[-400:]))

    place = {'be': {'id': 'where', 'by': 'self', 'at': 'shelf', 'as': 'place'}}
    doc('tub', 'host', SAY, {'own': {'by': 'sam', 'of': 'self'}}, place, rel='beans/kitchen/tub.md')
    doc('vat', 'host', SAY, {'own': {'by': 'sam', 'of': 'self'}}, place, rel='mappings/vat.md')
    r = daftar('bin/waiting.py', '--expected', '--json')
    got = json.loads(r.out[r.out.index('['):]) if '[' in r.out else None
    check("an expectation reads every document the gate judges: one in a folder of beans/, and one of mappings/",
          got and [x['ref'] for x in got] == ['tub#where.known-by-a-person', 'vat#where.known-by-a-person'], r.out[-700:])

    # ------------------------------------------------------------------------------------------------ a store's union
    made = []

    def union(*rows, beans=(), law=LAW):
        """What a store holding `rows` adds to git's findings: judged whole by the engine, and at size by the SQL."""
        base = {tuple(f) for f in engine.Judge(law, garden(*beans)).run()}
        made.append(1)
        s = store.Store(os.path.join(T, f"u{len(made)}.sqlite"), law=law, garden=garden(*beans))
        s.being('scan-0', 'document')
        s.put('scan-0', 'say', {'id': 's0', 'by': 'sam', 'at': '2026-10-01T09:00:00+03:30'}, judge=False)
        for being, kind, verb, roles in rows:
            s.being(being, kind)
            s.put(being, verb, dict(roles), act='scan-0#s0')
        keep, out_, size = store.UNION_ROWS, [], []
        for most in (keep, 0):
            store.UNION_ROWS = most
            with store.one_snapshot([s]):
                got = store._check([s], garden(*beans), law, base)
            out_.append(sorted(tuple(f) for f in got if f[0] != 'size'))
            size.append(' '.join(f[2] for f in got if f[0] == 'size'))
        store.UNION_ROWS = keep
        return out_[0], out_[1], size[1]
    FIRST = {'rule': 'one-nickname', 'says': "a word is given as a nickname to one being alone", 'reading': {'steps': [
        {'id': 'names', 'op': 'select', 'entries': 'name', 'where': [{'path': 'by', '=': 'nickname'}]},
        {'id': 'st', 'op': 'describe', 'of': 'names', 'as': 'st'},
        {'id': 'pairs', 'op': 'overlap', 'of': 'st', 'by': 'as', 'as': ['one', 'two'], 'first': 'true'}],
        'refuse': [{'of': 'pairs', 'message': '{two.as} names {one.st.bean} already'}]}}
    LS = law_of(rules=[FIRST])
    tub = ('tub', 'host', 'name', {'id': 'nick', 'by': 'nickname', 'of': 'self', 'as': 'pot-one'})
    small, large, size = union(tub, beans=(bean('y1', nick('y1')),), law=LS)
    check("a garden's rule holds over a store's union, judged whole and by its SQL alike", [f[0] for f in small] == ['one-nickname']
          and small == large and 'one-nickname' in size, (small, large, size[:600]))
    small, large, size = union(tub, beans=(bean('y1', nick('y1')),))
    check("...and one whose steps have no SQL form is said so, and not judged at that size", [f[0] for f in small] == ['one-label']
          and not large and "one-label's reading has no SQL form" in size, (small, large, size[-500:]))
    small, large, size = union(('y6', 'rack', 'be', {'id': 'where', 'by': 'self', 'at': 'y5#bay', 'as': 'place'}),
                               beans=(bean('y5', slot, at('y5', 'y6'), kind='rack'), bean('y6', kind='rack')))
    check("...and a body at a feature of one that is at it is found by both", small and {f[0] for f in small} == {'order'}
          and small == large, (small, large))
finally:
    shutil.rmtree(T, ignore_errors=True)

print(f"core_expectations: {len(FAILS)} failed")
sys.exit(1 if FAILS else 0)
