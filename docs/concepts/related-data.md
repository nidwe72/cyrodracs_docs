---
covers:
  cyrodracs:
    - framework/src/main/java/sciens/cyrodracs/appconfig/DataFormElement.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/DataForm.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/ContextBinding.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/PendingChild.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/EntitySelectService.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/GridDataService.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/GridSurfaceResolver.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/DataFormPersistenceService.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/DataFormEvaluationService.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/ConfigIntegrityChecker.java
    - framework/src/main/java/sciens/cyrodracs/graphql/controller/EntityQueryController.java
  cyrodracs_frontend:
    - lib/basic/form_renderer_view.dart
    - lib/app/app_view.dart
    - lib/models/editor_stack.dart
    - lib/models/data_form_element.dart
    - lib/widgets/filters/entity_ref_filter_input.dart
    - lib/app_config_editor/app_config_detail_panel.dart
verified:
  cyrodracs: a21191c
  cyrodracs_frontend: e326686
---

# 4. Related data

**In one sentence:** the most common case, a table of the edited record's
children with a {ui}`+`, needs only a form element of type `GRID` that
names the form for one row and the **parent reference**, the attribute of
a row that points back to the record; everything else (an entity provider,
hiding {ui}`+`, a label) is a refinement.

The other direction, picking *one* related record, is a **selection list**
(element type `ENTITY_SELECT`). Both are form elements
({cls}`DataFormElement`) and both reuse the building blocks from
{doc}`showing-data`: an entity provider says *which records*, an entity
renderer says *how one record reads as text*.

## A table of the record's children

The producer form with its embedded table of lens mount assignments:

```{raw} html
:file: ../diagrams/related-producer-form.svg
```

*The form {cfg}`cameraProducer <DataForm>` editing the producer
{rec}`Pentax <CameraProducer>`, opened from the list {ui}`CameraProducers`
(schematic). Hover over a number for a short explanation, click it to jump
to its row below.*

| # | On the screen | Comes from | In the example |
|---|---|---|---|
| <span id="marker-1">1</span> | the panel {ui}`lensMountMappings` | a form element of type `GRID` | {cfg}`lensMountMappings <DataFormElement>` of the form {cfg}`cameraProducer <DataForm>`; like every form element, its code is its label |
| <span id="marker-2">2</span> | which rows appear | the element's **parent reference** ({attribute}`parentReference <DataFormElement>`): only the children of the edited record; an optional **entity provider** ({attribute}`entityProviderRef <DataFormElement>`) adds sort and filters | parent reference {attribute}`cameraProducer <CameraLensMount2CameraProducer>`: only Pentax's assignments; the provider {cfg}`mountsForCurrentProducer <EntityProvider>` only sorts them by {attribute}`cameraLensMount.name <CameraLensMount2CameraProducer>` |
| <span id="marker-3">3</span> | the columns {ui}`Lens Mount`, {ui}`Inventor`, {ui}`Comment` | the **grid columns** of the element | {cfg}`col_mount <GridTableColumn>` (key {attribute}`cameraLensMount <CameraLensMount2CameraProducer>`, renderer {cfg}`lensMountCaption <EntityRenderer>`), {cfg}`col_inventor <GridTableColumn>` (key {attribute}`cameraLensMount.producer <CameraLensMount2CameraProducer>`, renderer {cfg}`producerCaption <EntityRenderer>`), {cfg}`col_comment <GridTableColumn>` (key {attribute}`comment <CameraLensMount2CameraProducer>`) |
| <span id="marker-4">4</span> | add {ui}`+` | the element's **row form** ({attribute}`dataFormRef <DataFormElement>`), shown while {attribute}`allowAdd <DataFormElement>` is not `false` | opens the form {cfg}`lensMountMappingForm <DataForm>` for a new row, titled {ui}`New LensMount Assignment` after the form's {attribute}`label <DataForm>` |
| <span id="marker-5">5</span> | edit {ui}`✎` in each row | the same row form | opens {cfg}`lensMountMappingForm <DataForm>` with the record of that row |
| <span id="marker-6">6</span> | delete {ui}`🗑` in each row | automatic | after the question {ui}`Delete row`, deletes the row's record from the database at once, not on {ui}`Submit`; here an assignment {cls}`CameraLensMount2CameraProducer`, the lens mount {rec}`Pentax K <CameraLensMount>` itself stays |
| <span id="marker-7">7</span> | the path above the form | automatic: the **editor stack** | {ui}`CameraProducers` › {ui}`CameraProducers #7`; a form opened from the table adds a third line, a click on a line goes back to it |
| <span id="marker-8">8</span> | {ui}`Submit` | automatic | saves the producer, together with table rows added while the producer was still new (see *Pending rows* below) |

Only 1–5 are configured. Row count, column filters, sorting by a click on a
header and the delete button come with every embedded table that is
editable (see *A read-only table* below).

### Why the table needs a parent reference

A producer has *many* lens mount assignments. The assignments are records
of their own ({cls}`CameraLensMount2CameraProducer`), each with the
attribute {attribute}`cameraProducer <CameraLensMount2CameraProducer>`. The
producer itself has no attribute that lists them. So a grid has no data
binding: it does not fill an attribute of the edited record. Instead it
names the attribute of the *rows* that points back to that record, once,
as its parent reference.

### The shortest configuration

For a table of children with {ui}`+` and {ui}`✎`, the grid element needs:

| Setting | In the example | What it does |
|---|---|---|
| type `GRID` | {cfg}`lensMountMappings <DataFormElement>` | a table inside the form |
| {attribute}`dataFormRef <DataFormElement>`, the row form | {cfg}`lensMountMappingForm <DataForm>` | the form {ui}`+` and {ui}`✎` open; its entity says what the rows are |
| {attribute}`parentReference <DataFormElement>` | {attribute}`cameraProducer <CameraLensMount2CameraProducer>` | only the edited record's children; links new rows to it |
| {attribute}`tableColumns <DataFormElement>` | {cfg}`col_mount <GridTableColumn>`, … | what each row shows |

No entity provider, no filter expression, no context binding. This one
parent reference is used for reading and for writing:

- *Reading:* without a provider, the rows are the records of the row
  form's entity (here `CAMERA_LENS_MOUNT_2_CAMERA_PRODUCER`), sorted by id,
  and the parent reference keeps those whose
  {attribute}`cameraProducer <CameraLensMount2CameraProducer>` is the
  producer being edited. A producer that is not saved yet has no saved
  rows.
- *Writing:* a row added with {ui}`+` (or changed with {ui}`✎`) gets the
  producer being edited as its
  {attribute}`cameraProducer <CameraLensMount2CameraProducer>`. The server
  sets it on save; a value sent by the browser for that attribute is
  ignored.
- *The row form:* its element bound to the parent reference, here
  {cfg}`cameraProducer <DataFormElement>` of
  {cfg}`lensMountMappingForm <DataForm>` (an ordinary selection list), is
  shown **locked**, as text with the parent's name. So a click on {ui}`+`
  while editing {rec}`Pentax <CameraProducer>` opens the row form with
  {ui}`cameraProducer` showing Pentax, and the user only picks the lens
  mount. The row form needs no lock setting for this, and does not even
  need such an element: the server sets the parent either way. Opened from
  somewhere else, for example the list {ui}`lensMountMappings` of all
  assignments, the same form offers {ui}`cameraProducer` as a normal
  choice.

### What the real example adds

```{config-map}
:focus: DataForm:cameraProducer
:depth: 1
:caption: The form cameraProducer and what its grid element refers to, generated from the real configuration.
:alt: Diagram: form cameraProducer has the grid element lensMountMappings, which takes its rows from provider mountsForCurrentProducer, formats two columns with renderers lensMountCaption and producerCaption, and opens form lensMountMappingForm to add rows.
```

The real grid {cfg}`lensMountMappings <DataFormElement>` has two
refinements on top of the shortest configuration:

- **A provider, for the sort.** {cfg}`mountsForCurrentProducer <EntityProvider>`
  (entity `CAMERA_LENS_MOUNT_2_CAMERA_PRODUCER`, no filter) sorts the rows
  by {attribute}`cameraLensMount.name <CameraLensMount2CameraProducer>`.
  Without it the table would show the same rows, sorted by id.
- **A label for the row form.** {cfg}`lensMountMappingForm <DataForm>` has
  the {attribute}`label <DataForm>` {val}`LensMount Assignment`: the
  tooltip of {ui}`+` reads {ui}`Add LensMount Assignment` and the path above
  a new row's form {ui}`New LensMount Assignment`. Without a label the
  form's code is used.

### Refinements

**An entity provider** ({attribute}`entityProviderRef <DataFormElement>`)
is for a sort, an extra filter, or rows that are not children. Its fixed
conditions and filter expression are combined with the parent reference:
both must hold. (Expressions: {doc}`dynamic-forms`.) Provider and row form
must name the same entity type. Without a parent reference the table shows
all rows of the provider, in every record's form.

**{attribute}`allowAdd <DataFormElement>` = `false`** (checkbox
{ui}`Allow add` unchecked) hides {ui}`+` and keeps {ui}`✎`. Without a row
form the table has neither: it only shows rows and lets the user delete
them.

**A read-only table**: a grid whose {attribute}`editable <DataFormElement>`
is off (checkbox {ui}`Editable` unchecked) has no {ui}`+`, no {ui}`✎` and no
delete icon; it only shows its rows, and the backend refuses a delete or a
new row sent for it. A new element starts as not editable, so a new table
is read-only until {ui}`Editable` is ticked. Example: the lens model form's
{cfg}`lenses <DataFormElement>` lists the model's lenses, which are added
in their version's table.

**A dotted parent reference** such as `cameraLensMount.producer` reaches
records one step further away (here: assignments of the mounts a producer
invented). Such a table can only show rows: a new row cannot be linked
through a dotted path, so it needs {attribute}`allowAdd <DataFormElement>`
= `false` or no row form.

**Context bindings** ({cls}`ContextBinding`) hang on a grid and name
elements of its row form. They are reserved for pre-filling other fields
of a new row from the parent; no source does anything yet. A binding with
source `ENTITY` (once the way to link a new row) is reported by the
configuration check, and so is a binding that fills the parent reference
itself.

**The columns.** Grid columns ({cls}`TableColumn` in memory, stored as
`GridTableColumn`) work like the columns of a list view: a key (the
attribute to show, a dot follows a reference), a header text and, for a
related record, a renderer. {ui}`Inventor` shows
{attribute}`cameraLensMount.producer <CameraLensMount2CameraProducer>`, the
producer that invented the mount, through
{cfg}`producerCaption <EntityRenderer>` (`{{#company}}{{company.name}}{{/company}}`). Unlike a list view, a
grid loads all its rows at once, without paging. Clicking the header of a
related-record column (such as {ui}`Lens Mount`) sorts by the text shown:
by the sort fields of the column's renderer
({cfg}`lensMountCaption <EntityRenderer>` sorts by `name`); a renderer
without sort fields sorts by the attributes its template shows, in their
order.

**What the configuration check reports** (Admin tab, {ui}`Config issues`):
a parent reference that is not an attribute of the rows
(`UNKNOWN_ATTRIBUTE`) or does not point to one record of the form's entity
type (`PARENT_REFERENCE_WRONG_TYPE`), a dotted one on a table with {ui}`+`
(`PARENT_REFERENCE_DOTTED_WITH_ADD`), a grid with neither provider nor row
form (`GRID_WITHOUT_ROWS`), a provider and row form of different entity
types (`GRID_FORM_TYPE_MISMATCH`), and context bindings that do nothing
(`CONTEXT_BINDING_ENTITY_UNUSED`, `PARENT_REFERENCE_ALSO_BOUND`,
`INCOMPLETE_CONTEXT_BINDING`).

### Deleting rows

Deleting a row asks first, with
{ui}`This row is deleted from the database now, even if you leave the form without saving.`
After {ui}`Delete`, the row's record is gone at once; leaving the producer
without {ui}`Submit` does not bring it back. A row that other records
still point to is not deleted: the message
{ui}`Could not delete the row: …` names them by type, count and first ids,
and the row stays. The same holds for any other error. After a delete the
form evaluates the table's visibility rule again: a table that is shown
only while it has rows disappears with its last row.

### Pending rows: adding to a record that is not saved yet

A new producer has no id, so a new row cannot point to it yet. The
framework handles this case without extra configuration:

1. In the row's form, the locked parent field shows {ui}`(will be assigned on save)`.
2. {ui}`Submit` in the row's form does **not** save. It checks the row's
   validity rules (without the producer, which does not exist yet), and
   then keeps the values on the producer's form as a **pending row**
   ({cls}`PendingChild`).
3. The table shows pending rows in italics, the first with the badge
   {ui}`pending`, with a remove button {ui}`×` instead of edit and delete.
   An empty table of a new record says {ui}`No entries yet. Use + to add.`
4. {ui}`Submit` on the producer sends the producer and all pending rows in
   one request, after the form has checked them once more; a row that
   breaks a rule now (with the producer) is named under the table, as in
   {ui}`Row 1: field 'year': …`. The backend first checks the selected values of the
   producer and of every pending row against their filter expressions, then
   saves the producer, sets each row's parent reference
   ({attribute}`cameraProducer <CameraLensMount2CameraProducer>`) to it and
   saves the rows, all in one transaction: if one row fails (for example
   the same lens mount twice), nothing is saved, and the pending rows stay
   for a second try.

A pending row can have pending rows of its own, when its form has an
embedded table too: they are kept with it and saved after it, with its new
id. Pending rows need the parent reference: a table without one cannot
link them, and the backend refuses to save them. A table that its
visibility rule hides when the producer is saved drops its pending rows:
they are neither checked nor saved.

## Picking one record: the selection list

A selection list fills a reference attribute: a camera has *one* producer.
In the form {cfg}`camera <DataForm>`, the element
{cfg}`cameraProducer <DataFormElement>` is set up like this:

| Field of the element | Value | Meaning |
|---|---|---|
| type | `ENTITY_SELECT` | a field to choose a record |
| {attribute}`dataBinding <DataFormElement>` | {attribute}`producer <Camera>` | the attribute it fills |
| {attribute}`entityProviderRef <DataFormElement>` | {cfg}`cameraProducers <EntityProvider>` | which records are offered: all of type `CAMERA_PRODUCER` |
| {attribute}`entityRendererRef <DataFormElement>` | {cfg}`cameraProducerName <EntityRenderer>` | how each one reads: {ui}`Nikon (1917-Now)` |

**What the list shows.** One entry per record of the provider, in the
provider's order (its sort fields), each turned into text by the renderer.
The first entry is {ui}`(none)`. Provider and renderer are both required:
without one of them the field shows an error instead of choices.

**What is stored.** Not the text, but the reference. The field passes the
chosen record's id; on save the backend loads the record
{rec}`Nikon <CameraProducer>` by that id and sets it as
{attribute}`producer <Camera>`. Changing the renderer template therefore
changes how the choices read, never what is stored.

**Showing more of the chosen record.** Another element can show an
attribute of the chosen record through a dotted data binding, such as
`producer.company.foundedYear`. Not editable, it follows the selection list at
once; editable, it changes the related record itself. See
{doc}`building-a-form`.

The same element shows up in one of three ways, decided by the framework:

### Locked: the record as text

A selection list that cannot be changed shows its record as text, rendered
with its renderer, and loads no list of choices. That happens when the
element is not editable ({attribute}`editable <DataFormElement>` off, or
its editability rule says no for this record), and in a row form opened
from a table, for the element bound to the parent reference (above). A
record that no longer exists shows as {ui}`(record 7 not found)` (with its
id).

### Searchable: type to find

A selection list with **more than
{codeval}`50 <cyrodracs/framework/src/main/java/sciens/cyrodracs/appconfig/service/EntitySelectService.java SEARCH_THRESHOLD>`
candidates** becomes a search field ({ui}`Type to search`). Typing narrows
the candidates by the **search fields** of the element's renderer
({attribute}`searchFields <EntityRenderer>`): a candidate matches when one
of them contains the typed text. The field shows the first 50 matches and,
below them, {ui}`N more, type to narrow`. The provider's filters still
apply, including a filter expression that reads the form. There is no
setting for the limit; a renderer without search fields leaves the search
without effect, and the configuration check gives a hint
(`SEARCH_WITHOUT_SEARCH_FIELDS`). In the camera catalog no selection list
has that many candidates yet.

### Dependent: choices that follow another field

A selection list can offer only the records that fit the rest of the form.
In the form {cfg}`camera <DataForm>`, the element
{cfg}`cameraLensMount2CameraProducer <DataFormElement>` offers only the lens
mounts of the camera's producer: its provider
{cfg}`mountsForCamera <EntityProvider>` has the filter expression
{cfg}`cameraMountFilter <Expression>`, and the element lists
{val}`cameraProducer` in {attribute}`reloadOnChangeOf <DataFormElement>`, so
it is cleared and reloaded when the producer changes. How this works:
{doc}`dynamic-forms`.

## An analogy, and where it breaks

If you know databases: **a selection list is a foreign key, an embedded
table is the reverse side of one.** {attribute}`producer <Camera>` is a
foreign key from camera to producer; the grid lists the assignments whose
foreign key {attribute}`cameraProducer <CameraLensMount2CameraProducer>`
points to this producer.

*Where it breaks:* a database knows the reverse side from the foreign key
by itself. The grid does not: an administrator must name the foreign key as
its parent reference.

## Common misunderstandings

- **"A table of children needs a filter expression and a context
  binding."** The parent reference does both jobs: it keeps the edited
  record's rows and links new rows to it. Expressions and providers are
  only for refining.
- **"The grid shows the producer's lens mounts because it is in the
  producer form."** It shows the rows its parent reference links to the
  producer. Without a parent reference every producer's form would list
  all assignments, of all producers.
- **"The row form must lock its parent field."** The row form configures
  that field plainly. Opened from the table, the framework locks it;
  opened from a list, it is a normal choice.
- **"The selection list stores the text I see."** It stores a reference to
  the record. {ui}`Nikon (1917-Now)` is only how the renderer shows it.
- **"Search fields make a selection list searchable."** The number of
  candidates does: above 50 it becomes a search field. Search fields only
  decide which attributes the typed text is looked for in.
- **"Delete in the grid removes the lens mount."** It removes the row's
  record, the assignment. The lens mount {rec}`M42 <CameraLensMount>`
  stays, and other producers keep using it.
- **"Rows I add to a new record are saved at once."** They are pending
  until the parent is saved. Leaving the new producer without
  {ui}`Submit` drops them.

## Check yourself

<details>
<summary>You build a table of cameras in the producer form. What is the least you configure?</summary>

A `GRID` element with the camera form as row form (`dataFormRef`), the
parent reference `producer` and its columns. No provider: the rows are the
cameras of the row form's entity, narrowed to the edited producer; a
camera added with + gets that producer. Add a provider only to sort by
something other than the id or to filter further.
</details>

<details>
<summary>You add a lens mount to a producer that is not saved yet. Where is that assignment stored before you click Submit on the producer?</summary>

Nowhere in the database. It is a pending row, kept by the producer's form.
Submit on the producer saves both, and sets the assignment's
`cameraProducer` to the new producer.
</details>

<details>
<summary>A selection list of 200 records shows a search field, but typing does not narrow it. Why?</summary>

Its renderer has no search fields. Above 50 candidates the field is
searched by typing, and the typed text is looked for in the renderer's
search fields only; the configuration check gives the hint
`SEARCH_WITHOUT_SEARCH_FIELDS`.
</details>

## As an administrator

- A table of a record's children, the shortest way:
  [how-to](../admin/howtos.md#a-table-of-a-records-children); built step by
  step in [step 7 of the tutorial](../admin/tutorial.md#step-7-an-embedded-table-grid).
- Hide {ui}`+` on a list or a table:
  [how-to](../admin/howtos.md#switch-off-the-add-button).
- Locked fields: [how-to](../admin/howtos.md#editable-and-locked-fields);
  searchable selection lists and the renderer's search fields:
  [how-to](../admin/howtos.md#searchable-selection-lists).
- A selection list in a form:
  [tutorial, step 3](../admin/tutorial.md#step-3-a-data-form); filtered and
  dependent ones: [how-to](../admin/howtos.md#filtered-selection-lists),
  [how-to](../admin/howtos.md#dependent-fields).

## Under the hood

| Class | Role |
|---|---|
| {cls}`DataFormElement`, {cls}`TableColumn`, {cls}`ContextBinding` | the element (with its parent reference, row form and {attribute}`allowAdd <DataFormElement>`), its columns, its context bindings, in memory |
| {cls}`DataForm` | the row form, with its {attribute}`label <DataForm>` |
| {cls}`GridSurfaceResolver` | decides a grid's rows: the provider (or a plain one of the row form's entity) plus the parent reference condition |
| {cls}`GridDataService` | loads and renders a grid's rows; deletes a row |
| {cls}`DataFormPersistenceService` | checks a form and its pending rows, then saves it: references by id, the parent reference of a new row, then pending rows (and theirs) with their parent |
| {cls}`DataFormEvaluationService` | per selection list: locked (the record's text), searchable (count and current text) or the full list of choices |
| {cls}`EntitySelectService` | builds the choices of a selection list and the matches of a search: provider query, search fields, renderer text |
| {cls}`ConfigIntegrityChecker` | the configuration checks named above |
| {cls}`FormRendererView` (Flutter) | draws the selection list (locked, searchable or as a list) and the table |
| {cls}`EntityRefFilterInput` (Flutter) | the search field of a searchable selection list (also used by column filters) |
| {cls}`EditorStack`, {cls}`PendingChild` (Flutter) | the path of open forms, rows waiting for their parent |

Step by step, from the click to the database: {doc}`/dev/workflows/forms`
(steps 3, 5 and 6). Filters and sorting in a grid:
{doc}`/dev/workflows/column-filters`.
