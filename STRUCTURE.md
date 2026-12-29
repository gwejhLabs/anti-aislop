# Repository structure

Every folder below has one job. New material goes in the folder whose
job matches, or the structure gets a new folder with a description
here first.

| Folder | Description |
| --- | --- |
| `docs/` | Guides and the project website. `index.html` is the GitHub Pages home page; the Markdown files are the long guides. |
| `skills/` | The AI skill library. One folder per skill, each holding a `SKILL.md` with an English description, steps, an example, and a checklist. `skills/README.md` is the index. |
| `tools/` | Runnable tools. `check.py` flags stock phrases and bare claims in a draft. |
| `eval/` | Evaluation corpus: one sloppy text, one clean text, and the runner that checks both. |
| `examples/` | Worked examples, including before-and-after pairs and the simple R logo. |
| `templates/` | Starting points for READMEs, descriptions, landing copy, and web pages. |
| `prompts/` | Ready prompts for writing, revising, and logo generation. |
| `styles/` | Voice profiles an AI tool can follow: technical, casual, release, web. |

Root files: `README.md` is the entry point, `LICENSE` is Apache-2.0,
`THIRD_PARTY_NOTICES.md` records studied sources and their licenses,
and this file maps the folders.

Naming: lowercase with hyphens for files and folders. A skill folder
name matches the `name` in its `SKILL.md` frontmatter. Generated
output, caches, and logs never enter the repository; `.gitignore`
keeps them out.
