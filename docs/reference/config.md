---
covers:
  cyrodracs: [src/main/java/sciens/cyrodracs/appconfig/service/AppConfigTypeSeeder.java]
verified:
  cyrodracs: 587e720
---

# Configuration elements

The configuration of an application is one tree, stored in the database
(tables `app_config_type` for the allowed structure, `app_config_object` for
the values). The structure below is read from `AppConfigTypeSeeder` on every
docs build, so it always matches the code. Each heading is an element that
has fields; fields that are themselves elements link to their heading.

Fields with fixed values ("one of …") are listed in the other reference
pages: {doc}`element-types`, {doc}`filters`, {doc}`expression-types`.
`DataFormEntityType` lists the entity classes a configuration can refer to;
it currently holds the camera application's entities only:

```{enum-table} DataFormEntityType
```

```{config-tree}
```
