---
examples: demo          # {cfg} names come from the demo's configuration
covers:
  cyrodracs:
    - framework/src/main/java/sciens/cyrodracs/appconfig/AppConfig.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/AppConfigTreeBuilder.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/AppConfigTypeSeeder.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/AppConfigMutationService.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/ViewDataService.java
  cyrodracs_demo:
    - db/demo.sql
    - src/main/java/demo/model/Contact.java
verified:
  cyrodracs: 7c61078
  cyrodracs_demo: cb605d9
---

# 0. The configuration

**In one sentence:** a cyrodracs application is a set of Java entity classes
plus a **configuration**: a tree of named building blocks that refer to each
other by name.

## The equation

> **application = framework + entity classes + configuration**

| Part | What it is | In the demo (a contact book) | Changes when … |
|---|---|---|---|
| **Framework** | the generic machinery: lists, forms, filters, the editor | the same for every application | the framework is developed further |
| **Entity classes** | Java classes for the records, one per table | {cls}`Contact`, {cls}`Address`, {cls}`Employment`, {cls}`Event`, … (ten in all) | the application needs a new kind of record (a developer's job) |
| **Configuration** | rows in the database that describe screens | the list {cfg}`persons <ViewNode>`, the form {cfg}`contactForm <DataForm>`, … | an administrator changes it in the config editor; takes effect at once |

Most of what you see on the screen comes from the third part. That is why
the rest of these concept pages are about the configuration.

## The five kinds of building blocks

| Building block | Answers the question | More |
|---|---|---|
| **Entity provider** ({cls}`EntityProvider`) | *Which* records? (type, filter, sort order) | {doc}`showing-data` |
| **Entity renderer** ({cls}`EntityRenderer`) | How does *one* record read as text? | {doc}`showing-data` |
| **View node** ({cls}`ViewNode`) | What is in the tree on the left? | {doc}`screens-and-navigation` |
| **Data form** ({cls}`DataForm`) | How is one record edited? | {doc}`building-a-form`, {doc}`related-data` |
| **Expression** ({cls}`Expression`) | What must be computed while the application runs? | {doc}`dynamic-forms` |

## One tree, connected by names

All building blocks hang in one tree under a root called `default`. Each has
a **code**, a name that is unique within its kind; view node codes are
unique in the whole view tree, at every level. Building blocks never
contain each other across kinds; they **refer to each other by code**, in
fields whose names end in `Ref`:

```text
AppConfig "default"
├── viewTree
│   └── ViewNode "grpContacts"
│       └── ViewNode "persons"      entityProviderRef: persons
│                                   dataFormRef:       contactForm
├── entityProviders
│   └── EntityProvider "persons"
├── entityRenderers
│   └── EntityRenderer "countryCaption"
├── dataForms
│   └── DataForm "contactForm"
└── expressions
    └── Expression "isPerson"
```

So the view {cfg}`persons <ViewNode>` does not contain its provider
{cfg}`persons <EntityProvider>`; it names it. (A view and a provider may
have the same code: codes are unique only within their kind.) The same
provider or renderer can therefore be used by many views and forms.

## Changes are checked

Every change in the config editor is checked before it takes effect. A
change that would break the configuration, such as a second element with
the same code, is rejected as a whole: nothing is saved, and the editor
shows the reason. Smaller problems do not stop a change but are listed in
the {ui}`Config issues` tab of the {ui}`Admin` tab, for example a reference
to a code that does not exist, or a data binding naming an attribute the
entity class does not have. When the backend loads a configuration with a
broken piece, it skips that piece, starts anyway and lists the problem
there too.

## The whole example configuration

The picture below is generated from the real configuration of the demo
every time these docs are built. Each box is one configuration
element, written as *code : type*; each arrow is one reference. The elements
are grouped by the kind of record they work with.

```{config-map}
:overview:
:caption: The demo's configuration at a glance. Every box is a configuration element: its code in green, its type (a framework class) in blue. Click to enlarge.
:alt: Overview diagram of all configuration elements of the demo, one area per kind of record (contacts, addresses, employments, events, countries, …), connected by their references.
```

What it shows: one area per kind of record. Most arrows run from a view to
its provider and form, and from forms to the providers and renderers of
their selection lists. Many views share a few forms and renderers: the seven
contact lists all open the same form {cfg}`contactForm <DataForm>`.

Each list with its building blocks, and the whole configuration with all
details: {doc}`/reference/example-config`.

## Entity types: where configuration meets code

Providers, renderers and forms say which kind of record they work with, by an
**entity type** such as `CONTACT` or `EVENT_SERIES`. Each entity type stands
for one entity class of the application: the backend finds them by itself
({cls}`EntityTypeRegistry`) and names each after its class
(`EventSeries` → `EVENT_SERIES`). A new kind of record still needs a
developer, who writes the entity class; see {doc}`/dev/howtos`. A stored
name that matches no entity class is listed under {ui}`Config issues`, and
the configuration editor refuses to store one.

## Common misunderstandings

- **"A view contains its list and its form."** It only names them. Deleting
  the view leaves provider and form untouched, and another view can use them.
- **"Renaming is safe."** Renaming a provider, renderer, form or expression
  does not update the building blocks that refer to it. They keep the old
  code; a list view whose provider is gone shows the error
  {ui}`EntityProvider '…' not found`, and the {ui}`Config issues` tab lists
  every such reference. (Only renaming a form element updates the
  `reloadOnChangeOf` entries that name it; deleting it removes them.)

## Check yourself

<details>
<summary>The view <em>Persons</em> and the view <em>Newsletter readers</em> both open the form <code>contactForm</code>. How many copies of that form are there in the configuration?</summary>

One. Both views refer to the same form by its code: {cfg}`contactForm <DataForm>`.
A change to the form shows up in both.
</details>

## As an administrator

The config editor (tab {ui}`Admin` → {ui}`Config editor`) shows this tree. The
{doc}`/admin/tutorial` builds the building blocks above one by one; every
field is listed in {doc}`/reference/config`.

## Under the hood

| Class | Role |
|---|---|
| {cls}`AppConfigTypeSeeder` | defines which building blocks and fields exist |
| {cls}`AppConfigTreeBuilder` | reads the rows and builds the tree in memory; skips and reports broken pieces |
| {cls}`AppConfigChangeService` | applies one change, rejects it if it adds a problem, then swaps in the new tree |
| {cls}`ConfigIntegrityChecker` | finds the smaller problems listed in {ui}`Config issues` |
| {cls}`AppConfig` | the root of the tree in memory |
| {cls}`EntityTypeRegistry` | the entity types: the application's entity classes, by name |

How the tree is loaded: {doc}`/dev/workflows/app-start`. How the editor
changes it: {doc}`/dev/workflows/config-editor`.
