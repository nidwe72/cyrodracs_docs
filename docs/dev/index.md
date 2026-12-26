---
covers: {}
verified: {}
---

# Developer Guide

For people who change the framework or build an application on it.

## Your path

| Step | Read | You learn |
|---|---|---|
| 1 | {doc}`/concepts/index` | the ideas, with the real example configuration; the same pages the administrators read |
| 2 | {doc}`architecture` | the map: layers, the concept map, which classes matter |
| 3 | {doc}`workflows/index` | what happens between a click and the database, one sequence diagram per workflow, in the order of the concept pages |
| 4 | {doc}`framework-vs-app` | where the framework still leans on an application (photracs, the demo), and how they are separated |
| 5 | {doc}`howtos` | recipes for typical changes: a new element type, a new entity, … |
| 5a | {doc}`widget-library` | the frontend library's public API: the libraries `widgets.dart` and `core.dart`, the widget registry (experimental, draft) |
| 6 | {doc}`testing` | the three test layers, running and writing UI tests |
| 7 | {doc}`demo-app` | the framework's own small application: what it is for, where its docs are (`cyrodracs_demo_docs`), its place in the tests and the gate |

```{toctree}
:maxdepth: 1
:hidden:

architecture
workflows/index
framework-vs-app
howtos
widget-library
testing
demo-app
```
