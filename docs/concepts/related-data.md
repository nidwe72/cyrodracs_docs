---
covers:
  cyrodracs:
    - src/main/java/sciens/cyrodracs/appconfig/DataFormElement.java
    - src/main/java/sciens/cyrodracs/appconfig/AddAction.java
    - src/main/java/sciens/cyrodracs/appconfig/ContextBinding.java
    - src/main/java/sciens/cyrodracs/appconfig/PendingChild.java
    - src/main/java/sciens/cyrodracs/appconfig/service/EntitySelectService.java
    - src/main/java/sciens/cyrodracs/appconfig/service/GridDataService.java
    - src/main/java/sciens/cyrodracs/appconfig/service/DataFormPersistenceService.java
    - src/main/java/sciens/cyrodracs/graphql/controller/EntityQueryController.java
  cyrodracs_frontend:
    - lib/basic/form_renderer_view.dart
    - lib/app/app_view.dart
    - lib/models/editor_stack.dart
    - lib/models/data_form_element.dart
verified:
  cyrodracs: 587e720
  cyrodracs_frontend: 57941b5
---

# 4. Related data

**In one sentence:** a form reaches other records in two ways: a
**selection list** (element type `ENTITY_SELECT`) lets the user pick *one*
related record and stores a reference to it; an **embedded table**
(element type `GRID`) shows *many* records that point to the record being
edited, and opens a second form to add or change them.

Both are form elements ({cls}`DataFormElement`) and both reuse the building
blocks from {doc}`showing-data`: an entity provider says *which records*, an
entity renderer says *how one record reads as text*.

## What you see, and where it comes from

The producer form with its embedded table of lens mounts:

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
| <span id="marker-2">2</span> | which rows appear | the **entity provider** named in the element's {attribute}`entityProviderRef <DataFormElement>` | {cfg}`mountsForCurrentProducer <EntityProvider>`: entity type `CAMERA_LENS_MOUNT_2_CAMERA_PRODUCER`; its filter expression {cfg}`producerMountFilter <Expression>` keeps only the rows of the producer being edited; sorted by {attribute}`cameraLensMount.name <CameraLensMount2CameraProducer>` |
| <span id="marker-3">3</span> | the columns {ui}`Lens Mount`, {ui}`Inventor`, {ui}`Comment` | the **grid columns** of the element | {cfg}`col_mount <GridTableColumn>` (key {attribute}`cameraLensMount <CameraLensMount2CameraProducer>`, renderer {cfg}`lensMountCaption <EntityRenderer>`), {cfg}`col_inventor <GridTableColumn>` (key {attribute}`cameraLensMount.producer <CameraLensMount2CameraProducer>`, renderer {cfg}`producerCaption <EntityRenderer>`), {cfg}`col_comment <GridTableColumn>` (key {attribute}`comment <CameraLensMount2CameraProducer>`) |
| <span id="marker-4">4</span> | add {ui}`+` | the element's **add action** | {cfg}`addLensMountMapping <AddAction>` opens the form {cfg}`lensMountMappingForm <DataForm>` for a new row, titled {ui}`New LensMount Assignment` |
| <span id="marker-5">5</span> | edit {ui}`✎` in each row | the same add action | opens {cfg}`lensMountMappingForm <DataForm>` with the record of that row |
| <span id="marker-6">6</span> | delete {ui}`🗑` in each row | automatic | after the question {ui}`Delete row`, deletes the row's record from the database at once, not on {ui}`Submit`; here an assignment {cls}`CameraLensMount2CameraProducer`, the lens mount {rec}`K-mount <CameraLensMount>` itself stays |
| <span id="marker-7">7</span> | the path above the form | automatic: the **editor stack** | {ui}`CameraProducers` › {ui}`CameraProducers #7`; a form opened from the table adds a third line, a click on a line goes back to it |
| <span id="marker-8">8</span> | {ui}`Submit` | automatic | saves the producer, together with table rows added while the producer was still new (see *Pending rows* below) |

Only 1–5 are configured. Row count, column filters, sorting by a click on a
header and the delete button come with every embedded table.

## The building blocks of the producer form

```{config-map}
:focus: DataForm:cameraProducer
:depth: 1
:caption: The form cameraProducer and what its grid element refers to, generated from the real configuration.
:alt: Diagram: form cameraProducer has the grid element lensMountMappings, which takes its rows from provider mountsForCurrentProducer, formats two columns with renderers lensMountCaption and producerCaption, and opens form lensMountMappingForm to add rows.
```

## Picking one record: the selection list

A selection list fills a reference attribute: a camera has *one* producer.
In the form {cfg}`camera <DataForm>`, the element
{cfg}`cameraProducer <DataFormElement>` is set up like this:

| Field of the element | Value | Meaning |
|---|---|---|
| type | `ENTITY_SELECT` | a dropdown of records |
| {attribute}`dataBinding <DataFormElement>` | {attribute}`producer <Camera>` | the attribute it fills |
| {attribute}`entityProviderRef <DataFormElement>` | {cfg}`cameraProducers <EntityProvider>` | which records are offered: all of type `CAMERA_PRODUCER` |
| {attribute}`entityRendererRef <DataFormElement>` | {cfg}`cameraProducerName <EntityRenderer>` | how each one reads: {ui}`Nikon (1917-07-Now)` |

**What the list shows.** One entry per record of the provider, in the
provider's order (its sort fields), each turned into text by the renderer.
The first entry is {ui}`(none)`. The provider needs no columns; the same
{cfg}`cameraProducers <EntityProvider>` also feeds the list view
{ui}`CameraProducers`.

**What is stored.** Not the text, but the reference. The dropdown passes the
chosen record's id; on save the backend loads the record
{rec}`Nikon <CameraProducer>` by that id and sets it as
{attribute}`producer <Camera>`. When the form opens again, the stored record
comes back as its id, and the dropdown selects the matching entry. Changing
the renderer template therefore changes how the choices read, never what is
stored.

Provider and renderer are both required: without one of them the field shows
an error instead of choices.

**Showing more of the chosen record.** Another element can show an
attribute of the chosen record through a dotted data binding, such as
`producer.foundationYear`. Not editable, it follows the selection list at
once; editable, it changes the related record itself. See
{doc}`building-a-form`.

## Showing many records: the embedded table

The opposite direction: a producer has *many* lens mount assignments. The
assignments are records of their own ({cls}`CameraLensMount2CameraProducer`),
each with the attribute
{attribute}`cameraProducer <CameraLensMount2CameraProducer>`. The producer
itself has no attribute that lists them. That is why a grid element has no
data binding: it does not fill an attribute of the record being edited. It
connects the two records in two halves, one for reading and one for
writing.

**Reading: the provider keeps the right rows.** The grid's provider
{cfg}`mountsForCurrentProducer <EntityProvider>` delivers assignments. On its
own it would deliver all of them; its filter expression
{cfg}`producerMountFilter <Expression>` compares
{attribute}`cameraProducer.id <CameraLensMount2CameraProducer>` with the id
of the producer in the form. For a producer that has no id yet, it matches
nothing. (Expressions are explained in {doc}`dynamic-forms`.)

**The columns.** Grid columns ({cls}`TableColumn` in memory, stored as
`GridTableColumn`) work like the columns of a list view: a key (the attribute
to show, a dot follows a reference), a header text and, for a related record,
a renderer. {ui}`Inventor` shows
{attribute}`cameraLensMount.producer <CameraLensMount2CameraProducer>`, the
producer that invented the mount, through {cfg}`producerCaption <EntityRenderer>`
(`{{name}}`). Unlike a list view, a grid loads all its rows at once, without
paging. Clicking the header of such a column (such as {ui}`Lens Mount`)
sorts by the text shown: by the sort fields of the column's entity renderer
({cfg}`lensMountCaption <EntityRenderer>` sorts by `name`); a renderer
without sort fields sorts by the attributes its template shows, in their
order ({cfg}`lensMountWithProducerCaption <EntityRenderer>`,
`{{name}} ({{producer.name}})`: by `name`, then `producer.name`).

**Writing: the add action and its context binding.** The **add action**
({cls}`AddAction`) names the form for one row,
{attribute}`targetDataFormRef <AddAction>` = {cfg}`lensMountMappingForm <DataForm>`,
and a label, {attribute}`childLabel <AddAction>` = {val}`LensMount Assignment`.
Its **context binding** ({cls}`ContextBinding`)
{cfg}`cameraProducerBinding <ContextBinding>` says which field of the new
row is filled in from the parent:

> {attribute}`target <ContextBinding>` {val}`cameraProducer` ← {attribute}`source <ContextBinding>` `ENTITY`

The target is the *code of an element in the row's form*
({cfg}`cameraProducer <DataFormElement>` of {cfg}`lensMountMappingForm <DataForm>`);
`ENTITY` means the id of the record being edited. So a click on {ui}`+` while
editing {rec}`Pentax <CameraProducer>` opens {cfg}`lensMountMappingForm <DataForm>`
with the field {ui}`cameraProducer` already set to Pentax and locked. The user
only picks the lens mount ({cfg}`cameraLensMount <DataFormElement>`, a
selection list with choices such as {ui}`K-mount (Pentax)`). On
{ui}`Submit` the row is saved, the editor returns to the producer and the
table shows the new row. `ENTITY` is currently the only source.

Without an add action the table has no {ui}`+` and no {ui}`✎`; it only shows
rows and lets the user delete them.

Deleting a row asks first, with
{ui}`This row is deleted from the database now, even if you leave the form without saving.`
After {ui}`Delete`, the row's record is gone at once; leaving the producer
without {ui}`Submit` does not bring it back. If the database refuses, a
message {ui}`Could not delete the row: …` appears and the row stays.

### Pending rows: adding to a record that is not saved yet

A new producer has no id, so there is nothing to put into the context
binding yet. The framework handles this case without extra configuration:

1. In the row's form, the bound field shows {ui}`(will be assigned on save)`.
2. {ui}`Submit` in the row's form does **not** save. The values are kept on
   the producer's form as a **pending row** ({cls}`PendingChild`).
3. The table shows pending rows in italics, the first with the badge
   {ui}`pending`, with a remove button {ui}`×` instead of edit and delete.
   An empty table of a new record says {ui}`No entries yet. Use + to add.`
4. {ui}`Submit` on the producer sends the producer and all pending rows in
   one request. The backend first checks the selected values of the
   producer and of every pending row against their filter expressions, then
   saves the producer, writes its new id into each row's bound field
   ({val}`cameraProducer`) and saves the rows, all in one transaction: if one
   row fails (for example the same lens mount twice), nothing is saved, and
   the pending rows stay for a second try.

A pending row can have pending rows of its own, when its form has an
embedded table too: they are kept with it and saved after it, with its new
id.

## Selection lists that depend on other fields

A selection list can also offer only the records that fit the rest of the
form. In the form {cfg}`camera <DataForm>`, the element
{cfg}`cameraLensMount2CameraProducer <DataFormElement>` offers only the lens
mounts of the camera's producer: its provider {cfg}`mountsForCamera <EntityProvider>`
has the filter expression {cfg}`cameraMountFilter <Expression>`, and the list
is reloaded when {cfg}`cameraProducer <DataFormElement>` changes. How this
works is explained in {doc}`dynamic-forms`.


## An analogy, and where it breaks

If you know databases: **a selection list is a foreign key, an embedded
table is the reverse side of one.** {attribute}`producer <Camera>` is a
foreign key from camera to producer; the grid lists the assignments whose
foreign key {attribute}`cameraProducer <CameraLensMount2CameraProducer>`
points to this producer.

*Where it breaks:* a database knows the reverse side from the foreign key.
The grid does not: the filter of its provider and its context binding must
both name the same attribute, and nothing checks that they agree.

## Common misunderstandings

- **"The selection list stores the text I see."** It stores a reference to
  the record. {ui}`Nikon (1917-07-Now)` is only how the renderer shows it.
- **"I can type into the selection list to search."** The form's dropdown
  offers all records of its provider; it has no search. The renderer's
  search fields ({attribute}`searchFields <EntityRenderer>`) and sort fields
  ({attribute}`sortFields <EntityRenderer>`) are used by the column filters of
  list views and grids, where the user types to find a related record
  ({doc}`showing-data`, marker 5).
- **"The grid shows the producer's lens mounts because it is in the producer
  form."** It shows what its provider delivers. Without the filter
  expression, every producer's form would list all assignments of all
  producers.
- **"Delete in the grid removes the lens mount."** It removes the row's
  record, the assignment. The lens mount {rec}`M42 <CameraLensMount>` stays,
  and other producers keep using it.
- **"Rows I add to a new record are saved at once."** They are pending until
  the parent is saved. Leaving the new producer without {ui}`Submit` drops
  them.
- **"Deleting a row waits for Submit, like adding one."** Deleting a saved
  row is immediate; the dialog says so. Only pending rows (with {ui}`×`) are
  removed without touching the database.

## Check yourself

<details>
<summary>The producer dropdown in a new camera form shows an error instead of producers. What is missing?</summary>

The element's entity provider or entity renderer. An `ENTITY_SELECT` needs
both: the provider for the records, the renderer for their text.
</details>

<details>
<summary>You add a lens mount to a producer that is not saved yet. Where is that assignment stored before you click Submit on the producer?</summary>

Nowhere in the database. It is a pending row, kept by the producer's form.
Submit on the producer saves both, and fills the new producer's id into the
assignment's `cameraProducer` field.
</details>

<details>
<summary>You build a grid of cameras in the producer form. Which two places must name the camera's producer attribute?</summary>

The filter of the grid's provider (keep cameras whose `producer` is the
edited producer) and the add action's context binding (target: the element
of the camera form bound to `producer`, source `ENTITY`).
</details>

## As an administrator

The {doc}`/admin/tutorial` adds a selection list to the camera form in
[step 3](../admin/tutorial.md#step-3-a-data-form) and builds the producer's
grid in [step 7](../admin/tutorial.md#step-7-an-embedded-table-grid).
Filtered selection lists:
[how-to](../admin/howtos.md#filtered-selection-lists); search and sort
fields of renderers:
[how-to](../admin/howtos.md#filters-on-related-entity-columns).


## Under the hood

| Class | Role |
|---|---|
| {cls}`DataFormElement`, {cls}`TableColumn`, {cls}`AddAction`, {cls}`ContextBinding` | the element, its columns, its add action, in memory |
| {cls}`EntitySelectService` | builds the choices of a selection list: provider query, renderer text |
| {cls}`GridDataService` | loads and renders a grid's rows; deletes a row |
| {cls}`DataFormPersistenceService` | checks a form and its pending rows, then saves it: references by id, then pending rows (and theirs) with the parent's id |
| {cls}`FormRendererView` (Flutter) | draws the dropdown and the table, resolves the context binding |
| {cls}`EditorStack`, {cls}`PendingChild` (Flutter) | the path of open forms, rows waiting for their parent |

Step by step, from the click to the database: {doc}`/dev/workflows/forms`
(steps 3, 5 and 6). Filters and sorting in a grid:
{doc}`/dev/workflows/column-filters`.
