---
examples: demo          # {cfg} names come from the demo's configuration
covers:
  cyrodracs:
    - framework/src/main/java/sciens/cyrodracs/graphql/controller/AppConfigQueryController.java
    - framework/src/main/java/sciens/cyrodracs/graphql/controller/DataFormQueryController.java
    - framework/src/main/java/sciens/cyrodracs/graphql/controller/DataMutationController.java
    - framework/src/main/java/sciens/cyrodracs/graphql/controller/ViewQueryController.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/DataFormPersistenceService.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/DataFormEvaluationService.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/EntitySelectService.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/GridDataService.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/GridSurfaceResolver.java
    - framework/src/main/java/sciens/cyrodracs/expression/EditorEntityBuilder.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/value/ValueConverter.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/DataFormElement.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/DataFormSaveService.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/EditabilityRule.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/ConfigIntegrityChecker.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/UniqueRules.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/value/DecimalScaleIntegrator.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/ValidityRule.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/ValidityResult.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/value/InvalidValueException.java
  cyrodracs_frontend:
    - lib/widgets/widget_registry.dart
    - lib/app/app_view.dart
    - lib/basic/form_renderer_view.dart
    - lib/core/models/editor_stack.dart
    - lib/core/models/data_form_element.dart
    - lib/core/models/form_values.dart
    - lib/app_config_editor/app_config_service.dart
    - lib/core/models/app_config_node.dart
    - lib/basic/entity_form_data_source.dart
    - lib/core/configured_forms.dart
    - lib/core/description.dart
    - lib/core/list_source.dart
    - lib/basic/provider_list_query.dart
    - lib/core/form_controller.dart
    - lib/core/record_model.dart
    - lib/widgets/fields/field_model.dart
    - lib/widgets/fields/field_ids.dart
    - lib/widgets/fields/field_message.dart
    - lib/theme/field_colors.dart
    - lib/theme/token_theme.dart
    - lib/core/tokens.dart
    - lib/widgets/fields/year_picker_field.dart
    - lib/widgets/fields/select_field.dart
    - lib/widgets/fields/radio_group_field.dart
    - lib/widgets/action_button.dart
    - lib/widgets/checking_marker.dart
    - lib/widgets/grid/form_grid.dart
    - lib/core/form_data_source.dart
    - lib/core/events.dart
    - lib/core/reactions.dart
    - lib/widgets/core_node_scope.dart
    - lib/core/display.dart
    - lib/widgets/display/display_widget.dart
verified:
  cyrodracs: 5350db1
  cyrodracs_frontend: fee6982
---

# Opening, editing and saving a form

A **data form** ({cls}`DataForm`), or form for short, edits one entity,
for example one contact. It is a list of **elements**
({cls}`DataFormElement`): text fields, date pickers, selects of related
entities, and **grids** (element type `GRID`) that show the entity's child
rows. This page follows one form from the edit click in a list view
through editing to the single request that saves everything.

*The idea behind it, without code:* {doc}`/concepts/building-a-form`.

The running example is the demo's form {cfg}`contactForm <DataForm>`
(label {ui}`Contact`). No single demo form has every part this page
follows, so three of its neighbours help out:

| Form › element | Type | Binds to |
|---|---|---|
| {cfg}`contactForm <DataForm>` › {cfg}`nationality <DataFormElement>` | `ENTITY_SELECT` (searchable: 249 countries) | {attribute}`nationality <Contact>` |
| {cfg}`contactForm <DataForm>` › {cfg}`addresses <DataFormElement>` | `GRID` | rows from the entity provider {cfg}`allAddresses <EntityProvider>` |
| {cfg}`phoneNumberForm <DataForm>` › {cfg}`callingCode <DataFormElement>` | `INPUT_STRING`, not editable, reloads on change of `country` | `country.callingCode` |
| {cfg}`employmentForm <DataForm>` › {cfg}`workplace <DataFormElement>` | `ENTITY_SELECT`, reloads on change of `employer`, filtered by the employer | {attribute}`workplace <Employment>` |

The grid lists the contact's addresses (entity {cls}`Address`). Its
**row form** ({attribute}`dataFormRef <DataFormElement>`, here
{cfg}`addressForm <DataForm>`) opens for a new row and for editing a row;
for a new row, the grid's parent reference fills that row's field
{attribute}`contact <Address>` with the contact being edited. For the
parts about field evaluation, the example is the form
{cfg}`employmentForm <DataForm>`, where the workplace select depends on
the selected employer.

**Before this starts**, the user has opened a list view (see
{doc}`list-view`). Its {cls}`ViewNode` names the form to use for editing
({attribute}`dataFormRef <ViewNode>`); for the list {ui}`All contacts`
({cfg}`contacts <ViewNode>`, {ui}`Contacts` › {ui}`All contacts`) that is
{cfg}`contactForm <DataForm>`.

## In short

1. The user clicks the edit icon of a row (or the add button above the
   table for a new entity).
2. The frontend loads the configuration, builds the form definition from
   it and asks the backend for the field values: of the stored entity
   (query `dataFormData`), or for a new one the entity's own defaults
   (query `dataFormDefaults`).
3. The form is shown. At the same time, each grid loads its rows (query
   `gridData`) and the backend evaluates the form once (query
   `evaluateDataForm`): which elements are visible, which options each
   entity select offers, which elements a rule makes editable, and the
   current values of read-only dotted fields.
4. While the user edits, a change to a field that other elements depend on
   triggers a new evaluation for just those elements.
   A stored record is checked once against its **validity rules** (query
   `checkDataForm`); after that a changed field is checked when the user
   leaves it, a picked value at once, a year stepped with the arrows of a
   `YEAR_PICKER` 300 ms after the last click. A message stands under its field.
5. Rows added to a grid while the parent entity is still new are kept in
   the browser as **pending children** ({cls}`PendingChild`).
6. {ui}`Submit` checks mandatory fields and formats, then asks
   `checkDataForm` again; a message stops it. Otherwise it sends one
   mutation `saveDataFormData` with the field values (of a new entity only
   the fields the user changed) and all pending children. The backend first checks filtered selects and
   editability rules in a read-only transaction, then saves parent and
   children in one database transaction, checking mandatory fields and
   unique constraints. If anything fails, nothing is saved.

## Sequence diagram

```{uml} ../../diagrams/workflow-forms.puml
:caption: Opening, editing and saving a form — click to enlarge
:alt: Sequence diagram from the edit click through loading the form definition and values, grid data and form evaluation, editing with re-evaluation, adding a pending grid row, to saving everything in one transaction
```

## Step by step

### 1. Opening the form

In the list view, each row has an edit icon if the {cls}`ViewNode` has a form
({attribute}`dataFormRef <ViewNode>`). The icon calls `_editEntity` in {cls}`AppView`
(`lib/app/app_view.dart`); the add button above the table calls
`_addEntity`. Both call `_pushEditor` with the form code; only
`_editEntity` passes an entity id.

`_pushEditor` does two things:

- **Form definition.** It asks the data source for the forms
  (`EntityFormDataSource.loadForms`), which loads the whole configuration
  again with the query `appConfig` (`AppConfigService.fetchTree`). The
  form is read from it as a **form description**
  ({cls}`FormDescription` with one {cls}`ElementDescription` per element,
  `lib/core/description.dart`; `ConfiguredForms.form` in
  `lib/core/configured_forms.dart`): plain objects that say what the
  renderer draws. They hold the elements with type, data binding,
  entity provider and renderer, {attribute}`reloadOnChangeOf <DataFormElement>`,
  {attribute}`mandatory <DataFormElement>`, and for grids the table columns,
  the row form ({attribute}`dataFormRef <DataFormElement>`, with
  {attribute}`allowAdd <DataFormElement>` and the form's
  {attribute}`label <DataForm>`) and the **parent reference**
  ({attribute}`parentReference <DataFormElement>`).
  Loading it fresh means a form always reflects the latest configuration.
- **Values.** It asks the frame's data source
  ({cls}`EntityFormDataSource`, `lib/basic/entity_form_data_source.dart`,
  which holds every request the form sends). For an existing entity
  that is the query `dataFormData(dataFormCode, entityId)`. {cls}`DataFormQueryController` hands
  it to `DataFormPersistenceService.load`, which finds the entity by id
  and reads, for each element, the property its data binding
  ({attribute}`dataBinding <DataFormElement>`) names (or the element code if
  there is no binding). The binding may be a **dotted path** through a
  relation, such as `country.callingCode`; it is followed with
  `ColumnRenderer.resolveValue`, and an empty step gives an empty value. A
  related entity is returned as its id, a decimal (`BigDecimal`) as text
  with all the digits of its scale (`FormValues.toClient`): the price of
  the event {rec}`Summer party · 2026 <Event>` arrives as `"12.50"`. As a
  JSON number it would reach the web app as 12.5. The scale itself is set
  when the record is loaded: SQLite stores 12.50 as the number 12.5, and
  {cls}`DecimalScaleIntegrator` gives every `BigDecimal` attribute its
  column's scale back (`@Column(scale)`, else 2). Grid elements are
  skipped; they load their own rows.

  For a new entity it sends `dataFormDefaults(dataFormCode)` instead:
  `DataFormPersistenceService.loadDefaults` creates a fresh instance of
  the form's entity (its no-arg constructor; nothing is saved) and reads
  its values the same way. So a new contact starts with Active ticked
  ({attribute}`active <Contact>` is `true` in the entity class) and a new
  employment with a workload of 100; a field without a default is empty.

The result becomes an {cls}`EditorFrame` (`lib/core/models/editor_stack.dart`) that
is pushed onto the {cls}`EditorStack`. The frame owns the form's
**form controller** ({cls}`FormController`, `lib/core/form_controller.dart`),
made on that data source: it holds the form's values, the values it
started with, the touched elements and the pending children in a
{cls}`RecordModel` and a list model, so they outlive the form widget,
which is built anew whenever the user comes back from a row's form. The
stack ends the controller (`dispose`) on every way out: back after a
save, back by the path, another list entry, closing the screen; an
answer that arrives later is dropped. The stack is what allows nested editing:
opening a grid row's form pushes a second frame on top, and the path above
the form shows every open frame, so the user can jump back to any of them.
Leaving with unsaved changes asks for confirmation first: the form sets
the values it starts with once (`startOnce`, the frame's `baseline`), and
`EditorFrame.hasUnsavedChanges` compares them with the
current values (`formValuesEqual` in `lib/core/models/form_values.dart`: empty
text equals no value, `12.0` equals `12`, the text `"12.50"` equals the
number 12.5), or finds pending children.

### 2. Rendering the elements

`_buildEditorView` shows the top frame as a {cls}`FormRendererView`
(`lib/basic/form_renderer_view.dart`) with the frame's controller. On
start it fills the controller's values:
a value fixed by the frame wins (the parent of a new table row, see
step 5), then the loaded value (of a new entity: its defaults),
otherwise no value (an empty list for multiple choices). An empty
checkbox or toggle is shown unticked, an empty slider at its minimum, an
empty rating without a star, but the value stays empty. Every field
widget starts with its value and reports each change through
`_updateValue`; empty text is stored as no value (`null`). A tap on the
star that is the current rating clears it. `_updateValue` also notes the
element as **touched** (the set is the controller's record model,
`EditorFrame.touched`, so it outlives the form when it is rebuilt). The
messages of the check, the evaluation's answers and "first evaluation
done" start anew each time the form is shown (`beginView`), as do the
focus and what is being typed, which stay in the widget. A form shown
outside the editor stack makes its own controller and ends it when it
closes.

**The "checking" marker.** The controller is *checking*
(`FormController.checking`) while one of its checks, evaluations, loads
or saves is in flight ({ui}`Submit` runs its check and its save as one,
through `track`) and from the moment the form is shown until its first
evaluation has answered; `checksDone` counts how often that ended. The
renderer draws this as one semantics node beside the form's scroll view
({cls}`CheckingMarker`, `lib/widgets/checking_marker.dart`), with the
test ID `form.<form>.checking` or `form.<form>.checked.<n>`. It has no
label, no role and no action, is one pixel in size and takes no taps, so
a user sees and hears nothing of it; the browser tests wait on it (see
the Developer Guide page on testing).

**Field widgets.** Each element type is drawn by a field widget of
`lib/widgets/fields/` (one file each, for example {cls}`TextInputField`,
{cls}`SelectField`, {cls}`YearPickerField`). A field widget takes a value
model ({cls}`ValueModel`: the value, read-only and a message) and a label;
it reads the value once when it is built and writes the user's changes
into the model. The form passes a {cls}`BoundValueModel`, a view of one
field of the controller's record model: it reads the record's value and
hands every change to `_updateValue`. The renderer gives a widget its
test ID base `field.<form>.<element>`; a widget names its parts (`.up`,
`.year.2024`, `.search`) only through `partTestId`, and takes its colours
only from {cls}`FieldColors`, which reads the design tokens
({cls}`DesignTokens` in `lib/core/tokens.dart`) from the theme. A widget with
its own buttons says how the value changed: the year picker
({cls}`YearPickerField`) writes `ChangedBy.pick` for a year taken from
its grid (checked at once) and `ChangedBy.step` for its arrows (checked
300 ms after the last click by a `Debouncer` that any other check
cancels). Date and time
pickers use ISO text: `2026-12-12`, `10:30`, `2026-12-12T10:30`, and
`2026-12-12/2026-12-19` for a range. A `SELECT` whose stored value is not
among its options shows it as an extra, disabled entry.

**Choices from an enum.** A `SELECT` or `RADIO_GROUP` bound to a Java enum
attribute offers the enum's constants, in declaration order and shown as
they are (`HOME`, `WORK`, `POSTAL`, `OTHER` for the `SELECT`
{attribute}`type <Address>` in {cfg}`addressForm <DataForm>`; `MOBILE`,
`LANDLINE`, `FAX` for the `RADIO_GROUP` {attribute}`type <PhoneNumber>` in
{cfg}`phoneNumberForm <DataForm>`); the stored value is the
constant's name. Nothing is configured for this: after every build of the
configuration, `ConfigIntegrityChecker` resolves each element's binding and
fills `DataFormElement.options` from the enum. The configuration query
carries them (`options` in the `AppConfigFields` fragment), `AppConfigNode`
keeps them, and `ConfiguredForms` puts them into the form's
element description; {cls}`SelectField` lists them after {ui}`(none)`,
{cls}`RadioGroupField` as one radio button each. Other element types and
bindings get no options.

**Editable or locked.** One rule decides whether the form may write an
element: `isWritable` of the element description in the frontend
(`ElementDescription.isWritable`, the same rule as
`DataFormElement.isWritable`), `canWrite` in the backend. Grids have no value of their own; otherwise the element's stored
{attribute}`editable <DataFormElement>` decides. With an
{attribute}`editabilityRule <DataFormElement>` the element counts as
writable and the rule decides per record: the evaluation returns
`editable` for it, and the form (`_canEdit`) keeps the field locked until
that is true. A locked field shows a lock icon
(`field.<form>.<element>.locked`) and is not checked as mandatory. An
editable dotted binding writes through to the related record (in the
demo only its test field `tEmployerWebsite`, bound to `employer.website`;
the demo's own dotted fields are all locked): `DataFormPersistenceService.setProperty` follows the path
and sets the last step on the related entity. Every new element gets
{attribute}`editable <DataFormElement>` `false` (`AppConfigMutationService.addNode`);
the elements that existed before editability was introduced got explicit
values from the database migration `V0001__editable_alignment.sql`.

**Mandatory** elements get a {ui}`*` after the label and a check in the
form: {ui}`Submit` with an empty mandatory field shows
{ui}`<label> is mandatory` below it and sends nothing; the message goes
when the field gets a value. The backend checks again (step 6).

**The message place.** `_buildField` wraps every element the same way,
whatever its state: a focus wrapper around the whole element (one
`FocusNode` per element that cannot take the focus itself, so moving
between a field's text and its own buttons does not count as leaving),
the mandatory check, and a {cls}`FieldMessage` under the field. That place
is always there, empty when the value is fine (test ID
`field.<form>.<element>.invalid`). A message gives the field a red outline
and a red label (the field's input decoration theme) and stands in red
under it. Because nothing else changes, a message appearing or
disappearing never rebuilds the field: it keeps the focus and the cursor.
Inside, each element has a Flutter `Form` of its own around its widget
(without the semantics node a `Form` adds, so screen readers and the
test kit see one form), so typing in one field rebuilds that field only
(one `Form` would rebuild all its fields on every change); {ui}`Submit` validates the form and
every element's own form, and screen readers hear the first message in
form order.
Rows and columns are keyed by element code, so an element that a
visibility rule shows or hides does not rebuild the others either. A
message of a table (a pending row that breaks a rule) stands under the
table.

An element whose type the frontend does not know (or that has no type)
shows a placeholder with the error {ui}`Unknown element type '…'` instead of
a guessed field. The type value is converted once, in
`DataFormElement.resolveType` (`lib/core/models/data_form_element.dart`).

Elements are laid out in rows of a Bootstrap-style 12-column grid. Each
element type maps to a Flutter widget in `_buildField`; for example
`INPUT_STRING` becomes a text field ({cls}`TextInputField`), `DATE_PICKER__YEAR_MONTH` a
month picker ({cls}`YearMonthField`), `YEAR_PICKER` a year with ▲▼ and
a grid of decades ({cls}`YearPickerField`, no range of its own), `ENTITY_SELECT` a dropdown of related
entities ({cls}`_EntitySelectField`, which uses {cls}`SearchableSelectField`
when there are too many to list; its options come with the form's
evaluation, and a search goes through the data source:
`EntityFormDataSource.candidates` sends `entitySelectCandidates` with the
form's current values) and `GRID` an embedded table
({cls}`FormGrid`, `lib/widgets/grid/form_grid.dart`). The display types
`ALERT`, `BADGE`, `CHIP`, `CARD` and `STATUS_DOT` are drawn before any
editability through the widget registry ({cls}`WidgetRegistry`, its
built-ins; an application may register its own builders,
{doc}`/dev/widget-library`): the display widgets in
`lib/widgets/display/` (for example `AlertWidget`), all on the base
{cls}`DisplayWidget`, which takes a value model, a renderer (how the value
becomes text, `DisplayRenderer`; the form uses `plainDisplay` unless the
description names a registered one), a
tone ({cls}`DisplayTone`, parsed from the element's `tone`) and the
element code as label, and never writes its model. A display element is
never writable (`isWritable`, on the backend `canWrite`), so it is neither
checked nor saved; its colours are the tone's token role through
{cls}`FieldColors` (`toneFill`, `onTone`). The form's {ui}`Submit` button, a table's "+" and a
pending row's remove button are drawn from an action model
({cls}`ActionModel`, by {cls}`ActionButton`). The full mapping is in {doc}`/reference/element-types`. The
element code is used as the field label.

### 3. Loading the grid rows

A {cls}`FormGrid` gets the form's data source and its pending rows (the
controller's list of pending rows; the grid shows those added in its own
table). For an existing entity it asks the data source for its rows
(`EntityFormDataSource.rows`), which sends the query `gridData` with the
form code, the element code, the entity id, the current form values and the
user's sort and column filters; the rows it gets back fill the grid's list
of stored rows. The data source also asks which columns can be filtered
(`columnFilterMetadata`).
`ViewQueryController.gridData` calls `GridDataService.getGridData`:

- It asks {cls}`GridSurfaceResolver` which rows the grid shows
  (`resolveRows`): the entity class and the provider to query, here
  {cfg}`allAddresses <EntityProvider>`. The grid's parent
  reference, here {attribute}`contact <Address>`,
  adds the condition "`contact.id` equals the edited contact's id"
  to a copy of the provider's filter (AND). For a record without id the
  grid has no rows, and no query is run. Every service that reads
  a grid's rows asks the same class: the rows and their count, deleting a
  row, column filters and their candidates, enum values, values of pending
  rows, and the configuration check.
- It builds an **editor entity**: a not-persisted copy of the entity being
  edited, filled from the form values (`EditorEntityBuilder.buildFromFormState`).
  Expressions can read it, so the grid can depend on what the user has
  typed but not saved yet. A value that does not fit its attribute (19.5
  in a whole-number field, a bad id) leaves that attribute empty, so the
  grid, the selects and the evaluation keep working.
- The provider adds only its sort, {attribute}`city <Address>`
  ascending. A provider may also have fixed conditions or a filter
  expression ({attribute}`filterInjectableRef <EntityProvider>`); they are
  combined with the parent condition by AND.
- It runs the query (all rows, no paging) and renders each column with its
  renderer, the same way as in a list view:
  {attribute}`country <Address>` with the template `{{name}} ({{code}})`
  ({cfg}`countryCaption <EntityRenderer>`). A grid column can follow a
  relation too: the table {cfg}`staff <DataFormElement>` of the same form
  shows {attribute}`employee.nationality <Employment>` with the same
  renderer.

For a new entity no request is sent; the grid only shows pending rows.
Sorting and column filters in a grid work as in list views; see
{doc}`column-filters`.

### 4. Evaluation: visibility and select options

After the first frame is drawn, {cls}`FormRendererView` calls `_evaluateForm`,
which runs the controller's `evaluate`; the data source sends the query
`evaluateDataForm` (`AppConfigService.fetchFormEvaluation`). The
controller numbers the calls: an answer is applied only to elements no
newer answer has set.
`DataFormEvaluationService.evaluate` builds the editor entity from the form
values (or loads the saved entity if there are none) and puts it into the
expression context as `editor`; the method runs in a read-only
transaction. Then, for every element that has a **visibility rule**
({cls}`VisibilityRule`), an **editability rule** ({cls}`EditabilityRule`), an
entity provider, or a dotted binding while not editable, it computes an
{cls}`ElementState`:

- **visible:** the result of the visibility rule's expression
  (`ExpressionResolver.resolveBoolean`). Elements without a rule stay
  visible. For a GRID the rule also gets the table's stored row count
  (`getGridRowCount()`, see the expressions workflow).
- **options:** for an `ENTITY_SELECT`, the entities of its provider,
  rendered with its renderer (`EntitySelectService.candidates`). If the
  provider has an expression filter
  ({attribute}`filterInjectableRef <EntityProvider>`), that filter
  sees the editor entity. Above
  {codeval}`50 <cyrodracs/framework/src/main/java/sciens/cyrodracs/appconfig/service/EntitySelectService.java SEARCH_THRESHOLD>`
  candidates no options are sent: the state is `searchable`, with
  `totalCount` and the text of the current value (`label`), and the field
  becomes a search field that asks `entitySelectCandidates` with the typed
  text as the user types (at most 50 matches, then
  {ui}`… more, type to narrow`).
- **label instead of options:** a locked `ENTITY_SELECT` (not editable by
  configuration or rule, or named in `lockedElements` by the form because
  it is bound to the parent row) gets only the text of its record
  (`EntitySelectService.renderOne`), or `missing` when the record does not
  exist; the form shows it as text with a lock icon.
- **editable:** for an element with an editability rule, the rule's
  result for the editor entity.
- **value:** for a not editable element with a dotted binding, the value
  read from the editor entity (`value`, with `hasValue` true). So
  `country.callingCode` in {cfg}`phoneNumberForm <DataForm>` follows a
  newly picked country at once, before anything is saved.

The frontend hides invisible elements, gives the selects their options and
shows the evaluated values. Entity selects wait for this first evaluation
and never load an unfiltered list themselves: if the evaluation fails or
brings no options for one, the field shows the message
{ui}`Options could not be loaded, try again` and no options.
How expressions are compiled and run is described in {doc}`expressions`.

**While editing**, every change goes through `_updateValue`. The record
model takes the value, the check of a picked value starts, and then the
change is announced as an **event** ({cls}`ValueChanged`,
`lib/core/events.dart`) that climbs a tree of nodes ({cls}`CoreNode`):
from the element's node to the form controller, to the editor frame, to
the frame of the parent form when this is a row's form, and to the app
({cls}`AppView` holds that root). On the form controller's node listens
the form's **reaction** to {attribute}`reloadOnChangeOf <DataFormElement>`
({cls}`ReloadOnChangeOf`, `lib/core/reactions.dart`, attached when the
form is shown): if another element lists the changed element there, that
element's value is cleared (only if it is writable; a read-only dotted
field keeps its value until the answer brings the new one), the element
gets the command `reload` (the form forgets the text it showed for it),
and `evaluateDataForm` is sent again with `changedElement`. The calls are
numbered: a late answer of an older call is not applied to an element a
newer answer has set. Then only the changed field is drawn again (and an
element that was cleared); the rest of the form and its tables stay as
they are until an answer arrives. A widget can send its own event up the
same tree with `context.emit(…)` ({cls}`CoreNodeScope`,
`lib/widgets/core_node_scope.dart`, makes the element's node the nearest
one). The backend then evaluates only the affected elements:
`resolveAffectedElements` follows the
{attribute}`reloadOnChangeOf <DataFormElement>` links from the
changed element, including indirect ones.

Example from the form {cfg}`employmentForm <DataForm>`: the element
{cfg}`workplace <DataFormElement>` has
{attribute}`reloadOnChangeOf <DataFormElement>` =
{cfg}`employer <DataFormElement>`, a visibility rule with the
expression {cfg}`employerSelected <Expression>` and the provider
{cfg}`addressesOfEmployer <EntityProvider>`, whose filter
{cfg}`addressesOfEmployerFilter <Expression>` keeps only the addresses of
the employment's employer. On a new employment it is hidden. When the user
picks an employer, the backend builds an {cls}`Employment` with that
employer, the visibility rule returns true, and the select shows only that
employer's addresses. Try it: {ui}`Contacts` › {ui}`Employments`, {ui}`+`.

### 5. Adding grid rows, also before the parent is saved

The grid's add button opens the grid's row form
({attribute}`dataFormRef <DataFormElement>`): for
{cfg}`addresses <DataFormElement>` the form
{cfg}`addressForm <DataForm>`. Its tooltip names the form's
title ({attribute}`label <DataForm>`), here {ui}`Add Address`.
The button is shown while {attribute}`allowAdd <DataFormElement>` is on;
the row's edit button opens the same form either way
(`_rowForm`, `_rowFormTitle` in {cls}`FormRendererView`). The add button
calls the grid's `onAddRow`, the edit button `onEditAction`; both call
`onGridAction` with the row form's code, which makes
{cls}`AppView` push a second editor frame for that form (`_pushEditor`).
Because the grid has the parent reference
{attribute}`contact <Address>`, the new frame
gets a **parent link** (`EditorFrame.parentLink`): the parent's form, the
grid element and the parent's id. The child form's element whose data
binding equals the parent reference, here
{cfg}`contact <DataFormElement>` of {cfg}`addressForm <DataForm>`, is shown locked, as text with the
parent. The frontend never decides the parent: the server sets it (step 6).

What happens on {ui}`Submit` in the child form depends on the parent:

- **Parent already saved.** The child is saved at once with its own
  `saveDataFormData` (step 6), with the parent link as `parent`. The editor
  returns to the parent, whose grid reloads and shows the new row.
In both cases {ui}`Submit` first checks the row like any form (step 6),
without the parent while it has no id; a rule that needs the parent counts
a missing one as fine, and the row is checked again with its parent on the
parent's save, where a failing row is named.

- **Parent is new (no id yet).** The locked field shows
  {ui}`(will be assigned on save)`. Instead of saving, `onBeforeSave` hands
  the values to `_popEditor`, which stores a {cls}`PendingChild` on the
  parent frame: the child form code, the grid element it was added in
  ({attribute}`sourceElementCode <PendingChild>`), the values, and display
  labels for the grid. `_popEditor` never drops a pending row.
  Nothing is sent to the database. The grid shows pending rows
  highlighted, with a remove icon instead of edit and delete. Values of
  columns with a dot path, like
  {attribute}`employee.nationality <Employment>` in the table
  {cfg}`staff <DataFormElement>` (shown as "Austria (AT)"), are looked up
  with the query `resolveDotPathValues` (`EntityFormDataSource.resolvePendingPaths`).

### 6. Saving

{ui}`Submit` calls `_onSubmit`: first the form's own checks (mandatory
fields, number and year–month formats), then a fresh `checkDataForm` (see
"The same check without saving" below); any message stops it and shows
under its field (a message of an element the page does not show is listed
under {ui}`Submit`). Then `_persistEntity` collects the
values of the form's own elements and all pending children of all grids
and the data source sends one mutation (`EntityFormDataSource.save`). Of a stored entity it sends every writable value;
of a new one (also a pending child) only the touched elements and those
fixed by the frame (`valuesToSend` in `lib/core/models/form_values.dart`;
`PendingChild.sentKeys`), and the check call sends the same. The backend
puts only the values it gets on the new instance, so an untouched field
keeps the entity's default: a new contact saved without touching
{ui}`active` is active, an untouched check box without a default stays
empty. A mandatory field without a default that is left untouched is
reported as mandatory.

```graphql
mutation SaveFormData($input: DataFormDataInput!) {
  saveDataFormData(input: $input) { success error data { entityId } }
}
```

`DataMutationController.saveDataFormData` hands it to
`DataFormSaveService.save`, which runs two transactions one after the
other; expressions never run inside the write transaction.

**Check (read-only).** `DataFormPersistenceService.checkBeforeSave`
(`@Transactional(readOnly = true)`) runs `checkRecord` on the record as it
would be saved: the stored record (loaded by id) or a new instance, with
the form values put on it. It does this for the parent and, recursively,
for every pending child (with the unsaved parent set as its grid's parent
reference). In this order:

1. *Editability rules:* for each element with an editability rule (that
   has a value in the request, or a visibility or validity rule), the
   rule's expression is run against the stored record (`editor`; for a
   new record, including a pending child, a temporary record filled with
   the form values) and the form values (`formState`). If it does not
   return true, the element is **locked** for this record: its value is
   removed from the request (debug log only), so the save does not write
   it.
2. *Values:* `applyValues` puts the form values on the record. A value
   that does not fit its attribute is not set; {cls}`ValueConverter` gives
   it a short text for the field ({cls}`InvalidValueException`): "whole
   number expected" for 19.5 in a whole-number field, "number too large"
   beyond the type's range (also `1e400`), otherwise the converter's text.
3. *Visibility rules:* for each element the form may write, its
   visibility rule is run on that record. A **hidden** element does not
   apply to this record (`appliesTo`): its value is set empty on the
   record and in the request, also if the form did not send it, and its
   validity rule is skipped. A visibility rule that throws or gives no
   answer keeps the value and counts as a problem ("Could not be
   checked"): a failing rule must never empty a stored value.
4. *Problems per element,* in form order: a value that did not fit, an
   undecided visibility rule, or a broken **validity rule**
   ({cls}`ValidityRule`): its true/false expression runs for every element
   that is writable for this record, not hidden and has its value. False
   gives the expression's own message (`getMessage()`) or
   {ui}`Invalid value`; an expression that throws or sets no result gives
   {ui}`Could not be checked`.
5. *Filtered selects* (`checkFilteredEntitySelectValues`): for every
   writable `ENTITY_SELECT` whose provider uses an expression, the
   provider's query is run once with `id = <selected id>` added (limit 1).
   No row means the value is not allowed for this record, for example an
   address as {cfg}`workplace <DataFormElement>` that does not belong to
   the employment's employer:
   {ui}`Selected value is not valid for the current context`.

Before a save the first problem stops everything, with the element named:
`Field '<element>': <message>`; a problem of a
pending row names the grid and the row
(`Table '<grid>' row 2: field '<element>': <message>`).
`checkBeforeSave` returns the hidden elements of the record and of each
pending row (`DataFormPersistenceService.CheckedRecord`) for the
write. Afterwards the persistence context is cleared, so nothing of the
temporary records is written. More on the read-only contract in
{doc}`expressions`.

**The same check without saving.** The query `checkDataForm` takes the
same input as the save and runs the same `checkRecord`
(`DataFormPersistenceService.check`), but collects every problem instead
of stopping: a list of {cls}`ValidityResult` (element, message), empty if
the record would pass. A pending row's message belongs to its grid
element and starts with the row (`Row 2: field '<element>': <message>`).

The form calls it (`_check`, the controller's `check`,
`AppConfigService.checkDataForm`, named query `CheckDataForm`) with the
same input as the save (`EntityFormDataSource.formInput`), `parent` only
while the table's record has an id, so the row editor of an unsaved parent
checks without it. It runs:

- once when a stored record opens (all its messages show);
- when the focus leaves a text-like element (text, number, e-mail,
  password, long text, date and time pickers, year–month) whose value
  differs from the one the last check was sent with
  (`_onElementFocusChange`);
- at once for a picked value (dropdown, radio, checkbox, checkbox group,
  toggle, rating, record select, multi-select), and for the slider when it
  is let go;
- on {ui}`Submit`, after the form's own checks and before the save.

Typing in a field hides its own message until the field is left; messages
show only under fields the user changed (and all after opening and on
Submit). Each call has a number and only the latest answer is shown. If a
call fails, nothing is blocked: Save goes on and the server checks anyway.

**Write.** `DataFormSaveService` then calls
`DataFormPersistenceService.saveWithChildren` if there are pending
children, otherwise `save`. Both are transactional; `saveWithChildren`
calls `save` and itself inside the same transaction.

`save` works like this:

1. Load the entity by id, or create a new instance of the form's entity
   class.
2. `applyValues`: set every value through the setter named by the data
   binding. Values for related entities arrive as ids and are loaded
   first. Empty text becomes `null`. Other values are converted to the
   property type by {cls}`ValueConverter`, the same converter the editor
   entity and the filters use: numbers (a whole number also from `12.0`),
   `BigDecimal`, booleans, enums, `YearMonth`, `LocalDate`, `LocalTime`,
   `LocalDateTime`, `OffsetDateTime`, `Instant` (without offset: in the
   server's time zone). Grid elements and elements that may not be written
   are skipped.
3. `checkMandatoryFields`: every writable element marked
   {attribute}`mandatory <DataFormElement>` must have a value; blank text
   counts as missing. Elements the check found hidden are skipped (they
   were set empty). In the form
   {cfg}`employmentForm <DataForm>`, {cfg}`employee <DataFormElement>`,
   {cfg}`employer <DataFormElement>`, {cfg}`jobTitle <DataFormElement>`,
   {cfg}`type <DataFormElement>` and {cfg}`from <DataFormElement>` are
   mandatory; in {cfg}`eventForm <DataForm>` the mandatory
   {cfg}`price <DataFormElement>` is skipped while its visibility rule
   hides it (a free event).
4. `checkUniqueConstraints`: for each unique rule of the entity class
   ({cls}`UniqueRules`: every `@UniqueConstraint`, every
   `@Index(unique = true)` and every `@Column(unique = true)`; the rule's
   column names are mapped to attributes through Hibernate's metamodel,
   default names and inherited attributes too), count existing rows with
   the same values; a rule with an empty value is skipped. For example
   {cls}`Contact2Tag` may hold each pair of contact and tag only once,
   {cls}`Event` each pair of series and year, and {cls}`Registration` (a
   unique index) each pair of event and attendee. A rule whose columns no
   attribute maps is not checked here; the configuration check lists it
   as the warning `UNIQUE_RULE_UNMAPPED`. The count runs with flush mode `COMMIT`: an edited
   record is already changed in memory, and an automatic flush would write
   it before the count, so the database would refuse it with its own
   error instead of the message "Duplicate: an entry with the same …
   already exists".
5. `merge` the entity and return its id.

**The parent of a new row.** A child saved from a grid names the grid in
`parent` ({cls}`ParentLink`: form, grid element, parent id). If the grid has a parent
reference, `save` sets that reference to the parent record and ignores a
value the browser sent for it; the check before the save does the same.
`saveWithChildren` saves each pending child the same way: it looks up the
parent reference of the grid named in the child's
{attribute}`sourceElementCode <PendingChild>` (for
{cfg}`addresses <DataFormElement>`: {attribute}`contact <Address>`) and sets it to
the newly saved parent. A pending row of a grid without parent reference
could not be linked, and a row of a read-only grid (not editable) may not
be added, so the save is refused before anything is written. A pending row
of a grid that its visibility rule hides for the saved record was marked
dropped by the check (`CheckedRecord.dropped`) and is skipped.

If any step throws, for example a new event series in
{cfg}`eventSeriesForm <DataForm>` with two pending events of the same
year, the transaction is rolled back: neither the series nor any row is
saved. The controller turns the exception into
`success: false` with the message as `error`, and the form shows it below
the {ui}`Submit` button; the user can fix the input and submit again, because
the pending rows are still there. On success, `onSaved` closes the editor
and the list reloads.

## Good to know

- **Visibility is re-evaluated through {attribute}`reloadOnChangeOf <DataFormElement>`, by design.** A
  change to a field that no element lists in
  {attribute}`reloadOnChangeOf <DataFormElement>` triggers no
  evaluation, even if a visibility rule reads that field. The
  administrator declares which fields an element depends on.
- **Deleting a grid row is not part of the save.** The delete icon in a
  grid deletes the row at once (mutation `deleteGridEntity`, sent by
  `EntityFormDataSource.deleteGridRow`), even if the
  parent form is not submitted afterwards; the confirmation says so. A row
  that other rows still reference is not deleted: {cls}`ReferenceGuard`
  refuses, and the message names the referring rows by type, count and
  first ids, for example "Cannot delete Address 17: still referenced by
  1 Employment (6)." for an address in the table
  {cfg}`addresses <DataFormElement>` that is an employment's workplace
  (`grid.deleteError`). A list view
  refuses the same way and shows the message in a dialog
  (`list.deleteError`). After a successful delete the form sends
  `evaluateDataForm` with the grid as `changedElement`, so a grid shown
  only while it has rows disappears with its last row.
- **A read-only grid** ({attribute}`editable <DataFormElement>` `false` on
  a GRID; `isReadOnlyGrid` of the element description in Flutter, `readOnlyGrid()` in
  Java) gets no {ui}`+`, edit or delete callbacks in
  `form_renderer_view.dart`; `GridDataService.deleteGridEntity` and
  `DataFormPersistenceService.parentReferenceOf` refuse its rows on the
  server.
- **Pending children can be nested.** A grid inside a pending row's form
  collects rows of its own; they travel with that row
  (`PendingChild.children`) and are saved after it, recursively
  (`saveWithChildren`).
- **Open forms survive a tab switch and notice configuration changes.**
  The App tab is kept alive, so open forms and their unsaved values stay
  when the user looks at another tab. Each form is built from the
  configuration version it was opened with (`AppConfig.version`); when the
  App tab is shown again and the version has changed, a notice
  {ui}`The configuration has changed.` with the button {ui}`Reload form`
  appears above the form (`_reloadForms` loads the forms again through
  `EntityFormDataSource.loadForms`, gives every frame its new description
  and keeps the values typed so far).
- **Grids sort related columns by the text they show.** Like list views,
  `GridDataService.getGridData` passes the user sort through
  `FilterExecutor.sortByShownText`; pending rows are compared by their
  display text as well.
- **The renderer also draws a form from code.** {cls}`FormRendererView`
  works on any form data source. App forms use
  {cls}`EntityFormDataSource`; the config editor's sort field is a form
  written in Dart and drawn through a `ConfigNodeDataSource`, in the
  renderer's panel layout ({doc}`config-editor`, step 2). App forms are
  drawn as described on this page.
- **Entity types come from the model package.** The entity class of a
  form comes from {cls}`EntityTypeRegistry`, which finds the JPA entities of
  the package named by `cyrodracs.app.model-package` (in the demo
  `demo.model`); see {doc}`../framework-vs-app`.

## Where to look in the code

| What | Where |
|---|---|
| Edit/add click, editor stack, pending children | `cyrodracs_frontend/lib/app/app_view.dart` (`_editEntity`, `_addEntity`, `_pushEditor`, `_popEditor`, `_buildEditorView`, `_reloadForms`) |
| Loading a form as its description | `cyrodracs_frontend/lib/core/configured_forms.dart` ({cls}`ConfiguredForms`), `lib/core/description.dart` ({cls}`FormDescription`, {cls}`ElementDescription`) |
| Editor frames, {cls}`PendingChild` | `cyrodracs_frontend/lib/core/models/editor_stack.dart` |
| The form's state: values, start values, touched, messages, sequence numbers | `cyrodracs_frontend/lib/core/form_controller.dart`, `lib/core/record_model.dart` |
| The form's requests (`appConfig` for the form itself, `dataFormData`, `dataFormDefaults`, `evaluateDataForm`, `checkDataForm`, `saveDataFormData`, `entitySelectCandidates`, `gridData`, `columnFilterMetadata`, `resolveDotPathValues`, `deleteGridEntity`) | `cyrodracs_frontend/lib/basic/entity_form_data_source.dart` |
| Building the fields, evaluation, check, save | `cyrodracs_frontend/lib/basic/form_renderer_view.dart` (`_updateValue`, `_evaluateForm`, `_check`, `_onElementFocusChange`, `_onSubmit`, `_persistEntity`, `_buildField`, `_buildFieldWidget`) |
| The form's table: stored and pending rows, filters, sort, delete | `cyrodracs_frontend/lib/widgets/grid/form_grid.dart` ({cls}`FormGrid`) |
| The field widgets, the message place, locked values | `cyrodracs_frontend/lib/widgets/fields/` ({cls}`FieldMessage`, {cls}`LockedValue`, `field_model.dart`, `field_ids.dart`); colours `lib/theme/field_colors.dart` (design tokens `lib/core/tokens.dart`, mapped to the theme in `lib/theme/token_theme.dart`) |
| Buttons on actions | `cyrodracs_frontend/lib/widgets/action_button.dart`, `lib/core/action.dart` |
| Where a select's list comes from: by element ({cls}`ElementCandidates`, every configured field) or by name ({cls}`ProviderList`, the query `providerList`, for forms built in code) | `cyrodracs_frontend/lib/core/list_source.dart` (`ElementDescription.listSource`), `lib/basic/provider_list_query.dart` ({cls}`GraphQlListQuery`) |
| `appConfig`, `evaluateDataForm`, `checkDataForm`, `entitySelectCandidates` requests | `cyrodracs_frontend/lib/app_config_editor/app_config_service.dart` |
| GraphQL entry points | {cls}`DataFormQueryController` (`dataFormData`, `evaluateDataForm`, `checkDataForm`, `entitySelectCandidates`), `ViewQueryController.gridData`, {cls}`DataMutationController` (`saveDataFormData`, `deleteGridEntity`) |
| Check, then save | {cls}`DataFormSaveService` |
| Loading and saving, all checks | {cls}`DataFormPersistenceService` (`load`, `checkBeforeSave`, `check`, `checkRecord`, `save`, `saveWithChildren`) |
| Visibility, editability, options, dotted values | `DataFormEvaluationService.evaluate`, `EntitySelectService.candidates`, `EntitySelectService.renderOne` |
| Grid rows | `GridDataService.getGridData`; which rows: {cls}`GridSurfaceResolver` |
| Editor entity from form values | `EditorEntityBuilder.buildFromFormState` |
