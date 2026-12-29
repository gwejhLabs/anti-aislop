---
name: file-organization
description: Name and group files so a stranger finds the right one without asking.
---

# File and folder organization

## Gather first

The full file list with sizes, what each group is for, and which files other files reference by path. Moving a referenced file without updating references breaks the project.

## Steps

1. Inventory first: count files per folder, list the largest, note names that collide or say nothing.
2. Group by kind of work, one level deep where possible: source, tests, docs, examples, tools, assets, build output.
3. A folder holding more than about thirty files of mixed kinds gets split by topic, not by date.
4. Names state content and role: `pairing-code.gw`, `pairing-code-test.gw`. No `final2`, `new`, `misc`, or dates as the only distinction.
5. One naming style per repository: lowercase with hyphens for files, matching the language convention inside code.
6. Source, generated output, and downloaded material live apart. Generated files carry a note naming their generator.
7. Tests sit beside the code they test or in one mirrored test tree, never scattered by accident.
8. Every folder with more than a handful of files gets a short README or index naming what belongs there.
9. Move files with version control so history follows, then update every reference and run the tests.
10. Secrets, sessions, and personal data never sit in the source tree, whatever the folder is called.

## Example

Weak: 151 files in one folder, tests beside sessions beside `test2.gw` and `backup-final.gw`.
Working: `src/` grouped by topic, `tests/` mirroring it, `docs/` for status and guides, `examples/` runnable, sessions outside the repository entirely.

## Checklist

- [ ] A stranger can guess where a named file lives.
- [ ] No folder mixes source, tests, output, and secrets.
- [ ] References updated and tests pass after every move.
