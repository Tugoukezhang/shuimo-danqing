# Stage11 恢复验收（有限范围，2026-12-03）

## 固定恢复点

- Stable rollback Stage10: `d6ddd4d12953d683f4c15a5268f8908b4ba0aec9`；验收 `3e845efa9406f9223fa0901fedb0b378d863e2ab`。未改旧版本、main 或 R50。
- 本轮固定可组合候选：`bcc6e920382258e42548d82c6fed62108f026c9e`，branch `dev/kitchen-new-20261203`。从 Stage10 到恢复前分支 54 个已有提交、49 个 Stage11 文本仍在；云电脑本地快照回退后实从 GitHub 读回 153 个组合所需已提交文本（含前序依赖）并成功重新组装。原 R50 合法本地 ZIP SHA256 `7b7f33ebc7a07751d73c0da9e4df0ccc5f40aa4b6914ffa9880a93727081c12f`。
- 本轮只新增精确控制适配链接、manifest、报告与台账；固定 commit 读回前二者完整文本相等，blob 分别 `ad41672350f03b5709f5c53523732612547b0eea`、`5350430e3612c6031c421fc0715572966aa88d6f`。链接仅解决既有相邻插入顺序，不新改规则；manifest 8 modules + 1 link（9 项）。
- 全部组装在内存验证；45 个原内嵌媒体保持原样，不发布旧工程或媒体。固定源码是依赖用户合法 R50 的增量候选，不是单独可运行的完整发行包。

|对象|SHA256|
|---|---|
|manifest|4d56c218e99045d91eacc6f74a67564a9d17242691ceaa8de1667885c67b3a7e|
|control-combined.py|cc0d573ca2e27fdce87ed422817ad38ef19d84978a8675fb6a221a45b401b60b|
|screen|c56e68fbf4edc4afbd7aa18d6272116426d7aa68fdfe4fa8ba10b41759e4e205|
|rules|a80d659fcb334201634d6e3d0002ce22520469ca1ee176c0efdb56320209dea4|
|entry (17,549,241 bytes)|c1a15e78fb9e081478c8b34f79f60a550dc1bfc78d5302aef8165d0c3a988d76|
|host (unchanged)|4fce83a029913d0f824338d9fc5f769b606e49121b5670a50560d56d1aea41b2|
|native (unchanged)|ed54f25576af07ec35a46275db41c72c14101bba7efe4b987411aaa5c14e7fa9|

## 本轮实际最小验收

Node syntax 通过，R50 原核心 `test.js` 对新 rules 43/43（0 fail）。两条真实 H5 触摸入口分别执行，不重做已完成矩阵；浏览器加载组合版本而非单纯模型：

- 320×568：真实续档→实际门控→兜网打断→暂停/恢复→霜息→暂停/保存返回/续档，10 个可信触摸，10 个关键样本，pass=true。net 前态 SHA `55597f4c9615a6a559b36cafde151760c76a2f6957e1c11793253b4a46efd33c`、后态 `829f43d23cec5cf87ee5a44b669831271b570b2ad4fbf49e81eedd18de54165f`；chill 后态 `ffbcc2fa6f4ed0376b92af76f2a603806e8988ecc33f112733144ccb435a316d`；保存 `28f104fe0d761a91f249e44e184a2c42ab9d2f82e979b334caeea125e7034ab4` 与此前独立报告对应哈希一致。暂停时序、真实追加控制目标、无重复/重播；使用既有 control-final-probe.py 的实际入口与内部断言，省略已丢失本地 raw 逐样本参照段，故不声称重新完成那一段。实际本轮数字日志 SHA `83d4c1b6392ac930ffbac19c5ea0f0689ee941556d17365d29795343c6ec6305`（仅本地，不是远端保存）。
- 390×844：合法旧运行档、总图→全览→伙伴房→实际泥铲格→升级46→暂停→保存退出→继续→真实文档硬刷新→继续，10 个操作，pass=true/errors=[]。门78→82、Lv1→2、粮71→25，单次实际冻结 receipt t83/sourceRoom3/targetRoom3、slot0 preLv1、gain4；暂停与真实硬刷新断言均 true，完整后态 `ef2d93958d5e4a18f7577890fe4576b4e9c9c5b57aa2719ae619f3f457b1e290`。初次组合 QA 因 guardian V2 在 target projection 与 sprite 行之间插入条件，旧观测锚点找不到，未启动浏览器；仅在内存调整 QA hook 为唯一 `const target=project(e.targetPoint);`（同原采样字段），再次实际通过。未改生产源码；组合哈希与最终远端 manifest 一致。日志 SHA `927d0e568c3788a3c640ce8667f8572a1931c96e0442a7c16666cc62730a179e`（仅本地）。

## 上轮已完成的独立证据（复用，不冒充本轮重跑）

1. [顶针反击](../stage11/contact-counter/REPORT.md)：实际 t34 HP28→24、实际 Lv1 槽，门受击接触后地面/来源标记 240ms，18 paired raw/labels/cats 不变，双宽暂停/消失/刷新。不是伪造弹体。
2. [援建](../stage11/aid-extra/REPORT.md)：真实新 escort/旧 classic，2/2 独立真实前后、12 模型48 exact，门修理上限合批78→90。来源、实付和目标明确。
3. [手动兜网/霜息](../stage11/control-extra/REPORT.md)：同步行动内实际提交，网 actor2 dig5→0/stun4/HP28→25、食袋主厨+4/滤网门+5，霜息仅实际目标0/1/4，已相同3层控制不重复。两宽各10真实触摸；不依据净HP猜来源。
4. 保护：既有 protection-gap 和 fit 两组源码保留。上轮真实自然 classic breaker t66 door90→80、buffer10→0、jam截止70；30/30状态、pulse、contact一致，55/55补样与24接触一致；真零缓冲时显示“缓冲0停蓄”，到期清除。额外真实正缓冲/阀门状态仅在有114×20安全余位展示，6/6事件不变、保守物体/门/格位/牌相交0；旧内联护盾不动。独立测试原始本地数值日志已丢，结合保存源码和上轮记录；本轮**未**重跑保护全矩阵。
5. guardian extra：保存了真实 overflow/弱势伙伴/daily17/pickle receipt 和 V2 安全呈现。上轮 V1 虽10/10状态但视觉几何明显相交，弃用（状态牌143与猫代理111最大相交）。V2 同样真实目标的4/4双宽、32样本状态/body/label一致，34 cues 在实目标内且与其他障碍0，12 source ellipse、22 pickle；遮挡时宁可不画新短暂反馈，不改规则和既有主体。上轮数值原始日志已丢，本轮未重跑该独立矩阵；不能称所有场景目视通过。
6. [同画质性能定位](../stage11/performance-audit/REPORT.md)：无符合门槛的新优化，A/A搜索差2.0/2.4/2.0/1.7ms低于5ms gate；没有实际 per-frame cache invalidation 证据。未合入实验，未复测无结论的软件跑分。

## 明确尚未恢复／验收不通过

- Gutter/dynamo secondary-flow 独立尝试上轮没有完整验收且没有保存到 GitHub；局部曾420 paired model及5/8真实样本，不构成通过。当前源码不可获得，manifest明确排除，保留 Stage8 既有行为。不再次重建此实验，不声称已恢复。
- 原历史同画质 R53/RB2 性能机制尚未证等价恢复、真机30Hz未通过；保留旧数据和 Stage5/11 负证。
- 本轮受用户明确预算约束只做语法、核心、每宽1条真实关键回归；未重跑双宽完整自然局、四旧终局、夜访完整组合及各设施全交叉，故 Stage11 是**可恢复、限定验收候选**，不替代 Stage10 稳定回滚。不是已遗失 RB12 原字节。
- 连续手绘帧、爪尖接触误差、纵屏真实美术、目视/真人/听感、官方微信编译、iPhone/Android真实设备仍未验证。没有新原画、降低DPR、移走真实敌人、绕过任何受拒操作。参考此前 Riot VFX 和 Unity 动画标准：真实来源、形状明度、接触时序而非无因果装饰。
- 仅恢复阶段到此停止，交父线程核实额度；不自行开启下一阶段。
