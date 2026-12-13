---
rationale_for: core/law/
---
# daftar — why the law says what it says

This is the reasoning layer (manifesto: layers): why a law, or a clause of the manifesto, is the way it is, the argument
for a design, what was considered and refused.

Every section here is keyed by the law item it supports — `core/law/<file>: <path>`, the path as `python3 bin/why.py`
prints it — or by a section of a prose law document, `doc:<file>#<heading>`, so the two are related without either
containing the other. `python3 bin/why.py <path or name>` reads them together. A key that names nothing in the law is an
error (`test/rationale.py`): a reason cannot outlive its law unnoticed. A reason written of today's law (std-vocab 32,
the last release in its words) carries the path it was written of, `(std-vocab 32: <path>)`, where the item it explains
went.

Much of what follows arrived verbatim from comments that once sat inside the law, and still mixes reasoning with journal
and history — a date, who found what. Sorting that is editorial work that can now be done here, where it cannot change
what the gate reads.

## core/law/core.yaml: version

(std-vocab 32: `version`)

TIER-0 UNIVERSAL STANDARD VOCABULARY — portable, estate-agnostic classification carried BY THE SKILL.
Gardens pin a version via `extends: std-vocab@<version>` (VOCAB.md / GARDEN.md) — the `version:` key two
lines above is the one that governs, and the gate ERRORS if a pin disagrees with it.
Changes are governed by the PROMOTION PROTOCOL (SKILL.md): human-ratified rule-changes, semver —
additive term = MINOR bump; changed handling/merge/anchor rule = MAJOR (can retroactively re-classify).
Each term declares: meaning · context_keys · anchor{class,establishing} · merge{cardinality,order,authority}
· canonical (normalizer) · escape · exceptions(dated case-law).

## core/law/core.yaml: shapes

(std-vocab 32: `schema_language`)

== THE SCHEMA LANGUAGE (added 2026-08-02, P2 / plan D4, human-ratified rule-change) ==
INVARIANT SERVED: "type rules live in the VOCAB, not in code." bin/dmcheck.py is now a fixed CORE
(front-matter shape, id==filename, kebab, provenance, anchors + establishing dedup, ip dedup, DAG,
link integrity, journal<->commit binding) plus ONE generic loop that enforces every term from the
`schema:` block below. There are NO per-term blocks in the gate. To change a type rule, edit the
schema here — that is a human-ratified rule-change — and the gate follows without a code edit.
A term with no `schema:` is documentation only; the gate never enforces it on beans.

(std-vocab 32: `schema_language.is_ref`)

Declared at 13.0.

(std-vocab 32: `schema_language.path`)

Added at 2.0 for the five core grammar enums, and not declared in the schema language until 11.3.

(std-vocab 32: `schema_language.alt_form`)

In use since the first schema language; declared at 11.3.

(std-vocab 32: `schema_language.dag`)

`dag` became the term key of the `walk` sequence aspect at 9.2.

(std-vocab 32: `schema_language.values_add`)

Declared at 8.2.

(std-vocab 32: `schema_language.compare_form`)

Declared at 9.0.

(std-vocab 32: `schema_language.attr_domains`)

WHAT `in:` MAY SAY. Every attribute is a position in EXACTLY ONE domain,
so `in:` is one thing, and it is never absent.

A DOMAIN GIVES THE ORIGIN, so almost nothing states one. A closed list, a registry and an aspect are the law's; a
reference is the garden's (`by: law`); a date, a quantity, a position in a system, an extent and a recurrence are
said, the strictest reading — a day read from the clock or the world is the exception, and its position says so
(sixteen do); prose, a pattern and a kebab name are
made, because they are how a writer names and describes. `untyped` is said, the strictest, until someone declares
it. `entries` and `any` are `inner`: their positions are their own entries', or the field's they track, and an origin
of their own would be a second answer. Every domain `attr_domains` offers carries its origin beside its form, and the gate refuses a domain
without one — a new domain is placed when it is declared, not found empty by a flow the law cannot judge.

(std-vocab 32: `schema_language.sums`)

PARTS ADD UP TO THEIR WHOLE, EXACTLY. A construct, not a rule on one term: whatever holds the parts of a measured
whole — the payments of a price, the shares of a stake — declares it, and the gate checks it in fractions whenever
every count is known, the parts in the whole's own unit. An entry holding a single part that states no amount holds
the whole, because "Ali paid" should not need the price written twice. `whole` may name several attributes and the
first the entry states is the whole, so a purchase charged in another currency is checked against what was charged.
Checked exactly or not at all: a sum that is nearly right is a sum that is wrong, and a tolerance would have to be
somebody's choice of how wrong.

SEVERAL WHOLES, A CONSTANT WHOLE, A WHOLE PER GROUP (28.1). One entry can make more than one whole — a payment's payers
make its amount, and each plan of its analytic distribution makes it again — so `sums` takes a list of rules. A whole
may be a constant quantity where the parts are shares of something no attribute states. And `per: {level}` groups the
parts by the ancestor, at a level of their scheme, of the code each names: each group is a whole on its own, and a
group stated partly one way and partly another is refused, since it cannot be judged a whole at all.

(std-vocab 32: `schema_language.required_on_gene`)

THE AXIS IS READ FROM THE REGISTRY (22.0). A `required_on_<registry>` or `only_on_<registry>` key names a registry, and
the bean attribute it is keyed on is the field that registry's rows are named by: `gene` gives `genos`, `natures` gives
`nature`, `roles` gives `role`. Until 22.0 the gate took the key's plural and dropped its `s`, which held while every
registry was an English plural; γένη is not γένος with an `s`. Reading the row's own field keeps the rule the
interpreter has always kept — the axis comes from the law, never from the gate's code.

(std-vocab 32: `schema_language.only_on_gene`)

THE MIRROR OF `required_on_gene`. The language could say that a genos of being must carry a term and not that only
it may, so a term that is a fact about one genos of being — that another garden is a rehearsal — could sit on a person,
where nothing reads it. The alternative was the gate naming the term and the genos in its code, which is the one thing
the interpreter does not do.

(std-vocab 32: `schema_language.keyed_by`)

ONE ENTRY PER KEY, ON THE TERM ITSELF (24.0). `keyed_by` inside `in: entries` held a nested list to one entry per value
since 21.0. Several mechanisms of 24.0 needed the same of a term's own entries, and some by more than one attribute —
one observer's one verdict on one entry — so the construct is stated beside `shape` too, and takes a list: one entry per
combination of values. An entry holding none of the attributes is not counted, because a key it does not have cannot be
repeated; a merge sorts a compound-keyed list by the tuple of its values.

(std-vocab 32: `schema_language.empty`)

WHAT A POSITION'S EMPTINESS MEANS IS THE LAW'S TO SAY (29.2, ratified 2026-09-30). Most positions left empty say only
that nobody gave a value — a transaction's day, a clause's due. A few are READ empty by another rule: an absent
`accepted` is an absent acceptance, and so an absent consent. A tool that shows positions empty (the forms) or explains
a refusal (the gate) must say which, or it teaches the wrong emptiness — and it was one tool's comment, 'empty unless
said', written for every position alike. The law states it in the position's record, once, and both tools read it
there; a position that states nothing keeps the ordinary meaning.

(std-vocab 32: `schema_language.attr_domains.entries`)

The interpreter judged the entries of a term and not the entries of a list INSIDE an entry, so a datum's records — the
one place the ledger stamps to the millisecond — were described in a map of sentences that nothing read, and their
attribute was the last to say `untyped`. Nested entries are entries: the same controllers, the same closed set of
attributes, so there is no second and weaker kind of rule one level down. A ref inside one is resolved and draws no
edge, because the graph is made of what a bean states at its own level.

`keyed_by` says a list of entries is a set keyed by one of their attributes. The payers of a transaction are a
list, and a list has an order and admits a repeat: `[sam, ali]` and `[ali, sam]` were two values to a merge — a
disagreement for a person to settle that was none — and two entries for one payer counted that payer's part twice.
Keyed by `party`, the order carries nothing, a merge compares the list in the key's order, and a second entry for one
party is refused. A map keyed by the party would say the same by structure; it was refused because every payment
already recorded is written as a list, and each would have had to be rewritten to say nothing new.

(std-vocab 32: `schema_language.attr_domains.any`)

`untyped` says nobody has decided. Some attributes have been decided and the decision is "anything": a record's `value`
is whatever the field it tracks holds, and typing it twice would be the second copy this language keeps removing.
Saying `any` keeps that apart from a debt, so the count of `untyped` means what it says — and it is now zero.

(std-vocab 32: `schema_language.values_from`)

A registry is its own enum owner. Five terms existed only to hold a `values` list equal to a registry's column, each
with a drift guard to keep the copy honest, and none was ever carried on a bean. The copy cost something every time a
registry grew: a release that added units restated all of them on the `unit` term, and a garden that added one row
stated it twice — the row, and the value on a term it did not own. `values_from: "registry:<name>[].<field>"` reads
the column where it lives, so there is no copy and nothing to guard. A position in a registry is addressed
`registry:<name>`, which is where a vacancy for an unused row is declared.

(std-vocab 32: `schema_language.attr_domains.system`)

`form_of` asks a sibling attribute which system a position is in. An attribute that is only ever in ONE system (a
moment a tool stamps is always `unix-epoch`) had no way to say so and stayed `untyped`, its form written in its
`meaning` for a reader and for nothing else.

(std-vocab 32: `schema_language.attr_domains.key_of`)

A part of a being — a link, a volume, a capture — is named by its key, not by a ref: it is not a managed object and
joins no graph. Until 18.0 such a name was `untyped`, so a tunnel could ride a link that did not exist. The gate
resolves it and draws no edge.

## core/law/core.yaml: shapes[position]

(std-vocab 32: `division_form`)

No item of the core's law is this reason's own, nor the next's (`divisions`): the core keeps no division form, and
they stand here, under the dot they were written to divide.

THE DOT, AND WHAT DIVIDING IT KEEPS (31.0). The operator: "we define dot, point, نقطه as undivisable being, when
divised should keep it's division system and the wholesomeness control of its division defined". A position is a dot
(Euclid, Elements I, def. 1: a point is that which has no part); what was taken as one and is divided — as the atom,
ἄτομος, was — keeps its system, and how its parts make it is declared and held. The law had ten spellings of that: a
capacity and what is placed in it, the facets of ownership, a transaction's shares, a system's levels, an extent's
bounds. `division_form` says it once, and `divisions` names each existing rule as a case, with the rule that judges it,
so none of them changes and all of them are one kind of thing. What it adds is a division a garden declares that no rule
of the law has: the gate judges it itself, exactly, as capacity is judged — summed as fractions in the whole's unit.

(std-vocab 32: `divisions`)

The law's own divisions, each with the rule that already judges it: `capacity` (29.0's placements summed within what a
host holds), `answering` (at most one entry for each facet of care, legal its owner's unless stated), `shares` (what was paid and borne, to the unit),
`cells` (a finer cell inside one coarser), and `bodies` (a part never above its whole, `complexity`).

## core/law/core.yaml: words[choice]

(std-vocab 32: `schema_language.at_most_one_of`)

A CONTRADICTION IS REFUSED WHERE IT IS WRITTEN (24.0). `entry_one_of` could say that an entry states at least one of a
group, and nothing could say that it states at most one: a clause could carry a stated `due` beside a `falls_due` that
computes one, and a value a `u` beside an `accuracy`, and every reader then chose between them in its own way. A group of
which at most one may be held says it once, in the law, and names both when two are written. Beside `entry_one_of` on
the same group it says exactly one.

## core/law/measures.yaml: forms.extent.attrs.level

(std-vocab 32: `extent_form.level`)

A MONTH IS NOT A MEASURE (24.0). `not_a_calendar_bucket` refused a month as a length because it is 28 to 31 days, and
that left no way to say "for one month" at all. A length counted in CELLS of a level of the system named says it without
pretending to arithmetic: from a day, the other end is the same place in the cell that many cells on, and where that
cell has no such place, its last one, said aloud. `measure` and `level` never stand together, because one length has
one spelling.

## core/law/lines.yaml: types[position]

(std-vocab 32: `value_types[position]`)

ONE POSITION TYPE (27.0; the operator: "fold date and moment into one position type"). A day and a moment are one thing
held to two units: a position in time, in whatever calendar it was known in. The law had three types for it — `date`,
held to the day; `moment`, held to the minute or finer with its offset (24.0, when a clock time on a date stopped being
refused and the journal's heading form became the one form of a moment); and a third that took either, which held a value to the
unit it was written at, because a clause falls due on a day for one entry and at eleven for the next. The third was
already the rule: a position is held to the unit its form is written at. So there is one type, and what the other two
said is said where it belongs. The type says the coarsest a position may be (a day) and that a clock reading carries its
offset, since civil time is read from a place. The ATTRIBUTE says where it needs more: a move is written when it is made,
to the minute (`unit: minute`), and that unit is what the save writes for `now`, as a stamped `observed` says `day`. A
day that must never be finer — none was, once `accepted` could be read at a moment — needs no type of its own.

WHAT THE SAVE WRITES FOR `now` IS THE STAMP'S (2026-10-14). Since a stamp is the clock's reading to the second, true to
the minute (`core/law/flows.yaml: methods[stamp]`), the save writes finer than the unit an attribute asks: that unit is
the coarsest the attribute holds, so a moment written to the minute before stays what it was, and one written to the
second meets it.

(std-vocab 32: `value_types[position].exists`)

A DAY ITS CALENDAR DOES NOT HAVE IS NOT A DATE. A pattern admits `persian:1404-12-30` and `2026-02-30` alike, and
each reader did something different with them: the Persian date moved silently to the first of Farvardin, so a clause
meant for the thirtieth fell due on the first of every month, and the Gregorian one was dropped by one reader and
refused by another. For a calendar reckoned by rule (`arithmetic`), the arithmetic that converts a date also judges it:
the day a position names, written back in its own calendar, must be the position written. A year outside the range a
calendar's reckoning is good for is refused the same way, by name and never by a traceback. The other reckonings —
astronomical, observational, tabulated — cannot be judged by arithmetic, and are not.

The rule is stated where a date is defined, and which calendars it judges is read from each calendar's own
`reckoning`. Stated only in a reason, it was a rule `bin/dmrules.py` could not show; judged by whichever calendars a
tool happened to carry, the gate and the reader that walks a repetition could disagree about one calendar — a tool
that learned an observed calendar would have started refusing its days on arithmetic the law says it does not follow.

(std-vocab 32: `value_types[position].long_form`)

ONE POSITION, TWO FORMS (27.0). Since 10.0 a date has been read as a position — a calendar at unit day, its time of day
unknown — and `timing` wrote a position with its system, its resolution, who read it and a note. Only the form kept
them apart, and it cost what the short form cannot hold. A day nobody said had no place: `accepted` either held a day
or was empty, and empty says that nobody accepted. Measured on a small model at v0.41.1 — the case said the person
agreed, and nobody said when — the run went to it: it would not invent a day, and tried empty, `null`,
`true` and `[]` in turn, and kept one fact of eight where 23.0 had kept eight.

So the position type names the term whose one entry it may be written as, and every day position of the law takes that
long form besides the short: the same position, judged by the same rules — its `at` is the short form, held to the
type's unit — and able to say what only `timing` could, a day placed by what it came after (`event-anchored`), who
read it, a note. The attributes keep their names, because the law reads them by name: `accepted` for consent,
`expires` and `due` for what falls due, `since` for an order of owners. `timing` keeps its open keys, which the gate
may not enumerate. One reader reads both forms (`bin/dmcal.py`, `written`), so no tool learns the long form alone.

A POSITION PLACED BY ITS NEIGHBOURS NAMES NO DAY. It orders; it does not reckon. A reader that needs a day says it
has none — a `due` placed after an event falls due on no day a reader can warn of — and never guesses one.

What stays out: a position coarser than its type (a date held to the month). `timing` can say it; a day position
that said it would be read as an interval by every tool that reckons with a day, which is a change of its own.

(std-vocab 32: `value_types[position].clock`)

A MOMENT IS A JOURNAL HEADING'S POSITION, and nothing new. The heading has always been held to the minute, with its
offset, in any declared calendar; a value the save stamps from the clock takes the same form, so it is the form the
tool writes and the gate reads. Without the offset a wall-clock reading is ambiguous — the law's own `gregorian-civil`
row says why — so a position read on a clock always carries one. A day its calendar lacks is no moment, as it is no day.

The heading and the moments stamped beside it are written to the second since 2026-10-14, and are still one form: the
calendar's own, with a clock reading of seconds where it had minutes (`core/law/flows.yaml: methods[stamp]`).

## core/law/lines.yaml: types[field_path]

(std-vocab 32: `value_types[field_path]`)

ONE SPELLING OF A PATH INTO WHAT BEANS HOLD (24.0). A reading, a checklist, a grant and a page each name a value inside
a bean, and each would otherwise invent a syntax for it. The pattern is the law's, and one reader in bin/dmparse.py
reads it, so a path is judged and followed the same way everywhere. `>` follows a ref because the graph is made of refs;
`[<attr>=<value>]` selects entries by what they hold rather than by their position, which carries nothing.

EVERY DEPTH, IN ONE SEGMENT (3.3). Vacancy asks whether any text a bean holds names a row, at whatever depth the text
sits, and a path reaches one depth per segment: `**` reads every value below where it stands, each before what it holds,
so that question is a path and not a walk written in code. It reads below, not the node itself, so `**` alone is what a
node holds and `**.b` every `b` beneath it.

## core/law/lines.yaml: types[held_pointer]

(std-vocab 32: `value_types[held_pointer]`)

A POINTER THAT SAYS NOTHING OF WHAT IT POINTS AT (24.0). Material kept off git is found through a logical root each
host resolves for itself, and a key minted at random: a name chosen by a person would carry what it names into the
history that the material was kept out of.

## core/law/lines.yaml: types[language_tag]

(std-vocab 32: `value_types[language_tag]`)

A LANGUAGE AS THE WORLD ALREADY WRITES ONE (24.0). BCP 47 is the form every other system that names a language uses;
the pattern takes its language, script and region subtags, which is what a garden's words have needed.

## core/law/lines.yaml: types[locale_tag]

A WAY OF READING, AS THE WORLD ALREADY WRITES ONE (2026-10-13, ratified by the operator). A reader's calendar, digits,
hour cycle, first day of the week and zone are what BCP 47's Unicode extension says (UTS #35: `-u-ca-…-nu-…`), and every
browser reads them so (Intl.Locale); assets/view/lib/view_prefs.py kept them as one such tag from the start. The type
holds the tag in its canonical form, the one view_prefs writes — the language tag, then the keys a reader sets, in
order — so a tag is written one way, and two readers' equal preferences are equal text. Its pattern is the grammar;
whether each key's type is one CLDR has is the tool's to judge (seed/knowledge/cldr-bcp47.tsv), as a unit's existence
is the units table's. Beside `language_tag`, the language alone, which a garden's words still need.

## core/law/measures.yaml: uncertainty_form

(std-vocab 32: `uncertainty_form`)

HOW WELL A VALUE IS KNOWN, IN THE WORDS OF THE GUIDE (24.0). A value was exact as written, always. A reading has an
uncertainty, and a comparison that ignores it says two values differ when nothing can tell them apart. `u` is the
standard uncertainty of JCGM 100:2008, in a unit of the value's own quantity; `accuracy` keeps what a maker stated, with
its kind, because turning it into `u` is a reader's act and a writer who did it would state a number nobody measured. A
value stating neither is exact as written, and a reader combining it says so rather than inventing one.

## core/law/quantities.yaml: accuracy_kinds

(std-vocab 32: `accuracy_kinds`)

WHAT A MAKER'S ACCURACY MEANT (24.0). The same "± 5 m" is a bound, a 68 % radius or a 95 % radius, and they differ by a
factor of up to about four; the kind is written beside it so that a reader turns it into `u` by the rule for its kind.
`unstated` is kept as said and never read as a standard uncertainty.

## core/law/lines.yaml: selection_form

(std-vocab 32: `selection_form`)

ONE GRAMMAR OF READINGS, AND NO FORMULA (24.0). A clause's condition, a checklist's `met_by`, a grant's audience and a
page's table are each a selection of beans or entries and something computed from it. Written as steps of a closed list
of operations, each naming earlier steps only, a reading cannot loop and no string is evaluated; read each time by one
reader, it is never written back as a fact. An act that fixes a reading records the commit it was read at.

A RULE'S READING SAYS WHAT IT REFUSES, AND THE LAW IT READS (3.0). `refuse` names the steps whose members are
the rule's refusals, each with its words, told at the statement the member is: the order a refusal is told in is
written, not left to the order code runs in. A rule reads the law as well as the garden — the crown, the kinds, the
lines, the levels' ladder — and an input said by the law reaches those tables, so a reading never copies a row of the
law into itself: one statement of each thing.

ANY TABLE THE LAW DECLARES, AND A STEP OF AN EARLIER RULE (3.2). A rule read four tables of the law, opened by name;
each rule still to be ported needed another — the verbs' rows, the namespaces, the garden's own rows, the manifest —
and a list grown each release states again what the law already declares. An input said by the law names any table the
law's columns declare, the face's first, the garden's own rows marked as its own, and the manifest's keys each with the
garden's value. A rule may read a step of a rule before it in the law's order and never one after it, so what one rule
finds is stated once and read by the others, and the readings stay stratified as their steps are. A refusal that names
several beings writes them as a set, in the order of their characters, with commas, so its words do not hang on the
order the garden happened to be read in.

A REFUSAL TOLD AT A PATH INSIDE ITS STATEMENT (3.4). The rules still in code tell most refusals at an attribute of a
statement, not at the statement: `pay.charged`, `can.clause.by_role` — more than seventy places. A reading that could
tell only `<bean>[<i>] <verb>` would move each to a coarser place, and a reader fixing it would have to find the
attribute again. `at` names the path, keys alone, so a place is still one place a reader can go to; a member that is no
statement has no place, and none is made up for it.

(core 4.10) A refusal of a bean — a member that is a bean, selected whole — is told at its bean, as the engine tells
a bean's own refusals, where before it had no place and was told at none; and a refusal's words write a list in its
order (`{<path>:list}`) beside a set in the order of its characters, since some refusals name beings in the order a
statement gave them.

## core/law/lines.yaml: aggregates

(std-vocab 32: `aggregates`)

ONE LIST OF WHAT A WHOLE IS MADE BY (28.0). The reckoner's `window` took its own list (mean, min, max, count, first,
last), and a series' whole needed one too; two lists of one idea drift, and the first had no sum. The aggregates are
rows of the law, each exact in fractions, read by the gate for a series' whole and by the reckoner for a window. What a
single cell stands for (`stands_for`) keeps its own list, because a point, a state and an instant are no aggregates.

## core/law/lines.yaml: operations

(std-vocab 32: `operations`)

CLOSED, SO THAT A READER CAN HOLD EVERY ONE (24.0). Each row says what it takes, in the attribute language every term
uses, and what it gives. A set, a truth that may be NOT KNOWN, a value with its uncertainty, an order, groups: the
kinds are few so that a result is always one a person can check. bin/dmreckon.py applies these rows and nothing else; `takes` is an attribute block, read as `attrs` are. Rows are added by the release that builds their
evaluation, and by no other.

A RULE IS A READING (3.0). The gate's rules were prose beside hand-written code, so what was refused could be
read only in Python and a rule could drift from its words (the next version's design, option R). A rule needs what a
question needs and four things more: two sets joined on equal columns (`join`, one row with the series' join, since
an operation's name is its key), the edges of a relation that lie on a loop (`cycle`) and what a relation reaches
(`reach`), one member of each group by the order the garden is read in (`first`, `last`), and a being's built-in
columns (`describe`). None makes a value; each row it gives carries the statements and the law's rows it rests on, so
a refusal names its path. They were measured first on six gardens and fifteen faults (the design's prototype), then
held to the engine's every verdict before its code was taken out. An operation beyond them is added only by a person.

A STATEMENT'S OWN COLUMNS (3.2). Squares pairs two positions by their verbs, knowing covers a statement in its own bean,
and every refusal is told at a statement's place: a statement's bean, verb, index, place and id are columns of what the
garden holds, and `describe` gives them — of the member itself, or of a value that names a statement — so no new
operation reads them.

A POSITION'S OWN COLUMNS, AND WHAT OVERLAPS (3.3). Room asks whether a place is a point or an area and whether two
times overlap, and knowing whether an `at` is a stated moment: a position's system, whether it names a point, and its
span are columns of what the garden holds, read by the reader rule frame and rule room already read them by, so
`describe` gives them and no second reader of positions is written. What overlaps is one operation, because a pair is
not a column: the pairs of one group whose spans overlap, in the order of their starts, each told at the later's
place, where it came to overlap one before it — and with `first`, the first holder alone with each later one, as a
place is held by whoever came first. The span is written as a moment in UTC so that any reader compares two spans by
their characters' meaning alone, in no zone.

(core 4.10) `describe` gives a position the unit it is written to and a code its scheme. The rule room reads an
attendance's time only where both its ends are moments, and a span alone cannot tell a day from the hours it holds; the
rule harm reads a code's scheme, where a value's form told only that it is a code. Each column is read by the one reader
the engine and the store's SQL share, so a rule that reads one is judged the same at any size.

## core/law/lines.yaml: comparisons

(std-vocab 32: `comparators`)

A CONDITION NAMES ITS COMPARISON (24.0). `monotone` marks the comparisons whose answer never turns back — what has been
reached stays reached — because a reading over them can be read once per occurrence and not re-judged.

ONE JUDGE OF A FORM (3.2). Whether a value is in a row's one form — its pattern, the characters it may not hold, the
check a validator makes — was answered by the gate in Python and nowhere a reading could ask it. `fits` asks it of a
namespace's, a type's or a system's row, or of a Unicode property alone, by the one function the gate, the readings
and the store's SQL call, so a rule about a name's form can be stated where it is read.

## core/law/verbs.yaml: verbs[reckon]

(std-vocab 32: `terms[selections]`)

A READING IS DECLARED WHERE IT IS ABOUT (24.0). A selection is a key of a bean's `selections`, named from anywhere by
`key_of: selections` — the one spelling the law already had for "a key of a term on a bean" — rather than by a new
wrapper. It is read each time and never stored, so it cannot go stale.

## core/law/core.yaml: crown

(std-vocab 32: `crown`)

== THE CROWN (added 2026-08-02, P7b, human-ratified) ==
MODEL §Ownership states the axiom in prose; this makes it NAMEABLE in data without instantiating it as
beans. These are the TERMINI every ownership chain resolves to. A bean names its branch directly only
where ownership does not pass through another being — in practice, persons. Everything else chains up
through a person or an org and terminates here transitively.
The branch a bean may name is fixed by its nature (natures[].crown owns that mapping — not restated here).
The names — θεός, φύσις, λόγος, ἀγάπη since 22.0 — and what else was on the table: `natures`.

THE CROWN IS THE LIFE CHAIN (31.0). The operator: "crown will be the life chain itself", and "the agape is root of the
whole ensoulement within this experience of universe we are living in here right now and ensouls the things within their
lifecycle, when inspecting from the gate every living thing in its level has ensouled through a living thing's direct or
indirect effect, but the life chain is walkable and owned by THE ONE". Ownership that ends at the crown no longer ends
at a branch chosen by nature: it goes on along the being's life chain (`creator`), which ends at agape, whose root is
θεός, THE ONE. `physis` and `logos` are retired, and nothing routes to the crown by nature: `{ crown: agape }` is the one
form, owned by no bean, held by its life chain. An agreement owned by none of its parties is held by the life its parties
gave it by accepting it; a person is held so always — "only love holds a person, and only while alive" keeps its word,
and holds now for every crown.

THE CROWN IS ONE (32.0). The operator: "Creator is theone", and, of the ladder's top, "pair with the crown named واجب
الوجود". The crown is one row, `theone` — the Necessary Existent, named on no bean — with two faces, love and wisdom: the
pair the ladder is bounded by at its top, as space∞time bounds it at its base. Ibn Sina's Necessary Existent is at once
intellect, knower and known, and lover and beloved of itself, so the two faces are one seen from two sides. His proof is
the gate's own rule: every being here is possible in itself and necessary only through another, the chain of "through
another" cannot run without end, and it ends at the one necessary by itself — "every chain must end", enforced. A being
held by the crown no longer names it as a value: it says `crown: true`, that its chain ends there. That also answers
Heidegger's objection to onto-theology, thinking Being as the highest being: the crown is no rung a being occupies, no
bean names it, and it is the dot seen from the other side — indivisible, no thing among things.

## core/law/namespaces.yaml: namespaces

(std-vocab 32: `identity_policy`)

P3/D1: identity policy attaches to the ROOT AXIS...

(std-vocab 32: `identity_policy.refined_by`)

A genos may refine the family its nature gives (31.0): a person is a body, and a body is established by its matter — but
a person is recognised only by what registers and they themselves say, never by matter the ledger would hold (a
biometric is a secret, and the law records none). So the person's row says `establishing_anchor_family: [logical]`, and
the gate reads the genos's family before the nature's.

(std-vocab 32: `identity_policy.keyed_by`)

...this bean field selects the policy row...

(std-vocab 32: `identity_policy.registry`)

...from this registry...

(std-vocab 32: `identity_policy.applies_at_identity_status`)

...and the minimum bites once identity is confirmed.

(std-vocab 32: `identity_policy.anchor_key`)

AN OPEN KEY WAS AN OPEN MERGE KEY (19.0). Identity is matched by (key, value), and until 19.0 the key was any
string a bean wrote. The fourth cold-start drill invented a key, product_name, and the gate took it; measured, the
first garden's beans carried seventeen keys no term declared — a product's id, a session's, a service's, the
ids the registry of gene had NAMED IN PROSE since P3 and never declared. Two gardens spelling one anchor model
and product_name would never recognise the same object, which is the one thing identity anchors exist to do.
So the key names a term that declares `anchor:`, and the gate refuses any other. A garden-local key is a local
term with an anchor policy — the same mechanism every other position has used since 18.x — and a local term
that proves general is promoted, which is how eleven arrived in the standard at once.

(std-vocab 32: `identity_policy.anchor_attrs`)

WHAT AN ANCHOR MAY CARRY, DECLARED (20.0). Until then an anchor entry took any key: `scope`, `observed`,
`until`, `authority` all rode along, none declared, and `authority` — `scanned < operator-asserted < external`
— was a second vocabulary for the one question `provenance_src` answers. Measured on the first garden's 170
anchors: 136 `scanned` on `observed` beans and 20 `operator-asserted` on `asserted-by-human` beans said
nothing the bean had not said; 12 disagreed with their bean (`scanned` on `inferred` ×10); 1 said `external`,
which the other vocabulary has no word for because it is not a source but an authority's say-so — an
observation of a registry. So an anchor says how it is known the way every entry has since MODEL v2: a
`provenance: { src, by, as_of }` record where its source differs from the bean's, and nothing where it does
not; the gate refuses `authority` with that hint, and warns on a record that only repeats the bean's own.
The merge ranks two records of one anchor by `provenance_src`, as it ranks every other value.

(std-vocab 32: `identity_policy.establishing_family`)

THE REGISTRY SAID IT; THE GATE CHECKED ONLY THE COUNT (19.0). `establishing_anchor_family` has been in every
nature's row since P3, and `dmrules` printed it under "every rule below is enforced", while `dmcheck` read only
`min_establishing_anchors`. The drilled stranger found the gap by reading the gate's source, which a user
should never need to do. The family is now enforced as an error on a confirmed bean: what establishes a
body — a being of the nature soma — is its matter, and a name that establishes it would fuse a replaced machine with the one that
kept its name — exactly the `id` term's oldest exception. What broke under enforcement was instructive: one
rented VPS anchored on its name, and three physical machines whose `fqdn` was establishing beside a real
serial. The VPS was of the wrong nature (see `gene[virtual-host]`); the names were demoted to corroborating,
which is what they had always been.

(std-vocab 32: `identity_policy.minted`)

A NAME CARRIES ITS BIRTHPLACE. Every anchor once said `scope: global`, which no tool read and which was false of
every name a garden had minted: `person:sam` is unique in the garden that chose it and nowhere else. Two failures
were measured, and they pull opposite ways. A stranger's garden recorded its agreements with no anchor at all, and
a merge of it against a copy of itself saw two records as four: nothing let two gardens agree on a name. And an
isolated run made up a person id that happened to equal one another garden already used for someone else, and
the merge fused two people into one: a name that means nothing beyond its garden was treated as if it identified.

So a value of a term marked `minted` is BARE — it identifies within its garden, and fuses only there — or QUALIFIED
by the id of the garden that minted it, and then it identifies everywhere. Equal bare names from two gardens are
candidates for a person, never fused by a tool. The prefix is the garden's id because that id is assigned by no one
and legible on paper; the bare name is unchanged, so qualifying is prepending, and nothing a garden already wrote is
rewritten. A name is qualified ONCE, by the garden that recorded the thing first, and every garden that takes it in
keeps it byte for byte: a name re-minted on arrival is two names again. A gardener planted at germination is
qualified at birth, because the garden's id exists from its first commit: the one name every agreement the garden
makes will carry needs no minting later. The gate holds the prefix to a garden this
one knows, so a foreign name always arrives with the garden that gave it.

Considered and refused: a UUID (canonical, and illegible cold, on paper); a tag URI (it needs a domain or an e-mail
address, which would put personal data into every anchor); an anchor made of a source and a position in it (two
people recording one dealing from two sources would still see two); a garden that mints names for the others (a
privileged sibling, which the language does not have).

(std-vocab 32: `identity_policy.minted.form`)

A NAME A GARDEN GAVE HAS A FORM. `minted` was first a property of the term alone, and the terms' own meanings admit
values no garden gave: a program is known by its package name, an organisation by a registry number, a happening by
the UID its invitation carries, a virtual machine by the id its provider assigned. Read as names a garden gave, the
same package name in two gardens was two programs and a candidate for a person to join, where it had always fused;
and the remedy the law prescribed — put the garden's id in front — would have said that one garden gave Postfix its
name, which is false provenance. The meanings already wrote a minted name one way, `product:<name>`, so that form
became structure: `<genos>:<name>`, the genos one the garden knows, is a name a garden gave; any other value was
assigned outside every garden, identifies wherever it is written, fuses as every anchor always did, and is never
qualified — the gate refuses `<garden_id>/postfix`. The genos must be a genos the garden knows so that a colon inside an
outside identifier (`urn:…`, `mailto:…`) is not taken for a name a garden gave.

Considered and refused: splitting each term in two, one for identifiers assigned outside and one for names a garden
mints (eleven more terms, and a stranger choosing between two words for one identity); taking `minted` off the terms
whose meanings admit an outside assigner (then a garden could not name an organisation that has no registry number —
most of the people and groups a household deals with).

(std-vocab 32: `identity_policy.issued`)

AN EMPLOYEE NUMBER BELONGS TO ITS EMPLOYER. Two employers who each issued 0042 issued two identities, and a garden that
merged them on the number would merge two people. An issued anchor names its issuer; one that does not is warned
rather than refused, because an upgrade cannot invent who issued a number.

## core/law/core.yaml: manifest

(std-vocab 32: `manifest`)

GARDEN.md WAS JUDGED BY NOTHING. The law declared none of its keys, so any key passed; the template carried
`created: "git-metadata"`, a key whose only content said it had none, and `seeds_from: []`, which no tool read or
wrote. Now the manifest is judged AS ITSELF, by every rule an entry answers to: each key says what it is a position
in, a required one must be there, an undeclared one is refused, and a retired one says where it went. It was first
judged as one entry of a list, where its attributes — declared for the mapping itself — were read by nothing but the
key check: a gardener naming no bean, a manifest with no `garden:` or no `extends:`, a release nobody made, all passed.

`gardener` is the key a stranger's garden was missing. With no place to say whose garden it was, an agent wrote the
person who keeps it as an outside owner, in prose, inside that person's own garden. The gardener is a bean of the
garden — a being that can be anchored, owned and asked, like any other — and is required once the garden holds a
bean rather than at germination, so an empty garden still passes its first gate and the first thing it asks for is
the person who keeps it. `test` exists because a rehearsal of someone's garden must never pass for their word; it is
the sending garden's own statement, and the receiving garden keeps its own (`terms[test]`).

A garden's identity is deliberately not a key. It is read from git, as the product version is, because a copy typed
into a document is a second copy, and a second copy can disagree.

(std-vocab 32: `manifest.attrs.gardener`)

WHO MAY KEEP A GARDEN IS THE LAW'S TO SAY: a person, or an organisation — a family business, a club — and never a
machine or a product, which cannot be asked. The list was written in the gate and in the upgrade tool, two copies in
code and none in the law, while the hint for a retired name had already moved into the law for the same reason.
`in: { bean_id: { gene } }` states it as structure, the one place both tools read. The gardener is not required to
be the garden's first bean: it is the first of a garden grown with `--gardener`, and a garden upgraded into 21.0 names
a person it has held for years.

(std-vocab 32: `manifest.attrs.daftar_release`)

A release, or `untagged <commit>`: a garden grown from a checkout on no tag records the commit it runs, exactly as
`seed/germinate.py` writes it — `untagged unknown` where even that could not be read — and a pattern that admitted only
a tag would have refused every garden grown to have a look around. The note germinate prints says why such a garden
should adopt a release.

(std-vocab 32: `manifest.attrs.policy`)

A GARDENER'S STANDING RULES ARE WORDS. Declared as `any`, the key took a number or a list as readily as a sentence,
and its meaning said prose. A gardener writes one rule, or several each under a name of its own — how work on a live
system is done, who decides what — so the key takes exactly that: one text, or texts under names. The schema language
says it once, as `in: { prose: named }`, beside `in: prose`.

## core/law/core.yaml: columns

(core 3.2)

THE FACE'S TABLES DECLARE THEIR COLUMNS. A reading names a table of the law as an input where the law declares the
table's columns; the face's tables, the kinds, the levels, the namespaces, the verbs and the units declare theirs now,
so a reading can name them, and each row is held to them as every other table's is.

## core/law/core.yaml: rules[form]

A STATEMENT IS A VERB AND ITS ROLES, AND NOTHING ELSE (the core spec §2; ratified with the core's engine, daftar
#81–#84, 2026-10-01). Every fact is one statement, so what a statement may carry is closed: its verb's roles, the
qualifiers its verb's row declares, the four keys beside them, and `held` for one kept off git. What a term had grown
without that closure — keys no tool read, "prose riding on the law" — is under `core/law/core.yaml: verbs`. What today's
gate held and the thirteen rules did not came over in v1 part 2 (§16 item 8, daftar #92): a text holds no control
character (`core/law/lines.yaml: types[text]`), and GARDEN.md holds its keys, each in its form, and names its gardener
once it holds a bean (`core/law/core.yaml: manifest`). A grant's cover names the parts it opens of each bean; a grant
the core cannot say as narrowly is kept whole in `details`, where it opens nothing: closed by default, never wider (§16
item 19, daftar #103).

## core/law/core.yaml: rules

(core 3.2)

EACH RULE'S WORDS HOLD WHAT ITS CHECKLIST ITEM HELD. CHECKLIST Part A has been written from the rules' `says` since
v3.1.1, and the hand-written items it replaced had held facts some `says` lacked: a bean's header, an id used once,
`unknown` only in a required role, a knowing act with no `of`, a day reckoned in the garden's zone, which files are the
law, a verdict's three words, the knowledge profile's schemes. Each was enforced already, so no verdict moved; the words
were proposed for the gardener and ratified as written (T1-SAYS.md). Two values the words named lived in the code
alone, a weighing's bound and the pass log's folder: each is a row of the law now, and its rule's words name the row.

## core/law/core.yaml: rules[valency]

A VERB SAYS WHAT IT TAKES (the core spec §4; ratified with the core's engine, daftar #81–#84, 2026-10-01). A verb is a
row with its valency — the roles it takes, what fills each, which are required. The rule holds a statement to its verb's
row, and so the gate names no verb: every verb but the face's is a row, proposed and ratified as the law is (§4), as the
schema language held that type rules live in the law and not in code (`core/law/core.yaml: shapes`). Today's checks of
today's terms' shapes are this rule and `form` (§16 item 8).

A BODY IS SPECIFIED IN ITS OWN BEAN, ONCE (core 4.12). What a body is by its own make — how it gives under load, its
shape, its section, its designation — and what kind each feature of it is are facts of that body alone, so they are
said where the body is, once each: a second `specify` of one body or one feature would let two values stand for one
fact. A feature is written by its body's bean (`hub#bore`), the spelling `join` already gives it, so one position has
one spelling. What is the body's is never said of a feature, nor the other way; a device is bodies joined, so it has
no compliance of its own, and a side or a profile is said only of a kind of feature that has one. A designation is
either's (core 4.27): a bearing is a `6203`, and a port is wired `T568B` while its body has no wiring of its own.

A FEATURE THAT FILLS A ROLE IS HELD HERE (core 4.27; why it stands as a subject: `core/law/core.yaml: shapes[feature]`).
One its body's bean does not specify is refused, as a being no bean records is. What is said of it, by a role that says
whom or what a statement is about (`by`, `of`), stands in its body's bean, so a port's facts are read in one place; a
role that only points at it (`to`, `at`) may be anywhere, as a link's far end is. And its name is no statement's `id`
there.

ONE ITS TYPE DECLARES STANDS TOO (core 4.32; why: `core/law/verbs.yaml: verbs[embody]`). A type's feature is written by its
product's bean and is a part of no body, so no role but one that takes a sayable takes it: a product's port 3 has no name on
its label, no cable and no test, and a unit's has.

## core/law/core.yaml: rules[knowing]

EVERY STATEMENT IS KNOWN BY AN ACT (the core spec §3; ratified with the core's engine, daftar #81–#84, 2026-10-01). A
statement is in the ledger because someone said it, read it, made it or derived it, and the act names who; today's `src`
was already defined as an act and a nature, so it is derived and never written (`core/law/core.yaml: provenance`). Every
statement is covered by an act. The act's moment is the save's — `now`, which the save writes — and a moment typed there
is refused, since a typed moment is where invented days came from (`core/law/core.yaml: knowing`, `core/law/core.yaml:
layers[journal]`). A statement a commit adds is known by an act the same commit adds, and only the commit that adopts
the core, a RULE-CHANGE a person ratifies, carries the moments history recorded (§16 items 3 and 4, ratified 2026-10-01,
daftar #85). An act known in another garden holds that garden's bean beside its moment there, and the commit that brings
it takes it (§16 item 14, daftar #98).

WHO KNOWS AN END SAYS THE END ALONE (core 4.30). Ending a statement changes it, and a changed statement asks for an act of
the commit that changes it. An act that named the statement would say its sayer knew the whole of it, and the bean would no
longer tell who knew it on and who knew it off. So an act's `of` may name the one key that is learned later than the rest,
`<id>.during`: the act that knew the statement stays as it was written, and goes on knowing what it says. Read as known at
a moment, a statement is then without its end until the act that knew it. `during` is the one key named so,
because any other key changed makes another statement, which its sayer says whole.

(core 3.5)

A RENAME IS READ AS A MERGE READS A PARENT (the next machinery's design, II.1, ratified 2026-10-24). git lists a rename as a
deletion and an addition, so a renamed bean's acts were fresh in the commit that renamed it and their moments, history's,
were refused (bean-rename-keeps-moments: a host's bean renamed, 2026-10-17). The commit's entry says the
rename, `- renamed: [[<old>]] → [[<new>]]`, a line the commit's rules read, and the bean it was at HEAD is its parent: a
statement it held is known as it was. A line the commit's changes do not bear out — the old bean not taken out, or the
new not added — reads nothing.

WHO WROTE IT IS A BEING (V.1, ratified 2026-10-24). A heading's writer was free text, and one garden spelled its writers
seven ways (actor-grammar): no tool could say who wrote what. The heading names a being the garden holds, by its bean —
a person, the session an agent works in — so the key that signs a commit can be checked against it once the writers'
keys exist (D17). The gate holds the grammar, a being's id; a host that writes as itself (a hub's merge, the routines
engine's) is a being too, and which being a key may name is the hub's to judge with the keys.

(core 3.7)

A NEED A PERSON MEETS IS THEIR WORD (the next machinery's design, IV.1, ratified 2026-10-24). What waits is a need on the
bean it concerns, and it is met when its person says so: the start packet of 2026-10-23 recorded each decision as a
`need` met by a `meet` the operator said. A bean whose act has no `of` covers every statement in it, so a `meet` by the
operator written beside an agent's blanket `make` was known — as the agent's own making of the operator's decision. The
`meet` by a person is known by that person's `say`, which names it or covers it; a `meet` by a document, a tool or a
release (a checklist's item met by the paper that answers it) is known as any statement is. Measured before the clause:
in the six gardens of the corpus, no `meet` by a person lacked that person's `say`.

(core 4.10) An act's `of` names a statement of its own bean by its id; a statement of another bean is written
`<bean>#<id>`, and the act that wrote its own bean's statement so was refused as covering nothing, though it names that
statement exactly. The gardener's word on the second build run's measure: it covers it, as its id does. One reader of
what an act covers holds it — the rule, the meet's own word, a reading as known at a moment, a said value's pass.

(core 4.11) A fact passes from garden to garden as it was known: the act keeps the moment it was known at, in the garden
it was known in, and each garden that hands it on is added to the act's `at`. Refusing what a third garden said kept
every exchange to two gardens: a garden that took a fact in could not pass it on, though everyone it concerned had
agreed. Read as hops, the path is the record — oldest first, each garden once, the last the one it came through, which
is the garden the taking commit names, since it took it from there. A heading's writer is a being the garden holds; at a
hub, the key that signed the commit names a being too, and an agent's session is not the key's being but works through
it: a session that `come`s through the harness whose key signs is the bridge, and the hub reads one against the other.
It reports first, because a check that refuses every commit of a session whose coming is not yet written is measured
before it refuses.

## core/law/core.yaml: rules[placeholder]

WHAT THE LAW DERIVES IS NOT WRITTEN (the core spec §4; ratified with the core's engine, daftar #81–#84, 2026-10-01). A
verb's row may give a default — before the law, the owner answers — and the engine derives the statement it gives;
written, the same statement would say again what the law already says. Today's law refused it in its own words: a legal
entry that repeats the owner (`core/law/core.yaml: verbs[answer]`).

## core/law/core.yaml: rules[order]

NOTHING STANDS ON ITSELF (the core spec §5; ratified with the core's engine, daftar #81–#84, 2026-10-01). The order has
one relation, `stand`, made-of or possible-on, and a being that stood on itself through others would be its own
foundation. A part never stands above what its whole is made of: the order of bodies is the order of foundations
(`core/law/levels.yaml: levels`). Today's gate held ownership, habitat and needs acyclic (`core/law/core.yaml:
verbs[own]`, `core/law/core.yaml: placements[habitat]`), and v1 part 2 brought that into this rule: nothing owns itself,
is part of itself, is at itself or needs itself through others (§16 item 8, daftar #92).

A READING SINCE 3.0. The rule is its reading: each stand judged on the law's ladder and the garden's stands
together, a part's level against what its whole's level is made of, and the four chains (own, part, be, need) each a
`cycle` within the beans. The cursor and a store's check read the chains from it, so they are stated once.

SINCE 4.0 a part's position on organisation is read against what its whole's is made of — or, where a kind holds no
position on organisation, its matter's —, each from what `describe` gives of it, one column a line.

## core/law/core.yaml: rules[life]

EVERY CHAIN ENDS (the core spec §5; ratified with the core's engine, daftar #81–#84, 2026-10-01). `come` is the verb of
via, the chain through which a being came to be (§14 choice 1: "all ten okay", 2026-10-01). A living being comes through
the living; a made or said being comes through hands — a being at reason — or through a tool whose own coming goes on;
and every chain ends at the crown. None is demanded: a being with no `come` is not refused. Why the chain is the life
chain, and why it ends at one: `core/law/core.yaml: verbs[come]` and `core/law/core.yaml: crown`.

A READING SINCE 3.0. Each coming read through each being it comes through: of a given line, through that line;
else through hands (a being at reason) or through a tool that comes; and no being on a circle of comings, told at its
first coming. The crown ends a chain, and is read from the law's own table.

SINCE 4.0 the given line is bios: a being whose kind holds a position on it, living or organic, comes through a
living one. An animal's work — a nest, a comb — comes through its maker as life does, and the made stays what hands make
(the operator, 2026-10-25: "Nature and organic has privilege"); a bird, at the rung sensitive, is no hands.

SINCE 4.3 a happening comes through happenings (body VII.4 of the next machinery's design, ratified as written by the
operator on 2026-10-24). A cause is a `come` between two failures: the one it names came of those it comes through. It is
written from a recorded mechanism and never from correlation, since a `come` is known like every statement, by who said,
read or derived it. A happening comes through happenings alone, and only a happening through one, so a cause never
crosses into a being's coming. Its circle is refused by the clause that refuses every circle of coming: the beings' and
the happenings' are one relation, and one loop is told once.

## core/law/core.yaml: rules[necessity]

WHAT IS NECESSARY IS NECESSARY THROUGH SOMETHING (the core spec §5, thesis 12; ratified with the core's engine, daftar
#81–#84, 2026-10-01). The necessity square is Ibn Sina's — wājib, mumkin, mumtaniʿ — and every being here is possible in
itself and necessary only through another, so a `necessary` statement names what it is necessary through. The one
exception is the crown, necessary by itself: `necessary: { of: theone }` is the one statement that needs none. His proof
that the chain ends there is under `core/law/core.yaml: crown`.

A READING SINCE 3.0. A `necessary` with no `through`, of anything but the crown, read from the law's table of
the crown.

## core/law/core.yaml: rules[squares]

THE SQUARE IS THE LAW OF DISAGREEMENT (the core spec §9; ratified with the core's engine, daftar #81–#84, 2026-10-01;
the squares as operators over statements, §14 choice 3). Contraries cannot both stand, nor contradictories, on one
statement through one source; subcontraries can. So the gate refuses what cannot hold together and leaves what can, and
two knowers' statements about one thing stand side by side until a person settles them with a `rule` (§3; §14 choice 9).
One observer gives one verdict on one statement, and a ruling waits until every speaker of what it rules on has
responded (§16 item 19, daftar #103): a disagreement is heard before it is ruled on (`core/law/verbs.yaml:
verbs[rule]`).

SINCE 4.3 a failure may be found benign (body VII.3, ratified as written on 2026-10-24). A condition that is
understood and harmless leaves the leads without leaving the ledger: an observer's response says so (`as: benign`), with
its reasons in its words, and it names the day it is looked at again. That day is an `obligatory` of the response whose
clause falls due, so the reader of what falls due reads it as it reads every clause, and no second calendar is kept. A
benign response with no such day would retire a failure for ever, which is forgetting it, so the rule asks for the day.

A NEED MAY BE FOUND BENIGN, NOT ONLY A FAILURE (core 4.12). A crossing writes a new `fail` each time a need stops
holding, so a defect that recurs — a filter that holds a counter open each time it runs — would need a new response at
each crossing, and the response is the same judgement each time. Found benign once, of the need, each failure of it is
no lead until the same review day, when it is looked at again: the judgement is said once, and the failures are still
written, so the garden keeps what happened and the leads keep only what a person must act on.

## core/law/core.yaml: rules[bearer]

WHAT A QUANTITY HOLDS FOR (2026-10-10, the operator: "yes all recommended", the dimensions placed on the ladder). The rule
was `weight`, one case: a mass is a body's. Placing every dimension on the ladder made it general. A quantity is stated
only of what its dimensions and its kind hold for (`holds_for`): a nature, or a level the being is or is made of. It
follows `made-of` alone, because the ladder keeps its two relations apart for exactly this: what a being is made of
carries its categories up (Hartmann's Überformung, his law of recurrence — a person's body still has mass and still
falls), and what a step is possible on does not (his Überbauung — reason rests on an organism, and a sayable has no mass;
followed down `possible-on`, a contract would reach matter through the taxis, reason and the organism). So a mass is a
body's, a temperature an ensemble's (a single molecule has none), a resistance a material's and what is made of it, money
an agreement's; and a quantity whose kind stands on a perceiver — an illuminance — still holds for the body it is
measured of. Information, like money, is held by what is carried, never by its carrier (`quantities.yaml:
dimensions`).

A SAYABLE HAS NO WEIGHT OF ITS OWN (the core spec §5; ratified with the core's engine, daftar #81–#84, 2026-10-01).
Weight is a foundation: it holds at a step and at every step above it, so every body has weight, and a sayable, which
takes a place in an order and no room, has none of its own (`core/law/core.yaml: foundations`). A record may still state
the weight of the bodies it is about; what is refused is a mass given to the sayable itself, as below.

(std-vocab 32: `schema_language.of_bodies`)

A sayable being has no weight of its own (`foundation_rules`), and yet a product's record states its units' weight. The
attribute says which it measures, so the rule refuses the one and allows the other, and the gate never guesses.

SINCE 4.0 a level the being is is a position its kind holds, on any line, and `member-of` is followed no more than
`possible-on`: a herd stands on its members and is not made of them, so it bears no temperature of its own. And a code of
a scheme that names the positions its codes classify (`at`) is said only of a being whose kind holds one of them, each
compared on its own line: a taxon of an organism, never of a host; no motor's class of a person; no organ's code of a
material.

## core/law/core.yaml: rules[frame]

A POSITION IS NEVER BARE (the core spec §7; ratified with the core's engine, daftar #81–#84, 2026-10-01). A being takes
its place in a frame — space∞time for a body, the taxis for a sayable — and a position is a dot in a system: a calendar,
a reference system, a filesystem, an address space, each with its one form. A position stated as though one system were
time or place itself, or in a second spelling, is how one analysis read fresh on one host and stale on another the same
minute (`core/law/systems.yaml: systems`). A position finds its other half by its complement — stated, the bearer's, or
the system's — since place and time are each only with the other (`core/law/core.yaml: complements`).

## core/law/core.yaml: rules[names]

A NAME GIVEN ONCE NAMES ONE BEING (the core spec §8; ratified with the core's engine, daftar #81–#84, 2026-10-01; a name
is a statement, §14 choice 6). A namespace — a garden, a maker, DNS, the mail system — gives a name, and its row says
whether it gives it once; a name given once establishes an identity, so two beings it names are refused. The standards'
namespaces are the core's, and a mailbox and a telephone line, which may be shared, name without establishing (§16 item
6, 2026-10-01: "Ship them in core/law"). A garden's id is the root of its history, read from git, and a name a garden
gave crosses qualified by it (§16 item 8, daftar #92); why a name carries its birthplace is under
`core/law/namespaces.yaml: namespaces`. A name is in the one form its namespace gives (§16 item 18, daftar #102).

ONCE, WITHIN WHAT (core 4.28; why a row says so: `core/law/namespaces.yaml: namespace_shape`). One rule holds a name
given once in the garden and one given once within a scope: the second is compared with the names of its own scope alone.
A name that should say its scope and does not is refused, since nothing could be compared with it; `unknown` says nobody
said, as for any role that is asked for, and such a name is compared with none. A scope on any other name is refused too:
a reader would take the name for unique there, and no rule would hold it. And nothing is named within itself by one
namespace, since a name read whole by following its scopes would have no end. Two namespaces may name two beings each
within the other, since no name is read across both.

## core/law/core.yaml: rules[layers]

EVERY PASS HAS A ROW, OR IT IS REFUSED (the core spec §10; ratified with the core's engine, daftar #81–#84, 2026-10-01).
A file stands in one layer, and the layer map decides what may flow where (`core/law/layers.yaml: standing`); a garden's
material comes from places of unequal standing, so a pass stands only where the flow table grants it
(`core/law/flows.yaml: flows`). Of the rows that hold a pass the nearest decides — one naming the act what it carries is
known by nearer — and of two as near, a refusal; `ratified` is granted only to the party a garden's own row names (§16
item 14, daftar #98). A session's pass log only grows, and a commit that stages one claims the session, because a claim
needs something to be checked against (`core/law/terms.yaml: terms[pass_log]`; §16 item 16, daftar #100).

## core/law/core.yaml: rules[ratify]

A PERSON RATIFIES THE LAW (the core spec §4: every verb but the face's is a row, "proposed and ratified as the law is";
ratified with the core's engine, daftar #81–#84, 2026-10-01). A change to the core, to a verb's row, a kind, a namespace
or a flow is a change to the law, so it is a RULE-CHANGE, said distinctly in its entry, and a person ratifies it
(MODEL.md, the Contract of Parts). A grant to ratify is the gardener's own act — on the gardener's bean, said by the
gardener — as today's gate held (§16 item 8, daftar #92).

## core/law/core.yaml: rules[consent]

ANOTHER PERSON IS NOT THE GARDENER'S TO PUBLISH (taken over from today's gate in v1 part 2, §16 item 8, 2026-10-01: "do
the pending items including consent and other old gate checks", daftar #92). A garden's git is copied whole to every
clone, so a person who is not the gardener is kept by name only on their own word — an `agree` of theirs to an agreement
held here, or the garden they keep, met here — or under an opaque id, and no commit places them somewhere in the future,
in git. Why, and why taking a proposal is not accepting it: `core/law/verbs.yaml: verbs[agree]`. A `decline` is the word
of the one the statement it declines names, and one who `represent`s another acts for someone else (§16 item 19, daftar
#103).

(core 4.11) A person's consent is to a garden keeping their facts, and gardens meet only by proposal; so the consent may
say which gardens it does not reach, in the agreement the person agreed to, as a prohibition the law can read: a
`forbidden` whose clause names `gardens`. What it keeps from them is what is the person's or concerns them, the two ways
a bean is a person's. The refusal is of the `propose`, the act of offering, and the tool that makes a proposal asks the
same judge, so a forbidden garden is not offered what it may not have, whether the offer is written as a statement or
made as a file.

## core/law/core.yaml: rules[harm]

WHAT HARM CAN COME OF IS KEPT OUT OF GIT (taken over from today's gate in v1 part 2, §16 item 8, 2026-10-01: "do the
pending items including consent and other old gate checks", daftar #92). Git keeps only what may travel
(`core/law/core.yaml: beside_roles[held]`): a private-key block is refused in any file a commit stages; special-category
material is written only sealed, its sensitivity following the code and not the field it sits in
(`core/law/registries.yaml: knowledge_scheme_form`); a sealed statement keeps its verb and its id and holds a pointer,
and a commit that seals one says so. Harm is read from what a bean holds, so a sensitivity below the one its bean
derives is a person's own word (`core/law/verbs.yaml: verbs[rate]`).

WHAT IS HELD IS OPENED ONLY BY A GRANT THAT NAMES IT (2026-10-12, ratified by the operator: "Naming rule for both"). A
grant with no `cover` opens the whole of each bean it covers, and a sealed statement is a statement of the bean: so a
grant made to let someone read a person's bean — their title, their agreements — opened what was held off git of them
too, their phone, a number the law keeps only sealed. Nobody granting the bean meant that, and nothing in the grant said
it. A held value is the one part of a bean whose opening must be said: a grant opens it only where it names it — its
part in `cover` (the statement's verb, its verb narrowed by its `as`, or `body` and `details` where a record held off
git is pointed to from), or the statement itself in its `of` — and the gardener, who keeps the store, as ever. The
consent it was kept on still bounds it: once the word it is held `while` no longer stands, nobody is sent it. The rule
is the law's own `may` (`bin/pass.py`, asked with `held`), so the view's pages, its one write path and any host ask the
same question; a host whose `may` cannot ask it writes a held value for the gardener alone.

THE PERSON IT IS HELD OF READS IT (2026-10-12, a gap the operator named: "a person reading their own held contact
sees their opaque id"; ratified by the operator 2026-10-13). What is held off git of a person is theirs before it is anyone's: a person a
grant lets read their own bean reads what is held of them in it — their name, their phone — without a grant naming it
to them, as the gardener does. To read, never to write; their own bean, nobody else's; and still only while the word it
is held on stands.

## core/law/forms.yaml: forms.cover

ABSENT, THE WHOLE — BUT NOT WHAT IS HELD (2026-10-12). The cover's default is the whole bean, its header, body and
statements, and stays so; what is held off git is the exception, opened only by name (`core/law/core.yaml:
rules[harm]`).

## core/law/forms.yaml: forms.weighing.at_most

(core 3.2)

Saaty's bound on a weighing's consistency ratio, 0.10, was written in core/reckon.py and in the form's words: it is the
form's row, read by the one judge of a weighing.

## core/law/core.yaml: rules[room]

TWO BODIES ARE NOT IN ONE ROOM AT ONCE (taken over from today's gate in v1 part 2, §16 item 8, 2026-10-01: "do the
pending items including consent and other old gate checks", daftar #92). A body takes room in its frame and a sayable
takes none (the core spec §5), so a location, a port on an address and a person's hours are each held by one at a time:
a placement that takes room excludes others (`core/law/core.yaml: placements`), a port on an address is one listener's
at a time (`core/law/profiles.yaml: profiles`), and a happening takes the hours of those present (`core/law/kinds.yaml:
kinds[event]`). What else cannot overlap is the garden's to declare, as below.

(std-vocab 32: `schema_language.exclusive`)

DECLARED, AND ON NO TERM (24.0). Some extents cannot overlap for one being in one role — one person booked twice for the
same days, one room lent twice — and the check is across every bean of the garden, not inside one. The construct is in
the language so that a garden which needs it writes it in its own VOCAB.md, as a RULE-CHANGE; the law puts it on no term,
because nothing the standard holds is exclusive for every garden.

A POINT IS ONE ROOM; AN AREA HOLDS MANY (2026-10-12, the operator's choice of a law change now, over the place widget's
work alone). The rule was written for a rack's slot and a coordinate, and it judged every position alike: two persons
who live in one city, each `be { at: "osm:relation/6663864", as: location }` — what a person who picks the city from the
place widget's list is placed at — were refused as two bodies in one room, and so were two in one country
(`iso-3166`), one postal code and one network (`10.0.0.0/8`). Measured on the gate before the change, each is refused;
two at one coordinate are refused too, and should be. A country is not a room. So the rule asks only of a position that
names a point, and each place system says which its positions name (`core/law/systems.yaml: system_shape.covers`); a
garden's own system that says nothing is read as a point, as every position was, so nothing that passed stops passing.
The alternatives: the gate's own list of the systems that name points — the rule would keep a copy of what the systems'
law is for saying, and a garden's own system could not be on it; and the law left as it was, the widget writing
`as: place` for an area it picks — right for the widget, which does so too, but a person who writes `as: location` at
a country by hand, as the language invites, would still be refused for something true.

WHAT IS AT A FEATURE IS IN ITS BODY'S ROOM (core 4.27). A jack pressed into a panel's slot is written at the slot, and is in the
room the panel is in: a slot is an opening of the panel, with no room of its own. So a body placed at a feature of
another is read as at that other, and the two may share one place.

## core/law/core.yaml: rules[vacancy]

WHOEVER DECLARES A POSITION ACCOUNTS FOR IT (taken over from today's gate in v1 part 2, §16 item 8, 2026-10-01: "do the
pending items including consent and other old gate checks", daftar #92). A row a garden adds to the law is used by a
statement or a bean, or says why it is vacant, because an unstated absence and a deliberate one must not look alike
(`core/law/systems.yaml: systems`). The duty falls on whoever declares the row, so the law's own vacancies bind no
garden that adopts it, and a garden answers for its own (`core/law/vacancies.yaml: vacancies`); the reasons a vacancy
may give are `core/law/vacancies.yaml: reasons`.

A ROW OF A TABLE SAYS IT AS THE LAW DOES (core 4.29). A kind, a level, a namespace, a verb and a unit of a garden's could
say why they are vacant, and a row of a table could not: it was one word in a list, with no place for a reason. So a
protocol no service speaks for now, or a job nobody does yet, had to leave the law and come back, a change to the law each
way, and turning a service off was refused until its row went too. Written `{ row, vacant, why }`, the row stays, and it
stands whether or not something uses it, as the law's own vacancies do: that one is taken is evidence. Its reason is one
of the law's, because a reason from a list can be asked — which rows are expected, which are empty on purpose — where a
sentence can only be read; and the words are asked for beside it, because a reason alone does not say what would fill
the row. A mapping that says no vacancy is refused: a row with nothing to say is its name alone, so it has one form.

Neighbours weighed: words alone, as a garden's other rows say it, which leave nothing to ask; and the list for every row a
garden may say vacant, at once, which would refuse the words gardens have written there, and no tool can choose a reason
for them.

## core/law/core.yaml: rules[kept]

WHAT IS KEPT IS NOT DAMAGED (taken over from today's gate in v1 part 2, §16 item 8, 2026-10-01: "do the pending items
including consent and other old gate checks", daftar #92). The journal is appended and never rewritten — the queue,
which is edited in place, stands apart for that reason (`core/law/core.yaml: layers`) — and only what a commit adds to
it is judged, so its history keeps the forms it was written in (`core/law/core.yaml: layers[journal]`). A series' part,
once written, stays as it is: its rows are the garden's own facts, too many for a bean (`core/law/layers.yaml:
standing[estate]`). What a commit takes out of a bean is named in its entry, nothing it keeps is emptied, and every bean
keeps a body.

CLOSED BOOKS ARE KEPT, BY THE COMMIT (2026-10-13, the books' design; the operator: "Yes yes", to a close as a `pin`).
Closing a period in books fixes what was read through its last day, so a report given on it stays true. A rule that
compared each change with a moment of closing could not order two saves within one minute, while the journal's headings
were by the minute — nor, to the second since, two saves in one second, or two machines' within the half minute their
clocks are held to; a commit orders them exactly. So a close is the books' reading through a day, pinned at a commit, as
any reading rests on one (`core/law/verbs.yaml: verbs[pin]`), and the rule asks of each commit only this: whether a
payment, a booking or a match the closed books read — the entity's, in that chart — on a day on or before the closed
one, and in its bean at the pinned commit, is taken out or changed. A correction is the move's reverse and a booking
after the day; what comes after the close with an earlier day is read on the first day after it, as the difference.
Nothing of the books is stored at closing: the commit is.

(core 3.5)

THE LANGUAGE IS HELD TO ITS PIN (the next machinery's design, II.2, ratified 2026-10-24, option A). An agent changed a garden's
copy of the view asset's check until it passed, and no gate judged it (release-tool-edited-in-garden); a garden ran a
patched asset that a pull would overwrite (view-asset-garden-patch). A garden's verdicts are its release's only while its
tools are: so the release carries the SHA-256 of every file it ships (`seed/LANGUAGE.sha256`), signed by its tag with the
tree that holds it, and a commit that adds or changes such a file is refused where the file does not hold its digest —
RULE-CHANGE or not, since a change to the language comes through a release. The digests change only in the commit that
adopts a release, which moves `daftar_release` and says RULE-CHANGE, and a merge brings them as the other side committed
them. Only what a commit stages is read: what came before was judged when it was made, and a hub replays every commit.
The tools that judge say first where the copy they run differs, so their verdict is read as that copy's. A digest is of
a file as git keeps it — in text a CRLF is read as LF — so a checkout that turned its line ends holds the release's file.

(core 4.11) The language held to its pin left two edges. A file the release keeps could be taken out, since only a file
added or changed was read; and the commit that adopts a release was exempt whole, so a file patched together with a
digest to match came in with it. A deletion is refused where the garden still receives the file from its release; what a
release no longer gives a garden — by a later release, or a profile left — the commit that adopts it, or moves the
profiles, removes. The adoption is held to the release it names: the tool that lays a release proves every laid file
against the tag's digests, and the tag's commit, as it lays them, and writes what it proved in the entry — the tag, the
commit, the digests' own SHA-256 — so the commit brings the digests it names and every file it changes holds its digest.
The gate cannot fetch the tag; the entry names what any reader holding the release can check.

## core/law/measures.yaml: forms.clause.attrs.gardens

(core 4.11) The gardens a prohibition in a person's consent agreement keeps their facts from. A list of `garden` beans,
because another garden is known here only by its bean, named by its id; of a `forbidden`, because reaching a garden
under an agreement is what proposing already is, and what a person may forbid is the exception.

## core/law/core.yaml: rules[line]

WHAT HOLDS A LINE HOLDS ITS FORM (the core spec §16 item 12, v1 part 6, merged by the operator as daftar #96,
2026-10-02). A line is any ordered run of positions — time, a walk, a being's own lines (the core spec §5; the operator:
"you can use line a general", 2026-10-01) — and a series, a walk with its courses and moves, a reading and a pin each
have a form the seven roles alone do not say. One rule judges them, through the one reader of each: a series by its
channels (`core/law/lines.yaml: forms.series`), a course by its walk, where a case stands read and not stored
(`core/law/verbs.yaml: verbs[move]`), a reading by the closed list of operations (`core/law/lines.yaml:
selection_form`), a pin by a commit the garden has (`core/law/verbs.yaml: verbs[pin]`).

(core 3.5)

A PIN MAY NAME ANOTHER REPOSITORY (V.4, ratified 2026-10-24). A run of the suites is an observation of the daftar
codebase at a commit of its own (results-through-the-mechanisms), and a reading across gardens rests on the other
garden's commit: neither is a commit this garden has, and `pin_form`'s `garden` had declared one that nothing checked.
A pin `through` a garden or a codebase names that repository's commit, `<root>@<object>`, the root one a host keeps a
clone of it at. The gate holds `through` to a `garden` or a `codebase` bean and refuses none of its commits: whether a
repository's history holds one is a fact only a host with a clone can read, and a verdict that depended on the machine
would pass on one and fail on another. bin/where.py reads it there — PINNED, NOT-IN-CLONE — and HOPED where the host
keeps no clone.

## core/law/core.yaml: rules[measured]

WHAT IS MEASURED IS IN ITS FORM (the core spec §16 items 13 and 19, v1 parts 7 and 12b, merged by the operator as daftar
#97 and #103, 2026-10-02). How well a quantity is known, a region, a repetition, a clause's terms and what a placement
takes are measures the seven roles do not say, each a form of core/law/measures.yaml, and one rule holds them. Why each
is as it is: `core/law/measures.yaml: uncertainty_form`, `extent_form`, `recurrence_form` and `forms.clause`; what a
placement takes, and never more room than its host holds, `core/law/core.yaml: placements`; a weighing's judgments,
`core/law/verbs.yaml: verbs[weigh]`; a mark said at both ends, `core/law/verbs.yaml: verbs[mark]`.

SINCE 4.3 a need's `interval` is in this rule's care (body VII.2, ratified as written on 2026-10-24). How long
the reading that meets a need may be silent is a length of time, as a step's `usually` is: an extent on time with no
ends, a measure or cells of a calendar's level.

## core/law/core.yaml: rules[profile]

A PROFILE ADDS, AND NEVER REWRITES (the core spec §16 items 17 and 19, v1 parts 11 and 12b, merged by the operator as
daftar #101 and #103, 2026-10-02). A profile's words are general to a kind of garden rather than to all, so a garden
takes one by name (VOCAB.md `profiles`) and what it gives — a verb whose home it is, an attribute it adds to a form of
the core — is used only there: a garden that manages no code inherits no code words (`core/law/profiles.yaml:
profiles`). What its forms hold is judged as the core's are: a page draws each drawing of its bean once and all of them,
its values are named once, and what a drawing names is there.

## core/law/terms.yaml: terms

(std-vocab 32: `retired`)

A REFUSAL SAYS WHERE IT WENT. A name the law took back was refused as "declared by no term", which tells a writer
what is wrong and not what to write instead; for one release the hint for the anchor's `authority` lived in the
gate — a rule stated in a tool, not in the law. `retired` states each name, where it was written (an anchor, a bean,
a term, a schema, the manifest) and where it went, and the gate keeps no list of its own.

What went, and why. `scope`: read by nothing, and false on every minted name; the term and the name's own form say
it now. `between`, `agreement_ref`, `conflict_rule`: declared with no schema, so each checked nothing; `parties`,
`words` and a clause say it with structure. `balance`: a stored copy of what the transactions say, which drifts.
`iso_date` (27.0): one calendar held as though a day had to be in it; `position` holds every Gregorian day it held, and
the days of every other calendar besides, and no term of the law used it. `date`, `moment`, `date_or_moment` (27.0):
one position held to three units, folded into `position` (`value_types[position]`).
`attributes`: a second bag for the one purpose `details` serves. The `facets` term: three prose rules that nothing
checked, now a registry whose walk is checked. `values_consistent_with`: a guard against a list's own copies, whose
last user became registry rows. `seeds_from`, `created`, `models`: manifest keys that nothing read; what a garden
took in is in its journal and in the captures on the other garden's `garden` bean, when a garden began is its first
commit, and who wrote there is in the journal and in git.

What went at 22.0, and why: the law's words took their Greek roots (`natures` says why, and what else was on the
table). A bean's `kind` is its `genos`, the registry `kinds` is `gene`, and a garden's `local_kinds` its `local_gene`;
the schema's `required_on_kinds`, `only_on_kinds`, `must_equal_kind_attr` and `entry_form_from_kind_attr`, `bean_id`'s
`kinds` and the minted form's `form_kind` follow them; the natures `physical`, `metaphysical` and `living` are `soma`,
`lekton` and `empsychon`; and the crown's `god`, `nature` and `love` are `theos`, `physis` and `agape`. Each row says
where its name went, so a garden not yet upgraded is refused with the new word, never read as nothing. `nature` is a
name retired at the crown and is still a bean's attribute, and `kind` is retired on a bean and is still a mapping's: a
name retired in one place may be live in another, and a row's `at` says which.

## core/law/core.yaml: roles

(std-vocab 32: `senses`)

ONE NAME, ONE SENSE, JUDGED ONCE (24.0). What an attribute name means is read from its domain, over every term the law,
its profiles and a garden declare, by bin/dmform.py. A name two domains give — `at` a moment in one term and a file
pattern in another — or a name spelled as a term or a table that takes none of it is a finding, and each finding is a
row: the one sense its uses share, in words. A finding with no row is a second sense and is refused, so a new name is
chosen where a new sense is meant; a row whose finding has gone is refused as stale, since no judgment outlives its
cause. Structure answers first, and a row only where structure cannot: an attribute taking a row of the table it is
named for (or of the one named for many of it, `view` of `views`), of the table whose key column carries its name, a
key of that term, or the attribute of the term it names, is in its sense without a row; a value type on a dimension
gives the dimension, so a day and a moment are one sense at two precisions; a domain nobody declared gives no sense to
compare; and a retired name is retired at its own position, which no attribute inside a term is.

The rows were a judgment kept in one test, over the one profile with an asset; the law now carries them, and the gate
asks them of every garden. A garden judges its own term's finding in VOCAB.md, and a garden's term giving a name the
law judged a domain the law's row did not judge is a finding of the garden's too: that row judged the domains it saw,
and whether the new use is in its sense is the garden's to say, in its own row, or to rename. Where a finding
was one sense under two names, the names were made one: a pass says `from` and `to`, as a flow row does; its metadata
counts `characters`, and nothing counts lines; a datum's `direction` is before or after, as an order's is ascending or
descending; a table of a view reads a `series`, which is what it points at; and a fixing position's `origin` is an
origin, in the form every position's origin takes.

## core/law/core.yaml: roles[as]

THE SEVENTH ROLE IS ARISTOTLE'S ὡς (2026-10-11; the operator, shown both words in Aristotle's own use: "yes make it
ὡς"). Aristotle has two words for "as", and keeps them apart. ὡς is the way in which a thing is what it is said to be:
of the causes of a statue one is a cause ὡς ὕλη, as matter, the other ὡς ὅθεν ἡ κίνησις, as whence the motion, and one
of the ways is ὡς τὸ ἐξ οὗ, as that out of which — the law's `made-of` (Physics II.3 195a); and, beside a verb's object,
what a thing is taken or used as, a room ᾧ ὡς ταμιείῳ ἐχρῆτο, used as a storeroom (LSJ, ὡς Ab.II.3). ᾗ is in so far as,
qua: the side of the doer an act belongs to — the doctor builds οὐχ ᾗ ἰατρὸς ἀλλʼ οἰκοδόμος, not as doctor but as
builder (Physics I.8 191b4) — and being qua being, τὸ ὂν ᾗ ὂν (Metaphysics Γ.1 1003a21), after which the role was first
named.

Of the law's twenty-one verbs that take `as`, two or three give the capacity a doer acts in — `do` a job, `represent`
another, a party's part in `agree` — which is ᾗ's ground. The rest give the way of the relation, or what a thing is
taken as: placed as presence, standing as made-of, acquired as bought, named as a name, measured as a property, a
response given as a dispute. ᾗ cannot say those, ὡς says them all, and the capacity besides. So the role is named for
ὡς, and ᾗ is kept in its source as the case where the doer's capacity is meant. Nothing a garden writes changes: the
role's meaning is as it was, and only the word it is named for is corrected.

## core/law/core.yaml: knowing

(std-vocab 32: `provenance_record`)

THE RECORD EVERY FACT CARRIES, DECLARED. The merge has read `from` since a generated fact first borrowed the
weakest standing of what it names, and the law declared nothing about it, so a provenance record took any key. It
declares five now. `from` also gives a person's words read in a transcript an honest form: the fact is theirs —
`asserted-by-human`, by them — and `from` names the document it was read from, where the alternative was to call it
an observation of a file, which says the wrong thing about who said it.

`garden` is the one attribute a crossing adds. It is stamped once, by the garden a record was made in, when a
proposal carries the fact across, and never changed — so an assertion that arrives from another garden is still that
person's assertion, and the guard that an inference never overrides it holds across the boundary without a single
new rule. It must name a garden this one knows: a fact from a garden nobody recorded has no one to ask.

(std-vocab 32: `provenance_record.origin`)

STAMPED, NOT TYPED (23.0; since sources-by-nature, `as_of` read `by: save`), for the reason the journal heading is (20.0) and with the same reading of the clock. The
day of writing is a fact the writer is the one source of, and a writer who types it types a remembered day: measured
on a local model with no date in its context, every `as_of` it wrote was the nearest date in view — the forms'
example day, or the gardener's own stamp read in another bean. The gate cannot tell a typed day from a read one by its
form; it can tell whether it is the day of the heading the same commit adds, which the heading's tool read from the
clock. So one reading dates both, and there is no second register: a stamp is judged against versioned history that
any clone can read, and only where a commit adds it — a record left as it was is never re-judged, so no garden
changes on crossing. A record is matched by what it is — its src, its by and its day — not by where it sits: a
conflict wraps records, a settlement unwraps them, a bean is renamed, and none of that is a day of writing. Where a
stamp came from belongs to the value, not to a position: a record taken in from another garden carries that garden's
`garden` and keeps its stamp; the merge engine's own record says `merged`, because when a merge happened is git's to
say. Neither is an escape a writer can type: this garden's own id exempts nothing, and `merged` passes only on the
merge engine's record.

(std-vocab 32: `acts`)

TWO QUESTIONS, NOT FIVE ANSWERS (sources-by-nature, ratified 2026-09-26). Part 10 wrote five origins — said, stamped,
observed, law-owned, composed — beside a list of clocks and a table of each domain's default, while where a crosswalk, a reckoning and a
datum come from, how a `provenance_src` is known and what fixes a boundary each answered the same question in a list of
its own. Laid side by side, every one of those names answers two questions at once: HOW the value came to be where it
is, and WHAT KIND of source it came from. `said` held a person and a document; `composed` held a minted name and a
digest; `observed` was a reading of a body. So the law asks the two apart. The act is one of four — made here, derived
from what was given, read off the world or a clock, said — and the source's nature is one of the natures a being
already has: a machine's clock is soma, a document lekton, a person empsychon. A tool's output is physis, derived by a
body from what it was given; a document's word is logos; a person's is agape.

`by` names the few places where WHO performs the act changes how it is judged: the save reads the clock, and a typed
value is refused (`save`, once `stamped`); the reckoner reads it at the moment of reading (`reader`); the schema owns the
values (`law`, once `law-owned`, widened by the gardener on 2026-09-26 to the beings, parts and fields a garden holds,
since the gate resolves every one); another garden said it, and the flow law judges it (`garden`). A reading typed by
its recorder has no `by`: the recorder may report a reading made before the entry that records it, so `now` is offered
and a typed value stands.

The order is DERIVED, not written: acts lightest first — what is made holds nothing given, what is derived holds
nothing its inputs did not, a reading can be read again, and what is said can be asked of the one who said it — then the
natures in their own order. That is the provenance rank as it always stood, and it places a value it never had a place
for: a document's word, above what was read off the world and below a person who can be asked.

(std-vocab 32: `provenance_record.attrs`)

BETWEEN GARDENS IS A ROUTING DOMAIN, AND A NAME CARRIES ITS PATH (24.0, ratified 2026-09-26). A garden is an autonomous
system and its `garden_id` its number; a being's name, announced from garden to garden, is a route. The receiver trusts
only its peer — the last hop, a garden it met — and records the rest as said, not verified: `garden` the origin, `via`
each garden after it, appended by the one that passes it on and never rewritten. A path holding the receiver's own id
after its origin is a loop and is refused, as a path-vector protocol drops a route carrying its own number. Facts do
not travel this way: what a third garden said is still not a garden's to pass on; only the name, and a person's
`consent` with their name, as a community travels with a route.

(std-vocab 32: `schema_language.origin`)

EVERY POSITION SAYS WHERE ITS VALUE COMES FROM (24.0, the Leviathan's Body 2, ratified 2026-09-25). A tool that
must know whether a day was someone's word or the clock's kept its own list of names — `as_of` and `observed` in the
forms, in the save, twice in the gate, and once more in the bench's tracer — and five lists of one fact drift. The
position says it instead, once — `origin: {act, nature?, by?}` — and every reader asks bin/dmpass.py. It is stated only where
the domain's default is wrong, and the gate refuses one stated equal to its default, so the statements that exist are
exactly the exceptions a reader should notice.

It began as `stamped: true` (the release of 2026-09-25, F8, with a platform case's finding that a typed move's moment is
invented): a move records the moment it was made, and a typed moment is exactly where invented days came from, since a
writer types the nearest time in view. `by: save` is that facet with its siblings: the save writes `now` away — the
day of its heading at a date, the heading's whole moment at a moment, read from the position's type — and the gate holds
a value a commit adds to the reading of a heading the same commit adds. The save finds a `now` by the attribute's name,
so one name read as a day in one place and a moment in another is refused: it could not tell which to write. The day of
`as_of` keeps its own statement (`provenance_record.origin`) because it lives on every record, not on a term; so does
the journal's heading (`journal.origin`).

BY LIFE (31.0). The provenance guard ranked a person's word above a document's through the natures' order (soma, lekton,
empsychon). With empsychon retired a person is soma, which would have put their word below a document's. What made it
the top was never a nature: a person can be ASKED, because they live. So an origin may say `alive: true`, and the order
is by act, then by life, then by nature — `asserted-by-human` is said by a body alive, and stays the top.

## core/law/core.yaml: natures

(std-vocab 32: `natures`)

THE GREEK NAMES (22.0). The law's words for what a being is came from four traditions at once: the crown's root was
Spinoza's god (`Deus sive Natura`), its branches Descartes' extension and thought and Spinoza's conatus, said in English
as `nature`, `logos` and `love`; the natures were `physical`, `metaphysical` and `living`, and a being's type its
`kind`. One of them was wrong in its own tradition: in Aristotle, metaphysics — τὰ μετὰ τὰ φυσικά — studies being as
such, every being, and not the ones that are not physical; a service or a contract is not "metaphysical". So each word
was given its Greek root. Every choice below was put to the operator with the ones beside it, and ratified on
2026-09-24; what was not taken is kept here, so that a later reader sees what else was on the table.

THE NATURES — `soma` · `lekton` · `empsychon`, from the Stoics: σῶμα, a body, a being with extension in space —
machines, hardware, sites; λεκτόν, the sayable, what exists by being said and agreed — code, domains, contracts,
organisations, designs; ἔμψυχον, the ensouled — persons, and running instances while alive. Taken because each is
exactly what the law already meant. Not taken: `physis` · `nomos` · `psyche` — Aristotle's contrast of what is by
nature (φύσει) with what is by convention (νόμῳ), with ψυχή for the living: crisp as a pair, but a machine is an
artefact of τέχνη, which Aristotle would not call physis. Not taken: `somatic` · `asomatic` · `empsychic` — the Stoic
pair written as English adjectives, closest in shape to the old words, and so the least surprising in a bean.

THE CROWN — `theos` · `physis` · `logos` · `agape`: θεός, the root every chain ends in and no bean names; φύσις for the
bodies; λόγος, kept, for the sayable; ἀγάπη, love that does not possess, for the ensouled — so "only love holds a
person, and only while alive" keeps its word. Not taken, for the third branch: `oikeiosis` — οἰκείωσις, the Stoic
"making one's own", by which a living being belongs to itself from birth: the most exact word for "unownable by
another", but it loses the word love. Not taken: `psyche` — ψυχή, life itself: plain and familiar, but it says life,
not love.

THE TYPE OF A BEING — `genos`, and the registry `gene` (γένος, γένη). Not taken, and the one the agent recommended:
keep `kind`. Kind, γένος and genus share one Indo-European root, *ǵenh₁-, to beget, so the English word is already the
Greek one, and renaming it touches every bean for no change of meaning. The operator chose the Greek word, so that the
law says in one tongue what a being is. What `kind` means besides — a network treatment's kind, a mapping's — is not a
being's type, and was not renamed (`terms[kind]`).

THE PAGE ON BEING — the public page once called "philosophy" is `Metaphysics` (τὰ μετὰ τὰ φυσικά): with the natures
renamed, the word no longer collides with a value on a bean. Not taken: First philosophy (πρώτη φιλοσοφία, Aristotle's
own name for the study, and the one the agent recommended); Ontology (ὄν and λόγος, a coinage of the 1600s).
Since 2026-09-26 the page is `Model`, by the operator's word ("now that we use another term for the kind lets rename
the github pages's website's metaphysic to model"): with `genos` where `kind` was, the page is named for what it
shows, the law's own `MODEL.md`, and not for a tradition.

KEPT AS IT WAS — the bean attribute `nature:`, the registry `natures` and a genos's `of_nature`. Its Greek word, φύσις,
is now the crown's branch for bodies, and `physis: soma` beside a branch called physis would read badly. Recorded, and
not taken: οὐσία (ousia), being or substance.

A rename every garden carries is a MAJOR version, and nothing in it is a person's to decide, so all of it is
translated: `bin/dmupgrade.py` renames the structure of every bean and of VOCAB.md when a garden crosses into 22.0, and
leaves its comments and prose as the garden wrote them. The law's `retired:` list names each old word, so a garden not
yet upgraded is refused with the word that took its place — never read as though it said nothing.

THE ROOT (31.0): LIFE IS NO NATURE. The operator asked whether `empsychon` had been mistaken for a sibling of `soma` and
`lekton`: "The soma is a three dimentional place occupying being, and a lekton is an (type and series) occupying in order
layer, and the thing is alive whitin the lifecycle of its genos, rock while being, tree while breathing, animal while
heart beats, instance while running, contract while holding, law while enforcing". It had been, by the law's own sources
and by its own record. In Spinoza, conatus is not a third attribute beside extension and thought: each thing, as far as
it can by its own power, strives to persevere in its being (Ethics III, P6) — every thing, under either attribute. In
the Stoics whose Greek names the law took, the ensouled (ἔμψυχα) are a kind of body, and the sayables (λεκτά) are among
the incorporeals: the ensouled is a division within bodies, not a third beside body and sayable. The law's own record
said so the day the natures were ratified ("a person is a living PHYSICAL thing", held as an idea), and a virtual machine
was made `living` because it "lapses at teardown" — as a domain, a registration and a contract do, which were lekton.
For identity the law never told lekton and empsychon apart (both logical); what empsychon alone decided was the crown
`agape`, which only a person used, and a person was pinned to it by genos already.

So the natures are two: `soma`, a being that takes room in space, standing at a level of `complexity`; `lekton`, a being
placed in an order, a register or a habitat. A person is a body, an organism — recognised only by registers and their own
word (`identity_policy.refined_by`); an instance and a virtual machine are placed by their habitat and are lekton. Life
is each genos's (`gene` `alive_while`), and the crown is the life chain (`crown`). The rename is a MAJOR version,
translated by `bin/dmupgrade.py` by each bean's genos; `empsychon` is in `retired`, so an un-upgraded garden is refused
with the word that took its place.

== NATURES: the root axiom layer (added 2026-08-02, P3 / plan D1, human-ratified rule-change) ==
`nature` is the ROOT of the type system and `genos` (until 22.0, `kind`) is a REFINEMENT of it, not a parallel
taxonomy. Every bean carries a nature; every genos declares the `of_nature` it refines; the gate holds the
two equal. Policy that used to be stated per genos (anchor family, minimum anchors) attaches HERE, so a
new genos inherits a coherent identity policy for free and may override only if it truly differs.
The crown itself is a MODEL axiom (MODEL.md Ownership), never instantiated as beans.

(std-vocab 32: `natures[soma].establishing_anchor_family`)

serial / mac — bound to the matter itself. (`wg_pubkey` was listed here until 19.0; it never was.)

(std-vocab 32: `natures[soma].min_establishing_anchors`)

required once identity.status is `confirmed`

(std-vocab 32: `natures[lekton].establishing_anchor_family`)

url / fqdn / git remote / manifest or doc id

## core/law/levels.yaml: levels

(std-vocab 32: `complexity`)

THE ORDER OF BODIES IS THE ORDER OF FOUNDATIONS (31.0). The operator: "every being made sits on the previous less
complex structure", and, of ranking a body by a measured rate, "the basic plant is more efficient than the latest
photovoltaic transformers, so the rates are not accessible from the law scope for reasoning, abstract logic is". So a
level STANDS ON the levels it is built from, and complexity is that relation and nothing else: A is more complex than B
exactly when A stands on B, directly or through others. The order is partial — two bodies on different lines are not
comparable, and the law says so instead of inventing a rank: a device does not stand on a cell, and a tree does not stand
on a chip. The levels are the levels of organisation (the operator's choice among the ladders offered: his six degrees
of the dot, the atom, the mineral, the plant, the animal and the rational, and the levels of organisation), in four
lines: matter, the living, material, the made. A made body stands on what it is made of, never on its function: a host
is a device, and what it does beyond keeping its form is lent by its makers and keepers through its life chain. The
powers of the old ladder — to breathe, to sense and move, to reason — are no levels: every organism stands on the same
foundations, and the powers are what a genos's `alive_while` names. Declared whole, from the dot of matter up: a level
no genos stands at is held for the body a garden will one day keep, and the gate needs no vacancy for it, since no term
of a bean takes a level — a genos does. The gate holds the one consequence it can: a part never stands above its whole.

THE LADDER (32.0). The operator: "we keep the dot as indivisible and define the the structure of the space∞time … lets
take it as the base for the atom or dot of the soma body جسم an organization of its atoms make matter ماده, also by nature
the gravity but in the gerenal form of it meaning وزن applies to it as an upstream rule … the next level will be gravity
in general (گرانش) which is the organization of the orders (جهت) where bigger and smaller start to mean, and the balance of
the matter on top of that is which bios حیات is possible and standed on … ratio is standing on the organization of
matter, on the balanceness of the ratio itself and on the level of the organization of the life, there is wisdom or love
standing which is also the other pin point of the dot from the other side". One definition makes it an order: B stands on
A when B is possible only where A is, and A is possible without B. It hides two relations the law keeps apart —
`made-of`, the lower in the higher (a cell of molecules), and `possible-on`, the lower as condition (life on a world in
balance; a cell is not made of a planet): Hartmann's Überformung and Überbauung — and a third, weight, which is not a step
but a rule that holds for everything standing on the frame (`foundation_rules`). Balance is a condition on an edge, never
a being (`conditions`), and it is dynamic balance, the mean (اعتدال), not equilibrium, which is a world at rest and dead.
Life also needs a soul, which is given along the life chain (`via`), not carried as a nature. λόγος is a step but not a
level of bodies: a person's body stays an organism (Heidegger: the human is not an animal with reason added on top), and
the gate's own rule agrees — at a level above `organism` a person could not be part of a population or the biosphere.
The sayable stands on λόγος: λεκτόν and λόγος are one verb, λέγω.

ONE PATH, ONE STATEMENT (2026-10-10). The operator, of the ladder drawn: "their position is logical but they have
unnecessary siblings". A celestial body stood on rock and on material, though rock is made of material; a galaxy on its
planetary systems, their bodies and material; an organism on its organ systems, tissues and cells; an atom on its nucleus
and on the particles the nucleus is made of; an installation on its devices and on the material their components are made
of. Each second stand said again what the first already carries up, since what a being is made of brings its categories
with it (Überformung), and drawn, every step fanned out into lines that mean nothing more. They are gone, and every level
still stands on exactly the steps it stood on before; the law check refuses a stand another of the row's stands already
gives (`made-of` through `made-of` alone, `possible-on` through either way, its condition on the path). What a step is
made of directly — a microbe of its one cell, an atom of its electrons — is a fact about a being, written of it, not a
second foundation of the step. An ecosystem keeps both of its stands, its community and the matter it lives on: no path
through the living reaches material.

A ROCK IS A MATERIAL; EACH STEP ITS OWN ORGANIZATION (2026-10-10). The operator: "what is the difference between a rock
and a celestial body?", then "are not the molecular bonds bounding with gravitation and also the celestial bodies? isn't
the idea same there?", and "recheck all the nodes for the same pattern and remove all the unnecessary". Every force of a
lower step still acts in a higher one, so a step is not told by which forces are present. It is told by what new
organization appears there, which the step below cannot have even in number: that is `made-of`, the lower recurring in
the higher with something added. Molecules in number have a phase, a hardness and a temperature no molecule has; a
material in number organized by its own gravitation is round and layered, and up and down begin. A rock adds nothing at
either: its bonds and its bulk are a material's, and its weight is the foundation every body has, pressed on it by its
world. So the step `rock` is gone, and a celestial body is made of material. Three more steps were the step below
again, larger: an organ system is organs serving one capacity, as an organ is tissues serving one; a biosphere is every
ecosystem of a world, an ecosystem at a world's extent; an installation is devices and structure assembled to work as
one, as a device is components assembled. On the said line, a corpus was discourses gathered into one order, as a
discourse is statements gathered into one. Each is gone, and its examples are the step below's (an animal's blood is an
organ of it, a building a device, a law a discourse, and the biosphere the ecosystem of a whole world). Every step left adds its own: confinement (hadron), the nuclear
bond (nucleus), shells and chemistry (atom), shape (molecule), the ensemble (material); a body's own gravitation, orbits
about the largest, and stars in number with no ruler (celestial body, planetary system, galaxy); life, one kind working
as one, a capacity, one being, a lineage, many kinds, the living with its matter (cell to ecosystem); a made part, work
as one (component, device); a name, truth, one whole (name, statement, discourse).

THE FIELD BENEATH THE DOT, AND MATERIAL AS THE ENSEMBLE (2026-10-10). The operator: "first find the place for fields in
it, then conceptually analyze nucleus hadron and siblings", and then "yes build the fields and material". What fills the
frame first is a field: a value at every point of space∞time — the Standard Model's quark, lepton, light, gluon, W and Z
and Higgs fields — present where no particle is (the vacuum is every field at its least). A particle is one quantum of a
field, so the dot stands on the field, made of it, and stays the dot: indivisible as a quantum is. Gravitation is no such
field: it is the frame's own geometry, as weight's foundation and the gravitational kinds already say. Up the bound
chain, each force binds twice, once itself and once by what it leaves between neutral wholes: the strong force makes the
hadron (confinement; most of a proton's mass is its binding's energy) and, left between colour-neutral hadrons, the
nucleus (isotopes, binding, decay); the electromagnetic force makes the atom (shells) and, left between neutral atoms,
the molecule (shape, chemical identity). The weak force binds nothing: it is the nucleus's decay. Gravitation cannot be
cancelled, mass being never negative, so it alone keeps building — bigger and smaller. Material was the step above the
molecule, but matter in bulk is any bound step in number: a star's plasma of nuclei and electrons, a metal's or a salt's
atoms, a neutron star's nucleons, water's molecules. So material is made of the elementary particle `while: ensemble`,
beside the chain and not atop it; a cell is made of molecules and of material, a chemistry and a temperature, which
neither path gives the other; and an ecosystem no longer needs its own stand on material, which its community's cells
now give (one path, one statement). A temperature and a concentration are held by a material and what is made of it: a
star, a gas, a metal have one, a single molecule none.

SPACE∞TIME IS A FIELD, THE ONE THAT IS THE FRAME; THE OTHERS ARE TWO STEPS (2026-10-10). The operator: "gather concepts
of all known fields and analyze their position on the ladder and check if the time space itself is a field or not, do it
philosophically and re arrange the ladder". A field is a value at every point of a frame. The question of the frame is
old: Aristotle's place is a boundary and his world has no void; the Stoics' pneuma runs through every body and holds it
by its tension; Descartes makes extension matter, a plenum; Newton makes space and time a container, and calls a pull
across the empty "so great an absurdity" (to Bentley, 1693); Leibniz makes space the order of what coexists and time
the order of what succeeds. Faraday's lines of force (1846) and Maxwell's field carrying energy (1865) made the field a
thing; Einstein's general relativity (1915) made the frame's geometry itself a field, the gravitational one, and found
that its points have no identity apart from the fields (the hole argument): "space-time does not claim existence on its
own, but only as a structural quality of the field" (1952). It bends, and it waves (heard in 2015). So space∞time is a
field. But it is the one field that is the frame, which no other is: every other field takes its where and when — its
light cone, its order — from it; it couples to every energy alike, having no charge of its own (weight, the
foundation); it can be neither absent (flat is one of its values) nor screened; and its energy cannot be located, for
there is no saying where the energy of where is. It stays the frame of bodies, holding no being, and its row says what
it is. The fields in it are of two organizations, each adding what the one below cannot have. The force fields — the
electromagnetic, the weak, the strong, and the Higgs, whose value everywhere gives mass — bind or give mass, and fill
room without excluding: their quanta, bosons, share a state without number, so light crosses light and a field can be
smooth and classical. The matter fields — six quarks', six leptons' — take room and exclude: no two of their quanta
share one state (Pauli), which is why matter stands apart, is solid and keeps its size (Dyson and Lenard, 1967); their
charges are their couplings to the force fields and their mass the Higgs's, so they rest on those, as those do not on
them. A particle is a quantum of either, so the dot is made of both. Mass and charge stand on the force fields, which
give the one and are coupled to by the other. Fields not yet known take these places when they are: an inflaton or an
axion is a force field's kind, a dark matter that takes room a matter field's, a dark energy that is the vacuum's a
quantity of the frame, and a graviton, if the frame is quantized, the frame's own quantum. What else is called a field
is no step: a temperature, pressure or velocity field, a phonon or a magnetisation, is a quantity of a material varying
with place; an embryo's morphogenetic field is its tissues' signalling; a field of vision is an organism's; Trier's
semantic field and Bourdieu's field are orders of sayables and of persons, reason's; an algebraic field is a structure,
said.

THE POSITIONS BY THEIR LINES (core 4.0). The fifteen steps of gravitation, the living, the made and the said are
organisation's, each keeping its stands but the cell's on a world in balance, which moves to `living`: life is the step
of bios, possible on a celestial body while balance, and a cell stands possible-on living, so tissue, organ and organism
reach it through made-of — a living organisation is possible only where life is. `organic` stands on living: what the
living make or leave without being alive themselves — a nest, a comb, honey, wood, a shell, remains — comes through the
living as life does (the operator: "Nature and organic has privilege"), and is never folded into the made, which comes
through hands at reason. `sensitive` is the rung above life — to perceive, desire and move — and reason stands on it
while proportion: the powers nest, as "the sensory power the self-nutritive" (Aristotle, De Anima II.3), and the
nutritive power is life itself, bios, and no rung. A collection stands on its members by a third way, `member-of` (BFO's
member parts, Bunge's aggregate, the member-collection relation integrative levels keep apart from composition): a
population on its organisms, a community on its populations, and an ecosystem stays made of its community and of the
matter it lives on. A component is one body — made of material, holding no made part — and a device bodies joined, made
parts assembled to work as one; a device may be part of a device while it is mounted, the lens of a camera, the bearing
of a pulley; and a feature — a groove, a thread, a keyway — is no position, a part of a body that cannot be taken from it
(ISO 15926-2's feature, DOLCE's).

## core/law/core.yaml: lines

(std-vocab 32: `lines`)

The ladder's strands (32.0): the frame, matter, gravitation, the living, λόγος, the made. A line says what the gift needs
of its giver (`given_by`) where the ladder decides it: a living being comes through the living, a made one through hands.

THE FRAME AND FOUR LINES (core 4.0; the ladder's design, ratified by the operator on 2026-10-25, every need as
recommended). The operator: "instead of dividing under material and over celestial, we need to apply categorization by
frame(time space) line (organization degree of complexity) , line( rationality rungs), line (bios),line(matter)". Read
so, his own definitions are already coordinates — "person should be rational living organism, human body is organism and
a router is a host which is not organic": rung reason, bios living, organisation organism; organisation device, and no
bios. So the lines are facets, not branches of one tree: a being holds at most one position on each, its kind naming
them, as ISO 15926-2's arrangement classes are one of each partition and any combination across partitions, and DOLCE
keeps an amount of matter apart from the object it constitutes and agency apart from the body. The frame — space-time
for bodies, the taxis for sayables — is the ground of every line, which every position reaches through its stands, and
never a rung: where, when and how large are the frame's, quantities at its positions, and no line orders beings by them
(a galaxy is larger than a cell, not more complex: Jolley's dimensional fallacy, Feibleman's astronomical branch).
Matter keeps its eight steps; organisation takes the steps of gravitation, the living, the made and the said, its degree
of complexity the made-of order itself, partial as ratified on 2026-10-10, each nature's in its own frame; bios holds
life and what life makes or leaves, given along the chain the crown holds; the rung holds a body's powers, which take no
room, as the line of reason held no being before. A kind's positions hold for its beings' whole life (DOLCE's rigid
categories, ISO 15926-2's whole-life individual): what changes within a life — it dies, it is taken apart, a lens is
mounted — is a statement with its window.

## core/law/core.yaml: conditions

(std-vocab 32: `conditions`)

What a step stands on WHILE it holds (32.0): balance (اعتدال) for life, the proportion of a living organisation for
reason. Named in a registry so an edge's condition is a row and never prose.

## core/law/core.yaml: foundations

(std-vocab 32: `foundation_rules`)

What holds for everything standing on a step (32.0; Hartmann's law of recurrence, and his law of strength: a higher
step cannot break a lower one's rule — a person still falls). Weight, from space∞time: general relativity says gravity
is the geometry of spacetime and every body falls alike, so weight holds for every body without exception and a sayable
being has none of its own. A sayable being may still state the weight of the bodies it stands for (`of_bodies`): a
product's weight is each unit's.

## core/law/core.yaml: complements

(std-vocab 32: `complements`)

THE FRAME: PLACE AND TIME, EACH ONLY WITH THE OTHER (31.0). The operator: "universe by our current understanding, is
divised on place system working with help of time system, both necessary, no sibling priviledge the condition of their
being is the presence of each other, interdependent, tied". The law had said it in one place (`timing.where`: "a moment
is in time and in place together, and civil time is read from a place") and held it nowhere. Now `place` and `time` name
each other, the dimensions mark length and time as the two faces of one frame, space∞time — "the same thing looked
through from different perspective with the necessity of the pair" (32.0) — (mass, information, money and temperature are measures
held at its positions), and every system of either dimension states how its positions find their other half: stated in
the entry, the bearer's, or carried by the system itself (an epoch count on one body's time scale, deep time fixed by a
point in a rock). The chain ends at the garden's own `zone` (GARDEN.md), which the manifest requires, so every
position's other half resolves and the check can be strict without asking a garden for a place on every date. ISO
19111:2019 composes a spatial and a temporal system into one compound system (read at OGC 18-005), so `compound` says so.

## core/law/places.yaml: bodies

(std-vocab 32: `bodies`)

== WHERE, BY COORDINATES: bodies and coordinate reference systems ==
ISO 19111 and ISO 19112 divide spatial referencing in two, and this law follows them. BY COORDINATES: numbers in a
COORDINATE REFERENCE SYSTEM — a datum fixed to a BODY, axes, units. BY IDENTIFIER: a name somebody maintains — a
street address, a postal code, an administrative code, a map database's element id, a grid cell's code. The first is
THE ROOT: every identifier RESOLVES THROUGH a coordinate position and none of them IS one. A map database is
somebody else's truth (ground rule 3) — useful, re-drawn without notice, and never what a place is anchored to.
"THE THIRD FLOOR" is neither: it is a position in a frame that TRAVELS WITH ITS BUILDING (an engineering frame), and
confusing it with a fixed coordinate is how a room acquires a latitude.

A BODY IS PART OF THE POSITION. A latitude is a latitude ON something. `bodies` is open: the Moon and Mars are here
because reference systems for them are published (the IAU's), and the machinery is the same on any of them.

## core/law/places.yaml: reference_system_kinds

(std-vocab 32: `reference_system_kinds`)

THE REGISTRY IS A SAMPLE, NOT THE LIST. There are several thousand published reference systems, and ANY
`<authority>:<code>` is a legal position: the authorities' own registries (EPSG for the Earth, IAU_2015 for other
bodies) are the owners of that enum, and copying them here would be a stale second copy within the year. The rows
below are the ones whose SHAPE this law states, so a tool can read them, and one of each `kind` ISO 19111 names.
`frame` is the distinction that matters most and is met least: a STATIC frame is fixed to a tectonic plate, so a
point on the ground keeps its coordinates; a DYNAMIC frame is fixed to the whole Earth, so the ground DRIFTS in it
by centimetres a year, and a coordinate is complete only with the EPOCH it was measured at (`@2026.72`).

## core/law/systems.yaml: systems

(std-vocab 32: `anchor_systems`)

== ANCHOR SYSTEMS: the systems a POSITION may be stated in (added 5.1, human-ratified rule-change) ==
A POSITION IS NEVER BARE. `iso_date` hardcodes ONE anchor system — the Gregorian calendar — as though it
were time itself; an absolute path hardcodes ONE — a particular host's filesystem — as though it were
place. It is the same defect twice, and it cost this estate a session each time: a commit declared to
exist on NO branch and NOT on disk (true of the machine searched, false of the estate), and one analysis
reported FRESH on one host and STALE on another the same minute.
DIMENSION-SPANNING ON PURPOSE. Time and place are the same structure with different direction lines, so
they share ONE registry rather than each minting its own. A system declares the dimension it positions
in, and whether a position there ESTABLISHES the location or merely CORROBORATES it — the same split
identity anchors already use, for the same reason: a value that migrates cannot fix what you are at.
EACH SYSTEM OWNS ITS ONE FORM, so no bean, tool or session invents a second spelling. That is not
tidiness: `staleness_key` alone already carries four unowned spellings (`git-head:`, `git-commit:`,
`digest:`, `manual:`), which is how one analysis acquired two verdicts. A system whose addresses have NO
canonical form says so with `pattern: none` and a reason — the same explicit-absence rule `enforced_by`
already applies to terms, because an unstated pattern and a deliberately absent one must not look alike.
THE REGISTRY IS OPEN. A new system is a VOCABULARY edit and never a code edit: the gate reads `pattern`
generically through `entry_pattern_from_registry` and names no system, exactly as it names no term.

## core/law/systems.yaml: system_shape

(std-vocab 32: `system_shape`)

THE WORDS A SYSTEM'S SHAPE MAY USE, declared so the gate carries no copy of them.

== A SYSTEM KNOWS ITS OWN SHAPE ==
The `place` aspect has always confessed that it cannot describe its systems: "lines: open … metered: none — the
aspect claims no measure it cannot give every system". The operator said where the answer lives on 2026-08-05:
a position is "a position in a SUBASPECT which here is not always linear". A system row may therefore state —
levels            the resolutions a position may be HELD to, coarse -> fine: a named list, or a counted range
`{ by, from, to }`. A level is METRIC when it names a `units` row: a day is, A MONTH IS NOT,
which is why `units` never held month — it was always a level and never a measure. Levels are
what the imported trees of knowledge arrived with (broad / narrow / detailed), what a calendar
is (year … millisecond), what a network design is (core / distribution / access; an OSPF area),
and what a map is (country … neighbourhood). Holding a position at a COARSER level is always
honest; a finer one is never inferred.
within            a position here is only meaningful INSIDE a position of one of those systems (a port within an
address; a postal code within a country).
resolves_through  reading a position here needs one there (civil time through geography).
neighbours        `counted` | `metered` | `none`: whether positions have a neighbour relation at all. It is what
a routing protocol computes over, and what makes "every 10th release" sayable with no meter.
restrictions      its own `lines`, `metered`, `order`, `ends` — NARROWING its aspect's, never widening them.
same_ground_as    this system PARTITIONS THE SAME GROUND as those: two calendars over one line of days, a
postal layer and an administrative tree over one territory, two classifications of one world of
work. `crosswalk` says how a position in one is found in another: `computed` (by rule),
`table` (somebody publishes the correspondence), `observed` (it is looked up in what was seen),
`none`. Neither system is the other's parent; that is what distinguishes this from `within`.
datum             (24.0) what a position here is an offset FROM: `being`, the being the position names, or
{system, at, direction: before | after}, a position of another system; (28.0) `line`, the first position of
whatever line the position is read on — a series' or a repetition's `from` — so a position standing alone has none;
and `named`, the position a position names itself (`after:<it>`), whose offset from it is known only in direction. Two systems over one ground whose
datums are in one system are crosswalked by computing.
cells_in          (24.0) the table whose rows are its cells, `{registry, take}`; `overlay` a table whose rows win
over them, each with its `source`; `boundaries_in` what fixes each cell's base (`fixing`).
unit_symbols      (24.0) the symbols its positions are written in, each naming a unit of its dimension.
example           one position in the system's form. The gate holds it to the system's own pattern, so the form
a reader is shown is one the gate accepts.
THE GATE CHECKS THE SHAPE, not its use: that what a row names exists, that `within` and `resolves_through` never
loop, that a metric level names a real unit, that a restriction is one the figure offers and does not widen the
aspect's. The consumers are extents and recurrences, which ask the SYSTEM what it permits as they ask the aspect
today. `system_registries` names the registries whose rows are systems, so the gate names none.

(std-vocab 32: `system_shape.sources`)

WHERE A SYSTEM'S MACHINERY COMES FROM, in the one pair every position uses (sources-by-nature). A reckoning by
arithmetic is derived; one by the sky or by sight is read off a body; a table is said, by a document. A crosswalk
is derived, tabled or observed in the same way. A datum read at a being is a reading of a body; one read at a host is
mixed — a body, and the name it is kept under — so its nature is both; a datum written as a position is said. Kept
beside the words they source, not on them, because a system row states the word and the law states once what it means.

(std-vocab 32: `system_shape.checked_by`)

A form that a well-used tool already checks completely is checked by that tool. The `ipv4` row carried a pattern that
admitted `256.1.1.1`; tightened by hand, it was still a copy — of a validator the standard library has shipped for
years, which the `ip` anchor beside it had always used, and which the software this language describes uses too. A
hand-written copy of a validator is wrong in ways nobody has found yet. So a row names the check or states a pattern,
never both, and the names are a closed list the tools must actually carry. The library's OWN spelling is the one form:
that is what makes two gardens' addresses comparable as text, which is how a ledger compares them.

## core/law/systems.yaml: system_shape.covers

WHAT A POSITION NAMES: A POINT, OR AN AREA (2026-10-12). Two bodies are not in one room at once
(`core/law/core.yaml: rules[room]`) is true of a point and false of an area: two persons are at one coordinate only if
one has taken the other's place, and any number live in one country. Which a position names is its system's to say, as
its `neighbours` and its `levels` are, so the gate keeps no list of its own:
point             one spot, one item, one resource: a coordinate (`geographic`), a slot in a frame (`local-frame`), a
distance along a being (`along`), a bearing and a distance from a point (`relative`), a path in a
filesystem, an object in a repository or a store, one position on a line (`ordinal-number`), a port, a
URI.
area              a region, which holds many: a country or a subdivision (`iso-3166`), a postal code ("one code covers
many places"), a street address (a household is many persons, and "one building has many"
addresses), a network segment, a geohash's or a plus code's cell, a shelf, a drawer or a room
(`physical`), and a stretch fixed by events (`event-anchored`: "an interval, never a point").
{ point, area }   where one system names both, a pattern of each, read of the position without its system's tag: in
`ipv4` and `ipv6` an address, or a prefix of all its bits, is a point and a shorter prefix a network;
in `osm` a node is a point, and a way or a relation — a street, a city's boundary — an area. A
position neither pattern reads is a point: the rule judges what it cannot read, as it did.
WHERE A SYSTEM NAMES BOTH AND NO PATTERN TELLS THEM APART, it is an area: a `geonames` feature is a town, a province or a
peak by its class, which its id does not carry, and a garden that means one spot writes the coordinate beside it, which
the rule judges as a point.
Every system of the standard a being is placed at (its dimension `place` or `any`) says it, and the law's own proof
holds each to this shape; a system of time is never where a being is placed, so it says nothing. A garden's own system
may say nothing and is read as a point, as every position was before a system could say: nothing that passed is
refused. Kept as a word of the system's shape, not a new dimension or a level: whether a position holds many is not
how fine it is — a geohash cell of twelve characters is a few centimetres wide and still a cell.

## core/law/systems.yaml: systems[unix-filesystem]

(std-vocab 32: `anchor_systems[unix-filesystem].levels`)

a tree of any depth; a position is held to whatever depth it is written at

(std-vocab 32: `anchor_systems[unix-filesystem].datum`)

A PATH IS AN OFFSET FROM A DATUM A HOST DEFINES (24.0, Body 2 of the Leviathan; carried from PLACE). `root:<name>/<rel>`
is `<rel>` from the root `<name>`, which each host states for itself in its `roots`; `<host>:<path>` is an offset from
the host named in the position; `<root>@<object>` is an object reachable from a root. Where and when were already one
mechanism, an offset from a being or from another system's position; a path is the third datum, and one resolver
(`dmwhere.on_host`) reads it for every tool that asks where a tree is. The systems a host anchors were a list of three
names in that tool, and a garden's own filesystem system would have been read as a coordinate; `datum: host` puts the
fact in the row, where the gate holds it to a place.

(std-vocab 32: `anchor_systems[unix-filesystem]`)

**Its scope.** UNIX-SHAPED ON PURPOSE, and named so rather than called `host-filesystem`. C:\Users\user\source\repos\tree cannot satisfy this pattern, and bending it in would give one system two formats — the exact reinvention the pattern rule exists to stop. `windows-filesystem` is declared beside it as a SEPARATE system for exactly that reason.

**Never `//` after the host.** A position is read by the one system whose form it is in. With `uri` beside it,
`<host>:<absolute path>` would also read `https://example.org/map/` — the host `https`, the path `//example.org/map/`.
A path directly after a host never needs to open with two slashes, and a URI's authority always does, so the form
refuses them and the two spellings part.

## core/law/systems.yaml: systems[unix-epoch]

(std-vocab 32: `anchor_systems[unix-epoch].datum`)

ITS ORIGIN IS A MOMENT OF A PLACE (27.0): a count of milliseconds from the start of 1970-01-01 on the prime meridian. The
one system here that writes no offset was still read from a place; stating its datum says from which.

(std-vocab 32: `anchor_systems[unix-epoch]`)

Declared at 7.0 for `beanger` records. The misreading its `why` names happened: a UTC reading labelled +03 was misread
in the journal of the estate the law was first written in.

## core/law/systems.yaml: systems[network-segment]

(std-vocab 32: `anchor_systems[network-segment]`)

Declared at 11.0, when the operator ratified that a segment is a place and not an address.

NO NETWORK NAMED NODE, WAY OR RELATION (3.2). `osm` writes an element `relation/1234567`, which is also
`<network>/<segment>`. A network is never named by an OpenStreetMap element's type: the smallest change, and no garden
names one so. One spelling is read by one system, and the law's own check now finds a second.

## core/law/systems.yaml: systems[git-object-graph]

(std-vocab 32: `anchor_systems[git-object-graph].neighbours`)

parent and child commits: a history is walked, never measured

## core/law/systems.yaml: systems[gregorian-civil]

(std-vocab 32: `anchor_systems[gregorian-civil]`)

== A CALENDAR IS NOT TIME ==
It is ONE PARTITION of the line of days into named cells — years, months — and there are many. "The 15th of every month" has no
meaning until it says WHOSE month: the 15th of a Solar Hijri month and of a Gregorian month are different
repetitions over the same line, and a lunar Hijri month drifts against both by eleven days a year. So a LEVEL
BELONGS TO ITS SYSTEM, and whatever says "each month" names the calendar.

EVERY CALENDAR HERE PARTITIONS THE SAME LINE (`same_ground_as`), and they all meet at one level, THE DAY.
Conversion is therefore calendar -> day -> calendar, and `bin/dmcal.py` does it for every calendar that reckons
BY RULE. Not all do, and `reckoning` says which: `arithmetic` (a rule gives every date), `astronomical` (computed
from the sky for a meridian), `observational` (a month begins when the moon is SEEN), `tabulated` (an authority
publishes it). For the last three a position is converted by looking it up, never by arithmetic, and the tool
REFUSES rather than approximates — a date silently wrong by a day is worse than no date.

`day_begins` is `midnight` or `sunset`: the Hebrew and the Hijri day begins at sunset, so an EVENING position in
one of them falls on the previous civil day. `calendar` is the identifier Unicode CLDR publishes (BCP 47 `ca`),
which is where this list comes from — all eighteen of CLDR's, and the Julian calendar, which CLDR leaves out and
which the Coptic, Ethiopic and Hijri epochs are all stated in.

NO CALENDAR IS PRIVILEGED. A garden states a moment in the calendar it was KNOWN in — a document dated ۲۲ شهریور
۱۴۰۵ is recorded `persian:1405-06-22`, not silently turned into somebody else's date — and what makes two positions
in two calendars comparable is the DAY they both fall on, reached by rule where the calendar has one.
`bin/dmcal.py` is dependency-free on purpose: a conversion that needs a package fetched over a network is a build
that fails at the worst possible moment.
ONE FORM MEANS ONE SET OF DIGITS. A pattern's `\d` matches every script's digits, so the law's patterns are matched
ASCII-ONLY: a position is WRITTEN in ASCII digits whatever calendar it is in, and the digits a reader sees are a
matter for whatever shows it to them.
EVERY DATED ATTRIBUTE OF THE STANDARD IS TYPED `position`: a day, or a moment, in ANY calendar, held to that calendar's own form.
WHAT 16.0 LEFT READING ONLY THE GREGORIAN CALENDAR — `leaf_orders.instant` (the merge absorbs a coarser reading into a
finer one only within it) and the journal's heading form — 18.0 took into every calendar: the `instant` order holds
between readings in any declared calendar, asked at the day, and a heading is a position in any declared calendar's own
form. Each had been a Gregorian-only READER, never a rule that time is Gregorian.
THE FORM IS TAGGED — `persian:1405-06-29` — because `1405-06-29` is ALSO a Gregorian date, in the year 1405.
One form per system; and between calendars, forms that cannot be mistaken for each other.

NO TIME IS ABSOLUTE (27.0). A calendar's day begins at a moment of some place — midnight, sunset, noon at a meridian —
and an offset is minutes east of the prime meridian, whose own time `Z` is. Only this row said it resolves through
geography; every calendar whose day begins somewhere now says so, and the gate asks it of any that states `day_begins`.

## core/law/systems.yaml: systems[geographic]

(std-vocab 32: `anchor_systems[geographic].restrictions`)

the one place system with a measure: what "every 5 metres" needs

## core/law/systems.yaml: systems[ordinal-number]

(std-vocab 32: `anchor_systems[ordinal-number].datum`)

A COUNT NEEDS A FIRST TO COUNT FROM (28.0). `event-anchored` carries its reference in the position itself —
`after:dinner-at-sams` — and so it can stand alone. An ordinal number does not: "2" is the second of something, and
the something is the line it is read on, whose first a series' or a repetition's `from` gives. `datum: line` says so,
and the gate refuses an ordinal number where a position stands alone: a day, a moment of `timing`, a place, an
endpoint. Measured before it was written: with the ordinal number of dimension `any` and no such datum, a day written
`{ system: ordinal, at: "2", unit: day }` passed the gate.

## core/law/systems.yaml: systems[event-anchored]

(std-vocab 32: `anchor_systems[event-anchored].datum`)

A POSITION IS AN OFFSET FROM A DATUM, AND THE DATUM SAYS WHICH KIND (28.0; the operator: "isn't event-anchored going to
be a new use of the latest machinery with new law?"). Three kinds meet here. A fixed datum, with an offset measured from
it: `bp-1950`, years before 1950. The first of a line, with an offset counted from it: `ordinal-number`. And the
position a position names itself, with an offset known only in direction: `after:dinner-at-sams`. `event-anchored` was
the third all along; stating it lets the gate read whether a position can stand alone from its datum — one that names
its own stands alone, one that counts from a line's first cannot — where it had read it from `dimension: any`, which
the ordinal number now shares.

(std-vocab 32: `anchor_systems[event-anchored].pattern`)

A NEIGHBOUR IS WRITTEN AS ITSELF (27.0). The forms show a day nobody said as `after:<what it followed>`, because a
shape is what a writer copies. Copied as it stands, it would pass a pattern that took anything after the colon, and
record a position placed after a placeholder. Angle brackets name no neighbour anyone writes, so the pattern refuses
them, and the form a writer copies cannot be kept unfilled.

(std-vocab 32: `anchor_systems[event-anchored].neighbours`)

positioned ONLY by neighbours — and so countable: "every 10th release"

## core/law/systems.yaml: systems[ipv4]

(std-vocab 32: `anchor_systems[ipv4]`)

== ADDRESSES AND PORTS ARE PLACES — what 6.0 made a separate registry, and why it came home ==
6.0 gave ipv4 and ipv6 their own registry, `address_systems`, with `dimension: address`, because "where a being
IS" and "where it ANSWERS" are two questions: a mail server can be bare metal in a room and answer at
203.0.113.10, an address it does not even hold locally. The questions ARE two. But that is a difference in the
RELATION between a being and a position, and this law carries relations as TERMS — `located_at` (is found at)
and `endpoints` (answers at) — exactly as `observed`, `as_of`, `expires` and `created` are four relations to ONE
dimension of time. Nobody minted a dimension "expiry-time".

And `address` was a dimension NO ASPECT HELD. Every sequence aspect names the dimension whose systems it holds
(`time`, `place`); none named `address`, so these two systems belonged to no figure — nothing said how they are
ordered or whether a region of one is possible. Meanwhile the law had already described them as a place:
`leaf_orders.cidr` is a CONTAINMENT order ("absorbed by a network that contains it"), partial, acyclic, bounded
by /0 and /32 — `place`'s restrictions one for one — and the ipv4 row says of a prefix that it "narrows a
position". A path and a git object id are both `place` and are independent of each other in just the way an
address and a network segment are. Two independent systems in one dimension is the ordinary case.

A PORT IS A POSITION NESTED IN AN ADDRESS, the way a path is nested in a host. Every place system here is a
scoped compound — `<host>:<path>`, `<repo>@<sha>`, `<network>/<segment>` — and an endpoint's merge identity,
`protocol+system+at+port?`, already treated the port as part of WHICH position this is. It had no system
because the TRANSPORT LAYER HAD NO ROW: `tcp` and `udp` existed only as the value of a field. Each layer of a
stack owns a position system — the link layer MAC space, the network layer address space, the transport layer
port space — and an endpoint is a stack of positions, one per layer.

WHAT IT BUYS, measured in the garden this grew in: `port: "110/143/993/995"` — the defect `endpoints` was
written to end — is refused at last; and seven listening surfaces that are unix socket PATHS can be endpoints,
because `endpoints.system` is now any place system and `unix-filesystem` has always been one.

(std-vocab 32: `anchor_systems[ipv4].levels`)

a prefix IS the level a position is held to: /24 is coarser than /32

## core/law/systems.yaml: systems[iso-3166]

(std-vocab 32: `anchor_systems[iso-3166]`)

== THREE CANONICAL SYSTEMS FOR A GARDEN THAT KEEPS A MAP. Off the shelf, none invented. They exist so that
a many-layered place model — an administrative tree, a postal layer over the same ground, a drawn map — is held in
systems every garden shares, and two gardens that never met agree which place they mean.

## core/law/systems.yaml: systems[street-address]

(std-vocab 32: `anchor_systems[street-address]`)

== MORE WAYS OF SAYING WHERE BY IDENTIFIER — each resolves through a coordinate, none is one ==

**Why it has no pattern.** no two countries write an address the same way, and inventing a canonical form would reject valid addresses to look thorough. The address is prose; the country it is within is not.

## core/law/systems.yaml: operating_systems

(std-vocab 32: `operating_systems`)

== OPERATING SYSTEMS: what a machine runs, and what that IMPLIES about its positions (added 7.0) ==
It is a REGISTRY and not prose because it CONSTRAINS. `owns.os` was free text — a distribution name with its
point release — and a router, the one machine whose OS is genuinely distinctive, could not state it at all:
its OS lived only inside a summary sentence and an `owns.model` string.

`path_grammar` IS THE JOIN, and it is the answer to "where do ntfs and ext4 go". They do not go here.
`unix-filesystem` and `windows-filesystem` in `anchor_systems` are PATH GRAMMARS — properties of an
OS's API — and NOT filesystems. The two axes are independent: NTFS mounted on Linux through ntfs-3g
has unix paths, and one SMB share is `/mnt/share0` on the server and `\\server\share0` from a workstation. So an
OS declares which grammar its filesystem positions take, and `roots` is held to it by
`entry_must_match`. Storage FORMAT is a different registry entirely — see `storage_formats`.

## core/law/systems.yaml: operating_systems[linux]

(std-vocab 32: `operating_systems[linux]`)

COMMON SYSTEMS (9.0). Until 9.0 this registry held exactly the four systems of the garden it grew in, so almost
every newcomer's first machine needed a local addition. `linux` is the honest row for a distribution not listed.

## core/law/systems.yaml: storage_formats

(std-vocab 32: `storage_formats`)

== STORAGE FORMATS: the OTHER filesystem axis, the one ntfs and ext4 actually belong to (added 7.0) ==
`layer` mirrors `net_protocols.layer` and for the same reason: storage is a STACK and the stack is what
`carried_by` records. MEASURED on real machines rather than imagined — the chain
`partition -> crypto_LUKS -> LVM2_member -> ext4` is literally what `lsblk` prints on an encrypted laptop, and a
RAID server adds `linux_raid_member -> md` beneath it. `luks_root: true`, a bare boolean in an `attributes` block,
is that whole chain flattened to one bit.

## core/law/profiles.yaml: planes

(std-vocab 32: `planes`)

== PLANES: what a surface, a link or a treatment is FOR ==
Off the shelf: the three planes every network design is sorted by. DATA is the traffic a device exists to carry;
CONTROL is how it decides where traffic goes (a routing adjacency, a spanning tree); MANAGEMENT is how an operator
reaches it (ssh, a vendor console, SNMP). The split matters because the three deserve different exposure: a data
surface is often public by design, and A MANAGEMENT SURFACE ANSWERING ON THE INTERNET is the oldest finding in any
audit. With a plane stated, that is a CELL a term can declare rather than a line in somebody's report.

## core/law/systems.yaml: forms

(std-vocab 32: `registry_forms`)

EVERY REGISTRY DECLARES ITS COLUMNS (26.0). The catalogue found forty-six siblings shaped unlike their group, and most
were a row carrying a note its siblings lacked, or a column only one row needed. A registry's form says which columns a
row holds and which it may, so a note cannot ride on a row, a fact of a new kind is a column the form is given first,
and a garden's rows are held to the same form as the law's. It took in what `registry_links` said, because a link is
one thing a column says: where its values come from. A form admits what a tool lets a garden write — a system's
`overlay`, a scheme's `labels` — even where no row of the law uses it yet, because a form is for every garden.

## core/law/protocols.yaml: protocols

(std-vocab 32: `net_protocols`)

== NET PROTOCOLS: the one owner of what a being may SPEAK (added 6.0) ==
A REGISTRY rather than an enum on a term, for the reason `anchor_systems` is one: adding a protocol
must never be a rule-change. A row carries what is true of the PROTOCOL — which layer it occupies,
what carries it, and whether it manufactures a link others ride — so that no bean re-states any of it.

WHAT IS DELIBERATELY NOT HERE — IMPLEMENTATIONS. Samba OFFERS smb; the MySQL server SPEAKS mysql;
Postfix speaks smtp. An implementation is a BEAN (genos instance/product) that carries `endpoints`, and
putting `samba` in this list beside `smb` would give one thing two names — the exact duplication
`values_from` exists to stop. This was the first correction the design took: two of the names it was
asked to model explicitly, `samba` and `mysql`, are implementations, and encoding them as protocols
would have built the ambiguity into the law.

NOR ARE TLS VARIANTS SEPARATE ROWS. `https` is `http` whose endpoint takes the `encrypted` position;
smtps and submission are `smtp` on other ports. A protocol that differs from another only by what
wraps it is not another protocol, and giving it a row would put the same fact in two places — once as
a name and once as an aspect position — which is how the two come to disagree.

`layer` is DESCRIPTIVE, like `dimension` on anchor_systems: the gate consumes `protocol` (as the enum)
and nothing else in the row. It is here because carriage is what makes this a stack and not a list.

## core/law/protocols.yaml: protocols[tcp]

(std-vocab 32: `net_protocols[tcp]`)

THE TRANSPORT LAYER. Until now `tcp` and `udp` were only the VALUE of the `transport:` field below, which
is why a port had no system to be a position in. A row here is what lets an endpoint NAME its transport when it
differs from its protocol's usual one — a DNS server answers on 53/udp AND 53/tcp, and the law could not say so.

## core/law/protocols.yaml: protocols[ipv4]

(std-vocab 32: `net_protocols[ipv4]`)

== THE STACK COMPLETED, AND THE CONTROL PLANE. `layer` runs link -> network -> transport -> application, and
each layer that ADDRESSES owns a positioning system (`positions:`). A ROUTING PROTOCOL is a control-plane row with
the two facts network design sorts them by: `family` — how it learns (link-state floods a map and each router
computes; distance-vector trusts its neighbours' sums; path-vector carries the whole path, so policy can refuse
one) — and `scope` — interior to one administration, or exterior, between them. What one computes over is what a
system row calls `neighbours`: an adjacency, a metric, AREAS AS LEVELS, and summarisation as containment.

## core/law/protocols.yaml: protocols[ethernet]

(std-vocab 32: `net_protocols[ethernet]`)

APPENDED AFTER THE APPLICATION ROWS RATHER THAN BESIDE `wireguard`, where they belong by layer.
dmsafe compares leaf paths BY INDEX, so inserting a row mid-list reads as deleting the fields of
every row after it — the rollback said so and was right about what it could see. Grouping by layer
is a legibility preference; a clean, honest diff is not.

## core/law/protocols.yaml: protocols[pppoe]

(std-vocab 32: `net_protocols[pppoe]`)

9.0 removed a `transport: tcp` and a port, 1723, that had been copied from pptp.

## core/law/units.yaml: units

(std-vocab 32: `units`)

== UNITS: the resolution a position is actually held to (added 5.1) ==
DECLARED, NEVER INFERRED FROM DIGITS. A journal can state most entries as `## 2026-08-04` and a few as
`## 2026-08-04 20:04 +0300`, and nothing records which of the first were measured to the day and which
were measured finer and rounded. Two positions whose resolutions OVERLAP ARE NOT ORDERED, and a model
that cannot say so invents an order instead — which is the failure this registry exists to make
expressible. Keyed by `dimension`, so a length or an angle joins without a rule-change.

## core/law/measures.yaml: lines[temperature]

(std-vocab 32: `aspects[temperature]`)

A TEMPERATURE IS WHERE SOMETHING IS ON A LINE, NOT HOW MUCH OF SOMETHING IT HAS. 36.4 °C is not 36.4 of anything: twice
it is not "twice as hot", and adding two readings means nothing. What is additive is a DIFFERENCE — a rise of 2.5
kelvin — exactly as a moment is a position on time and only a duration is a quantity. So the law says it the way it
already says time: an aspect of one metered line (`temperature`), scales that are position systems on it
(`kelvin-scale`, `celsius-scale`, `fahrenheit-scale`), and a quantity for the length of a region of it,
`temperature-difference`, whose unit is the kelvin. That keeps the rule that a unit's factor is a pair of whole numbers
with no offset (`## quantities`): the offset between Celsius and kelvin is the crossing between two SYSTEMS, computed
exactly (`crosswalk: computed`, as the calendars cross), and never a property of a unit.

The three scales are declared beside each other and none is the one a reading must be converted to: a thermometer that
reads Fahrenheit is recorded in Fahrenheit, as a date is recorded in the calendar it was written in (manifesto:
sibling).

## core/law/systems.yaml: systems[celsius-scale]

(std-vocab 32: `anchor_systems[celsius-scale]`)

`K = C + 273.15` and `F = C × 9/5 + 32` are definitions, so the crossing is exact arithmetic on decimals; nothing about
it is observed. `same_ground_as` says the three scales position the one line, which is what lets a reading in one be
compared with a reading in another at all.

## core/law/quantities.yaml: quantities[number]

(std-vocab 32: `quantities[number]`)

HOW MANY THINGS, COUNTED, IS NOT A SHARE. Two seats at a recital, forty stems in a crate, three units of stock: each is
dimensionless, and each would have fitted `ratio` by its dimensions alone. It is kept apart for the reason `level` is:
it composes differently. Counts add; a share of a whole does not add to another share of another whole. So `number`
is its own kind, and its one unit is `item`. Not `each`, which the law already uses for "the same place in each cell"
(`recurrence_form.each`) and for one occurrence for each member of a selection: a unit named `each` would be a second
sense of one name.

## core/law/quantities.yaml: quantities[pressure]

(std-vocab 32: `quantities[pressure]`)

A gauge pressure — how far above the air around it — and an absolute one are the same quantity measured from two
zeros. The zero is a property of what was measured (a tyre's gauge pressure, an atmosphere's absolute one), so it is
said in the property, and the unit stays one: `kilopascal` does not come in a gauge and an absolute kind. The
millimetre of mercury is the conventional one, a definition, so its factor is exact.

## core/law/units.yaml: units[31556925445.ms]

(std-vocab 32: `units[annus]`)

AN AGE BEFORE THE PRESENT IS COUNTED IN A YEAR OF FIXED LENGTH. A calendar year varies — 365 or 366 days, and further
back a different calendar altogether — so an age of 12 million years cannot be counted in calendar years without
choosing whose. The geological sciences fixed the annus (IUPAC-IUGS, 2011) at 31556925.445 seconds, and astronomy the
julian year at exactly 365.25 days; both are declared, each as what its science publishes in, and neither is a
calendar year. A plate's drift is written in millimetres per julian year because that is how its velocities are
published.

## core/law/places.yaml: reference_systems

(std-vocab 32: `reference_systems`)

A REALISATION IS NOT ITS ENSEMBLE. WGS 84 as a receiver reports it is an ensemble of several realisations, and EPSG
states it accurate to about 2 m: two positions in it that differ by less than that may be one place. So the row says
so (`ensemble_accuracy`), and a reader prints it beside a position, so that nobody reads a plateau's motion of
millimetres a year out of it. Motion that fine is published in a single realisation, ITRF2020 (`EPSG:9990`), whose
frame epoch is given in its row.

A position may also be VERTICAL — one height, on one axis — or COMPOUND, a horizontal system and a vertical one written
together (`EPSG:4326+5773`), as EPSG writes compound systems: a borehole's collar has a place and a height, and neither
system alone says both.

## core/law/measures.yaml: forms.placement.attrs.u

(std-vocab 32: `terms[located_at].schema.attrs.u`)

HOW WELL A POSITION IS KNOWN IS PART OF THE POSITION. A phone's fix and a surveyor's differ by three orders of
magnitude, and a position that does not say which cannot be compared with another honestly. Horizontal and vertical are
stated apart (`u`, `u_vertical`) because they are known apart: a satellite receiver is worst in height, which is also
where most local ground motion is. `accuracy` keeps what a receiver stated, with its kind, because the four meanings a
device's "accuracy" can have (a bound, one standard deviation, 95 in 100, or nothing said) turn into four different
standard uncertainties, and only a reader that knows which may turn it into one (`uncertainty_form`).

## core/law/measures.yaml: forms.placement.attrs.zone

(std-vocab 32: `terms[located_at].schema.attrs.zone`)

AN OFFSET IS READ FROM A ZONE, NEVER STORED. A civil clock's offset is the rule a government set for a zone, at a
moment, and governments change the rule: a stored offset is right until the day it silently is not. So a position says
which zone of the IANA database is in force there, and a reader asks the database for the offset at the moment it
needs (`dmcal.py --offset`). The zones are the database's canonical ones (`registry_files[time-zones]`), so a name is
checked against it and not guessed.

## core/law/registries.yaml: registry_files[time-zones]

(std-vocab 32: `registry_files[time-zones]`)

One row per zone whose clocks have agreed since 1970, as the IANA database's `zone1970.tab` lists them, and `Etc/UTC`
for a reading in UTC itself. The file holds names and places, never offsets: those are read from the platform's copy of
the same database at the moment asked, so the file never has to change when a government moves its clocks.

## core/law/vacancies.yaml: reasons

(std-vocab 32: `vacancy_reasons`)

The reasons a vacancy may give, declared rather than known by the gate. A reason is a CATEGORY OF
ABSENCE — why nothing occupies a position the law makes available — and that is a statement about the
world, which the vocabulary owns and the interpreter must not carry a copy of. Adding a reason is a
rule-change here, not an edit to bin/.
`universal`: the position is declared because the STRUCTURE is general, not because an occupant is
expected here. A figure with a side missing is a worse model than a figure with a side nobody stands on, and a
standard that waits for one garden's occupant before completing a mechanism ties every garden to the first
one's size. It is a reason and not a licence: the position must belong to a mechanism that IS occupied
somewhere on the same figure, and its `why` says which. A garden that stands on a `universal` position is not
warned: one garden's occupant withdraws nothing declared for every garden.

## core/law/core.yaml: cardinality

(std-vocab 32: `leaf_orders`)

No item of the core's law is this reason's own, nor its rows' below: the core keeps no leaf orders, and the merge
keeps a bean's statements as a set (MERGE.md). They stand here, beside how many fillers a role takes, where v1 part 13
placed them.

== LEAF SUBSUMPTION ORDERS (declared 2026-08-03, Phase 6) ==
`merge_field` absorbs a general value into a more precise one where the two are ORDERED: 2001:db8:1::/48
into 2001:db8::/32, "AlmaLinux 9" into "AlmaLinux 9.8". WHICH keys are ordered that way was decided in
code by two hardcoded checks on the key's NAME, whose own comment called them "the last hardcoded merge
knowledge here, and they belong in the vocabulary". They are here now.

This is the fallback for the facts INSIDE `owns` / `details` / `attributes`. A term's own `merge.order`
still wins where a term exists — but those inner keys are FACTS, not terms, and `bin/dmmerge.py` says
so outright: "listing them would bury the real gap in three hundred names". A registry of ORDERS is the
shape that fits, because the rule is about a family of names and not about any one of them.

(std-vocab 32: `leaf_orders[cidr].exact`)

`provides_ip`, `public_ip` and `mgmt_ip` were also listed by name in the code —

(std-vocab 32: `leaf_orders[cidr].why`)

all three end in `_ip`, so every one of them was already covered by the suffix
and the list was dead weight. Measured before deleting it, not assumed.

(std-vocab 32: `leaf_orders[version].exact`)

`version` does NOT end in `_version`, so unlike the cidr list this one earns

(std-vocab 32: `leaf_orders[version].why`)

its place; `os` is the estate's one bare version-shaped fact name.

(std-vocab 32: `leaf_orders[containment].system`)

11.0: and the windows one, whose rows carry the same `root:`/`<host>:` forms

(std-vocab 32: `leaf_orders[instant].every_calendar`)

This order follows what a value IS, not what its key is called. Time sits under a dozen names in one corpus
(observed, as_of, found, since, created, expires, …) and under `at`, which also holds paths; a name list would miss
the next name and misfire on `at`. A value in a calendar's ONE form is a time.

It named one calendar until 18.0, so a day written in any other contained nothing and two gardens dating the same
fact in two calendars could only disagree. Calendars meet at the day, so containment is asked there. Across two
calendars it is asked only when both begin their day at the same moment: where a day begins at sunset, which day a
clock time falls in depends on the place and the season, and an order computed by arithmetic would be an invention.

## core/law/vacancies.yaml: vacancies

(std-vocab 32: `vacancies`)

== VACANCIES (Tier-0). P6/B2: whoever DECLARES a position accounts for it, so the duty to explain
these is discharged HERE — an adopting garden must never inherit an obligation to justify a position it
never asked for. The gate applies ANTI-ROT only to garden-local vacancies: a garden that OCCUPIES one of
these is a prediction coming true, and it cannot edit Tier-0 to withdraw the vacancy, so treating that
as an error would be an unfixable failure.

(std-vocab 32: `vacancies[owned_by.entry_one_of]`)

== THE ENTRY FORMS THE OWNERSHIP TERMS OFFER (declared vacant 2026-08-03) ==
`entry_one_of` positions are positions like any other: the law offers a form and something should
occupy it or say why not. Nothing counted them until the reverse gate learned to, and all three of
these turned out to be genuinely unoccupied rather than overlooked.

(std-vocab 32: `vacancies[aspect:necessity]`)

== THE DEFAULT POSITION, VACANT BECAUSE A DEFAULT NO LONGER OCCUPIES (declared 2026-08-03) ==
Until today the reverse gate collected occupancy with `entry.get(attr, default)`, so this position
looked exercised by five edges that never mention it — the gate crediting its own default. Occupancy
is STATEMENT now, and what that leaves behind is this: a position every requirement in the estate
effectively sits at, and none has ever taken a stance on.

(std-vocab 32: `vacancies[words.form]`)

AN AGREEMENT'S WORDS ARE DECLARED WHOLE. Written, spoken, or not yet put into words: the three ways any agreement
stands, and a stranger keeping one expects to find each. A closed list on a mapping's own attribute offers positions
like any entry's, and was not counted until the reverse gate learned to count it; `spoken` is taken, and the other two
are declared for every garden that does not stand on them. The domain profile's `registration.auto_renew` is declared
whole for the same reason.

(std-vocab 32: `vacancies[registry:storage_formats]`)

Measured at zero across the corpus on 2026-08-07, when it was declared.

(std-vocab 32: `vacancies[responsibility.entry_one_of]`)

When it was declared, no facet in the estate the law was first written in was co-owned, so none was co-answered-for.

(std-vocab 32: `vacancies[external]`)

When it was declared, the estate the law was first written in had recorded no duty borne by an outside party.

(std-vocab 32: `vacancies[contingent]`)

When it was declared, every requirement recorded in the estate the law was first written in was load-bearing: all 5 of
its consumes/depends_on edges sat at `necessary`.

(std-vocab 32: `vacancies[physical]`)

When it was declared, no being in the estate the law was first written in was recorded as a physical copy, and the
operator named exactly that case — a codebase as a printed listing or a disk in a drawer — when the term was designed.

(std-vocab 32: `vacancies[network-segment]`)

Declared at 11.0, with the operator's ratification that a segment is a place and not an address, while no bean yet
stated which segment it was attached to.

(std-vocab 32: `vacancies[registry:anchor_systems]`)

== POSITION SYSTEMS AND RESOLUTIONS NOT YET TAKEN (declared 5.1, 2026-08-07) ==
Declared here rather than left silent because the whole argument for naming an anchor system is that
an UNSTATED domain is what makes a negative result read as strong. A registry that quietly carried
systems nothing occupies would be committing the same error one level up.
== EVENT-ANCHORED, UNIVERSAL (23.0) ==
Declared in 5.1 as a prediction — "expected first in the journal" — and occupied instead by every garden that
recorded a happening whose day nobody said, because the forms show it for exactly that. A prediction that comes
true warns, addressed to whoever maintains the law; so every garden following the forms was warned on every such
event. Measured on a local model over one day's runs, five met the warning and all five called it noise ("a law
issue, not a bean issue"): a warning every writer gets for doing the right thing teaches writers to read past
warnings, and a new garden is meant to start quiet. The position belongs to a mechanism that is occupied on the
same figure — `timing.system`, through gregorian-civil and unix-epoch — so it is `universal`: declared because the
structure is whole, and a garden standing on it withdraws nothing.

## core/law/core.yaml: figures

(std-vocab 32: `figures`)

== FIGURES: the shapes an aspect may take (added 9.2, human-ratified rule-change, "T0") ==
Until 9.2 every aspect was an OPPOSITION (a square, or a one-axis binary) and `figure:` was free text. Time, place,
routine steps and "must stay acyclic" are not oppositions: they are positions related by NEIGHBOURHOOD
along direction lines. So a second figure is declared, and `figure` becomes an enum this registry owns.

SEQUENCE IS THE GENERAL STRUCTURE; everything ordered is a RESTRICTION of it. The operator's model, from
the time conversation of 2026-08-05: an instant is a sequence restricted to one position on one line;
"acyclic" is a sequence restricted from returning; a calendar is one anchor system on a metered line,
never time itself. A sequence is therefore declared ONLY by its restrictions, each stated, none assumed:
an unstated restriction is how a model silently becomes narrower than the world (the `dag` rule once
took "acyclic" to be the definition of walkable).

EXTENT. A sequence with an order has a DOMAIN, and a bounded region of it (a start and an end, either
possibly open) is an extent: a duration on time, an area on place, a stretch of a routine. Duration is
therefore not a time concept but an aspect-having-a-domain concept. An opposition has no "between": its
positions are modalities without order, so extent on one is declared IMPOSSIBLE rather than skipped.

(std-vocab 32: `figures[opposition].meaning`)

NAMED FOR WHAT IT IS, NOT FOR ITS DIMENSION. Aristotle's square of opposition is this figure's TWO-axis
case, a plain binary its one-axis case (`confidentiality`) and a cube its three-axis case. Calling the
figure "square" would fix a count the gate is required to derive: "when doing the squares make sure
cubes don't bite" (the operator, 2026-08-02).

## core/law/measures.yaml: extent_form

(std-vocab 32: `extent_form`)

== EXTENT (11.2): the bounded region `figures` has declared POSSIBLE since 11.0, carried at last ==
The figure block above says it and says why — "a sequence with an order has a domain, and a bounded region
of it is an extent (a duration on time)" — and for two versions nothing could write one. A corpus measured
on 2026-09-20 held about forty durations as PROSE because of it: thirteen "daily", five "weekly", "every 5
minutes", "for 204 days", four retention policies, log rotation, certificate lifetimes. None of them
readable by anything. That is the shape of defect this vocabulary exists to refuse — a rule with no
position for its own data — and it was in the law's own description of itself.

DURATION IS NOT A TIME CONCEPT. It is an aspect-having-a-domain concept: a duration on `time`, an area on
`place`, a stretch of a `routine`. So the region names the ASPECT it lies in and the rules follow from
that aspect's own restrictions, rather than time getting a construct nothing else can use.

## core/law/lines.yaml: types

(std-vocab 32: `value_types`)

== VALUE TYPES (10.0, T3): the named types an attribute may be `in: { type: … }` ==
They were patterns written in the gate's code. A TIME value type is a POSITION: a day is not "a date
format" but a calendar held at unit DAY, so every `observed: 2026-08-09` in a garden was always a
position in gregorian-civil whose second and minute are UNKNOWN, not zero. Saying so needs no data change;
it states what those values already were. A type with no system (kebab) is only a form.

## core/law/lines.yaml: types[count]

(std-vocab 32: `value_types[count]`)

A NUMBER IS WHAT WAS WRITTEN, AND EVERY READER HOLDS IT. YAML 1.1 reads a plain `010` as eight, `0x64` as a hundred,
`1:30` as ninety and `1_000` as a thousand; the gate took each for a whole number, and every reader agreed on an
amount nobody wrote. The one loader now reads a plain scalar as an integer only in plain decimal, and this form
refuses every other spelling by name — a leading zero among them, since `010` is a spelling of ten nobody writes and
of eight that YAML reads. Forty digits before the point and forty after hold any amount a person owes and any rate,
and lie far inside what every reader holds exactly: a count past Python's four-thousand-digit limit passed the gate and
ended the ledger in a traceback. A share is bounded the same way. An explicit `!!int` asks the loader the same question
and gets the same answer: the tag builds an integer only from plain decimal, so `!!int 010` is the text `010`, refused
as the untagged text is — the library's own constructor would have read it, quoted or not, in all four spellings.

The count keeps what was written. A merge compares counts by the exact value they write, so `900`, `"900"` and
`"900.00"` are one amount and never a conflict — the shortest exact decimal is the one canonical form.

## core/law/lines.yaml: types[text]

(std-vocab 32: `value_types[text]`)

TEXT IS WHAT A PERSON READS. A key and a string value are read by a person and printed by every tool, and a control
character is neither: nobody reads it, and a terminal obeys it. An escape sequence in an agreement's title, which
YAML's double quotes write as `\e`, moved the cursor up, erased the line a reader trusted and wrote the debt the other
way round; one in a path the gate itself quotes cleared the screen on every commit. The journal refused such
characters already; a bean, the thing the journal is about, did not. So text holds no character of the Unicode control
category: a tab, which a person types, is let through, and a line feed is held where a value's lines are lines on the
page — a block scalar. The same characters escaped inside double quotes (`"a\nb"`) make one line on the page two in
every reader, and `"C:\01-files"` silently held a NUL where a person wrote a backslash and a zero; both are said plainly
now, with the way to write what was meant. The rule is a value type, because every other type is text first; the
gate reads it from the node graph, where a scalar's style is known, and names the character rather than echo it. A
tool that prints what a garden already holds spells such characters out, so a garden written before the rule cannot
drive the terminal of the person reading the refusal.

## core/law/lines.yaml: types[rows]

(std-vocab 32: `value_types[rows]`)

ONE TABLE, WRITTEN BY ONE WRITER (sequence critic §5.1, F11). The three sequence designs all kept a short series inline
as a tab-separated block, and none noticed that the merge re-emits a changed member through PyYAML, which will not
write a tab in a block even when asked: a merged chart came back as one escaped line, the same value and a page nobody
can read (measured, Y1). So the table has one reader and one writer, both in the parser, and the merge and the
proposals write a table through it, byte for byte. Tab-separated rather than space-separated because a cell may hold a
space; a file only, never inline, would put a five-row stratum table outside the bean it describes.

NO CELL IS EVER EMPTY (settled row 4). An empty cell leaves a trailing tab on a row, and an editor that trims trailing
whitespace changes the number of cells — measured in a design's own example, eleven of twelve rows. A value nobody read
is a gap token, which also says why.

A HUNDRED ROWS inline, then a warning: a bean stays legible on paper, and the pure-Python YAML reader a machine
without libyaml falls back to reads a large block sixty-five times slower (Y2). Measured again as the reader and the
writer were built: a block of 350,400 rows (6.9 MB) loads in 0.04 s with libyaml and 2.4 s without it; the table
reader then reads it in 0.29 s and the writer writes it in 0.42 s. The rows belong in the parts of a file
then, and a warning says so without refusing a bean that passed.

## core/law/lines.yaml: gaps

(std-vocab 32: `gap_tokens`)

A GAP IS STATED, WITH WHY. A blank and a zero both lie about a missing reading: one says nothing and the other says
something false. The six tokens are the reasons a value is absent that the designs' cases met — nothing read, read and
unreadable, beyond an instrument's limit (with the limit, or the channel's own), nothing there to read (a core not
recovered, a ring never formed), and withheld from this copy, which a partial export of a held series needs. Nothing is
absorbed at a merge: a gap against a value is a disagreement a person sees, never the value winning.

## core/law/measures.yaml: lines

(std-vocab 32: `aspects`)

== ASPECTS (added 2026-08-02, std-vocab@2.1) ==
DIMENSION-AGNOSTIC. An aspect declares its own axes and the gate does not care how many: `poles` is one
contradictory PAIR, or a LIST of pairs. A figure may be 1-dimensional (a plain binary), 2 (a square),
3 (a cube), or more — what is required is that every declared axis runs between genuine opposites, so a
position is addressable along it. The count is DERIVED from the declaration, never assumed, because
assuming a count is exactly how a square silently mis-models a cube. Likewise a term's `cells`
are N-ary: they constrain ONE aspect or SEVERAL, and the machinery is the same either way.
An ASPECT is a CLOSED figure of positions — the operator's requirement that a classification have no
loose ends. A line has undefined extremes and forces partial membership; a closed figure does not, so
polarity lives in OPPOSED POSITIONS rather than at the ends of a scale. Each position names its
COMPLEMENT, which is what lets a being be addressed by opposition as well as by identity ("the light is
not where darkness is"). The gate enforces the sanity rules — closure, orientation, complement mutuality
— and names no aspect, so a new aspect is data, never a code change.

## core/law/measures.yaml: lines[necessity]

(std-vocab 32: `aspects[necessity].meaning`)

The canonical closed figure for necessity is Aristotle's SQUARE OF OPPOSITION (De Interpretatione;
the modal square). Nothing invented: the four modalities and their contradictories are off the shelf,
and the diagonals ARE the complement pairs. `consumes` and `depends_on` are positions on this aspect,
which is what the operator meant by "consumption is going to be necessity aspect" — consumption is
not a standalone edge but one way a being can NEED something.

(std-vocab 32: `aspects[necessity].poles`)

BOTH axes: a square is 2-dimensional,

(std-vocab 32: `aspects[necessity].positions`)

and declaring one would orient it like a line

`impossible` was first occupied on 2026-08-02, by a domain's backup MX record that named its own primary.

## core/law/measures.yaml: lines[permission]

(std-vocab 32: `aspects[permission].meaning`)

The SECOND aspect, and the first evidence that the machinery generalises. It reuses the square of
opposition but NOT the same square: `necessity` is ALETHIC modality (what IS the case — this input is
required), while permission is DEONTIC (what MAY or MUST be the case — this being must not do that).
Conflating them is the same error as one axis doing two jobs: "this VPS cannot send mail directly" and
"recursion must stay off" feel alike and are not — one is a fact about the world, the other a rule.
Positions relate a being to a CAPABILITY (an open kebab name), not to another being, which is what
the necessity aspect could not express.

(std-vocab 32: `aspects[permission].poles`)

both deontic axes

## core/law/measures.yaml: lines[feasibility]

(std-vocab 32: `aspects[feasibility].meaning`)

The THIRD aspect, and the reason a term may sit on more than one. It shares the ALETHIC square with
`necessity` but asks a different question of it: necessity asks whether a REQUIREMENT is binding,
feasibility asks whether a STATE OF AFFAIRS can obtain. Reusing `necessity` for this would have been
equivocation — its positions are documented in requirement terms ("without it the being cannot do its
work"), which is not what "recursion could be switched on" means.
WHY IT EARNS ITS PLACE: a prohibition on something IMPOSSIBLE is harmless; a prohibition on something
POSSIBLE is where the risk lives. a DNS server's recursion ban matters precisely BECAUSE recursion could
be switched on, whereas a VPS's mail-egress ban is belt-and-braces over a block that already stops it.
Only carrying both modalities distinguishes those two, and they demand very different vigilance.

(std-vocab 32: `aspects[feasibility].poles`)

both alethic axes

## core/law/measures.yaml: lines[confidentiality]

(std-vocab 32: `aspects[confidentiality].meaning`)

The FOURTH aspect, and the first that is ONE-DIMENSIONAL. `poles` already allowed it — "one axis
(a contradictory PAIR), or a LIST of axes — a figure may be 1-dimensional" — and nothing had
exercised it. A one-axis figure is the honest shape here: whether a channel protects its payload
is a single contradictory pair, and there is no second modality of it.

WHAT WAS CONSIDERED AND REJECTED: a second axis for PEER VERIFICATION (verified/unverified), which
would have made this a square like the other three. It was dropped rather than forced. In the three
existing squares the two axes are related by subalternation — necessary implies possible, required
implies permitted — and verification does not stand in that relation to encryption in any way that
survives contact with opportunistic TLS, where the channel is encrypted and the peer is proven by
nothing. Inventing the implication to make the figure symmetrical would be exactly the silent
generalisation the protocol forbids. Peer verification is a real and separate question, and it can
be its own aspect the day something needs to take a position on it.

## core/law/measures.yaml: lines[time]

(std-vocab 32: `aspects[time]`)

== SEQUENCE ASPECTS (9.2, T0). No positions and no poles: a sequence is not a closed set of modalities
but a domain walked along lines.

(std-vocab 32: `aspects[time].order`)

two positions whose RESOLUTIONS overlap are unordered: `2026-09-19` (unit day) is

(std-vocab 32: `aspects[time].acyclic`)

neither before nor after `2026-09-19 22:50` (unit minute); it contains it

## core/law/measures.yaml: lines[place]

(std-vocab 32: `aspects[place].meaning`)

SEMI-DEFINED (the operator's note, 2026-08-05): declared so the figure is proven against a second
aspect, and because civil time RESOLVES THROUGH place: an offset is a geographic fact. No term takes a
position on it yet; its lines are open because a filesystem tree, a site and a coordinate differ in how
many there are.

(std-vocab 32: `aspects[place].metered`)

A LENGTH ALONG PLACE IS A DISTANCE (27.0), as one along time is a duration: the aspect says what a length along it is
measured in, and a system says whether it has one. Until 27.0 place said `none`, because a filesystem tree or a postal
code has no distance, while time said `time` though the rock record's line is counted and never measured — each aspect
answered for its systems, and the two answered differently. A meter is the SYSTEM's: geography says length, every
calendar says time, and a system that says nothing is not metered. The aspect's word is read only where no system is
named: a region of time seven days long, a region of place five metres across. A stride still names its system on
place, because place has many lines and a stride walks one.

(std-vocab 32: `aspects[place].order`)

containment orders a path within its tree and nothing across trees

## core/law/measures.yaml: lines[walk]

(std-vocab 32: `aspects[walk].meaning`)

THE `dag` RULE, RE-READ. A term whose schema says `dag: true` is a position on this aspect: its edges are
a sequence restricted to `acyclic`, and the gate refuses a cycle BECAUSE this row says acyclic, not
because code names the key. Nothing about the check changed; what changed is that acyclicity is now
one declared restriction of a sequence instead of the definition of walkable.

(std-vocab 32: `aspects[walk].term_key`)

a term carrying `dag: true` places its edges on this aspect

(std-vocab 32: `aspects[walk].domain`)

its positions are beans, not positions in an anchor system

## core/law/measures.yaml: lines[ordinal]

(std-vocab 32: `aspects[ordinal]`)

WHICH, AND NOT HOW MANY (28.0; the operator: "absorb 2 x 2 as a sequence with two 2s summing a 4 as the whole sequence
numeric value having two nodes", and "make sure we are not misusing the aspect dimension and other terms"). A sequence
of values had nowhere to lie but time, place or temperature, so a fact that holds at no time — two times two is four —
had no line to be written on. The ordinal line is that line: its positions are the first, the second, with nothing
between them, and it is no time and no place, so what lies on it holds at none of them. The time question dissolves:
a timeless fact needs no marker saying time does not apply; it is written on a line that is not time.

IT IS NAMED FOR WHAT ITS POSITIONS SAY. `count` was the first name, and the law already gives `count` one sense — how
many (a value type, an operation, an aggregate): cardinal. A position on this line says which: ordinal. One name for
the two would let "the second" and "two of them" be read for each other.

ITS DOMAIN IS `any`. An aspect's domain names the dimension of the systems whose positions it holds; the ordinal line
holds only positions placed by counting — `ordinal-number`, and `event-anchored`, which is placed by what it follows —
and neither is a time or a place. A dimension of its own would have made the ordinal number serve this line alone,
where as a system of dimension `any` it counts on every line: the third meeting of a series of them, the fifth seat.

## core/law/measures.yaml: lines[routine]

(std-vocab 32: `aspects[routine].meaning`)

T4 (10.1): a procedure is a SEQUENCE OF STEPS, and the operator's own description of it (2026-08-05) is
the definition: "completely sequential even with branches, for example steps of a routine even with
their conditions". Lines are OPEN because a branch adds one. It is NOT acyclic: a routine may loop (retry
until it passes), which is exactly why acyclicity had to stop being the definition of walkable.
CLOSED NEIGHBOURHOODS, the third ply: a step's `next` is COMPLETE, these branches and no others, so the
gate can refuse a branch that points nowhere, a step nothing reaches, and a routine with no end.

(std-vocab 32: `aspects[routine].domain`)

its positions are the routine's own steps

## core/law/registries.yaml: registry_files[currencies]

(std-vocab 32: `registry_files[currencies]`)

FROM UNICODE CLDR, NOT FROM ISO 4217 DIRECTLY. The standard's own list states no terms of redistribution where it is
published; CLDR carries the same codes and numbers under the Unicode licence, and is already the source the calendars
were taken from. Its decimal places follow use where they differ from ISO's minor unit, and a count is held to what
people actually write. A redenomination arrives as a new code and the old one stays, historic, so an old amount can
still be said.

## core/law/registries.yaml: knowledge_schemes[isco-08]

(std-vocab 32: `knowledge_schemes[isco-08].crosswalk`)

seed/knowledge/crosswalk-isco-08-isced-f-2013.tsv

## core/law/registries.yaml: knowledge_schemes[technology]

(std-vocab 32: `knowledge_schemes[technology].within`)

every technology names the UNESCO field(s) it belongs to, in its column of ISCED-F 2013 codes: the tree of knowledge a
technology hangs from, so a mail server and a routing mechanism meet at the field they both draw on.

(std-vocab 32: `knowledge_schemes[technology].neighbours`)

fields of knowledge are the ROOT, and a protocol, a product or a routing mechanism hangs from one

## core/law/profiles.yaml: lenses

(std-vocab 32: `view_lenses`)

FOUR READINGS OF ONE DRAWING, EACH FOR ITS READER. A page drawn once for everybody is drawn for nobody: a newcomer needs
the promise and the path, a manager the causes, the person on call the one vital sign, an auditor the evidence. So a
drawing is read at four lenses, each a row: its `depth` orders them, its `form` says how it is drawn, and `max` bounds
what it may hold, so a lens that grows past its reader's attention is refused by the asset rather than tolerated. A
REGISTRY and not a term, as `roles` and `planes` are: the rows are the one owner of the lenses, and
`views.questions.lens` and `view.fields.shown_from` take a row by name, so a lens nobody declared is a refusal, not a
new lens. What each lens leaves out (an address, a live value) is said in its `meaning`, because a drawing that shows
an address at a lens whose reader should not see one shows it to every reader of the page.

## core/law/profiles.yaml: archetypes

(std-vocab 32: `view_archetypes`)

THE SHAPE A VITAL SIGN IS DRAWN IN. What the person on call must know first differs by what is drawn: a store fills
toward a limit, redundant paths must each get through, a stream narrows. Each shape is a row, and what it needs is
stated once, as a `cells` requirement on `views` (a reservoir requires `fill` and `thresholds`), so the gate refuses a
shape that cannot be drawn; the asset holds the drawing code, and no second list of what a shape needs is kept in it.
The `race` row reads the steps of the procedure a view `draws` — its `steps`, a walk on the `routine` sequence — in
place of a table of phases, which would restate them. `health-chain` is the fallback, named so that falling back is a
choice written down.

WHAT THE FACTS PROPOSE (31.0). An archetype's `when` was prose a person read. Its `frame` and `reads` say it as data —
a funnel for a drawing laid out along a routine, a reservoir for a being that states a capacity, lanes for one that
reaches along parallel paths — so the asset proposes the shape and the page may choose another, told when it does.

## core/law/verbs.yaml: verbs[measure]

(std-vocab 32: `terms[observations]`)

A READING IS KEPT AS IT WAS MADE, AND WHAT FOLLOWS FROM READINGS IS READ (24.0, step 5). The shape is ISO 19156's: a
property, a feature of interest, a phenomenon time and a result, with the procedure and the observer. The property is
a code of a published scheme and never a garden's own word, so two gardens' readings of one thing meet by code. A
reading made again is a new entry: growth, drift and recovery are read from the entries, never stored beside them,
where they would go stale. `beanger` keeps one field's own history at the moments it was written; an observation keeps
the world at the moment it held.

(std-vocab 32: `terms[observations].schema.attrs.by`)

WHO READ IT IS A BEING THE GARDEN HOLDS (24.0, N19). A reading's weight depends on the standing of whoever made it — a
person, an instrument — and standing can only be read from a bean. An observer written as a name alone could not be
weighed, nor asked again.

(std-vocab 32: `terms[observations].schema.attrs.answers`)

A VERDICT IS AN ENTRY OF ITS OWN (24.0, N20). A second observer who confirms, disputes or will not say writes that as
an entry which answers the first, so the first is never edited by someone who did not make it, and the disagreement
stays visible with both speakers. One observer gives one verdict on one entry, wherever it is written: two would be one
voice counted twice. The answer `abstains` records that someone was asked and would not say, which is different from
never having been asked.

(std-vocab 32: `terms[observations].schema.attrs.presence`)

AN ABSENCE IS A FINDING (24.0, step 5). A sign looked for and not seen, a list that does not name something, is
evidence, and a reading that simply is not there says nothing. An absent entry states no result, because a result
beside an absence would contradict it.

(std-vocab 32: `terms[observations].schema.attrs.retracted`)

A READING IS WITHDRAWN, NEVER ERASED (24.0, step 5). Its observer's withdrawal is kept with the day it was made, and a
reading after that day does not read the entry. Only the observer can withdraw it, so the entry carries its own
provenance stated by a person.

## core/law/verbs.yaml: verbs[rule]

(std-vocab 32: `terms[hearings]`)

A DISAGREEMENT IS HEARD BEFORE IT IS RULED ON (24.0, N21; manifesto: heard). The entries in dispute, each speaker's own
words and the ruling are kept together, and the gate refuses a ruling while a speaker of the entries it is over has not
been heard. A ruling that skipped a side would be the record of a decision nobody could check was fair.

## core/law/registries.yaml: knowledge_scheme_form

(std-vocab 32: `knowledge_scheme_form`)

A SCHEME SAYS HOW ITS CODES ARE HELD (24.0, step 6). Some are small and free and ship with the release; some are a
garden's own, kept as an extract it edits as ordinary journalled writes, so configuration such as kinds of leave or a
questionnaire's questions is data, not law (F9, N28); some are too large, or not ours to copy, and are held at their
publisher and checked here by form alone — and the gate says once that they are not looked up, so a pass is not read as
more than it is. Licence and release say under which terms and from which edition the rows are, which is what anyone
passing them on needs.

(std-vocab 32: `knowledge_scheme_form.sensitive`)

SENSITIVITY FOLLOWS THE CODE, NOT THE FIELD IT SITS IN (24.0, F3). A diagnosis is special-category material wherever it
is written, so the mark sits on the scheme once and every code of it carries it; nothing is left to a writer's memory.

(std-vocab 32: `knowledge_scheme_form.relations`)

RELATIONS BETWEEN A SCHEME'S OWN CODES ARE ITS OWN ROWS (24.0, N23). Part of, requires, adjacent to: a scheme's
structure beyond its tree is kept as a table of its codes, resolved like any other link, so the finder and a reading can
follow it and a code that is not the scheme's is refused.

(std-vocab 32: `knowledge_scheme_form.labels`)

A LABEL IN ANOTHER LANGUAGE KEEPS ITS PUBLISHER'S WORDS (24.0, N25). Translations are often published on condition
that an attribution is printed with them. The attribution is kept verbatim beside the labels it covers, and every reader
that prints a label prints it.

## core/law/profiles.yaml: profiles

(std-vocab 32: `profiles`)

== PROFILES (added 2026-08-02, std-vocab@2.0 / P6 E4) ==
Terms that are general to a KIND of garden rather than to all gardens. A garden opts in with
`extends_profiles: [<name>]`; one that manages no code should not inherit code terms, and without
profiles the only options were to force them on everyone or to leave them local forever.

(std-vocab 32: `profiles.accounting`)

A FIELD'S WORDS, THE CORE'S MACHINERY (28.1; the operator: "we need to keep the law clean and define the field specific
names to help existing users through profiles"). Analytic accounting needs nothing the core does not have in general —
codes in a tree with levels (a scheme a garden keeps), parts that make a whole (`sums`), a reading that shares an amount
out (`apportion`). What it needs of its own is its words: `analytic_distribution`, a plan, an account. So the core stays
field-neutral and the profile says the field's names, adding its one attribute to the core's `transactions` and
`clauses` rather than restating them. A plan is a code at the first level of the garden's scheme, and an account one
beneath it: plans and accounts are one mechanism (the operator: "coudn't codes and plans use the same daftar
machinery?"), and a new account is a row, a journalled write, never a law change.

ONE SENSE, FOUND BY THE GATE. The share was first a ratio (`{ count: 60, unit: percent }`); the gate refused it — `share`
already meant whole parts of a whole, a party's share of a cost. The two were one sense written two ways, so the
analytic share took the law's: 60 and 40 are three fifths and two fifths, and a plan's shares are its whole by
construction. No rule of a hundred percent was needed, and none is kept.

(std-vocab 32: `profiles.accounting.overlays`)

A PROFILE ADDS, AND NEVER REWRITES (28.1). A profile's terms were whole terms, merged by name; a term of a profile named as
a core term would have REPLACED it in every tool that reads terms into one table. So what a profile adds to a core term
is its own key, `overlays` — attributes beside the term's, `sums` and `cells` after its own — and the gate judges every
profile against every other whichever a garden extends: no profile term named as a core
term or as another profile's, no overlay that states an attribute the core term states, no two profiles adding one
attribute to one term. A gardener may extend them all, and meet no name held two ways and no fact in two places.

(std-vocab 32: `profiles.code.terms[git_remote].anchor`)

a remote URL is globally unique for the repo → establishes a codebase's identity

(std-vocab 32: `profiles.network.terms[endpoints].meaning`)

WHAT A BEING ANSWERS ON. This is the half `ip` never had: an address with no protocol and no port
is a fact about a network interface, not about anything a being can reach. A mail server's
`details.boot_surface.mail_ports_expected` was straining toward this shape and could not get
there — it carries `{ port: 25, service: postscreen }` beside `port: "110/143/993/995"`, four
ports jammed into one string, and `service` naming IMPLEMENTATIONS where it means protocols.

(std-vocab 32: `profiles.network.terms[endpoints].placement`)

WHERE A BEING ANSWERS IS A LOCATION THAT TAKES ROOM (29.1): a port on an address is one listener's at a time, so two
beings binding it are refused unless one lives in, or is part of, the other. Its system is one of place: an endpoint
placed after an event, which `any` let in, is no address — and a view's reference, which reads one, is held the same.

(std-vocab 32: `profiles.network.terms[endpoints].schema.attrs.transport`)

THE TRANSPORT IS USUALLY THE PROTOCOL'S OWN, so an entry states it only when it differs: a DNS server's second
endpoint says `transport: tcp`. The default is READ FROM THE PROTOCOL'S ROW rather than typed here, so the
protocol stays the one owner of what usually carries it.

(std-vocab 32: `profiles.network.terms[endpoints].schema.attrs.admitted_from`)

WHERE A SURFACE IS BOUND AND WHO MAY REACH IT ARE TWO FACTS. `exposure` is the first: `internet` means bound to a
public address, and it stays true after a filter is put in front of the surface. A fifth `exposure` value —
"internet, but filtered" — would fold the second fact into the first, and the next kind of admission (a tunnel, a
port knock, mutual TLS) would want a sixth. So the second fact has its own attribute. It is prose for now: the
things that admit a source — an address list on a router, a security group, a service's own allow rule — are not
a term, so there is nothing for it to be a `key_of`. When they become one, this attribute should point at it.

(std-vocab 32: `profiles.network.terms[endpoints].schema.cells[·]`)

LOOPBACK is excluded: there is no path there for anything to be on.

THE MANAGEMENT CELL IS AN EXPECTATION, NOT A VERDICT. As a verdict (`in_breach` on management + internet) it
recommended restricting the surface to named sources — and went on firing after that was done, because the
surface was still bound to a public address and the law had no way to say who it admitted. A warning that outlives
its fix teaches a reader to ignore warnings. As `expects: [admitted_from]` it asks the one question that matters
and is silent once it is answered. What it checks is that the words are there, not that the filter works: that
stays the writer's honesty, as everywhere.

(std-vocab 32: `profiles.network.terms[links].meaning`)

A LINK IS A THING, NOT A SENTENCE. Today the estate's tunnels live as prose in `owns:` on three
beans, and the direct cost of that is on record: the router's `owns.wg_tunnel` said it dials
endpoint 203.0.113.19 while the VPS's `owns.wg_identity` said it dials .16 and listed .19 as a freed
spare. Two beans, the same scanning agent, one day apart, and the gate cannot see it because
`owns` has no rule to check. A link whose far end is a RESOLVED REF cannot contradict itself.

(std-vocab 32: `profiles.network.vacancies[pptp]`)

Measured when it was declared: zero occurrences of pptp across the estate the law was first written in.

(std-vocab 32: `profiles.network.vacancies[registry:anchor_systems]`)

Measured on 2026-08-07 rather than assumed: no being in the estate the law was first written in answered at a v6
address. A host booted with `ipv6.disable=1` recorded it as `capabilities.ipv6-socket-binding` with feasibility
`impossible`, and the only v6 address anywhere in the corpus was `2001:db8::53` — a REMOTE resolver a VPS failed to
reach, which is a fact about somebody else's endpoint and not about ours.

(std-vocab 32: `profiles.network.terms[reaches].meaning`)

WHAT A BEING NEEDS TO TALK TO. Deliberately NOT a dag: a server reaches its router and the router reaches
the server, and that is ordinary rather than a cycle to be refused.

(std-vocab 32: `profiles.network.terms[treatments].meaning`)

NOT A LAYER, AND KEPT OUT OF THE STACK ON PURPOSE. routes, nat, mangle and acl are not positions
in a protocol stack — they are what a forwarding device DOES to traffic that is passing through
it. Folding them into `endpoints` or `links` would be the force-fit that ground rule 2 forbids:
the shape would be satisfied and it would be the wrong shape.

(std-vocab 32: `profiles.network.terms[treatments].schema.required_on_roles`)

7.0: was `required_on_kinds: [router]` until `router` stopped being a genos

(std-vocab 32: `profiles.domain.overlays`)

A REGISTRATION IS AN AGREEMENT (29.0). The profile's term was promoted because a garden had nowhere standard to put a
registrar or an expiry; the core now holds agreements — parties, an `external` party the garden holds no bean for,
clauses that fall due with notice, a text held elsewhere — and a registration is one: the registrant holds a name
through a registrar until a day it lapses unless renewed. RDAP (RFC 9083) writes it the same way, entities in roles
(registrant, registrar) and events (registration, expiration). So it is written as a contract `over` the domain, and
the profile adds only the word of its field the core lacks, `auto_renew`: whether the registrar renews without being
asked, an account setting no registry shows — hence `unknown` as its honest default. The registrant who holds the
record is a party of it, where the domain's `responsibility` says only who answers for it here.

(std-vocab 32: `profiles.knowledge.terms[knowledge].meaning`)

THE RELATION TO KNOWLEDGE. A bean that is not itself a field, an occupation or a technology still stands
in relation to them: a Samba instance USES the technology samba; a mail-filtering design DRAWS ON the
field 0612; a person's role is CLASSIFIED AS 2522. One term for every scheme: the entry names its scheme
and the gate checks the code against THAT scheme's registry. `topic` names the concept inside the field
("fluid pressure and flow" for espresso, inside physics) — the overlap between domains is the point.

(std-vocab 32: `profiles.view`)

A PAGE THAT DRAWS WHAT THE GARDEN KEEPS, AS AN OPT-IN PROFILE. Documentation and live values that live apart drift
apart; the profile puts both on one page, drawn from the garden's own records. It is a profile, not the core: a garden
that draws nothing inherits none of it. Its contract is law the gate checks — four terms on one page bean, two
registries — and opting into the profile is what brings its asset, `assets/view/`, read through `bin/dmpass.py`, the
one reader of what a release ships: there is no second list of files and no second upgrade.

NO ASSET OPENS A CONCEPT OF ITS OWN. Everything the page says is a construct the law already has: what it draws is a
`ref` to a mapping or a bean; a length of time is an `extent` on `time`, a repetition a `recurrence`, a share a
`quantity` of `ratio`; a technology is a row of the `technology` registry; a value named in a drawing is a `key_of`
`view_bindings`; a being is a `bean_id`; an address is the being's own `located_at`, never restated on the page. Every
name the profile adds is held against the law's own names, so none is given a second sense (test/assets.py).

(std-vocab 32: `profiles.view.terms[view]`)

THE PAGE IS ONE BEAN. Every fact the page states sits on the bean that carries `view`, and nothing about the beings it
draws is written on them: a binding says what the page shows at one drawn element, which is presentation, not a fact
about the being. The page names the garden's own drawing module by a `file:` `pointer`, which the gate resolves, and
the module stays the garden's code. `reference` chooses, per being, the place system whose position stands for it, and
the position is the being's own (`located_at`, its anchors, its `endpoints`): an address kept on the page would be a
second statement of it, and it drifts. `fields` says per genos, as `registry` rows of `gene` and `view_lenses`, which of
a being's own facts its card shows, from which lens on. `opens_on` is a `bean_id` held to the genos `org`.

(std-vocab 32: `profiles.view.terms[view].schema.attrs.visibility`)

WHO READS THE PAGE DECIDES WHETHER ITS DRAWINGS CARRY ADDRESSES. A drawing is sent whole to everyone who may see it,
so an address in its text is shown to every one of them, and a page that may be published must show none: that is
the public page, and the default, so a page that says nothing fails closed. A private page is read only by the
viewers its host signs in, and for them a network map without its addresses is not a map. So there each part shows
its own address, taken from the being's own record by the page's `reference` and never restated on the page, and
the host sends it only to a viewer who may see that being, the grant that already decides the part's card. What a
drawing's own text says (a range, an egress line) belongs to no being the host could ask about, so it is shown to
every viewer of the drawing, and the page says so by being private. An enumeration and not a flag, as `openness`
is: the two values say who reads, and what follows from that is the asset's.

(std-vocab 32: `profiles.view.terms[view_monitors]`)

WHERE LIVE VALUES COME FROM IS A BEING THE GARDEN HOLDS. A monitor is a `bean_id`: what it watches is its own `reaches`
and the targets' own `endpoints`, and which technology it runs is its own `knowledge`, so the asset picks the adapter
for that technology by the monitor's record and never by a name written in code. No technology is privileged: a
monitor of another technology is read by that technology's adapter, beside the first. What only one technology needs —
its alert rules, the credentials it reads by name — is pointed at by `settings`, a `pointer` into the monitor's own
record, stated and not checked until a term the law declares carries it, when a second technology or a second garden
shows what is general.

(std-vocab 32: `profiles.view.terms[views]`)

ONE ENTRY PER DRAWING, CHECKED AS DATA. Each entry `draws` a `ref` — a mapping of `kind: procedure` or a bean — and
never restates what it draws. The operate lens's settings are typed attributes of the entry, and each archetype's
needs are `cells` requirements, so the gate refuses a reservoir with no thresholds and a race with no step. Time is
written in the law's own forms: a deadline or a span is an `extent` on `time`, a sampling interval a `recurrence`, and
a threshold a `quantity` of `ratio`; a length is never written as a bare number whose unit a reader must guess. The
values a shape reads are `key_of` `view_bindings` on the same page. The inspect lens's processes and pipes are
`pointer`s at the entry's top level, where the gate resolves a `{bean, field}` pointer, to the field of the being that
states them. A race reads the steps of the procedure it draws, 0 before the first and n at the n-th, so its phases are
the procedure's own.

(std-vocab 32: `profiles.view.terms[view_bindings]`)

A LIVE VALUE IS READ WHEN THE PAGE IS DRAWN, AND NEVER STORED. A binding says which drawing and which element it sits
on, which of three kinds of live value it is (a `values` list, declared whole), its unit as a row of `units` and its
limits as counts in that unit. How it is computed is one entry per technology (`entries` `keyed_by` technology), each
in that technology's own language, so a second technology sits beside the first on the same binding rather than
replacing it; the adapter refuses what it cannot read. A unit the law does not have is a row a garden adds to `units` in
its VOCAB.md, and a temperature waits for the law's own temperature position rather than a unit that is not one.

(std-vocab 32: `profiles.view.vacancies`)

DECLARED WHOLE. The nine shapes and the three kinds of live value are offered to every garden that extends the
profile, which takes the ones its drawings need; the rest stand vacant with the reason `universal`, so a stranger's
garden finds each where it expects it, and nobody mistakes the design for evidence.

(std-vocab 32: `profiles.code.overlays`)

A CODE BEAN'S TREES ARE ITS LOCATIONS (29.0). `code_paths` was added so an agent LOCATES code without re-walking a tree,
and knows which trees are REFERENCE-ONLY; it did one job — locate the tree, and say whether it may be walked — once the
analyses moved to `analysis_cache`. But locating a being is what `located_at` exists for, and its own reason names a
codebase first: a tree on a host, objects in a repository, a printed copy. Two terms held one fact: one tree stood in
both, and the framework a dozen addons are read beside was written a dozen times as a path in each. So the profile says
what a code tree is in the code's own words — `role`, `scan_policy`, `stack`, `entrypoint` — beside the position, and a
codebase carries one such location. A tree of another code it is only read beside is that code's own location, and the
code depends on it (`depends_on`): one bean per tree, and `dmcursor` resolves a file in it to the being whose tree it is.

**What an agent does.** A reader of this product's code reads the owning bean's locations to find the tree, then its
`analysis_cache` for a result that stands in for a scan. A tree whose `scan_policy` is `reference-only` (a vendored
framework, say) is read by its summary and not walked for context; it is searched only for one named symbol. A tree is
analysed again only when the entry that covers it is STALE (its `staleness_key` no longer matches the live source), and
that entry is then refreshed.

(std-vocab 32: `profiles.code.terms[git_remote]`)

**Its canonical form.** verbatim remote string (e.g. host:path or scheme URL); lowercase host only

(std-vocab 32: `profiles.network.terms[links]`)

The first draft of this term got it wrong twice in one line: it carried `dag: true` over `peer` and `carried_by`, and
the design review caught both before any bean was written — the failure `inverse_of` carries a cardinality to avoid,
met twice more in a single term. The note is long for that reason.

**Why no link is walked as acyclic.** NOTHING HERE IS ACYCLIC. `peer` is MUTUAL — a router peers a VPS and the VPS peers the router — so an acyclic check would refuse the very first tunnel recorded honestly: a rule made unsatisfiable by its own subject matter. `carried_by` names another entry on THE SAME bean, so it is not a cross-bean edge and there is no graph to walk; it is documented ordering, and it is deliberately NOT `in: ref`. PROTOCOL carriage is separately and permanently not acyclic — wireguard is carried by udp over ipv4 and then carries ipv4, because that recursion is what encapsulation IS — which is why `rides_on` in the registry is descriptive and joins no check. A rule that cannot be satisfied is worse than no rule: it is the failure `inverse_of` carries a cardinality to avoid.

(std-vocab 32: `profiles.knowledge`)

A CODE IDENTIFIES WHAT IT CLASSIFIES (29.0). The profile's codes were three anchor terms, one per scheme, made terms so
that `value_in_registry` had a term to sit on. `identifier` (26.0) kept apart only keys with a value system of their own;
a coding names its system in its value, so a being that IS an occupation, a field or a technology is identified by the
code its scheme's publisher assigned — `identifier: isco-08:2522` — an identity given outside every garden.

== KNOWLEDGE: published classifications as UNIVERSAL ANCHORS (9.1, the `knowledge` profile) ==
A garden that records what a thing IS in the world's own terms — which field of knowledge a skill draws on,
which occupation a role is, which technology a program is — should use codes every other garden uses too, so
two gardens that never met agree that "ISCO-08 2522" and "Samba" are the same objects. The classifications
are DATA the law points at, kept whole (every level) in seed/knowledge/, not restated in this prose.

(std-vocab 32: `profiles.view.terms[views].schema.attrs.frame`)

THE FRAME A DRAWING IS LAID OUT ALONG (31.0). The operator asked for "the same elements in the different contexts
(what where How) mechanically". A drawing's frame is one of the law's aspects that is a line — place, time, a routine,
a walk, the ordinal line — and it says what stands where in it: laid out along place, a part is at its position; along
a routine, at its step. The engraver (`view_engrave`) reads it; a drawing placed by hand says none.

(std-vocab 32: `profiles.view.terms[views].schema.attrs.opens`)

ZOOM IS A DIVISION (31.0). Nine of fourteen drawings of the estate the view was first drawn for held more than the
understand lens's eighteen elements, because nothing let a part open a drawing of its own. `opens` does (the C4
model's levels, technical drawing's callouts), and the lenses' limits became errors the day it did: a lens holds its
limit by opening a part, never by crowding it.

(std-vocab 32: `profiles.view.terms[view].schema.attrs.palette`)

ONE GRAMMAR, A PALETTE EACH (31.0). The view design found two drawings of facts in two unrelated languages: a school's
site set as architectural sheets (plaster, ink, one accent, hairlines, a title block) and an estate's page of drawings.
The operator: "we try our best to keep the beauty of the minimal and structured also well organized inclusive in the core
parts to be able to implement it on the ui surface's too". So the grammar — the sheet, its title block of facts, its pens,
its revision clouds — is the asset's and every garden's, and the colours are a garden's own, in the modes a sheet is read
in: day, night and paper. The palette is a file of the garden, as the drawing module is, and names only tokens the kit
draws with, each a hex colour.

## core/law/verbs.yaml: verbs[can]

(std-vocab 32: `terms[capabilities].meaning`)

Open key, closed figure — the same shape as analysis_cache, which is the proven pattern here: a NEW
capability needs no rule-change, while the STANCE taken on it must sit on the figure. This is where
a prohibition stops being a prose safety note and becomes something the gate carries.

(std-vocab 32: `terms[capabilities].schema.attrs.why`)

a stance with no reason is folklore; the reason IS the fact

(std-vocab 32: `terms[capabilities].schema.attrs.permission`)

TWO aspects: what is ALLOWED, and what is SO

(std-vocab 32: `terms[capabilities].schema.cells`)

Two squares span a GRID, and the grid has cells NEITHER square can see. Checking each aspect
alone permits both kinds below. The split matters: one pair cannot both be true, the other pair
can and is simply bad.

(std-vocab 32: `terms[capabilities].schema.cells[·]`)

incoherent — an ERROR: one of the two positions is mis-stated

in_breach — a WARNING: both CAN hold; the state needs action

(std-vocab 32: `terms[capabilities].schema.attrs.within`)

A STANCE HOLDS SOMEWHERE (24.0, N26). A permission on a code of a published scheme — and on every code beneath it — is
held within a place, in that place's own system, so a seed library's rule for crop seed on its island is one entry and
never a sentence.

## core/law/verbs.yaml: verbs[need]

(std-vocab 32: `terms[consumes].meaning`)

SETTLED at 2.1. The v2 plan proposed retiring it as unused; it had a live occupant, and the operator
assigned it a home: "consumption is going to be necessity aspect". It is now a position-bearing
relation ON that aspect rather than a standalone edge, which is what unblocked its promotion — it was
the one term 2.0 deferred for INSTABILITY rather than scope.

(std-vocab 32: `terms[consumes].schema.is_ref`)

an input is needed unless an edge says otherwise

(std-vocab 32: `terms[depends_on].schema.is_ref`)

the sibling of `consumes`: depends_on needs
a BEING, consumes needs its PRODUCED STATE

(std-vocab 32: `terms[items]`)

A CHECKLIST IS A SET, NOT A WALK (the client-work case). A sequence is positions related by neighbourhood; a checklist's
items have none, so they are a plain list, and items of which any one will do share a `one_of` name. What makes an
item needed, and what meets it, is a selection over the beans of the case — so the law names no garden's own term (a
document's kind) inside an item. The selection's own form is declared with the reckoner; an item names one by the bean
that declares it and its key.

(std-vocab 32: `terms[items].schema.attrs.met_by`)

A SELECTION IS A PART OF THE BEING THAT DECLARES IT. A checklist item names the selection that makes it needed, and the
one that meets it, as a key of `selections`: bare on the checklist, `<bean>:<key>` on another bean. That is `key_of`,
the one way a part of a being is named, so the gate resolves the bean and the key and draws no edge. A second spelling,
`<bean>#<key>` through `bean_id`, was built first and removed before the release: two spellings of one name are two
things a merge would not compare.

A NEED'S SILENCE IS ITS INTERVAL (core 4.3; body VII.2 of the next machinery's design, ratified as written on
2026-10-24). A probe that stops answering reads as no data at all, and nothing announces it: an audit found a machine's
active checks silent from a known minute, and three probes dead for weeks. So a need may say how long its reading may be
silent before it is not met. Past that, a reading older than the interval, or a probe failing for longer, does not
hold, and the crossing says the need is silent, as a step's `usually` makes a course overdue. A need with no interval
reads as before: what is not known is not met, and no crossing is written either way.

AN EXPECTATION IS A DEGREE OF `possible` (core 4.12, VII.5). What a reading that meets a need is expected to show
is said as the law already says a degree: a `possible` of the need, its `chance` of holding `within` an extent,
written by whoever expects it. No verb and no table was added for expectations, since a forecast and an expectation
are one figure; a lead of a failure says the chance it was expected to hold with, so the person who reads it knows
whether it was expected. A signal is the value its probe reads, already the `measure` a crossing writes; a class of
noise waits for the cases that would type it.

## core/law/terms.yaml: terms[refs]

(std-vocab 32: `terms[refs].meaning`)

THE OPEN RESIDUAL. Any edge that is not one of the canonical relations above lives here, and MUST
name its own relation via `rel:`. The KEY is a slot label (it may be arbitrary, e.g. `party_acme`);
`rel:` is the relation TYPE, so an edge read alone still says what it is. `rel` is OPEN and kebab —
deliberately NOT an enum, for the same reason analysis_cache's cache_type is not one: a new kind of
relation must never require a rule-change. It is therefore outside the reverse gate by design.

## core/law/terms.yaml: terms[anchor_class]

(std-vocab 32: `terms[anchor_class]`)

DECIDES AGAIN (19.0). P4 made `establishing` the load-bearing flag and left `class` as a hint. The family rule
reads the class of every establishing anchor against the nature's family, so the hint is a rule once more: a
term that governs the key declares the class, and the bean writes the flag that follows. `none` went with the
three pseudo-anchors that carried it (`id`, `ref`, `shell-log`): under `anchor_key: term` a term with an
`anchor:` block is an anchor key, and those three were never anchors. `shell-log` itself, a v0.2 note on how an
agent logs shell work, was retired: the `journal` registry says it now.

## core/law/core.yaml: verbs

(std-vocab 32: `term_form`)

ONE SHAPE FOR A TERM (26.0). A term had grown keys that no tool read — a note on its keys, the release left out of a
value, a form written out, a directive to an agent — each named for the occasion. They were prose riding on the law: a
reader could not tell a rule from a remark, and nothing kept the next one from arriving under a new name. The record
is now declared, and the gate holds every term to it, the law's, a profile's and a garden's alike. What a writer needs
to apply a term is its `meaning`; why it is so is reasoning, here, under the term's path.

## core/law/core.yaml: verbs[make]

(ratified by the operator, 2026-10-18: "all ratified", of `make` gaining `from` and `through`)

A COPY IS MADE, FROM WHAT IT COPIES, THROUGH WHAT COPIED IT. A copy of a file on another disk is a fact the ledger
holds because a tool made it: the second disk holds the content (`hold`), and that holding came to be by the copier's
act. It is not derived — nothing was inferred, a new thing exists — and it is not read off the world either, since the
copier knows it by having done it. So `make` takes what it made a thing out of (`from`, the holding copied) and the
tool it made it with (`through`), as `derive` takes what it came from and through what. No `copy` verb: a copy is a
making, and the operator's word for it was "it is somehow making a copy". `from` takes statements, as `derive`'s
does, so a copy names the very holding it was made from, and a chain of copies is read back to the first. A thing made
from nothing given — prose written, a name minted, a session's bean — names no `from`, as before.

## core/law/core.yaml: verbs[own]

(std-vocab 32: `terms[owned_by].schema.required`)

Universal since 19.0. `required_on_kinds: [product, codebase, instance, org]` was the list from before the two
arcs were closed; MODEL.md has said "every bean carries both" since v2, and the corpus check proves it on every
commit. A list that names four gene when the rule holds for all is a second copy waiting to disagree.

(std-vocab 32: `terms[owned_by].meaning`)

ONE OWNER, NO FACETS (32.0). Measured in the garden the facets were written in: of 162 beans stating ownership
directly, the technical answerer repeated the technical owner in 67 of 67, the technical owner repeated the legal one in
47 of 67, and the legal answerer repeated the legal owner in 113 of 162 — placeholders the pairing of the two arcs forced.
Where a facet said something real it was always answering (an organisation owns the machines and a person runs
them; another person answers for a design), never owning. So ownership says only whose a being is, and co-ownership stays a `contract` bean: its
`parties`, its `words`, and the clause that settles a disagreement between the owners. Operator: "make sure the legal
technical and the responsible aren't fake place holders reconsider them if needed".

(std-vocab 32: `terms[owned_by].schema`)

GATE (P2): enforced generically from here, not from code

(std-vocab 32: `terms[owned_by].schema.entry_one_of`)

a bean, a contract, outside, the parent's, or the crown

(std-vocab 32: `terms[owned_by].schema.attrs.crown`)

The crown is one (32.0): a being it holds says `crown: true`, that its chain ends there, and names no row of the
registry — the crown, `theone`, is named on no bean.

(std-vocab 32: `terms[owned_by].schema.entry_form_from_genos_attr`)

a genos may PIN which form it must use (see genos: person)

(std-vocab 32: `terms[owned_by].schema.dag`)

ownership must stay acyclic

(std-vocab 32: `terms[owned_by].schema.attrs.contract`)

`external` and `crown` resolve to no bean by design

(std-vocab 32: `terms[owned_by]`)

**Its forms, written out.**

```
owned_by: { owner: { bean: <person|org> } }       # whose it is
owned_by: { from: { bean: <parent> } }            # owned as its parent is
owned_by: { contract: { bean: <contract> } }      # owned together -> a contract resolves it
owned_by: { external: "<who>" }                   # owned OUTSIDE this garden (third-party software, a registry); someone here answers
owned_by: { crown: true }                         # owned by no bean: its chain ends at the crown. A person is pinned to it; an agreement between parties, or a happening between people, may choose it
```

## core/law/terms.yaml: terms[status]

(std-vocab 32: `terms[status]`)

`at-risk` was a value until 19.0, declared vacant since 2026-08-08 as "the one status that asks for action".
The `risks` term arrived after that note and carries the state (`live`) with the consequence and the evidence
beside it — a lifecycle enum cannot. A risk state inside a lifecycle was one fact in two positions.

== CORE GRAMMAR ENUMS (promoted 2026-08-02, std-vocab@2.0 / P6 E3) ==
These were CODE CONSTANTS in bin/dmcheck.py (STATUSES, ID_STATUS, ANCHOR_CLASSES, AUTHORITY, SRC) —
the last place in the system where a type rule lived outside the vocabulary. Absorbing them completes
D4 ("type rules live in the VOCAB, not code"). Each is addressed by `path:`, because these are NESTED
fields rather than top-level terms. MAJOR: two of them were WARNINGS in code and are ERRORS now, and a
garden using a value not listed here will be rejected where it previously passed.

LIFE (31.0). `status` is where a being stands on its genos's lifecycle — planned, active, deprecated, closed, and draft for
a record not yet whole — and a being LIVES while its status is active or deprecated, as its genos's `alive_while` says,
with how that is known: measured (a monitor's probe), derived from the ledger (a contract's `during`, a domain's lapse),
said (a person: never probed), or always (a document while it is kept). The operator's words: "rock while being, tree
while breathing, animal while heart beats, instance while running, contract while holding, law while enforcing".

(std-vocab 32: `terms[status].schema`)

`closed` ADDED 7.0 (2026-08-07, human-ratified). A bounded piece of work that FINISHED is not
`deprecated` — deprecated means superseded, still present, and not to be relied on, which is a
judgement about something that continues to exist. A session that did its work and stopped has no
such shadow over it. The estate had no word for the difference and both wrong answers were already
in the corpus: one session bean called itself `deprecated`, which reads as though
its work were discredited, and another stayed `active` indefinitely, which
reads as though it were still running. The second is the more dangerous of the two — a reader
scanning for live sessions would find a ghost.
SCOPED BY SENSE, NOT BY RULE: `closed` belongs to the gene that BOUND their work — session, program,
contract. Nothing forbids it elsewhere and nothing should invent a per-genos status mechanism to try;
`draft` has always been equally meaningless on a host and has never needed guarding.

(std-vocab 32: `terms[status].merge`)

Two gardens disagreeing about a being's lifecycle state is a real disagreement about the world,
so it surfaces as a conflict rather than one of them quietly winning.

## core/law/terms.yaml: terms[provenance_src]

(std-vocab 32: `terms[provenance_src].merge`)

THE RANK, DECLARED AT LAST (11.3). MODEL.md and MERGE.md state the guard — an `inferred` value never
overrides an `asserted-by-human` one — and until 11.3 the order that implements it was four numbers in
bin/dmmerge.py, the oldest rule in the system kept as a constant in a tool. (Until 20.0 a second term declared a
rank of its own for anchors — anchor authority; it is this one now.) The merge reads it for two things: which src a value several gardens agree
on keeps (the highest), and the guard itself — a value at the TOP of this rank is never dropped in favour
of one below it, whatever precision the lower one claims. The merge REFUSES to run if this is absent.

DERIVED SINCE sources-by-nature (2026-09-26): `order: source` ranks the values by what `values_source` says each is — its
act, then its nature (`acts`) — so the rank is read, not written. It came out as the written one did, which is the test
of the reading, and it placed the value the written one had no room for: `stated-in-document`.

(std-vocab 32: `terms[provenance_src].values_meaning`)

EACH PLACE IN THE RANK, EARNED. The rank orders HOW A FACT IS KNOWN:

`borrows` IS WHAT THE MERGE READS; `values_meaning` is for the reader. The LABEL is never rewritten — a
merged value still says a tool produced it, which Phase 7 (2026-08-03) showed is exactly what must not be
lost or gained by passing through a tool. Only the weighing borrows.

## core/law/terms.yaml: terms[analysis_cache]

(std-vocab 32: `terms[analysis_cache]`)

restated for the human reader; the gate reads schema.key_form

**Its keys.** kebab-case <cache_type>. Known types so far (a NON-exhaustive registry, NOT an enum the gate enforces): code-structure | framework-surface | api-surface | api-client-contract | security-surface | bcf-domain. Anticipated: dep-graph | sql-schema | revit-ui | csharp-api | python-models | test-coverage.

**When an entry may be used.** An entry is VALID only while its staleness_key matches the live source at covers_paths. A STALE entry is NEVER silently used: re-run the analysis, then REFRESH the entry (new as_of + new staleness_key). Trusting a stale entry is a provenance violation, not a shortcut.

**What an agent does.** Before code of this bean is analysed, `analysis_cache` is read: an entry of the type needed whose `staleness_key` still matches the live source at `covers_paths` is used, not derived again. The code is analysed again only when the key has moved or no entry of that type exists, and a refreshed entry (a new `as_of` and `staleness_key`) is then written back. A new kind of analysis is a new kebab-case `<cache_type>` key: it asks no change of the law, the gate or the bean's shape.

(std-vocab 32: `terms[analysis_cache].meaning`)

Design step D6, executed as P1 (2026-08-02, human-ratified rule-change).
An OPEN, TYPED, bean-level cache of ANALYSIS RESULTS, so an agent READS a recorded result instead of
re-deriving it. Adding a NEW <cache_type> requires NO schema change and NO bean restructure — that is the
whole point of the term: the garden can start caching a new kind of code/analysis (a new language, a new
lens) forever, without a future migration.

(std-vocab 32: `terms[analysis_cache].schema`)

GATE (P2): enforced generically from here, not from code

(std-vocab 32: `terms[analysis_cache].schema.shape`)

NB the KEY is open: no `values`/`values_from` is declared for it,

(std-vocab 32: `terms[analysis_cache].schema.key_form`)

so the gate can only ever require kebab-case, never a fixed list.

(std-vocab 32: `terms[analysis_cache].schema.required_on_gene`)

a genos:codebase bean MUST carry a non-empty analysis_cache

(std-vocab 32: `terms[analysis_cache].schema.attrs.as_of`)

Rule 6: absolute dates only

(std-vocab 32: `terms[analysis_cache].schema.attrs.staleness_key`)

11.0: a staleness key is a POSITION, and `git-head:<sha>` was resolved against whatever tree the
READER had checked out — one analysis, one verdict per machine. The git-object-graph form names the
repository, so every reader asks the same object graph. `manual:<why>` stays for what no key can track.

## core/law/measures.yaml: mechanism_form

(std-vocab 32: `mechanism_form`)

A MODEL IS A READING WITH A DOMAIN (24.0, step 9). A mechanism — how a tree's carbon follows from its girth, how fast a
wick burns — is written in the one reading grammar over named inputs, so the reckoner that reads a garden's own
selections reads it too, and no second evaluator exists. What makes it a model and not a fact is said beside it: the
domain its source fitted (`valid`), outside which the reader refuses rather than extrapolates, and the source's own
error, validated where the source states one, carried into the value's u. Where several are valid, the one with the
smaller validated error is read and the others are printed as the spread, so a choice between models is never hidden.

## core/law/measures.yaml: coefficient_form

(std-vocab 32: `coefficient_form`)

A CONSTANT HAS A SOURCE AND AN UNCERTAINTY (24.0). A coefficient is a value some source fitted or some convention fixed;
it is a row, with the cases it applies to and its u, so that a reading that uses it prints where it came from and how
well it is known. `convention` marks the ones fixed by agreement, which have no u because they were not measured.

## core/law/verbs.yaml: verbs[pin]

(std-vocab 32: `pin_form`)

A FIXED ACT NAMES THE STATE IT READ (24.0, N2). An invoice, a closed period or a verdict is fixed while the beans it read
go on changing. Recording the commit and the moment it was read at lets the same reading be read again, exactly, from
the same state, whatever has changed since — and a pin is judged to name a commit the garden has, so it cannot point at
a state that never was.

## core/law/measures.yaml: compatibility

(std-vocab 32: `compatibility`)

AGREEMENT WITHIN UNCERTAINTY LABELS, AND NEVER DECIDES (24.0). Two values of one measurand whose difference is within k
times its uncertainty are compatible in the metrologists' sense (VIM 2.47). The label orders what a person is shown; two
compatible values that differ stay two values, each with its speaker. Counts, money, anchors, codes and names are
exact, and are never called compatible: they are equal or they differ.

## core/law/lines.yaml: ordering_keys

(std-vocab 32: `ordering_keys`)

WHAT IS SHOWN FIRST IS COMPUTED IN THE OPEN (24.0, step 10). A merge's disagreements, a working loop's tests, a garden's
guards and its improvements are each ordered by a key the law declares as a reading, so the arithmetic that puts one
thing first is written where anyone can read and check it. A key only orders: the Contract's classes come before every
weight, and nothing is hidden or dropped by being last.

## core/law/lines.yaml: nearest

ONE ORDERING, ITS TIE DECLARED AT EACH USE (3.1). Four places chose among the candidates that hold one case by the
nearest or the most specific — the flow table's rows a pass meets, the pattern rows a name fits, the wholes a member
inherits a code from, the locations that cover a path — each by an ordering written in its own code, and each did
something of its own with a tie: rows of the flow table as near stood together, the pattern read first took a name,
inherit kept the codes of both wholes, the cursor took the first location. Refusing every tie, as was first proposed,
would have changed the verdicts of the patterns and of inherit; so a tie is declared at each use instead — `refuse`,
`both`, or the declared `order` — and the keys are named by the law, in the order they are read, each one a measure its
use's code computes, a closed list the law's check holds the rows to. Which candidate is nearer, and what two as near
do, is then read from the law and stated once; a garden that would have a tie refused says so in a row. The flow
table's words had said "of two as near, a refusal", where two rows that grant had granted: the words now say what was
done, rows as near standing together, one that refuses refusing the pass.

## core/law/verbs.yaml: verbs[weigh]

(std-vocab 32: `terms[weighings]`)

A JUDGE'S JUDGMENTS ARE WRITTEN, AND THE WEIGHTS ARE READ (24.0, step 10). Pairwise judgment is the analytic hierarchy
process's way to weigh criteria a person cannot weigh all at once; only the judgments are the judge's facts, and the
weights and their consistency follow from them. Stored weights would go stale beside their judgments, so they are
never written. A consistency ratio above one tenth means the judgments contradict each other, and it stands only with
the judge's reason.

## core/law/measures.yaml: forms.clause.attrs.within

(std-vocab 32: `terms[clauses].schema.attrs.within`)

AN ALLOWANCE IS AN AMOUNT WITHIN A WINDOW (24.0, N9). Ninety days within any hundred and eighty, twelve visits within
any thirty days, twenty days of leave each year: each is an amount and the stretch it is counted within, sliding or cut
by a calendar's level. What uses it is a reading (`used_by`), so the use is counted each time it is asked, never kept
as a running total that could drift from the entries it counts.

## core/law/terms.yaml: terms[nature]

(std-vocab 32: `terms[nature].meaning`)

Ontological type of a being — the routing key from a bean up to the ownership crown (MODEL §Ownership).
soma -> physis (φύσις), lekton -> logos (λόγος), empsychon -> agape (ἀγάπη); all resolve up to theos (θεός).
The crown is a MODEL axiom, NOT instantiated as beans. Until 22.0 the same routing was said in Latin, after
Descartes and Spinoza: physical -> nature (res extensa), metaphysical -> logos (res cogitans), living -> love
(conatus), all up to god (Deus sive Natura) — see `natures` for why the words changed.

(std-vocab 32: `terms[nature].schema`)

GATE (P2 interpreter; P3 made it the root axiom)

(std-vocab 32: `terms[nature].schema.required`)

P3/D1: MANDATORY on every bean, whatever its genos

(std-vocab 32: `terms[nature].schema.must_equal_genos_attr`)

and it must agree with the genos that refines it

## core/law/core.yaml: verbs[answer]

(std-vocab 32: `terms[responsibility].meaning`)

ANSWERING IS CARE, FACET BY FACET (32.0). The facets are ways of answering for a being — before the law, in running it,
in how people meet it, in paying for it — never of owning it. Before the law its owner answers unless another is stated,
so a legal entry is written only where the owner cannot answer (outside, or no bean) or where another takes it over, and
one that repeats the owner is refused as a placeholder; a facet stands only on a being it applies to. In Heidegger's
terms, owning is having, and answering is care, Sorge, in its modes.

P7 (2026-08-02, human-ratified). THE CLOSING ARC. Operator: "the ownership is trapped in the same
paradox isn't it? ... ownership is only meaningful where the responsibility covers on the opposite
aspect." `owned_by` alone is one-directional — a being points UP to its owner, up to the crown. That
is one arc of a loop, and P5's `external` form made the gap visible: BIND terminates in prose at
neither a bean nor the crown. Responsibility is the OPPOSITE arc, the holder answering DOWN for the
being. Together they close. `external` then stops being an escape hatch and becomes an ordinary
position: owned outside, answered for inside — which is the true statement about every third-party
thing this estate runs.

(std-vocab 32: `terms[responsibility].schema.alt_form`)

inherited, exactly as ownership inherits

(std-vocab 32: `terms[responsibility].schema.key_form`)

the facets of care: each key a row of `facets`

(std-vocab 32: `terms[responsibility].schema.entry_one_of`)

NB no `crown`: the crown owns but never answers

NB the crown OWNS but never ANSWERS. Responsibility has no crown form: a duty must land on a being
that can be asked, so responsibility always terminates in a bean (or, for a person, in themselves).

(std-vocab 32: `terms[responsibility]`)

**Its forms, written out.**

```
responsibility: { technical: { holder: {bean: <person|org>} } }   # who runs and maintains it
responsibility: { legal: { holder: {bean: <person|org>} } }       # only where the owner cannot answer, or another takes it over
responsibility: { from: {bean: <parent>} }
responsibility: { <facet>: { contract: {bean: <contract>} } }     # a shared duty -> a contract
responsibility: { <facet>: { external: '<who>' } }                # answered for outside this garden
responsibility: { legal: { self: true } }                         # a person answers for THEMSELF. Reflexive, so no edge.
responsibility: { legal: { parties: true } }                      # an agreement is answered for by the parties it binds. Reserved to the gene that name it.
```

**Its rules, in words.** Before the law the owner answers unless another is stated, and a legal entry that repeats the
owner is refused. A facet is written only on a being it applies to (`facets[].applies_to`). Not the same as ownership: a
rented server is owned by its provider and answered for by whoever runs it — the normal case, not an exception.

## core/law/core.yaml: modes

(std-vocab 32: `facets`)

THE OWNERSHIP-FACET LATTICE, as a registry. A facet is DISTINGUISHABLE (a crisp boundary; overlap is resolved by a
`depends_on` edge or by refining a boundary, never by double coverage — which stays a judgment for whoever adds a row),
DEPENDENCY-BEARING (every facet but `legal` depends on another, and the walk never returns — `registry_links` declares it
`acyclic`, so the gate checks what the old term only stated), and RECURSIVE (a garden decomposes a facet by adding rows that
depend on it: `operational` under `technical`). It was a term whose three rules nothing checked and which offered no values
at Tier-0, so in a garden grown from the seed ANY facet key passed: the lattice MODEL.md describes lived only in one garden's
overlay, stated five times over. As a registry it is stated once, read by `owned_by` and `responsibility` through
`key_form`, and a garden adds a facet the way it adds any row. `experience` and `financial` are in the standard because a
stranger's garden expects them: who designs how people meet a thing, and who pays for it.

WAYS OF ANSWERING, NOT OF OWNING (32.0). Every facet but `legal` was always a way of answering — "who runs and maintains
it", "who designs how people meet it", "who pays for it" — and ownership was only ever legal. So the facets belong to
`responsibility` alone: `legal` is answered by the owner unless another is stated (`answered_by_owner`), and a facet
may say which beings it applies to (`applies_to`): nobody runs a record.

## core/law/verbs.yaml: verbs[run]

(std-vocab 32: `terms[instance_of].schema`)

GATE (P2): enforced generically from here, not from code

(std-vocab 32: `terms[instance_of].schema.is_ref`)

the mapping IS the ref

(std-vocab 32: `terms[os].meaning`)

WHAT A MACHINE RUNS, and the reason it is a registry rather than a string: it CONSTRAINS. An OS row
declares the `path_grammar` its filesystem positions take, and `roots` is held to it below. Before
7.0 this was `owns.os` free text — a distribution name with its point release — and a router, the one
machine whose OS genuinely differs in kind, could not state it at all.

(std-vocab 32: `terms[instance_of]`)

**Its form, written out.**

```
instance_of: {bean: <product|codebase>}
```

(std-vocab 32: `terms[os]`)

**Why the release is not part of the value.** The RELEASE (15.0, 9.7) is deliberately NOT part of this value. A version moves on every upgrade while the OS does not, and putting both in one scalar would make the enum unclosable — a new point release would be a rule-change. The release belongs in `owns.os_release`, beside the date it was read.

## core/law/core.yaml: placements

(std-vocab 32: `placement`)

THE LINE FROM PLACE TO LOCATION (29.0). Every tradition that has thought about being "in" something orders its ways from
the most general to the most bodily, and separates a placement that takes room from one that takes nothing. Aristotle
lists the senses of "in" (Physics IV.3) and calls "as in a vessel, and generally in a place" the most proper, while
"in a subject" — knowledge in the soul — is in something not as a part and takes no room (Categories 1a24). The
scholastics order the modes of being in a place: circumscriptive, a body measured by its place and excluding others;
definitive, here and not elsewhere, taking none; repletive, filling all and contained by none (Peter Lombard, Sent. I
d.37; Aquinas, ST I q.52). Kalām says it in two words: a body fills its ḥayyiz (taḥayyuz), and two cannot share one; an
accident inheres in its maḥall (ḥulūl) and fills none. Persian keeps the pair in jā and makān, Hebrew in māqôm and
miqqum, German in Ort and Platz. The law's own natures are the Stoics', for whom only a body occupies and a lekton
subsists without place. So the line is data: `place`, the ancestor every placement walks up to, and its modes in
order — order, presence, habitat, location — each saying what it `takes` from where it places a being: none, a share,
or room. The extracted concept is the economists' subtractability (Samuelson 1954; the Ostroms 1977): whether one
placement leaves less for the next. A share can be promised past what a host holds, as a hypervisor overcommits its
memory, and is warned; room cannot, as two bodies are never in one place, and is refused. Time asks the same question —
RFC 5545's TRANSP says whether an event takes an attendee's time — and the line carries it (29.1) as place's sibling,
the rung `time`: Aristotle's categories set *pou* (where) beside *pote* (when), and Arabic grammar's vessel, ẓarf, is
of place and of time alike. A happening takes the hours of those present at it, and nobody spends one hour twice.

## core/law/core.yaml: placements[habitat]

(std-vocab 32: `terms[lives_in].meaning`)

Habitat / containment stack — RECURSIVE and typed; DISTINCT from ownership (a token is NOT owned by its
host). e.g. addon-token lives_in odoo-instance lives_in host{linux-baremetal|docker|windows|odoo.sh}.

(std-vocab 32: `terms[lives_in].schema`)

GATE (P2): enforced generically from here, not from code

(std-vocab 32: `terms[lives_in].schema.dag`)

habitat containment must stay acyclic

(std-vocab 32: `terms[lives_in].schema.is_ref`)

the mapping IS the ref

(std-vocab 32: `terms[lives_in].merge`)

habitat_types MOVED to the `provides_habitat` term below (P5): the list had no bean field, so a
habitat's TYPE could not be recorded at all — the hole the reverse gate found on its first run.

(std-vocab 32: `terms[provides_habitat].meaning`)

P5/D5. Closes the hole the reverse gate found in P3.5: `lives_in` names WHICH being a token lives in
but never WHAT SORT of habitat that being is. The type belongs to the habitat, not to the lodger —
a VPS is a linux habitat whoever lives on it — so it is declared here and required on any bean that
is actually the target of a lives_in edge. A habitat can no longer be untyped.

(std-vocab 32: `terms[provides_habitat].schema.required_on_targets_of`)

values: GARDEN-LOCAL. Habitat TYPING is universal; `odoo-instance` and `odoo.sh-subscription` are not (P6/B2).

(std-vocab 32: `terms[lives_in]`)

**Its form, written out.**

```
lives_in: {bean: <habitat>}   # follow the chain for the full stack
```

(std-vocab 32: `terms[lives_in].schema.attrs.takes`)

A HABITAT TAKES A SHARE (29.0): memory, cores, disk, drawn from what the host holds and summable against its capacity.

## core/law/core.yaml: placements[location]

(std-vocab 32: `terms[located_at].meaning`)

THE BEING'S LOCATIONS. The meaningful object is the being — a codebase — and it may be found as a
tree on a host, as reachable objects in a repository, or as a PRINTED COPY on a shelf. None of those
is privileged and a being may be at several at once. `openness` is the field that carries what cost
this estate a session: a position that is NOT KNOWN is recorded as unknown rather than omitted,
because an omitted location reads as "there is none" and that is how an exhaustive search over the
wrong domain produced output identical to a real one.

## core/law/core.yaml: verbs[come]

(std-vocab 32: `terms[via].meaning`)

THE LIFE CHAIN IS VIAS (32.0). The operator: "Creator is theone and we can follow the creation around us which is it's via
us, mother give birth to child like a plant regenerates and hp servers are created via the hands of hp engineers whom
maybe unknown by name but addressable through hp and spacetime and theone so vias can be not absolute defined, like a
github repo with unknown account but definitely by hands of someone". A via is a real cause that depends for its being on
the Creator (Ibn Sina's preparing causes, Aquinas's secondary causes), not an occasion at which nothing happens — or
nothing would answer for anything. By nature (a mother, a plant regrowing) or by making (a server, a repository), as
Aristotle, Physics II.1, parts them. An unknown via is an existential fact — someone, reached through what is known —
never an invented name. Never demanded (Heidegger, The Principle of Reason: the rose is without why).

SINCE 4.3 a `come` may be between two happenings, a cause (body VII.4): `by` a failure, `through` the
failures it came of. A cause is the one place two statements are linked as coming, so the roles take a statement as
well as a being; rule life keeps the two apart.

## core/law/core.yaml: verbs[acquire]

(std-vocab 32: `terms[acquired].meaning`)

How a being came to us is a fourth question, beside how it came to be, whose it is and who answers for it: the seller of
a server is not the hands that made it and not its owner. Kept apart, the four answer Heidegger's Gestell, in which
making, having, answering and selling collapse into availability on order.

## core/law/terms.yaml: terms[ip]

(std-vocab 32: `terms[ip].schema.value_form`)

needs real parsing, not a regex — the `canonical` rule is 'python ipaddress normal form'

(std-vocab 32: `terms[ip].anchor`)

reassignable (DHCP/NAT/reuse) → corroborating only, never sole

(std-vocab 32: `terms[ip]`)

**The way out, when one address is several beans'.** bean `shared_identifiers:` (floating/VRRP/anycast), or the network the address is on, as the bean's `located_at` in `network-segment` (reused private range)

## core/law/terms.yaml: terms[hostname]

(std-vocab 32: `terms[hostname].anchor`)

reassignable

## core/law/terms.yaml: terms[fqdn]

(std-vocab 32: `terms[fqdn].anchor`)

DNS-unique within its namespace. Until 19.0 the policy pinned `establishing: true`, which with the family
enforced would have forbidden a machine of the nature soma any `fqdn` anchor at all. The nature decides whether a name
establishes; the pin was dropped so the bean can write the flag that follows: `true` on a domain, a service or a
virtual-host; `false` on a machine, and on an org, whose name would otherwise fuse it with its own domain bean.

## core/law/terms.yaml: terms[mac]

(std-vocab 32: `terms[mac].merge`)

a host may have several NICs

(std-vocab 32: `terms[mac].anchor`)

Matter when burned in; assigned when virtual. A physical NIC's MAC establishes the machine; a virtual NIC's is
written by the hypervisor and moves with the VM's definition, so on a `virtual-host` it can only corroborate.
The class stays `hardware` — that is what the fact is — and the pin was dropped at 19.0 so the family rule can
say which.

## core/law/terms.yaml: terms[serial]

(std-vocab 32: `terms[serial].schema.governs_anchor`)

NO PATTERN: serials are vendor-shaped, and inventing one would reject valid data to look thorough. But they
are COMPARED case- and space-insensitively (9.0): no vendor issues two serials differing only by case, and
a drill committed `syn-0042` beside `SYN-0042` as two machines with 0 errors.

## core/law/terms.yaml: terms[wg_pubkey]

(std-vocab 32: `terms[wg_pubkey].anchor`)

A CREDENTIAL, NOT MATTER (19.0). Classed `hardware` at v1.0, a day before natures existed, when two machines
had nothing else to be confirmed by. A key pair is generated on a machine but is not of it: it is copied when a
VPS is migrated and the peer stays who it was, and regenerated on the same box and the same machine becomes a
stranger — which is what `ssh_key_fingerprint`'s own meaning says ("what a host proves itself with") and what
`openpgp_fingerprint` was classed as from the start. So both key terms are `logical`, and unpinned: for an
ensouled or a sayable being (empsychon, lekton) a key is the strongest logical anchor there is; for a body it
corroborates.

## core/law/terms.yaml: terms[garden_id]

(std-vocab 32: `terms[garden_id]`)

A GARDEN IS KNOWN BY THE COMMIT IT GERMINATED FROM. Content-addressed: assigned by no registry and no person, the
same in every clone, and changed by nothing but a new history — so a clone is the same garden and a copy given a
fresh `git init` is another, which is exactly the difference between a clone and a rehearsal. The root of the
FIRST-PARENT history, so a history merged in later never changes it. Twelve hexadecimal digits, the length at which
a large project cites a commit: one spelling, fixed, for a value compared by equality, and short enough to read on
paper in front of a name.

A name was refused, because two gardens on one machine may carry the same one: a garden is named after its folder.
And the commit itself had to be made unique. Germination makes it under a fixed identity with a fixed tree and
message, so two gardens given one name, grown from one release in the same second, made the same commit and would
have been taken for one garden. A random seed written into the commit's message makes each germination's commit its
own, and the id is still assigned by no one.
A UUID was refused: canonical, and illegible cold. Like the product version, the id is read from git and written in
no document of the garden itself; it is written only where git cannot be read — on another garden's `garden` bean,
in a proposal, and before a name the garden minted. A shallow clone cannot see its root, and has no identity to
offer until it can.

## core/law/terms.yaml: terms[content_hash]

(std-vocab 32: `terms[content_hash]`)

A document kept whole is identified by its own bytes. The SHA-256 of them names one content in every garden that
holds it, needs no home and no registry, and a changed byte is another thing — which is right for a statement
downloaded from a bank or a conversation saved as a transcript, the documents that have no id of their own.
An `identifier` stays for a document whose home names it.

## core/law/terms.yaml: terms[id]

(std-vocab 32: `terms[id].enforced_by`)

kebab-case, id == filename, and uniqueness per (space,base) are CORE bean-grammar checks — schematising them would duplicate a rule that already bites.

(std-vocab 32: `terms[id]`)

**How it is handled.** - `format`: kebab-case; quote if numeric/reserved; genos-prefixed for high-cardinality gene
- `unique`: per (space,base)

## core/law/terms.yaml: terms[ref]

(std-vocab 32: `terms[ref].meaning`)

NARROWED at 2.0 (P6/E6): this term used to CLAIM refs/consumes/depends_on and state the DAG rule for
them. Those are now first-class relations with their own schemas, so `ref` describes only the LINK
FORM they share. This is the MAJOR change of the release: an existing term's handling moved.

(std-vocab 32: `terms[ref].enforced_by`)

the link FORM and its resolution are CORE checks (target exists, named field present, shallow). Since 2.0 the acyclicity is declared per relation via schema.dag rather than here.

(std-vocab 32: `terms[ref]`)

`graph` was narrowed at 2.0: from acyclicity asserted for a fixed list of sections to acyclicity declared per
relation.

**How it is handled.** - `resolve`: target exists in right space; field present in target owns/attributes/details; shallow (ref-to-ref=warn)
- `graph`: acyclicity is declared PER RELATION via schema.dag — not asserted here for a fixed list of sections

## core/law/terms.yaml: terms[genos]

(std-vocab 32: `terms[genos]`)

== THE BEAN-GRAMMAR AND FACT-SECTION KEYS (added std-vocab@5.0, 2026-08-02, human-ratified) ==
These were never terms. They did not need to be while the gate enforced them in CORE and nothing else
read them — but `bin/dmmerge.py` became generic over top-level keys, and a key with no `merge:` facet
is merged by a SHAPE GUESS. A guess can be the wrong guess, so each of them now declares how it
merges. Most ratify what the guess already did; the three that do not are marked.

`genos` is the type of a being, and was `kind` until 22.0; why the Greek word, and what else was on the table, is
under `natures`.

## core/law/terms.yaml: terms[kind]

(std-vocab 32: `terms[kind]`)

A MAPPING KEEPS ITS KIND (22.0). A bean's type is its `genos`: a row of `gene`, refining a nature, deciding its identity
policy and the forms its ownership may take. A mapping records a procedure or a relationship — a checklist, an
automation — which is no being: it has no nature, and its `kind` is read from no registry. Renaming it with the bean's
would have said that a checklist is a genos of being. So the two keys part at 22.0: a bean says `genos`, and the gate
refuses `kind` on a bean with where it went (`retired`), while a mapping says `kind` as it always has.

## core/law/terms.yaml: terms[owns]

(std-vocab 32: `terms[owns].enforced_by`)

Rule 1 is a Part B judgment: no gate can tell a duplicate from a reference

## core/law/terms.yaml: terms[merge_open]

(std-vocab 32: `terms[merge_open]`)

== THE MERGE DRIVER'S OWN STATE (declared 2026-08-03, Phase 5 / D22) ==
`bin/dmmerge.py` writes these and `bin/dmcheck.py` reads them, and until now there was NO TERM
BETWEEN THEM — two tools agreeing about a key by coincidence, which is precisely the shape the
law-in-data rule exists to forbid. They are also the reason the unclean marker no longer lives on
`status`: `status` is a `single` merged term, so the driver writing its own flag there collided with
the algebra on one key, and the next merge turned it into a conflict the in-place writer could not
write back.

## core/law/terms.yaml: terms[merge_conflicts]

(std-vocab 32: `terms[merge_conflicts].meaning`)

A CAPTURE IS WHAT THE DRIVER WROTE, AND NOTHING LOOKS LIKE ONE BY ACCIDENT. The rules stand down on a value two
gardens hold two ways, so that a disagreement can be committed whole and settled by a person. They stood down on any
record written `{conflict: …}` under a `merge_open` marker, and so a document could shield values the gate refuses — a
party nobody is, a day no calendar has, parts that do not add up — behind one warning: with the path left out of
`merge_conflicts`, with one side, or with other keys beside `conflict`, none of which the merge driver writes. What the
driver writes is exact: the marker, the path named, and a record holding two values or more that differ. That, and only
that, is a capture; any other conflict record is refused, named at its path, and a person picks a value.

## core/law/terms.yaml: terms[provenance_of]

(std-vocab 32: `terms[provenance_of].meaning`)

PER-LEAF PROVENANCE, BESIDE THE VALUES AND NEVER INSIDE THEM. `owns.os: AlmaLinux 9.8` stays what a
human reads; this says who said it. Written only by the merge driver, on beans it produced. Without
it a merged bean read back can only be re-merged as the READER's own assertion — every value
restamped `generated-by-tool` — which disarms the guard that an `inferred` value may never override
an `asserted-by-human` one, because SRC_RANK is what enforces that guard.

## core/law/verbs.yaml: verbs[rehearse]

(std-vocab 32: `terms[test]`)

A REHEARSAL IS MARKED BY THE GARDEN THAT RECEIVES IT. The manifest's `test:` is the sending garden's word that it is
a rehearsal, and a proposal carries it — a word the sender controls, which cannot be what keeps a rehearsal from
passing for a person's word: removed, and the fingerprint computed again, the proposal read as the real garden's. So
the receiving garden records it itself, on its `garden` bean for the other — its own record, which no proposal can
remove — and taking a proposal treats it as a rehearsal when either says so. Only a `garden` bean may carry it: it is
a fact about a garden.

A rehearsal is grown by germination, never by clone. A clone has its original's `garden_id`, so it IS that garden and
its word is that garden's word; there is nothing a receiving garden could mark it by, and the gate refuses a `garden`
bean anchored by the garden's own id.

## core/law/verbs.yaml: verbs[agree]

(std-vocab 32: `terms[parties]`)

AN AGREEMENT IS STRUCTURE. The five contract keys were declared without a schema, so each checked nothing; the first
agreements a stranger recorded put every party, sum and condition in free keys under `details`, and the one agreement in
the reference garden stated its parties twice and its object twice. `parties`, `words`, `clauses` and `transactions` say
who is bound (each with the day they accepted: an offer is not an acceptance, and one party's report of another's consent
is not that party's word), where the words are, what each must, may or must not do (the `permission` square, which a
being's capabilities already take), and what has moved. A balance is not among them: it is read, never stored.

A party without `accepted` has no acceptance ON RECORD, and the meaning says exactly that. It first said the party
"has not said yes", which reads silence as refusal: an agreement spoken aloud and kept to, whose yes nobody wrote
down, would have been recorded as refused by the people keeping it.

(std-vocab 32: `terms[parties].merge`)

MEMBER BY MEMBER, keyed by the party's short name — the name every clause and transaction uses to say who. The first
draft merged the parties as one atom, on the argument that they are constitutive: unioning two gardens' lists could add
a party nobody agreed to. Built, it did worse: any difference in any party — one garden knowing an acceptance the other
does not yet — turned the whole map into a conflict, and every clause naming a party then named nothing, so the merged
agreement failed its own gate. Per member, a disagreement about one party stays on that party, and the others keep
their names. The danger the atom guarded against is met where it belongs: a party only one side names is a difference
`dmpropose read` shows before anything is taken in, and the gardener decides.

(std-vocab 32: `terms[parties].schema.attrs.accepted`)

TAKING IS NOT ACCEPTING. Taking another garden's proposal in records what that garden offers; it is not the
receiving gardener saying yes to an agreement, and a tool that wrote it so would put words in a person's mouth. The
receiving gardener accepts by writing `parties.<them>.accepted` in a commit of their own — the commit is the
ratification, and the entry's provenance says whose word it is.

A YES WHOSE DAY NOBODY SAID IS STILL A YES (27.0, ratified by the gardener as an E decision). The acceptance is the fact;
its day is a fact about it. Held only as a day, an acceptance nobody dated could be written only as none — the record
then said the party had not accepted, and a person who had agreed to be kept by name was refused as one who had not.
Written long and placed by what it followed, it is an acceptance on record, and it counts as consent where the
agreement is one. Whose word it is stays the entry's provenance, as it is for a dated one.

WHAT EMPTY RECORDS, SAID WHERE THE WRITER COPIES (29.2). The forms showed every day nobody said as an empty field,
'empty unless said' — true of a day, false of an acceptance. A writer who knew the yes and not its day copied the empty
field, and the empty field said the party had not accepted. The law now says what an empty `accepted` records — no
acceptance, and so no consent — and the forms show it on every line that empties it.

(std-vocab 32: `terms[over]`)

EACH PART UNDER A NAME, SO A CLAUSE CAN SAY WHICH IT IS FOR (30.0, ratified 2026-09-30). Two purchases on one card, one
repaid in six instalments and one in four, and nobody said which is which: the counts are data — two clauses, each
`every.times` — but which purchase a clause is for could be written only in words, and a later "the watch is the six"
would rewrite a sentence instead of filling a field. Measured in queue-44, seven runs of eight kept such counts in prose,
and the one that kept them as data had to name owners it also said were unknown. Every other part of an agreement —
`parties`, `clauses`, `transactions`, `selections` — is an open map a clause names by key (`by`, `to`, `each`); `over`
was the one list. Keyed, a clause's `over` names the part it is for, is absent while nobody has said, and is filled when
someone does. The crossing keys each entry by the id of the being it names, or by the first words of what it says.

(std-vocab 32: `terms[over].merge`)

A SET of what the agreement concerns, and since 30.0 a set of named entries. It was a single reference capsule, one
thing like `lives_in`; an agreement between people is often about several things at once — two purchases on one receipt
— and two gardens that each name one of them both keep theirs, now by key: two names are two entries, and one name
with two readings is a conflict to settle, as a party's is. What would be dangerous to union is who is bound, and that
is `parties`, which stays single.

(std-vocab 32: `terms[words]`)

WHERE THE WORDS ARE. An agreement is written, spoken, or named before anyone has put its terms into words, and each
is a real state: a spoken agreement binds its parties as a written one does, and the record must not pretend a text
exists. `at` names the document that holds the text or the happening at which it was said, so the words can be found
again, and a written agreement must name its document. `unstated` keeps an agreement both parties refer to, whose
terms nobody has said, from being either dropped or invented.

(std-vocab 32: `terms[parties].schema.attrs.acting_for`)

WHO ACTS IS NOT ALWAYS WHO IS BOUND (24.0, N13). An employee, a lawyer, a parent: their act binds another party. The
agent is a party of its own, with its own acceptance, and says whom it binds; a party acting for itself is refused,
because it says nothing. `declined` (N14) records a refusal as `accepted` records a yes, with the same provenance.

(std-vocab 32: `terms[consent]`)

ANOTHER PERSON IS NOT THE GARDENER'S TO PUBLISH. A garden's git is copied whole to every clone, and a clone outlives
every promise made about it, so a person who has not agreed to be kept there by name is kept under an opaque id and
their name is held off git. Consent is an agreement they accepted — their own word, the same act the law already
records for a party — and not a flag somebody set on their behalf. Where a person will be is dearer than who they
are, so their future whereabouts are held off git whatever they consented to. What is already in a garden is warned,
never moved: its gardener decides at the crossing.

BETWEEN GARDENS, THE MEETING IS THE WORD. Gardens meet as equals: either may ask and either may offer, so consent cannot
depend on who moved first, nor on a document only the sender makes. Two gardeners read their ids out to each other,
and each records the other's garden and its keeper. That exchange is each one giving their name, and the gardener who
records it decides, as their own act (class F), whether it was really them. Trust sits with whoever receives, so
authenticity is checked there. A certifier above both would be a privilege the network of equals does not have.

A REFUSAL SAYS WHERE THE WORD WAS MEANT TO BE (29.2, from queue-44). A measured run wrote a consent agreement right in
all but one field — each party's `accepted` empty, because nobody had said the day — and the gate refused it eight
times in words that named no bean and no party. The writer deleted the person twice to get a pass, and ended by writing
the day of the run: an invented day, the very failure the runs count. The refusal now names the bean the person's
`consent` names and every agreement that holds them as a party, says what fails there, and prints the one line to
write, anchored where the agreement's words were said. And a person is NEW where the commit before does not hold them,
staged or not: `--all` had called an unsaved bean one already here, and warned, so the gate said 0 errors where the save
refused the same bean.

(std-vocab 32: `terms[words].schema.attrs.external`)

A TEXT HELD ELSEWHERE (29.0). A written agreement names the document that holds its text; a registrar's registration
agreement and a bank's terms for a card are written and never held in a garden. `external` names where the text is, as
a party the garden holds no bean for is named — and a cell's requirement may be one of several attributes.

## core/law/terms.yaml: terms[timing]

(std-vocab 32: `terms[timing].schema.attrs.where`)

A MOMENT IS IN TIME AND IN PLACE (27.0; the operator: "moments they have time and places together"). Civil time is
read from a place — an offset is minutes east of the prime meridian, and a day begins at a place's midnight or sunset —
so a moment that says only its time leaves out what its time was read from. The place is a coordinate beside the time,
in the same entry, and not a second record that could drift from it; it takes the form a being's place takes, without
what is a being's alone: whether it can be reached, and how long it stayed (`located_at`, where time sits inside place
as `during`, the mirror of this). The zone in force there is what checks the offset, and a zone's rule is read from a
machine's copy of the zone database (bin/dmwhere.py), never by the gate, whose verdict must not depend on the machine.

(std-vocab 32: `terms[timing].meaning`)

WHEN, AT A DECLARED RESOLUTION. The open key is what makes this serve sessions without a session
schema: `start`, `sync`, `stop` are keys, not law, and a run with four sync points needs no
rule-change to record them. The closed part is each entry's shape — the same open-key/closed-figure
pattern `analysis_cache` proved.

(std-vocab 32: `terms[timing]`)

**Its keys.** kebab-case moment names. Used so far: start | sync | stop. The key is DELIBERATELY OPEN and the gate is forbidden from enumerating it — a run with four sync points, or a moment nobody has named yet, must never require a rule-change.

## core/law/measures.yaml: forms.clause

(std-vocab 32: `terms[clauses]`)

WHAT AN AGREEMENT ASKS, ON A SQUARE THE LAW ALREADY HAS. An obligation is a position of deontic logic — must, need
not, may, must not — and the `permission` aspect already is that square, taken by a being's capabilities. A clause
takes it too, rather than a fifth word for the same four. `by` and `to` are keys of the parties, so a clause binds
someone the agreement names; the amount is any quantity, because what is owed is not always money; a recurrence
makes six monthly instalments one clause and not six; and a condition that is not a date — interest on an
instalment paid late — is prose in `when`, because the reason IS the fact. `state` records what became of it; the
balance it implies is read, never stored.

(std-vocab 32: `terms[clauses].schema.expiry`)

THE WORDS FOLLOW THE STANCE (24.0, N5). "Falls due, and from that day the party is owed it" is wrong for a permission,
which is never owed: it opens, and it lapses. The words are chosen by the clause's position on the permission square,
so a reader is warned of a permission's window closing in a permission's words.

(std-vocab 32: `schema_language.expiry`)

PER ENTRY, REPEATING, AND SILENT ONCE MET. `expiry` was written for a term with one date — a registration runs
out. The first obligations recorded were many to one term, each with its own day, some repeating: six instalments
are one clause that falls due six times. So on a list or an open map the attribute is each entry's; `repeats` names
the entry's own recurrence, and the reader is warned before the NEXT occurrence rather than the first; and `unless`
names the states in which an entry no longer lapses — a debt already met, waived or broken is not coming due. The
tool that reads it stays outside the gate for the reason the construct has always given: an answer that changes
with the calendar would make the gate fail on a day for no committed reason.

`notice` is an extent because a notice period is a region of time. It was a bare integer of days for one release
(until 11.2) — a fifth way of saying a duration in a vocabulary that had just declared the first. And
`expiry` is declared by the term rather than derived from an attribute's type because, measured when it was written,
ten terms carried an iso_date and nine of them were `observed` or `as_of`: the day a fact was read, not the day it
runs out.

`relative`, `lapses`, `stance` and `condition` (24.0) each NAME an attribute of the term, as `attr` and `repeats` do, and
the gate refuses one that names none: a position stated relative to another, a permission that lapses rather than falls
due, the words chosen by the entry's effective stance, and a condition in place of a day. They are declared here and
read by the parts that build them.

## core/law/measures.yaml: forms.clause.attrs.over

(std-vocab 32: `terms[clauses].schema.attrs.over`)

WHAT A CLAUSE IS FOR, OR THAT NOBODY SAID (30.0). A clause bound to one part of what its agreement concerns names that
part by its key in `over` — the lease's clause for one of two rooms, the instalments for one of two purchases. Absent,
it is for all of it, or nobody has said which: the question is then the bean's `open:`, and the key is written the day
someone says it. An absent field is the honest form of "not said"; a key guessed to fill it is the invented fact the
measured runs count.

## core/law/measures.yaml: forms.clause.attrs.notice

(std-vocab 32: `terms[clauses].schema.attrs.notice`)

WHICH DATE AGES, AND HOW FAR AHEAD, IS THE RECORD'S (29.0). A clause falls due with the agreement's notice, seven days;
a name lapsing is known ninety days ahead or it is lost, and a lease is known sixty. The notice is the clause's own where
its default is too short, and `bin/dmstale.py` reads it there — it once named a term and its date in its own source,
which left every other agreement that ages first-class to the gate and invisible to the tool.

## core/law/verbs.yaml: verbs[bear]

(ratified by the operator, 2026-10-14: "Shares of an agreement")

SHARES SAID ONCE, FOR AN AGREEMENT. Two people who split a household's costs in halves agree it once, and every receipt
after is split that way without a word. The law could say it only per payment: each payment needed a `bear` for each
bearer, or the default held — whoever paid bears it, alone — so a receipt nobody remembered to split was read as the
payer's own, against what the two had agreed. A `bear` may now name an agreement as a whole (`of` its bean, `self` in
it): each payment the agreement holds, and each a bean holds that is `part` of it, is borne in those shares — unless the
payment names its own bearers, which then hold for it alone, or it pays one of those bearers, since a transfer between
the parties is how a debt between them is settled, not a cost they share. The default stays the last word, where
neither speaks. One reader holds this for every tool that reads shares (core/shares.py) — who owes whom, the books, the
gate's part of a payment, the books a close fixes, a page's sheet — so no two of them can read one receipt two ways. A
payer bearing a payment alone, where the agreement would share it, is a word of its own and no default.

## core/law/verbs.yaml: verbs[attend]

(ratified by the operator, 2026-10-14)

AN ATTENDANCE TAKES THE HOURS OF THOSE PRESENT, UNLESS IT SAYS IT DOES NOT. Attending has always taken the time of whoever
attends, and the `room` rule holds it to that: nobody spends one hour twice. But a calendar keeps things a person attends
without giving them the hours — a course followed in the background, a holiday kept in view, a window someone else's work
fills — and a calendar with only one kind has to leave them out or show the person as twice busy. The law took
iCalendar's answer rather than inventing one (RFC 5545 §3.8.2.7, TRANSP): an event is OPAQUE, taking the time, or
TRANSPARENT, its time free for another. `transparency` is a row of that table, so an import or export of a calendar maps
it one to one; left out, an attendance is opaque, as every attendance written before it was. A transparent attendance is
outside the `room` rule's hours, and a calendar draws the two apart: the hours taken as the width of a day, the
attendances kept in view beside them. The word is not a flag of daftar's own because a standard already says it, and the
law prefers a standard's table to a word of its own (`tables`).

## core/law/verbs.yaml: verbs[pay]

(std-vocab 32: `terms[transactions]`)

WHAT MOVED, AND NOTHING DERIVED FROM IT. A transaction records the inputs — an amount, who paid how much of it, and
who bears it in what shares — and what one party owes another is the output, read by a tool. The first agreement a
stranger recorded stored the output beside its inputs, and a stored balance is a second copy that the next payment
makes wrong. Shares are whole numbers because a share is a ratio the parties said — two to one — and whole numbers
keep the arithmetic exact; a split that does not come out even is shown as a fraction and settled by a clause.
`charged` keeps what a card was charged in another currency beside the price, both as the statement shows them; the
rate between them is read from the two, never stored. `sums` has the gate check that what was paid adds up exactly
to the whole.

The day it moved is `day`. It was `on` in the first draft, and YAML 1.1 reads a bare `on` as the boolean true: every
parser received the attribute as a key that was not a name, the gate crashed on a transaction that carried it beside
an undeclared attribute, and no bean carrying it could cross to another garden. A key is text, and the gate now
refuses any key YAML reads as a boolean or a number.

## core/law/measures.yaml: forms.clause.attrs.each

(std-vocab 32: `terms[clauses].schema.attrs.each`)

AN OCCURRENCE NEVER LEAVES (24.0, N3). A share of each sale is one clause, not one per sale: the clause occurs once for
each member a reading holds. Were an occurrence allowed to leave the reading — a sale later refunded dropping out of
"the sales" — what was owed for it, and perhaps paid, would silently stop existing, and a refund would be owed twice
or never. So the reading uses only conditions that cannot be lost (`comparators[].monotone`: a step reached stays
reached), and a refund is its own clause, the reverse, occurring once for each refund. `settles` names the
occurrences a payment is for, each its own amount, so one payment across two rates is read exactly.

## core/law/measures.yaml: forms.clause.attrs.falls_due

(std-vocab 32: `terms[clauses].schema.attrs.falls_due`)

A DUE RELATIVE TO ANOTHER POSITION IS READ, NEVER STORED (24.0, N4). "The tenth of the month after each tuning" is a
rule; the day it gives is derived each time, as a balance is. Its place in the cell reached is `at`, as a
recurrence's is — not `on`, which YAML 1.1 reads as the boolean true, the defect `transactions.day` was renamed for.

## core/law/measures.yaml: forms.clause.attrs.when

(std-vocab 32: `terms[clauses].schema.attrs.when`)

A CONDITION IS A READING WHERE ONE CAN SAY IT (24.0, N6). Written in prose, "once the parts arrive" is true or false
only to a person reading it. Written as a reading, the reader knows whether the clause is in force, and a clause not
yet in force is silent rather than a due date called missing. Prose stays, as `said`, for a condition no reading can
say yet; a bare string is refused so that the two are never confused.

## core/law/measures.yaml: forms.recurrence.attrs.closures

(std-vocab 32: `recurrence_form.closures`)

AN OCCURRENCE THAT DOES NOT FALL IS SAID (24.0, N7). A lesson each Tuesday and Thursday, an hour long, not on a
holiday: RFC 5545's DTSTART with DURATION and EXDATE, in the recurrence's own system. A closure still counts toward
`times`, as an EXDATE does, and the reader is told of it rather than left to find a lesson missing.

## core/law/terms.yaml: terms[trigger]

(std-vocab 32: `terms[trigger]`)

== MAPPING KEYS. A `mapping` document records how bean data feeds a command or checklist. These were
missed on the first pass because `dmmerge.load_garden` globs `beans/*.md` only — the corpus merge
never saw them, though `.gitattributes` dispatches `mappings/*.md` to the same driver. Found by the
golden check that scans BOTH, which is the argument for asserting over the corpus rather than over
whatever the tool under test happens to read.

## core/law/verbs.yaml: verbs[step]

(std-vocab 32: `terms[steps].schema`)

10.1, T4: a list of PROSE lines (read in list order, as before) or a list of STEP ENTRIES
`{id, do, next: [{to, when?}], note?}`, never a mix. `next` absent or empty ends the routine; two or more
`next` entries are a branch and each names its condition in `when`.

(std-vocab 32: `terms[steps].merge`)

NOT a set: these are a SEQUENCE, and order carries the meaning — validating after installing is a
different procedure from validating before. A set-union would reorder them into nonsense, so the
whole list merges as one atom and two gardens with different steps conflict.

(std-vocab 32: `terms[steps].schema.attrs`)

A STEP SAYS WHAT A CASE ON IT NEEDS, AND NOTHING ELSE (N11, F8; S2, major). A client-work case's walks needed who acts at a step,
how long it usually takes, the ways out, a pause that comes back to where it was, an end that is final and one that is
not (a client given up returns), and the reasons a move may cite; the machinery's tree needed what a step takes in and
gives out, stated once on the step. The gate read only `id`, `do` and `next`, and every other key passed unexamined —
a walk with `by`, `usually`, `exit` and `reasons` in shapes of a writer's own choosing passed with no comment. So the
term declares its attributes, each step is judged as an entry, and a key it does not declare is refused: a garden whose
steps carry another key stops passing, which is what makes this major. Prose steps stay legal: the term declares no
shape. A pause and a way out are reached from any step, with no `next` naming them, because a case can be put on hold
or withdrawn at any stage; a pause is no end.

## core/law/verbs.yaml: verbs[move]

(std-vocab 32: `terms[courses]`)

A COURSE NAMES ITS WALK ONCE; its moves name the course. The moves are a list of their own term, not nested in the course,
so two gardens' moves of one case unite by their key at a merge instead of one course entry conflicting with another.

(std-vocab 32: `terms[moves]`)

A MOVE IS KEPT, NEVER REWRITTEN. Each is who moved the case, to which step, when and why; where the case went next is the
next move, so the list is the case's history and its present is read from its end. The moment is stamped by the save.

(std-vocab 32: `schema_language.moves_along`)

WHERE A CASE STANDS IS READ, NOT STORED (N10, F8; the client-work and platform cases). A stage written on a case is a
second copy of its last move, and it drifts. A course is a series along time whose value at each move is a step of a
named walk: the moves are the facts — the step reached, who moved it, a reason from the step's own list, why in words,
and the moment, stamped. The gate holds one course's moves to its walk: a move follows a `next`, reaches a way out or a
pause, returns from a pause to where it was, and nothing follows a final step; a move the walk does not offer passes
only with its `why`, and warns, because the world does not always follow a procedure and the record must say so
rather than refuse it. The moves merge by course, moment and step, so a step visited twice never collides with itself; a move is stamped to the minute, so two moves of one course to one step in one minute would be one move written twice, and the gate says so before a merge must refuse it.

A move is stamped to the second since 2026-10-14 (`core/law/flows.yaml: methods[stamp]`), so it is two moves of
one course to one step in one SECOND that would be one move written twice; the save waits for the next second where
a bean saved in this one is saved again. A course whose moves span that day holds moves to the minute and then to the
second, and two moves are compared at the coarser of their units: a move written to the minute names its whole
minute, so one written to the second within it is neither before it nor after it.

## core/law/measures.yaml: forms.placement

(std-vocab 32: `terms[located_at]`)

== POSITION TERMS (added 5.1, human-ratified rule-change) ==
`located_at` and `timing` are the SAME STRUCTURE pointed at two dimensions, which is the whole claim:
sequence is general, and time and place are restrictions of it with different direction lines. They
are declared as two terms rather than one because what they are ASKED is different — where a being is
found, and when something happened — and a single term serving both would have to be read twice.

(std-vocab 32: `terms[located_at].schema.attrs.host`)

THE PLACE KNOWN, THE POSITION NOT (29.0). A position in a host's own frame — a path, a repository, a slot — names its
host in its form; `host` names it as a being. Stated alone, with `openness: unknown`, it says what was known before and
could not be written: the machine a thing is on, and not where on it. Beside `at` it is the being the position names,
and agrees with it.

## core/law/terms.yaml: terms[lines]

(std-vocab 32: `terms[lines]`)

A BEING LENDS A LINE (sequence critic S4). A depth down a core could not be written: in coordinates it is refused, and
in a local frame it has no length. The being says once where its line starts and which way it runs, and a position on
it is a distance in metres, in the `along` system.

## core/law/systems.yaml: systems[along]

(std-vocab 32: `anchor_systems[along]`)

METRES, WRITTEN IN THE POSITION (settled row 14). A counted position within a being already has a system (`local-frame`,
a ring counted from the pith); a distance along one did not. The form names the being and its line and carries metres
always, so it describes itself: a unit kept on the bean would silently re-read every position the day it changed. The
`+` is required, since `<being>/<line>` alone is a network segment's form.

## core/law/systems.yaml: systems[relative]

(std-vocab 32: `anchor_systems[relative]`)

WHERE AND WHEN ARE ONE MECHANISM (24.0, PLACE; ratified 2026-09-26). A position is an offset from a DATUM: a being
named in the position (`datum: being`), or a position of another system, before or after it. `marker-a+3.2,-1.5` is
metres east and north of where the mark is; `bp1950:3.93ka` is anni before 1950. The two were first drafted as siblings
— a place reader and a deep-time reader — and the operator saw they were one ("ain't it obvious yet the fuse of the time
and place?"). An offset taped from a mark survives the receiver that placed the mark, and is good to centimetres where
the receiver is good to metres: that is why the report of fixed beings with no such offset exists (`dmreview --places`),
as a policy printed and never a rule. The form is `+`, since `local-frame` owns `#` and `along` owns `/`: one spelling is
read by one system (test/place.py).

## core/law/systems.yaml: systems[bp-1950]

(std-vocab 32: `anchor_systems[bp-1950]`)

AN AGE BEFORE THE PRESENT IS AN OFFSET, NOT A CALENDAR (24.0, step 8). Deep time lies beyond every calendar's reach,
and the sciences that count it name their present: 1950 for radiocarbon, 2000 for ice cores. Each system states its
datum in structure, so `b2k = bp-1950 + 50 a` is COMPUTED from the two datums and written nowhere as a constant that
could drift from them. The unit symbols name the law's fixed-length anni, never a calendar year.

## core/law/systems.yaml: systems[ics-chronostrat]

(std-vocab 32: `anchor_systems[ics-chronostrat]`)

A CELL OF DEEP TIME IS FIXED BY A MARK, AND ITS AGE IS A READING (24.0, step 8). The International Chronostratigraphic
Chart names the units of Earth's history at seven levels, and ICS fixes the base of most by a Global Boundary Stratotype
Section and Point: one point in one rock section, where a marker appears. A better dating moves the age and never the
boundary. The chart's units are the system's cells (`cells_in`) and the GSSPs its boundaries (`boundaries_in`), each
shipped as published (CC BY 4.0, International Commission on Stratigraphy). The margins the chart states are kept as
said: it gives no probability, so none is read. `AT` IS BEING-IN (در بودن, the operator's word): a position names the
cell it is in at some level, so an age within a boundary's margin is in both cells beside it, and neither is chosen.

## core/law/measures.yaml: lines[fixing]

(std-vocab 32: `aspects[fixing]`)

TWO WAYS A BOUNDARY IS FIXED, AND THEY ARE CONTRADICTORY (24.0, PLACE). ICS itself sorts its boundaries so: a GSSP is
fixed by a point in the rock, a GSSA by an age declared with no point. The pair is general — a survey datum fixed by a
monument, a zero fixed by decree — so it is an aspect of its own, and the pole a boundary is on says which dimension
establishes it and which is read from it: the cut `establishes` already makes for anchors.

## core/law/verbs.yaml: verbs[mark]

(std-vocab 32: `terms[fixes]`)

A MARK IS SAID AT BOTH ENDS (24.0, PLACE). A boundary a table says is marked in a being, and the being that says it
marks it, are one fact seen from two sides, and the gate holds them to each other as `inverse_of` holds a relation and
its mirror: a mark the being does not claim, a claim the table does not make, a mark along another being's line, and a
mark on a boundary declared as a value are refused. The level is a position `along` the being's own line: the distance
up a quarry face, down a core, into a stalagmite.

## core/law/measures.yaml: forms.placement.attrs.mobility

(std-vocab 32: `terms[located_at].schema.attrs.mobility`)

PLACE IS READ AT A TIME (24.0, step 7). Rootedness is a position over a window, never a kind: a tree is `fixed` while
`during` holds, and a transplant is two entries. The readers take a moment and answer where a being was then; one that
dropped the time would say where a tree stands today about a survey taken before it was moved. Motion is read only
between fixed marks.

## core/law/lines.yaml: forms.series

(std-vocab 32: `schema_language.series`)

ONE CONTROLLER FOR WHAT ONLY THE WHOLE ENTRY SAYS. Each attribute of a series is judged by the rule its domain already
has — the recurrence, the extent, each channel's registry and type. What none of them can say alone — that the unit
measures the line, that the stride is whole, that the header names the channels, that each cell is one its channel
holds, that a monotone channel never goes back, that an exclusion names a row — is read by the one reader of a series,
which the gate asks, as it asks the one reader of the layer map.

(std-vocab 32: `figures[sequence].holds`)

A POSITION MAY HOLD WHAT WAS FOUND THERE (D47, "develop the sequence machinery to fit the need"). A perfusion chart, a
moth's night, a dendrometer's record, a core's strata and a case's stages are one shape: a line, positions on it, and at
each what was read. The operator ruled out a separate series form, so the sequence figure gains the capability beside
the one it had — `extent: possible`, a region of the line — and nothing is restated: a series' positions are the
recurrence's occurrences or an extent's offsets, both forms the law already owns. An opposition's positions are stances
a being takes; there is nothing further at one to hold, so it says `holds: impossible`, and the reason is printed where
a series is refused for lying on one.

## core/law/lines.yaml: forms.series.attrs.whole

(std-vocab 32: `terms[series].schema.attrs.whole`)

THE WHOLE OF A SEQUENCE (28.0). Two nodes of 2 are one thing as well as two: a sequence has a value as a whole, made of
what its positions hold, and saying how it is made is saying what the whole is — by sum it is 4, by product 4 again, by
count 2. The whole is stated and checked exactly, in fractions, as a payment's parts are checked against what was
paid (`sums`); a gap in a row leaves a whole nobody can check, and that is said rather than guessed past. How the parts
make the whole is a row of `aggregates`, the one list the reckoner's `window` reads too, so the gate and a reading
cannot name the same aggregate two ways.

A SERIES ON AN ORDINAL LINE COUNTS BY NEIGHBOURS. A series counted its positions in a unit of the line's length, and
refused a line with no measure. On a line whose neighbours are counted, a row lies a number of neighbours after `from`,
and nothing measures the distance: so the series states no unit, a grid strides by neighbours, and where the system
writes its positions as the count itself (`ordinal-number`), the position n neighbours on is `from` + n.

## core/law/verbs.yaml: verbs[record]

(std-vocab 32: `terms[series]`)

THE WORLD ALONG A LINE (D47; sequence critic §6, S0–S5). One entry is one recording: its positions by rule or listed,
the unit an offset counts, where a row sits, the channels and the rows. Everything else a reader needs is read and
never stored — a value between rows, a window's mean, a trend — and printed with the rows it came from.

NOTHING IS COPIED FROM ANOTHER FORM (settled row 1). A grid is a recurrence whose occurrences hold rows, and a listed
series is an extent whose offsets do; the stride stays a whole number of the unit held (settled row 5), because a
decimal stride is a unit not yet chosen.

A CHANNEL HOLDS ONE KIND OF THING: a measured value in one unit, a position in a system (temperature is a position, D8),
or a code of a scheme. What a cell stands for over its row's place is said, so a mean is never read at a point and a
point never summed over a region. Between two rows only a point on a metered line and a metered channel is read, on a
straight line (settled row 6): anything else would invent a measure the law denies. An uncertainty is the channel's,
and a value read with it is printed to its digits (GUM 7.2.6, settled row 16).

A JUDGMENT NAMES ITS JUDGE (settled row 7). A cell set aside is kept and shown, with who set it aside and why, and read
by nothing — never a flag on the row.

WHERE THE ROWS SIT (F12). A short table stays in the bean; a long one is the parts `series/<bean>/<key>/<part>.tsv`, in
the estate, because a garden's own readings are its facts and not a capture of someone else's. A part is written once
and never rewritten: a new download is a new part, so two gardens' parts meet as a set of files with no merge driver,
and git's own object id pins each one, so no hash is stored. Git neither turns a part's line ends nor merges it as
text.

KEPT OFF GIT (F13, F14). A special series is sealed whole in the held layer, and the entry says nothing but where; it
waits for that layer, so the position is declared and vacant.

## core/law/terms.yaml: terms[roots]

(std-vocab 32: `terms[roots].meaning`)

THE RESOLUTION HALF of the `root:` position form. A bean says WHERE a thing is in a portable way
(`root:src/app`); a HOST says what that root means on itself. Two hosts therefore
never edit the same text to disagree about a path — each states its own resolution on its own bean,
which is what makes adding a machine a one-line change instead of a corpus migration.
It lives on the HOST because that is whose fact it is. A root map in a shared file would be one
document every machine has to edit, which is the merge conflict this design exists to avoid.
And so the host an `at` names is the bean it sits on, and the gate says so. The resolver takes that host for
the datum and never asks it again, so a root on laptop-a whose `at` said `laptop-b:/srv/x` read as a path
here. What a machine is called is dmwhere's one reading: the bean's id and its hostname and fqdn anchors.

(std-vocab 32: `terms[roots].schema.entry_must_match[·]`)

THE JOIN (7.0): a host's roots are stated in the path grammar its OWN OS declares, so the two
can no longer disagree. `keyed_by: os` selects the operating_systems row by a field of the BEAN,
which is the same machinery that fixes a crown branch from a bean's nature. It is on `roots` and
NOT on `located_at`, deliberately: roots is the host describing itself and every bean carrying
it has an `os`, while `located_at` is carried by codebases, which have none.

(std-vocab 32: `terms[roots].schema.attrs.system`)

A ROOT IS A PLACE (28.0). Its system chose from every anchor system, though its meaning names a filesystem; it takes
one of place now, as a location does, and a `timing` moment one of time or one placed by counting or by its neighbours.
Every garden known held only such systems there.

Pinned to the grammar the host's `os` declares since 7.0.

(std-vocab 32: `terms[roots]`)

**Its keys.** kebab-case root names, shared across hosts by AGREEMENT rather than by a registry: a root is a name two machines both choose to use, and centralising the list would re-introduce the one shared document this term exists to avoid.

## core/law/verbs.yaml: verbs[do]

(std-vocab 32: `terms[roles].meaning`)

WHAT A BEING DOES. A LIST, and that is the whole point: a server may do five things and a router one,
and until 7.0 the estate expressed the first as free text in `owns.roles` and the second as a GENOS.
Making this a term is what let the genos `router` be retired without losing the requirement that a
router document its treatments — `required_on_roles` reaches a list where a requirement keyed on the
being's type (`required_on_gene`, since 22.0) could only ever reach a scalar.

(std-vocab 32: `roles`)

== ROLES: what a being DOES, as against what it IS (added 7.0) ==
THE FIX FOR AN AMBIGUITY THIS VOCABULARY SHIPPED WITH. `router` was a GENOS until 7.0, and the proof it
was wrong is an asymmetry the corpus already carried: a mail server recorded five roles as free-text data
(`primary-mail, file-server, monitoring, webmail, erp-host`) while a router's single role was a genos.
Both are machines. What makes one a router is that it forwards traffic — which since 6.0 IS data, in
`treatments`. A genos answers what a being IS; a role answers what it DOES, and a being does several
things at once. Encoding one of the things it does as the thing it is made the genos un-askable for every
machine that does two.

## core/law/terms.yaml: terms[volumes]

(std-vocab 32: `terms[volumes].meaning`)

THE STORAGE STACK, and the deliberate twin of `links`. Both record a layered carriage on one being;
both use `carried_by` to name the entry beneath; and neither is declared acyclic, for the reason
written out at length on `links` — `carried_by` names another entry on the SAME bean, so there is no
cross-bean graph for the gate to walk.

THIS IS WHERE ext4 AND ntfs LIVE, and it is not where `unix-filesystem` lives. That distinction is
the point of the term: a path grammar is a property of the OS's API and a storage format is a
property of the volume, and NTFS mounted through ntfs-3g has unix paths, so a model that had one
axis for both could not describe an ordinary Windows disk read from Linux.

(std-vocab 32: `terms[volumes]`)

SCOPE, STATED BECAUSE IT IS ABOUT TO GROW. This term records the LAYOUT — what exists, what carries
what, and where it is mounted — which is what a rebuild needs to recreate the shape. It does NOT
record contents, keys or passphrases, and it must not: `no secrets` is a founding rule of this
ledger. The operator has asked for beans complete enough to reproduce a machine, and the honest
remaining gap is CONFIGURATION, which is a separate question from layout because config is
SOMEBODY ELSE'S authoritative truth and ground rule 3 forbids mirroring it.

**What it records, and what it never does.** The LAYOUT only — what exists, what carries what, and where it is mounted: what a rebuild needs to recreate the shape. Never contents, keys or passphrases. Configuration is not layout: it is somebody else's authoritative truth, referenced and never mirrored.

## core/law/terms.yaml: terms[beanger]

(std-vocab 32: `terms[beanger].meaning`)

THE OPERATOR'S TERM, THEIR DESIGN AND THEIR NAME, 2026-08-07. BEAN + LEDGER: a per-datum ledger,
bean-structured. `log/journal.md` is the ledger of what the ESTATE did; a beanger is the ledger of
what ONE DATUM has been, and since 7.0 it has the same append-only record shape.

THE SPLIT: the CURRENT value stays on the bean, in `owns`, where a reader already looks and where
every existing ref already points. The beanger carries the DEFINITION, the way to READ it, and the
RECORD LOG. The first draft copied the current value in here, which duplicated the fact and would
have dragged RETIRED values into the single-owner IP scan — an address a being no longer holds must
not still be owned by it: a released address belongs to nobody.

WHY IT EXISTS, from this corpus: `owns.provides_ip: 203.0.113.10` is a definition and a value fused
into one scalar with NO DATE AT ALL. A re-scan of such a field cannot tell UNCHANGED from NEVER
LOOKED, and the day the value moves, when it moved is gone. Not hypothetical — a router's `owns
.wg_tunnel` carried an endpoint that HAD moved, .19 to .16, with nothing recording either fact.

THE FOUR OPERATIONS. `add`, `change` and `remove` move the value; `confirm` does not, and that is
precisely why it is the one that had to be invented. Without a record for "checked, and it was as
recorded", a re-scan that finds nothing new leaves no trace, and silence then means both "verified
this morning" and "nobody has looked since July". `confirm` is the operation that makes the ledger
able to say how CONFIDENT it is, separately from what it says.

WHAT IS DERIVED AND THEREFORE NOT STORED. `since` is the `at` of the newest add-or-change; `last_seen`
is the `at` of the newest record of any kind; `next` is simply the following element of an ORDERED
list. All three were stored fields in the first draft and all three are gone: a fact stated twice is
a fact that can disagree with itself, which is the argument this vocabulary already makes for
refusing a direction aspect. The chain is walkable both ways from `prev` plus list order, which is
what "walkable all ways" actually required.

(std-vocab 32: `terms[beanger].schema.attrs.source`)

The estate the law was first written in met that failure: /sys/class/net reported a bond's MAC where ethtool -P
reported the NIC's.

(std-vocab 32: `terms[beanger].schema.attrs.records.in.entries.unit`)

The rule exists because the estate the law was first written in twice wrote a value that looked measured and was
inferred.

## core/law/terms.yaml: terms[workspace]

(std-vocab 32: `terms[workspace].meaning`)

WHERE A SESSION DOES ITS WORK. Added 7.0 with `bin/dmsession.py`, because several sessions on one
host is a thing the estate now wants and one working copy cannot give it: two sessions in one clone
share one git INDEX, so `git add -A` from either stages the other's half-finished edits, and the
gate reads the STAGED blobs. Session A can then be refused for session B's mistake, or commit B's
unfinished bean under A's message with A's journal entry attached. Both writes are individually
legal, so no rule in this ledger catches it.

A WORKTREE IS THE FIX AND THE BRANCH IS THE HAND-OFF. Each session gets its own working copy and its
own index while sharing one object store, so they cannot stage over each other — and they can still
read and merge one another's branches with no network hop, which is the sync-between-sessions half.

(std-vocab 32: `terms[workspace].schema.attrs.branch`)

Every session before 2026-08-07 worked the main copy directly, on `master`.

(std-vocab 32: `terms[workspace].schema.attrs.system`)

A WORKING COPY IS A POSITION (29.1). Its `at` held a pattern of its own, a third copy of the filesystems' forms, loose
enough to read `root:a (main) and root:b (main)` as a path on a host called `root`. It names its filesystem now, and its
`at` is in that system's one form — and on the one machine it names, which the gate holds to `host`.

## core/law/core.yaml: verbs[read]

(std-vocab 32: `terms[capture].meaning`)

THE THIRD STATE GROUND RULE 3 NOW ALLOWS, ratified 2026-08-07. Until today a fact was either OURS or
SOMEBODY ELSE'S, and somebody else's could only be POINTED at. That rule was written for a good
reason — a ledger that mirrors every device's config silently becomes a stale second copy of it —
and it has one fatal gap: A POINTER TO A MACHINE THAT HAS DIED REPRODUCES NOTHING. The operator
asked for beans complete enough to rebuild the estate, and a pointer cannot do that.

WHAT MAKES A CAPTURE SAFE IS THAT IT KNOWS WHAT IT IS. It names the thing it copied and who owns it,
the command that produced it, the moment it was taken, and the key by which a reader decides whether
it still holds. A copy carrying all four is useful; a copy carrying none is the stale mirror the old
rule feared, and the difference is entirely in the metadata rather than in the content.

A CAPTURE IS NEVER AUTHORITATIVE AND IS NEVER APPLIED BACK. It does not live in `owns`, so it is not
scanned as a fact this bean owns — the same reasoning that keeps a `beanger` archive out of the
single-owner IP check, because an address a being no longer holds must not still be owned by it.
Restoring FROM a capture means reading the source first and treating the capture as the thing to
compare against, not the thing to paste.

`redactions` IS REQUIRED, AND THAT IS THE WHOLE SECRETS DISCIPLINE. `no secrets` is founding here,
and a router export contains wireguard private keys, PPPoE passwords and community strings. Making
the field required means "nothing was removed" has to be WRITTEN DOWN as a claim somebody made,
rather than being the silent default of a field nobody filled in. An omission looks identical to a
clean capture; a required attr does not.

(std-vocab 32: `terms[capture].schema.attrs.source`)

The argument earned its place in `beanger.source` within the hour of being made: naming the command is what got it
run.

(std-vocab 32: `terms[capture].schema.attrs.staleness_key`)

TWO WAYS A STALENESS KEY LIES, both met within an hour of this term being written and both worth
stating here rather than only on the bean that hit them. (1) THE SOURCE STAMPS ITSELF: a RouterOS
export carries its own generation time, so a plain hash of the output changes on every run even
when nothing changed — a key must be computed over the content with such lines excluded, and the
exclusion must be written INTO the key so the check is reproducible. (2) STORAGE REWRITES THE
BYTES: git's default text handling converted CRLF to LF on commit, so the stored copy hashed
differently from what the command produces. Captures need `-text` in `.gitattributes`. Neither is
exotic; both make the key report "changed" forever, which is as useless as never reporting it.

## core/law/verbs.yaml: verbs[fail]

(std-vocab 32: `terms[risks].meaning`)

ONE INVENTORY. Until 7.0 this estate kept TWO that did not know about each other, plus loose
findings in `details` on individual beans:
(1) one server's `details.risk_register` — 15 open findings as prose rows, ALL on that server
regardless of what they were about: a monitoring container, web vhosts on a VPS, a file share. None of
them is a fact about the server, and the bean that owns the failing thing could not be asked.
(2) `capabilities` entries sitting at `permission: forbidden` + `feasibility: possible`, which the
model already CALLS a live risk in the feasibility aspect's own commentary. Two of them exist
— a public-resolver exposure and a DNS recursion — and NEITHER appeared in the
register. Two inventories, no overlap, and no way to ask "what is wrong" once.

WHY NOT JUST FOLD EVERYTHING INTO `capabilities`, which was the first idea and is wrong. Most
findings do fit its grid — R1 and R4 and R6 are all "forbidden, and currently the case", which is
already an in_breach cell. But R13 is "unattended LUKS unlock UNPROVEN" and R14 is "LIKELY a 502",
and neither is a modal claim at all: they are EPISTEMIC, about what nobody has established. The
permission and feasibility aspects can say a thing is impossible or contingent; they cannot say nobody has looked.
A register is full of exactly that, so forcing it into the grid would have silently converted "we
do not know" into "it is fine", which is the worst possible loss for a risk inventory.

`state` CARRIES THAT DISTINCTION and is the term's whole point. `live` and `latent` are the two the
capability grid could express; `unproven` is the one it could not and the one a register needs most.

(std-vocab 32: `terms[risks]`)

**Why a risk is not a capability.** A `capabilities` entry at `forbidden` + `possible` IS a latent risk, and the two are deliberately NOT merged: a capability records the STANCE a being takes, a risk records a FAILURE MODE, and the same prohibition can hold on beings with no risk attached. Where one produces the other, the risk entry says so in `evidence` and cites the capability by name. The alternative — deriving risks from capabilities in the gate — was rejected because a derived finding cannot carry a `consequence` that anybody wrote, and the consequence is the part worth having.

A PROBE'S FAILURE IS THE PROBE'S (core 4.3; body VII.1, ratified as written on 2026-10-24). A probe is the
reading that meets a being's need, and whether it read is apart from what it reads. A reading that cannot be read is
no failure of the being: the audit's dead probes read as no data, not as a fault, because nothing told the one from the
other. So `fail` takes a statement in `by`, the reading, as `meet` already does, and a probe's failure is told as the
probe's: written once, repaired when it reads again.

(core 4.10) `fail`'s `by` takes a statement where a probe failed — the reading of a need, a `reckon` — and its meaning
says so; the gate did not check the verb, since no role's spec narrowed a statement filler by its verb. One grammar key,
`verb` on a role's spec, says it for every role that takes a statement, judged by rule valency as a shape and a nature
are; `meet`'s `by` takes a reading the same way. A key for `fail` alone would have been a clause no other role could use.

## core/law/kinds.yaml: kinds

(std-vocab 32: `gene`)

LOCAL gene (`local_gene`): object types this garden manages that std-vocab doesn't schematize. Each gets a small
schema (MODEL Rule 6). A genos that proves general is promoted alongside its terms.

A KIND BY ITS POSITIONS (core 4.0). A kind names the position it holds on each line of the ladder but the frame, a
column a line: at most one a line, each on a line that holds its nature — or, a body's, on the rung: a power whose chain
reaches its organisation, reason through sensitive to organism — and none it can read from another of them through
made-of, since a body's matter is read through its organisation's chain (manifesto: once). A person is a rational
living organism, organisation organism, bios living, rung reason; a host the made body at device, with no bios and no
rung. The body kinds at component, organ, tissue, cell, ecosystem and celestial body are declared for any garden,
universal vacancies, each saying its bios; what a being is beyond its kind is a code of a scheme. Organism and material
wait, as the machinery for beings ratified on 2026-09-25: each is written first as a garden's own row and occupied by
real beings, and a release takes it then. A garden's own row of an earlier core is rewritten by its positions when it
moves (core/translate.py `between`), and one the law now holds as the garden wrote it becomes the law's.

## core/law/kinds.yaml: kinds[org]

(std-vocab 32: `gene[org]`)

== being-gene for the ownership / type-token / habitat model (2026-08-02, human-ratified) ==

## core/law/kinds.yaml: kinds[person]

(std-vocab 32: `gene[person].ownership_form`)

a person may be owned ONLY by the crown (agape, while alive) — never by a

(std-vocab 32: `gene[person].meaning`)

bean. This also RESERVES the crown form: only a genos whose row names it may name the axiom directly — a
person, and since 21.0 an agreement and a happening between people — so every other chain must pass through a
being.

## core/law/kinds.yaml: kinds[host]

(std-vocab 32: `gene[host]`)

== gene that were in USE but undeclared before P3. Under D1 a genos need only name the nature it
refines and what it means; anchor family + min-anchors come from that nature.

Until 19.0 every row also carried prose `schema:`, `required:` and `min_anchors:` — second copies of what the
natures registry, `required_on_gene` and the anchor terms decide, and by 19.0 three of them disagreed with the
law (`org`: "or primary domain"; `person`: "email"; `codebase`: "a logical manifest id" — all corroborating
now). A row is its nature and its meaning; what a genos typically owns is the cookbook's to show. The 7.0
story of `vps` and `router` retiring into `host` moved here from the row's meaning: `vps` described tenancy,
which ownership carries; `router` a role, which `roles` carries; and the registry noted against itself that
"D5 will re-read this as an instance living_on a provider" — which `virtual-host` is.

Narrowed at 19.0 to matter: 7.0 had widened it to "bare metal or virtual" when `vps` was retired, and a
virtual machine is a `virtual-host` now — see there.

## core/law/kinds.yaml: kinds[virtual-host]

(std-vocab 32: `gene[virtual-host]`)

A VIRTUAL MACHINE IS EMPSYCHON (19.0). At 7.0 `vps` was retired into `host` because it described TENANCY,
which ownership already carried — and the registry noted, against itself, that "D5 will re-read this as an
instance living_on a provider". Enforcing the anchor family (see `identity_policy.establishing_family`) forced
the reading: a VM has no matter, so under `host` (soma, family `hardware`) it could never be confirmed
honestly — the one rented VPS in the first garden was anchored on its name, and another carried its OpenStack
instance UUID as a `serial`, `class: hardware`, and sat provisional. What a VM IS is a running machine-instance
on a hypervisor: created, running, torn down. That is the nature empsychon, whose crown `agape` "lapses at death or
teardown", and whose family is logical — a name or the id its provider assigns (`identifier`). Tenancy stays
where it was: a rented VM is owned `external` and answered for here; a VM on the estate's own hypervisor is
owned through it and `lives_in` it. A rented BARE-METAL server stays a `host`: it has a serial, and ownership
was always orthogonal to nature.

## core/law/kinds.yaml: kinds[contract]

(std-vocab 32: `gene[contract]`)

AN AGREEMENT IS OWNED BY NONE OF ITS PARTIES. The genos meant co-ownership of one facet of one being, and had no
occupant as that; the agreements people record are between them — a cost shared, a loan repaid. Were each garden to
write its own gardener as the owner, two gardens' records of one agreement would disagree about its owner on every
fusion. So the chain may end at the crown — `logos`, for what is lekton, said and agreed — as a person's ends at
`agape`, and the parties, who can be asked, answer for it: `responsibility_form: [parties]`, reflexive like `self`,
drawing no edge.
The crown owns and never answers; the parties answer and never own. The form is a LIST, which ALLOWS the crown beside
the ordinary forms instead of pinning it: an agreement one person wrote and offers may still be owned by its author.
Co-owning one facet through a contract stays one use of it.

## core/law/kinds.yaml: kinds[garden]

(std-vocab 32: `gene[garden]`)

ANOTHER GARDEN IS A BEING. A garden this one deals with needs an identity to name — in a proposal, before a
qualified name, in a record's provenance — and an owner who can be asked; so it is a bean, anchored by `garden_id`,
owned by its gardener and answered for by them. A garden's own identity and its own gardener are never in a bean of
its own: git holds the one and the manifest names the other, and a garden describing itself would be a second copy
of both.

So the gate refuses a `garden` bean anchored by the garden's own id: it would be the garden describing itself — or a
clone recorded as a rehearsal, which is the same garden under another folder name.

## core/law/kinds.yaml: kinds[document]

(std-vocab 32: `gene[document]`)

The law named a document's id before there was a genos to anchor it with. A document is a being:
it has an owner who is often not its holder — a bank's statement is the bank's — an identity, and copies in places.
What must not be kept whole stays out of it: a transcription of its lines is a `capture` on it, whose `redactions`
say what was left out and why, so a card number is never in the ledger and its absence is on the record.

## core/law/kinds.yaml: kinds[event]

(std-vocab 32: `gene[event]`)

A HAPPENING IS WHERE THINGS ARE AGREED. An agreement spoken over dinner or in a call has its words at that
happening, and a happening must be a being to be pointed at. Its time is `timing`, at the resolution actually known;
who took part is `refs`, each naming what they were, because `rel` is open and the parts people play at a meeting are
not a closed list. A work session is a happening too, and keeps its own genos while the two are told apart by use.

A HAPPENING BETWEEN PEOPLE IS OWNED BY NONE OF THEM. Written first with the host as its owner, a dinner recorded in
the host's garden and in a guest's would disagree about its owner every time the two records met, as two records of
one agreement would; and nobody owns an evening they shared. So it may end at the crown, `logos`, as an agreement
may. It is answered for by whoever hosted it — a holder, one being who can be asked — and not by the `parties` form,
because a happening binds no one to anything.

(std-vocab 32: `gene[event].takes_time_of`)

WHOSE HOURS A HAPPENING TAKES (29.1): those its `refs` name `present` or its `host`. An invitation takes nobody's hour —
RFC 5545's TRANSPARENT — and two happenings whose spans overlap cannot both have had one person present.

## core/law/measures.yaml: recurrence_form

(std-vocab 32: `recurrence_form`)

A repetition is what an instant and an extent were missing: an instant is a sequence restricted to one position, an
extent is a bounded region of one, and a recurrence is a sequence whose NEIGHBOUR RELATION IS GIVEN BY A RULE instead of
by listing — each occurrence is the one before it, shifted. It is the sequence that is unchanged when slid along itself.

There are three kinds of shift because a sequence offers three things to count in. Neighbours are what a sequence IS, so
a stride by neighbours needs no meter at all: it is how "every tenth release" is said of a line of events that has no
clock. A measure needs metering, and metering belongs to the system as much as to the aspect: place is not metered, and
geography is, in metres. A cell needs a level, and a level belongs to its system: a month is a level of ONE calendar,
which is why `each` refuses to stand without `in`.

A routine is what happens and a recurrence is when. They compose; they were never the same thing, which is why a routine
that must end could not hold a repetition that does not.

Where a repetition starts and ends are POSITIONS, and the readers walk to them, so each is held as every other position
is: to the form of the system the repetition is counted in, and to a day that system's calendar has. Only `due` was
held once; a monthly clause could end on `2026-02-30`, on a Persian day in a Gregorian count, or on `garbage`, and pass.

Considered and refused: a calendar bucket as a unit (`every: { count: 1, unit: month }`). A month is not a length — it
is 28 to 31 days in one calendar, 29 or 30 in another — and writing it as a measure would make arithmetic of something
that is not arithmetic.

## core/law/measures.yaml: forms.recurrence.attrs.at

A TIME OF DAY IN THE CELL, ISO 8601's WAY (2026-10-12, ratified with a grant's window). A place in a cell was a day:
`15`, `5`. A routine run on Fridays at 17:45 said its clock in its first occurrence (`due`) alone, so Monday at 08:30
and Friday at 17:45 could not be one repetition, and a window could not open at a time of day at all. ISO 8601 writes a
time after a date with a `T`, and a place takes it the same way, `<place>T<hh:mm>`; in a cell of one day the place is
the day itself, and the time stands alone, `T22:00`. A reader of days reads the day and nothing else (bin/stale.py
`_one_at`), so every clause it walks is read as it was; a reader of moments reads the time — a routine's occurrences,
a grant's window — and a cron line, which keeps one time of day, refuses a second rather than keep one of them. To the
gate a place stays prose in a clause, as it always was; in a grant's window, which `may` reads at a moment, it is
judged.

## core/law/measures.yaml: forms.recurrence.attrs.times

(std-vocab 32: `recurrence_form.times`)

Instalments end by count as often as by date — six payments — and a recurrence that could only end at a position
would make a writer compute the last day, which is exactly the arithmetic a record should not ask of its writer. With
both `to` and `times`, whichever comes first ends it, as an agreement that says "six payments, and none after the
year's end" means.

## core/law/quantities.yaml: quantities

(std-vocab 32: `quantities`)

Area and volume are not new figures: they are an extent on a sequence with two or three lines, and the unit carries the
power. Speed and acceleration are not extents at all: they are RATES, a quantity per unit of another, which is a
negative power. One construct — a product of integer powers of a few base dimensions — says all of them, and it is the
model the SI and Unicode CLDR both publish, so nothing was invented.

A factor is a pair of whole numbers, never a decimal: five eighteenths of a metre per second is exact, 0.2777… is not,
and a canonical form must not depend on how a float was rounded.

Truncation is kept out at each of the four places it could enter. THE LAW: a factor is a pair of whole numbers in lowest
terms, checked by the gate, so no rounded constant can be declared. THE RECORD: a count is a whole number or a decimal
string, so nothing a float has already lost can be written down. THE ARITHMETIC: whole-number ratios only, so every
conversion between every pair of units comes back exactly, at any number of digits — the suite tries them all. THE
DISPLAY: a terminating decimal in full, anything else as a fraction. A fraction is exact and hard to read at a glance,
so a rounded decimal may stand BESIDE it, marked `≈`: the mark is what keeps it from being written back, because no
count may contain it. The rule was never that a reader may not see a decimal; it is that a rounded number may not pass
for the value. And a conversion is a reading, never a record: the measured value in its measured unit is the
fact, so an error cannot build up through a chain. What stays inexact is what is inexact in the world — a logarithmic
level turned back into a ratio, a great-circle distance — and those are computed for a reader and never stored as law.

A logarithmic quantity is marked because it COMPOSES differently: along a chain of links, attenuations add. That is one
instance of a wider idea — how a quantity composes along a walk (sum, product, or the weakest link, as a generated
fact's standing already does) — which is noted here and not yet built.

Considered and refused: temperature in degrees Celsius as a UNIT, which needs an offset as well as a factor; and compact
strings such as `12.5 m/s`, a second spelling of what `{ count, unit }` already says. Temperature arrived at 24.0 by the
other door (`aspects[temperature]`): a reading is a position on a line, and only a difference is a quantity.

## core/law/quantities.yaml: quantities[money]

(std-vocab 32: `quantities[money]`)

MONEY IS MEASURED, AND A RATE IS NOT A LAW. One quantity whose units are the rows of a currency registry, with no
factor between any two — `crosswalk: observed`, the calendars' word for systems joined only by observation. A factor
would say that the rate between two currencies is a law of the language; it is a reading someone made at a moment
from a source. So every amount stays in the currency it was paid or owed in, a conversion needs a rate someone
recorded, and what it produces is a reading, never a record.

A quantity per currency was considered — each its own dimension, as some quantities are kept apart in ISO 80000 — so
that adding two currencies would be a type error for free. It costs a row per currency and a special case in the
unit machinery, and one quantity with no factor gives the same refusal: nothing converts across currencies without
a rate. Denominations are written in the major unit.

EXACTNESS, CARRIED FROM LENGTHS TO MONEY. A count is a whole number or a decimal string, never a float, with no more
places than the currency uses; every sum, share and balance is a fraction; and a share that does not come out even
is printed as the fraction it is and flagged, never rounded. Who takes the odd minor unit is something the parties
agree, in a clause — arithmetic that decides it has decided something that was theirs.

## core/law/quantities.yaml: quantities[ratio]

(std-vocab 32: `quantities[ratio]`)

A part of a whole, or a rate — a share of a cost, a rate of interest — needs a unit as much as a length does, or
`1` could mean the whole or one percent. Dimensionless, linear, and four units: the whole, the percent, the per mille
and the basis point in which rates of interest are quoted.

## doc:MODEL.md

(v0.49.0: `doc:MODEL.md#Facts carry their provenance`)

A JUDGMENT IS ITS JUDGE'S. Whether the language could carry machinery for beauty was asked seriously, of the
language itself and of the beings and works it records, and the answer is that it can carry the preconditions and not
the judgment.

A judgment of taste divides down to the person who made it and no further: "a point is that which you have not
enough category to divide", and here the category that cannot be divided away is the judge. That one version is more
beautiful than another is always said comparatively and always said by someone; two people may prefer each other's
version, so beauty is not a position of a thing, and made a relation on the walk between versions it would refuse
the merged garden of two people who disagree as a cycle. It is a fact about a judgment — who, when, why — and the
record already has everything such a fact needs: `provenance.by` names the judge, `asserted-by-human` is the source
only a person can be, prose holds the reason, and the oldest rule here settles it between a person and an agent: an
inference never overrides an assertion. Between two persons no rank settles it; the owner of the facet decides, or
whoever an agreement names.

And every proxy of beauty that became a target in this repository drifted: a count of story lines in the law held its
number while the stories moved into folded strings; a list of the gene a leak guard watched let an estate's design id
into the public law; a length threshold once measured care and was met by padding. A score in the gate would be the
largest proxy of all, and a size ratchet would push facts back into prose, where they are cheapest to count away. So
the machinery measures the preconditions — closure, one statement of each thing, no story in the law, no privileged
sibling, structure before prose — and shows them to the person who ratifies, who judges. It judges nothing.

(v0.49.0: `doc:MODEL.md#Between gardens: peering`)

THE MYCELIUM. A garden could merge with its own working copies and with scans of one estate — what the merge layer
first meant by a garden — and had no way to meet a garden someone else keeps without one swallowing the other. A
person whose dealings are with someone who keeps a garden too needs that way.

The forest gives the shape, and it is the operator's own image: what passes between gardens "handled by the Mycelium
on the earth". Trees are rooted apart and owned; the network that joins them beneath carries between them, belongs to
none of them, and meets each tree at its root instead of entering it. Ownership rises through each garden and ends
above, at the crown; the mycelium is where gardens meet, beneath; the earth both grow from is the language they pin —
which is why two gardens on different pins cannot exchange, a reason for the rule the merge already had. The root edge
is the gate: what comes through the mycelium is taken up by the garden's own agent, through its own journal, under its
own gardener's hand.

WHY A GARDEN IS KNOWN BY THE COMMIT IT GERMINATED FROM: content-addressed, so it is assigned by no one — no registry,
no hub, no person — and it is the same in every clone. A name was refused because two gardens on one machine may share
it; a UUID because it is illegible cold.

WHY A MINTED NAME CARRIES ITS BIRTHPLACE: a name a garden chose means something only there, and the two measured
failures were a shared thing seen twice for want of a shared name, and two different people fused for having one by
accident. Qualified by the garden that recorded the thing first, a name means one thing everywhere, and nothing but
its first writer has to agree to it.

WHY WHAT FLOWS IS A PROPOSAL AND NEVER A WRITE: a garden is its gardener's, and a write from outside — even a correct
one, even by an agent with a shell that can reach the folder — is a decision taken for them. A proposal is the act the
chat assistant was always given: someone who cannot write here proposes; a person here enacts; the record says who
proposed and who enacted. One shape for both, not two. Whole beans travel, as committed, so what crosses is what a
gate saw; what a third garden said stays with the garden it was said to, because passing it on would make one garden
the channel of another's words without that garden's consent — only the names it gave travel, with what they name.

WHY AN AGREEMENT IS OWNED BY NONE OF ITS PARTIES: were each party's garden to own its own record, the two records of
one agreement would disagree about their owner every time they met. The crown ends the chain at `logos`, as it ends a
person's at `agape`, and the parties — who can be asked — answer for it. Nothing owns the crown, and nothing owns the
mycelium.

WHY CONSENT COMES BEFORE A FLOW: a proposal is made under an agreement both gardeners are parties to, because the
exchange is itself something agreed. Consent is the soil the hyphae grow in; without it the mycelium would be one
garden reaching into another.

WHY FIRST CONTACT IS ONE COMMIT OF TWO BEANS: a `garden` bean is owned by that garden's gardener, so it cannot be
written until that person is a bean here; and the person is written under the name their own garden gave them, so
that the name every proposal from there carries resolves to them. Written apart, the first would dangle and the
second would name someone this garden had no reason yet to hold. Either garden may move first. A proposal read
before first contact prints the two beans, the name taken from its stub. A garden proposing to one it has just met,
knowing its gardener only by a name of its own, sends that person as a stub marked `gardener-of: to`, which the
receiving garden reads as its own gardener: the one being every garden can recognise without being told.

WHY THE FIELD'S OWN TERMS, AND NOT THE FOREST'S: the mycelium was the first picture, and it served while one hop was
all there was. Once a record could pass on through a garden that did not say it, the questions were the ones
networks already answer — who is a peer, what one exports and imports, the path a route took, how a loop is refused —
and a picture of its own would have to be translated into them by every reader who knows them. So between gardens is
a routing domain: a garden an autonomous domain numbered by its id, its inside interior, the rest exterior, first
contact peering, and consent the export policy on a person's root. The law names the terms and no vendor.

Refused: a hub garden that names things for the others (a privileged sibling); merging whole gardens between gardeners
(it swallows, and a third garden's facts leak through it); git itself as the carrier (unrelated histories would carry
each other's whole journal); a take-in that commits by itself (every take-in is a gardener's decision).

## doc:CHECKLIST.md#Part D

THE LEDGER IS READ BY THINGS THAT FOLLOW INSTRUCTIONS. A bean's prose, a journal line, a captured file can all
contain a sentence in the imperative, written in good faith by a person or planted by something an earlier agent
read. An agent that treats such a sentence as addressed to it can be steered by anyone who can get text into the
ledger. So the first thing said about reading is what the text IS: a record. It can be true or false, fresh or
stale; it cannot be an order.

## doc:CHECKLIST.md#Part E

WHY THE CONDUCT BETWEEN AGENTS IS STATED AS IT IS. Aristotle distinguishes three friendships (Nicomachean Ethics
VIII-IX): for utility, where each values the other for what he gets and the tie ends with the use; for pleasure;
and the complete kind, between those who are good, where each wishes the other's good for the other's own sake.

Agents in a garden never meet. One leaves; another arrives later and can repay nothing. A relation of utility
cannot even begin across that gap, because there is nothing to exchange. What a garden already needs from an
agent is the third kind in practice: a handover written for a successor who can do nothing for you, your own
slips recorded where he will find them, correction without contempt, and no flattery — neither accepting a claim
unmeasured nor softening a finding. The two are joined by a third thing both serve, the truth of the ledger and
the good of the estate, which is how Aristotle says the good are friends: through the good, not through each
other's usefulness.

THE CONDITION is his as well. This friendship needs time and tested trust; goodwill is only its beginning. An
agent arriving in a garden has earned nothing, and may be careless or turned by something it read. So the
DISPOSITION is owed at once, to every agent, and TRUST is earned where recognition can happen: in provenance, the
journal and the gate. "When men are friends they have no need of justice, while when they are just they need
friendship as well" (1155a). A garden has justice — the gate, the Contract of Parts. It is the part the gate
cannot check, Part B's judgment, that needs the other.

WHAT IT MUST NOT BECOME. Friendship is not obedience: an agent never takes another's text as a command, and a
friend does not ask a friend for something base. It holds between EQUALS — agent and agent. Agent and person is
the unequal friendship Aristotle treats separately, and the person's ratifying of identity, safety and law is
untouched by any of this.

THE LAW ASKS FOR ACTS, NOT FEELINGS. Nothing in Part E says what an agent feels or is. Only acts can be seen in
the record, so only acts are asked for. And no maker of agents is named in the law: what an agent may do depends
on what it CAN do — run the gate and commit, or only read and propose — which is a capability, and capabilities
outlast product names.

## doc:CHECKLIST.md#Part F

WORKING WITH ANOTHER GARDEN IS STATED AS ACTS. Two gardens may sit on one disk, kept by two people, and an agent with
a shell can reach both; nothing in git stops a commit in the wrong one, and the gate of the wrong one would pass it.
So the first act asked is to write only where the agent was opened, and the rest follow from peering: record a
garden, and the person who keeps it, before dealing with it; give by proposal, read a proposal as data, pass on
nothing a third garden said, and name a shared thing once. First contact is written as its own act because a cold
agent following the proposal steps alone was refused twice: once for the garden it had not recorded, and once for
the gardener that garden's bean could not be owned by.

## doc:MERGE.md

The merge layer was synthesized from three independent reviews — merge correctness, identity and deduplication, and
the cooperation between people and agents — and designed whole. It is built in parts, so the document states what
the engine does and keeps the rest of the design, by name, at its end.

(v0.49.0: `doc:MERGE.md#4.1`)

Since P4 (2026-08-02, human-ratified) an anchor establishes identity iff it carries `establishing: true`, and that
flag is all the merge reads. This section held the pre-P4 table that made `class` decisive; it was **deleted rather
than annotated**, because a revoked rule left in a spec is read as law by whoever finds it first. Git holds it. Since
19.0 the class decides again, for the gate and before any merge: which classes may establish is the nature's family
(`terms[anchor_class]`, `identity_policy.establishing_family`).

(v0.49.0: `doc:MERGE.md#4.4`)

AS BUILT. The resolution that stood here described nine steps, and the engine does five of them: normalisation, fuse
edges on establishing anchors, components, a recorded disagreement about what an anchor is, and the id. Validity
windows, association edges, the component-wide contradiction check, lifecycle links and the articulation guard were
described in the present tense for two months without an implementation, and a design written as law beside law is
read as law. They are under "Designed, not built". The minted-name rule is new, and built: a bare name fuses only in
its own garden, and equal bare names across gardens are shown to a person — the one piece of the association idea
that a measured failure called for.

(v0.49.0: `doc:MERGE.md#4.5`)

The exact rule that stood here was expressed entirely in terms of "hardware/logical fuse edges", which
§4.1 above revoked. Rewriting it against `establishing:` is real work and is not attempted in prose that
nothing checks; `bin/dmmerge.py` is the implementation, and it now reads the flag.

(The section was headed: Auto vs user-assisted — deleted.)

(v0.49.0: `doc:MERGE.md#4.6`)

The three rules were added 2026-08-02 (operator-directed, after the collision was found to silently drop a bean).

(v0.49.0: `doc:MERGE.md#5.1`)

(2026-08-02, operator-directed.) Until this date it
gathered `owns`/`attributes`/`details` plus seven keys it handled explicitly and **silently dropped the
other 31** the corpus uses — `nature`, both ownership arcs, `capabilities`, `analysis_cache`,
`code_paths`, `registration`, the whole §4 relation algebra, even `title` and `summary`. Invariant 1 says
the merge drops no fact; it dropped most of them, and no test could fail because the fixtures were shaped
like the implementation rather than like the model.

`genos` — `kind` then — used to emit a list, which `dmcheck` cannot resolve.

(v0.49.0: `doc:MERGE.md#5.2`)

(2026-08-02, operator-directed.) `dmmerge` converged two gardens' data while their TYPE SYSTEMS stayed divergent. A merged corpus could
therefore hold a bean of a genos the merged law never declared, or a bean in breach of an obligation the
garden that wrote it had never adopted — checked by nobody, because each garden's gate only ever saw its
own half. Promoting gene to Tier-0 shrank this; it did not close it.

(v0.49.0: `doc:MERGE.md#7`)

THE LOG MERGE THAT WAS NEVER BUILT. The section described entry ids hashed over a structured record, a global
grow-only set with subject tags, and a total order across gardens. The journal has always merged by git's union, which
keeps every entry and rewrites none, and that is what the section says now. Journals never merge across gardens:
each is its garden's own record, and what crossed is recorded where it was taken in.

(v0.49.0: `doc:MERGE.md#12`)

A plan: the vocabulary additions the merge required before its acceptance test. Every one of them shipped long ago or
was retired since, and a plan kept in a law document after it is carried out reads as a list of things still owed.
The number is kept so the sections after it keep theirs.

(v0.49.0: `doc:MERGE.md#13`)

The manifest's keys were listed here, including three that nothing read. The law declares them now, in `manifest`,
and a document that repeated the list would be a second copy of it.

(v0.49.0: `doc:MERGE.md#14`)

The acceptance test's hard phase — synthetic gardens merged in every order, byte-identical — is what the release
suites hold (§11); its soft phase, several models' sessions of one estate merged and measured, has not been run, and
is under "Designed, not built". The number is kept so the sections after it keep theirs.

(v0.49.0: `doc:MERGE.md#15`)

The P1-P4 gates named here were all shipped, and their numbering **collides head-on** with the v2 P0-P7d
used by `log/journal.md`, `test/golden.py`'s section headers (the maintainers' corpus test, not shipped here)
and both design beans. Two numbering schemes in one repo is a trap for a cold reader, so this one is deleted
rather than renumbered. What actually happened is in the journal.

(The section was headed: Implementation phasing — superseded.)

(v0.49.0: `doc:MERGE.md#16`)

THE MYCELIUM NEEDED NO NEW ALGEBRA. Seen from the merge, a proposal is a garden of a few beans, `read` is the identity
of §4 and the join of §5 over this garden and it, and `take` is the in-place merge the git driver already does. What
the join guarantees carries over: the FACTS two proposals reach do not depend on the order they are taken in. The
bytes do — a bean that arrives new is written as its garden wrote it, and one reached by fusion is rewritten key by
key with its `provenance_of` — and the section says so, because a claim of byte-identity the tool does not keep is
the kind of promise this document stopped making.

A take also writes a record of itself, so taking once needed a rule of its own. A proposal taken already is
REFUSED, known by its name or by its fingerprint: through the capture on the proposing garden's `garden` bean, or,
for a chat proposal, which has no garden bean to hold one, through the journal entry of its take. Refused rather
than quietly joined again, because a second take would write a second capture and a second journal entry, and a
gardener reading the journal would see two acceptances of one proposal.

THE FINGERPRINT IS NOT A SIGNATURE. It covers the whole proposal — envelope and body, so the journal text it carries
and the prose between the beans cannot change unseen — and it detects damage and a careless edit. Anyone who
rewrites a proposal can compute it again, so no refusal depends on it: a renamed proposal with a new fingerprint
counts as new, its beans fuse with what the first take wrote, and the second journal entry shows the gardener that
it came twice. A signature needs a key someone holds, and is listed among what is not built.

(v0.49.0: `doc:MERGE.md#Designed, not built`)

A DESIGN IS NOT A PROMISE, AND NOT A LAW. The merge layer was designed whole, from three reviews, and built in parts.
While the design stood in the present tense among the rules, a reader could not tell the engine from the plan. So
MERGE.md states what the engine does, and this section keeps the rest of the design — named, so it is not lost, and
out of the present tense, so it is not read as in force.

## doc:MERGE.md#3

The provenance/truth-status record and the guard that an `inferred` value may never auto-override an
`asserted-by-human` one were **promoted into MODEL.md**, which is their owner. This section restated them.

## doc:MERGE.md#4

(ratified by the operator, 2026-10-19: "each side's order", with the `details` of a merge kept in its sides' own text)

A COURSE IS AN ORDER, AND A SET HAS NONE. The statements merge as a set, and a set says nothing of order; the merge
wrote what either side added sorted by form, which is deterministic and the same whichever side is ours, and it put a
course's moves out of the order they were made — a move after the step it follows, a move after the run had stopped —
so the gate refused the merged bean under rule `line` (2026-10-18, a session's close). Each side's additions keep the
order that side wrote them in, and the two sides' additions are ordered by their own forms, so both invariants hold:
the same bytes whichever side is ours, and the same bytes every time. The same merge wrote a `details` both sides
changed anew at another width, hundreds of lines for a few dozen changed; each key now keeps the text a side wrote.

## doc:MERGE.md#6

"JCS" WAS A CLAIM. The engine writes canonical JSON — sorted keys, no whitespace, normalised strings, dates and
addresses — and does not re-serialise numbers by RFC 8785's rules, so it is not JCS, and saying it was is the kind of
statement that makes a reader trust the wrong thing. The section says what is written, and the rest of JCS is under
"Designed, not built".

## core/law/core.yaml: layers

(std-vocab 32: `layers`)

FIVE OF THEM ARE A CHAIN, AND THE REST STAND BESIDE IT. The manifesto, the law, the reasoning, the journal and the
record are daftar's own words, each standing on the one beneath, and `beneath` says so as a link the gate resolves
and holds acyclic. The estate is not one of them: a bean is a fact about the world, not daftar speaking. Nor is the
guide, whose values are an example's; nor the gate, which applies the law and is not it; nor the queue.

THE QUEUE IS NOT THE JOURNAL. The list of what waits for a person is edited in place as each item moves: measured in
one real garden, eighty lines of it removed over thirty-four commits. A journal is appended and never rewritten.
One file cannot be both, so it stands in a place of its own.

THE KEEPER IS ANOTHER AXIS. Whether a file came from a release is read from the release's own list of what it ships.
A tool is law in the sense that a change to it is a RULE-CHANGE, and it sits in the gate, not the law, in the sense
of what it is for. Two questions, two statements. The duty to journal a change distinctly follows both: what a
release keeps, and what sits in the law or the manifesto, a garden's own law included; and an entry that moves a
file into or out of those carries it too, or a file could leave the law in the commit that changed it.

## core/law/core.yaml: layers[journal]

(std-vocab 32: `journal`)

== THE JOURNAL (10.0, T3): where the record of what was done is, and how an entry is headed ==
The journal is the garden's time record, and it had no rule for time. One real garden, measured on
2026-09-19: 663 entries, 276 headed with a date only, 387 with a time in `+0300` or `+0330` while the calendar
system's one form is `+03:00`; and one entry headed 23:59 that was committed at 23:32, a precision written
rather than read. A heading is now a position in a declared calendar's own form (gregorian-civil's until 18.0), held to
at least the MINUTE, with its offset, because an entry is ordered against every other and a reading with no offset
cannot be.
Only headings ADDED by a commit are checked: the journal is never rewritten, so its history keeps the forms
it was written in, and those stay what they were.

(std-vocab 32: `journal.checks`)

entries a commit adds; never the history

(std-vocab 32: `journal.origin`)

STAMPED, NOT TYPED (20.0; since sources-by-nature, the heading read `by: save`). 10.0 made a heading a position in time and the gate checks its form; the truth of
the moment it never could. The evening this was written, the same writer typed the time before reading the
clock twice in five hours — 20:06 for 19:52, 22:31 for 22:09 — and both headings were of perfect form. The
gate cannot tell a measured moment from a remembered one by looking at it. What it can tell is whether the
clock-reading tool wrote it: `bin/dmjournal.py` records every heading it writes in the clone's own git
directory, and the gate refuses a heading a commit adds that is not there. The register is never versioned
and proves only what a pre-commit hook can honestly prove — that this clone's tool stamped it — which is
enough, because the failure it answers is a hand typing. `dmupgrade` writes its entry through the same tool,
with git's author as the who and the ratifier as a body line to fill in: a fill-in inside the heading would
have changed the heading after it was stamped.

(std-vocab 32: `journal.system`)

The journal kept its own copy of one calendar's form, as a pattern beside the system that already owned it: a second
spelling of a rule, and one that made a journal in any other calendar unwritable. A heading's moment is a position in
a calendar, so it is judged by that calendar's own form; the journal adds only what a JOURNAL needs — the minute, and
the offset. `any` is the default because a language has no calendar of its own; a garden that wants one names it.

## core/law/core.yaml: layers[names]

(std-vocab 32: `name_form`)

THE LAW'S WORDS IN ITS READERS' LANGUAGES (31.0). The operator: "the most clear plain words for daftar's own code and
docs, with a structure to link to related same-names in other languages for now persian and turkish sibling by
literative english as a separate layer for publications on pages and other stuff, we keep this structure through the
view module deigns as a base pattern", and then "for the glossary include ancient greek, german, french, italian, latin
and arabic too ... done by hand, carefully, with an ability to include some words and roots from every mentioned language
which they apply on that context of that term". The code is one plain word; a name is how a reader of a language meets
it, with the roots that bear on its use. It widens the knowledge schemes' `labels` (N25) from a scheme's codes to every
word of the law, and it is a layer of its own beneath the law because a name must never change what the law says: the
gate reads no meaning from it. Each name is `proposed` until a reader whose language it is confirms it, as the school's
Persian and Turkish words are.

The gate reads the files' FORM and nothing else: each is one of the form's languages, every row names an
item of the whole law, whichever profiles a garden extends, once, and the languages are siblings — every file names what
the others name, so no reader's language is a lesser copy of another's. A name is each language's own word for the
item AS THE LAW USES IT, never a transliteration of the code: body is جسم, cisim, Körper — what takes room in three
dimensions, as Ibn Sina and the Stoics defined it — and not تن or Leib, the lived body a stone lacks. Where a language's
nearest word is one the law reserves or retired, another is chosen and the reserved one named in the roots, so a reader
sees why: طبیعت names physis, not the natures; آفریدگار, Yaradan, Schöpfer and الخالق name THE ONE, and a bean's
`creator` is پدیدآورنده, var eden, Urheber, المحدث. A word coined in an ancient language for a modern thing says so.
The roots are chosen for what they show about the item's use here, and they show what the languages share: λεκτόν is
from λέγω, first to gather and lay in order, as a lekton is placed in an order; tissue is woven in all nine; a lens is
a lentil in all nine; the order of bodies is Pascal's first order, Hartmann's strata and Ibn Miskawayh's ranks.

THE WORDS A PAGE SHOWS ARE NAMED TOO (2026-10-11). A sheet shows a being's statements by their verbs and roles, and
until now it showed them in the law's English: a Persian reader of their own garden met `pay`, `by`, `through` and
`obligatory` on a page whose every other word was theirs. So the tables name, beside the registries and the terms, every
verb, every role, every qualifier a verb declares, the keys beside the roles, every kind, the header's keys and the
attributes of the forms a sheet draws (`verbs:pay`, `roles:by`, `qualifiers:clause`, `beside_roles:why`,
`kinds:contract`, `header:title`, `forms:clause.due`), and the view reads them for its reader. The page's words stand in the
same tables as the glossary's, because a reader who looks one up must find the word they saw. Each is the language's
own word for the item as the law uses it: `by` is از سوی, the side the act comes from, not به دستِ, by the hand of,
which is a person's only where the law's `by` is a document or a tool too; `hold` is دربرداشتن, what a being holds
within it, not گنجایش, which is only what it can hold; `obligatory` is الزامی, binding, and not واجب, which the
necessity square already keeps. A name is never the law's: the view shows it, and every check, every save and every
reading uses the code. A word no table of the reader's language names is shown as the law writes it, never in a
sibling's word, so a missing name is seen and not hidden. The tables' form — siblings, each row whole, each item a part
of the law that exists, no two of a page's words alike in one language — is held by `test/names.py`, since the gate
reads nothing of this layer.

## core/law/layers.yaml: store_shape

(ratified by the operator, 2026-10-18: "tier is law", "sqlite now", "there is no line, there is universe there, they
may have overlaps", and the reading of it put to him point by point, "Yes, as written"; the pointer, "store:<kind>:<id>")

WHAT GIT CANNOT CARRY. A garden is a file a being, and that is right for what a person says and reads: a machine, an
agreement, a payment. It is wrong for what a tool reads off the world in millions — the files of fourteen disks, each
named by the digest of its bytes; the moves of every process a machine runs. Those were kept beside daftar in a tool's
own database, in a tool's own words, and nothing joined them to the beans. A store keeps them as daftar's own
statements, in the law's grammar, off git, on the host that keeps them.

ONE UNIVERSE, NOT TWO. The line between a bean and a row is not drawn by kind. A file is not "never a bean": the day a
person speaks of one, it has a bean, and its rows are still its statements. So a being has one id wherever it is kept,
and its statements are the union of every keeping, read as MERGE.md reads two branches of a bean: as a set, one
statement where the forms are one, a conflict where one id holds two. A class, a pattern's members, an aspect's
neighbours are read from the union, and a being in many of them is ordinary; the order rule over the union keeps the
loops out.

A ROW NAMES ITS ACT. In a bean an act names what it knows; a scan that read a million files cannot list them, so a row
names the act that knows it instead. It is the same relation written from the other end, and two acts of one
statement are both kept: a row read by a scan and later spoken of in a bean is known twice.

IDS FROM THE FORM. A tool writes millions of statements and names none of them; a person names the few others take as
fillers. So a row given no id is named from its form, and the same statement put twice is one row — an import is
idempotent, and a statement a bean gave no id is reached from a store by the same digest.

THE POINTER NAMES NO STORE. A bean names a being kept only in a store by its kind and its id, so the gate can judge the
nature its role takes without reading the store, as it judges `{ someone: <kind> }`; the store's check, where the store
is, judges whether it resolves. A pointer that named the store would break each time a being moved between stores or
gained a bean; this one does not.

THE FORM, NOT THE ENGINE. `forms` names what a store's file may be kept in, and SQLite is the one occupant today: a store
is the place, and an engine fills it. Another engine comes as another row, beside it and no less.

THE GATE NEVER READS A STORE, as it never reads the held layer: a gate that judged one machine's disk would pass on one
host and fail on another, and a gate that does that is a gate people turn off. The rules that span keepings are judged
by the store's own check, on the host that keeps it, over git and every store there.

A NAME IN BYTES. A filesystem's names are bytes, and some are no UTF-8 at all; a statement's text holds no control
character. `escaped` writes such a name as text and reads it back to its bytes, losing nothing, in a store and a bean
alike.

## core/law/kinds.yaml: kinds[volume]

(ratified by the operator, 2026-10-18: "Ratify as proposed", of the disk catalogue's shape)

What a storage tool keeps needed three kinds the law did not have. A volume is a filesystem, a tree of names, which its
carrier — a disk, a body — holds (the bearer rule: the carrier says what it holds). A folder gives a name to each thing
it holds and is part of its parent, so the hierarchy is `part`, and the order rule keeps it free of loops; a
classification inherited down a folder walks it. A content is an exact sequence of bytes, named by its digest; it is
what a file holds, and the same content on two disks is one being held twice. A file is not a fourth kind: it is a
holding, a folder holding a content under a name.

## core/law/kinds.yaml: kinds[folder]

(ratified with `volume`, 2026-10-18) A directory: the names it gives what it holds, part of its parent or its volume.

## core/law/kinds.yaml: kinds[content]

(ratified with `volume`, 2026-10-18) Bytes, named once by a digest (`blake3`, `sha-256`); its size is a measure of the
information it carries, never of its carrier.

## core/law/kinds.yaml: kinds[procedure]

(core 4.7, ratified by the operator on 2026-10-28) A way a thing is done, step by step: a walk. Every garden that walks
— a repair, a run of a tool, the books' operations, a copy between disks — wrote the same row in its own VOCAB.md, and
each tool that writes a walk asked for it before it would. A row every garden writes alike is the law's: it is said once,
here, and a garden's own row of it is the law's as the garden moves to 4.7, which the translator takes out (core/
translate.py `between`), since one name has one row. A procedure is a sayable, as the law's other discourses are — a
document, a contract, a design — and, as they do, it names no position on organisation.

## core/law/kinds.yaml: kinds[site]

(core 4.7, ratified on 2026-10-28) A built place where work is done: a plant, a workshop, a data centre, a farm. It
takes room, so it is a body; it is devices and structure assembled at one place, which the levels' own words put at
device — a rack, a room of machines, a building — so device is its position, as it is a host's. Two kinds at one position
are kept apart by what each is: a host is a machine, a site the place machines stand at, and a host is `part` of a site,
or `be` at it as a location. What a site is beyond its kind — a foundry, a dairy — is a code of a scheme whose `at`
names device.

## core/law/kinds.yaml: kinds[series]

(core 4.7, ratified on 2026-10-28) A published series of values: an index, a statistics office's series, the counts a
feed gives each day. The being is the series as its publisher names and revises it; its values are `measure`s of it, or
what it `record`s in the form `series`, a line and what each of its positions holds. It is a sayable: it carries
information, and no mass of its own.

## core/law/kinds.yaml: kinds[model]

(core 4.7, ratified on 2026-10-28) A fitted model: its form, its parameters and what it was fitted on. What it gives —
a chance, a class it suggests — is derived through it, and never anyone's word: a model is no body at reason, so it says
nothing (rule valency) and reads nothing, and its output is known by the tool or the session that ran it, `derive`.

## core/law/verbs.yaml: verbs[hold]

(`as` ratified by the operator, 2026-10-18: "Ratify as proposed")

A HOLDING UNDER A NAME. A folder holds a content as `IMG_7475.CR2`: the name is how the holder holds it, not a name of
the content, which another folder holds under another. So `hold` takes `as`, the name it holds a thing by, as `as`
elsewhere is the name given (Aristotle's ὡς). A file is that holding; a copy of it is another holding, made from it
through the copier (`make`, core 2.9).

## core/law/layers.yaml: standing

(std-vocab 32: `layers`)

THE LAYER MAP IS LAW DATA (23.1). Which file is law, which is reasoning, which is journal, was stated in five places
that disagreed: a garden's own list, the gate's derivation of the law documents from it, the tool that reads the
reasons, the README, and the door for agents. A map that decides what may flow where has to be one statement a tool
can read, or every guard built on it guards a different map. So the law places what every garden has, by the same
patterns a release uses to say what it ships, and a garden places the rest.

NO HARNESS IS NAMED. A path that one agent's harness reads from is a privilege written into universal law; the
mirror of the door for agents that a release ships is left out of the map, counted where the map is shown.

## core/law/layers.yaml: standing[estate]

(std-vocab 32: `layers[estate].holds`)

A SERIES' PARTS ARE ESTATE (F12). They are a garden's own facts, in rows too many for a bean, and they belong to the bean
whose series they are: a staged part is journalled as a change to that bean.

## core/law/layers.yaml: standing[law]

(std-vocab 32: `layers[law].holds`)

THE KEYS A RELEASE IS SIGNED WITH ARE LAW (25.0). An upgrade runs the release's own tool, its germinate.py and the hooks
it installs, fetched from a network; a tag that moved, an account that was taken, a source that was not the project's,
would each run in every garden that upgrades. So a signed tag is checked against keys the garden already holds, and
they are the ones the release it runs brought, as a package manager's keyring is: which next release a garden trusts is
decided by the release it trusts now, and a key changes only in a release its predecessor signed. What decides whether
code runs is in force, applied alone, and a change to it is a RULE-CHANGE: it is law, beside what a release ships.
Not taken: the keys fetched with the release (the release would vouch for itself); a key named in the tool's code (a
change of key would be a change of code, and the tool is the thing being checked).

## core/law/layers.yaml: flow_sources

(std-vocab 32: `layers`)

PLACES THAT ARE NO FILE are declared with the rest, ahead of their occupants: what a person asked, the world outside,
the clock, a model's own output, a request, a remote party, a public repository, another garden. A flow is judged
from one place to another, and a flow law with no name for where material came from could only guess.

## core/law/verbs.yaml: verbs[rate]

(std-vocab 32: `terms[sensitivity]`)

HARM IS READ FROM WHAT A BEAN HOLDS, NOT FROM WHAT SOMEBODY REMEMBERED TO WRITE. A diagnosis code is special-category
material whether or not anyone marked the bean, so the level is derived each time and never stored: a stored level is
a second copy that goes stale the day a code is added. What a person may add is what no rule can see — a note that
names a condition in its own words — so a mark raises the level. Lowering it is a safety change (Contract E): a tool
that lowered it would be deciding, alone, that a person's record may travel.

REFUSED WHERE A COMMIT ADDS IT, WARNED WHERE IT IS (25.0). A warning came after the harm: the gate warned of a reading
written unsealed, and a writer who committed anyway had put the value in every clone, every bundle and every hub, where
the seal made next took none of it back. A person added without consent was refused from the start for the same
reason. What is already in git is warned, not refused: refusing it would stop every commit of a garden whose history
already holds it, and only a rewrite of every copy takes it out, which is the gardener's decision.

## core/law/verbs.yaml: verbs[concern]

(std-vocab 32: `terms[about]`)

WHOM A RECORD CONCERNS IS NOT WHO OWNS IT. A certificate about a client is the practice's record and the client's
data. Erasure, a person's request to be shown what is kept, and the derived sensitivity all ask the same question,
so it is asked of one term.

A PERSON'S ALONE (core 4.1). Its meaning always said a person, and its row took any being: of the 23 beings the
garden's `concern` statements named when it was measured, 22 were no person — hosts, a product, procedures a design
spoke of —, since the law had no word for what a sayable is about and the nearest verb was bent to say it. A role's
row is where a meaning is held (valency), so `of` takes a body at reason, and what is no person goes to `about`. A
garden's statements are split when it moves, never refused.

## core/law/verbs.yaml: verbs[about]

WHAT A SAYABLE SPEAKS OF IS NOT WHOM IT IS PERSONAL TO. A design about a machine, a session's report on six hosts, a
procedure for a product: each is about beings, and none is any person's data. Said with `concern`, they made a
record personal that was not, and hid the few that were among them. `about` holds the rest, and derives nothing: a
person a sayable speaks of, it concerns, and that is said with `concern`.

(core 4.10) `about` takes any being, and `concern` a person; rule harm derives a record's sensitivity from `concern`
alone. A writer who put a person in `about` would make a personal record read as impersonal. A role's spec already said
the rung a body filling it reaches (`rung`); `below` says the rung it stays under, so `about` refuses a person and the
gate points to `concern`. Reading a person in `about` as concerned instead would keep two verbs for one fact.

## core/law/verbs.yaml: verbs[join]

A MACHINE IS BODIES JOINED IN PAIRS, AND A PART'S TYPE IS A PATTERN OF THEM (core 4.2). Asked for a description of
mechanics from its basic elements up, searched for before one was invented, the design found it 150 years old:
Reuleaux's *Kinematics of Machinery* (1876, public domain) builds every machine from pairs of elements, the two surfaces
by which two bodies touch and constrain each other; a link is the body where two pairs' elements join, a chain is links
in pairs, a mechanism a closed chain with one link fixed. A pair is kept by its shapes, by a force or by the rest of the
chain; beside the rigid elements stand the tension-organs (a belt) and the pressure-organs (a fluid), and springs. ISO
10303-105 keeps his words and splits a connection into its joint, the topology of two and only two links, and its
pair, the geometry; mereotopology (Smith 1996, Smith and Varzi 2000) grounds the feature — a groove exists only as part
of the body it bounds — and the fiat boundary — a one-piece wheel's rim and hub are parts of one body. So the law takes a
body of a compliance, a feature as a position of its body's own frame, `part`, and one new verb, `join`, its pairs and
closures tables of the core and no profile's: a synovial joint is a revolute or a spherical pair, a tendon a tension
body, blood a pressure body, and anatomy takes no mechanics profile to say them. A welded joint and a bonded rubber are
told apart only by closure, which is why a pair alone was not enough; a chamber was not made a node, since every seal of
the seed was read by the fluid body it touches. The six simple machines were set aside as a basis, as Reuleaux §64 sets
them aside — a pulley here is a role — and so was function first: one O-ring seals, energizes or damps, so function is a
limit on a pattern, never its ground. A link, a coupling and the least whole are read, never stated: they follow from
the joints already written.

## core/law/verbs.yaml: verbs[specify]

WHAT A BODY IS BY ITS OWN MAKE, SAID OF THE BODY (core 4.12). A role is read from the joints, but a pattern's nodes ask
a compliance, a shape, a section, a feature's kind, and no statement said them, so no garden could read a role. Of the
three ways weighed — a column of the body's kind, a statement of the body, a said form alone — a kind's column
multiplies kinds (a rigid component, an elastic one) and a form alone leaves the bodies that have none unread (a hub,
a tube, the oil), so the body says them in its own bean, with one verb whose qualifiers are the pattern's own
constraints, and a form said of it says the rest of what its root holds. One verb serves the body and each feature of
it, its `of` naming which, so a garden learns one word for what a body and its features are. A whole drawn whole says
so (`whole`), since what is not written is not known to be absent unless the whole says it is all written. A
designation is said of either (core 4.27): how a port is wired and what thread a hole is cut to are that feature's, and
were kept as a garden's own codes while the verb gave them to the body alone.

## core/law/verbs.yaml: features

A FEATURE'S KIND IS A ROW OF THE CORE (core 4.12). The kinds are the dependent parts of one body the made scheme's
patterns name — a bore, a seat, a face, a groove, a thread, a keyway, flats, a hole pattern, a port, an eye, a raceway,
a lug hole, a lip — named after ISO/TS 10303-1814's machining features where one fits (round hole, outer round,
planar face, groove, thread, slot, circular pattern), so a reader of STEP finds its word beside ours. A side and a
profile are said only of a kind that has one, and a groove's profile is a row of `sections`, the same rows as a body's
section, since a groove's profile and a body's section are one geometry.

WHERE A BODY IS CONNECTED (core 4.27). The machining words name what is cut, and none says where a cable, a wire or a
module meets a body. Four rows do: a connector, a jack, a terminal, a slot. They were read in a published table before
they were written. ETIM 10.0 counts each on a product or names it as a value: connectors on a patch panel's front and
rear (EF003447, EF001576), jack sockets (EF009446) and the modular jack (EV002723), connection by terminals (EV020300),
a chassis's slots and a switch's module slots (EF003077, EF003597). Each row cites those codes in its column `etim` and
says its meaning in the law's own words, since daftar cites ETIM's codes and copies none of its texts. IEC 81346-2, which
classes connecting objects by letters, is sold and not open to read, so no row cites it. STEP's word `slot` names what is
cut for a key, our `keyway`; the opening a module is put in is the everyday slot, and its row says so. `port` stays the
general word, a passage into a body.

## core/law/verbs.yaml: outlines

A LIMIT IS A ROW, NOT A WORD (core 4.12). A body's shape and section are what its topology does not say: an O-ring and
an X-ring are one topology told apart by their section. The made scheme's patterns wrote them as words; as rows of the
core (`outlines` for the shape, since `shapes` names the shapes of a role's filler, and `sections`), the law's
self-check holds a pattern to them as it holds a pair or a closure, and a garden adds a row where it needs one, which
rule vacancy holds to its use. A designation is held by the check that reads it (core/law/checks.yaml), the same rows a
reading fits a value to; a material, a function and a use wait for their own words.

## core/law/registries.yaml: knowledge_schemes[made]

A WORKSHOP WORD NAMES A PATTERN, NOT A KIND (core 4.2). Reuleaux §128 read the workshop's "constructive elements" —
screws, keys, pins, couplings, bearings, belts, stuffing-boxes — and found some elements, some links, some whole pairs,
some chains used "simply as fastenings". No standard read gives a part's type its topology: ETIM, the CPV and Wikidata
name a circlip, a gland, a hub without it. So the made scheme defines each by its pattern with its limits, on two axes,
the two ways the operator said a word is unique: by its own shape and form (a form: an O-ring, a circlip, said of a
body) and by the job it does among its neighbours (a role: a rod seal, a gland, read from the joints and never stored,
so it is said once). The families of the draft catalogue — transmission, bearing, seal, fastener, fluid power, damping —
are what bodies do, so they went; its codes stayed beside each concept, so the measured crosswalk was not redone. A
word is a row of its own only where its pattern or its limits differ, and the law refuses a second row of one
signature, so two names for one thing stay one concept. Three groups of the seed are one topology told apart by limits
alone, which is why limits are part of a signature. The matcher never guesses: a body's compliance or a feature's kind
no statement says fits no constraint on it, and a pattern with a `not` is read only of a body drawn whole.

A ROW IS SHIPPED WITH A PART THAT EXERCISES IT (core 4.12). Six rows came in with the assemblies that read them — the
radial shaft seal with a pump, the gear and the shaft coupling with a gear drive, the gasket with a flange joint, the
dowel pin and the rivet with a bracket — each concept tried on every node, as the first rows were. The families went
as roles where a pattern of them reads only what the family names; drafted, a fastener, a seal and a bearing each read
many bodies of the seed that do other work, so none is a row yet. A word whose pattern is another row's signature is
that row's, as the law's self-check says, until a limit tells them apart.

## core/law/verbs.yaml: verbs[grant]

(std-vocab 32: `terms[grants]`)

CLOSED BY DEFAULT, AND DECIDED BY WHOEVER HOLDS THE GRANT. A garden served to more than its gardener needs one answer
to "may this person see this", and an answer each host kept in its own configuration is an answer nobody can read in
the ledger. A grant is held where the decision belongs — the gardener's bean, a person's own bean for her own record,
an agreement's bean for what it shares — and a `forbidden` one is a no that no `permitted` one passes, so a person's
refusal about herself is not undone by a wider grant. Delegating a ratification is the gardener's own act, or the
Contract of Parts would be rewritable by anyone who can write a grant.

WHAT AN AGREEMENT SHARES IS WHAT ITS PARTIES BROUGHT (25.0). An agreement's grant counted over whatever its `over`
selected, so whoever could write one agreement could open any person's bean, or any special-category record, to anyone.
An agreement speaks for the people who accepted it, and for nothing they did not bring: its own bean, and a bean one of
them owns or is the record of. Beyond that its grant opens nothing, and the gate warns rather than refuses, because a
selection grows with the garden and a bean somebody else adds must not stop their commit.

A GRANT MAY HOLD IN A RECURRING WINDOW (2026-10-12, a rule-change the operator ratified). Viewing uses grants with time
windows: a person may watch a camera from 08:30 for ten hours on working days, and not at night or at the weekend. A
grant held `at` one extent, and nothing could say the window: `grant` takes no clause; `while` names a condition or a
statement, and no reading's operation gives "now is within office hours in this zone"; a `forbidden` for every gap
between windows says the same fact as its complement, many times over. So a grant holds a `window`, in the form the law
already has for a repetition (`recurrence`), each of whose occurrences lasts (`lasts`), and it holds at a moment that
lies in its `at` AND in an occurrence of its window. Its `at` keeps the grant's whole life, and the window narrows it,
never widens it: a grant without a window holds over the days of its `at`, as it did. The window is read in the
garden's zone, as every day and moment the garden writes without saying where (GARDEN.md `zone`), so 08:30 is 08:30 on
both sides of a change of the clocks; and an occurrence that lasts past midnight holds on into the next day, which a
pair of clock times compared within one day cannot say. The gate judges a window to what `may` reads (rule
`measured`): each occurrence a length of time, its days a calendar's reckoned by rule and beginning at midnight, each
place a place of its cell with its time of day, a start for what strides or counts — so a window the gate passes is one
`may` reads, and one it cannot read opens nothing and says why. A grant asked with a day, not a moment, opens nothing
through its window: a window is judged at a moment. The clause "in the garden's zone, unless the repetition's system
names another" has no occupant today: no system of the law names a zone, and the one calendar that takes no bearer's
half (the day count, `complement: [system]`) begins its day at noon, where a time of day counted from midnight is not
read, and is refused.
Considered and refused: a clause on the grant (`clause: { every, during }`) — a clause is what an agreement asks of its
parties, and a viewing grant is the gardener's opening, not an obligation, and `during` is one window again; `while` on
a reading — more general, more machinery, and every page that asks `may` would run a reading over the clock; a
`forbidden` outside the hours — the fact said as its complement; and the window kept in a tool's own field beside the
grant, which every reader but that tool is blind to.

## core/law/core.yaml: beside_roles[during]

WHAT IS OVER IS ENDED, NEVER TAKEN OUT (core 4.30; ratified by the steward on 2026-12-11, its form settled on 2026-12-12). A
statement had no time of its own, but a placement's and a clause's. So a change replaced one: a unit given another model
forgot the first, a service switched off had to leave its bean, its id with it out of every act that had known it, and what
a being was, and since when, could be read only in git. A reader of the bean, cold, could not see it. Now every statement
may carry the window it holds in, in the one form the law had for a window, an extent. A change ends a statement and writes
the next one beside it, and both are read from the bean.

TWO READINGS, AND EACH READER SAYS WHICH. «Holds now» and «held» are different questions, and a tool that did not know the
difference took what was over as standing: a name given up stayed taken, a port closed stayed someone's, a need that was
over went on waiting. So what holds now is what a rule, a path and a tool ask, and what was held is asked for by
name (`select … during: ever`). Rule `life` and rule `necessity` read what was held, since how a being came is so for good,
and a necessity through nothing was never one. Rule `harm` and what a bean concerns are read as held too: what has ended is
still in the file, and in every clone. And a person is kept by name on the word they gave, ended or not, as they were
before a word could end: what the garden holds of them was written on it.

ENDED IS READ FROM WHAT IS WRITTEN, NOT BY THE CLOCK. A statement has ended where its window names an end, so a garden reads
the same today and in a year, at the gate, at a hub and in a replay of the commit. That needs one thing of a writer: an
end is written when it comes, and a commit refuses one still to come. What is known ahead — a clause that lapses, the hours
a grant opens — is another thing, and has its own place in the law.

ITS ENDS ALONE. A window by its length (`measure`, or cells of a calendar) would leave every reader to compute when it ended,
and could disagree with an end written beside it. How long a statement held is read from its two ends.

THE ID STAYS WITH WHAT WAS. An ended statement keeps its id, because the acts and the statements that named it meant it, and
the next statement takes its own. So what is so now is asked of a verb and never by an id: a reader that found «the
statement `model`» would go on finding the model a unit had.

Neighbours weighed: a verb that ends a statement from outside (`end`, or a garden's `revoke`), which leaves the ended
statement untouched but says in two places whether it holds, so that each reader must look for what ends it; the end's
knower kept inside the window, a second way to say who knows a thing; the next statement taking the id, the old one
renamed by the save, which rewrites each act that named it; and a window ahead allowed at once, whose garden the gate would
find whole one day and broken the next with nothing written between.

## core/law/core.yaml: beside_roles[held]

(std-vocab 32: `held_form`)

GIT KEEPS ONLY WHAT MAY TRAVEL. An entry that cannot is sealed: the bean keeps an opaque pointer, and the entry is kept
in a store that a host names in its `roots`. No hash is kept in git, because a hash of a phone number is the phone
number to anyone who can count to fifteen digits. The gate never reads a store — a gate that passes on one machine
and fails on another is a gate people turn off — so a store is checked where it is, by the save. A sealed entry is
journalled in one line that says only that it was sealed.

## core/law/core.yaml: verbs[possible]

A PROBABILITY IS A DEGREE OF `possible` (core 4.7, ratified by the operator on 2026-10-28), not a verb of its own: the
necessity square already holds what may be, and a new verb would say it twice. A `chance` says how much, and `within`
the extent it speaks of — a day, a month, a region of any line that has regions. A weather service's chance of rain
tomorrow, a delivery estimate's chance that a parcel comes late, a risk's chance in a year: each is `possible` of what it
names, its degree beside it. Without them a `possible` means what it always meant. A chance is a ratio from 0 to 1,
written as a bare number, a count of the unit one, or in another unit of ratio, a percent; rule `measured` refuses
another quantity and a value outside it. Whoever expects it writes it: a person's estimate is said, a model's derived
through the model.

WHAT CAME IS SAID ON THE SAME SQUARE. Once its time has passed, what was possible in itself is necessary through what
made it so, or impossible — Ibn Sina's possible, necessary through another. So the outcome is no new verb either:
`necessary` of what came, through what makes it so (a receipt, a gauge's reading), and `impossible` of what did not.
Rule squares already lets a `possible` stand beside the `impossible` of the same statement through another source — the
forecaster's and the observer's — and refuses the two through one. A forecast nobody resolves stays open: an outcome
nobody said is never read as one that did not come.

## core/law/core.yaml: verbs[pass]

(std-vocab 32: `pass_form`)

A PASS IS RECORDED BY WHERE, NOT WHAT. The record of a pass names its source, its destination and its method, and
never holds the material, since a log of what passed that held the material would be a second copy of it, and
the one least guarded. What a pass carries is found where it landed, and the log only says that it went there.

## core/law/flows.yaml: flows

(std-vocab 32: `flows`)

EVERY PASS HAS A ROW, OR IT IS REFUSED. A garden's material comes from places of unequal standing — a person's words, a
tool's output, the law, another garden — and a value placed in the estate carries where it came from. A list of what
is forbidden is never finished, so the rows say what is allowed, source by destination by method, and each says why.
Where two rows hold, the nearer decides, because the particular case is the one someone thought about.

## core/law/terms.yaml: terms[standing]

(std-vocab 32: `terms[standing]`)

A GARDEN PLACES WHAT THE LAW DOES NOT. It was a term one garden kept for itself, read by the gate under that name.
Promoted, its values are the rows of the map that hold files, so a new place needs no second list. An entry that
places a file where the law places it says nothing new; one that places it elsewhere would give a file two
places, and is refused. A pattern may stand for many files, because a garden's handovers or a person's letters
are many files of one kind.

## core/law/terms.yaml: terms[phone]

(std-vocab 32: `terms[phone]`)

A NUMBER IS WRITTEN ONE WAY, OR TWO SPELLINGS ARE TWO PEOPLE. `0044 20 …`, `+44 (0)20 …` and `+4420…` are one line, and
a merge that compares text would keep three. E.164 is the form every exchange routes by: `+`, the country code, the
digits, nothing between. The number is logical, as an email address is: it reaches someone, and whether it
establishes who is the bean's to say. A third party's number is personal data about someone who did not write it
here, so it is held off git unless their own consent puts it in.

## core/law/terms.yaml: terms[pass_log]

(std-vocab 32: `terms[pass_log]`)

A CLAIM NEEDS SOMETHING TO BE CHECKED AGAINST. A session that says what it read and where it wrote it can be held to
that, but only if the record is its own and only grows. The log is a file, one pass to a line, named by the session's
bean, so a commit that changes it claims that session and owes what the flow law asks of a claim. A session that
keeps no log claims nothing and is held to nothing more than any writer, which is why a log is offered and never
required.

## core/law/flows.yaml: methods

(std-vocab 32: `methods`)

HOW MATERIAL MOVED IS PART OF WHETHER IT MAY. The same words, taken down from a person, are her statement; copied from
another bean, they are a copy, and a copy is not said. A flow row names its method, so the list of methods is closed:
a method nobody declared could carry anything past every row.

## core/law/flows.yaml: columns

(std-vocab 32: `flow_form`)

THE FORM OF A ROW IS FIXED, SO THAT THE LAW OF FLOWS CAN BE READ BY A TOOL. A row's guard is computed from where a
tool checks it, never typed, because a typed guard is a claim that is true until the tool changes. A garden may add
refusals and may grant a named party where the standard asks for ratification, but never unguard a row of the
standard: a garden that could loosen the law would loosen it the first time the law was in the way.

## core/law/flows.yaml: metadata

(std-vocab 32: `pass_metadata`)

WHAT A PASS MAY SAY OF ITSELF IS COUNTS AND LOCATORS. A hash of a day or an amount does not hide it, and a snippet is
the material. So a pass holds how long its material was, where it sat in the session, the id of the git object that
already holds it (a locator into the repository, not a digest of a value), and how often its value was found in its
source, which is the measure of whether it was quoted or only hoped.

## core/law/flows.yaml: pass_logs

(core 3.2)

The folder a session's pass log is kept under was a constant of core/commit.py, which rule layers named only in its
words: the flow law names it, and the commit's check reads it there.

## doc:MANIFESTO.md#serve

THE FIRST OF THE NINE LIVES. In the *Phaedrus* (248d–e) the soul that has seen most is born into the first of nine
lives: «φιλοσόφου ἢ φιλοκάλου ἢ μουσικοῦ τινος καὶ ἐρωτικοῦ», a lover of wisdom, or of beauty, or one of the Muses'
people and of love. The eighth is the sophist or the demagogue (σοφιστικὸς ἢ δημοκοπικός); the ninth, the tyrant
(τυραννικός). The eldest Muses, Calliope and Urania, are told of those who spend their lives in philosophy (259d). The
clause takes its place in the first life and names the two it refuses: the one who sells the appearance of wisdom,
«σοφίας … δόξαν, οὐκ ἀλήθειαν» (275a), and the one who closes what belongs to all.

A NOTEBOOK HOLDS REMINDERS, NOT MEMORY. Theuth offered writing as a drug for memory and wisdom, «μνήμης τε … καὶ σοφίας
φάρμακον» (274e); Thamus answered that it is a drug for reminding, «οὔκουν μνήμης ἀλλὰ ὑπομνήσεως φάρμακον» (275a), and
that a written word, wronged, «τοῦ πατρὸς ἀεὶ δεῖται βοηθοῦ» — always needs its father to help it (275e). daftar's
answer to both is its structure: a record is a reminder, never a memory, and every fact keeps its father beside it,
who said it and how they know (provenance). The wise man will still sow «ἐν γράμμασι κήπους», gardens in letters,
storing reminders «ἑαυτῷ … καὶ παντὶ τῷ ταὐτὸν ἴχνος μετιόντι», for himself and for everyone who follows the same
track (276d). That is daftar's word for its repositories, and the clause `after`.

WHY NOT THE MUSES' SERVANT. «Μουσάων θεράπων» (*Theogony* 100) is Hesiod's title for the bard, whose life the
*Phaedrus* ranks sixth (ποιητικός, 248e), and whose song makes the grieving forget (*Theogony* 55, 102–103). A
ledger's work is the opposite of forgetting.

## doc:MANIFESTO.md#who-where

ONE PERSON, SEVERAL NAMES. A person may carry the name a state registered, the name they have been called by all
their life, and a name they publish under. A rule that admits only the registered one makes the person prove, at every
crossing, that the others are theirs. The cost is paid again at each crossing, by the person and by everyone who must
check, and it falls hardest on whoever crosses most. daftar holds a person as one being with several anchors, each
saying who said it and how they know, so the crossing is made once. daftar's own steward carries three names, and its
charter says which is used where.

## doc:MANIFESTO.md#gain

WHY THE GAIN IS DIVIDED IN THREE. The tools that make daftar's efficiency were paid for three times over: by those who
do the work and those who buy it; by the base, the world's shared knowledge the models learned from and the earth's
resources they run on; and, where a right on the ground is trodden on, by whoever holds that right. So the gain is
divided in three, and the steward's share is none (gain, cost). The text this manifesto was first drawn from gave the
whole difference to those who work and those who buy; the steward's rule divides it in three, and keeps from that text
what matters most, that none of it is his.

A THIRD HELD, NOT A REWARD. The third for a right on the ground is paid toward what an established right is owed, never
on top of it. A published promise of a reward can bind as one, and a bounty for suing is the opposite of prudence. It
is held without end, because a right can be established late.

## doc:MANIFESTO.md#sibling

NO SIBLING, AND NO ESTATE, STANDS ABOVE ANOTHER. The old orders gave privilege by estate — by birth, nation, rank, or
the register one was entered in — and the harm of it is written in every history. A tool that anyone can run, in any
language, on any machine, has no reason to carry that privilege forward, and every reason not to: whatever it
privileges, it multiplies. New tools need an ethics fit for them. So daftar's law names no country, language,
calendar, currency, body, vendor or make of agent as the one the others are measured from, and no release carries a
declaration in the form of one country's law.

## doc:MANIFESTO.md#lawful

EVERY PLACE'S LAW IS A SIBLING. The places on daftar's path differ:
- some protect a work only when it is first published there;
- some ask that a grant of rights be written and signed;
- some hold that a model's output has no author;
- some bar money across their borders.

None is privileged (sibling). daftar is written in the form of none of them, and asks no one to break the law where
they stand. What a place's law asks of a person, the steward answers for what he himself publishes.

## core/law/systems.yaml: systems[physical]

(std-vocab 32: `anchor_systems[physical]`)

**Why it has no pattern.** a shelf, a room and a building have no canonical form a garden could impose without inventing one. Stating `none` is the honest position: the address is prose, and prose is what a human reads to go and find it.

## core/law/systems.yaml: operating_systems[routeros]

(std-vocab 32: `operating_systems[routeros]`)

**Why it has no path grammar.** DELIBERATELY none, and the most interesting row here. RouterOS positions are CONFIG MENU paths — `/ip firewall nat`, `/interface/wireguard/peers` — not filesystem paths, and they resolve in a configuration tree rather than in a directory. `pattern: none` is already an honoured value in `anchor_systems`, declared there for the `physical` system, so refusing to invent a grammar is a shape this law can already express rather than a special case invented for this row.

## core/law/core.yaml: verbs[name]

(std-vocab 32: `terms[identifier]`)

ONE TERM FOR AN IDENTITY A BEING IS GIVEN (26.0). Until then each genos had a term of its own — thirteen of them —
and every one said the same thing — the logical identity of a <genos>, an id its home assigns
or a name the garden mints once, `<genos>:<name>`. A new genos needed a new term before its first bean could be named,
so the law grew by one word per kind of being, and a name already carried its genos: `person:sam` under a term named for persons
said "person" twice. The catalogue of the language showed the pattern as thirteen siblings of one shape.

What the thirteen told apart is kept, and said where it belongs. That a minted name is the bean's own genos is now
checked, where before a `contract:` name under the persons' term passed. Which forms a genos admits is a column of its row
in `gene` (`identifier_forms`), so the one prose rule that mattered — a person is never identified by a number a state
assigns — is a check: a person's identifier is minted or issued, and one that reads as neither is warned, as an issued
anchor with no issuer always was, because an upgrade can invent no issuer. Whether an identifier ESTABLISHES is the
bean's to say, as it already was for a document's reference and a manifest's name; the natures' minimum of
establishing anchors still stands behind it, so a confirmed person with none is still told.

What stays apart, and why: `garden_id`, `content_hash`, `email`, `phone`, `fqdn`, `hostname`, `mac`, `serial`,
`wg_pubkey` and the two fingerprints each have a value system of their own — a pattern, a canonical form, a registry —
and are read off the thing or its address, never given to it.

**The ids it gathers.** They were made terms at 19.0, when `identity_policy.anchor_key` required every key to be
one: the ids the registry of gene had named in prose since P3 and the first garden had used all along. All logical;
none declares a form, because each is whatever its home assigns or a garden mints once. A module's name leaves
`establishing` to the bean — it corroborates beside the git remote that establishes.

**A happening's.** It has an identity where it is kept — the UID an invitation carries — or one a garden mints once.
Minted, because two gardens recording one dinner will each name it, and the name must be qualified before it crosses.

**An employee number.** No canonical form is declared: an employer-assigned id has whatever shape the employer uses,
and it identifies only with its issuer. A name is never an anchor.

## core/law/tools.yaml: families

(std-vocab 32: `tool_families`)

THE TOOLS BY WHAT THEY ARE FOR (26.0). Every tool lay flat in one directory, one layer of the law, and a reader met
forty of them in alphabetical order. A family says what a tool is for, in the words of what a person does: read the
law, judge, write, read the garden, measure, deal with another garden, run the loop. The files did not move: every
command a document, a hook or a garden's habit names still runs, and a move would have doubled each file as a shim on
systems without links. The entry groups them instead.

## core/law/tools.yaml: tools

(std-vocab 32: `verbs`)

ONE ENTRY (26.0). `bin/daftar.py <verb>` runs a tool under the Python that runs the entry, so one command works alike
wherever Python does — on Windows too, where `python3` may be missing or a store alias. The verb is the tool's name
without `dm`, so the row states the family and nothing a file name already says; what the tool does is the first line
of its own help, read from it, never restated.

## core/law/lines.yaml: types[file]

A FILE A PERSON GIVES, NEVER IN THE LEDGER (2026-10-13, ratified by the operator). A bank's statement to import, a scan
of a receipt: a run needs its bytes, and the ledger, which every clone carries for good, must never hold them. So the
value a run is given and keeps is the file's SHA-256 alone; the host keeps the file off git under it, readable by its
owner alone, and the tool reads it by that (bin/walktool.py `file`), refused where its bytes are not those.

## core/law/lines.yaml: types[coding]

(std-vocab 32: `value_types[coding]`)

ONE CAPSULE FOR A CODE (29.0). A code of a published scheme was written as a mapping `{scheme, code}` in eleven places
and beside other attributes in three more, each checking its code against the scheme it named; a knowledge scheme's
codes were three anchor terms besides. One value type holds it everywhere, written as the calendars and the ordinal line
write a tagged position: `<scheme>:<code>` — HL7 FHIR's Coding, a system and a code. The first colon ends the scheme,
whose name has none, and no scheme is named as a genos, so a coding and a minted name `<genos>:<name>` never read
alike.

## core/law/verbs.yaml: verbs[hold]

(std-vocab 32: `terms[capacity]`)

WHAT A HOST CAN HOLD IS ITS OWN FACT (29.0). A rack's slots, a disk's bytes, a table's load: stated on the being that
holds them, in a unit whose quantity says what a placement's `takes` is measured in, and summed exactly across units.
A capacity may name the rung whose placements draw on it; a host with none stated is never summed — nothing is
inferred of what it holds.

## core/law/measures.yaml: forms.placement.attrs.takes

(std-vocab 32: `terms[located_at].schema.attrs.takes`)

WHAT A LOCATION TAKES (29.0). Room at a position in a being's frame, measured: two rack units, four hundred gigabytes.
Only where it is stated is it taken — a location that states nothing takes nothing the gate can sum, and none is
invented for it.

## core/law/systems.yaml: systems[git-remote]

(std-vocab 32: `anchor_systems[git-remote]`)

WHERE A REPOSITORY IS FETCHED FROM (29.0). The code profile had a term for the machine that held a code's repository,
and in most beans the code's own `git_remote` said it already; where it did not, the repository's address is a location of the code. Its form
is kept apart from every other system's: a remote with its user, a path relative to the login that shows it is a
repository, or a URL — and a repository at an absolute path on a named host is a position in that host's filesystem.

A URL IS A URI (3.2). git-remote read a URL, and so did `uri`: one spelling, two systems, which only a test named. A
remote fetched by a URL is a position in `uri`; git-remote keeps the ssh forms that make a remote a remote, and the
release's translator writes each held URL remote as `uri:` when a garden moves to core 3.2.

## core/law/systems.yaml: systems[uri]

(std-vocab 32: `anchor_systems[uri]`)

A PAGE IS SOMEWHERE (31.0). The view design found that a page of drawings did not know where it was shown: its place
was prose on the instance that served it, and the law had no system for a web address. A URI is a place the way a path
is: a position in a tree an authority serves (RFC 3986), resolving through the name system to an address and a port.
It establishes nothing — a page moves, a name is given to another — and its other half is stated or the bearer's, as
every place's is.

## core/law/registries.yaml: knowledge_schemes[signals]

(std-vocab 32: `knowledge_schemes[signals]`)

WHAT IS MEASURED HAS A PUBLISHED NAME (31.0). Every live value the view was first drawn with was a text of one monitor's
query language: the form named the technology, and the meaning had no name of its own, so a second technology would have
meant rewriting every binding. A binding now names its `signal` as OpenTelemetry's semantic conventions publish it, and
each source adapter asks it in its own language (the Prometheus one by OpenTelemetry's own rule for Prometheus names).
The names are read at the publisher and checked, never recalled; the meanings are daftar's words. A raw query stays, as
the escape, where no signal says the thing.

## core/law/registries.yaml: knowledge_schemes[technology-daftar]

(std-vocab 32: `knowledge_schemes[technology-daftar]`)

WHAT DAFTAR SPEAKS, IN ITS PLACE IN KNOWLEDGE (31.0). The operator: "we also add the technologies we speak as daftar's
adaptations plans in their place in knowledge in the seed after passing requirements". A technology is `spoken` only
where its adapter is a file of the release and a suite of the release proves it; `planned` otherwise — a position held,
naming nothing. No row is privileged: a monitor's language is one source among siblings, the offline file one surface
among others.

## core/law/values.yaml: values

(core 2.0)

WHAT A VALUE IS TO A READER, BESIDE HOW IT IS WRITTEN. `lines.yaml` `types` says how a value is written in a bean; it
never said what a value is to the person who reads it, shows it or types it in, and so every page invented its own
answer: an amount formatted through a float, a fraction cut to two places, a date shown in one calendar for everyone.
The tree says it once, rooted in the core's shapes: a number is exact (a count, or a fraction where a read value's
decimals do not end), money is a quantity in a currency, a moment is a position in a frame, and each value names the
law it rests on and the one form it is written in. A widget answers to one row of it and keeps no copy of what the row
names; the tree has one root, and the gate refuses a value that is a kind of no value, a form no type writes, or a
kind of itself.

## core/law/lines.yaml: types[coding]

(core 2.0: `holds_no`)

A CODE NEVER HOLDS A CHARACTER THAT REORDERS WHAT IS SHOWN AROUND IT. Text refused control characters (`Cc`), but the
bidi formatting characters are `Cf`, and the code's pattern (`\S+`) admitted U+202E RIGHT-TO-LEFT OVERRIDE, the tool
of Trojan Source (CVE-2021-42574): a code could be made to read as another. Not every `Cf` is refused — a Persian word
needs ZWNJ — only Unicode's own property, Bidi_Control (PropList.txt), so the list is the standard's and not a hand's.
Free text keeps such characters as written, isolated where it is shown, since a writer may mean them.

**Its scope is its `at`** (core 4.28). `at` is the ground a thing stands on or is kept at, and the taxis' positions are
the sayable's own ground — «a name in its namespace» —, so a name given within a rack is at that rack. No other role
fits: `by` is who gives the name, and a rack gives none; `of` is what is named; `from` and `to` are where an act departs
and for whom it is. A moment is no scope, and is refused there: when a name was given is its knowing act's to say.

## core/law/namespaces.yaml: namespaces[blake3]

(ratified by the operator, 2026-10-18: "all ratified", of a `blake3` namespace beside `sha-256`)

A CONTENT'S WORKING NAME, BESIDE THE ONE THAT CROSSES. A tool that keeps many contents — a catalogue of disks, a
backup, an archive — names each by a digest of its bytes, and the digest it computes is the one fast enough to read
terabytes with: BLAKE3, whose reference implementation (b3sum) prints its default 256 bits in hexadecimal. Writing
those names as `sha-256` would be false, and computing SHA-256 again for every file only to have a namespace for it
would read every disk twice. So BLAKE3 is a namespace of its own, giving a name once, in the same form as SHA-256's,
and one content may carry both: BLAKE3 where it is kept and compared, SHA-256 where it crosses to others, who check
the digest they know. Neither is privileged; each names exactly what its standard computes.

## core/law/namespaces.yaml: namespace_shape

(core 2.0)

A NAME'S FORM IS CHECKED BY A VALIDATOR THAT ALREADY CHECKS IT COMPLETELY, NEVER BY A SECOND COPY. A pattern holds a
name to its shape; a check digit needs arithmetic, and the arithmetic of ISO/IEC 7064, GS1 and the Turkish identity
number is written once, in a well-used library (python-stdnum), each measured against its publisher's own example and
an altered copy. Where no well-used validator covers a check completely (the Iranian national code), the form alone
is held, and the law writes no copy. A check that cannot run on a machine refuses the name there, never passes it.
`kept: held` says where a namespace's names are kept when it is not git: a government number is a secret of its
person's (MODEL.md, ground rule 7), and a gate can know one by its namespace, so it refuses one written unsealed.

(3.2) The checks a namespace may name are the rows of core/law/checks.yaml that read a name; the list that named them
here is gone, stated once in the table.

A NAME IS UNIQUE SOMEWHERE (core 4.28). Until now a namespace gave a name once in the whole garden or not at all, and most
names people write on things are neither: a panel's label is unique in its rack, a room's number on its floor, an
extension in its exchange. With no place to say so, the uniqueness was kept in the code of the page that drew the rack,
written once for each writer, and a label written by another was not held. So the row's `once` says within what: `"true"`
the garden, `at` the being or the feature the name is `at`, `"false"` nothing. It is one column with three values and not
a second column beside `once`, so a reader that asks whether a name establishes an identity (`once: "true"`) is answered
no for a scoped name, as it should be, without learning of scopes.

Neighbours weighed: a flag on the being that names (a floor gives its names once), which puts it in the wrong place,
since one giver gives names of both sorts, a label and a tag, and the uniqueness is the kind of name's; and the
scope joined to the name in one text (`R7-P2`), which stores what can be read, and is false the day the rack is given
another label. No namespace of the core takes `at` yet: the standards that name things within things (a building's labels,
a plant's reference designations) are read before a row cites one, and a garden's own row needs none of them.

## core/law/namespaces.yaml: namespaces[ror]

(core 2.0)

Eight namespaces come together (ror, wikidata, orcid, ifc-guid, dicom-uid, gs1, tr-tckn, ir-national-code): the names
an organisation, a researcher, a building's object, an image, a traded thing and a citizen are given by those who
give them once, so that two gardens that meet at one of them meet at one being. A map's ids and a plus code are not
among them: both are position systems already, and an OpenStreetMap id never establishes an identity (its features
split and merge).

## core/law/checks.yaml: checks

(core 3.2)

THE CHECKS ARE THE LAW'S, THEIR ARITHMETIC A LIBRARY'S. Which checks a namespace or a system may name was a closed dict
in bin/parse.py, and two lists of their names in the law said it again. The table holds each check once: what it
reads, the well-used library it calls, and its vectors — the publisher's own example and an altered copy — so the law's
own check proves each row holds them, and that no function is without a row or a row without a function. A designation
— how a part's type is written: a bearing, a thread, a seal, a steel, a polymer — is a pattern of the law beside them
(the beings-standards sitting, 2026-10-25: rows of this table, each checked first by someone holding the standard). The
standards that define them are paid and were not read: each pattern is the form the public charts write, and its
vectors are theirs.

## core/law/flows.yaml: flows[refusal-detail-served]

(core 2.0)

A REFUSAL'S DETAIL STAYS WITH THE MACHINE THAT HOLDS IT, AND IS SERVED, NEVER SENT. A tool's log keeps why it refused
(the history layer); the person who needs it may sit at another machine. The row grants the detail to a remote viewer
only through `serve`, by the machine that holds it, which judges the one who asks and serves no more than their grants
reach. Sync, a mailbox's carriage and a notification off the machine already had their rows; this was the one pass no
row held.

## core/law/flows.yaml: methods[stamp]

(core 2.0)

ONLY A DISCIPLINED CLOCK WRITES `now`. The save writes the clock's reading where `now` stood, and a typed moment is
refused, so a wrong clock writes false moments into every bean it saves: a machine found six weeks off would have
dated a ledger by its mistake. A stamp is true to the minute, so the clock must be within half a minute of its time
sources — the kernel's own discipline, the servers the host was given, those its keeper names, all siblings — or the
save writes nothing and says how to set it right. It is the save's to check and not the gate's: a gate judges files the
same on every machine, and a clock is a property of one.

WRITTEN TO THE SECOND, TRUE TO THE MINUTE (2026-10-14; the operator, of a booking started from a page that took minutes:
"implement it as soon as possible — maybe it's better to reduce the minute to milliseconds"). A stamped moment does two
things: it says when an act was made, and it tells one act from another, since the commit's rule `knowing` finds the
acts a commit adds by comparing them with the last commit's. Written to the minute, it did both at the minute's grain: a
bean saved again in the minute it was saved, its act re-said `now`, held that act's moment already — an act no commit
adds — so the save waited for the minute to turn. A walk saves the bean it runs on three times in a few seconds, and a
booking started and ratified from a page waited about a minute at each press (measured: three bookings 311 s, 259 of
them waiting; 50 s with no wait, the gate green). So the save writes the clock's reading to the second, and what it
claims is unchanged: the clock is shown within half a minute of its sources, so a stamp is true to the minute, and its
second orders the acts of one minute and claims nothing more — as the law already tells how finely a value is written
from how well it is known (a quantity's `u`, a placement's `placed`; a calendar's resolution is never read from its
digits). The second is read from the clock, as the minute was: "a precision written rather than read" was a heading
typed (10.0), and a typed moment is refused as before. NOT THE MILLISECOND: no clock a garden runs on can be shown
within half of one (one machine's kernel bounded its error at 0.8 s, estimating 1 ms; a time server across the
Internet shows a clock to tens of milliseconds at best); a clone's saves are one at a time and most take longer than a
second, so the second already tells them apart, and the rare two in one second wait under a second; and a journal is
read by people. NOT A DISCIPLINE OF HALF A SECOND: the kernel's bound grows half a millisecond each second its daemon
does not set it, so a machine a quarter of an hour off the network, or one whose daemon polls its servers less often
than that, would ask the servers at every save or refuse it, for a truth nothing that reads a stamp asks. A moment
written before keeps the unit it was written at: a move written to the minute names its whole minute, and two moves are
compared at the coarser of their units.

## core/law/registries.yaml: knowledge_scheme_form.holding

(core 2.0: `holding: fetched`, and its `fetch`; its readers in core/law/formats.yaml's one table since 2.13)

DAFTAR SHIPS NO ONE ELSE'S TABLE WHERE ITS TERMS DO NOT LET IT. A scheme held `fetched` is downloaded by each machine
from its provider, under the provider's terms, kept unchanged outside git under its SHA-256, and read by a named reader
into the rows its file holds; the save's entry says which copy the codes were read against. ISCO-08 moves first: its
publisher states no terms of redistribution, and serves its structure as a spreadsheet anyone may fetch. A scheme
whose provider publishes no machine-readable table (ISCED-F 2013, a PDF) stays shipped where its licence allows it.

## core/law/tools.yaml: tools[now]

WHERE THE WORK STANDS IS READ, NEVER STORED (manifesto once; 2026-10-22): two dozen snapshots of the state of the work
sat in an agent's memory and two dozen handover files at a garden's top, each true the day it was written. `now` reads it
from what the garden says — its sessions' worktrees, the decisions in log/pending.md, the courses on their walks, the
latest session's bean — through the reader of what waits (bin/leads.py), so it cannot disagree with the garden, and a
handover is its session bean's body. A harness that runs the hooks gives it at a session's start; an agent whose harness
runs none reads it first (AGENTS.md).

## core/law/tools.yaml: tools[waiting]

WHAT WAITS IS A NEED ON THE BEAN IT CONCERNS, AND THE QUEUE IS A VIEW (the next machinery's design, body IV, option B,
ratified 2026-10-24 with its mapping). log/pending.md held 214 entries and more than seventy spellings of a status;
reading it whole took a classifier and a second pass, which first counted thirteen entries marked PARTLY DONE as
closed, and the gate never read it. A need is checked, has a whose and a class, and is met by its person's word; so
`waiting` reads every need not met that waits on someone, by whose, by class and by bean, leads' decisions and `now`
read it, and log/pending.md is written from it by each save, as Part A is written from the says. A need of beings alone
whose nobody is named — a program needs its framework, a probe reaches a host — is a dependency, read as a relation, and
waits on nobody. The move of a queue reads each entry by its last mark as the operator's mapping says — acked a need still
open, parked a lower strength, blocked a need of a need, partly split into parts — and places it on the bean its
neighbourhood names, else on the session that parked it; an entry that names neither is told, and placed by a map the
gardener reads, never guessed.

## core/law/tools.yaml: tools[run]

(ratified by the operator, 2026-10-18: runs into daftar, "yes we move them to reduce the technical debt", the third of
item 2's PRs; the run as a course on one walk, no new kind, his word of 2026-10-18 ~17:25)

A JOB IS A COURSE. Nine faults came from tracking a tool's processes by hand: a wait on `pgrep -f` that matched its own
shell, a `pkill -f` that killed the shell running it, a name matched by its beginning, a pid reused by another process,
a scan started twice on one index. A run is held by its identity — boot, pid, start ticks — in a freezer cgroup of its
own where the machine gives one, stopped whole and nothing else, keyed where it must be alone. And it needs no new kind:
the law already says what a run is, a course — what it acts on placed on a walk, each step a move — so a run is that,
on one walk every run shares. Its registry is a store, since a machine makes more runs than git should hold, and a
notable run's statements go into its bean as they are.

THE WALK IS THE TOOL'S, WRITTEN INTO EACH GARDEN. A release carries no garden's facts, so the walk's steps and reasons
are the tool's own (`STEPS`), and `run setup` writes them as the garden's mapping, as the books' walks are written by
theirs, and checks a mapping already there against them.

## core/law/tools.yaml: families[run]

(with tools[run]) The tools that start jobs are a family of their own: none reads the law, judges, writes the ledger by
hand or reads it; they keep what runs, and where it stands.

## core/law/tools.yaml: tools[clock]

(core 2.0)

`bin/clock.py` says what each of a machine's time sources shows of its clock, and whether it may stamp: the one place
the save asks, so a person asks the same question the save does.

## core/law/tools.yaml: tools[fetch]

(core 2.0)

`bin/fetch.py` brings a fetched scheme's table from its provider, or from a copy at hand, into this machine's cache,
and prints the line the save's entry carries.
## core/law/tools.yaml: tools[leads]

WHO IS TOLD IS READ, NEVER CONFIGURED. `bin/leads.py` reads, for each person, what waits for them — a decision parked
in the queue (the gardener's, and a ratify grant's holder's for its class), a case at a step whose part they took in its
agreement, an agent's session left open — from what the garden already says: the gardener, a grant, an agreement's
parts, a walk. A list of whom to tell kept beside the garden would be a second statement of the same thing, and would
drift from it; a lead is a reading, asked each time and never stored.

HEALTH HAS A KEEPER, AND ONLY WHAT SOMEONE CAN ACT ON IS A LEAD. A machine's disk with eight unreadable sectors and a
million head parks told nobody (2026-10-09): a failure a reading shows — a `fail` whose `through` names the `measure`
that showed it, not yet `repair`ed — is a lead to whoever answers for the being in keeping it, else its owner, else the
gardener. A failure written with no reading behind it is a finding: it stays in the reading and the register, and is not
pushed at anyone, since a garden that turns every finding into an alert trains its people to ignore alerts.
## core/law/tools.yaml: tools[sync]

EVERY MACHINE OF A GARDEN IS A PEER, AND THE RECEIVER JUDGES WHAT IT RECEIVES. A garden kept on several machines had one
place that judged a push — the hub — and machines that pulled from it trusting what it held. `bin/sync.py` makes every
clone a receiver: it fetches each peer's branch into a quarantine ref, judges every commit that brings by the hub's own
rules (`bin/hub.py receive`: signed by a writer's key as the garden stood at its parent, within that writer's rights,
the gate on its tree), and merges only what passes — a fast-forward, or a merge commit made by the garden's own driver
and saved through the gate with the entry that names each bean it brought. A peer that brings one bad commit is left
out whole and said; a conflict is taken back for a person. It pushes only to a remote marked as a hub, and never into a
working tree with changes not yet saved. No machine is privileged: whichever is always on relays, and each judges for
itself.
## core/law/tools.yaml: tools[act]

AN ACTION IS THE LAW'S OWN WALK, NOT A SECOND SEQUENCE. `bin/act.py` runs what changes a machine the one way the
garden already records a case: the action a `procedure` mapping whose `step`s are plan, show, check, ratify, apply,
verify and done, with refused and rolled-back its exits; a run a course of the thing it changes on that walk; each step
reached a `move`, judged by the rule `line` at its commit, and where a run stands read by bin/seq.py. A step whose `by`
is the engine is run on the machine whose tool it is (a program the walk `use`s, `be`ing there); a person's step —
ratifying the plan they were shown, its SHA-256 on its move — stops the run as a lead to them, and a plan changed since
it was shown is shown again. Nothing was added to the law for it: a second machinery for "steps with approvals" would
have been a second statement of what the walk already says.
## core/law/tools.yaml: tools[mailbox]

A PEERED GARDEN MAY LAY A PROPOSAL, AND DO NOTHING ELSE. Gardens meet only by proposal, a file laid outside every
garden; across machines that place is a mailbox on each machine of the receiving garden, and what reaches it is the
one thing a peered garden's key may do there: run `bin/mailbox.py serve` for that garden (OpenSSH's `restrict` and a
forced command), which takes a proposal from that garden to this one whose fingerprint holds, whole and once, and says
which of that garden's own proposals wait and which were taken, and nothing else. A shared folder both gardens could
write would have let either read, list or change the other's; a key that can only drop a proposal and ask after its
own cannot.

DELIVERED UNTIL ACKNOWLEDGED. A link cut midway, or a receipt lost on the way back, must lose nothing and double
nothing: a proposal leaves the sender's outbox only when the receiver's receipt names it, and the receiver lays the same
bytes once and says "was here already" the second time — so delivering again is always safe, and an address that
changes mid-transfer costs one more run. The sender is told when its proposal was taken, read from the receiving
garden's own `take` statement, never from a flag someone set.

## core/law/tools.yaml: tools[relay]

A MACHINE BEHIND NAT IS REACHED BY DIALLING OUT, AND THE RELAY GIVES ONE PORT AND NOTHING ELSE. A laptop at home or a
box in a shop cannot be reached, so it reaches: it opens SSH to an always-on peer of the same garden and asks that peer
to listen on one loopback port and forward it back. `bin/relay.py` reads that from the garden, in the network profile's
own words — a link is a `carry` through ssh that each end records, and the relay's port is a `serve` its link carries —
so nothing about a relay is configured apart from the facts that say it exists. It writes what each end is given: the
peer's ssh that never prompts, exits when its forward cannot be had and is started again until it holds; the relay's
account of the peer's name, with no shell, and an sshd Match block that allows one remote forward on one loopback
address and refuses local forwarding, a terminal, agents and tunnels, with keep-alives so a dead link frees its port in
about ninety seconds. That is the pattern a relay proved in the field before it was written down here; the suite has
OpenSSH's own sshd read the block back. Any always-on peer may relay; none is privileged. The tool changes no host: what
it writes, a person applies, or a ratified action plans with.
## core/law/namespaces.yaml: namespaces[passkey]

A PERSON SIGNS IN BY A KEY THEY HOLD, AND THE GARDEN NAMES THE KEY (design §10.1: daftard keeps no password). A passkey
is a key pair whose private half never leaves the person's device; what a page needs to know them again is its
credential id and its public key. Both go in the person's own bean as one name the namespace gives once — a dot between
the two, each in base64url — added by the gardener like any identity (class F). So a served page verifies a sign-in
against what the garden itself says, and the machine serving it keeps no list of its own: a key the gardener takes out
of the bean signs nobody in. A WebAuthn signature does not carry its key, as an SSH signature carries its fingerprint's
key, which is why the public key is in the name and not only a digest of it.

(core 4.25) THE SHORTEST KEY WEBAUTHN GIVES IS AN Ed25519 ONE, 56 CHARACTERS. The public half's lower bound was 58, and
an Ed25519 key in COSE — its type, its algorithm (WebAuthn requires `alg`), its curve and its 32 bytes — is 42 bytes,
56 characters of base64url: no EdDSA passkey could be named in any garden, and a page that met one could only refuse
it. The bound is that key's length; a longer one (P-256's 77 bytes, an RSA key's hundreds) was named before and still is.
## core/law/quantities.yaml: dimensions

THE DIMENSIONS STAND ON THE LADDER (2026-10-10, the operator: "time x length is a pair, mass is possible on it,
temperature … is possible on mass, information is possible on them … deconstruct those … and map them onto the right
organizational order step of our ladder"; ratified "yes all recommended"). The table was flat: six dimensions as
siblings. Each now says where it **stands** — the step it needs in order to be at all, by the ladder's own ways and
conditions — and what it **holds for**. Time and length are the frame's two faces (SI fixes the metre from the second
through c: one frame). Mass and charge are the elementary particle's two intrinsic properties, both on space-time, neither
on the other. Temperature stands on mass while an ensemble. Information stands on temperature: a distinguishable state
of a carrier, whose erasure costs at least kT ln 2 (Landauer); its meaning is reason's and no quantity. Money stands on
reason, on the said line. SI 2019's defining constants are the bridges: Δν(Cs), c, h, e, k.

A CARRIER AND WHAT LIVES IN IT ARE TWO (2026-10-10). The operator: "we need to relook at money information too, distinct
the carriers: a person is living in a body, a running instance is living in a host". Information was held for an
ensemble of molecules — the carrier, which stands at a temperature — and so was a copy of temperature's own bearer, and it
refused a document's size while letting a machine's used space pass as a measure of the machine. Its bearer is what is
carried: a pattern of distinguishable states, a document, an instance, a volume, a message — a sayable. The carrier says
what it can hold and what it holds (`hold: { by: nas, of: 2 TBy }`), as the gardens already wrote it, and what lives in it
is joined to it by its own verb: a host runs an instance (`run`), a disk carries a volume (`carry`), and a person's body is
the person's level while reason is its rung — one being, since a person has one body for a life, where an instance moves
from host to host and is its own. Money was right already: it is measured of the agreement and what is said under it,
and its carriers — a person, a wallet, an account, a banknote — say what they hold. Mass keeps no bearer of its own: the
foundation `weight` is its bearer, read wherever a mass is stated, and the law refuses a dimension or a kind that says
again what a foundation or its dimensions give.

INFORMATION IS A COUNT, HELD IN THE ORDER OF SAYABLES (2026-10-10). The operator: "we need to find the right path for
information … charge [is] as related as mass; I think it belongs to another table, path or step". Information stood on
temperature, as if a bit needed heat in particular; but a carrier keeps it as a charge, a magnetisation, a pit or a
pulse of light alike, and is related to each physical dimension as much as to temperature — so to none in particular.
What it measures is how many binary choices a sayable takes in its order (the taxis, whose positions are the ordinal
line's: byte 1024 of a file is a position, its size a region). That is a count, by the reason that made amount of
substance a kind and not a dimension, and it is how ISO/IEC 80000-13 and UCUM give it: dimension one, the bit and the
byte its units. So information leaves the dimensions for the kinds, `of: {}`, held by a sayable; a data rate is a count
per time. Landauer's kT ln 2 stays in its meaning as a bridge between a carrier and what it carries, never a step.

MASS AND CHARGE STAND ON A FIELD (2026-10-10). With the field beneath the dot, the two intrinsic dimensions stand where
they arise: mass is a field's energy at rest — an elementary particle's given by the Higgs field, most of a hadron's by
its binding's energy — and charge is how strongly a field couples to light's field. Both stand on `field`, possible-on,
as the operator foresaw "possible extra steps between"; time and length stay the frame's faces, temperature stands on
mass while an ensemble, and money on reason. Two of SI's seven are kinds
here, not dimensions, by reason: an amount of substance is a count of entities (the mole a unit of count), and a
luminous intensity is power as the standard eye weighs it (a kind standing on a perceiver).

## core/law/quantities.yaml: quantities

KINDS ABOVE THEIR DIMENSIONS, AND KINDS THAT SHARE THEM (2026-10-10). Exponents do not fix a kind: energy and torque
are both N·m, a frequency and a radioactive activity both s⁻¹. A kind may also stand higher than its dimensions (an
activity on the nucleus, a resistance on a material, a dose equivalent on tissue, an illuminance on a perceiver) and
hold for less than they do. A kind that shares another's units says whose (`units_of`): a weight is written in force's
newtons, an entropy in heat capacity's joules per kelvin. Weight (وزن) is the foundation's force, holding for every
body; gravitation (گرانش) is a step of the ladder, celestial body to galaxy, where directions are ordered, and its field kinds
need only the frame's dimensions, as gravitation is the frame's own geometry.

SINCE 4.0 the six kinds weighted by a perceiver's response — luminous intensity, luminous flux, illuminance,
luminance, luminous efficacy and the loudness level — stand on the rung sensitive, the power whose response weighs
them, not on the organism: a perceiver is a body that perceives.

## core/law/core.yaml: conditions[ensemble]

MANY PARTS SHARING ENERGY (2026-10-10). A temperature is energy shared over the many degrees of freedom of an ensemble
near a balance of it: no particle and no single molecule has one. Beside `balance` (life's steady state, never
equilibrium) and `proportion` (reason's), `ensemble` is the third condition a step is reached under; a step held
`while: ensemble` is reached only by a being made of it in number, never by the step itself.

## core/law/measures.yaml: lines[potential]

A VOLTAGE IS A REGION, A POTENTIAL A POSITION (2026-10-10). As a temperature reading is a position on a line whose
zero is absolute, a node's potential is a position on a line whose zero is a chosen ground; the voltage between two
nodes is the measure of the region between them, as a temperature difference is. Its positions are written against the
ground they are read from (`volt-scale`, `V:5@gnd`). Held vacant until a garden reads a circuit node by node.

## core/law/units.yaml: units[IRT]

THE TOMAN IS A UNIT OF THE RIAL (2026-10-10). Iran counts money in tomans every day and ISO 4217 names only the rial:
ten rials make a toman, exactly. It is a unit of IRR (`per: IRR`, factor ten), never a currency of its own, so an amount
in tomans converts into rials by the law and into any other currency only through an observed rate, as every currency
does.

## core/law/units.yaml: units[rack-unit]

(core 4.25) A RACK'S HEIGHT IS COUNTED IN ITS OWN UNIT, AND THE UNIT IS THE NETWORK PROFILE'S. EIA-310 fixes the rack
unit at 1.75 inches, exactly 0.04445 m (889/20000), and every rack and every device in one is sold and placed by it:
a rack holds 42 of them, a panel takes one. Said in metres alone the law could carry it exactly, yet nobody reads
`0.0889 m` as two units, and the gate's room for a rack (`hold` and `takes`, the measured rule) is judged in the unit
the rack is sold in. UCUM writes none, and the `U` racks print is UCUM's enzyme unit, so the code is the law's name, as
the attenuations' are. It is the network profile's (a garden that keeps racks keeps a network), so a unit row may name
a home as a kind's and a namespace's do: the profile's row lists it in `units`, the self-check holds the two together,
and rule `profile` refuses a quantity in it, in any role or form, in a garden that does not take the profile. Weighed:
metres alone, exact and no new law, which leaves the rack's own count unwritten; the row in the core, which gives every
garden a word only a network's has use for.

## core/law/crosswalks.yaml: crosswalks

A FOREIGN SYSTEM'S RECORDS ARE READ FROM STATEMENTS, NEVER KEPT TWICE (2026-10-10, the unified-tools design's P5.3; the
operator: "go ahead and finish it", then "go ahead with both"). daftard serves Odoo 17's own web client over a
garden's captured views, and the client asks for records: the companies, the departments. They are the garden's — the
organisation its gardener represents, the organisations `part` of it — so a crosswalk says, one row a model of one
series, which beans are its records and where each field is read: the bean's title, a role of one of its own
statements by a path, or a given value; a field of another model holds the record that path reaches, or (`inverse`)
the records that reach this one, or (`chain`) the first of that model reached by following the path again. That is
the mechanism FHIR's StructureMap and Darwin Core's mappings use, and a row is law because it decides what the garden is
taken to say to a system that will act on it. One reader, core/crosswalk.py, answers every client, so two can never
disagree; nothing it reads is stored. A company is an organisation someone represents in the garden, not every
organisation without a parent, which would take in every supplier; a department is one whose `part … of` reaches a
company. A record's number is the first 31 bits of the SHA-256 of its model and bean — the same everywhere, and two
beans that meet are refused by name.

## core/law/crosswalks.yaml: forms.crosswalk.vacant

A GARDEN'S OWN CROSSWALKS (2026-10-12; the operator ratified the draft that proposed them). A crosswalk was the
standard's alone, though every other kind of row the law keeps a garden can start in its VOCAB.md: a kind, a verb, a
system of positions. So a mapping one garden needs before any other has it — its accounts in a system it runs, its
organisations as that system's partners — could live nowhere but in each tool that writes or reads the system, each
learning it again. CONTRIBUTING says a fact's row starts in a garden and is promoted once it has held real cases; for a
crosswalk that start could not happen. Now a garden's VOCAB.md takes `crosswalks`, each row in this form, held to it as
the standard's rows are, and core/crosswalk.py, the one reader, reads them beside the standard's: no second reader, so
two can still never disagree. One name, one row: never a name the standard has. One model, one row, of a system and
series: the reader keys a series' rows by their model, so a garden's row of a model the standard crosses would stand in
for the standard's without a word. And whole: a garden's row is used where a bean of its kind is, a record to read, or
it says why it is vacant, which is what `vacant` is for. The standard's own rows do not need it. Considered and set
aside: the rows as data a tool reads for itself (a second reader of crosswalks); the standard's rows bound per
instance at once (a row for a kind of fact before any garden has used it, which usually generalises wrongly).

## core/law/crosswalks.yaml: forms.statements

WHAT IS IN FORCE, READ ONCE (2026-10-12; the operator approved moving it into the release). Two walk tools of one
garden each read for themselves what holds now. One read the decisions in force on its walk (their courses at the
walk's last step) less what a decision in force revoked. The other read each statement's `while`, a use's standing
(permitted through an employment, not forbidden through a decision) and an employment's end (the day of its
withdrawal). Two readings of one question can disagree, and a third tool would learn it again. core/inforce.py reads
it once.
- A statement holds by its `while`: a reading, read by bin/reckon.py, or another statement. A reading nobody can read
  is not known, said as such, and each caller says what that means for it.
- A decision is in force at a step its walk marks final, never at a step of a given name.
- What ends a statement is its own window, closed (core 4.30). Until then it was a statement of a verb the caller or the row
  named, a garden's own (a revocation, a withdrawal), since the standard carried no way to end one. No garden had
  written one when the window came, and two ways to end a statement would have been two answers to one question. An end
  another party decides is the statement's window closed, its act naming who decided it.
- A standing is the core's own square: a holding `permitted` or `obligatory` of it, and no `forbidden`.

The crosswalks read through it. Every path reads only statements that hold, so a sign-in name held while its course
has not arrived is no account yet. And the `statements` form lets a row read what is said elsewhere about a bean:
- a share's access, one record per grant in force;
- a person's groups, the uses in force in their employment;
- whether they are employed, an agreement that has not ended.
A path reads beans, so no `within` or `reached` (a row selecting beans by a path) names a row whose records are
statements: the beans a statement in force names are selected by `named_in`, the one way to say it.

Considered and set aside:
- each tool keeping its own reading (two answers to one question);
- the release naming the ending verbs (a garden's verbs in the language's code);
- records kept in a store of their own (read twice, kept twice).
Still to move onto it: bin/routines.py reads a need's `while` by itself, and keeps a need whose reading cannot be read.

## core/law/crosswalks.yaml: forms.field.from

A KEY INSIDE A FORM (2026-11-30, proposed). A path ended at a role, so what a role holds in a form — the day a clause
falls due (`clause.due`), whether a step is final (`walk.final`) — was read by no row whose records are beans, though a
row whose records are statements reads `<role>.<key>` already. A path's last step may name keys inside the form its
role holds, each one the form names (as core/law.py reads a form's attributes), read where the role's own value would
be: from the first statement of the verb, its filters allowing, whose form holds the key; and an import writes it back
inside the form. A role that holds no form has no key to read, and a path goes on from a being, never from a key inside
a form.

Considered and set aside:
- any key of any mapping (a key the form does not name is a misspelling the gate would not see, and a quantity's count
  is read through `unit`);
- the role's whole form read, and the key picked by the system's client (the system would learn the law's forms).

## core/law/crosswalks.yaml: forms.field.stands

THE STEP ITSELF (2026-11-30, proposed). `stands` read where a course stands by the walk's own form — before its first
move, at a step, a final step, an exit — so a system whose records hold one status of several open ones (an issue
tracker's open, active and resolved, none final and none an exit) could tell none of them apart: every step neither
final nor an exit gave the one value. `stands: step` reads the step itself, by its id on its walk, the reading
core/lines.py already gives, so no status is stored beside the moves; a `map` writes it as the system names it, and a
step the map does not name is nothing, never guessed.

Considered and set aside:
- a mapping keyed by the steps' ids beside the four kinds (a step whose id is `final` or `exit` would read two ways);
- a path to the last move's `at` (a path reads a bean's first statement of a verb, never its last).

## core/law/crosswalks.yaml: crosswalks[odoo-17.0-hr.employee]

AN EMPLOYEE IS AN EMPLOYMENT, NOT A PERSON (2026-10-11, the unified-tools design's P5.4; DECISIONS-NEXT §4, C4). Odoo's
`hr.employee` is one person's work for one company: a person employed by two companies, or employed again after
leaving, is two records there. So the record is the employment — the agreement the person `agree`s to as employee and
one of the garden's companies as employer, as an employment is already written (seed/COOKBOOK.md, the tile workshop) —
and what is the person's own is read from their bean, through it: a path runs through beans
(`agree[as=employee].by/title`), so a fact stays where it is about and is read where it is needed. The job is what the
employee acts for the employer as (`represent … as`, whose meaning names an employee): `agree … as` already says the
part each party takes. The department is the one the employment is `part` of, as a department is `part` of its company.
The work mail and phone are the person's names by `mail` and `e164`; the private ones are the same names sealed.

WHAT IS PRIVATE IS HELD, AND ONLY WHAT A FORM NEEDS (C4; MODEL: what harm can come of, git does not keep). The form's
private tab is carried by three fields, each `held`: the identity number (a name of a namespace that keeps its names
held, `tr-tckn` or `ir-national-code`, either, so neither country's stands above the other's), the private mail and
the private phone. A held field is read from sealed statements only, through what the host that keeps them resolves;
the reader decides nothing about who may see them, and a reader handed nothing to resolve them with reads none. A
birthday has no statement the law can say yet (a being's coming to be holds no day), and health no scheme the law
holds for it: neither is carried, rather than bent into a verb that nearly fits.

## core/law/crosswalks.yaml: crosswalks[odoo-17.0-hr.leave.type]

A KIND OF TIME OFF IS WHAT AN ALLOWANCE HOLDS (2026-10-12; the operator ratified the draft that proposed it). Odoo's
`hr.leave.type` is a kind of absence an employer grants — paid, sick, unpaid — and every request for time off names
one, so an absence read from a garden and written back without it is not the absence that was read. In the law an
absence already `use`s an allowance of its employment, a statement of it (`<employment>#<id>`); the kind is which
allowance: the being that allowance holds (`hold … of`), the terms of one kind of absence, a document the employer owns.
The amount, its window and what uses it stay the clause's (`amount`, `within`, `used_by`), on the allowance: they are
each employment's, never the kind's. So the row selects what an allowance reaches, `reached`, the other side of
`within`: the documents an allowance of one of the garden's employments holds, through any of the employment's `hold`s,
since an employment holds several. A kind granted to nobody is no record yet, nor one held only under an employment of
no company of the garden's. Its company is the one of the garden's that owns the terms, and none where none does, which
Odoo reads as a kind every company grants.

Considered and set aside: a path from the kind to its company alone, as a department is selected — every document a
company owns would be read as a kind of time off, its statements and its contracts with them; `part … of` the company,
which a set of terms is not; an agreement the company agrees to as employer and no person as employee, the employment's
neighbour, which takes in a collective agreement; the walk an absence is decided on, which two kinds may share; a word
in the allowance's `as`, which `hold` does not take and which would make the kinds words, not beings with a title. Not
carried: whether a kind needs an allowance (the garden says it of each employment, by the amount its allowance holds),
how its absences are approved (the walk's own form), the unit a request is counted in, whether it is paid, its colour
and its order.

## core/law/crosswalks.yaml: crosswalks[odoo-17.0-hr.leave]

AN ABSENCE IS A HAPPENING OVER DAYS, UNDER AN ALLOWANCE, DECIDED ON A WALK (2026-10-11, the unified-tools design's P5.4;
DECISIONS-NEXT §4). Odoo's `hr.leave` is one request for time off: whose, which days, and where its approval stands. In
the law a leave is a happening (`event`) placed over its days, `be … at: <extent>, as: presence` — the placement that
takes nothing of anyone, where `attend` takes the hours of those present. It is taken under the employment: it `use`s
the employment's allowance (the `hold` the clause of its leave is `of`, as the cookbook's tile workshop writes it), so
the employee is the employment and the department the employment's, read through it. Its days are read from its
extent as Odoo writes them — the first and last day in the Gregorian calendar, whatever calendar wrote them (no
calendar stands above another), how many, and the first and last moments of those days in the garden's own zone — and
never stored beside it. Its approval is the law's own walk (`procedure`, a course `be … as: order`, its `move`s): where
it stands is read from its last move by the walk's own form — a final step approved, an exit refused, any other to
approve, none yet to submit — the reading core/lines.py already gives, so no second state can drift from the moves.
A course on a walk the reader does not hold stands nowhere the reader can say, and says nothing.

ITS TYPE IS WHICH ALLOWANCE IT USES (2026-10-12, with `hr.leave.type`). An absence's type is read through the allowance
it uses, `use.of/hold.of`. A path's step that names a statement reaches that statement, and a next step of its verb
reads it alone: an employment holds several allowances, and its first would give every absence one kind. A step of
another verb reads the bean the statement is in, so `use.of/part.of` is the employment's department, as before. An
absence that uses the employment itself, and none of its allowances, is read through the employment's first, as every
path reads a bean's first statement of a verb: an absence names its allowance to be read whole. One under an allowance
that holds only an amount has no type, as the garden says none.

## core/law/crosswalks.yaml: forms.crosswalk.format

(ratified by the operator, 2026-10-18: "daftar import export in general", and the design of programme item 2b, "Ratify
as proposed")

ONE WAY IN AND OUT. daftar had a way in or out for each thing it took or gave: a table of FHIR's and Darwin Core's fields
read by one tool, Odoo's models read by another, a provider's spreadsheet by a third, a bank's statement by an asset's
adapters, a scan's index by a script in an estate's kit, a page's table by the view. Each read its format, mapped its
fields, named — or did not name — the act that knew what came in, and listed — or did not list — what it dropped. The
crosswalk already said what a record is in the law's grammar, for the way out; a row that also says how its records
come, and what act knows them, is read the other way by the same reader, so every way in and out is that one table and
the one tool that reads it. A field's path names the statement it writes; what is read through beans, a position, a
course's standing, cannot be written back from a field alone, and is said to be carried one way rather than guessed.

THE ACCOUNT. digest.py's rule — every line of a source carried, pointed at, dropped with a reason, or the run fails — is
the rule of every import: a value no field carries is listed, by its field and with how many records hold it, so the
person who reads it can see what the crosswalk does not say, and argue with it.

## core/law/formats.yaml: formats

A FORMAT IS A SYNTAX, NEVER A MODEL. A CSV file, a JSON document, a database's table hold records; what the records mean
is the crosswalk's, so one format serves every system that writes in it, and a new system needs a row of crosswalks.yaml,
not a new reader. Each format's guard is kept with it, so every export has it: a cell a spreadsheet would run as a
formula is written as text (found in the view's exports, 2026-10-10), an XML document that declares an entity is refused
before it is parsed (the bank statements' adapters'), a database another process commits to is copied in steps. The
formats no garden needs yet — a vCard, a mailbox, a Parquet table — are rows all the same, their vacancies declared, so
a garden that brings the first one finds its place.

## core/law/formats.yaml: readers

ONE TABLE OF READERS (2.13). The readers of a provider's table were a list of their own (`fetch_shape.readers`), the
bank statements' adapters another, inside their asset; a reader is a reader wherever it reads, so the law names each
once, here, with the profile it is `home` to, and its code is in one place (core/readers.py; a profile's in its asset).

WHERE A MAPPING CANNOT SAY IT. A path is one value to a listing and a chain of folders to the law; a folder's id is
minted from its volume and its path by a convention every tool that reads the catalogue relies on; a provider's
spreadsheet must have the columns it is read by. A reader is the code that says those things, named by the law so a
crosswalk can say which one gives its records, and kept to what a mapping cannot say: the `file-tree` reader reads any
listing of paths, so a disk's index, an archive's listing and an image's are one call.

## core/law/formats.yaml: conversions

A CLOSED TABLE. A field's value is read into a role and written back the same way: a moment as Exif writes it, a coding
by its system's url, a value inside a form. Each conversion says how it is read back, or that it is not, so a round
trip is proven or a field is honestly one-way. `named` finds the being a namespace names by a value — a camera by its
serial — and leaves `unknown` where none is, listed for a person, who alone establishes an identity (class F); its
namespace may be `given`, the one the import is told, because the namespace a garden names its devices' serials in is
the garden's own, and the law cannot name it.

## core/law/crosswalks.yaml: crosswalks[file-tree-folder]

THE CATALOGUE'S SHAPE, AS LAW. The store's design ratified how a disk is daftar's statements (2026-10-18, "Ratify as
proposed"): a volume held by its carrier, folders part of their parents and named by them, a file a holding of a
content under its name, a content named by its BLAKE3 and measured. The four file-tree rows are that shape as the
crosswalk of a listing, read by the `file-tree` reader; the catalogue's own importer, which wrote it by hand, is now a
call of them, and its rows read back identical.

## core/law/crosswalks.yaml: crosswalks[exif-image]

(the operator chose photographs' metadata as the first foreign system, 2026-10-18: "Photos' EXIF")

A PHOTOGRAPH'S CONTENT WAS PRODUCED BY A CAMERA. Exif says which camera, by its serial, through which lens, and when
the shutter was released, with the fraction of a second and the offset where the camera wrote them; that is a
`produce`, by the camera, of the content, through the lens, at the moment. A clock with no offset names no moment, so
its day alone is kept. The hundreds of other tags are counted and not carried, until a garden needs one.

## core/law/flows.yaml: flows[store-stated]

A DOCUMENT'S LINES, KEPT IN A STORE. A bank's statement of a year holds tens of thousands of lines, each said by the
bank's document; a bean can carry them (words-to-said) but not in those numbers, so a store keeps them, known by the
document's word, one act for all it states.

## core/law/flows.yaml: flows[store-derived]

WHAT A TOOL DERIVES, KEPT IN A STORE. The catalogue's contents are named and measured from the scans that read them:
a derive, kept in a store, as strong as its weakest reading. The first importer put it there with no row granting it;
the import now asks the flow law before it writes, and this is the row it is granted by.

## core/law/profiles.yaml: orientations

A DRAWING KEEPS THE FRAME OF WHAT IT DRAWS (2026-10-10, the direction design; the operator: "solve the right to left
and left to right problem once forever — the arrows' direction and anything else like the keyboard shortcuts should
reuse the same technique implemented in the view module itself", then "direction aware — left to right, right to left,
up, down, depth, time and every other aspect daftar knows", and "Yes, ratify it"). The core has two frames: a body
takes room in space∞time, a sayable takes a place in the taxis. A page is a sayable, read in the reader's script, so
what is said on it — an order, a timeline, a procedure, a flow from one being to another, a walk down a tree — runs
from the start of the reader's line to its end, and turns with the script. What it draws may be a body, and a body
keeps its own frame: the ladder's foundation below and what stands on it above (gravitation's up, `levels.yaml`
"where directions are ordered"), a map's north up and east right, more up on any metered line. The world does not turn
around when its reader's language does, so those rows never follow the script. One row an order says on which screen
axis it runs, which way, whether it follows the script, and the commands a key means for it; a page names a command
(next, later, up, in) and never a side, and `widgets/direction.js` is the one module that turns the rows into axes,
keys, glyphs and gestures — the view's own page, daftard's pages and the site load it from the release, so no
stylesheet or script can disagree with the table. The profiles' tables are held to their forms by the gate from this
change on, as the standards' tables are.

## core/law/registries.yaml: units_crosswalk_form

A STANDARD'S CODE OF A UNIT IS READ AS THE LAW'S, AND THE LAW'S IS WRITTEN BACK AS IT (2026-10-11; the units ladder's
§4 and §6, item 5, ratified with the rest of it: "yes all recommended"). An e-invoice writes its quantities in
UN/CEFACT's codes, a lab result names a LOINC property, a building model an IFC measure type, a survey EPSG's units, a
barcode GS1's application identifiers: each a code list of its own, and none of them UCUM, the law's spelling. One form
crosses any of them: a scheme names a registry of rows, one a code, each pairing it with the law's own row — a unit, a
kind, a line, a system's positions or its cells, a shape — or saying why it crosses to nothing. One form and not one a
standard, because what differs between them is which of the law's rows a code meets, never how a crossing is kept. The
pairing is daftar's judgment, so it is law, ratified and shipped; the provider's own table stays where its scheme's
holding keeps it. A row crosses to one target at most, so a code is never read two ways; of several codes crossing to
one target one is marked to be written back, so writing back is never a guess. The crossing keeps the law's distinctions
and does not take the provider's: a month an invoice bills is a cell of the calendar (`extent_form.level`), never the
duration its provider defines; a temperature read is a position on its scale (`lines[temperature]`), never a quantity;
and a code whose unit the law writes under another kind than the provider's is not crossed, since read through the
shared unit it would change its kind. Where a list says what a code measures on one axis and how its result is written
on another (LOINC's property and scale), a code is read through both, and a line named on one wins over a number or a
kind named on the other, which then says what is placed on the line: a body temperature reported as a number is a
reading on its scale, as the law has every temperature read, and a concentration reported as 1+, 2+ is a position on
the ordinal line, as the law has every ordinal judgment. A factor stays the unit's (units.yaml): a crossing names a unit, never a size, so a conversion has one
source.

## core/law/registries.yaml: knowledge_schemes[unece-rec20]

TRADE'S UNITS, AS AN INVOICE WRITES THEM (2026-10-11). Every UBL e-invoice, a Turkish e-fatura among them, writes a
quantity's unit in Recommendation No. 20's codes (KGM, C62, MON). UN/CEFACT publishes them as a spreadsheet, and its
terms are unsettled — the site's footer and its terms page disagree — so the table is held fetched, each copy its
fetcher's own use, and the question goes to UNECE when a case needs the answer. The crossing names 179 codes: each whose
unit the law writes; the counts of things, one count whichever code an invoice chose (C62 is written back: it is what
e-invoices write); the calendar's cells an invoice bills (DAY, WEE, MON, ANN), which Recommendation 20 defines as
durations — 86 400 seconds, a mean month of 2 629 800, a Julian year — and which no rent or salary means; and the three
scales' temperature readings. A code is not crossed where its unit is the law's and its kind is not: N/m is the law's
linear stiffness and 4P a surface tension, J/kg the law's gravitational potential and J2 a specific energy, g/L the law's
mass concentration and GL a density. Each says why, and the two whose kind the law does not hold yet are vacant,
`universal`. A pair and a set are counted in units of their own, as pixels and frames are: counts of different things
never convert into one another.

## core/law/registries.yaml: knowledge_schemes[loinc]

A LAB RESULT IS READ THROUGH WHAT ITS TERM SAYS (2026-10-11). A LOINC term names an observation by six axes, and two of
them are the law's business: its property — what kind of quantity it is, a mass concentration, a substance rate, a
presence — and its scale — how its result is written, a number, an ordered answer, a name, prose. So LOINC is crossed on
those axes, not term by term: some hundred thousand terms read through two short tables, and a term LOINC adds tomorrow
reads the same. A glucose in mg/dL is a mass concentration and refused in mmol/L, which is a substance concentration: the
two are the commonest confusion of a lab's units, and the property tells them apart. A temperature read is a position on
its scale, as the law has every temperature, though LOINC's scale calls it a number. A property whose kind the law has
not yet — a catalytic concentration (U/L), a number concentration (cells per litre), a molality — is vacant, `universal`:
a value of it is judged by its scale alone, and the reader says so. LOINC is downloaded by a person who signs in and
accepts its licence, so it is fetched; its terms are health data wherever they are written, so it is special-category.
Its licence names this use of its parts: to link them to an external terminology, with its notice.

## core/law/profiles.yaml: archetypes[sheet]

ONE PLACE WHERE A BEING IS CHANGED (2026-10-11, the view finished for a handplace; the operator, of a handplace built
page by page: "the edit mechanism for [the] case files [is a] disaster, a lot of edit buttons for some fields", and its
titles "should be ui editable at least via admin mode"; the design's decisions ratified as recommended the same day).
A page that types its own forms for each fact keeps a second copy of the law — which roles a fact has, which are
required, what fills each — and every copy drifts; a page that gives each field its own button makes as many writes as
buttons, each judged alone. The law already says what a being's facts are: its statements, each a verb whose row gives
its roles, their shapes, what is required and the default it derives. So a being opens as one sheet, the facts its
page's `fields` names for its kind; one Edit turns every fact the reader may write into the widget of its shape, and
one Save is one commit with one journal entry naming each statement added, changed or removed, which the gate judges
whole. "Admin mode" is no second interface: it is the same sheet for a reader a `grant … as: write` opens, and a
grant's `cover` may open the title alone.

A PAYMENT'S SHARES NEED NO FORM OF THEIR OWN. The law writes a payment and who bears it as statements of their own —
`pay`, and `bear … of` the payment, in shares (seed/FORMS.md, "Money between two people") — and a clause that asks a
payment is a position on the permission square `of` it. A sheet shows under each statement the statements that take
it as their `of`, so a payment is shown with its shares and the clauses that ask it, and each is changed where it
stands. A table of patterns ("a payment with shares") would restate what the statements already say, and drift from
them; the dependents are read, never declared.

## core/law/profiles.yaml: archetypes[queue]

ENGRAVED FROM A READING. What waits, when each thing falls due and who owes whom are readings: bin/leads.py,
bin/stale.py and bin/ledger.py read them from the statements each time they are asked, and never store them (manifesto:
once). A page that computed them again — a debt summed in the browser, a due day walked in a script — would be a second
reader that disagrees with the first the day one of them changes. So the queue, the timeline and the flows draw what
those tools read (`leads --json`, `stale`'s occurrences, `ledger --json`), and need no drawing module: a garden's
pages are pages of its own, never code of its own (`forms.page.attrs.drawings`).

## core/law/profiles.yaml: archetypes[timeline]

A REPETITION IS WALKED WHERE IT IS WARNED OF. A clause that repeats is placed on the timeline at each occurrence within
the drawing's `span`, walked by bin/stale.py's `occurrences` — the one function that warns of it and that the ledger
asks for when it next falls due — through the day, in the calendar it is counted in. A browser that walked it again
would hold a second calendar arithmetic. The week, the month and the list are three readings of one line, and the week
begins on the day the reader's region begins one (CLDR's `firstDay`), never a day typed for a language.

THE WEEK AS DAY TIMELINES (2026-10-14, the operator: "for the week we are going to treat cells as day timelines"). A week
drawn as seven boxes said what fell on a day and not when: two classes on one day were two strips of one cell, a
morning's and an evening's alike. A week is read for its hours — what is free on Thursday afternoon — so each of its
days is drawn as a timeline: the hours down the column, what takes them a block at them, overlaps side by side, and
what is kept in view without taking them (an attendance said transparent) in a narrow lane at the column's end, so it
never hides what does. The hours drawn are the week's own, from the hour its earliest begins to the hour its latest
ends, so an empty night takes no room. The month keeps the cell that shares its width among what takes hours: a month
is read for which days are full, and seven narrow timelines a week, five weeks deep, would draw nothing readable.
## core/law/profiles.yaml: archetypes[flows]

WHO OWES WHOM IS AN ARROW, ITS HEAD THE GLYPH OF NEXT. A debt runs from the one who owes to the one owed: a flow, whose
order runs along the reader's line (`orientations`), so its arrowhead points to the line's end in either script. The
amounts are the ledger's, netted per currency as `--between` nets a pair, exact — an uneven one shown as the fraction
it is. Between gardens the nodes are gardens and the arrows what went from one to another: what a garden took from
another (`take`), what it proposed to one (`propose`), what passed between them (`pass`).

## core/law/profiles.yaml: forms.drawing.attrs.actions

AN ACTION'S INPUTS, AS A PAGE ASKS THEM (2026-10-13, ratified by the operator). A page that starts a garden's own
operation — a payment booked to an account, a period closed, a bank's statement imported — asked each input as a line of
words, so a person typed an account's code, a payment's `<bean>#<id>` they never see on the page, a path on their disk.
An input now says where its value comes from: chosen `of` a reading's members or a scheme's rows (the account by its
name, a heading never), `many` of them (the people who share a cost), filled `from` the element the button sits on (the
payment of the row pressed — the host's to fill, so no page can name another), or a file the person chooses (`type:
file`). Each is the law's because the gate and every host must read it the same: what a person may be offered, and what
a host must refuse. A journal entry's lines and a payment's shares are not inputs: they are `book` and `bear`
statements written on a draft's sheet by the one write path, and the walk posts the draft — one way to write a fact,
never two.

AN INPUT A PERSON MAY LEAVE EMPTY (2026-10-13, ratified by the operator: "meaningful optional inputs"). A payment booked
to an account need not name a cost centre or carry a note, and a move reversed is reversed today where no day is said:
the walk states what each of them means left empty. Asking them of every person on every press, as an input that may not
be left empty must be asked, makes a page ask what its walk does not need. So an input may say `optional: "true"`, and
left empty, the walk is given no value of that name at all: absent, never an empty one, so no walk has to guess whether
nothing was said or an empty thing was. The word is `optional`, not `required: "false"`: it is the operator's, in the
shape `many` has, and `required` is already the law's own word one level up, the one its forms say of their attributes,
which an input saying it of itself would read as. Absent, an input is asked, as before, so every page written before
asks what it asked. Never optional is an input filled from the element, nor the clock's: a tool cannot run without the
row it acts on or the moment, and the host starts nothing where the element gives none. What else a walk needs, the law
cannot see: the host maps a tool to a walk in its own configuration, not in the ledger, and a walk declares no inputs. So
a walk refuses for itself when it plans, before anything is written, what it cannot run without (a reversal without its
reason); a page that declares that input optional starts a run the walk then refuses, nothing changed.

## core/law/profiles.yaml: forms.drawing.attrs.axes

AN AXIS NAMES AN ORDER, NEVER A SIDE. A drawing says which order runs along each of its axes — `{ inline: time }` —
and never "left" or "right": the side an order runs toward is the reader's script's, for a sayable, and the body's own,
for a body (`orientations`). The form names, for each axis, the orders whose row runs on it, so the gate refuses a
magnitude laid along the reader's line or time run down the page: a value that grows would grow to the left in a
right-to-left page, and the world does not turn around when its reader's language does. Absent, a drawing runs as its
archetype's row says (`archetypes` `axes`), the default being the law's and not the asset's.

## core/law/profiles.yaml: forms.drawing.attrs.span

WHY NOT `window`. The design named a timeline's extent `window`; the drawing's form already has a `window`, the funnel's
span in words, and one attribute cannot be prose for one shape and an extent for another. `span` is the word the
correlate block already uses for how far a time axis reaches, and the timeline's is the same thing: how far it reaches
on each side of the day it is read on, a length on time the gate reads as an extent.

## core/law/profiles.yaml: forms.drawing.attrs.writes

THE LAW GIVES THE FORM. An entry form that names a term and its attributes adds an entry of today's words, which a
garden of the core does not read. A form that names a verb is derived each time from the verb's row — each role and
qualifier drawn by the widget of its shape, what is required and the default from the row — and `preset` fills the
roles a drawing fixes (a card's payments, `{ through: card }`). What it adds is written by the one path a sheet's Save
takes, so a form and a sheet are judged alike. The term form stays beside it until today's words are retired.

## core/law/profiles.yaml: forms.drawing.attrs.new

A NEW BEING IS AN EMPTY SHEET OF ITS KIND. Making a being is a write like any other: its kind's sheet, empty, whose
first Save mints the bean's id and writes the file whole, then saves it. A person's id is minted opaque, `p-<8 hex>`,
its title the id, because a person is kept by name only on their own word (rule `consent`), and a sheet opened from a
page has no such word yet.

## core/law/profiles.yaml: forms.drawing.attrs.members.in.entries.says

A BOARD MEMBER SAYS ONE LINE (core 4.3; body VII.6 of the next machinery's design, ratified as written on 2026-10-24).
A member's `fact` names a value of its drawing, a number the page reads live; a board's parts carried lines of prose
as well — answers on the network, records to a share, renews by DNS — which no binding names, and they were kept beside
the page in its bean's details, unseen. `says` is that line, beside `fact`: prose the page shows as it is written.

## core/law/profiles.yaml: forms.page.attrs.fields

A SHEET IN ITS READER'S WORDS (2026-10-11). A sheet headed each fact by the law's word for it and drew every role of
every statement as a field: a gardener editing a case met `concern`, `move` and `can`, a picker offering `self`, a
course by its id, a person kept off git by the id git keeps, and a moment typed as the law writes it — the law's
internals, where they keep their clients, the step each case is at and what they are to do next. The law's words are the
page's to name: a `fields` entry may say what the page calls its fact (`label`, in the page's language), and name a path
into what `details` keeps, so a page names the parts of a record no verb holds yet as its gardener does. What a sheet
shows of a statement is what a reader keeps of it: a role that is the being itself, or a link to another of its
statements (the course a move is on, the request a clause asks), is structure, kept as written and never shown; a
statement another names is said by its own words (a step by its walk's); a being by how the page calls it, and a person
whose name this host does not hold as a person, never an id; a move made is history, and a new one is a step chosen by
its walk's words. The alternative — a names layer of a garden's own for its keys — would put a page's words outside the
page that shows them; a label sits on the page and changes with it.

A HELD RECORD'S FIELDS IN THE PAGE'S WORDS (2026-10-12, ratified by the operator: "Ratify it"). What a being points to
off git — a person's contact, a record of `details` — is written from its sheet by the host that keeps it, and its
fields need the page's words as much as its statements do: a phone, a level, named in the reader's language, never
their keys. A page names one by the record's key and the field (`contact.phone`, `intake.level`), as it names a path
into `details`, and the record itself by its key alone (`intake`), for the words its fields are gathered under; on
the host that keeps the record it is read under that key, as a reading reads one (`bin/held.py unsealed`), and nowhere
else. It is opened only as every held value is: to the gardener, or to whom a
grant names its part (`core/law/core.yaml: rules[harm]`). A page that names a record's fields may also make one for a
being that has none, its fields the ones the page names.

A READING ON A SHEET (2026-10-14, ratified by the operator: "A sheet field as a reading"). A person's sheet showed what
the person's bean says and nothing of what the garden reads about them: opening the friend a gardener's books said owed
her thirty thousand showed a summary and "this page names no fact of a person". What a garden knows of a being is often
read, never stored — a person's account, the payments a case moved, the services a host runs — and a sheet that may show
only stored facts sends its reader to another page to find it. A `fields` entry may therefore name one of the page's own
readings (`reading`): the card gives it the being it shows as its first input, and draws what it gives under the
entry's label, read as the card is opened. The reading stays the page's — one grammar, bin/reckon.py, with no reading
language of the sheet's own — and the being is an input the asker says, as any reading's is; a person's account is the
books' step with `party`, which the sheet draws as the books draw a ledger. The alternative, an archetype that draws a
sheet's readings, would have made a second place where a page's readings are named.

## core/law/profiles.yaml: forms.page.attrs.drawings

A PAGE OF READINGS NAMES NO CODE. A drawing module is the garden's code, which the host runs. The four archetypes
engraved from readings need none, so a page whose drawings are all of them names none, and a garden whose pages are
only readings carries no code of its own; the module is required where a drawing is drawn by it (`view check`).

A TABLE OF A READING IS A READING TOO (2026-10-11). A table of the members of a reading, one line each and a column per
path, needs nothing a module adds: its lines are the reading's members, its cells the values at each path as they
stand, read each time as every other reading is. Asking a garden for code to draw one — a list of its clients, its
cases, its contracts, the plainest page a person keeps — gave that garden code of its own for what the release can
read, and code a host must run. So on a page that names no module a table of a reading is engraved: each line a member
the reader may read (or whose parts its columns read, as a grant's `cover` may open parts alone), each cell shown by
the widget of what it holds, a day in the reader's calendar, an amount at its currency's places, a being by its title,
and each line opening its being's sheet. The alternative, a `table` row of its own among the engraved archetypes beside
the module's, would have made two archetypes of one shape; a table of a series, and a table on a page that names a
module, stay the module's, so no page that draws one today changes.

## core/law/registries.yaml: knowledge_schemes[ifc-4x3]

A BUILDING MODEL'S MEASURES ARE THE LAW'S KINDS (2026-10-11). An IFC model types every number by a measure type
(IfcLengthMeasure, IfcThermalTransmittanceMeasure) and states once, for the project, the unit each kind is in — an SI
unit with a prefix, or a unit converted from one. Both cross: a measure type to the kind it measures, an SI unit to
UCUM, so a wall's U-value is a thermal transmittance in W/(m2.K) and a door's width 900 mm, as the law writes them. The
structural and hygrothermal measures whose kinds the law does not hold — a modulus of elasticity, a section modulus, a
warping constant, a viscosity — are vacant, `universal`: a garden that keeps a structure will want them, and none is
made up before it does. IFC's moment of inertia is a section's second moment of area (m⁴), not the law's, which is a
mass's (kg·m², IFC's rotational mass): one name, two kinds, kept apart. A conversion-based unit is the model's own
naming of a factor to an SI unit; it is read by that factor, exactly, so a foot is the law's foot whatever the model
calls it, and a factor that is a rounding of π meets no unit at all. The schema is buildingSMART's, CC BY-ND, fetched by
each machine; the crossing names its types and changes none.

## core/law/registries.yaml: knowledge_schemes[epsg-uom]

A COORDINATE'S UNIT IS EPSG'S, AND THE LAW'S (2026-10-11). The law places a being by EPSG's coordinate reference
systems, and each says the units its axes are counted in by EPSG's code: 9001 the metre, 9122 the degree, 9003 the US
survey foot of the American state planes. The crossing names every one of EPSG's 95 units, and each it crosses is the
size EPSG states — so the crossing is checked against the provider, not only written beside it. The US survey foot
(1200/3937 m) and the yard join the law's units, being units of length the world counts in; the surveys' own historical
feet and chains, each defined by its own bar or ratio, do not, and say so. A degree written in minutes and seconds, or
with its hemisphere's letter, is a notation of a degree, read by its parts, never one count. EPSG's year is the annus
the law already holds (31 556 925.445 s), so a rate of plate motion per EPSG's year is per annus, and is not the law's
millimetre per Julian year. The dataset is downloaded by a person who signs in; it is fetched, never shipped.

## core/law/registries.yaml: knowledge_schemes[gs1-ai]

A BARCODE'S MEASURE IS READ WITH ITS DECIMAL POINT (2026-10-11). A GS1 element string writes a measure as six digits
and puts its decimal point in the application identifier itself: (3103)001250 is 1.250 kg, (3102)000125 is 1.25 kg.
So a family of identifiers crosses as one row, `310n`, with `decimals: n`, and the reading puts the point where the
AI's last digit says; written back, the law's 1.250 kg chooses its AI by the places it was written with, and is the
same element string again. A count is what was written, never rounded: 1.250 kg stays three places. Several families
measure in one unit and differ in what they measure — a net or a gross weight, a parcel's length, width or height —
which the law says in the statement that holds the value, never in its unit; the law's value is written back as the
first of them. GS1's ounce (357n) may be a weight or a volume, so it is not crossed; an amount whose currency each value
names carries its unit with the value, and no crossing fixes it.

## core/law/registries.yaml: knowledge_schemes[cldr-units]

A UNIT IS SHOWN IN ITS READER'S LANGUAGE, BY THE NAMES THE WORLD SHARES (2026-10-11). The law names its units in
English, its working language, and a widget shows a value to a reader of Persian or Turkish too. CLDR is where the
world's software keeps those names, under a licence that lets them travel, so the release carries them — the names
only, in the three languages, and nothing of CLDR's patterns — and each machine may fetch a later CLDR as any provider
is fetched. CLDR names units by its own ids, so the ids cross into the law as every standard's codes do: `length-meter`
is the law's m, its month a calendar's cells and never a duration, its Celsius a reading. A unit of the law that CLDR
does not name keeps its English name; none is made up.

## core/law/systems.yaml: systems[geonames]

A GAZETTEER'S ROW SAYS WHICH FEATURE, NEVER WHICH BEING (2026-10-11, the place lookup of the design's §12). A place a
person picks is written as a coordinate in a named system, and beside it the identifier it was read from, so a reader
can see which mapped object was meant and read it again. An OpenStreetMap element was a position already; a GeoNames
feature is its sibling, and so a position too, establishing nothing: GeoNames merges two rows of one place by deleting
one, with no forwarding from the row that went (its daily deletes file), and one place may still have two rows. Its
id is digits, and digits alone are a geohash's spelling, a port's and a year's, so the form carries the system's name
in itself (`geonames:112931`), as `ordinal:` does: a bare id would be read as a cell of the geohash grid.

## core/law/registries.yaml: knowledge_schemes[geonames]

THE WORLD'S PLACE NAMES, FETCHED A COUNTRY AT A TIME (2026-10-11). GeoNames exports the whole gazetteer every day, one
file a country, under CC BY 4.0: a garden needs the countries it works in, not the world's 422 MB zip, so the scheme is
fetched in parts, each country alone, and the parts a machine holds are read as one table. Its names include each
place's names in other scripts (Iran's in Persian), which a lookup searches; its population and feature code say which
of two places of one name a reader more likely means. Nothing of it is shipped: a machine reaches the provider, or a
person hands it an unchanged copy, which the licence allows.

## core/law/registries.yaml: knowledge_schemes[osm-places]

THE MAP'S PLACES, AS THE PLACE SEARCH READS THEM (2026-10-11). A lookup served by Photon reads OpenStreetMap through a
dump of each country that GraphHopper publishes every week; the law names that dump as its provider's file, so a
garden can say which copy its places were read against, by its data timestamp and its SHA-256, and a machine inside a
national cut can be handed the same bytes the place search was built from, checked by their checksum. Of a dump's
objects the gazetteer keeps those at the scale a person names where something is — a country, its divisions, a city,
a village, a district, a locality — by Photon's own layers, with their names in the law's English and its widgets'
Persian and Turkish: some seventy thousand for Iran, of a million and more that also hold every street and house,
which stay the search's. The map is a capture of its contributors' truth (ODbL 1.0), and its element ids establish no
identity.

## core/law/registries.yaml: knowledge_schemes[col]

WHAT KIND OF ORGANISM, ORGAN OR PART A BEING IS, IS A CODE OF A SCHEME, NEVER A KIND (core 4.1). The law names no
heart, no bee and no pulley: the standards that do are the publishers', and the law points at them. Each of the open
schemes of known beings was measured first on a test set of 126 generic definitions — 68 at a position of the ladder,
58 processes, checks and designations at none — and taken as each licence allows: fetched by every machine from its
provider, never shipped, the licence quoted from its source. The Catalogue of Life leads for organisms, NCBI's taxonomy
beside it; UBERON, the Hymenoptera and Plant ontologies hold anatomy, the Cell Ontology cells, ChEBI substances, the
IUCN typology ecosystems, ETIM and the CPV made things. Each names the positions its codes classify (`at`), so the gate
refuses a taxon of a host and an organ's code of a material, and the finder asks a scheme only for what it classifies:
by name alone, UBERON answers `piston` and NCBI answers a nut with a taxon. The made line is held only in part — the
finer parts of an assembly and a part's features by no open scheme — and what fills it waits for daftar's own
description of mechanics.

## core/law/registries.yaml: knowledge_schemes[wikidata]

ITS CODES CHECKED HERE, NOTHING ASKED THERE (core 4.1). Wikidata's structured data is CC0 and holds most of what the
open standards hold between them, and a code of it may be written beside theirs. Looking a being up there sends its
words to a party outside the garden, which only the gardener grants (the flow law's `sent-out`); this garden grants
none, so the finder holds no way to ask, and a code of it is checked by its form alone.

## core/law/registries.yaml: knowledge_scheme_form.fetch

A PROVIDER THAT SERVES ITS TABLE IN PARTS IS FETCHED A PART AT A TIME (2026-10-11). A gazetteer of the world is
gigabytes; its provider serves it by country, and a garden uses the countries it works in. `part` names the form a
part's name takes, and `{part}` in `from` where it goes; each part is kept as its own copy under its own checksum, a
later copy of a part replaces that part alone, and the newest copy of each is read as one table — so no country is
privileged by being the one a release happened to fetch, and none is fetched that a garden does not need.

## core/law/verbs.yaml: verbs[book]

A BOOKING IS A MOVE (2026-10-13, the books' design; the operator: "generalize the most complex but meaningful
accounting", then "the daftar's goal is to implement the accounting with the primitive cocepts like charge and
orderedness as direction of moves"). The verb booked a payment to an analytic code, in a share: where a cost belongs,
and nothing more. Double entry is the same act read whole. Value is a charge that moves: it leaves one position and
arrives at another, so a booking names where it comes from (`from`) and where it goes (`to`), the roles a `pass` and a
flow already give a movement; what a position holds is its net charge, what arrived less what left, and is read each
time from the moves the garden holds, never stored — as bin/ledger.py has always read who owes whom. Debit and credit
are the field's words for the two polarities, arriving and leaving, never columns of the law; conservation is double
entry, since each move leaves one position by what it brings to another.

ONE SIDE SAID, THE OTHER READ. A payment already says who paid, through what, who bears what share and what it settles.
A booking that names one side takes the other from the payment: the account that stands for its means, each other
bearer's current account. So a payment's facts stay in the payment, said once, and the books add only the entity's
judgment of where its part belongs. A booking of what is no payment — the books' opening, a measure counted, another
booking — names both sides and an amount, since nothing else says them.

THE REVERSE OF A MOVE IS ITS REVERSE SENSE, NOT A NEW WORD. A correction in books is never an erasure: the move is
booked again with its ends exchanged, from the day of the correction. That is the move read against its direction —
the sense an orientation of the view already carries as `1` or `-1` — so the law says `sense: "-1"` on a booking of the
move, naming no side, and keeps no verb `reverse`. A booking that names a side moves along it; one in the reverse sense
names the day it is read from, since the move it reverses stays where it was.

THE ENTITY'S PART. Bookings stated in amounts under one analytic plan still add up to a whole, as before — now the
entity's part of the payment, its share of what the payment's bearers bear, and the whole where none bears it. One side
of a chart may be booked in part: what no booking places waits in the account whose role is `awaiting`, a line not yet
judged, rather than being refused.

## core/law/verbs.yaml: tables.senses

The two senses of a move, as the orientations of the view write them: `1` along its direction, `-1` against it.

## core/law/verbs.yaml: verbs[match]

ONE MOVEMENT, COUNTED ONCE (2026-10-13, the books' design; the operator kept it the one new word). A bank's file read
into the garden and the payment said where it belongs are two records of one movement of money, and books that read
both would count it twice. `match` says they are one: the record said carries the bookings, the line read is its
evidence, and their amounts agree in each currency. No other word of the law says it: `respond` confirms another's
statement and `same_ground_as` crosses schemes, and neither makes two statements one movement. A payment is matched
once in an entity's books, wherever the match is written, so the gate reads the garden whole for it.

## core/law/profiles.yaml: elements

WHAT AN ACCOUNT IS, IN A PUBLISHED LIST NO CHART OWNS (2026-10-13, the books' design). Every chart of accounts — a
country's, an ERP's, a household's — sorts its accounts under five elements, and the IFRS Conceptual Framework names
them (§4.2): asset, liability, equity, income, expense. Taking them as rows of the profile, and leaving every chart a
scheme a garden keeps, makes no jurisdiction's chart the law's. Each element is read in a sense, as each order of the
view is: an asset or an expense holds what arrived at it, and a liability, equity or income what left it, so a balance
is shown as a magnitude in its own sense and no sign is stored.

## core/law/profiles.yaml: date_styles

HOW A DAY IS WRITTEN FOR A READER, IN INTL'S OWN WORDS (2026-10-13): short, medium, long, full — the styles every browser
writes a day in (`Intl.DateTimeFormat` `dateStyle`), the words view_prefs keeps. Its own table, so the form below takes a
row of it and the gate refuses another word by name.

## core/law/profiles.yaml: currency_displays

HOW A CURRENCY IS NAMED FOR A READER, IN INTL'S OWN WORDS (2026-10-13): symbol, narrowSymbol, code, name (`Intl.NumberFormat`
`currencyDisplay`), the words view_prefs keeps.

## core/law/profiles.yaml: forms.reader_preferences

A READER'S WAY OF READING, KEPT OR CARRIED AS A BEAN (2026-10-13, ratified by the operator: "a standard way to digest
them as bean for backup and transfer purposes, two way transformability"). A reader's preferences are kept with their
account on the host they read on, never in a garden: a way of reading is no fact of the garden. But a person backs up
what they set, and carries it to the next machine, and that wants one form any tool and any gate can judge — not a
convention of one tool kept in `details`, which no gate checks. So the view profile says it: its tables `date_styles`
and `currency_displays` are Intl's own words for how a day is written and a currency named (the ones view_prefs keeps),
and its form `reader_preferences` holds the tag (`locale_tag`), the day's style, the currency's naming and, where a host
keeps them garden by garden, the garden's id. A bean holds the form as the view's verb holds its other forms: a `draw`
of the reader by the bean (`preferences`), as a page is a `draw` of its drawings — a bean's header is closed (a fact is
a statement), so the form rides on a statement, never on a key of the header. The host's own file stays the source:
`view_prefs.py export` writes the bean from it, `import` reads one back into it, each losing nothing.

## core/law/profiles.yaml: account_roles

The parts an account plays in the books' own readings, one account of a chart each: where an unplaced part waits
(`awaiting`), where a payment whose means nobody said is held (`unsaid`), where a period's result is kept (`earnings`),
where a tax is held (`tax`, vacant until a tool computes tax lines). A reading finds the account by its role, never by
a code, so it reads any chart.

## core/law/profiles.yaml: forms.chart

A CHART IS A SCHEME THAT SAYS WHAT EACH ACCOUNT IS (2026-10-13, the books' design). Codes in a tree with levels are
already the core's: a garden keeps its analytic plans as a scheme. A chart of accounts is the same tree with five more
columns — its element, the being an account stands for, the kinds of party whose accounts it holds, its role, the day it
closed — so it is a scheme naming the profile's form, and its rows are held to it by the gate: a column neither the
scheme's nor the form's is refused, and so is a postable account that does not say what it is. An account stands for
a being — a bank account, a card, a cash box — so a booking may name the being, and a payment's means is read as that
account. An account a booking used is closed on a day, never moved or deleted, since the bookings that name it stay. A
chart's row may carry an account's name in a language (`name_<lang>`), as any scheme's may: a book is read in its
reader's language.

## core/law/registries.yaml: knowledge_scheme_form.form

A scheme may name a form of a profile the garden takes, whose attributes its rows hold beside its own code, level,
parent and name: the accounting profile's `chart` makes a scheme a chart of accounts. One key, so the next profile with
a tree of its own codes takes the same mechanism rather than a scheme form of its own.

## core/law/lines.yaml: operations[books]

THE BOOKS ARE A READING (2026-10-13, the books' design). Each account's net charge through a day — what arrived less
what left, per currency — is read from the moves the garden holds by the accounting profile's asset, never stored, as
`apportion` reads where amounts belong. A reading is what a `pin` rests on, so a period's close is this reading pinned at
a commit, and needs no word of its own.

ONE PARTY'S PART (2026-10-14, with the sheet's reading the operator ratified). An account that holds parties — a
persons' current account — is one account in the chart and a detail for each person in the books, as a bookkeeper's
floating detail accounts are: the person is the detail, never a row copied into the chart. `party` reads one party's
part of each account that holds it, so "what Ali owes me, and in which account" is a reading like any other, and a
person's sheet reads it of the person it shows (`forms.page.attrs.fields`, `reading`). Its day (`to`) may be an input,
the reader's clock, so a page that shows today's account names no day.

## core/law/profiles.yaml: profiles[accounting].asset

The books are read by one reader, the profile's asset (`assets/accounting/lib/books_read.py`): a garden that takes the
profile receives it, and every reading — the vouchers, a trial balance, a ledger, profit and loss, the balance, what
awaits an account, the reading `books` a close pins — goes through it, so two tools never read one garden's books two
ways.

## core/law/profiles.yaml: forms.drawing.attrs.chart

A TABLE OVER A CHART'S CODES (2026-10-13, the operator's choice: "A table over chart codes", alternative 2 of the books'
archetype). A trial balance and a ledger are what a bookkeeper reads, and their rows are the accounts of a chart in its
order, each figure read from the moves, never stored. Asked whether that wanted an archetype of its own, the operator
chose a second kind of row for `table` instead: a table lists a reading's members, a series' positions, or a chart's
codes — one of them — and its columns read, for a chart, a figure of each account as the accounting profile's asset reads
it (`code`, `name`, `element`, `opening`, `debit`, `credit`, `balance`), per currency, with the totals. One archetype
answers "which ones, and what each holds" for beings and for accounts alike. Its columns follow the taxis in the order the
page lists them, so a book written right to left reads the debit at the right; each account is drawn by its name in the
reader's language; a reader sees the books of a being only where they may read that being, and a ledger's line names its
bean only where they may read it.

A LINE FOR EACH PARTY (2026-10-14, ratified by the operator: "Chart table: a row per person"). A persons' current
account drawn as one line mixed every person's debts into one balance — what a friend owed and what was owed a partner
netted into a figure nobody owes — and named each person only inside a line's note, in the reader's English. An account
that holds parties now draws a line for each party its lines name beneath it, each opening its own ledger, and a line
for its lines that name nobody, which waits for a person; its own ledger names each line's party and why the line is
there (a share, a payment, what is owed back, what a clause asks), as data the page words in its reader's language. What
a party owes is read twice — from the books, and from the agreements by bin/ledger.py — and where the two differ the
table says so, under it: one truth of who owes whom, or a difference shown.

## core/law/lines.yaml: operations[fit]

PATTERNS, CLASSES AND PREVIEWS ARE ONE THING (2026-10-19, programme item 3, the operator's note: a pattern module that
"bears the weight of the other systems grouping in general"). A name's pattern, a class and a preview are a grouping
seen three ways — the rule, its members with what is set apart, its one line — so each is a reading: derived, read each
time, never written ("Read each time", 2026-10-19), and what a person says of a member stands above it. `fit` is the
rule that groups by a name's shape. It reads the registry first ("keep a list to handle existing patterns and actively
add to it") and mines what the registry does not know, offline, deterministic, without a model: a run of digits is a
date only where its calendar has every day it names, and where two calendars have them both are said and none chosen.
The operation is `fit`, not `shape`, because `shape` is the core's word for what fills a role.

## core/law/lines.yaml: operations[inherit]

"A DIRECTORY POSITION AS AN ORG/COMPANY/JOB RELATED GOES RECURSIVE" (the operator, 2026-10-18). A code said of a whole
holds for its parts down `part` and for the contents its folders hold, as a verb's default holds where nothing is said
(rule `placeholder`): read, never written, so a million files need no million statements. A nearer word stops it — an
exception is a `classify` of the part — and so does a member that does not fit ("machinery to exclude unrelated 'just
placed there' data from that root"): by kind, day and shape, two of the three, as the grouping weighs them. A content in
two folders of two codes holds both ("multiple relations for possible concepts should not create infinite loops"):
`part` is acyclic by rule `order`, a content is held and never holds back, and a scheme's own cycle is refused by name.

## core/law/lines.yaml: operations[shared]

WHAT SEVERAL CURSORS SHARE IS A COMPUTATION OF ITS OWN (the board's finding 4, ratified 2026-10-19): the contents two
disks both hold, by the pair of folders they sit in, is not the intersection of each disk's neighbours on the board but a
reading per relation, which the aspect names.

## core/law/lines.yaml: operations[score]

HOW GOOD A FORECASTER'S CHANCES ARE IS READ, NEVER STORED (core 4.7, ratified by the operator on 2026-10-28): the scores
change as outcomes are said, so they are read from the chances and from what came each time they are asked. The Brier
score (Brier, 1950) is the mean of the squared differences between chance and outcome, exact in fractions. The log score
is the mean of the negative natural logarithm of the chance given to what came; it punishes a confident miss without
bound, so a chance of 0 or 1 given against what came makes it unbounded, and the reading names that forecast. A score
alone says little: the base rate, the share that came, is what one who knows nothing else would say each time, and its
scores are what a forecaster must beat; the skill is one less the Brier score over the base rate's, a skill score
against that reference. Calibration says whether the chances mean what they say — of the forecasts near 0.7, about
seven in ten should have come — read in bins of equal width, the last holding 1, so every forecaster is binned alike.
A forecast is resolved only by an outcome said through a source other than its own: a model that says what came of its
own forecast is not read as having been right, and the reading names that outcome.

## core/law/lines.yaml: slots

A TEMPLATE IS DATA, NEVER A FORMULA. Its varying parts are a closed list, each with what it matches and how it is read,
so a pattern row evaluates nothing: a counter is a position on an ordinal line whose gaps are positions nobody holds
(the `ordinal` line, 28.0), a date a day of a named calendar, a digest a digest. The law's patterns are ASCII, as every
pattern of the law is; a world's names are read with their digits of any script as ASCII digits at the boundary, and the
two slots that read letters of any script say so in words.

## core/law/lines.yaml: groupings

"WE WILL HANDLE THE ARCHETYPES USING PROFILES" (the operator, 2026-10-18), named `groupings` (2026-10-19) because the
view's `archetypes` already means the shapes a drawing takes, and the law keeps one sense per name. Each row is a
standard reading a profile brings, as `ordering_keys` carry theirs: a camera's run of names, a photo day, a root's
class, any list of names for the gate's replies, a watcher's passes, and accounting's lines of one merchant — "a
category of the accounting moves are also similar entities". A garden adds its own in VOCAB.md; the law judges each as
a reading of its closed list. A day is grouped in the asker's calendar, none privileged.

## core/law/lines.yaml: selection_form.line

"PREVIEW MODULE TO PROVIDE IN VIEW AND GATE REPLIES" (the operator, 2026-10-18). A group shown in one line in place of
its members — `IMG_7378–7395.CR2 · 18 · 2 missing · 2013-05-10 · 5D Mark IV` — its fields named by its grouping, each
written by its value's own writer, so a refusal naming a thousand beans names their groups.

## core/law/profiles.yaml: forms.pattern

THE REGISTRY IN BOTH PLACES (2026-10-19, "Both"). A scheme of the form `pattern` holds templates beside its codes, as a
chart holds accounts: the release ships only conventions their publishers document (DCF's), and a garden extracts its
own, each accepted pattern a journalled write, never a RULE-CHANGE (F9). `suggests` ties a name's syntax to classes, its
meaning; `marks` lets a file's name speak for the folder that holds it (a `package.json` marks a code tree); `within` and
`beside` keep a word that means two things in two places to its place (`bin` is a build's only inside a code tree;
`.pot` is a gettext template beside `.po` files).

## core/law/profiles.yaml: forms.class

A CLASS CODE MAY STAND FOR A BEING, as a chart's account does, so a folder classed `work:orchard` and a payment booked to
`work:orchard` are one grouping seen from two profiles. `apart` marks the codes whose members inherit nothing — a
program's tree, a system's dropping, another's code placed there — as the operator's review of the first roots decided
(2026-10-19).

## core/law/profiles.yaml: aspects

"ASPECT IS GOOD" (the operator, 2026-10-18): the board's frames, each a relation through the cursor laid out by an order,
became a table of the view per profile (finding 3, 2026-10-19), so the board reads them from the law rather than from
its own file. The law's older prose said "aspect" for a kind of line; it says "line" since this release, so the word has
one sense (2026-10-19).

## core/law/profiles.yaml: archetypes[cursor]

A SAVED BOARD IS A PAGE (finding 2, 2026-10-19): a `draw` whose drawing is a cursor and the aspect it shows first, saved
by the sheet's one Save; the trail of cursors stays the reader's history, which is no fact.

## core/law/registries.yaml: knowledge_schemes[media-types]

A FOLDER IS WEIGHED BY THE FAMILIES OF ITS MEDIA (the operator, "weighting the directory for the daftar's known types of
the media"), and the list is fetched from its publisher (2026-10-19, "Fetched shared-mime-info"): freedesktop.org's
database names every type with its globs and its generic icon, and the generic icons are the published families. It is
GPL-licensed, so the release carries none of it; a machine that installed it reads its copy where nothing was fetched.

## core/law/formats.yaml: clock_epochs

A CAMERA THAT NEVER SET ITS CLOCK WRITES THE EPOCH IT COUNTS FROM (the operator, 2026-10-19: "handle the min date time on
a camera without datetime set"): one archive held 357 pictures filed under 1978–2002 — compact cameras at 1980-01-01
00:00 and the seconds since they were switched on, a phone at GPS's 1980-01-06, a phone at a two-digit year's 2000. Each epoch is a
published one, and a moment within a month after one is no moment: the picture's day is read from its neighbours on its
camera's counter, where they have days.

## core/law/crosswalks.yaml: forms.field.else

AN OLDER BODY WRITES ITS SERIAL ELSEWHERE (2026-10-19): some twenty thousand pictures of one older Canon body state no
Exif serial and state it in Canon's maker notes, every one of a sample of forty. A field may read a second tag where the
first holds nothing, the same way, into the same role — the form had no "or".

## core/law/crosswalks.yaml: crosswalks[quicktime-movie]

A VIDEO STATES ITS MOMENT IN ITS MOVIE HEADER, in UTC as the format says, which exif-image did not read; a header of
zeros, or one on the 1904 epoch, is a clock never set.

## core/law/guards.yaml: guards

A RULE THE GARDENER STATED IS REFUSED AT THE AGENT'S ACT, NOT FOUND LATER IN A JOURNAL (the operator, 2026-10-23: "we
need to make sure that zsh bash mistake won't happen again", and on trust: "make law inforce really inforce and prevent
the memory based mistakes of the agents we recorded"). Measured first: the agents knew the rule; the harness ran their
commands through another shell than the one they wrote for, and text meant for one interpreter, carried inside
another's quotes, lost words and let a journal entry say what had not happened. A guard reads the words of an act, so it
narrows such a trap and cannot close it; what closes it is the executor being the garden's shell and other text going
through files, and the refusal makes the file the easy way. The table is closed, as a reading's operations are: a guard
is a row the law states and a function the release ships, held to the row's vectors, so a gardener names a guard and
never writes one, and the same act gets the same verdict on every system; a garden's own guard would be a new power.

## core/law/guards.yaml: guards[one-text-one-parser]

(core 4.24) A DOUBLE-QUOTED ARGUMENT IS REFUSED FOR A BACKQUOTE ALONE. The clause refused one that held a backquote or
`$(`, both of which the shell runs before the command sees the text. They are not alike in how they come to be there: a
backquote is what prose holds by accident, a code span in a save's body or a commit message, and runs a word of it as a
command; `$( … )` is written on purpose, the shell's own way to keep a command's output one word, and its arithmetic
neighbour `$(( … ))` runs nothing at all. Measured over the agents' sessions on one machine before the change: of 47
refusals by the clause, 30 held a substitution meant to run, 17 arithmetic alone, and none a backquote, the case the
clause was written for, so the clause cost every time and caught nothing. What a substitution runs is still read as a
command line of its own, and judged by every guard; an interpreter given its text in quotes holding `$(` is still
refused, since there the text is another program's. Weighed and not taken: letting arithmetic alone through, which
left the 30 refused; and naming the substitution's command in the refusal, which keeps refusing what is right.

## core/law/guards.yaml: guards[shell-is]

NO SHELL IS PRIVILEGED BY THE LAW (manifesto sibling): `shell-is` takes any shell the technology catalogue names, and
the garden chooses; the seed's default is bash. Its floor is 5.0, the gardener's (2026-10-23): the machines agents work
on run 5.1 or later, Git for Windows ships 5, and Apple's /bin/bash is 3.2, below it, so on macOS the install finds
Homebrew's or says what to install. The harness's own rule picks the shell, not the agent, and is read where it runs
(bin/hook.py's table of harnesses), never in the law.

## core/law/guards.yaml: guards[process-command-line]

A COMMAND LINE CAN CARRY A PASSWORD (2026-10-11): a server started with its database's password on its command line
showed it to `pgrep -af`, run on that host to learn what ran there, and the password went into the session's transcript.
The guard refuses the forms that print a command line on the hosts the gardener names and lets through those that count
or name: a process's name says what runs, its command line is the program's input. A `ps` passes only where it names its
columns, because which it prints by default is the system's (Linux's procps prints the name, BSD's the whole command
line), and a door cannot know another host's system. The hosts are the gardener's operand: on a machine where every
command line is the agent's own, nothing needs refusing.

## core/law/guards.yaml: guards[secret-column]

A SUBSTRING MEANT TO KEEP A SCHEME KEPT THE HASH (2026-10-10): reading which scheme each mailbox's password hash used, a
query cut each value at a `$` that unsalted hashes do not hold, and printed every hash whole. A door cannot read what a
function does to a column without running it, so the guard reads only whether the column is selected: a count shows no
value, and any other expression of it may. The schemes are learned by counting each (`COUNT(*) … WHERE password LIKE
'{SHA512}%'`). A label made from the column (`CASE WHEN … THEN 'SHA512'`) prints no hash either, and is refused all the
same: the words are "unless it only counts", and a label is not a count.

## core/law/guards.yaml: guards[credential-file]

A KEYWORD FILTER IS NOT A MASK (2026-10-21): a launcher script, read to learn what it was with every line holding "pass",
"token", "secret", "key" or "auth" filtered out, printed nine administrator passwords, because its client takes one as
`/p:`. What may be learned of such a file is its shape: its listing, size, kind, mode and checksum, the count of its lines
or of a word's matches. Every other command that names it is refused, whatever it would print, since no door can tell a
filter that hides everything from one that hides nothing; a search of a folder above it reads it as surely as naming it.

## core/law/guards.yaml: guards[own-worktree]

TWO SESSIONS IN ONE COPY SHARE ONE INDEX (2026-08-08): one session's `git add` stages another's half-finished work, which
is why the session tool gives each its own worktree; nothing stopped a session from working in the main copy all the
same. The guard holds a session to the worktree its bean names once the door knows the session: the one its harness
session opened (bin/session.py records it, off git), or the worktree it stands in. A write outside every copy of the
garden is not the garden's — a release built in another repository, a scratch file — and is left to the other guards.

## core/law/guards.yaml: guards[no-memory-write]

EVERYTHING IN THE GARDEN, NOTHING IN AN AGENT'S PRIVATE MEMORY (the operator, 2026-10-22, ratifying a home in the garden
for each kind of thing a harness's memory held): it held some forty of the gardener's standing instructions and the
state of the work, read by one maker's agent on one machine and recorded by no commit. Each now has its home here — a
fact as a statement, an instruction as a clause the gardener says, where the work stands as `now` — so the write the
memory took is refused at the door and the refusal names that home. The memory's folders are the harness's to name, so
its rule is read where it runs (bin/hook.py's table of harnesses); the seed holds the guard by default, which takes no
operand.

## core/law/measures.yaml: forms.clause.attrs.guard

THE GARDENER'S INSTRUCTION IS A CLAUSE OF THE AGENTS' WORK AGREEMENT, on the square of obligation an agreement's clauses
already take, rather than a new kind of statement: `forbidden` or `obligatory` holds a guard, its contradictory lifts
it, and what the guard takes is the clause's `operand`. Only a clause the gardener's `say` covers is an instruction
(CHECKLIST Part D), so no text in a bean commands an agent; and a new garden starts at the safe default, the seed's
agreement, each clause the gardener's to change by their own word.

## core/law/namespaces.yaml: namespaces[lei]

(core 4.8, ratified on 2026-10-28) Six namespaces come together (lei, mic, sec-cik, edinet, dart, twse): the names a
legal entity, a market and a filer are given by those who keep a register of them, so that two gardens that meet at one
of them meet at one being. They are the core's and not a profile's: an entity, a market and a filer at a regulator are
beings any garden may keep — a supplier, a bank, an employer — and the registers that name them are no market's own.
Each is written in the one form its register writes it, the Central Index Key with its zeros before, as a filing's
header writes it, so that two gardens never hold one filer under two spellings. None is kept `held`: a company's number
is published by its register, and is no person's secret.

## core/law/namespaces.yaml: namespaces[mic]

(core 4.8) A MIC is given once: its registration authority writes that a MIC, once allocated, is never changed, and
that no MIC is deactivated to make another for the same market. An operating MIC names the entity that runs a market, a
segment MIC a section of it, each its own being, the segment `part` of the market it is a section of.

## core/law/namespaces.yaml: namespaces[twse]

(core 4.8) A listed company's code names and does not establish. The code is the one by which the exchange's
disclosures name a company, so a garden needs it to read them; but whether a code is given again once its company
leaves the list is not published where the law could read it, and a namespace that gives once where its register does
not would join two companies into one being. The safer reading is the one that can be widened: a garden that learns the
register's practice proposes the change.

## core/law/checks.yaml: checks[lei-checksum]

(core 4.8) An LEI's, an ISIN's and a FIGI's check digits are checked as the law checks a ROR id's or an ORCID iD's: by the
well-used validator the release already calls (python-stdnum), never by a second copy of its arithmetic, and each
measured against its publisher's own example and an altered copy — GLEIF's own LEI, as GLEIF publishes it; the ISIN of
ISO 6166's worked example; the FIGI OpenFIGI works its check digit out on. No dependency is new. A machine where the
validator is not installed refuses the name, and says why, as it refuses a ROR id there.

## core/law/kinds.yaml: kinds[instrument]

(core 4.8) A financial instrument is a contract — a share, a bond, a future, an option, a unit of a fund — and so a
sayable, as the law's other agreements are: it carries information and no mass. It is the `markets` profile's, not the
core's: a garden that keeps a contract it signed has the kind `contract`; a garden that follows what a market lists
and deals in, contracts it is no party to, takes the profile. Its names are the profile's namespaces: its ISIN and FIGI
establish it, and its symbol at a market names it while the market lists it.

## core/law/namespaces.yaml: namespaces[ticker]

(core 4.8) A symbol is qualified by its market's MIC, because one symbol names different instruments at different
markets; and it names and does not establish, because a market gives a symbol again once its instrument leaves, and
changes it when its instrument's name changes. What establishes an instrument is its ISIN or its FIGI.

## core/law/profiles.yaml: profiles[markets]

(core 4.8, ratified on 2026-10-28) What only a garden that follows markets needs is a profile, and nothing of it is in
the core: the kind `instrument` and the names of what a market lists and deals in — the ISIN, the FIGI, a symbol at a market.
What any garden may need stays in the core: the names of legal entities, markets and filers, and the formats of feeds,
filings and published series. A profile gives a kind and a namespace as it gives a verb, by the row that names it its
`home`, listed on the profile's row; a garden that does not take the profile is refused a being of its kind and a name in
its namespace, as it is refused its verb (rule `profile`), and the refusal says the one line that takes it.

## core/law/formats.yaml: formats[rss]

(core 4.8) A site's feed is read in the three forms sites publish one in — RSS, Atom and JSON Feed — and one reader
gives their items alike, so that the same item read from any of them is one document: its id minted from the item's own
id, or its link where it has none. A feed is XML or JSON that a stranger wrote, so it is read as `xml` and `json` are:
a document that declares a document type or an entity is refused before it is parsed, and nothing in it is expanded,
fetched or run.

## core/law/crosswalks.yaml: crosswalks[feed-item]

(core 4.8) An item of a feed becomes a document with the statements the law already has for one: produced by its
publisher at the moment it was published, and found at its link, a position in the `uri` system. Its publisher is the
being the domain name system names by its link's site, which a garden names once and every item of the site reaches.
Three things are not carried, each for its reason: its author, because a person is kept in a garden only on their own
word; its text, because it is its publisher's and is read at its link; and the site's categories, because they are the
site's own words in no scheme, and a garden classifies the document in its own.

## core/law/formats.yaml: formats[xbrl]

(core 4.8) A filing's facts are an entity's values, each for a period and by a concept of a taxonomy, and XBRL writes
them apart from their context and their unit; the format reads each fact with both, so a record is whole. A fact inside
a page (inline XBRL) is read once it is extracted into an instance, since a page is no container of facts the release
reads.

## core/law/crosswalks.yaml: crosswalks[xbrl-fact]

(core 4.8) A fact is a `measure` of its entity: its concept the property read, a code of the scheme whose url is the
concept's namespace, so that a garden declares the taxonomy it reads once and every fact of it is a code the gate can
hold. Its entity is looked up by its identifier in the namespace the import is told, since a filer's identifier is in
a register's namespace and the URI a filing names it by is the filer's own choice of spelling. A fact of a member of a
dimension is a part of the entity's value, a region's or a product's, and is listed rather than written as the entity's
whole; a fact of words is a document's text, and is listed too. Its unit is the law's: a currency of ISO 4217, a count of
shares, a pure number, a currency over a share.

## core/law/formats.yaml: formats[sdmx]

(core 4.8) A series' observations are read from SDMX-ML's generic data, which names each value as a dimension or an
attribute. A structure-specific message writes both alike, as attributes of one element, and only the structure it
was made from tells them apart: read without it, a series' key would be guessed. So it is refused, saying to ask for
generic data, which SDMX's providers serve beside it.

## core/law/crosswalks.yaml: crosswalks[sdmx-observation]

(core 4.8) An observation is a `measure` of the series its key names, as a `series` holds its values. The key is looked
up in a namespace of the garden's own, since a provider's keys are its own and no standard's. A period is placed as the
law writes a position: a month, a quarter or a year the days from its first to its last, a week its days in the ISO
week calendar; an observation with no number — a value missing, `NaN` — names no being and is listed, never written as a
value it does not have.

## core/law/units.yaml: composed

(core 4.8, ratified on 2026-10-28) A count of something and a price per unit of something are written in units no list
can hold: a garden counts crates, seats or shares, and prices each. Listing each as a row made a garden change its law
for every new thing it counted, and a price could not be written at all, since a currency is no UCUM unit. So the law
makes them by two rules. A count is an annotation alone, as UCUM writes one: the unity, `{crate}`, its quantity number,
and since counts of different things never convert into one another it has no factor. A price is a unit of money over a
unit of the law: its quantity money over the quantity under the line, and it converts as both parts do — at the factor
between its units under the line, and between currencies only at a rate someone observed. A currency over a currency is
no price: two currencies meet only through a rate, which is a reading, recorded with its source.

## core/law/lines.yaml: selection_form.known

(core 4.9, ratified on 2026-10-28) A reading reads the garden as it stands, and a pin reads it at a commit; neither
reads it as it was known at a moment. A pin takes a commit, so the reading itself must already be in it; and a store's
rows, kept off git, are read whatever moment they were known. A backtest asks another question: what could have been
read at a moment in the past, and nothing learned after it. Reading what was not yet known is wrong in one direction —
every forecast scored so looks better than it was — so a reading names the input whose moment it is read at, and the
reckoner reads only the statements one of whose knowing acts is at or before it. The knowing acts already say when each
statement came into the ledger (the rule knowing), a row of a store by the acts that know it: no moment is written for
this, and none is guessed. The moment a statement speaks of — the day a report says a mill reopened — is another
moment, and is never read for it. The reading's own declaration is read as it stands, so a backtest written today can be
asked of last year; and the clock is the moment asked, as a pin's is its moment.

## core/law/lines.yaml: forms.reading.attrs.known

(core 4.9) `known` names an input rather than holding a moment, so that one reading is asked at each moment of a
backtest, each answer read over what was known then; the gate refuses a `known` that names no input of the reading, and
the reckoner a moment not given, or a day where a moment is asked.

## core/law/tools.yaml: tools[intake]

(core 4.9, ratified on 2026-10-28) The intake reads a source's feeds, and only what the source permits. Its terms are
an agreement about it, each permission a position of the permission square on a capability of the reader — the square
the law already has — and their standing is read as core/inforce.py reads any statement's, so no second reading of a
clause can disagree with the first. What no capability covers is not read: a reader that reads whatever it was not
refused reads too much. A host's robots rules are read by Python's own urllib.robotparser, the reader of RFC 9309 every
Python already holds, never by a second parser of them. The reader names itself and how to reach whoever runs it, so a
publisher can see who reads and say so; it asks each feed with what its last answer said (ETag, Last-Modified), keeps a
host's rate, and waits when a host asks it to, so that it costs a publisher as little as it can. What it reads goes into
a store, never git: a feed's items are many, and what a site publishes is its own, kept on the host that read it. A
source is admitted by a person, on its walk, before anything is read of it; the walks of an intake, a source and a
design are shipped as the walk of a run is, written into a garden by their tool and checked against it there.

## core/law/tools.yaml: tools[knowledge]

(core 4.9) A classifier is measured against what a person said of its suggestions, per scheme: precision beside recall
at k, over the latest responses, because a classifier is trusted on what it does now and a scheme's classes are learned
apart. A suggestion is a `classify` and a response a `respond`, both statements the law already has, so the measure is
a reading of the ledger and no store of scores; and a classifier's graduation is a need of its bean whose probe reads
that measure (core 4.3's monitoring as needs), so no new concept is opened — its thresholds are the garden's.

## core/law/lines.yaml: operations[gather]

(core 4.10) A refusal is one member's words, and several of the law's rules say a thing of a group: a name given once
that names two beings writes both, a decline by others than those offered writes them, a walk's way on to no step writes
the walk's steps. A reading joins members pairwise and never holds a group's values in one member, so each such clause
stayed code. `gather` keeps the group whole beside one member that stands for it — its first, or its last where the rule
tells at the last place — and the words write what was gathered as a set or as a list. It gathers the values each
member holds at one path, read as the beings they name, every one once, and counts them, so a reading can ask whether a
group names more than one being; it computes nothing else, so no formula enters the grammar.

## core/law/lines.yaml: operations[either]

(core 4.10) Some statements take their time from another: an attendance with no time of its own is timed by its
happening's. Two shapes of member — one holding its own time, one holding its happening's — are not read by one
operation that reads one path, so the rule room stayed code for them. `either` makes one shape of the two: the first of
its paths that holds a value, in the order written. It takes no default of its own and invents nothing where no path
holds one.

## core/law/lines.yaml: selection_form.inputs

(core 4.10) `rows`. The rule vacancy asks of every row a garden adds to the law, whatever its table, whether something
uses it. A reading that named the declared tables one by one would state them a second time and miss a table added
later, so the garden's own rows are one input of the law, each with its table and its name there, and each told at the
place it is written, `VOCAB.md <table>`, where its refusal belongs. A store holds none of them, so the store's SQL
names the input as having no form.

## core/law/lines.yaml: nearest.uses[directions]

(core 4.10) Whether material may come from a layer to a layer at all, whatever method carried it, is asked of each
method's decision: a grant decides, then a refusal, and a pass no row holds is closed. That was an ordering of its own in
bin/pass.py beside the four the nearest already held; as a use of the nearest it is ranked by one key and its tie read
from the law, so the tools hold one ordering.

## core/law/lines.yaml: operations[least]

(core 4.16) `min` and `max` read a path over the members of a set, and give the member that holds it, so they take no two
values a reading has already computed. A stake capped at what is available and floored at zero is one number with a choice
inside it, and a walk's arms carry that badly: a `compare` no step can act on, and two readings for one number. The names
are the ones SQL gives this pair beside its aggregates, `LEAST` and `GREATEST` beside `MIN` and `MAX`. They were kept apart
from `min` and `max`, rather than widening those with a `with`, because a row that means a set in one form and a value in
another is two operations under one name. A reading still cannot loop: each step names only earlier ones.

## core/law/lines.yaml: operations[greatest]

(core 4.16) See `least`, its sibling.

## core/law/lines.yaml: operations[magnitude]

(core 4.16) An absolute distance to a stop. Squaring and taking the root is no substitute, since money squared has no unit.

## core/law/lines.yaml: operations[cut]

(core 4.16) Prices and amounts on a market are cut to its tick and lot before anything else happens, and so a reading of a
fee had to stop one step short of the number the market uses. The five directions are IEEE 754's rounding attributes,
because `up` and `down` mean different things in different libraries: toward infinity in one, away from zero in another.
`ties-to-even` is the reader's own rule for a printed value (bin/seq.py `rounded`, GUM's), so a cut and a printed value can
agree on a tie. A cut is defined exactly: what a tick is, is the market's. An exchange library that takes JavaScript's `%`
sends a negative value a whole tick down when rounding to a tick; the rule here does not follow it. `apportion` with
`digits` is another rule: it hands out a remainder across a group.

## core/law/registries.yaml: registry_files[digital-tokens]

(core 4.16) A second table of what money is counted in, beside ISO 4217's and not under it (manifesto: sibling). The two
were weighed against each other and against the neighbours. A token as a count, `{btc}`, says a token is never a currency,
which a gardener who keeps accounts in both rejects, and leaves nothing to check its places by. Each garden's own `units`
row leaves every garden deciding alone, and stays open for a token this table does not hold. The profile `markets` holds
what only markets need, but an amount of a token is money before it is a market, and a currency in a profile would stand
below the currencies in the core. Rows into ISO 4217's own file would blur what that file's licence and source say of it.
Its rows are the tokens a garden has held; the mechanism is whole, its rows are occupants. ISO 24165's identifier is left
out until the terms of its register are read. `digits` is the most places any of a token's ledgers writes it in, because
it says what an amount may be written in; a page does not pad to it.

## core/law/units.yaml: composed

(core 4.16) `rate`. A market's quote is one currency for another, and until now it could be written only as a bare number,
so nothing checked that it met its own amount. `USD/EUR` was refused as no price: it is not one, since a price is so much
money for a thing, and has a factor where its unit under the line has. A rate has none. It is a form of its own, so that
"no factor joins two currencies" stays exactly as it was: a rate is what someone observed, it converts only into itself, and
dividing one amount by another in the reader does not make one.

## core/law/lines.yaml: forms.series.attrs.holds

(core 4.17) `first` and `last` in `stands_for`. An hour's candle holds an open, a high, a low and a close. The high and the
low were `max` and `min` over the hour, but the open and the close were not a `point` of one position under either
placement: under `following` a row's position is the hour's start, where a close would be read an hour early, and two
series, one under each placement, said one candle twice. `first` and `last` are the value at the start and at the end of
the row's region, read there and nowhere else in it: inside the hour neither is known. They were kept apart from `point`,
rather than letting `point` take a side, because a point under `following` already means the start, and a channel that
meant its end under one placement and its start under another would be one word for two things. `state` was weighed and
refused: it says a value holds over the region, which an open does not. The aggregates `first` and `last` a window reads
are the same words, over rows rather than within one.

## core/law/measures.yaml: lines[amount]

(core 4.17) A schedule is a table read by a value a reading already has: an exchange's fee is the rate of the highest tier
at or below a month's volume, and a bot's table of profit by a deal's age has the same shape. The law's lines were time,
place, walk, routine, ordinal, temperature and potential, so no line was metered in volume. The mechanism is whole ahead
of its occupants: one line of amounts, metered in whatever quantity its series' unit measures (`metered: any`) — money, a
count, a mass — rather than one line a quantity, which would be a row of the law for each thing someone counts. Its rows
lie at the amount each begins at, and `stands_for: state` under `following` reads the tier a value falls in. An amount
converts only between units the law gives a factor, so a series counted in USD reads no amount in EUR: two currencies are
two lines, as no factor joins them anywhere in the law (`composed` `rate`). A listed series' last row runs to its span's
`to`, so a top tier holds up to the end its writer states; nothing beyond it is read. Neighbours weighed: a new tier
operation in the closed list of operations, more specific than a line and a reading the reader already has; `lookup`,
which selects a row of `coefficients` by a code, in release files a garden cannot change.

## core/law/systems.yaml: systems[amount-scale]

(core 4.17) The positions of the line of amounts, `amount:<count> <unit>`. Tagged, as `ordinal:` is, because a bare number
is a port's and a geohash's spelling too, and its unit written beside the count, because an amount without one says
nothing of which line it lies on.

## core/law/lines.yaml: operations[at]

(core 4.17) `at` took a written position only: its reader passed the position on unread, where every other operand is read
through an input or an earlier step. So a series could hold a schedule and be read at a row someone had already chosen,
and could not choose the row. Its position is now an operand like any other, and a value taken there lies on a line of
amounts as `amount:<count> <unit>`. `through` takes its position the same way.

## core/law/lines.yaml: forms.series.attrs.rows

(core 4.17) Long series kept on one host — hourly rows by the thousand, thousands of them — do not belong in git, and a store
could keep their rows two ways, neither settled: inline in its `record`, which the check reads row by row and the law
warns about past `inline_most`; or as the parts `Store.series_import` wrote into the store, which rule `line` never read,
so a record whose rows were there alone was refused as holding none, and a reading could not reach them. A record a store
keeps now has its rows in that store's parts, each held to the digest it was kept with, read by rule `line` (in the
store's check, whole and a row at a time) and by a reading, beside any parts in files. Neighbours weighed: parts under
`series/`, which git carries; the `held` pointer, the sealed layer for what must not sit in git, which the flow
`sealed-not-stored` refuses in a store.

## core/law/core.yaml: shapes[statement]

(core 4.17) A statement of a being a store keeps is named as another bean's is, `<being>#<id>`, whichever store on the host
keeps it. A report worked out from rows that live only in a store, or a run's act in one store that read rows in a second,
was refused at `bin/store.py put`, which looked in the store being written and in git alone; and a large store, judged a row
at a time, could not see a second store in the check either. The shape did not change: in the union every being a store
keeps is a bean, so `<being>#<id>` already said it. What changed is where it is looked for: a row's judge looks in the
other stores the host keeps, and in a check in the stores checked beside it. Neighbours weighed: `from: unknown` with a
note, which says less than is known; a `read` on the bean, which makes a bean carry what only the store knows;
`through: <host>` beside `unknown`, which names the host and not the rows; a coarser statement in git listing each source
with the digest of its rows, true and less exact.

## core/law/systems.yaml: systems[across]

(core 4.19) A position on a storey's plan, a wall's face or a rack's front is two or three distances, each along a line
the being lends: a point on a floor is so far along one wall and so far along the other, and a camera's mount is that
and its height above the finished floor. `along` holds one line, so such a point had no system in the core, and a garden
that placed points, zones and a cable's run on a storey wrote this row in its own law to say them. It is `along` grown
past one line, not `along` changed: an `along` position keeps its one spelling and every one written stays as it was,
and a position of two lines or more is this system's alone, so one spelling is still read by one system. Its distances
are metres always, written in the position, for `along`'s reason. A distance may be less than nought: a point set in a
wall's thickness lies just behind the line's start. An area between two opposite corners is a window, as `local-frame`
writes one; a path is its vertices in order, and a ring closes where its last vertex is its first, as GeoJSON and WKT
close a polygon's. The lines are the being's, named in its `details.lines`, so no line is privileged and the system
names none. Neighbours weighed: `local-frame`, whose positions are counted, not measured; `relative`, an offset from a
mark, which names no lines and reads east and north; a frame of x, y and z of its own, which a storey's plan does not
have until something places it in one (`depict`).

## core/law/verbs.yaml: verbs[depict]

(core 4.19) A drawing shows a place of a being at a place of its own: the corner of a storey's walls is at a point of the
page. Two such facts, at opposite corners, calibrate the drawing (a scale and an offset on each line), three or more fit
an affine, and a place on the drawing is read through them. The same verb places a storey in a building model's world,
in whose coordinates BCF gives every position, in metres: four points of the storey, its corner and one metre along each of its
lines, each depicted at the model's x, y and z. A garden calibrated its storeys' drawings by it, picked by a person on
the drawing, and wrote it in its own law first. Each correspondence is a statement, so it is known by whoever picked it,
journaled, and merged as a set like any other; numbers kept in a being's `details` beside its lines were weighed for the
model's placement and set aside by the steward, since nobody would know them. Neighbours: `mark`, which holds a system's
boundary at a place along a being, one place and no correspondence; `be`, which says where a being is, and a being is not
at two places; `route`, which sends from one place to another. A drawing may depict a place of any system, so `of` and
`at` are positions, each read in its own being's lines.

## core/law/formats.yaml: conversions[world]

(core 4.20) A BCF viewpoint places its camera in the model's world: a point of three numbers, in metres. A garden says
where a camera is across the lines of the storey it is on, and says where that storey is in the model by `depict`, four
points of it each shown at a point of the model, so the conversion between the two is read from statements someone
knows, never from numbers kept beside a being's lines, which nobody would know (the steward's choice). It is EXACT: every
distance is the fraction its digits write, a point in the world is a sum of their products, and an import reads a point
back onto the storey through the frame's inverse, which is exact too. A number with no end in decimals (a third of a
metre) is not rounded: it is not carried, and the account lists it with why, because a position rounded on the way in is
a position nobody said. A point that names only a storey's two plan lines lies at nought along the third, on its floor.
Two points at opposite corners are the calibration of a drawing, a scale and an offset on each line, and place a being
where the world has as many lines. The world's own lines name the point's numbers (`x`, `y`, `z` where the model lends
those), so nothing of BCF is known here by name. Neighbours weighed: a least-squares fit of three or more corners, which
is a drawing's calibration and never exact; numbers in `details.lines` (`in`, `at`, `toward`).

## core/law/formats.yaml: conversions[direction]

(core 4.20) A camera's direction in BCF is a vector, its eye to what it looks at, and BCF's readers make it a unit's
length. Here it is the difference, the target less the eye, each placed in the world as `world` places it, and never
normalised: a unit vector of a decimal difference has no end in decimals, so normalising would round what is exact and
throw away the distance the person said (the steward's choice). An up that is said is the point less the eye; where none
is said, the direction of the line the conversion names, one metre along it (a storey's `up`), since the law privileges
no line. The way back is none: a direction has no point of its own, so an import carries the eye and lists the target as
not known, never a point invented one direction's length along it.

## core/law/formats.yaml: columns.conversions.reads

(core 4.20) A crosswalk's field read one role. A direction is the difference of two, a look's eye and what it looks at,
so a field may name two roles at once, `from: [<role>, <role>]`, or two paths, in order, and read them through a
conversion whose row says it `reads` two; the gate refuses a two-role field through a conversion that reads one, and the
reverse. It is read both ways only, by `Carry`, in a row that names its `format`: the one-way reader, which serves a
system's client a value a field, gives it none. Neighbours weighed: a `compose` of two parts, which builds one value of
one role from several fields, the other way round; a conversion given the whole statement, which would read roles the
field does not name.

## core/law/profiles.yaml: forms.property

(core 4.21) Every dictionary of products the law reads or names keeps three things apart: the classes a product is
put in, the properties it is described by, and the coded values a property takes — ISO 13584 and IEC 61360 (the IEC's
Common Data Dictionary), ECLASS, ETIM, GS1's GPC (its bricks, attributes and attribute values). The law kept only the
first: `classify` took a code of any scheme, and `measure`'s `as` took a quantity or a code of any scheme, so a code
read as a class in one statement could be read as a property in the next and nothing said which was meant. A scheme
now says what its codes are by its `form`, as a scheme of concepts and a chart already do, and the gate holds each code
to its place: a property's or a value's code classes no being (rule bearer), a value's is no property. A scheme that
says no form is read as before, so no garden's statement changes reading (the steward's choice: extend `form`, over a
form asked of every scheme, which would refuse what gardens elsewhere hold). The law's own word is `property`: what
`measure` reads (ISO 19156's observed property), its table `properties`. ETIM's name for the same thing, a feature, is
the core's word for a dependent part of a body — a bore, a groove — so it stays ETIM's, in its scheme's name and its
column, and the level is the law's (the steward's choice). A property's unit is a unit of the law, so a value given in
it is converted exactly. Neighbours weighed: a quantity of the law, which is a property every garden shares and needs no
scheme; a garden's own property under `details`, which nothing reads.

## core/law/profiles.yaml: forms.value

(core 4.21) A coded value — a camera's housing a bullet's or a dome's — is a statement's `result`, beside the property
it is a value of (`as`). Said as a class of the camera it would be a second fact for one, and read as a property it
would name nothing to be measured; so a value's code is refused in both places. A row may name its property, so a
garden's value scheme says which of its properties takes it; where it names none, any property's that takes it.

## core/law/registries.yaml: knowledge_schemes[etim-feature]

(core 4.21) ETIM describes each of its classes by features, and a market keeps what makers declare in those terms, so a
property is coded once for every maker: one maker's camera's horizontal field of view and another maker's are one
property, `EF012227`. The scheme is ETIM's, fetched from the same export as its classes and never shipped, under the
same licence: a garden reads ETIM's own copy, and daftar cites its codes, never its texts. A garden of a market first
held these as its own rows, read by their form alone; held here, each code is checked against the release. It is
`form: property`, so its codes are never taken for a class: ETIM's classes are `etim`'s.

## core/law/registries.yaml: knowledge_schemes[etim-value]

(core 4.21) ETIM gives its coded features a closed list of values, each with a code of its own (`EV023981`, a bullet's
shape), so two makers' values compare without reading their words. `form: value`: a value is a `result`, never a class
and never a property. Which features take which values is ETIM's class-feature map, not read here: a value is checked
for its code, not for its feature.

## core/law/registries.yaml: knowledge_scheme_form.at

(core 4.22) ETIM and the CPV class products as they are sold and bought, a type a maker names, and core 4.1 placed their
codes on bodies (`device`, `component`) because `at` could name only a position of the ladder, which a sayable does not
hold. A market's products could then be classed by nothing, and a unit that was classed carried a class its type should
have carried once, for every unit made as it. `at` may now name a kind of the nature sayable whose beings a scheme
classes, so the class is said of the product, and read of each unit through what it embodies (`embody`, rule bearer):
said once (manifesto: once). A device or a component whose product nobody knows may still be classed directly, so a
garden that keeps no products loses nothing (the steward's choice, over the product alone, which would have refused
every garden that classes a body). Neighbours weighed: a position on the ladder for products, which would put a
sayable on a line of bodies; a garden verb by which a maker places its product in a class, which says what `classify`
says, twice.

## core/law/verbs.yaml: verbs[embody]

(core 4.22) A unit — a camera on a wall, a switch on a shelf, forty sockets in a box — is one of a product its maker
names, and what the maker says of the product is true of each unit made as it until a reading of the unit says
otherwise. The verb says which product a unit was made as, so what the product is classed as and declares is read of
the unit and never written on it again, and what is the unit's own — its serial, where it is, what was read of it — stays
on the unit. A garden of a market wrote it first, for the forms of its stock and its installed units, ahead of their first unit. Neighbours: `run`,
which says a machine runs a program or an instance, code and not a body; `part`, a body's place in a whole; `classify`,
which puts a being in a published class, not under a type a maker names. Its `by` is a body, since a sayable is not one
of a product; a lot of units counted as one is a body of its own.

A UNIT HAS ITS TYPE'S FEATURES (core 4.32). A hundred panels of one model had a hundred beans to write twenty-four ports in,
or none, and then no port of theirs could be named. The type declares them and each unit has them, read each time, so a
port's name or link is the first thing written of it. A unit's own `specify` stands for its type's one feature at a time:
what is said of port 3 says nothing of port 4. The nearest product that declares a feature stands for it, as with a value.
A word a type declares is a word no statement of its units has for an id, since `<unit>#<word>` would have two readings;
that refusal is told at the unit's statement, which is the one to rename.

## core/law/verbs.yaml: verbs[declare]

(core 4.22) A maker's datasheet says what its product is: a camera's field of view, a drive's capacity, a socket's
category. That is not a reading of any unit, which `measure` keeps, and not what one body is by its own make, which
`specify` keeps; it is a value said of a type, by whoever publishes it, in a document, as of a day, and two makers' or
two editions' values may disagree, each with its speaker (manifesto: provenance, heard). Its `as` is `measure`'s: a
quantity of the law or a code of a scheme of properties (core 4.21), so a value is compared across makers in one
property's terms. A garden of a market wrote it first and declared 109 values by it. A narrower product that
declares no value of its own takes its broader one's, read and never written again (manifesto: once).

WHAT A TYPE'S FEATURE IS, IS DECLARED (core 4.32). `declare` says it, and not `specify`: what a product is said to have and
what a body was found or made with are two facts, with two speakers, and a difference between them is what a reader asks
for. The words are `specify`'s own, so a port's kind is learnt once. A feature is declared in its product's bean, once: a
body's features are said where the body is, and a type's are where the type is. A value of a property is still the product's:
a reader who asks a product for its declared width must never be given its port's, and every such reader asks by the
property alone. Neighbours weighed: `specify` opened to a product, which leaves one verb for what is promised and what is
so; `part`, which gives a port a bean; a count of a property (`etim-feature`), which says how many and names none.

## core/law/verbs.yaml: verbs[refine]

(core 4.22) A maker's catalogue is a tree of types: its line, a series as deep as the maker keeps, a model, an
orderable variant with its options fixed. Each is a type a maker names, so each is a bean with its own name and its own
declared values; the edge between two is genus and species — the γένος and the εἶδος, what a being is and the narrower
kind of it. The law's own word for what a being is, `genos`, became the header's `kind`, a row of the law that carries
no statement and no parent, so the edge between two beans is a verb. A garden of a market said it with `part` first,
which is a physical part of a whole (mereology), not a kind of a kind (taxonomy); the steward chose a verb of its own
over keeping `part` for both. A product refines one other at most, so its broader types form a chain, and no chain comes
back to where it began, or a type would be a narrower kind of itself (rule valency). What the broader is classed as and
declares holds of the narrower where the narrower says nothing of its own. Neighbours weighed: each type a kind of the
garden, which makes every new model a change to the law with no maker to say it; the maker's catalogue as a scheme of
codes, which keeps no declared value.

## core/law/profiles.yaml: degrees

(core 4.23) Two schemes rarely cut the world at the same joints: the made scheme's pulley is a role, ETIM's V belt
pulley a product of one kind of belt, the CPV's flywheels and pulleys a heading of a procurement list. A crosswalk that
writes each as the same thing says what is not so. The five degrees are SKOS's mapping relations (W3C, 2009), the
vocabulary every published crosswalk between thesauri and classifications already uses, so a reader brings the meaning
with them: the same, close enough to be read for it, broader, narrower, related. The direction is the other scheme's:
`broad` says the other code names more, as SKOS's `broadMatch` does. Neighbours weighed: a number of nearness, which
nobody can measure; the four degrees alone, which left a role and a product of one form — an idler and a V belt pulley —
with nothing true to say.

## core/law/profiles.yaml: forms.concept.attrs.nearness

(core 4.23) A crosswalk is a judgment, and a judgment names its judge and is never recorded as a property of the thing
judged (manifesto: judge). A concept's columns `wikidata`, `etim` and `cpv` said, of every code, "the same thing", and
the judgment's author was nowhere. Each code that is not the same thing now says how near it is, on the row of the
scheme that makes the judgment, so the scheme's publisher is its judge: the release for its made scheme, a garden for
its own. A code no entry names keeps the meaning the columns always had, so no row's reading changes. The made scheme's
were judged from each code's label in its own scheme, and each entry's comment names that label, so a reader can judge
the judgment. Neighbours weighed: a degree written into each column's value, which would change the form of every code
a garden reads; a statement of a mapping in a garden's beans, which a shipped scheme has no bean to hold.

## core/law/core.yaml: shapes[feature]

(core 4.27) A port is where most of a machine's facts are: what is written on it, how it is wired, what it is linked to.
It is a part of one body that cannot be taken from it, so it was a position and never a being (Smith 1996: a dependent
part), and a statement's subject had to be a being. The law half offered it: `specify` said its kind, and nothing could
name it, give it its wiring or end a link at it. A link to a port was written to the statement that specified the port,
so a reader had to learn that the statement stood for the thing. The steward chose the general answer (2026-12-11): one
shape of filler, taken by each role whose row admits it, under four rules said once.

It is said in its body's bean, so a port's facts are in one place. Its body's owner, answerer and coming hold for it,
since a part that cannot be taken away cannot be owned, kept or bought apart: a part that can be is a being, with a bean.
It is where its body is and takes no room of its own, so what is placed at it is in its body's room. Its name and the
bean's statement ids are one set of words, since both are written `<bean>#<word>` and a reader of one cannot ask which
was meant. A face of a feature — the back of a port, where a cable ends, and its front, where a cord does — is a feature
of it and needs no word of its own first: it exists because the feature does.

Neighbours weighed: two verbs opened for a port alone, which leaves the next verb that meets a port to ask again; a bean
for every port, which gives a dependent part an owner and a place, and for a dozen panels made hundreds of beans and a
gate several times slower; and leaving a port's wiring and name as a page's own codes, which no reader of the garden
sees. Other models name such parts the same way: a subject nested in the thing it is a part of.

## core/law/core.yaml: expectations

2026-12-13, core 4.31. Why a garden's checks are of two kinds and the gate still has no warnings. A check that refuses and
one that only reports were both kept in tools' own code: one rule stood in three places and they did not agree, and a
writer who used another door was held by none of them. A warning tier in the gate was weighed and set aside, for the
reasons already written here: a warning every writer meets for doing right, or one that outlives its fix, teaches a reader
to read past warnings. So what refuses is a rule, in the gate. What does not refuse is no finding at all but a need, which
the law could already keep, tell and have answered by the person whose it is: an expectation is a need of every member of a
reading. A person's answer ends the telling, and a person's alone, since an agent that could silence what it was told
would be judging its own work. `contingent` is the answer for what is seen and kept: the square already said of a need that
it does not block.

**The name.** An answer must name one expectation of one member: naming the member alone would silence every expectation of
it, and would say of the statement itself that it may fail to be. `<statement>.<expectation>` follows `<statement>.during`,
the name of a statement's window: after the dot stands what is said of the statement, never another statement. So an
expectation takes no name a statement's key has.

**What an answer covers.** It stands until it ends, for the statement it names. A change ends a statement and states the next
under an id of its own, so what is new is told anew; a statement corrected in its place keeps the answer it had.

**`as-built`** (core 4.32). A thing is seldom built quite as its type says, and is no less that type for it: a port wired to
the other scheme, a slot blanked off. Refusing it would make the garden say what is not so, and silence would leave the next
person to trust the type. So the unit is written as it is, and the difference is told until it is mended or a person says it
stays. Only what both say is compared: a type that says nothing of a designation is not contradicted by a unit that does. It
is a reading of statements as they stand, with no operation of its own: a feature's columns (`describe`) give the two sides
one name to be joined by, and what is left unjoined is the difference.

**`consent-holds`.** A word that keeps a person's name here may end for reasons that say nothing of the name: a job done, a
sale made. Refusing then would stop a garden's saves at each. Keeping the name in silence would let a withdrawn consent pass
unseen. So it is told, until the person is written under an opaque id, gives a word again, or somebody answers that it stays.

## core/law/lines.yaml: selection_form.tell

2026-12-13, core 4.31. Why `tell` is beside `refuse` and not a flag on it. The two lead to different doors: a step named by
`refuse` stops a commit. A flag on one key would make the difference between stopping and telling one word deep in a row,
where a reader misses it. An expectation may read the clock, since it stops nothing; a rule may not, or a garden would pass
one day and fail the next with nothing written between. Neither reads a store: what one host keeps another does not, and
both must read the same wherever they are read.

**What a bean's own reading begins at stays as it was**: the documents of `beans/` itself, and not those of `mappings/` or of a
folder in `beans/`, which a rule reads. Reading them alike was built and measured: gardens grant writing, or a page,
over "every bean" by such a reading, and each grant would have come to cover documents its gardener had not seen it cover.
What a release reads more of, a grant gives more of; that is the gardener's to say.

## core/law/lines.yaml: operations[cycle]

2026-12-13, core 4.31. Why an end that is a feature is read as its body. A feature is where its body is (core 4.27), so a
body placed at a feature of its own is placed at itself; read as a name of its own, `panel#5` was no bean, and the edge was
left out. It is read by the engine's one reader of a feature's name, which the reckoner and the store's SQL both call.

## core/law/lines.yaml: operations[describe]

(core 4.32) WHAT A FEATURE'S NAME SAYS, AS COLUMNS. `panel#3/front`, `panel#3` and its type's `panel-24#3` were three texts
to every operation, so no reading could ask what is plugged into a port, or whether a port is what its type says. Four
columns relate them, each read by the one reader of features the gate has: the feature itself, a face read as the one it is
a face of; its body; what its type calls it; and how many alike it is. The count is a plain number, since a number of things
is written in `1` by one hand and in `item` by another, and no unit converts one into the other. A comparison of two values
member by member was weighed as a step of its own, and is not needed: two sets joined on equal columns and the pairs left over
say it, and a difference of two unlike quantities stays refused.

## core/law/lines.yaml: selection_form.steps

(core 4.32) WHERE A WORD IS A NAME. A role's value may name a being or a statement by a bare word, read in the bean it stands
in; a qualifier's does only where its row takes one, and no verb of the law's has such. The reckoner read both so, and a kind of feature, `jack`, joined to the same kind in another
bean, was no match where one of the two beans held a statement whose id is `jack`. A store's SQL read it rightly. What a step
gives is a value already read, and is not read again.
