---
examples: demo          # {cfg} names come from the demo's configuration
covers:
  cyrodracs:
    - framework/src/main/java/sciens/cyrodracs/appconfig/ViewNode.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/ViewNodeType.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/AppConfigTreeBuilder.java
  cyrodracs_frontend:
    - lib/app/app_view.dart
    - lib/core/models/editor_stack.dart
    - lib/app_config_editor/app_config_service.dart
    - lib/basic/form_renderer_view.dart
    - lib/core/form_controller.dart
  cyrodracs_demo:
    - db/demo.sql
verified:
  cyrodracs: 89c2759
  cyrodracs_frontend: 82e04a7
  cyrodracs_demo: ba534ed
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

*The form {cfg}`employmentForm <DataForm>`, opened with the edit icon on
the row of the employment {rec}`1 <Employment>` (Lena Huber at Donau
Software GmbH) in the list {ui}`Employments` of the demo (schematic). Hover
over a number for a short explanation, click it to jump to its row below.*

| # | On the screen | Comes from | In the example |
|---|---|---|---|
| <span id="marker-1">1</span> | the tree on the left | the **view tree**: the view nodes under the root, and the entries of each `GROUP` indented below it, in the order they are stored | two pages and three groups (folder icon) at the top; a group can hold another group, such as {ui}`Filter examples` in {ui}`Contacts` |
| <span id="marker-2">2</span> | the text of an entry | the view node's {attribute}`label <ViewNode>`; without a label, its code | the view node {cfg}`limits <ViewNode>` reads {ui}`What the framework does not do (yet)` |
| <span id="marker-3">3</span> | the highlighted entry | the view node that was double-clicked last | {cfg}`employments <ViewNode>`: a double-click opened its list |
| <span id="marker-4">4</span> | {ui}`Employments` at the top of the path | the list, still open below the form | a click on it closes the form and shows the list again |
| <span id="marker-5">5</span> | {ui}`Employments #1` | the open form: the view's label and the id of the record | the employment has the id 1; the {ui}`+` button of the list opens an empty form instead |
| <span id="marker-6">6</span> | the fields | the **data form** named in the view node's {attribute}`dataFormRef <ViewNode>` | {cfg}`employmentForm <DataForm>` with the elements `employee`, `employer`, `employerWebsite`, `workplace`, `jobTitle` and four more below |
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

Groups can be nested to any depth: the App tab shows every level.

The demo has two pages at the top ({cfg}`welcome <ViewNode>` and
{cfg}`limits <ViewNode>`, type `STATIC_PAGE`) and three groups,
{ui}`Contacts`, {ui}`Events` and {ui}`Master data`, with 21 lists in all.
The group {ui}`Contacts` holds:

| Group | Code | Label in the tree | Provider | Form |
|---|---|---|---|---|
| {cfg}`grpContacts <ViewNode>` {ui}`Contacts` | {cfg}`aboutContacts <ViewNode>` | {ui}`About contacts` | (a `STATIC_PAGE`) | – |
|   | {cfg}`contacts <ViewNode>` | {ui}`All contacts` | {cfg}`allContacts <EntityProvider>` | {cfg}`contactForm <DataForm>` |
|   | {cfg}`persons <ViewNode>` | {ui}`Persons` | {cfg}`persons <EntityProvider>` | {cfg}`contactForm <DataForm>` |
|   | {cfg}`organisations <ViewNode>` | {ui}`Organisations` | {cfg}`organisations <EntityProvider>` | {cfg}`contactForm <DataForm>` |
|   | {cfg}`addresses <ViewNode>` | {ui}`Addresses` | {cfg}`allAddresses <EntityProvider>` | {cfg}`addressForm <DataForm>` |
|   | {cfg}`employments <ViewNode>` | {ui}`Employments` | {cfg}`allEmployments <EntityProvider>` | {cfg}`employmentForm <DataForm>` |
|   | {cfg}`contactOverview <ViewNode>` | {ui}`Contact overview` | {cfg}`allContacts <EntityProvider>` | {cfg}`contactOverviewForm <DataForm>` (display elements, see {doc}`building-a-form`) |
| {cfg}`grpContactFilters <ViewNode>` {ui}`Filter examples` | {cfg}`newsletter <ViewNode>` | {ui}`Newsletter readers` | {cfg}`newsletterReaders <EntityProvider>` | {cfg}`contactForm <DataForm>` |
|   | {cfg}`germanSpeaking <ViewNode>` | {ui}`German-speaking addresses` | {cfg}`germanSpeaking <EntityProvider>` | {cfg}`addressForm <DataForm>` |
|   | … five more filtered lists | | | |

The code and the label can differ: {cfg}`contacts <ViewNode>` reads
{ui}`All contacts`, {cfg}`newsletter <ViewNode>` reads
{ui}`Newsletter readers`. Seven lists show different selections of
contacts, and all seven open the same form {cfg}`contactForm <DataForm>`
(an eighth, {ui}`Contact overview`, opens its own form of display elements).
The group {cfg}`grpEvents <ViewNode>` reads {ui}`Events`, like the list
{cfg}`events <ViewNode>` inside it, and both filter groups read
{ui}`Filter examples`: labels may repeat, codes may not.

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
:focus: ViewNode:contacts, ViewNode:persons, ViewNode:organisations, ViewNode:newsletter
:depth: 1
:caption: Four of the contact lists: each has its own provider, all four open the form contactForm. Generated from the demo's configuration.
:alt: Diagram: the view nodes contacts, persons, organisations and newsletter each refer to their own entity provider and all refer to the data form contactForm.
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
- the **{ui}`+` button** above the list opens it for a new record, with the
  entity's default values.

Both use the form named in the view node's {attribute}`dataFormRef <ViewNode>`.
{attribute}`allowAdd <ViewNode>` `false` hides only the {ui}`+` button
(checkbox {ui}`Allow add`): on a filtered list such as {cfg}`newsletter <ViewNode>`
a new record would not match the filter, so the list offers editing only.
A list without a form has neither: it can be viewed and rows can be
deleted, but not edited or added. A record that other records still
point to, such as a country that addresses name, is never deleted: a dialog
{ui}`Not deleted` names the referring records. Because the list names the
form, and not the other way round, one form can serve many lists.

A form can also be opened from inside another form: a table of related
records in a form (a grid) opens its own form for a row. In the demo,
the grid of addresses in the form {cfg}`contactForm <DataForm>` opens
{cfg}`addressForm <DataForm>`, named in the grid's
{attribute}`dataFormRef <DataFormElement>` just as a list names its form.
A grid that is not editable is read-only: it only shows its rows.
Grids are explained on the form pages.

## Forms open on top of the list

An opened form takes the place of the table, but the list stays open below
it. The **path** above the form shows what is open, from the bottom up:

```text
▶ All contacts              ← the list (click to go back to it)
   ● All contacts #11       ← the form for the record with id 11
      ● Address             ← (only from a grid) a form opened from that form
```

This pile of open forms is the **editor stack** ({cls}`EditorStack`); each
form on it is one **editor frame** ({cls}`EditorFrame`). The employment
form has no grid, so its path has two levels; the contact form
{cfg}`contactForm <DataForm>` can have a third, named after the row form's
label ({ui}`Address`).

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
- **"Every list needs its own form."** {cfg}`contacts <ViewNode>`,
  {cfg}`persons <ViewNode>`, {cfg}`organisations <ViewNode>` and four
  filtered lists all use {cfg}`contactForm <DataForm>`. A change to that
  form shows up in all seven.
- **"The label and the code are the same thing."** The label is screen text
  and can be changed freely. The code is the view node's name in the
  configuration.
- **"A double-click on a group opens its entries."** A group's entries are
  always visible below it; the double-click does nothing.

## Check yourself

<details>
<summary>You built a new list. Its rows have a delete icon, but no edit icon, and there is no <em>+</em> button. What is missing?</summary>

The view node has no {attribute}`dataFormRef <ViewNode>`. Set it to the
form that edits these records, for example {cfg}`contactForm <DataForm>`
for a list of contacts. The form itself needs no tree entry.
</details>

<details>
<summary>You edit a contact from the list <em>Persons</em>. What does the path above the form show?</summary>

{ui}`Persons` as the list, and below it {ui}`Persons #` followed by the
record's id. The form is the same {cfg}`contactForm <DataForm>` as in the
{ui}`All contacts` list; only the label comes from the view node you
started from.
</details>

<details>
<summary>You want a folder "Contacts by country" with the lists Austrians, Germans and Swiss inside. How is it built?</summary>

A view node of type `GROUP` with the label {val}`Contacts by country`, and
the three list view nodes as its {attribute}`children <ViewNode>` instead of
directly under the root. Group plus children are two levels; the demo's
{ui}`Filter examples` inside {ui}`Contacts` use three, and any depth is
shown.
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
| {cls}`FormController` (Flutter) | what one open form holds (values, changes, messages), kept by its editor frame while a form opened from its table is on top |
| {cls}`FormRendererView` (Flutter) | draws a form and saves it |

How the view tree reaches the screen: {doc}`/dev/workflows/app-start`. From
the double-click to the rows: {doc}`/dev/workflows/list-view`. Opening,
editing and saving a form: {doc}`/dev/workflows/forms`.
