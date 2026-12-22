---
covers:
  cyrodracs:
    - tools/gate.sh
  cyrodracs_demo:
    - pom.xml
    - dev-app.sh
    - db/demo-db.sh
    - tools/ensure-framework.sh
    - src/main/java/demo/DemoApplication.java
    - src/main/resources/application.properties
    - src/test/java/demo/DemoApplicationTests.java
    - src/test/java/demo/TestConfigurationTests.java
    - src/test/resources/test-config.sql
    - ui-tests/pom.xml
    - ui-tests/run.sh
    - ui-tests/src/test/java/demo/tests/ui/AppLoadsTest.java
    - ui-tests/src/test/java/demo/tests/ui/FormWidgetsTest.java
    - ui-tests/src/test/java/demo/tests/ui/WalkThroughTest.java
    - ui-tests/src/test/java/demo/tests/ui/Widgets.java
    - src/test/java/sciens/cyrodracs/CyrodracsTestApplication.java
    - src/main/java/demo/model/Event.java
    - src/test/java/sciens/cyrodracs/EnableCyrodracsTest.java
    - src/test/java/sciens/cyrodracs/migration/MigrationsAppliedTest.java
    - src/test/java/sciens/cyrodracs/migration/SchemaDriftTest.java
    - src/test/java/sciens/cyrodracs/appconfig/UniqueConstraintSaveTest.java
    - src/test/java/sciens/cyrodracs/appconfig/DateRoundTripTest.java
    - src/test/java/sciens/cyrodracs/appconfig/NewRecordDefaultsTest.java
    - src/test/java/sciens/cyrodracs/appconfig/ConfigIssueCodesTest.java
    - src/test/java/sciens/cyrodracs/expression/CompileCheckServiceTest.java
    - src/test/java/sciens/cyrodracs/appconfig/ConfigEditorBackendTest.java
    - src/test/java/sciens/cyrodracs/appconfig/ConfigSafetyNetTest.java
    - src/test/java/sciens/cyrodracs/appconfig/EntityTypeNameCheckTest.java
    - src/test/java/sciens/cyrodracs/appconfig/GuideFindingsTest.java
    - src/test/java/sciens/cyrodracs/appconfig/FormValuesEndToEndTest.java
    - src/test/java/sciens/cyrodracs/appconfig/EditabilityTest.java
    - src/test/java/sciens/cyrodracs/appconfig/ValidityRuleTest.java
    - src/test/java/sciens/cyrodracs/appconfig/VisibilityEvaluationEndToEndTest.java
    - src/test/java/sciens/cyrodracs/appconfig/YearPickerTypeTest.java
    - src/test/java/sciens/cyrodracs/appconfig/EnumOptionsTest.java
    - src/test/java/sciens/cyrodracs/appconfig/service/GridSurfaceResolverTest.java
    - src/test/java/sciens/cyrodracs/appconfig/GridDataEndToEndTest.java
    - src/test/java/sciens/cyrodracs/appconfig/GridRowFormTest.java
    - src/test/java/sciens/cyrodracs/appconfig/ParentReferenceTest.java
    - src/test/java/sciens/cyrodracs/appconfig/PendingChildrenSaveTest.java
    - src/test/java/sciens/cyrodracs/appconfig/ReadOnlyGridTest.java
    - src/test/java/sciens/cyrodracs/appconfig/FilteredEntitySelectEndToEndTest.java
    - src/test/java/sciens/cyrodracs/appconfig/LockedSelectEvaluationTest.java
    - src/test/java/sciens/cyrodracs/appconfig/SearchableSelectTest.java
    - src/test/java/sciens/cyrodracs/appconfig/PickerCandidatesEndToEndTest.java
    - src/test/java/sciens/cyrodracs/appconfig/ListFilterAndSortTest.java
    - src/test/java/sciens/cyrodracs/appconfig/ListViewExpressionFilterTest.java
    - src/test/java/sciens/cyrodracs/appconfig/EnumValuesServiceTest.java
    - src/test/java/sciens/cyrodracs/appconfig/DeleteGuardTest.java
    - src/test/java/sciens/cyrodracs/appconfig/ViewNodeAllowAddTest.java
    - src/test/java/sciens/cyrodracs/appconfig/PendingDotPathResolverServiceTest.java
  photracs:
    - src/test/java/photracs/guards/PackageBoundaryTest.java
    - src/test/java/photracs/guards/PhotoAppDataTest.java
  cyrodracs_demo_frontend:
    - pubspec.yaml
    - lib/main.dart
    - tools/prepare-build.sh
    - tools/update-lock.sh
verified:
  photracs: 48bd8e3
  cyrodracs: 4e3353c
  cyrodracs_demo: 128ad98
  cyrodracs_demo_frontend: 023a37f
---

# The demo app

The **cyrodracs demo** is a small contact book built on the framework:
persons and organisations, their addresses and phone numbers, countries,
tags and employments. It is the framework's own application next to the
camera catalog photracs. Everybody knows the domain, so it shows the
framework's ideas without camera knowledge, and the framework gate runs it
on every change (see {doc}`testing`, "The small framework gate").

It holds the slice **Contacts** (the seven entities above, their forms,
lists, filter examples, a welcome page with a short tour for administrators
and a page that lists what the framework cannot do yet) and the menu group
**Events**: event series of an organisation, their yearly events and the
registrations of persons, three tables deep, with filter examples and
example data; a contact also has a birth date and a creation time. Dates
and clock times are stored as ISO text (`1990-04-01`, `18:30`,
`2026-06-01T18:30:00`). The framework's own Spring tests and its browser
tests of the framework's features run in the demo (see "Framework tests in
the demo" and "Browser tests" below); photracs keeps only its app tests and
app-side guards.

## Two repos, the same shape as photracs

| Repo | What | photracs counterpart |
|---|---|---|
| `cyrodracs_demo` | the backend: a Maven project on the framework jar, boot class `demo.DemoApplication`, entities in the package `demo.model`, the database dump `db/demo.sql` with `db/demo-db.sh`, `dev-app.sh`, `tools/ensure-framework.sh`, its tests | `photracs` |
| `cyrodracs_demo_frontend` | the thin Flutter web app: `lib/main.dart` calls `runCyrodracsApp(fallbackName: 'cyrodracs demo')`, everything else comes from the library `cyrodracs_frontend` | `photracs_frontend` |

The demo has no docs repo of its own; this page is its documentation. Both
repos sit next to the others in the workspace and find it the same way
(`CYRODRACS_WORKSPACE`, else the folder above that holds `cyrodracs_db/`).

The demo finds the framework exactly as photracs does (see
{doc}`framework-vs-app`, "Repos, versions and releases"): committed is a
**release** (`pom.xml` names `com.github.nidwe72.cyrodracs:cyrodracs:vX.Y.Z`
and, for its tests, `cyrodracs-test-support` from JitPack, `pubspec.yaml`
the library tag `vX.Y.Z` with a committed `pubspec.lock`); for local work the git-ignored private switches point to
the workspace. `cyrodracs_demo/tools/ensure-framework.sh` installs the
framework from `../cyrodracs` when it changed and writes
`cyrodracs_demo/.mvn/maven.config`; `cyrodracs_demo_frontend/tools/prepare-build.sh`
writes `pubspec_overrides.yaml` (path `../cyrodracs_frontend`) and
`prepare-build.sh --restore` puts the committed lock back. After moving
the web app to a new library tag, `tools/update-lock.sh` makes the lock
against that tag offline. Both sides always name the same version; the
framework gate checks that.

## Running it

```bash
cyrodracs_demo/dev-app.sh start    # backend on 8091, web app on http://localhost:8384
cyrodracs_demo/dev-app.sh status   # what listens on 8091 / 8384
cyrodracs_demo/dev-app.sh stop     # stop both
cyrodracs_demo/dev-app.sh reset    # build the dev database again from the dump
cyrodracs_demo/dev-app.sh dump     # write the dump back from the dev database
```

The demo runs next to photracs' dev app (8090 / 8383) and never touches
those ports. `start` builds the dev database `cyrodracs_db/demo.db` from
the dump when it is missing, runs `tools/ensure-framework.sh`, builds the
backend jar and the web app only when their code changed, runs the backend
from its own copy `cyrodracs_demo/.cache/dev-backend.jar` (so builds and
tests never touch the running jar) and serves the web app, built on the
library's working copy. The backend's settings are in
`cyrodracs_demo/src/main/resources/application.properties`: port 8091, the
name `cyrodracs demo`, the model package `demo.model`, the dev database
`cyrodracs_db/demo.db` and its own bootstrap file
`cyrodracs_db/demoBootstrap.db` (never photracs' bootstrap file: the
bootstrap file, once created, decides which database the backend opens).

For hot reload, `cyrodracs_demo_frontend/start-frontend.sh` opens Chrome
and talks to the backend on 8091.

## The database is a dump in git

The demo's database is not versioned as a file; its text dump
`cyrodracs_demo/db/demo.sql` is. It holds the schema, the configuration,
the hand-written example data and the migration ledger. The demo has no
migration scripts of its own.

- `db/demo-db.sh build <db>` reads the dump into a new file and then applies
  the framework's migration scripts that are newer than the dump (the
  framework's runner `cyrodracs/tools/apply-migrations.sh`, backups into a
  temporary folder).
- `db/demo-db.sh dump <db>` writes the dump back after a change made through
  the app. It refuses test rows (ids from 100000) and a `sqlite3` version
  other than the pinned one, because the dump format changes between
  versions. Commit `db/demo.sql` afterwards.
- `db/demo-db.sh add-column` brings a new entity or attribute into the
  dump (see below).
- The dump is the backup: `photracs/tools/backup.sh` does not cover the
  demo databases, and `dev-app.sh reset` simply builds the dev database
  again.

The demo's tests build their own database from the dump into a temporary
folder before any Spring context starts: the framework's test listener
`TestDatabaseSession` from `cyrodracs-test-support`, registered in
`src/test/resources/META-INF/services/`, runs the command that `pom.xml`
gives it in the surefire setting `test.db.build`
(`db/demo-db.sh build {db}`). So the tests never touch the dev database.

### Framework tests in the demo

The demo also runs the framework's own Spring tests, on the demo's model
instead of the camera model. They sit in the packages of the framework
(`sciens.cyrodracs…`) under `src/test/java`, like in photracs, and find
the test-only boot class `sciens.cyrodracs.CyrodracsTestApplication`:
like an application's, it switches the framework on with
`@EnableCyrodracs` and takes the model package `demo.model` from the
setting. The demo's own tests in the package `demo` start
`demo.DemoApplication`. In the demo: `AppInfoQueryTest`,
`ExpressionImportsQueryTest`, `SchemaFrameworkOnlyTest`,
`EnableCyrodracsAloneTest` (in `sciens.enablecheck`, a boot class outside
both packages), and the framework halves of nine tests that photracs
keeps an app-side guard of (in `photracs.guards`):

| Test | In the demo | photracs' guard |
|---|---|---|
| `EnableCyrodracsTest` | the framework switched on once by the test-only boot class (10 entity types, 3 repositories); which packages get registered | `PhotracsApplicationTests`: 45 entity types, 48 repositories |
| `EntityTypeRegistryTest` | the registry on the demo model: the 10 names (the link entity `CONTACT_2_TAG` among them), the name rule, class and name both ways, framework entities left out | 45 types, table names equal type names |
| `EntityTypeNamesQueryTest` | the query `entityTypeNames`: alphabetical, equal to the registry | `SOURCE_KEY_HISTORY` is served |
| `FrontendOperationsTest` | every GraphQL document of `cyrodracs_frontend` and `cyrodracs_demo_frontend` against the schema | the documents of `photracs_frontend` |
| `MigrationsAppliedTest` | the ledger of the database built from the dump matches the `V` scripts; the `V` folder rules; the runner without an app folder agrees and refuses a ledger row without a file | the `A` scripts: one number sequence over both folders, side markers, legacy rows, its wrapper |
| `SchemaDriftTest` | every mapped table and column, index and unique constraint is in the dump | its snapshot against its entities |
| `SeederTypesMatchSnapshotTest` | the type seeder adds no type to a fresh build of the dump | the same for its snapshot |
| `StoredExpressionsCompileTest` | every expression of the demo and the test-only configuration compiles; an unknown getter does not; only the two intended config issues | its configuration compiles, only its known warning |
| `TestDatabaseSessionTest` | the run works on a fresh build of the dump with the test-only configuration; the dump holds no test rows | its snapshot copy |

Tests written for the demo (no photracs counterpart), on its model and
forms:

| Test | What it checks |
|---|---|
| `UniqueConstraintSaveTest` | the save refuses a duplicate for each of the four unique constraints (event: series and year; event series: organiser and name; registration: event and attendee; contact tag: contact and tag) with the message "Duplicate: an entry with the same … already exists", also for an edit; a record saved with its own values is no duplicate; two **pending** events of one new series with the same year are refused too (the rows are inserted one after the other in the save's transaction, so the check of the second sees the first) and nothing of that save is stored |
| `DateRoundTripTest` | a date, a time and a date-time saved through the form come back in the form, show in the lists and are found by list filters (equal, ranges) as ISO text; the column filter types `DATE` and `DATETIME` |
| `NewRecordDefaultsTest` | pins the web app's new-record gap: a new contact sent with its untouched checkbox (`active` false) is saved inactive and lands in "Needs attention"; a field not sent keeps the entity's default |
| `ConfigIssueCodesTest` | the config issue codes no other test names: a broken row each for `ORPHAN_ROW`, `WRONG_PARENT_TYPE`, `SEVERAL_ROOTS`, `INCOMPLETE_VALIDITY_RULE` is reported and the configuration still loads; `MISSING_TYPE` cannot be reached, a row whose type id names no type stops the reload (pins framework bug FB11) |

The framework's Spring tests that photracs ran on the camera model moved
to the demo in five batches (playground phases D7a–D7e), each rewritten on
the demo's forms; photracs deleted its copy once the demo's was green
(batch 1, config and editor; batch 2, form values and rules; batch 3,
grids and parent references; batch 4, selects and pickers; batch 5,
lists, delete guard, dotted paths). What those tests also checked of the
photo app's own data (the producer labels, the 130 lens mounts, the
camera counts, the filtered producer views, the referrers of a producer
and a mapping, the market segments, the mount inventors) photracs keeps
in its guard `photracs.guards.PhotoAppDataTest`. photracs has no test in
the framework's packages any more: its tests live in `photracs.model` and
`photracs.guards`, and `photracs.guards.PackageBoundaryTest` fails when a
source file of photracs (main or test) declares a package outside
`photracs…`.

| Test | On the demo |
|---|---|
| `CompileCheckServiceTest` | the expression editor's compile check: line numbers counted from the user's code, the warning when a class names another entity than the form's (`Address.class` on a `CONTACT` form); the source builder imports `demo.model` and resolves `PhoneNumber` and the enum `ContactKind` through the model's class loader |
| `ConfigEditorBackendTest` | the config editor's mutations on views and forms built at runtime (`b3…`): values set, changed and cleared in place, older duplicate rows removed, wrong parent types and view codes used twice (`contacts`) refused, dangling references and unknown attributes reported (`nationality.noSuchAttribute` on a `CONTACT` form) |
| `ConfigSafetyNetTest` | a broken row never stops the configuration, a change that would add a problem is rolled back, a valid one swaps in with a new version; deleting an element removes the `ReloadOnChangeOf` rows naming it (elements `employer` and `fromMonth`, as in `employmentForm`); `employmentForm`'s elements are built in the order of creation |
| `EntityTypeNameCheckTest` | an unknown entity type name is reported at load and refused at write and over GraphQL (on `contactForm` and the first provider and renderer) |
| `GuideFindingsTest` | on `tFields`: a rule must name a boolean expression, an editability rule sees the stored record or a new record's values (`jobTitle` starting with "ok"), a broken binding is never written, a refused mutation is a bad request; a renderer without sort fields sorts by its template's paths (`contact.nationality.name`); a `ContextBinding` without values on the grid `contactForm.addresses` is hinted |
| `FormValuesEndToEndTest` | on `tFields`: the dotted `employer.foundedYear` is loaded through the relation, follows a changed employer and is never written; on `addressForm` a blank mandatory `city` is refused; on `employmentForm` an enum (`type`) and a `YearMonth` (`fromMonth`) are saved |
| `EditabilityTest` | on `tFields`: the stored `Editable` rows (the dotted `tEmployerFounded` locked, `tEmployerWebsite` editable on purpose), a new element starts as not editable, the editable dotted website writes through to the employer, an editability rule drops the value, a form without an editable field is hinted |
| `ValidityRuleTest` | `addressForm`'s year rules (own message on `from`, the standard text of the cross-field rule on `to`, the founding year of the contact read from the parent), pending rows of `contactForm.addresses`, `eventForm`'s hidden `price` / `maxPrice` saved empty, `tValidity` (a rule on a dropdown, rules that crash or give no answer, a visibility rule that cannot decide), the locked `tCapacity` of `tLockedPrice`, wrong numbers as field messages, the GraphQL check, integrity warnings |
| `VisibilityEvaluationEndToEndTest` | `employmentForm.workplace` is hidden without an employer and shows with the employer's addresses as options once one is chosen |
| `YearPickerTypeTest` | `addressForm.from` is a `YEAR_PICKER` (read, sent over GraphQL), has no range of its own (only `addressFromYearValid` speaks) and saves a whole number |
| `EnumOptionsTest` | the SELECT `addressForm.type` and the RADIO_GROUP `phoneNumberForm.type` get their enum's constants, other elements none, also over GraphQL |
| `GridSurfaceResolverTest` | `contactForm.addresses` resolves to `Address` through its provider `allAddresses`, the provider-less `contactForm.phones` to its row form's `PhoneNumber`; wrong form or element codes are refused with their name; the config check variant gives null instead of failing |
| `GridDataEndToEndTest` | `contactForm.staff` of 9 Donau Software shows its five employments in the provider's order (`fromMonth` descending) with the dotted column `employee.nationality`; an unsaved organisation has no rows |
| `GridRowFormTest` | `contactForm.members` names `contactForm` with `GridAllowAdd` false, `staff` names `employmentForm`; the provider-less `phones` and `eventSeriesForm.events` show their rows sorted by id; a provider of another type than the row form and a table with neither give their warnings (on `phones`) |
| `ParentReferenceTest` | the edited record's children only: plain (`phones`), two references on one form (`jobs` by employee, `staff` by employer), self (`members` by `partOf`), dotted (`eventSeriesForm.registrations` by `event.series`), nullable (`addressForm.employees` by `workplace`); an unsaved record has no rows; the server sets a new row's parent (a forged contact is ignored) and the new parent of pending rows; the config warnings and hints of a wrong, unknown or dotted reference and of a binding on it; a pending row of a table without reference is refused before anything is saved |
| `PendingChildrenSaveTest` | a new event series is saved with two pending events, and with a pending event that has a pending registration (three levels); a pending event whose venue is not an address of the new series' organiser is refused before anything is saved |
| `ReadOnlyGridTest` | the five read-only tables (`contactForm.registrations`, `eventSeriesForm.registrations`, `addressForm.employees`, `countryForm.addresses`, `countryForm.citizens`) refuse a delete and a row added pending or with a parent link |
| `FilteredEntitySelectEndToEndTest` | `employmentForm`: `employee` and `employer` offer the 30 persons and the 10 organisations (providers with a fixed filter); `workplace` offers only the chosen employer's addresses (the filter class of `addressesOfEmployer`) and none without employer; an employment saves with such an address or without one, and is refused with another employer's address or without its mandatory job title or employer; on `tFilterValues` a filter value from a `SCALAR_VALUE` snippet sees no form when its provider has no filter class (pins framework bug FB10), on `tListValue` a `LIST_VALUE` for `IN` gives no rows (pins the gap) |
| `LockedSelectEvaluationTest` | `employmentForm` as opened from `contactForm.staff`, the employer locked: shown as text with no option list (stored, missing, empty), the open `employee` select still gets its options and the locked employer still filters `workplace`; without the lock the employer gets its options |
| `SearchableSelectTest` | on `tSearch`: `tAnyCountry` over the 249 countries is searched by typing (any case, trimmed, `%` and `_` literal, at most 50 a page, also over GraphQL), `tAnyTag` keeps its plain list of 6; `tCountryBare`, whose renderer has no search fields, is hinted until it gets one; the unsaved employer filters `employmentForm.workplace` |
| `PickerCandidatesEndToEndTest` | the column pickers of `contactForm.staff` (9 Donau Software): `employee` and `workplace` offer only the values of the table's rows, narrowed by the other columns' filters but not by their own, found by name or by the e-mail the label does not show; `employee.nationality` (`RestrictByVisibleRows` false) offers all 249 countries; `contactForm.registrations`' `event.series.organiser` walks two relations; for an unsaved organisation the pickers are empty unless pending rows name values (also through the dotted column); a string column or an unknown key is refused |
| `ListFilterAndSortTest` | `%` and `_` in a text filter are plain text (only person 40 "a_b, Alex" has a `_`); the filter examples use every filter operator, `AND_GROUP` and `OR_GROUP` (`newsletter` 16, `attention` 9, `atEmails`, `oldOrganisations`, `germanSpeaking` with `IN`, `former`, `partTime`, `withFee`, `large`, `euCountries`), user filters `>=` and `<=` on `workloadPercent`; `employments.employer` and `registrations.event` (a renderer without sort fields, over two relations) sort by the text they show; the shown-text sort fields of a renderer with two sort keys (`eventCaption`), without any (`addressCaption`, sections and the inverted section skipped) and over two relations (`eventWithOrganiser`) |
| `ListViewExpressionFilterTest` | the test list `tExpressionProviderList` on `addressesOfEmployer` (only an expression filter) shows all 45 addresses; expression conditions are left out of a list view's filter, an emptied group disappears |
| `EnumValuesServiceTest` | the ENUM column `type` of `employments`: all four employment types without a filter, only those of the filtered employer's rows (Donau: EMPLOYEE; Nordlicht: EMPLOYEE, FREELANCER; the chess federation: all four), pending values added in declaration order, an unknown pending value dropped |
| `DeleteGuardTest` | deleting the Alpine Hiking Association (4) from `contacts` is refused naming six referrer kinds, its member among them (the same type); Austria (14) from `countries` names three kinds with the "…" form; the workplace address 17 is refused in the grid `contactForm.addresses`; a new organisation with a pending phone is refused until the phone is deleted in `contactForm.phones`, then deleted |
| `ViewNodeAllowAddTest` | the filtered lists (`persons`, `organisations`, the filter examples, `euCountries`) hide "+" by a `ViewNodeAllowAdd` row, the main lists have no row and keep it |
| `PendingDotPathResolverServiceTest` | pending rows of `contactForm.staff` (`EMPLOYMENT`): the direct column `employee`, the related column `employee.nationality` ("Austria (AT)"), two rows in one call, no id, a row without the first segment, no renderer, the table scope; `REGISTRATION`'s `event.series.organiser` over two relations |

All of them build their rows at runtime and delete them afterwards; the
tests that save records go through `DataFormSaveService` and delete new
records or put changed ones back.

The demo's own tests check its rules and its seed the same way:
`SliceConfigurationTests` has `partOfNoCycle` refuse a circle (A → B → A
and over three steps, in the check and in the save), and `SeedTests`
reads every converted date column of the built database (found through
the entities' `@Convert`) and requires the converter's ISO text, a
date-time always with `T`. A test that pins a known bug says so in its
name or comment ("pins gap 11", "pins FB11"), so it explains itself when
the bug is fixed.

Where no form of the demo fits a test case, the test uses a form of the
**test-only configuration** `src/test/resources/test-config.sql`:
`TestDatabaseSession` applies it to the test database after building it
from the dump (surefire setting `test.config.sql`); it is never in the
dump or the dev database. Its rows have ids from 100000 (the script
deletes that range first and checks its row count at the end), its codes
start with `t` and a capital letter (`tFields`, `tSearch`, `tValidity`,
…), and its lists sit under the menu group **Framework tests**, last in
the menu. Every expression body is one line, because the listener splits
the script at lines ending in `;`. `TestConfigurationTests` checks the
rows: present, every expression compiles, every form and list opens, and
only the two config issues they are meant to raise.

### A new entity or attribute

The dump is the schema, so a new entity class or a new attribute needs its
table or column in the dump. `db/demo-db.sh add-column` does the routine
case:

1. It installs the framework (`tools/ensure-framework.sh`) and builds the
   demo jar.
2. It builds a temporary database from the dump and starts the backend on
   it once with `ddl-auto=update`: Hibernate adds the new tables and
   columns.
3. It adds the unique indexes of the entities' `@UniqueConstraint`
   annotations that are still missing (Hibernate's update does not create
   them in SQLite). Every constraint needs a `name` and columns with
   explicit `@Column(name = …)` / `@JoinColumn(name = …)` names.
4. It dumps the temporary database to `db/demo.sql.new` and shows the
   difference to `db/demo.sql`. Keep it (`--keep`, or "y" on a terminal)
   or drop it (`--drop`); without either, `db/demo.sql.new` stays for a
   look.

It never renames or removes a column: that, and values for existing rows,
stay hand edits of the dump. Update the header comment of the dump, then
`dev-app.sh reset` so the dev database gets the new schema.

### A new framework migration script

The demo has no migration scripts of its own (no `A` folder): its schema
and configuration are the dump. A new framework `V` script reaches every
demo database by itself, because `db/demo-db.sh build` applies the `V`
scripts newer than the dump's ledger. To keep the dump current, write it
back once the script is in: `db/demo-db.sh build` into a scratch file,
`db/demo-db.sh dump` from it, commit `db/demo.sql`. Nothing warns yet
when the dump lags behind the newest `V` script.

### Configuration rows are read in id order

The framework builds the configuration tree from `app_config_object` in id
order: the elements of a form, the columns of a table and the entries of
the menu show in the order of their ids. A new element in the middle of a
form (such as the contact's `birthDate` after `lastName`) therefore needs
the rows after it renumbered, not rows appended at the end. Through the
Config editor of the app this happens by itself; for a change made outside
the app, write the whole tree again with consecutive ids and check the
result with `SliceConfigurationTests` (forms, providers, renderers and
menu in their order).

## Browser tests

The demo has its own browser tests, like photracs' `photracs_tests_ui`,
but in a folder of the backend repo: `cyrodracs_demo/ui-tests/`. It is a
Maven project of its own (not a module of the demo's `pom.xml`, so
`./mvnw test` in the demo never starts a browser) on the framework's UI
testkit `cyrodracs-testkit`, the same release as the backend and the web
app (`v0.3.0`); locally its own private switch
`ui-tests/.mvn/maven.config`, which `tools/ensure-framework.sh` writes
together with the demo's, points it at the testkit installed from
`../cyrodracs`.

```bash
cyrodracs_demo/ui-tests/run.sh                    # all tests, prints a summary
cyrodracs_demo/ui-tests/run.sh -- WalkThroughTest # only one class
cyrodracs_demo/ui-tests/run.sh --help             # options (--rebuild, --keep-running, --headed)
```

`run.sh` builds the demo jar and the web app (on the library's working
copy, with the test IDs switched on) only when their code changed, builds
a fresh database from the dump with `db/demo-db.sh build`, applies the
test-only configuration `src/test/resources/test-config.sql`, starts the
backend on **8191** and the web app on **8292** (the dev app keeps 8091 /
8384, photracs' UI tests 8181 / 8282), runs the tests headless and stops
everything. Logs and the screenshot and trace of a failed test are in
`ui-tests/artifacts/<run>/`.

The tests: `AppLoadsTest` (every menu node, the app's name in the
title, the seed in the contact list, the text of a static page),
`FormWidgetsTest` (the form widgets only a browser shows: CHECKBOX and
TOGGLE, SLIDER, RATING, DATE_PICKER, TIME_PICKER and DATE_TIME_PICKER,
also locked; each changed on a record of the seed, saved, and checked in
what the backend stored; a time before the start is refused; a new form
starts unticked and the slider at 0, gap 11) and `WalkThroughTest`, the
configuration-driven walk-through of {doc}`testing` ("The walk-through")
on the demo's lists, forms and tables. What the walker of framework 0.3.0
cannot do yet is left out or pinned there, with the reason: the library
reads the menu only 5 levels deep, so the test list `tLevel5` (level 6)
is not shown; a new contact is not created (its mandatory fields sit
behind the visibility rule by kind, and the walker fills no such field);
a new registration is not searched for again (the walker filters the
column `event.organiser` as if it were text); `contactForm.created` is
locked on purpose (`Editable` false), which the walker's lock check
reports as a known gap. The testkit's `Field` has no methods for check
boxes, slider, rating and the picker dialogs yet: the demo's helper
`Widgets` drives them (candidates for the testkit), and saves long forms
itself, because `EntityForm.save` wheels over a table there and needs
15 s to reach the Submit button. The menu depth is a library gap, not a
test gap: the limits page names it as gap 19.

## In the gate

The small framework gate `cyrodracs/tools/gate.sh` runs the demo's tests
on the framework's working copy and then the demo's release check, the
same `cyrodracs/tools/app-release-check.sh` that photracs' full gate runs
for photracs: switches not tracked, the web app's lock on the library tag,
the same version on both sides, the web app and the backend built offline
on the released library and framework without the switches, and the
browser tests compiled without their switch on the released testkit. In
`full` the small gate also runs the browser tests (`ui-tests/run.sh`, suite
`demo-ui`). Photracs'
full gate `photracs/tools/gate.sh` starts with the small gate, so the demo
is checked there too. The steps are listed in {doc}`testing`, "The small
framework gate" and "The release check".

## Related pages

- {doc}`framework-vs-app`: how an application plugs into the framework, and
  the release and local modes.
- {doc}`testing`: the gates and the test layers.
- {doc}`howtos`: adding an entity and the other recipes.
