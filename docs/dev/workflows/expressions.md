---
covers:
  cyrodracs:
    - src/main/java/sciens/cyrodracs/appconfig/Expression.java
    - src/main/java/sciens/cyrodracs/appconfig/ExpressionType.java
    - src/main/java/sciens/cyrodracs/appconfig/InjectableBaseClass.java
    - src/main/java/sciens/cyrodracs/expression/ExpressionResolver.java
    - src/main/java/sciens/cyrodracs/expression/ExpressionContext.java
    - src/main/java/sciens/cyrodracs/expression/InjectableExecutor.java
    - src/main/java/sciens/cyrodracs/expression/InjectableSourceBuilder.java
    - src/main/java/sciens/cyrodracs/expression/InjectionContext.java
    - src/main/java/sciens/cyrodracs/expression/InjectionContextImpl.java
    - src/main/java/sciens/cyrodracs/expression/FilterInjectable.java
    - src/main/java/sciens/cyrodracs/expression/BooleanInjectable.java
    - src/main/java/sciens/cyrodracs/expression/EditorEntityBuilder.java
    - src/main/java/sciens/cyrodracs/expression/CompileCheckService.java
    - src/main/java/sciens/cyrodracs/expression/ExpressionTypeResolver.java
    - src/main/java/sciens/cyrodracs/appconfig/service/FilterExecutor.java
    - src/main/java/sciens/cyrodracs/appconfig/service/DataFormEvaluationService.java
    - src/main/java/sciens/cyrodracs/appconfig/service/EntitySelectService.java
    - src/main/java/sciens/cyrodracs/appconfig/service/GridDataService.java
    - src/main/java/sciens/cyrodracs/appconfig/service/DataFormPersistenceService.java
    - src/main/java/sciens/cyrodracs/appconfig/service/ViewDataService.java
    - src/main/java/sciens/cyrodracs/graphql/controller/DataFormQueryController.java
    - src/main/java/sciens/cyrodracs/graphql/controller/ExpressionQueryController.java
  cyrodracs_frontend:
    - lib/basic/form_renderer_view.dart
    - lib/app_config_editor/app_config_service.dart
    - lib/app_config_editor/expression_editor_dialog.dart
verified:
  cyrodracs: adca997
  cyrodracs_frontend: b7676af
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
3. They are used in two places: an **entity provider** can restrict its rows
   with a `FILTER` expression
   ({attribute}`filterInjectableRef <EntityProvider>`), and a form element
   can have a **visibility rule** ({cls}`VisibilityRule`) with a
   `BOOLEAN_VALUE` expression. A filter node can also take its value from an
   expression ({attribute}`expressionRef <FilterNode>`).
4. At runtime, a service builds an {cls}`ExpressionContext` with the entity
   being edited (`editor`) and the current form values (`formState`).
   {cls}`ExpressionResolver` looks up the expression, {cls}`InjectableExecutor`
   compiles it once (cached), runs it with a 100 ms time limit and returns
   the result.
5. While you edit the code, the editor sends it to
   `compileCheckExpression`; {cls}`CompileCheckService` compiles it without
   running it and returns errors and autocomplete information.

## The expressions in the current configuration

The camera catalog has three expressions. All are camera-specific; the
mechanism is not.

**{cfg}`producerMountFilter <Expression>`** (type `INJECTABLE_CLASS`, base
class `FILTER`). Used by the entity provider
{cfg}`mountsForCurrentProducer <EntityProvider>`, which feeds the grid
{cfg}`lensMountMappings <DataFormElement>` in the data form
{cfg}`cameraProducer <DataForm>`. The grid should
only show the lens mounts of the producer being edited:

```java
@Override
public void execute() {
    CameraProducer p = (CameraProducer) getInjectionContext().getEditorEntity();
    if (p == null || p.getId() == null) {
        // Brand-new (transient) producer or no editor entity at all:
        // no mappings can possibly reference this producer yet, so the
        // GRID must show zero rows. Use a match-nothing predicate
        // (cameraProducer is a non-null FK so id IS NULL never holds).
        setResult(isNull("cameraProducer.id"));
        return;
    }
    setResult(
        comparison("cameraProducer.id", FilterOperator.EQUALS, p.getId())
    );
}
```

**{cfg}`cameraMountFilter <Expression>`** (type `INJECTABLE_CLASS`, base
class `FILTER`). Used by the entity provider
{cfg}`mountsForCamera <EntityProvider>`, which fills the drop-down
{cfg}`cameraLensMount2CameraProducer <DataFormElement>` in the data form
{cfg}`camera <DataForm>`. Only the mounts
of the camera's selected producer are offered:

```java
@Override
public void execute() {
    Camera c = (Camera) getInjectionContext().getEditorEntity();
    if (c == null || c.getProducer() == null) {
        setResult(null);
        return;
    }
    setResult(
        comparison("cameraProducer.id", FilterOperator.EQUALS, c.getProducer().getId())
    );
}
```

`setResult(null)` means "no extra filter": all rows of the provider are
allowed.

**{cfg}`isCameraProducerSelected <Expression>`** (type
`INJECTABLE_SNIPPET`, base class `BOOLEAN_VALUE`). Used by the visibility
rule {cfg}`mountVisibility <VisibilityRule>` of the same drop-down
{cfg}`cameraLensMount2CameraProducer <DataFormElement>`: the field is only shown once a
producer has been chosen. A snippet is only the statements of `execute()`:

```java
Camera c = (Camera) getInjectionContext().getEditorEntity();
setResult(c != null && c.getProducer() != null);
```

That drop-down also has {attribute}`reloadOnChangeOf <DataFormElement>` =
{cfg}`cameraProducer <DataFormElement>`, so both
expressions run again whenever the user picks another producer.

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
`changedElement`). It sends the GraphQL query `evaluateDataForm`
with the form code, the entity id and the current form values
(`_buildFormState`, keyed by data binding path, for example
{attribute}`producer <Camera>`).

`DataFormQueryController.evaluateDataForm` hands this to
`DataFormEvaluationService.evaluate`. On the first call it evaluates every
element with a visibility rule or an entity provider; after a change, only
the elements that depend on the changed one, directly or indirectly.

### 2. The context: `editor` and `formState`

The service builds the **editor entity**: the entity being edited, as a
Java object. `EditorEntityBuilder.buildFromFormState` creates a new,
unsaved instance of the form's entity class and fills it from the form
values, so it reflects edits the user has not saved yet. For a relation
(such as a camera's {attribute}`producer <Camera>`) the form value is an id, and the related
entity is loaded from the database. If there are no form values but an
entity id, the saved entity is loaded instead.

Both go into an {cls}`ExpressionContext` under the names `editor` and
`formState`. Inside the expression code, they are reached through
`getInjectionContext()`, which returns an {cls}`InjectionContext` with
`getEditorEntity()`, `getFormState()` and `getFormValue(path)`.

### 3. Visibility: `resolveBoolean`

For an element with a visibility rule, the service calls
`ExpressionResolver.resolveBoolean` with the rule's expression code. The
resolver finds the expression in the in-memory configuration
({cls}`AppConfigStore`) and checks that its base class is `BOOLEAN_VALUE`, then
calls `InjectableExecutor.executeBoolean`.

### 4. Compile once, run every time

{cls}`InjectableExecutor` keeps compiled classes in a cache keyed by the
expression's code. On the first use, `getOrCompile` builds the full Java
source with {cls}`InjectableSourceBuilder`: a fixed package, fixed imports
(`sciens.cyrodracs.expression.*`, `sciens.cyrodracs.appconfig.*`,
`sciens.cyrodracs.camera.*`, `java.util.*`, `java.time.*`) and a class
that extends the base class. For `INJECTABLE_CLASS` the body goes into the
class as is; for `INJECTABLE_SNIPPET` it goes inside a generated
`execute()` method. Janino's `SimpleCompiler` compiles the source in
memory.

To run it, the executor creates a new instance, hands it the
{cls}`InjectionContext` (built from the {cls}`ExpressionContext`) and calls
`execute()` on a separate thread. If it takes longer than 100 ms, it is
stopped and the request fails. The code reports its answer with
`setResult(...)`; the executor reads it with `getResult()`. For
{cfg}`isCameraProducerSelected <Expression>` the answer becomes the element's `visible`
flag.

### 5. Filters: `filterInjectableRef`

For an element with an entity provider (a drop-down), the service calls
`EntitySelectService.getOptions` with the same form values. If the provider
has a {attribute}`filterInjectableRef <EntityProvider>`, it builds the same kind of context and calls
`FilterExecutor.executePagedQuery` with it.

`FilterExecutor.materialiseFilter` combines two parts:

- the provider's fixed {attribute}`filter <EntityProvider>`. If one of its
  filter nodes has an {attribute}`expressionRef <FilterNode>`,
  `ExpressionResolver.resolve` computes the value and puts
  it into a copy of the node. (No filter node in the current configuration
  uses this.)
- the {attribute}`filterInjectableRef <EntityProvider>`:
  `ExpressionResolver.resolveFilter` checks that the base class is `FILTER`
  and runs it via `InjectableExecutor.executeFilter`. A
  {cls}`FilterInjectable` builds its
  result with the helpers `comparison`, `and`, `or`, `in`, `isNull` and
  `isNotNull`.

Both are joined with AND (a missing part is simply left out), and then the
query runs as for a list view (see {doc}`list-view`). Each row is rendered
with the element's entity renderer into an option.

### 6. Back in the browser

The answer contains, per element, `visible` and the `options`.
{cls}`FormRendererView` skips hidden elements when it builds the rows, and
rebuilds drop-downs whose options changed with the new list.

### Who passes a context

| Where | Context |
|---|---|
| `DataFormEvaluationService.evaluate` (visibility, drop-down options) | `editor` from form values, `formState` |
| `EntitySelectService.getOptions` with a data form code | `editor` from form values, `formState` |
| `GridDataService.getGridData` (grids inside a form, query `gridData`) | `editor` from form values or the saved entity, `formState` |
| `DataFormPersistenceService` on save | `editor` = the entity being saved, empty `formState` |
| `ViewDataService.getDataPaged` (list views) | **none**: expressions are not used |

When the form is saved, {cls}`DataFormPersistenceService` runs the filter
expression of every drop-down again, with the entity being saved as
`editor`, and rejects the save if the selected value is not in the result.
So a filter is enforced on the server, not only in the drop-down.

The column filter value lists of a grid ({cls}`PickerCandidatesService`,
{cls}`EnumValuesService`) also run the provider's filter expression, with only
`editor` (the saved entity) in the context; see {doc}`column-filters`.

## Step by step: the compile check

### 1. The editor dialog

In the configuration editor, an expression has an {ui}`Edit Source` button.
It opens {cls}`ExpressionEditorDialog`
(`lib/app_config_editor/expression_editor_dialog.dart`), a code editor
that shows the fixed imports above the code. 500 ms after the last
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
reflection, following return types). This `typeContext` is returned even
when the code does not compile, and the dialog uses it for autocomplete
after a variable name and a dot.

### 3. Back in the dialog

The dialog lists the errors. {ui}`Save` is blocked while there are errors;
otherwise the dialog returns the code to the configuration editor, which
saves it like any other field (see {doc}`config-editor`).

## Good to know

- **Changed expression code is not picked up until the backend restarts.**
  Compiled classes are cached by expression code in {cls}`InjectableExecutor`,
  and nothing clears that cache: `invalidateCache` exists but is never
  called. Saving a new body in the configuration editor updates the
  configuration in memory, but an expression that already ran keeps its
  old compiled class.
- **List views ignore expressions.** {cls}`ViewDataService` calls the query
  without a context, so neither
  {attribute}`filterInjectableRef <EntityProvider>` nor a filter node's
  {attribute}`expressionRef <FilterNode>` is applied. The same happens for a
  drop-down's first options request: {cls}`_EntitySelectField` first loads its options with the
  query `entitySelectOptions`, which has no form context and so no filter
  expression; the filtered list arrives with the `evaluateDataForm` answer
  and replaces it.
- **`routeParams` and `sessionData` are always empty.** The
  {cls}`InjectionContext` offers `getRouteParam` and `getSessionValue`, but no
  service puts these into the context.
- **Type-mismatch warnings never appear in the editor.**
  {cls}`CompileCheckService` can warn when the code calls
  `getEditorEntity(SomeClass.class)` with a class that does not match the
  expected entity type, but the frontend never sends `expectedEntityType`.
- **Expressions are trusted code.** The only object handed to them is the
  {cls}`InjectionContext`, but they are compiled with the application's class
  loader and are not sandboxed. Only the 100 ms time limit protects the
  backend.
- **`SPEL` is not implemented**; `ExpressionResolver.resolve` throws for it.
  `STATIC` and `CONTEXT_PATH` work only for filter node values, which use
  `resolve`.
- **Camera-specific imports.** The generated source imports
  `sciens.cyrodracs.camera.*`, so expressions can use the camera entities
  by their simple names. A new application would need its own package in
  that import list ({cls}`InjectableSourceBuilder`, and the matching list in
  {cls}`ExpressionTypeResolver`); see {doc}`../framework-vs-app`.

## Where to look in the code

| What | Where |
|---|---|
| Expression model, types, base classes | {cls}`Expression`, {cls}`ExpressionType`, {cls}`InjectableBaseClass` (`appconfig/`) |
| Look up and dispatch by type / base class | {cls}`ExpressionResolver` (`resolve`, `resolveFilter`, `resolveBoolean`) |
| Compile, cache, run with time limit | {cls}`InjectableExecutor` |
| Generated source (package, imports, class) | {cls}`InjectableSourceBuilder` |
| What the code can see | {cls}`InjectionContext`, {cls}`FilterInjectable`, {cls}`BooleanInjectable` |
| Editor entity from form values | `EditorEntityBuilder.buildFromFormState` |
| Static + expression filter merge | `FilterExecutor.materialiseFilter` |
| Visibility and options of form elements | `DataFormEvaluationService.evaluate`, `EntitySelectService.getOptions` |
| Grids in forms | `GridDataService.getGridData` |
| Compile check and autocomplete data | {cls}`ExpressionQueryController`, {cls}`CompileCheckService`, {cls}`ExpressionTypeResolver` |
| Form side | `cyrodracs_frontend/lib/basic/form_renderer_view.dart` (`_evaluateForm`, `_isElementVisible`) |
| Editor side | `cyrodracs_frontend/lib/app_config_editor/expression_editor_dialog.dart`, `app_config_service.dart` (`compileCheck`) |
