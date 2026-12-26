---
covers:
  cyrodracs: [framework/src/main/java/sciens/cyrodracs/appconfig/DataFormElementType.java]
  cyrodracs_frontend: [lib/basic/form_renderer_view.dart, lib/core/models/data_form_element.dart]
verified:
  cyrodracs: c452a4d
  cyrodracs_frontend: 52c0e97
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

How an element gets its value, choices, visibility and editability is
configured with the element's other fields; see {doc}`config`, type
`DataFormElement`.
