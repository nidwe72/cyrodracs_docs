---
covers:
  cyrodracs:
    - framework/src/main/java/sciens/cyrodracs/graphql/controller/ViewQueryController.java
    - framework/src/main/java/sciens/cyrodracs/graphql/controller/ColumnFilterController.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/ViewDataService.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/FilterExecutor.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/ColumnRenderer.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/ColumnFilterMetadataService.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/UserFilterInputs.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/AppConfigStore.java
  cyrodracs_frontend:
    - lib/app/app_view.dart
    - lib/widgets/grid/trina_grid_adapter.dart
verified:
  cyrodracs: a21191c
  cyrodracs_frontend: e326686
---

# Rendering a list view

A **list view** is a table of entities, for example all cameras. In the
configuration it is a **view node** ({cls}`ViewNode`) of type `ENTITY_LIST`.
This page follows one list view from the click in the browser to the filled
table.

*The idea behind it, without code:* {doc}`/concepts/showing-data`.

**Before this starts**, the frontend has already loaded the configuration and
shows the view tree on the left (see {doc}`app-start`). Every entry in that
tree is a {cls}`ViewNode`; a view without a type is left out of the tree,
together with its children.

## In short

1. The user double-clicks a list view in the tree.
2. The frontend sends **two GraphQL requests at the same time**: one asks
   which filter input fits each column, the other asks for the first page of
   data.
3. The backend looks up the view in the configuration (held in memory), finds
   its **entity provider** ({cls}`EntityProvider`: which entity class, which
   filter, which sort order) and runs two database queries: a count and one
   page of rows.
4. For each row and column, the backend turns the value into display text.
   A related entity (such as a camera's producer) is rendered with a text
   template from the configuration.
5. The frontend turns the rows into a table and shows it.

## Sequence diagram

```{uml} ../../diagrams/workflow-list-view.puml
:caption: Rendering a list view — click to enlarge
:alt: Sequence diagram from the double-click in the view tree through the two GraphQL requests, the filtered database query and column rendering back to the table
```

## Step by step

### 1. The click

Each tree entry is a {cls}`_TreeNode` widget in {cls}`AppView`
(`lib/app/app_view.dart`). A double-click calls `_onNodeActivated`. If a
form with unsaved changes is open, it first asks whether to discard them
(`_showUnsavedChangesDialog`); opening another entry closes the open forms.
For a list view it then resets the sort order and all column filters, because
they belong to the previous table, and then starts both requests without
waiting for either.

### 2. Request 1: which filter fits which column

`_fetchColumnMeta` sends the GraphQL query `columnFilterMetadata` with the
view's code. On the backend, {cls}`ColumnFilterController` hands it to
`ColumnFilterMetadataService.getMetadata`. That service follows each
column's path through the entity model, for example
{attribute}`cameraLensMount.producer <CameraLensMount2CameraProducer>`, to
the final attribute, and maps its type to a filter type (text, number, date,
year-month, enum, related entity, …). The frontend uses the answer to put
the right input field under each column header. How the filters then work is
described in {doc}`column-filters`.

### 3. Request 2: one page of data

`_fetchEntities` sends the GraphQL query `viewData` with the view's code,
the page number, the page size (fixed at
{codeval}`10 <cyrodracs_frontend/lib/app/app_view.dart _pageSize>` in the
frontend) and the current user filter and sort order, if any.

**Controller.** `ViewQueryController.viewData` converts the GraphQL input
into a filter tree and sort fields ({cls}`UserFilterInputs`) and calls
`ViewDataService.getDataPaged`.

**Configuration lookup.** {cls}`ViewDataService` gets the configuration from
{cls}`AppConfigStore`. The store keeps the whole configuration tree in memory:
it is built from the database when the backend starts and rebuilt after
every change made in the configuration editor, so a request never reads
configuration tables. The service finds the {cls}`ViewNode` by its code, then
the {cls}`EntityProvider` the view refers to
({attribute}`entityProviderRef <ViewNode>`), and from the provider's
{attribute}`entityType <EntityProvider>` the Java entity class.

**Query.** Before querying, the service prepares two things:

- `FilterExecutor.listViewFilter` keeps only the fixed conditions of the
  provider's {attribute}`filter <EntityProvider>` (see *Good to know*).
- `FilterExecutor.sortByShownText` rewrites a user sort on a column that
  shows a related record, so it sorts by the text the column shows: the
  sort fields of the column's entity renderer are put under the column key.
  In the list {cfg}`cameras <ViewNode>`, sorting by {ui}`Producer` (key
  {attribute}`producer <Camera>`, renderer
  {cfg}`cameraProducerName <EntityRenderer>`) sorts by
  {attribute}`producer.company.name <Camera>`. A descending sort reverses the
  renderer's directions. Without renderer sort fields, the column sorts by
  the related record's id.

`FilterExecutor.executePagedQuery` then builds the database query with the
JPA Criteria API:

- *Filter:* the provider's fixed conditions and the user's column filters
  are combined with AND. The user can narrow the configured result, never
  widen it.
- *Sort:* if the user sorted a column, that sort order **replaces** the
  provider's {attribute}`sortFields <EntityProvider>`. The entity `id` is
  always added last, so rows keep a stable order across pages.
- *Two queries:* one counts all matching rows (for {ui}`Page 1 of …` below
  the table), the other fetches only the rows of the requested page.

**Rendering.** For every entity and every column ({cls}`TableColumn`) of the
view, `ColumnRenderer.resolveAndRender` follows the column's
{attribute}`key <TableColumn>` (a plain field like
{attribute}`name <Camera>`, or a path like
{attribute}`cameraLensMount.producer <CameraLensMount2CameraProducer>`). If
the result is a plain value (text, number, date), it is returned as is. If
it is another entity, the column's **entity renderer** ({cls}`EntityRenderer`,
named in {attribute}`entityRendererRef <TableColumn>`) from the configuration
is applied: a Mustache template. In the list {cfg}`cameras <ViewNode>`, the
{ui}`Producer` column holds a {cls}`CameraProducer` entity; its renderer
{cfg}`cameraProducerName <EntityRenderer>` has the template
`{{#company}}{{company.name}}{{#company.foundedYear}} ({{company.foundedYear}}-…){{/company.foundedYear}}{{/company}}`
(shortened) and turns the record {rec}`Mamiya <CameraProducer>` into
{ui}`Mamiya (1940-Now)`. Without a renderer, the entity's id is shown.
Each row is returned as a map from column key to display value, plus the
entity's `id`.

### 4. Back in the browser

If the user has clicked again in the meantime, the answer is dropped: only
the most recent request counts. Otherwise every row becomes a `TrinaRow`
(`buildTrinaRow` in `trina_grid_adapter.dart`) and a new `TrinaGrid` is
built (`TrinaGrid` reads its rows only when it is created, so the list
changes its key, `_gridGeneration`). Each cell shows its value as text,
with the full text as tooltip; a yes/no value shows as ✓ for true and as
an empty cell for false (`cellDisplayText` in `trina_grid_adapter.dart`,
also used by the tables in forms). While the answer is on its way a spinner
takes the list's place, except for requests from the list on screen
(filter, sort, page, {ui}`Reload`): they leave it there until the answer
arrives. Column widths the user dragged are
stored per list ({cls}`GridColumnWidths`) and given to the new grid, so
they stay until the browser reloads the app.
The page buttons below the table call `_fetchEntities` again with the
previous or next page number; the whole sequence from step 3 repeats.

## Good to know

- **Expression-based filters do not apply in list views.** An entity
  provider can have a filter computed by an expression
  ({attribute}`filterInjectableRef <EntityProvider>`) or filter nodes whose
  value comes from an expression ({attribute}`expressionRef <FilterNode>`).
  A list view has no form, so it uses only the provider's fixed conditions
  (`FilterExecutor.listViewFilter`) and the user's column filters: the
  filter expression is not run, and a condition whose value comes from an
  expression is left out. Form fields and embedded grids do use
  expression-based filters.
- **Configuration changes are visible immediately.** Saving in the
  configuration editor rebuilds the in-memory configuration; once the
  change is committed, the next request already uses it. When the user
  returns to the App tab, {cls}`AppView` reloads the view tree; if the
  configuration version changed and a list is shown, it fetches the column
  metadata and the current page again. The App tab is kept alive while
  another tab is shown, so the selected view, its page and its filters
  stay as they were.
- **Entity types come from the model package.** The entity class comes
  from {cls}`EntityTypeRegistry`, which finds the JPA entities of the
  package named by `cyrodracs.app.model-package` (today the camera
  entities); see {doc}`../framework-vs-app`.

## Where to look in the code

| What | Where |
|---|---|
| Click, both requests, table | `cyrodracs_frontend/lib/app/app_view.dart` (`_onNodeActivated`, `_fetchColumnMeta`, `_fetchEntities`, `_buildEntityTable`) |
| Rows and columns for the table widget | `cyrodracs_frontend/lib/widgets/grid/trina_grid_adapter.dart` |
| GraphQL entry points | `ViewQueryController.viewData`, `ColumnFilterController.columnFilterMetadata` |
| View → provider → page of rows | `ViewDataService.getDataPaged` |
| Fixed conditions only, sort by shown text | `FilterExecutor.listViewFilter`, `FilterExecutor.sortByShownText` |
| Filter merge, sort, count and data query | `FilterExecutor.executePagedQuery` |
| Display values, renderer templates | `ColumnRenderer.resolveAndRender` |
| Configuration in memory | {cls}`AppConfigStore` |
