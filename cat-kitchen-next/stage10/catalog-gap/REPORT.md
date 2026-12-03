# Stage10 / catalog-gap — 已安装设施升级前的真实供电后果

## 锁源、限制与结论

固定远端 Stage9 `e263e12`，经本地已验证 composer 从既有 R50 原件与各阶段适配器内存构建。本独立候选只改 screen 展示，不改规则、存档、付费、难度、设施上限、能量分配、地图、战斗时间顺序、宿主或原素材。没有写原件、完整 HTML、媒体、截图或上传远端。最初按旧本地 salvage 的 screen 锁检查失败，未启动浏览器测试；经父任务确认实际最终保护链接 hash 后才运行以下前后对照。不存在把 salvage 当远端最终的结论。

|量|精确 SHA256|
|---|---|
|Stage9 screen|3b47a2870a8de858092d2f02fe522ee06d57e7b4e13fa7f810c8d3b4024e22e0|
|Stage9 / 候选 rules（字节一致）|8e91bde3ddbf76029493b14f2ae2b2e43501c01295b762400313e3a6fe25a941|
|Stage9 entry|3e6bc7f5fd9e1d506bf01c52732f0ac252c4bc0f7fd995a2c71192458350770a|
|Stage9 / 候选 host|4fce83a029913d0f824338d9fc5f769b606e49121b5670a50560d56d1aea41b2|
|Stage9 / 候选 native|ed54f25576af07ec35a46275db41c72c14101bba7efe4b987411aaa5c14e7fa9|
|独立候选 screen|59d271bbdb3099d481c8cb6ca433c494952a18fa6e7b8ad47fec9d9dddc7a577|
|独立候选 entry|9e102445384760db58697db2fa10b819337ec7f5e3edbf3babf0e300b5aabb2c|

**已证缺口**：初次购买已有 `powerCatalog.visibleForecast`，本来已正确考虑相邻设施、电量快照及能生效的冰喷等级。已装设施的升级预览（操作抽屉及其效果详情）只有费用、钱包、下一级满供电条件效果，购买后才出现 afterNote；升级前缺实际供需结果。冰喷 Lv1 在供1、需1、有效1时升 Lv2 会实扣76，真实需求变2、有效仍1。玩家在付款前不能据这些状态分辨升级后实际不增加有效级。满供电条件本身不是错，修的是预告缺失，不以降费用/提供电/保胜改变规则。

**最小改动**：唯一三个严格字符串锚在 `purchaseSideSpec` 与共用抽屉行生成。新增 helper `KitchenUpgradeForecast.quote(powerCatalog,room,slot,item,maxLevel)` 验证真实当前位置对象、未达最高级，调用原 `visibleForecast(...,item.level+1)`，返回冻结的 flow/ice 字符串。仅 device/info 视图加入两条现有测量系统的 14 逻辑字号全宽行；不动初购、分类、改装、回收、手势及实际交易回调。原来没有电量关联的型号以及满级/过期设施引用仍无预告。无额外弹窗，无重复预估规则。

## 真实 H5 前后测试（非真人或实体手机）

浏览器模拟触屏320×568、390×844，使用实际 H5 节点路径/真实 trusted pointerup，实际 drawer 文本与命中目标数值；没有截图。初始化历史均由真实 Rules.create、calibrated seat/旧 seat、finance、build、正常正收入生成；非凭空赋予资源/生命/时间。320是新版本合法历史，390历史由原R50 API生成后经当前restore，仍无新行为 marker。进入实际界面后无游戏状态注入。不是从全新档完整自然局，而是合法历史恢复的针对性交易回放。

每个宽度在锁定原版和候选各走六次真实触摸：
继续守厨房 → 实际冰喷 slot1 → 效果详情 → 返回 → 升级（不足） → 自然一拍来粮后升级76。
- t16 钱包74、差2，实际升级禁用，不扣款、不改等级；t17自然增加2后按钮可用。
- 原版双宽两个抽屉都**未显示**供需/有效级预告（beforeDisclosureDefect=true）。
- 候选双宽两个抽屉实际均显示「供/需 1/1→1/2」「有效冰喷 1→1级」，而原用途、效果、差额和费用保留。自然来到可付状态，真实支付76一次。
- 实际后状态能量都是 made=1, need=2, ice=1，无假增益；与原版及独立 Rules 模型完整原始状态序列化 SHA **逐字节一致**。
- 320后状态 b4b730ef77e34358649ab6ee2afee07c134bfad2242d0524e9cf6794a546c872；390后状态 5d34feb154b9b5741028f3ac628f2470f8d28276f0318a81e055397b137d8b7b。
- 原版2/2，候选2/2，四次均无页面错误。旧 marker 缺失仍缺失。

## 模型 / 实测 Canvas 字号布局，不冒充全设施实际手操

使用真实 Rule API/既有 Stage4 power-catalog 和 Stage9 PurchaseLayout：68个 ID 的实际首次建造模型与 helper 对照，5类非空（ice/power/bridge/crank/charcoal），63类无关不新增行；实际升级7例，含无/有邻接、供不足/足，费用与能源结果均依原 API。举例：

|型号/条件|付费|供/需变化|有效冰喷变化|
|---|---:|---|---|
|冰喷／供不足|76|1/1→1/2|1→1级|
|冰喷／供足|76|3/1→3/2|1→2级|
|发电|40|3/0→5/0|0→0级|
|桥接／无邻接|52|1/0→1/0|0→0级|
|桥接／有邻接|52|4/0→5/0|0→0级|
|手摇|48|1/0→1/0|0→0级|
|炭炉|52|1/0→1/0|0→0级|

五类各级（未满级）× logical宽158/183/186 × 目标高度50/64/72 × 限高496/536 × device/info，864个布局；真实 Canvas 测量，不输出像素，最大高度488，低于最紧限高496。高级布局是受控状态组合不是已完成的关卡/玩家存档。支付、满级、过期引用返回及旧档测试不变。

## 范围及仍未复验

本专项不制造第二缺口、不重复已证实的史料和大矩阵。源中既有进入 title/prepare/mapSelect、图鉴分类/分页/详情上下文返回、章节/手记/衣橱、快速与实时夜访分储、workshop/district、守护及暂停线路均未修改。上一阶段全设施分类报价、布局互斥、回收取消等证据属各自锁源；不是本轮所有菜单和342等级实机重新测试。旧合法存档本次抽样为真实历史冰喷；非所有迁移世代。未作性能测试、微信正式编译、Android/iPhone真机、真人试玩、图像观察或美术验收。

## 文件及重复方法

从工作区根运行：
```sh
python kitchen-next-20261203/readability-stage10/catalog-gap/upgrade-browser.py --log kitchen-next-20261203/readability-stage10/catalog-gap/before-e263e12.jsonl
python kitchen-next-20261203/readability-stage10/catalog-gap/upgrade-browser.py --candidate --log kitchen-next-20261203/readability-stage10/catalog-gap/after.jsonl
```
原运行证据保留，重复时用新的 log 名；脚本锁 Stage9 原始五 hash，严格验证组合。

|文件|SHA256|
|---|---|
|upgrade-forecast.js|d57ab74e573511b8cafb6d6d2218233681d039b11cf3a7a41b3ec5b8f86c23fd|
|upgrade-forecast-bridge.py|1811753524f23d5d475d2884e633de433f066af50f8374048e12fe7c10d8b5ad|
|upgrade-fixtures.js|e1c3cc721ea806c0d1261af06e8fb41bcfd80af0d0abbf766f47dc82081aae41|
|upgrade-model.js|eb9c40fb24d197faddfd4434e4e965545a28c83e6f1a82ac54b05febffa2c24c|
|upgrade-browser.py|115f11bae607ba538e3e3a9c168513251b441cf6016c13ec3251e28c3010f129|
|before-e263e12.jsonl|0cffc64d5368cf50b622bfb1379ba6db840258682fddf976f0523490c01cce22|
|after.jsonl|eb44f86860bf11114dded41d74405acfc9406d004503d39abbf05a3e04b2a20f|
