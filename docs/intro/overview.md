---
covers:
  cyrodracs:
    - src/main/java/sciens/cyrodracs/appconfig/AppConfig.java
    - src/main/java/sciens/cyrodracs/appconfig/AppConfigStore.java
    - src/main/java/sciens/cyrodracs/appconfig/DataFormEntityType.java
    - src/main/java/sciens/cyrodracs/camera
  cyrodracs_frontend:
    - lib/home_page.dart
    - lib/admin/admin_tab.dart
verified:
  cyrodracs: 69019a5
  cyrodracs_frontend: b3ac393
---

# What is cyrodracs?

cyrodracs is a **framework for data-centred web applications**: applications
that let people browse, search and edit structured records, such as a catalog,
an inventory or a register.

You do not program each list and each form; you **configure** them. A
configuration says, for example: "show all cameras made by Nikon, with the
columns {ui}`Name` and {ui}`Producer`; the edit icon of a row opens the camera
form; in that form, the lens mount field offers only mounts of the selected
producer". The framework turns that into a working web application.

## Framework and application: the camera catalog

The framework is the same for every application. What makes an application is
its **entity classes** (Java classes for its records) plus its configuration.

The one application built on cyrodracs today is a **catalog of film
cameras and lenses**: companies such as Leitz or Zeiss Ikon with their
roles (camera producer, lens producer), names over time and relations to
each other, brands with their owners (Voigtländer), producers such
as {rec}`Nikon <CameraProducer>` or {rec}`Minolta <CameraProducer>`, lens
mounts, cameras with their producer, lens mount and release year, and
14,049 lenses (7,999 lens models with 9,252 versions, each lens one version
on one mount), with their facts such as filter systems, lens hoods and focus
drives. It exists
to develop and demonstrate the framework; other application areas are
planned. Its configuration contains, among others:

- the list views {cfg}`lenses <ViewNode>`, {cfg}`lensModels <ViewNode>`
  and {cfg}`companies <ViewNode>`, first in the view tree,
- the list views {cfg}`Nikon <ViewNode>` and {cfg}`Minolta <ViewNode>`
  (cameras filtered by producer),
- the form {cfg}`cameraProducer <DataForm>`, which shows the lens mounts of
  a producer in an embedded table,
- the form {cfg}`camera <DataForm>`, whose lens mount selection list offers
  only mounts of the selected producer. A small piece of Java code stored in
  the configuration, the expression {cfg}`cameraMountFilter <Expression>`,
  computes that filter.

```{note}
The framework is not yet completely separate from this example. The entity
classes ({cls}`Camera`, {cls}`CameraProducer`, …) are Java code in the
backend, and a few framework places name them directly, for example the
list of entity types ({cls}`DataFormEntityType`).
{doc}`/dev/framework-vs-app` lists these places.
```

## How it fits together

```{uml} ../diagrams/overview.puml
:caption: The parts of a cyrodracs application. Names in blue are framework, orange application, green configuration.
:alt: Overview: the user works in the Flutter web frontend (App tab and Config editor), which talks GraphQL to the Spring Boot backend; the backend keeps the configuration in memory, runs services and expressions and uses the application's entity classes; appConfig.db holds configuration rows and record tables; appConfigBootstrap.db points to that database.
```

- **Frontend** (Flutter, runs in the browser). The app bar shows the
  application's name, a backend setting. The tab {ui}`App` shows the
  application: a tree of views on the left, lists and forms on the right. The
  {ui}`Config editor` (in the tab {ui}`Admin`) changes the configuration;
  {ui}`Config issues` next to it lists problems found in it.
- **Backend** (Java, Spring Boot). It offers one **GraphQL API**. It keeps the
  whole configuration in memory ({cls}`AppConfigStore`), checks every
  configuration change before it takes effect, reads and writes the records
  through the application's entity classes, and evaluates **expressions**:
  small pieces of logic stored in the configuration, compiled while the
  application runs; they only read data, never change it. A broken piece of
  configuration is skipped and reported; the backend still starts.
- **Database** (SQLite). One file, `appConfig.db`, holds both the
  configuration and the records. A second, tiny file (the *bootstrap*
  database, `appConfigBootstrap.db`) says which database file to use.

## What you configure

| Building block | What it describes |
|---|---|
| **Entity provider** ({cls}`EntityProvider`) | which records to show: an entity type, a filter, a sort order |
| **Entity renderer** ({cls}`EntityRenderer`) | how one record reads as text, e.g. a producer with its founding year |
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
