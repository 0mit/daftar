"""engine — the core's twenty-one rules, applied to a garden written in statements (core spec §12).

A bean keeps its header (`bean`, `kind`, `title`, `summary`, `tags`, `details`), a list of `statements` and its body.
A statement is one verb and its roles: `- pay: { id: paid, by: ada, of: { count: "10.00", unit: XTS }, at: 2026-09-20 }`.
What a verb takes is its row's valency, read from the law; so the gate looks for itself — that reading needs a reader
and what is read is the row of `read`, and no rule here names it. The rules name only what they are about: the knowing
acts and their `now`, a row's default, the stand of the order, the line life is given along, the crown and `necessary`,
the figures, the foundation and its property, the frame, a namespace that gives once, and the flow table.

    Judge(law, garden).run() -> [(rule, where, message)]   each one an error: the law is strict; every door asks it
                                                          through the one judge, core/judge.py

`ratify` is a rule of the commit (a change to the law is a RULE-CHANGE a person ratifies), applied by the save; its
other half — a grant to ratify is the gardener's own act — is judged here. So are the rules today's gate held that the
core took over in v1 (ratified 2026-10-01, "do the pending items including consent and other old gate checks"):
`consent` (a person kept by name on their own word), `harm` (special-category sealed, a sealed statement's form, a
sensitivity lowered on a person's word), `room` (two beings in one room, one port, one hour; what a garden declares
exclusive), `vacancy` (a garden's row used, or said vacant), and the parts of `form`, `order` and `names` they added.
The commit's halves of `consent`, `harm` and `kept` are core/commit.py's."""
import os
import re
import subprocess
import sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, 'bin'))
from core import frame, reach, read  # noqa: E402
from core import features as dmfeatures  # noqa: E402 — the one reader of what features a being has, its type's among them
import cal as dmcal  # noqa: E402 — the calendars, which core/inforce.py and core/crosswalk.py read through the engine
from core.law import listed, shapes_of, SCOPED, TRUE  # noqa: E402
import importlib
dmpass = importlib.import_module('pass')  # noqa: E402 — the one matcher of a path against a layer's pattern
import parse as dmparse  # noqa: E402 — the one splitter of a front matter, the one reader of a garden's id, the control characters

HEADER = ('bean', 'kind', 'title', 'summary', 'tags', 'details', 'statements')
DOCUMENTS = ('beans', 'mappings')          # where a garden keeps its beans (pass.DOCUMENTS)
ID = re.compile(r'^[a-z0-9][a-z0-9_-]*$', re.ASCII)
HELD = re.compile(r'^root:[a-z0-9][a-z0-9-]*/[0-9a-f]{32}$')        # a sealed statement's pointer (held mints it)
SEALED = {'held', 'id', 'while', 'during', 'why', 'note'}          # all a sealed statement carries
GARDEN_ID = re.compile(r'^[0-9a-f]{12}$')
QUALIFIED = re.compile(r'^([0-9a-f]{12})/([a-z][a-z0-9-]*):([a-z0-9][a-z0-9._-]*)$')
LEVELS = ('none', 'personal', 'special-category')                  # sensitivity, lowest first (pass.LEVELS)
GARDENER_KINDS = ('person', 'org')                                  # who may keep a garden (today's `manifest`)
TEXT = dict(holds_no='Cc', but=('\t',), lines_in='block')          # text holds no control character (`value_types`)
PORTS = ('tcp-port', 'udp-port')                                    # the systems whose positions are ports (IANA)
WINDOW = dmparse.WINDOW             # how a knowing act names a statement's window alone: `<id>.during` (core 4.30)
CLOCKED = 'at'                     # the one role `now` may fill: the save writes its moment there (core.yaml's word `now`)


class Bean:
    """One bean as read: its id, kind, header, statements as written, and why it could not be read (or None)."""

    def __init__(self, bid, path=None, header=None, unread=None, raw=None, body=None):
        self.id, self.path, self.unread, self.raw, self.body = bid, path, unread, raw, body
        self.header = header or {}
        k = self.header.get('kind')
        self.kind = k if isinstance(k, str) else None         # a kind is one word: any other is refused, by its form
        st = self.header.get('statements')
        self.statements = st if isinstance(st, list) else []
        self.items = []                                       # (index, verb, roles) for the well-formed ones
        for i, s in enumerate(self.statements):
            if isinstance(s, dict) and len(s) == 1:
                (verb, roles), = s.items()
                if isinstance(roles, dict):
                    self.items.append((i, verb, roles))
        self.ids = {r['id']: (i, v, r) for i, v, r in self.items if isinstance(r.get('id'), str)}
        self._current = None

    @staticmethod
    def ended(roles):
        """Whether a statement's window is closed: the one reader of it, bin/parse.py `ended`."""
        return dmparse.ended(roles)

    @property
    def current(self):
        """The statements that hold now: `items` less the ended, those whose window is closed (bin/parse.py `ended`). A rule
        or a tool asks `current` for what holds now and `items` for what is held, the ended among it; a statement named by
        its id is found in `ids`, ended or not, since an ended statement keeps its id (core 4.30)."""
        if self._current is None:
            over = [x for x in self.items if 'during' in x[2] and dmparse.ended(x[2])]
            self._current = self.items if not over else [x for x in self.items if not dmparse.ended(x[2])]
        return self._current


class Garden:
    """The beans of a garden, the zone its days are reckoned in, and the files its layers place."""

    def __init__(self, beans, zone=None, files=(), root=None, manifest=None, gid=None):
        self.beans, self.zone, self.files, self.root = beans, zone, list(files), root
        self.manifest = manifest or {}
        self.has_manifest, self.manifest_unread = False, None   # a GARDEN.md read from a tree (Garden.read) is judged
        self.gardener = self.manifest.get('gardener') if isinstance(self.manifest.get('gardener'), str) else None
        self.gid = gid                     # this garden's own id, read from git (None outside one)

    @classmethod
    def read(cls, root):
        """A garden from its tree: `beans/**/*.md` and `mappings/**/*.md`, GARDEN.md's `zone`, and the files git tracks
        (or the tree's).

        HELD (2026-10-14): in a git work tree, a process that reads the garden again — daftard's worker draws one page
        from a hundred readings, and each read the whole garden — is given the garden it read before while nothing it
        was read from has changed: each document's stat, GARDEN.md's, and git's index and HEAD (the files git tracks,
        and the history the garden's id is read from). A document that changed is read again alone; one written within
        the last RACY seconds is compared by its content, as git does a racily clean file. Each reader is given a
        garden of its own (`copy`: its own mapping of beans, its files and manifest) over the beans held, so one that
        puts a bean in place or filters the mapping changes only its own; the beans themselves are shared and never
        changed — DAFTAR_HELD_CHECK=1 makes each hand-out prove it (test/core_held.py). `held` names the version read
        (readers that keep what they made of a garden key it so); DAFTAR_HELD=0 reads afresh every time."""
        if os.environ.get('DAFTAR_HELD', '1') == '0':
            return cls._fresh(root)
        return _held(cls, root)

    held = None                            # the version of the garden held this was read at (Garden.read), or None

    def copy(self):
        """A garden of its own to change — a bean put in its place, the mapping filtered, a file added — over the same
        beans, which are never changed (Garden.read)."""
        g = Garden(dict(self.beans), self.zone, list(self.files), self.root, dict(self.manifest), self.gid)
        g.has_manifest, g.manifest_unread, g.held = self.has_manifest, self.manifest_unread, self.held
        return g

    @classmethod
    def _fresh(cls, root, beans=None):
        """The garden read from its tree, each document read now unless `beans` gives it already read."""
        if beans is None:
            beans = {}
            for p, bid in _documents(root):
                beans[bid] = _bean(p, bid)
        manifest, unread = {}, None
        if os.path.isfile(os.path.join(root, 'GARDEN.md')):
            try:
                manifest = read.document(os.path.join(root, 'GARDEN.md'))[0]
            except read.Unread as e:
                unread = str(e)
            if not isinstance(manifest, dict):
                manifest, unread = {}, "its front matter is no mapping of the manifest's keys"
        try:
            gid = dmparse.garden_id(root)
        except Exception:
            gid = None
        g = cls(beans, manifest.get('zone'), _files(root), root, manifest, gid)
        g.has_manifest, g.manifest_unread = os.path.isfile(os.path.join(root, 'GARDEN.md')), unread
        return g


def _documents(root):
    """(path, bean id) of each document of the garden, in the order Garden.read reads them, which is the garden's order:
    beans/ then mappings/, and in each folder its own documents by name, then its folders by name. (The folders were
    taken in the order the file system lists them, and a refusal that names the last of several places named the one
    the disk happened to list last.)"""
    for d in DOCUMENTS:
        for dirpath, dirs, names in os.walk(os.path.join(root, d)):
            dirs.sort()
            for n in sorted(names):
                if n.endswith('.md'):
                    yield os.path.join(dirpath, n), n[:-3]


def reading_order(path):
    """Where a document at `path` (`beans/…`) comes in the order `_documents` gives them: a folder's own documents by name,
    then its folders by name."""
    top, *dirs, name = path.split('/')
    return (DOCUMENTS.index(top), [(1, d) for d in dirs] + [(0, name)])


def _bean(p, bid):
    """One document read as a Bean, or as the Bean that says why it could not be read."""
    try:
        head, body = read.document(p)
        with open(p, encoding='utf-8') as fh:
            raw = dmparse.split_front_matter(fh.read())[0]
        return Bean(bid, p, head, raw=raw, body=body)
    except read.Unread as e:
        return Bean(bid, p, unread=str(e))


# ------------------------------------------------------------------------------------------------ the garden held
RACY = 2                # seconds: a file written this recently may be written again within its own timestamp
_HELD = {}              # (root as given, the directory it is relative to) -> (token, garden, print or None)
_DOCS = {}              # a document's path -> (stat, digest of its bytes, Bean)
_GIT = {}               # (root, …) -> (git dir, common dir), or None outside a work tree
_PRINTS = {}            # id of a Bean held -> its print as read (DAFTAR_HELD_CHECK)


class _Kept:
    """Beans as a garden would hold them, for `_changed` to look over before a garden is made of them."""

    def __init__(self, beans):
        self.beans = beans


def _stat(p):
    try:
        st = os.stat(p)
    except OSError:
        return None
    return st.st_ino, st.st_mtime_ns, st.st_size


def _digest(p):
    import hashlib
    try:
        with open(p, 'rb') as fh:
            return hashlib.blake2b(fh.read(), digest_size=20).digest()
    except OSError:
        return None


def _gitdirs(key, root):
    if key not in _GIT:
        try:
            r = subprocess.run(['git', '-C', root, 'rev-parse', '--absolute-git-dir', '--git-common-dir'],
                               capture_output=True, text=True, encoding='utf-8', timeout=10)
            lines = r.stdout.split('\n')
            if r.returncode != 0 or len(lines) < 2 or not lines[0]:
                _GIT[key] = None
            else:
                common = lines[1] if os.path.isabs(lines[1]) else os.path.join(root, lines[1])
                _GIT[key] = (lines[0], os.path.abspath(common))
        except (OSError, subprocess.SubprocessError):
            _GIT[key] = None
    return _GIT[key]


def _token(root, dirs):
    """What a read of the garden depends on, as its files' stat, and the files written too recently to be judged so."""
    gitdir, common = dirs
    docs = [(p, bid, _stat(p)) for p, bid in _documents(root)]
    head = os.path.join(gitdir, 'HEAD')
    try:
        with open(head, encoding='utf-8') as fh:
            ref = fh.read().strip()
    except OSError:
        ref = ''
    gits = [os.path.join(root, 'GARDEN.md'), os.path.join(gitdir, 'index'), head, os.path.join(common, 'packed-refs')]
    if ref.startswith('ref: '):
        gits.append(os.path.join(common, ref[5:]))
    gits = [(p, _stat(p)) for p in gits]
    import time
    recent = time.time_ns() - RACY * 1_000_000_000
    racy = [p for p, _bid, st in docs if st and st[1] >= recent] + [p for p, st in gits if st and st[1] >= recent]
    # a file written within RACY seconds is judged by its bytes too: its stat alone could hide a second write
    return (tuple((p, st) for p, _bid, st in docs), tuple(gits), ref, tuple((p, _digest(p)) for p in racy)), docs, racy


def _beanprint(b):
    """What a reader could change in a bean held, as one digest (DAFTAR_HELD_CHECK): taken when it is read from its
    file, so no later reading of the garden can take a changed bean for the one read."""
    import hashlib
    return hashlib.blake2b(repr((b.id, b.path, b.kind, b.header, b.statements, b.items, b.ids, b.raw, b.body,
                                 b.unread)).encode(), digest_size=20).digest()


def _print(g):
    """What a reader could change in a garden held beyond its beans, as one digest (DAFTAR_HELD_CHECK)."""
    import hashlib
    return hashlib.blake2b(repr((sorted(g.beans), g.zone, g.files, g.root, g.manifest, g.gardener, g.gid,
                                 g.has_manifest, g.manifest_unread)).encode(), digest_size=20).digest()


def _changed(g, prints):
    """The first bean of the garden held, or the garden itself, that no longer is as it was read; None."""
    for bid, b in g.beans.items():
        if prints.get(id(b)) is not None and _beanprint(b) != prints[id(b)]:
            return bid
    return None


class HeldChanged(RuntimeError):
    """A reader changed the garden it was given while it was held for the next one."""


def _held(cls, root):
    key = (root, None if os.path.isabs(root) else os.getcwd())
    dirs = _gitdirs(key, root)
    if dirs is None:
        return cls._fresh(root)
    token, docs, racy = _token(root, dirs)
    check = os.environ.get('DAFTAR_HELD_CHECK') == '1'
    was = _HELD.get(key)
    if was is not None and was[0] == token:
        if check and (_print(was[1]) != was[2] or _changed(was[1], _PRINTS)):
            raise HeldChanged(f"a reader changed the garden held for {root!r} "
                              f"({_changed(was[1], _PRINTS) or 'its mapping, files or manifest'}): a held garden is "
                              f"read, never written")
        return was[1].copy()
    beans, recent = {}, set(racy)
    for p, bid, st in docs:
        kept = _DOCS.get(p)
        if kept is not None and kept[0] == st and p not in recent:
            beans[bid] = kept[2]
            continue
        dg = _digest(p)
        if kept is not None and kept[1] == dg and dg is not None:
            _DOCS[p] = (st, dg, kept[2])
            beans[bid] = kept[2]
            continue
        b = _bean(p, bid)
        _DOCS[p] = (st, dg, b)
        if check:
            _PRINTS[id(b)] = _beanprint(b)
        beans[bid] = b
    if check and _changed(_Kept(beans), _PRINTS):
        raise HeldChanged(f"a reader changed a bean held for {root!r} ({_changed(_Kept(beans), _PRINTS)}): a held "
                          f"garden is read, never written")
    g = cls._fresh(root, beans)
    g.held = object()                      # this version: a reader keeps what it made of the garden by it
    _HELD[key] = (token, g, _print(g) if check else None)
    return g.copy()


def _files(root):
    try:
        out = subprocess.run(['git', '-C', root, 'ls-files', '-z'], capture_output=True, check=True).stdout
        return [p for p in out.decode('utf-8').split('\0') if p]
    except (OSError, subprocess.CalledProcessError):
        files = []
        for dirpath, dirs, names in os.walk(root):
            dirs[:] = [d for d in dirs if d != '.git']
            files += [os.path.relpath(os.path.join(dirpath, n), root).replace(os.sep, '/') for n in names]
        return sorted(files)


def own_ids(of, bid):
    """The ids of its own bean's statements a knowing act's `of` names: by its id, or as `<bean>#<id>` (core 4.10, the
    gardener's word on nb-s1-open 1) — what it covers in the bean it is in."""
    return {x.split('#', 1)[1] if x.startswith(f"{bid}#") else x for x in listed(of) if isinstance(x, str)}


def own_windows(of, bid):
    """The ids of its own bean's statements whose window alone a knowing act's `of` names, `<id>.during` (core 4.30): the
    act knows when the statement ended, and the act that names the statement knows the rest of it."""
    return {x[:-len(WINDOW)] for x in own_ids(of, bid) if x.endswith(WINDOW)}


def body_named(x, features):
    """The body whose feature, or a face of one, the name `x` (`<body>#<feature>`) is, or the product that declares it, or
    None: `features(<body>)` the names of those it has (core/features.py) — the one reader of it, for the engine, the
    reckoner and the store's SQL."""
    if not isinstance(x, str) or '#' not in x:
        return None
    bid, _, name = x.partition('#')
    return bid if bid != 'self' and dmfeatures.named(name, features(bid)) is not None else None


class Finding(tuple):
    """One refusal, `(rule, where, message)`, and beside it `proof`: the statements and the law's rows it rests on, as a
    rule's reading gives them (`daftar why <rule> <where>` prints them) — none yet for a rule still stated in code."""

    def __new__(cls, rule, where, msg, proof=()):
        f = super().__new__(cls, (rule, where, msg))
        f.proof = tuple(proof)
        return f


READ_SINCE = (3, 0)       # the core since which rules are readings of the law: a law older is judged by its own release


def ordered(law):
    """[(verb, low, high, message)]: the chains rule `order` holds acyclic, low → high — read from its reading in the
    law (core/reckon.py `chains`), what the cursor walks and a store's check holds; none where the law gives no reading."""
    from core import reckon
    return reckon.chains((getattr(law, 'readings', None) or {}).get('order'))


class Judge:
    def __init__(self, law, garden):
        self.L, self.G = law, garden
        self.out = []
        pat = ((getattr(law, 'store_shape', None) or {}).get('pointer') or {}).get('pattern')
        self.pointer = re.compile(pat) if pat else None   # a being kept only in a store (core/law/layers.yaml)
        self.systems = law.systems               # the standards', and the garden's own (part 7)
        self._up = None                          # the part/at graph, read once (`_part_at`)
        self._featured = {}                      # what the garden says of features, held and held now (`featured`)

    def err(self, rule, where, msg, proof=()):
        self.out.append(Finding(rule, where, msg, proof))

    def readings(self):
        """The rules the law states as readings (core 3.0: order, life, necessity), each read by the one reckoner
        (core/reckon.py) over this garden, by this law: each refusal with the statements and the law's rows it rests
        on. A reading that cannot be read is refused by its rule, never passed."""
        v = re.fullmatch(r'([0-9]+)\.([0-9]+)', str(getattr(self.L, 'version', '') or ''))
        if v and (int(v.group(1)), int(v.group(2))) < READ_SINCE:
            self.err('form', 'core/law/core.yaml', f"core {self.L.version} is older than this judge (core "
                                                   f"{'.'.join(map(str, READ_SINCE))} and later): its rules order, life "
                                                   f"and necessity are readings of the law, and that law holds none — "
                                                   f"judge it by its own release")
            return
        if not getattr(self.L, 'readings', None):
            return
        from core import reckon
        for rule, reading in self.L.readings.items():
            try:
                found = reckon.refusals(self, reading, rule)
            except reckon.Refused as e:
                self.err(rule, 'VOCAB.md' if rule in self.L.garden_rules else 'core.yaml',
                         f"its reading cannot be read here: {e}")
                continue
            for where, msg, proof in found:
                self.err(rule, where, msg, proof)

    # ------------------------------------------------------------------------------------------------ beings
    def kind_of(self, x, b):
        """The kind of the being `x` names in bean `b`: None for the crown, `unknown`, or what names no being."""
        if isinstance(x, dict):
            return x.get('someone')
        if x == 'self':
            return b.kind
        if isinstance(x, str) and x in self.G.beans:
            return self.G.beans[x].kind
        m = self.stored(x)
        if m:
            return m[0]
        return None

    def stored(self, x):
        """(kind, id, statement id or None) where `x` is the pointer to a being kept only in a store, else None."""
        m = self.pointer.match(x) if self.pointer is not None and isinstance(x, str) else None
        return (m.group(1), m.group(2), (m.group(3) or '')[1:] or None) if m else None

    def nature(self, kind):
        return (self.L.kinds.get(kind) or {}).get('nature')

    def norm(self, x, b):
        """A filler as one value, wherever it is written: `self` is the bean, a statement id is `<bean>#<id>`."""
        if x == 'self':
            return b.id
        if isinstance(x, str) and x in b.ids:
            return f"{b.id}#{x}"
        m = self.stored(x)
        if m:                                  # a being has one id wherever it is kept: the pointer reads as the id
            return f"{m[1]}#{m[2]}" if m[2] else m[1]
        if isinstance(x, dict):
            return tuple(sorted((k, self.norm(v, b) if not isinstance(v, (dict, list)) else repr(v)) for k, v in x.items()))
        if isinstance(x, list):
            return tuple(self.norm(v, b) for v in x)
        return x

    def statement(self, ref, b):
        """(bean, index, verb, roles) of the statement `ref` names, or None."""
        if not isinstance(ref, str):
            return None
        if '#' in ref:
            bid, sid = ref.split('#', 1)
            other = self.G.beans.get(bid)
            hit = other.ids.get(sid) if other else None
            return (other,) + hit if hit else None
        hit = b.ids.get(ref)
        return (b,) + hit if hit else None

    def expected(self, x, b):
        """(the bean, its statement's id or None, the expectation) the name `x` written in bean `b` is of: what an
        expectation expects of a statement, `<id>.<expectation>` or `<bean>#<id>.<expectation>`, or of a bean whole,
        `<bean>.<expectation>` (core 4.31) — or None, where it names no such thing."""
        of, _, name = x.rpartition('.') if isinstance(x, str) else ('', '', '')
        if not of or name not in self.L.expectations:
            return None
        hit = self.statement(of, b)
        if hit is not None:
            return hit[0].id, hit[3]['id'], name
        bid = b.id if of == 'self' else of
        return (bid, None, name) if bid in self.G.beans else None

    # ------------------------------------------------------------------------------------------------ shapes
    def why_not(self, shape, x, spec, b):
        """'' when `x` has the shape `shape` and the narrowing of `spec`, else why not."""
        if shape == 'being':
            return self._being(x, spec, b)
        if shape == 'statement':
            if spec.get('key') and isinstance(x, str) and x.rpartition('.')[2] in listed(spec['key']):
                x = x.rpartition('.')[0] or x                  # its window alone, `<id>.during` (core 4.30)
            hit = self.statement(x, b)
            if hit is None and spec.get('expectation') == TRUE and isinstance(x, str) and '.' in x:
                if self.expected(x, b) is not None:            # what is expected of one, `<id>.<expectation>` (4.31)
                    return ''
                of, _, name = x.rpartition('.')
                if name not in self.L.beside and (self.statement(of, b) is not None or of == 'self' or of in self.G.beans):
                    return f"`{name}` is no expectation of the law or of this garden's: {', '.join(self.L.expectations)}"
            if hit is not None:
                verbs = listed(spec.get('verb'))       # a statement role narrowed by its verb (core 4.10)
                return '' if not verbs or hit[2] in verbs else \
                    f"{x!r} is a `{hit[2]}`, and this role takes a statement of {' or '.join(f'`{v}`' for v in verbs)}"
            m = self.stored(x)
            if m and m[2]:                      # a statement of a being kept in a store: its shape here, the rest there
                return self._stored_kind(m)
            return f"{x!r} is no statement of this bean (another bean's is written `<bean>#<id>`)" \
                if isinstance(x, str) else "a statement is named by its id"
        if shape == 'feature':
            return self._feature(x, spec, b)
        if shape == 'position':
            try:
                frame.read(x, self.systems, self.G.zone)
                return ''
            except frame.Refused as e:
                return str(e)
        if shape == 'quantity':
            return self._quantity(x)
        if shape == 'row':
            return self.L.has(spec.get('table'), x)
        if shape == 'text':
            return '' if isinstance(x, str) else f"text is written as a string, not a {type(x).__name__}"
        if shape == 'form':                  # its attributes are its rule's to judge: `line`, `measured`, `profile`
            return '' if isinstance(x, dict) else f"a value in the form {spec.get('form')} is a mapping of its attributes"
        return f"no shape {shape!r}"

    def _being(self, x, spec, b):
        if isinstance(x, dict):
            if 'someone' not in x or set(x) - {'someone', 'at'}:
                return "a being nobody names is written `{ someone: <kind>, at: <a being or a place> }`"
            if not isinstance(x['someone'], str) or x['someone'] not in self.L.kinds:
                return f"{x['someone']!r} is no kind of the law"
            if 'at' in x:
                at = x['at']
                if not (isinstance(at, str) and (at in self.G.beans or at == 'self')) and self.why_not('position', at, {}, b):
                    return f"someone is reached at a being or a place; {at!r} is neither"
            kind = x['someone']
        elif isinstance(x, str):
            m = self.stored(x)
            if x in self.L.crown:
                kind = None
            elif x == 'self' or x in self.G.beans:
                kind = self.kind_of(x, b)
            elif m and not m[2]:               # a being kept only in a store: its kind is the pointer's
                why = self._stored_kind(m)
                if why:
                    return why
                kind = m[0]
            elif self.body_of(x, b):
                return f"this role takes a being, and `{x}` is a feature of {self.body_of(x, b)}: what is said of " \
                       f"{self.body_of(x, b)} here holds for it"
            else:
                return f"{x!r} is no bean of this garden, nor `self`, nor the crown, nor a being kept in a store " \
                       f"(`store:<kind>:<id>`)" if not m else f"{x!r} names a statement, not a being"
        else:
            return f"a being is named by its bean, not by a {type(x).__name__}"
        nat = self.nature(kind)
        if spec.get('nature') and nat not in listed(spec['nature']):
            return f"this role takes a being that is {' or '.join(listed(spec['nature']))}; {x if isinstance(x, str) else kind} " \
                   f"is {nat or ('the crown' if x in self.L.crown else 'of no nature the law knows')}"
        if spec.get('rung') and nat == 'body' and not self.L.at_rung(kind, spec['rung']):
            return f"a body fills this role only at {spec['rung']} (a person); {x if isinstance(x, str) else kind} is a " \
                   f"{kind}"
        if spec.get('below') and nat == 'body' and self.L.at_rung(kind, spec['below']):
            return f"a body fills this role only below {spec['below']}; {x if isinstance(x, str) else kind} is a " \
                   f"{kind}, at {spec['below']}"
        return ''

    # ------------------------------------------------------------------------------------------------ a body's features
    def featured(self, now=False):
        """What the garden's statements say of features (core/features.py `Features`), read once: every one that was held —
        what a statement may name, the ended among them —, or with `now` those that hold now, what a reading reads."""
        if now not in self._featured:
            self._featured[now] = f = dmfeatures.Features(None if now else self.kept_features)
            for b in self.G.beans.values():
                self._feed(f, b, b.current if now else b.items)
        return self._featured[now]

    def _feed(self, f, b, items):
        for _i, verb, r in items:
            if verb in dmfeatures.VERBS:
                f.add(b.id, verb, dict(r, by=self.norm(r.get('by'), b), of=self.norm(r.get('of'), b)))
        return f

    kept_features = None           # what a store keeps of a being's features, beside its bean (bin/store.py): none, in git

    def features(self, bid, b):
        """The names of the features the body `bid` has: those its own bean specifies (`specify` of `<bid>#<feature>`), and
        those of the product it embodies, which that product's bean, or a broader one's, declares (core 4.32); of a
        product, those it declares. Read from `b` where the bean judged is that being's: what a filler of the shape
        `feature` may name (core 4.27)."""
        f = self.featured()
        own = b if b is not None and b.id == bid else None
        if own is None or own is self.G.beans.get(bid):
            return f.of(bid)
        mine = self._feed(dmfeatures.Features(), own, own.items)       # a bean judged before it is the garden's: read as
        return set(mine.of(bid)).union(*(f.of(p) for p in mine.up.get(bid, ())))                       # it stands

    def _feature(self, x, spec, b):
        """'' when `x` is a feature of a body: `<body>#<feature>`, a position of the body's own frame that its bean
        specifies or its type declares, or a face of one, `<body>#<feature>/<face>` (core 4.27); or, in a role that takes
        a sayable, a feature of a product's own pattern, which its bean declares (core 4.32); else why not."""
        natures = listed(spec.get('nature')) or ['body']
        if not isinstance(x, str) or '#' not in x:
            return "a feature of a body is written `<body>#<feature>`"
        m = self.stored(x)
        if m:                                  # a feature of a body kept in a store: its shape here, the rest there
            return self._stored_kind(m) or self._feature_of(m[1], m[0], natures)
        bid, _, name = x.partition('#')
        if bid == 'self':
            return f"a feature is written by its bean, `{b.id}#<feature>`, never `self#{name}`"
        why = self._being(bid, {}, b)
        if why:
            return why
        why = self._feature_of(bid, self.kind_of(bid, b), natures) or self.why_not('position', x, {}, b)
        if why:
            return why
        if dmfeatures.named(name, self.features(bid, b)) is None:
            verb = 'specify' if 'body' in natures else 'declare'
            return f"{bid} {'specifies' if verb == 'specify' else 'declares'} no feature `{name}`" + \
                   (", nor does its type declare it" if verb == 'specify' and self.featured().typed(bid) else '') + \
                   f": say what it is in its bean first, `{verb}: {{ of: \"{bid}#{name}\", feature: <its kind> }}`"
        return ''

    def _feature_of(self, bid, kind, natures):
        """Why a role that takes a feature of a being of `natures` takes none of `bid`, of `kind`; '' where it does."""
        nat = self.nature(kind)
        if kind is None or nat in natures:
            return ''
        return f"a feature is a part of a body, and {bid} is a {kind}, a sayable" if 'body' in natures else \
            f"this role takes a feature of a product, as its type has it, and {bid} is a {kind}: what a body's own feature " \
            f"is, `specify` says"

    def body_of(self, x, b):
        """The body whose feature `x` is, or the product that declares it, or None."""
        if not isinstance(x, str) or '#' not in x:
            return None
        if self.stored(x):
            return None                        # a statement or a feature of a being kept in a store: read there
        return body_named(x, lambda bid: self.features(bid, b))

    def _stored_kind(self, m):
        """'' when a pointer's kind is a kind of the law, and the bean of its id, where it has one, is of that kind."""
        kind, bid, _sid = m
        if kind not in self.L.kinds:
            return f"`store:{kind}:{bid}` — `{kind}` is no kind of the law"
        if bid in self.G.beans and self.G.beans[bid].kind != kind:
            return f"`store:{kind}:{bid}` — {bid} has a bean, a `{self.G.beans[bid].kind}`: a being keeps its kind"
        return ''

    def _quantity(self, x):
        """A quantity, with how well it is known inside it (core/measures.py, part 7)."""
        from core import measures
        return measures.quantity_why(self.L, x)

    # ------------------------------------------------------------------------------------------------ one bean
    def bean(self, b):
        if b.unread:
            self.err('form', b.id, b.unread)
            return
        extra = [k for k in b.header if k not in HEADER]
        if extra:
            # TODAY'S WORD SAYS WHERE IT WENT (std-vocab's `retired`, v1 part 4): the verb whose row `replaces` it
            went = {w: v for w, v in self.L.replaces if w in extra}
            said = {'face': "the verb `{}` of the face", 'role': "the role `{}`"}
            self.err('form', b.id, f"{', '.join(extra)}: a bean keeps its header ({', '.join(HEADER[:-1])}) and its "
                                   f"statements, nothing else — a fact is a statement, and what fits no verb yet is "
                                   f"kept whole in `details`" + ('' if not went else '. In today\'s words: ' + '; '.join(
                                       f"`{w}` is " + ('dropped' if v == 'dropped' else
                                                       said[v.split()[0]].format(v.split()[1]) if ' ' in v else
                                                       f"the verb `{v}`")
                                       for w, v in sorted(went.items())) + " (core/law/verbs.yaml `replaces`)"))
        if b.header.get('bean') != b.id:
            self.err('form', b.id, f"`bean: {b.header.get('bean')}` — a bean names itself as its file does, `{b.id}`")
        if b.kind not in self.L.kinds:
            k = b.header.get('kind')
            self.err('form', b.id, f"`kind: {k}` is no kind of the law" if k is None or isinstance(k, str) else
                     f"`kind` is one word, a kind of the law, not a {type(k).__name__}")
        for k in ('title', 'summary'):
            if k in b.header and not isinstance(b.header[k], str):
                self.err('form', b.id, f"`{k}` is text")
        if 'tags' in b.header and not (isinstance(b.header['tags'], list) and all(isinstance(t, str) for t in b.header['tags'])):
            self.err('form', b.id, "`tags` is a list of words")
        if not isinstance(b.header.get('statements', []), list):
            self.err('form', b.id, "`statements` is a list, each item one verb and its roles")
        seen = {}
        for i, s in enumerate(b.statements):
            if not (isinstance(s, dict) and len(s) == 1 and isinstance(next(iter(s.values())), dict)):
                self.err('form', f"{b.id}[{i}]", "a statement is one verb and its roles: `- <verb>: { <role>: <filler> }`")
        for i, verb, r in b.items:
            if 'id' in r:
                if not isinstance(r['id'], str) or not ID.match(r['id']):
                    self.err('form', f"{b.id}[{i}] {verb}", f"its id {r['id']!r} is one word: letters, digits, `-`")
                elif r['id'] in seen:
                    self.err('form', f"{b.id}[{i}] {verb}", f"the id `{r['id']}` names statement [{seen[r['id']]}] already")
                else:
                    seen[r['id']] = i
        for i, verb, r in b.items:
            self.one(b, i, verb, r)
        self.specified(b)
        self.knowing(b)

    def one(self, b, i, verb, r):
        where = f"{b.id}[{i}] {verb}"
        v = self.L.verbs.get(verb)
        if 'held' in r and v is not None:
            self.sealed(b, where, r)
            return
        if v is None:
            near = dmparse.nearest(verb, self.L.verbs)
            self.err('form', where, f"`{verb}` is no verb of the law (nearest: {', '.join(near)}); a new verb is a row, "
                                    f"proposed and ratified")
            return
        roles, quals = v.get('roles') or {}, v.get('qualifiers') or {}
        self.keys(where, verb, v, r)
        for k in ('why', 'note'):
            if k in r and not isinstance(r[k], str):
                self.err('form', where, f"`{k}` is prose")
        if 'during' in r:
            self.window(where, r)
        if 'while' in r:
            w = r['while']
            if not (isinstance(w, str) and (w in self.L.conditions or self.statement(w, b) is not None)):
                self.err('form', where, f"`while: {w}` matches no condition ({', '.join(sorted(self.L.conditions))}) "
                                        f"and no statement")
        self.keys(where, verb, v, r, counted=True)
        required = listed(v.get('required'))
        ch = (v.get('choice') or {}).get('one_of')
        if verb == 'name' and self.L.scoped(r.get('by')):          # its namespace asks its scope (rule names): `unknown`
            required = required + [SCOPED]                         # where nobody said
        if verb == 'declare' and 'feature' not in r:               # a value is of a property, which `as` names (4.32)
            required = required + ['as']
        for k, spec in list(roles.items()) + list(quals.items()):
            if k in r:
                self.fill(where, k, spec, r[k], k in required or k in listed(ch), b)     # a choice is required too
                if k in ('by', 'of') and 'feature' in shapes_of(spec):     # whom or what it says: in its body's bean
                    for x in listed(r[k]):
                        m = self.stored(x)                     # a body kept only in a store: said in its rows
                        body = m[1] if m and m[2] else self.body_of(x, b)
                        if body is not None and body != b.id:
                            self.err('valency', where, f"`{k}: {x}` — what is said of a feature is said in its body's "
                                                       f"bean, {body}")
        if verb == 'declare' and isinstance(r.get('of'), str):
            self.declared(where, r)

    def window(self, where, r):
        """Rule measured, of a statement's window, `during` (core 4.30; core/measures.py `held_window`): asked of each
        statement alone, so a row of a store is judged by it as a bean's statement is."""
        from core import measures
        for w, msg in measures.Measures(self.L, self.G.zone).held_window(f"{where}.during", r['during']):
            self.err('measured', w, msg)

    def keys(self, where, verb, v, r, counted=False):
        """What a statement's keys alone decide, whatever fills them: a key its verb's row `v` does not take; with
        `counted`, a required role left out, and a choice not made once. A store asks it of each set of columns its rows
        fill (bin/store.py)."""
        roles, quals = v.get('roles') or {}, v.get('qualifiers') or {}
        if not counted:
            for k in r:
                if k not in roles and k not in quals and k not in self.L.beside:
                    self.err('form', where, f"`{k}` is no role, qualifier or key `{verb}` takes: it takes "
                                            f"{', '.join(list(roles) + list(quals))}, and {', '.join(sorted(self.L.beside))}")
            return
        for k in listed(v.get('required')):
            if k not in r:
                self.err('valency', where, f"`{k}` is required: {verb} {self._valency(v)} — `unknown` where nobody said")
        ch = (v.get('choice') or {}).get('one_of')
        if ch and sum(1 for k in listed(ch) if k in r) != 1:
            self.err('valency', where, f"one of {', '.join(listed(ch))}, and only one")
        if verb == 'declare' and 'as' not in r and ('value' in r or 'result' in r):
            self.err('valency', where, "`as` is required of a value: the property it is a value of — `unknown` where nobody "
                                       "said")

    BODY_SAYS = ('compliance', 'shape', 'section', 'whole')                  # what `specify` says of a body (4.12),
    FEATURE_SAYS = ('feature', 'side', 'profile', 'count')                   # and of a feature of it; a designation, of both
    VALUE_SAYS = ('as', 'value', 'result')                                   # what `declare` says of a product (4.22)

    def kind_takes(self, where, r):
        """Rule valency, of what is said a feature is, as built (`specify`) or by its type (`declare`): its kind, and a side
        and a profile only where its kind takes one."""
        kind, kinds = r.get('feature'), self.L.mech_rows.get('features') or {}
        if kind is None:
            self.err('valency', where, "`feature` is required of a feature: its kind, a row of `features`")
        for k in ('side', 'profile'):
            if k in r and isinstance(kind, str) and kind in kinds and str(kinds[kind].get(k)) != 'true':
                self.err('valency', where, f"`{k}`: a feature of kind {kind} takes none")

    def declared(self, where, r):
        """Rule valency, of one `declare` (core 4.32): of a product, a value of a property (`as`, with `value` or `result`);
        of a feature of it, `<its bean>#<feature>`, what that feature is in every unit of it, in the words `specify` says it
        in of a body's. Asked of the statement alone, so a store's row is judged by it as a bean's statement is."""
        feat = '#' in r['of']
        wrong = [k for k in (self.VALUE_SAYS if feat else self.FEATURE_SAYS + ('designation',)) if k in r]
        if wrong:
            self.err('valency', where, f"{', '.join(f'`{k}`' for k in wrong)}: "
                     + ("a product's, and `of` names a feature of it: a value of a property is declared of the product, and of "
                        "a feature what it is — its kind (`feature`), its side, profile, designation and count" if feat else
                        f"a feature's, and `of` names the product; a feature of it is `{r['of']}#<feature>`, written by its "
                        f"bean"))
        elif feat:
            self.kind_takes(where, r)

    def specified(self, b):
        """Rule valency, of `specify` (core 4.12): a body is specified in its own bean — `of` is `self`, or a feature of
        it, `<its bean>#<feature>` —, once each; of the body, what a body is (its compliance — a device has none —,
        shape, section, `whole: "true"`), of a feature, its kind, and its side and profile only where its kind takes
        them, and its count; of either, its designation. A feature's name is no statement's id in the bean (core 4.27),
        nor is the name of one its type declares (core 4.32). What is said of another body's feature, or of
        `self#<feature>`, is refused where the role is filled; a product's feature is declared once, as a body's is
        specified once."""
        seen = {}
        for i, verb, r in b.items:
            if verb not in ('specify', 'declare') or 'of' not in r:
                continue
            where, of = f"{b.id}[{i}] {verb}", r['of']
            if not isinstance(of, str):
                continue
            frame, _, feat = of.partition('#')
            if feat and frame != b.id or verb == 'declare' and (not feat or any(k in r for k in self.VALUE_SAYS)):
                continue                              # another's, or a value: refused, where it is, for what it says
            if frame not in ('self', b.id):
                self.err('valency', where, f"`of: {of}` — a body is specified in its own bean: `of` is `self`, or a "
                                           f"feature of it written by its bean, `{b.id}#<feature>`")
                continue
            key = feat or 'self'
            if dmparse.ended(r):                      # what it was, kept beside what it is
                pass
            elif key in seen:
                self.err('valency', where, f"`of: {of}` is {'specified' if verb == 'specify' else 'declared'} at "
                                           f"[{seen[key]}] already: what a body or a feature is is said once")
            if not dmparse.ended(r):
                seen.setdefault(key, i)
            if feat in b.ids:
                self.err('valency', where, f"`of: {of}` — `{feat}` is the id of statement [{b.ids[feat][0]}]: a bean's "
                                           f"statement ids and its features' names are one set of words, so `{of}` has "
                                           f"one reading: give one of the two another name")
            if verb == 'declare':                     # the rest of it is `declared`'s, asked of each statement
                continue
            wrong = [k for k in (self.FEATURE_SAYS if not feat else self.BODY_SAYS) if k in r]
            if wrong:
                self.err('valency', where, f"{', '.join(f'`{k}`' for k in wrong)}: "
                                           + (f"a feature's, and `of` names the body; a feature is `{b.id}#<feature>`"
                                              if not feat else "the body's, and `of` names a feature of it"))
            if feat:
                self.kind_takes(where, r)
                continue
            if 'whole' in r and r['whole'] != 'true':
                self.err('valency', where, f"`whole: {r['whole']!r}` — a whole is drawn whole, `whole: \"true\"`, or "
                                           f"nothing is said")
            if 'compliance' in r and (self.L.kinds.get(b.kind) or {}).get('organisation') == 'device':
                self.err('valency', where, f"`compliance` — {b.id} is a device, bodies joined, with no compliance of "
                                           f"its own: each of its bodies says its own")
        own = self.featured().said.get(b.id, {})
        for name, (p, _r) in self.featured().typed(b.id).items():      # a name its type gives a feature of it (4.32)
            if name in b.ids and name not in own:
                i, verb, _r = b.ids[name]
                self.err('valency', f"{b.id}[{i}] {verb}", f"its id `{name}` is the name of a feature {b.id} has by its type, "
                                                          f"`{p}#{name}`: a bean's statement ids and its features' names are "
                                                          f"one set of words, so `{b.id}#{name}` has one reading: give the "
                                                          f"statement another id")

    def _valency(self, v):
        req = listed(v.get('required'))
        return 'takes ' + ', '.join(f"{k}{'' if k in req else '?'}" for k in (v.get('roles') or {}))

    def fill(self, where, k, spec, value, required, b):
        if 'now' in (value if isinstance(value, list) else [value]) and k != CLOCKED:
            self.err('frame', where, f"`{k}: now` — `now` is the moment of the save, which the save writes at "
                                     f"`{CLOCKED}` alone")
            return
        if value == 'unknown':
            if not required:
                self.err('valency', where, f"`{k}: unknown` — `unknown` fills a required role nobody said; leave this "
                                           f"one out")
            return
        if isinstance(value, list):
            if spec.get('many') != TRUE:
                self.err('valency', where, f"`{k}` takes one filler, not a list")
                return
            if not value:
                self.err('valency', where, f"`{k}: []` says nothing: leave the role out")
                return
            vals = value
        elif spec.get('keyed') == TRUE:
            if not isinstance(value, dict) or not value:
                self.err('valency', where, f"`{k}` is a map whose keys are names")
                return
            vals = list(value.values())
        else:
            vals = [value]
        shapes = shapes_of(spec)
        for x in vals:
            whys = [self.why_not(s, x, spec, b) for s in shapes]
            if all(whys):
                rule = 'frame' if shapes == ['position'] else 'valency'
                said = whys[0] if len(whys) == 1 else '; '.join(f"not a {s}: {w}" for s, w in zip(shapes, whys))
                self.err(rule, where, f"`{k}`: {said}")

    # ------------------------------------------------------------------------------------------------ knowing
    def knowing(self, b):
        covered, blanket = set(), False
        for i, verb, r in b.items:
            if verb not in self.L.knowing:
                continue
            if 'of' in r:
                covered |= own_ids(r['of'], b.id)
            else:
                blanket = True
            at, where = r.get('at'), f"{b.id}[{i}] {verb}"
            # KNOWN IN ANOTHER GARDEN (v1 part 8): the act's `at` holds that garden's bean beside its moment there, and
            # after it each garden it came through, oldest first (V.5)
            gardens = [x for x in listed(at) if isinstance(x, str) and x in self.G.beans]
            for x in gardens:
                if self.G.beans[x].kind != 'garden':
                    self.err('knowing', where, f"`at` holds {x}, which is no `garden` bean: an act's `at` is its moment, "
                                               f"and the garden it was known in where that is another")
            moments = [x for x in listed(at) if x not in gardens]
            if len(moments) != 1 or len(set(gardens)) != len(gardens):
                self.err('knowing', where, f"`at: {at}` — a knowing act's `at` is one moment, and beside it the garden "
                                           f"it was known in, where that is another, then each garden it came through, "
                                           f"oldest first, each once")
                continue
            if moments[0] != 'now':
                try:
                    p = frame.read(moments[0], self.systems, self.G.zone)
                    ok = p.moment is not None and p.stated and p.end is None
                except frame.Refused:
                    ok = False
                if not ok:
                    self.err('knowing', where, f"`at: {at}` — the moment of a knowing act is the save's: write `now`, "
                                               f"and the save writes the moment in its place")
            elif gardens:
                self.err('knowing', where, f"`at: {at}` — an act known in another garden carries the moment it was known "
                                           f"at there, and is never `now` here")
        # A NEED MET BY A PERSON IS THEIR WORD (core 3.7, the next machinery's design, IV.1): known by their own `say`
        for i, verb, r in b.items:
            if verb != 'meet':
                continue
            acts = self._acts_of(b, i, r)
            for p in (x for x in self._beans_in(r.get('by'), b) if self._is_person(x)):
                if not any(v == 'say' and p in self._beans_in(rr.get('by'), b) for v, rr in acts):
                    self.err('knowing', f"{b.id}[{i}] meet", f"a need met by {p} is {p}'s word: known by {p}'s own `say` "
                                                             f"in this bean, whose `of` names it, never by another's act")
        if blanket:
            return
        for i, verb, r in b.items:
            if verb not in self.L.knowing and not (isinstance(r.get('id'), str) and r['id'] in covered):
                self.err('knowing', f"{b.id}[{i}] {verb}", "known by no act: say who said, read, made or derived it — "
                                                          "a knowing act in this bean whose `of` names it, or one with "
                                                          "no `of`, which covers the rest")

    # ------------------------------------------------------------------------------------------------ across beans
    def placeholder(self):
        for b in self.G.beans.values():
            for i, verb, r in b.items:
                d = (self.L.verbs.get(verb) or {}).get('default')
                if not d or any(r.get(k) != val for k, val in (d.get('when') or {}).items()):
                    continue
                same = []
                for role, how in (d.get('fill') or {}).items():
                    if role not in r:
                        same = []
                        break
                    got = self._derive(how, r, b)
                    same.append(got is not None and self.norm(r[role], b) == got)
                if not same or not all(same):
                    continue
                if d.get('alone') == TRUE and any(v2 == verb and j != i and self.norm(r2.get('of'), b) == self.norm(r.get('of'), b)
                                                  for j, v2, r2 in b.items):
                    continue
                if verb == 'bear' and self._shared_otherwise(r, b):
                    continue          # the payer alone, where its agreement would share it: no default, a word of its own
                self.err('placeholder', f"{b.id}[{i}] {verb}", f"says what the law derives already ({d.get('says')}): "
                                                               f"a default is never written")

    def _shared_otherwise(self, r, b):
        """Whether the payment a `bear` is `of` would be borne otherwise if it said nothing: in the shares of the agreement
        that holds it (core/shares.py) — so its payer bearing it alone is a word of its own, and no default."""
        from core import shares as dmshares
        of = r.get('of')
        if not isinstance(of, str):
            return False
        pb = self.G.beans.get(of.split('#', 1)[0]) if '#' in of else b
        pid = of.split('#', 1)[1] if '#' in of else of
        pay = next((x for _j, v, x in pb.items if v == 'pay' and isinstance(x, dict) and x.get('id') == pid), None) \
            if pb is not None else None
        return pay is not None and dmshares.of_payment(self.G, pb.id, pay, [])[1] == 'agreement'

    def _derive(self, how, r, b):
        if 'the' in how:
            hit = self.statement(r.get(how['the']), b)
            if hit is None:
                return None
            other, _j, _v, r2 = hit
            return self.norm(r2.get(how['take']), other) if how['take'] in r2 else None
        hits = [r2 for _j, v2, r2 in b.current if v2 == how['verb']
                and all(self.norm(r2.get(theirs), b) == self.norm(r.get(mine), b) for theirs, mine in how['match'].items())]
        return self.norm(hits[0].get(how['take']), b) if len(hits) == 1 and how['take'] in hits[0] else None

    def squares(self):
        """Rule `squares`, on two positions of a figure: those that cannot both stand, on one statement through one
        source, are refused (a reading once a statement's verb is a column a reading reads: parked, core 3.0). Of what
        holds now: what was obligatory until a day, and is forbidden after it, is no contradiction (core 4.30)."""
        ops = {}
        for b in self.G.beans.values():
            for i, verb, r in b.current:
                v = self.L.verbs.get(verb) or {}
                if v.get('figure'):
                    key = (self.norm(r.get('of'), b), self.norm(r.get('through'), b))
                    ops.setdefault(key, []).append((verb, f"{b.id}[{i}] {verb}"))
        for (of, through), vs in ops.items():
            for a, wa in vs:
                for c, wc in vs:
                    if (a, c) in self.L.incompatible and a < c:
                        self.err('squares', wa, f"{a} and {c} of {of} through {through} cannot both stand ({wc})")

    def responses(self):
        """Rule `squares`, on a disagreement (v1 part 12b: today's `answers` and `hearings`): one observer gives one
        verdict on one statement; a `rule` on statements is given once every speaker of them has responded. A response
        that finds a statement benign is of a `fail`, or of a `need` (of each failure of it until the day, core 4.12), and
        names the day it is looked at again: an `obligatory` of it whose clause falls due (core 4.3). A verdict ended is
        given no more, and leaves its observer free to give the next; who was heard before a ruling was heard (core 4.30)."""
        seen, heard = {}, {}
        reviews = {}                               # an `obligatory` whose clause falls due, by the statement it is of
        for b in self.G.beans.values():
            for _i, verb, r in b.current:
                c = r.get('clause')
                if verb == 'obligatory' and 'held' not in r and isinstance(c, dict) and \
                        (c.get('due') is not None or c.get('falls_due') is not None):
                    reviews.setdefault(self.norm(r.get('of'), b), True)
        for b in self.G.beans.values():
            for i, verb, r in b.items:
                if verb != 'respond' or 'held' in r:
                    continue
                over = dmparse.ended(r)
                if r.get('as') == 'benign' and not over:
                    for s in listed(r.get('of')):
                        hit = self.statement(s, b)
                        if hit and hit[2] not in ('fail', 'need'):
                            self.err('squares', f"{b.id}[{i}] respond", f"finds `{s}` benign, and it is a `{hit[2]}`: "
                                                                         f"benign is said of a failure, a `fail`, or of "
                                                                         f"a `need`, each failure of it")
                    if not (isinstance(r.get('id'), str) and reviews.get(self.norm(r['id'], b))):
                        self.err('squares', f"{b.id}[{i}] respond", "finds a failure benign and names no day it is looked "
                                                                     "at again: give the response an `id`, and write "
                                                                     "`obligatory: { of: <its id>, through: <who asks it>, "
                                                                     "clause: { due: <the day> } }`")
                for s in listed(r.get('of')):
                    hit = self.statement(s, b)
                    if not hit:
                        continue
                    key = (hit[0].id, hit[1])
                    for x in self._beans_in(r.get('by'), b):
                        heard.setdefault(key, set()).add(x)
                        if r.get('as') is None or over:
                            continue
                        if (x, key) in seen:
                            self.err('squares', f"{b.id}[{i}] respond", f"{x} gives a second verdict on `{s}` ({seen[(x, key)]} "
                                                                         f"gave one): one observer, one verdict on one "
                                                                         f"statement — withdraw one, or say it in words "
                                                                         f"(`through`, with no `as`)")
                        seen.setdefault((x, key), f"{b.id}[{i}]")
        for b in self.G.beans.values():
            for i, verb, r in b.items:
                if verb != 'rule' or 'held' in r:
                    continue
                for s in listed(r.get('of')):
                    hit = self.statement(s, b)
                    if not hit:
                        continue
                    hb, hi, hv, hr = hit
                    speakers = self._beans_in(hr.get('by'), hb) if hv in ('measure', 'respond') else []   # an observer
                    speakers = speakers or [x for v, rr in self._acts_of(hb, hi, hr) for x in self._beans_in(rr.get('by'), hb)]
                    missing = sorted(set(speakers) - heard.get((hb.id, hi), set()))
                    if missing:
                        self.err('squares', f"{b.id}[{i}] rule", f"rules on `{s}` before {', '.join(missing)} responded: "
                                                                 f"a ruling is given once every speaker of what it rules "
                                                                 f"on is heard — a `respond` of theirs to it")

    def covers(self):
        """Rule `form`, on a grant (v1 part 12b: today's `positions`, `over`, `audience.selection`, `reason`): what it
        is `to` is a being or a reading, and its `cover` names parts a bean has."""
        from core import lines
        form = self.L.forms.get('cover') or {}
        for b in self.G.beans.values():
            for i, verb, r in b.items:
                if verb != 'grant' or 'held' in r:
                    continue
                where = f"{b.id}[{i}] grant"
                for x in listed(r.get('to')):
                    hit = self.statement(x, b) if isinstance(x, str) and x not in self.G.beans and x != 'self' else None
                    if hit and hit[2] != 'reckon':
                        self.err('form', f"{where}.to", f"`{x}` is a `{hit[2]}`: a grant is to a being, or to every member "
                                                        f"of a reading (a `reckon` statement)")
                c = r.get('cover')
                if c is None:
                    continue
                for w, msg in lines.attrs_problems(f"{where}.cover", c, form):
                    self.err('form', w, msg)
                if not isinstance(c, dict):
                    continue
                if not c.get('parts') and not c.get('reason'):
                    self.err('form', f"{where}.cover", "says nothing: name the `parts` it opens, or that each use states "
                                                       "a `reason` — absent, a grant opens the whole of what it covers")
                for p in listed(c.get('parts')):
                    why = self.part_why(p)
                    if why:
                        self.err('form', f"{where}.cover.parts", why)

    def part_why(self, p):
        """'' when `p` names a part of a bean — a key of the header, `body`, a verb's statements, or a verb's statements
        narrowed by their `as` — else why not."""
        if not isinstance(p, str):
            return f"a part is named by a word, not a {type(p).__name__}"
        head, _, rest = p.partition('.')
        if head in HEADER[:-1] or head == 'body':
            return '' if not rest or head == 'details' else f"`{p}`: `{head}` has no parts but its own (`details.<key>` has)"
        v = self.L.verbs.get(head)
        if v is None:
            return f"`{p}` is no part of a bean: a key of its header ({', '.join(HEADER[:-1])}), `body`, a verb's " \
                   f"statements (`measure`), or a verb's narrowed by their `as` (`be.location`)"
        if not rest:
            return ''
        as_ = (v.get('roles') or {}).get('as') or {}
        return '' if as_.get('table') and not self.L.has(as_['table'], rest) else \
            f"`{p}`: `{rest}` is no `as` of `{head}`" + (f" ({self.L.has(as_['table'], rest)})" if as_.get('table') else
                                                     f" — `{head}` takes no `as` from a table, so it is named whole")

    def holds(self, rule, kind):
        """Why a being of `kind` cannot bear what `rule` (a `holds_for`) names — '' when it can, or when its kind says too
        little to tell. A nature is matched as written; a level is one of the kind's positions or reached from one through
        `made-of` alone (what a being is made of carries its categories up; what it is possible on, or a member of, does
        not), and `while: ensemble` only by a being made of that level in number, never by the level itself."""
        nat = self.nature(kind)
        if rule is None or nat is None:
            return ''
        if isinstance(rule, str):
            return '' if nat == rule else f"it holds for a {rule}, and a {kind} is a {nat}"
        if not isinstance(rule, dict) or not rule.get('level'):
            return ''
        if nat != 'body':
            return f"it holds for a body made of {rule['level']}, and a {kind} is a {nat}"
        mine = list(self.L.positions(kind).values())
        if not mine:
            return ''
        level = mine[0]                                     # its first position, in the ladder's order, names it
        made = set().union(*(self.L.below(p, ways=('made-of',)) for p in mine))
        if rule.get('while') == 'ensemble':
            return '' if rule['level'] in made else \
                f"it holds for what is made of {rule['level']} in number, and a {kind} ({level}) is not"
        return '' if rule['level'] in mine or rule['level'] in made else \
            f"it holds for {rule['level']} and what is made of it, and a {kind} ({level}) is neither"

    def classed_at(self, coding, kind):
        """Why a being of `kind` is not classed by `coding`, a code of a scheme that names the positions its codes
        classify (`at`): '' where its kind holds one of them, each compared on its own line, where its kind is a
        sayable kind the scheme names (core 4.22: a product as it is sold), or where the scheme names none."""
        scheme, _code = dmparse.split_coding(coding)
        row = (self.L.std.knowledge.schemes.get(scheme) if self.L.std and scheme else None) or {}
        at = [str(x) for x in listed(row.get('at'))]
        if not at or kind in at:
            return ''
        mine = self.L.positions(kind)
        if any(mine.get(self.L.level_line(p)) == p for p in at):
            return ''
        said = [p for p in at if (self.L.kinds.get(p) or {}).get('nature') == 'sayable']
        places = [p for p in at if p not in said]
        return f"{scheme}'s codes classify beings at {', '.join(places) or 'no position'}" + \
            (f" and beings of the kind {', '.join(said)}" if said else '') + f", and a {kind} holds " + \
            (', '.join(f"{ln} {lv}" for ln, lv in mine.items()) or 'no position on the ladder')

    def through_product(self):
        """What rule bearer reads a unit's class through (core 4.22): the products each unit embodies (`embody`), the
        product each refines (`refine`), and the code each product is classed by in each scheme (`classify`): each as it
        holds now, so a unit whose product changed is classed through the one it embodies, not the one it did (4.30)."""
        embodies, broader, classed = {}, {}, {}
        for b in self.G.beans.values():
            for _i, verb, r in b.current:
                if verb in ('embody', 'refine') and isinstance(r.get('by'), str) and isinstance(r.get('of'), str):
                    if verb == 'embody':
                        embodies.setdefault(self.norm(r['by'], b), []).append(self.norm(r['of'], b))
                    else:
                        broader.setdefault(self.norm(r['by'], b), self.norm(r['of'], b))
                elif verb == 'classify' and isinstance(r.get('of'), str) and isinstance(r.get('as'), str):
                    scheme, _code = dmparse.split_coding(r['as'])
                    if scheme:
                        classed.setdefault(self.norm(r['of'], b), {}).setdefault(scheme, r['as'])
        return embodies, broader, classed

    def classed_through(self, coding, unit, read):
        """Why `coding` is not said of `unit` (rule bearer, core 4.22): the unit embodies a product that a code of the
        same scheme classes, itself or a broader product it refines, so the unit's class is read through it."""
        embodies, broader, classed = read
        scheme, _code = dmparse.split_coding(coding)
        for p in embodies.get(unit, ()):
            q, seen = p, set()
            while q and q not in seen:
                seen.add(q)
                code = (classed.get(q) or {}).get(scheme)
                if code:
                    via = f", which refines {q}," if q != p else ''
                    return (f"{unit} embodies {p}{via} classed as {code}: what a unit is classed as by {scheme} is "
                            f"read through the product it embodies, and never said of it again")
                q = broader.get(q)
        return ''

    def refined(self):
        """Rule valency, of `refine` (core 4.22): a product refines one other at most, and no chain of them comes back
        to where it began, among what holds now (4.30)."""
        broader = {}
        for b in self.G.beans.values():
            for i, verb, r in b.current:
                if verb != 'refine' or not isinstance(r.get('by'), str) or not isinstance(r.get('of'), str):
                    continue
                by, of = self.norm(r['by'], b), self.norm(r['of'], b)
                if by in broader and broader[by][0] != of:
                    self.err('valency', f"{b.id}[{i}] refine",
                             f"{by} refines {broader[by][0]} already ({broader[by][1]}): a product refines one other "
                             f"at most, its narrower types refining it in turn")
                    continue
                broader.setdefault(by, (of, f"{b.id}[{i}]"))
        told = set()
        for start in broader:
            q, path = start, []
            while q in broader and q not in path:
                path.append(q)
                q = broader[q][0]
            if q == start and start not in told:
                told |= set(path)
                self.err('valency', f"{broader[start][1]} refine",
                         f"a chain of `refine` comes back to {start} ({' → '.join(path + [start])}): no product is "
                         f"a narrower type of itself")

    def concept_root(self, code, who):
        """'' unless `code` is a concept's (a scheme of the form `concept`, core 4.2) and what the garden draws of the
        being `who` is known not to fit its pattern's root (core/mechanics.py `contradicts`): then why. What is not
        drawn never refuses it: a classification stands as said."""
        scheme = code.partition(':')[0]
        K = self.L.std.knowledge if self.L.std else None
        if not K or (K.schemes.get(scheme) or {}).get('form') != 'concept' or code not in self.L.concepts():
            return ''
        d = self.L.garden_drawing(self.G)
        return self.L.matcher().contradicts(d, who, code) if isinstance(who, str) and who in d.nodes else ''

    def bearer(self):
        """Rule bearer: a quantity stated of a being is one its dimensions and its kind hold for; and a code of a scheme
        that names the positions its codes classify (`at`) is stated only of a being whose kind holds one of them. The kind
        is the one the statement names (`as`, a quantity of the law) or the one its value's unit is of. A foundation is the
        bearer of the dimension its property names (`weight` of mass), and is read as it always was where `as` names that
        property."""
        q = self.L.std.quantities if self.L.std else {}
        dims = {str(d.get('dimension')): d for d in (self.L.std.tables.get('dimensions') or []) if isinstance(d, dict)} \
            if self.L.std else {}
        given = {str(f['property']): f for f in self.L.foundations if f.get('property')}   # mass's bearer is weight's
        through = self.through_product()                    # a unit's class, read through its product (4.22)
        for b in self.G.beans.values():
            for i, verb, r in b.items:
                as_role = ((self.L.verbs.get(verb) or {}).get('roles') or {}).get('as') or {}
                if as_role.get('table') == 'knowledge' and isinstance(r.get('as'), str):
                    form = self.L.code_form(r['as'])
                    if form in ('property', 'value'):        # a scheme that says its codes are no classes (4.21)
                        self.err('bearer', f"{b.id}[{i}] {verb}",
                                 f"{r['as']} is a {form} (its scheme's form is `{form}`), and classes no being: "
                                 + ("a property is given a value by `measure` (`as`)" if form == 'property' else
                                    "a value is a statement's `result`, its `as` the property it is the value of"))
                        continue
                if 'of' not in r or isinstance(r.get('of'), (list, dict)) and not isinstance(r.get('of'), dict):
                    continue
                body = self.body_of(r['of'], b) if isinstance(r['of'], str) and '#' in r['of'] else None
                kind = self.kind_of(body or r['of'], b)         # what is measured of a feature its body can bear (4.32)
                if kind is None:
                    continue
                if as_role.get('table') == 'knowledge' and isinstance(r.get('as'), str):
                    why = self.classed_at(r['as'], kind) or self.concept_root(r['as'], self.norm(r['of'], b)) \
                        or (self.classed_through(r['as'], self.norm(r['of'], b), through)
                            if verb == 'classify' and not dmparse.ended(r) else '')
                    if why:
                        self.err('bearer', f"{b.id}[{i}] {verb}", f"{r['as']} is stated of {self.norm(r['of'], b)}: {why}")
                rules = []                                  # (what holds, why it is asked)
                for f in self.L.foundations:
                    if f.get('property') and r.get('as') == f['property']:
                        rules.append((f.get('holds_for'), f"{f['property']} (the foundation {f.get('foundation')})"))
                qname = r.get('as') if isinstance(r.get('as'), str) and r['as'] in q \
                    and as_role.get('table') == 'properties' else None
                if qname is None and isinstance(r.get('value'), dict) and r['value'].get('unit'):
                    u = str(r['value']['unit'])
                    qname = (self.L.unit(u) or {}).get('quantity')
                if qname in q:
                    row = q[qname]
                    rules.append((row.get('holds_for'), qname))
                    for d, power in (row.get('of') or {}).items():
                        if str(power) not in ('0', '') and str(d) in dims:
                            what = qname if d == qname else f"{qname} (made of {d})"
                            f = given.get(str(d)) if dims[str(d)].get('holds_for') is None else None
                            rules.append((f.get('holds_for'), f"{what}, the foundation {f.get('foundation')},") if f else
                                         (dims[str(d)].get('holds_for'), what))
                seen = set()
                for rule, what in rules:
                    why = self.holds(rule, kind)
                    if why and why not in seen:
                        seen.add(why)
                        self.err('bearer', f"{b.id}[{i}] {verb}", f"{what} is stated of {self.norm(r['of'], b)}: {why}")

    def names(self, also=()):
        """Rule `names`: a name's form and its scope, a name its namespace gives once naming one being — in the garden,
        or within the scope it is `at` (`once: at`, core 4.28) —, and nothing named within itself by one namespace: over
        git, and with `also`, the names a store gives beside it (bin/store.py), each (namespace, name — None where it is
        given for its scope alone —, the scope or None, the being it names, its place, where the union reads it). A name
        is in its form whenever it was given; the names compared are the ones that hold now: one ended is free to be
        given again (core 4.30)."""
        given, within, order = {}, {}, {bid: n for n, bid in enumerate(self.G.beans)}

        def give(ns, nm, scope, being, where, at):
            if nm is not None:
                given.setdefault((ns, nm, scope), []).append((being, where, at))
            if scope is not None and isinstance(being, str) and being != 'unknown':     # what it names is within its scope
                within.setdefault(ns, {}).setdefault(being, {}).setdefault(scope, (at, where))
        for b in self.G.beans.values():
            for i, verb, r in b.items:
                if verb != 'name':
                    continue
                why, bidi = self.name_form(r)
                scope_why = self.name_scope(r)
                for x in (why, scope_why):
                    if x:
                        self.err('names', f"{b.id}[{i}] name", x)
                if bidi or not isinstance(r.get('by'), str) or 'held' in r or dmparse.ended(r):
                    continue
                said = r['as'] if isinstance(r.get('as'), str) and r['as'] != 'unknown' else None   # else it names nobody
                place = (self.norm(r.get('of'), b), f"{b.id}[{i}] name", (0, order[b.id], i))
                if self.L.scoped(r['by']):
                    scope = self.norm(r.get('at'), b)        # one nobody said, or nobody names, is told from no other
                    if isinstance(scope, str) and scope != 'unknown':
                        give(r['by'], said, scope, *place)
                elif (self.L.namespaces.get(r['by']) or {}).get('once') == TRUE and said is not None:
                    give(r['by'], said, None, *place)
        for hit in also:
            give(*hit)
        for (ns, nm, scope), hits in given.items():
            beings = sorted({str(h[0]) for h in hits})
            if len(beings) > 1:               # TOLD AT THE LAST PLACE IT IS GIVEN, in the garden's order (Garden.read)
                self.err('names', max(hits, key=lambda h: h[2])[1], f"{ns} gives {nm!r}{f' at {scope}' if scope else ''} "
                                                                    f"once, and it names {', '.join(beings)}")
        for ns, up in within.items():
            told = set()
            for x in up:
                loop = [] if x in told else reach.way(x, x, lambda n: up.get(n, ()))
                if loop:                              # told from its first name, where the last of its names is given
                    told.update(loop)
                    k = loop.index(min(loop))
                    loop = loop[k:] + loop[:k + 1]
                    last = max(up[lo][hi] for lo, hi in zip(loop, loop[1:]))
                    self.err('names', last[1], f"{' → '.join(loop)}: {ns} names {loop[0]} within itself"
                                               f"{', through others' if len(loop) > 2 else ''}: a name's scope is never "
                                               f"within what it names")

    def name_scope(self, r):
        """Why the scope of one `name` statement is not what its namespace asks, or '' (core/law.py `scope_why`)."""
        return '' if 'held' in r else self.L.scope_why(r.get('by'), r.get('at'))

    def composed(self, being, namespace):
        """The names `namespace`, which gives them within a scope, gives `being` (a bean, or a feature of one), each read
        whole by following the scopes: a list of [(name, what it names, its scope)], the widest scope's first — a panel
        `P2` in the rack `R7` is [('R7', rack, floor), ('P2', panel, rack)] —, one for each way up. A scope the
        namespace gives no name ends the way. Read each time it is asked over the garden's beans, the names that hold
        now, and never stored."""
        if getattr(self, '_named_in', None) is None:
            self._named_in = {}
            for b in self.G.beans.values():
                for _i, verb, r in b.current:
                    if verb == 'name' and 'held' not in r and self.L.scoped(r.get('by')) and isinstance(r.get('as'), str) \
                            and 'unknown' not in (r['as'], r.get('of')):
                        self._named_in.setdefault((r['by'], self.norm(r.get('of'), b)), []).append(
                            (r['as'], self.norm(r.get('at'), b)))

        def ways(x, seen):
            out = []
            for nm, at in self._named_in.get((namespace, x), ()) if x not in seen else ():
                out += [up + [(nm, x, at)] for up in (ways(at, seen | {x}) or [[]])]
            return out
        return ways(being, frozenset())

    def name_form(self, r):
        """(why, bidi) of one `name` statement: why the name it gives is not in its namespace's form ('' where it is) — a
        bidi control in a name a namespace gives, which is an identifier; else its pattern, then the check a validator
        makes (`name_why`) — and whether it was a bidi control, which leaves the name given by nobody. The rule `names`
        asks it of a bean's statement, and a store of a row, at its put and at its check (bin/store.py)."""
        if 'held' in r or not isinstance(r.get('by'), str):
            return '', False
        if r['by'] in self.L.namespaces and dmparse.bidi_said(r.get('as')):
            return f"a name {r['by']} gives {dmparse.bidi_said(r['as'])}", True
        pat = (self.L.namespaces.get(r['by']) or {}).get('pattern') if r.get('as') != 'unknown' else None
        return (self.L.name_why(r['by'], r.get('as')) if pat and r['by'] not in ('garden-id', 'garden') else ''), False

    def layers(self):
        for b in self.G.beans.values():
            for i, verb, r in b.items:
                if verb != 'pass' or 'held' in r:
                    continue
                m = (r.get('from'), r.get('to'), r.get('through'), r.get('as'))
                ok, grant, rows = self.L.decide(*m)
                if not ok:
                    self.err('layers', f"{b.id}[{i}] pass", f"{m[0]} → {m[1]} through {m[2]}"
                                                            + (f" as {m[3]}" if m[3] else '')
                                                            + (f": {', '.join(rows)} {'refuses' if grant != 'ratified' else 'asks a party a garden row grants, and none does for'} it"
                                                               if rows else ": no row of the flow table holds it, so it is refused"))
        if self.L.standing:
            for p in self.G.files:
                hold = sorted({s['layer'] for s in self.L.standing for h in listed(s.get('holds')) if dmpass.matches(h, p)})
                if len(hold) > 1:
                    self.err('layers', p, f"a file stands in one layer, and this one in {', '.join(hold)}")

    # ------------------------------------------------------------------------------------------------ what today's gate held
    def _beans_in(self, x, b):
        """The beans a filler names, `self` read as its bean: one or a list."""
        return [b.id if v == 'self' else v for v in listed(x) if v == 'self' or (isinstance(v, str) and v in self.G.beans)]

    def _is_person(self, bid):
        """A being at reason: a person (the kind's rung)."""
        bean = self.G.beans.get(bid)
        return bool(bean) and self.L.at_rung(bean.kind, 'reason')

    def _acts_of(self, b, i, r):
        """The knowing acts that cover statement [i] of bean b: those whose `of` names its id, else those with no `of`."""
        sid = r.get('id') if isinstance(r.get('id'), str) else None
        named = [(v, rr) for _j, v, rr in b.items if v in self.L.knowing and sid is not None and sid in own_ids(rr.get('of'), b.id)]
        return named or [(v, rr) for _j, v, rr in b.items if v in self.L.knowing and 'of' not in rr]

    def _declined(self):
        """(bean, index) of every statement a `decline` names, while it holds: what was declined holds nothing."""
        out = set()
        for b in self.G.beans.values():
            for _i, verb, r in b.current:
                if verb == 'decline':
                    for x in listed(r.get('of')):
                        hit = self.statement(x, b)
                        if hit:
                            out.add((hit[0].id, hit[1]))
        return out

    def _related(self, a, c):
        """Whether one being is part of, or at, the other, through any number of steps."""
        up = self._part_at()
        step = lambda n: up.get(n, ())                   # noqa: E731
        return reach.reaches(a, c, step) or reach.reaches(c, a, step)

    def _part_at(self):
        """{being: the beings it is part of, or at}: one step of each `part` and `be … at`, read once per judge — the
        garden does not change while it is judged, and the room rule asks it of every pair it compares (it was built
        again for each pair, the whole garden walked each time). What is at a feature of a body (`panel#3`) is in that
        body's room, and read here as at it: a feature takes no room of its own (core 4.27). Where each is now: what was
        part of another, or at it, is so no more (core 4.30)."""
        if self._up is None:
            up = {}
            for b in self.G.beans.values():
                for _i, verb, r in b.current:
                    if (verb == 'part' and 'of' in r) or (verb == 'be' and 'at' in r):
                        on = self._beans_in(r.get('of') if verb == 'part' else r.get('at'), b)
                        if verb == 'be':
                            on += [y for y in (self.body_of(v, b) for v in listed(r.get('at'))) if y is not None]
                        for x in self._beans_in(r.get('by'), b):
                            up.setdefault(x, set()).update(on)
            self._up = up
        return self._up

    def _span(self, x, to_the_moment=False):
        """(lo, hi) in ms of a time position or an extent — a day is the whole day — or None. With `to_the_moment`, only
        an extent whose two ends are moments."""
        if not isinstance(x, str) or x in ('now', 'unknown'):
            return None
        try:
            p = frame.read(x, self.systems, self.G.zone)
        except frame.Refused:
            return None
        if to_the_moment and (p.moment is None or p.end is None or p.end.moment is None):
            return None
        return frame.span(p)

    def _codes(self, x):
        """The scheme of every code `<scheme>:<code>` a structure holds, as written."""
        if isinstance(x, dict):
            for v in x.values():
                yield from self._codes(v)
        elif isinstance(x, list):
            for v in x:
                yield from self._codes(v)
        elif isinstance(x, str) and ':' in x:
            yield x.split(':', 1)[0]

    def _marked(self):
        """The schemes marked special-category: the garden's own, as it declares them (knowledge reads them)."""
        try:
            return {k for k, r in self.L.std.knowledge.schemes.items()
                    if isinstance(r, dict) and r.get('sensitive') == 'special-category'}
        except Exception:
            return set()

    def derived(self, bid):
        """The sensitivity a bean derives, never stored: special-category where it holds a code of a scheme so marked,
        unsealed; personal where it is the bean of a person who is not the gardener, or concerns one."""
        b, marked = self.G.beans[bid], self._marked()
        if marked and any(s in marked for _i, _v, r in b.items if 'held' not in r for s in self._codes(r)) or \
                (marked and any(s in marked for s in self._codes(b.header.get('details')))):
            return 'special-category'
        g = self.G.gardener
        if (self._is_person(bid) and bid != g) or any(
                x != g and self._is_person(x) for _i, v, r in b.items if v == 'concern' for x in self._beans_in(r.get('of'), b)):
            return 'personal'
        return 'none'

    def sealed(self, b, where, r):
        """A sealed statement: its verb, a pointer, an id, and what it is held `while`; nothing of what it said."""
        extra = sorted(set(r) - SEALED)
        if extra:
            self.err('harm', where, f"is sealed, and holds {', '.join(extra)} beside it: a sealed statement keeps its verb "
                                    f"and carries only held, id, while, during, why and note — what it said is in the held store")
        if not (isinstance(r.get('held'), str) and HELD.match(r['held'])):
            self.err('harm', where, "`held` is `root:<root>/<32 lowercase hexadecimal digits>`, a key bin/held.py "
                                    "mints, which says nothing of what it holds")
        if not isinstance(r.get('id'), str):
            self.err('harm', where, "a sealed statement has an id, which the journal names when it is sealed or erased")
        if 'during' in r:
            self.window(where, r)
        w = r.get('while')
        if w is not None:
            if not (isinstance(w, str) and (w in self.L.conditions or self.statement(w, b) is not None)):
                self.err('form', where, f"`while: {w}` matches no condition and no statement")
        elif self.derived(b.id) != 'none':
            self.err('harm', where, "is held on nothing: the bean concerns a person who is not the gardener — write "
                                    "`while: <their agree, or the agreement's>`, the word it is held on")

    def text_and_gardener(self):
        """Text holds no control character; GARDEN.md names a gardener the garden holds, once it holds a bean."""
        for b in self.G.beans.values():
            try:
                found = dmparse.control_characters(b.raw, TEXT['holds_no'], TEXT['but'], TEXT['lines_in']) if b.raw else []
            except Exception:
                found = []
            for path, ch, _style, is_key in found:
                self.err('form', b.id, f"{'the key ' if is_key else ''}{path} holds U+{ord(ch):04X}: text holds no "
                                       f"control character but a tab, and a line feed only in a block scalar (`|`, `>`)")
        self.manifest()
        if not (self.G.beans and self.G.manifest):
            return
        g = self.G.manifest.get('gardener')
        if not g:
            self.err('form', 'GARDEN.md', "names no gardener: a garden is kept by someone — write their bean, and name it "
                                          "here, `gardener: <bean>`")
        elif not (isinstance(g, str) and g in self.G.beans and self.G.beans[g].kind in GARDENER_KINDS):
            self.err('form', 'GARDEN.md', f"`gardener: {g}` — the gardener is a person or an organisation this garden "
                                          f"holds a bean for")

    def manifest(self):
        """GARDEN.md holds the manifest's keys alone, each in its form (core.yaml `manifest`), and pins this law."""
        if self.G.manifest_unread:
            self.err('form', 'GARDEN.md', f"does not read ({self.G.manifest_unread}): the manifest says which garden this "
                                          f"is, whose, and which law it runs")
            return
        if not self.G.has_manifest:
            return
        M, forms = self.L.manifest, self.L.manifest_forms
        for k, v in self.G.manifest.items():
            row = M.get(k)
            if row is None:
                self.err('form', 'GARDEN.md', f"`{k}` is no key of the manifest, whose keys are {', '.join(M)} — a "
                                              f"standing note for readers belongs in its body")
                continue
            form = row.get('form')
            if form in forms:
                if not (isinstance(v, str) and dmparse.law_match(forms[form]['pattern'], v)):
                    self.err('form', 'GARDEN.md', f"`{k}: {v}` — {forms[form].get('says')}")
            elif form == 'pin':
                want = f"core@{self.L.version}"
                if v != want:
                    self.err('form', 'GARDEN.md', f"`{k}: {v}` — a garden of statements runs this law, `{want}`: the pin "
                                                  f"moves with the law, a RULE-CHANGE (bin/dmupgrade.py moves it)")
            elif form == 'text' and not isinstance(v, str):
                self.err('form', 'GARDEN.md', f"`{k}` is text")
            elif form == 'texts' and not (isinstance(v, str) or (isinstance(v, dict) and v and all(
                    isinstance(x, str) for x in v.values()))):
                self.err('form', 'GARDEN.md', f"`{k}` is text, or texts each under a name of its own")
        for k, row in M.items():
            if row.get('required') == 'true' and k not in self.G.manifest:
                self.err('form', 'GARDEN.md', f"`{k}:` is missing — the manifest requires it: {row.get('meaning')}")

    def gardens(self):
        """A garden's id names another garden; a name qualified to cross names a garden this one knows."""
        known = {self.G.gid} if self.G.gid else set()
        for b in self.G.beans.values():
            for i, verb, r in b.items:
                a = r.get('as')
                if verb != 'name' or r.get('by') != 'garden-id' or 'held' in r or a == 'unknown':
                    continue
                if not (isinstance(a, str) and GARDEN_ID.match(a)):
                    self.err('names', f"{b.id}[{i}] name", f"{a!r}: a garden's id is the first twelve hexadecimal digits "
                                                          f"of the root of its history, as `python3 bin/propose.py id` "
                                                          f"prints it")
                elif a == self.G.gid:
                    self.err('names', f"{b.id}[{i}] name", f"{a} is this garden's own id: a `garden` bean records another "
                                                          f"garden, and this one's id is read from its git. A rehearsal "
                                                          f"is grown, never cloned, and has an id of its own")
                else:
                    known.add(a)
        for b in self.G.beans.values():
            for i, verb, r in b.items:
                a = r.get('as')
                if verb != 'name' or r.get('by') != 'garden' or 'held' in r or a == 'unknown':
                    continue
                m = QUALIFIED.match(a) if isinstance(a, str) else None
                if not m:
                    self.err('names', f"{b.id}[{i}] name", f"{a!r}: a name a garden gave, qualified to cross, is "
                                                          f"`<garden_id>/<kind>:<name>` — an identifier someone else "
                                                          f"assigned is never qualified: write it by the namespace that "
                                                          f"assigned it")
                elif m.group(2) not in self.L.kinds:
                    self.err('names', f"{b.id}[{i}] name", f"`{m.group(2)}` is no kind of the law")
                elif m.group(1) not in known:
                    self.err('names', f"{b.id}[{i}] name", f"{m.group(1)} is no garden this one knows: record it first, "
                                                          f"a `garden` bean named by its id (`name: {{ by: garden-id }}`)")

    def grants(self):
        """A grant to ratify is the gardener's own act: on the gardener's bean, by the gardener, said by the gardener."""
        g = self.G.gardener
        for b in self.G.beans.values():
            for i, verb, r in b.items:
                if verb != 'grant' or r.get('as') != 'ratify' or 'held' in r:
                    continue
                said = any(v == 'say' and self._beans_in(rr.get('by'), b) == [g] for v, rr in self._acts_of(b, i, r))
                if not (g and b.id == g and self._beans_in(r.get('by'), b) == [g] and said):
                    self.err('ratify', f"{b.id}[{i}] grant", "a grant to ratify is the gardener's own act: on the "
                                                             "gardener's bean, `by` the gardener (`self` there), said by "
                                                             "the gardener")

    def consent(self):
        """Another person is kept by name only on their own word: one they gave, and one that has ended still keeps their name
        here, until they are written under an opaque id — that every word of theirs has ended is told, and never refused
        (the expectation `consent-holds`, core 4.31) —, but an offer that holds now is judged by what they forbid now."""
        g, declined, agreed, kept = self.G.gardener, self._declined(), set(), set()
        for b in self.G.beans.values():
            for i, verb, r in b.items:
                if 'held' in r:
                    continue
                if verb == 'agree' and (b.id, i) not in declined:
                    agreed.update(self._beans_in(r.get('by'), b))
                if verb == 'own' and any(self.G.beans[x].kind == 'garden' for x in self._beans_in(r.get('of'), b)):
                    kept.update(self._beans_in(r.get('by'), b))
        for bid, bean in sorted(self.G.beans.items()):
            if not self._is_person(bid) or bid == g or bid in agreed or bid in kept:
                continue
            if bean.header.get('title') == bid and self.L.fits({'type': 'opaque_id'}, bid):
                continue
            self.err('consent', bid, "names a person who is not the gardener, and no word of theirs is recorded: an "
                                     "`agree` of theirs to an agreement this garden holds, or the garden they keep, met "
                                     "here (a `garden` bean they `own`) — or write them under an opaque id, as `python3 "
                                     "bin/held.py person` mints one, their name held off git")
        self.declining_and_acting_for()
        for b in sorted(self.G.beans.values(), key=lambda x: x.id):
            for i, verb, r in b.current:
                if verb == 'propose' and 'held' not in r:
                    for bean, person, garden, agreement in self.barred(self._beans_in(r.get('of'), b),
                                                                       self._beans_in(r.get('to'), b)):
                        self.err('consent', f"{b.id}[{i}] propose", f"offers {bean} to {garden}, a garden {person}'s "
                                                                    f"consent forbids ({agreement}): what is {person}'s, "
                                                                    f"or concerns them, does not reach it")

    def reach(self):
        """CONSENT'S SCOPE BETWEEN GARDENS (V.3): ({person: {garden: agreement}}, {bean: {person}}) — the gardens each
        person's consent forbids their facts to reach: a `forbidden` of an agreement they agree to (not declined), in
        force, whose clause names `gardens`, for each party that is a person and not the gardener; and the persons each
        bean concerns (`concern`)."""
        if getattr(self, '_reach', None) is None:
            g, declined, barred, concerns = self.G.gardener, self._declined(), {}, {}
            for b in sorted(self.G.beans.values(), key=lambda x: x.id):
                parties = [x for i, v, r in b.items if v == 'agree' and 'held' not in r and (b.id, i) not in declined
                           for x in self._beans_in(r.get('by'), b) if x != g and self._is_person(x)]
                for _i, v, r in b.items:
                    if 'held' in r:
                        continue
                    c = r.get('clause')
                    if v == 'forbidden' and not dmparse.ended(r) and parties and isinstance(c, dict) and c.get('gardens') is not None \
                            and str(c.get('state') or 'in-force') == 'in-force':
                        for garden in self._beans_in(c['gardens'], b):
                            for p in parties:
                                barred.setdefault(p, {}).setdefault(garden, b.id)
                    if v == 'concern':
                        for p in self._beans_in(r.get('of'), b):
                            concerns.setdefault(b.id, set()).add(p)
            self._reach = (barred, concerns)
        return self._reach

    def barred(self, offered, to):
        """[(bean, person, garden, agreement)]: each bean of `offered` that is a person's, or concerns them, offered to a
        garden of `to` their consent forbids (`reach`) — what a `propose` may not offer, and bin/propose.py may not make."""
        barred, concerns = self.reach()
        out = []
        for bean in offered:
            for p in sorted(({bean} if bean in barred else set()) | concerns.get(bean, set())):
                out += [(bean, p, garden, barred[p][garden]) for garden in to if garden in barred.get(p, {})]
        return out

    def declining_and_acting_for(self):
        """A `decline` is the own no of the one a statement offered names (an `agree`, a booking); one who `represent`s another acts for someone
        else, and in an agreement for a party of it (v1 part 12b: today's `declined` and `acting_for`)."""
        for b in self.G.beans.values():
            parties = {x for _i, v, r in b.items if v == 'agree' and 'held' not in r for x in self._beans_in(r.get('by'), b)}
            for i, verb, r in b.items:
                if 'held' in r:
                    continue
                where = f"{b.id}[{i}] {verb}"
                if verb == 'decline':
                    hit = self.statement(r.get('of'), b) if isinstance(r.get('of'), str) else None
                    if hit is None:
                        continue                                    # what names no statement is valency's to refuse
                    offered = set(self._beans_in(hit[3].get('by'), hit[0]))
                    stray = [x for x in self._beans_in(r.get('by'), b) if x not in offered]
                    if stray:
                        self.err('consent', where, f"{', '.join(stray)} declines what was offered to "
                                                   f"{', '.join(sorted(offered)) or 'nobody named'}: a decline is the "
                                                   f"word of the one the statement it declines names (its `by`: the "
                                                   f"party of an `agree`, the one a booking would hold), of nobody else")
                elif verb == 'represent':
                    by, of = self._beans_in(r.get('by'), b), self._beans_in(r.get('of'), b)
                    if set(by) & set(of):
                        self.err('consent', where, f"{', '.join(sorted(set(by) & set(of)))} represents itself: one who "
                                                   f"acts for another binds someone else, never only itself")
                    elif b.kind == 'contract' and parties and any(x not in parties for x in of):
                        self.err('consent', where, f"acts for {', '.join(x for x in of if x not in parties)}, no party "
                                                   f"to this agreement ({', '.join(sorted(parties))}): in an agreement, "
                                                   f"one acts for a party of it, whom an `agree` names")

    def harm(self):
        """Special-category material only sealed; a sensitivity lowered only on a person's own word."""
        marked = self._marked()
        for b in self.G.beans.values():
            for i, verb, r in b.items:
                if verb == 'name' and 'held' not in r and isinstance(r.get('by'), str) and r.get('as') != 'unknown' \
                        and (self.L.namespaces.get(r['by']) or {}).get('kept') == 'held':
                    self.err('harm', f"{b.id}[{i}] name", f"a name {r['by']} gives is a government number, kept only in "
                                                          f"the held store and never in git: seal the statement before the "
                                                          f"commit that would carry it (`python3 bin/held.py put {b.id} "
                                                          f"<statement id>`) — a value committed is in every clone for good")
                if marked and 'held' not in r and any(s in marked for s in self._codes(r)):
                    self.err('harm', f"{b.id}[{i}] {verb}", "holds a code of a scheme marked special-category, "
                                                            "unsealed: seal it before the commit that would carry it — "
                                                            "a value committed is in every clone for good")
                if verb != 'rate' or 'held' in r or r.get('as') not in LEVELS:
                    continue
                for t in self._beans_in(r.get('of'), b):
                    lv = self.derived(t)
                    by_person = any(v == 'say' and self._beans_in(rr.get('by'), b)
                                    and all(self._is_person(x) for x in self._beans_in(rr.get('by'), b))
                                    for v, rr in self._acts_of(b, i, r))
                    if LEVELS.index(r['as']) < LEVELS.index(lv) and not by_person:
                        self.err('harm', f"{b.id}[{i}] rate", f"rates {t} {r['as']}, below the {lv} it derives: "
                                                              f"lowering is a person's own word, said by a person "
                                                              f"(class E), never derived")
            if marked and any(s in marked for s in self._codes(b.header.get('details'))):
                self.err('harm', f"{b.id} details", "holds a code of a scheme marked special-category, unsealed: what "
                                                    "fits no verb yet is sealed as a statement is")

    def at_point(self, p):
        """Whether a position covers a point, by its system's `covers` — one spot, where two bodies are in one room — or
        an area — a region, a cell, a line, which holds many. A system that says nothing is read as it was before it
        could say: a point."""
        return frame.covers_point(p, self.systems)

    def room(self):
        """Two bodies in one room — at one position that names a point, a sayable taking no room — two listeners at one
        port, one being in two places in one hour; and what a garden declares exclusive. Each of what holds now: a place
        left, a port given up and an attendance ended take nothing (core 4.30)."""
        declined = self._declined()

        def once(seen, key, w, where, says):
            o = seen.get(key)
            if o and o[0] != w and not self._related(o[0], w):
                self.err('room', where, says(o))
            else:
                seen.setdefault(key, (w, where))
        rooms, ports = {}, {}
        for b in self.G.beans.values():
            for i, verb, r in b.current:
                if 'held' in r or verb not in ('be', 'serve'):
                    continue
                where, at = f"{b.id}[{i}] {verb}", []
                for x in listed(r.get('at')):
                    if isinstance(x, str) and x not in self.G.beans and x not in ('self', 'now', 'unknown'):
                        try:
                            at.append(frame.read(x, self.systems, self.G.zone))
                        except frame.Refused:
                            pass
                places = [p for p in at if p.day is None and p.moment is None]
                for w in self._beans_in(r.get('by'), b):
                    if verb == 'be' and r.get('as') == 'location' and self.nature(self.G.beans[w].kind) == 'body':
                        for p in (p for p in places if self.at_point(p)):   # an area holds many
                            once(rooms, (p.system, p.text), w, where,
                                 lambda o, p=p, w=w: f"{w} is at {p.text}, where {o[0]} is ({o[1]}): two beings are not "
                                                     f"in one room at once — one of them has moved, or one is part of, "
                                                     f"or at, the other")
                    if verb == 'serve':
                        for a in [p for p in places if p.system not in PORTS]:
                            for q in [p for p in places if p.system in PORTS]:
                                once(ports, (a.system, a.text, q.system, q.text), w, where,
                                     lambda o, a=a, q=q, w=w: f"{w} listens at {a.text} {q.system} {q.text}, where "
                                                              f"{o[0]} listens ({o[1]}): one port on one address is one "
                                                              f"listener's at a time")
        hours = {}
        for b in self.G.beans.values():
            for i, verb, r in b.current:
                if verb != 'attend' or 'held' in r or (b.id, i) in declined:
                    continue
                if r.get('transparency') == 'transparent':   # kept in view, its hours free: it takes no one's time
                    continue
                sp = self._span(r.get('at'), True)
                for t in self._beans_in(r.get('of'), b) if sp is None else []:
                    sp = next((s for _j, v2, r2 in self.G.beans[t].current if v2 == 'be' and 'held' not in r2
                               for x in listed(r2.get('at')) for s in [self._span(x, True)] if s), None) or sp
                if sp:
                    for w in self._beans_in(r.get('by'), b):
                        hours.setdefault(w, []).append((sp, f"{b.id}[{i}] attend", tuple(self._beans_in(r.get('of'), b))))
        self._overlaps(hours, lambda w, w1, w2: f"{w} attends this and what {w1} attends, and their times overlap: a "
                                                f"happening takes the time of those present, and nobody spends one hour "
                                                f"twice", distinct=True)
        for x in self.L.exclusive:
            held = {}
            for b in self.G.beans.values():
                for i, verb, r in b.current:
                    if verb != x.get('verb') or 'held' in r or (b.id, i) in declined:
                        continue
                    if r.get('transparency') == 'transparent':   # kept in view, holding no one: as above
                        continue
                    sp = self._span(r.get('at'))
                    for w in self._beans_in(r.get('by'), b) if sp else []:
                        held.setdefault(w, []).append((sp, f"{b.id}[{i}] {verb}", ()))
            self._overlaps(held, lambda w, w1, w2, v=x.get('verb'): f"{w} is held twice over overlapping times, here "
                                                                      f"and at {w1}: `{v}` is exclusive in this garden "
                                                                      f"(VOCAB.md `exclusive`) — one being, once")

    def _overlaps(self, spans, says, distinct=False):
        for w, lst in sorted(spans.items()):
            lst.sort(key=lambda e: e[0])
            for j in range(len(lst)):
                for k in range(j + 1, len(lst)):
                    (l1, h1), w1, o1 = lst[j]
                    (l2, h2), w2, o2 = lst[k]
                    if l2 < h1 and l1 < h2 and not (distinct and o1 == o2):
                        self.err('room', w2, says(w, w1, w2))

    def vacancy(self):
        """Each row a garden adds is used, or says why it is vacant: a row of a table by a reason of the law's own vacancies
        (core/law/vacancies.yaml) and the words beside it (core 4.29), a row of any other key in words. A row said vacant
        that something uses stands: that a vacancy is taken is evidence, never a refusal."""
        leaves, units, kinds, verbs, spaces = set(), set(), set(), set(), set()

        def walk(x):
            if isinstance(x, dict):
                if set(x) == {'count', 'unit'}:
                    units.add(x['unit'])
                if isinstance(x.get('someone'), str):
                    kinds.add(x['someone'])
                for v in x.values():
                    walk(v)
            elif isinstance(x, list):
                for v in x:
                    walk(v)
            elif isinstance(x, str):
                leaves.add(x)
        for b in self.G.beans.values():
            kinds.add(b.kind)
            walk(b.header.get('details'))             # what fits no verb yet uses a row as well
            for _i, verb, r in b.items:
                verbs.add(verb)
                walk(r)
                if verb == 'name' and isinstance(r.get('by'), str):
                    spaces.add(r['by'])
        levels = {p for k in self.L.kinds for p in self.L.positions(k).values()} | {s.get('at') for row in self.L.levels.values()
                                                                         for s in listed(row.get('stands'))
                                                                         if isinstance(s, dict)} | leaves
        used = {'kinds': kinds, 'levels': levels, 'verbs': verbs | {x.get('verb') for x in self.L.exclusive},
                'namespaces': spaces, 'units': units}
        reasons = self.L.vacancy_reasons
        for key, name, row in self.L.garden_rows:
            if key == 'tables' and 'vacant' in row:
                if row['vacant'] not in reasons:
                    self.err('vacancy', f"VOCAB.md {key}", f"`{name}` is said vacant for {row['vacant']!r}, which is no reason "
                                                           f"of a vacancy: `vacant` is one of {', '.join(reasons)} "
                                                           f"(core/law/vacancies.yaml), and the words go in `why`")
                elif not isinstance(row.get('why'), str) or not row['why'].strip():
                    self.err('vacancy', f"VOCAB.md {key}", f"`{name}` is said vacant ({row['vacant']}), and no words say "
                                                           f"why: `why: \"<words>\"` beside it")
                continue
            if row.get('vacant'):
                continue
            if key == 'crosswalks':                   # a crosswalk is used where a bean of its kind is (a record to read),
                st = row.get('statements')            # or a statement of its verb, where its records are statements
                if isinstance(st, dict) and st.get('verb') not in verbs:
                    self.err('vacancy', f"VOCAB.md {key}", f"`{name}` is a crosswalk this garden added, and no statement "
                                                           f"is of its verb ({st.get('verb')}): add it with the first, or "
                                                           f"say why it is vacant (`vacant: <why>`)")
                elif not isinstance(st, dict) and row.get('kind') not in kinds:
                    self.err('vacancy', f"VOCAB.md {key}", f"`{name}` is a crosswalk this garden added, and no bean is "
                                                           f"of its kind ({row.get('kind')}): add it with the first, or "
                                                           f"say why it is vacant (`vacant: <why>`)")
                continue
            hit = name.split(':', 1)[1] in leaves if key == 'tables' else name in used[key] or \
                (key == 'units' and (row.get('name') in leaves or name in leaves))     # a unit, by its code or its name
            if not hit:
                said = '`vacant: <why>`' if key != 'tables' else \
                    f"`{{ row: {name.split(':', 1)[1]}, vacant: <reason>, why: \"<words>\" }}`, the reason one of " \
                    f"{', '.join(reasons)}"
                self.err('vacancy', f"VOCAB.md {key}", f"`{name}` is a row this garden added, and nothing uses it: use "
                                                       f"it in the commit that adds it, or say why it is vacant ({said})")

    def run(self):
        if self.G.zone is not None and self.G.zone not in self.L.std.zones:
            self.err('frame', 'GARDEN.md', f"`zone: {self.G.zone}` is no zone of the IANA time zone database "
                                           f"(seed/knowledge/time-zones.tsv): `Region/City`")
        for b in self.G.beans.values():
            self.bean(b)
        self.placeholder()
        self.readings()          # order, life, necessity: each its reading in the law, told where its code told it first
        self.squares()
        self.responses()
        self.covers()
        self.bearer()
        self.refined()
        self.names()
        self.layers()
        self.text_and_gardener()
        self.gardens()
        self.grants()
        self.consent()
        self.harm()
        self.room()
        self.vacancy()
        self.line()
        self.measured()
        self.profile()
        return self.out

    # ------------------------------------------------------------------------------------------------ profile
    def profile(self):
        """Rule `profile`: what a profile gives is used only where the garden takes it, and its forms hold their form
        (core/profiles.py, v1 part 11)."""
        from core import profiles
        for b in self.G.beans.values():
            if not b.unread:
                for where, msg in profiles.problems(self, b):
                    self.err('profile', where, msg)
        for where, msg in profiles.charts(self):
            self.err('profile', where, msg)

    # ------------------------------------------------------------------------------------------------ measured
    def measured(self):
        """Rule `measured`: a clause's form, a placement's, and what is placed as room in a host against what it holds
        (core/measures.py)."""
        from core import measures
        for b in self.G.beans.values():
            if not b.unread:
                for where, msg in measures.problems(self, b):
                    self.err('measured', where, msg)
        for where, msg in measures.capacity(self):
            self.err('measured', where, msg)
        for where, msg in measures.marks_held(self):
            self.err('measured', where, msg)

    # ------------------------------------------------------------------------------------------------ line
    def line(self):
        """Rule `line`: a series, a walk, a course, a reading and a pin hold their forms (core/lines.py)."""
        from core import lines
        for b in self.G.beans.values():
            if not b.unread:
                for where, msg in lines.problems(self, b):
                    self.err('line', where, msg)

