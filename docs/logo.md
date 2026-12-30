# Logo skill

A good logo stays readable as a 16-pixel favicon, printed in one colour,
and seen at a glance. If the shape only works as a large image full of
gradient, it is an illustration, not a logo.

## Working order

1. **One-sentence brief.** The exact name, the field, and the hardest place
   the logo will be used: browser tab, profile photo, signboard, or embroidery.
2. **One shape idea.** The first letter, an object from the name, or the
   negative space between two shapes. One idea, not three symbols stacked.
3. **Monochrome first.** Draw black on white. A shape that needs colour to
   be understood fails on a stamp, a photocopy, and in dark mode.
4. **Clean geometry.** Straight lines, curves from circles, consistent
   thickness. Avoid detail smaller than one twelfth of the mark's width.
5. **Small test.** Render at 16, 32, and 64 pixels. What disappears at
   16 pixels was never there.
6. **Colour after shape.** One main colour, one companion if needed. Check
   contrast on light and dark backgrounds, and simulate colour blindness.
7. **Typography separate.** The wordmark uses a clearly licensed font;
   letters in the mark are drawn as vectors, not live text.
8. **Variants.** Full colour, one colour, reversed for dark backgrounds,
   mark only, and a horizontal lockup.
9. **Export.** An SVG master, transparent PNGs at several sizes, a favicon,
   and app icons. File names state the variant and size.

## Example: a simple R

A plain purple letter R on a dark background, one geometric shape with no
circuit traces and no gradient. The file is
[examples/logo-r.svg](../examples/logo-r.svg).
It passes the small test because its silhouette is one thick letter.
Circuit and cyan-gradient versions look busy and fail as a small profile photo.

## Logo prompt

See [prompts/logo.md](../prompts/logo.md). In short: ask for a simple
one-colour vector shape first; forbid gradients, shadows, mockups, and
small text. A generated image is a sketch; the final master is redrawn as
clean vectors.

## Visual anti AI-slop checklist

- [ ] Readable at 16 pixels.
- [ ] Makes sense in black and white.
- [ ] One shape idea, explainable in one sentence.
- [ ] No generic tropes: a leaf in a letter, circuits everywhere, an
      unreasoned purple-blue gradient, a shield, a globe.
- [ ] Does not resemble a well-known brand in the same field.
- [ ] Clear space around the mark is set, and a minimum size is written down.
- [ ] Font and colours are clearly licensed, and colour values are recorded.
- [ ] An SVG master exists; PNGs are only derivatives.
