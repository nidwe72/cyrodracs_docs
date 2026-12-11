---
covers:
  cyrodracs:
    - src/main/java/sciens/cyrodracs/graphql/controller/AppConfigQueryController.java
    - src/main/java/sciens/cyrodracs/graphql/controller/DataFormQueryController.java
    - src/main/java/sciens/cyrodracs/graphql/controller/DataMutationController.java
    - src/main/java/sciens/cyrodracs/graphql/controller/ViewQueryController.java
    - src/main/java/sciens/cyrodracs/appconfig/service/DataFormPersistenceService.java
    - src/main/java/sciens/cyrodracs/appconfig/service/DataFormEvaluationService.java
    - src/main/java/sciens/cyrodracs/appconfig/service/EntitySelectService.java
    - src/main/java/sciens/cyrodracs/appconfig/service/GridDataService.java
    - src/main/java/sciens/cyrodracs/expression/EditorEntityBuilder.java
  cyrodracs_frontend:
    - lib/app/app_view.dart
    - lib/basic/form_renderer_view.dart
    - lib/models/editor_stack.dart
    - lib/app_config_editor/app_config_service.dart
verified:
  cyrodracs: adca997
  cyrodracs_frontend: b7676af
---

# Opening, editing and saving a form

A **data form** ({cls}`DataForm`), or form for short, edits one entity,
for example one camera producer. It is a list of **elements**
({cls}`DataFormElement`): text fields, date pickers, selects of related
entities, and **grids** (element type `GRID`) that show the entity's child
rows. This page follows one form from the edit click in a list view
through editing to the single request that saves everything.

*The idea behind it, without code:* {doc}`/concepts/building-a-form`.

The running example is the form {cfg}`cameraProducer <DataForm>` of the
camera catalog (the current example application). It has three fields and
one grid:

| Element | Type | Binds to |
|---|---|---|
| {cfg}`name <DataFormElement>` | `INPUT_STRING` | {attribute}`name <CameraProducer>` |
| {cfg}`foundationYear <DataFormElement>` | `DATE_PICKER__YEAR_MONTH` | {attribute}`foundationYear <CameraProducer>` |
| {cfg}`shutdownYear <DataFormElement>` | `DATE_PICKER__YEAR_MONTH` | {attribute}`shutdownYear <CameraProducer>` |
| {cfg}`lensMountMappings <DataFormElement>` | `GRID` | rows from the entity provider {cfg}`mountsForCurrentProducer <EntityProvider>` |

The grid lists which lens mounts the producer uses (entity
{cls}`CameraLensMount2CameraProducer`). Its **add action**
({cls}`AddAction`, here {cfg}`addLensMountMapping <AddAction>`) opens the
form {cfg}`lensMountMappingForm <DataForm>` for a new row and fills that
row's field {attribute}`cameraProducer <CameraLensMount2CameraProducer>`
with the producer being edited. For the parts about field evaluation, the
example is the form {cfg}`camera <DataForm>`, where the lens mount select
depends on the selected producer.

**Before this starts**, the user has opened a list view (see
{doc}`list-view`). Its {cls}`ViewNode` names the form to use for editing
({attribute}`dataFormRef <ViewNode>`); for the list {ui}`CameraProducers`
that is {cfg}`cameraProducer <DataForm>`.

## In short

1. The user clicks the edit icon of a row (or the add button above the
   table for a new entity).
2. The frontend loads the configuration, builds the form definition from
   it and, for an existing entity, asks the backend for the field values
   (query `dataFormData`).
3. The form is shown. At the same time, each grid loads its rows (query
   `gridData`) and the backend evaluates the form once (query
   `evaluateDataForm`): which elements are visible and which options each
   entity select offers.
4. While the user edits, a change to a field that other elements depend on
   triggers a new evaluation for just those elements.
5. Rows added to a grid while the parent entity is still new are kept in
   the browser as **pending children** ({cls}`PendingChild`).
6. {ui}`Submit` sends one mutation `saveDataFormData` with the field values
   and all pending children. The backend saves parent and children in one
   database transaction and checks mandatory fields, filtered selects and
   unique constraints. If anything fails, nothing is saved.

## Sequence diagram

```{uml} ../../diagrams/workflow-forms.puml
:caption: Opening, editing and saving a form — click to enlarge
:alt: Sequence diagram from the edit click through loading the form definition and values, grid data and form evaluation, editing with re-evaluation, adding a pending grid row, to saving everything in one transaction
```

## Step by step

### 1. Opening the form

In the list view, each row has an edit icon if the {cls}`ViewNode` has a form
({attribute}`dataFormRef <ViewNode>`). The icon calls `_editEntity` in {cls}`AppView`
(`lib/app/app_view.dart`); the add button above the table calls
`_addEntity`. Both call `_pushEditor` with the form code; only
`_editEntity` passes an entity id.

`_pushEditor` does two things:

- **Form definition.** It loads the whole configuration again with the
  query `appConfig` (`AppConfigService.fetchTree`) and builds a {cls}`DataForm`
  model from it (`_buildDataFormByCode`): elements with type, data binding,
  entity provider and renderer, {attribute}`reloadOnChangeOf <DataFormElement>`,
  {attribute}`mandatory <DataFormElement>`, and for grids the table columns
  and the add action with its context bindings.
  Loading it fresh means a form always reflects the latest configuration.
- **Values.** For an existing entity it sends the query
  `dataFormData(dataFormCode, entityId)`. {cls}`DataFormQueryController` hands
  it to `DataFormPersistenceService.load`, which finds the entity by id
  and reads, for each element, the property its data binding
  ({attribute}`dataBinding <DataFormElement>`) names (or the element code if
  there is no binding). A related entity is returned as its
  id. Grid elements are skipped; they load their own rows.

The result becomes an {cls}`EditorFrame` (`lib/models/editor_stack.dart`) that
is pushed onto the {cls}`EditorStack`. The stack is what allows nested editing:
opening a grid row's form pushes a second frame on top, and the path above
the form shows every open frame, so the user can jump back to any of them.
Leaving with unsaved changes asks for confirmation first.

### 2. Rendering the elements

`_buildEditorView` shows the top frame as a {cls}`FormRendererView`
(`lib/basic/form_renderer_view.dart`). On start it fills its value map:
a value from a context binding wins (see step 5), then the loaded value,
otherwise a type default (for example `false` for a checkbox).

Elements are laid out in rows of a Bootstrap-style 12-column grid. Each
element type maps to a Flutter widget in `_buildField`; for example
`INPUT_STRING` becomes a `TextFormField`, `DATE_PICKER__YEAR_MONTH` a
month picker ({cls}`_YearMonthField`), `ENTITY_SELECT` a dropdown of related
entities ({cls}`_EntitySelectField`) and `GRID` an embedded table
({cls}`_GridField`). The full mapping is in {doc}`/reference/element-types`. The
element code is used as the field label.

### 3. Loading the grid rows

A {cls}`_GridField` for an existing entity sends the query `gridData` with the
form code, the element code, the entity id and the current form values.
`ViewQueryController.gridData` calls `GridDataService.getGridData`:

- It finds the grid's entity provider, here
  {cfg}`mountsForCurrentProducer <EntityProvider>`.
- It builds an **editor entity**: a not-persisted copy of the entity being
  edited, filled from the form values (`EditorEntityBuilder.buildFromFormState`).
  Expressions can read it, so the grid can depend on what the user has
  typed but not saved yet.
- The provider's filter is the expression
  {cfg}`producerMountFilter <Expression>`
  ({attribute}`filterInjectableRef <EntityProvider>`). It reads
  the editor entity and returns "`cameraProducer.id` equals the producer's
  id", or a filter that matches nothing for a producer without id.
- It runs the query (all rows, no paging) and renders each column with its
  renderer, the same way as in a list view:
  {attribute}`cameraLensMount <CameraLensMount2CameraProducer>` with the
  template `{{name}}`,
  {attribute}`cameraLensMount.producer <CameraLensMount2CameraProducer>` with
  `{{name}}`.

For a new entity no request is sent; the grid only shows pending rows.
Sorting and column filters in a grid work as in list views; see
{doc}`column-filters`.

### 4. Evaluation: visibility and select options

After the first frame is drawn, {cls}`FormRendererView` calls `_evaluateForm`,
which sends the query `evaluateDataForm` (`AppConfigService.fetchFormEvaluation`).
`DataFormEvaluationService.evaluate` builds the editor entity from the form
values (or loads the saved entity if there are none) and puts it into the
expression context as `editor`. Then, for every element that has a
**visibility rule** ({cls}`VisibilityRule`) or an entity provider, it
computes an {cls}`ElementState`:

- **visible:** the result of the visibility rule's expression
  (`ExpressionResolver.resolveBoolean`). Elements without a rule stay
  visible.
- **options:** for an `ENTITY_SELECT`, the entities of its provider,
  rendered with its renderer (`EntitySelectService.getOptions`). If the
  provider has an expression filter
  ({attribute}`filterInjectableRef <EntityProvider>`), that filter
  sees the editor entity.

The frontend hides invisible elements and gives the selects their options.
How expressions are compiled and run is described in {doc}`expressions`.

**While editing**, every change goes through `_updateValue`. If another
element lists the changed element in
{attribute}`reloadOnChangeOf <DataFormElement>`, that element's
value is cleared and `evaluateDataForm` is sent again with
`changedElement`. The backend then evaluates only the affected elements:
`resolveAffectedElements` follows the
{attribute}`reloadOnChangeOf <DataFormElement>` links from the
changed element, including indirect ones.

Example from the form {cfg}`camera <DataForm>`: the element
{cfg}`cameraLensMount2CameraProducer <DataFormElement>` has
{attribute}`reloadOnChangeOf <DataFormElement>` =
{cfg}`cameraProducer <DataFormElement>`, a visibility rule with the
expression {cfg}`isCameraProducerSelected <Expression>` and the provider
{cfg}`mountsForCamera <EntityProvider>`, whose filter
{cfg}`cameraMountFilter <Expression>` keeps only the mounts of the camera's
producer. On a new camera it is hidden. When the user picks a producer, the
backend builds a {cls}`Camera` with that producer, the
visibility rule returns true, and the select shows only that producer's
mounts.

### 5. Adding grid rows, also before the parent is saved

The grid's add button (tooltip {ui}`Add`) runs its add action. For
{cfg}`lensMountMappings <DataFormElement>` the action targets the form
{cfg}`lensMountMappingForm <DataForm>`
({attribute}`targetDataFormRef <AddAction>`) and has the **context binding**
({cls}`ContextBinding`) {cfg}`cameraProducerBinding <ContextBinding>`:
{attribute}`cameraProducer <CameraLensMount2CameraProducer>` ← `ENTITY`. The
new row's field {attribute}`cameraProducer <CameraLensMount2CameraProducer>`
gets the id of the entity being edited. `onGridAction` makes {cls}`AppView`
push a second editor frame for that form. A context-bound field is shown
read-only.

What happens on {ui}`Submit` in the child form depends on the parent:

- **Parent already saved.** The child is saved at once with its own
  `saveDataFormData` (step 6). The editor returns to the parent, whose grid
  reloads and shows the new row.
- **Parent is new (no id yet).** The bound field shows
  {ui}`(will be assigned on save)`. Instead of saving, `onBeforeSave` hands
  the values to `_popEditor`, which stores a {cls}`PendingChild` on the
  parent frame: the child form code, the field that will receive the parent
  id ({attribute}`contextBindingTarget <PendingChild>`), the values, and display labels for the grid.
  Nothing is sent to the database. The grid shows pending rows
  highlighted, with a remove icon instead of edit and delete. Values of
  columns with a dot path, like
  {attribute}`cameraLensMount.producer <CameraLensMount2CameraProducer>`, are looked up
  with the query `resolveDotPathValues`.

### 6. Saving

{ui}`Submit` calls `_onSubmit` and then `_persistEntity`. It collects the
values of the form's own elements and all pending children of all grids
and sends one mutation:

```graphql
mutation SaveFormData($input: DataFormDataInput!) {
  saveDataFormData(input: $input) { success error data { entityId } }
}
```

`DataMutationController.saveDataFormData` calls
`DataFormPersistenceService.saveWithChildren` if there are pending
children, otherwise `save`. Both are transactional; `saveWithChildren`
calls `save` and itself inside the same transaction.

`save` works like this:

1. Load the entity by id, or create a new instance of the form's entity
   class.
2. `applyValues`: set every value through the setter named by the data
   binding. Values for related entities arrive as ids and are loaded
   first. Text is converted to the property type (numbers, booleans,
   `YearMonth`, …). Grid elements are skipped.
3. `checkMandatoryFields`: every element marked
   {attribute}`mandatory <DataFormElement>` must have a value. In the form
   {cfg}`camera <DataForm>`, {cfg}`name <DataFormElement>` and
   {cfg}`cameraProducer <DataFormElement>` are mandatory.
4. `checkFilteredEntitySelectValues`: for an `ENTITY_SELECT` whose
   provider has an expression filter, run the filter again with the entity
   being saved as `editor` and check that the chosen value is in the
   result. This catches values that became invalid, for example a lens
   mount that does not belong to the camera's producer.
5. `checkUniqueConstraints`: for each `@UniqueConstraint` on the entity
   class, count existing rows with the same values. For example
   {cls}`CameraLensMount2CameraProducer` may hold each pair of lens mount and
   producer only once.
6. `merge` the entity and return its id.

`saveWithChildren` then saves each pending child the same way, after
putting the new parent id into the child's
{attribute}`contextBindingTarget <PendingChild>` field (here
{attribute}`cameraProducer <CameraLensMount2CameraProducer>`).

If any step throws, for example a duplicate lens mount in the third
pending row, the transaction is rolled back: neither the producer nor any
row is saved. The controller turns the exception into
`success: false` with the message as `error`, and the form shows it below
the {ui}`Submit` button; the user can fix the input and submit again, because
the pending rows are still there. On success, `onSaved` closes the editor
and the list reloads.

## Good to know

- **Mandatory is only checked on the server.** The frontend reads
  {attribute}`mandatory <DataFormElement>` but has no validators. An empty
  mandatory field is reported after {ui}`Submit` as
  {ui}`Field 'name' is mandatory and must not be empty`.
- **Visibility is only re-evaluated through {attribute}`reloadOnChangeOf <DataFormElement>`.** A
  change to a field that no element lists in
  {attribute}`reloadOnChangeOf <DataFormElement>` triggers no
  evaluation, even if a visibility rule reads that field.
- **Several field widgets ignore loaded values.** Only text fields
  (`INPUT_STRING`), the date pickers (`DATE_PICKER`,
  `DATE_PICKER__YEAR_MONTH`) and entity selects show the value loaded for an
  existing entity. Others, such as `INPUT_NUMBER` or `TEXTAREA`, start
  empty and save an empty value when the user does not touch them. The
  forms of the camera catalog use only the types that work.
- **Deleting a grid row is not part of the save.** The delete icon in a
  grid deletes the row immediately (mutation `deleteGridEntity`), even if
  the parent form is not submitted afterwards.
- **Pending children are one level deep.** The backend accepts nested
  pending children, but the frontend always sends an empty list for them:
  a grid inside a pending child's form cannot collect rows of its own.
- **Entity selects load twice on open.** Each {cls}`_EntitySelectField` first
  loads all options of its provider without form context
  (`entitySelectOptions`); when the evaluation answers, it is rebuilt with
  the evaluated options.
- **On the server, filtered selects are rechecked without form values.**
  `checkFilteredEntitySelectValues` passes an empty `formState` to the
  filter; filters must read the `editor` entity, as the camera filters do.
- **Entity types are currently camera-specific.** The entity class of a
  form comes from the enum {cls}`DataFormEntityType`, which lists the camera
  entities; see {doc}`../framework-vs-app`.

## Where to look in the code

| What | Where |
|---|---|
| Edit/add click, editor stack, pending children | `cyrodracs_frontend/lib/app/app_view.dart` (`_editEntity`, `_addEntity`, `_pushEditor`, `_popEditor`, `_buildEditorView`, `_buildDataFormByCode`) |
| Editor frames, {cls}`PendingChild` | `cyrodracs_frontend/lib/models/editor_stack.dart` |
| Field widgets, evaluation, save request, grid | `cyrodracs_frontend/lib/basic/form_renderer_view.dart` (`_updateValue`, `_evaluateForm`, `_persistEntity`, `_buildField`, `_GridField`) |
| `appConfig`, `evaluateDataForm`, `entitySelectOptions` requests | `cyrodracs_frontend/lib/app_config_editor/app_config_service.dart` |
| GraphQL entry points | {cls}`DataFormQueryController` (`dataFormData`, `evaluateDataForm`), `ViewQueryController.gridData`, {cls}`DataMutationController` (`saveDataFormData`, `deleteGridEntity`) |
| Loading and saving, all checks | {cls}`DataFormPersistenceService` (`load`, `save`, `saveWithChildren`) |
| Visibility and options | `DataFormEvaluationService.evaluate`, `EntitySelectService.getOptions` |
| Grid rows | `GridDataService.getGridData` |
| Editor entity from form values | `EditorEntityBuilder.buildFromFormState` |
