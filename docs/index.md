# cyrodracs documentation

Documentation for cyrodracs: the backend (`cyrodracs`), the Flutter frontend
(`cyrodracs_frontend`) and the SQLite databases (`cyrodracs_db`).

The development specifications live in `docs/specs/`. Their file names and
section IDs (e.g. `gridElement.md` G7.8, `columnFilters.md` CF3.4.3) are cited
in code comments, so they never change.

## Domain model

```{uml} diagrams/domain-entities.puml
:caption: Camera domain entities (package `sciens.cyrodracs.camera`)
```

```{toctree}
:caption: Specifications
:maxdepth: 1

specs/specifications
specs/appConfig
specs/dataForms
specs/dataBinding
specs/domainEntities
specs/viewIntegration
specs/frontendStyling
specs/expressions
specs/gridElement
specs/filteredEntitySelect
specs/graphql
specs/components
specs/columnFilters
specs/entityTableUnification
```
