# Stage9 P1-D · current committed-beat label interval graph — REJECTED

**Decision: neither V1 nor the one authorized same-schedule V2 optimization is accepted for production. Preserve exact Stage8 default label renderer. No Stage9 label manifest or remote upload by this agent.** The numerical layout improvement is genuine in one pilot, but total new per-beat computation fails the 30Hz/low-end timing gate. No additional graph tuning or full candidate matrix; independent roster baseline is retained for a later actual candidate.

## References, scope, exact reproduction

- Vaaraniemi, Treib & Westermann, [Temporally Coherent Real-Time Labeling of Dynamic Scenes](https://www.cs.cit.tum.de/cg/research/publications/2012/temporally-coherent-real-time-labeling-of-dynamic-scenes/) / primary PDF: prefer coherent visual association over independent framewise optimum; projected anchor is crucial. Their GPU force method and omission of low-priority labels are not copied/applied.
- Gemsa, Niedermann & Nöllenburg, [A Unified Model and Algorithms for Temporal Map Labeling](https://link.springer.com/article/10.1007/s00453-020-00694-7), §2: distinguish presence/activity/conflict intervals and actual label–object obstacles. Preserve anchor-relative association, avoid unexplained switches. Offline visibility selection is not adopted for mandatory combat status.
- Bobák, Čmolík & Čadík, [Temporally Stable Boundary Labeling for Interactive and Non-Interactive Dynamic Scenes](https://dcgi.fel.cvut.cz/publications/2020/bobak-cag-tsbl/) / [primary paper](https://dcgi.fel.cvut.cz/wp-content/wpallimport-dist/publications/pdf/publications-2020-bobak-cag-tsbl-paper.pdf), §§3–4: reserve space over anchor motion intervals and limit interdependent movement instead of independently rearranging every frame. Their external boundary labels, leaders, offline full animation and MILP/MIQP algorithms are not adopted. Here the current committed rule second alone is available; future uncommitted state is never read.

Exact Stage8 recovered `dfcf8d34cf81bd622829346723118859603f1e8e`: screen `cac63b638232446a222f5ea40df67808646115359d0267b98820f961fe5ff03b`, rules `8e91bde3ddbf76029493b14f2ae2b2e43501c01295b762400313e3a6fe25a941`, entry `888ecc169f4caa4a406e2321e9e57fb0ddebd382870059af20c6b839eae4bf88`, host `4fce83a029913d0f824338d9fc5f769b606e49121b5670a50560d56d1aea41b2`, native `ed54f25576af07ec35a46275db41c72c14101bba7efe4b987411aaa5c14e7fa9`.

Exact same lawful naturally generated six-mixed map0 fixture at t62, 320×568 real Chromium touch `继续守厨房`→actual workshop→`总图` actual district. 106 actual rendered callbacks with diagnostic 20ms timestamps, no direct runtime rule edits, no screenshot or pixel/asset output. Baseline reproduced 11 relative jumps ≥12 logical px with same identity and anchor motion ≤6. cat4 t63 clock300→320: root +0.272 x, label relative108, same ordered label IDs; old slot actual production obstacles body:cat3 2.788 + cat1 1.003 logical² overlap, chosen slot cost65.52 vs old slot114.80. Across all50 sampled committed t63 frames witnessed fixed `[+54,-42]` zero hard/peer/fixture, but before beat previous actual offset −50.54,0 and baseline end +54,−42, simply holding right slot would create a worse entry jump and merely holding a different slot could postpone a jump at next beat. t62 fixed hard-safe cat5 would add19408.10 weighted fixture vs original0; universal hold/soft tradeoff rejected.

## One distinct bounded candidate

First/last exact current committed stage positions; if same actors/group membership/order/size/bounds and endpoint motion witness ≥12, sample entire committed beat at 9 knots f0..1 using actual `stagedFoot48`, `actorSize48`, original grouping and obstacle geometry. Choose at most **one rank** per beat. Fixed 8px anchor-relative lattice within existing76 radius + sampled actual baseline offsets, no prior-frame carry search. For each of eight intervals require conservative swept endpoint relative obstacle and peer rectangles zero intersection (including existing facility/empty soft obstacles). Dynamic-programming schedule minimizes max step and bounded jump count; last interval exactly closes to original baseline final offset. Previous actual same-object rank offset is continuity cost only. No rendering interpolation through obstacles, no suppression, no font/DPR/HP/number/target/actor/door changes. Predicted endpoint envelope is not proof of unsampled discontinuous staging; actual per-render validator rejects whole plan for remainder on context/identity/actual intersection conflict and otherwise applies same scheduled slot. Reset on camera/page/session geometry change, skip terminal/travel/protection-token scenes (protect existing Stage8 shield state), >16 cats, >12 labels, >64 obstacles or late first frame. t62 shield active and t63 not; soft gate still mandatory in all eligible intervals. This is one algorithm, V2 only memoizes same sampled feet/size/static obstacles and scalar/DP allocation math, does not change schedule or limits.

## Actual visual and state result (not a production pass)

|320 six pilot|Baseline|V1|V2 same-schedule optimization|
|---|---:|---:|---:|
|paired actual RAF samples|106|106|106|
|largest anchor-relative jump|108|88|88|
|jumps≥12|11|9|9|
|actual non-own facility full destination rectangle sum|2088.10|2081.47|2081.47|
|actual facility max per frame|163.947|163.947|163.947|
|new per-frame actual hard/peer/fixture increases|0|0|0|
|cat/chef/gate/peer/outside summed overlap|0|0|0|

106/106 exact raw rule SHA, targets SHA, clip, original actual sprite draw geometry/source/alpha/root, and label semantics. V2 all106 actual placed rectangles identical to V1. Candidate actual t63 50 active frames, zero abort, closed schedule `[-56,0],[-56,-40],[-56,-40],[32,-40],[32,-40],[40,-40],[48,-40],[54,-42]`; max88 at clock360→380. Actual route captured through t64 clock160, no separate boundary jump regression in this pilot. Conservative full sprite rectangles include transparent space and are not pixel/perceptual proof. Existing protection cue count94, productionFlow56, existingFX28 exact unchanged. Independent roster matrix baseline reproduced other larger cases (e.g. 320 map9 six95.71/29, 390 map0 six84/2, 390 twelve23.324/3, map18 six38.484/4); no claim candidate passed those because CPU gate stops before candidate matrix.

## Timing rejection (primary)

One committed beat plan had 9 samples (one actual current baseline reused), 297 lattice/actual offsets, max30 feasible slots, 21,470 swept intersection checks and14,385 DP edges. Two eligible beat attempts in 106 frames, 11 total sample calls, one solved. Deterministic caps: 8 intervals × <=48 feasible vertices; max180,000 swept checks /180,000 edges; <=12 labels, <=64 obstacles, <=16 cats; one rank, never extra per-RAF search. Still too costly.

Browser actual planner call latency measured with bound native `performance.now` captured before Playwright virtual clock installation (diagnostic 20ms draw clock separate), includes original current layout and sample/generation/graph computation; this is desktop Chromium instrumentation/single-run wall measurement, not FPS or phone benchmark. V1 plan onset43.9ms, ordinary median .45ms/max9.5ms. V2 exact schedule onset63.9ms, ordinary median .30ms/max8.5ms. The two onset values are noisy and other CPU activity could contribute; cannot claim V2 is intrinsically slower, but neither demonstrates credible safe <33.3ms even before paint. Actual isolated Node replay of same recorded geometry (seven interleaved samples, warmups, no browser/phone claim) V1 graph median6.009ms max8.902; V2 graph median1.704ms max1.985; 9 original base layouts median19.496ms max22.831ms. Graph optimization succeeded in isolation; total sample/layout production work remains unacceptable on measured browser. No escalation to another semantic candidate, no hiding information to fake performance, no extra full matrix/perf experiment.

## Remaining cause and next release gate

The causal issue is discrete competing preferred slots when actual body/peer/fixture obstruction starts within a committed movement; not primarily unstable queue order. The one interval method proved a local layout can improve but needs a genuinely lightweight advancement: avoid computing the full original layout repeatedly inside one render (e.g. reserve authored clear label/ground space from real room design, or an incremental conservative current-beat geometry planner with a strict per-frame bounded work budget). Such a future implementation must preserve real group/HP/rank labels, targets, protection, font/DPR and rules; demonstrate no worse actual worst jump AND count in *every* 320/390 six/twelve map0/9/18 focus/fit/workshop/pan/transition case, no hard/peer/fixture per-frame increase, exact raw state and hit/visual anchors, and real low-end timing headroom; preserve failure if any. Current Stage8 remains, not a fake new version. True mobile/WeChat compile, human readability/art and Stage5 performance remain unresolved.

## Local independent authored evidence, SHA256

Directory `kitchen-next-20261203/readability-stage9/label-interval/`:
- V1 `label-interval-v1.js` 56196095563769ace0d9eb8e60d1366471394a33ef126187428b5e35f52f4abe; `r50-label-interval-bridge-v1.py` ea4f2cfdcc71501438a8e299c6c2b2a64a72cb02f8dd8938465d44e61e97d24d; candidate screen b9c4e48f4a1f695b3549a213e52a9aab2383315f93e8ad682f210dedc7746a8e entry b711311fedda4c54ee7651f5448caf2482185a1bf975bdf020af12041a357d56.
- V2 `label-interval.js` 567d7da642fcd7f1f46ccb03c3be4b20c159eb013c3c647537bbb7f8ef97427c; `r50-label-interval-bridge.py` f5583f492f04bab7542100e2727d0918b73f70be951370ec0f9b914009f4ee41; candidate screen 37d8c8f792c898f0433bd3ff1d7589d183b126be34cf76ff64c810f20748df42 entry 579b93ecb8b36f161d2d177be326c1679932f3708540332c120e7607740006ef.
- `label-interval-pilot.py` d74bd3406141638301a7a1c25927a1efe395df9f0d07987e05a6a8538c6c2b14; in-memory uses exact Stage8 QA source bd8428726… .
- `label-interval.test.js` 98d473c980061d51fbcc4c421ff7b0aec18b4280a3cfefc66b695d46be1a6b1b; `label-interval-unit-v2.json` 2398236ee4577c474af042cb69b98d79faadced0ae111cf949db2cf85f92b756 (same graph/work/schedule, safe intervals, exact closure, camera reset/no sampling, real conflict abort PASS; short Node replay timings).
- `stage8-label6-baseline-v1.jsonl` e3f03ca040afcabc6a3d986cdb44e469a411726cdec8215d486f7d852daf8ade.
- `stage9-label6-pilot-v1.jsonl` a53cd7f43291ae0dce988c72171207a4d52b0df3dbdfe670e7e3fc21eaae6746.
- `stage9-label6-pilot-v2.jsonl` ae35abbd0ef52fc8468b53ba28a38f0857b76679f105020c279e424b40f86294.
- `pilot-geometry-summary-v1.json` aa065494cf1255fca2bcca394dca0bc8135d97e4ce11b5c1ee36b34cc465d6ab.

No product source, original media, complete H5, screenshots, image data or remote transfer made by this agent. All experiment files pure authored code/tests/numeric local evidence; both independent variants explicitly rejected.
