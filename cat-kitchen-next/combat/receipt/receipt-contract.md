# R50 当前四模块：战斗实际事件回执

当前 aid-composed host rules SHA256 `1df141b57568b8bc01234e3b30d27dcba57f1091c869cf0100bc4cede1d44437`。新独立回执模块+可逆适配器内存合成 `a93153ecd1dfaeeec048f2a91d7c8b82a37f535b30387216c59dfeacb74f3ff5`；未写入、复制旧 R50 原始源码或素材，未上传。

## 旧事件限制（真实源）

R50 伤门/主厨/护盾结算写在 `second(s,visual)` 来猫逐个循环内，不是独立导出的 damageDoor 函数。旧 `contactMeta(actor, mark)` 在实际伤害、技能附效、主动盾提前 continue、泄压阀和蓄盾计算 **之前**；旧 mark 只含 room/kind/target。mark 本身同一对象后续会改 target='shield'，不能只按首次 callback 或后值推断实际保护对象、每击伤害、是否真的吸收。自然回补可掩盖整秒净变化；多个来客同房可能先后破门，改变后续有效接触，或被门外进门延迟/主厨死亡跳过。旧 contact 有效 actor 引用不是唯一留存猫，终局 prune 后可以不再存在。

`skillAt===s.t` 也用于橘猫/长舌猫普通攻击，不是必然技能攻击。真实 slam 局部值在 windup 清除前计算，pressure 是 host 实际使用的旗标；回执不改变其规则行为，若旧存档存在非法旗标不能用回执冒充合法技能。

旧 shot callback 在水/冰/被动风或糖伤后、复苏及冻伤消耗之前。event.damaged 包含被动减血，miss 可以仍伴随 damaged；event.frozen 是当时施冻，不等同本秒完后仍冻；米袋复苏可让当时 hp≤0 的目标真实存活。聚焦分配 mode 的 slots 是实际唯一设施索引；传统 mode 原事件无 slots，不能伪造按每件设施的物理归属。worldPoint 用实际 mapLayout，旧 point 的兼容用途不变。

## 可选新回执合同（无存档字段，旧 API/回调原样）

- `visual.contactResultMeta(actor, mark, detail)`：真实每个接触已处理、同一秒后续来客尚未处理的时点。actor 与旧 pre callback 是同一引用，mark 与 s.contacts[index] 同一对象。index 为本秒实际 contacts 数组索引，合法唯一，t+index 辨识。detail及嵌套数值快照冻结，不参与规则计算，不保存在 state；观察 callback 必须只读且不抛异常。
- t/index/room/nominalTarget/actualTarget/legacyTarget/attackKind/outcome；before/after 含 hp、door、shield、barrier、valveReady、food、actorHp；appliedDamage 为真实已扣耐久而不是越界整数；ruleDamage 为实际末段规则伤害（主动挡击不算该值则 null）。activeShield、valveUsed、valveReduction、barrierAbsorbed、barrierJammedOff 为真实处理结果，fatalChef、doorBroken 为本击导致的过零状态，worldPoint 为本击规则位置。
- nominalTarget 只能 door/chef，是受保护对象或真实接触点。actualTarget 在确实扣目标耐久时仍 nominal；仅确实主动盾、阀减、池吸收、破盾损池时且无耐久损失才 shield；无实际损失/吸收则 null。outcome hit/blocked/no-effect。部分吸收仍 true hit，并可同时读明确吸收字段；不从 legacyTarget 造假效果。active shield timer 结束 decrement/烤梨回复在全秒结尾，before/after 是**本击**，不是全秒最终盾值。
- attackKind normal/slam/pressure，不以 skillAt 分类；其他技能副效果（摄食、糖浆、炉火、口袋偷粮等）未新增独立具体事件，本回执不能完整区分这些非攻击主类型的所有视觉状态。
- `visual.shotResultMeta(actor,event,detail)`：仍同一旧 shot event/actor 引用，在实际 revival 检查后、死亡/击退、stun decrement、后续接触之前。t/index/room/worldPoint；hpBefore、hpAfterPassive、hpAfterVolley、hpAfterRevive；passiveDamage、rawProjectileDamage、committedProjectileDamage（不把负 HP 当额外活体扣血）；miss、freezeApplied、stunAfterVolley、revived、shotKilled、actorDeadAfterRevive、waterLevels、iceLevels、actualFireSlots。shotKilled 只在 projectile 真正消耗剩余活 HP 且未复苏时真。若被动已杀死而同时有射击，不能称 projectile 杀死。水冰同时命中时只提供合并 actual projectile HP；没有虚构逐设施/逐类型实际扣血拆分。actualFireSlots 在未分配旧模式为 null；若最终场地仍有 actor 也须区分其真实 post state。

## 验证

`battle-receipt.test.js` 6/6；`receipt-model.js` 用实际恢复的 GitHub aid 模块及原始规则在内存中比较，15 controlled 例、16真实规则计算拍；controlled 6/12猫来源为真实 R.create/seat/合法 opening 选择后自然 t30 产生的猫模板，明示控制初始同房已抵达及特定伤前HP。真实设施通过 Rules.build/action/finance 等法定操作配置，不改变伤害常量，不把密集受控样本宣称为自然六/十二猫波次。

- 6 普通门伤每击12，门90→18；12 传统门破第8击只扣6、后4击改打厨，65→29；12 scene worldRoom 门破后4外猫在 entry delay，不会伪造接触。
- 终局 fatal 主厨 HP17→8→0，第二击实际8、规则9，2个真实 contact 而非6，actor 被真规则移除。
- 主动盾真实保护门和厨，6个 blocked；合法二级阀全挡长舌厨击9，同秒后门伤真实；蓄盾12全吸与蓄盾6部分吸都区别；5件隔声帘零效不假盾。
- 实际充能一拍才有 pressure24/slam30；普通橘猫不误标技能。闪避+风轮：旧 damaged=true，passive2/projectile0；水弹真实击退 hp5，米袋复苏则不可报 kill。聚焦6/12每次真实 spray/ice 物理格0/1只用一次。所有比较完整状态/旧 callback/无新 observer 状态一致。
- 独立自然进阶 seed101，74步自然败与旧规则 state/旧 callback/终局完全一致，55个contact和56个shot真实事件；自然未被强迫胜败。
- 独立只读补充（不改锁定模块）：突袭模式实际自然 t50 产出破盾擀面猫，受控放置已抵达，法定 aegis 建造+真实 t11 充能、t12 slam：barrier 打落8、吸收4、门实际扣26，actualTarget door，前后完整模型相同。map1 法定借入、正常37秒资源购买5 felt + aegis，控制6只长舌到达 t38，全6条旧 mark 为 shield 但 barrier1→1、吸收0、实际耐久0，回执 actualTarget null，完整模型相同。无浏览器/图像观察，此补充只读执行 console 验证。

所有结果仅证实际规则/回执契约，在 renderer 真实入口采用及双尺寸实际视觉/人眼验证之前，不宣称动画已通过。原状态数据结构与算数均未改。

## 可重复校验
- battle-receipt.js `fc7ac7449c311f1de0771c23172f478739328b1f6d36858e6acdc3183b87874d`
- r50-receipt-adapter.js `afdc4fbd1d770f4238341a2564e92f1f9c7f61eb030fef06dc2404f3ac843e4f`
- battle-receipt.test.js `a6d8125588d0925ca28e0fc671709986a7afb6d2885b0bdde4ce163810e216ef`
- receipt-model.js `8b0aaa3dbb5a53127f0fe360476b1506d2faae57372c12e786cac98b9baa3118`
- model-results-v1.json `9ff8147b77ce8ad7cff8b6ed6b7eaceac2c0e5fa1663ed0684eef1be4ca547fd`
- unit-results.txt `a2d294d98713891190d0044daa3c086c8a5c841116cad23c65917dacd0aefff7`
