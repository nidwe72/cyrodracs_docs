---
examples: demo          # {cfg} names come from the demo's configuration
covers:
  cyrodracs:
    - framework/src/test/java/sciens/cyrodracs/expression/ReadOnlyTx.java
    - pom.xml
    - framework/src/test/java/sciens/cyrodracs/FrameworkBoundaryTest.java
    - framework/src/test/java/sciens/cyrodracs/graphql/SchemaSnapshotTest.java
    - framework/src/main/java/sciens/cyrodracs/expression/InjectableExecutor.java
    - tools/gate.sh
    - tools/gate-lib.sh
    - tools/test-gate-lib.sh
    - tools/gate-compare.py
    - tools/app-release-check.sh
    - tools/app-jar.sh
    - test-support/pom.xml
    - test-support/src/main/java/sciens/cyrodracs/testsupport
    - testkit/pom.xml
    - testkit/src/main/java/cyrodracs/testkit
  cyrodracs_frontend:
    - lib/widgets/test_id.dart
    - lib/widgets/checking_marker.dart
    - lib/backend_url.dart
    - lib/cyrodracs_app.dart
    - test/core/models/app_config_node_test.dart
    - lib/graphql_client.dart
    - test/support
    - test/widgets/form_field_types_test.dart
    - test/widgets/new_record_test.dart
    - test/widgets/form_calls_test.dart
    - test/widgets/budget_rebuild_test.dart
    - test/boundary_test.dart
    - test/core/core_imports_test.dart
    - test/goldens/gallery_golden_test.dart
    - dart_test.yaml
  photracs_tests_ui:
    - run.sh
    - pom.xml
    - snapshot/test-config.sql
    - suite/src/test/java/photracs/tests/ui
  photracs:
    - pom.xml
    - src/test/java/photracs/testsupport/Snapshot.java
    - src/test/java/photracs/guards/StoredExpressionsCompileTest.java
    - src/test/java/photracs/model/FormRulesRunTest.java
    - src/test/java/photracs/guards/SchemaDriftTest.java
    - src/test/java/photracs/guards/PackageBoundaryTest.java
    - src/test/java/photracs/PhotracsApplicationTests.java
    - src/test/java/photracs/guards/FrontendOperationsTest.java
    - src/test/java/photracs/guards/PhotoAppDataTest.java
    - src/test/java/photracs/model/LensDataTest.java
    - tools/ensure-framework.sh
    - tools/gate.sh
  cyrodracs_demo:
    - src/test/java/sciens/cyrodracs/appconfig/DeleteGuardTest.java
    - src/test/java/sciens/cyrodracs/graphql/SchemaFrameworkOnlyTest.java
    - src/test/java/sciens/enablecheck/EnableCyrodracsAloneTest.java
    - src/test/java/sciens/cyrodracs/EnableCyrodracsTest.java
    - src/test/java/sciens/cyrodracs/expression/StoredExpressionsCompileTest.java
    - src/test/java/sciens/cyrodracs/migration/SchemaDriftTest.java
    - src/test/java/sciens/cyrodracs/graphql/FrontendOperationsTest.java
    - src/test/resources/test-config.sql
    - src/test/resources/application.properties
    - tools/ensure-framework.sh
    - ui-tests/run.sh
    - ui-tests/pom.xml
    - ui-tests/src/test/java/demo/tests/ui
  cyrodracs_demo_frontend:
    - test/smoke_test.dart
  photracs_frontend:
    - lib/main.dart
    - test/smoke_test.dart
    - tools/prepare-build.sh
verified:
  cyrodracs: 89c2759
  cyrodracs_frontend: 82e04a7
  photracs_tests_ui: e9ab895
  photracs: 0449352
  cyrodracs_demo: ba534ed
  cyrodracs_demo_frontend: b985d7b
  photracs_frontend: ddfd692
---

# Testing

cyrodracs is tested on three layers. Each test belongs on the **lowest layer
where the behaviour can go wrong**; only what needs the whole system is
tested through the browser.

| Layer | Where | Run | Tests |
|---|---|---|---|
| Backend, framework | `cyrodracs/framework/src/test`, `cyrodracs/test-support/src/test`, `cyrodracs/testkit/src/test` | `cd cyrodracs && ./mvnw test` | unit tests of the framework: no Spring context, no database, nothing outside the module folder `cyrodracs/framework/`; the test support module's own tests (workspace rule, test database session); the UI testkit's own tests (test IDs, known gaps, run settings, GraphQL and the screen configuration against a small local HTTP server; no browser) |
| Backend, with the application | `photracs/src/test`, `cyrodracs_demo/src/test` | `photracs/tools/ensure-framework.sh`, then `cd photracs && ./mvnw test`; the demo: `cyrodracs_demo/tools/ensure-framework.sh`, then `cd cyrodracs_demo && ./mvnw test` | configuration, schema, queries and mutations, expressions, migrations: in photracs against a copy of the UI-test snapshot (the photo app's own tests and its app-side guards), in the demo against a database built from its dump (the Spring tests of the framework, see {doc}`demo-app`) |
| Frontend | `cyrodracs_frontend/test` (library), `cyrodracs_demo_frontend/test` and `photracs_frontend/test` (web apps) | `cd cyrodracs_frontend && flutter test`, the same in each web app (after its `tools/prepare-build.sh`) | Dart logic and widgets without a backend, e.g. how the configuration response is parsed, how each form field type behaves; each web app has one smoke test (its fallback name without a backend) |
| UI | `cyrodracs_demo/ui-tests` (the demo), `photracs_tests_ui` (photracs) | `cyrodracs_demo/ui-tests/run.sh`, `photracs_tests_ui/run.sh` | the core functions of each application, clicked through in a real browser; both on the framework's testkit |

The design and its decisions are in the spec `testing.md`. One command
runs all of them together with the data and docs checks: the gate (below).

The backend has three Maven projects in three repos side by side in the
workspace: the framework `cyrodracs` (a library jar), the demo
`cyrodracs_demo` and the photo app `photracs`. The two applications use the
framework as a jar, not its sources: committed
is a released version (`com.github.nidwe72.cyrodracs:cyrodracs:vX.Y.Z` from JitPack),
locally the jar installed in the local Maven repository (`~/.m2`) through
the private switch `.mvn/maven.config` of each application ({doc}`howtos`, "Release a
framework version"). The framework's own
tests are only unit tests. Every test that needs a Spring context lives in
an application: all Spring tests of the framework in the demo
`cyrodracs_demo` (the framework's own small test application,
{doc}`demo-app`; they keep their packages, such as
`sciens.cyrodracs.appconfig`), the demo's own tests next to them, and in
`photracs/src/test` the photo app's own tests and its app-side guards. So
after a framework change, install the framework first:
`cyrodracs_demo/tools/ensure-framework.sh` (in photracs
`photracs/tools/ensure-framework.sh`) finds the `cyrodracs` repo in the
workspace and runs `./mvnw install -DskipTests` there, but only when that
repo changed since its last install (key: its commit, uncommitted changes
and new files, stored in the application's `.cache/framework.key`), and
writes the switch `.mvn/maven.config` (git-ignored) that points the
application's build to the installed jars (group `sciens`, the version of
`cyrodracs/pom.xml`); the gates, the UI-test runners and the `dev-app.sh`
scripts call it themselves.

## Build order and running the backend tests by hand

The framework is built first, the applications second:

```bash
cd cyrodracs && ./mvnw install      # framework: unit tests, jar into ~/.m2
cd ../cyrodracs_demo && tools/ensure-framework.sh && ./mvnw verify   # demo on that jar (the switch): the framework's Spring tests and its own, then its jar
cd ../photracs && tools/ensure-framework.sh && ./mvnw verify   # photo app the same way
```

`./mvnw test` in `cyrodracs` runs only the framework's unit tests; they
need no application and no database. The Spring tests of the
framework (configuration, queries, mutations, expressions, migrations) run
in an application: since playground phase D7e all of them in the demo
`cyrodracs_demo`, on the demo's model and data; `photracs` runs its own
app tests and the app-side guards of what only the photo app has
(`photracs.guards`). Nothing gets lost
on the way: the full gate (below) always runs both projects (the
framework's through the small framework gate it starts first) and also
runs the frontend, importer, UI and docs checks, so every change is tested
against all of them.

During the work, `cyrodracs_demo/tools/ensure-framework.sh && (cd
cyrodracs_demo && ./mvnw test)` is enough for the framework's Spring tests
(`photracs/tools/ensure-framework.sh && (cd photracs && ./mvnw test)` for
the photo app's): the install is skipped when the framework did not
change. A single test class:
`./mvnw test -Dtest=LensDataTest` in `photracs` (a framework Spring test:
`./mvnw test -Dtest=DeleteGuardTest` in `cyrodracs_demo`; a framework
unit test: `./mvnw test -Dtest=FrameworkBoundaryTest` at the root of
`cyrodracs`).

## The gate

There are two gates. Both print one PASS or FAIL line per check and a
summary at the end; exit code 0 means everything is green, 1 that a check
failed, 2 that the gate refused to run (for example because a repo it
needs is missing).

- **The full gate** `photracs/tools/gate.sh` runs every check a change has
  to pass: framework and photo app, frontend, importer, databases, UI tests
  and docs. It starts with the small framework gate (in the same mode) and
  then checks only the photo app's part. It lives in the photo app's repo
  because most of what it checks belongs to the application. Logs of each
  run are in `photracs/.cache/gate/<run>/` (the small gate's output in
  `framework-gate.log`), the test counts in `photracs/.cache/gate.counts`.
- **The small framework gate** `cyrodracs/tools/gate.sh` checks only what
  the framework repos hold (section "The small framework gate" below). Run
  alone it is the quick check during framework work; inside the full gate
  it is step 2.

```bash
photracs/tools/gate.sh fast            # during the work, about 2-3 min
photracs/tools/gate.sh full --strict   # at the end of a piece of work, before its commits, about 16 min
photracs/tools/gate.sh start <name>    # at the start of a piece of work
cyrodracs/tools/gate.sh fast           # framework and its demo app, about 1 min (full: about 4-4.5 min)
```

The full gate needs seven repos side by side in the workspace (`cyrodracs`,
`cyrodracs_frontend`, `cyrodracs_docs`, `photracs_tests_ui`, `photracs`,
`photracs_frontend`, `photracs_docs`) and refuses to run when one is missing. Its list is written out in the
script, not searched for. The small framework gate it starts needs the two
repos of the demo app too (`cyrodracs_demo`, `cyrodracs_demo_frontend`, see
{doc}`demo-app`); without them that step is red.

**How a gate runs its steps.** Both gates run each step as a *lane* of a
shared job runner, `cyrodracs/tools/gate-lib.sh`, in stages (impl-speed
GS5/GS6, spec `testing.md`):

- **Stage A (serial)**: the builds that write shared folders, one after
  another: the small gate's *prepare* stage (`./mvnw verify` + schema, the
  demo's framework install, in `full` the demo's UI build), the photo
  app's framework install (`photracs/tools/ensure-framework.sh`), and in
  `full` the photo app's UI builds (`run.sh --build-only` per shard port
  pair: backend jar, web builds, `mvn test-compile`). Builds are only done
  for suites that run. A red build here stops the gate: the lanes of
  stage B are listed as "not run (stage A is red)".
- **Stage B (parallel)**: every other step as a lane of its own. `ui`
  (both UI shards) starts first; beside it run the short lanes `backend`,
  `webapp` then `release` (both use `photracs_frontend`'s lock, so one
  after the other), `importer`, the docs of the photo app and the cheap
  checks. `framework-gate` (the small gate's *run* stage, which again runs
  its own lanes side by side: `demo-ui`, `demo` then `demo-release`,
  `flutter`, the docs) starts only when `ui` has ended, so the demo's
  browser tests never run beside the two UI shards (with a third browser
  suite beside them, heavy UI steps missed their 15 s timeout). After
  stage A nothing writes a folder another lane reads.
- **Stage C**: the summary.

For each lane the terminal shows a `start` and a `done` line with its
result and duration, and then its PASS, FAIL and SKIP lines (so a lane's
output never mixes with another's). The summary lists the result lines in
the fixed order of the steps below, whatever order the lanes ended in.
Below them is a timing table (lane, seconds, result, start in seconds
after the gate's start, log; the full gate adds the small gate's lanes as
`fw:<lane>`), also kept in `<run>/timings.tsv`; a lane that only builds
and has no result line shows `DONE`. For each failed lane, the gate prints
the last 15 lines of its log under the summary. `--fail-fast` stops at the
first FAIL and lists the remaining lanes as "not run". `--serial` runs the
lanes one after another in the order of the steps (the way to rule out
parallel effects), and `GATE_JOBS=<n>` caps the lanes running at once
(each gate applies it to its own lanes). In `full` the cap is 2 in the full
gate (`ui` and one short lane at a time) and 2 in the small gate
(`demo-ui` and one other lane); the short lanes still end long before the
UI tests, and the machine is not overloaded (without a cap the load
reached 16-18 on 16 cores and tests timed out). `fast` has no cap and no
`ui` lane, so there `framework-gate` starts at once. The full gate passes `--serial`
and `--fail-fast` on to the small gate. Only one gate runs at a time: both take the gate lock
`cyrodracs/.cache/gate.lock`. A second gate refuses with exit code 2 and
names the gate that holds the lock. The small gate started by the full
gate shares the lock of the full gate. Ctrl-C stops every lane: the gate
sends TERM to each lane's processes, and KILL after 10 s.
`photracs/dev-app.sh start` refuses while a gate holds the lock (the gate
builds the same folders) and holds the lock itself while it builds, so a
gate started meanwhile refuses. The job runner
has its own tests: `cyrodracs/tools/test-gate-lib.sh`, with fake lanes and
a workspace of tiny git repos, about 30 s; they also check the app jar
helper `cyrodracs/tools/app-jar.sh` (a changed framework jar rebuilds the
app jar, see the UI tests' step 1 below).

**Old against new: `gate-compare.py`.** The parallel gate replaced a
serial one (about 29 min; now about 16 min when everything runs, seconds
when nothing changed, about 12.5 min when only the photo app changed).
That it gives the same results was shown on one set of commits (spec
`testing.md`, proof of the speed work) with `cyrodracs/tools/gate-compare.py`, which you can
use again whenever you change a gate:

```bash
photracs/tools/gate.sh full --no-skip > new.log 2>&1
photracs/tools/gate.sh full --serial --no-skip > old.log 2>&1   # or GATE_UI_SHARDS=1, or an old script
cyrodracs/tools/gate-compare.py old.log new.log                 # exit 0 = the same result
cyrodracs/tools/gate-compare.py old/ new/                       # folders with console.log and reports/<suite>/
```

It compares the verdict, the set of check lines (paths, hashes, times and
the shard suffixes masked), the test counts per suite and, given the
surefire reports, every test case by class and name with its outcome. The
timing table and the lines of a red run (`stage A: red`, "not run") are
shown, not compared. With `PARLEY_CHECKPOINT=<id>`
set, the gate you started reports its start and its result (exit code and a
one-line summary) to parley as that check point
(`parley.sh gate-report`). The small gate inside the full gate stays
silent. Without the variable nothing is reported, and the report never
changes a result.

**Unchanged suites are skipped.** Each expensive suite has a key over the
repos it reads, the tools (Java, the Flutter SDK, the Playwright browsers,
the Maven wrappers, Python) and the files git does not see (private
switches, `pubspec_overrides.yaml`, the tags of the two framework repos).
The gate takes the key of every repo once at its start. When a suite is
green, the gate writes a record with its key (`cyrodracs/.cache/gate.suites`
for the small gate, `photracs/.cache/gate.suites` for the full gate),
even if another suite in the same run is red. When the key equals the
record, the next gate does not run the suite and prints
`SKIP  UI tests: skipped: unchanged since <commit> (photracs_tests_ui; cyrodracs …; green <date>, 174/0/0)`.
The first commit named is the suite's own repo; a `+` means it had
uncommitted changes. The suites and the repos they read:

| Suite | Repos |
|---|---|
| `framework` (with the schema check) | `cyrodracs`, `cyrodracs_docs` |
| `flutter` | `cyrodracs_frontend` |
| `demo`, `demo-release`, `demo-ui` | `cyrodracs_demo`, `cyrodracs`, `cyrodracs_frontend`, `cyrodracs_demo_frontend` |
| `backend`, `release` | `photracs`, `cyrodracs`, `cyrodracs_frontend`, `photracs_frontend`, `photracs_tests_ui` |
| `webapp` | `photracs_frontend`, `cyrodracs_frontend` |
| `importer` | `photracs` |
| `ui` | `photracs_tests_ui`, `cyrodracs`, `cyrodracs_frontend`, `photracs`, `photracs_frontend` |

A record from `full` also counts for `fast`, but a record from `fast` does
not count for `full`. Records have no age limit (`GATE_SKIP_MAX_AGE=<days>`
sets one). `--strict` and `--no-skip` never skip, so the strict check
before a push runs everything. The other checks always run: the port check,
the dump ledger, migrations, ledgers, config-diff, the snapshot, the pushed
state and the docs of the three sites. `--plan` prints `RUN` or `SKIP` for
every suite, with the reason (which repo changed, no record, `--strict`),
and runs nothing:

```bash
photracs/tools/gate.sh full --plan    # what would run, in under a second
photracs/tools/gate.sh full --no-skip # everything, but "ahead of the tag" stays a note
```

The full gate's steps:

**`fast`** runs, in this order:

1. **Dev backend check.** If a backend listens on port 8090 and runs from
   `target/classes` (started with `spring-boot:run`), the gate refuses:
   its own build would change the classes under the running backend. A
   backend started from a jar is fine, so the gate runs while
   `photracs/dev-app.sh` serves the application. The gate finds it by the port, not
   by the process name.
2. **The small framework gate**: `cyrodracs/tools/gate.sh` in the same
   mode (`fast` or `full`; `--strict` only when the full gate got it),
   section "The small framework gate" below: the framework's unit tests,
   the GraphQL schema snapshot, the library's `flutter test`, the demo
   app's tests and release check, and the `cyrodracs_docs` build and
   check. Its PASS, FAIL and SKIP lines become the full gate's own,
   prefixed `framework gate:`; it keeps its logs and counts in
   `cyrodracs/.cache/`. If it refuses to run, that is a FAIL.

   2b. **Backend tests of the photo app**: `photracs/tools/ensure-framework.sh`
   and the tests of `photracs` (`./mvnw test`, suite `backend`; the photo
   app's own tests and app-side guards; the framework's Spring tests ran
   in the demo in step 2). They must pass at
   least one test.
3. **Web app tests**, but only when something on
   the frontend side changed since their last green run: the library
   `cyrodracs_frontend`, the web app `photracs_frontend`, the app's
   `pubspec_overrides.yaml` or the framework's tags (the skip rule above,
   suite `webapp`). It runs
   `flutter test` in the app after
   `photracs_frontend/tools/prepare-build.sh` (suite `webapp`;
   the app is built on the library's working copy through the override;
   the library's own tests ran in step 2).
   Afterwards `prepare-build.sh --restore` puts the app's committed
   `pubspec.lock` back.

   3r. **The release check of photracs**: the framework's
   `cyrodracs/tools/app-release-check.sh photracs photracs_frontend
   photracs_tests_ui` (section "The release check" below; the small gate runs the same script
   for the demo). Its lines become the gate's own. "Ahead of the tag" is
   red only with an explicit `--strict`. The two release builds run only
   when their key changed (keys in `photracs/.cache/release-*.key`), and
   always with `--strict` or `--no-skip`. The whole check is the suite
   `release` of the skip rule.

   3p. **Pushed state** (needs the network; not part of the shared check):
   - Once `photracs_frontend` is pushed (its `origin` is a remote and has
     `main`), the tag named by `origin/main` must exist on the library's
     remote (`git ls-remote`). Before that the gate notes that it did not
     check.
   - Once `photracs` is pushed naming a release, that tag must exist on
     the framework's remote (`git ls-remote`); whether JitPack already
     serves the jar is a note (its first build after the tag push takes
     minutes). The group in the pushed `pom.xml` gives the JitPack path:
     `com.github.nidwe72` up to v0.1.0, `com.github.nidwe72.cyrodracs`
     from v0.2.0.
4. **Importer tests** (`photracs/tools/importer/tests`).
5. **No pending migration** in the development database and in the
   snapshot: `photracs/tools/apply-migrations.sh --check` on a copy of each must end with
   `0 pending`. (The script itself exits with 0 even when scripts are
   pending, so only this line tells.) **Release gap** (coordination G4 A,
   T0 WG4): a pending `V` script that the framework release named in
   `photracs/pom.xml` does not hold yet (a framework phase added it before
   its release) is a note, not red: it reaches both databases in the
   release phase, after a backup. The photo app's guards
   `MigrationsAppliedTest` and `SeederTypesMatchSnapshotTest` skip with
   that reason in the same case (`photracs.testsupport.ReleaseGap`); any
   other pending script, a changed one or a missing ledger stays red.
6. **Same migration ledger** in both databases (version and checksum of
   every applied script).
7. **No configuration drift** between them (`photracs/tools/config-diff.sh`).
8. **Snapshot unchanged:** `photracs_tests_ui/snapshot/` has no
   uncommitted changes.
9. **Docs of the photo app:** `photracs_docs/build.sh build` and `check`
   (built and checked with the tools of `cyrodracs_docs`; its check runs
   the drift check over that site's own guide pages too). The check
   resolves every spec reference in the specs of both sites and in the
   code of all repos (`.java`, `.dart`, `.py`, `.sh`, …), but never in the
   migration scripts or the importer's export data, which may not be
   edited. `cyrodracs_docs` and the schema snapshot were checked in step 2.

**`full`** runs `fast` with the small gate in `full`, then the UI tests (suite `ui`; skipped when unchanged)
(`photracs_tests_ui/run.sh`), and checks that the backend log of that run
says `Database migrations: up to date (` and never `lags behind` (`run.sh`
itself does not look at this line), unless it lags only by scripts of the
release gap (step 5). The UI tests run as **two shards at
the same time** (impl-speed GS4, spec `testing.md`): stage A builds
once per shard (lane `ui-build`: `run.sh --build-only`, ports 8181/8282
and 8183/8283, one after the other, as both web builds use
`photracs_frontend`), then the lane `ui` starts
`run.sh --no-build --shard 1/2` and `--shard 2/2 --ports 8183 8283`
together, beside the other lanes of stage B. Each shard has its own database copy, reports folder and
artifacts folder. The shards' counts are added up into the suite `ui`
(one line `ui tests: 174 passed, …`), the line `UI shards: …` names each
shard's counts and time and checks that every test class ran in exactly
one shard, and the backend log of every shard is checked
(`UI backend.log: … (2 shards)`). The lane's logs: `ui-build.log`,
`ui-tests-s1.log`, `ui-tests-s2.log` (both also in `ui-tests.log`) and
`ui-load.log` (load average and free memory every 10 s).
`GATE_UI_SHARDS=1` runs one `run.sh --no-build` (built in stage A). In `full` the docs check is always
strict: `build.sh check --strict` fails on every STALE guide page. An
explicit `--strict` (`full --strict`, the check at the end of a piece of
work) also turns a library or framework that is ahead of its release tag red. During
the work STALE pages are normal (the code changed, the page is re-checked
at the end), so `fast` only lists them, unless you pass `--strict`.

**Test counts** are never compared with fixed numbers, because they grow
with every feature. Each suite must have 0 failed and more than 0 passed
tests, and as many skipped tests as in the newest start record. The suites
of the small gate (`framework`, `flutter`, `demo`) are judged by the small
gate itself.

**`start <name>`** appends a start record to
`parley/projects/cyrodracs/application-framework-separation/start-records.md`
(next to the workspace): the commit of each of the seven repos and whether
it has uncommitted changes, the checksums of both databases, the newest
file in `cyrodracs_db/backups/`, the test counts of the last gate run and
those of the last green small gate (`cyrodracs/.cache/gate.counts`).
Later gates compare their skipped counts with it, and a database checksum
that changed without a migration shows up.

### The small framework gate

`cyrodracs/tools/gate.sh fast` (or `full`) is for work on the framework
alone. It needs six repos: the three framework repos and the three of the
demo app (backend, web app, docs site; {doc}`demo-app`). It runs in two
stages (impl-speed GS5): **prepare**, one after another, step 1 and 2, the
demo's framework install (`cyrodracs_demo/tools/ensure-framework.sh`, when
the demo's tests or browser tests run) and in `full` the demo's UI build
(`ui-tests/run.sh --build-only`, when its browser tests run); a red
install or build stops the gate. Then **run**: steps 3 to 5 as parallel
lanes, the longest first (`demo-ui` with `run.sh --no-build`, `demo`, then
`demo-release`, `flutter`, the docs, the dump ledger). Alone it does both;
`--stage prepare` or `--stage run` does one (the full gate runs prepare in
its stage A and run as one lane of its stage B; run needs the builds of
prepare). It runs:

1. `./mvnw verify` in `cyrodracs`, a Maven reactor (parent `pom.xml`, the
   framework in the module `framework/`): the unit tests of every module,
   counted together over `*/target/surefire-reports`, and the library jar;
   the run also writes the GraphQL schema to a scratch file.
2. That schema must equal
   `cyrodracs_docs/docs/reference/_generated/schema.graphqls`.
3. `flutter test` in `cyrodracs_frontend` (suite `flutter`; skipped when the
   library is unchanged since its last green run).
4. The demo app, the framework's own small application:
   `cyrodracs_demo/tools/ensure-framework.sh` installs the framework when it
   changed and must leave the demo's private switch on (otherwise the demo
   would test the released framework, not your working copy); then
   `./mvnw test` in `cyrodracs_demo` (counted as the suite `demo`). Then
   the demo's release check: `tools/app-release-check.sh cyrodracs_demo
   cyrodracs_demo_frontend cyrodracs_demo/ui-tests`, the same script as in
   the full gate (section "The release check"), offline, JitPack is never
   asked. `full` alone does not make "ahead of the tag" red (the framework
   is ahead of its tag during most work); only an explicit `--strict` does.
   `full` only: the demo's browser tests `cyrodracs_demo/ui-tests/run.sh`
   (suite `demo-ui`; ports 8191/8292, a database built fresh from the
   demo's dump, see {doc}`demo-app`) and the `backend.log` of that run,
   which must say `Database migrations: up to date (`.
   And the demo's dump against the framework's `V` scripts: when the
   migration ledger in `cyrodracs_demo/db/demo.sql` lacks a `V` script the
   framework has, a re-dump is due (`db/demo-db.sh build`, then `dump`).
   Builds still work, as `build` applies the newer scripts, so this is a
   note (SKIP), red only with an explicit `--strict`.
5. `cyrodracs_docs/build.sh build` and `check` (`--strict` with `--strict`
   or `full`). The docs check also reads the photo app's repos and the
   pages of the app docs sites (`photracs_docs`, `cyrodracs_demo_docs`), so
   the small gate needs them too. Then the same build and check for the
   demo's docs site `cyrodracs_demo_docs`.

It keeps its own logs and counts in `cyrodracs/.cache/`. Each suite must
have 0 failed and more than 0 passed tests, and not more skipped tests than
the last green small gate. It writes no start records (`start` refers you
to the full gate). The small gate does not replace the full gate: the
framework's Spring tests run in the demo (step 4), but the photo app's
tests, its web app, importer, databases and UI tests only in the full
gate, so a framework change is finished only when
`photracs/tools/gate.sh full --strict` is green. The full gate runs the small gate as its step 2, so nothing it
checks is repeated there.

### The release check

`cyrodracs/tools/app-release-check.sh <app backend> <app frontend>
[<app ui tests>] [--strict] [--logs DIR] [--keys DIR [--fast]]` checks that an application of
the framework builds on a **released** framework version, as a clone of the
app's repos alone would: without the private switch `.mvn/maven.config`,
without `pubspec_overrides.yaml`. Both gates call it (photracs' full gate
for `photracs`, the small gate for the demo), so the rule is written once.
It works offline: a tag that is not pushed yet counts, and neither JitPack
nor GitHub is asked. Each check prints a line `PASS`, `FAIL` or `SKIP` (a
note); exit 0 means no `FAIL`.

The framework comes in two **shapes**, decided by the root `pom.xml` at the
tag: a single jar (up to v0.1.0; JitPack serves
`com.github.nidwe72:cyrodracs:vX.Y.Z`) or a Maven reactor (from v0.2.0,
`<packaging>pom</packaging>` with `<modules>`; JitPack serves every module
as `com.github.nidwe72.cyrodracs:<artifactId>:vX.Y.Z`: `cyrodracs`,
`cyrodracs-test-support` and, from v0.3.0, `cyrodracs-testkit`).

Frontend (the app's web app on the library):

- `pubspec_overrides.yaml` is not tracked; `pubspec.lock` is tracked, and
  the working tree's lock is not an override build's lock (one that
  records the library as a path).
- The `ref` of the library dependency in the app's `pubspec.yaml` is a tag
  `vX.Y.Z` of the local `cyrodracs_frontend`, and the library's `version:`
  at that tag is `X.Y.Z`.
- The app's committed `pubspec.lock` (or an uncommitted new one, with a
  note) names the library from git with the URL and `ref` of
  `pubspec.yaml` and the tag's commit; its package versions equal the
  tag's `pubspec.lock` (shared packages).
- **Frontend release build:** a copy of the app's working tree (tracked
  and new files, so uncommitted edits count, but no override) with the
  committed lock, the git URL in both files turned into
  `file://…/cyrodracs_frontend`. In it `flutter pub get --offline
  --enforce-lockfile`, `flutter analyze` and `flutter test` must pass, and
  the resolved package versions must equal the tag's lock. This fails when
  the app uses something the released library does not have. A pub cache
  of its own in the log folder reads the packages of `~/.pub-cache` (or
  `PUB_CACHE`) and writes nothing there.
- The library's `lib/`, `pubspec.yaml` and `pubspec.lock` equal the tag;
  else a note, with `--strict` a failure (release a new version first,
  {doc}`howtos`).

Backend (the app's Maven project on the framework jar):

- The private switch `.mvn/maven.config` is not tracked.
- The app's `pom.xml` names `cyrodracs.version` `vX.Y.Z`, the same version
  as the library tag (one framework version), and `cyrodracs.groupId` as
  the tag's shape wants (`com.github.nidwe72` or
  `com.github.nidwe72.cyrodracs`).
- The tag `vX.Y.Z` exists in `cyrodracs`; its root `pom.xml` has version
  `X.Y.Z` and, in a reactor, every module's `<parent><version>` too.
  Before the tag is created (in the piece of work that makes the release)
  the framework's working tree must carry these versions and stands in for
  the tag (a note).
- **Framework ahead of the tag:** `src/main`, `pom.xml`, `jitpack.yml` and,
  for every module at the tag or in the working tree, `<module>/src/main`
  and `<module>/pom.xml` (so `framework/`, `test-support/` and `testkit/`) equal the
  tag, new untracked files included. Else a note naming the first changed
  files, with `--strict` a failure.
- **Backend release build:** in a scratch Maven repository in the log
  folder (`-Dmaven.repo.local`; `~/.m2` is only read, as
  `-Dmaven.repo.local.tail`), offline: the framework at the tag (`git
  archive`) is rewritten to the coordinates JitPack serves and installed.
  For a single jar that is the project's own groupId and version; for a
  reactor every `<groupId>sciens</groupId>` (the reactor's own artifacts,
  the modules' `<parent>` and their dependencies on each other) and the
  root's version and every module's `<parent><version>`. Then a copy of the
  app's working tree, without the switch, is packaged there (`./mvnw
  package -DskipTests`: main and test code compile, test-scope
  dependencies such as `cyrodracs-test-support` resolve) and its boot jar
  must hold `cyrodracs-vX.Y.Z.jar`.

UI tests (only when the third argument names the app's UI-test project, a
repo of its own or a folder of the backend repo; photracs' gate passes
`photracs_tests_ui`, the small gate `cyrodracs_demo/ui-tests`):

- Its private switch `.mvn/maven.config` is not tracked.
- Its `pom.xml` names the same `cyrodracs.groupId` and `cyrodracs.version`
  as the app's backend `pom.xml`, so backend, web app and UI tests name
  one framework version.
- **UI tests release build:** after the backend release build, a copy of
  its working tree without the switch is compiled in the same scratch
  repository (`test-compile`, offline, with the framework's Maven wrapper,
  as the UI tests have none), so against the testkit installed
  from the tag under the release coordinates
  (`com.github.nidwe72.cyrodracs:cyrodracs-testkit:vX.Y.Z`). The browser
  tests themselves run on the local install (`run.sh`).

With `--keys DIR` a green build writes its key (framework, library and app
code, version and tag) to `DIR/release-frontend-<app>.key` and
`DIR/release-backend-<app>.key` (this one also over the UI tests' code); with `--fast` a build whose key is
unchanged is skipped (a note). Logs: `frontend-release.log`,
`backend-release.log`, `ui-tests-release.log` in the log folder. That JitPack really builds the
reactor and names the artifacts this way is only seen after the first push
of a reactor tag; the check imitates it.

### Failing loudly

Two things make a check fail instead of passing silently: the docs tools
(`check_refs.py`, `check_drift.py`) fail when a code folder they should
read is missing (for example when `CYRODRACS_WORKSPACE` points to the wrong
place), both docs sites fail to build and check when the other one's spec
folder is missing (they share one spec index), and a suite that ran no
tests counts as failed.

## The UI tests

The UI tests are a small **smoke set**: what a person would click through
after a change to see that the app still works. Opening lists, filtering,
sorting, paging, opening forms, creating, editing and deleting a record,
the application's name in the app bar, only the tabs {ui}`App` and
{ui}`Admin`, the admin view with its {ui}`Config issues` list, keeping open forms
across a tab switch or a configuration change, tables of children (rows
added in a form, also before the parent is saved), and a delete that is
refused because the record is still referenced. They run against the real backend and the real Flutter
web app, with Playwright for Java and JUnit 5. Each application has its
own: the demo's in `cyrodracs_demo/ui-tests` (`AppLoadsTest`,
`FormWidgetsTest`, `WalkThroughTest`), photracs' in `photracs_tests_ui`
(the full smoke set); both run on the framework's testkit (below).

### The walk-through

One test class, `WalkThroughTest`, is not written per screen: it reads
the menu and the forms from the configuration and visits all of them,
as a person checking the app by hand would.

- **Every list:** open it, compare its total with the backend, check that
  "+" is shown exactly when the view allows adding, open the first row and
  check its form: the view's form opens, every field is there (a field
  behind a visibility rule when its rule shows it), no data binding is
  broken, and no field bound to an attribute of the form's own record is
  locked, unless it is locked on purpose ({ui}`Editable` false or an
  editability rule) or is a display element (`ALERT`, `BADGE`, `CHIP`,
  `CARD`, `STATUS_DOT`, `ScreenConfig.Element.isDisplay`: it only shows
  its value).
- **Every list with "+":** create a record with only the mandatory
  fields, save it, find it in the list, reopen it, compare the values,
  delete it. Fields behind a visibility rule are filled once the form
  shows them: the walker fills what is on the page, waits for the form's
  evaluation to answer, and fills what it has shown, until nothing new
  appears (a new contact in the demo: the kind shows the person's
  fields).
- **Every editable table inside a form that a list opens:** "+" opens the table's
  row form, which has a field for every column of the table; add a row
  with the mandatory fields and delete it again.
- **Every read-only table inside a form that a list opens** (a GRID that
  is not editable, `ScreenConfig.Element.readOnly`): no "+", and none of
  the rows it shows in the first record has an edit or delete icon
  (`WalkThrough.readOnlyGridHasNoActions`).

The values come from `FieldValues` in `testkit`: per element type a
default (a unique text, the number 1, the current year typed into a year
picker, the first option of a select, a
searchable select or a radio group, chosen with `Field.chooseFirst`;
nothing for check boxes and display elements). An
element type without a default fails the walk, so a new type is noticed.
An application adds **hints** (`WalkThroughTest.HINTS`: values that pass
its validity rules; in the demo {val}`QQ` for `countryForm.code`, checked by
{cfg}`countryCodeValid <Expression>`, and {val}`+43 732 1234-5` for
`phoneNumberForm.number`, checked by {cfg}`phoneNumberValid <Expression>`); a hinted field is filled even when optional, and
so is every select or radio group bound to an enum (its first value).

Checks that are known to fail today are listed in
`WalkThroughTest.KNOWN_GAPS` with the reason and when they are fixed. Such
a test runs its other steps and then counts as skipped, so the run stays
green; a listed gap that no longer occurs fails, so the list is cleaned up
with the fix (the demo lists none). The views of the application's test
configuration are walked like its own views; tables of forms that no list
opens are not, and neither are tables a visibility rule may hide. In the
demo these are the tables {cfg}`jobs <DataFormElement>`,
{cfg}`staff <DataFormElement>`, {cfg}`members <DataFormElement>`,
{cfg}`series <DataFormElement>` and {cfg}`registrations <DataFormElement>`
of {cfg}`contactForm <DataForm>` (shown for a person or an organisation,
or while they have rows); no browser test covers them yet. photracs
covers its own with dedicated tests (`ShutterScreensTest`: the option
table of the lens form; `MountsAndFormatsTest`: the adapters table of the
mount form).

A failed step can leave a form or the "Unsaved changes" dialog open, and
every later step would then fail too. Both apps' `WalkThroughTest`
therefore load the app again before the next step after a failure (a
JUnit `TestWatcher` sets a flag, a `@BeforeEach` calls `FlutterUi.open`).

### Running them

The demo's runner `cyrodracs_demo/ui-tests/run.sh` is a copy of photracs'
with the demo's ports (backend 8191, web app 8292) and a database built
fresh from the dump plus `src/test/resources/test-config.sql`; options
`--rebuild`, `--headed`, `--keep-running`, `-- <filter>` (for example
`-- AppLoadsTest`), and the build and port options below (not the shards).
photracs' runner, described in detail below, works on
a copy of its snapshot:

```bash
photracs_tests_ui/run.sh                     # all tests
photracs_tests_ui/run.sh -- CameraListTest   # only matching tests
photracs_tests_ui/run.sh --headed            # watch it: visible browser, pauses, clicks marked red
photracs_tests_ui/run.sh --help              # all options
PHOTRACS_SNAPSHOT=/tmp/trial.db photracs_tests_ui/run.sh   # against a copy of another database
```

The last form tries a new migration before it reaches the snapshot:
apply it to a copy of the snapshot, then run the tests against that copy.

Building and testing can be split, and several runs can test at the same
time on other ports (impl-speed GS3/GS4; the gate uses this for its two
shards):

```bash
photracs_tests_ui/run.sh --build-only                     # build what changed, then exit
photracs_tests_ui/run.sh --build-only --ports 8183 8283   # the web app for backend 8183 too
photracs_tests_ui/run.sh --no-build --shard 1/2 &         # test without building ...
photracs_tests_ui/run.sh --no-build --shard 2/2 --ports 8183 8283 &   # ... at the same time
photracs_tests_ui/run.sh --plan-shards 2                  # rewrite shards.txt from the last times
```

- `--build-only` builds the backend jar, the web app for the given
  backend port, installs the testkit and compiles the tests
  (`mvn test-compile`), each only when needed, and exits.
- `--no-build` builds nothing: it tests with `.cache/` and the compiled
  tests as they are. It refuses (exit 2) when something is missing and
  prints a note when a build is older than the code. Every run, also the
  plain one, tests with `mvn surefire:test`, which compiles nothing, so
  runs at the same time share the compiled tests but nothing else.
- `--ports <backend> <web>` (default 8181 8282): the web app is built for
  its backend URL, so every other backend port has its own build
  `.cache/web-<port>` with its own key.
- `--reports-dir <dir>`: the surefire reports (default
  `suite/target/surefire-reports`, with `--shard k/n`
  `suite/target/surefire-reports-s<k>`); `--run-id <id>` names the
  artifacts folder (a shard adds `-s<k>`, other ports without a shard
  `-p<port>`, `--build-only` `-build`).
- `--shard k/n` runs the classes that `shards.txt` (committed) gives to
  shard k; a class missing there goes to the lightest shard. Inside a
  shard the classes keep their `@Order`. `--plan-shards n` writes the
  file, balanced by the times of the last surefire reports; a line
  `together A B` keeps classes in one shard and is kept by the planner.
- Artifacts of the **last 3 runs** are kept (decision G5 = A), older run
  folders are deleted at the start of a run; the folders of one run id
  (its shards, its build) count as one run, a run still going is never
  deleted. `UI_ARTIFACTS_KEEP=<n>` changes the number (0 keeps all).

The output is a few lines:

```text
UI tests  snapshot migrations 0067 (8fb3049dd898)  framework 74a55e6  photracs e9dca09  web app 2718df4  library a6e9412
artifacts: …/photracs_tests_ui/artifacts/2026-12-23T23-51-00/  reports: …/suite/target/surefire-reports/
PASS 3  FAIL 0  SKIP 0   7 s
```

(with `--shard k/n` a line `shard k/n (ports …): <classes>` too).

A failed test adds its name, the first line of the error with the element
it waited for, and a folder with `screenshot.png` and `trace.zip` (for a
test that runs once per view or table, the folder name adds the number
and the view, e.g. `WalkThroughTest.createReopenDelete[5_cameras]`). The
trace is a step-by-step recording of the test (page, clicks, network);
open it with `npx playwright show-trace <file>` or on
<https://trace.playwright.dev>, which reads the file locally in the
browser. Exit code 0 means all passed, 1 a test failed, 2 the run itself
failed (build, start, database check).

### What photracs' `run.sh` does

The demo's runner does the same with its own jar
(`cyrodracs_demo/target/cyrodracs-demo-*.jar`), web app
(`cyrodracs_demo_frontend`), ports, and a database built by
`db/demo-db.sh build` instead of a copied snapshot.

1. Builds the backend jar and the web app, but only when their code
   changed since the last run (nothing with `--no-build`; only this step
   with `--build-only`). The backend jar is the photo app's
   (`photracs/target/photracs-*.jar`, built with `./mvnw package` in
   `photracs` after `photracs/tools/ensure-framework.sh`); its key covers
   both repos, `cyrodracs` and `photracs` (commit, uncommitted changes and
   new files of each), so a change to the framework alone rebuilds it too,
   and the hash of the installed framework jar. The build goes through
   `cyrodracs/tools/app-jar.sh package`: Maven's `package` without
   `clean` keeps an existing app jar when the app's code is unchanged
   (the framework keeps its version while we work), so the helper first
   deletes an app jar whose `BOOT-INF/lib` framework jar differs from the
   installed one, and after the build checks that the new jar holds
   exactly the installed one (BF1a; the same helper builds the dev apps'
   jars and `db/demo-db.sh add-column`'s).
   The web app is `photracs_frontend`, built on the library
   `cyrodracs_frontend` through the app's git-ignored
   `pubspec_overrides.yaml` (path `../cyrodracs_frontend`). Before the
   build `photracs_frontend/tools/prepare-build.sh` writes that file if it
   is missing (only when the library folder exists), copies the library's
   committed `pubspec.lock` into the app (same package versions as the
   library's tests) and runs `flutter pub get`; after the build
   `prepare-build.sh --restore` puts back the app's own committed lock, so
   `git status` stays clean. The web key covers both
   repos, the override file's content and the build settings:
   `--dart-define=E2E=true` and
   `--dart-define=BACKEND_URL=http://localhost:8181`.
2. Copies the test database `snapshot/photracs.db` into a new temporary
   folder and applies `snapshot/test-config.sql` to the copy (see "The
   test data" below). If the SQL fails, or inserts fewer rows than it
   expects (for example because a type code is unknown), the run stops
   with exit code 2.
3. Starts the backend on port 8181 against that copy, and a static web
   server for the web app on port 8282 (or the ports of `--ports`). The bootstrap database is created
   by the backend in the temporary folder, pointing at the copy;
   `run.sh` checks that before the tests start.
4. Runs the tests (`mvn surefire:test` with the reports folder of this
   run, on the testkit installed from `../cyrodracs`), stops both servers
   and prints the summary. Before that, in step 1 (not with `--no-build`),
   `photracs/tools/ensure-framework.sh` installs the framework with its
   testkit when the framework changed and writes the private switch
   `photracs_tests_ui/.mvn/maven.config`, and `mvn test-compile` compiles
   the tests.

Every run starts from the same data, and the development database is
never touched.

### How the tests find widgets

Flutter web draws the whole app on a canvas; a browser test sees no
buttons or fields in the page. With **semantics** switched on, Flutter
adds a hidden tree of HTML elements that describe the widgets (the tree
screen readers use). The build setting `E2E=true` switches it on at
start-up in the library's `runCyrodracsApp`, which the web app's `main()`
calls.

Widgets the tests need are wrapped with `testId(id, child)` from
`lib/widgets/test_id.dart`. Flutter writes the ID into the hidden tree as
the attribute `flt-semantics-identifier`, and the tests look elements up
by it. The IDs are built from **configuration codes**:

| Test ID | Element |
|---|---|
| `menu.contacts` | the node of the view {cfg}`contacts <ViewNode>` in the navigation tree (in the demo) |
| `grid.contacts` | its grid; `grid.contacts.total` the "(N total)" text |
| `grid.contacts.row.11.name` | the `name` cell of the contact with id 11 ({rec}`Berger, Anna <Contact>`) |
| `grid.contacts.row.11.edit` | its edit button (`.delete` the delete button) |
| `filter.contacts.name`, `sort.contacts.name` | the filter input and the sort toggle of the `name` column |
| `resize.contacts.name` | the drag handle on the right border of the `name` column (not on the last data column) |
| `grid.contacts.add`, `.reload`, `.clearFilters`, `.page.next`, … | the buttons of the list |
| `form.contactForm`, `form.contactForm.save` | the open form {cfg}`contactForm <DataForm>` and its save button |
| `field.contactForm.founded` | a field of that form |
| `field.<form>.<element>.locked`, `.value` | the lock of a field that is not editable, and its value shown as text |
| `field.<form>.<element>.up`, `.down`, `.pick`; `.years`, `.prev`, `.next`, `.decade`, `.year.<yyyy>` | a year picker's arrows and calendar button; its open grid of years, the decade buttons and header, a year (testkit `Field.stepYear`, `pickYear`) |
| `field.<form>.<element>.invalid`, `.unknownType` | the message under a field (validity rule, wrong kind of value, "is mandatory"; the node is missing while the place is empty); the placeholder for an unknown element type |
| `form.<form>.result` | the text under {ui}`Submit` (a save error, or messages of fields the page does not show) |
| `grid.contactForm.addresses…` | a GRID element inside the form `contactForm`, with the same row, filter and button IDs |
| `path.0`, `path.1` | the entries of the editor path above the form |
| `dialog.confirm`, `dialog.cancel` | the buttons of a confirmation dialog |
| `configIssues.item.<i>`, `.none`, `.reload` | the {ui}`Config issues` list of the Admin tab |
| `notice.configChanged`, `.reload` | the notice above open forms after a configuration change, and its {ui}`Reload form` button |
| `grid.deleteError` | the message when deleting a grid row failed |
| `list.deleteError`, `dialog.close` | the dialog when a list refused a delete (row still referenced), and its {ui}`OK` button |
| `field.<form>.<element>.brokenBinding` | a field whose data binding names no attribute |
| `configEditor.editable`, `.editableDottedWarning`, `.add.editable`, `.allowAdd`, `.gridDataForm`, `.gridAllowAdd`, `.contextBinding.target`, `.contextBinding.source`, `.parentReference` | inputs of the config editor for editability, a list view's {ui}`Allow add`, a grid's {ui}`Data Form` and {ui}`Allow add`, context bindings and a grid's parent reference |
| `configEditor.entity` | the config editor's dropdown {ui}`Entity` (data form, entity provider, entity renderer) |
| `expressionEditor.imports` | the import block above the code in the expression editor (served by the backend, query `expressionImports`) |
| `configTree.node.<code>` | a row of the config editor's tree, by the node's code (a collection by its name, e.g. `dataForms`); codes repeat across forms, so the ID is not unique (testkit `TestIds.configTreeNode`) |

Because the IDs come from configuration codes, renaming a code breaks the
tests that use it. That is intended: the codes are part of the app's
interface.

Without semantics the IDs cost nothing, so they are always in the code,
not only in test builds.

Buttons that appear and disappear next to each other in one row (the
"+", clear-filters and reload buttons of a table header) use
`testId(id, child, keyed: true)`. Without a key Flutter reuses one
button's widget for another when a sibling appears, and the browser keeps
the old ID on it: Flutter sends no update when only the identifier of a
semantics node changes.

### Things that behave differently than in a normal web page

`testkit` hides these in its helpers; they matter when you write a new
helper.

- **The grid only builds what is on screen.** Rows that are scrolled
  away, or on another page, have no elements. Tests find a row by
  filtering, not by scrolling.
- **Menu nodes open on double-click**, and Flutter ignores a second click
  that comes less than 40 ms after the first, and one that comes more
  than 300 ms after it. `FlutterUi.doubleTap` clicks twice with the mouse
  on the node's centre, 60 ms apart, and then waits for an effect: a
  GraphQL request or a change in the hidden tree (a list, a page or a
  dialog opens; opening a list waits for its `ViewData` request). When
  nothing happens within 5 s, Flutter took the clicks as two single taps
  (on a busy machine the time between them as Flutter sees it is not
  known to the test), and the pair is repeated, at most three times.
  `EntityForm.back` waits until the form has left the page before the
  next step. Elements without their own click handler are
  marked `pointer-events: none` in the hidden tree, so clicks are forced.
- **A select's list must be fully closed before the next click.** While
  its closing animation runs, the form ignores the scroll that a click on
  a field below the window needs, and the click lands on whatever is drawn
  at that place. `Field.choose` and `Field.chooseFirst` wait for the list
  to go and for its 300 ms closing animation; a radio button is clicked
  again until it is checked. The items of an open list can appear a
  frame before their texts, so `Field.chooseFirst` waits until every
  item has its label.
- **An element cut by the window's lower edge reports only its visible
  strip.** Flutter clips the hidden element to the window, so a click
  "into view" can land beside the widget (the delete icon of a new row in
  a table at the end of a long form). `FormGrid.deleteRow` first scrolls
  the form with the mouse wheel until the icon sits well inside the
  window (`FlutterUi.scrollIntoWindow`). `EntityForm.save` brings the
  save button of a form that ends below the window into it (photracs'
  lens form, since its lens notes table), where Playwright's own "scroll
  into view" reports the button outside the viewport. It turns the wheel
  beside the form, not over it, because a table in the form takes the
  wheel for itself, and stops as soon as the button is inside the window
  or no longer moves (the form's end).
- **A node of the navigation tree below the window must be scrolled in
  with the wheel.** A forced click on a node outside the window scrolls
  the semantics DOM instead of Flutter's list, after which every node
  sits one row off and taps open the wrong list for the rest of the
  class. `EntityList.open` therefore first wheels the tree until the node
  lies inside the window (`FlutterUi.scrollMenuIntoWindow`; a long menu
  pushes the test views at its end, such as the demo's group
  {ui}`Framework tests` after its 20 lists, to the window's lower edge).
  A node far below the window is not even in the page: Flutter
  builds the list only near the window, so `FlutterUi.menuNode` first
  wheels the tree down until the node exists, and up again when it is
  not below: once the tree was wheeled to its end, the nodes at its top
  are gone from the page too.
- **A number column is a poor way to find a new record.** Its filter is a
  range, and "from 50" matches every larger value too, so the
  walk-through finds a new record by a text column or by a chosen
  reference: first the reference's own column, whose filter offers
  candidates (`EntityList.chooseFilter` takes the one with the option's
  text, as in the demo's list of registrations by its event), then a text
  column of the referenced record; a column that is a reference itself is
  never filtered as text.
- **Typing goes through the keyboard.** The test clicks the field, selects
  all and types. Setting the value of the hidden input directly does not
  always reach Flutter.
- **The focused field is `document.activeElement`**, an `<input>` inside
  the element with the field's ID; `FlutterUi.focusedInput` reads its ID,
  text and cursor.
- **A column is resized with the mouse.** The handle has no click
  handler; the helper presses the mouse on it, moves in steps and lets go.
- **A text field's value is only in the page while it has focus.**
  `Field.value()` focuses it first. A field that is not editable has no
  input; `Field.value()` recognises it by its `.locked` ID and reads the
  text under `.value`. A searchable select opens its list on focus, so
  `Field.value()` closes it again with Escape.
- **A cell's text appears twice** (the cell and its tooltip); the helpers
  return it once.
- **Plain texts are merged into their parent's label.** The list header,
  for example, is one element labelled "All contacts / (… total) / Page 1 of …".
  A text a test needs gets its own ID, like `grid.contacts.total`.

### The test data

**The demo** has no test database file: every run builds one from the
dump `cyrodracs_demo/db/demo.sql` (`db/demo-db.sh build`), the source of
the dev database too, and applies `src/test/resources/test-config.sql`.
That file adds what the demo's own screens do not show, under the group
{ui}`Framework tests` (`tTests`): more field types (`tFieldsList`,
`tFields`), a menu six levels deep (`tMenu` > `tLevel2` … `tLevel5`) and a
filter six groups deep (`tDeepFilter`, list `tDeepFilterList`), both for
trees of any depth, a list on a provider
with a filter expression (`tExpressionProviderList`), a list and a form
whose labels must read the same everywhere (`tLabelList`, `tLabels`), and
forms that pin known gaps (`tFilterValues` among others). Its rows use ids from 100000
up. The backend tests and the browser tests use the same two files.


**photracs:** `snapshot/photracs.db` is the one test database, committed in git: the
configuration (which defines the screens) and the camera data. It started
as a copy of the development database and is no longer copied from it:
every change of the database goes into the development database and the
snapshot alike, as a numbered migration script (see {doc}`howtos`, "Write
and apply a database migration"). `run.sh` prints the snapshot's
migration head. A test that fails after such a change is either a
regression or needs adjusting to the new screens.

On top of the snapshot, `snapshot/test-config.sql` adds test forms and
views for what the photo app itself does not use (more field types, a
dotted binding, a 5-level menu under the group "E2E Tests", tables of
children by parent reference in `e2eParentForm`, `e2eMappingForm` and
`e2eMountForm`, a radio group bound to an enum in `e2eLensFields`,
validity rules on lens models in `e2eValidity`, with a table of such rows
in `e2eValidityParent`; the lists {ui}`E2E Validity` and
{ui}`E2E Validity producers` open them; the focal rules (a hidden and a
locked field) on lenses in `e2eLensValidity`, opened by the list
{ui}`E2E Lens validity`; two year pickers on lens models
in `e2eYearPicker`, opened by the list {ui}`E2E Year picker`).
`run.sh`
applies it to the temporary copy before the backend starts; your
development database never contains it. The file uses ids from 100000
up, deletes that range first, and looks types up by name.

The backend tests of `photracs` (`./mvnw test`) work the same way: before any test
runs, `TestDatabaseSession` copies the one test database, the UI-test
snapshot `photracs_tests_ui/snapshot/photracs.db`, into a temporary folder,
applies the same `test-config.sql`, and points the tests at the copy. The
snapshot is never written; the temporary folder is deleted when the test
JVM exits. `TestDatabaseSession` is a JUnit `LauncherSessionListener`,
registered in `photracs/src/test/resources/META-INF/services/`, so it runs
once per test run, before any Spring context starts. The two input files
are the system properties `test.db.source` and `test.config.sql`, set by
the surefire configuration in `photracs/pom.xml`. The photo app's tests
that read the snapshot itself find it with the app-side helper
`photracs.testsupport.Snapshot` (in the workspace by `Workspace`, see
"Find the workspace from a script or test" in the how-tos).

These helpers come from the framework repo, for any application: the
module `cyrodracs/test-support/` (artifact `cyrodracs-test-support`,
package `sciens.cyrodracs.testsupport`, released with the framework in the
same version), which photracs uses as a test-scope dependency. It holds:

- `Workspace`: the workspace rule, as above.
- `TestDatabaseSession`, without any default: the application names its
  test database by system properties, either `test.db.source` (a database
  file to copy) or `test.db.build` (a command that builds it, split at
  blanks, `{db}` standing for the target file, e.g.
  `db/demo-db.sh build {db}`; a failing command stops the run with its
  output), plus an optional `test.config.sql` with the same row-count check.
  It writes the database into a temporary folder and sets
  `app.default-db.url` and `app.bootstrap.path`. The jar registers no
  listener: each application lists the class in its own
  `src/test/resources/META-INF/services/org.junit.platform.launcher.LauncherSessionListener`.
- `FrameworkSwitchOnCheck.assertSwitchedOn(context, entityTypes,
  repositories)`: the check that `@EnableCyrodracs` switched the framework
  on once (packages registered once, the expected number of entity types
  and Spring Data repositories, one data source, the framework's own
  GraphQL source), with the application's counts as parameters. photracs'
  context test `PhotracsApplicationTests` calls it with 45 entity types
  and 48 repositories, the demo's context tests (`DemoApplicationTests`,
  `EnableCyrodracsTest`, `EnableCyrodracsAloneTest`) with 10 and 3.

Tests check facts that do not change with ordinary data entry (in the
demo "contact 11 is Berger, Anna, born 1990-04-01", from the seed facts
in the dump's header; in photracs "camera 214 is the Nikon F2S from
1973-01"), or they ask the backend for the
expected value (`GraphQl.query(...)`) and compare it with the screen: the
total of a list, the rows of a page, the sort order. Tests that change
data create their own record with a unique name (photracs `e2e-<time>`,
the walk-through `walk-<n>`) and only edit and delete that one; they run
last.

## Writing a UI test

A shortened excerpt of the demo's `AppLoadsTest`: it asks the backend
for the expected value and compares it with the screen.

```java
@UiTest                 // browser, trace on failure, Page parameters
@Order(1)               // read-only classes first; data-changing ones last
@TestInstance(TestInstance.Lifecycle.PER_CLASS)
class AppLoadsTest {

    @BeforeAll
    void openApp(Page page) {
        FlutterUi.open(page);
    }

    @Test
    @Order(3)
    void contactListShowsTheSeed(Page page) {
        JsonObject viewData = GraphQl.query("""
                query ($code: String!) {
                  viewData(viewNodeCode: $code, page: 0, size: 10) { items totalCount }
                }""", Map.of("code", "contacts")).getAsJsonObject("viewData");
        assertEquals(40, viewData.get("totalCount").getAsInt(), "canary: not the seed of the dump, wrong DB?");
        JsonObject first = viewData.getAsJsonArray("items").get(0).getAsJsonObject();
        EntityList contacts = EntityList.open(page, "contacts");
        assertEquals(first.get("name").getAsString(), contacts.cellText(first.get("id").getAsInt(), "name"));
    }
}
```

photracs' `CameraListTest` shows the filter helpers the same way
(`cameras.filter("name", "Nikon F2S")`, then `rowIds` and `cellText`).

The classes in `testkit` (package `cyrodracs.testkit`) know nothing about
an application; they work for any application built on cyrodracs. The
testkit is a module of the framework repo, `cyrodracs/testkit/` (artifact
`cyrodracs-testkit`, released with the framework in the same version; an
app's UI tests use it with test scope). It keeps its own versions, not the
ones Spring Boot manages for the framework: JUnit 5.12.2, Gson 2.13.1,
Playwright 1.65.2 (`./mvnw -pl testkit dependency:tree` in `cyrodracs`
shows them). The photo app's UI tests in `photracs_tests_ui` name the
released testkit in their `pom.xml`
(`com.github.nidwe72.cyrodracs:cyrodracs-testkit:vX.Y.Z`, the same version
as `photracs/pom.xml`; the demo's `cyrodracs_demo/ui-tests/pom.xml` the
same); their own private switch
`photracs_tests_ui/.mvn/maven.config`, written by
`photracs/tools/ensure-framework.sh` (which `run.sh` calls), makes them use
the testkit installed from `../cyrodracs` instead. A testkit change
therefore reaches the photo app's UI tests at once locally, and through
a release on GitHub.

| Class | For |
|---|---|
| `UiTest` | marks a test class: one browser per class, trace and screenshot kept only for failed tests |
| `FlutterUi` | open the app, double tap, wait for a GraphQL operation (returns the response body), wait for a form's checks (`waitForChecks`, `waitForFormChecked`, `waitForNoChecks`), type, read text |
| `EntityList` | an entity list: open, total, filter, sort, pages, reload, row IDs, cells, add, edit, delete, a refused delete (`deleteRefused`); `focusFilter` + `typeSlowly` type into a filter one key at a time and check after each key that the filter kept focus, text and cursor; `dragColumnBorder` and `columnWidth` resize a column and read its width (the same four on `FormGrid`) |
| `EntityForm`, `Field`, `FormGrid` | an open form: field values (also of locked fields, `Field.isLocked`), typing, choosing in a select (in a searchable select `Field.choose` types the option text up to its first " (" as search term, or the term given, and chooses with the arrow keys and Enter: with semantics on, a click on a candidate would reopen the list), `Field.chooseFirst` picks the first option of any choice field; check boxes and toggles (`Field.isChecked`, `Field.toggle`), sliders (`Field.sliderValue`, `Field.slideTo`), ratings (`Field.stars`, `Field.rate`) and the date and time pickers (`Field.pickerText`, `Field.pickDay`, `Field.pickTime`, `Field.pickDayAndTime`, `Field.clearPicker`, through the picker's dialog like a user); saving (`EntityForm.save` waits until the form has checked and saved and returns the save's response, with the new record's id); GRID elements: rows, opening a saved row in its form (`FormGrid.edit`), pending rows, "+" (`FormGrid.add`), deleting a row, and keeping a child row as pending (`EntityForm.keepAsPending`); validity messages: `Field.message` (the text under a field), `Field.focusAndWaitForCheck` (leave the field that has the focus and wait for the check it starts), `EntityForm.saveBlocked` (Submit that the check must stop), `EntityForm.result`, `EntityForm.discard` (back to the list, discarding changes) |
| `GraphQl` | expected values from the backend |
| `ScreenConfig` | the views (all menu levels), forms, elements and table columns of the configuration, read through GraphQL |
| `WalkThrough`, `FieldValues`, `KnownGaps` | the walk-through: its steps, the values it enters, and the application's known gaps (a test meeting one ends as skipped) |
| `TestIds` | builds the test IDs; it must match `testId()` calls in the frontend |

Wait for what the app does, never for a fixed time. In a form the
helpers wait for the form's **"checking" marker**: a hidden semantics
node whose test ID is `form.<form>.checking` while the form checks,
evaluates, loads or saves, and `form.<form>.checked.<n>` afterwards, n
counting the checks that have ended. `FlutterUi.waitForChecks(page,
form, orGone, action)` reads n, runs the action and waits for a larger n
with no check in flight (a form being opened: until it is open and its
first evaluation has answered; with `orGone`, also until the form has
left the page, as after a save); `waitForNoChecks` waits until no form
checks. `EntityList.edit`, `FormGrid.edit`, `EntityForm.save` and
`saveBlocked`, `Field.focusAndWaitForCheck` and the walk-through use it.
The count is there because a menu or dialog on top hides the form's
nodes and a check may answer before the next frame: n still tells that
it ran. In a list the helpers wait for the GraphQL response a click
causes (`ViewData` for a list, `GridData` for a form's table,
`DeleteViewEntity`, `DeleteGridEntity`). Then they wait for three
animation frames, in which the app draws the answer.
After a wheel turn the helpers wait for the frames that draw the
scrolled view, after a click into a text field until the focus is there
and for the frames in which Flutter starts editing; `Field.fill` also
checks that the focus landed in its own field, and clicks again (at most
three times, closing a menu the click opened) when it went elsewhere. On a busy machine
frames come slower, and so do the waits; a pause of fixed length would
just become too short. Only where Flutter or the app follows a timer
without anything visible at its end is there a pause, as a named
constant that cites the timer: the 300 ms closing animation of a plain
select's list (`Field.MENU_CLOSE_MS`), the 150 ms after which a
searchable select resets its text (`Field.SEARCH_LIST_CLOSE_MS`), and
the gaps of a double tap.

When a wait times out, the failure message says what the screen showed
then: the open form, the lists and tables, a dialog, the first texts
outside the menu, the GraphQL requests still waiting, and the last
error the server answered with. For example:

```text
Timeout 2000ms exceeded.
  Call log:
  waiting for getByTestId("no.such.id") to be visible
  screen: form contactForm; lists/tables contactForm.addresses, contactForm.phones, …; 2 breadcrumb steps; texts [App | Admin | All contacts | kind * | PERSON | ORGANISATION | …]
  last server error: ProbeBroken: Validation error (FieldUndefined@[noSuchField]) : Field 'noSuchField' in type 'Query' is undefined
```

(A line `open GraphQL requests: …` follows the screen when requests are
still waiting. `run.sh` prints the first line; the rest is in the
surefire report.)

A new widget the tests need: wrap it with `testId(...)` in the frontend,
add the ID to `TestIds` and, if it belongs on a main screen, to
`TestIdsTest`, which checks that the expected IDs are present.

### What the frontend must keep for the tests

The UI tests rely on a few names in the frontend. Changing one of them
breaks the tests, so treat them as an interface:

- **The form's "checking" marker** (`lib/widgets/checking_marker.dart`,
  test IDs `form.<form>.checking` and `form.<form>.checked.<n>`): the
  testkit's form helpers wait on it.
- **GraphQL operation names** the testkit and the tests wait for
  (`FlutterUi.waitForGraphQl`, `waitForGraphQlContaining`):
  `ViewData`, `LoadFormData`, `SaveFormData`, `CheckDataForm`, `Evaluate`,
  `GridData`, `DeleteViewEntity`, `DeleteGridEntity`, `ConfigIssues`,
  `EntityTypeNames` (the config editor's entity types),
  `ExpressionImports` (the expression editor's import block), and
  any request containing `Candidates` (the options of a searchable select).
- **Tab labels** {ui}`App` and {ui}`Admin`, and inside {ui}`Admin`
  {ui}`Config editor` and {ui}`Config issues`, found by their role and
  exact name.
- **The application's name** from the query `appInfo` as visible text in
  the app bar and as the browser tab's title (`AppLoadsTest`).
- **Test IDs** built from configuration codes, as in the table in "How the
  tests find widgets" above.

### Order of commits when a change spans several repos

Commit the code repos first (backend `cyrodracs` and `photracs`, frontend
`cyrodracs_frontend` and `photracs_frontend`, UI tests `photracs_tests_ui`),
the docs last (`photracs_docs`, `cyrodracs_docs`): in
`cyrodracs_docs` mark the re-checked guide pages with `./build.sh verified
<page>` after the code commits, so they point at those commits. Then run
`photracs/tools/gate.sh full --strict` (see "The gate" above) before the
docs commit.

A guide page is marked verified only after its code was read again. One
exception: a covered file that only **moved**. After the code commits,
`cyrodracs_docs/build.sh moved` looks at every guide page whose covered
file or folder no longer exists, finds the new place with git's rename
detection in the same repo, or in another repo through the list
`CROSS_MOVES` in `tools/check_drift.py` (the repo split moved
`cyrodracs:photracs/…` to `photracs:…`), and rewrites `covers:` to it. If the content is
byte-identical apart from the `package` line of a Java file, and no other
covered file of that repo changed, it also sets the page's `verified`
commit for that repo to HEAD. Everything else stays STALE for a re-read:
a moved file that was also edited (a changed `import` line counts), a
moved folder with a new file, or a deleted file (an error, as before). Run
`build.sh moved` before `build.sh check`; the tool's own tests run with
`build.sh test`.

## Backend tests and expressions

Expressions may only run inside a read-only transaction; otherwise
{cls}`InjectableExecutor` refuses with "may only run in a read-only
transaction". Backend tests that run expressions therefore do the same as
the framework code:

- Spring tests that call the expression code directly mark the test
  method `@Transactional(readOnly = true)` (for example
  `VisibilityEvaluationEndToEndTest`).
- Unit tests of the expression runner without Spring call
  `ReadOnlyTx.begin()` / `ReadOnlyTx.end()`
  (`src/test/java/sciens/cyrodracs/expression/ReadOnlyTx.java`), which
  marks the test thread as being inside a read-only transaction.

### Tests that guard the stored configuration and the schema

Expressions and the schema live in the database, so the Java compiler
does not see when a change breaks them. Three backend tests do.
`StoredExpressionsCompileTest` and `SchemaDriftTest` exist twice: the
framework's version runs in the demo (`cyrodracs_demo/src/test`, package
`sciens.cyrodracs`) on the demo's configuration and its dump, and photracs
keeps an app-side guard of the same name in `photracs.guards` on its own
configuration and snapshot. The same holds for `EntityTypeRegistryTest`,
`EntityTypeNamesQueryTest`, `FrontendOperationsTest`,
`MigrationsAppliedTest`, `SeederTypesMatchSnapshotTest` and
`TestDatabaseSessionTest`: the framework part in the demo, what only the
photo app has (its 45 entity types, its A migration scripts, its
snapshot, its web app's documents) in `photracs.guards`.

- `StoredExpressionsCompileTest` compiles every stored injectable
  expression body (the application's and those of its `test-config.sql`) with
  {cls}`CompileCheckService` (with the imports of the running backend, so
  the model package comes from the setting), so a renamed or removed getter
  fails here. Expression bodies name app classes by their simple names; a
  full class name would break when the classes move.
  It also compares the issues of {cls}`ConfigIntegrityChecker` with a
  short allow-list (in photracs one warning of a test view, in the demo
  the two issues its test configuration raises on purpose).
- `FormRulesRunTest` runs every validity, visibility and editability
  rule of every photo app form on one stored record. A body that casts
  the record to the wrong entity class compiles; it fails only when it
  runs.
- `SchemaDriftTest` in photracs compares the tables and columns of the
  snapshot with the test copy after the backend started (a column that
  `ddl-auto=update` added means a migration script is missing), and checks
  that every index and unique constraint the entities declare exists in
  the snapshot. Declared constraints that are missing on purpose are on
  its allow-list. The demo's version checks its dump instead (the demo
  runs with `ddl-auto=none`): every table and column the entities map
  exists in the database built from the dump, and so does every declared
  index and unique constraint.

The line between framework and photo app is first kept by the build: the
framework project does not depend on the photo app, so framework code
cannot use its classes. `FrameworkBoundaryTest` (framework unit test, a
plain file scan) also catches names in comments and strings: the
framework's sources hold no `photracs` folder, no framework main file may
name the model package `photracs.model`, `photracs` or the model
package's former name `sciens.cyrodracs.camera`, and no framework unit test
may name either model package. A new framework test that needs a Spring
context belongs in `cyrodracs_demo/src/test/java/sciens/cyrodracs…`, on
the demo's model; a test of the demo's own model in
`cyrodracs_demo/src/test/java/demo`; a test that needs camera entities in
`photracs/src/test`, under `photracs.model`.

A `@SpringBootTest` finds the `@SpringBootConfiguration` by walking up
its own package. All of photracs' tests live in `photracs…`
(`photracs.model`, `photracs.guards`) and start the application's
`PhotracsApplication` (`PhotracsApplicationTests` checks that context),
on the temporary database copy; photracs has no test below
`sciens.cyrodracs` and no test-only boot class, and
`photracs.guards.PackageBoundaryTest` fails when a photracs source file
declares a package outside `photracs…`. The demo `cyrodracs_demo` has two
boot classes: `demo.DemoApplication` for its own tests and the test-only
`CyrodracsTestApplication` below `sciens.cyrodracs`, which like an
application switches the framework on with `@EnableCyrodracs` and gets
the model package from the setting; the
framework tests that need only an application, not its model, run
there: `AppInfoQueryTest`, `ExpressionImportsQueryTest`,
`SchemaFrameworkOnlyTest`, `EnableCyrodracsTest` (the framework package
registered twice gives single beans), the framework halves of the split
tests above and `EnableCyrodracsAloneTest` (a boot class outside both
packages, a third context). The framework tests that photracs ran on the
camera model moved to the demo in five batches, rewritten on the demo's
forms: `CompileCheckServiceTest`,
`ConfigEditorBackendTest`, `ConfigSafetyNetTest`,
`EntityTypeNameCheckTest` and `GuideFindingsTest` (batch 1),
`FormValuesEndToEndTest`, `EditabilityTest`, `ValidityRuleTest`,
`VisibilityEvaluationEndToEndTest`, `YearPickerTypeTest` and
`EnumOptionsTest` (batch 2), `GridSurfaceResolverTest`,
`GridDataEndToEndTest`, `GridRowFormTest`, `ParentReferenceTest`,
`PendingChildrenSaveTest` and `ReadOnlyGridTest` (batch 3),
`FilteredEntitySelectEndToEndTest`, `LockedSelectEvaluationTest`,
`SearchableSelectTest` and `PickerCandidatesEndToEndTest` (batch 4),
`ListFilterAndSortTest`, `ListViewExpressionFilterTest`,
`EnumValuesServiceTest`, `DeleteGuardTest`, `ViewNodeAllowAddTest` and
`PendingDotPathResolverServiceTest` (batch 5). The photo app's own data
those tests used to check (producer labels, mount and camera counts, the
filtered producer views, referrers, market segments, mount inventors)
stays checked in photracs by the guard `PhotoAppDataTest`. See {doc}`demo-app`,
"Framework tests in the demo".
`SchemaSnapshotTest` (framework unit test) writes the GraphQL schema for
the API reference; `SchemaFrameworkOnlyTest` (in `cyrodracs_demo/src/test`)
checks that the schema is framework-only: no type, field or argument has
the simple name of a class of the model package (setting
`cyrodracs.app.model-package`).

### Contract tests between frontend and backend

Two tests keep the web app framework-only and in step with the backend:

- `FrontendOperationsTest` (backend, `graphql` package, no Spring; in the
  demo) reads every Dart file in `cyrodracs_frontend/lib` (the library)
  and `cyrodracs_demo_frontend/lib` (the demo's web app) of the workspace
  (photracs' guard of the same name reads `photracs_frontend/lib`, today
  without a document of its own; see "Find
  the workspace from a script or test" in the how-tos; a missing repo
  fails the test; it checks the library's working copy, not the release
  tag the web app names in its `pubspec.yaml`), takes each string literal that starts with `query`,
  `mutation` or a selection set as a GraphQL document, appends the
  fragment constant `_appConfigFields` where the document uses
  `...AppConfigFields`, and validates the document against the schema the
  backend generates. A field the schema lacks would make GraphQL reject
  the whole request in the running app, while the frontend's widget tests
  would not notice (their fake link answers any operation). The test also
  compares the number of documents with the count written in it: when you
  add or remove a document, check that the test found it and change the
  number. A document built with a Dart interpolation (other than
  `$_appConfigFields`) cannot be checked and fails the test; pass values
  as GraphQL variables instead.
- `test/boundary_test.dart` (frontend) scans `lib/**/*.dart`, skipping
  comment lines, and fails on `sciens.cyrodracs.camera`, `photracs` or a
  string literal starting with `CAMERA_`. Names of the application come
  from the backend (`entityTypeNames`, `expressionImports`, `appInfo`).
  Test fixtures under `test/` may still use the photo app's configuration.
  A second test fails on a `main()` in `lib/`: the library is started by
  an application (`runCyrodracsApp`).
- `test/core/core_imports_test.dart` (frontend) keeps the library's core
  folder `lib/core/` pure Dart: it fails on an import or export of
  `package:flutter`, `dart:ui`, `package:flutter_test`, a GraphQL library
  or any library file outside `lib/core/`. The core's own tests live in
  `test/core/` and run with the library's `flutter test`.

## Testing forms without a backend

Form behaviour (which value a field shows, what it sends, when it
re-evaluates) is tested with Flutter widget tests, which run in seconds
and need no backend. Two helpers in `cyrodracs_frontend/test/support`:

- `fake_graphql.dart`: `installFakeGraphQl(handler)` points both GraphQL
  clients of the app (`graphqlClient` and the one in `AppConfigService`)
  at a fake link. The handler gets the operation name and variables
  (`Evaluate`, `SaveFormData`, …) and returns the `data` map; the link
  records every call for assertions (name, variables and the document as
  the client prints it). Its `delay` (set on the returned
  link) lets an answer take a while, to test answers that arrive out of
  order.
- `form_harness.dart`: `pumpForm(tester, [element(...), ...])` renders a
  `FormRendererView` for the given elements (JSON as the app receives
  it, read as a `DataForm` and handed to the renderer as its form
  description), with optional initial values, entity id, `onGridAction`,
`onGridDelete`, context bindings, `onBaselineReady`, the `touched`
set, an application's widget registry (`widgets:`) and a hook that changes
the description before the renderer gets it (`describe:`) (a test without an entity id is a new record: it sends only the
touched and bound fields, see `test/widgets/new_record_test.dart`).
`element(...)` makes
  a field editable unless its binding is dotted, as the configuration
  does for existing elements.
- `finders.dart`: `byTestId(id)` finds a widget wrapped with `testId`.
- `app_harness.dart`: `pumpApp(tester)` renders the whole `AppView` (menu,
  list, editor stack) on a fake backend (`AppBackend`) that answers every
  operation the screens send from in-memory data
  (`test/fixtures/events_app.dart`: a list of events, the event form with a
  dependent select and a table of registrations) and records each save;
  like the server, its first evaluation of a form gives every editable
  entity select its options;
  helpers open menus and forms, type, choose and read the editor path. The
  editor-stack and filtered-select tests (`editor_stack_app_test.dart`,
  `filtered_select_app_test.dart`) pin today's behaviour on it, including
  the exact GraphQL calls.
- `budget_form.dart`: `pumpBudgetForm(tester)` renders a form with 40
  fields and a table of 200 rows, for checks of how much a keystroke redraws.
  `test/widgets/budget_rebuild_test.dart` counts every widget Flutter
  builds after one keystroke (`debugOnRebuildDirtyWidget`), filed under
  the nearest test ID: only the changed field may rebuild, nothing of the
  table or the rest of the form, and nothing in the next frame.

`test/widgets/form_ids_words_test.dart` renders a sample form with every
element type and compares all test IDs and visible words with
`test/fixtures/form_ids_words.json`; after an intended change the file is
written anew with `flutter test --dart-define=UPDATE_FIXTURES=true
test/widgets/form_ids_words_test.dart` and committed with the change.

`test/widgets/form_calls_test.dart` runs two sessions (the app screen:
open, change, a row's form, delete a row, save, a new record with a
pending row; a form on its own with a searchable select) and compares
every GraphQL call (operation, printed document, variables, order) with
`test/fixtures/form_calls.json`. A change to a call needs a testkit
change in the same release; the file is written anew with
`RECORD_FORM_CALLS=1 flutter test test/widgets/form_calls_test.dart`.

`test/widgets/form_field_types_test.dart` renders every element type once;
a new element type is added to its list `simpleTypes`.

```dart
testWidgets('number field shows its stored value', (tester) async {
  await pumpForm(tester, [element('weight', 'inputNumber')],
      initialValues: {'weight': 12});
  expect(find.text('12'), findsOneWidget);
});
```

Use the UI tests for what needs the whole system (backend queries,
navigation, saving for real), widget tests for everything a single form
decides on its own.

### Golden tests: pictures of the widgets

`test/goldens/gallery_golden_test.dart` draws the widget gallery
(`lib/gallery/widget_gallery.dart`, the {ui}`Widgets` sub-tab of
{ui}`Admin`) in the app's light theme and compares a picture of every
gallery entry with a stored one, pixel for pixel. The pictures live in
`test/goldens/gallery/`, one PNG per entry, named after its test ID
(`gallery.date.png`); a display widget has one picture per tone
(`gallery.alert.warning.png`). They run with the library's `flutter test`
(tag `golden`) and take about two seconds.

The test draws with real fonts, bundled in `test/goldens/fonts/` with
their licences (`README.md` there): Roboto and Material Icons (copies
from the Flutter SDK, so the pictures do not change with the SDK's font
cache, and a fresh clone needs nothing else) and Cousine for the family
`monospace`. The fonts are loaded in this one test file only; every other
widget test keeps Flutter's test font, whose letters are boxes. Text
styles that the theme leaves without a family get Roboto, the default
font of the web app.

- **After an intended change** to how a widget looks (a colour token, a
  padding, a new gallery entry), write the pictures anew and commit them
  with the change:

  ```bash
  cd cyrodracs_frontend
  flutter test --update-goldens test/goldens/
  ```

  Look at the changed PNGs before committing (`git diff --stat`, an image
  viewer): only the widgets you meant may differ. A new gallery entry also
  raises the count the test checks (a new entry without a picture fails).
- **When a golden fails** without an intended change, the test writes the
  stored picture, the new one and their difference to
  `test/goldens/failures/` (ignored by git). Open them to see what moved.
- **A font or platform difference.** The pictures are made on Linux with
  the bundled fonts. Another operating system or a new Flutter version
  can draw text a pixel differently, so every picture with text fails
  although nothing changed. On macOS or Windows run the other tests with
  `flutter test --exclude-tags golden` and leave the pictures to Linux.
  After a Flutter upgrade, write the pictures anew on Linux, check that
  only the text's edges changed, and commit them as their own commit
  ("goldens for Flutter x.y").
