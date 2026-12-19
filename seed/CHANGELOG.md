# daftar — the law's changelog

The journal of `seed/std-vocab.md`: what each version of the law changed, and why. It was kept at the foot of the law
file until 23.1, which moved it here, because a record of what was is journal, not law. The entries from 1.0 to 16.2
run oldest first and those from 17.0 newest first, as they were written; a new version goes above the newest.

- **1.0** (2026-07-31) — initial standard: `ip, hostname, fqdn, mac, serial, wg_pubkey, emp_id, id, ref, shell-log` with anchor/merge facets. Seeded from the project's v0.x design + 3 review rounds.
- **NOTE ON THE GAP.** This changelog jumps 1.0 → 6.0 and the four releases between them are missing.
  They were never written down here, and this file's own prose claims "this file's version history is its
  changelog below" — so the claim has been false since 2.0. Not backfilled from memory: git holds the real
  history and inventing entries from a diff would put a reconstruction where a record belongs. Recorded as
  a gap so the next reader knows it is one.
- **6.0** (2026-08-07, human-ratified rule-change) — **the network stack becomes data.** Two registries
  (`address_systems`: ipv4/ipv6 as SEPARATE systems, the call `anchor_systems` already made for
  filesystems; `net_protocols`: 14 rows). A fourth aspect, `confidentiality`, and the first ONE-DIMENSIONAL
  figure — `poles` always allowed it and nothing had exercised it. A `network` profile carrying
  `endpoints`, `links`, `reaches` and `treatments`, the last `required_on_kinds: [router]`. MAJOR rather
  than minor because that requirement retroactively re-classifies an existing bean, which is the stated
  criterion. Withdrew two Tier-0 vacancies the same day — `aspect:capability = permitted` and
  `aspect:necessity = necessary` — both predictions the new terms made come true within the hour.
- **7.0** (2026-08-07, human-ratified rule-change) — **kind stops carrying what a being DOES.** `router`
  and `vps` retired into a widened `host`: the first was a ROLE (the corpus already held a server's five roles
  as data while a router's one was a kind), the second was TENANCY (`owned_by.legal.external` and
  `provides_habitat` already said it, and the registry had flagged itself since P3). New registries
  `roles`, `operating_systems` and `storage_formats`; new terms `role`, `roles`, `os`, `storage_format`,
  `volumes`, and `beanger`. `roots.system` is now held by `entry_must_match` to the grammar its host's
  `os` declares. GATE CHANGE: `required_on_<axis>` reads a MULTI-VALUED axis — scalar, list of scalars, or
  list of entries — which is what let `treatments` move from `required_on_kinds: [router]` to
  `required_on_roles: [router]` without losing the guarantee. The gate's behaviour on every other corpus was unchanged.

- **8.0** (2026-09-17, human-ratified rule-change) — **a list's members are matched by a declared identity,
  never by accident.** `merge.order` for a `list_of_entries` term is `by-<field>[+<field>...]`, and a field
  may carry a trailing `?` meaning its ABSENCE is part of the identity. Three terms had declared `by-key`
  over entries that have no `key` field, so `bin/dmmerge.py` silently keyed each member by its whole
  content: the same role with a different `why` merged into TWO roles, with nothing said. Now: `roles`
  by-role; `treatments` by-kind+what; `endpoints` by-protocol+system+at+port? (protocol+system+at alone
  was measured NOT unique — 11 entries on three beans differ only by port — and
  an sftp endpoint, riding ssh, has no port of its own); `located_at` by-system+at? (an `unknown` position
  has no `at`, and by-at alone collided two unknowns in different systems); `consumes`
  by-bean?+mapping?+field? (an entry IS a ref, and the ref is its identity). MAJOR because merge outcomes
  change for beans that already passed. GATE CHANGE: the vocabulary is refused if a list term's identity
  names a field that is not required on every entry (unmarked) or not declared at all (`?`), and the
  merge refuses an entry missing an unmarked identity field instead of keying it by its content.

- **8.1** (2026-09-17, human-ratified rule-change) — **three predictions came true and are withdrawn.**
  Tier-0 vacancies `os.values = windows` `code_paths.scan_policy = skim` and `unit.values = minute`, each occupied by real beans. Checked
  against a real estate, not a fixture, before withdrawing. MINOR: a Tier-0 vacancy is advisory and no bean is re-classified. Deliberately
  NOT withdrawn: `analysis_cache.policy = skim` (no analysis reads structure only yet), `storage_format.values
  = ntfs` (no volume records it).

- **8.2** (2026-09-17, human-ratified rule-change) — **a garden can add, and the `domain` profile exists.** A
  cold-start drill found two things a new garden could not do without fighting the law. (1) To allow ONE value
  Tier-0 lacks, a garden had to copy a whole registry into VOCAB.md and declare a vacancy for every row it
  copied: now `schema: { values_add: [...] }` in a `local_terms` overlay appends to the enum, and
  `registry_additions: { <registry>: [rows] }` appends rows, and the garden accounts only for what it added.
  (2) A domain had no standard place for its registrar and expiry: `registration` is promoted from one
  garden's local vocabulary into a new opt-in `domain` profile, required on `kind: domain` for gardens that opt
  in. MINOR: both are additive, and no bean in a garden that does not opt in is re-classified.

- **9.0** (2026-09-17, human-ratified rule-change) — **a second cold-start drill, and what it found.** MAJOR, for
  one reason: `serial` now declares `compare_form: upper-trim`, so establishing serials that differ only by case
  or whitespace are ONE object — a garden holding `SYN-0042` and `syn-0042` as two machines, which passed before,
  is now refused. A stored serial not already in that form warns. Additive in the same release: the
  `operating_systems` registry and the `os` enum gain `linux`, `debian`, `ubuntu`, `rhel`, `fedora`, `arch`,
  `alpine`, `freebsd` and `macos` (until now the list held exactly the four systems of the garden it grew in),
  and the `pppoe` row loses a `transport: tcp` / port 1723 copied from `pptp`. A garden that added one of the new
  OS values locally with `values_add` is told to remove its copy.

- **9.1** (2026-09-19, proposed rule-change) — **knowledge as universal anchors: the `knowledge` profile.**
  Published classifications become shared codes every garden uses: ISCED-F 2013 fields of knowledge (UNESCO) and
  ISCO-08 occupations (ILO), each kept WHOLE in `seed/knowledge/` with their codes and English titles, plus a curated
  `technology` catalogue whose every row links the project's own official documentation, and an ISCO→ISCED
  crosswalk derived from a garden that classified hundreds of roles and skills by hand. Three generic gate
  additions: `registry_files` (a registry kept in a data file, never read as empty when missing),
  `value_in_registry` (an anchor must be a code of its scheme), and `registry_from` (an entry's code is checked
  against the scheme the entry names). An opt-in profile: a garden that does not extend `knowledge` inherits
  nothing. MINOR: additive; no bean anywhere is re-classified.

- **9.2** (2026-09-19, human-ratified rule-change, "T0") — **sequence: the second figure.** Until now every
  aspect was an opposition and `figure:` was free text (`square-of-opposition`, even on a one-axis aspect). A
  `figures` registry now owns that enum: `opposition`, named for what it is rather than for one dimension of it,
  since a square is its two-axis case and a cube its three-axis case; and a second figure, `sequence`: positions related by neighbourhood along direction lines, declared
  ONLY by five stated restrictions (`lines`, `metered`, `order`, `acyclic`, `ends`) plus its `domain`. Three
  aspects take it: `time` (one metered line, order PARTIAL, so positions whose resolutions overlap are
  unordered), `place` (semi-defined; civil time resolves through it), and `walk`, which re-reads the `dag`
  rule: a term with `dag: true` is a position on `walk`, and the gate refuses a cycle because `walk` declares
  `acyclic: true`, not because code names the key. An EXTENT (a duration, on time) is a bounded region of an
  ordered sequence's domain; an opposition has none, and says so. MINOR by effect: the re-reading of `dag` changes no
  verdict (proved by running both gates over a real garden and 47 mutations of it); the one new requirement is
  that an aspect's `figure` names a declared figure, which refuses only a GARDEN-LOCAL aspect with an undeclared
  figure, and no garden is known to declare a local aspect.

- **9.3** (2026-09-20, human-ratified rule-change, "T2") — **the merge orders positions in time.** `leaf_orders`
  gains `instant`, which applies to every value that is a position in `gregorian-civil`'s one form, whatever
  its key is called (a leaf order may now name a `system` instead of key names). A reading is absorbed by a
  finer one it contains; readings that do not nest stay a conflict, because `time` declares its order partial.
  MINOR: two gardens that recorded one moment at different resolutions now converge where they conflicted.

- **10.0** (2026-09-20, human-ratified rule-change, "T3") — **time in the record itself.** MAJOR, for one
  reason: a journal entry a commit ADDS must be headed with a position in gregorian-civil's one form, to at least
  the minute, with its offset (`## 2026-09-20 00:15+03:00 · who · what`), per the new `journal` block. A garden
  whose writers head entries with a date alone, or with `+0300`, has its next commit refused until they write the
  form; the entries already written are never checked. Additive in the same release: a `value_types` registry
  moves the gate's type patterns into the law, and declares `iso_date` as the calendar at unit DAY, so every
  existing date is a position whose time of day is unknown, with no data changed. `dmupgrade` heads its journal
  entry in the new form.

- **10.1** (2026-09-20, human-ratified rule-change, "T4") — **routines are sequences.** A `routine` aspect on
  the sequence figure (open lines, because branches add lines; NOT acyclic, because a routine may loop), and
  `steps` gains `on_sequence: routine`: its value is either prose lines, read in list order as before, or step
  entries `{id, do, next: [{to, when?}], note?}`. A step's `next` is a CLOSED neighbourhood, these branches and no
  others, so the gate refuses a branch that points nowhere, a step nothing reaches, a branch without its
  condition, and a routine that never ends. MINOR: prose steps stay legal, so no existing mapping changes.

- **11.0** (2026-09-20, human-ratified rule-change, "place P3") — **place, where time already went.** MAJOR, for
  one reason: `analysis_cache.staleness_key` must now be a position in the git object graph (`<repo>@<sha>`) or
  `manual:<why>`. `git-head:<sha>` was resolved against whatever tree the READER had checked out, so one
  analysis had one verdict per machine; a garden carrying the old spelling has its next commit refused until it
  restates them. Additive in the same release: a `network-segment` anchor system, because a segment is WHERE A
  BEING IS ATTACHED (a place) as against where it answers (an address); `entry_pattern` and `entry_soft_pattern`
  in the schema language; and `code_paths.path` / `covers_paths` WARN while they carry a bare absolute path,
  which names no host — in the estate this grew in, 13 such paths exist on two machines as two different trees.
  The error for those follows in a later release, once a corpus has been migrated onto `root:` positions.

- **11.3** (2026-09-20, proposed rule-change) — **the rank the merge kept to itself, and a schema language that
  describes itself.** `provenance_src` declares `merge.order: "generated-by-tool<inferred<observed<asserted-by-human"`.
  MODEL.md and MERGE.md have always stated the guard; the order that implements it was a constant in
  `bin/dmmerge.py`, which now reads the declaration the way it reads `anchor_authority`'s and refuses to merge
  without one. No merge outcome changes: the declared order is the one the constant held. And `schema_language`
  declares four constructs the gate has interpreted for months and the language never mentioned — `path`,
  `alt_form`, `attr_types`, `canonical_note`; the gate now WARNS when a term's `schema:` uses a key the language
  does not declare, because an unknown construct is a rule that silently enforces nothing (a typo in
  `entry_required_attrs` has always passed). A warning and not an error, so this stays MINOR: no bean and no
  vocabulary that passed before is refused.

- **12.0** (2026-09-20, proposed rule-change) — **structure before prose, and a rank that says why.** MAJOR, for
  two reasons. (1) AN ENTRY HOLDS ONLY THE ATTRIBUTES ITS TERM DECLARES. Top-level keys have been closed since
  2026-09-17; one level down, one garden of 143 documents held forty attributes no term knew — sentences promoted
  to field names (`what_this_does_NOT_establish:`) so that prose would look like data. They are refused now, and
  prose goes in the attribute a term declares for it: `note` is declared on `code_paths`, `registration`, `refs`,
  `owned_by`, `responsibility`, `timing`, `roots` and `capture`. Declared because beans legitimately carried them:
  `capabilities.feasibility_why`, `risks.resolution` / `resolved`, `capture.supersedes`, `refs.path`,
  `git_host.repo`, `since` on the two ownership arcs. `provenance` is allowed on ANY entry, because MODEL.md has
  always said a fact may carry its own. A term that declares no attribute (`owns`, `details`, `attributes`) stays a
  free container, by declaration. (2) A SCHEMA KEY THE LANGUAGE DOES NOT DECLARE IS AN ERROR (a warning at 11.3).
  Also: `provenance_src` states what each src MEANS and why it ranks where it does, and `generated-by-tool`
  BORROWS its standing — it ranks as the weakest src in its `provenance.from`, and at the bottom only when it
  names none; the label is never rewritten. And a fourth vacancy reason, `universal`, for a position declared
  because the mechanism is general rather than because this garden expects an occupant.

- **13.0** (2026-09-20, proposed rule-change) — **the law keyed by attribute.** MAJOR: the SPELLING of a term's
  schema changes, and the old spelling is refused. Until now one attribute's law was scattered across as many
  constructs as it had properties — `entry_required_attrs`, `entry_values`, `entry_types`, `entry_in_registry`,
  `on_aspect`, `pointer_fields`… each a map keyed by attribute — and stated a second time, for people, in the
  term's `entry_attrs:`; the two copies are on record as having drifted twice. Now it is stated once:
  `schema.attrs.<name>: { required, in, meaning }`. EVERY ATTRIBUTE IS A POSITION IN EXACTLY ONE DOMAIN —
  measured over every term before the spelling was chosen: none carried two — so `in:` is one thing
  (`schema_language.attr_domains`): a closed list, a registry, an aspect, a value type, the form a sibling's
  system declares, a pattern, `extent`, `ref`, a pointer, `id`; or `prose`, which is deliberately not a position;
  or `untyped`, which owns up to a domain nobody has declared yet. An attribute that states no domain is refused.
  `cross_aspect`, `entry_required_if` and `entry_expect_if` were three constructs for one idea and are `cells`.
  The marker `self` inside the ref lists is `is_ref: true`. EIGHTEEN constructs and two doc maps are retired; a
  garden's overlay now merges `attrs` per attribute, so it can add one attribute to a standard term without
  restating the rest. NO VERDICT MOVES: proved over a real garden with the old law under the old gate against
  the translated law under the new one, every mutation applied to both, a mutated law compared with its own
  translation — identical output in every case. What changes is wording: a refusal names
  `schema.attrs.<name>` where it named a retired construct. A GARDEN DOES NOT REWRITE ITS OWN TERMS BY HAND:
  `bin/dmreform.py` translates them, keeps every comment, proves per term that the form read is unchanged, and
  leaves the file alone when it cannot; `bin/dmupgrade.py` runs it inside its rollback. The standard's own text
  was translated by the same tool, then its comments put back beside what they explain by hand. One comment was
  deleted, because it had become false: "human documentation; the GATE reads schema: above".

- **14.0** (2026-09-20, proposed rule-change) — **addresses and ports are places.** MAJOR: the `address_systems`
  registry and the `address_system` term are gone, so a garden that added a row there must move it. 6.0 gave ipv4
  and ipv6 their own registry and `dimension: address` because where a being IS and where it ANSWERS are two
  questions. They are — but that is a difference of RELATION, which this law carries as terms (`located_at`,
  `endpoints`), as `observed` / `expires` / `created` are relations to one dimension of time. And `address` was a
  dimension NO ASPECT HELD: the two systems belonged to no figure, while `leaf_orders.cidr` had already described
  them as a containment order, which is `place`'s. They join `anchor_systems` as place systems. A PORT is a
  position nested in an address the way a path is nested in a host; it had no system because the transport layer
  had no row. `tcp` and `udp` are `net_protocols` rows now (`layer: transport`), `tcp-port` and `udp-port` are
  place systems, and `endpoints.port` — `untyped` until now — is a position in the port space its transport
  names: `port: "110/143/993/995"`, the defect the term was written to end, is refused at last, and so is 70000.
  `endpoints.system` may be ANY place system, so a unix socket path is an endpoint like any other. An entry may
  state `transport` when it differs from its protocol's usual one. TWO GENERIC ADDITIONS, neither naming a term:
  `where:` narrows a registry domain to the rows that say so, and `default_from:` reads an attribute's value off a
  registry row when the entry is silent — never written back, never an occupant. NOT in this release, on purpose:
  a system row stating its OWN restrictions (a port line is one totally ordered counted line; geographic is
  metered) so that extents and recurrences can ask the system what it permits. That arrives with its consumer.

- **15.0** (2026-09-20, proposed rule-change) — **a system knows its own shape; the network stack completed and rooted
  in the fields of knowledge.** MAJOR for ONE reason: a verdict cell now sees EVERY attribute of an entry (it saw only
  aspect positions), and `endpoints`' cleartext-and-required cell names `exposure: [lan, link, internet]` — so the
  loopback over-fire it had carried since 6.0, and explained at length in its own `why`, ends. Everything else is
  additive. A SYSTEM ROW MAY STATE ITS SHAPE: `levels` (the resolutions a position may be held to — a named list or a
  counted range; a level is metric when it names a unit, and a month never does), `within`, `resolves_through`,
  `neighbours`, and its own `restrictions`, which narrow its aspect's and never widen them. It is the "subaspect" of
  the 2026-08-05 time conversation and the thing `place` has always said it lacked. Every existing system states it;
  the trees of knowledge already had. `units` gains `hour` and the first LENGTH, `metre`. Three canonical systems for
  a garden that keeps a map: `iso-3166`, `osm`, `postal-code`. `planes` (data / control / management) is a registry
  and an attribute of endpoints, links and treatments, with one new cell: a MANAGEMENT surface answering on the
  INTERNET. `net_protocols` gains the network layer, the rest of the link layer, and the control plane — OSPF, IS-IS,
  RIP, EIGRP, BGP, each with its `family` and `scope` — and EVERY protocol row names its entry in the catalogue of
  technologies (`registry_links`, resolved by the gate), which gains 29 rows and is declared `within` the UNESCO
  fields: a routing mechanism ledgered tomorrow hangs from the same tree of knowledge as a mail server does today.
  NOT built: places-in-the-network as a registry of site roles (no garden yet has site beans); extents and
  recurrences that ASK a system its shape (next).

- **16.0** (2026-09-20, proposed rule-change) — **a calendar is not time, and a coordinate is never bare.** MAJOR for
  three reasons: the `geographic` system's form changes from a bare `<lat>,<lon>` to
  `<authority>:<code>;<coordinates>[@<epoch>]`; `osm`, declared establishing one release ago, no longer establishes;
  and the law's patterns are matched ASCII-ONLY, so a position written in another script's digits — which the gate
  accepted as a date until now, because `\d` matches every script — is refused. CALENDARS: all eighteen that Unicode
  CLDR identifies, and the Julian, are time systems, each with its own `levels` (a month is a level of ITS calendar
  and never metric; the Hebrew and Chinese year has twelve months or thirteen; the Japanese calendar has an `era`
  level), its `reckoning` (arithmetic / astronomical / observational / tabulated), when its `day_begins` (the Hebrew
  and the Hijri day at sunset), and a TAGGED form, because `1405-06-29` is also a Gregorian date. They all partition
  one line of days (`same_ground_as`, `crosswalk`), so they meet at the DAY: `bin/dmcal.py` converts through it for the
  fourteen reckoned by rule and REFUSES the five that are not. NO CALENDAR IS PRIVILEGED: a moment is stated in the
  calendar it was known in. Every dated attribute of the standard is typed `date` — a day in ANY calendar — and `bin/dmstale.py`
  ages one through the day. (Still Gregorian-only, named: `leaf_orders.instant` and the journal's heading form.) COORDINATES, after ISO 19111 / 19112: `bodies` (a
  latitude is a latitude ON something — the Earth, the Moon, Mars), `reference_systems` with their `kind` and whether
  the `frame` is static or DYNAMIC (ground drifts in a dynamic frame, so a coordinate there needs its epoch), and
  `geographic` as THE ROOT OF PLACE: every way of saying where by IDENTIFIER — an administrative code, a postal code,
  a street address, a grid cell, a map database's element id, a `local-frame` position such as "third floor" that
  travels with its building — `resolves_through` it and none of them is one. `bin/dmgeo.py` reads a position, names
  its grid cells and measures on the body the system names; it does NOT transform between datums, which needs
  published parameters. Generic additions to a system's shape: `same_ground_as`, `crosswalk`, `example` (held to the
  system's own pattern by the gate); the words a shape may use are declared in `system_shape`, so the gate carries
  no copy.

- **16.1** (2026-09-20, proposed rule-change) — **the law and its reasons, kept apart and related by key.** MINOR: no
  rule moves. Every comment left this file's front matter — eight hundred lines of argument, incident and history that
  had grown beside the rules — for `seed/RATIONALE.md`, VERBATIM, each under the PATH of the law item it explains
  (`anchor_systems[geographic].restrictions`). The law now says what is in force, and carries as DATA — `meaning:`,
  `why:` — the reason a reader needs in order to apply it; the rationale says why it is that way; the changelog and a
  garden's journal say what happened. `bin/dmwhy.py <name>` reads law and rationale together, and `--check` refuses a
  reason whose law item is gone, so a reason cannot outlive its rule unnoticed. `test/rationale.py` holds the
  separation: no commentary in the law, section titles that are only titles, no orphaned reason, and a RATCHET on the
  narrative that still sits inside the law's data strings (14 lines; it may only fall). Additive in the same release,
  from a look at what GNU publishes: the day itself as a system (`julian-day`, the astronomers' count, whose day
  begins at NOON) and the Mayan long count, both reckoned by `bin/dmcal.py`; the Badi and the French Republican
  calendars, declared astronomical and therefore not converted; `guix-store`, a second place system in which a
  position says what it holds; and `openpgp_fingerprint` and `ssh_key_fingerprint` as establishing identity anchors.

- **16.2** (2026-09-20, proposed rule-change) — **recurrence.** MINOR, additive. `in: recurrence` and `recurrence_form`:
  a repetition is a sequence whose neighbours are given by a rule. It strides by NEIGHBOURS (`every: { count }` — every
  tenth release), by MEASURE (`every: { count, unit }` — every five minutes, every five metres) or by CELL (`each:
  <level>` of a named system — the 15th of each Persian month). Which stride a repetition may use is read from the
  aspect's figure and from the SHAPE the named system declares — neighbours, metering, levels — so a new system gets
  repetitions with no change to the gate. `each` requires `in:`, because a level belongs to its system. An extent may
  name a system too, and then carries a measure where the system is metered and its aspect is not.

- **daftar v4.32.5** (2026-12-20, code, core 4.32) — **the watcher of an adopted run lets go, and never ends what daftar did
  not start.** `run.py adopt` watches a process started elsewhere, a service say. Its supervisor took TERM, INT and HUP as
  a stop of the run, as a started run's does, so ending the watcher ended the service: the process, its session and its
  whole tree, another user's processes through sudo. On one server the watchers of its services were ended as helpers
  nobody needed, and the services stopped with them within seconds. For a run of the mode `adopted`, now:
  (1) a supervisor told to end lets go. It signals nothing and writes `lost` (supervisor-gone), saying that the process
  still runs; `reconcile --adopt` watches it again. What tells a stop somebody asked for from a signal alone is what is
  written (`stop_by`), and a new supervisor takes out a word written for the one before it.
  (2) what the process leaves running as it ends by itself is left alone, and the course says so. It was ended with TERM,
  then KILL, so a restart of the service could end what it meant to leave.
  (3) USR1 to the supervisor, a pause, is read and nothing is done. It froze the whole tree where there is a cgroup.
  Unchanged: `stop <run>` ends an adopted run, all of it, another user's processes too, and its first line now says what
  it is about to end, and `show` gives the pid of a supervisor that lives; a path given to `adopt --needs`, once gone, ends it, which its help now says; and a run started by
  daftar ends with its supervisor. No step or reason is added to the walk. A supervisor runs the code it was started
  with: one from before this release still ends its service when told to end, so end it with KILL, which signals nothing
  else, and then `reconcile --adopt`.
  The module's help and the cookbook say it. test/run.py holds it, in a cgroup and without one. No file of the law changed.

- **daftar v4.32.4** (2026-12-18, code, core 4.32) — **a session begins with what concerns it, not with the whole of what
  waits.** bin/hook.py `start` gave every session, before its first act, the whole of `bin/now.py`: each need that waits on
  the gardener with its words, each open course, and the latest handover's whole body. In a garden of 278 needs that was
  98,835 bytes, read again at each of the session's calls; a session that works one line needs none of it. It now gives
  the standing instructions whole, as before, since they bind; the open sessions whole, since a session works beside them;
  of what waits on the gardener, what is expected and the open courses, how many, each with the command that reads them;
  and the latest handover by its bean, when it closed and its title. `python3 bin/now.py` reads every one of them whole,
  as before, and `python3 bin/now.py --brief` prints what a session is given. The same garden's start is 3,166 bytes.
  AGENTS.md and the skill say what start gives. test/guard.py holds it: a need and a closed session's handover written,
  start counting the one and naming the other without their words, `now --brief` the same as start gave, and `now`
  reading both whole. No file of the law changed.

- **daftar v4.32.3** (2026-12-15, code, core 4.32) — **a hub reads the names a garden's own namespaces give once.** A name in a
  namespace that gives a name once establishes an identity, and a hub asks `ratify:F` of whoever writes, changes or takes
  one out. bin/hub.py took those namespaces from core/law/namespaces.yaml alone, never from the garden's own rows in
  VOCAB.md, which the gate, bin/propose.py, the store and the view all read: a name in one of them was written, changed or
  taken out with nothing asked. It now reads both, as each commit holds them, joined by the law's own reader
  (core/law.py), so a row the law leaves out adds nothing. A row that says `once: at` gives a name within a scope and one
  that says `"false"` gives it many times: neither establishes an identity, and nothing is asked. A change of VOCAB.md
  itself asks `ratify:G`, as before. A commit's rows are read again after it only where it changed them, so a push costs
  what it did. A commit a hub has judged is not judged again: its receipt stands as it was written.
  test/hubreport.py holds it: a name written, changed, taken out, written with its row and changed as its row ends, a
  merge that brings one and a merge that leaves it out, and the rows no reader takes.
  No file of the law changed.

- **daftar v4.32.2** (2026-12-15, code, core 4.32) — **who may read a bean, asked of a whole page in a fraction of a second.** Two
  mends.
  (1) bin/pass.py `may` read the statements of every bean of the garden at each ask, and only then asked whether that bean
  decides anything. A page asks once for each bean it shows, so what it cost grew with the square of the garden: 815 asks
  over 1,600 beans took between two and six seconds. It now asks first who can decide — the gardener, whom the bean is of
  or concerns, an agreement, and nobody else — and reads what they say alone: about a fifth of a second. No answer
  changes, and nothing is kept between asks, so none can be out of date. The walk is older than 4.30, whose window on every
  statement made each reading dearer; no test had timed an ask. test/core_may.py, new, holds it: each answer and the grant
  it rests on, that one ask reads no statement more in a garden of a thousand beans more, and that those 815 asks take
  less than a second.
  (2) bin/intake.py wrote a moment up to a second early as bin/run.py did until v4.32.1, and is mended the same way: an item
  could read as extracted before it was fetched. A moment a store already keeps stays as it is. test/intake.py holds it.
  No file of the law changed.

- **daftar v4.32.1** (2026-12-13, code, core 4.32) — **one commit cloned from a path, and a moment never written in the second
  before it.** Two mends and a test.
  (1) bin/dmupgrade.py and bin/install.py ask for a release by `git clone --depth 1`. Given a path on this machine, git
  makes a local clone: it warns that `--depth` is ignored, and copies every commit. `clone_source` in bin/dmupgrade.py now
  gives git the file:// URL of a repository named by its path — a folder, or one git finds by adding `.git` — and both
  tools fetch the tag's one commit. A path written from where the command runs (`--from ../daftar`) is read from there;
  it was read from a temporary folder, and not found. The install now asks whether this Python can check a signature
  before it fetches anything. test/core_write.py and test/install.py hold it.
  (2) bin/run.py cut a moment down to its second and rounded its milliseconds apart, so a time in a second's last
  half-millisecond was written up to a second early, and a run's moves could read out of their order: 94 of 200,000 random
  times. It is now rounded to the millisecond first, and its second read from that. A moment a store of runs already
  keeps stays as it is. test/run.py holds it.
  (3) v4.32.0 mended how a garden's rule that reads of a code its scheme alone (`<as>.scheme`) is answered over a large
  store, and no test held it. test/store_union.py now does: the rule tells there what the engine tells.
  No file of the law changed.

- **daftar v4.32.0** (2026-12-13, core 4.32, RULE-CHANGE) — **a type says its features once.** The design ratified by the steward
  on 2026-12-11 (the second step of 4.27's); the words of `select` on 2026-12-13; the release by the steward's merge. A panel's
  model could say it has twenty-four ports and name none, so each unit wrote every port before one could be labelled.
  - **`declare` of a feature** (`declare: { of: "panel-24#3", feature: jack, designation: T568B }`): what a feature of a product
    is in every unit, in the product's bean, in the words `specify` says it in; one position each, or one for several alike
    with a `count`. A value of a property is declared of the product, as before, its `as` still required.
  - **`embody`** gives a unit its type's features as its own: `panel-a#3` is named, linked, measured or filled with no `specify`,
    through any chain of `refine`, the nearest product that declares one standing. A unit specifies one only as built.
  - **`as-built`**, an expectation of the law's: a feature a unit specifies that its type does not declare, or declares of another
    kind, side, profile, designation or count, is told and never refused, until it is mended or a person answers it.
  - **`measure` of a feature**: a link's test is a reading at its port. Its body bears what is measured of it (rule `bearer`).
  - **`describe`** gives a feature's columns in any reading: `feature` (a face read as the feature it is a face of), `body`,
    `declared` (its type's) and `count`, a plain number. No operation is added.
  - **The words of `select`** say what 4.31 does: a rule's reading and an expectation's begin at every document, a garden's own
    at those of `beans/` itself, so no release widens what a grant opens.
  - Found beside them: a reading took a qualifier's value (`feature: jack`) for the statement whose id is that word, in the bean
    it stood in; a store's SQL never did. It is read as it stands. A garden's rule that reads only a code's scheme
    (`<as>.scheme`) was given none over a large store.
  - `bin/cursor.py` shows a being's features, a unit's beside its type's.
  Refused that passed before: an `id` in a unit's bean that is the name of a feature its type declares, and bytes or money
  measured of a body's feature. No garden known to the steward has either, since none declares a feature or measures one. A
  garden needs to change nothing.

- **daftar v4.31.0** (2026-12-13, core 4.31, RULE-CHANGE) — **a garden's own checks, in the grammar of the law's.** The design
  ratified by the steward on 2026-12-11; the sentence of rule `consent` and its expectation on 2026-12-13; the release by the
  steward's merge. A measurement wrote five checks of a design tool's own code as readings: a garden could declare none of
  them, the gate refused the columns the law's own rules read by, and one reading answered two ways, by the gate and by
  bin/reckon.py. The gate stays strict: it has no warnings.
  - **One grammar**: what a step gives (`describe`, `gather`, `either`, `join`, `overlap`, `cycle`, `reach`) is read by the
    steps after it in any reading, and a path that names what no step gives is refused in any, the law's own among them.
  - **One evaluator**: a bean's reading is read as the gate reads a rule: a statement's columns, the garden's order of
    reading, its units and the manifest's values, at a commit as now. A rule and an expectation read every document the
    gate judges; a bean's own reading still begins at the documents of `beans/` itself, so a grant of one covers what it
    covered.
  - **A rule of the garden's own** (VOCAB.md `rules: [{ rule, says, reading }]`): its reading's `refuse` is held by the gate
    at every door, beside the law's, over a store's union too where its steps have an SQL form.
  - **An expectation** (VOCAB.md `expectations: [{ expectation, says, reading }]`, and the law's own): its reading's `tell`
    names what is not as expected. It is never refused: `bin/waiting.py --expected`, `now`, `leads` and a page's queue tell
    each, `<bean>#<id>.<expectation>`, to whoever keeps the being. A person's own `meet`, `repair` or `contingent` of that
    name answers it, and it is silent while the answer holds.
  - **`consent-holds`**, the law's first expectation: a person kept by name whose every word has ended. Rule `consent` says
    what it does: an ended word still keeps their name, until they are written under an opaque id. 4.30 said it did so only
    for what was kept on that word, which the gate never held.
  - **Rule `order`** reads a body placed at a feature as placed at that feature's body, so a body at a feature of its own,
    or of one that is at it, is refused: the one thing refused that passed before, and no garden known to the steward has it.
  - Found beside them: a garden's reading could not write `last: "true"` (`gather`) or `first: "true"` (`overlap`).
  A garden needs to change nothing.
- **daftar v4.30.0** (2026-12-12, core 4.30, RULE-CHANGE) — **a statement ends, and is not taken out.** The design ratified by the
  steward on 2026-12-11, its form on 2026-12-12; the release by the steward's merge. Until now a statement had no time of its
  own, so a change replaced it: a unit's first model, a service switched off and a need that was over left the bean, and
  each act that had known them was written again without them.
  - **`during`** (core/law/core.yaml, `beside_roles`): every statement may say the window it holds in, an extent of time by
    its ends, `during: { of: time, from: "2026-10-01", to: "2026-11-30" }`. One with a `to` has ended and is kept; one
    without holds now. An ended statement keeps its id, and the next takes its own. A commit writes no end still to come.
  - **Who knows the end**: a knowing act's `of` may name a statement's window alone, `of: ["<id>.during"]`, and the act that
    knew the statement stays as it was. A commit that changes a window alone adds such an act (or one that names the
    statement, or nothing).
  - **What holds now** is what is read. The rules `names`, `room`, `squares`, `bearer`, `order` and `consent`'s offers judge what
    holds now, so an ended name, place, port, position or part stands in nobody's way; `vacancy` counts a row an ended
    statement uses; a person is still kept by name on a word they gave that has ended. A reading's paths and its `select`
    read what holds now, and `select … during: ever` what was held, the ended among it. So do waiting, now, leads, the cursor,
    routines, the ledger and the books, a grant and a hub's keys, exports, pages and a store's readers. A sheet folds what
    has ended beneath what holds; what still holds of it is never hidden with it, and says so.
  - **One way to end a statement**: core/inforce.py reads the window, and no longer a statement of an ending verb. `InForce` takes
    no `today`, and its `ended`, `in_force` and `policy` no verb; `Policy` has no `dangling`; a plan says what it would end
    (`closing`). A crosswalk's `statements` form has no `ended_by`: no garden known to the steward wrote one.
  - **A store** keeps a row's window. A store made before this release is read as it is, and its relation gains the column with
    the first row put in it that has ended.
  - **A sheet's Save** reads a role whose value is a form as that form: a being whose page names `need` (its `interval`, an
    extent) could be opened in Edit and not saved, since core 4.3.
  **Nothing is refused that passed before**, but a crosswalk that names `ended_by`, and a garden's own verb with a qualifier named
  `during`: no statement had the key. A garden needs to change nothing. A tool of its own that finds a statement by its id asks
  for what holds now (`Bean.current`) once it ends one.

- **daftar v4.29.0** (2026-12-12, core 4.29, RULE-CHANGE) — **a row a garden adds to a table can say why it is vacant.** The
  design ratified by the steward on 2026-12-11, its form on 2026-12-12; the release by the steward's merge. Until now a
  garden's kinds, levels, namespaces, verbs and units could say `vacant`, and a row of a table (`tables: { protocols:
  [x] }`) was one word with no place to say it, so the gate refused the commit that took out its last use.
  - **The row** (VOCAB.md `tables`): `{ row: <name>, vacant: <reason>, why: "<words>" }` beside a plain name. The reason is
    one of the law's own (core/law/vacancies.yaml `reasons`: prediction, impossible, out-of-context, universal). A
    statement may use the row as any other, and a row said vacant stands when one does.
  - **The rule `vacancy`** takes such a row as said vacant. It refuses any other word at `vacant` there, and a reason with
    no words beside it. The law refuses a mapping that names no row, holds another field, or says no vacancy: a row with
    nothing to say is written as its name.
  - **The readers**: `python3 bin/rules.py` lists the row with its reason and its words, `python3 bin/why.py <row>` finds
    it, and a reading of the garden's own `rows` holds both as columns. The refusal of a table's row nothing uses says the
    form to write.
  **Nothing is refused that passed before:** a mapping under a table was refused by the rule `vacancy` as a row nothing
  uses. A garden's kinds, levels, namespaces, verbs, units and other rows say `vacant` in words, as they did. A garden
  needs to change nothing.

- **daftar v4.28.0** (2026-12-12, core 4.28, RULE-CHANGE) — **a namespace says within what it gives a name once: in the
  whole garden, or within a scope.** The design ratified by the steward on 2026-12-11; the release by the steward's merge.
  Until now a name was given once in the garden or not at all, so a label that is unique in its rack, on its floor or on
  its panel could be held by no rule of the gate, and a page kept the rule in its own code.
  - **`once: at`** (core/law/namespaces.yaml, `namespace_shape`): beside `"true"` and `"false"`, a namespace gives a name
    once within the being or the feature the name is `at`. `name` takes that role: `name: { by: label, of: self, as: P2,
    at: rack-a }`. One name there names one being or one feature of a body; the same name in another scope is another's.
  - **The rule `names`** holds it: a name of such a namespace says its scope, or `unknown`; a name of any other namespace,
    or given by a being, has none; one name is given once in one scope; and nothing is named within itself, through
    others, by one namespace.
  - **A name within names is read, never stored**: `python3 bin/cursor.py <bean>` prints `R7 · P2` by following the
    scopes, and `python3 bin/cursor.py "<bean>#<feature>"` a feature's (core/engine.py `composed`).
  - **The readers**: a store's put and check judge a row's scope, and a large union's check finds a name given twice in
    one scope, as the gate does (bin/store.py); a name is sealed only with the scope its namespace asks (bin/held.py); a
    crosswalk that looks a being up by a name (`named`) refuses a namespace that gives its names within a scope, since
    such a name alone names no being (core/crosswalk.py). What asks for an identity — a proposal, a hub, a card — reads
    `once: "true"` alone, so a scoped name is never one.
  **Nothing is refused that passed before:** no `name` took `at`, and no namespace could say `once: at`. A name a being
  gives (`by: rack-a`) stands as it did, compared with no other. One crash is mended: a name given once whose `as` was no
  text stopped the gate, and is now refused by the rule `valency`. test/core_scopes.py holds all of it. A garden needs to
  change nothing; one that keeps labels adds a row, and gives each its scope.

- **daftar v4.27.0** (2026-12-12, core 4.27, RULE-CHANGE) — **a feature of a body stands as a subject: a port named,
  wired and linked, with no bean of its own.** The design ratified by the steward on 2026-12-11; the release by the
  steward's merge. Until now a port, a terminal or a slot was a position, and a statement's subject a being: `specify`
  said its kind, and nothing could name it, say its designation or end a link at it, so a link named a port by the
  statement that specified it.
  - **The shape `feature`** (core/law/core.yaml `shapes`): `<body>#<feature>`, a position of a body's own frame that the
    body's bean specifies, or a face of one, `<body>#<feature>/<face>`. Four rules, said once there and held by the rules
    `valency` and `room`. What is said of it is said in its body's bean. It has no owner, answerer, acquisition or coming
    of its own. It is where its body is and takes no room of its own, so a body placed at it is in its body's room. Its
    name is no statement's `id` in that bean.
  - **The roles that take one**, in this step: `name`'s `of`, `specify`'s `of`, and `carry`'s `by` and `to` (a link from
    port to port). `carry`'s `to` still takes a statement. `be` and `join` take a feature's position at `at`, as before.
  - **`specify` of a feature takes a `designation`**, as of the body: a port's wiring, a thread's size.
  - **Four rows of `features`**: `connector`, `jack`, `terminal` and `slot`, each citing the codes of ETIM 10.0 that
    count or name it, in a new column `etim` (core/law/verbs.yaml; seed/knowledge/SOURCES.md says where they were read).
  - **The readers** (core/engine.py, core/union.py, bin/store.py): a store's put and check judge a row that names a
    feature as the gate does, and a name given to a feature is never read as its body's — by an export's field, a path
    of a crosswalk, a machine's host name, or what a hub compares as an identity (bin/export.py, core/crosswalk.py,
    bin/garden.py, bin/hub.py). The cursor
    shows what a body at a feature inherits from that feature's body (bin/cursor.py), a proposal carries a feature with
    its body's bean (bin/propose.py), a session's pass log asks no pass for a feature named, as for a being or a
    statement (bin/pass.py), and a sheet keeps one as it is written (assets/view/lib).
  **One thing is refused that passed before:** a `specify` of a feature whose name is the id of a statement in the same
  bean, or whose body is a sayable. test/core_features.py holds all of it. A garden with neither needs to change nothing.

- **daftar v4.26.0** (2026-12-12, core 4.26, RULE-CHANGE) — **three words made public in the files that already say
  them, and every clause of the law's rules names what breaks it again.**
  - seed/PUBLIC-ALLOW, three lines, each for two files and no other: the number of IFC's release IFC4X3_ADD2, which
    core/law/registries.yaml and seed/knowledge/SOURCES.md cite and the leak guard reads as a network address; and two
    words of three letters that the compressed bytes of the Vazirmatn font happen to spell, in the two copies vendored
    (assets/view/lib/widgets, daftard/web/widgets). A garden that names the same refused every push of this repository
    over them. Ratified by the steward's word: the first line on 2026-12-11 (60 A), the two others on 2026-12-12 (63 A).
    No verdict moves.
  - test/core_conformance.py holds that each clause of each rule's `says` names the case or suite that breaks it, in the
    order its rule says it. Four clauses that v4.21.0 and v4.22.0 added named none, so the check failed from v4.21.0 on:
    CI's whole list runs it, and v4.18.0 to v4.25.0 were released on the brief set, which does not. test/core-cases.yaml
    names each now by test/core_beings.py, which refuses a fault of each: valency's «A product refines (`refine`) one
    other at most» (a product that refines two, and a chain of `refine` that comes back), and bearer's «ETIM's class of a
    product, as it is sold» (ETIM's class of a document), «A unit that embodies a product (`embody`) is not classed by a
    scheme that classes that product» (a unit classed again by the scheme that classes its product's line) and «A code of
    a scheme whose form says its codes are properties or values classes no being» (a property's code and a value's code
    where a being is classed). No case is added: that suite breaks each already.

- **daftar v4.25.0** (2026-12-03, core 4.25, RULE-CHANGE) — **an Ed25519 passkey can be named, and a rack's height
  has its own unit, the network profile's.** Ratified by the steward's merge.
  - The namespace `passkey` takes a public key of 56 characters or more, where it took 58: an Ed25519 key in COSE is
    42 bytes, 56 characters of base64url, the shortest WebAuthn gives, so no EdDSA passkey could be named
    (core/law/namespaces.yaml).
  - The unit `rack-unit`, EIA-310's 1.75 inches (889/20000 m exactly), a length UCUM writes none of and racks print as
    `U`, the enzyme unit's code (core/law/units.yaml). A unit row may name a profile as its `home`, as a kind's and a
    namespace's do; the network profile lists it in `units`; the self-check holds the two together (core/law.py), and
    rule `profile` refuses a quantity in a profile's unit, in any role or form, where the garden does not take that
    profile (core/profiles.py; core/law/core.yaml's rule names a unit).
  Additive: nothing that passed before is refused now. test/core.py holds both.

- **daftar v4.24.0** (2026-12-03, core 4.24, RULE-CHANGE) — **a double-quoted argument is refused for a backquote
  alone.** Ratified by the steward's merge. The guard `one-text-one-parser` refused a double-quoted argument anywhere
  that held a backquote or `$(`. A backquote is how text in prose runs by accident: a code span in a save's body or a
  message runs as a command. `$( … )` in double quotes is written to run, the shell's own way to keep a command's
  output one word; and `$(( … ))`, arithmetic, runs nothing, yet held `$(` and was refused for it. Measured over the
  agents' sessions on one machine: 47 refusals by the clause, 30 of a substitution meant to run, 17 of arithmetic alone,
  none of a backquote. The clause now refuses a backquote alone (core/guards.py; core/law/guards.yaml's meaning and
  vectors: ``echo "today is `date`"`` refused, `echo "today is $(date)"` and arithmetic let through); what a substitution
  runs is still read as a command of its own by every guard, and an interpreter's own text holding `$(` is refused as
  before. Additive: nothing let through before is refused now.

- **daftar v4.23.0** (2026-12-02, core 4.23, RULE-CHANGE) — **how near another scheme's code is to a concept, judged by
  the scheme that says it.** Ratified by the steward on 2026-12-02. A concept's columns `wikidata`, `etim` and `cpv`
  said of every code that it gives the same thing, and the made scheme's pulley, a role, was ETIM's V belt pulley and
  the CPV's flywheels and pulleys alike; a crosswalk is a judgment, and named no judge (manifesto: judge). A table of
  the knowledge profile, `degrees` (profiles.yaml): `exact`, `close`, `broad`, `narrow` and `related`, SKOS's mapping
  relations (W3C, 2009), the direction the other code's. The form `concept` gains `nearness`, a list of `{ code,
  degree }` for the codes its row names that are not its same thing, each once, its degree a row of `degrees`
  (core/law.py `_nearness_problems`); a code no entry names is the same thing, as the columns always said. The made
  scheme says how near 31 of its 53 codes are, on 21 rows, judged from each code's label in its own scheme — ETIM 10.0's
  and CPV 2008's fetched copies, their synonyms and parents, and Wikidata's items read by number — each entry's comment
  naming the label; seed/knowledge/SOURCES.md says how. seed/RATIONALE.md says why each. test/core_mechanics.py holds
  the made scheme's nearness and a garden's own concept refused for a code its row names in no column, a code said
  twice and a degree no row names. Additive: a row with no `nearness` reads as before.

- **daftar v4.22.0** (2026-12-02, core 4.22, RULE-CHANGE) — **a product and its units: a type a maker names, classed as
  it is sold, its narrower types, the values its maker declares, and the units made as it.** Ratified by the steward on
  2026-12-02. ETIM and the CPV class products as they are sold and bought, and core 4.1 could place their codes on
  bodies alone, since a scheme's `at` named only positions of the ladder, which a sayable does not hold: a market's
  products were classed by nothing, and a classed unit carried what its type should carry once, for every unit made as
  it. A scheme's `at` may name a kind of the nature sayable (registries.yaml `knowledge_scheme_form.at`): `etim` classes
  `[product, device, component]` and `cpv` `[product, service, device, component]`, a device or a component whose
  product nobody knows still classed directly. Three verbs of the core, from a garden of a market, which wrote
  `declare` in its own law and declared 109 values by it, wrote `embody` ahead of its first unit, and said what
  `refine` says with `part`:
  `embody` (a unit, a body, is one of the product it was made as, the narrowest type it is known as), `declare` (a value
  of a property its maker says a product has — by whom, through which document, as of when — its `as` `measure`'s, a
  quantity or a property's code, and never a unit's reading) and `refine` (a product is a narrower type of another, as
  a species is of its genus: a series of its line, a model of its series, a variant of its model; `part` stays a
  physical part). Rule bearer refuses a unit classed by a scheme that classes the product it embodies, or a broader one
  that product refines: its class is read through the product. Rule valency refuses a product that refines two, and a
  chain of `refine` that comes back to where it began. bin/knowledge.py `propose` reads, for a sayable, the schemes whose
  `at` names its kind. MODEL.md counts and lists the three; CHECKLIST.md's rules are written again; seed/names names
  each in its nine languages, proposed; seed/RATIONALE.md says why each; test/docs.py plants a wrong count of rows as
  one more than MODEL.md says, where it replaced the words `47 rows`. test/core_beings.py holds a line classed by ETIM, a
  model that refines it and declares a value, a unit that embodies it, and each refusal. Additive: nothing that passed
  before stops passing. A garden's own `embody` or `declare` in its `VOCAB.md` would declare a verb twice, which the
  gate refuses (one name, one row), and a move cannot begin with the rows already taken out, since the gate of the
  release it runs reads its statements by them: so the move takes them out itself (core/translate.py `between`, the
  step `law_verbs`, beside 4.7's `law_kinds` on one cutter), where the law's row takes each of the garden's roles and
  qualifiers in the same shape; a row written otherwise stays for the gate to name. Measured on a rehearsal of the
  garden that wrote them, moved to this release.

- **daftar v4.21.0** (2026-12-02, core 4.21, RULE-CHANGE) — **a scheme says what its codes are: classes, properties or
  values; and ETIM's properties and their coded values.** Ratified by the steward on 2026-12-02. Every dictionary of
  products keeps a product's classes, its properties and their coded values apart (ISO 13584 and IEC 61360, ECLASS, ETIM,
  GS1's GPC); the law took a code of any scheme wherever a code was asked, so one code could class a being in one
  statement and be measured in the next. The knowledge profile brings two forms of a scheme beside `pattern`, `class`
  and `concept`: `property` (profiles.yaml `forms.property`: its rows' `unit`, a unit of the law, and `meaning`) and
  `value` (`forms.value`: its rows' `property`, a code of a scheme of properties, and `meaning`). Rule bearer refuses a
  property's or a value's code where a being is classed (the `as` of `classify` and `can`), saying what takes it; the
  table `properties` (`measure`'s `as`) refuses a value's code, saying it is a `result`. A scheme that names no form is
  read as before. A scheme its publisher holds (`fetched`, `at-authority`) is not read for its rows by its form's
  check, which judged a garden's own and the release's shipped rows only in effect, and failed where a fetched copy
  was not on the machine. ETIM's features and values become two schemes of the core, `etim-feature` (`form: property`,
  level `property`: the core's own `feature` is a part of a body, so ETIM's word stays in the scheme's name) and
  `etim-value` (`form: value`), read by the readers `etim-features-csv` and `etim-values-csv` from the export `etim`
  reads (ETIM 10.0: 17,377 features, 182 a country's, and 16,163 values), each code checked against the fetched copy,
  or by its form where none is fetched; seed/knowledge/SOURCES.md says how each is held. seed/RATIONALE.md says why
  each. test/core_beings.py holds the readers, each refusal, a measure of a property with a coded result and with a
  quantity, and a garden's own schemes of properties and values. Additive: nothing that passed before stops passing; a
  garden that held `etim-feature` or `etim-value` as its own schemes in `VOCAB.md` (at their authority, a code checked
  by its form alone) may take them out once it runs this release: its own scheme is read where it keeps it, and the
  gate does not refuse it, but the release's checks each code against the fetched copy.

- **daftar v4.20.0** (2026-11-30, core 4.20, RULE-CHANGE) — **a point carried into a model's world and back, exactly, and
  a field that reads two roles.** A BCF viewpoint's camera is a point and two directions in the model's world, and a
  garden says a camera's eye and what it looks at across a storey's lines, the storey placed in the model by `depict`.
  Two conversions (formats.yaml): `world`, a point across a being's lines to a number for each of the world's own lines
  (`x`, `y`, `z`), through the frame its `depict`s make — n + 1 points of n lines, or two at opposite corners — every
  number the fraction its digits write, so the point is exact, and an import reads one back onto the being it is given
  through the frame's inverse; a number with no end in decimals is not carried and the account lists it with why. And
  `direction`, the second of two positions less the first, never made a unit's length, or a named line's own direction
  where the second is not said; an import carries none, since a direction has no point. A crosswalk field may read two
  roles at once, `from: [<role>, <role>]`, through a conversion whose row `reads` two (a new optional column), both ways,
  by `Carry` alone; the gate refuses it through one that reads one, the reverse, and in a row that names no `format`.
  bin/export.py takes `--world <being>`, bin/import.py `--world` and `--onto <being>`. A conversion's failure on the way
  out is listed by the account with why, where it was passed over before; and a field listed on the way in is listed
  once, not again by each value inside it. seed/RATIONALE.md says why each.
  test/core_across.py holds the frame (exact, turned a quarter, a third of a metre refused, a drawing's two corners) and
  a viewpoint row out and back. Additive: nothing that passed before stops passing.

- **daftar v4.19.0** (2026-11-30, core 4.19, RULE-CHANGE) — **a position across a being's lines, and a place of one being
  shown at a place of another.** Two rows a garden wrote in its own law and used, promoted into the core together. The
  system `across` (systems.yaml, beside `along`): a position across two or more lines a being lends in its
  `details.lines`, a distance in metres along each, `<being>/<line>,<line>[,…]+<m>,<m>[,…]` — a point, an area between
  two opposite corners (`..`), or a path through its vertices in order (`;`), a ring where its last is its first. `along`
  keeps its one line and its spelling. The verb `depict` (verbs.yaml, beside `mark`): a drawing (`by`) shows the position
  across a being's lines (`of`) at a position across its own (`at`); two at opposite corners calibrate a drawing, and
  four place a storey in a model's world, x, y and z in metres, as BCF's viewpoints read it. seed/RATIONALE.md says why
  each; seed/names names `depict` in each of its languages, proposed. test/core_across.py grows a garden of the core's
  rows alone — a storey, its plan, its model and a camera mounted on it — saved through the gate, each wrong form
  refused by name. Additive: nothing that passed before stops passing; a garden that holds either row in its own
  `VOCAB.md` takes it out when it adopts this release, since a row never takes a name the law has.

- **daftar v4.18.0** (2026-11-30, core 4.18, RULE-CHANGE) — **a crosswalk reads the step a course stands at and a key
  inside a role's form, and carries a dropped field nowhere; the leak guard reads every garden a clone names, and four
  words are made public.** Ratified by the steward on 2026-11-30, each pull request merged. A crosswalk field
  `stands: step` reads the step itself, by its id on its walk, the reading core/lines.py already gives: `stands` read
  only before the first move, a step, a final step or an exit, so a system whose records hold one status of several
  open ones (an issue tracker's open, active and resolved) could tell none apart. A `map` writes it as the system names
  it, and a step the map does not name is nothing, never guessed (#313). A crosswalk path's last step may name keys
  inside the form its role holds, each one the form names (`obligatory.clause.due`, the day a clause falls due), read
  where the role's own value would be and written back inside the form by an import; a role that holds no form has no
  key, and a path goes on from a being, never from a key (#314). A field written `drop` is carried into no record by
  the one-way reader too, as `Carry.back` carried it nowhere: having no `from`, it read the bean's title (#315). The
  crosswalk form's comments and seed/RATIONALE.md say the first two; test/core_crosswalks.py holds the three. The
  pre-push hook read `git config --get daftar.garden`, which gives the last value alone, so a
  clone edited beside two gardens was guarded for one of them and said nothing of the other. It now reads every value
  (`--get-all`), runs bin/public.py for each, and refuses the push if any refuses it; with none it lets the push through,
  as before, and a value that names no garden refuses it, as a single one did. test/site.py's leak check reads every
  value too, and CONTRIBUTING.md says `git config --add daftar.garden`. A title a seed template gives the bean it makes
  (`agents-work`'s) is the law's text, which a garden that keeps it took from the seed: bin/public.py no longer reads
  it as the garden's, and seed/PUBLIC-ALLOW, a word a line, could not say it. And seed/PUBLIC-ALLOW: `lan`, the law's
  own `exposure` and the ordinary word; `siemens`, the SI unit `units` names; `paging` and `networking`, ordinary words
  the law's meanings and name tables say. One garden's guard refused this repository's own law over the four.
  test/public.py holds each, the hook driven by a real push to a bare remote (#316). Additive: nothing that passed
  before stops passing.

- **daftar v4.17.2** (2026-11-30, code, core 4.17) — **one entry of a bean's details written through the one write
  path.** The view's write path wrote a bean's statements and its title, summary and tags, never its details, so a page
  whose draft makes a being that holds its own shape in `details` — a rack lending a line its panels are placed along —
  could not write it. An op `{op: change, details: <a.b…>, value}` now writes one entry of a bean's details by its path,
  one to four keys of one word each. It is rewritten where it is, or made under the nearest entry that holds it, and
  every other line of the bean is kept byte for byte; `null` takes it out. Its value is one line of text, a finite
  number, or a flat mapping of those, written on one line and read back as the core reads it. Its part, for a grant's
  cover, is `details`. It is no statement, so no `say` knows it, and the journal entry names it. A malformed path, a
  nested or multi-line value, an entry that holds entries of its own, a key under a value, what points to a held value,
  or one entry twice in a write is refused, naming its op, with nothing written (#311). test/view_write_details.py holds
  it, in CI's whole list. No file of the law changed.

- **daftar v4.17.1** (2026-11-29, code, core 4.17) — **several beans written as one write.** The view's one write path
  (assets/view/lib/view_write.py) wrote one bean a call, each call its own save, so a page whose one edit touches several
  beings — a drawing's draft that makes a point, places it in a zone and moves another — could only make several writes,
  each kept or refused alone: a refusal of the second left the first written. `write_many` makes them one write. Each
  bean's ops are read against its verbs' rows and the bean and opened by the writer's rights as one bean's are, every
  edit is made through bin/safe.py, every bean is read back and judged by the gate's own judge, and then one save, whose
  one entry names each statement of each bean. A refusal of any op of any bean undoes them all, naming its write beside
  its op. A new being's id is minted first, so another bean's ops name it by its `ref` (`new:<ref>`). `write` is
  `write_many` of one bean, and answers as it did (#309). test/view_write_many.py holds it, in CI's whole list. No file
  of the law changed.

- **daftar v4.17.0** (2026-11-29, core 4.17, RULE-CHANGE) — **an open and a close, a schedule read at a value, and what a
  store keeps read where it is kept.** Four suggestions by shamimabdi, ratified by the steward. `stands_for` gains `first`
  and `last`, the value at the start and at the end of a row's region, read there and nowhere else in it: a candle's open
  and close beside its `max` and `min` (#301). A line of amounts, `amount`, metered in whatever quantity its series' unit
  measures, its positions `amount:<count> <unit>` (system `amount-scale`); an amount converts only between units with a
  factor, so two currencies are two lines; a listed series' last row runs to its span's `to`; and `at` (and `through`)
  take their position from an input or an earlier step, so a fee is the rate of the highest tier at or below a volume
  (#302). A record a store keeps has its rows in that store's parts, held to their digests, read by rule `line` in the
  store's check, whole and a row at a time, and by a reading, beside any parts in files (#299). A row names a statement
  another store on the host keeps as `<being>#<id>`, at `put` and in the check (#300). And, from #307, the view's write
  path takes out each knowing act that knew only the statement a page removes. Additive: nothing that passed before stops
  passing. test/core_read.py and test/store.py hold each.

- **daftar v4.16.1** (2026-11-28, code, core 4.16) — **standard input read as UTF-8 on every system, and a hook event
  read whole.** On Windows, outside UTF-8 mode, a Python reads a piped standard input in the ANSI code page, strictly: in
  cp1252 the bytes of `ف`, `”` and the marks RLM and ZWJ are no letter, so the hook failed closed on any event holding
  one and a Persian garden's tools were refused; in cp1256 every byte is a letter, and Persian was read as other letters
  and the person's words kept wrong (#303). bfs2021's change (#305) reads the hook's standard input as UTF-8 with
  replacement, for a character `head -c` cut, which a harness that passes a command's output on as its bytes leaves in
  the event. This release builds on it. bin/parse.py takes standard input as bytes by one rule — UTF-8, its byte-order
  mark dropped, or UTF-16 by its mark; strict where the tool acts on what it read or writes it back, naming the byte,
  replaced where it only scans — and the journal, safe, group, run, the hub's receive hooks, the store's `put` and the
  hook read it there; test/journal.py holds every read to it. The hook makes every string of the event well-formed, so
  a lone surrogate (`\ud83d`, the half of a pair a JavaScript harness cut) is U+FFFD where the material store refused it;
  refuses a tool whose own input held a byte that is no UTF-8, naming it; and says when what came is no event at all.
  test/guard.py reads the hook's standard input in cp1252, in cp1256 and in what the system gives, which on Windows' CI
  is its code page; until now every run named UTF-8, and no system read standard input in a code page. No file of the
  law changed.

- **daftar v4.16.0** (2026-11-09, core 4.16, RULE-CHANGE) — **digital tokens beside currencies, a rate as a unit, and four
  exact operations.** Money's units now come from two tables, the currencies of ISO 4217 and the digital tokens
  (`seed/knowledge/digital-tokens.tsv`, registry `digital-tokens`), neither above the other (manifesto: sibling): an amount
  is `{ count: "0.5", unit: BTC }`, with the row's places. A unit `composed` makes, `rate`, is one currency over another,
  `USDT/BTC`: what someone observed, with no factor, converting only into itself; an amount in the second times it is the
  amount in the first, and the reader still refuses to derive one by dividing two currencies. The closed list of
  `operations` gains `least` and `greatest` of two earlier values, `magnitude`, and `cut`, a value cut to `places`, `digits`
  or a `tick` in one of IEEE 754's five rounding directions, exactly. A money widget shows an amount of more than four places
  as it ends, not padded. Nothing that passed before stops passing, but a value in `USD/EUR`, which the gate refused,
  now passes as a rate. test/core_read.py, test/core_markets.py and test/core_standards.py hold each.

- **daftar v4.15.3** (2026-11-09, code, core 4.15) — **a product in the unit the law gives it, or refused by name.** The
  reader said `one` where the law's code for that unit is `1`, so a ratio written by the law's codes — `1`, `%`, a basis
  point, ppm — was refused when multiplied, and four of the five ordering keys with it. It now writes the law's code, and
  reads `one`, the name the law gives that unit, as the code. Its table of units holds the listed units alone, so what a
  unit lacked was read as money: a count times its own price was refused, and a quotient of money and a count, or of two
  currencies, was answered in a unit it had lost. core/reckon.py now reads the whole law's row of a unit (core/lines.py
  `law_view`): a quantity times its price is the money, money over a count or a quantity is its price and over its price
  the quantity, and what the law has no unit for — two currencies, counts of different things, money squared, a number
  over money — is refused by name. An input that is not plain decimal digits is refused by name, where it ended in a
  traceback. test/core_read.py holds each. No file of the law changed.

- **daftar v4.15.2** (2026-11-09, code, core 4.15) — **a reading can read a series.** Since v4.9.0 `Garden.parts` in
  core/reckon.py sat below the return of `known_garden`, indented as a method and never reached, so the class had no
  such method and every reading of a series ended in an AttributeError; the gate, which reads a series another way,
  passed the reading. The method is back at the end of the class, unchanged. test/core_asof.py holds it: a series read
  through bin/reckon.py, its rows in its bean and in a part, as the garden stands and at a commit. No file of the law
  changed.

- **daftar v4.15.1** (2026-10-30, code, core 4.15) — **a move across core 4.7 commits.** The step of
  core 4.7 takes out a garden's own VOCAB.md row of a kind the law now holds (`procedure`), and the move then gave each
  file the translator rewrote a knowing act: VOCAB.md holds no statement, so the move stopped and put every file back,
  and a garden that writes its own `procedure` row could not move past core 4.6. bin/dmupgrade.py `known_rewrites` now
  knows the beans alone; VOCAB.md is named under `- changed:`, and the action line counts the files rewritten.
  test/core_save.py holds it. And an install again — the one every upgrade runs — keeps the guard a clone chose
  (`hook.py install claude-code --guard`): bin/hook.py `install` wrote the five events in its place, so a main copy
  that took the gardener's guards lost them at each move until they were installed again. test/guard.py holds it. No
  file of the law changed.

- **core 4.15** (2026-10-28, daftar v4.15.0, human-ratified rule-change) — **one install and one entry.** MINOR. The
  one installer lays this machine's daftard where it is asked for: `bin/install.py --daftard`, in a garden's main copy,
  lays its binary in the account's daftar state folder — built from the release's own source where Go is, its tag's
  signature verified first by a key `seed/RELEASE-SIGNERS` names, or the release's binary for the system where Go is
  not, taken only when its bytes have the SHA-256 the release gives beside it — then has daftard serve the garden with
  its routines (`routines: true`: each minute daftard asks the garden's `bin/routines.py tick`), and registers what
  keeps it running: the logon task on Windows, as before, a systemd user unit on Linux, a launchd agent on macOS, where
  daftard is now the one job launchd keeps and the clock of every routine. It waits for daftard's answer on the
  loopback, and refuses another daftard's answer at the same address. Without `--daftard` the install is as it was, so
  an upgrade starts no daemon. `daftard install` keeps what daftard.json holds and changes only what its flags name
  (before, a second install lost the machine's settings), takes `--routines` and `--no-service`, and `daftard open`
  takes a garden's board, `/board?g=<garden>`. Two verbs join the one entry: `daftar serve` runs daftard's own commands
  (`serve` by default; `daftard help` lists them) in a family of its own, and `daftar board` opens a garden's board
  among the readings; `daftar run` was one already. Pushing a release's tag builds daftard for Linux, macOS and Windows
  from the tagged commit, runs each on its own system, and attaches them to the tag's release with their sums and
  their notices. A new suite, `test/install.py`, runs in CI on the three systems. The law: `core/law/tools.yaml` gains
  the family `serve` and the tools `serve` and `board`; `seed/LANGUAGE` ships `bin/serve.py` and `bin/board.py`.

- **core 4.14** (2026-10-28, daftar v4.14.0, human-ratified rule-change) — **the board, the scan, and a cold start.**
  MINOR. The view profile's archetype `cursor` is read and drawn: a board of one being or several, kept still while the
  aspect around it turns. The view asset reads it (`assets/view/lib/view_board.py`, `view.py board`): the law's
  `aspects` of the core and of the profiles a garden takes, each followed through the cursor over the garden's beans and
  every store its host keeps, in one snapshot a question — what a volume or a folder holds and what several hold in
  common by the folders it sits in, what carries a being, where a content is held and copied, the place it was backed up
  in, the run of names it is one of, the dataset its folder's tree is and every folder holding the same tree, and its
  keepings. daftard draws it as its page `/board?g=<garden>`, with three.js 0.186.1 (MIT, vendored unchanged, NOTICE)
  beneath the beings' HTML, and asks the garden's own release through its worker (`board_aspects`, `board_lens`,
  `board_being`, `board_find`); its answers are never held, since a store changes without a commit, and it only reads.
  The storage asset scans a mounted tree into the index `import file-tree` takes (`assets/storage/bin/scan.py`): each
  file's BLAKE3, the names of one inode read once, a checklist `b3sum --check` reads, a second scan reading only what
  changed. A new suite, `test/view_board.py`, holds the board to a store made from two scanned trees and an archive's
  copies, and through daftard's worker; another, `test/cold_start.py`, meets a garden with no memory: the commands its
  AGENTS.md names first, run as written, say where the work stands and what waits, and the landing's one action meets
  it, the home as empty after as before. The law: `seed/PUBLIC-ALLOW` makes one word of three.js's own comment public
  in its vendored `three.core.js` alone, which is kept unchanged; no rule and no row of the law's tables changed.

- **core 4.13** (2026-10-28, daftar v4.13.0, human-ratified rule-change) — **daftard in daftar's repository.** MINOR.
  daftard, the daemon one per machine that serves the gardens it holds, is the Go module `daftard/`
  (`github.com/0mit/daftar/daftard`), with its Python worker, its pages and their tests beside it: built, tested and
  released at the commit of the law and the tools its worker runs, so a tag names one daftard. Its tree came as one
  commit, without the history of the repository it was kept in, and only after an audit: the leak guard
  (`bin/public.py`), with each garden its maintainers keep, over every file and every commit message it had, and each
  word a guard found rewritten with an invented one or taken out of a test's data. Its terms are daftar's code terms
  (REUSE.toml, with the garden exception); what it carries of others' is named in NOTICE, each under its own terms:
  golang.org/x/text (BSD 3-Clause, its patent grant kept), the Vazirmatn font (OFL 1.1), OpenStreetMap's place names in
  its tests' answer keys (ODbL 1.0). A new suite, `test/daftard.py`, runs in CI on Linux, macOS and Windows: `go build`,
  `go vet` and `go test` of every package; its Go reader and this commit's `core/read.py` reading each bean of one
  garden grown from the tree alike, the guides' worked beans among them, and the reader's hard cases; and the worker's
  own tests, given this tree. The law: `seed/PUBLIC-ALLOW`'s reason for `daftard` names its folder; no word it allows
  or refuses changed, and no rule changed. `hub` keeps one meaning, a garden's shared repository that judges each push
  (`bin/hub.py`).

- **core 4.12** (2026-10-28, daftar v4.12.0, human-ratified rule-change) — **the mechanics' words, a designation's
  check, a need found benign, an expectation, and a session's watermark.** MINOR. A body says what it is by its own make
  in its own bean, once, with a new verb of the core, `specify`: its compliance, its shape (a row of `outlines`), its
  section (a row of `sections`) and its designation; of each feature of it (`<its bean>#<feature>`), its kind (a row
  of `features`, thirteen, named after ISO/TS 10303-1814's machining features where one fits), its side (`sides`) and
  profile where its kind takes them, and its count; and that a whole is drawn whole (`whole: "true"`), so a pattern
  with a `not` is read of it. A form said of a body says what its root holds where `specify` does not. The drawing reads
  them, so a garden reads a role; the law's self-check holds a pattern's shapes, sections, feature kinds, sides,
  profiles and designations to the core's tables and checks, a garden adding a row it needs (rule `valency`: a body is
  specified in its own bean, once, and each feature of it once). Six rows of the made scheme, each with a seed part
  that exercises it: the radial shaft seal, the gear, the shaft coupling, the gasket, the dowel pin and the rivet (52
  concepts). A reading fits a value to a check alone, `fits: {check: <row>}`, and a pattern's designation names one.
  A response may find a need benign (rule `squares`): each failure of it until its review is no lead. What a need is
  expected to show is a `possible` of it, its `chance` of holding (`need`'s meaning), and a lead says it. Code: the
  hook's `end` counts the session's prompts no save traced a value to, keeps the count and says it (`bin/hook.py
  watermark` reads them back).
- **core 4.11** (2026-10-28, daftar v4.11.0, human-ratified rule-change) — **identity and the hub: what a person's
  consent lets reach another garden, what passes on through gardens, a release held to its tag, and what a hub reports
  before it refuses.** MINOR. A person's consent may forbid the gardens their facts reach: a `forbidden` of an
  agreement they agree to, its clause naming `gardens` (core/law/measures.yaml `clause.gardens`, a list of `garden`
  beans), refuses a `propose` to one of them of a bean that is theirs or `concern`s them (rule `consent`), and
  `bin/propose.py make` refuses to make it. What a third garden said passes on: a knowing act's `at` holds the garden
  it was known in and then each garden it came through, oldest first, each once; the commit that brings it takes it
  from the last of them (rule `knowing`); `make` carries each garden an `at` names as a stub, and `take` adds the
  sending garden as the last hop, an act whose path reaches the taking garden being its own again as it left. A file
  the release keeps is as its release made it in the commit that adopts a release too: its entry names the release,
  its commit and its digests' own SHA-256 as `bin/dmupgrade.py` proved them against the tag while laying it (`-
  release: <tag> at <commit>, its digests sha256:<…>`), and no commit takes out a file the garden receives from its
  release (rule `kept`); the suites' own releases write their digests, as a release does. A hub reports, in either
  mode and refusing nothing, each heading a commit adds that names neither the being its key names nor a session
  that comes through it (`come`), and the Contract's classes D (a person's `say` written by another) and E (a `rate`,
  a `forbidden`, or a `fail` taken out, by no ratifier) — on the receipt (`reported`), in the log and in `report`;
  `bin/session.py open` writes a session's `come` through the harness its clone signs as, where the harness's own
  coming is said. One statement is judged alone by the one judge (core/judge.py `statement`): daftard's read-back of a
  write and a store's put ask it. `bin/held.py check` is the one judge's union of the garden and its held store: a
  pointer that resolves to nothing is rule `harm`'s finding, a record of another place rule `knowing`'s; the warnings
  stay the tool's. A command of a harness's shell no adapter reads (Claude Code's PowerShell tool) goes unguarded —
  let through, recorded for its session, and said on its session's bean before `bin/session.py close` closes it. The
  conformance corpus gains a relay taken from its origin, a proposal of a person's bean to a garden their consent
  forbids, a file of the release taken out, an adoption that names no laid release, and a pass log no session names,
  each at every door. Every other verdict of the corpus stands; an act's `at` that names several gardens, refused
  before, is taken.
- **core 4.10** (2026-10-28, daftar v4.10.0, human-ratified rule-change) — **the grammar's packet: several
  statements' values gathered into one member's words, the garden's own rows as one input, a position's unit and a
  code's scheme, a statement role narrowed by its verb, a role that refuses a rung, and an act's own bean named in
  full.** MINOR. The reading grammar gains `gather` — one member of each group of the members whose values at `by` are
  one, its first or its last, with what the group's members hold at a path beside it (`<as>.values`, every one once,
  in the order read; `<as>.count`, in `item`) — and `either`, each member with what the first of several paths that
  holds a value holds there. A refusal's words write a list in its order, `{<path>:list}`, beside a set's
  `{<path>:set}`; a refusal of a bean is told at its bean. `describe` gives a position's `<as>.unit` (`day`, `minute`,
  `second` or `millisecond`, the unit it is written to; of an extent the coarser end's) and a code's `<as>.scheme` (the
  scheme a `<scheme>:<code>` of the law's or the garden's is a code of), each with its SQL form over a store. A rule's
  reading takes `rows`, every row a garden adds to the law whatever its table, each told at `VOCAB.md <table>`; the
  store's SQL names it as having no form there. A role's spec takes `verb`, the verbs a statement filling it may be
  of, judged by rule valency: `fail`'s `by` and `meet`'s `by`, where a statement fills them, are a `reckon`. A role's
  spec takes `below`, a rung a body filling it stands below: `about`'s `of` takes no person (a person a sayable speaks
  of, it concerns, `concern`). The law's proof refuses `verb` on a role that takes no statement or naming no verb, and
  `below` beside `rung` or at no level. A knowing act's `of` naming a statement of its own bean as `<bean>#<id>` covers
  it, as its id does (the gardener's word, the second build run's T1). Whether material may come from a layer to a
  layer at all is a use of the nearest (core/law/lines.yaml `nearest.uses`, `directions`); the older vocabulary's flow
  table, which no reader reached, is gone from bin/pass.py. test/core_gather.py, a new suite. A refusal of an
  operation the law does not hold lists the law's operations, now with `gather` and `either` (test/core-cases.yaml's
  x41); every other verdict stands but knowing's, ratified.
- **daftar v4.9.1** (2026-10-28, code, core 4.9) — **a store at size, judged as its rows were put.** A large store's
  check judged its rows' own form, valency and frame at their put, and a bulk load judges one row in ten thousand there:
  it now judges every row as its put judges one (bin/store.py `row_findings`), the rows its put may refuse found
  set-wise — by SQL what a row's columns alone decide, by the engine's own code once for each set of columns and each
  distinct filler of a column — and each found judged by the put's own judgement, at its place in the union, in its
  words. A name's form — its namespace's pattern, its validator, a bidi control — is judged at a row's put and so at
  the check, by the one function the rule `names` asks of a bean (core/engine.py `name_form`). The check names an act
  only where a row is known by it: an act whose rows were all taken out knew nothing that is kept, and is said nothing
  of. Every store a check reads is read through one connection, in one transaction, so its queries, its union's SQL
  and the engine's reading of its rows see one snapshot of each store; a store made under an older law, whose relation
  lacks a column the law has since added, is read by the columns its file holds (the check of such a store stopped,
  `no such column`, where it read the law's). Form only, each verdict as before but where the earlier check did not
  judge a row: an import reads the rows of a being that hold `unknown` once an import, not every row of the being at
  each record (a series' import took as long again each day it had kept: 25 s for a day of minutes after one day,
  75 s after three); each being's kind, the overlaps and the acts rows name are read set-wise or by id; the law's one
  matcher of a pattern compiles each pattern once. The store's help says its limits, as measured. No file of the law
  changed.
- **core 4.9** (2026-10-28, daftar v4.9.0, human-ratified rule-change) — **a reading as known at a moment, a
  classifier's precision, and a polite intake.** MINOR. A reading may name its `known` input (core/law/lines.yaml
  `selection_form.known`, the reading form's `known`): it is then read over the garden as known at the moment that
  input gives — the statements one of whose knowing acts is at or before it, in a bean or a store, whatever moment they
  speak of — the clock at that moment, its own declaration read as it stands; the gate refuses a `known` that names no
  input. Before, a pinned reading read a store's rows whatever moment they were known, and a reading could not be pinned
  before its own commit. bin/knowledge.py's gold measure gives precision beside recall at k, per scheme, of the finder
  against a gold set a person chose and of a classifier against the latest N responses a person gave its suggestions
  (`gold --by`), over the beans and the stores a host keeps; `probe --json` reads it for a classifier's graduation need.
  bin/intake.py (`daftar intake`, core/law/tools.yaml): a source's feeds read into a store, and only what the source
  permits — its course admitted on walk-source, a capability of the reader permitted by its terms, its host's robots
  rules read by Python's urllib.robotparser — at a rate per host, with a user agent naming the reader, conditional
  requests, each redirect judged again, and Retry-After kept; the walks walk-intake, walk-source and walk-design written
  into a garden by `intake.py setup`, as bin/run.py writes walk-run. A unit written `1` in a reading's value is read as
  the code it is. test/core_asof.py, test/classifier.py and test/intake.py, new suites. Every other verdict stands.
- **core 4.8** (2026-10-28, daftar v4.8.0, human-ratified rule-change) — **names of entities and markets, a markets
  profile, feeds, filings and series, and units made by a rule.** MINOR. The namespaces `lei` (ISO 17442, its check
  digits held), `mic` (ISO 10383), `sec-cik`, `edinet`, `dart` and `twse` (a listed company's code, which names and does
  not establish) in the core; the checks `lei-checksum`, `isin-checksum` and `figi-checksum`, each python-stdnum's and
  held to its publisher's example, with no dependency new. A new profile, `markets`: the kind `instrument` and the
  namespaces `isin`, `figi` and `ticker` (a symbol at a market, qualified by its MIC), a kind and a namespace a profile's
  by their row's `home`, as a verb is, and refused by rule `profile` where the garden does not take it. The formats
  `rss`, `atom`, `json-feed`, `xbrl` (an instance) and `sdmx` (SDMX-ML 2.1's generic data; a structure-specific
  message refused, saying why), read by core/formats.py with the standard library alone; the readers `feed`,
  `xbrl-facts` and `sdmx-observations`; and the crosswalks `feed-item` (a feed's item to a document, produced by its
  site and found at its link), `xbrl-fact` (a filing's fact to a measure of its entity) and `sdmx-observation` (an
  observation to a measure of its series). A bean field looked up and not found names no being, and its record is
  listed. Units made by a rule (core/law/units.yaml `composed`): a count of what an annotation names, `{crate}`, and a
  price, a unit of money over a unit of the law, `USD/{crate}`, `EUR/kg`, converted exactly by bin/units.py and never
  between currencies without a rate. Parquet's row reads nothing, as before. test/core_markets.py, a new suite. Every
  other verdict stands.
- **core 4.7** (2026-10-28, daftar v4.7.0, human-ratified rule-change) — **four kinds, a chance, and its score.** MINOR.
  The kinds `procedure` (a way a thing is done, step by step: a walk), `site` (a built place where work is done, a body at
  device beside host), `series` (a published series of values) and `model` (a fitted model, what it gives derived
  through it), each placed by its frame and its positions; `site`, `series` and `model` vacant, `universal`. A garden's
  own row of `procedure` (or of any kind the law now holds as the garden wrote it, its meaning aside) is the law's, and
  core/translate.py `between` takes it out as the garden moves to 4.7; bin/run.py `setup`, the accounting asset's
  `books.py setup` and the storage asset's `transfer.py setup` no longer ask a garden for it, and the translator from
  today's words writes no row the law holds. A probability is a degree of `possible`: the qualifiers `chance`, a ratio
  from 0 to 1, and `within`, the extent it speaks of, which rule `measured` holds to their forms; a `possible` without
  them means what it meant, and no verb is new. What came is said on the same square, `necessary` of what came and
  `impossible` of what did not, each through what makes it so. The reading's operation `score` reads each `possible`
  with a `chance` against what came, said through another source than its own: the Brier score, the log score, the base
  rate with its scores and the skill against it, and calibration by bins, read each time and never stored; an outcome
  nobody said is never read as one that did not come. test/core_score.py, a new suite. Every other verdict stands.
- **daftar v4.6.1** (2026-10-28, code, core 4.6) — **a new bean inside a grant's reading at the hub, and the report's
  day in the garden's zone.** bin/hub.py read every grant's reading at a commit's parent, and a bean the commit makes
  is in no garden before it, so a writer granted `write` through a reading was refused every commit that made a bean:
  an agent's every session opens by making its own. For a bean the commit makes, the grants are still the parent's and
  their readings are read over the tree the commit leaves (bin/pass.py `may`, `readings`), so a new bean is in a
  reading as the reading reads it, and a new person or agreement stays outside one that leaves them out; what a writer
  may change at the commit it may change at the parent, so the commit reads no reading a second commit after it would
  not. `hub.py report --since` compared the hub's UTC moments with the text it was given: a day is now the garden's,
  from its midnight in GARDEN.md's zone (UTC where it names none, said so), a moment is compared as an instant, and the
  report says the instant it read. No file of the law changed.
- **core 4.6** (2026-10-28, daftar v4.6.0, human-ratified rule-change) — **two words made public** (seed/PUBLIC-ALLOW).
  `agents-work`, the law's own name for the bean of the gardener's standing instructions, which the seed's template
  makes and the guards and the judge read by name: a garden that holds the bean took the name from the law, and the
  leak guard read it as the garden's own; and the ILO's published address for the rights in its works, in
  seed/knowledge/SOURCES.md alone, where ISCO-08's source names it. No verdict moves.
- **daftar v4.5.1** (2026-10-28, code, core 4.5) — **a move's rewrites known, and the agent's door installed from the
  main copy only** (T1 of the second build run, step 7's code releases). bin/dmupgrade.py's move between two releases
  of the core writes, in each bean the release's translator rewrote, one `make` by the gardener at `now` with no `of`,
  and the entry's `- translated:` line naming each verb, statement and key the rewrite took out: the gate grants that
  knowing and naming only to the adoption from std-vocab, so a move's commit was refused as the tool left it.
  bin/install.py run from a session's copy installs no agent's door, since the main tree's bin/hook.py may be an older
  release's and its settings are the main copy's. site/board.py grows its scratch garden with DAFTARD_STATE in its own
  folder, saves as `sam`, a being, and the site follows v4.5.0. test/run.py's stop check gathers only its own
  processes. CONTRIBUTING.md: an agent's release of a change the steward ratified carries the steward's sign-off. No
  file of the law changed.
- **core 4.5** (2026-10-28, daftar v4.5.0, human-ratified rule-change) — **the rest of the law's words** (T1 of the
  second build run, step 1): MODEL.md's words for the ladder (a being by its frame and four facets, kinds by
  positions); MERGE.md §6, an agent that may not decide parks a need on the bean it concerns, with the neighbourhood in
  that bean's `details.waiting`, where it said `log/pending.md`, which is a view since core 3.7; and
  seed/PUBLIC-ALLOW naming RFC 1918's three private blocks and RFC 4193's, so a reason or a test may name a standard's
  range; and `pin_form` retired from lines.yaml, whose words the verb `pin` has carried since v1 (its `garden` is the
  verb's `through`, checked since core 3.5, V.4). No verdict moves.
- **core 4.4** (2026-10-25, daftar v4.4.0, human-ratified rule-change) — **the law's words** (body VIII of the next
  version's machinery): the sixteen face verbs and square positions given their meaning; `division_form` said in
  words; `lines`' `went` corrected; a currency nobody named written `XXX`; a person written by the name they give for
  the record (CHECKLIST Part B); the cookbook saying that editing VOCAB.md makes the entry a RULE-CHANGE; and the rest
  of the words drafted by the second build run's S1 and placed on v4.3.0 by its S11. No verdict moves. Ratified by the
  operator after reading the diff.
- **core 4.3** (2026-10-25, daftar v4.3.0, human-ratified rule-change) — **monitoring as needs** (body VII of the next
  machinery's design, VII.1 to VII.4 and VII.6, ratified as written by the operator on 2026-10-24, its rows designed in
  the build). MINOR. A probe is a reading of a being's need, and whether it read is apart from what it reads: `fail`'s
  `by` takes a statement, the reading, so a probe that did not read is its own failure and not the being's;
  bin/routines.py `cross` writes it once, by the reading, and its `repair` when it reads again, and bin/leads.py tells
  it as the probe's. A need takes an `interval`, an extent on time with no ends, as a step's `usually`: how long its
  reading may be silent before it is not met — a reading older than it, or a probe failing for longer, is a crossing
  said silent; rule measured holds its form. A response may find a failure `benign` (the verdicts' fourth row): rule
  squares asks that it be of a `fail` and name the day it is looked at again, an `obligatory` of the response whose
  clause falls due; until that day the failure is no lead, and the review is an obligation as every clause is. A cause
  is a `come` between two happenings: `come`'s roles take statements, and rule life reads that a happening, a `fail`,
  comes through happenings alone and only a happening through one, its circle refused as every circle of coming. A board
  member says one line of prose (`says`, beside `fact`, the drawing form's `members`). In the view asset, an http
  endpoint at a `uri` is probed at it, and the Prometheus adapter resolves a probed name, for the probe alone, to where
  its serving being stands on the LAN — its `be … as: location` at an address of RFC 1918 or RFC 4193: a name the
  monitor's own machine serves, and one another being serves where a prefix either location states holds both, never
  guessed — the blackbox service's `extra_hosts`, and `view check` names each name it leaves.
  VII.5 (a signal, expectations, a noise class) waits for cases, as the design's own resolution said.

- **core 4.2** (2026-10-25, daftar v4.2.0, human-ratified rule-change) — **the mechanics** (the mechanics' design,
  ratified whole by the operator on 2026-10-25, each of its eight needs on its recommended option). MINOR. Made things
  are described from their basic elements up, on Reuleaux's theory of machines (1876) and mereotopology's part,
  connection and boundary, with ISO 10303-105's split of a connection into its joint and its pair: a body of a
  compliance, a feature a position of its body's own frame (`hub#bore`, the system `local-frame`), `part`, and a verb of
  the core, `join` — two bodies at a feature of each, in a pair, kept by its closures, one statement a joint in the bean
  of the least whole that holds both. Three tables of the core beside it in verbs.yaml: `compliances` (rigid, elastic,
  tension, pressure), `pairs` (13: eight lower, each with the rotations and translations it leaves, and five higher) and
  `closures` (form, force, friction, material, chain); the pairs and the closure no seed part uses are vacant, reason
  universal. A scheme of concepts is the knowledge profile's new form `concept`: a row's level is a `form`, what a body
  is by its own form, said of it with `classify`, or a `role`, what it does among its neighbours, read from its joints
  and never stored; its pattern is a root and nodes, each a constraint, and edges that must and must not hold, with its
  limits — shape, section, material, function, designation, use. The made scheme (`made`, shipped, CC BY 4.0, at device
  and component) holds 46 concepts, 13 forms and 33 roles: machine-elements.tsv of the beings' design rewritten as
  patterns, its families dropped as the roles they are, its Wikidata, ETIM and CPV codes kept as the columns `wikidata`,
  `etim` and `cpv`, a word of one concept on its one row. The comparator `fits` takes `{concept: <code>}`: the being at
  the path is said to be of it, or its pattern is read in what the garden's statements draw — one matcher
  (core/mechanics.py) for the gate, the readings and the store's SQL, which never guesses: a fact no statement draws fits
  no constraint, and an absence is read only of a body drawn whole. ONE SIGNATURE, ONE ROW: two concepts whose patterns
  are one up to their nodes' names, their limits equal, are one, and the law's self-check refuses the second. Rule
  bearer refuses a concept said of a being whose pattern's root it is known not to fit — a device's of one body, one
  body's of a device, a body's own of a fiat part; rule profile holds a scheme of concepts to its form. Measured on the
  generic seed (test/mechanics-seed.yaml), every concept tried on every node: 67 fits of 67, none unexpected; the
  held-out pump 7 of 7.

- **core 4.1** (2026-10-25, daftar v4.1.0, human-ratified rule-change) — **the beings' schemes, and the catalogues**
  (the beings' design, ratified by the operator on 2026-10-25, the needs met there; the next machinery's design, VI.2 to
  VI.5, ratified on 2026-10-24). MINOR. The open standards of known beings are schemes of the law, each `at` the
  positions its codes classify, as the ladder's design ratified them: `col`, the Catalogue of Life's eXtended Release
  (leading), and `ncbitaxon` at organism; `uberon`, `hao` and `po` at organ and tissue; `cl` at cell; `chebi` at
  molecule and material; `iucn-get`, the IUCN typology's functional groups, at ecosystem; `etim` and `cpv` at device and
  component — each fetched by every machine and never shipped, its licence quoted first-hand in
  seed/knowledge/SOURCES.md; and `wikidata`, held at its authority and checked by its form. Five readers, one a format:
  `obo`, `coldp`, `etim-csv`, `cpv-genericode`, `iucn-get-maps`. A fetched copy keeps its codes sorted (`codes.txt`), and
  the gate finds a code there by a binary search, so a scheme of millions costs what a hundred does. One finder,
  `bin/knowledge.py propose <bean> | --at <position> <words>`, proposes codes from the schemes held here whose `at` names
  a position the being's kind holds, and writes nothing: a person picks. It asks no authority anything — no being's
  words go to Wikidata, which this garden grants nothing. The technology catalogue gains 38 rows — ollama, llama.cpp,
  Claude Code, the works register's 34 with their occupations, rdp and ldap — and the categories microcontroller,
  programming-language (Python among them), framework, api, physical-layer, serial-interface and tool. protocols.yaml
  gains rdp, ldap and rtsp, each with its default port and transport. A verb `about` says what a sayable speaks of, and
  `concern` is narrowed to a person — a body at reason —, as its meaning always said: a garden's `concern` statements
  are split when it moves (core/translate.py `between`), the persons staying in `concern` and every other being going
  to `about`. A debt the ledger reads that no clause asks is a course too, the archetype's fourth source: owed, no day
  said, drawn open (bin/seq.py). In code: core/readers.py, bin/fetch.py, core/standards.py, bin/knowledge.py,
  core/translate.py's step for 4.1, bin/seq.py, the view's course line; bin/review.py reads a date inside an address
  as a file's name, not a story.
- **core 4.0** (2026-10-25, daftar v4.0.0, human-ratified rule-change) — **the ladder by its frame and four lines**
  (the ladder's design, ratified by the operator on 2026-10-25, every need as recommended, an animal's work as he
  amended it: "Nature and organic has privilege"). MAJOR: a kind's row and `describe`'s columns change their form, and
  a garden's own rows are rewritten when it moves (core/translate.py `between`). The frame — space-time and the taxis —
  stays the ground of every line, never a rung, and every position reaches it through its stands (the law's proof);
  where, when and how large are its quantities. The ladder's lines are
  facets: `matter` (its eight steps), `organisation` (the steps of gravitation, the living, the made and the said
  merged, its degree of complexity the made-of order, partial; each nature's in its own frame), `bios` (`living`,
  possible on a celestial body while balance, and `organic`, what the living make or leave — a nest, a comb, wood, a
  shell — both given through the living) and `rung` (`sensitive`, on organism, and `reason`, now on sensitive while
  proportion); the lines gravitation, living, made, said and reason are retired, and a cell stands possible-on living.
  A third way of standing, `member-of`: a population stands on its organisms and a community on its populations as
  members, so rule bearer, which follows made-of alone, gives a herd no temperature; an ecosystem is made of its
  community and its matter. A kind names its position on each facet, a column a line (`person`: organisation organism,
  bios living, rung reason; `host`: organisation device): at most one a line, each on a line that holds its nature, a
  rung a body's whose chain reaches its organisation, none it can read from another through made-of. The body kinds
  `component`, `organ`, `tissue`, `cell`, `ecosystem` and `celestial-body` are universal vacancies; `organism` and
  `material` wait to be proved first as a garden's own rows, as ratified on 2026-09-25. A component is one body, made
  of material and holding no made part; a device bodies joined, and may be part of a device while mounted (a camera's
  lens); a feature is no position. The six quantities a perceiver's response weighs stand on `sensitive`. The rules:
  `life` — a living or organic being comes through the living, a bird is no hands; `order` — a part's organisation
  position against what its whole's is made of, or its matter's where it holds none; `bearer` — a position the kind
  holds, never through member-of, and a code of a scheme naming the positions its codes classify (`knowledge_schemes`
  `at`, on any line but the frame) said only of a being whose kind holds one of them; `valency` — a role's rung held by
  the kind's rung or one above it, as the rungs nest. `describe` gives `<as>.matter`, `<as>.organisation`, `<as>.bios`
  and `<as>.rung` in place of `<as>.line`. In code: core/law.py (a kind's positions, its rung, a position's nature, the
  kinds' proof, `at`'s proof), core/engine.py, core/reckon.py and core/union.py (`describe`), core/commit.py,
  bin/waiting.py, bin/rules.py; core/translate.py's step for 4.0; site/blend.py draws whichever ladder its release has.
- **core 3.7** (2026-10-25, daftar v3.7.0, human-ratified rule-change) — **what waits is a need** (the next machinery's
  design, body IV: IV.1 to IV.4, option B with the mapping the operator ratified). MINOR. What waits is a `need` on the
  bean it concerns — `need: { id, by: self, of: <what>, from: <whose>, note: "class <letter>" }`, its neighbourhood and
  recommendation in that bean's `details.waiting.<id>` —, met by a `meet` its person's `say` knows: the rule `knowing`
  refuses a `meet` by a person that person's own `say` does not know (no garden of the corpus holds one). How pressing it
  is is its strength on the necessity square (`contingent` of it: it waits without blocking); a need whose `of` names
  another need waits on that one first. The tools gain `waiting` (family read): every need not met that waits on someone
  — it names whose it is, or asks words, an amount or another need, never beings alone —, by whose, by class and by the
  being it concerns. MODEL.md's Contract of Parts, CHECKLIST.md Part E and AGENTS.md say an agent parks what it may not
  decide as a need on the bean it concerns. In code: bin/leads.py's decisions and bin/now.py's waiting read the needs,
  never the queue; log/pending.md, where it holds the view's mark, is a view `bin/waiting.py --write` writes from the
  needs, which bin/save.py writes again in each save, the queue as it stood kept below it as history; and `bin/waiting.py
  migrate` moves a queue's open entries to needs, each read by its last mark (acked a need still open, parked a lower
  strength, blocked a need of a need, partly split into parts) and placed on the bean its neighbourhood names, else the
  session that parked it, its words carried whole — a count unless `--write`, and the gardener's act at adoption.
- **core 3.6** (2026-10-25, daftar v3.6.0, human-ratified rule-change) — **the agent's door: the rest of the
  gardener's instructions** (the next machinery's design, body III: III.1 to III.4; ledger, not memory, steps 3 to 5).
  MINOR. The table of guards gains five rows, each held to its recorded cases as vectors: `process-command-line`
  (forbidden: a command that prints another process's command line — a `ps` that does not name its columns, or names the
  command line among them; `pgrep -a`, or `-l` with `-f`; a read of `/proc/<pid>/cmdline` — on a host its operand names,
  this machine or the host an `ssh` gives the command to), `secret-column` (forbidden: a query whose `SELECT` names a
  column its operand names, or every column, outside a `COUNT( )`), `credential-file` (forbidden: a command that names a
  file its operand names and does more than describe its shape), `own-worktree` (obligatory: a session writes the garden
  only in its own worktree) and `no-memory-write` (forbidden: a write into a harness's memory folder). A guard may read
  the path a write targets (`reads: path`): a write tool's file, or a shell redirection's target, beside the command and
  the shell; a guard's operand may take a list (`many`). The operands are the gardener's to name, in the clauses of the
  agents' work agreement; the seed's default holds `no-memory-write`, which takes none. The tools gain `now` (family
  read): the open sessions, the decisions waiting on the gardener, the open courses and the latest handover, read each
  time and never stored. In code: bin/hook.py judges a commit and `--no-verify` by the repository the command names — its
  `git -C`, a `cd` before it on the line — so another repository's commit is that repository's (III.3); its guards
  judge every write tool's path and every redirection, in `pre` and in `guard`, which `install --guard` hooks before
  each tool that writes (III.2); its `start` gives every clause of the agreement, those no guard reads among them, and
  then `now` (III.4); a worktree of the garden is no other garden; and bin/session.py records which harness session
  opened a session, so the door knows whose worktree is whose (released at its close). AGENTS.md tells an agent whose
  harness runs no hooks to read `now` first.
- **core 3.5** (2026-10-25, daftar v3.5.0, human-ratified rule-change) — **a commit judged the same everywhere, and who
  said it** (the next machinery's design, bodies II and V: II.1 to II.4, V.1 and V.4). MINOR. A bean renamed — taken out
  and added under another name by one commit, whose entry says `- renamed: [[<old>]] → [[<new>]]` — keeps the statements
  it held, known as they were: the commit's knowing reads the bean it was at HEAD as a merge reads a parent. An entry a
  commit adds names who wrote it in its heading, by a being the garden holds (rule `knowing`); bin/save.py refuses any
  other writer before a word is written, and each tool that writes an entry names one — germinate the gardener it
  plants, bin/dmupgrade.py and bin/propose.py the gardener (dmupgrade's `--by` another), bin/sync.py the being its
  `--by` names, waiting for one where a merge is needed, bin/launch.py its session. The release carries the SHA-256 of
  every file its seed/LANGUAGE ships (`seed/LANGUAGE.sha256`, written by `bin/pass.py --digests --write`), and a file the
  release keeps is as its release made it: a commit that adds or changes one is refused where it does not hold its
  digest, RULE-CHANGE or not, and the digests change only with the release GARDEN.md records, in the adoption's own
  commit (rule `kept`); the gate, the view asset's check and the hub say first, on stderr, where the copy they run
  differs. A pin may be `through` another garden or a codebase, its commit that repository's: the gate holds `through`
  to a `garden` or a `codebase` bean and refuses none of its commits, and bin/where.py reads each against the clone the
  host keeps at its root — PINNED, NOT-IN-CLONE, or HOPED where it keeps none (rule `line`, the verb `pin`). In code:
  the hub replays each commit's own rules against its parent, by the code the commit carries (the one judge's scope
  `replay`, `bin/check.py --replay`), all but the clock's register of headings, so it refuses what a hook refused; and
  the merge driver leaves an absent `of` absent where an act covered nothing its side added. `via` on whole beans (V.5)
  is not built: in the core a relayed act holds the garden it was known in in its `at`, and a hop appended there would
  move what rule knowing's "takes it from that garden" reads — parked.
- **core 3.4** (2026-10-25, daftar v3.4.0, human-ratified rule-change) — **the reading grammar, part three** (the next
  machinery's design, body I: I.9, and the forms' typing). MINOR. A rule's refusal may be told at a path inside its
  statement: `refuse: {of, at, message}`, `at` a path of the statement's keys, told at `<bean>[<i>] <verb>.<at>`; a
  member that is no statement keeps no place. The store's SQL (core/union.py) has a form for each column, comparator and
  operation the grammar gained in 3.2 to 3.4 — a statement's columns, of the member itself and of a value naming one; a
  position's; a bean's header; a path through every depth or into a value's parts; `fits`; `overlap`; a refusal's `at` —
  each read by the reckoner's own reader through a function the connection registers, the member's node carried as the
  reckoner holds it (a store's row read from the store where a step reads it), and a reading the reckoner cannot read
  refused alike at size. What it still names as not judged at size: a path that starts at another bean or follows a ref,
  and a bean's statements read through the bean. The forms' per-attribute checks stay the reader's typing (the operator's
  word of 2026-10-24). The rules line, measured and profile keep their code: none of their relational clauses can yet be
  moved into a reading with every verdict the same. Five were drafted and measured over test/core-cases.yaml and six
  gardens with their faults: line's moves and pins refuse alike and differ in the place's spelling alone, which line and
  profile write `<bean>: statements[<i>] <verb>.<path>`; measured's clause occurring for a reading refuses alike, in
  another order where several refuse, a reading telling by its `refuse` and the code statement by statement; line's
  ways on write the walk's steps in their words, and profile's page clause holds only where the garden takes the view
  profile. Each is parked with what it still needs.
- **core 3.3** (2026-10-25, daftar v3.3.0, human-ratified rule-change) — **the reading grammar, part two** (the next
  machinery's design, body I: I.2, I.7, I.8). MINOR. `describe` gives a position's own columns: its `system`; `point`,
  whether it names a point (its system `covers` one) or an area, which holds many; and its span, `from` and `to`, to the
  moment — a moment itself, a day the whole of it, an extent to the end of its end — each written as a moment in UTC to
  the millisecond (none for a being, a statement, `now`, `unknown`, or what no system reads). A path's segment `**` reads
  every value below where it stands, at any depth — each value of a map and each item of a list, each before what it
  holds — in the one path reader (bin/parse.py `path_read`) and the law's `field_path`; a rule's garden is each bean's
  whole header (`title`, `summary`, `tags`, `details`) beside its verbs, as the grammar always said. One operation,
  `overlap`: the pairs of members whose spans overlap, within each group of the members whose values at `by` are one,
  in the order of their starts, each pair told at the later's place; with `first`, the first alone with each later one;
  with no span, every two of a group. Rule room's point and span are read by core/frame.py's one reader of each
  (`covers_point`, `span`), which `describe` reads too. The store's SQL has no form yet for a position's columns,
  `overlap` or `**`, and names a rule that reads one as not judged at size. The rules consent, vacancy, room,
  placeholder, bearer and harm keep their code: none can yet be stated as a reading with every verdict the same, each
  measured and parked with what it still needs, and consent's scope between gardens (the design's V.3), which consent's
  reading is to read, waits with it.
- **core 3.2** (2026-10-25, daftar v3.2.0, human-ratified rule-change) — **the reading grammar, part one, and the
  rules' words** (the next machinery's design, body I: I.1, I.3, I.4, I.5, I.6 and I.9's set words; body VIII as ratified
  as written). MINOR. `describe` gives a statement's own columns — its bean, verb, index, place and id — of the member
  itself (no `at`) or of a value that names a statement. The comparator `fits` holds a value to a row's one form — a
  namespace's, a type's or a system's pattern, its `holds_no`, the check its `checked_by` names — or tests a Unicode
  property alone, by one function the gate, the readings and the store's SQL (`dm_fits`) call. The checks move from
  bin/parse.py's closed dict into the law, core/law/checks.yaml, shaped as the guards are: each check's name, what it
  reads, the library it calls and its vectors, one function a row and none without one, held both ways by the law's
  check; beside them the designations of the mechanics' and the beings' designs — a rolling bearing's basic
  designation, a metric thread, an O-ring's and a lip seal's sizes, a steel grade, a polymer's ISO 1043 abbreviation —
  each a pattern with its vectors, written from the public charts, the standards that define them unread (paid).
  `namespace_shape` and `system_shape` no longer list the checks. One spelling, one system is the law's own check: each
  sample a system teaches is fitted to every other system's form, and one that fits a second is an error of the law.
  Its two collisions are decided as I.4 says: `network-segment` refuses a network named `node`, `way` or `relation`;
  `git-remote` keeps its ssh forms, and a remote fetched by a URL is a `uri` — the release's translator (core/translate.py
  `between`, run by bin/dmupgrade.py's move) writes each held `git-remote:<URL>` as `uri:<URL>`. An input said by the law
  names any table the law's columns declare — the face's, the kinds, the levels, the namespaces, the verbs and the units
  now declare theirs — the garden's own rows marked `garden: true`, and `manifest`, the manifest's keys each with the
  garden's value; a rule's reading may take a step of a rule before it in the law's order (`{name, from: {rule, step}}`).
  A refusal's words write a set, `{<path>:set}`. The rules' `says` hold the words CHECKLIST Part A held by hand (T1-SAYS.md),
  and two values the code alone held are rows the words name: a weighing's bound (core/law/forms.yaml `weighing`,
  `at_most`) and the pass log's folder (core/law/flows.yaml `pass_logs`). Knowing, squares and names keep their code:
  each needs what this part of the grammar does not hold, measured and parked for the gardener. test/core_grammar.py.

- **daftar v3.1.3** (2026-10-25, the reasons, core 3.1) — **the subsumption example in a documentation range.**
  seed/RATIONALE.md gave one network inside another in RFC 1918's private range; it now gives it in IPv6's range for
  documentation (RFC 3849): `2001:db8:1::/48` into `2001:db8::/32`. A private range is one a garden may name for its
  own hosts, so bin/public.py refused every push from such a garden over a line of the reasons; a documentation range
  is one every page of this repository may use. test/rationale.py, which holds every line of v0.49.0's reasons word for
  word, holds the two reworded lines in their new words, keyed by the old lines' SHA-256. And test/view_handplace.py's
  queue check, which failed late in a month, when the loan's next instalment falls within its notice beside the
  deposit, compares the owed leads with bin/leads.py's. No file of the law changed.

- **daftar v3.1.2** (2026-10-23, code, core 3.1) — **the union judged by the same rules at every size: each rule that
  is a reading, compiled to SQL** (the next version's design: P5 and D6). A store's check of a union too large to read
  into memory judged two rules in SQL of its own, beside the engine: a name given once (`_names_once`) and the chains of
  rule `order` (`_cycles`). Both are gone. core/union.py compiles each rule that is a reading of the law (`order`,
  `life`, `necessity`) step by step into SQL over git and every store the host keeps, by the same operations: `select`,
  `describe`, `join`, `minus`, `first` and `last` as SQL; `cycle` and `reach` walked by core/reach.py, the one walk, a
  cycle over what SQL leaves of its edges once every one that cannot lie on a cycle is dropped. Each refusal is the engine's over the same union read as
  beans: its words, at the place of its statement, in its order. A name a namespace gives once is judged over the
  union by the engine's own code (core/engine.py `names`, which now takes the names a store gives), the SQL finding the
  names given twice. A large union's check names, rule by rule, each core rule it judges neither by a reading's SQL nor
  by its own queries, where it named verbs before. test/store_union.py holds every case of test/core-cases.yaml, kept
  five ways between git and one or two stores, to the engine's verdict over the union, word for word. No file of the
  law changed.

- **daftar v3.1.1** (2026-10-23, the documents and code, core 3.1) — **the rules as the documents list them, written
  from the law** (the next version's design: D5). CHECKLIST.md's Part A and MODEL.md's gate hold, between their marks,
  what `python3 bin/rules.py --write` writes from core/law/core.yaml: each rule's name and its `says`, in the law's
  order, and which rules are readings; test/docs.py holds both to it byte for byte, and finds a rule's words typed by
  hand. Part A's items had been written by hand beside the `says`, and some held more than their rule's `says` does —
  a bean's header keys and an id used once, `unknown` only in a required role, a knowing act with no `of`, a day
  reckoned in the garden's zone, which files are the law, the knowledge profile's schemes: those words are proposed for
  the `says`, for the gardener. No file of the law changed.

- **core 3.1** (2026-10-23, daftar v3.1.0, human-ratified rule-change) — **one ordering of what holds a case: the
  nearest, its keys named by the law and its tie declared at each use.** MINOR: a table of the law and the one
  mechanism that reads it, every verdict as before. core/law/lines.yaml `nearest`: its three ties — `refuse` (none of
  them decides), `both` (every one stands, together), `order` (the first, in the order its use reads) — and its four
  uses, each naming its keys in order and its tie: the flow table's rows a pass meets (`as`, both: rows as near stand
  together, one that refuses refusing the pass), a scheme's pattern rows a name fits (`literal`, then `slots`, order),
  the wholes a member inherits a class's code from (`way`, both), and the locations that cover a path (`length`,
  order). core/nearest.py is the mechanism: core/law.py `decide`, core/groupings.py `rows_of`, `fit` and `inherit`
  (bin/group.py's lookup and the reckoner's inherit through the one `fitting`), and bin/cursor.py read their keys and
  their tie from the law, and the law's check refuses a use the code has none of, a key its use lacks, a tie of no
  meaning and a use with no row. Rule `layers` and the flow table's header now say what was done — rows as near stand
  together — where they said "of two as near, a refusal". The relational rules `knowing`, `vacancy`, `consent` and
  `room` keep their code: each needs what the reading grammar does not hold, parked for the gardener with what each
  needs. test/core_nearest.py: the mechanism by its vectors, the rows held to the closed lists, and each use under each
  tie by a copy of the law.

- **core 3.0** (2026-10-23, daftar v3.0.0, human-ratified rule-change) — **the rules as readings: order, life and
  necessity stated in the law's own reading grammar, their code gone.** MAJOR: the grammar a rule is stated in. The
  grammar (core/law/lines.yaml): `join` joins two sets on equal columns beside two series (one row, its name its key),
  each value read as the being it names — `self` its bean, a statement's id `<bean>#<id>` — keeping each pair, each
  member matched, or each unmatched; `cycle`, the edges of a relation that lie on a loop, with the way round; `reach`,
  what a relation reaches from each start, itself first; `first` and `last`, one member of each group, by the order the
  garden is read in, the groups as they are read or in the order of their values; `describe`, a being's built-in columns
  — its kind, nature, line and rung; an input said by the law, one of its tables (`crown`, `kinds`, `lines`, `stands`,
  the levels' own ladder); and a rule's reading's `refuse`, the steps whose members are its refusals, each with its
  words and its proof. The rules (core/law/core.yaml): `order`, with its four chains, `life` and `necessity` each hold
  their `reading`, the rule's one statement, its `says` its reason; core/engine.py's order, life, cycles and necessity's
  lines are gone, and the cursor and a store's check read the chains from the law (`engine.ordered`). `squares` and
  `names` keep their code: each holds a clause the six operations cannot state (a statement's verb as a column and the
  knowing acts that cover a statement; a name's pattern and Unicode's bidi controls), parked for the gardener. The
  reckoner moved into the core (core/reckon.py), the one reckoner of the gate, the tools and daftard; bin/reckon.py runs
  it, and a tool's `import reckon` is it. A refusal carries the statements and the law's rows it rests on
  (`engine.Finding.proof`), and `daftar why <rule> <place>` prints them with the rule's reason. A law older than 3.0,
  which holds no reading, is refused by this engine rather than judged without its rules. Every verdict held to
  v2.25.1's: each case of test/core-cases.yaml, and each of 23 to 33 faults (one or more for each clause of order, life
  and necessity, and of squares and names beside them) on each of the six gardens of the conformance corpus, gives the
  same findings in the same order — save the refusal of an operation the law does not hold, which now lists the six new
  ones; where one garden holds refusals of several clauses, a rule's are told together, so order's chains are told with
  order rather than after the text's checks. test/core_readings.py: C1, the law without a rule's reading lets that
  rule's cases pass and changes no other; C6; each operation by its vectors.

- **daftar v2.25.1** (2026-10-23, code alone, core 2.25) — **the writers' keys and a hub that reports**
  (the next version's design: P2's tools and P3's code). bin/install.py makes this machine's agent key where the account keeps
  none (ed25519, in daftard's state folder under `agent/`, 0700 and 0600) and proposes its `name` for the bean of the
  machine's agent harness to the gardener (class F), written out off git in the clone's git directory; `--sign` sets a
  clone to sign with it where no other key is set. bin/save.py says which key signed a commit where commit.gpgsign is
  set, and refuses before anything is written a key it cannot read, or one the clone is told is the gardener's ratifying
  key (`daftar.ratifyingKey`). bin/hub.py: `install --report` judges every push as it would and refuses nothing of the
  garden's, still running no gate once a commit fails steps 1-3; a log of every ref update judged (`daftar/hub.log`,
  read by `report`); a receipt on refs/notes/daftar for each commit a taken push brought, naming the verdict, the
  writer, the law's pin and digest, the judge's release and the mode, signed by the hub's key (`receipts` lists them and
  the commits with none); a push to the receipts' ref refused. Folded in: #195 (a merge answers for what it decided
  itself, judged three ways against its merge base) and #196 (the hub's own key, made by `install`). test/hubreport.py,
  test/hubkey.py, test/core_gate.py.

- **core 2.25** (2026-10-23, daftar v2.25.0, human-ratified rule-change) — **the agent's own door: a rule the gardener
  stated, refused at the agent's act before it runs, and bash as its first instruction.** The law: core/law/guards.yaml,
  a closed table of guards, each its stance on the permission square, what it reads of the act, what it takes, its
  meaning and its vectors — `one-text-one-parser` (forbidden: an interpreter's text carried inside another's quotes)
  and `shell-is` (obligatory: the shell the agent's harness runs its commands in, at or above a floor). The gardener's
  instruction is a clause of the agents' work agreement: a `forbidden` or `obligatory` (lifted by `permitted` or
  `omissible`) whose `clause` names the `guard` and gives its `operand`, the two attributes the form `clause` gains;
  rule `measured` holds it to the table, and an instruction counts only where the gardener's `say` covers it (CHECKLIST
  Part D). The seed plants the agreement in every new garden, said by its gardener with their own bean
  (seed/agents-work.md.template): one text, one parser, and bash 5.0 or later; it is the default for a guard no
  instruction of a garden names. The technology catalogue gains `bash`. The code: core/guards.py applies each row,
  reading a command as the garden's shell reads it, and the law's self-check holds every row to its function and its
  vectors; core/judge.py `instructions` reads the gardener's instructions through the one judge; bin/hook.py gains
  `start`, gives them to the model as a session begins, and before each shell command refuses what they forbid, naming
  the instruction, what it found and the file to write instead, failing closed; its install writes the harness's shell
  per system (CLAUDE_CODE_SHELL on Linux, Homebrew's bash on macOS or a refusal saying what to install, Git for Windows'
  bash checked), and bin/install.py and germination install it in every garden's clone. test/guard.py replays every
  recorded case and every allowed form, and runs on Linux, macOS and Windows in CI.

- **core 2.24** (2026-10-23, daftar v2.24.0, human-ratified rule-change) — **the record made true, and one judge
  behind every door.** The words: MODEL.md's journal and gate say that each writer signs its commits with a key its
  bean names — a person with a key only their presence opens, an agent with the key of the machine it runs on — and
  that the hub reads the writer from the signature; the Contract of Parts says that a person's ratification is a commit
  that person signs, which a hub requires, and where no hub judges it is the entry's word alone and says so. The counts
  are the law's: verbs.yaml holds 43 rows (MODEL.md said 38, and its table lacked `step`, `record`, `reckon`, `pin` and
  `rehearse`; core.yaml's comment said 34 and now types none), and the twenty-one rules are thirteen, five and three.
  CHECKLIST Part A's `weight` is core.yaml's `bearer`, in its words. test/docs.py holds every count and the list of the
  rules to the law. The code, which changes no verdict but one: core/judge.py's `judge(law, scope)` is the one judge,
  its scope the tree, the index (staged), a push's commits or the union of git and a host's stores, and every door asks
  it — core/check.py (with `--json`), bin/check.py, the pre-commit hook and so the save and its --again, bin/hub.py,
  bin/store.py's check (now git's findings and then what the stores add) and bin/propose.py's read; engine.judge is
  gone. core/reach.py is the one walk of what a relation reaches, under the gate's order, life and room, the law's
  ladder, a scheme's parents, the groupings' wholes, the layers' chain, the cursor, a crosswalk, a reading's ancestor
  and a volume's folders. The nearest-name hint is written once (bin/parse.py `nearest`), and the law's patterns are
  matched by one matcher, `law_match`, in ASCII, at a namespace's name, the manifest's forms and a locale tag: a `mail`
  name holding a no-break space, which the gate alone refused, is taken as every other reader takes it. A garden's
  documents are read in an order written down (a folder's own documents by name, then its folders by name), and a
  `names` refusal is told at the last place a name is given in it. test/core_conformance.py judges every clause of
  every rule, broken by a case, at every door, and finds one verdict.

- **daftar v2.23.3** (2026-10-20, code alone, core 2.23) — the operation `axes`: a need whose `while` cannot be read
  needs nothing now — necessity counts what is known to hold, and lists the rest as not read — while a blocking need of
  the member not read still blocks. test/courses.py.

- **daftar v2.23.2** (2026-10-20, code alone, core 2.23) — bin/run.py `adopt` and `find`: a process whose user the
  machine names none (a container's, its uid only) is kept by the uid's number, where adopting it raised. test/run.py.

- **daftar v2.23.1** (2026-10-20, code alone, core 2.23) — bin/run.py `adopt`: a process of another user is kept by its
  name alone, never its arguments, which are not ours to keep and can hold a secret under a flag no mask knows (`-w
  <password>`); one's own is kept masked as before. test/run.py.

- **core 2.23** (2026-10-20, daftar v2.23.0, human-ratified rule-change) — **plans on three axes: a need's strength,
  an amount needed, a step the machine acts at, and another's material kept to its node.** MINOR: nothing a garden
  could write under core 2.22 is refused.
  - verbs.yaml: `need`'s strength on the necessity square (said of none it blocks; `contingent` of it, it does not;
    `impossible` of it, it cannot be met); `need … of` an amount, from its provider, `while` a reading or a clause.
  - lines.yaml: the operation `axes` (feasibility, efficiency, necessity; a judge's weighing; the marks `optimum here,
    now` and `wasteful weight`); the step form's `machine`.
  - profiles.yaml: the form `schema` — in a box, a member holding a code that sets apart only at the nodes that match
    such a code.
  - core/courses.py (the axes, pure), bin/reckon.py (`axes`), core/lines.py, bin/seq.py and bin/leads.py (a machine's
    step no lead within its usual time; a run's walk marks its machine's steps in place of leads naming `walk-run`),
    bin/run.py and assets/storage transfer.py (their walks' machine steps), core/storage.py (`belongs`), assets/storage
    (`layout`: a copy's source read from its `make`, kept as bytes by the store — every copy's source was missed
    before).
  - MODEL.md, test/courses.py, test/leads.py, test/storage.py.

- **daftar v2.22.1** (2026-10-20, code alone, core 2.22) — `bin/import.py --models <model>`: a source imported already
  is read again for the models named alone, its rows known by the reading kept — a store imported before core 2.22
  gains each folder's path without a second reading of everything else; assets/storage `keepings` walks a folder's
  path up its parents where a store holds none. test/io.py.

- **core 2.22** (2026-10-20, daftar v2.22.0, human-ratified rule-change) — **the design's loose ends: the full path,
  where a course stands, a dataset and a content's safety on the board.** MINOR: nothing a garden could write under
  core 2.21 is refused.
  - formats.yaml, crosswalks.yaml: the readers `file-tree` and `copies` give each folder's path beneath its volume (the
    model `path`), written as the volume's name of the folder (`file-tree-path`).
  - profiles.yaml: the pattern's `reads: path`; the archetype `course`, the one way a course is drawn, and a table
    column's `stands: <walk>`; the storage profile's aspects `its-dataset` and `its-safety`.
  - core/readers.py, core/formats.py (`OWN_NAME`, `path_of`), core/groupings.py (`path_codes`), bin/reckon.py
    (`inherit` by a holding's path), bin/group.py and assets/storage (a folder's own name; the path read by `layout`
    and `keepings`), bin/seq.py (`courses`: a course written, a clause's occurrences, a standing need), assets/view
    (view_course.js; the table's column, the sheet's courses).
  - MODEL.md, CONTRIBUTING.md, test/courses.py, test/io.py, test/storage.py.

- **daftar v2.21.1** (2026-10-20, code alone, core 2.21) — a course kept in a store is read as a bean's is (one
  universe): bin/seq.py `where` reads it from the store a host keeps where no bean holds it (`stored_view`), and
  bin/leads.py lists such a course at a step that is not final as a case for the gardener — a transfer waiting for its
  disks on daftard's leads — but a run on `walk-run`, which the machine keeps, as it keeps a routine's clause.
  test/storage.py.

- **core 2.21** (2026-10-20, daftar v2.21.0, human-ratified rule-change) — **schemas, boxes and the storage
  watcher.** MINOR: nothing a garden could write under core 2.20 is refused.
  - profiles.yaml: the storage profile's table `layout_slots` (day, event, maker, found, within, name, blake3) and the
    form `schema` (a schema said of a directory, its nodes: `template`, `matches`, `links`, `versions`, `age`; a
    schema's `history` and `gap`).
  - lines.yaml: the operation `layout` and the grouping `schemas`.
  - core/storage.py (`Layout`, `belongs`, `unique_name`); bin/reckon.py (`layout`); core/law.py (a schema's rows);
    assets/storage: `storage.py layout`, `box.py` (plan, link, verify), `watch.py` (a pass: added, changed, gone; the
    history kept, capped, pruned at a word).
  - MODEL.md (Storage), CHECKLIST.md, test/storage.py.

- **daftar v2.20.3** (2026-10-20, code alone, core 2.20) — assets/storage/bin/storage.py `keepings`: a volume read in
  a container finds its container's disks by a query of its own; it shared the temporary table of the contents asked
  for, and a reading `--of` a container's volume stopped after the first two.

- **daftar v2.20.2** (2026-10-20, code alone, core 2.20) — assets/storage/bin/container.py: an archive or a cabinet
  read as a volume — its members listed and hashed by BLAKE3 as they stream, never unpacked, into an index of a scan's
  shape that `file-tree` reads with the container's content as its carrier; a passphrase on standard input from a
  pipe, never an argument; an encrypted member waits for it (exit 3); a path that climbs out kept by its name and said.
  Through python-libarchive-c (zip with ZipCrypto and AES, tar, 7z, rar 4, cab, iso 9660). test/storage.py.

- **daftar v2.20.1** (2026-10-20, code alone, core 2.20) — assets/storage/bin/storage.py `keepings`: a folder's name
  lends its tree only a code that sets apart (a program's tree), as `inherit` reads it; a media class is read of a
  file's own name. A folder named `camera` made a security camera's recordings a phone's captured video.

- **core 2.20** (2026-10-20, daftar v2.20.0, human-ratified rule-change) — **a listing's inodes.** MINOR: nothing a
  garden could write under core 2.19 is refused.
  - formats.yaml: the reader `file-tree` reads a listing's `ino` and `nlink` where it says them: a name of an inode
    of more than one name is a `link`, held through the volume's one holding of the inode, an `inode`, given once.
  - crosswalks.yaml: `file-tree-inode` (the volume holds the inode's content once, its id `i` and its number) and
    `file-tree-link` (each name held `through` it); `file-tree-file` a file of one name.
  - core/readers.py (record by record and set-wise); bin/import.py (a statement whose row gives its id, set-wise).
  - assets/storage/bin/storage.py: `keepings` reads a content's policy code for a code a pattern suggests — a folder's
    name (a program's tree), the content's own name where it is a picture, a video or a sound (its media class, by
    `media-types`) — each name fitted once.
  - test/io.py.

- **core 2.19** (2026-10-19, daftar v2.19.0, human-ratified rule-change) — **the storage profile: keepings,
  risks, datasets, events, transfers.** MINOR: nothing a garden could write under core 2.18 is refused.
  - profiles.yaml: the profile `storage` (asset `assets/storage`), its table `keeping_properties` (disk, array, volume,
    place, offline, immutable, verified, key; array and immutable vacant), its table `risks` (none in the release: a
    garden's own, VOCAB.md `risks`, each `resolved_by` ways of keeping properties to a least count; `risk_form`), and
    the form `keep` (`covers`, `within`, `for`).
  - lines.yaml: `group` takes `gap` (a new group after a longer gap, a day spanning the whole of it); the operations
    `keepings` and `datasets`; a line's field `each:<path>`; the groupings `events`, `datasets` and `keepings`.
  - core/storage.py (the readings, pure); bin/reckon.py (the operations over a garden's statements and its stores);
    core/law.py (a garden's risks, a policy scheme's rows); assets/storage (README, bin/storage.py at a store's scale,
    bin/transfer.py and the walk `walk-transfer`).
  - MODEL.md (Storage), CHECKLIST.md, INSTALL.md (`blake3`), test/storage.py.

- **core 2.18** (2026-10-19, daftar v2.18.0, human-ratified rule-change) — **two names of one inode, a tree's
  manifest, a volume in a content.** MINOR: nothing a garden could write under core 2.17 is refused.
  - verbs.yaml: `hold` takes `through` (a statement): the holding a name holds its content through — each name of an
    inode through its volume's one holding of that inode, the room it takes, counted once.
  - formats.yaml: the format `checksums` (the checksum lines of `b3sum --check`, as RFC 8493 writes a BagIt manifest),
    read and written, read by the reader `file-tree` and the crosswalks file-tree-volume, -folder, -file and -content;
    a tree's manifest is its files' lines sorted by path, and a dataset the content of a tree's manifest, named by its
    BLAKE3 (core/formats.py `manifest`, `blake3_hex`).
  - kinds.yaml: a `volume`'s carrier may be a content — an archive, an image.
  - bin/store.py: a relation that grows a role adds its column, its index where the role names a statement or a
    being, and its shapes for a reader with no law.
  - test/io.py, test/store.py, test/core-cases.yaml.

- **core 2.17** (2026-10-19, daftar v2.17.0, human-ratified rule-change) — **a pattern takes a part of a name, a row
  suggests alone, a counter outgrows its width.** MINOR: nothing a garden could write under core 2.16 is refused.
  - profiles.yaml, the form `pattern`: `match` (`whole`, `part`, `word`: how much of the text the template takes) and
    `only` (`suggests`: a row read for what it suggests alone, of which `fit` makes no group); lines.yaml: a width
    written `4+` is a least width.
  - registries.yaml: `code_pattern` checks a code of a `fetched` scheme where the machine holds no copy of it;
    `media-types` states its form (RFC 6838's names).
  - tools.yaml: `group`, the verb of bin/group.py (`daftar group`).
  - test/group.py, test/core_standards.py.

- **core 2.16** (2026-10-19, daftar v2.16.0, human-ratified rule-change: a correction of the row `quicktime-movie` as
  ratified for core 2.15, "Fold both into v2.15.0") — **a video's moment imported.** MINOR: nothing a garden could write
  under core 2.15 is refused.
  - crosswalks.yaml `quicktime-movie`: `given` names the role it fills inside the statement (`by: unknown`), as every
    row's `given` does, and `self: of`, since a `produce` with no field naming its maker leaves two required roles; as
    released in 2.15 the row could write no statement.
  - Code: the exiftool reader gives each record its crosswalk's model (`movie` for a video's header) and keeps
    `SourceFile`, which it finds each content by, as its own and no field; an account names a serial read as a number
    as written; bin/group.py `classes_of` (a being's codes in each class scheme, and whence), printed by `group of`.
    test/group.py: accounting's category of moves as a grouping, in a garden that keeps accounts; test/io.py: a
    video's header imported, a header of zeros a clock never set.

- **core 2.15** (2026-10-19, daftar v2.15.0, human-ratified rule-changes: the design of programme item 3, groupings —
  the registry in both places, a member read and never written, `groupings`, the board's findings 2–4, media types
  fetched from shared-mime-info; and three found on the way: an older Canon's serial in its maker notes with a
  QuickTime row, a camera's unset clock, and one sense of "aspect") — **patterns, classes and their previews, one
  engine.** MINOR: nothing a garden could write under core 2.14 is refused.
  - lines.yaml: the table `slots` (counter, number, date, time, hex, alnum, word, text, extension — what a name's
    template may vary in, a date checked by its calendar); the operations `fit` (members grouped by the pattern their
    text fits, the most specific row first, else by the shape mined from it; a counter's runs and gaps), `inherit` (a
    class scheme's codes: said, else inherited down `part` and through the folders that hold a content, unless a
    nearer word, an `apart` code or a misfit sets the member apart, else suggested) and `shared` (what several cursors
    reach by an aspect's relation); `select` reads a store's beings (`store: <name> | any`); a step may take an input
    for any value; the table `groupings` (name-series, day, root, names, passes; accounting's moves), each a reading of
    the law, judged as one; a result's `line`.
  - profiles.yaml: the knowledge profile's forms `pattern` (template, reads, case, extensions, calendar, suggests,
    grouping, marks, within, beside) and `class` (stands_for, apart); the view's table `aspects` (holds, carried-by,
    copies, in-backup, its-series, its-class; accounting's its-moves, its-category), the archetype `cursor`, a drawing's
    `aspect` and `cursor`. A garden's VOCAB.md may hold `groupings` of its own.
  - registries.yaml: the shipped scheme `name-patterns` (DCF's file and folder names, seed/knowledge/name-patterns.tsv);
    the fetched scheme `media-types` (freedesktop.org's shared-mime-info 2.4, never shipped; `fetch.host`, the provider's
    file where a machine installed it, read where none was fetched). formats.yaml: the reader `shared-mime-info`; the
    table `clock_epochs` (zero, QuickTime, Unix, FAT, GPS, a two-digit year's 00) and the conversion `moment` reading a
    moment within a month after one as a clock never set, `quicktime` beside `exif`. crosswalks.yaml: a field's `else`;
    exif-image reads `Canon:SerialNumber` where the Exif has none; the row `quicktime-movie`.
  - The law's older prose says "line" where it meant a line ("the time line", "the SEQUENCE line a repetition runs
    along"), so that "aspect" has one sense, the view's; the `dropped` record of today's `aspect:feasibility` names a
    place of the old law and stays as written.
  - core/groupings.py, the engine (templates, mining, fitting, lines, inheritance, clocks); bin/reckon.py applies the
    three operations; core/law.py judges a scheme's form by its own (`form_problems`), the groupings and aspects;
    test/group.py.

- **core 2.14** (2026-10-19, daftar v2.14.0, human-ratified rule-change: the merge's order, "each side's order", the
  carried fix of programme item 2b) — **a merge keeps a course's moves in the order they were made.** MINOR: nothing a
  garden could write under core 2.13 is refused.
  - MERGE.md §3: the merged statements are the base's in the base's order, then what each side added in the order that
    side wrote it, the side whose additions' forms come first going first; a statement both added kept once. §4: each
    key of a `details` both sides changed keeps the text a side wrote it in; a key written anew that would drop a
    comment is refused (core/merge.py).
  - bin/store.py: the check judges each store small enough whole, beside git, even beside a large one; the rules that
    span stores by queries over them all. `Store.loading`: a large load makes its relations' indexes once, after the
    rows are in, and a load cut short is healed when the store is next opened to write.
  - bin/import.py: a crosswalk whose reader has a set form (the `file-tree` reader's, core/readers.py) runs inside the
    store's engine, one INSERT … SELECT a statement — the same rows as record by record, many times faster.
  - test/core_merge.py, test/store.py, test/io.py.
- **core 2.13** (2026-10-19, daftar v2.13.0, human-ratified rule-changes: the design of programme item 2b, its second
  release — one table of readers, and the other ways in and out taken in) — **one reader a source, wherever it is
  read.** MINOR: nothing a garden could write under core 2.12 is refused.
  - core/law/formats.yaml `readers`: the nine readers of a provider's table (registries.yaml's `fetch_shape`, retired)
    and the bank statements' five adapters (`home: accounting`) beside the three of 2.12; the format `text`, a
    provider's own syntax. core/law.py holds each reader to the formats it reads, and each fetched scheme to a reader of
    the table.
  - core/readers.py: every reader's code in one place; bin/fetch.py fetches and keeps, its readers read there.
  - core/formats.py: the `ics` writer (the view's calendars), the `csv` guard every CSV keeps (the view's tables), the
    `xml` guard (the bank statements' camt adapters).
  - `daftar import daftar` / `daftar export daftar` hand a bean's statements to a store and a store's rows to a bean
    (bin/store.py's import and export); `daftar import proposal` / `daftar export proposal`, bin/propose.py's read,
    take and make.
  - test/io.py: the one table against the code; the calendar; the garden's own through the doors.
- **core 2.12** (2026-10-19, daftar v2.12.0, human-ratified rule-changes: imports and exports, one machinery — the
  formats, one table of readers, the conversions; the crosswalks read both ways; the flows `store-stated` and
  `store-derived`; the tools `import` and `export`) — **every format in and out of daftar through one machinery.**
  MINOR: nothing a garden could write under core 2.11 is refused.
  - core/law/formats.yaml: `formats` (tsv, csv, json, jsonl, sqlite, xml, xlsx, yaml, ics, proposal; vcard, mbox and
    parquet vacant), `readers` (`file-tree`, `copies`, `exiftool`), `conversions` (escaped, moment, decimal, form, part,
    coding, named, prefix). core/formats.py reads and writes them, none privileged.
  - core/law/crosswalks.yaml: a row that names its `format` and its `act` is read both ways (core/crosswalk.py
    `Carry`); the rows `fhir-r5-observation` and `dwc-occurrence` (the tables seed/knowledge/crosswalk-fhir-r5-
    observation.tsv and crosswalk-dwc.tsv, retired), `file-tree-volume`, `-folder`, `-file`, `-content`, `-copy`, and
    `exif-image`.
  - core/law/flows.yaml: `store-stated` (a document's lines into a store, said by it), `store-derived` (what a tool
    derives, kept in a store).
  - bin/import.py and bin/export.py (`daftar import`, `daftar export`); bin/crosswalk.py keeps its commands, through
    them. bin/store.py: `bulk` adds its act to a row kept already; `escape` is core/formats.py's.
  - test/io.py. The first of three releases of programme item 2b.
- **core 2.11** (2026-10-18, daftar v2.11.0, human-ratified rule-changes: runs into daftar; the tool family `run`) —
  **every job a tool starts, a course on the standard walk, kept in the store `runs`.** MINOR: nothing a garden could
  write under core 2.10 is refused.
  - `bin/run.py` (`daftar run`): start, list, show, wait, stop, tail, adopt, find, export, progress, reconcile, setup;
    a Python API (start, holder, task, begin, passes, Run). A run is held by (boot, pid, start ticks), in a freezer
    cgroup of its own where there is one, stopped whole; one supervisor per run; keys as flocks; masking of secrets.
  - Its registry is the store `runs` (core 2.10): a run's course a `be` on `walk-run`, each step a `move`, statements of
    the being it acts on, known by the run's own `make`; what only the machine needs, that being's detail `runs.<run>`.
    Kept with a rollback journal, readable by others: a page of another user reads it with read permission alone.
  - `run setup` writes the walk `walk-run` into a garden's mappings (it asks first for the kind `procedure`), and checks
    one already there against the standard's steps.
  - bin/store.py: a store opened read-only (`readonly`), its relations' columns read from the file without the law; an
    index on each relation's ids and on what names a statement, for a new relation.
  - test/run.py. The third and last release of programme item 2.
- **core 2.10** (2026-10-18, daftar v2.10.0, human-ratified rule-changes: the store; the pointer `store:<kind>:<id>`;
  the kinds `volume`, `folder`, `content`; `hold` takes `as`) — **what git cannot carry, kept as daftar's own
  statements; one universe of beans and rows.** MINOR: nothing a garden could write under core 2.9 is refused.
  - The store: statements kept off git as rows, on the host that keeps them (core/law/layers.yaml `store_shape`; MODEL.md,
    The store). A being has one id wherever it is kept, and its statements are the union of every keeping, as a set. A
    row is a statement in the law's grammar, one relation a verb, and names the act that knows it; given no id, it is
    named from its form. A host declares each store in its bean, `details.stores`; SQLite is the one form today. A name
    in bytes is written `escaped`. A store keeps no sealed material, and a statement leaves it with its removal recorded.
  - The pointer: a bean names a being kept only in a store `store:<kind>:<id>`, one of its statements
    `store:<kind>:<id>#<id>`; the gate checks its shape, kind and nature, and never reads a store.
  - The flows: `store` is a source of the flow law; the method `keep`; a row exported into a bean is known by a `derive`,
    and one copied by hand is refused.
  - The kinds `volume`, `folder` and `content`, and `hold`'s `as`: a file is a folder holding a content under a name.
  - `bin/store.py` (`daftar store`): list, open, get, query, check, export, import, put, gone, series — rows judged as
    the gate judges a statement; the check over git and the stores whole by the engine while small, by queries when
    large. test/store.py.
  - The second of three releases of programme item 2; runs as daftar's own follow.
- **core 2.9** (2026-10-18, daftar v2.9.0, human-ratified rule-changes: a `blake3` namespace beside `sha-256`; `make`
  gains `from` and `through`) — **a content named by the digest its tool computes; a copy made from what it copies.**
  MINOR: nothing a garden could write under core 2.8 is refused.
  - `blake3`: the BLAKE3 digest of a content, its 256 bits in lowercase hexadecimal, given once. One content may carry
    it and its `sha-256` beside it: BLAKE3 where a storage tool keeps and compares contents, SHA-256 where a content
    crosses to others.
  - `make` takes `from` (the statements it made a thing out of) and `through` (the tool): a copy is a holding (`hold`)
    made from the holding it copies, through the copier. No `copy` verb.
  - The first of three releases of programme item 2 (the store): the store itself, and runs as daftar's own, follow.
- **core 2.8** (2026-10-14, daftar v2.8.0, human-ratified rule-changes: a page field that is a reading of the being its
  sheet shows; a line for each party beneath an account that holds parties; shares of an agreement; the week as day
  timelines) — **a person's account, read where the person is; shares said once for an agreement; a week read for its
  hours; what others owe a person reaching them.** MINOR: nothing a garden could write under core 2.7 is refused.
  - A person's account: a chart's account that holds parties (a persons' current account) draws a line for each person
    beneath it, each opening their own ledger, and a line for its lines that name nobody; its ledger names each line's
    person and why the line is there (a share, a payment, what is owed back, what a clause asks), in the reader's words,
    never an English memo. A page field may be one of the page's readings, given the being its card shows (`fields` …
    `reading`): the books' step with `party` gives a person's account, so a person's sheet says who owes whom and lists
    their lines. Where the books and the agreements read a person's account otherwise, the books' table says so. A
    booking to an account that holds persons names the person, or the books' walks refuse it; a line naming nobody
    waits for one (open items, `awaits: party`). The books are read once per version of the garden a process holds.
  - Shares of an agreement: a `bear` of the agreement itself (`of: self` in its bean) bears each payment it holds that
    names no bearers of its own and pays none of these — a transfer between the parties is no cost they share. One
    reader, core/shares.py, holds it for who owes whom, the books, the gate and a page. A sheet draws a payment's shares
    as one line — each bearer's fraction (1/2, never 0.5) and amount, where the shares come from, who then owes whom —
    and the share form opens with the shares as they stand, each row's part read as it is filled; shares that add up to
    the payment are amounts.
  - The week as day timelines: each day a column of its hours, the hours the week's own, what takes them a block at
    them, overlaps side by side, what is kept in view at a time in a narrow lane beside them, what has no time under the
    day's label, today's column the hour it is now; on a narrow screen, one day at a time. The month keeps core 2.7's
    cell.
  - Leads for the creditor: an obligation falling due is a lead for whom it is owed to as well as for who pays it.
- **core 2.7** (2026-10-14, daftar v2.7.0, human-ratified rule-changes: an attendance that says it does not take its
  hours, `transparency`, a row of iCalendar's TRANSP; and a page action's list given row by row beside another,
  `beside`) — **a garden held in its daemon's memory and answered from it; a calendar's day drawn as the hours taken
  and what is kept in view; a card's purchase shared from one form; the view's numbers, lists and words for their
  reader.** MINOR: nothing a garden could write under core 2.6 is refused.
  - Speed (not a rule-change), asked by the operator for answers in under a millisecond:
    - `Garden.read` holds a garden per version of its files — each document's stat, GARDEN.md's, git's index and HEAD —
      a document changed read again alone, a racily written one judged by its bytes; each reader is given a copy of its
      own over beans never changed, which `DAFTAR_HELD_CHECK=1` proves; a reckoning's views made once per version
      (#216). One of a garden's pages, 9.9 s before, 0.25 s.
    - daftard (daftar-hub) holds each page's answer per version and answers from memory, and runs one daemon per
      garden, kept by the machine's (its own release).
  - The calendar: `attend` takes `transparency` — `opaque`, taking the hours of those present, as every attendance did
    and does when it says nothing, or `transparent`, kept in view with its hours free; the `room` rule holds a
    transparent attendance in neither of its halves. A day's cell is its width shared among what takes hours, each by
    its minutes, opaque, earlier first along the reader's line; what is kept in view laid below its label, the day's
    height divided among them; the label's title the day in the reader's other calendars.
  - The books: a page action's input may stand `beside` another list of it, both drawn as one table, a row each, and
    handed to the tool aligned; the books' walk `share` writes who bears a payment's cost, each in whole parts, from
    one form listing people with a share each, in place of whoever bore it before.
  - The view: a page's new-being button is «+» and the kind, its whole name its label; a summary being edited takes
    its field's width; money is shown at its currency's places, rounded half away from zero and marked, the exact
    amount kept in every sum and given in the mark's title, proportions as the fractions they are; a reading's table
    sorts by each column, by what the cells hold.

- **core 2.6** (2026-10-14, daftar v2.6.0, human-ratified rule-changes: a held record opened only by a grant that
  names it, #184; held records written from a page and a person reading what is held of them, #192, #193; the books —
  a chart held to its form, a booking a move, its reverse, a match — with their Persian names confirmed, #190, #191; the
  books read and a period closed as a pin, #194; a reader's way of reading as a bean, #200; the books drawn as a table
  over a chart's codes, the operator's choice of 2026-10-13, #201; an action's inputs as a page asks them, #202; the
  meaningful optional inputs, #204; a save stamped to the second, #209) — **the books are kept, read, drawn and worked
  from a page; what is held off git is opened by name; and a save no longer waits for the minute to turn.** MINOR:
  nothing a garden could write under core 2.5 is refused.
  - Held records:
    - What is held off git is opened only by a grant that names it (#184), written from a page in its words and never
      into git (#192), and a person reads their own name and contact, not their id (#193).
  - The books (the accounting profile and its asset):
    - A chart of accounts held to its form; a booking a move from one account to another; its reverse in the reverse
      sense; a match (#190), «تطبیق» and «جهت» (#191).
    - The books read from what moved — trial balance, ledgers, opening — and a period closed as the reading pinned at a
      commit (#194); a payment a clause asks is no payment made (#186).
    - Their operations are walks: book a payment, write a journal entry, reverse, match, close, import a statement
      (ISO 20022 camt.053/054, OFX, MT940, a bank's CSV by a declared mapping) and set up (#198); several payments to one
      account in one plan (#207); a document recorded by mistake taken out with what names it, and an account of the
      chart added or changed (#205), with what the garden kept beside it in `details` (#210); a file a page gave, an
      amount in any money unit the garden's law holds, a mapping's unknown day form refused by name (#208); booking a
      posted line again names the act it takes out (#203).
    - Drawn as a `table` over a chart's codes: an account a line, debit before credit along the reader's line, each by
      its name in the reader's language, with its ledger (#201).
  - The view:
    - A code of a scheme is drawn by its name in the reader's language (#185); what went between gardens names every
      garden and being that went (#187).
    - A run is started from a page with what a person gives it, its plan shown, then ratified (#188); a plan that is a
      write is said, ratified, written as shown and read back (#189); an action's inputs are chosen among a reading's
      members or a scheme's rows, several, filled from the row, a day or a file kept off git (#202), and an input may be
      left empty where its walk gives the emptiness a meaning (#204); a run its walk refuses before any step is answered
      is refused in the walk's own words (#206).
    - A reader's way of reading is kept as a bean, to keep or to carry, and back, losing nothing (#200).
  - Time:
    - A save stamps the clock's reading to the second, true to the minute's discipline: a bean saved again within the
      minute no longer waits for it to turn (#209). A page's booking, start to done, went from minutes to seconds.
    - A grant's days, and the day a moment falls on, are read in the garden's zone, and so is what is due to be erased
      (#211).
  - Speed (not a rule-change): the gate reads YAML with libyaml where it is installed, asks for held records in one git
    process and its own Python, checks the law once per version and builds the room graph once (#212). The whole list
    of 67 suites runs in about four minutes, from about thirty.

- **core 2.5** (2026-10-12, daftar v2.5.0, human-ratified rule-changes: the law's words in Persian, confirmed by the
  operator, #141; a handplace's pages, under the view-handplace design ratified 2026-10-11, #152; the sheet in its
  reader's words, each reader's way of reading and the places fetched from GeoNames and OpenStreetMap, ratified
  2026-10-12, #155, #158, #157; the room rule, "Law change now", #165; the walk tool, "Ratify #168"; a garden's own
  crosswalks, "Ratify D1b", #177; the time-off type and a grant's window, as recommended on the shadow's decisions,
  #179, #181; one reader of what is in force, approved, #180) — **the handplace is its pages, read in each reader's
  words; places are fetched and a room is told from an area; and what is in force is read once.** MINOR: nothing a
  garden could write under core 2.4 is refused.
  - The view (the handplace):
    - A garden's handplace is its page beans, several in its order, and a table of a reading needs no module (#152).
    - The law's words a page shows are named in nine languages; Persian is confirmed and the other eight are proposed
      (#141). A sheet shows each fact by its page's word, with no id, in the reader's calendar and digits (#155).
    - Each reader keeps their own way of reading, one BCP 47 tag kept with their account on the host and never in the
      garden (#158), written atomically (#172).
    - On a sheet (not rule-changes): a form's value drawn by its entries, such as a clause's day and repetition or a
      payment's settlement (#145); a being's details, kept whole (#147); its tags as a set of words (#148); a queue's
      leads and a timeline's sessions in the reader's language and calendar (#144); a held person's name and contact
      opened only to whom they are opened by name, by the host that keeps them, while their consent stands (#149). The
      runtime escapes as `widgets/safe.js` does (#160).
  - Places:
    - GeoNames' and OpenStreetMap's places are fetched a country at a time, and a GeoNames feature is a position beside
      a map's element (#157). The place widget suggests as typed, the garden's own places first, and never sends a
      whereabouts (#159); an area picked where a `be` says nothing of how it places is placed `as: place` (#166).
    - Two bodies are not in one room at a point, but an area holds many, and each place system says which it names
      (#165): two people placed in one city are no longer refused.
  - Walks and their tools: the tool side of a walk is in the release once, and a tool keeps only its own steps (#168).
  - Crosswalks and what is in force:
    - A garden's own crosswalk rows in VOCAB.md, in the core's form, read by the one reader beside the standard's
      (#177).
    - Odoo's time-off type (`hr.leave.type`) is a crosswalk row: an absence says which allowance it uses, and a row may
      select what reaches it (`reached`) (#179).
    - What is in force is read once, in `core/inforce.py`: a path reads only statements that hold, and a crosswalk row
      may name statements in force as its records (`statements`, `named_in`) (#180).
  - Grants: a grant may hold only in a recurring window (`window`), read at a moment in the garden's zone, and a
    recurrence's place may carry a time of day (`5T17:45`) (#181).
  - Tools, tests and guards (not rule-changes): a notice is read in the law's units (#154); one terminal escaper (#153);
    a crossing keeps what its reading saw, in words (#156); one reader of a garden's pin, which also reads a GARDEN.md
    holding a byte that is not UTF-8 (#161, #171); one atomic write (#163); `bin/dmupgrade` ends adoption and a move to
    a release one way (#164); one walk for the lines inside a block scalar (#167); suites leave nothing in /tmp (#169);
    `bin/where` resolves a position written with its system (#173); the bean splitter's vectors, a byte-order mark
    included (#162, #174); the view bundle deploys what the monitor's settings say (#170); a reading's detail reaches git
    with the crossing's note (#175); `daftard` and `ups` are public words, and the examples take names no garden gives
    (#176, #178).

- **core 2.4** (2026-10-11, daftar v2.4.0, human-ratified rule-changes: the units ladder, "yes all recommended", and
  each PR read by the operator, "yes merge all four as CI passes", #138, #140, #142 and #143; the seventh role's word,
  "yes make it ὡς", #146) — **four more standards' codes read as the law's units, and the role `as` named for
  Aristotle's ὡς.** MINOR: rows and schemes added, nothing a garden could write refused.
  - Units (#138, #140, #142, #143), each through the form of core 2.3 (`units_crosswalk_form`), each held fetched and
    crossed by daftar's own pairings in `seed/knowledge/`:
    - IFC 4.3's measure types (63 of 92 to a kind, 26 vacant `universal`) and its SI units by prefix and name. A
      conversion-based unit is read by its exact factor (`bin/units.py --unit-of`), and a rounding meets no unit.
    - EPSG's units of measure: 22 of 95 cross, each held to the size EPSG states, and the rest say why not.
    - GS1's application identifiers, read with the decimal point their last digit places (`decimals: n`): 55 of 61
      cross, and an element string is written back as itself.
    - CLDR's unit names in English, Persian and Turkish. The release carries them (`seed/knowledge/cldr-units.tsv`,
      Unicode License v3), and `bin/units.py --name` gives a unit its name in a language.

    `core/law/units.yaml` gains thirteen units: `mm2`, `MPa`, the yard and the US survey foot, the square and cubic
    inch, foot and yard, the US gallon and quart, and the troy ounce, each in UCUM with an exact factor.
  - The seventh role (#146). `as`'s source is now ὡς, the way in which a thing is what it is said to be (Physics II.3
    195a: ὡς ὕλη, ὡς τὸ ἐξ οὗ, the law's `made-of`). Aristotle's ᾗ (qua) is kept in the source as the case where the
    capacity a doer acts in is meant (Physics I.8 191b4; Metaphysics Γ 1003a21). Of the 21 verbs that take `as`, two
    or three give a doer's capacity, and the rest give the way of the relation, which ᾗ cannot say. The role's meaning
    and every check are unchanged.

- **core 2.3** (2026-10-11, daftar v2.3.0, human-ratified rule-changes: the view-handplace design's §12, ratified
  2026-10-11 as recommended, #132; the units ladder, "yes all recommended", #130 and #137; the unified-tools design's
  P5.4, #133 and #135; each PR read by the operator, "I've read the PRs all are okay") — **one sheet per being, a
  standard's codes read as the law's units, and a foreign system's people and leave read from statements.** MINOR:
  forms and rows added, nothing a garden could write refused.
  - The view (#132). `core/law/profiles.yaml` `archetypes` gains `queue` (what waits for the reader), `timeline` (the
    members of a reading at their moments), `flows` (who owes whom, or what went between gardens) and `sheet` (one
    being, the one place it is changed), each declared whole and vacant (`universal`) until a garden draws it. A
    drawing may name the orders it runs on (`axes`, each a row of `orientations` that runs on that axis), its reach
    (`span`), its `layouts` and `nodes`, the kinds a reader may make (`new`), and `writes` a verb of the law with
    `preset` roles. A page whose drawings are all engraved names no module, and a card may show a sealed statement
    through the host that keeps it. The rule `profile` says so: an order on an axis its row does not run on, a verb the
    law lacks, a role its verb does not take, and a sheet whose page names no `fields` for its kind are refused by
    name. The renderers are among the served page's own scripts, allowed by their hashes, and its readings are scoped
    by the viewer's grants, as the rest of the page is.
  - Units (#130, #137). `units_crosswalk_form` (`core/law/registries.yaml`) crosses any standard's code list into the
    law's rows — a unit, a kind, a line, a system's positions or cells, a shape — or says why it does not, `vacant:
    universal` where the law will hold the kind. A code may be read through its provider's axes, and a line named on
    one axis wins over a quantity or a kind named on another: an ordinal judgment is a position, never a quantity. Its
    first occupants are UNECE Recommendation 20 (179 codes cross, seven to nothing with their reasons) and LOINC, read
    through its terms' property and scale (121 of 212 properties cross, 31 vacant), each held fetched; `{pair}` and
    `{set}` join the counts. `bin/units.py` reads a value by its code, writes the law's back with its code, and judges
    one against what a code says.
  - Crosswalks (#133, #135). `core/law/crosswalks.yaml` gains Odoo 17's `hr.employee` — the employment, with what is
    the person's own read through it and the private tab's three fields `held`, read only from sealed statements — and
    `hr.leave` — an absence placed over its days that uses an allowance of an employment, its state read from its
    course on the walk. A path runs through beans, a filter may name alternatives, and the reader gains `position`,
    `many` and `stands`.
  - With it, and no change to the law: the view after the security audit's remaining findings (#131); routines — what a
    machine runs, when, what it waits on and what proves it (#134); a drawing's title escaped once (#108); one agreement
    exchanged again and again by `bin/propose.py` (#109); the site's blend (#127); the gate's stamp from named time
    servers in CI (#128); the merge driver installed from the main tree (#129); a case's resistor stated as a quantity
    (#136).

- **core 2.2** (2026-10-11, daftar v2.2.0, human-ratified rule-change: the direction design, ratified 2026-10-10 —
  "Yes, ratify it", #125) — **a drawing keeps the frame of what it draws.** MINOR: a table added to the view profile,
  nothing a garden could write refused. `core/law/profiles.yaml` `orientations`: a row an order the law knows — the
  ordinal line, the taxis, time, a routine, a flow, a walk, the ladder, a magnitude, a place, depth — saying on which
  screen axis it runs, which way, whether it follows the reader's script, and the commands a key means for it. A
  sayable (a page, a timeline, a flow) runs from the start of the reader's line to its end and turns with the script;
  a body (the ladder, a map, a magnitude) keeps its own frame, never mirrored. `assets/view/lib/widgets/direction.js`
  is the one module that reads the rows — axes, keys named by meaning, glyphs, swipes — loaded by the view's page,
  daftard's pages and the site; the view's flows draw their arrow as the glyph of `next`. The profiles' tables are
  held to their forms by the gate, as the standards' tables are.

- **core 2.1** (2026-10-10, daftar v2.1.0, human-ratified rule-change: the unified-tools design's P5.3, on the
  operator's word "go ahead with both", #121) — **a foreign system's records read from statements.** MINOR: a law file
  added, nothing a garden could write refused. `core/law/crosswalks.yaml`: one row a model of one series of a foreign
  system, which beans are its records and where each field is read — a bean's title, a role of one of its own
  statements by a path, a given value, or the record of another model the path reaches (`inverse`, `chain`) — the
  mechanism of FHIR's StructureMap and Darwin Core's mappings. Its first rows: Odoo 17's `res.company` (an organisation
  someone represents in the garden) and `hr.department` (an organisation whose `part … of` reaches a company).
  `core/crosswalk.py` is the one reader, so daftard's answers to Odoo's own client and any other reader agree.
  With it, the view and the hub after the security audit of 2026-10-10 (#123), no change to the law: the view runs a
  changed drawing module or release only when a person starts it again (a health check starts no work), its audit log
  is read as the page's grants allow (a viewer their own rows, the gardener everyone's), its connections are bounded (a
  request timeout, 64 at once), and a CSV cell a spreadsheet would run as a formula is written as text; at the hub a
  captured view of another program (`captures/views/`) is code, changed only under `ratify:G`.

- **core 2.0** (2026-10-10, daftar v2.0.0, human-ratified rule-change: the unified-tools design, ratified 2026-10-09,
  and the operator's word on each part, the pull requests #110–#118 merged on it) — **what a value is to a reader;
  every peer a judge; the dimensions on the ladder.** MAJOR, by this file's own measure: it refuses what a garden could
  write before — a kind at a step the ladder no longer has (rock, organ system, biosphere, installation, corpus), and a
  quantity stated of what cannot bear it (rule `weight` became `bearer`). Every garden known to this repository passes
  it unchanged. Proposed as core 1.1 while it was MINOR, and named 2.0 when the ladder made it otherwise.

  **What a value is, and what a stamp, a code and a name are held to** (#111). The values tree (`core/law/values.yaml`):
  what each value is to a person who reads, shows or types it, beside how it is written, rooted in the core's shapes,
  checked whole. No bidi control character (Unicode's Bidi_Control) in a code or in a name a namespace gives (Trojan
  Source); free text keeps its own. Eight namespaces — `ror`, `wikidata`, `orcid`, `ifc-guid`, `dicom-uid`, `gs1`,
  `tr-tckn`, `ir-national-code` — with `namespace_shape`: a check digit checked by a well-used validator
  (python-stdnum, the standard library's uuid), never by a copy, refused where it cannot run; a government number kept
  only in the held store, refused written in a bean, judged by the store before it seals one. One flow row,
  `refusal-detail-served`: a refusal's detail served by the machine that holds it, never sent. The method `stamp`: a
  save stamps only from a clock within half a minute of its time sources (`bin/clock.py`), and writes nothing
  otherwise. `holding: fetched`: a scheme downloaded by each machine from its provider into a cache outside git
  (`bin/fetch.py`), ISCO-08 first. The hub takes a person's own signed labels on `refs/daftar/custom/<person>`, judging
  every commit the ref gains, and never counts one as the garden's. The view asset carries the values tree's widgets
  (`assets/view/lib/widgets/`): each value shown exactly, in each reader's digits, separators and calendar from CLDR,
  none privileged.

  **Every peer a judge** (#110, #113, #115, #116). A journal and a queue merge entry by entry, never by git's line
  union. A clone fetches each peer into quarantine and judges what it brought by the hub's own rules — the signature,
  the writer, the rights, the gate — before anything is merged (`hub.py receive`, `bin/sync.py`); a merge is judged for
  what it changed itself. A mailbox takes another garden's proposal by a key that can do nothing else, delivered until
  it is acknowledged, its receipts taken (`bin/mailbox.py`); a peer behind NAT dials out, and an always-on peer relays
  one loopback port to it (`bin/relay.py`).

  **What waits, and actions on the law's own walk** (#112, #114). Leads — a decision, a case at its step, an
  obligation within its notice, a failure a reading shows, an open session — are read from the garden each time, never
  configured or stored (`bin/leads.py`). A ratified action runs on daftar's own sequence machinery — a walk, a course,
  its moves: planned, shown, checked, ratified by a person, applied, verified, refused or rolled back with its reasons
  (`bin/act.py`). A person signs in by a passkey they hold, which the garden names (namespace `passkey`, #117).

  **The dimensions on the ladder** (#118). Each dimension stands on the step it needs and is held by what it may be
  stated of: time and length the frame's faces; mass and charge on the force fields; temperature on mass while an
  ensemble, held by a material; money on reason; information no dimension but a count held by what is carried, the
  carrier saying what it holds. Space-time is the gravitational field, the one field that is the frame; the force
  fields and, resting on them, the matter fields lie beneath the dot; each force binds twice (hadron, nucleus; atom,
  molecule); material is any bound step in number. A step is told by the organization it adds: five that added none
  are gone. One path, one statement: the law refuses a stand or a bearer another path already gives. 56 kinds, 155
  units in UCUM with exact factors (twelve with none, each saying why), the toman, the line `potential`, the Earth's
  GM, a vertical system's surface.

- **core 1.0** (2026-10-02, daftar v1.0.0, human-ratified rule-change) — **the core becomes the language, and
  std-vocab is retired.** Every fact is a statement — a verb and its roles (`by`, `of`, `through`, `to`, `from`, `at`,
  `as`) — known by an act that says who said, read, made or derived it; the law is `core/law/`, its own source, and
  this file, std-vocab's journal, closes with it. Built in thirteen parts, each a pull request (#91–#103 and this
  release's): the standards' tables out of std-vocab; the guides written in statements; the gate and the statement
  merge by the law a garden runs; the adoption (`bin/dmupgrade.py v1.0.0` translates a garden of std-vocab 32 in place,
  every value placed and counted, in one RULE-CHANGE granted history's moments once); every tool on statements, named by
  its verb; the forms of lines, measures, flows, profiles and the gaps; the suites, each retired promise held, gone with
  why, or ported. The law has twenty-one rules, each strict; today's gate's 91 checks are accounted for in
  `test/ported.yaml` (56 to a rule, 21 to the law's own proof, 5 to a tool, 9 gone with why). The decisions are the
  garden's spec, `daftar-core-spec.md` §1–§16, with each part's choices for the operator's veto in its journal.

- **32.1** (2026-10-01, human-ratified rule-change) — **the core arrives in every garden, beside the gate, and judges
  none yet.** The layer map places it: `core/law/*.yaml` in `law`, and `core/*.py` and `core/hooks/*` in `gate`.
  seed/LANGUAGE ships them, so a garden receives the core with v0.49.0 and an edit to it is a RULE-CHANGE. `core/`
  holds the minimal core's law as data: the face (seven roles, the shapes, the two figures, the order with its two
  frames and the line of the said, the crown, thirteen rules), the 35 verb rows, the kinds, levels and layers generated
  from this law, and the units in UCUM with the law's English names attached. It also holds its engine:
  `core/check.py` judges a garden written in statements; `core/translate.py` writes a copy of a 32.x garden in
  statements, with the count of every value as its proof; `core/commit.py` holds the commit's rules (the knowing act
  at the save's moment, RULE-CHANGE ratified, the adoption granted history's moments once). Built and ratified as
  daftar PRs #81–#88. MINOR: nothing that passed stops passing, and no bean changes. 32.x stays the law and today's
  gate the gate; a garden rehearses the switch on a copy, and v1.0.0 makes the core the language.
- **32.0** (2026-09-30, human-ratified rule-change) — **the base: the ladder from the frame to the crown, the life chain
  as vias, and ownership without facets.** From the operator's reading of the names ("a better form for base
  categorization … we need to make sure to inspect this as logical as possible"), inspected against Hartmann, Ibn Sina and
  Heidegger and ratified whole: "All ratified go through design in one release". MAJOR: every garden is translated.
  - **The ladder** (`complexity`, with `lines`): the frame, space∞time, one structure with two faces (`dimensions`
    time and length are its `face`s); the body's dot on it; matter; gravitation (rock, celestial body, and the
    planetary system and the galaxy, new); the living; λόγος, reason; the made. Each step says how it stands on another,
    `{ level, as: made-of | possible-on, while? }`, and a step's condition is a row of `conditions` (balance, اعتدال, for
    life; proportion for reason). A step that holds no body (`bodies: false`: the frame, λόγος) is no genos's `level`; a
    kind stands at it as its `rung` — a person's body is an organism, and a person speaks (`rung: logos`). The sayable
    stands on λόγος (`natures` `stands_on`). A part never stands above what its whole is made of.
  - **What holds from a foundation** (`foundation_rules`): every body has weight; a sayable being's own mass is refused,
    unless the attribute measures the bodies it stands for (`of_bodies`).
  - **The crown is one**: `theone`, the Necessary Existent (واجب الوجود), with two faces, `love` and `wisdom`. A being it
    holds says `owned_by: { crown: true }`; `theos` and `agape` are retired.
  - **The life chain is vias** (`via`, retiring `creator`): the beings through whom this one came to be, each a bean or
    `someone` of a kind reached through what is known (`through`, or `outside`). Strict: a living being's vias are
    living; a made body's and a sayable being's reach hands, a being at `logos`, through any tool whose own via goes on.
    Never demanded. Every chain ends at the Creator, `theone`.
  - **Ownership has no facets**: `owned_by` is one owner — `owner`, `contract`, `external`, `crown: true`, or `from` a
    parent (the inherited form, until now `via`). **The facets are ways of answering** (`responsibility`, the
    `facets` of care): before the law the owner answers unless another is stated (`answered_by_owner`), so a legal
    entry that repeats the owner is refused as a placeholder; a facet stands only on beings it applies to (`applies_to`:
    nobody runs a record). `facet_parity_with` is withdrawn; the `ownership` division is the `answering` division.
  - **How a being came to us** (`acquired`): the vendor or giver, how, the day, the agreement.
  - **Names**: 26 new items named by hand in the nine languages (93 in all); `material` renamed where it met the new
    line `matter`; the organ's English roots corrected (it is the capacity that has organs).
  - **The 32.0 step** gives each bean its one owner, keeps each answering entry that says something (drops a legal one
    that repeats the owner, and a facet on a being it does not apply to), writes `creator` as `via`, and gives a body
    whose hardware names its maker `via: [{ someone: person, outside: <the maker> }]`.
- **31.0** (2026-09-30, human-ratified rule-change) — **the root: the dot, the frame, the order of bodies, life, and
  the crown as the life chain.** From the operator's questions of the view's design: whether `empsychon` had been
  mistaken for a sibling of `soma` and `lekton`, and "we define dot, point, نقطه as undivisable being …". MAJOR: a
  nature is retired and every garden is translated.
  - **The natures are two.** `soma`, a being that takes room in space; `lekton`, a being placed in an order, a register
    or a habitat. `empsychon` is retired: a person is soma, an organism; an instance and a virtual machine are lekton.
    `natures` keeps each register's anchor family, and no longer routes a crown.
  - **`complexity`**, the order of bodies: twenty levels in four lines (matter, the living, material, the made), each
    naming what it `stands_on`. A genos of the nature soma names its `level` (a host a `device`, a person an
    `organism`); a part never stands above its whole.
  - **Life is each genos's.** Every row of `gene` states `alive_while`: while what it lives, and how that is known —
    measured, derived, said or always. `status` is the lifecycle it lives in.
  - **The crown is the life chain.** `crown` keeps `theos` and `agape`; `physis` and `logos` are retired, and
    `{ crown: agape }` is the one form. `creator` is the life chain's edge, with `via`, acyclic.
  - **An origin may say `alive: true`**: the provenance guard ranks by act, then by life, then by nature, so a person's
    word stays above a document's.
  - **A genos may refine its nature's anchor family** (`identity_policy.refined_by`): a person, a body, is established
    by logical anchors only.
  - **The frame.** `place` and `time` name each other; `dimensions` marks the frame's two; every place or time system
    states its `complement` (`stated`, `bearer`, `system`); `compound` joins space and time; GARDEN.md states its
    `zone`, where the chain ends.
  - **`division_form` and `divisions`**: a whole, its parts and their wholeness, in one form; the law's five divisions
    name the rule that judges each, and a garden's own is judged by the gate.
  - **The names layer** (`name_form`, `seed/names/<language>.tsv`): the law's words named in its readers' languages,
    siblings, for publication; never read for meaning. Its first seventy items — the root, the frame, divisions, the
    relations, the acts, the layers, the lenses and the garden — are named by hand in nine languages (English, Persian,
    Turkish, Ancient Greek, German, French, Italian, Latin, Arabic) with their roots, every name `proposed`; the gate
    holds the files to the form and the languages to one another.
  - **The view, from fact to eye** (the view design, ratified with it): a page states where it is shown (`located_at`,
    in the new `uri` place system, beside which `unix-filesystem`'s `<host>:<path>` never opens its path with `//`, a
    URI's authority); a drawing may state its `frame`, an aspect that is a line; a part may `open` a drawing
    of its own, or a boundary a detail of its drawing (the region at a larger scale; closed, the flows between two
    regions are one line a pair), and the lenses' limits are errors, counted outside the details; the being serving a
    URI is found by its own `endpoints`; the facts propose an operate shape (`view_archetypes` `frame`,
    `reads`). The kit records the fact an element stands for (`of`) and draws a part no fact states as `implied`;
    `view_engrave` lays a drawing out from a being's parts and pipes.
  - **Knowledge of the view's stack**: thirteen technologies join the catalogue (a `format` category among them), each
    checked at its publisher; `signals`, the names OpenTelemetry's semantic conventions publish, which a binding's
    `signal` names and a source adapter asks in its own language; `technology-daftar`, what daftar speaks, spoken only
    where its adapter and its suite are the release's.
  - **Surfaces, as adapters**: `assets/view/lib/surfaces/` — html (the one file), python (the served page), django (a
    fragment a framework renders) — each passing one conformance suite before `technology-daftar` says it is spoken; the
    page's own chain to the eye engraved on its reference tab.
  - **The sheet**: every drawing a sheet with a title block made of the ledger's facts, pens by what they draw, revision
    clouds around what the last commit changed; `view.palette`, the garden's own colours in day, night and print.
  - **The 31.0 step** translates each `empsychon` bean by its genos and each `physis` or `logos` crown to `agape`, and
    writes GARDEN.md's `zone` from `--zone` (or `DAFTAR_ZONE`); a local genos still `empsychon`, or a body with no level,
    is a person's to decide.

- **30.0** (2026-09-30, human-ratified rule-change) — **what a clause is for: an agreement's `over` keyed, and a clause's
  `over` naming the part it is for.** From queue-44: two purchases, one repaid in six instalments and one in four, which
  is which not said; seven runs of eight kept the counts in prose, and the one that kept them as data named owners it
  also said were unknown. The operator: "option 2 with over, raise the limit".
  - **`over`** is an open map, keyed in kebab-case like `parties`, `clauses`, `transactions` and `selections`; it merges
    by key. A field path into it goes through its entries: `over.*.thing`.
  - **A clause's `over`** is a key of it: the part the clause is for. Absent where the clause is for all of it, or where
    nobody has said — the question then in `open:`.
  - **The 30.0 step** keys each list entry by the id of the being it names, or by the first words of what it says,
    told apart by a number, keeping each entry's comment; paths into `over` are rewritten through its entries.
  - **seed/FORMS.md**: the phone loan becomes two purchases, one in six instalments and one in four, which is which not
    said; the page's limit moves from 17,000 characters to 17,700.

- **29.2** (2026-09-30, human-ratified rule-change) — **a refusal names where the word was meant to be, and the law says
  what an empty acceptance records.** From queue-44: a consent agreement right but for its empty `accepted` was refused
  eight times in words naming no bean and no party, and its writer ended by inventing a day. The operator: "all ratified
  go ahead".
  - **The consent refusal diagnoses** (F2): it names the bean the person's `consent` names and every agreement holding
    them as a party, says what fails there — not held, not a contract, not a party, declined, `accepted` empty — and
    prints the one line to write, `parties.<key>.accepted: { system: event-anchored, at: "after:<words.at>", unit: day }`.
  - **New is new, staged or not**: a person bean the commit before does not hold is refused by `--all` as by the save;
    `--all` had warned where the save refused. The refusal also says what `bin/dmheld.py person` needs to run.
  - **`empty`** in an attribute's record says what an empty or absent value records, where another rule reads it:
    `parties.accepted` records no acceptance, and so no consent. bin/dmforms.py shows it on every line that empties the
    position (rule 6), in place of 'empty unless said'; seed/FORMS.md's own prose says the same, and the page's limit
    moves from 16,600 characters to 17,000.

- **29.1** (2026-09-28, human-ratified rule-change) — **time is place's sibling; a working copy is a position; each
  profile in its place on the line.** The operator: "yes it take (does a meeting take someone's hour?) … fold
  workspace.at and check if view and other profiles occupies the right place".
  - **The rung `time`**, declared by `timing`: a happening takes the hours of those present at it (the event's
    `takes_time_of`: present, host), and one being present at two happenings whose spans overlap is refused. An
    invitation takes nobody's hour (RFC 5545's TRANSPARENT).
  - **`workspace`** names its `system`, and its `at` is in that system's one form, on the machine it names; its own
    pattern retires. bin/dmsession.py writes it; the 29.0 step translates a garden's working copies.
  - **The profiles on the line**: `endpoints` is a `location` that takes room — one port on one address is one
    listener's, refused when two beings bind it unless one lives in the other; `endpoints.system` and a view's
    `reference.system` take systems of place only. `links`, `reaches`, `treatments`, `knowledge` and the view's terms
    relate beings and place none; the code profile's trees are locations and the domain's registration an agreement.
  - **`dmpublic`** refuses, in what a range adds, a word the garden's own `PUBLIC-DENY` keeps out.

- **29.0** (2026-09-28, human-ratified rule-change) — **the line from place to location, and one capsule for a code:
  the five places a profile and the core said one thing twice, folded.** MAJOR: stored facts are reshaped, and
  `bin/dmupgrade.py`'s 29.0 step translates them where they are written, every comment carried to where its fact goes.
  The operator: "All 5 ratified … to make sure we are doing the most structural implementation possible, look if we can
  fold them through profiles, with a why check for the being of any of them"; and, of the third and fourth, a place
  (جا) as the ancestral definition of a being's placement and a location (مکان) as the more physical one, the line that
  orders them by abstraction, and whether a placement makes its host more limited.
  - **`placement`, the line**: `place`, the ancestor every placement walks up to, and its modes in order — `order`,
    `presence`, `habitat`, `location` — each saying what it `takes` from where it places a being: none, a share, or room.
    A term states its rung (`lives_in` habitat, `located_at` and `workspace` location); a shipped scheme, so the
    ancestor machinery reads it.
  - **`capacity`** on a host and **`takes`** on a placement: shares past a capacity are warned (a host may promise more
    than it holds), room past it refused, and the same room taken twice at once refused unless one is part of the other.
  - **`located_at.host`**: the being a position's frame belongs to — alone, the place known and the position not.
    `local-frame` states its datum, `host`; a new place system, **`git-remote`**, holds a repository as a client names it.
  - **`coding`**, one value type for a code with its scheme, `<scheme>:<code>`: observations, a stance's code, a step's
    process and its inputs and outputs, a channel's property, a relation to knowledge, a distribution. `scheme` retires as
    an attribute; no scheme is named as a genos.
  - **`identifier`** takes a code a published scheme gives what it classifies, as a coding: `isco_08`, `isced_f_2013`
    and `technology` retire as anchor keys.
  - **The code profile** overlays `located_at` with `role`, `scan_policy`, `stack`, `entrypoint`, and requires one on a
    codebase: `code_paths` and `git_host` retire. A tree of another code it is read beside is that code's location,
    reached by `depends_on`.
  - **The domain profile** adds `auto_renew` to clauses: `registration` retires into the contract it is — parties
    `registrant` and `registrar`, `timing.registration`, a `renewal` clause that falls due on the day the name lapses.
    Clauses gain their own `notice`; `words` gains `external`, a text held outside the garden; a cell may require one of
    several attributes.
  - **Profiles compose with the core's senses**: an overlay's attribute is the law's word, judged by the law's row.

- **28.1** (2026-09-28, human-ratified rule-change) — **analytic accounting, in the field's words, on the core's
  machinery; and every profile composes with every other.** MINOR: additive, nothing a garden holds changes. The
  operator: "we need to keep the law clean and define the field specific names to help existing users through
  profiles"; "ratified, but re-inspect our other profiles and go hunt of a general-law and profile lense sense merging
  opportunity then make sure a gardener can use all profiles when needed without data-duplication and conflicts".
  - **A profile may extend a core term** (`overlays`): attributes beside the term's, `sums` and `cells` after its own,
    and never an attribute the term states. The gate judges every profile against every other whichever a garden
    extends: no profile term named as a core term or as another profile's, no overlay rewriting the core, no two
    profiles adding one attribute to one term. A garden may extend them all. A key a profile adds, in a garden that
    does not extend it, is refused with the profile named and the command that extends it.
  - **`sums`** takes a list of rules, a constant whole, parts in another unit of the whole's quantity (converted
    exactly), and `per: {level}`: the parts grouped by the ancestor of the code each names, each group a whole; a group
    stated partly one way and partly another is refused.
  - **`apportion`**, an operation of the reckoner: each code's part of the members' amounts, by shares within a group
    or by amounts, summed per code or per ancestor at a level; exact, and with `digits: true` in the currency's cents by
    the largest remainders — the one rule for a split that cannot be exact.
  - **The `accounting` profile**: `analytic_distribution` on `transactions` and on `clauses` (a budget line) — entries of
    `{scheme, code, share | amount}`, a plan's amounts making the amount. A plan is a code at the first level of the
    garden's own scheme and an account one beneath it: one mechanism, and a new account a journalled row, never a law
    change. The field's words and where each is kept: seed/COOKBOOK.md, beside an ERP's.
  - **One sense, merged**: the analytic share was first a ratio; the gate's one-sense rule refused it, since `share`
    already means whole parts of a whole, a party's share of a cost. The analytic share takes that sense: 60 and 40 are
    three fifths and two fifths, and a plan's shares are its whole.
- **28.0** (2026-09-28, human-ratified rule-change) — **the ordinal line: a sequence that holds at no time.** MAJOR: three
  system choosers are narrowed to the dimension their meaning names, which can refuse a bean that passed. The operator:
  "absorb 2 x 2 as a sequence with two 2s summing a 4 as the whole sequence numeric value having two nodes", then
  "ratified just make sure we are not misusing the aspect dimension and other terms, look through catalogue for any
  candidates to be generalized with our new method".
  - **The `ordinal` aspect**: which in order — the first, the second — with nothing between two neighbours; no time and
    no place, so what lies on it holds at none of them. Its domain is `any`. Named for what its positions say: `count`
    is the law's word for how many, and an ordinal says which.
  - **The `ordinal-number` system**, of dimension `any`, `datum: line`, written tagged — `ordinal:2` — since a bare
    number is a port's and a geohash's spelling too: a position counted from the first of the line it
    is read on (`datum: line` is new), so it counts on every line — the second node, the third meeting, the fifth seat.
    A position standing alone lies on no line: a day, a `timing` moment, a place or an endpoint naming it is refused.
  - **A series on a counted line**: a series whose system's neighbours are counted states no unit, a grid strides by
    neighbours, and an ordinal number's position n neighbours on is `from` + n.
  - **A series' `whole`**: `{value, of, by}` — the value the series is as a whole, the channel it is made of, and how
    (`by`, a row of `aggregates`); checked exactly against the rows. Two times two: two nodes of 2, a whole of 4 by sum
    (and by product), 2 by count.
  - **`aggregates`**, one registry: sum, product, mean, min, max, count, first, last — read by a series' whole and by the
    reckoner's `window`, which gains sum and product (a product only of what has no dimension).
  - **`event-anchored` states its datum: `named`** — the position it names, its offset known only in direction (the
    operator: "isn't event-anchored going to be a new use of the latest machinery with new law?"). A position is an offset
    from a datum, and the datum says the kind: fixed, with a measured offset (`bp-1950`); the line's first, with a counted
    one (`ordinal-number`); or named in the position itself (`event-anchored`). The gate reads from the datum whether a
    position can stand alone — the long form of a day takes a system of time or one whose datum it names — where it read
    it from `dimension: any`.
  - **Narrowed**: `timing.system` to systems of time or of dimension `any`; `located_at.system` and `roots.system` to
    systems of place. Every garden known held only such systems there.
- **27.1** (2026-09-28, human-ratified rule-change) — **the permission square says its own name.** MINOR, no rule
  changes: 26.0 renamed the aspect `capability` `permission`, and the prose kept the old name in six places — the meaning
  of `clauses` (law), MODEL.md twice, the cookbook's agreement chapter, and the reasons for the square, for a clause
  on it and for why a risk is not one. Each now says `permission`. `capabilities`, what a being may or must be able to
  do, is a term of its own and keeps its name.
- **27.0** (2026-09-28, human-ratified rule-change) — **a day is a position, in either of its forms, and a moment is in
  time and place together.** MAJOR: a garden's own term typed `iso_date`, `date` or `date_or_moment` is translated by
  `bin/dmupgrade.py`, one typed `moment` is named for its gardener, and a garden's own metered system states its meter.
  Found by the local-model bench at v0.41.1, where a person
  who had agreed was refused as one who had not, because nobody said the day of the yes; and by the catalogue of the
  language (`daftar catalog --part value_types`): 29 attributes of 19 terms hold a day, and none could hold one nobody said.
  - **One position type** (the operator: "fold date and moment into one position type"). `date`, `moment` and
    `date_or_moment` are one value type, `position`: a position in time in any calendar, held to the unit its form is
    written at — a day, or a moment to the minute or finer with its offset. What the three said moves to the attribute:
    `in: { type: position, unit: minute }` holds a move and a pin to the minute, and the unit is what the save writes for
    `now` (`observed` and an analysis's `as_of` say `day`). The rest take a position at any unit: a yes may be written to
    the minute. The three are retired into it.
  - **The long form.** `position` names the term whose one entry it may be written as (`long_form: timing`), and
    so every day position of the law — `accepted`, `declined`, `agreed`, `day`, `due`, `since`, `created`, `expires`,
    `observed`, `found`, `resolved`, `retracted`, an analysis's `as_of`, an observation's and a move's `at`, a pin's — takes
    `{system, at, unit, by?, note?}` besides its short form, at the type's unit. It is the same position: its `at` is the
    short form, judged as that. It says what only `timing` could: a day placed by what it followed (`event-anchored`), who
    read it, a note. No bean changes; the attribute names stay, because the law reads them by name. A provenance's
    `as_of` is the save's reading of the clock, never a day nobody said, and stays as it is.
  - **An acceptance whose day nobody said is an acceptance** (E, ratified by the gardener): written long and placed by what
    it followed, it counts as consent where the agreement is one. The forms show it; the refusal of a person kept by name
    without consent names it.
  - **`iso_date` is retired** into `position`, which holds every day it held. No term of the law used it.
  - **`event-anchored` refuses a placeholder**: a neighbour in angle brackets (`after:<what it followed>`, as the forms
    show the shape) is no neighbour, and a copy left unfilled is refused.
  - One reader: `bin/dmcal.py` reads both forms (`written`, `shown`), and `Unplaced` says a day placed by its neighbours
    names none; the readers that reckon with a day — the ledger, what falls due, the reckoner, a course, the page's
    calendar — read the long form as the short, and say of one placed by its neighbours that it names no day.
  - **A moment says where it was** (the operator: "moments they have time and places together"). A `timing` entry, and so
    every day written long, takes `where`: one place position `{system, at, zone?, u?, note?}`, a place system's. Civil
    time is read from a place, so the moment carries the place its time was read from, in the same entry.
    `bin/dmwhere.py` reads a moment's offset against the zone in force there — from the machine's zone database, which
    is why the gate does not.
  - **A meter is the system's.** An aspect says what a length along it is measured in — `time` a duration and, from
    27.0, `place` a distance (`metered: length`); a system says whether it has one. The 24 calendars state
    `restrictions: { metered: time }` as geography states length; a system whose neighbours are metered and states no
    meter is refused, and one that states none is not metered — a stride in years along the rock record's counted line
    is refused. Where no system is named the aspect's word is read, and a stride along place names its system, since
    place has many lines and a stride walks one.
  - **No time is absolute.** Every calendar whose day begins at a local moment resolves through a place
    (`resolves_through: geographic`), as gregorian-civil did, and the gate asks it of any that states `day_begins`;
    `unix-epoch` states its datum, 1970-01-01 00:00Z.
  - Left out, parked: a fact that holds at every time (2 × 2 = 4). No position of the law holds a time for it, so a
    "does not apply" system would have no occupant; it is the fact's to say, not a position's.
- **26.1** (2026-09-28, proposed rule-change) — **a link's peer is mutual.** MINOR, no rule changes: `links.peer` says in
  its meaning what its reasoning always said — a link has no direction, and each end records the other — beside the
  `to` a reach and a treatment are directed at. The catalogue had read the two as one domain under two names; they are
  two relations.
- **26.0** (2026-09-28, proposed rule-change) — **one word for one thing, and the law held to its own shape.** MAJOR:
  names a garden writes change, and a garden crosses by `bin/dmupgrade.py`, which translates them. Found by the
  catalogue of the language (`bin/dmcatalog.py --findings`), and by a garden another maker's agent wrote, which showed
  where a cold writer had to improvise.
  - **`identifier`.** Thirteen terms — `person_id`, `contract_id`, `event_id`, `session_id`, `program_id`,
    `design_id`, `doc_id`, `service_id`, `org_id`, `product_id`, `manifest_id`, `instance_id`, `emp_id` — each named
    the identity given to one genos, and a new genos needed a new term. They are one term. A minted name already
    says its genos (`person:sam`), and must now say the bean's own; an assigned id says its home by how it is
    written; an issued one carries `issuer`. A genos may narrow the forms (`gene[].identifier_forms`): a person's is
    minted or issued, never a bare number someone assigned, and a session's is minted. Whether an identifier
    establishes is the bean's to say, as it already was for a document's and a manifest's; each nature's minimum of
    establishing anchors still holds.
  - **`permission`.** An attribute that takes a position on an aspect is named after the aspect, and the gate checks
    it on every term. `feasibility`, `necessity` and `confidentiality` already were; the aspect `capability` was
    taken as `permission` by three terms and `stance` by two. The aspect is `permission`, and so is the attribute.
  - **`to`.** A reach's far end was `target`, and a treatment's and a clause's were `to`. It is `to`; a link's
    `peer`, which has no direction, stays.
  - **`term_form`.** A term holds what the term record declares and nothing else. Twenty-nine keys no tool read —
    notes, forms written out, handling, directives — moved to the reasoning, under each term's path; four
    `canonical` restated their schema's `canonical_note` and went; `ip`'s became its `canonical_note`; `os` and
    `git_remote` took what a writer needs into their `meaning`. Three registry rows' prose went the same way.
  - **`registry_forms`.** Every registry declares its columns, each required or optional, and every row keeps them —
    the law's, a profile's and a garden's alike. A column that names rows of another registry says so there, with
    `acyclic`, `rooted` and its `why`: `registry_links` is folded into it. A protocol's `technology` is optional, so a
    protocol no catalogue lists (a vendor's own) is written without inventing one.
  - **A bean with no provenance is an error**, as one whose provenance lacks `src` already was: a fact that cannot
    say who said it is not a fact.
  - **`verbs` and `tool_families`.** One entry to every tool, `bin/daftar.py <verb>`: each verb and the family of what
    it is for (law, gate, write, read, measure, between, launch) are rows of the law, and the gate holds that each verb
    names a tool the garden holds. The tools stay where every command names them; the entry groups them.
  - Retired, each saying where it went: the thirteen id terms, `capability` (aspect), `stance` and `target`
    (attributes).
- **25.1** (2026-09-27, proposed rule-change) — **a private page shows its addresses.** MINOR, additive: `view.visibility`,
  `public` or `private`, absent meaning public, so a page that says nothing stays as it was. A public page is one that
  may be published, and no drawing on it shows an address: the rule was made for that, and 25.0 applied it to every
  page. A private page is read only by the viewers its host signs in, and a network map read there needs its
  addresses. At the understand lens each part shows its own in its box, the one the page's `reference` chooses
  from the being's own record, and the host sends it only to a viewer who may see that being, as it already filters
  the cards; a drawing's own text may carry addresses too (a segment's range, an egress line, a word's definition),
  which every viewer of that drawing sees; `dmview check` names an address that fits nowhere in its box. The understand
  lens's row says so.

- **25.0** (2026-09-27, proposed rule-change) — **what runs is authenticated, and code is the gardener's.** A
  release a garden upgrades to is checked before any of it runs: a signed tag against the keys the garden's own release
  names, `seed/RELEASE-SIGNERS`, which the law places in `law` beside what a release ships (`bin/dmupgrade.py`,
  `--expect <commit>` for a person who checked the commit, a confirmation at a terminal otherwise). A hub asks
  `ratify:G` for a change to code — a file of the `gate` layer, one a release keeps, a Python or shell file, the
  drawing module a page names — and takes a commit with no parent only when it is empty (MODEL.md). The git merge
  driver merges three ways (MERGE.md §8): what one branch changed or removed since the base and the other left stands,
  and only a position both changed differently is a disagreement. Special-category material a commit adds unsealed is
  refused, not warned: no seal made after the commit takes the value back (MODEL.md). An agreement's grant decides over
  its own bean and what a party who accepted it owns or is the record of, and opens nothing else (`grants`,
  `dmpass.shares`). The `version` order absorbs a release only into one that goes on at a component's boundary: `9`
  and `90` are two releases, a disagreement, where they merged into `90` unseen. A reading's step names a registry's
  row where the law says so — a `group`'s `system` is a time system of `anchor_systems`, read through the calendar its
  row carries — and `gregory`, which the cookbook wrote, is refused, naming `gregorian-civil`. `shared_identifiers` is a
  term (MINOR on its own): the `ip` term's escape named it and the gate refused it as undeclared, and a reused private
  range is told apart by each bean's `located_at` in `network-segment`, where it was an undeclared `scope`. A pass the
  save traces carries `distinct` beside `quoted` (`pass_metadata`): how many finds named one thing, so a person's words
  credited by a short word alone say the attribution is weak. The law's documents say what the law says: MODEL.md
  names `stated-in-document` and `courses`, MERGE.md the source order as it is derived; two `agent_directive`s state
  rules rather than address an agent; the versions, dates, measurements of one estate and incidents that twenty-six
  `meaning`s and `why`s carried are in seed/RATIONALE.md under each item's path, and `this garden` and `the operator`
  are said as any garden reads them, so the story bin/dmreview.py `story_in` finds in the law is none where v0.38.0
  shipped 56 (a `prediction`'s reason, one estate's expectation, is counted apart and is unchanged). The `ip` term's
  `authority`, which nothing read, is gone. And the note on the gap after 1.0 said git holds the four releases this file lacks; it
  does not: this repository's history begins on 2026-09-17 with the law at 8.2, so the gap stays a gap. MAJOR, because
  a garden that upgraded unasked from a network is now asked, and a writer's push a hub took, and a commit carrying a
  special value the gate warned of, are now refused.

- **24.0** (2026-09-26, human-ratified rule-change, parts ratified one by one as the release was built) — **the law
  learns quantities, reckoning, privacy, agreements, observations, place in time, where a fact came from, and one
  sense per name.** MAJOR. A quantity holds `count`, `unit` and one of `u` or `accuracy`, and nothing else (Q-3, D17);
  a sequence has `courses` and `series.placement`; forty-four reckoning operations with `mechanism_form`,
  `coefficient_form`, `pin_form` and `weighings`, run by `bin/dmreckon.py`. Privacy: `sensitivity` is derived, never
  said; the `held` layer keeps what may not be committed (`held_form`, `bin/dmheld.py`); a person who is not the
  gardener, not a peered gardener and not an accepted party carries `consent` (F2, the export policy on a person's
  root); `about`, `grants` and `dmpass.may`; an `emp_id` issued by an organisation names its issuer (N17). Agreements:
  a clause's `when` is a reading or `{said: <words>}`, never bare prose (N6); `falls_due.at`, `within`, `used_by`,
  `bin/dmacross.py`; `provenance_record.via` between gardens, a loop refused. Observations and hearings with
  `knowledge_scheme_form`, one finder over every scheme. Place and time fused: `datum`, `cells_in`, `boundaries_in`,
  `overlay`, the ICS chart and its GSSPs, `fixing`, `mobility`, place read at a moment. The `origin` facet: a fact's
  source is an act `{act, nature?, by?}`, the rank derived. The flow law: thirty-five closed rows, pointers checked at
  commit, the journal append-only in fact; `bin/dmlaunch.py`, `bin/dmhook.py`; the view host asks `dmpass.may` before
  every page, table, action and write. A step may carry only the keys the term `steps` declares (N11), and `note` is
  one of them, as 10.1 said it was: a record-like entry — a step and its ways on, a capability, a dependency, a
  weighing and its pairs, a move, a fix, a role, a volume, a grant, an endpoint, a link, a hearing's statements and
  ruling, a payment's parties and settlements, and 14 more — takes a `note`, so a remark never needs a key of its own.
  `senses`: a name has one sense across the law, and a garden judges its own findings in VOCAB.md. A comment in the
  law's front matter is refused (§9k) and moved to the garden's reasons. Crosswalks to FHIR R5 and Darwin Core. The
  fact tables and the FHIR crosswalk are CC0 1.0; the time zones are tzdb 2026d, public domain. MAJOR because every
  one of N6, Q-3, N11, F2, N17, §9k and `senses` refuses a bean the law before it accepted. `bin/dmupgrade.py`
  translates a clause's prose `when` into `{said:}`, byte for byte where it was quoted, and moves §9k comments; it
  LISTS, and moves nothing of, a quantity with other keys, a step with an undeclared key, a person without consent, an
  `emp_id` without issuer, and a name with a second sense, because each is a person's to settle.

- **23.1** (2026-09-25, a minor rule-change: the first body of the Leviathan, whose design the operator ratified) — **The
  layer map.** The law gains `layers`: where material sits and what stands on what. Five of its rows are daftar's own
  words, each on the one beneath (`beneath`): the manifesto, the law, the reasoning, the journal, the history; beside
  them the queue (`log/pending.md`, edited in place), the guide, the estate, the gate, and the places a garden fills
  itself (a person's words, an agent's work); and the places material comes from or goes to that are no file
  (instructions, the world, the clock, a model's own output, a request, a remote party, a public repository, another
  garden). `holds` places what every garden has, by patterns matched as `seed/LANGUAGE`'s are and case by case on
  every platform; no harness path is written into the law. The gate refuses a map it cannot read (a malformed row, a
  chain with two tops), a file two of the law's rows hold, and a garden's own rows added to the map.
  `standing` is promoted from a garden's own terms: it places what the law does not. The gate refuses an entry that
  places a file the law places elsewhere, a file two entries place in two layers, a doc not written in the one form a
  path takes here, and a doc naming a file the garden does not hold. A file in no layer is counted and shown by
  `bin/dmpass.py`, never refused.
  The RULE-CHANGE duty keeps what it had — every file a release ships, and VOCAB.md, GARDEN.md and the law — and gains
  what a garden places in `law` or `manifesto`, a pattern entry included, and the move of such an entry itself.
  The changelog leaves the law file for `seed/CHANGELOG.md`: it is journal, not law.
  A garden crossing into 23.1 drops its own `standing` term, the vacancy it declared on it, and any entry of its own
  that the law now places otherwise, each named, with its key, on the upgrade's `translated:` line; an entry that
  would take a garden's own file out of its law, and a garden term stricter than the law's, are left for a person.
  A garden's own term that states again something a standard term states is WARNED of: it replaces the standard's
  there, key by key. Making that a refusal is a major change, for a person to ratify. A garden's `journal.path` in
  VOCAB.md is warned of too: no tool reads it.

- **23.0** (2026-09-24, human-ratified rule-change) — **a day nobody said has its form, and the day of writing is the
  clock's.** MAJOR: a commit that passed under 22.0 can be refused. TWO CHANGES, ratified together by the operator
  ("Ratified and beautiful have them in the current pr"), after a local model recording four conversations in which
  nobody said a day wrote 121 days across 18 runs — each the nearest date in view — and five runs read past the gate's
  warning on the form a day nobody said takes. `anchor_systems` vacancy `event-anchored`: `reason: prediction` ->
  `universal` — the form every garden needs for a happening whose day nobody said, declared whole with the calendar
  positions `timing.system` occupies; a garden standing on it is no longer warned (the MINOR half: nothing that passed
  stops passing). `provenance_record.as_of: stamped` — the day of writing is the day of a journal heading the same
  commit adds, read from the clock and never typed, written `now` and stamped in its place by the tool that stamps the
  heading; GATE: a provenance record a commit ADDS whose `as_of` is not the day of a heading it adds (one it did not
  already hold) is refused, and so is one with no `as_of`, and a `now` left unstamped in any stamp position. A record
  is matched by what it is — (src, by, as_of) — not by where it sits, so a record moved into a conflict, out of one or
  to a renamed bean is not added; a record carrying ANOTHER garden's `garden` keeps that garden's stamp (this garden's
  own id is no exemption); the merge engine's own record (`src: generated-by-tool, by: dmmerge`) says `merged`; a
  garden's first commit is exempt as before. The journal tool, the save and `dmpropose take` stamp before they write
  the entry, and only the documents the entry names.
  No bean already committed changes: `bin/dmupgrade.py` moves the pins. With the release (not law): the forms are
  derived from the cookbook by the law — a said date shown empty with its meaning, `as_of: now`, no day in an anchor.

- **22.0** (2026-09-24, human-ratified rule-change) — **the law says what a being is in one tongue: its Greek.**
  MAJOR: every bean changes. The words for what a being is came from four traditions, and one misused its own — in
  Aristotle, metaphysics studies every being, not the ones that are not physical. RENAMED: the crown's root `god` ->
  `theos` and its branches `nature` -> `physis`, `logos` kept, `love` -> `agape`; the natures `physical` -> `soma`,
  `metaphysical` -> `lekton`, `living` -> `empsychon`, their meanings said in the Greek words and unchanged in
  substance; a bean's `kind:` -> `genos:`, the registry `kinds` -> `gene`, each row `- genos: <name>`, and a garden's
  `local_kinds` -> `local_gene`; the schema constructs `required_on_kinds` -> `required_on_gene`, `only_on_kinds` ->
  `only_on_gene`, `must_equal_kind_attr` -> `must_equal_genos_attr`, `entry_form_from_kind_attr` ->
  `entry_form_from_genos_attr`, and `bean_id`'s `kinds` -> `gene`; `identity_policy.minted.form_kind: kinds` ->
  `form_genos: gene` — a minted name is still written `<genos>:<name>`, and no value a garden minted changes. KEPT:
  the bean attribute `nature`, the registry `natures` and a genos's `of_nature`; and a mapping's `kind`, which names no
  being — a `kind` term says so, beside the new `genos` term. `retired` names every old word with the one that took its
  place, so a refusal says where it went. GATE CHANGES: a key retired on a bean is refused on a bean even where another
  document still declares it (`kind`, a mapping's); a nature, a crown branch or a genos's `of_nature` in a retired word
  is refused naming its Greek one; a garden's VOCAB.md still carrying `local_kinds`, a `kinds` registry restated or
  added to, or `form_kind`, is refused naming where it went, never left unread; `in: { bean_id: … }` takes `gene` and
  nothing else; `required_on_<registry>` and `only_on_<registry>` read their axis from the field the registry's rows
  are named by, since γένη is not γένος with an `s`. With the release: `bin/dmupgrade.py` translates a garden crossing
  into 22.0 — in every bean its `kind`, its `nature` and the crown branch its ownership ends in; in VOCAB.md
  `local_kinds`, a restated or added `kinds` and their rows, the schema keys and `bean_id` of its own terms, a
  registry or a nature they name, and a vacancy at a renamed position; in the garden's own RATIONALE.md, a heading
  keyed by a path VOCAB.md renamed — each found by the YAML node that holds it, comments and prose untouched, each
  document proved to parse to exactly the old one renamed, and all of it reported on the journal entry's
  `translated:` line; a mapping keeps its `kind`. Run again in a garden that crossed already, it translates what came
  in since still in 21.0's words — a bean added on a branch or a clone still at 21.0 — and its entry asks nothing; the
  git merge driver reads each side of a bean (never a mapping) in the words of the law its tree runs; and a garden's
  own code is never translated — each file of it that says a retired word is named on the `translated:` line.
  Germinate plants the gardener in the new words and takes
  `--gardener-genos` (`--gardener-kind` still read), as `bin/dmupgrade.py` takes `--gardener-genos` and
  `DAFTAR_GARDENER_GENOS` (the old names still read); every tool reads and writes `genos`, `gene` and the Greek
  natures, and a merge's seed carries its `genos`. The reasons, and every option that was put to the operator — the
  one taken, and why — are in seed/RATIONALE.md under `natures`. The suites that hold it: test/upgrade.py (a 21.0
  garden translated and passing its gate; a branch still at 21.0 merged into it, and what it brought translated),
  test/refusals.py and test/germinate.py (every retired word refused, naming its Greek one).
- **21.0** (2026-09-23, proposed rule-change) — **what passes between: persons, and gardens.** MAJOR. Until now the
  language described one gardener's world. The first garden kept by someone who had not written the language needed
  what it could not say: money, an agreement between two people, the person who keeps the garden, and a thing two
  gardens share — so its agreements sat in free keys under `details`, the person who keeps it appeared in it only as
  an outside party in prose, and a merge of it against a copy of itself saw two records as four. BETWEEN PERSONS: a
  `money` dimension and quantity whose units are the currencies Unicode CLDR publishes (`currencies`, a registry
  file), with no factor between two of them — a rate is an observation, never a law — and a count held to the
  currency's decimal places; a `ratio` quantity; an agreement as structure — `parties` (each with the day it
  accepted, or no acceptance on record: an offer is not an acceptance; merged party by party, so a difference about
  one party stays on that party), `words` (written, spoken or not yet put into words, and where), `clauses` (each a
  position on the `capability` square, with amount, due day, recurrence and condition, and `expiry` per entry that
  `unless` silences once met) and `transactions` (what moved, on which `day`, who paid, who bears it in whole
  shares, their parts summing exactly to the whole through the new schema construct `sums`, and each party named
  once among the payers and once among the bearers through the new `keyed_by`, their order carrying nothing). A
  count or a share is what was written: plain decimal digits, bounded in number so every reader holds them exactly;
  the loader reads a plain scalar as an integer only in plain decimal, so YAML 1.1's octal, hexadecimal, binary,
  sexagesimal and underscore spellings (`010`, `0x64`, `1:30`) are refused, never read as another amount. A day a
  calendar reckoned by rule does not have (`2026-02-30`, a thirtieth of a twenty-nine-day month) is refused, never
  moved. A balance is read from them, never stored, so `balance` is retired. `contract` names `ownership_form:
  [crown]`: it may end at the crown and be answered for by its `parties`, owned by none of them — or be owned by its
  author, as before. `document` and `event` are kinds, identified by `content_hash` and `event_id`, and a happening
  between people may end at the crown too, answered for by whoever hosted it. `recurrence_form.times` counts
  instalments. BETWEEN GARDENS: the manifest is judged as itself (`manifest`): each attribute in its form, the
  required ones present, `daftar_release` a release tag or `untagged <commit | unknown>`, and its `gardener` a bean the garden
  holds, of a kind the manifest admits — a person or an organisation; a garden grown to rehearse says so in `test`; a
  garden is a being (`garden`, anchored by `garden_id`: the commit it germinated from, which no one assigns and every
  clone shares), and the receiving garden marks one it knows to be a rehearsal with `test`, its own record, whatever
  that garden's proposals say; the anchor terms whose values a garden mints say `minted: true`, and
  `identity_policy.minted` gives a minted name its form, `<kind>:<name>`, and qualifies it by the garden that gave it
  (`<garden_id>/<kind>:<name>`), so equal bare names from two gardens are candidates and never fused — while a value
  of such a term in any other form (a package's name, a registry number, an invitation's UID) was assigned outside
  every garden, fuses as every anchor does, and is refused qualified; `provenance_record` declares the record every
  fact carries, `from` and `garden` included. AND: the ownership facets are a registry whose `depends_on` walk is
  checked acyclic and reaches `legal`, with `experience` and `financial` beside `legal` and `technical`;
  `entry_form_from_kind_attr` reads a list, which allows a form where one names pins it; `retired` lists what the law
  took back, so a refusal says where it went — the anchor attribute `scope` (said by the term and the name's own form
  now), `between`, `agreement_ref`, `conflict_rule`, `balance`, `attributes` (into `details`), the `facets` term,
  `values_consistent_with`, and the manifest's `seeds_from`, `created` and `models`; the Tier-0 vacancy
  `located_at.openness = unknown` is withdrawn, occupied by a real bean; and the positions 21.0 adds that no garden
  uses yet are declared vacant, `universal`. GATE CHANGES: a key YAML does not read as text — `on`, `off`, `yes`,
  `no`, a bare number — is refused, never crashed on (the transactions attribute is `day` for that reason); what the
  gate cannot read it refuses, saying where, never with a traceback; a local term named for a retired one says where
  it went; a `garden` bean anchored by this garden's own id is refused; a journal line a commit adds holding a
  character some reader takes for a line break is refused, so no line can carry a heading nobody stamped. With the
  release: gardens meet by proposal (`bin/dmpropose.py`: a garden's first contact with another, a fingerprint that
  detects damage and is not a signature, a proposal taken once, every record stamped with the garden it was made in
  so that no garden speaks as another, and taking an agreement in never its acceptance, which is the receiving
  gardener's own word); a merge compares one fact written two ways as one value (a count in its shortest exact
  decimal, a keyed list in its key's order); what is owed is read (`bin/dmledger.py`), `bin/dmstale.py` warns before
  each clause falls due, and `bin/dmunits.py` converts between two currencies only at a rate passed in (`--rate`);
  germination writes a random seed into the first commit, so two gardens grown alike are two, and plants the
  gardener — a person, or with `--gardener-kind org` an organisation — qualified at birth, and a rehearsal is grown,
  never cloned; `bin/dmupgrade.py` carries a garden into 21.0 and names its gardener (`DAFTAR_GARDENER` where the
  garden's own tool is older than `--gardener`); the hooks choose a Python that imports yaml; the tools write UTF-8
  on every platform, `bin/dmjournal.py` included, which reads a body on standard input as UTF-8, refuses every control
  character but a tab, and prints the heading only once it is written; no command a tool prints or a page gives joins
  two with `&&` or removes files with `rm`, a path holding a space is quoted, and a body or a block goes in with
  `--body` or `--block` — so each runs in Windows PowerShell 5.1 too, with `python` for `python3`, but where a page or
  a tool's help shows a Unix shell's form (its `<`, its `$(…)`) and gives PowerShell's beside it; and MODEL.md says
  whose a judgment is. AFTER THE LAST REVIEW: TEXT IS TEXT — the law says a value holds no control character (every
  one Unicode names but a tab, and a line feed only where a value may hold lines), the gate refuses one in any key or
  value of a bean, a mapping, GARDEN.md or VOCAB.md, naming where it is and which (`U+001B`), and every message the
  gate, `bin/dmledger.py` and `bin/dmstale.py` print quotes what a bean wrote escaped, so a garden that already holds
  such bytes cannot drive its reader's terminal; a disagreement is left standing only as the merge captures one — a
  record of exactly `{conflict: [<two sides or more>]}`, at a path the bean's `merge_conflicts` names, while
  `merge_open` is set — and any other conflict record is refused by name; a value where the law asks for one position
  (a clause's `stance`) that is a list or a map is refused by name, and a proposal whose scratch gate ends without a
  verdict is not called clean; a bean, a mapping, GARDEN.md or VOCAB.md that is not UTF-8 is refused by name, saying
  what it looks like; each entry of a VOCAB.md block is read in its shape — by the gate for this garden's, by the
  merge for another's — and refused by name where it has another; the reverse gate counts the positions of a closed
  list on an attribute of a mapping-shaped term, and `words.form`'s `written` and `unstated` are declared vacant,
  `universal`; the law says, where it defines a date, that a day its calendar does not have is no date, the gate
  judges it in the calendars the law marks as reckoned by rule, and `bin/dmrules.py` prints it; the manifest's
  `policy` has the shape its meaning says: rules, in prose. Between gardens: `dmledger --between` names each shared
  agreement it left out of the net and why, and calls the net partial when it left one out; an entry that carries its
  own provenance goes back to the garden it came from and reads clean, however often it crosses — and a value both
  gardens changed at once reads as a disagreement, never a forgery; each recurrence is walked within its own allowance,
  and every recurrence of a run within one budget, a clause beyond either named as not walked and the run of dmstale
  then exiting 1, so no clause can hide another's due day; a proposal's records are stamped whichever way their keys
  are written (JSON's `"provenance":` too); a YAML set is refused as no shape a garden writes; a clause that does not
  repeat is shown due in the calendar it was written in; `make` says a party in a merge conflict is a person's to
  settle first; first contact prints each bean once, and an organisation's bean in the law's form for a gardener. The
  tools: germinate judges a garden's name by the law's form before it creates anything, takes `--name` where the
  directory is named otherwise, removes what it made when anything stops it, and grown from inside a garden records
  the release that garden runs; `bin/dmupgrade.py` refuses a garden whose name the release's law refuses before
  touching anything, printing the `garden:` line to write and its RULE-CHANGE entry, and plants an organisation as the
  gardener too (`--gardener-kind org`, `DAFTAR_GARDENER_KIND`); `bin/dmsafe.py` reads a block as UTF-8, or UTF-16 with
  its mark, on every platform, from standard input or from a file with `--block`. The suites that hold it:
  test/money.py (money and agreements), test/mycelium.py (gardens and proposals), test/refusals.py (what the gate
  refuses, and that it refuses rather than crashes), test/journal.py (the journal's one tool, and dmsafe's block),
  test/upgrade.py (a garden into the release, its name and its gardener), and test/germinate.py, which commits the
  cookbook's recipes one at a time, in the order of the page.
  THE LAW UNCHANGED, the tools corrected by what a first real rehearsal met: the fast check reads `captures/` as it
  reads the journal — a record held whole, whose quoted versions are what was said, never the garden stating its
  release; and `dmpropose make` tells a bean with no establishing anchor at all that it has no identity here yet —
  give it one, or name it in words where it is referred to — instead of pointing at `mint`, which has nothing to
  qualify.
- **20.0** (2026-09-22, proposed rule-change) — **a heading is stamped by the clock, not typed; an anchor says how it
  is known the way every fact does.** `journal.heading: stamped`: `bin/dmjournal.py` writes every heading from the
  clock and records it in the clone's git directory, and the gate refuses a heading a commit adds that the tool did
  not write. The form was checked since 10.0; the truth of the moment never was, and a writer typed the time before
  reading it twice in one evening. With the release: `seed/germinate.py` and `bin/install.py` — a garden grows
  on Windows, where `sh` is not a given; the shell scripts hand over to them. And the anchor:
  `anchor_authority` (`scanned < operator-asserted < external`) was a second vocabulary for the one question
  `provenance_src` answers, and the two disagreed on twelve anchors of the first garden. It is retired: an anchor
  carries `provenance: { src, by, as_of }` where its source differs from the bean's, and nothing where it does not
  — the rule every entry has had since MODEL v2. `identity_policy.anchor_attrs` declares what an anchor may
  carry, so a retired or invented attribute is refused with its reason. The merge ranks two records of one
  anchor by `provenance_src`, as it ranks every other value.
- **19.0** (2026-09-22, proposed rule-change) — **an anchor's key is a term, and a virtual machine is a living
  being.** The fourth cold-start drill invented an anchor key and the gate took it; measured, one garden's beans
  carried seventeen keys no term declared, and identity is matched by (key, value), so an open key was an open
  merge key. `identity_policy.anchor_key: term`: every anchor's key names a term that declares `anchor:`, and the
  gate refuses any other. The ids the kinds registry had named in prose since P3 are declared: `product_id`,
  `service_id`, `org_id`, `person_id`, `program_id`, `contract_id`, `design_id`, `doc_id`, `manifest_id`,
  `session_id`, and `email`. `identity_policy.establishing_family: enforced`: an establishing anchor of a confirmed
  bean is of its nature's family, as the registry has said and `dmrules` has printed since P3 — the gate had
  checked only the count. The one bean that broke it was a rented VPS anchored on its name, and the cookbook's
  recipe had the same shape, because a virtual machine has no matter to anchor: `virtual-host`, `of_nature:
  living`, is a running machine-instance that lapses at teardown, as `instance` is; `host` is matter. This is the
  reading the kinds registry foresaw at P3 ("D5 will re-read this as an instance living_on a provider").
  With it, the terms classed before there were natures: `wg_pubkey` and `ssh_key_fingerprint` are logical
  credentials, `mac` establishes only matter, none of the three pins `establishing` — the family decides;
  `anchor_class` decides again and loses `none`; `id` and `ref` carry no anchor block; `shell-log` is retired;
  the living family is `[logical]` (`personal` named a class that never existed); `owned_by` is required on
  every bean; `status` loses `at-risk`, which `risks.state` carries; the kinds rows are their nature and
  meaning, the prose `schema`/`required`/`min_anchors` copies gone; and the promotion notes on terms that are
  the standard are gone with them.
- **18.3** (2026-09-20, proposed rule-change) — **who may reach a surface is a fact of its own.** `endpoints` gains
  `admitted_from` (prose): the named sources a surface admits, beside `exposure`, which says only where it is bound.
  The management-on-the-internet cell becomes `expects: [admitted_from]` instead of `verdict: in_breach`: it warns
  while nothing is said about who may reach the surface and is silent once it is. It can only let a warning stop —
  no entry that passed is refused, and the cell fires on exactly the entries it fired on before. The gate's
  conditional cells (`requires` / `expects`) now take a `when` of more than one attribute, as verdict cells did.
- **18.2** (2026-09-20, proposed rule-change) — **a form a tool already checks is checked by that tool.** A system
  row states its form as a `pattern` or names a check with `checked_by`, never both. `ipv4` and `ipv6` are
  `checked_by: ipaddress-v4 / ipaddress-v6` — the standard library's validator, which the `ip` anchor has always
  used — and their patterns are gone. The form is the library's own spelling, so an address has one: `2001:db8::1`,
  not `2001:DB8::1` and not the exploded form. TIGHTER than 18.1 in that one respect.
- **18.1** (2026-09-20, proposed rule-change) — **nothing is untyped.** `in: { entries: {…} }` — entries INSIDE an
  entry, each judged as an entry by every rule an entry answers to; `in: bean_id`; `in: any`, a decision where `untyped`
  is a debt. `beanger.records` is typed with them and `record_attrs`, a map of sentences nothing read, is gone: a
  record's attributes are attributes. The law now has no `untyped` attribute. TIGHTER, and so able to refuse what
  passed: the `ipv4` row's pattern admitted `256.1.1.1` and `01.2.3.4`, and both rows any prefix length; an octet is
  now 0-255 without a leading zero and a prefix is 0-32 or 0-128. The `ip` anchor always checked this; a position in
  the same system did not.
- **18.0** (2026-09-20, proposed rule-change) — **what was owed.** MAJOR, four things.
  A REGISTRY IS ITS OWN ENUM OWNER: the five terms that only held a copy of a registry's column are gone
  (`anchor_system`, `unit`, `role`, `storage_format`, `net_protocol`) with their drift guards; `nature` and `os` read
  theirs with `values_from: "registry:<name>[].<field>"`. A position in a registry is addressed `registry:<name>`,
  which is where a vacancy for an unused row is declared (`dmupgrade` rewrites a garden's). A garden that adds a row
  states it once, under `registry_additions`.
  A MAPPING IS ONE ENTRY: a term whose value is a mapping is judged by the same controllers as an entry of a list.
  Until now the value scope had its own copies of four of them and none of the rest, so a closed list, a pattern or a
  pointer declared on a mapping's attribute was read by nothing.
  TWO DOMAINS: `in: { system: <anchor system> }`, a position in one named system; `in: { key_of: <term> }`, a key of
  that term's mapping on this bean or `<bean>:<key>` on another. With them twenty-six of the twenty-seven `untyped`
  attributes are typed — dates as dates, stamped moments as `unix-epoch`, a link a surface rides as a key of `links`
  — and a garden whose values were free text in those positions is told so. One remains, `beanger.records`.
  NO CALENDAR IS THE ONE TIME IS READ IN: the `instant` order holds between readings in any declared calendar, asked
  at the day, and across two calendars only when both begin their day at the same moment. A journal heading is a
  position in any declared calendar, in that calendar's own form, to the minute and with its offset; the journal's
  copy of one calendar's pattern is gone (`journal.system` names one for a garden that wants one).
- **17.0** (2026-09-20, proposed rule-change) — **quantities.** MAJOR: a `units` row names its `quantity` and its
  `factor` instead of a `dimension`, so a garden that added a unit restates it. A QUANTITY is a product of powers of
  base `dimensions`: duration is time, area is length squared, SPEED is length per time, ACCELERATION is length per
  time squared, a data rate is information per time. `in: { quantity: <name> }` types an attribute as a measured value
  `{ count, unit }`, and the unit must measure that quantity. An extent's measure may now be an AREA or a VOLUME: it
  spans as many lines as its unit has powers of the metered dimension, and never more than the system has (`geographic`
  has three; `time` has one, so there are no square seconds). `level` and `attenuation` are LOGARITHMIC quantities —
  decibels, and decibels per metre — whose values add where the ratios they stand for multiply. `bin/dmunits.py`
  converts within a quantity by exact rational factors and refuses across quantities.
  EXACTNESS IS A RULE, not a habit of the tool: a `factor` is two positive whole numbers in lowest terms and the gate
  refuses anything else; a `count` is a whole number or a decimal string, never a float; a conversion is printed in full
  or as a fraction of whole numbers, never rounded; and a conversion is a READING — a bean keeps the value in the unit
  it was measured in, so no chain of conversions can accumulate an error.
