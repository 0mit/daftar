#!/usr/bin/env python3
"""core_beings — the schemes of known beings on the ladder (core 4.1): a scheme that names the positions it classifies
(`at`), the readers of the open standards of known beings, the codes looked up in their sorted index, and the one
finder.

- the law: the eleven schemes' rows, each `at` the positions the ladder's design gives it (option scheme-at A), Wikidata
  with none; each held as its licence allows; the law's proof reads no problem of them;
- the readers, each on a small file of its format: `obo` (an ontology's own terms, its ranks, synonyms, parts and an
  obsolete term; an imported term left out), `coldp`, `etim-csv` (UTF-16, as ETIM writes it), `etim-features-csv`
  and `etim-values-csv`, `cpv-genericode` and `iucn-get-maps`, and what each refuses;
- the index: a fetched copy keeps its codes sorted, and a code is found there by a binary search, never by its rows;
- the gate: a taxon said of a person (an organism) and an anatomy's code of an organ stand; a taxon of a host, an
  organ's code of a component and ETIM's class of a product (a sayable, which holds no position) are refused by rule
  `bearer`, naming the positions; a code its copy lacks is refused;
- a scheme says what its codes are (core 4.21): a property's or a value's code classes no being (rule `bearer`), a
  value's names no property (`as`); a measure of a property, with a coded result or a quantity, stands; a garden's own
  schemes of properties and values are held to their forms;
- a product and its units (core 4.22): ETIM's class of a product, a sayable its `at` names, stands, and of a document
  is refused; a line classed, a model that refines it and declares a value, a unit that embodies the model stand; a
  unit classed again by the scheme that classes its product's line is refused (rule `bearer`), as are a product that
  refines two, a chain of `refine` that comes back, a value's code declared as a property, a declaration of a body and
  a document that embodies;
- the finder: `propose` reads only the schemes whose `at` names a position the being's kind holds, by a name, a folded
  plural or a synonym; it asks no authority anything, and has no way to; `find` passes the schemes of beings over
  unless one is named.

Run: python3 test/core_beings.py   (0 = green)
"""
import io, os, shutil, subprocess, sys, tempfile, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = tempfile.mkdtemp(prefix='core-beings-')
CACHE = os.path.join(T, 'cache')
os.environ['DAFTAR_STANDARDS_CACHE'] = CACHE
for _p in (ROOT, os.path.join(ROOT, 'bin')):
    sys.path.insert(0, _p)
sys.path.append(os.path.join(ROOT, 'test'))
import grow  # noqa: E402
import fetch as dmfetch  # noqa: E402
import knowledge as dmk  # noqa: E402
from core import read, readers  # noqa: E402
from core.formats import Refused  # noqa: E402
from core.law import Law  # noqa: E402

grow.ENV['DAFTAR_STANDARDS_CACHE'] = CACHE
FAILS = []
PY = sys.executable
LAW = os.path.join(ROOT, 'core', 'law')


def check(name, cond, detail=""):
    print(("PASS  " if cond else "FAIL  ") + name + ("" if cond else "  — " + str(detail)[:1500]))
    if not cond:
        FAILS.append(name)


def refused(f, *a):
    try:
        f(*a)
    except Refused as e:
        return str(e)
    return ''


try:
    # ---- THE LAW
    reg = read.data(os.path.join(LAW, 'registries.yaml'))
    schemes = {r['scheme']: r for r in reg['knowledge_schemes']}
    AT = {'col': ['organism'], 'ncbitaxon': ['organism'], 'uberon': ['organ', 'tissue'], 'cl': ['cell'],
          'hao': ['organ', 'tissue'], 'po': ['organ', 'tissue'], 'chebi': ['molecule', 'material'],
          'iucn-get': ['ecosystem'], 'etim': ['product', 'device', 'component'],
          'cpv': ['product', 'service', 'device', 'component']}
    check("schemes: each scheme of beings names the positions it classifies, as the ladder's option scheme-at A gives "
          "them, the made things' schemes the products and services they class as sold (4.22), and Wikidata none",
          all(schemes[s].get('at') == a for s, a in AT.items()) and 'at' not in schemes['wikidata'],
          {s: schemes.get(s, {}).get('at') for s in AT})
    check("schemes: held as each licence allows — each fetched by every machine, never shipped; Wikidata at its "
          "authority, checked by its form",
          all(schemes[s]['holding'] == 'fetched' and schemes[s]['fetch'].get('reader') for s in AT)
          and schemes['etim']['licence'] == 'ODC-By-1.0' and schemes['wikidata']['holding'] == 'at-authority'
          and schemes['wikidata'].get('code_pattern')
          and not {'named_in', 'lookup', 'classes'} & {k for r in schemes.values() for k in r})
    L = Law.load()
    check("the law's own proof reads no problem of a scheme's positions", not L.scheme_at_problems(),
          L.scheme_at_problems())

    # ---- THE READERS
    OBO = b"""format-version: 1.2
data-version: tiny/releases/2026-01-01
ontology: tiny

[Term]
id: TINY:0000001
name: heart
synonym: "cardium" RELATED []
synonym: "cor" EXACT []
is_a: TINY:0000002 ! organ
relationship: part_of TINY:0000003 ! body

[Term]
id: TINY:0000002
name: organ

[Term]
id: TINY:0000003
name: body
is_a: OTHER:0000009 ! a parent imported

[Term]
id: OTHER:0000009
name: a term imported

[Term]
id: TINY:0000004
name: obsolete thing
is_obsolete: true

[Typedef]
id: part_of
name: part of
"""
    got = readers.obo(OBO)
    rows = {r['code']: r for r in got['rows']}
    check("obo: the ontology's own terms alone, by their local codes, the release its data-version",
          sorted(rows) == ['0000001', '0000002', '0000003', '0000004'] and got['release'] == 'tiny/releases/2026-01-01',
          (sorted(rows), got['release']))
    h = rows['0000001']
    check("obo: a term's parent, what it is part of, its exact and its other synonyms; an imported parent left out; an "
          "obsolete term marked",
          h['parent'] == '0000002' and h['part_of'] == '0000003' and h['synonyms'] == 'cor' and h['related'] == 'cardium'
          and h['level'] == 'term' and rows['0000003']['parent'] == '' and rows['0000004']['status'] == 'obsolete', rows)
    tax = readers.obo(b"format-version: 1.2\nontology: ncbitaxon\n\n[Term]\nid: NCBITaxon:7460\nname: Apis mellifera\n"
                      b"synonym: \"honey bee\" EXACT genbank_common_name []\nis_a: NCBITaxon:7459 ! Apis\n"
                      b"property_value: has_rank NCBITaxon:species\n")
    check("obo: a taxon's rank is its level, its common name a synonym",
          tax['rows'][0]['level'] == 'species' and tax['rows'][0]['synonyms'] == 'honey bee'
          and tax['rows'][0]['code'] == '7460', tax)
    check("obo: a file with no header, and a term twice, refused",
          'no OBO ontology' in refused(readers.obo, b"[Term]\nid: X:1\n")
          and 'twice' in refused(readers.obo, OBO.replace(b'id: TINY:0000004', b'id: TINY:0000002')))

    def zipped(files):
        b = io.BytesIO()
        with zipfile.ZipFile(b, 'w') as z:
            for n, data in files.items():
                z.writestr(n, data)
        return b.getvalue()

    USAGE = ('col:ID\tcol:parentID\tcol:status\tcol:rank\tcol:scientificName\tcol:authorship\tcol:extinct\n'
             'A1\t\taccepted\tkingdom\tAnimalia\t\t\nB2\tA1\taccepted\tgenus\tApis\tLinnaeus, 1758\t\n'
             'FN46\tB2\taccepted\tspecies\tApis mellifera\tLinnaeus, 1758\t\n'
             'SYN1\tFN46\tsynonym\tspecies\tApis mellifica\tLinnaeus, 1761\t\n')
    COL = zipped({'metadata.yaml': 'alias: COL99.1 XR\nissued: 2099-01-01\n', 'NameUsage.tsv': USAGE})
    got = readers.coldp(COL)
    rows = {r['code']: r for r in got['rows']}
    check("coldp: each name usage — rank, parent, authorship, status, a synonym's parent the taxon it names; the release "
          "its alias and day",
          len(rows) == 4 and rows['FN46'] == {'code': 'FN46', 'level': 'species', 'parent': 'B2', 'name': 'Apis mellifera',
                                              'authorship': 'Linnaeus, 1758', 'status': 'accepted'}
          and rows['SYN1']['parent'] == 'FN46' and rows['SYN1']['status'] == 'synonym' and got['release'] == 'COL99.1 XR 2099-01-01',
          (rows, got['release']))
    check("coldp: a package with no NameUsage.tsv, and an id twice, refused",
          'no NameUsage.tsv' in refused(readers.coldp, zipped({'Name.tsv': 'x'}))
          and 'second row' in refused(readers.coldp, zipped({'NameUsage.tsv': USAGE + 'FN46\tB2\taccepted\tspecies\tX y\t\t\n'})))

    def utf16(text):
        return text.encode('utf-16-le')

    ETIM = zipped({'ETIMARTGROUP.csv': utf16('ARTGROUPID;GROUPDESC\r\nEG020017;Machine element\r\n'),
                   'ETIMARTCLASS.csv': utf16('ARTCLASSID;ARTGROUPID;ARTCLASSDESC;ARTCLASSVERSION;ARTCLASSVERSIONDATE\r\n'
                                             'EC003882;EG020017;V belt pulley;3;\r\n'),
                   'ETIMARTCLASSSYNONYMMAP.csv': utf16('ARTCLASSID;CLASSSYNONYM\r\nEC003882;Belt pulley\r\n'
                                                       'EC003882;V belt pulley\r\n')})
    got = readers.etim_csv(ETIM)
    check("etim-csv: its UTF-16 tables, each group and each class in its group, a class's synonyms but its own name",
          got == [{'code': 'EG020017', 'level': 'group', 'parent': '', 'name': 'Machine element', 'synonyms': '', 'version': ''},
                  {'code': 'EC003882', 'level': 'class', 'parent': 'EG020017', 'name': 'V belt pulley',
                   'synonyms': 'Belt pulley', 'version': '3'}], got)
    FEAT = zipped({'ETIMFEATURE.csv': utf16('FEATUREID;FEATUREGROUPID;FEATUREDESC\r\nEF012227;EFG00004;Horizontal field of view\r\n'
                                            'EFAT0001;EFG00007;Rated current of overload protection device\r\n'),
                   'ETIMVALUE.csv': utf16('VALUEID;VALUEDESC\r\nEV023981;Bullet shape\r\n')})
    check("etim-features-csv and etim-values-csv: each feature (ETIM's own and a country's) and each value of the same export",
          readers.etim_features_csv(FEAT) == [{'code': 'EF012227', 'level': 'property', 'parent': '',
                                                'name': 'Horizontal field of view', 'synonyms': '', 'version': ''},
                                               {'code': 'EFAT0001', 'level': 'property', 'parent': '',
                                                'name': 'Rated current of overload protection device', 'synonyms': '',
                                                'version': ''}]
          and readers.etim_values_csv(FEAT) == [{'code': 'EV023981', 'level': 'value', 'parent': '',
                                                  'name': 'Bullet shape', 'synonyms': '', 'version': ''}],
          (readers.etim_features_csv(FEAT), readers.etim_values_csv(FEAT)))
    check("etim-features-csv: a code not a feature's, refused; an export with no feature table, refused",
          'no feature read here' in refused(readers.etim_features_csv, zipped({
              'ETIMFEATURE.csv': utf16('FEATUREID;FEATUREGROUPID;FEATUREDESC\r\nEC001511;EFG00004;x\r\n')}))
          and 'holds no ETIMFEATURE.csv' in refused(readers.etim_features_csv, zipped({'ETIMVALUE.csv': utf16('VALUEID;VALUEDESC\r\n')})))
    check("etim-csv: a class in a group the export has not, refused",
          'no class read here' in refused(readers.etim_csv, zipped({
              'ETIMARTGROUP.csv': utf16('ARTGROUPID;GROUPDESC\r\n'),
              'ETIMARTCLASS.csv': utf16('ARTCLASSID;ARTGROUPID;ARTCLASSDESC;ARTCLASSVERSION;ARTCLASSVERSIONDATE\r\n'
                                        'EC003882;EG999999;x;1;\r\n'),
              'ETIMARTCLASSSYNONYMMAP.csv': utf16('ARTCLASSID;CLASSSYNONYM\r\n')})))

    def gc(codes):
        rows = ''.join(f'<Row><Value ColumnRef="Code"><SimpleValue>{c}</SimpleValue></Value><Value ColumnRef="Name">'
                       f'<SimpleValue>{n}</SimpleValue></Value><Value ColumnRef="de_label"><SimpleValue>x</SimpleValue>'
                       f'</Value></Row>' for c, n in codes)
        return ('<?xml version="1.0" encoding="UTF-8"?><gc:CodeList xmlns:gc="http://docs.oasis-open.org/codelist/ns/'
                'genericode/1.0/"><Identification><CanonicalVersionUri>http://publications.europa.eu/resource/dataset/cpv/'
                f'20990101-0</CanonicalVersionUri></Identification><SimpleCodeList>{rows}</SimpleCodeList></gc:CodeList>'
                ).encode()
    got = readers.cpv_genericode(gc([('42000000', 'Industrial machinery'), ('42100000', 'Machinery for mechanical power'),
                                     ('42140000', 'Gears and driving elements'), ('42141000', 'Plain gears'),
                                     ('42141400', 'Flywheels and pulleys')]))
    rows = {r['code']: r for r in got['rows']}
    check("cpv-genericode: each code's level by its digits not zero, its parent the nearest code above it, its English "
          "name; the release the list's version",
          [(rows[c]['level'], rows[c]['parent']) for c in sorted(rows)] == [
              ('division', ''), ('group', '42000000'), ('class', '42100000'), ('category', '42140000'),
              ('category', '42141000')] and rows['42141400']['name'] == 'Flywheels and pulleys'
          and got['release'].endswith('20990101-0'), (rows, got['release']))
    check("cpv-genericode: a code of seven digits, and a document type, refused",
          'no code of the CPV' in refused(readers.cpv_genericode, gc([('4200000', 'x')]))
          and 'document type' in refused(readers.cpv_genericode, b'<!DOCTYPE x [<!ENTITY a "b">]><x/>'))
    GET = (b'<?xml version="1.0" ?><root><Maps><Map efg_code="T2.2" update="2020-11-08"><Functional_group>T2.2 Deciduous '
           b'temperate forests</Functional_group></Map><Map efg_code="F1.1" update="2021-12-20"><Functional_group>F1.1 '
           b'Permanent upland streams</Functional_group></Map></Maps></root>')
    got = readers.iucn_get_maps(GET)
    check("iucn-get-maps: each functional group with its name, its biome and realm by their codes alone; the release the "
          "latest update",
          [(r['code'], r['level'], r['parent'], r['name']) for r in got['rows']] == [
              ('F', 'realm', '', ''), ('T', 'realm', '', ''), ('F1', 'biome', 'F', ''), ('T2', 'biome', 'T', ''),
              ('F1.1', 'group', 'F1', 'Permanent upland streams'), ('T2.2', 'group', 'T2', 'Deciduous temperate forests')]
          and got['release'] == 'the maps updated to 2021-12-20', got)
    check("iucn-get-maps: a map whose name is not its code's refused",
          'no functional group' in refused(readers.iucn_get_maps, GET.replace(b'>T2.2 Deciduous', b'>Deciduous')))

    # ---- THE INDEX: a code of a fetched copy found by a binary search
    sha, rows, d = dmfetch.keep('col', COL, 'test')
    with open(os.path.join(d, 'codes.txt'), encoding='utf-8') as fh:
        codes = fh.read().split('\n')
    check("fetch: the copy keeps its codes sorted, one a line", codes == ['A1', 'B2', 'FN46', 'SYN1', ''], codes)
    K = dmk.Knowledge(ROOT)
    check("knowledge: a code is found in the sorted codes, and one the copy lacks is not — its rows never read",
          K.has('col', 'FN46') and K.has('col', 'A1') and K.has('col', 'SYN1') and not K.has('col', 'FN47')
          and not K.has('col', 'B') and 'col' not in K._rows)
    big = os.path.join(T, 'codes.txt')
    with open(big, 'w', encoding='utf-8') as fh:
        fh.writelines('%07d\n' % i for i in range(0, 400000, 3))
    check("knowledge: the binary search over a long index finds each code it holds and none it does not",
          all(dmk._sorted_has(big, '%07d' % i) == (i % 3 == 0 and i < 400000)
              for i in (0, 1, 3, 299997, 299998, 399999, 400002)))

    # ---- THE GATE: rule bearer and a scheme's positions
    dmfetch.keep('etim', ETIM, 'test')
    REL = grow.release(os.path.join(T, 'release'))
    G = os.path.join(T, 'garden')
    r = grow.garden(REL, G, 'sam', '--profile', 'knowledge')
    check("a garden grows with the knowledge profile", r.returncode == 0, r.out[-600:])

    def bean(bid, kind, title, *statements):
        with open(os.path.join(G, 'beans', bid + '.md'), 'w', encoding='utf-8') as fh:
            fh.write(f"---\nbean: {bid}\nkind: {kind}\ntitle: \"{title}\"\nstatements:\n"
                     + ''.join(f"  - {s}\n" for s in statements) + f"---\n{title}.\n")

    def gate():
        p = grow.run(PY, 'core/check.py', '.', cwd=G)
        return [ln for ln in p.out.splitlines() if ln and not ln.startswith('core check')]

    bean('a-heart', 'organ', 'a heart', 'read: { by: sam, at: now }', 'classify: { of: self, as: "uberon:0000948" }')
    bean('a-pulley', 'component', 'a V belt pulley', 'read: { by: sam, at: now }',
         'classify: { of: self, as: "etim:EC003882" }')
    with open(os.path.join(G, 'beans', 'sam.md'), encoding='utf-8') as fh:
        text = fh.read()
    with open(os.path.join(G, 'beans', 'sam.md'), 'w', encoding='utf-8') as fh:
        fh.write(text.replace('statements:\n', 'statements:\n  - classify: { of: self, as: "col:FN46" }\n', 1))
    found = gate()
    check("gate: a taxon of a person (an organism), an anatomy's code of an organ and ETIM's class of a component stand",
          not found, found[:6])
    bean('edge-router', 'host', 'the edge router', 'read: { by: sam, at: now }', 'classify: { of: self, as: "col:FN46" }')
    bean('a-ring', 'component', 'a ring', 'read: { by: sam, at: now }', 'classify: { of: self, as: "uberon:0000948" }')
    bean('motor-offer', 'product', 'an electric motor, as sold', 'read: { by: sam, at: now }',
         'classify: { of: self, as: "etim:EC003882" }')
    bean('motor-sheet', 'document', "a motor's datasheet", 'read: { by: sam, at: now }',
         'classify: { of: self, as: "etim:EC003882" }')
    found = gate()
    check("gate: a taxon of a host is refused by rule bearer, naming the positions the scheme classifies and the host's",
          any('bearer' in f and 'edge-router' in f and "col's codes classify beings at organism, and a host holds "
              "organisation device" in f for f in found), found)
    check("gate: an organ's code of a component is refused alike",
          any('bearer' in f and 'a-ring' in f and "uberon's codes classify beings at organ, tissue" in f for f in found),
          found)
    check("gate: ETIM's class of a product, a sayable its `at` names, stands (4.22): a product as it is sold",
          not any('motor-offer' in f for f in found), found)
    check("gate: ETIM's class of a document, a sayable its `at` does not name, is refused, naming the positions and the "
          "kinds the scheme classes",
          any('bearer' in f and 'motor-sheet' in f and 'at device, component and beings of the kind product' in f
              and 'no position on the ladder' in f for f in found), found)
    for b in ('edge-router', 'a-ring', 'motor-offer', 'motor-sheet'):
        os.remove(os.path.join(G, 'beans', b + '.md'))
    bean('bee-three', 'component', 'a part', 'read: { by: sam, at: now }', 'classify: { of: self, as: "etim:EC999999" }')
    found = gate()
    check("gate: a code the fetched copy does not hold is refused, looked up in its index",
          any('bee-three' in f and 'EC999999' in f and 'no code of etim' in f for f in found), found)
    os.remove(os.path.join(G, 'beans', 'bee-three.md'))

    # ---- A SCHEME SAYS WHAT ITS CODES ARE (4.21): a property's and a value's code class no being
    bean('a-housing', 'component', 'a housing', 'read: { by: sam, at: now }',
         'classify: { of: self, as: "etim-feature:EF000767" }')
    bean('a-shape', 'component', 'a shape', 'read: { by: sam, at: now }',
         'classify: { of: self, as: "etim-value:EV023981" }')
    bean('a-reading', 'component', 'a reading', 'read: { by: sam, at: now }',
         'measure: { of: self, as: "etim-value:EV023981" }')
    found = gate()
    check("gate: a property's code (its scheme's form `property`) is refused where a being is classed, by rule bearer, "
          "naming what gives a property a value",
          any('bearer' in f and 'a-housing' in f and 'is a property' in f and '`measure`' in f for f in found), found)
    check("gate: a value's code (form `value`) is refused where a being is classed, naming the role it belongs in",
          any('bearer' in f and 'a-shape' in f and 'is a value' in f and '`result`' in f for f in found), found)
    check("gate: a value's code is refused where a property is named (`as`), naming the role it belongs in",
          any('a-reading' in f and 'is a value' in f and '`result`' in f for f in found), found)
    for b in ('a-housing', 'a-shape', 'a-reading'):
        os.remove(os.path.join(G, 'beans', b + '.md'))
    bean('a-dome', 'component', 'a dome camera', 'read: { by: sam, at: now }',
         'measure: { of: self, as: "etim-feature:EF000767", result: "etim-value:EV023981" }',
         'measure: { of: self, as: "etim-feature:EF004569", value: { count: "2.8", unit: mm } }')
    found = gate()
    check("gate: a property's code names what a measure gives a value of — a coded value its result, or a quantity — "
          "and the scheme, held at its publisher and not fetched here, is not read for its rows",
          not found, found[:6])
    os.remove(os.path.join(G, 'beans', 'a-dome.md'))
    with open(os.path.join(G, 'VOCAB.md'), encoding='utf-8') as fh:
        vocab = fh.read()
    with open(os.path.join(G, 'VOCAB.md'), 'w', encoding='utf-8') as fh:
        fh.write("---\nprofiles: [knowledge]\nschemes:\n"
                 "  - { scheme: lens, classifies: \"what this garden's lenses are declared by\", holding: extract, "
                 "licence: CC0-1.0, publisher: the gardener, url: \"https://example.org/lens\", levels: [ { level: "
                 "property } ], neighbours: none, sources: extracts/lens.tsv, form: property }\n"
                 "  - { scheme: lens-value, classifies: \"the coded values of its lenses' properties\", holding: "
                 "extract, licence: CC0-1.0, publisher: the gardener, url: \"https://example.org/lens\", levels: [ { "
                 "level: value } ], neighbours: none, sources: extracts/lens-value.tsv, form: value }\n"
                 "files:\n  - { registry: lens, file: extracts/lens.tsv, key: code }\n"
                 "  - { registry: lens-value, file: extracts/lens-value.tsv, key: code }\n---\n# the garden's own rows\n")
    os.makedirs(os.path.join(G, 'extracts'), exist_ok=True)
    with open(os.path.join(G, 'extracts', 'lens.tsv'), 'w', encoding='utf-8') as fh:
        fh.write("code\tlevel\tname\tunit\tmeaning\naperture\tproperty\tmaximum aperture\t1\ta lens's f-number\n"
                 "format\tproperty\tsensor format\t[in_i]\t\nreach\tproperty\ta reach\tfurlongs\t\n")
    with open(os.path.join(G, 'extracts', 'lens-value.tsv'), 'w', encoding='utf-8') as fh:
        fh.write("code\tlevel\tname\tproperty\nfixed\tvalue\ta fixed lens\tlens:aperture\n"
                 "odd\tvalue\tan odd value\tlens-value:fixed\n")
    found = gate()
    check("a garden's own scheme of properties: a unit of the law stands, and a unit the law has not is refused by its row",
          any('lens reach' in f and 'unit' in f and 'furlongs' in f for f in found)
          and not any('lens aperture' in f or 'lens format' in f for f in found), found)
    check("a garden's own scheme of values: a row's property a code of a scheme of properties, or refused",
          any('lens-value odd' in f and 'no code of a scheme of properties' in f for f in found)
          and not any('lens-value fixed' in f for f in found), found)
    with open(os.path.join(G, 'VOCAB.md'), 'w', encoding='utf-8') as fh:
        fh.write(vocab)

    # ---- A PRODUCT AND ITS UNITS (4.22): a type tree by `refine`, a unit by `embody`, values by `declare`
    bean('pulley-line', 'product', "a maker's line of V belt pulleys", 'read: { by: sam, at: now }',
         'classify: { of: self, as: "etim:EC003882" }')
    bean('pulley-model', 'product', 'a pulley model of the line', 'read: { by: sam, at: now }',
         'refine: { by: self, of: pulley-line }',
         'declare: { by: sam, of: self, as: length, value: { count: "120", unit: mm } }')
    bean('pulley-unit', 'component', 'a pulley on the shelf', 'read: { by: sam, at: now }',
         'embody: { by: self, of: pulley-model }', 'classify: { of: self, as: "cpv:42141400" }')
    found = gate()
    check("gate: a line classed by ETIM, a model that refines it and declares a value, and a unit that embodies the "
          "model and is classed by another scheme stand", not found, found[:6])
    bean('pulley-unit', 'component', 'a pulley on the shelf', 'read: { by: sam, at: now }',
         'embody: { by: self, of: pulley-model }', 'classify: { of: self, as: "etim:EC003882" }')
    found = gate()
    check("gate: a unit classed again by the scheme that classes a broader product of the one it embodies is refused "
          "by rule bearer: its class is read through the product",
          any('bearer' in f and 'pulley-unit' in f and 'which refines pulley-line' in f and 'never said of it again' in f
              for f in found), found)
    bean('pulley-unit', 'component', 'a pulley on the shelf', 'read: { by: sam, at: now }',
         'embody: { by: self, of: pulley-model }')
    bean('pulley-model', 'product', 'a pulley model of the line', 'read: { by: sam, at: now }',
         'refine: { by: self, of: pulley-line }', 'refine: { by: self, of: pulley-other }',
         'declare: { by: sam, of: self, as: "etim-value:EV023981", result: "etim-value:EV023981" }',
         'declare: { by: sam, of: pulley-unit, as: length, value: { count: "120", unit: mm } }')
    bean('pulley-other', 'product', 'another line', 'read: { by: sam, at: now }')
    bean('a-type', 'product', 'a type', 'read: { by: sam, at: now }', 'refine: { by: self, of: b-type }')
    bean('b-type', 'product', 'b type', 'read: { by: sam, at: now }', 'refine: { by: self, of: a-type }')
    bean('a-sheet', 'document', 'a sheet', 'read: { by: sam, at: now }', 'embody: { by: self, of: pulley-model }')
    found = gate()
    check("gate: a product that refines a second is refused by rule valency: it refines one other at most",
          any('valency' in f and 'pulley-model[2] refine' in f and 'refines pulley-line already' in f for f in found),
          found)
    check("gate: a chain of `refine` that comes back to where it began is refused by rule valency",
          any('valency' in f and 'comes back to' in f and 'a-type' in f and 'b-type' in f for f in found), found)
    check("gate: a value's code declared as a property is refused, as `measure`'s is",
          any('pulley-model[3]' in f and 'is a value' in f for f in found), found)
    check("gate: a declaration of a body (a unit) is refused: what a product is said to be is declared of the product",
          any('valency' in f and 'pulley-model[4]' in f for f in found), found)
    check("gate: a document embodies nothing: `embody` takes a body as its unit",
          any('valency' in f and 'a-sheet[1]' in f for f in found), found)
    for b in ('pulley-line', 'pulley-model', 'pulley-unit', 'pulley-other', 'a-type', 'b-type', 'a-sheet'):
        os.remove(os.path.join(G, 'beans', b + '.md'))

    # ---- THE FINDER
    K = dmk.Knowledge(G)
    check("propose: the schemes asked for a position are those whose `at` names it",
          K.at_positions(['organism']) == ['col', 'ncbitaxon'] and K.at_positions(['component']) == ['cpv', 'etim', 'made']
          and K.at_positions(['organism', 'living', 'reason']) == ['col', 'ncbitaxon']
          and K.at_positions(['device']) == ['cpv', 'etim', 'made'],
          (K.at_positions(['organism']), K.at_positions(['component'])))
    got = [p['coding'] for p in K.propose('Apis mellifera', ['organism'])]
    check("propose: a taxon by its name, from the copy fetched here, and nothing of a scheme of made things",
          got == ['col:FN46'], got)
    got = [p['coding'] for p in K.propose('V belt pulleys', ['component'])]
    check("propose: a made class by its name, its plural folded", got == ['etim:EC003882'], got)
    check("propose: a product, a sayable, is offered the schemes whose `at` names its kind (4.22), and no scheme of "
          "made things' forms", K.at_positions(['product']) == ['cpv', 'etim']
          and [p['coding'] for p in K.propose('V belt pulleys', ['product'])] == ['etim:EC003882'],
          (K.at_positions(['product']), K.propose('V belt pulleys', ['product'])))
    check("propose: nothing for the same words at a position its schemes do not classify",
          not K.propose('V belt pulley', ['organism']))
    got = [(p['coding'], p['how']) for p in K.propose('belt pulley', ['component'])]
    check("propose: a class by its synonym, and the made scheme's concept of it (core 4.2)",
          got == [('etim:EC003882', 'synonym'), ('made:pulley', 'synonym')], got)
    check("find: the schemes of beings are passed over unless one is named",
          not [x for x in K.find('pulley') if x[1] == 'etim'] and [x for x in K.find('pulley', scheme='etim')])
    check("propose: it holds no way to ask an authority — no reader of an API, no `--wikidata`",
          not any(hasattr(dmk, n) for n in ('web_get', 'items_at', 'UA'))
          and '--wikidata' not in (dmk.__doc__ or ''))
    p = grow.run(PY, 'bin/knowledge.py', 'propose', 'sam', cwd=G)
    check("propose a bean: the positions read from its kind, its words from its title",
          p.returncode == 0 and 'at organism, living, reason' in p.out, p.out[-600:])
    p = grow.run(PY, 'bin/knowledge.py', 'propose', 'motor-offer', cwd=G)
    check("propose a bean that is no bean here: refused", p.returncode == 1 and 'no bean' in p.out, p.out[-400:])
    bean('motor-offer', 'product', 'an electric motor, as sold', 'read: { by: sam, at: now }')
    p = grow.run(PY, 'bin/knowledge.py', 'propose', 'motor-offer', cwd=G)
    check("propose a product: its kind is what the schemes are read for, a sayable no position holds (4.22)",
          p.returncode == 0 and 'at product' in p.out, p.out[-400:])
    bean('motor-sheet', 'document', "a motor's datasheet", 'read: { by: sam, at: now }')
    p = grow.run(PY, 'bin/knowledge.py', 'propose', 'motor-sheet', cwd=G)
    check("propose a bean of a sayable kind no scheme's `at` names: refused, it holds no position", p.returncode == 1
          and 'at no position of the ladder' in p.out and "no scheme's `at` names its kind" in p.out, p.out[-400:])
    os.remove(os.path.join(G, 'beans', 'motor-sheet.md'))
    p = grow.run(PY, 'bin/knowledge.py', 'propose', '--at', 'component', 'V', 'belt', 'pulley', cwd=G)
    check("propose at the command line, at a position", p.returncode == 0 and 'etim:EC003882' in p.out, p.out[-400:])
finally:
    shutil.rmtree(T, ignore_errors=True)

print(f"\n{len(FAILS)} failed" if FAILS else "\n0 failed")
sys.exit(1 if FAILS else 0)
