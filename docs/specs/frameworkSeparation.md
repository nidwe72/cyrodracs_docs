---
area: infrastructure
status: done
topic: "Framework / application separation and its demo app: result (repos, tests, releases), open items, history (S0a–F4, P, DP1, VR1, CS1, D1a–D10, DF1–DF4)"
status_note: "done: framework repos cyrodracs (reactor framework/, test-support/, testkit/) + cyrodracs_frontend, released 0.6.0 (local tags, WBR2; 0.5.0 pushed 2026-12-26); photracs in four repos; the demo app in cyrodracs_demo, cyrodracs_demo_frontend and cyrodracs_demo_docs runs the framework's Spring and browser tests; pushed 2026-12-23 except DF1–DF4 (DF5); open: the .py predecessor rule"
shipped: 2026-12-23
---

# Framework / application separation

**Status: done.** The separation (blocks A–D, repo and docs split E/F,
published 2026-12-20) and its playground, the demo app (topic
cyrodracs-demo, chain D1a–D10 2026-12-22, pushed 2026-12-23, final phases
DF1–DF4 2026-12-23), are finished. This page gives the result first, then
what is still open, then the history (decisions, phase tables, one Done
note per phase, superseded plans). For people, the end state is explained
in the Developer Guide, `dev/framework-vs-app.md` (picture, release mode
and private switch, what gets tagged), and the demo in its own docs site
`cyrodracs_demo_docs`.

## Result

**What the separation produced.** The framework names no application: one
setting names the app's model package (`cyrodracs.app.model-package`),
the framework scans it for entities and attribute types, expressions
import it, and the app switches the framework on with `@EnableCyrodracs`
(T1, R5-QA); framework main code, the frontend library and the GraphQL
schema hold no app type names (boundary tests). Migrations live in two
folders with one ledger and one number sequence: framework `V` scripts in
`cyrodracs/framework/src/main/resources/db/migrations`, app `A` scripts in
`photracs/src/main/resources/db/migrations-app` (T3, D3; the demo has no
`A` scripts, its DB is a dump). Since 0.4.0 (bug fix FB5) a new `.py`
script checks the previous script **of its own side** as its predecessor
(the previous `V` for a `V` script, the previous `A` for an `A` script),
no longer the number before it in the shared sequence; the one older
script with the old check, `V0067__entity_type_kinds_text.py` (it needed
photracs' `A0066`), runs through the runner's rule V0067
(`tools/apply_migrations.py`: loaded as a module, its `migrate()` in one
transaction, the ledger row with the file's sha256 written by the runner),
so no application needs photracs' script and the demo's workaround in
`db/demo-db.sh` is gone. The framework is one version, released
by the same tag `vX.Y.Z` in `cyrodracs` and `cyrodracs_frontend`; apps
name that release on both sides (backend through JitPack, web app as a
git dependency with a committed `pubspec.lock`) and use private switches
for local work (`.mvn/maven.config`, `pubspec_overrides.yaml`, never
committed) (ED, DP, VM, VN, VH).

**What the demo produced.** The playground of the separation became the
demo app, a contact book (contacts of kind person or organisation,
addresses, phones, employments, event series → events → registrations) in
repos of its own. With it the framework tests itself without photracs:
the framework's Spring tests and browser tests of the framework's
features run in the demo. On the way the framework repo became a Maven
reactor with the modules `framework/` (`sciens:cyrodracs`),
`test-support/` (`cyrodracs-test-support`: `Workspace`,
`TestDatabaseSession`, `FrameworkSwitchOnCheck`; decision QB of the demo
topic) and `testkit/` (`cyrodracs-testkit`, the Playwright UI test kit;
QU), released as 0.2.0 and 0.3.0 (JitPack group
`com.github.nidwe72.cyrodracs`, BUILD SUCCESS for both, checked at the
push PD 2026-12-23). photracs holds no framework test any more
(`photracs.guards.PackageBoundaryTest`).

**Repo map** (ten repos, all on github.com/nidwe72 except
`cyrodracs_demo_docs`, local until DF5; plus `cyrodracs_db`, not a repo):

| Repo | Side | What |
|---|---|---|
| `cyrodracs` | framework | backend reactor `framework/`, `test-support/`, `testkit/`; V scripts, migration runner, shared release check `tools/app-release-check.sh`, small framework gate `tools/gate.sh`; tags `vX.Y.Z` |
| `cyrodracs_frontend` | framework | Flutter library (`runCyrodracsApp`, all screens); tags `vX.Y.Z` (same as `cyrodracs`) |
| `cyrodracs_docs` | framework | framework docs and specs, the shared docs tools (serve 8000) |
| `photracs` | photracs | photo app backend on the framework release, A scripts, app tests and guards, tools, full gate `tools/gate.sh`, `dev-app.sh` (8090/8383) |
| `photracs_frontend` | photracs | thin web app on a library tag |
| `photracs_tests_ui` | photracs | UI tests on the released testkit, snapshot DB |
| `photracs_docs` | photracs | photracs docs and its specs (`lenses.md`, `domainEntities.md`; serve 8001) |
| `cyrodracs_demo` | demo | demo backend on the framework release, DB dump `db/demo.sql` (`db/demo-db.sh build\|dump\|add-column`), the framework's Spring tests, browser tests `ui-tests/` (8191/8292), `dev-app.sh` (8091/8384) |
| `cyrodracs_demo_frontend` | demo | thin web app of the demo on a library tag |
| `cyrodracs_demo_docs` | demo | the demo's docs site (model, data, dev app, tests, limits; serve 8002), the template for an app's docs (QD = D) |

**Where tests run** (counts at DF3, 2026-12-23):

| Suite | Where | Gate | Count |
|---|---|---|---|
| framework unit tests (all modules) | `cyrodracs` | framework gate | 98 |
| library tests | `cyrodracs_frontend` | framework gate | 102 |
| the framework's Spring tests | `cyrodracs_demo` (DB from the dump) | framework gate | 244 |
| browser tests of the framework's features (`demo-ui`) | `cyrodracs_demo/ui-tests` | framework gate `full` | 40 (+7 skipped by testkit gaps TK1–TK3; since BF7 57, none skipped) |
| photracs app tests and guards (`photracs.guards`) | `photracs` (snapshot copy) | photracs gate | 227 |
| photracs web app | `photracs_frontend` | photracs gate | 1 |
| lens importer | `photracs/tools/importer` | photracs gate | 38 |
| photracs UI tests | `photracs_tests_ui` | photracs gate | 174 |

`photracs/tools/gate.sh fast|full` runs the framework gate
`cyrodracs/tools/gate.sh` in the same mode first (QG = A); that gate also
runs the demo's release check, the demo dump ledger note (DF3) and builds
and checks the docs sites. Details: Developer Guide, `dev/testing.md`.

**Releases.** How-to "Release a framework version" (`dev/howtos.md`: both
framework repos tagged together, apps moved, locks via
`tools/update-lock.sh`, full check, push order, JitPack warm-up) and
"Release a framework frontend version"; releases, tags and pushes only on
the user's word. Apps get no tags until they are released to someone
(QA = A).

**Final decisions** (the ones that hold; details and the replaced ones in
the history below): T1, R5-QA (model package, `@EnableCyrodracs`); T3, D3
(two script folders, one ledger, one number sequence); EL, EV, EH (repos,
all public, import commits); ED, DP (library as a git dependency on a tag,
committed lock); VM, VN, VH (JitPack, one version, private switch); EF
(app specs in the app's docs); CS (this spec file). From the demo topic:
QP = B (own repos), QB = B (test support as a framework module), QU = A
(testkit as a framework module), QG = A (the framework gate runs the
framework's Spring tests), DB = C (the demo DB as a SQL dump), QJ = B
(push at the end), QA = A (no app tags), QD = D (demo docs repo); the full
list with one line each is the top block "The demo: decisions and result"
of the parley topic cyrodracs-demo.

## Open after the playground

Found during D1a–D10, not fixed in the chain (framework and library
unchanged except for the planned work). The framework bugs and testkit
gaps are tracked in the parley tab CW51B: bugs (details:
`cw51b/blocks/fw-bugs.html`).

- ~~Library gap **B3**: the menu reads the view tree only 5 levels deep
  (demo gap 19; pinned in the demo's `AppLoadsTest`, test list
  `tLevel5`)~~ — fixed in BF6 (2026-12-24, `appConfig.md` AC1): flat
  lists with `parentId`, the library builds the trees; gap 19 is off the
  limits page (10 numbered gaps).
- ~~Testkit gaps **TK1–TK3**: the walker fills no field behind a
  visibility rule (TK1), cannot find a new record again when the key
  column is a reference (TK2), its lock check ignores a configured
  `Editable` false (TK3, the 7 skipped demo browser tests)~~ — fixed in
  BF7 (2026-12-24, `testing.md` T10.5).
- ~~Testkit gaps **TK4–TK5**: `Field` has
  no methods for check boxes, toggles, sliders, ratings and picker
  dialogs (TK4, the demo's `Widgets` helper is a candidate); and
  `EntityForm.save` needs about 15 s on long forms (TK5)~~ — fixed in
  BF8 (2026-12-24, `testing.md` T10.6); the demo's `FormWidgetsTest`
  moved from its `Widgets` to the new `Field` methods in BR (2026-12-25,
  release 0.4.0, local tags).
- ~~The demo's gaps 1 (`&` and `'` shown as HTML codes), 13 (templates see
  only stored attributes) and 17 (a reference circle breaks labels)~~ —
  fixed in BF1 (2026-12-24, framework bugs FB1, FB3, FB6, FB12,
  `viewIntegration.md` V6): gaps 1 and 13 are off the limits page (16
  numbered gaps), gap 17 now says only that the framework does not forbid
  circles.
- ~~Framework bugs FB10 (an entity select's provider with only a
  `FilterExpressionRef` sees no form; the demo's workaround
  `formContextOn`) and FB11 (a row whose type row is missing stops the
  reload)~~ — fixed in BF2 (2026-12-24, `filteredEntitySelect.md` F2.4,
  `appConfig.md` Persistence; with FB9, `gridElement.md` G9.8.5): the
  workaround is gone from the dump, `MISSING_TYPE` is reported once.
- ~~The runner's `.py` predecessor rule (model v5 5.4; worked around in
  `db/demo-db.sh`) and the empty `IN` of a list expression (demo gap 5)~~
  — fixed in BF3 (2026-12-24, FB5: own-side predecessor and the runner's
  rule V0067, section "Result"; FB8: `expressions.md` E2.11): gaps 5 and 15
  are off the limits page (14 numbered gaps).
- ~~The demo's gaps 11 (a new form shows no defaults; untouched checkboxes
  save "no", the slider 0) and 9 in part (a rating cannot be cleared)~~ —
  fixed in BF4 (2026-12-24, FB2, `dataForms.md` DF1): gap 11 is off the
  limits page (13 numbered gaps), gap 9 keeps only the fixed ranges.
- ~~The demo's gaps 7 (a decimal loses its scale) and 18 (a unique rule
  needs explicit column names; unique indexes not checked)~~ — fixed in
  BF5 (2026-12-24, FB7: `dataForms.md` DF2; FB4: `gridElement.md`
  G9.8.6): both are off the limits page (11 numbered gaps); the demo's
  EventSeries has no explicit column names any more, Registration's rule
  is a unique index.
- ~~Whether JitPack serves the reactor modules under the group
  `com.github.nidwe72.cyrodracs` (`cyrodracs`, `cyrodracs-test-support`,
  `cyrodracs-testkit` for v0.2.0 and v0.3.0): unverified until the push
  (PD, on the user's word); the release check runs offline.~~ — verified
  at the push PD (2026-12-23): BUILD SUCCESS for both versions, all three
  modules served under that group; fresh clones of photracs and the demo
  from GitHub build on `cyrodracs-v0.3.0.jar` from JitPack.
- ~~The gate does not warn when the demo's dump lags behind a new `V`
  script (model v5 5.6)~~ — built in DF3 (2026-12-23): the small
  framework gate's step "demo dump ledger" notes a `V` script missing
  from the ledger of `db/demo.sql` (red only with an explicit
  `--strict`); the gate also builds and checks the demo's docs site.
- ~~The demo's limits page still lists gap 16 (pending duplicates)~~ —
  closed in DF3 (2026-12-23): it does not occur (`UniqueConstraintSaveTest`,
  D6c); the limits page in the dump and the demo docs' limits page drop
  it, the other gaps keep their numbers (`SeedTests`: 18 numbered gaps).
- The javadoc of `sciens.cyrodracs.testsupport.Workspace` names only
  the framework repos and "the applications' repos"; naming the demo
  repos changes `test-support/src/main`, which the release check
  counts as "framework ahead of the tag" (a failure with `--strict`),
  so it waits for the next framework release.
- ~~First app tags of photracs and the demo (D11, the user's decision).~~
  — decided QA = A (2026-12-23): no app tags now; the apps stay untagged
  until they are released to someone.
- Tags of the app repos (releases), GitHub Actions, a license: not
  decided, to be taken up in later topics.
- The guides (Administrator and Developer Guide) switch to examples from
  the demo (decision QB of the demo topic, round 33; the specs keep their
  photracs examples): the approved Work phase DF4b, which by decision BT
  = A runs after the framework release 0.4.0 of the bug run, so the
  guides are rewritten once.
- **DF5, on the user's word:** create `cyrodracs_demo_docs` on GitHub
  (public) and push the commits of DF1–DF4 (`cyrodracs`,
  `cyrodracs_docs`, `photracs_docs`, `cyrodracs_demo`,
  `cyrodracs_demo_docs`); then the parley topic cyrodracs-demo is closed
  (archived).

## History

The decisions, phase tables and Done notes of the separation and of the
playground backlog, in the order they were written (dated; statements
such as "local, not pushed" are true for their date). The list "Open
after the playground" moved to the section of that name above in DF4.

*Moved here unchanged from `specifications.md` in phase CS1 (2026-12-20,
decision CS = A); the short summary and the roadmap stay there. Former
heading: "✅ Framework / application separation (blocks A–D done
2026-12-19; E/F done 2026-12-19; published 2026-12-20; backend releases
VR1 2026-12-20)". For a reader who wants the end state rather than the
history: Developer Guide, `dev/framework-vs-app.md`.*

**Discussed and decided 2026-12-14** (parley topic
`application-framework-separation`, rounds 1–12; inventory
`evaluation-1.md`, implementation review `review-impl-1.md`, teaching
overview `blocks/howto.html`, all in
`parley/projects/cyrodracs/application-framework-separation/`), refined
by reviews 3–6 and their rounds (2026-12-18).

**Status: blocks A–D done (2026-12-19)**, all 17 phases of the final list
(S0a … S4c2) built and committed locally as one chain (RU); see the Done
notes below the "Phases" table. End state (SP1, R5-R2): one `cyrodracs`
repo with the framework at its root, a plain library jar that builds and
runs its unit tests on its own; the application photracs as the Maven
project `cyrodracs/photracs/` on the installed framework jar (namespace
`photracs`, model package `photracs.model`, boot class with
`@EnableCyrodracs`, its A scripts, settings, tools and the framework's
Spring tests); no framework code, frontend code or GraphQL type names
the application. Guides: `dev/framework-vs-app.md` ("How an application
plugs in"), `dev/testing.md`, `admin/setup.md` ("Setting up from
scratch"). **Blocks E (repo split) and F (docs split) now, before the
playground** (FS, 2026-12-19, superseding the timing of SP1): decisions and
phase list under "Blocks E and F" below. **Later, not scheduled:** the
playground topic (backlog under "Open" below).

Where things are coupled today (inventory, 2026-12-14): the enum
`DataFormEntityType` names the camera classes (about 20 files, the
GraphQL input types, the editor's `_kEntityValues`); expressions import
`sciens.cyrodracs.camera.*` (`InjectableSourceBuilder`,
`ExpressionTypeResolver`); `CameraQueryController` and the camera types
in `GraphQLSchemaConfig`; one Maven artifact, one `@SpringBootApplication`
scanning everything; one SQLite file for configuration and camera tables;
migrations V0001/V0002 mix framework kinds and camera rows; 121 of 194
backend tests and all UI tests run through the camera configuration.

**Decisions of 2026-12-14** (Q1–Q5 here are this set; the review-5 set
is R5-Q1…R5-Q5 below):

- **T1, how the framework finds the app's classes:** one setting names
  the app's model package (e.g. `cyrodracs.app.model-package =
  photracs.model`, the app's own namespace). The framework scans it for
  entities (replacing the enum); attribute types come along; expressions
  import that package (`<model-package>.*`). `@EnableCyrodracs` registers
  the setting as an auto-configuration package (R5-QA). Other app code is
  the app's own Spring code; no further framework mechanism.
- **T2:** cameras and lenses are one application, **photracs**.
- **Q1:** the stored entity names stay as they are (`CAMERA`,
  `CAMERA_LENS_MOUNT_2_CAMERA_PRODUCER`, …); the framework derives them
  from the class names, with an underscore also at digit boundaries
  (`…MOUNT_2_CAMERA…`). No data changes.
- **T3, migrations:** two folders, one ledger: `db/migrations/V*`
  (framework kinds only; framework scripts may change app rows only
  generically, by kind, never by an app code) and `db/migrations-app/A*`
  (photracs tables, configuration, data). Applies **with the
  separation**. *Superseded in part by D3, R5-Q1 and R5-Q2 (2026-12-18):*
  not "framework first": one number sequence, applied in number order
  across both folders; moved app scripts keep their V ledger rows.
- **T4/PLAY:** a domain-free playground app in the framework repo
  carries the framework tests; its test database is built by a script
  (Q3). *Superseded by PG (2026-12-18):* the playground app and its DB
  script are their own topic after the separation (backlog written in
  S4c2); the
  framework tests stay on photracs data until then.
- **Q4:** the old demo code (Hello endpoints, the Playground and old tree
  tabs in the frontend) is deleted with its three frontend screens;
  planned in S4a (block A).
- **T5/REPO:** two repos: `cyrodracs` (framework) and `photracs` (the
  app, its UI tests, its snapshot). photracs is a **brand-new empty
  repo** (Q2) with **its own docs site** (Q5). *Preconditions superseded
  by D1 and R5-R2 (2026-12-18):* the split needs the scan (S2), the
  migrations split (S1), framework main code strict (S3) and photracs as
  a sub-folder project on the installed framework jar (S4c); the
  framework's Spring tests move with photracs.
- **Phase table S0–S8** (`review-impl-1.md`, about 80–105 h).
  *Superseded by the final list (2026-12-18), see "Phases" below:*
  QA, R5-R2, PG and R5-R3 overruled its S4 ("one Spring
  auto-configuration"), S5 (playground and test port) and S6 (testkit).

**Review 3** (2026-12-18, after CW51A and the lens model update;
`review-impl-3.md`): the target holds; volume grew (45 entities, 57 app
scripts V0007–V0064 except framework V0016, 136 entity-type rows and
3,566 config rows per DB). *Its layout (16 phases, 110–150 h) is
superseded by the final list.* Decided in rounds 16–17 and later:

- **OR** — old script names in comments, messages and specs (~790) stay
  as history; one mapping note "old V… → new A…" is added when the
  scripts move (S1). The ledger also keeps the V names (R5-Q1).
- **SK** — `SourceKeyHistory` becomes an ordinary photracs entity type
  (the 45th; found by the package scan), so later deliveries keyed by
  old lens/model keys still match.
- **GE** — photracs gets its own, application-specific guide; the
  framework guide uses photracs examples where they help as long as no
  playground app exists; the playground framework app is a to-do for
  after the separation.
- **PG** (round 1 of the cleaned-up topic) — the playground app comes
  **after** the separation, as its own topic (GE wins over the earlier
  Play/S5 plan); the framework tests stay on the photracs data for now.
- **TM** — S1 (script folders) after the current lens bug fixes and
  before the CW51B test round, so fixes of that round are written
  straight into the app folder. *"S0 docs only" superseded by R5-Q5
  (2026-12-18):* S0a (docs) and S0b (`gate.sh`) may both start now.
- **Review 4** (`review-impl-4.md`): a boundary test (from S2a, strict
  from S3) keeps framework code free of app references meanwhile.
  *Superseded in part by R5-R2 and review 6:* from S4c the separate
  photracs project enforces the boundary (no module split); its 18-phase
  layout is replaced by the final list.
- **D1** — the repos may be split (S7) before the playground exists:
  the framework's Spring tests that use photracs data move with
  photracs until the playground topic ports them. *Timing superseded by
  SP1:* the split (block E) comes with or after the playground topic.
- **D2** — S1 (one phase) runs after the lens bug fixes LB1–LB6.
- **D3** — V and A scripts share one number sequence (V0016, A0017 …;
  the next script takes the next number in whichever folder). Revisit
  when a second app exists (playground topic). *Revisited in the
  playground (D10, 2026-12-22):* the demo has no `A` scripts (its schema,
  configuration and seed are its dump `db/demo.sql`; `db/demo-db.sh build`
  applies the `V` scripts newer than the dump), so one number sequence
  stays photracs' and the framework's alone; D3 stands. The demo works
  around the runner's `.py` predecessor rule (a `V<n>.py` needs `n-1` in
  the ledger) in `db/demo-db.sh` (model v5 5.4), a framework fix for
  after the playground.

**Review 5** (2026-12-18, three runs: order, core implementation,
data/tests/rollback; parley `review-5-order.md`, `review-5-impl.md`,
`review-5-ops.md`): six blocks A–F; every new script states its side
(framework/app) in its header from S0 on. Decided (parley questions
q1–q5, r2–r4, qa, qb):

- **UC** — today's UI tests (164 runs: walk-through over every list,
  form and table, plus 88 feature tests) are the safety net; missing
  checks are added inside the phases (config editor entity list in
  S2b, importer tests in the gate). "All stored formulas compile"
  already exists: S3 names `StoredExpressionsCompileTest`.
- **R5-Q1** — the ledger rows of moved app scripts keep their old names;
  a row `V00nn` counts as applied for file `A00nn`; moving the scripts
  writes no database and every backup stays usable. *Limit superseded
  by CQ (2026-12-18):* nn ≤ the last script number before S1 (not a
  fixed 0064), a constant in `MigrationLedger`.
- **R5-Q2** — on a database that is behind, scripts of both folders run
  in number order.
- **R5-Q3** — a guide page whose covered file only moved (byte-identical
  apart from the package line) may be marked verified by a tool (S4t).
- **R5-Q4** — the dev backend gets `ddl-auto=none` from S4c; a backup
  before each backend start during S4b, S4c and S7.
- **R5-Q5** — one check script `gate.sh fast|full`, written in S0b;
  after S7 the full gate lives in photracs and cyrodracs keeps a small
  one (root verify + docs).
- **R5-R2** — while framework and photracs share the `cyrodracs` repo
  (S4c–S7), the framework stays at the repo root with today's paths;
  photracs is a standalone Maven project `cyrodracs/photracs/` on the
  installed framework jar, which S7 (block E, later, SP1) moves out
  into the photracs repo. After D this is the end state.
- **R5-R3** — S6 (testkit) is deferred to the playground topic; the
  testkit moves with the UI suite in S7b.
- **R5-R4** — block A (S0a, S0b, S4a, S2a, S2b; in the final list
  S0a, S0b, S0c, S4a, S2a1, S2a2, S2b) may start before the lens bug
  fixes.
- **R5-QA** — the app switches the framework on with `@EnableCyrodracs`.
- **R5-QB** — the config editor lists entity types alphabetically.

**Review 6** (2026-12-18, three runs: consistency, frontend, repo split;
parley `review-6-*.md`): list of 17 phases for A–F, 73–101 h,
*replaced by the final list below (review 7)*. Decided in round 11:

- **CQ** — R5-Q1 and R5-Q2 confirmed as recorded (their parley pages had
  swapped option letters). R5-Q1's limit is the last script number
  before S1, not a fixed 0064.
- **RN** — the separation section is cleaned up: replaced decisions are
  marked "superseded by …"; the review-5 set is renamed R5-Q1…R5-Q5
  (also R5-R2…R5-R4, R5-QA, R5-QB).
- **SP2** — no extra "framework compiles alone" test at the end of
  block C; the guard test is enough while D follows soon.
- **QF2** — the app's title comes from a backend setting (photracs
  shows "photracs").
- **QF3** — one start script `dev-app.sh` in block A (web build when the
  frontend changed, backend on 8090, app on 8383; the stop check finds
  the backend by its port).
- **SP1** — the separation ends after block D (one `cyrodracs` repo,
  framework at the root, photracs as a sub-folder project, the framework
  building and testing on its own). Blocks E (repo split) and F (docs
  split) are not done now; they come with or after the playground topic,
  which is not specified yet. Testing on its own is limited by FT.
  *Timing superseded by FS (2026-12-19):* E and F come now, the
  playground later.
- **QF1** — at the later repo split (E/F) there are three repos on each
  side: framework `cyrodracs`, `cyrodracs_frontend` (becomes a Flutter
  library: lists, forms, tables, config editor) and `cyrodracs_docs`;
  photracs `photracs` (app backend, UI tests, snapshot DB),
  `photracs_frontend` (thin runnable app on the library: name, icon,
  backend address, later app-only screens) and `photracs_docs`.
  `photracs_tests_ui` is archived, never deleted. Until then the four
  repos of today stay; nothing of this happens in blocks A–D.
  *Superseded in part by EL (2026-12-19):* four photracs repos;
  `photracs_tests_ui` stays with the UI tests and the snapshot DB and is
  not archived.

- **Review 7** (2026-12-18, final; parley `review-7-cold.md`,
  `review-7-blockA.md`, `review-7-ledger.md`): go, no design change. The
  old-backup replay was proven on scratch copies of three real dev
  backups (identical schema, rows and ledger to the dev DB).
- **L1** — an old script (number ≤ the last before S1) re-run on an old
  backup is always recorded under its V name.
- **L2** — new scripts check "already applied" and "predecessor present"
  by number, not by full name (rule in S0a).
- **L3** — the S1 runner logic is a small Python helper called by
  `apply-migrations.sh`.
- **T1** — the app tools (importer, lens data folders, migration
  helpers) move into `cyrodracs/photracs/tools/` in S4c (S4c1); the
  old-backup proof is repeated there.
- **PL** — `dev-app.sh` is its own phase S0c in block A; the title
  setting `cyrodracs.app.name` (QF2) is part of S4a.
- **J** — `dev-app.sh` runs the dev backend from a copied jar, so builds
  and checks never touch it.
- **EK** — S2a (S2a1) adds `SOURCE_KEY_HISTORY` to the old type enum so
  the editor can store it before S2c.
- **FT** — until the playground topic, the framework on its own runs only
  its unit tests; its Spring tests run in the photracs part (all tests
  still run in every gate). *Done in the playground (D5–D10, 2026-12-22):*
  the framework's Spring tests run in the demo app `cyrodracs_demo`, its
  browser tests in `cyrodracs_demo/ui-tests`, both in the framework gate
  (`cyrodracs/tools/gate.sh`, which photracs' gate runs first); photracs
  holds no `sciens.cyrodracs` test package, checked by
  `photracs.guards.PackageBoundaryTest` (D10). "All tests in the full
  gate" still holds.
- **RU** (2026-12-18, round 29) — blocks A–D run as one chain in phase
  order. Each phase commits locally when all its checks are green (no
  push). Phases with something to look at (S0c, S4a, S2b, S4b2, S4c1,
  S4c2) get a screenshot check: the app is started headless, the
  screenshots are read and put in the phase report. The chain stops at
  the first red check or open question (that phase is undone, finished
  phases stay committed) or at 83 % of the week limit (user raised the
  week budget to 85 %, 2026-12-18).

**Open** (as written in S4c2 and kept up to D10; the current list is the
section "Open after the playground" above):

- ✅ **Playground backlog** (PG, GE, FT; written in S4c2, its own topic).
  **Done 2026-12-22 as the demo app** (D1a–D10, everything local, nothing
  pushed; parley
  topic cyrodracs-demo, phase chain D1a–D10, plan `plan-final.md` there):
  not in the framework repo but in two app repos of its own,
  `cyrodracs_demo` and `cyrodracs_demo_frontend` (local, not pushed); stage 1,
  the first slice "Contacts" on framework 0.1.0, built in D1a–D1e (the
  framework gate runs the demo's tests and a light release check; guide page
  `dev/demo-app.md`). D2a (2026-12-22) made the framework repo a Maven
  reactor: parent `pom.xml` `sciens:cyrodracs-parent` with the version, the
  framework jar `sciens:cyrodracs` in the module `framework/` (`git mv src
  framework/src`); runner, both gates' test counts and the docs tools follow
  the new paths. D2b (2026-12-22) added the module `test-support/`
  (`sciens:cyrodracs-test-support`: `Workspace`, the generic
  `TestDatabaseSession` with `test.db.source` or `test.db.build`,
  `FrameworkSwitchOnCheck`) and the ISO text converters
  `LocalDateConverter`, `LocalTimeConverter`, `LocalDateTimeConverter`
  (decision QT); nothing uses them yet (photracs from 0.2.0, the demo in
  D4). D2c (2026-12-22) made one release check for every app,
  `cyrodracs/tools/app-release-check.sh` (both shapes: single jar up to
  v0.1.0, reactor from v0.2.0 with the group `com.github.nidwe72.cyrodracs`;
  "framework ahead of the tag" over every module's `src/main` and
  `pom.xml`); photracs' full gate and the small gate (for the demo) call
  it. D3 (2026-12-22) released framework 0.2.0, local tags `v0.2.0` in
  `cyrodracs` and `cyrodracs_frontend` (not pushed; JitPack sees the
  reactor for the first time when they are pushed): photracs names
  `com.github.nidwe72.cyrodracs:cyrodracs:v0.2.0` and, test-scoped,
  `cyrodracs-test-support` (its own `Workspace`, `TestDatabaseSession`,
  `WorkspaceTest` deleted; the switch-on checks use
  `FrameworkSwitchOnCheck`); `photracs_frontend` names `ref: v0.2.0`.
  D4a (2026-12-22) moved the demo to 0.2.0 (backend
  `com.github.nidwe72.cyrodracs:cyrodracs:v0.2.0` with the test-scoped
  `cyrodracs-test-support`, its test DB built by `TestDatabaseSession`
  through `test.db.build`; web app `ref: v0.2.0`) and added the event
  entities `EventSeries`, `Event`, `Registration` and `Contact.birthDate`,
  `Contact.createdAt` (ISO text converters) to the dump through the new
  helper `db/demo-db.sh add-column` (model v5 5.5); the dump now holds every
  table and column of model v5. D4b (2026-12-22) added the rest of the
  configuration (eventSeriesForm, eventForm, registrationForm, the contact's
  birthDate, created, series and registrations; 22 providers, 7 renderers,
  31 expressions plus the workaround `formContextOn`: an entity select hands
  the form to its provider's filter only when the provider has a
  `FilterInjectableRef`, so a `FilterExpressionRef` with a context path,
  such as `venuesOfOrganiser`, sees no editor without it), the Events menu
  and the rest of the seed (4 series, 8 events, 40 registrations, birth
  dates, creation times); config rows renumbered into tree order. D5
  (2026-12-22, stage 4 begins) wired the gates per QG = A (model v5 4.6):
  photracs' gate `photracs/tools/gate.sh fast|full` first runs the framework
  gate `cyrodracs/tools/gate.sh` in the same mode (`--strict` only when
  given) and takes its lines over; its own framework unit-test step, the
  library's flutter suite, the schema snapshot and the `cyrodracs_docs`
  build and check are gone (the framework gate does them), so its suite
  `backend` counts the photracs Spring tests alone; its start record also
  lists the framework gate's last green counts. D6a (2026-12-22) began the
  test move (model v5 4.5, section 3): the demo got its test setup (the
  test-only configuration `src/test/resources/test-config.sql` with the
  forms tFields, tSearch, tValidity, tLockedPrice, tFilterValues and
  tListValue and the menu group "Framework tests", applied through the
  surefire setting `test.config.sql` and checked by
  `TestConfigurationTests`; the test boot class `CyrodracsTestApplication`)
  and the four app-only classes `AppInfoQueryTest`,
  `ExpressionImportsQueryTest`, `SchemaFrameworkOnlyTest` and
  `EnableCyrodracsAloneTest`, which left photracs (the framework gate runs
  them in the demo). D6b (2026-12-22) split the nine classes of model v5
  4.5: the framework halves of `EnableCyrodracsTest`,
  `EntityTypeRegistryTest`, `EntityTypeNamesQueryTest`,
  `FrontendOperationsTest` (library and demo web app),
  `MigrationsAppliedTest`, `SchemaDriftTest` and
  `SeederTypesMatchSnapshotTest` (against the dump, 5.6),
  `StoredExpressionsCompileTest` and `TestDatabaseSessionTest` run in the
  demo (demo tests 33 → 60); photracs keeps app-side guards of eight of
  them in the package `photracs.guards` and its switch-on check with its
  own counts in `PhotracsApplicationTests` (photracs backend tests 387 →
  376). D6c (2026-12-22) added the new tests of model v5 6.1 to the demo
  (demo tests 60 → 77): `UniqueConstraintSaveTest` (the four unique
  constraints; two pending events of one series with the same year are
  refused by the save check too, so gap 16 does not occur),
  `DateRoundTripTest` (form, list and filter), `NewRecordDefaultsTest`
  (pins gap 11), `ConfigIssueCodesTest` (four of the five untested codes;
  `MISSING_TYPE` is unreachable and its row stops the reload: framework
  bug FB11, pinned), `partOfNoCycle` in `SliceConfigurationTests` and the
  seed format in `SeedTests`. D7a (2026-12-22) moved the first batch of
  the 27 shape classes (model v5 4.5, D7) onto the demo's forms:
  `CompileCheckServiceTest`, `ConfigEditorBackendTest`,
  `ConfigSafetyNetTest`, `EntityTypeNameCheckTest` and `GuideFindingsTest`
  (36 tests; the editability and binding cases of `GuideFindingsTest` on
  the test-only form `tFields`, its context binding on the grid
  `contactForm.addresses`); photracs deleted its copies (demo tests 77 →
  113, photracs backend tests 376 → 340). D7b (2026-12-22) moved batch 2
  (form values, rules): `FormValuesEndToEndTest` and `EditabilityTest` on
  `tFields` (the editable dotted `tEmployerWebsite` writes through),
  `ValidityRuleTest` on `addressForm`, `contactForm.addresses`,
  `eventForm`, `tValidity` and `tLockedPrice`,
  `VisibilityEvaluationEndToEndTest` on `employmentForm.workplace`,
  `YearPickerTypeTest` on `addressForm.from`, `EnumOptionsTest` on
  `addressForm.type` and `phoneNumberForm.type` (40 tests; no test-config
  rows added); photracs deleted its copies (demo tests 113 → 153, photracs
  backend tests 340 → 300). D7c (2026-12-22) moved batch 3 (grids,
  parent references) onto the demo's real tables: `GridSurfaceResolverTest`
  and `GridDataEndToEndTest` on `contactForm.addresses` / `staff`,
  `GridRowFormTest` on `members`, `staff`, `phones` and
  `eventSeriesForm.events`, `ParentReferenceTest` (plain, two on one form,
  self, dotted, nullable), `PendingChildrenSaveTest` (series → events →
  registrations), `ReadOnlyGridTest` (five read-only tables) (28 tests; no
  test-config rows added); photracs deleted its copies (demo tests 153 →
  181, photracs backend tests 300 → 272). D7d (2026-12-22) moved batch 4
  (selects, pickers): `FilteredEntitySelectEndToEndTest` on
  `employmentForm` (fixed filters, the filter class of `workplace`, saves)
  and the test forms `tFilterValues` / `tListValue` (pins FB10 and gap 5),
  `LockedSelectEvaluationTest` on `employmentForm` with the employer
  locked, `SearchableSelectTest` on `tSearch`, `PickerCandidatesEndToEndTest`
  on `contactForm.staff` and `contactForm.registrations` (36 tests; no
  test-config rows added); photracs deleted its copies (demo tests 181 →
  217, photracs backend tests 272 → 241). D7e (2026-12-22) moved batch 5
  (lists, delete guard, dotted paths): `ListFilterAndSortTest` on the
  demo's lists and filter examples (every operator, both groups, the
  renderers' shown-text sort fields), `ListViewExpressionFilterTest` on
  `tExpressionProviderList`, `EnumValuesServiceTest` on the `type` column
  of `employments`, `DeleteGuardTest` (contacts, countries,
  `contactForm.addresses` / `phones`), `ViewNodeAllowAddTest` on the
  filtered lists, `PendingDotPathResolverServiceTest` on the rows of
  `contactForm.staff` and `REGISTRATION` (27 tests; no test-config rows
  added); photracs deleted its copies and keeps the photo app's data they
  checked (also that of D7d's selects) in the guard `PhotoAppDataTest`
  (demo tests 217 → 244, photracs backend tests 241 → 226). photracs now
  holds no framework test of the camera model; `ProducerViewsTest` stays
  as an app test (to the package `photracs` in D10). D8a (2026-12-22)
  made the UI testkit a module of the framework reactor: `cyrodracs/testkit/`
  (`sciens:cyrodracs-testkit`, package `cyrodracs.testkit` unchanged, its
  own versions JUnit 5.12.2, Gson 2.13.1, Playwright 1.65.2 over the Boot
  parent's) with its first own tests (14: test IDs, known gaps, run
  settings, GraphQL and `ScreenConfig` against a local HTTP server), run by
  the framework gate; comments no longer name photo-app screens;
  `photracs_tests_ui` keeps its copy until release 0.3.0 (D8b). D8b
  (2026-12-22) released framework 0.3.0, local tags `v0.3.0` in `cyrodracs`
  and `cyrodracs_frontend` (not pushed; whether JitPack serves the modules
  under the group `com.github.nidwe72.cyrodracs` is seen only at the push):
  `photracs_tests_ui` deleted its testkit copy and names
  `com.github.nidwe72.cyrodracs:cyrodracs-testkit:v0.3.0` with its own
  private switch (written by `photracs/tools/ensure-framework.sh`); the
  shared release check takes the app's UI tests as an optional third
  argument (switch not tracked, the same release as the backend, compiled
  without the switch on the released testkit); photracs, its web app and
  the demo with its web app name v0.3.0. D9a and D9b (2026-12-22) gave the
  demo browser tests of its own, `cyrodracs_demo/ui-tests` on the released
  testkit (ports 8191/8292, a database built from the dump; app loads, the
  walk-through, the form widgets only a browser shows), run by the framework
  gate `full` (suite `demo-ui`, 40 passed, 7 skipped by known testkit gaps);
  the demo's release check compiles them without the switch. D10
  (2026-12-22) closed the backlog: `ProducerViewsTest` moved to
  `photracs.model` and photracs' test-only boot class
  `CyrodracsTestApplication` was deleted (no test in `sciens.cyrodracs`
  left; the new guard `photracs.guards.PackageBoundaryTest` keeps it so);
  the test-only configuration `photracs_tests_ui/snapshot/test-config.sql`
  was checked for unused rows (every form, list, provider and expression is
  still used by photracs' backend tests or UI tests, nothing removed); the
  docs setting `cyrodracs_demo_config` became `cyrodracs_leftover_config`
  (review5 N1); the guide page `dev/demo-app.md` describes the finished
  demo. DF2 (2026-12-23, decision QD = D) moved the demo's own facts
  (model, dump and `db/demo-db.sh`, dev app, tests, limits, how to run)
  into a docs site of its own, the new repo `cyrodracs_demo_docs` (local;
  on the shared docs tools, serve port 8002, the template for an
  application's docs); `dev/demo-app.md` now only points there and keeps
  the framework-side facts (the framework's tests in the demo, the gate);
  `tools/check_refs.py` reads the guide pages of both app docs sites
  (`PAGE_SITES`). Counts at the end: framework gate framework 98, flutter 102, demo
  244, demo-ui 40 (+7 skipped); photracs backend 227, webapp 1, importer
  38, ui 174. The playground was planned as a small domain-free application of
  the framework's own, in the framework repo, so the framework can test
  itself without photracs; it became the contact book in two repos of its
  own (above). Its pieces, all done:
  - *Port the framework's Spring tests.* 41 test classes live in
    `cyrodracs/photracs/src/test/java/sciens/cyrodracs/` (36 of them
    `@SpringBootTest`, started by the test-only boot class
    `CyrodracsTestApplication`), because they need photracs entities and
    photracs configuration: 18 files name `photracs.model` classes (most
    often `CameraProducer`, `Camera`, `CameraLensMount`,
    `CameraLensMount2CameraProducer` and their repositories), the others
    use photracs forms and views by code, and many use the test forms of
    `photracs_tests_ui/snapshot/test-config.sql`. The playground model has
    to offer the shapes these tests rely on, for example
    `ValidityRuleTest` (19 tests: a parent with a table of children, year
    fields from/to as whole numbers, decimal fields with validity rules,
    a unifocal/variofocal-like kind that switches which fields count),
    `YearPickerTypeTest` (an entity with a whole-number year field and a
    year rule) and `EnumOptionsTest` (a SELECT and a RADIO_GROUP bound to
    enum attributes of two entities); further: a one-to-many reference
    (producer → camera), a link entity with a digit in its class name
    (`…Mount2…Producer`, name rule), a `YearMonth` field, a read-only
    table, referenced rows for the delete guard. Each class is ported when
    the playground offers its shape; the photracs copy is deleted then.
    *Done (D6a–D7e):* all of them run in the demo; photracs keeps
    app-side guards in `photracs.guards`.
  - *Testkit* (R5-R3): `photracs_tests_ui/testkit` (`cyrodracs.testkit`:
    `FlutterUi`, `EntityList`, `EntityForm`, `GraphQl`, …) is
    framework-generic but has no consumer in the framework repo until the
    playground has UI tests; decide then whether it moves to the framework
    or goes with the UI suite to photracs (S7b). Decided in the playground
    topic (QU = A): to the framework, module `cyrodracs/testkit/` since D8a;
    the copy in `photracs_tests_ui` deleted with release 0.3.0 (D8b).
  - *Playground database built by a script* (old Q3): the playground's
    test database is created on each run from the framework's V scripts
    plus the playground's own scripts and configuration, instead of a
    versioned snapshot. *Done (D1a, D4a):* built from the dump
    `db/demo.sql` plus the newer `V` scripts (`db/demo-db.sh build`), the
    test-only configuration on top.
  - *The boundary from the photracs side* (FT): once the Spring tests are
    ported, a check in photracs that `photracs/src` holds no
    `sciens.cyrodracs` test package (so framework tests live only with the
    framework), and the gate runs the framework's Spring tests in the
    framework project; then "testing on its own" (SP1) holds in full.
    *Done (D10):* `photracs.guards.PackageBoundaryTest`; the framework gate
    runs the Spring tests in the demo.
  - *Afterwards* blocks E (repo split, S7) and F (docs split, S8) as
    planned in reviews 6–7, re-checked against the then current code.
    *Superseded by FS (2026-12-19):* E and F come before the playground;
    after the split the playground backlog applies to the `cyrodracs`
    and `photracs` repos.
- **Open after the playground**: moved up to the section of that name
  (DF4, 2026-12-23).
- ~~`cyrodracs_db/backup.sh` is not versioned in any repo~~ — decided by
  BS (2026-12-19) and done in E0: the script is versioned as
  `photracs/tools/backup.sh`; `cyrodracs_db/backup.sh` is a pointer.
- ~~**Backend releases** (ED, 2026-12-19): releasing the framework backend
  through a package host (a Maven repository) is a later topic; until
  then photracs builds on the locally installed framework jar
  (`photracs/tools/ensure-framework.sh`). Only the frontend library gets
  released versions now (git tags, ED).~~ — decided by VM, VN, VH
  (2026-12-20) and built in VR1: JitPack, one framework version, private
  switch.

**Blocks E and F: decisions of 2026-12-19** (parley
`application-framework-separation`, rounds 32–53; plan `plan-ef.md`
revision 3 after the cold review `review-ef.md` and rubber duck 2
`review-ef2.md`):

- **FS** — finish the separation now: block E (repo split) and block F
  (docs split) before the playground, which stays its own later topic;
  the 41 framework Spring test classes stay in photracs until then
  (D1, FT). Supersedes the timing of SP1.
- **BS** — `backup.sh` moves from the unversioned `cyrodracs_db/` into
  the app's tools (`cyrodracs/photracs/tools/backup.sh`, with the app
  into the `photracs` repo in E1); `dev-app.sh` calls it there;
  `cyrodracs_db/backup.sh` stays as a pointer. Its `--prune` deletes only
  the script's own `<db>_YYYYMMDD_HHMMSS.db` backups, never the runner's
  `_pre_` backups.
- **EL** (changes QF1) — seven repos: framework `cyrodracs`,
  `cyrodracs_frontend` (Flutter library), `cyrodracs_docs`; four photracs
  repos: `photracs` (app backend, A scripts, tools, the framework's Spring
  tests), `photracs_frontend` (thin runnable app on the library),
  `photracs_tests_ui` (stays: UI tests, snapshot DB, `run.sh`, testkit;
  not archived) and `photracs_docs`. `cyrodracs_db/` stays, no repo.
- **EV** — the three new repos are public on GitHub, like the others.
- **EH** — no history rewrite: each new repo starts with an import
  commit (by `git archive`) that names the source commits; its README
  points to the old repo, commit and paths.
- **ED** — the app takes the frontend library as a committed git
  dependency on a released library tag (`v0.1.0` first); for local work
  an ignored `pubspec_overrides.yaml` points to `../cyrodracs_frontend`;
  the app's `pubspec.lock` was ignored and derived from the library's
  lock (changed by **DP**: committed); the gate checks with a release check that the app builds against
  the tag alone. Backend releases: later topic (Open); *decided by VM, VN,
  VH (2026-12-20), built in VR1.*
- **EF** — `photracs_docs` gets the app specs (`lenses.md`,
  `domainEntities.md`), the `domain-entities` diagram and one guide page
  "Running photracs"; the framework guides keep photracs as their
  example (GE); `specifications.md` stays the one roadmap.
- **EN** — the photracs app shows "photracs" before the backend answers
  (fallback name), and as web title and manifest name; the backend's
  `cyrodracs.app.name` still wins (QF2).
- **DP** (2026-12-20, changes ED, question `dp.html`) — A: the app's
  `pubspec.lock` is committed, resolved against the release tag (library
  from git, shared packages at the tag lock's versions), so a fresh clone
  builds with a plain `flutter pub get`; local work keeps the ignored
  override, `prepare-build.sh --restore` puts the committed lock back after
  every override build; the gate checks the committed lock against the tag.
  Phase DP1.
- **VM** (2026-12-20, question `vm.html`, blocks `versions.html`,
  `end-state.html`) — A: the backend follows the frontend's rule. What is
  committed names a released framework version (`photracs/pom.xml`:
  `com.github.nidwe72:cyrodracs:vX.Y.Z`); local work uses a private switch,
  the git-ignored `photracs/.mvn/maven.config` written by
  `tools/ensure-framework.sh` (`-Dcyrodracs.groupId=sciens
  -Dcyrodracs.version=<cyrodracs pom version>`, the locally installed jar);
  the full gate proves that photracs builds from the release without the
  switch. Tags (= releases) only on the user's word. Phase VR1.
- **VN** (2026-12-20, question `vn.html`) — A: one version for the whole
  framework: `cyrodracs/pom.xml` = `cyrodracs_frontend/pubspec.yaml`
  (0.1.0 first); a release tags both repos `vX.Y.Z`, even one that did not
  change; the gate checks that the app names the same version on both
  sides (pom = pubspec tag).
- **VH** (2026-12-20, question `vh.html`) — A: the released framework jar
  comes from JitPack, built from the pushed tag (`cyrodracs/jitpack.yml`:
  Java 17, `./mvnw install -DskipTests`); the app's `pom.xml` adds the
  repository `https://jitpack.io`. Moving to Maven Central later changes
  one line in the app.
- **CS** (2026-12-20, question `cs.html`) — A: the clean-up after the
  split. This section moves unchanged into its own spec file
  `frameworkSeparation.md` (this file; nothing deleted); `specifications.md`
  keeps a short summary (status, final decisions, open points, a link);
  the lasting knowledge (end-state picture, release mode and private
  switch, what gets tagged) goes into the Developer Guide page
  `dev/framework-vs-app.md`. The parley tab is closed only on the user's
  explicit word, not by the clean-up. Phase CS1.
- **PA** — plan approved; **IM** — one chain E0 → F4, each phase commits
  locally when all its checks are green, no push; publishing (P) only on
  the user's explicit word afterwards.

**Phases E/F** (`plan-ef.md` section 8; each phase: `gate.sh start`,
`gate.sh full --strict` at the end, local commits code first and docs
last, an undo to its start record):

| Phase | Content | After |
|---|---|---|
| E0 | Start record R0; `backup.sh` into the app tools (BS); this record | – |
| E1 | New local repo `photracs`: pure import of `cyrodracs/photracs/` (`git archive`), own Maven wrapper, `.gitignore`, README with History | E0 |
| E2 | photracs rewired to its own place (ensure-framework, migrations wrapper, tests, `dev-app.sh` with a combined cyrodracs + photracs build key); `photracs_tests_ui/run.sh` on `../photracs` | E1 |
| E3 | Gate split (R5-Q5): full gate in `photracs/tools/gate.sh`, small framework gate in `cyrodracs` | E2 |
| E4 | Switch: `photracs/` removed from `cyrodracs`; framework texts; docs tools on the new roots | E3 |
| E5a | Frontend split: `cyrodracs_frontend` becomes a library (`runCyrodracsApp`, version 0.1.0), new `photracs_frontend`; tag `v0.1.0` after the UI run | E4 |
| E5b | Frontend gate checks (release check against the tag), how-to "Release a framework frontend version" | E5a |
| E6 | Guides and texts after the split, setting up from scratch with seven repos | E5b |
| F1 | New local repo `photracs_docs` on the sibling's tools | E6 |
| F2 | Union spec index, cross-site links, `check_refs` over both sites and all code repos | F1 |
| F3 | `lenses.md`, `domainEntities.md`, `domain-entities.puml` move to `photracs_docs` | F2 |
| F4 | Guide page "Running photracs"; fresh-clone proof of all seven repos | E5b, F3 |
| P | Publish: library + tag, the three new repos (public), then the rest; only on the user's word | F4 |

**Phases** (final list for blocks A–D, 2026-12-18: the review-6 list
with every review-7 finding and the decisions L1–L3, T1, PL, J, EK, FT,
QF2, QF3 applied; the code places per phase are in the review-7
reports in parley `application-framework-separation`). Gate:
`gate.sh fast` during the work, `gate.sh full --strict` at the end of
each phase; each phase commits code first and docs last. The
separation ends after D (SP1); E (repo split) and F (docs split) are
not planned now. Hours leave out the ~2 h of `gate.sh full` waiting per
phase.

| Phase | Block | Content | h | DB | After |
|---|---|---|---|---|---|
| S0a | A | Rules written down: script rules (side marker, by-number checks L2, legacy V names L1), workspace locator, UI contract list, interleaving rules (docs only) | 1–2 | – | – |
| S0b | A | `gate.sh fast\|full\|start`, check hardening, temp-DB cleanup | 4–5 | – | S0a |
| S0c | A | `dev-app.sh`: backend 8090 from a jar copy (J), web app 8383, BK by port; `start.sh` deleted (QF3, PL) | 1.5–2 | – | S0b |
| S4a | A | Early clean-up: demo code, camera GraphQL, `YearMonthConverter`; app title `cyrodracs.app.name` (QF2) | 4.5–5.5 | – | S0c |
| S2a1 | A | Entity-type registry beside the enum; `SOURCE_KEY_HISTORY` in the enum (EK) | 3.5–4.5 | – | S4a |
| S2a2 | A | Framework code uses the registry; boundary ratchet (allow-list after S4a, test-file limit measured at start) | 5.5–6.5 | – | S2a1 |
| S2b | A | Config editor loads the entity list from the backend (loading state, test IDs, UI test) | 4.5–6 | – | S2a2 |
| S1 | B | Script folders V/A; legacy rows keep V names (L1); runner as a Python helper (L3); three-backup replay proof | 6–8 | – | S0a, S0b, LB1–LB6; before CW51B tests (TM) |
| S2c | C | `DataFormEntityType` deleted; entity-type fields become text | 7–9 | yes | S1, S2b |
| S3a | C | Formula imports from the setting; app classes through the model classes' loader | 5–7 | – | S2c |
| S3b | C | Framework main code strict; frontend schema check of the 28 GraphQL documents; Dart boundary test | 3–4 | – | S3a |
| S4t | D | Drift check recognises pure moves (R5-Q3) | 1.5–2.5 | – | S0b |
| S4c0 | D | Workspace locator in scripts and tests; docs tools with several source roots | 3–4 | – | S1 |
| S4b1 | D | Framework switched on by `@EnableCyrodracs` (beside the old app class) | 2–3 | – | S3b |
| S4b2 | D | App classes to `photracs.model` | 5–7 | – | S4b1, S4t |
| S4c1 | D | photracs as a sub-folder project with its Spring tests and tools (R5-R2, T1, FT); `ensure-framework.sh`; replay proof repeated | 7–9 | – | S4b2, S4c0 |
| S4c2 | D | Separation finished: guides, run commands, "How an application plugs in", playground backlog | 3–5 | – | S4c1 |

Per block: A 24.5–31.5 h (may start now), B 6–8 h, C 15–20 h (main
pause point), D 21.5–30.5 h; total 67–90 h.

**Interleaving rules** (with the lens track and CW51B work; from
review-5-order F11, written down in S0a):

- S1 only while no migration script is in progress.
- S2a2 and LB1 are never both open on `DataFormPersistenceService`.
- S2c, S3a and S3b not in the middle of a CW51B framework feature that
  adds a config kind (`AppConfigTypeSeeder`, `GraphQLSchemaConfig`,
  schema snapshot); regenerate the schema snapshot once.
- S4b2 and S4c0–S4c2 only with clean trees in all four repos and no other
  session (LDF delivery) active.
- LDF corrections go into `tools/importer` before or after S4c1, not during.
- S4a before the TT test round.
- The lens track is told about the boundary ratchet from S2a2 on.

**S0a — Done 2026-12-18.** Rules written into the guides (docs only):
`dev/howtos.md` "Write and apply a database migration" (V/A sets, one
number sequence D3, number order R5-Q2, framework scripts touch app rows
only by kind T3, side marker within the first 3 lines, `VERSION` from the
file name, "already applied"/"predecessor present" by number L2, legacy
rule R5-Q1/CQ/L1 with `LAST_LEGACY`, `--check` creates the ledger table)
and the new section "Find the workspace from a script or test" (review 6b
F7); `admin/setup.md` restore note (backups with a ledger are brought
forward by `apply-migrations.sh`, the old ones without a ledger are not;
counted 2026-12-18: 11 `appConfig_…` before the ledger, 3 `test_…`, plus 18
bootstrap copies that need none); `dev/testing.md` frontend-to-testkit
contract list (10 operation names, tabs App/Admin, test IDs) and commit
order. Note for S1: V0065/V0066 (LB) carry `Side: app` in their
docstring (line 6) and a hard-coded `VERSION`; they are ≤ `LAST_LEGACY`,
so the side-marker check (only above `LAST_LEGACY`) does not apply to
them.

**S0b — Done 2026-12-18.** `cyrodracs/tools/gate.sh fast|full|start`
(R5-Q5, UC): port 8090 checked by port (a backend from `target/classes`
is refused, a jar is allowed; `GATE_DEV_PORT` for trials); backend tests
with `-Dschema.snapshot` to a scratch file (so `SchemaSnapshotTest` runs
and the backend has 0 skipped tests); `flutter test` when the frontend key
(as `run.sh`) differs from the last green gate (`.cache/gate.frontend.key`),
always in `full`; importer tests; `apply-migrations.sh --check` on copies
of both DBs must end with `0 pending`; identical ledgers (read-only);
`config-diff.sh`; snapshot unchanged in git; schema diff; docs build and
check (`--strict` with `--strict` and always in `full`). `full` adds the
UI tests and the "up to date (" / no "lags behind" line of their
`backend.log`. Counts: FAIL 0, PASS > 0, SKIP equal to the newest start
record; last counts in `cyrodracs/.cache/gate.counts`. `start <phase>`
appends to parley `start-records.md` (override `GATE_START_RECORDS`).
Check hardening: `check_refs.py` and `check_drift.py` fail on a missing
code/source folder, `check_drift.py --strict` and `build.sh check --strict`
fail on STALE. `TestDatabaseSession` deletes its temp folder on JVM exit
(the ~126 old `/tmp/cyrodracs-test-db*` folders are a one-off manual
cleanup). Guide: `dev/testing.md` "The gate". Proofs: a fake workspace
without `cyrodracs_frontend` makes `check` fail (old `check_refs.py`
passed with a note); a scratch dev DB with the V0066 ledger row removed
makes `gate.sh fast` red (1 pending, ledger differs). `gate.sh full
--strict` green: backend 422, flutter 93, importer 36, UI 170, all 0
failed, 0 skipped.

**S0c — Done 2026-12-18.** `cyrodracs/dev-app.sh start|status|stop`
(QF3, PL, J): `start` stops what listens on 8090/8383, runs
`cyrodracs_db/backup.sh` (R5-Q4), builds the backend jar and the web app
(`BACKEND_URL=http://localhost:8090`, into `cyrodracs/.cache/dev-web`) only
when their code key (as `run.sh`) changed, runs the backend from the copy
`cyrodracs/.cache/dev-backend.jar` on 8090 (log `cyrodracs/backend.log`),
waits on `POST /graphql {__typename}`, serves the web app with
`python3 -m http.server 8383 --bind 127.0.0.1` and registers both with
`parley.sh service`; `status` and `stop` work by port only (BK). A start
without code change takes about 7 s (no rebuild). `start.sh` and
`start-backend.sh` deleted; `gate.sh` accepted the jar on 8090 and its
refusal message points to `dev-app.sh`. Docs: `admin/setup.md` "Starting"
and "Stopping" (8090/8383 as the dev standard, ready check by GraphQL
answer), GraphiQL address in the how-tos, BK text in `lenses.md` (check
the port, never `pgrep`), workspace `CLAUDE.md`. `gate.sh full --strict`
ran green while the dev app was running, and the dev app kept serving.
(`/api/hello` is still called by the frontend's demo button in
`home_page.dart`; S4a removes it with `HelloController`.)

**S4a — Done 2026-12-18.** Early clean-up and app title (Q4, QF2, PL).
Backend: `HelloController` and the root `DataForm`, `DataFormElement`,
`TestNode` deleted; `CameraQueryController` deleted and
`GraphQLSchemaConfig` without the camera import, the four camera
`addType` lines and the queries `cameras`, `cameraProducers`,
`cameraLensMounts` (the schema snapshot loses 8 camera types);
`YearMonthConverter` moved to `appconfig.value` (`Camera` imports it).
QF2: setting `cyrodracs.app.name=photracs` (main and test
`application.properties`), record `AppInfo(name)`, query `appInfo:
AppInfo!` in `AppConfigQueryController` (default `cyrodracs`),
`AppInfoQueryTest`. Frontend: `home_page.dart` without the demo code
and the Playground tab (tabs App | Admin), app bar and browser tab from
`appInfo` through `Title` (empty while loading, `cyrodracs` if the
backend cannot be reached); `main.dart` and `web/index.html`,
`web/manifest.json` neutral (`cyrodracs`); Admin without the sub-tab
Config; deleted `basic/basic_tab.dart`, `data_form_renderer/`,
`app/app_tab.dart`, `admin/config_view.dart`, `detail_panel.dart`,
`tree_row.dart`, `models/test_node.dart` and the direct `http`
dependency (still in the lock as a transitive one of `graphql`).
UI tests: `AppLoadsTest.titleShowsTheAppName` (app bar text and page
title equal `appInfo.name` = photracs), `NavigationTest.onlyTheAppAndAdminTabs`
(no Playground, Admin has only Config editor | Config issues). Docs:
`dev/framework-vs-app.md` (rows 2, 3, 6 and the demo section gone, rows
renumbered 1–11), `dev/architecture.md`, `dev/howtos.md`,
`intro/glossary.md`, `dev/workflows/app-start.md`,
`dev/workflows/config-editor.md`, `admin/setup.md` (new section
"Settings"), `intro/overview.md`, `dev/testing.md` (contract list: sub-tab
names, app name), `reference/graphql.md`, schema snapshot. `gate.sh full
--strict`: backend 423, flutter 93, importer 36, UI 172, all 0 failed, 0
skipped (first run red only on this note's page names, fixed; docs check
rerun green). Screenshots: parley `work/shots/S4a/`.

**S2a1 — Done 2026-12-18.** Entity-type registry beside the enum (T1,
Q1, R5-QB, SK, EK). Backend: new `appconfig/EntityTypeRegistry`
(`@Component`) built from `EntityManagerFactory.getMetamodel().getEntities()`,
filtered by the setting `cyrodracs.app.model-package` (sub-packages
included); name rule `nameFor` (underscore at lower/digit→upper and
letter→digit); `names()` sorted, `classOf`, `nameOf`, `contains`,
`modelPackage()`; fails at start on a duplicate name, an empty setting or a
package without entities. Setting `cyrodracs.app.model-package=sciens.cyrodracs.camera`
in main and test `application.properties`. EK: `SOURCE_KEY_HISTORY` added to
`DataFormEntityType` (45 constants) and to `reference/descriptions.yaml`;
the schema snapshot gains the enum value. `EntityTypeRegistryTest` (6
tests): registry names = enum names (45), every constant maps to the same
class both ways, derived name = `@Table` name for all 45, framework entities
are not entity types, name rule. Nothing uses the registry yet (S2a2). The
editor's `_kEntityValues` still lacks `SOURCE_KEY_HISTORY` until S2b.
Docs: `admin/setup.md` (setting, test file repeats it),
`dev/architecture.md` and `dev/framework-vs-app.md` name the registry,
`dev/howtos.md` (constant must match `@Table`, the test catches a
mismatch), `dev/workflows/app-start.md`, `admin/tutorial.md` (list of
entity types); the other STALE pages re-read and verified unchanged.
`gate.sh full --strict`: backend 429, flutter 93, importer 36, UI 172, all
0 failed, 0 skipped. No screenshot (nothing visible changed).

**S2a2 — Done 2026-12-18.** Framework code uses the registry; boundary
ratchet. Backend: the 14 `Class.forName` entity lookups and 28 entity
`getFqcn()` calls in 13 services go through `EntityTypeRegistry`
(`classOf(type.name())`; `contains` where a missing class was skipped
before; new `isEntityType(Class)` for `DataBindingService.resolveEntityTypeName`).
`ConfigIntegrityChecker.classOf` is an instance method;
`GridSurfaceResolver.resolveOrNull` stays static and takes the registry as
a fourth argument; `FilterExecutor.sortByShownText` and
`shownTextSortFields` became instance methods (they need the registry;
callers `GridDataService`, `ViewDataService` and two tests use the bean);
`DataFormEvaluationServiceTest` passes 8 `null`s (line numbers in the step
list had moved since review 7: the LB fixes came in between).
`PendingDotPathResolverService.resolve(rowEntityType, …)` takes the entity
type name instead of a class name (`PendingDotPathResolverServiceTest`
passes `CAMERA_LENS_MOUNT_2_CAMERA_PRODUCER`); its javadoc example no
longer names the camera package, so that file is off the allow-list
already (planned "until S3b"). `grep -rn Class.forName src/main/java`:
only `AppConfigQueryController:60` (stored enum classes) and
`ExpressionTypeResolver:160` (S3a). New `FrameworkBoundaryTest` (plain
file scan, text match incl. comments): main files outside `camera/` naming
`sciens.cyrodracs.camera` = exactly `DataFormEntityType`,
`ExpressionTypeResolver`, `InjectableSourceBuilder` (a file that stops
naming it must come off the list); framework test files naming it ≤ 19
(measured at the phase start: 15 in `appconfig/`, `StoredExpressionsCompileTest`,
3 from the lens track). Proof: the test's first version named the package
itself and went red with 20 > 19. Lens track: new tests that need camera
entities go under `camera/`. Docs: `dev/framework-vs-app.md` (coupling,
rows 1 and 4), `dev/architecture.md`, `dev/workflows/app-start.md`,
`dev/howtos.md` (registry instead of `Class.forName`, package must lie
below the setting), `dev/testing.md` (`FrameworkBoundaryTest`); the other
STALE pages re-read and verified unchanged. `gate.sh full --strict`:
backend 431, flutter 93, importer 36, UI 172, all 0 failed, 0 skipped. No
screenshot (nothing visible changed).

**S2b — Done 2026-12-18.** Config editor loads the entity list from the
backend (R5-QB, UC, review 6b F9). Backend: query `entityTypeNames:
[String!]!` in `QUERY_SDL`, answered by `AppConfigQueryController.entityTypeNames`
from `EntityTypeRegistry.names()`; `EntityTypeNamesQueryTest` (3 tests:
alphabetical, equals the enum, contains `SOURCE_KEY_HISTORY`); schema
snapshot. Frontend: `AppConfigService.fetchEntityTypeNames()` (static cache of
the pending request, dropped on failure and whenever `clientOverride` is
set); `_kEntityValues` deleted; `_entityDropdown` (both call sites, add form
of providers/renderers and edit form of forms/providers/renderers) lists the
fetched names; disabled with "loading…" until they arrive, disabled with the
stored value and "Entity types not loaded: …" on failure; a stored name not
in the list stays shown and offered. Test IDs `configEditor.entity` and
`configTree.node.<code>` (`app_config_tree_row.dart`; not unique). Widget
tests: fake handlers of `config_editor_save_test.dart` and
`config_editor_grid_test.dart` answer `EntityTypeNames`; new
`config_editor_entity_list_test.dart` (4 tests: loading then list in order,
failing answer, unknown stored name, one request shared). UI test
`ConfigEditorEntityListTest`: opens the form `camera` in the tree (chevron
click; a click on a tree row arrives as a semantics tap, so no double tap:
select + Enter), stored value `CAMERA` shown, menu opens with `(none)` first,
visible rows sorted, all rows collected by wheel scrolling equal the
`entityTypeNames` answer; `TestIds.configTreeNode`, `CONFIG_EDITOR_ENTITY`.
Docs: `dev/workflows/config-editor.md`, `dev/framework-vs-app.md` (frontend
row 6 gone, rows renumbered 1–10), `dev/howtos.md` (step 3 "offers it by
itself"), `admin/tutorial.md`, `dev/testing.md` (IDs, operation name),
`testing.md` T4.2; `dev/architecture.md` and its layer diagram: the red arrow
"camera queries registered here" (out of date since S4a) replaced by
"expressions import the camera package"; the other STALE pages re-read and
verified unchanged. `gate.sh full --strict`: backend 434, flutter 97,
importer 36, UI 173, all 0 failed, 0 skipped. Screenshots: parley
`work/shots/S2b/` (stored value, menu top, menu end with `SOURCE_KEY_HISTORY`).

**S1 — Done 2026-12-19.** Script folders V/A (T3, D3, R5-Q1, R5-Q2, CQ,
L1, L3; review 7 ledger findings 1–7). Move map: the historic app scripts
(all but V0000–V0006 and V0016) plus V0065/V0066 (LB, `Side: app`) moved
byte-identically with `git mv` to `db/migrations-app/A0007`–`A0066` (59
files, sha256 unchanged; `db/migrations/` keeps V0000–V0006 and V0016);
`db/migrations-app/README.md` holds the "old V → new A" mapping (OR) and
"run only through `apply-migrations.sh`; A0009 checks its ledger row under
its new name"; mapping note on top of `lenses.md`. `MigrationLedger`:
`FILE` `([VA])\d{4}`, letter must match the folder, scans both folders,
`scripts()` keyed by number and throwing on a number found twice,
`LAST_LEGACY = 66`, `Script.ledgerNames()` (A up to LAST_LEGACY: A or V
row), `problems()` reports two rows for one file and rows matching no
file; `MigrationStartupCheck` logs a warning instead of failing on a
duplicate. Runner (L3): new `tools/apply_migrations.py`, called by the
now thin `tools/apply-migrations.sh`: same rule incl. `--check`; refuses
before running anything (exit 4) on rows matching no file, two rows for
one file, a wrong letter or a number twice; writes `V<n>` for legacy
`.sql` files (L1); after a legacy `.py` accepts `V<n>` or `A<n>` and
renames `A0009` → `V0009`; reads `LAST_LEGACY` from `MigrationLedger.java`.
`MigrationsAppliedTest` (7 tests): letters per folder, no number twice,
side marker within 3 lines above LAST_LEGACY (none yet), snapshot ledger
rule (no A row ≤ LAST_LEGACY, every A file ≤ LAST_LEGACY has its V row, no
V row above), runner prints the same LAST_LEGACY and finds the test DB
with 0 pending. `__pycache__` (8 `.pyc`) deleted and excluded from the jar
(`pom.xml` resources). Live references: importer tests (`helpers.py`,
`test_import.py` paths; `'V0039'` stays), `run.sh` `max(substr(version, 2))`,
`snapshot.txt`. No DB written: both DB sha256 equal the start record, `--check`
0 pending on both. Proof (`./mvnw clean` first; a stale `V0007` in
`target/classes` makes `MigrationsAppliedTest` fail with "found twice"):
scratch copies of the dev backups `pre_V0009`, `pre_V0017`, `pre_V0051`
replayed to head with the new runner: schema (122 statements), 49 tables,
134,094 rows and the ledger (67 rows, all V names) identical to the dev DB,
`source_key_history` equal without `changed_at`; the `pre_V0009` run
renamed `A0009` → `V0009`. Negative cases on dev DB copies, all refused
before running anything and the copies unchanged: N1 no legacy rule, N2 a
stray row `V0099`, N3 rows `V0013` and `A0013`, N4 a stale `V0007` file next
to `A0007`. Docs: `dev/howtos.md` (folders in use, runner section),
`admin/setup.md` (backup names), `dev/testing.md` (run.sh line),
`dev/workflows/app-start.md`, `testing.md`. `gate.sh full --strict`: backend 438, flutter 97,
importer 36, UI 173, all 0 failed, 0 skipped; UI `backend.log` "up to
date (67 scripts)". No screenshot
(nothing visible changed).

**S2c — Done 2026-12-19.** `DataFormEntityType` deleted; entity-type
fields are text (Q1, F1, F2, F10, F11; review 7 cold finding 8, blockA
finding 13). Backend: `DataForm.entity`, `EntityProvider.entityType`,
`EntityRenderer.entityType` are `String`; the 9 `resolveClass`/`classOf`
helpers and the `.name()` call sites take the name directly.
`AppConfigTreeBuilder` gets the registry and `BuildContext.entityTypeOf`
reports `UNKNOWN_ENTITY_TYPE` (wording as `UNKNOWN_ENUM_VALUE`, value
ignored) at the three places. `ConfigIntegrityChecker` `GRID_FORM_TYPE_MISMATCH`
uses `Objects.equals` (F1; no other `==`/`!=` on the entity type found).
Writes (F2): `AppConfigMutationService` checks the values of the types
`DataFormEntityType`, `EntityProviderEntityType`, `EntityRendererEntityType`
in `addNode`, `updateNode` and `setChildValues` with the new
`EntityTypeRegistry.requireKnown` before writing, so `updateDataForm`
(`AppConfigMutationController:149`), the provider/renderer updates and the
editor's generic `setAppConfigChildValues` are all covered;
`classOf` throws the new `EntityTypeRegistry.UnknownEntityTypeException`
(an `IllegalArgumentException`), which `ConfigChangeExceptionResolver` turns
into `BAD_REQUEST` with the name, also for the query `bindingProposals`
(`EntityQueryController`/`DataBindingService` take a `String`). GraphQL
inputs `UpdateDataFormInput.entity`, `UpdateEntityProviderInput.entityType`,
`UpdateEntityRendererInput.entityType` are `String`; the schema snapshot
loses the enum (no frontend change needed: variables are sent as whole input
objects). `appConfigTypeEnumValues` answers `[]` for a type whose
`java_type` is not an enum. DB: framework script `V0067__entity_type_kinds_text.py`
(`# side: framework`, version from the file name, "already applied" and
"predecessor present" by number, types by code, stops on an unexpected
`java_type`) sets `java_type = java.lang.String` for the 3 types (ids 5, 10,
12 in both DBs; `is_enum` stays 1); `AppConfigTypeSeeder` the same; dry
run, backups (`backup.sh`, runner `pre_V0067`), applied to the dev DB and the
snapshot (VACUUM), `snapshot.txt`. Enum file deleted; `FrameworkBoundaryTest`
allow-list now `ExpressionTypeResolver`, `InjectableSourceBuilder`;
`EntityTypeRegistryTest` and `EntityTypeNamesQueryTest` no longer compare
with the enum (45 names, round trip, `requireKnown`); `GuideFindingsTest`
and the camera tests (`FormRulesRunTest`, `LensModelDatingFormTest`,
`YearRulesTest` via `registry.classOf`, 4 more `.name()` asserts) adapted.
New `EntityTypeNameCheckTest` (6 tests): unknown names at load (3
`UNKNOWN_ENTITY_TYPE`, values null), known names load as text, refused
before writing in `addNode`/`setChildValues`/`updateNode` (row count and
stored value unchanged), GraphQL `updateDataForm`/`updateEntityProvider`/
`updateEntityRenderer` and `bindingProposals` with an unknown name are
`BAD_REQUEST` naming it, `appConfigTypeEnumValues` empty for
`DataFormEntityType`. Proofs: ConfigIntegrityChecker issue count on the dev
DB and the snapshot (each plus `test-config.sql`) 1 before (S1 code on the
pre-S2c backups) and 1 after (`LIST_VIEW_EXPRESSION_FILTER`);
`config-diff` 0 differences; ledgers identical (68 rows), 0 pending on both.
Docs: `reference/config.md` section "Entity types" with the new generated
`{entity-type-table}` (`codefacts.entity_types`: `@Entity` classes of the
model package from `application.properties`, names by the registry's rule)
instead of `{enum-table} DataFormEntityType`; `{config-tree}` shows these
fields as "an entity type"; `descriptions.yaml` block removed;
`appconfig-model.puml` fields `String`; `dev/howtos.md` "Add a domain
entity" step 2 (nothing to register) and step 5; `dev/framework-vs-app.md`
(coupling text, rows 1, 4, 5 gone, rows renumbered 1–7, new section "Entity
types: generic since the registry"); `concepts/configuration.md`,
`concepts/building-a-form.md`, `admin/setup.md`, `admin/tutorial.md`,
`admin/howtos.md`, `intro/glossary.md`, `intro/overview.md`,
`dev/architecture.md`, `dev/workflows/config-editor.md`, `dev/workflows/forms.md`,
`dev/workflows/list-view.md`, `dev/workflows/app-start.md`; superseded note in `dataForms.md`; the other
STALE pages re-read and verified unchanged. `gate.sh full --strict`: backend 444, flutter 97, importer 36, UI 173, all 0 failed, 0 skipped (the first strict run had 3 timing failures in `YearPickerTest` under machine load, 247 ms instead of 300 ms and two timeouts; the class alone passed 3/3 and the rerun of the whole gate was green).
No screenshot (nothing visible changed).

**S3a — Done 2026-12-19.** Formula imports from the setting; app classes
through the model classes' loader (T1; review 5 F3, F4, F7, F13; review 7
cold finding 9). photracs_tests_ui first: `test-config.sql:327` names
`CameraLensProducer` by its simple name (no stored row or test expression
names the package any more). Backend: `InjectableSourceBuilder` is a bean
(`@Component`, constructor from `EntityTypeRegistry`): imports
`sciens.cyrodracs.expression.*`, `sciens.cyrodracs.appconfig.*`,
`import <cyrodracs.app.model-package>.*;`, `java.util.*`, `java.time.*`;
scaffold line counts per instance (`classScaffoldLines()`,
`snippetScaffoldLines()`), `importsDisplay()`, `importedPackages()`,
`classLoader()`; a no-argument constructor with the framework imports only
and its own loader (used through `new InjectableExecutor()` by the 3 unit
tests). Call sites: `CompileCheckService` (source, Janino parent, error line
offset), `InjectableExecutor` (source, Janino parent; `@Autowired`
constructor beside the no-argument one), `ExpressionTypeResolver` (prefixes
from the builder plus `java.lang.`, `Class.forName(name, false, loader)`).
New `EntityTypeRegistry.modelClassLoader()` (the loader of the model
classes) is the Janino parent and the lookup loader. `grep Class.forName
src/main/java`: `AppConfigQueryController` (stored enum classes) and the
resolver's loader-based lookup only. GraphQL query `expressionImports:
String!` (`ExpressionQueryController`), schema snapshot. No framework main
file names the app package: `FrameworkBoundaryTest` `MAIN_ALLOWED` is empty
(test-file limit 19 unchanged). Frontend: `_kImports` deleted;
`AppConfigService.fetchExpressionImports` (static cache of the pending
request, dropped on failure and with `clientOverride`) and the editor's
import block (`FutureBuilder`, "loading imports…", "Imports not loaded: …",
test ID `expressionEditor.imports`); new GraphQL document
`ExpressionImports` (S3b's schema check covers it too). Tests:
`CompileCheckServiceTest` (+4: line count = imports + 4, error line counted
from the user's code, bean imports the setting's package and uses the
registry's loader, resolver finds `CameraLens` and the enum `CameraLensKind`
through it, no-argument builder framework-only), new `ExpressionImportsQueryTest`,
`StoredExpressionsCompileTest` unchanged and green (all stored bodies of the
snapshot incl. `test-config.sql`; the dev DB is covered by `config-diff` 0
differences), widget test `expression_editor_imports_test.dart` (3), UI test
`ExpressionEditorImportsTest` (opens `cameraMountFilter`, {ui}`Edit Source`,
block = `expressionImports`). Docs: `dev/workflows/expressions.md`,
`dev/framework-vs-app.md` (backend rows 1–2 and frontend row 3 gone, rows
renumbered 1–4), `dev/architecture.md` and `architecture-layers.puml` (no red
arrows: both seams go through the setting), `dev/howtos.md` step 4,
`dev/testing.md` (test ID, operation name, allow-list empty),
`concepts/dynamic-forms.md`, `admin/setup.md`, `reference/graphql.md`; the
other STALE pages re-read and verified unchanged. `gate.sh full --strict`: backend 449, flutter 100, importer 36, UI 174, all 0 failed, 0 skipped; UI `backend.log` "up to date (68 scripts)".
Screenshot: parley `work/shots/S3a/1-expression-editor-imports.png`.

**S3b — Done 2026-12-19.** Framework main code strict; frontend schema
check; Dart boundary test (review 6b F2a, F14). Comments without app names
in the backend (`DataForm`, `DataFormElement`, `EntityTypeRegistry`,
`ColumnRenderer`, `FilterExecutor`, `PendingDotPathResolverService`,
`PickerCandidatesService`, `ReferenceGuard`, `InjectionContext`; examples
now a neutral book/author/publisher model) and the frontend
(`trina_grid_adapter.dart`, `test_id.dart`, `form_renderer_view.dart`,
`expression_editor_dialog.dart`). `FrameworkBoundaryTest`: the main
allow-list is gone, no framework main file may name the app package (test-file
limit 19 unchanged). `SchemaSnapshotTest` gets a second test (always runs):
the SDL contains no simple name of a class of the model package (read from
`cyrodracs.app.model-package`, classes from the class path). New
`FrontendOperationsTest` (backend, no Spring): finds the workspace by the
locator (missing frontend = fail), tokenises `cyrodracs_frontend/lib/**/*.dart`
(comments skipped), takes every string literal starting with
`query`/`mutation`/`subscription`/a selection set, appends
`_appConfigFields` where `...AppConfigFields` is spread, fails on any other
Dart interpolation, validates each with graphql-java's `Validator` against
the generated schema; the plan's 28 are **33** documents today (the test
asserts the count; `AppInfo`, `EntityTypeNames`, `ExpressionImports` and the
config-editor mutations passed to `_mutateWithVars` included). Negative
trial: a misspelt field in two documents of a copied `lib/` was reported with
file and line. New frontend test `test/boundary_test.dart`: `lib/` names
neither `sciens.cyrodracs.camera`, `photracs` nor a `'CAMERA_` literal
(comment lines skipped; trial file with `'CAMERA_LENS'` failed it).
Done-when grep: no `sciens.cyrodracs.camera` in `cyrodracs/src/main/java`
outside `camera/`, none in `cyrodracs_frontend/lib`. Docs: `dev/testing.md`
(boundary test strict, SDL check, new section "Contract tests between
frontend and backend"), `dev/howtos.md` (GraphQL recipe step 5: variables,
`EXPECTED_DOCUMENTS`), `dev/framework-vs-app.md`; the other STALE pages
(comment-only changes) re-read and verified unchanged. `gate.sh full
--strict`: backend 451, flutter 101, importer 36, UI 174, all 0 failed,
0 skipped. No screenshot (nothing visible changed).

**S4t — Done 2026-12-19.** Drift check recognises pure moves (R5-Q3),
docs repo only. `tools/check_drift.py --moved [PAGE …]` (`build.sh moved`):
for every covered file or folder that is gone from the work tree, the new
path comes from `git diff -M30%` between the page's verified commit and
HEAD of the same repo key (sub-folders such as `photracs/…` included; no
second repo key, that is block E); a deleted file whose small size keeps
it under the rename threshold is paired with the one added file of the
same name and equal content. `covers:` is rewritten (block and flow
style); `verified` of that repo goes to HEAD only when every covered file
of the repo is unchanged or a pure move (byte-identical apart from the
first `package` line of a Java file, no uncommitted edits; a moved folder
must contain exactly the moved files). Rename + edit, a changed `import`,
an added file in a moved folder or another changed covered file keep the
page STALE; a deleted file stays an error. Tests `tools/test_check_drift.py`
(`build.sh test`, 11 cases on throw-away git repos: rename, rename +
package line into `photracs/`, rename + edit, rename + changed import,
delete, other covered file edited, uncommitted edit, folder move, folder
move + new file, tiny file below the rename threshold, no move). Trial on a
scratch clone (camera package `git mv` to `photracs/…/model`, package lines
rewritten): `intro/overview.md` and `dev/framework-vs-app.md` re-stamped.
Note for S4b2: moves that also rewrite `import` lines are not pure, so those
pages stay STALE and are re-read by hand. On the real docs `--moved` finds
nothing (0 notes). Docs: `dev/testing.md` (commit order: the `--moved`
exception), `cyrodracs_docs/CLAUDE.md` (Done rule, commands).

**S4c0 — Done 2026-12-19.** Workspace locator in scripts and tests; docs
tools with several source roots (review 6b F7, F11; review 7 cold finding
7). Shell scripts: one `find_workspace` function (`$CYRODRACS_WORKSPACE`,
else walk up from the script to the folder holding `cyrodracs_db/`; no
workspace = exit 2 with a message) in `tools/config-diff.sh`,
`photracs_tests_ui/run.sh` (a relative `PHOTRACS_SNAPSHOT` counts from the
caller's folder), `cyrodracs_docs/build.sh` (`schema`); in `gate.sh` and
`dev-app.sh` the existing function now really stops (`|| exit 2`; before,
`exit` only left the subshell) and makes the variable absolute.
`apply-migrations.sh` calls its helper by its own folder;
`tools/apply_migrations.py` finds the backups folder by the locator and
takes the A folder as `--app-folder DIR` (default the repo's
`db/migrations-app`; a missing folder is exit 1). Backend tests: new test
helper `testsupport/Workspace` (`root()`, `resolve(…)`), used by
`TestDatabaseSession.snapshotFile` (was `besideRepo` with `user.dir/..`;
callers `SchemaDriftTest`, `SeederTypesMatchSnapshotTest`,
`TestDatabaseSessionTest`), `FrontendOperationsTest` (its own copy of the
rule removed) and `MigrationsAppliedTest` (runner path); `WorkspaceTest`
(4). `MigrationsAppliedTest` +1: the wrapper from a temp folder with
`--app-folder` agrees (0 pending), with an empty A folder it refuses
(exit 4). Importer tests: `helpers.find_workspace`, `MIGRATIONS_APP` (also
used by `test_import.py`), new `test_workspace.py` (2). Docs tools:
`codefacts.find_workspace` used by `conf.py`, `check_refs.py`,
`check_drift.py` (were `parents[2]` / `ROOT.parent`);
`codefacts.BACKEND_SOURCES` = list of (source root, owner) with owner
`framework`, `application` or `by package` (today one root, by
`notation.APP_PACKAGE`), used by `notation.py` (`BACKEND`; a missing root
is a build warning) and `codefacts.entity_types`; `check_drift.SOURCES`
takes a list of (folder, suffix) per repo key; `check_refs.CODE_DIRS`
unchanged. New `tools/test_source_roots.py` (8; `build.sh test` 20): the
real docs classify `Camera` as application and `EntityProvider` as
framework, a second root with owner `application`, model package found in
a second root, drift scans and checks every root, locator rules. The built
HTML still colours `Camera` orange (`cy-application`). Docs:
`dev/howtos.md` (runner from any folder, `--app-folder`, table "where the
rule is implemented"), `dev/testing.md` (`TestDatabaseSession` finds the
snapshot by `Workspace`), `cyrodracs_docs/CLAUDE.md` (notation source
roots); `admin/setup.md` re-read, verified unchanged. The first `gate.sh
full` ran from `/tmp` (gate, `run.sh`, `apply-migrations.sh`,
`config-diff.sh` all from another folder): backend 456, flutter 101,
importer 38, UI 174, all 0 failed, 0 skipped; only the docs check was red
(4 STALE pages before the commits). `gate.sh full --strict` (from `/tmp`):
backend 456, flutter 101, importer 38, UI 174, all 0 failed, 0 skipped. No screenshot (nothing
visible changed).

**S4b1 — Done 2026-12-19.** Framework switched on by `@EnableCyrodracs`
beside the old app class (R5-QA; review 5 impl F5 (b), F6). Backend: new
`sciens.cyrodracs.EnableCyrodracs` (`@Import` of `CyrodracsConfiguration`
and `CyrodracsPackagesRegistrar`), now on `CyrodracsApplication` next to
`@SpringBootApplication` (scanned and registered twice, harmless).
`CyrodracsConfiguration` is a plain class with `@ComponentScan("sciens.cyrodracs")`
and the exclude filters `TypeExcludeFilter`, `AutoConfigurationExcludeFilter`
and every `@SpringBootConfiguration` (not a `@Configuration`, so no scan finds
it). `CyrodracsPackagesRegistrar` (`ImportBeanDefinitionRegistrar`,
`EnvironmentAware`) registers `sciens.cyrodracs` and the value of
`cyrodracs.app.model-package` as auto-configuration packages (fails at start
when the setting is empty). No `@EntityScan`, no `@EnableJpaRepositories`, no
Boot auto-configuration class names. Found on the way: Spring Data scans each
auto-configuration package on its own, so a package inside another one gives
every repository twice (first run: "bean 'focusDriveRepository' … already
defined"); the registrar therefore leaves out a package covered by another
registered one, the annotated boot class's own package (registered by
`@SpringBootApplication`) included. Today that leaves only `sciens.cyrodracs`
(the model package lies inside it); for S4b2 (boot class `photracs`, model
`photracs.model`) the model package is covered by the boot package. A boot
class must not lie inside the framework or model package next to
repositories of its own. Tests: `EnableCyrodracsTest` (today's context: the
framework and model packages covered, no package registered twice or inside
another, 45 registry entities, 48 repositories (45 + 3), exactly one
`DataSource` and one `GraphQlSource`, the framework's own schema; plus the
package rule on three cases) and `sciens.enablecheck.EnableCyrodracsAloneTest`
(boot class outside the framework package with only `@SpringBootConfiguration`,
`@EnableAutoConfiguration`, `@EnableCyrodracs`: the same checks). Test time:
the second context starts in about 0.6 s (the main one about 4.2 s); backend
tests about 31 s instead of about 27 s wall time per gate log; no "database
is locked". Docs: `dev/architecture.md` new section "How the application
switches the framework on" and the infrastructure row (covers the three new
files), `dev/howtos.md` "Add a domain entity" step 1 (the model package,
registered by `@EnableCyrodracs`, instead of "scans from
`CyrodracsApplication`"). `gate.sh full --strict`: backend 459, flutter 101,
importer 38, UI 174, all 0 failed, 0 skipped; UI `backend.log` "up to date (68
scripts)". No screenshot (nothing visible changed).

**S4b2 — Done 2026-12-19.** App classes to `photracs.model` (T1, T2,
R5-QA; review 6 F4, F6, F12; review 7 cold findings 6c, 7, 10). Backend:
`git mv` of `src/main/java/sciens/cyrodracs/camera` (108 files; the plan's
109 counted one too many) and `src/test/java/sciens/cyrodracs/camera` (32)
to `photracs/model`, package lines rewritten (git sees 140 renames); `sed`
`sciens.cyrodracs.camera` → `photracs.model` over the test sources (imports,
qualified names and strings in 19 framework test files, the JPQL enum
literals in 7 lens tests).
New boot class `photracs.PhotracsApplication` (`@SpringBootApplication`,
`@EnableCyrodracs`); `CyrodracsApplication` deleted; registered packages
`photracs` (boot package, covers the model) and `sciens.cyrodracs`.
`CyrodracsApplicationTests` → `photracs.PhotracsApplicationTests` (checks the
app context with `EnableCyrodracsTest.assertFrameworkSwitchedOn`); test-only
boot class `sciens.cyrodracs.CyrodracsTestApplication`
(`@SpringBootConfiguration`, `@EnableAutoConfiguration`, `@EnableCyrodracs`)
for the framework tests; `EnableCyrodracsTest` package-rule cases for both
boot classes. Three Spring contexts in a test run (app, framework tests,
`EnableCyrodracsAloneTest`) on one temp copy: no "database is locked"; test
count unchanged (459). Setting `cyrodracs.app.model-package=photracs.model`
in both properties files. `FrameworkBoundaryTest`: the app is everything
below `photracs/`; framework main code may name neither `photracs.model`,
`photracs` nor `sciens.cyrodracs.camera` (trial: a `// photracs` comment in
`EnableCyrodracs.java` failed it); test-file limit 19 unchanged (now on
`photracs.model`). DB: no stored row in the dev DB, its bootstrap DB or the
snapshot names the old package (read-only scan of all text columns), so no
script. `dev-app.sh`, `run.sh` and `gate.sh` name no class (jar main class
from the Boot plugin: `Start-Class: photracs.PhotracsApplication`).
Docs: `notation.APP_PACKAGE = "photracs/"` (the namespace, so the boot class
is coloured as application too; `test_source_roots.py` checks
`PhotracsApplication`); `build.sh moved` re-stamped `dev/howtos.md` and
`intro/overview.md` (pure moves) and rewrote the covers of
`dev/framework-vs-app.md` and `dev/testing.md`, which stayed STALE (changed
imports) and were re-read; `dev/framework-vs-app.md` (application in its own
namespace, boot class row, test paths, boundary test, new draft section "How
an application plugs in"), `dev/architecture.md` (switch-on section with
`PhotracsApplication` and the three context tests, layer table),
`dev/testing.md` (boundary test, the two boot classes of the Spring tests),
`dev/howtos.md`, `dev/workflows/expressions.md`, `admin/setup.md` (setting),
`domain-entities.puml`; `admin/howtos.md`, `dev/workflows/app-start.md`
re-read, verified unchanged. `gate.sh full --strict`: backend 459, flutter 101, importer 38,
UI 174, all 0 failed, 0 skipped (`SchemaDriftTest` 2/2 green); UI
`backend.log` "up to date (68 scripts)". Same lists: the 22 list views with a
provider answer the same `totalCount` and the same first page (sha256 of 50
rows) from the S4b1 jar and the new jar, each on its own copy of the dev DB,
and from `dev-app.sh start` on the dev DB (backup taken; `Started
PhotracsApplication`); dev DB and bootstrap sha256 unchanged by the start.
Screenshots: parley `work/shots/S4b2/` (cameras 503, lenses 14049, the
expression editor's import block with `import photracs.model.*;`).

**S4c1 — Done 2026-12-19.** photracs as a sub-folder Maven project on the
installed framework jar (R5-R2, T1, FT, R5-Q4; review 5 impl F7, review 5
ops F4, review 7 cold findings 5, 6, 7, 10). Root `pom.xml`: plain library
jar (no Boot plugin, `spring-boot.run.skip`), PostgreSQL, devtools and the
JUnit launcher dropped, no `application.properties` in the jar;
`BootstrapDataSourceConfig` has no `./appConfig*.db` defaults any more
(`BootstrapDataSourceConfigTest` uses temp paths, +1 test: no default).
`cyrodracs/photracs/`: `pom.xml` (Boot parent 4.0.5, `sciens:cyrodracs`
SNAPSHOT, Boot plugin, devtools, `META-INF/spring-devtools.properties`
`restart.include` for the framework jar; `sqlite-jdbc` pinned to the
framework's 3.47.1.0, because the Boot parent's managed 3.50.3.0 replaced the
transitive one — found by comparing the dependency lists, the only
difference), `git mv` of `src/main/java/photracs`, `application.properties`
(`ddl-auto=none`, `spring.application.name=photracs`), `db/migrations-app`,
and every test that needs Spring or the snapshot with its helpers, packages
unchanged (44 framework test files incl. `TestDatabaseSession(Test)`,
`Workspace(Test)`, `CyrodracsTestApplication`, `MigrationsAppliedTest`,
`SchemaDriftTest`, `SeederTypesMatchSnapshotTest`,
`StoredExpressionsCompileTest`, `FrontendOperationsTest` (needs the
workspace), `EnableCyrodracsAloneTest`; plus the 33 `photracs` test files), the test properties (`ddl-auto=update`) and the
`LauncherSessionListener` file. The root keeps 11 unit classes;
`ReadOnlyTx` stays there (only the three runner unit tests use it, the plan
listed it under the moves); `ValueConverterTest` uses a local enum;
`SchemaSnapshotTest` keeps the schema writer, its model-package check moved
to photracs as `SchemaFrameworkOnlyTest`; `FrameworkBoundaryTest`: no
`photracs` folder in the framework sources, main code names no app package
or `photracs`, unit tests name no model package (the limit 19 is gone).
No surefire `test.db.source` properties: the S4c0 `Workspace` locator
already finds the snapshot from `photracs/`. T1: `tools/importer`,
`tools/migrations/lenses`, `config-diff.sh` and `dev-app.sh` moved into
`photracs/` (A0009/A0027 find `photracs/tools/migrations/lenses` again,
the walk-up scripts find `photracs/tools/importer`); the generic runner has
no default A folder any more (alone it knows only V scripts and refuses a
photracs DB with exit 4); `photracs/tools/apply-migrations.sh` wraps it with
the photracs folder. New `photracs/tools/ensure-framework.sh`: key = HEAD
tree without `photracs` + diff and untracked files outside `photracs/`
(`photracs/.cache/framework.key`), `./mvnw -q install -DskipTests` at the
root when stale or the jar is missing; used by `photracs/dev-app.sh` (jar
from `photracs/target`, cache and `backend.log` in `photracs/`), `run.sh`
(`photracs/target/photracs-*.jar`; `--rebuild` forces the install) and
`gate.sh` (root `./mvnw test` with the schema, then ensure-framework and
`../mvnw test` in `photracs/`, counts summed, each project must pass > 0;
importer, runner and config-diff from `photracs/tools`). Docs tools:
`codefacts.BACKEND_SOURCES` = root `framework` + `cyrodracs/photracs/src/main/java`
`application`, `APP_PROPERTIES` in photracs, `check_drift.SOURCES` and
`check_refs.CODE_DIRS` with the photracs roots; the built HTML colours
`Camera` and `PhotracsApplication` as application, `EntityProvider` as
framework. Done-when: root `./mvnw verify` alone on a copy of the root
outside the workspace (no photracs, no snapshot): 66 tests, 0 failed (1
skipped: the schema writer without `schema.snapshot`); `cd photracs &&
../mvnw verify`: 395, 0 failed. Replay proof repeated in the new layout:
scratch copies of `pre_V0009`, `pre_V0017`, `pre_V0051` brought to head by
`photracs/tools/apply-migrations.sh`: schema (122 statements), 49 tables,
134,095 rows (content hashed per table) and the ledger (68 rows, legacy
under V names) identical to the dev DB. STOP check: `backup.sh`, then
`photracs/dev-app.sh start` ("Started PhotracsApplication", "up to date (68
scripts)"); the 22 list views answer the same `totalCount` and first page as
the S4b2 dev run; dev DB and bootstrap sha256 unchanged by the start; no
`appConfig*.db` in `cyrodracs/`. A wrong DB path now stops the start (`no
such table: app_config_type`, `ddl-auto=none`) and leaves two empty files;
the admin guide says so. Lens form with validity rules: opened on the dev app
(lens 1, `lensForm`); the message ("At least 0.5, at most 2 decimals." for
focal −5) and a save (focal 11, `success`, row changed) on the same jar
against a copy of the dev DB (port 8097, own web build), so the dev DB was not
written. Docs: `admin/setup.md` (two projects, start, settings, ddl-auto,
the wrong-path warning, restore through the photracs wrapper),
`admin/howtos.md`, `dev/testing.md` (two projects, ensure-framework, gate
step 2, boundary test, schema tests), `dev/howtos.md` (paths, migrations
through the wrapper, new tables only by script), `dev/framework-vs-app.md`
(own project, tests, draft "How an application plugs in" step 0),
`dev/workflows/app-start.md` and its diagram (ddl-auto none),
`dev/architecture.md`; `build.sh moved` re-stamped `intro/overview.md`;
workspace and backend `CLAUDE.md` (Running). `gate.sh full --strict` (from
`/tmp`): backend 461 (root 66 + photracs 395), flutter 101, importer 38, UI
174, all 0 failed, 0 skipped; UI `backend.log` "up to date (68 scripts)".
Screenshots: parley `work/shots/S4c1/` (dev app lenses list and lens form,
validity message and save on the copy).

**S4c2 — Done 2026-12-19.** Separation finished for blocks A–D (SP1;
review 7 cold finding 6 (b)–(d), review 6 C3). Docs and workspace only,
no code change. `dev/framework-vs-app.md`: intro without "still names the
camera application", framework packages incl. `migration` and
`EnableCyrodracs` (new rows Migrations, Switch-on), the stale paragraph on
camera examples in comments replaced (S3b made them neutral), and "How an
application plugs in" completed (no longer a draft): Maven project on the
installed jar (SQLite pin), boot class with `@EnableCyrodracs`, the
settings (`cyrodracs.app.model-package`, `cyrodracs.app.name`, database
paths, `ddl-auto=none`), entities, A scripts in the app's
`db/migrations-app/` applied through the runner with `--app-folder`,
tests, running; and what an application does not bring: no GraphQL fields
(`QUERY_SDL`/`MUTATION_SDL` in `GraphQLSchemaConfig`, built by
`GraphQlSourceConfig`, no extension point), no frontend, no framework
change. `dev/testing.md`: new section "Build order and running the backend
tests by hand" (`./mvnw install`, then `../mvnw verify` in photracs; root =
unit tests only; Spring tests in photracs until the playground; the gate
runs everything). `admin/setup.md`: parts table with all five folders and
the locator, requirements (`python3`, `git`, `curl`, `ss`, Flutter
lookup, Playwright download), new section "Setting up from scratch" (4
clones, `cyrodracs_db/`, paths, install + photracs verify, `run.sh`,
`dev-app.sh start`, docs setup, gate), runner backups and the photracs
tools. Proof of the from-scratch path: the photracs jar started on a copy
of the snapshot as `appConfig.db` with a missing bootstrap file (port 8097,
scratch folder): bootstrap created, "up to date (68 scripts)", `appInfo`
photracs, `cameras` 503 rows; stopped. Specs: this section's status (A–D
done, heading ✅, roadmap item 6), the playground backlog under "Open",
the open item on the unversioned `cyrodracs_db/backup.sh`, "Camera queries"
marked done (S4a); operational paths after S4c1 in `lenses.md` (A folder,
lens sources, BK port check) and `testing.md` (T2 layer table: unit and
integration rows, runner and `config-diff.sh` paths). Workspace
`CLAUDE.md` (folder table, DB paths and wrong-path behaviour, migration
folders, build order, tools, gate) and the project memory notes (dev app
path, structure, separation status, importer path) updated; the backend
`CLAUDE.md` checked, correct. No STALE page (no code commit in this
phase); the three edited guide pages re-read against the code and marked
verified. `gate.sh full --strict` (from `/tmp`): backend 461 (root 66 +
photracs 395), flutter 101, importer 38, UI 174, all 0 failed, 0 skipped;
UI `backend.log` "up to date (68 scripts)". Screenshots: parley
`work/shots/S4c2/` (the four changed doc sections).

**E0 — Done 2026-12-19.** Start record E0 = rollback point R0 (parley
`start-records.md`: cyrodracs `1f03421`, cyrodracs_frontend `e326686`,
cyrodracs_docs `e141867`, photracs_tests_ui `3a0ec8a`, all clean; dev DB and
snapshot sha256). BS: the original `cyrodracs_db/backup.sh` committed
verbatim as `cyrodracs/photracs/tools/backup.sh` (first commit of E0, the
undo source), then edited: `# side: app`, the workspace locator
(`$CYRODRACS_WORKSPACE`, else walk up to `cyrodracs_db/`), `DB_DIR` =
`<workspace>/cyrodracs_db`, and `--prune` selects only
`^<db>_[0-9]{8}_[0-9]{6}\.db$` (review-ef I1/M12), so the runner's `_pre_`
backups and renamed backups are never pruned. `dev-app.sh start` calls
`$APP/tools/backup.sh`. `cyrodracs_db/backup.sh` (no repo) is now a pointer
that runs the first existing of `<workspace>/photracs/tools/backup.sh` and
`<workspace>/cyrodracs/photracs/tools/backup.sh` with all arguments, so it
survives E4 (review-ef2 I2). Prune trial on a scratch copy of the 170
backups: `--prune 1` kept all 56 `appConfig_*_pre_*` (113 `_pre_` in all) and
the renamed ones, removed only older timestamped copies. Docs:
`admin/setup.md` (parts table, setting up from scratch: `cyrodracs_db/`
needs no script any more, start step 2, "Backup and restore" with the prune
rule and the pointer, photracs tools; covers `photracs/tools/backup.sh`),
`admin/howtos.md` (backup hint) re-read and verified; workspace and backend
`CLAUDE.md`. Spec: roadmap item 6, this section's status, SP1/QF1 marked
superseded in part (FS, EL), decisions FS, BS, EL, EV, EH, ED, EF, EN, PA,
IM, the E/F phase list, the backup open item closed and the open item on
backend releases. `dev-app.sh start` made a backup and served (backend
answers, web 200), then stopped; dev DB and snapshot sha256 unchanged.
`gate.sh full --strict` (from `/tmp`): backend 461, flutter 101, importer 38,
UI 174, all 0 failed, 0 skipped; docs 0 STALE.

**E1 — Done 2026-12-19.** New local repo `photracs` (`git init -b main`;
the phase refuses an existing folder), commit 1 `c68f80b` = pure import
(EH = A): `git archive` of `cyrodracs:photracs/` at `b543dda` (488 files) at
the root, plus `mvnw`, `mvnw.cmd`, `.mvn/wrapper/maven-wrapper.properties`
and `.gitattributes` from the cyrodracs root (review-ef M6): 492 imported
files, each with the same blob id and mode as its source (`ls-tree`
compared; `ls-files` 494 with the new `.gitignore` of `plan-ef.md` section 2
and `README.md` with a History section: source repo, SHA, old paths,
`git log -- photracs/`). `mvnw.cmd` stored as in cyrodracs (index LF,
`text eol=crlf`). No file edited; scripts still work from
`cyrodracs/photracs` until E2. Start record E1 carries `photracs: c68f80b`
(appended by hand, review-ef2 M2). Scratch clone: `./mvnw -o test-compile`
with its own wrapper green. Dev app stopped (stays stopped until E4,
apart from E2's screenshot); dev DB and snapshot sha256 unchanged.
`gate.sh full --strict` (from `/tmp`): backend 461, flutter 101, importer 38,
UI 174, all 0 failed, 0 skipped; docs 0 STALE.

**E2 — Done 2026-12-19.** photracs runs from its own repo. Start record E2
(cyrodracs `b543dda`, cyrodracs_frontend `e326686`, cyrodracs_docs
`825172d`, photracs_tests_ui `3a0ec8a`, photracs `c68f80b` appended by hand,
since the gate's list got photracs only in this phase). photracs:
`tools/ensure-framework.sh` finds `cyrodracs` by the workspace locator
(exit 2 if missing) and keys the install over the whole cyrodracs repo
(HEAD + diff + untracked files); `tools/apply-migrations.sh` calls
`<workspace>/cyrodracs/tools/apply-migrations.sh` by the locator;
`dev-app.sh`: `FRAMEWORK=$WS/cyrodracs`, `APP=$WS/photracs`, `./mvnw`, one
backend key over cyrodracs + photracs (web key unchanged until E5a);
`MigrationsAppliedTest` reads the A folder and the wrapper in `photracs/`;
`Workspace` javadoc (seven repos), `WorkspaceTest` fake path, pom comment,
A-folder README (framework scripts in `cyrodracs/src/main/resources/db/migrations/`),
README (status). Migration scripts untouched. photracs_tests_ui `run.sh`:
`# side: app`, `APP_PROJECT=$WS/photracs`, `./mvnw`, the same combined key,
summary names framework and photracs commits; README. cyrodracs
`tools/gate.sh`: `REPOS` + `photracs` (review-ef2 M2); the gate's own app
paths stay on `cyrodracs/photracs` until E3. Checks: `./mvnw verify` in
photracs 395 passed; importer 38; `apply-migrations.sh --check` 0 pending on
copies of the dev DB and the snapshot; key trial on scratch clones: a
framework-only edit changes the backend key of `dev-app.sh` and `run.sh`
(and the framework install key), an app-only edit only the backend key.
`photracs/dev-app.sh start` built and served from the photracs repo
(`photracs/.cache/dev-backend.jar`): lenses list 14049 total = rows of
`camera_lens`; then stopped (screenshots parley `work/shots/E2/`). Dev DB and
snapshot sha256 unchanged. Docs: `dev/testing.md` (two repos, ensure-framework
key, build order, by-hand commands, `run.sh` backend and key, start record
repos) and `admin/setup.md` (build step, start, "Starting", "Stopping")
re-read, updated, verified. `gate.sh full --strict` (from `/tmp`):
backend 461, flutter 101, importer 38, UI 174 (built from photracs `76570df`
by the new `run.sh`), all 0 failed, 0 skipped; docs 0 STALE.

**E3 — Done 2026-12-19.** Gate split (R5-Q5). Start record E3 (cyrodracs
`cb07760`, cyrodracs_frontend `e326686`, cyrodracs_docs `cc64c8c`,
photracs_tests_ui `39dc48b`, photracs `76570df`, all clean; written by the
old gate, whose list got photracs in E2). New `photracs/tools/gate.sh`
(`# side: app`) = the full gate, the old script on the new paths:
framework `<workspace>/cyrodracs`, app `<workspace>/photracs` (`./mvnw`),
importer, apply-migrations and config-diff from the photracs repo,
snapshot and UI tests unchanged in `photracs_tests_ui`; explicit required
repo list of 5 (`cyrodracs`, `cyrodracs_frontend`, `cyrodracs_docs`,
`photracs_tests_ui`, `photracs`; + `photracs_frontend` in E5a,
+ `photracs_docs` in F1), refusing with exit 2 when one is missing; logs,
counts and the frontend key in `photracs/.cache/` (counts seeded from the
old gate's file); `start <phase>` writes the start records as before.
`cyrodracs/tools/gate.sh` (`# side: framework`) is now the small framework
gate: `./mvnw verify` at the root with the schema to a scratch file and
the diff against `docs/reference/_generated/schema.graphqls`, library
`flutter test` (keyed like before; `full` always), docs `build` and
`check` (strict with `--strict` or `full`; it needs the app repos for the
docs check, accepted); counts in `cyrodracs/.cache/gate.counts` (skips may
not exceed the last green small gate), `start` refers to the full gate.
Texts: photracs `README.md`, cyrodracs `CLAUDE.md`, workspace `CLAUDE.md`
(gate commands). Docs: `dev/testing.md` "The gate" (two gates, full gate's
repo list, paths, new section "The small framework gate", commit order)
and `admin/setup.md` (gate command) re-read, updated, `dev/testing.md`
verified; the full gate in photracs is not yet a covered file (guidemeta
knows the photracs repo from E4). Checks: small gate `full --strict`
green (framework 66, flutter 101); `photracs/tools/gate.sh full --strict`
(from `/tmp`): backend 461, flutter 101, importer 38, UI 174, all 0 failed,
0 skipped; docs 0 STALE. Dev DB and snapshot sha256 unchanged.

**E4 — Done 2026-12-19.** The switch: cyrodracs holds only the framework.
Start record E4 (cyrodracs `56f1210`, cyrodracs_frontend `e326686`,
cyrodracs_docs `637d338`, photracs_tests_ui `39dc48b`, photracs `8b224af`,
all clean). `git clean -ndX photracs` in cyrodracs listed only caches
(`.cache/`, `target/`, `backend.log`, `__pycache__/`); `git rm -r photracs/`
committed alone (`529efdc`, "app moved to photracs 8b224af"), then the
leftover folder deleted. Framework texts (`4884962`): `CLAUDE.md`
(framework only, app in `../photracs`), pom comments, `FrameworkBoundaryTest`
and `SchemaSnapshotTest` wording ("the photracs repo"; the folder check
stays), the migration runner's comments name the application's wrapper.
photracs `README.md` status (`945d492`). Docs tools: `codefacts`
(`APP_JAVA`, `APP_PROPERTIES` under `photracs/`), `guidemeta.REPOS`
+ `photracs`, `check_refs` `CODE_DIRS` + `cyrodracs/tools`, `photracs/src`,
`photracs/tools` with `CODE_EXCLUDE` for `tools/importer/exports` and
`tools/migrations` (review-ef2 I4; `photracs_frontend/lib` comes in E5b),
`check_drift` `SOURCES` (`cyrodracs` and `photracs` one root each) and
`--moved` across repos by `CROSS_MOVES` (`cyrodracs:photracs/…` →
`photracs:…`; equal content re-stamps the new repo's HEAD, changed content
gets its first commit and a re-read), 5 new tests, fixtures on the new
roots (`build.sh test` 25 green); docs `CLAUDE.md`, `README.md`. `moved`
on all 40 pages: 4 pure (`admin/howtos`, `dev/architecture`,
`dev/workflows/app-start`, `intro/overview`), 4 re-read for behaviour
(`admin/setup`, `dev/framework-vs-app` — the ensure-framework key sentence
corrected —, `dev/howtos`, `dev/testing`, which now also covers
`photracs:tools/gate.sh`) and verified; their `cyrodracs/photracs` path
prose is E6's (review-ef2 M11). No `cyrodracs/photracs` left in code
(only the backup pointer's fallback and photracs README history).
Checks: cyrodracs `./mvnw verify` alone 66 tests green;
`cyrodracs_db/backup.sh` (pointer) backed up both dev DBs (dump equal);
docs build, `check --strict` 0 STALE; small gate `full --strict` green
(framework 66, flutter 101); `photracs/tools/gate.sh full --strict` (from
`/tmp`): backend 461, flutter 101, importer 38, UI 174, all 0 failed,
0 skipped. Dev DB and snapshot sha256 unchanged.

**E5a — Done 2026-12-19.** Frontend split, build side. Start record E5a
(cyrodracs `4884962`, cyrodracs_frontend `e326686`, cyrodracs_docs
`f2c624b`, photracs_tests_ui `39dc48b`, photracs `945d492`, all clean).
The planner's leftover trial entries `~/.pub-cache/git/cyrodracs_frontend-aa7e4fa…`
and `~/.pub-cache/git/cache/cyrodracs_frontend-76438f…` deleted (review-ef2
M14). Library `cyrodracs_frontend` (`18c5cff`): `lib/main.dart` became
`lib/cyrodracs_app.dart` with `runCyrodracsApp({required String
fallbackName})` (E2E semantics inside) and `CyrodracsApp(fallbackName)`;
`HomePage` takes the fallback name (the backend's `appInfo` name still
wins, QF2); public entry `lib/cyrodracs_frontend.dart`; `version: 0.1.0`
with a library description; `web/` and `start-frontend.sh` removed;
`test/boundary_test.dart` also fails on a `main()` in `lib/` (flutter 102);
README, CLAUDE.md. New local repo `photracs_frontend` (`13f2b2b`, the
phase refuses an existing folder): `pubspec.yaml` with the git dependency
`ref: v0.1.0`, `.gitignore` with `pubspec_overrides.yaml` and
`pubspec.lock`, `.metadata` and `analysis_options.yaml` from the library,
`lib/main.dart` = `runCyrodracsApp(fallbackName: 'photracs')` (EN),
`web/` from the library at `e326686` with title,
`apple-mobile-web-app-title` and manifest `name`/`short_name`/`description`
photracs (icons unchanged), `start-frontend.sh` (`# side: app`), smoke test
(fallback name photracs without a backend, 1 passed, `flutter analyze`
clean), README with History, CLAUDE.md, and `tools/prepare-build.sh`
(`# side: app`): writes the override only if it is missing and
`../cyrodracs_frontend` exists (and says so), copies the library HEAD's
`pubspec.lock` (shared packages 70 of 70 equal after `pub get`), runs
`pub get`; one helper for `start-frontend.sh`, `dev-app.sh` and `run.sh`
instead of three copies (small deviation from plan-ef section 5, same
rule). photracs (`0d1cc47`): gate repo list + `photracs_frontend` (6);
`dev-app.sh` builds the web app in `photracs_frontend` with one web key over
app, library, the override's content and the defines;
`FrontendOperationsTest` reads both `lib/` folders (33 documents, all in the
library). photracs_tests_ui (`d96fb83`): `run.sh` the same as dev-app.sh,
summary names web app and library commits; README. Key trial on scratch
clones: a library-only edit and a changed override each change the web
key of `dev-app.sh` and `run.sh`; without library and override
`prepare-build.sh` falls back to the tag (fails until P pushes it; trial
with a scratch `PUB_CACHE`). Docs tools: `guidemeta.REPOS` + `photracs_frontend`
already now (planned for E5b), because the moved files are covered in this
phase. Docs: `dev/workflows/app-start.md` (step 5 with `runCyrodracsApp`
and {cls}`CyrodracsApp`, fallback name, the diagram's frontend start with
the app's `main` and the library), `dev/testing.md` (frontend layer, gate
repo list, `run.sh` web build, contract tests), `admin/setup.md` (parts,
dev-app web build and override, `start-frontend.sh`, fallback name),
`dev/architecture.md` (frontend infrastructure tier), `dev/howtos.md`
re-read, updated and verified; `config-editor`, `glossary`, `overview`
re-read (unchanged) and verified. Screenshots parley `work/shots/E5a/`:
dev app 8383 with the app bar photracs, and with GraphQL blocked the
fallback photracs; `document.title` photracs at load and after the start.
Dev app stopped again. Checks: library `flutter test` 102 and app `flutter test` 1 passed;
`photracs/tools/gate.sh full --strict` (from `/tmp`): backend 461, flutter
102, importer 38, UI 174, all 0 failed, 0 skipped; docs 0 STALE (first run:
UI 173 + 1 timeout in `WalkThroughTest.gridRowAddAndDelete[4_companyForm.cameraRoles]`,
the form did not open within 15 s, unrelated to the start-up change; the
rerun was green). Then, as the last library step, the annotated local tag
`v0.1.0` on `18c5cff` (not pushed; phase P); `git diff --quiet v0.1.0 HEAD
-- lib pubspec.yaml pubspec.lock` holds. Dev DB and snapshot sha256
unchanged.

**E5b — Done 2026-12-19.** Frontend checks and the release how-to. Start
record E5b (cyrodracs `4884962`, cyrodracs_frontend `18c5cff`,
cyrodracs_docs `4c07869`, photracs_tests_ui `d96fb83`, photracs `0d1cc47`,
photracs_frontend `13f2b2b`, all clean). photracs (`44555e9`),
`tools/gate.sh` step 3: `flutter test` in the library (suite `flutter`) and,
after `prepare-build.sh`, in the app (new suite `webapp`, also in the start
records), keyed on library, app, the override's content and the commit of
the release tag (plan-ef M6); then the frontend version rule (plan-ef
section 5, checks 1–6): override and app lock not tracked; the `ref` is a
local library tag `vX.Y.Z` whose `version:` is `X.Y.Z`; **release check**
of the app's working tree (`git ls-files -co --exclude-standard`, review-ef2
M5) with the tag's lock, the git URL rewritten to `file://` of the local
library, `pub get --offline`, `flutter analyze`, `flutter test`; shared
package versions equal the tag's lock (70 shared, 0 differ); library `lib/`,
`pubspec.yaml`, `pubspec.lock` ahead of the tag a note, a failure with an
explicit `--strict`; once `photracs_frontend` has a remote (not a local
path) `origin/main`, its tag must exist on the library's remote
(`git ls-remote`), before that a note. Small deviation: the release check
uses its own pub cache in the run's log folder (`hosted` linked read-only
from `~/.pub-cache`, `hosted-hashes` copied), so the `file://` clone of the
library never lands in `~/.pub-cache` (review-ef2 M14) and it still runs
offline; trial: `~/.pub-cache` unchanged. **Negative trial** on scratch
clones of both frontends with a scratch `PUB_CACHE` (the 67 hosted packages
of the tag's lock copied): an API committed to the library after the tag and
used by the app: the app's tests on the override stayed green, the release
check failed (`releaseTrialApi` "isn't defined"), the library-ahead check
was a note and red with `--strict`; after releasing `v0.2.0` in the clones
(how-to steps 2–5) all green again. Docs tools: `check_refs` `CODE_DIRS` +
`photracs_frontend/lib` (`guidemeta` already in E5a). Docs:
`dev/framework-vs-app.md` (step 7 "A thin web app" with the release tag and
the override, "No screens of its own", web app row), `dev/howtos.md` (new
"Release a framework frontend version"), `dev/testing.md` (gate step 3 with
the version rule, `--strict`), re-read and verified. Library still equal to
the tag `v0.1.0` (`git diff --quiet v0.1.0 HEAD -- lib pubspec.yaml
pubspec.lock`). Checks: docs build, `check --strict` 0 STALE, `build.sh test` 25; `photracs/tools/gate.sh full --strict` (from `/tmp`): backend 461, flutter 102, webapp 1, importer 38, UI 174, all 0 failed, 0 skipped; release check green, tag on GitHub not checked (not pushed). Dev DB and snapshot sha256 unchanged.

**E6 — Done 2026-12-19.** Guides and workspace texts after the split.
Start record E6 (cyrodracs `4884962`, cyrodracs_frontend `18c5cff`,
cyrodracs_docs `69acf24`, photracs_tests_ui `d96fb83`, photracs `44555e9`,
photracs_frontend `13f2b2b`, all clean); `check` at the start: 0 STALE, so
no page needed a re-read for code changes. Path prose (plan-ef section 4.6):
every `cyrodracs/photracs/…` in the guides became `photracs/…`
(`admin/setup.md`, `admin/howtos.md`, `dev/howtos.md` incl. `../mvnw` →
`./mvnw` in photracs, `dev/testing.md` incl. the old-copy sentence, the
commit order with both new repos and the `build.sh moved` sentence with
`CROSS_MOVES`, `dev/framework-vs-app.md` with the seven repos,
`dev/architecture.md`, `dev/workflows/app-start.md`); specs keep their old
paths as history (OR). `admin/setup.md`: the parts table with framework and
application backend and both docs repos; "Setting up from scratch" clones
seven repos (the three new ones exist on GitHub only after P, `photracs_docs`
from F1), `cyrodracs_db/` as before, and the override file
`photracs_frontend/pubspec_overrides.yaml` (written by `prepare-build.sh`).
photracs (`4a56e6e`): new `CLAUDE.md`; README names all sibling repos.
Workspace `CLAUDE.md` (not a repo): repo table with seven repos, DB, backup
and running paths on `photracs/`, both gates, frontend tests and releases;
`cyrodracs_docs/CLAUDE.md` names the web app. Memory notes (copied first to
`photracs/.cache/memory-before-E6/`): `project_structure`, `dev_app`,
`separation_decisions`, `open_todos`, `lens_model_update_state`,
`lens_research_owner`, `MEMORY.md`; history notes and the spec location
unchanged (F3). Checks: docs build, `check --strict` 0 STALE, `build.sh test`
25; `photracs/tools/gate.sh full --strict` (from `/tmp`): backend 461,
flutter 102, webapp 1, importer 38, UI 174, all 0 failed, 0 skipped;
release check green. Dev DB and snapshot sha256 unchanged.

**F1 — Done 2026-12-19.** New local repo `photracs_docs` (`2f2a450`, not
pushed; P creates it on GitHub). Start record F1 (cyrodracs `4884962`,
cyrodracs_frontend `18c5cff`, cyrodracs_docs `33efca5`, photracs_tests_ui
`d96fb83`, photracs `4a56e6e`, photracs_frontend `13f2b2b`, all clean).
One tool set (plan-ef section 6): `docs/conf.py` finds the workspace
(`$CYRODRACS_WORKSPACE`, else up to `cyrodracs_db/`; its own small copy of
the rule, since it must find `cyrodracs_docs/docs/_ext` before it can import
`codefacts`), loads the same extensions and the sibling's `_static`
(notation, diagram zoom); PlantUML uses the sibling's jar with
`-Dplantuml.include.path=cyrodracs_docs/docs/diagrams`, so `!include
style.iuml` works in this site (trial on a scratch copy: without the include
path "cannot include style.iuml", with it the shared style; a {cls} of the
framework got its tooltip). `build.sh` (`# side: app`) `setup` (runs the
sibling's setup) `build|serve|clean` on the sibling's `.venv`, serve on 8001;
it exits 2 when `cyrodracs_docs` is missing. Start page, area page
`configuration-model` (empty until F3), `.gitignore`, README with History,
`CLAUDE.md`. `check` for this site comes with F2. photracs (`ddecafd`): the
full gate's explicit repo list has seven repos (+ `photracs_docs`, added
after the repo existed) and step 10 builds both sites. Docs: `dev/testing.md`
(seven repos, step 10, start record, commit order), `admin/setup.md` (build
the app docs, port 8001), `dev/howtos.md` (workspace locator table);
`dev/testing.md`, `dev/howtos.md`, `dev/framework-vs-app.md` re-read for the
gate change and verified. Workspace `CLAUDE.md`: repo table and docs line.
Checks: `photracs_docs/build.sh build` green; docs build, `check --strict`
0 STALE; `photracs/tools/gate.sh full --strict` (from `/tmp`): backend 461,
flutter 102, webapp 1, importer 38, UI 174, all 0 failed, 0 skipped; release
check green; both docs builds green. Dev DB and snapshot sha256 unchanged.

**F2 — Done 2026-12-19.** One spec index over both docs sites. Start record
F2 (cyrodracs `4884962`, cyrodracs_frontend `18c5cff`, cyrodracs_docs
`24883d1`, photracs_tests_ui `d96fb83`, photracs `ddecafd`, photracs_frontend
`13f2b2b`, photracs_docs `2f2a450`, all clean). `specids.index_specs` takes
the sites (`SpecSite`: name, spec folder); the index records the site of each
spec, and a spec file name or a prefix on both sites is a problem naming the
other site ("prefix F of F7 already belongs to … (cyrodracs_docs)");
a missing spec folder is a problem, never skipped. Sphinx (`specrefs`):
`specrefs_sibling` in both `conf.py` names the other site; its specs are
indexed from their sources at `builder-inited`, merged with this site's IDs
at `env-check-consistency` (clashes are warnings, so `-W` fails), and a
reference to them keeps its text and links to the sibling's
`docs/_build/html` (relative path) or, under `build.sh serve`
(`CYRODRACS_DOCS_SERVE=1`), to its serve URL (:8000 / :8001); a missing
sibling stops the build. `{spec-index}` (`specstatus`) stays per site and
ends with a pointer line to the other site's specs (of the same area);
photracs_docs' start page got its `{spec-index}`. `tools/check_refs.py`:
one index over `cyrodracs_docs/docs/specs` and `photracs_docs/docs/specs`,
checks the specs of both, scans `.py` and `.sh` too, adds
`photracs/dev-app.sh`, `photracs_frontend/{test,tools,start-frontend.sh}`
and `photracs_tests_ui/run.sh`; never scanned: every
`src/main/resources/db/migrations*/` folder (6 refs in immutable scripts,
A0047, A0065, A0066, V0067; the 13 `.sql` there were scanned before and are
no longer), the importer exports and `photracs/tools/migrations/`, plus
cache folders. photracs (`ff6c422`): the two tool files fixed (`lens_import.py:10`: the
usage line names `<file>` instead of a Markdown file name;
`test_import.py:771`: the review file is `pilot_review.md`). photracs_docs (`0951bd5`): `build.sh check` runs the sibling's
check_refs (drift per site comes with the site's first guide page).
New tests `tools/test_spec_sites.py` (16): union index, prefix clash and
same file name across sites, missing sibling in check and build,
cross-site links (built folder and serve URL, unknown section), `.py`/`.sh`
reported, migration scripts, export YAML and lens sources never reported.
Docs: README (two sites, scanned code), `CLAUDE.md` of both docs repos,
`dev/testing.md` (failing loudly, gate step 10), `admin/setup.md` (build
both sites). Checks: `build.sh test` 41 passed (16 new); check_refs OK, 19 specs
(cyrodracs_docs 19, photracs_docs 0 until F3), 560 IDs, 458 code files
(446 before); both sites build; docs `check --strict` 0 STALE;
`photracs/tools/gate.sh full --strict` (from `/tmp`): backend 461, flutter
102, webapp 1, importer 38, UI 174, all 0 failed, 0 skipped; release check
green. Dev DB and snapshot sha256 unchanged.

**F3 — Done 2026-12-19.** The application's specs moved to `photracs_docs`
(EF = A; file names and IDs unchanged). Start record F3 (cyrodracs
`4884962`, cyrodracs_frontend `18c5cff`, cyrodracs_docs `04d2a34`,
photracs_tests_ui `d96fb83`, photracs `ff6c422`, photracs_frontend
`13f2b2b`, photracs_docs `0951bd5`, all clean). Copy, then delete:
photracs_docs (`8033e02`) took `lenses.md`, `domainEntities.md` and
`docs/diagrams/domain-entities.puml` from cyrodracs_docs `04d2a34`
(`lenses.md` and the diagram byte-identical, blob ids equal;
`domainEntities.md` plus one block that shows the diagram, since the
architecture page no longer includes it), its area page
`configuration-model` lists both; this commit deletes them here, names that
SHA and drops them from this site's area page. The diagram is drawn on the
photracs site with the sibling's `style.iuml` (include path of F1).
References keep their text and link across (F2): `dataForms.md` →
`lenses.md` L17.7 and `lenses.md` → `gridElement.md` G9.8.1 resolve to the
other site's built HTML; `InjectionContext.java:30` (`lenses.md` L18.33)
and the app code resolve in `check`. Small surprise fixed inside the phase:
photracs_docs has its `{spec-index}` on the start page, a guide page, so the
IDs in the moved specs' `status_note` were reported as "spec ID in a guide
page" and failed the `-W` build; `specrefs` now treats the generated spec
index and shipped list (classes `spec-index`, `spec-shipped`) as spec text,
so those IDs link; new test in `tools/test_spec_sites.py`. Guides:
`dev/architecture.md` links `domainEntities.md` instead of including the
diagram, `dev/framework-vs-app.md` (place 4) and `dev/howtos.md` ("Update
the docs") name `photracs_docs/docs/diagrams/domain-entities.puml`; no
covered code changed, so no page went STALE. Prefix registry (`README.md`,
`CLAUDE.md`: D and L are the application's), diagrams and spec location in
`CLAUDE.md`; cyrodracs (`d23b010`): `SPECS.md` (pointer to photracs_docs,
rows `domainEntities.md` and `lenses.md`), `CLAUDE.md`; photracs
(`cf768c1`): `CLAUDE.md` names both spec folders (not in the plan's list, same
intent); workspace `CLAUDE.md` and memory (copy first in
`photracs/.cache/memory-before-F3/`). Checks: `build.sh test` 42 passed;
check_refs OK, 19 specs (cyrodracs_docs 17, photracs_docs 2), 560 IDs, 458
code files; both sites build; docs `check --strict` 0 STALE;
`photracs/tools/gate.sh full --strict` (from `/tmp`, before the commits): backend 461, flutter 102, webapp 1, importer 38, UI 174, all 0 failed, 0 skipped; release check green; both docs builds and `check --strict` green. Dev DB and snapshot sha256 unchanged.

**F4 — Done 2026-12-19.** The last phase of E/F: the photracs guide page and
the fresh-clone proof. Start record F4 (cyrodracs `d23b010`,
cyrodracs_frontend `18c5cff`, cyrodracs_docs `5d9f1f2`, photracs_tests_ui
`d96fb83`, photracs `cf768c1`, photracs_frontend `13f2b2b`, photracs_docs
`8033e02`, all clean). photracs_docs got its first guide page
`docs/running.md`, "Running photracs" (EF = A): `dev-app.sh`, the frontend
version rule (tag ref, override, derived lock, release), the gate and
`run.sh`, migrations, `config-diff.sh`, backups, the lens importer and the
docs site; it points to the framework guides for details (GE). Drift per
site (plan-ef section 6), so the page is checked like the framework's:
`tools/check_drift.py --site <docs folder>` checks another site's guide
pages (without this site's MISSING and HINT lists), `photracs_docs/build.sh
check [--strict]` runs it after check_refs and `build.sh verified PAGE`
stamps a page; 4 new tests in `tools/test_check_drift.py`. photracs
(`fae9db1`): the full gate's step 10 also runs `photracs_docs/build.sh check`
(strict in full). Guides: `dev/testing.md` step 10 updated;
`dev/framework-vs-app.md`, `dev/howtos.md` re-read (gate behaviour
unchanged for them) and verified with it. **Fresh-clone proof** in a
scratch workspace: local clones of all seven repos (tag `v0.1.0` came along,
on the library HEAD), a copy of `cyrodracs_db` (the two databases and the
pointer `backup.sh`, without the 1 GB of backups),
`CYRODRACS_WORKSPACE` and a scratch `PUB_CACHE`; the uncommitted docs edits
of this phase applied on top. `cyrodracs_docs/build.sh setup` (network),
`pubspec_overrides.yaml` written by hand before any script (kept unchanged
by `prepare-build.sh`); `cyrodracs ./mvnw verify` alone, `photracs`
`tools/ensure-framework.sh` + `./mvnw verify` (461 tests together, 0 failed;
1 skip = `SchemaSnapshotTest` without a snapshot path, as by hand), library
and app `flutter test`, the release check against the cloned library (app
working tree, `file://`, tag lock, offline: pub get, analyze, test green;
70 shared packages, 0 differ), library equal to the tag,
`photracs_tests_ui/run.sh` 174 passed, 0 failed; both docs sites `build`
and `check --strict`, `build.sh test` 46. No `dev-app.sh` and no bare
`java -jar` there; the framework jar was installed into `~/.m2` from the
clone (same commit `d23b010`). Checks: `build.sh test` 46 passed (4 new);
check_refs OK, 19 specs, 560 IDs, 458 code files; both sites build and
`check --strict` 0 STALE; `photracs/tools/gate.sh full --strict` (from
`/tmp`): backend 461, flutter 102, webapp 1, importer 38, UI 174, all 0
failed, 0 skipped; release check green; library equal to the tag. Dev DB,
bootstrap DB and snapshot sha256 unchanged. Next: publishing P, only on the
user's word.

**P — Done 2026-12-20.** Published on the user's word (Work tab Start):
library check (HEAD = tag `v0.1.0` = `18c5cff`); `cyrodracs_frontend` pushed
with the tag first; `photracs`, `photracs_frontend`, `photracs_docs` created
on GitHub as public repos (SSH remotes) and pushed; then `cyrodracs`,
`cyrodracs_docs`, `photracs_tests_ui`. All seven remotes equal the local
HEADs. Release check over GitHub green (fresh clone of the app, library from
GitHub at the tag, the tag's lock). `gate.sh full --strict` green after the
push (backend 461, flutter 102, webapp 1, importer 38, UI 174; check 6 "tag
exists on the app's remote" active). **Open finding (cause only):** a plain
`flutter pub get` in a fresh clone of `photracs_frontend` without
`tools/prepare-build.sh` resolves `image 4.11.0`, which calls
`ZLibDecoder.decodeLazy` missing in `archive 4.0.9` (an upstream package
mismatch); with the library's lock (`image 4.8.0`) the build is green. The
fix is the user's decision. **Fixed in DP1** (decision DP = A, below).

**DP1 — Done 2026-12-20.** Decision DP = A (question `dp.html`). `photracs_frontend/pubspec.lock`
is committed (no longer ignored), resolved against tag `v0.1.0`: library
from GitHub at `18c5cff`, all 70 shared packages at the tag lock's versions
(`image 4.8.0`). `tools/prepare-build.sh --restore` puts the committed lock
back after an override build (only a lock that records the library as a
path); `dev-app.sh`, `run.sh` and the gate call it after their builds,
before the web key is taken, `start-frontend.sh` on exit. New
`tools/update-lock.sh` regenerates the lock against the tag in
`pubspec.yaml` (offline, `file://` to the local library, seeded with the
tag's lock; it reproduces the committed lock byte for byte). Gate step 3c:
override not tracked, lock tracked and no override lock in the working
tree; the lock names the library from git with the pubspec's URL, `ref`
and the tag's commit; its versions equal the tag's lock; the release check
runs on the committed lock (`pub get --offline --enforce-lockfile`). Proof:
a clone of the local repo without a sibling library and with a new scratch
`PUB_CACHE`: plain `flutter pub get` + `flutter test` green (also
`flutter build web`); `git status` of `photracs_frontend` clean after
`dev-app.sh start`, `run.sh` and `start-frontend.sh`. Docs: how-to "Release
a framework frontend version" (step 4 regenerates and commits the lock),
`dev/testing.md`, `dev/framework-vs-app.md`, `admin/setup.md`,
`photracs_docs` page "Running photracs". Checks: `gate.sh full --strict` green
(backend 461, flutter 102, webapp 1, importer 38, UI 174, all 0 failed,
0 skipped; release check green); both docs sites `build` and
`check --strict`, 0 STALE. Dev DB and snapshot sha256 unchanged.

**VR1 — Done 2026-12-20.** Decisions VM = A, VN = A, VH = A (above).
Start record VR1. `cyrodracs/pom.xml` version `0.1.0` (= the library's
`pubspec.yaml`, VN); new `cyrodracs/jitpack.yml` (JDK `openjdk17`,
`./mvnw -B install -DskipTests`: JitPack's default is Java 8 and its own
Maven). `photracs/pom.xml` names `com.github.nidwe72:cyrodracs:v0.1.0`
(properties `cyrodracs.groupId`, `cyrodracs.version`; repository
`https://jitpack.io`). Coordinates per JitPack's docs (single module:
`com.github.User:Repo:Tag`); a sample JitPack pom showed the version
replaced by the tag; the groupId is confirmed by the first JitPack build
after the tag push (how-to step 6). Private switch: the git-ignored
`photracs/.mvn/maven.config` (Maven reads it on every build, also the IDE;
its `-D` user properties win over the pom's), written by
`tools/ensure-framework.sh` with `sciens` and the version of
`../cyrodracs/pom.xml`; the script reads that version instead of the fixed
`0.0.1-SNAPSHOT`. Gate step 3d: switch not tracked; pom version = pubspec
tag (VN); framework tag with pom version X.Y.Z (before the tag: working
tree, a note); framework `src/main`, `pom.xml`, `jitpack.yml` ahead of the
tag red with `--strict`; **backend release check** (full always, fast when
changed): the framework at the tag installed under the release coordinates
into a scratch Maven repo (`-Dmaven.repo.local`, `~/.m2` only read as
`-Dmaven.repo.local.tail`), the app's working tree without the switch
packaged offline there (main + test code, boot jar holds
`cyrodracs-v0.1.0.jar`); once the pushed app names a release: its tag on
the framework's remote, JitPack as a note. Proofs: a clone of `photracs`
alone (no switch, no sibling) packages offline on the release installed in
a scratch repo; without it the build fails on
`com.github.nidwe72:cyrodracs:jar:v0.1.0`; `dev-app.sh start` rebuilt the
backend through the switch (jar holds `cyrodracs-0.1.0.jar` from
`../cyrodracs`), left running. `~/.m2` got only the local install
`sciens/cyrodracs/0.1.0`. Docs: how-to "Release a framework version"
(`dev/howtos.md`: both repos tagged together, apps moved, lock via
`update-lock.sh`, full check, push order cyrodracs tag first, JitPack
warm-up, then the app repos), `dev/testing.md` (step 3d),
`dev/framework-vs-app.md`, `admin/setup.md`, the `photracs_docs` page "Running photracs"
("The framework version rule"); READMEs/CLAUDE.md of `photracs`,
`cyrodracs`, `photracs_frontend` (the History of `photracs` notes the
former `0.0.1-SNAPSHOT`). Checks: `gate.sh full --strict` green (backend
461, flutter 102, webapp 1, importer 38, UI 174, all 0 failed, 0 skipped;
both release checks green), both docs sites `build` and `check --strict`,
0 STALE; dev DB and snapshot sha256 unchanged. Tag `v0.1.0` in `cyrodracs`
created **locally only** as the last step; nothing pushed (release = push
of the tag, on the user's word; then JitPack's first build). Not changed:
the workspace `CLAUDE.md` (its build lines `cd photracs && ./mvnw verify`
now build on the release unless `tools/ensure-framework.sh` ran first).

**CS1 — Done 2026-12-20.** Decision CS = A (question `cs.html`, above).
Start record CS1. Docs only. The separation section of `specifications.md`
moved unchanged into this file (body byte-identical; the former heading is
quoted at the top, the front matter is new: area infrastructure, status
done); it is in the toctree of the area page `areas/infrastructure.md` and
so in both spec indexes. The section defines no heading IDs, so the ID
count stays 560; references to `specifications.md` in code and texts keep
working (the summary there links here). `specifications.md` keeps a short
summary (status, the final decisions as a list incl. DP, VM, VN, VH, CS,
what is open, a link) and roadmap item 6 points here (2,443 → about 950
lines). Developer Guide `dev/framework-vs-app.md`: new section "Repos,
versions and releases" with the diagram `docs/diagrams/framework-end-state.puml`
(release mode vs local mode, JitPack), the two private switches, what gets
tagged (only `cyrodracs` and `cyrodracs_frontend`, always the same tag),
links to the how-tos "Release a framework version" and "Release a
framework frontend version"; covers `cyrodracs/jitpack.yml` and
`cyrodracs_frontend/pubspec.yaml` added, page re-read and verified. The
parley separation tab stays open (only on the user's word). Checks: both
docs sites `build` and `check --strict` (20 specs, 560 IDs, 0 STALE),
`build.sh test` 46 passed, `photracs/tools/gate.sh fast` green; dev DB and
snapshot sha256 unchanged.

**DF1–DF4 — Done 2026-12-23** (decision QC = B of the demo topic: one
run after the push PD, then close). DF1: the workspace `CLAUDE.md` names
the ten repos, the demo, its ports and DBs and where tests run (the
proposal block of the demo topic, applied; not a repo). DF2 (QD = D):
new local repo `cyrodracs_demo_docs` (above, under the playground
backlog). DF3: the gate note "demo dump ledger", the demo's gap 16
closed, the test address `info@example.at`, a flaky `createdAt` check in
`SliceConfigurationTests` fixed; full gate green (framework 98, flutter
102, demo 244, demo-ui 40 + 7 skipped; photracs backend 227, webapp 1,
importer 38, ui 174). DF4 (docs only): this page restructured, result
first, then the open list, then this history (nothing removed; the
"Open after the playground" list moved up and updated: JitPack verified,
app tags decided QA = A, DF5 and the guide rewrite QB (DF4b) added);
`specifications.md` follows; the parley topic got the top block "The
demo: decisions and result", the older blocks are under "History". DF5
(push of DF1–DF4, `cyrodracs_demo_docs` on GitHub, close of the topic)
waits for the user's word.
