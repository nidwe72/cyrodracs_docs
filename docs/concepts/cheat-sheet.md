---
examples: demo          # {cfg} names come from the demo's configuration
covers:
  cyrodracs:
    - framework/src/main/java/sciens/cyrodracs/appconfig/ViewNode.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/TableColumn.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/EntityProvider.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/EntityRenderer.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/DataForm.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/DataFormElement.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/ContextBinding.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/FilterNode.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/SortField.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/VisibilityRule.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/Expression.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/AppConfigTypeSeeder.java
  cyrodracs_frontend:
    - lib/app_config_editor/app_config_detail_panel.dart
    - lib/core/models/app_config_node.dart
  cyrodracs_demo:
    - db/demo.sql
verified:
  cyrodracs: 5350db1
  cyrodracs_frontend: fee6982
  cyrodracs_demo: 83b4efd
---

# Cheat sheet

**In one sentence:** this page answers "I want to …" with the configuration
element and field that does it, where to find that field in the config
editor, and the page that explains it.

How to read a row: {cfg}`persons <ViewNode>` is a configuration element (code
and type), {attribute}`label <ViewNode>` is one of its fields, {ui}`Label` is
the text of that field in the config editor (tab {ui}`Admin` →
{ui}`Config editor`). The examples come from the framework's demo app, a
small contact book. The notation is explained in {doc}`notation`; every
field is listed in {doc}`/reference/config`.

"Not in the editor yet" means the config editor has no input for this field
today. Set it as described in the how-to
[Set a field the editor does not show](../admin/howtos.md#set-a-field-the-editor-does-not-show).

## Navigation

| I want to … | Element and field | In the config editor | Explained in |
|---|---|---|---|
| add an entry to the tree on the left | a {cls}`ViewNode` in {attribute}`viewTree <AppConfig>` | double-click {ui}`viewTree`, {ui}`Add ViewNode` | {doc}`screens-and-navigation` |
| change the text of a tree entry | {attribute}`label <ViewNode>`; without it the code is shown | {ui}`Label` | {doc}`screens-and-navigation` |
| choose what an entry opens: a list, a folder or a text page | {attribute}`type <ViewNode>`: `ENTITY_LIST`, `GROUP` or `STATIC_PAGE`; required, an entry without it is not shown | {ui}`View Node Type` | {doc}`screens-and-navigation` |
| put entries into a folder | a `GROUP` view node; the entries go into its {attribute}`children <ViewNode>` | double-click the node's {ui}`children` | {doc}`screens-and-navigation` |
| show a page of text | a `STATIC_PAGE` view node, text in {attribute}`content <ViewNode>` | {ui}`Content` (shown for `STATIC_PAGE`) | {doc}`screens-and-navigation` |
| make a second list that looks like an existing one | copy the view node, then change {attribute}`label <ViewNode>` and {attribute}`entityProviderRef <ViewNode>` | {ui}`Copy`, {ui}`New code` | [tutorial, step 6](../admin/tutorial.md#step-6-a-filtered-list) |

```{note}
The App tab reads the view tree each time it is selected, at any depth.
```

## Lists

| I want to … | Element and field | In the config editor | Explained in |
|---|---|---|---|
| choose which records a list shows | {attribute}`entityProviderRef <ViewNode>` names an {cls}`EntityProvider`, e.g. {cfg}`persons <EntityProvider>` | {ui}`Entity Provider` (shown for `ENTITY_LIST`) | {doc}`showing-data` |
| show only some records, always | {attribute}`filter <EntityProvider>`: a tree of {cls}`FilterNode`s, e.g. {cfg}`isPerson <FilterNode>` | double-click the provider's {ui}`filter`, {ui}`Add Filter Condition` | [tutorial, step 6](../admin/tutorial.md#step-6-a-filtered-list) |
| combine several fixed conditions | a {attribute}`type <FilterNode>` `AND_GROUP` or `OR_GROUP` node with the conditions in its {attribute}`children <FilterNode>` | {ui}`Filter Type`, then the group's {ui}`children` | [tutorial, step 6](../admin/tutorial.md#step-6-a-filtered-list) |
| compare with a list of values (`IN`) | {attribute}`values <FilterNode>`, e.g. `AT`, `DE`, `CH`, `LI` in {cfg}`germanSpeakingCountry <FilterNode>` | not in the editor yet | {doc}`/reference/filters` |
| set the default order of a list | {attribute}`sortFields <EntityProvider>`, each with {attribute}`field <SortField>` and {attribute}`direction <SortField>` | double-click {ui}`sortFields`, {ui}`Add Sort Field` | [tutorial, step 2](../admin/tutorial.md#step-2-entity-providers) |
| add a column | a {cls}`TableColumn` in {attribute}`tableColumns <ViewNode>` | double-click {ui}`tableColumns`, {ui}`Add TableColumn` | [tutorial, step 4](../admin/tutorial.md#step-4-a-list-view) |
| choose what a column shows | {attribute}`key <TableColumn>`, an attribute path such as {attribute}`nationality <Contact>` | {ui}`Key (entity attribute, dot-path)` | [column settings](../admin/howtos.md#column-settings) |
| rename a column header | {attribute}`header <TableColumn>`; without it the code is shown | {ui}`Header (display text)` | [column settings](../admin/howtos.md#column-settings) |
| show a related record as text, not as an id | {attribute}`entityRendererRef <TableColumn>`, e.g. {cfg}`countryCaption <EntityRenderer>` | {ui}`Renderer (for relationship columns)` | {doc}`showing-data` |
| change how a related record reads | {attribute}`template <EntityRenderer>` | {ui}`Mustache Template` | [renderer templates](../admin/howtos.md#renderer-templates) |
| get a filter on a related-record column | {attribute}`searchFields <EntityRenderer>` of the column's renderer | not in the editor yet | [filters on related-entity columns](../admin/howtos.md#filters-on-related-entity-columns) |
| order the choices of that filter | {attribute}`sortFields <EntityRenderer>` | not in the editor yet | [filters on related-entity columns](../admin/howtos.md#filters-on-related-entity-columns) |
| offer all values in an enum or related-record filter, not only those in the visible rows | {attribute}`restrictByVisibleRows <TableColumn>` off (on by default, as on {cfg}`col_kind <TableColumn>`) | checkbox {ui}`Restrict filter options to visible rows` | [column settings](../admin/howtos.md#column-settings) |
| make a list read-only | leave {attribute}`dataFormRef <ViewNode>` empty: no add button, no edit icon | {ui}`Data Form` {ui}`(none)` | [tutorial, step 4](../admin/tutorial.md#step-4-a-list-view) |
| change the order of the columns | not possible: columns appear in the order they were added | delete and add again | [tutorial, good to know](../admin/tutorial.md#good-to-know) |

Filter inputs under the headers, sorting by a click on a header, counting
and paging need no configuration.

## Forms

| I want to … | Element and field | In the config editor | Explained in |
|---|---|---|---|
| create a form for one kind of record | a {cls}`DataForm` with {attribute}`entity <DataForm>`, e.g. {cfg}`employmentForm <DataForm>` with `EMPLOYMENT` | double-click {ui}`dataForms`, {ui}`Add DataForm`; then {ui}`Entity` | {doc}`building-a-form` |
| open a form from a list (add and edit) | {attribute}`dataFormRef <ViewNode>` | {ui}`Data Form` | {doc}`building-a-form` |
| hide {ui}`+` on a list, keep editing (e.g. a filtered list) | {attribute}`allowAdd <ViewNode>` `false` | checkbox {ui}`Allow add` | {doc}`screens-and-navigation` |
| add a field | a {cls}`DataFormElement` in {attribute}`elements <DataForm>` | double-click {ui}`elements`, {ui}`Add DataFormElement` | [tutorial, step 3](../admin/tutorial.md#step-3-a-data-form) |
| choose the input of a field | {attribute}`type <DataFormElement>`, e.g. `INPUT_STRING`, `DATE_PICKER__YEAR_MONTH` | {ui}`Type` | {doc}`/reference/element-types` |
| show a value as an alert, badge, chip, card or status dot (never edited) | {attribute}`type <DataFormElement>` `ALERT`, `BADGE`, `CHIP`, `CARD` or `STATUS_DOT`, colour by {attribute}`tone <DataFormElement>` | {ui}`Type`, {ui}`Tone` (shown for these types) | {doc}`/reference/element-types` |
| choose which attribute a field edits | {attribute}`dataBinding <DataFormElement>`; without it the element's code is used | {ui}`Data Binding` (needs the form's {ui}`Entity`) | {doc}`building-a-form` |
| change the label of a field | no label field: the form shows the element's code | rename the element ({ui}`Code`) | {doc}`building-a-form` |
| make a field required | {attribute}`mandatory <DataFormElement>` | checkbox {ui}`Mandatory` | [required fields](../admin/howtos.md#required-fields) |
| let users change a field (new fields start locked) | {attribute}`editable <DataFormElement>` | checkbox {ui}`Editable`, also in {ui}`Add DataFormElement` | [editable and locked fields](../admin/howtos.md#editable-and-locked-fields) |
| decide per record whether a field can be changed | {attribute}`editabilityRule <DataFormElement>`, a `BOOLEAN_VALUE` expression | {ui}`Editability Expression (Boolean)` | [editable and locked fields](../admin/howtos.md#editable-and-locked-fields) |
| change the order of the fields | not possible: fields appear in the order they were added | delete and add again | [tutorial, good to know](../admin/tutorial.md#good-to-know) |

## Related data

| I want to … | Element and field | In the config editor | Explained in |
|---|---|---|---|
| pick a related record from a list | element {attribute}`type <DataFormElement>` `ENTITY_SELECT` with {attribute}`entityProviderRef <DataFormElement>` and {attribute}`entityRendererRef <DataFormElement>`, e.g. {cfg}`employer <DataFormElement>` | {ui}`Entity Provider`, {ui}`Entity Renderer` (shown for `ENTITY_SELECT`) | {doc}`related-data` |
| let users type to find the record (above 50 candidates) | {attribute}`searchFields <EntityRenderer>` of the element's renderer; the field becomes searchable by itself | not in the editor yet | [searchable selection lists](../admin/howtos.md#searchable-selection-lists) |
| offer only some records in that list | a {attribute}`filter <EntityProvider>` on the element's provider | the provider's {ui}`filter` | [filtered selection lists](../admin/howtos.md#filtered-selection-lists) |
| show a table of the record's children inside a form (shortest way) | element {attribute}`type <DataFormElement>` `GRID` with {attribute}`dataFormRef <DataFormElement>` and {attribute}`parentReference <DataFormElement>`, e.g. {cfg}`addresses <DataFormElement>` in {cfg}`contactForm <DataForm>` | {ui}`Type` {ui}`GRID`, {ui}`Data Form`, {ui}`Parent reference` | [how-to](../admin/howtos.md#a-table-of-a-records-children) |
| sort or filter the rows of that table further | {attribute}`entityProviderRef <DataFormElement>` of the grid (optional; same entity as the row form) | {ui}`Entity Provider` (shown for `GRID`) | {doc}`related-data` |
| show only the edited record's rows, and link new rows to it | {attribute}`parentReference <DataFormElement>` of the grid: the row's reference to the edited record, e.g. {attribute}`contact <Address>` | {ui}`Parent reference` (shown for `GRID`) | {doc}`related-data` |
| choose its columns | {attribute}`tableColumns <DataFormElement>` | double-click {ui}`tableColumns`, {ui}`Add GridTableColumn` | {doc}`related-data` |
| add and edit rows of that table | {attribute}`dataFormRef <DataFormElement>` of the grid: the form a row opens in, e.g. {cfg}`addressForm <DataForm>`, and {attribute}`editable <DataFormElement>` ticked | {ui}`Data Form` (shown for `GRID`), {ui}`Editable` | [tutorial, step 7](../admin/tutorial.md#step-7-an-embedded-table-grid) |
| only show the rows: no {ui}`+`, edit or delete | {attribute}`editable <DataFormElement>` of the grid off (a new table starts that way), e.g. {cfg}`registrations <DataFormElement>` in {cfg}`contactForm <DataForm>` | uncheck {ui}`Editable` | [a read-only table](../admin/howtos.md#a-read-only-table) |
| edit rows, but not add new ones | {attribute}`allowAdd <DataFormElement>` of the grid set to `false` | uncheck {ui}`Allow add` (shown for `GRID`) | {doc}`related-data` |
| name the new row in the {ui}`+` tooltip and the breadcrumb | {attribute}`label <DataForm>` of the row form, e.g. {val}`Address` | not in the editor yet ([how-to](../admin/howtos.md#set-a-field-the-editor-does-not-show)) | {doc}`related-data` |
| fill in the parent automatically in the row's form | the grid's {attribute}`parentReference <DataFormElement>`: the row form's element bound to it shows the parent, locked, and the server sets it on save | {ui}`Parent reference` | {doc}`related-data` |

## Dynamic behaviour

| I want to … | Element and field | In the config editor | Explained in |
|---|---|---|---|
| show a field only under a condition | {attribute}`visibilityRule <DataFormElement>` → {attribute}`expressionRef <VisibilityRule>`, a `BOOLEAN_VALUE` expression such as {cfg}`employerSelected <Expression>` | {ui}`Visibility Expression (Boolean)` | {doc}`dynamic-forms` |
| check a field's value, with a message under the field | {attribute}`validityRule <DataFormElement>` → {attribute}`expressionRef <ValidityRule>`, a `BOOLEAN_VALUE` expression such as {cfg}`emailValid <Expression>` | {ui}`Validity Expression (Boolean)` | [check a field's value](../admin/howtos.md#check-a-fields-value) |
| reset a field and reload its choices when another field changes | {attribute}`reloadOnChangeOf <DataFormElement>`, the code of the other element, e.g. `employer` on {cfg}`workplace <DataFormElement>` | not in the editor yet | [dependent fields](../admin/howtos.md#dependent-fields) |
| filter a selection list by what is in the form | {attribute}`filterInjectableRef <EntityProvider>`, a `FILTER` expression such as {cfg}`addressesOfEmployerFilter <Expression>` | {ui}`Filter Injectable (Expression)` | [filtered selection lists](../admin/howtos.md#filtered-selection-lists) |
| take one filter value from an expression | {attribute}`expressionRef <FilterNode>`, e.g. {cfg}`organiserIdOfEditor <Expression>` in {cfg}`ofOrganiser <FilterNode>` (see the known issue in {doc}`dynamic-forms`) | not in the editor yet | [filtered selection lists](../admin/howtos.md#filtered-selection-lists) |
| write the code of an expression | {attribute}`expression <Expression>`, with {attribute}`type <Expression>` and {attribute}`baseClass <Expression>` | {ui}`Expression Type`, {ui}`Base Class`, {ui}`Edit Source` | {doc}`/reference/expression-types` |
| note what an expression is for | {attribute}`description <Expression>` | {ui}`Description` | {doc}`dynamic-forms` |

Expression filters apply in selection lists and grids, not in list views;
for a list view the editor offers only providers without one.

## Troubleshooting

| I see … | Cause and fix | In the config editor | Explained in |
|---|---|---|---|
| a column shows {ui}`3`, {ui}`5`, {ui}`12` instead of names | the column shows a related record and has no renderer: set {attribute}`entityRendererRef <TableColumn>` | {ui}`Renderer (for relationship columns)` | {doc}`showing-data` |
| a selection list stays empty | the element needs both {attribute}`entityProviderRef <DataFormElement>` and {attribute}`entityRendererRef <DataFormElement>` | {ui}`Entity Provider`, {ui}`Entity Renderer` | [tutorial, step 3](../admin/tutorial.md#step-3-a-data-form) |
| {ui}`Submit` saves nothing | the form has no {attribute}`entity <DataForm>` | {ui}`Entity` | [tutorial, step 3](../admin/tutorial.md#step-3-a-data-form) |
| the error {ui}`EntityProvider '…' not found` in a list | the provider named in {attribute}`entityProviderRef <ViewNode>` was renamed or deleted; references are not updated, {ui}`Config issues` lists them | {ui}`Entity Provider` | {doc}`configuration` |
| a related-record column has no filter input | its renderer has no {attribute}`searchFields <EntityRenderer>` | not in the editor yet | [filters on related-entity columns](../admin/howtos.md#filters-on-related-entity-columns) |
| a list ignores a provider's filter expression | expression filters apply only in selection lists and grids | – | [filtered selection lists](../admin/howtos.md#filtered-selection-lists) |
| a field shows a lock and its value is not saved | the element is not editable (new elements start that way), or its editability expression says no for this record | {ui}`Editable`, {ui}`Editability Expression (Boolean)` | [editable and locked fields](../admin/howtos.md#editable-and-locked-fields) |
| a new view does not appear in the App tab | it has no {attribute}`type <ViewNode>` (or a group above it has none) | {ui}`View Node Type` | {doc}`screens-and-navigation` |
| the configuration has a problem but everything starts | broken pieces are skipped and listed | tab {ui}`Admin` → {ui}`Config issues` | [setup](../admin/setup.md#the-databases) |
| all lists are empty and the tree shows nothing | the backend opened a wrong, new database: check the paths | – | [setup, troubleshooting](../admin/setup.md#troubleshooting) |
