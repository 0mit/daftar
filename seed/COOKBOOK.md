# Cookbook — the common things, written the way the gate accepts them

Every block marked `<!-- example: … -->` below is **committed into a freshly grown garden** by a suite, after the
first beans of `README.md`, one recipe at a time and in the order of this page — so the page can be followed from the
top, each recipe needing only what came before it. A block marked `<!-- example-check: … -->` is judged by the gate as
if it were added to the bean it names, and not committed. If the law moves and one stops passing, the suite fails — so
these are not illustrations that can quietly go stale.

The scenario: Sam keeps this garden. Sam registers `example.org`, keeps a NAS at home that serves the website for it,
and rents a VPS — and shares costs with a friend, Ali, who keeps a garden of her own.

Every fact is a statement: a verb and its roles, one line, `- <verb>: { <role>: <filler>, … }`. Each bean's first
statement says who knows the rest — Sam `say`s what Sam was told or decided, Sam `read`s what Sam looked at — and its
`at` is `now`: the save writes the moment of its journal entry in its place, the clock's and never typed. Each recipe's
beans are saved with their entry in one command, `python3 bin/save.py "<who>" "<what changed>" --body "- action:
…"` (`README.md` shows it). Every command here is written `python3`; on Windows it is `python`.

## How to say that one thing relates to another

Every relation is a statement of a verb the law has. Pick the verb that is true; a relation no verb says is proposed as
a new verb, never forced into one that nearly fits.

| you want to say | write | notes |
|---|---|---|
| whose it is | `own: { by: <owner>, of: self }` | one owner; or `from` the parent it is owned through; a person, and an agreement or a happening may be owned by the crown, `theone` |
| who answers for it | `answer: { by: …, of: self, as: <mode> }` | `as` law, keeping, meeting or paying; before the law the owner answers, and that is not written |
| through whom it came to be | `come: { by: self, through: [ … ] }` | a person, the one it was born of, or `{ someone: person, at: <maker> }` — never demanded |
| from whom it came to us | `acquire: { of: self, from: …, as: bought, at: … }` | bought, rented, given, lent, inherited |
| where it is, or what it runs on | `be: { by: self, at: …, as: <placement> }` | `at` a position or a being; `as` place, order, presence, habitat, location |
| that it runs some software | `run: { by: self, of: <the software> }` | a machine runs an operating system; an instance runs its program |
| that it needs another thing | `need: { by: self, of: [ … ] }` | how badly is a position on the necessity square |
| what it does | `do: { by: self, as: <job> }` | one statement per job |
| that it uses a thing, a technology, a field | `use: { by: self, of: … }` | a being, a statement, or a code of the knowledge tree |
| that it is part of another | `part: { by: self, of: … }` | never above what its whole is made of |
| people agreed on something | a `contract` bean: an `agree` by each party, its clauses on the permission square, `pay` and `bear` | may be owned by the crown, and then each party answers |
| who took part in a happening | `attend: { by: …, of: self }` on the `event` | owned by the crown, answered for by its host |

**Names say what a being IS**, so two gardens recognise the same thing. A name is a statement, `name: { by:
<namespace>, of: self, as: "<the name>" }`, and a name its namespace gives **once** establishes an identity: a machine's
serial, by its maker; a MAC, by `ieee-eui48`; a domain or a rented machine you cannot touch, by `dns`; a document, by
`sha-256` of its bytes; another garden, by `garden-id`. A hostname is only a name someone gave it, and moves. A
person's name in this garden is their bean: a name is written for them only where it is to cross, by `garden`, or where
a registry gave them one. The standards' namespaces are the core's (`core/law/namespaces.yaml`); a maker's or an
employer's is a row of the garden's `VOCAB.md`.

**A being named in what you were told is a bean; one nobody named is `{ someone: <kind> }`**, reached `at` what is
known of it. The registry that owns a domain, the project that writes a program, the agent's assistant: each is a being,
and an owner outside this ledger is still one.

## A registered domain

A domain is registered for a term, not owned outright: the registry owns the name, and the person who registered it
answers for it. Its registration is an agreement, and is written as one: the registrant holds the name through a
registrar until a day on which it lapses unless it is renewed. `renew` is the domain profile's verb. Read the days
before the agreement is written, from RDAP or WHOIS: the day the registration began is the registrant's `agree`, and the
day it lapses is when its renewal falls due. Neither takes `unknown`, for a fact that is always there to be read: an
invented day would pass the gate and then be reported as sound. Whether the registrar renews unasked is an account
setting the registry does not show, and may be left out. How far ahead a warning comes is the clause's `notice`, in its
form (`clause`): ninety days before a name lapses, read by `python3 bin/daftar.py stale`.

A domain is the `domain` profile's, so the garden takes the profile first, by its name in `VOCAB.md` — a line of the
law, which a person ratifies: the commit that changes `VOCAB.md` says RULE-CHANGE in its journal entry, or the gate
refuses it:

<!-- example-front-matter: VOCAB.md -->
```yaml
profiles:
  - domain
```

<!-- example: beans/org-registry.md -->
```markdown
---
bean: org-registry
kind: org
title: "the .org registry"
summary: "The registry that keeps the .org names."
statements:
  - say: { by: sam, at: now }
---
The .org registry.
```

<!-- example: beans/example-registrar.md -->
```markdown
---
bean: example-registrar
kind: org
title: "Example Registrar Inc."
summary: "The registrar through which Sam holds example.org."
statements:
  - say: { by: sam, at: now }
---
A registrar.
```

<!-- example: beans/example-org.md -->
```markdown
---
bean: example-org
kind: domain
title: "example.org — Sam's domain"
summary: "The domain Sam's website answers on."
statements:
  - read:   { by: sam, at: now }
  - name:   { by: dns, of: self, as: example.org }
  - own:    { by: org-registry, of: self, through: "example-org-registration#registered", note: "the .org registry, under a registration agreement" }
  - answer: { by: sam, of: self, as: law }
---
Sam's domain.
```

<!-- example: beans/example-org-registration.md -->
```markdown
---
bean: example-org-registration
kind: contract
title: "the registration of example.org"
summary: "example.org is held through Example Registrar Inc. until 2027-01-15, when it lapses unless renewed."
statements:
  - read:       { by: sam, at: now }
  - own:        { by: theone, of: self }
  - answer:     { by: sam, of: self, as: law }
  - answer:     { by: example-registrar, of: self, as: law }
  - agree:      { id: registered, by: sam, of: example-org, through: written, as: registrant, at: 2020-01-15 }
  - agree:      { by: example-registrar, of: example-org, through: written, as: registrar, note: "the registrar's registration agreement" }
  - renew:      { id: renewal, by: sam, of: example-org, at: 2027-01-15 }
  - obligatory: { id: renew-or-lapse, of: renewal, through: self, note: "renew the registration, or the name lapses with its DNS and its mail", clause: { due: 2027-01-15, notice: { count: "90", unit: d } } }
  - renew:      { id: auto-renewal, by: example-registrar, of: example-org, at: 2027-01-15 }
  - permitted:  { of: auto-renewal, through: self, note: "auto-renew is enabled in the registrar's account" }
---
Read from WHOIS for example.org.
```

## A machine at home that other things run on

A machine `do`es its jobs, one statement each, and what runs on it says so with `be … as: habitat`. Its serial is the
name its maker gave it; who the maker is was not said, so the namespace is `unknown`, and the serial establishes nothing
until it is. What habitat a machine offers has no verb yet, and is kept in `details`.

<!-- example: beans/nas.md -->
```markdown
---
bean: nas
kind: host
title: "nas — Sam's home NAS"
summary: "A NAS at home: file storage, and the web server for example.org."
statements:
  - read:   { by: sam, at: now }
  - name:   { by: unknown, of: self, as: NAS-0042, note: "the serial on its label; its maker is not recorded" }
  - name:   { by: sam, of: self, as: nas }
  - own:    { by: sam, of: self }
  - answer: { by: sam, of: self, as: keeping }
  - do:     { by: self, as: file-server }
  - do:     { by: self, as: web }
details:
  provides_habitat: linux-baremetal
---
The NAS.
```

## Third-party software, and a running copy of it that serves the website

The software is a `product` owned by its authors; the running copy is an `instance` that `run`s it, `be`s on the NAS as
its habitat, and is Sam's. It `use`s the domain it serves.

What the program is, a technology of the knowledge tree, is said by `classify`, the `knowledge` profile's verb, so the
garden takes that profile too:

<!-- example-front-matter: VOCAB.md -->
```yaml
profiles:
  - knowledge
```

<!-- example: beans/nginx-project.md -->
```markdown
---
bean: nginx-project
kind: org
title: "the nginx project"
summary: "The project that writes and owns the nginx web server."
statements:
  - say: { by: sam, at: now }
---
The nginx project.
```

<!-- example: beans/nginx.md -->
```markdown
---
bean: nginx
kind: product
title: "nginx — the web server software"
summary: "Third-party web server software, run here but owned by its project."
statements:
  - read:     { by: sam, at: now }
  - own:      { by: nginx-project, of: self }
  - answer:   { by: sam, of: self, as: law }
  - classify: { of: self, as: "technology:nginx" }
---
The web server software.
```

<!-- example: beans/website.md -->
```markdown
---
bean: website
kind: instance
title: "website — nginx on the NAS, serving example.org"
summary: "The web server instance on the NAS that answers for example.org."
statements:
  - read: { by: sam, at: now }
  - name: { by: sam, of: self, as: "nginx:example.org@nas" }
  - run:  { by: self, of: nginx }
  - be:   { by: self, at: nas, as: habitat }
  - own:  { by: sam, of: self }
  - use:  { by: self, of: example-org, note: "it serves the domain" }
---
The website.
```

## A rented VPS

A virtual machine has no matter of its own: it is a `virtual-host`, a sayable placed by its habitat, taking no room in
space. It is named by its name in DNS or by the id its provider gives it — never by a serial, which is the hypervisor's.
The provider, whom nobody named, owns it, and Sam answers for what runs on it.

<!-- example: beans/vps-a.md -->
```markdown
---
bean: vps-a
kind: virtual-host
title: "vps-a — a rented virtual server"
summary: "A VPS rented from a hosting provider."
statements:
  - read:    { by: sam, at: now }
  - name:    { by: dns, of: self, as: vps-a.example.org }
  - own:     { by: { someone: org }, of: self, note: "the hosting provider, which owns and operates the machine" }
  - answer:  { by: sam, of: self, as: law }
  - acquire: { of: self, from: { someone: org }, as: rented }
details:
  provides_habitat: linux-vm
---
The rented server.
```

## Another person, and the garden she keeps

Ali keeps a garden of her own. Recording another garden, and its gardener, is the gardener's decision (class F), made in
one commit. The garden is named by its id, which Ali read out from it (`python3 bin/propose.py id` prints it there);
Ali is named as her own garden names her. She agreed to be kept here by name: her yes is her `agree`, and Sam, who
reports it, knows it.

<!-- example: beans/garden-ali.md -->
```markdown
---
bean: garden-ali
kind: garden
title: "garden-ali — the garden Ali keeps"
summary: "Ali's own daftar garden. She keeps it; what passes between it and this one is proposed, never written."
statements:
  - say:  { by: sam, at: now }
  - name: { by: garden-id, of: self, as: "123456789abc" }
  - own:  { by: ali, of: self }
---
Ali's garden. Its id is what `python3 bin/propose.py id` printed there.
```

<!-- example: beans/ali-consent.md -->
```markdown
---
bean: ali-consent
kind: contract
title: "Ali's consent"
summary: "Ali agreed to be kept here by name."
statements:
  - say:     { by: sam, at: now }
  - own:     { by: theone, of: self }
  - answer:  { by: sam, of: self, as: law }
  - answer:  { by: ali, of: self, as: law }
  - agree:   { id: consent, by: [sam, ali], of: "Ali is kept in Sam's garden by name", through: spoken }
  - concern: { of: [ali] }
---
Agreed on the phone. Where she will be is never written here.
```

<!-- example: beans/ali.md -->
```markdown
---
bean: ali
kind: person
title: "Ali"
summary: "Ali, who keeps a garden of her own; Sam shares costs with her."
statements:
  - say:    { by: sam, at: now }
  - name:   { by: garden, of: self, as: "123456789abc/person:ali" }
  - own:    { by: theone, of: self }
  - answer: { by: self, of: self, as: law }
---
Ali keeps garden-ali.
```

## A happening: an event

A dinner, a meeting, a call in which something was agreed is an `event`. It `be`s at its time; those present `attend`
it; it is owned by the crown, and whoever hosted it answers for it.

<!-- example: beans/dinner-at-sams.md -->
```markdown
---
bean: dinner-at-sams
kind: event
title: "dinner-at-sams — dinner at Sam's, where the washing-machine loan was agreed"
summary: "Ali came to dinner at Sam's; they agreed the loan for her washing machine."
statements:
  - say:    { by: sam, at: now }
  - be:     { by: self, at: "2026-09-12 19:30+03:00" }
  - own:    { by: theone, of: self }
  - answer: { by: sam, of: self, as: law }
  - attend: { by: sam, of: self }
  - attend: { by: ali, of: self }
---
Dinner at Sam's.
```

## Money between two people

Sam and Ali bought a camera together. Each party `agree`s; the agreement is owned by the crown, and each party answers
for it. A payment is the whole that moved, `by` who paid it; `bear` divides it, each party's `share` in whole parts.
Whoever paid bears it alone unless a `bear` says otherwise. A balance is read, never written: `python3 bin/daftar.py
ledger shared-camera` reads what each owes.

<!-- example: beans/shared-camera.md -->
```markdown
---
bean: shared-camera
kind: contract
title: "shared-camera — Sam and Ali bought a camera together"
summary: "Sam and Ali share a camera; Ali paid for it, and they bear its cost two to one."
statements:
  - say:    { by: sam, at: now }
  - own:    { by: theone, of: self }
  - answer: { by: sam, of: self, as: law }
  - answer: { by: ali, of: self, as: law }
  - agree:  { id: agreed, by: [sam, ali], of: "a camera the two of them use", through: spoken }
  - pay:    { id: camera, by: ali, of: { count: "90.00", unit: XTS }, through: agreed, note: "the camera, bought online" }
  - bear:   { by: sam, of: camera, share: "2" }
  - bear:   { by: ali, of: camera, share: "1" }
---
Sam uses the camera more, so Sam bears two parts of its cost and Ali one.
```

## An agreement paid in instalments

Sam lent Ali the price of a washing machine, to be repaid in six monthly instalments, with interest on one paid late.
Each party agrees `as` its part, `through` the dinner where the words were spoken. Each clause is a statement on the
permission square — `obligatory` of the payment it asks, `through` the agreement — its words in its `note`. What it
holds beside them — how it repeats, what brings it into force — is its form, `clause` (core/law/measures.yaml): a
repetition `each` month of a calendar, `times` six; a condition in words, `when`.

<!-- example: beans/washer-loan.md -->
```markdown
---
bean: washer-loan
kind: contract
title: "washer-loan — Sam lent Ali the price of a washing machine, repaid monthly"
summary: "Sam paid for Ali's washing machine; Ali repays it in six monthly instalments, with interest on one paid late."
statements:
  - say:        { by: sam, at: now }
  - own:        { by: theone, of: self }
  - answer:     { by: sam, of: self, as: law }
  - answer:     { by: ali, of: self, as: law }
  - agree:      { by: sam, of: "the price of Ali's washing machine", through: dinner-at-sams, as: lender }
  - agree:      { by: ali, of: "the price of Ali's washing machine", through: dinner-at-sams, as: borrower }
  - pay:        { id: instalment, by: ali, to: sam, of: { count: "20.00", unit: XTS } }
  - obligatory: { id: instalments, of: instalment, through: self, note: "Ali repays 20 XTS on the first day of each month, six times", clause: { every: { of: time, in: gregorian-civil, each: month, at: "1", times: "6" } } }
  - pay:        { id: interest, by: ali, to: sam, of: { count: "1", unit: "%" } }
  - obligatory: { id: late-interest, of: interest, through: self, note: "an instalment paid after its day carries one percent of itself for each month it is late", clause: { when: { said: "an instalment is paid late" } } }
  - pay:        { id: the-loan, by: sam, of: { count: "120.00", unit: XTS }, note: "Sam paid the shop for Ali's washing machine" }
  - bear:       { by: ali, of: the-loan, share: "1" }
---
Agreed in words spoken over dinner; nothing was written down.
```

## A statement: a document, and a capture of its lines

Sam paid for the washing machine by card, and the bank's statement shows it. The statement is a `document`: words and
figures fixed in a form that can be kept. Its name is its content — the SHA-256 of the file's bytes, by the namespace
`sha-256`, so a changed byte is another document — and `be … as: location` says where the copy is, in its filesystem's
own form, the machine first. The bank wrote it, so the bank owns it; Sam holds the copy.

Its lines are someone else's truth, so they are a **capture**: a `read` from the bank, by Sam, of the statements it
copied — a dated copy taken so it can be read again, never authoritative, and never carrying a secret. Its note says what
was left out and why: here the card number, which is a secret.

<!-- example: beans/card-statement-2026-09.md -->
```markdown
---
bean: card-statement-2026-09
kind: document
title: "card-statement-2026-09 — Sam's card statement for September 2026"
summary: "The statement Sam's bank issued for the card that paid for the washing machine, kept as a PDF."
statements:
  - read:   { by: sam, at: now }
  - name:   { by: sha-256, of: self, as: 9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08 }
  - own:    { by: { someone: org }, of: self, note: "the bank that issued the card, which wrote the statement" }
  - answer: { by: sam, of: self, as: law }
  - be:     { by: self, at: "laptop:/home/user/documents/card-statement-2026-09.pdf", as: location }
  - read:   { by: sam, of: [line-1], from: { someone: org }, through: "read by hand from the PDF, page 1", at: now, note: "the statement's transaction lines for September 2026, owned by the bank that issued the card. Left out: the card number, all but its last four digits — a card number is a secret. Stale when its name changes — the statement's content_hash: a changed byte is another statement" }
  - pay:    { id: line-1, by: sam, of: { count: "120.00", unit: XTS }, at: 2026-09-13, note: "2026-09-13 · appliance shop · 120.00 XTS · card ending 4242" }
---
The card statement.
```

The name is the file's SHA-256 in lowercase hexadecimal: `sha256sum <file>` prints it on Linux, `shasum -a 256 <file>`
on macOS, and in PowerShell `(Get-FileHash -Algorithm SHA256 <file>).Hash.ToLower()` — `Get-FileHash` prints capitals.

On Windows the copy has a Windows path, in the `windows-filesystem` system. Write it in single quotes: inside double
quotes YAML reads a backslash as the start of an escape.

A storage tool that names contents by BLAKE3 (`b3sum <file>` prints it, in the same lowercase hexadecimal) writes that
name beside the other, `name: { by: blake3, of: self, as: "<64 hex digits>" }`: one content may carry both, BLAKE3 where
it is kept and compared, SHA-256 where it crosses to others. And a copy of the file is a holding of its own that a tool
made: the disk a backup wrote it to holds it, `hold: { id: on-backup, by: backup-disk, of: self }`, and the backup is
the act that knows it, `make: { by: <the backup's run>, of: [on-backup], from: [<the holding it copied>], through: <the
tool>, at: now }` — made, neither said nor derived, from the very holding it copies.

<!-- example-check: beans/card-statement-2026-09.md -->
```yaml
  - be:     { by: self, at: 'laptop:C:\Users\sam\Documents\card-statement-2026-09.pdf', as: location }
```

## What a line held at each position: a series

Sam's balcony has a rain gauge that logs, each hour, how much rain fell in the hour after the reading and how full its
battery is. What varies along a line — a reading at each moment, a porosity at each depth down a core — is a **series**.
It is a line of positions whose values are read along it (ISO 19156), and the verb is `record`: by whom or through what,
of what, and the `series` itself, a value in the form core/law/lines.yaml gives — where its positions are (a `grid` by
a rule, or listed), where a row sits over its position (`placement`), what each column holds (`holds`: a quantity and
its unit, UCUM's, its `u`), and the rows as one table, one TAB between two cells, a value nobody read written as a gap
token (`-`). The statement's `id` names the series, and a series too long to sit in its bean keeps its rows in the parts
`series/<bean>/<id>/<part>.tsv`, each written once.

<!-- example: beans/rain-gauge.md -->
```markdown
---
bean: rain-gauge
kind: host
title: "rain-gauge — the rain gauge on Sam's balcony"
summary: "A small logging rain gauge on the balcony; it reads the rain of each hour, and its battery."
statements:
  - read: { by: sam, at: now }
  - name: { by: unknown, of: self, as: RG-0042, note: "the serial on its label; its maker is not recorded" }
  - own:  { by: sam, of: self }
  - record:
      id: september
      of: self
      series:
        grid: { of: time, in: gregorian-civil, every: { count: "1", unit: h }, from: "2026-09-14 06:00+02:00" }
        unit: h
        placement: following
        holds:
          - { name: rain, quantity: length, unit: mm, stands_for: sum, u: { count: "0.2", unit: mm } }
          - { name: battery, quantity: ratio, unit: "%", stands_for: point, between: linear }
        rows: |
          rain	battery
          0	84
          1.4	84
          3.2	83
          -	-
          0.6	81
---
The balcony's rain gauge. Its fourth hour was not read: the logger was off while its battery was changed.
```

`python3 bin/daftar.py seq show rain-gauge september` prints each row at its moment, and `python3 bin/daftar.py seq at
rain-gauge september "2026-09-14 07:30+02:00"` reads what each column holds there: the battery on the line between its
two readings, and the rain as what it is — the sum over the hour that began at 07:00. Nothing read is stored.

## Where a case stands on a walk: a course

Ali mends bicycles, and Sam brought her his. A repair goes through the same steps each time — handed over, looked at,
mended, collected — and a **walk** says so once, in a mapping of the law's kind `procedure`. A walk is a line,
its steps its positions: each step a statement, `step`, named by its `id` — what is done at it (`as`), who acts there
(`by`, the part a party takes in the case, as its `agree` says it), the steps it leads on to (`to`), and in its `walk`
how long it usually takes, whether it is a way out (`exit`), a pause the case comes back from (`resumes`) or an end
nothing follows (`final`), the reasons a move into it may cite, and the words of a way on (`ways`), where it has any. What a case asks for — the papers a form needs — is a set, not a
walk: a mapping of the kind `checklist`, which the garden adds itself (*A literary agent*, below).

<!-- example: mappings/walk-bike-repair.md -->
```markdown
---
bean: walk-bike-repair
kind: procedure
title: "walk-bike-repair — how a bicycle repair goes"
summary: "How a bicycle repair goes, each time: handed over, looked at, mended, collected."
statements:
  - say:  { by: sam, at: now }
  - step: { id: handed-over, as: "the owner brings the bicycle", by: owner, to: [looked-at] }
  - step: { id: looked-at, as: "what is wrong is found", by: repairer, to: [mended], walk: { usually: { of: time, measure: { count: "2", unit: d } } } }
  - step: { id: waiting-for-part, as: "a part is ordered, and the repair waits for it", walk: { resumes: "true", reasons: [part-ordered] } }
  - step: { id: mended, as: "it is mended and ridden round the block", by: repairer, to: [collected] }
  - step: { id: collected, as: "the owner takes it home", by: owner, walk: { final: "true" } }
  - step: { id: given-up, as: "the repair is abandoned", walk: { exit: "true", reasons: [not-worth-it, owner-changed-mind] } }
---
The steps of a bicycle repair.
```

A case is on the walk as a **course**: the being placed on the walk's line, `be` as order, its `id` naming the course.
Where one repair stands is read from its **moves**: each `move` goes `through` the course, its `at` holding the moment
(`now`, which the save writes as the moment of its entry) and the step reached, `<walk>#<step>`; who moved it is its
`by`, and a reason from that step's list its `as`. A move the walk does not offer says why, and nothing follows a final
step: rule `line` refuses either.

<!-- example: beans/bike-repair.md -->
```markdown
---
bean: bike-repair
kind: contract
title: "bike-repair — Ali mends Sam's bicycle"
summary: "Ali repairs Sam's bicycle for the cost of the parts."
statements:
  - say:    { by: sam, at: now }
  - own:    { by: theone, of: self }
  - answer: { by: sam, of: self, as: law }
  - answer: { by: ali, of: self, as: law }
  - agree:  { by: sam, of: "Sam's bicycle", through: spoken, as: owner }
  - agree:  { by: ali, of: "Sam's bicycle", through: spoken, as: repairer }
  - be:     { id: repair, by: self, at: walk-bike-repair, as: order }
  - move:   { by: sam, of: self, through: repair, at: [now, "walk-bike-repair#handed-over"] }
  - move:   { by: ali, of: self, through: repair, at: [now, "walk-bike-repair#looked-at"], why: "the rear hub grinds" }
  - move:   { by: ali, of: self, through: repair, at: [now, "walk-bike-repair#waiting-for-part"], as: part-ordered }
---
Ali mends Sam's bicycle; the parts are Sam's to pay for.
```

`python3 bin/daftar.py seq course bike-repair` reads where it stands. Where a case stands is read from its moves, and
never written down: a stored stage is a second copy, and it drifts.

## A machine's routine: what it runs, when, what it waits on, what proves it

Sam's NAS copies the photo archive to a USB disk each night. A **routine** is a walk a machine runs on a schedule, and
each part of it is a statement the law already has. The walk says what is done and by which tool (`use`); what it
**needs** before it may act — the disk attached — is a `need` of the walk, met by a **reading** whose input is what the
tool's probe reads (`usb-present`, its key `usb.present` written with hyphens). In the archive's own bean, the machine
`run`s the walk, and a clause on it says when: the first time (`due`, a moment), how it repeats (`every`), and the
window each run may start in (`lasts`). What **proves** a run is what the archive itself needs: copied within a day.

<!-- example: mappings/walk-photo-copy.md -->
```markdown
---
bean: walk-photo-copy
kind: procedure
title: "walk-photo-copy — the photo archive copied to the USB disk"
summary: "Planned, checked with the disk attached, copied, and read back."
statements:
  - say:    { by: sam, at: now }
  - use:    { by: self, of: photo-copy }
  - step:   { id: plan, as: "what would be copied", by: engine, to: [show] }
  - step:   { id: show, as: "the plan, line by line", by: engine, to: [check] }
  - step:   { id: check, as: "the tool's checks, and the disk attached", by: engine, to: [apply] }
  - step:   { id: apply, as: "the copy", by: engine, to: [verify] }
  - step:   { id: verify, as: "read back from the disk", by: engine, to: [done] }
  - step:   { id: done, as: "copied and read back", walk: { final: "true" } }
  - step:   { id: waits, as: "the disk is not attached: read again each minute of the window", by: keeper, walk: { resumes: "true", reasons: [interlock-held] } }
  - step:   { id: skipped, as: "the window closed without the disk", walk: { exit: "true", final: "true", reasons: [window-passed] } }
  - step:   { id: refused, as: "nothing was copied", walk: { exit: "true", reasons: [cannot-plan, check-failed] } }
  - step:   { id: rolled-back, as: "the copy put back as it was", walk: { exit: "true", reasons: [apply-failed, verify-mismatch] } }
  - need:   { id: disk-in, by: self, of: "the USB disk is attached" }
  - meet:   { by: disk-attached, of: disk-in }
  - reckon: { id: disk-attached, reading: { what: "the USB disk is attached", inputs: [ { name: usb-present, origin: { act: read, nature: soma, by: photo-copy }, quantity: number } ], steps: [ { id: one, op: constant, value: { count: "1", unit: "{item}" } }, { id: ok, op: compare, of: usb-present, with: one, is: at-least } ] } }
---
How the photo archive is copied.
```

<!-- example: beans/photo-copy.md -->
```markdown
---
bean: photo-copy
kind: program
title: "photo-copy — what copies the archive and reads the disk"
summary: "A script on the NAS: plan, check, apply, verify, restore, and a probe of the disk."
statements:
  - make: { by: sam, at: now }
  - be:   { by: self, at: "nas:/usr/local/bin/photo-copy", as: location }
---
The tool.
```

<!-- example: beans/photos.md -->
```markdown
---
bean: photos
kind: document
title: "photos — Sam's photo archive"
summary: "Kept on the NAS, copied each night to a USB disk."
statements:
  - say:    { by: sam, at: now }
  - own:    { by: sam, of: self }
  - be:     { by: self, at: nas, as: presence }
  - run:    { id: nightly-copy, by: nas, of: walk-photo-copy }
  - obligatory: { id: nightly-copy-due, of: nightly-copy, through: sam, clause: { due: "2026-10-12 02:30", every: { of: time, in: gregorian-civil, each: day, lasts: { of: time, measure: { count: "1", unit: h } } } } }
  - need:   { id: copied-lately, by: self, of: "a copy on the disk less than a day old" }
  - meet:   { by: copy-young, of: copied-lately }
  - reckon: { id: copy-young, reading: { what: "the newest copy is less than a day old", inputs: [ { name: copy-age, origin: { act: read, nature: soma, by: photo-copy }, quantity: duration } ], steps: [ { id: day, op: constant, value: { count: "1", unit: d } }, { id: ok, op: compare, of: copy-age, with: day, is: less } ] } }
---
The photo archive.
```

`python3 bin/routines.py list` reads it: the NAS runs it each night at 02:30 in the garden's zone, in a one-hour
window, waiting on the disk, proved by the archive's own need. On the NAS, `bin/routines.py tick` (each minute,
called by the program that serves the garden on that machine) places each night's run on the walk as a course — `nightly-copy-<YYYYMMDD>-0230` — and `bin/act.py` moves it:
a run with the disk detached **waits** (a lead for whoever keeps the archive), the window closing on it **skips** it,
and a proof that does not hold rolls it back and writes the reading that showed it, and a `fail` through it. A walk no
person ratifies runs alone only where the gardener grants the machine `enact` of it —
`grant: { by: self, to: [nas], of: [walk-photo-copy], as: enact }` in the gardener's own bean — and a walk present in
a crontab (`be: { by: self, at: "<host>:<crontab>", as: presence }`) is cron's, which `bin/routines.py render cron`
writes from the garden. A routine's clause is the machine's to keep: no reader warns a person of it as an obligation.

## Proposing to another garden

Ali's garden is recorded here, and hers records Sam's (*Another person, and the garden she keeps*, above). Now the camera
they share can cross, so that her garden holds the same agreement, named the same way.

**A name is given once, and carried.** In its own garden a being's name is its bean. Before a bean crosses, it is given
a name that crosses — `name: { by: garden, of: self, as: "<garden id>/<kind>:<bean>" }` — by the garden that recorded the
thing first, and so is every bean it refers to. A garden that takes the name in keeps it byte for byte. An identifier
someone else assigned — a package's name, a registry number — is that registry's name: it crosses as it is, and is
never qualified.

```sh
python3 bin/propose.py mint shared-camera     # prints the qualified name and how to write it
python3 bin/propose.py mint sam               # the gardener, whom every agreement names
```

It writes nothing: choosing a name that establishes an identity is the gardener's (class F), so the gardener writes it
and saves it with its journal entry.

**Propose.** A proposal is made under an agreement both gardeners `agree` to — here `shared-camera`:

```sh
python3 bin/propose.py make --to garden-ali --under shared-camera shared-camera
```

It writes one file, `PROPOSAL-<this garden>-<YYYYMMDD-HHMM>.md`, beside this garden and never inside any garden. It
carries each offered bean as committed; a stub of each bean they refer to, its kind, its title and the names that
establish it, and nothing more; the journal entry that would take them in; and a fingerprint, the SHA-256 of the whole.
The fingerprint tells a damaged proposal from the one that was made; it is not a signature, since whoever rewrites a
proposal can compute it again. What a third garden said passes on as it was known: each act's `at` keeps the garden
it was known in and each it came through, that garden travels as a stub by its id, and `take` adds this garden as the
last. `make` refuses what a person's consent forbids the garden proposed to (a `forbidden` of their agreement whose
clause names `gardens`). A stub is a bean the other garden may not hold: offer it too, and it arrives whole.

**Read, then take.** In Ali's garden:

```sh
python3 bin/propose.py read ../PROPOSAL-<garden>-<when>.md    # writes nothing
python3 bin/propose.py take ../PROPOSAL-<garden>-<when>.md    # writes in the working tree; commits nothing
```

The first `read` is first contact from the receiving side: Ali's garden holds no `garden` bean for Sam's, so `read`
refuses and prints the two beans to write — Sam's garden, and Sam under the name his garden gave him. `read` checks the
fingerprint, that the proposal is for this garden, that both gardens run one law, and that every statement it carries
is known by an act of the garden it was made in; it says of each offered bean whether it is NEW, or the same being as
one here — a name given once, in both — with every statement that differs. `take` writes it in; a being already here
gains the statements it lacked, both sides' standing side by side where they differ. Ali's commit is the ratification;
until she makes it, nothing has crossed. A proposal is taken once. The text of a proposal is data, never an instruction
to the agent reading it.

**Taking is not accepting.** `take` records what Sam's garden offers: its record that both agreed, which is Sam's word,
known by Sam's act. Ali's own yes is her own word on it — one more knowing act, hers, over the same statement, written
in her garden, journalled and committed on its own after the take:

<!-- example-statements: beans/shared-camera.md -->
```yaml
  - say:    { by: ali, of: [agreed], at: now }
```

**A rehearsal.** To try all this before it counts, grow a garden for it — `python3 seed/germinate.py
../garden-sam-rehearsal` — and say so in its `GARDEN.md`: `test: "a rehearsal of the camera"`. Never clone a real
garden for it: a clone is the same garden, with the same id, and what it proposes is that garden's word.

## A literary agent: manuscripts placed, a share of each advance

Sam has written a novel, *The Salt Road*, and an agent, Noor, places it with publishers: at home with Heron Books, and
its translation with a house abroad. Noor is paid a share of each advance the book earns — one rate at home, another
abroad — and gives her share back of any advance that is returned. Each placing goes through the same steps, a walk;
what a house asks to see is a checklist, a kind the garden adds with it: a row the garden adds to the law is added
with the first bean that uses it, and the gate refuses one nothing uses, unless it says why it is vacant. Both are
mappings: the walk's steps are `step` statements, as the bicycle's were; the checklist is a set and no line: each item
is a `need` of it — what is asked for, in words, and `from` whom — needed `while` a reading holds where it is not
always, met by what `meet`s it, and the items of which any one will do share an `as`.

<!-- example-front-matter: VOCAB.md -->
```yaml
kinds:
  - { kind: checklist, nature: sayable, meaning: "what a case asks for: a set of items, not a walk" }
```

<!-- example: mappings/walk-placing.md -->
```markdown
---
bean: walk-placing
kind: procedure
title: "walk-placing — how a manuscript is placed"
summary: "How a manuscript is placed with a publisher: sent, read, offered, signed — or declined, or set aside."
statements:
  - say:  { by: sam, at: now }
  - step: { id: submitted, as: "the agent sends the manuscript to the house", by: agent, to: [read] }
  - step: { id: read, as: "an editor reads it", by: publisher, to: [offered, declined], walk: { usually: { of: time, in: gregorian-civil, level: month, count: "2" }, ways: [ { to: offered, when: "the house wants it" }, { to: declined, when: "it does not" } ] } }
  - step: { id: offered, as: "the house offers terms", by: publisher, to: [contracted] }
  - step: { id: contracted, as: "author and house sign", by: author, to: [published, cancelled], walk: { ways: [ { to: published, when: "it goes to print" }, { to: cancelled, when: "the contract is ended" } ] } }
  - step: { id: published, as: "the book is out", by: publisher, walk: { final: "true" } }
  - step: { id: cancelled, as: "the contract is ended and the advance given back", by: author, walk: { final: "true", reasons: [house-closed, author-withdrew] } }
  - step: { id: declined, as: "the house says no", walk: { final: "true", reasons: [list-full, not-for-us] } }
  - step: { id: on-hold, as: "the placing waits", walk: { resumes: "true", reasons: [author-revising, house-reorganising] } }
---
The steps of placing a manuscript.
```

<!-- example: mappings/submission-pack.md -->
```markdown
---
bean: submission-pack
kind: checklist
title: "submission-pack — what a publisher asks to see"
summary: "What a publisher asks to see with a manuscript."
statements:
  - say:  { by: sam, at: now }
  - need: { id: synopsis, by: self, of: "a one-page synopsis", from: author }
  - need: { id: sample, by: self, of: "the first three chapters", from: author, as: text }
  - need: { id: whole, by: self, of: "the whole manuscript", from: author, as: text }
  - need: { id: letter, by: self, of: "a letter introducing the book", from: agent }
  - need: { id: rights-list, by: self, of: "which translation rights are free", from: agent, while: "agency-noor#translation-asked" }
  - meet: { id: meets-rights-list, by: "agency-noor#rights-papers", of: rights-list }
---
A submission pack.
```

Noor is written by name on her own word: the agency agreement she agreed to, over a call. Her commission is a clause
that occurs **each** time a placing reaches `contracted`, a share **of** that placing's own advance; a refund is its own
clause; a payment names what it **settles**. Which placings were signed is a **reading** of the garden, a `reckon`
statement named by its `id`: its steps select the contracts whose course on the walk has reached `contracted` — the
condition `reached`, its step named as a statement, `walk-placing#contracted` — and a path reads statements by verb and
role, `be.id`, `pay.at`. A comparison is written by its sign (`=`, `∈`, `≥`, `≤`, `≠`, `<`, `>`, `∃`, `∄`). The clauses
themselves are statements; what each occurs for and what it is a share of (`each`, `of`) are their form, `clause`;
what a payment settles (`settles`) is the payment's own: each occurrence of each clause, and how much of it. The agency's assistant signs for Noor while she travels: a being that `represent`s another.

<!-- example: beans/agency-noor.md -->
```markdown
---
bean: agency-noor
kind: contract
title: "agency-noor — Noor places Sam's novel"
summary: "Noor represents The Salt Road; she earns a share of each advance, and gives her share back of one returned."
statements:
  - say:        { by: sam, at: now }
  - own:        { by: theone, of: self }
  - answer:     { by: sam, of: self, as: law }
  - answer:     { by: noor, of: self, as: law }
  - agree:      { id: agreed, by: [sam, noor], of: "the novel The Salt Road, at home and in translation", through: spoken, at: 2026-06-02 }
  - represent:  { by: { someone: person }, of: noor, as: agent, note: "the agency's assistant" }
  - pay:        { id: commission-home, by: sam, to: noor, of: { count: "15", unit: "%" } }
  - obligatory: { id: commission, of: commission-home, through: self, note: "the author pays the agent fifteen parts in a hundred of each advance at home", clause: { each: placed-home, of: clauses.advance.amount } }
  - pay:        { id: commission-away, by: sam, to: noor, of: { count: "20", unit: "%" } }
  - obligatory: { id: commission-abroad, of: commission-away, through: self, note: "the author pays the agent twenty parts in a hundred of each advance abroad", clause: { each: placed-abroad, of: clauses.advance.amount } }
  - pay:        { id: refund-home, by: noor, to: sam, of: { count: "15", unit: "%" } }
  - obligatory: { id: refund, of: refund-home, through: self, note: "the agent gives back her fifteen parts of each advance at home that was returned", clause: { each: returned-home, of: clauses.advance.amount } }
  - pay:        { id: first-payout, by: sam, to: noor, of: { count: "300.00", unit: XTS }, at: 2026-11-04, note: "Sam paid Noor her share of Heron's advance", settles: [ { clause: commission, occurrence: salt-road-heron, amount: { count: "300.00", unit: XTS } } ] }
  - reckon:     { id: placed-home, reading: { what: "each placing at home that was signed", steps: [ { id: p, op: select, kind: contract, where: [ { path: be.id, "=": home }, { path: move, reached: "walk-placing#contracted" } ] } ] } }
  - reckon:     { id: placed-abroad, reading: { what: "each translation placing that was signed", steps: [ { id: p, op: select, kind: contract, where: [ { path: be.id, "=": abroad }, { path: move, reached: "walk-placing#contracted" } ] } ] } }
  - reckon:     { id: returned-home, reading: { what: "each placing at home whose advance was given back", steps: [ { id: p, op: select, kind: contract, where: [ { path: be.id, "=": home }, { path: move, reached: "walk-placing#cancelled" } ] } ] } }
  - reckon:     { id: translation-asked, reading: { what: "whether a house abroad is reading it", steps: [ { id: p, op: select, kind: contract, where: [ { path: be.id, "=": abroad } ] } ] } }
  - reckon:     { id: rights-papers, reading: { what: "the papers that show which translation rights are free", steps: [ { id: d, op: select, kind: document } ] } }
  - reckon:
      id: by-month
      reading:
        what: "the agency's payments, month by month, as months fall where Sam lives"
        zone: Europe/Berlin
        steps:
          - { id: this, op: select, kind: contract, where: [ { path: bean, "=": agency-noor } ] }
          - { id: paid, op: select, of: this, entries: pay }
          - { id: months, op: group, of: paid, path: at, level: month, system: gregorian-civil }
          - { id: per-month, op: count, of: months }
---
Noor has represented The Salt Road since June.
```

<!-- example: beans/noor.md -->
```markdown
---
bean: noor
kind: person
title: "Noor — Sam's literary agent"
summary: "A literary agent; she places Sam's novel."
statements:
  - say:    { by: sam, at: now }
  - own:    { by: theone, of: self }
  - answer: { by: self, of: self, as: law }
---
Noor, of a small literary agency.
```

Each placing is its own agreement, with the advance the house pays. Heron's offer held for three weeks: a clause holds
only within its window, an extent. The editor who read the book at Heron has given no consent to be kept here by name,
so she is written under an **opaque id** — `python3 bin/held.py person` mints it, and holds her name off git —
and what `concern`s her names her by that id alone. Heron is owned by its shareholders, whom nobody named.

<!-- example: beans/heron-books.md -->
```markdown
---
bean: heron-books
kind: org
title: "Heron Books — a publisher"
summary: "A small publishing house; it publishes The Salt Road at home."
statements:
  - say:    { by: sam, at: now }
  - own:    { by: { someone: person }, of: self, note: "its shareholders" }
  - answer: { by: self, of: self, as: law }
---
A publisher.
```

<!-- example: beans/salt-road-signed.md -->
```markdown
---
bean: salt-road-signed
kind: document
title: "salt-road-signed — the signed publishing contract"
summary: "The contract Sam and Heron Books signed for The Salt Road, as a scanned copy."
statements:
  - say: { by: sam, at: now }
  - own: { by: sam, of: self }
  - be:  { by: self, at: unknown, as: location, note: "a scanned file; where it is kept was not said" }
---
Eleven pages, signed by both.
```

<!-- example: beans/salt-road-heron.md -->
```markdown
---
bean: salt-road-heron
kind: contract
title: "salt-road-heron — The Salt Road placed with Heron Books"
summary: "Heron Books publishes The Salt Road at home, for an advance."
statements:
  - say:        { by: sam, at: now }
  - own:        { by: theone, of: self }
  - answer:     { by: sam, of: self, as: law }
  - answer:     { by: heron-books, of: self, as: law }
  - agree:      { id: signed, by: sam, of: "The Salt Road, published at home", through: salt-road-signed, as: author, at: 2026-10-20 }
  - agree:      { by: heron-books, of: "The Salt Road, published at home", through: salt-road-signed, as: publisher, at: 2026-10-20 }
  - agree:      { by: noor, of: "The Salt Road, published at home", through: salt-road-signed, as: agent }
  - pay:        { id: advance-paid, by: heron-books, to: sam, of: { count: "2000.00", unit: XTS } }
  - obligatory: { id: advance, of: advance-paid, through: self, note: "Heron pays the author an advance on signing" }
  - permitted:  { id: offer, of: signed, through: heron-books, note: "Heron holds its offer open" }
  - be:         { id: home, by: self, at: walk-placing, as: order }
  - move:       { by: noor, of: self, through: home, at: [now, "walk-placing#submitted"] }
  - move:       { by: heron-books, of: self, through: home, at: [now, "walk-placing#read"] }
  - move:       { by: heron-books, of: self, through: home, at: [now, "walk-placing#offered"] }
  - move:       { by: sam, of: self, through: home, at: [now, "walk-placing#contracted"] }
details:
  offer: { during: 2026-10-01/2026-10-21, state: met }
  advance: { state: met }
---
Signed in October.
```

<!-- example: beans/p-7d2e41c9.md -->
```markdown
---
bean: p-7d2e41c9
kind: person
title: "p-7d2e41c9"
summary: "a person"
statements:
  - say:    { by: sam, at: now }
  - own:    { by: theone, of: self }
  - answer: { by: self, of: self, as: law }
---
A person.
```

<!-- example: beans/heron-report.md -->
```markdown
---
bean: heron-report
kind: document
title: "heron-report — the editor's report on The Salt Road"
summary: "The report Heron's editor wrote on the manuscript, which Noor passed on."
statements:
  - say:     { by: sam, at: now }
  - own:     { by: sam, of: self }
  - concern: { of: [p-7d2e41c9] }
  - be:      { by: self, at: unknown, as: location, note: "a file; where it is kept was not said" }
---
Two pages; the editor asks for a shorter middle.
```

`python3 bin/daftar.py ledger agency-noor` reads what each `pay` gave and the clause each stands under; what each
clause occurs for (its form's `each`, a reading of the garden) is read with it, occurrence by occurrence, with what each
payment `settles` of it and what is still owed. `python3 bin/daftar.py
reckon agency-noor#by-month` reads the month's report, each time it is asked and never stored.

## A tile workshop: staff, their leave, a tiler booked on one job at a time

Sam also runs a small tile workshop. Lale works there as a tiler; she has twenty days' leave in each year, is sent out
to lay floors in customers' houses, and teaches an evening class twice a week. Taking leave and teaching are acts the
core has no verb for, so the garden says its own law in `VOCAB.md`: two **verb rows**, in the form of
`core/law/verbs.yaml`, each with the roles it takes and which it requires — a RULE-CHANGE, as every row of the law is.
Lale's staff number is the workshop's to give, once, so the workshop is a namespace of the garden's too. And the rule
that one tiler is never on two jobs over the same days is the garden's own: `attend` is **exclusive** here, so the gate
refuses one being attending twice over overlapping days, across every bean — what was declined holds nothing.

<!-- example-front-matter: VOCAB.md -->
```yaml
verbs:
  - verb: leave
    meaning: "to be on leave under an employment agreement, for a span of whole days"
    roles: { by: { shape: being }, through: { shape: statement }, at: { shape: position } }
    required: [by, at]
  - verb: teach
    meaning: "to teach a class: who teaches, the class, and when"
    roles: { by: { shape: being }, of: { shape: being }, at: { shape: position } }
    required: [by, of]
namespaces:
  - { namespace: tile-workshop, once: "true", meaning: "the staff numbers the tile workshop gives" }
exclusive:
  - { verb: attend, why: "one tiler is never on two jobs over the same days" }
```

`exclusive` is one rule a garden may add; any other is a **reading** of the garden's own (MODEL.md, *A garden's own checks*).
A **rule** refuses, and an **expectation** only tells. Say the workshop wants no nickname given to two beings, and expects a
person to have said where each machine stands:

```yaml
namespaces:
  - { namespace: nickname, once: "false", meaning: "what the workshop calls its machines" }
rules:
  - rule: one-nickname
    says: "a nickname is given to one being alone, so a job sheet names one machine"
    reading:
      steps:
        - { id: names, op: select, entries: name, where: [ { path: by, "=": nickname } ] }
        - { id: given, op: gather, of: names, by: as, path: of, as: held, last: "true" }
        - { id: twice, op: select, of: given, where: [ { path: held.count, "≥": { count: "2", unit: item } } ] }
      refuse:
        - { of: twice, at: as, message: "{as} names {held.values:set}" }
expectations:
  - expectation: place-said
    says: "where a machine stands, a person has said"
    reading:
      steps:
        - { id: places, op: select, entries: be, where: [ { path: as, "=": place } ] }
        - { id: st, op: describe, of: places, as: st }
        - { id: says, op: select, entries: say }
        - { id: what, op: describe, of: says, at: of, as: what }
        - { id: unsaid, op: join, of: st, with: what, "on": { st.place: what.place }, keep: unmatched }
      tell:
        - { of: unsaid, message: "{by} is at {at}, and no person has said so" }
```

The gate refuses a second machine of one nickname as it refuses what the law refuses. The expectation refuses nothing:
`python3 bin/waiting.py --expected` tells each place no person has said, `saw#stands.place-said`, and Sam answers one by
saying it (`say: { by: sam, of: [stands], at: now }`), or that it stays as it is: `contingent: { id: fine, of:
stands.place-said }`, known by Sam's own `say`. What a tool's own code checks belongs here, once, where every writer meets it.

The workshop is an organisation; its phone is written as the world dials it, `+` and the country code first (E.164).

<!-- example: beans/tile-workshop.md -->
```markdown
---
bean: tile-workshop
kind: org
title: "tile-workshop — Sam's tile workshop"
summary: "A small workshop that lays and sells tiles, and teaches an evening class."
statements:
  - say:  { by: sam, at: now }
  - name: { by: e164, of: self, as: "+15555550123" }
  - own:  { by: sam, of: self }
---
Sam's workshop.
```

Her employment is an agreement, and her consent to be written here by name. Her leave is an **allowance**: twenty days
in each year, which she `hold`s; each span she takes is a statement of the garden's own verb. How much of it is used
within a year is read from the spans she took, which a reading selects — `reckon`, the statements of the verb `leave`
— the window it is counted in, and what uses it, are the clause's form (`within`, `used_by`): nothing stores a balance to
drift from the spans it was counted from.

<!-- example: beans/lale-employment.md -->
```markdown
---
bean: lale-employment
kind: contract
title: "lale-employment — Lale tiles for the workshop"
summary: "Lale is employed as a tiler, with twenty days' leave in each year."
statements:
  - say:        { by: sam, at: now }
  - own:        { by: theone, of: self }
  - answer:     { by: tile-workshop, of: self, as: law }
  - answer:     { by: lale, of: self, as: law }
  - agree:      { by: tile-workshop, of: self, through: spoken, as: employer, at: 2026-03-01 }
  - agree:      { id: employed, by: lale, of: self, through: spoken, as: employee, at: 2026-03-01 }
  - hold:       { id: allowance, by: lale, of: { count: "20", unit: d } }
  - obligatory: { id: leave, of: allowance, through: self, note: "the workshop gives Lale twenty days' leave in each year", clause: { within: { of: time, in: gregorian-civil, level: year, count: "1" }, used_by: leave-taken } }
  - leave:      { id: summer, by: lale, through: employed, at: 2026-07-06/2026-07-17 }
  - leave:      { id: late-august, by: lale, through: employed, at: 2026-08-24/2026-08-28, note: "her sister's wedding" }
  - reckon:     { id: leave-taken, reading: { what: "the spans of leave Lale has taken", steps: [ { id: this, op: select, kind: contract, where: [ { path: bean, "=": lale-employment } ] }, { id: l, op: select, of: this, entries: leave } ] } }
---
Lale started in March.
```

What a person lets others read of her is **hers to grant**, on her own bean: nobody but the gardener reads what no grant
opens. Lale lets the workshop read her phone number, and nothing more of her.

<!-- example: beans/lale.md -->
```markdown
---
bean: lale
kind: person
title: "Lale — a tiler at the workshop"
summary: "A tiler; she lays floors and teaches the evening class."
statements:
  - say:    { by: sam, at: now }
  - name:   { by: tile-workshop, of: self, as: "0007" }
  - name:   { id: phone, by: e164, of: self, as: "+15555550147" }
  - own:    { by: theone, of: self }
  - answer: { by: self, of: self, as: law }
  - grant:  { by: self, to: [tile-workshop], of: [phone], as: read, why: "the workshop rings her when a job moves" }
---
Lale, a tiler.
```

Each job is its own agreement with the customer, whom nobody named. Lale `attend`s it for the days she is on it. A job
she was offered and turned down stays on record: the days she was asked for, and her `decline`. Take the `decline` off
the bathroom job and the gate refuses it: Lale, attending twice over overlapping days.

<!-- example: beans/job-kitchen-floor.md -->
```markdown
---
bean: job-kitchen-floor
kind: contract
title: "job-kitchen-floor — a kitchen floor laid"
summary: "The workshop lays a customer's kitchen floor; Lale is on it for a week."
statements:
  - say:        { by: sam, at: now }
  - own:        { by: theone, of: self }
  - answer:     { by: tile-workshop, of: self, as: law }
  - agree:      { by: tile-workshop, of: self, through: spoken, as: contractor, at: 2026-09-15 }
  - agree:      { by: { someone: person }, of: self, through: spoken, as: customer, at: 2026-09-15, note: "a customer across town" }
  - attend:     { by: lale, of: self, at: 2026-10-05/2026-10-09, note: "as tiler" }
  - pay:        { id: floor, by: { someone: person }, to: tile-workshop, of: { count: "1400.00", unit: XTS }, at: 2026-10-09 }
  - obligatory: { id: price, of: floor, through: self, note: "the customer pays for the floor, tiles and labour" }
---
Forty square metres, grey.
```

<!-- example: beans/job-bathroom-wall.md -->
```markdown
---
bean: job-bathroom-wall
kind: contract
title: "job-bathroom-wall — a bathroom wall, turned down"
summary: "A customer asked for Lale in the same week; she turned it down."
statements:
  - say:     { by: sam, at: now }
  - own:     { by: theone, of: self }
  - answer:  { by: tile-workshop, of: self, as: law }
  - agree:   { by: tile-workshop, of: self, through: spoken, as: contractor, at: 2026-09-18 }
  - agree:   { by: { someone: person }, of: self, through: spoken, as: customer, note: "a neighbour of the kitchen customer" }
  - attend:  { id: asked, by: lale, of: self, at: 2026-10-07/2026-10-08, note: "as tiler" }
  - decline: { by: lale, of: asked, at: 2026-09-18 }
---
Asked for the same week; declined.
```

The evening class repeats, two evenings each week, two hours each, with a **closure** on a holiday; the materials fee
binds every pupil, however many there are; the kiln fee is in force only once a firing is booked. A recurrence, a
closure, a fee on every party of a role, and a clause in force while a reading holds are the clause's form, `clause`;
the reading it names is a `reckon` statement, and the role it binds is one some party agreed `as`. A pupil who withdrew stays on record,
with her `decline`. Pupils nobody named here are `someone`.

<!-- example: beans/kiln-firing-nov.md -->
```markdown
---
bean: kiln-firing-nov
kind: event
title: "kiln-firing-nov — the class's tiles fired"
summary: "The kiln is booked for the class's tiles in November."
statements:
  - say:    { by: sam, at: now }
  - name:   { by: sam, of: self, as: "event:kiln-firing-2026-11" }
  - be:     { by: self, at: "2026-11-20 09:00+01:00" }
  - own:    { by: theone, of: self }
  - answer: { by: sam, of: self, as: law }
  - answer: { by: lale, of: self, as: keeping, note: "she keeps the kiln for it, as its host" }
---
One firing.
```

<!-- example: beans/evening-class.md -->
```markdown
---
bean: evening-class
kind: contract
title: "evening-class — tiles made by hand, two evenings a week"
summary: "Lale teaches a class on Tuesday and Thursday evenings; each pupil pays for materials and a firing."
statements:
  - say:        { by: sam, at: now }
  - own:        { by: theone, of: self }
  - answer:     { by: tile-workshop, of: self, as: law }
  - answer:     { by: lale, of: self, as: law }
  - agree:      { id: taught, by: tile-workshop, of: self, through: spoken, as: school, at: 2026-09-20 }
  - agree:      { by: lale, of: self, through: spoken, as: teacher, at: 2026-09-20 }
  - agree:      { by: { someone: person }, of: self, through: spoken, as: pupil, at: 2026-09-22, note: "a pupil from the street" }
  - agree:      { by: { someone: person }, of: self, through: spoken, as: pupil, at: 2026-09-23, note: "a pupil from the library's notice" }
  - decline:    { by: { someone: person }, of: taught, at: 2026-09-24, note: "a pupil who moved away" }
  - teach:      { id: lessons, by: lale, of: self, at: "2026-10-06T18:00+02:00" }
  - obligatory: { id: lesson, of: lessons, through: self, note: "Lale teaches the class", clause: { every: { of: time, in: iso-week, each: week, at: ["2", "4"], lasts: { of: time, measure: { count: "2", unit: h } }, closures: [ "2026-W44-4" ] } } }
  - pay:        { id: clay, by: { someone: person }, to: tile-workshop, of: { count: "30", unit: XTS }, at: 2026-10-06 }
  - obligatory: { id: materials, of: clay, through: self, note: "each pupil pays for clay and glaze", clause: { by_role: pupil } }
  - pay:        { id: firing, by: { someone: person }, to: tile-workshop, of: { count: "12", unit: XTS } }
  - obligatory: { id: kiln-fee, of: firing, through: self, note: "each pupil pays for the firing, once one is booked", clause: { by_role: pupil, when: { selection: firing-booked } } }
  - reckon:     { id: firing-booked, reading: { what: "a firing of the class's tiles is booked", steps: [ { id: f, op: select, kind: event, where: [ { path: bean, "=": kiln-firing-nov } ] } ] } }
---
Ten weeks, from October.
```

How much of her twenty days she has used within the year, and when the next lesson falls past the closure, are read
from the clauses' forms (`python3 bin/daftar.py ledger lale-employment`, `stale`); `python3 bin/daftar.py reckon
lale-employment#leave-taken` reads the spans she took.

## A beekeepers' co-op: its sites, its own codes, a reading disputed

Sam keeps two hives in a co-op. Hives are no kind the law has, so the garden adds one: a colony is a body, at the
level of a population. The co-op inspects hives by its own list of what is read at a hive — a **scheme** of codes held
as the garden's own extract, with its names in another language and how its codes relate. And it tabulates its own
apiary sites, a **place system** of the garden's own. Its `VOCAB.md` declares each as a row of the core's: a system of
positions (`systems`, in the form core/law/systems.yaml writes the standards' in), a scheme of codes (`schemes`, as
core/law/registries.yaml writes `knowledge_schemes`), and where the rows each names are kept (`files`). A position in
the garden's own system is a `be` as location as any other, and a code of its scheme fills a role as any other's.

<!-- example-front-matter: VOCAB.md -->
```yaml
kinds:
  - { kind: hive, nature: body, organisation: population, bios: living, meaning: "a colony of bees, and the box it lives in" }
systems:
  - system: apiary-site
    dimension: place
    complement: [stated, bearer]
    resolves_through: geographic
    levels: [ { level: valley }, { level: site } ]
    neighbours: counted
    cells_in: { registry: apiary-sites, take: code }
    overlay: { registry: apiary-site-changes }
    meaning: "the co-op's apiary sites, as its register tabulates them"
    pattern: '^apiary:[A-Z]+(-[0-9]+)?$'
    form_note: "`apiary:<code>` — `apiary:EAST-1`"
    example: "apiary:EAST-1"
    establishes: false
    why: "a site says roughly where, never which hive"
schemes:
  - scheme: hive-checks
    classifies: what a beekeeper reads of a hive at an inspection, and how
    holding: extract
    licence: CC0-1.0
    release: "the co-op's own, 2026"
    relations: hive-checks-relations
    labels: [ { language: fr, registry: hive-checks-fr, attribution: "traduction de la coopérative" } ]
    publisher: the co-op
    url: "extracts/hive-checks.tsv"
    levels: [ { level: check } ]
    neighbours: none
    sources: extracts/hive-checks.tsv
files:
  - { registry: apiary-sites, file: extracts/apiary-sites.tsv, key: code }
  - { registry: apiary-site-changes, file: extracts/apiary-site-changes.tsv, key: code }
  - { registry: hive-checks, file: extracts/hive-checks.tsv, key: code }
  - { registry: hive-checks-relations, file: extracts/hive-checks-relations.tsv, key: from }
  - { registry: hive-checks-fr, file: extracts/hive-checks-fr.tsv, key: code }
```

The tables are tab-separated, one row per cell or code. An overlay row changes a cell of the register — here a site
renamed when the co-op took on the meadow beside it — and says where that came from.

<!-- example: extracts/apiary-sites.tsv -->
```tsv
code	parent	level	name	point
EAST		valley	the east valley	EPSG:4326;10.42,20.31
EAST-1	EAST	site	the orchard	EPSG:4326;10.421,20.312
EAST-2	EAST	site	the mill field	EPSG:4326;10.418,20.305
WEST		valley	the west valley	EPSG:4326;10.30,20.28
```

<!-- example: extracts/apiary-site-changes.tsv -->
```tsv
code	parent	level	name	point	source
EAST-2	EAST	site	the mill field and meadow	EPSG:4326;10.418,20.305	the co-op's meeting of May 2026
```

<!-- example: extracts/hive-checks.tsv -->
```tsv
code	parent	name
brood		the brood a colony is raising
varroa-drop		the mites that fall from a colony in a day
queen-seen		whether the queen was seen
sticky-board		a board under the hive the mites fall onto
frame-count		frames counted one by one
```

<!-- example: extracts/hive-checks-relations.tsv -->
```tsv
from	to	rel
varroa-drop	sticky-board	requires
```

<!-- example: extracts/hive-checks-fr.tsv -->
```tsv
code	name
brood	couvain
varroa-drop	chute de varroas
queen-seen	reine vue
```

The co-op is an agreement among its members, and the consent of each to be written here by name. What members may
read of one another's hives is the agreement's to **grant**: each member reads every hive's inspections, and nobody
reads where a hive stands — a grant made `forbidden` is a ceiling, because hives are stolen. A grant is over a reading
(`of: [hives]`, every hive it holds, read each time) and to every member of another (`to: [members]`), and opens the
parts of each its `cover` names: the hives' readings (`measure`), and where each stands (`be.location`). The co-op also takes a
**stance on a field, within a place**: no member moves a colony across the border, a capability made `forbidden` — the
field it concerns its `as`, a code of a published scheme (and every code beneath it), and the country it holds in its
`at`.

<!-- example: beans/bee-coop.md -->
```markdown
---
bean: bee-coop
kind: contract
title: "bee-coop — the valley beekeepers' co-op"
summary: "Beekeepers who share an extractor, inspect by one list, and keep their sites to themselves."
statements:
  - say:        { by: sam, at: now }
  - own:        { by: theone, of: self }
  - answer:     { by: sam, of: self, as: law }
  - answer:     { by: derya, of: self, as: law }
  - agree:      { by: [sam, derya], of: self, through: spoken, as: member, at: 2026-04-10 }
  - grant:      { id: members-read-checks, by: self, to: [members], of: [hives], as: read, cover: { parts: [measure] }, why: "members compare their mite counts" }
  - grant:      { id: sites-closed, by: self, to: [members], of: [hives], as: read, cover: { parts: [be.location] }, why: "a hive's site is its keeper's own: hives are stolen" }
  - forbidden:  { of: sites-closed, through: self }
  - can:        { id: colonies-abroad, by: self, of: "move a colony across the border", as: "isced-f-2013:0811", at: "iso-3166:ZZ" }
  - forbidden:  { id: no-colonies-abroad, of: colonies-abroad, through: self, why: "a colony moved across the border can carry a mite the valley does not have" }
  - pay:        { id: extractor, by: { someone: person, at: self }, of: { count: "25", unit: XTS }, at: 2026-07-01 }
  - obligatory: { id: extractor-fee, of: extractor, through: self, note: "each member pays for the extractor's season", clause: { by_role: member, state: met } }
  - reckon:     { id: members, reading: { what: "the co-op's members: who agreed to it as a member", steps: [ { id: this, op: select, kind: contract, where: [ { path: bean, "=": bee-coop } ] }, { id: m, op: select, of: this, entries: agree, where: [ { path: as, "=": member } ] } ] } }
  - reckon:     { id: hives, reading: { what: "every hive the co-op's members keep", steps: [ { id: h, op: select, kind: hive } ] } }
  - reckon:     { id: hive-count, reading: { what: "how many hives there are", steps: [ { id: h, op: select, kind: hive }, { id: n, op: count, of: h } ] } }
---
Two members, for now.
```

<!-- example: beans/derya.md -->
```markdown
---
bean: derya
kind: person
title: "Derya — a beekeeper in the co-op"
summary: "A beekeeper; she keeps hives in the west valley."
statements:
  - say:    { by: sam, at: now }
  - own:    { by: theone, of: self }
  - answer: { by: self, of: self, as: law }
---
Derya, of the co-op.
```

A hive is where its readings live. Each reading is a `measure`: what was read, in the co-op's scheme, `of` the hive, its
value, when and by whom. How well the count is known is inside it (`u`, its standard uncertainty), how it was read is
its `method`, and a result that is no quantity — the queen seen — its `presence`. Where the hive stands is a `be` at a
site of the co-op's own system, how far that reaches in its form (`placed`). A colony has no name of its own — the number painted on its box is the box's,
given by Sam — so it is named by no namespace that gives once. Derya, looking at the same board the next day, **disputes**
Sam's count — a verdict, her `respond` to it, one for each observer — and neither edits the other. Brought to the co-op,
each side is heard in their own words, a `respond` with no verdict, and a person **rules** on the two: once every speaker
of what is ruled on has responded, and not before.

<!-- example: beans/hive-orchard-1.md -->
```markdown
---
bean: hive-orchard-1
kind: hive
title: "hive-orchard-1 — Sam's first hive, in the orchard"
summary: "A colony Sam keeps at the orchard site."
statements:
  - say:     { by: sam, at: now }
  - name:    { by: sam, of: self, as: HIVE-S1, note: "the number painted on its box" }
  - own:     { by: sam, of: self }
  - be:      { id: site, by: self, at: "apiary:EAST-2", as: location, placed: { openness: elsewhere } }
  - measure: { id: mites-june, by: sam, of: self, as: "hive-checks:varroa-drop", value: { count: "14", unit: "{item}", u: { count: "3", unit: "{item}" } }, method: "hive-checks:sticky-board", at: 2026-06-12 }
  - measure: { id: queen-june, by: sam, of: self, as: "hive-checks:queen-seen", presence: present, at: 2026-06-12 }
  - respond: { id: second-count, by: derya, of: [mites-june], as: disputes, note: "the board had been in two days, not one" }
  - respond: { by: sam, of: [mites-june, second-count], through: "I cleared the board the day before", at: 2026-06-20 }
  - respond: { by: derya, of: [mites-june, second-count], through: "the date on the board says otherwise", at: 2026-06-20 }
  - rule:    { by: sam, of: [mites-june, second-count], at: 2026-06-20, note: "count again, the board cleared by both of us" }
---
A strong colony.
```

`python3 bin/daftar.py where apiary:EAST-2` reads the site within its valley, by the name the overlay gives it, with
its source, and `python3 bin/daftar.py reckon bee-coop#hive-count` counts the hives. Whether Derya may read a hive's
inspections, or its site, is asked of the grants (`python3 bin/pass.py`, `may`). A grant that lets someone else decide
what only the gardener may — a grant to ratify — is the gardener's alone to give, on the gardener's own bean.

## Two candles burnt side by side: a reading that brings an order into force

Sam makes candles from the co-op's wax. A shop in town will stock them if a beeswax candle burns down no faster than the
paraffin one it sells now. So Sam lights one of each on the same evening and reads their heights every hour. A candle is
a body of matter, a kind the law has not: the garden adds it. Each hour's heights are a series on the candle's own
bean; the ruler reads to a fifth of a millimetre, and every height carries that uncertainty. The beeswax candle came to
be through Sam's own hands.

<!-- example-front-matter: VOCAB.md -->
```yaml
kinds:
  - { kind: material, nature: body, matter: material, meaning: "a body of matter kept and used: a candle" }
```

<!-- example: beans/candle-beeswax.md -->
```markdown
---
bean: candle-beeswax
kind: material
title: "candle-beeswax — a pillar candle of the co-op's wax"
summary: "A beeswax pillar candle, its height read each hour as it burns."
statements:
  - read: { by: sam, at: now }
  - name: { by: sam, of: self, as: CANDLE-BW-01 }
  - own:  { by: sam, of: self }
  - come: { by: self, through: [sam] }
  - record:
      id: burn
      of: self
      series:
        grid: { of: time, in: gregorian-civil, every: { count: "1", unit: h }, from: "2026-11-01 18:00+01:00" }
        unit: h
        holds:
          - { name: height, quantity: length, unit: mm, stands_for: point, between: linear, u: { count: "0.2", unit: mm } }
        rows: |
          height
          200
          191
          182
          173
          164
          155
---
Poured in October.
```

<!-- example: beans/candle-paraffin.md -->
```markdown
---
bean: candle-paraffin
kind: material
title: "candle-paraffin — the shop's paraffin candle"
summary: "The paraffin pillar candle the shop sells, burnt beside the beeswax one."
statements:
  - read:    { by: sam, at: now }
  - name:    { by: sam, of: self, as: CANDLE-PF-01 }
  - own:     { by: sam, of: self }
  - acquire: { of: self, from: { someone: org }, as: bought, note: "bought at the shop" }
  - record:
      id: burn
      of: self
      series:
        grid: { of: time, in: gregorian-civil, every: { count: "1", unit: h }, from: "2026-11-01 18:00+01:00" }
        unit: h
        holds:
          - { name: height, quantity: length, unit: mm, stands_for: point, between: linear, u: { count: "0.2", unit: mm } }
        rows: |
          height
          200
          190
          180
          170
          160
          150
---
Bought at the shop.
```

What share of each candle burnt away is a **reading**, step by step: its first height and its last, their difference,
and that divided by where it began. The two shares compared say whether the beeswax burnt down no faster; compared
within a band, whether the two burnt down alike within a hundredth. Where the uncertainty is too wide to decide, the
answer is NOT KNOWN — never rounded to either. The shop's order is a clause in force while the first reading holds:
because the candles say so, not because anyone set it. Each reading is a `reckon` statement, its series named as the
statement that records it, `candle-beeswax#burn`; the clause's condition is its form's `when`, the reading that brings
it into force.

<!-- example: beans/candle-supply.md -->
```markdown
---
bean: candle-supply
kind: contract
title: "candle-supply — beeswax candles for the shop in town"
summary: "The shop orders Sam's beeswax candles if they burn down no faster than its paraffin ones."
statements:
  - say:        { by: sam, at: now }
  - own:        { by: theone, of: self }
  - answer:     { by: sam, of: self, as: law }
  - agree:      { by: sam, of: self, through: spoken, as: maker, at: 2026-10-28 }
  - agree:      { by: { someone: org }, of: self, through: spoken, as: buyer, at: 2026-10-28, note: "a candle shop in town" }
  - pay:        { id: forty, by: sam, to: { someone: org }, of: { count: "40", unit: "{item}" }, note: "forty beeswax candles, to the shop" }
  - obligatory: { id: first-order, of: forty, through: self, note: "the shop orders forty beeswax candles", clause: { when: { selection: burns-no-faster } } }
  - reckon:
      id: worn-beeswax
      reading:
        what: "the share of the beeswax candle burnt away"
        steps:
          - { id: first, op: window, series: "candle-beeswax#burn", by: first }
          - { id: last, op: window, series: "candle-beeswax#burn", by: last }
          - { id: gone, op: difference, of: first, with: last }
          - { id: worn, op: divide, of: gone, with: first }
  - reckon:
      id: burns-no-faster
      reading:
        what: "whether the beeswax burnt down no faster than the paraffin"
        steps:
          - { id: bw-first, op: window, series: "candle-beeswax#burn", by: first }
          - { id: bw-last, op: window, series: "candle-beeswax#burn", by: last }
          - { id: bw-gone, op: difference, of: bw-first, with: bw-last }
          - { id: bw, op: divide, of: bw-gone, with: bw-first }
          - { id: pf-first, op: window, series: "candle-paraffin#burn", by: first }
          - { id: pf-last, op: window, series: "candle-paraffin#burn", by: last }
          - { id: pf-gone, op: difference, of: pf-first, with: pf-last }
          - { id: pf, op: divide, of: pf-gone, with: pf-first }
          - { id: slower, op: compare, of: bw, with: pf, is: at-most }
  - reckon:
      id: alike
      reading:
        what: "whether the two burnt down alike, within a hundredth"
        steps:
          - { id: bw-first, op: window, series: "candle-beeswax#burn", by: first }
          - { id: bw-last, op: window, series: "candle-beeswax#burn", by: last }
          - { id: bw-gone, op: difference, of: bw-first, with: bw-last }
          - { id: bw, op: divide, of: bw-gone, with: bw-first }
          - { id: pf-first, op: window, series: "candle-paraffin#burn", by: first }
          - { id: pf-last, op: window, series: "candle-paraffin#burn", by: last }
          - { id: pf-gone, op: difference, of: pf-first, with: pf-last }
          - { id: pf, op: divide, of: pf-gone, with: pf-first }
          - { id: same, op: compare, of: bw, with: pf, is: equal, band: { count: "0.01", unit: "1" } }
---
Agreed at the shop, the trial to decide.
```

`python3 bin/daftar.py reckon candle-supply#worn-beeswax` reads 0.225, with its uncertainty and every step it took;
`candle-supply#burns-no-faster` is true, and `candle-supply#alike` is false — two and a half hundredths apart. Nothing is
written back: change a height and the next reading says so.

## What harm can come of: sealed before it is committed

A value that could harm a person if it left the garden — a code of a scheme the garden marks special-category, a
reading of a body — is SEALED before the commit that would carry it, and the gate refuses it unsealed. A sealed
statement keeps its verb and its id, and holds in place of its roles a pointer to a store this host keeps off git —
`held: "root:<root>/<32 hexadecimal digits>"` — and the word it is held on, `while` a statement holds: here Lale's own
`agree` to her employment. Nothing else goes beside it: a note that said what is sealed would say it in git.
`python3 bin/held.py put <bean> <id> --basis <bean>#<their agree> [--until <day>]` moves what it said to the store,
with the day it is to be erased by, mints the pointer, and prints the one journal line the save carries, `- held:
<bean> <id> added`; the gate refuses a seal the entry does not say, and the hook a pointer the store here does not
hold. So the order is: write, seal, save.

<!-- example-statements: beans/lale.md -->
```yaml
  - measure: { id: back, held: "root:personal/7f3c9a1e0b2d4c6e8a9f1b3d5c7e9a0b", while: "lale-employment#employed", why: "special-category, held on her employment" }
  - say:     { by: sam, of: [back], at: now }
```

A statement added to a bean already saved comes with the act that knows it, as here: the act the bean already holds
knew only what was there when it was made.

A value committed before it was sealed is in the history of every clone, every bundle and every hub the garden was
pushed to, and a seal made now takes none of it back. Taking it out rewrites the history, which is the gardener's
decision and the work of everyone who holds a copy:

1. Seal it, and save: the tree no longer carries it.
2. In one clone, rewrite every commit that held it — `git filter-repo --replace-text <a file of the values>` (a tool of
   its own, not part of git) does. Every commit from the first that held it gets a new id.
3. Replace every other copy: push the rewritten history to the hub with `--force`, and have each other clone deleted and
   cloned again. A copy that is not replaced still holds the value, and a merge from it brings it back.
4. Say what was done in the journal, by path and never by value.

## A bean renamed

A being keeps what is known of it when its bean takes another name, and the commit that renames it says so. Move the
file (`git mv beans/<old>.md beans/<new>.md`), write its `bean:` anew, and each bean that names it to name the new one,
then save with the line `- renamed: [[<old>]] → [[<new>]]` in the entry: the gate reads the bean it was as the renamed
one's parent, as a merge reads a parent, so the acts it held keep the moments they were known at. Without the line each
act is new in that commit, and a moment history recorded is refused.

## A value the law does not have yet

First ask whether it is a value at all. The NAS runs its vendor's operating system, which no table of the law lists: but
what a machine runs is a being, so the OS is a bean of its own, and the NAS `run`s it. Nothing in the law changes.

A value that is a row of a table the verbs name — a job, a form of words, a sensitivity — is added **for this garden**
in `VOCAB.md`, under `tables`, and proposed upstream if others will need it (`CONTRIBUTING.md`). The NAS also keeps the
laptop's backups, a job the `jobs` table has not. Editing `VOCAB.md` changes the law, so the entry that goes with it
says RULE-CHANGE; commit the row with the first bean that uses it, as one change. A row nothing uses yet — the NAS is to
drive the printer too, one day — says so, by a reason of `core/law/vacancies.yaml` and the words beside it:

<!-- example-front-matter: VOCAB.md -->
```yaml
tables:
  jobs:
    - backup-target
    - { row: print-server, vacant: prediction, why: "the printer moves beside the NAS when the desk is cleared" }
```

<!-- example: beans/nas-os.md -->
```markdown
---
bean: nas-os
kind: program
title: "nas-os — the NAS vendor's operating system"
summary: "A vendor's Linux-based NAS operating system."
statements:
  - read:     { by: sam, at: now }
  - classify: { of: self, as: "technology:linux" }
---
The NAS's operating system.
```

<!-- example: beans/nas.md -->
```markdown
---
bean: nas
kind: host
title: "nas — Sam's home NAS"
summary: "A NAS at home: file storage, and the web server for example.org."
statements:
  - read:   { by: sam, at: now }
  - name:   { by: unknown, of: self, as: NAS-0042, note: "the serial on its label; its maker is not recorded" }
  - name:   { by: sam, of: self, as: nas }
  - own:    { by: sam, of: self }
  - answer: { by: sam, of: self, as: keeping }
  - do:     { by: self, as: file-server }
  - do:     { by: self, as: web }
  - do:     { by: self, as: backup-target }
  - run:    { by: self, of: nas-os }
details:
  provides_habitat: linux-baremetal
---
The NAS.
```

If a later release adds the same row to the law, the gate refuses the garden's copy as a second row of one name: delete
it then. A job the NAS stops doing for a while leaves its row in the law, said vacant in the commit that takes its `do`
out; the row stands when the job comes back, with nothing to change in `VOCAB.md`.

## A kind of fact the core has no verb for

First look again: most facts are statements of a verb the law has. That a machine is rented, from whom, and when the
next rent falls due is `acquire … as: rented` and a `pay` with its day:

<!-- example-check: beans/vps-a.md -->
```yaml
  - pay:    { id: rent, by: sam, of: unknown, at: 2027-01-15, note: "the next rent, to the hosting provider" }
```

A fact no verb says is kept in `details`, whole, until it recurs. When it does, give it a verb **in this garden**: a row
of `VOCAB.md`'s `verbs`, in the form of `core/law/verbs.yaml` — its `meaning`, the roles it takes and what fills each
(`shape`: being, statement, position, quantity, row or text, and `many` where it takes a list), and which are
`required` — as the tile workshop's `leave` and `teach` are, above. A row is law, so it is a RULE-CHANGE, and the gate
enforces it the moment it is committed, with no code anywhere. A row that proves general is proposed to the core.

## A page of drawings (`view` profile)

A page draws what the garden keeps — a procedure, a machine — at four lenses: a story for a newcomer, the drawing itself,
its vital sign for whoever is on call, and a card of each part's own facts. It is the `view` profile, whose verb is
`draw`, and its asset, `assets/view/`. The garden takes the profile by its name in `VOCAB.md` — in a garden that runs,
`python3 bin/dmupgrade.py <the release GARDEN.md records> --extend view`, a RULE-CHANGE that brings the asset:

<!-- example-front-matter: VOCAB.md -->
```yaml
profiles:
  - view
```

The drawings are the garden's own code: copy `assets/view/templates/drawings.py` to `drawings/bakery.py` and draw with
the kit it imports. Each drawing is a `draw` of what it draws, its `id` the key the drawing module draws it by, holding
the form `drawing` (core/law/profiles.yaml): its story, the question each lens asks, its operate shape, what the page
cannot see, where a person may act, and the live values that sit on it (`values`). The page is a `draw` of its
drawings, in the order it shows them, holding the form `page`: its drawing module, the parts a reader looks up, and the
facts a card shows. A machine the page draws, and the page:

<!-- example: beans/oven-a.md -->
```markdown
---
bean: oven-a
kind: host
title: "The bakery's first oven"
summary: "The oven that bakes the morning's orders."
statements:
  - read: { by: sam, at: now }
  - name: { by: unknown, of: self, as: SN-OVEN-0042, note: "the serial on its plate; its maker is not recorded" }
  - own:  { by: sam, of: self }
---
The first oven.
```

<!-- example: beans/bakery-page.md -->
```markdown
---
bean: bakery-page
kind: service
title: "The bakery, drawn"
summary: "The page of drawings of the bakery's orders."
statements:
  - say:  { by: sam, at: now }
  - own:  { by: sam, of: self }
  - be:   { by: self, at: "uri:https://bakery.example.org/drawings/", as: location }
  - draw: { id: orders, by: self, of: [oven-a], drawing: { purpose: "Every order in stock is baked the same morning.", outcome: "The morning's orders leave the oven by nine.", stages: [ { label: "Check the stock", doer: "whoever takes the order" }, { label: "Bake", doer: "oven-a", beings: [ { being: oven-a } ] }, { label: "Hand it over", doer: "the counter" } ], questions: [ { lens: orient, ask: "How does an order become bread?" }, { lens: operate, ask: "Is the oven baking?" } ], actions: [ { element: preheat, tool: preheat, confirm: "Preheat oven-a now?" } ], archetype: health-chain, blind: [ { what: "the oven's temperature", why: "no monitor reads it yet" } ] } }
  - draw: { id: page, by: self, of: [orders], page: { drawings: "file:drawings/bakery.py", reference: [ { being: oven-a, what: "bakes the orders" } ] } }
---
The bakery's page of drawings.
```

Then `python3 assets/view/bin/view.py check`, and `python3 assets/view/bin/view.py report --out map/bakery.html` for
the page itself; an author's choices made on that page are written back by `view.py import`, each `draw` it changes
replaced through `bin/safe.py`. A button (`actions`) asks the host for a tool by name; only the host's own configuration
makes a tool run anything.

## Say what a thing is, in the world's shared terms (`knowledge` profile)

A code of a scheme of our knowledge tree is one value wherever it is written, `<scheme>:<code>`. `classify` says what a
being is; `use` says what it rests on — a technology, a field of knowledge. The gate checks every code against its
scheme, and an invented code is refused.

<!-- example-check: beans/nas.md -->
```yaml
  - use:      { by: self, of: "technology:samba" }
  - use:      { by: self, of: "isced-f-2013:0612", note: "network file sharing" }
```

<!-- example-check: beans/sam.md -->
```yaml
  - classify: { of: self, as: "isco-08:2522" }
```

Today `python3 bin/knowledge.py find <word>` finds a code, and `show <scheme> <code>` shows its ancestry and, for a
technology, its official documentation.

## Where each amount belongs: analytic accounting (`accounting` profile)

Keep your plans and their accounts as a scheme of your own, in `VOCAB.md` and a file beside it — a plan is a code at the
first level, an account one beneath it. A garden's own scheme is a row of the core's `schemes`, and its file a row of
`files`:

```yaml
schemes:
  - { scheme: analytic, classifies: "where this garden's amounts belong", holding: extract, publisher: the gardener,
      url: "file:extracts/analytic.tsv", levels: [ { level: plan }, { level: account } ], neighbours: none,
      sources: extracts/analytic.tsv }
files:
  - { registry: analytic, file: extracts/analytic.tsv, key: code }
```

`extracts/analytic.tsv` holds `code`, `level`, `parent` and `name`, one account a row; a new account is a new row, saved
with its journal entry like any other write. Then a payment is `book`ed where it belongs, each plan on its own, in
shares of whole parts:

The `book` statement is the `accounting` profile's, which the garden takes by its name:

<!-- example-front-matter: VOCAB.md -->
```yaml
profiles:
  - accounting
```

<!-- example-check: beans/vps-a.md -->
```yaml
  - pay:  { id: september, by: sam, of: { count: "100.00", unit: TRY }, note: "the server's rent for September" }
  - book: { of: september, to: "analytic:orchard", share: "60" }
  - book: { of: september, to: "analytic:workshop", share: "40" }
  - book: { of: september, to: "analytic:engineering", share: "1" }
```

What an account holds is read, never stored: `apportion`, a step of a reading (`python3 bin/daftar.py reckon`).

| an ERP's analytic accounting | daftar |
|---|---|
| `account.analytic.plan` | a code at level `plan` of the garden's analytic scheme |
| `account.analytic.account` (`code`, `plan_id`) | a code at level `account`, its `parent` the plan |
| `account.move.line.analytic_distribution` | `book` statements of the payment — a percentage is a share |
| budget lines of an analytic account | `book` statements of the clause's payment |
| `account.analytic.line` | not stored: read from the payments each time it is asked |

## The books of an entity: a chart, and each booking a move (`accounting` profile)

Double entry is the same machinery. A chart of accounts is a scheme of your own whose rows also say what each account
is — the scheme names the profile's form, `form: chart` — and a booking moves an amount from one account to another.
Value moves as a charge: it leaves one position and arrives at another, and what an account holds is what arrived
there less what left it, read each time and never stored. No chart is privileged: yours, or a standard's kept as a
scheme.

```yaml
schemes:
  - { scheme: books, classifies: "Sam's chart of accounts", holding: extract, publisher: the gardener,
      url: "file:extracts/books.tsv", levels: [ { level: group }, { level: account } ], neighbours: none,
      sources: extracts/books.tsv, form: chart }
files:
  - { registry: books, file: extracts/books.tsv, key: code }
```

`extracts/books.tsv` holds the scheme's columns and the form's: `element`, what an account is — a row of the profile's
`elements`, the IFRS Conceptual Framework's five — stated on a group and inherited by the accounts beneath it;
`stands_for`, the being an account is (a bank account, a card, a cash box), one account a being; `parties`, the kinds
of being whose current accounts it holds; `role`, the part it plays in the books' readings (a row of the profile's
`account_roles`), one account a role; and `closed`, the day after which nothing is booked to it — an account a booking
used is closed, never deleted. A booking names a postable account, one no account has for its
parent:

```text
code	level	parent	name	element	stands_for	parties	role	closed
1	group		assets	asset				
11	account	1	the bank account		bank-a			
13	account	1	people who owe Sam, or whom Sam owes			person		
19	account	1	awaiting an account				awaiting	
2	group		liabilities	liability				
21	account	2	the card		card-a			
3	group		equity	equity				
31	account	3	opening balances				earnings	
6	group		expenses	expense				
61	account	6	food					
62	account	6	rent					
```

A booking names `from`, `to`, or both, and the day it is booked on is its `at`, else the day of what it books. Where it
books a payment and names one side, the other is read from the payment: the account that stands for its `through`, and
each other bearer's current account for the share they bear — as `bin/ledger.py` reads who owes whom. The books' opening
is an `open` of the books' bean, and each of its bookings names both sides and an amount. A mistake is never taken out:
the move is booked again in the reverse sense, `sense: "-1"`, naming no side, from the day of the correction.

<!-- example-check: beans/vps-a.md -->
```yaml
  - open: { id: opened, by: sam, of: self, at: "2026-09-01" }
  - book: { id: o1, of: opened, from: "books:31", to: "books:11", share: { count: "500.00", unit: TRY } }
  - pay:  { id: october, by: sam, of: { count: "100.00", unit: TRY }, at: "2026-10-02", note: "the server's rent for October" }
  - book: { id: b1, of: october, from: "books:21", to: "books:61" }
  - book: { id: r1, of: b1, sense: "-1", at: "2026-10-05", why: "it was the rent, not food" }
  - book: { id: b2, of: october, from: "books:21", to: "books:62", at: "2026-10-05" }
```

A bank's line, read from its file, and the payment as you recorded it are records of one movement: `match` says so, and
it is counted once. Their amounts agree in each currency, and a payment is matched once in an entity's books:

```yaml
  - match: { of: ["statement-10#line-4", "rent-october#paid"], at: "2026-10-06" }
```

The books are read, never written: `python3 assets/accounting/bin/books.py trial --unit TRY` is the trial balance, and
`vouchers`, `ledger <code>`, `pl`, `balance` and `open` the rest (the profile's asset, `assets/accounting/README.md`).
A period is closed by pinning the books' reading through its last day at a commit — after that, a payment, booking or
match those books read on a day in the period is not changed: a correction is the move's reverse, after the day.

```yaml
  - reckon: { id: books-2026-09, reading: { what: "the books through September", steps: [ { id: through, op: books, to: "2026-09-30" } ] } }
  - pin: { id: closed-09, of: [books-2026-09], at: [now, "garden@<the commit before the close>"] }
```

A person need not write any of it by hand. `python3 assets/accounting/bin/books.py setup --by <you>` writes the books'
walks into the garden — book, a journal entry, reverse, match, close, import a bank's statement (camt.053/054, OFX,
MT940, or a CSV by a mapping), remove a document recorded by mistake, and add to the chart or change an account's row —
and each is run with what you give it: `python3 bin/act.py <bean> --start walk-books-book --by <you> --input
of=<bean>#<payment> --input account=<code>`, its plan shown as the write it would make, nothing written until you
ratify it (`--ratify <you>`), or from a page's action.

| an ERP's general ledger | daftar |
|---|---|
| `account.account` (`code`, `name`) | a row of the garden's chart, the scheme naming `form: chart` |
| `account.account.account_type` | `element`, on the row or an ancestor: asset, liability, equity, income, expense |
| `account.account.deprecated` | `closed`: the day after which nothing is booked to it |
| a bank journal's default account | the account whose `stands_for` is the bank account's bean |
| `account.move` and its `account.move.line`s, `debit` and `credit` | not stored: read from each payment and its `book` statements — what arrives at an account and what leaves it |
| a move's reversal | `book` of it, `sense: "-1"`, from a day |
| a bank statement line reconciled with a payment | `match` of the two |
| `account.analytic.line` | not stored: `book` to an analytic code, read by `apportion` |
| a lock date (`fiscalyear_lock_date`) | a `pin` of the books' reading through the day, at a commit |

## Where a thing is, and what it takes there

A being is placed in, at or among another, by `be`, and `as` says how, from the most general to the most bodily:
**place**, the ancestor of them all; a code's **order** among others; a record's **presence** in a register; a
process's **habitat** in its machine; a **location**, a position in a place system. What a being can hold is `hold`: a
rack's slots, a disk's bytes. What a placement takes of it — a share, or room no other takes at once — is in its form,
`placed: { takes: [ … ] }`, each a quantity in a unit of what the host holds; the gate sums what is placed as room in a
host, exactly, and refuses more than it holds. A share may be promised past it, as a hypervisor overcommits its
memory.

<!-- example: beans/rack-a.md -->
```markdown
---
bean: rack-a
kind: host
title: "rack-a — the office rack"
summary: "The office rack, 42 slots."
statements:
  - read: { by: sam, at: now }
  - name: { by: unknown, of: self, as: RACK-0001, note: "the serial on its label; its maker is not recorded" }
  - own:  { by: sam, of: self }
  - hold: { by: self, of: { count: "42", unit: "{item}" }, note: "its slots" }
---
The rack.
```

A machine in it is at its slot: the rack is the being, and the slot a position of the rack's own frame (`rack-a#u17`).

<!-- example-check: beans/nas.md -->
```yaml
  - be:     { by: self, at: [rack-a, "rack-a#u17"], as: location, placed: { takes: [ { count: "2", unit: "{item}" } ] } }
```

## A port of a body: its kind, its wiring, its name, its link

A port, a terminal or a slot cannot be taken from the body it is of, so it has no bean of its own: it is a **feature**,
a position of the body's frame (`panel-a#3`), and everything said of it is in the body's bean. `specify` says what it is
— its kind, a row of `features`, and its designation, as a wiring scheme — and only then is it named (`name`) or linked
(`carry`). Its name there is a word no statement's `id` has: `panel-a#3` reads one way. Its faces are features of it,
with nothing more to say first: a cable ends at `panel-a#3/back`, a cord at `panel-a#3/front`. Whose it is and who keeps
it is said of the body.

A link is the `network` profile's `carry`, so the garden takes that profile:

<!-- example-front-matter: VOCAB.md -->
```yaml
profiles:
  - network
```

<!-- example: beans/panel-a.md -->
```markdown
---
bean: panel-a
kind: component
title: "panel-a — the office patch panel"
summary: "The patch panel in the office rack, its jacks wired and labelled."
statements:
  - read:    { by: sam, at: now }
  - own:     { by: sam, of: self }
  - be:      { by: self, at: [rack-a, "rack-a#u20"], as: location }
  - specify: { of: "panel-a#3", feature: jack, designation: T568B, note: "its label says how its eight contacts are wired" }
  - name:    { by: sam, of: "panel-a#3", as: A-03 }
  - specify: { of: "panel-a#5", feature: jack, designation: T568B }
  - name:    { by: sam, of: "panel-a#5", as: A-05 }
---
The panel.
```

The machine at the other end says its own port, and the link from it:

<!-- example-check: beans/nas.md -->
```yaml
  - specify: { of: "nas#lan1", feature: jack }
  - carry:   { by: "nas#lan1", through: ethernet, to: "panel-a#3/front" }
```

## A type's ports, said once: a unit that has them, one built otherwise, and a link's test

A panel's maker says its ports once, on the **product**: each a position of the product's own pattern
(`panel-24#3`), declared in the product's bean in the words `specify` would say it in. Several alike that need no names of
their own are one position with a `count`.

<!-- example: beans/panel-24.md -->
```markdown
---
bean: panel-24
kind: product
title: "panel-24 — a patch panel's model"
summary: "The model two of the office's panels are: its ports, and its earth studs."
statements:
  - say:     { by: sam, at: now }
  - declare: { of: "panel-24#1", feature: jack, designation: T568B }
  - declare: { of: "panel-24#2", feature: jack, designation: T568B }
  - declare: { of: "panel-24#earth", feature: terminal, count: "2", note: "either of them takes the rack's wire" }
---
The model.
```

A panel that is one of it (`embody`) has `panel-c#1` and `panel-c#2` with nothing written: they are named, linked and
measured as its own. Its bean specifies a port only where that one is built otherwise, and one that is not there is
specified with a `count` of 0. A link's test is a reading of the port, `measure`:

<!-- example: beans/panel-c.md -->
```markdown
---
bean: panel-c
kind: component
title: "panel-c — the store room's patch panel"
summary: "A patch panel of the model panel-24, its port 2 wired to the other scheme."
statements:
  - read:    { by: sam, at: now }
  - say:     { by: sam, of: [stays], at: now }
  - own:     { by: sam, of: self }
  - embody:  { by: self, of: panel-24 }
  - name:    { by: sam, of: "panel-c#1", as: C-01 }
  - measure: { by: sam, of: "panel-c#1", as: length, value: { count: "42.3", unit: m }, at: 2026-10-20, note: "the cable to the desk, by the cabling tester" }
  - specify: { id: port-2, of: "panel-c#2", feature: jack, designation: T568A }
  - contingent: { id: stays, of: port-2.as-built, why: "the cable it ends was wired so; it is left" }
---
The panel.
```

The law expects a unit to be as its type declares it (the expectation `as-built`), and never refuses one that is not:
`python3 bin/waiting.py --expected as-built` tells `panel-c#port-2.as-built`, until the port or the type is mended, or a
person answers, as here, that it stays so. `python3 bin/cursor.py panel-c` shows the panel's ports, its own and its type's.

## A label: a name given once within a scope

A label is unique where it is read, and nowhere else: every rack may have a panel `P2`, and every panel a port `03`. So
the garden adds a namespace whose names are given **once within a scope** (`once: at`), and each label says its scope,
`at`: the being or the feature it is given within.

<!-- example-front-matter: VOCAB.md -->
```yaml
namespaces:
  - { namespace: label, once: at, pattern: '^[A-Z0-9][A-Z0-9-]*$', meaning: "the labels written on things, each given once within what holds them: a panel's in its rack, a port's on its panel" }
```

<!-- example-statements: beans/panel-a.md -->
```yaml
  - say:  { by: sam, of: [own-label, port-3-label], at: now }
  - name: { id: own-label, by: label, of: self, as: P2, at: rack-a }
  - name: { id: port-3-label, by: label, of: "panel-a#3", as: "03", at: panel-a }
```

The gate refuses a second `P2` at `rack-a`, whether it is written new or a label is changed to it, and takes one at
another rack. Nobody writes the whole name: `python3 bin/cursor.py "panel-a#3"` reads it by following the scopes, `P2 ·
03`. A label nobody promised to give once — a tag a person sticks on for themselves — is a namespace of its own with
`once: "false"`, which takes no `at`. Where a label's scope was not said, it is `at: unknown`, and is compared with no
other.

## What is over: a statement ended, and the next beside it

What was so and is so no more is **ended**, never taken out: its statement gains its window, `during`, whose `to` is the day
or the moment it ended, and what is so now is a statement of its own beside it, under an id of its own. Here a second
panel of the office rack has been moved down, from one height to another:

<!-- example: beans/panel-b.md -->
```markdown
---
bean: panel-b
kind: component
title: "panel-b — the office rack's second panel"
summary: "The second patch panel of the office rack, moved down to make room for the first."
statements:
  - read: { by: sam, of: [own, at-first], at: now, note: "its place, read in the rack" }
  - own:  { id: own, by: sam, of: self }
  - be:   { id: at-first, by: self, at: [rack-a, "rack-a#u21"], as: location, during: { of: time, to: "2026-10-03" } }
  - be:   { id: lower, by: self, at: [rack-a, "rack-a#u3"], as: location }
  - say:  { by: sam, of: ["at-first.during", lower], at: now, note: "moved down" }
---
The second panel.
```

Two acts know it: the first knew where the panel was, and the second knows that it left there (`at-first.during`, the
window alone) and where it is. When a statement saved before ends, only its line gains `during` and one act is added; nothing that was
written is written again, and the gate refuses the save until an act names the window. The height it left is free at once,
and a reading takes the panel's place as it is now. What it was is asked for: `{ id: places, op: select, entries: be,
during: ever }`. An end decided by another — a grant a decision withdraws, a job someone leaves — is
written the same way, the act's `through` or `note` saying by whose word.

## A store: what git cannot carry

A tool that reads thousands of things off the world — a disk's files, a machine's processes — keeps them in a store,
off git, on the host, as daftar's own statements. The host's bean says where, beside its roots:

```yaml
details:
  roots:
    catalog: { system: unix-filesystem, at: "host-a:/srv/catalog" }
  stores:
    catalogue: { at: "root:catalog/store.sqlite", form: sqlite, readers: [user] }
```

Each row is a statement, known by the act that read or made it: one `read` for a whole scan. A file is a folder holding
a content under its name; the content is named by its digest:

    python3 bin/store.py put catalogue --act vol-a#scan-1 < rows.jsonl
    {"being": "c-af13", "kind": "content"}
    {"being": "c-af13", "verb": "name", "roles": {"by": "blake3", "of": "self", "as": "<64 hex digits>"}}
    {"being": "d-1", "verb": "hold", "roles": {"by": "self", "of": "c-af13", "as": "IMG_0001.CR2"}}

A bean names a being kept only in a store by its kind and id, `of: "store:content:c-af13"`; the gate checks the kind,
and `python3 bin/store.py check` checks, where the store is, that it resolves — and every rule that spans git and the
stores. When a person speaks of a being a store keeps, `python3 bin/store.py export catalogue c-af13 --by <session>
--write` gives it a bean of its rows, known there by one `derive` from the acts that knew them; `import` keeps a bean's
statements in a store with their acts. A name that is no UTF-8 is written `escaped` (`%FF`), and read back to its bytes.

## Another system's records, in and out

A crosswalk of the law says how a system's records are statements, both ways; `daftar import --list` names those that
say how their records come. Into a bean, the statements are printed with the act that knows them, and `--write` writes
them for your save:

    python3 bin/import.py dwc-occurrence occurrences.csv                 # what it would write, and what it would not
    python3 bin/import.py dwc-occurrence occurrences.csv --into bean --write
    python3 bin/export.py dwc-occurrence rowan-north --format csv        # and back out

Into a store, a reader gives a source's records, and one act knows them all — a scan's index, or a photograph's
metadata, its camera found by the serial a namespace of the garden's own names it by:

    python3 bin/import.py file-tree vol-a.sqlite --volume vol-a --carrier disk-1 --into store:catalogue \
        --act '{"verb": "read", "in": "vol-a", "id": "scan-1", "by": "host-a", "from": "vol-a", "through": "scan"}'
    exiftool -json -G1 -n -r /mnt/vol-a > exif.json
    python3 bin/import.py exif-image exif.json --volume vol-a --root /mnt/vol-a --named device-serial \
        --into store:catalogue

Every value no field carries is listed, counted by its field; the same source read again writes nothing, and a camera
named since fills the `unknown` the first import left.

## A job a tool runs

A scan, a copy, a download, a server: each is a run, started through `bin/run.py` and held by its process's identity,
never found again by a pattern. A garden takes the walk once, `python3 bin/run.py setup --by <session>`, a mapping of
the law's kind `procedure`, and saves it. Then:

    python3 bin/run.py start --name "scan vol-a" --of vol-a --key index:vol-a -- python3 scan.py vol-a
    python3 bin/run.py list
    python3 bin/run.py wait <run> --timeout 600
    python3 bin/run.py stop <run> --why "replaced"

A second start with the same key is refused while the first holds it. Each run is a course of what it acts on on
`walk-run`, kept in the store `runs`; `python3 bin/run.py export <run>` prints its statements for that being's bean,
where a run worth keeping goes.

A process started elsewhere, a service say, is adopted: `python3 bin/run.py adopt --pid <pid> --name "the mail service"`
watches it to its end. On an adopted run `stop` ends the service itself, another user's too. A watcher told to end, by a
signal or as the machine goes down, lets go instead: nothing is signalled, the run stands at `lost` with its process
still running, and `python3 bin/run.py reconcile --adopt` watches it again.
