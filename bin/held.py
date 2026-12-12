#!/usr/bin/env python3
"""held — what a garden keeps OFF git: the held layer (24.0; N30, F2, F13, S6).

    python3 bin/held.py put <bean> <term> <key|index> [--root <name>] [--basis <bean>] [--until <date>]
    python3 bin/held.py put <bean> <statement id> [--root <name>] [--basis <statement>] [--until <date>]  # the core
    python3 bin/held.py person [--root <name>] [--basis <bean>] <field>=<value> ...   # name=…, phone=…, email=…
    python3 bin/held.py resolve <pointer> [--host <bean>]
    python3 bin/held.py erase <person>
    python3 bin/held.py check
    python3 bin/held.py due [--days N]
    python3 bin/held.py new --staged        # the pointers the index adds that do not resolve here; the hook asks it
                                            # through bin/check.py --staged --held, in the gate's process

A SEALED ENTRY is `{held: root:<name>/<32 hex>, basis?, until?}` in place of an entry's attributes (`held_form`). What
it held is a file `<store>/<32 hex>.yaml` holding `{bean, term, key, entry, about}`, where `<store>` is what THIS host's
`roots` entry `<name>` resolves to — a root that says what it `keeps`. The key is minted at random and says nothing.

GIT KEEPS ONLY THE POINTER: no hash, no name, no count. The gate never reads a store — a gate that fails on one
machine and passes on another is a gate people disable — so a store is checked where it is: here, by `check`, and
by the pre-commit hook on every commit (`new --staged`, through bin/check.py `--held`), which runs on the host
whose stores these are.

ERASURE deletes every file the subject is in and writes the key to `<store>/ERASED`, which names no one: a pointer
to it then resolves to `Erased`, and one this host cannot reach to `NotHere`. Neither is an error of the bean.

A PERSON who is not the gardener and has not consented to be kept by name is written as `person` mints one: the id
`p-<8 hex>`, the title the id, one anchor `person:<id>`; the name and the ways to reach them held off git.

A STORE IS PLAIN TEXT, AND ITS FILES ARE ITS PROTECTION. A record is YAML as written, not encrypted: what keeps it
is the host — whose disk it is on, who can log in, the file's mode (a record is written its owner's alone to read,
0600), and the store's own `backup`. A root that `keeps` special-category material and is readable from a remote party
is warned by the gate; `check` warns of a record here that others may read. A store that needs more — an encrypted
volume, a vault — is one a root points at, and this tool reads and writes files in it as it finds them.

IN A GARDEN OF THE CORE (v1 part 8) what is sealed is a STATEMENT, named by its id: it keeps its verb and its id, and
holds `held`, the pointer, and `while`, the word it is held on (`--basis`: their agree, `<bean>#<id>`), in place of its
roles (rule harm). Its record is `{bean, term: statements, key: <its id>, verb, entry: <its roles>, about, until?}`: the
day by which it is to be erased is the store's, read by `due` and `check` on the host that keeps it, since a sealed
statement says nothing of what it held. A person minted opaque is a bean of statements. A host's stores are its `roots`
that say what they `keep`, which `details` keeps (bin/garden.py `terms`).

`put` and `erase` print the one journal line F13 asks for (`- held: <bean> <key> added|erased`): give it to
bin/save.py's `--body`, and say no more of what was held.
"""
import os, re, secrets, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import parse as dmparse   # noqa: E402 — the one reader of a front matter
import garden as dmgarden  # noqa: E402 — the one garden model: where its documents are
import importlib
dmpass = importlib.import_module('pass')    # noqa: E402 — sensitivity, and the gardener
import where as dmwhere   # noqa: E402 — this host, and what a root means on it
import yaml      # noqa: E402

# The rows of the flow law this tool checks, and the fixture that shows it (`bin/pass.py --flows` computes the guard).
GUARDS = {
    'sealed': {'checks': "every pointer a commit adds resolves in a store this host holds",
               'proof': 'test/held.py', 'label': "...and so does a plain `git commit` of the same"},
}

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
POINTER = re.compile(r'^root:([a-z0-9][a-z0-9-]*)/([0-9a-f]{32})$')


class NotHere(Exception):
    """No root on this host resolves the pointer: this host does not hold it."""


class Erased(Exception):
    """The material was erased for its subject; the pointer stays and says only that."""


def _host(root, host=None, beans=None):
    if dmpass.runs_core(root):
        beans = _terms(root)                # a host and its roots, as `details` keeps them (bin/garden.py `terms`)
    beans = dmpass.beans_here(root) if beans is None else beans
    if host:
        return host, beans.get(host)
    return dmwhere.this_host(beans)


def stores(root=ROOT, host=None, beans=None):
    """{root name: (path, row)} of every root this host declares a store (`keeps`)."""
    _hid, hfm = _host(root, host, beans)
    out = {}
    for name, row in (dmwhere.roots_of(hfm) or {}).items():
        if isinstance(row, dict) and row.get('keeps'):
            path, _o, _why = dmwhere.on_host('root:' + name, {name: row})
            if path:
                out[name] = (path, row)
    return out


def _file(pointer, root, host, beans=None):
    m = POINTER.match(str(pointer))
    if not m:
        raise ValueError(f"{pointer!r} is not a held pointer — `root:<name>/<32 hex>`")
    st = stores(root, host, beans).get(m.group(1))
    if not st:
        raise NotHere(f"this host declares no store `{m.group(1)}` — it does not hold {pointer}")
    return st[0], m.group(2)


def _erased(path):
    try:
        with open(os.path.join(path, 'ERASED'), encoding='utf-8') as fh:
            return {l.strip() for l in fh}
    except OSError:
        return set()


def resolve(pointer, *, root=ROOT, host=None, beans=None):
    """What a pointer holds, `{bean, term, key, entry, about}` — or raises NotHere, or Erased."""
    path, key = _file(pointer, root, host, beans)
    f = os.path.join(path, key + '.yaml')
    if not os.path.isfile(f):
        if key in _erased(path):
            raise Erased(f"{pointer} was erased for its subject")
        raise NotHere(f"{pointer}: the store `{pointer[5:].split('/')[0]}` is here and does not hold it")
    with open(f, encoding='utf-8') as fh:
        return yaml.safe_load(fh)


def unsealed(fm, *, root=ROOT, beans=None):
    """A copy of a front matter with each sealed entry THIS HOST holds read back under its own key, for a reading made
    here (bin/reckon.py): what a reading reads it never writes back, so the material stays off git. An entry held
    elsewhere, or erased, stays its pointer, and a reading of it finds nothing: not known, never an error."""
    out = None
    for t, label, e in list(_pointers(fm)):
        try:
            rec = resolve(e['held'], root=root, beans=beans)
        except (NotHere, Erased, ValueError, OSError):
            continue
        if t == 'statements':                   # a sealed statement read back as it was said (v1 part 8)
            if isinstance(rec, dict) and f"{rec.get('verb')}#{rec.get('key')}" == label:
                out = out or dict(fm, statements=list(fm['statements']))
                out['statements'] = [({rec['verb']: dict(rec.get('entry') or {}, id=rec['key'], **_window(e))}
                                      if isinstance(x, dict) and x.get(rec['verb']) is e else x) for x in out['statements']]
            continue
        if not isinstance(rec, dict) or rec.get('term') != t:
            continue
        out = out or {k: (dict(v) if isinstance(v, dict) else list(v) if isinstance(v, list) else v) for k, v in fm.items()}
        node = out[t]
        if isinstance(node, dict):
            out[t] = {(rec.get('key', k) if k == label else k): (rec.get('entry') if k == label else v)
                      for k, v in node.items()}
        else:
            node[label] = rec.get('entry')
    return out or fm


BODY_HELD = re.compile(r'`(root:[a-z0-9][a-z0-9-]*/[0-9a-f]{32})`(?: on ([A-Za-z0-9][A-Za-z0-9_.-]*(?:#[A-Za-z0-9_.-]+)?))?')


def records(path, *, root=ROOT, host=None, beans=None):
    """[{part, pointer, basis, record, here}] — each RECORD held off git a bean points to: one its body names
    (`Held: `<pointer>` on <basis>.`, what `person` writes; part `body`), and one a `details` entry holds
    (`details.<label>: { held: <pointer>, basis? }`; part `details.<label>`). `record` is what this host's store holds
    for it — None where another host keeps it, or it was erased (`here` says which: True, False, or 'erased'). A sealed
    statement is no record of this kind: its value is the statement's (`unsealed`)."""
    with open(path, encoding='utf-8') as fh:
        text = fh.read()
    head, body = dmparse.split_front_matter(text)       # the one reader of a front matter
    fm = (dmparse.loads(head) or {}) if head is not None else {}
    found = [('body', p, (b or '').rstrip('.') or None) for p, b in dict.fromkeys(BODY_HELD.findall(body or ''))]
    details = fm.get('details') if isinstance(fm, dict) else None
    for label, e in (details.items() if isinstance(details, dict) else ()):
        if isinstance(e, dict) and isinstance(e.get('held'), str):
            basis = e.get('basis')
            basis = basis.get('bean') if isinstance(basis, dict) else basis
            found.append((f"details.{label}", e['held'], basis if isinstance(basis, str) else None))
    out = []
    for part, pointer, basis in found:
        try:
            rec, here = resolve(pointer, root=root, host=host, beans=beans), True
        except Erased:
            rec, here = None, 'erased'
        except (NotHere, ValueError, OSError):
            rec, here = None, False
        out.append({'part': part, 'pointer': pointer, 'basis': basis, 'here': here,
                    'record': rec if isinstance(rec, dict) else None})
    return out


def write_record(record, *, root=ROOT, host=None, store=None, level=None):
    """A record written whole in a store of this host — `store` named (the one a record it replaces is in), else the
    first that keeps at least `level` (by default the least level held, the first after `none` in pass.py's LEVELS) —
    under a key of its own: its pointer. Nothing in git is touched: the caller writes the pointer where the bean points
    to it, and `unwrite`s the record it replaces once that is saved."""
    name, path = _pick(level if level not in (None, 'none') else dmpass.LEVELS[1], root, host, store)
    hexkey = secrets.token_hex(16)
    _write(path, hexkey, record)
    return f"root:{name}/{hexkey}"


def _write(path, key, record):
    """One record of a store, written whole and swapped in (bin/safe.py `write_atomic`), its owner's alone to read."""
    import safe as dmsafe
    os.makedirs(path, exist_ok=True)
    dmsafe.write_atomic(os.path.join(path, key + '.yaml'),
                        yaml.safe_dump(record, allow_unicode=True, sort_keys=False), mode=0o600)


def _pick(level, root, host, name=None):
    """The store for material of this level: the one named, or the first that keeps at least it."""
    st = stores(root, host)
    if name:
        if name not in st:
            raise NotHere(f"this host declares no store `{name}` (a `roots` entry with `keeps`)")
        path, row = st[name]
        if dmpass.LEVELS.index(row['keeps']) < dmpass.LEVELS.index(level):
            raise ValueError(f"the store `{name}` keeps {row['keeps']}, and this is {level}")
        return name, path
    for n, (path, row) in sorted(st.items()):
        if row.get('keeps') in dmpass.LEVELS and dmpass.LEVELS.index(row['keeps']) >= dmpass.LEVELS.index(level):
            return n, path
    raise NotHere(f"this host declares no store that keeps {level} material — a `roots` entry with `keeps: {level}`")


# ---- the bean's text: only the one term's block is rewritten, the rest of the file byte for byte ----
def _read_bean(root, bean):
    p = os.path.join(root, 'beans', bean + '.md')
    with open(p, encoding='utf-8') as fh:
        text = fh.read()
    return p, text


def _replace_term(text, term, value):
    """The text with top-level `term:` (and its indented block) rewritten as `value`, dumped in flow form."""
    lines = text.split('\n')
    end = lines.index('---', 1)
    i = next((n for n in range(1, end) if re.match(rf'^{re.escape(term)}:(\s|$)', lines[n])), None)
    if i is None:
        raise KeyError(term)
    j = i + 1
    while j < end and (lines[j].startswith((' ', '\t', '-')) or lines[j] == ''):
        j += 1
    if isinstance(value, dict):
        block = [f"{term}:"] + [f"  {k}: {_flow(v)}" for k, v in value.items()]
    else:
        block = [f"{term}:"] + [f"  - {_flow(v)}" for v in value]
    return '\n'.join(lines[:i] + block + lines[j:])


def _flow(v):
    """One value in the flow form a garden writes an entry in: `{ held: "root:vault/…", basis: { bean: b } }`."""
    import json
    if isinstance(v, dict):
        return '{ ' + ', '.join(f"{k}: {_flow(x)}" for k, x in v.items()) + ' }' if v else '{}'
    if isinstance(v, list):
        return '[ ' + ', '.join(_flow(x) for x in v) + ' ]' if v else '[]'
    if isinstance(v, bool) or v is None or isinstance(v, (int, float)):
        return yaml.safe_dump(v, default_flow_style=True).split('\n')[0].replace('...', '').strip()
    s = str(v)
    return s if re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9._/-]*', s) and not re.fullmatch(r'(?i)(true|false|null|yes|no|on|off|[0-9.eE+-]+)', s) \
        else json.dumps(s, ensure_ascii=False)


def put(bean, term, key, *, root=ROOT, host=None, store=None, basis=None, until=None):
    """Seal one entry of `term` on `bean` (a key of an open map, or an index of a list): its whole entry goes to a store
    here, and the bean keeps `{held, basis?, until?}`. Returns (pointer, the journal line)."""
    path_, text = _read_bean(root, bean)
    fm = dmparse.loads(dmparse.split_front_matter(text)[0])
    node = fm.get(term)
    if isinstance(node, dict):
        if key not in node:
            raise KeyError(f"{bean} has no {term}[{key}]")
        entry = node[key]
    elif isinstance(node, list):
        entry = node[int(key)]
    else:
        raise KeyError(f"{bean}.{term} is not a list or an open map of entries")
    level = dmpass.sensitivity(fm, types_law(root))[0]
    name, path = _pick(level, root, host, store)
    hexkey = secrets.token_hex(16)
    about = sorted({e.get('who') for e in fm.get('about') or [] if isinstance(e, dict)}
                   | ({bean} if fm.get('genos') == 'person' else set()))
    _write(path, hexkey, {'bean': bean, 'term': term, 'key': key, 'entry': entry, 'about': about})
    sealed = {'held': f"root:{name}/{hexkey}"}
    if basis:
        sealed['basis'] = {'bean': basis}
    if until:
        sealed['until'] = until
    if isinstance(node, dict):
        label = 'h-' + hexkey[:8]
        node = {(label if k == key else k): (sealed if k == key else v) for k, v in node.items()}
    else:
        label = f"{term}[{sealed['held']}]"
        node = [sealed if i == int(key) else v for i, v in enumerate(node)]
    import safe as dmsafe
    dmsafe.write_atomic(path_, _replace_term(text, term, node))
    return sealed['held'], f"- held: {bean} {term}.{label} added" if isinstance(fm.get(term), dict) else \
        f"- held: {bean} {term} added"


def _window(sealed):
    """The window a sealed statement's pointer says, `{during: …}`: a sealed statement that ends is ended beside its
    pointer, what it said staying sealed (core 4.30)."""
    return {'during': sealed['during']} if isinstance(sealed, dict) and 'during' in sealed else {}


# ---- IN A GARDEN OF THE CORE (v1 part 8): a statement sealed by its id, and a person minted in statements ----
def put_core(bean, sid, *, root=ROOT, host=None, store=None, basis=None, until=None):
    """Seal the statement `sid` of `bean`: its roles go to a store here, with the day it is to be erased by, and the bean
    keeps its verb, its id, `held` and `while` (`basis`, the word it is held on). Returns (pointer, the journal line)."""
    import safe as dmsafe
    path_, text = _read_bean(root, bean)
    fm = dmparse.loads(dmparse.split_front_matter(text)[0])
    hits = [(v, r) for _i, v, r in dmpass.statements(fm) if r.get('id') == sid]
    if len(hits) != 1:
        raise KeyError(f"{bean} has {len(hits)} statement(s) of id {sid!r}: a statement is sealed by its one id")
    verb, roles = hits[0]
    if 'held' in roles:
        raise ValueError(f"{bean}#{sid} is sealed already ({roles['held']})")
    sealed, line = seal_core(bean, verb, sid, roles, fm, root=root, host=host, store=store, basis=basis, until=until)
    dmsafe.replace_statements(path_, f"{verb}#{sid}", f"- {verb}: {_flow(sealed)}\n", expect=1,
                              allow_remove=(f"statements.{verb}#{sid}",))
    return sealed['held'], line


def seal_core(bean, verb, sid, roles, fm, *, root=ROOT, host=None, store=None, basis=None, until=None):
    """Seal a statement that is not written yet — what a sheet's Save adds or changes as held (assets/view) — so what it
    says reaches the store and never the bean's file: its record is written here, and the caller writes the sealed
    statement it returns in the bean. `fm` is the bean's front matter, which says how sensitive it is and whom the
    record is about. Returns (the sealed statement's roles, the journal line); put_core seals one already written."""
    if 'held' in roles:
        raise ValueError(f"{bean}#{sid} is sealed already ({roles['held']})")
    if verb == 'name' and isinstance(roles.get('by'), str):    # the store judges a name as the gate would: once sealed,
        sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # no gate sees it again
        from core.check import garden_law
        law = garden_law(root)
        why = law.name_why(roles['by'], roles.get('as')) or law.scope_why(roles['by'], roles.get('at'))
        if why:
            raise ValueError(f"{bean}#{sid}: {why}. Nothing was sealed")
    level = dmpass.sensitivity(fm, None, dmpass.gardener_of(root))[0]
    name, path = _pick(level if level != 'none' else 'personal', root, host, store)
    hexkey = secrets.token_hex(16)
    sts = dmpass.statements(fm)
    about = sorted(({bean} if fm.get('kind') == 'person' else set())
                   | {x for _i, v, r in sts if v == 'concern' for x in dmpass._list(r.get('of'))})
    record = {'bean': bean, 'term': 'statements', 'key': sid, 'verb': verb,
              'entry': {k: v for k, v in roles.items() if k != 'id'}, 'about': about}
    if until:
        record['until'] = until
    _write(path, hexkey, record)
    sealed = {'id': sid, 'held': f"root:{name}/{hexkey}"}
    if basis:
        sealed['while'] = basis
    return sealed, f"- held: {bean} {sid} added"


def unwrite(pointer, *, root=ROOT, host=None):
    """Take a record out of the store here, as if it had never been written: a seal whose save was refused, or the
    record a changed held statement no longer points to. Not an erasure for a subject (`erase`): nothing is listed in
    ERASED, because nothing in git ever pointed to it, or nothing points to it any more."""
    path, key = _file(pointer, root, host)
    f = os.path.join(path, key + '.yaml')
    if os.path.isfile(f):
        os.remove(f)


def person_core(fields, *, root=ROOT, host=None, store=None, basis=None):
    """An opaque person `p-<8 hex>` in statements: the bean says nothing of them; `fields` are held off git."""
    import safe as dmsafe
    while True:
        pid = 'p-' + secrets.token_hex(4)
        if not os.path.exists(os.path.join(root, 'beans', pid + '.md')):
            break
    name, path = _pick('personal', root, host, store)
    hexkey = secrets.token_hex(16)
    _write(path, hexkey, {'bean': pid, 'term': 'person', 'key': 'contact', 'entry': dict(fields), 'about': [pid]})
    g = dmpass.gardener_of(root) or 'unknown'
    dmsafe.write_atomic(os.path.join(root, 'beans', pid + '.md'),
                        f"---\nbean: {pid}\nkind: person\ntitle: \"{pid}\"\n"
                        f"summary: \"a person whose name and contacts are held off git\"\nstatements:\n"
                        f"  - say:    {{ by: {g}, at: now }}\n  - own:    {{ by: theone, of: self }}\n"
                        f"  - answer: {{ by: self, of: self, as: law }}\n---\n"
                        f"Held: `root:{name}/{hexkey}`{' on ' + basis if basis else ''}.\n")
    return pid


def types_law(root):
    """The law as sensitivity reads it: the registries, and the gardener."""
    import types
    import seq as dmseq
    law = dmseq.Law.of_garden()          # the gate's reading of the law, a garden's additions included
    return types.SimpleNamespace(registry=law.registry, gardener=dmpass.gardener_of(root))


def person(fields, *, root=ROOT, host=None, store=None, basis=None):
    """Mint an opaque person `p-<8 hex>`: the bean in git says nothing of them; `fields` (a name, a phone, an e-mail)
    are held off git under their own subject. Returns the id."""
    while True:
        pid = 'p-' + secrets.token_hex(4)
        if not os.path.exists(os.path.join(root, 'beans', pid + '.md')):
            break
    name, path = _pick('personal', root, host, store)
    hexkey = secrets.token_hex(16)
    _write(path, hexkey, {'bean': pid, 'term': 'person', 'key': 'contact', 'entry': dict(fields), 'about': [pid]})
    g = dmpass.gardener_of(root) or 'keeper'
    import safe as dmsafe
    dmsafe.write_atomic(os.path.join(root, 'beans', pid + '.md'),
                        f"---\nbean: {pid}\ngenos: person\ntitle: \"{pid}\"\nstatus: active\n"
                        f"summary: \"a person whose name and contacts are held off git\"\nnature: soma\n"
                        f"owned_by: {{ crown: true }}\nresponsibility: {{ legal: {{ self: true }} }}\n"
                        f"identity: {{ status: confirmed, anchors: [ {{ key: identifier, value: \"person:{pid}\", "
                        f"class: logical, establishing: true }} ] }}\n"
                        f"provenance: {{ src: asserted-by-human, by: {g}, as_of: now }}\n---\n"
                        f"Held: `root:{name}/{hexkey}`{' on ' + basis if basis else ''}.\n")
    return pid


def erase(subject, *, root=ROOT, host=None):
    """Delete every file of every store here that the subject is in; the keys go to `ERASED`. Returns the pointers."""
    gone = []
    for name, (path, _row) in sorted(stores(root, host).items()):
        for f in sorted(os.listdir(path)) if os.path.isdir(path) else []:
            if not f.endswith('.yaml'):
                continue
            try:
                with open(os.path.join(path, f), encoding='utf-8') as fh:
                    rec = yaml.safe_load(fh) or {}
            except (OSError, yaml.YAMLError):
                continue
            if rec.get('bean') == subject or subject in (rec.get('about') or []):
                os.remove(os.path.join(path, f))
                with open(os.path.join(path, 'ERASED'), 'a', encoding='utf-8', newline='\n') as fh:
                    fh.write(f[:-5] + '\n')
                gone.append(f"root:{name}/{f[:-5]}")
    return gone


def _terms(root):
    G = dmgarden.core_garden(root)
    return {bid: dmgarden.terms(b, G.beans) for bid, b in sorted(G.beans.items()) if not b.unread}


def _pointers(fm):
    """(term, label, sealed entry) of every sealed entry — and the `held` of a series — a front matter holds; of a bean
    of statements, ('statements', `<verb>#<id>`, its roles) of each sealed statement."""
    for _i, v, r in dmpass.statements(fm) if isinstance((fm or {}).get('statements'), list) else []:
        if isinstance(r.get('held'), str):
            yield 'statements', f"{v}#{r.get('id')}", r
    for t, node in (fm or {}).items():
        if t == 'statements':
            continue
        items = node.items() if isinstance(node, dict) else enumerate(node) if isinstance(node, list) else []
        for label, e in items:
            if isinstance(e, dict) and isinstance(e.get('held'), str):
                yield t, label, e


def check(*, root=ROOT, host=None, beans=None):
    """[(level, text)]: each pointer resolves here, or is erased, or is another host's; each record is the entry the bean
    says it is; an `until` passed is warned. Where the store is, and nowhere else."""
    return [(lv, f"{bid}: {place} — {msg}" if place else msg) for lv, _rule, bid, place, msg in findings(root=root, host=host,
                                                                                                   beans=beans)]


def held_keepings(root=ROOT, host=None):
    """HELD'S CHECK UNDER A RULE (nv-s1-open 1): the held store as a keeping beside git, for the one judge's scope
    `union` (core/judge.py) — each error of `check` a finding of the rule it breaks: `harm` where a sealed statement's
    material is not here to read (its pointer resolves to nothing), `knowing` where the record it resolves to is
    another place's (another bean, term or statement than the one that says it holds it), each told at the bean. The
    warnings — another host's material, a record's mode, what is due, a store in cleartext — stay the tool's."""
    def keepings(_law, garden, _base):
        return [(rule, bid, f"{place} — {msg}") for lv, rule, bid, place, msg in findings(root=root, host=host)
                if lv == 'error']
    return keepings


def findings(*, root=ROOT, host=None, beans=None):
    """[(level, rule, bean, place, message)] of `check`: an error's rule is the one it breaks, a warning's None."""
    out = []
    for bid, fm in sorted((beans or dmpass.beans_here(root)).items()):
        for t, label, e in _pointers(fm):
            try:
                rec = resolve(e['held'], root=root, host=host)
            except Erased:
                continue
            except NotHere as x:
                out.append(('warn', None, bid, f"{t}[{label}]", str(x)))
                continue
            except ValueError as x:
                out.append(('error', 'harm', bid, f"{t}[{label}]", str(x)))
                continue
            if not isinstance(rec, dict) or rec.get('bean') != bid or rec.get('term') != t or \
                    (t == 'statements' and f"{rec.get('verb')}#{rec.get('key')}" != label):
                out.append(('error', 'knowing', bid, f"{t}[{label}]", f"points at material held for another place "
                                                                  f"({rec.get('bean') if isinstance(rec, dict) else '?'})"))
            try:
                _path, _key = _file(e['held'], root, host, None)
                _mode = os.stat(os.path.join(_path, _key + '.yaml')).st_mode
            except (OSError, ValueError, NotHere):
                _mode = None
            if os.name != 'nt' and _mode is not None and _mode & 0o077:
                out.append(('warn', None, bid, f"{t}[{label}]", f"its record here may be read by others than its owner "
                                    f"(mode {oct(_mode & 0o777)}): chmod 600 it; a store is plain text, kept by its files"))
    for bid, t, label, days in due(root=root, beans=beans, days=0):
        out.append(('warn', None, bid, f"{t}[{label}]", f"was to be erased {-days} day(s) ago — bin/held.py erase"))
    # A STORE IN CLEARTEXT, READABLE FROM ANOTHER PARTY (today's gate warned of it; the core's gate has no warnings, so
    # the tool that keeps the store says it, where the store is — v1 part 12b)
    for name, (path, row) in sorted(stores(root, host, beans).items()):
        far = row.get('readable_from')
        if row.get('keeps') == 'special-category' and far not in (None, 'this-host') and not row.get('encrypted'):
            out.append(('warn', None, None, None, f"root:{name} keeps special-category material in cleartext and is "
                                f"readable from {far}: a store is plain text, kept by its files — keep it on this host, "
                                f"or encrypted"))
    return out


def due(*, root=ROOT, beans=None, days=30):
    """[(bean, term, label, days left)] of sealed entries whose `until` falls within `days`."""
    import cal as dmcal
    # today in cal's count of days, as `until` is read: the count since 1970 (about 20,700 against about 739,000) put
    # every `until` two thousand years off, and no sealed entry was ever due. And the garden's today, in its zone: UTC's
    # was a day behind east of UTC in the small hours (bin/pass.py `today_in`)
    today = dmpass.today_in(dmpass.zone_of(root))
    out = []
    for bid, fm in sorted((beans or dmpass.beans_here(root)).items()):
        for t, label, e in _pointers(fm):
            until = e.get('until')
            if until is None and t == 'statements':            # the core's: the store keeps it (v1 part 8)
                try:
                    until = (resolve(e['held'], root=root) or {}).get('until')
                except (NotHere, Erased, ValueError, OSError):
                    until = None
            if until is None:
                continue
            try:
                left = dmcal.to_day(str(until)) - today
            except Exception:
                continue
            if left <= days:
                out.append((bid, t, label, left))
    return out


def _staged_beans(root):
    """{id: front matter} of every bean in the INDEX — what a commit would hold, read as the gate reads it."""
    import subprocess
    paths = dmgarden.listed(root, 'beans', at='index')
    if not paths:
        return {}
    r = subprocess.run(['git', '-C', root, 'cat-file', '--batch'], capture_output=True,
                       input=''.join(f':{p}\n' for p in paths).encode('utf-8'))
    out, buf = {}, r.stdout
    for p in paths:
        head, _, buf = buf.partition(b'\n')
        parts = head.split()
        if len(parts) != 3:
            continue
        n = int(parts[2])
        text, buf = buf[:n].decode('utf-8', 'replace'), buf[n + 1:]
        fm = dmpass._front(text)
        if fm:
            out[str(fm.get('bean') or os.path.basename(p)[:-3])] = fm
    return out


def _at_head(root, paths):
    """{path: text} of each of `paths` as HEAD holds it, read in one `git cat-file --batch`; a path HEAD lacks is
    left out."""
    import subprocess
    if not paths:
        return {}
    r = subprocess.run(['git', '-C', root, 'cat-file', '--batch'], capture_output=True,
                       input=''.join(f'HEAD:{p}\n' for p in paths).encode('utf-8'))
    out, buf = {}, r.stdout
    for p in paths:
        line, _, buf = buf.partition(b'\n')
        parts = line.split()
        if len(parts) != 3 or parts[1] != b'blob':            # `<object> missing`: HEAD has no such file
            continue
        n = int(parts[2])
        out[p], buf = buf[:n].decode('utf-8', 'replace'), buf[n + 1:]
    return out


def unresolved_new(*, root=ROOT, staged=False):
    """The pointers the beans hold that HEAD's do not, and which do not resolve here: a commit refuses them — material
    sealed on this host is on this host. `staged` reads the index, as the hook must; otherwise the working tree."""
    bad = []
    beans = _staged_beans(root) if staged else dmpass.beans_here(root)
    # ONLY A BEAN THAT HOLDS A POINTER CAN ADD ONE, and HEAD's copy of each such bean is read in ONE `git cat-file
    # --batch` (2026-10-14): it was one `git show` per bean of the garden on every commit — 225 processes for a
    # 239-bean garden, most of whose beans hold no pointer at all.
    holding = {bid: list(_pointers(fm)) for bid, fm in beans.items()}
    holding = {bid: ps for bid, ps in holding.items() if ps}
    head = _at_head(root, [f'beans/{bid}.md' for bid in sorted(holding)])
    for bid, ps in sorted(holding.items()):
        text = head.get(f'beans/{bid}.md')
        was = set()
        if text is not None:
            _f = dmparse.split_front_matter(text)[0]
            try:
                was = {e['held'] for _t, _l, e in _pointers(dmparse.loads(_f) if _f else {})}
            except Exception:
                was = set()
        for t, label, e in ps:
            if e['held'] in was:
                continue
            try:
                resolve(e['held'], root=root, beans=beans)
            except (NotHere, Erased, ValueError) as x:
                bad.append(f"{bid}: {t}[{label}] — {x}")
    return bad


def _opt(argv, name, default=None):
    if name in argv:
        i = argv.index(name)
        v = argv[i + 1]
        del argv[i:i + 2]
        return v
    return default


def main(argv):
    argv = list(argv)
    if not argv or argv[0] in ('-h', '--help'):
        print(__doc__)
        return 0 if argv else 2
    cmd = argv.pop(0)
    store, basis, until, host = _opt(argv, '--root'), _opt(argv, '--basis'), _opt(argv, '--until'), _opt(argv, '--host')
    try:
        if cmd == 'put' and len(argv) == 2 and dmpass.runs_core(ROOT):
            ptr, line = put_core(*argv, store=store, basis=basis, until=until, host=host)
            print(f"sealed as {ptr}\njournal line (give it to bin/save.py's entry, and say no more of it):\n  {line}")
        elif cmd == 'put' and len(argv) == 3:
            ptr, line = put(*argv, store=store, basis=basis, until=until, host=host)
            print(f"sealed as {ptr}\njournal line (give it to bin/save.py --body, and say no more of it):\n  {line}")
        elif cmd == 'person':
            fields = dict(a.split('=', 1) for a in argv if '=' in a)
            pid = (person_core if dmpass.runs_core(ROOT) else person)(fields, store=store, basis=basis, host=host)
            print(f"{pid}: written as beans/{pid}.md; its name and contacts are held off git")
        elif cmd == 'resolve' and len(argv) == 1:
            print(yaml.safe_dump(resolve(argv[0], host=host), allow_unicode=True, sort_keys=False).rstrip())
        elif cmd == 'erase' and len(argv) == 1:
            gone = erase(argv[0], host=host)
            print(f"erased {len(gone)} held record(s) for {argv[0]}; each pointer now resolves to Erased — git "
                  f"is unchanged, and a journal line, if any, says only `- held: {argv[0]} erased`")
        elif cmd == 'check':
            # UNDER A RULE (nv-s1-open 1): the one judge over the garden and its held store together, then the warnings
            found = check(host=host)
            if dmpass.runs_core(ROOT):
                sys.path.insert(0, ROOT)
                from core import engine as core_engine, judge as dmjudge
                verdict = dmjudge.judge(None, dmjudge.Scope.union(core_engine.Garden.read(ROOT),
                                                                 held_keepings(ROOT, host), root=ROOT))
                for rule, where, msg in verdict:
                    print(f"{rule:<11} {where}: {msg}")
                found = [f for f in found if f[0] != 'error']
                errors = len(verdict)
            else:
                errors = sum(1 for f in found if f[0] == 'error')
            for lv, t in found:
                print(f"{lv.upper()}: {t}")
            print(f"held: {errors} error(s), {sum(1 for f in found if f[0] == 'warn')} warning(s)")
            return 1 if errors else 0
        elif cmd == 'new' and argv == ['--staged']:
            bad = unresolved_new(staged=True)
            if bad:
                print("NOT COMMITTED: a pointer this commit adds holds nothing here:\n  " + "\n  ".join(bad)
                      + "\nseal it with bin/held.py put, on the host whose store holds it", file=sys.stderr)
                return 1
        elif cmd == 'due':
            for b, t, l, d in due(days=int(_opt(argv, '--days', '30'))):
                print(f"{b}: {t}[{l}] — {'due in ' + str(d) + ' day(s)' if d >= 0 else str(-d) + ' day(s) past'}")
        else:
            print(__doc__)
            return 2
    except (NotHere, Erased, KeyError, ValueError) as x:
        print(f"held: {x}", file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
