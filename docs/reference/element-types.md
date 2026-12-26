---
covers:
  cyrodracs: [framework/src/main/java/sciens/cyrodracs/appconfig/DataFormElementType.java, framework/src/main/java/sciens/cyrodracs/appconfig/DisplayTone.java]
  cyrodracs_frontend: [lib/basic/form_renderer_view.dart, lib/core/models/data_form_element.dart, lib/core/display.dart]
verified:
  cyrodracs: 5350db1
  cyrodracs_frontend: 1a209bc
---

# Form element types

Every element of a data form has a `type`. It decides which input the form
shows. The list of values below is read from the backend enum on every docs
build; the last column is read from the Flutter form renderer and shows the
widget that draws the element. A value the Flutter renderer does not handle
would show up as **not rendered**.

```{enum-table} DataFormElementType
```

In a form, an element whose type the frontend does not know, or that has no
type, shows a placeholder with the error {ui}`Unknown element type '…'`
instead of a guessed input (`DataFormElement.resolveType`). An element that
may not be edited is shown read-only instead of with the widget above: as
text with a lock icon, an `ENTITY_SELECT` as the label of the selected
record. A `GRID` that is not editable is a read-only table: it shows its
rows, but offers no add, edit or delete (`DataFormElement.isReadOnlyGrid`).

The display types `ALERT`, `BADGE`, `CHIP`, `CARD` and `STATUS_DOT` show
the bound value and never write it, whatever their `Editable` says
(`DataFormElement.canWrite`); a form does not send them on save. Their
colour is the element's tone:

```{enum-table} DisplayTone
```

The value is drawn as text the way a locked value shows it (a list joined
by commas); a dotted binding such as `nationality.name` gets its value
from the form's evaluation, like a read-only field. The configuration
check warns about a display element that is editable (`DISPLAY_EDITABLE`)
and about a tone on any other element (`TONE_WITHOUT_DISPLAY`).

How an element gets its value, choices, visibility and editability is
configured with the element's other fields; see {doc}`config`, type
`DataFormElement`.
