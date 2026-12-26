---
examples: demo          # {cfg} names come from the demo's configuration
covers:
  cyrodracs:
    - framework/src/main/java/sciens/cyrodracs/appconfig/AppConfig.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/AppConfigStore.java
  cyrodracs_frontend:
    - lib/home_page.dart
    - lib/admin/admin_tab.dart
  cyrodracs_demo:
    - db/demo.sql
    - src/main/java/demo/model
  photracs:
    - src/main/java/photracs/model
verified:
  cyrodracs: 5350db1
  cyrodracs_frontend: fee6982
  photracs: c676ec0
  cyrodracs_demo: 83b4efd
---

# What is cyrodracs?

cyrodracs is a **framework for data-centred web applications**: applications
that let people browse, search and edit structured records, such as a catalog,
an inventory or a register.

You do not program each list and each form; you **configure** them. A
configuration says, for example: "show all persons, with the columns
{ui}`Last name` … {ui}`Nationality`; the edit icon of a row opens the
contact form; in the employment form, the workplace field offers only
addresses of the selected employer". The framework turns that into a
working web application.

## Framework and applications

The framework is the same for every application. What makes an application
is its **entity classes** (Java classes for its records) plus its
configuration. Two applications are built on cyrodracs today:

- The framework's own **demo app**, a small **contact book**: persons and
  organisations with their addresses, phone numbers and tags, employments
  of persons at organisations, event series with their events and the
  registrations of attendees, and the countries of the world. It is small
  on purpose, shows each feature of the framework once, and is where these
  docs take their examples from ({doc}`/admin/setup` shows how to start it;
  its own docs site is the demo's documentation).
- **photracs**, a catalog of film cameras and lenses, with its own
  repositories and docs site. It is the large, real application the
  framework grew out of.

The demo's configuration contains, among others:

- the list views {cfg}`contacts <ViewNode>` ({ui}`All contacts`),
  {cfg}`persons <ViewNode>` and {cfg}`organisations <ViewNode>` (contacts
  filtered by their kind), in the group {cfg}`grpContacts <ViewNode>`,
- the form {cfg}`contactForm <DataForm>`, which shows a contact's addresses
  in an embedded table and shows other fields for a person than for an
  organisation,
- the form {cfg}`employmentForm <DataForm>`, whose workplace selection list
  offers only addresses of the selected employer. A small piece of Java code
  stored in the configuration, the expression
  {cfg}`addressesOfEmployerFilter <Expression>`, computes that filter.

```{note}
The framework names no application class: it finds an application's entity
classes ({cls}`Contact`, {cls}`Address`, … in the demo) by the setting
`cyrodracs.app.model-package`. A few soft assumptions remain, such as the
delete confirmation that shows a row's `name` column.
{doc}`/dev/framework-vs-app` lists them.
```

## How it fits together

```{uml} ../diagrams/overview.puml
:caption: The parts of a cyrodracs application. Names in blue are framework, orange application, green configuration.
:alt: Overview: the user works in the Flutter web frontend (App tab and Config editor), which talks GraphQL to the Spring Boot backend; the backend keeps the configuration in memory, runs services and expressions and uses the application's entity classes; the application database (demo.db in the demo) holds configuration rows and record tables; a bootstrap database (demoBootstrap.db) points to it.
```

- **Frontend** (Flutter, runs in the browser). The app bar shows the
  application's name, a backend setting. The tab {ui}`App` shows the
  application: a tree of views on the left, lists and forms on the right. The
  {ui}`Config editor` (in the tab {ui}`Admin`) changes the configuration;
  {ui}`Config issues` next to it lists problems found in it, and
  {ui}`Widgets` shows every input widget of the forms on sample values.
- **Backend** (Java, Spring Boot). It offers one **GraphQL API**. It keeps the
  whole configuration in memory ({cls}`AppConfigStore`), checks every
  configuration change before it takes effect, reads and writes the records
  through the application's entity classes, and evaluates **expressions**:
  small pieces of logic stored in the configuration, compiled while the
  application runs; they only read data, never change it. A broken piece of
  configuration is skipped and reported; the backend still starts.
- **Database** (SQLite). One file holds both the configuration and the
  records: `demo.db` in the demo. A second, tiny file (the *bootstrap*
  database, `demoBootstrap.db` in the demo) says which database file to
  use.

## What you configure

| Building block | What it describes |
|---|---|
| **Entity provider** ({cls}`EntityProvider`) | which records to show: an entity type, a filter, a sort order |
| **Entity renderer** ({cls}`EntityRenderer`) | how one record reads as text, e.g. a country with its code: {ui}`Austria (AT)` |
| **View node** ({cls}`ViewNode`) | an entry in the view tree: a list of records, a folder, or a page of text |
| **Data form** ({cls}`DataForm`) | the form for editing one record, made of form elements |
| **Form element** ({cls}`DataFormElement`) | one field: text input, date picker, selection of a related record, embedded table, … |
| **Expression** ({cls}`Expression`) | computed values: a filter that depends on the form, a rule that hides a field |

## Where to go next

1. **Learn the ideas:** {doc}`/concepts/index`. Start with
   {doc}`/concepts/notation`: it explains how these docs show the different
   kinds of names (classes, configuration elements, screen texts, …). Then
   {doc}`/concepts/configuration` and {doc}`/concepts/showing-data`.
2. **Run an application, configure it:** {doc}`/admin/index` — setup, a
   tutorial and how-to recipes.
3. **Understand or change the code:** {doc}`/dev/index` — architecture, and
   workflows that follow a click through all layers down to the database.

To look things up: the {doc}`glossary` explains the terms, the
{doc}`/reference/index` lists every configuration field and allowed value.
