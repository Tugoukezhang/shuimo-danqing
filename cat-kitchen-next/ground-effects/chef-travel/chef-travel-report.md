# Stage7 P0-A2 · 迁灶主厨真实行进朝向与停步

**独立 A2 已通过实际6/6合法迁灶路径，保持规则、真脚点、碰撞/追伤、地图、门叶层、交互及存档完全一致。** 需要最终A1组合验证静态受击镜像；不冒称新手绘、目视美术、真机或上线通过。

## 专业参考和实际缺陷

[Unity Happy Harvest 2D角色技术说明](https://learn.unity.com/article/how-to-animate-2d-characters) 描述顶部游戏的方向动画、横向镜像及将视觉与逻辑根分开。本项目不复制资产或改引擎；受现有画素材质限制仍无真实独立前/后连续手绘帧。具体对照当前实际迁灶：原 `trailTravelActors45` 玩家分支总是向 `chefMotion` 传 face=1；其 `moving` 取当前规则 `at!==next` 或整条trace净位移。因此实际左行不镜像，已经走完某段在门口真实停住却继续播放步行。这与说通关后视觉正确无关，须按同步真实分段修正。只修改渲染表现，不修改角色规律、门/碰撞、追香AI、费用、耐久、规则时间、图层、触点或质量。

Stage6固定 `restore-git-release-fbe67f5` + `restore-git-game-22c99c9` + `restore-git-ui-8f2ad82` + `R50-restored-clean`，全部内存合成。源锁：

- screen `1518d9c41f9eac01e6410f8005646763339bb8b3855efa4bd4eb5b903c5b9fea`
- entry `be7598500358c230dc8313f8b62c15c7e8abe70ce87926c661ce871c7442b9b8`
- rules `7537a8f6e987cffa7710d91b419e00c2a67ee67d83ffef019a06b5672eff7de9`
- host `4fce83a029913d0f824338d9fc5f769b606e49121b5670a50560d56d1aea41b2`
- native `ed54f25576af07ec35a46275db41c72c14101bba7efe4b987411aaa5c14e7fa9`

候选只加呈现模块与exact adapter，独立 screen `93013773def236e2179facc62fc31a373a8e44427d4b3a22e5ca482d93d67da2`，entry `5d9f3a3a212bcbdc5a9c8cf159af864fb7868b7fd45e2eb70ea3dc4f62173097`，其余三块不变。该任务不修改 `chefMotion` 内部（A1所有），不修改普通主厨战斗受击来源方向（A3所有）。已协调A1静态fallback应只按传参face=-1镜像且保留真实脚点。

## 实现与真实轨迹边界

`KitchenChefTravelFacingV1` 独立WeakMap，只保存该实际迁灶player对象自己的最后已观察横向朝向，不共享/读取侦察猫朝向变量。按 `Trail.position` 同一个实际trace当前inclusive区间分析：
- 同步采样已走或当前实际非零有时长区间，横向实际dx正/负给真实±1；纵向非零位移仍移动，但不更改最后已知水平朝向；停住等点、无时长及精确起止时刻不伪装继续跑。
- 真实当前规则trace的已走历史可恢复最近横向符号；**绝不用整秒首尾净位移或未来 `next`/`goal` 猜测**。初始无水平历史、reload后没有保存实际横向证据的纯hold/纵向，传 `undefined` 遵循旧渲染默认中性方向，不虚构偏好；不把该中性默认说成明确实际方向。若同对象保有历史则保持。
- 原 `R.retreatPosition(s,f)` 返回的世界点和投影直接保留，`chefMotion(...,heading.face,heading.moving)`仅改变这两个参数。原门叶延后、scout深度排序及受击VFX位置不改。迁灶受伤 `tr.hitAt` 通常是追逐伤，可能没有战斗contact receipt；这里保持实际行进朝向，不把受击朝向冒称来源方向，也不借此补A3来源规则。
- 纯函数单测验证同trace多段右→纵→左→hold（净位移不能识别方向），真实边界、未知trace、独立actor历史、reload空history、无对象状态写入。

## 真实双宽三拓扑当局路径

每条从空存档实际原入口 `开始守灶→追香巡灶→原地图选择器→新手→选房入座`，等真实追香激活4.10秒才在实际未占房中选择并跑入，追香结算均损4食材、2主厨耐久（46/63）；真实点主厨HP→撤离→确认，正好扣12食材，不直接调用迁灶/指定状态函数。先沿真实备料台路径到原公共门并真实停留（诊断0.2 hold tick），实际点放大/返回全览，真实预留房目标，再真实入座；390 map9另实际暂停、保存返回标题→reload→继续→目标房，返总图和回己灶。6条都t5正常到新房，追伤12、最终主厨51/65，权限与路径一致。

|视口/地图|真实源→目的|合法结束|基准→候选相同trace帧|
|---|---|---:|---:|
|320 / 0 中央直廊|3→2|t5|229|
|320 / 9 错层支廊|1→0|t5|225|
|320 / 18 环形双廊|3→2|t5|229|
|390 / 0 中央直廊|2→3|t5|229|
|390 / 9 错层支廊|0→1，真实reload/返己灶|t5|238|
|390 / 18 环形双廊|2→3|t5|229|
|合计|6/6|均正常|1379|

每版本119 trusted native touches，所有两版触控事件坐标/顺序一致。为控制对应时间，实际 Chromium 每个RAF应用同测试20ms诊断时间戳，规则照常推进，非真实帧率或真人操作。真实追香时间、规则行为来自生产API，通过native操作，不注入状态或强造胜负。配对用实际 tag/epoch/t/f，baseline1380记录、candidate1379，390map9真实reload初段多1张基准帧未配对、如实排除。1379/1379已配对真实状态SHA、存档SHA、完整trace、实际世界根/screen根、targets、门叶绘制顺序及真实scout状态完全相同；真实`chefMotion`其余 pose/x/foot/size/preview/mode/age参数严格相等，body绘制矩形误差≤1e-6、实际绘制次数与顺序相同，仅预期的mirror和步行动作cell差别。所有seat/withdraw/hold/reload/arrival快照存档字节同。

## 定量实际纠错

|实际观察|原版|独立 A2|
|---|---:|---:|
|实际横向段（左301、右301）|602|602|
|左向实际传入face错误|301|0|
|左向默认行走sheet真实Canvas矩阵符号错|240|0|
|纵向段|16|16|
|实际stop/hold段（含初始与reload）|762|761（未配对1）|
|实际hold却 moving=true|282|0|
|纵/hold有已知真实朝向|499|499|
|其错误保持face|257|0|
|其中默认走路sheet实际错误朝向|177|0|
|实际hold默认sheet应该静止首cell却仍取其他cell|188|0（608个实际候选静止首cell）|

左右由真实轨迹产生：本次320三图都是左向，390三图都是右向，map9产生16个真实纵段，停步均实测，未声称每尺寸均拥有双横向完整路线反转样本。初始/reload不可推断方向候选278帧，只沿已有中性fallback；本次reload是右向路线，不能证明在没有保存先前横向证据的左向纯hold跨重启仍可恢复左朝向。测试中的实际hurt pose2共291帧，其中141帧为已知左；A2正确传face=-1，但**独立A2运行原静态fallback仍正向实际矩阵，141帧静态镜像缺口保留**。A1最终集成后应在真实320map9左＋纵＋停＋hurt路径抽证，不把A2单独结果当作A1完成。无图片/像素读取、截图或新手绘；数字证据不等于目视动作审美。未做盲性能测量、真实iPhone/安卓、微信编译、完整会话人类试玩。

原第一次测试有三条因入座切页同一RAF尚未画出header时立即读按钮导致断言失败，其余原版本已复现左/停缺陷。这是QA时序，不把它冒充真实产品bug；保留初始失败日志。修正QA下一RAF与固定真实t/f决策点后，6/6基线及6/6候选均完成真实全部路径。

## 独立文本，未写历史/source/media/远端

`kitchen-next-20261203/ground-effects-stage7/chef-travel/`
- `chef-travel-facing.js` SHA `ae2f1c7ee7db00539eff7ad515cd16789bd68f4d170447edc2b072aa870f57ca`
- `r50-chef-travel-bridge.py` SHA `97b160c88aa524aa1894cfc7e0b007c385b68db99bdfa9ef263285bb73a59e8f`
- `chef-travel-facing.test.js` SHA `62522a874e652c12f01f5aae88f1cb556b78a25e4de51ade9c352e9dec01872c` PASS
- `chef-travel-browser.py` 初始版 SHA `2ec773b39519006c1dceda11c24f5fb43f6c4f5af9bfa763ab694c5a0f507375`；原负日志 `chef-travel-before.jsonl` `19216290c4fab6a7c32cc319c1c7c077ca904b1c95871bc29a8cb1ac06f363c6`。
- `chef-travel-browser-v2.py` 修正QA SHA `5a00971976d54deb6066c54e4c92c8c6aad5439cd81928a0cffbf5310426d2f5`
- `chef-travel-before-v2.jsonl` `c0755a1bcfab12160258f07706c9c732ee5255abfd11431c4ae38a2d81717b66`
- `chef-travel-after.jsonl` `ecd3d67c86928e106cb20916c917512f0901226669b8ab478553410f82d11aee`
- `compare-chef-travel.py` 对照真实已保存QA，严格断言PASS；`chef-travel-final.py` 预备 final exact 单独320map9，等协调人五组件锁再运行，不重复六map矩阵。

可撤销独立 A2：不应用此module/adapter。已完成的文本源码/证据只能由协调人按授权保存，不自行上传、传输、复制原媒体或保存完整H5。A1最终组合验证与真正发行门仍未完成。
