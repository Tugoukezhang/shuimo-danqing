# 《别让猫进厨房》Stage7：P0-A脚点/朝向与P0-B真实弹道/暂停恢复固定验收

## 1. 固定生产新开发源码与恢复

- **Stage7固定生产源码 `d1f15f99af820ed19853431bb246c32b18e7b860`**，ground-effects/manifest.json blob `44663239761bfeec7bfc001cd021c1fb8d3a510d`。独立分支 `dev/kitchen-new-20261203`，Stage6 `fbe67f57c5aa903d36491851a365dde1cd46b06a` 保留；其验收 `9c6d98c1d0f48573b4f22e5e70f1908993712484`、历史台账上一快照 `e2f89cd0408711340447914a78a3b36b1708c743` 保留。main、R50及旧包不覆盖。
- 开始时选定云机曾离线，严格重新连接后实际核验保留的R50完整包 `7b7f33ebc7a07751d73c0da9e4df0ccc5f40aa4b6914ffa9880a93727081c12f` 和Stage6组成。此次原R50和三轮旧独立恢复目录仍在；远端回读36个新源码/测试/manifest文件、逐项blob一致并写进新隔离目录，真实181,925 UTF8 bytes。五组成hash实际匹配，原规则、H5宿主、原生game.js逐字节不变，45媒体URI原样。约11GB空间。新源码持久保存，**不是找回遗失RB12原始字节**。
- 5个独立新表现模块：chef-feet、chef-travel、chef-hurt、shot-contact、defense-clock。准确合成前四独立变更 screen `a284f31c7365b54e0063ee998971272d257cd36a5791a16f657e19ea26cf62bd`，再用 explicit checked link 接防守时钟（防止相同flights at字段冲突，保留真回执metadata及新时钟），不是静默覆盖。Stage5性能实验、Stage6拒绝密集标签实验均不合入。
- 合成命令：固定Git checkout + 所有者单独合法持有原R50 + Python3/Node：
```sh
python -B cat-kitchen-next/ground-effects/assemble-ground-effects.py --base /path/to/R50 --checkout cat-kitchen-next
```
只在内存严格组装，核对Stage6五基线、source/adapter SHA、唯一锚点、重叠编辑、明确link、JS语法、screen不加入数据URI及原宿主/规则/媒体/分包不变。真实浏览器测试还需要所有者的本地R50、Chromium和历史QA目录布局；公共仓库并非完整游戏包。回滚直接选Stage6生产commit。

| 组成 | SHA256 |
|---|---|
|screen|4c11269643c2c7ba2cf5cefc762f72925160bed9f7f5a9c681f8c265cc5e2173|
|rules (Stage6完全相同)|7537a8f6e987cffa7710d91b419e00c2a67ee67d83ffef019a06b5672eff7de9|
|entry (17473278 bytes)|167d0184ae4f6a294ee1b3a1ed7c3de0b789c425e65bf2f07766f5006907d519|
|host (完全相同)|4fce83a029913d0f824338d9fc5f769b606e49121b5670a50560d56d1aea41b2|
|native (完全相同)|ed54f25576af07ec35a46275db41c72c14101bba7efe4b987411aaa5c14e7fa9|

## 2. P0-A 主厨脚点、迁灶和方向

### A1 实际旧衣装支撑边偏差
实际真实两尺寸基线6/6，合法历史真厨房进入 t42 HP65、门破后 t43实际橘猫contact chef HP55，角色原outfit12 pose0/2均偏下3.6925逻辑px；控制真实motion未就绪但actors可用（不是所有真实常态）的既有fallback默认pose0偏5.88、受击pose2偏5.49818；真实熄火猫t35/ember37/门54导致outfit5 pose1同3.6925。原chefMotion静态fallback统一.93，实际原图alpha≥32 exclusive底边48衣装pose 187/192，默认actors四pose [220,218,219,219]/220。新按实际选中atlas及尺寸校验，未知资源保守原值；不移动规则脚点、不缩放身体、不裁切新图、不伪造支撑姿态。明确face−1才镜像，lobby脚点和原motion .96原样。
- 候选实际6/6，10/10 paired世界样本原完整saveSHA、世界投影foot、source裁片、x/size相同，只有y校正，最大残差2.10e−13。
- 13×4×2方向×两宽实际Canvas受控draw几何共208/版（各宽104）全部保留源裁片/尺寸/中心；新每宽52负镜像52正向，最大偏5.88→0；312纯布局矩阵、未就绪与异常restore单测通过。**pose3为当前无世界实际caller的受控几何，不能冒称真实世界欢呼路径；alpha底边≠解剖学脚掌，旧连续手绘帧及真实语义支撑未补齐。**
- 最终固定源实际390 outfit12 t42 cook→t43真hurt，1可信触摸，HP65→55，两pose同rule foot CSS(60.753771,622.882686)，rect[15.253769,534.252474,91.000003,91.000003] 坐标相同，仅源裁片从[0,576,192,192]变成[384,576,192,192]；与A1独立实际存档、foot、source、rect全部同，残余2.10e−13。无pageerror。

### A2 迁灶主厨真实当前路段方向
原trailTravelActors45把face固定1、moving看整条trace净位移，明明向左/已停仍右向/继续走。新从真实R.retreatPosition当前区间 first inclusive trace 取向，已实际走过横段或自己的WeakMap保留竖向/hold；首段与刷新无证据时保持原neutral（不读未来goal猜）。moving只当前存在非零、有时长路段，规则路径/速度/碰撞/费用不改，斥候独立。
- 实际0/9/18×320/390 六条追香/选房/迁灶回灶路径前后6/6：各119可信触摸，追香4.10s、扣粮12、t5到合法备用灶；390代表真实暂停/保存/reload/回己灶。1380 baseline、1379 candidate，1379严格配对帧的原完整stateSHA、saveSHA、trace、世界/屏幕根、targets、门层/绘制顺序hash、伤害、斥候、同态动作坐标均相同；保留少1个不可配对reload初拍，不宣称每帧相同。
- 原301左向错误、240实际默认motion镜像错误、282停步仍moving，候选全部0；已知纵/停499帧保持本厨方向（原257错），实际默认motion retained340无错（原177错），held首cell608（原188仍换帧）。A2单独静态hurt不声称全部镜像，A1联合修复。迁灶受伤未有防御真实receipt的方向时，只显示真实行进朝向，非编造攻击方位。
- 最终固定源320 map9 房1→0，225严格配对帧、22可信触摸，100左/8竖/117停全正确，已知竖停86保持，held首cell93。47个实际hurt static由A2独立矩阵+1→最终−1，source/size/顺序/foot保持，A1坐标校正导致47 y矩形预期改变；实际源actors pose2[440,0,220,220]，219/220支撑计算Y最大0.00001670、中心X最大0.00000953逻辑px。没有新图。

### A3 实际防守受击方向
原真伤害receipt src左于chef仍画右。用现有实际contactResultMeta实际Target chef+appliedDamage>0及有限worldPoint/chef，横向明确时朝来源；真正盾全阻、不伤、仅竖、无有效来源、相反同时方向冲突不猜，就原/已知方向。保持实际240–660ms姿势时窗、原攻击HP和末击。
- 独立A3+A1实测5/5，32真实receipt与完整rules状态相同；320 room1六真厨伤65→11，390 room1 mixed12真实6厨/6门含aegis，四伤帧变成合理face−1并实际镜像；右侧控制+1不变，全盾6未伤不触发；真末击HP11→0两个实际伤9/2，5帧朝实际来源并镜像，原foot/side84/crop[440,0,220,220]不变。A1+A3独立探针prefix顺序与最终不同已记录，最终组合额外真实复验。
- 最终390 mixed12真实受到攻击，12 receipt+全状态相同，1 trusted Continue，4伤帧正确镜像；248ms source[440,0,220,220]，chef foot563.175150663，actual x endpoint337.710→253.710。没有位移、改HP或虚构无依据方向。

## 3. P0-B 持续弹道及防守特效时钟

### B2 实际普通水/冰命中与来源
旧drawFlights使用root近似，实际身体有lean/bounce/scale，枪也有朝向/角度/回弹变换；旧miss终点仍在目标矩形内。旧实际非终局击杀后猫被规则移除，后续仍有原弹道到其位置，这不是新填充虚假活体。新将实际post-commit receipt绑定flight identity/actualFireSlots、实际源slot位置和item identity；同帧记录实际body和gun变换的既有renderer语义锚，miss明确在画框外。原75+55ms delay、170–285ms duration、规则命中与冻结不改。真实passive已先杀且没有shotKilled/freeze时抑制虚假身体命中FX，无新增旧HUD pulse。
- 双宽×6/12受控合法实际continue→t32，before4/4 after4/4，完整真实post规则SHA完全相同。活体语义接点偏差最大3.8775→0.00003053逻辑px、枪语义接点2.3107→0.00001585，48原miss落框内→0；实际slot0/1/3/4分配绑定、ice实际冻结与免疫不假冻。真实旧R50 API创建marker缺失合法classic继续390 1/1，5真receipt actualFireSlots=null，10代表原slot0/1 flight保留，rule hash `dfde69c36f20fffd4ea00ab0cde61b345cf847f4006aaab721db3963efe70634`，marker仍缺，不冒称旧未分配模式具体每槽。新纯仿射20 gun/16 body-miss组合及identity、实际/legacy allocation等通过。
- 最终固定390/12代表1/1，真实水击杀4、水miss0、水击5、冰冻结2，post SHA `981cb57fef698c28b6f001ecb7a3c413c6afb5dbecc7546d69f49d2348c0032b` 同；24活体样本max2.895e−5、4slot muzzle max1.572e−5、miss框内0。B1活动时钟与规则beat推进一致，实际到达顺序保留。**原非终局死亡目标已移除，独立20个FX/no-body样本、最终5个仍存在，未添加有误导的活猫ghost，不宣称普通击杀完整死亡表现。** 当前是实际变换语义锚，不冒称爪尖、枪像素或解剖接触。

### B1 独立防守时钟，末击桥保持
原实际Stage6两宽：合法历史正常喷/冰真事件；暂停720ms规则clock152、存档同，但原 projectile消失、kick归零、FX年龄仍推进；守护mend实际78→90且耗真charge，暂停1120ms原guardian + emit消失。退出原旧objects仍残留但实际已过期/无可见重播，不能声称旧每次重播。
- 新以与原模拟同样max250ms活动step推进独立防守elapsed，暂停不变。仅def timestamps age（genShot, drawFlights, kick, faceGun, emitLayer, guardianFlash及classic），夜访和UI phase保持；退出/non-defense/身份变/真正刷新清def临时FX，真实刚cast例外，休眠/重入不重播。终局tail继续真实过渡，immutable flight时间域换算wallFlight(f,now)，不偷改规则clock/attack、终局输入闸。原效果delay、duration、recoil260/emit560/guardian950和240ms contact保留。
- 独立真实双宽2/2、20可信触摸，pause46连续帧720ms同两真水冰弹坐标和回弹actual draw arguments、clock152和def1152不变，resume168/1168真实推进。guardian71/72帧1120/1136ms exact paint，clock488/def1488，真实规则hash同，resume正常。退出/重入清理。
- 最终390代表1/1，11实际可信touch，46/71pause样本、原raw SHA和真mend均同；活动ledger两flight/一emit/一flash无重复，真实返回/重进及刷新+Continue清临时表现、raw存档不变。没有冻结全UI，没有用wallclock替代真实逻辑。

## 4. 固定远端恢复真实完整入口与保留规则

- 原43/43核心规则使用实际组成rules重跑，5新模块unit通过；rules/host/native本轮未改且原45媒体不变（前Stage6原生17故障模拟等仍为此前证据，不冒称本轮再次微信真机）。
- 全新实际自然320新手t65胜（27/27可信touch），390标准t98胜（37/37），首购/教学、t15暂停+真实返回/刷新/继续、奖励只1胜1局，零pageerror。两最终raw SHA与Stage6完全相同 `12123cfceb2fca115f1c6c4749648236038c50c971ef288ccaf7c2679968d411`、`c58b8997624764afa8b9487363157eaf915be700f5753f11d751aaaaf4ba98af`。
- 双宽旧合法历史终局4/4、12可信touch，四最终raw逐字节与Stage6一致；胜真实flight80ms、hit304ms、结果576ms；败真实末击240ms、结果736ms。原750ms早期输入闸、旧marker缺失保存均保留。不同旧残余视觉被清理，不伪造旧特效。
- 双宽额外真实CDP安全区map0/18 retained UI 27+36=63可信触摸/拖动，34/34关键检查点完整raw SHA、实际targets、world/cook geometry、所有UI label字段、动作、存档和最终owner逐字一致；真实prepare/选图/fit/zoom/pan不选房、己灶→盟灶→回己灶、迁灶禁止旧/盟房、合法目标、明确保存、refresh/继续/新房正确。320实际Canvas[22.1875,44,275.625,490]、390[4,44,382,766]与Stage6同；320常用44逻辑实际约33.69CSS，仍需真实触点布局。
- 首次根测试调用恢复批次正在进行时误读未完成store，路径undefined，两次在开浏览器/写日志之前失败；核实完整36文件后用明确固定路径再运行，以上真实结果非挑选成功重跑。各专项保留实际负面QA/不配对样本等报告。
- 以上均真实Chromium trusted touch、规则实际时间虚拟加速、Canvas几何/调用、模型或VM（所标范围）；不是像素人眼美术、真实FPS、真机或人类胜率。

本地实际证据日志SHA（未上传原日志，仅源/报告可恢复）：
|检查|SHA256|
|---|---|
|自然320|bbd73e7f59963f2a0355c7616a3db43ab5f66015d2fda77adff73339ec8e1413|
|自然390|083ef6d9b1c9809a5b7c4472e6ec08bc6d135fe38650a9e9c2d875656672149f|
|旧终局4|a0599111011d8aa70ef6595675ee3ee1d2f06d130bc620aaf6591a667a94ab49|
|最终主厨脚点|0e835f43e9fedc99cf4fc717a25d004607417fd13537a3f3ababc206e7103a02|
|最终迁灶A1+A2|dbc16011ebdb3e68cc0767fa86bebf9385632f74131a6d5fbb9dd9a574fc9101|
|最终受击A3|1f8f0b27088071b9a654c598636a9c8cd7168d6a6a1eadde9bc0df9718ff5d2e|
|最终弹道B2+B1|0040c68f07533d2e3c852d2683892a75e8fb2c50b7c476e1de13143d3071f9d2|
|最终暂停B1|4f2cf79ce4dc20e7f6e83e490d56cfeaa0a01522948c713dade777176bcee133|
|最终map0/18 combined|d8bab777ef8cd12d2f8f75857cd8239d9418729b6ffe824301e9bbf5a2cfe507|

## 5. 仍需恢复的实际缺口（不宣称老RB12全部找回）

[Unity 2D动画](https://learn.unity.com/article/how-to-animate-2d-characters)明确侧面可镜像、上下需要独立方向、持工具会发生左右手差异；本轮只据现有图集真实镜像和支撑边，不冒称新上/下原画。实际猫研究[Bishop et al., 2008](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0003808)涉及伏低姿态与踏步相位，本轮未把猫的脚底bbox或旧约19.65px当真实解剖学接触；现仅橘猫有普通多帧，18非橘普通连续帧缺。早期165ms目标非现原生f2的真实240ms；本轮保持240ms而不强行加速/变形。 [Riot VFX](https://www.riotgames.com/en/artedu/visual-effects)强调效果准确来源/状态、克制，不堆假反馈。

台账更新详见 `qa/r50-rb12-restoration-ledger.md` Stage7加注：P0-A已解决明确数字锚、行进/受击方向及停顿问题，仍非全解剖脚掌/原画连续走位；P0-B已解决普通水/冰真实renderer语义接点和暂停/恢复，普通非终局移除死亡体的末次可读表现须保持真实已结算不伪造alive；历史165ms和真爪尖仍需源原画。下一步 P1-C逐个真盾有效/到期、最终stun、自动治疗/维修/供电/资源实际因果回执，以及P1-D密集标签稳定/过小触控与地图构图。不要再重复无结论性能试验，保留Stage5负证。没有新独立手绘资产、真实微信编译、安卓/iPhone实际性能、物理呈现30Hz、真人试玩与目视验收，仍不得称上线；此前受拒写盘/截图/传输绝不重试或换通道规避。原始工程/图片/媒体/凭据未上传。

## 6. 独立新源码、测试和文字报告逐项GitHub提交回读

以下均正常独立dev分支新文本；后续QA不改变固定product。实际日志仅本地。
|ground-effects/相对路径|commit|blob|
|---|---|---|
|assemble-ground-effects.py|a7ef150e62e539974ce1adabcc7892f0f58ead98|d16700e25f380e6dd486ac8b498c60985b567dbc|
|stage7-browser-regression.py|81cdaaf0f4ede564b8c63089d3ca5531786ce4cc|d73ab65e72ca895f733e4044e35124e148ef28d9|
|chef-hurt/chef-hurt.js|3b37ccd8316df1ce7c3878fdd11f6ab25fe37044|5fa65b10689ea9db63b83993de35a86bd01cb9cd|
|chef-hurt/r50-chef-hurt.py|54ef52a66043efb40afb22ab194eea298db398e4|fe528614404bf836c6cb10b6ca12f3827e0c6f76|
|chef-hurt/chef-hurt.test.js|9e86823b5664c3e7c730841c788b44f99cc25f9f|61431cbc62b7a33a956a577dc1214cd357a5a4d6|
|chef-hurt/chef-hurt-fixtures.js|85daa622b76cfb4c820b534a02bc56bbccf310df|a97f51c9447c4226c18a5bdfa239e03384693584|
|chef-hurt/chef-hurt-probe.py|2f0779f97ef2fd0bc2e6db1e6c0eea95137fce55|3c39da3ca2acf736a9885cbc158ad910ec765c42|
|chef-feet/chef-feet.js|6bd612ca5e40edd7839d93aa390a7852f3a1678c|a01fd8f028422b33f1b7352468daff3b5152e707|
|chef-feet/chef-feet-adapter.py|52dc7f3793bf9d611f4ea7b4ace6ad1ff226ddf0|bfa4d451c79b447f0a460ae802c7437e650df32f|
|chef-feet/chef-feet.test.js|78c95fd952517c775f1dae068b79a6cfaaa01526|83910ec3d0ce269ebf744f1239e03b03b3b78286|
|chef-feet/chef-feet-actual.py|d4c13f3ec972c974b9bbb3d30a00e8f633690890|2cd914eab2461c478de2983f0fa15e0a9c2dd0e6|
|chef-hurt/REPORT.md|c45f15e8a0059b7aecb1396d5f11b5afc0e47661|183569b95d08c6e10fddc943163aacb395f222fd|
|chef-feet/README.md|dde09c85f1caad901ca384b9d4c8b69ac21e0756|7ad0f4e3d7e5c69317d79bf44a30cda7e94af064|
|chef-feet/chef-feet-compare.py|35a15036d851ac2709b70261d549e78f495efdc5|f779b1d6c5055104be5949d968f446e8f9d387c7|
|defense-clock/defense-clock.js|e5ae8825f98467cdf58b6fcdde1a477e74b591aa|38a86f8f4a03fa7c1fd3e11497df0a8d2734d8d5|
|defense-clock/r50-defense-clock.py|77630924c77e7709bebeed72187c3b4f00905ec8|ec582ec6857626c858ab6a9fc501dcf8424b38bc|
|defense-clock/defense-clock.test.js|28298c918d4e9493ef3f8e7caee0fcc27f3480a0|15f1b413d697514155f76228ca9b815906d956a3|
|defense-clock/defense-clock-browser.py|552c74cf3cbc04727342a3ada7522f21a5993ff2|8c11a65df5865ef6e468fcd6ead2339541517919|
|shot-contact/shot-contact.js|cf4169824987395d895a2c4f35caa6d931d59acb|708ae08cee3ab980448137e8078b4e2ca507ce0d|
|shot-contact/shot-contact-bridge.py|42a79d909e5a0d29fbb8de07a6edad4d610acadc|df324688c245a2d01ef5a201493d2ac81a0ce8a2|
|shot-contact/shot-contact.test.js|bf88397f5bb80e53f44af212c2c614ad79769488|0fe7d97f7cfff77e2b644b9c41b9716ae9c516ad|
|shot-contact/shot-fixtures.js|79f110ba12965027b3376334a10a18dbe1fa1cd7|6cb14cc11190ef40060141881dc24b8b061b808b|
|shot-contact/shot-browser.py|cdc68a6c28f50837b3d07e47f9522241c68dad5b|e5a72e5587a05d86127feb545338916b43630933|
|shot-contact/legacy-fixture.js|88e8f2a93ff36871f6c11d5000eec44de1f8a638|ebbb50cff9c09b033b8595266d6681bc06cb6893|
|shot-contact/legacy-shot-browser.py|0f1fc312d295c65c4e489cb43319d4081f12826d|5dccbde1860d89d716b18b29b20d7f6ac9ff3a5d|
|chef-travel/chef-travel-facing.js|231aa53c0856ec32e9371c0eab7a004aed7d2a37|010d75afe0cc970bbe9c936a0e5b719ecde10d82|
|chef-travel/r50-chef-travel-bridge.py|e7be6e64b23ed87863759501aba4b57c9b962f2d|12449b390060b66b806b1ff601c4a03356f1e6d3|
|chef-travel/chef-travel-facing.test.js|e9cb9ff17447f1b9b2c38d28698bf8f4c1266470|ed73d0cc5d0ef19bf19141900f6a3f889dbb44b5|
|chef-travel/chef-travel-browser-v2.py|a93314195933a3c39ea0249cf508cb1bf244a2b0|31377aea5b5e3049828a05c9c28bbe79d2a640af|
|defense-clock/REPORT.md|4539031dd6c77e7ff81f4d27a231757767d0590b|018a10a5ba9fccfdfa545a6fbe3a9bfbd5c1787b|
|defense-clock/defense-clock-final.py|be83a891ae5798f430ca0031558f1f0d485ae80f|5c3a78a8fe2444a8546852ce9df9a83225a1ef94|
|chef-hurt/chef-hurt-final-probe.py|e3b056c8a8e451456e52ab79a9aa2ad1e73d411e|f7d11951b1ee0814033a3b725f62cbe58b0e56f5|
|chef-feet/chef-feet-final.py|e47fd8a1ec1a03d583a3154ad6e73dd5ff9ccebf|0917ec7136fead29ea278d3aba6263d10570f406|
|combined-qa/retained-map-qa.py|3e3b40a5560d87e2e2e595170a427b690f91f7b8|bcfc802075116b82e17cbf67126bf53729294535|
|combined-qa/compare-retained.py|e102072086b5a912cad61ab37afc5a1610caac13|c3add53c79de7cf06b0ab01ec460d95b3eba38ad|
|manifest.json|d1f15f99af820ed19853431bb246c32b18e7b860|44663239761bfeec7bfc001cd021c1fb8d3a510d|
|chef-travel/chef-travel-report.md|219c45471a2ce5c7c5d6182f47089a8f26fd8107|eb02e5e30af2c2d9e0c68090e4798dc033d955d5|
|chef-travel/compare-chef-travel.py|c9268a198981a8e6f05acd1703a4bb5524e239c3|6935e281e461aa19648e6fa41cd71a5f3769b5c5|
|chef-travel/chef-travel-final.py|c9195f1a4bb48aea0cef24ebb4f3044ef6319abb|acc4fd15e5250d6994229a1ffdb6acdb498972fe|
|shot-contact/REPORT.md|8dcdeff051b0ff25e197ba24c8a9d94d2c08a770|e8feeb15029c995f4b9ef8876a2c3d9cacbe7021|
|shot-contact/shot-final.py|462353fac3fd837a6953466feae74a3472b20f64|1b6844d1b6af81af99e675e1fe0e3207478e2134|
|defense-clock/FINAL-390.md|9566d1a5148f6585a2df0e95834aac59496c5589|1b3f0acbdd366eace103b9ef0352f7f8aebe15fc|
|chef-travel/chef-travel-final-report.md|79c2d4b3ac8d7daf3e1ec91dccd5d75158a3b266|9e1e2730c3264ac5829b5386bd33da464432f39f|
|combined-qa/REPORT.md|4145d141d451b7389e7683e87f1177f123d81018|8c2a3f9c0833775256d2d374860693d2ae01ecac|
