# Stage4 电力真实反馈 / 设施图鉴独立专项

## 源锁、参考及范围
精确只读恢复 Stage3 checkout kitchen-next-20261203/restore-git-ui-8f2ad82，经现有 build_sources 内存构成 screen2c0f778033857a213b95771c6015432c5458473b77d65f5dae780d8fe0bf6f8a、rulesa93153ecd1dfaeeec048f2a91d7c8b82a37f535b30387216c59dfeacb74f3ff5、entryaea443131420daed4d1aa162011468bc0ca17749cb7a9e0800b9f4e1d16fd69c。独立候选 screen5cbdd9a74fb08317f4e95965f5f83f5154a242bf97c37cee0975eeff2dc9b7a0、entry003b16bfc94d48167f40d7819deeaf622a9cc698d705c7cdbe43902fa02d7a3f，Rules/真实价格/余额/效果不变。本专项直接读取 R.energy、R.devices、R.maxLevel/R.build 的真实API，不重写电力、等级/设施进度、冻水轮/密封食柜规则。原件与共享生产未修改，独立适配器精确返回 module_source+换行+changed screen，不写完整HTML、原图、截图/缩略图、媒体或传输。浏览器测试仅Canvas数字文本/几何和存档hash。没有美术目视、真机或发布宣称。

此前已核实 Apple [Designing for games](https://developer.apple.com/design/human-interface-guidelines/designing-for-games.md) 和 [Game controls](https://developer.apple.com/design/human-interface-guidelines/game-controls.md)，参考清楚文字/相对层级、直接触控、常用44×44pt与低频28×28pt；本QA CSS px逻辑单位不是原生pt，不称已符合全部HIG。保留单场景、实际既有采购触区、不另加遮挡角色的窗口。

## 真实规则电量与反馈
独立真实 Chromium 320×568及390×844、DPR2、可信native touch，固定虚拟时钟仅用于规则重放，不测帧时。电力测试初态由**精确Rules公开操作合法生成**：create、calibrate新手、seat3，真实借30（50→80）、升炉2扣20（60）、建冰霜L1扣38（22），14次真实second生产4/s至78。初态 t14/能源1供、1需、有效1；fixture SHA bb4ba977bbc323614250565a14fc7f623c6bd7dd35fad608dcec73b37e6e2a27。只加入与真实选房一致的场景标记，不注入HP/钱/电，不称这是浏览器从0秒全局自然路线；加载后所有动作真实触控与真实规则时钟，无状态注入。

**原已实证不足**（两个尺寸）：真实选冰霜喷头→升级76后余额2，冰喷Lv2但供1/需2，只能供电覆盖1级；原升级提示泛化“已升级 冰霜喷头”，finance只显示供电1/2，无有效级。自然生产至t19粮22→预览发电机时原仅说明增加2供电，无当前房况转移；实际购买后HUD3/2，但无明确有效覆盖级。规则本身正确。

**修复仅显示**：
- powerCatalog.energyForecast 用真实当前房的浅复制新slots，将所选空格按真实新设施level1（或合法升级旧level+1）代入，再调用原R.energy；不改原房/槽/钱包。只对电量相关五类或实际有能源变化的项目显示预测：冰霜喷头、发电机、邻灶铜线桥、应急摇柄、焦炭滤芯。邻接等真实约束由R.energy判断；门未破/未熄火/无邻接时可以如实显示同值，不是许诺未来变化。当前时刻房况下预测，不预测下一秒熄火、门破或单个猫命中。R.energy.ice 是供电覆盖的有效总等级，不代表每一只猫当前都会被冻结。
- Stage3 同一预览drawer、原rect/尺寸/费用与按钮不变，插入短两行真实电量前→后及有效覆盖级；能源相关选择用原效果完整语句、价格及己粮/缺额继续真实。只有实际成功R.build后，反馈按真实提交后的R.energy重新读取；升级成功后同样，不采旧报价或猜数。保留现有紧急反馈优先，不靠重复弹框。
- 原finance固定346×144内现有两行分别显示供/需与有效冰喷级，实际债务/钱包和按钮保留。侧/底升级实际反馈路径均局部接入；本轮真实入口自然为右185×242侧抽屉，底部/左侧支付及旧classic房间路线未验证，不擅自声称全路径通过。

实际候选两宽同一规则/价格/状态：
|动作|真实规则结果|实际新文案/几何|
|---|---|---|
|t14升级冰霜76|Lv1→2，粮78→2，供1/需2、有效1|“已升级 冰霜喷头 · 供1/需2 · 有效冰喷1级”，13logical，宽234.02，无横压|
|打开finance|仍1/2、有效1，不花料|“供/需 1/2”14logical、宽55.24；“有效冰喷 1级”13logical宽75.84，无横压|
|t19实际产粮22、选发电机预览|未购买、现供1/需2/有效1|“供/需 1/2→3/2”宽82.37、“有效冰喷 1→2级”宽96.07，均13logical不压；原“价格 20 食材”、己粮22、建造20完整|
|实际确认付20|粮22→2，发电机L1，供3/需2、有效2|“发电机 已建造 · 供3/需2 · 有效冰喷2级”宽221.02，13logical无横压|
|再次finance|真实3/2、有效2|显示真实“有效冰喷 2级”|

320关键13logic字实测11.54Css、15logic价格13.31Css；390分别14.08/16.25Css。费用按钮geometry逐表与Stage3 baseline完全相同（预览171×50logic，320151.76×44.375 CSS、390185.25×54.17 CSS；返回76×36logic，32067.45×31.95CSS，39082.33×39.0）。本专项不扩大抽屉，未删字段或降低fontsize。**保留负例**：原side升级39logic，320仅34.61CSS高、39042.25CSS，未达主动作44参考；不改既有购买/升级热区。未测原生安全区/系统字体/超大供需值/极端窄底部及左侧采购，实际自然右侧数据不能概括所有抽屉。实际有效数字来自Rules而非推断冰弹数量/目标冻结。

## 68设施图鉴与返回
原真实UI两个尺寸从fresh标题进入“厨房图鉴”，12次实际分页按顺序完整显示68真实名称；规则无胜场/章节进度设施解锁限制，但原标题未明确。真实维修筛选→第二页→取消筛选/目录返回/进入急救药柜详情再返回均正确保持分类页2；**原真实守护灵说明页返回却变为全部页1、来猫页2打开守护灵返回又跳到来猫页1**。这不是存档或规则变化，是UI上下文重置。仅修guideOnly返回callback：先保存真实分类/devicePage/catPage/bookCats，在原go('book')后恢复；不改go/输入guard、live守护返回、不新增持久字段，不改本来已通过的筛选/详情/目录。
- 真实图鉴副标题“68 种设施 · 无需解锁 · 全部/维修”，详情“无需解锁 · 每级基础费用”。“无需解锁”准确：68种用原Rules独立新状态真实建造全部成功，不要求胜场/章节解锁；**不等于可免费或在不合法房/无空地/无己粮时建造**，购买仍由原Rules/Stage3真实报价验证。
- 两个尺寸实际重新遍历全部12页→68个真实不同名称，未观测任何 catalog 名字或副标题横压。实际普通筛选/目录/详情返回仍保留维修第二页；实际守护说明返回保留维修页2、实际来猫页2返回也保持tab和page2。所有图鉴操作完整游戏状态不变；真实返回标题。
- 仅将原book header返回、3 tabs及2 footer行按钮高度增为50logic，原卡片/内容位置不变：header [x10,y8,w63,h50]，tabs y77..127，卡top132；过滤/目录 H−110..H−60、分页 H−56..H−6，与此前卡底H−112留≥2逻辑间距。实际所有抽样book/detail目标无出界、重叠或<28CSS；常用50logic→32044.375CSS、39054.17CSS。原320header返回/分类/分页高度38.16/37.28/39.05CSS。**负例**：原图鉴分类小牌11logic→3209.76CSS/39011.92CSS，未在这轮修改；原filter/目录旧二级返回仍45/46logic，不宣称全文真机达11pt及所有操作44pt。未做像素目视/颜色/VoiceOver或真实手机刘海测试。

## 实际结果与复现
- Exact baseline 4/4路径、80/80可信native touch，保留两宽3条电力缺反馈/2条实际返回故障（测试通过表示故障复现）。独立锁定候选4/4、80/80可信touch，无page errors。
- **52/52对应完整规则状态原文SHA一致**：电力每宽9个，图鉴每宽17个（实际上下文独立于规则）。电力t19最终两宽原/新完整rawSHA fa721505bdb900fed71b7ca4a55185eb69d5da3e12695571aa6ae3d28f2799db；图鉴回标题两宽9ae5494e60ba2d5a1548021678c0d7ffdb139cb5fa77eed86eb590fb1e48b87e。真实preview/finance/upgrade目标表前后完全一致。没有任何真实规则/费用或存档状态变更。
- 独立Node原Rules实际逐68种初态建造，无 progression lock，R.energy投影68/68与真正R.build之后一致；真实升级1/2有效1、实际发电3/2有效2；真实邻接bridge增加，真实破门crank增加，charcoal仅当前状态，不假设将来。测试无规则写入（只由原Rules真实操作）、异常槽/类型拒绝。此非整局战斗所有设施语义逐项验证；冻水轮/密封柜真实规则由其他专项。
- 尚待父代理组合精确回归及Android/iPhone微信编译/真人/完整地图、帧时与实际美术审阅；不能由浏览器数值证据宣称上线。本独立目录中的图片/完整HTML不存在，日志不对外传输。

纯文本文件SHA256：
- power-catalog.js 49f05456bccd559cdb7b319cbc12c90c2462da1890698a49116c08b6df529897
- r50-power-catalog-bridge.py 2e0986b88e0e7849b5727551c415397206ac781d82d8b250302584310957739f
- power-catalog.test.js 8feaf1414f63c9d846331e2e079070a20d16a39e4f371e3e09cde64e83d29407
- power-catalog-browser.py 4eebcd5a6f73eff9ed5174ac546151845efa792dc749933133ff1fe42ac706c0
- baseline-v1.jsonl b2c27b317c0d383448f18f5eba70ff37c5fb2f495a14aaecc173baa3b445ce93
- candidate-v1.jsonl 062aaa9e109eeceba239057c74075a346b4b570d17b3873d9e5769e26e952727

workspace root: node game-stage4/power-catalog/power-catalog.test.js；PYTHONDONTWRITEBYTECODE=1 python game-stage4/power-catalog/power-catalog-browser.py --candidate --log game-stage4/power-catalog/new-run.jsonl（新日志不得覆盖）。源文件是受当前明确授权的新独立文本；本专项未写/上传媒体、完整游戏或共享生产。
