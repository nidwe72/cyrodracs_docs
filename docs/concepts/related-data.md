---
examples: demo          # {cfg} names come from the demo's configuration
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
    - lib/core/models/editor_stack.dart
    - lib/core/models/data_form_element.dart
    - lib/widgets/filters/entity_ref_filter_input.dart
    - lib/app_config_editor/app_config_detail_panel.dart
  cyrodracs_demo:
    - db/demo.sql
    - src/main/java/demo/model/Contact.java
    - src/main/java/demo/model/Address.java
    - src/main/java/demo/model/Employment.java
verified:
  cyrodracs: 5350db1
  cyrodracs_frontend: fee6982
  cyrodracs_demo: 83b4efd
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

The contact form with its embedded table of the contact's addresses:

```{raw} html
:file: ../diagrams/related-contact-form.svg
```

*The form {cfg}`contactForm <DataForm>` editing the organisation
{rec}`Donau Software GmbH <Contact>`, opened from the list {ui}`All contacts`
(schematic; the form goes on below with more fields and tables). Hover over
a number for a short explanation, click it to jump to its row below.*

| # | On the screen | Comes from | In the example |
|---|---|---|---|
| <span id="marker-1">1</span> | the panel {ui}`addresses` | a form element of type `GRID` | {cfg}`addresses <DataFormElement>` of the form {cfg}`contactForm <DataForm>`; like every form element, its code is its label |
| <span id="marker-2">2</span> | which rows appear | the element's **parent reference** ({attribute}`parentReference <DataFormElement>`): only the children of the edited record; an optional **entity provider** ({attribute}`entityProviderRef <DataFormElement>`) adds sort and filters | parent reference {attribute}`contact <Address>`: only the addresses of Donau Software GmbH; the provider {cfg}`allAddresses <EntityProvider>` only sorts them by {attribute}`city <Address>` |
| <span id="marker-3">3</span> | the columns {ui}`Type`, {ui}`Street`, {ui}`City`, {ui}`Country`, {ui}`From`, {ui}`To` | the **grid columns** of the element | for example {cfg}`col_city <GridTableColumn>` (key {attribute}`city <Address>`) and {cfg}`col_country <GridTableColumn>` (key {attribute}`country <Address>`, renderer {cfg}`countryCaption <EntityRenderer>`: {ui}`Austria (AT)`) |
| <span id="marker-4">4</span> | add {ui}`+` | the element's **row form** ({attribute}`dataFormRef <DataFormElement>`), shown while {attribute}`allowAdd <DataFormElement>` is not `false` | opens the form {cfg}`addressForm <DataForm>` for a new row, titled {ui}`New Address` after the form's {attribute}`label <DataForm>` |
| <span id="marker-5">5</span> | edit {ui}`✎` in each row | the same row form | opens {cfg}`addressForm <DataForm>` with the record of that row |
| <span id="marker-6">6</span> | delete {ui}`🗑` in each row | automatic | after the question {ui}`Delete row`, deletes the row's record, here an {cls}`Address`, from the database at once, not on {ui}`Submit`; the contact itself stays |
| <span id="marker-7">7</span> | the path above the form | automatic: the **editor stack** | {ui}`All contacts` › {ui}`All contacts #9`; a form opened from the table adds a third line, a click on a line goes back to it |
| <span id="marker-8">8</span> | {ui}`Submit` | automatic | saves the contact, together with table rows added while the contact was still new (see *Pending rows* below) |

Only 1–5 are configured. Row count, column filters, sorting by a click on a
header and the delete button come with every embedded table that is
editable (see *A read-only table* below).

### Why the table needs a parent reference

A contact has *many* addresses. The addresses are records of their own
({cls}`Address`), each with the attribute {attribute}`contact <Address>`.
The contact itself has no attribute that lists them. So a grid has no data
binding: it does not fill an attribute of the edited record. Instead it
names the attribute of the *rows* that points back to that record, once,
as its parent reference.

### The shortest configuration

For a table of children with {ui}`+` and {ui}`✎`, the grid element needs
four settings. The contact form's table of phone numbers,
{cfg}`phones <DataFormElement>`, has exactly these:

| Setting | In the example | What it does |
|---|---|---|
| type `GRID` | {cfg}`phones <DataFormElement>` | a table inside the form |
| {attribute}`dataFormRef <DataFormElement>`, the row form | {cfg}`phoneNumberForm <DataForm>` | the form {ui}`+` and {ui}`✎` open; its entity says what the rows are |
| {attribute}`parentReference <DataFormElement>` | {attribute}`contact <PhoneNumber>` | only the edited record's children; links new rows to it |
| {attribute}`tableColumns <DataFormElement>` | {cfg}`col_number <GridTableColumn>`, … | what each row shows |

No entity provider, no filter expression, no context binding. This one
parent reference is used for reading and for writing:

- *Reading:* without a provider, the rows are the records of the row
  form's entity (here `PHONE_NUMBER`), sorted by id, and the parent
  reference keeps those whose {attribute}`contact <PhoneNumber>` is the
  contact being edited. A contact that is not saved yet has no saved rows.
- *Writing:* a row added with {ui}`+` (or changed with {ui}`✎`) gets the
  contact being edited as its {attribute}`contact <PhoneNumber>`. The
  server sets it on save; a value sent by the browser for that attribute
  is ignored.
- *The row form:* its element bound to the parent reference, here
  {cfg}`contact <DataFormElement>` of {cfg}`phoneNumberForm <DataForm>`
  (an ordinary selection list), is shown **locked**, as text with the
  parent's name. So a click on {ui}`+` while editing
  {rec}`Donau Software GmbH <Contact>` opens the row form with
  {ui}`contact` showing Donau Software GmbH, and the user only enters the
  number. The row form needs no lock setting for this, and does not even
  need such an element: the server sets the parent either way. Opened from
  somewhere else, a row form offers that field as a normal choice: the
  address form, opened from the list {ui}`Addresses`, lets the user pick
  its {ui}`contact`.

### What the address table adds

```{config-map}
:focus: DataForm:contactForm
:depth: 1
:caption: The form contactForm and what its elements refer to, among them the grid addresses, generated from the real configuration.
:alt: Diagram: form contactForm with its elements; the grid element addresses takes its rows from provider allAddresses, formats its Country column with renderer countryCaption and opens form addressForm to add rows; further grids open phoneNumberForm, employmentForm, contactForm, eventSeriesForm and contactTagForm.
```

The grid {cfg}`addresses <DataFormElement>` has two refinements on top of
the shortest configuration:

- **A provider, for the sort.** {cfg}`allAddresses <EntityProvider>`
  (entity `ADDRESS`, no filter) sorts the rows by {attribute}`city <Address>`.
  Without it the table would show the same rows, sorted by id.
- **A label for the row form.** {cfg}`addressForm <DataForm>` has the
  {attribute}`label <DataForm>` {val}`Address`: the tooltip of {ui}`+`
  reads {ui}`Add Address` and the path above a new row's form
  {ui}`New Address`. Without a label the form's code is used.

### Refinements

**An entity provider** ({attribute}`entityProviderRef <DataFormElement>`)
is for a sort, an extra filter, or rows that are not children. Its fixed
conditions and filter expression are combined with the parent reference:
both must hold. (Expressions: {doc}`dynamic-forms`.) Provider and row form
must name the same entity type. Without a parent reference the table shows
all rows of the provider, in every record's form.

**{attribute}`allowAdd <DataFormElement>` = `false`** (checkbox
{ui}`Allow add` unchecked) hides {ui}`+` and keeps {ui}`✎`. The contact
form's table {cfg}`members <DataFormElement>` (the organisations that are
part of this one) is set up so: a member is edited from its row, but made
a member in its own form. Without a row form the table has neither: it
only shows rows and lets the user delete them.

**A read-only table**: a grid whose {attribute}`editable <DataFormElement>`
is off (checkbox {ui}`Editable` unchecked) has no {ui}`+`, no {ui}`✎` and no
delete icon; it only shows its rows, and the backend refuses a delete or a
new row sent for it. A new element starts as not editable, so a new table
is read-only until {ui}`Editable` is ticked. Examples: the contact form's
{cfg}`registrations <DataFormElement>` lists the events a person registered
for, which are added in the list {ui}`Registrations`; the address form's
{cfg}`employees <DataFormElement>` lists the employments at that address,
which are added in the employment form.

**A dotted parent reference** such as `workplace.contact` reaches records
one step further away: a table of employments with this parent reference
would list, in an organisation's form, the employments at any of its
addresses. Such a table can only show rows: a new row cannot be linked
through a dotted path, so it needs {attribute}`allowAdd <DataFormElement>`
= `false` or no row form. (The demo has no such table.)

**Context bindings** ({cls}`ContextBinding`) hang on a grid and name
elements of its row form. They are reserved for pre-filling other fields
of a new row from the parent; no source does anything yet. A binding with
source `ENTITY` (once the way to link a new row) is reported by the
configuration check, and so is a binding that fills the parent reference
itself.

**The columns.** Grid columns ({cls}`TableColumn` in memory, stored as
`GridTableColumn`) work like the columns of a list view: a key (the
attribute to show, a dot follows a reference), a header text and, for a
related record, a renderer. In the contact form's table
{cfg}`staff <DataFormElement>` (the employments of an organisation), the
column {ui}`Nationality` shows
{attribute}`employee.nationality <Employment>`, the country of the person
employed, through {cfg}`countryCaption <EntityRenderer>`
(`{{name}} ({{code}})`). Unlike a list view, a grid loads all its rows at
once, without paging. Clicking the header of a related-record column (such
as {ui}`Country`) sorts by the text shown: by the sort fields of the
column's renderer ({cfg}`countryCaption <EntityRenderer>` sorts by `name`);
a renderer without sort fields sorts by the attributes its template shows,
in their order.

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
After {ui}`Delete`, the row's record is gone at once; leaving the contact
without {ui}`Submit` does not bring it back. A row that other records
still point to is not deleted: the message
{ui}`Could not delete the row: …` names them by type, count and first ids,
and the row stays. The address {rec}`Annenstraße 10, Graz <Address>` in the
picture is the workplace of two employments, so its delete ends with
{ui}`Cannot delete Address 10: still referenced by 2 Employment (3, 4).`
The same holds for any other error. After a delete the form evaluates the
table's visibility rule again: a table that is shown only while it has rows
disappears with its last row.

### Pending rows: adding to a record that is not saved yet

A new contact has no id, so a new row cannot point to it yet. The
framework handles this case without extra configuration:

1. In the row's form, the locked parent field shows {ui}`(will be assigned on save)`.
2. {ui}`Submit` in the row's form does **not** save. It checks the row's
   validity rules (without the contact, which does not exist yet), and
   then keeps the values on the contact's form as a **pending row**
   ({cls}`PendingChild`).
3. The table shows pending rows in italics, the first with the badge
   {ui}`pending`, with a remove button {ui}`×` instead of edit and delete.
   An empty table of a new record says {ui}`No entries yet. Use + to add.`
4. {ui}`Submit` on the contact sends the contact and all pending rows in
   one request, after the form has checked them once more; a row that
   breaks a rule now (with the contact) is named under the table, as in
   {ui}`Row 1: field 'to': …`. The backend first checks the selected values
   of the contact and of every pending row against their filter
   expressions, then saves the contact, sets each row's parent reference
   ({attribute}`contact <Address>`) to it and saves the rows, all in one
   transaction: if one row fails (for example the same tag twice in the
   table {cfg}`tags <DataFormElement>`), nothing is saved, and the pending
   rows stay for a second try.

A pending row can have pending rows of its own, when its form has an
embedded table too: they are kept with it and saved after it, with its new
id. Pending rows need the parent reference: a table without one cannot
link them, and the backend refuses to save them. A table that its
visibility rule hides when the contact is saved drops its pending rows:
they are neither checked nor saved.

## Picking one record: the selection list

A selection list fills a reference attribute: an employment has *one*
employer. In the form {cfg}`employmentForm <DataForm>`, the element
{cfg}`employer <DataFormElement>` is set up like this:

| Field of the element | Value | Meaning |
|---|---|---|
| type | `ENTITY_SELECT` | a field to choose a record |
| {attribute}`dataBinding <DataFormElement>` | {attribute}`employer <Employment>` | the attribute it fills |
| {attribute}`entityProviderRef <DataFormElement>` | {cfg}`organisations <EntityProvider>` | which records are offered: the contacts of type `CONTACT` whose kind is `ORGANISATION` |
| {attribute}`entityRendererRef <DataFormElement>` | {cfg}`contactName <EntityRenderer>` | how each one reads: {ui}`Donau Software GmbH` |

**What the list shows.** One entry per record of the provider, in the
provider's order (its sort fields), each turned into text by the renderer.
The first entry is {ui}`(none)`. Provider and renderer are both required:
without one of them the field shows an error instead of choices. The
choices come with the form's evaluation when it opens; if that request
fails, the field shows {ui}`Options could not be loaded, try again` and no
choices, never a list without the provider's filter.

**What is stored.** Not the text, but the reference. The field passes the
chosen record's id; on save the backend loads the record
{rec}`Donau Software GmbH <Contact>` by that id and sets it as
{attribute}`employer <Employment>`. Changing the renderer template therefore
changes how the choices read, never what is stored.

**Showing more of the chosen record.** Another element can show an
attribute of the chosen record through a dotted data binding, such as
`employer.website`. Not editable, it follows the selection list at once;
editable, it changes the related record itself. See {doc}`building-a-form`.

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
(`SEARCH_WITHOUT_SEARCH_FIELDS`). In the demo, the contact form's
{cfg}`nationality <DataFormElement>` offers all countries of
{cfg}`allCountries <EntityProvider>`, far more than 50, so it is a search
field: its renderer {cfg}`countryCaption <EntityRenderer>` searches the
country's `name` and `code`, and typing {val}`aus` leaves
{ui}`Australia (AU)` and {ui}`Austria (AT)`.

### Dependent: choices that follow another field

A selection list can offer only the records that fit the rest of the form.
In the form {cfg}`employmentForm <DataForm>`, the element
{cfg}`workplace <DataFormElement>` offers only the addresses of the chosen
employer: its provider {cfg}`addressesOfEmployer <EntityProvider>` has the
filter expression {cfg}`addressesOfEmployerFilter <Expression>`, and the
element lists {val}`employer` in
{attribute}`reloadOnChangeOf <DataFormElement>`, so it is cleared and
reloaded when the employer changes. How this works: {doc}`dynamic-forms`.

## An analogy, and where it breaks

If you know databases: **a selection list is a foreign key, an embedded
table is the reverse side of one.** {attribute}`employer <Employment>` is a
foreign key from employment to contact; the grid lists the addresses whose
foreign key {attribute}`contact <Address>` points to this contact.

*Where it breaks:* a database knows the reverse side from the foreign key
by itself. The grid does not: an administrator must name the foreign key as
its parent reference.

## Common misunderstandings

- **"A table of children needs a filter expression and a context
  binding."** The parent reference does both jobs: it keeps the edited
  record's rows and links new rows to it. Expressions and providers are
  only for refining.
- **"The grid shows the contact's addresses because it is in the contact
  form."** It shows the rows its parent reference links to the contact.
  Without a parent reference every contact's form would list all
  addresses, of all contacts.
- **"The row form must lock its parent field."** The row form configures
  that field plainly. Opened from the table, the framework locks it;
  opened from a list, it is a normal choice.
- **"The selection list stores the text I see."** It stores a reference to
  the record. {ui}`Donau Software GmbH` is only how the renderer shows it.
- **"Search fields make a selection list searchable."** The number of
  candidates does: above 50 it becomes a search field. Search fields only
  decide which attributes the typed text is looked for in.
- **"Delete in the tags table removes the tag."** It removes the row's
  record, the link between contact and tag ({cls}`Contact2Tag`). The tag
  {rec}`Supplier <Tag>` stays, and other contacts keep using it.
- **"Rows I add to a new record are saved at once."** They are pending
  until the parent is saved. Leaving the new contact without
  {ui}`Submit` drops them.

## Check yourself

<details>
<summary>You build a table of a contact's employments in the contact form. What is the least you configure?</summary>

A `GRID` element with the employment form as row form (`dataFormRef`), the
parent reference `employee` and its columns. No provider: the rows are the
employments of the row form's entity, narrowed to the edited contact; an
employment added with + gets that contact as employee. Add a provider only
to sort by something other than the id or to filter further. The contact
form's table {cfg}`jobs <DataFormElement>` is built exactly so.
</details>

<details>
<summary>You add an address to a contact that is not saved yet. Where is that address stored before you click Submit on the contact?</summary>

Nowhere in the database. It is a pending row, kept by the contact's form.
Submit on the contact saves both, and sets the address's `contact` to the
new contact.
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
