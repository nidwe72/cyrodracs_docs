# cyrodracs documentation

cyrodracs is a framework for configuration-driven data applications: lists,
forms and filters are described in a configuration tree instead of being
programmed one by one. The camera catalog used throughout these docs is one
example application.

| If you want to … | read |
|---|---|
| understand what cyrodracs is | {doc}`intro/overview` |
| understand the ideas: providers, views, forms, … | {doc}`concepts/index` |
| find which element and field to change for a task | {doc}`concepts/cheat-sheet` |
| install, run or configure an application | {doc}`admin/index` |
| change the framework or build on it | {doc}`dev/index` |
| look up element types, operators, the API | {doc}`reference/index` |

```{toctree}
:caption: Introduction
:maxdepth: 1

intro/overview
intro/glossary
```

```{toctree}
:caption: Concepts
:maxdepth: 2

concepts/index
```

```{toctree}
:caption: Administrator Guide
:maxdepth: 2

admin/index
```

```{toctree}
:caption: Developer Guide
:maxdepth: 2

dev/index
```

```{toctree}
:caption: Reference
:maxdepth: 2

reference/index
```

```{toctree}
:caption: Specifications (internal)
:maxdepth: 2

specs/specifications
specs/areas/configuration-model
specs/areas/forms
specs/areas/lists
specs/areas/expressions
specs/areas/frontend
specs/areas/infrastructure
```
