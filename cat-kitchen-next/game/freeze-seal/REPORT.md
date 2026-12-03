# Stage4 冻水轮分射返粮／密封柜Lv6真实上限

独立 freeze-seal 规则补充，固定 Stage3 8f2ad824… 源。原始 R50、所有既有素材不写入；没有完整 HTML 保存、截图/媒体输出或上传。本专项没有改攻击、HP、伤害、冻结持续、敌人数量、供能算法、目标顺序、胜败条件、旧存档数值或 screen 源。

|精确组件|SHA256|
|--|--|
|Stage3 screen|2c0f778033857a213b95771c6015432c5458473b77d65f5dae780d8fe0bf6f8a|
|Stage3 rules|a93153ecd1dfaeeec048f2a91d7c8b82a37f535b30387216c59dfeacb74f3ff5|
|Stage3 entry|aea443131420daed4d1aa162011468bc0ca17749cb7a9e0800b9f4e1d16fd69c|
|独立新版 rules|7537a8f6e987cffa7710d91b419e00c2a67ee67d83ffef019a06b5672eff7de9|
|独立新版 entry|965eb4b28d310e12c7bb55da59503129046c2b1d0bb31587a5c7ef462af90eb6|

## 根因及最小修改

1. 原 effectText('dynamo') 称满供电冰喷命中冻结返2×级食材；trailVolley 聚焦已按物理冰喷向多真实目标分射，但 second 原冻结分支比较的是 **单个目标获分配的 ice===全房总冰等级**。两台Lv1充分供能分射到两只真实来客，每只实冻但均不能返。这不是改伤害/新增资源通道，而是对现有供能与真实冻结返粮合同修正，仅新开局。
2. 新 freezeRuleVersion:1 只由 create/newKitchen 创建；restore(raw) 若原始无此字段必须删除 base 默认字段，不把旧进行中/旧待入座档偷偷迁移新行为。已标记/未知显式值保留；仅严格等于1、focused 分射才用新条件，传统/旧档原判定不改。
3. 分射时同一拍计算每房 energy(r).ice===need>0 的快照。不得在同拍之后门破、应急摇柄、熄炉状态变化后重算出“追溯满供”。保留既有 !miss、非免控、真实正 ice、周期 t%4===0、实际存活判断；每符合真实目标一次原本的2×冻水轮等级。死猫复苏前未被真正冻结不返；不在普通水伤/守护霜息/已等待拍凭空返粮，不按设施数量重复返同一目标。实际冰伤和控制时长由原规则决定。
4. 原密封柜偷粮已是 max(0,8−2*levels(safe))，所以Lv4总有效防盗8、Lv5及Lv6不会加至10或12。单件柜≥5才锁汤锅，不能用不同柜总等级假锁。只修效果文案，不改柜价、升级上限或数值，无须新规则标记。
   - 新分射新档：全房冰喷满供，冻住每个存活来客返 N 食材。
   - 旧分射档：旧局：冰喷满供全投单猫，冻结存活返 N 食材。
   - 传统：满供电冻住存活来客，返 N 食材。
   - Lv5：防盗上限 8 食材 · 单台5级锁汤锅；Lv6：防盗上限 8 食材 · 锁汤锅（6级不增防盗）。

新模块 freeze-seal.js 和 r50-freeze-seal-adapter.js 的 applyFreezeSeal(old,source) 为 exact rules adapter（prefix=source），只短源锚点，无原始整段源码。可精确逆向恢复Stage3 rules，拒绝再次接入或不同 source hash。

## 真实规则模型（明确受控 vs 自然）

单测7/7；model-results-v2.json 9组固定受控：由实际 R.create / trailCalibrate / lobby route / Rules.finance / Rules.second / Rules.build，19个合法秒积足 118粮实际购买两冰76、电机20、冻水轮22；受控同房抵达来客取自对应合法 opening 选项的**实际自然t30模板**，没有赋值敌HP。专用低HP真实来客来自连续真实冰伤历史降到2，不人工减血。

|真实受控条件|旧规则结果/新版相对旧规则粮差|
|--|--|
|两冰Lv1全供2分两猫，t19→20|两实冻且生存，28→26、stun1，各真实格0/1，旧返0仅炉产2；新返4，总6|
|两冰全供集中一猫|仍一次返2；差0|
|只供1且需2|真冻1但不满供，差0|
|锅盖免控＋正常来客|只有真的冻住另一猫返2，差+2|
|t24真闪避＋正常来客|只有实际冻结存活者返2，差+2|
|实际前史冰伤降到2，再被真冰杀死＋另一猫|击退者不返；另一猫返2，差+2|
|非冻结拍|差0|
|分射时供1；该拍门6被真实击破，摇柄随后供2|仍不追溯补发，差0（实际证据 before ice1→after ice2）|
|传统旧分配|旧条件下两活冻返4不变，差0|

所有9组旧 raw 分支恢复后字段仍缺、完整逐拍状态与 Stage3 相同；新档只有 marker 和预期粮差，真实 shot receipts、target HP/stun 和 room/攻击顺序相同（contact 的 room food 快照如已真正返粮应变化）。标记1复开保持；未知显式2保持但不启用新逻辑。额外较旧合法 source room-defense/r3/r4/r37/r49/R50 各 map0/9/18、真实31秒历史之后恢复并续5秒，共90 paired states exact；原既有 R50 43/43 rule tests in-memory 通过。

合理独立策略：基础喷水、前期升炉、防守优先合法重建和守护，有余粮建两冰、电机、冻水轮；两个预先选择的 seed 101、758329（第二种独立 seed，不夸称统计级盲测），map0/9/18×standard/advanced 共12路径：旧 replay 1394每秒完整状态严格一致；新自然12路径实际172个满供真冻结存活事件。两组自然 policy 都得到12胜，非真人试玩、非全27地图、不改规则保胜。

密封柜实际经济：起始合法借30、实际升级炉、喷水/维修保护，合法购买 safe1..6，Lv6在t68到达（真实价格399总计，未填钱包）。通过实际开局自然口袋猫模板控制到场，正常t%3触发，Lv0..6实际被偷8/6/4/2/0/0/0。Lv4实际尝汤猫被喷水后HP18→26（真恢复8），Lv5/6仍HP18未取汤；旧/新整个模型数值相同。只文案因证伪而改。

## 真实入口双宽（独立候选）

Chrome 原生触摸、实际 Canvas文字/规则回执/本地存档只读；没有屏幕截图、像素输出或视觉人眼审查。受控加载是上述合法 model 购买历史/来客模板（无局内注入）；fresh 两宽是完全空档实际设置/确认/选房。

|用例|320×568|390×844|
|--|--|--|
|原 baseline controlled旧t19，实际继续→设施|实际旧全文本，t20两实冻，raw粮2|同左|
|原 baseline safe6 实际打开设施详情|显示防盗12|同左|
|候选 fresh真实开始→追香→标准→选房→入座|保存 marker1|保存 marker1|
|候选 controlled旧 raw 继续|原 marker缺仍缺，旧文案真实，t20粮2|同左|
|候选 controlled marked 真继续|marker1，真实两冰、两猫HP26/stun1，t20粮6，真实新文案|同左|
|候选 safe6 真详情|实际Lv6文案上限8/6级不增防盗|同左|

原 before 4/4实际探测成功并保留真实错误表现；after 8/8 全通过，0 page errors；未写真实用户档、没有人为帧/文字冒充真实原生点击。完成仅独立候选，不冒称最终Stage4合并验收；最终锁定将执行一宽3例代表。未完成正式微信编译、Android/iPhone真机或真人手感验收。

## 证据SHA256
- freeze-seal.js f72c6d6b1bbbe6818a3c04208e3e1c1a7fa2804f878b8b745617c81ed0204d07
- r50-freeze-seal-adapter.js cc3b9a1253c2a75c7618387ad7e2e4c611082a686c5a58fd2c041220ad2b4f5b
- freeze-seal.test.js 6bf81e312604b9abb7810937cb1c59aa50ddcc5397227302a82fb74671d912e6
- freeze-seal-model.js 664a3e55bec0ca23f2aea7564179d3ca38fb2cb4032a3f3dc9506ae1993253dd
- model-results-v2.json 8c8a95fdbd64bfe4d1f9570fd48ff7ccc4b2325591bb8ceab19de47fb7bd1793
- unit-results-v2.txt 3e20e7bd23ec50a61c82556b52d0e2a70e3e12689aa7bb91f8369fc7fbdcb816
- browser-before-v1.jsonl e1c8cbb4790cd3f5b15c3625b56686858a8e5ad3247bc9d500a7a09ee8742662
- browser-after-v1.jsonl 495e6c34a867bce9a650ca9fca66612ab80a9af6f28ef26559b46f5758275616
- freeze-seal-browser.py（含 final CLI）5b4eb99697cb84560e6b48c3debc2a0b943dc7069cad11f43017c8ccd2836d7d
- freeze-seal-final.py 094f6e74b3b98190424c9df63970d39eb0dcdcf5ff18eed59be91a60542ac688

## 最终 Stage4 锁真实代表复验（3/3）

远端锁 22c99c9267d043e42122bd2dd0c0fe1eedca6ef6。本地 exact composer 五哈希匹配，45个既有媒体 URI 仍完全相同；受控初态与先前合法模型相同。只做390×844代表：
- 旧 marker 缺失仍缺，真实继续/设施说明/下一拍，两冰真冻结，实际 stored food2。
- 新 marker=1，真实继续/设施说明/下一拍，两冰真冻结，两猫各HP26/stun1，实际 stored food6。
- 真进入合法Lv6密封柜详情，显示防盗上限8和6级不增防盗（非12）。
- 3/3通过，0 page errors，8次实际可信原生触摸。独立候选双宽fresh marker 和双宽before/after先前证据均保留。

|最终组件|SHA256|
|--|--|
|screen|7cee8b97974abf0dd0cbe8860ad717c090483c688ba29a4fd380e1e0feacd3bd|
|rules|7537a8f6e987cffa7710d91b419e00c2a67ee67d83ffef019a06b5672eff7de9|
|entry|8b90c281626eb13c356b8fe900c8aec272e1e6a45588e47420518321fcd1f639|
|H5 host|70d902fdb745b0a5f9c6cdb092fca52fe9e0f4ef49479030eb92c3bcef203fe8|
|native|85e25247a37aec1f8192cada95454fbfa60b1cf58ac8bcedd0dd4c235812e881|

browser-final-r1.jsonl SHA256 693419c405c3c273b001917cf478e995ccb729130b2493cab939f802e67e6931。没有另作产品更改、媒体/图片写入/输出，亦非微信真机验收。
