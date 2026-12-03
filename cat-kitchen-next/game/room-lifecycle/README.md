# Stage4 — confirmed room-selection lifecycle

Independent source/text module over the exact Stage3 checkpoint. No source in
R50, the recovered checkpoint, or another agent's module was edited. No image,
screenshot, composed HTML, media output or remote upload was performed.

## Locked identity

- Base `kitchen-next-20261203/restore-git-ui-8f2ad82`, original
  `R50-restored-clean`, recovery's `ui/assemble-ui.py build_sources` entirely
  in memory. Exact baseline screen
  `2c0f778033857a213b95771c6015432c5458473b77d65f5dae780d8fe0bf6f8a`;
  entry `aea443131420daed4d1aa162011468bc0ca17749cb7a9e0800b9f4e1d16fd69c`.
- Rules unchanged
  `a93153ecd1dfaeeec048f2a91d7c8b82a37f535b30387216c59dfeacb74f3ff5`.
- Candidate screen
  `db45b12a9a17a999c4eba6790fc2f3331f91c95467484a52abb9704f0b40e8c1`;
  entry `0d531eed8817a4e0ce6984ff22f7cc723dc7c6fafefaae8bd3c3f4a470d68180`.
- `room-lifecycle.js` SHA
  `5bf03d23f82255fe024d850fd7b6e6101600715891afcbef5e8db34373a4f2ec`.
- `room-lifecycle-adapter.py` SHA
  `8710964a0915c46e3063019471a440c8f3b6569da02d2f0f0df1e6fce7edb5eb`.
- Adapter `adapt_screen(base_screen,module_source)`: strict base SHA,
  eight unique narrow anchors, prefix=source. Node syntax check passed.

## Actual confirmed defects and narrow corrections

1. `lobbyOverlay` explicitly created a new kitchen on **返回标题** for
   any pending chapter. Correct: return to title and let existing dispatch
   save the existing state, keeping chapter, loadout, foyer timer and actors.
2. `chapterBook` always called `R.startChapter` even for the same pending
   chapter. Correct: same scenario **待入座 · 继续选房** resumes the very same
   state and foyer via existing `go('mapSelect')`; other explicitly chosen
   unlocked chapter cards keep their original new-challenge/replay behavior.
   Existing live battle card lock stays in place. Neither `R.startChapter`
   nor mission/economy/unlock logic changes.
3. `journal` protected live rounds but allowed pressing a stamp to replace
   pending confirmed room selection. Correct: both live and pending
   (`status==='seat' && (foyer || chapterRun)`) journal map tiles are
   browse-only with visible explanation and no action registered. Theme
   navigation/back remain live. An actual idle title (no confirmed foyer or
   chapter) still accepts a map stamp and enters its real lobby.
4. `pointerEnd44` unconditionally accepted a non-drag release if the press
   began on map pan domain, even across to a rail action. Correct: a pan-origin
   short tap only dispatches within the same still-valid pan domain (same
   kind/key). The press-on-control branch still uses Stage3 precision guard;
   no change to original camera geometry, route movement, drag threshold,
   rail targets, actual zoom control or layout.

Stage3 already initializes the foyer during `go('mapSelect')` before saving.
Consequently **重新选房** immediately leaving/reloading is already fixed;
do not rewrite that code. This was independently reverified.

## Real native evidence

The exact H5 host loaded in Chromium headless-shell, DPR2 at 320×568 and
390×844. Only read-only numeric Canvas fillText anchors were observed. Every
interaction was actual CDP native touchStart/move/end (trusted events);
virtual clock controlled the frame for deterministic reproduction. No direct
rule calls used for menu interactions, no screenshot extraction, no network
outside intercepted test host, no state injection after each fixture.

For pending chapter fixture, actual title → 章节手记 → 窗台开灶 → lobby at
2.565s → actual 菜单. Foyer's owner array `[1,0,0,0]`, first teammate
actually arrived at route node3, other actors at node0; chapter0 active.
The saved state was read from localStorage and independently loaded unchanged
for repeat-card, journal and rail tests. This is not a fabricated rejected
save. For terminal fixture, exact Rules generated a legal untreated battle
through the tick before natural loss; only normal workshop metadata matches
existing UI seat transition. Its true final tick runs inside actual browser.

| Check | Baseline 320/390 | Candidate 320/390 |
| --- | --- | --- |
| Chapter1 lobby menu → title | Lost chapterRun and all foyer data | Both preserved exactly; title **继续选房** |
| Reopen actual saved chapter1 → same card | Foyer 2.565 → 0; owners [1,0,0,0] → [0,0,0,0] | Same 2.565 time, owners, all routes and chapter retained; card **待入座 · 继续选房** |
| Pending chapter → stamp02 | map0 → 1, lost chapter | Identical full stored state, map0; **选房进行中 · 印记仅供浏览** |
| World→rail 4.5 logical units (<6 drag cutoff) | **聚焦** → **全览**, unintended | **聚焦** unchanged; deliberate exact control tap toggles |
| Real active battle → stamp02 | Read-only, identical full save | Same |
| True untreated loss t49 → rematch, immediate reload | Same-frame commit saved seat+foyer (time0), round1; same exact save after reload, title continues, actual lobby resumes | Same; no new code needed |
| Real idle title → stamp02 | Open map1 foyer | Same |

Two widths x six independent paths = 12/12 successful baseline captures
(with four negative cases on each width), 12/12 candidate checks passing.
8/8 reproduced wrong actions eliminated. Zero pageerrors; 46 logged trusted
touch-end events per run set. Rematch fixture's true calibrated seed after
newly created round `2959855665`, round count 1 retained. Reload occurs
immediately after actual rematch callback with no intervening rendered game
frame. It is browser reload, **not** OS process termination, power-loss,
real WeChat host or physical phone storage test.

Native short slide CSS points, same for baseline and candidate:
- 320: (247.419,501.881) → (247.419,505.875), 4.5 actual logical points;
- 390: (301.708,763.292) → (301.708,768.167), 4.5 actual logical points.

Legitimate rail click was verified before and after this edge path.
Existing world-to-world short-tap routing and drag math are not redesigned;
mode/region crossing is guarded. Chapter body movement/occlusion, other
chapter unlock progression, case of confirmed non-chapter foyer stamp
(shared predicate verified by unit), exact real device host and multi-module
Stage4 merge remain outside this individual actual matrix.

## Reproduction

`room-actual.py` requires this exact restored checkpoint and original
assets in local workspace, builds entry only in memory, checks all expected
hashes. Use unique text output within this isolated directory:
`python room-actual.py --output /ABSOLUTE/this/folder/baseline-new.jsonl`,
`--after` for candidate, optionally `--width 320` or `390` and repeatable
`--case`. A failure records actual traceback and fails the test. No image
artifact or source persistence.

- `room-actual.py`: SHA
  `dc14af34fc58a4040c0a6569603c0a8a023c375b5315121f093175644d77517f`.
- `baseline.jsonl`: SHA
  `3403f2111a0ea823d6ac3c12a3e1425c461e6b1df962fd038214cb0aadeb8ae2`.
- `candidate.jsonl`: SHA
  `3b81c9c710fa6be815c0b544ebbd1faafc63e604c7667236a3cdbae090811aad`.
- `room-lifecycle.test.js`: SHA
  `8384f085630d9aa029ac0985f0327ae49a0e726dd77ebb32a683db898f2d5ca6`.
  17 helper assertions pass: idle/confirmed/live/ended, same vs different
  chapter, journal guard, same/different map pan domain.

No performance claim or new artwork; no stored historical backup changed.
