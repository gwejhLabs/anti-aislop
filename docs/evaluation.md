# Evaluation

A checker that is never tested flags the wrong lines and misses the ones
that matter. The `eval/` folder holds a small corpus for measuring that.

## How to measure

The corpus texts are English test data for the phrase lists, not
documentation. The run passes when the slop text is flagged
(16 findings) and the clean text is not (0).

- Slop corpus (`eval/slop.md`): a paragraph written deliberately generic.
  The checker must flag most of its lines.
- Clean corpus (`eval/clean.md`): a factual paragraph with numbers and
  names. The checker must stay silent.
- Revision corpus: a repaired version of the slop text that lost one fact.
  This tests the human, not the machine: a fact lost while trimming is the
  most common revision failure.

Run `python3 eval/run.py` to see the result for the first two corpora.

## Rules for judging findings

A checker finding names an observed habit; it does not guess who wrote the
text. "Stock phrase: innovative" is a finding
someone can act on. "AI detected, 87%" is not.

The final judgement stays human: read the draft aloud, mark sentences nobody
would say, and check that every claim still has its evidence after revision.
