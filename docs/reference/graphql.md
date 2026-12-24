---
covers:
  cyrodracs:
    - framework/src/main/java/sciens/cyrodracs/graphql
    - framework/src/main/java/sciens/cyrodracs/appconfig/AppConfig.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/AppInfo.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/AppConfigStore.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/BindingCompletion.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/BindingProposalResponse.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/Coded.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/ConfigIssue.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/ColumnFilterMeta.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/ColumnFilterType.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/ContextBinding.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/DataForm.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/DataFormData.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/DataFormElement.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/DataFormElementType.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/EditabilityRule.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/ElementState.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/EntityOption.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/EntityProvider.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/EntityRenderer.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/EntitySelectCandidates.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/EnumValuesResult.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/Expression.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/ExpressionType.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/FilterNode.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/FilterNodeType.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/FilterOperator.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/InjectableBaseClass.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/ParentLink.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/PendingChild.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/PickerCandidate.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/PickerCandidatesPagedResult.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/ResolvedDotPathValue.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/SortDirection.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/SortField.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/TableColumn.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/ValidityResult.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/ValidityRule.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/ViewNode.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/ViewNodeType.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/VisibilityRule.java
verified:
  cyrodracs: a782468
---

# GraphQL API

The frontend talks to the backend only through GraphQL, at
`http://localhost:8080/graphql` (interactive browser: `/graphiql`). The schema
below is the one the backend serves. It is generated from the Java classes by
`JavaSchemaGenerator` plus the query and mutation definitions in
`GraphQLSchemaConfig`.

```{note}
This page shows a snapshot of the schema. When the backend's API changes,
`build.sh check` lists this page as stale; `./build.sh schema` writes a new
snapshot and marks the page as checked.
```

Trees come also as flat lists: `AppConfig.viewNodes` (every view node) and
`EntityProvider.filterNodes` (a provider's filter nodes), each node with the
id of its parent in `parentId`, so a client can build them at any depth. The
nested `AppConfig.viewTree` and `EntityProvider.filter` are deprecated: a
query reaches only the levels it writes out, and they stay only for web apps
on library 0.3.0.

```{graphql-schema}
```
