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
    - framework/src/main/java/sciens/cyrodracs/appconfig/ProviderListItem.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/ProviderListPage.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/ProviderListService.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/service/BuiltInLists.java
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
  cyrodracs: f68a90d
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

`providerList` is the generic list query: a list asked by name, an entity
provider and a renderer named by their codes (never template text), with a
`search` (one text, matched like a select's search: contains, any case,
over the renderer's search fields) and a `page` (from 0) of `size` items.
The renderer must draw the provider's entity type, else the answer is a
`BAD_REQUEST` error naming both. Search and filter run over the whole
table; the page only limits how many matches come back, at most
{codeval}`50 <cyrodracs/framework/src/main/java/sciens/cyrodracs/appconfig/service/ProviderListService.java MAX_PAGE_SIZE>`
(default {codeval}`25 <cyrodracs/framework/src/main/java/sciens/cyrodracs/appconfig/service/ProviderListService.java DEFAULT_PAGE_SIZE>`);
`totalCount` counts all matches and `size` is the size used. Without a
form the provider keeps only its fixed filter conditions, as in a list
view; `formFiltered` is true when it also filters by expression (those
parts were left out). Names starting with `cy:` are the framework's
built-in lists: `cy:elementTypes` (renderer `elementType`: {val}`Entity select`,
or `code`: `ENTITY_SELECT`) and `cy:enumValues:<Enum>` for the
configuration's enums (renderer `code`, e.g. `cy:enumValues:FilterOperator`);
their items carry a `code` and no `id`. A form's selects do not use this
query: they take their options from `evaluateDataForm` and search with
`entitySelectCandidates`, where the field's own filter applies.

```{graphql-schema}
```
