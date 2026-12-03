# Stage3 存档保护与夜访取食即时持久化

**实际最终锁：** remote 8f2ad824212095abf8780840f2654e4f2e193ea2；本专项仅内存组装和本地纯文本证据。未写入原始 R50/旧图、未保存完整 HTML、未输出/上传任何截图或媒体。H5 45个既有 data URI 完全相同。正式微信编译、Android/iPhone 真机和真人观察未完成。

|最终组件|SHA256|
|--|--|
|screen|2c0f778033857a213b95771c6015432c5458473b77d65f5dae780d8fe0bf6f8a|
|rules|a93153ecd1dfaeeec048f2a91d7c8b82a37f535b30387216c59dfeacb74f3ff5|
|entry|aea443131420daed4d1aa162011468bc0ca17749cb7a9e0800b9f4e1d16fd69c|
|H5 host|b585f11cef74da3e4767d6585b75e080b21ab044b1d759c24c4efa1500cf92b6|
|native game|5c7c3a1a6a89bcd8fdcad10f367f4e7b7acbfe255d7c9a1c916e738bdacc699c|

## 真实问题与最小修复

在原 Stage2 H5 web host，parse 异常返回 null，导致下一次真实点击覆盖坏 raw；合法结构内 record:null 导致门面图绘异常；旧 live cats:null 继续守房绘制 filter 异常；存储写入异常被空 catch 静默。真实夜访中取食可在整秒之间提交，而保存只在秒数改变或终局，因此听到/看见已取食并不代表当时的存储已更新。

新 `save-night.js` 独立 storage guard；区别无记录、解析/形状坏、读取失败、写失败；异常记录或不明读取结果不写旧 key，给出“旧存档异常已保留 · 本次不保存”或读取失败；可临时试玩，**没有自动删除、重置、覆盖原 raw 的入口**。写入失败显示“保存失败 · 请勿退出，稍后重试”，同一会话下一个正常写入成功才清状态。只在既有页面非交互副标题/状态处提示，不改变按键和业务命令。页面安全 restore catch 保留旧数据。真实夜访 food 改变加到既有按整秒/终局保存条件中，不增加每帧写，未改 HP/伤害/门、夜访终局或奖励规则。

- 模块 SHA `5a064e0f90ce319e6d05d40c285c9f702add1b9d1e766d946ecb9af97248968a`；adapter SHA `10499d942248e86b84a7a57151ed521b81dbf15018ce94f0b6d3f0ef8defbe3d`。
- `adapt_screen(old,source)` 对锁定 Stage2 prefix=source；`adapt_host(old,source)` prefix=adapter（H5屏幕已提供独立 helper，宿主不重复定义）；`adapt_native(old,source)` prefix=source（独立 CommonJS 作用域）。所有锚锁定；rules 不变。
- Stage2 screen `864898d9a67344ad5076b1e00cccc057f96ee8ab43857efb9d82c8ac572d68d7`；entry `e96770c19638a7d6ee7db4ce0133747be3a6ef41747c672c18b5e53a3c3441a0`。
- 同一独立候选 screen `49a851f502a850d537e45787a31941cefe5c5ce3690b112ccc3d5b1c1895f563`、host `5de4ce307a46dd959955d83e5a9dfc0d0af3315a929248611e3158dcce3d1471`、native `05bfd46933d624c8eca7cf95953c46a38ad9c66274b6e5dd52b3208deaee3e49`、entry `9d1b88c4eae36ef26bd864cfb47f01694670f7237c2cce3daaa7394fed01b8ae`；node syntax全通过；既有媒体45/45完全等。

## 独立候选真实前后双宽矩阵

真实 Chromium 原生触摸＋Canvas 文字和实际运行状态只读观察。坏 raw 注入和 quota 错误为**明确的独立初始故障模拟**：有效原型由实际 R.create/seat/second 得来，再破坏单个字段；不是正常用户档。夜访与新设置是空档真实按钮路径，没有局内写字段、改币、改HP或强制胜率。

|用例|320×568 原 Stage2|390×844 原 Stage2|320×568 候选|390×844 候选|
|--|--|--|--|--|
|截断 JSON 后真实猫咪夜访|坏 raw 被覆，无提示|同左|原字节保留，明确提示，无 error|同左|
|record:null|title muted 读取报错|同左|原 raw 保留、临时试玩提示、进入 Hub，无 error|同左|
|live cats:null，原 t31 合法历史|继续守厨房后 hud filter 异常|同左|原 raw 保留、临时试玩提示、进入 Hub，无 error|同左|
|quota 模拟后真实开关声|UI改变，写失败无提示；后可重试|同左|提示实际出现，原 raw 保留，实际重试成功清提示|同左|
|空档真实实时潜入、橘猫新手、破闩/实际进餐台|取食1：内存4.192，raw4.000仍0份；正常硬刷新保留（hide 保存），真撤离胜只计1次|取食1：内存4.176，raw4.000仍0份；正常刷新保留，真撤离胜只计1次|实际食物提交时4.176立即 raw同刻1份且looted；真实刷新继续、撤离胜，二次刷新仍总1份/1胜|同左|

独立候选10/10通过，0 page errors；前置基线中 cats case 的 test failure 保存为实际失败证据，不当作无法复现。baseline **正常硬刷新原本即可保留**（不能谎称刷新必然丢档）；真实缺陷是未等下一个整秒或 hide 即被突然中止的持久化窗口。没有模拟系统断电或杀进程，不承诺所有硬件故障不丢数据。新即时提交后只可能有未持久化的普通帧推进，真实取食状态已入存储。

新档正常设置额外2/2：两尺寸真实点击开关声，record 已存无 foyer；真实确认选房、正常计时后 foyer 存在，守护形状验证全部合法；首设刷新误入选房是其余专项的独立修复，本测试不冒称已修。

## 兼容及故障边界

9/9纯测试；实际历史 API 从 room-defense、r3、r4、r37、r49、r50、R50-restored-clean 各自生成 map0/9/18 合法 seat/live/夜访/quick 共66个实际规则模型存档，66/66通过 guard 和当前 restore，R50 原 test.js R2 缺 debt/contacts 与旧缺 guardian 仍接受。非 live 旧记录可缺 record/cats、旧 room 可缺 floor，历史迁移交给 Rules.restore；不将真 null/破损结构当正常。不是对任意第三方篡改或所有未知历史快照的全量迁移证明。

实际适配后的 native game.js 在 VM 中用模拟 wx.getStorageSync/setStorageSync 执行：损坏 object 原样保护、模拟 write fail/retry、read fail 保守不写、合法空字符串初档可存，四项通过，最终 native lock 亦再次只读 mock 同样通过。未使用真微信 SDK、真实用户钱包或真实用户原始坏档。存储错误状态是会话内；因存储不可写并不冒称错误状态在设备重启后可持久化。读失败不知原有记录，宁可临时不保存；不提供自动原始数据恢复/清除。护盾、结算和夜访 reward 不变，未新建夜访模式规则。

## 最终锁代表复验（3/3）

- **320** 真触摸损坏 truncated raw：不覆盖，实际提示；**320** quota 异常实际 mute，提示及重试，原 raw 保留。
- **390** 空档真实开始实时潜入→自动点心，mealTakenAt=4.176，存储同一提交时间4.176，food1/looted true；实际 hard reload、真实再次入口、返回出口成功，第二次 reload Hub 仍 nightWins1/nightSnacks1，没有重复奖励。
- 0 page errors，五哈希全匹配。源级 Canvas 数值/文字，非真人或正式设备。

## 纯文本证据（SHA256）

|文件|SHA256|
|--|--|
|before-v1.jsonl（320）|a706e76923030b287e8671215b17722b2b303bc910e4e0affa671caa455bba51|
|before-v1-390.jsonl|3530f515c5f708ff29a4250684c594f63c07c19fddc6d04da4107bb7cffaf8bb|
|after-v1-320.jsonl|495f82dd1a207cc092eeeaa61237a844c0613c8e35927c8f339063af3e1a3537|
|after-v1-390.jsonl|a02118211589e5488a883bf0923e99f81c7cccce29f535cc9df5cb62eed790d7|
|fresh-settings-both.jsonl|5c116a411e15fc41b34daeea975052631660b4b96a50990b89254c312e2efda3|
|final-r1.jsonl|de3cbfc2415689c56a23c25751630638206636a7e8d7e74962c8b27e95d59517|
|legacy-migration-results.json|9e01f376465dfda073864533612b567fb9a61c21a1d370860aca9d0ff70bc066|
|native-storage-mock-results.json|45f26021cd9307deba8b833f768ebb8536d32ebd816c97f41c6d149ab4a0454f|
|unit-results-v1.txt|7f59b6db225df297633de64e4825cbf4df8ae2a047a9cce4f48f9f7b7d7b8e70|
|save-night-browser.py（含 final CLI）|ff54707f82b5bb81f421edfcb5556231652bf4dbe2a197609cfb14820b48f0b7|
|save-night-final.py|bfd5e9e429a41985a4b9b3b9ab1f09f3beb7e7274f7d89ee542818a615f3a972|

注意原记录的 source/entry 字段是未观察器插入前的实际产品组合，通过 composer 全部严格校验；观察器只收集实际页面状态与文字，不篡改 rule 或真实用户交互。所有原始负例保留。
