---
examples: demo          # {cfg} names come from the demo's configuration
covers:
  cyrodracs:
    - framework/src/main/java/sciens/cyrodracs/appconfig/EntityTypeRegistry.java
    - framework/src/main/java/sciens/cyrodracs/bootstrap/BootstrapDataSourceConfig.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/AppConfigTypeSeeder.java
    - framework/src/main/java/sciens/cyrodracs/graphql/CorsConfig.java
    - tools/apply_migrations.py
    - tools/apply-migrations.sh
    - pom.xml
  cyrodracs_frontend:
    - pubspec.yaml
    - lib/graphql_client.dart
    - lib/home_page.dart
    - lib/admin/admin_tab.dart
  photracs:
    - src/main/resources/application.properties
    - src/test/resources/application.properties
    - dev-app.sh
    - tools/apply-migrations.sh
    - tools/ensure-framework.sh
    - tools/config-diff.sh
    - tools/backup.sh
  cyrodracs_demo:
    - src/main/resources/application.properties
    - src/test/resources/application.properties
    - dev-app.sh
    - db/demo-db.sh
    - tools/ensure-framework.sh
    - pom.xml
  cyrodracs_demo_frontend:
    - pubspec.yaml
    - lib/main.dart
    - tools/prepare-build.sh
    - start-frontend.sh
  photracs_frontend:
    - start-frontend.sh
    - tools/prepare-build.sh
    - pubspec.yaml
    - web/index.html
verified:
  cyrodracs: 5350db1
  cyrodracs_frontend: 1a209bc
  photracs: c676ec0
  cyrodracs_demo: 83b4efd
  cyrodracs_demo_frontend: 818860b
  photracs_frontend: 7a1f15c
---

# Setup and operation

This page explains everything needed to run a cyrodracs application on one
machine: what to install, where the data lives, how to start and stop it, and
how to back it up. The examples use the framework's demo app, a small
contact book ({doc}`/dev/demo-app`): it is the quickest way to see the
framework run. The camera catalog photracs runs the same way; where it
differs (its database, its backups), this page says so.

```{important}
cyrodracs currently runs as a **development setup** on one machine. There is
no login, the backend accepts GraphQL requests from any web page
(`allowedOrigins("*")`), and the frontend talks to `http://localhost:8080`
unless a build is pointed at another address with
`--dart-define=BACKEND_URL=...` (`dev-app.sh` and the UI tests do that).
Do not expose it on a network.
```

## The parts

| Part | Folder | What it is |
|---|---|---|
| Framework backend | `cyrodracs/` | Java (Spring Boot). The framework: a library jar with the configuration model, the GraphQL API, the expressions and the framework's database scripts. It does not run on its own. |
| Application backends | `cyrodracs_demo/`, `photracs/` | Java (Spring Boot). An application on the installed framework jar: the program that runs. It holds the data and the configuration, and answers GraphQL requests. `cyrodracs_demo` is the framework's demo app, the contact book (port 8091 when started with `cyrodracs_demo/dev-app.sh`); its database is a text dump in `db/demo.sql`, and it holds the framework's Spring tests and its browser tests (`ui-tests/`). `photracs` is the camera and lens catalog (port 8090 with `photracs/dev-app.sh`); its `tools/` folder holds the database scripts, the backup, the importer and the gate. Without these scripts a backend uses Spring's default port 8080. |
| Frontend | `cyrodracs_frontend/`, `cyrodracs_demo_frontend/`, `photracs_frontend/` | Flutter web application, runs in Chrome. Shows the application and the config editor. `cyrodracs_frontend` is the framework's library with all screens; `cyrodracs_demo_frontend` and `photracs_frontend` are the two applications' web apps that start it (their name, page title and icons). |
| Databases | `cyrodracs_db/` | SQLite files: the data and configuration of each application, each with a small "bootstrap" file that says which database to use (the demo: `demo.db`, `demoBootstrap.db`; photracs: `appConfig.db`, `appConfigBootstrap.db`); photracs' backups in `backups/`, and `backup.sh`, a shortcut to photracs' backup script. Not a git repository. |
| UI tests | `cyrodracs_demo/ui-tests/`, `photracs_tests_ui/` | Browser tests: the framework's features in the demo, and the photo app with its test database (the snapshot). |
| Documentation | `cyrodracs_docs/`, `cyrodracs_demo_docs/`, `photracs_docs/` | This documentation (framework guides and specifications), the demo's and the photo app's own documentation. |

All of them sit side by side in one parent folder, the **workspace** (here
`~/development/cyrodracs/`). The scripts find the workspace by walking up
from their own folder to the folder that holds `cyrodracs_db/`, or take it
from the environment variable `CYRODRACS_WORKSPACE`.

## Requirements

| Tool | Version | Used for |
|---|---|---|
| Java (JDK) | 17 or newer | the backend; Maven comes with the project (`./mvnw`) |
| Flutter SDK | Dart 3.5 or newer | building and running the frontend |
| Google Chrome | current | the frontend runs in Chrome |
| `sqlite3` | any 3.x | backups and looking into the databases |
| `python3` | 3.x (in use: 3.10) | the migration runner, the lens data importer, the web server of `dev-app.sh` and the UI tests, the documentation build |
| `git`, `curl`, `ss` | any | build keys, the ready check, finding processes by their port |

Flutter is taken from `../flutter/bin/flutter` next to the workspace, else
from the `PATH`, or from the variable `FLUTTER`.

The first backend build downloads the Java libraries through Maven, the
first frontend build the Dart packages (`flutter pub get`), and the first UI
test run the browsers of Playwright; all need internet once.

## Setting up from scratch

1. **Clone the ten repositories** side by side into the workspace folder:
   the framework (`cyrodracs`, `cyrodracs_frontend`, `cyrodracs_docs`), the
   demo (`cyrodracs_demo`, `cyrodracs_demo_frontend`, `cyrodracs_demo_docs`)
   and the photo app (`photracs`, `photracs_frontend`, `photracs_tests_ui`,
   `photracs_docs`):

   ```bash
   mkdir -p ~/development/cyrodracs && cd ~/development/cyrodracs
   git clone git@github.com:nidwe72/cyrodracs.git
   git clone git@github.com:nidwe72/cyrodracs_frontend.git
   git clone git@github.com:nidwe72/cyrodracs_docs.git
   git clone git@github.com:nidwe72/cyrodracs_demo.git
   git clone git@github.com:nidwe72/cyrodracs_demo_frontend.git
   git clone git@github.com:nidwe72/cyrodracs_demo_docs.git
   git clone git@github.com:nidwe72/photracs.git
   git clone git@github.com:nidwe72/photracs_frontend.git
   git clone https://github.com/nidwe72/photracs_tests_ui.git
   git clone git@github.com:nidwe72/photracs_docs.git
   ```

   For the framework and the demo alone, the first six are enough; the
   gate (`photracs/tools/gate.sh`, see {doc}`/dev/testing`) needs all ten.

2. **Create `cyrodracs_db/`** next to them. It is not in git:

   ```bash
   mkdir cyrodracs_db
   ```

   The demo needs nothing else: its database `cyrodracs_db/demo.db` is
   built from the dump `cyrodracs_demo/db/demo.sql` at the first
   `cyrodracs_demo/dev-app.sh start`. For photracs, copy the databases
   from an existing installation, or, for a first start without one, take
   the UI-test snapshot as the database. The snapshot has the whole
   structure and configuration of the photo app and the data of an earlier
   state of its development database:

   ```bash
   cp photracs_tests_ui/snapshot/photracs.db cyrodracs_db/appConfig.db
   ```

   photracs' `dev-app.sh start` backs up its databases with
   `photracs/tools/backup.sh` (see [Backup and restore](#backup-and-restore));
   it comes with the clone, so `cyrodracs_db/` needs nothing else. Each
   backend creates its bootstrap file (`demoBootstrap.db`,
   `appConfigBootstrap.db`) at its first start.

3. **Adjust the paths** in
   `cyrodracs_demo/src/main/resources/application.properties` and
   `photracs/src/main/resources/application.properties`
   (`app.bootstrap.path`, `app.default-db.url`, see
   [The databases](#the-databases)) to your workspace.

4. **Build and test the backends**, the framework first, then each
   application on the installed framework jar:

   ```bash
   cd cyrodracs && ./mvnw install      # framework: unit tests, jar into ~/.m2
   cd ../cyrodracs_demo && tools/ensure-framework.sh && ./mvnw test   # the demo: the framework's Spring tests
   cd ../photracs && tools/ensure-framework.sh && ./mvnw verify       # photo app: its tests, then its jar
   ```

   `cyrodracs_demo/pom.xml` and `photracs/pom.xml` name a **released
   framework version**
   (`com.github.nidwe72.cyrodracs:cyrodracs:v0.5.0`, which Maven downloads from
   JitPack), so an application's repo alone builds. For local work
   `tools/ensure-framework.sh` writes the git-ignored **switch**
   `.mvn/maven.config` in the application's repo, which makes every build
   there use the jar installed from the cloned `cyrodracs` folder instead;
   the scripts below call it themselves. Without the switch a build uses
   the release (and needs the network once).

   The web apps need no step of their own: `cyrodracs_demo_frontend` and
   `photracs_frontend` name a released version of the library
   `cyrodracs_frontend` in their `pubspec.yaml`, and for local work the
   **override file** `pubspec_overrides.yaml` (git-ignored) points them to
   the cloned library folder instead. The web app's
   `tools/prepare-build.sh` writes that file at the first build when it is
   missing and the library folder exists (`dev-app.sh`, the UI tests and
   `start-frontend.sh` call it); it contains:

   ```yaml
   dependency_overrides:
     cyrodracs_frontend:
       path: ../cyrodracs_frontend
   ```

   Without the override the web app is built on the released library
   version from GitHub (see [Starting](#starting)).

5. **Run the browser tests** once to check the whole chain (backend jar,
   web app, browser): `cyrodracs_demo/ui-tests/run.sh` for the framework's
   features in the demo (a fresh database from the dump, ports 8191 and
   8292), `photracs_tests_ui/run.sh` for the photo app (its own copy of the
   snapshot and its own ports); see {doc}`/dev/testing`.

6. **Start the application:** `cyrodracs_demo/dev-app.sh start`, then
   open `http://localhost:8384` (see [Starting](#starting)). photracs:
   `photracs/dev-app.sh start`, `http://localhost:8383`. Both can run at
   the same time.

7. Optional, for the documentation: `cyrodracs_docs/build.sh setup` once,
   then `build.sh build` or `serve`. The demo's and the photo app's
   documentation are built with the same tools:
   `cyrodracs_demo_docs/build.sh build` or `serve` (port 8002),
   `photracs_docs/build.sh build` or `serve` (port 8001; the framework site
   uses 8000). The framework site and photracs' link to each other's
   specifications, so build (or serve) both.

All checks at once (framework, demo, backend, frontend, importer,
migrations, UI tests, docs): `photracs/tools/gate.sh full`; it runs the
framework's own gate `cyrodracs/tools/gate.sh` first (see
{doc}`/dev/testing`, "The gate").

## The databases

```{uml} ../diagrams/storage-model.puml
:caption: The bootstrap database points to the application database.
:alt: Storage model: the bootstrap database (demoBootstrap.db) with APP_CONFIG_DATABASE pointing to the application database (demo.db) with app_config_type, app_config_object, the migration ledger db_migration and the entity tables.
```

Every backend uses two SQLite files; the demo's are named here, photracs'
in brackets:

- **The bootstrap file** `demoBootstrap.db` (`appConfigBootstrap.db`)
  contains one table, `APP_CONFIG_DATABASE`. Its row with `active = 1`
  holds the JDBC URL of the application database, e.g.
  `jdbc:sqlite:/home/…/cyrodracs_db/demo.db`.
- **The application database** `demo.db` (`appConfig.db`). It holds the
  **configuration** ({cls}`AppConfig`, tables `app_config_type` and
  `app_config_object`; see {doc}`/concepts/configuration`) and the
  application's data (for the demo: `contact`, `address`, `phone_number`,
  `country`, `event` and the other tables of its entities).

The backend finds the bootstrap file through `app.bootstrap.path` in its
`src/main/resources/application.properties`
(`cyrodracs_demo/src/main/resources/application.properties`). The paths
there are absolute, so they must be adjusted after moving the folders:

```properties
app.bootstrap.path=/home/…/cyrodracs_db/demoBootstrap.db
app.default-db.url=jdbc:sqlite:/home/…/cyrodracs_db/demo.db
```

Each application needs its own bootstrap file: once created, the bootstrap
file alone decides which database a backend opens.

`app.default-db.url` is only used when the bootstrap file does not exist yet:
the backend then creates it with one row pointing to that URL. Both settings
are required: without them the backend does not start (there is no default
such as `./appConfig.db` in the folder the backend was started from).

```{warning}
**A wrong path leaves empty files behind.** If the bootstrap file is not
found, the backend creates it, pointing to `app.default-db.url`; if that
database does not exist, SQLite creates an empty file. The backend then stops
at start with `no such table: app_config_type`, because it never creates
tables in the application database (`spring.jpa.hibernate.ddl-auto=none`).
After changing paths, delete such empty files and check that your data shows
up (for example, that the demo's list {ui}`Contacts` › {ui}`All contacts`
is not empty).
```

When the backend starts, it adds any **missing configuration types** to
`app_config_type` (it never removes or changes existing ones). It does not
change the database structure: Hibernate leaves tables and columns alone
(`ddl-auto=none`). The backend changes no other data at start: changes of
the structure and of stored rows come as numbered migration scripts that a
developer applies: the framework's `V` scripts and photracs' own `A`
scripts with `photracs/tools/apply-migrations.sh`; the demo has no scripts
of its own, and `cyrodracs_demo/db/demo-db.sh build` applies the framework
scripts newer than its dump. The backend log says at start whether the
database has all of them ("Database migrations: up to date", otherwise a
warning).

A **broken configuration does not stop the backend.** A piece that cannot be
loaded (for example an unknown enum value, a duplicate code or a
{attribute}`reloadOnChangeOf <DataFormElement>` naming a missing element, or a
row whose type row is missing) is skipped and logged as a warning; the {ui}`Config issues` tab lists it.

Only SQLite is used: the framework brings the SQLite driver, and the
database dialect is set to SQLite in `application.properties`.

## Settings

Besides the database paths, the backend's `application.properties` holds
the application's name and its model package; the demo's:

```properties
cyrodracs.app.name=cyrodracs demo
cyrodracs.app.model-package=demo.model
```

(photracs: `photracs` and `photracs.model`.)

The web app shows the name in its app bar and browser tab (the backend
serves it through the GraphQL query `appInfo`). Without the setting the name
is `cyrodracs`.

`cyrodracs.app.model-package` names the Java package (sub-packages included)
whose JPA entities are the application's entity types. The backend does not
start without it, or when the package holds no entity. The configuration
stores an entity type by name (the class name in upper case with
underscores, `PhoneNumber` → `PHONE_NUMBER`); a stored name that is
not an entity of this package is listed under {ui}`Config issues` as
`UNKNOWN_ENTITY_TYPE`, so after a change of the setting check that list.
Expressions import the same package (`import <package>.*;`), so they name
its classes by their simple names; after a change of the setting check that
the expressions still compile (the expression editor's {ui}`Check`).

The test settings `src/test/resources/application.properties` repeat both
lines: the backend tests read only that file. A change takes effect at the
next backend start. In photracs they differ from the main settings in one
point: its tests let Hibernate add missing tables and columns
(`ddl-auto=update`) on their temporary copy; the demo's tests keep
`ddl-auto=none`.

### Development and test databases

Tests never touch the development database:

- **The demo:** the dump `cyrodracs_demo/db/demo.sql` is the source of
  every demo database. The dev app's `demo.db` is built from it, and the
  tests (`./mvnw test` in `cyrodracs_demo/`) and the browser tests build a
  fresh database from it for every run. A change made in the dev app
  reaches the dump only through `cyrodracs_demo/dev-app.sh dump` (then
  commit `db/demo.sql`); `dev-app.sh reset` throws the dev database away
  and builds it again from the dump. How the dump works:
  the demo's docs (`cyrodracs_demo_docs`, page "The database dump").
- **photracs:** the one test database is the UI-test snapshot
  `photracs_tests_ui/snapshot/photracs.db`, versioned in git with the UI
  tests. The backend's automated tests that need a database (`./mvnw test`
  in `photracs/`) and the UI tests both start from it: each test run works
  on a fresh temporary copy with the test configuration
  (`photracs_tests_ui/snapshot/test-config.sql`) applied, and the snapshot
  itself is never written. The development database and the snapshot are
  **not synchronized automatically**: a change of the configuration or the
  database structure goes into both.

## Starting

One command starts the whole application for daily work:

```bash
cyrodracs_demo/dev-app.sh start     # backend on port 8091, web app on port 8384
cyrodracs_demo/dev-app.sh status    # what runs on 8091 and 8384; does the backend answer?
cyrodracs_demo/dev-app.sh stop      # stop both
cyrodracs_demo/dev-app.sh reset     # build the dev database again from the dump
cyrodracs_demo/dev-app.sh dump      # write the dump back from the dev database
```

Then open `http://localhost:8384` in the browser. `start` does, in order:

1. stops whatever listens on port 8091 or 8384 (an earlier start);
2. builds the dev database `cyrodracs_db/demo.db` from the dump when it is
   missing (`db/demo-db.sh build`);
3. builds the backend jar and the web app, each only when its code changed
   since the last build (otherwise a start takes a few seconds). For the
   backend that means: install the framework jar from the `cyrodracs` repo
   when the framework changed and keep the switch
   `cyrodracs_demo/.mvn/maven.config` pointing to it
   (`cyrodracs_demo/tools/ensure-framework.sh`), then build the demo jar
   (`./mvnw package` in `cyrodracs_demo`, through
   `cyrodracs/tools/app-jar.sh package`) when either repo, `cyrodracs` or
   `cyrodracs_demo`, or the installed framework jar changed: the jar holds
   both. An old `target/` jar that holds another framework jar is deleted
   before the build, and the new one must hold the installed framework
   jar. The web app is built from
   `cyrodracs_demo_frontend` with `BACKEND_URL=http://localhost:8091` into
   `cyrodracs_demo/.cache/dev-web` when the web app, `cyrodracs_frontend`
   or the override file changed. Before the build the web app's
   `tools/prepare-build.sh` writes the override file when it is missing
   (only if the library folder exists, and says so), copies the library's
   `pubspec.lock` into the web app and runs `flutter pub get`; after the
   build it puts back the web app's committed `pubspec.lock`
   (`prepare-build.sh --restore`), so `git status` stays clean;
4. runs the backend from its own copy of the jar,
   `cyrodracs_demo/.cache/dev-backend.jar`, on port 8091, logging to
   `cyrodracs_demo/backend.log`. Tests and builds (the backend tests, the
   browser tests, the gate) rebuild the `target/` folders but never this
   copy, so they can run while the application runs;
5. waits until the backend answers a GraphQL request on
   `http://localhost:8091/graphql` (that, not a log line, is the ready
   check), then serves the web app on `127.0.0.1:8384`.

photracs' `photracs/dev-app.sh start|status|stop` works the same way on
ports 8090 and 8383 (`http://localhost:8383`), with two differences: it
backs up photracs' development databases with `photracs/tools/backup.sh`
first and stops if that fails, and it never builds a database (photracs
has no dump). It also refuses to start while a gate runs (the gate holds
the lock `cyrodracs/.cache/gate.lock` and builds the same folders), and it
holds that lock itself while it builds, so a gate started meanwhile
refuses; start the other one again when the first has finished. The two
never touch each other's ports.

**Release mode** (photracs only): while the ignored file
`photracs/.cache/t0-run` exists, its first line names a released framework
tag, for example `v0.4.0`, and `photracs/dev-app.sh start` builds the
application from releases only, so unfinished framework work in the
working copies never reaches it:

- the backend from the committed `photracs` (`git archive` of `HEAD` into
  `photracs/.cache/t0-backend-src`, without the private switch) on the
  framework release from JitPack; `photracs/pom.xml` must name that tag,
  and the jar must hold exactly the released framework jar;
- the web app from the committed `photracs_frontend` (into
  `photracs/.cache/t0-web-src`, without the override file) on the library
  tag its `pubspec.yaml` names, which must be the same tag, with its
  committed `pubspec.lock` enforced and offline; the lock must resolve the
  library to that tag's commit.

`start` and `status` print "mode: release mode, v0.4.0" while the file
exists. Delete the file to go back to the working copies; the next
`start` rebuilds both.

The backend has no hot reload: after a code change run
`dev-app.sh start` again. `status` and `stop` find both processes by their
port, never by a process or class name. GraphiQL, an interactive query
browser, is at `http://localhost:8091/graphiql` (photracs:
`http://localhost:8090/graphiql`) while the backend runs.

For frontend work with hot reload, each web app has a
`start-frontend.sh` (`prepare-build.sh`, then `flutter run -d chrome`,
and on exit `prepare-build.sh --restore`); it builds on the library folder
like `dev-app.sh`. `cyrodracs_demo_frontend/start-frontend.sh` talks to
the demo's backend on 8091, `photracs_frontend/start-frontend.sh` to
`http://localhost:8080`, so it needs a backend on that port.

The frontend has two tabs:

| Tab | What it shows |
|---|---|
| {ui}`App` | the application itself: the view tree on the left, lists and forms on the right |
| {ui}`Admin` | sub-tab {ui}`Config editor`: edit the configuration; sub-tab {ui}`Config issues`: problems and warnings found in the stored configuration; sub-tab {ui}`Widgets`: every input and display widget of the forms with sample values, to try them out (it saves nothing) |

The app bar and the browser tab show the application's name, which the
backend takes from the setting `cyrodracs.app.name` (see
[Settings](#settings) below). Until the backend answers, and when it cannot
be reached, the web app's own name stands in (`cyrodracs demo`, set in
`cyrodracs_demo_frontend/lib/main.dart`; `photracs` for the photo app; in
the browser tab from the first moment).

Changes saved in the config editor take effect at once, in the backend and
in the {ui}`App` tab: it reads the view tree again each time it is selected.
A list or form open there stays open while another tab is selected; a form
opened before a configuration change shows the notice
{ui}`The configuration has changed.` with a {ui}`Reload form` button.

## Stopping

`dev-app.sh stop` stops the backend and the web server. Data is written to the database as soon as it is saved,
so nothing is lost when stopping.

## Backup and restore

**The demo** has no backups: its dump `cyrodracs_demo/db/demo.sql`,
versioned in git, is the backup. `cyrodracs_demo/dev-app.sh reset` builds
the dev database again from it; to keep a change made in the dev app,
write it into the dump with `cyrodracs_demo/dev-app.sh dump` and commit
`db/demo.sql`.

**photracs:** `photracs/tools/backup.sh` copies `appConfig.db` and
`appConfigBootstrap.db` into `cyrodracs_db/backups/`, with a time stamp in the
file name, e.g. `appConfig_20260425_033449.db`. It uses SQLite's own backup
command, so it is safe while the backend is running. It finds `cyrodracs_db/`
like the other scripts: `$CYRODRACS_WORKSPACE`, else the folder above it that
holds `cyrodracs_db/`.

```bash
photracs/tools/backup.sh              # back up, keep all older backups
photracs/tools/backup.sh --prune 5    # back up, keep only the 5 newest per file
```

`--prune` deletes only the script's own time-stamped backups
(`appConfig_<date>_<time>.db`, `appConfigBootstrap_<date>_<time>.db`). The
backups the apply script makes before a database script (`…_pre_V<nnnn>.db`,
`…_pre_A<nnnn>.db`) and backups you renamed are never pruned.

`cyrodracs_db/backup.sh` is a shortcut that runs the application's script with
the same arguments (`photracs/tools/backup.sh` of the workspace).

The test database (the UI-test snapshot) is not included: it is versioned
in git.

To **restore**, stop the backend, copy the backup over the live file, and
start the backend again:

```bash
cp cyrodracs_db/backups/appConfig_20260425_033449.db cyrodracs_db/appConfig.db
```

The configuration and the data are in the same file, so a restore always
brings back both together.

A restored backup may be behind the current database scripts. Bring it
forward before you start the backend:

```bash
photracs/tools/apply-migrations.sh cyrodracs_db/appConfig.db --check   # last line: "<n> pending"
photracs/tools/apply-migrations.sh cyrodracs_db/appConfig.db           # applies the pending scripts
```

This runs the framework's runner `cyrodracs/tools/apply-migrations.sh` with
the application's own scripts (`--app-folder`); the runner alone knows only
the framework's scripts and refuses a photracs database. Before it changes
anything it copies the database to `cyrodracs_db/backups/` (a file ending in
`_pre_<script>.db`).

The other photo-app tools are in `photracs/tools/` too:
`config-diff.sh` compares the configuration of the development database with
the snapshot, `importer/` reads lens data deliveries, and
`ensure-framework.sh` installs the framework jars when they changed (and
writes the switch `.mvn/maven.config` that points the build to them, in
`photracs` and in the UI tests `photracs_tests_ui`), and
`backup.sh` makes the backups described above.

This works for every backup that has the ledger table `db_migration`
(every backup the apply script made, `…_pre_V<nnnn>.db` or `…_pre_A<nnnn>.db`, and every newer
`backup.sh` copy). The older `appConfig_…` backups from before the ledger
existed, and the `test_…` files, have no ledger and cannot be brought
forward this way: the apply script would try to run every script from the
first one. The `appConfigBootstrap_…` copies have no ledger either; they hold
only the database path and need none. Check a backup first with
`sqlite3 <backup> ".tables db_migration"` (no output: no ledger).

## Troubleshooting

| Symptom | Likely cause |
|---|---|
| The backend stops at start with `no such table: app_config_type` | wrong path in `application.properties` or in the bootstrap file: a new empty database was created (see the warning above) |
| `No active row found in APP_CONFIG_DATABASE` at startup | the bootstrap file exists, but no row has `active = 1` |
| The frontend shows network errors | the backend is not running (`dev-app.sh status`), or not on the port the web app was built for (`dev-app.sh`: 8091 for the demo, 8090 for photracs) |
| The demo opens photracs' data, or the other way round | both backends point to the same bootstrap file; each needs its own (`demoBootstrap.db`, `appConfigBootstrap.db`) |
