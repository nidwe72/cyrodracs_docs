---
covers:
  cyrodracs_frontend:
    - lib/cyrodracs_frontend.dart
    - lib/cyrodracs_app.dart
    - lib/widgets.dart
    - lib/core.dart
    - lib/widgets/widget_registry.dart
    - lib/basic/form_renderer_view.dart
    - analysis_options.yaml
    - dartdoc_options.yaml
    - test/public_api_test.dart
verified:
  cyrodracs_frontend: fee6982
---

# The widget library's public API

:::{note}
Draft. Everything on this page is **experimental until 1.0**: a minor
release may still change it.
:::

The frontend library `cyrodracs_frontend` draws every form, app forms and
the forms of the config editor, with one renderer and one set of widgets
(background: `widgetLibrary.md`). Until 0.5.0 an application could only
start the library. From 0.6.0 it can also use the widgets, the core and
the renderer, and register widgets of its own for element types.

## Three libraries

| Import | What is in it |
|---|---|
| `package:cyrodracs_frontend/cyrodracs_frontend.dart` | `runCyrodracsApp`, {cls}`CyrodracsApp` and the widget registry ({cls}`WidgetRegistry`, {cls}`ElementWidgetRequest`, the builder type `ElementWidgetBuilder`, {cls}`WidgetRegistryScope`) |
| `package:cyrodracs_frontend/widgets.dart` | the Flutter part: the field widgets (`lib/widgets/fields/`, for example {cls}`TextInputField`, {cls}`RatingField`), the display widgets ({cls}`AlertWidget`, {cls}`BadgeWidget`, {cls}`ChipWidget`, {cls}`CardWidget`, {cls}`StatusDotWidget` on {cls}`DisplayWidget`), {cls}`ActionButton`, {cls}`CoreNodeScope` with `context.emit`, the renderer {cls}`FormRendererView` with its data source {cls}`EntityFormDataSource` and {cls}`GraphQlListQuery`, the colours over the design tokens {cls}`FieldColors` and {cls}`TokenTheme` with `tokenThemeData`, and the helper `testId` |
| `package:cyrodracs_frontend/core.dart` | the core, pure Dart: models ({cls}`ValueModel`, {cls}`RecordModel`, {cls}`ListModel`), descriptions ({cls}`FormDescription`, {cls}`ElementDescription`), {cls}`FormController`, the event tree ({cls}`CoreNode`, {cls}`CyEvent`), actions ({cls}`ActionModel`), list sources, {cls}`DesignTokens`, {cls}`DisplayTone`, translatable texts |

Not exported: the app view, the config editor, the admin tab, the widget
gallery, the column filters and the grid.

### Import the core with a prefix

Two names of the core are also Flutter names: the core's `Text` (a
translatable text: a key, a literal or a composite) and the event
`ValueChanged`. Neither `widgets.dart` nor `cyrodracs_frontend.dart`
exports them, so both import cleanly next to `material.dart`; the core is
imported with a prefix, as the library does itself:

```dart
import 'package:flutter/material.dart';
import 'package:cyrodracs_frontend/widgets.dart';
import 'package:cyrodracs_frontend/core.dart' as core;

Widget state(core.ValueModel<Object?> model) => BadgeWidget(
    model: model, tone: core.DisplayTone.success, label: core.Text.literal('State'));
```

`test/public_api_test.dart` holds this: it compiles only while Flutter's
`Text` and `ValueChanged` stay usable next to the two libraries.

## The widget registry

Before the renderer draws an element it asks the widget registry for a
builder of the element's **kind**: the description's `widget`, for a
configured element the name of its type (`badge`, `inputString`).

- The framework fills the registry with its built-ins
  (`WidgetRegistry.standard`): the five display types
  `alert`, `badge`, `chip`, `card`, `statusDot`, and the display renderer
  `plain` (`plainDisplay`). The input types are drawn by the renderer's
  own `switch (e.type)` in `lib/basic/form_renderer_view.dart`.
- An application passes its own entries at start; they override or add
  to the built-ins:

```dart
import 'package:cyrodracs_frontend/cyrodracs_frontend.dart';
import 'package:cyrodracs_frontend/widgets.dart';

void main() => runCyrodracsApp(
      fallbackName: 'cyrodracs demo',
      widgets: WidgetRegistry(
        elements: {
          'badge': (r) => ChipWidget(model: r.model, tone: r.tone, testIdBase: r.testIdBase),
        },
        renderers: {'upper': (value) => '${value ?? ''}'.toUpperCase()},
      ),
    );
```

The demo does it in one place (`cyrodracs_demo_frontend/lib/main.dart`,
since 0.6.0): its status dots, such as `active` in the form "Contact
overview", say "active" or "inactive" instead of true or false:

```dart
final demoWidgets = WidgetRegistry(elements: {
  'statusDot': (r) => StatusDotWidget(
        model: r.model,
        renderer: activeText,
        tone: r.tone,
        label: r.label,
        testIdBase: r.testIdBase,
      ),
});

void main() => runCyrodracsApp(fallbackName: fallbackName, widgets: demoWidgets);
```

`runCyrodracsApp` puts the registry above the app
({cls}`WidgetRegistryScope`); `WidgetRegistry.of(context)` finds it, or
the standard set when there is none.

### What a builder gets

A builder is a function from an {cls}`ElementWidgetRequest` to a widget:

| Field | Meaning |
|---|---|
| `context` | where the widget is built |
| `element` | the element's {cls}`ElementDescription` (type, label, options, tone, …) |
| `formCode` | the code of the form |
| `model` | the element's value as a {cls}`ValueModel`: it reads the record's value; writing it changes the record as a user's edit does (checks, "unsaved changes", the `ValueChanged` event). A display element's model ignores writes |
| `label` | the label as the field widgets take it, with ` *` for a mandatory element |
| `testIdBase` | `field.<form>.<element>`; name parts from it with `partTestId` |
| `renderer` | the display renderer the element's `renderer` names, else `plainDisplay` |
| `tone` | the element's colour role ({cls}`DisplayTone`, neutral when none is set) |

The renderer keeps what lies around the widget: the focus wrapper that
starts the check when the element is left, the mandatory check of Save and
the message place under the field.

### What an application may register now

- A builder for a **configurable element type**: a name of the frontend's
  `DataFormElementType` in camelCase, except `grid`. It is drawn wherever the
  element is shown editable (a display type: always). Elements that are
  not editable, bound to the parent record, of an unknown type or with a
  broken binding are still drawn by the renderer (lock, placeholder).
- **Display renderers** under any name. A display element whose
  description names one in `renderer` is drawn with it (configured
  elements carry no display renderer today; coded descriptions can).

Everything else throws an `ArgumentError` when the registry is created:
a name that is no element type (a new configurable type needs the backend
enum, see {doc}`howtos`, "Add a form element type"), the code-only kinds
of the config editor (`textWithCompletions`), and kinds with the prefix
`app:`, which is reserved for application kinds of a later version.

## Documentation and the lint

- `dart doc` documents the three libraries only (`dartdoc_options.yaml`);
  run it in `cyrodracs_frontend` (output in the ignored `doc/api/`). It
  must report 0 warnings.
- The lint "public members documented" (`public_member_api_docs`) is on in
  `analysis_options.yaml` for the folders whose files the libraries export
  (`lib/core/`, `lib/widgets/`, `lib/theme/`, `lib/basic/`, the files
  directly in `lib/`). The folders the libraries do not export turn it off
  in their own `analysis_options.yaml`: `lib/admin/`, `lib/app/`,
  `lib/app_config_editor/`, `lib/gallery/`, `lib/widgets/filters/`,
  `lib/widgets/grid/`. `test/public_api_test.dart` checks that every
  exported file lies in the lint's scope (one name of the column filters,
  `CandidatePageFetcher`, is exported on its own) and that the gallery
  stays unexported. A new public member without a `///` comment is a
  finding of `flutter analyze`.
