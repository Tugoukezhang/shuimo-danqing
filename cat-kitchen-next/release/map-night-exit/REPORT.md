# Stage6 map / night exit / safe-area numeric acceptance

Fixed Stage4 baseline: screen `7cee8b97974abf0dd0cbe8860ad717c090483c688ba29a4fd380e1e0feacd3bd`, rules `7537a8f6e987cffa7710d91b419e00c2a67ee67d83ffef019a06b5672eff7de9`, H5 entry `8b90c281626eb13c356b8fe900c8aec272e1e6a45588e47420518321fcd1f639`, host `70d902fdb745b0a5f9c6cdb092fca52fe9e0f4ef49479030eb92c3bcef203fe8`, native `85e25247a37aec1f8192cada95454fbfa60b1cf58ac8bcedd0dd4c235812e881`.

## A. Real safe retreat: verified defect and minimal fix

Named route: exact native Chromium Playwright with trusted touch (not wx/iPhone/Android), legal Rules-created map fixture, actual initial title → cat night → realtime → digger → novice quota1 → actual room touch → closed gate → actual dig (door remains closed) → physically pass threshold → pantry pickup1 → press `返回出口` → settle won. Maps 0/9/18 × 320×568 / 390×844, both baseline and independent candidate, 6/6 wins each. No artificially applied damage, food, goal teleport or state mutation. Fixed browser virtual time; polls 32ms during retreat; true rule time and draw rectangles recorded, not performance sample. Existing input map projection changes together with draw; all 54 actual candidate actions trusted touch. All rule rawSHA at sampled stages and each retreat frame EXACT equal before/after; all 30 inward threshold frames had exactly one existing closed leaf painted after body (not visual proof of anatomical contact). Candidate safe return switches existing fit camera only if quota reached; reserves 82 logical bottom for existing notice/control rail, keeps manual zoom available, no action/goal/food/HP change. `kind==='night'` guard leaves all defense camera math unchanged. No new defense migration natural test here (separate parent routes); no claim of all arbitrary manual panoramas/near views tested.

| Width / map | Exit within 12px margin fails (live sampled frames), old→new | Foot under rail old→new | Exit under rail old→new | Max actor rect intersection rail old→new (logical²) | Max gate rect intersection toast old→new (logical²) |
|---|---:|---:|---:|---:|---:|
|320 / 18|66/68→0|0→0|0→0|0→0|0→0|
|390 / 18|66/68→0|0→0|0→0|0→0|0→0|
|320 / 0|45/63→0|0→0|0→0|0→0|0→0|
|390 / 0|45/63→0|0→0|0→0|0→0|0→0|
|320 / 9|45/59→0|1→0|15→0|127.62→0|0→0|
|390 / 9|58/59→0|9→0|2→0|1368.10→0|601.80→0|

Baseline actual exit x385.05/473.10 (map18 320/390) and x406.7/429.065 (map0) on first retreat frame, outside width360. Candidate actual x180 on all cases; fit camera reduction is a presentation zoom choice, not lower canvas/backing resolution or hidden avatar. Existing lower overlay remains and actual measured body/exit/gate clear in these automatic paths. Labels and atlas art not visually inspected, conservative rendered destination rectangles rather than per-pixel semantic anatomy.

Independent exact candidate screen `61a1f593e7957248c05209b91908d83f58c00ab746241fea02ae4f87ff7248b1` entry `02a4a2ddf0883fd8bcf72256160dbc4fded4e530a7bfcc996942120e24a20008`.
- `map-night-exit.js` bf004c7a0ee191278b2622a97594b16015cd7c76b876499cfc1d934b3957b75f
- `r50-map-night-exit-bridge.py` 1e8608fe23d400c9df209e6410d3b3e3b8144176522ddefde0957f73ccec98a9
- `test-map-night-exit.js` 440a102b7b3a163497fcc030338597a6de12b522e3344d1c9122b2c725214392, node pass; helper leaves raw state unchanged.
- `night-exit-browser.py` 6ff1d6f81a86441627a988498aa0b6cac876b97a74cd83d02a87d3352a8b320e
- `baseline-night-v1.jsonl` 21956a373ec276772d7006225b1d6b49996b90cfaad9c9ef68bd7acf394ae846
- `candidate-night-v1.jsonl` 35eb5fdb7c4b7074b94040ea5fda016e01356cf7cc4556ba5f1fae5ef0fdb3c4
- recovered exact runner `final-night-exit.py` 43aae9816ecceac6226542c20c848e36c710d269be32802db6b4e32dadcb51ac; exact final manifest supplied independently.

## B. Native safe-area host: no source defect in boundary mock

Exact native host in Node VM, fake wx platform window/safe area/menu capsule, actual native viewport and event callbacks. 6/6 configurations (zero, medium and extreme insets each width) high→low→high original DPR/backing/layout restored, actual mapped start/move/end logical tuples (179,71)→(202,98) exact, multi-touch blocks completion and triggers cancel. This is host boundary mock, **not** native app/real phone/WeChat build. For 320 with safe 12/74/12/48 and capsule bottom90, scale .6671875, logical44 becomes29.36 and logical28 becomes18.68 physical window units; 390 extreme 18/96/18/62 cap108, scale .9833, 44→43.27,28→27.53. 320 medium .734375 →32.31/20.56; 390 medium1.0611 →46.69/29.71. Real unresolved Apple size reference on tight safe area; don't falsely claim compliant. Native code unchanged. `native-safe-area.py` cfa048edccbd5130e3b7148dc055d9c158d7cef76602e3f654720794a3ab8f04; `native-safe-area-v1.json` a3dcb9d16b2385d69aac4c8399b18da7b282f6c043671f60c42a28d05a5179c9.

## C. H5 actual CSS safe-area defect and host-only fix

Actual CDP Emulation.setSafeAreaInsetsOverride, real CSS env measured nonzero values, Chromium trusted title → night touch. Stage4 CSS full canvas remained [0.25,0,319.5,568] (320), [0,0,390,844] (390), even at insets 44/4/34/4 or 74/12/48/12. It demonstrably paints into measured unsafe region. Candidate early host installs viewport-fit=cover, env padding and canvas fit inside safe rectangle, preserves original zero-inset dimensions/backing exactly at DPR2: 639×1136 and 780×1688, no arbitrary resolution cut. Actual tested rectangles [x,y,w,h]:

|Viewport|0|44/4/34/4|74/12/48/12|
|---|---|---|---|
|320×568|[0.25,0,319.5,568]|[22.1875,44,275.625,490]|[34.5625,74,250.875,446]|
|390×844|[0,0,390,844]|[4,44,382,766]|[12,74,366,722]|

6/6 before/after touch entrance legal, zero-case box, backing and 14 title label count unchanged. No new overlay. Extreme 320 real CSS44 logical→30.66px / 28→19.51px, remains size-reference failure (no claims of native pt). One final adapter adjustment checks real CSS box before pointerdown/move/up, while resize/observer react to actual geometry changes; no duplicate dispatch. Final dynamic actual 320 CDP 44/4/34/4 → 44/8/34/0 while held same target: box x22.1875→18.1875, same dimensions, old release remained title (identical 14 labels), fresh trusted touch entered night; pass. Static 6-case evidence from earlier adapter before only adding these three checks; final dynamic entry `cd796bad180e42779bcb153bbc5136e18693faeb2b20bdba4db0daf4943ea84d`, previous static entry `a7cc69c704fc713592e6ca9e8f1090124cd9724b6f6b1f213bb01423416979f4`. Native unaffected, rules unchanged, no screenshots/asset/complete H5 written or external transfer. No claim real iOS/Android notch or viewport behavior.
- `h5-safe-area.js` 6b783058aee2c41cafb3017315fd9fed06278a44df76d3d73927402dfb115ff2
- `r50-h5-safe-area-bridge.py` 383dbec558c5203c21e4d270cc0e7c5e5d6798aa51e0219af899cc55e18ae6f2: `adapt_host(src,module_source,expected_sha)`, explicit exact current host link after asset lifecycle. No visibilitychange changes.
- `h5-safe-area.py` e408536126cc7d6f8720c60bbb02b33c2a76e6f68c658436404dee62d66b077a
- `h5-safe-area-v1.json` d2a191171cc47b738f6a69528e022552d321d620eed1f1b165c5ff32fa844b82
- static candidate `h5-safe-area-candidate-v1.json` 268490d7cf45608de451cc54d105dc9cc64f584454ab75ffecdb651933044c4e
- `h5-safe-dynamic.py` 736aab58b8c337bf7951eb7c9c0b8b7a4bbcbe21aaee7163772645b53f3f5417, `h5-safe-dynamic-v1.json` 850c335bf3121a4ff0ecfbf90f3cf964b7c962298ffb48ee5e57c2398480ff07.

Reference only: Apple [Game controls](https://developer.apple.com/design/human-interface-guidelines/game-controls.md) and [Designing for games](https://developer.apple.com/design/human-interface-guidelines/designing-for-games.md) direct touch, safe area and primary44/secondary28 reference (CSS px not native pt); Unity 2D [animation](https://learn.unity.com/article/how-to-animate-2d-characters) and Riot [visual effects](https://www.riotgames.com/en/artedu/visual-effects) / [gameplay clarity](https://www.riotgames.com/en/news/valorant-shaders-and-gameplay-clarity) prioritize unobstructed truthful gameplay. No copied assets/design. Remaining risks: genuine device notch/capsule behavior, arbitrary manually zoomed maps, actual human readability, complete WeChat package build and real hardware cadence. No new image/asset or pixel data saved/transmitted; two early internal host-source diagnostic slices inadvertently included existing embedded-data text, immediately stopped, no attempt to extract or write it.
