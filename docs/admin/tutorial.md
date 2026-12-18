---
covers:
  cyrodracs:
    - src/main/java/sciens/cyrodracs/appconfig/service/AppConfigTypeSeeder.java
    - src/main/java/sciens/cyrodracs/appconfig/service/AppConfigTreeBuilder.java
    - src/main/java/sciens/cyrodracs/appconfig/service/AppConfigMutationService.java
    - src/main/java/sciens/cyrodracs/graphql/controller/AppConfigMutationController.java
    - src/main/java/sciens/cyrodracs/appconfig/service/DataFormPersistenceService.java
    - src/main/java/sciens/cyrodracs/appconfig/service/GridDataService.java
    - src/main/java/sciens/cyrodracs/appconfig/service/GridSurfaceResolver.java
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
  cyrodracs: a2990ac
  cyrodracs_frontend: 08389b4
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
backend. Today these are fixed in the enum {cls}`DataFormEntityType`: the
camera entities `CAMERA`, `CAMERA_PRODUCER`, `CAMERA_LENS_MOUNT` and
`CAMERA_LENS_MOUNT_2_CAMERA_PRODUCER`, and the lens entities
`PHOTO_EQUIPMENT_COMPANY`, `COMPANY_NAME`, `CAMERA_LENS_PRODUCER`,
`CAMERA_LENS_MODEL`, `CAMERA_LENS`, `CAMERA_LENS_VERSION`,
`CAMERA_LENS_MOUNT_GENERATION`, `CAMERA_LENS_SHUTTER_PRODUCER`,
`CAMERA_LENS_SHUTTER`, `CAMERA_LENS_SHUTTER_SIZE`,
`CAMERA_LENS_SHUTTER_OPTION`, `SOURCE`, `CAMERA_LENS_MARKET_PRICE`,
`IMAGE_FORMAT`, `CAMERA_LENS_ADAPTER`, `CAMERA_LENS_MODEL_NAME`,
`CAMERA_LENS_MODEL_RELATION`, `COMPANY_RELATION`, `BRAND`, `BRAND_OWNERSHIP`,
`CAMERA_LENS_MODEL_BUILDER`, `FILTER_SYSTEM`,
`CAMERA_LENS_VERSION_FILTER_SYSTEM`, `LENS_HOOD`, `FOCUS_DRIVE`,
`CAMERA_LENS_NOTE`, `CAMERA_LENS_PRICE`, `CAMERA_LENS_CONSTRUCTION`,
`CAMERA_LENS_CONSTRUCTION_TYPE`, `CAMERA_LENS_FEATURE`,
`CAMERA_LENS_CONSTRUCTION_FEATURE`, `PATENT`,
`CAMERA_LENS_CONSTRUCTION_PATENT`, `CAMERA_LENS_MODEL_CONSTRUCTION`,
`CAMERA_LENS_SURFACE`, `CAMERA_LENS_ASPHERIC_COEFFICIENT`,
`CAMERA_LENS_ZOOM_POSITION`, `CAMERA_LENS_ZOOM_GAP`, `CAMERA_LENS_LINE`,
`CAMERA_LENS_LINE_MEMBER` and `SOURCE_KEY_HISTORY` (`lenses.md`). The
configuration editor's drop-down {ui}`Entity` offers all of them in
alphabetical order. This tutorial uses
only the camera entities. A new kind of record (say, a book)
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

To clear a field, empty it (or choose {ui}`(none)`) and click {ui}`Save`.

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
   {{#company}}{{company.name}}{{#company.foundedYear}} ({{company.foundedYear}}-{{#company.closedYear}}{{company.closedYear}}{{/company.closedYear}}{{^company.closedYear}}Now{{/company.closedYear}}){{/company.foundedYear}}{{/company}}
   ```

   A producer is the camera-making role of a company
   ({attribute}`company <CameraProducer>`); name and years belong to the
   company. `{{company.name}}` inserts an attribute of that related record
   ({attribute}`name <PhotoEquipmentCompany>`). `{{#x}}…{{/x}}` is shown
   only if `x` has a value, `{{^x}}…{{/x}}` only if it has none. So the
   producer {rec}`Mamiya <CameraProducer>` is shown as
   {ui}`Mamiya (1940-Now)`, a producer without company as an empty text.
   While you type `{{`, the editor suggests the attributes of the chosen
   entity.

A shorter renderer from the same configuration is
{cfg}`producerCaption <EntityRenderer>` with the template
{val}`{{#company}}{{company.name}}{{/company}}`.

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
   Tick {ui}`Editable` for all three fields: a new field starts as not
   editable and would be shown with a lock.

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

   Click {ui}`Add`. A view node needs a {ui}`View Node Type`: one without
   it is not shown in the {ui}`App` tab, and {ui}`Config issues` warns about
   it. The {ui}`Label` ({attribute}`label <ViewNode>`) is the
   text in the navigation tree. The {ui}`Data Form`
   ({attribute}`dataFormRef <ViewNode>`) is used for the table's {ui}`Add`
   button and the {ui}`Edit` icon in each row; without it the list is
   read-only (rows can still be deleted). {ui}`Entity Provider` offers only
   providers without an expression filter: a list view does not run
   expressions.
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
└─ isNikon   COMPARISON  producer.id EQUALS 3
```

`3` is the id of the producer {rec}`Nikon <CameraProducer>`. A filter on the
id keeps working when a name changes; {attribute}`producer.company.name <Camera>`
`EQUALS` {val}`Nikon` would also find the Nikon cameras.

To build it:

1. Add a provider {val}`nikonCameras` with entity `CAMERA` (as in Step 2).
2. Below it, double-click {ui}`filter`. The panel shows
   {ui}`Add Filter Condition`. {ui}`Code` {val}`and`, {ui}`Filter Type`
   `AND_GROUP`, {ui}`Add`.
3. Below the new {cfg}`and <FilterNode>`, double-click {ui}`children` and add
   the condition: {ui}`Code` {val}`isNikon`, {ui}`Filter Type` `COMPARISON`,
   {ui}`Field (dot-path)` {attribute}`producer.id <Camera>`, {ui}`Operator`
   `EQUALS`, {ui}`Value` {val}`3`.
4. Create the view node. The quickest way: double-click the view node
   {cfg}`cameras <ViewNode>`, click {ui}`Copy`, enter the new code
   {val}`Nikon`, then open the copy and change {ui}`Label` to {val}`Nikon` and
   {ui}`Entity Provider` to {cfg}`nikonCameras <EntityProvider>`. The copy
   keeps all columns.
5. Clear {ui}`Allow add` and {ui}`Save`: a camera added in this list would
   not necessarily be a Nikon. Editing stays
   ([how-to](howtos.md#switch-off-the-add-button)).

A single comparison would also work directly under {ui}`filter`; the group
makes it easy to add more conditions later. A provider uses only one root
filter node, so put further conditions under the group's {ui}`children`. The
operators are listed in {doc}`/reference/filters`.

Users can still use the column filters in this list; they narrow the
provider's result but never widen it ({doc}`/concepts/showing-data`).

## Step 7: an embedded table (grid)

A form can contain a table of the records that belong to the edited
record, its children. In the camera catalog, the producer form
{cfg}`cameraProducer <DataForm>` has the element
{cfg}`lensMountMappings <DataFormElement>` of type `GRID`: it lists the lens
mounts assigned to the producer and lets the user add, edit and remove
assignments. How forms show related records: {doc}`/concepts/related-data`.

**The shortest configuration** of such a table names two things: the form
for one row, and the attribute of a row that points to the edited record.

```text
lensMountMappings          GRID
├─ dataFormRef             lensMountMappingForm
├─ parentReference         cameraProducer
└─ tableColumns
   ├─ col_mount            key cameraLensMount          header Lens Mount  renderer lensMountCaption
   ├─ col_inventor         key cameraLensMount.producer header Inventor    renderer producerCaption
   └─ col_comment          key comment                  header Comment
```

- **Row form.** The grid's {attribute}`dataFormRef <DataFormElement>`
  ({ui}`Data Form` in the editor) is the form that opens for a new or an
  existing row, {cfg}`lensMountMappingForm <DataForm>`, like the form of a
  list view. Its entity also says what the rows are:
  `CAMERA_LENS_MOUNT_2_CAMERA_PRODUCER`.
- **Parent reference.** {attribute}`parentReference <DataFormElement>`
  names the attribute of a row that points to the producer,
  {attribute}`cameraProducer <CameraLensMount2CameraProducer>`. It keeps
  only the rows of the producer being edited, and it links new rows: the
  row form's {cfg}`cameraProducer <DataFormElement>` field (bound to that
  attribute) shows the producer, locked, and the server sets it on save.
- **Columns.** Double-click the element's {ui}`tableColumns` collection
  ({ui}`Add GridTableColumn`). The fields are the same as for list columns.

Without an entity provider the rows are sorted by id. **The real
configuration** adds two refinements:

```text
lensMountMappings          GRID
└─ entityProviderRef       mountsForCurrentProducer   (sort: cameraLensMount.name ASC)

lensMountMappingForm       DataForm
└─ label                   LensMount Assignment
```

- **A provider for the sort.** {cfg}`mountsForCurrentProducer <EntityProvider>`
  has no filter; it only sorts the rows by mount name. A provider can also
  add filters; they apply on top of the parent reference.
- **A label.** The row form's {attribute}`label <DataForm>` names a row in
  the {ui}`+` tooltip ({ui}`Add LensMount Assignment`) and in the path above
  a new row's form ({ui}`New LensMount Assignment`); without it the form's
  code is used.

To build such a grid:

1. Create the form for one row (here {cfg}`lensMountMappingForm <DataForm>`).
   It can have a normal selection list for the parent.
2. In the parent form's {ui}`elements`, add an element with {ui}`Type`
   `GRID`. The editor shows a {ui}`tableColumns` collection below it; add the
   columns there.
3. Double-click the element: with {ui}`Type` `GRID` it offers the
   {ui}`Entity Provider` (optional), the {ui}`Data Form`, the checkbox
   {ui}`Allow add` (unchecked hides {ui}`+`, editing stays) and the
   {ui}`Parent reference`: the row's references to the form's entity type
   (here only {val}`cameraProducer`). Choose the data form and the parent
   reference, tick {ui}`Editable` (a table that is not editable is
   read-only: no {ui}`+`, no edit, no delete), {ui}`Save`.

   The {ui}`Config issues` tab reports a grid with neither provider nor
   data form, a provider and data form of different entity types, and a
   parent reference that does not point to the form's entity type.
4. Optionally give the row form a {attribute}`label <DataForm>`; it is not
   in the editor yet, set it as described in
   [Set a field the editor does not show](howtos.md#set-a-field-the-editor-does-not-show).

While the parent record is still new (not saved yet), rows added in the
grid are kept as *pending* and saved together with the parent; the server
then sets their parent reference. A grid without parent reference cannot
link new rows: saving pending rows of such a grid is refused. A grid that
its visibility rule hides when the parent is saved drops its pending rows.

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
- **A new expression has only a code.** The {ui}`Add Expression` form under
  {ui}`expressions` asks only for the code; open the expression afterwards to
  set type, base class and source.
- **Where this is in the code.** How the editor reads and writes the
  configuration is described for developers in
  {doc}`../dev/workflows/config-editor`.
