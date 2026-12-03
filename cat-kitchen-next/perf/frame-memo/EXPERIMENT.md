# Stage5 render-only exact frame memo experiment — not default

## Rationale and exact boundary
The measured independent dense390 4× profile had 4127 samples: (program)3537, GC48, stagedFoot48 18, defenseCrowd48 22, label layout15; FunctionCall p95 46.61ms, rAF p95 266.6ms versus callback p95 34.6ms. This is a bounded JS repetition experiment, not evidence of a render/compositor bottleneck being solved or30Hz achieved.

Original Stage4 stagedFoot48 repeatedly scans/sorts same crowd and routes at same fractional frame (sort comparator, body, visibility, labels/obstacles, flights, fixed contact fraction). actorSize48 repeats same inputs for body/obstacle/label. New original module keys staged foot by exact actor identity and exact numeric fraction; size by exact projection function identity and actor. No rounding; raw function bodies unmodified as stagedFootRaw5/actorSizeRaw5. Wrapper names unchanged. No changes to pose, motion frame, draw order, projection, rules, hit targets, image sampling, quality or UI.

Each synchronous workshop/district/ending paint starts fresh empty Maps **after** R.second/shot/contact/terminal sampling and **before** existing last=now;buttons=[];g.save(). try/finally clears maps before scheduling next frame, including exception. No reuse in sequential rule callbacks, terminalTail.begin, input dispatch, after pause/next frame, between cameras or states; dormant on other scenes. Original consumers only read the numeric point fields. No cross-frame cache or retained actor data. Candidate not enabled in default manifest.

## Actual readback verification
Root independently restored all five source/test text files from dedicated remote commit99575f1 (no assets transmitted), executed verify-frame-memo.py against exact Stage4 in memory. PASS: unchanged original raw function body text, syntax and small lifetime/identity unit checks, 1296 controlled geometry cases (27 maps×1/6/12 cats×stationary/mixed×4 fractions×2 projections), all numeric outputs deeply equal, every outside-frame call fresh.

| Controlled repeated calls | Original raw | Candidate raw | Reduction |
|---|---:|---:|---:|
| staged foot | 75,498 | 14,850 | 80.33% |
| actor size | 23,976 | 8,856 | 63.06% |

These counts are actual independent **controlled function-call samples**, not per-frame timing, browser FPS, pixel equivalence, or natural encounter claims. Model also compares sort order, projected foot/label/obstacle/contact coordinates, size, visibility, removed-actor fallback. Actual fixed-phase renderer parity and controlled A/B benchmark are separate gates. Do not accept the experiment into default before both parity and measured performance benefit/nondegradation pass; retain all failures. No image/media writing, host/rules or source/default change.

## Locks
Stage4 screen 7cee8b97974abf0dd0cbe8860ad717c090483c688ba29a4fd380e1e0feacd3bd; rules 7537a8f6e987cffa7710d91b419e00c2a67ee67d83ffef019a06b5672eff7de9; entry 8b90c281626eb13c356b8fe900c8aec272e1e6a45588e47420518321fcd1f639.
Verified memo experiment screen b494abaf8099c6a92411f569dcb1f54198b9c36f1ea62eb03e089a1850a9917f; entry 94cc596891253c643732d9892763b111eac5a078adcb5797ac93a68e1856a53d; rules/host/native unchanged.
- frame-memo.js 2c42f1b670373bb9fa2a560b0a5c52561ac0979610aaced24d3d4144afb6f95d
- r50-frame-memo.py 546db08735bc69e070abfff0e22af90dfd6d5c24310150edf91ea708ee615cfc
- frame-memo.test.js d835016ecdf335643a369a3c532ab6f54cbe75a9ef08460f351e45040e0c34f1
- frame-geometry.test.js 9544fd3b4f55cdbca7b72fa431bf423db9f682b6f2838ba0cf51b5f763a550b1
- verify-frame-memo.py b0f6472fafec4834199b40c8e6ac511ad18842706239dc66862b7b0667abb34e
Re-run only after central timing slot permits: python kitchen-next-20261203/perf-stage5/restore-memo-99575f1/verify-frame-memo.py.
