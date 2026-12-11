---
covers:
  cyrodracs_frontend:
    - lib/widgets/test_id.dart
    - lib/backend_url.dart
    - lib/main.dart
    - test/models/app_config_node_test.dart
  photracs_tests_ui:
    - run.sh
    - testkit/src/main/java/cyrodracs/testkit
    - suite/src/test/java/photracs/tests/ui
verified:
  cyrodracs_frontend: 106b159
  photracs_tests_ui: 2be6b69
---

# Testing

cyrodracs is tested on three layers. Each test belongs on the **lowest layer
where the behaviour can go wrong**; only what needs the whole system is
tested through the browser.

| Layer | Where | Run | Tests |
|---|---|---|---|
| Backend | `cyrodracs/src/test` | `cd cyrodracs && ./mvnw test` | configuration, schema, queries and mutations, expressions, against the test database |
| Frontend | `cyrodracs_frontend/test` | `cd cyrodracs_frontend && flutter test` | Dart logic without a backend, e.g. how the configuration response is parsed |
| UI | `photracs_tests_ui` | `photracs_tests_ui/run.sh` | the core functions of the photo app, clicked through in a real browser |

The design and its decisions are in the spec `testing.md`.

## The UI tests

The UI tests are a small **smoke set**: what a person would click through
after a change to see that the app still works. Opening lists, filtering,
sorting, paging, opening forms, creating, editing and deleting a camera,
the admin view. They run against the real backend and the real Flutter
web app, with Playwright for Java and JUnit 5.

### Running them

```bash
photracs_tests_ui/run.sh                     # all tests
photracs_tests_ui/run.sh -- CameraListTest   # only matching tests
photracs_tests_ui/run.sh --headed            # watch it: visible browser, pauses, clicks marked red
photracs_tests_ui/run.sh --help              # all options
```

The output is a few lines:

```text
UI tests  snapshot 2026-12-11 (6fe13b37e699)  backend adca997  frontend b7676af
PASS 17  FAIL 0  SKIP 0   36 s
```

A failed test adds its name, the first line of the error with the element
it waited for, and a folder with `screenshot.png` and `trace.zip`. The
trace is a step-by-step recording of the test (page, clicks, network);
open it with `npx playwright show-trace <file>` or on
<https://trace.playwright.dev>, which reads the file locally in the
browser. Exit code 0 means all passed, 1 a test failed, 2 the run itself
failed (build, start, database check).

### What `run.sh` does

1. Builds the backend jar and the web app, but only when their code
   changed since the last run. The web app is built with two settings:
   `--dart-define=E2E=true` and
   `--dart-define=BACKEND_URL=http://localhost:8181`.
2. Copies the test database `snapshot/photracs.db` into a new temporary
   folder.
3. Starts the backend on port 8181 against that copy, and a static web
   server for the web app on port 8282. The bootstrap database is created
   by the backend in the temporary folder, pointing at the copy;
   `run.sh` checks that before the tests start.
4. Runs the tests, stops both servers and prints the summary.

Every run starts from the same data, and the development database is
never touched.

### How the tests find widgets

Flutter web draws the whole app on a canvas; a browser test sees no
buttons or fields in the page. With **semantics** switched on, Flutter
adds a hidden tree of HTML elements that describe the widgets (the tree
screen readers use). The build setting `E2E=true` switches it on at
start-up in `main()`.

Widgets the tests need are wrapped with `testId(id, child)` from
`lib/widgets/test_id.dart`. Flutter writes the ID into the hidden tree as
the attribute `flt-semantics-identifier`, and the tests look elements up
by it. The IDs are built from **configuration codes**:

| Test ID | Element |
|---|---|
| `menu.cameras` | the node of the view `cameras` in the navigation tree |
| `grid.cameras` | its grid; `grid.cameras.total` the "(N total)" text |
| `grid.cameras.row.214.name` | the `name` cell of the camera with id 214 |
| `grid.cameras.row.214.edit` | its edit button (`.delete` the delete button) |
| `filter.cameras.name`, `sort.cameras.name` | the filter input and the sort toggle of the `name` column |
| `grid.cameras.add`, `.reload`, `.clearFilters`, `.page.next`, … | the buttons of the list |
| `form.camera`, `form.camera.save` | the open form `camera` and its save button |
| `field.camera.releaseYear` | a field of that form |
| `grid.cameraProducer.lensMountMappings…` | a GRID element inside the form `cameraProducer`, with the same row, filter and button IDs |
| `path.0`, `path.1` | the entries of the editor path above the form |
| `dialog.confirm`, `dialog.cancel` | the buttons of a confirmation dialog |

Because the IDs come from configuration codes, renaming a code breaks the
tests that use it. That is intended: the codes are part of the app's
interface.

Without semantics the IDs cost nothing, so they are always in the code,
not only in test builds.

### Things that behave differently than in a normal web page

`testkit` hides these in its helpers; they matter when you write a new
helper.

- **The grid only builds what is on screen.** Rows that are scrolled
  away, or on another page, have no elements. Tests find a row by
  filtering, not by scrolling.
- **Menu nodes open on double-click**, and Flutter ignores a second click
  that comes less than 40 ms after the first. `FlutterUi.doubleTap` clicks
  twice, 100 ms apart. Elements without their own click handler are
  marked `pointer-events: none` in the hidden tree, so clicks are forced.
- **Typing goes through the keyboard.** The test clicks the field, selects
  all and types. Setting the value of the hidden input directly does not
  always reach Flutter.
- **A text field's value is only in the page while it has focus.**
  `Field.value()` focuses it first.
- **A cell's text appears twice** (the cell and its tooltip); the helpers
  return it once.
- **Plain texts are merged into their parent's label.** The list header,
  for example, is one element labelled "Cameras / (… total) / Page 1 of …".
  A text a test needs gets its own ID, like `grid.cameras.total`.

### The test data

`snapshot/photracs.db` is a committed copy of the development database:
the configuration (which defines the screens) and the camera data. It is
refreshed only on purpose:

```bash
photracs_tests_ui/run.sh --refresh-snapshot
```

copies `cyrodracs_db/appConfig.db` and records date, checksum and commits
in `snapshot/snapshot.txt`. Commit both with a message saying why. Refresh
when the configuration changed on purpose; a test that then fails is
either a regression or needs adjusting to the new screens.

Tests check facts that do not change with ordinary data entry ("camera
214 is the Nikon F2S from 1973-01"), or they ask the backend for the
expected value (`GraphQl.query(...)`) and compare it with the screen: the
total of a list, the rows of a page, the sort order. Tests that change
data create their own record with a unique name (`e2e-<time>`) and only
edit and delete that one; they run last.

## Writing a UI test

A shortened excerpt of `CameraListTest`:

```java
@UiTest                 // browser, trace on failure, Page parameters
@Order(3)               // read-only classes first; data-changing ones last
@TestInstance(TestInstance.Lifecycle.PER_CLASS)
class CameraListTest {

    private EntityList cameras;

    @BeforeAll
    void openList(Page page) {
        FlutterUi.open(page);
        cameras = EntityList.open(page, "cameras");
    }

    @Test
    @Order(3)
    void filterByName() {
        cameras.filter("name", "Nikon F2S");
        assertEquals(List.of("214", "215"), cameras.rowIds("name"));
        assertEquals("Nikon F2S", cameras.cellText(214, "name"));
        cameras.filter("name", "");
    }
}
```

The classes in `testkit` (package `cyrodracs.testkit`) know nothing about
the photo app; they work for any application built on cyrodracs:

| Class | For |
|---|---|
| `UiTest` | marks a test class: one browser per class, trace and screenshot kept only for failed tests |
| `FlutterUi` | open the app, double tap, wait for a GraphQL operation, type, read text |
| `EntityList` | an entity list: open, total, filter, sort, pages, row IDs, cells, add, edit, delete |
| `EntityForm`, `Field`, `FormGrid` | an open form: field values, typing, choosing in a select, saving, GRID elements |
| `GraphQl` | expected values from the backend |
| `TestIds` | builds the test IDs; it must match `testId()` calls in the frontend |

Wait for what the app does, never for a fixed time: the helpers wait for
the GraphQL response a click causes (`ViewData` for a list,
`LoadFormData` when a form opens, `SaveFormData` when it is saved).

A new widget the tests need: wrap it with `testId(...)` in the frontend,
add the ID to `TestIds` and, if it belongs on a main screen, to
`TestIdsTest`, which checks that the expected IDs are present.
