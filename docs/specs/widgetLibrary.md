---
status: in-progress
topic: "Widget library: one renderer for app and config forms, a Flutter-free core, models, renderers, descriptions, events"
area: frontend
status_note: "decided 2026-12-25 (parley topic t0-widgets, WL0–WL33); phases WB0–WBR2 in two releases, 0.5.0 and 0.6.0 (WG12); built up to WB8 (0.6.0: the generic list query, no select fallback; the testkit waits on the form's checking marker; the config editor's sort field drawn from a coded form; design tokens in the core; display widgets Alert, Badge, Chip, Card, status dot as configurable element types with a tone, V0068, their on-colours provisional; goldens of every gallery entry; the public API: widget registry through runCyrodracsApp, widgets.dart and core.dart experimental until 1.0, dart doc and the public-members lint; 0.5.0 released and pushed 2026-12-26; the gate's release-gap rule for V0068, coordination G4 A; 0.6.0 released locally in WBR2: tags v0.6.0, apps on it, held tests committed, V0068 on the dev databases, the demo uses the registry for status dots, dev-app marker removed; push open)"
---

# Widget library (T0)

Every form in cyrodracs, an app form and a form of the config editor, is
drawn by **one renderer** from **one widget library**. An app form's
elements come from the configuration; a config form's elements are
assembled in code. Both end in the same element descriptions and the same
widgets, so a coded form and a configured form behave the same way, and a
new widget works in app forms and in the editor at once.

This spec was written from the discussion in the parley topic
`t0-widgets` (rounds 1–37, 2026-12-25) and its six reviews. Class and
method names are the agreed proposals; the code may refine them, and the
implementation notes (WG13) record what was built.

Code cites this spec as `widgetLibrary.md WGn.m`, never as "T0" alone
(`testing.md` has its own T sections).

## WG0 Decisions and this spec

The decisions of the discussion carry the prefix WL; this spec uses WG
(WL would clash with them). Where each decision is written down:

| Decision | Content | Section |
|---|---|---|
| WL0, WL1 | one renderer for app and config forms; field widgets public | WG1, WG8 |
| WL2 | `FormDataSource` with two implementations | WG5 |
| WL3 | build in steps, foundation first | WG12 |
| WL4 B | value, record and list models with renderers; server list providers | WG4, WG5 |
| WL5 | three layers | WG2 |
| WL6 | catalog and contract; display widgets; gallery | WG8, WG9, WG10 |
| WL7, WL31 | Flutter-free core in the folder `lib/core/`, guarded by an import check | WG3 |
| WL8 C | action model and event model | WG11 |
| WL9 | test IDs and accessibility labels derived from the descriptions | WG9.2 |
| WL10 | goldens | WG10.4 |
| WL11 | change tracking in the record model | WG4.3 |
| WL12 | design tokens | WG9.3 |
| WL13, WL21 | two releases | WG12 |
| WL14 | editor proof on an existing list | WG6 |
| WL15, WL22 | `FormController`, lifetime | WG4.4, WG4.5 |
| WL16 | where templates run | WG4.6 |
| WL17 B, WL20, WL26 | the generic list query; no select fallback | WG5.2–WG5.4 |
| WL18, WL19 | how events travel; the framework's own steps | WG11.2, WG11.3 |
| WL23, WL27, WL32 | review corrections | WG7–WG13 |
| WL24, WL25 | order of the steps; T1 in two parts | WG12 |
| WL28, WL29 | daily app on a release; check points and pushes | WG12.4 |
| WL30 | this spec's prefix WG | WG0 |
| WL33 B | phases into the Work tab | WG12 |

## WG1 Purpose and scope

### WG1.1 What T0 delivers

- One renderer for app forms and config forms (WL0 A).
- A Flutter-free core with models, renderer rules, descriptions, the form
  controller, the event tree and the action model.
- Public field widgets in `lib/widgets/fields/`, one file and one widget
  test each; a widget gallery.
- In 0.6.0: a generic list query, the first config node type drawn from
  a coded description, display widgets, design tokens, goldens and the
  public API.

### WG1.2 What T0 does not change

- In 0.5.0 app forms behave exactly as before (acceptance list WG7);
  nothing new is public, so photracs and the demo move by a tag bump.
- Nothing changes for the administrator: `DataForm` elements are
  configured in the config editor as today.
- Other renderer work (form layout, trees, filters, computed fields, the
  advanced filter editor) waits for 0.5.0 and is built on the
  `FormController`.

## WG2 Three layers

| Layer | What it is | Where it lives |
|---|---|---|
| 1. Widgets | a model goes in, a renderer decides how it looks | the Flutter binding (`cyrodracs_frontend/lib/widgets/…`) |
| 2. Element descriptions | plain objects, serialisable as JSON: widget, model path, renderer, options | the core (`lib/core/`) |
| 3. Configuration | `DataForm` / `DataFormElement` nodes in the database; loading them produces layer-2 descriptions | server and core |

The form renderer does one thing: it turns descriptions (layer 2) into
widgets (layer 1).

## WG3 Core and binding

### WG3.1 The core

The core is the folder `lib/core/` of `cyrodracs_frontend` (WL31 A), pure
Dart: models, renderer rules, element descriptions, data source
interfaces, the form controller, the event tree, the action model, design
tokens and `Text`. It must not import `package:flutter` or any widget file
of the library.

### WG3.2 The import check

A test next to `test/boundary_test.dart` reads every file below
`lib/core/` and fails on an import of `package:flutter`, `dart:ui` or a
library file outside `lib/core/`. The core's tests live in `test/core/`
and run with the library's `flutter test` (`flutter test test/core/`);
no new gate lane.

### WG3.3 No second package

No separate Dart package while there is no second user, so the lock
tools and the release check stay as they are. A package
`cyrodracs_ui_core` can be split off later without code changes inside
the folder.

### WG3.4 The binding

The Flutter binding draws what the core says: widgets, theme, focus,
gestures. Its listeners are Flutter `Listenable`s over the core's small
synchronous listeners.

### WG3.5 No GraphQL library in the core

The core defines a small transport interface (operation name, variables,
result); the binding passes the real GraphQL client or the test fake.

## WG4 Models, renderers and the form controller

### WG4.1 Models

- **Value model**: one value, read-only flag, message.
- **Record model**: an object with several fields.
- **List model**: many items with search, page and total, for example
  the candidates of a select or the rows of a grid.

### WG4.2 Renderers

A renderer decides how an item looks: a template such as
`{{key}} · {{words}}` or a function in code. The same record drawn as an
Alert, a Badge or a list line differs only in its renderer.

### WG4.3 Change tracking

The record model keeps its state in one place: start values and changes
(dirty, which fields were touched; the touched set separate from dirty),
and per field visible, editable and its message. Rules run when the model
changes; widgets only read the flags. "Unsaved changes" comes from here,
using today's `formValuesEqual`. An undo is not part of T0.

### WG4.4 The form controller

`FormController` (core) owns the record model and the data source and
runs check and evaluate with today's sequence rules: the newer answer
wins. It holds the messages, which messages are shown, the sequence
numbers and "first evaluation done"; focus and "typing" stay in the
screen. Pending child rows are a list model of record models. A new child
row is edited in its own frame and handed to the parent's list on Save,
as today; pending rows can only be removed, not edited again. Rules of
config forms in Dart are UI-only; validity stays on the server.

### WG4.5 Lifetime

The editor stack's frame (`EditorFrame`) owns its controller, so the
controller survives rebuilds. The stack calls `dispose()` on every way
out (back, close, save, replace); answers that arrive later are dropped.
In the config editor the panel keeps one controller per node id across
tree reloads.

| State | Held by |
|---|---|
| values, start values, touched, dirty | controller (record model) |
| messages, shown messages, sequence numbers, first evaluation done | controller |
| pending child rows | controller (list model) |
| focus, typing, scroll position, open dialogs | screen |

### WG4.6 Where templates run

Lists from server providers are rendered on the server (Mustache, as
today) and arrive finished. For records already in the browser the core
has a small template subset: placeholders, sections, dotted paths and
separators. One table of test cases is run by the Java and the Dart
tests. Display templates in the configuration are record templates (the
subset, no words).

### WG4.7 Text

The core defines `Text` in T1's shape: a key with values, a literal, or a
composite, with a stub resolver. In 0.5.0 existing words become
`Text.literal(…)`; no keys are invented. Dates and numbers are formatted
behind a core interface; the binding passes the `intl` one; one shared
table of format cases runs in Java and Dart.

## WG5 Where the data comes from

### WG5.1 FormDataSource

The renderer never calls the server itself. It gets a `FormDataSource`
with load, save, check, candidates (for selects) and rows (for grids):

- `EntityFormDataSource`: app forms; today's GraphQL calls
  (`LoadFormData`, `CheckDataForm`, `SaveFormData`, …), operation names and
  variables byte for byte, behaviour unchanged.
- `ConfigNodeDataSource`: config forms; values from and to a config
  node, options from code lists, checks from the config checker
  (`configIssues` filtered by node; a node-scoped check endpoint later).

### WG5.2 The generic list query (0.6.0)

One paged search query fills list models from server list providers: the
existing entity providers plus texts, config codes, enum values and
types. It takes a provider name, a renderer code, a search and a page
(with a size cap), never template text. The server checks that the
renderer fits the provider. Search and filter run over the whole table;
the page only limits how many matches come back. Its filter rule is the
list-view rule; a provider whose filter needs a form is flagged, and the
checker warns when a coded form uses one. It replaces
`entitySelectOptions`.

### WG5.3 Two list sources in the core

- `ElementCandidates(form, element)` for app fields: today's calls,
  unchanged; the server adds the field's convenience filter.
- `ProviderList(name, renderer)` for coded forms. Built-in lists carry
  the reserved prefix `cy:` (`cy:elementTypes`, later `cy:texts`).

A unit test checks that no configured element uses `ProviderList`.

### WG5.4 No quiet fallback

Today a select falls back quietly to the unfiltered list when its first
evaluation fails. With 0.6.0 it shows "options could not be loaded, try
again" and no options.

### WG5.5 Permissions

Who may see which records is not checked by T0. The roadmap track
"Logins and permissions" (server-side, per record, including label paths)
is a must before the first login.

## WG6 Config forms in code

A config form is assembled in code as descriptions and drawn by the same
renderer through `ConfigNodeDataSource`:

```dart
final form = FormDescription('cyConfig_element', elements: [
  ElementDescription.select('type',
      provider: 'cy:elementTypes', renderer: 'elementType'),
  ElementDescription.toggle('visible'),
]);
FormRendererView(form: form, data: ConfigNodeDataSource(nodeId));
```

Nothing is stored, so the editor works even when the configuration is
broken. Coded form codes have no dot and the reserved prefix `cyConfig_`,
so they fit the dotted test IDs; the checker rejects app form codes with
that prefix. Every coded config form is built in a unit test. The 0.6.0
proof (WB5b) draws one config node type on a list that exists today; the
remaining node types follow in later runs until the hand-built editor
panel is gone. T1's key picker is built on the same path after 0.6.0.

## WG7 What the move must keep (acceptance list)

| Behaviour | Proof |
|---|---|
| check and evaluate: the newer answer wins; messages shown as today | `validity_test`, `form_values_test`, `new_record_test` unchanged; new core test "two overlapping evaluations, the older answer arrives last" |
| a new record sends only touched fields; "unsaved changes" by `formValuesEqual`, touched set separate from dirty | the four existing tests on these rules |
| year picker 300 ms debounce; searchable select timing | both widget tests and the two UI tests; the timings are part of the contract |
| editor stack: back with pending rows, back to a level with the unsaved-changes dialog, child of an unsaved parent | new widget tests (WB4a-0, WB4a) plus one demo UI test (parent/child) |
| grid pending rows (`gridElement.md` G7.8, CF3.4.4) and grid delete | the five grid widget tests and two UI tests; own check point |
| a filtered select waits for the first evaluation; back from a row: one evaluation, filtered options | new widget test |
| test IDs and the words the suites match | new widget test comparing all test IDs and words of a sample form before and after |
| GraphQL operation names and variables the test kit waits on | `EntityFormDataSource` keeps them byte for byte |
| controller lifetime: closing a form during a check; listener count after 10 returns from a row | new unit test and widget test |

"Today's widget tests unchanged" means: in WB4b1/WB4b2 only the harness
support code (`test/support/form_harness.dart` and the AppView harness
from WB4a-0) may change; the test bodies stay as they are.

## WG8 The widget catalog

### WG8.1 Groups

| Group | Widgets |
|---|---|
| Input | text, password, number, date / time / year pickers, select, searchable select, multi-select, radio and checkbox group, checkbox, toggle, slider, rating; later text with completions, expression editor (code-only), T1's key picker |
| Display | label, locked value, field message; new in 0.6.0: Alert, Badge, Chip, Card, status dot |
| Collection | grid / table, entity list |
| Layout | form column, form table |

### WG8.2 Configurable and code-only types

Element types are configurable (in the Java enum, stored, in the
editor's type list) or code-only (Dart only, never stored, for example the
expression editor). New configurable types need the enum, the checker,
the editor's type list, the testkit walker and, if new config types are
needed, a V script.

### WG8.3 Invalid descriptions

The placeholders for an unknown type and a broken binding stay. A missing
label is a config issue for configured forms and a test failure for coded
ones.

## WG9 The widget contract

### WG9.1 Model and renderer

Every widget takes a model and a renderer, and supports the same states:
read-only, disabled, loading, error message. Texts only as `Text`, never
literal words. The parts that need no Flutter (model, renderer rule,
description, test ID names, states) live in the core.

### WG9.2 Test IDs and accessibility labels

Widgets do not set them. The renderer derives both from the description
by one scheme: today's `field.<form>.<element>` (`testing.md` T4.2),
extended to config forms. A widget adds part suffixes (`.search`, a year
button) only through one helper, from the base ID it is given. The config
editor's existing IDs stay as aliases. Accessibility labels sit on the
input's own semantics, not on the test-ID container. A check lists
descriptions without a usable label.

### WG9.3 Design tokens

Colours, spacing and type only from design tokens in the core: colour
roles (primary, warning, error, success, surface), spacing steps, type
sizes, corner radius; the binding maps them to `ThemeData`. Tokens ship in
0.6.0; until then the moved widgets take colours from the theme through
one helper. Tokens supersede `frontendStyling.md` S2 and S5 for the moved
widgets; the remaining direct colours follow later.

### WG9.4 Budgets

A keystroke in a 40-field form with a 200-row grid redraws only the
changed field within one frame; the gate grows by at most 5 minutes.
Measured by a core benchmark (WB1b), a widget test with a rebuild counter
(WB4b2) and the gate baseline from `gate-compare.py` taken in WB1a.

## WG10 Testing

### WG10.1 Core

Plain unit tests in `test/core/` (models, renderer rules, the JSON of
descriptions, the template and format tables) plus the import check.

### WG10.2 Widgets

One Flutter widget test per widget: value in, value out, focus,
read-only, message.

### WG10.3 Gallery

A screen showing every widget with sample models and a fake data source,
so it runs without a backend. In 0.5.0 it lives in the library
(`lib/gallery/`) and is reached as a route inside it (an Admin tab
"Widgets"), so no public API is needed.

### WG10.4 Goldens (0.6.0)

Each gallery entry drawn and compared with a stored picture, light only,
with a bundled font. An intended change updates the picture in the same
commit.
Built in WB7b: `test/goldens/gallery_golden_test.dart`, pictures in
`test/goldens/gallery/` (WG13).

### WG10.5 Browser

The test kit's `Field` drives app forms and config forms the same way. In
0.6.0 it waits for a neutral "checking" marker set by the form controller
instead of the `CheckDataForm` call. The testkit is released with the
library. Built in WB5a (`testing.md` T8.3): the marker is one semantics
node of the renderer, `form.<form>.checking` while the controller checks
(a check, evaluation, load or save in flight, or the first evaluation
not answered yet), else `form.<form>.checked.<n>` with the number of
checks ended; no label, role or action.

## WG11 Actions and events

### WG11.1 Actions

Buttons and menu entries draw an action model: `Text` label, icon,
enabled and the reason when not, confirmation, running. Actions are what
a user can trigger; events are what happened. Both live in the core.

### WG11.2 How events travel

An event starts at the node that emits it and climbs a logical tree of
core nodes, synchronously, innermost first: element → form controller →
editor frame → app. The controllers set the parent links: a child row's
frame hangs under its parent frame, and a dialog emits on the node of the
element that opened it. `on()` returns a subscription that the binding
cancels in dispose; events raised during a delivery wait until it ends;
a listener that throws is logged and skipped. A parent sends a command to
one known target ("reload", "refresh"). There is no Dart `Stream`.

### WG11.3 The framework's own steps

The framework's own steps (reset dependents → check/evaluate → change
tracking → frame) run on model listeners in a fixed order. `ValueChanged`
is emitted only after the model has settled. Handling an event stops it
for outer listeners only, never the framework's steps.

### WG11.4 Custom and configured events

An app defines custom events as typed classes (`extends CyEvent`) and
emits them with `context.emit(…)`, which finds the nearest core node.
Later the configuration names events and reactions; `reloadOnChangeOf`
becomes the first configured reaction (WB4b2). Server events will enter
at the app level.

## WG12 How it gets built

### WG12.1 Release 0.5.0

| Phase | Content |
|---|---|
| WB0 | this spec, its registration, the roadmap entry |
| WBD | dev-app guard: the daily photo app builds on a released tag |
| WB4a-0 | tests first, on today's code |
| WB1a | the core folder: moves (`lib/models/*`, debouncer, `like_pattern`, with re-exports) and the import check; gate baseline |
| WB1b | the core API: `Text`, description v1 with round trip, template subset, models, `FormController`, transport, event tree, actions; benchmark |
| WB4a | the controller behind today's renderer (a rollback point) |
| WB3a1, WB3a2, WB3c | field widgets on the real models; gallery; buttons on actions |
| WB3b | the form grid onto list models |
| WB4b1 | the renderer on descriptions (one revertable commit) |
| WB4b2 | events wired, `reloadOnChangeOf` as first reaction, budgets |
| WBR1 | release 0.5.0 |

### WG12.2 Release 0.6.0

WB2 (generic list query), WB5a (testkit waits on the neutral marker),
WB5b (editor proof), WB7a (tokens), WB6 (display widgets), WB7b (goldens),
WB8 (public API: `WidgetRegistry` through `runCyrodracsApp`, a separate
`widgets.dart` marked experimental until 1.0, dart doc and the "public
members documented" lint), WBR2 (release 0.6.0).

### WG12.3 Description v1

v1 is today's `DataFormElement` field for field, plus `v` (= 1), `widget`
and `renderer`. Loading a `DataForm` into descriptions is a 1:1 mapping
with a round-trip test. The checker warns when the configuration uses
element types newer than the app's library.

### WG12.4 How the run is carried out

- During T0 the photo dev app builds on a released tag held in the
  ignored marker file `photracs/.cache/t0-run`: v0.4.0 until WBR1, v0.5.0
  until WBR2, then the marker is removed. WB6's V script reaches the dev
  database only at WBR2, after a `_pre_` backup.
- Each green full check point is recorded in the Work tab; after it the
  user is asked for a push word for every repo with commits. Rollback is
  "back to the last green check point".
- Each code phase re-reads the guide pages its code touches and marks
  them verified, so every full check point is green.

### WG12.5 Order against other tracks

T1's server side and Texts screen start after 0.5.0, its key picker
after 0.6.0. Renderer work of other tracks waits for 0.5.0. The lens
track's remaining phases (B11–B13) do not touch the renderer.

## WG13 Implementation notes

- 2026-12-25: WB0, this spec.
- 2026-12-25: WB1a, the core folder `cyrodracs_frontend/lib/core/`: the
  pure-Dart `lib/models/*` moved to `lib/core/models/`, the debouncer and
  `like_pattern` to `lib/core/`; the old paths re-export them. Tests in
  `test/core/`; the import check `test/core/core_imports_test.dart`
  (WG3.2, also no GraphQL library); the gate baseline (WG9.4) in
  `test/core/gate_baseline.md` (wall time 635 s, times copied from
  `timings.tsv`: `gate-compare.py` compares counts, not times).
- 2026-12-25: WB1b, the core API in `lib/core/`, nothing exported yet:
  `text.dart` (`Text.key/literal/composite`, `StubTextResolver`),
  `description.dart` (`FormDescription`, `ElementDescription` v1 with
  `v`, `widget` = the type's name, `renderer`; mapping from and to
  `DataForm`/`DataFormElement`, round trip over the test shapes),
  `template.dart` (`renderTemplate`: placeholders, dotted paths, `{{.}}`,
  sections, inverted sections, comments), `notifier.dart`,
  `value_model.dart`, `record_model.dart` (`FieldState`, touched separate
  from dirty, `formValuesEqual`, per-field listeners), `list_model.dart`,
  `form_data_source.dart` (interface incl. `evaluate`, `ElementEvaluation`,
  `ListPage`), `form_controller.dart` (today's check and evaluate sequence
  rules, `dispose()`), `transport.dart`, `events.dart` (`CyEvent`,
  `CoreNode`, `ValueChanged`, commands), `action.dart` (`ActionModel`).
  The template table `test/core/template_cases.json` has an identical copy
  in `cyrodracs/framework/src/test/resources/widgets/`, run by
  `LabelRendererTableTest`; the Dart test checks both copies are equal.
  Outside the table: a missing name (empty in Dart, the server throws),
  standalone tag lines (the server strips them). Core benchmark
  (`test/core/benchmark_test.dart`): 1000 changes on 40 fields and a
  200-item list in about 15 ms.
- 2026-12-25: WB4a, the controller behind today's renderer:
  `FormRendererView` reads its state from a `FormController` (record model:
  values, start values set once, touched set; messages, shown messages,
  sequence numbers, evaluation answers, first evaluation done), on
  `EntityFormDataSource` (`lib/basic/entity_form_data_source.dart`: LoadFormData,
  LoadFormDefaults, Evaluate, CheckDataForm, SaveFormData, EntityOptions,
  EntitySelectCandidates, GridData as before; selects and the form grid
  still call themselves until WB3). `EditorFrame` owns the controller
  (`formState`, `baseline`, `touched` read from it) and its pending rows
  (`PendingChild` is a record model, `pendingRows` a list model shared with
  the controller); the stack disposes it on `pop`, `popTo` and `clear`,
  AppView clears the stack in its dispose. Messages, evaluations and "first
  evaluation done" stay per shown form (`beginView`/`endView`): a form built
  again after a row's form starts them anew and drops answers of the
  earlier one, as today. A form outside the stack makes its own controller
  and disposes it. Tests: `test/core/form_controller_lifetime_test.dart`,
  `test/widgets/controller_lifetime_test.dart` (late check answer dropped;
  listener counts after 10 returns from a row),
  `test/widgets/entity_form_data_source_test.dart`.
- 2026-12-25: WB3a1, field widgets in `cyrodracs_frontend/lib/widgets/fields/`
  (one file and one test in `test/widgets/fields/` each): `TextInputField`
  (text, e-mail, long text), `PasswordField`, `NumberField`, `DateField`,
  `TimeField`, `DateTimeField`, `DateRangeField` (with the shared
  `PickerTextField`), `YearMonthField`, `YearPickerField`, and the display
  bits `FieldMessage` and `LockedValue`. Base `FieldWidget` /
  `FieldWidgetState` in `field_model.dart`: a `ValueModel` and a `Text`
  label; read-only and message from the model. A field reads the value
  when it is built and writes the user's changes (today's fields were
  uncontrolled too); the renderer passes a `BoundValueModel`, a view of one
  record field whose writes go to `_updateValue` every time, with
  `ChangedBy.pick`/`step` for the year picker's buttons. The part-ID helper
  `partTestId(base, part, child)` (`field_ids.dart`, WG9.2) came early, for
  the year picker and the locked value. Colours: `FieldColors.of(context)`
  in `lib/theme/field_colors.dart` (WG9.3); the colour check
  `test/widgets/fields/field_colors_check_test.dart` fails on `Colors.`,
  `Color(` or `BootstrapTheme` in `lib/widgets/fields/`. IDs, words and the
  pinned tests unchanged (`form_ids_words_test` on its fixture).
- 2026-12-25: WB3a2, `SelectField`, `SearchableSelectField`,
  `MultiSelectField`, `RadioGroupField`, `CheckboxGroupField`,
  `CheckboxField`, `ToggleField`, `SliderField`, `RatingField`. The
  searchable select takes its candidates from the caller (`fetchPage`), so
  `_EntitySelectField` keeps its `EntitySelectCandidates` call byte for
  byte; the entity select's dropdown (its own `EntityOptions` call) and the
  form grid stay in the renderer (WB3b). The search widget
  (`EntityRefFilterInput`) names its parts through `partTestId`. Fields
  that read a value on every build today (select, radio and checkbox
  groups: the extra entry of a stored value) read the bound model on every
  build too.
- 2026-12-25: WB3c, the gallery `lib/gallery/widget_gallery.dart`
  (`WidgetGallery` on `GalleryDataSource`, a `FormDataSource` in memory):
  every field widget, the labels, locked values, the field message and the
  action buttons on sample models, switches for read-only and messages;
  test IDs `gallery.<entry>`. Reached as the Admin sub-tab "Widgets" after
  "Config editor" and "Config issues" (no suite counts or orders the Admin
  tabs). Buttons on actions: `ActionButton` (`lib/widgets/action_button.dart`,
  kinds elevated, text, icon, cell icon; label, icon name, enabled and the
  reason as tooltip, confirmation dialog with `dialog.cancel`/`confirm`,
  running drawn only with `showRunning`, so today's buttons keep their look
  while they work; a click while running does nothing). Drawn from actions:
  the form's Submit, the form grid's "+" and a pending row's remove, the
  unsaved-changes dialog's Cancel and Discard. The grid's delete with its
  own dialog, the path entries and the list view's buttons are left as
  they are. Test: `test/gallery/widget_gallery_test.dart`.
- 2026-12-25: WB3b, the form grid out of the renderer: `FormGrid`
  (`cyrodracs_frontend/lib/widgets/grid/form_grid.dart`) on list models.
  Stored rows: a `ListModel` (the caller's or its own) filled through
  `FormDataSource.rows(elementKey, entityId, values, sort: ListSort,
  filter: filter tree, page, pageSize)`; no page size = all rows (G1.6.4);
  `ListPage.unfilteredTotal` carries `baselineTotal` for the badge
  (G1.6.9). Pending rows: the controller's pending list model, the grid
  shows the `PendingChild`s of its table and listens to the model (G7.8,
  CF3.4.4 as before); a form outside the stack fills its own controller's
  list from `pendingChildrenByElement`. The interface grew
  `columnFilters(elementKey)` (ColumnFilterMetadata) and
  `resolvePendingPaths` (ResolveDotPathValues); `EntityFormDataSource`
  sends GridData, ColumnFilterMetadata and ResolveDotPathValues with the
  documents and variables of before (`page`/`size` only with a page
  size). The renderer keeps the row form's callbacks ("+", edit, delete
  with its evaluation, remove); the delete dialog stays the grid's own;
  the filter pickers (entity ref, enum) still call themselves. Tests:
  `test/widgets/grid/form_grid_test.dart` (on the fake data source in
  `test/core/fake_form_data_source.dart`),
  `test/widgets/entity_form_grid_rows_test.dart`.
- 2026-12-25: WB4b1, the renderer on descriptions. Loading a DataForm
  gives its description: `ConfiguredForms` (`lib/core/configured_forms.dart`)
  reads a configuration tree's forms as `FormDescription`s with the app
  view's former mapping (`test/core/configured_forms_test.dart` compares
  them field for field with that code); `ElementDescription` and
  `FormDescription` got the rules `bindingPath`, `isWritable`,
  `isReadOnlyGrid` and `hasEntity`. `EntityFormDataSource` loads the forms
  (`loadForms`: the unchanged `appConfig` query), works on descriptions
  (`description:`; `form:` with a `DataForm` still works and is read as
  one), and sends `DeleteGridEntity` (`deleteGridRow`); the entity
  select's `EntityOptions` and `EntitySelectCandidates` go through it
  (`options`, `candidates`). `AppView` builds no form and sends no form
  call; `EditorFrame.description` replaces `form`; `FormRendererView.form`
  is a `FormDescription`; it still picks the widget by `type` (v1:
  `widget` = the type's name). The switch is the one commit
  `27b872e` in `cyrodracs_frontend`. Proof of the calls:
  `test/widgets/form_calls_test.dart` compares operations, printed
  documents, variables and their order of two sessions with
  `test/fixtures/form_calls.json`, recorded on the code before the switch;
  among the existing tests only `test/support/` changed (`form_harness.dart`
  hands the renderer a description, `fake_graphql.dart` records the
  document). Left for later, as not part of this phase: the column-filter
  pickers (`entity_ref_filter_input`, `enum_filter_input`) still call
  GraphQL themselves (list views share them; WB2's list query is their
  place), the grid's delete keeps its own dialog, the G7.8 cache of
  pending paths stays keyed by pending index.
- 2026-12-25: WB4b2, events wired, budgets. The event tree: every
  element has a node (`FormController.element(key)`, parent the
  controller); the controller hangs under its frame's node
  (`EditorFrame.node`, set by `EditorFrame.controller`), a frame under the
  frame below it on the stack or under the stack's app node
  (`EditorStack(app:)`, set by `push`); `AppView` holds the app node. A
  form outside the stack hangs its own controller under the nearest
  `CoreNodeScope` (`lib/widgets/core_node_scope.dart`, the binding:
  renderer scopes for the form and each element, `context.emit(…)`,
  WG11.4). `setValue` emits `ValueChanged` on the element's node; the
  renderer calls `setValue(…, emit: false)` and `valueChanged` after it
  has started the check of a picked value, so the check still goes out
  with the values before the reload, as before (WG11.3 lists the reset
  before check/evaluate; the order of the calls is kept, `form_calls.json`
  unchanged). `reloadOnChangeOf` is the first configured reaction
  (`ReloadOnChangeOf`, `lib/core/reactions.dart`): attached by the
  renderer per shown form, it listens for `ValueChanged` on the controller,
  empties the writable dependents (touched), sends them the command
  "reload" (the renderer drops the shown label and redraws them) and
  evaluates once with the changed element; the reload counters of entity
  selects still come from every evaluation answer in `_evaluateForm`
  (also the first one and after a grid delete). A handled event (`stop`
  on the element) stops the reaction too. Rebuild budget (WG9.4):
  `_updateValue` no longer redraws the whole form but only the changed
  field (a per-element redraw signal); each element has its own Flutter
  `Form` around its widget, because one `Form` rebuilds all its fields on
  every change (`_ElementForm`: without the semantics node with the role
  "form" that `Form` adds, so the semantics tree is the same as before,
  compared node for node; a first try with a plain `Form` failed two demo
  UI tests, the slider's label was no longer found); Save validates and saves the page's form and the
  elements' forms, and announces the first message in form order (the
  forms announce nothing themselves). Measured by
  `test/widgets/budget_rebuild_test.dart` on the budget form: one
  keystroke rebuilt 13 339 widgets before (all 40 fields, 11 020 in the
  table), now 87 (45 in the field, 42 its selection handles in the
  overlay), nothing in the next frame; the core benchmark: 1000 changes
  in 16 ms; the gate budget is measured at WB7b against
  `test/core/gate_baseline.md`. Tests: `test/core/reactions_test.dart`,
  `test/widgets/event_tree_app_test.dart` (the path of an event up to the
  app, also from a row's form; listeners and commands after 10 returns
  from a row), `test/widgets/form_announcement_test.dart` (the announcement, green on
  the code before too; one semantics node with the role form). Among the existing tests nothing changed. Note for
  the public API (WB8): `ValueChanged` clashes with Flutter's typedef of
  the same name; app code that imports `material.dart` needs a `hide` or
  a prefix.
- 2026-12-25: WBR1, release 0.5.0 (local tags, not pushed yet):
  `cyrodracs` 371bc68 (reactor parent and every module's parent 0.5.0)
  and `cyrodracs_frontend` 59aca74 (`version: 0.5.0`), both tagged
  `v0.5.0`; photracs, its UI tests and web app, the demo, its browser
  tests and web app name `v0.5.0` (web app locks regenerated offline with
  `tools/update-lock.sh`). The dev-app marker `photracs/.cache/t0-run`
  stays at v0.4.0 until the tags are pushed and JitPack serves 0.5.0
  (WG12.4). App forms unchanged, nothing new public (WG7).
- 2026-12-25: WB2, the generic list query (0.6.0; `cyrodracs` f68a90d,
  `cyrodracs_frontend` 9295843). GraphQL
  `providerList(input: ProviderListInput!): ProviderListPage!` (input
  `provider`, `renderer`, `search`, `page`, `size`; answer `items`
  {`id`, `code`, `label`}, `totalCount`, `page`, `size` used,
  `formFiltered`), built by `ProviderListService`
  (`cyrodracs/framework/.../appconfig/service/`): the renderer must draw
  the provider's entity type; search over the renderer's search fields
  (as the select's search) and over the whole table; `size` default 25,
  capped at 50 (the searchable select's limit); the provider's filter by
  the list-view rule B4 (`FilterExecutor.listViewFilter`: fixed
  conditions only, the filter expression not run), `formFiltered` when it
  filters by expression. A refused list is a `BAD_REQUEST` naming the
  problem (`ProviderListRefusedException`). Built-ins in `BuiltInLists`:
  `cy:elementTypes` (renderers `elementType`, label in words, and
  `code`) and `cy:enumValues:<Enum>` for the eight configuration enums
  (renderer `code`); items with `code`, no `id`, searched over code and
  label. Any other `cy:` name is refused, so an app provider with the
  prefix is never listed; the checker warns about provider and renderer
  codes with it (`RESERVED_PREFIX`). Items are a GraphQL type that can
  grow fields (for `cy:texts`); `search` is one text the list matches.
  `entitySelectOptions` and `EntitySelectService.getOptions(provider,
  renderer)` are gone. Web library: `lib/core/list_source.dart`
  (`ElementCandidates`, `ProviderList` with `reservedPrefix`, the
  interface `ListQuery`), `ElementDescription.listSource(form)`
  (a configured element: by element; a coded element that names a
  `renderer`: by name), `ListPage.formFiltered`, the binding
  `GraphQlListQuery` (`lib/basic/provider_list_query.dart`, operation
  `ProviderList`); no screen uses it yet (first user WB5b). The select
  fallback is gone: a plain entity select whose first evaluation brings
  no options shows "Options could not be loaded, try again" and no
  options (`EntityFormDataSource.options` and
  `AppConfigService.fetchEntityOptions` removed). Real forms never relied
  on it: the server's first evaluation gives every editable, unlocked
  select its options. Tests: `ProviderListServiceTest` (framework),
  `ProviderListQueryTest` (demo: over GraphQL, cap, B4 with a filter class
  and an expression condition, fit, built-ins, RESERVED_PREFIX; held back
  until WBR2 because the demo names the released 0.5.0, decision G1 = A:
  demo tests of unreleased framework code are kept as patches in
  `cyrodracs_demo/.cache/held-tests/` and committed with the release),
  `test/core/list_source_test.dart` (no configured element uses
  `ProviderList`), `test/widgets/select_no_fallback_test.dart`,
  `test/widgets/provider_list_query_test.dart`. Changed for the planned
  change only: the AppView harness gives plain selects their options in
  the first evaluation, as the server does; the four `EntityOptions`
  calls left `test/fixtures/form_calls.json` (re-recorded: identical);
  test bodies that expected `EntityOptions` or answered it now put the
  options into the evaluation (`form_ids_words.json` unchanged). Left
  for later: the column-filter pickers keep their own scoped queries
  (`entityRefPickerCandidates`, `enumValuesForColumn`: asked by view
  column, so the column's filter applies; moving them to the by-name query
  would drop it); the checker's warning for a coded form on a
  `formFiltered` provider comes with the first coded form (WB5b).
- 2026-12-26: WB5a, the testkit waits on the neutral "checking" marker.
  Core: `FormController.checking` (a check, evaluation, load or save in
  flight, or a call run through `track`; and from `beginView` until the
  view's first evaluation answered), `checksDone` (how often checking
  ended), `checkingSignal` (its own listeners, so nothing else redraws).
  Binding: `CheckingMarker` (`lib/widgets/checking_marker.dart`), drawn by
  `FormRendererView` for every form with a code, in a `Stack`
  (constraints passed through, no clip) beside the scroll view: one node
  of 1 px at the top left, test ID `form.<form>.checking` or
  `form.<form>.checked.<n>`, no label, role or action, no taps; Save's
  check and save run as one through `track`. A plain presence marker was
  tried first and failed its widget test: a select's closing menu hides
  the form's semantics, and a check answering at once was never in the
  tree; hence the count. Test IDs and words unchanged except the marker:
  `form_ids_words.json` gained `form.sampleForm.checked.1`;
  `form_calls.json` unchanged. Testkit (`cyrodracs` testkit, public API
  kept, new `FlutterUi.waitForChecks`, `waitForFormChecked`,
  `waitForNoChecks`, `TestIds.checking`, `checkedPrefix`):
  `Field.focusAndWaitForCheck`, `EntityForm.save` (the response body
  still read from the save's response) and `saveBlocked`,
  `EntityList.edit`, `FormGrid.edit` and the walker's form openings and
  fill rounds wait on the marker (no more `LoadFormData`, `Evaluate`,
  `CheckDataForm`, `SaveFormData` waits, no `/graphql` request tracking
  in `WalkThrough`); list operations keep their names. Config forms get
  the marker through the renderer with WB5b (the hand-built panel has no
  controller, and the testkit drives none of its saves). Tests:
  `test/core/form_controller_checking_test.dart`,
  `test/widgets/checking_marker_test.dart`. Stress runs with 16 busy
  loops (load 20–30): demo 58/0/0 three times (586–627 s), photracs
  174/0/0 three times (2447–2463 s); one more photracs run, side by side
  with the demo runs and a second photracs run on other ports that shared
  its target folder (load 30), had one failure in `YearPickerTest` (two
  checks for three ▲ clicks: the clicks came more than the picker's
  300 ms apart; the test watches requests itself, not the marker) and is
  not counted. Release check U1–U3 green for both apps (the UI tests
  compile on the released testkit v0.5.0).
- 2026-12-26: WB5b, the editor proof (`cyrodracs_frontend` 52c0e97,
  `cyrodracs` c452a4d). The node type is the entity provider's **sort
  field**: the simplest node type with a list that exists today (WL3,
  WL14), its direction on the built-in list
  `cy:enumValues:SortDirection` (the first user of `providerList` in a
  screen). The element-type picker of the WG6 example is a field of the
  data form element, whose panel (binding picker, grid, rules) is far
  from the simplest. Coded form `ConfigForms.sortField`
  (`lib/core/config_forms.dart`, code `cyConfig_sortField`, entity value
  = the node type `SortField`): `code` (text), `field` (code-only widget
  `textWithCompletions`, WG8.2: `CompletionTextField` in
  `lib/widgets/fields/`, in the gallery, with its widget test; the
  panel's inline list kept, its colours in `FieldColors`) and
  `direction` (select, renderer `code`, `noneOption: false`: the new
  description field `noneOption`, written to JSON only when false;
  `SelectField.noneOption`). `ConfigNodeDataSource`
  (`lib/app_config_editor/config_node_data_source.dart`, binding: it
  calls the server) by node id over the editor's current tree, with a
  per-type `ConfigNodeMapping` (`SortFieldMapping`): load = the node's
  values (a missing direction shows `ASC`, as the panel did); save = the
  panel's one `SetChildValues` with only the changed fields
  (`SortFieldField`, `SortDirection` with code `<code>_dir`, the code if
  renamed; nothing changed: no call), then the new tree to the editor;
  check = the form's own rule, UI-only ("Code must not be empty.");
  evaluate (first evaluation only) = the selects' lists by name, the
  completions (`bindingProposals` of the provider's entity, as before)
  and `configIssues` filtered by node id. The checker's problems of the
  node are **not** check messages (they would block Save of a node with
  a stored problem, which the panel allowed): they come as
  `ElementEvaluation.message`, a note under the field the mapping names
  (`field`), shown while the field has no message of its own; app forms
  never set it. The first evaluation also ends the form's "checking"
  marker (`form.cyConfig_sortField.checked.<n>`). The renderer takes any
  `FormDataSource` (entity selects keep their by-element call on an
  `EntityFormDataSource`), a select whose list is asked by name gets its
  entries from the first evaluation (until then a loading bar; none:
  "Options could not be loaded, try again", WG5.4), and a panel layout
  `FormLayout.panel` (padding 16, left-aligned, fields one under the
  other, the save word "Save", the node type as header, Copy and Delete
  beside Save, errors in red above the buttons, nothing after a save).
  `ConfigFormControllers` (owned by `AppConfigEditorView`) keep one
  controller per node id across tree reloads (WG4.5); a node shown again
  starts from its stored values (`record.reset`). The other node types
  keep `_buildEditForm`. Behaviour kept: same fields, words, buttons and
  save calls (`test/widgets/config_sort_field_test.dart`, written on the
  hand-built panel first and green on both); differences: each field
  keeps its 22 px message place (about 11 px more space per field), the
  empty-code message shows under Code instead of above the buttons, the
  form's opening sends `providerList` and `configIssues` besides
  `bindingProposals`, a stored problem of the node now shows under
  Field. Checker: a configured form whose code starts with `cyConfig_`
  is a `RESERVED_PREFIX` warning (`ConfigIntegrityChecker.CODED_FORM_PREFIX`,
  `ReservedCodesTest`); the warning for a coded form on a form-filtered
  provider is not needed while coded forms use only built-in lists
  (`test/core/config_forms_test.dart` checks that every coded form asks
  only `cy:` lists, has the prefix and no dot, and survives the JSON
  round trip). Test IDs: tree rows (`configTree.node.<code>`) and the
  completions (`field.<form>.<element>.completion.<segment>`) are keyed
  (`testing.md` T4.2): rows below a node that opened kept the ID of the
  row that was there before (Flutter sends no update for a changed
  identifier). The text field of `CompletionTextField` is its own
  semantics node, else its node spanned the list and the test kit's
  click into the field's middle hit a completion. Browser test
  `ConfigEditorCodedFormTest` (demo `ui-tests`: the provider
  `formerEmployments`' sort field `sortByToMonth` through `Field`,
  values, a completion, `ASC` and back, Save by the marker): green with
  the switch, held back until WBR2 as
  `cyrodracs_demo/.cache/held-tests/0001-ConfigEditorCodedFormTest-…patch`
  (decision G1 = A: it needs the unreleased library and testkit). Runs:
  flutter test 407 (384 before), analyze 24 known infos; demo UI suite
  59/0/0 with the held test; photracs config-editor UI tests
  (`ConfigEditorEntityListTest`, `AdminViewTest`,
  `ExpressionEditorImportsTest`, `NavigationTest`) 9/0/0. For WB7a: the
  list colours `listBackground`, `listBorder`, `quietText`,
  `secondaryText` are new in `FieldColors` and go into the tokens.
- 2026-12-26: WB7a, design tokens (WG9.3). The core's
  `lib/core/tokens.dart` (pure Dart, under the import check WG3.2):
  `DesignTokens` with `ColorTokens` (colours as ARGB ints: the roles
  primary, onPrimary, secondary, warning, success, error, destructive,
  surface, onSurface, disabledText, and the roles the library already
  drew: chrome/onChrome for the app bar, text, strongText, secondaryText,
  quietText, focusBorder, listBackground, listBorder, cardBorder,
  tableHeader, tableRow, tableStripe, panelHeader, panelBorder,
  pendingRow, pendingBadge), `SpacingTokens` (extraSmall 4, small 8,
  medium 16, large 24), `TypeTokens` (small 12, table 13, body 14) and
  `RadiusTokens` (control 0, small 4); `DesignTokens.standard` carries
  today's values (Bootstrap's colours, Flutter's default Material 3
  scheme, the Material shades the widgets named), held by
  `test/theme/token_values_test.dart`. warning and success have no user
  yet (WB6). The binding `lib/theme/token_theme.dart`:
  `tokenThemeData(tokens, bootstrap)` builds the app's `ThemeData` from
  the tokens (it replaces the inline theme of `CyrodracsApp`; the result
  equals the theme before, checked once against the old code, plus the
  tokens as the `ThemeExtension` `TokenTheme`); the default scheme gets
  the tokens' error and surface colours (same values), `disabledColor` is
  not passed (it would also set the legacy button theme). The one helper
  `FieldColors` switched from the theme and Bootstrap to the tokens
  (`TokenTheme.of(context)`, the standard set when the theme carries none,
  as in widget tests); error, surface, onSurface and the disabled text
  still come from the theme's scheme, which the binding fills from the
  tokens. The colour check (`test/widgets/fields/field_colors_check_test.dart`,
  in the library's `flutter test`) now covers `lib/widgets/fields/`, the
  files directly in `lib/widgets/` and `lib/widgets/grid/form_grid.dart`
  (the widgets moved in T0); the form grid's nine direct colours went
  through `FieldColors` (tableRow, tableStripe, pendingRow, pendingBadge,
  destructive, quietText, secondaryText), and the config panel's two
  Delete buttons use `FieldColors.destructive`. Not in scope (their
  direct colours follow later): `lib/widgets/filters/`, the Trina grid
  files, the config editor, `app_view.dart`, `AppTheme`'s constants
  (equal to the tokens, held by the same test). Spacing, type and radius
  tokens are used by the theme mapping only; the widgets' literal
  paddings and font sizes stay for now. The coded form's dense inputs
  (`isDense` in `_buildCodedForm`) stay as they are (open question G2).
  Runs: flutter test 412 (407 before; 4 token tests, 1 check test),
  analyze 24 known infos; demo UI suite 58/0/0 (the held WB5b test not applied).
- 2026-12-26: WB6, display widgets (WG8.1, WG8.2; `cyrodracs` 5350db1,
  `cyrodracs_frontend` 1a209bc). **Widgets** in
  `cyrodracs_frontend/lib/widgets/display/` (inside the colour check's
  `_scopeFolders`), all on `DisplayWidget` (`display_widget.dart`): a
  `ValueModel<Object?>`, a renderer (`DisplayRenderer`, default
  `plainDisplay`, or `templateDisplay(template)` on the core's template
  subset: a record by its fields, any other value as `{{value}}`), a
  `DisplayTone` (core, `lib/core/display.dart`: neutral, primary, success,
  warning, error; `DisplayTone.parse` of the configured value), a `Text`
  label, `testIdBase` (parts `.display`, `.value`, Chips `.chip.<n>`) and
  `loading` (a thin progress bar instead of the value); the model's
  message shows under the widget; display widgets never write their model.
  `AlertWidget`: a box filled with the tone's colour (radius small), an
  icon per tone, the label as bold title, the text; no text, no alert.
  `BadgeWidget`: small bold text on a filled box (radius small) under the
  field label. `ChipWidget`: one stadium chip per item of a list value
  (one for a single value), outlined 1.5 px in the tone's colour on the
  surface, plain text. `CardWidget`: surface with the `cardBorder`
  outline and square corners (radius control, as cards are), title
  (strongText, bold) and body, a 4 px strip in the tone's colour along the
  top (none for neutral). `StatusDotWidget`: a 10 px dot in the tone's
  colour before the text. Badge, Chips and status dot sit under a
  floating field label (an `InputDecorator` without outline), so they
  line up with the inputs. Colours only through new `FieldColors` getters:
  `toneFill(tone)` (neutral = secondary, primary, success, warning, error),
  `onTone(tone)`, `text`, `strongText`, `cardBorder`, `smallRadius`,
  `controlRadius`, `spacing`, `type`. New colour tokens `onSecondary`,
  `onWarning`, `onSuccess`, `onError`: **provisional, user decides
  (mock-up)**, Bootstrap 5's own pairs (`text-bg-warning` dark text
  #000; `text-bg-success`, `text-bg-danger`, `text-bg-secondary` white
  #fff), each one place in `ColorTokens`. **Element types**: `ALERT`,
  `BADGE`, `CHIP`, `CARD`, `STATUS_DOT` in `DataFormElementType`
  (`display()`) and in the Dart enum (`displayElementTypes`): never
  written (`canWrite`, `isWritable`), whatever `Editable` says. Their tone
  is the new configuration type `DisplayTone` (enum NEUTRAL, PRIMARY,
  SUCCESS, WARNING, ERROR; a child of the element like its type; none =
  NEUTRAL): `DataFormElement.tone`, tree builder, type seeder, GraphQL
  field `tone`, `cy:enumValues:DisplayTone` (nine enums now). Migration
  **V0068** (`V0068__display_tone_type.sql`, framework, idempotent: the
  type row only); applied to the photracs UI-test snapshot and through the
  demo's build and dump, both held back (below); the dev databases get it
  at WBR2 after a `_pre_` backup. Checker: `DISPLAY_EDITABLE` (a display
  element with Editable true or an editability rule) and
  `TONE_WITHOUT_DISPLAY` (a tone on another element), both warnings
  (`DisplayElementsTest`). The renderer draws display elements in
  `_displayWidget` before the read-only branch, from the record's value
  (a dotted binding's from the evaluation), the plain renderer, the
  element's tone and its code as label. The tone travels through
  `DataFormElement`, `ElementDescription` (JSON key `tone` only when set,
  so the JSON of other elements is unchanged), `ConfiguredForms`,
  `AppConfigNode.toneValue` and the `appConfig` query (field `tone`;
  `test/fixtures/form_calls.json` re-recorded: only that line). The config
  editor lists the five types and shows {ui}`Tone` for them only
  (`configEditor.tone`, saved as `DisplayTone`, code `<element>_tone`).
  Testkit: `ScreenConfig.DISPLAY_TYPES`, `Element.isDisplay()`; the walker
  neither fills display elements nor expects them unlocked,
  `FieldValues` has a no-value case for them. Gallery: section "Display
  widgets", every widget in every tone (`gallery.<widget>.<tone>`), the
  Messages switch reaches them; `test/gallery/widget_gallery_test.dart`
  pumps a taller view (6000 px). Tests: a widget test per widget
  (`test/widgets/display/`), `test/core/display_test.dart`,
  `test/widgets/form_display_elements_test.dart`,
  `test/widgets/config_editor_tone_test.dart`; `form_ids_words.json`
  gained the display elements only. Demo (held, decision G1 = A,
  `cyrodracs_demo/.cache/held-tests/0001-Demo-display-elements-…patch`):
  the list "Contact overview" (`contactOverview`, contacts group, no "+")
  opens `contactOverviewForm` (note ALERT WARNING, kind BADGE PRIMARY,
  active STATUS_DOT SUCCESS, nationality.name CHIP, name CARD, website
  editable), the dump re-dumped (V0068 in its ledger),
  `DisplayElementsConfigTest`, `SliceConfigurationTests` with the new form
  and list. Snapshot with V0068 held as
  `photracs_tests_ui/.cache/held-tests/0001-Snapshot-migration-V0068-…patch`.
  Until WBR2 the photracs gate's step "migrations" sees V0068 pending on
  the dev DB and the snapshot, and photracs' `SeederTypesMatchSnapshotTest`
  needs the held snapshot when run with the switch (since WG4 of the
  coordination, G4 A: the gate's release-gap rule makes this a note and
  skips the four guards with the reason, `testing.md`; photracs 228, 4
  skipped). Checker with V0068 on
  copies: dev 0, snapshot 0, demo 0 issues (demo with the held
  configuration too). Runs: flutter test 438 (412 before), analyze 24
  known infos; framework, demo Spring 267/0/0 with the held patch (264
  without), photracs 228/0/0 with the held snapshot; demo UI suite 59/0/0
  with the held configuration (the walker opens the new list and form);
  release check U1–U3 green for both apps.
- 2026-12-26: WB7b, goldens (WG10.4; `cyrodracs_frontend` c3a0e76).
  `test/goldens/gallery_golden_test.dart` pumps the gallery (view
  1400×6000) in the app's theme `tokenThemeData(DesignTokens.standard,
  ScreenData.fallBack())` and compares one picture per entry with
  `test/goldens/gallery/<test ID>.png`: 57 pictures, the 21 input
  fields, the 5 display bits (label, mandatory label, locked value,
  locked missing, field message), the 5 display widgets once per tone
  (`gallery.alert.warning`, 25) and the 6 action buttons. The entries
  are found by their test IDs (`gallery.<entry>`, two segments, without
  the switches and the run counter; an entry with tone children is
  replaced by them); the count is checked, so a new entry fails until it
  has its picture. Each picture is cut from the root layer
  (`OffsetLayer.toImage`) at the entry's rect, 10 px higher and 2 px
  lower, because an outlined field's floating label is drawn above its
  box; nothing in `lib/` changed (no `RepaintBoundary` added). **Fonts**
  bundled in `test/goldens/fonts/` (2.8 MB) and loaded with `FontLoader`
  in this test file only (each test file runs in its own isolate, so the
  other tests keep the test font and their expectations): Roboto Light,
  Regular, Italic, Medium, Bold (Apache 2.0) and Material Icons (CC BY
  4.0, the licence file shipped with the SDK), copies from the Flutter
  SDK's `bin/cache/artifacts/material_fonts`, and Cousine (SIL OFL 1.1)
  as the family `monospace` (the completions' list); licences and a
  README beside them. Bundled rather than read from the SDK cache: the
  pictures then do not move with the SDK's fonts, and a fresh clone or
  CI needs no cache path (checked on a fresh clone). The Bootstrap text
  theme leaves some styles without a family (labelLarge of the buttons,
  titleMedium); the web app draws them in its default font Roboto, a
  widget test in the test font (boxes), so the test fills in only the
  family Roboto for those styles (`withDefaultFont`). Observed, not
  changed: the select's shown value has no colour (its style is the
  unset titleMedium, the engine's default colour, white in the test).
  Tag `golden` (`dart_test.yaml`) to leave them out on other platforms
  (`flutter test --exclude-tags golden`); failure pictures
  (`test/goldens/failures/`) ignored by git. How to update: Developer
  Guide, testing page. **Gate budget** (WG9.4): `flutter test` 34.6 s
  before, 34.0 s after (the golden file takes about 2 s in parallel), so
  WB7b adds nothing measurable. Against `test/core/gate_baseline.md`
  (wall 635 s, with the framework lanes and the UI build skipped as
  unchanged), the last full gate before WB7b (2026-12-26 04:28, WB6) took
  959 s, +324 s raw; with the framework run stage counted in the
  baseline as well (its longest lane, demo UI, 208 s instead of the
  13.5 s skipped stage: 830 s) +129 s, of which 88 s is the photracs UI
  build that the baseline had cached (2 s instead of 90 s); like for like
  about +41 s, inside the 5 minutes. Runs: flutter test 439 (438
  before), analyze 24 known infos.
- 2026-12-26: WB8, the public API (WG12.2; `cyrodracs_frontend` fee6982).
  **Widget registry** (`lib/widgets/widget_registry.dart`, binding):
  `WidgetRegistry({elements: Map<String, ElementWidgetBuilder>,
  renderers: Map<String, DisplayRenderer>})` = the built-ins plus the
  app's entries (they override); `WidgetRegistry.standard` the built-ins
  only: element builders for the five display types (`alert`, `badge`,
  `chip`, `card`, `statusDot`; the switch moved from the renderer's
  `_displayWidget` into the registry file, read there by the docs'
  element-types table, `codefacts.FRONTEND_ELEMENT_WIDGET_SOURCES`) and
  the display renderer `plain` (`plainDisplay`); the input types stay in
  the renderer's own switch. Lookup `elementBuilder(kind)`,
  `renderer(name)`, `elementKinds`, `rendererNames`. The key is a plain
  string, the element's kind = its description's `widget` (configured:
  the type's name), so T0R's neutral kinds can use it later. **What an
  app may register now:** builders for configurable element types (a
  camelCase name of `DataFormElementType`) except `grid`, and display
  renderers under any name; anything else throws an `ArgumentError`: a
  name that is no element type (new configurable types need the backend
  enum, WG8.2), the code-only kinds (`textWithCompletions`), the backend
  spelling (`INPUT_STRING`) and the reserved prefix `app:`
  (`WidgetRegistry.reservedAppPrefix`, app kinds later, T0R R4 = B). A
  builder gets an `ElementWidgetRequest`: `context`, `element`
  (description), `formCode`, `model` (a `ValueModel<Object?>` on the
  record's field, writes as a user's edit; display elements' writes
  ignored), `label` (with " *" when mandatory), `testIdBase`,
  `renderer` (the display renderer the element's `renderer` names, else
  plain) and `tone`. The renderer draws display elements through the
  registry (built-in or the app's) whatever their editability, and an
  app's builder in place of an editable element's widget (inside the
  same focus wrapper, mandatory check and message place); locked,
  context-bound, unknown-type and broken-binding elements keep the
  renderer's drawing (unknown types stay the WG8.3 placeholder: an
  unknown name cannot be registered). `runCyrodracsApp(fallbackName:,
  widgets:)` and `CyrodracsApp(widgets:)` put a `WidgetRegistryScope`
  above the app; `WidgetRegistry.of(context)` = nearest scope, else
  standard. Registered overrides apply to config forms too (one
  renderer). Since WBR2 the demo registers a status-dot builder (`cyrodracs_demo_frontend/lib/main.dart`: "active"/"inactive" for a yes/no value). **Libraries:**
  `cyrodracs_frontend.dart` (runCyrodracsApp, CyrodracsApp, and the
  registry: `ElementWidgetBuilder`, `ElementWidgetRequest`,
  `WidgetRegistry`, `WidgetRegistryScope`); `widgets.dart`, the
  binding: every file of `lib/widgets/fields/` and
  `lib/widgets/display/`, `action_button`, `core_node_scope`,
  `test_id`, the renderer `form_renderer_view` (`FormRendererView`,
  `FormLayout`, the grid callbacks), `entity_form_data_source`,
  `provider_list_query`, `field_colors`, `token_theme`, and
  `CandidatePageFetcher` alone from the column filter's
  `entity_ref_filter_input.dart` (the searchable select's parameter);
  `core.dart`: every file of `lib/core/`. Both marked experimental until
  1.0 in their library docs; named libraries (`cyrodracs_frontend`,
  `cyrodracs_core`, `cyrodracs_widgets`) because dartdoc's include list
  needs names and Flutter already has a library `widgets`. Not exported:
  `lib/gallery/`, `lib/app/`, `lib/admin/`, `lib/app_config_editor/`,
  `lib/widgets/filters/` (but the one typedef), `lib/widgets/grid/`
  (FormGrid: open for a later step), `checking_marker.dart`,
  `app_theme.dart`. **Name clashes with Flutter** (no rename, the user
  decides; T1's D2-name proposes `Text` → `CyText`): the core's `Text`
  (Flutter's `Text` widget) and the core event `ValueChanged` (Flutter's
  typedef `ValueChanged<T>`). Handling: `widgets.dart` does not re-export
  the core at all (a re-export also made dartdoc's pages ambiguous), so
  `widgets.dart` and `cyrodracs_frontend.dart` import cleanly next to
  `material.dart`; the core is imported with a prefix (`import
  '…/core.dart' as core;`, as the library does itself), documented in
  both library docs. A probe referencing all 131 exported top-level names
  next to `material.dart` found no other clash. `test/public_api_test.dart`
  compiles only while Flutter's `Text` and `ValueChanged` stay usable next
  to the two libraries. **Lint** `public_member_api_docs` in
  `analysis_options.yaml`, on for the folders whose files are exported
  (`lib/core/`, `lib/widgets/`, `lib/theme/`, `lib/basic/`, files directly
  in `lib/`), off by nested `analysis_options.yaml` in `lib/admin/`,
  `lib/app/`, `lib/app_config_editor/`, `lib/gallery/`,
  `lib/widgets/filters/`, `lib/widgets/grid/`; so the scope also holds the
  unexported `checking_marker.dart`, `app_theme.dart` and `home_page.dart`
  (documented too). 400 findings before, 0 after: doc comments only (two
  one-line enums, `FormLayout` and `AppConfigNodeKind`, split over lines
  for their constants' docs). `public_api_test` holds the opt-out list,
  every exported file inside the scope and the gallery unexported.
  **dart doc** (`dartdoc_options.yaml`: the three libraries): 0 warnings,
  with `ignore: [no-canonical-found]` for one dartdoc 9.0 quirk (it finds
  no page for the core constant `displayElementTypes` when linking it in
  the source it shows of `ElementDescription.isWritable`; other top-level
  constants link fine; the constant is listed in the core's index).
  Developer Guide draft `dev/widget-library.md`; the how-to "Add a form
  element type" names the registry. Tests: `widget_registry_test` (7:
  built-ins, override and add, refused kinds, `of`, an app's builder in a
  form writing the record and a locked element untouched, a display
  renderer by name, the unknown-type placeholder), `public_api_test` (3);
  the form harness takes `widgets:` and `describe:`. Goldens unchanged.
  Runs: flutter test 449 (439 before), analyze 24 known infos (0 of the
  new lint); photracs_frontend and cyrodracs_demo_frontend on the working
  copy: flutter test 1/1 each, analyze clean, `flutter build web` OK.

- **WBR2 (release 0.6.0, 2026-12-26, local):** framework and library
  version 0.6.0, tags `v0.6.0` in `cyrodracs` and `cyrodracs_frontend`
  (not pushed); photracs, its UI tests, the demo and its browser tests
  name `v0.6.0`, both web apps' `pubspec.yaml` ref `v0.6.0` with locks
  from `tools/update-lock.sh`. The held patches of G1 A committed
  (demo: `ProviderListQueryTest`, `ConfigEditorCodedFormTest`, the display
  elements' list "Contact overview" with the dump re-dumped; demo docs'
  tests page; photracs' snapshot with V0068). V0068 applied to
  `appConfig.db` and `demo.db` (runner backups `…_pre_V0068.db`). The demo
  web app passes `demoWidgets` to `runCyrodracsApp`: status dots say
  "active"/"inactive" (smoke test). The dev-app marker
  `photracs/.cache/t0-run` removed: both daily apps run on the working
  copies again.
