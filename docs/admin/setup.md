---
covers:
  cyrodracs:
    - src/main/resources/application.properties
    - src/test/resources/application.properties
    - src/main/java/sciens/cyrodracs/bootstrap/BootstrapDataSourceConfig.java
    - src/main/java/sciens/cyrodracs/appconfig/service/AppConfigTypeSeeder.java
    - src/main/java/sciens/cyrodracs/graphql/CorsConfig.java
    - start-backend.sh
    - tools/apply-migrations.sh
    - pom.xml
  cyrodracs_frontend:
    - start-frontend.sh
    - pubspec.yaml
    - lib/graphql_client.dart
    - lib/home_page.dart
verified:
  cyrodracs: c7f4d38
  cyrodracs_frontend: bbc2740
---

# Setup and operation

This page explains everything needed to run a cyrodracs application on one
machine: what to install, where the data lives, how to start and stop it, and
how to back it up.

```{important}
cyrodracs currently runs as a **development setup** on one machine. There is
no login, the backend accepts GraphQL requests from any web page
(`allowedOrigins("*")`), and the frontend talks to `http://localhost:8080`
(a build can be pointed at another address with
`--dart-define=BACKEND_URL=...`; the UI tests do that). Do not expose it on a
network.
```

## The parts

| Part | Folder | What it is |
|---|---|---|
| Backend | `cyrodracs/` | Java application (Spring Boot). Holds the data and the configuration, and answers GraphQL requests on port 8080. |
| Frontend | `cyrodracs_frontend/` | Flutter web application, runs in Chrome. Shows the application and the config editor. |
| Databases | `cyrodracs_db/` | SQLite files: the data and configuration, plus a small "bootstrap" file that says which database to use. |

All three folders sit side by side in one parent folder (here
`~/development/cyrodracs/`).

## Requirements

| Tool | Version | Used for |
|---|---|---|
| Java (JDK) | 17 or newer | the backend; Maven comes with the project (`./mvnw`) |
| Flutter SDK | Dart 3.5 or newer | building and running the frontend |
| Google Chrome | current | the frontend runs in Chrome |
| `sqlite3` | any 3.x | backups and looking into the databases |

The first backend start downloads the Java libraries through Maven and the
first frontend start downloads the Dart packages (`flutter pub get`); both need
internet once.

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
`cyrodracs/src/main/resources/application.properties`. The paths there are
absolute, so they must be adjusted after moving the folders:

```properties
app.bootstrap.path=/home/…/cyrodracs_db/appConfigBootstrap.db
app.default-db.url=jdbc:sqlite:/home/…/cyrodracs_db/appConfig.db
```

`app.default-db.url` is only used when the bootstrap file does not exist yet:
the backend then creates it with one row pointing to that URL.

```{warning}
**A wrong path does not cause an error.** If the bootstrap file or the
application database is not found, the backend silently creates new, empty
ones: Hibernate creates the tables, and an empty configuration with one root
named `default` is created ({cls}`AppConfigTypeSeeder`). The application then starts with no data. After
changing paths, check that your data shows up (for example, that the camera
list is not empty).
```

When the backend starts, it also adds any **missing configuration types** to
`app_config_type` (it never removes or changes existing ones), and Hibernate
adds missing tables and columns for the entities (`ddl-auto=update`). Existing
data is kept. The backend changes no other data at start: changes of
stored rows come as numbered migration scripts that a developer applies
with `cyrodracs/tools/apply-migrations.sh`; the backend log says at start
whether the database has all of them ("Database migrations: up to date",
otherwise a warning).

A **broken configuration does not stop the backend.** A piece that cannot be
loaded (for example an unknown enum value, a duplicate code or a
{attribute}`reloadOnChangeOf <DataFormElement>` naming a missing element) is
skipped and logged as a warning; the {ui}`Config issues` tab lists it.

Only SQLite is used. A PostgreSQL driver is included, but the database
dialect is set to SQLite in `application.properties`.

### Development and test databases

There is one test database: the UI-test snapshot
`photracs_tests_ui/snapshot/photracs.db`, versioned in git with the UI
tests. The backend's automated tests (`./mvnw test`) and the UI tests both
start from it, so tests never touch the real data: each test run works on a
fresh temporary copy with the test configuration
(`photracs_tests_ui/snapshot/test-config.sql`) applied, and the snapshot
itself is never written. The development database and the snapshot are
**not synchronized automatically**: a change of the configuration or the
database structure goes into both.

## Starting

1. **Backend:** `cyrodracs/start-backend.sh` (runs `./mvnw spring-boot:run`).
   It is ready when the log shows `Started CyrodracsApplication`. GraphQL is
   then available at `http://localhost:8080/graphql`, and an interactive
   query browser at `http://localhost:8080/graphiql`.
2. **Frontend:** `cyrodracs_frontend/start-frontend.sh` (runs
   `flutter pub get` and `flutter run -d chrome`). Chrome opens with the
   application. Start it after the backend.

The frontend has three tabs:

| Tab | What it shows |
|---|---|
| {ui}`App` | the application itself: the view tree on the left, lists and forms on the right |
| {ui}`Admin` | sub-tab {ui}`Config editor`: edit the configuration; sub-tab {ui}`Config issues`: problems and warnings found in the stored configuration. (The sub-tab {ui}`Config` only shows a generated test tree and is not related to the configuration.) |
| {ui}`Playground` | test pages used during development |

Changes saved in the config editor take effect at once, in the backend and
in the {ui}`App` tab: it reads the view tree again each time it is selected.
A list or form open there stays open while another tab is selected; a form
opened before a configuration change shows the notice
{ui}`The configuration has changed.` with a {ui}`Reload form` button.

## Stopping

Press `Ctrl+C` in the terminal of the backend and of the frontend (or `q` in
the Flutter terminal). Data is written to the database as soon as it is saved,
so nothing is lost when stopping.

## Backup and restore

`cyrodracs_db/backup.sh` copies `appConfig.db` and `appConfigBootstrap.db`
into `cyrodracs_db/backups/`, with a time stamp in the file name, e.g.
`appConfig_20260425_033449.db`. It uses SQLite's own backup command, so it is
safe while the backend is running.

```bash
cyrodracs_db/backup.sh              # back up, keep all older backups
cyrodracs_db/backup.sh --prune 5    # back up, keep only the 5 newest per file
```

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
cd cyrodracs
tools/apply-migrations.sh ../cyrodracs_db/appConfig.db --check   # last line: "<n> pending"
tools/apply-migrations.sh ../cyrodracs_db/appConfig.db           # applies the pending scripts
```

This works for every backup that has the ledger table `db_migration`
(every backup the apply script made, `…_pre_V<nnnn>.db`, and every newer
`backup.sh` copy). The older `appConfig_…` backups from before the ledger
existed, and the `test_…` files, have no ledger and cannot be brought
forward this way: the apply script would try to run every script from the
first one. The `appConfigBootstrap_…` copies have no ledger either; they hold
only the database path and need none. Check a backup first with
`sqlite3 <backup> ".tables db_migration"` (no output: no ledger).

## Troubleshooting

| Symptom | Likely cause |
|---|---|
| The application starts, but all lists are empty and the view tree shows nothing | wrong path in `application.properties` or in the bootstrap file: a new empty database was created (see the warning above) |
| `No active row found in APP_CONFIG_DATABASE` at startup | the bootstrap file exists, but no row has `active = 1` |
| The frontend shows network errors | the backend is not running, or not on port 8080 |
