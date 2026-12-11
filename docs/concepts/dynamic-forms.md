---
covers:
  cyrodracs:
    - src/main/java/sciens/cyrodracs/appconfig/Expression.java
    - src/main/java/sciens/cyrodracs/appconfig/ExpressionType.java
    - src/main/java/sciens/cyrodracs/appconfig/InjectableBaseClass.java
    - src/main/java/sciens/cyrodracs/appconfig/VisibilityRule.java
    - src/main/java/sciens/cyrodracs/appconfig/DataFormElement.java
    - src/main/java/sciens/cyrodracs/appconfig/ElementState.java
    - src/main/java/sciens/cyrodracs/expression/ExpressionResolver.java
    - src/main/java/sciens/cyrodracs/expression/InjectableExecutor.java
    - src/main/java/sciens/cyrodracs/expression/InjectableSourceBuilder.java
    - src/main/java/sciens/cyrodracs/expression/IInjectable.java
    - src/main/java/sciens/cyrodracs/expression/BooleanInjectable.java
    - src/main/java/sciens/cyrodracs/expression/FilterInjectable.java
    - src/main/java/sciens/cyrodracs/expression/ScalarValueInjectable.java
    - src/main/java/sciens/cyrodracs/expression/ListValueInjectable.java
    - src/main/java/sciens/cyrodracs/expression/InjectionContext.java
    - src/main/java/sciens/cyrodracs/expression/EditorEntityBuilder.java
    - src/main/java/sciens/cyrodracs/appconfig/service/DataFormEvaluationService.java
    - src/main/java/sciens/cyrodracs/appconfig/service/EntitySelectService.java
    - src/main/java/sciens/cyrodracs/appconfig/service/FilterExecutor.java
    - src/main/java/sciens/cyrodracs/appconfig/service/DataFormPersistenceService.java
    - src/main/java/sciens/cyrodracs/appconfig/service/ViewDataService.java
    - src/main/java/sciens/cyrodracs/graphql/controller/EntityQueryController.java
  cyrodracs_frontend:
    - lib/basic/form_renderer_view.dart
verified:
  cyrodracs: fe6f63b
  cyrodracs_frontend: 47b1f96
---

# 5. Dynamic forms

**In one sentence:** a form element can depend on other fields of the same
form: it names them in {attribute}`reloadOnChangeOf <DataFormElement>`, and
whenever one of them changes, the backend runs small pieces of Java code
stored in the configuration, **expressions** ({cls}`Expression`), to decide
again whether the element is shown and which choices it offers.

## What happens when the user picks a producer

The form {cfg}`camera <DataForm>` has a field for the camera's producer,
{cfg}`cameraProducer <DataFormElement>`, and a field for the lens mount,
{cfg}`cameraLensMount2CameraProducer <DataFormElement>`. The lens mount field
is hidden until a producer is chosen, and then offers only the lens mounts
assigned to that producer.

```{uml} ../diagrams/dynamic-producer-change.puml
:caption: The user picks another producer in the form camera: the lens mount field is cleared, and the backend computes its visibility and its choices again.
:alt: Sequence diagram: the user picks a producer; FormRendererView clears the dependent lens mount field and asks DataFormEvaluationService to evaluate the form; the service finds the dependent element, runs the visibility expression isCameraProducerSelected and, through EntitySelectService and FilterExecutor, the filter expression cameraMountFilter; the answer makes the field visible with the new choices.
```

| # | What happens | Comes from | In the example |
|---|---|---|---|
| 1 | the user picks a producer | the select field {cfg}`cameraProducer <DataFormElement>` | for example {rec}`Pentax <CameraProducer>` |
| 2 | dependent fields are emptied | {attribute}`reloadOnChangeOf <DataFormElement>` of the dependent element | {cfg}`cameraLensMount2CameraProducer <DataFormElement>` lists `cameraProducer`, so its value is cleared |
| 3 | the form asks the backend to evaluate it again | automatic | the form {cfg}`camera <DataForm>`, the changed element `cameraProducer`, and all current form values |
| 4 | the backend finds the elements to update | the {attribute}`reloadOnChangeOf <DataFormElement>` entries, followed in chains | only {cfg}`cameraLensMount2CameraProducer <DataFormElement>` |
| 5 | the camera, as the user has entered it so far | automatic: the **editor entity** | a {cls}`Camera` whose {attribute}`producer <Camera>` is {rec}`Pentax <CameraProducer>`, not saved yet |
| 6–7 | shown or hidden? | the element's **visibility rule** ({cls}`VisibilityRule`) and its expression | {cfg}`mountVisibility <VisibilityRule>` → {cfg}`isCameraProducerSelected <Expression>` returns true |
| 8–12 | which choices? | the element's entity provider and its **filter expression** | {cfg}`mountsForCamera <EntityProvider>` with {cfg}`cameraMountFilter <Expression>`: {attribute}`cameraProducer.id <CameraLensMount2CameraProducer>` `EQUALS` the id of the chosen producer |
| 13 | each choice as text | the element's entity renderer | {cfg}`mountMappingCaption <EntityRenderer>`, template `{{cameraLensMount.name}} ({{cameraLensMount.producer.name}})`, for example {ui}`K-mount (Pentax)` and {ui}`M42 (ZeissIkon)` |
| 14–15 | the form shows the field with the new choices | automatic | the field {ui}`cameraLensMount2CameraProducer` appears |

Only what steps 2, 6–7, 8–12 and 13 use is configured. Finding the dependent
elements, building the editor entity and refreshing the screen come for free.

## The building blocks of a dynamic form

```{config-map}
:focus: DataForm:camera
:depth: 2
:caption: The form camera with the providers, renderers and expressions behind its fields, generated from the real configuration.
:alt: Diagram: form camera with its elements; cameraLensMount2CameraProducer uses provider mountsForCamera with filter expression cameraMountFilter, renderer mountMappingCaption, and the visibility expression isCameraProducerSelected.
```

**Who depends on whom? — `reloadOnChangeOf`.** A form element lists the
**codes of other elements of the same form** it depends on. The lens mount
field lists `cameraProducer`. This list is the only way the form learns
about a dependency: when a listed field changes, the element is emptied and
evaluated again. Dependencies can form a chain: an element that depends on
the lens mount field would be updated too, because the lens mount field was
just emptied.

**Shown or hidden? — the visibility rule.** An element can have a
{attribute}`visibilityRule <DataFormElement>`. The rule names an expression
in {attribute}`expressionRef <VisibilityRule>`; the expression answers true
(show) or false (hide). Without a rule, an element is always shown.

**Which choices? — a filter expression on the provider.** A selection list
gets its choices from an entity provider (see {doc}`showing-data`). Besides
its fixed filter, a provider can name an expression in
{attribute}`filterInjectableRef <EntityProvider>`. That expression builds a
filter from the record being edited; it is combined with the fixed filter by
AND. So the *provider* is dynamic, not the form element.

**What is computed? — the expression.** An expression is a configuration
element like a provider or a form, found under `expressions`. It has a
{attribute}`type <Expression>`, a {attribute}`baseClass <Expression>` and
the code itself in {attribute}`expression <Expression>`.

## Expressions: small Java classes in the configuration

The code of an expression is Java. The backend compiles it while the
application runs, with the in-memory compiler
[Janino](https://janino-compiler.github.io/janino/), and keeps the compiled
class for the next call.

The **type** says how much code you write:

- `INJECTABLE_SNIPPET`: only the statements of the method `execute()`.
- `INJECTABLE_CLASS`: the whole method `execute()` with `@Override`, and any
  helper methods you need.

The **base class** says what the code produces. The code becomes a class that
extends one of four framework classes, all with the method `execute()` of
{cls}`IInjectable`:

| Base class | Extends | The result, set with `setResult(…)` | Used for |
|---|---|---|---|
| `BOOLEAN_VALUE` | {cls}`BooleanInjectable` | true or false | visibility rules |
| `FILTER` | {cls}`FilterInjectable` | a filter; helpers `comparison`, `and`, `or`, `in`, `isNull`, `isNotNull` | a provider's {attribute}`filterInjectableRef <EntityProvider>` |
| `SCALAR_VALUE` | {cls}`ScalarValueInjectable` | one value | a filter condition's value from an expression; not used in the configuration yet |
| `LIST_VALUE` | {cls}`ListValueInjectable` | a list of values | not used in the configuration yet |

The only thing the code receives is the **injection context**
({cls}`InjectionContext`), through `getInjectionContext()`:

- `getEditorEntity()`: the record being edited, as a Java object of the
  form's entity class, built from the *current* form values, including
  values not saved yet. A related record, such as the camera's producer, is
  loaded from the database, so `c.getProducer().getId()` works. It is a copy:
  changing it changes nothing.
- `getFormState()` and `getFormValue("producer")`: the current form values
  as text, by data binding.

The code runs on its own thread and must finish within 100 ms, or the
request fails.
It can use the camera entities by their simple names ({cls}`Camera`,
{cls}`CameraProducer`, …) because the camera package is imported
automatically. That import is camera-specific today; see
{doc}`/dev/framework-vs-app`.

```{known-issue}
A changed expression code is not picked up until the backend restarts: the
compiled class of an expression that has already run stays in use. Restart
the backend after saving new code.
```

## The three expressions of the camera catalog

**{cfg}`isCameraProducerSelected <Expression>`** — type `INJECTABLE_SNIPPET`,
base class `BOOLEAN_VALUE`, description {val}`True when a CameraProducer has
been selected on the Camera`. The visibility rule
{cfg}`mountVisibility <VisibilityRule>` of the lens mount field in the form
{cfg}`camera <DataForm>` uses it:

```java
Camera c = (Camera) getInjectionContext().getEditorEntity();
setResult(c != null && c.getProducer() != null);
```

**{cfg}`cameraMountFilter <Expression>`** — type `INJECTABLE_CLASS`, base
class `FILTER`, description {val}`Restricts CameraLensMount2CameraProducer
to the Camera's selected producer`. The provider
{cfg}`mountsForCamera <EntityProvider>` uses it; that provider fills the lens
mount field of the form {cfg}`camera <DataForm>`:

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

`setResult(null)` means "no extra filter": then all assignments are allowed.
In the form this case does not show, because the field is hidden while no
producer is chosen.

**{cfg}`producerMountFilter <Expression>`** — type `INJECTABLE_CLASS`, base
class `FILTER`, description {val}`Restricts CameraLensMount2CameraProducer to
the currently edited producer`. The provider
{cfg}`mountsForCurrentProducer <EntityProvider>` uses it; that provider fills
the embedded table {cfg}`lensMountMappings <DataFormElement>` in the form
{cfg}`cameraProducer <DataForm>` (see {doc}`related-data`):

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

All three are written for the camera entities; the mechanism is not.

## When is what evaluated?

- **When the form opens**, every element with a visibility rule or an entity
  provider is evaluated once, with the values the form starts with.
- **When a field changes** that another element lists in
  {attribute}`reloadOnChangeOf <DataFormElement>`, only the elements that
  depend on it (directly or through a chain) are emptied and evaluated again.
  Both their visibility and their choices are computed, also for elements
  that end up hidden.
- **When the form is saved**, the backend runs the filter expression of every
  selection list again and rejects a selected value that no longer matches.
  The filter is enforced on the server, not only on the screen.

```{known-issue}
A visibility rule is evaluated again only when its element lists the changed
field in `reloadOnChangeOf`; the form does not find out on its own which
fields a rule reads. Always list those fields in `reloadOnChangeOf`.
```

```{known-issue}
A selection list with a filter expression first shows all records of its
provider, unfiltered, until the form's first evaluation arrives a moment
later and replaces them with the filtered choices.
```

```{known-issue}
The check on save gives the expression the record being saved, but empty
form values: an expression that reads `getFormState()` or `getFormValue(…)`
sees nothing there. Expressions that use `getEditorEntity()`, like the three
above, are checked correctly.
```

## Common misunderstandings

- **"The visibility expression is evaluated in the browser."** It runs in
  the backend. The browser only sends the form values and receives
  "visible" and the choices.
- **"Hiding a field is enough to make it depend on the producer."** The form
  only reacts to changes listed in
  {attribute}`reloadOnChangeOf <DataFormElement>`. The lens mount field
  appears when a producer is picked because it lists `cameraProducer`, not
  because its expression mentions the producer.
- **"`reloadOnChangeOf` names the attribute."** It names the *code of a form
  element*: `cameraProducer`, not the data binding `producer`. Inside the
  expression it is the other way round: `getFormValue` takes the data binding.
- **"The filter expression belongs to the field."** It belongs to the
  provider {cfg}`mountsForCamera <EntityProvider>`. Every selection list
  using that provider in a form is filtered the same way.
- **"Filter expressions also restrict list views."** They only work where a
  record is being edited: in forms, their selection lists and embedded
  tables.

```{known-issue}
A list view whose provider has a filter expression ignores that expression
and shows the rows of the fixed filter only.
```

## Check yourself

<details>
<summary>You edit a camera and switch its producer from Pentax to Fuji. What happens to the lens mount you had chosen, and why?</summary>

It is cleared. The lens mount field lists `cameraProducer` in
`reloadOnChangeOf`, so a change of the producer empties it. Its choices are
then computed again by {cfg}`cameraMountFilter <Expression>` for the new
producer.
</details>

<details>
<summary>You add a field that should be visible only once a release date is entered. You write a BOOLEAN_VALUE expression and set it as visibility rule, but the field never appears while typing. What is missing?</summary>

The field does not list the release date element in `reloadOnChangeOf`, so
the rule is only evaluated when the form opens. Add the element's code
(in the form {cfg}`camera <DataForm>`: `releaseYear`) to `reloadOnChangeOf`.
</details>

<details>
<summary>Could you write the visibility rule of the lens mount field with base class FILTER?</summary>

No. A visibility rule needs an expression with base class `BOOLEAN_VALUE`,
and a provider's `filterInjectableRef` needs `FILTER`. The backend refuses any
other combination.
</details>

## As an administrator

Expressions are written in the config editor: under `expressions`, the
button {ui}`Edit Source` opens a code editor whose {ui}`Check` button compiles
the code without running it. The how-tos walk through each part with the
examples above: a filter expression on a provider in
[Filtered selection lists](../admin/howtos.md#filtered-selection-lists),
`reloadOnChangeOf` in [Dependent fields](../admin/howtos.md#dependent-fields),
a visibility rule ({ui}`Visibility Expression (Boolean)`) in
[Show a field only under a condition](../admin/howtos.md#show-a-field-only-under-a-condition).
`reloadOnChangeOf` cannot be entered in the editor yet; the how-to
[Set a field the editor does not show](../admin/howtos.md#set-a-field-the-editor-does-not-show)
explains the workaround. The embedded table with
{cfg}`producerMountFilter <Expression>` is built in
[step 7 of the tutorial](../admin/tutorial.md#step-7-an-embedded-table-grid).
All expression types and base classes: {doc}`/reference/expression-types`.
Forms in general: {doc}`building-a-form`.

## Under the hood

| Class | Role |
|---|---|
| {cls}`Expression`, {cls}`VisibilityRule`, {cls}`DataFormElement` | the building blocks, in memory |
| {cls}`FormRendererView` (Flutter) | empties dependent fields, asks for evaluation, hides elements |
| {cls}`DataFormEvaluationService` | finds the dependent elements, computes visibility and choices |
| {cls}`EditorEntityBuilder` | builds the editor entity from the form values |
| {cls}`ExpressionResolver` | looks up an expression and checks its base class |
| {cls}`InjectableExecutor`, {cls}`InjectableSourceBuilder` | compiles with Janino, caches, runs with the time limit |
| {cls}`InjectionContext` | what the expression code can see |
| {cls}`EntitySelectService`, {cls}`FilterExecutor` | the choices of a selection list: fixed filter AND filter expression |
| {cls}`DataFormPersistenceService` | checks selected values against the filter on save |

Step by step, from the form to Janino and back, and the compile check in the
editor: {doc}`/dev/workflows/expressions`. The whole form round trip:
{doc}`/dev/workflows/forms`.
