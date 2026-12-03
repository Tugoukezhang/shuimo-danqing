# Combat feedback and actor layering: recoverable checkpoint

This is a separately authored continuation of the owner-retained R50, not recovered RB12 bytes or a shipping release. R50, main, previous backups, and the four-module checkpoint are preserved. Only new source, test programs, and new numeric acceptance descriptions are on this development branch; no original project package, media, embedded entry, or credentials.

## Recovery contract

- Branch: `dev/kitchen-new-20261203`, directory `cat-kitchen-next`
- Four-module baseline: `cc71c2eb222e47b32652b1f29caca24bb971801c`
- **Fixed seven-module composition source: `6a07e12ced9ef6e02be04867dce799235fec28ea`**
- Test-only canonical door import correction: `d09db2137d94a074517b2bfec3b25e7c21e7354a`. It does not change product source.
- Owner's exact original R50 archive SHA256: `7b7f33ebc7a07751d73c0da9e4df0ccc5f40aa4b6914ffa9880a93727081c12f`. The owner obtains it separately; this repository is not a complete standalone game.
- Independently downloaded and byte-compared 38 required new/base source/test files at the fixed source commit (132,942 bytes), restored into a separate local directory, then built the original entry in memory. Confirmed source digest below, no media output. The earlier four-module checkpoint was also separately read back 14/14.

From the development checkout after the test import correction, with Python 3, Node.js and access to the owner's original, unmodified R50:

```sh
python -B cat-kitchen-next/combat/assemble-combat.py --base /path/to/R50 --checkout cat-kitchen-next --combat cat-kitchen-next/combat
node cat-kitchen-next/combat/receipt/run-original-core.js /path/to/R50 cat-kitchen-next
```

The first command checks baseline/module SHA256, independent source anchors, link precondition, JS syntax, and prints exact composition hashes. It does not export an embedded game file. A wrong base or overlap fails closed. Browser QA programs in specialist directories record actual entry behavior with the owner's local fixture and browser harness arrangement; they are not promised to be turnkey from the public repository alone. No full R50 dependency has been placed here.

|Exact reconstructed result|SHA256|
|---|---|
|screen|864898d9a67344ad5076b1e00cccc057f96ee8ab43857efb9d82c8ac572d68d7|
|rules|a93153ecd1dfaeeec048f2a91d7c8b82a37f535b30387216c59dfeacb74f3ff5|
|entry (17,408,668 bytes)|e96770c19638a7d6ee7db4ce0133747be3a6ef41747c672c18b5e53a3c3441a0|

The old grounding, teaching, ally aide and scout modules remain. New source names are depth, door-depth, receipt, impact, terminal-tail, night-action and terminal-impact-link. All independent modules were committed and reread before composition. Core runner was separately executed using the exact composed rules: old 43/43 core tests pass. Newly composed suite: 28/28 Node subtests including baseline modules and the corrected canonical door test (33 manual assertions); receipt model 15 cases; 74 natural model rule ticks with 55 actual contact and 56 real shot callbacks, no rule divergence.

## Measured product change and limits

- Lobby roles: actual world foot-Y stable depth order, not moving bodies to avoid overlap. Four baseline/four candidate browser pages across 320x568/390x844 and two map topologies: 14 wrong overlapping orders before, none after; 950 same-camera rectangles and 339 equal-Y comparisons preserved. Final-lock 320 map18: 110 samples/13 trusted actions, 0 reverse order, 322 identical same-camera rectangles, 100 ties stable, 4 offscreen culls, 1 expanded-edge body/ring without label, return-fit correct. Complete rule/state hash unchanged. Two intermediate drag sample steps differ temporally; endpoints match.
- Door leaf: use the actual original single door descriptor and order it after the body only in real closed-door threshold crossing. Open doors remain background. Independently dual-size migration and tunnel tests passed. Final-lock 390 tunnel: 10 trusted touches, 16/16 full night-state comparisons, 5 ingress +5 egress near-threshold samples, one original leaf, rect error <=0.000018494 logical pixels. Final-lock 390 migration: 11 trusted touches, actual fee12 room3 to room2, full same-route 5/5 trace/root/foot/scout/target samples equal to V2, one original leaf, error <=0.000019959, near outside scout correctly in front. Earlier pre-night exact zoom/offscreen route verifies true cull; that specific route was not repeated at final lock.
- Real result receipts: optional observer reports committed damage/shot/shield/actual target after rules run. It adds no new gameplay save field and does not change HP, target selection, timing, cost, or outcome. Suppress false shield indication with no absorption. Independent actual controlled 6/12-cat density in both widths passed before/after; visible lead by true physical hit owner, not nearest to camera. Preserve all source actor footprints/rectangles. Final-lock 320 six-door and 390 twelve-mixed run 2/2, 18 receipts/state equal. Distinct door/chef effects, progress/reset guarded. Legacy saved skill timer no longer wrongly replays ordinary attack, pause held. Controlled density is not a natural 12-cat whole match.
- Attack contact: original orange frame 2 timing at 240ms, first observed impact at 248ms in one harness vs premature original 120ms effect; existing sprite and actual target anchor, body rooted, no rule damage delay. New presentation does not create new continuous art. In fatal precise run effect draw starts at 240ms alpha0, first visible opacity at256ms. Distinguish draw-call and visible-alpha times. Exact anatomical paw contact is not verified.
- End of match: controlled dual-size win/loss 4/4 in six-module composition, real committed final hit becomes visible before result panel, original early input gate remains. Final-lock 390 true lethal chef hit HP2→0 with rule damage9 and committed2; 31 scene FX calls before result at736ms, hurt portrait and old native attack column2 at240ms, no fake shield or door. True terminal stored byte parity. Underlying inert next-wave forecast remains during tail; explicit settled banner is present. Some other simultaneous terminal effects remain untested.
- Night action: actual ordinary strike not reused as wrong skill pose. Existing orange normal row vs its true bash special; long-tongue normal neutral vs true loot special. Rule-time VFX freeze in pause, actual age fixed over840ms, resume expiry. Dual-size paired 8/8 paths, 80 trusted touches, 68/68 exact state hashes and full matched receipt lists. Final-lock 390 2/2 orange/long-tongue routes, 20 trusted touches, 34/34 full state SHA equal, zero page errors. No independent non-orange ordinary attack draw sequence; measured bbox gaps are not authored paw anatomy. Orange gap -34 to -39 logical, true static special -38.54 (some cases worse); unresolved.
- **Two new complete actual defense browser rounds against final-lock entry**: 320x568 novice won at t65 (24/24 trusted actions); 390x844 standard won at t98 (34/34). Legal tutorial first quote27/real debit50 to23, actual pause/title/reload/resume at t15, both finish and settle exactly once, reopen with unchanged final save, no console page errors. Automated natural policies, not human feedback. Specialist night/migration routes complement but do not prove all chapters, two full night modes, all 19 cats, 27 maps or all possible combinations.

Actual verification is headless Chromium native touch at fixed DPR2; frame ages from controlled virtual clock, not performance. Geometry/Canvas draw-call instrumentation is not visual human art review. No new art, no bitmap/screenshot export, no native WeChat build or actual phone/OS test, no 30Hz claim. Existing R50 retained; new candidate only. Native continuous animation sheets and semantic paw/foot anchors, actual mobile build/runtime and real users still required before release. Do not promote this to main or call it recovered original RB12.

## Technical references and evidence scope

See `../qa/combat-reference-method.md`. Unity 2D tech-art depth / grouping and Riot FX gameplay-state clarity inform actual sorting and event-source feedback; no copied assets. PLOS walking study and its two original public video mirrors were opened and playback confirmed at nonzero time on both. The direct DOI supplementary routes were not reliably playable; public mirrors were used. Natural crouched/extended stride and support-foot differences inform future art specifications, not a claim that the current game has measured feline biomechanical animation.

- https://learn.unity.com/article/2d-in-unity-tech-art-essentials
- https://www.riotgames.com/en/artedu/visual-effects
- https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0003808
- https://commons.wikimedia.org/wiki/File:Whole-Body-Mechanics-of-Stealthy-Walking-in-Cats-pone.0003808.s001.ogv
- https://commons.wikimedia.org/wiki/File:Whole-Body-Mechanics-of-Stealthy-Walking-in-Cats-pone.0003808.s002.ogv

## Durable specialist test sources and numeric descriptions

Each row was saved on dev, then read back exactly from that commit. Product code remains at the fixed source and test-only correction above. Reports may mention raw local logs, which were intentionally not uploaded. Their SHA identifies local evidence, not a remote raw log. If local workspace expires, use the scripts and the retained owner's R50 to repeat observations.

|New relative path under combat|Commit|Git blob|
|---|---|---|
|depth/final-depth.py|4d9e7a8cceea6f121d495b5a6ec06b6fced8647a|d4d6e478f8b63427c9450d7379ec9c76ea705499|
|depth/final-combined-review.md|7cc74b9627fb4fb3ce406c1e3e4abfb4c0b716e6|ace2109c9073c06d2d9a7c3536015ed4f2dd3d70|
|door-depth/night-combined-final.py|797f555e32b210d85b1af87301fc7b1e04d88f3a|17fcf2ad15e1626264c9aca9ae1c7b78065fea20|
|door-depth/migration-combined-final.py|dbec0285eb66c3167dbf3434e551faf3ba601d75|b8c7702ac79363d903f12a37a831851752a28d00|
|door-depth/COMBINED-REPORT.md|8c0b390f93a706ead0a2996f704dca6dff5a4dd6|a1e43e0520f595fa346fd61756b4b56fecb7bc08|
|door-depth/FINAL-MIGRATION-REPORT.md|93951058235a7496c2291c6d64456b12b79a0636|b01fa08e9b12bf01bd2d7452de9b8059f9396405|
|impact/impact-final-combined.py|2c6c970da24d61b73b9da7635738699c1ff1fcdf|b6f69c9e0e83e91e43ef64f58cfc467bf846094f|
|terminal/terminal-controlled.py|72188bfcd6ea85d8d2c7880ec5918538be0eb8e1|a5a469a89d712431f6671538eb8e5958d3ce560a|
|terminal/terminal-natural.py|6c904f00b7cd54d8a15ac5d766e3bdfc3451b489|fa6d2c93152f42a67e3598150533994c7bb7fdeb|
|terminal/FINAL-COMPOSITION-QA.md|abfaca188cc01db15cf31abd4fc4ae67001b2aad|79171f790276735ae99cc02c9d3e885468f10a45|
|night-action/night-action-browser-v2.py|c3903bbdf6de380e538c0482a8373f464a486e0f|707354482513b69c779d63fbe95be92b6a7abe4a|
|night-action/night-action-final-390-v2.py|5d4124699a57b5d9568ef247f68479a2d0540cb0|7808977230cfb8793743df71b20fb03354a87e5e|
|night-action/QA-NIGHT-ACTION.md|b6804b42e4a5a4fe1649f03c4bb26253fc796e2d|e749e29f9d0543b8f0f23e1b550fc8eef820deca|
|receipt/run-original-core.js|5a5d731aad22ba79f29b3c2943dd0d90f3bf9f35|113ef0648bc36bdb3747eda8f5aa893dd803317a|

Original base and production candidate source are private-base-plus-public-new-overlay, not an uploaded full game. The remote branch is the actual durable recovery path for new work; no local-only intermediate package is relied on for source recovery.
