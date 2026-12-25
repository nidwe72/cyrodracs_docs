---
covers:
  cyrodracs:
    - framework/src/main/java/sciens/cyrodracs/appconfig/FilterNodeType.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/FilterOperator.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/ColumnFilterType.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/SortDirection.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/FilterExecutor.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/ColumnFilterMetadataService.java
  cyrodracs_frontend: [lib/app/app_view.dart, lib/widgets/filters/column_filter_input.dart]
verified:
  cyrodracs: 511f421
  cyrodracs_frontend: 946db07
---

# Filters

A filter is a tree of **filter nodes**. Group nodes combine their children;
comparison nodes compare one attribute of the entity with a value. The same
tree format is used for the filter of an entity provider (configured) and for
the column filters a user types into a table header (built by the frontend).
Both are combined with AND, so a user can only narrow a configured list.
A list view uses only the provider's fixed conditions: a condition whose
value comes from an expression is left out there, because a list view has
no form to compute it from.

## Node types

```{enum-table} FilterNodeType
```

## Operators

The `field` of a comparison is an attribute path of the entity, e.g. `name`
or `country.code`. The value is text and is converted to the
attribute's type before comparing. `IN` compares with a list of values
(`values`); with no values it matches no row. When the value comes from an
expression, `IN` takes the list of a `LIST_VALUE` expression and every
other operator one value; the configuration check warns about a mismatch
(`LIST_VALUE_WITHOUT_IN`, `IN_WITHOUT_LIST_VALUE`).

```{enum-table} FilterOperator
```

## Column filter types

For each column of a list view the backend decides which filter input the
header shows, from the Java type at the end of the column's path. The
frontend turns what the user enters into comparison nodes as described.

```{enum-table} ColumnFilterType
```

## Sort direction

```{enum-table} SortDirection
```
