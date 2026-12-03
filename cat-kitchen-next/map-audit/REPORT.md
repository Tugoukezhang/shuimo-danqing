# Stage11gdrpm：把全览状态牌让出门槛与主厨（独立可选候选）

基线：当前真实固定11gdrp `a46cf0ce5d5ad87f8daa96c905136b58431a9be4`，不是历史RB几何数据。目的只限地图一项；默认仍11，未替换R50/main/旧候选。

## 外部对照和边界
- [Apple 游戏触控](https://developer.apple.com/design/human-interface-guidelines/game-controls.md)强调直接点对象、直接拖摄像机，减少压住游戏内容的控件；本轮保留实际整房触点和连续边缘 rail，不增加选择按钮。44/28pt是设计参考，不将浏览器CSS px冒称物理pt。
- [Riot 环境可读性](https://www.riotgames.com/en/news/valorant-shaders-and-gameplay-clarity)把玩法信息可辨识置于装饰之前；这里应先释放门口、人物和走廊，不拿填充面积代替可读性。仅取方法，不复制其资源。
- 原作对照沿用此前已观察的[猛鬼宿舍公开片段](https://www.bilibili.com/en/video/BV1pa411C7SP/)的大致单场景走廊/房间近物反馈。本轮没有重新查证其每一帧、不声称原作所有地图同布局，不复制资产。
- 本轮证据是**真实H5 Canvas绘制合同与真实浏览器触摸的数值记录**，无截图或图集像素读出/导出，几何测量不等于人工目视美术审查。

## 当前真实11gdrp全览：六组几何
合法Rules.create→novice种子123456+map→入房0→真实second迭代，map0/9/18分别t38/39/38门30厨65、有猫在场；不用强行改门/HP。测试320×568/390×844，DPR2，正常安全区。地图几何按2世界单位中心采样的墙房+11单位走廊半径并集与stage交集计，不是像素暗色占比。上下为地图外接边界到sceneClip的每侧CSS距离。重叠为状态牌与保守门/主厨/猫等矩形的交集面积（逻辑平方px，不是实际alpha遮挡）。

|图/尺寸|全览地图并集占stage|每侧上下留白CSS px|门/厨/猫/rail交叠旧→新（逻辑px²）|
|---|---:|---:|---:|
|0 / 320×568|55.81%|86.5|164.16→0|
|0 / 390×844|44.67%|180.9|164.16→0|
|9 / 320×568|48.34%|75.3|213.22→0|
|9 / 390×844|38.69%|167.2|213.22→0|
|18 / 320×568|48.51%|88.3|212.52→0|
|18 / 390×844|38.83%|183.2|212.52→0|

六组fit均100%几何并集、全部路网节点在viewport、等比例z=zy、rail未覆盖采样地图。聚焦/拖动后地图可视占stage分别约69–84%，局部与全图连续导航保持。**纵屏暗带由近方形完整地图与窄屏比例导致**；不裁完整房和路线、不拉伸地图、不用噪点/纹理/新面板假装增加内容。

## 一项修正及验收
原status贴房下沿，topology 0/9各三名真实厨在保守交叠；18四门和三厨交叠。实测可选房名下方的房内区域：距离已有格位中心最近32.7逻辑px以上（以状态牌下沿计），各房牌仍在本房点击区。仅district + fit且空间足够时把**已有**status牌放在房顶内y+5；若受裁剪条件不合适仍用原底部。文字、宽高、颜色、字重/大小、可购买/真实威胁/房名均未变化，无新增常显示UI。碰撞避让使用同一y计算；护盾inline fallback读取实绘状态牌矩形，避免旧底部幽灵定位。聚焦与workshop、选房大厅、夜访、世界坐标/原玩法不动。

真实H5测试：两尺寸三路网，每组旧/新各走继续守厨房→总图聚焦→CDP trusted原生触摸拖拽（起止origin实际变化）→rail最左/右填充边减/加zoom→视觉间隙中键fit→实际点房2→总图fit→回己灶。全部12/12通过；额外 map18/320 两路真实点门购买护盾126→114粮、盾5秒，fit和再次fit有真实护盾牌，旧牌y160.684→新牌y181.684，真实持续值相同；直接点状态牌中心实际进入房2再返回。额外2/2通过；synthetic unit仅验证独立inline fallback遵从输入的实际mapStatus矩形且无虚假行，不冒充真实复杂多护盾状态测试。

共14条路线、134个可信触摸/拖拽记录、104次画面状态采样，即52组A/B。52/52同相位raw save SHA、镜头origin/zoom、路网/格位/门厨位置、角色脚点与pose、状态和触点数组相等；视觉计时器两组存在16ms相位差，49/52图集drawImage参数SHA相等，其余3组处于同样计时差，调用数相等；不伪称逐像素或完全逐帧相等。12次fit/fit-again当前状态的原门厨猫重叠归零，状态牌无新设施/角色/门/等级牌/房名/rail矩形交叠；全部状态名和值一致，combat牌相等。护盾专用样本仍有盾5秒、原局部/聚焦画面与触点不变，非fit不涉及字体/颜色更改。

真实剩余限制：390×844 map0 聚焦时原房2状态牌与底rail交叠69.8逻辑px²，未扩大本轮修复至焦点模式；320 rail实际逻辑高44→CSS39.05，宽约40–52CSS，390实际高47.67CSS，宽约49–64CSS；未以逻辑尺寸冒称物理控件合规。近方形地图保证完整路网后，390全览并集只有约39–45%，相较取景完整度不能以无意义铺色解决。未全面验证27地图、极端safe-area、长文字或所有多个护盾组合、自然局/12猫压力全程；未拿旧跑分充当低端30Hz验证。新原图、手绘连续动作、真人试玩、真机、微信正式编译仍为硬门槛。

## 复现、回读和回滚
`map-current-qa.py` 和 `map-shield-qa.py` 是本环境数值QA驱动；从含 `stage11-regression-check`（本仓库cat-kitchen-next源码树）、合法 `R50-restored-clean` 和 `R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell` 的工作区运行，需 Python Playwright；指定 `--log stage11-regression-check/map-audit/新日志名.jsonl`，候选增加 `--candidate`；护盾指定 `--map 18 --width 320`。日志必须新路径，未包含原包/媒体或原图，只保留本机数值记录。普通用户仅运行离线启动器，无需Playwright。

实际候选组装并node --check成功，原ZIP SHA检查、原五输入相同、45嵌入资源逐字相同；实际 `--stage 11gdrpm --port 8771 --serve` loopback HEAD200（17560962 bytes）、390 H5真实打开、36图像解码、DPR2、零页面错误。11gdrp、无stage默认11、10分别实测原entry锁和45媒体相等；其余旧分支代码未改。用户README前三平台命令显式新候选；本机8810等任何空闲端口可用，不要覆盖旧存档。

|独立锁|SHA256|
|---|---|
|screen|e965a63a06b7bbb24ba18e74399dc93b9e0e397160e610c15523d34dff8cb023|
|entry|95a8128e9e1dfa978be6ce8c0017240ff7de30749029d6da7a57eddcbd05ddf9|
|rules|48c27f661f37c3eb3f772796b6021c55cf27917ca00e0ad2e8265cde96f724ae|
|host|4fce83a029913d0f824338d9fc5f769b606e49121b5670a50560d56d1aea41b2|
|native|ed54f25576af07ec35a46275db41c72c14101bba7efe4b987411aaa5c14e7fa9|
|adapter|09b0e6680feebdcb9e89d05e45449ef336d1fd7f94853b96957f4a7caa153190|
|composer|c8f790f4505b38c0e2851bf627f8a4394187d9b8b6fe9b4f56f4514dd8c25c9c|
|launcher|7fe21fcef5adc8becb550e8f4d60605ecd806509b9df60f933319dfd105f444d|

本机仅数值日志SHA（未上传日志原件）：baseline-v2 `6f0db11237dd3bfb4e94311854aa042535eb00339e104c0ab43919d439d6cfdf`，candidate `32a0d389c96ec0b50aaaee3fe76dbfaa694a1a5bdb0a4e0d01bdfea465cb1002`，shield-baseline `c98900bd9ca6162b30a975258f7be52bf471bff1c39b9b22e670e23ecdf4777f`，shield-candidate `91ad18535f0f75c94054b4636b9aeff3d861f2c04e18dca22560c727020e1d45`。首次QA误把空房当地可入占用灶且模式保留为fit，另一次方向被相机clamp，保留早期失败数值本地，不把测试假设错误当产品bug；上述正式数据来自修正后的6×2同流。仅发布独立新增代码、测试和报告，不发布R50、45媒体、密钥或以前被拒内容。
