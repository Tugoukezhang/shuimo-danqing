# Stage6 — resource/audio lifecycle proof (standalone, not native publication)

Scope: source-only additions. Immutable Stage4 baseline checkout `restore-git-game-22c99c9` + Stage3 `restore-git-ui-8f2ad82` + original R50. Original game media are neither copied nor emitted, and all 45 embedded URI strings (36 images/9 cues) were byte-equal in the in-memory comparison. No artwork changes, gameplay changes, package upload or performance claim.

| Baseline assembled component | SHA256 |
|---|---|
| screen | 7cee8b97974abf0dd0cbe8860ad717c090483c688ba29a4fd380e1e0feacd3bd |
| rules | 7537a8f6e987cffa7710d91b419e00c2a67ee67d83ffef019a06b5672eff7de9 |
| host | 70d902fdb745b0a5f9c6cdb092fca52fe9e0f4ef49479030eb92c3bcef203fe8 |
| native | 85e25247a37aec1f8192cada95454fbfa60b1cf58ac8bcedd0dd4c235812e881 |
| H5 entry | 8b90c281626eb13c356b8fe900c8aec272e1e6a45588e47420518321fcd1f639 |

## Reproduced defects

- Native Node VM exact-script simulated callback/timer faults: stalled core image and mapArt task remained at 30/36 after hide/show (~71 s); synchronous createImage/src throws halted init; loadSubpackage throw interrupted first touch; complete-only defensive case stalled; background retries continued; repeated active onShow produced 10 persistent-failure requests. Broken audio context on synchronous create/stop/play and asynchronous onError was not retired reliably; sound exceptions escaped. Baseline normal36/8 and ordinary retries succeeded: not every path failed.
- Actual Chromium, native touchscreen UI, 320×568 baseline: single one-shot injected invalid image URI caused a real decoder error and 1 attempt/naturalWidth0 after synthetic offline→online and 2.6 s. Fallback game remained playable. Injected invalid audio URI caused real MediaError code4, and both actual legitimate purchases rejected play with NotSupportedError without reinitializing. Actual state persisted.
- A one-shot injected currentTime setter DOMException on the first actual confirmed build committed the rule (50→23 food; spray paid27) but skipped immediate save and raised pageerror. **Orderly actual reload recovered the transaction**, so neither actual reload loss nor process-crash loss was established. The baseline assertion claiming loss was wrong, retained as a negative harness result; corrected interpretation is immediate persistence skipped, not demonstrated permanent loss.

## Minimal containment and retry design

First-party [mini-game typings test](https://github.com/wechat-miniprogram/minigame-api-typings/blob/master/test/game.test.ts) confirms loadSubpackage callbacks success/fail/complete and task progress fields. Native readiness records package success and each image separately; missing only, initial + two retries per visible epoch (500/1000 ms). No duplicate healthy request; duplicate active onShow cannot reset budgets. Inactivity watchdogs 15 s package/10 s image, only advancing package progress extends deadline. Hide suspends retry/watchdog, allows current callback completion; genuine foreground resumes pending or resets missing budget, and stale generation callbacks cannot commit. Synchronous throws and defensive complete-only failure are contained. A timed-out underlying native task may still finish later (no demonstrated abort API): its stale callbacks are ignored. Missing native package API deliberately loads core6 only, no fabricated readiness. Group names, image paths and dependencies unchanged.

Both hosts contain audio create/stop/reset/play/error faults and retire bad cue objects, bounded recovery on the next legitimate cue only. H5 permission/abort rejection does not discard a healthy context, stale promise rejections cannot invalidate a newer cue, and hide/mute/stop do not replay previous work. H5 image attempts preserve original URI/source and only retry missing items on lifecycle transitions/bounded backoff. Native and H5 retain the original sound assets. Optional screen dispatch guard prevents an untrusted sound host from interrupting gameplay save; the H5 host-only test proved the host fix independently.

## Candidate evidence

- Native mock 17/17: normal36 images/8 package names, stalled recovery36, synchronous throw containment, dependency/order/path checks, duplicate gate, stale generation, complete-only, hide/no retry, slow progressing task one request, persistent failed group exactly3 active and6 across two genuine epochs, missingAPI core6/no timers, and create/stop/play/onError audio recovery on next cue. This is deterministic VM only, **not the installed WeChat SDK**.
- Actual headless Chromium at 320×568 and390×844 with real native touchscreen: 6/6 (each image, sync audio fault, audio decoder fault), 54 trusted touches, zero pageerror. First image real error→second assignment of original URI→nonzero naturalWidth. Sync audio fault no exception, purchase persisted same beat at food23/27 paid, next actual stove purchase play promise resolved. Decoder preload MediaError4→2 constructor attempts, actual legitimate builds' play promises resolved, no auto-replay. Faults, clock advance and lifecycle dispatch are controlled instrumentation, not a real outage/CPU benchmark. Media methods/actual promises observed; actual audible output not verified.
- Focused JS unit: transient permission reject, stale promise, stop, persistent cap, foreground/offline no automatic replay PASS (`node asset-lifecycle.test.js`).
- Final combined runner `web-fault-final.py` requires five locked assembled hashes and45-media verification, defaults 390 audio-sync+image. Separate from standalone; combined final outcome will be recorded separately after actual lock.

| Artifact | SHA256 |
|---|---|
| asset-lifecycle.js | 3af079d08cd741a7147ec719b72e228a35408427a658679e51767b2557ee3f9b |
| r50-asset-lifecycle.py | db1545dbcf7255ed198122e617c2294c76c741d58f1aea05a4a84e97b8562564 |
| standalone adapted native | ed54f25576af07ec35a46275db41c72c14101bba7efe4b987411aaa5c14e7fa9 |
| standalone adapted host | 860f715e02345a5480dd9b0a673e9a3c08a4664280f25037b4b0ea241049c7b2 |
| standalone adapted screen (optional dispatch guard) | d5f8c4cfabc92694c9d2403f726e7dc049650f5085b2a966900130d70d3db726 |
| actual tested host-only entry | 6ff069e40e56faae41b7920c1582ddb006d051dd336acd49210a5eda9d8501ec |
| untested standalone host+screen combined entry | 0b4cb862715954213819e8e2c71544dcede1d076019f45e50c6b16fbe617fceb |
| native-host-probe.js | ae653b3d47b10c6b94410e128057db46ebb96b0f868c36b0aeb775d3c1eaf5e3 |
| native-baseline.json | e281086b309cbbe3e2f0a4fb577c7c819140d74e9de9b5dd95094589056610ca |
| native-baseline-extended.json | a7df7d0eb4ba35e159df488c1166ff8d7f7771689ab1a86e02655a3ff4985a92 |
| native-candidate.json | db32b20976816b49df583ac540bb7e9ed2f6e1ed06ec3914a184766b7c69ab0c |
| web-baseline320.jsonl (retained negative) | f876586744ec1b0278c4fba59dc7101df32fe2c1ef9fb1dbcc32fa16a1dc73ca |
| web-candidate.jsonl | 9c4211f5b88c826a075caaa11539c4dd689c74b05f37724b9bee7d182875f2c0 |
| web-fault-browser.py (corrected baseline interpretation, no repeat) | 4308f3503565909a79d5e4d60f30299a12927d846707c71006e71408b7a4326c |
| web-fault-final.py | 5c558470ad84c88811db121f1ab66db438c7207946c55f160c5d875c3bbbae29 |
| asset-lifecycle.test.js | 24f12a69022d784269df71e1e117280ce386638ab828cd889cd27f6952c58f8c |

No final native compilation/package signing, manufacturer device, audible verification, true network disconnection or crash recovery was demonstrated. The source still needs real WeChat compilation and Android/iPhone lifecycle acceptance before release. Numerical text logs stay local.
