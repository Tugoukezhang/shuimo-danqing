# Stage5：同画质真实性能专项（保留Stage4默认，不合入实验）

## 1. 结论与可恢复性

**本轮没有达到可验收的真实帧时改善。保留 Stage4 固定源码 `22c99c9267d043e42122bd2dd0c0fe1eedca6ef6`、原 Stage4 验收 `52a0cc3125af71b66b18415aa01ec665140a2515`；不制造空生产版本，不把memo设为默认。**

- 生产 manifests 未改，历史、R50、main 保留。R50 包SHA `7b7f33ebc7a07751d73c0da9e4df0ccc5f40aa4b6914ffa9880a93727081c12f` 已实际校验。
- 新诊断源/测试与独立实验模块逐项正常GitHub提交并回读；实验固定源与测试 `99575f108724776e1d443d6d73b239029636a48f`，实际独立恢复5文本文件，以同一精确Stage4产物在内存组合。实验不写新产品manifest。
- 生产固定 entry `8b90c281626eb13c356b8fe900c8aec272e1e6a45588e47420518321fcd1f639`、screen `7cee8b97974abf0dd0cbe8860ad717c090483c688ba29a4fd380e1e0feacd3bd`。
- 仅实验 screen `b494abaf8099c6a92411f569dcb1f54198b9c36f1ea62eb03e089a1850a9917f`，entry `94cc596891253c643732d9892763b111eac5a078adcb5797ac93a68e1856a53d`。真实rules、native、host及原45媒体不改。实验适配器 `546db08735bc69e070abfff0e22af90dfd6d5c24310150edf91ea708ee615cfc`、module `2c42f1b670373bb9fa2a560b0a5c52561ac0979610aaced24d3d4144afb6f95d`。无原始工程、原画、媒体、截图、密钥、旧被拒材料或完整HTML传输；原始数字log仅本地，远端保存新源码及文字总结。

## 2. 真实测量方法和负面证据

预注册文件 `preregister-stage5.md`（commit `5add496c3502b8beed428b5d8965abfea6484b85`）。以同一个真实高画质规则场景，在本机headless Chrome145.0.7632.6、ANGLE SwiftShader软件渲染、可见9CPU环境、DPR2，320×568/390×844、CDP 1x/4x。CPU4x不是实际手机。实际画布639×1136/780×1688、同高画质，未用Stage4低分辨率选项。

合法历史固定seed123456,map0,room3,进阶，原压力t62六猫/t110十二猫很快真实败；一次有界基于同一合法防御策略选择t63/t111快照（分别本房6/12、全局6/13），实际后5拍保持存活，不手改猫数或HP、不训练胜率。主测真实继续、规则自然走、真实接触FX，非停表/虚拟时钟；这批稳定快照无实际弹道，不能冒称混合弹道负荷。

最初rev1预热由Python roundtrip延误，8条完整负例保留后停，不混结果。唯一一次修改测量仪器为page内自动预热/采样，两个pilot通过。Rev2完整A/A三对/每配置共48次fresh序列化Chromium实战，两标号为同字节产品，预注册顺序，不多进程并发，不删任何慢样本。48/48初始规则状态hash匹配，48/48本房6/12全窗恒定，真实4786次FX调用、0 projectile。实际暖机903/957.5/1821ms（min/med/max），观测窗3001.4/3081.5/3806.1ms；起止逻辑拍会因真实耗时变化，故起始状态相同不保证所有live帧相同。22/24配对已采样窗首state一致、末10/24一致；保留全窗作为主，辅助共同完整tick不拼接/不选有利帧。每次12–170实际callback，量化均为rAF递交/间隔，**不是物理显示帧**；抽真实姿态source frame、phase、脚点、实体数、FX和触控正确页面绘制。

### A/A 全八配置的真实统计

六次每组的中位统计，最长取组内最大。>33.3和>50是RAF间隔占比，不是显示丢帧百分比；单位ms。

|宽/CPU/本房猫|中位间隔|P95|P99|最长|>33.3%|>50%|A/A P95最大漂移|
|---|---:|---:|---:|---:|---:|---:|---:|
|320/1/6|16.7|33.4|54.09|233.4|7.4|1.0|33.355|
|320/1/12|16.7|33.35|42.2|83.3|6.6|1.0|16.600|
|320/4/6|100.0|212.06|254.01|516.7|100|100|90.795|
|320/4/12|100.0|191.67|249.49|316.6|100|100|57.375|
|390/1/6|33.3|34.28|82.8|116.6|33.1|2.2|1.750|
|390/1/12|33.3|42.11|87.05|150.0|39.2|2.8|61.555|
|390/4/6|166.6|258.3|296.89|499.9|100|100|239.105|
|390/4/12|150.02|245.82|269.16|466.6|100|100|69.115|

实际1x也非稳定均匀30Hz；4x样本各组间隔全部>50，远未达到33.3ms。A/A同字节最严重390/4/6 P95 235.795→474.9。历史RB2/RB3数字不能与本环境直接合并，非证明新生产退步的对照。

真实冷title完成帧自导航起：1x组中位约2.91–3.70秒；4x 6.75–7.33秒。首图drawImage时点分列；naturalWidth ready的中位约与title相隔几十至几百毫秒，仅证明观测的素材尺寸，不是解码或GPU上传完成。自动化首次CTA出现后延迟107–1041ms才tap，48次恰好素材尺寸已可见，因此不能声称全素材未ready时的冷输入。实际pointerup→正确页面绘制callback结束，中位1x 41–55ms、4x 132–187ms；warm pause 1x约14–22、4x约54–70ms。不是现实用户反应时间或input-to-photon。各原6次、最长、P99、实际冷输入和暖输入均已保存报告。

[Chrome DevTools rendering performance](https://developer.chrome.com/docs/devtools/rendering/performance)区分完整、部分与丢失呈现；本实验仅有真实callback/Canvas命令和trace，不观测物理显示扫描。参考[LoAF API](https://developer.chrome.com/docs/web-platform/long-animation-frames)针对>50ms聚合阻塞，duration也不含presentation，本轮未采LoAF，不冒称；仍独立保留33.3–50的RAF区间，避免只看50ms。另参考[Chrome Performance](https://developer.chrome.com/docs/devtools/performance/reference)、[动画流畅性](https://web.dev/articles/smoothness)、[Canvas性能假设](https://web.dev/articles/canvas-performance)。

## 3. 归因结果与有限实验

单独390/4×十二猫分析（不混A/A、不开截图）：
- Profile实际17 callback、真实12猫，RAF P95 266.625ms与callback P95 34.62ms。CPU profiler4127 samples，(program)3537不能归为具体JS函数；measureText26+21、defenseCrowd48 22、stagedFoot48 18、layout15、floorMount48 10、drawImage9、GC48。重复几何实测有份额但并非已证明的大头。
- CDP约18,436事件，主renderer ProxyMain::BeginMainFrame inclusive 27次P95 265.55ms，FunctionCall P95 46.61ms；GPU VizCompositor DirectRenderer::DrawFrame P95 4.35ms，DrawAndSwap4.65ms。没有RasterTask采样，inclusive时长重叠，**不能精确断言剩余都由raster/合成/某函数导致**。软件渲染/宿主环境与长回调间隔显示端到端pipeline问题需要另行硬件证据。profile结束处理导致真实t118败、后pause超时，负例保留为passed=false；独立12猫窗数据仍可诊断，没有混入主48测。
- 仅一次安全高置信度候选：同步渲染内的stagedFoot48与actorSize48按actor、精确f、投影对象复用，原数学体不改。整个绘制结束try/finally清除，规则秒/实际攻击接触、输入、暂停、终局回调均不复用跨阶段；不减少猫/FX、不降FPS姿势、不改变碰撞、画质。
- 从远端恢复实验source真实unit PASS，1296受控实际几何数值全部相等，rawFoot75498→14850(-80.33%)，rawSize23976→8856(-63.06%)；仅原函数调用数，不是FPS。
- 独立实际浏览器同状态同相位36/36严格绘制一致：320十二、390危急六（17+17，含真实下一拍8/4 contact）及390十二额外2帧，55,615条主Canvas记录命令和10,838关键scope命令逐项相等，实际body/label位置、atlas frame、transform、文本、targets、状态完全相等；脚点3126→382(-87.78%)，角色尺寸774→346(-55.30%)，34可信touch。这是同相位命令一致性，不是实际图像像素/连续性/目视美术通过。

### 实际 A/B/A 淘汰门（默认分辨率，不隐藏任何敌人）

同一锁定live probe，A源与A/A逐字节相同；最初B新try/finally使原探针尾锚不匹配，**尚未开browser**即拒绝；新增独立ABA-only测试wrapper，将相同观测点插在实际g.restore前，外层RAF计时含memo清理。不改产品。预注册320/390×4×12各3 A/B/A，共18/18真实有效，初始真state相同、全窗12、本地原DPR2、每次间隔>50ms。B与前后A均值差：

|宽|三组A-before / B / A-after P95(ms)|B−均值A各次|中位差|A/A max漂移|
|---|---|---|---:|---:|
|320|159.185/208.300/259.950;141.650/154.945/528.300;181.630/161.620/163.260|-1.2675,-180.030,-10.825|-10.825|57.375|
|390|243.360/221.700/200.830;220.030/233.310/250.925;243.280/200.830/361.625|-0.395,-2.1675,-101.6225|-2.1675|69.115|

两边三次方向较低，但中位差均未超过同源实际漂移，单个高幅值来自A-after异常慢。最大前后A漂移386.65/118.345ms，不能把选B较快样本冒充收益。两边主P95门失败，所有严重长帧比例仍100%，不扩其它配置。320 callbackP95中位差−27.915低于同源55.54噪声；390−1.03低于54.06；320暖pause局部改善超过噪声也不能挽救主门。额外实际390冷title callback-end三次差+627.9/+173.65/+2101.5ms，中位+627.9超过A/A max132.3，真实负面但不能由3对推断唯一因果。故实验拒绝，保留Stage4。没有数据支持继续试验1–2项整图缓存/裁剪、文字缓存或延迟媒体加载。静态审计发现同尺寸Canvas resize赋值可能清背板，但本次无真实重复事件证据，不把理论风险当已修性能缺陷；未来真机可针对冷资源初绘、实际raster/上传和重复size事件采独立归因，再做最小修复。

## 4. 双尺寸完整局功能性复验

在从远端99575f1独立恢复的实验source上，真实浏览器采用正常玩家策略，额外两场虚拟时序功能回归与上面真实帧时测量分开：
- 320新手完整t65获胜，27/27可信touch。
- 390标准完整t98获胜，37/37可信touch。
- 真实初购/教学、暂停、返回、reload续局、结算奖励一次、页面无错误。两局完整最终状态及真实raw SHA与Stage4同路径**逐字节一致**。这是功能可恢复，绝非采用实验性能的理由。
- 生产Stage4现仍是固定源码与Stage4验收。无新生产release、无默认降画质、未隐藏关键敌人或FX。

本地证据（仅文字报告与源码提交，原始日志保留本地）：
- rev1负例8条：`a4a8a92483ccc98d6d462f3a5b954a6c9b424a17f6ce5a156c5113794924214b`
- rev2 A/A 48：`d3eefc7cec268449780efc212153c0c02ecd4c74d88781f6e06e864ae002bcb9`；summary `d5894115be2f77c1458d7dc5f865bdfea5bde2421151799a53e61a9209206504`
- 独立profile trace：`5df92b774701d75d8504d71dbf68e9fb1d0efaff58fd2cf015823782fc9fc194`
- 真实绘制parity主 `eab9a4b557521c1542fb9b99813afe95f94619e705eac506f24f1094e91ec4b7`、390十二补 `8991ea47cc15df9b46d037bc8c6b2aebd3c6e6c83c3ca397119786dd8065ae09`
- A/B/A 18：`81245582112fdee5fd1e7af947fd97b8d688b56d9cfc38506e3496f72bb045f7`、summary `f1c199c336e27bf53fea1dc715362919a57d6cca24405ccc3535bcf557395977`
- 实验两自然局 `cca20cdfba03dd919e1b59e2ff0519494233e5b2ca7abe897e6ab08566840cdd`

**实质待完成而非继续无结论跑分**：30Hz原画质真机仍未通过；当前Chrome软件渲染不能代替微信和实际安卓/iPhone的GPU及呈现情况，正式编译、真机不同性能档、真实性能trace、真实人试玩和原画/动作的目视验收仍缺。另Stage3记录的密集标签跳变/小字号是实质残留，不可用几何调用数代替视觉质量。先取得真实硬件/正常授权的美术输入、测清冷起与真实呈现后，再做对应的小修。当前11GB本地可用空间，远端源与报告可独立恢复；继续不绕过此前拒绝的媒体写盘/传输。

## 5. 已提交且逐字节回读的新增诊断/实验源码

下列为perf/下的新源码和文字报告，**不是默认生产变更**。旧测量修订保持历史commit。原始JSONL及完整产品未上传。

|相对路径|commit|blob|
|---|---|---|
|bench/perf-benchmark.py|a1419104084a0738f9e2dab2c46835bba0c1cedc|8e990c11753cc8bcf311a42a9db186d5aaed216f|
|bench/probe.js|288b3fdbec899ce1098a649dfba52bf086746488|c717d3f9d7b7941b09da29cf9dd1b5c00240ea77|
|bench/schedule-aa.json|6d44204048cec13c60f53a0dbf0832d77b6162a4|e8732023ad6cce17eeb4ede767f4e67bcaffe87b|
|bench/legal-fixtures.js|171ccb848b05d3a17c55a607bca75dbd639d0c6c|a5858bd117d29c8c64d10870a10441f180812603|
|bench/legal-stability.js|eafea273d4b7c9b68b0aa2ceeba9b720d44bb11d|ee28e2134d113bb1fe37f09421aceb93470eec10|
|parity/render-parity.py|3443bffb600c4e452be5f070bfc7accf544dc2df|74411bea4b81b058713cb7d245d6a3cd15a3134a|
|bench/perf-benchmark-rev1.py|8d62e0617ecc9fee67aee227b64fd2b3c679edd6|35d5e5ce99f4b434f2e35af267c9b595e2364017|
|bench/probe-rev1.js|8290f595f513fa34f8b52cd6dafdbc5aa6a90159|c98c4bd7f8e3446ee79895bbb4dae846563543b4|
|bench/perf-benchmark.py|990a4c7dfa099b89f76611b8aea9dbbf0cd9c34c|1395e4ffe298827565cf5abe4ab357c334c11275|
|bench/probe.js|04992d72795def8842f0bcb6715041c68b02f1b3|bb4de992e2ce8108b606663baa520c9499f71c19|
|bench/profile-trace.py|e9b82bb748310cce586fc8cbd82d4be5671174d6|fc7a70e743a6a64e5ca4df7d2b2fa369107f3806|
|frame-memo/frame-memo.js|579b4001457631e2a79d9c2373780987cf65236c|2f8a56082bd02a6f85a28412c5290de2b9643d0f|
|frame-memo/r50-frame-memo.py|0f4de6f013a67098c8f00da9141ea2c6862f9075|876ceaea63c11fae9810098de475d89b0e900fa8|
|frame-memo/frame-memo.test.js|634c9aee8f2107cda42d9eabd1259fd0fe4e4403|4a0884edcac769cdbffb025af280377c13a1eafb|
|frame-memo/frame-geometry.test.js|3087b9bde8ba79276c6dbce1cee2382c87889eac|a7c3cf3daf79be3990667e4d9748d4a256746a8b|
|frame-memo/verify-frame-memo.py|99575f108724776e1d443d6d73b239029636a48f|42a828b7f162d1c073ee92f534ba2556c0d4114e|
|frame-memo/EXPERIMENT.md|4166ecb8a014b74f0c57f0b37c5733add71ad7a0|2a8cb82a394cfa6ca1199a3243c36eb294153f0b|
|bench/AA-BASELINE.md|44634396b3757c2eb7c36585bafeb11b349d9bc3|fbb7677fbd5fd7ba3da5da951da061a0cf1b0ec6|
|bench/summarize.py|c6d22beed13286af0e8884bfea66b19ee0f2198c|257162a00caee519c1338e14c8e83301a5d8c9f6|
|parity/render-parity-dense390.py|5d08c0eba2f3930a30452f9e1a103769b8d22df2|c960123e4f7c206aa0e7ae83654534d58b3caee7|
|parity/render-parity.py|aa510f10b1115c1b2254a134fb8b72c5f146c4e5|e2651a54617776c09ab3b1dd7fc5c84119f556c7|
|parity/render-parity-report.md|ece7ece79f6758d8b364c176e48b49e91420fa82|681eeae69629770fced91fc4e2f68aa082e76508|
|bench/aba-memo-runner.py|27153d3d2624e8e5eabe0bfbd7f67ad391868f25|684a83015845f49d9be8f18b4aa08f788954b738|
|bench/ABA-MEMO-REPORT.md|929465431a9239cb7d85ff1ca4cc11ef4b8fa370|b6dad461e39fddacdecf6a4e64fbb552a1c86e93|
|full-natural-memo.py|31f2779795472b4b1e5e436901ebb012f0edcba2|8f0328e4f381cc1a0f5cd65ae946a57a64c52b56|
