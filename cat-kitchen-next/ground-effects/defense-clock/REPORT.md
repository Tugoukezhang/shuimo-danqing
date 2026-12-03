# Stage7 B1 — defense presentation clock (independent proof)

Exact Stage6 baseline remote fbe67f57c5aa903d36491851a365dde1cd46b06a, screen1518d9c41f9eac01e6410f8005646763339bb8b3855efa4bd4eb5b903c5b9fea, rule7537a8f6e987cffa7710d91b419e00c2a67ee67d83ffef019a06b5672eff7de9, H5 entrybe7598500358c230dc8313f8b62c15c7e8abe70ce87926c661ce871c7442b9b8. Original45 embedded source URIs unchanged. No source-history overwrites, media outputs or uploads.

## Real defect, immutable rule-state control
Baseline global `phase=now` drives actual projectile elapsed, recoil kick/recent aim, defense pulse enqueue/filter/age and guardian cast/paint. Rule clock is separately held by `scenePaused`. Actual defense effects therefore continue or expire behind the native pause overlay. UI wall feedback (e.g. roomAction numeric cost bubble), night/quick raid timeline, audio throttle, and terminal result input gate have different semantics and remain independent.

The actual H5 fixture was generated from valid Rules APIs only: map0, classic room3, seat, legal ordinary spray at t0 slot5 (paid27, food23), power t1 slot0 (20, food5), ice t18 slot1 (38, food1); continued exactly to t33. Restoring this isolated test save is explicitly controlled, not an unassisted player's naturally developed state. Next actual t34 beat is a legitimate orange cat attack/shot callback; both local water and ice facilities render their true projectiles. Actual native touches pause midflight after both are visible and kick is nonzero, resume, target actual door and cast mend (door78→90, one real charge consumed; emit/guardian visible), pause again, resume, pause/exit title/reenter. Read-only probes provide each displayed draw function's exact arguments, not an image or visual estimate. Virtual time advances deterministically for feature correctness, never performance. Native pointer events are trusted in actual Chromium touchscreen contexts.

## Before/after

| Evidence | Baseline | Standalone candidate |
|---|---|---|
| 320×568 flight pause720ms | 46 observed frame samples; projectile geometry changes/disappears, recoil to zero | 46 paused samples; both projectiles and kick arguments exactly invariant |
| 390×844 flight pause720ms | 47 observed samples; same failure | 46 paused samples; same pass |
| 320×568 guardian pause1120ms | 71 samples; guardian age0.13474 + pulse age0.22857 → both absent, no resumed visible cast | 71 paused samples; complete paint arguments invariant; guardian resumes age progression |
| 390×844 guardian pause1120ms | 71; same failure | 72 paused samples (actual rendered span1136ms); complete invariance and continuation |
| Rule clock and raw state | Unchanged while paused | Same unchanged, matching baseline t34/guardian raw SHA |
| Exit to title and reenter | Stale flight/effect/guardian objects retained (not visibly replayed in this particular case) | Transient ledgers empty + no transient paint |
| Real touches/errors | 20/20 trusted; 0 pageerrors | 20/20 trusted; 0 pageerrors |

Flight pause: rule clock152ms, defense clock1152ms at both ends; two flight entries and zero pulse entries exact across all frozen frames/no duplicates. Resume rule168→360, defense1168→1360; observed active flight progression. Guardian pause: rule488, defense1488 invariant; two old flight entries, one real pulse and one flash exact, no duplicate enqueues. Native resume progression (320 example rule504→616, defense1504→1616, guardian age .25263 visible). Raw state at t34 exactly bdb1ae959493165b207b693198fea7898cea256ffc70fbc52888f67c7a1a1175; after mend, all pause/resume/exit/reenter raw exactly 6288c965939e2ef089c90050ed57f4af4eb7646295ed07de6ba51c2fd8e8a99d in baseline and candidate both widths. Fixture model expected state exactly equals actual.

## Minimal change and limits

Defense-only session clock advances from the **same existing 0..250ms active draw delta** passed to rule beat clock, without modifying Rules.second, clock subtraction, or gameplay. Cumulative relative timestamps avoid resetting age when the second increments/clock-=1000. Only def key/domain recoil, flight, emit and guardian use this clock. Pulse age560ms, recoil260ms, recent aim960ms, guardian950ms, flight delay75+index55ms and clamped duration170–285ms unchanged. Inactive menu and hide clear defense transient objects; state identity mismatch resets presentation. Active workshop/district/legacy live switches retain the same epoch. Legacy guardian menu may enqueue new real cast before returning: previous effects already cleared on leaving live. Night recoil and UI feedback remain wall phase. No serialized gameplay data or timers added.

Terminal settlement remains same tick and immediate save. Terminal clock uses captured cumulative base + existing tail elapsed; converts copy of actual flight to old absolute wall timestamp `wall+(f.at-defenseNow)` solely for terminal receipt API, preserving actor identity, arrival delta, existing 240/728ms and 750ms action gate. Inactive or hidden ending clears defense transients. Unit proves translation immutability, active/frozen clock, terminal epoch and reset. Exact combined terminal tests are delegated to parent root; standalone terminal timing unit is **not** a claim of final terminal paint. No performance, real device, official SDK, image-quality or hearing claim.

## Reproducibility

Files in this isolated directory:
- `defense-clock.js` SHA 7a28f5c0f4dc7d41f92304cf22ef281be8c287f0fdf79b6e2b6bdcea54d94c7b
- `r50-defense-clock.py` SHA 95a6e3c940f10e504fb5bccee441ebaceb15fd96b5138c7207f2bcbb1e01e837; `adapt_screen(old,source,expectedSHA=BASE)` strict exact prefix/source signatures. Apply geometry B2 first then explicit clock source-sha link if needed; clock only changes flight push timestamp through duration prefix, not extra geometry fields.
- `defense-clock.test.js` SHA 79350d91be256263800bcccf591f811097ece7d8561a7c10451484f02e0a98dd (PASS).
- Standalone adapted screen SHA f50fb3e250da7efb05fcb2842f30eaf039e8063db282a51a86932d87c43745e1; H5 entry44534cbff6a9aea0ccdb9743b240fc212a68b60f7150d58078d0b4d7d672901b; syntax PASS.
- Baseline QA entry with observer SHA 88bab62f6ad9b22808d4f7411f8d9735462ef46a9710b577b47f68ebc2e44500. Candidate QA entry c111da1e85ebdd17398e568c734a24c6a42d0157c06f910424b5c03c94c11678. Instrumentation only observes paint parameters and read-only state; neither replaces renderer/rules nor saves media.
- `baseline.jsonl` SHA f377bddadd990a0c3f55bd743ebea411996e9847175fb6638bfe6b5c04a5a8ba: first dual baseline valid flight failure; later guardian follow-up failed QA buffer accessor (not game); retained unmodified. `defense-clock-browser-rev1.py` SHA9b301fb8e5134b6f4b99f25cb089521ee822340abbc00599aab10538059a8225.
- `baseline-complete.jsonl` SHA 19b6c4681987dc1c4c48f811b30d34f581499dbf6af1988869ab1cc392221303: both complete actual negative paths.
- `candidate.jsonl` SHA 1449d30ae27b9a78335f838f53582eb2a1ced2945129e42b20339fe89c062cf8: both complete actual positive paths.
- `defense-clock-browser.py` SHA 8d296a3c3eae61bd6cf8fbe796075d357907694655b4a226302cdfe35370a14e; use --candidate for standalone fix; --log new path; optional --width.
- `defense-clock-final.py` SHA f149e84d1718d97834a0e5b09bae0dced26c02a4555a66ba2dbf6d098e1d5da2, separate exact final locked representative runner; adds explicit transient ledger checks and actual reload, waits final lock. Final actual outcome separate.

All numerical/text evidence only.
