---
name: product-copy
description: Professional product, documentation, and website copy. Every claim carries its evidence, its scope, or its limit.
---

# Product copy

Use for product pages, programming-language and developer-tool sites,
README introductions, repository and package descriptions, release
summaries, and any short text that has to convince a technical reader.

Technical readers do not distrust short copy. They distrust copy that
could describe any product. A page earns trust the way documentation
does: it names the mechanism, shows working code, states the platform
and version it was checked on, and says what does not work yet.

## The pattern established sites share

Study how mature language and tool sites are written and a structure
repeats, whatever the visual design:

1. **One defining sentence.** Category first, then the difference.
   "A general-purpose language and toolchain for maintaining robust,
   optimal, reusable software" tells you the category before the
   adjectives. If the sentence still works after swapping in a
   competitor's name, it says nothing.
2. **Three or four named properties, each with a mechanism.**
   Performance is explained by "no runtime, no garbage collector";
   reliability by "ownership model, checked at compile time". The
   heading is the claim, the sentence under it is the cause.
3. **Code next to the claim, not below the fold.** A concurrency claim
   sits beside a spawn example; an error-message claim sits beside a
   real diagnostic. The example is the proof, so it must run.
4. **Concrete nouns over category words.** "Built-in concurrency and a
   standard library" beats "powerful capabilities for modern
   workloads". Name the feature, the command, the file, the limit.
5. **Limits in the same voice as strengths.** Supported platforms are
   listed, not implied. Maturity is stated ("pre-1.0", "Linux x86-64
   first") instead of hidden behind "cross-platform".
6. **One primary action.** Install, read the tour, or open the
   repository. Secondary links stay visually secondary.

Copy that follows this pattern reads professional even when the design
is plain. Copy that skips it reads generated even when the design is
expensive.

## Gather before writing

Do not draft from the product name. Collect, in writing:

- **Category and audience.** What kind of thing is it, and who already
  knows they need one?
- **The three properties you can prove.** For each: the mechanism, one
  runnable example, and where a reader can verify it.
- **Measured numbers with method.** Workload, machine, version,
  repetitions, and what the comparison was. A number without method
  is decoration.
- **Limits.** Platforms, maturity, missing features, known rough
  edges. Write them down before drafting; limits discovered while
  polishing get softened away.
- **Vocabulary.** One term per concept, matching the code and docs.
  If the CLI says `check`, the page does not say "validate".
- **What competitors say.** Not to copy phrasing, but to avoid claiming
  a difference that is table stakes.

If a fact is missing, leave a visible gap such as `[fill in: measured
build time]` in the draft. Never fill the gap with a plausible number.

## Claim and evidence rules

1. **Every adjective needs a mechanism or a measurement.** "Fast"
   needs a benchmark or a reason ("compiles to C99, then to a static
   binary"). "Simple" needs a count ("one command", "no build file").
   "Safe" needs the check that enforces it.
2. **Scope every claim.** Version, platform, and conditions travel
   with the claim: "on Linux x86-64", "in the 1.7 series", "for
   programs without FFI". Unscoped claims are read as universal and
   judged as false.
3. **Comparisons name the opponent and the workload.** "Faster than
   interpreted scripts on the JSON workload in `benchmark/`" is a
   claim. "Blazing performance" is a mood.
4. **Examples must run.** Paste the command, run it, paste the real
   output. Trim output with an ellipsis, never edit it into a better
   result.
5. **Roadmap is not a feature.** Planned work goes in a roadmap or
   status section, in future tense, without a date you cannot keep.
6. **Testimonials and users only if real.** No invented companies, no
   "developers love", no star counts you have not checked today.
7. **Delete portable sentences.** If a sentence stays true for every
   product in the category ("built for the modern developer",
   "designed to help you ship with confidence"), it carries no
   information. Cut it or replace it with the specific fact.

## Structure for a product or language page

1. **Name, category, defining sentence.** Under 25 words.
2. **Primary action and current version.** The install or download
   path, the version, and the platform it runs on.
3. **Smallest working example.** Hello-world scale, with the command
   that runs it and the output it prints.
4. **Three or four properties.** Heading, mechanism, example or
   number. Order by what the audience checks first, not by what was
   built last.
5. **Status and limits.** Maturity, supported platforms, what is
   missing, and where the detailed status lives.
6. **Learn and reference links.** Tour, guide, standard library,
   changelog. Each link labelled by what is behind it.

A README introduction is the same structure compressed: defining
sentence, example, install, status. A repository description is the
defining sentence alone, under 120 characters, with the category
first.

## Sentences that read as slop, and their replacements

| Slop pattern | Why it fails | Write instead |
| --- | --- | --- |
| "A powerful, modern language for today's developers" | Three adjectives, no mechanism, fits everything | "A statically typed language that compiles to a single static binary" |
| `Unlock seamless productivity` | Verb with no object; nothing to verify | "One command checks, formats, tests, and builds" |
| "Blazingly fast performance" | Speed claimed, never measured | "Release builds beat the Go and Python versions of the workloads in `benchmark/`; Rust still wins two" |
| "Rich ecosystem of tools" | Countable claim left uncounted | "Formatter, LSP server, and package manager ship in the same binary" |
| "Designed with developers in mind" | True of everything, says nothing | "Error messages name the expected type and the fix" |
| "Whether you are building X, Y, or Z" | List of audiences, none addressed | Name the one audience the examples serve |
| `In today's fast-paced world` | Throat-clearing before the point | Delete; start with the product |
| `Leverage cutting-edge technology` | Borrowed importance | Name the technology or drop the sentence |
| "Robust and scalable solution" | Two unscoped claims | State the load you tested, or the design limit |

Banned until proven otherwise: `seamless`, `unlock`, `leverage`,
`elevate`, `empower`, `revolutionize`, `cutting-edge`, `game-changer`,
`next-generation`, `world-class`, robust (without a failure mode), scalable (without a
load), intuitive (without a first-run example), effortless, simply
(before a step that is not), just (same), powerful (without a
mechanism), modern (without a date or a contrast).

The words are not forbidden by taste. Each one is a claim with its
evidence missing. Supply the evidence and the sentence usually gets
shorter and the word falls out on its own.

## Before and after

Before:

> Gwejh Code is a powerful modern programming language designed to
> help developers build fast, reliable applications with confidence.
> With its rich tooling and seamless developer experience, it unlocks
> a new level of productivity for teams of all sizes.

After:

> Gwejh Code is a statically typed language for command-line tools and
> small services. Programs compile through C99 to a single static
> binary; the same `gw` command checks, formats, tests, and builds.
> The compiler is young: Linux x86-64 is the supported platform, and
> the standard library is still growing.

The second version is shorter, and every sentence can be checked:
the type system, the compilation path, the command list, the platform,
the maturity. A reader who disagrees can point at a fact.

Before:

> Our advanced error handling ensures a smooth and intuitive
> debugging experience.

After:

> `gw check` reports one error per line with a stable code:
> `E204 name 'total' already in use`. The same codes appear in the
> editor through the built-in LSP server.

Before (description field):

> The ultimate solution for building amazing software, faster.

After:

> Statically typed language; compiles to one static binary; Linux
> x86-64 first, young compiler.

## Workflow

1. **Inventory the claims.** Paste the current page into a list, one
   claim per line. Mark each: proven, unproven, or portable.
2. **Attach evidence.** For each proven claim, write the mechanism,
   example, or measurement next to it. Unproven claims get a
   `[fill in]` gap or get cut.
3. **Rewrite in structure order.** Defining sentence first, then
   example, properties, status. Do not polish sentences you are
   about to delete.
4. **Read as a sceptic.** For each sentence ask: how would I check
   this, and does the page tell me? What is the scope? What is
   missing that a user will hit in the first hour?
5. **Run the checker.** `python3 tools/check.py` on the page and
   README. Fix findings by adding facts, not by swapping synonyms.
6. **Verify examples and numbers.** Run every command shown. Re-check
   every number against its source on the day of publication.
7. **Check the companions.** Translated pages, meta descriptions,
   social cards, and repository descriptions carry the same claims
   with the same scope. A limit stated in English and dropped in
   translation is a false claim in translation.

## Scoring rubric

Score each section 0–2. Publish at 10 or above; rewrite below that.

| Criterion | 0 | 1 | 2 |
| --- | --- | --- | --- |
| Defining sentence | Fits any competitor | Category named | Category and difference named |
| Evidence | Adjectives only | Some mechanisms | Every claim has mechanism, example, or measurement |
| Examples | None or decorative | Shown, unverified | Run, with real output |
| Scope | Universal claims | Some versions/platforms | Version, platform, limits stated |
| Numbers | Absent or invented | Present, no method | Method and comparison stated |
| Voice | Hype or throat-clearing | Neutral | Plain, specific, one term per concept |

## Checklist

- The defining sentence names the category and the difference.
- Every adjective has a mechanism or a measurement behind it.
- Every example was run; output is real.
- Version, platform, and maturity are stated where a reader decides.
- Limits appear before the reader discovers them.
- No portable sentences; no banned word without its evidence.
- One primary action; links labelled by destination.
- Meta description, repository description, and translations match
  the page's claims and scope.
- The checker passes, and findings were fixed with facts.
