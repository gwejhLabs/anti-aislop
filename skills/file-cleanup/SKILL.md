---
name: file-cleanup
description: Remove test, log, cache, and build junk without deleting anything that cannot be rebuilt.
---

# File cleanup and junk handling

## Gather first

An inventory with sizes and dates, the preserve list, and what regenerates each candidate. Cleanup without inventory is guessing with a delete key.

## Steps

1. Inventory first: largest files and folders, sorted, with last-modified dates. Read the list before touching it.
2. Separate three classes: rebuildable output, replaceable downloads, and irreplaceable source or archives. Only the first class is junk by default.
3. Name every archive, source folder, and unique asset out loud before deleting anything near it, and confirm its fate.
4. A keep-one-copy instruction means one copy per finished variant. It never authorises deleting source archives or test folders.
5. Check backup contents before deleting originals. A backup that was never opened is a hope, not a backup.
6. Write the ignore rules as you clean: build output, caches, logs, and local sessions belong in `.gitignore`, so junk stops returning.
7. Prefer a recoverable delete: trash folder or a dated holding folder, emptied after the project still builds and tests pass.
8. Clean in one pass per topic. Interleaved orders across projects are how the wrong folder dies.
9. Verify after: build, run tests, open the deliverable, then report what was freed with numbers.

## Example

Weak: 'Storage is full, delete the big folders.'
Working: 'Build cache 4.2 GB and render frames 503 MB are rebuildable. The 836 MB original APK and the source archive stay until you name their fate.'

## Checklist

- [ ] Inventory and preserve list exist before deletion.
- [ ] Irreplaceable items were named and confirmed.
- [ ] Ignore rules prevent the same junk returning.
- [ ] Build and tests verified after cleanup.
