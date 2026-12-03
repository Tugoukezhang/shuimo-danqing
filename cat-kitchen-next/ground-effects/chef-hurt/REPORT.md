# Stage7 A3 chef hurt direction — exact current receipts

Independent new text adapter, fixed Stage6. No rule, collision, HP, actor root, timing, pose, size, camera or source art changes. No screenshots/asset writes. A3 explicitly wires face to existing chefMotion; actual static mirror is **separate A1** and requires A1 integration.

## Proven defect and meaning
Actual committed KitchenBattleReceiptV1.contactResultMeta detail has nominalTarget/actualTarget, appliedDamage, room/t and worldPoint sampled at actual contact. Original cookingPose already shows true chef hit240–660ms and terminal health presentation, but district/local/neighbor chefMotion calls omitted face (default native +1; original static painter ignored face). Right kitchen real sources at x310 or x215, world chef x325/y218, thus source is left; original hurt frames still unmirrored.

New KitchenChefHurtV1 records only accepted receipt with actualTarget=nominalTarget=chef and finite positive appliedDamage, actual worldPoint and actual chef target. Render face points toward real attacker (opposite incoming x vector), no invented recoil/displacement. A meaningful horizontal basis needs |dx|≥1 world unit and |dx|≥.25|dy|; invalid/coincident/near-vertical has no claimed face. Multiple same-room/tick meaningful opposing signs yield conflict and retain original known face. WeakMap per actual session, exact beat, no saved state or event replay. cookingFace7 gates to existing useLiveImpact, actual hit group and 240≤clock<660; outside returns original default1. Terminal tail uses same existing group/window. Actual receipt count/order/data untouched; no synthetic event.

## Actual before/after native H5 proof
320×568 and390×844 DPR2. Controlled legal saved density fixtures from genuine Rules.create/seat and 30 real rule beats; clone actual spawned orange into 6/12 controlled stationary arrivals (not natural simultaneous encounter), genuine aegis build where used, actual timed shield action. Native title Continue→workshop, actual R.second commits. Terminal fixture has actual previous beat reducing chef65→11, next true committed hits9 and2 cause loss. No forced result or manual HP assignment. Exact whole state and actual post-commit receipts equal independent real rule model for every case.

| Case | Actual result | Actual face/paint old | A3+A1 actual face/paint |
|---|---|---|---|
| 320 room1 six inside hits | chef65→11 | four hurt samples +1, unmirrored | four −1, mirrored |
| 390 room1 mixed12 (six chef, six door) | chef65→11 | four +1, unmirrored | four −1, mirrored |
| 320 room0 right-source control | chef65→11 | original native face expected | four +1, unmirrored |
| 390 room1 timed full shield6 | chef65 unchanged | no real hurt | no hurt, no directional claim |
| 390 room1 terminal6 | chef11→0, actual loss, two receipts | five +1, unmirrored | five −1, mirrored |

3/3 original negative proof scenarios and 5/5 independently combined A3+A1 candidate pass, zero page errors; candidate32 total actual receipts, all full rule states exact. For live/terminal paired cases actual receipts identical before/after and chef pose, x, foot, size=84, selected outfit and source cell [440,0,220,220] equal. Example320 room1 projected chef root (295.71,444.26137931), actual old draw X endpoints253.71→337.71, new337.71→253.71 (same horizontal center; mirror). 390 analogous root y563.17515066, same X center; static Y support correction is independently A1, not A3. Existing hurt-window actual clock samples remain 240–660; no claim of identical frame wall-clock phase. Terminal observed actual status=lost, page ending and true hurt direction in preserved tail; result-click750ms gate is unchanged source and independently verified earlier terminal report, not separately retested in this narrow proof.

Actual author-facing anatomy/eye direction not established; this is existing renderer mirror convention toward real committed source. No new art or hand-drawn hurt animation. Unit covers invalid/vertical, conflicting source signs, session/tick freshness, shield/zero/door rejection, fatal receipt. District/neighbor call sites wired exact but native proof focused workshop/terminal, not separate district route. No real WeChat/phone or performance claim.

## Exact locks
Base Stage6 screen1518d9c41f9eac01e6410f8005646763339bb8b3855efa4bd4eb5b903c5b9fea; rules7537a8f6e987cffa7710d91b419e00c2a67ee67d83ffef019a06b5672eff7de9; entrybe7598500358c230dc8313f8b62c15c7e8abe70ce87926c661ce871c7442b9b8.
A3 alone screenfec2694d0e69ba3ecdf86feed8ae4e89eb4139954c5bde587591a49c49f51b19, entryeb38fcdaab363a69a659e5d5096799a29823f4006eed6bb7421c207b3136691e.
A3+A1 independently merged test screen61853f67ba43a9c571574fd3e4df0f5f4d5e8967896aca359ee7423a0d5d67e2, entry06d6dc1d67ce3c35a9285298a48babacfba25152989d5482e1a13703e06d5c1b, rules unchanged. Prefix order tested A3 then A1; the independently verified production composer may order A1 then A3, yielding different hashes; do not count as final production lock.
- chef-hurt.js 706a2daeb4a360e3d917dee4a230fa4cf5c5c4f77029a88b33d22a22effb3c6a
- r50-chef-hurt.py ba48401a49a90dc3e6bb1b0439f03cba6d09fd889b53abd720e55a165d11430e
- chef-hurt.test.js f6b03f7ee5a3ea6123fb572eaf8630b052dad5dfa7406a77a6e3fa299b6e61ea
- chef-hurt-fixtures.js a9f163a5c5dee50e4a2acada6d981f179595f809f79e4f47aa6a7a37f65f3508
- chef-hurt-probe.py 0eed4e41affa088820922d8f1e460080ff9260bf5d9cfbb3c078d491d07e0012
- baseline-live.jsonl 7366ee0d030dc7b85d7fc568cc4d5eee8bcdb30cbb06cc48f29ee2fcbe886ba4
- baseline-terminal.jsonl 030980cc0a6f5942131af64d80cc94f46c80764980013d5e811291f5b5422fc9
- candidate-combined.jsonl c95528373e305b4119e55f1d3f39204a306e892dd6213b319fce87c49b132f79
- A1 dependency source chef-feet.js 9825e4e14169af5e121785befb9fb1232ef7fec5f04ebb5f040eddd95f4cab4a; chef-feet-adapter.py e1c298e4a0132c2b12ab6b3fd1c92144974a09aa1801da4ad6c79a0ef330e9fa.

Manifest A3: kind screen/name chef-hurt/source chef-hurt/chef-hurt.js/adapter chef-hurt/r50-chef-hurt.py/function adapt_screen/prefix source.

Replay unit: node kitchen-next-20261203/ground-effects-stage7/chef-hurt/chef-hurt.test.js.
Replay combined: python kitchen-next-20261203/ground-effects-stage7/chef-hurt/chef-hurt-probe.py --candidate --art kitchen-next-20261203/ground-effects-stage7/chef-feet --log kitchen-next-20261203/ground-effects-stage7/chef-hurt/replay.jsonl. Use --only live/terminal/controls if needed. Exact Stage6 and A1/A3 hashed in-memory composition, no media output or upload.
