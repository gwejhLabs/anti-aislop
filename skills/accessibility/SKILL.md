---
name: accessibility
description: Make the thing usable by keyboard, screen reader, and bright sunlight.
---

# Accessibility

## Gather first

The flows that matter, the devices people actually hold, and any legal standard that applies, named with its version.

## Steps

1. Every action reachable by mouse is reachable by keyboard, in an order that matches the screen.
2. Focus is visible. Removing the outline without a replacement strands keyboard users.
3. Touch targets at least 44 by 44 pixels, with space between neighbours.
4. Images that carry meaning get alt text that carries the meaning, not the file name.
5. Form fields have labels tied in code, and errors are announced, not only coloured.
6. Motion respects the reduced-motion setting. Nothing essential moves only.
7. Test with a screen reader on the main flow, not only with a checklist tool.

## Example

Weak: a menu that opens on hover and closes before a keyboard user reaches it.
Working: a button that toggles the menu, Escape closes it, focus returns to the button.

## Checklist

- [ ] Main flow completes by keyboard alone.
- [ ] Contrast and target sizes pass with numbers.
- [ ] Errors are text, announced, and tied to their field.
