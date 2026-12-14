# Review: framework step "parent–child tables" (F8, F9, G9, V5), 2026-12-13

Read-only, adversarial review against the code. The specs, code and DBs were not changed.
Line numbers are from the current working tree.

## Findings (most severe first)

**1. Blocker (G9): the frontend has no parent link without a context binding.** The `+` button fills the parent only from `AddAction.contextBindings` with `source == 'ENTITY'` (`form_renderer_view.dart:604-609`; edit does the same at 624-628). A pending child is collected only if the frame has a binding: `_popEditor` takes the *first* binding as the parent target, and if there is none the child is **silently dropped** (`app_view.dart:786-806`). The backend injects the parent id by `PendingChild.contextBindingTarget` (`DataFormPersistenceService.java:66-69`, `checkRecord` 140-174). G9 needs:
- `parentReference` in the frontend model and tree parsing (`app_view.dart:46-73`, `models/data_form_element.dart`, `app_config_node.dart:241`);
- a separate field on `EditorFrame` for the parent target (`models/editor_stack.dart`), so that "other" bindings are never taken as the parent;
- `PendingChild.contextBindingTarget` filled from it.

Better: the backend resolves the target itself from the GRID's `parentReference` (send `sourceElementCode`) and does not trust the client.

**2. Blocker (G9): the parent value is saved only through a writable element.** `_writableValues` and `_buildFormState` send only `isWritable` elements (`form_renderer_view.dart:97-100, 155-163`; `data_form_element.dart:116-120`). A saved parent's child is saved directly, so it needs an element whose `bindingPath == parentReference` with `Editable = true`. If an administrator marks that field `Editable = false` ("it is locked anyway"), the link is lost. Context-binding targets are element **codes** (G6.4), while `parentReference` is an entity **path**, so a lookup is needed: "the element bound to `parentReference`". Add to G9.3 that the AddAction form must have a writable element bound to `parentReference`, else error.

**3. Important (G9): six services resolve a GRID's rows through `element.getEntityProviderRef()` and throw without one.** They are `GridDataService` (75-81, and delete 153-159), `PendingDotPathResolverService:156`, `EnumValuesService:252-259`, `ColumnFilterMetadataService:214-221`, `PickerCandidatesService:583-590` and `ConfigIntegrityChecker:160` (column key check). The GRID section of G9.4 lists only some of them. Suggestion: one helper, `resolveGridSurface(form, element)`. It returns the entity type, the parent condition AND the provider filter, and the sort. Every one of the six uses it, so the row count, the baseline (`countMatching`), the column-filter pickers (CF3.4.1/CF3.4.3 base, `PickerCandidatesService:191-195`), the enum restrict-by-visible-rows and delete stay consistent. Without it, the pickers in the GRID would offer values from every parent's rows.

**4. Important (G9): context binding has no working job left.** Only `ENTITY` is implemented. `ENTITY.fieldPath` is marked "Future" (`form_renderer_view.dart:609`). G9 forbids `ENTITY` → parentReference, so "pre-filling other fields" cannot be configured today. Either implement `ENTITY.fieldPath` in G9, or state that context binding is dormant. In both cases, stop proposing bare `ENTITY` in the admin editor (`app_config_detail_panel.dart:1203-1230`). Otherwise the "one job" table describes a block nobody can use.

**5. Important (F8): the backend does not know which selects are locked.** Context locking exists only in the frontend. Evaluation loads options for every select that has a provider (`DataFormEvaluationService.java:58, 110-115`). The locked select ignores those options and fetches the **unfiltered** list again (`form_renderer_view.dart:401-412` and `432-443` → `_fetchOptions` 1605). It is loaded twice today. Suggestion:
- the evaluation request gets `lockedElements`;
- for these, and for selects that are not editable (`Editable = false`, or the rule says no: computed just before the options, lines 99-107), the evaluation returns a **label** for the current id instead of options;
- the frontend shows text.

This covers both kinds of locking, so there is one "read-only select" behaviour. Null cases:
- unsaved parent: keep "(will be assigned on save)" (386-397);
- no value: "(none)";
- an id whose record is missing: a visible marker, not an empty field.

F8 should state these.

**6. Important (F9): `PickerCandidatesService` cannot be reused as it is.** Its candidates are values of a column's **rows**: the projection or an inner DISTINCT over the surface entity (CF3.4.1/3.4.3, javadoc 44-62), with scope view or grid, and a required `columnKey` (128-159). A form select's candidates are the **provider's rows**. The editor is also wrong for F3: the picker loads the *stored* record (`buildExpressionContext`, ~440-447), while selects use the unsaved form state (`EntitySelectService.java:82-86`). Reusable parts: the typeahead predicate (`buildTypeaheadPredicate`), sort by renderer, paging, rendering, `PickerCandidatesPagedResult`, and the overlay widget `EntityRefFilterInput` (debounce, keyboard). Use a **sibling** endpoint: `entitySelectCandidates(dataFormCode, elementCode, entityId, formState, term, page, size)` built on `filterExecutor.executePagedQuery(provider, …, context)`.

**7. Important (F9): wrong file named, and inconsistent text.** `widgets/filters/picker_button.dart` is the date-filter button. The entity picker is `widgets/filters/entity_ref_filter_input.dart`. "25" is its page size (line 214), not a threshold. It fetches `totalCount` but never shows it, and has no paging. Its overlay has no test IDs. The spec says both "type to narrow" and the test "paging works": pick one.

**8. Important (G9 migration): dropping the provider changes the sort.** `mountsForCurrentProducer` sorts by `cameraLensMount.name` (rows #132-134). "Sort by id" would reorder rows. Keep a plain provider with that sort, or let the default sort follow the first column's shown text (`FilterExecutor.sortByShownText`). The rows exist in **three** DBs: dev, test, and `photracs_tests_ui/snapshot/photracs.db` (5 matching rows, checked). Side finding: the dev DB has `Editable = true` (#333) under the GRID; the test DB does not (drift).

**9. Important (G9): the match-nothing filter for an unsaved parent.** `producerMountFilter` uses `cameraProducer.id IS NULL`. That only works because the foreign key is non-null. For a nullable `parentReference` it would show the orphans. Short-circuit in the helper instead (no query, 0 rows, baseline 0). For pickers, use `id IS NULL`.

**10. Important (G9.3): checks are missing.**
- With `parentReference`, the GRID needs an AddAction or a provider (read-only grandchildren have no AddAction), else the entity type is unknown.
- The provider's entity type must equal the AddAction form's entity type.
- A dotted `parentReference` must not be combined with an AddAction.
- See 2 (writable element bound to `parentReference`).

"Context binding whose target is the parentReference" has to compare the target element's `bindingPath`.

**11. Minor (V5).** The evidence is correct (`app_view.dart:1208`, also `hasEdit` 611). There is an asymmetry: in a GRID, edit also needs the AddAction (`form_renderer_view.dart:618`), so a GRID cannot have "edit, no add". V5 hides the button only: `DataFormSaveService` still creates records (acceptable, but say so).

**12. Minor.** G9.5 "checked by the existing GRID tests" is weak: no UI test covers `+` in `lensMountMappings` or the pending flow (grep in `photracs_tests_ui/suite`). Backend tests that name the migrated rows: `AddActionAndViewNodeSeederTest` (19 hits), `GridConfigSeederTest` (17), `PickerCandidatesEndToEndTest` (16), `GridDataEndToEndTest` (4), `PendingDotPathResolverServiceTest` (2), and 1 each in `ListViewExpressionFilterTest`, `GuideFindingsTest`, `PickerCandidatesStripFilterTest`. UI tests: `FormsTest:52-61` and `TestIdsTest:84-98`. Docs: `expressions.md` E2.8 uses `producerMountFilter` as its example.

## Open points

**F9.**
- Threshold: a server-side constant (suggest 50), not configurable ("no setting"). The evaluation returns options when the count is at or below it, else `searchable` with `totalCount`; the count is one `count(*)` query.
- `reloadOnChangeOf`: the reset (`form_renderer_view.dart:107-115`) and re-evaluation work unchanged if the evaluation returns the same `searchable` result.
- The current value's label comes from the F8 label-by-id, so **F9 depends on F8**.
- Call `onLabelChanged` (584), so pending rows show labels.
- Save: unchanged. `checkFilteredEntitySelectValues` (`DataFormPersistenceService:300-341`) checks the chosen id with one query; this works for any number of candidates. Fixed-condition providers are not checked (as today).
- Add a config hint: a searchable select's renderer has no `searchFields`.
- Test IDs: `field.<form>.<key>.search`, `.option.<id>`, `.more`.

**G9.4.**
- (a) **Paths:** feasible. `walkPath` joins every segment (`FilterExecutor.java:436-448`); compare `<path>.id` EQUALS id, because `convertValue` cannot convert to an entity (unverified for `ValueConverter`). `+` only for one-step references (see 10).
- (b) **Where:** the single helper of 3. Pending children: see 1. `PendingDotPathResolverService` needs only the derived entity type.
- (c) **Seeder:** `ParentReference` (String) under `DataFormElement` in `AppConfigTypeSeeder`, also read in `AppConfigTreeBuilder`. Admin proposals: the `@ManyToOne` attributes of the child entity (AddAction form, else provider) whose type is the parent form's entity, via `DataBindingService`.
- **Expression filter that also reads the editor:** ANDs without conflict, but it cannot be detected when it repeats the parent link (Janino is opaque). Give a hint when a GRID has an expression-filter provider and no `parentReference`.

## "One job per building block"

The following contradict it or blur it:
- the expression filter can still state the parent link (only a hint possible, see G9.4);
- the entity type has two sources, provider and AddAction (check required, see 10);
- "locked" has three sources (`Editable`, rule, parent): F8 should give them one behaviour (5);
- "no +" is a flag on views but a missing AddAction on GRIDs (11).

## Order and tests

1. **V5** (independent, small; seeder, tree builder, `_ViewDef`, UI test).
2. **F8** (label-by-id in the evaluation; it is also a building block for F9 and G9).
3. **G9** (helper of 3 first, then frontend, check, migration of three DBs).
4. **F9** (largest).

Each step: backend tests on `TestDatabaseSession` + `test-config.sql`. Add a provider-less `parentReference` GRID test form, including a nullable foreign key case. Add UI tests: `+` in `lensMountMappings` (producer shown as text, row appears); a new producer with pending children; a searchable select on the 503 cameras (checked: snapshot has 503).

## Checked and correct

- F8's problem statement (unfiltered fetch, options for every select in the evaluation).
- F9's `Integer.MAX_VALUE` (`EntitySelectService:92-93`) and `DropdownButtonFormField` (1667).
- G9.1: parent link stated twice, nothing checks it (`ConfigIntegrityChecker:142-152` checks only that the target element exists).
- Filters AND-merge (`FilterExecutor.mergeFilters`).
- The baseline uses `countMatching` without the user filter (`GridDataService:107-109`).
- V5's evidence; no existing config type hides "+".
- The test DB, dev DB and snapshot hold the same `lensMountMappings` config, except #333.
