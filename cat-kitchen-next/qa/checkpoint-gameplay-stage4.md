# 《别让猫进厨房》Stage4：玩法规则边界、章节与完整入口固定候选

## 1. 真实恢复和回滚

- 上一轮固定源码 `8f2ad824212095abf8780840f2654e4f2e193ea2`，验收 `b473f321b38701464f8673b4047e603f1718cf70`，均保留。
- 本轮独立开发分支 `dev/kitchen-new-20261203`，**Stage4固定源码 `22c99c9267d043e42122bd2dd0c0fe1eedca6ef6`**，game/manifest.json blob `99db420cf2f81e3d4451755b331bcf368d354260`。不改变main。旧R50及历史包不覆盖。
- 原始所有者R50档案 SHA256 `7b7f33ebc7a07751d73c0da9e4df0ccc5f40aa4b6914ffa9880a93727081c12f` 不变。本项目是独立重建的公开新源码覆盖层，必须由所有者另外持有原版R50；不是上传了整体工程，不是恢复遗失RB12原字节。
- 从固定远端22c99c9实际读取105文件（已独立恢复过的Stage3 71文件+新34文件）。71文件仅已记录的Stage3 QA测试扩展不同，产品基线一致。新34文件实际写入独立恢复目录，168,546 bytes；以该恢复目录和已独立复原的精确Stage3源实际组装、运行完整自然局及旧胜败回归。逐项SHA校验，原45条内嵌媒体完全相同。没有上传原始工程、素材、密钥、受拒数据、截图或完整HTML。
- 恢复命令（Python3、Node.js、整个新开发checkout及合法持有的R50）：
```sh
python -B cat-kitchen-next/game/assemble-game.py --base /path/to/R50 --checkout cat-kitchen-next --stage4 cat-kitchen-next/game
python -B cat-kitchen-next/game/run-final-core.py --base /path/to/R50 --checkout cat-kitchen-next --stage4 cat-kitchen-next/game
```
组装过程只在内存，检查上一版本五精确hash、各module/adapter哈希、编辑重叠、依赖link、JS语法及原内嵌媒体。函数build_sources可返回内存中的screen/rules/host/native，但不生成或发布实际发行包。实际浏览器QA还需所有者本地测试历史和Chromium/回归布局，不承诺公开仓库独立运行。

|固定最终精确结果|SHA256|
|---|---|
|screen|7cee8b97974abf0dd0cbe8860ad717c090483c688ba29a4fd380e1e0feacd3bd|
|rules|7537a8f6e987cffa7710d91b419e00c2a67ee67d83ffef019a06b5672eff7de9|
|entry（17446389 bytes）|8b90c281626eb13c356b8fe900c8aec272e1e6a45588e47420518321fcd1f639|
|H5宿主|70d902fdb745b0a5f9c6cdb092fca52fe9e0f4ef49479030eb92c3bcef203fe8|
|内存原生game.js|85e25247a37aec1f8192cada95454fbfa60b1cf58ac8bcedd0dd4c235812e881|

## 2. 实际规则与反馈修复（按证据，不为脚本胜率改难度）

### 冻水轮与密封柜
旧规则在真实满供电两冰喷分射时，以单目标分配冰级=全房总冰级判返还。两只HP28的来客由真实波次生成模板，受控合法到同房，满供3/需2/有效2、实际两个slot分别真实冻住且HP28→26、stun1；旧只产2粮、没有返还。新仅对真实新开局 `freezeRuleVersion:1` 使用分配该拍的供电快照，每个真实冻住且存活的目标按原冻水轮返还公式，结果实粮6（原2+返4）。原攻击伤害、敌HP、控制时长、攻击顺序及目标不变。真实未命中、免控、非冻结拍、缺电或已死亡目标均不产生虚假返还；旧raw缺marker保持缺，classic旧条件不改，真实新create/newKitchen才添加marker。旧同状态1394逐拍一致；六份实际历史规则来源×三地图代表90续接状态一致；12个固定/预先留出种子×三拓扑的标准/进阶自然模型，172个实际新增符合冻结条件的事件，不能冒充真人胜率。独立双宽8/8实际路径，最终390旧/新/Lv6三者3/3。
密封柜真实偷粮起始最多8，原等级5/6文案错误写10/12。合法逐级模型实际偷粮8/6/4/2/0/0/0；单台达到Lv5锁汤锅；6级**直接保护上限仍8**，文案补足不增防盗；无数值变化。最终实际设施界面确认，见专项报告。

### 章节与地图
真实裁判原已严格满足目标且最低守时才胜，没有改其规则。50场预定义策略模型（5策略×10章）得到31胜、10己厨失守、9存活到120秒但任务不达；目标优先合法连续打完10章。35秒旧档下一tick一致，重复tick不重复奖励。27图三拓扑各9，108房路径有效，建格5–9且与通行不冲突。
真正缺陷是活过截止但目标未达，不应被称为厨房失守；达成任务后等待的最少防守时间未写清。修复非紧急信息栏按真实目标/剩余守时解释，紧急危险仍优先；结算区分真实失败原因、进度及结算。真实第2章25秒收成25/25、仍守15秒；33秒再守7秒、39秒再守1秒→40胜。真实旧存档119秒→120秒，任务0/25、己厨65/65门78/90仍活，应该“章节目标未达”，不发奖励。独立双宽6/6、34可信触摸、32对应状态完全相同；最终5/5、21可信触摸、22状态，旧章raw一致且不加marker，新章实际marker1。护邻单独死亡为源码/纯函数控制例，未自然观察到，不宣称真实全失败类别都实玩。
负面节奏：8章目标优先策略己厨最低65，章6最低38、终章20，不同章波次仍有同型，缺少真人验证的变式、恢复段和独特事件。不能将脚本31/50换成人胜率或宣布章节平衡完成；没有调血量或人为保证过关。

### 采购电力与图鉴
真实冰喷Lv1升级支付76，实际供1/需2/有效1；原仅显示已升级，未解释可用冰级。新真实预览显示当前/购买后供需和有效冰级（用现有规则的克隆slot即时计算，非未来必中承诺），真实升级后反馈/finance展示有效等级；19秒合法购买发电机20，实际供3/需2/有效2。独立两宽4/4、80可信触摸、52个完整状态完全一致；最终390 power/book 2/2、40触摸，旧电力9/9完整raw相同且marker缺失。实际图鉴68设施名称12页完整展示，购买无需进度解锁（68/68各自合法API fresh build），显示真实基础条件；原guardian图鉴返回重置分类页码，现维修分类第2页、来猫第2页都保留。常用图鉴返回/页签/页控50逻辑高，320实际44.38 CSS。非全设施实际购买/全部底部和左侧布局证明（原左侧/底部和小字项目仍保留未测限制）。
两独立适配共享finance一行，composer初测明确拒绝重叠；采用精确link不删功能。左compact写真实应还30粮和缺额/足额，右有效冰喷不动。最终390实际欠30、钱包2，显示“应还30粮 · 缺28粮”，左宽105.47、右有效75.84，逻辑净间距95.53，13字号，无压缩。

### 借还、每日能力、夜访搭档
借30、全额还30、未还禁止再借等实际规则原本正确。原UI余额6欠30未说明缺24；真实等到第6秒工资足额再合法还，费用与奖励不改。每日“回甘”原显示暖汤1灵但首次成功不扣、仍要求可用1灵；真实首使用0扣、第二次扣1，新文案分别说明，未自行修改0灵门控。26/26每日真实日期模型，6组固定/留出借还，20/20双搭档固定/留出模型；另真实尝汤猫第一次取得1份、后续特技消耗1份并同拍喷水。滑轨、温汤、回炉的消费/上限采用实际规则，低成本回炉上限仅以源码公式确认；照料最多回2、拆闩最多减2、每局一次占1步无点心费，可能同拍喷水，非灵巧猫不提示不存在的侧跳。独立双宽6/6、85触摸、31配对状态相等；最终320 finance及390 daily/partner3/3、44触摸，18检查点除新marker1外完全相同。

### 选房、继续、地图印记
原待入座章节返回标题清掉章和foyer，同章重复重启走廊；实际2.565秒、队友占房owners[1,0,0,0]复现。原地图印记待选可覆盖章节/地图；live本来只读。现待选回标题/同章点击复用完整真实进度，印记待选/live只读且解释；空闲印记仍可开目标地图。真实4.5逻辑点地图短滑至导航错误切换，全览/聚焦现在不跨域，合法正常tap保留。原重选房同帧立即退出丢档本轮复验发现Stage3已修好，无重复改。独立双宽12/12、修复8项两宽实际负例，前后92 native touch-end事件；最终2/2、22可信触摸，390真实49秒失败重选同帧保存seat/foyer，立即真实reload全save一致继续。无规则改动。

### 可选画质与按下反馈
默认原高分辨率不变，仅明确点选低分辨率，独立偏好存储、不动现有规则档。真实320高639×1136→399×710、390高780×1688→488×1055；刷新保持低档、再次切回原高档，CSS和完整规则状态/触摸映射一致。此为用户主动低分辨选项，不是默认降画质，更不是30Hz性能达标声明。6类代表衣橱/标题/厅入口/准备卡/章卡/猫卡按下明显反馈，3.3逻辑点滑出、取消移除且无动作；合法松手依旧原输入保护，画面不做无关粒子。最终320画质及衣橱+390猫选择2/2、24可信指针事件、无页面错误。宿主真实源码VM模拟验证wx不同DPR、安全区映射、偏好重启，不等同真实手机。

## 3. 固定入口全流程验证

- **23个实际页面枚举+最终真实ending=24**。双尺寸final各5条菜单路线、138/138可信触摸，合计10/10、276触摸、零页面错误；同时真实打开选房菜单、战斗暂停等覆盖层。实际浏览/操作：title、prepare、mapSelect、workshop、district、seat、forecast、live、room、shop、detail、book、filters、pageIndex、guardian、campaign、pantry、journal、wardrobe、nightHub、raidPick、night、raid、ending。title→衣橱实际选择13套并为一套实际循环4动作、书目真实遍历68设施/19来猫名称、实时夜访选择19猫、两夜访启动和保存返回、10章卡片/27全图准备选择循环（不冒称所有10章实机通关、27图实际全局、19猫每技能和13×4纹理全验收）。23页面route观察器只读记录screen闭包的状态，在精确原入口内存插入observer而不改游戏动作。
- 完整实际自然新防守局在**独立恢复的34文件源**运行：320新手 t65胜，27/27可信触摸，最终SHA `12123cfceb2fca115f1c6c4749648236038c50c971ef288ccaf7c2679968d411`；390标准 t98胜，37/37触摸，最终SHA `c58b8997624764afa8b9487363157eaf915be700f5753f11d751aaaaf4ba98af`。真首购买27粮、50→23、实际暂停t15→返回→真实重载续局、结果只记1胜1局。两个最终完整状态与Stage3同路径比较，**只差新规则marker1**，无其它字段差异。这两局没有冻水轮分射策略，不用于证明该特定机制。
- 双宽旧合法历史终局4/4（两个胜、两个失败），12可信触摸，旧marker保持缺失，终局原始存档SHA跟Stage3四例逐字节相同，最后一击与结算仍原时间；真实旧档/新档回归不做人工HP胜负注入。
- 新模块测试13/13；原核心43/43，真正使用固定组装后rules、旧测试源码不修改。实际新native宿主在Node VM里验证质量、音频、存档三组模拟接口均通过；H5入口与原45媒体未改变。
- 负例保留：最初320 route-audit在mapSelect最后一帧page已切换却还没绘制workshop，observer读空按钮；等待下一真实RAF后通过，非产品改动；基线所有10路径最终通过。两独立适配的共享finance锚也先拒绝、通过明确link解决，未静默覆盖。

本地新数字证据hash（仅测试源和文字报告已上传，原始日志未上传）：
- 最终全菜单 `861e0e49b13611a0f00278fb082ead6776d78a1185c505ad79f46b10b6c3e279`
- 自然完整局 `fe69932882dcb58a036db5acca093557c215c9a69ff3a06480180d53cd49c11d`
- 旧档终局4例 `80b05e419a1529c9b89c15ca9914de6e60ef033dcea63d217674e5bad30979eb`
- 冻水轮 `693419c405c3c273b001917cf478e995ccb729130b2493cab939f802e67e6931`
- 选章/选房 `2872cfa431f5bcab3cae15aea9cf44c87989d38a7f2f6558a2a5416687926a4a`
- 章节 `96762f550a6bf6cb793290f19a916356c8eda3813208f9676b57f4eeaca7fee7`
- 经济 `f6e38b07fce2dbdd3c17cb4c82841cb2c3380bc33f731941fcf02f2242506bc5`
- 画质与反馈 `7e9cd23d6812c875cff6ab34160f73a4df7ac85684eb34c1a79456bc614167e0`
- 电力 `41dfc55b4477db9978f5ace09c54a1bd037f3db82650e0b30943cb71a5d5d547`

## 4. 专业资料及仍未达到的质量门

实看公开[猛鬼宿舍玩法片段（TapTap 2022/01/18）](https://www.taptap.cn/moment/232586687232872332)，播放器确实起播；约12.8秒为可建空格、顶栏金币/电力、入床与倒计时；约27秒显示升级面板及实际50金币价格；44–50秒可见敌在左门、门耐久条、床产生资源的局部反馈。仅参考建筑/资源/门防守和界面层次，不由这几帧推断原作所有玩法或照搬资产。此前B站链接本轮web无法访问，未假造其播放。参考 [Apple 游戏界面](https://developer.apple.com/design/human-interface-guidelines/designing-for-games.md) 和 [The Level Design Book · Pacing](https://book.leveldesignbook.com/process/preproduction/pacing)，合法只读用户私人游戏研发知识库关卡节奏/可测验收条目作为内部方法；该私库原文、插图、私密内容不发布到此公开仓库。用真实项目状态、固定/留出策略、界面按下/反馈和时限验证做对照，而非复制原作。

默认高画质维持，真实数据皆为浏览器原生触摸和观测/模拟规则时间，不等于实际手机帧性能或真人通关率；实际Native源码仅VM宿主模拟。**不是正式上线候选通过**：旧素材猫爪接触/新手绘帧仍缺；Stage3密集标签跳变、过小字和设施框剩余交叠仍有负面证据；部分彩单/底部与左侧构图、真机安全区未完整覆盖；章节节奏真人盲测、真微信编译、安卓/iPhone、音频体验、固定原始画质30Hz等真实性能、目视美术、真人试玩仍必须完成。本轮无新原画写入/传输，不绕过此前拒绝。可用云工作区约11GB，源以远端固定commit为恢复根。

## 5. 独立新源码/测试/报告远端回读索引

以下为game/下新增文件（含QA后续扩展，不影响源码manifest；原各提交保留），均逐项远端写入并确切回读。

|相对路径|commit|blob|
|---|---|---|
|assemble-game.py|504d3953e1bb88ca1bab7900108c77701fc83a56|73665a5067a0b13c719f6797538ed08fd8539bc3|
|room-lifecycle/room-lifecycle.js|dc38606a72cc0ba55723f8931ef3c4b4cd793282|45d463a2a204a241e10d07794527a1a8a3845e8e|
|room-lifecycle/room-lifecycle-adapter.py|4a6ec2dfced6333d647f49121fc7343dc852c472|8f0827de0ce15ac184b23c1d1dfaa3c493f06270|
|room-lifecycle/room-lifecycle.test.js|96c850b314157e21d3b38eb295f7f9a0f135fab4|c42f7fda9bc35ba189c448ad63de8ed5b04b3047|
|room-lifecycle/room-actual.py|9b8fd5763e23762d1ee407371b4efebbcd4bc87a|fc83459896b9f35840dce94fed04ec84038c308f|
|room-lifecycle/README.md|0cc27d1a1c67d0162da1daae3f4c174c6fb7c033|95f07625be88f23addfe86e6298e238253f41191|
|freeze-seal/freeze-seal.js|06780759384ffa96a909ff3fbdd59ce3bcdc630f|6b85f56bec01bd5e7dd665bda766c53c546f68b5|
|freeze-seal/r50-freeze-seal-adapter.js|1269c96e1a5e3748fe94e39aba9767af575ca15b|346f41108179147eba84220c6ad1e72652a04a3e|
|freeze-seal/freeze-seal.test.js|c87ce2ceb4cfe5c7236f5f0d773b51159249dd12|5deae449c6deb666edc9cf805b5ba3fc003402a9|
|freeze-seal/freeze-seal-model.js|2f4a97f27054eecbbbbe2847ad225376f718d202|c06eb30712c20ddc5cfb1214915ac2b67e75f95d|
|route-audit.py|3d69f5a17151c8ede372487664667c36394fd408|6739c4f683f92685b6577f94fb2c341a7726ee9b|
|quality-press/quality-press.js|dd978f4e95f0ff8ef8af85e8cd271d10307488ab|7c26f8afdcf61261b9aa334e1ec46e1310a0146b|
|quality-press/r50-quality-press.py|a7251b5fbbe3f8284338d7b6142d27a90d8a4ef4|9187aa805a2da3d72ab4652b88365240daa4d979|
|quality-press/quality-press.test.js|56f4227638958ef08950f12bac948dc4db04a12d|d1269d87b73e2d70f6cb9d52a8921ac5fac5fb09|
|quality-press/quality-press-probe.py|5501ee1b928a39fd2bcdfc82767cf7a9f931782c|4d1f8f2591a89cafc1c8f8c738706414811bb087|
|quality-press/extra-cards-probe.py|ef58e3e5e94deb1efcfa3d50fbe7e8506e53f6fc|8d0e765620c8a0aa58c1a0e6ab4f3d09eb87e4e4|
|quality-press/native-quality.test.js|f2f0dd0a92dbc4de9d06ec46fddcd3219bc2376e|109501aa80b1b5e07fd30bf90ee03b40c0459bea|
|chapters/chapter-presenter.js|6661502fb92dcd04a446ff51fb7896fd97200f33|e127bdcc8899ee5ce50bcb8f6206e6918e6396f6|
|chapters/r50-chapter-bridge.py|137b267a9e1a919872c5708c0198f4407ed4bd13|531e1df8eec18f53c23c92a1fd16695f4e5db855|
|chapters/chapter-presenter.test.js|0aac07ed3662b066c4d9b33ffaac452203a2e29c|5ff11b5f4cdd42a099be3ccd5250216eedb9189b|
|chapters/chapter-model.js|14e551e71a9dd7913007c31f2b36e12ad4469f43|7506256a56ea04fafebb2f41c474f6f84fd9450f|
|chapters/chapter-browser.py|a5e3637e56d926faac7580351cad70c3de394c76|05a0ad6700566688c495d36e354ce21090f0e6d6|
|power-catalog/power-catalog.js|4b6d7cc610f445160d2266e73b71e9f9965eb1b8|1db54db8539acde7c87c4290c7975d6b0c607a2f|
|power-catalog/r50-power-catalog-bridge.py|fea27ed9889a2795a48f21fc117d0714c412aad2|41463db4a0ad4432d055d2e55eadbd7d65fa7cce|
|power-catalog/power-catalog.test.js|127082e48178e931e3fd6593884913504fae4fef|84f7ac6ca556040f93908eda19ffec9c14159ba6|
|power-catalog/power-catalog-browser.py|d8f6336d2b46af40ba91ce7736979fb123131a51|2a8fd414a2c71cc66c5f185f6fc10aa8603b9748|
|power-catalog/QA-POWER-CATALOG.md|988dd39a6c783a15bdfb178656d04ddf734a47c6|c0c6133e84db56b0f7c36a6b2d9f9c4de0948bb7|
|economy-partner/economy-partner.js|0e67067569a90f666207bab67e44b8a0a24eb6a3|0b42f72d7d74ea4829eaeb6df69b823757b1de0d|
|economy-partner/r50-economy-bridge.py|91c00a3065e2c91dcb69b01d084240174997b517|62f8fec0bfa49492c8bcc24474a11aa333066242|
|economy-partner/economy-partner.test.js|4f4ad422aa3d1ae78b380c5fdd28a272286d123e|5b617fa0166fb3ef51b424b2d8508665acfb1c7b|
|economy-partner/economy-model.js|8ade2a8c632bc29d4ce857718184db98e54fb3e3|0112b0bc941cb9defe7c6e4b13f09037b84d9abf|
|economy-partner/economy-browser.py|fa6c8789946af2a9850faf9fe212064f001ce2dc|ee3ed1647e165ec32851889b7b8c5edec2302ff5|
|quality-press/REPORT.md|4ae3c30c95b44349b255e49f778a2030bd100159|7abeaddc6d0d7197f8d7ba02a423717e4ce021e4|
|finance-link/finance-link.js|fca5b7f967d611085833561299e10decf43633e0|f27790109fb80fdeae3581f34a504c4b9954052c|
|finance-link/r50-finance-link.py|803909d94b34b218c16ab4c88162f3c324af42ea|67e97f8613e70a7bdffc347aa0bb027b2de3acab|
|finance-link/finance-link.test.js|1bbce1e241b7b6c46920a523039a37a6ba555fa0|08091d7346bcbe915952955b7629a93a2cbc7a2d|
|manifest.json|22c99c9267d043e42122bd2dd0c0fe1eedca6ef6|99db420cf2f81e3d4451755b331bcf368d354260|
|freeze-seal/freeze-seal-browser.py|30c5291e56692f3fc57b12df92e996f76bbef593|87c8446082491d94bcb803b0bccf878bc9da335f|
|freeze-seal/freeze-seal-final.py|e9d121c4445670c48789982a8ad9b6fb109d7f5b|a8ae7050e38d63f3992c84ea6e1ed3f3df5eb220|
|freeze-seal/REPORT.md|955fec3ff947f4c031793e7a94fdb7c6002adb10|6a61ef92dd444daccbe2f0507cea18983142e137|
|room-lifecycle/room-final.py|b48797ca8817b005725c1d3fffe447ce1a786cfc|42973e0050380ae8e9c8c9970a5e7e2f83db8d7d|
|quality-press/quality-final-probe.py|a0dbc93d0a5a0dd84ce0a8c2edd192d651cdb69b|dac4c0539e00989ce9a5e7f7b22ad397e9464579|
|chapters/chapter-final-browser.py|5ba18c444b241df3de7662f886c2074d8428f1eb|6473f9c1d9b7ed1995262c7c89a2b437da9a686a|
|chapters/chapter-report.md|5acb364325346d9ed4895e21d8ca8a3efcdd8a6b|32b103fbb9b405f176ee4523e48f7c66d9e71074|
|chapters/chapter-final-report.md|8ebe22f208f8e41414098572834c38b228265ccf|4291897fede10f69997ff4388d7f7434dec191e5|
|chapters/compare-chapter-browser.py|91e832151f95ac47606d553814ac415a3238845c|ec35de151bd566aeb6d31030e0d82b1d59a7a2ef|
|economy-partner/REPORT.md|d78168ee5c1d05a704836a40f3fb0ccb99f7bd97|338e2dab785ed45aae07127baff7c225b5148c59|
|economy-partner/COMBINED-FINAL-QA.md|0efdb4f4d2ded0d3b58bd12f9ed09a8e5bdbea87|69c5b4f67a8343f0be4ebef65bc5d0b735499710|
|economy-partner/economy-combined.py|52e40a58e27618cf38b257a15cc9d1c9c9095d0a|60bc916b538bb119d257be8e7e6ae87d53ff942e|
|economy-partner/profile-coverage.js|6f70a4d83d92e0dab75cd3d2ce15255aab4679ee|a63b30a8baec803986c72f2e7d7bd8116f1f56a3|
|power-catalog/power-catalog-final390.py|30dc489ce3afa79d963216288a8a33ed19e8d37e|6e5e64f55feaa8e6e5b57490ecae84a5d80c4128|
|economy-partner/economy-browser.py|ab13dbdee7a987678cb0f1177beefe216e992025|109cb1c87647c286606c1d12dcc15b57becffd89|
|power-catalog/QA-POWER-CATALOG-FINAL390.md|413d92058b711882058d10fdf807701bb635f23c|ee938d9d0e849083792b8f7d86294e0b72a6f565|
|full-natural-game.py|9f0cea784dd2a133a542c46735bfb0ef5a83e9c9|4be7348ac225b35aeb8bb40c29e50a2286528f92|
|terminal-game-qa.py|fc141058264bb9f636cfd688ce8897ef60a2a34b|cde8e693254cf12cac6e291c9aacdce6d7381a8d|
|run-final-core.py|103226cfc593a7bf5302f53a335f4433cf735cba|39efc981c79ff87a87a9cbbb1bb6b642508fe39c|
