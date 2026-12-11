---
covers:
  cyrodracs:
    - src/main/java/sciens/cyrodracs/appconfig/service/AppConfigTypeSeeder.java
    - src/main/java/sciens/cyrodracs/appconfig/service/AppConfigTreeBuilder.java
    - src/main/java/sciens/cyrodracs/appconfig/service/AppConfigMutationService.java
    - src/main/java/sciens/cyrodracs/graphql/controller/AppConfigMutationController.java
    - src/main/java/sciens/cyrodracs/appconfig/service/DataFormPersistenceService.java
    - src/main/java/sciens/cyrodracs/appconfig/service/GridDataService.java
    - src/main/java/sciens/cyrodracs/appconfig/DataFormEntityType.java
  cyrodracs_frontend:
    - lib/admin/admin_tab.dart
    - lib/app_config_editor/app_config_editor_view.dart
    - lib/app_config_editor/app_config_tree_row.dart
    - lib/app_config_editor/app_config_detail_panel.dart
    - lib/models/app_config_node.dart
    - lib/app/app_view.dart
    - lib/basic/form_renderer_view.dart
verified:
  cyrodracs: adca997
  cyrodracs_frontend: 106b159
---

# Tutorial: build an application

This tutorial builds a small application step by step with the built-in
**config editor** ({cls}`AppConfigEditorView`): a list of cameras with a form
to edit them, a second list that shows only Nikon cameras, and a producer
form with an embedded table. No programming is needed for most steps; where
the editor does not offer a field yet, the tutorial says so and shows the way
around it.

Every value used below is the one in the camera catalog's real
**configuration** ({cls}`AppConfig`, stored in `cyrodracs_db/appConfig.db`),
so you can compare your result with the finished example at any time. What
the configuration is and how its parts refer to each other:
{doc}`/concepts/configuration`.

```{admonition} Why the camera entities?
:class: note

The configuration can only refer to entity classes that exist in the
backend. Today these are fixed in the enum {cls}`DataFormEntityType`: `CAMERA`,
`CAMERA_PRODUCER`, `CAMERA_LENS_MOUNT` and
`CAMERA_LENS_MOUNT_2_CAMERA_PRODUCER`. A new kind of record (say, a book)
needs Java code first; see {doc}`../dev/framework-vs-app`. Everything else
in this tutorial (lists, forms, filters, renderers) is pure configuration.
```

## Before you start

- Backend and frontend are running ({doc}`setup`).
- You know the terms *entity provider*, *entity renderer*, *data form* and
  *view node*; see {doc}`/concepts/configuration` or {doc}`/intro/glossary`
  if not.
- The dev database already holds the full camera configuration. If you
  follow the tutorial there, pick new codes (for example {val}`myCameras`
  instead of {val}`cameras`), because codes must be unique within their kind.

## The config editor in two minutes

Open the {ui}`Admin` tab, then {ui}`Config editor`. The screen has two parts:

- {ui}`Config Tree` on the left. The top node is the root of the
  configuration. An empty database gets a root called `default`
  automatically when the backend starts. Below it are five collections:
  {ui}`dataForms`, {ui}`entityProviders`, {ui}`entityRenderers`,
  {ui}`viewTree` and {ui}`expressions`. Collections are shown in grey italics
  with a folder icon; everything else is an element you created.
- The **detail panel** ({cls}`AppConfigDetailPanel`) on the right.
  **Double-click** a node (or select it and press Enter) to open it there.
  Arrow keys move through the tree; typing letters searches node names. The
  {ui}`Reload` button in the tree header loads the configuration again.

What the detail panel shows depends on the node:

| Double-clicked node | Panel | Buttons |
|---|---|---|
| A collection, e.g. {ui}`entityProviders` | An *Add …* form for a new child | {ui}`Add` |
| An element, e.g. the provider {cfg}`cameras <EntityProvider>` | Its fields | {ui}`Save`, {ui}`Copy`, {ui}`Delete` |

{ui}`Copy` asks for a {ui}`New code` and duplicates the element with
everything below it. {ui}`Delete` removes the element and all its children
after a confirmation. Every change is written to the database and takes
effect at once.

After {ui}`Add`, the new element appears in the tree, but the panel closes.
Double-click the new element to set the fields that the *Add* form does
not offer.

```{known-issue}
Some fields cannot be cleared: emptying a field (for example a view node's
{ui}`Label`, a column's {ui}`Renderer (for relationship columns)`, or choosing
{ui}`(none — always visible)` for a visibility expression) and saving keeps
the stored value. Deleting the whole element and adding it again does remove
it.
```

## Step 1: an entity renderer

A related entity, such as a camera's producer, needs an **entity renderer**
({cls}`EntityRenderer`): a template that turns it into text. Create it first,
because lists and forms refer to it. Why lists need renderers:
{doc}`/concepts/showing-data`.

1. Double-click {ui}`entityRenderers`. The panel shows {ui}`Add EntityRenderer`.
2. {ui}`Code`: {val}`cameraProducerName`. {ui}`Entity`: `CAMERA_PRODUCER`.
   Click {ui}`Add`.
3. Double-click the new {cfg}`cameraProducerName <EntityRenderer>`. Fill in
   {ui}`Mustache Template` (field {attribute}`template <EntityRenderer>`) and
   click {ui}`Save`:

   ```text
   {{name}}{{#foundationYear}} ({{foundationYear}}-{{#shutdownYear}}{{shutdownYear}}{{/shutdownYear}}{{^shutdownYear}}Now{{/shutdownYear}}){{/foundationYear}}
   ```

   `{{name}}` inserts an attribute ({attribute}`name <CameraProducer>`).
   `{{#x}}…{{/x}}` is shown only if `x` has a value, `{{^x}}…{{/x}}` only if
   it has none. So the producer {rec}`Mamiya <CameraProducer>` is shown as
   {ui}`Mamiya (1940-05-Now)`. While you type `{{`, the editor suggests the
   attributes of the chosen entity.

A shorter renderer from the same configuration is
{cfg}`producerCaption <EntityRenderer>` with the template {val}`{{name}}`.

## Step 2: entity providers

An **entity provider** ({cls}`EntityProvider`) says which entities to load.
Create two:

1. Double-click {ui}`entityProviders` ({ui}`Add EntityProvider`).
2. {ui}`Code`: {val}`cameraProducers`, {ui}`Entity`: `CAMERA_PRODUCER`,
   {ui}`Add`.
3. Again: {ui}`Code`: {val}`cameras`, {ui}`Entity`: `CAMERA`, {ui}`Add`.

A provider without filter loads all entities of its type. Each provider in
the tree has two collections:

- {ui}`sortFields` ({attribute}`sortFields <EntityProvider>`): double-click
  it for {ui}`Add Sort Field` with {ui}`Code`, {ui}`Field (dot-path)` and
  {ui}`Direction`. The provider {cfg}`allCameraLensMounts <EntityProvider>`,
  for example, has the sort field {cfg}`sortByName <SortField>` with field
  {attribute}`name <CameraLensMount>` and direction `ASC`.
- {ui}`filter` ({attribute}`filter <EntityProvider>`): see Step 6.

## Step 3: a data form

A **data form** ({cls}`DataForm`) is the form for creating and editing one
kind of entity. What a form is made of: {doc}`/concepts/building-a-form`.

1. Double-click {ui}`dataForms`. The panel shows {ui}`Add DataForm` with only
   a {ui}`Code`: enter {val}`camera` and click {ui}`Add`.
2. Double-click the new {cfg}`camera <DataForm>`, choose {ui}`Entity` `CAMERA`
   and click {ui}`Save`. Set the entity before adding fields: only then does
   the editor offer the {ui}`Data Binding` field and its suggestions.
3. Below {cfg}`camera <DataForm>`, double-click {ui}`elements`
   ({ui}`Add DataFormElement`) and add the fields, the **form elements**
   ({cls}`DataFormElement`). {ui}`Code` is the element's name; {ui}`Type` is
   the input (see {doc}`/reference/element-types`); {ui}`Data Binding`
   ({attribute}`dataBinding <DataFormElement>`) is the attribute of the camera
   that the field shows and changes. While typing a binding the editor
   proposes attributes; the {ui}`Browse attributes` button opens a picker.

   | Code | Type | Data Binding | Entity Provider | Entity Renderer |
   |---|---|---|---|---|
   | {val}`name` | `INPUT_STRING` | {attribute}`name <Camera>` | | |
   | {val}`cameraProducer` | `ENTITY_SELECT` | {attribute}`producer <Camera>` | {cfg}`cameraProducers <EntityProvider>` | {cfg}`cameraProducerName <EntityRenderer>` |
   | {val}`releaseYear` | `DATE_PICKER__YEAR_MONTH` | {attribute}`releaseYear <Camera>` | | |

   The {ui}`Entity Provider` and {ui}`Entity Renderer` fields
   ({attribute}`entityProviderRef <DataFormElement>`,
   {attribute}`entityRendererRef <DataFormElement>`) appear only when the type
   is `ENTITY_SELECT`. The provider supplies the choices, the renderer their
   text; the dropdown stays empty unless both are set.

   ```{known-issue}
   Some input types, among them `INPUT_NUMBER`, `INPUT_EMAIL` and `TEXTAREA`,
   do not show the stored value when an existing record is edited, and
   {ui}`Submit` then saves an empty value over it. The types used here are
   not affected.
   ```

   ```{known-issue}
   A form element has no label field yet: the form shows the element's code
   as the field label ({ui}`cameraProducer`, not {ui}`Producer`). Choose codes
   that read well.
   ```

The fields appear in the form in the order you add them. The real
{cfg}`camera <DataForm>` form also has a fourth field,
{cfg}`cameraLensMount2CameraProducer <DataFormElement>`, which is explained in
{doc}`howtos`.

## Step 4: a list view

The list view is what users see in the {ui}`App` tab: an entry in the
navigation tree that opens a table. It is a **view node** ({cls}`ViewNode`);
how view nodes make up the navigation: {doc}`/concepts/screens-and-navigation`.

1. Double-click {ui}`viewTree` ({ui}`Add ViewNode`) and fill in:

   | Field | Value |
   |---|---|
   | {ui}`Code` | {val}`cameras` |
   | {ui}`View Node Type` | `ENTITY_LIST` |
   | {ui}`Label` | {val}`Cameras` |
   | {ui}`Entity Provider` | {cfg}`cameras <EntityProvider>` |
   | {ui}`Data Form` | {cfg}`camera <DataForm>` |

   Click {ui}`Add`. The {ui}`Label` ({attribute}`label <ViewNode>`) is the
   text in the navigation tree. The {ui}`Data Form`
   ({attribute}`dataFormRef <ViewNode>`) is used for the table's {ui}`Add`
   button and the {ui}`Edit` icon in each row; without it the list is
   read-only (rows can still be deleted).
2. Below the new view node, double-click {ui}`tableColumns`
   ({ui}`Add TableColumn`) and add one **table column** ({cls}`TableColumn`)
   per row of the table below. {ui}`Key (entity attribute, dot-path)`
   ({attribute}`key <TableColumn>`) says which attribute the column shows,
   with suggestions from the provider's entity;
   {ui}`Header (display text)` ({attribute}`header <TableColumn>`) is the
   column title.

   | Code | Key | Header | Renderer |
   |---|---|---|---|
   | {val}`name` | {attribute}`name <Camera>` | {val}`Name` | |
   | {val}`cameraProducer` | {attribute}`producer <Camera>` | {val}`Producer` | {cfg}`cameraProducerName <EntityRenderer>` |
   | {val}`releaseYear` | {attribute}`releaseYear <Camera>` | {val}`Release` | |

   {attribute}`producer <Camera>` is a related entity, so the column needs a
   renderer (field {ui}`Renderer (for relationship columns)`,
   {attribute}`entityRendererRef <TableColumn>`); without one the cell shows
   the producer's id. The checkbox {ui}`Restrict filter options to visible rows`
   ({attribute}`restrictByVisibleRows <TableColumn>`) can stay on;
   {doc}`howtos` explains it.

Columns appear in the order you add them. How provider, view node and
renderer work together: {doc}`/concepts/showing-data`.

## Step 5: try it

Switch to the {ui}`App` tab. The navigation tree on the left now has the
entry {ui}`Cameras`; double-click it.

```{known-issue}
The {ui}`App` tab loads the navigation tree only when it is built. If the new
entry is missing, switch to another tab and back, or reload the page (`F5`).
```

- The table shows {codeval}`10 <cyrodracs_frontend/lib/app/app_view.dart _pageSize>`
  cameras per page, with page buttons below.
- Every column header has a filter input that fits the attribute: text for
  {attribute}`name <Camera>`, a from/to range for
  {attribute}`releaseYear <Camera>`, a picker for
  {attribute}`producer <Camera>`. These come automatically from the attribute
  types; see {doc}`/reference/filters`.
- The {ui}`Add` button and the {ui}`Edit` icon open the
  {cfg}`camera <DataForm>` form. Pick a producer from the dropdown and click
  {ui}`Submit`; the camera is saved and the table returns.

## Step 6: a filtered list

A provider can carry a fixed **filter** ({cls}`FilterNode`). The
configuration has a list {ui}`Nikon` that shows only Nikon cameras. Its
provider {cfg}`nikonCameras <EntityProvider>` has this filter tree:

```text
and          AND_GROUP
└─ isNikon   COMPARISON  producer.name EQUALS Nikon
```

To build it:

1. Add a provider {val}`nikonCameras` with entity `CAMERA` (as in Step 2).
2. Below it, double-click {ui}`filter`. The panel shows
   {ui}`Add Filter Condition`. {ui}`Code` {val}`and`, {ui}`Filter Type`
   `AND_GROUP`, {ui}`Add`.
3. Below the new {cfg}`and <FilterNode>`, double-click {ui}`children` and add
   the condition: {ui}`Code` {val}`isNikon`, {ui}`Filter Type` `COMPARISON`,
   {ui}`Field (dot-path)` {attribute}`producer.name <Camera>`, {ui}`Operator`
   `EQUALS`, {ui}`Value` {val}`Nikon`.
4. Create the view node. The quickest way: double-click the view node
   {cfg}`cameras <ViewNode>`, click {ui}`Copy`, enter the new code
   {val}`Nikon`, then open the copy and change {ui}`Label` to {val}`Nikon` and
   {ui}`Entity Provider` to {cfg}`nikonCameras <EntityProvider>`. The copy
   keeps all columns.

A single comparison would also work directly under {ui}`filter`; the group
makes it easy to add more conditions later. A provider uses only one root
filter node, so put further conditions under the group's {ui}`children`. The
operators are listed in {doc}`/reference/filters`.

Users can still use the column filters in this list; they narrow the
provider's result but never widen it ({doc}`/concepts/showing-data`).

## Step 7: an embedded table (grid)

A form can contain a table of related entities. In the camera catalog, the
producer form {cfg}`cameraProducer <DataForm>` has the element
{cfg}`lensMountMappings <DataFormElement>` of type `GRID`: it lists the lens
mounts assigned to the producer and lets the user add, edit and remove
assignments. How forms show related records: {doc}`/concepts/related-data`.
The finished configuration:

```text
lensMountMappings          GRID
├─ entityProviderRef       mountsForCurrentProducer
├─ tableColumns
│  ├─ col_mount            key cameraLensMount          header Lens Mount  renderer lensMountCaption
│  ├─ col_inventor         key cameraLensMount.producer header Inventor    renderer producerCaption
│  └─ col_comment          key comment                  header Comment
└─ addAction               addLensMountMapping
   ├─ targetDataFormRef    lensMountMappingForm
   ├─ childLabel           LensMount Assignment
   └─ contextBindings
      └─ cameraProducerBinding   target cameraProducer, source ENTITY
```

The pieces:

- **Rows.** The grid shows the rows of an entity provider
  ({attribute}`entityProviderRef <DataFormElement>`). That provider must keep
  only the rows that belong to the producer being edited.
  {cfg}`mountsForCurrentProducer <EntityProvider>` does this with an
  **expression** ({cls}`Expression`),
  {cfg}`producerMountFilter <Expression>` (base class `FILTER`), which
  compares {attribute}`cameraProducer.id <CameraLensMount2CameraProducer>`
  with the edited producer's id. Expressions of this kind are short pieces of
  Java; the editor's {ui}`Edit Source` button opens a code editor with a
  {ui}`Check` button that compiles the code. See
  {doc}`/reference/expression-types` and {doc}`/concepts/dynamic-forms`.
- **Columns.** Double-click the element's {ui}`tableColumns` collection
  ({ui}`Add GridTableColumn`). The fields are the same as for list columns.

  ```{known-issue}
  New grid columns are stored correctly, but saving changes to an existing
  grid column (key, header, renderer, checkbox) stores them under the wrong
  field, and the backend ignores them. Delete the column and add it again
  instead.
  ```

- **Add and edit.** The **add action** ({cls}`AddAction`,
  {attribute}`addAction <DataFormElement>`) names the form that opens for a
  new or an existing row ({cfg}`lensMountMappingForm <DataForm>`) and which of
  its fields is filled in from the parent: the **context binding**
  ({cls}`ContextBinding`) {cfg}`cameraProducerBinding <ContextBinding>` sets
  the form's {cfg}`cameraProducer <DataFormElement>` field to the id of the
  producer being edited (`ENTITY`) and shows it read-only. Without an add
  action the grid has no {ui}`Add` and {ui}`Edit` buttons.

To build such a grid:

1. Create the provider for the rows, with its filter expression, and the
   form for one row (here {cfg}`lensMountMappingForm <DataForm>`).
2. In the parent form's {ui}`elements`, add an element with {ui}`Type`
   `GRID`. The editor shows a {ui}`tableColumns` collection below it; add the
   columns there.
3. Set the element's entity provider and the add action.

   ```{known-issue}
   The config editor does not offer the entity provider and the add action
   of a grid yet. Set them with GraphiQL as described in {doc}`howtos` under
   *Set a field the editor does not show*. Do not use {ui}`Add` under
   {ui}`contextBindings`: that collection has no link to its parent, so a
   binding added there ends up outside the tree.
   ```

While the parent entity is still new (not saved yet), rows added in the
grid are kept as *pending* and saved together with the parent.

## What you built

| Element | Code | Role |
|---|---|---|
| Entity renderer | {cfg}`cameraProducerName <EntityRenderer>` | Producer as text in lists and dropdowns |
| Entity providers | {cfg}`cameraProducers <EntityProvider>`, {cfg}`cameras <EntityProvider>`, {cfg}`nikonCameras <EntityProvider>` | What to load |
| Data form | {cfg}`camera <DataForm>` | Create and edit a camera |
| View nodes | {cfg}`cameras <ViewNode>`, {cfg}`Nikon <ViewNode>` | The list entries in the {ui}`App` tab |
| Grid element | {cfg}`lensMountMappings <DataFormElement>` in {cfg}`cameraProducer <DataForm>` | Lens mounts of a producer |

Next: {doc}`howtos` for selection lists that depend on other fields, required
fields and visibility rules. All elements and fields are listed in
{doc}`/reference/config`.

## Good to know

- **The order cannot be changed in the editor.** Columns, form fields and
  view nodes appear in the order they were created. To move one, delete and
  add it again.
- **The Add form under {ui}`expressions` is titled {ui}`Add DataForm`.** It
  still creates an expression with the given code; open it afterwards to set
  type, base class and source.
- **Where this is in the code.** How the editor reads and writes the
  configuration is described for developers in
  {doc}`../dev/workflows/config-editor`.
