# Anti AI-slop guide

AI slop is not about whether a machine or a human wrote the text. Slop is
text that sounds finished while saying nothing yet: large claims without
evidence, stacked adjectives, and the same structure for every topic.

## Markdown and README

The first line answers three things: what this is, who it is for, and what
the reader can do next. A copyable example command is worth more than a
feature list.

Write limits next to the claim. If a feature only runs on Linux, say so in
the same paragraph, not in a footnote three pages later.

Numbers need a comparison. "Build 263 ms" means nothing until the reader
knows the machine, the workload, and the previous number.

## Web pages

A page heading names the result, not a mood. "Compiles a large program in
263 ms" beats a slogan about feeling the future of programming.
(Indonesian example: "Rasakan masa depan pemrograman".)

One page, one main task. Buttons name the result of the action:
"Download version 1.3.1", not "Start your journey".
(Indonesian example: "Mulai perjalanan Anda".)

Design can be slop too. Purple gradients, glass cards, and emoji icons on
every heading are defaults chosen without a reason. Pick one accent and one
type family, and let the content stand out.

## Descriptions and releases

A repository description needs one sentence that separates it from its
neighbours. Release notes name the change the user feels, not the commit list.

## Code comments

A comment explains the reason; it does not repeat the next line.
`// increment the counter` is not needed.
`// the counter must rise before the callback, the callback reads the new value`
is useful.

## Prompts for AI

Ask the AI to name the facts it used and mark what is unverified.
Give style examples from the project's own writing.
When the draft is done, run the checker, then read it aloud.
A sentence that is hard to say is usually hard to understand.

## Evaluation

Measure three things: how many claims have evidence, how many terms stay
consistent, and how many examples actually run. A style score without those
three is decoration.
