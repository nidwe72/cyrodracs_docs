# Master Specification Index

Overview of all specification documents, their status, and the roadmap.

## Specification Documents

Generated from each spec's front matter (`status`, `topic`, `status_note`,
`shipped`); edit the spec, not this table. Allowed `status` values:
`planned`, `in-progress`, `partial`, `done`, `future`.

```{spec-index}
```

## Pending Items

### Recently shipped

Generated from the `shipped` dates in the specs' front matter.

```{spec-recently-shipped}
:limit: 5
```

### Order of the next tracks (agreed 2026-12-10, updated 2026-12-11)

1. Human-facing documentation (done 2026-12-10/11, below)
2. Fix the bugs found while writing the guides ("Bugs found while writing
   the guides" below): understand each one first, then fix it, and delete
   its `{known-issue}` boxes in the same piece of work
3. Framework / application separation (below)
4. The Lenses feature (below)
5. UI test automation (Playwright): place in this order still to be decided

### ✅ Human-facing documentation: Developer Guide + Administrator Guide

- **Done** 2026-12-10 (phases G0–G9; all guide pages written, verified
  against cyrodracs fe6f63b / cyrodracs_frontend 47b1f96). Findings went
  into "Bugs found while writing the guides" below. Agreed 2026-12-10: The specs are design and task
  records; on top of them the docs site gets guides for people, written in
  the current state, self-contained and easy to read, in English:
  - *Introduction:* what the framework is (the camera app is one example
    application), big-picture diagram, glossary.
  - *Administrator Guide:* setup and operation (DB files, bootstrap DB,
    start/stop, backups), tutorial building an application from an empty
    AppConfig, how-tos, configuration reference.
  - *Developer Guide:* architecture, end-to-end workflows with sequence
    diagrams (frontend ↔ GraphQL ↔ backend ↔ DB), framework vs.
    application, how-tos, reference (GraphQL API generated).
- Keeping them current: generated reference parts, a drift check
  (`covers:` front matter vs. code changes), checked identifiers in
  diagrams, and the "done" rule in CLAUDE.md.

### 🔜 Framework / application separation

- **Next after the documentation** (added 2026-12-10). cyrodracs is meant
  as a framework for several application areas; the camera app is one
  application. Today the framework code references the camera app
  directly:
  - `DataFormEntityType` (framework enum) hard-codes `CAMERA`,
    `CAMERA_PRODUCER`, `CAMERA_LENS_MOUNT`;
  - `ColumnRenderer`, `ExpressionTypeResolver`, `InjectableSourceBuilder`,
    `GraphQLSchemaConfig`, `PendingDotPathResolverService` and
    `DataMutationController` reference camera classes;
  - `CameraQueryController` is camera-specific.
- Goal: an application registers its entities and queries through
  extension points instead of edits in framework code. Not yet specified;
  the Developer Guide page "Framework vs. application" documents the
  current coupling as the starting point.

### ⚠️ High priority: UI test automation (Playwright) + token-lean verification

- **🔜 Playwright end-to-end tests** (added to the roadmap 2026-12-10,
  high priority, not yet specified). Today a "does the app still work"
  check after an implementation step is done by hand or ad hoc (e.g.
  2026-12-10: release web build + headless Chrome screenshots driven by
  a throwaway CDP script). Goal: a committed, repeatable E2E suite
  against the real backend + Flutter web frontend.
- **🔜 Discuss: how to test after implementation steps with few AI
  tokens.** Verification by an AI assistant should not mean reading
  screenshots and logs on every step. Points to discuss before the spec:
  - One command (e.g. `./e2e.sh` / `npm test`) that builds, starts
    backend + frontend against the **test DB**, runs the suite, stops
    everything and prints only a short pass/fail summary.
  - Screenshots, traces and logs only on failure, written to files —
    read only when something is red.
  - Assertions on data/text (row counts like "503 total", cell values)
    instead of visual comparison by the assistant.
  - Layering: backend JUnit (106 tests) + GraphQL smoke checks via
    `curl` are cheapest; Playwright only for UI flows that need it.
  - Which suite runs when: a fast smoke set after every step, the full
    set before commits / on request.
  - Capturing the launch recipe as a project skill so it is not
    rediscovered each session.
- **Open technical question:** Flutter web renders to a canvas, so
  Playwright cannot find widgets via the DOM by default. Options:
  enable Flutter semantics (`SemanticsBinding.instance.ensureSemantics()`
  / `Semantics(identifier: …)` as stable test IDs), coordinate-based
  clicks (fragile), or Flutter's own `integration_test` for widget-level
  flows. To be decided in the spec.
- Ordering relative to the Lenses feature: to be decided with the user.

### Next feature: Lenses (Objektive)

- **🔜 Lens domain + bulk import** (not yet specified). Add lenses to
  the domain model and import an existing list of **~8,000 lenses from
  ~300 producers** (added to the roadmap 2026-12-10). Open questions
  for the spec:
  - Entity shape: `CameraLens` (name, producer, lens mount(s), focal
    length / range, max aperture, release year, …) — which attributes
    does the source list actually carry?
  - Producer matching: ~300 source producers vs. the handful in
    `CameraProducer` today — match by name, create missing ones,
    handle spelling variants / aliases.
  - Mount matching: link lenses to `CameraLensMount` (one or many per
    lens; adapters out of scope?).
  - Import mechanism: one-off import (CSV / JSON → SQL or a Java
    importer) vs. a repeatable importer that can be re-run on an
    updated list (idempotency, natural keys).
  - Scale: first real data volume in the app — check ENTITY_LIST
    paging, column-filter / picker performance (CF3.4.x DISTINCT
    queries), and indexes on SQLite.
  - AppConfig: ViewNode, DataForm, EntityProvider/Renderer for lenses;
    possibly a lenses GRID on the producer and mount editors.

### Small open items (no new spec needed)

- **`*NodeId` SDL exclusion → duplicate AppConfig child rows**
  (`appConfig.md`, *Maintenance* section). Every save in the admin
  detail panel adds a new single-cardinality child instead of updating
  the existing one. Preferred fix: option 1 (per-class whitelist in
  `JavaSchemaGenerator` exposing the `*NodeId` fields), followed by a
  one-off cleanup of the accumulated duplicate child rows.

- **`filteredEntitySelect.md` F7.1 example out of date.** The camera-form
  tree example still shows the producer element as `producer` with
  `entityProviderRef: "allCameraProducers"` / `entityRendererRef:
  "producerCaption"` and `reloadOnChangeOf: ["producer"]`. The real
  config uses element `cameraProducer` (binding `producer`, provider
  `cameraProducers`, renderer `cameraProducerName`, mandatory) and
  `reloadOnChangeOf: ["cameraProducer"]` — see `CameraFormSeederTest`.
  Update the example (and F7.2 wording) to match.

- **Demo leftovers and naming traps** (found for the concept pages,
  2026-12-11). Remove the demo forms `testForm` / `testForm2` from the
  dev and test configuration, `HelloController` + `TestNode` + the
  root-package `DataForm` / `DataFormElement` records, the *Playground*
  tab (`basic/basic_tab.dart`, `data_form_renderer/`) and the *Admin →
  Config* test tree (`admin/config_view.dart`, `/api/tree`); decide on
  the unused `user` package. Rename where names mislead (e.g.
  `ColumnRenderer` vs. `EntityRenderer`). Then update
  `cyrodracs_demo_config` in `docs/conf.py` and the guide page
  dev/architecture ("Which classes matter", "Not to be confused with").

- **Docs round 2: didactics (done, 2026-12-11).** Shared *Concepts* section
  with pages 0–5 (configuration, showing data, screens and navigation,
  building a form, related data, dynamic forms), cheat sheet, slim glossary,
  architecture map, generated configuration maps, the typed-name notation
  with formatted tooltips, "check, don't sync", `{known-issue}` boxes (listed
  by `check`), both guides and all older pages in the notation, guide entry
  pages as learning paths, specs sidebar as a tree by area (rules:
  `cyrodracs_docs` CLAUDE.md, reader side: concepts/notation). Still open:
  when pages need computed examples, a backend fact snapshot that only
  *compares* (like `SchemaSnapshotTest`); when a bug is fixed, delete its
  known-issue boxes (`./build.sh check` lists them).

### Bugs found while writing the guides (2026-12-10)

Found by tracing the code for the Developer/Administrator Guide; each is
also described under "Good to know" on the guide page named in brackets.
✔ = confirmed by a second look at the code; the others are from one
reading and need a check before fixing. Not yet prioritised.

Data loss / wrong data:

- ✔ **Form fields lose stored values** (guide page dev/workflows/forms).
  `form_renderer_view.dart` (~336ff): `INPUT_NUMBER`, `INPUT_EMAIL`,
  `TEXTAREA` and others have no `initialValue`, so editing an existing
  record shows them empty and Submit saves null/empty over the stored
  value. Camera forms don't use these types yet.
- ✔ **Grid column edits are ignored** (`dev/workflows/config-editor.md`).
  `app_config_node.dart:187` gives grid columns type `TableColumn`
  instead of `GridTableColumn`; saved rows are never read by
  `AppConfigTreeBuilder`.
- **Config editor creates duplicate child rows** — the `*NodeId` item in
  "Small open items" above; real case in the dev DB: column `col_segment`
  has two `TableColumnRestrictByVisibleRows` rows (ids 319 `false`, 320
  `true`). Which one wins depends on row order.
- **DB and in-memory config can diverge** (`config-editor.md`). The DB
  write commits before `AppConfigStore.reload`; if `buildTree` fails (e.g.
  `validateReloadOnChangeOfReferences`), memory keeps the old config and
  the next backend start fails on the same check.

- **Saving enum or `LocalDate` fields probably fails**
  (`dev/framework-vs-app` / howtos page): `DataFormPersistenceService.convertValue`
  (~391) converts neither, although `DataBindingService` proposes
  `DATE_PICKER` for `LocalDate` fields. Not run.

Behaviour:

- ✔ **Changed expression code needs a backend restart**
  (`dev/workflows/expressions.md`). `InjectableExecutor.invalidateCache`
  has no callers; the compile cache is keyed by expression code.
- ✔ **Column filters: one shared debouncer** (`column-filters.md`).
  `app_view.dart:215`: typing in two columns within 300 ms drops the
  first column's update.
- **Visibility only re-evaluates via `reloadOnChangeOf`** (guide page dev/workflows/forms,
  `form_renderer_view.dart:85-97`).
- **Expression filters ignored in list views** (`list-view.md`):
  `ViewDataService:72` passes no `ExpressionContext`.
- **Entity selects first show unfiltered options**, then the filtered
  ones (`expressions.md`, `EntityQueryController.java:28`).
- **Save-time check of filtered selects uses an empty `formState`**
  (guide page dev/workflows/forms, `DataFormPersistenceService` ~187).
- **App tab loads the view tree only in `AppView.initState`**
  (`app-start.md`); new views appear after switching tabs (no keep-alive,
  so `AppView` is rebuilt — not run) or reloading the page.
- **View tree limited to three levels** by the `ViewNodeFields` fragment
  (`app-start.md`, `app_config_service.dart` ~122-133).
- **Sorting a related-entity column sorts by the reference id**, not the
  shown text (`column-filters.md`, `FilterExecutor.java:103-105`; not run).
- **Filter types without value conversion**: `BigDecimal`, `BigInteger`,
  `Short`, `Instant`, `OffsetDateTime` get a filter input but
  `FilterExecutor.convertValue` can't convert them (`column-filters.md`).
- `%` and `_` typed into a text filter act as wildcards (`column-filters.md`).

Config editor gaps:

- **Fields of a form element can't be cleared** (empty is sent as null,
  old value stays; `app_config_detail_panel.dart` ~1299).
- **Several fields can't be edited** in the editor: `mandatory`,
  `reloadOnChangeOf`, a GRID's `entityProviderRef`, `addAction` and its
  context bindings, renderer `searchFields`/`sortFields`, filter
  `expressionRef`/`values` (workaround documented: GraphiQL
  `addAppConfigNode`, guide page admin/howtos).
- **Add under `contextBindings` creates an orphan row** (collection node
  has no `parentId`, `app_config_node.dart` ~246).
- Add form under `expressions` is titled "Add DataForm"
  (`app_config_detail_panel.dart` ~593).
- **Backend accepts any node type under any parent**
  (`AppConfigMutationService.addNode`).
- Editor uses hard-coded value lists (`app_config_detail_panel.dart:8-82`)
  instead of the existing `appConfigTypes` / `appConfigTypeEnumValues`
  queries.

Smaller:

- Slider/rating `min`/`max` and select `options` can't be configured
  (no config fields; `_buildDataFormByCode` never sets them).
- Unknown element type silently falls back to `inputString`;
  `_toCamelCase` duplicated in `app_view.dart` and `data_form_renderer_view.dart`.
- Camera queries/mutations (`cameras`, `deleteCamera*` …) are unused by the
  frontend; `DataMutationController` needs the camera repositories to start
  (see the framework/application separation track).

- Mandatory is checked only on the server and only rejects null: a
  cleared text field sends "" and passes; the form shows no marker. Also an
  untouched empty text field sends "" on Submit (`onSaved`,
  `form_renderer_view.dart:331-334`; `_updateValue` :84 keeps it), so a new
  camera without a name is saved.
- Form field labels show the element code.
- Grid row delete is immediate (not part of the form's save).
- Pending children only one level deep (`PendingChild.toJson` sends `[]`).
- Type-mismatch warning in the expression editor never fires
  (`expectedEntityType` not sent, `expression_editor_dialog.dart:152`).
- `ColumnFilterMeta.entityProviderRef` requested but never set.
- Entity-ref filter picker shows only the first 25 candidates.
- Expressions are not sandboxed (app class loader; only the 100 ms
  timeout limits them); `routeParams`/`sessionData` are always empty.

Found while writing the concept pages (2026-12-11, not yet verified by running):

- **Unsaved form edits are lost without asking** when the user double-clicks
  another tree entry (`_fetchEntities` → `_editorStack.clear()`,
  `app_view.dart` ~389/~750) or switches to the Admin tab and back (no
  keep-alive, `home_page.dart:53-55`). The path above the form does ask.
- **Dotted data bindings can't be loaded or saved**: the binding picker
  proposes paths (`DataBindingService.walkPrefix`), but
  `DataFormPersistenceService` `getProperty`/`setProperty` (~316-358) handle
  only a single attribute name. A wrong binding also makes *opening* an
  existing record fail (:356), not only saving.
- **Duplicate top-level view-node codes**: `AppConfigTreeBuilder` keeps them
  in a map by code (:71, :85-87); the later one silently wins (same in the
  `findViewNodeRecursive` copies, e.g. `ViewDataService:170`).
- A visibility rule can't be removed in the editor (save path
  `app_config_detail_panel.dart` ~1308-1314 needs
  `visibilityExpressionRefNodeId`, never sent) — same root cause as the
  `*NodeId` item and "fields can't be cleared".
- Hidden form elements still send their value on save
  (`form_renderer_view.dart:195-200`). Intended?
- A `GROUP` view node does nothing on double-click (`_onNodeActivated`,
  `app_view.dart:749-765`); a node without type counts as `GROUP` (:173).
  Probably intended (folder), but nothing in the config shows one yet.
- Tree order is `findAll()` order (no ORDER BY); "the record added last
  wins" for duplicate child rows holds only by SQLite rowid order.

### Other open tracks

- **CF7 — Advanced Filter Editor v2** (`columnFilters.md`) — next larger feature: Nested AND/OR editor in
  EditorStack frame, session-only named filters, LITERAL + PARENT_ENTITY bindings.
  v1 (CF1–CF6) is shipped; see `columnFilters.md` "v1 implementation notes" for
  intentional v1 simplifications carried into v2 (picker concurrency, EditorStack-
  preserved filter state for GRID, admin autoproposals, wildcard escaping).
- **CF8 — SavedFilter v3** (`columnFilters.md`): Per-user persisted filters with
  dropdown selector and CURRENT_USER binding.
- **Entity Table Unification** (`entityTableUnification.md`): Aspirational refactor,
  not scheduled. Column-filter work must remain surface-agnostic so unification can
  land without rework.
- **Editor Tabs**: Concurrent editing of related entities in sibling tabs.
  Horizontal/breadth pattern complementing the vertical EditorStack. Not yet specified.
- **AppConfig Reload Mechanism**: Today the frontend loads the AppConfig tree
  once per session; admin-published config changes are only picked up on a
  browser reload. This affects anything derived from the config — notably
  the column-filter metadata cache (`columnFilters.md` CF3.1). A future
  mechanism is needed, combining (a) a time-interval reload baseline and
  (b) a fine-grained invalidation signal (e.g. a backend-issued
  `configVersion` stamp on responses that the frontend compares against its
  cached version and reloads on change). Scope, cadence, and scope-of-
  invalidation (whole tree vs. sub-tree) to be specified. Not yet
  scheduled.
- **Selectable GRID**: Today GRID is a table embedded in a DataForm editor
  for displaying related entities (e.g. a producer's lens-mount
  assignments). A future extension lets a DataForm **field** bind to a
  GRID as its picker source — clicking a row selects that row's entity as
  the field's value. This provides a columnar alternative to
  `ENTITY_SELECT` for use cases where a dropdown is insufficient
  (e.g. choosing a specific `CameraLensMount2CameraProducer` with
  visibility of multiple attributes). **`ENTITY_SELECT` itself is
  unchanged by this track** — it remains the dropdown option. Admin picks
  which form-element type to use per field at config time.
  - **Rendering choices to specify:** inline vs. overlay placement;
    single- vs. multi-select in table mode; how the GRID's selected
    row(s) write back to the field binding; how an existing value
    initializes the GRID's selection state.
  - **Existing dependent-source behavior preserved:** when the source
    field of a dependent picker is unset, the GRID is not displayed at
    all — matches today's dependent `ENTITY_SELECT` UX.
  - **Column filtering inside the selectable GRID** works via
    `columnFilters.md` CF1 without protocol change: user filters AND
    with the GRID's existing base filter (static + `FilterInjectable`),
    which CF5.1 already handles.
  - **Entity-ref column pickers inside a selectable GRID** are
    handled uniformly by CF3.4.3 (DISTINCT-from-current-rows, shipped
    2026-04-28) — the algorithm already covers static
    filters, FilterInjectable-built filters, and mixed cases via
    one query. No further extension specific to selectable GRIDs is
    needed.
  - **Host widget:** `TrinaGrid` (per `components.md` C1, shipped
    2026-04-28) is the natural renderer. Column filter UI from CF1
    applies directly via the same `buildTrinaColumn` adapter.
  - **Relationship to `entityTableUnification.md`:** compatible and
    reinforcing. If unification lands first, the selectable GRID
    capability applies uniformly to both ENTITY_LIST-style and
    form-embedded tables (they'd be the same underlying primitive).
  - Cross-refs: `filteredEntitySelect.md` (the untouched ENTITY_SELECT
    dropdown track), `gridElement.md` (current GRID spec extended by
    this track), `columnFilters.md` CF3.4.1, `components.md` C1,
    `entityTableUnification.md`. Not yet scheduled.

## Architectural Direction

- **GraphQL**: Full migration from REST to GraphQL using a custom `JavaSchemaGenerator`
  (~180 lines) that generates the GraphQL SDL at startup from Java classes via reflection.
  Served by Spring for GraphQL with `@QueryMapping`/`@MutationMapping` controllers.
  Pure Java — no Kotlin, no external schema library. See `graphql.md` for full specification.

## Tooling

- **Spec Toolkit (Future)**: The project spans multiple directories (`cyrodracs` backend,
  `cyrodracs_frontend`, `cyrodracs_db`). Currently there is no mechanism to make cross-project
  structure discoverable at specification time — e.g., an AI assistant working on backend specs
  may not know that the frontend project exists one level up. A lightweight spec toolkit or
  project manifest should be introduced to declare the project topology, so that specification
  and implementation work can reliably span all subprojects without manual hints. Not yet
  specified.
