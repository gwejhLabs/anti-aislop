---
name: interface-cleanup
description: Interface cleanup: strip decorative tells that read as machine-made, keep what works, and report what was cut and what needs a decision.
---

# Interface Cleanup

Use when a page or app feels generic: decoration everywhere, but the
user's task is no clearer for it.

## Gather first

- The screen being cleaned, or the whole project if none is named
- The owner's limits: specific files, text only, or a plan first
- The user's main task on that screen

## Steps

1. Inventory the generic tells. A small capitalised label above every
   heading, decorative sequence numbers before every feature, a subheading
   that repeats the heading, a caption explaining the button being looked
   at, status dots connected to nothing.
2. Test each element with one question: if this is removed, what is lost?
   If the answer is nothing, the element is decoration. If what is lost
   is information, fix the information; do not remove it.
3. Clean four layers: text, decoration, visual style, and behaviour.
   Repeated text is removed. Functionless decoration is removed. A
   uniform style with no reason is given a hierarchy. Fake behaviour,
   such as a thank-you button with no submission, is made real or removed.
4. Charts get cleaned too. Axes, legends, and labels that add nothing to
   the reading are removed; units and sources stay.
5. Respect the owner's limits. A limit stated in any language applies:
   one file, text only, or show a plan before changing anything.
6. Report what was cut. Name what was removed, why, and what was left for
   the owner to decide. Cleanup without a report leaves the owner
   guessing what changed.

## Example

> Before: a "FEATURES" label above the heading, three cards numbered
> 01 02 03, a subheading repeating the heading, a button with a caption
> under it.
> After: the heading states the benefit directly, cards without numbers,
> a subheading holding evidence, the button standing on its own.

## Checklist

- Every element passes the removal test: what stays has a function.
- Text, decoration, style, behaviour, and charts were all reviewed.
- The owner's limits were followed exactly.
- The report names what was removed and what awaits a decision.
