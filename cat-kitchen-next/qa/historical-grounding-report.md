# Historical R50 → RB12 grounding ledger — independent exact Stage4 check

This audits the restored behavior, not inaccessible historical RB12 source.
No production change, media/raster export, screenshot, asset write or render
performance test. Original authorized PNG alpha was read locally only for
numeric coordinates. No eye-art or real-device claim.

## Current reproducible behavior

Exact Stage4 screen 7cee8b97974abf0dd0cbe8860ad717c090483c688ba29a4fd380e1e0feacd3bd,
entry 8b90c281626eb13c356b8fe900c8aec272e1e6a45588e47420518321fcd1f639;
all five composition hashes verified by the runner.
Restored foundational source src/grounded.js SHA
5ceaaac2cc6f8851d03294ef4ea6b89247bc5532054e4660b8159c63a812acff,
tools/assemble-grounded-r50.py SHA
8cabb1ea9669ed41717abdd0c8391ebefba4aa175985dcb406d675ae8f19ad06.
The bridge replaces only runnerChef with KitchenGrounded.lobbyPresenter:
runtime foot from actual route, facing memory per actor; costume portraits
use only pose1 and y anchor 187/192 (garment) or 218/220 (default actors
fallback), x=.5. Default healthy runner uses available 4-frame motion sheet.
If expected asset unavailable there is a conservative .93 fallback; this
is not a universal support anchor.

Existing reproducible proof: grounded.test.js four helper tests; depth
review/compare logs record map0 and18 actual lobby default outfit0 and
helpers1–3. The previous independent depth pair eliminated 14/14 wrong
overlap-order events while preserving world/route/complete save; the last
exact Stage2 320/map18 trace had zero inversion. Those tests do not cover
actual world movement of every one of 13 costumes or all four poses.

## New actual mapping validation

At 320×568 and 390×844 DPR2, exact Stage4 H5 entry in memory. Native tap
wardrobe, toggle both catalog pages and each of four action poses. Numeric
Canvas drawImage hook logs actual source atlas/cell and transformed CSS
rect; no pixel readback of gameplay. Each width 52/52 (13×4) actual
wardrobe-card crops observed, total104, 8 trusted native taps per width
(16 total), zero pageerrors and zero card rectangles outside canvas.
Measured CSS square card widths:
320: 56.800–83.425; 390: 90.427–133.473; aspect error0.
These are actual UI **preview mappings**, not grounded feet in world
movement. Wardrobe is not a four-frame walking animation.

## Numeric asset-support distinction

Threshold alpha≥32, bottom exclusive (same as earlier depth check);
bottom3 band only descriptive support, not semantic feet. All52 portrait
cells and8 default chefMotion41 cells locally measured.

- All48 painted garment poses (12 costumes×4) bottom187 in 192-cell;
  default actors four220-cell poses bottom [220,218,219,219].
  Thus actual lobby's loaded portrait pose1 y rule anchor yields zero
  alpha-bottom residual for every one of13 outfits (numeric source
  equivalence; actual prior world draw checked only default/helpers1–3).
- Default chefMotion41 row0/row1 four frames: bottoms [185,184,185,185]
  and [184,184,184,184] in192. Existing .96 anchor has max abs residual
  0.265625 logical px at75px sprite side. Not exact zero, not new frames.
- Bottom3 alpha span midpoint versus x=.5 differs up to3.516 logical px
  at75side over52 portrait cells. Alpha can include decorative edge;
  not proof of anatomical support or figure sliding.
- **Unrecovered/current gap:** nondefault gameplay chefMotion (stir,
  hurt, fallback etc.) bypasses lobby presenter, retaining old fixed
  .93 anchor. At actual workshop's84 logical side, each loaded garment
  pose's alpha-bottom is +3.6925 logical px below nominal rule foot;
  default portrait fallback ranges +5.1164 to +5.88. No per-pose
  support anchor for these world cases, no complete live 13×4 grounding
  validation, and static garment poses are not authored walk/stir atlases.
  Do not mark historical RB12 all-pose grounding as fully recovered.

## Reproduction

kitchen-next-20261203/depth/historical-grounding-audit.py
SHA d2d121768d2c9087cf4e03e3a0b91e6c3389005bfdbfc4d70b96218883a30631.
Run with --output a new JSON path in that same directory, using original
R50 assets and exact Stage4 recovery chain. --alpha-only avoids browser.
The local numeric evidence historical-grounding.json SHA
b8837bf1d3ef4169cdf2266d185b5bfbdf547de4b393e5122ca0741a1c212a96
contains draw coordinates and alpha statistics only. No requirement to
persist or transfer the detailed local inventory; this summary and original
auditor source suffice for reproducibility. Product left unchanged.
