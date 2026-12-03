# Stage7 P0-A1: grounded original chef portraits

Independent new text module; original art, rule feet, positions, sizes,
target/collision/depth rules, animation cadence and recovered lobby painter
are unchanged. No art or media created, exported, resized, written or uploaded.
No screenshots/eye-art/phone/performance claims.

## Exact source and contract

Fixed Stage6 fbe67f5 screen
1518d9c41f9eac01e6410f8005646763339bb8b3855efa4bd4eb5b903c5b9fea,
entry be7598500358c230dc8313f8b62c15c7e8abe70ce87926c661ce871c7442b9b8.
Rules remain 7537a8f6e987cffa7710d91b419e00c2a67ee67d83ffef019a06b5672eff7de9.
Native and H5 host unchanged.
Independent candidate screen
2784db8960489ae879a67b4a221ba02670e12d1ee5cda005eefc1e31c5fb47bc,
entry 3091d3b7fd95dc4767504dff3264b075e5f280106601d7db2342dd4997b3e035.

chef-feet.js SHA
9825e4e14169af5e121785befb9fb1232ef7fec5f04ebb5f040eddd95f4cab4a;
chef-feet-adapter.py SHA
e1c298e4a0132c2b12ab6b3fd1c92144974a09aa1801da4ad6c79a0ef330e9fa.
Adapter adapt_screen strictly checks exact Stage6 source and a single
static chefMotion fallback anchor, returns module prefix + patched source.

Original chefArt priority and atlas cropping remain. With the actual loaded
and recognized original assets, 48 outfit poses have alpha>=32 exclusive
bottom187 in192, while original actors four poses have bottoms
220,218,219,219 in220. Anchor uses exactly those fractions, x center remains
unchanged, no size or source rectangle alteration. If the selected asset has
unknown dimensions or is absent, use actual chefArt fallback precedence;
recognized actors use their true pose fraction, unknown/JPEG icon/invalid
pose keeps old .93. No assumption of anatomical sole: numerical alpha
support only.

KitchenChefFeet.paint reflects static art only if caller supplies face=-1,
preserves default facing 1, transforms about the same world foot, restores
context even on exception. Independent A2/A3 caller modules supply actual
direction. Portrait art orientation is a renderer convention, not a
hand-drawn eye/contact-direction assessment. Existing lobbyPresenter pose1
calibration and loaded default motion .96 are not modified. UI chefArt
cards/result portraits stay untouched.

## Real two-width world geometry

Actual Stage6 H5 opened only in memory in Chromium, DPR2 320×568,390×844.
Exact Rules create/seats valid fixed map0 and progresses untreated to one
tick before actual chef hit. Selected outfit is supported wardrobe
preference. All subsequent game actions real native touch and natural
controlled frame clock. Same actual room atlas source halves' destination
union reconstructs x/y projection; rule chef foot from actual mapLayout.
Actual chef Canvas drawImage crop/rect measured and original source alpha
numeric bottom compared to actual foot. Source alpha is not the
anti-aliased composited gameplay pixels.

| Real test per width | Before alpha bottom relative to rule foot (logical px) | Candidate |
|---|---:|---:|
| Outfit12 cook pose0, t42 HP65, actual door0 | +3.6925 | 0 |
| Outfit12 accepted橘猫厨师hit t43 HP55, pose2 | +3.6925 | 0 |
| Default cook pose0, controlled motion atlas not ready, actors loaded | +5.8800 | 0 |
| Default accepted actual chef hit pose2, same controlled readiness | +5.49818 | 0 |
| Outfit5 actual熄火猫 t35, emberUntil37, gate54 HP65, pose1 | +3.6925 | 0 |

All these are genuine world draw paths; in the default case only an
in-memory test reference temporarily makes the motion atlas unavailable,
restored immediately after testing; no media change, explicit readiness
fixture, not claim of ordinary all-loaded default cook. Actual cook source
rect remains square84 logical units. Before-and-after foot CSS for 320
(50.021,402.094), 390 (60.754,622.883); 10/10 paired samples identical full
save SHA and actual projection x/y/z/zy, same source crop, exact x/side.
Only y shift:
320 outfit −3.27709 CSS (default−5.21850/−4.87964);
390 outfit −4.00021 CSS (default−6.37000/−5.95636).
Maximum candidate world alpha support residual 2.10e−13 logical px
(floating arithmetic). Rule HP/contact/food unchanged. Six cases each
baseline/candidate across widths, all pass; zero pageerrors.

## Complete geometry matrix, distinct from native play

Actual Canvas test harness extracts exact production chefArt, icon,
motionSheetReady and chefMotion functions. Controlled fixed nominal foot,
loaded original images, static idle mode, 84 logical size; all13 outfits,
4 poses, ±1 facing at each real viewport, 104 draws per width per version.
This is exact renderer numeric geometry, not native UI navigation or
genuine world actions for all52. Before static negative face ignored;
candidate each width 52 explicitly mirrored and52 unreflected, actual
source cells/x/size preserved; alpha bottom max5.88→0. Pose3 is only
currently real UI celebration, no claim of world pose3, no new walk/stir
atlas. Independent mock geometry unit 312 cases (13×4×2 faces×3 sizes)
plus missing/partial/invalid atlas and exception restoration pass.

## Reproducible evidence and scope

chef-feet-actual.py SHA
cf0ecbd220d0f02d2497e015142975edb7c749a667bdd8616b7a19158f4c4f92.
Run with new --output .jsonl in this directory; --after for candidate,
optionally --width 320 or390. Builds exact source only in memory.
Local baseline.jsonl SHA
c2650f0bd3c5d489abb939abb4fa78e33e186041c4c8b643dff8edf0f82f7c7c;
candidate.jsonl SHA
4103981be9ca60ba296c78ddd0cf389a34054d2aa510fd3a1315cc4149ab8ab9.
chef-feet-compare.py compares both local numeric logs directly, asserts
10 paired world samples,208 paired controlled draws, actual same state/foot,
unchanged crop/size/x and valid reflection. Logs remain local; source and
brief report sufficient to reproduce. No raw alpha inventory, image/media
output or transfer. Final combined A2/A3 actual directional/lifecycle tests
remain independent; no new visual acceptance or release claim.
