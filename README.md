<p><img src="docs/logo.svg" alt="anti-aislop logo" width="72" height="72"></p>

# anti-aislop

Good writing names things, numbers, and consequences. anti-aislop checks a draft before you publish it: generic phrases get flagged, claims without evidence get questioned, and sentences that go in circles get cut.

It exists because our own docs kept sounding polished and saying nothing. The problem was never grammar. It was the absence of facts a reader could hold on to.

## Use it

```sh
python3 tools/check.py README.md
python3 tools/check.py docs/ --json
```

The checker only flags. It does not rewrite your text and it does not hand out an "AI percentage" score. The final call stays with the writer, because context decides whether a phrase is right.

## What is inside

- [Guide](docs/guide.md) for Markdown, web pages, descriptions, and code comments.
- [Checklist](docs/checklist.md) to run before publishing.
- [Before and after examples](examples/before-after.md).
- [README template](templates/README.md) and [web page template](templates/website.html).
- Writing [web pages](docs/web.md), [descriptions](docs/description.md), [voice](docs/voice.md), and [evaluation](docs/evaluation.md).
- Voice profiles in `styles/`: `technical.md`, `casual.md`, `release.md`, `web.md`.
- Ready prompts in `prompts/`: `write.md`, `revise.md`, and `logo.md`.
- An evaluation corpus in `eval/` (`slop.md`, `clean.md`); run `python3 eval/run.py`.
  The corpus texts are English test data for the phrase lists. The
  website carries an Indonesian companion interface behind its ID
  toggle; repository files, examples, and test data are English.
- [AI skill library](skills/README.md): 60 skills, from logo and image generation
  to creative writing, storytelling, copywriting, translation,
  and README writing.
- [Logo skill](docs/logo.md) with a [simple R example](examples/logo-r.svg).
- [Repository structure](STRUCTURE.md): what each folder is for.
- [Sources studied](docs/sources.md) and [third-party notices](THIRD_PARTY_NOTICES.md).

## Rules in short

1. Say who does what.
2. A number without context is not evidence. Give the comparison and how you measured it.
3. One term for one concept. Do not rename things mid-document.
4. Examples must run, or be labelled as illustrations.
5. State limits plainly. "Not tested on Windows" helps more than "supports many platforms".
6. Delete any sentence that would stay true for every project. It carries no information.

## License

Apache-2.0. See [LICENSE](LICENSE).
