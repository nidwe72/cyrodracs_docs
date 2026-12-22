---
covers:
  cyrodracs:
    - framework/src/main/java/sciens/cyrodracs/EnableCyrodracs.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/EntityTypeRegistry.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/AppConfigTypeSeeder.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/AppConfigTreeBuilder.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/DataBindingService.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/value/ValueConverter.java
    - framework/src/main/java/sciens/cyrodracs/graphql/GraphQLSchemaConfig.java
    - framework/src/main/java/sciens/cyrodracs/graphql/controller/DataMutationController.java
    - framework/src/main/java/sciens/cyrodracs/graphql/controller/EntityQueryController.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/AppConfigMutationService.java
    - framework/src/main/java/sciens/cyrodracs/expression/InjectableSourceBuilder.java
    - framework/src/main/java/sciens/cyrodracs/expression/ExpressionTypeResolver.java
    - framework/src/main/java/sciens/cyrodracs/expression/CompileCheckService.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/value/YearMonthConverter.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/value/LocalDateConverter.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/value/LocalTimeConverter.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/value/LocalDateTimeConverter.java
    - pom.xml
    - framework/pom.xml
    - test-support/pom.xml
    - framework/src/main/java/sciens/cyrodracs/graphql/GraphQlSourceConfig.java
    - framework/src/main/java/sciens/cyrodracs/migration/MigrationLedger.java
    - jitpack.yml
  cyrodracs_frontend:
    - lib/app_config_editor/app_config_detail_panel.dart
    - lib/app_config_editor/expression_editor_dialog.dart
    - lib/app/app_view.dart
    - lib/cyrodracs_frontend.dart
    - lib/cyrodracs_app.dart
    - pubspec.yaml
  photracs:
    - src/main/java/photracs/PhotracsApplication.java
    - src/main/java/photracs/model
    - src/main/resources/application.properties
    - src/test/java/photracs/model
    - src/test/java/photracs/guards/PhotoAppDataTest.java
    - pom.xml
    - tools/apply-migrations.sh
    - tools/ensure-framework.sh
    - tools/gate.sh
  photracs_frontend:
    - lib/main.dart
    - pubspec.yaml
    - tools/prepare-build.sh
verified:
  cyrodracs: aad7197
  cyrodracs_frontend: a6e9412
  photracs: fc5a536
  photracs_frontend: 2718df4
---

# Framework vs. application

cyrodracs is a **framework**: lists, forms, filters and expressions are
described by the **configuration** ({cls}`AppConfig`, see
{doc}`/concepts/configuration`) and rendered by generic code. The
**camera catalog** photracs (cameras, lenses, producers, lens mounts) is the
one application built on it today. Each has its own repositories side by
side in one workspace: the framework in `cyrodracs` (backend library),
`cyrodracs_frontend` (Flutter library) and `cyrodracs_docs`, photracs in
`photracs` (backend), `photracs_frontend` (web app), `photracs_tests_ui`
(UI tests) and `photracs_docs`.

This page says which code belongs to which side, lists the few places where
the framework still leans on the camera application, and describes **how an
application plugs into the framework**: what a second application has to
provide.

## In short

- **Framework:** the packages `appconfig`, `expression`, `graphql`,
  `migration`, `bootstrap` and `user` below `sciens.cyrodracs` in the
  backend, with {cls}`EnableCyrodracs` at their root, and the whole Flutter frontend
  (view tree and list views, form renderer, configuration editor).
- **Application:** photracs, in its own Java namespace `photracs`: the boot
  class {cls}`PhotracsApplication`, the JPA entities in `photracs.model`,
  the camera rows in the configuration database, its migration scripts,
  tools and tests. It is a Maven project of its own in its own repository,
  `photracs`; it uses the framework as the installed
  jar, so the framework builds and runs its unit tests without it (its
  Spring tests run in the photracs project, see {doc}`testing`).
- **The coupling:** the configuration names entity types by text, for
  example `CAMERA_LENS_MOUNT`. {cls}`EntityTypeRegistry` finds the entity
  types at start as the JPA entities of the package the setting
  `cyrodracs.app.model-package` names, derives each name from the class
  name, and turns a name into its class for the services; no service loads
  a class by its name, and no framework list names the camera entities.
  The configuration editor gets the names from the registry too (query
  `entityTypeNames`). Expressions import the same package: the setting
  gives the wildcard import ({cls}`InjectableSourceBuilder`), and the
  expression editor shows the import block the backend sends (query
  `expressionImports`). No framework main file names the camera package any
  more: the framework project does not depend on the application, and
  the framework unit test `FrameworkBoundaryTest` also keeps names in
  comments and strings out of framework code and framework unit tests.

## Repos, versions and releases

Seven repos, all public on GitHub, in two families. The **framework**:
`cyrodracs` (the backend library jar with the framework's migration
scripts), `cyrodracs_frontend` (the Flutter library with all screens) and
`cyrodracs_docs`. The **application** photracs: `photracs` (backend, its
migration scripts and tools, the framework's Spring tests),
`photracs_frontend` (the thin web app), `photracs_tests_ui` (UI tests and
their snapshot database) and `photracs_docs`. The databases you work with
(`cyrodracs_db/`) are in no repo. Next to them sit the two repos of the
framework's own small application, the demo app (`cyrodracs_demo`,
`cyrodracs_demo_frontend`, see {doc}`demo-app`), which finds the framework
the same way as photracs; they are not on GitHub yet.

```{uml} ../diagrams/framework-end-state.puml
:caption: Who uses what: release mode (dashed, what is committed) and local mode (solid, your workspace)
:alt: The framework repos cyrodracs and cyrodracs_frontend carry the release tags vX.Y.Z; JitPack builds the backend jar from a pushed tag. In release mode photracs takes the jar from JitPack and photracs_frontend the library at the tag; in local mode the two private switches point them to the framework folders of the workspace.
```

An application finds the framework in one of two ways:

- **Release mode** is what is committed and pushed. `photracs/pom.xml`
  names a released framework, `com.github.nidwe72.cyrodracs:cyrodracs:vX.Y.Z`
  from the repository `https://jitpack.io`, which builds the jars from the
  pushed tag (`cyrodracs/jitpack.yml`); `photracs_frontend/pubspec.yaml`
  names the library `cyrodracs_frontend` at the git tag `vX.Y.Z`, and the
  app's committed `pubspec.lock` fixes every other package. So anybody can
  clone the application alone and build exactly what was tested.
- **Local mode** is your daily work in the workspace. Two git-ignored
  files, the **private switches**, say "use my framework folder instead":
  `photracs/.mvn/maven.config` sets the framework dependency to the jar
  installed from `../cyrodracs` (written by
  `photracs/tools/ensure-framework.sh`), and
  `photracs_frontend/pubspec_overrides.yaml` points the library dependency
  to `../cyrodracs_frontend` (written by
  `photracs_frontend/tools/prepare-build.sh`). Framework and app change
  together, and `photracs/dev-app.sh`, the UI tests and the gate all use
  your latest framework code. The switches are never committed.

**What gets tagged:** only the two framework libraries, `cyrodracs` and
`cyrodracs_frontend`, and always together with the same tag: they have one
version number (`<version>` in `cyrodracs/pom.xml` equals `version:` in
`cyrodracs_frontend/pubspec.yaml`), and a release tags both repos `vX.Y.Z`
even if one did not change. The application repos and the docs get no
tags; the application names the same framework version on both sides,
which the gate checks. Between releases you commit and push framework and
app changes freely: the pushed apps keep naming the last release and keep
building; the gate's release checks stop an app state that would need
unreleased framework code.

How to release: [Release a framework version](howtos.md#release-a-framework-version)
(both libraries, the backend jar, the push order) and
[Release a framework frontend version](howtos.md#release-a-framework-frontend-version)
(the library tag and the app's lock in detail). The decisions behind this
layout and the history of the split are in the spec
`frameworkSeparation.md`.

## What belongs where

### Framework (generic)

| Part | Where | What it does |
|---|---|---|
| Configuration model | `cyrodracs/framework/src/main/java/sciens/cyrodracs/appconfig/` | Java classes of the configuration ({cls}`AppConfig`, {cls}`ViewNode`, {cls}`DataForm`, {cls}`EntityProvider`, …) and their enums |
| Configuration storage | `appconfig/persistence/`, `appconfig/service/AppConfigTypeSeeder.java`, `AppConfigTreeBuilder.java`, `AppConfigMutationService.java`, `AppConfigChangeService.java`, `ConfigIntegrityChecker.java` | Stores the configuration as rows in `app_config_type` / `app_config_object`, builds the in-memory tree ({cls}`AppConfigStore`) and checks it |
| Data services | `appconfig/service/` ({cls}`ViewDataService`, {cls}`GridDataService`, {cls}`FilterExecutor`, {cls}`ColumnRenderer`, {cls}`DataFormSaveService`, {cls}`DataFormPersistenceService`, {cls}`EntitySelectService`, {cls}`PickerCandidatesService`, …) and `appconfig/value/` ({cls}`ValueConverter`, the JPA converters {cls}`YearMonthConverter`, {cls}`LocalDateConverter`, {cls}`LocalTimeConverter` and {cls}`LocalDateTimeConverter`, which store `YearMonth`, `LocalDate`, `LocalTime` and `LocalDateTime` fields as ISO text) | Read, filter, render, save and delete entities of **any** JPA class through the `EntityManager` and the JPA metamodel; the class comes from the configuration |
| Expressions | `cyrodracs/framework/src/main/java/sciens/cyrodracs/expression/` | Compiles and runs injectable Java code with Janino |
| GraphQL | `cyrodracs/framework/src/main/java/sciens/cyrodracs/graphql/` | Schema generation ({cls}`JavaSchemaGenerator`, {cls}`GraphQLSchemaConfig`) and controllers, all generic; the query `appInfo` serves the application's name from the setting `cyrodracs.app.name` |
| Database selection | `cyrodracs/framework/src/main/java/sciens/cyrodracs/bootstrap/` | Reads the active database from `appConfigBootstrap.db` |
| Migrations | `cyrodracs/framework/src/main/java/sciens/cyrodracs/migration/`, `cyrodracs/framework/src/main/resources/db/migrations/`, `cyrodracs/tools/apply-migrations.sh` | The framework's own scripts (configuration kinds only), the runner that applies them together with an application's scripts, and the start check against the ledger ({cls}`MigrationLedger`) |
| Switch-on | `cyrodracs/framework/src/main/java/sciens/cyrodracs/EnableCyrodracs.java` | The annotation an application's boot class carries (see "How an application plugs in") |
| Users | `cyrodracs/framework/src/main/java/sciens/cyrodracs/user/` | Default user |
| Frontend | `cyrodracs_frontend/lib/` | `app/app_view.dart` (view tree, list views, form editing), `basic/form_renderer_view.dart` (form widgets), `app_config_editor/` (configuration editor), `widgets/` (filters, grid) |

### Camera application

| Part | Where |
|---|---|
| Project | `photracs/pom.xml`: Spring Boot application on the framework jar, the release `com.github.nidwe72.cyrodracs:cyrodracs:v0.3.0` from JitPack, for the tests also `cyrodracs-test-support` (locally group `sciens`, installed by `photracs/tools/ensure-framework.sh`, through the ignored switch `photracs/.mvn/maven.config`); builds the runnable jar `photracs/target/photracs-*.jar` |
| Boot class | `photracs/src/main/java/photracs/PhotracsApplication.java`: `@SpringBootApplication` and {cls}`EnableCyrodracs` (see "How an application plugs in" below) |
| JPA entities and repositories | `photracs/src/main/java/photracs/model/` (the model package): {cls}`Camera`, {cls}`CameraProducer`, {cls}`CameraLensMount`, {cls}`CameraLensMount2CameraProducer`, the lens entities {cls}`PhotoEquipmentCompany`, {cls}`CompanyName`, {cls}`CameraLensProducer`, {cls}`CameraLensModel`, {cls}`CameraLensVersion`, {cls}`CameraLens`, {cls}`CameraLensMountGeneration`, {cls}`CameraLensShutterProducer`, {cls}`CameraLensShutter`, {cls}`CameraLensShutterSize`, {cls}`CameraLensShutterOption`, the sources {cls}`Source`, {cls}`SourceKeyHistory`, {cls}`CameraLensMarketPrice`, {cls}`ImageFormat`, {cls}`CameraLensAdapter`, {cls}`CameraLensModelName`, {cls}`CameraLensModelRelation`, {cls}`CompanyRelation`, {cls}`Brand`, {cls}`BrandOwnership`, {cls}`CameraLensModelBuilder`, {cls}`FilterSystem`, {cls}`CameraLensVersionFilterSystem`, {cls}`LensHood`, {cls}`FocusDrive`, {cls}`CameraLensNote` and {cls}`CameraLensPrice`, the constructions {cls}`CameraLensConstruction`, {cls}`CameraLensConstructionType`, {cls}`CameraLensFeature`, {cls}`CameraLensConstructionFeature`, {cls}`Patent`, {cls}`CameraLensConstructionPatent` and {cls}`CameraLensModelConstruction`, the lens setup {cls}`CameraLensSurface`, {cls}`CameraLensAsphericCoefficient`, {cls}`CameraLensZoomPosition` and {cls}`CameraLensZoomGap`, the lines {cls}`CameraLensLine` and {cls}`CameraLensLineMember` (`lenses.md`), their `*Repository` interfaces, the enums {cls}`PhotoEquipmentMarketSegment`, {cls}`CameraLensKind`, {cls}`FocalKind`, {cls}`CameraLensMountKind`, {cls}`Certainty`, {cls}`ApplicationArea`, {cls}`SourceKind`, {cls}`SourceKeyRecordType`, {cls}`CameraLensModelNameKind`, {cls}`CameraLensModelRelationKind`, {cls}`CompanyRelationKind`, {cls}`BrandOwnershipKind`, {cls}`FilterSystemKind`, {cls}`ApertureMechanism`, {cls}`ApertureScale`, {cls}`CameraLensNoteKind`, {cls}`CameraLensModelConstructionKind`, {cls}`CameraLensLineKind` |
| Web app | `photracs_frontend`: `lib/main.dart` (`runCyrodracsApp(fallbackName: 'photracs')`), `web/` (page title and manifest photracs), `pubspec.yaml` with the library dependency on the release tag `v0.3.0`, `tools/prepare-build.sh` (local build on the library's working copy), the smoke test `test/smoke_test.dart` |
| Data and configuration | `cyrodracs_db/appConfig.db`: tables `camera`, `camera_producer`, `camera_lens_mount`, `camera_lens_mount_2_camera_producer`, plus all configuration rows (views such as {cfg}`cameras <ViewNode>`, forms such as {cfg}`camera <DataForm>`, expressions such as {cfg}`cameraMountFilter <Expression>`) |
| Settings, scripts, tools | `photracs/src/main/resources/application.properties` (database paths, `cyrodracs.app.name`, `cyrodracs.app.model-package`), the migration scripts `photracs/src/main/resources/db/migrations-app/`, and `photracs/tools/`: the lens data importer `importer/`, the lens sources `migrations/lenses/`, `config-diff.sh`, `apply-migrations.sh`, `ensure-framework.sh`; `photracs/dev-app.sh` starts the development app |
| Tests | `photracs/src/test/java/photracs/model/` (insert tests, lens data and lens configuration tests, the data fit of the year rules, of the lens model form and of the focal rules of the lens form, a run of every form rule on a stored record; they start {cls}`PhotracsApplication`), `photracs/src/test/java/photracs/PhotracsApplicationTests.java`, the app test `ProducerViewsTest` in `photracs/src/test/java/sciens/cyrodracs/` (the producer views' cameras; it starts the test-only boot class `CyrodracsTestApplication`), the app-side guards in `photracs/src/test/java/photracs/guards/` (what only the photo app has, next to the framework halves in the demo: its 45 entity types, its `A` migration scripts and snapshot ledger, its schema and configuration, its web app's GraphQL documents, and in `PhotoAppDataTest` the camera data the framework tests used to check). The framework's Spring tests (for example `ListFilterAndSortTest`, `EnumValuesServiceTest`, `DeleteGuardTest`) run in the demo app `cyrodracs_demo` since playground phase D7e, see {doc}`demo-app`. The photo app's tests use the camera configuration in a temporary copy of the UI-test snapshot `photracs_tests_ui/snapshot/photracs.db` made for each test run; the UI tests in `photracs_tests_ui` click through the camera screens, with extra test forms and views from `snapshot/test-config.sql` (see {doc}`testing`) |

Application data and framework configuration share one database
(`appConfig.db`): the application's migration scripts create the entity
tables there next to `app_config_type` and `app_config_object` (Hibernate
changes no tables, `spring.jpa.hibernate.ddl-auto=none`).

The frontend contains no camera screens. Everything the user sees in the
tab {ui}`App` comes from the configuration.

## Where the framework hard-codes the camera application

Line numbers refer to the verified commits in the footer.

### Backend

No framework main file names the camera package or a camera class: the
entity types come from {cls}`EntityTypeRegistry`, and the expression imports
from the setting `cyrodracs.app.model-package` ({cls}`InjectableSourceBuilder`,
used by {cls}`InjectableExecutor`, {cls}`CompileCheckService` and
{cls}`ExpressionTypeResolver`; compiled with the model classes' loader).
`FrameworkBoundaryTest` fails when a framework main file names the package,
the application's namespace `photracs` or the model package's former name
`sciens.cyrodracs.camera`, even in a comment.

The GraphQL schema registers no camera entity types: list views, forms and
pickers return rows as `JSON`, and the entity type fields are `String`.
GraphQL enum types follow automatically from the registered classes
({cls}`JavaSchemaGenerator` adds every enum it meets); none of them has camera
names.

Comments in framework code use a neutral example model (books, authors,
publishers) instead of camera classes.

### Frontend

| # | Place | Why it is camera-specific | What a new application has to do |
|---|---|---|---|
| 1 | `lib/app/app_view.dart:655` — `_confirmDelete(id, entity?['name'])` | Not camera code, but a soft assumption all camera list views happen to meet: the delete confirmation shows the row's `name` column and falls back to the id | Nothing required; give list views a column with the {attribute}`key <TableColumn>` `name` to get a readable confirmation |

### Outside the code

| # | Place | What a new application has to do |
|---|---|---|
| 2 | `cyrodracs_db/appConfig.db` and the test database `photracs_tests_ui/snapshot/photracs.db` | Contain the camera tables and the camera configuration. A new application starts with its own database (selected in `appConfigBootstrap.db`); the configuration types are created on startup by {cls}`AppConfigTypeSeeder` |
| 3 | Backend tests in `photracs/src/test/java/sciens/cyrodracs/` | Only the app test `ProducerViewsTest` is left there. The framework's Spring tests used camera entities and camera configuration until they moved to the framework's own small application, the demo app `cyrodracs_demo` (playground phases D6–D7e); a new application needs none of them, only its own tests and, like photracs' `photracs.guards`, checks of what only it has |
| 4 | `photracs_docs/docs/diagrams/domain-entities.puml` (shown on `domainEntities.md`) | Describes the camera entities in the application's docs; a new application draws its own. The list of entity types in {doc}`/reference/config` is generated from the model package |

## How an application plugs in

An application is a Spring Boot program of its own that uses the framework
as a library. It brings its entity classes, its database with its
configuration, and a few settings; the framework brings everything else:
the GraphQL API, the services behind lists, forms and expressions, and the
web app. photracs is built this way; the steps below are what it does.

1. **A Maven project on the framework jar.** The framework repo is a
   Maven reactor: the parent `cyrodracs/pom.xml` (`sciens:cyrodracs-parent`,
   packaging `pom`) carries the one framework version, and its module
   `cyrodracs/framework/` makes a plain library jar, `sciens:cyrodracs`;
   a second module, `cyrodracs/test-support/`, makes
   `sciens:cyrodracs-test-support`, helpers for an application's tests
   (see {doc}`testing`; photracs uses it with test scope); a third,
   `cyrodracs/testkit/`, makes `sciens:cyrodracs-testkit`, the Playwright
   helpers for an application's browser tests (with its own JUnit 5.12.2;
   released from 0.3.0 on, photracs' UI tests use it). `./mvnw install` at
   the repo root puts all of them into the local Maven repository (`~/.m2`). The application's `pom.xml` uses the Spring Boot parent, the
   framework dependency and the Spring Boot plugin, which builds the
   runnable jar (for photracs `photracs/target/photracs-*.jar`). The
   committed dependency is a **released framework version**,
   `com.github.nidwe72.cyrodracs:cyrodracs:vX.Y.Z` (and for the tests
   `com.github.nidwe72.cyrodracs:cyrodracs-test-support:vX.Y.Z`) with the
   repository `https://jitpack.io`, which builds the jars from the
   framework's tag (`cyrodracs/jitpack.yml`; up to v0.1.0 the framework was
   a single jar, `com.github.nidwe72:cyrodracs:vX.Y.Z`); so a clone of the
   application alone builds.
   Group and version are the properties `cyrodracs.groupId` and
   `cyrodracs.version`. For local work the git-ignored
   `photracs/.mvn/maven.config` (the private switch) sets them to the jar
   installed from the framework folder, group `sciens` in the version
   of `cyrodracs/pom.xml`. The application never sees the framework's
   sources, only a jar, so after a framework change the jar is installed
   again first: `photracs/tools/ensure-framework.sh` does that when the
   framework repo changed (its commit, uncommitted edits or new files) and
   writes the switch. The framework version is also the frontend library's
   version, and the app names the same one in its web app's `pubspec.yaml`
   ({doc}`howtos`, "Release a framework version"). One detail: the Spring Boot parent manages its own
   version of the SQLite driver, which would replace the framework's, so
   photracs pins the framework's version (`sqlite-jdbc` 3.47.1.0) in its
   `dependencyManagement`.
2. **A boot class with {cls}`EnableCyrodracs`**, in a package of the
   application's own, for photracs {cls}`PhotracsApplication` in
   `photracs`:

   ```java
   @SpringBootApplication
   @EnableCyrodracs
   public class PhotracsApplication { … }
   ```

   The annotation imports the framework's beans and registers the framework
   package and the model package for JPA and Spring Data, so the
   application needs no `@EntityScan` or `@EnableJpaRepositories` (see
   {doc}`architecture`). The boot class lies above or beside its model
   package, never inside the framework package `sciens.cyrodracs`.
3. **Settings** in its `application.properties`
   (`photracs/src/main/resources/application.properties`):
   - `cyrodracs.app.model-package` (for photracs `photracs.model`) names the
     package whose JPA entities are the entity types, and which every
     expression imports. The backend does not start without it.
   - `cyrodracs.app.name` (`photracs`) is the title the web app shows
     (query `appInfo`).
   - `app.bootstrap.path` and `app.default-db.url` select the database (see
     {doc}`/admin/setup`); the framework has no default for them.
   - `spring.jpa.hibernate.ddl-auto=none` and the SQLite dialect: Hibernate
     never changes the tables, scripts do (step 5).
4. **Entities and repositories** below the model package: each `@Entity`
   class is an entity type, its name derived from the class name (next
   section); no list in the framework has to be extended (see
   {doc}`howtos`, "Add a domain entity"). The application's other Spring
   code (beans, its own services) is ordinary Spring code in its own
   packages; `@SpringBootApplication` scans them.
5. **Migration scripts** in the application's resources folder
   `db/migrations-app/` (`A<nnnn>__<name>.sql` or `.py`, with
   `side: app` in the header). They create the application's tables and
   write its configuration rows (views, forms, expressions). The framework's
   jar brings its own scripts `db/migrations/V<nnnn>__…`, which create only
   configuration kinds; both folders share one number sequence and one
   ledger table, `db_migration`. The framework's runner
   `cyrodracs/tools/apply-migrations.sh` applies them, with the
   application's folder passed as `--app-folder`; photracs wraps that call
   in `photracs/tools/apply-migrations.sh <db>`. At start the backend only
   compares the scripts it finds on its class path (both folders) with the
   ledger and logs `Database migrations: up to date (…)` or a warning (see
   {doc}`howtos`, "Write and apply a database migration").
6. **Tests** with `@SpringBootTest` in the application's packages: they
   find the application's boot class by walking up the packages and run
   against a temporary copy of the application's test database (photracs:
   `TestDatabaseSession` with the UI-test snapshot, see {doc}`testing`).
7. **A thin web app** of its own, a Flutter project on the frontend
   library `cyrodracs_frontend` (for photracs the repo `photracs_frontend`).
   Its `lib/main.dart` only starts the library with the name to show until
   the backend answers:

   ```dart
   import 'package:cyrodracs_frontend/cyrodracs_frontend.dart';

   const fallbackName = 'photracs';

   void main() => runCyrodracsApp(fallbackName: fallbackName);
   ```

   Besides that it holds its `web/` folder (page title, icons, manifest)
   and a smoke test. Its `pubspec.yaml` depends on a **released version**
   of the library, a git tag (`ref: v0.3.0`). For local work an ignored
   `pubspec_overrides.yaml` points the dependency to the library's working
   copy `../cyrodracs_frontend`; `photracs_frontend/tools/prepare-build.sh`
   writes it and copies the library's lock in before a build, and puts
   the app's own lock back afterwards. That lock is committed, resolved
   against the tag, so a fresh clone builds with exactly the tested
   package versions. The gate checks that the app also builds on
   the tag it names (release check, see {doc}`testing`); how to release a
   new library version: {doc}`howtos`, "Release a framework frontend
   version".
8. **Running**: the application's jar is the backend
   (`photracs/dev-app.sh start` builds and starts it with the web app, see
   {doc}`/admin/setup`).

What an application does **not** bring:

- **No GraphQL fields of its own.** The framework writes the `Query` and
  `Mutation` types by hand in {cls}`GraphQLSchemaConfig` (`QUERY_SDL`,
  `MUTATION_SDL`) and builds the schema from them in
  {cls}`GraphQlSourceConfig`; there is no extension point for an
  application to add a query, a mutation or a type. The application's data
  reaches the web app only through the configuration-driven queries
  (`viewData`, `gridData`, `dataFormData`, …), which return rows as `JSON`.
  `SchemaFrameworkOnlyTest` checks that the schema names no class of the
  model package.
- **No screens of its own.** The web app's code is the framework's library
  (`cyrodracs_frontend`); the application's web app only starts it
  (step 7). It shows whatever the configuration describes, and takes the
  application's name (`appInfo`), its entity types (`entityTypeNames`) and
  the expression imports (`expressionImports`) from the backend.
- **No changes to the framework.** The framework project does not depend on
  the application, and `FrameworkBoundaryTest` keeps the application's
  names out of framework code.

## Entity types: generic since the registry

A configured entity type name is checked against {cls}`EntityTypeRegistry`
in three places. While the configuration tree is built,
{cls}`AppConfigTreeBuilder` keeps a name only when the registry knows it;
otherwise it reports `UNKNOWN_ENTITY_TYPE` under {ui}`Config issues` and the
form, provider or renderer has no entity type. Before a change is written,
{cls}`AppConfigMutationService` refuses an unknown name for the types
`DataFormEntityType`, `EntityProviderEntityType` and
`EntityRendererEntityType` (their Java type in {cls}`AppConfigTypeSeeder` is
`java.lang.String`), and the GraphQL answer is a `BAD_REQUEST` error naming
it. The query `bindingProposals` answers an unknown name the same way. A new
application only puts its entities below its model package; the names follow
from the class names (`CameraLensMount2CameraProducer` →
`CAMERA_LENS_MOUNT_2_CAMERA_PRODUCER`), the rule `CompileCheckService`
(`checkEntityTypeMismatch`) relies on when it compares an expression's
`getEditorEntity(…class)` with the expected entity type.

## Good to know

- **There are no camera queries**: the frontend reads and writes all data
  through the configuration-driven queries and mutations. Data rows are deleted only
  through `deleteViewEntity` and `deleteGridEntity`, which refuse a row
  that other rows still reference ({cls}`ReferenceGuard`);
  `deleteGridEntity` also refuses every row of a read-only table.
- **The configuration editor hard-codes the framework's enum values**:
  element types (`_kTypeValues`), view node types, filter operators,
  expression types and injectable base classes are copied from the backend
  enums into the top of `app_config_detail_panel.dart` and must be kept in
  sync by hand. The entity types are not among them: the dropdown
  {ui}`Entity` lists the names the backend's {cls}`EntityTypeRegistry`
  finds (query `entityTypeNames`, alphabetical), and the expression editor
  shows the imports the backend sends (query `expressionImports`), so the
  frontend names no application entity or package. The frontend test
  `test/boundary_test.dart` keeps it that way, and the backend test
  `FrontendOperationsTest` checks every GraphQL document of the frontend
  against the schema (see {doc}`/dev/testing`).

## Related pages

- {doc}`howtos`: adding an entity and the other extension recipes.
- {doc}`architecture`: domain model and configuration model diagrams.
- {doc}`workflows/list-view`: how a list view finds its entity class.
- {doc}`/concepts/configuration`: entity types, where configuration meets code.
