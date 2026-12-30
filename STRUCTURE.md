# Repository structure

Every folder below has one job. New material goes in the folder whose
job matches, or the structure gets a new folder with a description
here first.

| Folder | Description |
| --- | --- |
| `docs/` | Guides and the project website. `index.html` is the GitHub Pages home page; the Markdown files are the long guides. |
| `skills/` | The AI skill library. One folder per skill, each holding a `SKILL.md` in English: description, steps, an example, and a checklist. `skills/README.md` is the index. |
| `tools/` | Runnable tools. `check.py` flags stock phrases and bare claims in a draft. |
| `eval/` | Evaluation corpus: `slop.md`, `clean.md`, and the runner that checks both. The corpus texts are Indonesian examples, kept as test data. |
| `examples/` | Worked examples, including before-and-after pairs and the simple R logo. |
| `templates/` | Starting points for READMEs, descriptions, landing copy, and web pages. |
| `prompts/` | Ready prompts: `write.md`, `revise.md`, and `logo.md`. |
| `styles/` | Voice profiles an AI tool can follow: `technical.md`, `casual.md`, `release.md`, `web.md`. |

Root files: `README.md` is the entry point, `LICENSE` is Apache-2.0,
`THIRD_PARTY_NOTICES.md` records studied sources and their licenses,
and this file maps the folders.

Naming: English names, lowercase with hyphens, for files and folders.
Indonesian appears only where it is labelled as such: the website's ID
toggle, the evaluation corpus, and quoted examples. A skill folder
name matches the `name` in its `SKILL.md` frontmatter. Generated
output, caches, and logs never enter the repository; `.gitignore`
keeps them out.
