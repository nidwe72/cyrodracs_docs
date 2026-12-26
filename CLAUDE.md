# cyrodracs_docs

Documentation and the development specifications for cyrodracs
(framework `../cyrodracs`, the application photracs `../photracs`, frontend
library `../cyrodracs_frontend`, the photracs web app `../photracs_frontend`,
UI tests `../photracs_tests_ui`, DBs `../cyrodracs_db`; the framework's own
demo app `../cyrodracs_demo` + `../cyrodracs_demo_frontend`, documented in
its own site `../cyrodracs_demo_docs`; guide page `dev/demo-app.md` here
only points there).

Three docs sites run on the tools of this repo: this one (serve port 8000),
`../photracs_docs` (the photo app, 8001) and `../cyrodracs_demo_docs` (the
demo, 8002; no specs, the template for an application's docs).
Sphinx + MyST Markdown + Furo, built locally only.

## Working agreements

- **Visual and formatting decisions:** render options as mock-ups or
  screenshots (light and dark), recommend one, and let the user choose.
  Readability is judged by looking, not by description.
- **Bugs:** first explain the cause with the exact code places; the user
  decides the fix. A fix deletes its `{known-issue}` boxes and updates the
  bug list in `docs/specs/specifications.md` in the same piece of work.
- **Docs vs. code:** docs describe the intended behaviour; checks report
  deviations, never rewrite (see "Check, don't sync").
- **Options:** when asked for options, give one recommendation with a short
  reason.
- Commit and push only when the user says so.
- **Checks: levels and check plan** (decided in parley topic
  *Implementation speed*, S1, 2026-12-23). A **gate** is the bundle of all
  tests and checks over all repos that must be green before a commit or
  push. **Check levels:** L1 own tests (the repo being changed, 1–3 min),
  L2 fast gate (`gate.sh fast`: all tests without a browser plus docs,
  ~8 min), L3 full gate (`gate.sh full`: plus the browser and UI tests and
  the release check, ~29 min), L4 release gate (L3 `--strict` plus fresh
  clones after the push). The content of a change sets only its
  **minimum** level (a change users see needs L3 at some point). *When* a
  check runs is planned per run, by reflection, in a **check plan**: each
  phase names its minimum level; phases are grouped into **check points**
  (one gate run after the group, at the highest level any phase in it
  needs; at most about 3 phases or 3 h of changes; the reason for each
  grouping is written down; risky or related phases get their own check
  point). Inside a group a phase runs only its quick tests and commits
  locally; nothing is pushed before its check point is green. Always a
  check point before every push, and L4 for a release. The check plan is
  shown in the Work tab as check-point rows and reviewed with the plan.

## Commands

- `./build.sh setup` — once: `.venv`, pinned `requirements.txt`, PlantUML jar
- `./build.sh build` — strict build (`-W`): any warning fails it
- `./build.sh check` — every spec reference in the specs and in the code repos
  must resolve, and guide pages must match the code (drift check, below)
- `./build.sh verified <page>` — after re-checking a guide page against the
  code, set its `verified` commits to the repos' current HEAD
- `./build.sh moved [page …]` — follow pure moves of covered files (see Done rule)
- `./build.sh test` — tests of the docs tools (`tools/test_*.py`)
- `./build.sh serve` — live reload on http://127.0.0.1:8000

Run `build` and `check` after every spec change. Both must pass.

## Site structure

| Section | Folder | Reader | Source of truth |
|---|---|---|---|
| Introduction | `docs/intro/` | everyone | code |
| Administrator Guide | `docs/admin/` | installs, runs, configures an app | code + running app |
| Developer Guide | `docs/dev/` | changes the framework / builds on it | code |
| Reference | `docs/reference/` | both | generated from code where possible |
| Specifications (internal) | `docs/specs/` | Claude, design history | — |

## Guides (everything outside `docs/specs/`)

- Written for people: current state only, self-contained, easy to read,
  English. No task history, no "shipped on …".
- **Source is the code, never the specs.** Trace the behaviour in the code
  (targeted line ranges) and describe that. Spec IDs (`CF3.4.3`) are not
  allowed in guides (build error); linking a spec file for background
  (`` `columnFilters.md` ``) is fine.
- cyrodracs is a framework; the guides take their examples from the demo
  (contact book, QB = A); the specs keep their photracs cases.
  Say where something is currently camera-specific instead of describing
  the framework as more generic than it is.
- Front matter on every guide page (validated by `docs/_ext/guidemeta.py`):
  ```yaml
  ---
  covers:                 # code the page describes, per repo
    cyrodracs: [src/main/java/sciens/cyrodracs/appconfig/service/ViewDataService.java]
    cyrodracs_frontend: [lib/app/app_view.dart]
  verified:               # commit per repo the page was last checked against
    cyrodracs: fe6f63b
    cyrodracs_frontend: 47b1f96
  ---
  ```
  Stubs use `covers: {}` / `verified: {}`. After re-checking a page against
  the code, update `verified` to the repos' current commits.
- **Drift check** (`tools/check_drift.py`, part of `check`): fails if a
  covered file is gone, a verified commit is unknown, or a class/method name
  in the page's diagrams does not occur in its covered files; lists as
  STALE every page whose covered files changed since `verified`.
  `check_drift.py --site <docs folder>` does the same for another site on
  these tools (`../photracs_docs/build.sh check` and `verified`, repo
  split F4; `../cyrodracs_demo_docs` the same, playground DF2), without the
  MISSING and HINT lists of this site.
- **Done rule:** when code changes, run `./build.sh check`. For every STALE
  page: re-read the changed code, update the page (text and diagram) if the
  behaviour changed, then `./build.sh verified <page>`. A page is never
  marked verified without re-reading the code. **Exception (R5-Q3):**
  after committing moved files, `./build.sh moved` rewrites `covers:` to
  the new paths and re-stamps `verified` only where every covered file of
  that repo is unchanged or only moved (byte-identical apart from a Java
  `package` line); the rest stays STALE and is re-read as above. Moves
  to another repo follow `CROSS_MOVES` in `tools/check_drift.py`
  (`cyrodracs:photracs/…` → `photracs:…`, repo split E4): the entry goes
  to the new repo's `covers:` list; changed content gets the new repo's
  first commit as `verified` and is re-read by hand.
- Examples (column paths, templates, codes) are taken from the real
  configuration (the demo's dump for `examples: demo` pages, else
  `../cyrodracs_db/appConfig.db`) or the code — never made up.
- The "Checked against the code at …" footer is generated from `verified`.
- Workflow pages: one end-to-end sequence diagram (Flutter → GraphQL →
  backend → DB and back) using the real class/method/widget names, plus
  prose. `dev/workflows/list-view.md` is the template.

## Specs (`docs/specs/`)

- `specifications.md` is the master index and roadmap.
- **File names and section IDs never change**: code comments cite them
  (`gridElement.md G7.8`, bare `CF3.4.3`). Don't renumber or rename; add new
  sections with new IDs instead.
- An ID is defined by a heading starting with it (optionally after `Task`):
  `### CF3.4.3 Title`, `## Task G5 — Title`. Each prefix belongs to one spec
  (C, CF, D, E, ED, F, G, L, S, T, U, V, VE, VR; D and L are the
  application's, in `../photracs_docs`); a new spec takes a
  free prefix and registers it in `README.md`.
- **Two sites, one index** (repo split F2): the application's specs live in
  `../photracs_docs/docs/specs/` (since F3: `lenses.md`, `domainEntities.md`). Spec file names and prefixes are unique over
  both sites; references keep their text and link across (`specrefs_sibling`
  in `docs/conf.py`); `check` covers both sites. Neither site builds without
  the other.
- Cross-references: write `` `gridElement.md` G7.8 `` or a bare `G7.8`; the
  build turns them into links and fails on unknown targets.
- Every spec except `specifications.md` starts with front matter:
  ```yaml
  ---
  status: partial          # planned | in-progress | partial | done | future
  topic: "One line for the index table"
  area: forms             # one of AREAS in docs/_ext/specstatus.py
  status_note: "optional free text; IDs like CF3.6 become links"
  shipped: 2026-05-03      # optional, date of the latest shipped part
  ---
  ```
  The index table and "Recently shipped" in `specifications.md` are generated
  from it (`{spec-index}`, `{spec-recently-shipped}`); never edit them by
  hand. When something ships, update `status`/`status_note`/`shipped`.
  `specifications.md` itself holds only plans (roadmap, open items).
- Every spec belongs to one **area** (`area:` in the front matter; areas and
  their titles in `AREAS` in `docs/_ext/specstatus.py`). The sidebar shows the
  specs as a tree: `docs/specs/areas/<area>.md` lists the specs of an area in
  its toctree; the build fails if a spec's `area` and its area page disagree.
- New spec: front matter (with `area`) + add the file to the toctree of its
  area page `docs/specs/areas/<area>.md`.
- When a feature ships, update the spec in the same piece of work.
- Before the move to this repo (2026-12-10) the specs lived in the backend
  repo root; `history/backend-commit-map.txt` maps old to new commit hashes.

## Diagrams (`docs/diagrams/`)

PlantUML sources, shown on `docs/dev/architecture.md` and the workflow pages with
```` ```{uml} diagrams/<name>.puml ```` plus `:caption:` and `:alt:`. Every
diagram does `!include style.iuml` (white background, so it stays readable
in dark mode). Generated SVGs and `tools/plantuml.jar` are not versioned.
Diagrams are hand-written from the code: `appconfig-model` (appconfig package, without the `*NodeId` fields),
`storage-model` (app_config_type/object + bootstrap DB); the application's
`domain-entities` (package `photracs.model`) lives in
`../photracs_docs/docs/diagrams/` since repo split F3, the demo's `demo-model`
(package `demo.model`) in `../cyrodracs_demo_docs/docs/diagrams/`. When one of these
models changes, update its diagram in the same piece of work. Click on a
diagram opens it full size (`docs/_static/diagram-zoom.js`).

## Extension (`docs/_ext/`)

`specids.py` is the single parser for IDs and references (one index over
both docs sites); `specrefs.py` (Sphinx, links to the sibling site) and
`tools/check_refs.py` (check, both spec folders, the guide pages of the app
docs sites in `PAGE_SITES` (`photracs_docs`, `cyrodracs_demo_docs`) and the
code repos incl. `.py`/`.sh`, never the migration folders or importer
exports) both use it. Change rules there,
not in two places. `specstatus.py` validates the front matter and generates
the index table and the shipped list.

## Reference (`docs/reference/`)

Generated at build time from the code by `docs/_ext/reference.py`, which reads
the sources through `docs/_ext/codefacts.py` (shared with the drift check):

- `{enum-table} Name`: values of `appconfig/Name.java`; for
  `DataFormElementType` also the Flutter widget from
  `lib/basic/form_renderer_view.dart` and the widget registry's built-ins
  `lib/widgets/widget_registry.dart` ("not rendered" if missing).
- `{config-tree}`: types and fields from `AppConfigTypeSeeder.seedTypes()`.
- `{graphql-schema}`: `docs/reference/_generated/schema.graphqls`, written
  by the backend test `SchemaSnapshotTest` via `./build.sh schema`
  (also marks `reference/graphql.md` verified). Commit the snapshot.

Explanations are hand-written in `docs/reference/descriptions.yaml`, checked
against the code that implements each value. An entry for a value that no
longer exists fails the build; values without an entry are listed by
`check` as MISSING. Config field explanations (`config:`) come in phase G7.

## Check, don't sync

Docs describe the **intended** behaviour, so a bug in the code must not
silently change them.

- **Reference** (`docs/reference/`, configuration maps): generated from code
  and database; it mirrors the current state, for looking things up.
- **Concepts and guides**: hand-written and stable. Checks only **report**
  deviations (unknown names, STALE pages, `{codeval}` mismatches); they never
  rewrite text. A deviation means: docs out of date, or a bug in the code.
  Decide which before changing the page.
- Values a page states and the code also sets: `{codeval}`10 <repo/file NAME>``.
- Don't state values that change with ordinary data entry (record counts).
- `check` also lists (HINT) source files no page covers or names with {cls}:
  new code that may need documentation. Not every helper needs a page.

## Notation in guide pages (`docs/_ext/notation.py`, reader side: `concepts/notation.md`)

A guide page with `examples: demo` in its front matter takes its `{cfg}`
names from the demo's configuration (built per build from
`../cyrodracs_demo/db/demo.sql`); without it from `../cyrodracs_db/appConfig.db`.
Demo classes (`cyrodracs_demo/src/main/java`) count as application classes.

Principle: **colour marks only the kind of a name**, nowhere else. Green =
configuration element, blue = framework class (and its fields), orange =
application class (and its attributes); with background for classes and
elements, without for fields/attributes. No colour for boxes (diagram boxes
are neutral grey), links (solid underline), markers (grey circles) or kinds
of elements (no kind colours, icons or sidebars: the blue type name says
it). Any new style must fit this; add it to `concepts/notation.md` too.


- Concept in plain words, **bold** at first mention on a page, followed by
  the class: `**entity provider** ({cls}`EntityProvider`)`.
- {cls}`Name` — class in the code (blue framework / orange application,
  decided by its source root: `codefacts.BACKEND_SOURCES` lists each backend
  root with its owner, today `cyrodracs/framework/src/main/java` framework and
  `photracs/src/main/java` application, each its own repo ("by package" = below
  `notation.APP_PACKAGE` for a root holding both); the drift check's
  `SOURCES` likewise takes a list of folders per repo). Unknown
  names fail the build. The tools find the workspace by
  `codefacts.find_workspace` (`$CYRODRACS_WORKSPACE`, else walk up to
  `cyrodracs_db/`).
- {cfg}`code <Type>` — configuration element; must exist in appConfig.db.
- {rec}`Nikon <CameraProducer>` — a data record (plain, dotted underline).
- {attribute}`producer.name <Camera>` — attribute: colour of its class, no background.
- {val}`Nikon` — free value typed in by the administrator, shown in quotes.
- {ui}`Producer` — text exactly as on the screen (typewriter, no background).
- {codeval}`10 <repo/file NAME>` — a value the code also sets; compared, never synced.
- Every typed name gets a formatted tooltip (`_static/notation.js`); a
  configuration element's tooltip shows its details from the database.
  Tooltip values are styled like the text: kind `cfg` (`code : Type`),
  `framework`, `application`, `code`, `ui`, `rec`, `text`, `attr`, `val`,
  `filter` (split into attribute, operator, value). Diagram markers
  in inline SVG (`<a href="#marker-N" class="cy-marker-link">`) take their
  tooltip from the table row with `id="marker-N"` (see `anatomy-list-view.svg`,
  `concepts/showing-data.md`): one source, checked by the build. Never write
  marker texts into the SVG.
- Fixed values (enum constants) in plain code, grey background (`ENTITY_LIST`).
  Formulas part by part: {attribute}`producer.name <Camera>` `EQUALS` {val}`Nikon`.
- Links (text and navigation) are uncoloured with a solid underline
  (`notation.css`); colour only ever marks a kind of name.
- Concept pages (`docs/concepts/`): answer in one sentence first, then
  picture, real example, misunderstandings, self-check (`<details>`),
  "As an administrator", "Under the hood" (class table + links only).

## Configuration maps (`docs/_ext/configmap.py`)

`{config-map}` draws the real configuration of the page's application:
`../cyrodracs_db/appConfig.db`, or on a page with `examples: demo` the demo's
configuration built from `../cyrodracs_demo/db/demo.sql` (the entity-type
table follows the same key), read-only, in UML instance notation (`code : Type`), with neutral grey boxes;
the colours are only in the names: code green, type blue, fields of the
element's class blue under their real Java names (checked against
`appconfig/<Type>.java`), sub-element codes green (`{name, cameraProducer}`),
attributes of entity classes orange,
fixed values on grey, free values in quotes, screen text (`label`) in
typewriter font (`value_parts()`, shared with the tooltips). Hand-written diagrams use the same
colours (framework blue, application orange, configuration green). Options: `:overview:`
(names only, grouped by area), `:focus: ViewNode:Nikon` + `:depth:`,
`:per-view:` (one small map per list view). Old test forms to leave out:
`cyrodracs_leftover_config` in `docs/conf.py` (not the demo app `cyrodracs_demo`).
