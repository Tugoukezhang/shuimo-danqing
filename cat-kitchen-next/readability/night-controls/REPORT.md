# Stage9 night-only control reflow — exact independent acceptance

Fixed Stage8 `dfcf8d34cf81bd622829346723118859603f1e8e`, all five restored-source locks exact before each observation: screen `cac63b638232446a222f5ea40df67808646115359d0267b98820f961fe5ff03b`; rules `8e91bde3ddbf76029493b14f2ae2b2e43501c01295b762400313e3a6fe25a941`; entry `888ecc169f4caa4a406e2321e9e57fb0ddebd382870059af20c6b839eae4bf88`; host `4fce83a029913d0f824338d9fc5f769b606e49121b5670a50560d56d1aea41b2`; native `ed54f25576af07ec35a46275db41c72c14101bba7efe4b987411aaa5c14e7fa9`. Independent candidate screen `b6cf76a9de156cc36f7bd40dac1fe20c74c9a4bea6da1340ccc09e8e08468886`, entry `bb5e80cb00c114037c158bf08f2b5d565e4d98da7130c00de00c6996a1008759` (rules/host/native unchanged). No rule, fee, asset, state, pointer dispatch, CSS host, backing quality, defense control, or shared map-navigation implementation changes. No image/pixel readback/screenshots/media/full embedded entry written or uploaded.

## Reproduced actual issue and narrow fix

Real mobile-emulated Chromium with DPR2 and actual CDP `Emulation.setSafeAreaInsetsOverride`: 320 extreme [74,12,48,12] computed CSS canvas [34.5625,74,250.875,446], scale .696875. Old night HUD focus 65×43 logical (45.297×29.966 CSS), pause42×43 (29.269×29.966 CSS), primary footer111×52 (77.353×36.238 CSS). Actual targets registered and centered touched successfully; the deficiency is small effective physical hit geometry, not fabricated unreachable buttons. Other residuals include quick action H46 (~32.056 CSS at extreme), pause-sheet/result H49/53, and map rail. The rail's visual H38 is not its true registered hit: actual rail h44, widths46.5/59/45.5 logical, so extreme min ~30.663 CSS. The 44 CSS comparison is an ergonomic reference, not a claim of Apple platform compliance or actual millimeters.

Keep the five frequently used realtime actions: focus/near overview, pause, skill, return exit, dodge. CSS metric like defense candidate but independent named helper, cached by backing width/height so not an every-frame DOM layout query. `hit=clamp(ceil(44/cssScale)+1,50,68)`; fallback68 logical when native CSS geometry unavailable. Baseline H54 top / H62 footer now explicit `max(54,hit+2)` top and `max(62,hit+2)` footer; adapt the real map projection, clip, target rectangles, night-only pan boundary and focus shift to the same true available region; no separate zoom reduction. Header face widths reflow; status text sizes unchanged (actual proof below), three footer widths unchanged, note baseline vertically centered within enlarged buttons. Existing near-camera projection and true world coordinates unchanged in scale; Stage6 safe return reserves its same additional82 logical from new footer and chooses fit, preserving full route. No altered target, disabled semantics, fees, rule clock, or action callbacks. Shared defense/pan/nav are unchanged except exact night-only bounds branch. No new buttons.

Smaller secondary/quick/rail targets are deliberately **not** all fixed: making the rail taller with existing retreat toast would either collide with it or require more map reserve; full quick/companion action layout and pause-sheet sizing need separate reflow. Bounded native fallback68 is unit-tested (covers previously measured native extreme scale .667), not a physical WeChat device assessment; arbitrary tighter safe area may still fail44. Existing near-camera may crop distant exit (explicit near mode), which exists in baseline; actual fit/return action restores full exit and route. No claim of actual anatomy or aesthetic screenshot review.

## Actual dual-size, three topology, medium/extreme matrix

The prior legal Stage6 route runner is hash-locked and observed with numeric canvas/target instrumentation. Initial state constructed by genuine Rules.create and novice trail calibration for map0/9/18 (no post-entry mutation). Real trusted touchscreen title → 猫咪夜访 → 十二回合 → 橘猫 → 独行 → 开始夜访; actual paw and hide turns advance real steps1/2, save return. Then title → realtime → 掘地猫 → novice quota1 → start; focus toggle, actual 聚焦/全览 and +/− rail taps, real pause and continue; actual room pick and near view, actual closed gate dig, lawful closed-door tunnel traversal, actual pantry pickup1, press return exit, traverse physically and settle won, return night hub. Both medium [44,4,34,4] and extreme [74,12,48,12] actual CSS env values in real mobile emulation, same measured canvas and visual DPR. No screenshot or human-play/FPS claim.

**6/6 baseline and 6/6 candidate pass**, 144 actual trusted touches each, no page errors. Exact before/after equality: 36/36 sampled complete serialized night hashes and **386/386** retreat sampled night hashes (including 6 terminal frames), all six full serialized initial-live and fit state hashes, quick post-hide entire object, final win/reward record. All 380 live retreat frames have real foot, exit and conservative cat destination rect inside stage clip; all 11 graph nodes in clip at each return start. Zero body/foot/exit rail overlap, gate/exit toast overlap. Actual closed leaf draw order checks preserved. No new resource cost or rule mutation. All five live action target rectangles registered, each minimum CSS dimension ≥45.172. Root's 39–46% is not assumed: projected room coverage means sum of nonoverlapping projected room destination rects clipped to stage divided by full logical canvas area (not opaque pixels, map corridors, subjective art, or clip area). Actual values below; full fit/withdrawal preserved exactly, some near-view peripheral crop in compact stage (≤1.505pp in these samples), no change in measured zoom scalar. Main room/path/exit reachable.

|Viewport / map / insets|Min target CSS px old→new|Full fit room coverage % (both)|Near room coverage % old→new|Stage clip H old→new|
|--|--:|--:|--:|--:|
|320 / 0 / medium|32.156→45.172|45.584|53.034→52.326|524.29→517.29|
|390 / 0 / extreme|42.700→50.833|41.099|54.189→54.189|594.16→594.16|
|320 / 9 / extreme|29.269→45.297|38.237|43.818→42.313|524→506|
|390 / 9 / extreme|42.700→50.833|34.459|44.777→44.777|594.16→594.16|
|320 / 18 / extreme|29.269→45.297|35.703|42.549→41.087|524→506|
|390 / 18 / medium|44.567→53.056|31.653|43.617→43.617|605.88→605.88|

Fit z1.0526315789 all cases old/new. Near z by map0 1.8090452261, map9 1.9251336898, map18 2.03 exact old/new. Candidate 320 extreme actual five dimensions focus45.297×45.297, pause45.297×45.297, footer77.353×45.297. Existing near crop of distant route remains as intentional zoom, not a hidden lost exit. Numeric geometry, no claims of per-pixel visibility.

## Worst compact actual HUD / dodge / save-refresh supplementary

320 map9 extreme baseline/candidate 30 trusted touches each, both passed. Actual measured status glyph widths and font styles same; no status-to-status/primary-control conservative text ink rect overlap, all inside header:
|Text|Real font|Width logical old/new|Center x old→new|Baseline y old→new|
|--|--|--:|--:|--:|
|掘地猫 · 新手|bold 17px|100.058|62.112→62.112|19.990→26.487|
|7/7|bold 14px|19.452|43.799→43.799|42.979→49.475|
|0/1|bold 14px|19.452|115.763→111.432|42.979→49.475|
|60秒|bold 14px|29.558|193.779→184.117|42.979→49.475|

Separate compact save errors actual source strings are short (临时不保存/读取失败/保存失败), not newly squeezed. Real active dodge sets cooldown1.468 and flips side −1; disabled cooldown tap only elapsed1.436, no ability replay or underlying route move. Actual pause480ms rule snapshot byte-identical, pause after true meal pickup and save/reload: exact same stored SHA on both baseline/candidate `b36532f48a8633f6185235b043b41309c660db42bcd29d5f448f04892341a296`; persisted night SHA `53069356e6122a220ca5ee774018b1f3c66ab44b1a4c76e85e2529328420fced`, same after reload, actual title→nightHub→Continue returns food1/hp7/goal9 and unchanged record, normal return and win. Comparing full routes, six main and 60 retreat raw SHAs exact again. Prior test-only first attempts compared Canvas normalized font "bold" against equivalent "700" literal; retained failed logs, corrected assertion; no product source edits in between.

## Deliverables and reproduction

All files in this directory, SHA256:
- `night-controls.js` 7ac3d6200f1786e01b98f4e9089e8c0d59ffc483c7a89889ac8625e79fe30f1c
- `night-controls-adapter.py` (strict Stage8 `adapt_screen`, source prefix) d1a9615d4e665c53e159fd48656bd68bf50d98c4c1a0e5fe25294aba8c9ba0a0
- `night-controls.test.js` 5b126dbc83ca1e4dd6431601cf1ecf608550f1b843a920be5b5abcd01092179d
- `night-controls-browser.py` ab8537ad9f3b2fbd0069e75af85919b8bba80ebcd1c74c7bd283c1a295d743d9
- `night-baseline-matrix.jsonl` 582fccad572cbfd085a68bf5495a3e904c53582aaba107e19802146d1e840546
- `night-candidate-matrix.jsonl` 4fe30f767040d30fd83ebdf3513f15a0973393faff70fe02c4e402224f0a3b82
- `compare-night-controls.py` fdf4b0b583b8751ed53ce99d94a315467f04f02e9cfe4a05c168dee3559f3bf7
- `night-comparison.json` 23413dd44c9b0c49391364d0c5295906c956f860afdaaee68317c2fc2061bf1f
- `night-controls-label-lifecycle.py` c62b5d00f38eab68ed12ddc7c0c523efe23c5a1bb892028694ecda49a52ef980
- `night-hud-reload-before-v2.jsonl` 7884b684dfbab2ef61d438cd8d3e7a71c6f2c3024985dd327d3a79c99e9ce1b7
- `night-hud-reload-after-v2.jsonl` 3061113116a75fb2214cf3ee7d92e535e05d7e60ac21daa7d3c8f14552882f6c
- retained initial pilots `baseline-pilot.jsonl` 321e64b0965c58d7af8fd41a7485433f637e03f2f16ba9cc24d819fc4cce97c8; `candidate-pilot.jsonl` ebf92acc627e3ca0c82a437bb23329ef4929c527b8a5b86bd5c03b3c480291a0
- retained QA-only pre-correction `night-hud-reload-before.jsonl` 7dc44fca2d15f5b4f60cd92f6b43e59decafd84614673abe275d7f0111501677; `night-hud-reload-after.jsonl` 2123daa051a5362bb12da552b14acf7f2e63bb1d06b4b7637c35a7131e989a93
- combined exact future probe `combined-night-controls-probe.py` 316afb4b08dc25b273983461c3eee6d4d7a352f496b204f5d5214acc1229d393 (prepared, syntax only; run only after fixed Stage9 commit/source/entry locks).

From workspace root, use Node pure unit, Python browser probe with new JSONL filename inside this directory (`--candidate` adds isolated adapter, `--width`/`--map` optional), supplementary `night-controls-label-lifecycle.py` with same candidate flag and new log. `compare-night-controls.py` reads the preserved full matrices. Existing prior route runner hash is `6ff1d6f81a86441627a988498aa0b6cac876b97a74cd83d02a87d3352a8b320e`. Combined wrapper requires `--stage9 --screen-sha --entry-sha --log`, explicit optional prior checkpoint paths; default map9 exercises both extreme size cases. All artifacts text-only. No hardware compilation, physical device compliance, frame timing, new art, or full human trial claimed.
