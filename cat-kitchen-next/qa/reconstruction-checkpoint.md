# Independent checkpoint: grounded actors, aid purchase, and first-build guidance

This checkpoint is new development over an unchanged, legally held R50 checkout. It does not contain or purport to recover an earlier work-in-progress archive. The public branch stores new source, adapters, and repeatable test programs, not original media or an embedded playable HTML.

## Reconstruct

Use a local, verified original checkout and the independent source in this branch. From the repository root:

```sh
python -B cat-kitchen-next/tools/assemble-r50.py --base /path/to/original-R50 --checkout cat-kitchen-next --tutorial
node --test cat-kitchen-next/test/grounded.test.js cat-kitchen-next/aid/aid-priority.test.js
node cat-kitchen-next/aid/r50-aid-model.js /path/to/original-R50/wechat/rules.js
node cat-kitchen-next/tutorial/tutorial-unit.js /path/to/original-R50/wechat/rules.js
```

The assembly utility validates all original source digests, combines independent non-overlapping source edits, and checks JavaScript syntax. It reports metadata only; it does not write any original artwork or complete embedded entry.

## Verified state

At commit `0799b18737d4d0dbe4ea70ebbffe1fc43d17eb82` eleven required code/test files were independently read back from GitHub, reconstructed in an empty working directory, and checked. Unit checks 13/13 and nine real-rule guide scenarios passed. Entry reconstruction matched exactly:

- Screen SHA256: `4d9d8ec6c3008abdab9f0981f0ed66bec7ea5f81e06c343e7af975db8c82af80`
- Rules SHA256: `1df141b57568b8bc01234e3b30d27dcba57f1091c869cf0100bc4cede1d44437`
- In-memory entry SHA256: `766dc351ab7e131d6fd516bfc546a2ac7da61e7f559908812e2f114d435a5f62`
- Entry size: 17,376,296 bytes, in memory only.

Beyond separate two-viewport tests, the combined exact entry at 390×844 passed the real first-build repair/shortage/recovery route with 14 trusted touchscreen interactions and no page errors. Final saved state matched the independently tested candidate. No terrain, original art, device compatibility, performance or release gate is inferred from these tests.

See the actual browser probe programs and acceptance documents for each change. The scripts intentionally require a local owner's original checkout and existing compatible Chromium test environment; they record text and numeric evidence only.
