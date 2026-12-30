---
name: fact-guard
description: Fact guard and slop score: keep every number, qualifier, and duty through an edit, leave a visible gap instead of inventing, and score each finding by rule.
---

# Fact Guard and Slop Score

Use when editing someone else's writing or an AI draft: the result must
read more naturally without changing the content. The slop score runs
from 0 to 100, and every point traces to one checker rule, not a general
impression.

## Gather first

- The original draft, kept as it is before editing
- The writer's fact notes, if there are any
- Medium and reader: caption, README, letter, product page

## Steps

1. Set the task: check only, repair the weak points, or retell. A model
   draft polished line by line keeps its machine frame; retell it from
   the fact notes, and keep the lines that are truly the writer's voice:
   jokes, confessions, choices, direct address.
2. Protect the facts before polishing. Numbers, units, dates, names,
   prices, quotations, links, and citations do not change. Words that
   narrow a fact stay too. Indonesian qualifiers kept as examples:
   hingga, minimal, maksimal, sekitar, hanya, rata-rata. English ones:
   up to, at least, only.
3. Certainty and duty do not shift. A possibility does not become a
   certainty, a plan does not become a result, a duty does not soften
   into a suggestion, and a suggestion does not rise into a duty. Roles
   stay too: helping to answer is not answering.
4. Do not invent. Experience, feelings, customers, numbers, or sources
   the writer did not give are not added. A missing fact is left as a
   visible gap, for example [fill in: how many orders?] or, in an
   Indonesian draft, [isi: kata pembeli sesudahnya], or the sentence is
   cut. Thin notes produce a short text.
5. The machine frame goes, the writer does not. The staged-contrast
   frame (the Indonesian bukan-cuma-X-tapi-Y pattern, in English
   not-just-X-but-Y) is cut unless someone truly holds the opposite
   view. Warmth, a specific sign-off, and a seller's promise are
   content, not decoration.
6. Two passes. Pass one writes the first version. Pass two quotes the
   three stiffest sentences, then checks what editing broke: a small
   fact lost, a writer's sentence lost, tone shifted, register changed,
   three short sentences in a row that should connect.
7. Run the checker before and after:
   `python3 tools/check.py draft.md --score` for the score and findings
   per rule, then
   `python3 tools/check.py --compare before.md after.md` to make sure no
   number, date, quotation, link, or qualifier was lost. A score of 0 is
   not the goal; a remaining finding is a question, not a verdict.

## Example

Indonesian example, kept in Indonesian on purpose:

> Before: refund kami mengalami transformasi menyeluruh dan kini
> jauh lebih cepat dari sebelumnya.
>
> After: refund sekarang 4 hari, sebelumnya 9 hari.
> [isi: tanggal portal baru dibuka]

The number stays, the empty claim leaves, and a fact that does not exist
yet becomes a gap, not an invention.

## Checklist

- Every score point can be pointed to its rule in the checker output.
- Before against after: zero facts lost without a reason.
- A [fill in] gap appears only for a fact that was truly not given.
- The writer's register and warmth match the draft.
- No promise of passing an AI detector; a finding means the text reads
  generic, not proof of who wrote it.
