---
examples: demo          # {cfg} names come from the demo's configuration
covers:
  cyrodracs:
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/AppConfigTypeSeeder.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/AppConfigTreeBuilder.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/AppConfigMutationService.java
    - framework/src/main/java/sciens/cyrodracs/graphql/controller/AppConfigMutationController.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/DataFormPersistenceService.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/GridDataService.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/GridSurfaceResolver.java
  cyrodracs_frontend:
    - lib/admin/admin_tab.dart
    - lib/app_config_editor/app_config_editor_view.dart
    - lib/app_config_editor/app_config_tree_row.dart
    - lib/app_config_editor/app_config_detail_panel.dart
    - lib/models/app_config_node.dart
    - lib/app/app_view.dart
    - lib/basic/form_renderer_view.dart
    - lib/app_config_editor/app_config_service.dart
  cyrodracs_demo:
    - db/demo.sql
    - src/main/java/demo/model/Contact.java
verified:
  cyrodracs: df16be6
  cyrodracs_frontend: a6e9412
  cyrodracs_demo: 374c7f0
---

# Tutorial: build an application

This tutorial builds a small application step by step with the built-in
**config editor** ({cls}`AppConfigEditorView`): a list of contacts with a
form to edit them, a second list that shows only the newsletter readers,
and a table of a contact's addresses inside the contact form. No
programming is needed for most steps; where the editor does not offer a
field yet, the tutorial says so and shows the way around it.

Every value used below is the one in the real **configuration**
({cls}`AppConfig`) of the framework's demo app, a small contact book
({doc}`/dev/demo-app`). Its configuration is stored in the demo's database
dump `cyrodracs_demo/db/demo.sql`, from which the dev app builds its
database `cyrodracs_db/demo.db`, so you can compare your result with the
finished example at any time: every step names the screen of the demo
where you see it. What the configuration is and how its parts refer to
each other: {doc}`/concepts/configuration`.

```{admonition} Why the contact entities?
:class: note

The configuration can only refer to entity classes that exist in the
backend: the JPA entities of the application's model package, each under a
name derived from its class. In the demo these are `CONTACT` (persons and
organisations), `ADDRESS`, `PHONE_NUMBER`, `EMPLOYMENT`, `COUNTRY`, `TAG`,
`CONTACT_2_TAG`, `EVENT_SERIES`, `EVENT` and `REGISTRATION`. The
configuration editor's drop-down {ui}`Entity` offers all of them in
alphabetical order. This tutorial uses `CONTACT`, `COUNTRY` and `ADDRESS`.
A new kind of record (say, a book) needs Java code first; see
{doc}`../dev/framework-vs-app`. Everything else in this tutorial (lists,
forms, filters, renderers) is pure configuration.
```

## Before you start

- The demo runs: `cyrodracs_demo/dev-app.sh start`, then open
  `http://localhost:8384` ({doc}`setup`).
- You know the terms *entity provider*, *entity renderer*, *data form* and
  *view node*; see {doc}`/concepts/configuration` or {doc}`/intro/glossary`
  if not.
- The demo's database already holds the full configuration. Pick new codes
  (for example {val}`myContacts` instead of {val}`allContacts`), because
  codes must be unique within their kind. Nothing can break for good:
  `cyrodracs_demo/dev-app.sh reset` builds the database again from the
  dump.

## The config editor in two minutes

Open the {ui}`Admin` tab, then {ui}`Config editor`. The screen has two parts:

- {ui}`Config Tree` on the left. The top node is the root of the
  configuration. An empty database gets a root called `default`
  automatically when the backend starts. Below it are five collections:
  {ui}`dataForms`, {ui}`entityProviders`, {ui}`entityRenderers`,
  {ui}`viewTree` and {ui}`expressions`. Collections are shown in grey italics
  with a folder icon; everything else is an element you created.
- The **detail panel** ({cls}`AppConfigDetailPanel`) on the right.
  **Double-click** a node (or select it and press Enter) to open it there.
  Arrow keys move through the tree; typing letters searches node names. The
  {ui}`Reload` button in the tree header loads the configuration again.

What the detail panel shows depends on the node:

| Double-clicked node | Panel | Buttons |
|---|---|---|
| A collection, e.g. {ui}`entityProviders` | An *Add …* form for a new child | {ui}`Add` |
| An element, e.g. the provider {cfg}`allContacts <EntityProvider>` | Its fields | {ui}`Save`, {ui}`Copy`, {ui}`Delete` |

{ui}`Copy` asks for a {ui}`New code` and duplicates the element with
everything below it. {ui}`Delete` removes the element and all its children
after a confirmation. Every change is written to the database and takes
effect at once.

After {ui}`Add`, the new element appears in the tree, but the panel closes.
Double-click the new element to set the fields that the *Add* form does
not offer.

To clear a field, empty it (or choose {ui}`(none)`) and click {ui}`Save`.

## Step 1: an entity renderer

A related entity, such as a contact's nationality (a country), needs an
**entity renderer** ({cls}`EntityRenderer`): a template that turns it into
text. Create it first, because lists and forms refer to it. Why lists need
renderers: {doc}`/concepts/showing-data`.

1. Double-click {ui}`entityRenderers`. The panel shows {ui}`Add EntityRenderer`.
2. {ui}`Code`: {val}`countryCaption`. {ui}`Entity`: `COUNTRY`.
   Click {ui}`Add`.
3. Double-click the new {cfg}`countryCaption <EntityRenderer>`. Fill in
   {ui}`Mustache Template` (field {attribute}`template <EntityRenderer>`) and
   click {ui}`Save`:

   ```text
   {{name}} ({{code}})
   ```

   `{{name}}` inserts an attribute of the country
   ({attribute}`name <Country>`), so the country {rec}`Austria <Country>`
   is shown as {ui}`Austria (AT)`. While you type `{{`, the editor
   suggests the attributes of the chosen entity.

A template can also follow a relation with a dot and show a part only when
a value exists. The demo's address renderer
{cfg}`addressCaption <EntityRenderer>` (entity `ADDRESS`) shows the
country's code, or a note when the address has no country:

```text
{{street}}, {{postalCode}} {{city}}{{#country}} ({{country.code}}){{/country}}{{^country}} (no country){{/country}}
```

`{{#x}}…{{/x}}` is shown only if `x` has a value (for a yes/no value: only
for yes), `{{^x}}…{{/x}}` only if it has none. The shortest renderer of the demo is
{cfg}`contactName <EntityRenderer>` with the template {val}`{{name}}`.

## Step 2: entity providers

An **entity provider** ({cls}`EntityProvider`) says which entities to load.
Create two:

1. Double-click {ui}`entityProviders` ({ui}`Add EntityProvider`).
2. {ui}`Code`: {val}`allCountries`, {ui}`Entity`: `COUNTRY`, {ui}`Add`.
3. Again: {ui}`Code`: {val}`allContacts`, {ui}`Entity`: `CONTACT`, {ui}`Add`.

A provider without filter loads all entities of its type. Each provider in
the tree has two collections:

- {ui}`sortFields` ({attribute}`sortFields <EntityProvider>`): double-click
  it for {ui}`Add Sort Field` with {ui}`Code`, {ui}`Field (dot-path)` and
  {ui}`Direction`. The provider {cfg}`allCountries <EntityProvider>`, for
  example, has the sort field {cfg}`sortByName <SortField>` with field
  {attribute}`name <Country>` and direction `ASC`.
- {ui}`filter` ({attribute}`filter <EntityProvider>`): see Step 6.

## Step 3: a data form

A **data form** ({cls}`DataForm`) is the form for creating and editing one
kind of entity. What a form is made of: {doc}`/concepts/building-a-form`.

1. Double-click {ui}`dataForms`. The panel shows {ui}`Add DataForm` with only
   a {ui}`Code`: enter {val}`contactForm` and click {ui}`Add`.
2. Double-click the new {cfg}`contactForm <DataForm>`, choose {ui}`Entity`
   `CONTACT` and click {ui}`Save`. Set the entity before adding fields:
   only then does the editor offer the {ui}`Data Binding` field and its
   suggestions.
3. Below {cfg}`contactForm <DataForm>`, double-click {ui}`elements`
   ({ui}`Add DataFormElement`) and add the fields, the **form elements**
   ({cls}`DataFormElement`). {ui}`Code` is the element's name; {ui}`Type` is
   the input (see {doc}`/reference/element-types`); {ui}`Data Binding`
   ({attribute}`dataBinding <DataFormElement>`) is the attribute of the
   contact that the field shows and changes. While typing a binding the
   editor proposes attributes; the {ui}`Browse attributes` button opens a
   picker. Tick {ui}`Editable` for all four fields: a new field starts as
   not editable and would be shown with a lock.

   | Code | Type | Data Binding | Entity Provider | Entity Renderer |
   |---|---|---|---|---|
   | {val}`kind` | `RADIO_GROUP` | {attribute}`kind <Contact>` | | |
   | {val}`firstName` | `INPUT_STRING` | {attribute}`firstName <Contact>` | | |
   | {val}`lastName` | `INPUT_STRING` | {attribute}`lastName <Contact>` | | |
   | {val}`nationality` | `ENTITY_SELECT` | {attribute}`nationality <Contact>` | {cfg}`allCountries <EntityProvider>` | {cfg}`countryCaption <EntityRenderer>` |

   The radio buttons of {val}`kind` (person or organisation) come from the
   values of the attribute's enum. The {ui}`Entity Provider` and
   {ui}`Entity Renderer` fields
   ({attribute}`entityProviderRef <DataFormElement>`,
   {attribute}`entityRendererRef <DataFormElement>`) appear only when the type
   is `ENTITY_SELECT`. The provider supplies the choices, the renderer their
   text; the dropdown stays empty unless both are set.

   ```{known-issue}
   A form element has no label field yet: the form shows the element's code
   as the field label ({ui}`nationality`, not {ui}`Nationality`). Choose codes
   that read well.
   ```

The fields appear in the form in the order you add them. The contact's
{attribute}`name <Contact>` is not a field: the contact class fills it
when it is saved ("Berger, Anna" for a person, the organisation's name for
an organisation). The real {cfg}`contactForm <DataForm>` has many more
fields; the person fields show only for a person and the organisation
fields only for an organisation. That is a visibility rule, explained in
{doc}`howtos`. Try it in the demo: {ui}`Contacts` › {ui}`All contacts`,
open a contact and switch its {ui}`kind`.

## Step 4: a list view

The list view is what users see in the {ui}`App` tab: an entry in the
navigation tree that opens a table. It is a **view node** ({cls}`ViewNode`);
how view nodes make up the navigation: {doc}`/concepts/screens-and-navigation`.

1. Double-click {ui}`viewTree` ({ui}`Add ViewNode`) and fill in:

   | Field | Value |
   |---|---|
   | {ui}`Code` | {val}`contacts` |
   | {ui}`View Node Type` | `ENTITY_LIST` |
   | {ui}`Label` | {val}`All contacts` |
   | {ui}`Entity Provider` | {cfg}`allContacts <EntityProvider>` |
   | {ui}`Data Form` | {cfg}`contactForm <DataForm>` |

   Click {ui}`Add`. A view node needs a {ui}`View Node Type`: one without
   it is not shown in the {ui}`App` tab, and {ui}`Config issues` warns about
   it. The {ui}`Label` ({attribute}`label <ViewNode>`) is the
   text in the navigation tree. The {ui}`Data Form`
   ({attribute}`dataFormRef <ViewNode>`) is used for the table's {ui}`Add`
   button and the {ui}`Edit` icon in each row; without it the list is
   read-only (rows can still be deleted). {ui}`Entity Provider` offers only
   providers without an expression filter: a list view does not run
   expressions.
2. Below the new view node, double-click {ui}`tableColumns`
   ({ui}`Add TableColumn`) and add one **table column** ({cls}`TableColumn`)
   per row of the table below. {ui}`Key (entity attribute, dot-path)`
   ({attribute}`key <TableColumn>`) says which attribute the column shows,
   with suggestions from the provider's entity;
   {ui}`Header (display text)` ({attribute}`header <TableColumn>`) is the
   column title.

   | Code | Key | Header | Renderer |
   |---|---|---|---|
   | {val}`col_name` | {attribute}`name <Contact>` | {val}`Name` | |
   | {val}`col_kind` | {attribute}`kind <Contact>` | {val}`Kind` | |
   | {val}`col_nationality` | {attribute}`nationality <Contact>` | {val}`Nationality` | {cfg}`countryCaption <EntityRenderer>` |

   {attribute}`nationality <Contact>` is a related entity, so the column
   needs a renderer (field {ui}`Renderer (for relationship columns)`,
   {attribute}`entityRendererRef <TableColumn>`); without one the cell shows
   the country's id. The checkbox {ui}`Restrict filter options to visible rows`
   ({attribute}`restrictByVisibleRows <TableColumn>`) can stay on;
   {doc}`howtos` explains it.

Columns appear in the order you add them. The real list
{cfg}`contacts <ViewNode>` also shows the e-mail, {ui}`Active` and
{ui}`Created`. How provider, view node and renderer work together:
{doc}`/concepts/showing-data`.

In the demo the list sits in a group: {cfg}`grpContacts <ViewNode>`, type
`GROUP`, label {val}`Contacts`. A group is a view node that only holds
other view nodes in its {ui}`children`; it opens nothing itself.

```{known-issue}
The navigation tree shows five levels of view nodes. A list or group
nested deeper is stored in the configuration but does not appear in the
{ui}`App` tab (the demo lists this as gap 19 on its page
{ui}`What the framework does not do (yet)`). Keep the tree at most five
levels deep.
```

## Step 5: try it

Switch to the {ui}`App` tab. The navigation tree on the left now has the
entry {ui}`All contacts`; double-click it. (In the demo:
{ui}`Contacts` › {ui}`All contacts`.)

- The table shows {codeval}`10 <cyrodracs_frontend/lib/app/app_view.dart _pageSize>`
  contacts per page, with page buttons below.
- Every column header has a filter input that fits the attribute: text for
  {attribute}`name <Contact>`, a choice of the values for the enum
  {attribute}`kind <Contact>`, a picker for
  {attribute}`nationality <Contact>` (the renderer needs search fields for
  it, see {doc}`howtos`). These come automatically from the attribute
  types; see {doc}`/reference/filters`.
- The {ui}`Add` button and the {ui}`Edit` icon open the
  {cfg}`contactForm <DataForm>` form. Pick a nationality from the dropdown
  and click {ui}`Submit`; the contact is saved and the table returns.

## Step 6: a filtered list

A provider can carry a fixed **filter** ({cls}`FilterNode`). The demo has a
list {ui}`Newsletter readers` that shows only the active contacts who want
the newsletter and have an e-mail address. Its provider
{cfg}`newsletterReaders <EntityProvider>` has this filter tree:

```text
newsletterReader   AND_GROUP
├─ wantsNewsletter COMPARISON  newsletter EQUALS true
├─ isActive        COMPARISON  active EQUALS true
└─ hasEmail        COMPARISON  email IS_NOT_NULL
```

To build it:

1. Add a provider {val}`newsletterReaders` with entity `CONTACT` (as in
   Step 2).
2. Below it, double-click {ui}`filter`. The panel shows
   {ui}`Add Filter Condition`. {ui}`Code` {val}`newsletterReader`,
   {ui}`Filter Type` `AND_GROUP`, {ui}`Add`.
3. Below the new {cfg}`newsletterReader <FilterNode>`, double-click
   {ui}`children` and add the three conditions, each with {ui}`Filter Type`
   `COMPARISON`: {val}`wantsNewsletter` with {ui}`Field (dot-path)`
   {attribute}`newsletter <Contact>`, {ui}`Operator` `EQUALS`, {ui}`Value`
   {val}`true`; {val}`isActive` the same with
   {attribute}`active <Contact>`; {val}`hasEmail` with
   {attribute}`email <Contact>` and `IS_NOT_NULL`, which needs no value.
4. Create the view node. The quickest way: double-click the view node
   {cfg}`contacts <ViewNode>`, click {ui}`Copy`, enter the new code
   {val}`newsletter`, then open the copy and change {ui}`Label` to
   {val}`Newsletter readers` and {ui}`Entity Provider` to
   {cfg}`newsletterReaders <EntityProvider>`. The copy keeps all columns.
5. Clear {ui}`Allow add` and {ui}`Save`: a contact added in this list would
   not necessarily be a newsletter reader. Editing stays
   ([how-to](howtos.md#switch-off-the-add-button)).

Try it in the demo: {ui}`Contacts` › {ui}`Filter examples` ›
{ui}`Newsletter readers`. The same group holds more examples, one per
operator: {ui}`Needs attention` (an `OR_GROUP`), {ui}`E-mail ending in .at`
(`LIKE`), {ui}`Founded before 1900` (`LESS_THAN`).

A single comparison also works directly under {ui}`filter`: the provider
{cfg}`persons <EntityProvider>` of the list {ui}`Persons` has only
{cfg}`isPerson <FilterNode>`, {attribute}`kind <Contact>` `EQUALS`
{val}`PERSON`. A group makes it easy to add more conditions later. A
provider uses only one root filter node, so put further conditions under
the group's {ui}`children`. The operators are listed in
{doc}`/reference/filters`.

Users can still use the column filters in this list; they narrow the
provider's result but never widen it ({doc}`/concepts/showing-data`).

## Step 7: an embedded table (grid)

A form can contain a table of the records that belong to the edited
record, its children. In the demo, the contact form
{cfg}`contactForm <DataForm>` has the elements
{cfg}`phones <DataFormElement>` and {cfg}`addresses <DataFormElement>` of
type `GRID`: they list the contact's phone numbers and addresses and let
the user add, edit and remove them. How forms show related records:
{doc}`/concepts/related-data`.

**The shortest configuration** of such a table names two things: the form
for one row, and the attribute of a row that points to the edited record.
The phone table is exactly that:

```text
phones                     GRID
├─ dataFormRef             phoneNumberForm
├─ parentReference         contact
└─ tableColumns
   ├─ col_type                 key type                 header Type
   ├─ col_number               key number               header Number
   ├─ col_country_callingCode  key country.callingCode  header Calling code
   └─ col_preferred            key preferred            header Preferred
```

- **Row form.** The grid's {attribute}`dataFormRef <DataFormElement>`
  ({ui}`Data Form` in the editor) is the form that opens for a new or an
  existing row, {cfg}`phoneNumberForm <DataForm>`, like the form of a
  list view. Its entity also says what the rows are: `PHONE_NUMBER`.
- **Parent reference.** {attribute}`parentReference <DataFormElement>`
  names the attribute of a row that points to the contact,
  {attribute}`contact <PhoneNumber>`. It keeps only the rows of the contact
  being edited, and it links new rows: the row form's
  {cfg}`contact <DataFormElement>` field (bound to that attribute) shows the
  contact, locked, and the server sets it on save.
- **Columns.** Double-click the element's {ui}`tableColumns` collection
  ({ui}`Add GridTableColumn`). The fields are the same as for list columns;
  a key can follow a relation ({attribute}`country.callingCode <PhoneNumber>`).

Without an entity provider the rows are sorted by id. **The address
table** adds two refinements:

```text
addresses                  GRID
├─ entityProviderRef       allAddresses   (sort: city ASC)
├─ dataFormRef             addressForm
└─ parentReference         contact

addressForm                DataForm
└─ label                   Address
```

- **A provider for the sort.** {cfg}`allAddresses <EntityProvider>` has no
  filter; it only sorts the rows by city. A provider can also add filters;
  they apply on top of the parent reference.
- **A label.** The row form's {attribute}`label <DataForm>` names a row in
  the {ui}`+` tooltip ({ui}`Add Address`) and in the path above a new
  row's form ({ui}`New Address`); without it the form's code is used.

To build such a grid:

1. Create the form for one row (here {cfg}`addressForm <DataForm>`).
   It can have a normal selection list for the parent.
2. In the parent form's {ui}`elements`, add an element with {ui}`Type`
   `GRID`. The editor shows a {ui}`tableColumns` collection below it; add the
   columns there.
3. Double-click the element: with {ui}`Type` `GRID` it offers the
   {ui}`Entity Provider` (optional), the {ui}`Data Form`, the checkbox
   {ui}`Allow add` (unchecked hides {ui}`+`, editing stays) and the
   {ui}`Parent reference`: the row's references to the form's entity type
   (here only {val}`contact`). Choose the data form and the parent
   reference, tick {ui}`Editable` (a table that is not editable is
   read-only: no {ui}`+`, no edit, no delete), {ui}`Save`.

   The {ui}`Config issues` tab reports a grid with neither provider nor
   data form, a provider and data form of different entity types, and a
   parent reference that does not point to the form's entity type.
4. Optionally give the row form a {attribute}`label <DataForm>`; it is not
   in the editor yet, set it as described in
   [Set a field the editor does not show](howtos.md#set-a-field-the-editor-does-not-show).

While the parent record is still new (not saved yet), rows added in the
grid are kept as *pending* and saved together with the parent; the server
then sets their parent reference. A grid without parent reference cannot
link new rows: saving pending rows of such a grid is refused. A grid that
its visibility rule hides when the parent is saved drops its pending rows.

Try it in the demo: {ui}`Contacts` › {ui}`All contacts`, open a contact,
and add an address in its {ui}`addresses` table.

## What you built

| Element | Code | Role |
|---|---|---|
| Entity renderer | {cfg}`countryCaption <EntityRenderer>` | Country as text in lists and dropdowns |
| Entity providers | {cfg}`allCountries <EntityProvider>`, {cfg}`allContacts <EntityProvider>`, {cfg}`newsletterReaders <EntityProvider>` | What to load |
| Data form | {cfg}`contactForm <DataForm>` | Create and edit a contact |
| View nodes | {cfg}`contacts <ViewNode>`, {cfg}`newsletter <ViewNode>` | The list entries in the {ui}`App` tab |
| Grid elements | {cfg}`phones <DataFormElement>`, {cfg}`addresses <DataFormElement>` in {cfg}`contactForm <DataForm>` | Phone numbers and addresses of a contact |

Next: {doc}`howtos` for selection lists that depend on other fields, required
fields and visibility rules. All elements and fields are listed in
{doc}`/reference/config`.

## Good to know

- **The order cannot be changed in the editor.** Columns, form fields and
  view nodes appear in the order they were created. To move one, delete and
  add it again.
- **A new expression has only a code.** The {ui}`Add Expression` form under
  {ui}`expressions` asks only for the code; open the expression afterwards to
  set type, base class and source.
- **Where this is in the code.** How the editor reads and writes the
  configuration is described for developers in
  {doc}`../dev/workflows/config-editor`.
