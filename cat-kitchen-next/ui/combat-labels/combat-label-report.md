# Stage3 密集战斗信息牌专项（独立候选 V2）

## 结论与边界

可供集成复验：42/42 对应真实 Chromium Canvas/原入口触控视图通过。每次从正常“继续守厨房”进入、总图、全览、放大两级、全览返回、实际房间、实际设施中心打开正确设备页。展现规则不改。不是新原画、目视美术检查、真人游戏全局、真实 iPhone/安卓或微信；没有截图、图源/媒体输出，没有上传，旧锁定源码/包没有修改。独立 adapter 只读合成，回滚就是不应用此 module/bridge。

## 参考与具体对照

- [Riot《VALORANT Shaders and Gameplay Clarity》](https://www.riotgames.com/en/news/valorant-shaders-and-gameplay-clarity) 技术说明强调信息可见性、视觉风格、性能均衡。本项目不复制其资产或场景；原版窄屏固定标签遮门/猫/厨师，候选对威胁/门优先分配真实空位，不删敌人、降分辨率或更改规则。
- [Riot Visual Effects](https://www.riotgames.com/en/artedu/visual-effects) 用真实状态解释反馈而非增加无功能装饰。这里聚合猫的可见数量、真实等级区间、总HP比，首领保留单独辨识；屏外计数明确单列、门直接写实际当前耐久（原版只有细色条），仍保留从原规则来的门危急色。门条保持原特效之后的最后绘制层。
- [Apple Designing for games](https://developer.apple.com/design/human-interface-guidelines/designing-for-games.md) 文本、触控尺寸、适应显示比例、优先直接触控与不要仅依赖颜色。原设施及其点选/防重叠判定原样保留，实际双宽成功点击。标签字体本次从原 9/10 逻辑像素统一 10，面板实际文字横向都能容纳；320视口比例约0.8875，10逻辑px并不等同 iOS 11pt 推荐最低值；**不宣称达到字体/可访问性或目视可读性验收**。本轮没有为追数字隐藏关键文字。

## 锁与实现

- 基准 stage2 `restore-git-combat-6a07` + `R50-restored-clean`: screen `864898d9a67344ad5076b1e00cccc057f96ee8ab43857efb9d82c8ac572d68d7`, rules `a93153ecd1dfaeeec048f2a91d7c8b82a37f535b30387216c59dfeacb74f3ff5`, entry `e96770c19638a7d6ee7db4ce0133747be3a6ef41747c672c18b5e53a3c3441a0`。
- 独立V2 screen `bbe5b4c08dfd693ba88668e2d8fee8971a351a463fe45a9eb3df0516dccabc7a`, entry `d4bdc5ed227ba9ef0d4e85db38c63091c814f79e855c4bb2733c4fc432c404f5`，rules 同锁。`combat-labels.js` SHA `0d1007078ee68aa09303e138d8de580fe3ce98f3a4b54eb646d981167c65b431`; `r50-label-bridge.py` SHA `09179456872d7c1b0a8c7c0bfbd1c1cbcbc226a8abc8bf8c52c0f8eac11b0fc8`。
- 只改变 `defenseRank48`、`defenseCrowd48` 的标签部分、`facilityLevel50` 与 workshop 局部门条画层，原有 body/impact lead 代码不改。以现有投影、猫-foot、门阈、厨师、机具和房间文字约束生成矩形；按门、首领、聚合威胁、屏外、一般猫、设施优先分配，候选范围有限，避免跨房寻位，必要时选择剩余最小冲突而不是隐藏。设施等级和角色图标原样，自己的牌允许接触自己设备图框；空格加号及邻房/总图房名指标作为避让对象。实际 hit 计算及全量 targets 无改。新增门板47附近逻辑尺寸的数值而不影响门 hit；其实际候选宽为46。渲染约束不是 alpha 遮挡计算。
- 首版试验只诊断：42实际样本牌相交归零，但 320 focus 仍残留厨师146.75与宽机具图框；保留 `label-after.jsonl` 作为负面证据。V2针对该实际边缘加贴合候选，并保持原门条在特效之上；不是为了达到旧 RB8 数字的盲调。

## 真实路径与测量：42 配对 samples

模型生成正常存档（不是浏览器从开局全部操作）：固定 seed=123456+map，使用锁定 `R.create→R.trailCalibrate→R.seat→R.action/R.build/R.invokeGuardian/R.second`；建造、维修、屏障的选择基于余额与规则返回，没有写入HP、钱包、敌人、胜负，设置正常呈现元数据（已完成教学、workshop、layoutVersion/worldRoom/worldMap）。

|存档|地图/房/t|活猫|设备|状态|
|---|---|---:|---:|---|
|six-mixed|0/3/62|6（站4、走2）|8|门90|
|twelve|0/3/110|12（站11、走1）|8|门90、厨师27|
|edge-danger-six|18/1/67|6（站6）|9|门4，屏外猫|

每个存档在 320×568、390×844 以相同 DPR2 Chromium native touchscreen 实际恢复并操作；在暂停的测试时钟中推进浏览器 RAF 短步，固定逻辑 t，不将动态帧相位或移动图框假定完全相同。实际 `panel` 联合标签尺寸并从原生 Canvas `drawImage` 的源参数与 DOMMatrix取得全目标矩形。统计牌与牌的相交面积，以及牌与门/猫/厨师/机具全目标矩形相交面积。设备牌与自己的设备图框不计入（正常附着）。透明矩形也计，重叠多个目标会累计；**保守几何量，不是 alpha像素遮挡、截图目检或肉眼体验**。实际命中区域通过渲染产生的原始 buttons 数组与 native touch 事件确认。

|视口与实际 focus workshop|原牌-牌→新|原牌-目标框→新|
|---|---:|---:|
|320 六猫|0→0|3181.6→0|
|320 十二猫|0→0|3926.5→465.0|
|320 边门危急六猫|187.3→0|1666.7→0|
|390 六猫|0→0|2364.7→0|
|390 十二猫|0→0|3106.5→0|
|390 边门危急六猫|187.3→0|1242.2→0|

42 对应样本和上述七个真实视图（不把跨样本总和作为单个屏幕）：

|几何量|原|V2|
|---|---:|---:|
|牌-牌|2862.38|0|
|牌-猫完整图框|66646.47|0|
|牌-门完整图框|4394.76|0|
|牌-厨师完整图框|5756.11|0|
|牌-其他设备完整图框|9990.22|2214.05|
|合计牌-目标图框|86787.56|2214.05|

剩余 **5 个十二猫首领牌与设备完整目标框**，320 focus/回房/设备页分别465.03，320 district focus 379.10，390 district focus439.85。未观测到牌盖猫/门/厨师/别的牌；不声称残留设备的实际可见像素零遮挡。没有为减少此指标而删任何危险、等级、设备、角色、规则或降低分辨率。

- 42/42 对应 `ui.state`、player/rooms/cats、全 targets rect 与 custom-hit 标记、画面 clip、drawer、实际视角/房号、时刻及实际投影几何完全相等。两宽6/6真实继续、总图、全览、放大、回房、设备0点选成功；42个标签时序帧内无牌超 clip，284 文本片段经实际 `measureText` 均在自身板横向范围。
- 六猫实际 focus `×4 Lv4` + 两个 `Lv4`；十二猫 `首领 Lv4` + `×10 Lv4` + 一个 `Lv4`；屏外边门320 `×5 Lv4`+`屏外1`，390 `×4 Lv4`+`屏外2`，各合计6，且数值 `门4/90`（相应实际规则门=4）。原边门牌写`×6`并另写来猫2，易重复解读。聚合当前HP/最大HP真实和，六猫近群205/205、十二猫近群755/755。实际样本猫HP满，因此混合伤猫/非同等级范围仅用纯函数测试100/210、Lv4–6验证，未冒称实际战斗反馈样本。
- 本次固定画质与相同分辨率，未跑独立帧时间/低端真实性能；额外布置搜索为有限偏移加至多8个实际相交约束的边缘，不输出新字体、资源或媒体。不核验动态长时间标签位置跳动，也未全面测试全部地图、技能/VFX时间、真实人视觉认知或全部设备类型；应保留这些正式验收事项。

## 可复现实验与本地文件

目录 `kitchen-next-20261203/ui-stage3/combat-labels/`，源独立文本，用正常已安装测试 Chromium/Playwright；无持久H5写入。

```
node combat-labels.test.js
python combat-label-browser.py --log <本目录新路径baseline.jsonl>
python combat-label-browser.py --candidate --log <本目录新路径candidate.jsonl>
python compare-labels.py
```

日志已写并回读SHA：
- `label-before.jsonl`: `0854f4ea83f9b41a871c2c58f7c39ab9828fb8ac04f481e8f1096ce26bdc995e`
- `label-after.jsonl`（V1诊断，非交付源码锁）: `a8674a2e9a746816db7e40bca8f7569df632e3276ab356a095d9c011efea0a00`
- `label-after-v2.jsonl`: `0543f534d0312f855b0a143fd563e8c6097e4dc358e16999e7375f676e8e943b`
- `combat-label-browser.py`: `b67432df00be7339ae07602bb339776a1a3acd8d440ee15355a0a942b4cb85ed`
- `legal-label-fixtures.js`: `082b82795a9cd66cd97ab763ad49973a7ccac4783bedf04994d2d886545a4e58`
- `combat-labels.test.js`: `c4e3dd9e3c87adad90d33c4a2d34d139e8984453bc3f261d0f67be02d10d3aeb`（统计/范围/优先级/确定性/边界/无状态写入/自设备豁免已通过）

以上文本仅本地可恢复。是否远端提交由主协调人经用户授权逐件完成，本专项未上传。不声称发行通过。
