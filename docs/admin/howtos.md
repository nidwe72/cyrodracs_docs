---
covers:
  cyrodracs:
    - src/main/java/sciens/cyrodracs/appconfig/service/AppConfigTreeBuilder.java
    - src/main/java/sciens/cyrodracs/appconfig/service/AppConfigMutationService.java
    - src/main/java/sciens/cyrodracs/graphql/controller/AppConfigMutationController.java
    - src/main/java/sciens/cyrodracs/graphql/controller/DataMutationController.java
    - src/main/java/sciens/cyrodracs/appconfig/service/DataFormEvaluationService.java
    - src/main/java/sciens/cyrodracs/appconfig/service/DataFormPersistenceService.java
    - src/main/java/sciens/cyrodracs/appconfig/service/EntitySelectService.java
    - src/main/java/sciens/cyrodracs/appconfig/service/FilterExecutor.java
    - src/main/java/sciens/cyrodracs/appconfig/service/ColumnFilterMetadataService.java
    - src/main/java/sciens/cyrodracs/appconfig/service/PickerCandidatesService.java
    - src/main/java/sciens/cyrodracs/expression/ExpressionResolver.java
    - src/main/resources/application.properties
  cyrodracs_frontend:
    - lib/app_config_editor/app_config_detail_panel.dart
    - lib/app_config_editor/app_config_service.dart
    - lib/app_config_editor/expression_editor_dialog.dart
    - lib/basic/form_renderer_view.dart
    - lib/app/app_view.dart
verified:
  cyrodracs: 587e720
  cyrodracs_frontend: 57941b5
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

1. Open `http://localhost:8080/graphiql` while the backend runs.
2. Find the id of the element that gets the field. For form elements:

   ```graphql
   query {
     appConfig { dataForms { code elements { id code } } }
   }
   ```

   Other ids are available the same way, e.g.
   `entityRenderers { id code }` or
   `dataForms { elements { code addAction { id contextBindings { id code } } } }`.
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
| {attribute}`addAction <DataFormElement>` | form element | `AddAction` | any name | |
| {attribute}`targetDataFormRef <AddAction>` | add action | `AddActionTarget` | form code | |
| {attribute}`childLabel <AddAction>` | add action | `AddActionLabel` | label text | |
| context binding ({attribute}`contextBindings <AddAction>`) | add action | `ContextBinding` | any name | |
| {attribute}`target <ContextBinding>` / {attribute}`source <ContextBinding>` | context binding | `ContextBindingTarget` / `ContextBindingSource` | element code / `ENTITY` | |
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
that does not exist in the same form or an unknown enum value: the mutation
reports an error and nothing is saved. Records of list fields (such as
`ReloadOnChangeOf` or `EntityRendererSearchField`) cannot be removed from
the editor. Make a backup first ({doc}`setup`).
```

To change or remove a single-value field such as
{attribute}`childLabel <AddAction>`, use `setAppConfigChildValues` on its
parent: it changes the stored record in place, and an empty `code` removes
it. Example for the add action {cfg}`addLensMountMapping <AddAction>`
(id 224):

```graphql
mutation {
  setAppConfigChildValues(input: {id: 224, values: [{typeCode: "AddActionLabel", code: "LensMount Assignment"}]}) { code }
}
```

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
`GRID` and an element that is not editable are never checked.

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

**A field of a related record** (a dotted binding such as
`producer.foundationYear`) that is editable changes the related record
when the form is saved, the producer here, for every form that shows it.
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
{codeval}`100 <cyrodracs/src/main/java/sciens/cyrodracs/expression/InjectableExecutor.java TIMEOUT_MS>`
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

What happens on a change: the form clears every element that lists the
changed field, and the backend computes the choices and the visibility of
these elements again. This works in chains too: if a third field depended on
{cfg}`cameraLensMount2CameraProducer <DataFormElement>`, it would be updated
as well. More on forms that react to input: {doc}`/concepts/dynamic-forms`.

The value is a **code of an element of the same form** — not a data binding.
Renaming an element in the config editor updates these references
automatically, and deleting an element removes the references to it. See the warning above for what happens with a code that does
not exist.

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
| {cfg}`producerCaption <EntityRenderer>` | `CAMERA_PRODUCER` | `{{name}}` |
| {cfg}`lensMountWithProducerCaption <EntityRenderer>` | `CAMERA_LENS_MOUNT` | `{{name}} ({{producer.name}})` |
| {cfg}`mountMappingCaption <EntityRenderer>` | `CAMERA_LENS_MOUNT_2_CAMERA_PRODUCER` | `{{cameraLensMount.name}} ({{cameraLensMount.producer.name}})` |
| {cfg}`cameraProducerName <EntityRenderer>` | `CAMERA_PRODUCER` | `{{name}}{{#foundationYear}} ({{foundationYear}}-…){{/foundationYear}}` (shortened; full text in the {doc}`tutorial`) |

### Filters on related-entity columns

A column whose key ends at a related entity gets a filter (a picker where
the user types to search) only if its renderer has **search fields**
({attribute}`searchFields <EntityRenderer>`). The renderer's **sort fields**
({attribute}`sortFields <EntityRenderer>`) set the order of the candidates.
Both are set as described in *Set a field the editor does not show*. More on
related records: {doc}`/concepts/related-data`.

**Example:** {cfg}`producerCaption <EntityRenderer>` has the search fields
{attribute}`name <CameraProducer>`, {attribute}`foundationYear <CameraProducer>`
and {attribute}`shutdownYear <CameraProducer>` and the sort field
{cfg}`sortByName <EntityRendererSortField>` ({attribute}`name <CameraProducer>`,
`ASC`). The renderer {cfg}`lensMountWithProducerCaption <EntityRenderer>` has
no search fields, so the {ui}`Lens Mount` column of the list
{cfg}`lensMountMappings <ViewNode>` shows no filter.

## Good to know

- **No undo in the editor.** Changes are saved immediately. Use
  `cyrodracs_db/backup.sh` before larger changes ({doc}`setup`).
