# Stage5 frame-memo experiment — pre-registered elimination gate
**Verdict: do not adopt candidate; do not expand workloads. Production remains the Stage4 lock.** Exact geometry parity passed independently, but the repeatable live performance gain did not exceed observed same-byte A/A drift on either required width. No claim of 30Hz or real-device readiness.

## Source and scope
A fixed Stage4 entry 8b90c281626eb13c356b8fe900c8aec272e1e6a45588e47420518321fcd1f639; B remote99575f1 screen b494abaf8099c6a92411f569dcb1f54198b9c36f1ea62eb03e089a1850a9917f, entry94cc596891253c643732d9892763b111eac5a078adcb5797ac93a68e1856a53d. B module2c42f1b670373bb9fa2a560b0a5c52561ac0979610aaced24d3d4144afb6f95d, adapter546db08735bc69e070abfff0e22af90dfd6d5c24310150edf91ea708ee615cfc. Same exact rules, assets, model fixture, stage4 high DPR2. Candidate frame geometry memo only; no product adoption. Parent independent strict full Canvas command/body/label/state/target parity passed fixed phases (do not confuse with live timing).
- Initial ABA source attach failed because B's memo try/finally changed original g.restore();env.frame(draw) anchor, before Chromium or log creation. A/B/A-only runner exact wrapper f66ad2383de1b6d05ebb6070244aab8736c5f21cac88710193786315242c0898 changes no product source or core probe. A instrumented byte hashes exactly equal AA rev2, B finish observer placed in same main pre-restore position, callback wall includes B memo finally cleanup. B instrumented entry35fae58d75cc7cf525b8d1910aaada82dc52e5e002422966ae7ed8b3ce0b650f, screen860ba1416754f4e87d28b2951d38c96295b6e1a12a94b39670b9f04aeee9b853. Root approved equivalent probe placement. No other instrumentation/time-window adjustment.
- Fixed 320×568,390×844, CDP4x, lawful twelve-cat fixture t111 advanced map0 room3 seed123456. 3 triplets each, 18 sequential fresh Chromium actual LIVE samples in pre-registered workload order. Each B compared to adjacent two A mean. All18 pass, initial actual state hash exact, assets naturalWidth observed ready before measurement, high DPR2 both ends, local12 throughout. Warm actual942.7–1386.7ms; elapsed window3032.7–3360.1ms; 13–32 callbacks/run. Actual rule tick spans differ (documented below), not identical rendered pixels. Probe records real phase/source pose and current FX; not display frame. All18 intervalCount＝count>33.3＝count>50. No reduction in severe long-frame fraction.
- A/A noise bands are max absolute observed same-byte pair difference (3 pairs/config), not confidence intervals or significance. A/A baseline report separate. Gate requires 2/3 direction and median B vs meanA improvement larger than max noise on BOTH target sizes. No post-hoc outliers omitted.

## Primary p95 (ms)
|Width|Rep|A-before|B|A-after|B−meanA|A bracket abs Δ|
|---:|---:|---:|---:|---:|---:|---:|
|320|1|159.185|208.300|259.950|−1.2675|100.765|
|320|2|141.650|154.945|528.300|−180.030|386.650|
|320|3|181.630|161.620|163.260|−10.825|18.370|
|390|1|243.360|221.700|200.830|−0.395|42.530|
|390|2|220.030|233.310|250.925|−2.1675|30.895|
|390|3|243.280|200.830|361.625|−101.6225|118.345|

320 all3 lower than bracket average but median −10.825ms <57.375ms observed AA drift. 390 all3 lower but median −2.1675ms <69.115ms observed AA drift. Both fail magnitude gate. Extreme A drift 386.65 (320 rep2) and118.345 (390 rep3) exceeds own A/A noise band and inflates apparent isolated B gain. Keep actual negative outliers; do not compare B only against slow A-after or infer causality. 
All actual 4x intervals >50ms, so no 30Hz tail result.

## Other raw tails and input, per triplet
|Width/rep|Raw p99 A/B/A (ms)|Raw longest A/B/A (ms)|Raw >33.3 and >50 counts A/B/A|Cold pointer→correct callback A/B/A (ms)|Warm pause A/B/A (ms)|
|---|---|---|---|---|---|
|320/1|178.56 / 241.57 / 305.52|183.4 / 249.9 / 316.5|30/26/23|145.8 / 164.0 / 179.7|72.8 / 77.7 / 66.3|
|320/2|161.66 / 178.79 / 572.30|166.7 / 183.3 / 583.3|31/28/12|138.8 / 140.6 / 116.3|70.3 / 55.3 / 117|
|320/3|209.35 / 253.03 / 204.68|216.7 / 283.4 / 216.7|23/27/25|190.2 / 183.5 / 186.7|106.5 / 50.9 / 71.7|
|390/1|328.67 / 257.70 / 213.45|350.0 / 266.7 / 216.6|17/19/20|129.9 / 237.8 / 147.3|50.9 / 76.2 / 62.5|
|390/2|244.01 / 233.38 / 263.47|250.0 / 233.4 / 266.6|19/19/20|134.0 / 150.8 / 139.5|65.9 / 57.3 / 71.7|
|390/3|328.66 / 213.45 / 379.04|350.0 / 216.6 / 383.4|17/20/14|170.3 / 148.3 / 160.5|69.6 / 96.5 / 65.0|

|Metric|320 B−meanA each (median)|AA max|390 B−meanA each (median)|AA max|
|---|---|---:|---|---:|
|RAF interval median|−8.3, −66.6, −16.7 (−16.7)|33.3|+.1, 0, −24.975 (0)|16.65|
|p99|−.465, −188.189, +46.018 (−.465)|76.676|−13.359, −20.354, −140.404 (−20.354)|160.543|
|Longest|−.05, −191.7, +66.7 (−.05)|100|−16.6, −24.9, −150.1 (−24.9)|183.4|
|Callback wall p95|−27.915, −86.55, −22.575 (−27.915)|55.54|+9.475, −1.03, −14.333 (−1.03)|54.06|
|>33.3/>50 fraction|0,0,0 (unchanged100%)|0.069/0.103|0,0,0 (unchanged100%)|0/0|
|Cold correct native touch response|+1.25, +13.05, −4.95 (+1.25)|101.3|+99.2, +14.05, −17.1 (+14.05)|70.3|
|Warm pause native response|+8.15, −38.35, −38.2 (−38.2)|20.8|+19.5, −11.5, +29.2 (+19.5)|21.2|
|Cold first title callback-end|−1313.25, −1416.65, −1186.3 (−1313.25)|981.1|+627.9, +173.65, +2101.5 (+627.9)|132.3|

320 warm pause and cold title show local improvements exceeding observed drift; **390 cold title actual opening consistently slower** with median +627.9 >132.3 drift. Do not infer source-only causality from 3 pairs. Critical p99/max/long fraction and correct pointer proxy do not show consistent beyond-noise regression on either size; neither width meets primary p95 improvement. 390 cold-title negative is additional reason not to ship. Input proxy records actual trusted native pointerup to correct callback completion, not user reaction, paint display, or input-to-photon. No LoAF measured.

## Secondary matching ticks (not the primary, never cherry-picked)
All common FULL logical ticks inside each actual elapsed sample; do not stitch intervals over excluded ticks and never substitute for primary. Raw p95 A/B/A:
- 320 r1 common113:154.24/181.63/144.19; r2 common113:100/110.06/259.85; r3 common113:173.28/116.7/144.95.
- 390 r1 common113:162.53/162.55/203.28; r2 common113–114:204.13/174.17/157.51; r3 common112–113:200/208.3/368.33.
Actual per-run rule spans, hashes, latency/pose/FX/geometry, warm overshoot and host snapshots retained in local summary/log. Variable tick progress at capped real-time4x is exactly why same-start legal history is not a guarantee of identical live display work. Fixed-phase parity evidence is separate.

## Evidence
AA-BASELINE.md SHA1deb2b9df5fac17b97a487a33b535d7ddc265292e5578bfa173219852c95f260.
Raw ABA log aba-memo.jsonl SHA81245582112fdee5fd1e7af947fd97b8d688b56d9cfc38506e3496f72bb045f7; numeric summary aba-memo-summary.json SHA f1c199c336e27bf53fea1dc715362919a57d6cca24405ccc3535bcf557395977. ABA wrapper SHA f66ad2383de1b6d05ebb6070244aab8736c5f21cac88710193786315242c0898. Logs remain local, no raw upload. Separate trace diagnostic/AA complete and no frozen timing matrix requested (fixed-phase parity is not live performance). No further workload expansion or tuning, no product or media write. Formal WeChat compile, signed Android/iPhone real-device performance and human playtests still unverified.
