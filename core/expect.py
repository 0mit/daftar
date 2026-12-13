"""expect — what is expected of the garden's statements and beans and is not so, read each time it is asked and never
stored (core 4.31).

An expectation (core/law/core.yaml `expectations`, and a garden's own, VOCAB.md `expectations`) is a standing need of
every member of a reading: the steps its `tell` names give the members that are not as it expects. The gate holds its form
and refuses none of them; the tools that read needs tell them (bin/waiting.py, bin/now.py, bin/leads.py and the page's
queue), each by its name:

    <bean>#<id>.<expectation>     of a statement, in its own bean `<id>.<expectation>`
    <bean>.<expectation>          of a bean whole

A PERSON'S OWN STATEMENT ANSWERS IT, and it is told no more while that answer holds: `meet` (it is met, whatever the
reading reads), `repair` (it is remedied), or `contingent` (it may stay as it is: seen, and kept), its `of` that name,
known by a person's own `say`. An answer an agent's act alone knows is told beside it, for the person to make their own.
An answer that has ended answers nothing. What the reading no longer gives is told no more either, answered or not.

`told(G)` reads them over a garden of the reckoner's (core/reckon.py `Garden`), by the one evaluator the gate's rules are
read by."""
import collections
import re

from core import reckon

ANSWERS = ('meet', 'repair', 'contingent')
PLACE = re.compile(r'^(.+)\[([0-9]+)\] (\S+?)(\..+)?$')

# One member told: the expectation; its `place`, as a refusal is told; its bean and its statement's id, each None where it
# has none; `ref`, the name an answer is of, None where nothing names it yet (a statement with no id, a row of VOCAB.md);
# the words; the `proof`, the statements and the law's rows it rests on; and `answered`, the answers known by no person
Told = collections.namedtuple('Told', 'expectation place bean id ref words proof answered')


def answers(J):
    """{(bean, statement's id or None, expectation): [(verb, place, whether a person's own `say` knows it)]} of every answer
    that holds now, in any bean."""
    out = {}
    for b in J.G.beans.values():
        for i, verb, r in b.current:
            if verb not in ANSWERS or 'held' in r:
                continue
            for x in (r.get('of') if isinstance(r.get('of'), list) else [r.get('of')]):
                key = J.expected(x, b) if isinstance(x, str) and '.' in x else None
                if key is not None:
                    own = any(v == 'say' and any(J._is_person(p) for p in J._beans_in(rr.get('by'), b))
                              for v, rr in J._acts_of(b, i, r))
                    out.setdefault(key, []).append((verb, f"{b.id}[{i}] {verb}", own))
    return out


def told(g, only=None, now=None):
    """([Told], {expectation: why its reading cannot be read here}): each member of each expectation that no person has
    answered, in the expectations' order and each reading's — of those named in `only`, or of all. `g`, the reckoner's
    garden; `now`, the reader's clock."""
    J, out, unread = g.J, [], {}
    if J is None:
        return out, unread
    said = None
    for name, row in J.L.expectations.items():
        if only is not None and name not in only:
            continue
        try:
            found = reckon.told(g, row.get('reading') or {}, 'tell', now=now)[1]
        except reckon.Refused as e:
            unread[name] = str(e)
            continue
        if found and said is None:
            said = answers(J)
        for m, place, words in found:
            at = PLACE.match(place or '')
            b = J.G.beans.get(at.group(1) if at else place)
            sid = next((r.get('id') for i, _v, r in b.items if i == int(at.group(2))), None) if at and b else None
            sid = sid if isinstance(sid, str) else None
            named = b is not None and (sid is not None or not at)
            got = (said.get((b.id, sid, name)) or []) if named else []
            if any(own for _v, _p, own in got):
                continue
            out.append(Told(name, place, b.id if b is not None else None, sid,
                            (f"{b.id}#{sid}" if sid else b.id) + f".{name}" if named else None, words, tuple(m.proof),
                            tuple((v, p) for v, p, _own in got)))
    return out, unread
