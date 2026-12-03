# Stage10 motion gap — current role identity and quick ordinary/skill sheet

Exact independently restored Stage9 `e263e12`: screen `3b47a2870a8de858092d2f02fe522ee06d57e7b4e13fa7f810c8d3b4024e22e0`; rules `8e91bde3ddbf76029493b14f2ae2b2e43501c01295b762400313e3a6fe25a941`; entry `3e6bc7f5fd9e1d506bf01c52732f0ac252c4bc0f7fd995a2c71192458350770a`; host `4fce83a029913d0f824338d9fc5f769b606e49121b5670a50560d56d1aea41b2`; native `ed54f25576af07ec35a46275db41c72c14101bba7efe4b987411aaa5c14e7fa9`. Standalone screen-only candidate `774296774544a58e57e9de8e2b8dcec275c56ba8a0ee88b68d61f86168062232`, entry `8b10e8ba29a7b9bdf85f91beed37e79e8d04b59cd90a16335685a1413a7a2c63`. Other components unchanged. Legal fixture initialized via Rules.create + calibration (sha fe886ac7e52fc6f4eb7c632d647e3ec34b303ca55fbaa5144c43480adacc375a), no mutation after entry. Actual browser, trusted native touch on both 320×568 and 390×844, real CDP medium safe area [44,4,34,4], DPR2; virtual clock for observation only. No original source, rule, state schema, image, asset, screenshots, art generation, full embedded H5 write or upload.

## Reproduced and fixed one concrete action-selection gap

In current `raidPage` the Orange quick-night atlas gate uses `(a.pose===1||a.pose===2)` for the existing row1 ordinary paw four-frame sequence. Actual `Rules.raidTurn` sets pose1 for a successful basic door paw, pose2 for skill or partner; true food pickup has separate rule pose3 but quick visual uses neutral unless actual hit. In the real orange quick skill, authored skill `founders` pose2 was selected by `raidPose`, then incorrectly overridden by ordinary row1 during the initial action window. This is not a lost image or heuristic anatomical mismatch.

Actual legal map0, thin profile, Orange solo route title→cat night→12-turn→real card selection/start. Actual t1 paw door3→2, hp5, no hit; t2 skill door2→0, hp5→3, event `蓄力撞门 · 被水弹击中`, actual hitTurn2 and cooldown2. Both sizes reproduce:
|Actual visual action age|Prior paw source|New paw source|Prior skill source|New skill source|
|--:|--|--|--|--|
|16ms|catMotion41 (0,192,192,192)|same|ordinary row1 (0,192,192,192)|founders skill (352,0,176,176)|
|144ms|catMotion41 (192,192,192,192)|same|ordinary row1 (192,192,192,192)|founders skill (352,0,176,176)|
|256ms|catMotion41 (384,192,192,192)|same|founders hurt (528,0,176,176)|same|
|384ms|catMotion41 (576,192,192,192)|same|founders hurt (528,0,176,176)|same|
|512ms|founders pose1 (176,0,176,176)|same|founders hurt (528,0,176,176)|same|

Fix only the exact gate with `KitchenQuickRaidMotion.ordinarySheet`, requires actual Orange rule pose1, non-hurt rendered pose, 0≤age<480, original sheet readiness. Preserve normal sheet timing, original same-turn skill/hurt precedence (after220ms real hurt), static action illustration after window, position/bounce/alpha, selected source key and all other species. Partner pose2 also cannot masquerade as ordinary row1 under gate; distinct partner body/action-specific visual not independently replayed here. **No invented skill frames**, no attempt to alter raw art, contact point or world foot. Existing static skill crop is correctly selected, not a new skill sequence.

All four real runs (two widths × baseline/candidate) pass, 32 trusted actions each, zero errors. 10/10 actual ordinary draw samples identical; 10/10 actual skill destination rects and alpha identical, four incorrect initial skill atlas samples replaced, six later hurt samples unchanged. Actual initial/paw/skill complete serialized stateSHA identical old/new and widths:
- initial `175d5ca767e25bf99a88a27de7b79d156c3665cec03e95d0001c6966d7e97412`
- paw `917e36f8de2f9d8fdbec26ffe4076d414d75b4ff751572038bf69e710c5836bf`
- skill and real persisted saved/reloaded state `228a6a544c806c22caff182326b78fdab742ca8222ff005d3dec043a2557147a`
Actual save→title→page reload→same quick raid restored exact same rule/record bytes, no past ordinary sheet replay; no fee/HP/cooldown change. Expired wall presentation age after real reload differs by16ms (4248 vs4232); it is not saved state or action replay. Exact static pose/crop/destination/alpha and rule store remain equal. Unit 2736 selector combinations (19 kinds × four rule poses × four rendered poses × nine ages); all old behavior exactly retained except inappropriate pose2 use, no rule mutation.

## Current selected-card identity (19 cats) and 13 wardrobe source audit

In each actual quick route, native touch center of each 19 card across all three pages, check real decision index, selected flag, actual registered target, selected preview and Canvas atlas source cell match. All 38 baseline and38 candidate role selections pass; exact selected-card compare old/new. No current selected-cat mismatch observed; this does **not** prove original lost R57 frame/patch recovery.

|Atlas|Actual role row order / 176×176 cell|
|--|--|
|founders|橘猫、掘地猫、灵巧猫|
|flight|穿堂猫、焖锅猫、长舌猫|
|stoveVisitors|熄火猫、尝汤猫、锅盖猫|
|kitchenVisitors|蒸汽猫、擀面猫、口袋猫|
|visitors|海绵猫、糖浆猫、拨钟猫|
|pantry|纸鸢猫、米袋猫、回声猫、雪团猫|

Selected preview actual skill column2 ([352,row×176,176,176]); identity/order independent from visual anatomical pose quality. These existing loaded source images provide distinct crop rows, not our claim that every design is perceptually distinguishable in grayscale.

Separate read-only exact Stage9 wardrobe check, actual title→衣橱→13 card taps and each actual four action previews (做饭/休息/受击/欢呼), save/return/title/refresh/reopen. Both widths 13/13 styles, 52/52 actual preview source crops, 69 trusted touches each, zero errors. Default outfit0 `actors` (220×220 cells, row0); styles1–8 `garments` (192×192 cells, rows0–7); styles9–12 `finalGarments` (192×192, rows0–3). Source x=pose×cell, y=row×cell, actual selected record persisted for each. Last actual star style12 reload uses `finalGarments` [0,576,192,192] with same store SHA `d7ff71d3b2786a9980af7389e4574db9ae12fecb2063f05e390ee6a50e83f053` both widths. No wardrobe source change needed. Numeric preview crop proof, not actual all-style world animation or unlock/monetization assertion.

## Current source and remaining dependency (do not pretend restored lost media)

Exact Stage9 `body(kind,...)` current selector: only Orange has loaded true `catMotion41` 192×192 four walking/ordinary attack cells in rows0/1. `walkingFrame` uses actual age/110, ordinary attack frame age/120; orange hurt/special are still static existing crop. The other18 use existing authored static pose cells and procedural stance/walk swing; no hand-drawn three-direction continuous clips. Native sign mirror policy: independent 灵巧猫 skill drawing is authored left-facing, other existing crops follow prior native orientation convention. Current night foot `nightPlayerFoot(n,p,project,z){return project(p);}`; facing follows actual current/next horizontal route edge and retained last horizontal face. Stage6 `KitchenNightMotion` ensures skill pose exits to actual walk when moving except dash, pickup real committed pantry and no replay; Stage2 ordinary/time/skill presentation and Stage7 actual committed contact geometry remain unchanged. Prior current-patch evidence covers direction/route/hit, this Stage10 quick slice does not retest every combat action for19 species. No new contact/paw anchor fix or false claim of physical paw alignment (prior unresolved atlas gaps remain).

Exact Stage9 `chefMotion` uses default outfit0 `chefMotion41` 4 walk cells at120ms and 4 stir at180ms, only when matching action and image sheet ready. Nonzero outfits and rest/hurt/celebration retain static crop with Stage7 `KitchenChefFeet.paint` alpha-support anchor (default static ratios [220,218,219,219]/220, garments187/192 from prior read-only measurement). True migration heading sampled from actual trace, chef hurt face from committed source, no root move in this change (prior exact Stage7 actual proofs, not new all-13 world direction trials). Stage9 prior safe fit/retreat route preserved; this Stage10 change only the discrete quick raid source gate, never real-time/world body geometry.

Remaining: actual authored skill sequence, food/death frames, per-role front/back/side continuous motion, garment walk/stir/hurt animation, real anatomical contact/secondary ear-tail/apron movement, physical phones and WeChat build/human trial. No recovery or regeneration of missing original R57/RB art, no alpha-pixel or subjective aesthetic claim.

## Deliverables

- `quick-motion.js` 00e9ea9648ba6b48ccac17e6e0e1daf4033adeb37ce042756c8c472c0f682542
- `quick-motion-adapter.py` `adapt_screen` strict Stage9 source prefix a7dd36327732dbf61cf85522d7c48d92c56b7188aeee9038506401b6ce93e4bc
- `quick-motion.test.js` 5c4acbf1f09489877a08d48b389cee0c6f9a3f78c6e6333fefbf118a8f5dace6
- `quick-motion-browser.py` ba8a3d8dd81d724504ff107e5bb8d030a1374de1dd964997107bb06314c9a86d
- `quick-before.jsonl` 274ab2a35338a2f8c78d452960d147a4be539a01d7f58121af2762d4fc9b1f1c
- `quick-after.jsonl` 9957906a00ec3147cf630f0d7addc1eca066f6dc476a6954c59481672dcd23db
- `wardrobe-current-probe.py` 97f265064a18269b6c5ebfacd5ac133af198b3cbda7fdaea93f4d6362ae4359c
- `wardrobe-current.jsonl` 8e4697cdd2128f39d24489271c427dd235d11d323dcb195ba3dcb2d454ec0495
- `compare-quick-motion.py` 1ca18a6c4fba500642c8925b30448b1156fad297c81997028e6965fb892093b4
- `motion-comparison.json` 4f641bace6d157e620912a436eeb56a41fb70a9852b7d264de991d97742df3f3

From workspace root execute Node unit, Python `quick-motion-browser.py --log <new JSONL in this dir>` and again `--candidate`; `wardrobe-current-probe.py --log <new JSONL>` only baseline; `compare-quick-motion.py` verifies preserved logs and prints numerical parity. No full H5 stored. The report is independent, pending final combined exact-source representative.
