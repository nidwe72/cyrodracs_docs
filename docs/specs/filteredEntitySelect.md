---
area: forms
status: done
topic: "Filtered ENTITY_SELECT via FilterInjectable, reloadOnChangeOf, mandatory, save validation"
status_note: "F1–F9 done (F8 locked field as text, F9 searchable field 2026-12-14; F9 UI test with the lenses); F2.4 form context for every expression filter (bug fix FB10, 2026-12-24)"
---

# Filtered ENTITY_SELECT Specification

## Overview

This specification extends the ENTITY_SELECT DataFormElementType to support **dynamic filtering
via FilterInjectable** — the same mechanism already used by GRID elements (see `gridElement.md`).

**Motivating example:** When editing a Camera, the user selects a CameraProducer. A second
ENTITY_SELECT for lens mount then shows only `CameraLensMount2CameraProducer` entries matching
the selected producer. The options render as e.g. "EF Mount (Canon)".

**Related specifications:**
- `gridElement.md` — GRID element, FilterInjectable, EditorEntityBuilder, ExpressionContext
- `expressions.md` — Expression system, IInjectable, InjectableExecutor
- `dataBinding.md` — EntityProvider, EntityRenderer, data binding model

---

## Implementation Status

| Component | Status |
|---|---|
| Camera entity: new nullable FK `cameraLensMount2CameraProducer` | Done |
| `EntitySelectService` context-aware overload | Done |
| `EntitySelectController` POST endpoint with formState | Done |
| FilterInjectable expression `cameraMountFilter` | Done |
| EntityProvider `mountsForCamera` with filterInjectableRef | Done |
| EntityRenderer for `{{cameraLensMount.name}} ({{cameraLensMount.producer.name}})` | Done |
| DataForm `camera` with all elements | Done |
| `reloadOnChangeOf` mechanism (replaces `reloadOnChange`) | Done |
| Remove deprecated `reloadOnChange` flag | Done |
| Generic reset of dependent ENTITY_SELECTs on reload | Done |
| `mandatory` attribute on DataFormElement | Done |
| Server-side save validation (FilterInjectable re-run) | Done |
| Cascading rename of element codes in `reloadOnChangeOf` | Done |
| Tree build validation for `reloadOnChangeOf` references | Done |
| Seeder test for Camera form configuration | Done |
| End-to-end test (filtered options, save validation, mandatory) | Done |

---

## Task F1 — Camera Entity Extension

### F1.1 New Field on Camera

```java
@Entity
@Table(name = "CAMERA")
public class Camera {
    // ... existing fields: id, name, releaseYear, producer ...

    @ManyToOne
    @JoinColumn(name = "camera_lens_mount_2_camera_producer_id")
    private CameraLensMount2CameraProducer cameraLensMount2CameraProducer;
}
```

- **Nullable:** Yes. Not every camera has an interchangeable lens mount (fixed-lens cameras).
- **Constraint:** When set, `cameraLensMount2CameraProducer.cameraProducer` must equal
  `camera.producer`. Enforced server-side on save (see Task F6).

### F1.2 DataFormEntityType

`DataFormEntityType.CAMERA` already exists. No change needed.

---

## Task F2 — Context-Aware EntitySelectService

### F2.1 Problem

Currently, `EntitySelectService.getOptions(providerCode, rendererCode)` calls the 2-argument
`FilterExecutor.executeQuery(provider, entityClass)` which ignores `filterInjectableRef`.
There is no way to pass formState or editor entity context.

### F2.2 New Overload

```java
public List<EntityOption> getOptions(String providerCode, String rendererCode,
                                     String dataFormCode, Long entityId,
                                     Map<String, String> formState)
```

When the EntityProvider has a `filterInjectableRef` and `dataFormCode` is provided:
1. Resolve the DataForm from AppConfig
2. Build a transient editor entity from formState via `EditorEntityBuilder`
3. Create an `ExpressionContext` with `"editor"` and `"formState"` entries
4. Call the 4-argument `FilterExecutor.executePagedQuery(provider, entityClass, 0, MAX, context)`

This mirrors the pattern already established in `GridDataService.getGridData()`.

The original 2-argument `getOptions(providerCode, rendererCode)` delegates to the new overload
with null context parameters, preserving backward compatibility.

### F2.3 EntitySelectController POST Endpoint

New POST endpoint alongside the existing GET:

```
POST /api/entity-select/options
```

Request body:
```json
{
  "provider": "mountsForCamera",
  "renderer": "mountMappingCaption",
  "dataFormCode": "camera",
  "entityId": 42,
  "formState": {
    "name": "X-T5",
    "producer": "3"
  }
}
```

Response: same `List<EntityOption>` as the existing GET endpoint.

The existing GET endpoint remains for ENTITY_SELECTs without `filterInjectableRef`.

The frontend uses the POST endpoint whenever the EntityProvider referenced by the
ENTITY_SELECT has a `filterInjectableRef`. This applies both to initial form load and
to reloads triggered by dependency changes.

### F2.4 Form context for every expression filter (bug fix FB10, 0.4.0)

Since 0.4.0 the select hands the form context (the editor record built from the form
values, and the form values) to its provider's filter whenever the provider **filters by
expression**: a `filterInjectableRef`, or a `filterExpressionRef` in any filter condition
(`EntitySelectService.candidates`, rule `ConfigIntegrityChecker.usesExpression`, the same
rule that warns about expression filters on list views and that `DataFormPersistenceService`
uses). Before, only a `filterInjectableRef` brought the context: a condition whose value
comes from a context path or a `SCALAR_VALUE` snippet (the demo's `venuesOfOrganiser` with
`organiserIdOfEditor`) saw no editor and the select stayed empty; the demo worked around
it with a filter snippet `formContextOn` that added no condition (removed from the dump).
A provider without expressions behaves as before (no editor record is built). Today the
form's selects get their options from the backend evaluation, so the library needs no
change. Test: the demo's `FilteredEntitySelectEndToEndTest`
(`aScalarValueFilterSeesTheEditorWithoutAnInjectableFilter`: event 8 gets Donau
Software's 2 addresses) and the real `eventForm.venue` in `SliceConfigurationTests`.
photracs has no provider with a filter expression (dev DB and snapshot), so its selects
do not change.

---

## Task F3 — Dependency Mechanism: `reloadOnChangeOf`

### F3.1 Replaces `reloadOnChange`

The existing `reloadOnChange` boolean flag on DataFormElement is **removed**. It is replaced by
a consumer-side declaration: the dependent element declares which sibling element(s) it listens to.

**Rationale:** Every DataFormElement implicitly emits change events (based on its `code`). There
is no need for a flag to enable emitting. The relevant question is always on the consumer side:
"which elements do I depend on?"

### F3.2 New Attribute: `reloadOnChangeOf`

```java
public class DataFormElement implements Coded {
    // ... existing fields ...

    /** List of sibling element codes whose changes trigger a reload of this element. */
    private List<String> reloadOnChangeOf = new ArrayList<>();
}
```

Example — Camera form:
```
"cameraLensMount2CameraProducer" (DataFormElement)
    ├── type: ENTITY_SELECT
    ├── dataBinding: "cameraLensMount2CameraProducer"
    ├── entityProviderRef: "mountsForCamera"
    ├── entityRendererRef: "mountMappingCaption"
    └── reloadOnChangeOf: ["producer"]
```

When the `producer` element changes, the `cameraLensMount2CameraProducer` element:
1. Resets its current value to null
2. Reloads its options via the context-aware POST endpoint with updated formState

### F3.3 AppConfigType Seeder

| code | parent | fieldName | collection | enum | javaType |
|---|---|---|---|---|---|
| `ReloadOnChangeOf` | `DataFormElement` | `reloadOnChangeOf` | true | false | `java.lang.String` |

Replaces the existing `ReloadOnChange` (Boolean) type.

### F3.4 Cascading Dependencies

The signal mechanism naturally supports multi-level cascading. If element A changes:
- Element B (with `reloadOnChangeOf: ["A"]`) resets and reloads
- If B also changes as a result (reset to null), element C (with `reloadOnChangeOf: ["B"]`)
  resets and reloads in turn

No special cascade logic is needed — each element independently reacts to its declared dependencies.

### F3.5 Config Editor UX

In the AppConfig editor, `reloadOnChangeOf` is configured as a multi-select picker showing all
sibling DataFormElement codes within the same DataForm. This prevents typos and provides a clear
overview of available dependencies.

### F3.6 Cascading Rename

When a DataFormElement's `code` is renamed within a DataForm, all `reloadOnChangeOf` entries
referencing the old code in sibling elements are automatically updated to the new code.

**Scope:** Limited to elements within the same DataForm (since `reloadOnChangeOf` only references
siblings).

### F3.7 Tree Build Validation

During `AppConfigTreeBuilder.buildTree()`, all `reloadOnChangeOf` entries are validated:
- Each referenced code must correspond to an existing sibling DataFormElement within the same DataForm
- Broken references are logged as errors (or cause the build to fail)

This serves as a safety net regardless of how the inconsistency was introduced (manual DB edit,
migration, config editor bug).

### F3.8 Migration: Remove `reloadOnChange`

- Remove the `reloadOnChange` boolean field and `reloadOnChangeNodeId` from `DataFormElement`
- Remove the `ReloadOnChange` AppConfigType seeder entry
- Update existing GRID configurations (e.g., on `cameraProducer` form) to use `reloadOnChangeOf`
  on the GRID element instead of `reloadOnChange` on the trigger element
- Update `gridElement.md` sections G1.6.4 (Reload Triggers) to reference `reloadOnChangeOf`

---

## Task F4 — `mandatory` Attribute on DataFormElement

### F4.1 New Attribute

```java
public class DataFormElement implements Coded {
    // ... existing fields ...

    /** When true, the field must have a non-null value on save. Default: false. */
    private boolean mandatory;
}
```

### F4.2 AppConfigType Seeder

| code | parent | fieldName | collection | enum | javaType |
|---|---|---|---|---|---|
| `Mandatory` | `DataFormElement` | `mandatory` | false | false | `java.lang.Boolean` |

### F4.3 Validation Behavior

- `mandatory=true` + value is null → validation error on save
- `mandatory=false` (default) + value is null → allowed, skip further validation
- Value is not null → proceed with FilterInjectable validation (Task F6) regardless of mandatory flag

---

## Task F5 — FilterInjectable for Camera Lens Mount

### F5.1 Expression: `cameraMountFilter`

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

Filters `CameraLensMount2CameraProducer` rows to those matching the camera's selected producer.
When no producer is selected, `setResult(null)` returns an empty result set (no options).

### F5.2 EntityProvider: `mountsForCamera`

```
EntityProvider: code="mountsForCamera"
    entityType: CAMERA_LENS_MOUNT_2_CAMERA_PRODUCER
    filterInjectableRef: "cameraMountFilter"
    sortFields:
        - field: "cameraLensMount.name", direction: ASC
```

### F5.3 EntityRenderer: `mountMappingCaption`

```
EntityRenderer: code="mountMappingCaption"
    entityType: CAMERA_LENS_MOUNT_2_CAMERA_PRODUCER
    template: "{{cameraLensMount.name}} ({{cameraLensMount.producer.name}})"
```

Renders e.g. "EF Mount (Canon)", "X-Mount (Fuji)".

---

## Task F6 — Server-Side Save Validation

### F6.1 Generic FilterInjectable Validation

When saving an entity via a DataForm, for each ENTITY_SELECT element whose EntityProvider has
a `filterInjectableRef`:

1. If the field value is null → skip (allowed unless `mandatory=true`, handled by Task F4)
2. Build the ExpressionContext from the entity being saved
3. Re-execute the FilterInjectable query via FilterExecutor
4. Check that the selected entity's ID is in the result set
5. If not → reject the save with a validation error

**Rationale:** The FilterInjectable already encodes the constraint ("which values are valid for
this context"). Re-running it on save is the most generic approach — no additional constraint
configuration needed.

### F6.2 Error Response

Validation error returns a structured response indicating which field failed and why, e.g.:
```json
{
  "field": "cameraLensMount2CameraProducer",
  "message": "Selected value is not valid for the current context"
}
```

---

## Task F7 — Camera DataForm Configuration

### F7.1 DataForm: `camera`

```
DataForm: code="camera"
    entity: CAMERA
    elements:
        "name" (DataFormElement)
            type: INPUT_STRING
            dataBinding: "name"
        "releaseYear" (DataFormElement)
            type: DATE_PICKER__YEAR_MONTH
            dataBinding: "releaseYear"
        "producer" (DataFormElement)
            type: ENTITY_SELECT
            dataBinding: "producer"
            entityProviderRef: "allCameraProducers"
            entityRendererRef: "producerCaption"
        "cameraLensMount2CameraProducer" (DataFormElement)
            type: ENTITY_SELECT
            dataBinding: "cameraLensMount2CameraProducer"
            entityProviderRef: "mountsForCamera"
            entityRendererRef: "mountMappingCaption"
            reloadOnChangeOf: ["producer"]
```

### F7.2 Behavior Summary

| User Action | System Response |
|---|---|
| Opens new Camera form | name, releaseYear, producer visible; lens mount hidden (no producer) |
| Selects a producer | Lens mount field becomes visible; options load filtered by producer |
| Changes producer | Lens mount resets to null; options reload for new producer |
| Selects lens mount | Value stored; rendered as "EF Mount (Canon)" |
| Saves with lens mount set | Server validates lens mount belongs to selected producer |
| Saves without lens mount | Allowed (field is not mandatory; fixed-lens camera) |

---

## Task F8 — Locked reference field shows its value as text (done)

Planned 2026-12-13 (found in `lenses.md` L12; part of the framework step
"parent–child tables", see `specifications.md`). **Done 2026-12-14
(framework phase F8).** Implementation:

- SDL `EvaluateInput.lockedElements: [String!]`; `ElementState.label`
  (text of the bound record) and `missing` (id given, record gone).
- `DataFormEvaluationService.evaluate(…, lockedElements)`: a select is
  locked when the client lists it (bound to the parent row), when it is
  not editable, or when its editability rule says no. A locked select gets
  `label` via `EntitySelectService.renderOne` (one `find` by id + the
  element's renderer) and **no options**. Its id: the form state's value
  if sent (a bound value), else the stored record's (a non-editable field
  is not in the form state). No value → no label; unknown id →
  `missing`.
- Frontend: `_evaluateForm` sends `lockedElements` (bound and
  non-writable selects); a locked select renders `_lockedSelectText`
  (label, lock, test ID `field.<form>.<element>.value`; "(record N not
  found)" in the error colour when missing), never `_EntitySelectField`,
  so no own option fetch. The unsaved-parent placeholder "(will be
  assigned on save)" is unchanged. The read-only mode of
  `_EntitySelectField` is gone.
- Tests: `LockedSelectEvaluationTest` (label, no options, stored value,
  missing, no value, unlocked unchanged), widget tests in
  `form_field_types_test.dart` (no `EntityOptions` request,
  `lockedElements` sent, missing marked), UI `ParentChildTest` (Minolta
  shown locked as text in the mapping form opened from the GRID). Since playground phase D7d
  `LockedSelectEvaluationTest` runs in the demo app on `employmentForm` as
  opened from `contactForm.staff` (the employer locked; the locked value
  still feeds the workplace's filter).

**Problem.** An ENTITY_SELECT that is locked because its value comes from
the parent (`gridElement.md` G6.5, and later G9) still loads **all** its
options: the frontend calls `fetchEntityOptions` without form context for
every select, locked or not (`form_renderer_view.dart`, `_EntitySelectField`),
the server takes the unfiltered branch of `EntitySelectService`, and the
first form evaluation loads options for every ENTITY_SELECT
(`DataFormEvaluationService`). With 13 producers this is invisible; with
7,789 lens models it is not.

**Behaviour.** A locked reference field is shown as read-only text: the
bound record rendered with the element's `EntityRenderer` (e.g. "Laowa
105 mm f/2 Smooth Trans Focus"). No option list is loaded. The value is
still sent on save (as today for context-bound values), so the backend is
unaware of the change. This is what G6.5 "Option A — visible but locked"
always described. *Superseded in part by F8.1: for the parent link the
server sets the value (`gridElement.md` G9.6).*

**Changes.**
- Backend: render a single referenced record by id with a renderer (one
  record, not the candidate list); the evaluation does not load options
  for locked selects.
- Frontend: a locked ENTITY_SELECT renders the text instead of
  `_EntitySelectField`.
- Tests: the producer → mount-mapping form opened from the producer's
  GRID loads no producer options (backend), shows the producer as text
  (UI test).

### F8.1 Decisions (2026-12-14)

Decided with the user on 2026-12-14 in a three-round discussion (interactive page "Parent–child tables discussion"), after the review `history/review-parent-child-2026-12-13.md`.

- **One rule for every locked reference field** (user, Q2): whatever the
  reason for the lock (`Editable = false`, an `EditabilityRule`, or the
  parent link of G9), the field is shown as read-only text and loads one
  record, no option list. No setting.
- Lock is a matter of the path, not of the form: the same form (e.g. the
  lens form) shows its `model` field locked when opened from the model's
  table and searchable (F9) when opened from the `lenses` list.
- From the review (finding 5): the backend does not know today which
  selects are locked. The evaluation (`DataFormEvaluationService`) gets the
  list of locked elements from the client and returns a rendered label
  instead of options for them. The field's own unfiltered fetch
  (`form_renderer_view.dart`) is skipped for locked selects.
- Null cases to specify in the implementation: unsaved parent (first cut:
  placeholder "(will be assigned on save)"; the label from the pending
  parent's form values follows as an add-on after G9b, user 2026-12-14), no value (empty text), a referenced
  record that no longer exists (marked text, no error).

## Task F9 — Searchable reference field (done)

Planned 2026-12-13 (`lenses.md` L12, D6). Built 2026-12-14: backend F9a (F9.2), frontend F9b (F9.3); the UI test follows with the lenses (F9.3).

**Problem.** An open ENTITY_SELECT loads all candidates unpaged
(`EntitySelectService`, `Integer.MAX_VALUE`) into a plain dropdown
(`DropdownButtonFormField`). Unusable for large tables (7,789 lens models).

**Behaviour: one reference field, no setting.** The field shows all
candidates when there are few, and becomes searchable when there are many:
the user types, the server returns one page of matches ("N more, type to
narrow"). The search uses the renderer's search fields, like the
column-filter picker (`PickerCandidatesService`, frontend
`widgets/filters/entity_ref_filter_input.dart`), which is reused (see F9.1:
widget and typeahead yes, service no). Filtered candidates
(FilterInjectable with form context, `reloadOnChangeOf`, F3) keep working.
There is deliberately no switch "dropdown or search": one element, one
behaviour.

**Open points for the review.** The threshold between "show all" and
"search" (the column-filter picker uses 25); whether the search endpoint
is shared with the column-filter picker or a sibling; keyboard and test
IDs (`testing.md`).

**Tests.** A form in `test-config.sql` with a reference to one of the 503
cameras: typing narrows, paging works, the chosen value is saved;
existing small selects behave as before.

### F9.1 Decisions (2026-12-14)

Decided with the user on 2026-12-14 in a three-round discussion (interactive page "Parent–child tables discussion"), after the review `history/review-parent-child-2026-12-13.md`.

- **Type to narrow, no paging** (user, Q6): the field shows the first
  matches and "N more, type to narrow". The test in "Tests" above changes
  accordingly ("paging works" is dropped).
- **Threshold:** one server-side constant, about 50 candidates; the
  evaluation returns either the options or a "searchable" flag. No
  administrator setting. Consequence: the 129 lens mounts become a
  searchable field too.
- From the review (findings 6, 7): `PickerCandidatesService` is not
  reusable as is: it returns the distinct values of a column of a list's
  rows, and reads the stored record instead of the unsaved form values
  (which would break F3 `reloadOnChangeOf`). A sibling endpoint searches
  the provider's candidates with the form context; the frontend reuses the
  typeahead and overlay of `entity_ref_filter_input.dart` (whose 25 is a
  page size, not a threshold), adding the total count and test IDs.
- Depends on F8 (label of one record by id). Save validation is unchanged
  (the chosen id is checked with one query, F6).
- **Test target** (user, 2026-12-14, framework round 16 X5 and round 18
  Y2): no app form has a camera select, so F9 is tested on an unbound test
  form in `test-config.sql` with a select over all cameras (500+). No save
  test in F9 (the form cannot save; saving is unchanged). Built in two
  phases: F9a backend, F9b frontend and UI test.

### F9.2 Implementation, backend (F9a, 2026-12-14)

- `EntitySelectService.SEARCH_THRESHOLD = 50`. `candidates(provider, renderer, form, entityId, formState, term, limit)` returns `EntitySelectCandidates {items, totalCount}`: one page from `FilterExecutor.executePagedQuery` with the search as user filter (`searchFilter`: `LIKE` contains, any case, OR over the renderer's search fields, `%`/`_` literal, term trimmed). `getOptions` is the same call without term and limit; a form without entity gets no editor record.
- Evaluation (`DataFormEvaluationService`): a select with provider and renderer asks for the first 50; with more matches it gets `searchable = true`, `totalCount` and the current value's text in `label` (`renderOne`, as F8), no `options`.
- Query `entitySelectCandidates(input: {dataFormCode, elementCode, entityId, formState, term, size})`: provider and renderer come from the element, not the browser; `size` at most 50; the form values give a filter expression its context (F3).
- Checker hint `SEARCH_WITHOUT_SEARCH_FIELDS`: a select whose provider's table has more than 50 rows (upper bound) and whose renderer has no search fields.
- Test form `e2eSearch` (no entity) in `test-config.sql`: `e2eAnyCamera` over all cameras with renderer `e2eCameraCaption` (search field `name`), `e2eAnyProducer` over the 13 camera producers (was `e2eAnyMount` over the lens mounts until the lens data made them 129, lens phase L2). `SearchableSelectTest` (6): searchable vs. plain list, narrowing and count, size cap, form context on the camera form's mount select, GraphQL, the hint. Since playground phase D7d `SearchableSelectTest` runs in the demo app on its test form `tSearch` (`tAnyCountry` over the 249 countries with `countryCaption`, searching name and code; `tCountryBare` with the bare renderer `tBareCountryCaption`, which carries the hint from the start and loses it when switched to `countryCaption`; `tAnyTag`, a plain list of 6) and on `employmentForm.workplace` for the form context.
- The real configuration has no select above 50 candidates yet (13 producers, 4 mounts): nothing changes on screen until the lenses.

### F9.3 Implementation, frontend (F9b, 2026-12-14)

- `EntityRefFilterInput` (`widgets/filters/entity_ref_filter_input.dart`, the column-filter picker) also serves as a form field: `fetchPage` (its own query instead of `entityRefPickerCandidates`), `decoration` (label, full width, overlay as wide as the field) and `testIdPrefix`. Lists end with "N more, type to narrow" when more match than are shown (column filters too). Test IDs `field.<form>.<element>.search`, `.option`, `.more`.
- `ElementState.searchable`/`totalCount`; `AppConfigService.fetchEntitySelectCandidates` (sends the form values). `_EntitySelectField` shows the search field when the evaluation says `searchable`, with `label` as the current text; small selects keep their dropdown.
- Test: `test/widgets/searchable_select_test.dart` (2).
- **UI test moved to the lenses** (user, framework round 21, f9ui = A): the entity-less test form `e2eSearch` cannot be opened in the app (views list records; a form opens for a record of a list), and no entity refers to a camera, so no test form with an entity can hold the camera select. The first real searchable field gets the UI test in `lenses.md` L14 P4, together with a searching `Field.choose` in the testkit.


**Settled in lens phase L4b (2026-12-14), found in L2:** in the web build
with **semantics switched on** (the E2E build of the UI tests, and so also
for a screen reader), a click on a candidate of the searchable field
selects it, but the field gets the focus back right away and opens its
list again; a following click can then land on another candidate. The
cause is the semantics layer: Flutter turns the click on the semantics
node into a tap action and the browser focuses the text field again. A
**mouse user without semantics is not affected**: in a build without E2E,
the same mouse click at the same place selects the model, the list stays
closed, and a click into the next field keeps the value (checked with
screenshots on the `lensForm` model select, 7,789 models). Choosing with
the keyboard (arrow keys, Enter) works in both builds; the testkit chooses
that way (`Field.choose`), and the field's UI test is `LensListTest`
(photracs_tests_ui). Left open: the behaviour with a screen reader, as a
later accessibility topic.

## Future Improvements

### Visibility Mechanism

Currently, the lens mount ENTITY_SELECT should be hidden when no producer is selected.
A client-side boolean expression/injectable mechanism is needed to control element visibility
dynamically based on form state. This is not yet specified and will be addressed in a separate
specification.

**Interim behavior:** The lens mount field is always visible but shows an empty dropdown when
no producer is selected.

### Stacked Editor for Inline Creation

When the filtered options list is empty (no lens mount mappings exist for the selected producer),
the user currently has no options to pick from. A future enhancement could allow creating a
`CameraLensMount2CameraProducer` entry directly from within the Camera editor via a stacked
editor — similar to the GRID's AddAction pattern but triggered from an ENTITY_SELECT's empty state.
