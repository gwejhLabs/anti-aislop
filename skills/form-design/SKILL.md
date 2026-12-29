---
name: form-design
description: Ask for the least data, in the order people think of it, with errors that help.
---

# Form design

## Gather first

Why each field exists, what happens to the data, and the failure cases: wrong format, duplicate, expired code.

## Steps

1. Delete every field whose answer nobody uses. Each field costs completion.
2. One column, labels above fields, placeholder text never replaces the label.
3. Ask in the order the person knows the answers: name before account number.
4. Validate on submit and on leaving a field, not on every keystroke.
5. Error text says what is wrong and how to fix it, next to the field, in words.
6. Keep entered data when validation fails. Retyping is punishment.
7. The submit button states the outcome: 'Create account', not 'Submit'.

## Example

Weak: 'Invalid input' under a red field, form cleared.
Working: 'Phone numbers need 10 to 13 digits. You entered 8.' with the number still in the field.

## Checklist

- [ ] Every field earns its place.
- [ ] Errors name the fix and keep the data.
- [ ] The button states what happens next.
