# 《别让猫进厨房》Stage6：资源、夜访、安全区固定验收
 
## 1. 有实际远端恢复，不是遗失RB12原包

- 上一固定生产候选 Stage4 `22c99c9267d043e42122bd2dd0c0fe1eedca6ef6`；Stage5拒绝性能实验保持独立，不进入本轮。R50、main和历史包不覆盖。
- **本轮固定生产新源码 `fbe67f57c5aa903d36491851a365dde1cd46b06a`，manifest blob `14abe5ab20c76969684976f1f9c00ef51e82f78f`。** 独立分支 `dev/kitchen-new-20261203`，`cat-kitchen-next/release`。
- 所有者原R50完整包 SHA256 `7b7f33ebc7a07751d73c0da9e4df0ccc5f40aa4b6914ffa9880a93727081c12f` 再次实际匹配；本轮33个新源/测试/manifest文件从固定远端逐项回读blob并写入隔离恢复目录，实际UTF8共189,070 bytes，逐字节核验。旧Stage3 71文件、Stage4 34文件已有独立固定恢复，复用并严格核验五组成基线；原45项嵌入媒体URI逐条完全相同。没有上传原始工程、原画、截图、密钥、旧已拒材料或完整H5。实际可用云工作区约11GB；持续恢复根为远端新开发文本，不依赖本地大包。
- 7个manifest条目：night-motion、map-night-exit、night-skill-reason、native-resource-lifecycle、h5-resource-lifecycle、audio-boundary、H5 safe-area explicit host link。后两资源宿主共用一个新helper。原规则SHA完全不变。新增两条注册但缺失的分包入口。密集标签V1/V2不合入。
- 固定checkout + 单独合法持有R50，Python3/Node.js:
```sh
python -B cat-kitchen-next/release/assemble-release.py --base /path/to/R50 --checkout cat-kitchen-next
```
该命令纯内存组装，校验Stage4 base、同源模块/适配器哈希、唯一锚点、无重叠、明确host继承link、JS语法、45媒体完全不变和新增分包原先必须缺失。输出hash并返回内存源/新增入口meta，不生成发行包。专业QA需要所有者本地原R50、浏览器与先前测试目录安排，并非公共仓库可以单独玩完整游戏。回滚选Stage4固定commit即可（本轮未采用Stage5/密集牌候选）。

|真实组成结果|SHA256|
|---|---|
|screen|1518d9c41f9eac01e6410f8005646763339bb8b3855efa4bd4eb5b903c5b9fea|
|rules (Stage4逐字相同)|7537a8f6e987cffa7710d91b419e00c2a67ee67d83ffef019a06b5672eff7de9|
|H5 entry（17462597 bytes）|be7598500358c230dc8313f8b62c15c7e8abe70ce87926c661ce871c7442b9b8|
|host|4fce83a029913d0f824338d9fc5f769b606e49121b5670a50560d56d1aea41b2|
|native game.js 内存源码|ed54f25576af07ec35a46275db41c72c14101bba7efe4b987411aaa5c14e7fa9|

## 2. 逐项真实缺陷与修复

### 微信分包及资源生命周期
只读原树核查8分包、36/36图、9/9音、3/3 CommonJS、68设施/19猫图集槽。原map-art和motion-art无根game.js，补独立89/92字节文本入口，无副作用；原树SHA `1108922c873022b22fbe36a3f5ed15544bf7ecd16914f58e7ee097e4634bedb7`、game.json SHA `219891450f8b5e040c012cab63fe8da18b2ccfbb27e1b03fe4cf713a7809d68f` 未改变。最终固定候选合成预检原13,105,133B，虚拟主包2,176,628B、总13,205,765B（原+替换文本+新增两入口，**未编译源大小，不是实际发行包大小**）。虚拟8/8入口；RGBA估算72,588,352字节非测RAM。
实际原生脚本VM故障：core图与mapArt任务卡30/36、hide/show仍卡；同步create/src异常阻止初始化，package throw中断首触，complete-only异常、旧回调重复、后台重试失控。标准正常36/8及普通失败重试原本已可用，不声称全部旧流程失败。新每资源generation、success/fail/complete及进度，15s package/10s image无进展watchdog，初始+两次有限重试，一次真实前台epoch才重新预算、后台暂停计时、只重试缺失；无API只核心6而不伪造ready。超时无法证明底层task真实取消，旧回调忽略。17/17 native VM、正常36图8包路径准确、卡住36/36恢复、持续失败每epoch最多3请求；慢进度25s单请求仍成功。正式SDK/开发工具/CI均未发现，project AppID占位，不安装、不找凭据、不上传。
依据第一方[小游戏API typings test](https://github.com/wechat-miniprogram/minigame-api-typings/blob/master/test/game.test.ts)核实wx.loadSubpackage的大小写及回调字段，[微信CI说明](https://github.com/wechat-miniprogram/miniprogram-ci-dist/blob/master/README.md)正式编译须合法项目配置、SDK；[腾讯云分包说明](https://www.tencentcloud.com/zh/document/product/1219/68071)只能参考源结构，不代替平台最终编译约束。

### H5媒体与音效控制
实际老H5控制fault：一次真实decoder error图宽0、offline/online后还没恢复；MediaError code4旧坏Audio两次真实建造均NotSupportedError；一次currentTime setter异常在实际合法27粮建造后打断**即时**保存，正常刷新通过hide实际恢复交易，未证永久丢档。新只缺失图重试后恢复原URI，坏cue退休、下一次真实事件恢复，不自动重播，permission/abort不删健康对象，序列保护；screen sound边界不能因宿主异常跳过游戏保存。双宽独立真实6/6、54可信touch、零pageerror；native 17/17包含创建/stop/play/onError、下一真实cue恢复；纯测试陈旧Promise/预算/静音等通过。实际播放方法和Promise不是耳朵听感，受控故障不是现实网络中断/进程崩溃。

### 夜访真实撤离和动作
- 三路网map0/9/18 × 320/390，真实dig通闭门、取食1、返回出口自然6/6成功，原规则、每个独立采样SHA全等。原出口不可见最大66/68拍→0（map18两宽），map0 45/63→0，map9 45或58/59→0。map9 rail原遮足1/9、出口15/2帧、角色最大矩形交叠127.62/1368.10、通知盖门601.8→0；本轮真实safe return fit仅足配额时启用、预留原底栏82逻辑、仍可手动巡览。30个真实闭门跨阈帧叶只画一次且遮挡次序正确。未改变规则及角色路线，不是全手动缩放/目视验证。
- 实际双宽攻击后真实移动9帧以前仍停在静态skill图，现在选已有正常移动帧；真实受击HP7→6仍保持pose3，真正移动技能例外保留。夜访新局原继承上局−1方向，现根据实际出口初始+1。真实取食.1/.557进度圆弧，暂停580ms真实原状态和圆弧不变；food0→1真looted+mealTakenAt才产生一次原FX8（真实 pantry），新局无重复。19猫228源裁片及镜像模型（18非橘普通静态，没有伪新手绘连续帧）。
- 实际实时技能出口旧亮态且模糊提示、满血尝汤模糊；新显示真禁用理由（靠门、门开、已取、锁柜、地道已通、体力满、附近无厨房、冷却等）、灰按钮吞触点不穿地图，合法技能不改。快夜访实时区分舀1份与耗1份回实际体力。20,817合法模型新/旧marker条件，与实际原API真假完全相同，78快尝汤对应模型；真实双宽before3真实问题、after6/6、54可信触摸。同样实际双宽全生命周期8/8、160触摸（快夜访胜败、实时取食、即刻保存/硬刷新、实际撤离/失败、奖励防重），342快+114实时规则模型，不能冒称人胜率或19每一个动作真人验收。
- 参考[Unity 2D动画](https://learn.unity.com/article/how-to-animate-2d-characters)、[Riot VFX](https://www.riotgames.com/en/artedu/visual-effects)真实事件与可读性，原创素材不复制。历史爪尖约19.65px的语义误差仍需要新连续资产，不能按旧外框或扭曲整只猫假修。

### H5安全区
真实CDP env非零时旧画布满屏，确定侵入安全区。新fit viewport与原DPR不变，零inset原639×1136/780×1688；中/极端安全区6/6可信触摸，320实际中[22.1875,44,275.625,490]、390[4,44,382,766]，不盖出边。另真实同尺寸inset变化保持触点时，旧释放不触发/合法下一次触摸正常。Native既有安全区与胶囊VM6/6映射/画质恢复、多指取消通过，非真机。320极端状态主操作44逻辑实际物理约29.36（native mock）/30.66 CSS（H5），次控28约18.68/19.51，仍不满足Apple[游戏控件](https://developer.apple.com/design/human-interface-guidelines/game-controls.md)触点参考；不宣称全面UI上线。

### 密集标签：实质失败候选隔离
原已解决牌彼此/猫/门/主厨互盖，但移动中跳变。两有界候选都有效降低计数，V2主582/584同state、真实draw body和target SHA、计数文字全部一致；统计19→7跳变、设备框保持或微降，然390六猫最大77.46→88.14、十二71.11→91.64，直接320十二局部69.59→88.44；V2总682严格配对，且320密集设备完整框残留严重、全图透明框不等于像素遮挡。**拒绝合入V1/V2，未故意挑好样本**，保留独立source与报告。No accepted new perf claim; no repeated uninformative FPS tests.

## 3. 固定GitHub源独立恢复后的真实验收
- 两个全新档实际从标题/准备/选房/初购买、t15暂停/返回/重载/继续、结算只记1胜1局、再次重载保存不变；320新手自然t65胜27/27可信触摸，390标准t98胜37/37，均零pageerror。两场最终存档**与Stage4同路径逐字节完全一致**：`12123cfceb2fca115f1c6c4749648236038c50c971ef288ccaf7c2679968d411`、`c58b8997624764afa8b9487363157eaf915be700f5753f11d751aaaaf4ba98af`。不强制结果，规则时间加速非实时时延。
- 双宽旧合法历史终局4/4（2胜2败、12可信触摸），终局rawSHA四个与Stage4逐字相同，胜投射80ms、结算576ms；败真实厨伤害效240ms、结算736ms，末击不被面板盖。不是从标题自然四场败。
- 43/43原核心规则用实际组成rules执行，native资源17/17、native真实代码VM音频hide不播放/show后新cue、存档异常保护、画质偏好/触摸映射均PASS；历史音频单元明确适配新hide禁止播放，非谎称旧断言相同；质量mock仅关闭无关资源watchdog。
- 390最终真夜访动作1/1，18可信触摸，九真实普通移动帧、实际受击、取食真圆弧和580ms暂停、真实FX8 (274.975,547.613)、自然胜、下一局方向正确。390 map9实际退场1/1、9 touch、59拍，food1 HP7，门叶单次/正确遮挡，全部rail/toast几何交叠0；最终独立版本因为asset ready节拍变化不冒称全状态配对同秒逐字。390 H5中safe-area1/1，实际[4,44,382,766]、backing764×1532 DPR2，真实进入夜访，零错误。
- 390最终fault2/2，18可信触摸，真实图decode宽0→原图768、同一实际27粮购买即时保存（即使一次音频setter异常），合法下一次炉2食5、真play resolves，两个故障路径实际3个保存SHA均一致。390技能代表2/2、20可信触摸、出口不可用/合法门边 t.832 CD5.984、再点不重置，快尝汤食0HP5舀1、食1HP3消1回2→食0HP5；零错误。
- 以上全使用固定source真实H5与native VM，Chromium真实触屏、合法规则时序和坐标/Canvas命令证据，不是物理呈现FPS、实际听感、真机或人眼美术。

本地日志SHA仅标识可重复证据，**原始日志未上传**：
|检查|SHA256|
|---|---|
|320完整自然|260a59262e018802278684bba76c875405d7fb221125b81d4672ffe8bcd1177a|
|390完整自然|3095e631463e2d9c716ee479d4e3e1b695bb0a66d84f52afea8767694712afab|
|旧终局4|337913c63d982a6b9b31d96bed33f73a160d4eac7402aaf70bd7cb8cd49d47c2|
|最终夜访动作|e8aaf7de5129fb7e46007752ea5641a41d72b988dac18fe37fbe099ff852cc72|
|最终map9退场|97cd434ef2777ac58dc6b176bf524681b1014690a6711e41b79baa07e467483d|
|最终safe area|b4e0808dab12c7ca6f2902c481fb83d7e29c5c78877f60e25b6f8b0855223670|
|最终资源fault|959cfbd2b46eb7045aa93c69f3f90f9848dae184b5e2bc8611a4fde3c6bc32cf|
|最终技能|f8f7d84d7087fba2bd7527cdcc092b0645f7f8828948e1877faced81bbc6a53f|

## 4. 真实剩余工作及下一阶段
历史逐条恢复台账另见 `qa/r50-rb12-restoration-ledger.md`，精确区分历史功能、当前独立等价、未完成与真实释放阻塞。新发现明确的RB12原脚点缺口：真实13×4×2衣橱104裁片映射均对，但世界chefMotion .93固定静态仍约3.6925逻辑px衣装残余、默认fallback最大5.88；迁灶主厨face恒1，防守普通弹道及部分特效暂停仍用phase墙钟，持续盾/冰/自动治疗真实因果VFX待修。应按台账P0-A/P0-B先处理，再做P1可读性，不凭跑分/空版本停止。无新手绘、无正式微信编译、无安卓/iPhone、无真实30Hz或真人反馈，不能宣称上线。此前受拒原画/截图/私库上传不重试或变相绕行。

## 5. 本轮新开发文件逐项提交回读（报告、测试及拒绝实验均与生产锁分离）
下表source锁之前及之后的独立新文本最新一次对应commit/blob；所有保存动作已逐字回读。拒绝实验不在manifest；后续QA不改变固定产品。原始媒体及原始log未上传。

|release/下相对路径|commit|blob|
|---|---|---|
|assemble-release.py|0f9c67f1a1e6932e0a3775361ca5ad211c9e966a|39e2345e9e11b464966a3463583962e750fa6f8e|
|package-audit/entries/map-art/game.js|4aa3fa3de00cc96f94cb1f1f702087f7bac367be|2ec7db82292ae5dd2377af79170515704485c59e|
|package-audit/entries/motion-art/game.js|57bcabee809ee1e0fb924eeb38016d78bfa91108|94fabc79b36232792d4fc746cc7c1b0e1a19bb5f|
|package-audit/package-audit.py|7cd3e264502e05773360152b7965fac1f7998640|f1ee17fa3619c8b0968bc22de85c9e99c5a328f8|
|package-audit/package-additions.json|b9aa87363c53e01831afdde907dfbafa2f55a727|11f547be3ba8374d9b5aa8702ccb777c8a2a7432|
|package-audit/README.md|8e8bed5182316cf3ad062fe6abe88baeac92f0c0|f8bc158658cede3607a093f8dd69de0f88f750e8|
|night-motion/night-motion.js|c11f3ec6546046607dca2cda8702a9e52c59c15e|81e7296a6a4fc5f79424300486d30be44e97f2d8|
|night-motion/r50-night-motion.py|96f5375059f1554c67027971f40715f05092884e|473df48976cb27b9cc10bdda15bee4acf81b33c9|
|night-motion/night-motion.test.js|662b8c981f10adf3bdd5748823c6cdfef8e9692b|ec9ebc112b50826a6bf81bdf3199b8af0bc9489b|
|night-motion/night-roster-check.js|a2b30d930dc730113726f1f1bb3ba1d6e673dd2d|192de3c59bc8642a651af6c01d522496d120b651|
|full-natural-release.py|0fcecbada4ba56d83ef90fceaef4e912952e3b0f|e2db4a7b709286aaacd993733d9f5b1ee45803db|
|terminal-release-qa.py|1548ef107a96aa1bfd9d5518cb9c34a1f7419794|fcff28b33c9b013112478653f1715d241bb4bb46|
|night-motion/night-motion-probe.py|e4e5c08f65fe612eda8d9497ce307ab43395d05c|947e685b9cea0492109fe160f28c48569b2c9458|
|night-motion/REPORT.md|ca4b4004ce33ef66f5b13772d6f149b032aece1b|24a9610fca4eb6bcbdea4459be4fd11e08afdddf|
|map-night-exit/map-night-exit.js|b746fa660265c14c6519a393a474677b09cbb573|99b6b3b2b758a2fe788a387cbd3b7c4791fe79ac|
|map-night-exit/r50-map-night-exit-bridge.py|9a7b12581bea841e52d7a7710e41454237753425|542bbdde719108aefe6909942e3ee8278acb6b42|
|map-night-exit/test-map-night-exit.js|a3d5341330c6a20d7d25cd4bf6ec9031d35fc767|6ccb8869e6db1958a448acf60e8dd029c8517cc9|
|night-lifecycle/night-skill-reason.js|67d43def0129210d0b0dc44f8fb4124c8f9febb8|e797dbbd0cefe1efdf21c8fa63e39ce2e7eebf43|
|night-lifecycle/night-skill-bridge.py|8f68635789da106cfb04bc6b77cf0f3d971d0ad3|bca936910d34eb0cad121b93b6bc7cee13527f09|
|night-lifecycle/night-lifecycle-model.js|b211d2997fb657f84bb726e9b122899f1d54d109|d6c86d51e6a3f133aa014c4dc4280fee4a9a9bed|
|asset-lifecycle/asset-lifecycle.js|76b2f709ace300363d3ec6f17473dccd449f91d7|3664590a59e416d69ab96006d4f5f31c78e65b8d|
|asset-lifecycle/r50-asset-lifecycle.py|3368212ddca605449ddc9fd87532d87a42bfcd46|acc9cda5d1cfb7fc4713d9b000d3ada6ec0fc1d5|
|asset-lifecycle/native-host-probe.js|24d793f9fc8892bde36a62f3a56d72afad9cea3b|e00841894367c0e96f5f9ca03b2c4c3b9462edf7|
|night-lifecycle/night-skill.test.js|1bccd4bc5f45db6fa332f8113d703506fc38d287|60dd909f9bfa1653a24aa6376d8bbb68a4ad323e|
|map-night-exit/h5-safe-area.js|3b2170883b8c2215486b005363f37fd5bdaf92ff|cee7f32203d9f4a3c476219e30d28c604c10caa3|
|map-night-exit/r50-h5-safe-area-bridge.py|7bf40c3c670a4a7b6ae00a3f04384120c62f9525|da48138d55f327f3bc3a38c8e305158aff43ba6f|
|map-night-exit/h5-safe-area.py|dd8fe76bab45f80b5634cb998df5d8a7264ebc05|12a2523e0bf35afabbbc7fe8e927a23de2c5a722|
|map-night-exit/h5-safe-dynamic.py|12e3f65355bf373e24bdf62b00bf26b8b0a18d23|6dbb5e2784e942d57c4c3327e55cf9e7e8c634d0|
|map-night-exit/native-safe-area.py|a93257bbc8000a5738a66079d89b78cb5072c41c|4c8d8f46af1d2913dd07a4f3f5bf2db149430b1e|
|night-lifecycle/REPORT.md|054393d9f5e4cb9709d5c1c6f0c4492c799be6b5|71f41cc6faf1558bf1ccc180d3c17ad19d097b54|
|night-lifecycle/night-lifecycle-browser.py|8e5eb99dbc58560bd364352186a1208d244e6a7b|6349617d9dd42c911bec69ab0a67aeff51bc9de2|
|night-lifecycle/night-skill-browser.py|0c12067846b0accc5a0865af0a29e4dce0726a7f|ad0802e3ecae755bdbb38744d6143a4501bf9943|
|manifest.json|fbe67f57c5aa903d36491851a365dde1cd46b06a|14abe5ab20c76969684976f1f9c00ef51e82f78f|
|map-night-exit/REPORT.md|b40aad90ac2672277260087ddf4cdc86bc1ce0fb|5e80c533835993b8c927d3e8115b0fc684fb4336|
|map-night-exit/night-exit-browser.py|643d38c9b7f28c8793a88d91eab1a1d287b565e1|00a1c69f39b4bb3860620b8cf56623504d64033e|
|map-night-exit/final-night-exit.py|e213126488cd6505ce2f6dc1f4608c60aef6cfac|4fc5d7761972d41a673314a71fe12259b78dbfa1|
|label-motion/label-motion.js|df54e6112bc6249c47c8f0d43431c01104c0c4b6|3ac6a9fa9eb87f7f5f60bf753b257f6abce300e9|
|label-motion/label-motion.test.js|953a72fb1938eae092ca2d7bc52e2792ed0e8ea8|2839e66cf6b0dc597dd37352741f366f28442ca9|
|label-motion/label-motion-v2.js|5c735cc23f2e7305ee8c81bbcc21b05342d53103|db3847e1f1d0bb57da85d021c821a792b76e7f52|
|label-motion/label-motion-v2.test.js|c2303aa11c1df1653d545e999f15a4d1d839f180|dbc319362d2b5322954efeca29586569f15f6094|
|label-motion/r50-label-motion-bridge.py|a3c12d52d4d30f1f0b6809a22a1f2bda91ce27d3|1e8d4e0090461fafe7081e7bf3100f5f7c028d2d|
|label-motion/label-timeline-browser.py|790ddacfdc9d3d841f746d38fa8598f80a70f0a7|5fc31793abcb8cdd675ebae548eb916c52593a6d|
|label-motion/label-timeline-v2.py|7ce2e7ebf64227bcc99a1c1ef8eaa39845721e84|9446226045c2692967a936cfd6b3aedd3596ee9d|
|label-motion/label-timeline-workshop.py|d2a7addca6827680fa0673211d5b08fa5e9120bd|b087c1860846cde52e32ec5dfc52f91b8baed93e|
|label-motion/compare-label-timeline.py|2bf3e82d3d597b9589d0f424e14329acd9638856|525c0e2f9979fdec69b6002686fc44778d741e5b|
|label-motion/label-motion-report.md|375401c4c0964d978256c162924ee0aa0ad27668|5ba81ccb4f8308099485e71e47c2178531ea5163|
|asset-lifecycle/asset-lifecycle.test.js|20ed424acdf581bd86129f7f048851dbb127a3a1|084a301986596c724ac683e5d30e6dcf379d67bb|
|asset-lifecycle/web-fault-browser.py|26dcc81b2d4595c783125b3f05a17b55e2abdfab|41732981f15802720ce552960e9e1b14d672aa23|
|asset-lifecycle/web-fault-final.py|1222d05b58c1be0ab57e9b8f0614e6d1952d6bb7|a7c86bb2c228268d6a469c9c970f50a499da37ea|
|night-lifecycle/night-skill-final.py|47e48617970a20f81b539a4a079feb3b96fc5332|32b0935c88711dd2b3e4348639133f5e9037b604|
|asset-lifecycle/FINAL-390.md|d2cce1cc924bc4d08c200f3d13e850610fc5987d|819d925f4a25ca96ffd60b2624388613cb3816a0|

另在本分支保存：
|路径（cat-kitchen-next/下）|commit|blob|
|---|---|---|
|release/run-final-core-native.py|87152709546469163841c6819ce3cedb5fd13ca7|59d5fc3b2f42559bfaefa132a5f80b0decf91e2b|
|release/asset-lifecycle/REPORT.md|d66de7c7ae5c8f3366b408b4585a20450700e36c|6d37a8797cd80261a5fdfd6bc47bb8ed362971ad|
|qa/historical-grounding-audit.py|7edaab64c9a8e9f7f440ca88bbc3b9b9f53ebac7|57a28fdc33b7a82d7312a0dff267c6cc57ca1615|
|qa/historical-grounding-report.md|f2a911c2dd4515709446b886908d9cac3dac8956|adf48a7ef24858839bbb30957feab84e68309e53|
