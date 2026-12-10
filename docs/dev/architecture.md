---
covers: {}
verified: {}
---

# Architecture overview

Current state of the main models, as diagrams. Details are in the specs linked
from each section. The diagrams are hand-written from the code (sources in
`docs/../diagrams/`): when a model changes, update its diagram in the same piece
of work.

## Domain model

The camera domain: producers, lens mounts, which producers build for which
mount, and cameras. Spec: `domainEntities.md`.

```{uml} ../diagrams/domain-entities.puml
:caption: Camera domain entities (package `sciens.cyrodracs.camera`)
:alt: Class diagram of Camera, CameraProducer, CameraLensMount, CameraLensMount2CameraProducer and PhotoEquipmentMarketSegment
```

## AppConfig meta-model

The whole UI is configuration: one `AppConfig` tree with data forms, view
nodes, entity providers and renderers, and expressions. Child objects are
contained in the tree; other objects are referenced by their `code`
(fields ending in `Ref`). Specs: `appConfig.md`, `dataForms.md`,
`dataBinding.md`, `viewIntegration.md`, `expressions.md`, `gridElement.md`.

```{uml} ../diagrams/appconfig-model.puml
:caption: AppConfig meta-model (package `sciens.cyrodracs.appconfig`) — click to enlarge
:alt: Class diagram of the AppConfig tree: data forms, elements, view nodes, entity providers and renderers, expressions
```

## Storage model

The AppConfig tree is stored generically in two tables: `app_config_type`
describes the classes and fields (the schema side), `app_config_object` holds
one row per tree node (the instance side). The bootstrap DB tells the backend
which database to use. Spec: `appConfig.md`, sections *Persistence* and
*Bootstrap Database*.

```{uml} ../diagrams/storage-model.puml
:caption: AppConfig storage and bootstrap database
:alt: Table diagram of app_config_type, app_config_object and the bootstrap table APP_CONFIG_DATABASE
```
