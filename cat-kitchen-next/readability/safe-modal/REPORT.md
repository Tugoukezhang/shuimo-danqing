# Stage9 safe-modal salvage — accepted narrow scope versus rejected full control reflow

The original full header/rail reflow V1 passed actual control geometry and all routes (see sibling safe-controls/REPORT.md and combined-extreme/fresh logs). **It is not an accepted product result**: art audit found map0/320 severe rail covered union 2.83→7.97% normal focus and 2.97→8.35% retreat, hiding existing neighbor status plates; independent dense roster audit found new peer overlap and hard/worst label displacement regression in workshop from height reflow. Parent rejected V1, so no expanded live header or map rail here. Dedicated rail V2 not attempted because it would not solve workshop geometry regression. The narrow fallback improves modal buttons without reflowing world, camera, live header, existing navigation, fonts, DPI, rules or save. Actual original live control undersize remains explicit.

Source baseline Stage8 dfcf8d34cf81bd622829346723118859603f1e8e, screen cac63b638232446a222f5ea40df67808646115359d0267b98820f961fe5ff03b. New safe-modal.js prefix computes logical hit from actual H5 canvas CSS rect when backing dimensions change (cap68, min50, ceil44/scale+1); native fallback68. Only pauseOverlay and lobbyOverlay source block geometrically replaced, exact old bytes before/after that block verified. No live sceneTop/Bottom/projection/camera/mapNavigation/pan changes. Original callbacks and displayed text/actions unchanged. Dynamic panel rows all use hit height, existing fonts, gap10; no unrelated art, resource logic or media modifications.

Standalone exact candidate screen 6b34b8113e4f3112c243452fc7af1734668cf29ede8a9f0d783868c02ce7a852, entry 9ba0858ad8e88ff835990a5aa545de7057969896df8f491064550747f2133bc6, rules/host/native exact Stage8. Syntax PASS and 45 original embedded media strings verified.

## Actual standalone severe H5

Actual Chromium CDP accepted synthetic [74,12,48,12] safe insets, DPR2; 320×568,390×844, controlled lawful prior save. Actual 28/28 native trusted touches (incl6 drags), no pageerror, pause/hold/drift/resume, real map fit/zoom/pan, return home/exit/reload. All live workshop/district measured control rectangles, actual fonts, world bounds and camera states exactly baseline. Rule raw SHA 4ed686c17d6f92d239392987ba2b63ab761c0991be6ec96596ab3f46e4b1bb31 unchanged, backing unchanged. Pause min CSS:
- 320: 99.60×32.06 → 99.60×45.30.
- 390: 145.38×46.77 → 145.38×50.83.

The raw standalone logger records passed=false because its final QA-only comparison shadowed the inset variable with group name, StopIteration *after all actual steps*. Raw logs retained; independent offline comparison over completed actual observations proves both rows have pause44, exact live rects/fonts, exact world bounds/camera, state parity and functionalPass, and no errors. Corrected comparator only, no duplicate actual run. Final combined comparison below completes without harness error.

Fresh actual 320 severe 10/10 native trusted touches, no save injection/error: actual title/new novice/seat lobby, actual menu and modal. Four actual modal buttons width100.30–207.57 CSS height45.30 all. Existing header menu remains47.36×31.36 CSS, deliberately not falsely enlarged. Four actual room goals [3,4,5,6] clicked, real runner arrives seat3, exact resulting raw SHA17f7a95fece93111cdd38a9c426eba35c26a051fab85226f72636b6bf6ec8812.

## Exact combined local salvage candidate

Parent locked screen d9c775b12b4e57b3de5ffa2b40abc6f16f33ad0fc03cd94c57d466060054e87a, H5 entry ce169195f672e938feb19cdfc6c4a928f3cf15171000d198bdc84ea54edf01be (17,519,946 bytes), rules8e91bde3ddbf76029493b14f2ae2b2e43501c01295b762400313e3a6fe25a941, host4fce83a029913d0f824338d9fc5f769b606e49121b5670a50560d56d1aea41b2, nativeed54f25576af07ec35a46275db41c72c14101bba7efe4b987411aaa5c14e7fa9. All five locks and45 media verified. Actual observer-only QA entry11f2eaf7e6467e1d68e60b0adf42b51d88aecb0b2bdcc11c20e332eeea0879a2.

One 320 severe representative actual **PASS**,14/14 trusted native touches (3 drags), no pageerrors. Live rects and fonts exact Stage8, actual world bounds and camera exact, real pause min45.30, same raw save and backing, actual drift/pan/zoom/home/reload. Residual allPrimary44=false intentionally retained: workshop min36.92×22.30, district min31.69×22.30; this is no whole-game 44pt claim. User can still use those original routes, but future redesign must solve geometry without roster/occlusion regressions. No further full matrix.

Native fallback logic unchanged from prior independent V1 validated native VM, but exact final modal-only source has NOT been separately native-device/SDK compiled or VM rerun. H5 actual only; no performance or perceptual pixel claims. All contexts closed, no media/screenshot writes.

## Evidence
- safe-modal.js SHA914db87c0a52ef822267f219cd026a1999ef6cac4278772bac2eb4a4778cd426
- r50-safe-modal.py SHA61637d76de68a168b55228236532ab5b38cb4fae67ac05ef43370f14f5a29fcc
- modal-extreme.jsonl SHA8ea150d69185bf01221afbc390c693b2fc792b97c0769951eaecffa2e2f5064c
- modal-offline-verdict.json SHA63bcc687fa2d4b74a3375133e55ffcd77a163d7795ff2005bb2ceda21bc0591a
- modal-fresh320.jsonl SHA2ba2c545b65dea3814efdc41720972e6164bf1472c6466ad5a7a2c1be6407944
- combined-modal320.jsonl SHA15361907ba173bdf285e4063227d52555c4aca00bc3c92df8f38695f1ce1eec7
- safe-modal-browser.py SHAc3bc1d4e01cd2770ba667a6e26b6a54dde40db4de7210031285d9b8ccd9c61d4; original QA rev1 retained
- safe-modal-fresh.py SHAd352ce1dd9522ab86f438c3f45ab8184311f325bacf1c1eedbe3a94e77e50476
- safe-modal-final.py SHA319b0686f6e2ee84ba0c87382fd9464e58a03ab960d42c646e2cef588a72adad
- V1 combined-extreme.jsonl SHA8395462728cdbdfd10753f4cf8786c9d04f9a96893aab3c6455549e2f30659b6; combined-fresh320 SHA1ec24aacf582eef58aad7eb4fcf656e441c2bd694fe679cbbf5bc3956ecacd8d. These show V1 functional positives only, not promotion.

No assets or screenshot output. Numeric and source text only. No external writes/uploads.
