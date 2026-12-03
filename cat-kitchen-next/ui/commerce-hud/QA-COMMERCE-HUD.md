# R50独立第三阶段：采购预览和战斗资源HUD

## 指定专业资料及界限
本轮已实际读取 Apple [Designing for games](https://developer.apple.com/design/human-interface-guidelines/designing-for-games.md)、[Game controls](https://developer.apple.com/design/human-interface-guidelines/game-controls.md)、[Layout](https://developer.apple.com/design/human-interface-guidelines/layout.md)、[Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility.md)。以直接点对象、少叠层、触点常用44×44pt/低频至少28×28pt、文字默认17pt最小11pt、跨宽高比、安全区、按下状态、形状与色共同反馈为设计参考，而非宣称网页CSS px等于原生pt；内部目标小字实测尽量不小于11 CSS px（实际效果/费用≥13 logical），不靠缩字体换空间。Apple以小字4.5:1作为常见对比指导，本文数值来自真实程序实色而非像素目验。

指定 [网易游戏学堂反馈原则存档](https://github.com/Tugoukezhang/ziliao/blob/main/output/netease/articles/ca_120.md) 标题《游戏UI设计规范大放送：用户反馈设计怎么做？》，档案来源game.academy.163.com/course/careerArticle?course=120&isMaster=0；原站此轮工具不可访问，不能宣称是当前网易官方规范或已核对原稿。依据存档的反馈重要度、轻打断、真实数值与状态形态同步、按钮及时回馈等方法。没有照抄任何示例图、商业游戏原界面/资产、原作布局或原画；本项目自有R50作为唯一具体实测基线。无需额外弹窗、导航红点或遮挡场景的常驻资产。

## 源码锁与范围
只读实际恢复 checkout kitchen-next-20261203/restore-git-combat-6a07，内存composer screen864898d9a67344ad5076b1e00cccc057f96ee8ab43857efb9d82c8ac572d68d7, rulesa93153ecd1dfaeeec048f2a91d7c8b82a37f535b30387216c59dfeacb74f3ff5, entrye96770c19638a7d6ee7db4ce0133747be3a6ef41747c672c18b5e53a3c3441a0。独立模块精确adapter：最终screen7169d6497d88a7ff2dfc7759e10a3a0dda397466920f237a8f4fa572e8568a7f, entrybf307e23be19a9016e46df5bbc30e4b1c095f1ae2114d75428e91912dae1a4a5，Rules仍原字节。仅改原drawSideContext/drawSceneDrawer建设卡和同一抽屉内预览、sceneHeader内live普通与district资源栏、对应局部绘制函数。不改sceneTop/Bottom、场景投影、输入全局guard、旧售卖/迁灶/守护/胜败规则、终局外链或其他专项；所有真实价格由R.constructionCost当前房/槽、R.energy实际当前房、正确支付钱包s.rooms[s.player].food提供。没有修改既有源/素材、生成或保存完整HTML、图片、缩略图、截图或传输媒体。本专项不上传文件；父代理独立文本持久化。

## 实际故障与解决

### 1. 建造预览/真价/缺额
R50实际320、390 fresh native touch新手入座room3，原侧抽屉185×242 logical只有设施名14、价12，无用途；原直接点卡就付钱。真实跳过教学→维修机器人扣32后余额18，下一空格喷只显示“差 9”，没有预算所需完整价格，尤其非教学不会有修好的第一Guide专项报价；此前底部抽屉brief只取第一子句，可能不足以说明条件（仅源码核查，未观察到底部实际）。不能凭图形猜用途。

新同一抽屉内：所有设备卡明确用于预览，非可负担状态也能阅读；仍原位置/面积，d.kind不变，d.quoteType选择后局部内容呈现，返回列表保持原分类/页。列明全原规则公开的当前用途（R.calibratedEffectText）、真实价格及己粮/缺额，缺额时仍可看详情但实际支付按钮不存在（只绘禁用）；只有“建造 N”才调用原firstBuildGuide.build。无二次额外modal、暂停或外加覆盖物，购买前的一次选择确实用于获取必要用途（侧栏放不下68种长效果）。价格变化重新计算且不得确认旧报价；当前槽/房及规则许可、类型以及d.quoteType守卫。实际旧按住误扣及多指guard由其他专项，最终集成复验。没有创造任何额外花费、折扣、援建资格；完整效果文字来自原规则公开文字，不声称全面校正了全部真实效果逻辑。电力不是食材货币，HUD显示当前供/用，不捏造建成后的供电预测或新增资源。

两宽真实候选v2均：
- 维修列表→预览，其名、实际“每秒修门 4 点”、价格32、己粮50，打开/取消不变完整状态；返回分类维修，重新预览后实际建造32才变余额18，设备真的落格。
- 不足列表价27差9；喷水器预览实际“每件对一个目标喷水 5 伤害”，价格27、己粮18、缺9、禁用“缺 9 食材”。真实点击禁用不扣料、不建造、完整raw不变；回列表保持攻击分类。
- 找建造组后数页进入援建泥刀价格23、己粮18、缺5，真实完整说明“在队友房购买或升级时，泥刀修仍完好的门 4 点”分两行，不横压，不购买；回列表保持分类页，再切攻击/重新选喷。到真实t5粮28，自然可付，明确建造27落格粮1。
- 鲜档有效教学：实际推荐j5，预览/返回列表仍build不误done，再预览点击“建造 27”才真实买并done，粮23，原2/3与3/3数据保持。不是强迫玩家重学或替换skip。
- 实际侧预览确认目标171×50 logical，320为151.76×44.375 CSS；390为185.25×54.17。返回列表76×36 logical，32067.45×31.95、39082.33×39.0 CSS；本次修正上一预览版本h33/font12使新返回实际字14逻辑/12.42CSS(320)。名字17、用途13、价格15、己粮/缺额13、付费14；所有抽样preview重要状态未横压，320/390缩放分别.8875/1.08333，最小preview字体13→11.54/14.08 CSS。实际价27和缺9各未压；32维修价逻辑宽85、喷水用途157.5、泥刀两行156与118.5，都在167可用宽内。侧列表价格/首选字13提高。
- **负证**：原侧列表卡42 logical即32037.275 CSS高，仍未达常用44但已超过次要28且仅选预览、不直接付费；原分类/分页12逻辑文字仍32010.65 CSS，未改这次。真实两个宽度逐个8格共16次放置探针，均为左158/186、右185宽×242侧抽屉，未自然进入底部抽屉；底部采购预览实现同一既有rect但**未在实际入口自然验证**，不使用注入强行宣称覆盖。右侧185实际购买路径已测，左侧158/186实际确认仅列表/关闭未支付；应保留后续更窄/其他地图/底部实测。

### 2. 战斗资源及危险HUD
危险使用真实恢复规则生成合法初态（不是改HP或余额）：真实 create/seat3/calibrate novice，自然 Rules.second 无购买，t38门30、t41门0、t48厨20粮146；加载该可复现model-derived存档后真实点击“继续守厨房”→原workshop→总图。区分此受控合法模型进度初态与真人从0秒自然打完。两宽原/新均t48 door0、hp20、food146、真实energy1/0、timer72、急语“房门已破…”，不更改规则。原workshop难度10logic/导航12、资源13、4次级hit29高；原district钱/秒12、HP/门13，钱包hit25高且与HP目标重叠1逻辑×38逻辑，危险数原均普通白（hp20/65未进原<.30 tint）。实际新按原.sceneHeader结构分割，不增栏、不盖角色、不改全图相机：
- Workshop 钱/供用/门/厨15logic（门/HP宽实际29.19/37.54逻辑，均不横压），难度及导航13logic，hit32高；四目标分离1逻辑间隙，x3/59/119/183,w55/59/63/64。原画资源数原值不丢，真实门0、厨20用暖字和局部描边+短耐久条；低门<=30、低厨<25是明确值，与现有危险提醒口径一致；不足供电need>made数字供/用也形态提示。常用直接点对象保留。
- District 同样实际数字15逻辑；钱和新增真实当前房供/用同一列（x173,w65,h54）一个finance入口，门x6 w81、厨x89 w82 y22 h32；互不重叠。原回房/暂停53×45改53×50，按钮仍在原sceneTop54，不侵入世界层，点击都仍为原动作。
- 320实际钱/门/HP15字→13.3125CSS，难度/导航13→11.5375CSS；39015字→16.25CSS，13→14.08CSS。原320次级状态25.74、district finance22.19和门/厨24.85CSS；新workshop/district门/厨28.40、district finance47.92CSS，390分别34.67/58.5。district回房/暂停320高度44.375CSS（原39.94）、39054.17（原48.75）。危急新框在实际Canvas strokeRect确认：workshop(120,32,61,28)/(184,32,62,28)；district(7,24,79,28)/(90,24,80,28)，#e9b18c line1.3。两者真实危险字#ffd0ae，正常#fff4dc。实色对比估算（不测纹理/像素）：workshop正常10.41:1、危急8.06:1；district8.87/6.86；预览用途#e9f0d5对#344e3d 7.77:1，价#fff1c9 8.11、缺#ffd0ae 6.46。没以颜色单独传达：数值条/实际文字、可识别框形态配合；不新增闪烁、卡片或弹框。
- **负证**：尚未实机安全区、系统字体、1000+食粮/极端电量及所有长标题逐项横压、移动首领密集牌（独立专项）、场景文字低对比光栅/目视原画、原生微信编译与Android/iPhone真人测试；不宣称所有HUD/全局HIG已达。Apple参考为原生pt，本文CSS不能替代。价格/用途文字在实际抽样完整，不夸大68个设施全量真人场景已验。直接点击反馈和失效由原pressShade及独立input-guard负责，不新造音效/震动。

## 数值验收和持久锁
原baseline-v1真实6/6路径34次可信touch（2宽各commerce/guide/danger），复现故障计作测试成功，不称原版无bug；候选v1 6/6 70次，唯一最后字号/返回h调整后锁v2 6/6 70次可信touch，无page errors。六个对应**最终完整规则状态raw SHA均等于原baseline**：commerce t5 food1 两宽72c27d2b7c84582e2b3ad56537a3b76f75e2ed61c899b83b9f507e537e7b8b17、guide t0 food23两宽46b5ff894cc6ccc70e568684a9a78be150521243c5d3364b195ccac330c3a488、danger t48 两宽86f93818fc8be643d9ef1ce6feeef1c00225366ab7a621d50db19c9a22406a74。真实preview返回、不足点确认及费用条件使用完整状态比较。
Node独立真实原Rules68报价及效果调用全部无状态突变，非匹配槽拒绝、真实支付和产粮、真实邻接木工台折扣27→24（旧报价拒绝）、援建真实己粮、失守拒付、实时HUD数字均通过；不是完整逐设施实机或新规则平衡。
bounded slots-v2 2/2流程38次可信touch但保留未找到自然底部的两条负证（不能当作两宽底部通过）。

最终组合 remote 8f2ad824212095abf8780840f2654e4f2e193ea2 父代理恢复与提交，据实际本地manifest build_sources核验 screen2c0f778033857a213b95771c6015432c5458473b77d65f5dae780d8fe0bf6f8a，entryaea443131420daed4d1aa162011468bc0ca17749cb7a9e0800b9f4e1d16fd69c，rules仍a93153e…。最终390两条实际commerce/critical danger复验2/2，27/27可信touch、无错误；完整末状态SHA精确均为上面独立和原对照值。实际缺粮禁用边界、原支付27留1、危险数与框均可重复，独立input guard组合没有回归。未重复撒大范围测试，最终仅390两关键例，本模块独立阶段双宽数据须与最终例区别看待。

## 文本证据与复现
- commerce-hud.js c74336635c3e7b0645de4987ecefd32676fa175764c37b2a87b79ff30200148f
- r50-commerce-hud-bridge.py b8c06bc5f1385ca37ddc74fce6d18b1ff841d1ed3eaad404744b5c299e6b9d15，精确 module_source+换行+changed exact source。
- commerce-hud.test.js af2b658674913f3b72752ca24ae57d553e8e7d0dd0d29d06672142feeaa6646b
- commerce-hud-browser.py ea9bb69f9a371ba15e650f45a107d128da2d455f1d2d62de74f3d34a08142dde
- commerce-hud-browser-v2.py dfca782838aca16b16506d223241a687f1c24359f1b415c62bf1f99330642120
- commerce-hud-final-390.py 1f52818b1762fae89e905f8e3a96646152ec9d9060c9a461b16ddd7d9faf9746
- baseline-v1.jsonl 1a68cedb92b4f507c3154c9aceb655ebaf15086ab4f9dcc9e713d2cb18e428cc；candidate-v1.jsonl d2ea844c1d0e53cd117247246822eac6220c36a523c69faf87ab4a5ab054c884
- candidate-v2.jsonl e56da25ff6372c6ba8a8d5ee4eb252cd151646a3ed6b9cd78af77c8614154208；slots-v2.jsonl 72e12b144c07ea78eeff891423164550cae95651838df65807dac40ad8e58d1e
- final-390.jsonl 45f05af4658f98c84f74d943101d8693aa4704a1702930745eab64239a6cf7c0

workspace root执行 node kitchen-next-20261203/ui-stage3/commerce-hud/commerce-hud.test.js；PYTHONDONTWRITEBYTECODE=1 python kitchen-next-20261203/ui-stage3/commerce-hud/commerce-hud-browser-v2.py --candidate --log <该目录新jsonl路径>。最终组合用 commerce-hud-final-390.py --candidate --width 390 --log <新jsonl路径>。全部仅文本代码、真实Canvas label/矩形/颜色和hash、无媒体文件写入输出或传播。不能以数字反馈验收代替美术原画、设备安全区、正式发布或真人测评。
