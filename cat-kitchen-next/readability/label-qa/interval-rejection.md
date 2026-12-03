# Independent QA decision on P1-D interval experiment

Stage8 baseline reproduced and locked (see baseline-report.md).
UI lead alone implemented new interval approach; independent QA did not
alter its source or replay rejected Stage6 carry. UI lead reported V1
actual native 320 six pilot: relative max108→88, ≥12 jumps11→9;
106/106 same states, but onset43.9ms compared ordinary max9.5ms,
already above 30Hz frame budget before remaining paint. Parent allowed
one semantics-preserving efficiency revision. UI lead reported V2
exact same 106 layouts/schedule and visual measures; isolated graph
median6.009→1.704ms but actual total planning onset63.9ms, still worse.
Parent rejected on CPU adoption gate, no third development loop.
Independent six-case candidate matrix **not run** because pre-gated
candidate is not admissible. Baseline 964 actual frames and strict
comparator remain available; this is not a claim all visual gate cases
passed. Rejected source hashes from local read:
- V1 label-interval-v1.js 56196095563769ace0d9eb8e60d1366471394a33ef126187428b5e35f52f4abe
- V2 label-interval.js 567d7da642fcd7f1f46ccb03c3be4b20c159eb013c3c647537bbb7f8ef97427c
- V2 bridge f5583f492f04bab7542100e2727d0918b73f70be951370ec0f9b914009f4ee41
- V1 actual pilot a53cd7f43291ae0dce988c72171207a4d52b0df3dbdfe670e7e3fc21eaae6746
- V2 actual pilot ae35abbd0ef52fc8468b53ba28a38f0857b76679f105020c279e424b40f86294

Independent test has no FPS claim. The two onset metrics above were
reported by the UI lead's own diagnostics; their original raw evidence
is separate. No rejected code written into production/manifest by this
agent, no new artwork, screenshot or remote upload. Label motion
remains a real open quality issue. Stage9 final reflow may still alter
projection/clip and must be checked separately rather than assume
unchanged label geometry merely because algorithm is unchanged.
