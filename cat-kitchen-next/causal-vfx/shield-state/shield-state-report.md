# Stage8 C1 — committed room protection presentation

## Freeze and scope

Independent additive screen overlay only. Stage7 exact base screen
`4c11269643c2c7ba2cf5cefc762f72925160bed9f7f5a9c681f8c265cc5e2173`, rule
`7537a8f6e987cffa7710d91b419e00c2a67ee67d83ffef019a06b5672eff7de9`, entry
`167d0184ae4f6a294ee1b3a1ed7c3de0b789c425e65bf2f07766f5006907d519`.
V2 independently assembled **in memory**, exact resulting screen
`4994a42b9b9305cced03760562ad04a69fd303bdd57974b58b271834004d43e2`,
entry `9415f563e5b7c0c73544cbdb506d3b7b0696d5e8bb9a4bfc50016f00255ba0eb`;
rules unchanged. No original source, images, pixel reading, screenshots,
generated H5, remote upload or private artifact write. This is presentation,
not a balance change or a new illustration. No visual quality judgment.
Riot VFX principle applied to source/shape/state: protection must communicate
its actual gameplay state, not decorative continuous particles.

## Reproduced baseline failure

Real mobile Chromium touchscreen resumed legally generated advanced map0,
room3, 6 cats, t66/61 HP/90 door/87 grain, manually opened actual gate
drawer and tapped `护盾 12`. The authoritative room changed to shield5,
buffer10 and valve ready. Baseline workshop had only the short activation
pulse; after proper pause, save to title, reload and resume, the state was
still shield5 but the activation pulse was gone. No persistent shield text
in the actual rendered workshop or district. The ordinary scene also did
not expose true positive barrier/ready valve throughout. Existing door
drawer prompt is not persistent state. Committed mitigation receipt effects
are retained separately; no new effect claims a hit.

Actual rule source: `activateShield` sets 5+blanket level (whole-room
door **and** chef immune on contact, not just a door overlay); rule seconds
decrease the remaining count. Valve at actual ready flag plus level
reduces one hit and is consumed. Barrier absorbs finite damage, and ward
jam prevents regeneration, not absorption by remaining stored barrier.
A jam with empty reserve is not a protection effect. No external power
assumption is inferred: UI follows actual rule behavior. Dead, vacant,
terminal or travelling room cannot carry a stale visible combat marker.
Ward presence without actual remaining buffer does not imply protection.

## Design

One room-edge status plaque, only for meaningful committed values. Native
12-logical-pixel text and three different outlined silhouettes: shield
(pentagon), finite segmented buffer (slash plus explicit `停蓄` while
jammed), and ready valve (bowtie). No shader, glow, particle emission,
animated pulse, button or click target. Actual remaining seconds/amount,
not a wall-clock fade, so pause/reload preserves value. The original
impact ledger and absorption sprites are untouched. Current visual
priority is always preserved: candidates lie inside actual projected room
bounds and scene clip, with 2px separation from the already collected
body/facility/gate/name/status obstacles and placed combat labels. At
maximum three tokens: four row arrangements times at most 12 candidate
positions, up to 48 bounded rect checks against a linear existing
obstacle list per protected room. Cost not benchmarked; no FPS claim.

If no full room-edge location exists in district fit, V2 attempts the
unused span within the existing name/status plate at 12px, using actual
font measurement. Original name, gate/chef HP and cat count remain
unmodified; only intact new words fitting with margin are added, and
other obstacles/labels remain priority. At two actual full-map six-cat
samples, just the critical `盾5秒`/`盾6秒` fit; passive buffer/valve did not.
The player can return to own kitchen (all actual focused samples show the
complete eligible state). This is a measured limitation, not a hidden
state claim. V1 room-only marker and its fit omission are preserved
separately as earlier experiment.

## Actual evidence

Model setup is deliberately **not** a claim of human play or a full UI
round. `shield-fixtures.js` runs original rules through R.create,
R.trailCalibrate, R.seat, R.action, R.guardian and R.build legally.
No forced food, HP, visitor creation, victory or altered pressure.
Map0 six current t66; map18 six legacy t67. For 12 cats, prior independent
legal fixed policy reaches map0 room3 t110 with HP27, food197, shield1;
`shield-twelve.js` lawfully sells own pouch and bench and buys aegis and
valve in their places, at same snapshot tick. The six-cat tests then open
manual shield via the trusted actual touch target; 12-cat tests resume
actual prior shield1. Previous rule generation without freeze marker
provided the legacy snapshots, not a manually removed marker.

Real Chromium original native entry with 320x568 and 390x844, DPR2:
title continue, actual gate and manual shield where needed, pause for
1100ms, save and return to title, actual reload retaining byte-exact
saved room, continue, district/focus, full overview, own-room return,
lawful expiry and eventual loss. Captured actual existing Canvas
drawImage source rectangle hashes, painted text, label rectangles, actual
hit-target table, full rule state SHA and mitigation receipts. Numeric
rectangle overlap is conservative, not effective pixel/alpha overlap,
not screenshot or eye inspection.

| viewport / legal pressure | generation | samples | full state & targets match | existing art hash match | receipt entries equal | shield/protection markers |
|---|---|---:|---:|---:|---:|---|
|320 six map0|current freeze marker1|17|17/17|17/17|26|13 full, existing name fallback 1|
|320 twelve map0|legacy no marker|9|9/9|8/9|9|8 full|
|390 twelve map0|current marker1|9|9/9|9/9|9|8 full|
|390 six map18|legacy no marker|17|17/17|13/17|37|14 full, existing name fallback 1|

All four pass, 52/52 full rule state and target hashes exact, all four
saved bytes hashes equal, all 81 raw mitigation receipts exact, 47/52
existing body/art hashes equal. The other five samples had different
actual frame subphase (120 vs 136ms), so not same-phase equality
evidence. No claim of broad visual parity or per-frame performance. 43/45
eligible protected-room samples use full plaque; both remaining use safe
inline current shield duration. Zero conservative intersections of new
markers with actual existing body/gate/facility draw rectangles or
combat label rectangles in these samples. At 320 fit, fallback
`盾5秒` rect[280.8947,332.1579,31,15]; at 390 fit, `盾6秒`
rect[305.1053,212.2227,31,15]. No added touch area. Actual pause and reload
freeze state; no fake duration created. Six map0 t66 shield5, t71 shield0
but barrier12/valve ready remains, t72 barrier0/valve consumed, lost t74.
Six map18 lost t75. Twelve both widths t110 shield1, t111 shield0/barrier1,
t112 lost (actual valve/2-point barrier mitigation recorded). All true
losses preserved. No marker after loss or depleted protection.

No natural jam was observed in these four runs. Additional fixed lawful
t80 ward purchase model replay on map0 and map18 ran to t116 and had
39 and 33 observed eligible pressure events, neither produced actual jam.
No more searches or manufactured jam. Positive-jam existing-buffer,
zero-buffer jam/valve, expired jam, no level, dead/vacant/terminal and
bounded geometry tested by 17 explicit presentation unit assertions
using declared synthetic state. This is **unit semantic** evidence,
not real jam footage. Actual jam-native QA remains open. Also no new
drawn frames/art, no actual device/WeChat or live player tests.

## Reproducibility

Run `node shield-state.test.js`; source adapter accepts fixed original
anchor. `shield-browser.py --variant baseline --log fresh-before.jsonl`
and `--variant candidate --log fresh-after.jsonl` use exact Stage7
composer and native browser; local directory only; existing logs are
never overwritten. Prior baseline observer test syntax error log
`shield-baseline.jsonl` retained, corrected `shield-baseline-v2.jsonl`
is valid. `shield-candidate-first.jsonl` is V1 first 320 case.
V2 final `shield-candidate-v2.jsonl`. Observational tool clocks are not
performance measurements. No screenshot/media output permitted.
