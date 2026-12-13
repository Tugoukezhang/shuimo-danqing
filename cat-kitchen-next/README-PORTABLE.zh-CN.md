# 《别让猫进厨房》 · 灯火晚餐

## 12 月 13 日 · 双击即可玩的独立版

[下载离线游戏 ZIP](https://github.com/Tugoukezhang/shuimo-danqing/archive/d1023f0f8fdc2fede2cad0dce774a4c0603ccbe2.zip)　·　[玩法与存档说明](https://github.com/Tugoukezhang/shuimo-danqing/blob/d1023f0f8fdc2fede2cad0dce774a4c0603ccbe2/README.md)　·　[下载复测与验收记录](lantern/QA.zh-CN.md)

解压后用浏览器打开根目录的 `index.html`。这款独立 H5 版含守灶、章节和两种夜访，无需准备原包或安装开发工具。已把从上方链接实际下载的游戏页放入全新目录，在断网浏览器里复验。它采用单独的新规则、角色绘制与存档。保留旧进度请继续使用下方原开发线的启动方法。

---

## 12 月 12 日 · 原开发线与画册

[下载含画册的固定源码 ZIP](https://github.com/Tugoukezhang/shuimo-danqing/archive/23812396eea3649f2185dfa7d7ce9d88197143f8.zip)　·　[单独下载离线画册](https://github.com/Tugoukezhang/shuimo-danqing/raw/23812396eea3649f2185dfa7d7ce9d88197143f8/cat-kitchen-next/supper/index.html)　·　[本次完整验收记录](supper/QA.zh-CN.md)

**先看画面**　解压 ZIP，进入 `cat-kitchen-next/supper`，双击 `index.html`。也可以只下载这个 HTML，用浏览器打开。若网页显示源代码，请另存为 `index.html`。不需要联网、安装软件或准备 R50。切换窗边、庭院、温室、钟楼、特效五个页签，在房间内点“看看另一间”查看四套陈设。支持暂停、单步和长短屏。画册使用本版绘制代码，只演示美术与动作。

**玩完整对局**　下载并完整解压上面的源码 ZIP，另准备自己已有的 `kitchen-R50.zip` 以及从该原包解压、内含 `play.html` 的 R50 文件夹。公开增量不含 R50、原图集和音频。安装 Python 3.10+ 与 Node.js 20+，进入 `cat-kitchen-next` 目录打开终端，将两个输入路径改成实际位置。启动游戏无需 npm 或 pip 安装。

### Windows PowerShell

```powershell
py -3 -X utf8 .\tools\launch-local.py --r50-zip "D:\Games\kitchen-R50.zip" --base "D:\Games\R50" --stage supper-20261212 --port 8786 --serve
```

### macOS 和 Linux

```bash
python3 -X utf8 tools/launch-local.py --r50-zip "$HOME/Games/kitchen-R50.zip" --base "$HOME/Games/R50" --stage supper-20261212 --port 8786 --serve
```

终端确认 `supper-20261212`、`originalMediaIdentical` 为 45 且显示 `Local H5` 后，使用**运行命令的那台电脑**打开 [http://127.0.0.1:8786/](http://127.0.0.1:8786/)。服务只连接本机，按 Ctrl+C 停止。原包 SHA-256 为 `7b7f33ebc7a07751d73c0da9e4df0ccc5f40aa4b6914ffa9880a93727081c12f`。本次 H5 入口 SHA-256 为 `254461a56e3a1a685e4a0bd2f592ff4898b3f036463d881e18b09a54bd9e79ee`。

**本次变化**　橘猫伸爪与窗景、三组厨房与走廊、房间与门厨状态、设施选择及换行、衣橱动作、夜访界面、攻击与受击缓冲、六种事件特效和烹饪蒸汽。两条新档流程与旧版对照的阶段和结算存档相同。390 宽首页的帧间隔偏长，仍需真机检查。完整手绘动作、微信正式编译、iPhone 与安卓实机及真人试玩尚待验收。

**保留旧版**　省略 `--stage` 仍启动 Stage11。上一版可用 `--stage studio-20261212 --port 8783 --serve`，12 月 4 日的试玩可用 `--stage playtest-20261204 --port 8782 --serve`。端口不同，浏览器本地进度分别保存。要续玩旧进度，请回到当时的端口和浏览器。

---

## 上一版 · 窗边的晚餐

[下载 12 月 12 日固定试玩源码 ZIP](https://github.com/Tugoukezhang/shuimo-danqing/archive/54e255dacc18864970ad30433098a1e4b95c88b6.zip)　·　[阅读新旧对照与验收边界](studio/QA.zh-CN.md)

**先看画面**　解压后进入 `cat-kitchen-next/studio`，直接双击 `index.html`。浏览器会自动加载旁边的四份 JS，请保留在同一目录。这一页无需 R50 或安装软件。可以看窗景、庭院、温室、钟楼，切换长短屏，暂停或逐帧看橘猫和四种特效。样片调用新版的实际绘制函数，未包含战斗、存档和原角色图集。

**实际试玩**　准备自己的原版 `kitchen-R50.zip` 和解压后含 `play.html` 的 R50 文件夹。源码 ZIP 只提供增量、启动器和美术样片，不含原包及其 45 项媒体。安装 Python 3.10+、Node.js 20+，打开 `cat-kitchen-next` 所在目录的终端，按本机位置改两个输入路径。无需安装 npm 或 pip 依赖。

### Windows PowerShell

```powershell
py -3 -X utf8 .\tools\launch-local.py --r50-zip "D:\Games\kitchen-R50.zip" --base "D:\Games\R50" --stage studio-20261212 --port 8783 --serve
```

### macOS 和 Linux

```bash
python3 -X utf8 tools/launch-local.py --r50-zip "$HOME/Games/kitchen-R50.zip" --base "$HOME/Games/R50" --stage studio-20261212 --port 8783 --serve
```

终端出现 `studio-20261212`、`originalMediaIdentical` 为 45 和 `Local H5` 后，在本机打开 [http://127.0.0.1:8783/](http://127.0.0.1:8783/)。服务仅绑定回环地址，按 Ctrl+C 停止。原包 SHA-256 为 `7b7f33ebc7a07751d73c0da9e4df0ccc5f40aa4b6914ffa9880a93727081c12f`。如使用下载的 ZIP，请完整保留项目所有子目录。

本版运行入口 SHA-256 为 `4a23d6e128ad6ac3b88463c03203f3b98fd665af185be98d622e1a7afe1b7a12`。规则和原媒体沿用 12 月 4 日试玩版。保留旧版参数，省略 `--stage` 仍为 Stage11。回到上版只需将命令末尾换成 `--stage playtest-20261204 --port 8782 --serve`。浏览器以端口区分本地存档，切换端口后进度会分别保存。微信开发者工具正式编译、iPhone 与安卓设备表现、真人体验及连续手绘帧仍待验收。

---

## 12 月 4 日历史试玩与回滚

**固定源码 ZIP：[点击下载 playtest-20261204](https://github.com/Tugoukezhang/shuimo-danqing/archive/83cc84deb9ff9d30294291305471821b2480f356.zip)**（提交 `83cc84deb9ff9d30294291305471821b2480f356`；包括新启动器与测试/说明，不含原 R50 完整工程）。解压后进入其中的 `cat-kitchen-next` 目录；不要仅下载单个启动脚本。

**`playtest-20261204` 是 `11gdrpmfrwhetmtavr` 的易记别名，产品字节完全相同。** 推荐端口8782；不指定 `--stage` 仍是原 Stage11，所有旧 `--stage` 参数保持。原产品锁固定在 `f3651dea8190ea5850c30257132b6dd3c0dcac79`，新增仅别名、验收和说明，不是新独立游戏安装包。

**你仍需要从自己的 ChatGPT 文件库/已有本地备份获取原始 `kitchen-R50.zip`，并正常解压它。** GitHub 仅提供独立增量源码，**源码ZIP本身不能直接试玩，不含原 R50 整包或45项原媒体**。完整目录解压后进入 `cat-kitchen-next`。参见下方原包哈希和依赖。安装 Python 3.10+、Node.js 20+ 即可，不需要 pip/npm/Docker。

照抄（替换成实际 R50 ZIP 与解压目录）：

Windows PowerShell：
```powershell
py -3 -X utf8 .\tools\launch-local.py --r50-zip "D:\Games\kitchen-R50.zip" --base "D:\Games\R50" --stage playtest-20261204 --port 8782 --serve
```

macOS / Linux Terminal：
```bash
python3 -X utf8 tools/launch-local.py --r50-zip "$HOME/Games/kitchen-R50.zip" --base "$HOME/Games/R50" --stage playtest-20261204 --port 8782 --serve
```

看到 `requestedStage: playtest-20261204`、`stage: 11gdrpmfrwhetmtavr`、`originalMediaIdentical: 45` 和 `Local H5` 后，同一台电脑打开 [http://127.0.0.1:8782/](http://127.0.0.1:8782/)。这是浏览器 H5 阶段试玩候选；**未达到上线、真实手机性能、新原画/连续手绘帧和微信正式编译硬门。**

[一页试玩更新与组合验收记录](qa/PLAYTEST-20261204.zh-CN.md)。Stage11 固定产品源码 `bcc6e920382258e42548d82c6fed62108f026c9e`；Stage10 固定回滚 `d6ddd4d12953d683f4c15a5268f8908b4ba0aec9`。

## 一、只准备三样东西

1. 本仓库固定提交的源码 ZIP（GitHub 的 Source code ZIP，**不是 R50 完整包**），解压后进入 `cat-kitchen-next` 目录。其 `tools/launch-local.py`、`src/`、`aid/`、`tutorial/`、`scout/` 和 `combat/`、`ui/`、`game/`、`release/`、`ground-effects/`、`causal-vfx/`、`readability/`、`stage10/`、`stage11/` 必须一起保留，不能仅复制 stage11 目录。如要启用可选的11g，一并保留 `gutter-refund/`；11gd 另保留 `dynamo-refund/`；11gdr 再保留 `rank-ink/`；11gdrp 还需 `purchase-ink/`；11gdrpm/11gdrpmf/11gdrpmfr 保留 `map-audit/`；11gdrpmfrw/11gdrpmfrwh/11gdrpmfrwhe 保留 `motion-audit/`；11gdrpmfrwhet 再保留 `hud-audit/`；11gdrpmfrwhetm 另保留 `menu-audit/`；11gdrpmfrwhetmt/11gdrpmfrwhetmta 保留 `tutorial-audit/`；11gdrpmfrwhetmtav 再保留 `splash-audit/`；最新11gdrpmfrwhetmtavr 保留 `settlement-audit/`。建议保留完整 `cat-kitchen-next` 源码目录。
2. 自己合法持有的 **原始 `kitchen-R50.zip`**（不经本仓库获取）。SHA256 必须为：

   ```text
   7b7f33ebc7a07751d73c0da9e4df0ccc5f40aa4b6914ffa9880a93727081c12f
   ```

   自己正常解压已有原包到单独文件夹，例如 `R50`。实际原包顶层是 `play.html` 和 `wechat/`，请把含 `play.html` 的目录作为 `--base`。启动器仅以只读方式确认原 zip 与已解压的 `play.html`、`wechat/screen.js`、`rules.js`、`game.js`、`game.json` 五项完全相同。
3. Python **3.10+**（必须以 `-X utf8` 启动，保证中文及跨平台编码一致）、Node.js **20+**（命令 `node` 在 PATH 上）以及现代桌面浏览器。**不需要 pip install、npm install、Docker、云账户或在线服务**。本轮实际测试 Python 3.12.16 与 Node v24.22.3；不是对所有 Python/Node 版本组合的全面认证。

## 二、一条启动命令

以下命令均从解压后的 `cat-kitchen-next` 目录执行；将 R50 路径改为自己的真实路径，路径带空格也保留引号。

### Windows（PowerShell）

```powershell
py -3 --version
node --version
py -3 -X utf8 .\tools\launch-local.py --r50-zip "D:\Games\kitchen-R50.zip" --base "D:\Games\R50" --stage playtest-20261204 --port 8782 --serve
```

没有 `py` 命令但已安装 Python 的计算机可将 `py -3` 替换为 `python`。若想只独立核对原包 SHA256：`Get-FileHash -Algorithm SHA256 "D:\Games\kitchen-R50.zip"`。

### macOS / Linux（Terminal）

```bash
python3 --version
node --version
python3 -X utf8 tools/launch-local.py --r50-zip "$HOME/Games/kitchen-R50.zip" --base "$HOME/Games/R50" --stage playtest-20261204 --port 8782 --serve
```

若只想独立核对原包：macOS `shasum -a 256 ~/Games/kitchen-R50.zip`，Linux `sha256sum ~/Games/kitchen-R50.zip`。启动器本身已强制执行该校验。

见到 `requestedStage: playtest-20261204` 和 `stage: 11gdrpmfrwhetmtavr`（JSON中为字符串）、`originalMediaIdentical: 45`、完整哈希以及 `Local H5: http://127.0.0.1:8782/` 即启动最新候选成功。在**同一台电脑**浏览器打开 [http://127.0.0.1:8782/](http://127.0.0.1:8782/)；保持命令行进程运行，Ctrl+C 停止。

上面的命令直接体验 playtest-20261204（等价于旧参数 `--stage 11gdrpmfrwhetmtavr`）；无 `--stage` 时程序仍默认原Stage11。体验旧版时，把示例中 `--stage playtest-20261204 --port 8782` 整段替换为所选旧版及不同端口，如 `--stage 11gdrpmfrwhetmtav --port 8781`。删掉 `--serve` 即仅组装、校验、打印摘要，不启动服务器。若8782已被本机其它程序占用，改为未占用端口（例如8783）并打开对应本机地址。

启动器不会解压、改写、生成独立 HTML 文件、复制、导出或上传原 R50 和任何原媒体；组合页面仅在内存生成，并仅对当前电脑的 `127.0.0.1` 浏览器开发预览开放。不向其他机器联网提供页面，不开放本地文件目录，不创建完整资源包。需要换电脑时仍必须有你自己合法持有的原始 R50 输入及源码。

## 三、核对成功指标及安全回滚

所有模块沿用原 manifest 的对照 SHA、精确锚点、冲突检查及 Node 语法校验。最后额外验证原 HTML 与组装后的45个内嵌 media token 数量和**逐项内容/顺序**完全相同，不把旧媒体打印出来。

|固定指标|Stage11|Stage10|
|---|---|---|
|原媒体保持|45/45|45/45|
|entry UTF-8 bytes|17,549,241|17,530,642|
|entry SHA256|c1a15e78fb9e081478c8b34f79f60a550dc1bfc78d5302aef8165d0c3a988d76|f45888803818722096dc8c1c2448a355921f687db8c328ce05803ea94dc62981|
|screen SHA256|c56e68fbf4edc4afbd7aa18d6272116426d7aa68fdfe4fa8ba10b41759e4e205|75e192607a29e953570ecad333a9190b51198891e5beb634abe1eada147fc897|
|rules SHA256|a80d659fcb334201634d6e3d0002ce22520469ca1ee176c0efdb56320209dea4|8e91bde3ddbf76029493b14f2ae2b2e43501c01295b762400313e3a6fe25a941|

host SHA256 两者均为 `4fce83a029913d0f824338d9fc5f769b606e49121b5670a50560d56d1aea41b2`；native SHA256 均为 `ed54f25576af07ec35a46275db41c72c14101bba7efe4b987411aaa5c14e7fa9`。

Stage10 回滚演示：将上面命令的 `--stage playtest-20261204 --port 8782` 替换为 `--stage 10 --port 8766`（保持 `--serve`），打开 [http://127.0.0.1:8766/](http://127.0.0.1:8766/) 即可用同一原 R50 组装 Stage10。端口不同，浏览器站点存档通常隔离；不要清空现有浏览器站点数据或删除原包，不强行跨版本迁移存档。回滚没有覆盖 Stage11、R50 或 main。若组装器报 ZIP/输入/manifest/SHA 错误，先检查原包版本、路径、固定源码是否完整；**不要改哈希来绕过检查**。

## 四、H5 与微信小游戏正式编译不是一回事

这个启动器是浏览器 H5 的本地开发及回归入口。它会校验 native 源的锁定 SHA 和已有 release manifest，但**不生成可提交的微信项目/分包、没有上传微信，也没有真机认证**。不能把原 R50 直接导入后称为 Stage11。正式微信小游戏发行需在合法具备游戏原项目、媒体、AppID 和官方微信开发者工具的环境内，对增量按 release 等 manifest 完整集成，进行微信真实编译、分包和资源加载校验，以及 Android/iPhone 真机、真人试玩。当前没有这些验证的结果，不能视为已上线。

## 五、此次跨电脑入口的真实验证（2026-12-03）

- 新隔离目录从固定 Stage11 GitHub 源逐项回读了 **143 个最小组装依赖文本**，不依赖以前云电脑的临时修改、证据日志或别名目录。原 zip SHA 和五个展开输入匹配；Windows/macOS 未在实机重复运行。
- 实际命令 `python -X utf8 tools/launch-local.py --r50-zip ... --base ... --stage 11 --serve --port 8765` 启动成功，精确匹配上述5个组件SHA、17,549,241 bytes以及45/45 media。
- 用用户入口的真实本机 HTTP：GET 200，HEAD 长度正确，非页面路径404；390×844、DPR2 的 Chromium 实际加载和绘制首页，canvas 780×1688、36个图像对象均已解码（不等于45个内嵌媒体token数量），真实出现“别让猫进厨房”“开始守灶”“猫咪夜访”“清晰画质”等渲染文字，零 pageerror。无截图或原画导出。
- 实际执行 `--stage 10` 的仅校验模式，5组件SHA均匹配，17,530,642 bytes、45/45 media。没有运行额外完整局或大量性能测试。
- 此前Stage10/11启动验证所用启动器 SHA256：`fce8356822be1ceebe356c56fab0c4d5da8b2fa6cd1f7496fa3a12d975bec066`。前一阶段详细证据见 [Stage11恢复报告](qa/checkpoint-causal-stage11-recovery.md) 及 [RB12恢复台账](qa/r50-rb12-restoration-ledger.md)。

这个目录的发布是**源码增量的持久恢复点**，不是将原工程和45媒体一并打包的完整试玩工程，也不是正式发行版本。

## 六、可选候选11g（仅新增实际回水槽返粮反馈）

在相同原R50和同一启动命令中，将最新示例的stage/port参数替换为 `--stage 11g --port 8767`，有 `--serve` 时在本机打开 [http://127.0.0.1:8767/](http://127.0.0.1:8767/)。不加参数依然默认原Stage11；可显式 `--stage 11` 回到它，`--stage 10` 回到稳定回滚。不同端口存档隔离，不删除旧档。

仅在真实落空水弹产生回水槽返粮、有对应真实flight、实源设施仍存在且有安全位置时显示一次短暂“回收+N”，不改规则公式、不替换其它特效。冻水轮未改。

|11g固定指标|实际摘要|
|---|---|
|screen SHA256|684b3c0b84c198b360b16cb6572f65ed9cca680894e990b5705e0e633caad124|
|rules SHA256|d7f890ec54368b5842496e54df6995101983599eb7b604c6edfd53269b076e6e|
|entry SHA256|7f5eb5c3b8b921211f3514a3816ec7d46c2462cac2897c5fdca68d7a70361ebf|
|entry bytes|17,554,046|
|原媒体/host/native|45/45逐项相同、host/native完全不变|

此前11g启动验收所用启动器 SHA256 `cc0dabcb4358bfcdb033d857765f3a1df6a37b44093c6c6dede5f4324e7eedbb`，实际运行11g本机HTTP、320首页/36解码图像/零页面错误；真实双宽前后44触摸、18/18原状态等值；新启动器Stage11和Stage10两分支实际校验均得到原SHA。证据见 [回水槽专项报告](gutter-refund/REPORT.md)（`c9c491c95289ade70aeb953327e183587a36d2ce`）。这仍是需要自己合法原R50的独立增量候选；未新增原画媒体、未编译正式微信或完成真机/真人验收。

## 七、可选候选11gd（回水槽 + 冻水轮真冻结返粮）

相同原R50，将最新示例的stage/port替换为 `--stage 11gd --port 8768`；有 `--serve` 时本机打开 [http://127.0.0.1:8768/](http://127.0.0.1:8768/)。默认仍Stage11；`--stage 11g`、`--stage 11`、`--stage 10` 保留旧锁，使用独立端口可隔离存档，勿自行迁移或清空原档。

只新增原规则确实发生的满供冰喷冻结存活猫时冻水轮对应的食材返还，源槽旁短暂“冻返+N”；不加电气供给、不改战斗/奖励数值、同拍回水槽已显则优先它，不重叠、不新增常显面板。

|11gd固定指标|实测值|
|---|---|
|screen SHA256|b775cc1ce576b3567c6bba7a2ecade2329ed928fd59eca3d28f5e82be0272035|
|rules SHA256|48c27f661f37c3eb3f772796b6021c55cf27917ca00e0ad2e8265cde96f724ae|
|entry SHA256|ca3776a61be5dace79548f27cc895b44a2e30d9edf018b37170eabe925a62835|
|entry bytes|17,558,623|
|原媒体/host/native|45/45逐项相同、host/native完全不变|

此前11gd验收所用启动器 SHA256 `3682eee58c6bad8dc9ebf64f8bfe2fc47dead1432d491ff9405964aed947c2d4`，11gd实际本机HTTP/390首页/36图像解码/零页面错误；实际11g/11/10三回滚锁均通过。同尺寸专项真实前后62可信触摸、34/34原状态等值；21同相位原画布数值严格相同，另13相差16ms，保留原生产到期证据。详见 [冻水轮报告](dynamo-refund/REPORT.md)（`b428535a18f5451c9a489f5bfad426f1670407dc`）。这是依赖自己合法R50的增量，不是发布原资源完整安装包或正式微信真机认证。

## 八、可选11gdr（保留11gd并改善等级牌内部文字）

原R50及同一命令，将最新示例的stage/port替换为 `--stage 11gdr --port 8769`，有 `--serve` 时在本机打开 [http://127.0.0.1:8769/](http://127.0.0.1:8769/)。默认Stage11仍不变；`--stage 11gd`、`11g`、`11`、`10` 全保留并实际核验旧锁。不同端口隔离浏览器存档，勿覆盖原档。

只改善敌猫原等级/数量牌内字体（有真实空间的10→12逻辑px，无压字）及首领深暖底对比，原牌/HP条/地图/动画/触点/战斗数值不动。实际12猫同态、×10等级数量与受控五位钱包显示前后26/26帧原状态/图集绘制/触点/牌矩形相同；78/78新文字墨迹在原板内，14可信触摸通过。没有目视或真机认证。

|11gdr固定指标|实际摘要|
|---|---|
|screen SHA256|ed2023ca505374ddd2d9c393b0e7b97c557f9a5680538213c1c29f890b6855f5|
|entry SHA256|a4ab48887dab2065c46dea892e928a100f02fd0541248d954ca444dc949eacb5|
|entry bytes|17,560,004|
|rules/host/native|逐字等于11gd，45媒体逐项不变|

此前11gdr验收所用启动器SHA256 `bcafe854ac273e66e1843a471fe61e0e62860e1d8fb0e78127312182c5c3617f`。实际11gdr本机HTTP/320首页/36图像解码/零页面错误，四旧回滚锁实际通过。详见 [等级牌报告](rank-ink/REPORT.md)（`28db472f3ad9513f3c10c733e1251e7ed29febd4`）。这仍然是依赖合法自有R50的源码增量，不是含原资源的完整发行包、真实手绘或微信真机认证。

## 九、旧可选11gdrp（建造确认按钮对比与真实禁用状态，保留回滚）

把上文对应系统完整命令的 stage/port 替换为 `--stage 11gdrp --port 8770 --serve`，此前已经实际通过本机入口。保留原程序默认Stage11；旧版 `11gdr/11gd/11g/11/10` 使用上述替换方式及不同端口。

仅建造支付主按钮暖色状态，真实“缺15食材”与合法支付文字/触点/价格/状态/其他卡片、地图、动作不改。实际可购对比3.924→7.235，禁用3.834→6.603且去掉与可买相同的金色激活线。两宽64真实触摸、20/20同相位原始状态/几何及其他实际画布数值等值。受控五位数字只验证显示，不是自然收入。

|11gdrp固定指标|实际摘要|
|---|---|
|screen SHA256|07a6297da748ba5f3562d8a92b9f8c33879ba42d2ba1d733984e0ac2d8d4e29a|
|entry SHA256|474301130722c1e1172320007babbde0d390e754b82dac30189d03394c8c985e|
|entry bytes|17,560,666|
|rules/host/native|逐字等于11gdr，45媒体内容/顺序不变|

当时启动器SHA256 `b7de2e4c47d87ffa7e6cf9ccb8745753d751c799b7553db702b63054a26aaa8b`，实测8770本机HTTP、390首页、36图像解码、零页面错误，五旧回滚锁实测通过。见 [建造确认专项报告](purchase-ink/REPORT.md)（`b0b41e46709006eff459c1e6ddd964440d63eba5`）。仍是需要自己合法原R50的独立增量源码，未发布原素材/完整工程、未完成人工美术、微信正式编译或真实设备认证。

## 十、旧可选11gdrpm（保留回滚）—（只修复全览状态牌遮挡）

把本文开头对应系统命令的stage/port换为 `--stage 11gdrpm --port 8771 --serve`。全览时既有状态牌归到各房名称下方，避免盖住门和主厨；门、厨、猫数、备用灶/粮、护盾原信息保留。聚焦、局部战斗及地图本体不动；不裁路、不填暗带、不增加面板。双宽三路网实测，详见 [地图专项报告](map-audit/REPORT.md)。

- screen SHA256 `e965a63a06b7bbb24ba18e74399dc93b9e0e397160e610c15523d34dff8cb023`
- entry SHA256 `95a8128e9e1dfa978be6ce8c0017240ff7de30749029d6da7a57eddcbd05ddf9`
- rules/host/native 与11gdrp逐字一致，45原嵌入媒体逐字一致；启动器 SHA256 `7fe21fcef5adc8becb550e8f4d60605ecd806509b9df60f933319dfd105f444d`。
- 默认仍原Stage11；11gdrp/11/10回滚保留。A/B是H5模拟真实触摸和Canvas几何证据，不是人工目视、原画、微信正式编译或手机认证。

## 十一、旧可选11gdrpmf（聚焦状态牌避让导航，保留回滚）

把开头对应系统命令stage/port替换为 `--stage 11gdrpmf --port 8772 --serve`。聚焦状态牌与房名同一锚定区，随摄像机连续移动，不等碰到rail才跳牌。390×844 map0原聚焦69.8逻辑px² rail遮挡降0；真实拖拽/缩放的更大交叠也归零，三拓扑双宽实际流程通过。全览版已有布局不动，所有现有地图、状态、触点与规则保留。见 [聚焦专项验收](map-audit/FOCUS-REPORT.md)。

- screen SHA256 `b0064dc86ec53b50a5264ff61399884912573a7aa0c2fa374081fdc609d37f00`
- entry SHA256 `67376c521f7c95c7cb188d93f347f961770e8345c3669f47d662dd769164c851`
- rules/host/native与11gdrpm逐字一致、原45媒体逐字一致；启动器 SHA256 `14c3168e35cb3d2115d16fa20adb70f2da2211aa063ac1eef857045dde77bc36`
- 原无stage默认11；旧全览候选11gdrpm/11/10实测回滚。仍为本地H5数值测试，非目视原画或官方微信真机认证。

## 十二、旧可选11gdrpmfr（小屏地图rail真实触控，保留回滚）

把开头对应系统命令的stage/port换为 `--stage 11gdrpmfr --port 8773 --serve`。在同一rail内平衡三个既有按钮的实际宽度；全览且地图下方有安全余量才增加6逻辑高度，聚焦拖动区原样。320常规全览三键实际至少44.375×44.375 CSS px，聚焦仍高39.05 CSS，极端安全区仍低于44；不冒称物理pt设备认证。两宽三拓扑及320安全区真实触摸通过，详见[rail专项报告](map-audit/RAIL-REPORT.md)。

- screen SHA256 `055544d2c52839855fc424b7337b0401f6e9cd41b1ca2e5ac798b8cc6710f234`
- entry SHA256 `9930dd0f062a1379860f3ab181aec8122796b5aef2f5cb795da0e6c43e92bd40`
- rules/host/native及45原媒体不变；启动器 SHA256 `a86a0dfb51010dea4f6cd4cb1384f89dcdd94e484b06a340d0b84e9c8c4cb716`。
- 无stage仍默认原11，11gdrpmf/11/10实际回滚锁保留。仍为已有原R50的离线增量，不是新原画或真机/微信正式发行包。

## 十三、旧可选11gdrpmfrw（单行走路姿态衔接修复，保留回滚）

把开头对应系统命令stage/port换为 `--stage 11gdrpmfrw --port 8774 --serve`。单走路姿态猫咪以前会被步态相位强制切到待机图；真实掘地猫双宽各12/41错误取图，本候选0/40。移除强制错误切图，不增加、形变或再造手绘帧；现有橘猫原多帧动作、脚点、接触、规则及技能/受伤状态不改。双宽真实暂停、刷新、自然终局验证，见[动作专项报告](motion-audit/REPORT.md)。

- screen SHA256 `56448ab527fa663bb540b8d5bd7963e0ce90c7dfaf519506c9590fc5bde6d01e`
- entry SHA256 `08a7f2526b22b80e1147dfbea648d55f90354926f7eef178a2d4bc8d7d12e815`
- rules/host/native及45原媒体不变；启动器 SHA256 `20d6073e816eb5bd286b28b105ca6731ed9e9c41fc475c4c6dac0f0c12f01d38`
- 无stage仍默认原11，11gdrpmfr/11/10实际回滚。缺连续手绘帧、原画、真机/正式微信的门槛依旧，不冒称性能或视觉上线通过。

## 十四、旧可选11gdrpmfrwh（单实际水弹受击时序，保留回滚）

把开头对应系统命令stage/port换为 `--stage 11gdrpmfrwh --port 8775 --serve`。仅在唯一正式分配的真实活体单水弹确有直接伤害且无混合被动伤害时，让已有受击动作从原水弹抵达而非固定280ms开始。双宽真实普通门攻击/单喷水命中时序，提前样本各12→0；真实源、接触时间、原脚点、规则、原画不变。未知来源/混合和旧存档的原fallback保留；并未新绘制爪尖或手绘帧。详见[受击专项验收](motion-audit/DIRECT-HURT-REPORT.md)。

- screen SHA256 `782341805dc7b8ff42041a619a7e0f93990492db4ec03a4a87d39ae6fdd06a92`
- entry SHA256 `b4b6df0a39b70a006fac24a696ed76fd205a28da77da79b93bad8d4f33b0c93d`
- rules/host/native及45原媒体不变；启动器 SHA256 `2daea296f0513dd8f35b7746e97727933c1e3a0e34b5e743b473bbe6a020ff90`
- 无stage仍默认原11；11gdrpmfrw/11/10真实回滚。仍缺连续手绘原帧、目视、真机、官方微信，虚拟时序不冒称流畅性能认证。

## 十五、旧可选11gdrpmfrwhe（已证实过期的受击不重播，保留回滚）

把开头对应系统命令stage/port换为 `--stage 11gdrpmfrwhe --port 8776 --serve`。仅在有明确唯一直接水弹回执、受击已结束且结束HP未被后续事件改变时保存独立本机视觉过期证明，绑定原主存档精确内容；不改原主存档键、规则或图集。两尺寸实际保存退出同会话继续与真实刷新各14次旧受击→0；未到达的反例不删除，仍保留旧回退。视觉辅助记录为可失效的本地sidecar，下一拍或存档不匹配清理，未上传玩家存档内容。详见[过期受击报告](motion-audit/EXPIRED-HURT-REPORT.md)。

- screen SHA256 `be8c24c6a337ab57dd7e2c4f351d327c5acf174a9decead6ce7d20e993682ef3`
- entry SHA256 `1788b892ae656b0c70455ce4aade557a71bff29b052236ab5529e3f93318b167`
- host/native 因同一机制可选侧存适配而更改，rules、原45媒体、原主存档不变；启动器 SHA256 `43f4af164e9bab87f2977b6d21702db506fc1ca9b3a012c91988f1802807d27f`
- 无stage仍默认原11；11gdrpmfrwh/11/10真实回滚。没有新手绘帧、真正设备或正式微信编译认证。

## 十六、最新可选11gdrpmfrwhet（房名/难度文字交叠）

使用开头对应系统命令 `--stage 11gdrpmfrwhet --port 8777 --serve`。只调整实战房名基线，把实际房名与难度两行约78逻辑px²交叠降0；无字号压缩、面板或按钮增大，实测本灶与长援建标题不裁切。320/390及安全区、12345受控长数字、真实钱包/总图/暂停触控通过，详见[HUD报告](hud-audit/REPORT.md)。极端安全区的小字号限制仍在，非物理设备认证。

- screen SHA256 `040a31be471072d01a1f9dcc219e417b03af4de0e0a606f996e8f5d2cde4834f`
- entry SHA256 `e8b3863971510e76240fc4c8281fd68e364b17773140c3381200b3103186637a`
- rules/host/native同11gdrpmfrwhe、45原媒体不变；启动器 SHA256 `f67407cf0077cd8e0626b927ff88073658f584494448e5001d619b39cd426c1d`
- 无stage仍默认原Stage11；11gdrpmfrwhe/11/10回滚实测。无新原画、真人目视、真机或微信官方编译认证。


## 十七、最新可选11gdrpmfrwhetm（首次选房房牌）

使用开头对应系统命令 `--stage 11gdrpmfrwhetm --port 8778 --serve`。普通难度与章节入口均复现首次选房铜壶工坊的格位/门边/距离状态牌被缩放栏盖住；本次只将选房时的状态行跟随房名，320/390 两宽确认消除文字交叠，状态、可点房间、镜头、图集、按钮均不改。详见[首次入口报告](menu-audit/REPORT.md)。


## 十八、最新可选11gdrpmfrwhetmt（新手误点空格恢复）

使用开头对应系统命令 `--stage 11gdrpmfrwhetmt --port 8779 --serve`。修复新手误进非推荐格设施列表/报价后，底栏提示仍让玩家点已停用的金边；现在先提示真实可点击的返回列表/关闭，恢复后再点金边及原价。实际首次来猫、建喷扣粮、暂停、保存退出、刷新和续玩都复验，规则不变。详见[新手教学报告](tutorial-audit/REPORT.md)。


## 十九、最新可选11gdrpmfrwhetmta（首次来猫时的直接操作引导）

使用开头对应系统命令 `--stage 11gdrpmfrwhetmta --port 8780 --serve`。保留来猫/攻击原状态，在未完成首建且真实可点/可返回时补充下一步；足额提示金边、喷水器及建造，缺粮提示真实差额，错误报价先返回列表。实际房门告急完整原样显示。双尺寸实购、存档刷新续玩和真实消费造成缺粮均复验。详见[首次威胁报告](tutorial-audit/THREAT-REPORT.md)。


### 冰霜喷头升级决策核验（不新增版本）

`11gdrpmfrwhetmta` 的实际双宽首建、供1/供3升2级、缺粮禁用、升级预告/扣费/实际有效冰喷均一致，本轮无需修正产品代码，开头试玩命令和回滚不变。详见[供电升级核验](upgrade-audit/ICE-REPORT.md)。


## 二十、最新可选11gdrpmfrwhetmtav（真实普通水花余波接触锚）

使用开头对应系统命令 `--stage 11gdrpmfrwhetmtav --port 8781 --serve`。窗边小灶实际单喷水器非终局普通水击的水花在接触后随猫回弹漂移3.78逻辑px；只固定合法单次命中的首次实绘接触点，原水弹、受击时序、形/色/大小/透明度、规则和图集不变。双宽实战短流程、暂停刷新、390总图回己灶实测。详见[水花专项报告](splash-audit/REPORT.md)。


## 二十一、最新可选11gdrpmfrwhetmtavr（章节胜利自动奖励确认）

使用开头对应系统命令 `--stage 11gdrpmfrwhetmtavr --port 8782 --serve`。真实章节胜利自动获得1研习点，原结算卡未说明到账；现在仅在真实胜利已结算时，用原有一行确认到账，无重复领领奖按钮、奖励规则/结算布局不改。双宽实玩胜利60秒、失败50秒，返回/刷新后奖励一次、下一章与重试均通过。详见[结算报告](settlement-audit/REPORT.md)。
