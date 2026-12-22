---
area: forms
status: done
shipped: 2026-12-15
status_note: "enum-bound SELECT and RADIO_GROUP offer the enum's constants (2026-12-15, topic CW51A W3); validity messages under the fields (2026-12-15, CW51A W5b); element type YEAR_PICKER (2026-12-15, CW51A W6)"
topic: "DataForm elements, field types, form rendering"
---

# DataForms Specification

## New JPA Entities

### CameraProducer
- JPA entity mapped to a database table
- Package: `sciens.cyrodracs.camera`
- Attributes:
  - `id` (Long, auto-generated primary key)
  - `name` (String)
- REST API: `GET /api/camera-producers` (list all), `DELETE /api/camera-producers/{id}` (delete)

### Camera
- JPA entity mapped to a database table
- Package: `sciens.cyrodracs.camera`
- Attributes:
  - `id` (Long, auto-generated primary key)
  - `name` (String)
  - `releaseYear` (YearMonth, custom converter)
- REST API: `GET /api/cameras` (list all), `DELETE /api/cameras/{id}` (delete)
- Future: `producer` (ManyToOne relationship to `CameraProducer`)

---

## DataFormEntityType Enum

*Superseded 2026-12-19 (separation S2c, `specifications.md`): the enum is
deleted. `DataForm.entity`, `EntityProvider.entityType` and
`EntityRenderer.entityType` are `String`, the names come from
`EntityTypeRegistry` (the JPA entities of `cyrodracs.app.model-package`),
and the config type `DataFormEntityType` keeps its code with java_type
`java.lang.String` (V0067). The text below is the original design.*

- Package: `sciens.cyrodracs.appconfig`
- Maps entity keys to their fully qualified class names.
- Entries:
  - `CAMERA_PRODUCER("sciens.cyrodracs.camera.CameraProducer")`
  - `CAMERA_LENS_MOUNT("sciens.cyrodracs.camera.CameraLensMount")`
  - `CAMERA("sciens.cyrodracs.camera.Camera")`
- Each enum value carries a `fqcn` (String) property with the entity's fully qualified class name.

---

## DataForm Updates

### New Properties on DataForm

- `entity` (DataFormEntityType) — identifies which JPA entity this DataForm is bound to.
- `entityNodeId` (Long) — DB id of the DataFormEntityType child object in the config tree (same pattern as `DataFormElement.typeNodeId`).

### AppConfigTypeSeeder Update

- Register `DataFormEntityType` as a child type of `DataForm` (enum type, field name `entity`, not a collection).
- Seeder uses `ensureType()` to add missing types incrementally (no longer skips if types already exist).

### AppConfigTreeBuilder Update

- When building a `DataForm`, read the `DataFormEntityType` enum child node and populate `DataForm.entity` and `DataForm.entityNodeId`.

### Enum Values Endpoint

- `GET /api/app-config/types/{typeCode}/enum-values` — returns enum constant names for any enum type (e.g. `DataFormEntityType`, `DataFormElementType`).

---

## Options of SELECT and RADIO_GROUP from an enum binding

Shipped 2026-12-15 (topic CW51A, phase W3; decided E1 and K4 A).

- A `SELECT` or `RADIO_GROUP` element whose data binding (also a dotted
  one) ends in a Java enum attribute offers the enum's constants, in
  declaration order. The stored value is the constant's name
  (`@Enumerated(EnumType.STRING)`, e.g. `CERTAIN`).
- The options are not configured: `ConfigIntegrityChecker` fills
  `DataFormElement.options` (a `List<String>`, not stored) where it
  resolves the binding, after every build of the configuration, the same
  way the column filter of an enum column builds its values
  (`ColumnFilterMetadataService`). Other element types, non-enum bindings
  and broken bindings get an empty list. `EnumValuesService` is not used:
  it works per table column.
- GraphQL: `DataFormElement.options: [String]` in the configuration query.
  The frontend reads it in the `AppConfigFields` fragment into
  `AppConfigNode.options` and passes it to the form's `DataFormElement`
  (`app_view.dart`, `data_form_renderer_view.dart`); `_SelectField` lists
  the options after "(none)", `_RadioGroupField` one radio button each.
  A stored value that is not among the options stays visible.
- Labels: the constants are shown as they are (`PARTLY`); readable labels
  come later (K4).
- Tests: backend `EnumOptionsTest` (in `cyrodracs_demo` since playground
  phase D7b: the demo's `addressForm.type`, a SELECT, and
  `phoneNumberForm.type`, a RADIO_GROUP, and the GraphQL field); UI
  `EnumOptionsTest` (photracs, test forms `e2eFields.e2eSegment` and
  `e2eLensFields.e2eCertainty` of `test-config.sql`).

---

## Validity messages in the form

Every element of a form has a message place under it (always there, empty
when fine). A `ValidityRule` (`validity.md`) that says no puts its message
there with a red outline and label; the form checks a field when it is
left after a change, a picked value at once, a stored record once on
opening, and every rule again before Save, which a message blocks. Details,
including row editors of an unsaved parent: `validity.md` VR7.

## Year picker (element type YEAR_PICKER)

Shipped 2026-12-15 (topic CW51A, phase W6, framework concept FC3;
decided C2 → K2 A, R8 A, R3-10; mock-up W4 C).

- `DataFormElementType.YEAR_PICKER` (Java and Dart `yearPicker`), for a
  whole-number year attribute (`Integer`). Nothing else to configure: no
  rows besides the type, no range rows. The admin type list offers it.
- The field (`_YearPickerField` in `form_renderer_view.dart`): the year as
  text, ▲ / ▼ (one year up / down; from this year when empty) and 📅,
  which opens a grid below the field with the ten years of the decade
  around the value (around this year when empty), the value marked, and
  ◀ / ▶ to the previous / next decade. A click on a year takes it and
  closes the grid; a click outside or Escape closes it too. Typing stays
  possible: text that is a number is the value (a decimal is reported by
  the server, "whole number expected"), other text keeps the last value
  and Save reports "Not a number", as in `INPUT_NUMBER`.
- **No range of its own** (R8 A): ▲▼ and the grid go to any year. Wrong
  years are caught only by a `ValidityRule` (`validity.md`).
- When it is checked (`validity.md` VR7.1): a typed year on leaving the
  field, a year picked in the grid at once, ▲▼ 300 ms after the last
  click (one check for a series of clicks). The grid and the arrows are
  part of the element (focus wrapper), so using them is not leaving it.
- Test IDs (`testing.md` T4.2): `field.<form>.<element>` plus `.up`,
  `.down`, `.pick`; the open grid `.years` with `.prev`, `.next`,
  `.decade` (the header, e.g. `2010 – 2019`) and `.year.<yyyy>`. Testkit:
  `Field.stepYear`, `openYearGrid`, `moveYearGrid`, `pickYear`; the
  walk-through types the current year.
- Tests: backend `YearPickerTypeTest` (in `cyrodracs_demo` since
  playground phase D7b, on the demo's `addressForm.from` with the rule
  `addressFromYearValid`), Flutter `year_picker_test.dart`, UI
  `YearPickerTest`, the UI test on the test form `e2eYearPicker` of
  `test-config.sql` (lens models, list E2E Year picker, with the year rules
  of `e2eValidity`). The photo app's 10 editable year fields are year pickers since
  `V0017` (topic CW51A W7, `lenses.md` L17.7), 4 more (the camera role
  years) since `V0020` (W9, `lenses.md` L17.9).

## DataFormData — Generic Frontend Data Structure

- DTO class: `DataFormData`
- Package: `sciens.cyrodracs.appconfig`
- Properties:
  - `dataFormCode` (String) — code of the DataForm definition
  - `entityId` (Long, nullable) — null when creating, populated when editing
  - `values` (Map<String, Object>) — keyed by DataFormElement.code, entity-agnostic

The frontend works exclusively with this generic structure. It has no knowledge of `CameraProducer` or any specific entity class.

### REST API

- `POST /api/data-form-data` — save (create or update) an entity via DataForm
- `GET /api/data-form-data/{dataFormCode}/{entityId}` — load entity values into generic form data

---

## Workflows

### Create Flow

1. User navigates to App tab, double-clicks "CameraProducers" node, clicks Add (+) button.
2. Frontend resolves the DataForm configured for `CAMERA_PRODUCER` from the AppConfig tree.
3. An empty form is rendered. User fills fields (e.g. `name = "Nikon"`).
4. Frontend sends `DataFormData` (no `entityId`) to `POST /api/data-form-data`.
5. Backend looks up `DataForm.entity` → `CAMERA_PRODUCER` → FQCN → instantiates via reflection, maps each `DataFormElement.code` to the entity attribute, persists.
6. Frontend returns to the table view.

### Edit Flow

1. User clicks Edit button on a CameraProducer row in the table.
2. Frontend resolves the DataForm for `CAMERA_PRODUCER`, then loads values via `GET /api/data-form-data/{code}/{id}`.
3. Form is rendered with pre-populated values. User edits.
4. Frontend sends updated `DataFormData` (with `entityId`) to `POST /api/data-form-data`.
5. Backend loads existing entity by id, maps values back via reflection, persists.
6. Frontend returns to the table view.

### Delete Flow

1. User clicks Delete button on a CameraProducer row.
2. Confirmation dialog is shown.
3. On confirm, frontend calls `DELETE /api/camera-producers/{id}`.
4. Table is refreshed.

---

## Frontend Tab Structure

- **App** — renders AppView directly (tree with entity nodes + detail panel for tables/forms)
- **Admin** — sub-tabs: "Config editor" (AppConfig tree editor), "Config"
- **Playground** — sub-tabs: "App playground" (DataForm renderer), "Form Renderer", "Hello World"

---

## Explicit Element Ordering (future — not yet implemented)

Currently, DataFormElement rendering order depends on database auto-increment IDs (insertion order).
This is fragile — reordering requires deleting and re-inserting elements. A dedicated `sortOrder`
(integer) attribute on DataFormElement should control the display sequence explicitly.

- `AppConfigTypeSeeder`: new `SortOrder` type on `DataFormElement` (`java.lang.Integer`)
- `DataFormElement` model: new `int sortOrder` field (default 0)
- `AppConfigTreeBuilder`: parse and sort elements by `sortOrder` before returning
- Frontend: already renders elements in the order received from the backend
- Config editor: allow drag-and-drop or manual sort order editing

---

## EntityProvider (future — not yet implemented)

A class that lets one provide JPA entities in a generic configurable way. Will be specified later.

### AppConfig Update (future)

- `AppConfig.getObjectProviders()` returns `Map<String, EntityProvider>`
