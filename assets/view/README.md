# view — a page of drawings, with the garden's live values beside them

`view` is the asset of the `view` profile. A garden that extends the profile receives it at `assets/view/`, and a
garden that leaves the profile has it taken away:

    python3 bin/dmupgrade.py <the release GARDEN.md records> --extend view     # or --retract view
    python3 seed/germinate.py <new-garden> --gardener <id> --profile network --profile knowledge --profile view

Extending a profile is a RULE-CHANGE, the gardener's to ratify: the upgrade writes `extends_profiles` in VOCAB.md,
brings the asset, journals it and runs the gate, and commits nothing. The asset's files are the release's; an edit to
one is a RULE-CHANGE, as an edit to any tool the release ships is. Its tool is `assets/view/bin/view.py`;
`view.py`, today's name, stays beside it until part 13 of v1.

**In a garden of the core** (v1 part 11) the profile is taken by its name in VOCAB.md's `profiles`, and the page is
written in statements (core/law/profiles.yaml): each drawing is a `draw` of what it draws, its `id` the key the drawing
module draws it by, holding the form `drawing` — today's entry of `views`, with the live values that sit on it under
`values` (today's `view_bindings`, each without its `view`) — and the page is a `draw` of its drawings in the order it
shows them, holding the form `page` (today's `view`, its `monitors` today's `view_monitors`, a card's `fields` naming
the `kind` and the `fact` — a verb, a key of the header, or what `details` keeps). The core's gate judges them (rule
`profile`); the asset reads them, and every being, through `lib/view_core.py`, and draws the page today's words drew.
`import` replaces each `draw` a selection changes through bin/safe.py, adds the author's `say` of it, and saves it
through bin/save.py. The cookbook's recipe (seed/COOKBOOK.md, "A page of drawings") is the smallest page.

## What it draws

A **page** is a bean that carries `view`. It names the garden's own **drawing module** (`view.drawings`, a
`file:` pointer to a Python file inside the garden, with no `..`) — the garden's code, never the release's — and lists
what it draws in `views`, one entry per drawing, under the key the module draws it by.

A garden may keep **several pages**: its handplace, one page bean for each entry of its navigation. Each is checked as
the page it is (`view check --page <bean>`), another page's terms its own and not strays on this one; and a host lists
them in the order the garden places them, each page's `be { by: self, at: "ordinal:<n>", as: order }` (its place in
the taxis: the first, the second), a page that says none after them by its id — `view_model.handplace()`, read each
time.

**The drawing module is code the view host runs**, and so is every adapter under `lib/sources/`: whoever may change
one may run code on the host, and the host runs it again on each new commit that passes `view check`. So a garden
served to more than its gardener keeps the module the gardener's — at a hub, `bin/hub.py` asks `ratify:G` for a
change to it, to the name `view.drawings` gives, and to any Python file — and the host serves a clone only the hub
writes to. Each entry `draws` a mapping (a procedure) or a bean the garden holds, and says:

- its **story**, for someone who has never touched it: `purpose`, three to five `stages` (each with the `beings` that
  do it and the technologies it `uses`, each opening its own documentation), and its `outcome`;
- the **question** it asks at each lens (`questions`);
- its **operate shape** (`archetype`, a row of the law's `view_archetypes`) and what the shape reads;
- what the page **cannot see** of it (`blind`, never omitted), and where a person may **act** (`actions`);
- where the processes and pipes of what it draws are stated (`processes`, `pipes`: a pointer each, into the being's
  own record) — a process a row of `{proc, user, role, config}`, a pipe a row of `{from, to, channel, at, config}`,
  either with a `rail` (the direction work moves), a `note`, and `state: idle` where it exists and carries nothing.

**Where the page is shown is the page's own fact**: its `located_at` — a `uri` where it is served, a path where a copy
is kept with the `host` that holds it — and `view check` refuses a page that states none. A URI is measured from no
being, so it names none: the being serving it is the one whose own `endpoints` answer at its address and port, and the
check names a URI no being here says it answers. A drawing may say its
**frame** (`views.frame`): the aspect it is laid out along — place, time, a routine, a walk, a line — so what stands where
in it is read from the facts. A drawn part may **open** a drawing of its own (`views.opens`), and a boundary may open as a
**detail** of its drawing — the region it draws at a larger scale, as a technical drawing's detail view is, the rest of
the drawing hidden until the reader goes back, and drawn at most 1.6 times the whole's scale. A region inside an opened
detail is closed within it; a line is inside a region only when both its ends are. While closed, the flows between two
regions are **one line a pair**, edge to edge and square to the sheet, arrowed each way they go and saying how many they
carry; a flow leaving a closed region leaves from its edge, with its words. The whole counts only what stands outside
its details, each such line one element: the lens holds its limit by opening, never by crowding, and the limits are
errors. The facts **propose** an operate shape
(`view_archetypes` `frame` and `reads`); a page that draws another is told so.

A drawing is read at four **lenses**, the law's `view_lenses`: orient (a story), understand (the drawing itself),
operate (the shape's vital sign), inspect (a card of each part's own facts, the wiring, the steps). `view.fields` says,
per genos, which of a being's own facts its card shows, from which lens on; `view.reference` lists the parts a reader
looks up, each with the place system whose position stands for it. The position is the being's own — its
`located_at`, its anchors, its `endpoints` — and the page chooses it, never states it.

**Who reads the page decides whether its drawings carry addresses** (`view.visibility`).

- **public**, the default: a page that may be published. Its drawings carry **no address**. The kit's `node()` takes the
  part's address and never draws it, a being's addresses are on its card for a viewer who may see them, and `view
  check` refuses a drawing whose text shows one.
- **private**: a page read only by the viewers its host signs in, such as a garden's network map.
  - At the understand lens, `node()` draws each part's address in its box: beside its name, else beside its role line,
    else on a line of its own. It is the address the page's `reference` chooses from the being's own record, and the
    drawing module passes it (`ip(being)`). `view check` names an address that fits nowhere; the part's card has it.
  - The host sends that address only to a viewer who may see the being, as it filters the cards.
  - A drawing's own text may carry addresses as well (a segment's range, an egress line, a word's definition), and every
    viewer of that drawing sees them.
  - A monitor's bundle carries each drawing whole, addresses and all, onto its Grafana pages, for every user of that
    Grafana: let it admit only people the page itself would show them to.

## The drawing module

    from view_kit import node, store, gate, flow, elbow, tag, action_btn, band, gauge, ribbon, boundary, figure, note

    def orders():
        b = [node(20, 50, 180, 48, "Customer", "places an order", cls="ext"),
             node(380, 50, 200, 48, "Oven", "bakes the order", bean="oven-a"), ...]
        return ("Orders", figure(600, 170, "".join(b), "an order, baked"), "A <b>caption</b>.", "The claim.")

    COMPOSERS = {"orders": orders}

Every kit call records what it drew: its pattern, its id (the slug of its label, unique in the drawing — pass
`eid=` to choose one), its box and the being it depicts (`bean=`). A binding and an action address an element by that
id; `view elements <view>` lists them. A node's bar is coloured by the nature of the being it depicts, or by `cls`:
`ext` (outside the garden's hands), `accent` (the one point the drawing turns on), `off` (wired, not running).
`templates/drawings.py` is a module to start from. A kit call may take `of=` — the fact the element stands for, a
bean or one entry of a bean's list (`{bean, field, key}`) — and then the element's id is the fact's key, so a binding
sits on a fact and a renamed label breaks nothing.

**Engraved, not drawn.** `view_engrave.engrave(parts, pipes, …)` lays a drawing out from the facts it draws: the parts a
being states and the pipes between them. A part stands in the band its fact names and in the column of its step along
the pipes that carry the work; a part only called (a check, a lookup, a scan) stands beside its caller; a division
(`group`) draws the wholes the parts belong to, and `regions` draws them around their parts. What no fact states is
drawn IMPLIED and listed, never guessed: the drawing shows the gap in the facts. A column is as wide as its longest
name, and a line that skips a column turns beside its target where a part stands on its row. The same facts give the
same bytes. The meaning of each pattern, for the legend, is the kit's own
(`view_kit.PATTERNS`).

## The operate shapes, and what each reads

A value a shape reads is the key of a `view_bindings` entry on the page.

| archetype | reads |
|---|---|
| reservoir | `fill`, `thresholds` (a share of the whole, and what each does), `forecast`, `also`, `parts` |
| lanes | `lanes` (each path, and the hops it must get through) |
| roster | `per_item` (a live-series), `active_over`, `top`, `parts` |
| gauges | `per_item`, `min`, `max` |
| board | `facts`, `members` (each part, the values that say its state, one fact, one line of prose it says (`says`), why an unmeasured part is not measured) |
| scoreboard | `numbers`, `list`, `parts` |
| funnel | `funnels` (each stream's stages, stops and marks), `window`, `numbers`, `rollcall` |
| race | `step_at` (0 before the first step, n at the n-th of the procedure it draws), `elapsed`, `eta`, `progress`, `deadline` (an extent) or `deadline_from`, `checkpoints`, `numbers`, `parts` |
| health-chain | nothing of its own: a tile per bound element, and a blind spot for every part nothing measures |
| table | the members of one reading (`selection`) or the rows of one series (`series`, a `{bean, field}` pointer), one line each, and its `columns` (a field path of each member, or a channel and `at`) — on a page that names no module, a table of a reading is engraved (below) |
| queue | nothing of its own: the reader's leads (`bin/leads.py`) — engraved, no module draws it |
| timeline | a reading (`selection`), its `span` (a length each side of today; six weeks absent) and its `layouts` (week, month, list) — engraved |
| flows | `nodes` — `parties` (the agreements a `selection` holds, every one absent, read by `bin/ledger.py`) or `gardens` — engraved |
| sheet | the being it draws, the facts `fields` names for its kind, and the kinds it may make (`new`) — engraved |

Any shape may add `correlate`: values on one time axis (`traces`), how far back (`span`, an extent) and how often
(`every`, a recurrence), a step value that shades every trace (`band`), and one value binned against another
(`relate`). The gate refuses a shape without what it answers with, a length written as a bare number, and a stride
on a walk with no meter.

## Pages of readings: the queue, the timeline, flows, the sheet and a table

Four shapes are **engraved from readings**, and no drawing module draws them — and a fifth, a table of a reading,
where its page names no module: a page whose drawings are all of them names no module (`drawings`), and a garden's pages of them are pages of its own, never code of its own. What each draws
is read each time it is asked, as the release's tools read it, never computed again in a page
(`lib/view_engraved.py`):

- a **queue** — what waits for the reader: `bin/leads.py`'s leads for them, grouped by what each waits on (a decision,
  a case at a step, an obligation falling due, a failure, what is expected and not so, an open session), the most urgent
  first. Each is said in the
  reader's language from what it is and what it is about — a case by its walk's own words for its step, a clause by
  its words and the day it falls due in the reader's calendar, whatever calendar it counts in — and bin/leads.py's
  English `why`, a log's sentence, is the line's title;
- a **timeline** — the members of a reading at their moments: a happening's time (its `be` at a moment, or an
  attendance at its own, `attend … at`), and a clause's due day and each occurrence of its repetition within the
  `span`, walked by `bin/stale.py`'s `occurrences`, the function that warns; a repetition of an attendance (a series'
  sessions) keeps that attendance's hour, and is named by its being, never by the statement's id.
  Week, month and list are three readings of one line; the week begins on the day the reader's region begins one
  (CLDR's `firstDay`), in the reader's calendar and digits. The WEEK draws each day as a timeline of its hours, the hours
  the week's own (from the hour its earliest begins to the hour its latest ends; 08:00 to 20:00 where nothing has a
  time), on a scale at the start of the reader's line: what takes hours a block at them, overlaps side by side; what is
  kept in view at a time (`transparency: transparent`) an outlined block in a narrow lane at the column's end; what has
  no time under the day's label; today's column the hour it is now; on a narrow screen, one day at a time. The MONTH's
  day is its width shared among what takes hours, each by its minutes, what is kept in view laid below its label;
- **flows** — who owes whom: `bin/ledger.py`'s reading (`ledger.reading`, what `--json` prints) of the agreements the
  reader may read, netted per currency across them, an arrow from the one who owes to the one owed, its head the glyph
  of `next`; or, with `nodes: gardens`, what went between this garden and the others (`take`, `propose`, `pass`),
  every garden called by a name and never its id — this garden as the one the page is read in, a garden whose bean
  says no more than its id as another garden (numbered where there are several), its id in the node's title — and
  each being that went by how the page calls it;
- a **sheet** — one being as it stands, and the one place it is changed (below);
- a **table** of a reading, on a page that names no module — its members the reader may read, one line each, every
  cell the values at its column's path as they are (a day, an amount, a being, text; a step of a walk by the walk's own
  words for it), shown by the widget of what it holds, and each line opening its being's sheet. A table of a series, or on a page that names a module, is the
  module's.

**Every direction from `axes`.** A drawing names, per axis (`inline`, `block`, `vertical`, `map`), the order of
`orientations` that runs along it — `{ inline: time }` — and the gate refuses an order on an axis its row does not run
on. Absent, the archetype's row says it (`archetypes` `axes`). The renderers ask `widgets/direction.js` where an order
runs and name every key, glyph and swipe by meaning (`earlier`, `later`, `next`).

**A sheet in its reader's words.** A page calls each fact it names what its gardener calls it (`fields` … `label`), a
key `details` keeps or a path into one among them; the sheet heads each verb's statements by that word, and names every
other law word as the reader's language does. A role that is the being itself or a link to another of its statements
is structure, kept and never shown; a statement another names is said by its words (a step by its walk's); a being by
its title — where a title is only the bean's id, by what follows it or by its summary's first sentence — and a person
whose name this host does not hold, as such, never by an id. Edit draws the facts that hold a value and those the verb
requires, the rest under «more»; a moment written and a step reached are history, shown in the reader's calendar; a new
move is a step chosen by the walk's words, from now, on the being's course.

**The sheet.** Every being drawn — a lead, an event, a node of a flow, a sheet drawing's own being — opens as a sheet:
its title and summary, and each verb the page's `fields` names for its kind, its statements in the order the bean holds
them, each with the statements that take it as their `of` beneath it (a payment with its `bear` shares and the clauses
that ask it), who knows it (its knowing act), and the default the law derives where nothing is written (a payment no
`bear` names: its payer bears it, alone, as the ledger reads it), and its tags where the page names them, each a word
of its own. What the page's `fields` names of the being's
`details` — what fits no verb yet, kept whole until one is proposed — is drawn beneath its head as it is held, key by
key, each value by the widget of what it looks like, and never edited on the sheet. Where the reader may write the
being — the gardener, or a reader a `grant … as: write` opens, its `cover` perhaps the title alone — **one Edit** turns
every fact they may write into the widget of its shape (read from the verb's row: never typed in a page), with a
remove mark on each statement and an add for each verb; **one Save** is one write; Cancel drops the draft. There is no
button per field.
A value in one of the law's forms — what a clause holds beside its words, what a payment settles — is drawn and edited
by its entries (`widgets/form.js`): its day in the reader's calendar, its repetition in their words, a choice of the
bean's own clauses, never a text of JSON to type; what the form holds that no widget draws is written back as it was.
Where a being is (`be`'s `at`) is a place (`widgets/place.js`), looked up as it is typed — one already said too, which
is no history: another is picked in its stead; on the sheet of a happening,
or of a being that holds an `attend`, and for a place held off git, the lookup is the machine's alone: where a person
will be is never asked of a place service (design §12). A place picked from a source is saved with that source, and
the write path knows it by a `read` (below). An area picked — a country, a city, a street, as its source names what it
is, or a way or a relation of the map, or a gazetteer's feature, as the law's systems cover them — where the `be` says
nothing of how it places, is placed `as: place`: an area holds many, and two bodies are not in one room only at a
point (`core/law/core.yaml: rules[room]`).
A page a `new` names opens an empty sheet of a kind, whose first Save mints the bean (`p-<8 hex>` for a person, titled
by the id; `<kind>-<8 hex>` for another) and writes it whole — the gardener's alone, since no grant names a being not
yet made.

**The one write path** (`lib/view_write.py`, `write(root, who, bean, ops, kind=None, may=None)`): a sheet's Save and a
drawing's form of a verb (`writes: [{ verb, preset }]`) both send statements — `[{op: add|change|remove, key?, verb,
roles, held?}]`, `{op: change, header: title|summary, value}`, and `{op: change, header: tags, value: [words]}`, the
tags as a set of words (none: the key taken out) — and both are written by it: each op read against its
verb's row; `may` asked for the bean, or for the part each op touches; each edit through `bin/safe.py` by its key, one
line, an expected count of 1; a held value sealed by `bin/held.py` before its statement is written; the statements added
or changed known by the writer's `say` — or, where an op says it was read from a source (`read: {from, through}`, a
place a lookup found), by the writer's `read` from it; each written statement read back and judged by the gate's own judge; then
`bin/save.py`, with ONE journal entry naming each statement added, changed or removed, and the gate judges the commit.
A refusal undoes everything — the tree, the index, every store record the write made — and each message is returned
tied to the op whose statement it names. `view serve` calls it for `/api/write` with `ops`; a host that serves a
garden's pages imports it from the release the garden runs. The entry forms of today's words (`{term, attrs}`) stay
beside it. **Several beans as one write** (`write_many(root, who, writes, may=None, what=None)`, `writes` a list of
`{bean, ops}`, or `{bean: null, kind, ref?, ops}` for a new being): each bean's ops read and opened as one bean's are,
every edit made, every bean read back and judged, then ONE save, its one journal entry naming each bean; a refusal of
any op of any bean undoes them all, and names its write and its bean. A new being's id is minted first, so another
bean's ops name it as `new:<ref>` (or `new:<ref>#<id>`, `new:<ref>/<rest>`) — a drawing's draft of several beings,
saved whole. `write` is `write_many` of one bean. **One entry of a bean's details** (`{op: change, details: <a.b…>,
value}`): rewritten where it is, else made under the nearest entry that holds it, `null` taking it out; its value one
line of text, a number or a flat mapping of those; its part `details`, for a grant's cover; what it holds is no
statement, so no `say` knows it and the journal entry names it — a line a drawn being lends, made with the being.

**Held values on a page.** A card's fact may name a verb whose statements are sealed (`held`). The host whose store
holds one — the host bean whose `roots` declare it — sends its value only to the gardener, or to a viewer a grant NAMES
it to (the statement's verb or `as` in its `cover`, or the statement in its `of`; never a grant of the whole bean:
`bin/pass.py may … held`, the law's rule since 2026-10-12), while the word it is held on (`while`) stands; every other
page says where it is kept. It is edited in the same Edit and sealed in the same Save, by whom the same bar opens it to
write; the commit keeps only the pointer. `view check` refuses a public page that would show one, and
the offline report carries none.

**A person kept off git by name** (`bin/held.py person`: an opaque `p-<8 hex>` in git, their name and contacts held on
a machine's store) is called by their name by the host whose store keeps it — the title of their sheet and of every
role that names them, and their contact on their sheet, marked as held on that machine (`view_engraved.contact_of`) —
to the gardener, and to a reader who may read them and whom a grant opens BY NAME the part of their bean that says
where they are held (`cover: { parts: [body] }`): a grant of the whole bean opens the bean, never by itself what a
host keeps of them off git. And only while the word they were kept on stands (`Held: … on <bean>#<id>`, `bin/held.py
--basis`: their agree), where one is written: once it is taken out, nobody has their name or contact, the gardener
neither. Every other reader, every other host and the page of one file have their opaque id, as the ledger does; once
they are erased from the store, so does the host that kept them.

**A run started from a page.** A drawing engraved from a reading gives elements an action may sit on (the law's
`actions`, "the drawn element … by the id its drawing gives it"): a table's `line` and a sheet's `sheet`, each its
being. Each sheet carries the actions of the drawing it was opened from that its reader may act by (`act:<tool>`, an
`enact` grant of the being), its button the action's `note`, its question its `confirm`, its inputs a form drawn by
their `type` (a day in the reader's calendar, a number in their digits, words) and named by their `note`. The host
maps the action's `tool` to a walk of the garden (`tools: { <name>: { walk: <walk> } }`: what a page may start is the
host's to say) and starts it (`Host.start`: bin/act.py `--start`, as the viewer's being, the inputs kept as the run's
own capture and given to the walk's tool at each step, bin/walktool.py `inputs`); the plan is shown, and nothing changes
until a person ratifies it (`Host.decide`: `--ratify`, `--decline`). A served page asks both through `/api/action`.

**An action's inputs, as a page asks them** (ratified 2026-10-13). Besides a table's `line` and a sheet's `sheet`, a
drawing whose sheets an action sits on gives each verb of the law as an element: each statement of it a sheet shows,
a button on its row, the statement (`<bean>#<id>`) what the action acts on. An input may be:
- **chosen** (`of`): among the members of a reading the page declares, each by its title, or among the rows of a
  scheme the garden knows (`scheme:<name>`), each `<scheme>:<code>` named in the reader's language as every code a page
  holds is (`codes`) — a row others sit beneath a heading, shown and never chosen;
- **several** (`many: "true"`): a list — a check box each, for a choice;
- **filled from the element** (`from: self`, or a path into it): never asked; the host fills it, whatever the page sent,
  and starts nothing where the element gives none;
- **left empty** (`optional: "true"`): where empty has a meaning the walk states (no note, no cost centre, today's day),
  a person may leave it so, and the walk is then given no value of that name — absent, never an empty one. Any other
  input a person gives is marked required on the sheet and asked for; never optional is one filled from the element,
  or the clock's;
- **a day** (`type: position`), read in the reader's calendar and digits; **a file** (`type: file`), chosen on the
  reader's machine and carried to the host, which keeps it off git under its SHA-256 (`<git dir>/daftar-inputs/`,
  readable by its owner alone, at most `file_bound` bytes, 16 MiB unless the host sets it) and gives the run that
  SHA-256; the walk's tool reads the file by it (bin/walktool.py `file`).
The host holds each value to what the page offered this viewer: a choice not offered, a heading, a row of another verb
or one the bean has not, a file over its bound, each refused before anything starts. An input given several times is
a list at the terminal too (bin/act.py `--input name=a --input name=b`, or `--list name` for a list of one, as the host
passes every `many`), and `W.inputs()` gives it as one.

**A code by its name.** A value a page holds as `<scheme>:<code>`, of a scheme the garden knows (the law's, or its own
`schemes`) — an account a payment is booked to, a code a being is classified by — is drawn by its name in the scheme's
own table, read by the one reader (`bin/knowledge.py`): its label in the reader's language where the table carries one
(a `labels` registry, a `name_<lang>` column), else its name; the code itself stays beside it, in its title
(`view_engraved.codes_of`, the page's `codes`).

**A record held off git, written from a page.** What a being points to off git — a person's contact from its body, a
record of `details` (`details.<label>: { held }`) — is read by `bin/held.py records`, and a page names a record's fields
as a path into a key `details` keeps, read under the record's own key where it is kept (`intake.level`, as
`held.py unsealed` reads one for a reading). The sheet sends each to whom the held bar opens it, and offers in Edit
each the reader may write, with one the page names that the being has none of, and a person's contact where they have
none. A Save sends `{op: held, key, entry}`: the one write path writes a new record in the store of the host that keeps
it, swaps the bean's pointer for it (a new contact a line of the body, a new record a label of `details`), journals
`- held: <bean> <key|details.<label>> added`, and takes the old record out once it is saved. A field given empty is
taken out; a record is never emptied (it is erased for its subject); one another host keeps is written there.

**A table of a chart's codes.** A `table` drawing that names a `chart` (a scheme naming the accounting profile's form
`chart`) lists that chart's codes in its order, an account a line, for the books of the being it draws (`of:
[<entity>]`), as the profile's asset reads them (`view_engraved.chart_table`, the asset's `lib/books_read.py`). Each
column reads a figure of the account — `code`, `name`, `element`, `opening` (before the drawing's `span`), `debit`,
`credit`, `balance` (in its element's sense) — per currency, with the totals beneath, and an account that posts opens its
ledger below the table, each line with its running balance. Its columns run along the reader's line as the page lists
them, so a page listing debit before credit has a right-to-left reader read the debit at the right; each account is drawn
by its name in the reader's language (the chart's `name_<lang>`, or its `labels`), its code beside it. Only a reader who
may read the being is drawn its books, and a ledger's line names the bean it rests on only where that reader may read it.
A table lists a reading's members, a series' positions or a chart's codes: one of them.

**Where they are drawn.** The renderers — `lib/view_engraved.js`, `view_queue.js`, `view_timeline.js`,
`view_flows.js`, `view_sheet.js` — are classic scripts, as `widgets/direction.js` is, built only through `safe.js`
(`h```, `mount`; a position a page computes is a data attribute `mount` sets, never a style attribute) with every value
through its widget; a host that serves files loads them, and the widgets as the modules they are
(`window.daftarWidgets`). The page of one file — the report and `view serve`'s page — carries the widgets written into
one classic script (`lib/view_widgets.py`) with the renderers, `view_report.ENGRAVED_SCRIPT`, one of the page's own
scripts (`SCRIPTS`, below: allowed by its hash, as every other), and `lib/view_engraved.css` in the page's style.
`view report --lang <tag>` draws the page in a reader's language, its direction CLDR's for the language's script, and
the law's words on it — a verb, a role, a qualifier, a kind, a header key, a form's attribute — as the names layer names
them in that language (`seed/names/<lang>.tsv`, `view_engraved.names`); a word no table of the language names is shown as
the law writes it, and no language stands in for another. A host serving a page does the same for its reader
(`view_engraved.scoped`, the reader's `lang`).
`test/view_handplace.py` holds the readings to the tools' own, the write path to one commit, and the pages in Chromium —
the served one under its policy, a sheet's Save from it; `test/bidi.py` reads them as they land on the screen, right to
left and left to right.

## Live values, and the monitors they come from

A **binding** (`view_bindings`) sits on one element of one drawing and is one of three kinds: `live-state` (whether
a being answers, as its monitor reaches it), `live-value` (one number) or `live-series` (many, each an item). Its unit
is a row of the law's `units` — a unit the law does not have is a row the garden adds to `units` in VOCAB.md — and its
`warn` and `crit` are counts in that unit. How it is computed is one `query` entry per technology, in that
technology's own language.

The page's **monitors** (`view_monitors`) are beings the garden holds. What a monitor watches is its own `reaches` and
each target's own `endpoints`; which technology it runs is its own `knowledge` (`uses`). The asset reads it through
the **adapter** for that technology: `lib/sources/<code>.py`, named by a code of the technology catalogue. The first
adapter reads Prometheus; `http` reads one JSON document at JSON Pointers (a device's own API, a runner's status
file); another technology is read by an adapter beside it, and a binding may give a query for each. What only one technology needs sits where the monitor's `settings` pointer points, read by its adapter as the
adapter's own docstring says. A name a probe reaches is resolved, for the probe alone, to where the being that serves
it stands on the LAN — its own `be … as: location` at an address of RFC 1918 or RFC 4193, else the being's it lives
in: a name the monitor's own machine serves, at its own address, and one another being serves where a prefix either
location states holds both; `view check` names each it leaves to the world's resolution. So a site with no hairpin
probes its own public names from inside (the Prometheus adapter writes it as the blackbox service's `extra_hosts`).

An adapter is a module with `TECHNOLOGY` (its catalogue code) and these functions: `describe(binding)` (the query that
computes a shown number: its path), `check_binding(binding)` and `check_monitor(monitor)` (what it cannot read),
`selector(scope)` (a viewer's scope in its own language), `values(url, binds, selector)` and
`history(url, binds, selector, hours, step, now)` (what the served page shows), `alerts(settings, beings, binds)`,
and, where it deploys anything, `bundle(monitor, views, out)`.

A monitor is read within one deadline for its whole answer (5 s; one poll of a Prometheus, 10 s in all), up to 4 MiB,
and where it was asked: an answer that sends the host elsewhere is not followed (`lib/view_fetch.py`). A value a monitor
gives that is no finite number — Prometheus's `NaN` for a ratio of 0/0, `+Inf`, `-Inf` — is sent to the page as the word
JavaScript reads it back by (`"NaN"`, `"Infinity"`, `"-Infinity"`), apart from `null`, a value nobody gave: the page shows
`NaN`, `∞` or `−∞` where the value stands, and `—` for none; a NaN counts as no data, `+Inf` is past every threshold
and `-Inf` below them, and neither is drawn in a line of history.

## The sheet

Every drawing is a **sheet**, as a technical drawing is. Its **title block** is made of facts the ledger holds — the page,
the drawing, the lens it is read at, the garden and its release, the commit it is drawn from and its day, who stated the
page, where it is shown, and which sheet of how many — so nothing in it is typed for the page. Its pens are by what they
draw: a part's contour, a flow, a boundary's thin line. A part whose record the last commit changed is drawn inside a
**revision cloud**. The colours are the garden's own (`view.palette`, `file:<path>`: `{ modes: { day, night, print:
{ <token>: <hex colour> } } }`), and the grammar is every garden's.

## The board: a cursor kept while the aspect turns

The archetype `cursor` is a board: one being or several, the cursor, kept still while the aspect around it turns. Its
aspects are the law's (`aspects`: the verb or grouping each follows, the role the cursor fills, the order it is laid out
by), of the core and of the profiles the garden takes; `lib/view_board.py` reads each through the cursor over the
garden's beans and every store its host keeps (`details.stores` on the host's bean), in one snapshot of each store a
question, and answers groups of neighbours, each before or after the cursor along its order and on the side of one being
of the cursor or shared between several. What a volume or a folder holds, and what several hold in common by the folders
it sits in; what carries a content, a folder or a volume, and what a disk is part of; where a content is held and where
it was copied, and when and from where; the place it was backed up in, with that place's other members by the volume
each came from; the run of names it is one of (bin/group.py); the dataset a folder's tree is, and every folder holding
the same tree, and its keepings by risk (the storage asset, where the garden takes the storage profile). An aspect the
reading does not draw yet is listed as not drawn, and answers no groups.

daftard draws the board as its page `/board?g=<garden>`, three.js beneath the beings, and asks these questions of the
garden's own release through its worker. `view.py board …` prints the same answers. The board reads: a saved board, a
page bean whose drawing is this archetype, is written by the sheet's one Save, which this reading does not offer.

## Surfaces, and what every one must do

Where a page meets a reader is a **surface**, named — as a source adapter is — by the code of the technology catalogue it
speaks: `surfaces/html.py`, the page as one file, offline (`view report`); `surfaces/python.py`, the page served by
daftar's own host (`view serve`); `surfaces/django.py`, one drawing as a fragment a framework's own view renders
beside its pages. Each says whether it works offline (`OFFLINE`) and renders what it is given — the page already scoped
to its viewer. The requirements a surface passes before daftar says it speaks it (`seed/knowledge/technology-daftar.tsv`)
are one suite, in `test/view.py`: every drawn element carried by the id of the fact it stands for, no address added
beyond what the scoped page held, and its row in the catalogue naming it. The reference tab shows the page's own chain to
the eye, engraved from its record: where it is shown, what holds it there, and what that runs on.

## Commands

    python3 assets/view/bin/view.py check                       # the page against the law and its drawings
    python3 assets/view/bin/view.py elements <view>             # a drawing's elements
    python3 assets/view/bin/view.py report --out map/page.html [--lang fa]  # the offline page, with the author mode
    python3 assets/view/bin/view.py import view-selection.json  # the author mode's selection, written and journalled
    python3 assets/view/bin/view.py bundle --out <dir>          # a monitor's deployment, written by its adapter
    python3 assets/view/bin/view.py serve-init --config <file> --user <name> [--bean <person>] [--orgs "*"|org-a] [--shared] [--no-actions]
    python3 assets/view/bin/view.py serve --config <file>       # the served page and the action executor
    python3 assets/view/bin/view.py render <view> --out <dir> [--member <bean>] [--keep --who <who>]
    python3 assets/view/bin/view.py ics <view> --out <file.ics> --config <file> [--user <name>]
    python3 assets/view/bin/view.py run-scheduled --config <file> [--at <day>]   # what a host's daily timer calls
    python3 assets/view/bin/view.py board aspects | lens <aspect> <id>… | being <id> | find <text> <id>…   # the board

`check` refuses what the gate cannot: a page term written on a bean that does not carry `view`, a binding on an
element the drawing does not have, an action on an element that is not a button, `processes` without `pipes`, a race
that draws a procedure which branches, a drawing that shows an address on a public page, a value no monitor of the page can compute, a
monitor whose technology no adapter here reads. It warns where a lens holds more than its row allows, and where a
monitor reaches a being it cannot probe.

## Tables, forms, documents and calendars

A drawing may give more than a picture, each declared on its `views` entry and judged by the gate:

- `writes`: an entry form of a verb of the law (`{ verb, preset }`), derived from the verb's row and written by the one
  write path a sheet's Save takes (*Pages of readings*, above); or, in today's words, an entry form per term, its
  `attrs` among the law's attributes of that term. The served page writes it as the viewer's being, through
  bin/save.py; the gate judges it, and a refused save is undone and its message shown. The offline report shows no
  form.
- a `table`'s lines as CSV: beside the report (`report` writes `<stem>.<view>.csv`), and from the host (`/api/csv`).
- `renders`: a template of the garden (`file:<path>`, each `{{ path }}` a field path of the member) rendered per member
  of a reading (`selection`; absent, the being drawn) by `render`; `--keep` keeps each as a `document` bean named by its content_hash, saved through save.
- `feed`: a reading whose members' `timing` (and clauses' `due`) are one calendar, with a `notice` before each; `ics`
  writes it for a viewer of the host, as the flow law's `served` pass, audited, and refused where a member's title and
  moment are not granted that viewer.
- an action with `every` (a recurrence) runs on its schedule as the being `answered_by` names, asked like a press.

## The served page, closed by default

`serve` reads the host's own configuration (`templates/serve.json` shows its shape) for who may sign in, and the
LEDGER for what each may see and do: each viewer is a being of the garden (`bean`), and one function answers every
question, `view_serve.Host.may(user, bean, act, positions, write)`, by asking bin/pass.py `may` of the grants the
ledger holds. The documentation the page sends, a table's lines, the values it reads, every action and every write
pass through it; where only a part of a bean is granted (`positions`), only that part is sent.

- The host's configuration is a ceiling under the law, never a key. A viewer's `orgs` name the organisations they may
  see, or `"*"` for every one, leaving the ledger alone to decide.
- A being's organisation is read from its record: the bean of genos `org` that owns it in law, or, for a being owned
  `via` another, that other's. A being no organisation can be derived for is under the ceiling of a viewer scoped to
  organisations only through `"shared": true` (every such being) or `"beans": [<id>, …]` (those by name).
- A viewer acts or writes only with `"actions": true`, where a grant opens it (`act:<tool>`, `write`), with a tool the
  host's `tools` names. A tool the host has not enabled runs as a dry run. Every attempt is written to the host's audit
  log, with the answer that decided it.
- `monitors` gives each monitor's address (`{"<being>": {"url": …}}`); `history`, where a history page exists, the
  base its links open.
- A page names only the beings its viewer may see, whole or in part: a part of a drawing that depicts another is drawn
  as the drawing draws it, without saying which being it is, and the values, actions, steps and story parts that name
  one are not sent.

The server reads the ledger again when its head moves, and starts itself again on a new head or a new release only
once `check` passes on it — and never when the drawing module the page names, or the release's assets, changed since it
was started: code runs only when a person starts `view serve` again (security audit 2026-10-10, 3.4).

**Where it listens, and to whom it answers.** The page listens on the loopback: `listen`, `127.0.0.1:8780` by default
(`localhost`, `::1` and the rest of `127.0.0.0/8` are the loopback too). An address beyond it is refused, and nothing
is bound, unless the configuration says `"listen_beyond_loopback": true` — the page carries passwords and sessions,
and over plain HTTP they cross the network in clear. To serve it beyond its machine, keep it on the loopback and put a
proxy that speaks TLS in front of it, which passes `X-Forwarded-Proto: https` (the session's cookie is then `Secure`;
`"secure_cookie": true` says so where no proxy does) and `X-Forwarded-For`, and name that proxy's own addresses in
`"trusted_proxies": ["127.0.0.1", "::1"]`: from those peers alone, the client counted at sign-in is the rightmost address
of `X-Forwarded-For` that is no trusted proxy; with none named (the default), the header is ignored from everyone and
each connection counts as the address it comes from. The page answers only to its own names — its
address, the loopback's, and the names `"hosts": [...]` lists, such as the name the proxy passes on as the `Host` — and
refuses any other (421), so a stranger's name made to resolve to the host (DNS rebinding) opens nothing. Listening on
every interface (`0.0.0.0` or `::`, chosen as above), it has no one address of its own: `hosts` then lists each address
and name it is reached by. `serve` refuses
a configuration others may read (it holds the session key and the password hashes): `serve-init` writes it 0600.

**Signing in.** A session is signed over the viewer's stored password as well, so a password changed ends every session
begun before it; signing out is the page's own button, a POST with its CSRF token; and a sign-in is taken only from
the page's own origin (a form another site posts to `/login`, which would sign the browser in as a name of that site's
choosing, is refused). Failures are counted per address and
name, and per address: five for one name from one address, or twenty from one address for any names, and that address
waits a quarter of an hour. Past thirty failures for one name from anywhere, a stranger is refused even with the right
password — but a browser the viewer has signed in with before (the `view_known` cookie, signed over their password) is
asked the password still, and waits only after five failures of its own: no stranger locks out a viewer — even where
every connection comes through one address (a proxy not named in `trusted_proxies`, a tunnel), when strangers can hold
that address.

**What runs on the page.** Every answer carries a Content-Security-Policy: nothing loads by default, the page's own
scripts run by their hashes — the ones the asset declares in `view_report.SCRIPTS`, never a script a page happens to
hold — and its calls go to itself alone. A script the page needs is added to `SCRIPTS`; what a page knows travels as
JSON in a `<script type="application/json">`, which nothing runs. Every word the page shows is escaped, a unit too, and
a link goes only to an `http:` or `https:` address.

## The widgets: what shows a value, and takes one in

`lib/widgets/` is the toolbox of the values tree (`core/law/values.yaml`): one widget per value, each answering to
its row (`implements`), each showing a value exactly, isolated, escaped, in the reader's own digits, separators and
calendar, and taking in what a person types as the value's written form, or refusing it with a sentence. It is this
asset's, since a page is how a garden's values are shown (a garden that serves no page shows none); a host serves the
copy of the release the garden runs, so a value is shown by the law the garden keeps.

| file | value (`values.yaml`) | shows · takes in |
|---|---|---|
| `lib/widgets/number.js` | number, count, fraction | exact (BigInt, never a float): `-1950`, `260.50`, `9650/3` shown as a mixed fraction |
| `lib/widgets/money.js` | money | the number at the currency's places; an uneven amount shown as the fraction it is, and said |
| `lib/widgets/moment.js` | day, time-of-day | the reader's calendar (any CLDR has); a day typed there searched in that calendar's data and checked back |
| `lib/widgets/text.js` | text | isolated, direction from its language or its own first letter; bidi controls revealed on request |
| `lib/widgets/name.js` | name | left to right, as its namespace writes it |
| `lib/widgets/choice.js` | choice, choices, code | a row by its label, taken by its key |
| `lib/widgets/being.js` | being | a bean by its title, reached by its id |
| `lib/widgets/exact.js` | number | sums of written amounts as fractions of two integers |
| `lib/widgets/recurrence.js` | recurrence | a repetition said in the reader's words, calendar and digits — each week on Tuesday and Thursday, ninety minutes each time — and edited by its parts: the cell it repeats in, the places in it (a week's days as the reader's region begins a week), where it starts, how many times, how long each lasts; the time systems and the units of a length of time are the law's, sent by the host |
| `lib/widgets/place.js` | place | where something is, taken in through a place lookup: suggestions as typed, each its own words and where it is — the garden's own places first (carried with a served page, `places`, only those its reader may read), then the host's (`state.places.here`), then a place service beyond the machine (`state.places.far`), never for a field the host seals; the reader's position only when they press its button. A pick lands as the being it is, or as `EPSG:4326;<lat>,<lon>` with its element (`osm:way/42`, `geonames:112931`) and the source it was read from, and whether it is an area; a coordinate is shown in the reader's digits with the accuracy the law states for its system (WGS 84, ±2 m) |
| `lib/widgets/form.js` | a form's value | what a clause holds beside its words (`clause`), what a payment settles (`settlement`): drawn by its entries, each attribute by the widget that implements its value, as the host resolves it from the law (`view_engraved.form_def`); what it cannot draw is kept as written |
| `lib/widgets/safe.js` | — | `h```: the one way HTML is built; `mount`: the one door into a page |
| `lib/widgets/locale.js` | — | the reader's digits, separators, calendar, direction and words, all CLDR's through `Intl` |
| `lib/widgets/settings.js` | — | what the garden's host sends with a page: its language, calendar, zone, each currency's places; the reader's own tag, zone, date style and currency naming |
| `lib/widgets/prefs.js` | — | a reader's own way of reading, chosen in a panel with a sample of each choice; the tag composed and read by `Intl.Locale` |
| `lib/widgets/direction.js` | — | where each order runs on the page, from the law's `orientations` (`core/law/profiles.yaml`): a sayable's next, later and flow follow the reader's script; a body's up, north and more never turn. Keys, glyphs and swipes are named by meaning (`command`, `glyph`, `bind`, `swipe`); a classic script, so the view's page, daftard's pages and the site load the one file |
| `lib/widgets/widgets.css`, `lib/widgets/Vazirmatn.woff2` | — | the widgets' style; Vazirmatn (SIL OFL 1.1), for the Arabic script and the Latin |

**No sibling is privileged.** No widget keeps a table of digits, separators, month names or a language's words:
each is the runtime's CLDR data, read through `Intl` for the reader's language, so Persian is shown in Persian digits
in the Persian calendar because CLDR says so for `fa`, and Turkish with `.` grouping for `tr`. Nothing is assumed
where nothing is given: no language, calendar or zone stands in for a missing one. The widgets' own sentences are
the one table (`locale.js`, `SAID`): English, the law's language, and every language a sentence has been written in.
The law's own words are not the widgets': a page carries them for its reader (`names`), read from the names layer,
and a renderer shows one through `t.name(group, word)`.

**Each reader's own way of reading.** A reader sets their language as one BCP 47 tag whose Unicode keys (UTS #35) say
their calendar (`ca`), digits (`nu`), hour cycle (`hc`), first day of the week (`fw`) and the zone moments are shown in
(`tz`) — `fa-u-ca-persian-nu-arabext-hc-h23-fw-sat` — and beside it how a day is written (`date`: short, medium, long,
full) and how a currency is named (`currency`: symbol, narrowSymbol, code, name). Unset is the language's own, as CLDR
says it. The host keeps them with the reader's account (`view serve`'s users; daftard's record of the person) — on that
machine, for every browser they sign in from, never in the garden and never in a commit: a way of reading is no fact of
the garden. The page reads the tag with `Intl.Locale`; the host reads it by RFC 5646's grammar and CLDR's own types
(`lib/view_prefs.py`, `seed/knowledge/cldr-bcp47.tsv`) and refuses a bad one with a sentence. The panel
(`widgets/prefs.js`) is reached from the page's own bar, in the reader's language, a sample day, time, amount and number
showing each choice; a Save draws the page again in place, and a day the reader types is read in the calendar and
digits they chose.

**A way of reading, kept or carried as a bean.** The host's own file stays its source, and a bean of it is a file a
person keeps or carries to another machine: a `document` whose `draw` of the reader holds the view profile's form
`reader_preferences` (`locale`, a `locale_tag`; `date`, a row of `date_styles`; `currency`, a row of
`currency_displays`; and `garden`, the garden's id where a host keeps them garden by garden). `lib/view_prefs.py
export --config <host file> --user <account> [--garden <root>] [--out <bean>]` writes it; `import <bean> --config <host
file> [--user <account>]` reads it back into the account whose bean is its reader — that account's three keys made what
the bean says, nothing else of the file touched, nothing of it printed. Both ways lose nothing: preferences → bean →
preferences, and bean → preferences → bean, are each the same. A garden holds such a bean only where a person puts it
there, and its gate judges the form then (test/view_prefs_bean.py).

**Exact on the wire.** A number travels as its written form, or as the exact fraction `n/d` when it was read rather
than written, never as a JSON float; a widget never rounds a value it takes in.

**What a widget reads comes from the law, sent by the host:** a currency's places (the currencies table), a calendar
(the reader's or the garden's), a unit's name. Configure with `settings.js` `configure({garden: {lang, calendar, zone,
gardener}, asOf, currencies, crs})` — `crs` the law's reference systems and how well each is known, for a place.

**Every bidi control is an escape in this source**, never the character itself (Trojan Source, CVE-2021-42574):
`test/core_law.py` refuses a file that holds one.

Tested by `test/widgets.py` (`node test/widgets.test.mjs`): English, Turkish, German, Persian, Sorani and Hebrew
readers, and ten calendars, each day taken back to the same written day.
