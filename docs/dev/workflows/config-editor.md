---
examples: demo          # {cfg} names come from the demo's configuration
covers:
  cyrodracs:
    - framework/src/main/java/sciens/cyrodracs/graphql/GraphQlSourceConfig.java
    - framework/src/main/java/sciens/cyrodracs/graphql/controller/AppConfigMutationController.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/AppConfigChangeService.java
    - framework/src/main/java/sciens/cyrodracs/graphql/controller/AppConfigQueryController.java
    - framework/src/main/java/sciens/cyrodracs/graphql/controller/EntityQueryController.java
    - framework/src/main/java/sciens/cyrodracs/graphql/GraphQLSchemaConfig.java
    - framework/src/main/java/sciens/cyrodracs/graphql/JavaSchemaGenerator.java
    - framework/src/main/java/sciens/cyrodracs/graphql/ConfigChangeExceptionResolver.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/AppConfigMutationService.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/DataBindingService.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/AppConfigTreeBuilder.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/AppConfigStore.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/ConfigIntegrityChecker.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/web/ChildValue.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/EntityTypeRegistry.java
  cyrodracs_frontend:
    - lib/home_page.dart
    - lib/admin/admin_tab.dart
    - lib/admin/config_issues_view.dart
    - lib/gallery/widget_gallery.dart
    - lib/app_config_editor/app_config_editor_view.dart
    - lib/app_config_editor/app_config_tree_row.dart
    - lib/app_config_editor/app_config_detail_panel.dart
    - lib/app_config_editor/app_config_service.dart
    - lib/app_config_editor/config_node_data_source.dart
    - lib/core/config_forms.dart
    - lib/widgets/fields/completion_text_field.dart
    - lib/core/models/app_config_node.dart
    - lib/core/models/flat_tree.dart
    - lib/app/app_view.dart
verified:
  cyrodracs: 5350db1
  cyrodracs_frontend: fee6982
---

# The AppConfig editor

The **AppConfig editor** ({cls}`AppConfigEditorView`) is the built-in editor
for the configuration tree (the {cls}`AppConfig`: forms, entity providers,
renderers, views, expressions; see {doc}`/intro/glossary`). It is part of the
Flutter frontend. This page shows how it displays the tree, how an edit
travels to the database, and how the backend makes the change visible to the
rest of the application.

*The idea behind it, without code:* {doc}`/concepts/configuration`.

**Where to find it.** The frontend has two top-level tabs ({cls}`HomePage`
in `lib/home_page.dart`): {ui}`App` and {ui}`Admin`. The {ui}`Admin` tab
({cls}`AdminTab`) has three sub-tabs; the first one, {ui}`Config editor`, is
{cls}`AppConfigEditorView`. The second, {ui}`Config issues`
({cls}`ConfigIssuesView`), lists the problems the backend found in the
stored configuration (step 6). The third, {ui}`Widgets`
({cls}`WidgetGallery`), shows every field widget of the library and the
display widgets in every tone on sample values, without a backend.

**How the configuration is stored.** The backend keeps the configuration as
rows in the table `app_config_object` (`id`, `code`, `enum_value`,
`parent_object_id`, `type_id`); the type of each row comes from
`app_config_type`. A field value of a node is a **child row**: a text value
is in the child's `code`, an enum value in its `enum_value`. For example, the
element {cfg}`employer <DataFormElement>` of the demo's form
{cfg}`employmentForm <DataForm>` (row 896) has these children:

| id | code | enum_value | type |
|---|---|---|---|
| 897 | `ENTITY_SELECT` | `ENTITY_SELECT` | `DataFormElementType` |
| 898 | {attribute}`employer <Employment>` | | `DataBinding` |
| 899 | {cfg}`organisations <EntityProvider>` | | `EntityProviderRef` |
| 900 | {cfg}`contactName <EntityRenderer>` | | `EntityRendererRef` |
| 901 | `true` | | `Mandatory` |
| 902 | `true` | | `Editable` |

Editing a field therefore means updating, inserting or deleting one child
row.

## In short

1. The editor loads the whole configuration with the GraphQL query
   `appConfig` and turns it into a tree of {cls}`AppConfigNode` objects.
2. The user double-clicks a node; a detail panel on the right shows its
   fields. For fields that hold an attribute path (data binding, column key,
   filter field, sort field), the panel asks the backend which attributes the
   entity has and offers them as completions.
3. On {ui}`Save`, the panel finds out which fields changed and sends them in
   one GraphQL mutation, `setAppConfigChildValues`.
4. The backend writes the change to `app_config_object` and rebuilds the
   configuration from all rows in the same transaction. A change that
   would add a configuration problem is rolled back and reported; otherwise
   the new configuration goes live after the commit and is returned.
5. The editor redraws the tree from that answer. All later requests from the
   product UI are served from the rebuilt configuration.

## Sequence diagram

The diagram follows a typical edit: the user changes the {ui}`Data Binding` of
a {cls}`DataFormElement`, picks a relation from the completion list and saves.
Every kind of node is saved the same way.

```{uml} ../../diagrams/workflow-config-editor.puml
:caption: Editing a DataForm element in the AppConfig editor — click to enlarge
:alt: Sequence diagram from the double-click on a tree node through the binding completion query and the setAppConfigChildValues mutation to the stored rows, the rebuild and check of the in-memory configuration and the redrawn tree
```

## Step by step

### 1. Loading and showing the tree

When `AppConfigEditorView` is created it calls `AppConfigService.fetchTree`,
which sends the query `appConfig` with the fragment `AppConfigFields`. The
backend answers from memory: `AppConfigQueryController.appConfig` returns
`AppConfigStore.getAppConfig()`. The reload button in the tree header calls
`fetchTree` again.

`AppConfigNode.fromJson` (`lib/core/models/app_config_node.dart`) turns the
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
  `GROUP` {cls}`ViewNode` or an `AND_GROUP`/`OR_GROUP` filter). Views and
  filter nodes of any depth reach it: GraphQL has no recursive fragments,
  so the fragment `AppConfigFields` in `app_config_service.dart` asks for
  the flat lists `viewNodes` and `filterNodes` (each node with its
  `parentId`), and `nestByParent` (`lib/core/models/flat_tree.dart`) builds the
  trees from them before `fromJson` reads them (the demo's test
  configuration has a list on level six, `tLevel5`, and a filter six
  groups deep, `tDeepFilter`).
- The values of the enum dropdowns are constant lists at the top of
  `app_config_detail_panel.dart` (`_kTypeValues`, `_kViewNodeTypes`,
  `_kFilterOperators`, …). They mirror the Java enums such as
  {cls}`DataFormElementType`.
- The one exception is the dropdown {ui}`Entity` (`_entityDropdown`, on a
  data form, an entity provider and an entity renderer, and in the add form
  of the provider and renderer collections). Its names are the
  application's entity types, which the backend's {cls}`EntityTypeRegistry`
  finds in the model package; the editor asks for them with the query
  `entityTypeNames` (`AppConfigService.fetchEntityTypeNames`) and gets them
  in alphabetical order. The answer is kept for the rest of the app run,
  so the query runs once. Until it arrives the dropdown is disabled and
  says {ui}`loading…`; if it fails, the dropdown stays disabled, shows the
  stored value and the message {ui}`Entity types not loaded: …`. A stored
  name that the backend does not list is still shown and offered, so it
  is never silently replaced by {ui}`(none)`.
- Reference dropdowns (entity provider, entity renderer, data form,
  expression) list the codes found in the loaded tree. The provider dropdown
  of an `ENTITY_LIST` view leaves out providers that filter by an expression
  (`AppConfigNode.usesExpressionFilter`), because list views ignore
  expression filters.

The backend also offers the queries `appConfigTypes` (all rows of
`app_config_type`) and `appConfigTypeEnumValues(typeCode)` (the constants of
the enum class of an enum type; an empty list for the entity type fields,
whose Java type is `String`), but the editor does not use them.

### 2. The detail panel

{cls}`AppConfigDetailPanel` is created anew for every opened node (it is keyed by
the node's tree key), so `initState` sets up all fields from the node.
What it shows depends on the node:

- **Collection node:** an add form (`_buildAddForm`, button {ui}`Add`) for a
  new child of `childTypeCode`, with the fields that type needs. The title
  names that type ({ui}`Add Expression`, {ui}`Add ContextBinding`, …).
- **Value node without id:** some values are shown as tree entries of
  their own although they have no row id in the answer (the target and
  source of a context binding). The panel shows them read-only.
- **Instance node:** an edit form (`_buildEditForm`) with {ui}`Code`, the
  type-specific fields, and the buttons {ui}`Save`, {ui}`Copy` and
  {ui}`Delete` (the root node has only {ui}`Save`).
- **Sort field** ({cls}`SortField`): the same fields and buttons, but the
  form is not built by hand. It is a **form from code**, described below.

**A form from code: the sort field.** For a node type listed in
`ConfigForms` (`lib/core/config_forms.dart`; so far only
`SortField`), the panel draws the form with the form renderer
({cls}`FormRendererView`, the one that draws app forms) instead of
`_buildEditForm`. The form is a description written in Dart,
`ConfigForms.sortField`, with the code `cyConfig_sortField` and three
elements: {ui}`Code` (a text field), {ui}`Field (dot-path)` (a text with
completions, {cls}`CompletionTextField`) and {ui}`Direction` (a select
without {ui}`(none)`). Nothing of it is stored, so it works even when
the configuration is broken. The renderer gets its data from a
{cls}`ConfigNodeDataSource` (`lib/app_config_editor/config_node_data_source.dart`):

- *Values:* it finds the node by its id in the editor's current tree;
  {cls}`SortFieldMapping` turns the node into the form's values (a
  direction that is not stored shows `ASC`).
- *Lists and notes:* when the form opens, it sends three queries at
  once: `providerList` for the direction's choices (the framework's
  built-in list `cy:enumValues:SortDirection`), `bindingProposals` for
  the completions of the provider's entity (step 3) and `configIssues`.
  The problems the checker reported for this node (step 6) are shown
  under {ui}`Field (dot-path)`; they do not block {ui}`Save`. A list
  that could not be loaded is shown as such ("Options could not be
  loaded, try again").
- *Check and save:* an empty code gives "Code must not be empty." under
  the field and nothing is sent. Otherwise {ui}`Save` sends the same
  single `setAppConfigChildValues` as every other node (step 4), with
  the changed fields only (`SortFieldField`, `SortDirection`), and hands
  the new tree to the editor.

The panel shows the renderer in its panel layout (`FormLayout.panel`):
the node type above, dense fields, {ui}`Save` with {ui}`Copy` and
{ui}`Delete` beside it, an error in red above the buttons, nothing after
a save. Each field keeps a line for its message below it, so the fields
stand a little further apart than in the hand-built forms. The form's
test IDs follow the app forms' scheme (`field.cyConfig_sortField.direction`,
`form.cyConfig_sortField.save`), and its "checking" marker lets the
browser tests drive it with the same test kit classes as an app form.
The form controllers live in {cls}`ConfigFormControllers`, owned by the
editor: one per node id, kept while the tree is reloaded.

A {cls}`DataFormElement` has, among its fields, the checkbox {ui}`Editable`
and the dropdown {ui}`Editability Expression (Boolean)`
(`_editabilityFields`). While an expression is chosen, it decides per
record and the checkbox is disabled. If the data binding is a dotted path
and the element is editable (by checkbox or expression), an orange warning
says that an edit changes the related record. The add form for a new
element shows the same {ui}`Editable` checkbox, unchecked by default. For a
`GRID` the checkbox text says what it means there: users may add, edit and
delete rows; unchecked, the table is read-only (`_gridEditableText`).
Next to {ui}`Visibility Expression (Boolean)` stands
{ui}`Validity Expression (Boolean)` (`_validityExpressionRefDropdown`): the
element's validity rule, saved as `ValidityRule/ValidityExpressionRef`;
{ui}`(none — not checked)` removes it.
The visibility, editability and validity dropdowns offer only expressions of base
class `BOOLEAN_VALUE` (`_expressionCodes(baseClass: …)`).

A display element (type `ALERT`, `BADGE`, `CHIP`, `CARD` or
`STATUS_DOT`, all in the type list) shows the dropdown {ui}`Tone`
(`_toneDropdown`, test ID `configEditor.tone`): {ui}`(none)` or one of the
`DisplayTone` values, saved as `DisplayTone` (code `<element>_tone`,
removed for {ui}`(none)`); other types do not show it.

A `GRID` element shows the dropdowns {ui}`Entity Provider`,
{ui}`Data Form` (the form a row opens in, saved as `GridDataFormRef`),
the checkbox {ui}`Allow add` (saved as `GridAllowAdd`, `false` when
unchecked) and {ui}`Parent reference` (`_parentReferenceDropdown`). The
same {ui}`Data Form` dropdown and {ui}`Allow add` checkbox serve list
views; `_onSave` sends them as `ViewNodeDataFormRef`/`ViewNodeAllowAdd`
for a view and as the `Grid…` kinds for a `GRID`. The parent reference
offers the references of the rows' entity type (the provider's, else
the row form's) that point to the form's entity type (`_loadParentReferenceOptions`, from the binding
proposals); it is saved as `ParentReference`. Under a `GRID` element the
tree shows the collections {ui}`tableColumns` and {ui}`contextBindings`
(collection nodes built in `AppConfigNode.fromJson`), so columns and
context bindings can be created with {ui}`Add`. A {cls}`ContextBinding`
node has {ui}`Target element` (the elements of the grid's
{ui}`Data Form`) and {ui}`Source`. No source is proposed: `ENTITY` no
longer sets anything (the parent reference links new rows), and a stored
`ENTITY` is only shown. It saves through `setAppConfigChildValues` like
every other node (`ContextBindingTarget`, `ContextBindingSource`).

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
from {cls}`EntityTypeRegistry` (an unknown name is answered with a
`BAD_REQUEST` error naming it), follows the `prefix` path (for example
{attribute}`employer <Employment>`) through the JPA metamodel and lists the attributes of the class
it arrives at, except `id`:

- plain attributes (`leaf: true`) with a suggested element type, such as
  `INPUT_NUMBER` for a number or `DATE_PICKER__YEAR_MONTH` for a `YearMonth`;
- many-to-one relations (`leaf: false`) with the suggestion `ENTITY_SELECT`
  and the related entity type.

In the panel the list appears below the text field and is filtered by what
the user types. Choosing a relation (`_acceptCompletion`) also switches the
element type to `ENTITY_SELECT`. For the employment form's element
{cfg}`employer <DataFormElement>`, picking
{attribute}`employer <Employment>` gives the type and binding shown in the
table above. The {ui}`Browse attributes` button opens a dialog
({cls}`_BindingPickerDialog`) that can step into relations and builds a
dotted path such as {attribute}`employer.website <Employment>` (the
binding of the locked field {cfg}`employerWebsite <DataFormElement>`).

### 4. Saving

{ui}`Save` calls `_onSave`. It compares every field with the value the node
was loaded with; if nothing changed, nothing is sent. Otherwise it sends one
mutation for the node, `setAppConfigChildValues` (`AppConfigService.setChildValues`),
with the new code if it changed and one entry per changed field: the field's
child type and its new value. An emptied field is sent with no value, which
deletes the child row. The visibility rule of an element is a child of a
child; its entry names the path `VisibilityRule/VisibilityExpressionRef`
(the editability rule likewise `EditabilityRule/EditabilityExpressionRef`,
the validity rule `ValidityRule/ValidityExpressionRef`).
{ui}`Editable` is always stored, as `true` or `false`.
For an `ENTITY_LIST` or `STATIC_PAGE` view, the type is required.

{ui}`Add` sends `addAppConfigNode` (or `addDataFormElement` for a new element,
with its type and the {ui}`Editable` checkbox),
often followed by more `addAppConfigNode` calls for the new node's fields.
{ui}`Copy` asks for a new code and sends `copyAppConfigNode`; {ui}`Delete` asks for
confirmation and sends `deleteAppConfigNode`.

### 5. On the backend: store the rows

All mutations are in {cls}`AppConfigMutationController`. The writes are done
by {cls}`AppConfigMutationService`:

| Method | What it does in `app_config_object` |
|---|---|
| `addNode` | inserts a row with the given type, code, enum value and parent; refuses a type that does not belong under the parent's type; a new {cls}`DataFormElement` gets a child `Editable` = `false` |
| `updateNode` | changes `code` and/or `enum_value`; refuses an empty code for an element; renaming a {cls}`DataFormElement` also renames `ReloadOnChangeOf` entries that point to it in sibling elements |
| `setChildValues` | for each {cls}`ChildValue`: updates the node's child row of that type, inserts one if there is none, or deletes it for an empty value; if there are several rows of that type, keeps the newest and deletes the others. A path `A/B` creates the step `A` when needed and deletes it when it becomes empty |
| `copyNode` | copies the row and all rows below it under the same parent; the copy gets the new code |
| `deleteNode` | deletes the row and all rows below it |

`setChildValues` refuses list-valued types (such as `ReloadOnChangeOf`):
they have no single row to update. `addNode`, `updateNode` and
`setChildValues` refuse a value of the types `DataFormEntityType`,
`EntityProviderEntityType` and `EntityRendererEntityType` that is not an
entity type name of {cls}`EntityTypeRegistry` before anything is written
(`UnknownEntityTypeException`). The coarse mutations
(`updateDataFormElementFull`, `updateDataForm`, …) still exist for other
clients; their `upsertChild` goes through `setChildValues` as well.

### 6. On the backend: check and rebuild the configuration

Every mutation runs as one change through `AppConfigChangeService.apply`,
in a single transaction:

1. The rows are written (step 5).
2. `AppConfigTreeBuilder.build` reads **all** rows of `app_config_object`,
   in id order, and builds the Java model ({cls}`AppConfig` with its
   {cls}`DataForm`, {cls}`EntityProvider`, {cls}`EntityRenderer`,
   {cls}`ViewNode` and {cls}`Expression` objects). It never fails on bad
   data: an unknown enum value, an entity type name the registry does not
   know (`UNKNOWN_ENTITY_TYPE`), a row without type, two elements with the
   same code (view codes: in the whole tree) or a `ReloadOnChangeOf` entry
   naming no sibling element is skipped and reported as a
   {cls}`ConfigIssue`.
3. If the build reports a problem that was not there before the change,
   the change is rejected: the transaction is rolled back and the client
   gets a `BAD_REQUEST` error listing the problems
   ({cls}`ConfigChangeExceptionResolver`). Problems that already existed
   never block a change. If the node mutations (`addAppConfigNode`,
   `setAppConfigChildValues`, …) refuse a request themselves, for example
   a wrong parent type, that is reported as `BAD_REQUEST` too; this holds
   for every mutation that refuses its input with an
   `IllegalArgumentException`. An unknown entity type name is a
   `BAD_REQUEST` in queries too (`bindingProposals`). {cls}`GraphQlSourceConfig` wires the
   exception resolvers into GraphQL; any other error reaches the client as
   `INTERNAL_ERROR` with the exception's message.
4. {cls}`ConfigIntegrityChecker` then looks for problems that do not stop
   the build, and only warns about them: a single-value field stored more
   than once, rows whose parent is missing or of the wrong type,
   references to elements that do not exist, data bindings, column keys,
   filter and sort fields that name no attribute of the entity, views
   without a type, and list views on providers with expression filters.
   A form in which no element is editable gets a hint, and so does a
   context binding without target or source. A grid with neither an
   entity provider nor a {attribute}`dataFormRef <DataFormElement>`
   shows nothing (`GRID_WITHOUT_ROWS`), and a grid whose provider and row
   form name different entity types is a warning
   (`GRID_FORM_TYPE_MISMATCH`). A unique rule of an entity whose columns
   no attribute maps is a warning (`UNIQUE_RULE_UNMAPPED`): the save check
   cannot check it, and a duplicate gets the database's own error. A context binding with source `ENTITY` is a warning
   (`CONTEXT_BINDING_ENTITY_UNUSED`): it no longer sets anything. A grid's
   {attribute}`parentReference <DataFormElement>` is checked too: a path
   that does not exist (`UNKNOWN_ATTRIBUTE`), one that does not lead to one
   record of the form's entity type (`PARENT_REFERENCE_WRONG_TYPE`), a
   dotted path on a grid that shows {ui}`+`
   (`PARENT_REFERENCE_DOTTED_WITH_ADD`), and, as a hint, a context binding
   that fills the same field (`PARENT_REFERENCE_ALSO_BOUND`). A reference
   field with more than 50 candidates becomes a search field; if its
   entity renderer has no search fields, typing cannot narrow it, which is
   a hint (`SEARCH_WITHOUT_SEARCH_FIELDS`). A visibility, editability or validity rule naming an expression that is
   not `BOOLEAN_VALUE` is a warning (`WRONG_EXPRESSION_KIND`), one naming
   an expression that does not exist too (`DANGLING_REFERENCE`); a
   validity rule without any expression is a warning
   (`INCOMPLETE_VALIDITY_RULE`). An entity provider or renderer whose
   code starts with `cy:`, the prefix of the framework's built-in lists,
   is a warning (`RESERVED_PREFIX`): the list query `providerList` answers
   such a name with a built-in list, never with the application's
   provider. So is a form whose code starts with `cyConfig_`, the prefix
   of the editor's forms from code (`CODED_FORM_PREFIX`). A data
   binding that names no attribute is also marked on the element
   (`bindingProblem`): the form shows it as broken and never writes it.
   A resolved binding of a `SELECT` or `RADIO_GROUP` that ends in an enum
   gives the element its `options` (the enum's constants).
   These warnings never block a change.
5. Only after the commit, `AppConfigStore.swap` makes the new
   {cls}`AppConfig` the live one and gives it a new
   {attribute}`version <AppConfig>` (`<start id>:<counter>`), and the
   expression cache is cleared (`InjectableExecutor.invalidateCache`).
   Requests that are already running keep the
   object they started with.

So the database and the live configuration never diverge, and the editor
cannot save a configuration the backend cannot load. The query
`configIssues` returns the build problems and the checker's warnings of the
live configuration; the {ui}`Config issues` tab shows them, and the backend
logs them at startup. Deleting a form
element also deletes the `ReloadOnChangeOf` entries of its siblings that
name it, just as renaming renames them.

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
(the {ui}`App` tab) loads the view tree again each time the tab is
selected, and the configuration again whenever it opens a form editor
(through the form's data source, `EntityFormDataSource.loadForms`), so a change to the view tree
shows up when the user returns to the {ui}`App` tab. Open forms then show
a notice that the configuration changed, with {ui}`Reload form`.

## Good to know

- **The editor knows the configuration model from its own code.** Allowed
  children, enum values and which fields a node has are hard-coded in
  `app_config_node.dart` and `app_config_detail_panel.dart` (for the
  sort field: `config_forms.dart` and `config_node_data_source.dart`). A new config
  type, field or enum value in the backend needs a matching change in the
  editor. Only the entity type names come from the backend (query
  `entityTypeNames`). The backend queries `appConfigTypes` and
  `appConfigTypeEnumValues` exist but are not used by the frontend;
  `appConfigTypeEnumValues` answers an empty list for the entity type
  fields, whose Java type is `String`.
- **Some fields are still missing in the editor.** It has no input for
  {attribute}`reloadOnChangeOf <DataFormElement>` and none for a renderer's search and sort fields or a
  filter's expression and value list.
- **The backend URL is set at build time.** {cls}`AppConfigService` talks to
  `backendUrl` from `lib/backend_url.dart` (default `http://localhost:8080`,
  changed with `--dart-define=BACKEND_URL=...`).

## Where to look in the code

| What | Where |
|---|---|
| How the editor is reached | `cyrodracs_frontend/lib/home_page.dart`, `lib/admin/admin_tab.dart` |
| Tree, keyboard, search | `lib/app_config_editor/app_config_editor_view.dart`, `app_config_tree_row.dart` |
| Tree model, tree shape | `lib/core/models/app_config_node.dart` (`AppConfigNode.fromJson`), `lib/core/models/flat_tree.dart` (`nestByParent`) |
| Add / edit forms, enum lists, completion, save logic | `lib/app_config_editor/app_config_detail_panel.dart` (`_buildEditForm`, `_onSave`, `_onAdd`, `_fetchCompletions`) |
| The sort field's form from code, its data source, its controllers | `lib/core/config_forms.dart` (`ConfigForms`), `lib/app_config_editor/config_node_data_source.dart` (`ConfigNodeDataSource`, `SortFieldMapping`, `ConfigFormControllers`), `_buildCodedForm` in the panel |
| GraphQL calls | `lib/app_config_editor/app_config_service.dart` |
| Mutations | {cls}`AppConfigMutationController` |
| Row inserts, updates, `setChildValues`, copies, deletes, parent check | {cls}`AppConfigMutationService` |
| Integrity warnings, the Config issues tab | {cls}`ConfigIntegrityChecker`, `lib/admin/config_issues_view.dart` |
| Binding proposals | `EntityQueryController.bindingProposals`, `DataBindingService.getProposals` |
| One change: write, build, check, swap | `AppConfigChangeService.apply`, {cls}`ConfigChangeExceptionResolver` |
| Rows → in-memory configuration | `AppConfigTreeBuilder.build`, {cls}`AppConfigStore` (`swap`, `getIssues`, `getVersion`) |
| Entity type names for the dropdown {ui}`Entity` | `AppConfigQueryController.entityTypeNames`, {cls}`EntityTypeRegistry`, `AppConfigService.fetchEntityTypeNames` |
| Type queries (unused by the editor) | `AppConfigQueryController.appConfigTypes`, `appConfigTypeEnumValues` |
