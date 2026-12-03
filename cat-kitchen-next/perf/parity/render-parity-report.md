# Stage5 帧内几何复用：实际绘制一致性窄诊断

## 结论

36/36 固定相位对应帧，实际 Canvas 记录、角色/标签/投影参数、提交状态与触控矩形全部逐项相等（`--compare-full` 严格模式）。原计算体的 raw-foot 进入次数 3126→382（−87.78%），raw-size 774→346（−55.30%），没有减少任何已捕获绘制命令、敌人、标签、字号或渲染质量。这只是实际调用计数，不是FPS、GPU/CPU帧耗时或真机通过。所有浏览器进程已退出，中央QA独占ABA性能窗口，未开展其他测试。

## 固定来源

基准 Stage4 `restore-git-ui-8f2ad82` + `restore-git-game-22c99c9`，候选从协调人实际回读远端 `99575f1` 的 `restore-memo-99575f1/` 单独内存应用。两者 `rules`/`host`/`native` 源完全相同，独立候选只改screen的帧内计算复用。实际校验：

|块|SHA256|
|---|---|
|Stage4 screen|7cee8b97974abf0dd0cbe8860ad717c090483c688ba29a4fd380e1e0feacd3bd|
|Stage4 entry|8b90c281626eb13c356b8fe900c8aec272e1e6a45588e47420518321fcd1f639|
|candidate screen|b494abaf8099c6a92411f569dcb1f54198b9c36f1ea62eb03e089a1850a9917f|
|candidate entry|94cc596891253c643732d9892763b111eac5a078adcb5797ac93a68e1856a53d|
|same rules|7537a8f6e987cffa7710d91b419e00c2a67ee67d83ffef019a06b5672eff7de9|
|same host|70d902fdb745b0a5f9c6cdb092fca52fe9e0f4ef49479030eb92c3bcef203fe8|
|same native|85e25247a37aec1f8192cada95454fbfa60b1cf58ac8bcedd0dd4c235812e881|

源码没有在本任务修改，结果均纯数值文本，无图、视频、像素读取、截图、完整H5保存/传输。候选没有因本试验被直接设为默认。

## 方式及边界

采用之前已合法生成的固定模型存档机制，从该 exact Stage4 规则创建（真实 `R.create/trailCalibrate/seat/action/build/invokeGuardian/second`，固定seed，未设置钱包、猫数/HP、胜负；仅正常表现元数据）。320 map0/room3/t110 十二猫、390 map18/room1/t67 边缘六猫，额外只采390 map0十二猫两个固定相位。通过真实Chromium native touch“继续守厨房”，双全路径还从实际总图、全览、两次放大、回房、点真实设施0，观察合法下一秒接触。

固定相位是明确的**诊断性**观测：测试专用in-memory hook在一个实际渲染调用暂设 visual `clock`/`phase`，该帧跳过规则时间推进，渲染后恢复，前后实际state和存档字节完全相同，绝不改猫、门、玩法。两版本分别启动独立Native browser page，用相同合法初始状态与原实际路径。只比较相同 `clock/phase/t/state/targets` 的帧；绝不拿不同动画时相的帧硬算一致。本报告不是自然录像、像素级比较、或连续帧时序验收。

观察主Canvas的**有记录API命令序列**（画图源ID与src/dst参数、DOMMatrix、fill/stroke/text/路径/变换/裁剪等被hook的方法及相关绘制状态），同时记录实际 `body`, `paintCombatLabel`, `panel`, `project` 参数。保存每帧完整顺序hash、重要 drawImage/text 数字命令、body/label/project实参、state/保存/targets hash及raw函数调用计数。候选 `stagedFootRaw5`、`actorSizeRaw5` 与基线 `stagedFoot48`、`actorSize48` 原计算入口分别计数。主Canvas未捕获的属性赋值、offscreen canvas真实像素、CanvasGradient/Path2D内部内容不在此等价证明中；不输出图片或宣称美术像素一致。命令序严格相等比只比较标签重叠面积更强，但不是人眼/真机或全部场景的证明。

## 实际结果

|实际场景|配对帧|主Canvas记录命令|其中受影响scope命令|raw-foot基线→候选|raw-size基线→候选|
|---|---:|---:|---:|---:|---:|
|320十二猫|17|30174|6537|2121→242|495→218|
|390边缘六猫|17|21367|3439|755→114|221→102|
|390十二猫 workshop|2|4074|862|250→26|58→26|
|合计|36|55615|10838|3126→382|774→346|

- 两条完整场景各17帧，均在 workshop/全览/放大视图分别取 0、165、500、999ms，回房和实际设施抽屉各165ms，真实下一秒实际接触各 0、165、500ms。额外390十二仅 workshop165/500ms，共36帧。实际34次可信touch（基线和候选各17），每条对应路径真实点击一致；无pageerror。
- 320十二猫的典型普通 workshop 帧 raw-foot125→13，raw-size29→13；全览126→13、30→13；下一真实秒获得8个实际接触actor，三相位均无差：raw-foot121→20、size27→12。这里“十二猫”指测试己房猫数，不把整局总actor13误说成12。
- 390边缘六猫典型 raw-foot43→6, raw-size13→6；下一真实秒4个contact后 foot51→10，size13→6。同样的触发与画图命令，保留真实房门、首领、屏外等标签。
- 390十二猫额外两帧同普通 workshop foot125→13,size29→13，实际主Canvas全命令、角色/标签、状态/触控区都相同。
- 36/36 `samePhaseStateTargets/directEqual/scopedEqual/fullEqual` 均真，scope/全命令/direct hashes 成对一致，所有首个不匹配字段为null。不存在因不同动画相位才出现的伪差异，因为各相位分别对应比；不同相位之间正常命令/姿态/标签可能不同，**未证明标签长时间位置连续性**。Stage3已有跳点和小字问题保持现有状态，未以取消信息提高跑分。

## 小型可复验文本

- `render-parity.py` SHA `8af68ed2c19819b0c12e8dbc1fec05d1bd67399a0bd28d6896a6cccc5abe0f9e`
- `render-parity-first.jsonl` SHA `eab9a4b557521c1542fb9b99813afe95f94619e705eac506f24f1094e91ec4b7`
- `render-parity-dense390.py` SHA `0792182f3312aba3265262c2353020b86800df1e03f54145cd2b6336c3ed8d8a`
- `render-parity-dense390.jsonl` SHA `8991ea47cc15df9b46d037bc8c6b2aebd3c6e6c83c3ca397119786dd8065ae09`

中央A/A误差带、独立ABA测量才是性能采用门，不以raw计数替代。试验期间未开第二浏览器或做额外跑分；已归还CPU。没有实际真机、完整发行、目视审美、安全区/帧稳定性、或完整地图和玩法 matrix 的通过宣称。
