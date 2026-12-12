#!/usr/bin/env python3
"""ledger — what the parties to an agreement owe one another, READ from what moved and never written.

    python3 bin/ledger.py                                      # every agreement in this garden
    python3 bin/ledger.py <contract-bean> [<contract-bean> ...] # these agreements
    python3 bin/ledger.py --between <party-bean> <party-bean>  # two parties, netted across the agreements they share
    python3 bin/ledger.py [...] --json                         # the same reading, structured, for a page to draw

WHAT IS OWED IS NEVER STORED (std-vocab 21.0, `transactions`, and the retired `balance`). "ali owes sam 300" is
derivable from "900 paid by sam, borne two to one", and a bean that stored both kept a second copy that would drift the
first time a transaction was added and the balance was not. So an agreement records only what MOVED — each amount, who
paid how much of it, who bears it in what shares — and this tool reads the rest, the same way every time:

  POSITION   per agreement and per currency, what each party paid less the share it bears. A single payer that states
             no amount paid the whole; a transaction that names no bearers is borne in its agreement's shares (a `bear`
             of the agreement itself, core/shares.py) unless it pays one of their bearers, else by whoever paid it. A payment a clause
             asks — the `of` of a position on the permission square: a rent, an instalment — is no payment made: it is
             read under its clause, and moves no position.
  WHO OWES   each bearer owes each payer its share of what that payer put in, and the two directions between a pair are
             netted: "ali owes sam 300 XTS". With --between, netted again across every agreement the two share.
  CLAUSES    each clause still in force — not met, waived or broken, as the law's `expiry.unless` says — with when it
             falls due, when it falls due NEXT if it repeats (walked through the day in its own calendar, by the same
             function bin/stale.py warns with), the condition that brings it into force, and what is not yet known.
             A clause whose condition is a reading that does not hold is listed apart, NOT YET in force. A permission
             is printed as one, and never as owed.
  OCCURRENCES  a clause that occurs `each` time a selection holds a member (24.0, N3): every occurrence, the amount owed
             for it (`amount`, or `amount` as a share of the value at `of`, exactly), what transactions `settles` paid
             of it, what is outstanding, and when it fell due (`falls_due`, walked by bin/stale.py). An occurrence
             never leaves: a refund is its own clause, occurring for each refund.
  ALLOWANCES a clause with `within` and `used_by`: how much of its amount the entries its reading holds have used in
             the window ending today (bin/reckon.py, `used-within`).

EVERY FIGURE IS EXACT. A count is a whole number or a decimal written as a string, no longer than a count may be
(bin/units.py, `DIGITS`), and it is read as a `fractions.Fraction`; every sum, share, balance and rate is one. This file holds no float, calls no rounding and has no
division operator — a quotient is `Fraction(n, d)` — and test/money.py reads its source to hold it to that. A share
that does not come out even in the currency's decimal places is printed as the fraction it is, `200/3 XTS`, and said to
be so: who takes the remainder is a clause the parties agree, never a rounding a tool chooses for them.

TWO CURRENCIES ARE NEVER ADDED. No factor joins two currencies (the `money` quantity says `crosswalk: observed`), so
every position, debt and net is per currency. A transaction priced in one currency and `charged` in another shows the
rate it implies — charged over amount, exactly — as a reading of the statement, never as a rate to reuse.

THE SAME READING, FOR A PAGE (`--json`, in a garden of the core): what is printed above, as data — each agreement's
parties, transactions, what its clauses ask (`asked`, each read as a payment is, and moving nothing), positions, debts
netted within it, its clauses (when each falls due, and next), its notes and what it left out; and `net`, every pair of
parties netted per currency across the agreements read, as --between nets one pair (the view's flows draw it; a page
never reads this prose). Every amount is a COUNT AS TEXT — a decimal where it terminates, `n/d` where it does not, with
`uneven` where it does not come out even in its currency's places — never a JSON number, which a reader would take as a
float.

WHAT IS NOT READ IS SAID (manifesto: never-pathless). A transaction whose figures cannot be read exactly, a bean whose front matter does not parse,
an entry a merge left as a disagreement for a person (`{conflict: [a, b]}`): each is left out of every total and named
in a NOTE, so a total is never smaller than it looks without the reader being told why — under its agreement, and
under --between too, where the net is then called PARTIAL, and an agreement whose party waits for a person to say who
it is is named as one that may be between the two.

WHAT A BEAN SAYS IS SHOWN, NEVER OBEYED. Every title, `what`, key and value is printed through bin/stale.py's one
escaper: a character that controls a terminal (an ESC sequence, a carriage return, a line separator) as its escape.

The law is read, not named: the transactions are every term whose schema declares `sums`, its whole and its parts come
from that rule, the parties from the `key_of` its parts name and the party's bean from the parties term's `ref`, and the
clauses from every term that falls due between those parties (`expiry` and a `key_of` the parties). Never writes.
Exit 0; 2 when this is not a garden, or a bean named is not here or does not parse, or `--between` is not two parties.
"""
import datetime, json, os, re, sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cal as dmcal
import parse as dmparse
import garden as dmgarden  # noqa: E402 — the one garden model: where its documents are
import form as dmform
import units as dmunits
import stale as dmstale
try:
    import yaml  # noqa: F401  (parse needs it; say so plainly rather than fail inside it)
except ImportError:
    print("ERROR: PyYAML required"); sys.exit(2)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PY = 'python' if os.name == 'nt' else 'python3'       # the interpreter as it is named where this runs
# WHAT A BEAN SAYS IS SHOWN, NEVER OBEYED: a title, a transaction's `what`, a key — each is printed through
# bin/stale.py's one escaper, and every line through its guard, so a character that controls a terminal (an ESC
# sequence that climbs a line and rewrites a debt, or conceals every line after it) is printed as its escape — and a
# line feed too, which in a key or a name printed a line of the bean's own making.
esc = dmstale.esc


def emit(line=''):
    """ONE line, through the guard: every control character in it escaped, a line feed among them (stale.say)."""
    print(dmstale.say(line))

# WHO BEARS A TRANSACTION, AND IN WHAT SHARES. The law's `sums` rule says which attribute is the whole and which the
# parts; it has no construct that says "this attribute bears the cost, in these whole-number shares", so this is the
# one place the tool names attributes of the law — the attribute and its share. Who a bearer IS is read like a payer:
# the attribute of its entries that is a key of the parties; what a share may be, from the pattern the law gives it.
# PROPOSED, NOT RATIFIED (a change to the law, class G, for a person): `sums: {whole: [charged, amount],
# parts: paid_by.amount, borne: borne_by.share}`, after which these two names leave this file and a garden's own term
# that bears in shares is read the same way.
BEARING, SHARE = 'borne_by', 'share'


class NotAGarden(Exception):
    pass


def law():
    """The law the garden runs, as the readers of a clause take it: a clause's form and how it runs out, every unit (a
    currency among them, with its digits), every positioning system (bin/garden.py `law_tables`, the way bin/stale.py
    asks it). Only a garden has a law in force: without its GARDEN.md there is nothing here to read."""
    if not os.path.exists(os.path.join(ROOT, 'GARDEN.md')):
        raise NotAGarden(f"not in a garden (no GARDEN.md at {ROOT}) — run the copy of this tool in a garden's bin/")
    import garden as dmgarden
    t = dmgarden.law_tables(ROOT)
    return t['TERMS'], t['UNITS'], t['SYSTEMS']


def _in(rec):
    return (rec or {}).get('in') if isinstance(rec, dict) else None


def _keyed(sch, attr):
    """(field, parties-term) — the field of `attr`'s entries that is a key of a parties term: who paid, who bears."""
    fields = (_in((sch.get('attrs') or {}).get(attr)) or {}).get('entries') or {}
    return next(((f, _in(r).get('key_of')) for f, r in fields.items()
                 if isinstance(_in(r), dict) and _in(r).get('key_of')), (None, None))


def money_terms(terms):
    """[(term, rule)] for every term whose schema declares `sums`: its whole, its parts, and the parties they name."""
    out = []
    for name, t in sorted(terms.items()):
        sch = (t or {}).get('schema') or {}
        # the rule of what moved: the one whose whole is an attribute of the entry and which groups its parts by no code
        rule = next((r for r in (sch.get('sums') if isinstance(sch.get('sums'), list) else [sch.get('sums')])
                     if isinstance(r, dict) and not isinstance(r.get('whole'), dict) and not r.get('per')), None)
        if not isinstance(rule, dict):
            continue
        wholes = rule.get('whole') if isinstance(rule.get('whole'), list) else [rule.get('whole')]
        pattr, _, pfield = str(rule.get('parts') or '').partition('.')
        party = _keyed(sch, pattr)
        # WHEN IT HAPPENED: the attribute the law types as a date — found by its type, so a garden's term that names
        # its day otherwise is read the same way.
        dates = [a for a, r in (sch.get('attrs') or {}).items()
                 if isinstance(_in(r), dict) and _in(r).get('type') == 'position']
        said_as = [a for a, r in (sch.get('attrs') or {}).items() if isinstance(r, dict) and r.get('required') and _in(r) == 'prose']
        share = ((_in((sch.get('attrs') or {}).get(BEARING)) or {}).get('entries') or {}).get(SHARE)
        out.append((name, {'wholes': [w for w in wholes if w], 'parts': pattr, 'part_amount': pfield,
                           'party': party[0], 'parties': party[1], 'dates': dates, 'said_as': said_as,
                           'bearer': _keyed(sch, BEARING)[0], 'schema': sch,
                           'share_pattern': _in(share).get('pattern') if isinstance(_in(share), dict) else None}))
    return out


def party_refs(terms, names):
    """{parties-term: the attribute of its entries that is a `ref` to the party's bean} — `who`, as the law declares it."""
    out = {}
    for name in names:
        attrs = (((terms.get(name) or {}).get('schema') or {}).get('attrs') or {})
        out[name] = next((a for a, r in attrs.items() if _in(r) == 'ref'), None)
    return out


def clause_terms(terms, parties_terms):
    """[(term, schema)] for every term that FALLS DUE BETWEEN PARTIES: it declares an `expiry`, and an attribute of it
    is a key of a parties term. Read from the law, so a garden's own kind of obligation is listed the same way."""
    out = []
    for name, t in sorted(terms.items()):
        sch = (t or {}).get('schema') or {}
        if not isinstance(sch.get('expiry'), dict) or dmform.scope_of(sch) != 'entry':
            continue
        keyed = {_in(r).get('key_of') for r in (sch.get('attrs') or {}).values() if isinstance(_in(r), dict)}
        if keyed & set(parties_terms):
            out.append((name, sch))
    return out


def count_of(q):
    """A count, exactly — or None. Only a whole number or a decimal string is read, by the gate's own pattern (one
    sign, ASCII digits, no exponent): anything else — a float above all — has already lost what it lost."""
    return read_count(q)[0]


def read_count(q):
    """(the count exactly, or None; why it is not read, or ''). A count longer than a count may be is refused by
    bin/units.py with the reason, and the reason is kept for the NOTE — never a traceback that ends the reading."""
    try:
        return (dmunits.exact(q.get('count')) if isinstance(q, dict) else None), ''
    except ValueError as e:
        return None, f" ({e})"


def read_share(s, pattern):
    """A bearer's share as a whole number of parts, or None: what the law's pattern for a share admits (the gate's own
    reading), a positive whole number, and no longer than a count may be (bin/units.py's DIGITS). `yes` is not a
    share, nor is `1.5`, nor five thousand digits — each of those once ended the reading in a traceback, or was read as
    something nobody wrote."""
    if isinstance(s, bool) or not isinstance(s, (int, str)):
        return None
    try:
        text = str(s)
        if pattern and not re.fullmatch(pattern, text):
            return None
        n = int(text) if text.isascii() and text.isdigit() and len(text) <= dmunits.DIGITS else None
    except (ValueError, re.error):              # an int too long for Python to write out; a pattern it cannot read
        return None
    return n if n is not None and n >= 1 else None


def digits_of(unit, units):
    d = (units.get(str(unit)) or {}).get('digits')
    return int(d) if isinstance(d, (int, str)) and str(d).isdigit() else None


def amount(x, unit, units):
    """(text, uneven) — an amount EXACTLY. As a decimal when it comes out even in the currency's decimal places; as
    the fraction it is when it does not, with `uneven` set so the reader is told. Never rounded."""
    d = digits_of(unit, units)
    if d is not None and (x * 10 ** d).denominator != 1:
        return f"{x.numerator}/{x.denominator}", True
    return dmunits.show(x), False


def said(x, unit, units, sign=False, note=True):
    """An amount and its unit, in words, with the note an uneven one needs (or without it, where a list of amounts
    carries one note for all of them — `uneven_note`)."""
    text, uneven = amount(x, unit, units)
    if sign and x > 0:
        text = '+' + text
    return f"{text} {unit}" + (_uneven_words(unit, units) if uneven and note else '')


def _uneven_words(unit, units):
    return f" (does not come out even in {unit}'s {digits_of(unit, units)} places — who takes the remainder is a clause)"


def uneven_note(xs, unit, units):
    """One line for every amount of a list that does not come out even, or None."""
    odd = [amount(x, unit, units)[0] for x in xs if amount(x, unit, units)[1]]
    return f"{', '.join(odd)} {unit}{_uneven_words(unit, units)}" if odd else None


def _list(v):
    """`in: {entries: …}` holds a list of entries, or one mapping. Anything else is one entry that is not a mapping —
    kept, so that the reader is told of it rather than find it gone."""
    return v if isinstance(v, list) else [] if v is None else [v]


def not_an_entry(v):
    """What a list of entries holds in an entry's place, in the reader's words: `an empty entry` for `- ` or `null`, `a
    list [sam]` for a list, and anything else as it is written, in backticks (`sam`) — never Python's `None` or
    `['sam']`, which nobody wrote."""
    if v is None:
        return "an empty entry"
    return f"a list {dmstale.brief(v)}" if isinstance(v, (list, tuple)) else dmstale.brief(v, quote=True)


def read_transaction(key, e, rule, units):
    """One transaction, read: {whole, unit, paid, borne, priced, notes}. `paid` and `borne` are None when it cannot be
    read exactly, and `notes` then say why — a figure left out is said to be left out, never guessed at."""
    tx = {'key': key, 'what': ' — '.join(str(e[a]) for a in rule['said_as'] if e.get(a) is not None),
          'day': next((e[a] for a in rule['dates'] if e.get(a) is not None), None),
          'notes': [], 'paid': None, 'borne': None, 'whole': None, 'unit': None, 'priced': None}
    wattr = next((w for w in rule['wholes'] if e.get(w) is not None), None)
    whole = e.get(wattr) if wattr else None
    W, why = read_count(whole)
    if W is None:
        tx['notes'].append(f"its {wattr or 'amount'} is not a count this can read exactly{why} — left out")
        return tx
    unit = str(whole.get('unit'))
    tx['whole'], tx['unit'] = W, unit
    # THE RATE A STATEMENT IMPLIES: priced in one currency, charged in another. Read exactly and shown, never stored.
    for other in rule['wholes']:
        o = e.get(other)
        if other != wattr and isinstance(o, dict) and str(o.get('unit')) != unit and count_of(o):   # a zero price implies no rate
            tx['priced'] = (count_of(o), str(o.get('unit')))
    parts = _list(e.get(rule['parts']))
    odd = [p for p in parts if not isinstance(p, dict)]
    if odd:
        # A PART THAT IS NOT AN ENTRY IS NOT DROPPED IN SILENCE: `paid_by: [sam, {party: ali, …}]` read as "paid by ali"
        # was a total that left sam out without a word. The gate refuses it; the working tree may still hold it.
        tx['notes'].append(f"{rule['parts']} holds {not_an_entry(odd[0])}, which is not an entry "
                           f"({{{rule['party']}, {rule['part_amount']}}}) — left out until it is one")
        return tx
    unnamed = [p for p in parts if not isinstance(p.get(rule['party']), str) or not p.get(rule['party'])]
    if unnamed:
        # AN ENTRY THAT NAMES NO PARTY OWES AND IS OWED NOTHING: read, its money was booked to a party called `None`
        # or `['sam']`, which nobody wrote. A party is one key of the agreement's parties, written as text.
        tx['notes'].append(f"{rule['parts']} holds an entry that names no {rule['party']} as text "
                           f"({dmstale.brief(unnamed[0], quote=True)}) — left out until it names one")
        return tx
    stated = [(p.get(rule['party']), p.get(rule['part_amount'])) for p in parts]
    if not stated:
        tx['notes'].append("nobody is recorded as having paid it — left out")
        return tx
    paid = {}
    if len(stated) == 1 and stated[0][1] is None:
        paid[str(stated[0][0])] = W                       # a single payer who states no amount paid the whole
    else:
        for who, q in stated:
            c, why = read_count(q)
            if q is None or c is None:
                tx['notes'].append(f"how much {esc(who)} paid is not known exactly{why} — left out until it is")
                return tx
            if str(q.get('unit')) != unit:
                tx['notes'].append(f"{esc(who)} paid in {esc(q.get('unit'))} and the whole is in {esc(unit)} — left out; "
                                   f"a payment in another currency is a transaction of its own, or `charged`")
                return tx
            paid[str(who)] = paid.get(str(who), Fraction(0)) + c
        if sum(paid.values()) != W:
            tx['notes'].append(f"what was paid adds up to {said(sum(paid.values()), unit, units)} and the whole is "
                               f"{said(W, unit, units)} — left out; the parts of a whole add up to it")
            return tx
    if W == 0 and any(paid.values()):
        # A WHOLE OF NOTHING WITH PARTS THAT ARE SOMETHING: each bearer's share of a payer's part is in proportion to
        # the whole, and there is no proportion to nothing. Read, it would move the positions and owe nobody anything.
        tx['notes'].append(f"its whole is 0 {unit} and what was paid is not — no share of nothing can be read; left out. "
                           f"Money that passed from one party to another is a transaction paid by one and borne by the other")
        return tx
    shares = {}
    for b in _list(e.get(BEARING)):
        if not isinstance(b, dict):
            tx['notes'].append(f"{BEARING} holds {not_an_entry(b)}, which is not an entry "
                               f"({{{rule['bearer']}, {SHARE}}}) — left out until it is one")
            return tx
        if not isinstance(b.get(rule['bearer']), str) or not b.get(rule['bearer']):
            tx['notes'].append(f"{BEARING} holds an entry that names no {rule['bearer']} as text "
                               f"({dmstale.brief(b, quote=True)}) — left out until it names one")
            return tx
        who, s = b[rule['bearer']], b.get(SHARE)
        if s is None:
            tx['notes'].append(f"{esc(who)} is named as bearing it and names no {SHARE} — left out until it does")
            return tx
        n = read_share(s, rule.get('share_pattern'))
        if n is None:
            tx['notes'].append(f"{esc(who)}'s {SHARE} {dmstale.brief(s, quote=True)} is not a whole number of parts as the "
                               f"law writes one — left out")
            return tx
        shares[who] = shares.get(who, 0) + n
    tx['paid'] = paid
    if not shares:
        tx['borne'] = dict(paid)                           # no bearers: whoever paid it bears it
    else:
        total = sum(shares.values())
        tx['borne'] = {p: Fraction(W * s, total) for p, s in shares.items()}
    return tx


def owed(tx):
    """{(debtor, creditor): amount} for one transaction: each bearer owes each payer its share of what that payer put
    in. Summed over creditors, a party's debts less its credits are exactly its position — paid less borne."""
    out = {}
    if tx['paid'] is None or not tx['whole']:
        return out
    for debtor, b in tx['borne'].items():
        for creditor, p in tx['paid'].items():
            if debtor != creditor:
                out[(debtor, creditor)] = out.get((debtor, creditor), Fraction(0)) + Fraction(b * p, tx['whole'])
    return out


def net(pairs):
    """[(debtor, creditor, amount)] — the two directions between each pair set against each other, largest first."""
    done, out = set(), []
    for (a, b) in sorted(pairs):
        if (a, b) in done or (b, a) in done:
            continue
        done.add((a, b))
        x = pairs.get((a, b), Fraction(0)) - pairs.get((b, a), Fraction(0))
        if x > 0:
            out.append((a, b, x))
        elif x < 0:
            out.append((b, a, -x))
    return sorted(out, key=lambda r: (-r[2], r[0], r[1]))


def load_beans():
    """({bean id: front matter}, {file stem: why it was not read}) — a bean that does not parse is not skipped in
    silence: whatever it records is missing from every total, and the reader is told which file and why."""
    beans, unread = {}, {}
    for f in dmgarden.paths(ROOT, 'beans'):
        stem = os.path.splitext(os.path.basename(f))[0]
        head, _ = dmparse.read(f)
        if head is None:
            unread[stem] = "it has no front matter"
            continue
        try:
            fm = dmparse.loads(head) or {}
        except Exception as e:
            unread[stem] = f"its front matter does not parse ({str(e).splitlines()[0] if str(e) else type(e).__name__})"
            continue
        if isinstance(fm, dict) and fm.get('bean'):
            beans[str(fm['bean'])] = fm
    return beans, unread


def _conflict(v):
    return dmstale.conflicted(v) is not None


def _differ(sides):
    """The attributes on which the sides of a disagreement differ, in words."""
    keys = sorted({str(k) for x in sides if isinstance(x, dict) for k in x})
    return [k for k in keys if len({repr(x.get(k)) if isinstance(x, dict) else repr(x) for x in sides}) > 1]


def _ref_bean(p, ref):
    r = p.get(ref) if isinstance(p, dict) and ref else None
    return str(r.get('bean')) if isinstance(r, dict) and r.get('bean') else None      # the law's ref form: {bean: <id>}


def read_agreement(bid, fm, mterms, cterms, prefs, units):
    """Everything this tool reads of one agreement: its parties, its transactions per currency, its clauses."""
    ag = {'bean': bid, 'title': fm.get('title'), 'parties': {}, 'txs': [], 'owed': {}, 'position': {}, 'notes': [],
          'clauses': [], 'pending': [], 'disputed': [], 'left_out': [], 'maybe': set(), 'fm': fm}
    # WHAT IS LEFT OUT OF A TOTAL, and why — each (what, why) — so a net across agreements can say which of them it
    # could not read whole, and `maybe`: the beans a party in dispute may be, so an agreement between two parties is
    # not passed over in silence because who one of them is waits for a person.
    for pt, ref in prefs.items():
        held = fm.get(pt)
        if _conflict(held):
            ag['notes'].append(f"`{pt}` holds a merge conflict as a whole — no party is read until a person chooses")
            ag['left_out'].append((f"`{pt}`", "holds a merge conflict as a whole, so no party is read"))
            ag['maybe'] |= {_ref_bean(p, ref) for x in dmstale.conflicted(held) if isinstance(x, dict)
                            for p in x.values()} - {None}
            continue
        for k, p in (held.items() if isinstance(held, dict) else []):
            sides = dmstale.conflicted(p)
            if sides is None:
                ag['parties'][str(k)] = _ref_bean(p, ref)
                continue
            # ONE PARTY IN DISPUTE (the parties merge member by member): where every side names the same bean, who the
            # party is stands, and only what the sides differ on waits for a person.
            who = {_ref_bean(x, ref) for x in sides}
            ag['parties'][str(k)] = next(iter(who)) if len(who) == 1 else None
            ag['notes'].append(f"party {esc(k)} holds a merge conflict, differing in: "
                               f"{', '.join(map(esc, _differ(sides))) or 'form'} — "
                               + ("who it is agrees, so it is read" if ag['parties'][str(k)] else
                                  "the sides name different beans, so it is read as nobody until a person chooses"))
            if not ag['parties'][str(k)]:
                ag['maybe'] |= who - {None}
                ag['left_out'].append((f"party {esc(k)}", "the sides of its merge conflict name different beans, so it is "
                                                     "read as nobody"))
    for term, rule in mterms:
        held = fm.get(term)
        if _conflict(held):
            ag['notes'].append(f"`{term}` holds a merge conflict nobody has resolved — nothing in it is read until a "
                               f"person chooses")
            ag['left_out'].append((f"`{term}`", "holds a merge conflict as a whole, so nothing in it is read"))
            continue
        items = list(held.items()) if isinstance(held, dict) else list(enumerate(held)) if isinstance(held, list) else []
        for k, e in items:
            sides = dmstale.conflicted(e)
            if sides is not None:
                ag['txs'].append({'key': k, 'whole': None, 'paid': None, 'borne': None, 'notes': [
                    f"holds a merge conflict — {len(sides)} sides, differing in: "
                    f"{', '.join(map(esc, _differ(sides))) or 'form'}; "
                    f"not read until a person chooses"]})
            elif not isinstance(e, dict):
                # AN ENTRY THAT IS NOT ONE is said, as every other thing not read is — never skipped in silence
                ag['txs'].append({'key': k, 'whole': None, 'paid': None, 'borne': None, 'notes': [
                    f"is {not_an_entry(e)}, not an entry of `{term}` — left out"]})
            else:
                ag['txs'].append(read_transaction(k, e, rule, units))
            tx = ag['txs'][-1]
            if tx['paid'] is None:
                ag['left_out'].append((f"transaction {esc(k)}", '; '.join(tx['notes'])))
                continue
            cur = tx['unit']
            for (d, c), x in owed(tx).items():
                ag['owed'].setdefault(cur, {})[(d, c)] = ag['owed'].setdefault(cur, {}).get((d, c), Fraction(0)) + x
            pos = ag['position'].setdefault(cur, {})
            for p, x in tx['paid'].items():
                pos[p] = pos.get(p, Fraction(0)) + x
            for p, x in tx['borne'].items():
                pos[p] = pos.get(p, Fraction(0)) - x
    for term, sch in cterms:
        held = fm.get(term)
        decl = sch.get('expiry') or {}
        if _conflict(held):
            ag['notes'].append(f"`{term}` holds a merge conflict as a whole — no clause is read until a person chooses")
            continue
        items = list(held.items()) if isinstance(held, dict) else list(enumerate(held)) if isinstance(held, list) else []
        for k, e in items:
            sides = dmstale.conflicted(e)
            if sides is not None:
                # NEITHER IN FORCE NOR MET: one side may say `met` and the other not, and which is so is a person's call.
                # Listed apart, with what the sides differ on, so it is neither silently dropped nor silently owed.
                ag['disputed'].append((term, k, sides))
            elif isinstance(e, dict) and not dmstale.silenced(e, decl):
                try:
                    holds = dmstale.condition_holds(fm, e, decl)
                except dmstale.Unreckoned as why:
                    holds, e = None, dict(e, **{'@note': str(why)})
                (ag['pending'] if holds is False else ag['clauses']).append((term, k, e, sch))
    return ag


def _when(n, today):
    d = n - today
    return 'today' if d == 0 else f"in {d} day{'s' if d != 1 else ''}" if d > 0 else f"{-d} day{'s' if d != -1 else ''} ago"


def clause_lines(term, key, e, sch, units, systems, today, fm=None):
    """A clause in words: its own sentence, then every attribute the law declares for it, read by its domain — who,
    to whom, how much, when it falls due and next falls due, the condition, the window — then what is not yet known,
    what its stance means, each occurrence, and how much of an allowance is used. The roles of `due`, the condition,
    the relative position, the window and the stance are the law's (`expiry`), never names kept here."""
    form = dmform.attribute_form({}, sch)
    decl = sch.get('expiry') or {}
    due, rep = decl.get('attr'), decl.get('repeats')
    cond, rel, lapse = decl.get('condition'), decl.get('relative'), decl.get('lapses')
    stance = dmstale.stance_of(e, decl, sch)
    occurs = e.get('each') is not None
    # ITS OWN SENTENCE FIRST: the attributes the law requires in prose (`what`), as its parties would say it.
    heading = [a for a, r in (sch.get('attrs') or {}).items()
               if form['attrs'].get(a, {}).get('required') and _in(r) == 'prose' and e.get(a) is not None]
    head = f"    {esc(key)}" + ''.join(f"  \"{esc(e[a])}\"" for a in heading)
    facts, unknown, asides = [], [], []
    for a, rec in (sch.get('attrs') or {}).items():
        f = form['attrs'].get(a, {})
        v = e.get(a)
        if a in heading or a == rep or a in ('each', 'of', 'used_by'):
            continue
        if 'aspect' in f:
            facts.append(dmstale.brief(v if v is not None else (f['aspect'] or {}).get('default') or '—'))
        elif v is None:
            # A CLAUSE IN FORCE BY A CONDITION, BY A RELATIVE POSITION OR BY ITS OCCURRENCES has no due date to be missing.
            if ('quantity' in f and stance in (None, 'required')) or \
                    (a == due and e.get(cond) is None and e.get(rel) is None and not occurs and stance in (None, 'required')):
                unknown.append(a)
        elif a == cond:
            if isinstance(v, dict) and v.get('said') is not None:
                facts.append(f"in force when: \"{esc(v['said'])}\"")
            elif isinstance(v, dict) and v.get('selection') is not None:
                facts.append(f"in force while the reading {esc(v['selection'])} holds")
            else:
                facts.append(f"in force when: {dmstale.brief(v, 200, quote=True)}")
        elif a == rel and isinstance(v, dict):
            text = f"falls due {dmstale.rel_words(v)}"
            if v.get('from') != '@occurrence':
                try:
                    n = dmstale.relative_day(v, fm or {}, None, systems, units)
                    text += f" — {dmstale.show_day(n)} ({_when(n, today)})"
                except dmstale.Unreckoned as why:
                    text += f" (not walked here: {why})"
            facts.append(text)
        elif a == lapse and isinstance(v, dict):
            text = f"holds within {dmstale.extent_words(v)}"
            try:
                n = dmstale.day_of(v.get('to')) if v.get('to') is not None else None
                text += f" — lapses after {dmstale.show_day(n)} ({_when(n, today)})" if n is not None else ''
            except (ValueError, dmcal.NotByRule):
                pass
            facts.append(text)
        elif a == 'by_role':
            facts.append(f"by every party whose role is {esc(v)}")
        elif 'quantity' in f:
            c, why = read_count(v)
            facts.append(f"{a} " + (said(c, v.get('unit'), units) if c is not None else
                                    f"{dmstale.brief(v.get('count') if isinstance(v, dict) else v, quote=True)}"
                                    f"{' ' + dmstale.brief(v.get('unit')) if isinstance(v, dict) else ''} "
                                    f"(not a count this reads exactly{why})"))
        elif a == due:
            text, asides = due_words(a, v, e.get(rep) if rep else None, systems, today)
            facts.append(text)
        elif 'key_of' in f or 'values' in f or 'type' in f:
            facts.append(f"{a} {dmstale.day_words(v)}")
        elif 'recurrence' in f:
            facts.append(f"{a} {dmstale.describe(v)}")
        elif 'extent' in f:
            facts.append(f"{a} {dmstale.extent_words(v)}")
        else:
            facts.append(f"{a}: \"{esc(v)}\"")
    lines = [head, "        " + ' · '.join(facts)]
    # WHAT ITS STANCE MEANS (N5): a permission is never owed, a prohibition never paid.
    if stance == 'permitted':
        lines.append("        a permission: the party may — nothing is owed by it")
    elif stance == 'forbidden':
        lines.append("        a prohibition: the party must not — nothing is owed by it")
    elif stance == 'omissible':
        lines.append("        the party need not — nothing is owed by it")
    if unknown:
        lines.append("        not yet known: " + ', '.join(unknown))
    if e.get('@note'):
        lines.append(f"        NOTE {esc(e['@note'])}")
    if occurs:
        lines += occurrence_lines(key, e, decl, units, systems, today, fm or {}, stance)
    if e.get('within') is not None and e.get('used_by') is not None:
        lines += allowance_lines(key, e, sch, units, fm or {}, today)
    return lines + [f"        NOTE {n}" for n in asides]


def _share(q, units):
    """(Fraction, None) when `q` is a ratio (percent, basis point) — the share of a whole it names, exactly — else
    (None, its unit)."""
    c, _why = read_count(q)
    row = units.get(str(q.get('unit'))) if isinstance(q, dict) else None
    if c is not None and isinstance(row, dict) and row.get('quantity') == 'ratio' and isinstance(row.get('factor'), (list, tuple)):
        return c * Fraction(*row['factor']), None
    return None, (q.get('unit') if isinstance(q, dict) else None)


def settlements(fm, clause):
    """{occurrence: [(amount Fraction | None, unit, transaction key)]} — what the bean's transactions `settles` of a
    clause. A `settles` entry that states no amount, alone in its transaction, settles the transaction's whole."""
    out = {}
    for tk, t in (fm.get('transactions') or {}).items() if isinstance(fm.get('transactions'), dict) else []:
        xs = [x for x in (t.get('settles') or []) if isinstance(x, dict)] if isinstance(t, dict) else []
        for x in xs:
            if x.get('clause') != clause:
                continue
            q = x.get('amount') if x.get('amount') is not None else (t.get('amount') if len(xs) == 1 else None)
            c, _ = read_count(q) if isinstance(q, dict) else (None, '')
            out.setdefault(str(x.get('occurrence')), []).append((c, q.get('unit') if isinstance(q, dict) else None, tk))
    return out


def occurrence_lines(key, e, decl, units, systems, today, fm, stance):
    """Each occurrence of an `each` clause: when it entered, what is owed for it, what was settled, what is outstanding,
    and when it fell due — each figure exact, each one not read said to be."""
    import reckon as dmreckon
    try:
        occ = dmreckon.occurrences(fm.get('bean'), key, root=ROOT)
    except dmreckon.Refused as why:
        return [f"        NOTE its occurrences cannot be read: {esc(why)}"]
    out = [f"        occurs for each member of {esc(e['each'])}: {len(occ)} occurrence{'s' if len(occ) != 1 else ''}"]
    paid = settlements(fm, key)
    rel = e.get(decl.get('relative')) if decl.get('relative') else None
    share, per = _share(e.get('amount'), units) if isinstance(e.get('amount'), dict) else (None, None)
    g = dmreckon.Garden(ROOT)
    totals = {}
    for member, at in occ:
        bits = [f"entered {dmstale.day_words(at)}" if at else "when it entered is not read"]
        owed_, unit = None, None
        if stance not in (None, 'required'):
            pass                                         # a permission occurs, and owes nothing
        elif share is not None and e.get('of'):
            bean, _, path = member.partition(':')
            node = g.fm.get(bean) or {}
            if path:
                found = dmreckon.walk(g, node, path, at=bean)
                node = found[0][0] if len(found) == 1 else None
            try:
                vals = [x for x, _w in dmreckon.walk(g, node or {}, e['of'], at=bean)] if node is not None else []
            except dmreckon.Refused as why:
                vals, bits = [], bits + [f"`of` not read: {esc(why)}"]
            c, _ = read_count(vals[0]) if len(vals) == 1 and isinstance(vals[0], dict) else (None, '')
            if c is None:
                bits.append(f"what it is a share of is not read ({len(vals)} value{'s' if len(vals) != 1 else ''} at `of`)")
            else:
                owed_, unit = c * share, str(vals[0].get('unit'))
                bits.append(f"owed {said(owed_, unit, units)} ({dmstale.brief(e['amount'].get('count'))} "
                            f"{dmstale.brief(e['amount'].get('unit'))} of {said(c, unit, units)})")
        elif isinstance(e.get('amount'), dict) and share is None:
            owed_, _w = read_count(e['amount'])
            unit = per
            if owed_ is not None:
                bits.append(f"owed {said(owed_, unit, units)}")
        got = paid.get(member, [])
        if got:
            known = [c for c, u, _t in got if c is not None and (unit is None or str(u) == unit)]
            if len(known) != len(got):
                bits.append("a settlement's amount is not read exactly (" + ', '.join(t for _c, _u, t in got) + ")")
            else:
                p = sum(known, Fraction(0))
                bits.append(f"settled {said(p, unit, units) if unit else dmunits.show(p)} by "
                            + ', '.join(esc(t) for _c, _u, t in got))
                if owed_ is not None:
                    bits.append(f"outstanding {said(owed_ - p, unit, units)}")
                    totals[unit] = totals.get(unit, Fraction(0)) + owed_ - p
        elif owed_ is not None:
            bits.append(f"outstanding {said(owed_, unit, units)}")
            totals[unit] = totals.get(unit, Fraction(0)) + owed_
        if isinstance(rel, dict) and rel.get('from') == '@occurrence' and at:
            try:
                n = dmstale.relative_day(rel, fm, at, systems, units)
                bits.append(f"{'fell' if n <= today else 'falls'} due {dmstale.show_day(n)} ({_when(n, today)})")
            except dmstale.Unreckoned as why:
                bits.append(f"when it falls due is not walked here: {esc(why)}")
        out.append(f"          {esc(member)}  " + ' · '.join(bits))
    for unit, x in sorted(totals.items()):
        out.append(f"        outstanding in all: {said(x, unit, units)}")
    return out


def allowance_lines(key, e, sch, units, fm, today):
    """`used X of <amount> within <window> ending <day>` (N9): read by bin/reckon.py over the entries `used_by`
    holds, from the attribute their term declares an extent or a day — named by the law, never guessed."""
    import reckon as dmreckon
    try:
        g = dmreckon.Garden(ROOT)
        sel = (fm.get('selections') or {}).get(e['used_by']) if ':' not in str(e['used_by']) else None
        term = str((sel or {}).get('steps', [{}])[0].get('entries') or '').split('.')[0] if sel else ''
        attrs = ((law()[0].get(term) or {}).get('schema') or {}).get('attrs') or {}
        cand = [a for a, r in attrs.items() if _in(r) == 'extent' or (isinstance(_in(r), dict) and
                                                                     _in(r).get('type') == 'position')]
        if len(cand) != 1:
            return [f"        NOTE how much of the allowance is used is not read: the entries of `{esc(term)}` hold "
                    f"{len(cand)} extents or days ({', '.join(cand) or 'none'}), where one is read"]
        day = datetime.date.fromordinal(today).isoformat()
        v, _lines = dmreckon.used(fm.get('bean'), key, cand[0], at=day, root=ROOT)
    except dmreckon.Refused as why:
        return [f"        NOTE how much of the allowance is used is not read: {esc(why)}"]
    amt, _ = read_count(e.get('amount')) if isinstance(e.get('amount'), dict) else (None, '')
    of = f"{dmunits.show(amt)} {e['amount'].get('unit')}" if amt is not None else 'an amount not yet known'
    used_ = f"{dmunits.show(v.v)} {v.unit}"
    over = amt is not None and v.v > amt
    return [f"        used {used_} of {of} within {dmstale.extent_words(e['within'])} ending {day}"
            + (" — OVER the allowance" if over else '')]


def due_words(attr, v, rec, systems, today):
    """(text, notes) — when a clause falls due and, for one that repeats, when it falls due NEXT, walked by
    bin/stale.py; the notes name each cell the walk skipped on the way to it (a month without the day named)."""
    shown = dmstale.day_words(v)
    try:
        first = dmstale.day_of(v)
    except dmcal.Unplaced:
        return f"{attr} {shown} — placed by what it follows, on no day this can reckon", []
    except (ValueError, dmcal.NotByRule) as why:
        return f"{attr} {shown} ({why})", []
    if not isinstance(rec, dict):
        return f"{attr} {shown} ({_when(first, today)})", []
    skipped, notes = [], []
    fw = dmstale.from_words(first, rec, attr, v)
    try:
        day, i, times, ended = dmstale.next_due(first, rec, today, systems, skipped=skipped)
    except dmstale.Unreckoned as why:
        return (f"{attr} {shown}, then {dmstale.describe(rec)} — the next occurrence cannot be walked here: {why}",
                [fw] if fw else [])
    return (f"{attr} {shown}, then {dmstale.describe(rec)} — {'the last was' if ended else 'next'} "
            f"{dmstale.show_day(day, rec, systems, notes=notes, written=v)} ({_when(day, today)}), {dmstale.nth(i, times)}",
            notes + ([] if ended else [dmstale.skip_words(c) for c in skipped]) + ([fw] if fw else []))


def title_words(t):
    """An agreement's title as a reader is shown it: its text, escaped; a title two gardens disagree on as that —
    never the Python spelling of the record the merge left (`{'conflict': [...]}`); anything else as a bean writes it."""
    sides = dmstale.conflicted(t)
    if sides is not None:
        return f"(its title is in a merge conflict, {len(sides)} sides, until a person chooses)"
    return esc(t) if isinstance(t, str) else dmstale.brief(t, 120, quote=True)


def print_agreement(ag, units, systems, today):
    emit(f"== {esc(ag['bean'])}" + (f" — {title_words(ag['title'])}" if ag.get('title') is not None else ''))
    if ag['parties']:
        emit("   parties: " + ', '.join(f"{esc(k)}" + (f" [[{esc(b)}]]" if b and b != k else '')
                                       for k, b in sorted(ag['parties'].items())))
    for pt in ('parties',):
        for k, p in (ag['fm'].get(pt) or {}).items() if isinstance(ag['fm'].get(pt), dict) else []:
            if isinstance(p, dict) and p.get('acting_for'):
                emit(f"   {esc(k)} acts for {esc(p['acting_for'])}: what it does binds {esc(p['acting_for'])} (N13)")
            if isinstance(p, dict) and p.get('declined'):
                emit(f"   {esc(k)} declined on {dmstale.day_words(p['declined'])} (N14)")
    for n in ag['notes']:
        emit(f"   NOTE {n}")
    if ag['txs']:
        emit(f"   transactions ({len(ag['txs'])}):")
    for tx in ag['txs']:
        if tx['whole'] is None:
            emit(f"     {esc(tx['key'])}  — " + '; '.join(tx['notes']))
            continue
        line = f"     {esc(tx['key'])}" + (f"  {dmstale.day_words(tx['day'])}" if tx.get('day') else '') + \
            f"  {said(tx['whole'], tx['unit'], units)}"
        if tx['paid'] is not None:
            line += "  paid by " + ', '.join(f"{esc(p)}" + ('' if len(tx['paid']) == 1 else f" {said(x, tx['unit'], units)}")
                                             for p, x in sorted(tx['paid'].items()))
            line += ("  · borne by " + ', '.join(f"{esc(p)} {said(x, tx['unit'], units, note=False)}"
                                                for p, x in sorted(tx['borne'].items()))
                     if tx['borne'] != tx['paid'] else "  · borne by whoever paid it")
        emit(line + (f"  \"{esc(tx['what'])}\"" if tx.get('what') else ''))
        if tx['priced']:
            c, u = tx['priced']
            rate = Fraction(tx['whole'], c)
            text = dmunits.show(rate)
            ap = dmunits.approx(rate) if '/' in text else None
            emit(dmunits.speakable(f"       priced {said(c, u, units)}, charged {said(tx['whole'], tx['unit'], units)}: "
                  f"{text} {tx['unit']} per {u}" + (f" (≈ {ap})" if ap else '') + " — a reading of the statement, never a stored rate"))
        odd = uneven_note(list(tx['borne'].values()), tx['unit'], units) if tx['borne'] else None
        for n in tx['notes'] + ([odd] if odd else []):
            emit(f"       NOTE {n}")
    for cur in sorted(ag['position']):
        pos = ag['position'][cur]
        emit(f"   {cur}  position (paid less borne): " + ' · '.join(f"{p} {said(x, cur, units, sign=True, note=False)}"
                                                                     for p, x in sorted(pos.items())))
        lines = net(ag['owed'].get(cur, {}))
        for d, c, x in lines:
            emit(f"   {d} owes {c} {said(x, cur, units)}")
        if not lines:
            emit(f"   {cur}: settled — nobody owes anybody")
    if ag['clauses']:
        emit(f"   clauses in force ({len(ag['clauses'])}):")
        for term, key, e, sch in ag['clauses']:
            for l in clause_lines(term, key, e, sch, units, systems, today, ag['fm']):
                emit(l)
    if ag['pending']:
        emit(f"   clauses not yet in force ({len(ag['pending'])}) — the reading that brings each into force does not hold:")
        for term, key, e, sch in ag['pending']:
            for l in clause_lines(term, key, e, sch, units, systems, today, ag['fm']):
                emit(l)
    if ag['disputed']:
        emit(f"   clauses in a merge conflict ({len(ag['disputed'])}) — neither in force nor met until a person chooses:")
        for term, key, sides in ag['disputed']:
            emit(f"    {esc(key)}  NOTE {len(sides)} sides, differing in: {', '.join(map(esc, _differ(sides))) or 'form'}")
    emit()


# ============================================================================ a garden of the core (v1 part 6)
def runs_core():
    import check                                 # the one reader of a garden's pin (bin/check.py)
    return check.runs_core(check.pin(ROOT))


def core_units():
    """The currencies of ISO 4217 with their decimal places (seed/knowledge/currencies.tsv), by their codes."""
    import csv
    out = {}
    try:
        with open(os.path.join(ROOT, 'seed', 'knowledge', 'currencies.tsv'), encoding='utf-8') as fh:
            for row in csv.DictReader((ln for ln in fh if not ln.startswith('#')), delimiter='\t'):
                out[row['code']] = {'unit': row['code'], 'digits': row.get('digits')}
    except OSError:
        pass
    return out


def core_agreement(b, G, units):
    """One bean of the core read as an agreement: what each `pay` gave and who `bear`s it, in the shape print_agreement
    prints — positions and debts per currency, every figure exact; a statement not read is a NOTE. Its clauses are its
    `can` statements and the figure each stands under, each read as today's clause is (`clause_lines`): when it falls
    due and next falls due, how it repeats, its notice, its window, an allowance, what it occurs for and what brings it
    into force — its form, `clause` (core/measures.py, v1 part 7). It reads what holds now: a share, a clause or a payment
    whose statement has ended counts for nothing more. Its parties are all who agreed, since who paid and owes is still
    one of them; and a payment a clause asked is no payment made, the clause ended or not (core 4.30)."""
    ag = {'bean': b.id, 'title': b.header.get('title'), 'parties': {}, 'fm': {}, 'notes': [], 'txs': [], 'asked': [],
          'position': {}, 'owed': {}, 'clauses': [], 'pending': [], 'disputed': [], 'left_out': [], 'maybe': set()}
    for _i, v, r in b.items:
        if v == 'agree' and 'held' not in r:
            for who in (r.get('by') if isinstance(r.get('by'), list) else [r.get('by')]):
                if isinstance(who, str):          # a party by its bean: who pays and bears is a bean in the core
                    ag['parties'][who] = who
    bears = {}
    for _i, v, r in b.current:
        if v == 'bear' and 'held' not in r and isinstance(r.get('of'), str):
            bears.setdefault(r['of'].split('#')[-1], []).append(r)
    # A PAYMENT A CLAUSE ASKS IS NOT A PAYMENT MADE: the `of` of a position on the permission square (the rent a lease
    # asks each month, an instalment) says what is to be paid. It is read as a payment is — its amount, who would pay
    # and who would bear it — and kept apart (`asked`), under its clause, never among what moved, where it was once
    # listed as paid: it moves no position, owes nothing, and leaves nothing out of a total.
    from core import measures
    asks = {r['of'] for _i, v, r in b.items if v in measures.FIGURE_PERMISSION and 'held' not in r
            and isinstance(r.get('of'), str) and '#' not in r['of']}
    n = {}
    for i, v, r in b.items:
        if v != 'pay':
            continue
        n[v] = n.get(v, 0) + 1
        key = r.get('id') if isinstance(r.get('id'), str) else f"pay@{n[v]}"
        if dmparse.ended(r):
            continue
        asked = r.get('id') in asks
        tx = {'key': key, 'what': r.get('note') or '', 'day': r.get('at'), 'notes': [], 'paid': None, 'borne': None,
              'whole': None, 'unit': None, 'priced': None}
        (ag['asked'] if asked else ag['txs']).append(tx)
        left = (lambda why: None) if asked else (lambda why: ag['left_out'].append((f"transaction {esc(key)}", why)))
        if 'held' in r:
            tx['notes'].append("is sealed: what it gave is read where it is held — left out")
            left(tx['notes'][-1])
            continue
        q = r.get('of')
        W, why = read_count(q if isinstance(q, dict) else {'count': q, 'unit': '1'})
        if W is None or not isinstance(r.get('by'), str):
            tx['notes'].append(f"what it gave is not a count this can read exactly{why} — left out" if W is None
                               else "who paid it is not named — left out")
            left(tx['notes'][-1])
            continue
        tx['whole'], tx['unit'], tx['paid'] = W, str(q.get('unit') if isinstance(q, dict) else '1'), {r['by']: W}
        ch = r.get('charged')                       # PRICED IN ONE CURRENCY, CHARGED IN ANOTHER (v1 part 12b): what moved
        C, _why = read_count(ch) if isinstance(ch, dict) else (None, '')     # is what it came to; the price beside it
        if C is not None and str(ch.get('unit')) != tx['unit'] and W:
            tx['priced'] = (W, tx['unit'])
            tx['whole'], tx['unit'], tx['paid'] = C, str(ch.get('unit')), {r['by']: C}
            W = C
        shares, bad = {}, None
        from core import shares as dmshares
        on, tx['source'] = dmshares.of_payment(G, b.id, r, bears.get(key, []))     # its own, else its agreement's
        for bb in on:
            s = bb.get('share')
            if s is None and len(on) > 1:
                bad = f"{esc(bb.get('by'))} is named as bearing it and names no share — left out until it does"
                break
            x = Fraction(1) if s is None else dmunits.exact(str(s.get('count') if isinstance(s, dict) else s))
            if x is None or x <= 0:
                bad = f"{esc(bb.get('by'))}'s share {dmstale.brief(s, quote=True)} is not read exactly — left out"
                break
            shares[str(bb.get('by'))] = shares.get(str(bb.get('by')), Fraction(0)) + Fraction(x)
        if bad:
            tx['notes'].append(bad)
            tx['paid'] = None
            left(bad)
            continue
        total = sum(shares.values())
        tx['shares'] = dict(shares)
        tx['borne'] = {p: Fraction(W * s, total) for p, s in shares.items()} if shares else dict(tx['paid'])
        if asked:
            continue
        cur = tx['unit']
        for (d, c), x in owed(tx).items():
            ag['owed'].setdefault(cur, {})[(d, c)] = ag['owed'].setdefault(cur, {}).get((d, c), Fraction(0)) + x
        pos = ag['position'].setdefault(cur, {})
        for p, x in tx['paid'].items():
            pos[p] = pos.get(p, Fraction(0)) + x
        for p, x in tx['borne'].items():
            pos[p] = pos.get(p, Fraction(0)) - x
    figs = {}
    for _i, v, r in b.current:
        if v in measures.FIGURE_PERMISSION and isinstance(r.get('of'), str):
            figs.setdefault(r['of'], []).append(v)
    views = measures.clauses_of(b, ROOT)
    for _i, v, r in b.current:
        if v == 'can' and 'held' not in r:
            ag['clauses'].append((r.get('id'), r, figs.get(r.get('id'), []), views.get(r.get('id'))))
    for key, e in views.items():                  # a position on the square of a statement that is no `can`
        if not any(c[0] == key for c in ag['clauses']):
            ag['clauses'].append((key, {'by': e.get('by'), 'of': e.get('what')},
                                  [{'required': 'obligatory'}.get(e.get('permission'), e.get('permission'))], e))
    from core import lines
    ag['fm'] = lines.view(b, G)                     # what a clause occurs for, and what each payment settles of it
    said = {}                                       # who acts for another, and who declined (v1 part 12b), as today's
    for _i, v, r in b.current:                      # parties said it, so one printer says both laws'
        if 'held' in r or not isinstance(r.get('by'), str):
            continue
        if v == 'represent' and isinstance(r.get('of'), str):
            said.setdefault(r['by'], {})['acting_for'] = r['of']
        if v == 'decline' and isinstance(r.get('at'), str):
            said.setdefault(r['by'], {})['declined'] = r['at']
    if said:
        ag['fm']['parties'] = said
    kept = sorted(k for k in (b.header.get('details') or {}) if k in ('transactions', 'obligations'))
    if kept:
        ag['notes'].append(f"`details` keeps {', '.join(kept)} — what no statement says (a payment with no payer the "
                           f"garden holds), named here and not read")
    return ag


FORM_SAYS = ('due', 'to', 'every', 'notice', 'falls_due', 'during', 'within', 'amount', 'used_by', 'each', 'of', 'when',
             'state', 'by_role', 'over')        # what a clause's view holds beside its words: read as today's clause


def core_print(ag, units):
    clauses = ag.pop('clauses')
    print_agreement(dict(ag, clauses=[]), units, {}, None)
    if clauses:
        try:
            terms, tunits, systems = law()          # today's reading of a clause (`clause_lines`), over its view
            sch = dict(((terms.get('clauses') or {}).get('schema')) or {})
        except Exception:
            sch, tunits, systems = None, units, {}
        today = datetime.date.today().toordinal()
        emit(f"   clauses ({len(clauses)}) — each `can`, and the figure it stands under:")
        for cid, r, figs, e in clauses:
            emit(f"    {esc(cid or 'can')}  {', '.join(figs) or 'no figure'}: {esc(r.get('by'))} — "
                 f"\"{esc(r.get('of'))}\"" + (f"  ({esc(r.get('note'))})" if r.get('note') else ''))
            if sch and e and any(k in e for k in FORM_SAYS):
                for l in clause_lines('clauses', cid, e, sch, tunits, systems, today, ag.get('fm') or {}):
                    if not l.startswith(f"    {esc(cid)}"):
                        emit(l)
        emit()


def core_main(argv, between, as_json=False):
    sys.path.insert(0, ROOT)
    from core import engine
    G = engine.Garden.read(ROOT)
    units = core_units()
    for b in argv + (between or []):
        if b not in G.beans:
            emit(f"ledger: no bean '{b}' here"); return 2
        if G.beans[b].unread:
            emit(f"ledger: the bean '{b}' is here and cannot be read: {G.beans[b].unread}"); return 2
    unread = {k: b.unread for k, b in G.beans.items() if b.unread}
    chosen = argv or sorted(k for k, b in G.beans.items() if not b.unread and any(v == 'pay' for _i, v, _r in b.items))
    ags = [core_agreement(G.beans[k], G, units) for k in chosen]
    if as_json:
        print(json.dumps(reading_json(ags, units, unread, between), ensure_ascii=False, indent=1))
        return 0
    for stem, why in sorted(unread.items()):
        emit(f"NOTE {stem} is not read — {why}; whatever it records is missing from every total below")
    if between:
        for ag in ags:
            ag.pop('clauses', None)
        return print_between(between, ags, units, unread)
    if not ags:
        emit("ledger: no bean here records what was paid (`pay`)")
    for ag in ags:
        core_print(ag, units)
    return 0


# ============================================================================ --json: the same reading, for a page
def figure(x, unit, units):
    """An amount exactly, as a page draws it: its count as text — a decimal where it terminates, `n/d` where it does not
    (bin/units.py `show`) — its unit, and whether it comes out even in the currency's places. Never a JSON number."""
    return {'count': dmunits.show(x), 'unit': str(unit), 'uneven': amount(x, unit, units)[1]}


def _day(n):
    """A day number as the day the law writes, in the Gregorian calendar a page converts from."""
    return datetime.date.fromordinal(n).isoformat()


def _plain(v):
    """A value a bean holds, as JSON carries it: text stays text, and nothing becomes a number a reader would round."""
    if isinstance(v, dict):
        return {str(k): _plain(x) for k, x in v.items()}
    if isinstance(v, (list, tuple)):
        return [_plain(x) for x in v]
    return v if v is None or isinstance(v, (str, bool)) else str(v)


def clause_json(cid, e, figs, due, rep, today):
    """One clause, as data: who it binds and to whom, what it asks, its stance, when it falls due and — for one that
    repeats — when next, walked by bin/stale.py as the prose's `due_words` walks it, and what could not be walked."""
    out = {'id': cid, 'figures': list(figs), 'notes': []}
    for k in ('by', 'to', 'what', 'permission', 'state', 'when', 'amount', 'notice', 'during', 'falls_due', 'each'):
        if e.get(k) is not None:
            out[k] = _plain(e[k])
    v = e.get(due) if due else None
    rec = e.get(rep) if rep else None
    if v is None:
        return out
    out['due'] = _plain(v)
    if isinstance(rec, dict):
        out['every'] = _plain(rec)
    try:
        first = dmstale.day_of(v)
    except (ValueError, dmcal.NotByRule) as why:
        out['notes'].append(f"{due} {dmstale.day_words(v)} is not walked here: {why}")
        return out
    if not isinstance(rec, dict):
        out['next'] = {'day': _day(first), 'index': 1, 'times': '1', 'ended': first < today}
        return out
    try:
        day, i, times, ended = dmstale.next_due(first, rec, today)
    except dmstale.Unreckoned as why:
        out['notes'].append(f"the next occurrence cannot be walked here: {why}")
        return out
    out['next'] = {'day': _day(day), 'index': i, 'times': None if times is None else str(times), 'ended': ended}
    return out


def agreement_json(ag, units, today):
    """One agreement of the core as `core_print` reads it, as data."""
    def party(k):
        return ag['parties'].get(k) or k

    def tx_json(tx):
        t = {'id': str(tx['key']), 'day': _plain(tx.get('day')), 'what': tx.get('what') or None,
             'notes': list(tx.get('notes') or [])}
        if tx.get('whole') is not None:
            t['whole'] = figure(tx['whole'], tx['unit'], units)
        if tx.get('paid') is not None:
            t['paid'] = [dict(figure(x, tx['unit'], units), by=p) for p, x in sorted(tx['paid'].items())]
            t['borne'] = [dict(figure(x, tx['unit'], units), by=p) for p, x in sorted(tx['borne'].items())]
            t['borne_by_payer'] = tx['borne'] == tx['paid']
            # WHO BEARS IT, AND WHY: the shares as written, each a whole number of parts or a fraction (`shares`), where
            # they come from — the payment's own, its agreement's, or the law's default (`source`) — and what each owes
            # each payer of it (`owes`), as `owed` reads it
            t['source'] = tx.get('source') or 'default'
            if tx.get('shares'):
                t['shares'] = [{'by': p, 'share': dmunits.show(x)} for p, x in sorted(tx['shares'].items())]
            t['owes'] = [dict(figure(x, tx['unit'], units), **{'from': d, 'to': c})
                         for (d, c), x in sorted(owed(tx).items()) if x]
        if tx.get('priced'):
            c, u = tx['priced']
            t['priced'] = figure(c, u, units)
        return t
    txs = [tx_json(tx) for tx in ag['txs']]
    clauses = []
    for cid, r, figs, e in ag.get('clauses') or []:     # a `can`, or a position on the square, and its form (core_agreement)
        e = dict(e or {}, **{k: r.get(k) for k in ('by', 'to') if r.get(k) is not None and not (e or {}).get(k)})
        if 'what' not in e and isinstance(r.get('of'), str):
            e['what'] = r['of']
        clauses.append(clause_json(cid, e, [f for f in figs if isinstance(f, str)], 'due', 'every', today))
    return {
        'bean': ag['bean'], 'title': ag['title'] if isinstance(ag.get('title'), str) else None,
        'parties': {str(k): b for k, b in sorted(ag['parties'].items())},
        'transactions': txs,
        'asked': [tx_json(tx) for tx in ag.get('asked') or []],      # what a clause asks: no payment, moving nothing
        'positions': [dict(figure(x, cur, units), party=party(p)) for cur in sorted(ag['position'])
                      for p, x in sorted(ag['position'][cur].items())],
        'debts': [dict(figure(x, cur, units), **{'from': party(d), 'to': party(c)}) for cur in sorted(ag['owed'])
                  for d, c, x in net(ag['owed'][cur])],
        'clauses': clauses,
        'notes': list(ag['notes']), 'left_out': [{'what': w, 'why': y} for w, y in ag['left_out']],
    }


def net_across(ags, pair=None):
    """({currency: [(debtor, creditor, amount)]}, partial) — what each party owes each other across the agreements
    read, each pair netted per currency as --between nets one pair; with `pair`, that pair alone, and only the agreements
    both are party to. Parties by their beans; `partial` where an agreement left something out, or a party in it is
    nobody until a person chooses."""
    total, partial = {}, False
    for ag in ags:
        beans = ag['parties']
        if pair and not all(any(b == p for b in beans.values()) for p in pair):
            continue
        if ag['left_out']:
            partial = True
        for cur, pairs in ag['owed'].items():
            for (d, c), x in pairs.items():
                bd, bc = beans.get(d, d), beans.get(c, c)
                if bd is None or bc is None:
                    partial = True
                    continue
                if pair and {bd, bc} != set(pair):
                    continue
                total.setdefault(cur, {})
                total[cur][(bd, bc)] = total[cur].get((bd, bc), Fraction(0)) + x
    return {cur: net(pairs) for cur, pairs in sorted(total.items())}, partial


def reading_json(ags, units, unread, between=None):
    """The whole reading as one document: each agreement, the net across them, and what was not read."""
    today = datetime.date.today().toordinal()
    if between:
        ags = [ag for ag in ags if all(any(b == p for b in ag['parties'].values()) for p in between)]
    nets, partial = net_across(ags, between)
    out = {'agreements': [agreement_json(ag, units, today) for ag in ags],
           'net': [dict(figure(x, cur, units), **{'from': d, 'to': c}) for cur, rows in nets.items() for d, c, x in rows],
           'partial': partial or bool(unread), 'unread': {str(k): str(v) for k, v in sorted(dict(unread).items())}}
    if between:
        out['between'] = list(between)
    return out


def reading(chosen=None, between=None):
    """What --json prints, for a reader in this process (the view's flows and sheets): the agreements `chosen` — every
    bean of this garden of the core that records a `pay`, where none are named — read as `core_main` reads them."""
    sys.path.insert(0, ROOT)
    from core import engine
    G = engine.Garden.read(ROOT)
    units = core_units()
    unread = {k: b.unread for k, b in G.beans.items() if b.unread}
    if chosen is None:
        chosen = sorted(k for k, b in G.beans.items() if not b.unread and any(v == 'pay' for _i, v, _r in b.items))
    ags = [core_agreement(G.beans[k], G, units) for k in chosen if k in G.beans and not G.beans[k].unread]
    return reading_json(ags, units, unread, between)


def main(argv):
    dmstale.new_run()
    # A PIPE ON WINDOWS IS WRITTEN IN THE ANSI CODE PAGE: a glyph it cannot carry (a party's name in Persian, a date in
    # another calendar's script) is replaced rather than let the reading die half-printed — which is when an agent,
    # reading through a pipe, would see it die.
    try:
        sys.stdout.reconfigure(errors='replace')
    except (AttributeError, ValueError):
        pass
    if argv and argv[0] in ('-h', '--help'):
        # the interpreter as it is named where this runs: `python3` may be the Microsoft Store's alias on Windows
        for l in dmunits.speakable(__doc__.replace('python3 bin/', ('python' if os.name == 'nt' else 'python3')
                                                   + ' bin/')).split('\n'):
            emit(l)                             # one line a call: the guard escapes a line feed
        return 0
    as_json = '--json' in argv
    argv = [a for a in argv if a != '--json']
    between = None
    if '--between' in argv:
        i = argv.index('--between')
        between = argv[i + 1:i + 3]
        argv = argv[:i] + argv[i + 3:]
        if len(between) != 2 or between[0] == between[1]:
            emit("ledger: --between takes two party beans, e.g. --between sam ali"); return 2
    if runs_core():
        return core_main(argv, between, as_json)
    try:
        terms, units, systems = law()
    except NotAGarden as e:
        emit(f"ledger: {e}"); return 2
    if as_json:
        emit("ledger: --json reads a garden of the core; this one is in today's words — its prose reading is above")
        return 2
    mterms = money_terms(terms)
    pterms = sorted({r['parties'] for _t, r in mterms if r['parties']})
    prefs = party_refs(terms, pterms)
    cterms = clause_terms(terms, pterms)
    beans, unread = load_beans()
    for b in argv + (between or []):
        if b in unread:
            emit(f"ledger: the bean '{b}' is here and cannot be read: {unread[b]}"); return 2
        if b not in beans:
            emit(f"ledger: no bean '{b}' in {os.path.join(ROOT, 'beans')}"); return 2
    today = datetime.date.today().toordinal()
    held = [t for t, _r in mterms] + [t for t, _s in cterms]
    for stem, why in sorted(unread.items()):
        emit(f"NOTE beans/{stem}.md is not read — {why}; whatever it records is missing from every total below")
    chosen = argv or sorted(b for b, fm in beans.items() if any(fm.get(t) is not None for t in held))
    ags = [read_agreement(b, beans[b], mterms, cterms, prefs, units) for b in chosen]
    if between:
        return print_between(between, ags, units, unread)
    if not ags:
        emit("ledger: no agreement here records what moved or what is owed (" + ', '.join(held) + ")")
    for ag in ags:
        print_agreement(ag, units, systems, today)
    return 0


def print_between(pair, ags, units, unread=()):
    """Two parties, netted across every agreement both are party to — per currency, never across two.

    A NET THAT LEFT SOMETHING OUT SAYS SO. Each thing an agreement between the two holds and this could not read — a
    transaction two gardens recorded two ways and nobody has settled, a figure that is not a count, a party whose sides
    name different beans — is a NOTE under that agreement, with why and where to look; an agreement that may be between
    them, because who one party is waits for a person, is named too; and the net is called PARTIAL. Left out in
    silence, a disagreement on one transaction printed a net that was simply wrong, and said it was across every
    agreement the two share."""
    a, b = pair
    total, shared, partial = {}, 0, 0
    emit(f"== between {esc(a)} and {esc(b)}")
    for ag in ags:
        ka = [k for k, bean in ag['parties'].items() if bean == a]
        kb = [k for k, bean in ag['parties'].items() if bean == b]
        look = f"`{PY} bin/ledger.py {esc(ag['bean'])}` shows it"
        if not ka or not kb:
            named = set(ag['parties'].values()) | ag['maybe']
            if ag['maybe'] and {a, b} <= named:
                partial += 1
                emit(f"   NOTE {esc(ag['bean'])}: may be between {esc(a)} and {esc(b)} — who a party is waits for a person "
                     f"(" + '; '.join(f"{esc(w)} {esc(y)}" for w, y in ag['left_out'] if w.startswith(('party', '`')))
                     + f") — not in this net; {look}")
            continue
        shared += 1
        for cur in sorted(ag['owed']):
            pairs = ag['owed'][cur]
            if not any((d in ka and c in kb) or (d in kb and c in ka) for d, c in pairs):
                continue                                  # nothing moved between these two, whatever moved between others
            x = sum((v for (d, c), v in pairs.items() if d in ka and c in kb), Fraction(0)) - \
                sum((v for (d, c), v in pairs.items() if d in kb and c in ka), Fraction(0))
            total[cur] = total.get(cur, Fraction(0)) + x
            emit(f"   {esc(ag['bean'])}: " + (f"{esc(a)} owes {esc(b)} {said(x, cur, units)}" if x > 0 else
                                             f"{esc(b)} owes {esc(a)} {said(-x, cur, units)}" if x < 0 else
                                             f"settled in {cur}"))
        if ag['left_out']:
            partial += 1
        for what, why in ag['left_out']:
            emit(f"   NOTE {esc(ag['bean'])}: {what}: {why} — not in this net; {look}")
    # a bean that does not parse is said once, above; it is counted here, because what it records may be between them
    why = [f"{n} agreement{'s' if n != 1 else ''} left something out" for n in [partial] if n] + \
          [f"{n} bean{'s' if n != 1 else ''} could not be read" for n in [len(unread)] if n]
    part = f" — PARTIAL: {' and '.join(why)} (NOTE above), so this is not the whole of what is owed" if why else ''
    if not shared:
        emit(f"   no agreement here has both {esc(a)} and {esc(b)} among its parties" + part)
        return 0
    if not total:
        emit(f"   nothing recorded has moved between them in {shared} agreement{'s' if shared != 1 else ''}" + part)
        return 0
    emit(f"   net, across {shared} agreement{'s' if shared != 1 else ''}{part}:")
    for cur in sorted(total):
        x = total[cur]
        emit(f"   {esc(a)} owes {esc(b)} {said(x, cur, units)}" if x > 0 else
             f"   {esc(b)} owes {esc(a)} {said(-x, cur, units)}" if x < 0 else f"   {cur}: settled — neither owes the other")
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
