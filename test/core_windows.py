#!/usr/bin/env python3
"""core_windows — a statement's window, `during` (core 4.30): what has ended is kept, and stands in nobody's way.

- the law: `during` beside the roles, an extent; a knowing act's `of` may name it alone, `<id>.during`; `select` takes
  `during: ever`;
- the gate, beyond test/core-cases.yaml: a unit classed through the product it embodies now (rule bearer), a host's room freed by what
  left it, an offer ended before a person forbade it, a person's word that has ended, a row only an ended statement uses;
- a commit: a window closed with no act, with an act that names it, the whole statement or nothing; the end corrected,
  and taken back; a statement changed besides; a place left is no future whereabouts;
- the readers, over a grown garden: a reading, a path, `during: ever`, a reading as known before the end was;
  waiting, leads, the cursor, the in-force reader, a grant, a hub's key, a bean's terms, the ledger;
- a store: a row kept with its window, one ended in it, one still to come refused, a relation made by an earlier release;
  the union's reading the same small and large; a name that ended free again; a tool's own SQL.

Run: python3 test/core_windows.py   (0 = green)
"""
import datetime, os, shutil, sqlite3, subprocess, sys, tempfile, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for _p in (ROOT, os.path.join(ROOT, 'bin')):
    sys.path.insert(0, _p)
sys.path.append(os.path.join(ROOT, 'test'))           # after the root: test/core.py is a suite, not the core
import machine  # noqa: E402
machine.ensure()
from core import engine, read  # noqa: E402
from core.law import Law  # noqa: E402
import grow  # noqa: E402
import parse as dmparse  # noqa: E402
import store  # noqa: E402

FAILS = []
PY = sys.executable
CASES = read.data(os.path.join(ROOT, 'test', 'core-cases.yaml'))
LAW = Law.load(('VOCAB.md', CASES['vocab']))
T = tempfile.mkdtemp(prefix='core-windows-')
SAY = {'say': {'by': 'sam', 'at': 'now'}}
OVER = {'of': 'time', 'to': '2026-11-30'}


def check(name, cond, detail=""):
    print(("PASS  " if cond else "FAIL  ") + name + ("" if cond else "  — " + str(detail)[-1800:]))
    if not cond:
        FAILS.append(name)


def bean(bid, *statements, kind='host'):
    return engine.Bean(bid, header={'bean': bid, 'kind': kind, 'title': bid, 'statements': [SAY, *statements]})


def garden(*beans, law=LAW):
    base = {bid: engine.Bean(bid, header={'bean': bid, 'kind': b['kind'], 'title': bid, 'statements': b['statements']})
            for bid, b in CASES['garden'].items()}
    return engine.Garden(dict(base, **{b.id: b for b in beans}), CASES['zone'],
                         files=['VOCAB.md', 'GARDEN.md', 'log/journal.md'], manifest={'gardener': 'sam'})


BASE = {tuple(f) for f in engine.Judge(LAW, garden()).run()}


def found(*beans, law=LAW):
    return [f for f in engine.Judge(law, garden(*beans)).run() if tuple(f) not in BASE]


def ended(st, over=OVER):
    (verb, r), = st.items()
    return {verb: dict(r, during=over)}


def both(what, rule, mine, theirs, *more, kind='host'):
    """`mine` and `theirs` cannot both hold: refused by `rule` while both do, and taken once `mine` has ended."""
    (b, st), (b2, st2) = mine, theirs
    one = lambda x, s, y, s2: ([bean(x, s, kind=kind), bean(y, s2, kind=kind)] if x != y       # noqa: E731
                               else [bean(x, s, s2, kind=kind)])
    f, g = found(*one(b, st, b2, st2), *more), found(*one(b, ended(st), b2, st2), *more)
    began = found(*one(b, ended(st, {'of': 'time', 'from': '2026-10-01'}), b2, st2), *more)
    check(f"{what}: refused while both hold, one that only began among them, and taken once the first has ended",
          any(x[0] == rule for x in f) and any(x[0] == rule for x in began) and not g, (f, began, g))


try:
    # ---- THE LAW
    row = next(r for r in read.data(os.path.join(ROOT, 'core', 'law', 'core.yaml'))['beside_roles'] if r['key'] == 'during')
    takes = {v: (LAW.verbs[v]['roles']['of'].get('key')) for v in LAW.knowing}
    others = [v for v, r in LAW.verbs.items() for s in (r.get('roles') or {}).values() if isinstance(s, dict)
              and s.get('key') and v not in LAW.knowing]
    check("the law: `during` stands beside the roles of every statement, and the four knowing acts alone may name it by "
          "itself", 'during' in LAW.beside and 'to' in row['meaning'] and set(takes.values()) == {'during'}
          and len(takes) == 4 and not others, (takes, others))
    odd = Law.load(('VOCAB.md', {'verbs': [
        {'verb': 'lend', 'meaning': 'x', 'roles': {'of': {'shape': 'being', 'key': 'during'}}, 'required': ['of'], 'vacant': 'x'},
        {'verb': 'lease', 'meaning': 'x', 'roles': {'of': {'shape': 'statement', 'key': 'colour'}}, 'required': ['of'], 'vacant': 'x'},
        {'verb': 'let', 'meaning': 'x', 'roles': {'of': {'shape': 'being'}}, 'qualifiers': {'during': {'shape': 'text'}},
         'required': ['of'], 'vacant': 'x'}]})).problems()
    check("...and a garden's verb is held to it: `key` only where a statement is taken, a key a statement has, and no "
          "qualifier of the window's name", [sum(x in str(p) for p in odd) for x in (
              "lets a role that takes a statement name one key", "names 'colour', no key",
              "`during` has the name of a role or of a key")] == [1, 1, 1], odd)
    check("one reader says whether a statement has ended: its window names an end; one that names a beginning holds, and "
          "so does one out of its form, which the gate refuses", [dmparse.ended(r) for r in (
              {'during': OVER}, {'during': {'of': 'time', 'from': '2026-10-01', 'to': '2026-10-02'}},
              {'during': {'of': 'time', 'from': '2026-10-01'}}, {}, {'during': '2026-10-01/2026-10-02'}, None)]
          == [True, True, False, False, False, False])
    b = bean('b-1', ended({'do': {'id': 'web', 'by': 'self', 'as': 'web'}}), {'do': {'id': 'mail', 'by': 'self', 'as': 'mail'}})
    check("a bean gives what holds now and what is held, and an ended statement is found by its id",
          [r.get('id') for _i, _v, r in b.current] == [None, 'mail'] and len(b.items) == 3 and b.ids['web'][0] == 1
          and bean('b-2').current is not None and [i for i, _v, _r in b.current] == [0, 2], b.current)

    # ---- THE GATE: each rule over what holds now
    both("a name its namespace gives once", 'names', ('b-1', {'name': {'by': 'dns', 'of': 'self', 'as': 'old.example.org'}}),
         ('b-2', {'name': {'by': 'dns', 'of': 'self', 'as': 'old.example.org'}}))
    both("a label within one rack", 'names', ('b-1', {'name': {'by': 'label', 'of': 'self', 'as': 'P2', 'at': 'home-rack'}}),
         ('b-2', {'name': {'by': 'label', 'of': 'self', 'as': 'P2', 'at': 'home-rack'}}))
    both("a body named within itself", 'names', ('home-rack-2', {'name': {'by': 'label', 'of': 'self', 'as': 'A', 'at': 'b-2'}}),
         ('b-2', {'name': {'by': 'label', 'of': 'self', 'as': 'B', 'at': 'home-rack-2'}}))
    both("a place that is a point", 'room', ('b-1', {'be': {'by': 'self', 'at': 'EPSG:4326;41.0082,28.9784', 'as': 'location'}}),
         ('b-2', {'be': {'by': 'self', 'at': 'EPSG:4326;41.0082,28.9784', 'as': 'location'}}))
    both("a port on an address", 'room', ('b-1', {'serve': {'by': 'self', 'at': ['192.0.2.5', 'udp-port:123'], 'through': 'ntp'}}),
         ('b-2', {'serve': {'by': 'self', 'at': ['192.0.2.5', 'udp-port:123'], 'through': 'ntp'}}))
    both("a need of each other", 'order', ('b-1', {'need': {'by': 'self', 'of': ['b-2']}}), ('b-2', {'need': {'by': 'self', 'of': ['b-1']}}))
    both("a part of each other", 'order', ('b-1', {'part': {'by': 'self', 'of': 'b-2'}}), ('b-2', {'part': {'by': 'self', 'of': 'b-1'}}))
    both("a being at another that is at it", 'order', ('b-1', {'be': {'by': 'self', 'at': 'b-2', 'as': 'place'}}),
         ('b-2', {'be': {'by': 'self', 'at': 'b-1', 'as': 'place'}}))
    two = {'specify': {'of': 'self', 'shape': 'bar'}}
    both("what a body is, said twice", 'valency', ('b-1', two), ('b-1', {'specify': {'of': 'self', 'designation': 'C45'}}))
    both("two products one refines", 'valency', ('m-1', {'refine': {'by': 'm-1', 'of': 'm-2'}}), ('m-1', {'refine': {'by': 'm-1', 'of': 'm-3'}}),
         bean('m-2', kind='product'), bean('m-3', kind='product'), kind='product')
    f = found(bean('b-1', {'be': {'by': 'self', 'at': 'EPSG:4326;41.0082,28.9784', 'as': 'location'}}, {'part': {'by': 'self', 'of': 'b-2'}}),
              bean('b-2', {'be': {'by': 'self', 'at': 'EPSG:4326;41.0082,28.9784', 'as': 'location'}}))
    g = found(bean('b-1', {'be': {'by': 'self', 'at': 'EPSG:4326;41.0082,28.9784', 'as': 'location'}}, ended({'part': {'by': 'self', 'of': 'b-2'}})),
              bean('b-2', {'be': {'by': 'self', 'at': 'EPSG:4326;41.0082,28.9784', 'as': 'location'}}))
    check("a part shares its whole's place while it is part of it, and once it is not, the two are two in one room",
          not f and any(x[0] == 'room' for x in g), (f, g))
    takes_ = {'of': 'self'}
    hold = {'hold': {'by': 'self', 'of': [{'count': '2', 'unit': '{item}'}]}}
    room = lambda who, **d: {'be': dict({'by': who, 'at': ['b-1', f'b-1#{who}'], 'as': 'location',      # noqa: E731
                                         'placed': {'takes': [{'count': '2', 'unit': '{item}'}]}}, **d)}
    f, g = found(bean('b-1', hold, room('nas'), room('disk'))), found(bean('b-1', hold, room('nas', during=OVER), room('disk')))
    check("what has left a host frees the room it took", any(x[0] == 'measured' and 'takes 4' in x[2] for x in f)
          and not [x for x in g if x[0] == 'measured'], (f, g))
    unit = [{'embody': {'by': 'self', 'of': 'm-old'}}, {'classify': {'of': 'self', 'as': 'etim:EC002710'}}]
    models = [bean('m-old', {'classify': {'of': 'self', 'as': 'etim:EC002710'}}, kind='product'), bean('m-new', kind='product')]
    f = found(bean('b-1', *unit), *models)
    g = found(bean('b-1', ended(unit[0]), {'embody': {'by': 'self', 'of': 'm-new'}}, unit[1]), *models)
    h = found(bean('b-1', unit[0], ended(unit[1])), *models)
    check("a unit is classed through the product it embodies now: not through one it embodied, nor beside a class of its "
          "own that ended", [any('read through the product' in x[2] for x in y) for y in (f, g, h)] == [True, False, False],
          (f, g, h))

    # ---- THE GATE: what a window never touches
    barred = {'forbidden': {'of': 'kept', 'through': 'self', 'clause': {'gardens': ['garden-a']}}}
    word = lambda *more: engine.Bean('word', header={'bean': 'word', 'kind': 'contract', 'title': 'word', 'statements': [  # noqa: E731
        SAY, {'agree': {'id': 'agreed', 'by': ['ada'], 'of': 'self', 'through': 'written', 'at': '2026-10-01'}},
        {'hold': {'id': 'kept', 'by': 'self', 'of': 'ada'}}, *more]})
    offer = {'propose': {'by': 'sam', 'of': ['ada'], 'to': 'garden-a', 'through': 'pot', 'at': '2026-10-02'}}
    f, g, h = found(word(barred), bean('o-1', offer, kind='document')), found(word(barred), bean('o-1', ended(offer), kind='document')), \
        found(word(ended(barred)), bean('o-1', offer, kind='document'))
    check("an offer a person's consent forbids is refused, and stands once it has ended, or once the prohibition has",
          [any(x[0] == 'consent' for x in y) for y in (f, g, h)] == [True, False, False], (f, g, h))
    cy = bean('cy', {'own': {'by': 'theone', 'of': 'self'}}, kind='person')
    deal = lambda **d: engine.Bean('deal', header={'bean': 'deal', 'kind': 'contract', 'title': 'deal', 'statements': [   # noqa: E731
        SAY, {'agree': dict({'by': ['cy'], 'of': 'self', 'through': 'written', 'at': '2026-10-01'}, **d)}]})
    f, g, h = found(cy), found(cy, deal()), found(cy, deal(during=OVER))
    check("a person is kept by name on the word they gave, one that has ended too: what is kept of them was kept on it",
          [any(x[0] == 'consent' for x in y) for y in (f, g, h)] == [True, False, False], (f, g, h))
    tabled = Law.load(('VOCAB.md', dict(CASES['vocab'], tables={'jobs': ['stoker']})))
    f, g = found(law=tabled), found(bean('b-1', ended({'do': {'by': 'self', 'as': 'stoker'}})), law=tabled)
    check("a garden's row only an ended statement uses is used", any(x[0] == 'vacancy' for x in f) and not g, (f, g))
    f = found(bean('b-1', ended({'name': {'by': 'dns', 'of': 'self', 'as': 'Not.A_Domain'}}),
                   ended({'necessary': {'of': 'b-1'}}), ended({'measure': {'of': 'self', 'as': 'mass', 'value': {'count': '1', 'unit': 'zz'}}})))
    check("a statement that has ended is still in its form: a name out of its namespace's, a `necessary` through nothing, a "
          "unit of no law are refused", {x[0] for x in f} == {'names', 'necessity', 'valency'}, f)

    seal = {'id': 'w', 'held': 'root:vault/0123456789abcdef0123456789abcdef'}
    f, g = found(bean('b-1', {'measure': dict(seal, during=OVER)})), found(bean('b-1', {'measure': dict(seal, during='until spring')}))
    import held as dmheld
    was_, dmheld.resolve = dmheld.resolve, lambda p, root, beans: {'verb': 'measure', 'key': 'w', 'entry': {'of': 'self', 'as': 'mass'}}
    try:
        read_ = dmheld.unsealed({'bean': 'b-1', 'statements': [{'measure': dict(seal, during=OVER)}]})['statements']
    finally:
        dmheld.resolve = was_
    check("a sealed statement ends beside its pointer, what it said staying sealed, its window in its form; read where it is "
          "held, it has the window", not f and [x[0] for x in g] == ['measured'] and read_ == [{'measure': {
              'of': 'self', 'as': 'mass', 'id': 'w', 'during': OVER}}], (f, g, read_))

    # ------------------------------------------------------------------------------------------ A GROWN GARDEN, ITS COMMITS
    G, R = os.path.join(T, 'g'), os.path.join(T, 'release')
    grow.release(R)
    r = grow.garden(R, G, 'sam', '--gardener-name', 'Sam', '--zone', 'Europe/Istanbul', '--profile', 'network')
    check("a garden of the core grows", r.returncode == 0, r.out[-600:])

    def run(*a):
        r = subprocess.run([PY, *a], cwd=G, capture_output=True, text=True, encoding='utf-8')
        return r.returncode, r.stdout + r.stderr

    def write(bid, *statements, kind='host', head=''):
        with open(os.path.join(G, 'beans', bid + '.md'), 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(f'---\nbean: {bid}\nkind: {kind}\ntitle: "{bid}"\n{head}statements:\n'
                     + ''.join(f'  - {s}\n' for s in statements) + '---\nWords.\n')

    def text(bid):
        with open(os.path.join(G, 'beans', bid + '.md'), encoding='utf-8') as fh:
            return fh.read()

    def edit(bid, *pairs):
        t = text(bid)
        for a, b_ in pairs:
            assert t.count(a) == 1, (a, t.count(a))
            t = t.replace(a, b_)
        with open(os.path.join(G, 'beans', bid + '.md'), 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(t)

    def back():
        for a in (('checkout', '-q', '--', '.'), ('reset', '-q', '--hard'), ('clean', '-fdq', '--', 'beans')):
            subprocess.run(['git', *a], cwd=G, capture_output=True)

    def save(*bids):
        return run('bin/save.py', 'sam', 'a case', '--body', '- action: ' + ', '.join(f'[[{b_}]]' for b_ in bids))
    end = lambda s, at=datetime.date.today().isoformat(): s + f', during: {{ of: time, to: "{at}" }} }}'     # noqa: E731
    ON = 'serve: { id: ntp-on, by: self, at: [192.0.2.9, "udp-port:123"], through: ntp'
    KNOWN = 'say: { id: said-on, by: sam, of: [ntp-on, rest], at: now, note: "switched on" }'
    for m in ('m-old', 'm-new'):
        write(m, 'say: { by: sam, at: now }', 'own: { by: sam, of: self }', kind='product')
    write('box-k', ON + ' }', 'do: { id: rest, by: self, as: web }', KNOWN)
    write('unit-k', 'say: { by: sam, at: now }', 'embody: { id: model, by: self, of: m-old }',
          'need: { id: spare, by: self, of: "a spare fan", from: sam }',
          'name: { id: named, by: dns, of: self, as: old.example.org }', 'be: { id: at, by: self, at: "EPSG:4326;41.0082,28.9784", as: location }',
          'forbidden: { id: no, of: model, through: sam }', head='details: { located_at: { at: { role: code, scan_policy: index } } }\n')
    rc, out = save('m-old', 'm-new', 'box-k', 'unit-k')
    _r, c = run('bin/cursor.py', 'unit-k')
    check("a service and a unit are saved, each statement known by an act", rc == 0 and 'FORBIDDEN' in c and 'WALK IT' in c, out[-900:] + c)
    time.sleep(1.2)
    BETWEEN = datetime.datetime.now().astimezone().isoformat(timespec='seconds')
    time.sleep(1.2)
    was = [ln for ln in text('box-k').splitlines() if 'said-on' in ln]
    edit('box-k', (ON + ' }', end(ON)))
    rc, out = save('box-k')
    check("a service switched off, its window closed and no act added: refused, naming the window an act is to name",
          rc == 1 and 'its window alone is changed by this commit' in out and '`ntp-on.during`' in out, out[-900:])
    back()
    ACT = '---\nWords.'
    tries = {}
    for how, act in (('the window', 'of: ["ntp-on.during"], '), ('the window, by its bean', 'of: ["box-k#ntp-on.during"], '),
                     ('the statement', 'of: [ntp-on], '), ('nothing', '')):
        edit('box-k', (ON + ' }', end(ON)), (ACT, f'  - say: {{ id: said-off, by: sam, {act}at: now }}\n{ACT}'))
        rc, out = save('box-k')
        tries[how] = (rc, out[-500:])
        if rc == 0:
            subprocess.run(['git', 'reset', '-q', '--hard', 'HEAD~1'], cwd=G, capture_output=True)
        else:
            back()
    check("...an act of the commit that names the window knows it, by its id or its bean's; so does one that names the "
          "statement, or nothing", all(rc == 0 for rc, _o in tries.values()), tries)
    edit('box-k', (ON + ' }', end(ON).replace('through: ntp', 'through: http')),
         (ACT, f'  - say: {{ by: sam, of: ["ntp-on.during"], at: now }}\n{ACT}'))
    rc, out = save('box-k')
    check("...and an act that names the window alone knows no more: the statement changed besides is refused",
          rc == 1 and 'added or changed by this commit, and known by no act it adds' in out, out[-900:])
    back()
    edit('box-k', (ON + ' }', end(ON, '2099-01-01')), (ACT, f'  - say: {{ by: sam, of: ["ntp-on.during"], at: now }}\n{ACT}'))
    rc, out = save('box-k')
    later = (datetime.datetime.now().astimezone() + datetime.timedelta(hours=3)).isoformat(timespec='seconds').replace('T', ' ')
    back()
    edit('box-k', (ON + ' }', end(ON, later)), (ACT, f'  - say: {{ by: sam, of: ["ntp-on.during"], at: now }}\n{ACT}'))
    rc2, out2 = save('box-k')
    check("an end still to come, a day or a moment, is refused at the commit", rc == rc2 == 1 and 'still to come' in out
          and 'still to come' in out2, (out[-500:], out2[-500:]))
    back()
    edit('box-k', (ON + ' }', end(ON)), (ACT, f'  - say: {{ id: said-off, by: sam, of: ["ntp-on.during"], at: now, note: '
                                              f'"switched off" }}\n{ACT}'))
    rc, out = save('box-k')
    check("the service off: saved, and the act that knew it on stands as it was, unchanged",
          rc == 0 and [ln for ln in text('box-k').splitlines() if 'said-on' in ln] == was, (out[-600:], was))
    yesterday = (datetime.date.today() - datetime.timedelta(days=1)).isoformat()
    edit('box-k', (end(ON), end(ON, yesterday)), (ACT, f'  - say: {{ id: corrected, by: sam, of: ["ntp-on.during"], at: now }}\n{ACT}'))
    rc, out = save('box-k')
    edit('box-k', (end(ON, yesterday), ON + ' }'), (ACT, f'  - say: {{ id: reopened, by: sam, of: ["ntp-on.during"], at: now }}\n{ACT}'))
    rc2, out2 = save('box-k')
    check("an end is corrected, and taken back, each by an act that names the window; no act before is rewritten",
          rc == rc2 == 0, (out[-600:], out2[-600:]))
    subprocess.run(['git', 'reset', '-q', '--hard', 'HEAD~2'], cwd=G, capture_output=True)

    # ---- A MODEL CHANGED, A NEED OVER, A NAME AND A PLACE GIVEN UP
    edit('unit-k', ('of: m-old }', f'of: m-old, during: {{ of: time, to: "{yesterday}" }} }}'),
         ('from: sam }', f'from: sam, during: {{ of: time, to: "{yesterday}" }} }}'),
         ('as: old.example.org }', f'as: old.example.org, during: {{ of: time, to: "{yesterday}" }} }}'),
         ('as: location }', f'as: location, during: {{ of: time, to: "{yesterday}" }} }}'),
         ('through: sam }', f'through: sam, during: {{ of: time, to: "{yesterday}" }} }}'),
         (ACT, '  - embody: { id: model-2, by: self, of: m-new }\n  - say: { id: changed, by: sam, of: ["model.during", '
               f'"spare.during", "named.during", "at.during", "no.during", model-2], at: now }}\n{ACT}'))
    write('unit-l', 'say: { by: sam, at: now }', 'name: { by: dns, of: self, as: old.example.org }',
          'be: { by: self, at: "EPSG:4326;41.0082,28.9784", as: location }',
          'serve: { by: self, at: [192.0.2.9, "udp-port:123"], through: ntp }')
    rc, out = save('unit-k', 'unit-l')
    check("a unit's model changed, its need, name and place ended; another takes the name, the place and the port",
          rc == 0, out[-900:])

    # ---- THE READERS
    sys.path[:0] = [G, os.path.join(G, 'bin')]

    def ask(*steps, bean_=None, known=None):
        p = os.path.join(T, 'ask.yaml')
        with open(p, 'w', encoding='utf-8') as fh:
            fh.write('what: "a case"\n' + ('inputs: [ { name: when, origin: { act: say }, type: position } ]\nknown: when\n' if known
                                           else '') + 'steps:\n' + ''.join(f'  - {s}\n' for s in steps))
        rc_, out_ = run('bin/reckon.py', '--ad-hoc', p, *(['--input', f'when={known}'] if known else []))
        return [ln.strip() for ln in out_.splitlines() if ln.startswith('  ') and ':' in ln and '[' in ln], out_
    now_, o1 = ask('{ id: all, op: select, entries: embody }')
    ever, o2 = ask('{ id: all, op: select, entries: embody, during: ever }')
    over, o3 = ask('{ id: all, op: select, entries: embody, during: ever, where: [ { path: during.to, "∃": "true" } ] }')
    check("a reading of a verb holds what holds now; with `during: ever`, what was held too, its end a path of it",
          [len(x) for x in (now_, ever, over)] == [1, 2, 1] and 'model-2' in now_[0] and 'model]' in over[0], (o1, o2, o3))
    a, o1 = ask('{ id: u, op: select, kind: host, where: [ { path: embody.of, "=": m-old } ] }')
    b_, o2 = ask('{ id: u, op: select, kind: host, where: [ { path: embody.of, "=": m-new } ] }')
    check("...and a path through a bean reads what holds now", 'unit-k' not in o1.split('step')[0] and 'unit-k' in o2, (o1, o2))
    past, o1 = ask('{ id: all, op: select, entries: embody }', known=BETWEEN)
    svc, o2 = ask('{ id: all, op: select, entries: serve, during: ever, where: [ { path: during.to, "∃": "true" } ] }', known=BETWEEN)
    svn, o3 = ask('{ id: all, op: select, entries: serve, during: ever, where: [ { path: during.to, "∃": "true" } ] }')
    check("as known before the ends were: the model it had holds, and no service has ended; as known now, one has",
          len(past) == 1 and 'model]' in past[0] and not svc and len(svn) == 1, (o1, o2, o3))
    _r, o = ask('{ id: all, op: select, kind: host, during: ever }')
    _r, o2 = ask('{ id: all, op: select, entries: embody, during: now }')
    check("`during` asks of a verb's statements, and says `ever` alone", 'name the verb, `entries`' in o and
          "is not one of ['ever']" in o2, (o[-400:], o2[-400:]))
    rc, w = run('bin/waiting.py')
    rc, c = run('bin/cursor.py', 'unit-k')
    check("a need that has ended waits on nobody, what was forbidden and is no more asks no attention, and a place left is "
          "not its to walk", 'unit-k#spare' not in w and 'needs that wait: 0' in w and 'FORBIDDEN' not in c and 'WALK IT' not in c,
          (w, c))
    from core.inforce import InForce
    import garden as dmgarden
    import hub as dmhub
    import importlib
    dmpass = importlib.import_module('pass')
    F = InForce(G)
    st = lambda b_, sid: F.statement(f'{b_}#{sid}')[2]                                                    # noqa: E731
    P = InForce(G, closing={'unit-k#model-2'})
    check("what is in force has not ended; what a plan would end has, in the plan's garden alone",
          [F.holds('unit-k', st('unit-k', x)) for x in ('model', 'model-2')] == [False, True]
          and P.holds('unit-k', st('unit-k', 'model-2')) is False, None)
    G_ = engine.Garden.read(G)
    t = dmgarden.terms(G_.beans['unit-k'], G_.beans)
    check("a bean's names and places, in today's words, are those it has", not t['identity']['anchors']
          and 'located_at' not in t, t)
    import geo as dmgeo
    placed = dmgeo._beans(G)
    was_at = [(dmgeo.position_of(b_, placed, G, moment=m) or [None])[0] for b_, m in (
        ('unit-k', None), ('unit-k', '2026-10-01'), ('unit-l', None))]
    check("...and where it was at a moment is read from the place it left, in its window", was_at == [None, '4326;41.0082,28.9784', '4326;41.0082,28.9784']
          or was_at == [None, 'EPSG:4326;41.0082,28.9784', 'EPSG:4326;41.0082,28.9784'], was_at)
    grants = {'sam': {'bean': 'sam', 'kind': 'person', 'statements': [SAY, {'grant': {'id': 'g', 'by': 'self', 'to': ['ben'], 'of': ['box'], 'as': 'read'}}]},
              'box': {'bean': 'box', 'kind': 'host', 'statements': [SAY]}, 'ben': {'bean': 'ben', 'kind': 'person', 'statements': [SAY]}}

    def may(*sts):
        fm = dict(grants, sam=dict(grants['sam'], statements=[SAY, *sts]))
        return dmpass.may_core('ben', 'read', 'box', root=G, beans=fm, gardener='sam').granted
    g_ = grants['sam']['statements'][1]
    no = {'forbidden': {'of': 'g', 'through': 'self'}}
    check("a grant that has ended opens nothing; a prohibition that has ended forbids nothing", [
        may(g_), may(ended(g_)), may(g_, no), may(g_, ended(no))] == [True, False, False, True],
        [may(g_), may(ended(g_)), may(g_, no), may(g_, ended(no))])
    key = {'name': {'by': 'ssh', 'of': 'self', 'as': 'SHA256:x'}}
    check("a key whose name has ended signs for nobody", [dmhub.writer_of('ssh_key_fingerprint', 'SHA256:x', {
        'ada': {'bean': 'ada', 'statements': [s_]}}) for s_ in (key, ended(key))] == ['ada', None])
    import ledger as dmledger
    deal_ = lambda over_: engine.Bean('deal', header={'bean': 'deal', 'kind': 'contract', 'title': 'deal', 'statements': [   # noqa: E731
        SAY, {'agree': {'by': ['sam', 'ben'], 'of': 'self', 'through': 'written'}},
        {'pay': {'id': 'rent', 'by': 'ben', 'to': 'sam', 'of': {'count': '5.00', 'unit': 'XTS'}}},
        {'obligatory': dict({'id': 'owed', 'of': 'rent', 'through': 'self', 'clause': {'due': '2026-10-01'}}, **over_)}]})
    ag = [dmledger.core_agreement(deal_(x), engine.Garden({'deal': deal_(x)}), dmledger.core_units()) for x in ({}, {'during': OVER})]
    check("a rent no longer asked is no clause of the agreement, and still no payment made", [len(x['clauses']) for x in ag]
          == [1, 0] and [len(x['txs']) for x in ag] == [0, 0], ag)

    import walktool as dmwalktool
    ended_ = bean('b-9', ended({'do': {'id': 'web', 'by': 'self', 'as': 'web'}}), {'do': {'id': 'dns', 'by': 'self', 'as': 'dns-resolver'}},
                  {'say': {'by': 'sam', 'of': ['web.during'], 'at': 'now'}}, {'say': {'by': 'sam', 'of': ['dns', 'web.during'], 'at': 'now'}})
    one_ = bean('b-9', *(dict(s_) for s_ in ended_.statements[1:4]))
    try:
        dmwalktool._taken_acts(ended_, {'web'})
        said = ''
    except dmwalktool.Refused as e:
        said = str(e)
    check("a plan that takes a statement out takes the act that knew only its end with it, and refuses to leave one that knew "
          "another statement too", dmwalktool._taken_acts(one_, {'web'}) == [3] and 'knows web, taken out, and dns, kept' in said,
          (dmwalktool._taken_acts(one_, {'web'}), said))

    sys.path.insert(0, os.path.join(ROOT, 'assets', 'accounting', 'lib'))
    import books_walks as dmwalks
    import types
    paid = [types.SimpleNamespace(G=engine.Garden({'deal': bean('deal', s_, kind='contract')})) for s_ in (
        {'pay': {'id': 'rent', 'by': 'sam', 'of': {'count': '5.00', 'unit': 'XTS'}}},
        ended({'pay': {'id': 'rent', 'by': 'sam', 'of': {'count': '5.00', 'unit': 'XTS'}}}))]
    try:
        dmwalks.statement(paid[1], 'deal#rent')
        said = ''
    except dmwalktool.Refused as e:
        said = str(e)
    check("a walk of the books takes a payment by its id, and refuses one that has ended", dmwalks.statement(
        paid[0], 'deal#rent')[1] == 'pay' and 'deal#rent has ended (2026-11-30)' in said, said)

    # ------------------------------------------------------------------------------------------------ A STORE
    def opened(name, **k):
        s = store.Store(os.path.join(T, name), law=LAW, garden=garden(), **k)
        s.being('scan-0', 'document')
        s.put('scan-0', 'say', {'id': 's0', 'by': 'sam', 'at': '2026-10-01T09:00:00+03:30'}, judge=False)
        return s

    def put(s, being, verb, roles, judge=True):
        try:
            return s.put(being, verb, roles, act='scan-0#s0', judge=judge), ''
        except store.StoreError as e:
            return None, str(e)
    s = opened('a.sqlite')
    for x in ('u-1', 'u-2', 'u-3'):
        s.being(x, 'host')
    got = [put(s, 'u-1', 'name', {'id': 'n', 'by': 'dns', 'of': 'self', 'as': 'a.example.org', 'during': OVER}),
           put(s, 'u-2', 'name', {'id': 'n', 'by': 'dns', 'of': 'self', 'as': 'a.example.org'}),
           put(s, 'u-1', 'do', {'id': 'd', 'by': 'self', 'as': 'web', 'during': {'of': 'time', 'from': '2026-10-01'}})]
    back_ = s.statement('u-1', 'n')
    check("a store keeps a row with its window, and gives it back as it was put", all(i and not e for i, e in got)
          and back_[1]['during'] == OVER and s.statement('u-2', 'n')[1].get('during') is None, (got, back_))
    no_ = [put(s, 'u-3', 'do', {'by': 'self', 'as': 'web', 'during': d})[1] for d in (
        {'of': 'time', 'to': '2099-01-01'}, {'of': 'place', 'measure': {'count': '1', 'unit': 'm'}}, 'until the move')]
    check("...and refuses one still to come, one out of its form, one in words", ['still to come' in no_[0], 'holds in time'
          in no_[1], 'an extent is a mapping' in no_[2]] == [True] * 3, no_)
    check("...a reading takes what holds now, and what was held where it asks", [
        [b_ for b_, _s, _r in s.statements_of('name', **k)] for k in ({}, {'ever': True})] == [['u-2'], ['u-1', 'u-2']],
        list(s.statements_of('name', ever=True)))

    def checks(s, law=LAW):
        keep, out_ = store.UNION_ROWS, []
        for rows in (keep, -1):
            store.UNION_ROWS = rows
            with store.one_snapshot([s]):
                out_.append(sorted(tuple(f) for f in store._check([s], garden(), law, BASE) if f[0] != 'size'))
        store.UNION_ROWS = keep
        return out_
    small, large = checks(s)
    check("...the union, judged whole and as a large one: a name that ended is free, and nothing is found",
          small == large == [], (small, large))
    put(s, 'u-3', 'name', {'id': 'n', 'by': 'dns', 'of': 'self', 'as': 'a.example.org'}, judge=False)
    for a, b_ in (('u-1', 'u-2'), ('u-2', 'u-1')):
        put(s, a, 'need', {'id': 'up', 'by': 'self', 'of': [b_]}, judge=False)
    for a, b_, d in (('u-2', 'u-3', {'during': OVER}), ('u-3', 'u-2', {})):
        put(s, a, 'own', dict({'id': 'o', 'by': 'self', 'of': b_}, **d), judge=False)
    put(s, 'u-3', 'do', {'id': 'x', 'by': 'self', 'as': 'web', 'during': {'of': 'time', 'measure': {'count': '1', 'unit': 'd'}}}, judge=False)
    small, large = checks(s)
    check("...one given twice now, a need of each other and a window out of its form found alike, small and large; an "
          "owner that was is no loop", small == large and len(small) == 4 and {f[0] for f in small} == {'names', 'order', 'measured'}
          and 'u-2, u-3' in str(small), (small, large))
    s.close()
    db = store.holding(sqlite3.connect(f"file:{os.path.join(T, 'a.sqlite')}?mode=ro", uri=True))
    n = db.execute("SELECT COUNT(*) FROM v_name").fetchone()[0], db.execute("SELECT COUNT(*) FROM main.v_name").fetchone()[0]
    check("a tool's own SQL over a store reads what holds now", n == (2, 3), n)
    db.close()

    # a bean kept in a store with the act that knew an end: the act names the window there, and the store is read as known
    G2 = garden(engine.Bean('box', header={'bean': 'box', 'kind': 'host', 'title': 'box', 'statements': [
        {'do': {'id': 'web', 'by': 'self', 'as': 'web', 'during': OVER}},
        {'say': {'id': 'on', 'by': 'sam', 'of': ['web'], 'at': '2026-10-01 10:00+03:30'}},
        {'say': {'id': 'off', 'by': 'sam', 'of': ['web.during'], 'at': '2026-11-30 10:00+03:30'}}]}))
    s = store.Store(os.path.join(T, 'imported.sqlite'), law=LAW, garden=G2)
    s.import_bean('box')
    off = s.statement('box', 'off')[1]['of']
    home = s.denormalize('box', 'say', {'of': off})['of']
    from core.reckon import moment_ms
    seen = []
    for at in ('2026-10-15 10:00+03:30', '2026-12-01 10:00+03:30'):
        s.known_at(moment_ms(at), moment_ms)
        seen.append([('during' in r) for _b, _s, r in s.statements_of('do', ever=True)])
    check("a bean's act that names a window is kept in a store with the being it is of, written back as its bean writes it, "
          "and the end is known there from that act on", off == ['box#web.during'] and home == ['web.during'] and seen == [[False], [True]],
          (off, home, seen))
    s.close()

    # a relation made by an earlier release, which kept no window
    s = opened('old.sqlite')
    s.being('u-1', 'host')
    put(s, 'u-1', 'do', {'id': 'd', 'by': 'self', 'as': 'web'})
    s.db.execute('DROP INDEX "v_do_during"')
    s.db.execute('ALTER TABLE v_do DROP COLUMN c_during')
    s.close()
    s = store.Store(os.path.join(T, 'old.sqlite'), law=LAW, garden=garden(), readonly=True)
    small, large = checks(s)
    r_ = [len(list(s.statements_of('do', ever=x))) for x in (False, True)]
    s.close()
    check("a store kept by an earlier release is read and checked as it is", small == large == [] and r_ == [1, 1], (small, large, r_))
    s = opened('old.sqlite')
    try:
        s.bulk('do', [('u-1', {'id': 'e', 'by': 'u-1', 'as': 'web', 'during': OVER})], act='scan-0#s0')
        said = ''
    except store.StoreError as e:
        said = str(e)
    s.gone('u-1', 'd', by='sam', why='it ended')
    again = put(s, 'u-1', 'do', {'id': 'd', 'by': 'self', 'as': 'web', 'during': OVER})
    more = s.bulk('do', [('u-1', {'id': 'e', 'by': 'u-1', 'as': 'router', 'during': OVER}), ('u-1', {'id': 'f', 'by': 'u-1', 'as': 'router'})],
                  act='scan-0#s0')
    kept = {sid: 'during' in r for _b, sid, r in s.statements_of('do', ever=True)}
    form = s.db.execute("SELECT form FROM gone").fetchall()
    check("...a row kept while it held is ended by taking it out and putting it again with its window, its first form kept; "
          "a load with a window asks for the column first", 'which gives it the column' in said and again == ('d', '')
          and more == 2 and kept == {'d': True, 'e': True, 'f': False} and 'during' not in form[0][0], (said, again, more, kept, form))
    s.close()
finally:
    shutil.rmtree(T, ignore_errors=True)

print(f"\ncore_windows: {len(FAILS)} failed")
sys.exit(1 if FAILS else 0)
