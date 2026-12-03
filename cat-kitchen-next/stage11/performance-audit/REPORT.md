# Stage11 R53/RB2 performance audit — no new product cache

**Decision: no performance candidate.** Preserve exact Stage10 product and source. The only newly demonstrated repeated geometry search fails its preregistered meaningful-local-cost gate, so do not create B or run A/B/A, repeat the software full-render matrix, lower resolution, hide effects/entities, or claim 30Hz/60Hz restored. This is a narrow evidence-only audit, not an empty product patch.

## Exact base and historical negative
Fixed Stage10 remote d6ddd4d from restore-git-stage10-d6ddd4d:
- screen 75e192607a29e953570ecad333a9190b51198891e5beb634abe1eada147fc897
- rules 8e91bde3ddbf76029493b14f2ae2b2e43501c01295b762400313e3a6fe25a941
- entry f45888803818722096dc8c1c2448a355921f687db8c328ce05803ea94dc62981
- host 4fce83a029913d0f824338d9fc5f769b606e49121b5670a50560d56d1aea41b2
- native ed54f25576af07ec35a46275db41c72c14101bba7efe4b987411aaa5c14e7fa9
- 45 original embedded media strings verified; no media or complete HTML written.

Prior exact Stage5 negative is retained, not retimed or relabelled as Stage10:
- AA-BASELINE.md SHA1deb2b9df5fac17b97a487a33b535d7ddc265292e5578bfa173219852c95f260, 48 actual A/A runs in software ANGLE SwiftShader, fixed original DPR2. At 4× CPU12 cats, median per-run RAF p95 191.67ms (320) /245.82ms (390), every median long proportion >50ms=100%. A/A p95 max absolute drift57.375/69.115ms; only 3 pairs each, not statistical significance. At 1× 12 cats p95 33.35/42.11ms, tails not consistently30/60Hz. RAF callback timestamps are not displayed frame/scanout.
- ABA-MEMO-REPORT.md retains exact Stage5 actor-foot/size frame memo negative, independent strict command parity but B vs adjacent A median p95 improvements10.825ms (320) /2.1675ms (390), both below observed A/A drift, 390 cold-title slower627.9ms exceeding its observed132.3ms AA band. All 4× samples >50ms. Failed gate; no further workloads. Exact raw ABA log SHA81245582112fdee5fd1e7af947fd97b8d688b56d9cfc38506e3496f72bb045f7.
- Stage5 profile (separate diagnostic, later actual terminal loss/timeout retained) had (program)3537/4127 samples ambiguous native/idle; measureText26+21, defenseCrowd48 22, stagedFoot48 18, drawImage9. Inclusive BeginMainFrame p95 265.55ms vs final compositor DrawFrame4.35ms, no RasterTask captured. Cannot attribute entire gap to geometry or JS. Explicit prior failed canvas memo/cold large blit and culling experiments are not rerun. Neither archived R53/RB2 performance claims nor old hardware claims are inferred from this actual recovered Stage10 source.

## Static source audit and bounded actual counters
- syncLayout invokes Rules.mapLayout each draw; mapLayout caches stable chapter/version geometry, mapGeometry44 caches integral mask by actual activeLayout identity. No code-based evidence of per-frame invalidation. overviewCamera can be called twice in a district frame (stage and nav) but focusView44 searches only on new layout/no z/height delta>30; same actual bounds settle every call.
- Stage9 night control reflow looked like a duplicate initial geometry search (centerOverview uses 54/viewH−62, nightCamera uses new bounds). Actual permitted hit50–68 changes h by at most24 below threshold>30 under same exit reserve. Thus no repeated initial search; altering centerOverview now would change camera behavior, not a safe performance fix.
- Static corridor deliberately paints mirrored exterior texture20 draws (5 rows ×4 cols) plus clipped original corridor surface24 draws (6×4)=44 actual drawImage calls; actual roomPainting paints two atlas layers, theme0 alpha floor texture, contact/lum gradients. Layers overlap and are not provably opaque; direct deletion/culling or new large canvas composite would change visuals or revive prior failed pipeline experiment. Existing per-frame actor/slot sizing repeats (stagedFoot48 and deviceSize48), but actor memo was previously rejected and no real-device cost attribution supports another test. No edits to labels, clocks, bodies, effects, draw cadence or resolution.

Actual count-only probe, exact production source in memory plus read-only counters, native touch and deterministic functional-time virtual clock, **not perf timings**. Two cases pass 9/9 trusted touches, no errors, normal high DPR2, original CSS and backing. 390×844 lawful Stage5 stable model t111 twelve cats stayed12 and live during measured short progression; fresh actual 320 severe realtime night entry via the actual cat picker. All observed steady layoutIdentityChanged counts0. Actual per-frame results:

| Phase | Frames | focusView44 calls total | Candidate-pair evaluations | Mask builds | Mask hits | Other observed actual calls |
|---|---:|---:|---:|---:|---:|---|
|390 workshop stable|17|0|0|0|0|per frame 1 corridor/44 image/1 gradient, 4 room paints/17 image/8 gradient, 113 stagedFoot,45 deviceSize,1 combat obstacle,crowd |
|390 initial district focus+steady|17|1|8456|1|51|per frame2 overview calls,1 corridor/44 image,4 room/11 image,113 stagedFoot |
|390 fitted district steady|14|0|0|0|42|2 overview calls/frame; same static actual draw count |
|390 actual explicit re-focus+steady|12|1|8456|0|37|same fixed anchor and view inputs; no searches subsequent frames |
|320 initial actual night+steady|17|1|14398|1|68|2 overview calls/frame, 44 corridor/11 room images per frame |

Actual night first overview oldHeight524 and actual h506, next overview oldHeight506, same layout/hadZ; only one initial focus call, confirming no false duplicate. Exact counters log actual-counts.jsonl SHA5c3b0837a54d147f702ad27f5130195ffe4c910cce6e7d400f66cb485bc696c0; runner call-count-audit.py SHA249f077335aa6da8816c296f9e9b2553406baba6f909c17e797e7ac1e3f31c7f.

## One possible distinct candidate investigated; stopped at A/A gate
Concrete repeated explicit selected-district fit→refocus search (not steady frame or cold composite). Exact deterministic outputs could in principle be cached using layout object identity, actual top/bottom/viewH/chapter, selected room, anchor x/y/mx, exact floor-array content; exclude travelling/night/lobby/terminal and all other calls. New state/room/layout/resize/invalidation risk, and only user-triggered repeated toggles benefit. No existing product implementation added.

Preregistered meaningful local candidate gate: same-byte real-clock A/A repeated explicit search median ≥5ms, then only if met one bounded A/B/A local operation with exact camera/target/actual entry parity. No probe inside candidate-pair loop during actual timing (count evidence independent). Two fresh Chromium processes A/A, Headless145.0.7632.6, no CPU throttle, 390×844 high original DPR2 canvas780×1688, actual stable legal t19 economy (same state fixture), image naturalWidth ready (dimensions, not decode). Six genuine touch actions each: continue, total map initial focus, fit/refocus twice. 12/12 trusted touches, no errors, both actual t20 live. Host shared loadavg1m 4.17–4.85 in same environment, retain and do not claim true hardware.

| Exact same-byte run | Initial local focus including cold mask (ms) | Two repeated local search times (ms) | Pointerup→correct frame callback proxy on the repeated refocus (ms) |
|---|---:|---|---|
| A1 |5.8|2.0,2.4|4.5,4.0|
| A2 |7.4|2.0,1.7|10.1,3.4|

All six actual focus results identical on both sides, exact anchor (188.5,414,mx8.5), room3, top54/bottom751.0769231, z1.9/cx256.2631579/cy260.5/h697.0769231/manualfalse. First initial actual input proxy44.3/36.2ms (not display input-to-photon). The local repeat median **2.0ms**, max2.4ms; gate≥5ms **fails**. Even eliminating whole repeated search cannot save more than measured local operation (~2ms typical), not persuasive for cache risk or pipeline bottleneck. No B, no A/B/A, no timing of full rendered FPS, no product module. This is a negative decision, not a performance claim.

Actual A/A log focus-aa.jsonl SHA3a4e0500a09e4003ada4028baf564e961df79624c59abaa983b3f0cb5192e7a1; runner focus-local-bench.py SHA96df16526873b6d06a18f0e8833720564a4d15d7f3d33a677a7c956dabd0fb2c. The runner contains an optional ABA test entry for a future actual candidate, but none exists or was executed; do not infer parity or benefit from absent run.

## Actual next evidence needed
1. Obtain proper authorized official WeChat compile/signing environment/AppID and original high-quality package; no compile/hardware claims in this audit. Actual low-tier Android and representative iPhone tests, native safe area and exact backing, no default quality reduction.
2. Same exact Stage10 production lock or final later accepted product, controlled legal six/twelve live fixtures plus actual full natural novice/standard sessions. Separately measure first true title, dimensions/actual decode where observable, initial room/composite, real input-to-correct-frame proxy; recorded native display/compositor traces if available. Measure actual presented frame intervals separately from RAF callback wall, warm/cold, p50/p95/p99 and >33.3/>50ms, no forced victory or hidden entities. Real handset thermal/load/refresh/DPR conditions explicit.
3. Establish same-device same-byte A/A variation before one trace-supported candidate. Attribute workload to raster/texture upload/composition/JS actual hardware, not assume synthetic CDP4× is phone. Only test a candidate if exact same-state commands/draw geometry and user routes checked and improvement beyond measured A/A, no tradeoff in cold/input/tails; keep negative. User-selectable low mode, if desired, test separately and explicitly, never count as same resolution.
4. No further software full-render timing unsupported by hardware evidence or new substantial local mechanism. Prior Stage5 A/A/ABA negatives retained.

All outputs numeric/source text local. No media/screenshots, full H5, new product source, upload or real-device performance claim. Browsers closed.
