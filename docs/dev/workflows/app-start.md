---
examples: demo          # {cfg} names come from the demo's configuration
covers:
  cyrodracs:
    - framework/src/main/java/sciens/cyrodracs/appconfig/EntityTypeRegistry.java
    - framework/src/main/java/sciens/cyrodracs/bootstrap/BootstrapDataSourceConfig.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/AppConfigTypeSeeder.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/AppConfigStore.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/AppConfigTreeBuilder.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/ConfigIntegrityChecker.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/AppConfigChangeService.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/ConfigIssue.java
    - framework/src/main/java/sciens/cyrodracs/graphql/GraphQLSchemaConfig.java
    - framework/src/main/java/sciens/cyrodracs/graphql/GraphQlSourceConfig.java
    - framework/src/main/java/sciens/cyrodracs/graphql/JavaSchemaGenerator.java
    - framework/src/main/java/sciens/cyrodracs/graphql/controller/AppConfigQueryController.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/AppInfo.java
    - framework/src/main/java/sciens/cyrodracs/graphql/controller/AppConfigSchemaController.java
    - framework/src/main/java/sciens/cyrodracs/graphql/controller/AppConfigMutationController.java
    - framework/src/main/java/sciens/cyrodracs/migration/MigrationStartupCheck.java
  cyrodracs_frontend:
    - lib/cyrodracs_app.dart
    - lib/home_page.dart
    - lib/app/app_view.dart
    - lib/app_config_editor/app_config_service.dart
    - lib/core/models/app_config_node.dart
    - lib/core/models/flat_tree.dart
  cyrodracs_demo:
    - src/main/resources/application.properties
    - src/test/resources/application.properties
    - pom.xml
  cyrodracs_demo_frontend:
    - lib/main.dart
  photracs:
    - src/test/resources/application.properties
verified:
  cyrodracs: 89c2759
  cyrodracs_frontend: 82e04a7
  cyrodracs_demo: ba534ed
  cyrodracs_demo_frontend: b985d7b
  photracs: 0449352
---

# App start and configuration loading

cyrodracs is driven by its **configuration** ({cls}`AppConfig`): a tree of
views, forms, entity providers, renderers and expressions stored in the
database. This page follows the start of the backend, from finding the
database to holding the configuration in memory and generating the GraphQL
schema, and then the start of the frontend, up to the moment the view tree
appears on the left of the screen.

*The idea behind it, without code:* {doc}`/concepts/screens-and-navigation`.

How to install and start the parts is described in {doc}`/admin/setup`;
how the configuration is stored in tables is shown in the storage model on
{doc}`../architecture`.

## In short

1. The backend reads the path of a small **bootstrap database** from
   `application.properties`. That database contains one active row with the
   JDBC URL of the real database (in the demo `demo.db`, in photracs
   `appConfig.db`).
2. It makes sure all **configuration types** ({cls}`AppConfigTypeEntity`)
   exist in the database (they describe which kinds of nodes the tree may
   contain), and creates an empty root node if the database is empty.
3. It reads all configuration rows once and builds the **configuration tree**
   as Java objects. The tree stays in memory; it is rebuilt only after a
   change in the configuration editor.
4. It generates the **GraphQL schema** from Java classes plus a hand-written
   list of queries and mutations.
5. The Flutter frontend starts, sends the GraphQL query `appConfig`, turns
   the answer into a tree of nodes and shows the
   {attribute}`viewTree <AppConfig>` part of it as the navigation on the left.

## Sequence diagram

```{uml} ../../diagrams/workflow-app-start.puml
:caption: App start and configuration loading — click to enlarge
:alt: Sequence diagram of the backend start (bootstrap database, type seeding, building the in-memory configuration tree, GraphQL schema generation) and the frontend start (appConfig query, building the view tree)
```

## Step by step

### 1. Finding the database

`application.properties` (of the application, in the demo
`cyrodracs_demo/src/main/resources/`) does not name the database
directly. It holds two settings, both required (they have no default, so a
missing setting stops the start):

| Setting | Meaning |
|---|---|
| `app.bootstrap.path` | File path of the bootstrap database (demo `demoBootstrap.db`, photracs `appConfigBootstrap.db`) |
| `app.default-db.url` | JDBC URL used only when the bootstrap database has to be created |

`BootstrapDataSourceConfig.dataSource()` provides the application's one
`DataSource` (marked `@Primary`, so JPA and all repositories use it):

- `ensureBootstrapDbExists()` checks whether the bootstrap file exists. If
  not, it creates it with the table `APP_CONFIG_DATABASE` and one row with
  code `default`, the URL from `app.default-db.url` and `active = 1`.
- It reads `jdbc_url`, `db_username`, `db_password` and `schema_name` from
  the first row of `APP_CONFIG_DATABASE` with `active = 1`. If there is no
  such row, the start fails with an error.
- It builds a Hikari connection pool for that URL. For SQLite URLs
  (`jdbc:sqlite:…`) the pool is limited to one connection, because SQLite
  allows only one writer at a time.

In the demo's development setup the bootstrap file
`cyrodracs_db/demoBootstrap.db` points to `cyrodracs_db/demo.db`. The tests
do not use it: `TestDatabaseSession` builds a temporary database for them,
in the demo fresh from the dump `db/demo.sql` (`test.db.build` in
`cyrodracs_demo/pom.xml`), in photracs a copy of the UI-test snapshot
`photracs_tests_ui/snapshot/photracs.db` (see {doc}`../testing`).

Hibernate does not touch the tables of the application database
(`spring.jpa.hibernate.ddl-auto=none`): in the demo the structure comes
from the dump plus the framework's `V` scripts, in photracs from the
numbered migration scripts. The demo's tests keep `none` (the dump must
hold every table, `SchemaDriftTest`); photracs' tests use `update` on
their temporary copy.

### 2. Seeding the configuration types

The configuration is stored generically: every node is a row in
`app_config_object` ({cls}`AppConfigObjectEntity`), and its kind is a row in `app_config_type` (for example
`ViewNode`, `ViewNodeLabel`, `DataForm`). The types form their own tree:
each type knows its parent type, the field name it fills in the parent
(`viewTree`, `label`, …), whether it is a collection, whether its value is an
enum, and the Java type behind it.

`AppConfigTypeSeeder.seedIfNeeded()` runs at start (`@PostConstruct`):

- `seedTypes()` calls `ensureType(...)` for every type the framework knows.
  `ensureType` creates a type only if no type with that code exists yet.
- It writes no data: rows such as {attribute}`editable <DataFormElement>`
  come from migration scripts (`V0001__editable_alignment.sql`; see
  {doc}`../howtos`, "Write and apply a database migration"). At the end of
  the start `MigrationStartupCheck` logs whether the database has every
  script of both script folders applied (or a warning, also when a script
  number is found twice).
- `seedDefaultRootIfAbsent()` creates a root node of type {cls}`AppConfig` with
  code `default` if `app_config_object` is completely empty.

The full list of types is generated from `seedTypes()` on
{doc}`/reference/config`.

### 3. Building the configuration tree in memory

{cls}`AppConfigStore` holds the live configuration. Its constructor takes the
seeder as a parameter only to make Spring run the seeder first. Its
`@PostConstruct` method `load()` calls `reload()`, which calls
`AppConfigTreeBuilder.build()` and swaps the result in.

`build()` works in one pass over the data:

- It loads **all** rows of `app_config_object` in id order (the order they
  were created in, which is also the order of form elements, columns and
  views) and groups them by `parent_object_id`.
- The first row without a parent is the root. If there is no row at all,
  the result is `null`.
- `buildAppConfig(root)` walks the children and builds Java objects by type
  code: {cls}`DataForm`, {cls}`EntityProvider`, {cls}`EntityRenderer`,
  {cls}`ViewNode` and {cls}`Expression`. Each builder reads its own children
  the same way. Simple values are child rows too: for a {cls}`ViewNode`, the
  child of type `ViewNodeLabel` holds the {attribute}`label <ViewNode>` in its
  `code` column, the child of type `ViewNodeType` holds the
  {attribute}`type <ViewNode>` in its `enum_value` column. Child view nodes
  are built recursively.
- Finally it checks that every {attribute}`reloadOnChangeOf <DataFormElement>`
  entry of a form element names an existing element of the same form.
- Bad data never stops the start. An unknown enum value, an entity type
  name that {cls}`EntityTypeRegistry` does not know (`UNKNOWN_ENTITY_TYPE`;
  the form, provider or renderer then has none), a row without
  type, a second root or a broken `reloadOnChangeOf` entry is skipped; of
  two entries of one kind with the same code (view codes count across
  the whole tree), the later row wins. Each case is reported as a
  {cls}`ConfigIssue`.

`reload()` then runs {cls}`ConfigIntegrityChecker` on the built tree, which
adds warnings that never block anything (for example references to codes
that do not exist, bindings to unknown attributes, views without a type).
Where it resolves an element's binding it also fills the element's
`options`: a `SELECT` or `RADIO_GROUP` bound to an enum gets the enum's
constants (see {doc}`forms`).
`swap()` makes the result the live configuration, gives it a new
{attribute}`version <AppConfig>` (a start id plus a counter, so it differs
after every change and after a restart), logs every issue as a warning and
keeps the list (`getIssues()`, GraphQL query `configIssues`, shown in the
Admin tab under {ui}`Config issues`).

The result is an {cls}`AppConfig` object with five maps keyed by code:
{attribute}`dataForms <AppConfig>`, {attribute}`entityProviders <AppConfig>`,
{attribute}`entityRenderers <AppConfig>`, {attribute}`viewTree <AppConfig>` and
{attribute}`expressions <AppConfig>`. In the demo's configuration,
{attribute}`viewTree <AppConfig>` holds on its top level the static pages
{cfg}`welcome <ViewNode>` and {cfg}`limits <ViewNode>` and the groups
{cfg}`grpContacts <ViewNode>`, {cfg}`grpEvents <ViewNode>` and
{cfg}`grpMasterData <ViewNode>`; below them are the `ENTITY_LIST` views,
such as {cfg}`contacts <ViewNode>` (label {ui}`All contacts`),
{cfg}`events <ViewNode>` (label {ui}`Events`) and
{cfg}`germanSpeaking <ViewNode>` (label {ui}`German-speaking addresses`).

From now on, requests read the configuration only through
`AppConfigStore.getAppConfig()`, never from the configuration tables. Every
mutation in {cls}`AppConfigMutationController` (adding, changing, copying or
deleting nodes in the configuration editor) runs through
{cls}`AppConfigChangeService`: it writes, builds the whole tree again in the
same transaction, rejects the change if it adds a new problem, and swaps the
new tree in after the commit (see {doc}`config-editor`).

### 4. Generating the GraphQL schema

The backend has no `.graphqls` files. {cls}`GraphQLSchemaConfig` builds the
schema as a string:

- `javaSchemaGenerator()` creates a {cls}`JavaSchemaGenerator` and registers
  the classes that appear in results with `addType(...)`: the configuration
  classes ({cls}`AppConfig`, {cls}`ViewNode`, {cls}`DataForm`, …) and helper
  result classes. No entity class of the application is registered: list
  views, forms and pickers return rows as `JSON`
  (`SchemaFrameworkOnlyTest` checks that the schema names no class of the
  model package; see {doc}`../framework-vs-app`).
- `graphqlSchemaSDL()` calls `generateSDL(QUERY_SDL, MUTATION_SDL,
  INPUT_AND_HELPER_TYPES_SDL)`. The generator reads the getters of each
  registered class by reflection and turns them into GraphQL fields. Classes
  it meets along the way are added automatically, Java enums become GraphQL
  enums, a `Map<String, X>` becomes a list `[X]`, and a plain `Object`
  becomes the scalar `JSON`. Fields named
  `parentObjectId` or `parentTypeId`, fields ending in `NodeId` and fields
  marked `@GraphQLInternal` are left out. The `Query`, `Mutation` and input
  types are hand-written strings in {cls}`GraphQLSchemaConfig` and are appended
  as they are.
- `GraphQlSourceConfig.graphQlSource(...)` parses this string, adds the
  custom scalars `JSON` and `YearMonth` and the wiring of the
  `@QueryMapping`/`@MutationMapping` controllers, and builds the executable
  schema. Because this bean exists, Spring for GraphQL does not look for
  schema files.

The size of the generated schema is logged at start. The schema can be
explored with GraphiQL at `/graphiql`; a snapshot is shown on
{doc}`/reference/graphql`.

Spring decides the order of steps 3 and 4; they do not depend on each other.
When everything is ready, the backend answers GraphQL requests on
`http://localhost:8080/graphql`.

### 5. The frontend starts

The frontend is two repos: the library `cyrodracs_frontend` holds every
screen, the application's web app (in the demo `cyrodracs_demo_frontend`)
only starts it. `main()` in the app's `lib/main.dart` calls
`runCyrodracsApp(fallbackName: 'cyrodracs demo', widgets: demoWidgets)`
(its one registry entry: status dots say "active" or "inactive") from the library
(`lib/cyrodracs_app.dart`), which starts {cls}`CyrodracsApp`; that one
puts the widget registry above the app (the application's, passed as
`widgets:`, or the built-ins; {doc}`/dev/widget-library`) and shows
{cls}`HomePage`. In a UI-test build (`--dart-define=E2E=true`)
`runCyrodracsApp` first switches on Flutter's semantics tree, so the UI
tests can find widgets in the page.
The home page has two tabs, {ui}`App` and {ui}`Admin`; the {ui}`App` tab,
open by default, is {cls}`AppView`. The app bar shows the application's
name: {cls}`HomePage` asks the backend once with `query AppInfo { appInfo
{ name } }` and wraps the page in a `Title`, so the browser tab shows the
name too. The backend answers with the setting `cyrodracs.app.name` from
`application.properties` (`cyrodracs demo` for the demo, `photracs` for
the camera catalog; `cyrodracs` if the setting is missing). Until the
answer arrives the app bar is empty and the browser tab shows the
application's fallback name (`fallbackName`, `cyrodracs demo`); if the
backend cannot be reached, both show the fallback name.

`AppView.initState()` calls `_loadViewTree()`, which calls
`AppConfigService.fetchTree()` (`lib/app_config_editor/app_config_service.dart`).
That method sends

```graphql
query { appConfig { ...AppConfigFields } }
```

to `<backend>/graphql`, without caching (`<backend>` is
`http://localhost:8080` unless the build sets another one, see below). The fragment
`AppConfigFields` in the same file asks for the whole configuration: forms
with their elements, providers with their filter nodes and sort fields,
renderers, the view nodes and the expressions. The view tree and each
filter come as flat lists (`viewNodes`, `filterNodes`; each node with its
`parentId`), so no level is lost; step 6 builds the trees again.

On the backend, `AppConfigQueryController.appConfig()` returns the object
from `AppConfigStore.getAppConfig()`. The maps of {cls}`AppConfig` (and the
{attribute}`elements <DataForm>` of each {cls}`DataForm`) are turned into
lists by {cls}`AppConfigSchemaController`, because the schema declares them as
lists.

### 6. Building the view tree

`AppConfigNode.fromJson(...)` (`lib/core/models/app_config_node.dart`) first
nests the flat lists (`nestByParent` in `lib/core/models/flat_tree.dart`: each
node goes into the `children` of the node its `parentId` names, in list
order), then turns the
JSON into a generic tree of {cls}`AppConfigNode` objects. The root gets five
collection nodes: `dataForms`, `entityProviders`, `entityRenderers`,
`viewTree` and `expressions`. The configuration editor in the {ui}`Admin` tab
works on the same kind of tree (see {doc}`config-editor`).

{cls}`AppView` uses only the `viewTree` collection. `_buildViewDefs(root)`
turns each view node into a {cls}`_ViewDef` with code, label (the configured label, or
the code if there is none), type, form reference, static content, columns
and child views. A view without a type is left out together with its
children (the type is mandatory; the Admin tab lists such views).

`build` then shows a 240-pixel-wide panel on the left. `_buildTreeNodes`
creates one {cls}`_TreeNode` per view, indented by depth; children are shown
only below `GROUP` views. A group shows a folder icon, any other view a
list icon. Groups are always expanded; there is no collapsing. While the
request runs, a progress indicator is shown; if it fails, the error text.

From here, a double-click on an entry opens the view, see
{doc}`list-view`.

## Good to know

- **A wrong database path does not fail the start.** If `app.bootstrap.path`
  points to a missing file, a new bootstrap database is created with the
  default URL. If the JDBC URL points to a missing SQLite file, SQLite
  creates an empty one; Hibernate creates no tables (`ddl-auto=none`), so
  the start then stops with `no such table: app_config_type`, and the
  empty files stay behind: delete them and fix the paths. (With
  `ddl-auto=update`, as in photracs' tests, Hibernate would create the
  tables and the backend would start with an empty configuration.)
- **Existing types are never updated.** `ensureType` only creates missing
  types. If the parent, field name or Java type of an existing type is
  changed in `seedTypes()`, the database keeps the old values until a
  migration script changes the row (see {doc}`../howtos`, "Write and
  apply a database migration").
- **Broken configuration does not stop the backend.** An entry of
  {attribute}`reloadOnChangeOf <DataFormElement>` that names no sibling
  element, an unknown enum value or entity type name, or a duplicate code
  is skipped at start and listed in the Admin tab's {ui}`Config issues`; an
  editor change that would add such a problem is rejected.
- **The view tree has any depth.** GraphQL has no recursive fragments, so
  a nested query would reach only the levels it writes out. The fragment
  `AppConfigFields` therefore asks for the flat list `viewNodes` (every
  view node, a node before its children, each with its `parentId`; the
  same for a provider's `filterNodes`), and `nestByParent`
  (`lib/core/models/flat_tree.dart`) builds the tree that
  `AppConfigNode.fromJson` reads. The demo's test list `tLevel5`
  (`tTests` › `tMenu` › `tLevel2` … `tLevel5`, level six) shows in the
  menu (`AppLoadsTest.deepMenuShowsEveryLevel`). The nested `viewTree`
  is still served, for web apps on library 0.3.0, and deprecated.
- **The view tree is loaded again on every return to the tab.**
  {cls}`AppView` is kept alive while another tab is shown
  (`AutomaticKeepAliveClientMixin`), so open forms and their values stay;
  its semantics are left out meanwhile, so no test IDs of the hidden tab
  remain on the page. When the {ui}`App` tab is selected again
  (`_onTabChanged`), `_loadViewTree` reads the configuration again: views
  added in the config editor appear, and a shown list follows a changed
  configuration. If forms are open and the configuration's
  {attribute}`version <AppConfig>` differs from the one they were built
  from, a notice {ui}`The configuration has changed.` with
  {ui}`Reload form` appears above them; reloading rebuilds the forms and
  keeps the typed values. Opening a form fetches the whole configuration
  each time (`_pushEditor` calls `EntityFormDataSource.loadForms`, which
  calls `fetchTree()`).
- **`*NodeId` fields never reach the frontend.** The configuration classes
  have fields like {attribute}`labelNodeId <ViewNode>` (the id of the row holding a value), and
  `AppConfigNode.fromJson` reads them, but the schema generator leaves out
  every field ending in `NodeId` and the query does not ask for them. They
  are always empty in the frontend.
- **The backend URL is set at build time, not at run time.** All backend
  calls use `backendUrl` from `lib/backend_url.dart`: `http://localhost:8080`,
  or the value of `--dart-define=BACKEND_URL=...` when the app was built.
  {cls}`AppConfigService` still has its own GraphQL client next to the one
  in `lib/graphql_client.dart`.

## Where to look in the code

| What | Where |
|---|---|
| Path of the bootstrap database | the application's `application.properties`, in the demo `cyrodracs_demo/src/main/resources/application.properties` (`app.bootstrap.path`, `app.default-db.url`) |
| Bootstrap database, data source | `BootstrapDataSourceConfig.dataSource`, `ensureBootstrapDbExists` |
| Configuration types, empty root | `AppConfigTypeSeeder.seedTypes`, `seedDefaultRootIfAbsent` |
| Entity types of the application's model package (setting `cyrodracs.app.model-package`; built at start, the backend stops if the package is missing or empty; the services get every entity class from it) | {cls}`EntityTypeRegistry` |
| Configuration in memory, reload | `AppConfigStore.load`, `reload`, `swap`, `getAppConfig`, `getIssues`, `getVersion` |
| Rows → {cls}`AppConfig` objects, load problems | `AppConfigTreeBuilder.build` (`BuildContext`), {cls}`ConfigIssue` |
| Integrity warnings | `ConfigIntegrityChecker.check` |
| Rebuild after editor changes | `AppConfigChangeService.apply`, called by {cls}`AppConfigMutationController` |
| GraphQL schema | `GraphQLSchemaConfig`, `JavaSchemaGenerator.generateSDL`, `GraphQlSourceConfig.graphQlSource` |
| `appConfig` query, maps as lists | `AppConfigQueryController.appConfig`, {cls}`AppConfigSchemaController` |
| Frontend start, tabs | `cyrodracs_demo_frontend/lib/main.dart`, `cyrodracs_frontend/lib/cyrodracs_app.dart` (`runCyrodracsApp`), `lib/home_page.dart` |
| Configuration query and fragment | `cyrodracs_frontend/lib/app_config_editor/app_config_service.dart` (`fetchTree`, `AppConfigFields`) |
| JSON → generic node tree | `cyrodracs_frontend/lib/core/models/app_config_node.dart` (`AppConfigNode.fromJson`), flat lists → trees `lib/core/models/flat_tree.dart` (`nestByParent`) |
| View tree on the left | `cyrodracs_frontend/lib/app/app_view.dart` (`_loadViewTree`, `_buildViewDefs`, `_buildTreeNodes`, `_TreeNode`) |
