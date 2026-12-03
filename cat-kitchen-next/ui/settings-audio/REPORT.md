# 首设 / 真大厅 / 音频暂停生命周期（独立 Stage3）
## Source lock
真实基线从 Git recovery restore-git-combat-6a07/combat/assemble-combat.py build(base,checkout,checkout/combat)：screen 864898d9a67344ad5076b1e00cccc057f96ee8ab43857efb9d82c8ac572d68d7，rules a93153ecd1dfaeeec048f2a91d7c8b82a37f535b30387216c59dfeacb74f3ff5，H5 entry e96770c19638a7d6ee7db4ce0133747be3a6ef41747c672c18b5e53a3c3441a0。
- 独立 module audio-lifecycle.js SHA 0b600067f4319a0040b8cc7fc2aca95466094179a4ec135d19af49bc1ff94a85；
- adapter r50-audio-adapter.py SHA 524b627bea1be504104a9ee1b529be059ef981208c77cec911faf404b8acd153；
- final standalone screen 5196773f857e2260ddfe6f51204e6b51d8dd8d0ad18ac1fdca969d81ca70e32f；H5 entry 013e87b276d7f90318f6932ac3da002a301c25ce986d07977708ac4f2cea4a72，17,410,734 bytes；rules 不变。
- Exact source-only split index 502baafa3d0b280e883782c088ebc401869c321422e8aab047b5b3e8d4eb257c；native host code 1d3ac1aec6c0b181f8bb70ec5e6ac479e6e085e3fc2ab80d67c32d1d405acc9b（基线native c72d2eb2…）。
没有写完整entry / 原图 / 音频，没有上传；只读原素材wav时长元信息和真实Canvas控件/媒体方法。源锚点唯一，Node syntax及unit测试通过。

## Baseline negative reproduction (actual)
两宽320×568、390×844 fresh context，从无存档真实触摸标题音量开→关，保存初始 record firstGuide=seat、muted=true，raw无foyer (hash6467be94…)。刷新后原 raw 字节未变、静音正确，但显示 **继续选房 / 上次选房·新手**，不是仍需首次确认的开始守灶，造成跳过准备。原因：trailRestore(s.status==='seat') 无条件合成foyer，而title用 s.foyer 判定真大厅。初次负例2/2保留；后续仅为测音频而实际选用该错误继续路径。
合法购买喷水器27食材后实际 HTMLMediaElement.play promise resolved、readyState4，素材原时长.1875秒。紧接实际暂停 pointerup 记录：
|Viewport|baseline buy.currentTime (s)|baseline buy.paused|pause/静音/host hide主动pause调用|
|---|---:|---|---|
|320×568|.027040|false|0/0/0|
|390×844|.026264|false|0/0/0|
320暂停后媒体继续走到.063278，暂停内静音后.17059仍播放；390在暂停后.18471仍播放，随后素材自然结束，不能把自然结束算成静音停止。第二次真实购买后呼叫实际 host game.hide() 时buy仍未暂停。两宽18/18 trusted touches，各自实际合法建造和炉升级、无页面异常。基线已正确不在静音期间播放新cue、不恢复旧cue，保留。

## Minimal fix and exact candidate actual
- 只清除 R.restore 在内存合成、而旧原始 saved seat 无真正 foyer 且非 chapter 的呈现数据；原raw不直接写、不改旧存档真实记录。已有合法老foyer、章节与live保留。真实确认进入 mapSelect 时，在首次 dispatchTap 保存之前初始化真实原有 lobby 结构（与原 mapSelect 通用 helper，不新增长期schema）。旧版确认若在第一张大厅帧之前就退出、且旧raw未记任何foyer，该文件无法与从未确认区分；安全重显示准备，不伪造进度。
- screen只加 stop policy: pause进入、muted从false变true、离开真实防守/夜访作用域、hide时现有cue bank停止；暂停状态不开始新cue；恢复/解除静音无自动播放。保留原cue assets、名称与合法触发决定，包括真实胜败声；清理仅瞬态cue throttle。
- H5 stopAudio 实际调用已存在的9个Audio对象 pause/currentTime=0；native stopAudio 只stop已创建的InnerAudioContext，不创建、不play。storage anchor、规则、费用、奖励无改动。
- 两宽 fresh actual candidate PASS 2/2，21/21 trusted touches每宽、共42。静音首存raw hash6467be94… 完全等于基线，刷新仍显示“开始守灶”且静音；真正准备确认第一次写就已含真实foyer (e1b90b8d…)，再刷新字节同且合法显示“继续选房”。真实选择房3，静音无座位cue；暂停解除静音，恢复不播放历史cue；购买喷水器合法实际食材差额27且firstGuide done，实际play resolve。同步原生暂停 pointerup 所有9个cue的 paused=true/currentTime=0；再静音停止，静音期间真实20食材灶台升级不新增play，继续解除静音也不新增play；后续t9合法新喷水器才发生第二次play；真实调用 game.hide()立即pause/reset。各步raw SHA（购买a26e7b6d…，静音b025a88e…，炉升级6bf4b4f1…，新建d8840098…）与baseline相同，证明这条真实事务轨迹不变。未把媒体方法观察当成实际听到声音。
- Native host boundary mock exact adapted source通过：懒建buy/hit两个context，stopAudio停止两者无创建/播放，后续真实调用新cue只复用旧context。Host onHide mock仅验证路由至停止；真正screen hide边界在实际H5已测，不能宣称OS后台或微信真机。

## Reproduction and logs
python kitchen-next-20261203/ui-stage3/settings-audio/audio-browser.py --candidate --log <new.jsonl> (in-memory exact assembly). Browser actual native touch events and preserved HTMLMediaElement methods; virtual RAF for rule steps, not timing/performance. Final integration with separate storage module required re-run actual exact composer.
- baseline first negative baseline.jsonl SHA496d8c39611182e07a2a036afc9affc66adcc3d1d1c1a7be922dd6c01b4c0155
- baseline actual audio baseline-audio.jsonl SHAc9268486a6a1a39ca0221d318aeb9af650040c8c44b50cc5340b98ebe230b33b
- standalone candidate candidate.jsonl SHA07cbe0e876b7dd29bc3663f9a7d15d89ef36c7e031473961a9b6d1b2f39e3934
- audio-lifecycle.test.js SHA111d611386d0db1268ccc79da4767f4c61148d5e24f307ccbdde2501dfcf37e7
- native-audio-test.js SHA62e74d23e7a0ab56cca9d61dea7499e8b8ba8602140c534cb7d87db2706b055a

Adapter link contract: adapt_screen(exact_base_screen,module_text) returns exact prefix+new screen. adapt_entry(previous_host_script_OR_fullentry, expected_sha=None) only replaces unique audio env anchor and can assert actual previous SHA. adapt_native(previous_game_js, expected_sha=NATIVE) only replaces unique sound declaration and env prop, pass previous verified SHA explicitly for combined save/host integration. No module prefix in host/native. Official WeChat compile, physical Android/iPhone audio, OS background, listening quality still unverified.
