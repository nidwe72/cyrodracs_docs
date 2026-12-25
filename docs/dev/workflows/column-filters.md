---
examples: demo          # {cfg} names come from the demo's configuration
covers:
  cyrodracs:
    - framework/src/main/java/sciens/cyrodracs/graphql/controller/ColumnFilterController.java
    - framework/src/main/java/sciens/cyrodracs/graphql/controller/ViewQueryController.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/ColumnFilterMeta.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/ColumnFilterType.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/TableColumn.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/ColumnFilterMetadataService.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/PickerCandidatesService.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/EnumValuesService.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/GridSurfaceResolver.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/UserFilterInputs.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/ViewDataService.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/FilterExecutor.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/value/ValueConverter.java
  cyrodracs_frontend:
    - lib/app/app_view.dart
    - lib/core/models/column_filter_meta.dart
    - lib/widgets/filters/column_filter_input.dart
    - lib/core/debouncer.dart
    - lib/widgets/filters/filter_focus.dart
    - lib/widgets/grid/form_grid.dart
    - lib/core/like_pattern.dart
    - lib/widgets/filters/string_filter_input.dart
    - lib/widgets/filters/number_range_filter_input.dart
    - lib/widgets/filters/boolean_filter_input.dart
    - lib/widgets/filters/date_range_filter_input.dart
    - lib/widgets/filters/year_month_range_filter_input.dart
    - lib/widgets/filters/datetime_range_filter_input.dart
    - lib/widgets/filters/entity_ref_filter_input.dart
    - lib/widgets/filters/enum_filter_input.dart
    - lib/widgets/grid/column_sort.dart
    - lib/widgets/grid/trina_grid_adapter.dart
    - lib/widgets/grid/trina_grid_header.dart
verified:
  cyrodracs: 511f421
  cyrodracs_frontend: 27b872e
---

# Column filters and sorting

Every list view has a two-row header: the column label, which you click to
sort, and below it a **filter input** that fits the column's data type. This
page follows a filter or a sort click from the header to the database query.

*The idea behind it, without code:* {doc}`/concepts/showing-data`.

**Before this starts**, the list view is already on screen. The basic data
request (`viewData`, the configuration lookup, the count and data query,
column rendering) is described in {doc}`list-view`. This page covers only
what filters and sorting add to it. Terms such as **view node**
({cls}`ViewNode`), **entity provider** ({cls}`EntityProvider`) and **entity
renderer** ({cls}`EntityRenderer`) are explained in the
{doc}`/intro/glossary`.

## In short

1. When a list view opens, the frontend asks the backend **which filter type
   fits each column** (`columnFilterMetadata`). The backend decides this from
   the Java type at the end of the column's path.
2. The frontend puts a matching widget under each header: a text field, a
   from/to range, a yes/no switch, a dropdown for enums, or a search-as-you-type
   picker for related entities.
3. When a filter value changes or a header is clicked, the frontend builds
   **one user filter** (all active column filters combined with AND) and at
   most **one sort field**, and requests page 0 again.
4. The backend combines the user filter with the entity provider's own
   fixed filter conditions using AND, so the user can only narrow the
   configured result. A user sort **replaces** the provider's sort; a column
   showing a related record sorts by the text it shows; the entity `id` is
   always the last sort key.

## Sequence diagram

```{uml} ../../diagrams/workflow-column-filters.puml
:caption: Column filters and sorting — click to enlarge
:alt: Sequence diagram showing the filter metadata request, a debounced text filter, the related-entity picker, a sort click and the filtered, sorted viewData request with the backend filter merge
```

## Step by step

### 1. Which filter fits which column

When a list view is opened, `AppView._fetchColumnMeta` sends the GraphQL
query `columnFilterMetadata` with a scope `{viewNodeCode}`. The same query
also accepts `{dataFormCode, elementCode}` for a grid inside a form; exactly
one of the two must be given.

`ColumnFilterController.columnFilterMetadata` passes the scope to
`ColumnFilterMetadataService.getMetadata`. The service finds the
{cls}`ViewNode` (it must be of type `ENTITY_LIST`), its entity provider and the provider's
entity class. Then, for every table column, `buildMeta` walks the column
{attribute}`key <TableColumn>` through the JPA metamodel (`walkToLeaf`):
every segment except the last must be a single reference to another entity, and the last segment is the
attribute that decides the filter type:

| Attribute at the end of the path | Filter type |
|---|---|
| `String` | `STRING` |
| `Integer`, `Long`, `Short`, `BigInteger`, `Double`, `Float`, `BigDecimal` (and primitives) | `NUMBER` |
| `LocalDate`, `java.sql.Date` | `DATE` |
| `YearMonth` | `YEAR_MONTH` |
| `LocalDateTime`, `Instant`, `OffsetDateTime` | `DATETIME` |
| `Boolean` / `boolean` | `BOOLEAN` |
| any Java enum | `ENUM`, with all enum constants in `enumValues` |
| a reference to another entity (many-to-one / one-to-one) | `ENTITY_REF`, **only if** the column has an entity renderer with at least one search field; otherwise `UNSUPPORTED` |
| anything else (collections, embedded objects, unknown types, paths that cannot be resolved) | `UNSUPPORTED` |

The answer is a list of {cls}`ColumnFilterMeta` objects (column key, filter
type, renderer reference, enum values and the column's
{attribute}`restrictByVisibleRows <TableColumn>` setting, explained in
step 3).

Examples from the demo's contact list (view {cfg}`contacts <ViewNode>`,
entity {cls}`Contact`; {ui}`Contacts` › {ui}`All contacts`):

| Column header | Column key | Java type | Filter type |
|---|---|---|---|
| {ui}`Name` | {attribute}`name <Contact>` | `String` | `STRING` |
| {ui}`Kind` | {attribute}`kind <Contact>` | enum {cls}`ContactKind` | `ENUM` (`PERSON`, `ORGANISATION`) |
| {ui}`E-mail` | {attribute}`email <Contact>` | `String` | `STRING` |
| {ui}`Nationality` | {attribute}`nationality <Contact>` | {cls}`Country` reference, renderer {cfg}`countryCaption <EntityRenderer>` with search fields `name`, `code` | `ENTITY_REF` |
| {ui}`Active` | {attribute}`active <Contact>` | `Boolean` | `BOOLEAN` |
| {ui}`Created` | {attribute}`createdAt <Contact>` | `LocalDateTime` | `DATETIME` |

Other lists show the remaining types: {ui}`Born` in
{cfg}`persons <ViewNode>` ({attribute}`birthDate <Contact>`, `LocalDate`:
`DATE`), {ui}`From` and {ui}`Workload %` in {cfg}`employments <ViewNode>`
({attribute}`fromMonth <Employment>`, `YearMonth`: `YEAR_MONTH`;
{attribute}`workloadPercent <Employment>`, `Integer`: `NUMBER`). The column
{ui}`Start` in {cfg}`events <ViewNode>` ({attribute}`startTime <Event>`, a
`LocalTime`) has no filter type: `UNSUPPORTED`, no filter input.

In the view {cfg}`employments <ViewNode>`, both related-record columns get
a picker: {ui}`Employee` and {ui}`Employer` (renderer
{cfg}`contactName <EntityRenderer>`, search fields `name` and `email`). A
search field can follow a relation with dots: the {ui}`Series` column of
{cfg}`events <ViewNode>` uses the renderer
{cfg}`seriesCaption <EntityRenderer>`, whose search fields are `name` and
`organiser.name`. A related-record column whose renderer has no search
fields gets `UNSUPPORTED` and shows no filter input (in the demo only its
test configuration has one, `tCountryBare`).

### 2. The filter widgets

The frontend stores the answer in `_columnMeta` (a map from column key to
{cls}`ColumnFilterMeta`; the wire name `ENUM` becomes `ColumnFilterType.entityEnum`
in Dart). For each column header, `_buildFilterInputFor` calls
`buildColumnFilterInput` (`lib/widgets/filters/column_filter_input.dart`),
which picks the widget:

| Filter type | Widget | Value it reports |
|---|---|---|
| `STRING` | {cls}`StringFilterInput` | the typed text |
| `NUMBER` | {cls}`NumberRangeFilterInput` | `{from, to}`, each optional |
| `DATE` | {cls}`DateRangeFilterInput` | `{from, to}` as `yyyy-MM-dd` |
| `YEAR_MONTH` | {cls}`YearMonthRangeFilterInput` | `{from, to}` as `yyyy-MM` |
| `DATETIME` | {cls}`DateTimeRangeFilterInput` | `{from, to}`; *from* at `00:00:00`, *to* at `23:59:59` of the picked day |
| `BOOLEAN` | {cls}`BooleanFilterInput` | `true`, `false` or nothing ({ui}`any`) |
| `ENUM` | {cls}`EnumFilterInput` | one enum constant name, or nothing ({ui}`any`) |
| `ENTITY_REF` | {cls}`EntityRefFilterInput` | `{id, label}` of the picked entity |
| `UNSUPPORTED` | no widget | — |

**Debouncing.** The text and number fields do not react to every keystroke.
They call `Debouncer.run` (`debouncer.dart`), which restarts a 300 ms timer
on each call; only when the user stops typing for 300 ms is the value passed
on. Every column has its own debouncer, so typing in a second column does
not cancel the first. Date, year-month, boolean, enum and entity choices are deliberate clicks
and are passed on immediately.

Every widget ends in the same callback, `AppView._onColumnFilterChanged`. It
stores the value in `_columnFilters` (an empty value removes the column's
entry), redraws the headers and calls `_fetchEntities` for **page 0**.

**Typing on while the list reloads.** The answer builds a new grid with
new header fields (see {doc}`list-view`, step 4), so the text fields keep
their state in the host: the text in their `TextEditingController`s, the
keyboard focus in a `FocusNode` per field ({cls}`FilterFieldFocus`, by the
same keys). Just before the new grid is built, `beforeRemount` notes which
filter has the focus and where the cursor is; after the frame it gives the
focus back to that filter and puts the cursor where it was. So a word can
be typed slowly, with a new request after every pause. Form tables
({cls}`FormGrid`) do the same in `_remountGrid`.

### 3. The pickers: related entities and enums

The two picker widgets ask the backend for their options. Both send the
current user filter along, so the options can follow the other filters.

**Related entities ({cls}`EntityRefFilterInput`).** When the field gets focus,
it opens an overlay and sends the GraphQL query
`entityRefPickerCandidates` with the scope, the column key, the typed term
(after 300 ms of quiet time, none on first open), page 0, size 25, and the
current user filter. `PickerCandidatesService.getCandidates`:

- finds the column's target entity class (for {ui}`Nationality` in
  {cfg}`contacts <ViewNode>`: {cls}`Country`) and the column's entity
  renderer;
- removes the picker's own column from the user filter
  (`stripPickerOwnFilter`), so a value already chosen in this column does
  not hide the alternatives;
- if the column's {attribute}`restrictByVisibleRows <TableColumn>` is true
  (the default), restricts
  the candidates to entities that actually occur in the rows the list would
  show with the provider's filter and the *other* column filters. In a
  list view that is the provider's fixed conditions
  (`FilterExecutor.listViewFilter`, no expressions); in a grid inside a
  form, the filter with its expressions run for the edited record
  (`materialiseFilter`), and, for a grid with a parent reference, only
  that record's rows (`GridSurfaceResolver.resolveRows`). For simple cases it rewrites the row filter into a filter
  on the candidate entity; otherwise it uses a `SELECT DISTINCT` subquery
  over the rows. If the flag is false, all entities of the target type are
  candidates ({ui}`Nationality` in {cfg}`contacts <ViewNode>` has it off,
  so its picker offers every country, not only those of the listed
  contacts);
- matches the typed term case-insensitively and literally
  (`FilterExecutor.containsPattern`: `LIKE %term%` with `%`, `_` and `\`
  escaped) against the renderer's {attribute}`searchFields <EntityRenderer>` (for
  {cfg}`countryCaption <EntityRenderer>`: `name` and `code`), combined
  with OR;
- sorts by the renderer's {attribute}`sortFields <EntityRenderer>`, then
  `id`, and renders each
  candidate's label with the renderer's template, compiled by the shared
  {cls}`LabelRenderer` and run on the candidate record (as in lists,
  tables and selects; no HTML escaping).

Picking a candidate reports `{id, label}`; the clear icon reports nothing.
When any other column filter changes, the open overlay closes, because its
candidates may no longer fit.

**Enums ({cls}`EnumFilterInput`).** Each time the dropdown opens, it sends the
GraphQL query `enumValuesForColumn` (scope, column key, user filter).
`EnumValuesService.getValues` returns all enum constants if the column's
{attribute}`restrictByVisibleRows <TableColumn>` is false. Otherwise it runs a `SELECT DISTINCT` on
the column over the rows matching the provider's filter (in a list view its
fixed conditions only, as for the entity picker) and the other column
filters, and returns only those values, in the enum's declaration
order. The column must be stored as `@Enumerated(EnumType.STRING)`. If the
request fails, the dropdown silently falls back to the constants from
`ColumnFilterMeta.enumValues`. The first entry, {ui}`any`, clears the filter.

### 4. Sorting

Clicking a header label calls `AppView._onSortToggle`. `cycleSortDirection`
(`lib/widgets/grid/column_sort.dart`) moves the column through *unsorted →
ascending → descending → unsorted*. Clicking another column starts that one
at ascending; only **one column** is sorted at a time. The header shows an
arrow for the active column. Then `_fetchEntities` loads page 0.

### 5. Composing the request

`_fetchEntities` adds two variables to the `viewData` query:

- `userSort`: `[{field: <column key>, direction: ASC|DESC}]`, or nothing.
- `userFilter`: built by `_composeUserFilter` from `_columnFilters`. Each
  active column becomes one `COMPARISON` node; all of them go into one
  `AND_GROUP`. If no filter is active, nothing is sent.

| Filter type | Comparison sent |
|---|---|
| `STRING` | `field LIKE %text%`, with `%`, `_` and `\` in the text escaped (`likeContains`) |
| `NUMBER`, `DATE`, `YEAR_MONTH`, `DATETIME` | `field GREATER_THAN_OR_EQUAL from` and/or `field LESS_THAN_OR_EQUAL to` |
| `BOOLEAN` | `field EQUALS true/false` |
| `ENUM` | `field EQUALS <constant>` |
| `ENTITY_REF` | `<field>.id EQUALS <id>` |

For example, typing {val}`Berger` into {ui}`Name` and picking
{rec}`Austria <Country>` under {ui}`Nationality` in the contact list
(Austria has id 14 in the demo's data) sends:

```json
{
  "type": "AND_GROUP",
  "children": [
    {"type": "COMPARISON", "field": "name", "operator": "LIKE", "value": "%Berger%"},
    {"type": "COMPARISON", "field": "nationality.id", "operator": "EQUALS", "value": "14"}
  ]
}
```

The list then shows {rec}`Berger, Anna <Contact>` and
{rec}`Berger, Karl <Contact>`; the organisation "Berger & Söhne" has no
nationality and drops out.

### 6. Merging on the backend

`ViewQueryController.viewData` converts the GraphQL input with
`UserFilterInputs.toFilterNode` and `UserFilterInputs.toSortFields` into the
same {cls}`FilterNode` and {cls}`SortField` objects the configuration uses. The input
type `FilterNodeInput` has no expression reference, so users cannot run
expressions through a filter. A `COMPARISON` without field or operator, or a
sort entry without field or direction, is rejected.

`ViewDataService.getDataPaged` reduces the provider's filter to its fixed
conditions (`FilterExecutor.listViewFilter`, see {doc}`list-view`), rewrites
the user sort with `FilterExecutor.sortByShownText` and passes both to
`FilterExecutor.executePagedQuery`:

- **Filter merge.** `mergeFilters(provider filter, user filter)` returns
  whichever exists, or a new `AND_GROUP` with both as children. Example: the
  view {cfg}`persons <ViewNode>` uses the provider
  {cfg}`persons <EntityProvider>`, whose filter is the comparison
  {attribute}`kind <Contact>` `EQUALS` `PERSON`. A user filter on
  {ui}`Last name` is added next to it with AND, so the user can search
  within persons but never sees an organisation.
- **Building the predicate.** `buildPredicate` turns the tree into a JPA
  Criteria predicate. `walkPath` follows dotted fields such as
  `nationality.id` with left joins. `LIKE` compares in lower case, so text filters ignore
  case, and uses `\` as escape character (`LIKE_ESCAPE`). Values arrive as
  text and are converted to the attribute's Java type by
  {cls}`ValueConverter` (`convertValue`): numbers (including `Short`,
  `BigInteger`, `BigDecimal`; whole numbers also from `12.0`), booleans,
  enums, `YearMonth`, `LocalDate`, `java.sql.Date`, `LocalTime`,
  `LocalDateTime`, `Instant`, `OffsetDateTime`. A value that cannot be
  converted fails the request with a message naming the type.
- **Sorting by the shown text.** A sort on a column that shows a related
  record was rewritten by `sortByShownText`: the
  column's entity renderer's {attribute}`sortFields <EntityRenderer>` are
  put under the column key, so {ui}`Nationality`
  ({attribute}`nationality <Contact>`, renderer
  {cfg}`countryCaption <EntityRenderer>`) sorts by
  {attribute}`nationality.name <Contact>`. Descending reverses them. A
  renderer without sort fields gives the attributes its template shows
  (see {doc}`list-view`); only without a renderer, or with a template that
  names no attribute, the column sorts by the reference's id.
- **Text filters are plain text.** The text is sent as `LIKE %…%` with
  `%`, `_` and `\` escaped (`like_pattern.dart`); the backend uses `\` as
  the escape character, so a typed `%` matches a percent sign.
- **Sort replacement.** If `userSort` is not empty it is used *instead of*
  the provider's sort fields; otherwise the provider's sort fields apply.
  Example: the provider {cfg}`allEvents <EntityProvider>` sorts by
  {attribute}`series.name <Event>` ascending, then
  {attribute}`year <Event>` descending; clicking the {ui}`Year` header in
  {cfg}`events <ViewNode>` sorts by {attribute}`year <Event>` only, the
  series order is gone.
- **Tiebreaker.** `id ASC` is always added as the last sort key, so rows
  with equal sort values keep the same order from page to page.

The same merged filter is used for the count query, so the page count
("page 1 of …") reflects the filter. The rest is the normal list view flow.

## Good to know

- **Only the first 25 picker candidates are shown.** The entity picker always
  asks for page 0 with size 25; when more match, the list ends with a line
  such as {ui}`12 more, type to narrow`.
- **One value per picker.** Entity and enum filters select exactly one
  value (`EQUALS`); there is no multi-select.
- **Filters and sort are reset when another view is opened**
  (`_resetFilterStateForViewChange`), and the {ui}`Clear filters` button
  above the table calls
  `_clearColumnFilters` to clear all filters at once.
- **If the metadata request fails**, `_columnMeta` stays empty and the list
  shows no filter inputs; the data is still loaded.
- **Grids inside forms use the same filter machinery** with the scope
  `{dataFormCode, elementCode}`; see {doc}`forms`.
- **The filterable types come from the entity classes.** The demo's
  entities ({cls}`Contact`, {cls}`Address`, {cls}`Event`, …) are the
  example; a new application gets filters automatically as long as its
  attributes use the types in the table in step 1.

## Where to look in the code

| What | Where |
|---|---|
| Metadata request, filter and sort state, request composition | `cyrodracs_frontend/lib/app/app_view.dart` (`_fetchColumnMeta`, `_buildFilterInputFor`, `_onColumnFilterChanged`, `_onSortToggle`, `_composeUserFilter`, `_fetchEntities`) |
| Filter widgets | `cyrodracs_frontend/lib/widgets/filters/` (`buildColumnFilterInput`, {cls}`Debouncer`, {cls}`EntityRefFilterInput`, {cls}`EnumFilterInput`, …) |
| Header with sort arrow and filter row | `cyrodracs_frontend/lib/widgets/grid/trina_grid_header.dart` ({cls}`SortableFilterableHeader`), `column_sort.dart` |
| GraphQL entry points | {cls}`ColumnFilterController` (`columnFilterMetadata`, `entityRefPickerCandidates`, `enumValuesForColumn`), `ViewQueryController.viewData` |
| Filter type per column | `ColumnFilterMetadataService.getMetadata` |
| Picker options | `PickerCandidatesService.getCandidates`, `EnumValuesService.getValues` |
| GraphQL input → filter tree and sort | {cls}`UserFilterInputs` |
| Fixed conditions, sort by shown text, LIKE escaping | `FilterExecutor.listViewFilter`, `sortByShownText`, `containsPattern`; `cyrodracs_frontend/lib/core/like_pattern.dart` |
| Filter merge, sort replacement, tiebreaker | `FilterExecutor.executePagedQuery`, `mergeFilters` |
| Text → Java type | {cls}`ValueConverter` |
