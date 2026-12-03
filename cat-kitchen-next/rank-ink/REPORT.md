# 实时战斗等级／数量牌内可读性（11gdr，仅一个UI改动）

## 11gd当前实测问题（不是沿用旧RB数据）
参考此前实际观察《猛鬼宿舍》的单场景近物等级/资源反馈、[Apple 游戏UI](https://developer.apple.com/design/human-interface-guidelines/designing-for-games.md)、[游戏控件](https://developer.apple.com/design/human-interface-guidelines/game-controls.md)的直接交互/文字可读性及[Riot环境视觉层级](https://www.riotgames.com/en/news/valorant-shaders-and-gameplay-clarity)。只借鉴层级，不复制界面或素材；本轮没有重新截图、输出像素、声称目视或物理点合规。

从固定11gd（`852101afcfbbc63c1844e3398a9bc89842763de7`）在内存组装。使用既有独立公开的合法fixture生成器，以真实Rules.create/seat/经济/建造自然推进到map0, room3四号灶, advanced t110，12只存活可见来猫、wallet197、door90、HP27、shield1。无指定敌HP、敌数、时钟或胜负；本轮fixture SHA `47d879eca3e004a12059dbf38d1df18c664e143e6d687b087bc8bb5b5d678655`。同一真实状态在320×568和390×844实际H5重新打开。真实scope记录最终绘制文字、Canvas fillStyle、font、maxWidth、原牌rect、真glyph metrics、实际画布变换、真实控制与动态图集drawImage参数；不读取像素或截图。

原最终实际三种牌字均为600 10px sans-serif，320 CSS scale .8875 / 390 1.08333，所以仅8.875/10.833 CSS高（名义字号，非物理点）。原centerLabel统一扣10逻辑宽，实际单猫 `Lv4` 10px自然宽17.231却maxWidth17被压到17；多猫 `×10 Lv4` 同样10px，身份/等级文字在现有牌占位中仍有可用内部空间。首领原暖橘底#9d5330与实际米白#fff4d8色值对比5.166:1；原有深绿普通牌9.205:1，不需全局换色。此为实绘字号/对比缺口，不能据数值声称全部视觉问题已解决。

## 最小独立改动
仅`paintCombatLabel`的rank/count分支（不动device、doorHp、missing、保护、供电、回收/冻返、价格或HUD）：
- 不改变既有牌width、14逻辑高文字背板、17逻辑总高度、HP条、root、排序、分组、位置、碰撞盒、触点、镜头或资产。根据该真实牌的可用内宽w−4及实际墨迹height≤12，选12/11/10逻辑字号，居中到实际14高内；满足实际墨迹后自然宽绘字，不传maxWidth压字。如无可用TextMetrics或过长字符串实测装不下，原10px旧路径原样回退。缓存按Context/文本/宽度限制64项，仅字体测量复用；无全图性能认证。
- 首领文字仍“首领 Lv4”，为保留高度边界不强行放大；原暖橘底变深暖棕#70452f，米白文字不变、数值对比7.432:1，普通深绿底/血量颜色不动。首领有实际文字区别，不仅靠颜色。无新增板、浮层或画面元素。

## 实际测量结果（双宽一致性质）
|实际字词|原font及自然/最大逻辑宽|新实际font及自然宽|改善及保持|
|---|---|---|---|
|单猫 Lv4|10px，17.231／17|12px，20.678；无maxWidth压字|实际渲染横宽17→20.678，约+21.6%；墨迹高度7→9|
|合并 ×10 Lv4|10px，36.973／41|12px，44.367；无压字|宽+20%，墨迹高8→10；数量/等级信息不删|
|首领 Lv4|10px，40.010／42|10px，40.010；无压字|实际墨迹高12已达上限，不加字号；对比5.166→7.432|

前两者320真实名义字号8.875→10.65 CSS、390 10.833→13 CSS；首领保持8.875/10.833 CSS，仍不能称所有小屏文字已达理想或真实人眼验收。新全部墨迹实测最小边距左3.161、右2.835、上1、下1（逻辑px），不跨原牌边或HP条。仅报告数值测量：实际78/78 rank/captain/count样本在原矩形内（每种26），原牌位置完全不动。对比为实际不透明fillStyle色值的sRGB相对亮度计算，并非截图/实机光照对比测试。

## 真实入口、长数字与拥挤对照
- 两尺寸同一真实密集12猫t110前后各实际继续→活动128/208/288/368/448ms采样→真暂停／墙钟300ms固定raw、活动448不动→真继续→560/640/720/800/880ms，真动画及地图帧正常。每路3可信触摸。仅取0.88s真实战斗帧，不称再次跑完整局或跨多个规则tick；本轮screen-only rules字节相等。
- 单独受控的长数字显示压力：仅将合法fixture副本wallet设12345（非自然赚取、非玩法平衡或原用户真实档），实际320续档1可信触摸，128/208ms。真HUD显示12345、bold15px sans-serif、自然宽41.711原/新相等；×10与Lv4原语义仍显示，其他全部文字/目标相同。未声称其它价格/全部设施实测。
- 真6路通过、14可信触摸，26/26逐同相位实际状态raw、UI/页/room/clip、所有combat plate rect/标识/等级/HP等、真实图集drawImage顺序参数/变换/alpha SHA、所有真点击目标、其他文本及非目标combat plaque绘制合同完全等于原11gd；**没有增加牌跳动或额外占位**。原已存在拥挤/遮挡问题不因此宣称全消除；因为渲染墨迹仍在已有不透明板内，未新增任何牌外几何遮挡。所有路零 pageerror。
- 第一次原基线QA两个IIFE缺分号，导致参考hook未定义，未做生产变更；保留失败日志SHA `4080264fd36415868c02934240111660bc0c673eef060557ff9a39f4976423c9`。仅修QA连接分号，复跑真实原基线通过；本轮无候选败case。基线日志419,515B SHA `e670be17cb04be94de5a441473f9c2cbdfd81c90a2303bedcdbfac9e2adbf40e`，候选419,631B SHA `73376864a0d7d66d9d10c983752c04759ab975e02fdec6add6e49d9e2f661fee`。原始数值日志仅本地（不上传旧状态、媒体或截图），[复现QA](rank-ink-qa.py)封装本轮实际执行的基线、candidate、compare正文，封装和三正文全部语法验证；真实执行原正文，未为封装重跑整套。

## 固定源码及便携11gdr候选
固定生产源基底11gd不变，独立新增源码/启动器固定提交 `d5a088d0f624a44362e0c8755915a2feb5e04ab6`，逐文件GitHub正常提交并回读相等。

|独立文本|SHA256|Git blob|
|---|---|---|
|rank-ink.js|978641930f368a327621d0444a9425c5143e8a465ece870406f06eaf6a17fdbd|c37c05cb72757c481526dd144debb58934cf35de|
|rank-ink-adapter.py|472b41b9ed147eeaacacd0e929812235a7baf78928514f29f6eb445179ae0578|aa884dd64aaf8d9fc9c125d36f38e4a9badab9b5|
|assemble-rank-ink.py|4bbcad12eec05aaf1524cfe533a92c30ccf4d9cd9a7b5686b57abff2b920c97f|e847a295861afea037da9078b5b0aaa379ae50c3|
|rank-ink-qa.py|f174726c8822b27c31bb159d5bc491fa3457ef976669d69d898bd8054ee8a238|ea491261d908a67b0b35b135d800a5dc1359c522|

11gdr screen `ed2023ca505374ddd2d9c393b0e7b97c557f9a5680538213c1c29f890b6855f5`；entry `a4ab48887dab2065c46dea892e928a100f02fd0541248d954ca444dc949eacb5`（17,560,004B，只内存）；rules `48c27f661f37c3eb3f772796b6021c55cf27917ca00e0ad2e8265cde96f724ae`、host/native逐字等于11gd，45原媒体内容及顺序逐项相同，默认DPR同源，Node语法通过。无需为只改文字重跑性能负证。

实际启动器 `--stage 11gdr --serve` 本机HTTP/HEAD长度、320首页实际绘制、36图像对象解码、零pageerror；实际新启动器 `--stage 11gd`、`11g`、`11`、`10` 全部通过旧entry锁及45媒体不变。启动器SHA `bcafe854ac273e66e1843a471fe61e0e62860e1d8fb0e78127312182c5c3617f`。默认仍原Stage11，11gdr明确可选，旧版本不覆盖。没有新原画、旧媒体与完整工程传输、像素输出或受拒资料绕行。真实人工美术、首领剩余小字号、更多布局、真机/官方微信、真人和性能硬门仍未验；本轮仅此一项，达到预算停点。
