---
covers:
  cyrodracs:
    - framework/src/main/java/sciens/cyrodracs/appconfig/EntityProvider.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/EntityRenderer.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/TableColumn.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/ViewNode.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/ViewDataService.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/FilterExecutor.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/ColumnRenderer.java
  cyrodracs_frontend:
    - lib/app/app_view.dart
    - lib/widgets/grid/trina_grid_adapter.dart
verified:
  cyrodracs: a21191c
  cyrodracs_frontend: e326686
---

# 1. Showing data

**In one sentence:** a list on the screen is put together from three building
blocks: an **entity provider** ({cls}`EntityProvider`) says *which records*,
the **view node** ({cls}`ViewNode`) says *which columns*, and an **entity
renderer** ({cls}`EntityRenderer`) says *how a related record reads as text*.

## What you see, and where it comes from

```{raw} html
:file: ../diagrams/anatomy-list-view.svg
```

*The list {ui}`Nikon` in the {ui}`App` tab (schematic). Hover over a number
for a short explanation, click it to jump to its row below.*

| # | On the screen | Comes from | In the example |
|---|---|---|---|
| <span id="marker-1">1</span> | the entry {ui}`Nikon` in the tree | the **view node** | {cfg}`Nikon <ViewNode>`, type `ENTITY_LIST`, label {ui}`Nikon`; a double-click on the entry opens the list |
| <span id="marker-2">2</span> | which rows appear | the **entity provider** named by the view | {cfg}`nikonCameras <EntityProvider>`: entity type `CAMERA`, filter {attribute}`producer.id <Camera>` `EQUALS` {val}`3` (the id of the producer {rec}`Nikon <CameraProducer>`) |
| <span id="marker-3">3</span> | the columns {ui}`Name` and {ui}`Producer` | the **table columns** of the view node | attribute {attribute}`name <Camera>` → header {ui}`Name`, attribute {attribute}`producer <Camera>` → header {ui}`Producer` |
| <span id="marker-4">4</span> | the text in the {ui}`Producer` column | the **entity renderer** of that column | {cfg}`cameraProducerName <EntityRenderer>` turns the record {rec}`Nikon <CameraProducer>` into the text {ui}`Nikon (1917-Now)` |
| <span id="marker-5">5</span> | the filter inputs under the headers | automatic, from the type of the column's attribute | under {ui}`Name` a text box ({attribute}`name <Camera>` is text); under {ui}`Producer` a search picker that offers matching producers ({attribute}`producer <Camera>` holds a {cls}`CameraProducer` record) |
| <span id="marker-6">6</span> | edit {ui}`✎` (and add {ui}`+` above lists that allow it) | the view's **data form** | {cfg}`camera <DataForm>`, named in the field {attribute}`dataFormRef <ViewNode>` of the view node; this view has no {ui}`+`: its {attribute}`allowAdd <ViewNode>` is `false`, because a new camera would not be a Nikon |
| <span id="marker-7">7</span> | count and paging | automatic | the number of matching records, {codeval}`10 <cyrodracs_frontend/lib/app/app_view.dart _pageSize>` per page |

Only 1–4 and 6 are configured. Filtering, sorting by a click on a header,
counting and paging come for free with every list. A text filter matches
the typed text anywhere in the value, character for character: `%` and `_`
are ordinary characters, not wildcards. A click on the header of a column
that shows a related record, such as {ui}`Producer`, sorts by the text
shown: by the sort fields of the column's renderer
({cfg}`cameraProducerName <EntityRenderer>` sorts by `company.name`); a
renderer without sort fields sorts by the attributes its template shows, in
their order ({cfg}`lensMountWithProducerCaption <EntityRenderer>`,
`{{name}}{{#producer.company}} ({{producer.company.name}}){{/producer.company}}`:
by `name`, then `producer.company.name`).

## Three questions, three building blocks

```{config-map}
:focus: ViewNode:Nikon
:depth: 1
:caption: The building blocks behind the Nikon list, generated from the real configuration.
:alt: Diagram: view Nikon shows rows of provider nikonCameras, formats its Producer column with renderer cameraProducerName, and opens form camera for editing.
```

**Which records? — the entity provider.** A provider names an entity type
and, optionally, a filter and a sort order. {cfg}`nikonCameras <EntityProvider>`
selects all records of type `CAMERA` (class {cls}`Camera`) whose producer is
called "Nikon". A provider knows nothing about columns or screens. A list
view uses only the provider's fixed conditions; a filter that depends on an
expression is ignored there, because it needs a record being edited (see
{doc}`dynamic-forms`).

**Which columns? — the view node.** The view node {cfg}`Nikon <ViewNode>`
names its provider and lists its columns ({cls}`TableColumn`). Each column has
a {attribute}`key <TableColumn>`, the attribute to show ({attribute}`name <Camera>` or {attribute}`producer <Camera>`), and a header text.

**How does a related record read? — the entity renderer.** The attribute
{attribute}`producer <Camera>` does not hold text but a whole record: the producer
{rec}`Nikon <CameraProducer>`. A renderer turns such a record into text with
a template; here it even reads the producer's company:

```text
{{#company}}{{company.name}}{{#company.foundedYear}} ({{company.foundedYear}}-…){{/company.foundedYear}}{{/company}}
                      ↓
           Nikon (1917-Now)
```

Plain values like a name or a year need no renderer. A yes/no value shows
as {ui}`✓` when it is true and as an empty cell when it is false, in every
list and every table of a form. The photo app's own lists have no yes/no
column at the moment; the test list {ui}`E2E Year picker` of the UI tests
shows {attribute}`milestone <CameraLensModel>` this way.

## One provider, many uses

Because building blocks refer to each other by name, one provider or renderer
can serve several places. The provider {cfg}`cameraProducers <EntityProvider>`
delivers the rows of the list {ui}`CameraProducers` **and** the choices of
the producer selection list in the form {cfg}`camera <DataForm>`. The renderer
{cfg}`cameraProducerName <EntityRenderer>` formats the {ui}`Producer` column
in four lists **and** the entries of that selection list.

## An analogy, and where it breaks

If you know databases: **a provider is like a saved query or an SQL view** —
`FROM Camera WHERE producer.id = 3 ORDER BY …`.

*Where it breaks:* a query also chooses the columns (`SELECT name, …`). A
provider does not; the columns belong to the view node. That is what lets one
provider feed a table with columns and a selection list without any.

## Common misunderstandings

- **"The provider decides what the table shows."** It decides only *which
  records*. The columns {ui}`Name` and {ui}`Producer` are part of the view
  node {cfg}`Nikon <ViewNode>`. The same provider could feed a second list
  with other columns.
- **"The Producer column contains text."** It contains the producer
  *record* {rec}`Nikon <CameraProducer>`. On its own, the list can only show
  that record's database id: the cell would read {ui}`3`. Only the renderer
  {cfg}`cameraProducerName <EntityRenderer>` makes it read
  {ui}`Nikon (1917-Now)`.
- **"A user filter can show more than the provider allows."** Filters typed
  into the column headers are combined with the provider's filter (AND). In
  the {ui}`Nikon` list no column filter can bring up a Minolta camera.

## Check yourself

<details>
<summary>You built a new list of cameras. The <em>Producer</em> column shows 3, 5, 12 instead of names. What is missing?</summary>

The column has no entity renderer. Set its `entityRendererRef`, for example
to `cameraProducerName`.
</details>

<details>
<summary>You want a list "Pentax cameras". Which building blocks do you need to create, and which can you reuse?</summary>

Create a provider (type `CAMERA`, filter {attribute}`producer.company.name <Camera>` `EQUALS` {val}`Pentax`) and a
view node naming it, with columns. Reuse the renderer `cameraProducerName`
for the *Producer* column and the form `camera` for editing. The existing
list *Chinon Cameras* is built exactly this way.
</details>

## As an administrator

The {doc}`/admin/tutorial` creates these building blocks in the config
editor: a renderer in
[step 1](../admin/tutorial.md#step-1-an-entity-renderer), providers in
[step 2](../admin/tutorial.md#step-2-entity-providers), a list view in
[step 4](../admin/tutorial.md#step-4-a-list-view) and a filtered list in
[step 6](../admin/tutorial.md#step-6-a-filtered-list). Column settings:
[how-to](../admin/howtos.md#column-settings).

## Under the hood

| Class | Role |
|---|---|
| {cls}`EntityProvider`, {cls}`EntityRenderer`, {cls}`ViewNode`, {cls}`TableColumn` | the building blocks, in memory |
| {cls}`ViewDataService` | answers "give me page *n* of this view" |
| {cls}`FilterExecutor` | turns provider filter + column filters into a database query |
| {cls}`ColumnRenderer` | turns each value into display text, using the renderer |
| {cls}`AppView` (Flutter) | the tree, the table, the paging |

Step by step, from the click to the database: {doc}`/dev/workflows/list-view`.
Filters and sorting in detail: {doc}`/dev/workflows/column-filters`.
