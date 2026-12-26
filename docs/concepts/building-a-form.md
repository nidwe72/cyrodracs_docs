---
examples: demo          # {cfg} names come from the demo's configuration
covers:
  cyrodracs:
    - framework/src/main/java/sciens/cyrodracs/appconfig/DataForm.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/DataFormElement.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/DataFormElementType.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/DataBindingService.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/DataFormPersistenceService.java
    - framework/src/main/java/sciens/cyrodracs/graphql/controller/DataMutationController.java
  cyrodracs_frontend:
    - lib/app/app_view.dart
    - lib/basic/form_renderer_view.dart
    - lib/core/models/data_form_element.dart
    - lib/app_config_editor/app_config_detail_panel.dart
  cyrodracs_demo:
    - db/demo.sql
    - src/main/java/demo/model/Employment.java
verified:
  cyrodracs: 89c2759
  cyrodracs_frontend: 82e04a7
  cyrodracs_demo: ba534ed
---

# 3. Building a form

**In one sentence:** a **data form** ({cls}`DataForm`) names an entity type
and lists its **form elements** ({cls}`DataFormElement`); each element has a
type that decides the input on the screen and a **data binding** that names
the attribute of the record it shows and changes.

## What you see, and where it comes from

```{raw} html
:file: ../diagrams/form-employment.svg
```

*The form {cfg}`employmentForm <DataForm>` while the employment of
{rec}`Huber, Lena <Contact>` at {rec}`Donau Software GmbH <Contact>` is
edited from the list {ui}`Employments` (schematic). Hover over a number for a
short explanation, click it to jump to its row below.*

| # | On the screen | Comes from | In the example |
|---|---|---|---|
| <span id="marker-1">1</span> | the path {ui}`Employments` → {ui}`Employments #1` above the form | the list's **data form**, named in {attribute}`dataFormRef <ViewNode>` of the view node | the list {cfg}`employments <ViewNode>` opens {cfg}`employmentForm <DataForm>`, whose entity type is `EMPLOYMENT`; the edit icon of the row with the id 1 loads that record |
| <span id="marker-2">2</span> | a selection list showing {ui}`Huber, Lena` | element {cfg}`employee <DataFormElement>` | type `ENTITY_SELECT`, binding {attribute}`employee <Employment>`, mandatory; choices from the provider {cfg}`persons <EntityProvider>`, as text through the renderer {cfg}`contactName <EntityRenderer>` |
| <span id="marker-3">3</span> | a selection list showing {ui}`Donau Software GmbH` | element {cfg}`employer <DataFormElement>` | type `ENTITY_SELECT`, binding {attribute}`employer <Employment>`, mandatory; choices from the provider {cfg}`organisations <EntityProvider>`, also through {cfg}`contactName <EntityRenderer>` |
| <span id="marker-4">4</span> | a locked text field with the employer's web site | element {cfg}`employerWebsite <DataFormElement>` | type `INPUT_STRING`, binding {attribute}`employer.website <Employment>` through the relation; not editable, so it shows a lock and follows a newly picked employer at once |
| <span id="marker-5">5</span> | a third selection list, here {ui}`Donaulände 15, 1020 Wien (AT)` | element {cfg}`workplace <DataFormElement>` | type `ENTITY_SELECT`, binding {attribute}`workplace <Employment>`; shown only once an employer is chosen, and offers only that employer's addresses |
| <span id="marker-6">6</span> | a text field with {ui}`Software developer` | element {cfg}`jobTitle <DataFormElement>` | type `INPUT_STRING`, binding {attribute}`jobTitle <Employment>`, mandatory |
| <span id="marker-7">7</span> | a dropdown with {ui}`EMPLOYEE` | element {cfg}`type <DataFormElement>` | type `SELECT`, binding {attribute}`type <Employment>`, an enum ({cls}`EmploymentType`): the values are offered by themselves |
| <span id="marker-8">8</span> | two month fields, {ui}`2019-09` and an empty one | elements {cfg}`from <DataFormElement>` and {cfg}`to <DataFormElement>` | type `DATE_PICKER__YEAR_MONTH`, bindings {attribute}`fromMonth <Employment>` and {attribute}`toMonth <Employment>`; the calendar icon opens a month picker |
| <span id="marker-9">9</span> | a slider {ui}`workload: 100` | element {cfg}`workload <DataFormElement>` | type `SLIDER`, binding {attribute}`workloadPercent <Employment>`; the label shows the current value |
| <span id="marker-10">10</span> | the button {ui}`Submit` | automatic, in every form | sends all values in one request; the backend saves the record and the list comes back |
| <span id="marker-11">11</span> | the label above each field | the element's **code**, followed by {ui}`*` if the element is mandatory | {ui}`employer *` |

Only the elements 2–9 and their order are configured. The path, the layout
(one field per line, in the order of the elements) and {ui}`Submit` come with
every form.

## The building blocks of a form

```{config-map}
:focus: DataForm:employmentForm
:depth: 1
:caption: The form employmentForm with its elements and the building blocks they use, generated from the real configuration.
:alt: Diagram: form employmentForm with entity EMPLOYMENT and its elements; the three selection lists use the providers persons, organisations and addressesOfEmployer and the renderers contactName and addressCaption; the workplace element has the visibility rule employerSelected, the month fields have validity rules.
```

**The form: which kind of record?** A data form has a code and an
{attribute}`entity <DataForm>`: the entity type of the records it edits.
{cfg}`employmentForm <DataForm>` has the entity type `EMPLOYMENT`, so it
edits records of the class {cls}`Employment`. The entity types are the
application's entity classes, found by the backend
({cls}`EntityTypeRegistry`; in the demo the classes of `demo.model`). A form
without an entity type saves nothing: {ui}`Submit` only lists the typed-in
values below the button.

**The elements: which inputs, in which order?** The form's
{attribute}`elements <DataForm>` appear on the screen in the order they were
added, each on its own line. An element has a **code**, unique within the
form, and a {attribute}`type <DataFormElement>` ({cls}`DataFormElementType`).
The type decides the widget: `INPUT_STRING` a text field, `ENTITY_SELECT` a
selection list of related records, `DATE_PICKER__YEAR_MONTH` a month field,
`SLIDER` a slider, and so on. The display types (`ALERT`, `BADGE`, `CHIP`,
`CARD`, `STATUS_DOT`) only show the bound value, in the colour of the
element's {attribute}`tone <DataFormElement>`; the demo's form
{cfg}`contactOverviewForm <DataForm>` (list {ui}`Contact overview`) uses each
of them once. All types and their widgets:
{doc}`/reference/element-types`.

**The data binding: which attribute?** The element's
{attribute}`dataBinding <DataFormElement>` names one attribute of the entity
class. That attribute is what the field shows when the form opens and what
{ui}`Submit` writes back. Code and binding are independent: the element
{cfg}`from <DataFormElement>` binds the attribute
{attribute}`fromMonth <Employment>`. If an element has no binding, its code
is used as the attribute name.

```text
element from  ──dataBinding──▶  Employment.fromMonth
        DATE_PICKER__YEAR_MONTH    (a YearMonth, e.g. 2019-09)
```

The binding is stored as text, the attribute name. Saving the configuration
does not stop you from naming a missing attribute, but the
{ui}`Config issues` tab of the {ui}`Admin` tab then lists it. In the form,
such a field opens empty, and saving it fails: the record must have a
setter for the attribute.

**Mandatory: must it be filled?** With {attribute}`mandatory <DataFormElement>`
set to `true`, the form cannot be saved while the field is empty. In
{cfg}`employmentForm <DataForm>`, {cfg}`employee <DataFormElement>`,
{cfg}`employer <DataFormElement>`, {cfg}`jobTitle <DataFormElement>`,
{cfg}`type <DataFormElement>` and {cfg}`from <DataFormElement>` are
mandatory. The form shows {ui}`*` after their label and, on {ui}`Submit`,
the message {ui}`employer is mandatory` below an empty one; nothing is sent.
The backend checks again when saving. A text that is empty or only spaces
counts as empty.

**Editable: may the user change it?** Every element says so with
{attribute}`editable <DataFormElement>`, a checkbox in the editor. A field
that is not editable shows a lock and is never saved
({cfg}`employerWebsite <DataFormElement>` above; the contact form's
{cfg}`created <DataFormElement>`, the time a contact was created). A new
element starts as not editable, so nothing becomes changeable by accident.
Instead of the checkbox, an expression
({attribute}`editabilityRule <DataFormElement>`) can decide per record, like
a visibility rule. On a table (`GRID`) the checkbox says whether users may
add, edit and delete rows there: a table that is not editable is read-only
and only shows its rows.

**Valid: is the value fine?** An element can have a
{attribute}`validityRule <DataFormElement>`: an expression with base class
`BOOLEAN_VALUE` that answers true (fine) or false. With false the field
gets a red outline and the expression's message (or {ui}`Invalid value`)
under it, and the record is not saved. The form checks a field when the
user leaves it after a change, a picked value at once (the arrows of a
year field 300 ms after the last click), and everything again on
{ui}`Submit`; the backend checks once more when saving. In the demo,
{cfg}`from <DataFormElement>` has the rule
{cfg}`employmentFromValid <Expression>`: a month before the employer was
founded gets the message
{ui}`The employment cannot start before Donau Software GmbH was founded (2011).`;
{cfg}`to <DataFormElement>` must not lie before {cfg}`from <DataFormElement>`
({cfg}`employmentToValid <Expression>`, the standard message). See
[Check a field's value](../admin/howtos.md#check-a-fields-value).

**A value of a related record.** A binding can lead through a relation:
`employer.website` shows the web site of the organisation the person works
for. Usually such a field is not editable: it then follows the selection at
once when the user picks another employer, because the element lists the
employer field in {attribute}`reloadOnChangeOf <DataFormElement>`, as
{cfg}`employerWebsite <DataFormElement>` does. Made editable, it **writes
through**: a change is saved to the employer, and every form showing that
organisation shows the new value. The editor warns when you tick
{ui}`Editable` for such a field; the demo keeps all its fields of this kind
locked.

```{known-issue}
The label of a field is the element code ({ui}`employer`); there is no
separate label text yet. Choose codes users can read.
```

## What happens on open and on Submit

1. **Open.** A click on the edit icon of a row, or on {ui}`+` above the list,
   opens the view's data form. For an existing record the backend reads, for
   every element, the bound attribute: a text, a number, a month, or, for a
   related record, its id; a binding through a relation
   (`employer.website`) is followed. Each field starts with that value.
   A new record starts with the entity's own default values (a new
   contact has {attribute}`active <Contact>` ticked, a new employment a
   workload of 100); a field without a default is empty.
2. **Edit.** The user changes the editable fields; the others show a lock. A
   selection list shows the related record as text (the renderer), but its
   value is the record's id. A locked selection list is plain text and
   loads no choices: the backend renders the one record.
3. **Submit.** The form first checks its mandatory fields; if one is empty,
   it says so below the field and sends nothing. Then it asks the backend to
   check the validity rules; a message under a field stops the save too.
   Then it sends one request
   with a value per editable element, keyed by element code; for a new
   record only the fields the user changed, so an untouched field keeps
   the entity's default. The backend ({cls}`DataFormPersistenceService`) loads the
   record (or creates a new one), sets each value through the bound
   attribute, converts it to the attribute's type (text, numbers, true/false,
   enum values, month, date, time; an id becomes the related record),
   leaves out read-only fields, empties fields hidden by their visibility
   rule, checks mandatory fields and the other rules (a value of the wrong
   kind, such as 19.5 for a whole number, is refused with a message naming
   the field), and saves. If one check fails, nothing is saved and the
   message appears below {ui}`Submit`. On success the form closes and the list
   reloads.

Attributes without an element are not touched: a form without the element
{cfg}`workload <DataFormElement>` would show no slider, and saving it would
leave {attribute}`workloadPercent <Employment>` as it is.

Every field type shows the stored value when an existing record is opened.
An emptied text field saves no value (not an empty text). The backend
converts each value to the attribute's type: text, whole and decimal
numbers, true/false, fixed lists of values (enums, such as
{attribute}`type <Employment>`), months, dates, times and date-times.

**Fixed lists of values.** An element of type `SELECT` or `RADIO_GROUP`
whose binding leads to an enum attribute offers the enum's values by
itself; nothing else is configured. The element
{cfg}`type <DataFormElement>` of {cfg}`employmentForm <DataForm>` is such a
dropdown over {attribute}`type <Employment>`: {ui}`EMPLOYEE`,
{ui}`FREELANCER`, {ui}`INTERN` and {ui}`VOLUNTEER`; the address form's
{cfg}`type <DataFormElement>` offers {ui}`HOME`, {ui}`WORK`, {ui}`POSTAL`
and {ui}`OTHER`, and the phone number form shows its
{cfg}`type <DataFormElement>` as radio buttons ({ui}`MOBILE`,
{ui}`LANDLINE`, {ui}`FAX`). The values are shown as they are in the code,
in capitals; the value stored is that name.

## What comes next

- **Selection lists and embedded tables.** Where the choices of an
  `ENTITY_SELECT` come from, and how a `GRID` element shows related records
  inside the form: {doc}`related-data`.
- **Fields that depend on each other.** Why
  {cfg}`workplace <DataFormElement>` appears only after an employer is
  chosen, and why it then offers only that employer's addresses:
  {doc}`dynamic-forms`.

## Common misunderstandings

- **"The element code must be the attribute name."** Only if there is no
  data binding. {cfg}`from <DataFormElement>` binds
  {attribute}`fromMonth <Employment>`; the code is the name of the field
  within the form.
- **"A selection list stores the text it shows."** It stores the id of the
  chosen record. {ui}`Donau Software GmbH` is only how the renderer
  {cfg}`contactName <EntityRenderer>` shows the record
  {rec}`Donau Software GmbH <Contact>`; changing the renderer changes no
  data.
- **"Mandatory is checked while typing."** It is checked on {ui}`Submit`:
  first by the form, then again by the backend.
- **"A field without a lock can always be saved."** Only editable elements
  are sent and saved. A new element starts as not editable; tick
  {ui}`Editable` in the editor before you expect its values to be stored.
- **"A form shows all attributes of the record."** It shows only its
  elements. Attributes without an element are neither shown nor changed.

## Check yourself

<details>
<summary>You add an element <code>position</code> of type <code>INPUT_STRING</code> to the form <code>employmentForm</code>, without a data binding, and tick Editable. What happens on Submit?</summary>

Without a binding the code is used as the attribute name, and
{cls}`Employment` has no attribute `position`; the {ui}`Config issues` tab
lists the binding. The form shows the field as broken, with the message
{ui}`Data binding broken: …` instead of an input, and Submit saves the
other fields without it. Set the binding to the real attribute, here
{attribute}`jobTitle <Employment>`.
</details>

<details>
<summary>A user picks the employer <em>Donau Software GmbH</em> in the form <code>employmentForm</code> and clicks Submit. What value does the form send for <code>employer</code>?</summary>

The id of the record {rec}`Donau Software GmbH <Contact>`, not its text.
The backend loads that record and puts it into
{attribute}`employer <Employment>`.
</details>

## As an administrator

The {doc}`/admin/tutorial` builds a form in
[step 3](../admin/tutorial.md#step-3-a-data-form): set the entity type first,
then add the elements; while you type a data binding, the editor proposes the
attributes of the entity class, and choosing a related record sets the type to
`ENTITY_SELECT`. A list view uses the form in
[step 4](../admin/tutorial.md#step-4-a-list-view). Mandatory fields:
[how-to](../admin/howtos.md#required-fields). The element's detail panel has
the checkboxes {ui}`Mandatory` and {ui}`Editable` and the dropdown
{ui}`Editability Expression (Boolean)`; the {ui}`Add` dialog of an element
has {ui}`Editable` too. Editable and locked fields:
[how-to](../admin/howtos.md#editable-and-locked-fields).

## Under the hood

| Class | Role |
|---|---|
| {cls}`DataForm`, {cls}`DataFormElement` | the form and its elements, in memory |
| {cls}`DataFormElementType` | the fixed list of element types |
| {cls}`EntityTypeRegistry` | the entity types: the application's entity classes, by name |
| {cls}`DataBindingService` | proposes attributes and a fitting element type in the config editor |
| {cls}`AppView` (Flutter) | opens the form from a list, keeps the path of open forms |
| {cls}`FormRendererView` (Flutter) | draws the elements, sends the values on {ui}`Submit` |
| {cls}`DataFormSaveService` | saves a form in two steps: first the checks that run expressions (read-only), then the write |
| {cls}`DataFormPersistenceService` | loads the values, applies them to the record, checks and saves |

Step by step, from the edit click to the database:
{doc}`/dev/workflows/forms`.
