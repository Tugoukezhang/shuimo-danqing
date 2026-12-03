# Stage4 independent explicit quality preference and card hold feedback

New original text-only implementation from fixed Stage3, not recovered old source. No rule changes, no writes/transfers of existing media, no complete HTML/asset serialization. No automatic resolution drop or frame skipping, no performance/battery claim.

## Actual quality settings

Exact Stage3 had no quality choice. H5 hard-coded original backing DPR=min(devicePixelRatio,3), native original backing DPR=system pixelRatio. New title top rail has “清晰画质” / “低分辨画质”, “点切换 · 规则不变”; actual disjoint target [141,3,126,50], existing audio target starts270, no new modal or pause panel. Default high retains original ratio exactly, even when native DPR>3. Only explicit low caps DPR at1.25 (or existing lower DPR), preserving CSS/logical input. Separate kitchen-quality-v1 key, not round save; invalid/absent defaults high. Preference storage failure is session-only and label reports “本次有效 · 规则不变”. No change to simulation speed, rules, art, node/world positions, rendering content, or touch guard.

Actual H5 fresh at320×568 and390×844 DPR2, representative native trusted touch entry. Old high matches candidate fresh exactly; choose low, reload, restore high:

| Width | Original/fresh high backing | Opt-in low backing | Reload retained low | Restore high |
|---|---|---|---|---|
| 320×568 | 639×1136 (actual CSS letterboxed width319.5) | 399×710 | exact399×710 | exact639×1136 |
| 390×844 | 780×1688 | 488×1055 | exact488×1055 | exact780×1688 |

Actual CSS bounding rectangle and entire in-memory serialized game state SHA remained identical across choice, reload and restoring high, on both widths. Preference persisted low on actual browser restart. High persisted key verified after restoring; second actual high restart not repeated (unit and native mock both restart high). Backing pixel count lower by about61%, no inferred FPS, decoded memory, battery, or gameplay performance improvement. Quality interaction tested at title, not full low-quality natural match.

Native exact host adapter updates the same viewport object and canvas dimensions on explicit preference change; pointer coordinate calculation unchanged. Actual native code executed in deterministic wx VM mocks320 DPR2 and390 DPR3 with safe-area and capsule bounds. Original high dims/viewport equal, low cap, scaled viewport, exact logical touch mapping, both restart directions, room-v1 sentinel unchanged. Mock390 low assigned width487.5 (real integer-coercion behavior not verified); no claim of real WeChat compilation/device, OS safe area or physical image quality.

## Actual missing press feedback

Original Stage3 guard correctly rejected cancelled/short-drift input, but title primary, hall wardrobe glyph and wardrobe card drew no existing pressShade feedback during a genuine hold. Same defect proved independently for prepare-mode card, open chapter card, night-cat candidate card. Existing scene controls and commerce cards had feedback based only on initial finger position. New helper only observes existing captured press target/session/context; both initial and current finger must be inside the visual and captured actual rectangle, page unchanged, no dragged flag. One matching card checks existing input context. No touch target dimensions reduced, no dispatch or Stage3 release guard changed. Existing subtle translucent inset feedback retained; no added overlay elsewhere.

Actual dual-width previous and candidate first pass: title primary, wardrobe glyph and wardrobe card hold each show 0 shades→one actual inset draw; cancel no action, 3.3 logical-px move outside (<6 drag threshold) clears shade and no action; genuine release selects actual outfit1. Rect unchanged, e.g. wardrobe card320 [125,237,110,87], 390 [125,292.630769,110,114.815385]. No page errors; actual low and restore quality check above passed. Final small adapter adds only three extra explicit shade calls at last visual line, not callback/rect changes:
- prepare classic [129,242,102,84] at320 / y381.076923 at390
- open chapter [10,118,340,123] at320 / h169.358974 at390; disabled/locked chapter remains unshaded
- night cat [96,79,82,108] at320 / h124.689231 at390

Narrow extra before/after actual 4/4 (2 widths×2 variants), 31 recorded trusted pointer events per case (124 total), no pageerrors, each true hold gained exactly one shade, cancel and short drift outside cleared/no action; actual prepare and cat release selects correct state. Open chapter tested real hold/cancel/drift only to avoid starting unrelated game; actual chapter callback untouched. Other raw visible cards outside these six scopes not asserted or indiscriminately modified. Existing Stage3 input guard remains same source and handles release. Main quality/wardrobe native proof earlier 4/4 before/after; final only adds these three call sites, no repeat full matrix. No image inspection, eye-quality assessment, native phone or performance pass.

## Exact locks and replay

Base Stage3 screen2c0f778033857a213b95771c6015432c5458473b77d65f5dae780d8fe0bf6f8a; host b585f11cef74da3e4767d6585b75e080b21ab044b1d759c24c4efa1500cf92b6; native5c7c3a1a6a89bcd8fdcad10f367f4e7b7acbfe255d7c9a1c916e738bdacc699c; rules a93153ecd1dfaeeec048f2a91d7c8b82a37f535b30387216c59dfeacb74f3ff5; entry aea443131420daed4d1aa162011468bc0ca17749cb7a9e0800b9f4e1d16fd69c.
Final standalone screen4d4beb1b27fd96cf75f5aaa812728a487cf6e0cd69831e55ad7b86deb1f1e9df; host70d902fdb745b0a5f9c6cdb092fca52fe9e0f4ef49479030eb92c3bcef203fe8; native85e25247a37aec1f8192cada95454fbfa60b1cf58ac8bcedd0dd4c235812e881; in-memory entryebcc543a948956d574341a08427bc359077843ba03efca51c1ed89acdf4b21ff; rules untouched. Host existing embedded asset string list exact. Adapter host uses adapter-only mode (module from preceding screen), screen/native each source-prefixed.

- quality-press.js 6929503249777c1dafeef3c1b624d87545d5b2ab35261dcbac325defbde6113f
- r50-quality-press.py a4a2e6810e969f82a18c1cf2076509ff3b2ae513c901ac42bd33182d185018a4
- quality-press.test.js bf09226c1d63eb6b7aba73a3926b3c1061942690fe4e1542f3fd1527e7cc39c1
- native-quality.test.js 475aabf6f9a81b0cc1c0c06c16cee863cfcb72cd10fbd8302468d0519713ead2
- native-quality.json ea0af92f492dfe51624dcecb71006d539725cadfbb246ad8124eb4a4f51f356e
- quality-press-probe.py 41a4c65cf0397f34e47c85bf8a8b0a3ab0cd683d1dcfb1d4f8934fb6f07d0d34
- baseline.jsonl df0c541a9c3f4aca26346b1a8b8f6df1092a04c0a7afa7bbb7c9d7be7e022007
- candidate-r1.jsonl 83a25fda75ba952bbe05186ff1b889abd13b95a44771a8cbf0fe9475ac59e50a (quality/wardrobe, earlier screen76579a1b32f5854dfe94b653ed6755d00aa2e7b05cde60c866140fd97f661008; exact same module and host)
- extra-cards-probe.py 46052b49a559690e64e9f5b80d49369f14ec4be592799e5ceb91c1f17ec306ca
- extra-baseline.jsonl 05b849c32628aa0e4125153aa7c99c24623f7b036e67ca0b3c6fad3c4edc1f10
- extra-candidate.jsonl a268f99cc1fafa4688f78d7e5f4a9ff1d8ea7ce30f663838a773d0c270a44b31 (final exact screen)

Replay with authorized R50 and verified Git-readback Stage3:
`node kitchen-next-20261203/game-stage4/quality-press/quality-press.test.js`
`python kitchen-next-20261203/game-stage4/quality-press/quality-press-probe.py --candidate --log kitchen-next-20261203/game-stage4/quality-press/replay.jsonl`
`python kitchen-next-20261203/game-stage4/quality-press/extra-cards-probe.py --candidate --log kitchen-next-20261203/game-stage4/quality-press/extra-replay.jsonl`
Remove --candidate for original reference. Native test accepts JSON on stdin containing {old: exact stage3 native string, new: adapter.adapt_native(old,moduleSource)}; adapter reads only text. Original assets stay in memory; logs contain numeric state/geometry and source hashes only.
