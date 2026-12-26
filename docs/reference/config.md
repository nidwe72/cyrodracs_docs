---
examples: demo          # the entity types come from the demo
covers:
  cyrodracs: [framework/src/main/java/sciens/cyrodracs/appconfig/service/AppConfigTypeSeeder.java, framework/src/main/java/sciens/cyrodracs/appconfig/EntityTypeRegistry.java]
verified:
  cyrodracs: 5350db1
---

# Configuration elements

The configuration of an application is one tree, stored in the database
(tables `app_config_type` for the allowed structure, `app_config_object` for
the values). The structure below is read from `AppConfigTypeSeeder` on every
docs build, so it always matches the code. Each heading is an element that
has fields; fields that are themselves elements link to their heading.

Fields with fixed values ("one of …") are listed in the other reference
pages: {doc}`element-types`, {doc}`filters`, {doc}`expression-types`.

(entity-types)=
## Entity types

A form, an entity provider and an entity renderer each name the entity type
they work on (fields `entity` and `entityType`, stored as text). The entity
types are not listed by hand: the backend's `EntityTypeRegistry` finds them
at start in the JPA metamodel, as the entity classes of the package the
setting `cyrodracs.app.model-package` names (sub-packages included), and
derives each name from the class name (`EventSeries` becomes
`EVENT_SERIES`, `Contact2Tag` becomes `CONTACT_2_TAG`). A stored name that is not
one of them is listed under Config issues as `UNKNOWN_ENTITY_TYPE` and
ignored; a change that would store one is refused. The GraphQL query
`entityTypeNames` returns the list, alphabetically. In the demo, from which
these docs take their examples, they are:

```{entity-type-table}
```

## Elements

```{config-tree}
```
