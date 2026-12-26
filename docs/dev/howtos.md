---
examples: demo          # {cfg} names come from the demo's configuration
covers:
  cyrodracs:
    - pom.xml
    - jitpack.yml
    - framework/src/main/java/sciens/cyrodracs/migration/MigrationLedger.java
    - framework/src/main/java/sciens/cyrodracs/migration/MigrationStartupCheck.java
    - tools/apply-migrations.sh
    - tools/apply_migrations.py
    - framework/src/main/java/sciens/cyrodracs/appconfig/EntityTypeRegistry.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/DataFormElementType.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/InjectableBaseClass.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/EntityOption.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/DataBindingService.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/DataFormPersistenceService.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/DataFormEvaluationService.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/FilterExecutor.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/AppConfigTypeSeeder.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/AppConfigTreeBuilder.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/AppConfigMutationService.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/ConfigIntegrityChecker.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/value/ValueConverter.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/value/YearMonthConverter.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/value/LocalDateConverter.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/value/LocalTimeConverter.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/value/LocalDateTimeConverter.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/DataFormElement.java
    - framework/src/main/java/sciens/cyrodracs/graphql/GraphQLSchemaConfig.java
    - framework/src/main/java/sciens/cyrodracs/graphql/JavaSchemaGenerator.java
    - framework/src/main/java/sciens/cyrodracs/graphql/controller/EntityQueryController.java
    - framework/src/main/java/sciens/cyrodracs/graphql/ConfigChangeExceptionResolver.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/ProviderListPage.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/ProviderListService.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/ProviderListRefusedException.java
    - framework/src/main/java/sciens/cyrodracs/graphql/controller/AppConfigSchemaController.java
    - framework/src/main/java/sciens/cyrodracs/expression/FilterInjectable.java
    - framework/src/main/java/sciens/cyrodracs/expression/BooleanInjectable.java
    - framework/src/main/java/sciens/cyrodracs/expression/InjectableExecutor.java
    - framework/src/main/java/sciens/cyrodracs/expression/ExpressionResolver.java
    - framework/src/main/java/sciens/cyrodracs/expression/InjectableSourceBuilder.java
    - framework/src/main/java/sciens/cyrodracs/expression/ExpressionTypeResolver.java
    - framework/src/main/java/sciens/cyrodracs/expression/CompileCheckService.java
    - framework/src/test/java/sciens/cyrodracs/graphql/SchemaSnapshotTest.java
  cyrodracs_frontend:
    - lib/core/models/data_form_element.dart
    - lib/core/models/app_config_node.dart
    - lib/core/configured_forms.dart
    - lib/core/description.dart
    - test/widgets/form_field_types_test.dart
    - lib/basic/form_renderer_view.dart
    - lib/widgets/widget_registry.dart
    - lib/app/app_view.dart
    - lib/app_config_editor/app_config_detail_panel.dart
    - lib/app_config_editor/app_config_service.dart
    - lib/app_config_editor/expression_editor_dialog.dart
    - pubspec.yaml
  photracs:
    - pom.xml
    - tools/ensure-framework.sh
    - tools/apply-migrations.sh
    - tools/config-diff.sh
    - tools/gate.sh
    - src/test/java/photracs/guards/FrontendOperationsTest.java
  photracs_frontend:
    - pubspec.yaml
    - tools/prepare-build.sh
    - tools/update-lock.sh
  cyrodracs_demo:
    - src/test/java/sciens/cyrodracs/graphql/FrontendOperationsTest.java
    - src/test/java/sciens/cyrodracs/migration/MigrationsAppliedTest.java
    - src/test/java/sciens/cyrodracs/migration/SchemaDriftTest.java
    - src/main/java/demo/model/Address.java
    - src/main/java/demo/model/Contact.java
    - src/main/java/demo/model/Contact2Tag.java
    - src/main/java/demo/model/Employment.java
    - src/main/java/demo/model/Event.java
    - src/main/java/demo/model/Registration.java
    - src/main/resources/application.properties
    - db/demo-db.sh
    - tools/ensure-framework.sh
    - dev-app.sh
verified:
  cyrodracs: 5350db1
  cyrodracs_frontend: fee6982
  photracs: c676ec0
  photracs_frontend: 7a1f15c
  cyrodracs_demo: 83b4efd
---

# How-to guides

Recipes for extending the framework: a new domain entity, a new form element
type, a new configuration field, a new GraphQL query and a new expression
base class; then how to write a database migration and how to release a
framework version (backend and frontend library together). Each recipe lists
the files to change, in order. Paths are relative to the backend repository
`cyrodracs/` (framework Java code under `src/main/java/sciens/cyrodracs/`)
or the frontend repository `cyrodracs_frontend/`. The examples come from
the framework's demo app, the contact book, a Maven project of its own in
`cyrodracs_demo/` with its Java code under `cyrodracs_demo/src/main/java/demo/`
({doc}`demo-app`); the photo app `photracs/` is built the same way. After a
framework change an application sees it once the framework jar is installed
again (`cyrodracs_demo/tools/ensure-framework.sh`, in photracs
`photracs/tools/ensure-framework.sh`; the gates, the UI-test runners and the
`dev-app.sh` scripts do that themselves; see {doc}`testing`). Locally the app always uses the framework folders through
two private switches; what is committed names a released framework version
(below, "Release a framework version").

Some steps exist only because the framework still leans on an
application in a few places; {doc}`framework-vs-app` lists them all. The
ideas behind the recipes (entity types, providers, forms, expressions) are
explained in the {doc}`/concepts/index`.

**Reference pages update themselves.** The pages under {doc}`/reference/index`
read enum values, configuration types and the GraphQL schema from the code
on every docs build. Two things still need a hand:

- Every new enum value needs an explanation in
  `cyrodracs_docs/docs/reference/descriptions.yaml`. `cyrodracs_docs/build.sh check`
  lists values without one as MISSING.
- The GraphQL schema on {doc}`/reference/graphql` is a snapshot. After
  **any** change that affects the schema (a query, a type, but also a new
  value of an enum the schema uses, such as {cls}`DataFormElementType` or
  {cls}`InjectableBaseClass`), run
  `cyrodracs_docs/build.sh schema` and commit the new
  `docs/reference/_generated/schema.graphqls`.

## Add a domain entity

A **domain entity** is a JPA entity whose rows the application shows and
edits, like {cls}`Contact` or {cls}`Address` in the demo. The framework reads and
writes it generically through the JPA `EntityManager`; it only needs to know
that the class exists. How the configuration refers to it, by an entity
type: {doc}`/concepts/configuration`.

### 1. Write the JPA entity

Put the class in the application's model package (setting
`cyrodracs.app.model-package`, in the demo `demo.model`) or below it:
{cls}`EnableCyrodracs` registers that package for Spring Boot's JPA entity
scan and repository scan, and {cls}`EntityTypeRegistry` finds the entity
types there. For example next to the demo's entities in
`cyrodracs_demo/src/main/java/demo/model/`; `Address.java` there is a good
model (shortened):

```java
@Entity
@Table(name = "ADDRESS")
public class Address {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @ManyToOne
    @JoinColumn(name = "contact_id")
    private Contact contact;

    @Column(name = "city")
    private String city;

    @ManyToOne
    @JoinColumn(name = "country_id")
    private Country country;

    // getters and setters for every field
}
```

What the framework relies on:

- **A `Long` id named `id` with `getId()`.** Services read it by reflection
  (`getMethod("getId")` in {cls}`ColumnRenderer`, {cls}`DataFormPersistenceService`,
  {cls}`EntitySelectService`, {cls}`PickerCandidatesService`) and by field name in
  {cls}`PendingDotPathResolverService`.
- **A public getter and setter per field.** Forms read and write values
  through `get<Field>` / `set<Field>` (`DataFormPersistenceService.getProperty`
  and `setProperty`); list columns use the getters ({cls}`ColumnRenderer`).
- **Relations as `@ManyToOne`.** These become entity pickers in forms
  (`ENTITY_SELECT`) and can be followed in column paths such as
  {attribute}`series.organiser <Event>` (column {ui}`Organiser` of the
  view {cfg}`events <ViewNode>`; see {doc}`/concepts/related-data`).
- **`YearMonth` fields** need `@Convert(converter = YearMonthConverter.class)`
  (the framework's converter {cls}`YearMonthConverter` in
  `sciens.cyrodracs.appconfig.value` stores the month as `"yyyy-MM"` text;
  in the demo {attribute}`fromMonth <Employment>` and
  {attribute}`toMonth <Employment>`).
- **Dates and clock times** (`LocalDate`, `LocalTime`, `LocalDateTime`)
  are stored as ISO text through the converters of the same package, each
  named in an explicit `@Convert`: {cls}`LocalDateConverter` writes
  `1990-04-01` ({attribute}`birthDate <Contact>`), {cls}`LocalTimeConverter`
  `18:30` ({attribute}`startTime <Event>`; with seconds only when
  they are not zero), {cls}`LocalDateTimeConverter` `2026-06-01T18:30:00`
  ({attribute}`createdAt <Contact>`, {attribute}`registeredAt <Registration>`;
  always with `T` and seconds). List filters compare the stored text
  (the filter value goes through the same converter), so ISO text of one
  form sorts and filters like the dates. Text written into the database by
  hand must have the same form: a blank instead of the `T`
  (`2026-06-01 18:30`) cannot be read. `Instant` and zoned date-times
  have no converter.
- **Unique rules** are checked before a save, so a duplicate gets
  "Duplicate: an entry with the same … already exists" instead of the
  database's error: every `@Table(uniqueConstraints = …)`, every
  `@Table(indexes = @Index(…, unique = true))` and every
  `@Column(unique = true)`. A rule names database columns; the check maps
  them to attributes through Hibernate's metamodel, so default column
  names work ({cls}`EventSeries`: `organiser_id, name` without explicit
  names; {cls}`Registration`: a unique index). A rule whose column no
  attribute maps is listed under {ui}`Config issues`
  (`UNIQUE_RULE_UNMAPPED`) and left to the database.
- **Decimals** (`BigDecimal`) keep their column's scale: SQLite stores
  12.50 as the number 12.5, and the framework gives the value its scale
  back when it loads the record (`@Column(scale = …)`, else 2; the demo's
  {attribute}`price <Event>`). Forms and lists get it as text, `12.50`.

The backend does not create tables in the development database
(`spring.jpa.hibernate.ddl-auto=none`), so the table has to come from the
application's database source:

- **In the demo** the database is the dump `cyrodracs_demo/db/demo.sql`.
  `db/demo-db.sh add-column` takes a new entity or attribute into it: it
  builds a temporary database from the dump, starts the demo backend on it
  once with `ddl-auto=update` (Hibernate adds the tables and columns),
  adds the unique indexes Hibernate's update does not create in SQLite,
  and shows the new dump to keep or drop. Then `cyrodracs_demo/dev-app.sh
  reset` rebuilds the dev database from it. The tests build their database
  from the dump too, with `ddl-auto=none`; the demo's `SchemaDriftTest`
  fails when a mapped table, column or index is missing in it.
- **In photracs** the table comes from a migration script of the
  application (see "Write and apply a database migration" below), applied
  to the development database and the snapshot. Its backend tests run on a
  fresh temporary copy of the UI-test snapshot
  `photracs_tests_ui/snapshot/photracs.db` (see {doc}`testing`) with
  `ddl-auto=update`, so there a missing table would be created on every
  test run; its `SchemaDriftTest` then fails, because the snapshot lacks
  it.

A Spring Data repository is optional: the framework does not use
repositories, and the demo has none.

### 2. Its entity type follows from the class (nothing to register)

The configuration refers to an entity by its **entity type**, a name stored
as text ({attribute}`entity <DataForm>`,
{attribute}`entityType <EntityProvider>`,
{attribute}`entityType <EntityRenderer>`). There is no list of entity types
to extend: {cls}`EntityTypeRegistry` finds every JPA entity in the package
named by the setting `cyrodracs.app.model-package` (sub-packages included)
when the backend starts, and derives the name from the class's simple name:
upper case, with an underscore between a lower-case letter or digit and an
upper-case letter, and between a letter and a digit
({cls}`Contact2Tag` → `CONTACT_2_TAG`, {cls}`EventSeries` → `EVENT_SERIES`).
The services get the class for a name from the registry, never by loading a
class name. `CompileCheckService.toPascalCase` turns the name back into the
class name when it checks expression code.

Give the class a `@Table` name equal to that derived name;
`EntityTypeRegistryTest` fails for an entity whose table is named otherwise.
An entity class outside the model package is unknown to the registry: a
configuration naming its entity type is listed under {ui}`Config issues` as
`UNKNOWN_ENTITY_TYPE` (the form, list or table has no entity type), and the
configuration editor refuses to store such a name.

### 3. The configuration editor offers it by itself

Nothing to do in the frontend: the editor's dropdown {ui}`Entity` asks the
backend for the entity type names (query `entityTypeNames`, answered by
{cls}`EntityTypeRegistry`, alphabetical) and lists the new entity type after
the next backend start and a reload of the web app.

### 4. If the entity is in a new package: expression imports

The new package must lie below the package named by
`cyrodracs.app.model-package` (or the setting must be changed), otherwise
{cls}`EntityTypeRegistry` does not find the class.

Expressions import the model package itself with a wildcard
({cls}`InjectableSourceBuilder` takes it from the same setting), so an entity
directly in that package needs nothing. Classes in a sub-package are not
imported: expressions name them with their full class name. The expression
editor shows the imports the backend sends (query `expressionImports`).

### 5. Update the docs

- Add it to the class diagram in the application's docs: for the demo
  `cyrodracs_demo_docs/docs/diagrams/demo-model.puml` (shown on its page
  "Model"), for photracs `photracs_docs/docs/diagrams/domain-entities.puml`
  (shown on its spec `domainEntities.md`).
- Nothing else: the list of entity types in {doc}`/reference/config` is
  generated from the model package on every docs build, and the GraphQL
  schema does not list entity types (the fields are `String`).

### What you do not need

- **No GraphQL registration.** List views, embedded grids, forms and pickers
  send entity data as `JSON` (`viewData`, `gridData`, `dataFormData`).
  Only register the class in {cls}`GraphQLSchemaConfig`
  if you add a query that returns the entity itself (see
  [Add a GraphQL query](#add-a-graphql-query)).
- **No delete mutation.** List views delete through `deleteViewEntity`,
  embedded grids through `deleteGridEntity`. Both refuse a row that other
  rows still reference ({cls}`ReferenceGuard` finds every `@ManyToOne` and
  `@OneToOne` attribute pointing at the entity's class), so a new
  entity is protected without extra code. `deleteGridEntity` also refuses
  any row of a read-only table (a `GRID` that is not editable).

### Then: configure it

Everything visible is configuration, done in the configuration editor (see
{doc}`/admin/tutorial`; the building blocks are explained in
{doc}`/concepts/showing-data` and {doc}`/concepts/building-a-form`). For the
address, the demo's configuration has for example:

- an **entity provider** {cfg}`allAddresses <EntityProvider>` with
  entity type `ADDRESS`, sorted by {attribute}`city <Address>`,
- an **entity renderer** {cfg}`addressCaption <EntityRenderer>`
  for `ADDRESS` with the template
  {val}`{{street}}, {{postalCode}} {{city}}{{#country}} ({{country.code}}){{/country}}{{^country}} (no country){{/country}}`
  (a section for an address with a country, an inverted section for one
  without),
- a **data form** {cfg}`addressForm <DataForm>` with entity `ADDRESS`.

## Add a form element type

A **form element type** ({cls}`DataFormElementType`) decides which input a
data form shows, for example `RATING` or `DATE_PICKER__YEAR_MONTH`. It is
the field {attribute}`type <DataFormElement>` of a form element (see
{doc}`/concepts/building-a-form`), stored as an enum value in the
configuration; no database change is needed.

1. **Backend enum.** Add the constant to `appconfig/DataFormElementType.java`.
   {cls}`AppConfigTreeBuilder` reads it with `ctx.enumOf(DataFormElementType.class, …)`,
   so the configuration can use it immediately. (A stored value that is no
   constant is skipped and listed under {ui}`Config issues` in the Admin tab.)
2. **Frontend enum.** Add the camelCase name to `enum DataFormElementType` in
   `lib/core/models/data_form_element.dart`. The frontend converts the backend
   name with `screamingToCamelCase` in the same file: lower case, then every
   `_` starts a new capitalised word, empty parts are dropped
   (`DATE_PICKER__YEAR_MONTH` → `datePickerYearMonth`).
   `DataFormElement.resolveType` uses it for every form; a name the
   frontend does not know is shown as a placeholder with the error text
   {ui}`Unknown element type '…': check the configuration` instead of a field.
3. **Widget.** In `lib/basic/form_renderer_view.dart`, `_buildFieldWidget`
   has a `switch (e.type)` that returns one widget per type. The switch has
   no default branch, so Dart refuses to compile until the new type has a
   case. Write the widget as a public class in its own file in
   `lib/widgets/fields/`, like {cls}`RatingField` or {cls}`YearMonthField`:
   it extends {cls}`FieldWidget` with a value model and a label, shows the
   model's value when it is built and writes every change with `write`.
   The case builds it on `_model(e, …)`, a view of the record's field
   whose writes call `_updateValue(e.key, v)` (this also sends the event
   {cls}`ValueChanged`, on which {attribute}`reloadOnChangeOf <DataFormElement>`
   reacts, feeds the "unsaved changes" check and draws the field again;
   the widget is drawn again only for its own changes, so it must not
   read other fields' values while it is built). The widget names parts of itself only through
   `partTestId` from the base ID the case passes, takes colours only from
   {cls}`FieldColors`, the helper over the design tokens (a test fails on
   a colour named in `lib/widgets/fields/`, `lib/widgets/display/`, in the files directly in
   `lib/widgets/` or in the form grid; a new colour becomes a role in
   {cls}`ColorTokens` and a getter of {cls}`FieldColors`), and gets one widget test in
   `test/widgets/fields/` (value in, value out, focus, read-only, message)
   and an entry in the widget gallery (`lib/gallery/widget_gallery.dart`)
   with its golden picture (written with `flutter test --update-goldens
   test/goldens/`, see the Developer Guide's testing page).
   Dates and times are sent as ISO text. Fields that are
   not editable are drawn by the shared read-only branch above the switch
   (value as text with a lock), not by the widget.
4. **Initial value (optional).** A new record starts with the entity's
   defaults (query `dataFormDefaults`); a field without one is `null`.
   Only a type whose value must never be `null` gets a start value in the
   `switch (e.type)` in `initState` of the same file (today
   `checkboxGroup` and `multiSelect` start as an empty list). A widget
   shows `null` its own way (a checkbox unticked, a rating without a star)
   but must not report a value until the user changes it: for a new
   record only touched fields are sent.
5. **A type without its own value (optional).** Like `GRID`, such a type must
   never be written: exclude it in `DataFormElement.canWrite()`
   (`appconfig/DataFormElement.java`) and in `isWritable`
   (`lib/core/models/data_form_element.dart`), the same rule on both sides.
   A display type (one that only shows its value, like `ALERT` or `BADGE`)
   is added to `DataFormElementType.display()` and to
   `displayElementTypes` instead: that excludes it from writing and lets
   the renderer draw it before the read-only branch through the widget
   registry ({doc}`widget-library`): its widget, in
   `lib/widgets/display/` on {cls}`DisplayWidget` (value model, renderer,
   tone), is a built-in of {cls}`WidgetRegistry`, an arm of the switch in
   `_displayWidget` in `lib/widgets/widget_registry.dart`; add it to
   `ScreenConfig.DISPLAY_TYPES` of the testkit so the walk-through neither
   fills it nor expects it unlocked.
6. **Configuration editor.** Add the backend name to `_kTypeValues` in
   `lib/app_config_editor/app_config_detail_panel.dart`; it feeds the
   dropdown {ui}`Type` of form elements.
7. **Binding suggestion (optional).** `TYPE_TO_ELEMENT` in
   `appconfig/service/DataBindingService.java` decides which element type
   the editor suggests for a Java field type when you pick a binding
   ({attribute}`dataBinding <DataFormElement>`).
8. **Saving (only for a new value type).** Form values arrive as JSON and are
   converted to the attribute's Java type by `ValueConverter.convert`
   (`appconfig/value/ValueConverter.java`), the one converter used for
   saving forms, for the record an expression sees and for filter values.
   It handles text, whole and decimal numbers (`Long`, `Integer`, `Short`,
   `BigInteger`, `Double`, `Float`, `BigDecimal`), `Boolean`, enums,
   `YearMonth`, `LocalDate`, `java.sql.Date`, `LocalTime`, `LocalDateTime`,
   `OffsetDateTime` and `Instant`; related entities are set by id. A widget
   that sends another type needs a branch there (and a case in
   `ValueConverterTest`).
9. **Widget test.** Add the camelCase name to `simpleTypes` in
   `test/widgets/form_field_types_test.dart`, which renders every type in a
   form without a backend (see {doc}`testing`).
10. **Docs.** Add the value with a one-line explanation to the
   `DataFormElementType` block in `cyrodracs_docs/docs/reference/descriptions.yaml`,
   and run `cyrodracs_docs/build.sh schema`. The table on
   {doc}`/reference/element-types` shows the new value and its widget
   automatically (read from the renderer's switch and the registry's
   built-ins); it shows **not rendered** if step 3 (or 5) is missing.
11. **Walk-through value.** The UI tests' walk-through fills every field of
   a new record by type (`FieldValues.fill` in
   `cyrodracs/testkit/src/main/java/cyrodracs/testkit/FieldValues.java`);
   a type without a case there fails with "no value for element type". Add
   what a user would type, e.g. the current year for `YEAR_PICKER`.

When a value rule ({cls}`ValidityRule`) is checked depends on how the
widget changes the value: `_updateValue(e.key, v)` checks a type listed in
`_checkedOnChange` at once and a typed value when the element is left. A
widget with its own buttons can say how the value changed: it writes
`write(v, how: ChangedBy.pick)`, which reaches
`_updateValue(e.key, v, how: ChangedBy.pick)` and checks at once (the year
grid), `ChangedBy.step` 300 ms after the last click (the year picker's
arrows, {cls}`YearPickerField`).

If the element needs its own settings (like
{attribute}`entityProviderRef <DataFormElement>` and
{attribute}`entityRendererRef <DataFormElement>` of `ENTITY_SELECT`, see
{doc}`/concepts/related-data`), that is a new configuration field, see the
next recipe.

## Add a configuration field

A **configuration field** is a value of a building block, such as
{attribute}`mandatory <DataFormElement>` or
{attribute}`editable <DataFormElement>`. It is stored as a child row of the
building block's row, with its own configuration type (see the storage
model on {doc}`architecture`). The real example below is
{attribute}`editable <DataFormElement>`, configuration type `Editable`.

1. **Configuration type.** Declare it in `AppConfigTypeSeeder.seedTypes()`
   with `ensureType(code, parentType, fieldName, collection, enumType,
   javaType)`:

   ```java
   ensureType("Editable", dataFormElementType, "editable", false, false,
           "java.lang.Boolean");
   ```

   `ensureType` only creates missing types; it never changes an existing
   one. The list on {doc}`/reference/config` is generated from this method.
2. **Type row and existing rows: a migration script.** The seeder only
   makes sure the type exists; add the same type row to both databases
   with a script (see "Write and apply a database migration", here
   `V0001__editable_alignment.sql`), or `SeederTypesMatchSnapshotTest`
   fails. If existing building blocks need an explicit value, the same
   script adds those rows, found by code. The seeder never writes data.
3. **Model field.** Add the field, with getter and setter, to the class in
   `appconfig/` (here `editable` and `editableNodeId` on
   {cls}`DataFormElement`). The GraphQL type is generated from the getters;
   fields ending in `NodeId` are left out.
4. **Reading.** Add a branch for the type code to the matching
   `build…` method of {cls}`AppConfigTreeBuilder` (here
   `buildDataFormElement`). Read enum values with `ctx.enumOf(...)`, so a
   wrong value is skipped and reported instead of stopping the backend.
5. **Checks (optional).** If the field names another building block, add a
   check to `ConfigIntegrityChecker.checkReferences` (as for the
   editability expression), so a dangling reference shows up under
   {ui}`Config issues`. A single-value field stored twice is found
   generically.
6. **Frontend model.** Add the field to the fragment `AppConfigFields` in
   `lib/app_config_editor/app_config_service.dart` (a field of a view node
   or a filter node goes into the flat lists `viewNodes { … }` or
   `filterNodes { … }`, which hold every level), read it in
   `AppConfigNode.fromJson` (`lib/core/models/app_config_node.dart`) and, if
   forms need it, pass it on in `ConfiguredForms`
   (`lib/core/configured_forms.dart`) to the form's
   {cls}`ElementDescription` (`lib/core/description.dart`, which also lists
   it in `toJson`/`fromJson` and maps it from and to the Flutter
   {cls}`DataFormElement`).
7. **Configuration editor.** In `lib/app_config_editor/app_config_detail_panel.dart`,
   add an input to the node's edit view and, in `_onSave`, one entry for
   the `setChildValues` call, for example
   `ChildValueInput.text('Editable', _editable ? 'true' : 'false')`. The
   backend (`AppConfigMutationService.setChildValues`) updates the child
   row of that type, creates it, or deletes it when the value is empty; a
   type path such as `EditabilityRule/EditabilityExpressionRef` reaches a
   child's child. A sort field's form is written in code instead: add an
   element to `ConfigForms.sortField` (`lib/core/config_forms.dart`) and
   its value and change to `SortFieldMapping`
   (`lib/app_config_editor/config_node_data_source.dart`).
8. **Docs.** Run `cyrodracs_docs/build.sh schema` (the field is part of the
   schema).

## Add a GraphQL query

The schema is not a `.graphqls` file. {cls}`GraphQLSchemaConfig` builds it at
startup: object types are generated from Java classes by
{cls}`JavaSchemaGenerator`, while `Query`, `Mutation` and input types are
hand-written SDL strings in the same class. The generic list query
`providerList` (a list asked by provider and renderer code, with search
and page) is a compact real example.

1. **Declare the query** in `QUERY_SDL` in `graphql/GraphQLSchemaConfig.java`:

   ```text
   providerList(input: ProviderListInput!): ProviderListPage!
   ```

   Input types (here `ProviderListInput` with `provider`, `renderer`,
   `search`, `page`, `size`) and result types that are not Java classes
   (for example `PagedResult`, `EvaluateResult`) go into
   `INPUT_AND_HELPER_TYPES_SDL`.
   A mutation goes into `MUTATION_SDL`.

2. **Register the result class** in `javaSchemaGenerator()` of the same file:

   ```java
   gen.addType(ProviderListPage.class);
   ```

   {cls}`JavaSchemaGenerator` turns every public getter into a field and
   discovers referenced classes and enums by itself, so only the root type
   needs `addType`. `String`, `Integer`/`Long` (→ `Int`), `Boolean`,
   `Double`/`Float` (→ `Float`) and `YearMonth` are scalars; `List<X>`
   becomes `[X]`, `Map<String, Object>` and a plain `Object` become `JSON`. Fields whose name
   ends in `NodeId` are left out. Java records are supported (their
   components become fields).

3. **Implement it** in a `@Controller` in `graphql/controller/` with a
   `@QueryMapping` method of the same name. Arguments use `@Argument`; the
   real one is in {cls}`EntityQueryController`:

   ```java
   @QueryMapping
   public ProviderListPage providerList(@Argument Map<String, Object> input) {
       return providerLists.list((String) input.get("provider"), (String) input.get("renderer"),
               (String) input.get("search"), (Integer) input.get("page"), (Integer) input.get("size"));
   }
   ```

   An input object arrives as `@Argument Map<String, Object> input`; some
   controllers return a `Map` for helper result types (for example
   `ViewQueryController.gridData`). An argument the query refuses is best
   thrown as its own exception that {cls}`ConfigChangeExceptionResolver`
   sends as a `BAD_REQUEST` error with a readable message (here
   {cls}`ProviderListRefusedException`).

4. **Map-valued fields.** A getter returning `Map<String, X>` is declared as
   `[X]` in the schema, but Spring's default data fetcher would return the
   map itself. Add a `@SchemaMapping` that returns the values, as
   {cls}`AppConfigSchemaController` does for {attribute}`dataForms <AppConfig>` and others.

5. **Call it from Flutter.** Queries are plain strings sent with the shared
   client from `lib/graphql_client.dart`; `fetchProviderList` in
   `lib/app_config_editor/app_config_service.dart` sends the operation
   `ProviderList`. Pass values as GraphQL variables, not as Dart
   interpolations: the backend test `FrontendOperationsTest` validates
   every document in the frontend against the schema and counts them (the
   library's in the demo `cyrodracs_demo`, a web app's own in its
   application, e.g. photracs' guard in `photracs.guards`), so
   raise its `EXPECTED_DOCUMENTS` by one (see {doc}`/dev/testing`,
   "Contract tests between frontend and backend").

6. **Docs.** Run `cyrodracs_docs/build.sh schema`. It runs the backend test
   `SchemaSnapshotTest`, writes `docs/reference/_generated/schema.graphqls`
   and marks {doc}`/reference/graphql` as verified. Commit the snapshot.

GraphiQL at `http://localhost:8091/graphiql` shows the live schema while the
demo's backend started with `cyrodracs_demo/dev-app.sh` is running (photracs'
`photracs/dev-app.sh`: `http://localhost:8090/graphiql`).

## Add an expression base class

An **injectable expression** ({cls}`Expression`) is Java code in the
configuration that extends one of the base classes listed in
{cls}`InjectableBaseClass` (`SCALAR_VALUE`, `BOOLEAN_VALUE`, `LIST_VALUE`,
`FILTER`); the expression names it in {attribute}`baseClass <Expression>`.
What expressions are for: {doc}`/concepts/dynamic-forms`. How they are
compiled and run: {doc}`workflows/expressions`.

1. **Write the base class** in the package `sciens.cyrodracs.expression`,
   following {cls}`BooleanInjectable` or {cls}`FilterInjectable`:

   ```java
   public abstract class BooleanInjectable implements IInjectable {
       private InjectionContext injectionContext;
       private Boolean result;

       public abstract void execute();

       final void setInjectionContext(InjectionContext ctx) { this.injectionContext = ctx; }
       protected InjectionContext getInjectionContext() { return injectionContext; }
       protected void setResult(boolean value) { this.result = value; }
       public final Boolean getResult() { return result; }
   }
   ```

   It must be in this package: `setInjectionContext` is package-private and
   is called by {cls}`InjectableExecutor`. Helper methods for expression authors
   go here too ({cls}`FilterInjectable` has `comparison`, `and`, `or`, `in`,
   `isNull`, `isNotNull`).

2. **Register it** with its fully qualified name in
   `appconfig/InjectableBaseClass.java`:

   ```java
   BOOLEAN_VALUE("sciens.cyrodracs.expression.BooleanInjectable"),
   ```

   {cls}`InjectableSourceBuilder` uses `getFqcn()` for the `extends` clause, so
   compiling and the editor's compile check work from here on.

3. **Inject the context** in `InjectableExecutor.injectContext`, which has
   one `instanceof` branch per base class. Without a branch the expression
   runs with `getInjectionContext()` returning `null`.

4. **Return the result.** Either add the class to
   `InjectableExecutor.executeAndExtractString` (then it works wherever a
   text value is resolved through `ExpressionResolver.resolve`, for example
   filter values with {attribute}`expressionRef <FilterNode>`, configuration
   type `FilterExpressionRef`), or add a typed method like
   `executeBoolean` / `executeFilter` plus a matching
   `ExpressionResolver.resolveBoolean` / `resolveFilter` that checks
   `expr.getBaseClass()` first.

5. **Use it.** Some framework code has to call the resolver, usually for a
   configuration field that names the expression. Existing examples:
   {attribute}`expressionRef <VisibilityRule>` (type `VisibilityExpressionRef`)
   → {cls}`DataFormEvaluationService` → `resolveBoolean`, used by
   {cfg}`employerSelected <Expression>`;
   {attribute}`expressionRef <ValidityRule>` (type `ValidityExpressionRef`)
   → {cls}`DataFormPersistenceService` (the check before a save) →
   `resolveValidity`, used by {cfg}`foundedYearValid <Expression>`;
   {attribute}`filterInjectableRef <EntityProvider>` (type
   `FilterInjectableRef`) → {cls}`FilterExecutor` → `resolveFilter`, used by
   {cfg}`addressesOfEmployerFilter <Expression>`. A new field is added as in
   [Add a configuration field](#add-a-configuration-field).
   Expressions only answer questions and never change data: the calling
   code must run in a read-only transaction
   (`@Transactional(readOnly = true)`), otherwise {cls}`InjectableExecutor`
   refuses to run the expression.

6. **Configuration editor.** In the frontend add the enum name to
   `_kInjectableBaseClasses` in
   `lib/app_config_editor/app_config_detail_panel.dart`, and the simple class
   name to `_kBaseClassNames` in
   `lib/app_config_editor/expression_editor_dialog.dart` (dialog title).
   Autocomplete for the helper methods is static: `_kFilterPrompts` is added
   only when the base class is `FILTER`; add a list like it for new helpers.

7. **Docs.** Add the value to the `InjectableBaseClass` block in
   `cyrodracs_docs/docs/reference/descriptions.yaml` (shown on
   {doc}`/reference/expression-types`) and run `cyrodracs_docs/build.sh schema`.

## Write and apply a database migration

Every change of stored data in photracs' databases (configuration rows,
new tables, data imports) is a numbered script, applied to **both**
databases: the development database `cyrodracs_db/appConfig.db` and the
test database `photracs_tests_ui/snapshot/photracs.db`. Hibernate does not
change the structure of the development database (`ddl-auto=none`), so new
tables and columns go through a script as well.

The demo has no scripts of its own: its database is the dump
`cyrodracs_demo/db/demo.sql` (configuration changes are made in the dev
app and written back with `cyrodracs_demo/dev-app.sh dump`, new tables and
columns with `db/demo-db.sh add-column`). The framework's `V` scripts
reach it on every `db/demo-db.sh build`, which applies those newer than
the dump; re-dump (`db/demo-db.sh build` then `dump`) so the dump's
ledger follows. The framework gate notes a dump whose ledger lacks a `V`
script (step "demo dump ledger").

### Framework scripts and application scripts

Scripts come in two sets that share **one number sequence**:

| Set | Name | Folder | What it may change |
|---|---|---|---|
| framework | `V<nnnn>__<what>` | `cyrodracs/framework/src/main/resources/db/migrations/` (in the framework jar) | framework kinds only (configuration types, ledger, generic tables). Rows of the application are changed only generically, by kind (all rows of a type), never by an application code |
| application (photracs) | `A<nnnn>__<what>` | `photracs/src/main/resources/db/migrations-app/` (the photracs repo) | the application's tables, configuration and data |

- The next script takes the **next free number**, whichever folder it
  goes into: after `A0017` comes `V0018` or `A0018`, never a second `0017`.
  A number exists only once across both folders.
- On a database that is behind, the scripts of both folders run **in
  number order**, mixed: a framework script runs between the application
  scripts before and after it.
- A file's letter must match its folder (`V` only in `db/migrations/`,
  `A` only in `db/migrations-app/`). A number found twice, also a stale
  copy in `target/classes` after a script was moved (run `./mvnw clean` in that project, `cyrodracs` or `photracs`),
  stops the apply script and makes {cls}`MigrationLedger` fail.
- The application scripts up to `0066` were written as `V` scripts and
  later moved unchanged into `db/migrations-app/`; the folder's `README.md`
  maps each old `V` name to its file. Run them only through the apply
  script, never by hand: their own "already applied" checks look for the
  old `V` names (and `A0009`, which takes its name from its file, for
  `A0009`), while only the apply script knows both.

### Rules for a new script

- **Side marker.** Within the first 3 lines the script states its set:
  `-- side: framework` or `-- side: app` in a `.sql` file,
  `# side: framework` or `# side: app` in a `.py` file. Not "the first
  line": a `.py` script starts with `#!/usr/bin/env python3`, a `.sql`
  script with its `-- V<nnnn> <title>` line.
- **Version from the file name.** A new `.py` script takes its version from
  its own file name, `VERSION = os.path.basename(__file__).split('__')[0]`,
  instead of writing it into the code: the file may be renamed from `V` to
  `A` later.
- **Checks by number, never by name.** A `.py` script checks "already
  applied" for its own number and "predecessor present" for the previous
  script **of its own side**: the previous `V` script for a `V` script, the
  previous `A` script for an `A` script (the highest lower number in the
  script's own folder), never simply the number before it, which may be a
  script of the other side that an application does not have. It compares
  the number without the letter:

  ```python
  n = int(VERSION[1:])
  def applied(number):
      return conn.execute('SELECT 1 FROM db_migration WHERE substr(version, 2) = ?',
                          (f'{number:04d}',)).fetchone() is not None
  def predecessor():
      """The previous script of this script's side: the highest lower number in its own folder."""
      here = os.path.dirname(os.path.abspath(__file__))
      lower = [int(f[1:5]) for f in os.listdir(here)
               if re.match(r'^[VA][0-9]{4}__[A-Za-z0-9_]+\.(sql|py)$', f) and int(f[1:5]) < n]
      return max(lower, default=None)
  if applied(n): stop('already applied')
  p = predecessor()
  if p is not None and not applied(p): stop(f'needs {p:04d}')
  ```

  A check by full name (`version = 'V0065'`) breaks when the script or its
  predecessor moves to the application folder, because the ledger keeps
  the old name (next point). The one older script that still checks the
  number before it, `V0067__entity_type_kinds_text.py` (it needed photracs'
  `A0066`), is run by the runner itself without that check (rule V0067 in
  `tools/apply_migrations.py`: its `migrate()` in one transaction, the
  ledger row written by the runner with the file's sha256), so it needs no
  application script.
- **Old scripts keep their names in the ledger.** Every script that exists
  before the move to two folders keeps its ledger row under its `V` name,
  also after its file is renamed to `A<nnnn>`. The highest such number is
  the constant `LAST_LEGACY` in {cls}`MigrationLedger`. For an `A` file with
  a number up to `LAST_LEGACY` the row `V<nnnn>` counts as applied (the file
  is byte-identical, so its sha256 still matches), and such a script, also
  when it is re-run on an old backup, is always recorded under its `V`
  name. Scripts with a higher number are recorded under their own name.
  Old names in comments, messages and specs stay as they are (history).

### Write, apply, check

1. **Write the script** in the folder of its set (above), named
   `V<nnnn>__<what>.sql` with the next free number. Numbers are
   never reused, and a script is never edited after it was applied: write
   a new one. A data import that needs more than SQL is a Python script
   `V<nnnn>__<what>.py` taking the database path; it writes its own ledger
   row.
2. **Rules for the content:**
   - Find rows by **code**, never by id: the ids of the two databases
     differ (`photracs/tools/config-diff.sh` compares by code path).
   - Make inserts idempotent: `INSERT … SELECT … WHERE NOT EXISTS (…)`.
     The type seeder may already have created a type row at startup.
   - No `BEGIN`/`COMMIT` in the script: the apply script wraps it in one
     transaction with its ledger row.
   - A new form element (also a test element in `test-config.sql`) needs
     its `Editable` row, or it is shown read-only (a `GRID`: a
     read-only table, no add, edit or delete).
3. **Apply it** to both databases:

   ```bash
   photracs/tools/apply-migrations.sh cyrodracs_db/appConfig.db
   photracs/tools/apply-migrations.sh photracs_tests_ui/snapshot/photracs.db
   sqlite3 photracs_tests_ui/snapshot/photracs.db VACUUM   # keeps the committed file small
   ```

   The script backs the database up first (`cyrodracs_db/backups/…_pre_<V|A><nnnn>.db`),
   runs every pending script of both folders in number order, records each in the ledger
   table `db_migration(version, name, sha256, applied_at)`, and stops when
   an applied script was edited. `--check` lists applied and pending
   scripts and changes no migration, but it does create the ledger table
   when the database has none; it exits with 0 also when scripts are
   pending, so read its last line (`0 pending`). A ledger row that matches
   no script, or two rows that count for one script, stop it before it runs
   anything (exit 4).

   `tools/apply-migrations.sh` only checks that `sqlite3` and `python3`
   are there and calls the helper `tools/apply_migrations.py`, which holds
   the rule: it reads `LAST_LEGACY` from `MigrationLedger.java` (the test
   `MigrationsAppliedTest` in the demo `cyrodracs_demo` checks that both
   agree and that the helper finds the test database up to date), runs a `.sql` script with
   `sqlite3 -bail` in one transaction with its ledger row, runs a `.py`
   script as `python3 <script> <db>` and checks that it wrote its row. For
   a number up to `LAST_LEGACY` the row is always written as `V<nnnn>`; a
   `.py` script that wrote `A<nnnn>` there gets its row renamed right
   after.

   The runner works from any folder (relative database paths count from
   the folder you call it in). It takes the framework scripts from its own
   repo (the module `cyrodracs/framework/`) and the application's `A` scripts from `--app-folder <dir>`
   (`cyrodracs/tools/apply-migrations.sh --app-folder <dir> <db> [--check]`).
   Without `--app-folder` it knows only the framework scripts, so on a
   photo-app database it refuses (the ledger rows of the `A` scripts match
   no file). The photo app's wrapper `photracs/tools/apply-migrations.sh`
   (used above) passes its own folder. Backups go to `cyrodracs_db/backups/`
   of the workspace (below), or to `$BACKUPS` if set.
4. **Check:** `photracs/tools/config-diff.sh` (dev vs snapshot, report only) and
   the photo app's tests (`cd photracs && ./mvnw test`): `MigrationsAppliedTest` fails when the snapshot
   lags behind the scripts or a script was edited (a framework `V` script
   newer than the release `photracs/pom.xml` names is skipped there until
   that release applies it: release gap, `testing.md`). At startup the backend
   logs a warning when the development database lags
   ({cls}`MigrationStartupCheck`).
5. Commit the script together with the changed snapshot.

## Release a framework version

The framework is two repos, the backend `cyrodracs` (a Java library jar)
and the frontend library `cyrodracs_frontend`. They have **one version
number**: `<version>` in `cyrodracs/pom.xml` equals `version:` in
`cyrodracs_frontend/pubspec.yaml`, and a release tags both repos with the
same tag `vX.Y.Z`, even if one of them did not change. An application names
that version twice, and what it commits always names a release:

| | Committed (release) | Local work (private switch, never committed) |
|---|---|---|
| Backend `photracs/pom.xml` (UI tests `photracs_tests_ui/pom.xml`: `cyrodracs-testkit`, own switch) | `com.github.nidwe72.cyrodracs:cyrodracs:vX.Y.Z` (tests also `cyrodracs-test-support`) from the repository `https://jitpack.io` (properties `cyrodracs.groupId`, `cyrodracs.version`) | `photracs/.mvn/maven.config` with `-Dcyrodracs.groupId=sciens -Dcyrodracs.version=<version in cyrodracs/pom.xml>`: the jar installed from `../cyrodracs` |
| Web app `photracs_frontend/pubspec.yaml` | `ref: vX.Y.Z` of `cyrodracs_frontend` from GitHub, plus the committed `pubspec.lock` | `pubspec_overrides.yaml`: the folder `../cyrodracs_frontend` |

**Where the backend jar comes from.** Maven cannot build a dependency from
source on GitHub; it needs the jar on a package server. For the framework
that is [JitPack](https://jitpack.io): the first time a build asks for
`com.github.nidwe72.cyrodracs:cyrodracs:vX.Y.Z`, JitPack clones the public
repo at the tag, builds it as `cyrodracs/jitpack.yml` says (Java 17,
`./mvnw install -DskipTests`), keeps the jars of all modules and serves
them from then on, under its own coordinates: for a Maven reactor (from
0.2.0) the group `com.github.nidwe72.cyrodracs` with each module's
artifactId (`cyrodracs`, `cyrodracs-test-support`, from 0.3.0
`cyrodracs-testkit`), version = the tag
name, `v` included; the single jar up to 0.1.0 was
`com.github.nidwe72:cyrodracs`. Nothing is uploaded by hand.

**The private switch.** Maven reads `.mvn/maven.config` in the project
folder on every build (`./mvnw`, also the IDE) and takes its `-D`
properties before the ones in `pom.xml`. `photracs/tools/ensure-framework.sh`
writes the file (the version is read from `cyrodracs/pom.xml`) and installs
the framework jar into `~/.m2` when the framework code changed;
`photracs/dev-app.sh`, `photracs_tests_ui/run.sh` and the gate call it. The
file is git-ignored, so a clone of `photracs` alone has no switch and builds
on the release. To try the release locally, delete the file; the next
`ensure-framework.sh` writes it again.

So you commit and push framework and app changes as often as you like: the
apps on GitHub keep naming the last release and keep building. A release is
only needed when an app should build from GitHub with newer framework code.
The gate stops the one thing that would break that: an app state that needs
unreleased framework code (its release checks build the app without the
switches, see {doc}`testing`, "The release check").

To release version X.Y.Z (0.x: raise the minor number for a new or changed
API, the patch number for a fix):

1. Finish the work with the switches on; `photracs/tools/gate.sh full` is
   green.
2. Set the version in both framework repos: `<version>X.Y.Z</version>` in
   `cyrodracs/pom.xml` (the reactor parent) and the same version in every
   module's `<parent>` (`cyrodracs/framework/pom.xml`,
   `cyrodracs/test-support/pom.xml`, `cyrodracs/testkit/pom.xml`), `version: X.Y.Z` in
   `cyrodracs_frontend/pubspec.yaml`. Commit each.
3. Tag both commits locally:
   `git tag -a vX.Y.Z -m "cyrodracs X.Y.Z"` in `cyrodracs` and
   `git tag -a vX.Y.Z -m "cyrodracs_frontend X.Y.Z"` in `cyrodracs_frontend`.
4. Move the app to the new version: in `photracs/pom.xml` and
   `photracs_tests_ui/pom.xml` (the UI tests' testkit)
   `<cyrodracs.version>vX.Y.Z</cyrodracs.version>`; in
   `photracs_frontend/pubspec.yaml` `ref: vX.Y.Z`, then regenerate the
   app's lock with `photracs_frontend/tools/update-lock.sh` (details in
   "Release a framework frontend version" below). Run
   `photracs/tools/ensure-framework.sh` (the switch follows the new
   version, for `photracs` and `photracs_tests_ui`). Commit `pom.xml` in
   `photracs` and `photracs_tests_ui` and `pubspec.yaml` with
   `pubspec.lock` in `photracs_frontend`. The demo (`cyrodracs_demo`,
   `cyrodracs_demo_frontend`, with its own `tools/ensure-framework.sh` and
   `tools/update-lock.sh`) moves the same way.
5. Run `photracs/tools/gate.sh full --strict`. Besides the tests it runs
   the shared release check `cyrodracs/tools/app-release-check.sh` (also
   run for the demo by `cyrodracs/tools/gate.sh`; {doc}`testing`, "The
   release check"): the app names the same version on both sides and the
   group of the tag's shape (`com.github.nidwe72` for the single jar up to
   0.1.0, `com.github.nidwe72.cyrodracs` for the reactor from 0.2.0); the
   tag's root version and every module's `<parent><version>` are X.Y.Z;
   the backend release build installs the framework from the tag under the
   release coordinates into a scratch Maven repository and builds the app
   there without the switch (offline, the tag needs no push for it); the
   frontend release build builds the web app on the library tag without
   the override; the UI tests name the same version and compile without
   their switch on the released testkit; with `--strict`, framework (every module's `src/main` and
   `pom.xml`) and library must equal their tags.
6. Push, in this order (pushing is a separate decision; tags are not
   pushed by default):
   1. `git push origin main vX.Y.Z` in `cyrodracs`;
   2. warm up JitPack: request
      `https://jitpack.io/com/github/nidwe72/cyrodracs/cyrodracs/vX.Y.Z/cyrodracs-vX.Y.Z.pom`
      (browser or `curl`) until it answers; the first build takes a few
      minutes, its log is `https://jitpack.io/com/github/nidwe72/cyrodracs/vX.Y.Z/build.log`;
   3. `git push origin main vX.Y.Z` in `cyrodracs_frontend`;
   4. then the app repos (`photracs`, `photracs_frontend`, and the others
      that changed).

   Once the app is pushed, the gate checks that both tags exist on the
   framework remotes and notes whether JitPack serves the jar.
7. Proof from GitHub alone: `git clone https://github.com/nidwe72/photracs.git`
   into an empty folder, then `./mvnw package -DskipTests` there (the
   app's tests need the workspace, they run on the UI-test snapshot).

A pushed tag is never moved or deleted: other clones and JitPack's stored
jar already use it. Fix a mistake forward with a new version. A tag that
was only created locally may be deleted (`git tag -d vX.Y.Z`) when the
change is undone.

## Release a framework frontend version

The frontend half of "Release a framework version" above, in detail.

The web app of an application (photracs: `photracs_frontend`) does not use
the frontend library `cyrodracs_frontend` from its folder, but a **released
version**: a git tag `vX.Y.Z` of the library, named in the app's
`pubspec.yaml`:

```yaml
  cyrodracs_frontend:
    git:
      url: https://github.com/nidwe72/cyrodracs_frontend.git
      ref: v0.2.0
```

For local work the app's `pubspec_overrides.yaml` (never committed;
`photracs_frontend/tools/prepare-build.sh` writes it when it is missing and
`../cyrodracs_frontend` exists) points the dependency to the library's
working copy, so `photracs/dev-app.sh`, `photracs_tests_ui/run.sh` and the
gate's frontend tests use your latest library code without a release. (Exception: while `photracs/.cache/t0-run` exists,
`photracs/dev-app.sh` builds on releases only; see the Administrator
Guide's setup page, "Release mode".)
For that build `prepare-build.sh` copies the library's committed lock in
before `flutter pub get`, so both resolve the same package versions.

The app's own `pubspec.lock` **is committed**: it is resolved against the
tag (the library from git, every other package at the version of the
tag's lock), so a fresh clone builds with a plain `flutter pub get`
exactly what was tested, even when newer, broken versions of a package
appear on pub.dev. An override build rewrites the lock (it records the
library as a path); `prepare-build.sh --restore` puts the committed one
back after each build of `dev-app.sh`, `run.sh`, `start-frontend.sh` and
the gate, so `git status` stays clean. If you ran `flutter pub get` by hand
with the override, run `photracs_frontend/tools/prepare-build.sh --restore`
before committing.

A library change is done when the app also builds on a **new release**
that holds it. The gate's release check builds the app against the tag,
without the override (see {doc}`testing`, "The release check"). To release:

1. Finish the library change with its tests; the gate is green with the
   override (the app uses the library's working copy).
2. In `cyrodracs_frontend/pubspec.yaml` raise `version:` to the new
   framework version X.Y.Z, the same as in `cyrodracs/pom.xml` (one version
   for both framework repos), and commit.
3. Tag that commit: `git tag -a vX.Y.Z -m "cyrodracs_frontend X.Y.Z"` in
   `cyrodracs_frontend` (and `cyrodracs` with the same tag, above).
4. In `photracs_frontend/pubspec.yaml` set `ref: vX.Y.Z`, then regenerate
   the app's lock against the new tag with
   `photracs_frontend/tools/update-lock.sh` (offline, from the local
   library through `file://`, seeded with the tag's lock; works before the
   tag is pushed) and commit `pubspec.yaml` and `pubspec.lock` together.
5. Run the gate (`photracs/tools/gate.sh full --strict`): the app's lock
   must name the tag and its commit and have the tag lock's versions; the
   release check builds the app against the tag, without the override,
   with the app's committed lock; the tag's `version:` must be `X.Y.Z`.
6. Check that the library's `lib/`, `pubspec.yaml` and `pubspec.lock` did
   not change after the tag:
   `git -C cyrodracs_frontend diff --quiet vX.Y.Z HEAD -- lib pubspec.yaml pubspec.lock`
   (the gate with `--strict` fails on it too). If they did, release again
   with the next version.
7. Push the library's branch together with the tag
   (`git push origin main vX.Y.Z`; tags are not pushed by default), then
   the app. Once the app is pushed, the gate checks that its tag exists on
   the library's remote.

A pushed tag is never moved or deleted: other clones may already use it.
Fix a mistake forward with a new version. A tag that was only created
locally may be deleted (`git tag -d vX.Y.Z`) when the change is undone.

Good to know: the backend test `FrontendOperationsTest` checks the GraphQL
documents of the library's working copy (`cyrodracs_frontend/lib/`) against
the schema, not those of the released tag. The backend side of a release
(jar from JitPack, private switch `photracs/.mvn/maven.config`) is described
in "Release a framework version" above.

## Find the workspace from a script or test

Scripts and tests that need another repo or the databases find the
workspace folder (the folder holding `cyrodracs/`, `cyrodracs_frontend/`,
`cyrodracs_docs/`, `photracs_tests_ui/` and `cyrodracs_db/`) like this:

1. the environment variable `CYRODRACS_WORKSPACE`, if set;
2. else by walking up from the script's (or test's) own folder to the first
   folder that holds `cyrodracs_db/`.

From there the repos are addressed by their fixed folder names, so a script
runs from any working directory and keeps working when its project moves
one folder deeper. A script that finds no workspace stops with a message
naming `CYRODRACS_WORKSPACE`. Where the rule is implemented:

| Where | How |
|---|---|
| Shell scripts (`cyrodracs/tools/apply-migrations.sh` through its helper, `tools/gate.sh`, `photracs/tools/config-diff.sh`, `photracs/dev-app.sh`, `photracs_tests_ui/run.sh`, `cyrodracs_docs/build.sh`, `photracs_docs/build.sh`; in the demo `cyrodracs_demo/dev-app.sh`, `db/demo-db.sh`, `ui-tests/run.sh`, `tools/ensure-framework.sh` and `cyrodracs_demo_docs/build.sh`) | a small function `find_workspace` at the top of each script |
| Backend tests | `Workspace.root()` / `Workspace.resolve("…")` in `sciens.cyrodracs.testsupport` (from the test's working directory, artifact `cyrodracs-test-support`); the demo's tests use it (for example `MigrationsAppliedTest`, `SeederTypesMatchSnapshotTest`), and photracs' `photracs.testsupport.Snapshot.file` finds the snapshot with it |
| Importer tests | `find_workspace()` in `photracs/tools/importer/tests/helpers.py` |
| Docs build and checks | `codefacts.find_workspace` in `docs/_ext/codefacts.py` (`conf.py`, `check_refs.py`, `check_drift.py`); `photracs_docs/docs/conf.py` has its own small copy of the rule, because it must find `cyrodracs_docs/docs/_ext` before it can import `codefacts` |

Paths inside a script's own repo (its sibling files, `src/main/…`) stay
relative to the script itself.

## Good to know

- **The configuration editor copies the framework's enums by hand.**
  Element types, base classes, view node types, filter operators and
  expression types are constant lists at the top of
  `app_config_detail_panel.dart`. Nothing checks that they match the
  backend. The backend could deliver them (query `appConfigTypeEnumValues`),
  but the editor does not use it. Only the entity types come from the
  backend (query `entityTypeNames`).
- **Slider and rating limits are not configurable.** The Flutter
  `DataFormElement` and its description have `min` and `max`, but the
  configuration has no fields for them, and `ConfiguredForms` does not set
  them; the
  widgets use their defaults (slider 0–100, rating 5 stars).
- **Non-scalar value types in GraphQL.** `JavaSchemaGenerator` maps only the
  types listed in step 2 of the GraphQL recipe to scalars. Any other class
  in a getter, such as `LocalDate`, is treated as an object type and built
  from its getters. Return such values as text, or extend the generator.
- **The entity type warning of the compile check is never triggered from the
  editor.** `CompileCheckService` warns when code calls
  `getEditorEntity(X.class)` for the wrong entity, but only if
  `expectedEntityType` is sent, and the expression editor does not send it.
