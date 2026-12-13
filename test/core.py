#!/usr/bin/env python3
"""The core engine (core/): the law proved whole, a garden written in statements, every verb row, and every rule.

Reads with every value a string, and refuses a key written twice. Reads positions in the standards' systems: a day that
does not exist, a bare number two systems read, an extent that runs backwards, a day with no zone to be reckoned in.
Proves the face, the verbs' rows and the levels consistent. Judges the refinery's example garden (with the corrections
the engine makes) and finds nothing; finds nothing in the cases that must pass beside it; and refuses each bad case by
the rule it names, every rule but `ratify` (the commit's) having one. Then, for each of the law's verbs, a statement
made from its own row — its required roles, then every role — passes; dropping a required role, adding one it does not
take, and filling a role with what fits no shape are each refused. Last, `core/check.py` judges a garden on disk.
"""
import os, shutil, subprocess, sys, tempfile

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.append(os.path.join(ROOT, 'test'))   # last: test/core.py is no package `core`
import machine  # noqa: E402
machine.ensure()      # its time source and standards cache, not the machine's
from core import engine, frame, read, translate  # noqa: E402
from core.law import Law, listed, shapes_of  # noqa: E402

FAILS = []


def check(name, cond, detail=""):
    print(("PASS  " if cond else "FAIL  ") + name + ("" if cond else "  — " + str(detail)[:900]))
    if not cond:
        FAILS.append(name)


# ------------------------------------------------------------------------------------------------ reading
r = read.loads("on: 2026-10-01\nshare: 1\nflag: true\n")
check("every key and value is read as a string: `on`, a day, a number, a flag",
      r == {'on': '2026-10-01', 'share': '1', 'flag': 'true'}, r)
try:
    read.loads("a: 1\nb: 2\na: 3\n")
    check("a key written twice is refused", False)
except read.Unread as e:
    check("a key written twice is refused, before YAML can keep only the last", 'written twice' in str(e), e)

# ------------------------------------------------------------------------------------------------ the frame
LAW0 = Law.load()
S = LAW0.std.systems
ZONE = 'Asia/Tehran'
for text, system in [('2026-10-01', 'gregorian-civil'), ('persian:1405-07-09', 'persian-calendar'),
                     ('192.0.2.10', 'ipv4'), ('2001:db8::1', 'ipv6'), ('tcp-port:445', 'tcp-port'),
                     ('ordinal:3', 'ordinal-number'), ('EPSG:4326;35.6892,51.3890', 'geographic'),
                     ('2026-10-01/2027-09-30', 'gregorian-civil'), ('persian:1405-07-09/1406-07-08', 'persian-calendar'),
                     ('2026-10-01 10:00+03:30', 'gregorian-civil'), ('1727740800000', 'unix-epoch'),
                     ('ordinal:3/5', 'ordinal-number'), ('now', 'now')]:
    try:
        got = frame.read(text, S, ZONE).system
    except frame.Refused as e:
        got = f"refused: {e}"
    check(f"the frame reads {text!r} in {system}", got == system, got)
for text, why in [('445', 'read by 3 systems'), ('next tuesday', 'in no system'), ('persian:1404-12-30', 'not a day'),
                  ('2026-02-30', 'not a day'), ('2027-01-01/2026-01-01', 'starts after it ends'),
                  ('2026-10-01T24:30+03:30', 'no clock reading'), ('2001:DB8::1', 'in no system')]:
    try:
        frame.read(text, S, ZONE)
        check(f"the frame refuses {text!r}", False, 'read')
    except frame.Refused as e:
        check(f"the frame refuses {text!r}: {e}", why in str(e), e)
try:
    frame.read('2026-10-01', S, None)
    check("a day with no zone to be reckoned in is refused", False)
except frame.Refused as e:
    check("a day with no zone to be reckoned in is refused: its place half is the bearer's", 'names none' in str(e), e)

# ------------------------------------------------------------------------------------------------ the law
check("the law is whole: the face's 21 verbs, the 50 rows and the 23 levels of bodies, 0 problems",
      not LAW0.problems() and len(LAW0.verbs) == 71 and len(LAW0.levels) == 29, LAW0.problems())
CASES = read.data(os.path.join(ROOT, 'test', 'core-cases.yaml'))
LAW = Law.load(('VOCAB.md', CASES['vocab']))
check(f"...and with the cases' own rows ({len(LAW.kinds)} kinds, {len(LAW.namespaces)} namespaces, {len(LAW.flows)} "
      f"flows)", not LAW.problems(), LAW.problems())
units = LAW0.units
check(f"units are UCUM's, the law's English name attached: each of the law's {len(units)} units is a row "
      f"(kg is kilogram, GiBy gibibyte, {{item}} item, Ohm ohm), and those UCUM cannot write say why — the two "
      f"attenuations (§22), a rack's unit, the radio's dBm, the phon and the toman",
      len(units) == 214 and units['kg']['name'] == 'kilogram' and units['GiBy']['name'] == 'gibibyte'
      and units['{item}']['name'] == 'item' and units['Ohm']['name'] == 'ohm'
      and [u for u, r in units.items() if r.get('ucum') == 'false']
      == ['decibel-per-metre', 'decibel-per-kilometre', 'rack-unit', 'dBm', 'phon', 'IRT']
      and all(r.get('why') for r in units.values() if r.get('ucum') == 'false'), len(units))
dims = {d['dimension']: d for d in LAW0.std.tables['dimensions']}
check("the dimensions stand on the ladder (2026-10-10): the frame's two faces; mass and charge beside each other on "
      "the force fields, charge holding for a body and mass by the foundation weight; temperature on mass while an ensemble, "
      "held by a material; "
      "money on reason, held by what is carried, a sayable; information no dimension but a count held by a sayable, as "
      "ISO/IEC 80000-13 gives it dimension one; a rock a material, and the celestial body gravitation's first step",
      set(dims) == {'time', 'length', 'mass', 'charge', 'temperature', 'money'}
      and dims['charge']['stands'] == [{'at': 'force-field', 'as': 'possible-on'}]
      and dims['mass']['stands'] == [{'at': 'force-field', 'as': 'possible-on'}]
      and dims['temperature']['holds_for'] == {'level': 'material'}
      and LAW0.levels['material']['stands'] == [{'at': 'elementary-particle', 'as': 'made-of', 'while': 'ensemble'}]
      and LAW0.levels['elementary-particle']['stands'] == [{'at': 'force-field', 'as': 'made-of'}, {'at': 'matter-field', 'as': 'made-of'}]
      and LAW0.levels['matter-field']['stands'] == [{'at': 'force-field', 'as': 'possible-on'}]
      and 'gravitational one' in LAW0.levels['space-time']['meaning'] and dims['charge']['holds_for'] == 'body'
      and dims['temperature']['stands'] == [{'at': 'mass', 'as': 'possible-on', 'while': 'ensemble'}]
      and dims['money']['holds_for'] == 'sayable' and 'holds_for' not in dims['mass']
      and LAW0.std.quantities['information'].get('of') == {} and LAW0.std.quantities['information']['holds_for'] == 'sayable'
      and LAW0.std.quantities['data-rate']['of'] == {'time': '-1'} and 'rock' not in LAW0.levels
      and LAW0.levels['celestial-body']['stands'] == [{'at': 'material', 'as': 'made-of'}]
      and 'ensemble' in LAW0.conditions, dims)
bad_dims = Law.load(('VOCAB.md', {}))
kept = bad_dims.std.tables['dimensions']             # the standards are read once per process: put them back after
bad_dims.std.tables['dimensions'] = [dict(d, stands=[{'at': 'temperature', 'as': 'possible-on'}])
                                     if d['dimension'] == 'mass' else d for d in kept]
probs = [m for _r, _w, m in bad_dims.problems() if 'never a circle' in m]
bad_dims.std.tables['dimensions'] = kept
check("...and a dimension that stands on itself through those beneath it is refused: the ladder is never a circle",
      probs, bad_dims.problems())
kept_levels = dict(bad_dims.levels)                   # one path, one statement: a sibling another path gives is refused
bad_dims.levels['galaxy'] = dict(kept_levels['galaxy'], stands=listed(kept_levels['galaxy'].get('stands')) +
                                  [{'at': 'celestial-body', 'as': 'made-of'}])
bad_dims.std.tables['dimensions'] = [dict(d, holds_for='body') if d['dimension'] == 'temperature' else d for d in kept]
twice = [m for _r, _w, m in bad_dims.problems() if 'one path, one statement' in m or 'never its carrier' in m]
bad_dims.levels.clear(); bad_dims.levels.update(kept_levels)
bad_dims.std.tables['dimensions'] = kept
check("...and a stand or a bearer another path already gives is refused: a galaxy on celestial bodies beside its "
      "planetary systems, temperature held for what mass's foundation already holds it for (one path, one statement)",
      len(twice) == 2 and any('celestial-body as made-of' in m for m in twice)
      and any('a copy of what mass holds for' in m for m in twice), twice)
ns = LAW0.namespaces
again = Law.load(('VOCAB.md', {'namespaces': [{'namespace': 'dns', 'once': 'true'}]})).problems()
check(f"the standards' namespaces are the core's and its profiles' ({len(ns)}: dns, mail, e164, ieee-eui48, a garden's id "
      f"and the names a garden gives…), each giving once but a mailbox, a line, a listed company's code and a symbol at "
      f"a market, which may be shared or given again, and a garden that declares one again is refused",
      {'dns', 'mail', 'e164', 'ieee-eui48', 'uuid', 'sha-256', 'blake3', 'openpgp', 'ssh', 'passkey', 'wireguard', 'garden-id',
       'garden', 'ror', 'wikidata', 'orcid', 'ifc-guid', 'dicom-uid', 'gs1', 'tr-tckn', 'ir-national-code', 'lei', 'mic',
       'sec-cik', 'edinet', 'dart', 'twse', 'isin', 'figi', 'ticker'} == set(ns)
      and sorted(n for n, r in ns.items() if r.get('once') != 'true') == ['e164', 'mail', 'ticker', 'twse']
      and sorted(n for n, r in ns.items() if r.get('home')) == ['figi', 'isin', 'ticker']
      and any('`dns` is declared already' in m for _r, _w, m in again),
      (sorted(ns), again))
import re as _re
PK = 'kp7Ql1yS0p8xM2dQ4fG6hJ8kL0nP2rT4vX6zB8dF0hJ' + '.' + 'pQECAyYgASFYI' + 'A' * 40 + 'IlggB' + 'B' * 40
check("...a passkey is named by its credential id and its COSE public key, each in base64url, and nothing else is one",
      _re.match(ns['passkey']['pattern'], PK) and not _re.match(ns['passkey']['pattern'], 'SHA256:abc')
      and not _re.match(ns['passkey']['pattern'], PK.replace('.', '+')) and ns['passkey'].get('once') == 'true',
      ns.get('passkey'))
import base64 as _b64
# an Ed25519 public key as WebAuthn gives it, the shortest COSE key (alg is required): { 1: 1 (OKP), 3: -8 (EdDSA),
# -1: 6 (Ed25519), -2: its 32 bytes }, 42 bytes, 56 characters of base64url
ED = _b64.urlsafe_b64encode(bytes.fromhex('a4010103272006215820') + bytes(range(32))).rstrip(b'=').decode()
check("...and an Ed25519 passkey is one too, its COSE key 42 bytes, 56 characters: the shortest WebAuthn gives",
      len(ED) == 56 and _re.match(ns['passkey']['pattern'], PK.split('.')[0] + '.' + ED)
      and not _re.match(ns['passkey']['pattern'], PK.split('.')[0] + '.' + ED[:55]), (len(ED), ns['passkey']['pattern']))
import types as _types  # noqa: E402
from core import profiles as _profiles  # noqa: E402
_rack = _types.SimpleNamespace(id='rack-a', kind='host', items=[
    (0, 'hold', {'by': 'self', 'of': {'count': '42', 'unit': 'rack-unit'}}),
    (1, 'be', {'by': 'self', 'at': 'rack-b', 'as': 'location', 'placed': {'takes': {'count': '2', 'unit': 'rack-unit'}}})])
_rack.current = _rack.items
_was = getattr(LAW0, 'taken', None)
try:
    LAW0.taken = []
    _without = _profiles.problems(_types.SimpleNamespace(L=LAW0), _rack)
    LAW0.taken = ['network']
    _within = _profiles.problems(_types.SimpleNamespace(L=LAW0), _rack)
finally:
    LAW0.taken = _was
_ru = LAW0.unit('rack-unit') or {}
check("a rack unit is the network profile's, EIA-310's 1.75 inches (889/20000 m exactly): a quantity in it, in a role or "
      "a form, is refused where the garden does not take that profile, and read where it does",
      _ru.get('factor') == ['889', '20000'] and _ru.get('quantity') == 'length' and LAW0.home_of('units', 'rack-unit') == 'network'
      and len([m for _w, m in _without if '`rack-unit`' in m and "network profile's" in m]) == 2 and not _within,
      (_ru, _without, _within))
check("...a unit written by its English name is refused, naming its code; a currency is ISO 4217's",
      "English name of `kg`" in LAW0.has('units', 'kilogram') and not LAW0.has('units', 'XTS')
      and LAW0.has('units', 'dB/m'), LAW0.has('units', 'kilogram'))
bad_law = Law.load(('VOCAB.md', {'kinds': [{'kind': 'poem', 'nature': 'sayable', 'organisation': 'device'},
                                            {'kind': 'stone', 'nature': 'body', 'organisation': 'discourse'}],
                                 'verbs': [{'verb': 'pay', 'roles': {}}],
                                 'tables': {'modes': ['grudging'], 'units': ['furlong']},
                                 'units': [{'unit': 'fur', 'name': 'furlong', 'quantity': 'distance'}]}))
probs = bad_law.problems()
check("the law refuses a sayable placed on the made and a body on the said, a verb of a name taken, a row added to the "
      "face's table, a unit added as a bare name, and a unit of a quantity the law has not",
      sum('a kind' in m for _r, _w, m in probs) == 2 and any('declared already' in m for _r, _w, m in probs)
      and any('a table of the face' in m for _r, _w, m in probs) and any('a row of `units`' in m for _r, _w, m in probs)
      and any("'distance' is no quantity" in m for _r, _w, m in probs), probs)
# A KIND BY ITS POSITIONS (core 4.0): each on its line, a power a body's reaching its organisation, none read from another
ladder_law = Law.load(('VOCAB.md', {'kinds': [
    {'kind': 'k-off-line', 'nature': 'body', 'organisation': 'living'},
    {'kind': 'k-sayable-power', 'nature': 'sayable', 'organisation': 'statement', 'rung': 'reason'},
    {'kind': 'k-unreached', 'nature': 'body', 'organisation': 'device', 'rung': 'reason'},
    {'kind': 'k-twice', 'nature': 'body', 'organisation': 'device', 'matter': 'material'},
    {'kind': 'k-level', 'nature': 'body', 'level': 'organism'},
    {'kind': 'k-animal', 'nature': 'body', 'organisation': 'organism', 'bios': 'living', 'rung': 'sensitive'},
    {'kind': 'k-nest', 'nature': 'body', 'matter': 'material', 'bios': 'organic'}],
    'levels': [{'level': 'l-groundless', 'line': 'organisation', 'stands': [], 'meaning': 'x', 'vacant': 'a case'}],
    'schemes': [{'scheme': 's-frame', 'classifies': 'x', 'publisher': 'x', 'url': 'x', 'levels': [{'level': 'x'}],
                 'neighbours': 'none', 'sources': 'x', 'holding': 'at-authority', 'at': ['taxis']},
                {'scheme': 's-twice', 'classifies': 'x', 'publisher': 'x', 'url': 'x', 'levels': [{'level': 'x'}],
                 'neighbours': 'none', 'sources': 'x', 'holding': 'at-authority', 'at': ['organ', 'organ']}]}))
lp = [(w, m) for _r, w, m in ladder_law.problems()]
check("a kind by its positions: one off its line, a power of a sayable, a rung that reaches no organisation of its own, "
      "a matter its organisation is made of already, and the old `level` are refused; an animal (organism, living, "
      "sensitive) and a nest (material, organic) stand; a scheme's `at` names no frame and a position once; a "
      "position that reaches no frame is refused, the frame the ground of every line",
      any(w == 'kind k-off-line' and 'no position of the line organisation' in m for w, m in lp)
      and any(w == 'kind k-sayable-power' and "a body's power" in m for w, m in lp)
      and any(w == 'kind k-unreached' and 'stands on none of its other positions' in m for w, m in lp)
      and any(w == 'kind k-twice' and 'made of already' in m for w, m in lp)
      and any('kinds[4]' in w and 'level: no field' in m for w, m in lp)
      and not any(w in ('kind k-animal', 'kind k-nest') for w, m in lp)
      and any("s-frame" in w and "'taxis' is no position" in m for w, m in lp)
      and any("s-twice" in w and 'a position twice' in m for w, m in lp)
      and any(w == 'level l-groundless' and 'stands on no frame' in m for w, m in lp), lp)
check("...and the law's own kinds: a person holds organism, living and reason, and stands at sensitive, as the rungs "
      "nest; a host holds device alone, and is at no rung",
      LAW0.positions('person') == {'organisation': 'organism', 'bios': 'living', 'rung': 'reason'}
      and LAW0.at_rung('person', 'reason') and LAW0.at_rung('person', 'sensitive')
      and LAW0.positions('host') == {'organisation': 'device'} and not LAW0.at_rung('host', 'reason')
      and LAW0.natures_of('statement') == ['sayable'] and LAW0.natures_of('device') == ['body'],
      (LAW0.positions('person'), LAW0.positions('host')))


# ------------------------------------------------------------------------------------------------ a garden
def bean(bid, kind, statements, header=None):
    h = {'bean': bid, 'kind': kind, 'title': bid, 'statements': statements}
    h.update(header or {})
    return engine.Bean(bid, header=h)


def garden(extra=(), base=True, zone=ZONE):
    beans = {bid: bean(bid, b['kind'], b['statements']) for bid, b in CASES['garden'].items()} if base else {}
    for b in extra:
        beans[b.id] = b
    return engine.Garden(beans, zone, files=['VOCAB.md', 'GARDEN.md', 'log/journal.md'],
                         manifest={'gardener': 'sam' if base else 'pat'})


def judge(g, law=LAW):
    return engine.Judge(law, g).run()


G0 = garden()
found = judge(G0)
n = sum(len(b.statements) for b in G0.beans.values())
check(f"the example garden ({len(G0.beans)} beans, {n} statements) passes", not found, found)
for c in CASES['good']:
    found = judge(garden([bean(c['bean'], c['kind'], c['statements'], c.get('header'))]))
    check(f"passes: {c['name']}", not found, found)
for c in CASES['bad']:
    found = judge(garden([bean(c['bean'], c['kind'], c['statements'], c.get('header'))]))
    hit = next((f"{w}: {m}" for rule, w, m in found if rule == c['rule'] and str(c.get('says', '')) in m), None)
    check(f"rule {c['rule']}: {c['bean']} is refused" + (f" ({c['name']})" if c.get('name') else '') + f" — {hit}",
          hit is not None, found)
tested = {c['rule'] for c in CASES['bad']}
check("every rule but `kept` (the commit's alone: test/core_save.py) and `vacancy` (VOCAB.md's) has a case refused",
      tested == set(LAW.rules) - {'kept', 'vacancy'}, set(LAW.rules) - tested)
unused = Law.load(('VOCAB.md', dict(CASES['vocab'], kinds=CASES['vocab']['kinds'] + [{'kind': 'kiln', 'nature': 'body'}])))
found = judge(G0, unused)
check("rule vacancy: a row a garden adds that nothing uses is refused, and one that says why it is vacant passes",
      [(r, m.split('`')[1]) for r, _w, m in found] == [('vacancy', 'kiln')], found)


# A ROW OF A TABLE SAID VACANT (core 4.29): a reason of the law's own vacancies, and the words beside it
def rows(*table, extra=(), to='jobs'):
    """The law with the rows `table` added to the table `to`, and what the loading and the gate say of a garden of it."""
    law = Law.load(('VOCAB.md', dict(CASES['vocab'], tables={to: list(table)})))
    return law, list(law.found) + judge(garden(extra), law)


WORDS = 'the kiln is not built yet'
STOKER = [bean('stoker', 'host', [{'say': {'by': 'sam', 'at': '2026-10-01 10:00+03:30'}}, {'do': {'by': 'self', 'as': 'stoker'}}])]
for reason in LAW.vacancy_reasons:
    _law, found = rows({'row': 'stoker', 'vacant': reason, 'why': WORDS})
    check(f"rule vacancy: a row of a table said vacant, `{reason}`, with words beside it passes", not found, found)
law, found = rows({'row': 'stoker', 'vacant': 'prediction', 'why': WORDS}, extra=STOKER)
check("...the reasons are the law's own vacancies', the row is one of its table, and it stands when a statement uses it: "
      "a vacancy taken is evidence, never a refusal",
      LAW.vacancy_reasons == ['prediction', 'impossible', 'out-of-context', 'universal'] and not found
      and not law.has('jobs', 'stoker') and bool(LAW.has('jobs', 'stoker')), (LAW.vacancy_reasons, found))
law, found = rows({'row': 'x-net', 'vacant': 'prediction', 'why': WORDS}, to='protocols')
_law, beside = rows('stoker', {'row': 'raker', 'vacant': 'universal', 'why': WORDS})
check("...in a table a standard fills as in a verbs' table; beside a plain name, each answers for itself",
      not found and not law.has('protocols', 'x-net') and [m.split('`')[1] for _r, _w, m in beside] == ['jobs:stoker'],
      (found, beside))
for what, row, rule, says in (
        ("words at `vacant`, as a garden's other rows say it", {'row': 'stoker', 'vacant': WORDS}, 'vacancy',
         'is no reason of a vacancy'),
        ('a reason the law does not give', {'row': 'stoker', 'vacant': 'later', 'why': WORDS}, 'vacancy',
         'prediction, impossible, out-of-context, universal'),
        ('an empty reason', {'row': 'stoker', 'vacant': '', 'why': WORDS}, 'vacancy', 'is no reason of a vacancy'),
        ('a list of reasons', {'row': 'stoker', 'vacant': ['prediction'], 'why': WORDS}, 'vacancy', 'is no reason of a vacancy'),
        ('a reason with no words', {'row': 'stoker', 'vacant': 'prediction'}, 'vacancy', 'no words say why'),
        ('a reason with empty words', {'row': 'stoker', 'vacant': 'prediction', 'why': ' '}, 'vacancy', 'no words say why'),
        ('a reason whose words are no text', {'row': 'stoker', 'vacant': 'prediction', 'why': [WORDS]}, 'vacancy',
         'no words say why'),
        ('a mapping that names no row', {'vacant': 'prediction', 'why': WORDS}, 'law', 'names itself in `row`'),
        ('a mapping with another field', {'row': 'stoker', 'vacant': 'prediction', 'why': WORDS, 'until': 'spring'}, 'law',
         'until: no field')):
    _law, found = rows(row)
    check(f"...{what} is refused, once, by the rule {rule}",
          [r for r, _w, _m in found] == [rule] and says in found[0][2] and found[0][1].startswith('VOCAB.md tables'), found)
_law, found = rows({'row': 'stoker'}, extra=STOKER)
check("...a mapping that says no vacancy is refused: a row with nothing to say is its name alone",
      [(r, 'not said vacant' in m) for r, _w, m in found] == [('law', True)], found)
_law, found = rows('stoker')
check("...and a plain name nothing uses is refused as before, the form to write in the refusal",
      [r for r, _w, _m in found] == ['vacancy'] and '`{ row: stoker, vacant: <reason>, why: "<words>" }`' in found[0][2], found)
found = judge(engine.Garden(dict(G0.beans), ZONE, manifest={'gardener': 'nobody'}))
check("rule form: GARDEN.md names a gardener the garden holds a bean for", any(r == 'form' and w == 'GARDEN.md'
                                                                              for r, w, _m in found), found)
found = judge(garden([bean('z1', 'document', [{'say': {'by': 'sam', 'at': 'now'}}, {'mark': {'by': 'sam', 'at': '2026-10-01'}}])],
                     zone=None))
check("a garden that names no zone leaves a day nowhere, and the day is refused", any(r == 'frame' for r, _w, _m in found), found)
found = judge(garden(zone='Mars/Olympus'))
check("a zone the time zone database does not name is refused", any(w == 'GARDEN.md' for _r, w, _m in found), found)

# ------------------------------------------------------------------------------------------------ every verb's row
# A statement is made from each row by the row alone, so the gate is seen to read what a verb takes from the law. The
# beings are four of known kinds; a role takes the first that fits it, in an order that keeps the rules quiet (`come`
# through hands, `stand` at another being); a statement filler names `s1`, in the same bean.
POOL = {'by': ['box', 'firm', 'pat'], 'of': ['firm', 'box', 'pat'], 'through': ['pat', 'firm', 'box'],
        'to': ['firm', 'pat', 'box'], 'from': ['firm', 'pat', 'box'], 'at': ['firm', 'box', 'pat'], 'as': ['firm']}
STANDARD = {'protocols': 'smb', 'knowledge': 'isco-08:2511', 'properties': 'length', 'units': 'kg'}
OVERRIDE = {('pass', 'from'): 'world', ('pass', 'to'): 'history', ('pass', 'through'): 'capture',
            ('pay', 'charged'): {'count': '1', 'unit': 'XXX'}, ('decline', 'by'): 'firm',
            ('pay', 'settles'): [{'clause': 'firm#c1', 'occurrence': 'box'}], ('grant', 'cover'): {'parts': ['title']},
            ('grant', 'window'): {'of': 'time', 'in': 'iso-week', 'each': 'week', 'at': ['1T08:30', '5T08:30'],
                                  'lasts': {'of': 'time', 'measure': {'count': '10', 'unit': 'h'}}}, ('mark', 'of'): 'ics:Meghalayan',
            ('need', 'interval'): {'of': 'time', 'measure': {'count': '10', 'unit': 'min'}},
            ('possible', 'chance'): {'count': '0.3', 'unit': '1'},
            ('specify', 'of'): 'self', ('specify', 'whole'): 'true', ('specify', 'count'): '1',
            ('refine', 'by'): 'self',                  # the statement's own sayable, so it refines another, never itself
            ('possible', 'within'): {'of': 'time', 'from': '2026-11-01', 'to': '2026-11-30'},
            ('weigh', 'weighing'): {'criteria': [{'name': 'a', 'what': 'x'}, {'name': 'b', 'what': 'y'}],
                                    'pairwise': [{'a': 'a', 'b': 'b', 'judged': '3'}]}}   # forms whole (v1 part 12b)
CONTEXT = [bean('pat', 'person', [{'say': {'by': 'pat', 'at': 'now'}}]),
           bean('firm', 'org', [{'say': {'by': 'pat', 'at': 'now'}}, {'can': {'id': 'c1', 'by': 'firm', 'of': 'words'}}]),
           bean('box', 'host', [{'say': {'by': 'pat', 'at': 'now'}}])]
J = engine.Judge(LAW, garden(CONTEXT, base=False))
T = bean('t', 'document', [])


def filler(verb, role, spec):
    if (verb, role) in OVERRIDE:
        return OVERRIDE[(verb, role)]
    shape = shapes_of(spec)[0]
    if shape == 'being':
        x = next((b for b in POOL.get(role, POOL['by']) if not J.why_not('being', b, spec, T)), None)
    elif shape == 'statement':
        x = 's1'
    elif shape == 'position':
        x = 'now' if verb in LAW.knowing else '2026-10-01'
    elif shape == 'quantity':
        x = {'count': '1', 'unit': 'XTS'}
    elif shape == 'form':
        x = {}
    elif shape == 'row':
        t = spec.get('table')
        x = STANDARD.get(t) or (LAW.table(t) or [None])[0]
    else:
        x = 'words'
    return [x] if spec.get('many') == 'true' else x


def made(verb, roles):
    return [{'say': {'by': 'pat', 'at': 'now'}}, {'do': {'id': 's1', 'by': 'firm', 'as': 'web'}},
            {'respond': {'by': 'pat', 'of': ['s1']}}, {verb: roles}]      # heard: a `rule` of s1 may be given


def verdict(verb, roles):
    kind = 'component' if verb == 'specify' else 'document'     # a body is specified in its own bean (core 4.12)
    return [f for f in judge(garden(CONTEXT + [bean('t', kind, made(verb, roles))], base=False))
            if f[0] not in ('vacancy', 'line', 'profile')]   # a garden's rows are judged in a whole garden, and a line's form in a
    #                                               whole line (a walk, a course: test/core_read.py), not in this fragment


for verb, v in LAW.verbs.items():
    specs = dict(v.get('roles') or {})
    specs.update(v.get('qualifiers') or {})
    req = listed(v.get('required')) + (['as'] if verb == 'declare' else [])     # of a value, the property it is of (4.32)
    left_out = set(listed((v.get('choice') or {}).get('one_of'))[1:])
    minimal = {k: filler(verb, k, specs[k]) for k in req}
    for k in listed((v.get('choice') or {}).get('one_of'))[:1]:
        minimal[k] = filler(verb, k, specs[k])
    full = {k: filler(verb, k, s) for k, s in specs.items() if k not in left_out}
    if verb in ('specify', 'declare'):  # of the body here, or the product: what a feature is (feature, side, profile, count)
        full = {k: x for k, x in full.items() if k not in ('feature', 'side', 'profile', 'count')         # is said of a
                and (verb, k) != ('declare', 'designation')}                                              # position of it
    if verb == 'name':                 # a scope is said where its namespace asks one (core 4.28), and of another being
        full = dict(full, by='label', at='box', **{'as': 'L1'})
    problems = []
    got = verdict(verb, minimal)
    if verb == 'necessary':            # the rule `necessity`: only the crown is necessary by itself
        if [r for r, _w, _m in got] != ['necessity']:
            problems.append(('minimal, refused only by necessity', got))
    elif got:
        problems.append(('minimal', minimal, got))
    got = verdict(verb, full)
    if got:
        problems.append(('full', full, got))
    for k in req + listed((v.get('choice') or {}).get('one_of'))[:1]:
        less = {x: y for x, y in full.items() if x != k}
        if 'valency' not in {r for r, _w, _m in verdict(verb, less)}:
            problems.append(('without', k))
    if 'form' not in {r for r, _w, _m in verdict(verb, dict(full, colour='blue'))}:
        problems.append(('a role it does not take', 'colour'))
    for k in full:
        odd = 'nonsense' if 'form' in shapes_of(specs[k]) else {'nonsense': 'x'}    # a form is a mapping: no text
        rules = {r for r, _w, _m in verdict(verb, dict(full, **{k: odd}))}
        if not rules & {'valency', 'frame'}:
            problems.append(('no shape in', k, rules))
    alone = "refused only by `necessity` with its required role alone" if verb == 'necessary' else \
        f"passes with its required roles only ({', '.join(minimal)})"
    check(f"verb {verb}: its row's statement {alone} and whole ({len(full)} roles); "
          f"each of {len(req)} required roles is required; a role it does not take and a filler of no shape are refused",
          not problems, problems)

# ------------------------------------------------------------------------------------------------ on disk
TMP = tempfile.mkdtemp(prefix='dmcore-')
try:
    os.makedirs(os.path.join(TMP, 'beans'))
    os.makedirs(os.path.join(TMP, 'log'))

    def write(rel, head, body=''):
        with open(os.path.join(TMP, rel), 'w', encoding='utf-8') as fh:
            fh.write('---\n' + yaml.safe_dump(head, allow_unicode=True, sort_keys=False) + '---\n' + body)
    write('GARDEN.md', {'garden': 'core-test', 'extends': 'core@' + LAW.version, 'gardener': 'sam', 'zone': ZONE})
    write('VOCAB.md', CASES['vocab'])
    with open(os.path.join(TMP, 'log', 'journal.md'), 'w', encoding='utf-8') as fh:
        fh.write('# journal\n')
    for bid, b in CASES['garden'].items():
        write(f"beans/{bid}.md", {'bean': bid, 'kind': b['kind'], 'title': bid, 'statements': b['statements']}, '\nWords.\n')
    run = subprocess.run([sys.executable, os.path.join(ROOT, 'core', 'check.py'), TMP], capture_output=True, text=True,
                         encoding='utf-8')
    check("core/check.py judges the garden on disk: 0 errors, exit 0", run.returncode == 0 and '— 0 error(s)' in run.stdout,
          run.stdout + run.stderr)
    write('beans/x13.md', {'bean': 'x13', 'kind': 'document', 'statements': [{'say': {'by': 'sam', 'at': 'now'}},
                                                                             {'mark': {'by': 'sam', 'at': 'next tuesday'}}]})
    with open(os.path.join(TMP, 'beans', 'x16.md'), 'w', encoding='utf-8') as fh:
        fh.write('---\nbean: x16\nkind: document\nkind: host\n---\n')
    run = subprocess.run([sys.executable, os.path.join(ROOT, 'core', 'check.py'), TMP], capture_output=True, text=True,
                         encoding='utf-8')
    check("...and refuses a bad bean, and one with a key written twice, by name, exit 1",
          run.returncode == 1 and 'frame       x13[1] mark' in run.stdout and 'form        x16' in run.stdout, run.stdout)
    run = subprocess.run([sys.executable, os.path.join(ROOT, 'core', 'check.py'), '--law'], capture_output=True, text=True,
                         encoding='utf-8')
    check("core/check.py --law: the law alone, 0 errors", run.returncode == 0, run.stdout + run.stderr)
finally:
    shutil.rmtree(TMP, ignore_errors=True)

print(f"\ncore: {len(FAILS)} failed")
sys.exit(1 if FAILS else 0)
