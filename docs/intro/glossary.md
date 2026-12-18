---
covers:
  cyrodracs:
    - src/main/java/sciens/cyrodracs/appconfig/service/AppConfigTypeSeeder.java
    - src/main/java/sciens/cyrodracs/appconfig/AppConfigStore.java
    - src/main/java/sciens/cyrodracs/appconfig/DataFormEntityType.java
    - src/main/java/sciens/cyrodracs/appconfig/service/ColumnRenderer.java
    - src/main/java/sciens/cyrodracs/DataForm.java
    - src/main/java/sciens/cyrodracs/DataFormElement.java
  cyrodracs_frontend:
    - lib/home_page.dart
    - lib/admin/admin_tab.dart
    - lib/admin/config_view.dart
    - lib/basic/form_renderer_view.dart
    - lib/data_form_renderer/data_form_renderer_view.dart
    - lib/models/app_config_node.dart
verified:
  cyrodracs: ab2b6a7
  cyrodracs_frontend: 6668875
---

# Glossary

One sentence per term, in alphabetical order; the class or notation follows
in parentheses. The concept pages explain the terms with examples, the
{doc}`/concepts/cheat-sheet` maps tasks to fields, and
{doc}`/reference/config` lists every configuration field. How names are
written: {doc}`/concepts/notation`.

## Terms

**AppConfig** ({cls}`AppConfig`)
: The root of the configuration tree, code `default`, holding all forms,
  providers, renderers, expressions and the view tree; see
  {doc}`/concepts/configuration`.

**Base class** ({attribute}`baseClass <Expression>`, {cls}`InjectableBaseClass`)
: What an injectable expression returns: `SCALAR_VALUE`, `BOOLEAN_VALUE`,
  `LIST_VALUE` or `FILTER`.

**Bootstrap database** (`appConfigBootstrap.db`)
: The small SQLite file that says which database holds configuration and
  data; see {doc}`/admin/setup`.

**Code** ({attribute}`code <ViewNode>` and the same field on every element)
: The name of a configuration element, unique within its kind, by which other
  elements refer to it, e.g. {cfg}`nikonCameras <EntityProvider>`.

**Column filter** ({cls}`ColumnFilterMeta`)
: The input under a column header that narrows a list, chosen automatically
  from the column's attribute type; see {doc}`/reference/filters`.

**Config editor** ({ui}`Admin` → {ui}`Config editor`)
: The part of the frontend for creating and changing the configuration; see
  {doc}`/admin/tutorial`.

**Config issue** ({cls}`ConfigIssue`)
: A problem or warning found in the stored configuration, for example a
  dangling reference or a piece the backend skipped while loading; listed in
  {ui}`Admin` → {ui}`Config issues`; see {doc}`/admin/setup`.

**Configuration**
: The tree of named building blocks, stored in the tables `app_config_type`
  and `app_config_object`, that describes the screens of an application
  without code; see {doc}`/concepts/configuration`.

**Configuration map** (`{config-map}`)
: A diagram in these docs, generated from the real configuration, that shows
  elements as *code : type* and their references as arrows.

**Context binding** ({cls}`ContextBinding`)
: Part of a grid, meant to pre-fill an element of its row form from the
  parent. Not used at present: the source `ENTITY` no longer sets
  anything, the grid's parent reference links new rows to the parent.

**Data binding** ({attribute}`dataBinding <DataFormElement>`)
: The attribute of the edited record that a form element reads and writes,
  e.g. {attribute}`producer <Camera>`.

**Data form** ({cls}`DataForm`)
: The form for creating and editing one kind of record, e.g.
  {cfg}`camera <DataForm>`; see {doc}`/concepts/building-a-form`.

**Editable** ({attribute}`editable <DataFormElement>`)
: Whether users may change a form element's value; a field that is not
  editable shows a lock and its value is never saved. New elements start as
  not editable; see {doc}`/admin/howtos`. A table (`GRID`) that is not
  editable is read-only: no add, edit or delete.

**Editability rule** ({cls}`EditabilityRule`)
: A `BOOLEAN_VALUE` expression that decides per record whether a form
  element is editable, instead of its editable checkbox; see
  {doc}`/admin/howtos`.

**Editor entity** (built by {cls}`EditorEntityBuilder`)
: An unsaved copy of the record being edited, filled from the current form
  values, so that expressions can read what the user typed; see
  {doc}`/concepts/dynamic-forms`.

**Editor stack** ({cls}`EditorStack`)
: The stack of open forms in the App tab that lets a user edit a grid row's
  record on top of its parent and return to it.

**Entity** (entity class, e.g. {cls}`Camera`)
: One record of application data, stored by a Java (JPA) entity class of the
  application.

**Entity provider** ({cls}`EntityProvider`)
: Says which records to load: an entity type, an optional filter and a sort
  order; see {doc}`/concepts/showing-data`.

**Entity renderer** ({cls}`EntityRenderer`)
: Turns one related record into display text with a Mustache template; see
  {doc}`/concepts/showing-data`.

**Entity type** ({cls}`DataFormEntityType`)
: The fixed name by which the configuration refers to an entity class, e.g.
  `CAMERA`; the list is currently fixed to the camera and lens catalog.

**Expression** ({cls}`Expression`)
: A value or filter computed while the application runs, referred to by code;
  it only reads data, never changes it, and runs only in forms; see {doc}`/concepts/dynamic-forms` and {doc}`/reference/expression-types`.

**Filter node** ({cls}`FilterNode`)
: One part of a provider's fixed filter: a comparison (`COMPARISON`) or a
  group of children (`AND_GROUP`, `OR_GROUP`); see {doc}`/reference/filters`.

**Filter injectable** ({attribute}`filterInjectableRef <EntityProvider>`)
: A `FILTER` expression whose result is combined with a provider's fixed
  filter, used by selection lists and grids.

**Form element** ({cls}`DataFormElement`)
: One field of a data form, with a type, a data binding and optional
  settings; see {doc}`/reference/element-types`.

**Grid** (form element type `GRID`)
: A form element that shows a table of related records inside a form, e.g.
  {cfg}`lensMountMappings <DataFormElement>`; see {doc}`/concepts/related-data`.

**Injectable** (`INJECTABLE_SNIPPET`, `INJECTABLE_CLASS`)
: An expression written as Java code, stored in the configuration and
  compiled at runtime.

**Known issue**
: A grey box on a page where the code currently deviates from the described
  behaviour, with a workaround; it is removed when the bug is fixed.

**List view** (view node type `ENTITY_LIST`)
: A view node that shows the records of one provider as a paged table; see
  {doc}`/concepts/showing-data`.

**Mandatory** ({attribute}`mandatory <DataFormElement>`)
: Marks a form element whose value must be filled in before the form can be
  saved; the form shows {ui}`*` after its label, and empty text counts as
  missing.

**Parent reference** ({attribute}`parentReference <DataFormElement>`)
: The attribute of a grid's rows that points to the record being edited,
  e.g. {attribute}`cameraProducer <CameraLensMount2CameraProducer>`. The
  grid shows only that record's rows, and the server sets it on new rows;
  see {doc}`/concepts/related-data`.

**Pending child** ({cls}`PendingChild`)
: A grid row added while the parent record is still new, kept in the browser
  and saved together with the parent.

**Reload on change** ({attribute}`reloadOnChangeOf <DataFormElement>`)
: The codes of sibling elements whose change clears this element (a
  read-only one keeps its value until the new one arrives) and
  recomputes its choices and visibility; see {doc}`/concepts/dynamic-forms`.

**Row form** ({attribute}`dataFormRef <DataFormElement>` of a grid)
: The form that opens when the user adds or edits a row of a grid, like
  the form of a list view; {attribute}`allowAdd <DataFormElement>` `false`
  hides only the add button. See {doc}`/concepts/related-data`.

**Selection list** (form element type `ENTITY_SELECT`)
: A form element that lets the user pick a related record from a provider's
  records, shown through a renderer; with more than 50 candidates it
  becomes a search field. See {doc}`/concepts/related-data`.

**Sort field** ({cls}`SortField`)
: One attribute plus direction (`ASC`, `DESC`) in the sort order of a
  provider or a renderer.

**Table column** ({cls}`TableColumn`)
: One column of a list view or grid: the attribute it shows
  ({attribute}`key <TableColumn>`), its header and optionally a renderer.

**View node** ({cls}`ViewNode`)
: One entry of the navigation tree in the App tab: a list (`ENTITY_LIST`), a
  folder (`GROUP`) or a text page (`STATIC_PAGE`); see
  {doc}`/concepts/screens-and-navigation`.

**Validity rule** ({cls}`ValidityRule`)
: A `BOOLEAN_VALUE` expression that decides whether a form element's value
  is fine; when it gives false, the record is not saved and the field gets
  the expression's message (or "Invalid value") under it; the form checks
  a field when it is left after a change or a value is picked (a year
  stepped with the arrows 300 ms after the last click); see
  {doc}`/dev/workflows/forms`.

**View tree** ({attribute}`viewTree <AppConfig>`)
: All view nodes together, shown on the left of the App tab.

**Visibility rule** ({cls}`VisibilityRule`)
: Shows a form element only while a `BOOLEAN_VALUE` expression is true; see
  {doc}`/concepts/dynamic-forms`.

## Not to be confused with

| This … | is not … |
|---|---|
| {cls}`ColumnRenderer`: backend service that produces the text of every list cell | an {cls}`EntityRenderer`: configuration element with a template |
| {cls}`DataForm` and {cls}`DataFormElement` in the package `sciens.cyrodracs.appconfig`: the configuration elements | the records of the same names in the root package `sciens.cyrodracs`: demo leftovers (that `DataFormElement` even has a `label`; the real one has none) |
| the tab {ui}`Admin` → {ui}`Config editor`: edits the configuration, and {ui}`Admin` → {ui}`Config issues`: lists its problems | the tab {ui}`Admin` → {ui}`Config`: shows a generated test tree, unrelated to the configuration |
| the tab {ui}`App`: renders every configured form with {cls}`FormRendererView` | the tab {ui}`Playground`: test pages from development, with their own {cls}`DataFormRendererView` |
| {attribute}`label <ViewNode>`: text of a tree entry | {attribute}`header <TableColumn>`: title of a column; and a form field, which has no label and shows its element's **code** |
| an element's **code**, e.g. the form element {cfg}`cameraProducer <DataFormElement>` in {cfg}`camera <DataForm>` | its **data binding**, the attribute {attribute}`producer <Camera>`; {attribute}`reloadOnChangeOf <DataFormElement>` and {attribute}`target <ContextBinding>` name element codes, not attributes |
| a column's code, e.g. {cfg}`col_producer <TableColumn>` | its {attribute}`key <TableColumn>`, the attribute it shows ({attribute}`producer <Camera>`) |
| {attribute}`entity <DataForm>` (field of a form) | {attribute}`entityType <EntityProvider>` (field of providers and renderers); both hold an entity type |
| a provider's {attribute}`sortFields <EntityProvider>`: default order of a list | a renderer's {attribute}`sortFields <EntityRenderer>`: order of the choices in a related-record column filter |
| a provider's {attribute}`filter <EntityProvider>`: fixed, set by the administrator | a column filter: typed in by the user, combined with the provider's filter by AND |
| the **view tree**: navigation in the {ui}`App` tab | the {ui}`Config Tree`: the configuration in the config editor |
| "grid" as in `TrinaGrid`: the table widget of every list | the `GRID` form element: a table inside a form |
| `GridTableColumn`: the type code of a grid column in the database and editor | a separate class: in memory both kinds of column are {cls}`TableColumn` |
| an **entity type** such as `CAMERA` | the entity class {cls}`Camera` it stands for |
