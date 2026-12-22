---
covers:
  cyrodracs:
    - framework/src/main/java/sciens/cyrodracs/appconfig/ViewNode.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/ViewNodeType.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/AppConfigTreeBuilder.java
  cyrodracs_frontend:
    - lib/app/app_view.dart
    - lib/models/editor_stack.dart
    - lib/app_config_editor/app_config_service.dart
    - lib/basic/form_renderer_view.dart
verified:
  cyrodracs: a21191c
  cyrodracs_frontend: e326686
---

# 2. Screens and navigation

**In one sentence:** the tree on the left of the {ui}`App` tab is the
**view tree**, made of **view nodes** ({cls}`ViewNode`); a view node of type
`ENTITY_LIST` opens a **list view**, and from a list's rows you open a
**data form** ({cls}`DataForm`), which edits one record and therefore has no
entry in the tree of its own.

## What you see, and where it comes from

```{raw} html
:file: ../diagrams/screens-form-on-list.svg
```

*The form {cfg}`camera <DataForm>`, opened with the edit icon on the row
{rec}`Nikon D1 <Camera>` of the list {ui}`Nikon` (schematic). Hover over a
number for a short explanation, click it to jump to its row below.*

| # | On the screen | Comes from | In the example |
|---|---|---|---|
| <span id="marker-1">1</span> | the tree on the left | the **view tree**: the view nodes under the root, and the entries of each `GROUP` indented below it, in the order they are stored | four groups (folder icon) with ten entries of type `ENTITY_LIST` (list icon) |
| <span id="marker-2">2</span> | the text of an entry | the view node's {attribute}`label <ViewNode>`; without a label, its code | the view node {cfg}`lensMountMappings <ViewNode>` reads {ui}`Lens Mount Assignments` |
| <span id="marker-3">3</span> | the highlighted entry | the view node that was double-clicked last | {cfg}`Nikon <ViewNode>`: a double-click opened its list |
| <span id="marker-4">4</span> | {ui}`Nikon` at the top of the path | the list, still open below the form | a click on it closes the form and shows the list again |
| <span id="marker-5">5</span> | {ui}`Nikon #132` | the open form: the view's label and the id of the record | the record {rec}`Nikon D1 <Camera>` has the id 132; the {ui}`+` button of a list opens an empty form instead (the list {cfg}`Nikon <ViewNode>` has none, see below) |
| <span id="marker-6">6</span> | the fields | the **data form** named in the view node's {attribute}`dataFormRef <ViewNode>` | {cfg}`camera <DataForm>` with the elements `name`, `cameraProducer`, `cameraLensMount2CameraProducer`, `releaseYear` |
| <span id="marker-7">7</span> | {ui}`Submit` | the form | saves the record, closes the form and loads the list again |

The list itself (columns, filters, paging) is explained on {doc}`showing-data`.

## The view tree

Each entry in the tree is one view node. Its {attribute}`type <ViewNode>`
(enum {cls}`ViewNodeType`) decides what a double-click does:

| Type | Icon | Double-click | Fields it uses |
|---|---|---|---|
| `ENTITY_LIST` | list | opens a list on the right | {attribute}`entityProviderRef <ViewNode>`, {attribute}`tableColumns <ViewNode>`, {attribute}`dataFormRef <ViewNode>` |
| `GROUP` | folder | nothing; it only holds other entries | {attribute}`children <ViewNode>` |
| `STATIC_PAGE` | list | shows the label as a heading and {attribute}`content <ViewNode>` as plain text | {attribute}`content <ViewNode>` |

The type is mandatory: a view node without one is not shown in the App tab
(nor are its children), and the {ui}`Config issues` tab of the Admin tab
lists it. Every type has a {attribute}`code <ViewNode>` and a
{attribute}`label <ViewNode>`. The **code** identifies the view node and is
unique in the whole tree, at every level; the list asks the backend for its
rows by this code. The **label** is only the text
in the tree, in the path above a form and in the list's header.

The entries of a `GROUP` are shown indented below it. Groups are always
expanded; there is no collapsing. Children of a view node of another type are
not shown.

```{known-issue}
The App tab receives five levels of the view tree. Entries nested deeper
are not shown.
```

The camera catalog puts its ten lists into four groups:

| Group | Code | Label in the tree | Provider | Form |
|---|---|---|---|---|
| {cfg}`grpLenses <ViewNode>` {ui}`Lenses` | {cfg}`lenses <ViewNode>` | {ui}`Lenses` | {cfg}`lensesByProducer <EntityProvider>` | {cfg}`lensForm <DataForm>` |
|   | {cfg}`lensModels <ViewNode>` | {ui}`Lens Models` | {cfg}`lensModelsByProducer <EntityProvider>` | {cfg}`lensModelForm <DataForm>` |
| {cfg}`grpMounts <ViewNode>` {ui}`Mounts and shutters` | {cfg}`cameraLensMounts <ViewNode>` | {ui}`Camera Lens Mounts` | {cfg}`allCameraLensMounts <EntityProvider>` | {cfg}`cameraLensMount <DataForm>` |
|   | {cfg}`lensMountMappings <ViewNode>` | {ui}`Lens Mount Assignments` | {cfg}`allLensMountMappings <EntityProvider>` | {cfg}`lensMountMappingForm <DataForm>` |
| {cfg}`grpCompanies <ViewNode>` {ui}`Companies` | {cfg}`companies <ViewNode>` | {ui}`Companies` | {cfg}`companiesByName <EntityProvider>` | {cfg}`companyForm <DataForm>` |
|   | {cfg}`cameraProducers <ViewNode>` | {ui}`CameraProducers` | {cfg}`cameraProducers <EntityProvider>` | {cfg}`cameraProducer <DataForm>` |
| {cfg}`grpCameras <ViewNode>` {ui}`Cameras` | {cfg}`cameras <ViewNode>` | {ui}`Cameras` | {cfg}`cameras <EntityProvider>` | {cfg}`camera <DataForm>` |
|   | {cfg}`Nikon <ViewNode>` | {ui}`Nikon` | {cfg}`nikonCameras <EntityProvider>` | {cfg}`camera <DataForm>` |
|   | {cfg}`Minolta <ViewNode>` | {ui}`Minolta` | {cfg}`minoltaCameras <EntityProvider>` | {cfg}`camera <DataForm>` |
|   | {cfg}`chinonCameras <ViewNode>` | {ui}`Chinon Cameras` | {cfg}`chinonCameras <EntityProvider>` | {cfg}`camera <DataForm>` |

The code and the label can differ: {cfg}`cameras <ViewNode>` reads
{ui}`Cameras`, {cfg}`Nikon <ViewNode>` reads {ui}`Nikon`. Four lists show
different selections of cameras, and all four open the same form
{cfg}`camera <DataForm>`.
The group {cfg}`grpLenses <ViewNode>` reads {ui}`Lenses`, like the list
{cfg}`lenses <ViewNode>` inside it: labels may repeat, codes may not.

The {ui}`App` tab loads the view tree each time it is selected, so a view
node added or changed in the config editor shows up when you return to it;
if the configuration changed, a list shown without an open form is loaded
again with it. Open forms stay open, with the values typed so far, while
another tab is shown. If the configuration changed meanwhile, a notice
{ui}`The configuration has changed.` appears above them and offers
{ui}`Reload form`, which rebuilds the forms from the new configuration and
keeps the values typed so far.

## List view and form

```{config-map}
:focus: ViewNode:cameras, ViewNode:Nikon, ViewNode:Minolta, ViewNode:chinonCameras
:depth: 1
:caption: The four camera lists: each has its own provider, all four open the form camera. Generated from the real configuration.
:alt: Diagram: the view nodes cameras, Nikon, Minolta and chinonCameras each refer to their own entity provider and all refer to the data form camera.
```

**A list view shows many records; a form edits one.** That is the whole
difference, and it explains where each one lives:

- A **list view** is a view node of type `ENTITY_LIST`. It sits in the view
  tree, because it can be opened without any further information: the
  provider says which records, the columns say how
  ({doc}`showing-data`).
- A **data form** lives in the configuration's {attribute}`dataForms <AppConfig>`,
  not in the view tree. To open it, the screen must know *which* record to
  edit, or that a new one is to be created. Only a list row knows that.

So a form is opened from a list:

- the **edit icon** {ui}`✎` in a row opens the form with that record,
- the **{ui}`+` button** above the list opens it empty, for a new record.

Both use the form named in the view node's {attribute}`dataFormRef <ViewNode>`.
{attribute}`allowAdd <ViewNode>` `false` hides only the {ui}`+` button
(checkbox {ui}`Allow add`): on a filtered list such as {cfg}`Nikon <ViewNode>`
a new record would not match the filter, so the list offers editing only.
A list without a form has neither: it can be viewed and rows can be
deleted, but not edited or added. A record that other records still
point to, such as a producer that cameras name, is never deleted: a dialog
{ui}`Not deleted` names the referring records. Because the list names the
form, and not the other way round, one form can serve many lists.

A form can also be opened from inside another form: a table of related
records in a form (a grid) opens its own form for a row. In the camera
catalog, the grid in the form {cfg}`cameraProducer <DataForm>` opens
{cfg}`lensMountMappingForm <DataForm>`, named in the grid's
{attribute}`dataFormRef <DataFormElement>` just as a list names its form.
A grid that is not editable is read-only: it only shows its rows.
Grids are explained on the form pages.

## Forms open on top of the list

An opened form takes the place of the table, but the list stays open below
it. The **path** above the form shows what is open, from the bottom up:

```text
▶ Nikon                     ← the list (click to go back to it)
   ● Nikon #132             ← the form for the record with id 132
      ● LensMount Assignment  ← (only from a grid) a form opened from that form
```

This pile of open forms is the **editor stack** ({cls}`EditorStack`); each
form on it is one **editor frame** ({cls}`EditorFrame`). The camera form has
no grid, so its path has two levels; the producer form
{cfg}`cameraProducer <DataForm>` can have a third.

- **Submit** saves the record and closes the form. When the last form
  closes, the list loads its rows again, so the change is visible. A form
  that was opened from a grid while its parent record is still new does not
  save at once: its row is kept and saved together with the parent.
- **Going back without saving**: click an entry higher up in the path. If a
  form holds unsaved changes, you are asked {ui}`You have unsaved changes. Discard and go back?`
  first. There is no separate Cancel button.
- **Another tree entry**: a double-click on another list closes all open
  forms and opens that list. If a form holds unsaved changes, you are asked
  first, as above.

## Common misunderstandings

- **"A form needs its own tree entry to be reachable."** It is reached from
  the lists that name it. There is no view node type for forms; the types
  are `ENTITY_LIST`, `GROUP` and `STATIC_PAGE`.
- **"Every list needs its own form."** {cfg}`cameras <ViewNode>`,
  {cfg}`Nikon <ViewNode>`, {cfg}`Minolta <ViewNode>` and
  {cfg}`chinonCameras <ViewNode>` all use {cfg}`camera <DataForm>`. A change
  to that form shows up in all four.
- **"The label and the code are the same thing."** The label is screen text
  and can be changed freely. The code is the view node's name in the
  configuration.
- **"A double-click on a group opens its entries."** A group's entries are
  always visible below it; the double-click does nothing.

## Check yourself

<details>
<summary>You built a new list. Its rows have a delete icon, but no edit icon, and there is no <em>+</em> button. What is missing?</summary>

The view node has no {attribute}`dataFormRef <ViewNode>`. Set it to the
form that edits these records, for example {cfg}`camera <DataForm>` for a
list of cameras. The form itself needs no tree entry.
</details>

<details>
<summary>You edit a camera from the list <em>Minolta</em>. What does the path above the form show?</summary>

{ui}`Minolta` as the list, and below it {ui}`Minolta #` followed by the
record's id. The form is the same {cfg}`camera <DataForm>` as in the
{ui}`Nikon` list; only the label comes from the view node you started from.
</details>

<details>
<summary>You want a folder "Cameras by producer" with the lists Nikon, Minolta and Chinon Cameras inside. How is it built?</summary>

A view node of type `GROUP` with the label {val}`Cameras by producer`, and
the three list view nodes as its {attribute}`children <ViewNode>` instead of
directly under the root. Group plus children are two levels, well within the
five levels the App tab shows.
</details>

## As an administrator

The {doc}`/admin/tutorial` builds a list view with its tree entry in
[step 4](../admin/tutorial.md#step-4-a-list-view), tries it out, including
the form, in [step 5](../admin/tutorial.md#step-5-try-it), copies it into a
second list in [step 6](../admin/tutorial.md#step-6-a-filtered-list) and opens
a form from inside a form in
[step 7](../admin/tutorial.md#step-7-an-embedded-table-grid). View nodes are
added under `viewTree` in the config editor
([the config editor in two minutes](../admin/tutorial.md#the-config-editor-in-two-minutes));
a `GROUP` gets a `children` collection for its entries. Entries appear in
the order they were created ([good to know](../admin/tutorial.md#good-to-know)).

## Under the hood

| Class | Role |
|---|---|
| {cls}`ViewNode`, {cls}`ViewNodeType` | a tree entry and its kind, in memory |
| {cls}`AppConfigTreeBuilder` | builds the view tree from the stored rows |
| {cls}`AppConfigService` (Flutter) | fetches the configuration, including the view tree |
| {cls}`AppView` (Flutter) | the tree, the list, opening and closing forms, the path; keeps them while another tab is shown and reloads the tree on return |
| {cls}`EditorStack`, {cls}`EditorFrame` (Flutter) | the open forms on top of the list |
| {cls}`FormRendererView` (Flutter) | draws a form and saves it |

How the view tree reaches the screen: {doc}`/dev/workflows/app-start`. From
the double-click to the rows: {doc}`/dev/workflows/list-view`. Opening,
editing and saving a form: {doc}`/dev/workflows/forms`.
