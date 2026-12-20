# Master Specification Index

Overview of all specification documents, their status, and the roadmap.

## Specification Documents

Generated from each spec's front matter (`status`, `topic`, `status_note`,
`shipped`); edit the spec, not this table. Allowed `status` values:
`planned`, `in-progress`, `partial`, `done`, `future`.

```{spec-index}
```

## Pending Items

### Recently shipped

Generated from the `shipped` dates in the specs' front matter.

```{spec-recently-shipped}
:limit: 5
```

### Order of the next tracks (agreed 2026-12-10, updated 2026-12-12)

1. Human-facing documentation (done 2026-12-10/11, below)
2. UI tests with Playwright for Java (`testing.md`): before the bug fixes,
   so every fix can bring a regression test (decided 2026-12-11; done
   2026-12-11)
3. Fix the bugs found while writing the guides: plan agreed 2026-12-12
   ("Bug fixes: plan" below, phases B0–B6, then the editability feature
   F1); each fix comes with a test on the layer where the bug shows and
   deletes its `{known-issue}` boxes (done 2026-12-12, including the
   findings from re-checking the guides)
4. Framework step "parent–child tables" (below; added 2026-12-13, found
   while planning the lenses): `filteredEntitySelect.md` F8, F9,
   `gridElement.md` G9, `viewIntegration.md` V5 (done 2026-12-14)
5. The Lenses feature (below; moved before the separation by the user
   on 2026-12-13): `lenses.md` (step 1 built and merged into `main` 2026-12-14)
   and its follow-up topic CW51A, the fixes of the user's app-test
   findings (below; done 2026-12-15)
6. Framework / application separation (below; decided 2026-12-14,
   final list of 17 phases for blocks A–D after review 7 on 2026-12-18;
   **blocks A–D done 2026-12-19**; the repo split E and the docs split F
   come now, before the playground (FS, 2026-12-19; plan approved PA,
   phases E0–E6, F1–F4, then publishing P on the user's word; **E0–E6,
   F1–F4 done 2026-12-19; published P 2026-12-20, all seven repos public**; follow-up DP1 2026-12-20: the app's lock committed, fresh clones build; VR1 2026-12-20: photracs names the released framework 0.1.0 via JitPack, one framework version, private switch); the playground is a later topic, not scheduled)
7. Lens model update (added 2026-12-15, after CW51A): the lens domain
   model aligned with the terms of the lens data-gathering project
   (family, line/series, variant, adapter systems, milestone and dating
   fields); see "Lens model update" below (L18 decided, not built;
   phase order decided in round 93, updated in round 106, run layout
   decided in round 108, L18.19, no phase started)

### ✅ Human-facing documentation: Developer Guide + Administrator Guide

- **Done** 2026-12-10 (phases G0–G9; all guide pages written, verified
  against cyrodracs fe6f63b / cyrodracs_frontend 47b1f96). Findings went
  into "Bugs found while writing the guides" below. Agreed 2026-12-10: The specs are design and task
  records; on top of them the docs site gets guides for people, written in
  the current state, self-contained and easy to read, in English:
  - *Introduction:* what the framework is (the camera app is one example
    application), big-picture diagram, glossary.
  - *Administrator Guide:* setup and operation (DB files, bootstrap DB,
    start/stop, backups), tutorial building an application from an empty
    AppConfig, how-tos, configuration reference.
  - *Developer Guide:* architecture, end-to-end workflows with sequence
    diagrams (frontend ↔ GraphQL ↔ backend ↔ DB), framework vs.
    application, how-tos, reference (GraphQL API generated).
- Keeping them current: generated reference parts, a drift check
  (`covers:` front matter vs. code changes), checked identifiers in
  diagrams, and the "done" rule in CLAUDE.md.

### ✅ Framework / application separation (blocks A–D done 2026-12-19; E/F done 2026-12-19; published 2026-12-20; backend releases VR1 2026-12-20)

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
  when a second app exists (playground topic).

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
  still run in every gate).
- **RU** (2026-12-18, round 29) — blocks A–D run as one chain in phase
  order. Each phase commits locally when all its checks are green (no
  push). Phases with something to look at (S0c, S4a, S2b, S4b2, S4c1,
  S4c2) get a screenshot check: the app is started headless, the
  screenshots are read and put in the phase report. The chain stops at
  the first red check or open question (that phase is undone, finished
  phases stay committed) or at 83 % of the week limit (user raised the
  week budget to 85 %, 2026-12-18).

**Open:**

- **Playground backlog** (PG, GE, FT; written in S4c2, its own topic, not
  specified yet). The playground is a small domain-free application of
  the framework's own, in the framework repo, so the framework can test
  itself without photracs. Its pieces:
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
  - *Testkit* (R5-R3): `photracs_tests_ui/testkit` (`cyrodracs.testkit`:
    `FlutterUi`, `EntityList`, `EntityForm`, `GraphQl`, …) is
    framework-generic but has no consumer in the framework repo until the
    playground has UI tests; decide then whether it moves to the framework
    or goes with the UI suite to photracs (S7b).
  - *Playground database built by a script* (old Q3): the playground's
    test database is created on each run from the framework's V scripts
    plus the playground's own scripts and configuration, instead of a
    versioned snapshot.
  - *The boundary from the photracs side* (FT): once the Spring tests are
    ported, a check in photracs that `photracs/src` holds no
    `sciens.cyrodracs` test package (so framework tests live only with the
    framework), and the gate runs the framework's Spring tests in the
    framework project; then "testing on its own" (SP1) holds in full.
  - *Afterwards* blocks E (repo split, S7) and F (docs split, S8) as
    planned in reviews 6–7, re-checked against the then current code.
    *Superseded by FS (2026-12-19):* E and F come before the playground;
    after the split the playground backlog applies to the `cyrodracs`
    and `photracs` repos.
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

### ✅ UI tests (Playwright for Java)

- **Done 2026-12-11** (`testing.md`): repo `photracs_tests_ui` with 17
  UI tests (smoke set) in about 40 s, test IDs from configuration codes
  via Flutter semantics, one command `run.sh` with a short summary, a
  committed DB snapshot as test data; Developer Guide page "Testing".
  Next: the bug fixes ("Bug fixes: plan" below).

### ✅ Framework step: parent–child tables (before the lenses)

**Done 2026-12-14.** Phases A0a, A0b, A1, T, B, V5, F8, G9a, G9b1, G9b2,
G9c1, G9c2, F9a, F9b and D (didactic rewrite of the concept page "Related
data", the administrator how-tos and the tutorial) are built. The UI test
for the searchable reference field (F9) moved to the lens phase P4 (the
lenses are the first selection list above the threshold). Below: the plan
as it was agreed.

Added 2026-12-13. Planning the lenses ("create a lens from its model")
showed that the most common form use case, "a table of the record's
children with a +", needs workarounds today. Specified, not implemented;
a rubber-duck review was started on 2026-12-13 (report:
`cyrodracs_docs/history/review-parent-child-2026-12-13.md` if it
finished).

- `filteredEntitySelect.md` F8: a locked reference field shows its value
  as text and loads no option list.
- `filteredEntitySelect.md` F9: one reference field that becomes
  searchable when there are many candidates (reuses the column-filter
  picker).
- `gridElement.md` G9: `parentReference` on a GRID states the parent–child
  link once; filter, "+" filling, entity and sort are derived; one job per
  building block (parentReference / provider / context binding).
- `viewIntegration.md` V5: switching off "+" on a list view.
- Afterwards: didactic rewrite of the concept page "Related data" and the
  administrator how-tos (`lenses.md` L7.2), so administrators take the
  shortest configuration.

**Discussed and decided 2026-12-14** (three rounds, see `gridElement.md`
G9.6, `filteredEntitySelect.md` F8.1, F9.1, `viewIntegration.md` V5.1).
Phases (approved as plan 2026-12-14, each started only on request): T
tests for today's behaviour → V5 → F8 → G9a helper → G9b parentReference →
G9c GRID dataFormRef/allowAdd → F9 → D docs rewrite → lenses.

**Revised after three reviews (2026-12-14; plan approved by the user after five reviews, round 19, F1):**
A0a one test database → A0b migration tooling → A1 `Editable` alignment
(16 rows + 3 type rows) → T → B delete fix (parallel to V5/F8) → V5 → F8 →
G9a → G9b1 backend → G9b2 frontend and database conversion → G9c1 new table
settings (AddAction still works) → G9c2 AddAction removed → F9a backend →
F9b frontend → D (splits: round 18, see below). Step lists per phase live in the Work
tab of the discussion tool (`parley/projects/cyrodracs/work/`). Reports:
`parley/projects/cyrodracs/framework/review-3.md`, `parley/projects/cyrodracs/lenses/review-lens-phases-2.md`.
Decided by the user (discussion "Framework changes", round 14):

- The four old seeder tests are deleted in T (not kept as read-only checks).
- One test database: the backend tests use the UI-test snapshot;
  `cyrodracs_db/test/appConfig.db` retires (in A0). Migrations then go to
  dev and the snapshot only.
- The three unused hard-coded delete commands (`deleteCamera`,
  `deleteCameraProducer`, `deleteCameraLensMount`) are removed in B.
- From A1 on, the seeder only makes sure the setting kinds exist; every
  change of stored data is a migration script; the one-time `Editable`
  step leaves the seeder.

**Fourth review (2026-12-14, report `parley/projects/cyrodracs/framework/review-4.md`):**
every step checked against the code; the phase order is unchanged, about 40
steps were corrected, merged or added (retiring the test DB moves to the
start of A0; missing test and guide-page updates added). Decided by the
user (round 16):

- F9 is tested on an unbound test form with a select over all cameras
  (no app form has a camera select).
- The backend tests find the snapshot relative to the workspace
  (`../photracs_tests_ui/snapshot/photracs.db`), like `test-config.sql`.
- `cyrodracs_db/test/` is backed up once and then deleted.

**Fifth review (2026-12-14, report `parley/projects/cyrodracs/framework/review-5.md`):**
the step lists read as a whole. Fixed in the lists: X6 wording in A0a (the
test session decides the database, the properties file has no DB lines),
idempotent type inserts, `Editable` rows for new test elements, sharper
"done when" lines; the rules shared by all phases (scripts `V<4 digits>`,
never reused; find rows by code; `WHERE NOT EXISTS`; apply to dev and
snapshot) go into the migration how-to of A0b. Decided by the user
(round 18): A0 split into A0a/A0b (Y1); F9 drops the "save check" (the
test form cannot save; F9 does not change saving) (Y2); G9c split into
G9c1/G9c2 (Y3). F9 is split the same way into F9a/F9b (backend /
frontend).

**Progress (2026-12-14):** A0a done (one test database: backend tests on
the UI snapshot, `cyrodracs_db/test/` retired), A0b done (numbered
migrations `V<nnnn>__*.sql|.py`, `tools/apply-migrations.sh`, ledger
`db_migration`, `MigrationsAppliedTest`, startup check,
`tools/config-diff.sh`; how-to in `dev/howtos.md`), A1 done (`V0001`
Editable alignment: dev and snapshot without drift; the seeder only
ensures types, `SeederTypesMatchSnapshotTest`). Backend 159 tests, UI 22
tests green. T done (old seeder tests deleted; `PendingChildrenSaveTest`,
UI `ParentChildTest`; testkit `FormGrid.add`, `rowCount`,
`EntityForm.keepAsPending`): backend 158, UI 24 green. B done (delete bug: `ReferenceGuard` on list and
GRID delete, `deleteDependents` and the three camera delete mutations
removed; `DeleteGuardTest`, UI `DeleteRefusedTest`): backend 162, UI 26
green. Next: V5.

**Session note (user, 2026-12-13):** a thorough discussion of these
framework topics before anything is implemented. The user's summary: no
fundamental mistake was made; the architecture evolved the usual way and
now needs more use cases and refinement; nothing has been released to
production.

### ✅ Lenses (Objektive), step 1

- **Built 2026-12-14** (phases L0–L5, merged into `main`; migrations
  V0007–V0014; spec `lenses.md`, notes in L5.7 and L17): views `lenses`
  (11,311 lenses), `lensModels` (7,789) and `companies` (325), first in
  the view tree; companies with roles (Party/Role) and name history,
  `CameraLensModel` + `CameraLens` (one per mount), `CameraLensMount`
  with a kind; camera producers read name and years from their company.
  No new framework concepts. Open points (enum selects, Boolean cells,
  semantics click, Fuji data): `lenses.md` L8.

### ✅ CW51A: fixes of the app-test findings (done 2026-12-15)

- **Built 2026-12-15** in phases W0–W10 (parley topic `cw51a`; migrations
  V0015–V0021, applied to the dev DB and the test snapshot). Four
  framework concepts: validity rules per form element (FC1,
  `validity.md`), enum-bound `SELECT` / `RADIO_GROUP` offer the enum's
  constants (FC2, `dataForms.md`), element type `YEAR_PICKER` (FC3,
  `dataForms.md`, `appConfig.md`), yes/no cells as ✓ or empty (FC4,
  `gridElement.md` G1.6.11). Also: filter focus and column widths kept
  across refetches (G1.6.10) and a walk-through UI test of every view,
  form and form table (`testing.md` T10).
- Application side (`lenses.md` L17.6–L17.9): lens enum fields as
  dropdowns, year fields as year pickers with validity rules, lens model
  focal kind with focal/aperture numbers, note and elements/groups, the
  Camera Role form with role years, dev test rows removed.
- Decided after the build: the comment field of the mount assignment stays
  (W9F A, 2026-12-16). Still open: the later topics below.

### 🔜 Form layout (CW51A subtopic, not started)

- From the approved CW51A mock-ups (phase W8): what they show and today's
  forms cannot do, for all forms of the app. Each item is a new framework
  setting (outside FC1–FC4); proposals with mock-ups first (parley page
  `cw51a`, block "form-layout").
  - **Labels per element**: readable field labels ("Focal from (mm)"
    instead of `focalFrom`), also in validity messages ("Must not be
    before foundedYear.").
  - **Several fields per row**: from/to pairs, elements / groups / design.
    The frontend can already lay out rows (`breakBefore`, `cols` on its
    `DataFormElement`); no configuration type feeds them yet.
  - **Radio groups inline** with readable option labels ("unifocal"
    instead of `UNIFOCAL`; same for `SELECT`; see readable enum labels
    below).
  - **Text area height**: `TEXTAREA` always has 3 rows; the lens model
    note wants 2.
  - **Lists**: number cells right-aligned; column widths so that headings
    are not cut off.

### 🔜 Later form topics (roadmap candidates from CW51A, not scheduled)

- **Front-end checks per element** (CW51A question K7): configurable
  checks that run in the browser without a server call (e.g. an e-mail
  format, a year picker's own limits). Fast, but weaker than the server's
  validity rules (`validity.md`): the browser can be bypassed and cannot
  see the database. The e-mail format message waits for this topic.
- **Readable enum labels** (K4; CW51A shows the raw constants,
  K4 A): a text per enum value ("Zoom" for `VARIOFOCAL`, German labels)
  in dropdowns, radio groups and list cells.
- **Internationalization (i18n)**: translated texts for validity messages
  (plain text today), enum labels and the other texts of forms and
  lists.
- **ValueExpression** (`valueExpression.md`): fields the application fills
  in from other fields (e.g. a lens model's short text "24–70 mm f/2.8"),
  submitted, saved and checked like any field but never typed. CW51A
  keeps room for it (VE2.1, VE2.3, VE2.4).

### 🔜 Lens model update (after CW51A)

- **Added 2026-12-15** (from the CW51A discussion of lens "series"). The
  lens data-gathering project uses the levels mount system → group →
  line (system or series) → family → model → variant. Our model
  (`lenses.md` L3) has model, lens per mount, mount and milestone, but no
  family, line, variant or adapter system, and treats T2 as a mount.
- Proposed additions, not decided: `LensFamily`, `LensLine` (kind SYSTEM
  or SERIES), `LensVariant` (coupling, finish, edition, renaming),
  `AdapterSystem`, and on the model milestone note / check date, dating
  reason, family start. First step: check which of these the gathering
  project already holds as data.
- CW51A keeps only the focal kind value `RANGE` (one model entry for one
  design in several focal lengths, the large-format case).
- Discussion: parley topic `lens-model-update`.
- **Status: L18 decided, not built** (2026-12-17, round 108; phase
  plan and order decided, L18.19: R0, R1, P1, then A0–A4b with scripts
  V0022–V0037, about 29–30 h, in Runs 1–5 after the touch point T0;
  track B after the export, from the importer B0, in B-Runs 1–4; no
  phase started). The decided
  model is in `lenses.md` L18: a version level between model and lens,
  focal and aperture on the lens, one certainty list and year ranges,
  mount kinds cleaned up, one shared Fixed mount with camera links,
  shutters, brands and builders, constructions and patents, lens facts,
  collection items. The proposals above were replaced by it (lines with
  kind and group instead of family/line, versions and dated notes
  instead of variants). Rounds 72–75 answered most open points
  (application area on the lens, keys and value lists for the export,
  year ranges now; L18.23). Rounds 76–77 decided serial tables per
  company, order codes and filters as lists, the aperture field names,
  the small mount kinds, the source line kinds, collection items,
  source kinds and one rule for producer, brand and builder; the camera
  side goes to a later cameras topic (L18.24). Rounds 79–86, after a
  UI review, decided how the model enters the screens (menu groups,
  flat version tables in A3a, certainty as its own form element,
  nothing hidden in the mount drop-down; L18.25), the application area
  as part of the lens key instead of merging lenses (UA), and "not
  doubtful" → SURE (L18.26); the framework features the UI needs are
  collected in the parley topic "CW51B: improvements". Rounds 87–88
  decided that each area of the export is imported once, after which
  photracs is the master and everything is editable (UR; export files
  kept as snapshots in git), that model-wide source values fill the
  version only when there is one (UF), and that the lens phases run
  with today's forms, with form layout and computed fields later (UO;
  also UE, UL, UK; L18.27). Still open: NX,
  Q2 and the rest of RF11 (L18.20). Rounds 90–93, after an
  implementation review, decided the phase order (IO), the small mount
  kinds without a kind until the export (IK), UNKNOWN for all 666
  Unknown-mount lenses (IU), the clean-up phase R0 (IR), an 8th menu
  group Cameras (IC), lenses edited in the version form after A3c (IL)
  and the smaller recommendations (IB; L18.28). Rounds 97–99, after
  reviews 7 and 8 and a third data-readiness review, decided the
  enlarger area rule (EA), no kind for Mamiya C (MCK), deleting
  X-Mount (XM), an optional version name with a computed label (VN),
  empty version years in A3a (VY), required certainty and area (ND2),
  dropping the model's focal text (FT), stopping the dev backend in
  every phase (BK), the Unknown mount key `mount:unknown` (XU) and the
  export keys and format (XP, XI, XF); A3c is split into A3c-1 and
  A3c-2 (L18.29). Rounds 100–106, after the final reviews 9 and 10
  and a fourth data-readiness review, decided English model summary
  and description (DS, DS2), merging models that are really versions
  or linking them as SUCCESSOR (MV), the dating field names (MDT), a
  company "unknown" for the unknown shutter (USP), a version note
  (VNO), the pilot as a test import (PL), moving the X-Mount tests in
  P1 (XT) and no "+" on the lens list after A3c-2 (VS) (L18.30).
  Round 108, after review 11, decided the run layout (T0, Runs 1–5,
  B-Runs 1–4), that Start is the commit word for a run's phases (CO),
  the shutter phases at the end of Run 5 (AP), dropping the line-kind
  rule (LKD), the mount kind NOT NULL after B2 (MKN), `ItemPrice` as a
  later topic (IP) and the source notes in the export (LN) (L18.31).
  Lens phases before the separation.

### ✅ Fixed (framework phase B, 2026-12-14): delete removes referencing rows one level deep

Added 2026-12-13 (user: high priority; found in the lenses review,
`lenses.md` L11 D2). Deleting a row through a list view
(`ViewDataService.deleteDependents`, called from the generic delete
endpoint, `viewIntegration.md` V2.3) bulk-deletes every row that points to
it directly, without asking and without going further:

- Today: deleting a producer silently deletes its cameras and mounts; rows
  that point to those (mount mappings) are left pointing at deleted rows.
- With the lenses: deleting the mount "Barrel" would delete all its
  lenses; deleting a company would leave cameras and models pointing at
  deleted roles.
- Every `ENTITY_LIST` shows a delete action; no configuration switches it
  off. Exceptions inside the bulk delete are swallowed (`catch (Exception
  ignored)`).

Direction agreed in principle: refuse to delete a row that other rows
still reference, and say which ones. To be understood and decided like the
other bugs (cause, exact code places, then the user decides the fix).

**Cause (framework phase B, 2026-12-14).** The SQLite tables have no
foreign keys (`camera`, `camera_lens_mount`,
`camera_lens_mount_2_camera_producer` are created by Hibernate without
`REFERENCES`), so the database refuses nothing; every guard has to be in
the code. Five GraphQL mutations delete data rows
(`DataMutationController`, SDL `GraphQLSchemaConfig:125-129`):

| Mutation | Code | Used by the frontend | What it leaves behind |
|---|---|---|---|
| `deleteViewEntity` | `ViewDataService.delete:118` → `deleteDependents:145` | list delete (`app_view.dart:693`) | bulk-deletes every row pointing at the row, one level, no question; rows pointing at *those* stay, pointing at nothing; errors in the bulk delete swallowed (`catch (Exception ignored)`, `:156`). Example (snapshot): deleting producer ZeissIkon deletes mount M42, which 5 mappings of other producers use; these 5 and the 2 Chinon cameras using one of them are left broken. |
| `deleteGridEntity` | `GridDataService.deleteGridEntity:140` | GRID row delete (`app_view.dart:1128`, message `grid.deleteError`) | no check at all: deleting the M42/Chinon mapping leaves 2 cameras pointing at it |
| `deleteCamera` | `DataMutationController:76`, `cameraRepo.deleteById` | no | nothing references a camera today: harmless, but no guard |
| `deleteCameraProducer` | `DataMutationController:79` | no | Nikon: 351 cameras, its mount and mappings left pointing at nothing |
| `deleteCameraLensMount` | `DataMutationController:82` | no | M42: 6 mappings (and through them cameras) left broken |

Both databases have no broken references today (checked 2026-12-14).

**Decided (framework round 20, B1 = A):** refuse on every path and name
the referrers (type, count, first ids); the `deleteDependents` cascade and
the three camera-specific delete mutations go.

**Fix (2026-12-14).** `ReferenceGuard.checkNotReferenced` (backend,
`appconfig/service`) finds referrers through the JPA metamodel (every
`@ManyToOne`/`@OneToOne` whose type is the row's class) and throws
"Cannot delete <Type> <id>: still referenced by <n> <Type> (<first 5
ids>) and …" (types sorted by name). `ViewDataService.delete` and
`GridDataService.deleteGridEntity` call it before removing;
`deleteDependents` is gone, and so are `deleteCamera`,
`deleteCameraProducer`, `deleteCameraLensMount` (controller, repositories,
SDL). Frontend: the list shows the message in a dialog
(`list.deleteError`) and keeps the list (before, the whole view was
replaced by "Delete failed"); the GRID already showed it
(`grid.deleteError`). Tests: `DeleteGuardTest` (4; all red without the
guard), UI `DeleteRefusedTest` (2).

### Small open items (no new spec needed)

- **`filteredEntitySelect.md` F7.1 example out of date.** The camera-form
  tree example still shows the producer element as `producer` with
  `entityProviderRef: "allCameraProducers"` / `entityRendererRef:
  "producerCaption"` and `reloadOnChangeOf: ["producer"]`. The real
  config uses element `cameraProducer` (binding `producer`, provider
  `cameraProducers`, renderer `cameraProducerName`, mandatory) and
  `reloadOnChangeOf: ["cameraProducer"]` — see `CameraFormSeederTest`.
  Update the example (and F7.2 wording) to match.

- **Demo leftovers and naming traps** (found for the concept pages,
  2026-12-11). Remove the demo forms `testForm` / `testForm2` from the
  dev and test configuration, `HelloController` + `TestNode` + the
  root-package `DataForm` / `DataFormElement` records, the *Playground*
  tab (`basic/basic_tab.dart`, `data_form_renderer/`) and the *Admin →
  Config* test tree (`admin/config_view.dart`, `/api/tree`); decide on
  the unused `user` package. Rename where names mislead (e.g.
  `ColumnRenderer` vs. `EntityRenderer`). Then update
  `cyrodracs_demo_config` in `docs/conf.py` and the guide page
  dev/architecture ("Which classes matter", "Not to be confused with").

- **Docs round 2: didactics (done, 2026-12-11).** Shared *Concepts* section
  with pages 0–5 (configuration, showing data, screens and navigation,
  building a form, related data, dynamic forms), cheat sheet, slim glossary,
  architecture map, generated configuration maps, the typed-name notation
  with formatted tooltips, "check, don't sync", `{known-issue}` boxes (listed
  by `check`), both guides and all older pages in the notation, guide entry
  pages as learning paths, specs sidebar as a tree by area (rules:
  `cyrodracs_docs` CLAUDE.md, reader side: concepts/notation). Still open:
  when pages need computed examples, a backend fact snapshot that only
  *compares* (like `SchemaSnapshotTest`); when a bug is fixed, delete its
  known-issue boxes (`./build.sh check` lists them).

### Bug fixes: plan (agreed 2026-12-12)

The bugs found while writing the guides (2026-12-10/11) were checked
against the code by three reviewers (2026-12-11): 40 entries, 36
confirmed, 3 different from the first description, 1 not a bug, 9 new
ones found. The plan below was reviewed twice and agreed with the
product owner; every decision is final unless reopened explicitly.

Per bug: a failing test on the layer where the bug shows → cause
explained with the code places → go from the product owner → fix → the
page's `{known-issue}` boxes removed, this list, specs and guides
updated → `./build.sh check` → commit on the product owner's word.
Phase names (B0 … B6, F1) are plan labels, not spec IDs; steps are
written "B2 step 6".

#### Phases

| Phase | Name | Goal | Size |
|---|---|---|---|
| B0 (done) | Test basis | every test layer starts from a fresh DB copy; test forms for what the camera app does not use; forms testable without a backend | M |
| B1 (done) | Config safety net | a broken configuration never stops the backend; broken changes are rejected and undone | M |
| B2 (done) | Form values | no data loss in forms; dotted bindings readable | L |
| B3 (done) | Config editor pass | the editor changes values instead of adding rows; integrity checker in the Admin tab | L |
| B4 (done) | Expressions | expressions cannot change data; documented as trusted, read-only code | M |
| B5 (done) | Lists and filters | filters and sorting behave as expected | M |
| B6 (done) | Navigation and state | no edits lost when switching tab or view | M |
| F1 (done) | Editability (feature) | "editable" per form element, by checkbox or expression | L |

Estimate: about 3–4 weeks of focused work.

#### Phase B0: Test basis

**Done 2026-12-12.** Step 3 was not needed: `test-config.sql` uses only
types that exist in the snapshot, so it never creates types; types added
later reach test rows through startup migrations. Tests:
`TestDatabaseSessionTest` (backend), `test/widgets/form_field_types_test.dart`
(one widget test per field type), UI suite green with the test
configuration applied.

1. `photracs_tests_ui/snapshot/test-config.sql`: deletes all
   `app_config_object` rows with id ≥ 100000, then inserts the test
   configuration (type ids looked up by code, never hard-coded);
   `run.sh` applies it to the temporary DB copy before the backend
   starts and stops with exit code 2 if it fails. The dev DB never
   sees the test configuration.
2. Backend tests run on a fresh temporary copy of
   `cyrodracs_db/test/appConfig.db` on every run, with the same
   `test-config.sql` applied; the committed file is never written.
3. `AppConfigTypeSeeder` reconciles the attributes of existing types
   (parent, collection, enum), so the SQL file cannot leave a type in a
   wrong state.
4. Test content, in own forms and views (never in form `camera`):
   text area, a select with an options expression (market segments), a
   dotted binding (`producer.foundationYear`), a 5-level menu, a list
   view on a provider with an expression filter.
5. Flutter: an injection point for the GraphQL client/services in the
   form renderer, so forms can be widget-tested without a backend; one
   widget test per field type.

Limit: the camera entities have no whole-number, boolean or date
attribute, so number, checkbox and date fields are covered by widget
tests and backend unit tests, not end to end.

#### Phase B1: Config safety net

1. A problem collector (code, severity, config row). Loading becomes
   lenient: unknown enum values, a missing type, several roots,
   duplicate codes and broken `reloadOnChangeOf` references become
   warnings and the broken piece is skipped; the backend always starts.
2. Every editor change: validate, build the tree and save in one
   transaction; the new tree is switched in only after the commit.
   The three `store.reload()` calls in `AppConfigMutationController` go.
3. The check at save time is strict but counts only problems that are
   new compared with the state before the change (old ones, such as the
   duplicate row 319, must not block edits).
4. Deleting a form element also deletes the `reloadOnChangeOf`
   references to it (repro: deleting `cameraProducer` from form
   `camera` made the next backend start fail).
5. Expression compile cache keyed by code plus a fingerprint of type,
   base class and body.
6. Configuration rows are read sorted by id (the order of creation is
   the official order).
7. A config version "start id + counter", increased after each
   committed change (used by B6).

**Done 2026-12-12.** `ConfigIssue` + lenient `AppConfigTreeBuilder.build()`
(`BuildContext`: `enumOf`, `typeOf`, `putUnique`); `AppConfigChangeService`
(write, flush, build, reject new issues with `ConfigChangeRejectedException`
→ GraphQL `BAD_REQUEST` via `ConfigChangeExceptionResolver`, swap and cache
clear in `afterCommit`); `AppConfigStore.swap`/`getIssues`/`getVersion`,
`AppConfig.version`; delete cascade in `AppConfigMutationService.deleteNode`;
`InjectableExecutor.cacheKey`. Tests: `ConfigSafetyNetTest`,
`InjectableCacheKeyTest`.

#### Phase B2: Form values

1. Every field type shows its stored value and reports changes
   (`INPUT_NUMBER`, `INPUT_EMAIL`, `INPUT_PASSWORD`, `TEXTAREA`,
   `SELECT`, time and date-time pickers lose the value today; checkbox,
   toggle, slider, rating, radio and multi-selects show a wrong state);
   this also makes `reloadOnChangeOf` fire for all of them.
2. Empty text is stored as null; mandatory is checked in the form (with
   a marker) and on the server (blank counts as missing).
3. One value converter used by `DataFormPersistenceService`,
   `EditorEntityBuilder` and `FilterExecutor`: enum, `LocalDate`/time,
   whole numbers from "12.0", `BigDecimal`, `BigInteger`, `Short`,
   `Instant`, `OffsetDateTime`, `java.sql.Date`.
4. Date/time pickers send ISO values.
5. A reliable "unsaved changes" check.
6. Dotted bindings (`producer.foundationYear`) are read via the
   existing path resolver (`ColumnRenderer`); one central rule
   "is this field writable?" in frontend and backend says "not if
   dotted"; such fields show a lock, are never sent, and the backend
   drops them in `applyValues` and the save checks. An empty step shows
   an empty value.
7. Dotted fields update right away when the related select changes:
   the form evaluation also returns values (GraphQL schema change).
8. Entity selects no longer show the unfiltered list first.
9. Form grids: one filter debouncer per column.
10. Unknown element type: visible placeholder instead of a silent text
    field; one shared type-name conversion.

**Done 2026-12-12.** Backend: `ValueConverter` (shared by
`DataFormPersistenceService`, `EditorEntityBuilder`, `FilterExecutor`),
`FormValues`, `DataFormElement.bindingPath()`/`canWrite()`, dotted `load`
via `ColumnRenderer.resolveValue`, `applyValues` drops non-writable keys
(debug log), blank → null, mandatory blank = missing,
`ElementState.value`/`hasValue` (JSON via `JavaSchemaGenerator` Object
mapping). Frontend: every field widget takes an initial value and reports
changes (ISO date/time), `_SelectField` with disabled extra entry,
mandatory marker + `FormField` check, `DataFormElement.isWritable`
(read-only fields as text with lock, test IDs `….locked`/`….value`),
entity selects wait for the first evaluation, `resolveType` /
`screamingToCamelCase` shared, `EditorFrame.baseline` +
`formValuesEqual`, per-column grid debouncers. Tests:
`ValueConverterTest`, `FormValuesEndToEndTest`,
`test/widgets/form_values_test.dart`, UI test
`FormsTest.dottedFieldIsReadOnlyAndFollowsTheSelect`.

#### Phase B3: Config editor pass

1. Backend command "set these child values" for a config node, in one
   transaction (an empty value deletes the row); `upsertChild` goes
   through it. Replaces the planned fixes in `appConfig.md`
   (*Maintenance*): exposing the `*NodeId` fields would need schema,
   query and model changes, and deduplicating in `addNode` would delete
   the conditions of nested filter groups.
2. The config editor switched to it, kind by kind: columns, filters,
   views, form elements, expression bodies, visibility rules, clearing
   fields.
3. Full integrity checker (load time, warnings only) with a list in the
   Admin tab: duplicate single-value rows, duplicate codes, rows without
   parent, dangling references, bindings to unknown attributes or paths,
   list views on providers with expression filters.
4. Checks on save: codes unique per kind across the whole configuration
   (elements: per form), parent type, enum values.
5. Grid columns get the type `GridTableColumn` (`app_config_node.dart`).
6. Remove the duplicate row 319 (`col_segment` restrict) in the dev DB
   and the snapshot by SQL.
7. List views offer only providers without an expression filter.
8. Context bindings are added with their parent; "Add …" titles from
   the child type.
9. Menus and filters up to 5 levels (measure the load time).
10. The view type is mandatory; views without a type are hidden in the
    app and get a warning.
11. Add-action entries no longer crash the editor (leaf nodes without
    id).
12. Fix the visibility how-to in the Administrator Guide.

**Done 2026-12-12.** Backend: `ChildValue` + `AppConfigMutationService.setChildValues`
(update / insert / delete per child type, newest row kept and older
duplicates deleted, paths like `VisibilityRule/VisibilityExpressionRef`
create and remove the step), mutation `setAppConfigChildValues`,
`upsertChild` through it; `addNode` checks the parent type
(`fitsParent`, alias rule for nested views and filter groups),
`updateNode` refuses an empty element code; view codes unique in the whole
tree (blocking, in the builder); `ConfigIntegrityChecker` (warnings, run
by `AppConfigStore.reload` and `AppConfigChangeService`; `BuildResult.checks`,
only build issues block); query `configIssues`; IllegalArgumentException of
config mutations → `BAD_REQUEST`. Frontend: `_onSave` sends one
`setChildValues` per node (clearing works, null/empty refs no longer
count as changed), mandatory checkbox and grid provider in the element
editor, Config issues tab (`config_issues_view.dart`), grid columns
typed `GridTableColumn`, list views offer only providers without
expression filter, context bindings added with their parent, "Add …"
titles from the child type, views and filters read 5 levels deep,
untyped views hidden in the App, id-less leaf nodes shown read-only.
Row 319 deleted in the dev DB and the snapshot (backup first; the test
DB had no duplicate). Tests: `ConfigEditorBackendTest`,
`AppConfigMutationServiceTest.refusesWrongParentType`,
`test/widgets/config_editor_save_test.dart`, UI test
`AdminViewTest.configIssuesAreListed`. Load time with 5 levels: no
measurable change in the UI suite (36 → 38 s with one more test).

#### Phase B4: Expressions

Expressions are trusted admin code with a read-only contract: they
answer a question and never change data.

1. The save check of filtered selects runs before the save, in its own
   read-only transaction, on a temporary record built from the form
   values (also for unsaved grid rows); a second transaction inside the
   save is impossible with the single SQLite connection.
2. The expression runner reports an error when it is called outside a
   read-only transaction (checked on the calling thread).
3. A bounded thread pool; "all expression threads busy" names the
   expression.
4. List views and their filter pickers ignore expression filters,
   consistently ("forms only"); a static `expressionRef` filter no
   longer becomes `= null`.
5. The save check looks up the selected id instead of loading the whole
   provider.
6. Docs: read-only contract, trusted code, `expressions.md` E7.13
   corrected (the sandbox class loader does not exist), `routeParams` /
   `sessionData` documented as empty for now, endless-loop risk.

**Done 2026-12-12.** `DataFormSaveService` (controller entry):
`DataFormPersistenceService.checkBeforeSave` (`@Transactional(readOnly)`,
form values applied to the loaded or a new record, pending children
checked recursively with the unsaved parent as bound value,
`entityManager.clear()` afterwards), then `save`/`saveWithChildren` without
any expression. The check covers every provider that uses an expression
(`ConfigIntegrityChecker.usesExpression`) and queries with `id = selected`
(limit 1); `formState` = the form values. `InjectableExecutor`:
`assertReadOnlyTransaction` on the calling thread, pool of 4 daemon
threads (`SynchronousQueue`, rejection → "All expression threads are
busy", naming the expression), timeout message names the expression.
`FilterExecutor.listViewFilter` (fixed conditions only, expression nodes
dropped, empty groups removed) used by `ViewDataService` and the
view-scoped `PickerCandidatesService` / `EnumValuesService`. Detaching the
record was rejected: lazy relations would fail inside expressions; the
read-only transaction already prevents a write. Tests:
`ExpressionContractTest`, `ListViewExpressionFilterTest`,
`FilteredEntitySelectEndToEndTest` (check outside a write transaction);
tests that ran expressions inside write transactions now use read-only
ones. E7.13 corrected.

#### Phase B5: Lists and filters

1. Entity lists: one filter debouncer per column.
2. `%` and `_` in text filters are plain text.
3. Related columns sort by the text they show (the renderer's sort
   fields); `columnFilters.md` CF2.4 corrected.
4. Delete `ColumnFilterMeta.entityProviderRef` (schema, queries, model,
   `columnFilters.md` CF3.1).

**Done 2026-12-12.** `AppView` keeps a `Debouncer` per column key.
`FilterExecutor.LIKE_ESCAPE` (`\`) + `containsPattern`, used by the picker
search; the frontend sends `likeContains(text)` (`like_pattern.dart`).
`FilterExecutor.sortByShownText` in `ViewDataService` and `GridDataService`;
pending grid rows compare related columns by display text. CF2.4 corrected,
`entityProviderRef` removed from `ColumnFilterMeta` (Java, SDL generated,
Dart model, both queries) and CF3.1. Tests: `ListFilterAndSortTest`,
`test/models/like_pattern_test.dart`.

#### Phase B6: Navigation and state

1. The App tab is kept alive; the menu reloads on return; open forms
   show a notice "The configuration has changed. Reload form" when the
   config version differs.
2. Ask before discarding unsaved edits on a menu double-click.
3. Nested unsaved grid rows are sent with the save.
4. Grid row delete stays immediate: clearer text ("deleted now") and
   errors shown.
5. No duplicate test IDs from the hidden tab.

**Done 2026-12-12.** `AppView` with `AutomaticKeepAliveClientMixin`;
`_onTabChanged` on the enclosing `DefaultTabController` notes "away" even
during the tab animation (a quick switch back never settled on the other
index, found by the UI test) and reloads the menu on return;
`ExcludeSemantics` while hidden. `AppConfig.version` in the fragment
(`AppConfigNode.configVersion`); `_formsVersion` vs `_configVersion` →
notice `notice.configChanged` with `Reload form` (`_reloadForms` rebuilds
the frames' forms, keeps `formState`). `_onNodeActivated` asks via
`_showUnsavedChangesDialog`. `PendingChild.children` (recursive
`toJson`), filled from the popped frame. Grid delete: dialog "Delete row …
deleted from the database now", callbacks return the error text, snack bar
`grid.deleteError`. Tests: UI `NavigationTest` (keep-alive, no hidden IDs,
notice, discard question), `test/models/pending_child_test.dart`.

#### Phase F1: Editability (feature, own spec section) (done)

Agreed 2026-12-12: every form element has an explicit "editable" value,
never empty, set by a checkbox or by an expression rule (like visibility
rules). New elements start as not editable; existing elements are set
to editable once by a migration at backend start. Changing a binding
path does not change it. The backend drops values of non-editable
fields (debug log only). A lock marks non-editable fields; the editor
warns when a dotted field is made editable (it then writes through to
the related record); the "Add element" dialog shows the checkbox; the
integrity checker hints at forms without an editable field. Builds on
the "writable?" rule of B2 step 6.

**Done 2026-12-12**, spec `editability.md` (ED1–ED4). One deviation from
the plan text: the migration sets dotted bindings to not editable (they
were read-only), all other elements to editable, so nothing changes
behaviour.

#### Findings while updating the guides (done 2026-12-12)

Found by re-checking the guide pages after B0–B6/F1, all fixed:
context bindings (target, source) and add actions (target form, child
label, creating one under a `GRID` element) are edited in the config
editor, with hints for incomplete ones; rule dropdowns offer only
`BOOLEAN_VALUE` expressions (`WRONG_EXPRESSION_KIND` warning); editability
rules see the same record in the evaluation and the check (stored, or for
new records and pending rows the typed values); the exception resolvers
were never wired into the custom `GraphQlSource` (`GraphQlSourceConfig`
now does, refused mutations are `BAD_REQUEST`, other errors keep their
message); the timeout message no longer claims the expression was
stopped; a data binding naming no attribute marks the element
(`bindingProblem`): the form shows it as broken and never writes it;
columns whose renderer has no sort fields sort by the attributes its
template shows. Tests: backend `GuideFindingsTest`, frontend
`config_editor_add_action_test.dart`, `form_values_test.dart` (broken
binding). Test IDs now also in the testkit's `TestIds`.

#### Not in the plan (to-do / improvements)

- Field labels for form elements (they show the element code today).
- Options for select, radio, multi-select and checkbox group (from the
  bound enum first); half implemented and unused today.
- Filter picker hint "N more, type to narrow" (only 25 candidates).
- Date-time filter conversion and its time zone.
- Hidden form elements on save (part of a topic "what happens to hidden
  or deleted data").
- Reordering elements, columns and views by drag and drop with a drop
  line (needs a position field).
- Type-driven config editor and its value lists from the backend
  (`appConfigTypes` / `appConfigTypeEnumValues`), with the
  framework/application separation.
- Expression editor: type-mismatch warning (`expectedEntityType` never
  sent); compile check warns on setter calls.
- Loop guard for expressions (instrument loops in the compiled code so
  a timed-out expression really stops).
- Camera queries: with the framework/application separation (the camera
  delete mutations were removed in framework phase B). Done: S4a removed
  the camera queries.
- A real sandbox for expressions (only if expressions ever become
  untrusted).

#### Bug list and where each bug goes

Status: ✔ confirmed in the code (2026-12-11), ≠ different from the first
description, ✗ not a bug, + new (found by the review).

| Bug | Status | Where |
|---|---|---|
| Form fields lose stored values | ✔ (wider: 8 types lose the value, 7 show a wrong state) | **fixed (B2)** B2 step 1 |
| Number field sends "12.0"; whole-number fields fail | + | **fixed (B2)** B2 step 3 |
| Time / date-time pickers send local text | + | **fixed (B2)** B2 step 4 |
| "Unsaved changes" check unreliable | + | **fixed (B2)** B2 step 5 |
| Mandatory only on server, only null; "" passes (a camera without name is saved) | ✔ | **fixed (B2)** B2 step 2 |
| Saving enum or `LocalDate` fields fails | ✔ | **fixed (B2)** B2 step 3 |
| Dotted data bindings can't be loaded (the whole form fails to open) | ✔ | **fixed (B2)** B2 steps 6–7 |
| Visibility only re-evaluates via `reloadOnChangeOf` | ✔ (intended; some field types never report changes) | **fixed (B2)** step 1 (all types report changes; the rule itself is by design) |
| Entity selects first show unfiltered options | ✔ | **fixed (B2)** B2 step 8 |
| Unknown element type falls back to `inputString`; `_toCamelCase` duplicated | ✔ | **fixed (B2)** B2 step 10 |
| Config editor creates duplicate child rows (`col_segment`: rows 319/320) | ✔ | **fixed (B3)** B3 steps 1–2, 6 |
| Fields of a form element can't be cleared | ✔ (all node kinds) | **fixed (B3)** B3 steps 1–2 |
| A visibility rule can't be removed | ≠ (it can't be set or changed either; an empty rule wins) | **fixed (B3)** B3 steps 1–2, 12 |
| Expression body edits add a new row each time | + | **fixed (B3)** B3 step 2 |
| DB and in-memory config can diverge | ✔ | **fixed (B1)** step 2 |
| Backend accepts any node type under any parent | ✔ | **fixed (B3)** B3 step 4 |
| Duplicate codes: the later one silently wins | ✔ (all kinds) | B1 step 1 (reported, new ones rejected), B3 step 4: **fixed** |
| Tree order is `findAll()` order | ✔ | **fixed (B1)** step 6 |
| Grid column edits are ignored | ✔ | **fixed (B3)** B3 step 5 |
| Several fields can't be edited in the editor | ✔ | **fixed (B3)** B3 step 2: mandatory, grid provider, clearing (rest: type-driven editor, to-do) |
| Add under `contextBindings` creates an orphan row | ✔ | **fixed (B3)** B3 step 8 |
| Add form under expressions is titled "Add DataForm" | ✔ | **fixed (B3)** B3 step 8 |
| Editor uses hard-coded value lists | ✔ (no wrong behaviour today) | to-do |
| Add-action entries crash on save/delete | + | **fixed (B3)** B3 step 11 |
| View tree limited to three levels (editor saves invisible rows) | ✔ | **fixed (B3)** B3 step 9 (5 levels) |
| `GROUP` node does nothing; a node without type counts as `GROUP` | ✔ | **fixed (B3)** B3 step 10 |
| Changed expression code needs a backend restart | ✔ | **fixed (B1)** step 5 |
| Save-time check of filtered selects uses an empty `formState` | ✔ (latent) | **fixed (B4)** B4 step 1 |
| Expression gets the managed entity on save (setters would be saved) | + | **fixed (B4)** B4 steps 1–2 (read-only transaction; the record is applied but never written) |
| Timeout doesn't stop an endless loop | + | **fixed (B4)** B4 step 3: bounded pool (loop guard: to-do) |
| Expressions are not sandboxed; `routeParams`/`sessionData` empty | ✔ | **fixed (B4)** B4 step 6: documented as trusted code (sandbox: to-do) |
| Expression filters ignored in list views | ✔ (static `expressionRef` becomes `= null`) | **fixed (B4)** B4 step 4 (by design, consistent; no more `= null`) |
| Column filters: one shared debouncer | ✔ (lists and form grids) | **fixed (B5)** B5 step 1, B2 step 9 |
| `%` and `_` act as wildcards | ✔ | **fixed (B5)** B5 step 2 |
| Sorting a related-entity column sorts by the reference id | ≠ (as specified in CF2.4; spec gap) | **fixed (B5)** B5 step 3 |
| `ColumnFilterMeta.entityProviderRef` never set | ✔ (unused) | **fixed (B5)** B5 step 4 |
| Filter types without value conversion | ✔ (none used today) | B2 step 3; time zone: to-do |
| Unsaved form edits lost on tree double-click / tab switch | ✔ | **fixed (B6)** B6 steps 1–2 |
| App tab loads the view tree only in `initState` | ≠ (harmless today; matters with keep-alive) | **fixed (B6)** B6 step 1 |
| Pending children only one level deep | ✔ | **fixed (B6)** B6 step 3 |
| Grid row delete is immediate | ✔ (stays immediate by decision) | **fixed (B6)** B6 step 4 (stays immediate, said clearly, errors shown) |
| Hidden form elements still send their value | ✔ (design question) | to-do |
| Form field labels show the element code | ✔ (improvement) | to-do |
| Slider/rating/select options can't be configured | ✔ (improvement) | to-do |
| Entity-ref filter picker shows only 25 candidates | ✔ (improvement) | to-do |
| Type-mismatch warning in the expression editor never fires | ✔ | to-do |
| Camera queries unused (the delete mutations and camera repositories left `DataMutationController` in framework phase B) | ✗ (separation track) | to-do |
| `deleteCameraProducer` skips the dependent-row cascade | + | done: mutation removed, every delete path refuses referenced rows (framework phase B) |
| Edit onto another record's key gives the raw SQLite error (LB1, `lenses.md`) | + | **fixed (LB)** 2026-12-18, `gridElement.md` G9.8.1 |
| Read-only relay empty after a change of the field it reloads on (LB2) | + (the screen showed the value; its text node for tests and screen readers was empty) | **fixed (LB)** 2026-12-18, `expressions.md` E3.5 |
| Read-only lists offer a delete icon (LB3) | + | **fixed (LB)** 2026-12-18, `gridElement.md` G9.8.4 |
| A hidden table saves its unsaved rows (LB4) | + | **fixed (LB)** 2026-12-18, `gridElement.md` G9.8.2 |
| A table visible while it has rows stays after its last row is deleted (LB5) | + | **fixed (LB)** 2026-12-18, `gridElement.md` G9.8.3 |
| Model form does not show the relations to the model (LB6) | + | **fixed (LB)** 2026-12-18, V0066 |

### Other open tracks

- **Schema migrations** (added 2026-12-13, user; found in `lenses.md`
  L12): done 2026-12-14 in framework phase A0b (numbered scripts
  `V<nnnn>__*.sql|.py`, `tools/apply-migrations.sh`, ledger
  `db_migration`, `MigrationLedger`; how-to in `dev/howtos.md`). The
  separation splits them into framework (V) and app (A) folders in S1.
- **CF7 — Advanced Filter Editor v2** (`columnFilters.md`) — next larger feature: Nested AND/OR editor in
  EditorStack frame, session-only named filters, LITERAL + PARENT_ENTITY bindings.
  v1 (CF1–CF6) is shipped; see `columnFilters.md` "v1 implementation notes" for
  intentional v1 simplifications carried into v2 (picker concurrency, EditorStack-
  preserved filter state for GRID, admin autoproposals, wildcard escaping).
- **CF8 — SavedFilter v3** (`columnFilters.md`): Per-user persisted filters with
  dropdown selector and CURRENT_USER binding.
- **Entity Table Unification** (`entityTableUnification.md`): Aspirational refactor,
  not scheduled. Column-filter work must remain surface-agnostic so unification can
  land without rework.
- **Editor Tabs**: Concurrent editing of related entities in sibling tabs.
  Horizontal/breadth pattern complementing the vertical EditorStack. Not yet specified.
- **AppConfig Reload Mechanism**: Today the frontend loads the AppConfig tree
  once per session; admin-published config changes are only picked up on a
  browser reload. This affects anything derived from the config — notably
  the column-filter metadata cache (`columnFilters.md` CF3.1). A future
  mechanism is needed, combining (a) a time-interval reload baseline and
  (b) a fine-grained invalidation signal (e.g. a backend-issued
  `configVersion` stamp on responses that the frontend compares against its
  cached version and reloads on change). Scope, cadence, and scope-of-
  invalidation (whole tree vs. sub-tree) to be specified. Not yet
  scheduled.
- **Selectable GRID**: Today GRID is a table embedded in a DataForm editor
  for displaying related entities (e.g. a producer's lens-mount
  assignments). A future extension lets a DataForm **field** bind to a
  GRID as its picker source — clicking a row selects that row's entity as
  the field's value. This provides a columnar alternative to
  `ENTITY_SELECT` for use cases where a dropdown is insufficient
  (e.g. choosing a specific `CameraLensMount2CameraProducer` with
  visibility of multiple attributes). **`ENTITY_SELECT` itself is
  unchanged by this track** — it remains the dropdown option. Admin picks
  which form-element type to use per field at config time.
  - **Rendering choices to specify:** inline vs. overlay placement;
    single- vs. multi-select in table mode; how the GRID's selected
    row(s) write back to the field binding; how an existing value
    initializes the GRID's selection state.
  - **Existing dependent-source behavior preserved:** when the source
    field of a dependent picker is unset, the GRID is not displayed at
    all — matches today's dependent `ENTITY_SELECT` UX.
  - **Column filtering inside the selectable GRID** works via
    `columnFilters.md` CF1 without protocol change: user filters AND
    with the GRID's existing base filter (static + `FilterInjectable`),
    which CF5.1 already handles.
  - **Entity-ref column pickers inside a selectable GRID** are
    handled uniformly by CF3.4.3 (DISTINCT-from-current-rows, shipped
    2026-04-28) — the algorithm already covers static
    filters, FilterInjectable-built filters, and mixed cases via
    one query. No further extension specific to selectable GRIDs is
    needed.
  - **Host widget:** `TrinaGrid` (per `components.md` C1, shipped
    2026-04-28) is the natural renderer. Column filter UI from CF1
    applies directly via the same `buildTrinaColumn` adapter.
  - **Relationship to `entityTableUnification.md`:** compatible and
    reinforcing. If unification lands first, the selectable GRID
    capability applies uniformly to both ENTITY_LIST-style and
    form-embedded tables (they'd be the same underlying primitive).
  - Cross-refs: `filteredEntitySelect.md` (the untouched ENTITY_SELECT
    dropdown track), `gridElement.md` (current GRID spec extended by
    this track), `columnFilters.md` CF3.4.1, `components.md` C1,
    `entityTableUnification.md`. Not yet scheduled.

## Architectural Direction

- **GraphQL**: Full migration from REST to GraphQL using a custom `JavaSchemaGenerator`
  (~180 lines) that generates the GraphQL SDL at startup from Java classes via reflection.
  Served by Spring for GraphQL with `@QueryMapping`/`@MutationMapping` controllers.
  Pure Java — no Kotlin, no external schema library. See `graphql.md` for full specification.

## Tooling

- **Spec Toolkit (Future)**: The project spans multiple directories (`cyrodracs` backend,
  `cyrodracs_frontend`, `cyrodracs_db`). Currently there is no mechanism to make cross-project
  structure discoverable at specification time — e.g., an AI assistant working on backend specs
  may not know that the frontend project exists one level up. A lightweight spec toolkit or
  project manifest should be introduced to declare the project topology, so that specification
  and implementation work can reliably span all subprojects without manual hints. Not yet
  specified.
