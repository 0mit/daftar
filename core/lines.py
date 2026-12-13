"""lines — the forms of a line, read from a bean's statements and judged by rule `line` (v1 part 6).

Time is a line, and so is a walk (spec §5). What holds a line holds it in statements of five verbs, each line's own
structure in one qualifier of the shape `form`, whose attributes core/law/lines.yaml `forms` gives:

  series    `record: { id, of, by?, through?, series: <form series> }` — its positions by rule (`grid`) or listed
            (`span`), what each position holds (`holds`, one channel each), its rows, inline or in the parts
            `series/<bean>/<id>/<part>.tsv`, and the cells a judge set aside (`excluded`)
  walk      the `step` statements of a bean: `step: { id, as: <what is done>, by?: <who acts>, to?: [<steps it leads
            on to>], walk?: <form step> }` — how long it usually takes, whether it is a way out, a pause or an end, the
            reasons a move into it may cite, and the words of a way on (`ways`)
  course    a being placed on a walk: `be: { id, by: self, at: <walk>, as: order }`
  move      `move: { through: <course>, at: [<moment>, <walk>#<step>], by?, as?: <a reason the step lists>, why? }`
  reading   `reckon: { id, reading: <form reading> }` — its steps, each one operation of the closed list, its paths read
            over statements: `kind`, `bean`, `title`, `summary`, `tags`, `details.…`, or `<verb>.<role>…`, a verb's
            statements and a role of each; a condition names its comparator by the core's sign where it has one
  pin       `pin: { of: [<what rests on a reading>], from?: [<bean>#<reading>], at: [<moment>, <repo>@<commit>] }` —
            the moment and the commit of the garden's object graph a reading was read at

THE ONE VIEW. The tools that read a line — bin/seq.py, bin/reckon.py — read an entry in the shape today's term held
it, so this module gives each line as that entry (`series_of`, `steps_of`, `courses_of`, `moves_of`, `readings_of`),
and `view` gives a whole bean so: its header, its statements by verb, and its lines. One code reads both laws' lines,
and this is the only place the view is built. `law_view` is the law a line is read by — the reading's grammar from
lines.yaml, the units by their UCUM codes with their factors (core/law/units.yaml, part 7), compatibility and the forms of
a mechanism and a coefficient (measures.yaml); until part 13 the other tables are today's, read through the gate's
registry (the bridge)."""
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, 'bin'))
import parse as dmparse  # noqa: E402 — the one reader of a coding

KEBAB = re.compile(r'^[a-z0-9]+(-[a-z0-9]+)*$')
FLAGS = ('exit', 'resumes', 'final', 'machine', 'digits', 'back', 'convention', 'last', 'first')   # what a form writes
#                                                                                      `true`, a tool reads True
HEADER_PATHS = ('kind', 'bean', 'title', 'summary', 'tags', 'details')   # a reading's path starts here, or at a verb
DERIVED_KEYS = ('book',)          # what the view reads beside a statement, never written: a payment's bookings (part 12b)
SIGNS = {'=': 'is', '∈': 'in', '≥': 'at_least', '≤': 'at_most', '∃': 'exists', '∄': 'absent'}    # the core's sign
NEW_SIGNS = ('≠', '<', '>')                                            # signs the core reads that today's words lack
GRAPH = re.compile(r'^([a-z0-9][a-z0-9._-]*)@([0-9a-f]{7,40})$')     # a position of git-object-graph: <repo>@<commit>


def _listed(x):
    return x if isinstance(x, list) else ([] if x is None else [x])


def _live(b, verb):
    """(index, roles) of each statement of `verb` in bean `b` that is not sealed, the ended among them: what a line holds —
    a series, a step, a move, a reading — is found by its id or its course, and is read as it was held (core 4.30)."""
    return [(i, r) for i, v, r in b.items if v == verb and 'held' not in r]


def _holding(b, verb):
    """`_live`, less the ended: the statements of `verb` that hold now."""
    return [(i, r) for i, v, r in b.current if v == verb and 'held' not in r]


# ------------------------------------------------------------------------------------------------ the lines, as entries
def series_of(b):
    """{id: series entry} of a bean: each `record`'s form, its `note` beside it."""
    out = {}
    for _i, r in _live(b, 'record'):
        if isinstance(r.get('id'), str) and isinstance(r.get('series'), dict):
            out[r['id']] = dict(typed(r['series']), **({'note': r['note']} if 'note' in r else {}))
    return out


def steps_of(b):
    """[step entry] of a bean that holds a walk, in the order written: the step's id, `do` (its `as`), `by`, `next` (its
    `to`, each with the words its `ways` gives), and its form."""
    out = []
    for _i, r in _live(b, 'step'):
        st = {k: v for k, v in typed(r.get('walk') or {}).items() if k != 'ways'} if isinstance(r.get('walk'), dict) else {}
        words = {w.get('to'): w for w in (r.get('walk') or {}).get('ways') or []
                 if isinstance(w, dict) and isinstance(w.get('to'), str)} \
            if isinstance(r.get('walk'), dict) else {}
        st = dict({'id': r.get('id'), 'do': r.get('as')}, **({'by': r['by']} if 'by' in r else {}), **st)
        if 'to' in r:
            st['next'] = [dict({'to': t}, **{k: v for k, v in (words.get(t) or {}).items() if k != 'to'})
                          for t in _listed(r['to']) if isinstance(t, str)]
        if 'note' in r:
            st['note'] = r['note']
        out.append(st)
    return out


def is_walk(G, bid):
    b = G.beans.get(bid) if isinstance(bid, str) else None
    return bool(b and not b.unread and _live(b, 'step'))


def courses_of(b, G):
    """{course id: {'walk', 'note'?, 'during'?}}: each `be` of the bean, as order, at a bean that holds a walk — with its
    window where it says one: a course ended is found by its id, and a reader of what is under way leaves it out."""
    out = {}
    for _i, r in _live(b, 'be'):
        if r.get('as') != 'order' or not isinstance(r.get('id'), str):
            continue
        walks = [a for a in _listed(r.get('at')) if is_walk(G, a)]
        if walks:
            out[r['id']] = dict({'walk': walks[0]}, **{k: r[k] for k in ('note', 'during') if k in r})
    return out


def split_at(at):
    """(moment, step ref) of a move's `at`: the one position, and the one `<walk>#<step>`."""
    moments = [a for a in _listed(at) if isinstance(a, str) and '#' not in a]
    steps = [a for a in _listed(at) if isinstance(a, str) and '#' in a]
    return (moments[0] if len(moments) == 1 else None), (steps[0] if len(steps) == 1 else None)


def moves_of(b):
    """[(index, move entry)] of a bean, in the order written: its course, moment, step, who moved it, its reason and why."""
    out = []
    for i, r in _live(b, 'move'):
        moment, step = split_at(r.get('at'))
        mv = {'course': r.get('through'), 'at': moment, 'step': step.split('#', 1)[1] if step else None}
        for k, o in (('by', 'by'), ('as', 'reason'), ('why', 'why'), ('note', 'note')):
            if k in r:
                mv[o] = r[k]
        out.append((i, mv))
    return out


def readings_of(b):
    """{id: reading entry} of a bean: each `reckon`'s form, its comparators in today's words for the reader."""
    out = {}
    for _i, r in _live(b, 'reckon'):
        if isinstance(r.get('id'), str) and isinstance(r.get('reading'), dict):
            out[r['id']] = dict(as_read(r['reading']), **({'note': r['note']} if 'note' in r else {}))
    return out


def as_read(reading):
    """A reading as the reckoner takes it, whoever wrote it — a bean's `reckon`, a rule or an expectation, the law's or a
    garden's: its counts numbers and its flags truths, its conditions in the reader's words. One form, so one reading
    answers one way wherever it is read (core 4.31)."""
    return worded(typed(reading))


def worded(entry):
    """A reading whose conditions name the core's signs, with each sign in the word the reader applies, and a series
    named as a statement (`<bean>#<id>`) by the path the reader follows to it (`<bean>:series.<id>`, the view's)."""
    out = dict(entry)
    steps = []
    for s in entry.get('steps') or []:
        if isinstance(s, dict) and isinstance(s.get('where'), list):
            s = dict(s, where=[{SIGNS.get(k, k): v for k, v in c.items()} if isinstance(c, dict) else c
                               for c in s['where']])
        if isinstance(s, dict):
            for k in ('series',) + (('with',) if s.get('op') == 'join' else ()):
                if isinstance(s.get(k), str) and re.match(r'^[a-z0-9][a-z0-9_-]*#[a-z0-9][a-z0-9_-]*$', s[k]):
                    s = dict(s, **{k: s[k].replace('#', ':series.', 1)})
        steps.append(s)
    if 'steps' in entry:
        out['steps'] = steps
    return out


def payments_of(b):
    """{id: a payment in today's shape} — its amount, what it came to in another currency, what it settles, its day —
    so the ledger reads a clause's occurrences and what each payment settled of them (v1 part 12b)."""
    out = {}
    for _i, r in _holding(b, 'pay'):
        if isinstance(r.get('id'), str) and isinstance(r.get('of'), dict):
            out[r['id']] = {k: v for k, v in (('amount', r['of']), ('charged', r.get('charged')), ('day', r.get('at')),
                                              ('settles', r.get('settles')), ('what', r.get('note'))) if v is not None}
    return out


def weighings_of(b):
    """{id: a weighing in today's shape} — what it orders, its judge, its criteria and judgments (v1 part 12b)."""
    out = {}
    for _i, r in _live(b, 'weigh'):
        if isinstance(r.get('id'), str) and isinstance(r.get('weighing'), dict):
            out[r['id']] = dict(r['weighing'], **{'for': r.get('to'), 'judge': r.get('by')})
    return out


def said(b, booked=False):
    """A bean as every path of a reading reads it: its header and, by verb, the statements that hold now (their roles, as
    `<verb>: [...]`) — what has ended a reading asks for by `select … during: ever` (core 4.30). The gate's rules and a
    bean's own readings are read over this one view (core 4.31); beside it, `booked`, a bean's own reading finds a
    payment's bookings under the payment (`book`), where a rule reads the `book` statements."""
    v = {'bean': b.id}
    for k in ('kind', 'title', 'summary', 'tags', 'details'):
        if k in b.header:
            v[k] = b.header[k]
    for _i, verb, r in b.current:
        v.setdefault(verb, []).append(r)
    if not booked or 'book' not in v or 'pay' not in v:
        return v
    # A PAYMENT'S BOOKINGS, read beside it (v1 part 12b): each `book` of a `pay` that says where it goes, as an account
    # and its share or amount, so a reading apportions what was paid over the accounts it was booked to — derived here,
    # never written. A booking that names only where it comes from, or books a move in the reverse sense, places no
    # part along a plan
    books = {}
    for _i, r in _holding(b, 'book'):
        if isinstance(r.get('of'), str) and r.get('to') is not None:
            books.setdefault(r['of'].split('#')[-1], []).append(r)

    def placed(x, unit):
        s = x.get('share')
        if isinstance(s, dict) and str(s.get('unit')) == unit and unit != '1':
            return {'code': x.get('to'), 'amount': s}
        return {'code': x.get('to'), 'share': str(s.get('count') if isinstance(s, dict) else (s if s is not None else '1'))}
    v['pay'] = [dict(r, book=[placed(x, str((r.get('of') or {}).get('unit'))) for x in books[r['id']]])
                if isinstance(r.get('id'), str) and r['id'] in books and isinstance(r.get('of'), dict) else r
                for r in v['pay']]
    return v


def view(b, G):
    """A bean as the read tools read it: its header and its verbs (`said`), and its lines in the shape today's terms held
    them — `series`, `steps`, `courses`, `moves`, `selections` — with its clauses (`clauses`, core/measures.py, part 7)."""
    v = said(b, booked=True)
    from core import measures
    for key, got in (('series', series_of(b)), ('steps', steps_of(b)), ('courses', courses_of(b, G)),
                     ('moves', [m for _i, m in moves_of(b)]), ('selections', readings_of(b)),
                     ('clauses', measures.clauses_of(b, G.root or ROOT)), ('transactions', payments_of(b)),
                     ('weighings', weighings_of(b))):
        if got:
            v[key] = got
    return v


# ------------------------------------------------------------------------------------------------ the law a line is read by
_VIEWS = {}


WHOLE = re.compile(r'^-?(0|[1-9][0-9]*)$')
TODAY_NAMES = {'anchor_systems': 'systems', 'net_protocols': 'protocols',    # today's names of the core's tables
               'value_types': 'types', 'gap_tokens': 'gaps'}


def typed(x):
    """A value of the core's law (every value a string, core/read.py) as the line reader takes it: a whole number an
    int, `true` and `false` a bool, and every other string as written."""
    if isinstance(x, dict):
        return {k: typed(v) for k, v in x.items()}
    if isinstance(x, list):
        return [typed(v) for v in x]
    if x in ('true', 'false'):
        return x == 'true'
    return int(x) if isinstance(x, str) and WHOLE.match(x) else x


def _core_tables(L):
    """The tables the line reader asks by today's names, from the core's law (v1 part 13): the standards' (systems,
    protocols, quantities, places, registries), the lines a region or a repetition lies on (measures.yaml `lines`) as
    its aspects, and the two figures they stand on — a sequence, at whose positions a value is held, and an opposition,
    at whose positions nothing is."""
    std = getattr(L, 'std', None)
    tables = dict(getattr(std, 'tables', None) or {})
    lines = [r for r in ((getattr(L, 'measure_law', None) or {}).get('lines') or []) if isinstance(r, dict)]
    aspects = []
    for r in lines:
        a = {'aspect': r.get('line'), 'figure': 'sequence' if r.get('region') == 'true' else 'opposition',
             'meaning': r.get('meaning')}
        if r.get('systems'):
            a['domain'] = {'systems': r['systems']}
        for k in ('metered', 'lines'):
            if r.get(k) is not None:
                a[k] = r[k]
        aspects.append(a)
    why = next((r.get('why') for r in lines if r.get('region') != 'true' and r.get('why')), None)
    figures = [{'figure': 'sequence', 'holds': 'possible'},
               {'figure': 'opposition', 'holds': 'impossible', 'holds_why': why}]
    out = {k: typed(v) for k, v in tables.items()}
    for k in ('types', 'gaps'):                     # a value's forms and a cell's gaps (lines.yaml)
        out[k] = typed((getattr(L, 'line_law', None) or {}).get(k))
    for old, new in TODAY_NAMES.items():
        out[old] = out.get(new)
    out['aspects'], out['figures'] = typed(aspects), figures
    return out


def _typed_compat(c):
    """compatibility as the reader takes it: its multiple a whole number."""
    if isinstance(c, dict) and isinstance(c.get('multiple'), str) and c['multiple'].isdigit():
        return dict(c, multiple=int(c['multiple']))
    return c


def law_view(L, root=None):
    """A seq.Law for a garden of the core: the reading's grammar from lines.yaml (its comparisons as the reader's
    `comparators`), the kinds as the core's, the units by their UCUM codes and their factors (part 7), compatibility and
    the forms of a mechanism and a coefficient; the quantities, the systems and the other tables the core's
    (`_core_tables`)."""
    if id(L) in _VIEWS:
        return _VIEWS[id(L)]
    import seq as dmseq
    today = _core_tables(L)

    def keyed(rows, key):
        return {r[key]: r for r in rows or [] if isinstance(r, dict) and r.get(key) is not None}
    units = {}
    for code, row in L.units.items():
        f = row.get('factor')                       # the core's own factor (part 7): two whole numbers, exactly
        f = [int(f[0]), int(f[1])] if isinstance(f, list) and len(f) == 2 and all(str(x).isdigit() for x in f) \
            else None
        units[code] = dict(unit=code, name=row.get('name'), quantity=row.get('quantity'), factor=f)
    ll = L.line_law or {}
    def flagged(ops):                               # a flag the core writes `true` the reader takes as True (FLAGS):
        out = []                                    # its closed list in the reader's words too (part 12b: `digits`)
        for op in ops or []:
            if isinstance(op, dict) and isinstance(op.get('takes'), dict):
                op = dict(op, takes={k: (dict(s, **{'in': [x == 'true' for x in s['in']]})
                                         if isinstance(s, dict) and k in FLAGS and s.get('in') in (['true', 'false'],
                                                                                                    ['true'])
                                         else s) for k, s in op['takes'].items()})
            out.append(op)
        return out
    own = {'operations': flagged(ll.get('operations')), 'comparators': ll.get('comparisons'), 'aggregates': ll.get('aggregates'),
           'ordering_keys': ll.get('ordering_keys'), 'selection_form': ll.get('selection_form'),
           'units': list(units.values()),
           'compatibility': _typed_compat((getattr(L, 'measure_law', None) or {}).get('compatibility')),
           'mechanism_form': (getattr(L, 'measure_law', None) or {}).get('mechanism_form'),
           'coefficient_form': (getattr(L, 'measure_law', None) or {}).get('coefficient_form'),
           'kinds': [dict(r, kind=k) for k, r in L.kinds.items()],
           'aspects': L.tables.get('aspects') or [],   # the view's aspects (core 2.15); the lines' old name stays the line reader's
           'risks': (getattr(L, 'profile_tables', None) or {}).get('risks') or [],   # the storage profile's, a garden's own
           'keeping_properties': (getattr(L, 'profile_tables', None) or {}).get('keeping_properties') or []}

    def registry(name):
        if own.get(name) is not None:
            return own[name]
        got = today.get(name)
        mine = getattr(L, 'own', None) or {}        # A GARDEN'S OWN SCHEMES AND FILES (VOCAB.md, part 7), read beside
        if name == 'knowledge_schemes':             # today's: an analytic scheme's levels and its codes (part 12b)
            return list(got or []) + [r for r in mine.get('schemes') or [] if isinstance(r, dict)]
        if not got:                                 # a table a file of seed/knowledge/ or the garden's own holds
            try:                                    # (`registry_files`, VOCAB.md `files`), read as its form says
                return L.std.knowledge.rows(name)
            except Exception:
                if os.environ.get('DAFTAR_TRACE_LAW'):
                    with open(os.environ['DAFTAR_TRACE_LAW'], 'a', encoding='utf-8') as fh:
                        fh.write(f"{name}\n")
                return got
        return got
    law = dmseq.Law(units, keyed(today.get('quantities'), 'quantity'), keyed(today.get('anchor_systems'), 'system'),
                    keyed(today.get('aspects'), 'aspect'), keyed(today.get('figures'), 'figure'), registry)
    law.row_of = L.unit                             # the whole law's row of a unit: a currency, and what its rules
    _VIEWS[id(L)] = law                             # make (a count, a price), which `units` above do not hold
    return law


# ------------------------------------------------------------------------------------------------ the rule `line`
def attrs_problems(where, x, form, depth=0):
    """What is wrong with `x` as a value of `form` ({attrs, one_of?}) at the depth the core reads a form: a mapping, each
    key an attribute it declares, the required ones present, a value of a closed list one of it, a kebab word one, prose
    text, entries each judged so. A domain a tool reads (a unit, a quantity, an extent) is that tool's to judge."""
    attrs = form.get('attrs') or form.get('entries') or {}
    if not isinstance(x, dict):
        return [(where, f"is a mapping of {', '.join(sorted(attrs))}")]
    out = []
    for k in x:
        if k not in attrs:
            out.append((where, f"`{k}` is no attribute of it: it holds {', '.join(sorted(attrs))} — a remark is the "
                               f"statement's `note`"))
    for k, spec in attrs.items():
        spec = spec if isinstance(spec, dict) else {}
        if spec.get('required') in ('true', True) and k not in x:
            out.append((where, f"`{k}` is required: {str(spec.get('meaning') or '')[:160]}"))
        if k not in x:
            continue
        v, dom = x[k], spec.get('in')
        w = f"{where}.{k}"
        if isinstance(dom, list) and not (str(v) in dom or (isinstance(v, list) and all(str(e) in dom for e in v))):
            out.append((w, f"{v!r} is not one of {', '.join(dom)}"))
        elif dom == 'prose' and not isinstance(v, str):
            out.append((w, "is prose, written as text"))
        elif isinstance(dom, dict) and dom.get('type') == 'kebab' and not (isinstance(v, str) and KEBAB.match(v)):
            out.append((w, f"{v!r} is not a kebab word"))
        elif isinstance(dom, dict) and dom.get('type') == 'coding' and dmparse.bidi_said(v):
            out.append((w, f"a code {dmparse.bidi_said(v)}"))
        elif isinstance(dom, dict) and isinstance(dom.get('map_of'), dict):   # named entries (v1 part 11): a value
            if not isinstance(v, dict):                                        # of a drawing, under its name
                out.append((w, "is a mapping of names to entries"))
            else:
                for key, e in v.items():
                    if dom.get('key_form') == 'kebab' and not KEBAB.match(str(key)):
                        out.append((f"{w}.{key}", f"{key!r} is not a kebab word"))
                    out += attrs_problems(f"{w}.{key}", e, {'attrs': dom['map_of'], 'cells': dom.get('cells')},
                                          depth + 1)
        elif isinstance(dom, dict) and isinstance(dom.get('entries'), dict):
            items = v if isinstance(v, list) else [v]
            seen = set()
            for n, e in enumerate(items):
                out += attrs_problems(f"{w}[{n}]", e, dom, depth + 1)
                keys = [dom['keyed_by']] if isinstance(dom.get('keyed_by'), str) else _listed(dom.get('keyed_by'))
                if keys and isinstance(e, dict):
                    key = tuple(str(e.get(kk)) for kk in keys)
                    if key in seen:
                        out.append((f"{w}[{n}]", f"{'/'.join(key)} is written twice: one entry for each "
                                                 f"{', '.join(keys)}"))
                    seen.add(key)
    one = _listed(form.get('one_of'))
    if one and depth == 0 and sum(1 for k in one if k in x) != 1:
        out.append((where, f"holds one of {', '.join(one)}, and only one"))
    for c in _listed(form.get('cells')):       # what one attribute's value asks of the others (`requires`; a list in
        when = c.get('when') if isinstance(c, dict) else None                  # it, one of them): today's `cells`
        if isinstance(when, dict) and all(str(x.get(k)) in [str(w) for w in _listed(want)] for k, want in when.items()):
            for need in _listed(c.get('requires')):
                if not any(n in x for n in _listed(need)):
                    out.append((where, f"{', '.join(f'{k}: {x.get(k)}' for k in when)} requires "
                                       f"{' or '.join(f'`{n}`' for n in _listed(need))}"
                                       + (f": {c['why']}" if c.get('why') else '')))
    return out


def problems(J, b):
    """[(where, message)] of rule `line` for bean `b`, judged by the engine `J` (its law, its garden)."""
    L, G = J.L, J.G
    forms = L.forms or {}
    out = []
    if not (forms and b.items):
        return out
    import seq as dmseq
    from core import reckon as dmreckon
    law = None

    def lw():
        nonlocal law
        law = law or law_view(L, G.root)
        return law
    for i, verb, r in b.items:
        if 'held' in r:
            continue
        where = f"{b.id}: statements[{i}] {verb}"
        if verb == 'record':
            if not isinstance(r.get('id'), str):
                out.append((where, "a series is named: its statement has an `id`, which its parts' folder and a "
                                   "reading name it by"))
                continue
            got = attrs_problems(f"{where}.series", r.get('series'), forms.get('series') or {})
            out += got
            if not got:
                entry = series_of(b)[r['id']]
                parts = dmseq.parts_of(G.root, b.id, r['id']) if G.root else None
                # A RECORD A STORE KEEPS HAS ITS PARTS THERE (core 4.17): the judge of a store's row, or the union of the
                # stores checked, says what they keep of it, beside its files
                keep = getattr(J, 'series_parts', None) or getattr(G, 'series_parts', None)
                kept = keep(b.id, r['id']) if callable(keep) else None
                if kept:
                    parts = dict(kept, **(parts or {}))
                for level, w, what in dmseq.check_series(lw(), b.id, r['id'], entry, parts):
                    if level == 'error':
                        out.append((f"{where}.series{w}", what))
        elif verb == 'step':
            if not isinstance(r.get('id'), str):
                out.append((where, "a step is named: its statement has an `id`, which a move reaches it by"))
            if 'walk' in r:
                out += attrs_problems(f"{where}.walk", r['walk'], forms.get('step') or {})
            steps = {sid for sid, (_n, v, _r) in b.ids.items() if v == 'step'}
            for t in _listed(r.get('to')):
                if isinstance(t, str) and t not in steps:           # what is no name is valency's to refuse
                    out.append((f"{where}.to", f"{t!r} is no step of this walk ({', '.join(sorted(steps))}): a way on "
                                               f"leads to a step of the walk it is in"))
            for wy in ((r.get('walk') or {}).get('ways') or []) if isinstance(r.get('walk'), dict) else []:
                if isinstance(wy, dict) and wy.get('to') not in _listed(r.get('to')):
                    out.append((f"{where}.walk.ways", f"{wy.get('to')!r} is not a step this one leads to (`to`)"))
        elif verb == 'reckon':
            if not isinstance(r.get('id'), str):
                out.append((where, "a reading is named: its statement has an `id`, which a clause, a pin or a person "
                                   "names it by (`<bean>#<id>`)"))
                continue
            got = attrs_problems(f"{where}.reading", r.get('reading'), forms.get('reading') or {})
            out += got
            if not got:
                out += reading_problems(where, r['reading'], lw(), L.verbs, L)
        elif verb == 'move':
            out += _move_problems(where, r, b, G)
        elif verb == 'pin':
            out += _pin_problems(where, r, b, G)
    # each course's moves against its walk, in the order written (seq.check_moves, the one judge of a course)
    courses = courses_of(b, G)
    for cid, c in courses.items():
        moves = [(i, m) for i, m in moves_of(b) if m.get('course') == cid]
        steps = steps_of(G.beans[c['walk']])
        for i, level, what in dmseq.check_moves(moves, steps, c['walk']):
            if level == 'error':
                out.append((f"{b.id}: statements[{i}] move", what))
    if any(v == 'step' for _i, v, _r in b.items):
        for sid, why in dmseq.walk_problems(steps_of(b)):
            out.append((f"{b.id}: step {sid}", why))
    return out


# WHAT A STEP'S MEMBERS HOLD, read from the steps before it (core 4.31): the one grammar's check of a path, for the law's
# rules and expectations, a garden's own and a bean's readings alike. A shape is ANY, whatever a path reads there; or a
# mapping of names, each with its shape, `''` the rest of it: a bean's (its header, its verbs) or a statement's (its
# roles and keys). What `describe`, `gather`, `either`, `join`, `overlap`, `cycle` and `reach` give is read under its name.
ANY = None
BEAN, STATEMENT = {'': 'bean'}, {'': 'statement'}
KEYS = ('id', 'while', 'during', 'why', 'note', 'held', 'by', 'of', 'through', 'to', 'from', 'at', 'as')
SAME = ('intersect', 'minus', 'first', 'last', 'order', 'group', 'within')     # what gives the members of its `of`
OWN_PATHS = {'describe': ('at',), 'gather': ('by',), 'first': ('by',), 'last': ('by',), 'either': ('paths',),
             'overlap': ('by', 'from', 'to'), 'cycle': ('from', 'to'), 'reach': ('at',)}    # beside `path`, `amount`, `over`
SERIES = re.compile(r'^[a-z0-9][a-z0-9_-]*#[a-z0-9][a-z0-9_-]*$')              # a statement named: `<bean>#<id>`


def _texts(x):
    return [x] if isinstance(x, str) else [p for p in x if isinstance(p, str)] if isinstance(x, list) else []


def _named(shape, **names):
    """The members of `shape` with the names a step reads beside what they hold."""
    return ANY if shape is ANY else dict(shape, **names)


def _statement_keys(verbs):
    return set(KEYS) | {q for v in verbs.values() if isinstance(v, dict) for q in (v.get('qualifiers') or {})}


class Shapes:
    """The steps of a reading, each with what its members hold (`env`) and whether a member has a place a refusal is told
    at (`placed`: a statement, a bean, a row of the garden's), and what is wrong with the paths they read (`out`)."""

    def __init__(self, where, reading, verbs, L=None, earlier=None, derived=DERIVED_KEYS):
        self.where, self.verbs, self.keys = where, verbs or {}, _statement_keys(verbs or {}) | set(derived)
        self.env, self.placed, self.out = {}, {}, []
        from core import reckon as dmreckon
        self.cols = dict.fromkeys(dmreckon.described(L), ANY) if L is not None else ANY      # a description's columns
        for d in reading.get('inputs') or [] if isinstance(reading.get('inputs'), list) else []:
            if not isinstance(d, dict) or not isinstance(d.get('name'), str):
                continue
            n, f = d['name'], d.get('from')
            o = d.get('origin') if isinstance(d.get('origin'), dict) else {}
            if isinstance(f, dict):                       # a step of a rule before it, as that rule's steps give it
                was = (earlier or {}).get(f.get('rule'))
                got = Shapes('', was, verbs, L, earlier, derived) if isinstance(was, dict) else None
                self.env[n] = got.env.get(f.get('step')) if got else ANY
                self.placed[n] = bool(got and got.placed.get(f.get('step')))
            elif o.get('act') == 'say' and o.get('by') == 'law':
                cols = L.table_columns(n) if L is not None else None
                self.env[n] = ANY if cols is None else dict.fromkeys(cols, ANY)
                self.placed[n] = n == 'rows'
        for s in reading.get('steps') or [] if isinstance(reading.get('steps'), list) else []:
            if isinstance(s, dict):
                got = self.step(s)
                if isinstance(s.get('id'), str):
                    self.env[s['id']], self.placed[s['id']] = got

    def _of(self, s, key):
        """(the shape of the members `key` names, whether each has a place)."""
        n = s.get(key)
        return (self.env.get(n, ANY), self.placed.get(n, False)) if isinstance(n, str) else (ANY, False)

    def step(self, s):
        """(shape, placed) of what the step `s` gives, the paths it reads judged on the way."""
        op, at = s.get('op'), f"{self.where}.reading.steps[{s.get('id')}]"
        of, placed = self._of(s, 'of') if 'of' in s else (BEAN, op == 'select')
        shape = of
        if op == 'select' and isinstance(s.get('entries'), str):
            self.out += path_problems(f"{at}.entries", s['entries'], self.verbs)
            if 'during' in s and s['entries'] not in self.verbs:                                       # (core 4.30)
                self.out.append((f"{at}.during", f"asks for the statements of a verb that were held, the ended among them, "
                                                 f"and `entries: {s['entries']}` is no verb"))
            shape, placed = STATEMENT, s['entries'] in self.verbs
        for c in s.get('where') or [] if isinstance(s.get('where'), list) else []:
            if isinstance(c, dict) and isinstance(c.get('path'), str) and c['path'] != 'move':
                self.path(at, c['path'], shape)
        for k in ('path', 'amount', 'over') + OWN_PATHS.get(op, ()):
            for p in _texts(s.get(k)):
                self.path(f"{at}.{k}", p, shape)
        if op == 'reach' or (op == 'cycle' and s.get('with')):
            edges, _p = self._of(s, 'through' if op == 'reach' else 'with')
            for k in ('from', 'to'):
                for p in _texts(s.get(k)):
                    self.path(f"{at}.{k}", p, edges)
        name = s.get('as')
        if op == 'join' and 'of' in s:
            other, _p = self._of(s, 'with')
            for p, q in (s['on'].items() if isinstance(s.get('on'), dict) else ()):
                self.path(f"{at}.on", p, of)
                if isinstance(q, str):
                    self.path(f"{at}.on", q, other)
            if s.get('keep') in ('matched', 'unmatched'):
                return of, placed
            return ({name[0]: of, name[1]: other} if isinstance(name, list) and len(name) == 2
                    and all(isinstance(x, str) for x in name) else ANY), placed
        if op == 'overlap':
            return ({name[0]: of, name[1]: of} if isinstance(name, list) and len(name) == 2
                    and all(isinstance(x, str) for x in name) else ANY), placed
        if op == 'describe' and isinstance(name, str):
            return _named(of, **{name: self.cols}), placed
        if op == 'gather' and isinstance(name, str):
            return _named(of, **{name: {'values': ANY, 'count': ANY}}), placed
        if op == 'either' and isinstance(name, str):
            return _named(of, **{name: ANY}), placed
        if op == 'cycle':
            return _named(of, start=ANY, next=ANY, way=ANY, loop=ANY), placed
        if op == 'reach':
            return {'start': ANY, 'reached': ANY, 'way': ANY}, False
        if op == 'union':
            other, p2 = self._of(s, 'with')
            both = ANY if of is ANY or other is ANY or of.get('') != other.get('') else dict(other, **of)
            return both, placed and p2
        if op == 'select' or op in SAME:
            return shape, placed
        return ANY, False

    def path(self, where, text, shape):
        """Judge the path `text` read from a member of `shape`: each name in it one the member holds, as far as the steps
        before it say what that is."""
        try:
            segs = dmparse.path_read(text)
        except ValueError:
            return                                        # what is no path is `check_selection`'s to refuse
        cur, under = shape, ''
        for s in segs:
            if s.bean or s.follow:
                cur, under = BEAN, ''
            if cur is ANY:
                continue
            if s.star:
                cur = ANY
                continue
            if s.key and s.key in cur:
                cur, under = cur[s.key], f"{under}{s.key}."
                continue
            rest, names = cur.get(''), sorted(k for k in cur if k)
            if rest == 'bean':
                got = path_problems(where, s.key, self.verbs)
            elif rest == 'statement':
                got = [] if s.key in self.keys else [(where, f"`{text}` is no role or key of the statements this step "
                                                             f"reads: {', '.join(sorted(self.keys))}"
                                                             + (f"; nor a name a step gave them: {', '.join(names)}" if names else ''))]
            else:
                got = [(where, f"`{text}`: `{s.key}` is no column of `{under[:-1]}`, which holds {', '.join(names)}" if under
                        else f"`{text}`: what this step reads holds {', '.join(names)}, and no `{s.key}`")]
            if got:
                self.out += [(w, m.replace(f"`{s.key}` reads today's", f"`{text}` reads today's")) for w, m in got]
                return
            cur = ANY


def reading_problems(where, reading, law, verbs=None, L=None, earlier=None):
    """What is wrong with a reading, whoever states it: its steps against the closed list (reckon's check), its conditions
    in the core's signs, and every path it reads against what the steps before it give (`Shapes`)."""
    from core import reckon as dmreckon
    out = []
    for s in reading.get('steps') or [] if isinstance(reading.get('steps'), list) else []:
        if not isinstance(s, dict):
            continue
        at = f"{where}.reading.steps[{s.get('id')}]"
        for c in s.get('where') or [] if isinstance(s.get('where'), list) else []:
            if not isinstance(c, dict):
                continue
            for k in c:
                if k in WORD_SIGN:
                    out.append((at, f"`{k}` is written by its sign in the core: `{WORD_SIGN[k]}`"))
            for k in ('reached', 'at_step'):
                if k in c and not (isinstance(c[k], str) and SERIES.match(c[k])):
                    out.append((at, f"`{k}` names the step as a statement of its walk, `<walk>#<step>` — not {c[k]!r}"))
        if isinstance(s.get('series'), str) and not SERIES.match(s['series']):
            out.append((f"{at}.series", f"a series is named as a statement, `<bean>#<id>` — not {s['series']!r}"))
    out += Shapes(where, reading, verbs, L, earlier).out
    for level, text in dmreckon.check_selection(where + '.reading', as_read(reading), law):
        if level == 'error':
            out.append((where, text))
    return out


WORD_SIGN = {w: s for s, w in SIGNS.items()}


def path_problems(where, path, verbs=()):
    """A path read from a bean: it starts at a key of the header or at a verb's statements (`pay.of`), on this bean or on
    another (`<bean>:<path>`). Anything else is today's words, refused by name."""
    rest = path.split(':', 1)[1] if ':' in path.split('.', 1)[0] else path
    first = re.split(r'[.\[]', rest, maxsplit=1)[0]
    if first in HEADER_PATHS or first in verbs:
        return []
    return [(where, f"`{path}` reads today's words: in the core a path starts at {', '.join(HEADER_PATHS)}, or at a "
                    f"verb's statements (`pay.of`, `move.at`, `agree.by`)")]


def _move_problems(where, r, b, G):
    out = []
    courses = courses_of(b, G)
    c = courses.get(r.get('through')) if isinstance(r.get('through'), str) else None
    if c is None:
        return [(f"{where}.through", f"{r.get('through')!r} is no course of this bean: a course is the bean placed on a "
                                     f"walk, `be: {{ id, by: self, at: <walk>, as: order }}`"
                 + (f" — it has {', '.join(sorted(courses))}" if courses else ''))]
    moment, step = split_at(r.get('at'))
    if moment is None:
        out.append((f"{where}.at", "holds one moment, the move's — `now`, which the save writes"))
    if step is None:
        out.append((f"{where}.at", f"holds one step reached, `{c['walk']}#<step>`"))
    elif step.split('#', 1)[0] != c['walk']:
        out.append((f"{where}.at", f"{step!r} is a step of another walk: the course {r.get('through')!r} moves along "
                                   f"{c['walk']}"))
    else:
        hit = G.beans[c['walk']].ids.get(step.split('#', 1)[1])
        if not hit or hit[1] != 'step':
            out.append((f"{where}.at", f"{step!r} is no step of the walk {c['walk']}"))
    return out


def _pin_problems(where, r, b, G):
    out = []
    ats = _listed(r.get('at'))
    commits = [a for a in ats if isinstance(a, str) and GRAPH.match(a)]
    if len(commits) != 1 or len(ats) != 2:
        return [(f"{where}.at", "holds the moment the reading was read at (`now`, which the save writes) and the commit "
                                "it was read in, `<repo>@<object id>` (git-object-graph)")]
    sha = GRAPH.match(commits[0]).group(2)
    # A PIN NAMING ANOTHER REPOSITORY (core 3.5, V.4): `through` the garden or the codebase whose commit it is — its
    # `<root>@<object>` a root of the host that holds a clone of it, which bin/where.py reads where one does (HOPED where
    # none does); no gate here refuses another repository's commit, since its verdict would be the machine's
    there = r.get('through')
    if there is not None:
        b2 = G.beans.get(there) if isinstance(there, str) else None
        if b2 is None or b2.kind not in ('garden', 'codebase'):
            out.append((f"{where}.through", f"`through: {there}` names the repository the commit is of — a `garden` "
                                            f"bean, another garden, or a `codebase` bean — and {there} is neither"))
        return out + _pin_from(where, r, b, G)
    if G.root and os.path.isdir(os.path.join(G.root, '.git')) and subprocess.run(
            ['git', '-C', G.root, 'merge-base', '--is-ancestor', sha, 'HEAD'], capture_output=True).returncode:
        out.append((f"{where}.at", f"the commit {sha} is not an ancestor of HEAD: a reading is pinned to a commit this "
                                   f"garden has"))
    return out + _pin_from(where, r, b, G)


def _pin_from(where, r, b, G):
    out = []
    for f in _listed(r.get('from')):
        bid, _, sid = str(f).rpartition('#')
        other = G.beans.get(bid) if bid else b
        hit = other.ids.get(sid) if other else None
        if not hit or hit[1] != 'reckon':
            out.append((f"{where}.from", f"{f!r} is no reading: a pin rests on a `reckon` statement"))
    return out
