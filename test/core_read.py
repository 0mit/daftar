#!/usr/bin/env python3
"""The read tools in a garden of the core (v1 part 6): garden, where, stale, pos, seq, reckon, ledger — and the forms of
a line they read: a series (`record`), a walk (`step`), a course (`be` as order) and its moves (`move`), a reading
(`reckon`) and a pin (`pin`), judged by the core's rule `line`.

Builds what it needs, as test/core_write.py does: a release of the core made from this tree (v1.0.0), and a GARDEN grown
from it, holding a rain gauge that records a series, a walk of a bicycle repair, the repair itself (a course along the
walk, its moves, what was paid and who bears it, a clause, a reading and a pin), and a laptop that holds a root and a
codebase under it.

law: core/law/lines.yaml is what std-vocab generates, and the law holds together with its rules. gate: the
garden saved through the core's gate; each form's breach refused by rule `line`, by name. seq: the series read between
its rows, the course where it stands. reckon: a reading by its name, an ad-hoc one over `pay.of`, a comparator in today's
words refused, a reading at a pinned commit. ledger: positions and debts from `pay` and `bear`, exactly, as prose and as
data (--json), and the net between two. garden, where, stale, pos: the garden's law, a `root:` location resolved here, a
cache's verdict, the position index's named scans. cursor: a file under a root resolves to its bean (part 5 left it).
The aliases run the same tools. translate: today's series, walk, course, moves and reading written in statements, every value placed.
split, first: bin/parse.py's splitter on the documents of test/vectors/front-matter.json, which a port of it (daftard's,
in Go) runs as well, so two readers of one document cannot split it two ways.

Run: python3 test/core_read.py   (0 = green; about a minute)
"""
import json, os, re, shutil, socket, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, 'bin'))
from core import read  # noqa: E402
import grow  # noqa: E402 — a release of the core, and the release in today's words
import importlib
import parse as dmparse
dmpass = importlib.import_module('pass')  # noqa: E402

FAILS = []
PY = sys.executable
VERSION = str(read.data(os.path.join(ROOT, 'core', 'law', 'core.yaml'))['version'])
ME = socket.gethostname().lower().split('.')[0]


def check(name, cond, detail=""):
    print(("PASS  " if cond else "FAIL  ") + name + ("" if cond else "  — " + str(detail)[:1500]))
    if not cond:
        FAILS.append(name)


class R:
    def __init__(self, p):
        self.returncode, self.out = p.returncode, p.stdout + p.stderr


def run(*a, cwd=None, stdin=None):
    e = dict(os.environ, GIT_AUTHOR_NAME='sam', GIT_AUTHOR_EMAIL='sam@x', GIT_COMMITTER_NAME='sam',
             GIT_COMMITTER_EMAIL='sam@x')
    return R(subprocess.run(a, capture_output=True, text=True, encoding='utf-8', errors='replace', cwd=cwd or G, env=e,
                            input=stdin))


def text(path, root=None):
    with open(os.path.join(root or G, path), encoding='utf-8') as fh:
        return fh.read()


def write(path, t, root=None):
    p = os.path.join(root or G, path)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(t)


def clean():
    return run('git', 'status', '--porcelain').out.strip() == ''


def head():
    return run('git', 'rev-parse', 'HEAD').out.strip()


def save(what, body):
    return run(PY, 'bin/save.py', 'sam', what, '--body', body)


def refused(path, old, new, says):
    """The gate's verdict on the bean at `path` with `old` written as `new`: (refused by rule `line` saying `says`,
    output); the bean put back."""
    keep = text(path)
    assert old in keep, old
    write(path, keep.replace(old, new, 1))
    r = run(PY, 'bin/check.py')
    write(path, keep)
    return r.returncode != 0 and any(ln.startswith('line') and says in ln for ln in r.out.split('\n')), r.out[-900:]


T = tempfile.mkdtemp(prefix='core-read-')
REL, G = os.path.join(T, 'release'), os.path.join(T, 'garden')

VOCAB = """---
namespaces:
  - { namespace: anchor-hostname, meaning: "what a machine calls itself" }
---
# garden — the garden's own rows
"""

ALI = """---
bean: ali
kind: person
title: "Ali"
summary: "Ali mends bicycles."
statements:
  - say:    { by: ali, at: now }
  - own:    { by: theone, of: self }
  - answer: { by: self, of: self, as: law }
---
Ali, who keeps her own garden and agreed to be written here by name.
"""

GAUGE = """---
bean: rain-gauge
kind: host
title: "rain-gauge — the rain gauge on the balcony"
summary: "A small logging rain gauge; it reads the rain of each hour, and its battery."
statements:
  - read: { by: sam, at: now }
  - own:  { by: sam, of: self }
  - record:
      id: september
      of: self
      series:
        grid: { of: time, in: gregorian-civil, every: { count: "1", unit: h }, from: "2026-09-14 06:00+02:00" }
        unit: h
        placement: following
        holds:
          - { name: rain, quantity: length, unit: mm, stands_for: sum, u: { count: "0.2", unit: mm } }
          - { name: battery, quantity: ratio, unit: "%", stands_for: point, between: linear }
        rows: |
          rain	battery
          0	84
          1.4	84
          3.2	83
          -	-
          0.6	81
      note: "the fourth hour was not read: the logger was off while its battery was changed"
---
The balcony's rain gauge.
"""

CANDLE = """---
bean: price-sheet
kind: document
title: "price-sheet — one market's hours, as candles"
summary: "Each hour's open, high, low and close of one market."
statements:
  - read: { by: sam, at: now }
  - own:  { by: sam, of: self }
  - record:
      id: hours
      of: self
      series:
        grid: { of: time, in: gregorian-civil, every: { count: "1", unit: h }, from: "2026-11-02 10:00+00:00" }
        unit: h
        placement: following
        holds:
          - { name: open, quantity: money, unit: EUR, stands_for: first }
          - { name: high, quantity: money, unit: EUR, stands_for: max }
          - { name: low, quantity: money, unit: EUR, stands_for: min }
          - { name: close, quantity: money, unit: EUR, stands_for: last }
        rows: |
          open	high	low	close
          100	104	99	103
          103	105	101	102
          102	102	97	98
---
One market's hours.
"""

FEES = """---
bean: fee-schedule
kind: document
title: "fee-schedule — a market's fee by the volume traded in a month"
summary: "The rate of the highest tier at or below a month's volume."
statements:
  - read: { by: sam, at: now }
  - own:  { by: sam, of: self }
  - record:
      id: tiers
      of: self
      series:
        span: { of: amount, in: amount-scale, from: "amount:0 USD", to: "amount:10000000 USD" }
        unit: USD
        placement: following
        holds:
          - { name: rate, quantity: ratio, unit: "%", stands_for: state }
        rows: |
          at	rate
          0	0.10
          50000	0.08
          1000000	0.05
---
A market's fees by volume.
"""

FEE = """what: "the fee rate for a month's volume"
inputs:
  - { name: volume, origin: { act: say }, quantity: money }
steps:
  - { id: rate, op: at, series: "fee-schedule#tiers", channel: rate, position: { input: volume } }
"""

WALK = """---
bean: walk-bike-repair
kind: procedure
title: "walk-bike-repair — how a bicycle repair goes"
summary: "How a bicycle repair goes, each time: handed over, looked at, mended, collected."
statements:
  - say:  { by: sam, at: now }
  - step: { id: handed-over, as: "the owner brings the bicycle", by: owner, to: [looked-at] }
  - step: { id: looked-at, as: "what is wrong is found", by: repairer, to: [mended, given-up], walk: { usually: { of: time, measure: { count: "2", unit: d } }, ways: [ { to: given-up, when: "it is not worth mending" } ] } }
  - step: { id: waiting-for-part, as: "a part is ordered, and the repair waits for it", walk: { resumes: "true", reasons: [part-ordered] } }
  - step: { id: mended, as: "it is mended and ridden round the block", by: repairer, to: [collected] }
  - step: { id: collected, as: "the owner takes it home", by: owner, walk: { final: "true" } }
  - step: { id: given-up, as: "the repair is abandoned", walk: { exit: "true", reasons: [not-worth-it] } }
---
The steps of a bicycle repair.
"""

REPAIR = """---
bean: bike-repair
kind: contract
title: "bike-repair — Ali mends Sam's bicycle"
summary: "Ali repairs Sam's bicycle; Sam pays for the parts, and a third of the tool they bought for it."
statements:
  - say:    { by: sam, at: now }
  - own:    { by: theone, of: self }
  - answer: { by: sam, of: self, as: law }
  - answer: { by: ali, of: self, as: law }
  - agree:  { by: sam, of: "Sam's bicycle", through: spoken, as: owner }
  - agree:  { by: ali, of: "Sam's bicycle", through: spoken, as: repairer }
  - be:     { id: repair, by: self, at: walk-bike-repair, as: order }
  - move:   { by: sam, of: self, through: repair, at: ["2026-09-20 10:00+03:00", "walk-bike-repair#handed-over"] }
  - move:   { by: ali, of: self, through: repair, at: ["2026-09-21 11:00+03:00", "walk-bike-repair#looked-at"], why: "the rear hub grinds" }
  - move:   { by: ali, of: self, through: repair, at: [now, "walk-bike-repair#waiting-for-part"], as: part-ordered }
  - pay:    { id: parts, by: sam, of: { count: "30", unit: EUR }, to: ali, at: "2026-09-21" }
  - pay:    { id: tool, by: ali, of: { count: "90", unit: EUR }, at: "2026-09-22", note: "a hub tool" }
  - bear:   { by: ali, of: tool, share: "2" }
  - bear:   { by: sam, of: tool, share: "1" }
  - can:    { id: mend, by: ali, of: "mend the bicycle" }
  - obligatory: { of: mend, through: bike-repair }
  - reckon:
      id: waiting
      reading:
        what: "the repairs waiting for a part"
        steps:
          - { id: repairs, op: select, kind: contract, where: [ { path: move, at_step: "walk-bike-repair#waiting-for-part" } ] }
          - { id: how-many, op: count, of: repairs }
  - pin:    { by: sam, of: [parts], from: [waiting], at: [now, "garden@COMMIT"] }
---
Ali mends Sam's bicycle; the parts are Sam's to pay for.
"""

LAPTOP = """---
bean: laptop
kind: host
title: "laptop — the machine this runs on"
statements:
  - read: { by: sam, at: now }
  - own:  { by: sam, of: self }
  - name: { by: anchor-hostname, of: self, as: %s }
  - can:  { id: sends-mail, by: self, of: smtp }
  - forbidden: { of: sends-mail, through: sam, why: "the provider blocks port 25" }
  - possible: { of: sends-mail }
details:
  roots:
    src: { system: unix-filesystem, at: "%s:%s" }
---
The laptop.
"""

APP = """---
bean: app
kind: codebase
title: "app — the shop's code"
statements:
  - say: { by: sam, at: now }
  - own: { by: sam, of: self }
  - be:  { id: tree, by: self, at: "unix-filesystem:root:src/app", as: location }
details:
  located_at:
    tree: { role: own-source, scan_policy: index }
  analysis_cache:
    structure: { as_of: "2026-10-01", staleness_key: "manual: read by a person", policy: index }
---
The shop's code.
"""

try:
    # ---- THE SPLITTER: a document's front matter and body, by the vectors a port of it is held to as well
    VECTORS = json.load(open(os.path.join(ROOT, 'test', 'vectors', 'front-matter.json'), encoding='utf-8'))['cases']
    _split = [(c['name'], dmparse.split_front_matter(c['text']), (c['front'], c['body'])) for c in VECTORS]
    check(f"split: bin/parse.py splits each of the {len(VECTORS)} documents of test/vectors/front-matter.json as it says "
          f"— a byte-order mark, CR LF, a rule in the body, no fence, a fence ending in spaces, a line separator",
          len(VECTORS) >= 17 and all(got == want for _n, got, want in _split),
          [(n, got, want) for n, got, want in _split if got != want])

    # ---- THE RELEASE: v1.0.0, a release of the core made from this tree, and a garden grown from it
    grow.release(REL)
    r = run(PY, os.path.join(REL, 'seed', 'germinate.py'), G, '--gardener', 'sam', '--gardener-name', 'Sam', cwd=T)
    check(f"a garden grows from v1.0.0 in the core (core@{VERSION}), the read tools in it",
          r.returncode == 0 and f'core@{VERSION}' in text('GARDEN.md')
          and all(os.path.isfile(os.path.join(G, 'bin', f"{v}.py")) and not os.path.exists(os.path.join(G, 'bin', f"dm{v}.py"))
                  for v in ('garden', 'where', 'stale', 'pos', 'seq', 'reckon', 'ledger')), r.out[-800:])
    run(PY, 'bin/install.py')

    # ---- THE LAW: its rules
    r = run(PY, 'core/check.py', '--law')
    check("law: the core's law holds together — its new verbs (record, step, reckon, pin, move) and rule `line`",
          r.returncode == 0 and '21 rules — 0 error(s)' in r.out, r.out[-400:])

    # ---- THE GATE: the five forms saved through the core's gate
    write('VOCAB.md', VOCAB)
    for p, t in (('beans/ali.md', ALI), ('beans/rain-gauge.md', GAUGE), ('mappings/walk-bike-repair.md', WALK),
                 ('beans/laptop.md', LAPTOP % (ME, ME, os.path.join(T, 'src'))), ('beans/app.md', APP),
                 ('beans/bike-repair.md', REPAIR.replace('COMMIT', head()[:10]))):
        write(p, t)
    os.makedirs(os.path.join(T, 'src', 'app'))
    write('src/app/main.py', 'print("shop")\n', T)
    r = save('RULE-CHANGE: a walk is a procedure; a series, a walk, a course, a reading and a pin',
             '- action: RULE-CHANGE — VOCAB.md adds the kind procedure and the namespace anchor-hostname; wrote [[ali]], '
             '[[rain-gauge]], [[walk-bike-repair]], [[bike-repair]], [[laptop]] and [[app]]')
    check("gate: a series, a walk, a course with its moves, a reading and a pin are saved through the core's gate",
          r.returncode == 0 and clean(), r.out[-1500:])
    rp = 'beans/bike-repair.md'
    for name, path, old, new, says in (
            ("a move the walk does not offer, with no why", rp, '"walk-bike-repair#looked-at"], why: "the rear hub grinds"',
             '"walk-bike-repair#mended"]', "a move the walk does not offer"),
            ("a reason the step does not list", rp, 'as: part-ordered', 'as: lost-key', "which is not one of the step"),
            ("a move through no course", rp, 'through: repair, at: ["2026-09-21', 'through: elsewhere, at: ["2026-09-21',
             "is no course of this bean"),
            ("a reading's comparator in today's words", rp, 'at_step: "walk-bike-repair#waiting-for-part"', 'is: x',
             "is written by its sign in the core"),
            ("a reading's path in today's words", rp, '{ path: move, at_step', '{ path: moves, at_step',
             "reads today's words"),
            ("a pin to a commit the garden does not have", rp, ', "garden@', ', "garden@0000000',
             "is not an ancestor of HEAD"),
            ("a way on to no step of the walk", 'mappings/walk-bike-repair.md', 'to: [collected]',
             'to: [collected, nowhere]', "no step of this walk"),
            ("an attribute no step holds", 'mappings/walk-bike-repair.md', 'final: "true"', 'final: "true", colour: red',
             "is no attribute of it"),
            ("a series' row with a cell its channels do not hold", 'beans/rain-gauge.md', '0.6\t81', '0.6\t81\t7',
             "holds 3 cell(s)"),
            ("a series placed in no way the law knows", 'beans/rain-gauge.md', 'placement: following',
             'placement: sideways', "is not one of point")):
        ok, out = refused(path, old, new, says)
        check(f"gate: rule `line` refuses {name}", ok, out)

    # ---- SEQ: the series and the course
    r = run(PY, 'bin/seq.py', 'at', 'rain-gauge', 'september', '2026-09-14 07:30+02:00')
    check("seq: a series of the core read between rows — the battery on the line, the rain the sum over its hour",
          r.returncode == 0 and 'battery: 83.5 %' in r.out and 'rain: 1.4 mm — over the row' in r.out, r.out)
    # FIRST AND LAST (core 4.17): a candle's open is the value at its hour's start, its close the value at its end
    write('beans/price-sheet.md', CANDLE)
    r = save('a market\'s hours as candles', '- action: wrote [[price-sheet]]')
    check("gate: a candle's open (`first`) and close (`last`) sit beside its high and low, saved through the gate",
          r.returncode == 0 and clean(), r.out[-900:])
    r0 = run(PY, 'bin/seq.py', 'at', 'price-sheet', 'hours', '2026-11-02 11:00+00:00')
    r1 = run(PY, 'bin/seq.py', 'at', 'price-sheet', 'hours', '2026-11-02 11:30+00:00')
    r2 = run(PY, 'bin/seq.py', 'at', 'price-sheet', 'hours', '2026-11-02 13:00+00:00')
    check("seq: at the hour between two candles the close is the first one's and the open the next one's; inside an hour "
          "neither is read, and its high is over the hour; at the last hour's end its close alone",
          "close: 103 EUR — at the end of the row's region, as its last (.rows line 2)" in r0.out
          and "open: 103 EUR — at the start of the row's region, as its first (.rows line 3)" in r0.out
          and "close: — — not read — the channel stands for 'last'" in r1.out
          and "open: — — not read — the channel stands for 'first'" in r1.out
          and "high: 105 EUR — over the row's region, as its max" in r1.out
          and "close: 98 EUR — at the end of the row's region, as its last (.rows line 4)" in r2.out
          and "open: — — not read" in r2.out, (r0.out, r1.out, r2.out))
    ok, out = refused('beans/price-sheet.md', 'placement: following', 'placement: point', "'first' is over a region")
    check("gate: rule `line` refuses a `first` on rows that sit at points, which have no start", ok, out)
    # A LINE OF AMOUNTS, AND `at` AT AN INPUT (core 4.17): a fee is the rate of the highest tier at or below a volume
    write('beans/fee-schedule.md', FEES)
    r = save('a market\'s fees by volume', '- action: wrote [[fee-schedule]]')
    check("gate: a schedule's tiers lie on the line of amounts, counted in USD, saved through the gate",
          r.returncode == 0 and clean(), r.out[-900:])
    write('fee.yaml', FEE, T)
    fees = {v: run(PY, 'bin/reckon.py', '--ad-hoc', os.path.join(T, 'fee.yaml'), '--input', f'volume={v}')
            for v in ('75000 USD', '50000 USD', '2000000 USD', '75000 EUR')}
    check("reckon: `at` takes its position from an input — 75000 USD reads the 50000 tier's rate, held from it; 50000 "
          "its own; 2000000 the top tier's, up to the span's end",
          fees['75000 USD'].returncode == 0 and '= 0.08 %' in fees['75000 USD'].out
          and 'state, held from the row before' in fees['75000 USD'].out
          and '= 0.08 %' in fees['50000 USD'].out and '= 0.05 %' in fees['2000000 USD'].out,
          {k: v.out[-400:] for k, v in fees.items()})
    check("...and an amount in another currency lies on another line: refused, naming it",
          fees['75000 EUR'].returncode != 0 and "'amount:75000 EUR' is no position on the line" in fees['75000 EUR'].out,
          fees['75000 EUR'].out[-400:])
    ok, out = refused('beans/fee-schedule.md', 'unit: USD', 'unit: lira', "is no unit of the law")
    check("gate: rule `line` refuses a line of amounts counted in no unit of the law", ok, out)
    r = run(PY, 'bin/seq.py', 'show', 'rain-gauge', 'september')
    check("seq: `show` prints each row at its moment, a gap as a gap, its unit by name",
          r.returncode == 0 and 'counted in hours' in r.out and '2026-09-14 09:00+02:00' in r.out
          and 'no reading was made' in r.out, r.out[:600])
    r = run(PY, 'bin/seq.py', 'course', 'bike-repair')
    check("seq: where the course stands is read from its moves: the step, and how many moves",
          r.returncode == 0 and "course repair on walk walk-bike-repair — at 'waiting-for-part'" in r.out
          and '3 move(s)' in r.out, r.out)
    r = run(PY, 'bin/seq.py', 'check')
    check("seq: `check` is the core's rule `line`, over every bean", r.returncode == 0 and '0 error(s)' in r.out, r.out)
    a, b = run(PY, 'bin/seq.py', 'course', 'bike-repair'), run(PY, 'bin/seq.py', 'course', 'bike-repair')
    check("seq: today's name, bin/seq.py, runs the same tool", a.out == b.out and b.returncode == 0, b.out)

    # ---- RECKON: a reading by its name, ad hoc, refused in today's words, at a pin
    r = run(PY, 'bin/reckon.py', 'bike-repair#waiting')
    check("reckon: a `reckon` statement read by its name — the repairs whose course is at a step of the walk",
          r.returncode == 0 and '= 1 item' in r.out and 'bike-repair' in r.out, r.out)
    write('sum.yaml', 'what: "what Sam paid"\nsteps:\n  - { id: pays, op: select, kind: contract, entries: pay, '
                      'where: [ { path: by, "=": sam } ] }\n  - { id: total, op: sum, of: pays, path: of }\n', T)
    r = run(PY, 'bin/reckon.py', '--ad-hoc', os.path.join(T, 'sum.yaml'))
    check("reckon: a path over statements — `pay.of` of each `pay` Sam made — summed exactly",
          r.returncode == 0 and '= 30 EUR' in r.out, r.out)
    write('old.yaml', text('sum.yaml', T).replace('"=": sam', 'is: sam'), T)
    r = run(PY, 'bin/reckon.py', '--ad-hoc', os.path.join(T, 'old.yaml'))
    check("reckon: a comparator in today's words is refused, naming the core's sign",
          r.returncode != 0 and 'written by its sign in the core: `=`' in r.out, r.out)
    write('ne.yaml', text('sum.yaml', T).replace('"=": sam', '"≠": sam'), T)
    r = run(PY, 'bin/reckon.py', '--ad-hoc', os.path.join(T, 'ne.yaml'))
    check("reckon: `≠`, a sign today's words lacked, is read", r.returncode == 0 and '= 90 EUR' in r.out, r.out)
    # THE UNITS OF A PRODUCT. A ratio is written by the law's code; money, a count and a price are told apart by the
    # whole law, so that each product is in the unit the law gives it or refused by name, never in a unit it lost.
    q = lambda c, u: '{ count: "%s", unit: "%s" }' % (c, u)

    def adhoc(name, body, *more):
        write(f'{name}.yaml', 'what: "a case"\n' + body, T)
        return run(PY, 'bin/reckon.py', '--ad-hoc', os.path.join(T, f'{name}.yaml'), *more)

    def two(name, a, b, op):
        return adhoc(name, f'steps:\n  - {{ id: a, op: constant, value: {a} }}\n  - {{ id: b, op: constant, value: {b} }}\n'
                           f'  - {{ id: c, op: {op}, of: a, with: b }}\n')

    def one_step(name, a, op, more=''):
        return adhoc(name, f'steps:\n  - {{ id: a, op: constant, value: {a} }}\n  - {{ id: c, op: {op}, of: a{more} }}\n')

    def answers(r):
        return [x[2:] for x in r.out.splitlines() if x.startswith('= ')]
    for name, a, b, op, want in (
            ('a-ratio-of-money', q('0.5', '1'), q('10', 'USD'), 'multiply', '5 USD'),
            ('money-by-percent', q('10', 'USD'), q('20', '%'), 'multiply', '2 USD'),
            ('basis-points', q('50', '10*-4'), q('200', 'EUR'), 'multiply', '1 EUR'),
            ('ppm-of-a-mass', q('50', '[ppm]'), q('10', 'kg'), 'multiply', '0.0005 kg'),
            ('two-shares', q('20', '%'), q('50', '%'), 'multiply', '0.1'),
            ('money-over-a-ratio', q('10', 'USD'), q('0.5', '1'), 'divide', '20 USD'),
            ('count-by-its-price', q('2', '{crate}'), q('10', 'USD/{crate}'), 'multiply', '20 USD'),
            ('price-by-its-count', q('10', 'USD/{crate}'), q('2', '{crate}'), 'multiply', '20 USD'),
            ('mass-by-its-price', q('500', 'g'), q('10', 'EUR/kg'), 'multiply', '5 EUR'),
            ('money-over-a-count', q('20', 'USD'), q('2', '{crate}'), 'divide', '10 USD/{crate}'),
            ('money-over-a-mass', q('20', 'USD'), q('2', 'kg'), 'divide', '10 USD/kg'),
            ('money-over-its-price', q('20', 'USD'), q('10', 'USD/{crate}'), 'divide', '2 {crate}'),
            ('a-currency-over-itself', q('10', 'USD'), q('4', 'USD'), 'divide', '2.5'),
            ('a-count-over-itself', q('6', '{crate}'), q('2', '{crate}'), 'divide', '3'),
            ('a-price-over-itself', q('10', 'USD/{crate}'), q('2', 'USD/{crate}'), 'divide', '5')):
        r = two(name, a, b, op)
        check(f"reckon: {name} is {want}", r.returncode == 0 and answers(r) == [want], r.out)
    for name, a, b, op in (
            ('another-count', q('2', '{apple}'), q('10', 'USD/{crate}'), 'multiply'),
            ('another-quantity', q('2', 'kg'), q('10', 'USD/{crate}'), 'multiply'),
            ('two-currencies', q('20', 'EUR'), q('10', 'USD'), 'divide'),
            ('two-prices', q('10', 'USD/{crate}'), q('2', 'EUR/{crate}'), 'divide'),
            ('two-counts', q('6', '{crate}'), q('2', '{apple}'), 'divide'),
            ('a-count-squared', q('6', '{crate}'), q('2', '{crate}'), 'multiply'),
            ('a-count-by-money', q('2', '{crate}'), q('10', 'USD'), 'multiply'),
            ('a-number-over-money', q('3', 'one'), q('2', 'USD'), 'divide'),
            ('no-unit-of-the-law', q('3', 'parsec-ish'), q('2', 'kg'), 'multiply')):
        r = two(name, a, b, op)
        check(f"reckon: {name} is refused by name, and answered in no unit it lost",
              r.returncode != 0 and 'refused: step c:' in r.out and 'Traceback' not in r.out, r.out)
    r = one_step('money-squared', q('3', 'USD'), 'power', ', exponent: 2')
    check("reckon: money squared has no unit, and is refused", r.returncode != 0 and 'has no unit in the law' in r.out, r.out)
    r = one_step('percent-to-one', q('20', '%'), 'convert', ', unit: "1"')
    check("reckon: a percent converts into the law's unit `1`", r.returncode == 0 and answers(r) == ['0.2'], r.out)
    r = one_step('root-of-a-ratio', q('4', '1'), 'square-root')
    check("reckon: a ratio prints with no unit", r.returncode == 0 and answers(r) == ['2'], r.out)
    r = one_step('ln-of-a-percent', q('100', '%'), 'ln')
    check("reckon: `ln` reads a percent", r.returncode == 0 and answers(r) == ['≈ 0.000000'], r.out)
    GIVEN = ('inputs:\n  - { name: x, origin: { act: say }%s }\nsteps:\n  - { id: t, op: constant, value: "2" }\n'
             '  - { id: c, op: multiply, of: x, with: t }\n')
    r = adhoc('plain-digits', GIVEN % ', quantity: number', '--input', 'x=0.00000001')
    check("reckon: an input in plain digits is read", r.returncode == 0 and answers(r) == ['0.00000002'], r.out)
    for name, given, decl in (('e-notation', '1e-8', ', quantity: number'), ('a-word', 'abc', ', quantity: number'),
                              ('a-comma', '1,5', ', quantity: ratio'), ('no-quantity-declared', '1e-8', '')):
        r = adhoc(name, GIVEN % decl, '--input', f'x={given}')
        check(f"reckon: {name} as an input is refused by name, with no traceback",
              r.returncode != 0 and 'refused:' in r.out and repr(given) in r.out and 'Traceback' not in r.out, r.out)
    for key, tsv in (('effort', 'item\timportance\tuncertainty\na\t0.5\t0.2\nb\t0.9\t0.1\n'),
                     ('merge', 'item\tweight\tdelta\tu\na\t0.5\t0.2\t0.1\nb\t0.9\t0.1\t0.1\n'),
                     ('tests', 'item\tweight\tfailed\tseconds\na\t0.5\t2\t10\nb\t0.9\t1\t5\n'),
                     ('controls', 'item\tweight\tdistance\na\t0.5\t0.2\nb\t0.9\t0.1\n'),
                     ('improvements', 'item\tweight\tloss\na\t0.5\t0.2\nb\t0.9\t0.1\n')):
        write(f'order-{key}.tsv', tsv, T)
        r = run(PY, 'bin/reckon.py', 'order', key, os.path.join(T, f'order-{key}.tsv'))
        check(f"reckon: the ordering key `{key}` orders its items", r.returncode == 0 and 'refused' not in r.out, r.out)
    # DIGITAL TOKENS AND RATES (core 4.16): a rate is met by the currency under its line, and derived by no division.
    for name, a, b, op, want in (
            ('an-amount-by-its-rate', q('2', 'BTC'), q('65000', 'USDT/BTC'), 'multiply', '130000 USDT'),
            ('a-rate-by-its-amount', q('65000', 'USDT/BTC'), q('2', 'BTC'), 'multiply', '130000 USDT'),
            ('an-amount-over-its-rate', q('130000', 'USDT'), q('65000', 'USDT/BTC'), 'divide', '2 BTC'),
            ('a-price-in-a-token', q('2', '{wafer}'), q('3.5', 'USDT/{wafer}'), 'multiply', '7 USDT'),
            ('a-rate-over-itself', q('10', 'USD/EUR'), q('5', 'USD/EUR'), 'divide', '2'),
            ('a-fee-on-a-token', q('10', '10*-4'), q('2', 'ETH'), 'multiply', '0.002 ETH'),
            ('less-of-two', q('3', 'USD'), q('5', 'USD'), 'least', '3 USD'),
            ('greater-of-two', q('3', 'USD'), q('5', 'USD'), 'greatest', '5 USD'),
            ('less-across-units', q('1500', 'mm'), q('2', 'm'), 'least', '1500 mm'),
            ('greater-in-the-first-unit', q('1500', 'mm'), q('2', 'm'), 'greatest', '2000 mm')):
        r = two(name, a, b, op)
        check(f"reckon: {name} is {want}", r.returncode == 0 and answers(r) == [want], r.out)
    for name, a, b, op in (('an-amount-by-another-rate', q('1', 'ETH'), q('65000', 'USDT/BTC'), 'multiply'),
                           ('a-rate-derived-by-dividing', q('130000', 'USDT'), q('2', 'BTC'), 'divide'),
                           ('least-of-two-currencies', q('3', 'USD'), q('5', 'EUR'), 'least'),
                           ('greatest-of-money-and-a-mass', q('3', 'USD'), q('5', 'kg'), 'greatest')):
        r = two(name, a, b, op)
        check(f"reckon: {name} is refused by name", r.returncode != 0 and 'refused: step c:' in r.out and 'Traceback' not in r.out, r.out)
    r = one_step('magnitude-of-a-debt', q('-3', 'USD'), 'magnitude')
    check("reckon: `magnitude` drops the sign and keeps the unit", r.returncode == 0 and answers(r) == ['3 USD'], r.out)

    def cut(name, value, more, tick=None):
        t = f'  - {{ id: t, op: constant, value: {tick} }}\n' if tick else ''
        return adhoc(name, f'steps:\n  - {{ id: a, op: constant, value: {value} }}\n{t}  - {{ id: c, op: cut, of: a, {more} }}\n')
    half = q('0.5', 'USD')
    for name, value, more, tick, want in (
            ('a-tie-to-even', q('1.005', 'USD'), 'places: 2, mode: ties-to-even', None, '1 USD'),
            ('a-tie-away', q('1.005', 'USD'), 'places: 2, mode: ties-to-away', None, '1.01 USD'),
            ('significant-digits', q('123456', 'kg'), 'digits: 3, mode: toward-zero', None, '123000 kg'),
            ('digits-of-a-small-one', q('0.0012345', 'BTC'), 'digits: 2, mode: ties-to-even', None, '0.0012 BTC'),
            ('tens', q('1234', 'USD'), 'places: -1, mode: ties-to-even', None, '1230 USD'),
            ('toward-zero-below-zero', q('-1.2', 'USD'), 'places: 0, mode: toward-zero', None, '-1 USD'),
            ('toward-positive-below-zero', q('-1.2', 'USD'), 'places: 0, mode: toward-positive', None, '-1 USD'),
            ('toward-negative-below-zero', q('-1.2', 'USD'), 'places: 0, mode: toward-negative', None, '-2 USD'),
            ('a-tick-to-nearest', q('-0.03429208', 'USD'), 'tick: t, mode: ties-to-away', half, '0 USD'),
            ('a-tick-down', q('-0.03429208', 'USD'), 'tick: t, mode: toward-negative', half, '-0.5 USD'),
            ('a-tick-in-another-unit', q('1234', 'g'), 'tick: t, mode: toward-zero', q('1', 'kg'), '1000 g'),
            ('nothing-is-still-nothing', q('0', 'USD'), 'digits: 3, mode: ties-to-even', None, '0 USD')):
        r = cut(name, value, more, tick)
        check(f"reckon: cut, {name} is {want}", r.returncode == 0 and answers(r) == [want], r.out)
    r = cut('a-cut-with-its-uncertainty', '{ count: "1.234", unit: m, u: { count: "0.01", unit: m } }', 'places: 1, mode: ties-to-even')
    check("reckon: a cut combines a value's u with its own", r.returncode == 0 and '(u 0.031 m)' in r.out, r.out)
    for name, more, tick in (('two-at-once', 'places: 2, digits: 3, mode: toward-zero', None), ('none-at-all', 'mode: toward-zero', None),
                             ('a-zero-tick', 'tick: t, mode: toward-zero', q('0', 'USD')), ('another-quantity', 'tick: t, mode: toward-zero', q('1', 'kg')),
                             ('half-a-place', 'places: 1.5, mode: toward-zero', None), ('no-digits', 'digits: 0, mode: toward-zero', None)):
        r = cut(name, q('1.5', 'USD'), more, tick)
        check(f"reckon: cut, {name} is refused by name", r.returncode != 0 and 'refused: step c:' in r.out and 'Traceback' not in r.out, r.out)
    pinned = head()
    write('beans/bike-repair.md', text('beans/bike-repair.md').replace(
        '  - pay:    { id: tool,', '  - move:   { id: mended, by: ali, of: self, through: repair, '
                                   'at: [now, "walk-bike-repair#looked-at"] }\n'
                                   '  - say:    { by: ali, of: [mended], at: now }\n'
                                   '  - pay:    { id: tool,'))
    r = save('the bicycle is mended', '- action: [[bike-repair]] moved to mended')
    now = run(PY, 'bin/reckon.py', 'bike-repair#waiting')
    then = run(PY, 'bin/reckon.py', 'bike-repair#waiting', '--at', pinned, '--moment', '2026-10-01T12:00Z')
    check("reckon: read at a pinned commit, a reading gives what the garden held then (1), and now what it holds (0)",
          r.returncode == 0 and '= 0 item' in now.out and '= 1 item' in then.out, now.out + then.out + r.out[-400:])

    # ---- LEDGER: pay and bear
    r = run(PY, 'bin/ledger.py', 'bike-repair')
    check("ledger: what each paid less what each bears, per currency, exactly — and who owes whom",
          r.returncode == 0 and 'ali +30 EUR · sam -30 EUR' in r.out and 'sam owes ali 30 EUR' in r.out
          and 'borne by ali 60 EUR, sam 30 EUR' in r.out, r.out)
    check("ledger: a clause is its `can` and the figure it stands under", 'mend  obligatory: ali' in r.out, r.out)
    r = run(PY, 'bin/ledger.py', '--between', 'sam', 'ali')
    check("ledger: --between nets the two across the agreements they share (today's name, the same tool)",
          r.returncode == 0 and 'net, across 1 agreement' in r.out and 'sam owes ali 30 EUR' in r.out, r.out)
    r = run(PY, 'bin/ledger.py', 'bike-repair', '--json')
    try:
        J = json.loads(r.out)
        A = J['agreements'][0]
    except (ValueError, KeyError, IndexError):
        J, A = {}, {}
    tool = next((t for t in A.get('transactions') or [] if t.get('id') == 'tool'), {})
    check("ledger --json: the same reading as data — positions, the debt netted, a transaction's shares, every amount a "
          "count as text and never a JSON number, and the clause with its figure",
          r.returncode == 0 and A.get('bean') == 'bike-repair'
          and {(p['party'], p['count'], p['unit']) for p in A.get('positions', [])} == {('ali', '30', 'EUR'), ('sam', '-30', 'EUR')}
          and [(d['from'], d['to'], d['count']) for d in A.get('debts', [])] == [('sam', 'ali', '30')]
          and [(b['by'], b['count']) for b in tool.get('borne', [])] == [('ali', '60'), ('sam', '30')]
          and [(c['id'], c['figures']) for c in A.get('clauses', [])] == [('mend', ['obligatory'])]
          and not re.search(r'"count": -?[0-9]', r.out)
          and [(n['from'], n['to'], n['count']) for n in J.get('net', [])] == [('sam', 'ali', '30')], r.out[-1500:])
    r = run(PY, 'bin/ledger.py', '--between', 'sam', 'ali', '--json')
    check("ledger --between --json: the pair's net, as the prose nets it",
          r.returncode == 0 and '"between": [' in r.out and '"from": "sam"' in r.out and '"count": "30"' in r.out, r.out[-800:])
    # SHARES OF AN AGREEMENT (ratified 2026-10-14): a `bear` of the agreement itself holds for each payment it holds that
    # names no bearers of its own and pays none of the agreement's bearers — a transfer between them is no shared cost
    write('beans/flat-share.md', '---\nbean: flat-share\nkind: contract\n'
          'title: "flat-share — Sam and Ali share the flat\'s costs"\nsummary: "What the flat costs, halved."\nstatements:\n'
          '  - say:    { by: sam, at: now }\n  - own:    { by: theone, of: self }\n'
          '  - answer: { by: sam, of: self, as: law }\n  - answer: { by: ali, of: self, as: law }\n'
          '  - agree:  { by: [sam, ali], of: "the flat\'s costs, halved", through: spoken }\n'
          '  - bear:   { id: half-sam, by: sam, of: self, share: "1" }\n  - bear:   { id: half-ali, by: ali, of: self, share: "1" }\n'
          '  - pay:    { id: food, by: sam, of: { count: "80", unit: EUR }, at: "2026-10-01" }\n'
          '  - pay:    { id: gift, by: sam, of: { count: "30", unit: EUR }, at: "2026-10-02" }\n'
          '  - bear:   { by: sam, of: gift }\n'
          '  - pay:    { id: back, by: ali, to: sam, of: { count: "25", unit: EUR }, at: "2026-10-03" }\n'
          '  - bear:   { by: sam, of: back }\n'
          '  - pay:    { id: lent, by: sam, to: ali, of: { count: "10", unit: EUR }, at: "2026-10-04" }\n'
          '---\nThe flat.\n')
    r0 = save('the flat shared', '- action: wrote [[flat-share]]')
    r = run(PY, 'bin/ledger.py', 'flat-share', '--json')
    try:
        F = {t['id']: t for t in json.loads(r.out)['agreements'][0]['transactions']}
    except (ValueError, KeyError, IndexError):
        F = {}
    check("an agreement's shares: the gate takes a `bear` of the agreement itself; the food, naming no bearers, is borne "
          "half each as the agreement shares it, Ali owing Sam 40; the gift by its own share, Sam's alone; Ali's 25 back "
          "by its own; and what Sam lent Ali, paying one of the agreement's bearers, by the law's default",
          r0.returncode == 0 and (F.get('food') or {}).get('source') == 'agreement'
          and [(x['by'], x['count']) for x in F['food'].get('borne', [])] == [('ali', '40'), ('sam', '40')]
          and [(o['from'], o['to'], o['count']) for o in F['food'].get('owes', [])] == [('ali', 'sam', '40')]
          and (F.get('gift') or {}).get('source') == 'payment' and not F['gift'].get('owes')
          and (F.get('back') or {}).get('source') == 'payment'
          and (F.get('lent') or {}).get('source') == 'default', (r0.out[-600:], r.out[-1500:]))
    r = run(PY, 'bin/ledger.py', 'flat-share')
    check("...and netted, as the prose reads it: Ali owes Sam 15 (40 of the food, less the 25 he gave back)",
          r.returncode == 0 and 'ali owes sam 15 EUR' in r.out, r.out[-900:])
    # A PAYMENT A CLAUSE ASKS IS NOT A PAYMENT MADE: the rent the lease asks each month is the `of` of its clause, and
    # only the deposit moved. The rent is read under its clause, never among what moved.
    write('beans/room-lease.md', '---\nbean: room-lease\nkind: contract\n'
          'title: "room-lease — Ali rents a room from Sam"\n'
          'summary: "Ali rents Sam\'s spare room: a deposit paid once, the rent asked each month."\nstatements:\n'
          '  - say:    { by: sam, at: now }\n  - own:    { by: theone, of: self }\n'
          '  - answer: { by: sam, of: self, as: law }\n  - answer: { by: ali, of: self, as: law }\n'
          '  - agree:  { by: sam, of: "the spare room", through: written, as: landlord }\n'
          '  - agree:  { by: ali, of: "the spare room", through: written, as: tenant }\n'
          '  - pay:    { id: rent, by: ali, to: sam, of: { count: "300", unit: EUR } }\n'
          '  - obligatory: { id: monthly, of: rent, through: self, note: "the rent, on the first of each month", '
          'clause: { due: "2026-11-01", every: { of: time, in: gregorian-civil, each: month, at: "1" } } }\n'
          '  - pay:    { id: deposit, by: ali, to: sam, of: { count: "100", unit: EUR }, at: "2026-10-05" }\n'
          '  - bear:   { by: sam, of: deposit }\n---\nThe lease of the spare room.\n')
    r = save('the room lease', '- action: added [[room-lease]]')
    r1 = run(PY, 'bin/ledger.py', 'room-lease')
    r2 = run(PY, 'bin/ledger.py', 'room-lease', '--json')
    try:
        L = json.loads(r2.out)['agreements'][0]
    except (ValueError, KeyError, IndexError):
        L = {}
    block = r1.out.split('transactions (')[-1].split('position (paid less borne)')[0].splitlines()[1:]
    moved = [ln.split()[0] for ln in block if ln.startswith('     ') and ln.strip()]
    check("ledger: a payment a clause asks (the rent) is no payment made — among what moved is the deposit alone; the "
          "rent is read under its clause, its amount from its form; as data too",
          r.returncode == 0 and r1.returncode == 0 and 'transactions (1):' in r1.out and moved == ['deposit']
          and 'monthly  obligatory: ali' in r1.out and 'amount 300 EUR' in r1.out
          and 'sam owes ali 100 EUR' in r1.out
          and [t['id'] for t in L.get('transactions', [])] == ['deposit']
          and [c['id'] for c in L.get('clauses', [])] == ['monthly'],
          r.out[-400:] + r1.out[-1200:] + r2.out[-600:])

    # ---- GARDEN, WHERE, STALE, POS, CURSOR
    r = run(PY, 'bin/garden.py')
    check("garden: says it is a garden of the core, and what it holds", r.returncode == 0
          and f'the core, core@{VERSION}' in r.out and 'statements' in r.out, r.out)
    r = run(PY, 'bin/where.py', 'app')
    check("where: a `root:` location of the core resolved through this host's roots (kept in `details`): HERE",
          r.returncode == 0 and 'HERE' in r.out and os.path.join(T, 'src', 'app') in r.out, r.out)
    r = run(PY, '-c', 'import sys; sys.path.insert(0, "bin"); import where; _h, fm, names = where.here(); '
            'print(where.on_host("unix-filesystem:root:src/app", where.roots_of(fm), names)[0], '
            'where.on_host("unix-filesystem:elsewhere:/x", {}, names)[0])')
    check("where: a position written with its system (`unix-filesystem:root:src/app`, as the gate asks where two systems "
          "read one spelling) resolves on this host as the bare position does (on_host, which act.py, routines.py and a "
          "walk's tool ask), and one on another host is not here",
          r.returncode == 0 and r.out.split() == [os.path.join(T, 'src', 'app'), 'None'], r.out[-600:])
    r = run(PY, 'bin/stale.py')
    check("stale: a cache `details` keeps is given its verdict (a key no machine can check: unknown)",
          'app.analysis_cache[structure]' in r.out and '1 unknown' in r.out, r.out)
    r = run(PY, 'bin/pos.py', '--verify')
    check("pos: the position index of the core — a statement a figure takes a stance on; the live risk found",
          r.returncode == 0 and re.search(r'1\s+LIVE RISK', r.out) is not None, r.out)
    r = run(PY, 'bin/cursor.py', os.path.join(T, 'src', 'app', 'main.py'))
    check("cursor: a file under a root resolves to the bean whose location covers it (part 5 left this to `where`)",
          r.returncode == 0 and 'cursor -> app' in r.out and 'resolved from a FILE' in r.out, r.out[:600])

    # ---- TRANSLATE: today's words of the forms, written in statements, every value placed
    O = os.path.join(T, 'old')
    for d in ('beans', 'mappings'):
        os.makedirs(os.path.join(O, d))
    run('git', 'init', '-q', cwd=O)
    write('GARDEN.md', "---\ngarden: old\nextends: std-vocab@32.1\ngardener: sam\nzone: Europe/Istanbul\n---\nx\n", O)
    write('mappings/walk.md', """---
mapping: walk
kind: procedure
title: "walk"
steps:
  - { id: asked, do: "asked", by: owner, next: [ { to: done, when: "yes" }, { to: dropped } ] }
  - { id: done, do: "done", final: true }
  - { id: dropped, do: "dropped", exit: true, reasons: [no-time] }
---
x
""", O)
    write('beans/case.md', """---
bean: case
genos: contract
title: "case"
courses:
  c: { walk: { mapping: walk } }
moves:
  - { course: c, at: "2026-09-20 10:00+03:00", step: asked, by: sam }
selections:
  open:
    what: "the open cases"
    steps:
      - { id: s, op: select, genos: contract, where: [ { path: genos, is: contract } ] }
series:
  temp:
    grid: { of: time, in: gregorian-civil, every: { count: 1, unit: hour }, from: "2026-09-14 06:00+02:00" }
    unit: hour
    holds:
      - { name: t, quantity: temperature, unit: kelvin, stands_for: point }
    rows: |
      t
      290
---
x
""", O)
    from core import translate as TR, law as LAW, standards  # noqa: E402
    ctx = TR.Context(O, LAW.Law.load(), standards.here())
    got = {}
    for p in ('mappings/walk.md', 'beans/case.md'):
        t_, b_ = TR.translate_bean(os.path.join(O, p), p, ctx)
        got[p] = (t_, TR.verify(b_, t_))
    w, c = got['mappings/walk.md'][0], got['beans/case.md'][0]
    check("translate: every value of today's walk, course, moves, reading and series is placed (the count holds)",
          not got['mappings/walk.md'][1] and not got['beans/case.md'][1], [g[1] for g in got.values()])
    check("translate: a step is a `step` — `do` its `as`, `next` its `to`, a way's words in `walk.ways` — and a "
          "bean that said nobody knew it says so",
          "- step: {id: asked, as: asked, by: owner, to: [done, dropped], walk: {ways: [{to: done, when: 'yes'}]}}" in w
          and "final: 'true'" in w and 'say: {by: unknown' in w, w)
    check("translate: a course is `be` as order on the walk, a move reaches `<walk>#<step>` through it",
          "- be: {id: c, by: self, at: walk, as: order}" in c
          and "- move: {of: self, through: c, at: ['2026-09-20 10:00+03:00', walk#asked], by: sam}" in c, c)
    check("translate: a reading is `reckon` — `genos` its `kind`, a comparator by its sign — and a series `record`, "
          "its units UCUM's", "kind: contract, where: [{path: kind, '=': contract}]" in c and '- record:' in c
          and 'unit: h' in c and 'unit: K' in c, c)
except Exception as e:
    import traceback
    traceback.print_exc()
    FAILS.append(f"the suite raised {type(e).__name__}: {e}")
finally:
    shutil.rmtree(T, ignore_errors=True)

print(f"\ncore_read: {len(FAILS)} failed")
sys.exit(1 if FAILS else 0)
