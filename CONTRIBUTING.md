# Proposing changes

This repository is the home of daftar's **language**: the vocabulary, the gate, the tools and the
documents that say what they mean. Every garden that speaks it — including the maintainers' own — is a
satellite. Satellites propose; the maintainers decide. **Merging a pull request is the ratification.**

That follows `MODEL.md`'s Contract of Parts: a change to a vocabulary term or rule, or to a clause of the manifesto
(class G), is proposed by anyone and ratified by a human, and it is recorded distinctly as a rule-change (manifesto:
parts, changes).

## Before you open a pull request

1. **Say which of two things you are proposing, because they are judged differently.**
   - **A row for a kind of FACT** — something an estate contains (a registration, a rental, a risk). It
     starts as a row of your garden's `VOCAB.md` (a kind, a verb, a namespace), used by real beans, and is promoted here
     once it has held real cases. A term for a fact nobody has yet recorded usually generalises wrongly,
     because what it gets wrong is the world, and only the world can correct it.
   - **A MECHANISM** — a figure, a schema construct, a positioning system, a unit, a missing side of a
     structure the law already uses. A mechanism may be proposed WHOLE, ahead of its occupants. The
     standard is a language for every estate, and a language shaped only by what its first garden happened
     to contain is tied to that garden's size: `extent` waited two versions for an occupant while forty
     durations sat in prose because nothing could say them. The test is not "has our garden met it" but
     **would a stranger with a different estate expect it to be there** — and is it:
     *universal* (no estate in it), *general* (the same shape as something the law already has, extended
     rather than invented beside it), *canonical* (an off-the-shelf concept where the tradition has one),
     *useful* (you can name who would reach for it), and *simple to read*. Its unoccupied positions are
     declared vacant with the reason `universal` and a `why` — so the law still accounts for every position
     it offers, and nobody mistakes design for evidence.
2. **Bring evidence for what evidence can settle.** For a fact-term: what happened in a real garden, what
   the vocabulary could not say, and the beans it affected — from the estate, never from a test. For a
   mechanism: the structure it completes, the neighbours it was modelled on, and what was considered and
   rejected. Judgment and common sense are evidence here; say whose. For any change to the law, paste what
   `python3 bin/review.py --law --against <the tag you started from>` prints: it counts what the change adds,
   removes, restates and narrates, and judges nothing — the maintainer who merges judges, beauty included.
3. **Leave your estate out of it.** Do not paste host names, addresses, paths, people, or findings from
   your own garden into the proposal or into the law. Use neutral examples — `host-a`, `203.0.113.10`,
   `/home/user/…`. The vocabulary ships to everyone (manifesto: never-sells).
4. **Say which kind of change it is.** Adding a term, a value or a registry row is **minor**: nothing that
   passed before stops passing. Changing a rule, a merge order or a requirement is **major**: it can
   re-classify beans that already passed, in every garden.
5. **Run the tests** — one command a line, which runs alike in a Unix shell and in PowerShell (`python` on Windows);
   each ends by saying how many of its checks passed, or how many failed, and every one must be green:

   ```sh
   python3 bin/safe.py
   python3 test/assets.py
   python3 test/refusals.py
   python3 test/journal.py
   python3 test/core.py
   python3 test/core_readings.py
   python3 test/core_nearest.py
   python3 test/core_grammar.py
   python3 test/core_gather.py
   python3 test/core_beings.py
   python3 test/core_mechanics.py
   python3 test/core_features.py
   python3 test/core_type_features.py
   python3 test/core_scopes.py
   python3 test/core_expectations.py
   python3 test/core_windows.py
   python3 test/core_may.py
   python3 test/core_monitoring.py
   python3 test/core_score.py
   python3 test/core_markets.py
   python3 test/core_asof.py
   python3 test/classifier.py
   python3 test/intake.py
   python3 test/core_save.py
   python3 test/core_speed.py
   python3 test/core_held.py
   python3 test/store.py
   python3 test/store_union.py
   python3 test/store_rows.py
   python3 test/run.py
   python3 test/io.py
   python3 test/group.py
   python3 test/storage.py
   python3 test/view_board.py
   python3 test/cold_start.py
   python3 test/courses.py
   python3 test/core_translate.py
   python3 test/core_standards.py
   python3 test/core_rehearse.py
   python3 test/core_guides.py
   python3 test/core_merge.py
   python3 test/core_adopt.py
   python3 test/core_write.py
   python3 test/core_read.py
   python3 test/core_measure.py
   python3 test/core_across.py
   python3 test/core_between.py
   python3 test/relay.py
   python3 test/core_law.py
   python3 test/core_gate.py
   python3 test/hubkey.py
   python3 test/hubreport.py
   python3 test/core_view.py
   python3 test/core_gaps.py
   python3 test/core_ported.py
   python3 test/core_exact.py
   python3 test/core_conformance.py
   python3 test/core_commit.py
   python3 test/guard.py
   python3 test/save.py
   python3 test/converge.py
   python3 test/calendars.py
   python3 test/rationale.py
   python3 test/site.py
   python3 test/public.py
   python3 test/docs.py
   python3 test/manifesto.py
   python3 test/widgets.py
   python3 test/cases.py
   python3 test/leads.py
   python3 test/waiting.py
   python3 test/core_crosswalks.py
   python3 test/core_inforce.py
   python3 test/books.py
   python3 test/books_walks.py
   python3 test/mailbox.py
   python3 test/layers.py
   python3 test/act.py
   python3 test/routines.py
   python3 test/view.py
   python3 test/viewcap.py
   python3 test/view_handplace.py
   python3 test/bidi.py
   python3 test/view_held_names.py
   python3 test/view_held_named.py
   python3 test/view_code_names.py
   python3 test/view_table_sort.py
   python3 test/view_timeline_hours.py
   python3 test/view_share_form.py
   python3 test/view_books.py
   python3 test/view_between_names.py
   python3 test/view_actions.py
   python3 test/view_action_inputs.py
   python3 test/view_action_optional.py
   python3 test/view_held_records.py
   python3 test/view_pages.py
   python3 test/view_forms.py
   python3 test/view_places.py
   python3 test/view_details.py
   python3 test/view_tags.py
   python3 test/view_unsay.py
   python3 test/view_write_many.py
   python3 test/view_write_details.py
   python3 test/view_said.py
   python3 test/names.py
   python3 test/view_sheet_words.py
   python3 test/view_reader_prefs.py
   python3 test/view_prefs_bean.py
   python3 test/catalogue.py
   python3 test/garden.py
   python3 test/daftard.py
   python3 test/install.py
   reuse lint
   ```

   CI runs a brief set of them on every push and pull request — the documents, the manifesto, the journal, the assets,
   the site and what is public, and the guards' suite, daftard's (`test/daftard.py`, which needs Go, the version
   `daftard/go.mod` names) and the install's (`test/install.py`, Go too) on Linux, macOS and Windows — and the whole list only when the
   workflow is run by hand; before a release, run the
   whole list here with `python3 test/timings.py -j 6` (`reuse lint` is the REUSE tool, `pip install reuse`). `test/site.py` builds the page again with `site/board.py`,
   which clones this repository at the tag `site/RELEASE` names: a clone without its tags cannot run it.

   Two files under test/ measure rather than judge, and CI does not run them. The one runner of the whole list is
   `python3 test/timings.py [-j N] [--status FILE]`: it runs the suites above, N at a time, and appends each one's seconds
   to `test/timings.tsv`. With `--status`, it also keeps a JSON document of the run in progress, which a page can draw
   as a race. `python3 test/cost.py` measures the gate's cost per 10,000 series rows, with each YAML loader, and appends
   it to the same file. Run it before a change that moves population-sized data.

## This repository carries the language, never a garden

A garden is private; this is not, and the two are edited in the same sessions. What leaks is never the
beans — it is the prose around them: an example path in a comment, a measurement written with the machines'
real names, a commit message, a pull request body. Those are the places nobody greps.

    git config daftar.garden /path/to/your/garden            # once per clone
    git config --add daftar.garden /path/to/another/garden   # each further garden the same hands edit
    python3 bin/public.py --garden <path> [--range origin/master..HEAD] [--text pr-body.md]

`bin/install.sh` installs a **pre-push hook** that runs it over the files and over the messages of the
commits being pushed, once for every garden `daftar.garden` names (`git config --get-all`), and refuses the push if
it refuses it for any one: a clone edited beside two gardens can leak either's names. It derives the forbidden names
from the garden itself — every bean and mapping id, the value of every identity anchor, root names — so a bean added
tomorrow is covered tomorrow, and nobody maintains a denylist. It guards names of three letters and more, bean titles
of three words and more, and every network and email address a bean holds (those kept for documentation aside). A word
the published technology catalogue carries, the law's own name for a kind of being, or a title the seed's templates
give a bean, is not a leak; a word of the other published tables is public only in its own table; anything else that
is genuinely public goes in `seed/PUBLIC-ALLOW` with its reason.

**Check the pull request body too.** The hook cannot see it: write it to a file, run `--text` over it for each
garden, then open the pull request. This rule exists because five estate names reached this repository in one night,
in comments and pull request text, and were found by the operator rather than by a diff.

Say it without the name: "one host", "another machine", `/home/user/tree`, `host-a` and `host-b`.

## Your contribution's terms

What you contribute is given under the licence of the part it goes into, as `REUSE.toml` gives it: code under the GNU
AGPL 3.0 or later with the garden exception, which you grant for your contribution as the steward grants it for his;
the law and the guides under CC BY 4.0; the seeds of a garden's own files under CC0 1.0. Contributing to the law, you
make the patent promise of `CHARTER.md` §4 for your own patents; contributing code, you grant the licence of the AGPL's
section 11. You keep your copyright: nothing is assigned.

**Sign each commit** (`git commit -s`). The sign-off is the Developer Certificate of Origin 1.1
(https://developercertificate.org), and the licence it names is the one `REUSE.toml` gives the file. It is added by a
person, never by an agent on its own: that person has read the change, has the right to give it (an employer's right
included), and answers for it. The agent is named in its own trailer (`Co-Authored-By:` or `Assisted-by:`). An agent's
release of a change the steward ratified carries the steward's sign-off (`Signed-off-by: 0mit`), under the steward's
standing word of 2026-10-24: the steward answers for what was ratified, and an agent never signs off a change the
steward did not ratify. A sign-off
may use the name the contributor is known by, and an address the leak guard does not refuse: an account's
no-reply address is one. Commits made before this section was added carry none; they are the
steward's own. CI refuses a pull request with a commit that carries no sign-off.

## Editing the law itself

- The law is `core/law/`: the core's face (`core.yaml`), its rows (`verbs.yaml`, `kinds.yaml`, …) and the standards it
  reads (`systems.yaml`, `units.yaml`, …), every value a string, every table of rows in its form (`python3 bin/check.py
  --law` proves it whole). Edit the file, move the core's `version` where the change asks it, and add one entry to
  `seed/CHANGELOG.md`, the law's journal, above the newest, naming the change and why.
- **The layers** (manifesto: layers; which file sits in which is the law's `layers`, and `MODEL.md` says what each holds). What a reader needs in order to APPLY a rule
  goes in the item's own `meaning:` or `why:`, present tense, no date, no name, with no commentary; why it is that way
  goes in `seed/RATIONALE.md` under the item's path (`python3 bin/why.py <name>` reads both; `--check` finds a
  reason whose law is gone); the changelog entry says what changed and why; the commits are the record.
- Bump its `version:` in the same change — minor for additive, major for a changed rule — and nothing else:
  gardens move their own pins when they adopt a release.
- **A file the release ships changed** (any that `seed/LANGUAGE` names, code or law): write its digests again,
  `python3 bin/pass.py --digests --write`, in the same change. A garden holds each such file to the SHA-256 its release
  carries for it (rule `kept`, core 3.5), and a tree whose digests are not its own is said to differ by every gate run in
  a garden grown from it; `python3 bin/pass.py --digests --check` and CI's guard job hold them to the tree.
- `python3 bin/rules.py` inside a garden prints every rule as the gate reads it; use it to check that your
  term says what you meant.
- `python3 bin/why.py <name>` shows why an existing rule is the way it is (`seed/RATIONALE.md`); `HISTORY.md` has
  the design steps before that. Read the relevant part before proposing to change one.
- `python3 bin/catalog.py --part <name>` shows what a change to an item touches: every file that mentions, states,
  covers or explains it, what it uses and what uses it, and the rules, checklist items and suite checks that name it.
  `--findings` lists the candidates for a reword it sees (an item nothing references, one domain under two names, a
  sibling shaped unlike the rest), for a person to judge.
- Some comments mention `test/golden.py` and `test/diffgate.py`. They are the maintainers' corpus tests,
  which need a real garden's beans and so are not published.

## The site

`site/` holds the project's public page: one page, `site/index.html`, that shows daftar through four lenses (someone
curious, a gardener, an agent, a keeper of the law) and ten mechanisms, a board for every crossing. `python3
site/board.py` writes it from the release that `site/RELEASE` names, cloned at that tag. A keeper's board is read from
that release (the law's meanings, their reasons, the catalogue's rules, checks and relations), so it cannot drift from
it. An agent's board is proved: the builder grows a garden from the release, writes the beans of `site/garden.yaml`,
and saves them with the command the gate board shows, and the gate must pass them. It then breaks each board's form
once, as its `scene` in `site/boards.yaml` says, and shows the refusal the gate printed: the rule that refused it,
and its line. The words each lens reads are
written in `site/boards.yaml`, in each of the page's languages (English, and Persian, read right to left), with the
page's own words under `ui`; the law's words, the forms and what the gate prints stay as the release states them. The
page itself is rendered by `site/blend.py` in four movements — a sentence you write, the ladder you climb, a garden
played back, and yours — with the story's words in `site/blend.yaml`, in each language; its style and script are
`site/assets/blend.css` and `blend.js`, and `site/assets/direction.js` is copied from the release's own view widget,
so the page's keys and arrows follow the law's `orientations` as the view's do. A
change to a tool reaches the page only through a release: bump `site/RELEASE` to its tag, run `python3
site/board.py`, and commit the page. `python3 test/site.py` builds the page again in a temporary directory and fails
until the committed page agrees with it. It also checks that the page parses under a policy that runs no script and
loads no style but the site's own, that every link inside the site resolves, that nothing is loaded from outside it,
and that every issue form asks for the situation and warns against pasting from a garden; with `git config
daftar.garden` set, it runs the leak guard over every file of the site, for each garden it names.

To ask rather than propose (a need, a use case, a suggestion, a question, a bug), open an issue. Each form asks for
the situation in your own words, and for nothing from your garden.

## What happens next

A maintainer reads the proposal against its neighbours — the sibling terms and records it would affect —
and either merges it, asks for changes, or closes it with the reason. Merged changes reach gardens in the
next release tag, which each garden adopts with `bin/dmupgrade.py` when its own human decides to.

## Releases

Maintainers tag releases `vMAJOR.MINOR.PATCH` on `master`. The law's own version lives in
`core/law/core.yaml` (`version:`), and its changelog is `seed/CHANGELOG.md`; a release names both.
Pushing the tag builds daftard's binaries from the tagged commit (`.github/workflows/release.yml`), runs each on its own
system, and attaches them to the tag's GitHub release, each with its SHA-256 beside it: what `bin/install.py --daftard`
takes on a machine with no Go. A pull request that touches `daftard/` builds and runs them too, and publishes nothing.
