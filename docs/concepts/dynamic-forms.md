---
examples: demo          # {cfg} names come from the demo's configuration
covers:
  cyrodracs:
    - framework/src/main/java/sciens/cyrodracs/appconfig/Expression.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/ExpressionType.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/InjectableBaseClass.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/VisibilityRule.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/DataFormElement.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/ElementState.java
    - framework/src/main/java/sciens/cyrodracs/expression/ExpressionResolver.java
    - framework/src/main/java/sciens/cyrodracs/expression/InjectableExecutor.java
    - framework/src/main/java/sciens/cyrodracs/expression/InjectableSourceBuilder.java
    - framework/src/main/java/sciens/cyrodracs/expression/IInjectable.java
    - framework/src/main/java/sciens/cyrodracs/expression/BooleanInjectable.java
    - framework/src/main/java/sciens/cyrodracs/expression/FilterInjectable.java
    - framework/src/main/java/sciens/cyrodracs/expression/ScalarValueInjectable.java
    - framework/src/main/java/sciens/cyrodracs/expression/ListValueInjectable.java
    - framework/src/main/java/sciens/cyrodracs/expression/InjectionContext.java
    - framework/src/main/java/sciens/cyrodracs/expression/EditorEntityBuilder.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/DataFormEvaluationService.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/EntitySelectService.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/FilterExecutor.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/DataFormPersistenceService.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/ViewDataService.java
    - framework/src/main/java/sciens/cyrodracs/graphql/controller/EntityQueryController.java
  cyrodracs_frontend:
    - lib/basic/form_renderer_view.dart
  cyrodracs_demo:
    - db/demo.sql
    - src/main/java/demo/model/Employment.java
    - src/main/java/demo/model/Contact.java
verified:
  cyrodracs: 312ac99
  cyrodracs_frontend: a6e9412
  cyrodracs_demo: 2c3be25
---

# 5. Dynamic forms

**In one sentence:** a form element can depend on other fields of the same
form: it names them in {attribute}`reloadOnChangeOf <DataFormElement>`, and
whenever one of them changes, the backend runs small pieces of Java code
stored in the configuration, **expressions** ({cls}`Expression`), to decide
again whether the element is shown and which choices it offers (and, if it
has an editability rule, whether it may be changed).

## What happens when the user picks an employer

The demo's form {cfg}`employmentForm <DataForm>` has a field for the
employer, {cfg}`employer <DataFormElement>`, and a field for the workplace,
{cfg}`workplace <DataFormElement>`. The workplace field is hidden until an
employer is chosen, and then offers only that employer's addresses.
(Try it: {ui}`Contacts` › {ui}`Employments`, then {ui}`+`.)

```{uml} ../diagrams/dynamic-employer-change.puml
:caption: The user picks another employer in the form employmentForm: the workplace field is cleared, and the backend computes its visibility and its choices again.
:alt: Sequence diagram: the user picks an employer; FormRendererView clears the dependent workplace field and asks DataFormEvaluationService to evaluate the form; the service finds the dependent elements, runs the visibility expression employerSelected and, through EntitySelectService and FilterExecutor, the filter expression addressesOfEmployerFilter; the answer makes the field visible with the new choices.
```

| # | What happens | Comes from | In the example |
|---|---|---|---|
| 1 | the user picks an employer | the select field {cfg}`employer <DataFormElement>` | for example {rec}`Nordlicht Media AG <Contact>` |
| 2 | dependent fields are emptied | {attribute}`reloadOnChangeOf <DataFormElement>` of the dependent element | {cfg}`workplace <DataFormElement>` lists `employer`, so its value is cleared (so is the start month `from`, which lists `employer` too) |
| 3 | the form asks the backend to evaluate it again | automatic | the form {cfg}`employmentForm <DataForm>`, the changed element `employer`, and all current form values |
| 4 | the backend finds the elements to update | the {attribute}`reloadOnChangeOf <DataFormElement>` entries, followed in chains | {cfg}`workplace <DataFormElement>`, and the other two elements that list `employer`: `employerWebsite` and `from` |
| 5 | the employment, as the user has entered it so far | automatic: the **editor entity** | an {cls}`Employment` whose {attribute}`employer <Employment>` is {rec}`Nordlicht Media AG <Contact>`, not saved yet |
| 6–7 | shown or hidden? | the element's **visibility rule** ({cls}`VisibilityRule`) and its expression | {cfg}`workplace_visibility <VisibilityRule>` → {cfg}`employerSelected <Expression>` returns true |
| 8–12 | which choices? | the element's entity provider and its **filter expression** | {cfg}`addressesOfEmployer <EntityProvider>` with {cfg}`addressesOfEmployerFilter <Expression>`: {attribute}`contact.id <Address>` `EQUALS` the id of the chosen employer |
| 13 | each choice as text | the element's entity renderer | {cfg}`addressCaption <EntityRenderer>`, template `{{street}}, {{postalCode}} {{city}}{{#country}} ({{country.code}}){{/country}}{{^country}} (no country){{/country}}`, for example {ui}`Friedrichstraße 100, 10117 Berlin (DE)` and {ui}`Speicherstadt 3, 20457 Hamburg (DE)` |
| 14–15 | the form shows the field with the new choices | automatic | the field {ui}`workplace` appears; the read-only field {ui}`employerWebsite` shows the new employer's website |

Only what steps 2, 6–7, 8–12 and 13 use is configured. Finding the dependent
elements, building the editor entity and refreshing the screen come for free.

## The building blocks of a dynamic form

```{config-map}
:focus: DataForm:employmentForm
:depth: 2
:caption: The demo's form employmentForm with the providers, renderers and expressions behind its fields, generated from the real configuration.
:alt: Diagram: form employmentForm with its elements; workplace uses provider addressesOfEmployer with filter expression addressesOfEmployerFilter, renderer addressCaption, and the visibility expression employerSelected; employee and employer use the providers persons and organisations with renderer contactName.
```

**Who depends on whom? — `reloadOnChangeOf`.** A form element lists the
**codes of other elements of the same form** it depends on. The workplace
field lists `employer`. This list is the only way the form learns
about a dependency: when a listed field changes, the element is emptied and
evaluated again (a read-only element keeps its old value until the new one
arrives, so it never shows empty in between). Dependencies can form a chain: an element that depends on
the workplace field would be updated too, because the workplace field was
just emptied.

**Shown or hidden? — the visibility rule.** An element can have a
{attribute}`visibilityRule <DataFormElement>`. The rule names an expression
in {attribute}`expressionRef <VisibilityRule>`; the expression answers true
(show) or false (hide). Without a rule, an element is always shown. In the contact form
{cfg}`contactForm <DataForm>`, the person fields (such as
{cfg}`lastName <DataFormElement>`) have rules with
{cfg}`isPerson <Expression>`, the organisation fields with
{cfg}`isOrganisation <Expression>`; all of them list `kind` in
{attribute}`reloadOnChangeOf <DataFormElement>`, so switching the kind
between person and organisation swaps the fields at once. When
the form is saved, the backend runs the rule again on the record as it
would be saved: a field that is hidden then does not apply to the record,
so it is saved **empty** and is not mandatory (the mandatory
{cfg}`lastName <DataFormElement>` of an organisation, for example). If the rule fails or gives
no answer, the save is refused ("Could not be checked") rather than
emptying a stored value.

**Changeable or locked? — the editability rule.** Instead of its fixed
{attribute}`editable <DataFormElement>` value, an element can have an
{attribute}`editabilityRule <DataFormElement>`: an expression with base
class `BOOLEAN_VALUE`, like a visibility rule, that answers true (the user
may change the field) or false (the field shows a lock). It decides per
record; until its answer arrives, the field is locked. In the demo, the
field {cfg}`rating <DataFormElement>` of the form
{cfg}`registrationForm <DataForm>` has the rule
{cfg}`rating_editability <EditabilityRule>` with
{cfg}`eventIsOver <Expression>`: a registration can be rated only once its
event is over.

**Is the value fine? — the validity rule.** A third `BOOLEAN_VALUE` rule,
{attribute}`validityRule <DataFormElement>`, answers whether the field's
value is fine. It is not part of the evaluation above: the form sends the
whole record to a separate check when a changed field is left, when a
value is picked (a year stepped with the arrows: 300 ms after the last
click), when a stored record opens, and before saving; a false
answer puts the expression's message under the field and blocks the save
(see [Check a field's value](../admin/howtos.md#check-a-fields-value)).
The message is the expression's own if it has one:
{cfg}`foundedYearValid <Expression>` (an `INJECTABLE_CLASS` on the
organisation's founding year) says
{ui}`The founding year must lie between 1000 and …`, while the snippet
{cfg}`closedYearValid <Expression>` has no message of its own, so the
field shows the standard {ui}`Invalid value`.

**A value that follows a selection.** An element that is not editable and
whose data binding leads through a relation, such as
{attribute}`employer.website <Employment>` of the field
{cfg}`employerWebsite <DataFormElement>`, is evaluated like the others: when
it lists the employer field in
{attribute}`reloadOnChangeOf <DataFormElement>`, the backend reads the value
from the newly chosen employer and the field shows it at once. While the answer is on its way, the field keeps its old value;
an older answer that arrives late never overwrites a newer one.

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
class for the next call; changed code is compiled again on its next use.

The **type** says how much code you write:

- `INJECTABLE_SNIPPET`: only the statements of the method `execute()`.
- `INJECTABLE_CLASS`: the whole method `execute()` with `@Override`, and any
  helper methods you need.

The **base class** says what the code produces. The code becomes a class that
extends one of four framework classes, all with the method `execute()` of
{cls}`IInjectable`:

| Base class | Extends | The result, set with `setResult(…)` | Used for |
|---|---|---|---|
| `BOOLEAN_VALUE` | {cls}`BooleanInjectable` | true or false | visibility rules, editability rules, validity rules |
| `FILTER` | {cls}`FilterInjectable` | a filter; helpers `comparison`, `and`, `or`, `in`, `isNull`, `isNotNull` | a provider's {attribute}`filterInjectableRef <EntityProvider>` |
| `SCALAR_VALUE` | {cls}`ScalarValueInjectable` | one value | a filter condition's value from an expression; not used in the demo's configuration (it takes such a value from a `CONTEXT_PATH` expression, see below) |
| `LIST_VALUE` | {cls}`ListValueInjectable` | a list of values | not used in the demo's configuration |

The only thing the code receives is the **injection context**
({cls}`InjectionContext`), through `getInjectionContext()`:

- `getEditorEntity()`: the record being edited, as a Java object of the
  form's entity class, built from the *current* form values, including
  values not saved yet. A related record, such as the employment's employer, is
  loaded from the database, so `e.getEmployer().getId()` works. It is a copy:
  changing it changes nothing.
- `getFormState()` and `getFormValue("employer")`: the current form values
  as text, by data binding.
- `getGridRowCount()`: only in the visibility rule of a table (GRID): how
  many rows the table holds for the saved record (0 for a new one), so a
  table can stay visible while it has rows; `null` everywhere else. The
  demo's contact form uses it: its tables of jobs, staff, members and event
  series ({cfg}`showJobs <Expression>`, {cfg}`showStaff <Expression>`,
  {cfg}`showMembers <Expression>`, {cfg}`showSeries <Expression>`) show for
  the matching kind, and for any contact that still has rows there, so
  switching the kind hides no data. The
  save uses the same count: a table hidden when the record is saved drops
  the rows added there but not saved yet.

The code runs on one of
{codeval}`4 <cyrodracs/framework/src/main/java/sciens/cyrodracs/expression/InjectableExecutor.java POOL_SIZE>`
threads kept for expressions and must finish within
{codeval}`100 <cyrodracs/framework/src/main/java/sciens/cyrodracs/expression/InjectableExecutor.java TIMEOUT_MS>`
ms, or the request fails with a message naming the expression. An
expression only answers a question: it must not change data, and the
backend runs it only in a read-only transaction, so a change it makes is
never saved. Expressions are trusted code written by the administrator;
they are not sandboxed. An endless loop keeps its thread busy until the
next restart; once all threads are busy, every expression fails at once
with {ui}`All expression threads are busy …`.
It can use the application's entities by their simple names (in the demo
{cls}`Contact`, {cls}`Employment`, …, and enums such as {cls}`ContactKind`
and {cls}`PriceKind`) because the application's model package (the
setting `cyrodracs.app.model-package`) is imported automatically; the
expression editor shows the import lines above the code.

## Two expressions of the demo

The demo's configuration has 32 expressions; these two drive the workplace
field of {cfg}`employmentForm <DataForm>`.

**{cfg}`employerSelected <Expression>`** — type `INJECTABLE_SNIPPET`,
base class `BOOLEAN_VALUE`, description {val}`employmentForm.workplace: shown
once an employer is chosen`. The visibility rule
{cfg}`workplace_visibility <VisibilityRule>` of the workplace field uses it:

```java
Employment e = (Employment) getInjectionContext().getEditorEntity();
setResult(e != null && e.getEmployer() != null);
```

**{cfg}`addressesOfEmployerFilter <Expression>`** — type `INJECTABLE_CLASS`,
base class `FILTER`. The provider
{cfg}`addressesOfEmployer <EntityProvider>` uses it; that provider fills the
workplace field:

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

Without an employer the filter asks for addresses without a contact, and
there are none: no choices. (`setResult(null)` would mean "no extra filter"
and allow every address.) In the form this case does not show, because the
field is hidden while no employer is chosen.

The embedded table of addresses in the form {cfg}`contactForm <DataForm>`
needs no expression: its rows are the contact's own, which its parent
reference says (see {doc}`related-data`).

**A filter value from an expression.** A filter condition of a provider
can also take its value from an expression instead of a typed-in value.
The provider {cfg}`venuesOfOrganiser <EntityProvider>` of the venue field
in {cfg}`eventForm <DataForm>` has the condition
{cfg}`ofOrganiser <FilterNode>`: {attribute}`contact.id <Address>` `EQUALS`
the value of {cfg}`organiserIdOfEditor <Expression>`, an expression of type
`CONTEXT_PATH` with the path `editor.series.organiser.id`: the id of the
organiser of the event's series. So a venue can only be one of the
organiser's addresses.

```{known-issue}
A selection list hands the form being edited to its provider's filter only
when the provider also has a
{attribute}`filterInjectableRef <EntityProvider>`. With only a condition
whose value comes from an expression, that expression sees no form and the
list stays empty. The demo works around it:
{cfg}`venuesOfOrganiser <EntityProvider>` also names the filter expression
{cfg}`formContextOn <Expression>`, a `FILTER` snippet `setResult(null);`
that adds no condition.
```

The expressions are written for the demo's entities; the mechanism is not.

## When is what evaluated?

- **When the form opens**, every element with a visibility rule, an
  editability rule or an entity provider, and every read-only field that
  shows a value of a related record, is evaluated once, with the values the
  form starts with. A selection list waits for this answer before it shows
  its choices.
- **When a field changes** that another element lists in
  {attribute}`reloadOnChangeOf <DataFormElement>`, only the elements that
  depend on it (directly or through a chain) are emptied (editable ones
  only) and evaluated again. Their visibility, editability and choices are
  computed, also for elements that end up hidden.
- **When a row of a table is deleted**, the table itself (and what depends
  on it) is evaluated again, so a table shown only while it has rows
  disappears with its last row.
- **While the user types** in a searchable selection list (one with more
  than 50 candidates, see {doc}`related-data`), each search runs the
  provider's filter expression again with the current form values.
- **When the form is saved**, the backend first checks, in a separate
  read-only step, every selection list whose provider uses a filter
  expression: the expression runs again with the values being saved, and a
  selected record it no longer allows rejects the whole save. Rows added in
  an embedded table and not saved yet are checked the same way. Editability
  rules run again too, against the stored record (for a new record: against
  the record as the typed values make it, as the form did); a value for a
  field the rule locks is dropped. Only then is the record written, without running
  any expression. The filter is enforced on the server, not only on the
  screen.

```{note}
A visibility rule is evaluated again only when its element lists the changed
field in `reloadOnChangeOf`; the form does not find out on its own which
fields a rule reads. This is by design: list those fields in
`reloadOnChangeOf`.
```

## Common misunderstandings

- **"The visibility expression is evaluated in the browser."** It runs in
  the backend. The browser only sends the form values and receives
  "visible" and the choices.
- **"Hiding a field is enough to make it depend on the employer."** The form
  only reacts to changes listed in
  {attribute}`reloadOnChangeOf <DataFormElement>`. The workplace field
  appears when an employer is picked because it lists `employer`, not
  because its expression mentions the employer.
- **"`reloadOnChangeOf` names the attribute."** It names the *code of a form
  element*: in {cfg}`employmentForm <DataForm>` the start month is the
  element `from` with the data binding `fromMonth`, and a field that
  depends on it lists `from`. Inside the
  expression it is the other way round: `getFormValue` takes the data binding.
- **"The filter expression belongs to the field."** It belongs to the
  provider {cfg}`addressesOfEmployer <EntityProvider>`. Every selection list
  using that provider in a form is filtered the same way.
- **"Filter expressions also restrict list views."** They only work where a
  record is being edited: in forms, their selection lists and embedded
  tables.

```{note}
A list view whose provider has a filter expression ignores that expression
and shows the rows of the fixed conditions only. The config editor offers
only providers without filter expressions for list views, and the
{ui}`Config issues` tab of the {ui}`Admin` tab lists a list view that uses
one.
```

## Check yourself

<details>
<summary>You edit an employment and switch its employer from Donau Software GmbH to Nordlicht Media AG. What happens to the workplace you had chosen, and why?</summary>

It is cleared. The workplace field lists `employer` in
`reloadOnChangeOf`, so a change of the employer empties it. Its choices are
then computed again by {cfg}`addressesOfEmployerFilter <Expression>` for
the new employer: the Nordlicht addresses in Berlin and Hamburg.
</details>

<details>
<summary>You add a field that should be visible only once an end month is entered. You write a BOOLEAN_VALUE expression and set it as visibility rule, but the field never appears while typing. What is missing?</summary>

The field does not list the end month element in `reloadOnChangeOf`, so
the rule is only evaluated when the form opens. Add the element's code
(in the form {cfg}`employmentForm <DataForm>`: `to`) to `reloadOnChangeOf`.
</details>

<details>
<summary>Could you write the visibility rule of the workplace field with base class FILTER?</summary>

No. A visibility rule (like an editability rule) needs an expression with
base class `BOOLEAN_VALUE`, and a provider's `filterInjectableRef` needs
`FILTER`. The backend refuses any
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
[Show a field only under a condition](../admin/howtos.md#show-a-field-only-under-a-condition),
an editability rule ({ui}`Editability Expression (Boolean)`) in
[Editable and locked fields](../admin/howtos.md#editable-and-locked-fields).
`reloadOnChangeOf` cannot be entered in the editor yet; the how-to
[Set a field the editor does not show](../admin/howtos.md#set-a-field-the-editor-does-not-show)
explains the workaround. The embedded table, which needs no expression,
is built in
[step 7 of the tutorial](../admin/tutorial.md#step-7-an-embedded-table-grid).
All expression types and base classes: {doc}`/reference/expression-types`.
Forms in general: {doc}`building-a-form`.

## Under the hood

| Class | Role |
|---|---|
| {cls}`Expression`, {cls}`VisibilityRule`, {cls}`EditabilityRule`, {cls}`DataFormElement` | the building blocks, in memory |
| {cls}`FormRendererView` (Flutter) | empties editable dependent fields, asks for evaluation (numbered, a late older answer never overwrites a newer one), hides and locks elements |
| {cls}`DataFormEvaluationService` | finds the dependent elements, computes visibility, editability, choices and values of related records |
| {cls}`EditorEntityBuilder` | builds the editor entity from the form values |
| {cls}`ExpressionResolver` | looks up an expression and checks its base class |
| {cls}`InjectableExecutor`, {cls}`InjectableSourceBuilder` | compiles with Janino, caches, runs read-only on its threads with the time limit |
| {cls}`InjectionContext` | what the expression code can see |
| {cls}`EntitySelectService`, {cls}`FilterExecutor` | the choices of a selection list: fixed filter AND filter expression |
| {cls}`DataFormSaveService`, {cls}`DataFormPersistenceService` | before a save: checks selected values against the filter and applies editability rules, read-only; then saves |

Step by step, from the form to Janino and back, and the compile check in the
editor: {doc}`/dev/workflows/expressions`. The whole form round trip:
{doc}`/dev/workflows/forms`.
