# Stage11 / aid-extra — 真实援建泥刀额外修门

## 锁源和独立候选

Stage10远端 `d6ddd4d12953d683f4c15a5268f8908b4ba0aec9`。原件和各层适配器仅在内存重组，不写原文件、完整HTML、游戏素材、图像，也无远端写入。新增观察者及已有表现层连接。没有改任何费用、等级、生命、耐久、伤害、修复量、游戏规则顺序、经济、存档格式或计时规则。

|组成|Stage10 SHA256|本独立候选 SHA256|
|---|---|---|
|screen|75e192607a29e953570ecad333a9190b51198891e5beb634abe1eada147fc897|73325bc255c288b5fd46134a8bbb31e02a846598329fe4e2429466a7f55679af|
|rules|8e91bde3ddbf76029493b14f2ae2b2e43501c01295b762400313e3a6fe25a941|88b0e47681bc1f5d2891a47f58ff549493d87c6a1242a953bacf548cf2f8e3a6|
|entry|f45888803818722096dc8c1c2448a355921f687db8c328ce05803ea94dc62981|af1fa0418d852233f838c148ae8ebfd44d518baa5c95903d5dd71fbdff49c09a|
|host|4fce83a029913d0f824338d9fc5f769b606e49121b5670a50560d56d1aea41b2|不变|
|native|ed54f25576af07ec35a46275db41c72c14101bba7efe4b987411aaa5c14e7fa9|不变|

## 已实证缺口、实际因果与最小修复

原 `Rules.build(s,i,j,type)` 成功付费后，仅队友房房门完好（非0）会依**施工前**现有泥刀总等级增加门耐久，封顶90，再安装/升级设施。自动修门/治疗已有Stage8 `repairResultMeta`，但手动援建交易没有真实修门收据/源/目标提示，只看到购买费与原房门数值改变。

新规则适配仅：
1. 在 `build` 签名加可选最后参数 `visual`，已有调用语义完全不变。
2. 成功扣费之后、原使门耐久发生变化之前，`begin` 用防御性 try 捕获合法的施工前已有泥刀数组（slot/type/level，逐对象与数组冻结）、房间、实际施工格、前后等级、真实费用、原门耐久。没有 callback、己房、零/满耐久、无已装泥刀则无 pending。
3. 原交易完整成功（现有 `r.slots[j]=next` 后）才 `complete`；有真实正 gain 才发布 `manualAidResultMeta`，不可变纯值；异常、throwing getter/observer 不能中断或滚回交易。未添加任何游戏状态字段；没有把推测公式当结果，实际 cap 以后差额是 `after - before`。

screen 显式向三个现有装置升级路径、场景首次建造 delegate 传入 observer；教程完成判定不变。复用 Stage8 现有 `genShot.repairResultMeta`、`repairFeedback`、世界坐标 gate/cell、Stage7 活动时钟，无新粒子或美术。唯一实际源安装才画小源圈，多来源只显示真实目标，不假造一台独立设备施力。手动已提交收据 stage='manual-aid' 与自动机制区分；同房同秒手动收据按既有 helper 分组，不重复原主购买提示。暂停不跑活动时间，退出/重入清理表现。

## 实际 H5 真触摸前后（模拟设备，不是真机/真人）

新护送 / 老普通两自然历史：地图0，己房2，盟友3；真实 Rule API 入座、融资、援建泥刀、己房喷水器，按正常收入升级与盾，运行真实83拍。未注入猫、HP、耐久、钱包、时间，UI mode/场景元数据明确设置；实际浏览器只在首次加载合法历史，后无状态注入。旧历史由原 R50 API 产生再由当前 restore，缺 `freezeRuleVersion` 始终缺失。分别320×568和390×844。

实际触摸：继续守厨房→总图→全览→选真实邻灶3→slot0→升级46。原Stage10两宽均真实门78→82，泥刀1→2，己粮71→25，但无手动收据、无修门/源标识。首轮测试忘了按真实「全览」，尝试触摸视口外房间失败；`before.jsonl` 留存，不误称产品故障。通过真实全览后 `before-v2.jsonl` 两宽2/2。候选 `after.jsonl` 两宽2/2无页面错误，实际同一扣费/修门结果。

候选两宽各收到一次冻结收据 `t=83; room=sourceRoom=targetRoom=3; target=door; mechanism=trowel; stage=manual-aid; before=78; after=82; gain=4; paidFood=46; constructionSlot=0; fromLevel=1; toLevel=2; sourceSlots=[{slot:0,type:trowel,level:1}]`。**不是**完成升级后的Lv2误报。实际绘制记录：

|可见位置（360逻辑宽）|320|390|
|---|---|---|
|gate实际target|72.362, 516.203|72.362, 639.949|
|slot0实际source|124.824, 299.286|124.824, 349.307|
|年龄|0.094117647|0.094117647|

两处真实世界坐标由当前地图 gate/cell 计算，实际绘制点对应；交易后抽屉关闭（tray空）未遮挡，原购买文本「已升级 援建泥刀」仍存在。600ms暂停前后活动时间、源/目标 cue、游戏状态完全一致；实际保存回标题→继续，同一游戏存档不重复表现。独立日志是实际标题重入，不是硬刷新；最终组合短 runner 会另做硬刷新。完整原存档哈希恰等于Stage10、独立模型：
- 新历史 3984262a7c4ca30d225aeefa6392f9df515587abff5b12a43c3680baa997ed9d；
- 老历史 ef2d93958d5e4a18f7577890fe4576b4e9c9c5b57aa2719ae619f3f457b1e290。

## 真实 Rules API 模型与异常观察者

12实际合法历史交易，48完整状态比较：原版对照、新版无观察者、收集、故意 throw、getter throw（每样本四比较），全部一致。4实际冻结收据；包含新/旧实际援建、实际余粮不足、己房建造、初次安装泥刀时满门、已有泥刀满门升级及新/旧多源 cap。没有为模型直接改耐久/资源：
- 初次多源新地图0探索未自然出现有效 cap，不宣称通过（旧测试source SHA856340f…，assert natural capped history false）。
- 保留负例后只做有限自然路径验证，找到新 map2/己1/邻2 与旧 map0/己2/邻3，真实t88，门78→90，存在三台 slot0 Lv2、slot1/2 Lv1；名义16真实gain12封顶，冻结收据列出三个实际施工前来源，非不可见自定义状态。
- cap模型不冒双宽实际触摸，只按真实API验证。
- 既有自动维修机制、技能、主购买、神灵、晚访、经济、音效均无改动；核心全矩阵由协调者独立锁源组合检查，不能说此处已经完成。

## 明确剩余范围

已审原源码：chapter perk12「搭把手」仅特定日条件，援建新设施才回复；用实际 chooseDaily、历史可选日、章1自然路径测试未达到邻灶受伤且有空格/资金的条件，不伪造受伤，不改该项。升炉旺火、蒸笼转粮、发酵面团一次返粮、合成回炉、重建附属鼓风/护角仍未做本专项实际新因果收据（原规则存在，不是本次已修）。保守只收真实已证Trowel。没有媒体输出、像素读取、人类图像观察、真机/微信正式编译或性能测试。

## 文件与复验

从工作区根：
```sh
python kitchen-next-20261203/causal-stage11/aid-extra/aid-browser.py --log <本目录新名.jsonl>
python kitchen-next-20261203/causal-stage11/aid-extra/aid-browser.py --candidate --log <本目录新名.jsonl>
python kitchen-next-20261203/causal-stage11/aid-extra/aid-model-run.py --log <本目录新名.json>
```
候选精确来源写于每个日志首行。最终组合短复验可传 `aid-final.py --stage11 <组合目录> --commit <commit> --screen-sha <sha> --rules-sha <sha> --entry-sha <sha> --case 390 --log <本目录新名.jsonl>`，仅一个受控合法历史真实路径和保存硬刷新，不重复模型。最终还没有运行，等待锁源。

|文件|SHA256|
|---|---|
|aid-extra-receipt.js|93b4ff40ac4bec6409c27b39e4b2ad1150c0a66b5df90637632f6b150b7e57fb|
|aid-extra-rules.py|743a155b8212d0ba50174007d94f471ac47afc01589192414a5955693b27702c|
|aid-extra-screen.js|6ff7fba50709cad3931537cbbaa3d89955d9066b7461c422618479f175118f13|
|aid-extra-screen.py|a52c6185853926b27ba109f77301540abcad9a3aaa70b05fc57bca0f2aedd21a|
|aid-browser.py|012b3c20ed353ed8a3c2600cea07e6b9887b76caa42b9ad5a884cb3c7eefe9bb|
|aid-fixtures.js|50a27cda114c8a8682ce9cee9749e405fe2b8718f0b0548d5983f151c9fe339b|
|aid-model.js|35a2b20022f3cad787c449e0790db437ec1b13cda2d85d479c81d64bdf4d9ac5|
|aid-model-run.py|741b088d034470c133e40543c5505760add7d1896516e4681ebe4e8604c78f08|
|before.jsonl（保留误点视口外负例）|c42d73bd1b94d1f7ffcd611771d3999863b8bd2ad92ac6df187b8465563b6054|
|before-v2.jsonl|b304557ca70d83482b872374c1700556b355e55fb0a44985d5d157ede83f7035|
|after.jsonl|5be49cd52917271cc62fdb00bf4ae1458922819c208de408722dd8f75446a65a|
|model.json|1882d09bd0ac0c480a5cb8ba939d7adc6e2e223c2442fdd1df5ffccdf73c2493|
|aid-final.py|95b3e58a94e696d963f3648a906531c04e53e0b4f91c5baa19c26dcb957ade2a|
