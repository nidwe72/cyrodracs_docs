---
area: forms
status: done
shipped: 2026-12-24
status_note: "decimals keep their column's scale (2026-12-24, bug run BF5, DF2); new records start with the entity's defaults, untouched fields are not sent, a rating can be cleared (2026-12-24, bug run BF4, DF1); enum-bound SELECT and RADIO_GROUP offer the enum's constants (2026-12-15, topic CW51A W3); validity messages under the fields (2026-12-15, CW51A W5b); element type YEAR_PICKER (2026-12-15, CW51A W6)"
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

## DF1 Values of a new record

Shipped 2026-12-24 (bug run CW51B, phase BF4; framework bug FB2, decision
A; closes the demo's gaps 11 and, partly, 9). Before, the web app filled
the start values of a new record itself (checkbox and toggle `false`,
slider its minimum, rating 0) and sent every writable field on save, so an
untouched field overwrote the entity's default: a new contact was saved
inactive, a new lens "not stabilised" although nobody said so.

### DF1.1 The entity's defaults

- Query `dataFormDefaults(dataFormCode: String!): DataFormData` (beside
  `dataFormData`, which keeps meaning "a stored record"):
  `DataFormPersistenceService.loadDefaults` makes a fresh instance of the
  form's entity (no-arg constructor, nothing persisted) and reads its
  values like `load` reads a stored record (`putValues`: by element code,
  no GRID, a dotted path through its relation, empty on a null step).
  A field without a default is null. `entityId` is null.
- The web app (`AppView._pushEditor`) loads them for every new record of a
  form with an entity (from a list, from "+" of a table, a row of an
  unsaved parent too) and gives them to the form as its start values;
  context bindings (the parent of a row) still win.
- They are also the form's **baseline** for "unsaved changes": a new form
  is not dirty after loading, and setting a field back to its default
  makes it clean again. The first evaluation (visibility, options) and
  every check run on them: a rule over a checkbox of a new record sees
  the entity's default, or no value when there is none (no longer
  `false`).
- A field without a default is shown empty: a checkbox or toggle
  unticked, a slider at its minimum, a rating without a star, but its
  value stays empty (no three-state checkbox: option B of FB2, not
  chosen).

### DF1.2 Untouched fields are not sent

- The form keeps a **touched** set: an element the user changed, or that
  the form emptied because a field it depends on changed
  (`reloadOnChangeOf`). The editor frame owns it (`EditorFrame.touched`),
  so it survives the form being rebuilt after a row's form.
- For a **new record** the check (`checkDataForm`) and the save send only
  the touched elements and the context-bound ones
  (`form_values.dart` `valuesToSend`); the server applies only the keys it
  gets to the fresh instance (`applyValues`), so every other field keeps
  the entity's default. A pending row of an unsaved parent keeps all its
  values for its table and sends only these keys (`PendingChild.sentKeys`).
  A stored record sends every writable value, as before.
- Consequences: an untouched checkbox, slider or rating without a default
  is saved empty; ticking and unticking a checkbox is an answer ("no").
  A **mandatory** field without a default left untouched fails the
  mandatory check (it reads the record); none of the checkbox, toggle,
  slider and rating fields of photracs or the demo is mandatory
  (2026-12-24). A mandatory field with a default (the lens's
  `applicationArea` = CAMERA) passes untouched.
- photracs: a new lens saved untouched keeps `stabilised` empty, a new
  lens version `roundedBlades` (both have no default); before, both were
  saved "no". Rows saved "no" earlier stay as they are: a true "no" and an
  unanswered one cannot be told apart.

### DF1.3 Clearing a rating

A tap on the star that is the current rating clears it: no star, saved
empty (`_RatingField`). Any other star sets 1..max as before.

Tests: Flutter `new_record_test.dart` (defaults shown, untouched fields not
sent, a touched one sent also when set back, bound fields, the touched set
across a rebuild, baseline, first evaluation, clearing a rating, pending
rows); backend `NewRecordDefaultsTest` (demo: the defaults of contact,
employment and registration through the query `dataFormDefaults`; a
contact saved untouched is active) and
`SliceConfigurationTests.everyFormOpensForANewRecord` (every demo form
loads its defaults). The demo's tests call the query, not the service
method, so they still compile on the released framework (the release
check built them on 0.3.0 without the private switch until BR, since then on 0.4.0); demo browser tests
`FormWidgetsTest.newFormStartsWithTheEntityDefaults` (Active ticked,
workload 100) and `aTapOnTheCurrentStarClearsTheRating`.

## DF2 Decimals keep their scale

Shipped 2026-12-24 (bug run CW51B, phase BF5; framework bug FB7, decision
A: keep the stored number, show it with the column's scale; closes the
demo's gap 7). SQLite has no exact decimal type: a `numeric(38,2)` column
stores 12.50 as the number 12.5, Hibernate read it back as `BigDecimal`
12.5, and a JSON number 12.50 reaches the web app as the Dart double
12.5 anyway. Before, 12.50 came back as 12.5 and 9.00 as 9.

### DF2.1 The scale is set when a record loads

- `DecimalScaleIntegrator` (framework, registered for every application
  through `META-INF/services/org.hibernate.integrator.spi.Integrator`)
  adds a Hibernate post-load listener: after a record is loaded, every
  `BigDecimal` attribute gets its column's scale (`@Column(scale)`, else
  Hibernate's default 2, the scale its DDL writes: `numeric(38,2)`).
  12.5 → 12.50, 9 → 9.00.
- Only padded, never rounded: a stored value with more digits than its
  scale stays as it is.
- The record does not become dirty: Hibernate compares decimals with
  `compareTo` (no UPDATE after a load).
- Because the record itself carries the scale, every reader sees 12.50:
  forms, lists, tables and label templates (`{{price}}` renders 12.50).
  A new record's entity default is not loaded: it keeps the scale it was
  written with in Java.

### DF2.2 Decimals travel as text

- The two exits to the client send a `BigDecimal` as text with all its
  digits (`toPlainString`): `FormValues.toClient` (form values,
  `dataFormData`, `dataFormDefaults`, dotted values of the evaluation) and
  `ColumnRenderer.resolveAndRender` (list and table cells). No schema
  change: the values are of the GraphQL type `Object`.
- The library shows the text as it is (number field `_displayText`), sorts
  a table column numerically (`num.tryParse`) and compares a number with
  a text that parses to it as equal (`form_values.dart`, `_equal`:
  `"12.50"` == 12.5), so typing the same number again does not mark the
  form as changed.
- Coming back, the text is parsed as before (`ValueConverter`:
  `new BigDecimal(s)`). Filters and sorting of lists run in SQL on the
  stored number and are unchanged: still numeric (option C, text storage,
  was not chosen because it would sort and compare as text).
- photracs has no `BigDecimal` attribute (prices are `Double`): no change
  there.

Tests: demo `SeedTests` (event 2's price is 12.50 with its scale),
`SliceConfigurationTests.aNewRecordOfEveryNewFormSavesAndItsDatesComeBackAsIsoText`
(saved 12.50, the form gets the text "12.50"); Flutter
`form_values_test.dart` (a number field shows "12.50"; "12.50" equals 12.5).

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
