---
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
  photracs:
    - src/main/resources/application.properties
    - src/test/resources/application.properties
    - dev-app.sh
    - tools/apply-migrations.sh
    - tools/ensure-framework.sh
    - tools/config-diff.sh
    - tools/backup.sh
  photracs_frontend:
    - start-frontend.sh
    - tools/prepare-build.sh
    - pubspec.yaml
    - web/index.html
verified:
  cyrodracs: aad7197
  cyrodracs_frontend: a6e9412
  photracs: fc5a536
  photracs_frontend: 2718df4
---

# Setup and operation

This page explains everything needed to run a cyrodracs application on one
machine: what to install, where the data lives, how to start and stop it, and
how to back it up.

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
| Application backend | `photracs/` | Java (Spring Boot). The application photracs (the camera and lens catalog) on the installed framework jar: the program that runs. It holds the data and the configuration, and answers GraphQL requests (port 8090 when started with `photracs/dev-app.sh`; Spring's default 8080 otherwise). Its `tools/` folder holds the database scripts, the backup, the importer and the gate. |
| Frontend | `cyrodracs_frontend/`, `photracs_frontend/` | Flutter web application, runs in Chrome. Shows the application and the config editor. `cyrodracs_frontend` is the framework's library with all screens; `photracs_frontend` is the photo app's web app that starts it (its name, page title and icons). |
| Databases | `cyrodracs_db/` | SQLite files: the data and configuration, plus a small "bootstrap" file that says which database to use; the backups in `backups/`, and `backup.sh`, a shortcut to the application's backup script. Not a git repository. |
| UI tests | `photracs_tests_ui/` | Browser tests of the photo app and its test database (the snapshot). |
| Documentation | `cyrodracs_docs/`, `photracs_docs/` | This documentation (framework guides and specifications) and the photo app's own documentation. |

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

1. **Clone the seven repositories** side by side into the workspace folder:
   the framework (`cyrodracs`, `cyrodracs_frontend`, `cyrodracs_docs`) and
   the photo app (`photracs`, `photracs_frontend`, `photracs_tests_ui`,
   `photracs_docs`):

   ```bash
   mkdir -p ~/development/cyrodracs && cd ~/development/cyrodracs
   git clone git@github.com:nidwe72/cyrodracs.git
   git clone git@github.com:nidwe72/cyrodracs_frontend.git
   git clone git@github.com:nidwe72/cyrodracs_docs.git
   git clone git@github.com:nidwe72/photracs.git
   git clone git@github.com:nidwe72/photracs_frontend.git
   git clone https://github.com/nidwe72/photracs_tests_ui.git
   git clone git@github.com:nidwe72/photracs_docs.git
   ```

2. **Create `cyrodracs_db/`** next to them. It is not in git: copy it from an
   existing installation (the databases), or, for a first
   start without one, take the UI-test snapshot as the database. The
   snapshot has the whole structure and configuration of the photo app and
   the data of an earlier state of the development database:

   ```bash
   mkdir cyrodracs_db
   cp photracs_tests_ui/snapshot/photracs.db cyrodracs_db/appConfig.db
   ```

   `dev-app.sh start` backs up the databases with the application's
   `photracs/tools/backup.sh` (see [Backup and restore](#backup-and-restore));
   it comes with the clone, so `cyrodracs_db/` needs nothing else.
   The bootstrap file `appConfigBootstrap.db` is created by the backend at
   its first start.

3. **Adjust the paths** in
   `photracs/src/main/resources/application.properties`
   (`app.bootstrap.path`, `app.default-db.url`, see
   [The databases](#the-databases)) to your workspace.

4. **Build and test the backend**, the framework first, then the photo app
   on the installed framework jar:

   ```bash
   cd cyrodracs && ./mvnw install      # framework: unit tests, jar into ~/.m2
   cd ../photracs && tools/ensure-framework.sh && ./mvnw verify   # photo app (its own repo): tests, then its jar
   ```

   `photracs/pom.xml` names a **released framework version**
   (`com.github.nidwe72.cyrodracs:cyrodracs:v0.3.0`, which Maven downloads from
   JitPack), so the photo app's repo alone builds. For local work
   `tools/ensure-framework.sh` writes the git-ignored **switch**
   `photracs/.mvn/maven.config`, which makes every build in `photracs` use
   the jar installed from the cloned `cyrodracs` folder instead; the
   scripts below call it themselves. Without the switch a build uses the
   release (and needs the network once).

   The web app needs no step of its own: `photracs_frontend` names a released
   version of the library `cyrodracs_frontend` in its `pubspec.yaml`, and
   for local work the **override file** `photracs_frontend/pubspec_overrides.yaml`
   (git-ignored) points it to the cloned library folder instead.
   `photracs_frontend/tools/prepare-build.sh` writes that file at the first
   build when it is missing and the library folder exists (`dev-app.sh`,
   the UI tests and `start-frontend.sh` call it); it contains:

   ```yaml
   dependency_overrides:
     cyrodracs_frontend:
       path: ../cyrodracs_frontend
   ```

   Without the override the web app is built on the released library
   version from GitHub (see [Starting](#starting)).

5. **Run the UI tests** once to check the whole chain (backend jar, web
   app, browser): `photracs_tests_ui/run.sh` (see {doc}`/dev/testing`). They
   run on their own copy of the snapshot and their own ports.

6. **Start the application:** `photracs/dev-app.sh start`, then
   open `http://localhost:8383` (see [Starting](#starting)).

7. Optional, for the documentation: `cyrodracs_docs/build.sh setup` once,
   then `build.sh build` or `serve`. The photo app's documentation is built
   with the same tools: `photracs_docs/build.sh build` or `serve` (port
   8001; the framework site uses 8000). The two sites link to each other's
   specifications, so build (or serve) both.

All checks at once (backend, frontend, importer, migrations, UI tests,
docs): `photracs/tools/gate.sh full` (see {doc}`/dev/testing`, "The
gate").

## The databases

```{uml} ../diagrams/storage-model.puml
:caption: The bootstrap database points to the application database.
:alt: Storage model: appConfigBootstrap.db with APP_CONFIG_DATABASE pointing to appConfig.db with app_config_type, app_config_object, the migration ledger db_migration and the entity tables.
```

There are two SQLite files the backend uses:

- **`appConfigBootstrap.db`** contains one table, `APP_CONFIG_DATABASE`.
  Its row with `active = 1` holds the JDBC URL of the application database,
  e.g. `jdbc:sqlite:/home/…/cyrodracs_db/appConfig.db`.
- **`appConfig.db`** is the application database. It holds the
  **configuration** ({cls}`AppConfig`, tables `app_config_type` and
  `app_config_object`; see {doc}`/concepts/configuration`) and the
  application's data (for the camera catalog: `camera`, `camera_producer`,
  `camera_lens_mount`, `camera_lens_mount_2_camera_producer`).

The backend finds the bootstrap file through `app.bootstrap.path` in
`photracs/src/main/resources/application.properties`. The paths there are
absolute, so they must be adjusted after moving the folders:

```properties
app.bootstrap.path=/home/…/cyrodracs_db/appConfigBootstrap.db
app.default-db.url=jdbc:sqlite:/home/…/cyrodracs_db/appConfig.db
```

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
up (for example, that the camera list is not empty).
```

When the backend starts, it adds any **missing configuration types** to
`app_config_type` (it never removes or changes existing ones). It does not
change the database structure: Hibernate leaves tables and columns alone
(`ddl-auto=none`). The backend changes no other data at start: changes of
the structure and of stored rows come as numbered migration scripts that a
developer applies with `photracs/tools/apply-migrations.sh`; the
backend log says at start whether the database has all of them ("Database
migrations: up to date", otherwise a warning).

A **broken configuration does not stop the backend.** A piece that cannot be
loaded (for example an unknown enum value, a duplicate code or a
{attribute}`reloadOnChangeOf <DataFormElement>` naming a missing element) is
skipped and logged as a warning; the {ui}`Config issues` tab lists it.

Only SQLite is used: the framework brings the SQLite driver, and the
database dialect is set to SQLite in `application.properties`.

## Settings

Besides the database paths, `photracs/src/main/resources/application.properties`
holds the application's name and its model package:

```properties
cyrodracs.app.name=photracs
cyrodracs.app.model-package=photracs.model
```

The web app shows the name in its app bar and browser tab (the backend
serves it through the GraphQL query `appInfo`). Without the setting the name
is `cyrodracs`.

`cyrodracs.app.model-package` names the Java package (sub-packages included)
whose JPA entities are the application's entity types. The backend does not
start without it, or when the package holds no entity. The configuration
stores an entity type by name (the class name in upper case with
underscores, `CameraLensMount` → `CAMERA_LENS_MOUNT`); a stored name that is
not an entity of this package is listed under {ui}`Config issues` as
`UNKNOWN_ENTITY_TYPE`, so after a change of the setting check that list.
Expressions import the same package (`import <package>.*;`), so they name
its classes by their simple names; after a change of the setting check that
the expressions still compile (the expression editor's {ui}`Check`).

The test settings `photracs/src/test/resources/application.properties`
repeat both lines: the backend tests read only that file. They differ from
the main settings in one point: the tests let Hibernate add missing tables
and columns (`ddl-auto=update`) on their temporary copy. A change takes
effect at the next backend start.

### Development and test databases

There is one test database: the UI-test snapshot
`photracs_tests_ui/snapshot/photracs.db`, versioned in git with the UI
tests. The backend's automated tests that need a database (`./mvnw test` in
`photracs/`) and the UI tests both start from it, so tests never touch the real data: each test run works on a
fresh temporary copy with the test configuration
(`photracs_tests_ui/snapshot/test-config.sql`) applied, and the snapshot
itself is never written. The development database and the snapshot are
**not synchronized automatically**: a change of the configuration or the
database structure goes into both.

## Starting

One command starts the whole application for daily work:

```bash
photracs/dev-app.sh start     # backend on port 8090, web app on port 8383
photracs/dev-app.sh status    # what runs on 8090 and 8383; does the backend answer?
photracs/dev-app.sh stop      # stop both
```

Then open `http://localhost:8383` in the browser. `start` does, in order:

1. stops whatever listens on port 8090 or 8383 (an earlier start);
2. backs up the development databases with `photracs/tools/backup.sh` and
   stops if that fails;
3. builds the backend jar and the web app, each only when its code changed
   since the last build (otherwise a start takes a few seconds). For the
   backend that means: install the framework jar from the `cyrodracs` repo
   when the framework changed and keep the switch `photracs/.mvn/maven.config`
   pointing to it (`photracs/tools/ensure-framework.sh`), then
   build the photracs jar (`./mvnw package` in `photracs`) when either repo,
   `cyrodracs` or `photracs`, changed: the jar holds both. The web app is
   built from `photracs_frontend` with `BACKEND_URL=http://localhost:8090`
   into `photracs/.cache/dev-web` when `photracs_frontend`,
   `cyrodracs_frontend` or the override file below changed. The web app
   names a released version of the library in its `pubspec.yaml`; for
   local work the git-ignored `photracs_frontend/pubspec_overrides.yaml`
   points it to the library folder `../cyrodracs_frontend` instead.
   `photracs_frontend/tools/prepare-build.sh` writes that file when it is
   missing (only if the library folder exists, and says so), copies the
   library's `pubspec.lock` into the web app and runs `flutter pub get`;
   after the build it puts back the web app's committed `pubspec.lock`
   (`prepare-build.sh --restore`), so `git status` stays clean;
4. runs the backend from its own copy of the jar,
   `photracs/.cache/dev-backend.jar`, on port 8090, logging to
   `photracs/backend.log`. Tests and builds (the backend tests, the
   UI tests, `tools/gate.sh`) rebuild the `target/` folders but never this
   copy, so they can run while the application runs;
5. waits until the backend answers a GraphQL request on
   `http://localhost:8090/graphql` (that, not a log line, is the ready
   check), then serves the web app on `127.0.0.1:8383`.

The backend has no hot reload: after a code change run
`photracs/dev-app.sh start` again. `status` and `stop` find both processes by their
port, never by a process or class name. GraphiQL, an interactive query
browser, is at `http://localhost:8090/graphiql` while the backend runs.

For frontend work with hot reload, `photracs_frontend/start-frontend.sh`
(`prepare-build.sh`, then `flutter run -d chrome`, and on exit
`prepare-build.sh --restore`) is still there; it
builds on the library folder like `dev-app.sh`, and talks to
`http://localhost:8080`, so it needs a backend on that port.

The frontend has two tabs:

| Tab | What it shows |
|---|---|
| {ui}`App` | the application itself: the view tree on the left, lists and forms on the right |
| {ui}`Admin` | sub-tab {ui}`Config editor`: edit the configuration; sub-tab {ui}`Config issues`: problems and warnings found in the stored configuration |

The app bar and the browser tab show the application's name, which the
backend takes from the setting `cyrodracs.app.name` (see
[Settings](#settings) below). Until the backend answers, and when it cannot
be reached, the web app's own name `photracs` stands in (in the browser tab
from the first moment).

Changes saved in the config editor take effect at once, in the backend and
in the {ui}`App` tab: it reads the view tree again each time it is selected.
A list or form open there stays open while another tab is selected; a form
opened before a configuration change shows the notice
{ui}`The configuration has changed.` with a {ui}`Reload form` button.

## Stopping

`photracs/dev-app.sh stop` stops the backend and the web server. Data is written to the database as soon as it is saved,
so nothing is lost when stopping.

## Backup and restore

`photracs/tools/backup.sh` copies `appConfig.db` and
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
| The frontend shows network errors | the backend is not running (`dev-app.sh status`), or not on the port the web app was built for (8090 for `dev-app.sh`) |
