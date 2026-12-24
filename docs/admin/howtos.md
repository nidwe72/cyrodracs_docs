---
examples: demo          # {cfg} names come from the demo's configuration
covers:
  cyrodracs:
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/AppConfigTreeBuilder.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/AppConfigMutationService.java
    - framework/src/main/java/sciens/cyrodracs/graphql/controller/AppConfigMutationController.java
    - framework/src/main/java/sciens/cyrodracs/graphql/controller/DataMutationController.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/DataFormEvaluationService.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/DataFormPersistenceService.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/EntitySelectService.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/FilterExecutor.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/ColumnFilterMetadataService.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/PickerCandidatesService.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/GridSurfaceResolver.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/ConfigIntegrityChecker.java
    - framework/src/main/java/sciens/cyrodracs/expression/ExpressionResolver.java
  cyrodracs_frontend:
    - lib/app_config_editor/app_config_detail_panel.dart
    - lib/app_config_editor/app_config_service.dart
    - lib/app_config_editor/expression_editor_dialog.dart
    - lib/basic/form_renderer_view.dart
    - lib/app/app_view.dart
    - lib/widgets/filters/entity_ref_filter_input.dart
  cyrodracs_demo:
    - db/demo.sql
    - src/main/resources/application.properties
verified:
  cyrodracs: 312ac99
  cyrodracs_frontend: a6e9412
  cyrodracs_demo: 2c3be25
---

# How-to guides

Short recipes for common configuration tasks. Each one names the goal, the
steps and a real example from the configuration of the framework's demo
app, the contact book ({doc}`/dev/demo-app`), with the screen of the demo
where you can try it (dev app: `cyrodracs_demo/dev-app.sh start`, then
`http://localhost:8384`). The basics of the config editor (tree, *Add*
forms, {ui}`Save`) are explained in {doc}`tutorial`.

Several recipes need a field that the config editor does not show yet. The
first recipe explains how to set such a field; the others refer to it.

## Set a field the editor does not show

**Goal:** set a configuration field for which the config editor has no
input.

```{known-issue}
The config editor has no input yet for these fields:
{attribute}`reloadOnChangeOf <DataFormElement>` of a form element, the
{attribute}`searchFields <EntityRenderer>` and
{attribute}`sortFields <EntityRenderer>` of an entity renderer, and a filter
node's {attribute}`expressionRef <FilterNode>` and
{attribute}`values <FilterNode>`. This recipe is the workaround.
```

The configuration is a tree of small records: every field value is a child
record with a **type code** and a **code** (the value itself) or an **enum
value**. The backend's GraphQL API can add such a record directly, and the
backend ships with GraphiQL, a query page in the browser.

1. Open GraphiQL while the backend runs: `http://localhost:8091/graphiql`
   for the demo (started with `cyrodracs_demo/dev-app.sh start`; photracs'
   backend: port 8090).
2. Find the id of the element that gets the field. For form elements:

   ```graphql
   query {
     appConfig { dataForms { code elements { id code } } }
   }
   ```

   Other ids are available the same way, e.g.
   `entityRenderers { id code }` or
   `dataForms { elements { code contextBindings { id code } } }`.
3. Add the field record with `addAppConfigNode`. Example: the element
   {cfg}`workplace <DataFormElement>` (id 908 in the demo's dump) of the
   form {cfg}`employmentForm <DataForm>` is reloaded when
   {cfg}`employer <DataFormElement>` changes (the configuration already
   holds this record; don't add it twice):

   ```graphql
   mutation {
     addAppConfigNode(input: {parentObjectId: 908, typeCode: "ReloadOnChangeOf", code: "employer"}) { code }
   }
   ```

4. Switch to the config editor and click {ui}`Reload` in the tree header.

The backend rebuilds its configuration after the mutation, so the
{ui}`App` tab uses the new value at once. The type codes needed in this
guide:

| Field | Parent | Type code | `code` | `enumValue` |
|---|---|---|---|---|
| {attribute}`reloadOnChangeOf <DataFormElement>` | form element | `ReloadOnChangeOf` | code of a sibling element | |
| {attribute}`parentReference <DataFormElement>` | `GRID` element | `ParentReference` | attribute of the row entity | |
| {attribute}`dataFormRef <DataFormElement>` | `GRID` element | `GridDataFormRef` | form code | |
| {attribute}`allowAdd <DataFormElement>` | `GRID` element | `GridAllowAdd` | `false` hides "+" | |
| {attribute}`label <DataForm>` | form | `DataFormLabel` | title text | |
| {attribute}`searchFields <EntityRenderer>` | entity renderer | `EntityRendererSearchField` | attribute | |
| {attribute}`sortFields <EntityRenderer>` | entity renderer | `EntityRendererSortField` | any name | |
| {attribute}`field <SortField>` / {attribute}`direction <SortField>` | renderer sort field | `EntityRendererSortFieldField` / `EntityRendererSortFieldDirection` | attribute / any name | – / `ASC` or `DESC` |
| {attribute}`expressionRef <FilterNode>` | filter node | `FilterExpressionRef` | expression code | |
| {attribute}`values <FilterNode>` (for `IN`) | filter node | `FilterValueItem` | one value per record | |

```{admonition} Careful
:class: warning

The backend checks every change before it saves it. A record whose type
does not fit the parent (for example a `ReloadOnChangeOf` under an entity
renderer) is rejected, and so is a record that would make the
configuration invalid, for example a `ReloadOnChangeOf` naming an element
that does not exist in the same form, an unknown enum value or an entity
type that is not an entity of the application: the mutation
reports an error and nothing is saved. Records of list fields (such as
`ReloadOnChangeOf` or `EntityRendererSearchField`) cannot be removed from
the editor. In the demo, `cyrodracs_demo/dev-app.sh reset` brings the
database back to its dump; in photracs, make a backup first ({doc}`setup`).
```

To change or remove a single-value field such as
{attribute}`label <DataForm>`, use `setAppConfigChildValues` on its
parent: it changes the stored record in place, and an empty `code` removes
it. Example for the form {cfg}`addressForm <DataForm>` (id 684 in the
demo's dump), whose label the configuration already holds:

```graphql
mutation {
  setAppConfigChildValues(input: {id: 684, values: [{typeCode: "DataFormLabel", code: "Address"}]}) { code }
}
```

## A table of a record's children

**Goal:** a form shows the records that belong to the edited record, with
{ui}`+` to add one and {ui}`✎` to edit one. Background:
{doc}`/concepts/related-data`.

**What you need:** a form for one row (the **row form**), and an attribute
of the row's entity that points to the edited record (the **parent
reference**). Example: the addresses ({cls}`Address`) point to their
contact through {attribute}`contact <Address>`.

**Steps:**

1. Make sure the row form exists, here
   {cfg}`addressForm <DataForm>` with entity `ADDRESS`. It may have an
   ordinary selection list for the parent; opened from the table it is
   shown locked with the edited record, opened from elsewhere it is a
   normal choice.
2. In the parent form's {ui}`elements`, add an element of {ui}`Type`
   `GRID`, here {cfg}`addresses <DataFormElement>` in
   {cfg}`contactForm <DataForm>`.
3. Double-click it, choose the row form in {ui}`Data Form`, {ui}`Save`.
4. Set its {ui}`Parent reference`, here {val}`contact`.
5. Add the columns under its {ui}`tableColumns`
   ([Column settings](#column-settings)).
6. Tick {ui}`Editable`, {ui}`Save`. A new element starts as not editable,
   and a table that is not editable is read-only
   ([A read-only table](#a-read-only-table)).

That is all: no entity provider, no filter expression, no context binding.
The table shows the row form's records whose parent reference is the
edited record, sorted by id; {ui}`+` opens the row form, and on save the
server sets the parent reference to the edited record. Rows added to a
record that is not saved yet wait and are saved with it.

**Try it:** {ui}`Contacts` › {ui}`All contacts`, open a contact: its
tables {ui}`addresses`, {ui}`phones` and {ui}`tags` all work this way. A
parent can have several tables of the same row entity with different
parent references: an organisation's {ui}`staff`
({attribute}`employer <Employment>`) and a person's {ui}`jobs`
({attribute}`employee <Employment>`) both show employments.

**Refinements:**

- *Sort or filter further:* choose an {ui}`Entity Provider` of the same
  entity type. Its sort and filters apply on top of the parent reference.
  The address table uses {cfg}`allAddresses <EntityProvider>` only to sort
  the rows by {attribute}`city <Address>`.
- *A name for the row:* give the row form a {attribute}`label <DataForm>`
  (type code `DataFormLabel`): {val}`Address` makes the tooltip
  {ui}`Add Address` and the path {ui}`New Address`.
- *No {ui}`+`:* next recipe.

The {ui}`Config issues` tab reports a parent reference that is no
attribute of the rows or does not point to the form's entity type, a grid
with neither provider nor row form, and a provider and row form of
different entity types.

## Switch off the add button

**Goal:** users edit the rows of a list or table but cannot add new ones.

**Steps:** double-click the list view (view node of type `ENTITY_LIST`) or
the `GRID` element, clear {ui}`Allow add`, {ui}`Save`. This sets
{attribute}`allowAdd <ViewNode>` or {attribute}`allowAdd <DataFormElement>`
to `false`; {ui}`+` disappears, {ui}`✎` and delete stay. Without a value
{ui}`+` is shown, as long as a data form is set.

**Example:** the list {cfg}`newsletter <ViewNode>`
({ui}`Contacts` › {ui}`Filter examples` › {ui}`Newsletter readers`) shows
only the contacts who want the newsletter; a contact added there would not
necessarily be one, so it has no {ui}`+`. The same holds for the other
filtered lists, such as {cfg}`persons <ViewNode>` and
{cfg}`euCountries <ViewNode>`. In a form: an organisation's table
{cfg}`members <DataFormElement>` (the organisations that are part of it)
has no {ui}`+`, because a member is linked on its own form, field
{ui}`partOf`.

## A read-only table

**Goal:** a table only shows rows that are added and changed elsewhere: no
{ui}`+`, no {ui}`✎`, no delete icon.

**Steps:** double-click the `GRID` element, clear {ui}`Editable`,
{ui}`Save`. On a table, {attribute}`editable <DataFormElement>` says whether
users may add, edit and delete rows there. The backend refuses a delete or
a new row sent for a read-only table anyway
({ui}`Table 'registrations' of form 'contactForm' is read-only`).

**Example:** the contact form {cfg}`contactForm <DataForm>` lists a
person's registrations for events in {cfg}`registrations <DataFormElement>`,
read-only: a registration is added in the event's own
{cfg}`registrations <DataFormElement>` table. The address form
{cfg}`addressForm <DataForm>` lists the people who work at the address in
{cfg}`employees <DataFormElement>`, read-only too: an employment is added
in the person's {ui}`jobs` or the employer's {ui}`staff`. Try it:
{ui}`Contacts` › {ui}`Persons`, open a person.

## Required fields

**Goal:** saving a form fails while a field is empty. A field is
**mandatory** ({attribute}`mandatory <DataFormElement>`); how forms check
their input: {doc}`/concepts/building-a-form`.

**Steps:** double-click the form element in the config editor, tick
{ui}`Mandatory`, {ui}`Save`.

**Example:** in the form {cfg}`addressForm <DataForm>`, the elements
{cfg}`contact <DataFormElement>`, {cfg}`type <DataFormElement>`,
{cfg}`city <DataFormElement>` and {cfg}`country <DataFormElement>` are
mandatory. A user who clicks {ui}`Submit` without a city gets the message
{ui}`city is mandatory` below the field, and nothing is sent. Try it:
{ui}`Contacts` › {ui}`Addresses`, {ui}`Add`.

The form marks mandatory fields with {ui}`*` after the label and checks them
before sending; the backend checks again when the form is saved (message
{ui}`Error: Field 'city' is mandatory and must not be empty`). A
text that is empty or only spaces counts as missing. An element of type
`GRID`, an element that is not editable and an element hidden by its
visibility rule are never checked (a hidden field is saved empty): the
contact form's {cfg}`lastName <DataFormElement>` is mandatory, but only
checked for a person, because it is hidden for an organisation.

## Editable and locked fields

**Goal:** decide which fields a user may change. Every form element has
the value **editable** ({attribute}`editable <DataFormElement>`); a field
that is not editable shows a lock and its value is never saved.

**Steps:** double-click the form element in the config editor, tick or
clear {ui}`Editable`, {ui}`Save`. The {ui}`Add DataFormElement` form has the
same checkbox; a new element starts as not editable. Example: the contact
form's {cfg}`created <DataFormElement>` shows when the contact was
created, locked.

**Per record:** choose an expression of base class `BOOLEAN_VALUE` in
{ui}`Editability Expression (Boolean)`
({attribute}`editabilityRule <DataFormElement>`). While it is set, it
decides for each record instead of the checkbox: the form shows the field
locked until the expression says yes, and the backend checks it again
before saving and drops the value if it says no. Example: the
{cfg}`rating <DataFormElement>` of a registration
({cfg}`registrationForm <DataForm>`) can be given only once the event is
over (expression {cfg}`eventIsOver <Expression>`). Try it:
{ui}`Events` › {ui}`Registrations`, {ui}`Add`: the rating stays locked
until you choose an event that is over.

**A locked selection list** (`ENTITY_SELECT`
that is not editable, or bound to the table's parent reference when the
form was opened from a table) shows the selected record as text, rendered with
its entity renderer, and loads no list of choices. A record that no longer
exists is shown as "(record 7 not found)"; a new row of a parent that is
not saved yet shows "(will be assigned on save)".

**A field of a related record** (a dotted binding such as
{attribute}`employer.website <Employment>`) that is editable changes the
related record when the form is saved, the employer here, for every form
that shows it. The editor warns about this. If the relation is empty,
nothing is written. The demo shows such fields locked only: the
employment form's {cfg}`employerWebsite <DataFormElement>` and the phone
number form's {cfg}`callingCode <DataFormElement>`
({attribute}`country.callingCode <PhoneNumber>`).

The Admin tab's {ui}`Config issues` gives a hint for a form without any
editable field.

## Filtered selection lists

**Goal:** an `ENTITY_SELECT` field offers only some entities, not all of
them.

The choices of a selection field come from its entity provider, so the
filter belongs to the provider. There are three ways, from simplest to most
flexible (background: {doc}`/concepts/dynamic-forms`):

1. **Fixed filter.** Give the provider a filter in the config editor (its
   {ui}`filter` collection, {ui}`Add Filter Condition`), as for the
   {ui}`Newsletter readers` list in the {doc}`tutorial`. Every user sees
   the same choices. Example: the employment form's
   {cfg}`employer <DataFormElement>` offers only organisations, through
   the provider {cfg}`organisations <EntityProvider>`
   ({attribute}`kind <Contact>` `EQUALS` {val}`ORGANISATION`).
2. **Filter value from an expression.** A comparison's value can come from
   an expression instead of the {ui}`Value` field (filter node field
   {attribute}`expressionRef <FilterNode>`), for example a `CONTEXT_PATH`
   expression that reads a value of the form being edited. Set it as
   described in *Set a field the editor does not show*. Example below.
3. **Filter from an expression.** The provider's field
   {ui}`Filter Injectable (Expression)`
   ({attribute}`filterInjectableRef <EntityProvider>`) names an expression with
   base class `FILTER` that builds the whole filter, usually from the entity
   being edited. The result is combined with the fixed filter by AND.

```{note}
Expressions work only in forms. List views use only the provider's fixed
conditions: a filter expression (way 3) is not run, and a condition whose
value comes from an expression (way 2) is left out. Selection lists and
grids in forms use both. For a list view, choose a provider without
expressions.
```

**Example (way 3):** in the form {cfg}`employmentForm <DataForm>`, the
field {cfg}`workplace <DataFormElement>` lets the user pick an address,
but only one of the chosen employer. The configuration:

| Element | Setting |
|---|---|
| Form element {cfg}`workplace <DataFormElement>` | type `ENTITY_SELECT`, binding {attribute}`workplace <Employment>`, provider {cfg}`addressesOfEmployer <EntityProvider>`, renderer {cfg}`addressCaption <EntityRenderer>` |
| Provider {cfg}`addressesOfEmployer <EntityProvider>` | entity `ADDRESS`, {ui}`Filter Injectable (Expression)` {cfg}`addressesOfEmployerFilter <Expression>`, sort {attribute}`city <Address>` `ASC` |
| Expression {cfg}`addressesOfEmployerFilter <Expression>` | type `INJECTABLE_CLASS`, base class `FILTER` |

The expression's source:

```java
@Override
public void execute() {
    Employment e = (Employment) getInjectionContext().getEditorEntity();
    if (e == null || e.getEmployer() == null || e.getEmployer().getId() == null) {
        setResult(isNull("contact.id"));
        return;
    }
    setResult(comparison("contact.id", FilterOperator.EQUALS, e.getEmployer().getId()));
}
```

`getEditorEntity()` is the employment as currently entered in the form,
including values not saved yet. Without an employer the filter
`contact.id` `IS_NULL` offers nothing. Try it: {ui}`Contacts` ›
{ui}`Employments`, {ui}`Add`, choose an employer and open
{ui}`workplace`.

To write such an expression: add it under
{ui}`expressions`, open it, choose {ui}`Expression Type` `INJECTABLE_CLASS`
(or `INJECTABLE_SNIPPET` for just the method body) and {ui}`Base Class`
`FILTER`, click {ui}`Edit Source`, write the code, use {ui}`Check` to compile
it, click {ui}`Save` in the dialog and then {ui}`Save` in the panel. See
{doc}`/reference/expression-types`.

**Example (way 2):** the venue of an event may only be one of the
addresses of the organiser of its series. In the form
{cfg}`eventForm <DataForm>`, the field {cfg}`venue <DataFormElement>` uses
the provider {cfg}`venuesOfOrganiser <EntityProvider>` (entity `ADDRESS`)
with the filter condition {cfg}`ofOrganiser <FilterNode>`:
{attribute}`contact.id <Address>` `EQUALS` the value of the `CONTEXT_PATH`
expression {cfg}`organiserIdOfEditor <Expression>`, whose source is the
path `editor.series.organiser.id`: from the event being edited to its
series, its organiser and the organiser's id. Try it: {ui}`Events` ›
{ui}`Events`, open an event and its {ui}`venue`.

```{known-issue}
A selection list hands the form being edited to its provider's filter only
when the provider also has a {ui}`Filter Injectable (Expression)`. With
only a condition whose value comes from an expression (way 2), the
expression sees no form and the list stays empty. The demo works around
it: {cfg}`venuesOfOrganiser <EntityProvider>` also names the filter
expression {cfg}`formContextOn <Expression>`, a `FILTER` snippet
`setResult(null);` that adds no condition. Do the same until the bug is
fixed.
```

An expression only reads: it gets the record to look at, never changes
data, and runs in a read-only transaction. A run that takes longer than
{codeval}`100 <cyrodracs/framework/src/main/java/sciens/cyrodracs/expression/InjectableExecutor.java TIMEOUT_MS>`
ms fails with an error naming the expression; its result is not used
(Java cannot stop a running loop safely, so an endless loop keeps one of
the expression threads busy). A changed expression
is used at once after {ui}`Save`.

When the form is saved, the backend runs the filter again and rejects a
selected value that no longer matches it.

## Dependent fields

**Goal:** when the user changes one field, another field is reset and gets
new choices, for example because its filter depends on the first field.

**Steps:** add a `ReloadOnChangeOf` record to the dependent element, with the
code of the field it depends on (see *Set a field the editor does not show*).
An element can depend on several fields; add one record per field.

**Example:** {cfg}`workplace <DataFormElement>` in the form
{cfg}`employmentForm <DataForm>` has
{attribute}`reloadOnChangeOf <DataFormElement>` = {val}`employer`. When
the user picks another employer, the workplace field is emptied and its
list is loaded again, now filtered by the new employer (see the previous
recipe). The event form's {cfg}`venue <DataFormElement>` depends on
{val}`series` the same way.

What happens on a change: the form clears every editable element that
lists the changed field, and the backend computes the choices, the
visibility and, for a read-only field showing a related record's value,
the value of these elements again. A read-only field keeps its old value
until the new one arrives. Example of such a field: the phone number
form's {cfg}`callingCode <DataFormElement>` (binding
{attribute}`country.callingCode <PhoneNumber>`, locked) depends on
{val}`country` and shows the new country's calling code at once. This
works in chains too: if a third field depended on
{cfg}`workplace <DataFormElement>`, it would be updated as well. More on
forms that react to input: {doc}`/concepts/dynamic-forms`.

The value is a **code of an element of the same form** — not a data binding.
Renaming an element in the config editor updates these references
automatically, and deleting an element removes the references to it. See the warning above for what happens with a code that does
not exist.

## Searchable selection lists

**Goal:** a selection list with many records lets the user type to find
one.

There is nothing to switch on: a selection list with more than
{codeval}`50 <cyrodracs/framework/src/main/java/sciens/cyrodracs/appconfig/service/EntitySelectService.java SEARCH_THRESHOLD>`
candidates becomes a search field by itself. It shows the first 50 matches
and {ui}`N more, type to narrow`; the provider's filters still apply. What
you configure is **where the typed text is looked for**: the search fields
of the element's entity renderer ({attribute}`searchFields <EntityRenderer>`,
set as described in
[Set a field the editor does not show](#set-a-field-the-editor-does-not-show)).
A record matches when one of them contains the text.

**Example:** the demo holds all 249 countries, so every country selection
list is searchable, such as the contact form's
{cfg}`nationality <DataFormElement>`. Its renderer
{cfg}`countryCaption <EntityRenderer>` has the search fields
{attribute}`name <Country>` and {attribute}`code <Country>`: typing
{val}`aus` finds {rec}`Austria <Country>` and {rec}`Australia <Country>`. A
search field can follow a relation with dots: the series renderer
{cfg}`seriesCaption <EntityRenderer>` searches
{attribute}`organiser.name <EventSeries>` too.

Without search fields typing does not narrow; the {ui}`Config issues` tab
gives the hint `SEARCH_WITHOUT_SEARCH_FIELDS` for a selection list whose
entity has more than 50 records and whose renderer has none.

## Show a field only under a condition

**Goal:** a form field is hidden until a condition holds.

**Steps:**

1. Create an expression with {ui}`Base Class` `BOOLEAN_VALUE` (visibility
   rules accept no other base class). Its code calls `setResult(true)` or
   `setResult(false)`.
2. Double-click the form element and choose the expression in
   {ui}`Visibility Expression (Boolean)` (the **visibility rule**,
   {cls}`VisibilityRule`, field {attribute}`expressionRef <VisibilityRule>`).
   Click {ui}`Save`.
3. If the condition depends on another field of the form, make the element
   depend on that field ({attribute}`reloadOnChangeOf <DataFormElement>`,
   previous recipe). Otherwise the condition is only evaluated when the form
   opens.
4. For a table (GRID), the code can also ask how many rows the table holds
   for the saved record: `getInjectionContext().getGridRowCount()` (0 for a
   new record). A rule that hides a table should keep it visible while it
   has rows, or the rows can no longer be seen or removed (example:
   {cfg}`showJobs <Expression>`, the rule of a contact's {ui}`jobs`: shown
   for a person, and for any contact that still has jobs). After a row is
   deleted the form evaluates the table's rule again, so such a table
   disappears with its last row. A table that is hidden when the record is
   saved drops the rows added there but not saved yet.

To remove the condition again, choose {ui}`(none — always visible)` and
click {ui}`Save`.

**Example:** the person fields of the form {cfg}`contactForm <DataForm>`
({cfg}`firstName <DataFormElement>`, {cfg}`lastName <DataFormElement>`,
{cfg}`birthDate <DataFormElement>`, {cfg}`nationality <DataFormElement>`)
are visible only for a person. Their visibility expression is
{cfg}`isPerson <Expression>`, type `INJECTABLE_SNIPPET`, base class
`BOOLEAN_VALUE`:

```java
Contact c = (Contact) getInjectionContext().getEditorEntity();
setResult(c == null || c.getKind() != ContactKind.ORGANISATION);
```

Because the elements also have
{attribute}`reloadOnChangeOf <DataFormElement>` = {val}`kind`, the fields
change as soon as the user switches the kind; the organisation fields use
{cfg}`isOrganisation <Expression>` the other way round. Try it:
{ui}`Contacts` › {ui}`All contacts`, open a contact and switch
{ui}`kind`.

## Check a field's value

**Goal:** a form refuses a value that is not right, with a message under
the field (the **validity rule**, {cls}`ValidityRule`, field
{attribute}`expressionRef <ValidityRule>`).

**Steps:**

1. Create an expression with {ui}`Base Class` `BOOLEAN_VALUE`. It reads the
   record with `getInjectionContext().getEditorEntity()` (the whole record,
   so it can compare two fields) and calls `setResult(true)` when the value
   is fine, `setResult(false)` when not. An empty value is the mandatory
   check's business: start with "my value is null → true".
2. For your own message, use {ui}`Expression Type` `INJECTABLE_CLASS` and
   override `getMessage()`; a snippet always shows {ui}`Invalid value`.
3. Double-click the form element and choose the expression in
   {ui}`Validity Expression (Boolean)`. Click {ui}`Save`.

To remove the check, choose {ui}`(none — not checked)` and click {ui}`Save`.

**What the user sees:** after changing the field and leaving it (a
dropdown or radio button: at once; the arrows of a year field of type
`YEAR_PICKER`: 300 ms after the last click), the field turns red and the message
stands under it. Typing in the field hides the message until the field is
left again. {ui}`Submit` checks every rule once more; while a message stands,
nothing is saved. A stored record that breaks a rule shows its messages
when it opens. The backend checks again when saving and refuses such a
record whatever the browser did. A field that is hidden or locked is not
checked. A value of the wrong kind, such as 19.5 in a whole-number field,
gets the message {ui}`whole number expected` the same way.

**Example:** the contact form's {cfg}`email <DataFormElement>` has the
rule {cfg}`emailValid <Expression>`, a class with its own message:

```java
private String message;

@Override
public void execute() {
    Contact c = (Contact) getInjectionContext().getEditorEntity();
    String email = c == null ? null : c.getEmail();
    if (email == null || email.trim().length() == 0) { setResult(true); return; }
    if (!email.trim().matches("[^@\\s]+@[^@\\s]+\\.[^@\\s]+")) {
        message = "Enter an e-mail address like anna@example.org.";
        setResult(false);
        return;
    }
    setResult(true);
}

@Override
public String getMessage() { return message; }
```

A rule can compare two fields: an organisation's
{cfg}`closed <DataFormElement>` year has the snippet
{cfg}`closedYearValid <Expression>` (not before the founding year), so it
shows {ui}`Invalid value`. Try both: {ui}`Contacts` ›
{ui}`Organisations`, open an organisation, enter an e-mail address without
{val}`@`, or a closing year before the founding year.

## Column settings

**Goal:** control what a list column (or a grid column) shows and how its
filter behaves. How columns fit into a list: {doc}`/concepts/showing-data`.

Double-click a column under a view node's {ui}`tableColumns` (or a grid
element's {ui}`tableColumns`). The fields of the **table column**
({cls}`TableColumn`):

- {ui}`Key (entity attribute, dot-path)` ({attribute}`key <TableColumn>`):
  the attribute shown, e.g. {attribute}`name <Contact>`,
  {attribute}`nationality <Contact>` or
  {attribute}`event.series.organiser <Registration>` (the list
  {ui}`Events` › {ui}`Registrations`, column {ui}`Organiser`). The
  key also decides the column filter: text, number, date, year-month, enum or
  related entity. See {doc}`/reference/filters`.
- {ui}`Header (display text)` ({attribute}`header <TableColumn>`): the column
  title, e.g. {val}`Nationality`. Without it the column's code is shown.
- {ui}`Renderer (for relationship columns)`
  ({attribute}`entityRendererRef <TableColumn>`): needed when the key ends at
  a related entity. Example: the column
  {cfg}`col_nationality <TableColumn>` of the list
  {cfg}`contacts <ViewNode>` has key {attribute}`nationality <Contact>` and
  renderer {cfg}`countryCaption <EntityRenderer>`.
- {ui}`Restrict filter options to visible rows`
  ({attribute}`restrictByVisibleRows <TableColumn>`): on by default. A column
  filter for an enum or a related entity then offers only values that occur
  in the rows matching the other column filters. Off offers all values.
  Example: in the list {cfg}`contacts <ViewNode>`
  ({ui}`Contacts` › {ui}`All contacts`), the column
  {cfg}`col_kind <TableColumn>` (key {attribute}`kind <Contact>`, an enum)
  keeps the setting on; {cfg}`col_nationality <TableColumn>` has it off,
  so its filter offers every country.

### Renderer templates

The renderer's {ui}`Mustache Template` ({attribute}`template <EntityRenderer>`)
can follow relations with dots and show parts only when a value exists:

| Renderer | Entity | Template |
|---|---|---|
| {cfg}`contactName <EntityRenderer>` | `CONTACT` | `{{name}}` |
| {cfg}`countryCaption <EntityRenderer>` | `COUNTRY` | `{{name}} ({{code}})` |
| {cfg}`seriesCaption <EntityRenderer>` | `EVENT_SERIES` | `{{name}} ({{organiser.name}})` |
| {cfg}`eventWithOrganiser <EntityRenderer>` | `EVENT` | `{{series.name}} · {{year}} ({{series.organiser.name}})` |
| {cfg}`addressCaption <EntityRenderer>` | `ADDRESS` | `{{street}}, {{postalCode}} {{city}}{{#country}} ({{country.code}}){{/country}}{{^country}} (no country){{/country}}` |

A section around a relation (`{{#country}}…{{/country}}`) shows its part
only when the relation is set: without it, an empty value in
`{{country.code}}` shows as empty text, and the label ends in empty
brackets "()". Only a name the entity does not have (a typo)
stops the rendering with an error. A section over a yes/no attribute shows
only for yes.

The template runs on the record itself, everywhere a label appears (lists,
tables in forms, selection lists, column filters): besides attributes it
can use a method of the entity without arguments (the demo's contacts have
`{{displayName}}`) and `{{id}}`. The text is shown as it is, without HTML
escaping: {rec}`Berger & Söhne <Contact>` reads "Berger & Söhne".

### Filters on related-entity columns

A column whose key ends at a related entity gets a filter (a picker where
the user types to search) only if its renderer has **search fields**
({attribute}`searchFields <EntityRenderer>`); the same search fields serve
[searchable selection lists](#searchable-selection-lists). The renderer's **sort fields**
({attribute}`sortFields <EntityRenderer>`) set the order of the candidates.
Both are set as described in *Set a field the editor does not show*. More on
related records: {doc}`/concepts/related-data`.

**Example:** {cfg}`countryCaption <EntityRenderer>` has the search fields
{attribute}`name <Country>` and {attribute}`code <Country>` and the sort
field {cfg}`sortByName <EntityRendererSortField>` (`name`, `ASC`), so the
{ui}`Nationality` column of {ui}`All contacts` has a filter that lists the
countries by name. {cfg}`addressCaption <EntityRenderer>` has search fields
but no sort field: its candidates come in id order. A renderer without
search fields gives its column no filter.

## Good to know

- **No undo in the editor.** Changes are saved immediately. In the demo,
  `cyrodracs_demo/dev-app.sh reset` builds the database again from its
  dump (and `dev-app.sh dump` keeps your changes in it); in photracs, run
  `photracs/tools/backup.sh` (or its shortcut `cyrodracs_db/backup.sh`)
  before larger changes ({doc}`setup`).
