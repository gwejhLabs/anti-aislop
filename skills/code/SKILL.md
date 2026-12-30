---
name: code
description: Code generation: the smallest change that passes a test you can run.
---

# Code generation

## Gather first

Inputs, outputs, limits, test examples. Without that material, generated output is only a tidy-looking guess.

## Steps

1. Write the end result in one testable sentence.
2. Build the simplest version first: a shared function for repeated patterns, the smallest possible change, a test before any claim, errors that name the cause and the way out.
3. Check the result against the checklist below, not against a feeling.
4. Change one thing per round so the cause of each fix stays clear.
5. Keep the material, the prompt, and the final result together so the work can be repeated.

## Example

Brief: "inputs, outputs, limits, test examples".
Accepted result: meets the end-result sentence, passes the checklist, and states its limits as they are.
Rejected result: looks good but fails one checklist item.

## Anti AI-slop checklist

- [ ] One main idea, not five ideas stacked.
- [ ] Concrete detail that can be verified, not generic decoration.
- [ ] Does not imitate a protected work, brand, or person without permission.
- [ ] Failure states and limits are stated honestly.
- [ ] Tested in its hardest place, beyond its best-looking view.
