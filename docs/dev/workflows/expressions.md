---
examples: demo          # {cfg} names come from the demo's configuration
covers:
  cyrodracs:
    - framework/src/main/java/sciens/cyrodracs/appconfig/Expression.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/ExpressionType.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/InjectableBaseClass.java
    - framework/src/main/java/sciens/cyrodracs/expression/ExpressionResolver.java
    - framework/src/main/java/sciens/cyrodracs/expression/ExpressionContext.java
    - framework/src/main/java/sciens/cyrodracs/expression/InjectableExecutor.java
    - framework/src/main/java/sciens/cyrodracs/expression/InjectableSourceBuilder.java
    - framework/src/main/java/sciens/cyrodracs/expression/InjectionContext.java
    - framework/src/main/java/sciens/cyrodracs/expression/InjectionContextImpl.java
    - framework/src/main/java/sciens/cyrodracs/expression/FilterInjectable.java
    - framework/src/main/java/sciens/cyrodracs/expression/BooleanInjectable.java
    - framework/src/main/java/sciens/cyrodracs/expression/ValidityMessage.java
    - framework/src/main/java/sciens/cyrodracs/expression/ValidityOutcome.java
    - framework/src/main/java/sciens/cyrodracs/expression/EditorEntityBuilder.java
    - framework/src/main/java/sciens/cyrodracs/expression/CompileCheckService.java
    - framework/src/main/java/sciens/cyrodracs/expression/ExpressionTypeResolver.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/FilterExecutor.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/DataFormEvaluationService.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/EntitySelectService.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/GridDataService.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/DataFormPersistenceService.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/DataFormSaveService.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/ViewDataService.java
    - framework/src/main/java/sciens/cyrodracs/graphql/controller/DataFormQueryController.java
    - framework/src/main/java/sciens/cyrodracs/graphql/controller/ExpressionQueryController.java
  cyrodracs_frontend:
    - lib/basic/form_renderer_view.dart
    - lib/basic/entity_form_data_source.dart
    - lib/core/form_controller.dart
    - lib/core/reactions.dart
    - lib/app_config_editor/app_config_service.dart
    - lib/app_config_editor/expression_editor_dialog.dart
verified:
  cyrodracs: 511f421
  cyrodracs_frontend: 946db07
---

# Expressions: compile and run

An **expression** ({cls}`Expression`) is a small piece of logic stored in
the configuration instead of in the Java code. It has a code, a **type**
({cls}`ExpressionType`), a **base class** ({cls}`InjectableBaseClass`) and a
body ({attribute}`expression <Expression>`, the code itself). Other
configuration entries refer to it by its code. Examples are "which rows may this grid
show" and "is this form field visible". See also the {doc}`/intro/glossary`.

Most expressions are Java code. The backend compiles them at runtime with
[Janino](https://janino-compiler.github.io/janino/) (a small in-memory Java
compiler), keeps the compiled class and runs it each time it is needed. This
page follows an expression from a form in the browser to its result, and
then shows the compile check that the configuration editor runs while you
type.

*The idea behind it, without code:* {doc}`/concepts/dynamic-forms`.

**Before this starts**, the frontend shows a data form (see {doc}`forms`).
Expressions are edited in the configuration editor (see
{doc}`config-editor`).

## In short

1. An expression has a **type**: `STATIC` (a fixed value), `CONTEXT_PATH`
   (a dot path such as `editor.name`), `INJECTABLE_SNIPPET` (Java statements),
   `INJECTABLE_CLASS` (a Java class body) or `SPEL` (not implemented yet).
2. Java expressions also have a **base class**: `FILTER`, `BOOLEAN_VALUE`,
   `SCALAR_VALUE` or `LIST_VALUE`. The body is wrapped into a class that
   extends it ({cls}`FilterInjectable`, {cls}`BooleanInjectable`, …). The base class
   decides what result the code produces.
3. They are used in three places: an **entity provider** can restrict its
   rows with a `FILTER` expression
   ({attribute}`filterInjectableRef <EntityProvider>`), and a form element
   can have a **visibility rule** ({cls}`VisibilityRule`) and an
   **editability rule** ({cls}`EditabilityRule`), each with a
   `BOOLEAN_VALUE` expression. A filter node can also take its value from an
   expression ({attribute}`expressionRef <FilterNode>`).
4. At runtime, a service builds an {cls}`ExpressionContext` with the entity
   being edited (`editor`) and the current form values (`formState`).
   {cls}`ExpressionResolver` looks up the expression, {cls}`InjectableExecutor`
   compiles it once (cached), runs it with a 100 ms time limit and returns
   the result. Expressions only answer questions: they run only inside a
   read-only transaction and never change data.
5. While you edit the code, the editor sends it to
   `compileCheckExpression`; {cls}`CompileCheckService` compiles it without
   running it and returns errors and autocomplete information.

## The expressions in the current configuration

The demo's configuration has expressions of every kind in use:
visibility, editability and validity rules, filters and a context path. This page follows the pair
on the workplace of an employment. The embedded table of addresses in the
form {cfg}`contactForm <DataForm>` needs none: its parent reference
({attribute}`parentReference <DataFormElement>`) keeps it to the edited
contact's rows (see {doc}`forms`, step 3).

**{cfg}`addressesOfEmployerFilter <Expression>`** (type `INJECTABLE_CLASS`,
base class `FILTER`). Used by the entity provider
{cfg}`addressesOfEmployer <EntityProvider>`, which fills the drop-down
{cfg}`workplace <DataFormElement>` in the data form
{cfg}`employmentForm <DataForm>`. Only the addresses of the employment's
employer are offered:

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

Without an employer it returns a condition no address meets (every
address has a contact), so nothing is offered. `setResult(null)` would
mean "no extra filter": all rows of the provider allowed.

**{cfg}`employerSelected <Expression>`** (type `INJECTABLE_SNIPPET`, base
class `BOOLEAN_VALUE`). Used by the visibility rule
{cfg}`workplace_visibility <VisibilityRule>` of the same drop-down
{cfg}`workplace <DataFormElement>`: the field is only shown once an
employer has been chosen. A snippet is only the statements of `execute()`:

```java
Employment e = (Employment) getInjectionContext().getEditorEntity();
setResult(e != null && e.getEmployer() != null);
```

That drop-down also has {attribute}`reloadOnChangeOf <DataFormElement>` =
{cfg}`employer <DataFormElement>`, so both expressions run again whenever
the user picks another employer. Try it: {ui}`Contacts` ›
{ui}`Employments`, {ui}`+`.

## Sequence diagram

```{uml} ../../diagrams/workflow-expressions.puml
:caption: Expressions at runtime (form evaluation) and the compile check in the editor — click to enlarge
:alt: Sequence diagram from opening a form through evaluateDataForm, editor entity building, visibility and filter expressions compiled with Janino and the filtered query, then the compile check from the expression editor dialog
```

## Step by step: running an expression

### 1. The form asks for an evaluation

{cls}`FormRendererView` (`lib/basic/form_renderer_view.dart`) calls
`_evaluateForm` once after the form is first drawn, and again whenever a
field changes that another element lists in
{attribute}`reloadOnChangeOf <DataFormElement>` (then only with that
`changedElement`), and after a row of a table was deleted (then with the
table as `changedElement`). After a field change it is the form's
reaction to {attribute}`reloadOnChangeOf <DataFormElement>`
({cls}`ReloadOnChangeOf`) that asks: it listens for the field's
{cls}`ValueChanged` event on the form controller, empties the editable
dependents first (read-only ones keep their value until the answer) and
then calls `_evaluateForm`. The call
runs through the form's controller ({cls}`FormController`, `evaluate`): every
call gets a number (`_evaluateSeq`); an answer is applied to an element
only if no newer answer has set it already (`_evaluatedSeq`), so a late,
older answer never overwrites a newer one, and an answer that arrives
after the form was closed is dropped. The form's data source
({cls}`EntityFormDataSource`) sends the GraphQL query `evaluateDataForm`
with the form code, the entity id and the current form values
(`entityFormState`, keyed by data binding path, for example
{attribute}`employer <Employment>`; fields that may not be written are left
out).

`DataFormQueryController.evaluateDataForm` hands this to
`DataFormEvaluationService.evaluate` (a read-only transaction). On the
first call it evaluates every element with a visibility rule, an
editability rule or an entity provider (and read-only dotted fields, whose
value it reads from the editor entity, see {doc}`forms`); after a change,
only the elements that depend on the changed one, directly or indirectly
(`resolveAffectedElements`; a changed GRID comes first itself, so its
visibility rule runs again after a row delete).

### 2. The context: `editor` and `formState`

The service builds the **editor entity**: the entity being edited, as a
Java object. `EditorEntityBuilder.buildFromFormState` creates a new,
unsaved instance of the form's entity class and fills it from the form
values, so it reflects edits the user has not saved yet. For a relation
(such as an employment's {attribute}`employer <Employment>`) the form value is an id, and the related
entity is loaded from the database. If there are no form values but an
entity id, the saved entity is loaded instead. A value that does not fit
its attribute (19.5 in a whole-number field, a bad id) leaves that
attribute empty instead of failing the whole evaluation.

Both go into an {cls}`ExpressionContext` under the names `editor` and
`formState`. Inside the expression code, they are reached through
`getInjectionContext()`, which returns an {cls}`InjectionContext` with
`getEditorEntity()`, `getFormState()` and `getFormValue(path)`.

For the visibility rule of a GRID element the service also counts the
table's stored rows for the record ({cls}`GridRowCounter`
`visibilityContext`: {cls}`GridSurfaceResolver` `resolveRows`,
then {cls}`FilterExecutor` `countMatching`; 0 for a record not saved yet) and
puts the number into a copy of the context under
`ExpressionContext.GRID_ROW_COUNT`; the code reads it with
`getGridRowCount()`, which is `null` in every other expression. It is
counted beforehand because the expression itself runs on another thread,
without the database. The demo's {cfg}`contactForm <DataForm>` uses it:
{cfg}`showJobs <Expression>`, {cfg}`showStaff <Expression>`,
{cfg}`showMembers <Expression>` and {cfg}`showSeries <Expression>` show
the tables {cfg}`jobs <DataFormElement>`, {cfg}`staff <DataFormElement>`,
{cfg}`members <DataFormElement>` and {cfg}`series <DataFormElement>` for
the matching kind of contact and also while they still have rows, so
switching the kind hides no data. The check
before a save uses the same helper (below), so the screen and the save
agree whether a table is shown.

### 3. Visibility and editability: `resolveBoolean`

For an element with a visibility rule, the service calls
`ExpressionResolver.resolveBoolean` with the rule's expression code; for an
element with an editability rule, it does the same with that rule's
expression, and the answer becomes the element's `editable` flag. The
resolver finds the expression in the in-memory configuration
({cls}`AppConfigStore`) and checks that its base class is `BOOLEAN_VALUE`, then
calls `InjectableExecutor.executeBoolean`.

A **validity rule** ({cls}`ValidityRule`) is not part of this evaluation;
it runs only in the check of a record (below). For it the resolver's
`resolveValidity` calls `InjectableExecutor.executeValidity`, which returns
a {cls}`ValidityOutcome`: the result and the expression's message.
{cls}`BooleanInjectable` implements {cls}`ValidityMessage` with
`getMessage()` returning null (the standard text {ui}`Invalid value`). The
class header is generated, so only an `INJECTABLE_CLASS` body can override
`getMessage()`; a snippet always gets the standard text. `getMessage()`
runs after `execute()`, outside the time limit, so the text is best worked
out in `execute()` and only returned there. In the demo
{cfg}`foundedYearValid <Expression>` (a class with its own message) and
{cfg}`closedYearValid <Expression>` (a snippet, {ui}`Invalid value`) show
both kinds; an editability rule is {cfg}`eventIsOver <Expression>`, which
unlocks the rating of a registration only after the event.

### 4. Compile once, run every time

{cls}`InjectableExecutor` keeps compiled classes in a cache keyed by the
expression's code plus a fingerprint of its type, base class and body
(`cacheKey`). On the first use, `getOrCompile` builds the full Java
source with {cls}`InjectableSourceBuilder`: a fixed package, the imports
(`sciens.cyrodracs.expression.*`, `sciens.cyrodracs.appconfig.*`, the
application's model package from the setting `cyrodracs.app.model-package`
as a wildcard import, in the demo `demo.model.*`, then
`java.util.*`, `java.time.*`) and a class that extends the base class. For
`INJECTABLE_CLASS` the body goes into the class as is; for
`INJECTABLE_SNIPPET` it goes inside a generated `execute()` method.
Janino's `SimpleCompiler` compiles the source in memory, with the class
loader of the model classes as its parent (`EntityTypeRegistry.modelClassLoader`),
so the expression sees the same entity classes as JPA. The builder is a
Spring bean; the executor's no-argument constructor (used by unit tests)
gives a builder with the framework imports only.

To run it, the executor creates a new instance, hands it the
{cls}`InjectionContext` (built from the {cls}`ExpressionContext`) and calls
`execute()` on a thread of its own small pool (four daemon threads). If it
takes longer than 100 ms, the request fails with a message naming the
expression.

Before that, the executor checks that the calling thread is in a
**read-only transaction**. Every service that runs expressions is
`@Transactional(readOnly = true)`; a call from code that can write data is
refused with an error. So an expression that calls a setter on the record
it is given can never cause that change to be saved. The code reports its answer with
`setResult(...)`; the executor reads it with `getResult()`. For
{cfg}`employerSelected <Expression>` the answer becomes the element's `visible`
flag.

### 5. Filters: `filterInjectableRef`

For an element with an entity provider (a drop-down), the service calls
`EntitySelectService.candidates` with the same form values (a locked
drop-down gets only the text of its record, without a query of the
provider). If the provider filters by expression (a
{attribute}`filterInjectableRef <EntityProvider>` or an
{attribute}`expressionRef <FilterNode>` in any filter node,
`ConfigIntegrityChecker.usesExpression`), it builds the same kind of context and calls
`FilterExecutor.executePagedQuery` with it; a provider without expressions is queried
without context.

`FilterExecutor.materialiseFilter` combines two parts:

- the provider's fixed {attribute}`filter <EntityProvider>`. If one of its
  filter nodes has an {attribute}`expressionRef <FilterNode>`,
  `ExpressionResolver.resolve` computes the value and puts
  it into a copy of the node. In the demo the provider
  {cfg}`venuesOfOrganiser <EntityProvider>` of the field
  {cfg}`venue <DataFormElement>` in {cfg}`eventForm <DataForm>` has the
  filter node {cfg}`ofOrganiser <FilterNode>`:
  {attribute}`contact.id <Address>` `EQUALS` the value of the
  `CONTEXT_PATH` expression {cfg}`organiserIdOfEditor <Expression>`
  (`editor.series.organiser.id`), so the venue can only be one of the
  addresses of the series' organiser.

- the {attribute}`filterInjectableRef <EntityProvider>`:
  `ExpressionResolver.resolveFilter` checks that the base class is `FILTER`
  and runs it via `InjectableExecutor.executeFilter`. A
  {cls}`FilterInjectable` builds its
  result with the helpers `comparison`, `and`, `or`, `in`, `isNull` and
  `isNotNull`.

Both are joined with AND (a missing part is simply left out), and then the
query runs as for a list view (see {doc}`list-view`). Each row is rendered
with the element's entity renderer into an option. A drop-down with more
than 50 candidates gets no options but becomes a search field; each search
(query `entitySelectCandidates`, `EntitySelectService.candidatesFor`) runs
the same filter with the same context.

### 6. Back in the browser

The answer contains, per element, `visible`, the `options` (or, for a
locked or searchable drop-down, the `label` of its record), `editable` and,
for read-only dotted fields, the `value`. {cls}`FormRendererView` skips
hidden elements when it builds the rows, rebuilds drop-downs whose options
changed with the new list, and keeps a field with an editability rule
locked until the answer says `editable`.

### Who passes a context

| Where | Context |
|---|---|
| `DataFormEvaluationService.evaluate` (visibility, drop-down options) | `editor` from form values, `formState` |
| `DataFormEvaluationService.evaluate` (editability) | `editor` = the record as stored; for a new record, from the form values; `formState` |
| `EntitySelectService.candidates` with a data form code (options in the evaluation, query `entitySelectCandidates`) | `editor` from form values, `formState` |
| `GridDataService.getGridData` (grids inside a form, query `gridData`) | `editor` from form values or the saved entity, `formState` |
| `DataFormPersistenceService.checkBeforeSave`, editability rules | `editor` = the record as stored (for a new record: a temporary record with the form values), `formState` = the form values |
| `DataFormPersistenceService.checkBeforeSave` and `check` (query `checkDataForm`), visibility and validity rules, filtered drop-downs | `editor` = the record as it would be saved (the stored record or a new one, with the form values applied; for validity rules also with hidden fields emptied), `formState` = the form values (keys = element codes) |
| `ViewDataService.getDataPaged` (list views) and its column filters | **none**: expressions are not used |

When the form is saved, {cls}`DataFormSaveService` works in two
transactions, one after the other. First
`DataFormPersistenceService.checkBeforeSave`, read-only: it runs the
editability rules and removes the values of elements that are not
editable for this record. Then it applies the form values to the record
as it would be saved (the loaded record for an edit, a new one otherwise;
it is never written and is dropped afterwards), runs the visibility rules
on it (a hidden field is set empty, a rule that cannot decide blocks the
save), runs the validity rules of the fields that apply, and, for every
drop-down whose provider filters by an expression, asks whether the
selected record is among the provider's rows (one query, with the
selected id added to the filter). Unsaved rows of a grid (pending
children) are checked the same way, with the unsaved parent set as their
grid's parent reference; but first the visibility rule of each grid that
pending rows name runs (with the row count of {cls}`GridRowCounter`), and
the rows of a hidden grid are marked dropped: not checked, not saved. The first problem refuses the save. Then the save
itself runs, in a write transaction without any expression; it gets the
hidden fields from the check, so they are not mandatory there. So filters
and rules are enforced on the server, not only in the form. The query
`checkDataForm` runs the same check without saving and returns every
problem; details in {doc}`forms`.

The column filter value lists of a grid ({cls}`PickerCandidatesService`,
{cls}`EnumValuesService`) also run the provider's filter expression, with only
`editor` (the saved entity) in the context; see {doc}`column-filters`.

## Step by step: the compile check

### 1. The editor dialog

In the configuration editor, an expression has an {ui}`Edit Source` button.
It opens {cls}`ExpressionEditorDialog`
(`lib/app_config_editor/expression_editor_dialog.dart`), a code editor
that shows the imports above the code. It does not keep its own copy: it
asks the backend once per app run with the query `expressionImports`
(`AppConfigService.fetchExpressionImports`), answered by
`ExpressionQueryController.expressionImports` from the same
{cls}`InjectableSourceBuilder` (until the answer is there it shows
"loading imports…", on failure "Imports not loaded: …"). 500 ms after the last
keystroke, and again before saving, `_compileCheck` calls
`AppConfigService.compileCheck`, which sends the GraphQL query
`compileCheckExpression` with the type, the base class and the code.

### 2. Check, don't run

`ExpressionQueryController.compileCheckExpression` calls
`CompileCheckService.check`. It builds the source with the same
{cls}`InjectableSourceBuilder` as at runtime (so the check and the real
compilation always see the same scaffold) and compiles it with Janino. The
code is never executed. If compilation fails, the error's line number is
converted from the generated source back to a line in the user's code.

Independently, `ExpressionTypeResolver.resolve` parses the source with
JavaParser and collects the declared variables, parameters and helper
methods with their types, plus the public methods of those types (found by
reflection, following return types). It turns a simple type name into a
class by trying the builder's imported packages and `java.lang`, through
the builder's class loader, as the compiler does. This `typeContext` is returned even
when the code does not compile, and the dialog uses it for autocomplete
after a variable name and a dot.

### 3. Back in the dialog

The dialog lists the errors. {ui}`Save` is blocked while there are errors;
otherwise the dialog returns the code to the configuration editor, which
saves it like any other field (see {doc}`config-editor`).

## Good to know

- **A changed expression is compiled again on its next use.** Compiled
  classes are cached in {cls}`InjectableExecutor` under the expression code
  plus a fingerprint of its type, base class and body, so a saved new body
  gets a new cache entry; no restart is needed. Every configuration change
  also clears the cache (`invalidateCache`) once it is committed.
- **List views ignore expressions.** A list view has no form, so
  {cls}`ViewDataService` and the value lists of its column filters use only
  the provider's fixed conditions (`FilterExecutor.listViewFilter`): the
  {attribute}`filterInjectableRef <EntityProvider>` is not run, and a
  filter node with an {attribute}`expressionRef <FilterNode>` is left out
  (a group left empty disappears). The config editor offers only providers
  without expression filters for list views, and the Admin tab warns about
  a list view that uses one.
- **Drop-downs wait for the evaluation.** In a form, an
  {cls}`_EntitySelectField` takes its options from the `evaluateDataForm`
  answer, where the filter expression has run (a searchable one asks
  `entitySelectCandidates` with the form values). Only if that answer fails or
  brings no options for it does it load them through the form's data
  source with the query `entitySelectOptions`, which has no form context and so no filter
  expression.
- **`routeParams` and `sessionData` are always empty for now.** The
  {cls}`InjectionContext` offers `getRouteParam` and `getSessionValue`, but no
  service puts these into the context yet.
- **Type-mismatch warnings never appear in the editor.**
  {cls}`CompileCheckService` can warn when the code calls
  `getEditorEntity(SomeClass.class)` with a class that does not match the
  expected entity type, but the frontend never sends `expectedEntityType`.
- **Expressions are trusted code.** They are written by the administrator
  and compiled with the application's class loader; there is no sandbox,
  so an expression can call any class on the class path. The rules are a
  contract: answer a question, never change data. What the backend
  enforces is the read-only transaction and the time limit.
- **An endless loop cannot be stopped.** Java has no safe way to end a
  thread. A looping expression fails its request after 100 ms but keeps
  its pool thread busy until the backend restarts. When all four threads
  are busy, every further expression fails at once with "All expression
  threads are busy", naming the expression, instead of starting more
  threads.
- **`SPEL` is not implemented**; `ExpressionResolver.resolve` throws for it.
  `STATIC` and `CONTEXT_PATH` work only for filter node values, which use
  `resolve` (in the demo {cfg}`organiserIdOfEditor <Expression>`, with the
  workaround above).
- **One import for the whole model package.** The generated source imports
  the package of the setting `cyrodracs.app.model-package` with a wildcard,
  so expressions name entities and the enums beside them (in the demo for
  example `ContactKind`, used by {cfg}`isPerson <Expression>`) by their
  simple names. Classes in sub-packages
  of the model package are not imported; write their full name. Another
  application only sets its own package; see {doc}`../framework-vs-app`.

## Where to look in the code

| What | Where |
|---|---|
| Expression model, types, base classes | {cls}`Expression`, {cls}`ExpressionType`, {cls}`InjectableBaseClass` (`appconfig/`) |
| Look up and dispatch by type / base class | {cls}`ExpressionResolver` (`resolve`, `resolveFilter`, `resolveBoolean`, `resolveValidity`) |
| Compile, cache, run with time limit, read-only check, thread pool | {cls}`InjectableExecutor` |
| Check before a save, then save | {cls}`DataFormSaveService`, `DataFormPersistenceService.checkBeforeSave` |
| Generated source (package, imports, class) | {cls}`InjectableSourceBuilder` |
| Import block of the editor | `ExpressionQueryController.expressionImports`, `AppConfigService.fetchExpressionImports` |
| What the code can see | {cls}`InjectionContext`, {cls}`FilterInjectable`, {cls}`BooleanInjectable` |
| Editor entity from form values | `EditorEntityBuilder.buildFromFormState` |
| Static + expression filter merge | `FilterExecutor.materialiseFilter` |
| Visibility and options of form elements | `DataFormEvaluationService.evaluate`, `EntitySelectService.candidates` |
| Grids in forms | `GridDataService.getGridData` |
| Compile check and autocomplete data | {cls}`ExpressionQueryController`, {cls}`CompileCheckService`, {cls}`ExpressionTypeResolver` |
| Form side | `cyrodracs_frontend/lib/basic/form_renderer_view.dart` (`_evaluateForm`, `_isElementVisible`) |
| Editor side | `cyrodracs_frontend/lib/app_config_editor/expression_editor_dialog.dart`, `app_config_service.dart` (`compileCheck`) |
