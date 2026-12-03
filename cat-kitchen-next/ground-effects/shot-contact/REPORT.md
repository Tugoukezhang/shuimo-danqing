# Stage7 B2 — committed shot source / visible contact

## Scope and exact source lock

Fixed Stage6 checkpoint `fbe67f57c5aa903d36491851a365dde1cd46b06a`: screen `1518d9c41f9eac01e6410f8005646763339bb8b3855efa4bd4eb5b903c5b9fea`, rules `7537a8f6e987cffa7710d91b419e00c2a67ee67d83ffef019a06b5672eff7de9`, entry `be7598500358c230dc8313f8b62c15c7e8abe70ce87926c661ce871c7442b9b8`, host `4fce83a029913d0f824338d9fc5f769b606e49121b5670a50560d56d1aea41b2`, native `ed54f25576af07ec35a46275db41c72c14101bba7efe4b987411aaa5c14e7fa9` (actual in-memory source assembly verifies all hashes). No gameplay rules, damage, allocation, timing, state schema, settlement, rewards, media or original files modified. This is an independent presentation-only candidate, not the integrated Stage7 lock. No images/pixels/screenshot output or full HTML disk writes.

## Actual baseline reproduction

`shot-fixtures.js` creates exact Stage6 rule fixtures from genuine `create`, calibrated lobby/seat, 31 logical beats, finance, legal purchase history (spray, ice, power, spray, spray), and naturally spawned cats. Wounded orange derives from real classic ice hits (at t44 HP4, door30), never assigned HP. Arrange controlled copies of these templates (including one approaching actor) at t31 into ordinary six/twelve occupancy; not claimed naturally simultaneous or a human playtest. No state injections after browser entry. Independent actual `Rules.second` at t32 produces exact receipt/post-state;

|density|real allocation|receipt result|
|---:|---|---|
|6 and 12|actor0 orange, spray slot0|HP4→-1 raw, committed damage4, shotKilled true|
|6 and 12|actor1 steam, spray slot3|fog miss, committed damage0, HP28|
|6 and 12|actor2 orange, spray slot4|committed damage5, HP28→23|
|6|actor3 pot-lid, ice slot1|damage2, HP28→26, no freeze (actual immunity)|
|12|actor3 orange, ice slot1|damage2, HP28→26, true freeze|

`shot-browser.py` reads original H5 in memory, genuine touch Continue to workshop, actual tick callbacks, then samples actual main-canvas transformation matrices in twelve clock windows (~80…825ms). 320×568/390×844 ×6/12 =4/4 actual baseline reproduced, all four trusted pointerup-touch, zero page errors, exact post-state match to independent rule model, no post-entry injection.

Old `drawFlights` computed endpoint from untransformed `stagedFoot48` and size; `body` actually shifts via lean/bounce and scales/mirrors. Old `start` assumes unrotated muzzle while actual `gunArt` rotates. An old miss point often lies **inside the actual target sprite geometric draw rectangle** (not alpha evidence). At nonterminal committed kill, rule removes actor immediately, so the original arrival effects may have no visible body. Actual measured max errors (logical pixel coordinates; reference is the same semantic anchor through observed canvas transform):

|view|density|old body contact error|max old gun emitter error|miss inside target rectangle|nonterminal killed impact with no drawn body|
|---|---:|---:|---:|---:|---:|
|320×568|6|3.877482|1.901754|12|5|
|320×568|12|3.145864|1.815314|12|5|
|390×844|6|3.877480|2.310695|12|5|
|390×844|12|3.145867|2.205675|12|5|

## Candidate and limits

`shot-contact.js` stores only frame-local per-identity geometry of the actual painted body and per-key/type of actual painted device; clears each rendered frame. Uses existing renderer semantic anchor (.38 body size above foot) transformed by real lean/bounce/scale and existing .19/.16 emitter anchor transformed by actual device native mirror and angle. Not anatomically labelled paw/body location or claimed alpha-pixel contact (existing art unread/unchanged). A miss endpoint is placed outside **its own target's** full rendered rectangle, not a promise that no other overlapping sprite intersects it.

`genShot` keeps exact old timing, source and order; stores original source slot world point/item and event identity. The existing post-commit `genShot.shotResultMeta` binds only same actor + event identity + room and validates that the slot is in `actualFireSlots` when allocation exists. Render requires associated receipt, and ice/miss state comes from committed receipt; passive-only pre-projectile death does not create extra body-impact FX. Legacy `actualFireSlots:null` preserves old representative first-type firing and marks source allocation unknown, never pretends all slots are known. If original device is not currently drawn, existing projected captured-slot fallback is only a semantic estimate; if original actor is not currently drawn, use actual staged world target snapshot. No claim of physically drawn nozzle/body equality when that draw is absent. No additional generic pulse: classic `page==='live'` uses existing separate legacy HUD projectile/pulse and never calls `drawFlights`; workshop/district uses the recorded flights. New code does not append legacy pulses.

Preserves Stage2 terminal-tail actual-receipt selection, terminal actor receipt and result delay; terminal ghost body captures the same semantic transform when present. **Unresolved intentionally:** ordinary nonterminal committed-kill actor is pruned immediately in rules and is not painted by original scene logic, so 20 impact samples remain no-body. Do not paint a fake alive enemy or make a duplicate terminal/ordinary impact. Candidate trusts captured event staging position for that effect only. No arbitrary anatomical paw source/destination, no new art, no claim of exact source alpha/muzzle pixel. Stage7 B1 owns active presentation timing; this B2 independent variant leaves `const elapsed=phase-f.at,t=...`, recoil `at:phase+delay`, and the unique `ice:type==='ice',at:phase+delay,duration` anchor intact (appends fields after `duration`). Merge B2 as ordinary Stage6 screen adapter, then B1 as exact expectedSHA link. No conflicting timestamp replacement or silent rebase.

Independent candidate screen `ba49e09051b4e6f1b0b0fa848b407515a105758cfd63282d8cec290fde7195f4`, entry `8503e9b6690b40ffe597b911a205e8146ad0c4319650f51151b2b7273a88ba0a` (other three component bytes unchanged).

Actual candidate after4/4 (same fixture states, exact actual receipt and post-state equality):

|view|density|max body contact error|max actual emitter error|miss inside|killed no body (retained negative)|
|---|---:|---:|---:|---:|---:|
|320×568|6|0.00002018|0.00001462|0|5|
|320×568|12|0.00001739|0.00001436|0|5|
|390×844|6|0.00003053|0.00001584|0|5|
|390×844|12|0.00002895|0.00001571|0|5|

96 live hit samples across four after cases; all fire slots exactly validate, every recorded flight's miss and freeze flags equal the actual receipt, no extra source claimed. 1e-4 logical pixel tolerance for observed Canvas DOMMatrix float rounding; this is semantic transform equality, not pixel accuracy or real device perception. State exact SHA for six `9f4e00ab3cca33048b533211a3dd24314cd7a935b3fa78fb58d2cada4a5e50c3`, twelve `981cb57fef698c28b6f001ecb7a3c413c6afb5dbecc7546d69f49d2348c0032b` in every width and candidate/baseline. All four true trusted touches and zero page errors. No real FPS or human-play claim.

Older classic marker-absent `legacy-fixture.js` created by original R50 legal APIs (not an independently retrieved old player's file), arrangement of six lawful actor templates. 390 candidate actual1/1, trusted Continue, 5 post-commit receipts all `actualFireSlots:null`, 10 representative actor/type flights retained; actual old marker remains absent and exact state match SHA `dfde69c36f20fffd4ea00ab0cde61b345cf847f4006aaab721db3963efe70634`, zero page errors, live body error max0.00003101, emitter0.00001572, no miss inside target rect. Unit `shot-contact.test.js`: 20 gun affine, 16 body/miss mirror combinations, frame-local reset, receipt identity/room/slot, unknown legacy and passive-only suppression pass. This tests rendering contract with pure model and real touch, no further claim all old records or physical phone tested.

## Deliverables / SHA256

- `shot-contact.js`: `39f92dbc6a6dba1fbad62fba8e553e3241c5cd68d48d3957fc68fa6888b9bca9`
- `shot-contact-bridge.py` (`adapt_screen`, prefix source): `72ada90598cdf66a92bf2572bccc5f2b63a1d4ad0f05de45031865693e4cab38`
- `shot-contact.test.js`: `fe6179f282ad8d87a10f29b4c3b08a6fd0d72293d9011c07e6a32fe76a518103`
- `shot-browser.py`: `cff586c427a5dc239d760fc7c262da8880eaa826fb7ae745505e549eaa723bfe`
- `shot-before.jsonl`: `7c12bff33296c2ae51e360d57d7cdcb7a20158b03c9ba24b78fd47f0489af5e5`
- `shot-after.jsonl`: `daf021a569718922343b95179c55e9505f25f6ed78c5aba1c093e11adfc9924b`
- `shot-fixtures.js`: `785621b579c90b8642fe8c43eecd36899b8dc04696bf943cad8d3785a70d94fe`
- `fixtures-v1.json`: `ca9ce08422ff0d64e98db48b9938f71f30c71c72576795cfb327f04f374e85fc`
- `legacy-fixture.js`: `ed3d772bc774876eb26a9c2dcc2659d412468c01774455f10f64962285465ce5`
- `legacy-fixture.json`: `fb744a7a81c544e6b1faf7a0f06e3d88f9d903d06e68432ccc8fca5c95c63240`
- `legacy-shot-browser.py`: `db515413e76e424f8bf1d5e127f43c957d99d82914c5e7ac0de16c0064efc894`
- `shot-legacy-390.jsonl`: `bea5218551ca297f2bbccbdcebf8edad2d36cc935c80093a653d739d3b87ca91`

From workspace root run Node model/unit scripts; Python scripts need `--log` new file in this directory (append `--candidate` for independent overlay). Pure textual evidence. Combined Stage7 time/pause/terminal progression and representative source contact should be tested against eventual exact final lock. No WeChat compile, Android/iPhone hardware or player trial undertaken here.
