---
area: infrastructure
status: in-progress
topic: "UI tests (Playwright for Java): test layers, test IDs, runner, test data"
status_note: "T9.1–T9.5 done (infrastructure, one green test); next T9.6 test IDs"
---

# UI Tests Specification

## T1 Goal and scope

A small, repeatable suite of **UI tests** that clicks through the core
functions of an application built on cyrodracs, using the real backend,
the real Flutter web frontend and a copy of the application's database.

- **What it is for:** after a change, one command tells whether the app
  still works the way a person would check it by hand. The bug-fix track
  that follows uses it for regression tests where a bug shows only in
  the UI.
- **Token-lean:** an AI assistant runs one command and reads a summary of
  a few lines. Traces, screenshots and logs are written to files, and
  only read when something failed.
- **Out of scope for now:** visual comparison (screenshots as expected
  results), performance tests, the expression editor dialog (`re_editor`
  draws its own text, so it is not reachable through semantics).

The first application tested is the photo/camera app. It will later move
to its own repository **`photracs`**; the framework stays `cyrodracs`. A
generic framework demo application with standard use cases is planned
later (see `specifications.md`). The UI-test repository is laid out for
that split from the start (T3).

## T2 Test layers and where a test belongs

| Layer | Where | Tests | Speed |
|---|---|---|---|
| Backend unit + integration | `cyrodracs/src/test` (JUnit 5, Spring context, test DB) | config → schema → query/mutation → data; expressions; caches | fast |
| Frontend unit + widget | `cyrodracs_frontend/test` (`flutter test`, no backend) | pure Dart logic: config parsing, value mapping, visibility | fast |
| UI tests | `photracs_tests_ui` (Playwright for Java) | core functions end to end: browser → Flutter → GraphQL → backend → DB | slow |

- **Rule of thumb:** test a behaviour on the lowest layer where it can go
  wrong. The border is decided **per use case**, not by a fixed rule.
- **The UI suite is one smoke set:** the app's core functions, roughly
  what a person would click through for a quick manual check. 5–15 flows
  (T7). There is no second, larger UI suite.
- Unit and integration tests stay in the repository of the code they
  test; only the UI tests get their own repository.
- Each fix from the bug list gets a regression test on the layer where
  the bug shows.

## T3 Repository `photracs_tests_ui`

Sibling of the other repositories in the workspace
(`~/development/cyrodracs/photracs_tests_ui`). Maven parent with two
modules, so the compiler enforces the framework/application boundary:

```text
photracs_tests_ui/
  pom.xml              parent: Java 17, Playwright for Java, JUnit 5
  testkit/             framework part, package cyrodracs.testkit
                       - JUnit extension (browser, context, trace on failure)
                       - helpers built on the test-ID scheme (T4)
                       - must not reference anything photracs-specific
  suite/               photo-app tests, package photracs.tests.ui
                       - depends on testkit
  snapshot/
    photracs.db        test data (T6)
    snapshot.txt       where it came from
  run.sh               the one command (T5)
  README.md
```

- `testkit` later moves to the framework (its own repo or a module of
  `cyrodracs`) and is reused by the demo application's tests;
  `photracs_tests_ui` then depends on it. That is a move, not a rewrite.
- Until the framework/application split, the backend and frontend are
  built from `cyrodracs` and `cyrodracs_frontend`; `run.sh` finds them
  through the workspace folder (`..`), not through absolute paths.
- Browser: the installed Google Chrome (`setChannel("chrome")`), no
  browser download (`PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=1`).

## T4 Test IDs

Flutter web draws on a canvas. With **semantics** switched on, Flutter
adds a hidden tree of `flt-semantics` HTML elements; a widget wrapped in
`Semantics(identifier: 'x', container: true)` gets the attribute
`flt-semantics-identifier="x"`. Playwright is told to use that attribute
as its test-ID attribute (`selectors().setTestIdAttribute(...)`), so a
test writes `getByTestId("grid.cameras")`.

### T4.1 Switches in the frontend

- `--dart-define=E2E=true`: `main()` calls
  `SemanticsBinding.instance.ensureSemantics()`. Without it the semantics
  tree is only built when a screen reader asks for it.
- `--dart-define=BACKEND_URL=http://localhost:8181`: one base URL for all
  backend calls. Default `http://localhost:8080`. Today the URL is
  hard-coded in five places (`graphql_client.dart`,
  `app_config_editor/app_config_service.dart`, `admin/config_view.dart`,
  `basic/basic_tab.dart`, `home_page.dart`); all of them use the define.
- The identifiers themselves are **always** set (not only in E2E builds):
  they cost nothing while semantics is off. All of them go through one
  helper `testId(String id, Widget child)` so they can be changed in one
  place. `container: true` is required; without it the node can be merged
  into its parent and the identifier disappears.

### T4.2 Scheme

IDs are built from **configuration codes**. Config codes are therefore
part of the tests' API: renaming a code breaks the tests that use it, on
purpose.

| ID | Element | Code comes from |
|---|---|---|
| `menu.<view>` | a node in the navigation tree | ViewNode code |
| `grid.<view>` | the grid of an entity list | ViewNode code |
| `grid.<view>.total` | the "(N total)" text of a list | |
| `grid.<view>.row.<pk>.<column>` | a data cell | entity `id`, column key |
| `grid.<view>.row.<pk>.edit` / `.delete` | the row's action buttons | |
| `filter.<view>.<column>` | a column's filter input | column key |
| `form.<form>` | an open form | DataForm code |
| `field.<form>.<element>` | a form field | DataForm code, element code |
| `grid.<form>.<element>` | a GRID element inside a form | DataForm code, element code |
| `grid.<form>.<element>.row.<pk>.<column>` | a cell in that grid | |
| `action.<code>` | an action that has a config code (e.g. an AddAction) | action code |
| `action.save`, `action.cancel`, `action.add`, `action.reload`, `action.clearFilters`, `action.page.next`, `action.page.prev`, `action.page.first`, `action.page.last` | fixed buttons without a config code | fixed names |

Rules:

- **Row IDs sit on the cells.** `trina_grid` owns the row widget, so the
  cell renderer is the only place an ID can be attached.
- **Only rendered rows and columns have IDs.** The grid builds only what
  is on screen (rows and columns). Tests find a row by **filtering**, not
  by scrolling.
- **Texts that Flutter merges into a parent get their own ID.** Flutter
  merges plain texts into the `aria-label` of the surrounding node (the
  list header reads "Cameras / (503 total) / Page 1 of 51"), where
  `getByText` cannot see them. Any text a test needs to read gets an ID,
  like `grid.<view>.total`.
- An ID is unique on the visible screen. When several editors are
  stacked, only the top one is visible.

### T4.3 How elements behave (findings of the trial run, T9.2)

| Element | Behaviour | testkit handles it by |
|---|---|---|
| Menu node | Opens on double-click only. Its semantics element has `pointer-events: none` (no tap handler), so a normal click fails Playwright's actionability check. Playwright's `dblclick()` sends both clicks within a few ms, and Flutter's double-tap recognizer ignores a second tap that comes less than 40 ms after the first. | `openMenu(view)`: two forced clicks 100 ms apart, then waits for the list query |
| Grid cell | Text is read twice (cell text + tooltip). | `cell(...).text()` returns it once |
| Text field | The real `<input>` is a child of the element with the ID. Its value is empty until the field has focus. | `field(...).value()` focuses first; `fill()` targets the child `<input>` |
| Edit/delete icon | Normal click works. | `row(...).edit()` |
| Role locators | Work for tabs and paging buttons; tree nodes and cells have no role. | testkit uses IDs, role locators are optional |

## T5 Runner `run.sh`

One command for people and assistants.

```text
./run.sh [--rebuild] [--refresh-snapshot] [--keep-running] [--help] [-- <JUnit filter>]
```

Steps:

1. Find the workspace (`..`) and check that ports 8181 (backend) and
   8282 (web) are free.
2. Build only when needed. The cache key covers each repo's HEAD, its
   uncommitted and untracked changes, and the dart-defines:
   - backend: `./mvnw package -DskipTests` → `target/*.jar`
   - frontend: `flutter build web --release --dart-define=E2E=true --dart-define=BACKEND_URL=http://localhost:8181`
3. Copy `snapshot/photracs.db` into a new temp folder. The bootstrap
   path points to a **file that does not exist yet** in that folder.
4. Start the backend:
   `java -jar … --server.port=8181 --app.bootstrap.path=<tmp>/bootstrap.db --app.default-db.url=jdbc:sqlite:<tmp>/photracs.db`.
   The backend creates the bootstrap DB from `app.default-db.url`
   (`BootstrapDataSourceConfig`), so no backend change is needed.
5. Start a static web server for the web build on 8282.
6. Wait until a POST to `/graphql` answers (timeout 60 s). Then check
   that `jdbc_url` in `<tmp>/bootstrap.db` is the temp DB, to catch the
   "silently created empty DB" case.
7. Run the tests (`mvn test`); Maven output goes to a log file.
8. Stop backend and web server (also on error and Ctrl-C, via `trap`);
   delete the temp folder unless `--keep-running`.
9. Print the summary, built from `target/surefire-reports/*.xml`.

Output (about 10 lines at most):

```text
UI tests  snapshot 2026-12-11 (dev DB, sha 3f2a…)  backend adca997  frontend 9be4635
PASS 9  FAIL 1  SKIP 0   58 s
FAIL CameraFormTest.opensStoredValues
     expected field.camera.releaseYear = "1973-01" but was ""
     artifacts: artifacts/2026-12-11T20-15-03/CameraFormTest.opensStoredValues/
```

- Exit code: 0 all passed, 1 a test failed, 2 the run itself failed
  (build, start, DB check).
- Artifacts only for failed tests, under `artifacts/<run>/<test>/`:
  Playwright trace (`trace.zip`, open with `show-trace`), screenshot.
  Plus the backend and Maven logs of the run.
- Flags: `--rebuild` forces both builds; `--refresh-snapshot` see T6;
  `--keep-running` leaves backend and web server up after the run for
  manual inspection (prints the URLs); `--help`.

## T6 Test data

- **Baseline: a committed snapshot** `snapshot/photracs.db` containing the
  configuration (which defines the screens) and the domain data. A
  test-data factory is not used for now: most of the configuration was
  built by hand in the admin UI and cannot be generated. A factory
  becomes an option with the framework demo application.
- **Refresh only on purpose:** `./run.sh --refresh-snapshot` copies the
  **dev DB** (`cyrodracs_db/appConfig.db`), not the test DB (the backend
  tests write to the test DB). It writes `snapshot.txt`: date, source,
  sha256, backend and frontend commit. `run.sh` prints that line. Refresh
  when the configuration changed on purpose (e.g. after the bug-fix
  batch, the framework split, the lens import), and commit the snapshot
  with a message saying why.
- **Read-only tests assert stable facts, not counts:** "Nikon is in the
  producer list", "camera 214 shows release year 1973-01". When a count
  is needed, the test asks GraphQL for it and compares it with the screen
  (GraphQL is the expected value; the check is still on visible text).
- **Tests that change data** create their own records through the UI
  with a unique name (`e2e-<timestamp>`), and only edit or delete those.
  Cleanup is best effort: every run starts from a fresh copy.
- **When a configuration change breaks a test:** either it is a regression
  (fix the code) or the screens changed on purpose (refresh the snapshot,
  adjust the test).
- Later: lenses only as a small subset in the snapshot; after the split,
  one snapshot per application.

## T7 Smoke set

Proposal; final list fixed in T9.7. Order: read-only tests first, then
the tests that change data (`@Order` + JUnit class ordering).

| # | Flow | Checks |
|---|---|---|
| 1 | App loads | menu shows the view nodes; producer list is not empty (canary: right DB) |
| 2 | Camera list | total equals GraphQL `totalCount`; next/previous page |
| 3 | Filter + sort | filter name "Nikon F2S" → row 214; sort by name changes the first row |
| 4 | Filtered view | view `Nikon` shows only Nikon cameras |
| 5 | Open camera form | stored values shown: name, producer, release year |
| 6 | Producer form with embedded grid | `lensMountMappings` grid shows the producer's mounts |
| 7 | Create, edit, delete a camera | `e2e-<ts>`: add → save → find via filter → edit name → save → reload shows it → delete → gone |
| 8 | Entity select | choose a producer in the camera form, save, reload shows it |
| 9 | Admin view opens | config tree loads (read-only) |

Runtime budget for the whole run (with builds cached): under 3 minutes.

## T8 Test rules

- No fixed sleeps. Wait for the GraphQL response that loads the data
  (`waitForResponse`) or for an element. SQLite runs one write at a time,
  so a slow save can delay the next read.
- GraphQL responses are used for waiting and as the expected value, not
  as the assertion itself; the data is already tested in the backend
  tests.
- Assertions on visible text and on input values.
- Trace recording starts for every test and is kept only when the test
  failed (`AfterTestExecutionCallback` reads the execution exception;
  `TestWatcher` runs too late, after the context is closed).
- One browser context per test class; tests in a class share the page in
  a fixed order.

## T9 Implementation phases

### T9.1 Replace the Flutter template test — done 2026-12-11

`test/widget_test.dart` (the Flutter counter template, failing) replaced
by `test/models/app_config_node_test.dart`: 5 tests of
`AppConfigNode.fromJson` with the real `cameraProducer` form as fixture.

### T9.2 Trial run — done 2026-12-11

Throwaway, outside the repositories: copy of the frontend with the two
dart-defines and IDs on menu nodes, list grid, data cells, edit button,
name filter and string fields; backend jar on 8181 with a temp DB copy;
one Playwright-Java test (Playwright 1.65.2, JUnit 5.12.2, Chrome,
Flutter 3.41.8).

Results:

- Temp DB + nonexistent bootstrap path: works without code change;
  backend ready after 6 s.
- Test IDs appear as `flt-semantics-identifier` and work with
  `getByTestId`.
- Menu, grid, row IDs in cells, filtering, opening a record, typing into
  a field and reading it back: all work, with the behaviours in T4.3.
- `getByText("(503 total)")` fails because the text is merged into the
  header's `aria-label` → rule in T4.2.
- Runtimes: web build 42 s, backend jar build about 1 min, backend
  start 6 s, app ready about 3 s, the test steps about 5 s. First Maven
  run 164 s (dependency download).

### T9.3 This spec

Done when the user approved it and `build.sh check` is green.

### T9.4 Infrastructure + one green test

- Frontend: `BACKEND_URL` and `E2E` defines (T4.1).
- New repo `photracs_tests_ui` (T3): parent POM, `testkit` with the JUnit
  extension (T8), `suite` with the canary test (smoke flow 1, using text
  locators, since IDs come in T9.6), snapshot + `snapshot.txt`, `run.sh`
  (T5), `.gitignore` (`target/`, `artifacts/`), README.
- Docs tooling learns the new repo: `REPOS` in `docs/_ext/guidemeta.py`,
  `tools/check_refs.py`, `tools/check_drift.py`.
- Done when `./run.sh` is green with ≤ 10 lines of output, and a test
  broken on purpose leaves a trace and a screenshot and prints their path.

### T9.5 How to run it, for people and assistants

No separate AI skill (decided 2026-12-11): once `run.sh` exists, the
recipe is one line. The workspace `CLAUDE.md` (loaded in every session)
gets an entry under "Running" pointing to `photracs_tests_ui/run.sh`,
and `run.sh --help` explains the flags and the output. Done as part of
T9.4.

### T9.6 Test IDs in the frontend

`testId()` helper; IDs per T4.2 on list grid and cells (`app/app_view.dart`),
embedded grid (`basic/form_renderer_view.dart`), filter inputs, form
fields, menu nodes, action buttons. testkit helpers: `openMenu`,
`grid(...).filter/row/cell`, `form(...).field(...).fill/value`,
`action(...).click`. Done when a testkit test confirms the expected IDs
on the main screens and `flutter analyze` is clean.

### T9.7 Smoke set

The flows of T7. Done when the whole set passed three runs in a row
(flakiness check) within the runtime budget; runtime recorded here.

### T9.8 Docs

Developer Guide page "Testing" (layers, running, adding a UI test, test
IDs); this spec's status → done; roadmap in `specifications.md`.
