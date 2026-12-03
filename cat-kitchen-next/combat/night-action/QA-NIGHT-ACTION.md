# 夜访独立普通攻/技能及真实VFX时序审查

这是新独立夜访呈现模块，不是原R51–R57恢复，不重做门叶/防守终局、不新画动画。基线为已验证的R50四模块恢复检查点：screen 7615204232b7c79eeed451e47bed6df0b6851977dfbf7ec45853e200bb57f3c2，Rules 1df141b57568b8bc01234e3b30d27dcba57f1091c869cf0100bc4cede1d44437，实际H5入口 66382ee3bba48a282bcfbd5510b2786ae509651b95712c01e324e63b1c5690a3。由 restore-git-4a2830f/tools/assemble-r50.py 原样内存构成，使用 exact script parts[2]/[1] hash；不写完整H5/媒体。独立新候选（含精确模块前缀）screen 1a43ce84af15bff0d3242bdd86ab1e4400376c750e615a01c36868950bb6483b，entry ab00232133455b29a981010ac39d0cda67057ad4e4273c376f6af274919b9457；Rules原字节不变。

## 真实故障与最小修复

真实原入口320×568、390×844，各全新无夜访存档，真实触摸标题→猫咪夜访→实时潜入→分别橘猫/长舌猫→新手→开始→实际房间→门闩普通拍击→暂停→继续→技能。原有规则负责全部时间/碰撞/技能/扣量，未修改规则秒、实际伤害、效果回执、路径或资产。每条路径实际10次可信native touch。虚拟时钟用于确定性重放，非帧时/真机测试。仅记录Canvas数字源格、目的矩形、文本、实际rule callback receipts与新鲜状态SHA；没有任何图像、缩略图、像素阵列或完整游戏输出。

1. 原R50 nightPage 把普通拍击与技能共同赋 pose2；橘猫真实普通14伤与实际破闩47伤均用了 catMotion41 row1 动态普通攻序列，长舌猫真实普通14伤与实际伸舌取食+1同用 flight 特殊技能格 [352,352,176,176]。静态四姿图册 pose2/技能由原render语义确定，未凭外观猜爪/舌。新 nightActionPresentation.appearance 只确定真实所处动作及该用的已有美术：橘猫普通攻继续 catMotion41 row1，真实破闩才 founders [352,0,176,176]；长舌普通用中性 flight [0,352,176,176]，只有真实取食成功才 flight [352,352,176,176]。非橘无独立普通攻击序列，不假装新画出爪子；冷启动橘普通图册缺失也退中性。受击优先、真实移动姿态保留，special使用原静姿，不发明 lunge/扭曲/缩放、门/角色几何或目标点。
2. 原R50 夜访 rule paused 后 phase 继续递进，导致已触发的真实门VFX尽管rule-time冻结也淡出消失。新模块仅夜访分离队列，在同一真实 n.time 毫秒下记录/显示真实 pulse，保留原560ms、最大48、去重和最近8限制。会话变更清掉旧队列，不跨夜访复现旧效果。pulse/emitLayer 仅最前夜访分支，原防御效果路径不修改；不制造额外脉冲，不改变真实伤害或技能扣量。冻结时刻是模拟规则时刻，恢复后自然推进。

## 固定时钟双尺寸实际结果（v2）

8/8实际路径，80/80可信触摸，无page errors。4个对照的真实night JSON状态时间相同，68/68采样SHA完全相同，4/4完整真实规则receipt列表相同（包括初次及后续拍击、规则修门、技能和实际受击），不是只匹配最后一笔。最终 t2.000 橘夜状态SHA83838955b8cc47c36f2216264dab2b3777fea1327a4ec4b4ddaf37e5f6cdf69e，长舌47c5e92cff8b48cd0c6f8d1a56e3b32683b6a594ae14637104a1fe5ef32ec73d，两宽前后完全相同。完整主存档/真人或其他路线未宣称验证。v1先跑过8/8视觉/规则结果路径，但其中三对虚拟时钟初相位偏一拍16ms，rawSHA不能配对；保留原证据，不误当玩法差异。一次固定虚拟时钟起点复验（仅QA修改）消除此误差，未修改产品。

|真实动作/相位|实际规则值|原画选择 / 候选画选择|
|---|---|---|
|橘猫 t0.800 (room0厚闩食柜)|门88→74，真实visual6|前后均 catMotion41 192格 row1（f0时刻0，f2 t1.040，f3 t1.168）|
|橘猫实际破闩 t1.424|门74→27，真实−47|原row1；候选 founders pose2 x352,y0|
|长舌 t0.800 (room1维修灶间)|门67→53，真实visual6|原flight pose2；候选 flight pose0 (x0,y352)|
|长舌实际伸舌 t1.424|真实维修后门59，伸舌不扣门；食物0→1，room1 looted|前后同真实 flight pose2 x352,y352，仅候选不复用于普通|
|首拍效果绘制|真实 damage callback 当帧 VFX cell6 age0 alpha0|前后实际下一16ms age.028571，alpha.318597；没有任意视觉延迟或延迟真实伤害|
|暂停（t.880固定）|规则JSON SHA保持，完全未推进|原 effect age.2→240ms:.628571→840ms:消失；候选.142857始终固定，alpha.91102不动，继续后.171429|
|实际 elapsed480ms / 624ms|真实规则继续|候选cell6在480ms age.857143仍绘制，624ms无旧cell6；长舌此时真实维修cell3可能同时出现，非错误重播。原560ms寿命合同不变|
|真实技能后的下一16ms|规则 cast 成功|橘cell6、长舌即真实取食cell8 age.028571 alpha.318597，未伪造霜、跳或伤害|

## 真实门叶与数值轮廓（不冒充爪接触）

以实际Canvas drawImage 源格/带方向的目标矩形、实际同一房门叶源格和矩形；只读PIL计算原图alpha>=16 bbox，投影每张原始图册全格前缘。水平有向gap=面向门一侧近缘与全轮廓前缘之差（负数为水平bbox过伸），另记录纵向bbox交叠。不是逐像素实际碰撞、不是人工标注解剖爪尖或手绘动作质量；图册可能含舌、尾、外置细节。两宽近景值约相同：

|动作|原bbox前缘gap logical|新bbox前缘gap logical|
|---|---:|---:|
|橘普通多相|−39.21至−34.20|完全同原，−39.21至−34.20|
|橘真实技能|−36.59至−33.88|−38.54（静态真技能格，过伸反而大，不宣称接触几何优化）|
|长舌普通|−43.77至−38.54|−23.86（中性姿态，不是新爪动作）|
|长舌真技能|−43.66至−39.09|−38.54|

原普通f2(240ms) bbox前缘比f0多伸约5逻辑，但所有普通样本水平bbox过伸且竖向重叠约41；不能由此确定真正爪尖在240ms接触门。保留真实规则回执即时效果，**没有随意调整身体位置、大小或延迟伤害，也不宣称物理爪接触完成**。剩余生产需求：得到原创语义爪/舌锚点及真实完整普通序列，在许可后用真实同态前后画面逐帧审阅；不能拿轮廓代理拔高美术。枪械 recoil/通知仍既有 wall phase（未测/修本专项），终局underlay会保留最终冻结的night-time瞬间，本轮未走完整夜访终局/恢复跨设备，未宣称整体生命周期与所有猫技能通过。

## 最终恢复组合精确复验

combat-stage2-final/assemble-combat.py 从 GitHub 恢复文本组合候选 screen864898d9a67344ad5076b1e00cccc057f96ee8ab43857efb9d82c8ac572d68d7，rulesa93153ecd1dfaeeec048f2a91d7c8b82a37f535b30387216c59dfeacb74f3ff5，entrye96770c19638a7d6ee7db4ce0133747be3a6ef41747c672c18b5e53a3c3441a0。最终精确390橘猫/长舌两条真实再次通过：2/2、20/20可信touch、无page errors，34/34夜状态SHA及2/2完整真实night receipt均与独立v2对照相同，VFX暂停/时序结果相同。没有修改最终候选或共享源。最终门观察首次失败为已知impact改变源锚（在启动浏览器前），仅新QA v2使用最终实际 paintedDoor/shake 观察源，成功；旧脚本保留。

## 文本证据
- night-action.js SHA3070755206c88103d99d123c4a285ad7f516c768f5d32ea1337820ab8714adfa
- r50-night-action-bridge.py SHAe4e5cf3de9f76b76f8a2aaa1d7f3363288de7288e56a5ffb56a03d92d18a1843（exact module_source+'\\n'+changed base）
- night-action.test.js SHA9860bd0a0ead8bd1c89e40ba4915c5dddf9a27a3d2dcf8a276125b8dcb2ac717（9类断言，真实幅度/时钟/优先级/会话/去重与规则写入零）
- night-action-browser.py SHA8eb81414a72e5c37f9005d05fcda751eb3528d8c9b5715f738abd177de10edbf
- night-before-v1.jsonl SHAf52f96707f342e449b075ce3cc31b27b9a61a11cecd2faa5d84ba1915f14bbcf；night-after-v1.jsonl SHAa34cf776f834c688e43345c01e205d475578eb3511f81c124e13f720cc521ecd（保留一拍时钟差）
- night-action-browser-v2.py SHAa649551367d1c33c1f97400a479e842de0208530298ba6aa91ca5ab256375a2d
- night-before-v2.jsonl SHA6973892700bb974cdb74609480ed019d1151367502726417d15daabd1401995c；night-after-v2.jsonl SHA8e38eaa76a0ad5ee5982d8ff59b54f9db090ac5f30f7b3707618dacc8ea9cf8c
- night-action-final-390.py SHA92f5ef47b17b2a3892e26531ed44084b521bf8a98716f911fc9dc8f7a8faeff6（原失败观察锚）
- night-action-final-390-v2.py SHA0406088c799989c56b04b6b2c6fd19845696062ffd312425ab951822ae649baa；night-final-390.jsonl SHA3901af99747142702627dca1748d818fbf6e70c82562c654bf82ef566993ee9e

全部日志和资产未由本专项对外上传；只保存独立程序源与QA文字。未截图或像素输出，未做新原画/手绘目视、性能、原生微信编译、iPhone/安卓、人试玩或上线验收。
