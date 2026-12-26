---
status: done
topic: "Widget library: one renderer for app and config forms, a Flutter-free core, models, renderers, descriptions, events"
area: frontend
status_note: "decided 2026-12-25 (parley topic t0-widgets, WL0–WL33); built in phases WB0–WBR2 (WG12) and released as 0.5.0 and 0.6.0, pushed 2026-12-26; what exists: WG13"
shipped: 2026-12-26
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
method names were the agreed proposals; the implementation notes (WG13)
record what was built.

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

- During T0 the photo dev app built on a released tag held in the
  ignored marker file `photracs/.cache/t0-run`: v0.4.0 until WBR1, v0.5.0
  until WBR2; the marker was removed at WBR2. WB6's V script reached the
  dev databases only at WBR2, after a `_pre_` backup.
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

Built 2026-12-25/26 in phases WB0–WBR2 (WG12), released as 0.5.0 and
0.6.0 (tags `v0.5.0`, `v0.6.0` in `cyrodracs` and `cyrodracs_frontend`,
pushed 2026-12-26). What exists, by area; the Developer Guide page
`dev/widget-library.md` describes it for readers.

**Core** (`cyrodracs_frontend/lib/core/`, pure Dart, held by the import
check `test/core/core_imports_test.dart`, WG3.2; old paths of moved files
re-export them):

- `text.dart` (`Text.key/literal/composite`, `StubTextResolver`);
  `template.dart` (`renderTemplate`: placeholders, dotted paths, `{{.}}`,
  sections, inverted sections, comments). The template table
  `test/core/template_cases.json` has an identical copy in
  `cyrodracs/framework/src/test/resources/widgets/`, run by
  `LabelRendererTableTest`; the Dart test checks both are equal. Outside
  the table: a missing name (empty in Dart, the server throws), standalone
  tag lines (the server strips them).
- `description.dart`: `FormDescription`, `ElementDescription` v1 (WG12.3:
  `v`, `widget` = the type's name, `renderer`, `noneOption` written only
  when false, `tone` only when set), mapping from and to `DataForm` with a
  round trip; rules `bindingPath`, `isWritable`, `isReadOnlyGrid`,
  `hasEntity`, `listSource(form)`. `configured_forms.dart` reads a
  configuration tree's forms as descriptions; `config_forms.dart` holds
  the coded config forms (code prefix `cyConfig_`).
- Models: `value_model.dart`, `record_model.dart` (`FieldState`, touched
  separate from dirty, `formValuesEqual`, per-field listeners),
  `list_model.dart`; `notifier.dart`, `transport.dart`.
- `form_data_source.dart` (interface incl. `evaluate`, `rows`,
  `columnFilters`, `resolvePendingPaths`; `ElementEvaluation` with an
  optional `message` shown under a field without its own message;
  `ListPage` with `unfilteredTotal`, `formFiltered`); `list_source.dart`
  (`ElementCandidates`, `ProviderList` with `reservedPrefix`, the
  interface `ListQuery`).
- `form_controller.dart`: check and evaluate sequence rules, record and
  pending-row models, `beginView`/`endView` per shown form, `dispose()`;
  `checking`, `checksDone`, `checkingSignal` (WG10.5); one node per element
  in the event tree (`element(key)`).
- `events.dart` (`CyEvent`, `CoreNode`, `ValueChanged`, commands),
  `reactions.dart` (`ReloadOnChangeOf`, the first configured reaction:
  empties the writable dependents, sends "reload", evaluates once),
  `action.dart` (`ActionModel`); `display.dart` (`DisplayTone`,
  `DisplayRenderer`, `plainDisplay`, `templateDisplay`); `tokens.dart`
  (`DesignTokens.standard`: colour roles as ARGB ints, spacing 4/8/16/24,
  type 12/13/14, radius 0/4, held by `test/theme/token_values_test.dart`).

**Binding and widgets** (`cyrodracs_frontend/lib/`):

- `basic/entity_form_data_source.dart` (the app forms' calls, unchanged
  documents and variables, proven by `test/fixtures/form_calls.json`),
  `basic/provider_list_query.dart` (`GraphQlListQuery`, operation
  `ProviderList`), `app_config_editor/config_node_data_source.dart`
  (config nodes by id, a `ConfigNodeMapping` per node type).
- `basic/form_renderer_view.dart` draws from a `FormDescription` on any
  `FormDataSource`; layouts incl. `FormLayout.panel`; each element in its
  own Flutter `Form` without the extra semantics node (rebuild budget
  WG9.4: one keystroke rebuilds the field, not the form); the checking
  marker `widgets/checking_marker.dart` (test ID `form.<form>.checking` /
  `form.<form>.checked.<n>`, 1 px, no label).
- Field widgets `widgets/fields/` on `FieldWidget` (`field_model.dart`),
  part IDs through `partTestId` (WG9.2), incl. the code-only
  `CompletionTextField`; display widgets `widgets/display/` on
  `DisplayWidget` (Alert, Badge, Chip, Card, StatusDot; never write their
  model); `widgets/grid/form_grid.dart` (`FormGrid` on list models);
  `widgets/action_button.dart`; `widgets/core_node_scope.dart`.
- Colours only through `FieldColors` (`theme/field_colors.dart`), which
  reads the tokens through `theme/token_theme.dart` (`tokenThemeData`,
  `TokenTheme`); the colour check `field_colors_check_test.dart` covers
  `lib/widgets/fields/`, `lib/widgets/display/`, the files directly in
  `lib/widgets/` and the form grid. The on-colours `onWarning` (#000) and
  `onSuccess`/`onError`/`onSecondary` (#fff) are Bootstrap 5's pairs
  (coordination G3 = A).
- **Widget registry** `widgets/widget_registry.dart`: built-ins for the
  five display kinds and the renderer `plain`; an app may register
  builders for configurable element types except `grid`, and display
  renderers by name; other kinds and the reserved prefix `app:` throw
  (T0R R4 = B). `runCyrodracsApp(widgets:)` / `CyrodracsApp(widgets:)` put a
  `WidgetRegistryScope` above the app. The demo registers a status-dot
  builder (`cyrodracs_demo_frontend/lib/main.dart`: "active"/"inactive").
- Public libraries (experimental until 1.0): `cyrodracs_frontend.dart`
  (start and registry), `widgets.dart` (the binding, without re-exporting
  the core), `core.dart` (all of `lib/core/`, imported with a prefix
  because its `Text` and `ValueChanged` clash with Flutter's; renaming is
  T1's D2-name). Lint `public_member_api_docs` on the exported folders;
  dart doc 0 warnings; `test/public_api_test.dart`.
- Gallery `gallery/widget_gallery.dart` (Admin › Widgets, test IDs
  `gallery.<entry>`, display widgets per tone); goldens
  `test/goldens/gallery_golden_test.dart` (one picture per entry, fonts
  bundled in `test/goldens/fonts/` with their licences, tag `golden`).

**Server side** (`cyrodracs`):

- Generic list query (WG5.2): `providerList(input: ProviderListInput!)`
  by `ProviderListService`; renderer must fit the entity type; search over
  the renderer's search fields; size default 25, cap 50; the provider's
  fixed filter by rule B4, `formFiltered` when it filters by expression;
  refusal as `BAD_REQUEST` (`ProviderListRefusedException`). Built-ins in
  `BuiltInLists`: `cy:elementTypes`, `cy:enumValues:<Enum>`; any other
  `cy:` name refused. `entitySelectOptions` and the select fallback are
  gone (WG5.4).
- Display element types `ALERT`, `BADGE`, `CHIP`, `CARD`, `STATUS_DOT`
  (never written), their tone as configuration type `DisplayTone`
  (migration V0068), shown in the config editor only for them.
- Checker: `RESERVED_PREFIX` (provider and renderer codes `cy:`,
  configured forms `cyConfig_`), `DISPLAY_EDITABLE`,
  `TONE_WITHOUT_DISPLAY`.
- Testkit: waits on the checking marker (`FlutterUi.waitForChecks`,
  `waitForFormChecked`, `waitForNoChecks`) instead of GraphQL requests;
  display elements known to the walker.

**Process facts worth keeping:**

- Tests of unreleased framework code in the app repos are held as patches
  until the release (coordination G1 = A); a V script newer than the
  release an app names is a note in the photracs gate and skips its four
  migration guards until that release (G4 = A, `testing.md`).
- During T0 the daily photo app ran on released tags (marker
  `photracs/.cache/t0-run`, WG12.4); removed at WBR2.
- The editor proof's coded form looks slightly different from the
  hand-built panel (each field keeps its message place; the empty-code
  message under Code); accepted (coordination G2 = A).

**Left for later:**

- The other config node types still use the hand-built panel
  (`_buildEditForm`); only the sort field is a coded form.
- The column-filter pickers keep their own scoped queries
  (`entityRefPickerCandidates`, `enumValuesForColumn`); the grid's delete
  keeps its own dialog.
- Direct colours outside the colour check's scope (`lib/widgets/filters/`,
  the Trina grid files, the config editor, `app_view.dart`); spacing, type
  and radius tokens are used by the theme mapping only.
- `FormGrid` is not exported; app element kinds (`app:`) come with T0R.
- Observed bug: a select's shown value has no colour (its style is the
  unset `titleMedium`).
