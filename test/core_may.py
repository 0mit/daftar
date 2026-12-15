#!/usr/bin/env python3
"""core_may — who may read a bean, asked as often as a page asks it (bin/pass.py `may`, `may_core`).

Writes a small garden of the core, invented, which the gate takes, and asks of it whether each person may do each act:

  decides   whose grant counts: the gardener's; a person's, over their own bean and one that concerns them; an
            agreement's, over itself and over what one who agrees to it owns — and nobody else's: not a person's over
            what they only own, not an agreement's nobody agreed to, not a thing's over itself
  ends      a grant, a prohibition, an agreement and an ownership that have ended count for nothing; a person whose word
            has ended still decides over their own bean; a grant's days are read
  closed    a prohibition refuses one bean inside what another grant opens; a part opened does not open the whole; a name
            no grant knows, a bean the garden does not hold, an act no grant names and nobody named are refused
  count     what one ask reads does not grow with the garden: the beans whose statements it reads are the ones that can
            decide, and a thousand more that cannot add none
  time      815 asks over a garden of 1,600 beans, as one drawn page asks them, take less than a second, where each
            grant names its beans (one over a reading reads that reading at each ask, beside this)

The count holds whatever the machine; the time is what a person waits.

Run: python3 test/core_may.py   (0 = green; a few seconds)
"""
import importlib
import os
import shutil
import subprocess
import sys
import tempfile
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for _p in (ROOT, os.path.join(ROOT, 'bin')):
    sys.path.insert(0, _p)
sys.path.append(os.path.join(ROOT, 'test'))           # after the root: test/core.py is a suite, not the core
import machine  # noqa: E402
machine.ensure()
from core.law import Law  # noqa: E402
dmpass = importlib.import_module('pass')

FAILS = []


def check(name, cond, detail=""):
    print(("PASS  " if cond else "FAIL  ") + name + ("" if cond else "  — " + str(detail)[-1800:]))
    if not cond:
        FAILS.append(name)


OVER = 'during: { of: time, to: 2026-11-30 }'
SAID = 'say: { by: sam, at: "2026-10-01 09:00:00+02:00" }'
HERS = 'own: { by: theone, of: self }'
BEANS = {                                  # bean: (kind, its statements)
    'sam': ('person', HERS,
            'reckon: { id: hosts, reading: { what: "every host", steps: [ { id: all, op: select, kind: host } ] } }',
            'reckon: { id: friends, reading: { what: "the people kept here by an agreement", steps: [ { id: all, op: '
            'select, kind: person, where: [ { path: bean, "=": dan } ] } ] } }',
            'grant: { id: g-box, by: self, to: [ben], of: [box], as: read }',
            f'grant: {{ id: g-crate, by: self, to: [ben], of: [crate], as: read, {OVER} }}',
            'grant: { id: g-shed, by: self, to: [ben], of: [shed], as: read, at: "2026-01-01/2026-02-01" }',
            'grant: { id: g-lamp, by: self, to: [ben], of: [lamp], as: read }',
            f'forbidden: {{ id: no-lamp, of: g-lamp, through: self, {OVER} }}',
            'grant: { id: g-hosts, by: self, to: [cyd], of: [hosts], as: read }',
            'grant: { id: g-vault, by: self, to: [cyd], of: [vault], as: read }',
            'forbidden: { id: no-vault, of: g-vault, through: self }',
            'grant: { id: g-friends, by: self, to: [friends], of: [stray], as: read }',
            'grant: { id: g-title, by: self, to: [dan], of: [box], as: read, cover: { parts: [title] } }',
            'grant: { id: g-serial, by: self, to: [dan], of: ["box#serial"], as: read }',
            'grant: { id: g-write, by: self, to: [ben], of: [box], as: write }',
            'grant: { id: g-enact, by: self, to: [ben], of: [box], as: enact }',
            'grant: { id: g-names, by: self, to: [ben], of: [box], as: ratify, class: F }'),
    'ada': ('person', HERS,
            'grant: { id: a-self, by: self, to: [ben], of: [ada], as: read }',
            'grant: { id: a-diary, by: self, to: [ben], of: [diary], as: read }',
            'grant: { id: a-notes, by: self, to: [ben], of: [notes], as: read }'),
    'ben': ('person', HERS),
    'cyd': ('person', HERS),
    'dan': ('person', HERS),
    'eve': ('person', f'own: {{ by: theone, of: self, {OVER} }}',
            'grant: { id: e-self, by: self, to: [ben], of: [eve], as: read }',
            f'grant: {{ id: e-then, by: self, to: [cyd], of: [eve], as: read, {OVER} }}'),
    'notes': ('document', 'own: { by: ada, of: self }'),
    'given': ('document', f'own: {{ by: ada, of: self, {OVER} }}'),
    'diary': ('document', 'own: { by: sam, of: self }', 'concern: { by: self, of: [ada] }'),
    'stray': ('document',),
    'box': ('host', 'own: { by: sam, of: self }', 'name: { id: serial, by: uuid, of: self, as: '
            '"0b9f1c9e-6f0e-4c7b-9d55-2f1f6f0a7c11" }',
            'grant: { id: b-self, by: sam, to: [dan], of: [box], as: read }'),
    'crate': ('host', 'own: { by: sam, of: self }'),
    'shed': ('host', 'own: { by: sam, of: self }'),
    'lamp': ('host', 'own: { by: sam, of: self }'),
    'vault': ('host', 'own: { by: sam, of: self }'),
    'kept': ('contract', 'agree: { by: [ben, cyd, dan], of: self }', f'agree: {{ by: [eve], of: self, {OVER} }}'),
    'pact': ('contract', 'agree: { by: [ada, ben], of: self }',
             'grant: { id: p-self, by: self, to: [cyd], of: [pact], as: read }',
             'grant: { id: p-notes, by: self, to: [cyd], of: [notes], as: read }',
             'grant: { id: p-given, by: self, to: [cyd], of: [given], as: read }',
             'grant: { id: p-box, by: self, to: [dan], of: [box], as: read }'),
    'draft': ('contract', 'grant: { id: d-self, by: self, to: [dan], of: [draft], as: read }',
              'grant: { id: d-notes, by: self, to: [dan], of: [notes], as: read }'),
    'lapsed': ('contract', f'agree: {{ by: [ada], of: self, {OVER} }}',
               'grant: { id: l-self, by: self, to: [dan], of: [lapsed], as: read }',
               'grant: { id: l-notes, by: self, to: [dan], of: [notes], as: read }'),
}


def garden(root):
    """The garden of BEANS written at `root`: its manifest, its journal, a file for each bean."""
    version = Law.load().version
    files = {'GARDEN.md': f'---\ngarden: made\nextends: core@{version}\ngardener: sam\nzone: Europe/Berlin\n'
                          'test: "who may read a bean"\n---\n# made\n',
             'VOCAB.md': '---\nprofiles: []\n---\n# made\n',
             'log/journal.md': '# journal\n'}
    for bid, (kind, *sts) in BEANS.items():
        files[f'beans/{bid}.md'] = (f'---\nbean: {bid}\nkind: {kind}\ntitle: "{bid}, invented"\nstatements:\n'
                                    + ''.join(f'  - {s}\n' for s in (SAID, *sts)) + f'---\n{bid}, invented.\n')
    for rel, text in files.items():
        p = os.path.join(root, *rel.split('/'))
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(text)
    return root


# who, the act, the bean, what else is asked, the grant that opens it (None: refused), and why
ASKED = {
    'decides': [
        ('sam', 'read', 'stray', {}, '', "the gardener, who keeps the garden"),
        ('ben', 'read', 'box', {}, 'sam#g-box', "the gardener's grant"),
        ('ben', 'read', 'ada', {}, 'ada#a-self', "a person's, over their own bean"),
        ('ben', 'read', 'diary', {}, 'ada#a-diary', "a person's, over a bean that concerns them"),
        ('ben', 'read', 'notes', {}, None, "a person's, over what they only own"),
        ('cyd', 'read', 'pact', {}, 'pact#p-self', "an agreement's, over itself"),
        ('cyd', 'read', 'notes', {}, 'pact#p-notes', "an agreement's, over what one who agrees to it owns"),
        ('dan', 'read', 'box', {}, None, "an agreement's, over what nobody who agrees to it owns; a host's over itself"),
        ('dan', 'read', 'draft', {}, 'draft#d-self', "over itself, an agreement's nobody agreed to"),
        ('dan', 'read', 'notes', {}, None, "over another bean, an agreement's nobody agreed to, or one left"),
        ('cyd', 'read', 'crate', {}, 'sam#g-hosts', "a grant of a reading, over each bean it holds"),
        ('dan', 'read', 'stray', {}, 'sam#g-friends', "a grant to a reading, to each it holds; a bean nobody owns"),
        ('cyd', 'read', 'stray', {}, None, "a bean nobody owns, to one no grant names"),
        ('ben', 'write', 'box', {}, 'sam#g-write', "to write"),
        ('ben', 'act:restart', 'box', {}, 'sam#g-enact', "to run a tool"),
        ('ben', 'ratify:F', 'box', {}, 'sam#g-names', "to ratify a class"),
    ],
    'ends': [
        ('ben', 'read', 'crate', {}, None, "a grant that has ended"),
        ('ben', 'read', 'lamp', {}, 'sam#g-lamp', "a prohibition that has ended"),
        ('cyd', 'read', 'given', {}, None, "a bean whose owner's holding of it has ended"),
        ('dan', 'read', 'lapsed', {}, 'lapsed#l-self', "an agreement left, over itself"),
        ('ben', 'read', 'eve', {}, 'eve#e-self', "a person whose word has ended, over their own bean"),
        ('cyd', 'read', 'eve', {}, None, "the same person's grant that has ended"),
        ('ben', 'read', 'shed', {}, None, "a grant whose days are past"),
        ('ben', 'read', 'shed', {'at': '2026-01-15'}, 'sam#g-shed', "the same, asked of one of its days"),
    ],
    'closed': [
        ('cyd', 'read', 'vault', {}, None, "a bean a prohibition names, inside a reading another grant opens"),
        ('dan', 'read', 'box', {'positions': ['title']}, 'sam#g-title', "a part a grant names"),
        ('dan', 'read', 'box', {'positions': ['title', 'own']}, None, "that part and another"),
        ('dan', 'read', 'box', {'positions': ['serial']}, 'sam#g-serial', "a statement a grant names"),
        ('dan', 'read', 'box', {'positions': ['serial'], 'held': True}, 'sam#g-serial', "the same, held off git"),
        ('ben', 'read', 'box', {'positions': ['serial'], 'held': True}, None, "held off git, by a grant of the bean"),
        ('eve', 'read', 'eve', {'positions': ['name'], 'held': True}, '', "a person, of what is held of them"),
        ('nobody-here', 'read', 'box', {}, None, "a name no grant knows"),
        ('ben', 'read', 'no-such-bean', {}, None, "a bean the garden does not hold"),
        ('ben', 'sing', 'box', {}, None, "an act no grant names"),
        ('ben', 'ratify:E', 'box', {}, None, "another class than the one granted"),
        (None, 'read', 'box', {}, None, "nobody named"),
    ],
}


def things(n, kind='component'):
    """`n` beans that decide nothing, each with the eight statements a thing of an inventory commonly has."""
    return {f'thing-{i:04d}': {'bean': f'thing-{i:04d}', 'kind': kind, 'title': f'thing {i}', 'statements': [
        {'read': {'id': 'seen', 'by': 'sam', 'at': '2026-10-01 09:00:00+02:00'}},
        {'own': {'by': 'sam', 'of': 'self'}}, {'embody': {'by': 'self', 'of': 'thing-kind'}},
        {'be': {'id': 'place', 'by': 'self', 'at': 'shed', 'as': 'place'}},
        {'name': {'id': 'serial', 'by': 'serial', 'of': 'self', 'as': f'S-{i:06d}'}},
        {'measure': {'id': 'w', 'of': 'self', 'as': {'count': '3', 'unit': 'kg'}}},
        {'say': {'by': 'sam', 'of': ['own'], 'at': '2026-10-01 09:00:00+02:00'}},
        {'be': {'id': 'was', 'by': 'self', 'at': 'box', 'as': 'place', 'during': {'of': 'time', 'to': '2026-11-30'}}},
    ]} for i in range(n)}


def read_by(ask):
    """(the beans whose statements an ask reads, how many statements in all): what bin/pass.py `statements`, its one
    reader of them, gives while it runs."""
    real, whose, n = dmpass.statements, set(), [0]

    def counted(fm):
        got = real(fm)
        whose.add(fm.get('bean'))
        n[0] += len(got)
        return got
    dmpass.statements = counted
    try:
        ask()
    finally:
        dmpass.statements = real
    return whose, n[0]


def main():
    T = tempfile.mkdtemp(prefix='core-may-')
    try:
        G = garden(os.path.join(T, 'g'))
        r = subprocess.run([sys.executable, os.path.join(ROOT, 'core', 'check.py'), G], capture_output=True, text=True,
                           encoding='utf-8')
        check(f"the garden these are asked of, {len(BEANS)} beans, is one the gate takes", r.returncode == 0,
              r.stdout + r.stderr)
        beans = dmpass.beans_here(G)
        for part, rows in ASKED.items():
            for who, act, bean, more, by, why in rows:
                a = dmpass.may(who, act, bean, root=G, beans=beans, **more)
                ok = a.granted == (by is not None) and (not by or a.why.startswith(f"granted by {by}"))
                if not ok:
                    check(f"{part}: {why}: {who} {act} {bean} {more or ''}".rstrip(), False, tuple(a))
            check(f"{part}: each of {len(rows)} asks answered as the law says, and by the grant that opens it",
                  not any(f.startswith(part + ': ') for f in FAILS))

        few, many = (dict(beans, **things(n)) for n in (100, 1100))
        rows = [x for xs in ASKED.values() for x in xs]
        read = [[read_by(lambda: dmpass.may(who, act, bean, root=G, beans=g, gardener='sam', **more))
                 for who, act, bean, more, _by, _why in rows] for g in (few, many)]
        check("count: no ask reads a statement more in a garden of a thousand beans more that cannot decide",
              read[0] == read[1], [(rows[i][:3], a, b) for i, (a, b) in enumerate(zip(*read)) if a != b][:4])
        can = {'sam'} | {b for b, f in beans.items() if f['kind'] == 'contract'}
        about = {'diary': {'ada'}}                        # whom a bean concerns decides over it too
        named = {'box'}                                   # a grant names a statement of it: looked at, whatever is asked
        extra = {x[:3]: whose - can - named - about.get(x[2], set()) - {x[2], None}
                 for x, (whose, _n) in zip(rows, read[1])}
        check("count: one ask reads the statements of the gardener, the agreements, the bean asked and whom it concerns, and "
              "of a bean whose statement a grant names; of no bean besides", not any(extra.values()),
              {k: sorted(v)[:4] for k, v in extra.items() if v})

        by_reading = ('g-hosts', 'g-friends')
        by_name = [s for s in beans['sam']['statements'] if s.get('grant', {}).get('id') not in by_reading]
        large = dict(beans, sam=dict(beans['sam'], statements=by_name), **things(1600 - len(beans)))
        asked = sorted(large)[:15] + [f'thing-{i:04d}' for i in range(800)]
        took = []
        for _ in range(3):                                # the best of three: what it costs, not what else ran then
            t = time.perf_counter()
            got = [dmpass.may('ben', 'read', b, root=G, beans=large).granted for b in asked]
            took.append(time.perf_counter() - t)
        check(f"time: {len(asked)} asks over {len(large)} beans in less than a second",
              min(took) < 1.0 and 0 < sum(got) < 15, [f'{t:.2f} s' for t in took] + [sum(got)])
        print(f"      {len(asked)} asks over {len(large)} beans: {min(took):.2f} s")
    finally:
        shutil.rmtree(T, ignore_errors=True)
    print(f"\ncore_may: {len(FAILS)} failed")
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
