# daftar — the model

A ledger that people and AI agents both read and write: plain files in git, every fact one statement, every change
checked by a gate and recorded in a journal. What daftar holds to is `MANIFESTO.md`; this document is the law beneath
it. The words the gate knows are the core, `core/law/core.yaml`, and every other word is a row beside it in
`core/law/`. Why each rule exists is in `seed/RATIONALE.md`, keyed by the rule's own path.

## The root
- **The dot.** A position is a dot, without parts in its own system. What is divided keeps its order and its wholeness.
- **Two frames.** A body takes room in **space∞time**: one structure with two faces, place and time, neither without
  the other. A sayable takes a place in the **taxis** (τάξις, an order): its positions say *which* — the third clause,
  article 12, a name in its namespace — and are no time and no place. Neither frame is prior.
- **The ladder.** What stands on what, from the frames to the crown: the frame, the ground of every line, and four lines,
  each a facet of which a being holds at most one step — matter; organisation, by degree of complexity, from the
  celestial body and the cell to the device and, in the taxis, name → statement → discourse; bios, life, possible on a
  world in **balance**, and the organic, what the living make or leave; and the rung, a body's powers: sensitive, then
  reason (λόγος), possible on sensitive in **proportion**. Each step stands on another `made-of` (the lower is in it),
  `possible-on` (the lower is its condition, `while` the condition holds) or `member-of` (a collection on its members).
  A part never stands above what its whole is made of, and nothing stands on itself through others.
- **Weight.** What holds at a step holds for all that stands on it. Every body has weight; a sayable has none of its
  own.
- **The life chain.** A being came to be through others (`come`): born of, made, said, started. A living or organic
  being comes through the living; a made or said one through hands — a being at reason — or through a tool whose own coming goes
  on. Every chain ends at the crown, `theone`, the Necessary Existent, with two faces, love and wisdom. Nothing demands
  a chain: a being that states none is held at the crown all the same. A happening, a failure, comes through
  happenings alone: its causes.

## Beans and gardens
- A **bean** is one being — a machine, a domain, a program, a person, a contract — as one file, `beans/<id>.md`. Its
  front matter holds a header and its statements; its Markdown body is for people. A procedure or a relationship that
  is no thing is a bean under `mappings/`, of a kind the garden declares.
- The **header** is `bean` (the file's name), `kind`, `title`, `summary`, `tags`, and `details`: what fits no verb yet,
  kept whole until a verb is proposed for it. Nothing else stands beside `statements`.
- A **garden** is a git repository of beans: one ledger. `GARDEN.md` names it, names its gardener, pins the law it
  runs (`extends: core@<version>`, the law's own version), records the release (`daftar_release`) and the zone its days
  are reckoned in (`zone`); it may say what it rehearses (`test`), where it began (`origin`) and the gardener's standing
  rules (`policy`), and holds no other key (`core/law/core.yaml`, `manifest`). A garden is known by its id, read from git and never written as its own: the first twelve hexadecimal
  digits of the root of its first-parent history, a name of the namespace `garden-id`.
- A garden is kept by its **gardener**, a person or an organisation it holds a bean for. The gardener ratifies; an
  agent tends the garden, and proposes what is not its to decide (manifesto: parts). A garden is written by its own
  writers alone (manifesto: gardener).
- The **seed** (`seed/`) is the kit a garden is grown from.

## The statement
Every fact is one statement: a **verb** and its **roles**.

```yaml
- pay: { id: paid, by: ada, of: { count: "10.00", unit: XTS }, at: 2026-09-20 }
```

| Role | What fills it |
|---|---|
| `by` | who does it, or the subject of a verb that takes no object (Pāṇini's *kartṛ*) |
| `of` | what the act reaches, or what it is about (*karman*) |
| `through` | the means: a tool, a document, words, a link, a course, an agreement, a cause (*karaṇa*) |
| `to` | for whom, or towards what (*sampradāna*) |
| `from` | the fixed point it departs from: a source, a giver, a parent (*apādāna*) |
| `at` | the locus: a position in a frame, or the being a thing stands on, runs on or is kept at (*adhikaraṇa*) |
| `as` | in what capacity, or as what: the name given, the job done, the way a thing stands (Aristotle's ὡς; his ᾗ, *qua*, where it is the capacity a doer acts in) |

- A filler is a **being** (a bean; `self`, the being this bean records; the crown; or `{ someone: <kind>, at: <a being
  or a place> }`, one nobody names), a **statement** (its `id`, or `<bean>#<id>` in another bean), a **position**, a
  **feature** of a body (below), a **quantity** (`{ count, unit }`), a **row** of a table the law keeps, or **text**.
- **A feature is a part of one body that cannot be taken from it** — a port, a terminal, a slot, a bore — and a role
  whose row admits one takes it as a subject: `<body>#<feature>`, a position of the body's own frame, or a face of it,
  `<body>#<feature>/<face>`. Four rules hold for it, wherever it stands. Its body's bean specifies it (`specify`), or its
  type declares it (next), and its body's bean holds everything said of it. Its body's owner, answerer and coming hold for it, and it has none of its own. It is where
  its body is, and takes no room of its own: what is placed at it is in its body's room. Its name is no statement's `id`
  in that bean, so `<bean>#<word>` has one reading. A feature is named (`name`), says its kind and its designation (`specify`),
  ends a link (`carry`), and is measured (`measure`): a link's test is read at its port.
- **A type says its features once.** A product declares each, `<product>#<feature>`, a position of its own pattern, in its
  bean (`declare`): its kind, its designation, one position for each or one for several alike (`count`). Every unit of it
  (`embody`) has them as its own, `<unit>#<feature>`, and the product's narrower types (`refine`) too, with nothing written
  on any of them. A unit's bean specifies only what is so of that unit, as built; where that is not what its type declares,
  the law's expectation `as-built` tells it, and the unit stays as it is written. What a unit's features are is read by one
  reader (`core/features.py`), which the gate, a reading, a store and a drawing ask; `bin/cursor.py` shows them.
- A role takes one filler, a list where its verb's row says `many`, or a map where it says `keyed`.
- Beside its roles a statement carries the qualifiers its verb's row declares (`share` on `bear`), and five keys:
  `id` (its name in the bean, one word), `while` (it holds while a condition or another statement matches), `during` (the
  window it holds in, next), `why` and `note` (prose). Nothing else — but a **sealed** statement, which keeps its verb and its id and carries `held`, a
  pointer, in place of its roles (*Who may see*, below).
- **A statement ends; it is not taken out.** What was so and is so no more keeps its statement, with its window, `during: {
  of: time, to: <the day or the moment it ended> }` — `from` beside it where it is known when it began — and what is so
  now is a statement of its own beside it. So a unit whose model changed holds both models, each with its time, and a
  service switched off is read from its bean. One whose window names no `to` **holds now**; one that has ended was
  **held**. Every rule and every tool asks one of the two, and what holds now is what they ask unless they say otherwise:
  an ended name is free to be given again, an ended place or port to be taken, an ended need waits on nobody, and an ended
  grant opens nothing. An ended statement keeps its id, and the next one takes its own, so what is so now is asked of its
  verb and never by an id. A window is written when it opens or ends, never before.
- `unknown` fills a required role nobody has said. A role that is not required is left out instead.
- `now` is the moment of the save, written at `at` alone; the save writes the moment in its place.
- Every key and value is read as a string, as YAML 1.2's core schema reads it: `on` is a word, not `true`, and
  `2026-10-01` is text in a calendar's form, not a date object.
- The comparators are named by their Unicode signs: `= ≠ < ≤ > ≥ ∈ ∃ ∄`.

## Knowing: who said it, and how they know
A statement is in the ledger because someone **said** it, **read** it, **made** it or **derived** it (manifesto:
provenance). These four verbs are the knowing acts; each takes statements as its `of`.

```yaml
- say:  { by: sam, of: [agreed, paid], at: now }
```

- A knowing act with no `of` covers every statement of its bean that no other act covers. Every statement is covered.
- A knowing act's `at` is written `now`, and the save writes the moment in its place. A moment typed there is refused:
  only the clock supplies it.
- **Who knows that a statement ended** says that alone: an act whose `of` names its window, `<id>.during`. The act that knew
  the statement stays as it was and goes on knowing the rest of it, so no act is ever rewritten. An end another party
  decides is written the same way: the statement's window closed, and the act says who decided it.
- `say` is by a person (a body at reason) or a document (a sayable). `read` is by a body. `derive` is computed from
  what was given — a count, a digest, a merge, an inference — and names it, `from`: it holds nothing its inputs did not,
  and is no better than they were. `make` is made here: prose written, a name minted — from nothing given, or out of
  what it names `from`, `through` a tool: a copy is a holding (`hold`) made from the holding it copies, through the
  copier. What is made from another is a new statement of its own, made, where a derived one is only known.
- **An agent's act is its session's.** An act an agent made is `by` the session bean it ran in, the one whose start and
  stop hold the act's moment; an agent's reading is `derive`, since `read` takes a body. Where no session holds it, the
  act is `by: unknown`, the agent named in its `note`.
- **Two knowers stand side by side.** Two statements about one thing, said by two knowers, both stand; neither
  overrides the other, whatever precision it claims (manifesto: never-overrides). A disagreement needs no marker. A
  person settles it with a `rule` statement, which names the statements disputed and the one chosen.
- **A judgment is its judge's** (manifesto: judge). That one version is better, clearer or more beautiful than another
  is a statement its judge `say`s, with its reason in `why` — never a property of the thing, and never derived. Whose
  judgment decides for a being is whoever `answer`s for it in the mode the judgment concerns, and under an agreement
  whoever its statements name.

## Verbs and their rows
A verb is a row with its valency: the roles it takes, what fills each, which are required, the qualifiers it allows,
and the default it derives where it has one.

```yaml
- verb: bear
  roles: { by: { shape: being }, of: { shape: statement } }
  qualifiers: { share: { shape: quantity } }
  required: [by, of]
```

- **The face's 21 verbs** (`core/law/core.yaml`): the knowing acts `say` `read` `derive` `make`; the order `be` (where
  a being is), `stand`, `part`, `name`; the four questions `come` `own` `answer` `acquire`; the layers' `pass`; and
  the two squares' eight positions.
- **The 50 rows** (`core/law/verbs.yaml`):

  | Group | Verbs |
  |---|---|
  | agreements, money, permission | `agree` `decline` `pay` `bear` `grant` `can` `represent` |
  | what a being needs, does and holds | `need` `meet` `use` `do` `hold` `run` `open` `move` `step` `attend` `produce` |
  | knowing about a being | `measure` `declare` `record` `reckon` `pin` `classify` `refine` `embody` `about` `concern` `rate` `weigh` |
  | failure and remedy, disagreement | `fail` `repair` `respond` `rule` |
  | the mechanics | `join` `specify` |
  | between gardens | `propose` `take` `rehearse` |
  | the network profile | `serve` `carry` `route` `translate` `filter` |
  | the other profiles | `book` `match` (accounting), `renew` (domain), `mark` `depict`, `draw` (view) |

- **A default is never written.** Where a row derives a statement — before the law, the owner answers; whoever paid
  bears it, alone — writing that statement is refused as a placeholder.
- **A new relation is a new verb**, proposed and ratified as the law is. There is no open relation: every relation is a
  statement of a verb the law has.

## The order
- **being**: what is. Its record is a bean.
- **nature**: **body** (takes room in space∞time) or the **sayable** (takes a place in the taxis, and stands on reason).
- **kind**: a row of `core/law/kinds.yaml`, or of the garden's VOCAB.md: its nature, and its position on each line of
  the ladder where it holds one. `host` and `person` are bodies — a host a device, a person an organism, living, at
  reason; `codebase`, `product`, `org`,
  `instance`, `virtual-host`, `domain`, `service`, `program`, `design`, `session`, `contract`, `garden`, `document`
  and `event` are sayables. A kind holds at most one position a line, each on a line that holds its nature.
- **stand**: the one relation of the order, `stand: { by: cell, at: molecule, as: made-of }`.
- **part**: `part: { by: wheel, of: car }`. A part never stands above what its whole is made of.
- **line**: an ordered run of positions. Time is a line, and so is a walk.
- **level**: a step of a line. The face keeps the two frames, reason and the said's three levels; the bodies' other 23
  are rows of our knowledge tree (`core/law/levels.yaml`).
- **The squares.** A figure is a square of opposition whose four positions are verbs over a statement:

  | Square | Contraries | Subcontraries |
  |---|---|---|
  | necessity | `necessary` · `impossible` | `possible` · `contingent` |
  | permission | `obligatory` · `forbidden` | `permitted` · `omissible` |

  Contraries cannot both stand, nor contradictories (`necessary` · `contingent`, `obligatory` · `omissible`), on one
  statement through one source; subcontraries can. A `necessary` statement names what it is necessary `through`,
  except of the crown: `necessary: { of: theone }`. A risk is `possible` of a failure; a clause is a statement on the
  permission square, `through` the agreement that asks it.

## The four questions
Four things are asked of every being, each its own statement, never one:

```yaml
- come:    { by: self, through: [ { someone: person, at: maker } ] }   # through whom it came to be
- own:     { by: sam, of: self }                                       # whose it is
- answer:  { by: sam, of: self, as: keeping }                          # who answers for it, and in which mode
- acquire: { of: self, from: shop, as: bought, at: 2025-03-01 }        # from whom it came to us
```

- **Whose it is — `own`, one owner, no modes.** `by` the owner; or `from` the parent a being is owned through (an
  instance through the product it runs); and `through` the agreement, where its owners own it together. An owner
  outside the ledger is still a being: a bean for the provider, the authors, the registry. A **person** is owned only by
  the crown, `own: { by: theone, of: self }`: no bean holds a person. An **agreement** may be owned by the crown, and a
  **happening** between people (an `event`) too. The crown owns and never answers.
- **Who answers for it — `answer`, one statement per mode**, `as` one of four: `law` (before the law), `keeping` (who
  runs and keeps it), `meeting` (how others meet it), `paying` (who pays for it).
  - Before the law, the owner answers. That is derived, never written; an `answer` `as: law` is written only where
    another answers: a person for themselves (`by: self`), each party of a crown-owned agreement, the host of a
    happening, a keeper who takes it over.
  - `keeping` stands only on what runs or is kept; nobody keeps a record.
- **From whom it came to us — `acquire`**, `as` one of bought, rented, given, lent, inherited, `from` the vendor or
  the giver, `at` the day, `through` the agreement. The seller of a server is neither the hands that made it (its
  `come`) nor its owner.
- Ownership is not place: an instance is owned through its product and `be`s `at` the machine it runs on. Moving a
  machine changes where things are, never whose they are.

## Agreements and money
- **An agreement** is a bean of the kind `contract`. Each party `agree`s, `of` what it concerns, `through` its words
  (`written`, `spoken`, `unstated`, or the document or event that holds them), `as` its part in it (lender, tenant),
  `at` the day it said yes. A party that said no `decline`s.
- **An offer is not an acceptance.** An `agree` is a party's yes. The day nobody said is left out; one placed only by
  what it followed is written so, `at: "after:<bean>"`. One party's report of another's yes is the reporter's word,
  and the knowing act that covers it says so.
- **A clause is a statement on the permission square**, `through` the agreement: `obligatory: { of: rent, through:
  agreed }`, where `rent` is the `pay` it asks for. Each clause asks one statement; what it holds beside — the day it
  falls due, how it repeats, when it falls due relative to another position, how long before a reader is told, its
  window, an allowance, what it occurs for, what brings it into force — is its form, `clause` (core/law/measures.yaml),
  on the position on the square (or on a `can`, a clause in its words alone), judged by rule `measured`.
- **Money is a quantity.** An amount is `{ count, unit }`: the unit a currency, of ISO 4217 or a digital token
  (`seed/knowledge/digital-tokens.tsv`), no sibling above the other, the count plain decimal digits with no more places
  than the currency uses. A count or a share is what was written, never converted. No factor joins two currencies: a
  rate is a `measure` someone made, at a moment, from a source, in the unit `USDT/BTC`: so much of the first for one of
  the second.
- **Who paid and who bears it** are statements: `pay` (`by` the payer, `of` the whole amount, `to` the payee,
  `through` what it was paid under) and `bear` (`by` each who bears it, `of` the payment, `share` their part). Whoever
  paid bears it alone unless a `bear` says otherwise.
- **A balance is read, never written.** What one party owes another is computed from the payments and the clauses
  (`python3 bin/daftar.py ledger`, from each `pay` and `bear`), exactly, in fractions; a stored balance is a second copy, and it drifts. Who takes
  a remainder is a clause, never arithmetic.
- **A party may act for another** (`represent`): what it does binds that one.

## Place and time
- **`be` says where a being is**: `at` a position, or at a being — the rack a machine stands in, the machine a program
  runs on, the register a record is in — and `as` the way it is placed: `place`, the most general; a code's `order`
  among others; a record's `presence` in a register; a process's `habitat` in its machine; a `location` in a place
  system, measured from its datum.
- **A position is a dot in a system**, written in that system's one form: `2026-10-01`, `persian:1405-07-09`,
  `"2026-09-12 19:30+03:00"`, `192.0.2.10`, `tcp-port:445`, `ordinal:3`. Where two systems read one spelling, it
  carries its system's name before a colon (`uri:https://example.org`); a spelling no system reads is refused. The
  systems are the standards' (`core/law/`): calendars, reference systems, filesystems, address spaces,
  the ordinal line, and the line of amounts (`amount:50000 USD`), where a schedule's tiers lie at the amount each
  begins at.
- **An extent** is two positions of one system, as ISO 8601 writes an interval: `2026-10-01/2027-09-30`,
  `persian:1405-07-09/1406-07-08`.
- **A day finds its other half** by its system's complement: stated (an offset), the bearer's (the garden's `zone`),
  or the system's. A day in a garden that names no zone is refused.
- **A day nobody said** is placed by what it came after or before, `"after:<bean>"` or `"before:<bean>"`: it orders
  and names no day.
- **What a being can hold** is `hold`: `hold: { by: nas, of: { count: "2", unit: TBy } }`, read beside what is placed
  in it.
- **Two bodies are not in one room at once.** Two `be … as: location` at one position that names a point — a rack's
  slot, a coordinate, one network address — are refused unless one is part of, or at, the other or a feature of it (a
  sayable takes no room); an area — a country, a postal code, a network — holds many, and each system says which its positions name
  (`covers`); so are two listeners at one port on one address; and a being attending two happenings whose times, to
  the moment, overlap. A garden may declare a verb **exclusive** in its `VOCAB.md`
  (`exclusive: [ { verb: attend, why: … } ]`): then one being holds it once over any extent of its `at`, across every
  bean, and what was declined, or has ended, holds nothing.

## Names: what establishes an identity
A name is a statement: the namespace gives it.

```yaml
- name: { by: lenovo, of: self, as: "PF-12345" }        # a maker's serial
- name: { by: dns, of: self, as: "example.org" }        # a domain name
- name: { by: label, of: self, as: "P2", at: rack-a }  # a label, once within its rack
```

- A namespace is a row: the standards' are the core's (`core/law/namespaces.yaml`: `dns`, `mail`, `e164`,
  `ieee-eui48`, `uuid`, `sha-256`, `blake3`, `openpgp`, `ssh`, `wireguard`, `garden-id`, `garden`), and a garden adds its own
  in VOCAB.md — a maker's serials, an employer's numbers — named for whoever gives them.
- A namespace's row says whether it gives a name **once**, and within what. `once: "true"`: a name names one being in the
  whole garden, and that is what establishes an identity: the gate refuses one name given once to two beings. `once: at`:
  a name names one being **within a scope**, the being or the feature the name is `at` — a panel in its rack, a port on
  its panel, an extension in its exchange. The gate refuses it given twice there, and takes it again in another scope; it
  establishes nothing beyond its scope. `once: "false"`: a name may name many, as a shared mailbox.
- A name within names (`R7 · P2`) is **read** by following the scopes, and never stored: the panel says `P2` at its
  rack, the rack `R7` at its floor, and `python3 bin/cursor.py <bean>` prints the whole. So a rack given another label
  changes one statement.
- In its own garden a being's name is its bean. A name that is to cross to another garden is qualified by the garden
  that gave it, `name: { by: garden, of: self, as: "<garden_id>/person:sam" }`, and a garden that takes it in keeps it
  byte for byte: its id is this garden's, or one a `garden` bean here is named by. An identifier someone else assigned
  — a package's name, a registry number — is that registry's name, and nobody's to qualify.
- A garden's id (`garden-id`) is twelve hexadecimal digits, and never this garden's own: a `garden` bean records
  another garden.
- Choosing or settling a name that establishes an identity is the gardener's (class F).

## What a being is, measured, coded and used
- **`measure`** reads a property of a being (ISO 19156): `of` the being, `as` the property, its `value`, `at` the
  moment, `through` the instrument, `by` the observer. A reading made again is a new statement; change is read, never
  stored. A unit is UCUM's code (`kg`, `GiBy`, `Ohm`), its English name the law's (`core/law/units.yaml`); a
  temperature read is a position on its scale (`C:21.5`), never a quantity. A standard's own code of a unit — an
  invoice's `KGM`, a month it bills — crosses into the law's units and kinds by a table of the law
  (`core/law/registries.yaml`, `units_crosswalk_form`): a value written with it is read as the law's, and the law's
  written back with it (`python3 bin/units.py`), and a month an invoice bills is a cell of the calendar, never a duration.
- **`classify`** says what a being is in the world's shared terms: a code of a scheme of our knowledge tree,
  `<scheme>:<code>` — `isco-08:2522`, `isced-f-2013:0612`, `technology:samba`. **`use`** says what it rests on: a
  technology, a field. Every code is checked against its scheme; an invented code is refused. The schemes are kept
  whole in `seed/knowledge/`, each under its own licence, and read by today's `python3 bin/knowledge.py`.
- **Needs and plans.** A `need` blocks what needs it until it is met, unless `contingent` is said of it; `impossible`
  of it, it cannot be met; `while` makes it hold only while a reading or a clause does. What a need asks may be an
  amount — a price, hours, a window's length — from its provider: a task's cost, applied while its condition holds. A
  plan is read on three axes (the operation `axes`): feasibility (its blocking needs met or meetable), efficiency (what
  it yields, against what it costs, per unit, never adding two units) and necessity (what needs it now), each with its
  evidence, weighed by a person's `weigh` into a sum and a mark — `optimum here, now`, `wasteful weight` — read each
  time; a mark orders what a person is shown and decides nothing. A walk's step the machine acts at (`machine`) is
  nobody's lead until its usual time has passed.
- **Readings** — how many, whether any, which first, how much — are asked of the garden each time and never written
  back as statements (`python3 bin/daftar.py reckon`). A reading is declared by `reckon`, its steps in its `reading`;
  what rests on one is fixed by `pin`, the moment it was read at and the commit, `<garden>@<object id>`.
- **Lines.** What a line held at each position is a series, `record`; a walk is a mapping's `step` statements, a case
  on it a `be` as order, and where it stands is read from its `move`s (`python3 bin/daftar.py seq`). A job a tool
  starts is a run, a course of what it acts on along the standard walk `walk-run` (queued, starting, running,
  stopping or paused, then done, failed, stopped or lost), held by its process's identity and kept in the store
  `runs` (`python3 bin/daftar.py run`; `run setup` writes the walk into a garden). **A course is drawn one way**
  wherever a page draws one (the view's archetype `course`): its walk's steps in their order, the one it stands at,
  since when, who acts, overdue, its needs met or not and blocking or not — a course written, a clause's occurrence
  (due on its day, met when a payment `settles` it) and a standing need (holding, or crossed while a `fail` of it has
  no `repair`, or silent past its `interval`; the reading that probes it fails apart from it, a `fail` by the reading),
  each read as a course by bin/seq.py `courses` and never written as moves. Each line's own
  structure is a value in a form of core/law/lines.yaml, and rule `line` judges it. A region of a line (`extent`) and a
  repetition along one (`recurrence`, each of its places `at` with a time of day where it names one, `5T17:45`) are
  forms of core/law/measures.yaml; how well a value is known is inside it (`u`,
  or `accuracy` with its kind); and what a placement holds there — what it takes of its host, how well its position is
  known, its window — is `be`'s form `placed`. Rule `measured` judges them, and sums what is placed as room in a host
  against what it `hold`s.

## Layers, standing and the law
- **The layers**: manifesto, law, reasoning, journal, history, queue, names; beside them the sources the flow law adds
  (`core/law/layers.yaml`). The MANIFESTO says what daftar holds to, one clause to a sentence, and the gate never
  applies it: the law carries it, and a document names the clause it carries, `(manifesto: <key>)`. LAWS are clear
  and brief. REASONING is their backbone (`seed/RATIONALE.md`). JOURNALS are the leads reasoning is drawn from.
  HISTORY is the exact record they are written from.
- **Standing** is the law's own: the layer a file sits in. A file stands in one layer.
- **A pass** moves statements from a layer to a layer by a method, `pass: { of: [r1], from: world, to: estate,
  through: record, as: read }` — into the estate, `as` the act it is known by there — and stands only where the flow
  table grants it (`core/law/flows.yaml`): of the rows that hold it the nearest decide, a row that names `as` nearer
  than one that names only layers, and rows as near stand together, so one that refuses refuses it (the nearest's use
  `flows`, `core/law/lines.yaml` `nearest`). A row `ratified` is refused until a garden's own row
  grants the party it names, with the basis it grants on; a garden's own rows otherwise only refuse.
- **A session's pass log** (`captures/passes/<slug>.jsonl`, which the session's bean names in `details`, `pass_log: {
  requests: { holds: "file:<path>" } }`) holds what its launcher (`bin/launch.py`) and its save logged, one pass to a
  line, in the pass's valency with where it came from and went: `{"from": {"layer": "words"}, "to": {"bean": "lease",
  "at": "agree#a1.at"}, "through": "say", "as": "say", "metadata": {"quoted": 1}}` — a file `{file}`, a value `{bean,
  at}` at its statement's path, another garden `{garden}`, a layer that holds no files `{layer}`; `metadata` only the
  counts and ids `core/law/flows.yaml` names, never the material. A commit that stages the log claims the session:
  the log only grows, each pass it gains is granted, every said value the commit adds — a role of a statement a `say`
  knows — has a granted pass into it (the save traces each one), and a `say` by a person it adds has a pass from
  `words` or `instructions` into its bean.
- **The law** is `core/law/*.yaml`, this document, `CHECKLIST.md`, `MERGE.md`, `VOCAB.md`, `GARDEN.md`, the standards'
  tables in `seed/knowledge/`, and every file a release keeps (`seed/LANGUAGE`). A change to any of them is a
  RULE-CHANGE, which a person ratifies.
- **`VOCAB.md`** is the garden's own rows, under these keys only: `kinds`, `levels`, `namespaces`, `flows`,
  `flow_sources`, `standing`, `verbs`, `units`, `tables` (rows added to a table the verbs name), `exclusive`, its own
  checks as readings (`rules`, `expectations`: *A garden's own checks*, below), a
  system of positions, a scheme of codes and the files they name of its own (`systems`, `schemes`, `files`), and a
  foreign system's records read from its statements (`crosswalks`, in `core/law/crosswalks.yaml`'s form, never a model
  a row of the standard crosses in its system and series; used where a bean of its kind is) — and the
  profiles it takes, by their names (`profiles`). A row
  never takes a name the law has: one name, one row. **Every row the garden adds is used** by a statement or a bean, or
  says why it is vacant (`vacant: <why>`), the manifesto's `whole`: a row is added with the first bean that uses it. A
  row of a table is its name (`jobs: [backup-target]`), and one nothing uses says so as the law says its own vacancies,
  `{ row: <name>, vacant: <reason>, why: "<words>" }`, the reason one of `core/law/vacancies.yaml`'s. A row said vacant
  stands when something uses it, so what is switched off and on after that changes no law.
- **A garden's own checks are readings, of two kinds**, each a row of `VOCAB.md` with its name, its reason (`says`) and its
  `reading`, in the grammar the law's own rules are stated in and read by the same reckoner. A **rule** (`rules`) refuses:
  its reading's `refuse` names the steps whose members break it, and the gate holds it as it holds the law's, at every
  door. An **expectation** (`expectations`) never refuses: its `tell` names the members that are not as expected, each a
  standing need, told by `bin/waiting.py --expected`, `bin/now.py` and a page's queue to whoever keeps the being, by its
  name, `<bean>#<id>.<expectation>` of a statement and `<bean>.<expectation>` of a bean. A person's own statement of that
  name answers it — `meet`, `repair`, or `contingent`, it stays as it is — and it is told no more while that answer holds;
  an agent's act alone answers nothing. The gate says nothing of an expectation's members: it has no warnings. The law
  has expectations of its own beside its rules (`core/law/core.yaml` `expectations`).
- **Profiles** — network, domain, accounting, storage, view, knowledge, code, markets — stand on the core
  (`core/law/profiles.yaml`): their verbs, kinds and namespaces are rows of `core/law/verbs.yaml`, `kinds.yaml` and
  `namespaces.yaml` marked with their `home`, their tables, forms and words their own, and
  what one adds to a form of the core (the code profile's attributes of a placement) is named. A garden **takes** a
  profile by its name in `VOCAB.md`'s `profiles`, a RULE-CHANGE, and uses none of a profile it does not take (rule
  `profile`). A profile may bring an **asset**, `assets/<profile>/`, which a garden receives while it takes the profile
  and which opens no concept of its own: the `view` profile's draws a page whose drawings are its `draw` statements,
  the `accounting` profile's reads an entity's books from its `book` and `match` statements, never storing them, and
  the `storage` profile's reads what each content's keepings leave open from its holdings, never storing it.
- A garden's row that proves general is **promoted** to the standard by a pull request to the daftar repository
  (manifesto: learn-once). A mechanism that is universal may come complete before anything occupies it (manifesto: whole).

## Ground rules
1. **One statement, one place** (manifesto: once). A fact is stated in the bean of the being it is about; elsewhere it
   is taken by its id, `<bean>#<id>`.
2. **Abstraction, not force-fit — and structure before prose.** What fits no verb goes into `details`, whole: never
   bent into a verb that nearly fits, never dropped. Inside a statement there are only its roles, its qualifiers and
   the five keys; a remark goes in `note` or `why`, and a new kind of fact is proposed as a new verb or a new row
   (manifesto: structure).
3. **Reference external truth, or capture it knowingly.** A fact is stated here, pointed to where it is kept, or
   captured: a dated copy taken so something can be rebuilt, never authoritative, never applied back without reading
   the source again.
4. **Legible to people and agents.** Plain YAML and Markdown, small files.
5. **No cleverness that needs explaining.**
6. **Reads correctly cold** (manifesto: cold). Spelled-out words, explicit units, absolute positions.
7. **No secret in the ledger** (manifesto: never-secret). Nothing a garden holds carries a secret — a password, a key,
   a token, a card number, a government number. Where a secret is needed, the ledger says where it is kept, never what
   it is. Rotating one that reached the ledger is the gardener's, journalled without its value. A private key has a
   form a gate can know, and the gate refuses it in any file a commit stages; every other secret is the writer's to
   keep out.

## The Contract of Parts: who decides
This table is the one statement of who may decide what (manifesto: parts).

| | Decision | Who |
|---|---|---|
| **A** | record a newly **observed**, reversible fact | an agent alone: a statement its session derives, `at: now`, journalled |
| **B** | record an **inference** not directly observed | an agent alone: `derive`, naming what it was derived `from`; not settled |
| **C** | **change or remove** a statement | its own session's earlier statement: an agent (journal both); one a person said, or one safety rests on: **a person ratifies** |
| **D** | state or change what a **person said** (`say` by a person) | **a person only**; an agent may propose |
| **E** | change a **safety-critical** statement: a sensitivity (`rate`), a `forbidden`, a failure in progress | **a person ratifies** |
| **F** | choose or settle a **name that establishes an identity**, or take one in from another garden | **a person ratifies**: it governs every future merge |
| **G** | change **the law** — the core, a verb's row, a kind, a namespace, a flow, VOCAB.md, GARDEN.md; or a clause of MANIFESTO.md | **a person ratifies**, journalled as a RULE-CHANGE |
| **H** | a dated exception to a rule | the core's rules take none; the letter is kept so the others keep theirs |
| **I** | an **automatic merge** with no conflict | an agent alone |
| **J** | settle a **merge conflict or an uncertain identity** | **a person ratifies** |
| **K** | **journal** what was done | everyone, always |

The person who ratifies in a garden is its gardener — for an organisation, a person who answers for it — or, for a class
the gardener delegates for named beans, the person a `grant` names (`as: ratify`, `class: <letter>`). Nothing is
delegated by default. A person's ratification (C to G, and J) is a commit that person signs with their ratifying key, or
one a grant `as: ratify` of that class names; a hub refuses a change of those classes that no such commit brings, and
where no hub judges, the ratification is the entry's word alone, and says so. When the class is unclear, an agent
proposes and a person ratifies. An agent that meets something it may not decide parks it as a need on the bean it
concerns — `need: { id, by: self, of: <what>, from: <whose>, note: "class <letter>" }`, its neighbourhood and
recommendation in that bean's `details.waiting.<id>` —, does everything safe around it, and carries on. How pressing it
is is its strength (`contingent` of it, it waits without blocking); a need that waits on another names that one in its
`of`. The person whose it is meets it (`meet`), known by their own `say`; a need withdrawn is taken out, its entry naming
it. What waits is read, never kept (`python3 bin/waiting.py`), and `log/pending.md` is a view written from it, the queue
as it stood kept below it as history.

## The journal and the gate
- **Each change carries its journal entry**, in `log/journal.md` and in the same commit: who, what and why
  (manifesto: hidden). People record decisions and approvals; agents record what they ran, why, and what happened. A heading is
  written by the clock (`bin/journal.py`, which `bin/save.py` calls), never typed.
<!-- the gate's rules, written by `python3 bin/rules.py --write` from core/law/core.yaml -->
- **The gate** is `core/check.py`, run at every commit by the pre-commit hook `bin/hooks/pre-commit` on the staged
  files. Its twenty-one rules are strict: each breach is an error, and the commit is refused. `CHECKLIST.md`, Part A,
  lists them as the law states them — `form`, `valency`, `knowing`, `placeholder`, `order`, `life`, `necessity`,
  `squares`, `bearer`, `frame`, `names`, `layers`, `ratify`, `consent`, `harm`, `room`, `vacancy`, `kept`, `line`,
  `measured` and `profile` — and three of them are readings of the law: `order`, `life` and `necessity`.
<!-- the end of the gate's rules written from the law -->
- **The commit's own rules**: every bean a commit changes is named by the journal entry it adds; a statement it adds is
  known by an act it adds, at that entry's moment; a change to the law says RULE-CHANGE. Only the commit that adopts
  the core in a garden, a RULE-CHANGE, carries the moments its history recorded: `bin/dmupgrade.py <a release of the
  core>` translates the garden in place and writes its entry with the translator's count, and a person fills in who
  ratified it and why, and commits. A garden grown from a release of the core is in it from its first commit. **What is kept is not damaged**: the
  journal is appended to and never rewritten, a series' part is written once, and a commit names in its entry each
  header key or statement it takes out of a bean, empties none it keeps, and leaves every bean a body.
- These rules confirm that the words are there and well formed, not that they are true; honesty is still the writer's
  (manifesto: checked).
- Each writer signs its commits with a key its bean names: a person with a key only their presence opens, an agent with
  the key of the machine it runs on; the hub reads the writer from the signature, and the entry names the session.
- A garden with more than one writer has a hub that judges every push again (`bin/hub.py`): each commit signed
  by a key a writer's bean names (`name: { by: ssh, … }` or `openpgp`), what it changes within that writer's grants,
  and the whole garden by the gate.
- A release a garden upgrades to is authenticated before any of it runs: a signed tag against the keys the garden's own
  release names (`seed/RELEASE-SIGNERS`), or the commit a person names or confirms (`bin/dmupgrade.py`).

## Who may see, and what is held off git
- **Sensitivity is derived, never stored**: a code of a scheme the garden marks special-category makes a bean
  special-category; a bean that `concern`s a person who is not the gardener, or such a person's own bean, makes it
  personal. A person may raise it with `rate`; only a person's own word lowers it — a `rate` said by a person, never
  derived (class E).
- **Another person is kept by name only on their own word**: an `agree` of theirs, not declined, to an agreement this
  garden holds — a consent to be kept here by name is one — or, for the gardener of a garden this one has met, the
  meeting itself: the `garden` bean they `own`. A word that has ended still keeps their name here, until they are written
  under an opaque id; that every word of theirs has ended is told, not refused (the expectation `consent-holds`).
  Otherwise they are an opaque id (`p-<8 hex>`, its title the id), their name and the ways to reach them held off git.
  Their future whereabouts are held off git whatever they agreed to: a happening wholly ahead, attended by such a person,
  keeps its location sealed.
- **What harm can come of, git does not keep.** Special-category material is **sealed** before the commit that would
  carry it: the statement keeps its verb and its id, and in place of its roles holds `held`, a pointer to a store a
  host resolves (`root:<root>/<32 hexadecimal digits>`), and, where the bean concerns a person who is not the gardener,
  the word it is held on, `while: <their agree>`. The entry that seals or unseals one says so, `- held: <bean> <id>
  added` or `erased`. No seal takes back a value already in the history. `python3 bin/held.py` seals a statement by
  its id, mints the pointer, and keeps in the store what it said and the day it is to be erased by, which the host that
  holds it reads (`due`, `check`); the hook checks at each commit that the store here holds what it adds. The gate
  never reads a store: a gate that judged one machine's disk would pass on one and fail on another.
- **Who may do what is closed by default.** The gardener may; anyone else may what a `grant` opens — `as` read, write,
  enact or ratify, `of` the beans or statements it covers — or a reading, every bean it holds, read each time from
  the documents of `beans/` itself — `to` whom (a being, or every member of a reading), the parts of each it opens and
  whether each use asks a reason its `cover`, `at` the extent it holds over, and its `window` where it holds only at some
  times — a repetition each of whose occurrences lasts, office hours on working days (`window: { of: time, in: iso-week,
  each: week, at: ["1T08:30", …, "5T08:30"], lasts: { of: time, measure: { count: "10", unit: h } } }`): it then holds at
  a moment in its `at` and in an occurrence of its window, read in the garden's zone, and one that lasts past midnight
  holds on into the next day —
  held by the gardener, by the person a record is of or concerns, or by an agreement over its own bean; a position on
  the permission square that forbids a grant refuses what it would open. `python3 bin/pass.py` reads them (`may`).

## The store: what git cannot carry, kept as rows
- **One universe.** A being has one id wherever it is kept: a bean, rows in a store, or both. Nothing makes a being a
  bean or a row by its kind. Where a statement is kept is a choice of keeping, not a kind of fact: a being's statements
  are the union of every keeping, as a set (MERGE.md: two statements are one when their forms are one, and under one id
  two forms are a conflict a person settles), and two acts that know one statement are both kept.
- **A store** keeps statements off git, as rows, on a host: what a tool reads off the world or makes, in numbers git
  cannot carry. What a person says goes into a bean. A host keeps a store where its bean says,
  `details.stores.<name>: { at, form, readers }` (core/law/layers.yaml `store_shape`); its file is kept in one of the
  forms the law lists, each an occupant of the place (SQLite, today), none of them the store itself.
- **Each row is a statement in the law's grammar**: one relation a verb, a column a role and a qualifier, the being
  whose statement it is, its id, `while`, `during`, `why`, `note`, and the act or acts that know it. A row names its knowing act,
  as a bean's act names what it knows (`of`): one act covers everything a run put. A row given no id is named from its
  form, `<verb>-` and sixteen hexadecimal digits of the SHA-256 of its form, so the same statement twice is one row; a
  statement of a bean that has no id is named from a store by the same digest. A name the world gives in bytes is
  written `escaped`. A store keeps no sealed material. A statement leaves a store only with its removal recorded: who,
  when and why.
- **Names, inodes and trees.** A file is a folder holding a content under its name (`hold … as`). Two names of one
  inode hold it through the volume's one holding of it (`hold … through`), which is the room it takes, counted once:
  a listing that says each file's inode and how many names it has gives them so (the `file-tree` reader's `link` and
  `inode`). A folder's **path** beneath its volume is the volume's name of it (`name: { by: <volume>, of: <folder>,
  as: <path> }`), one statement a folder, the path its id is minted from; a file's path is its folder's joined to its
  own name, read without walking up `part`.
  A volume's carrier is a disk, or a content that holds it — an archive, an image — read as a volume like any other.
  A tree's **manifest** is the checksum lines of its files (formats.yaml `checksums`), sorted by path; a **dataset** is
  the content of a tree's manifest, named by its BLAKE3: what two folders hold alike is one dataset, read and never
  written, and its manifest is kept as a file only where it must outlive the trees.
- **The pointer.** A bean names a being kept only in a store `store:<kind>:<id>`, and one of its statements
  `store:<kind>:<id>#<id>`. The gate checks its shape, its kind, and the nature its role takes. It names no store: a
  being keeps its id when it moves between stores, or gains a bean, whose kind it keeps.
- **Statements move between keepings, never by retyping.** A bean's statements are kept in a store with the acts that
  knew them (`keep`); a row exported into a bean is known there by a `derive` from the acts that knew it; a row copied
  into a bean by hand is refused (core/law/flows.yaml). `python3 bin/store.py` keeps, reads, exports, imports and checks.
- **The check of the union.** The rules that span keepings — `names`, `order`, `room`, `line`, and that each act a row
  names is a knowing act — hold over git and every store a host keeps, and the store's check judges them where the
  stores are, reading git as well: whole, by the engine's own rules, while the union is small; when it is large, each
  rule that is a reading of the law by its reading compiled to SQL (core/union.py), with the engine's words at the
  engine's places, and the rest by queries where it has them, naming each rule it did not judge. The gate never reads
  a store, so its verdict on git is the same on every host.
- **What a store keeps is read where it is kept.** A row names another being's statement as a bean's is named,
  `<being>#<id>`, whichever store on the host keeps that being: a run's act in one store derived from rows in another.
  A record a store keeps may keep its rows there too, as parts held to their digests (`bin/store.py series`), which
  rule `line` and a reading read beside the parts in files; git carries none of them.

## Imports and exports: one machinery
- **One way in and out.** Another system's records come in, and the garden's statements go out, through one
  machinery: a **format** turns bytes into records and back (core/law/formats.yaml `formats`: a container's syntax,
  never a model of records); a **reader** gives the records of a model where a format alone cannot (`readers`, one
  table: a path split into its folders, an id minted by a convention, a provider's columns checked, a bank's
  statement read by its profile's adapter); a **crosswalk** says what each
  field is in the law's grammar (core/law/crosswalks.yaml), read both ways; one **knowing act** knows what came in; a
  **keeping** holds it — a store, or a bean. `python3 bin/import.py` and `python3 bin/export.py` are its two doors.
- **A crosswalk read both ways.** A row that names its `format` and its `act` is read into statements as well as out of
  them: a field's path `<verb>[<role>=<value>,…].<role>` names the statement it writes, `self` in the one required
  role of a being the verb leaves; a field's `as` names its conversion (formats.yaml `conversions`), each with its
  inverse or saying it has none. What runs through beans, a position, a course's standing, is read one way only, and an
  import lists such a field, never guesses it. A garden's own rows (VOCAB.md `crosswalks`) are read the same way.
- **Each import is a knowing act**: a `read` where a body read the thing (a scan, a device, a file's metadata), a `say`
  where a document states it, a `derive` from statements kept, a `make` where a tool made it — one act for all an
  import keeps, or one a record. The flow law is asked for the pass before anything is written (core/law/flows.yaml).
- **The same source again changes nothing.** A row is named by its form, so a statement read twice is one row; one
  source read by the same act is imported already. A second reading adds its act to each row it read, so when a thing
  was last seen is read from the acts, and what a later reading does not find keeps its rows: change is read, never
  stored. A statement an import wrote with `unknown` in a role a later import fills is taken out, its removal recorded.
- **The account.** Every value of every record is carried, or listed as not carried with why — counted by its field
  when there are many — and a crosswalk marked `whole` fails on any it lists. Nothing is passed over in silence.
- **Where an export goes is the flow law's.** Printed or written on this host, statements are shown to whoever runs it;
  a garden's own material never goes to a public repository; another garden is given a proposal (bin/propose.py),
  never a file; a sealed statement is never read.

## Storage: keepings, risks, datasets and transfers
- **What is kept, read.** The storage profile reads where each content is kept: every holding of it, through
  `through` once, on the volume that holds the folder, on the carriers that hold the volume — a disk, or a content that
  carries it. Data is not conserved as a stock is, so nothing is booked from one keeping to another; whether a content
  is safe is a reading (`keepings`), never written.
- **Risks and policy as data.** A risk is a row of a garden's `risks` (VOCAB.md): what may happen, and the ways a
  content is safe against it, each a map of keeping properties (core/law/profiles.yaml `keeping_properties`: distinct
  disks, volumes and places, a keeping offline, found whole within a time, its key held twice; an array and an
  immutable keeping vacant) to the least count of keepings that hold each. A policy is a code of a scheme of the form
  `keep` — the risks its members must be safe against, how recently a keeping must be found whole — said of a root by
  a person (`classify`) and inherited down `part`, or read for a code a content holds (`for`). What is open is said
  with what would close it: "disk-fault: 1 more keeping on another disk".
- **Datasets.** The folders whose trees are one manifest hold one dataset (`datasets`): equal trees found by a
  fingerprint, named by the BLAKE3 of their manifest (formats.yaml `checksums`).
- **Events.** The contents of a tree by their moments, a new event after a gap (`group … gap`, the grouping
  `events`): a `produce.at`, else a date in a name or in a folder's name.
- **Schemas and boxes.** A directory's schema is a person's word (`classify` of the folder as a schema of a scheme
  of the form `schema`): its nodes say where a member belongs by its facts — `{day:yyyy}/{day:yyyy-mm-dd}/{name}`,
  `Apart/{within}/{name}` — the first node whose `matches` it holds. A box is a directory whose nodes are `links`: one
  flat folder of blobs, each content once under its BLAKE3 (`.blobs/{blake3}`), and every node a schema of names, each
  a hard link to its blob, so a schema takes no room and changing one moves no byte. A member holding a code that sets
  apart — another's material — is linked only at the nodes that match such a code, and spread nowhere else. A reading (`layout`) says what is
  in place, what is out of place, and what a box still has to link; nothing is moved by it. A live directory, edited in
  place, is never linked: the storage watcher reads it, says what was added, changed and gone, and keeps each content
  the first time it is seen in a box on another disk, each name's earlier contents as its versions, capped.
- **Transfers.** A copy, a move or a verification is a course on the profile's walk `walk-transfer` (queued, copying,
  verifying, done; paused; failed, stopped), of the being it fills, needing the dataset it is to hold and meeting the
  need when every content is found whole; its work is done by runs. `assets/storage/bin/storage.py` and `transfer.py`
  read and keep them at a store's scale.

## Groupings: patterns, classes and their previews
- **One engine.** A name's pattern, a class and a preview are one thing seen three ways: a **grouping** gathers members
  by a rule, its **members** stand with what is set apart from it, and its **line** shows it in place of its members.
  Each is a **reading** (`reckon`): read each time, offline, the same each time, never written back. What a person says
  of a member — a `classify` of it — stands above what is read (core/groupings.py; core/law/lines.yaml `groupings`).
- **Patterns.** A name fits a **template** of literal text and slots (lines.yaml `slots`: a counter, a date a calendar
  has, a time, a digest …), a row of a scheme of the knowledge profile's form `pattern`: the release ships the
  conventions their publishers document (`name-patterns`, DCF's), a garden extracts its own, each accepted row a
  journalled write. `fit` groups members by the most specific row their text fits — more literal characters, then
  fewer slots, then the order read (the nearest's use `patterns`) — and mines what no row knows: a
  counter's runs and the positions nobody holds, a date in every calendar whose days it names. A row `suggests` classes,
  `marks` the folder a file's name speaks for, and applies only `within` a whole or `beside` siblings of a code. It
  takes the whole text, a `part` of it or a `word` in it (`match`) — a holding's name, a folder's, a note, or its
  `path` beneath its volume, so a folder's word anywhere above a file suggests its class, read again by the store
  each time its rows change — and may be read for what it suggests alone (`only`),
  making no group; a width `4+` is a least width, a counter padded to a width it outgrows.
- **Classes.** A scheme of the form `class` holds codes that may stand for a being (`work:<org>`), some `apart`.
  `inherit` reads a member's codes: those said of it; else those said of its nearest whole up `part` and of each
  folder that holds it — unless a nearer word, an `apart` code its name suggests, or not fitting its whole by kind, day
  and shape sets it apart, with why; else those its patterns suggest. Two codes of one scheme both stand, and so do the
  codes of wholes as near (the nearest's use `wholes`); `part` is acyclic (rule `order`), and a scheme's own cycle is
  refused.
- **The nearest.** Where several candidates hold one case — the flow table's rows a pass meets, the pattern rows a name
  fits, the wholes a member inherits from, the locations that cover a path — one ordering decides: the keys its use
  names in `core/law/lines.yaml` `nearest`, read in order, and what a tie of the nearest does there, declared at each
  use: `refuse` (none decides), `both` (every one stands) or `order` (the first, in the order the use reads).
- **Lines and groupings.** A group's line (`selection_form.line`) names its range, count, gaps, cells and the value its
  members agree on: what the gate's replies, the pages and the runs page show. The groupings are the standard readings
  a profile brings — a run of names, a day, a root's class, any list of names, a watcher's passes, accounting's lines
  of one merchant — and a garden adds its own (VOCAB.md `groupings`). The view's `aspects` are the board's frames
  through a cursor (archetype `cursor`); `shared` reads what several cursors reach by one.
  `python3 bin/group.py` reads them over a store at its scale: `match`, `line`, `of` a being, `mine` the largest
  folders, `root` a code said of a folder, `measure` the whole store.
- **The world's names and clocks.** A name's digits of any script are read as ASCII digits where it enters; a media
  type and its family come from freedesktop.org's shared-mime-info, fetched (`media-types`), or read where the machine
  installed it; a moment a device wrote on the epoch its clock counts from (formats.yaml `clock_epochs`) is a clock
  never set, and carries no moment.

## Merging
Two branches of one garden merge bean by bean. A bean's statements are a set: what both sides hold is kept once, and
what either side added is kept, a disagreement side by side. The header and `details` merge three ways against their
common base, and a change both sides made differently to one place is a true conflict, refused for a person to settle.
`MERGE.md` states it.

## Between gardens
(manifesto: gardener)
Inside a garden is interior — its clones, its writers, its hub. Between gardens is exterior: each garden autonomous,
known by its id, and two that deal with each other peers, each configured at its own end.

- **First contact.** Another garden this one deals with is a bean of the kind `garden`, named by its id (`name: { by:
  garden-id, of: self, as: "<its id>" }`), owned by that garden's gardener and answered for by them, so that gardener
  is a bean here too, named as their own garden names them. Recording a new garden and its gardener is the gardener's
  decision (class F), made in one commit. A `garden` bean named by this garden's own id is refused.
- **A name crosses as it was given.** A thing two gardens share is named once, by the garden that recorded it first,
  qualified by that garden's id; a garden that takes it in keeps it byte for byte.
- **What passes is a proposal, never a write** (`propose`, `take`). A proposal is one file, laid outside every garden,
  for one garden, made under an agreement both gardeners `agree` to. It carries whole beans as the proposing garden
  committed them, a stub of each bean they refer to, and the journal entry that would take them in. It passes on what
  was said in the proposing garden, by the garden proposed to, or in a third garden it came through, and nothing a
  person's consent forbids the garden proposed to (rule `consent`): `python3 bin/propose.py make`, `read` and `take`. A being is known beyond its garden by a name a namespace
  gives once, and a stub carries those names; nothing is stamped on what crosses.
- **Knowing crosses unchanged.** A statement travels with the act that knows it, and a person's word arrives as that
  person's word. An act known in another garden keeps the moment it was known at there, and holds that garden's bean
  beside it in its `at`, then each garden it came through, oldest first; the commit that brings it takes it from the
  last of them, the garden it came through (`take`, by the gardener, `through` the proposal's fingerprint), stamped
  by the gardener's save.
- **Taking in is a write like any other.** What a proposal brings is another person's word (class D), a name another
  garden gave (F), and every disagreement or uncertain identity (J). Reading a proposal writes nothing; taking it in
  writes in the working tree and never commits; the gardener's commit is the ratification. A proposal is taken once.
- **Taking in an agreement is not accepting it.** A party's yes is its own `agree`, recorded by its own garden in a
  commit of its own.
- **A test garden** says so in `GARDEN.md` (`test:`), and its beans are no facts about the world; a garden this one
  records as a rehearsal holds `rehearse` on its bean, and what comes from it is taken only as a rehearsal's. A rehearsal is grown,
  never cloned: a clone is the same garden, with the same id and the same word.
- **Two gardens exchange only while they run the same law** (`extends`).
