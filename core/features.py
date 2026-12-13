"""features — the features a being has, read in one place (core 4.32).

A body's own are those its bean specifies (`specify` of `<body>#<feature>`). A product's are those its bean declares
(`declare` of `<product>#<feature>`): positions of the product's own pattern, each a feature every unit of it has. A unit
reads the features of the product it embodies (`embody`), and of each broader one that product refines (`refine`), the
nearest that declares one standing for it, each as its own `<unit>#<feature>`, until the unit's bean specifies that one
itself: as built. They are read each time and written on no unit.

`Features` is fed the four verbs' statements (`add`) and answers for any being. The engine (what a filler may name), the
reckoner's `describe`, the store's SQL and the drawing a concept is fitted in each ask it, so none of them can read a type
another way. It holds either what holds now, or every one that was held (the caller feeds it what it asks for): a
statement that has ended named a feature its body had then."""
import re
from fractions import Fraction

VERBS = ('specify', 'declare', 'embody', 'refine')
COLUMNS = ('feature', 'body', 'declared', 'count')                 # what `describe` gives of a feature (core/reckon.py)
NUMBER = re.compile(r'^(0|[1-9][0-9]*)(\.[0-9]+)?$')


def counted(roles):
    """How many alike a feature's statement says its position names, as a plain number: its `count`, a bare number or a
    quantity in `1` or in `item`, which of things counted are one; `1` where it says none; None where what it says is no
    count of things."""
    c = roles.get('count') if isinstance(roles, dict) else None
    if c is None:
        return '1'
    n, unit = (c.get('count'), c.get('unit')) if isinstance(c, dict) else (c, None)
    if unit not in (None, '1', 'item') or not isinstance(n, (str, int)) or isinstance(n, bool) or not NUMBER.match(str(n)):
        return None
    x = Fraction(str(n))
    return str(x.numerator) if x.denominator == 1 else str(n)


def named(name, names):
    """The feature of `names` the word `name` is, or is a face of, `<feature>/<face>`, at any depth; None where it is none."""
    while name:
        if name in names:
            return name
        name, _slash, face = name.rpartition('/')
        if not face:
            return None
    return None


class Features:
    """What the statements fed it say of features. `more(being)`, where one is given, gives the `(verb, roles)` of these
    four verbs a store keeps of a being, its `by` and `of` read as the beings they name."""

    def __init__(self, more=None):
        self.more = more
        self.said = {}                          # {being: {feature: the roles of its `specify` or `declare`}}
        self.up = {}                            # {unit: [the products it embodies]}, {product: [those it refines]}
        self._read = {}

    def add(self, bid, verb, r):
        """One statement of the bean `bid`, its `by` and `of` read as the beings they name."""
        if not isinstance(r, dict) or not isinstance(r.get('of'), str):               # (a sealed one says nothing)
            return
        self._read = {}
        if verb in ('embody', 'refine'):
            if isinstance(r.get('by'), str) and r['of'] not in self.up.setdefault(r['by'], []):
                self.up[r['by']].append(r['of'])
        elif verb in VERBS and r['of'].startswith(bid + '#') and len(r['of']) > len(bid) + 1:
            self.said.setdefault(bid, {}).setdefault(r['of'][len(bid) + 1:], r)

    def _kept(self, being):
        """(what is said of its features, what it embodies or refines): fed, and what a store keeps of it."""
        said, up = self.said.get(being, {}), self.up.get(being, [])
        rows = list(self.more(being)) if self.more is not None else []
        if rows:
            f = Features()
            for verb, r in rows:
                f.add(being, verb, r)
            said, up = dict(f.said.get(being, {}), **said), up + [p for p in f.up.get(being, []) if p not in up]
        return said, up

    def of(self, being):
        """{feature: (the being whose statement says it, that statement's roles)}: its own first, then its type's, the
        nearest standing."""
        if being in self._read:
            return self._read[being]
        out, seen, todo = {}, set(), [being]
        while todo:                             # nearest first: the being, what it embodies or refines, what that refines
            step = []
            for x in todo:
                if x in seen:
                    continue
                seen.add(x)
                said, up = self._kept(x)
                for name, r in said.items():
                    out.setdefault(name, (x, r))
                step += up
            todo = step
        if self.more is None:
            self._read[being] = out
        return out

    def typed(self, being):
        """{feature: (the product that declares it, its roles)} of the type of `being` alone: what it embodies, or refines."""
        out = {}
        for p in self._kept(being)[1]:
            for name, hit in self.of(p).items():
                out.setdefault(name, hit)
        return out

    def columns(self, x):
        """What `describe` gives of the value `x` where it names a feature, or a face of one (core 4.32): `feature`, the
        feature itself, a face read as the one it is a face of; `body`, the body it is of, or the product that declares
        it; `declared`, the feature of its type it is read from or answers to, as its product names it, a face of one as
        that face of it; and `count`, how many alike its position names. None of each for any other value."""
        none = dict.fromkeys(COLUMNS)
        if not isinstance(x, str) or '#' not in x:
            return none
        being, _, name = x.partition('#')
        have = self.of(being)
        hit = named(name, have)
        if hit is None:
            return none
        typed = self.typed(being)
        at = named(name, typed)
        return dict(zip(COLUMNS, (f'{being}#{hit}', being, f'{typed[at][0]}#{name}' if at is not None else None,
                                  counted(have[hit][1]))))
