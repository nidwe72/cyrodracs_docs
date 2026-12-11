---
covers:
  cyrodracs: [src/main/java/sciens/cyrodracs/appconfig/DataFormElementType.java]
  cyrodracs_frontend: [lib/basic/form_renderer_view.dart, lib/models/data_form_element.dart]
verified:
  cyrodracs: fe6f63b
  cyrodracs_frontend: 47b1f96
---

# Form element types

Every element of a data form has a `type`. It decides which input the form
shows. The list of values below is read from the backend enum on every docs
build; the last column is read from the Flutter form renderer and shows the
widget that draws the element. A value the Flutter renderer does not handle
would show up as **not rendered**.

```{enum-table} DataFormElementType
```

How an element gets its value, choices and visibility is configured with the
element's other fields; see {doc}`config`, type `DataFormElement`.
