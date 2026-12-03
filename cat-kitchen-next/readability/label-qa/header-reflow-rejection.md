# Stage9 defense full header/rail reflow — rejection on actual geometry

Candidate screen a386a76406071dace4148a54f54da515e8afed11079eea6afba814f4cd1704c8,
entry ad5e9e2bc2effbb290c9cb73680a7c71b256adc379916ed8b56b54004337cfe4.
Built only in memory from exact Stage8 plus current local candidate manifest.
No rejected interval algorithm was in this product; stock label solver
changed its results because camera bounds/projection changed.
The same source rule, HP, targets of actual combat and state values were
not edited. Note native UI target coordinates necessarily changed with
this reflow; the test does NOT claim hit-table/source-body projection parity.

Four exact matched native cases:
- Normal 320 six map0: 191 same phase frames, rule and cat state identical.
  Actual clip [0,62,360,550]→[0,88,360,524]. Workshop relative max
  61.9917→64.5600; former district max108 remains. At t62/clock280
  cat:5 and cat:4 actual panel rects [75.468,363.696,27,17] and
  [100.108,379.742,27,17] intersect2.25177 logical² (old zero); five
  such frames. New proxy body intersection0.58091 at t62/800.
  Actual different-facility destination-bound overlap max increase
  64.9183→151.5563 at t62/820 (cat:4 vs machines), 20 increased frames.
  Across-source root P95/max 27.10/28.77, relative label displacement
  P95/max4.69/108.07. This is reflow displacement, not framewise jitter.
- Normal 390 twelve map0: 100 exact phases; relative max23.3238 unchanged.
  Actual non-own facility intersection112.8396→144.5931 at t110/440,
  two increased frames; own-facility overlap increased50 frames.
  Native ends with same true loss during pan, not forced.
- 320 extreme safe top74/right12/bottom48/left12 six map0: 122 identical
  phase states. Actual chef full destination rectangle intersection
  0→53.0115 logical² at t62/60, 41 frames; actual peer0→4.52008 at
  t62/340, five frames; non-own facility64.8537→163.7834 at t62/500,
  37 increased frames. True actor projection root shifts P95/max
  33.208/35.232; across-source relative label shift max108.109.
  Relative time-step max108 unchanged; not a claim no geometry harm.
- 390 medium safe top44/right4/bottom34/left4 twelve map0: 81 exact
  phase states, actual non-own facility overlap 0→210.7418 at t110/60,
  58 increase frames; relative movement max64.560→69.590. No device
  text reduction or fabricated rule success.

All actual native paths complete their prescribed scope, 494/494
paired state+cat payload exact; all visible actual cat IDs covered and
no observed C1 protection token loss in these samples. Still **reject**:
actual panel peer overlap, actual conservative chef/facility destination
rectangle overlap, worse within-view max and major relative projection
displacement. Full destination rectangle is conservative, not actual
alpha/pixel area or screenshot. Normal metric totals cannot cancel severe
regression. No FPS/visual art/device claim.

Exact local logs (read-only evidence, no remote transfer):
- stage9-final-normal320-six.jsonl 05bf683bd123dc40960f8a72f24f41b14999adc31a446d38bea0fa13e3f444e8
- stage9-final-normal390-twelve.jsonl 31860fa3041094e38c0d1983d37f4752677febcdbf4bcc8aaab7623187e577fe
- stage9-final-extreme320-six.jsonl 1c2a0ced0839977980ca9b8feba5b36e583a76581c5192bb090cacd84d9634db
- stage9-final-medium390-twelve.jsonl f40fc16109baf061defa5e9dd6601cebc2b923b92b26118ba65bbdfa8d68b67c
- matched severe baseline 320 c0815ee58397c3ad6bcf268ba97c038103113d5201c9173fcd7594d61d77ffad
- matched severe baseline 390 2ddffb8cf69465eaa3a6c808de26ea9f28946194a582a4e61d83233e48d62ec2
- compact all-four analysis 56ac99dbcfdff51f5d2821d588f26212b8d0aab39d075e1fe999804faa540de3

Parent rejected defense full live reflow. Any later modal-only candidate
requires separate exact validation against preserved Stage8 live geometry.
No independent production variant or visual media was written.
