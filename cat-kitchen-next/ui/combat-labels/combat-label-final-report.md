# Stage3 最终组合密集标签窄复验

严格用 `ui-stage3/assemble-ui.py` 的 build_sources，基准 `restore-git-combat-6a07` 与 `R50-restored-clean`，最终 Git checkpoint `8f2ad824212095abf8780840f2654e4f2e193ea2`（协调人回读锁）。实际内存构建校验 screen `2c0f778033857a213b95771c6015432c5458473b77d65f5dae780d8fe0bf6f8a`、entry `aea443131420daed4d1aa162011468bc0ca17749cb7a9e0800b9f4e1d16fd69c`、rules `a93153ecd1dfaeeec048f2a91d7c8b82a37f535b30387216c59dfeacb74f3ff5` 全部匹配，源锚点验证通过，既有嵌入素材不写盘、不传输、不截图。只加读数探针，脚本不改最终生产源。原报告的同一合法模型存档SHA再现（不是从0真人自然局）。

复验只 320×568 十二猫 map0/room3/t110、390×844 六猫边门 map18/room1/t67。2/2 路径、14/14 样本、16 个 trusted native touchscreen pointerup，全部实触正常原入口“继续守厨房”、总图、全览、两个放大、全览回退、具体己房世界坐标、设施0世界坐标，均进入正确页/slot。无 pageerror。对独立V2日志：14/14 对应页面、房号、逻辑时刻、实际规约状态、scene clip、drawer 和投影几何相同；命中区域有预期 HUD/rail 合并更新（头部 resource targets 与底部3个 zoom target如原41×38、56×38、41×38改为46.5×44、59×44、45.5×44），实体/地图内目标保留，native路径无回归。所有面板 id、数目相同；92文字片段横向实际宽度在自身板内，无越scene clip。没有把这些数字当作字体实际目视通过。

|真实视图|320十二猫：牌-牌/牌-其他目标全框，独立V2→最终|390边门六猫：独立V2→最终|
|---|---:|---:|
|focused workshop|0/465.03→0/465.03|0/0→0/0|
|district focus|0/379.10→0/379.10|0/0→0/0|
|district fit|0/0→0/0|0/0→0/0|
|district enlarged edge|0/0→0/0|0/0→0/0|
|district fit return|0/0→0/0|0/0→0/0|
|return workshop|0/465.03→0/465.03|0/0→0/0|
|device drawer actual|0/465.03→0/465.03|0/0→0/0|

最终残留 1774.20 跨样本合计，全部是320十二猫首领牌与设备完整目标框相交，不是确认的 alpha 有效像素遮挡。两条路径未发现牌盖猫、门、厨师，牌之间无几何相交；390真实门4/90，屏外2+可见4，320十二猫首领+10位聚合+1个走猫；全部合法状态不改。与独立V2结果逐对应样本精确相同。

**保留动态负面证据：** 320十二猫的唯一行走猫 cat12，在 independent vs final 的 district focus 对应帧逻辑状态相同但原生RAF采样相位不同，根坐标从 (69.70,513.5360) 变为 (69.70,511.0155)，约2.52px；其牌从 (14.20,431.7360) 到 (56.20,411.2155)，横向42px、纵向约20.52px（无相交、无越界）。这能证明布局离散候选会随动态根微变切换，不能证明在真实连续帧每次跳动，也不能宣称动画连续性/目视验收通过。后一阶段需用真实相邻帧和同一逻辑路线单独观测，必要时采用有限时间的保持/切换滞回，不能强行隐藏等级状态。本轮按窄复验要求不再新增策略或改最终源。320实际字体推荐最低值亦未达苹果11pt；无真机、正式微信编译、真实性能或真人目视检查。

- `combat-label-final.py` SHA `da17a6c2be1c4a9f54014a28e8ae2ec5113b9138fc703a6d96d84fc771f9b10f`
- `label-final-stage3.jsonl` SHA `faa3d31e66d6f73398d0a1e20b462ff7500b367558c1965aba41233881be1b9b`
- 独立42样本完整报告 `combat-label-report.md` SHA `dcfe3af10744ab5d0feda9ca95b107d73823b68a2c3b9f39b848121abc9da9d5`
