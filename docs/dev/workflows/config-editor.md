---
covers:
  cyrodracs:
    - src/main/java/sciens/cyrodracs/graphql/controller/AppConfigMutationController.java
    - src/main/java/sciens/cyrodracs/graphql/controller/AppConfigQueryController.java
    - src/main/java/sciens/cyrodracs/graphql/controller/EntityQueryController.java
    - src/main/java/sciens/cyrodracs/graphql/GraphQLSchemaConfig.java
    - src/main/java/sciens/cyrodracs/graphql/JavaSchemaGenerator.java
    - src/main/java/sciens/cyrodracs/appconfig/service/AppConfigMutationService.java
    - src/main/java/sciens/cyrodracs/appconfig/service/DataBindingService.java
    - src/main/java/sciens/cyrodracs/appconfig/service/AppConfigTreeBuilder.java
    - src/main/java/sciens/cyrodracs/appconfig/AppConfigStore.java
  cyrodracs_frontend:
    - lib/home_page.dart
    - lib/admin/admin_tab.dart
    - lib/app_config_editor/app_config_editor_view.dart
    - lib/app_config_editor/app_config_tree_row.dart
    - lib/app_config_editor/app_config_detail_panel.dart
    - lib/app_config_editor/app_config_service.dart
    - lib/models/app_config_node.dart
    - lib/app/app_view.dart
verified:
  cyrodracs: adca997
  cyrodracs_frontend: b7676af
---

# The AppConfig editor

The **AppConfig editor** ({cls}`AppConfigEditorView`) is the built-in editor
for the configuration tree (the {cls}`AppConfig`: forms, entity providers,
renderers, views, expressions; see {doc}`/intro/glossary`). It is part of the
Flutter frontend. This page shows how it displays the tree, how an edit
travels to the database, and how the backend makes the change visible to the
rest of the application.

*The idea behind it, without code:* {doc}`/concepts/configuration`.

**Where to find it.** The frontend has three top-level tabs ({cls}`HomePage`
in `lib/home_page.dart`): {ui}`App`, {ui}`Admin` and {ui}`Playground`. The
{ui}`Admin` tab ({cls}`AdminTab`) has two sub-tabs; the first one,
{ui}`Config editor`, is {cls}`AppConfigEditorView`.

**How the configuration is stored.** The backend keeps the configuration as
rows in the table `app_config_object` (`id`, `code`, `enum_value`,
`parent_object_id`, `type_id`); the type of each row comes from
`app_config_type`. A field value of a node is a **child row**: a text value
is in the child's `code`, an enum value in its `enum_value`. For example, the
element {cfg}`cameraProducer <DataFormElement>` of the form
{cfg}`camera <DataForm>` (row 42) has these children:

| id | code | enum_value | type |
|---|---|---|---|
| 43 | `cameraProducer_type` | `ENTITY_SELECT` | `DataFormElementType` |
| 45 | {attribute}`producer <Camera>` | | `DataBinding` |
| 46 | {cfg}`cameraProducers <EntityProvider>` | | `EntityProviderRef` |
| 47 | {cfg}`cameraProducerName <EntityRenderer>` | | `EntityRendererRef` |

Editing a field therefore means updating (or inserting) one child row.

## In short

1. The editor loads the whole configuration with the GraphQL query
   `appConfig` and turns it into a tree of {cls}`AppConfigNode` objects.
2. The user double-clicks a node; a detail panel on the right shows its
   fields. For fields that hold an attribute path (data binding, column key,
   filter field, sort field), the panel asks the backend which attributes the
   entity has and offers them as completions.
3. On {ui}`Save`, the panel finds out which fields changed and sends one or more
   GraphQL mutations.
4. The backend writes the change to `app_config_object`, then rebuilds the
   in-memory configuration from all rows (`AppConfigStore.reload`) and
   returns the new configuration.
5. The editor redraws the tree from that answer. All later requests from the
   product UI are served from the rebuilt configuration.

## Sequence diagram

The diagram follows a typical edit: the user changes the {ui}`Data Binding` of
a {cls}`DataFormElement`, picks a relation from the completion list and saves.

```{uml} ../../diagrams/workflow-config-editor.puml
:caption: Editing a DataForm element in the AppConfig editor — click to enlarge
:alt: Sequence diagram from the double-click on a tree node through the binding completion query and the updateDataFormElementFull mutation to the stored rows, the rebuild of the in-memory configuration and the redrawn tree
```

## Step by step

### 1. Loading and showing the tree

When `AppConfigEditorView` is created it calls `AppConfigService.fetchTree`,
which sends the query `appConfig` with the fragment `AppConfigFields`. The
backend answers from memory: `AppConfigQueryController.appConfig` returns
`AppConfigStore.getAppConfig()`. The reload button in the tree header calls
`fetchTree` again.

`AppConfigNode.fromJson` (`lib/models/app_config_node.dart`) turns the
answer into a tree with two kinds of nodes:

- **Instance nodes** are real configuration objects (a {cls}`DataForm`, a
  {cls}`DataFormElement`, a {cls}`ViewNode`, …). They carry the database `id`, a
  `typeCode` and the field values.
- **Collection nodes** group children of one type, for example `dataForms`,
  `elements`, `tableColumns`, `sortFields`. They carry the `childTypeCode`
  (the type a new child gets) and the `parentId`. Below the root there are
  always the collections `dataForms`, `entityProviders`, `entityRenderers`,
  `viewTree` and `expressions`.

The tree on the left is a flat list of {cls}`AppConfigTreeRow` widgets, built from the
expanded nodes. Arrow keys move and expand, typing letters searches node
labels, Enter or a double-click opens the selected node in the detail panel
(`_showDetail`).

**Which children and values are allowed** is decided in the frontend code,
not read from the backend:

- The tree shape is fixed in `AppConfigNode.fromJson`: it decides which
  collections a node shows (for example `tableColumns` only for an
  `ENTITY_LIST` {cls}`ViewNode` or a `GRID` element, `children` only for a
  `GROUP` {cls}`ViewNode` or an `AND_GROUP`/`OR_GROUP` filter).
- The values of the enum dropdowns are constant lists at the top of
  `app_config_detail_panel.dart` (`_kTypeValues`, `_kEntityValues`,
  `_kViewNodeTypes`, `_kFilterOperators`, …). They mirror the Java enums
  such as {cls}`DataFormElementType`.
- Reference dropdowns (entity provider, entity renderer, data form,
  expression) list the codes found in the loaded tree.

The backend also offers the queries `appConfigTypes` (all rows of
`app_config_type`) and `appConfigTypeEnumValues(typeCode)` (the constants of
the enum class of an enum type), but the editor does not use them.

### 2. The detail panel

{cls}`AppConfigDetailPanel` is created anew for every opened node (it is keyed by
the node's tree key), so `initState` sets up all fields from the node.
What it shows depends on the node:

- **Collection node:** an add form (`_buildAddForm`, button {ui}`Add`) for a
  new child of `childTypeCode`, with the fields that type needs.
- **Instance node:** an edit form (`_buildEditForm`) with {ui}`Code`, the
  type-specific fields, and the buttons {ui}`Save`, {ui}`Copy` and
  {ui}`Delete` (the root node has only {ui}`Save`).

If the user selects another tree row without opening it, the panel is shown
greyed out (`stale`) until the new node is opened.

### 3. Completion for attribute paths

Some fields hold a path through the entity model: an element's
{attribute}`dataBinding <DataFormElement>` (label {ui}`Data Binding`), a
table column's {attribute}`key <TableColumn>`, a filter's
{attribute}`field <FilterNode>`, a sort field's
{attribute}`field <SortField>`. To offer completions, `_findParentEntityType`
walks the loaded tree to the entity type that applies: the form's
{attribute}`entity <DataForm>` for an element, or the
{attribute}`entityType <EntityProvider>` of the referenced entity provider
for table columns, filters and sort fields.

`fetchBindingProposals` sends the query `bindingProposals(entityType,
prefix)`. `EntityQueryController.bindingProposals` calls
`DataBindingService.getProposals`. That service resolves the entity class
from {cls}`DataFormEntityType`, follows the `prefix` path (for example
{attribute}`producer <Camera>`) through the JPA metamodel and lists the attributes of the class
it arrives at, except `id`:

- plain attributes (`leaf: true`) with a suggested element type, such as
  `INPUT_NUMBER` for a number or `DATE_PICKER__YEAR_MONTH` for a `YearMonth`;
- many-to-one relations (`leaf: false`) with the suggestion `ENTITY_SELECT`
  and the related entity type.

In the panel the list appears below the text field and is filtered by what
the user types. Choosing a relation (`_acceptCompletion`) also switches the
element type to `ENTITY_SELECT`. For the camera form's element
{cfg}`cameraProducer <DataFormElement>`, picking
{attribute}`producer <Camera>` gives exactly the configuration shown in the
table above. The {ui}`Browse attributes` button opens a dialog
({cls}`_BindingPickerDialog`) that can step into relations and builds a
dotted path such as {attribute}`producer.name <Camera>`.

### 4. Saving

{ui}`Save` calls `_onSave`. It compares every field with the value the node was
loaded with; if nothing changed, nothing is sent. Otherwise the request
depends on the node type:

- {cls}`DataFormElement`: one mutation `updateDataFormElementFull` with the
  changed values (code, type, data binding, entity provider and renderer
  references). A changed visibility expression is sent afterwards with
  separate node mutations.
- {cls}`DataForm`, {cls}`EntityProvider`, {cls}`EntityRenderer`: the mutations
  `updateDataForm`, `updateEntityProvider`, `updateEntityRenderer`.
- {cls}`ViewNode`, {cls}`TableColumn`, {cls}`FilterNode`, {cls}`SortField`,
  {cls}`Expression`: one
  fine-grained mutation per changed field: `updateAppConfigNode` if the
  field's child row is known, otherwise `addAppConfigNode` (see
  "Good to know").
- Other nodes: `updateAppConfigNode` with the new code.

{ui}`Add` sends `addAppConfigNode` (or `addDataFormElement` for a new element),
often followed by more `addAppConfigNode` calls for the new node's fields.
{ui}`Copy` asks for a new code and sends `copyAppConfigNode`; {ui}`Delete` asks for
confirmation and sends `deleteAppConfigNode`.

### 5. On the backend: store the rows

All these mutations are in {cls}`AppConfigMutationController`. The coarse ones
(`updateDataFormElementFull`, `updateDataForm`, …) handle each changed field
with `upsertChild`: look for a child row of the field's type under the node;
if there is one, update it, otherwise add one. The actual writes are done by
{cls}`AppConfigMutationService`, each method in its own transaction:

| Method | What it does in `app_config_object` |
|---|---|
| `addNode` | inserts a row with the given type, code, enum value and parent |
| `updateNode` | changes `code` and/or `enum_value`; renaming a {cls}`DataFormElement` also renames `ReloadOnChangeOf` entries that point to it in sibling elements |
| `copyNode` | copies the row and all rows below it under the same parent; the copy gets the new code |
| `deleteNode` | deletes the row and all rows below it |

### 6. On the backend: rebuild the configuration

After writing, every mutation calls `AppConfigStore.reload()` (in most cases
through `reloadAndReturn`). `reload` asks `AppConfigTreeBuilder.buildTree`
to read **all** rows of `app_config_object` and build the Java model
({cls}`AppConfig` with its {cls}`DataForm`, {cls}`EntityProvider`,
{cls}`EntityRenderer`, {cls}`ViewNode` and {cls}`Expression` objects). While building, it also checks that every
`ReloadOnChangeOf` entry names an existing sibling element. The new
{cls}`AppConfig` replaces the old one in the store's single field; requests that
are already running keep the object they started with.

The mutation returns the new {cls}`AppConfig`, selected with the same
`AppConfigFields` fragment as the initial query.

### 7. Back in the browser

{cls}`AppConfigService` parses the answer with `AppConfigNode.fromJson`. The
panel's `_run` hands the new tree to `onTreeChanged`; {cls}`AppConfigEditorView`
replaces its tree, clears the selection and closes the detail panel. Errors
from the backend are shown in red in the panel.

### 8. How the rest of the application sees the change

The backend services that serve the product UI (for example
{cls}`ViewDataService` for list views, see {doc}`list-view`) read the
configuration from {cls}`AppConfigStore` on every request, so the next request
already uses the change; no restart is needed. In the frontend, {cls}`AppView`
(the {ui}`App` tab) loads the view tree when it is created and loads the
configuration again whenever it opens a form editor; a change to the view
tree shows up once the {ui}`App` tab is built again, for example after
switching tabs.

## Good to know

- **The editor knows the configuration model from its own code.** Allowed
  children, enum values and which fields a node has are hard-coded in
  `app_config_node.dart` and `app_config_detail_panel.dart`. A new config
  type, field or enum value in the backend needs a matching change in the
  editor. The backend queries `appConfigTypes` and
  `appConfigTypeEnumValues` exist but are not used by the frontend.
- **The backend does not check the structure.** `addNode` accepts any type
  code under any parent. The tree builder simply ignores children it does
  not expect for a parent type.
- **Fine-grained saves can create duplicate rows.** The GraphQL schema hides
  all fields ending in `NodeId` ({cls}`JavaSchemaGenerator`), and the
  `AppConfigFields` fragment does not ask for them either. So the editor
  never knows the id of a field's child row, and for {cls}`ViewNode`,
  {cls}`TableColumn`, {cls}`FilterNode`, {cls}`SortField` and
  {cls}`Expression` fields it always takes the
  `addAppConfigNode` path: each save of a changed field inserts another
  child row. The tree builder reads the rows in turn, so in practice the
  newest row wins. The real configuration already contains such a case: the
  table column {cfg}`col_segment <TableColumn>` of the view
  {cfg}`cameras <ViewNode>` has two `TableColumnRestrictByVisibleRows` rows
  (`false` and `true`). The coarse mutations
  (`updateDataFormElementFull`, …) do not have this problem, because
  `upsertChild` looks up the existing row on the backend.
- **Grid table columns are saved with the wrong child types.**
  `AppConfigNode.fromJson` gives the columns of a `GRID` element the
  `typeCode` `TableColumn` instead of `GridTableColumn`
  (`lib/models/app_config_node.dart`, line 187). Saving such a column
  therefore adds `TableColumnKey`/`TableColumnHeader`/… rows, which the tree
  builder does not read for grid columns (it expects `GridTableColumnKey`
  and so on). The edit is stored but has no effect.
- **Fields cannot be cleared for DataFormElements.** If the data binding or
  an entity reference is emptied, the editor sends nothing for that field,
  so the old value stays.
- **Some element fields are not editable.**
  {attribute}`mandatory <DataFormElement>` and
  {attribute}`reloadOnChangeOf <DataFormElement>` are loaded and used by the product forms, but the detail
  panel has no input for them.
- **A failed rebuild leaves the database and memory out of step.** The
  database write is committed before `reload` runs. If `buildTree` then
  fails, for example because an element was deleted that a sibling's
  `ReloadOnChangeOf` still names, the mutation returns an error, the store
  keeps the old configuration, and the database already holds the new
  state. The same check would then also fail when the backend starts.
  A coarse mutation with several changed fields uses one transaction per
  field, so an error in the middle leaves the earlier fields saved.
- **Entity types are camera-specific.** The editor's entity dropdown
  (`_kEntityValues`) lists the camera entities, and binding proposals work
  only for entities in the enum {cls}`DataFormEntityType`. See
  {doc}`../framework-vs-app`.
- **The backend URL is set at build time.** {cls}`AppConfigService` talks to
  `backendUrl` from `lib/backend_url.dart` (default `http://localhost:8080`,
  changed with `--dart-define=BACKEND_URL=...`).

## Where to look in the code

| What | Where |
|---|---|
| How the editor is reached | `cyrodracs_frontend/lib/home_page.dart`, `lib/admin/admin_tab.dart` |
| Tree, keyboard, search | `lib/app_config_editor/app_config_editor_view.dart`, `app_config_tree_row.dart` |
| Tree model, tree shape | `lib/models/app_config_node.dart` (`AppConfigNode.fromJson`) |
| Add / edit forms, enum lists, completion, save logic | `lib/app_config_editor/app_config_detail_panel.dart` (`_buildEditForm`, `_onSave`, `_onAdd`, `_fetchCompletions`) |
| GraphQL calls | `lib/app_config_editor/app_config_service.dart` |
| Mutations, `upsertChild`, reload | {cls}`AppConfigMutationController` |
| Row inserts, updates, copies, deletes | {cls}`AppConfigMutationService` |
| Binding proposals | `EntityQueryController.bindingProposals`, `DataBindingService.getProposals` |
| Rows → in-memory configuration | `AppConfigTreeBuilder.buildTree`, {cls}`AppConfigStore` |
| Type queries (unused by the editor) | `AppConfigQueryController.appConfigTypes`, `appConfigTypeEnumValues` |
