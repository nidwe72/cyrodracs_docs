---
status: partial
topic: "Validity rules of form elements: a true/false expression per field, its message, the check call and the server refusal"
area: forms
status_note: "Server part shipped (topic CW51A, phase W5a); the form's part (messages under the fields, when a field is checked) comes in phase W5b, VR7."
shipped: 2026-12-15
---

# Validity Specification

Framework concept FC1 of topic CW51A (decided with the user in rounds 22–45 on
the parley page `cw51a`, "FC1 in one place", reviews 3–6). It shares its
shape with the visibility rule (`expressions.md` E3) and the editability
rule (`editability.md` ED1.2), and keeps room for a later ValueExpression
(`valueExpression.md` VE2).

## VR1 Configuration

### VR1.1 One rule per element

A form element can have one `ValidityRule`. Its child
`ValidityExpressionRef` names a `BOOLEAN_VALUE` expression:

```
focalTo : DataFormElement
  └─ focalToRule : ValidityRule
       └─ focalToNotBelowFrom : ValidityExpressionRef
```

`true` = the value is fine. `false` = a message for the field, and the
record is not saved. The expression sees the whole record (cross-field rules
such as "year to is not before year" work).

### VR1.2 Types

| code | parent | fieldName | collection | enum | javaType |
|---|---|---|---|---|---|
| `ValidityRule` | `DataFormElement` | `validityRule` | false | false | `…appconfig.ValidityRule` |
| `ValidityExpressionRef` | `ValidityRule` | `expressionRef` | false | false | `java.lang.String` |

`AppConfigTypeSeeder` makes sure both exist; the framework-only migration
`V0016__validity_rule_types.sql` gives the dev database and the UI-test
snapshot the identical rows. `AppConfigTreeBuilder` builds
`DataFormElement.validityRule` (class `ValidityRule`: `code`,
`expressionRef`); it is part of the GraphQL type `DataFormElement` like
`visibilityRule`.

## VR2 Expression and message

### VR2.1 The message comes from the expression

`BooleanInjectable` implements `ValidityMessage` (`getMessage()`, default
`null`). The class header of an expression is generated, so an expression
cannot add `implements` itself; an `INJECTABLE_CLASS` body overrides
`getMessage()`:

```java
private String message;
@Override public void execute() {
    CameraLensModel m = (CameraLensModel) getInjectionContext().getEditorEntity();
    Integer y = m == null ? null : m.getYear();
    message = "Year must be between 1700 and " + (Year.now().getValue() + 1) + ".";
    setResult(y == null || (y >= 1700 && y <= Year.now().getValue() + 1));
}
@Override public String getMessage() { return message; }
```

A snippet (`INJECTABLE_SNIPPET`) cannot override it and always gets the
standard text **"Invalid value"**, as does a class whose `getMessage()`
returns null or blank. `getMessage()` runs after `execute()` on the
caller's thread, outside the time limit: work out the text in `execute()`
and only return it. Messages are plain text in one language; translated
messages come with internationalization (roadmap).

`InjectableExecutor.executeValidity` runs the expression and returns
`ValidityOutcome(valid, message)`; `ExpressionResolver.resolveValidity`
refuses an expression that is not `BOOLEAN_VALUE` (the same check as
`resolveBoolean`).

### VR2.2 Empty values are the rule's business

The framework never skips a rule because the field is empty (review 6,
R6-3). "An empty field is valid; filling it is the mandatory check's job" is
a writing rule for expressions: a rule starts with "my value is null →
true". A pair rule ("fill in 'to' as well") is the exception: it must
fail exactly when its own field is empty.

### VR2.3 Rules of a row form and the parent

A row of a parent that is not saved yet is checked without its parent
(VR7.3). A rule of the row form that reads the parent treats a missing
parent as fine (returns true); it is checked again with the real parent
on the outer Save.

### VR2.4 A rule that cannot decide

A rule that throws, or whose `execute()` never calls `setResult`, gives
the message **"Could not be checked"** on its field and blocks the save;
the cause is logged (warning) with the form, element and expression. It
never fails the whole form.

## VR3 The check

### VR3.1 One code path for check and Save

`DataFormPersistenceService.checkRecord` is the check of a record. It runs
in a read-only transaction (`checkBeforeSave` before every save, `check`
for the check call), on the record **as it would be saved**: the stored
record (`entityManager.find`) with the form values put on it, exactly as
Save does, or a new record. Nothing is written; the persistence context is
cleared afterwards. Order:

1. editability rules decide which elements are locked for this record; the
   values of locked elements are dropped (`editability.md` ED2.4);
2. the form values are put on the record; a value of the wrong kind is not
   set and becomes a message (VR4);
3. visibility rules on that record decide which elements are hidden (VR5);
4. per element, in form order: its wrong-kind message, or "Could not be
   checked" for an undecided visibility rule, or its validity rule if the
   element applies (writable for this record, not hidden, value set);
5. the selected values of filtered selects (`filteredEntitySelect.md`);
6. each pending row, recursively, with the record as its bound parent.

A later ValueExpression step goes at the start (VE2.1).

### VR3.2 Collect or stop

`checkRecord` reports through a collector. Before a save it throws at the
first problem (`IllegalArgumentException`, shown by the form like any save
error): `Field 'e2eVYear': Year must be between 1700 and 2100.` The check
call collects every message.

A message of a pending row names the row: before a save
`Table 'e2eVPModels' row 2: field 'e2eVYear': …`; in the check call it
belongs to the table element (`element = e2eVPModels`) with the text
`Row 2: field 'e2eVYear': …`. Nested rows add `table 'x' row n: `.

### VR3.3 Query `checkDataForm`

```graphql
checkDataForm(input: DataFormDataInput!): [ValidityResult!]!

type ValidityResult {
  element: String!
  message: String!
}
```

Same input as `saveDataFormData` (values by element code, `entityId`,
`parent`, `pendingChildren`); an empty list means the record would pass.
It is one server call (VE2.1); the result names its element and the page
decides where to show the message (VE2.3). `ElementState` and
`evaluateDataForm` are unchanged: validity is not part of the form's
evaluation (review 3, R3-11).

### VR3.4 Save checks again

Save (`DataFormSaveService.save`) runs `checkBeforeSave`, then the write.
It never relies on an earlier check answer; the server refuses a record
that breaks a rule whatever the browser did.

## VR4 Wrong kind of value

`ValueConverter` throws `InvalidValueException` with a short text for the
field: "whole number expected" (19.5 in an `Integer` field), "number too
large" (out of the type's range; also "1e400", which `Double.valueOf`
reads as infinity); other cases give the converter's text
("'abc' is not a valid Double value"). Where the check puts the form
values on the record, such a value is left unset and reported under its
element; the element's validity rule does not run. Only number formats
have short texts now; an e-mail check comes with the front-end checks
(roadmap).

`EditorEntityBuilder` (the record the form's evaluation, filtered selects
and tables give to their expressions) leaves an attribute with such a value
empty instead of failing: the rest of the form keeps working while 19.5
stands.

## VR5 Hidden and locked fields

### VR5.1 The server decides what is hidden

The check runs every visibility rule of an element the form may write for
this record, with `editor` = the record with the form values applied and
`formState` from the values (keys = element codes). It does not trust the
browser.

### VR5.2 A hidden field is saved empty (K12 A)

A field hidden by its visibility rule does not apply: its validity rule is
skipped, its value is set empty (on the record and in the values the save
writes, also when the form did not send it), and it is not mandatory.
`checkBeforeSave` returns the hidden elements per record
(`DataFormPersistenceService.CheckedRecord`, the main record and each
pending row); `save` / `saveWithChildren` take it and
`checkMandatoryFields` skips them. Nothing is added to the GraphQL types
`DataFormData` or `PendingChild`. The one place that decides is
`appliesTo(element, hidden)`: a field with a ValueExpression will apply
although hidden (VE2.4).

### VR5.3 A visibility rule that cannot decide

On the save path a visibility rule that throws or gives no answer keeps
the value and gives "Could not be checked" on that field, so the save is
blocked (review 6, R6-2): a failing rule must never empty a stored value.
(In the form's evaluation the field is shown as hidden, unchanged.)

### VR5.4 A locked field keeps its stored value

An element that is not writable for this record (`Editable` false, or its
editability rule says no) keeps its stored value: the form value is
dropped (`editability.md` ED2.4) and its validity rule is skipped, so a
rule on a field the user cannot change never blocks a save.

## VR6 Integrity check

`ConfigIntegrityChecker` reports for a validity rule:

- `DANGLING_REFERENCE` (warning): the expression does not exist;
- `WRONG_EXPRESSION_KIND` (warning): the expression is not `BOOLEAN_VALUE`;
- `INCOMPLETE_VALIDITY_RULE` (warning): the rule names no expression; it
  checks nothing.

## VR7 The form (phase W5b, planned)

Built in phase W5b; decided in `fc1-design` §3 and §7 (K6 B, R3-2, R3-4,
R3-5, R3-7, R3-10):

### VR7.1 When a field is checked

A new record is not checked on opening; a stored record once. Then on
leaving a field whose value changed since its last check (text, number,
e-mail, password, long text, date, time, year–month), on change for picked
values (dropdown, radio, checkbox, toggle, record select, multi-select),
the slider on let-go. Focus moving inside one element is not leaving;
typing hides the field's own message; messages show only under touched
fields (Save shows all); calls are numbered and older answers dropped.
If the check call fails (network), nothing is blocked.

### VR7.2 Where a message shows

Under every field there is always a message place (empty when fine), so a
message appearing does not rebuild the field. The page places a message by
its element (VE2.3).

### VR7.3 Save and row editors

Save: mandatory fields and formats, then a fresh check, then the save. The
Submit of a row editor whose parent is not saved yet runs the check without
the parent (VR2.3).

## VR8 Tests

Backend `ValidityRuleTest` on the test forms `e2eValidity` and
`e2eValidityParent` (`photracs_tests_ui/snapshot/test-config.sql`): own and
standard message, every message collected, the check writes nothing, Save
refuses at the first, 19.5 / too large / 1e400 as field messages, the
evaluation keeps working with 19.5, hidden field saved empty although
mandatory (also when not sent), visible mandatory still blocks, locked
field keeps its value and its rule is skipped, crashing / no-answer rule
and visibility rule block with "Could not be checked", pending row named,
row without parent, the GraphQL query, integrity warnings.
`BooleanInjectableExecutorTest` (`executeValidity`: snippet without
message, class with message, no result), `ValueConverterTest` (field texts).

## VR9 Limits

- A rule of the parent cannot see pending rows in its collection: they are
  checked after the parent and are never added to it.
- The check runs before the entity is merged; there are no save hooks
  (entities hold no logic).
- That the stored data passes every rule is checked by a data-fit test of
  the application rules (topic CW51A, W7), not assumed.
