---
status: future
topic: "ValueExpression: form fields the application fills in from other fields (roadmap candidate)"
area: forms
status_note: "Roadmap candidate from the CW51A discussion (2026-12-15); nothing built. CW51A keeps room for it: VE2.1, VE2.3, VE2.4."
---

# ValueExpression Specification

Roadmap candidate, not scheduled. It came up on 2026-12-15 in the CW51A
discussion (checks of form values, the `ValidityRule` concept) and is kept
here so the findings are not lost. Nothing of it exists in the framework
today.

## VE1 Idea

A form field whose value the application fills in by itself, computed from
other fields of the same form. The user never types it; usually it is not
shown at all ("hidden on purpose"). Its value is submitted, saved and
checked like any other field.

### VE1.1 Example: the short name of a lens model

A lens model form has *manufacturer*, *focal from*, *focal to* and
*max aperture*. A hidden field **shortName** is filled in from the three
numbers: Sigma, 24, 70, 2.8 gives "24–70 mm f/2.8". It is saved, so lists
and searches can use it.

A `ValidityRule` on shortName says "no other lens model of the same
manufacturer has this short name". Entering a Sigma 24–70 mm f/2.8 that
already exists makes the rule fail, and its message has no visible field
to sit under.

A second example: the zoom factor (70 / 24 ≈ 2.9×).

## VE2 Points to keep in mind

Found while checking that the CW51A design ("check on leaving a field",
validity rules, hidden fields) does not block this feature.

### VE2.1 Fill in first, then check

Rules may read the computed value. When the user leaves "focal to", the
server must first compute shortName and only then run the rules; otherwise
it checks an old or empty value. The check on leaving a field must
therefore be one server call that can later compute values at its start.

### VE2.2 When its message shows

Messages appear only under fields the user has touched. A hidden field is
never touched, so its message would wait until Save. A computed field
should count as touched as soon as one of its inputs is.

### VE2.3 Where its message shows

A message normally sits under its field. A hidden field has no place, so
the form needs a message bar (top of the form). Possibly the inputs of the
expression (focal from, focal to, aperture) get a hint too; to be discussed
when the feature is designed. For this to be a small add-on, a check result
only names its field, and the page decides where to show it.

### VE2.4 Hidden on purpose is not "hidden because it does not apply"

A field hidden by a `VisibilityRule` because it does not apply ("focal to"
of a unifocal lens) is skipped: its rules do not run and its value is not
saved. A field the application fills in is hidden too but must be saved.
"Skip and do not save" therefore applies only to fields without a
ValueExpression, and "hidden on purpose" becomes its own setting, not a
`VisibilityRule` that is always false; otherwise the server cannot tell the
two apart.

### VE2.5 The server computes again on Save

The browser sends the computed value with the form, and anyone could change
it. On Save the server computes the value again and ignores the one sent.

## VE3 Not decided yet

- How the expression is configured (an expression kind like the existing
  `BOOLEAN_VALUE` rules, its inputs, its result type).
- The message bar and hints under the inputs (VE2.3).
- Whether a computed field may also be shown read-only.
