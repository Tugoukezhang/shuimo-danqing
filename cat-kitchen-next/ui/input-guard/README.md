# Stage 3 — single-frame target invalidation and exact press/release guard

Independent source-only candidate for the reconstructed game. No files in the
historic project or shared composer were edited. No screenshot, raster, asset
rewrite/upload, compiled full HTML, or external repository write was performed.

## Exact assembly

- Baseline stage2: `restore-git-combat-6a07/combat/assemble-combat.py` + original
  `R50-restored-clean`, built wholly in memory.
- Baseline screen `864898d9a67344ad5076b1e00cccc057f96ee8ab43857efb9d82c8ac572d68d7`.
- Baseline entry `e96770c19638a7d6ee7db4ce0133747be3a6ef41747c672c18b5e53a3c3441a0`.
- Rules unchanged `a93153ecd1dfaeeec048f2a91d7c8b82a37f535b30387216c59dfeacb74f3ff5`.
- Candidate screen `61671c0c6bec6c9fd671968fde28bb6a9056d5e664ac7b8308910472ff344322`.
- Candidate entry `7a18fa34edb1da662775d3145f10d1a43762743142669e0c41524283ad410bd1`.
- Source SHA `d9837c6b241f4099cdb08e0ef1666c683da2f1d1d6cff80c02db9a684fc71ca8`;
  adapter SHA `5c4dd03b6f4ba2a0ec324d141f7c92518a18b27cc87fc9440865ebddef18c598`.
- Integration: `adapt_screen(base_screen,module_source)` returns source module
  plus newline and exactly patched old screen; independent merge prefix mode
  `source`. The adapter requires exact baseline SHA and unique anchors.

## Mechanism

1. `dispatchTap` consumes the entire already-painted action target table
   **before** callback invocation. Changing kind/category/page/slot in place
   cannot leave old active callbacks. The next actual draw creates new targets.
   Saving and all exact Rules calls remain in their prior places.
2. `pointerStart44` captures the exact actual target, session identity, and
   choice context. `pointerEnd44` permits a non-pan action only if the new
   live target is semantically the same, owned by the same session/context,
   with the same rectangular extents (0.5 logical unit floating tolerance).
   Both endpoints must be inside the actual target, including existing
   custom slot hit predicates. Dynamic availability is respected by the
   newly registered target. Callback source equality is checked only on
   release across draw frames, not every frame.
3. Choice context includes page, room, slot, detail, filter/category, shelf,
   drawer kind/object, quote fields (via drawer serialization), item type/
   level/mods, prepare and several existing menu selectors, relevant actor
   state and modal states. Deliberately does not key on ordinary time or
   earnings. `pointerMove44` thresholds and all camera/route definitions
   remain original; world pan path preserves existing near-target fallback.
   Existing drawn button geometry and primary/secondary sizes unchanged,
   including 44 logical point targets and custom taller targets. This module
   does not pretend every inherited control meets the Apple physical-point
   accessibility recommendation.

The previous build/sell callbacks both checked the same drawer object alone;
cancel/choose-category mutated fields without replacing that object. Therefore
a previously displayed action could perform a purchase or sale between draws
even though it was no longer the current choice. Release-only hit selection
also allowed a 3.5 logical-point boundary slide to purchase.

## Native regression

Real Chromium headless-shell, DPR2 320×568 / 390×844, original H5 host, actual
CDP `Input.dispatchTouchEvent` touchscreen start/move/end. Stage2 rules
create and seat map 0 standard fixture (seed 305419896) at time 0; normal
workshop presentation flag and world room metadata match the seated UI.
All purchases, sales, menus and touches after fixture initialization are
real native game interactions, not injected Rule action calls. No data mutation
after initial saved fixture; status comes from real host localStorage. Actual
Canvas fillText coordinates taken in CSS pixel space and used for taps.
Controlled virtual clock permits the exact two taps before the next rendered
frame; observed same frame ID explicitly asserted. These are functional
regressions under a controlled clock, not frame timing or device latency.

| Action | Baseline 320 and 390 | Candidate 320 and 390 |
| --- | --- | --- |
| Show category selector, then old spray purchase target before next draw | 50 → 23, paid 27 spray | 50 → 50, all five local slots still empty; actual category selector visible |
| Sell: cancel, then old confirm before next draw | 23 → 36, spray removed (unwanted refund 13) | 23 → 23, original paid spray intact; actual device controls visible |
| Start 1.5 logical units above spray card, release 2 inside (total 3.5) | 50 → 23, paid 27 spray | 50 → 50, no slot mutation |
| Hold exact spray target 160 ms through a real redraw, release | 50 during hold, 23 after, one spray | same: 50 during hold, one paid spray after release |
| Move 20 logical units then return to original held point, release | inherited >6-unit drag cutoff, not re-run separately | 50 → 50, no slot mutation |
| After stale category rejection use new actual 生产 selector and 香草苗床 button | n/a, earlier wrong purchase closed tray | 50 → 28, one garden at exact Rules cost 22 |
| After stale sell rejection use newly drawn 回收 and 确认回收 | n/a, wrong sale already closed tray | 23 → 36, legal refund 13 once |

Example exact native CSS positions, unchanged before/after (tell apart
logical-point and CSS scaling):

- 320: 分类 (242.094,146.437), obsolete spray (232.331,202.350);
  cancel (223.900,271.575), obsolete confirm (236.769,233.412);
  slide (232.331,192.144) → (232.331,195.250).
- 390: 分类 (295.208,231.833), obsolete spray (283.292,300.083);
  cancel (273.000,384.583), obsolete confirm (288.708,338.000);
  slide (283.292,287.625) → (283.292,291.417).

Zero pageerrors in completed logged checks. Time 0 throughout these short
scenarios; no passive economy confound. All logged fixture status, player
and inventory values are consistent.

## Evidence and limits

- `guard-actual.py`: exact assembler, native touches, text measurement and
  rules-derived fixture; no screenshots. Reproduce `python guard-actual.py
  --output /absolute/path/to/this/directory/baseline-new.jsonl`; add
  `--after` for candidate, optionally `--width`/repeatable `--case`.
  All output filenames must be new and within this isolated directory.
- `baseline3.jsonl`: all eight baseline cases (three reproduced negatives and
  held positive per size). `after1.jsonl`: completed two 320 cases before an
  unrelated clock setup failure. `after320.jsonl`: remaining 320 after
  tests plus actual legal category selection. `after390.jsonl`: all five
  390 after tests and legal category/refund follow-ups.
- Earlier `baseline.jsonl` empty due harness scene entry flag omitted;
  `baseline2.jsonl` first two actual 320 results retained before harness
  category-row lookup bug. One environment disconnect during baseline2
  recovered; file and process result verified before proceeding.
  First after-run `Clock.pause_at: Cannot fast-forward to the past` was a
  harness start-time race, not a game failure. Clock lead increased to 2s;
  remaining checks complete without repeat full suite.
- `guard-unit.js`: 16 assertions on helpers: exact bounds, outside rejection,
  stable frame repaint, subpixel tolerance, moved rect, changed context/state/
  callback, consumed table, custom hit, world-only inherited 2/3-unit near
  fallback. Node syntax checks passed candidate.
- The observed live drawer was the side layout at both sizes; bottom tray
  and legacy shop benefit from the shared dispatcher but were not separately
  native explored here. Dynamic tray redraw translation tested by helper
  invariants and the real short slide, not an induced moving tray. Strict
  guard intentionally may reject a hold if the action's settings/geometry
  change; re-tap a freshly visible button. User-directed map pan path and
  priority remain untouched; map agent owns the separate actual map gesture
  regression. No performance, phone hardware/WeChat build, new art, or exact
  combined commerce-quote result claimed here. Final integration should
  repeat old category and sell cancel tests with the new quote confirm flow
  and test map controls/motion. Rules/economy not changed.
