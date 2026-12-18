---
covers:
  cyrodracs:
    - src/main/java/sciens/cyrodracs/camera
    - src/main/java/sciens/cyrodracs/appconfig/DataFormEntityType.java
    - src/main/java/sciens/cyrodracs/appconfig/service/AppConfigTypeSeeder.java
    - src/main/java/sciens/cyrodracs/appconfig/service/AppConfigTreeBuilder.java
    - src/main/java/sciens/cyrodracs/appconfig/service/DataBindingService.java
    - src/main/java/sciens/cyrodracs/appconfig/value/ValueConverter.java
    - src/main/java/sciens/cyrodracs/graphql/GraphQLSchemaConfig.java
    - src/main/java/sciens/cyrodracs/graphql/controller/CameraQueryController.java
    - src/main/java/sciens/cyrodracs/graphql/controller/DataMutationController.java
    - src/main/java/sciens/cyrodracs/graphql/controller/EntityQueryController.java
    - src/main/java/sciens/cyrodracs/expression/InjectableSourceBuilder.java
    - src/main/java/sciens/cyrodracs/expression/ExpressionTypeResolver.java
    - src/main/java/sciens/cyrodracs/expression/CompileCheckService.java
    - src/main/java/sciens/cyrodracs/HelloController.java
    - src/test/java/sciens/cyrodracs/camera
  cyrodracs_frontend:
    - lib/app_config_editor/app_config_detail_panel.dart
    - lib/app_config_editor/expression_editor_dialog.dart
    - lib/app/app_view.dart
verified:
  cyrodracs: ab2b6a7
  cyrodracs_frontend: 6668875
---

# Framework vs. application

cyrodracs is a **framework**: lists, forms, filters and expressions are
described by the **configuration** ({cls}`AppConfig`, see
{doc}`/concepts/configuration`) and rendered by generic code. The
**camera catalog** (cameras, camera producers, lens mounts) is the one
application built on it today. Both live in the same repositories, and in a
few places the framework code still names the camera application directly.

This page says which code belongs to which side, and lists **every place
where framework code currently hard-codes the camera application**. That list
is what a second application would have to change today, and it is the
starting point for separating the two.

## In short

- **Framework:** the packages `appconfig`, `expression`, `graphql`,
  `bootstrap` and `user` in the backend, and the whole Flutter frontend
  (view tree and list views, form renderer, configuration editor).
- **Application:** the JPA entities in `sciens.cyrodracs.camera`, the camera
  GraphQL queries and delete mutations, the camera rows in the configuration
  database, and the camera tests.
- **The coupling:** the framework finds entity classes only through the enum
  {cls}`DataFormEntityType`, which lists the four camera classes. Around it are a
  handful of further hard-coded spots: GraphQL type registration, camera
  queries and mutations, the Java imports for expressions, and a copy of the
  enum values in the configuration editor.

## What belongs where

### Framework (generic)

| Part | Where | What it does |
|---|---|---|
| Configuration model | `cyrodracs/src/main/java/sciens/cyrodracs/appconfig/` | Java classes of the configuration ({cls}`AppConfig`, {cls}`ViewNode`, {cls}`DataForm`, {cls}`EntityProvider`, …) and their enums |
| Configuration storage | `appconfig/persistence/`, `appconfig/service/AppConfigTypeSeeder.java`, `AppConfigTreeBuilder.java`, `AppConfigMutationService.java`, `AppConfigChangeService.java`, `ConfigIntegrityChecker.java` | Stores the configuration as rows in `app_config_type` / `app_config_object`, builds the in-memory tree ({cls}`AppConfigStore`) and checks it |
| Data services | `appconfig/service/` ({cls}`ViewDataService`, {cls}`GridDataService`, {cls}`FilterExecutor`, {cls}`ColumnRenderer`, {cls}`DataFormSaveService`, {cls}`DataFormPersistenceService`, {cls}`EntitySelectService`, {cls}`PickerCandidatesService`, …) and `appconfig/value/` ({cls}`ValueConverter`) | Read, filter, render, save and delete entities of **any** JPA class through the `EntityManager` and the JPA metamodel; the class comes from the configuration |
| Expressions | `cyrodracs/src/main/java/sciens/cyrodracs/expression/` | Compiles and runs injectable Java code with Janino |
| GraphQL | `cyrodracs/src/main/java/sciens/cyrodracs/graphql/` | Schema generation ({cls}`JavaSchemaGenerator`, {cls}`GraphQLSchemaConfig`) and controllers; all except {cls}`CameraQueryController` and the camera parts listed below are generic |
| Database selection | `cyrodracs/src/main/java/sciens/cyrodracs/bootstrap/` | Reads the active database from `appConfigBootstrap.db` |
| Users | `cyrodracs/src/main/java/sciens/cyrodracs/user/` | Default user |
| Frontend | `cyrodracs_frontend/lib/` | `app/app_view.dart` (view tree, list views, form editing), `basic/form_renderer_view.dart` (form widgets), `app_config_editor/` (configuration editor), `widgets/` (filters, grid) |

### Camera application

| Part | Where |
|---|---|
| JPA entities and repositories | `cyrodracs/src/main/java/sciens/cyrodracs/camera/`: {cls}`Camera`, {cls}`CameraProducer`, {cls}`CameraLensMount`, {cls}`CameraLensMount2CameraProducer`, the lens entities {cls}`PhotoEquipmentCompany`, {cls}`CompanyName`, {cls}`CameraLensProducer`, {cls}`CameraLensModel`, {cls}`CameraLensVersion`, {cls}`CameraLens`, {cls}`CameraLensMountGeneration`, {cls}`CameraLensShutterProducer`, {cls}`CameraLensShutter`, {cls}`CameraLensShutterSize`, {cls}`CameraLensShutterOption`, the sources {cls}`Source`, {cls}`SourceKeyHistory`, {cls}`CameraLensMarketPrice`, {cls}`ImageFormat`, {cls}`CameraLensAdapter`, {cls}`CameraLensModelName`, {cls}`CameraLensModelRelation`, {cls}`CompanyRelation`, {cls}`Brand`, {cls}`BrandOwnership`, {cls}`CameraLensModelBuilder`, {cls}`FilterSystem`, {cls}`CameraLensVersionFilterSystem`, {cls}`LensHood`, {cls}`FocusDrive`, {cls}`CameraLensNote` and {cls}`CameraLensPrice`, the constructions {cls}`CameraLensConstruction`, {cls}`CameraLensConstructionType`, {cls}`CameraLensFeature`, {cls}`CameraLensConstructionFeature`, {cls}`Patent`, {cls}`CameraLensConstructionPatent` and {cls}`CameraLensModelConstruction`, the lens setup {cls}`CameraLensSurface`, {cls}`CameraLensAsphericCoefficient`, {cls}`CameraLensZoomPosition` and {cls}`CameraLensZoomGap`, the lines {cls}`CameraLensLine` and {cls}`CameraLensLineMember` (`lenses.md`), their `*Repository` interfaces, the enums {cls}`PhotoEquipmentMarketSegment`, {cls}`CameraLensKind`, {cls}`FocalKind`, {cls}`CameraLensMountKind`, {cls}`Certainty`, {cls}`ApplicationArea`, {cls}`SourceKind`, {cls}`SourceKeyRecordType`, {cls}`CameraLensModelNameKind`, {cls}`CameraLensModelRelationKind`, {cls}`CompanyRelationKind`, {cls}`BrandOwnershipKind`, {cls}`FilterSystemKind`, {cls}`ApertureMechanism`, {cls}`ApertureScale`, {cls}`CameraLensNoteKind`, {cls}`CameraLensModelConstructionKind`, {cls}`CameraLensLineKind` |
| Camera queries | `cyrodracs/src/main/java/sciens/cyrodracs/graphql/controller/CameraQueryController.java` (`cameras`, `cameraProducers`, `cameraLensMounts`) |
| Data and configuration | `cyrodracs_db/appConfig.db`: tables `camera`, `camera_producer`, `camera_lens_mount`, `camera_lens_mount_2_camera_producer`, plus all configuration rows (views such as {cfg}`cameras <ViewNode>`, forms such as {cfg}`camera <DataForm>`, expressions such as {cfg}`cameraMountFilter <Expression>`) |
| Tests | `cyrodracs/src/test/java/sciens/cyrodracs/camera/` (insert tests, lens data and lens configuration tests, the data fit of the year rules, of the lens model form and of the focal rules of the lens form, a run of every form rule on a stored record) and most tests in `src/test/java/sciens/cyrodracs/appconfig/` (for example `EditabilityTest`, `PendingChildrenSaveTest`), which use the camera configuration in a temporary copy of the UI-test snapshot `photracs_tests_ui/snapshot/photracs.db` made for each test run; the UI tests in `photracs_tests_ui` click through the camera screens, with extra test forms and views from `snapshot/test-config.sql` (see {doc}`testing`) |

Application data and framework configuration share one database
(`appConfig.db`): Hibernate creates the entity tables there
(`spring.jpa.hibernate.ddl-auto=update`) next to `app_config_type` and
`app_config_object`.

The frontend contains no camera screens. Everything the user sees in the
tab {ui}`App` comes from the configuration.

### Neither: demo code

{cls}`HelloController` (REST endpoints `/api/hello`, `/api/demo-form`,
`/api/tree`) with the records {cls}`TestNode`, `DataForm` and `DataFormElement` in
the root package `sciens.cyrodracs` feed the frontend's tab {ui}`Playground`
and an old tree view in the tab {ui}`Admin` (`lib/admin/config_view.dart`). They
belong to neither side. Note that the root-package `DataForm` and
`DataFormElement` are different classes from the configuration classes of
the same name in `appconfig` ({cls}`DataForm`, {cls}`DataFormElement`).

## Where the framework hard-codes the camera application

Line numbers refer to the verified commits in the footer.

### Backend

| # | Place | Why it is camera-specific | What a new application has to do |
|---|---|---|---|
| 1 | `appconfig/DataFormEntityType.java:5-44` — the enum constants `CAMERA_PRODUCER`, `CAMERA_LENS_MOUNT`, `CAMERA_LENS_MOUNT_2_CAMERA_PRODUCER`, `CAMERA` and the lens, company and brand entities up to `CAMERA_LENS_PRICE`, each with the fully qualified class name of a camera entity | This enum is the **only** way the framework knows entity classes. Every {attribute}`entity <DataForm>`, {attribute}`entityType <EntityProvider>` and {attribute}`entityType <EntityRenderer>` in the configuration is one of these constants, and the services load the class with `Class.forName(…getFqcn())` ({cls}`ViewDataService`, {cls}`GridDataService`, {cls}`EntitySelectService`, {cls}`DataFormPersistenceService`, {cls}`DataFormEvaluationService`, {cls}`EnumValuesService`, {cls}`PickerCandidatesService`, {cls}`ColumnFilterMetadataService`, {cls}`PendingDotPathResolverService`, {cls}`DataBindingService`) | Add one constant per entity class (and, for a separate application, remove the camera ones). The constant name must be the class's simple name in SCREAMING_SNAKE_CASE (see row 8). |
| 2 | `graphql/GraphQLSchemaConfig.java:12` (`import sciens.cyrodracs.camera.*`) and `:56-59` (`gen.addType(Camera.class)`, `CameraProducer`, `CameraLensMount`, `CameraLensMount2CameraProducer`) | Registers the camera entities as GraphQL object types. They are only needed for the three camera queries (row 3); list views, forms and pickers return rows as `JSON` and do not need them | Register own entity types only if the application adds queries that return entity objects; remove the camera registrations and the import |
| 3 | `graphql/GraphQLSchemaConfig.java:107-109` — `cameras: [Camera]`, `cameraProducers: [CameraProducer]`, `cameraLensMounts: [CameraLensMount]` in `QUERY_SDL`; implemented by `graphql/controller/CameraQueryController.java` (whole class, `:24-31`) | Camera-only read queries inside the framework schema. The frontend does not call them (it uses `viewData`, `gridData`, `entitySelectOptions`) | Remove them (with {cls}`CameraQueryController`) or move them into an application module; add own queries only if needed (see {doc}`howtos`) |
| 4 | `expression/InjectableSourceBuilder.java:19` (`PACKAGE_AND_IMPORTS`) and `:29` (`IMPORTS_DISPLAY`) — `import sciens.cyrodracs.camera.*;` | Every injectable expression is compiled with this import, so expression code can write `Camera` or `CameraProducer` without a package (the configured expressions {cfg}`cameraMountFilter <Expression>` and {cfg}`isCameraProducerSelected <Expression>` do exactly that) | Replace with the application's entity package(s). Changing it also changes the scaffold line count; `CLASS_SCAFFOLD_LINES` / `SNIPPET_SCAFFOLD_LINES` are computed from the scaffold, so error line numbers stay correct as long as the number of import lines is the same in both constants |
| 5 | `expression/ExpressionTypeResolver.java:30` — `"sciens.cyrodracs.camera."` in `IMPORT_PREFIXES` | Used by `resolveClass` to turn a simple class name in expression code into a class for autocomplete; must match the imports of row 4 | Replace with the application's entity package(s) |
| 6 | `camera/YearMonthConverter.java` | A generic JPA converter ({cls}`YearMonthConverter`: `YearMonth` ↔ `"yyyy-MM"` text) that lives in the camera package. The framework itself handles `YearMonth` everywhere ({cls}`YearMonthScalar`, {cls}`ValueConverter`, {cls}`DataBindingService`), but an application must annotate its fields with `@Convert(converter = YearMonthConverter.class)` | Move it into a framework package, or copy it into the new application |
| 7 | `appconfig/service/AppConfigTypeSeeder.java:69-70`, `:76-77`, `:116-117` — the configuration types `DataFormEntityType`, `EntityProviderEntityType`, `EntityRendererEntityType` have the Java type `sciens.cyrodracs.appconfig.DataFormEntityType`. `AppConfigTreeBuilder.java:156`, `:256`, `:338` (`ctx.enumOf(DataFormEntityType.class, …)`), `EntityQueryController.java:34` and `DataBindingService.java:86-97` (`resolveEntityTypeName`) convert config values with the enum (`valueOf` / `values()`) | Not camera code, but every one of these places is tied to the enum of row 1. A configuration value that is not an enum constant is skipped while the configuration tree is built and listed under {ui}`Config issues` in the Admin tab; the form, provider or renderer then has no entity type | Nothing, as long as the enum is extended. If the enum is replaced by something an application can register (the goal of the split), all of these places change with it |
| 8 | `expression/CompileCheckService.java:96-120` (`checkEntityTypeMismatch`, `toPascalCase`) | Turns the entity type name into a class name by convention (`CAMERA_LENS_MOUNT_2_CAMERA_PRODUCER` → `CameraLensMount2CameraProducer`) | Keep the naming convention for new enum constants (row 1) |

GraphQL enum types follow automatically: {cls}`DataFormEntityType` and
{cls}`PhotoEquipmentMarketSegment` appear in the schema because registered classes
use them ({cls}`JavaSchemaGenerator` adds every enum it meets). The camera enum
{cls}`PhotoEquipmentMarketSegment` disappears from the schema once the camera
types are no longer registered.

Comments in framework code also use camera examples (for example
`ColumnRenderer.java:35-38`, `PickerCandidatesService.java:521-522`,
`PendingDotPathResolverService.java:35-36`). They do not affect behaviour.

### Frontend

| # | Place | Why it is camera-specific | What a new application has to do |
|---|---|---|---|
| 9 | `lib/app_config_editor/app_config_detail_panel.dart:33-65` — `_kEntityValues` (`'CAMERA_PRODUCER'`, `'CAMERA_LENS_MOUNT'`, … `'CAMERA_LENS_PRICE'`, one per constant of the enum), used by `_entityDropdown` (`:1686-1702`), which is shown when adding an entity provider or renderer (`:834`) and when editing a data form, provider or renderer (`:1213`) | A copy of the backend enum of row 1. The configuration editor offers only these values in the dropdown {ui}`Entity`. An existing value that is not in the list shows as empty in the dropdown | Keep the list in sync with {cls}`DataFormEntityType`. (The backend already offers the values generically through the query `appConfigTypeEnumValues`, which the editor does not use.) |
| 10 | `lib/app_config_editor/expression_editor_dialog.dart:12-17` — `_kImports` with `import sciens.cyrodracs.camera.*;` | The import block shown above the code in the expression editor; a copy of `IMPORTS_DISPLAY` (row 4) | Change it together with row 4. It is display only; the backend adds the real imports |
| 11 | `lib/app/app_view.dart:655` — `_confirmDelete(id, entity?['name'])` | Not camera code, but a soft assumption all camera list views happen to meet: the delete confirmation shows the row's `name` column and falls back to the id | Nothing required; give list views a column with the {attribute}`key <TableColumn>` `name` to get a readable confirmation |

### Outside the code

| # | Place | What a new application has to do |
|---|---|---|
| 12 | `cyrodracs_db/appConfig.db` and the test database `photracs_tests_ui/snapshot/photracs.db` | Contain the camera tables and the camera configuration. A new application starts with its own database (selected in `appConfigBootstrap.db`); the configuration types are created on startup by {cls}`AppConfigTypeSeeder` |
| 13 | Backend tests in `src/test/java/sciens/cyrodracs/camera/` and `src/test/java/sciens/cyrodracs/appconfig/` | Most framework tests use camera entities and camera configuration. Separating framework and application needs test entities of its own for the framework tests |
| 14 | `cyrodracs_docs/docs/reference/descriptions.yaml` (block `DataFormEntityType`) and `cyrodracs_docs/docs/diagrams/domain-entities.puml` | Describe the camera entities; a new application adds its own entries (the build reports values without an entry as missing) |

## Good to know

- **The camera queries are unused** by the frontend; everything goes
  through the configuration-driven queries. Data rows are deleted only
  through `deleteViewEntity` and `deleteGridEntity`, which refuse a row
  that other rows still reference ({cls}`ReferenceGuard`);
  `deleteGridEntity` also refuses every row of a read-only table.
- **The configuration editor hard-codes all enum values**, not only the
  entity types: element types (`_kTypeValues`), view node types, filter
  operators, expression types and injectable base classes are copied from
  the backend enums into `app_config_detail_panel.dart:9-110`. Only
  `_kEntityValues` is application-specific, but all of them must be kept in
  sync by hand.

## Related pages

- {doc}`howtos`: adding an entity and the other extension recipes.
- {doc}`architecture`: domain model and configuration model diagrams.
- {doc}`workflows/list-view`: how a list view finds its entity class.
- {doc}`/concepts/configuration`: entity types, where configuration meets code.
