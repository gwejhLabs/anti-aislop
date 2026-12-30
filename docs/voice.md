# Voice

A written voice comes from consistent choices, not from adjectives about
the voice itself. "Friendly and professional" regulates nothing.
The rules below regulate.

## Four voices used at gwejhLabs

The full profiles live in the `styles/` folder:
[`styles/technical.md`](../styles/technical.md),
[`styles/casual.md`](../styles/casual.md),
[`styles/release.md`](../styles/release.md), and
[`styles/web.md`](../styles/web.md). In short:

- Technical: short sentences, exact terms, numbers with units.
  For guides and references.
- Casual: direct address, reasonable abbreviations, everyday examples.
  For learning pages and community announcements.
- Release: what changed, what it causes, what the reader must do.
  No celebration.
- Web: one idea per section, buttons name the result, evidence before claims.

## Habits that make writing feel human

- Sentence length varies. Three same-length sentences in a row feel printed.
- Concrete verbs replace abstract nouns: "checks", not "performs a check".
- Examples name a specific person, place, or number. Specificity is the
  sign the writer actually knows.
- Limits and failures are stated. Writing that only lists successes
  sounds like a brochure.
- A foreign term is translated once, then used consistently, not swapped
  around for variety.

## Habits that mark slop

- An opener about "in today's fast-paced digital era" and its relatives.
  (Indonesian example: "Di era digital yang serba cepat ini".)
- `It is important to note that` before something unimportant.
  (Indonesian example: "Penting untuk dicatat bahwa".)
- A conclusion that repeats the opening in other words.
- A list of three things that are really one thing.
- A long dash in every sentence, replacing the full stop that belongs there.

The checker in `tools/check.py` flags the patterns a machine can detect.
The rest is the writer's decision.
