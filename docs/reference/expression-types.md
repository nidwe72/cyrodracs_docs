---
covers:
  cyrodracs:
    - framework/src/main/java/sciens/cyrodracs/appconfig/ExpressionType.java
    - framework/src/main/java/sciens/cyrodracs/appconfig/InjectableBaseClass.java
    - framework/src/main/java/sciens/cyrodracs/expression/ExpressionResolver.java
verified:
  cyrodracs: a21191c
---

# Expression types

An **expression** computes a value at runtime instead of storing it in the
configuration: a filter that depends on what is selected in a form, a rule
that hides a field, a list of allowed values. Expressions are evaluated in the
backend with a context that holds the entity being edited (`editor`) and the
current form values (`formState`).

## Expression types

```{enum-table} ExpressionType
```

## Base classes for injectables

Injectables are Java code stored in the configuration and compiled when they
are first used. The code is a subclass of one of these base classes;
`execute()` sets the result.

```{enum-table} InjectableBaseClass
```
