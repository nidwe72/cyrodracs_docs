---
covers:
  cyrodracs:
    - src/main/java/sciens/cyrodracs/appconfig/DataForm.java
    - src/main/java/sciens/cyrodracs/appconfig/DataFormElement.java
    - src/main/java/sciens/cyrodracs/appconfig/DataFormElementType.java
    - src/main/java/sciens/cyrodracs/appconfig/DataFormEntityType.java
    - src/main/java/sciens/cyrodracs/appconfig/service/DataBindingService.java
    - src/main/java/sciens/cyrodracs/appconfig/service/DataFormPersistenceService.java
    - src/main/java/sciens/cyrodracs/graphql/controller/DataMutationController.java
  cyrodracs_frontend:
    - lib/app/app_view.dart
    - lib/basic/form_renderer_view.dart
    - lib/models/data_form_element.dart
    - lib/app_config_editor/app_config_detail_panel.dart
verified:
  cyrodracs: adca997
  cyrodracs_frontend: 106b159
---

# 3. Building a form

**In one sentence:** a **data form** ({cls}`DataForm`) names an entity type
and lists its **form elements** ({cls}`DataFormElement`); each element has a
type that decides the input on the screen and a **data binding** that names
the attribute of the record it shows and changes.

## What you see, and where it comes from

```{raw} html
:file: ../diagrams/form-camera.svg
```

*The form {cfg}`camera <DataForm>` while the camera {rec}`Nikon D1 <Camera>`
is edited from the list {ui}`Nikon` (schematic). Hover over a number for a
short explanation, click it to jump to its row below.*

| # | On the screen | Comes from | In the example |
|---|---|---|---|
| <span id="marker-1">1</span> | the path {ui}`Nikon` → {ui}`Nikon #132` above the form | the list's **data form**, named in {attribute}`dataFormRef <ViewNode>` of the view node | the list {cfg}`Nikon <ViewNode>` opens {cfg}`camera <DataForm>`, whose entity type is `CAMERA`; the edit icon of the row {rec}`Nikon D1 <Camera>` loads that record |
| <span id="marker-2">2</span> | a text field with {ui}`Nikon D1` | element {cfg}`name <DataFormElement>` | type `INPUT_STRING`, binding {attribute}`name <Camera>`, mandatory |
| <span id="marker-3">3</span> | a selection list showing {ui}`Nikon (1917-07-Now)` | element {cfg}`cameraProducer <DataFormElement>` | type `ENTITY_SELECT`, binding {attribute}`producer <Camera>`, mandatory; choices from the provider {cfg}`cameraProducers <EntityProvider>`, as text through the renderer {cfg}`cameraProducerName <EntityRenderer>` |
| <span id="marker-4">4</span> | a second selection list, here {ui}`(none)` | element {cfg}`cameraLensMount2CameraProducer <DataFormElement>` | type `ENTITY_SELECT`, binding {attribute}`cameraLensMount2CameraProducer <Camera>`; shown only once a producer is chosen, and offers only that producer's lens mounts (Nikon has none assigned yet) |
| <span id="marker-5">5</span> | a month field with {ui}`1999-01` | element {cfg}`releaseYear <DataFormElement>` | type `DATE_PICKER__YEAR_MONTH`, binding {attribute}`releaseYear <Camera>`; the calendar icon opens a month picker |
| <span id="marker-6">6</span> | the button {ui}`Submit` | automatic, in every form | sends all values in one request; the backend saves the record and the list comes back |
| <span id="marker-7">7</span> | the label above each field | the element's **code** | {ui}`cameraProducer` |

Only the elements 2–5 and their order are configured. The path, the layout
(one field per line, in the order of the elements) and {ui}`Submit` come with
every form.

## The building blocks of a form

```{config-map}
:focus: DataForm:camera
:depth: 1
:caption: The form camera with its four elements and the building blocks they use, generated from the real configuration.
:alt: Diagram: form camera with entity CAMERA and the elements name, cameraProducer, cameraLensMount2CameraProducer and releaseYear; the two selection lists use providers cameraProducers and mountsForCamera and renderers cameraProducerName and mountMappingCaption; the lens mount element has the visibility rule isCameraProducerSelected.
```

**The form: which kind of record?** A data form has a code and an
{attribute}`entity <DataForm>`: the entity type of the records it edits.
{cfg}`camera <DataForm>` has the entity type `CAMERA`, so it edits records of
the class {cls}`Camera`. The list of entity types is fixed in the code
({cls}`DataFormEntityType`) and is currently camera-specific. A form without
an entity type saves nothing: {ui}`Submit` only lists the typed-in values
below the button.

**The elements: which inputs, in which order?** The form's
{attribute}`elements <DataForm>` appear on the screen in the order they were
added, each on its own line. An element has a **code**, unique within the
form, and a {attribute}`type <DataFormElement>` ({cls}`DataFormElementType`).
The type decides the widget: `INPUT_STRING` a text field, `ENTITY_SELECT` a
selection list of related records, `DATE_PICKER__YEAR_MONTH` a month field,
and so on. All types and their widgets: {doc}`/reference/element-types`.

**The data binding: which attribute?** The element's
{attribute}`dataBinding <DataFormElement>` names one attribute of the entity
class. That attribute is what the field shows when the form opens and what
{ui}`Submit` writes back. Code and binding are independent: the element
{cfg}`cameraProducer <DataFormElement>` binds the attribute
{attribute}`producer <Camera>`. If an element has no binding, its code is used
as the attribute name.

```text
element cameraProducer  ──dataBinding──▶  Camera.producer
        ENTITY_SELECT                        (a CameraProducer record)
```

The binding is stored as text, the attribute name; it is not checked when you
save the configuration. It is checked when a form is opened or saved: the
record must have a getter and a setter for it.

**Mandatory: must it be filled?** With {attribute}`mandatory <DataFormElement>`
set to `true`, the form cannot be saved while the field is empty. In
{cfg}`camera <DataForm>`, {cfg}`name <DataFormElement>` and
{cfg}`cameraProducer <DataFormElement>` are mandatory. The check runs when
{ui}`Submit` reaches the backend; the message reads
{ui}`Error: Field 'cameraProducer' is mandatory and must not be empty`, and
nothing is saved.

```{known-issue}
The check only rejects a missing value, not an empty text: a text field left
empty sends an empty text and passes. The form also does not mark mandatory
fields in advance.
```

```{known-issue}
The label of a field is the element code ({ui}`cameraProducer`); there is no
separate label text yet. Choose codes users can read.
```

## What happens on open and on Submit

1. **Open.** A click on the edit icon of a row, or on {ui}`+` above the list,
   opens the view's data form. For an existing record the backend reads, for
   every element, the bound attribute: a text, a month, or, for a related
   record, its id. Each field starts with that value. A new record starts with
   empty fields.
2. **Edit.** The user changes fields. A selection list shows the related
   record as text (the renderer), but its value is the record's id.
3. **Submit.** The form sends one request with a value per element, keyed by
   element code. The backend ({cls}`DataFormPersistenceService`) loads the
   record (or creates a new one), sets each value through the bound
   attribute, converts it to the attribute's type (text, numbers, true/false,
   month; an id becomes the related record), checks mandatory fields and the
   other rules, and saves. If one check fails, nothing is saved and the
   message appears below {ui}`Submit`. On success the form closes and the list
   reloads.

Attributes without an element are not touched. {cls}`Camera` also has the
attribute {attribute}`photoEquipmentMarketSegment <Camera>`; the form
{cfg}`camera <DataForm>` does not show it, and saving the form leaves its
value as it is.

```{known-issue}
Some field types do not show the stored value when an existing record is
opened: among them `INPUT_NUMBER`, `INPUT_EMAIL` and `TEXTAREA`. They start
empty, and Submit overwrites the stored value with an empty one. Until this is
fixed, use only `INPUT_STRING`, the date pickers and `ENTITY_SELECT` for
existing data, as the camera catalog does.
```

```{known-issue}
Saving an attribute that holds a fixed list of values (an enum, such as
{attribute}`photoEquipmentMarketSegment <Camera>`) or a full date
(`LocalDate`, element type `DATE_PICKER`) may fail: the backend does not yet
convert these values. Test such a field before relying on it.
```

## What comes next

- **Selection lists and embedded tables.** Where the choices of an
  `ENTITY_SELECT` come from, and how a `GRID` element shows related records
  inside the form: {doc}`related-data`.
- **Fields that depend on each other.** Why
  {cfg}`cameraLensMount2CameraProducer <DataFormElement>` appears only after a
  producer is chosen, and why it then offers only that producer's mounts:
  {doc}`dynamic-forms`.

## Common misunderstandings

- **"The element code must be the attribute name."** Only if there is no
  data binding. {cfg}`cameraProducer <DataFormElement>` binds
  {attribute}`producer <Camera>`; the code is the name of the field within the
  form.
- **"A selection list stores the text it shows."** It stores the id of the
  chosen record. {ui}`Nikon (1917-07-Now)` is only how the renderer
  {cfg}`cameraProducerName <EntityRenderer>` shows the record
  {rec}`Nikon <CameraProducer>`; changing the renderer changes no data.
- **"Mandatory is checked while typing."** It is checked once, in the
  backend, after {ui}`Submit`.
- **"A form shows all attributes of the record."** It shows only its
  elements. Attributes without an element are neither shown nor changed.

## Check yourself

<details>
<summary>You add an element <code>segment</code> of type <code>INPUT_STRING</code> to the form <code>camera</code>, without a data binding. What happens on Submit?</summary>

Without a binding the code is used as the attribute name, and {cls}`Camera`
has no attribute `segment`. Submit fails with
{ui}`Error: No setter found for field 'segment' on Camera`; opening an
existing camera fails too. Set the binding to the real attribute, here
{attribute}`photoEquipmentMarketSegment <Camera>` (and see the known issue on
enum values above).
</details>

<details>
<summary>A user picks the producer <em>Nikon</em> in the form <code>camera</code> and clicks Submit. What value does the form send for <code>cameraProducer</code>?</summary>

The id of the record {rec}`Nikon <CameraProducer>`, not its text. The backend
loads that record and puts it into {attribute}`producer <Camera>`.
</details>

## As an administrator

The {doc}`/admin/tutorial` builds the form {cfg}`camera <DataForm>` in
[step 3](../admin/tutorial.md#step-3-a-data-form): set the entity type first,
then add the elements; while you type a data binding, the editor proposes the
attributes of the entity class, and choosing a related record sets the type to
`ENTITY_SELECT`. A list view uses the form in
[step 4](../admin/tutorial.md#step-4-a-list-view). Mandatory fields:
[how-to](../admin/howtos.md#required-fields) (the editor has no input for
`mandatory` yet; see
[Set a field the editor does not show](../admin/howtos.md#set-a-field-the-editor-does-not-show)).

## Under the hood

| Class | Role |
|---|---|
| {cls}`DataForm`, {cls}`DataFormElement` | the form and its elements, in memory |
| {cls}`DataFormElementType`, {cls}`DataFormEntityType` | the fixed lists of element types and entity types |
| {cls}`DataBindingService` | proposes attributes and a fitting element type in the config editor |
| {cls}`AppView` (Flutter) | opens the form from a list, keeps the path of open forms |
| {cls}`FormRendererView` (Flutter) | draws the elements, sends the values on {ui}`Submit` |
| {cls}`DataFormPersistenceService` | loads the values, applies them to the record, checks and saves |

Step by step, from the edit click to the database:
{doc}`/dev/workflows/forms`.
