---
examples: demo          # {config-map} pictures come from the demo's configuration
covers: {}
verified: {}
---

# The example configuration

The configuration of the framework's demo app (a contact book), generated
from its dump `cyrodracs_demo/db/demo.sql` at every docs build. Elements are written as *code : type*. Colours as in the text:
the code of an element in green, its type (a framework class) in blue,
fixed values on grey. How to read these pictures: {doc}`/concepts/configuration`.

## Each list and its building blocks

One picture per list in the view tree: the view node, the provider whose rows
it shows, the form it opens and the renderers of its columns.

```{config-map}
:per-view:
```

## All elements with their details

```{config-map}
:caption: All configuration elements with their fields and references. Click to enlarge.
:alt: Detailed diagram of all configuration elements of the demo with their fields and labelled references.
```
