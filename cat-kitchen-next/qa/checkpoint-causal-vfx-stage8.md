# 《别让猫进厨房》Stage8：真实因果特效与持续状态固定验收

## 1. 生产新源码的持久恢复

- **Stage8固定新开发源码 dfcf8d34cf81bd622829346723118859603f1e8e**，causal-vfx/manifest.json blob ff6dbf613f6b4f29884a1785cc230417ea7fcff4。独立分支 dev/kitchen-new-20261203。Stage7回滚 d1f15f99af820ed19853431bb246c32b18e7b860、报告 0a77cd7ae695cdcef956ab0a3aeae5b785b6526e、台账 3f70f54f532b2f4f6175cd0074d979aa931344eb 保留。main、R50、以前各包不覆盖。
- 云机重连后确认原R50 ZIP SHA256 7b7f33ebc7a07751d73c0da9e4df0ccc5f40aa4b6914ffa9880a93727081c12f，原Stage7恢复目录在。本轮从固定远端独立回读53新文本源码/测试/报告/manifest，逐项blob一致，实际UTF8 271,842 bytes写入隔离目录校验。全部5组成SHA匹配，host/native旧字节、原45媒体URI不变，微信两个独立文本分包入口metadata保留。约11GB可用。无原始工程、原画、媒体、截图、密钥或受拒内容上传。
- 5个因果专项7个manifest条目：kill-feedback、shield-state、repair-receipt、production-receipt、repair-feedback、production-flow、frost-state。两个rules观察器只发布不可变值，无数值/计算公式/保存字段变更；**rules源码SHA变化是真实观察器新增，不冒称字节相同；原行为/旧档逐拍相同有证据。**
- 初次静态合成严格拒绝repair与kill相邻shotContact helper插入重叠；明确link在77f739154656597056010a3be97f77bec9529dba129338ffe5e97790c078511f上接repair→19288eb6898112c84a34ba8467be7445af1429a2481a29850ddc485be8d5a3be接production→502dc2cee1fa112e41e3933e240f95073abe5fef542e64e9a10bc88b4a6126d4接frost。两rules observer严格非重叠merge；保留relay扣/收粮真实顺序和cart真实修门。
- 固定Git checkout+所有者合法R50+Python3/Node恢复命令：python -B cat-kitchen-next/causal-vfx/assemble-causal-vfx.py --base /path/to/R50 --checkout cat-kitchen-next 。严格内存组装，Stage7五锁、模块hash、observationOnly、唯一锚、冲突、link、JS语法及screen/rules不含新增数据URI。实际QA需要所有者R50和Chromium/历史本地测试布局；公共仓库不是完整可单独游戏包。回滚选Stage7源码。旧性能和密集实验未合入。

|组成|SHA256|
|---|---|
|screen|cac63b638232446a222f5ea40df67808646115359d0267b98820f961fe5ff03b|
|rules（new observation-only）|8e91bde3ddbf76029493b14f2ae2b2e43501c01295b762400313e3a6fe25a941|
|entry（17503806B）|888ecc169f4caa4a406e2321e9e57fb0ddebd382870059af20c6b839eae4bf88|
|host（unchanged）|4fce83a029913d0f824338d9fc5f769b606e49121b5670a50560d56d1aea41b2|
|native（unchanged）|ed54f25576af07ec35a46275db41c72c14101bba7efe4b987411aaa5c14e7fa9|

## 2. P1-C 五项真实缺陷与规则因果

### C0 普通击退，不复活假猫
原Stage7实际6/12×双宽4例规则已删shotKilled猫，本轮基线21后续弹着无body样本（上轮20）。新仅已绑定真实post-commit shotKilled、actor实际死亡被删、非终局live、非miss/非revive/非passive先杀的完整分配slot群，最后一发实际arrival绑定一次。老legacy未知slot、队列截断不猜；多槽并列单元稳定，短260ms#6e654e收缩不闭合地面椭圆，alpha平方淡出、不填充、无sprite/标签/伤害/奖励/碰撞/计数，角色和牌在上层，正常原splash保留。理论外框≤25.25×10.37逻辑，实≤16.71×6.94，age56/136/232ms alpha .357/.132/.007。
- 真实双宽×6/12 before4/4 after4/4，每例真实击杀1、miss1、非致命/冻2，完整state/receipt真模型同。候选仍20 no-body样本，只真实收尾，不假画死亡过程。390真pause720ms，clock1424/age56/rx6.39/alpha .357完全冻结，resume age120/rx5.83，退出/重入/刷新清，saved SHA相同。
- 最终390/12 1/1，pre ebc58767cd7e2a8d2fed1b77ded1e9b28dac84de3b961e88ba78e1dd37925f2f、post 981cb57fef698c28b6f001ecb7a3c413c6afb5dbecc7546d69f49d2348c0032b 精确；actor0 slot0 arrival1368ms，staged(158,212.9)对应实际rule(145,218)，三个age56/136/248 alpha .357/.132/.00124，原接点误差<.000029，5 no-body样本保持，未复活假猫。passive/revive/terminal/multi-slot边界纯unit，不声称真逐个浏览器。

### C1 护盾、缓冲、阀真实持续状态
实际r.shield>0整房真实挡伤并按规则秒减；barrier限定余量不是无敌；wardJammedUntil停再蓄，已存余量仍吸收；valveReady且实际当前装置才真实下一击减伤。旧实际320 t66付12开盾，盾5、缓冲10、阀ready；短pulse消失但实际状态仍在。新存活实际活跃房live读真状态、暖色盾与格状缓冲/阀不同形状和数值、12逻辑文字、单房紧凑牌避开既有关键绘制框，间距2px，不假造范围；既有真实hit receipt短pulse独立。V1 fit无安全矩形，V2只用既有房名/状态未占右侧完整token，不盖门/厨/猫原信息，优先盾秒数。
- 独立真实4/4（两宽六/十二），52/52完整state SHA/targets、4 saved、81减伤receipt一致。45有效保护样本43完整牌+2 fit inline（盾5秒/盾6秒），零保守实际新标志vs门猫厨/设施/标签框相交；47/52 art同，5因实际120↔136ms phase不同不冒同帧。两个fit样本被动缓冲/阀放不下，focus全，明确不足；12猫实际t110盾1→t111盾0和余量→t112真实败。真实jam有界天然测试未复现；unit只证明真实正余量并停蓄语义，无虚假空盾。
- 最终320 six开盾、pause1100ms、保存重进、全览/焦点、expiry；17/17 raw/targets、26真减伤、原save、17/17绘制tokens/rect同V2，13完整+fit盾5秒，零实框交叠；t71盾到期、t74失守，13/17 art同，4phase不同。

### C2 冰冻真实状态与通用控制
旧c.stun有冰、网、rattle、latch、bell、revive等，不可视全部为冰。真实freezeApplied、stunAfterVolley在同拍递减前；normal2→最终1仍有效，resistant1→0只短击中无持续。原真实6/12×双宽合法3冰+电/网，t32真实橘冰、锅盖免疫、蒸汽落空；无持续辨析。新仅真实receipt+最终尚余控制/真实身份/存活/免疫判断，真实flight arrival后标记（规则提交先于呈现）；守护霜息只实际invoke新满足此前未stun的对象，不给通用控制假标。淡青#d0edf2双角地面线，.86 alpha，无填充/光/全范围，实19.41×4.446逻辑；实际猫之前绘制，完全重合脚点合并同一墨迹；bell shortening不明目标保守撤，死亡/换actor/旧raw未知provenance不猜。同live session pause/title返仍真且不重播旧flight。
- 独立四实际前后44/44 paired state/actual body/receipts精确；102真stroke无相互交叠、无猫之上绘制，真实t32 commit0 cue直到1360ms真flight后橘1，免疫/miss/net不假；pause1.4秒、真guardian新3/8+既有橘，t33/34仅真guardian，t35消失。6猫4/3各全；320/12已知9画8（同脚点）；390/12已知9画7（同脚点1、屏外1），t33/34已知8画7（同根）；不称每只独立标。fresh true old t32 save来源不明0 frost；换actor identity纯unit非实spawn。
- 最终390/12实际8touch，11 sample完整state/body/receipt/stroke与独立exact，32真stroke，接触后开始、pause/guardian/title/到期同。无新资产。

### C3 真实自动修复与治疗
原实际双宽t35→36，门66→实际修78→真实攻12终66，温汤HP56→60+4→伤害终51，净差掩盖真实増益；两宽旧9帧窗无自动反馈。新增只读repairResultMeta，在6类真实正增益mutation发布递归冻结sourceRoom/targetRoom/target、实际sourceSlots安装类型/级、实际gain含cap、stage、paidFood；无正增无receipt，repair+pump组不编单台贡献，无供电排泵。pulley实际选择低门邻房、cart实际有relay才修、bento/pears真击退/盾到期才治；原公式和事件顺序不动。现有手动守护/重建不重复，手动附疗及网袋/滤网等未覆盖。
- 独立模型8合法受控、36自然模型3509步、330旧marker缺失步骤、1361实际回执全状态与throw一致，43核心过。双宽主8/8和390另4/4，共12/12实际20trusted：修+12/汤+4抵消；cap81→90 gain9组；满值no-op；无电+4；跨房pulley5和repair7组；cart4+repair12；实际shotKilled便当HP47→49以真实最大flight arrival1368；梨架盾1→0 HP47→51 cue240ms。原合法状态一致；现有spriteFX3/4缩尺寸、单唯一本真源小暖/绿ellipse；组不假造源。340ms疗/修与240ms攻击可能在同目标重叠100ms，真实因果，但目视清晰度待审。
- 最终390 opposing1/1、3trusted，温汤slot2 HP56→60/维修slot0门66→78，实际后来攻击门66/厨51，原SHA b60a9d376b1fd7c34a0db9b7271039c9c65d9321119fc71531a2df0b46f57319；12 target+12 source绘制实投影准确，pause580ms active1120/beat120及cue age同，零错误。

### C4 真实生产、接力与供电
实际productionResultMeta only真实增益/转移mutation及实际ice分配/使用：炉/熄火替代、ladle、apiary实际配对、flask释放、garden/greenhouse、relay donor扣/dst收+basket、供需实际ice levels/slots及blocked/miss/freezing。无唯一发电机物理路由不虚构，legacy实际aggregate无slots，不显示闲置假用电；非净增量猜因果。
- 8合法规则历史639步/786真receipt，observer/no-observer/throw原状态一致；60步额外受控focused dead目标改道。真实t20 own56→60炉4→65园5→63 relay2；dst67→69炉2→49实际队友花20→52收3含篮1，净负但真实转。保底20低粮不送、flask释放+8；供1/需2 actual1 vs3/2 actual2真用/冻；legacy aggregate/noActivation过。81天然classic模型未找到活己灶+顺时针接收死亡组合，用合法t19副本受控只改dst HP0验证真不送，非自然；负证保留。
- 形态短40ms delay、420ms有效，13逻辑，暖叶/双箭头对应真实双方，青菱/缺额斜线，选择本房最多2/总图每房1且相关接力端，鬼画面不增常驻卡片。panned目标屏外不强画；实际全览同真发送接收端，无发电机虚构连接线，原HUD实数。
- 独立实际13/13、29可信touch、232 pause exact帧，两宽产粮/保底/短供/满供，受控dead等，真实帧时序。初探针要求panned屏外dst显示是QA错误，真实全览两端才出现，保留负证。
- 最终390economy1/1、5触摸、39 pause同，rule120/def1120冻结，resume136/1136，panned sender3-only、全览0 receive+3 send，实际expiry及raw SHA deee0dc19892333d5ba2621a259521eb258fa97ee3ed4ef54cd6270585946dff 等真模型。真实source65→63/dst49→52、非净变化假因果，零错误。

## 3. 固定远端恢复后的真实旧/新入口
- 实际固定组成rules独立根模型84条合法运行历史（27图×3策略，另3个由原R50真API创建旧marker档），8,598配对beat，Stage7/Stage8无新回调/收集/故意throw四状态逐JSON字节、动作返回、实际restore均同。33619产粮+2911修疗真回调、递归冻结52588对象值，36,530故意throw无规则中断，计数同。43/43原核心、kill/shield/frost/production unit全PASS。78胜6败是模型非人类胜率。
- 双尺寸新档真实完整局320新手t65胜27/27，390标准t98胜37/37，首购买/教学、暂停t15/返回/真实刷新/继续、一次奖励/结算再reload不重，零pageerror；最终raw SHA同Stage7 12123cfceb2fca115f1c6c4749648236038c50c971ef288ccaf7c2679968d411、c58b8997624764afa8b9487363157eaf915be700f5753f11d751aaaaf4ba98af。
- 双宽旧真实合法历史终局4/4、12可信touch，四raw均同Stage7；实际胜flight80、真实hit cell0 304、结算576；新真疗cell4 crop[0,128,128,128]在win t0出现，宽泛旧QA的firstImpactAge变0，**不是提前命中**，实际cell0[0,0,128,128]仍304。败末击240、结算736、原早输入闸、旧marker无改变。所有实际功能为加速虚拟规则时序，不是物理FPS/真机目视。

- 共享最终几何专项：Chromium真实CDP安全区两宽各6/12猫四case，448/448实际配对帧（112/例）规则stateSHA、targetSHA、clip、原label与实际actor/gate/chef/device几何逐项同，8可信touch。每例新flow108 primitive/34帧、最大12.43×11.13逻辑，仅与设施完整透明框有计划的来源关联（最大累计497.609，并非像素遮盖），无门/猫/厨/牌cover；kill 13 stroke/13帧/最大17.914×7.399，仅在猫之前有保守rect相交、无关键角色/牌overdraw；十二猫frost 32 stroke/32帧/最大21.35×4.55，交叠只在猫之前，全部cue在clip内浮点容差。旧compound mapLabel诊断将相距很远的名/状态两条狭条合为整房框导致假阳性，保留负证并用真实mapLabel44分别17/15px原面板几何重建保守，真实名/状态无相交。共享shot fixture未触发repair/protection，C1/C3独立实际证据不扩大为该共享scene全有。最终combined原日志SHA6456547e23e5294c5f1b5ffba5eef0fd9f02ef842b6e1e91e1b2a669e2c7885b、比较器结果SHA016ff77ad249867070766033a8e6d0279bb312ca1ccc9303e127375f90c3f7ea，报告见combined-qa/P1C-GEOMETRY-REPORT.md。不冒眼观/实际像素材质，未截图。

本地真实日志SHA（原始日志不上传，仅可复现测试代码/文字报告）：
|用例|SHA256|
|---|---|
|自然320|956991338c70b817a03f29b79e24824cc55048e5805d52226e64e18ea00f0d2e|
|自然390|d4cc3b403ac60944619918a595e097035a791472c47bcb22b19e7b9a18d18b7b|
|旧终局4|3a8bf62100ef619608b3052b5853bb432995a868ba344d6dd8c916a2ec702bbe|
|C0最终|1c14fb0e62c28789e7c721052617a703aaee5ba8bb521a21310fbd3e6eddc30f|
|C1最终|087e3ea6d463987d3bf9e80f50fcc55e5a4463e0c484eaf2a964fd482814d61a|
|C2最终|b446397643db4d62539a3ba0bc7ce1f9fb52fe861e6f0d4163247213e08b0108|
|C3最终|3bd2e8f6feda03281762f4c592c474a0a30bc0bf6400465252f3916da5e725be|
|C4最终|05529c317927b80725a65e8b60cc859c87eaf5ab78dc175710672e29d134ab79|

## 4. P1-D 新实际因果、下一阶段（本轮不合入布局实验）
实际Stage7六猫320合法历史106个实际RAF诊断：11次root delta≤6相对跳≥12，cat4 t63 300→320ms root仅+0.272而牌相对+108。同身份/尺寸/排序，所以排序稳定非根因；原偏移新撞两个猫体框3.791逻辑²、旧cost114.80 vs新65.52。离线同真拍50帧存在固定相对偏移[54,-42]、distance68.41、零硬/peer/soft交叠，原该拍weighted fixture46.43。反例t62 cat5固定硬安全偏移造成weighted fixture19408而原0，所以不能简单保持旧位/固定偏移/放宽设备遮盖。原V2降次数却增最坏值负证继续保留。本轮只实际诊断，不造布局生产版本；下一步一次真实当前已提交beat轨迹/anchor-relative冲突区间有限偏移求解，按真身份/群成员、摄像、entry/exit/实际冲突起止更新，不隐藏数据/缩字/改根，不重复每帧carry；最坏幅度和次数、门猫厨/设施保护同时不过界，同DPR两宽六十二/直接房间+全览+safe边界。若失败拒绝。
参考[Temporally Coherent Real-Time Labeling of Dynamic Scenes](https://www.cs.cit.tum.de/cg/research/publications/2012/temporally-coherent-real-time-labeling-of-dynamic-scenes/)目标锚/连续关联，[A Unified Model and Algorithms for Temporal Map Labeling](https://link.springer.com/article/10.1007/s00453-020-00694-7)明确presence/active/conflict区间；离线选择允许隐label并非本游戏关键数据保真方法。阅读页面及论文部分，未复制代码。详见P1D-NOTES.md。小字体、真实safe触摸尺寸、地图比例仍未达。
参考[Riot VFX](https://www.riotgames.com/en/artedu/visual-effects)真实状态/来源与克制；[TapTap公开视频](https://www.taptap.cn/moment/232586687232872332)此前真正看过44–50秒门局部反馈和资源，本轮核实页面，未重称看全片。不复制商业艺术。五类形状/明度/颜色/时间基于真实规则语义，本数字验收非目视画质。尚缺真原创连续帧（18猫普通动作/爪尖、真实死亡过程）、全览有限保护细节、旧generic控制可读性、手动附效、P1-D、同画质实际硬件30Hz、微信正式编译/真机/真人。未重复无结论性能跑分，未绕过受拒图片/截图/传输。不是原RB12字节或上线通过。

## 5. 新开发文本逐项提交回读
|causal-vfx/相对路径|提交|blob|
|---|---|---|
|assemble-causal-vfx.py|a839fc82dad99bd0ea69a6bd0fe25c59207c5de8|59455514ec56d0b1efa1d107418fc2ae630d2b4b|
|stage8-browser-regression.py|ff54facf21956aed1801fb8fc206d1b4b9e7def6|b27651f64237f4039727d0cdd1edde8b0c9e6139|
|rule-observer-parity.js|93de202126e0b432edfbac6cfd41d9c9c642c6f0|96fcd2ad56161552bfb399a97337b2ff0d9d51d3|
|kill-feedback/kill-feedback.js|4bdc89e40e9427a3a9b87d933ecc482abaad036a|43cd59c2fbef08e93b0fe718bda537d1061a7478|
|kill-feedback/r50-kill-feedback.py|45a344c5147cc88cf0babad7b04f5d67fdcf3754|66586be04f737d2ffcc7158103cc4348a3e3fe27|
|kill-feedback/kill-feedback.test.js|27c678116249f412860147d7d792436fa99b6f72|c1db13f7ba3599516edc375d3cdc98a30ef7fc86|
|kill-feedback/kill-browser.py|809512e302b1ad520bca06672e90d5f261389cdc|8142de0dd12059a5d1c0c27da90ada9733367cda|
|kill-feedback/kill-lifecycle-browser.py|da0bbb0ee0d67beb6738057d25acf914cce1cd84|0b7d6f6a1a95ba8c09060f817edfc2bb717b0139|
|kill-feedback/REPORT.md|4e50cd93d0441b5698c228831cdb5b4d0a559278|f262c8abefcced1e6a71e99772ef5b447afe380e|
|repair-heal/repair-receipt.js|9eb3b3958bd6300734dd81eab4e68574abc2d222|95541ae43df63ae7b35c2579ad9678385fb25d2e|
|repair-heal/repair-receipt-adapter.js|e228940afe59d920c90ac841465a6243e8fe1c03|dea6c27ceb58219ab2236f834720bcdf8d52439a|
|repair-heal/repair-feedback.js|b9d425b0f246e95b00c3987218a5315587831876|e32fe00c1a1524801b3e47f10a9ee76d72c814ac|
|repair-heal/repair-feedback-bridge.py|e50d4bfa2db8e7e20befe07f6d48b1b80bef4757|9db52cd8311cb19202501948633c17bc9e15be9f|
|repair-heal/repair-model.test.js|bf91f9d678c9d49aa96dc55b9cc5000ea96025ad|9cba83bff62071905ac2da424c447c5e62946f74|
|repair-heal/repair-fixtures.js|d8d7ba0dcce51ac2aff203c685f0bdd2a8ad03f3|1cb7a5d28321b2c454f838c2d4d3b79d71cba452|
|repair-heal/repair-browser.py|5a376a3fad1cc368556385e1387c5937b32d7bc6|c93a5aaa2a3b23135243046479658f3d8975aa50|
|repair-heal/repair-secondary.py|28ea59b18eef3fc852f3c9344fc134e9b04cc53d|1bcb8e1fe8999710ffc1c9088a26b8d67b2846ff|
|repair-heal/core-tests.js|0675316dfb211a67afe0cc6c955e6e8bbcc13de6|2c486ef0530a6870afdf2145ee644a0657da43e3|
|frost-state/frost-state.js|401ba6163cc8898439fc0084de41e444b3a59a9e|4b668b76974abdf5da2ee3e13628960b515de4b5|
|frost-state/frost-state-adapter.py|86d35d649c3e72a20f1e785c19f3b3cc96f4d0c8|4a4594ff145b86d656238bc725f28952fb6d5f1f|
|frost-state/frost-fixtures.js|73ddf30bc11ee525fa8ba10356cb56ad6fba9fdc|e03ee184b461674a1ca2a972739a1eeee2247000|
|frost-state/frost-actual.py|0a03dda58e866e04534c9085b637be7c02fbe318|14804a39fc7d9e3a041a40c03245883db06f8daa|
|repair-heal/REPORT.md|96a0d14995226722bfad5ee8889b6efbad7e1fb5|9ceb1781c86eb2e1f363090bd5fa5f1b5361fa9e|
|frost-state/frost-state.test.js|34c0ec313879df2f1b69824f959559a3208ed25f|adf2441d1326e1657df8150f58b7c7abfac12d2c|
|production-flow/production-receipt.js|d94d782490c291857d1df21adac3719bf591abc7|c7c345762039828e3945524671924e160d7c4d5f|
|production-flow/r50-production-rules.py|95648187b16fc5c3edfadcb78b1c3b7751b0e495|2a07b84abc7d51d35df978edafc2d0f218662e10|
|production-flow/production-presentation.js|43edc906e78b5b74a985541f5bde47be7efaf26f|bc8c0d4b4b21703e807c7bd43ead10da4d7ab837|
|production-flow/r50-production-screen.py|2d63666b0286a2a53bd0435abb0193f4e62f5b33|218bd205453b35c25656dfb4e869c5038e387f09|
|production-flow/production-presentation.test.js|b779537955be9e7f9d99b4ad643220a4f56e61cd|ea545a82b315c12418a014b260a5d8d119899b63|
|production-flow/production-model.js|ea2fb122effa834d9938c2c896dcbc7b41eb4739|16b2f861f6eb93835cb26d9bc759c2ac3a08070e|
|production-flow/model-run.py|0b37e24b3ee09845b919a67b7beda68da3d36b33|e555efaa977025c0de290a210e3f7340c863e4ca|
|production-flow/production-browser.py|8fedb5b15f416cadffa67ecfb0f2c1c96365fa5c|ccf5d41f9237eba3c1d6226a8a26a57d706c9aa2|
|production-flow/production-final.py|aba109c7a041688bee6f3b29e9be398e6adfb1b7|eb00f9e28164c2ba477c37a6d4016de641704e87|
|combined-qa/P1D-NOTES.md|984930de2e92f27fb4da7c75fce8ebdc13559721|6bff8d1c6e5f276249b4f117c47ff3973bf9608c|
|combined-qa/diagnose-label-interval.py|efd28dbbd8331714120586d1369288c3682de92a|2e8a9925ea8a645e92bfacd79dd6ea2b685b9c40|
|kill-feedback/kill-final-browser.py|97b92e40bafc72ead79408ea3c9ec902e0ed17eb|3dc4813606fc60a2e3e0a27328cb0b6f23026f97|
|repair-heal/repair-final.py|b3111bee718e46632a6d2105fdc97636f5cd0ee1|1d86f4bc2d8993bf52774012e83b31834ee4980a|
|production-flow/REPORT.md|12900aac8dc0b404d22ee9d65ffba3dcc2a545a6|69978e1d130c843078cc521eee523373dc530f5b|
|shield-state/shield-state.js|1111a1daed8e5cb0091df9157aa9df5208412618|a55c949e70942ae4cf8ae134296469aadeb682d2|
|shield-state/r50-shield-bridge.py|aba350b7a85d2903db06188468562f55ad104358|bd8eaf43012e10c87f811db309da89ffe32680a1|
|shield-state/shield-state.test.js|dd0a5f375d3b9aad09b83901b2f1bdbf0e865fbb|ed45375feae3887f1722f7bc2f9d5c82ba8e675e|
|shield-state/shield-fixtures.js|456c64530a58f2001ec056fc4987b633dbd3027c|c59583ae5b79fb8a9488ebdea4c0ba01c41bf05f|
|shield-state/shield-twelve.js|2d05530468e4615881cdda387c7535d1650552f0|51581768d39fcec39f48c830fa5fec33452d7525|
|shield-state/shield-jam-model.js|b09f62295abc3162977f38877765d5c7ebbd40e4|560eaef714818970581a47ff62af317d1063c782|
|shield-state/shield-browser.py|2e6cb05e5ee4e4ad363e238924ef47c1f2059267|0df4b4e349e9d30af2ad2655b53afe50270cfdca|
|shield-state/shield-state-v1.js|c6e63f07d5a31f464131c52fbc79e56ae038180a|6799cf1de7ebb6063ba961640743088b07b838e7|
|shield-state/r50-shield-bridge-v1.py|0b9dc0bc4bf0f6556de85fdb8eea3abbbc518a0a|ec5397b61d578f380e5bf34d67b8ba424113f5b0|
|frost-state/README.md|13067bfe56ac83c9bf62688ef671bae11bfb1b80|71efc6ae22ea89308dfa147a91ccde4489fe93b9|
|frost-state/frost-final.py|a2b2c7ed038e28fb4ebf13af3d321dc982417cc0|efeb71759b23abf33393da7cffa8a080eeadf619|
|shield-state/shield-state-report.md|c19e4d511ae8648588d9dc17859414f0a0cb32f0|acf8202cbeb4332810a243fb2be0ec51b0924e77|
|manifest.json|dfcf8d34cf81bd622829346723118859603f1e8e|ff6dbf613f6b4f29884a1785cc230417ea7fcff4|
|shield-state/shield-combined-browser.py|016d595f288c87e9dcf369ed6a693a55ccb762c7|0621e073b6f0d509023aec4c829691d73599ab8a|
|production-flow/FINAL-390.md|a7477f968903ff5119aec63889ae3131f644039f|832a4cb6ce6b7072bb6181049f52733411c8840a|
|combined-qa/vfx-geometry-qa.py|76d4d0ee31327312acd7004e44da8f852d02d82a|8f2075acbf0a28e6329c27722093f147b9813bb6|
|combined-qa/compare-vfx-geometry.py|3fb9be9544ccf88cd5a704b4a41870d8d634772c|66cd9044af6324d885b4fa4a0ab451bf455cdbce|
|combined-qa/P1C-GEOMETRY-REPORT.md|8ef5b19470da1d9802406e2d53ebe7320c86eccc|6553143c9b57cced0df685ea78cf7e748e8c13bf|

