---
examples: demo          # {cfg} names come from the demo's configuration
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
  cyrodracs_demo:
    - db/demo.sql
    - src/main/java/demo/model/Contact.java
verified:
  cyrodracs: 89c2759
  cyrodracs_frontend: 82e04a7
  cyrodracs_demo: ba534ed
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

*The list {ui}`Persons` in the {ui}`App` tab of the demo (schematic). Hover
over a number for a short explanation, click it to jump to its row below.*

| # | On the screen | Comes from | In the example |
|---|---|---|---|
| <span id="marker-1">1</span> | the entry {ui}`Persons` in the tree | the **view node** | {cfg}`persons <ViewNode>`, type `ENTITY_LIST`, label {ui}`Persons`; a double-click on the entry opens the list |
| <span id="marker-2">2</span> | which rows appear | the **entity provider** named by the view | {cfg}`persons <EntityProvider>`: entity type `CONTACT`, filter {attribute}`kind <Contact>` `EQUALS` {val}`PERSON`, sorted by last name, then first name |
| <span id="marker-3">3</span> | the columns {ui}`Last name` … {ui}`Nationality` | the **table columns** of the view node | attribute {attribute}`lastName <Contact>` → header {ui}`Last name`, …, attribute {attribute}`nationality <Contact>` → header {ui}`Nationality` |
| <span id="marker-4">4</span> | the text in the {ui}`Nationality` column | the **entity renderer** of that column | {cfg}`countryCaption <EntityRenderer>` turns the record {rec}`Austria <Country>` into the text {ui}`Austria (AT)` |
| <span id="marker-5">5</span> | the filter inputs under the headers | automatic, from the type of the column's attribute | under {ui}`Last name` a text box ({attribute}`lastName <Contact>` is text); under {ui}`Nationality` a search picker that offers matching countries ({attribute}`nationality <Contact>` holds a {cls}`Country` record) |
| <span id="marker-6">6</span> | edit {ui}`✎` (and add {ui}`+` above lists that allow it) | the view's **data form** | {cfg}`contactForm <DataForm>`, named in the field {attribute}`dataFormRef <ViewNode>` of the view node; this view has no {ui}`+`: its {attribute}`allowAdd <ViewNode>` is `false`, because the form could save a new contact as an organisation, which this list would not show |
| <span id="marker-7">7</span> | count and paging | automatic | the number of matching records, {codeval}`10 <cyrodracs_frontend/lib/app/app_view.dart _pageSize>` per page |

Only 1–4 and 6 are configured. Filtering, sorting by a click on a header,
counting and paging come for free with every list. A text filter matches
the typed text anywhere in the value, character for character: `%` and `_`
are ordinary characters, not wildcards. A click on the header of a column
that shows a related record, such as {ui}`Nationality`, sorts by the text
shown: by the sort fields of the column's renderer
({cfg}`countryCaption <EntityRenderer>` sorts by `name`); a renderer
without sort fields sorts by the attributes its template shows, in their
order ({cfg}`eventWithOrganiser <EntityRenderer>` in the {ui}`Event` column
of the list {ui}`Registrations`,
`{{series.name}} · {{year}} ({{series.organiser.name}})`: by `series.name`,
then `year`, then `series.organiser.name`).

## Three questions, three building blocks

```{config-map}
:focus: ViewNode:persons
:depth: 1
:caption: The building blocks behind the Persons list, generated from the demo's configuration.
:alt: Diagram: view persons shows rows of provider persons, formats its Nationality column with renderer countryCaption, and opens form contactForm for editing.
```

**Which records? — the entity provider.** A provider names an entity type
and, optionally, a filter and a sort order. {cfg}`persons <EntityProvider>`
selects all records of type `CONTACT` (class {cls}`Contact`) whose kind is
`PERSON`, not `ORGANISATION`. A provider knows nothing about columns or
screens. A list view uses only the provider's fixed conditions; a filter
that depends on an expression is ignored there, because it needs a record
being edited (see {doc}`dynamic-forms`).

**Which columns? — the view node.** The view node {cfg}`persons <ViewNode>`
names its provider and lists its columns ({cls}`TableColumn`). Each column has
a {attribute}`key <TableColumn>`, the attribute to show ({attribute}`lastName <Contact>` or {attribute}`nationality <Contact>`), and a header text.

**How does a related record read? — the entity renderer.** The attribute
{attribute}`nationality <Contact>` does not hold text but a whole record:
the country {rec}`Austria <Country>`. A renderer turns such a record into
text with a template that names the record's attributes:

```text
{{name}} ({{code}})
        ↓
   Austria (AT)
```

A template can also reach further, through a dot path, and show a part only
when it is there: {cfg}`addressCaption <EntityRenderer>` reads
`{{street}}, {{postalCode}} {{city}}{{#country}} ({{country.code}}){{/country}}`,
so an address in Vienna reads {ui}`Donaulände 15, 1020 Wien (AT)`.
The template works on the record itself and gives the same text wherever
the record appears (a list, a table, a selection list, a column filter);
names with `&` or `'` show as they are.

Plain values like a name or a year need no renderer. A yes/no value shows
as {ui}`✓` when it is true and as an empty cell when it is false, in every
list and every table of a form: the list {ui}`All contacts` shows
{attribute}`active <Contact>` this way, in its column {ui}`Active`.

## One provider, many uses

Because building blocks refer to each other by name, one provider or renderer
can serve several places. The provider {cfg}`persons <EntityProvider>`
delivers the rows of the list {ui}`Persons` **and** the choices of the
employee selection list in the form {cfg}`employmentForm <DataForm>`. The
renderer {cfg}`countryCaption <EntityRenderer>` formats the
{ui}`Nationality` and {ui}`Country` columns of several lists **and** the
entries of the nationality selection list in {cfg}`contactForm <DataForm>`.

## An analogy, and where it breaks

If you know databases: **a provider is like a saved query or an SQL view** —
`FROM Contact WHERE kind = 'PERSON' ORDER BY lastName, firstName`.

*Where it breaks:* a query also chooses the columns (`SELECT lastName, …`). A
provider does not; the columns belong to the view node. That is what lets one
provider feed a table with columns and a selection list without any.

## Common misunderstandings

- **"The provider decides what the table shows."** It decides only *which
  records*. The columns {ui}`Last name` … {ui}`Nationality` are part of the
  view node {cfg}`persons <ViewNode>`. The same provider could feed a second
  list with other columns.
- **"The Nationality column contains text."** It contains the country
  *record* {rec}`Austria <Country>`. On its own, the list can only show
  that record's database id: the cell would read {ui}`14`. Only the renderer
  {cfg}`countryCaption <EntityRenderer>` makes it read {ui}`Austria (AT)`.
- **"A user filter can show more than the provider allows."** Filters typed
  into the column headers are combined with the provider's filter (AND). In
  the {ui}`Persons` list no column filter can bring up an organisation.

## Check yourself

<details>
<summary>You built a new list of addresses. The <em>Country</em> column shows 14, 83, 215 instead of names. What is missing?</summary>

The column has no entity renderer. Set its `entityRendererRef`, for example
to `countryCaption`.
</details>

<details>
<summary>You want a list "Swiss contacts". Which building blocks do you need to create, and which can you reuse?</summary>

Create a provider (type `CONTACT`, filter {attribute}`nationality.code <Contact>` `EQUALS` {val}`CH`) and a
view node naming it, with columns. Reuse the renderer `countryCaption`
for the *Nationality* column and the form `contactForm` for editing. The
existing list *German-speaking addresses* is built the same way, with a
filter on {attribute}`country.code <Address>`.
</details>

## As an administrator

The {doc}`/admin/tutorial` creates these building blocks in the config
editor: a renderer in
[step 1](../admin/tutorial.md#step-1-an-entity-renderer), providers in
[step 2](../admin/tutorial.md#step-2-entity-providers), a list view in
[step 4](../admin/tutorial.md#step-4-a-list-view) and a filtered list in
[step 6](../admin/tutorial.md#step-6-a-filtered-list). Column settings:
[how-to](../admin/howtos.md#column-settings). To try the list, start the
demo ({doc}`/admin/setup`) and open {ui}`Contacts` › {ui}`Persons`.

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
