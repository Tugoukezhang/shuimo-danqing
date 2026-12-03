# Stage3 independent camera / own-kitchen / map rail touch gate

New original text-only adapter against verified stage2, not a recovery of a lost branch. No change to R50, asset files, rules, world positions, default rendering quality, art, or button appearance. No media saved/transferred.

## Actual defects (before) and minimal changes

1. District's existing “回房” only called go('workshop') with inspected room unchanged. On both widths, actual own room0 → total → fit → select ally room3 → total → 回房 returned room3, not player0, despite the game's own danger hint “总图回己灶”. Existing district control now says **回己灶** and uses actual state.player only for live, nontravelling, valid owner. Existing “找空灶” remains during travel. Explicit fit is preserved; if returning from local focus, next district entry re-establishes own focus (no persistent stale ally pan).
2. Actual existing map navigation rail draw covers x203..354 near bottom but the three button targets had gaps. At maximum zoom after selecting ally3's real local focus, true native touchscreen at logical (249.5,571) on320 or (249.5,710.076923) on390 fell through to ally3 room target and unexpectedly switched to workshop. Existing three target rectangles now jointly cover the rail, using adjacent visual edges' midpoint with half-open boundaries; action/callback and draw unchanged. No overlap or extra buttons. x203..249.5,249.5..308.5,308.5..354; height44 logical, ending 1px before sceneBottom. The panel overlaps map art intentionally but never lets rail touches select underlying map objects. This is ~39.1 CSS px high at320 and47.7 at390, not a claim of44 native device points.

Pure module unit tests verified106304 rail sample points each exactly one target, no outside consumption at boundaries, correct action/identity preservation, and authoritative home/invalid/travel guards. Screen syntax pass.

## Real two-size native proof

Actual H5 DPR2 320×568,390×844. Legal controlled initial saves made by actual Rules.create/seat; map18, own room0. Real touchscreen title continue and subsequent game widgets; actual observed button rectangles and camera transforms (numbers only). No fake UI callback, runtime actor-state injection, screenshot, or performance claim.

| Test | 320 before→after | 390 before→after |
|---|---|---|
| Actual district header return from ally3 | room3→room0 | room3→room0 |
| Same visible nav gap | room3 target, exits district → rail minus, stays district | same |
| Explicit survey preference | candidate fit retained | candidate fit retained |
| Local focus returned to own kitchen | candidate recomputed full own projected map exactly equal original initial own focus | same |
| True empty slot projected center | candidate slots0,6 open correct build drawer, no purchase | same |
| True retreat / arrival | successful / same exact compared rule fields | successful / same |

Baseline gap at320 actual pointer x249.499993,y571.000014 selected underlying room rect [39.15,285.3,320.85,326.7]. Candidate same touch selected [203,567,46.5,44]; at390 actual x249.499991,y710.076923 selected candidate [203,706.076923,46.5,44] instead of underneath room rect [39.15,459.146154,320.85,291.930769]. Candidate remained district (minus due half-open/input rounding), no room target fired. Original three levels remain: room lens z2.03, selected district focus z2.1, whole map fit z1.052632; manual max z3.15. Candidate initial own-focus projection exactly equals reopened focus after returning from ally manual camera; own gate, chef and all seven floor centers remain within stage. Actual two selected empty cell centers open slots0 and6; slots unchanged after opening.

Actual migration at both widths: real chef-body center touch → “撤离厨房” quote → “确认撤离” → “找空灶” fit → real empty room3 center. At t0 ownership ['vacant','helper','helper','vacant'], real cost12 reduces old food50→38; route goal10 to3. No own return button while travelling. Real rule ticks complete t5, actual player/room3, HP59 (6 pursuit damage), occupancy ['vacant','helper','helper','player'], food [38,60,60,52]. Baseline and candidate exact compared t/player/travel/occupancy/movesUsed/food/slots/hp at four stages (retreat started, target selected, arrival, new own return); no claim byte-identical other unsampled fields. Returning from total after arrival uses new actual player3. No rule changes.

4/4 baseline observed negative/positive expectations and4/4 candidate passed; 48 baseline and62 candidate trusted touch actions, zero page errors. The tests do not claim native OS notch safe-area measurements, native phone/WeChat, performance, or a separate drag trajectory test. No untested broad pan or pointer-state change.

## Exact locks / reproduction
Stage2 screen 864898d9a67344ad5076b1e00cccc057f96ee8ab43857efb9d82c8ac572d68d7, rules a93153ecd1dfaeeec048f2a91d7c8b82a37f535b30387216c59dfeacb74f3ff5, entry e96770c19638a7d6ee7db4ce0133747be3a6ef41747c672c18b5e53a3c3441a0.
Candidate screen d0833c752663da30f9da2d59267c1b2755d30db9ecd3c7f993a6d197ad991f93, in-memory entry 827830567c7bc8ba96e7f693482a14447d47824581cb4c54e2f485bec6793847. Rules identical.

- camera-touch.js ad4bf325ecd10200fdfd8fc9e364a31230d89e29d38943b8f1acde7c728574e9
- r50-camera-touch.py 902cd54d342c3a5721dbac1c01996cf208b750225d245930d07baf5062323932
- camera-touch.test.js f51ef3efd6ea31b9c502ed5fa64b9cf2d8fa2b0b67d3a2c7ba5237b97868a95e
- camera-probe.py 73d8886f3b46d5a21e9141ec826ba3b149730a2d56de6a3373b2937e40b97051
- baseline.jsonl 39e4ee7454895fe116c32492953bb9f4da5e8bd5e892ca3b24e65f024062dff3
- baseline-travel.jsonl 8c8194818ba128d2365476624d4ae54c579e3eb3cfdeb417bfe8ee48b5e5e59f
- candidate.jsonl 3444ac81bcbfa6ef6ca1cb422fd7590e096143212d23a10319705c20b0bcf737

`node kitchen-next-20261203/ui-stage3/camera-touch/camera-touch.test.js`

`python kitchen-next-20261203/ui-stage3/camera-touch/camera-probe.py --log kitchen-next-20261203/ui-stage3/camera-touch/replay.jsonl --candidate` (without --candidate for base; --only classic/travel narrows). Exact composer reads verified R50 and Git-readback stage2 source in memory; only numeric logs written. No source asset serialization.
