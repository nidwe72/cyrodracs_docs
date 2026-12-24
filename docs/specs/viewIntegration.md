---
area: lists
status: done
topic: "ViewTree navigation, ViewNode types, view data endpoint"
status_note: "V1–V5 done (V5 \"+\" switch on list views 2026-12-14; allowAdd on GRIDs V5.1 built by G9c1); V6 one label renderer on the record (bug fixes FB1, FB3, FB6, 2026-12-24; V6.4 empty values as empty text, BF1b)"
shipped: 2026-12-24
---

# View Integration Specification

## Status Quo

The frontend `AppView` uses a hard-coded `_entityDefs` list to define which entities appear in the navigation tree, their REST API paths, and their table columns. Adding a new entity type requires editing frontend code. There is no backend concept of navigation structure, table column definitions, or non-entity views (e.g., "About" pages).

### Current Gaps (moved from dataBinding.md)

1. **Hard-coded entity registry in frontend.** `_entityDefs` in `app_view.dart` duplicates knowledge that already exists in the backend AppConfig tree (`DataFormEntityType` enum, `DataForm` definitions with their elements). Adding a new entity type requires editing both backend and frontend code.

2. **Table column definitions are client-side only.** The backend has no concept of which entity attributes should appear in a list/table view; this is hard-coded per `_EntityDef`.

3. **No nestable navigation.** The tree is a flat list of entity types. There is no way to group nodes into folders or add non-entity pages.

4. **No configurable views.** Every tree node is an entity table. There is no mechanism for static pages, dashboards, or other view types.

---

## Task V1 — ViewTree: Configurable Navigation Tree

**Goal:** Replace the hard-coded `_entityDefs` with a configurable **ViewTree** stored in AppConfig. The ViewTree defines the app's navigation structure, supporting entity tables, nestable groups, and static pages — all managed in the admin editor.

### V1.1 ViewNode Types

```java
public enum ViewNodeType {
    ENTITY_LIST,   // Table of entities with add/edit/delete
    GROUP,         // Nestable folder containing child ViewNodes
    STATIC_PAGE    // Simple content page (e.g., "About the software")
}
```

### V1.2 In-Memory Models

```java
public class ViewNode implements Coded {
    Long id;
    String code;
    ViewNodeType type;
    Long typeNodeId;
    String label;                  // display text in the tree
    Long labelNodeId;
    String entityProviderRef;      // ENTITY_LIST: which entities to show
    Long entityProviderRefNodeId;
    String dataFormRef;            // ENTITY_LIST: which form for add/edit
    Long dataFormRefNodeId;
    String content;                // STATIC_PAGE: content identifier
    Long contentNodeId;
    List<ViewNode> children;       // GROUP: nested ViewNodes
    List<TableColumn> tableColumns; // ENTITY_LIST: column definitions
}

public class TableColumn implements Coded {
    Long id;
    String code;
    String key;                    // entity attribute name (e.g., "name", "producer")
    Long keyNodeId;
    String header;                 // display header (e.g., "Name", "Producer")
    Long headerNodeId;
    String entityRendererRef;      // optional: renderer for relationship columns
    Long entityRendererRefNodeId;
}
```

### V1.3 AppConfig Tree Structure

```
AppConfig
├── dataForms: {...}
├── entityProviders: {...}
├── entityRenderers: {...}
└── viewTree:                                    (ViewNode collection)
    ├── "equipment" (ViewNode)
    │   ├── type: GROUP
    │   ├── label: "Equipment"
    │   └── children:                            (ViewNode collection, recursive)
    │       ├── "cameras" (ViewNode)
    │       │   ├── type: ENTITY_LIST
    │       │   ├── label: "Cameras"
    │       │   ├── entityProvider: "allCameras"
    │       │   ├── dataForm: "cameraForm"
    │       │   └── tableColumns:                (TableColumn collection)
    │       │       ├── "col_id"
    │       │       │   ├── key: "id"
    │       │       │   └── header: "ID"
    │       │       ├── "col_name"
    │       │       │   ├── key: "name"
    │       │       │   └── header: "Name"
    │       │       ├── "col_producer"
    │       │       │   ├── key: "producer"
    │       │       │   ├── header: "Producer"
    │       │       │   └── renderer: "producerCaption"
    │       │       ├── "col_releaseYear"
    │       │       │   ├── key: "releaseYear"
    │       │       │   └── header: "Release Year"
    │       │       └── "col_photoEquipmentMarketSegment"
    │       │           ├── key: "photoEquipmentMarketSegment"
    │       │           └── header: "MarketSegment"
    │       ├── "producers" (ViewNode)
    │       │   ├── type: ENTITY_LIST
    │       │   ├── label: "Camera Producers"
    │       │   ├── entityProvider: "allCameraProducers"
    │       │   ├── dataForm: "cameraProducer"
    │       │   └── tableColumns: [...]
    │       └── "lensMounts" (ViewNode)
    │           └── ...
    ├── "about" (ViewNode)
    │   ├── type: STATIC_PAGE
    │   ├── label: "About the software"
    │   └── content: "staticAbout"
    └── ...future nodes...
```

### V1.4 AppConfigType Rows (Seeder)

| code | parent | fieldName | collection | enum | javaType |
|---|---|---|---|---|---|
| `ViewNode` | `AppConfig` | `viewTree` | true | false | `...appconfig.ViewNode` |
| `ViewNodeType` | `ViewNode` | `type` | false | true | `...appconfig.ViewNodeType` |
| `ViewNodeLabel` | `ViewNode` | `label` | false | false | `java.lang.String` |
| `ViewNodeProviderRef` | `ViewNode` | `entityProviderRef` | false | false | `java.lang.String` |
| `ViewNodeDataFormRef` | `ViewNode` | `dataFormRef` | false | false | `java.lang.String` |
| `ViewNodeContent` | `ViewNode` | `content` | false | false | `java.lang.String` |
| `ViewNodeChildren` | `ViewNode` | `children` | true | false | `...appconfig.ViewNode` |
| `TableColumn` | `ViewNode` | `tableColumns` | true | false | `...appconfig.TableColumn` |
| `TableColumnKey` | `TableColumn` | `key` | false | false | `java.lang.String` |
| `TableColumnHeader` | `TableColumn` | `header` | false | false | `java.lang.String` |
| `TableColumnRendererRef` | `TableColumn` | `entityRendererRef` | false | false | `java.lang.String` |

**Recursion:** `ViewNode` children are also `ViewNode`s. A GROUP node's children are stored as `APP_CONFIG_OBJECT` rows with `type_id = ViewNode` and `parent_object_id` pointing to the GROUP's `ViewNode` row. The tree builder handles this recursively, same as any other parent-child relationship. `ViewNodeChildren` is a collection type whose child type is `ViewNode`, enabling the admin editor to add child ViewNodes under a GROUP.

### V1.5 AppConfig In-Memory Model Update

```java
public class AppConfig implements Coded {
    // ... existing fields ...
    Map<String, ViewNode> viewTree = new LinkedHashMap<>();  // NEW
}
```

### V1.6 AppConfigTreeBuilder Update

The tree builder recursively builds ViewNodes. For GROUP nodes, it recurses into children (same `ViewNode` type). For ENTITY_LIST nodes, it builds the `tableColumns` list.

---

## Task V2 — View Data Endpoint

**Goal:** Provide a single generic endpoint that serves table data for any ENTITY_LIST ViewNode, with relationship columns pre-rendered via EntityRenderer.

### V2.1 Endpoint

```
GET /api/view/{viewNodeCode}/data?page=0&size=10
```

Returns a paginated response wrapping rows as flat maps with all columns resolved. The `id` field is **always included** in every row (regardless of whether it is defined as a TableColumn), because the frontend needs it for edit/delete actions.

**Query parameters:**

| param | default | description |
|---|---|---|
| `page` | `0` | Zero-based page index |
| `size` | `10` | Number of items per page |

**Response (`PagedResponse`):**

```json
{
  "items": [
    { "id": 1, "name": "Nikon F3", "producer": "Nikon (1917-Now)", "releaseYear": "1980-03" },
    { "id": 2, "name": "Canon AE-1", "producer": "Canon (1937-Now)", "releaseYear": "1976-04" }
  ],
  "totalCount": 482,
  "page": 0,
  "pageSize": 10,
  "totalPages": 49
}
```

**Implementation:** `FilterExecutor.executePagedQuery()` runs a JPA Criteria count query for `totalCount`, then the data query with `TypedQuery.setFirstResult(page * size)` and `TypedQuery.setMaxResults(size)`.

### V2.2 Resolution Logic

1. Look up `ViewNode` by code from `AppConfigStore`.
2. Verify it is `ENTITY_LIST` type.
3. Resolve the `entityProviderRef` to get the entity class and query all entities.
4. For each entity, always put `id` into the row first.
5. For each `TableColumn`:
   - Resolve the column value using `ColumnRenderer.resolveValue(entity, key)`, which supports
     dot-separated paths (e.g., `"name"`, `"producer.name"`). See `gridElement.md` Task G3.
   - If the final value is a JPA entity and `entityRendererRef` is set: apply the Mustache
     template via `ColumnRenderer.resolveAndRender()`.
   - If the final value is a JPA entity without renderer: fall back to the entity's `id`.
   - If the final value is a primitive/basic: use directly.
6. Return the list of row maps.

**Shared utility:** The column rendering logic (value resolution, Mustache rendering, JPA entity
detection, Hibernate proxy handling) is provided by the shared `ColumnRenderer` component
defined in `gridElement.md` Task G3. Both `ViewDataService` and `GridDataService` delegate to it,
eliminating duplication.

### V2.3 Generic Delete Endpoint

```
DELETE /api/view/{viewNodeCode}/{id}
```

Resolves entity class from the ViewNode's entityProvider, finds by ID, removes.

### V2.4 Retire Per-Entity Controllers

Once the view data and delete endpoints are in place, `CameraProducerController`, `CameraLensMountController`, `CameraController`, and future entity controllers become unnecessary. The frontend switches to the generic view endpoints.

---

## Task V3 — Frontend: Dynamic AppView

**Goal:** Replace the hard-coded `_entityDefs` with a ViewTree-driven navigation, fully configured from the backend.

### V3.1 Tree Building

The frontend reads `viewTree` from the AppConfig response and builds the left-panel navigation tree:

- `GROUP` nodes render as expandable folders with child nodes.
- `ENTITY_LIST` nodes render as leaf items (or expandable if they also have children in the future).
- `STATIC_PAGE` nodes render as leaf items.

The label for each node comes from `ViewNode.label`.

### V3.2 Detail Panel Routing

When a ViewNode is activated (double-clicked):

| ViewNode type | Detail panel shows |
|---|---|
| `ENTITY_LIST` | Paginated table of entities (fetched from `GET /api/view/{code}/data?page=N&size=10`), with add/edit/delete. Columns from `tableColumns`. Edit form from `dataFormRef`. Pagination bar (first/prev/next/last) shown when `totalPages > 1`. Header shows total count. |
| `GROUP` | Either nothing (just expand the group), or a summary of child nodes. |
| `STATIC_PAGE` | Content resolved from the `content` field (initially a simple text display, extensible later). |

### V3.3 Elimination of `_entityDefs`

The `_entityDefs` list, `_EntityDef` class, `_ColDef` class, and all hard-coded API paths are removed. Adding a new entity is purely admin-driven: create an EntityProvider, a DataForm, a ViewNode of type ENTITY_LIST with table columns, and it appears in the app.

---

## Task V4 — Admin Editor: ViewTree Configuration

**Goal:** Allow the admin to create, edit, and reorder ViewNodes in the AppConfigEditorView.

### V4.1 ViewTree in the Config Tree

The AppConfigEditorView shows `viewTree` as a collection under the root AppConfig node. The user can:

- Add ViewNodes (choosing type: ENTITY_LIST, GROUP, or STATIC_PAGE).
- For ENTITY_LIST: set label, entityProvider ref, dataForm ref, and manage tableColumns.
- For GROUP: set label, add child ViewNodes (recursive).
- For STATIC_PAGE: set label and content.

### V4.2 TableColumn Management

When editing an ENTITY_LIST ViewNode, the admin can add/edit/delete TableColumn entries via the `tableColumns` collection (always shown for ENTITY_LIST nodes). Each column has:

- **key** — the entity attribute, with **auto-proposals** from `DataBindingService` (same IDE-style completion as `DataFormElement.dataBinding`). The entity type is resolved by walking up from the TableColumn to its parent ViewNode, looking up the ViewNode's `entityProviderRef`, then resolving the EntityProvider's `entityType`. Shows both leaf (scalar) and non-leaf (relationship) attributes.
- **header** — the display header text.
- **renderer** — optional EntityRenderer reference (for relationship columns, e.g., to render `producer` as `"Nikon (1917-Now)"` instead of a raw ID).

### V4.3 ViewNode Copying

ViewNodes support deep copy via the generic AppConfig node copy mechanism (see `dataBinding.md` Task 7). This enables a copy-then-modify workflow: copy an existing ViewNode (with all its tableColumns, children, etc.), then change the label, provider ref, or other fields.

Typical workflow: copy the "Cameras" ViewNode, rename to "Nikon Cameras", change the entityProvider ref to point to the filtered "nikonCameras" provider.

### V4.4 ViewNode Ordering

ViewNodes within a collection should respect insertion order (the AppConfig tree already preserves order via `LinkedHashMap` and database insertion order). Future enhancement: drag-and-drop reordering with an explicit `sortOrder` field.

---

## Task V5 — Switching off "+" on a list view (done)

Planned 2026-12-13 (`lenses.md` L12, D6). **Done for list views
2026-12-14 (framework phase V5)**: config type `ViewNodeAllowAdd`
(`allowAdd`, Boolean, under `ViewNode`; seeder + migration
`V0002__view_allow_add.sql`, which also sets `false` on `Nikon`,
`Minolta`, `chinonCameras` in dev and the snapshot), `ViewNode.allowAdd`
(default true; tree builder: only `"false"` hides), frontend
`ViewNodeFields` → `_ViewDef.allowAdd`, "+" only if `dataFormRef != null
&& allowAdd` (`app_view.dart`), admin editor checkbox "Allow add"
(`configEditor.allowAdd`). Tests: `ViewNodeAllowAddTest`, UI
`NavigationTest.noAddOnNikon`. Since playground phase D7e
`ViewNodeAllowAddTest` runs in the demo app (its filtered lists hide "+",
the main lists keep it); photracs' guard `PhotoAppDataTest` keeps the
check of the camera views. `allowAdd` on GRIDs (V5.1) is done:
built by `gridElement.md` G9 (phase G9c1, type `GridAllowAdd`).

**Problem.** Every `ENTITY_LIST` with a `dataFormRef` shows "+"
(`app_view.dart`, `if (def.dataFormRef != null)`); nothing switches it
off. On filtered views it misleads: "+" on the view `Nikon` opens an empty
camera form, and the new camera is not a Nikon.

**Behaviour.** A ViewNode setting, working name `allowAdd` (default true;
`false` hides "+"). Editing and deleting rows are unaffected. Config type
row via `AppConfigTypeSeeder`; frontend reads it from the view definition.

**Use.** The views `Nikon`, `Minolta`, `chinonCameras`. With
`filteredEntitySelect.md` F9 the `lenses` list no longer needs it.

**Tests.** UI: no "+" on a view with `allowAdd = false`, "+" elsewhere
unchanged.

### V5.1 Decisions (2026-12-14)

**Done:** framework phase G9c1 built `allowAdd` on GRIDs (type
`GridAllowAdd`, next to the GRID's `dataFormRef`; `gridElement.md` G9.7).

Decided with the user on 2026-12-14 in a three-round discussion (interactive page "Parent–child tables discussion"), after the review `history/review-parent-child-2026-12-13.md`.

- **`allowAdd` on list views and on GRIDs** (user, Q5/R5), default true.
  It hides only "+"; the form that opens rows stays configured as before
  (`dataFormRef` on views, the AddAction's target on GRIDs), so
  double-click editing is unaffected. Today a GRID can hide "+" only by
  removing its AddAction, which also removes editing (review finding 10,
  "one job per block").
- On a GRID the form is named by `dataForm`, like on a list view; the
  `AddAction` piece is removed (`gridElement.md` G9.6, decided
  2026-12-14).

## Task V6 — Labels: one renderer, run on the record (done, bug-fix release 0.4.0)

**Goal:** every label of a record (the text an `EntityRenderer` template
makes of it, `dataBinding.md` Task 2) is rendered the same way in every
place: list columns (`ViewDataService`), table columns (`GridDataService`),
selects and their shown value (`EntitySelectService.candidates`,
`renderOne`), column-filter pickers (`PickerCandidatesService`) and pending
table rows (`PendingDotPathResolverService`). Fixes framework bugs FB1 (`&`
and `'` shown as `&amp;` / `&#39;`), FB3 (a reference circle ran out of
stack), FB6 (one template gave different texts) and FB12 (the same as FB1,
found in the demo's series select and event list); decisions FB1 = A,
FB3 = A, FB6 = A (parley topic CW51B: bugs).

### V6.1 The shared renderer

`sciens.cyrodracs.appconfig.service.LabelRenderer` (a Spring bean) holds
the framework's only Mustache compiler,
`Mustache.compiler().escapeHTML(false).nullValue("")` (empty values:
V6.4), and a cache of compiled templates
by template text (a template edited in the config editor gets a new
entry). The six places that compiled their own template with jmustache's
default compiler use it; `ColumnRenderer.buildEntityContext` and
`EntitySelectService.buildContext` (copies of the record as maps of text)
are gone. `grep Mustache.compiler` finds one place.

### V6.2 Behaviour

- **No HTML escaping.** The library shows labels only as plain Flutter
  `Text` (no HTML or markdown widget in `cyrodracs_frontend/lib`, none in
  its pubspec), so escaping only made `&`, `'`, `"`, `<`, `>`, `` ` `` and
  `=` visible as codes. Do not add escaping back unless labels go into
  HTML.
- **On the record.** The template runs on the record itself, so it reads
  only the paths it names (`{{series.organiser.name}}`): a circle of
  references no longer matters, and fewer records are loaded. Getters,
  other public methods without arguments (the demo's
  `{{displayName}}`) and `{{id}}` work; a section over a `Boolean` false
  is hidden (the text copy turned it into the non-empty text "false",
  which showed the section). Numbers and texts render as before
  (`toString`); a section over a number or text shows when it is not null,
  as before.
- **Null.** The same in every place; since BF1b an empty value renders
  as empty text (V6.4). BF1 itself kept jmustache's default and pinned it:
  a null value in a variable tag threw (`MustacheException`) and the whole
  request failed. Before 0.4.0 the text copy left nulls out and the
  default compiler threw on the missing key; the record gives null and
  the default compiler threw on it: the same result (the demo's
  `LabelRenderingTest` recorded every place before and after BF1).
- **Behaviour change** for templates that use a section over a yes/no
  value, a method, `{{id}}` or a section over a collection (it now
  iterates the records, loading a lazy list per row). None of the 27
  templates of photracs (dev DB and UI-test snapshot, identical) or the
  demo's 7 uses one; their only change is the unescaped text (photracs has
  about 40 company names, 79 lens model names and 7 source titles with
  `&`, `'` or similar).

### V6.3 Tests

Framework unit test `LabelRendererTest`; the demo's `LabelRenderingTest`
renders the test configuration's renderer `tLabel` (list `tLabelList`,
form `tLabels` with the table `tLabelStaff`) in all six places for `&`,
`'`, a false section, a method and the id, a two-record circle and the
null cases (V6.4). The demo's limits page dropped gaps 1 and 13; gap 17 now says
only that the framework does not forbid circles (the demo keeps its data
rule `partOfNoCycle`).

### V6.4 Empty values render as empty text (BF1b, done 2026-12-24)

Found while building BF1: one record with an empty value in a variable tag
(`{{website}}`, also behind an empty reference, `{{partOf.name}}`) made
the whole list, table or select fail, not just its own label. Decision
BF1b = A (parley topic CW51B: bugs, round 6): the shared renderer sets
jmustache's `nullValue("")`, so in every place such a tag renders as empty
text (`{{name}} ({{partOf.name}})` gives "Berger & Söhne ()"). A section
over null stays empty and an inverted section shows, so a template that
wants no empty brackets still uses a section:
`{{name}}{{#partOf}} ({{partOf.name}}){{/partOf}}`. A name the record does
not have (a typo such as `{{nmae}}`) still throws, so a broken template is
still seen. Tests: `LabelRendererTest` (empty value, empty reference,
sections, a typo) and the demo's `LabelRenderingTest` (all six places).

---

## Task Dependency Order

```
Task V1 (ViewTree model)                 ← Foundation
  └── In-memory classes, seeder types, tree builder

Task V2 (View Data Endpoint)             ← Depends on V1
  └── Generic list/delete endpoints for ENTITY_LIST nodes

Task V3 (Frontend Dynamic AppView)       ← Depends on V1, V2
  └── Replace _entityDefs, tree-driven navigation

Task V4 (Admin Editor)                   ← Depends on V1
  └── ViewTree config UI in AppConfigEditorView

Task V2 and V4 can proceed in parallel after V1.
Task V3 depends on both V2 (data endpoint) and V1 (tree model in frontend).
```

### Cross-References

- **EntityProvider** and **EntityRenderer** are defined in `dataBinding.md` Task 2 and reused here.
- **EntityProvider Filter & Sort** is defined in `dataBinding.md` Task 6 — enables filtered ViewNodes like "Nikon cameras".
- **Deep Copy** of AppConfig nodes is defined in `dataBinding.md` Task 7 — enables copy-then-modify for ViewNodes and EntityProviders.
- **DataForm** (edit forms) are defined in `dataBinding.md` Task 1 and referenced by ENTITY_LIST ViewNodes.
- **DataBindingService** proposals are reused for TableColumn key auto-completion.
- **Shared ColumnRenderer** utility (dot-path resolution, Mustache rendering): `gridElement.md` Task G3.
- **Frontend styling**: `frontendStyling.md` — ENTITY_LIST table consistency (S4), centralized theme (S1, S2).
