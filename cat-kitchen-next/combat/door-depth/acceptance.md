# 独立 R50 五模块候选：夜访门叶、实际迁灶 trace 前后景排序

**不宣称恢复旧RB12，不修改R50/原画，不输出图像或上传。** 此为真实入口的数字错误证据及独立新纯代码。锁定四模块screen7615204232b7c79eeed451e47bed6df0b6851977dfbf7ec45853e200bb57f3c2、rules1df141b57568b8bc01234e3b30d27dcba57f1091c869cf0100bc4cede1d44437、入口66382ee3bba48a282bcfbd5510b2786ae509651b95712c01e324e63b1c5690a3 实际精确重组。gateArt.png只读原384×384 RGBA/4个192格，SHA a998c23e4389d3333279d6fea81672e6a323f8a4702f1674e272d64281bf8dc6。无新画、截图、Canvas像素读回、规则/存档/坐标注入。DPR2 320×568/390×844实际Chromium触控，虚拟时钟只复验真实状态，不作FPS。插桩只观察真实wall descriptor、Canvas.drawImage原 source rect 与 affine destination、绘制实际顺序、控制表/规则位置/trace。

## 1. 真实夜访：重复画错门叶

初始四模块在nightGateDepth48重新画一个近似leaf。真实wall portrait49闭门 width22z、height33z、top=gate.y−24z（含真实shake）；后画的leaf width20z、height28z、top=gate.y−19z，不用真实原descriptor。因此在仍闭门的掘地猫私有边穿越时，两个同格但不同几何图一起呈现。

实际双宽每例10 native taps：标题→猫咪夜访→实时潜入→掘地猫/橘猫→新手→开始→实际全览/房0目标、实际合法技能→自然跨越门→到餐台→原生返回出口→真实近景回跨门。故意在收取时间前返回，真实结果live、HP7/food0，不强制胜利。原案掘地猫仍闭门74、实际隧道进入与返回；橘猫真实拍门及技能打到0才进房，是open负对照；每宽每案进/出各5个实阈帧。
- 四模块旧闭门20帧=每帧background cell0→cat body→第二cell0；第二次几何偏差达9.045244956逻辑px。真实cat/leaf目的矩形20/20相交（1210.71–1823.52逻辑平方px），不是目测像素品质。
- V1与V2均改为实际wall原绘制闭门leaf callback仅一次。只当同gate/pantry私边、实际root在内侧且0.6<边向距离≤15、纵差≤10、真实door>0时将该原leaf放到cat actors后；不新增门图、不改几何或移猫、未过门/外侧/open原序。真实描述符/源/透视/摇晃/原图fallback逻辑保留。
- 前后每版4/4实际流程、40 native taps，V1/V2各20闭门跨门帧全部得到唯一原descriptor前景绘制（最大观测浮点差<0.000019逻辑px）；20开放门跨门帧每帧唯一cell2、没有前景覆盖；其它实际门仍每帧单叶。64/64点采样前后同一真实目标矩形及门descriptor逐字段全等，触点坐标全相等；V2 48/64原状态全等，余16仅390 open独立frame时间差16ms（64/64不计time状态全等）。进退规则/HP/食物/终态全一致、0 JS；不声称真实赢局或目视验收。

V1本地模块door-depth.js/bridge/test已由父任务另按授权版本化；本报告保留其本地旧证据及真实hash。直接以四模块做V1 screen882b7a87dfe3f779f7777a5477de88a93fa31f3ba109f7f8bfab8e1fa2cd146a、入口50f2f69ec47c0651abba152e301b306b140f65814f6e13c99c454b0b757be805；父任务独立prefix合并次序可改变组成hash，需要另验，不冒称远端组成相同。

## 2. 真实迁灶：原内侧阈中身体盖在门前

双宽全新实际入口选择追香巡灶/新手，map0 room3自然入座，现有chef HP真实入口→撤离厨房→确认撤离，真实扣12，空房2实际选择；自然移动从旧门出→走廊→进新门→下个真实动作拍入座，保存真实房/血。每宽11 taps。旧版实测：出旧3 2帧、进新2 3帧（总10），均实际90HP闭门、root在真门私有边内侧阈。原叶只在body之前（65/60→67），真实叶和人体画块的目的矩形相交359–456.51逻辑平方px。不是根据整秒committed at/next猜位置：例如t1 f=.792，实际点(209.208,414)；t2 f=.272实际点(148.728,414)。

V2只新增 actual timed trace depth决定：先验证真实可用时段、两端必须位于此门真实gate↔pantry的同一段，sample插值匹配R.retreatPosition世界root，内侧阈且door>0。缺失/错误/静止trace、到门还没过、公共外侧/open均保守原序。district原wall callback在实际迁厨身体后执行一次（真正hurt反馈在叶后），不移动绘制根，不改变at/next/route/collision/按钮/尺寸/画质。迁灶门前近处实际公共追香者必须在外防遮住时，仅调整迁厨深度排序key，保留真实root；在别处不改原y排序、徽记仍原顺序。此为严格本地层序关系，不把同一房或定向目标当真实接触。

|宽|旧/新实际进退阈帧|同真实trace/root/投影/target/descriptor|候选门leaf|候选最大descriptor误差|外侧或未到阈负例|
|---|---:|---:|---|---:|---:|
|320|5/5|5/5逐字段精确|每帧1次且在迁厨后|0.000006375|外侧2+内侧尚远2正常背景|
|390|5/5|5/5逐字段精确|每帧1次且在迁厨后|0.000019959|外侧2+内侧尚远2正常背景|

2/2真实路径每版均过，前后各22原生触点坐标全等、10/10trace/root/真实游戏控制表/门descriptor全相同、退费实际12和room2入座不变，0 JS。每宽靠近同 gate2 的实际公共scout(180,397.112)、gate约23.96单位、player(148.728,414)：迁厨order65→原单leaf66→scout67；其余四对实际较远样本保持原scout先、迁厨后（leaf之后），没有全局重排序。旧/新画面是否漂亮仍需获准目视，不夸称人工手绘。

另390实际执行四次放大：迁灶真实foot(522.254,809.794)在实际clip[0,54,360,697.077]外，无任何“我 · ”文本；真实返回全览foot(315.789,564.117)恢复“我 · 65”，再正常迁灶入座（16 taps）。未强制相机或坐标、不伪造屏外。夜访实际开放门负例，迁灶真开门尚未自然复现，纯unit明确open无前景，不能算迁灶实际开门通过。

## 3. V2源、验证与边界

V2独立纯文本 door-depth-v2.js、r50-door-bridge-v2.py、door-depth-v2.test.js；原R50或已锁四模块输入源严格校验、精确anchor替换，输出module prefix和适配源码，绝不写入原source。33纯module断言通过（夜访15含镜像门、错edge/外侧/开门/静止，迁灶trace18含整秒终点不等当帧、错误根、无效/静止trace、outbound/inbound、开放门、近/远实际scout）。两个输入源码node --check通过。直接组合candidate screen ed1af9df9a0a6c79786f01681c41df58308f3a608a8206a03024d594d70dcca6、entry ebee629293b63d69719262657df6da2300130c00ddc96886a33f0491bdeae31d。保留V1原文件/日志，V2另写，不自动合并、没有传输任何素材。报告和SHA仅本地纯文本；根任务负责独立代码提交并检验最终组成。

复验入口依次执行：
- python -B kitchen-next-20261203/door-depth/door-depth-browser.py --log kitchen-next-20261203/door-depth/new-night-before.jsonl
- python -B kitchen-next-20261203/door-depth/night-door-v2-browser.py --candidate --log kitchen-next-20261203/door-depth/new-night-v2.jsonl
- python -B kitchen-next-20261203/door-depth/migration-door-browser.py --log kitchen-next-20261203/door-depth/new-migration-before.jsonl
- python -B kitchen-next-20261203/door-depth/migration-door-v2-browser.py --candidate --log kitchen-next-20261203/door-depth/new-migration-v2.jsonl
- python -B kitchen-next-20261203/door-depth/migration-door-v2-browser.py --candidate --offscreen --width 390 --log kitchen-next-20261203/door-depth/new-offscreen.jsonl

未验收其它26图、实际迁灶破门路径、缺资产fallback实机、像素审美/截图、原生微信编译/低端安卓iPhone/真人、性能变化；不宣称上线。其它agent的大厅、defenseBody及夜访爪接触专项不在本补丁范围。
