---
name: color-system
description: Build colour from roles and contrast, not from a palette screenshot.
---

# Colour system

## Gather first

Brand colour if one exists, light and dark surfaces, and the states colour must carry: success, warning, error, disabled.

## Steps

1. Name roles, not hues: background, surface, text, muted text, accent, danger. Components use roles.
2. Build a scale per role with enough steps for hover, pressed, and disabled states.
3. Check contrast pairs that actually occur: body text on background at 4.5 to 1 or better, large text at 3 to 1.
4. Status never rides on colour alone. Add an icon or a word.
5. Test the palette in greyscale and with a colour-vision simulator before locking it.
6. One accent does the pointing. A second accent is decoration with a job description.

## Example

Weak: purple, pink, and cyan gradients on every button.
Working: one violet accent for the main action, red reserved for errors and the strike mark, everything else ink on paper.

## Checklist

- [ ] Roles are named and components reference roles.
- [ ] Contrast pairs pass with numbers recorded.
- [ ] The screen still reads in greyscale.
