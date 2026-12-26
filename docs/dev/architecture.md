---
examples: demo          # {cfg} names come from the demo's configuration
covers:
  cyrodracs:
    - framework/src/main/java/sciens/cyrodracs/appconfig/AppConfigStore.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/EntityTypeRegistry.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/AppConfigTreeBuilder.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/AppConfigMutationService.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/AppConfigChangeService.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/ConfigIntegrityChecker.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/DataFormSaveService.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/value/ValueConverter.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/ViewDataService.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/FilterExecutor.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/ColumnRenderer.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/DataFormPersistenceService.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/DataFormEvaluationService.java
    - framework/src/main/java/sciens/cyrodracs/expression/ExpressionResolver.java
    - framework/src/main/java/sciens/cyrodracs/expression/InjectableExecutor.java
    - framework/src/main/java/sciens/cyrodracs/graphql/GraphQLSchemaConfig.java
    - framework/src/main/java/sciens/cyrodracs/user/UserSeeder.java
    - framework/src/main/java/sciens/cyrodracs/EnableCyrodracs.java
    - framework/src/main/java/sciens/cyrodracs/CyrodracsConfiguration.java
    - framework/src/main/java/sciens/cyrodracs/CyrodracsPackagesRegistrar.java
  cyrodracs_frontend:
    - lib/cyrodracs_app.dart
    - lib/cyrodracs_frontend.dart
    - lib/widgets/widget_registry.dart
    - lib/app/app_view.dart
    - lib/basic/form_renderer_view.dart
    - lib/basic/entity_form_data_source.dart
    - lib/core/description.dart
    - lib/core/configured_forms.dart
    - lib/widgets/grid/form_grid.dart
    - lib/core/form_controller.dart
    - lib/core/events.dart
    - lib/core/reactions.dart
    - lib/widgets/core_node_scope.dart
    - lib/core/models/app_config_node.dart
    - lib/core/models/editor_stack.dart
    - lib/app_config_editor/app_config_service.dart
    - lib/admin/config_issues_view.dart
  cyrodracs_demo:
    - src/main/java/demo/DemoApplication.java
    - src/main/java/demo/model/Contact.java
    - src/main/java/demo/model/Address.java
    - src/main/java/demo/model/Event.java
    - src/test/java/demo/DemoApplicationTests.java
  photracs:
    - src/main/java/photracs/PhotracsApplication.java
verified:
  cyrodracs: 5350db1
  cyrodracs_frontend: fee6982
  cyrodracs_demo: 83b4efd
  photracs: c676ec0
---

# Architecture: the map

This page is the map of cyrodracs: which parts exist, which of them matter
most, and how they work together. Read the {doc}`/concepts/index` first if
words like *entity provider* or *view node* are still new; this page assumes
them.

## Three kinds of things

Everything in a cyrodracs application belongs to one of three kinds, and the
colours below are used throughout this page:

- **Framework code** (blue): the same for every application. Lists, forms,
  filters, the configuration editor, the GraphQL API.
- **Application code and data** (orange): the entity classes and their
  tables. For the framework's demo app, the contact book
  ({doc}`demo-app`): {cls}`Contact`, {cls}`Address`, {cls}`Event`, … in the
  package `demo.model`, started by its boot class {cls}`DemoApplication`.
  The photo app photracs is built the same way (`photracs.model`,
  {cls}`PhotracsApplication`).
- **Application configuration** (green): rows in the database that describe
  the screens. Changed in the config editor, no programming.

```{uml} ../diagrams/architecture-layers.puml
:caption: The layers of a cyrodracs application, coloured by who owns them. Dashed arrows: where the framework reaches the application's classes through the setting `cyrodracs.app.model-package`. Click to enlarge.
:alt: Layer diagram: the Flutter App tab and Config editor call the GraphQL API; the backend has services, a query engine, expressions and the configuration in memory (framework, blue) and the entity classes (application, orange); the application's database (in the demo demo.db) holds configuration rows (green) and record tables (orange). Two dashed arrows show that the configuration finds the entity types, and the expressions import the entity package, through the setting cyrodracs.app.model-package.
```

The dashed arrows are the two seams to the application's classes. Both go
through one setting, `cyrodracs.app.model-package`: {cls}`EntityTypeRegistry`
finds the entity types in that package, and the expressions import it
({cls}`InjectableSourceBuilder`). Framework code names no application
class; what still leans on an application (databases, tests, diagrams) is
listed in {doc}`framework-vs-app`.

### How the application switches the framework on

The application's boot class carries one annotation next to
`@SpringBootApplication`: {cls}`EnableCyrodracs` (in the demo on
{cls}`DemoApplication` in the package `demo`, in photracs on
{cls}`PhotracsApplication` in the package `photracs`). It imports two things, both handled as the
application's own configuration, so they come before Spring Boot's
auto-configurations and the framework's own `DataSource`
({cls}`BootstrapDataSourceConfig`) and `GraphQlSource`
({cls}`GraphQlSourceConfig`) make Boot's back off:

- {cls}`CyrodracsConfiguration`: a component scan of `sciens.cyrodracs` with
  the exclude filters of `@SpringBootApplication`, plus every
  `@SpringBootConfiguration`, so a boot class inside the framework package is
  not picked up as configuration;
- {cls}`CyrodracsPackagesRegistrar`: registers `sciens.cyrodracs` and the
  package named by `cyrodracs.app.model-package` as auto-configuration
  packages. Boot's JPA entity scan and its repository scan read them, so the
  one setting drives the entities, the repositories, {cls}`EntityTypeRegistry`
  and the expression import; no `@EntityScan` or `@EnableJpaRepositories`.
  A package inside another registered one is left out, because the
  repository scan would find its repositories twice; this includes the boot
  class's own package, which `@SpringBootApplication` registers (in the demo
  `demo` covers the model package `demo.model`, in photracs `photracs`
  covers `photracs.model`). So a boot class must
  not lie inside the framework or model package next to repositories of its
  own.

The demo app `cyrodracs_demo` checks the result in `DemoApplicationTests`
(its boot class): 10 entity types, 3 repositories (all of the framework;
the demo has none of its own), one `DataSource`, one `GraphQlSource`.
photracs' `PhotracsApplicationTests` checks the same with 45 entity types
and 48 repositories (45 of the application, 3 of the framework). The demo
also has `EnableCyrodracsTest` (the framework tests' boot class
`CyrodracsTestApplication` in `sciens.cyrodracs`, with
`@EnableAutoConfiguration` and the annotation, so the framework package is
registered twice) and `EnableCyrodracsAloneTest` (a boot class outside both
packages with only the annotation). Each boot class starts its own Spring
context (about 0.6 s each on top of the first). They run in an
application's repo (they need its database); the framework repo
`cyrodracs` has only unit tests (see {doc}`testing`).

## The concepts and how they connect

```{uml} ../diagrams/concept-map.puml
:caption: The building blocks of the configuration and their relations.
:alt: Concept map: a view node has table columns, shows rows of an entity provider and opens a data form; columns are formatted by an entity renderer; a provider has a filter, which can be computed by an expression, and selects records of an entity type; a data form has form elements, which take choices or rows from providers, are formatted by renderers, can be visible or editable only if an expression says so, and (grid) open another form for adding.
```

Read it as sentences: *a view node shows rows of an entity provider*; *a
form element takes its choices from an entity provider*; *a filter can be
computed by an expression*. The orange box is where configuration meets
code: every provider, renderer and form works with one entity type, and each
entity type stands for one Java entity class (in the demo
{cls}`Contact`, {cls}`Address`, …). For a real configuration drawn the
same way (the concept pages still use the photo app's), see
{doc}`/concepts/configuration`.

## The story: the life of a configuration

An administrator opens the **config editor** and adds a list view, say
{cfg}`germanSpeaking <ViewNode>` ({val}`German-speaking addresses`: the
addresses in Austria, Germany, Switzerland and Liechtenstein; in the demo
under {ui}`Contacts` › {ui}`Filter examples`). The editor sends GraphQL mutations; the backend's
{cls}`AppConfigMutationService` stores each field as a row in the table
`app_config_object`. Each change runs through {cls}`AppConfigChangeService`:
in the same transaction, {cls}`AppConfigTreeBuilder` reads all rows and
assembles a new {cls}`AppConfig` tree. If the change would add a problem
(say, a code that is already taken), it is rolled back and the editor
shows the reason. Otherwise, after the commit, {cls}`AppConfigStore` swaps
the new tree in. From now on every request sees the new view. Problems in
the stored configuration never stop the backend: broken pieces are skipped
and listed, together with the warnings of {cls}`ConfigIntegrityChecker`,
under {ui}`Config issues` in the Admin tab.

A user opens the **App tab**. {cls}`AppView` asks for the configuration and draws
the view tree on the left. The user double-clicks {ui}`German-speaking addresses`. Two
requests go out at once: one asks which filter input fits each column, the
other asks for the first page of rows. On the backend, {cls}`ViewDataService`
looks up the view in memory, finds its entity provider, and hands provider
filter, column filters and sort order to {cls}`FilterExecutor`, which builds a
database query through JPA. For each row and column, {cls}`ColumnRenderer` turns
the value into text — a related country with its entity renderer
{cfg}`countryCaption <EntityRenderer>` (`{{name}} ({{code}})`, for
example "Austria (AT)"). Back in
the browser, the rows become a `TrinaGrid` table.

The user clicks ✎ on a row. {cls}`AppView` opens the view's data form on top of
the list (forms are stacked, see {cls}`EditorStack`). {cls}`FormRendererView` draws one
input per form element and asks the backend which elements are visible and
editable and which choices each selection list offers; expressions are
evaluated here, by {cls}`ExpressionResolver` and {cls}`InjectableExecutor`,
always in a read-only transaction: expressions answer questions and never
change data. When the user clicks *Submit*, all values go to the backend in
one request (of a new record only the fields the user changed: the others
keep the entity's defaults, which the form showed from the start). {cls}`DataFormSaveService` first lets
{cls}`DataFormPersistenceService` run the expressions a save needs, in a
read-only transaction: editability rules (values of fields that are not
editable for this record are dropped), visibility rules (hidden fields are
saved empty), validity rules (a {cls}`ValidityRule` that says no refuses
the save with its message) and the filters of selects (every selected
choice must be allowed). Then it saves the values in one write
transaction, which runs no expressions: it skips fields that are not
editable, converts each value to its attribute's Java type with
{cls}`ValueConverter` and checks mandatory fields (except hidden ones).

That is the whole cycle: **configure → store as rows → build the tree in
memory → show → edit → save**. Each step is explained in detail in one of the
workflows below.

## The workflows in one line each

| Workflow | Read it when you want to know … |
|---|---|
| {doc}`workflows/app-start` | how the backend finds its database and builds the configuration, and how the frontend starts |
| {doc}`workflows/list-view` | how a click on a tree entry becomes a filled table |
| {doc}`workflows/column-filters` | how header filters and sorting become part of the query |
| {doc}`workflows/forms` | how a form is opened, evaluated while editing, and saved |
| {doc}`workflows/expressions` | how code stored in the configuration is compiled and run |
| {doc}`workflows/config-editor` | how the editor changes the configuration and the backend picks it up |

## Which classes matter

The backend has about 120 classes, the frontend about 45 files. You do not
need most of them to understand the system. **Core** classes carry the main
ideas; **supporting** ones do one specific job for a core class;
**infrastructure** wires things together.

### Backend (`sciens.cyrodracs`)

| Tier | Classes | Notes |
|---|---|---|
| **Core: the configuration** | {cls}`AppConfig`, {cls}`ViewNode`, {cls}`TableColumn`, {cls}`EntityProvider`, {cls}`FilterNode`, {cls}`EntityRenderer`, {cls}`DataForm`, {cls}`DataFormElement`, {cls}`Expression`, {cls}`VisibilityRule`, {cls}`EditabilityRule`, {cls}`ValidityRule`, {cls}`ContextBinding` | the building blocks in memory (package `appconfig`) |
| **Core: configuration lifecycle** | {cls}`AppConfigStore`, {cls}`AppConfigTreeBuilder`, {cls}`AppConfigChangeService`, {cls}`EntityTypeRegistry` | load, hold, change and rebuild the tree; {cls}`EntityTypeRegistry` is the seam to the application's entity classes: it finds the entity types in the package named by the setting `cyrodracs.app.model-package`, the services get every entity class from it by the entity type's name, and the tree builder and the configuration changes check stored names against it |
| **Core: runtime** | {cls}`ViewDataService`, {cls}`FilterExecutor`, {cls}`ColumnRenderer`, {cls}`DataFormEvaluationService`, {cls}`DataFormSaveService`, {cls}`DataFormPersistenceService`, {cls}`ExpressionResolver`, {cls}`InjectableExecutor` | lists, queries, display text, form evaluation, saving, expressions |
| **Supporting** | {cls}`GridDataService`, {cls}`GridSurfaceResolver`, {cls}`GridRowCounter`, {cls}`ReferenceGuard`, {cls}`EntitySelectService`, {cls}`PickerCandidatesService`, {cls}`ColumnFilterMetadataService`, {cls}`UserFilterInputs`, {cls}`FilterProjector`, {cls}`EnumValuesService`, {cls}`DataBindingService`, {cls}`PendingDotPathResolverService`, {cls}`EditorEntityBuilder`, {cls}`ValueConverter`, {cls}`FormValues`, {cls}`InjectableSourceBuilder`, {cls}`CompileCheckService`, {cls}`ExpressionTypeResolver`, {cls}`AppConfigMutationService`, {cls}`ConfigIntegrityChecker`, {cls}`ConfigIssue`, {cls}`AppConfigTypeSeeder` | each serves one core class; {cls}`AppConfigTypeSeeder` is where a new configuration field is declared |
| **Infrastructure** | {cls}`EnableCyrodracs` (with {cls}`CyrodracsConfiguration` and {cls}`CyrodracsPackagesRegistrar`: switches the framework on), {cls}`GraphQLSchemaConfig`, {cls}`JavaSchemaGenerator`, {cls}`GraphQlSourceConfig`, the controllers in `graphql/controller`, {cls}`ConfigChangeExceptionResolver`, {cls}`JsonScalar`, {cls}`YearMonthScalar`, {cls}`CorsConfig`, `appconfig/persistence/*`, `appconfig/web/*`, {cls}`BootstrapDataSourceConfig`, {cls}`MigrationLedger` and {cls}`MigrationStartupCheck` (database migrations) | controllers are thin: they only call services |
| **Application** | {cls}`DemoApplication` (package `demo`), package `demo.model` | the boot class; the demo's 10 entity classes (it has no repositories). photracs: {cls}`PhotracsApplication`, `photracs.model` with entity classes and repositories |
| **Not used by the UI** | package `user` (seeds a user table nothing reads yet) | a leftover from early development |

### Frontend (`lib/`)

| Tier | Files | Notes |
|---|---|---|
| **Core** | `app/app_view.dart`, `basic/form_renderer_view.dart`, `widgets/grid/form_grid.dart`, `core/form_controller.dart`, `core/events.dart`, `core/reactions.dart`, `widgets/core_node_scope.dart`, `basic/entity_form_data_source.dart`, `core/description.dart`, `core/configured_forms.dart`, `models/app_config_node.dart`, `models/data_form_element.dart`, `models/editor_stack.dart`, `app_config_editor/app_config_service.dart` | the App tab, the form renderer (it draws a form description) and its table, an open form's state (its controller, owned by its editor frame), the event tree its changes climb (element → form controller → editor frame → app) with the configured reaction to `reloadOnChangeOf`, and its requests (also loading the form), the form descriptions read from the configuration, the configuration model and its loading |
| **Supporting** | `widgets/fields/*`, `widgets/display/*`, `widgets/action_button.dart`, `widgets/filters/*`, `widgets/grid/*`, `models/form_values.dart`, the rest of `app_config_editor/*`, `admin/config_issues_view.dart`, `gallery/*` | the form's field widgets (one file each, on value models), its display widgets (Alert, Badge, Chip, Card, status dot) and its buttons (on action models), filter inputs, the table, comparing form values, the editor's panels, the {ui}`Config issues` list, the widget gallery (sub-tab {ui}`Widgets`) |
| **Infrastructure** | `cyrodracs_app.dart` (`runCyrodracsApp`, called by the application's own `main()` in its web app, e.g. `cyrodracs_demo_frontend`), `cyrodracs_frontend.dart` (public entry, with the widget registry `widgets/widget_registry.dart`; the experimental libraries `widgets.dart` and `core.dart`, {doc}`widget-library`), `home_page.dart`, `admin/admin_tab.dart`, `graphql_client.dart`, `theme/` (the design tokens of `core/tokens.dart` mapped to the theme, `token_theme.dart`) | start-up, the app bar with the application's name (query `appInfo`), the tabs {ui}`App` and {ui}`Admin`, connection, look |

### Not to be confused with

| Name | is not … |
|---|---|
| {cls}`ColumnRenderer` (backend service that produces cell text) | an {cls}`EntityRenderer` (configuration building block with a template) |
| "grid" as in `TrinaGrid` (the table widget of every list) | the `GRID` form element (an embedded table inside a form) |

## Details: the models

The diagrams below show the models completely. They are hand-written from the
code; when a model changes, its diagram is updated in the same piece of work.

### Configuration model

```{uml} ../diagrams/appconfig-model.puml
:caption: All configuration classes and fields (package `sciens.cyrodracs.appconfig`). Click to enlarge.
:alt: Class diagram of the AppConfig tree: data forms, elements, view nodes, entity providers and renderers, expressions
```

### Storage model

The configuration is stored generically in two tables: `app_config_type`
describes which building blocks and fields exist, `app_config_object` holds
one row per node of the tree. The bootstrap database says which database to
use (see {doc}`/admin/setup`).

```{uml} ../diagrams/storage-model.puml
:caption: Configuration storage and bootstrap database
:alt: Table diagram of app_config_type, app_config_object, the migration ledger db_migration and the bootstrap table APP_CONFIG_DATABASE
```

### Application domain

An application's entity classes belong to the application, so their class
diagram lives in the application's docs. The demo's (package `demo.model`)
is on the page "Model" of its docs site `cyrodracs_demo_docs`, drawn from
`cyrodracs_demo_docs/docs/diagrams/demo-model.puml`. photracs' camera
catalog (package `photracs.model`) is shown on its spec `domainEntities.md`
in `photracs_docs`, drawn from
`photracs_docs/docs/diagrams/domain-entities.puml`.
