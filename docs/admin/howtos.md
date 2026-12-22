---
covers:
  cyrodracs:
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/AppConfigTreeBuilder.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/AppConfigMutationService.java
    - framework/src/main/java/sciens/cyrodracs/graphql/controller/AppConfigMutationController.java
    - framework/src/main/java/sciens/cyrodracs/graphql/controller/DataMutationController.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/DataFormEvaluationService.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/DataFormPersistenceService.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/EntitySelectService.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/FilterExecutor.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/ColumnFilterMetadataService.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/PickerCandidatesService.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/GridSurfaceResolver.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/ConfigIntegrityChecker.java
    - framework/src/main/java/sciens/cyrodracs/expression/ExpressionResolver.java
  cyrodracs_frontend:
    - lib/app_config_editor/app_config_detail_panel.dart
    - lib/app_config_editor/app_config_service.dart
    - lib/app_config_editor/expression_editor_dialog.dart
    - lib/basic/form_renderer_view.dart
    - lib/app/app_view.dart
    - lib/widgets/filters/entity_ref_filter_input.dart
  photracs:
    - src/main/resources/application.properties
verified:
  cyrodracs: a21191c
  cyrodracs_frontend: e326686
  photracs: 8b224af
---

# How-to guides

Short recipes for common configuration tasks. Each one names the goal, the
steps and a real example from the camera catalog's configuration. The basics
of the config editor (tree, *Add* forms, {ui}`Save`) are explained in
{doc}`tutorial`.

Several recipes need a field that the config editor does not show yet. The
first recipe explains how to set such a field; the others refer to it.

## Set a field the editor does not show

**Goal:** set a configuration field for which the config editor has no
input.

```{known-issue}
The config editor has no input yet for these fields:
{attribute}`reloadOnChangeOf <DataFormElement>` of a form element, the
{attribute}`searchFields <EntityRenderer>` and
{attribute}`sortFields <EntityRenderer>` of an entity renderer, and a filter
node's {attribute}`expressionRef <FilterNode>` and
{attribute}`values <FilterNode>`. This recipe is the workaround.
```

The configuration is a tree of small records: every field value is a child
record with a **type code** and a **code** (the value itself) or an **enum
value**. The backend's GraphQL API can add such a record directly, and the
backend ships with GraphiQL, a query page in the browser.

1. Open `http://localhost:8090/graphiql` while the backend runs (started
   with `photracs/dev-app.sh start`).
2. Find the id of the element that gets the field. For form elements:

   ```graphql
   query {
     appConfig { dataForms { code elements { id code } } }
   }
   ```

   Other ids are available the same way, e.g.
   `entityRenderers { id code }` or
   `dataForms { elements { code contextBindings { id code } } }`.
3. Add the field record with `addAppConfigNode`. Example: the element
   {cfg}`cameraLensMount2CameraProducer <DataFormElement>` (id 265) of the
   form {cfg}`camera <DataForm>` is reloaded when
   {cfg}`cameraProducer <DataFormElement>` changes (the configuration already
   holds this record; don't add it twice):

   ```graphql
   mutation {
     addAppConfigNode(input: {parentObjectId: 265, typeCode: "ReloadOnChangeOf", code: "cameraProducer"}) { code }
   }
   ```

4. Switch to the config editor and click {ui}`Reload` in the tree header.

The backend rebuilds its configuration after the mutation, so the
{ui}`App` tab uses the new value at once. The type codes needed in this
guide:

| Field | Parent | Type code | `code` | `enumValue` |
|---|---|---|---|---|
| {attribute}`reloadOnChangeOf <DataFormElement>` | form element | `ReloadOnChangeOf` | code of a sibling element | |
| {attribute}`parentReference <DataFormElement>` | `GRID` element | `ParentReference` | attribute of the row entity | |
| {attribute}`dataFormRef <DataFormElement>` | `GRID` element | `GridDataFormRef` | form code | |
| {attribute}`allowAdd <DataFormElement>` | `GRID` element | `GridAllowAdd` | `false` hides "+" | |
| {attribute}`label <DataForm>` | form | `DataFormLabel` | title text | |
| {attribute}`searchFields <EntityRenderer>` | entity renderer | `EntityRendererSearchField` | attribute | |
| {attribute}`sortFields <EntityRenderer>` | entity renderer | `EntityRendererSortField` | any name | |
| {attribute}`field <SortField>` / {attribute}`direction <SortField>` | renderer sort field | `EntityRendererSortFieldField` / `EntityRendererSortFieldDirection` | attribute / any name | – / `ASC` or `DESC` |
| {attribute}`expressionRef <FilterNode>` | filter node | `FilterExpressionRef` | expression code | |
| {attribute}`values <FilterNode>` (for `IN`) | filter node | `FilterValueItem` | one value per record | |

```{admonition} Careful
:class: warning

The backend checks every change before it saves it. A record whose type
does not fit the parent (for example a `ReloadOnChangeOf` under an entity
renderer) is rejected, and so is a record that would make the
configuration invalid, for example a `ReloadOnChangeOf` naming an element
that does not exist in the same form, an unknown enum value or an entity
type that is not an entity of the application: the mutation
reports an error and nothing is saved. Records of list fields (such as
`ReloadOnChangeOf` or `EntityRendererSearchField`) cannot be removed from
the editor. Make a backup first ({doc}`setup`).
```

To change or remove a single-value field such as
{attribute}`label <DataForm>`, use `setAppConfigChildValues` on its
parent: it changes the stored record in place, and an empty `code` removes
it. Example for the form {cfg}`lensMountMappingForm <DataForm>` (id 197),
whose label the configuration already holds:

```graphql
mutation {
  setAppConfigChildValues(input: {id: 197, values: [{typeCode: "DataFormLabel", code: "LensMount Assignment"}]}) { code }
}
```

## A table of a record's children

**Goal:** a form shows the records that belong to the edited record, with
{ui}`+` to add one and {ui}`✎` to edit one. Background:
{doc}`/concepts/related-data`.

**What you need:** a form for one row (the **row form**), and an attribute
of the row's entity that points to the edited record (the **parent
reference**). Example: the assignments
{cls}`CameraLensMount2CameraProducer` point to their producer through
{attribute}`cameraProducer <CameraLensMount2CameraProducer>`.

**Steps:**

1. Make sure the row form exists, here
   {cfg}`lensMountMappingForm <DataForm>` with entity
   `CAMERA_LENS_MOUNT_2_CAMERA_PRODUCER`. It may have an ordinary
   selection list for the parent; opened from the table it is shown
   locked with the edited record, opened from elsewhere it is a normal
   choice.
2. In the parent form's {ui}`elements`, add an element of {ui}`Type`
   `GRID`, here {cfg}`lensMountMappings <DataFormElement>` in
   {cfg}`cameraProducer <DataForm>`.
3. Double-click it, choose the row form in {ui}`Data Form`, {ui}`Save`.
4. Set its {ui}`Parent reference`, here {val}`cameraProducer`.
5. Add the columns under its {ui}`tableColumns`
   ([Column settings](#column-settings)).
6. Tick {ui}`Editable`, {ui}`Save`. A new element starts as not editable,
   and a table that is not editable is read-only
   ([A read-only table](#a-read-only-table)).

That is all: no entity provider, no filter expression, no context binding.
The table shows the row form's records whose parent reference is the
edited record, sorted by id; {ui}`+` opens the row form, and on save the
server sets the parent reference to the edited record. Rows added to a
record that is not saved yet wait and are saved with it.

**Refinements:**

- *Sort or filter further:* choose an {ui}`Entity Provider` of the same
  entity type. Its sort and filters apply on top of the parent reference.
  The real grid uses {cfg}`mountsForCurrentProducer <EntityProvider>` only
  to sort the rows by
  {attribute}`cameraLensMount.name <CameraLensMount2CameraProducer>`.
- *A name for the row:* give the row form a {attribute}`label <DataForm>`
  (type code `DataFormLabel`): {val}`LensMount Assignment` makes the
  tooltip {ui}`Add LensMount Assignment` and the path
  {ui}`New LensMount Assignment`.
- *No {ui}`+`:* next recipe.

The {ui}`Config issues` tab reports a parent reference that is no
attribute of the rows or does not point to the form's entity type, a grid
with neither provider nor row form, and a provider and row form of
different entity types.

## Switch off the add button

**Goal:** users edit the rows of a list or table but cannot add new ones.

**Steps:** double-click the list view (view node of type `ENTITY_LIST`) or
the `GRID` element, clear {ui}`Allow add`, {ui}`Save`. This sets
{attribute}`allowAdd <ViewNode>` or {attribute}`allowAdd <DataFormElement>`
to `false`; {ui}`+` disappears, {ui}`✎` and delete stay. Without a value
{ui}`+` is shown, as long as a data form is set.

**Example:** the list {cfg}`Nikon <ViewNode>` shows only Nikon cameras;
a camera added there would not be a Nikon, so it has no {ui}`+`. The same
holds for {cfg}`Minolta <ViewNode>` and {cfg}`chinonCameras <ViewNode>`.

## A read-only table

**Goal:** a table only shows rows that are added and changed elsewhere: no
{ui}`+`, no {ui}`✎`, no delete icon.

**Steps:** double-click the `GRID` element, clear {ui}`Editable`,
{ui}`Save`. On a table, {attribute}`editable <DataFormElement>` says whether
users may add, edit and delete rows there. The backend refuses a delete or
a new row sent for a read-only table anyway
({ui}`Table 'lenses' of form 'lensModelForm' is read-only`).

**Example:** the model form {cfg}`lensModelForm <DataForm>` lists the
model's lenses in {cfg}`lenses <DataFormElement>`, read-only: a lens is
added in its version's table. The table
{cfg}`relationsTo <DataFormElement>` shows the relations other models name
this model in; a relation is added on the model that carries it.

## Required fields

**Goal:** saving a form fails while a field is empty. A field is
**mandatory** ({attribute}`mandatory <DataFormElement>`); how forms check
their input: {doc}`/concepts/building-a-form`.

**Steps:** double-click the form element in the config editor, tick
{ui}`Mandatory`, {ui}`Save`.

**Example:** in the form {cfg}`camera <DataForm>`, the elements
{cfg}`name <DataFormElement>` and {cfg}`cameraProducer <DataFormElement>` are
mandatory. A user who clicks {ui}`Submit` without choosing a producer gets
the message {ui}`cameraProducer is mandatory` below the field, and nothing
is sent.

The form marks mandatory fields with {ui}`*` after the label and checks them
before sending; the backend checks again when the form is saved (message
{ui}`Error: Field 'cameraProducer' is mandatory and must not be empty`). A
text that is empty or only spaces counts as missing. An element of type
`GRID`, an element that is not editable and an element hidden by its
visibility rule are never checked (a hidden field is saved empty).

## Editable and locked fields

**Goal:** decide which fields a user may change. Every form element has
the value **editable** ({attribute}`editable <DataFormElement>`); a field
that is not editable shows a lock and its value is never saved.

**Steps:** double-click the form element in the config editor, tick or
clear {ui}`Editable`, {ui}`Save`. The {ui}`Add DataFormElement` form has the
same checkbox; a new element starts as not editable.

**Per record:** choose an expression of base class `BOOLEAN_VALUE` in
{ui}`Editability Expression (Boolean)`
({attribute}`editabilityRule <DataFormElement>`). While it is set, it
decides for each record instead of the checkbox: the form shows the field
locked until the expression says yes, and the backend checks it again
before saving and drops the value if it says no.

**A locked selection list** (`ENTITY_SELECT`
that is not editable, or bound to the table's parent reference when the
form was opened from a table) shows the selected record as text, rendered with
its entity renderer, and loads no list of choices. A record that no longer
exists is shown as "(record 7 not found)"; a new row of a parent that is
not saved yet shows "(will be assigned on save)".

**A field of a related record** (a dotted binding such as
`producer.company.foundedYear`) that is editable changes the related record
when the form is saved, the company here, for every form that shows it.
The editor warns about this. If the relation is empty, nothing is written.

The Admin tab's {ui}`Config issues` gives a hint for a form without any
editable field.

## Filtered selection lists

**Goal:** an `ENTITY_SELECT` field offers only some entities, not all of
them.

The choices of a selection field come from its entity provider, so the
filter belongs to the provider. There are three ways, from simplest to most
flexible (background: {doc}`/concepts/dynamic-forms`):

1. **Fixed filter.** Give the provider a filter in the config editor (its
   {ui}`filter` collection, {ui}`Add Filter Condition`), as for the
   {ui}`Nikon` list in the {doc}`tutorial`. Every user sees the same choices.
2. **Filter value from an expression.** A comparison's value can come from
   an expression instead of the {ui}`Value` field (filter node field
   {attribute}`expressionRef <FilterNode>`), for example a `CONTEXT_PATH`
   expression that reads a value of the form being edited. Set it as
   described in *Set a field the editor does not show*. The configuration
   does not use this yet.
3. **Filter from an expression.** The provider's field
   {ui}`Filter Injectable (Expression)`
   ({attribute}`filterInjectableRef <EntityProvider>`) names an expression with
   base class `FILTER` that builds the whole filter, usually from the entity
   being edited. The result is combined with the fixed filter by AND.

```{note}
Expressions work only in forms. List views use only the provider's fixed
conditions: a filter expression (way 3) is not run, and a condition whose
value comes from an expression (way 2) is left out. Selection lists and
grids in forms use both. For a list view, choose a provider without
expressions.
```

**Example (way 3):** in the form {cfg}`camera <DataForm>`, the field
{cfg}`cameraLensMount2CameraProducer <DataFormElement>` lets the user pick a
lens mount, but only one that belongs to the camera's producer. The
configuration:

| Element | Setting |
|---|---|
| Form element {cfg}`cameraLensMount2CameraProducer <DataFormElement>` | type `ENTITY_SELECT`, binding {attribute}`cameraLensMount2CameraProducer <Camera>`, provider {cfg}`mountsForCamera <EntityProvider>`, renderer {cfg}`mountMappingCaption <EntityRenderer>` |
| Provider {cfg}`mountsForCamera <EntityProvider>` | entity `CAMERA_LENS_MOUNT_2_CAMERA_PRODUCER`, {ui}`Filter Injectable (Expression)` {cfg}`cameraMountFilter <Expression>`, sort {attribute}`cameraLensMount.name <CameraLensMount2CameraProducer>` `ASC` |
| Expression {cfg}`cameraMountFilter <Expression>` | type `INJECTABLE_CLASS`, base class `FILTER` |

The expression's source:

```java
@Override
public void execute() {
    Camera c = (Camera) getInjectionContext().getEditorEntity();
    if (c == null || c.getProducer() == null) {
        setResult(null);
        return;
    }
    setResult(
        comparison("cameraProducer.id", FilterOperator.EQUALS, c.getProducer().getId())
    );
}
```

`getEditorEntity()` is the camera as currently entered in the form, including
values not saved yet. To write such an expression: add it under
{ui}`expressions`, open it, choose {ui}`Expression Type` `INJECTABLE_CLASS`
(or `INJECTABLE_SNIPPET` for just the method body) and {ui}`Base Class`
`FILTER`, click {ui}`Edit Source`, write the code, use {ui}`Check` to compile
it, click {ui}`Save` in the dialog and then {ui}`Save` in the panel. See
{doc}`/reference/expression-types`.

An expression only reads: it gets the record to look at, never changes
data, and runs in a read-only transaction. A run that takes longer than
{codeval}`100 <cyrodracs/framework/src/main/java/sciens/cyrodracs/expression/InjectableExecutor.java TIMEOUT_MS>`
ms fails with an error naming the expression; its result is not used
(Java cannot stop a running loop safely, so an endless loop keeps one of
the expression threads busy). A changed expression
is used at once after {ui}`Save`.

When the form is saved, the backend runs the filter again and rejects a
selected value that no longer matches it.

## Dependent fields

**Goal:** when the user changes one field, another field is reset and gets
new choices, for example because its filter depends on the first field.

**Steps:** add a `ReloadOnChangeOf` record to the dependent element, with the
code of the field it depends on (see *Set a field the editor does not show*).
An element can depend on several fields; add one record per field.

**Example:** {cfg}`cameraLensMount2CameraProducer <DataFormElement>` in the
form {cfg}`camera <DataForm>` has
{attribute}`reloadOnChangeOf <DataFormElement>` = {val}`cameraProducer`. When
the user picks another producer, the lens mount field is emptied and its list
is loaded again, now filtered by the new producer (see the previous recipe).

What happens on a change: the form clears every editable element that
lists the changed field, and the backend computes the choices, the
visibility and, for a read-only field showing a related record's value,
the value of these elements again. A read-only field keeps its old value
until the new one arrives. This works in chains too: if a third field depended on
{cfg}`cameraLensMount2CameraProducer <DataFormElement>`, it would be updated
as well. More on forms that react to input: {doc}`/concepts/dynamic-forms`.

The value is a **code of an element of the same form** — not a data binding.
Renaming an element in the config editor updates these references
automatically, and deleting an element removes the references to it. See the warning above for what happens with a code that does
not exist.

## Searchable selection lists

**Goal:** a selection list with many records lets the user type to find
one.

There is nothing to switch on: a selection list with more than
{codeval}`50 <cyrodracs/framework/src/main/java/sciens/cyrodracs/appconfig/service/EntitySelectService.java SEARCH_THRESHOLD>`
candidates becomes a search field by itself. It shows the first 50 matches
and {ui}`N more, type to narrow`; the provider's filters still apply. What
you configure is **where the typed text is looked for**: the search fields
of the element's entity renderer ({attribute}`searchFields <EntityRenderer>`,
set as described in
[Set a field the editor does not show](#set-a-field-the-editor-does-not-show)).
A record matches when one of them contains the text.

**Example:** {cfg}`producerCaption <EntityRenderer>` has the search fields
`company.name`, `company.foundedYear` and `company.closedYear` (a search
field can follow a relation with dots); a producer selection list using it
would find {rec}`Nikon <CameraProducer>` by {val}`nik`. With the lens data,
two selection lists of the camera catalog are searchable: a lens mount
(129 mounts, renderer {cfg}`lensMountWithProducerCaption <EntityRenderer>`,
search field {attribute}`name <CameraLensMount>`) and the company of a
producer (325 companies, renderer {cfg}`companyName <EntityRenderer>`).

Without search fields typing does not narrow; the {ui}`Config issues` tab
gives the hint `SEARCH_WITHOUT_SEARCH_FIELDS` for a selection list whose
entity has more than 50 records and whose renderer has none.

## Show a field only under a condition

**Goal:** a form field is hidden until a condition holds.

**Steps:**

1. Create an expression with {ui}`Base Class` `BOOLEAN_VALUE` (visibility
   rules accept no other base class). Its code calls `setResult(true)` or
   `setResult(false)`.
2. Double-click the form element and choose the expression in
   {ui}`Visibility Expression (Boolean)` (the **visibility rule**,
   {cls}`VisibilityRule`, field {attribute}`expressionRef <VisibilityRule>`).
   Click {ui}`Save`.
3. If the condition depends on another field of the form, make the element
   depend on that field ({attribute}`reloadOnChangeOf <DataFormElement>`,
   previous recipe). Otherwise the condition is only evaluated when the form
   opens.
4. For a table (GRID), the code can also ask how many rows the table holds
   for the saved record: `getInjectionContext().getGridRowCount()` (0 for a
   new record). A rule that hides a table should keep it visible while it
   has rows, or the rows can no longer be seen or removed (example:
   {cfg}`lensHasShutterMount <Expression>`). After a row is deleted the
   form evaluates the table's rule again, so such a table disappears with
   its last row. A table that is hidden when the record is saved drops the
   rows added there but not saved yet.

To remove the condition again, choose {ui}`(none — always visible)` and
click {ui}`Save`.

**Example:** {cfg}`cameraLensMount2CameraProducer <DataFormElement>` in the
form {cfg}`camera <DataForm>` is visible only once a producer is chosen. Its
visibility expression is {cfg}`isCameraProducerSelected <Expression>`, type
`INJECTABLE_SNIPPET`, base class `BOOLEAN_VALUE`, description
{val}`True when a CameraProducer has been selected on the Camera`:

```java
Camera c = (Camera) getInjectionContext().getEditorEntity();
setResult(c != null && c.getProducer() != null);
```

Because the element also has
{attribute}`reloadOnChangeOf <DataFormElement>` = {val}`cameraProducer`, the
field appears as soon as the user picks a producer.

## Check a field's value

**Goal:** a form refuses a value that is not right, with a message under
the field (the **validity rule**, {cls}`ValidityRule`, field
{attribute}`expressionRef <ValidityRule>`).

**Steps:**

1. Create an expression with {ui}`Base Class` `BOOLEAN_VALUE`. It reads the
   record with `getInjectionContext().getEditorEntity()` (the whole record,
   so it can compare two fields) and calls `setResult(true)` when the value
   is fine, `setResult(false)` when not. An empty value is the mandatory
   check's business: start with "my value is null → true".
2. For your own message, use {ui}`Expression Type` `INJECTABLE_CLASS` and
   override `getMessage()`; a snippet always shows {ui}`Invalid value`.
3. Double-click the form element and choose the expression in
   {ui}`Validity Expression (Boolean)`. Click {ui}`Save`.

To remove the check, choose {ui}`(none — not checked)` and click {ui}`Save`.

**What the user sees:** after changing the field and leaving it (a
dropdown or radio button: at once; the arrows of a year field of type
`YEAR_PICKER`: 300 ms after the last click), the field turns red and the message
stands under it. Typing in the field hides the message until the field is
left again. {ui}`Submit` checks every rule once more; while a message stands,
nothing is saved. A stored record that breaks a rule shows its messages
when it opens. The backend checks again when saving and refuses such a
record whatever the browser did. A field that is hidden or locked is not
checked. A value of the wrong kind, such as 19.5 in a whole-number field,
gets the message {ui}`whole number expected` the same way.

**Example:** every editable year field of the camera catalog has such a
rule, for example {cfg}`closedYear <DataFormElement>` of the form
{cfg}`companyForm <DataForm>` with the expression
{cfg}`companyClosedYearValid <Expression>`: a year between 1700 and next
year (worked out when the rule runs), and not before the founding year,
each with its own message:

```java
private String message;

@Override
public void execute() {
    PhotoEquipmentCompany r = (PhotoEquipmentCompany) getInjectionContext().getEditorEntity();
    Integer year = r == null ? null : r.getClosedYear();
    if (year == null) { setResult(true); return; }
    int y = year.intValue();
    int last = Year.now().getValue() + 1;
    if (y < 1700 || y > last) {
        message = "Year must be between 1700 and " + last + ".";
        setResult(false);
        return;
    }
    Integer from = r.getFoundedYear();
    message = "Must not be before foundedYear.";
    setResult(from == null || y >= from.intValue());
}

@Override
public String getMessage() { return message; }
```

## Column settings

**Goal:** control what a list column (or a grid column) shows and how its
filter behaves. How columns fit into a list: {doc}`/concepts/showing-data`.

Double-click a column under a view node's {ui}`tableColumns` (or a grid
element's {ui}`tableColumns`). The fields of the **table column**
({cls}`TableColumn`):

- {ui}`Key (entity attribute, dot-path)` ({attribute}`key <TableColumn>`):
  the attribute shown, e.g. {attribute}`name <Camera>`,
  {attribute}`producer <Camera>` or
  {attribute}`cameraLensMount.producer <CameraLensMount2CameraProducer>`. The
  key also decides the column filter: text, number, date, year-month, enum or
  related entity. See {doc}`/reference/filters`.
- {ui}`Header (display text)` ({attribute}`header <TableColumn>`): the column
  title, e.g. {val}`Producer`. Without it the column's code is shown.
- {ui}`Renderer (for relationship columns)`
  ({attribute}`entityRendererRef <TableColumn>`): needed when the key ends at
  a related entity. Example: the column {cfg}`col_mount <TableColumn>` of the
  list {cfg}`lensMountMappings <ViewNode>` has key
  {attribute}`cameraLensMount <CameraLensMount2CameraProducer>` and renderer
  {cfg}`lensMountWithProducerCaption <EntityRenderer>`.
- {ui}`Restrict filter options to visible rows`
  ({attribute}`restrictByVisibleRows <TableColumn>`): on by default. A column
  filter for an enum or a related entity then offers only values that occur
  in the rows matching the other column filters. Off offers all values.
  Example: the column {cfg}`col_segment <TableColumn>` (key
  {attribute}`photoEquipmentMarketSegment <Camera>`, an enum) of the list
  {cfg}`cameras <ViewNode>`; the setting is on there.

### Renderer templates

The renderer's {ui}`Mustache Template` ({attribute}`template <EntityRenderer>`)
can follow relations with dots and show parts only when a value exists:

| Renderer | Entity | Template |
|---|---|---|
| {cfg}`producerCaption <EntityRenderer>` | `CAMERA_PRODUCER` | `{{#company}}{{company.name}}{{/company}}` |
| {cfg}`lensMountWithProducerCaption <EntityRenderer>` | `CAMERA_LENS_MOUNT` | `{{name}}{{#producer.company}} ({{producer.company.name}}){{/producer.company}}` |
| {cfg}`mountMappingCaption <EntityRenderer>` | `CAMERA_LENS_MOUNT_2_CAMERA_PRODUCER` | `{{cameraLensMount.name}}{{#cameraLensMount.producer.company}} ({{cameraLensMount.producer.company.name}}){{/cameraLensMount.producer.company}}` |
| {cfg}`cameraProducerName <EntityRenderer>` | `CAMERA_PRODUCER` | `{{#company}}{{company.name}}{{#company.foundedYear}} ({{company.foundedYear}}-…){{/company.foundedYear}}{{/company}}` (shortened; full text in the {doc}`tutorial`) |

A section around a relation (`{{#company}}…{{/company}}`) keeps the
template working when the relation is empty: without it, a missing value
in `{{company.name}}` stops the rendering with an error.

### Filters on related-entity columns

A column whose key ends at a related entity gets a filter (a picker where
the user types to search) only if its renderer has **search fields**
({attribute}`searchFields <EntityRenderer>`); the same search fields serve
[searchable selection lists](#searchable-selection-lists). The renderer's **sort fields**
({attribute}`sortFields <EntityRenderer>`) set the order of the candidates.
Both are set as described in *Set a field the editor does not show*. More on
related records: {doc}`/concepts/related-data`.

**Example:** {cfg}`producerCaption <EntityRenderer>` has the search fields
`company.name`, `company.foundedYear` and `company.closedYear` and the sort
field {cfg}`sortByName <EntityRendererSortField>` (`company.name`, `ASC`).
The renderer {cfg}`lensMountWithProducerCaption <EntityRenderer>` has the
search field {attribute}`name <CameraLensMount>`, so the {ui}`Lens Mount`
column of the list {cfg}`lensMountMappings <ViewNode>` has a filter too; a
renderer without search fields gives its column none.

## Good to know

- **No undo in the editor.** Changes are saved immediately. Use
  `photracs/tools/backup.sh` (or its shortcut `cyrodracs_db/backup.sh`)
  before larger changes ({doc}`setup`).
