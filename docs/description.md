# Writing descriptions

Repository, package, and release descriptions are read by people who are
deciding. They need facts for the decision, not atmosphere.

## One-line repository description

The formula: noun + verb + limit. Example: "A stock-phrase checker for
Markdown drafts; it flags and never rewrites." The reader knows at once
what the tool is and what it does not do.

Avoid opening with an adjective. An opening such as "An innovative toolkit
for..." delays the information to the fourth word, and the adjective cannot
be verified. (Indonesian example of the same fault: "Toolkit inovatif
untuk...".)

## Package description

Write in this order: the problem solved, the shortest way to use it, the
requirements, the limits. Version and release date help the reader judge
whether the package is still maintained.

## Release notes

Group by consequence for the user, not by file changed:

- New: a capability that did not exist before.
- Changed: old behaviour that now differs; name the migration if one is needed.
- Fixed: a bug with a symptom the user recognises.
- Known unfinished: limits that remain, written honestly.

"Various fixes and improvements" is an empty sentence. Name the fixes or
delete the line. (Indonesian example: "Berbagai perbaikan dan peningkatan".)

## Descriptions for AI

Files read by AI agents (README, AGENTS.md, llms.txt) need consistent terms
and exact commands. One concept, one name; commands written in full with
their arguments; prohibitions written as prohibitions, not suggestions.
An agent imitates the patterns it reads; a vague document produces vague work.
