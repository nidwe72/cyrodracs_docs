---
covers:
  cyrodracs:
    - src/main/java/sciens/cyrodracs/graphql
    - src/main/java/sciens/cyrodracs/appconfig/AppConfig.java
    - src/main/java/sciens/cyrodracs/appconfig/AppInfo.java
    - src/main/java/sciens/cyrodracs/appconfig/AppConfigStore.java
    - src/main/java/sciens/cyrodracs/appconfig/BindingCompletion.java
    - src/main/java/sciens/cyrodracs/appconfig/BindingProposalResponse.java
    - src/main/java/sciens/cyrodracs/appconfig/Coded.java
    - src/main/java/sciens/cyrodracs/appconfig/ConfigIssue.java
    - src/main/java/sciens/cyrodracs/appconfig/ColumnFilterMeta.java
    - src/main/java/sciens/cyrodracs/appconfig/ColumnFilterType.java
    - src/main/java/sciens/cyrodracs/appconfig/ContextBinding.java
    - src/main/java/sciens/cyrodracs/appconfig/DataForm.java
    - src/main/java/sciens/cyrodracs/appconfig/DataFormData.java
    - src/main/java/sciens/cyrodracs/appconfig/DataFormElement.java
    - src/main/java/sciens/cyrodracs/appconfig/DataFormElementType.java
    - src/main/java/sciens/cyrodracs/appconfig/DataFormEntityType.java
    - src/main/java/sciens/cyrodracs/appconfig/EditabilityRule.java
    - src/main/java/sciens/cyrodracs/appconfig/ElementState.java
    - src/main/java/sciens/cyrodracs/appconfig/EntityOption.java
    - src/main/java/sciens/cyrodracs/appconfig/EntityProvider.java
    - src/main/java/sciens/cyrodracs/appconfig/EntityRenderer.java
    - src/main/java/sciens/cyrodracs/appconfig/EntitySelectCandidates.java
    - src/main/java/sciens/cyrodracs/appconfig/EnumValuesResult.java
    - src/main/java/sciens/cyrodracs/appconfig/Expression.java
    - src/main/java/sciens/cyrodracs/appconfig/ExpressionType.java
    - src/main/java/sciens/cyrodracs/appconfig/FilterNode.java
    - src/main/java/sciens/cyrodracs/appconfig/FilterNodeType.java
    - src/main/java/sciens/cyrodracs/appconfig/FilterOperator.java
    - src/main/java/sciens/cyrodracs/appconfig/InjectableBaseClass.java
    - src/main/java/sciens/cyrodracs/appconfig/ParentLink.java
    - src/main/java/sciens/cyrodracs/appconfig/PendingChild.java
    - src/main/java/sciens/cyrodracs/appconfig/PickerCandidate.java
    - src/main/java/sciens/cyrodracs/appconfig/PickerCandidatesPagedResult.java
    - src/main/java/sciens/cyrodracs/appconfig/ResolvedDotPathValue.java
    - src/main/java/sciens/cyrodracs/appconfig/SortDirection.java
    - src/main/java/sciens/cyrodracs/appconfig/SortField.java
    - src/main/java/sciens/cyrodracs/appconfig/TableColumn.java
    - src/main/java/sciens/cyrodracs/appconfig/ValidityResult.java
    - src/main/java/sciens/cyrodracs/appconfig/ValidityRule.java
    - src/main/java/sciens/cyrodracs/appconfig/ViewNode.java
    - src/main/java/sciens/cyrodracs/appconfig/ViewNodeType.java
    - src/main/java/sciens/cyrodracs/appconfig/VisibilityRule.java
verified:
  cyrodracs: e54930d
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

```{graphql-schema}
```
