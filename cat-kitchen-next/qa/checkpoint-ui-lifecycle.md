# 《别让猫进厨房》Stage3：UI、输入与存档生命周期固定候选

## 1. 真实持久恢复（不是完整工程上传）

- 分支 `dev/kitchen-new-20261203` / `cat-kitchen-next`
- 旧独立七模块固定源码 `6a07e12ced9ef6e02be04867dce799235fec28ea`，报告 `ccd05eb0ca35a9a757f349a0d191f019ca0a3a74`，均保留。
- **本轮固定源码提交 `8f2ad824212095abf8780840f2654e4f2e193ea2`**，manifest blob `1aec0181f8898df5e6d2b63fc62b3eefc377dc1d`。
- R50 所有者原始包 SHA256 `7b7f33ebc7a07751d73c0da9e4df0ccc5f40aa4b6914ffa9880a93727081c12f` 仍保留，原screen/rules未修改。不是找回遗失RB12原字节、不是完整独立发行包。
- 本轮从上述固定GitHub commit独立读取71个此前已保存的新源码/测试文件，写入新隔离恢复目录（295,023 bytes），实际执行严格组装。旧38文件除前轮已记录的door test import修正外逐字一致。所有manifest需要的源码/适配器哈希匹配；H5原45条内嵌媒体URI逐条完全一致。未上传R50、素材、完整嵌入入口、截图、私密凭据或旧被拒材料。
- 只改独立开发分支。回滚直接选上一个固定七模块commit即可。原R50需由所有者合法持有；远端仅新开发模块与测试。

从固定开发checkout（有 Python3、Node.js）恢复：
```sh
python -B cat-kitchen-next/ui/assemble-ui.py --base /path/to/R50 --checkout cat-kitchen-next --ui cat-kitchen-next/ui
node cat-kitchen-next/combat/receipt/run-original-core.js /path/to/R50 cat-kitchen-next
```
第一条构建只在内存，输出核验摘要；`build_sources(root,checkout,ui)` 另返回内存中的screen、rules、host、native源码，未生成或发布微信包。唯一基线、源hash、重叠编辑检查、显式host link哈希、JS语法及45媒体校验均包含在组装器。实际浏览器QA需要本地所有者R50、测试历史及Chromium/harness安排，不能声称公共仓库可独立直接运行游戏。

|最终精确结果|SHA256|
|---|---|
|screen|2c0f778033857a213b95771c6015432c5458473b77d65f5dae780d8fe0bf6f8a|
|rules（与上一固定候选逐字相同）|a93153ecd1dfaeeec048f2a91d7c8b82a37f535b30387216c59dfeacb74f3ff5|
|entry (17431899 bytes)|aea443131420daed4d1aa162011468bc0ca17749cb7a9e0800b9f4e1d16fd69c|
|H5 host|b585f11cef74da3e4767d6585b75e080b21ab044b1d759c24c4efa1500cf92b6|
|内存组装 native game.js|5c7c3a1a6a89bcd8fdcad10f367f4e7b7acbfe255d7c9a1c916e738bdacc699c|

## 2. 实际缺陷、对照和修复

- **采购及资源信息**：原实际side卡缺用途，低粮仅显示“差9”失真实价格，点击立刻扣费。新的同抽屉预览展示当前规则完整用途、真实报价、己方余额、缺额；不足仍可预览，明确“建造 N”才付费，不增加游戏暂停/模态。真实32粮修门后余额18、喷水器27/缺9，在恢复到足额后合法支付，泥刀等组合用途完整。68设施报价/用途逐项真实API纯测试通过（不冒称全68实机购买）。两尺寸6/6实际独立v2、70可信触摸，各6最终完整存档与原路径SHA相等；最终390采购+危险2/2、27触摸，仍相等。实际320主要确认151.76×44.38 CSS、返回67.45×31.95；部分旧列表卡37.28高、分类文字及bottom drawer（本次两宽实际8格均side）仍非完整触控/目视验收。战斗HUD关键数值13→15逻辑字号；320测13.31 CSS，难度/导航13逻辑约11.54 CSS，资源/门/主厨触区29→32逻辑；城市总览finance真实hit65×54逻辑，原有重叠消除。真实门0/90和主厨20/65以形态和数值示警，供/用1/0真实。未改变sceneTop/地图画质、资源数值。
- **输入保护**：双尺寸真实复现旧分类按钮扣27、取消回收后旧确认误返13并删设备、3.5逻辑点边界短滑误扣27。旧动作表执行后失效，非地图pan的触点需实际同目标、同界面上下文、未越界；保留原地图判定与合法长按160ms。独立前后六项实误触消除，最终锁定两宽2/2、38可信触摸；同帧旧卡、旧报价、短滑仍粮50，真实两次确认只扣27一次→23；取消后旧回收不删，重新合法双点只返13一次→36。无经济改动。
- **己灶与巡览**：原“回房”从盟灶返回错房。现回真实己灶，“全览”保留，局部下一次回总图聚焦己灶；原导航间隙触摸穿透地图导致意外入房，改原三控互斥接触范围（44逻辑高），无追加控件；真实格选择保持。独立两宽4/4、110前后可信触摸；最终390 classic+真实迁灶2/2、31触摸、源房0到新3，第0秒扣12、源余额38、第5秒到达HP59，历史四个采样关键规则完全相同。非完整真机safe-area验收。
- **密集战斗牌**：同规则生成合法6/12猫和危急门边缘，自然模型历史作为真实浏览器存档入口，不称这些都是从标题自然实玩全局。两尺寸42/42真实Canvas视图：标签之间相交面积总2862.38→0；与实际完整绘制框的保守合计：猫66646.47→0，门4394.76→0，主厨5756.11→0；全目标86787.56→2214.05，残留五个十二猫首领牌与完整设备外框的交叠，含透明外框，不能称像素遮挡。320十二猫focus3926.5→465.03，390十二focus3106.5→0；两宽危急门实值4/90未隐藏，群聚真实可见数、屏外数、等级范围、总耐久。最终320十二猫、390危急六猫14/14实际场景、16触摸、投影/保存规则一致、92个板内文字fits；实体交互目标未动。真实负面：320移动猫根y约2.52px的RAF差导致一牌横变42/竖20.52px，标签连续性未达；牌10逻辑字缩320约8.9CSS，也未达11pt参考。不是目视美术通过。
- **设置音效**：首次仅静音后重启原本错误显示“继续选房”并跳准备；现仅保存过真实确认大厅才续接，首设静音保留且正常开始。双宽独立各21次可信触摸，最终双宽2/2各25次；真实首购27、取消预览不扣费不播放，明确购买才发cue。实际HTMLMediaElement播放方法/Promise观测：原合法施工后暂停仍paused:false；现在9个对象同步暂停归零，静音/退出停止，恢复无旧cue重播，新合法施工才发声；最终真实购买存档同基线。未声称真人听感。
- **异常存档及夜访**：原截断JSON会静默覆盖，record:null与cats:null引发实际入口/继续异常，模拟quota写入失败无提示。新保护保持异常原始字节，只开明确提示的临时不写入会话；读取失败同样禁止覆写，写失败明确提示且可重试，并不是自动修复损坏原档。历史合法模型66/66及R2可迁移字段保留；两尺寸独立10/10真实路径。实际夜访取食提交4.176秒，基线持久数据仍4.000秒、food0/looted false；基线正常硬刷新已能通过hide保存，不能说每次必丢。新在真取食提交当刻即保存food1/looted true；实际刷新续接撤离、再刷新仍1胜/1点心。最终3/3代表路径（320截断/真实quota故障模拟，390真实取食续接）通过。写前状态/规则不变，正式微信未验证。
- **终局HUD**：上轮真实失守后仍显示下一波及暂停/总图，错误暗示可操作；现改成真实结算状态、用时/HP，并提示不需继续操作，原末次攻击时序和输入窗不动。独立双宽真实规则历史胜败2/2，最终恢复组合双宽4/4实际胜败、12可信触摸，状态/真实保存与历史规则期待一致。胜利投射80ms、效果304ms、结算576ms；失败实际击中主厨效果240ms、结算736ms；分别17/31次结算前FX绘制。这些是加速虚拟绘制时间，不是帧频。

## 3. 固定远端恢复后的完整验证

最终重建入口 `aea443131420daed4d1aa162011468bc0ca17749cb7a9e0800b9f4e1d16fd69c`：
- 新全量实际浏览器自然防守局 **320新手 t65胜，27/27可信触摸；390标准 t98胜，37/37可信触摸**，未注入结果。两尺寸都验证首次真实报价27、粮50→23、教学完成、t15暂停后真实返回标题、重载、续局，结束后一次胜利/一局记录，返回标题再次重载字节不变；零页面错误。最终两局保存SHA与上一固定版本完整自然局分别精确相同：
  - 320 `7ddfc015e1e6c17695613e9dd4cd896fcc9581ea7a6d2e3e14a8daa2fae9111b`
  - 390 `6dc0997f0da6e42635bcc18edde6c9a331662d9f17447c182fa8c562215c0d90`
- 上述双宽四个合法历史胜败实际入口规则模型对照4/4全通过。原规则43/43核心回归通过。新旧模块node suite 45/45 +单独scout实际路径测试通过（第一次汇总scout因新恢复目录相对路径默认不适用报MODULE_NOT_FOUND，明确传所有者原R50绝对路径后通过，未修改产品），另16输入断言、33门叶断言、教程模型、68报价验证。最终组成rules与上轮SHA相同。
- 从独立恢复源实际生成native game.js哈希后，Node VM模拟wx音频与存储两个接口测试均PASS：停止2已用音频context，不额外创建；损坏原始保存保护、错误重试、读取异常阻止写入、真正空存档可写。非SDK/真机。
- 专项最终复验记录为同一固定入口/源hash，而非另一个候选；城市/迁灶、终局、购买、旧触点、音频、夜访、密集标签各有独立针对性路线。并非全27图/全部猫/所有模式和所有布局的组合证明。

本地数字日志hash供复现辨识（**仅报告和测试源码已上传，原始日志、图片、媒体并未上传**）：
- 完整自然局 `1e126d8f9c42ff2728cd3dbe77dd2cba8f738d62bb7472676e9ca49308bf57db`
- 双宽终局4例 `fae83b762af934a7a4f9cf30051636808139f8c7fc25f74c6b8700af0a3eab01`
- 输入组合 `3f6ac5854953ffb15517f7db1f7a7cf38648608c4457e99debf8cd1a12b64f41`
- 音频组合 `72e28b05a64177235eaae85b68607e79dde06e00eb2a1696713e91ff4725d690`
- 存档组合 `de3cbfc2415689c56a23c25751630638206636a7e8d7e74962c8b27e95d59517`
- 己灶组合 `148d06940a50cda69f02223a55c1c95abb12bdcfa8d4e7733712adfb5b8139c8`
- 密集标签组合 `faa3d31e66d6f73398d0a1e20b462ff7500b367558c1965aba41233881be1b9b`
- 采购组合 `45f05af4658f98c84f74d943101d8693aa4704a1702930745eab64239a6cf7c0`

## 4. 参考和上线限制

核对 [Apple designing for games](https://developer.apple.com/design/human-interface-guidelines/designing-for-games.md)、[game controls](https://developer.apple.com/design/human-interface-guidelines/game-controls.md)，以直接操作、触控约44点/次要28点、重要状态形态和文字、安全区为参考而非盲目满足单一数值；具体实际目标见专项报告。有的次控和小字未满足。用户提供的[网易游戏UI反馈设计存档](https://github.com/Tugoukezhang/ziliao/blob/main/output/netease/articles/ca_120.md) 已核实文本blob `8b32dd5ac24f68f01064583b3ca07c2b3a954d83`，原站与存档插图未核实。应用信息重要程度/打断度原则：价格同抽屉、非必要不弹窗、成功合法行动才发音、异常持久性警示保持。未复制商业游戏资产。

本轮固定DPR2，没有降分辨率，45媒体不变，真实触摸及状态数值仅能证明逻辑与几何，不替代屏幕目视。当前可作为可靠开发候选，**不宣称上线**：主要不足为原始新手绘连续帧/猫爪语义接触、标签动画连贯性和字体（上述具体残余）、真实手机安全区/性能分布/真实音效体验、原生微信正式编译及安卓/iPhone、人试玩；底部抽屉及其实际全设备矩阵未覆盖。需要附原画真实输入并按允许方式接入，不能为完成清单绕过此前拒绝的媒体写入/传输。现有11GB可用工作空间，但本轮源恢复以GitHub为准。

## 5. 已逐项远端提交并确切回读的新文件

以下为独立新代码、测试和文字结果路径（重名测试扩展保留历史commit）；均在开发分支。模块源码固定于第1节。后续文件仅QA，不改变该产品manifest。

|路径（ui/下）|commit|blob|
|---|---|---|
|camera-touch/camera-touch.js|226f9a90ff505cabe027875b1b6b6a38ce09f650|6a84edecdd8bd4a6aa3796d5fc020c18643546e5|
|camera-touch/r50-camera-touch.py|9bb094e886a9bffe0776730ebe08f72222e7cda9|3f25a593ec276e0588b05f9052ee7d8a810f58cc|
|camera-touch/camera-touch.test.js|456f8e1c9838928360fa23e72d3ab1c72fe322e6|769705d49f4471852dc331868af5ab98c88a1c00|
|camera-touch/camera-probe.py|ced04d1829c1dee44917306fd5608e2409e1783a|508fd6251fa9d050bba601b701ae9e2a92d69e85|
|settled-hud/settled-hud.js|3fca590076d2300b1b398268e33e6c498b9d14ae|a3fb1b6f327fe83cd9adaccbc60d957cc9b3adbc|
|settled-hud/r50-settled-hud.py|79241bbbb8b758d5fca9daa70f52f26c0122354b|d9a6c754b5d3b4f3f814197685acdd213c0a181c|
|settled-hud/settled-hud.test.js|c508784ab72cddc82346ab9001138e67b920c54c|0f06c68576d8607c8acec217598accc924c70928|
|settled-only.json|335bb261a2a60b4729edb461aefce373cfdcfd62|aa37ab51cfe8bd4e706944819cad9363342a3167|
|terminal-ui-qa.py|1ea4036d0483ee23d82a40bbeaf100ddbf80fb05|0ce2c0b5181c212b4328629eabf30447ae278e86|
|settled-hud/QA.md|274b8afad58e2f64ec53eee4e75ffaadf9d8ccb1|197a3a735e055c423167c87df79f7ca9dc3b3cd1|
|camera-touch/REPORT.md|d3f2cb4a2f7d668cfce38c3caa41ae35a3d8fc94|954701894c06ea87b2437da5bc3a811363418747|
|settings-audio/audio-lifecycle.js|ff2bbda8607692e47cd3cffcbcde0b920e0f6326|029a196e7fd91bd04cc5bd172cfb9dcfe5ba332e|
|settings-audio/r50-audio-adapter.py|cd04e76f0926604df358bad4609d24b4fed9b7be|6faa24f8945312f6394f6cebcf09e13d570eb435|
|settings-audio/audio-lifecycle.test.js|56b9f477991f19cef0215442c131e454705f2c91|fc1ecc02cdfc903337db22472216973b3650bf77|
|settings-audio/audio-browser.py|228c29288e28801c97a7f243b2db9da1a6a5753a|52161a562a422181c8a995f2e0edbe1e9f3cf3b6|
|settings-audio/native-audio-test.js|82184d1970c6fd0058a7fd9b296c77e5bbced28d|648df24122c5e44e4f35573b125604e52646adda|
|settings-audio/REPORT.md|4f519acf984f9c95de4b4203a6bbb0b6251fb900|b17d6ec98f5d422ddda2e447fad233f31b0600a4|
|input-guard/input-guard.js|720d9435bd3335c2c6348c3f976a4b69678bb699|24ebe6247c19c2acd56cfabda486c802d1341fbd|
|input-guard/input-guard-adapter.py|69b58f3ce9a218397b10db43e252a7f95b6c0804|cfb35cf72271acab614d7e6f4f697d85821353f8|
|input-guard/guard-unit.js|12cb2d93a68ec89cb4b3e349350ca66807427d02|0ddab4861f8c128375f885d7722689b51f436757|
|input-guard/guard-actual.py|200d5ad73a019b711d2a83a34a698365aed92829|a0a7a94618faed6816d44f529ba33bce130bbd25|
|input-guard/README.md|5ee478de7360e206614bc6b0d09be33e04157cc2|d9a462d5d662accd563d3626fc7f38bb9f9a9564|
|save-night/save-night.js|53e29410c8921a8471a9ff0629c08ea71adfc59c|cc0829581162a451bab7f2b06313feb8dcda5f8e|
|save-night/r50-save-night-bridge.py|7580f2729b68fb325e5b653b3b5015b5d2531914|6d99903eed0f40012ad71a135384e4e311c14333|
|save-night/save-night.test.js|ff97e138e48b201a34784d1d1ce7a7a6854f2e88|e16bb0ade7aef824f93d2f8a1a246c0e9dc5d356|
|save-night/save-night-browser.py|85048c7bd0feb822ce403a2bbc3b36b045a6c063|c066f899e3636023ddc30016f1a549019c13c5eb|
|combat-labels/combat-labels.js|896852f6ee00067577d1f962cec17a10a6951aeb|646ba8f88a85ca2d118d32f08c77419131c5eb2d|
|combat-labels/r50-label-bridge.py|dd9105f956ff63ef0c62d907c927cd97442afdc0|a56d087cfb66f3046464866b3219d7ee173225d7|
|combat-labels/combat-labels.test.js|7f4597d12763dd9cf499b48c4c919dad52a016fe|a9572b1917be088f100ed3a2e067c4e7110e6345|
|combat-labels/combat-label-browser.py|607919dc7b17e44eb84f0ca44fbb4f3f938af947|93cb1962375eeb44dbd0bfa49548f2a70f7f75d5|
|combat-labels/legal-label-fixtures.js|8465bd8fea9fa0fbecd54b36b27f9ca1aafde654|de3ade5b99c59ae47ed3f33ad09250143a97f559|
|commerce-hud/commerce-hud.js|1c835f93608982d581c877f8ddb5f1ec3f43cfeb|7b43ca083996bf408edf5725feb1a340d3674ffb|
|commerce-hud/r50-commerce-hud-bridge.py|19ce35d2e7d51a29b1137e80a4caa94cd6cd373b|375df2af15b32d7a3aba453f9331516a7db5a47a|
|commerce-hud/commerce-hud.test.js|009f40961f64b1fb9a191f9caa4620bc21dd03be|d2a44fcdc7ea6ff0f97b9930d6595c43730e0154|
|commerce-hud/commerce-hud-browser.py|8823a338754061559192b8f8f030e48cef8b9dbf|1326f82b297853f1b87e0a88f97da961ce1b9092|
|combat-labels/combat-label-report.md|bc95bfdda98b019e7a99e7293fef83daee82d57f|de6738ab9565616e02825d5d91d7cb6066d20885|
|combat-labels/compare-labels.py|b23990ebc910de8b97b5a2235e1bf98f0f3bc668|6a0fcee769874a4168a42c1e005d02d8ede6c496|
|input-guard/guard-integrated.py|47569384b8ca7ec5906a1e522b25b3cb80bc1da2|064c8809cfc7ec17cd0d9f102d232b8bc8651b6d|
|settings-audio/combined-audio-browser.py|f80c1fa4f3c0153730555f67cf5f771ed5ba12ab|ebc85c8029f53398096eb8c63ecbc3231ed5ef28|
|save-night/native-storage-mock.js|a0fc5ea66cce245ec36ab3b19f3bdc5a5e03f45c|6fee3ab12a0edc21d16de487cfad67f07c558eb2|
|save-night/legacy-migration-model.js|b7caf07fb4b8922123f06ae0e90efbe021b9bfcf|8e68db9af8bf96f6fe76304889ef8b24f8d3fad8|
|save-night/save-night-final.py|dd6b887324af9e0e048de19f5532d276eca2d8bd|4dd58944f353d0126b9bf215aa9e3593f99dce0f|
|save-night/save-night-browser.py|772e1444a31e5ef176eacaf754b661f091d03223|43c7b676bc2cbc1d9c6387b2516032f14b9bb613|
|camera-touch/camera-final-probe.py|6e8569c4c91745b15e4593920e5d762bf1008c66|58be337b8f45e935a955b038adb23263c7002e3f|
|combat-labels/combat-label-final.py|1d11bb2204be8a0c072c77a0bd75fe4572b6ca8d|3021217ab99c25d5fea953309c5a55f68a648ebd|
|commerce-hud/commerce-hud-browser-v2.py|0d5ad72ddfcb0d1ab0ed0f59484212d194691f77|7271b4fed118b3dde39e1d3ff8f84294c209bd62|
|commerce-hud/commerce-hud-final-390.py|64708664b988d66dd551dd57c8191bfcca1bc274|efdf38a79fe28d87d726cc213c5aa4931974f9ad|
|settings-audio/COMBINED-FINAL-QA.md|caea607faa8da88b49bf648f933515f567187221|14758042b91e46c2af244aa4aec764c24e872064|
|save-night/REPORT.md|1611f78007987199fdaec37c1da40b3c4568158f|20437b5e230546122b93c1e7e5c5f71a96eee132|
|combat-labels/combat-label-final-report.md|f86f1466be20d27db308f6be9bad0b694787fb85|94e0ce8d7f678c7c283eee1c15d5f17e591e961c|
|commerce-hud/QA-COMMERCE-HUD.md|ce47d6d81d4d74d937724869ebc0780cdf5427eb|538a8f045f57a00dd32d872ef9d857ec45a7e61b|
|full-natural-ui.py|844ad1873879bd290c84f9f37f916c6d61e93e9d|04f6b71e2ee72cf61a285038e3b921a1b9f5424b|
