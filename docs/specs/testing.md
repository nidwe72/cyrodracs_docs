---
area: infrastructure
status: done
topic: "UI tests (Playwright for Java): test layers, test IDs, runner, test data"
status_note: "smoke set T7 plus the generic walk-through T10 (CW51A W0) green; T11 faster gate (impl-speed GS1–GS7) done: parallel stages, two UI shards, skip rule; full gate 29 → 16 min, proven equal to the old gate (T11.5)"
shipped: 2026-12-15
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
| Backend unit | `cyrodracs/framework/src/test` (JUnit 5, framework only: no Spring context, no database) | framework logic: name rules, value conversion, schema writer, boundary scan | fast |
| Backend integration | `cyrodracs/photracs/src/test` (JUnit 5, Spring context, copy of the snapshot; since separation phase S4c1, on the installed framework jar) | config → schema → query/mutation → data; expressions; caches; migrations | fast |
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
  **Status:** since playground phase D8a the testkit is the module
  `cyrodracs/testkit/` of the framework reactor (`sciens:cyrodracs-testkit`,
  released as `com.github.nidwe72.cyrodracs:cyrodracs-testkit`, package
  unchanged), with its own versions (JUnit 5.12.2 over Spring Boot's 6.0.3,
  Gson 2.13.1, Playwright 1.65.2) and its own unit tests (no browser), run
  by the framework gate. Since release 0.3.0 (D8b, 2026-12-22, local tags)
  `photracs_tests_ui` has no copy any more: its `pom.xml` names
  `${cyrodracs.groupId}:cyrodracs-testkit:${cyrodracs.version}`
  (`com.github.nidwe72.cyrodracs`, today `v0.6.0`), with its own private switch
  `.mvn/maven.config` written by `photracs/tools/ensure-framework.sh`
  (`run.sh` calls it); the release check compiles it without the switch
  on the released testkit.
- **The demo's browser tests** (playground phase D9a, 2026-12-22): the
  framework's second application has its own UI tests on the released
  testkit, in the folder `cyrodracs_demo/ui-tests/` (own `pom.xml`, not a
  module of the demo's, so the demo's `./mvnw test` never starts a
  browser; package `demo.tests.ui`; own private switch
  `ui-tests/.mvn/maven.config` written by `cyrodracs_demo/tools/ensure-framework.sh`).
  `ui-tests/run.sh` works like photracs' (T5) on ports 8191/8292, on a
  database built fresh from the demo's dump (`db/demo-db.sh build`) plus
  the demo's test-only configuration. First tests: `AppLoadsTest` and the
  walk-through (T10) on the demo's configuration. The small framework gate
  runs them in `full` (suite `demo-ui`) and passes the folder to the
  release check (U1-U3). Testkit gaps they showed (left out or pinned in
  the suite at first): the library read the view tree 5 levels deep
  (closed in BF6, B3); the walker filled no field behind a visibility rule
  (no new contact), found a new record through a `<reference>.<key>`
  column even when that column is a reference itself (registrations), and
  its lock check ignored a configured `Editable` false
  (`contactForm.created`); all three closed in BF7 (T10.5).
  Phase D9b (2026-12-22) added `FormWidgetsTest`, the "UI" items of the
  playground's coverage list: CHECKBOX, TOGGLE, SLIDER, RATING,
  DATE_PICKER (date_picker_plus calendar), TIME_PICKER and
  DATE_TIME_PICKER (Material dialogs, the time typed in their text mode),
  locked and dotted values, a refused save (`endTimeAfterStart`), the
  new-form defaults (pins gap 11), and a static page in `AppLoadsTest`.
  More testkit gaps it showed: `Field` had no methods for these widgets
  (the demo's `Widgets` helper drives them through the semantics tree; a
  RATING's filled stars are not in it, so the saved value is checked); a
  picker's text is in its input only while focused (T4.3); `EntityForm.save`
  wheeled over the middle of the form, where a table takes the wheel, and
  wanted the Submit button 60 px above the lower edge, which a button at
  the end of a long form never reaches (15 s per save on `contactForm`).
  Both closed in BF8 (T10.6).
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
  helper `testId(String id, Widget child)` (`lib/widgets/test_id.dart`)
  so they can be changed in one place. Both `container: true` and
  `explicitChildNodes: true` are required: without the first the node can
  be merged into its parent, without the second a descendant's semantics
  (e.g. the button of a dropdown) annotates the node and the identifier
  disappears. Both lost IDs in practice.

### T4.2 Scheme

IDs are built from **configuration codes**. Config codes are therefore
part of the tests' API: renaming a code breaks the tests that use it, on
purpose.

`<grid>` is the scope of a grid: the ViewNode code for an entity list,
`<form>.<element>` for a GRID element inside a form.

| ID | Element | Code comes from |
|---|---|---|
| `menu.<view>` | a node in the navigation tree | ViewNode code |
| `path.<n>` | entry n of the editor path above a form (0 = the list) | |
| `grid.<grid>` | a grid | ViewNode code / DataForm + element code |
| `grid.<view>.total` | the "(N total)" text of an entity list | |
| `grid.<grid>.row.<pk>.<column>` | a data cell | entity `id`, column key |
| `grid.<grid>.pending.<i>.<column>` | a cell of a not yet saved row in a form GRID | index of the pending row |
| `grid.<grid>.row.<pk>.edit` / `.delete` | a row's buttons; `grid.<grid>.pending.<i>.remove` for pending rows | |
| `grid.<grid>.add`, `.clearFilters`, `.reload` | the grid's header buttons | fixed names |
| `grid.<view>.page.first`, `.page.prev`, `.page.next`, `.page.last` | paging of an entity list | fixed names |
| `filter.<grid>.<column>` | a column's filter input | column key |
| `sort.<grid>.<column>` | a column's label, which cycles the sort order | column key |
| `resize.<grid>.<column>` | the drag handle on the right border of a column's header (not on the last data column) | column key |
| `form.<form>` | an open form | DataForm code |
| `form.<form>.save` | its save button | |
| `form.<form>.checking`, `form.<form>.checked.<n>` | the form's "checking" marker (T8.3): one node without a label, `.checking` while the form checks, else `.checked.<n>`, n = how many times checking has ended | DataForm code, a count |
| `field.<form>.<element>` | a form field (any type, including GRID elements) | DataForm code, element code |
| `dialog.confirm`, `dialog.cancel` | the buttons of a confirmation dialog | fixed names |
| `configIssues.item.<i>`, `.none`, `.reload` | the Admin tab's list of config issues | position in the list |
| `notice.configChanged`, `.reload` | the notice above open forms after a configuration change, its button | fixed names |
| `grid.deleteError` | the message when deleting a grid row failed | fixed name |
| `list.deleteError`, `dialog.close` | the dialog when a list refused a delete, its OK button (framework phase B) | fixed names |
| `field.<form>.<element>.brokenBinding` | a field whose data binding names no attribute | fixed suffix |
| `field.<form>.<element>.up`, `.down`, `.pick`; `.years` with `.prev`, `.next`, `.decade`, `.year.<yyyy>` | a year picker's ▲ ▼ 📅 and its open grid of years (CW51A W6). The year cells are keyed by year: the web page keeps a semantics node's test ID when only the ID changes | fixed suffixes, the year |
| `configEditor.editable`, `.editableDottedWarning`, `.add.editable`, `.addAction.target`, `.addAction.label`, `.contextBinding.target`, `.contextBinding.source` | config editor inputs | fixed names |
| `configEditor.entity` | the config editor's Entity drop-down (separation S2b) | fixed name |
| `configTree.node.<code>` | a row of the config editor's tree (separation S2b); not unique, codes repeat across forms. Keyed since WB5b: rows below a node that opened kept the ID of the row before them | node code; collections: their name (`dataForms`) |
| `field.<form>.<element>.completion.<segment>` | a completion under a text with completions (`widgetLibrary.md` WG6, the config editor's sort field `field.cyConfig_sortField.field`); keyed, the list reuses rows as it narrows | the completion's text |

Buttons are scoped to their grid or form (not global `action.*` names,
as first planned), because a form can contain a GRID element with its
own "Add" while the entity list's buttons are gone.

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
| Menu node | Opens on double-click only. Its semantics element has `pointer-events: none` (no tap handler), so a normal click fails Playwright's actionability check. Playwright's `dblclick()` sends both clicks within a few ms, and Flutter's double-tap recognizer ignores a second tap that comes less than 40 ms after the first, and also one that comes more than 300 ms after it (`kDoubleTapTimeout`): two forced locator clicks 100 ms apart took over 300 ms on a busy page (right after going back from a form, BF1c), and the menu stayed shut. | `FlutterUi.doubleTap`: two mouse clicks on the node's centre (read once) 100 ms apart; when they came more than 250 ms apart they are repeated after 400 ms (at most 3 times); then waits for the list query |
| Grid cell | Text is read twice (cell text + tooltip). | `cell(...).text()` returns it once |
| Text field | The real `<input>` is a child of the element with the ID. Its value is empty until the field has focus. | `field(...).value()` focuses first; `fill()` targets the child `<input>` |
| Edit/delete icon | Normal click works. | `row(...).edit()` |
| Back along the editor path | The path node swaps the screen in the next frames (no route animation); with unsaved changes it asks first. | `EntityForm.back(depth)` waits until the form has left the page or the "Unsaved changes" dialog shows, then for the frames (BF1c) |
| Role locators | Work for tabs and paging buttons; tree nodes and cells have no role. | testkit uses IDs, role locators are optional |
| Typing | `fill()` on the semantics `<input>` is not reliable: after a screen change (e.g. back from a form) Flutter receives keystrokes through another editing element, and the filled value never reaches the widget. | `FlutterUi.replaceText`: click the input, select all, type with the keyboard |
| Select field | Its text is the label and the selected value on two lines. While it loads its options it shows only the label and ignores clicks (found in framework phase T: a select opened right after its form failed). | `Field.value()` returns the value line; `Field.choose(text)` waits for the value line, opens it and clicks the menu item |
| Merged texts | Texts without an ID can sit in a parent's `aria-label` (e.g. the admin tree header "Config Tree"). | `FlutterUi.textOnPage` also searches aria-labels |
| Focus | The field with the keyboard focus is `document.activeElement`: an `<input>` inside the element with the field's ID, with `value` and `selectionStart`/`selectionEnd`. | `FlutterUi.focusedInput`; `typeSlowly(column, text)` of a list or form table types one key at a time, waits for the filtered data and checks focus, text and cursor after each key |
| Column resize | The handle (`resize.<grid>.<column>`) is 6 px wide at the column's right border and has no tap handler; Playwright's mouse (down, move in steps, up) at its centre drags it. | `dragColumnBorder(column, dx)`; `columnWidth(column)` reads the width of the column label |
| Saving / deleting | These are GraphQL mutations (`SaveFormData`, `DeleteViewEntity`), not queries. | `waitForGraphQl` matches `query <Name>` and `mutation <Name>`; a form's save is awaited by its "checking" marker (T8.3) |

## T5 Runner `run.sh`

One command for people and assistants.

```text
./run.sh [--rebuild] [--headed] [--keep-running] [--help] [-- <JUnit filter>]
./run.sh [--build-only | --no-build] [--ports <backend> <web>] [--reports-dir <dir>]
         [--run-id <id>] [--shard <k>/<n> | --plan-shards <n>]      (since GS3/GS4, T11.1)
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
7. Run the tests (`mvn test`; since GS3 `mvn test-compile` in step 2 and
   `mvn surefire:test` here, T11.1); Maven output goes to a log file.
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
- Flags: `--rebuild` forces both builds; (`--refresh-snapshot` was removed in framework phase A0b, see T6);
  `--headed` shows the browser, pauses 500 ms after every testkit step
  and marks each click with a red dot, to watch a run (not Playwright's
  `slowMo`: it would also delay the second click of a double tap beyond
  Flutter's double-tap limit); `--keep-running` leaves backend and web
  server up after the run for manual inspection (prints the URLs);
  `--help`.

## T6 Test data

- **Baseline: a committed snapshot** `snapshot/photracs.db` containing the
  configuration (which defines the screens) and the domain data. A
  test-data factory is not used for now: most of the configuration was
  built by hand in the admin UI and cannot be generated. A factory
  becomes an option with the framework demo application.
- **No refresh from the dev DB (2026-12-14, framework phase A0b):** the
  snapshot was first a copy of the dev DB (`snapshot.txt` records that
  origin). Since A0b both databases change only through the numbered
  migration scripts (`cyrodracs/src/main/resources/db/migrations/` and,
  since separation phase S1, `db/migrations-app/`, applied with `cyrodracs/tools/apply-migrations.sh` to dev and the
  snapshot; since S4c1 the A folder is in `cyrodracs/photracs/` and the
  scripts are applied with `cyrodracs/photracs/tools/apply-migrations.sh`); the ledger table `db_migration` records them, and
  `MigrationsAppliedTest` fails when the snapshot lags. `run.sh` prints
  the snapshot's migration head; `cyrodracs/photracs/tools/config-diff.sh`
  reports configuration drift between dev and the snapshot.
- **Test configuration on top (added 2026-12-12):**
  `snapshot/test-config.sql` adds forms and views for cases the photo
  app's own configuration does not cover: field types (form
  `e2eFields`), a dotted binding, a 5-level menu (group `e2e`), a list
  view on a provider with an expression filter. `run.sh` applies it to
  the temporary DB copy before the backend starts (exit 2 if a row
  cannot be inserted); the dev DB never sees it. Rules: ids ≥ 100000
  (deleted first, so it can be reapplied), types looked up by code,
  references by code, own forms only (never form `camera`, which
  `TestIdsTest` checks element by element). It uses only types that
  exist in the snapshot; a type introduced later reaches test rows
  through the backend's startup migration, not through this file.
- **Backend tests use a fresh copy too (2026-12-12):**
  `TestDatabaseSession` (a JUnit launcher-session listener in the
  backend's test sources) copies the snapshot `snapshot/photracs.db`
  into a temporary folder once per test run, applies the same
  `test-config.sql` and points the tests at the copy via
  `app.default-db.url` / `app.bootstrap.path`. The snapshot is never
  written. **One test database (2026-12-14, framework phase A0a, X6/X7):**
  the snapshot is the only test database; it is found relative to the
  backend repository (`../photracs_tests_ui/snapshot/`), the test
  `application.properties` has no database lines, and the former
  `cyrodracs_db/test/` was backed up (`backups/test_appConfig_*_retired.db`)
  and deleted. **Generic for any app (2026-12-22, playground D2b, model
  v5 4.5):** the framework module `cyrodracs/test-support/`
  (`sciens:cyrodracs-test-support`) holds `Workspace`, a
  `TestDatabaseSession` without app default (`test.db.source` to copy
  or `test.db.build` with `{db}`, optional `test.config.sql`) and
  `FrameworkSwitchOnCheck`. **Since 0.2.0 (D3, 2026-12-22)** photracs
  uses it with test scope: inputs `test.db.source`/`test.config.sql` from
  surefire in `photracs/pom.xml`, the snapshot helper app-side
  (`photracs.testsupport.Snapshot`), its own copies deleted.
- **Read-only tests assert stable facts, not counts:** "Nikon is in the
  producer list", "camera 214 shows release year 1973-01". When a count
  is needed, the test asks GraphQL for it and compares it with the screen
  (GraphQL is the expected value; the check is still on visible text).
- **Tests that change data** create their own records through the UI
  with a unique name (`e2e-<timestamp>`), and only edit or delete those.
  Cleanup is best effort: every run starts from a fresh copy.
- **When a configuration change breaks a test:** either it is a regression
  (fix the code) or the screens changed on purpose (a migration script,
  adjust the test).
- Later: lenses only as a small subset in the snapshot; after the split,
  one snapshot per application.

## T7 Smoke set

17 tests in 7 classes at first (2026-12-11), 24 in 8 classes since framework phase T, 26 in 9 since phase B (2026-12-14) (`photracs_tests_ui/suite`), in this order
(class `@Order`, read-only first):

| # | Class | Flows | Checks |
|---|---|---|---|
| 1 | `AppLoadsTest` | app loads (canary) | every ViewNode of the configuration has its menu node; the first producer from GraphQL is in the producer list (right DB) |
| – | `TestIdsTest` | test IDs (T9.6) | the expected IDs on the camera list, the camera form and the producer form with its GRID; field IDs for every element of the form, taken from the configuration |
| 2–4 | `CameraListTest` | list, paging, filter, sort, filtered view | total and first page equal GraphQL `viewData`; next/previous page; filter "Nikon F2S" → rows 214, 215; sort by name ascending/descending equals GraphQL with `userSort`; view `Nikon`: total from GraphQL, every producer cell starts with "Nikon" |
| 5–6 | `FormsTest` | forms | camera 214 shows "Nikon F2S", producer Nikon, release year "1973-01"; producer 7 (Pentax) shows its lens mounts M42 (row 2) and K-mount (row 5) |
| – | `DeleteRefusedTest` (framework phase B) | delete refused | GRID: deleting mapping 7 (M42/Chinon, used by 2 cameras) shows `grid.deleteError` naming 2 Camera, the row stays; list: deleting producer 7 (Pentax) shows `list.deleteError` with the exact message, total unchanged |
| 9 | `AdminViewTest` | admin view | the Admin tab loads the config tree (header + root node from GraphQL); the Config issues tab lists `configIssues` (bug-fix plan B3) |
| – | `NavigationTest` | navigation and state (bug-fix plan B6) | an open form with an unsaved value survives a switch to Admin and back; no `menu.*`/`field.*` IDs while the App tab is hidden; a configuration change shows `notice.configChanged`, reloading keeps the value; a menu double-click asks before discarding |
| 7–8 | `CameraLifecycleTest` | create, entity select, edit, reload, delete | `e2e-<time>` camera with producer Mamiya: saved, found by filter, total + 1; renamed and producer changed to Nikon; after a page reload both stay; deleted → filter finds nothing |
| – | `ParentChildTest` (framework phase T) | child rows of a form GRID, today's behaviour | producer 4 (Minolta): "+" in `lensMountMappings`, choose F-Mount, save → a stored row F-Mount, no pending row; a new producer: the GRID shows no rows, two rows added with "+" stay pending (nothing stored), saving the producer stores both (M42, X-Mount) |
| – | `WalkThroughTest` (last; CW51A W0) | walk-through of every list, form and form table (T10) | per view: list, first record, create/reopen/delete; per form table: add and delete a row; known gaps skipped "until Wn" |

Runtime (2026-12-11, builds cached): 34–36 s for the tests, about 40 s for
the whole `run.sh`; three runs in a row green. First run with both builds
about 1.5 min.

## T8 Test rules

- No fixed sleeps. Wait for what a click causes: in a form, the form's
  "checking" marker (T8.3: a form opens, its check, its save); in a
  list, the GraphQL operation (`ViewData` list, `DeleteViewEntity`
  delete, `GridData` a form table's rows); or an element. After a response the
  helpers also wait for three animation frames, in which the app draws
  the answer (`FlutterUi.nextFrames`). A pause remains only where a
  timing rule of Flutter or of the app has no visible end, as a named
  constant with a comment citing the rule (T8.1). SQLite runs one write
  at a time, so a slow save can delay the next read.
- GraphQL responses are used for waiting and as the expected value, not
  as the assertion itself; the data is already tested in the backend
  tests.
- Assertions on visible text and on input values.
- Trace recording starts for every test and is kept only when the test
  failed (`AfterTestExecutionCallback` reads the execution exception;
  `TestWatcher` runs too late, after the context is closed).
- One browser context per test class; tests in a class share the page in
  a fixed order.

### T8.1 Waits instead of pauses (TK6, 2026-12-24)

CW51B bugs, decision BF1d = A. Every fixed pause of the testkit and of
the two UI suites was replaced by a wait for something the page shows,
or kept as a named constant where a timing rule has no visible end:

| Place | Before | Now |
|---|---|---|
| `FlutterUi.scrollIntoWindow`, `scrollMenuIntoWindow`, `menuNode`, `EntityForm.save` (its wheel turns) | 200 ms / 150 ms after each wheel turn | `FlutterUi.wheel`: the turn, then the frames that draw it (Flutter moves a scroll view on the wheel event itself and builds the new part in its next frame); `save` looks once more after frames before it decides the button stopped moving |
| `FlutterUi.focusInput`, `Field.typeAt` (time dialog) | 100 ms / 150 ms after the click | `FlutterUi.focusMoved`: until the focus is in the clicked input or in another one than before (at most 2 s), then the frames in which Flutter starts editing |
| `Field.value` | 100 ms after the focus | the frames after the focus; an empty value is read once more after further frames |
| `Field.chooseBySearch` | 100 ms after the answer to the search term | the frames that draw the answer |
| `EntityForm.saveBlocked` | frames + 200 ms | six frames: a save would be sent where the check's answer arrives |
| `Field.menuClosed` (plain select) | 350 ms after the items left | kept: `MENU_CLOSE_MS` = 300 ms, Flutter's `_kDropdownMenuDuration` (the items leave at the start of the closing animation, its end is not in the page), then frames |
| `Field.chooseBySearch`, `chooseFirstBySearch` | 200 ms after the list left | kept: `SEARCH_LIST_CLOSE_MS` = 150 ms, `EntityRefFilterInput._onFocusChange` resets the text 150 ms after the focus left, then frames and the choice is checked again |
| `FlutterUi.doubleTap` | 100 ms between the taps, 400 ms before a new attempt; success judged by the gap measured in the test | kept: `DOUBLE_TAP_GAP_MS`, now 60 ms (Flutter's `kDoubleTapMinTime` 40 ms, limit 300 ms), `DOUBLE_TAP_RESET_MS` (past `kDoubleTapTimeout` 300 ms). New: the effect decides (below) |
| `FlutterUi.watchPause` | the headed run's pause | kept: only with `ui.slowmo` (`run.sh --headed`) |
| demo `Widgets.submit`, `saveBlocked`, `typeAt` (until release 0.4.0) | 150 / 200 / 150 ms | as in the testkit, through the API of testkit 0.3.0 (`nextFrames`, a wait for the focus); the class is gone since 0.4.0 (T10.7) |
| photracs `ConfigEditorEntityListTest`, `LensListTest` | 150 ms / 300 ms after wheeling the menu | frames |
| photracs `YearPickerTest` | polled the check request in 50 ms steps | `page.waitForRequest`; the 700 ms after it that show no second check stay (`NO_SECOND_CHECK_MS`, longer than the picker's 300 ms) |

**Double tap (found in the first stress run).** Under load the gap
the test measured between its two clicks said nothing about what Flutter
saw: 24 of 57 demo tests failed with "taps 259 ms or more apart", others
because a pair judged fine opened nothing. `FlutterUi.doubleTap` now
judges a pair by its effect: a GraphQL request or a change of the
semantics tree (nodes, labels, IDs) within `DOUBLE_TAP_REACTION_MS`
(5 s); without one the pair is repeated after `DOUBLE_TAP_RESET_MS`, at
most three times, and before a repeat the effect is looked for once more
(a late dialog covers the node). The gap, now read from the browser's
time stamps of the pointer events, only explains a miss in the message.
`EntityList.open` and `openListByLabel` count only a `ViewData` request
as the effect: a list still being built changes the semantics tree by
itself.

`Field.chooseFirst` and `Field.optionTexts` wait until every item of
the open list has its label, not only until there are items (BCP4: the
photracs walk-through read an empty option list once); a searchable
select's first candidate is taken once it has its text. photracs'
`WalkThroughTest` loads the app again after a failed step, as the
demo's does (BCP4: one failure, then 16 timeouts of the steps after it);
so do `NavigationTest` (it also gives the next test the state it builds
on: the edited form, or the cameras list) and `YearPickerTest` (BCP7: one
failure, then two timeouts on the "Unsaved changes" dialog it left open;
TK6c, 2026-12-25).

`Field.fill` checks by effect that its click reached the field's own
text input (TK6a, 2026-12-25): no menu opened, the focus is in a text
input, and that input is not another field's (Flutter's own editing
element counts as arrived). On a miss it closes an opened menu (Escape,
then the closing animation), wheels the field into the window and
clicks again, at most three times (`Field.FOCUS_ATTEMPTS`); then the
test stops with where the focus went, e.g. "the focus went to
field.lensForm.generation", instead of a timeout later. Seen in BCP7
twice: right after a select's list closed, the click into the year
field below it opened the select above it, and the typed year went
nowhere.

Stress runs (2026-12-25): 16 busy loops (`yes > /dev/null`, one per
core) while each suite ran three times; load average 19–29. Demo 57/0/0
three times (552–567 s, 185 s without load), photracs 174/0/0 three
times (2400–2414 s, 872 s without load).

### T8.2 Timeout messages (TK6, 2026-12-24)

A Playwright timeout that ends a test (a wait of the testkit or of the
test) is thrown again by `UiTestExtension` (a
`TestExecutionExceptionHandler`) as an `AssertionError` with the
original as its cause. Its message is Playwright's (with the call log:
what was waited for), then three lines from `ScreenReport`:

- `screen:` the open form, the lists and tables (by their total or
  their cells), whether a dialog is open, the breadcrumb steps, and the
  first 15 texts outside the menu;
- `open GraphQL requests:` the operations still waiting for an answer
  (left out when none);
- `last server error:` the newest of the last 30 GraphQL answers with
  `errors` (its first message) or an HTTP error status, else the last
  request that failed, else "none seen".

Cheap: during a test only the GraphQL responses are remembered; bodies
are read and the screen looked at only after a timeout. Other failures
pass unchanged. `ScreenReportTest` covers the parsing and the summary.

### T8.3 The "checking" marker (T0 WB5a, 2026-12-26)

`widgetLibrary.md` WG10.5. The test kit waits for a form's own signal
instead of GraphQL operation names. The form controller
(`FormController.checking`, `cyrodracs_frontend/lib/core/form_controller.dart`)
is checking while a check, an evaluation, a load or a save of the form
is in flight (Save's check and save count as one), and from the moment a
form is shown until its first evaluation has answered; `checksDone`
counts the times checking has ended. The renderer draws both as one
semantics node (`CheckingMarker`, `lib/widgets/checking_marker.dart`):
test ID `form.<form>.checking` while checking, else
`form.<form>.checked.<n>`. It has no label, role or action (nothing for
a screen reader), is one pixel at the top left of the form's area,
beside its scroll view, so it stays in the window when the form is
scrolled, and takes no taps; each state is a new node, since Flutter
sends no update when only an identifier changes (T10.4).

Why a count and not only "checking": a menu or dialog on top hides the
form's nodes from the browser (a select's closing menu hid a check that
answered at once), and a check can answer before the next frame; the
count still tells afterwards that a check ran and ended.

How the test kit waits (`FlutterUi.waitForChecks(page, form, orGone,
action)`): it reads the count before the action, runs it, and waits
until the marker shows a larger count and no check, then for the frames
that draw the answer, and again while a follow-up check runs; a form
that was not open before is awaited until it is open and its first
evaluation has answered (`waitForFormChecked`); with `orGone` a form
that left the page ends the wait too (a saved form closes).
`waitForNoChecks` waits until no form of the page checks.

| Class | Waits on the marker | Still on an operation name |
|---|---|---|
| `Field` | `focusAndWaitForCheck` | search lists of a searchable select (`Candidates`, the term) |
| `EntityForm` | `save` (the save's response body is still returned, read from the response), `saveBlocked` (fails when a `SaveFormData` request was sent) | |
| `EntityList` | `edit` (form open with its data and first evaluation, was `LoadFormData`) | `ViewData` (open, paging, sort, filters), `DeleteViewEntity` |
| `FormGrid` | `edit` (was `LoadFormData`) | `GridData`, `DeleteGridEntity` |
| `WalkThrough` | opening a form (was `LoadFormData` and `Evaluate`), the rounds of `fill` and the field checks (was: every `/graphql` request of the page answered) | lists through `EntityList` |

The public API of the test kit is unchanged (`FlutterUi.waitForGraphQl`
stays; new: `waitForChecks`, `waitForFormChecked`, `waitForNoChecks`,
`TestIds.checking`, `TestIds.checkedPrefix`), so the UI suites compile
against the released kit. Lists, form tables and the config editor have
no form controller and keep their operation names; config forms drawn
by the renderer (WB5b) get the marker with it.

### T8.4 Known flakes

- **FB13** "All expression threads are busy" (`InjectableExecutor`
  `SynchronousQueue` race under load, backend `YearRulesTest`): known
  flake; a check point red only because of this message is run once
  more; a second failure is red. Fix open as a later bug decision
  (decided 2026-12-25).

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

### T9.6 Test IDs in the frontend — done 2026-12-11

`testId()` helper (`lib/widgets/test_id.dart`) and the IDs of T4.2 in
`app/app_view.dart` (menu, path, list grid, total, cells, row and header
buttons, paging, filters, dialogs), `basic/form_renderer_view.dart`
(form, fields, save, GRID elements with cells, buttons, filters,
dialogs) and the grid header (`widgets/grid/trina_grid_adapter.dart`,
`trina_grid_header.dart`: sort). testkit: `TestIds`, `EntityList`,
`EntityForm`, `Field`, `FormGrid`. `TestIdsTest` checks the main
screens. Found on the way: `explicitChildNodes` (T4.1), the typing and
select-field rules (T4.3).

### T9.7 Smoke set — done 2026-12-11

The tests of T7; three runs in a row green, runtime in T7.

### T9.8 Docs — done 2026-12-11

Developer Guide page `dev/testing.md` (layers, running, how widgets are
found, test data, writing a test); this spec's status → done; roadmap in
`specifications.md`.

## T10 Walk-through test (CW51A phase W0, 2026-12-15)

A generic test that visits every list, form and form table, so that
problems a person finds by clicking around (a "+" that opens the wrong
form, a form that cannot be saved, a field that is locked although the
user must set it) are caught without a hand-written test per screen.

### T10.1 What is walked

The walker reads the screens from the configuration
(`appConfig { viewTree, dataForms }`, all menu levels) through
`ScreenConfig` and runs three parameterized tests (`WalkThroughTest`,
one invocation per view or table, so a skipped or failed one is named):

| Test | For | Steps and checks |
|---|---|---|
| `listAndFirstRecord` | every ENTITY_LIST view | open from the menu; total equals the backend's `viewData` total; "+" shown exactly when the view allows adding and has a form; open the first row: the view's form opens, every element without a visibility rule has its field and so has every element its rule shows (after the form's first evaluation), no broken binding or unknown type, no field bound to an own attribute (no dot) is locked unless it is locked on purpose (`Editable` false or an editability rule) |
| `createReopenDelete` | views with a form and `allowAdd` | "+" opens the view's form; fill the mandatory fields (and hinted ones and enum choice fields, T10.2), also those a visibility rule shows (T10.5); save; the id comes from the `SaveFormData` response; total + 1; find the row (filter of a column that shows an entered text, not a number: a number filter is a range, lens model update A3b-2; else the filter of the column of a chosen reference itself, by its candidate with the option's text, else a filter on a text column of the referenced record that is not a reference itself, else first/last page; T10.5); reopen it and compare the entered values; delete it; total as before |
| `gridRowAddAndDelete` | GRID elements with a row form and `allowAdd`, in forms that a list opens | open the first record of that list; "+" of the table opens its row form; the row form has a field for every column of the table (key = binding, or binding + "." for a value of the referenced record); the same field checks as above, except the parent-reference field; fill, save, the new row appears, delete it |

Optional fields stay empty (so a unique key such as `CameraLens`
(model, mount) cannot collide: SQLite treats empty values as distinct).
The walk changes data only on the temporary copy and deletes what it
created.

**Test-config views are walked too** (ids ≥ 100000, T6): they are part of
the menu of the test database, and the walker is generic, so it walks
what the menu shows; they add field types the app's forms lack
(TEXTAREA, SELECT, year-month, a dotted binding). Tables of forms that no
list opens (`e2eParentForm`, `e2eMountForm`, `e2eMappingForm`) are not
walked; `ParentChildTest` and the backend tests cover them.

### T10.2 Values (testkit `FieldValues`, suite hints)

Defaults by element type: text fields a unique text `walk-<n>-<element>`
(so a list filter finds the record), e-mail `walk-<n>@example.org`,
numbers `1`, year-month the current year's January, a year picker the
current year (typed; CW51A W6), SELECT /
ENTITY_SELECT / searchable select / RADIO_GROUP the first option
(`Field.chooseFirst`: in a searchable select the first candidate of the
list that opens on focus), check boxes untouched. Any other type fails
with "no value for element type": a phase that adds an element type
or a rule that the default breaks (W4–W8) extends
`FieldValues` or the hints.

The application's hints live in the suite (`WalkThroughTest.HINTS`, key
`<form>.<element>`, the text to type or the option to choose); a hinted
field is filled even when optional, e.g. year 2000, focal 50. A SELECT or
RADIO_GROUP bound to an enum (it has `options` in the configuration) is
filled even when optional too, with its first constant (CW51A W3), so the
enum fields are saved and compared after reopening.

### T10.3 Known gaps (testkit `KnownGaps`, suite list)

A check known to fail is listed in the suite (`WalkThroughTest.KNOWN_GAPS`)
with its reason and the phase that fixes it ("until W3: ..."). Keys:
`addForm:<scope>`, `editForm:<view>`, `save:<scope>`,
`locked:<form>.<element>`, `columns:<form>.<grid>`. A test that meets a
known gap runs its other steps and then ends as **skipped** (JUnit
assumption), so the gate stays green; an unknown problem fails it; a
known gap that no longer occurs fails too ("remove it from the known
gaps"), so the list shrinks with each fix. Skipped tests keep no
artifacts.

### T10.4 Found while building it

- A form GRID with rows has two elements with the ID
  `grid.<form>.<element>.add` and none with `.clearFilters`: the web
  engine reuses the semantics node of "+" for the clear-filters button
  once the row count appears in the header, and keeps the old
  identifier. `FormGrid` therefore picks the "+" by its text ("Add ...").
  Reported as W0 finding; the frontend is not changed in W0.
  **Fixed 2026-12-17** (lens model update review fixes, `lenses.md`
  L18.19): the cause is in the framework, not the engine: the header
  buttons had no key, Flutter reused the "+" element for clear filters,
  and Flutter 3.41 sends no semantics update when only the identifier
  changes. `testId(…, keyed: true)` keys the header buttons of lists and
  form tables; `FormGrid` finds "+" by its test ID alone again.
- The surefire report names invocations `method(Type)[n]`; the
  artifacts folder of a failed invocation is
  `Class.method[n_<display name>]`, and `run.sh` prints that folder.

### T10.5 Visibility rules, reference columns, Editable false (BF7, 2026-12-24)

Testkit gaps TK1–TK3 (parley topic CW51B: bugs, decision TK = A), fixed
in `WalkThrough` and `EntityList`:

- **Fields behind a visibility rule (TK1).** A field that a visibility
  rule hides is not on the page (the form leaves it out of its rows);
  until the form's first evaluation (query `Evaluate`, sent by every form
  once it is built) answers, every field is shown. The walker therefore
  opens every form (edit icon, list "+", table "+") together with that
  first evaluation. `fill` works in rounds: a round fills every wanted
  field (mandatory, hinted, enum choice) that is on the page, a field
  with a visibility rule only when the form shows it; then it waits until
  every GraphQL request of the page has its answer and the frames are
  drawn, and the next round fills the fields the evaluation has shown,
  until a round finds nothing new. A field that a later choice hid again
  is not compared after reopening. The field checks of an opened record
  cover the fields a rule shows, after the same wait.
- **Key column that is a reference (TK2).** The filter type of each list
  column comes from `columnFilterMetadata`. For a chosen reference the
  walker first tries the list's column of the reference itself:
  `EntityList.chooseFilter(column, optionText)` types the option's text
  up to its first " (" into the column's candidate filter (one word
  shorter while no candidate of the `EntityRefPickerCandidates` answer has
  exactly the option's text), takes that candidate with the arrow keys
  and Enter, and waits for the list's data. Columns `<reference>.<key>`
  that are references themselves (`ENTITY_REF`) are no longer filtered as
  text.
- **Editable false (TK3).** The lock check leaves out a field configured
  `Editable` false, like one with an editability rule.

The demo's suite dropped its workarounds (`fillable`,
`NOT_FOUND_AFTER_SAVE`, the known gap `locked:contactForm.created`): its
walk creates contacts and registrations, and the seven tests that ended
skipped pass.

### T10.6 Widget helpers in Field, fast save (BF8, 2026-12-24)

Testkit gaps TK4 and TK5 (CW51B: bugs, decisions TK = A and BF8a = A):

- **Widget helpers (TK4).** `Field` has the methods of the demo's
  `Widgets`, with their waits unchanged: `isChecked`, `boxRole` and
  `toggle` (CHECKBOX, TOGGLE: role checkbox / switch, aria-checked),
  `sliderValue` and `slideTo(percent)` (SLIDER: the value in the group's
  label, a click on the track 24 px inside the input's ends), `stars` and
  `rate(n)` (RATING), `pickerText`, `openPicker`, `pickDay(day)`,
  `pickTime(hour, minute)`, `pickDayAndTime(day, hour, minute)` and
  `clearPicker` (DATE_PICKER calendar, Material date and time dialogs,
  the time typed in the dialog's text mode, AM/PM in a 12-hour locale).
  Each first wheels the field into the window. `Field` knows its form's
  code for that (package-private constructor). `FieldTest` covers the
  arithmetic (slider label and position, 12-hour dial). The demo's
  `FormWidgetsTest` kept calling its own `Widgets` until release 0.4.0
  (the release check compiles the UI tests against the released testkit,
  which had no such methods yet); since then it uses `Field` (T10.7).
- **Fast save (TK5).** `EntityForm.save` (and `saveBlocked`) wheel
  beside the form, 800 px per turn with 150 ms between turns, until the
  Submit button is inside the window or stops moving (the form's end), at
  most 30 turns: the way of the demo's `Widgets.submit`.
  `FlutterUi.scrollIntoWindow` is unchanged (tables and fields of the
  apps' tests use it). The demo's event form (a table of registrations)
  saved in 15.9 s before and 1.0 s after.

### T10.7 The demo's widget tests on the testkit (BR, 2026-12-25)

Decision BF8a = A, done with release 0.4.0 (phase BR, local tags): the
demo's browser tests name testkit `v0.4.0`, `FormWidgetsTest` drives the
widgets through `Field` (`isChecked`, `boxRole`, `toggle`, `sliderValue`,
`slideTo`, `stars`, `rate`, `pickerText`, `pickDay`, `pickTime`,
`pickDayAndTime`, `clearPicker`) and saves with `EntityForm.save` /
`saveBlocked`; the demo's helper class `Widgets` is deleted. Two small
demo-only helpers stay private in the test: `openRecord` (list, column
filter, form) and `stored` (the record's values through `dataFormData`).

## T11 Faster gate (impl-speed, 2026-12-23)

Decisions S2 = C, S3 = A, G1–G5 (parley topic impl-speed; plan
`impl-speed/gate-plan.md`). The gate's job runner, the suite records and
the skip rule (GS1, GS2) are described in the Developer Guide ("The
gate"); this section holds the parts the UI runners and the shards add.
The parallel stages of both gates (GS5, GS6): T11.4; the proof and the
final times (GS7): T11.5.

### T11.1 Runner options (GS3) — done 2026-12-23

Both runners (`photracs_tests_ui/run.sh`, `cyrodracs_demo/ui-tests/run.sh`)
can split building and testing, so that the gate builds once and then
runs several test runs at the same time:

- `--build-only`: build what changed (backend jar, the web app for the
  given backend port, testkit install through `ensure-framework.sh`, the
  test classes through `mvn test-compile`) and exit 0.
- `--no-build`: build nothing; refuse (exit 2) when the backend jar, the
  web build of the port, the private switch or the compiled tests are
  missing; a note (no failure) when a build key is older than the code.
- Every run tests with `mvn surefire:test` (no compile), so concurrent
  runs only read `target/test-classes`.
- `--ports <backend> <web>`: the web app is built with
  `BACKEND_URL=http://localhost:<backend>`, so a port other than the
  default has its own build `.cache/web-<backend>` and key file.
- `--reports-dir <dir>` (pom property `ui.reports.dir`, surefire's
  `reportsDirectory` has no user property) and `-DtempDir=surefire-<port>`
  keep the reports and surefire's temporary files apart.
- The artifacts folder `artifacts/<run id>[-s<k>|-p<port>][-build]` is
  claimed with `mkdir` (a second run in the same second gets `-2`); the
  run prints `artifacts: <folder>  reports: <folder>`, which the gates read.
- G5 = A: at its start a run deletes the artifacts of all but the newest
  3 runs (folders grouped by the time stamp at the start of their name;
  a folder whose `.running` names a live process stays).
  `UI_ARTIFACTS_KEEP=<n>` changes the number, 0 keeps everything.
- Without these options a run behaves as before (same ports, folders,
  summary; one more output line `artifacts: …`).

### T11.2 Shards of the photracs UI suite (GS4)

- `photracs_tests_ui/shards.txt` (committed): `shards <n>`, optional
  `together <A> <B> …` lines (classes that must share a shard), one
  `<class> <shard> <seconds>` line per class. `run.sh --plan-shards <n>`
  writes it: the newest surefire time of every class (all
  `suite/target/surefire-reports*` folders; a class without a time gets
  the median), longest first to the shard with the least time,
  `together` groups as one unit.
- `run.sh --shard k/n` runs the classes of shard k (`-Dtest=A,B,…`); a
  test class missing from the file goes to the lightest shard, a class in
  the file that no longer exists is ignored, a file for another n
  refuses. Inside a shard the classes keep their `@Order`
  (`junit-platform.properties`), so the T7 rule (read-only classes first)
  holds per shard. Reports: `suite/target/surefire-reports-s<k>`.
- The gate (`photracs/tools/gate.sh full`, suite `ui`): `run.sh
  --build-only` once per port pair (8181/8282, 8183/8283; serial, both web
  builds use `photracs_frontend`), then `run.sh --no-build --shard k/2` for
  both shards at the same time, each on its own DB copy. One
  `judge_counts ui` over the summed counts; `UI shards: …` is red unless
  every test class of `suite/src` ran in exactly one shard; every shard's
  `backend.log` is checked. `GATE_UI_SHARDS=1` runs one plain `run.sh`.
  Ports 8185/8285 are reserved for a third shard (not used: G1 = A).
- Order dependencies between classes of different shards (O2, G1 = A):
  none found so far (T11.3); found ones go into a `together` line and are
  noted here for the bug run.

### T11.3 Results of the shard trial (GS4)

Machine: 16 cores, 30 GB RAM. Times of the test run (surefire), all
174 test cases compared by class and name with the single run before.

| Run | Result | Shard 1 (15 classes, 8181/8282) | Shard 2 (17 classes, 8183/8283) | Wall time of the tests |
|---|---|---|---|---|
| single run, `run.sh` alone (GS3) | 174/0/0 | – | – | 1364 s |
| trial 1, both shards by hand | 174/0/0, same 174 names | 125/0/0, 720 s | 49/0/0, 728 s | 736 s |
| trial 2, the gate's lane code | 174/0/0, same 174 names | 125/0/0, 706 s | 49/0/0, 715 s | 727 s (lane, with the two `--build-only`) |

- Under two shards every class is about 5 % slower (sum of the class
  times 1362 s → 1442 s; `WalkThroughTest` 462 s → 483–491 s). Peak load
  average 11.7 (trial 1), at least 21.5 GB memory free.
- No order dependency between the shards: every class passed with only
  the writing classes of its own shard before it. `shards.txt` has no
  `together` line.
- No trial with three shards: G1 = A decided two, and
  `WalkThroughTest` alone (~480 s) would set the floor of a third.
- The check point GCP2 (full gate, still serial lanes) ran the shards
  inside the `ui` lane; its result is in the Work tab.

### T11.4 Parallel stages of both gates (GS5, GS6) — done 2026-12-24

Plan 4.2. The job runner `cyrodracs/tools/gate-lib.sh` queues the lanes
when `GL_PARALLEL=1` and starts them in `wait_jobs`: the lanes named by
`gl_first` first (the longest), then in queue order, each only when the
lanes named by `gl_after` have ended (also when they failed), at most
`GATE_JOBS` at once. The result lines keep the queue order (= the order
of the steps), so the summary stays diffable. `--serial` runs the queue
one after another. A lane without result lines (a build) ends as `DONE`.
A gate may set `GL_STOP=1` itself (a red build stage); the rest is listed
as "not run" with the reason.

- **Small gate** `cyrodracs/tools/gate.sh [--stage prepare|run]`:
  prepare (serial) = `framework` (verify + schema), `demo-install`
  (`cyrodracs_demo/tools/ensure-framework.sh`, when `demo` or `demo-ui`
  runs), `demo-ui-build` (full, when `demo-ui` runs: `ui-tests/run.sh
  --build-only`). A FAIL of the install or the build stops the gate
  ("prepare: red"). Run (parallel) = `demo-ui` (`run.sh --no-build`),
  `demo`, `demo-release` after `demo`, `flutter`, `docs`, `demo-docs`,
  `demo-ledger`. Alone it runs both in one call; `--stage` runs one, with
  its own run folder `<time>-prepare` / `<time>-run`.
- **Full gate** `photracs/tools/gate.sh`: stage 0 (lock, keys, port
  check), stage A (serial) = `framework-prepare` (the small gate's
  `--stage prepare`), `photracs-install` (`photracs/tools/ensure-framework.sh`,
  when `backend` or `ui` runs), `ui-build` (full, when `ui` runs:
  `run.sh --build-only` per shard port pair); stage B (parallel) = `ui`
  (both shards, `--no-build`) first, beside it the short lanes `backend`,
  `webapp`, `release` after `webapp` (both use `photracs_frontend`'s lock),
  `importer`, `appdocs`, `pushed`, `migrations`, `ledger`, `config-diff`,
  `snapshot`, and `framework-gate` (the small gate's `--stage run`, whose
  lanes run in parallel again) only after `ui` (G6 = A); stage C = summary, timing table with the start of every
  lane and the small gate's lanes of both stages as `fw:<lane>`.
- Why the split is safe: after stage A no lane writes `cyrodracs/*/target`,
  the framework in `~/.m2` (every `ensure-framework.sh` is a no-op: its
  key matches), `photracs/target` (only `backend`), `cyrodracs_demo/target`
  (only `demo`) or a web app's lock (`photracs_frontend`: only
  `webapp` → `release`; `cyrodracs_demo_frontend`: nobody, the demo's
  release check copies it). The gate's counts file
  `photracs/.cache/gate.counts` is written under `flock`.
  `photracs/dev-app.sh start` refuses while the gate lock is held.
- Load (GCP3, first run, no cap): at the start of stage B every lane
  started at once; load 16-18 on 16 cores for about 2 min, and two tests
  timed out (backend `YearRulesTest`: "All expression threads are busy",
  the framework's expression pool of 4 threads with a `SynchronousQueue`
  refuses a task when its threads have not yet gone back to waiting;
  UI `LensListTest.aLensIsAddedInItsVersionsLensTable`: 15 s timeout).
  Fix attempt: a cap of 3 in the full gate (`ui`, `framework-gate`, one
  short lane) and 2 in the small gate: load 14, still a UI timeout
  (`LensFormsTest`). A cap of 2 (`ui` and one other lane,
  `framework-gate` among them): peak load 10.5, still a UI timeout
  (`LensListTest.theListShowsAllLensesAndFiltersByModelName`, opening the
  list of 14049 lenses while `demo-ui` ran beside the shards). Decision
  G6 = A: `framework-gate` (with `demo-ui`) runs after `ui`; only the short
  photracs lanes run beside the shards, `GATE_JOBS` defaults to 2 in the
  full gate (`ui` and one short lane) and 2 in the small gate (`demo-ui`,
  one other lane); `fast` has no cap. Expected wall time: stage A + the
  shards (~12.5 min) + the small gate's run stage (~4.5 min), about 17 min.
- Check point GCP3: the first green full run with this order, 977 s
  (Work tab); the proof against the old gate: T11.5.

### T11.5 Proof and times (GS7) — done 2026-12-24

Plan 7. All runs on one frozen commit set (cyrodracs b870ec6,
cyrodracs_frontend a6e9412, cyrodracs_docs c8d7ff3, cyrodracs_demo
4cbcb7a, cyrodracs_demo_frontend 023a37f, cyrodracs_demo_docs 5bf7367,
photracs 07f9532, photracs_frontend 2718df4, photracs_tests_ui 1338440,
photracs_docs 8fd9202), machine 16 cores, 30 GB RAM.

- **Old gate**: the pre-speed scripts of both gates (`git show` of
  `photracs` and `cyrodracs` `tools/gate.sh` before the first GS1
  commit, into a scratch folder; only the old full gate's path to the old
  small gate changed), run with `CYRODRACS_WORKSPACE` as `full --strict`
  on the current runners without options (one plain `run.sh` each, the
  behaviour before GS3).
- **Compare tool** `cyrodracs/tools/gate-compare.py OLD NEW [OLD_REPORTS
  NEW_REPORTS]`: console outputs (or folders with `console.log` and
  `reports/<suite>/`) of two runs; compares the verdict, the set of check
  lines (paths, hashes, times, dates, `(rc N, see …)`, `--stage <stage>`,
  `(as at start)` and `(N shards)` masked; `UI shards: …` lines are only
  listed), the counts per suite and, with reports, every test case
  (`class#name`) and its outcome; it reads the timing table (start column,
  `DONE` build lanes, "not run") and the lines of a red run ("prepare:
  red", "stage A: red", "not run (stage A is red)") without comparing
  them. Exit 0 = same, 1 = different. Its tests: section 9 of
  `cyrodracs/tools/test-gate-lib.sh` (113 checks in all).
- **Result**: old against each of the three new runs `gate-compare: SAME
  (verdict GREEN, 60 checks, 8 suites with counts, test cases compared)`:
  framework 98, flutter 102, demo 244, demo-ui 40/0/7, backend 227,
  webapp 1, importer 38, ui 174 (the union of the two shards' reports =
  the 174 test cases of the single run, each with the same outcome); 790
  test cases compared by name in all.
- **Stability**: three new `full --no-skip` runs in a row green (GCP3 not
  counted).
- **Skip**: `full` right after, nothing changed: green in 14 s, the 10
  expensive suites `SKIP … unchanged since …`.
- **Failure paths**: a failing assertion in a backend test
  (`LensCertaintyTest`) and in a UI test (`AppLoadsTest`, shard 1), not
  committed: `full` red, exit 1, `FAIL  backend tests: 226 passed, 1
  failed, 0 skipped` and `FAIL  ui tests: 173 passed, 1 failed, 0 skipped`
  with the last 15 log lines naming the assertion, every other lane
  finished; the drift check of `cyrodracs_docs` was red too (two guide
  pages track the changed test files), as it should be. Ctrl-C during the
  UI shards: exit 130, no listener left on the UI ports, no java or
  browser process of the gate left. A second gate (either gate) during a
  run: `REFUSED … gate lock … pid …`, exit 2.

| Run (same commits) | Result | Wall time | Peak load (1 min) |
|---|---|---|---|
| old gate, `full --strict`, serial, one UI run | GREEN | 1744 s (29 min) | 5.1 |
| new gate, `full --no-skip`, run 1 | GREEN, SAME | 958 s (16 min) | 8.5 |
| new gate, `full --no-skip`, run 2 | GREEN, SAME | 965 s (16 min) | 8.5 |
| new gate, `full --no-skip`, run 3 | GREEN, SAME | 963 s (16 min) | 6.5 |
| new gate, `full`, nothing changed | GREEN, all suites skipped | 14 s | 2.3 |
| new gate, `full`, photracs and photracs_tests_ui changed (broken tests) | RED as intended | 749 s (12.5 min) | 7.7 |

Where the new full run spends its time (run 1): stage A 9 s (builds
up to date), the `ui` lane 731 s (shards 712 s and 720 s), beside it the
short lanes (all done by +146 s), then `framework-gate` 218 s (its
`demo-ui` 218 s, the other lanes beside it). The floor is the UI shards
plus the demo's browser tests (G6 = A); when the framework or the
library changed, stage A adds the builds (framework install, backend
jars, web builds; about 3–4 min by the plan, not measured here). A change to the
photo app alone skips the framework gate's suites: about 12.5 min.
