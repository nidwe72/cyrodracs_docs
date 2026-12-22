---
status: done
topic: "Editability of form elements: stored flag or expression rule, write-through for dotted bindings"
area: forms
shipped: 2026-12-12
---

# Editability Specification

Bug-fix plan phase F1 (`specifications.md`). Decided 2026-12-11/12 with
the user; builds on the "writable?" rule of B2 step 6.

## ED1 Rule

### ED1.1 One explicit value per element

Every form element (`DataFormElement`) has an editability value that is
always stored, never derived: a child row of type `Editable`
(`"true"` / `"false"`). The administrator sets it with a checkbox.
There is no separate "display" element type and no separate
write-through flag.

### ED1.2 Rule instead of the checkbox

Instead of the checkbox, an `EditabilityRule` (child `EditabilityExpressionRef`,
a `BOOLEAN_VALUE` expression like a visibility rule) decides per record.
While a rule is set it wins; the stored value stays as it is.

### ED1.3 New elements start as not editable

`AppConfigMutationService.addNode` gives every new `DataFormElement` an
`Editable` row with `"false"` (the "paranoid" default: no unwanted write
through a dotted binding). `addDataFormElement` takes `editable: Boolean`
to start it as editable; the editor's Add dialog shows the checkbox.
Changing a binding path does not change the value.

### ED1.4 Migration of the existing elements

Originally `AppConfigTypeSeeder` created the type `Editable` and, once per
database, a row for every existing element keeping its behaviour so far:
`"true"`, except dotted bindings, `"false"` (they were read-only). Since
framework phase A1 (2026-12-14) the seeder only makes sure the types
exist; the rows are data: migration script `V0001__editable_alignment.sql`
brought the dev database and the UI-test snapshot to the same 16 rows, and
every new element (also in `test-config.sql`) gets its row explicitly. An
element without a row is not editable.

## ED2 Effect

### ED2.1 One rule "may the form write this element?"

`DataFormElement.canWrite()` (backend) and `DataFormElement.isWritable`
(frontend): never for `GRID` (and unknown types in the frontend);
with a rule: true (decided per record, ED2.3); else the stored value.

### ED2.2 Dotted bindings write through

An editable dotted binding (`producer.foundationYear`) writes to the
related record (`DataFormPersistenceService.setProperty` walks the path;
an empty step writes nothing, debug log). The editor warns when a dotted
field is made editable (`configEditor.editableDottedWarning`). A
read-only dotted field keeps following its related select (evaluation
sends its value); an editable one keeps what the user types.

### ED2.3 Rules per record

The evaluation (`evaluateDataForm`) returns `ElementState.editable` for
elements with a rule; the form shows the field locked until the answer
says true. Before a save, `DataFormPersistenceService.checkBeforeSave`
evaluates each rule (read-only transaction, `formState` from the values)
and drops values of elements the rule locks. Both see the same record:
an existing one as stored (typing cannot unlock a field), a new one
(also a pending grid row) as the form values make it (2026-12-12, found
while updating the guides).

### ED2.4 Values of locked fields are dropped silently

The backend ignores values for elements that may not be written (debug
log only, no error): the frontend does not send them, so such a value
comes only from an outdated form or another client.

### ED2.5 Lock in the form

A locked field shows a lock icon (test ID `field.<form>.<element>.locked`).

## ED3 Checks

### ED3.1 Hint: form without editable field

`ConfigIntegrityChecker` reports `FORM_WITHOUT_EDITABLE_FIELD` (hint)
for a form with elements of which none can be written.

### ED3.2 Dangling rule

An `EditabilityExpressionRef` naming no expression is a
`DANGLING_REFERENCE` warning, like a visibility rule.

### ED3.3 Rule must be a BOOLEAN_VALUE expression

The editor's rule dropdowns offer only `BOOLEAN_VALUE` expressions; a
rule naming another kind is a `WRONG_EXPRESSION_KIND` warning
(`ExpressionResolver.resolveBoolean` refuses it, so the evaluation would
fail). Applies to visibility rules too.

## ED4 Tests

Backend `EditabilityTest` (in `cyrodracs_demo` since playground phase
D7b, on the test-only form `tFields`: migration, new element default,
write-through of the editable dotted `tEmployerWebsite`, rule drops the
value, hint); frontend `test/widgets/form_values_test.dart`
group `editability`; UI `FormsTest.dottedFieldIsReadOnlyAndFollowsTheSelect`
(migrated dotted field stays locked); backend `GuideFindingsTest`
(rule kind, rule record for new and stored records).
