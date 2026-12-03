# Stage6 微信小游戏包结构与资产依赖审计（源码预检，非正式编译）

范围：R50 原有授权文件、固定 Stage4 组合及两条新文本入口。原件、
图像、音频、旧存档均未修改；未写完整 H5、未创建媒体包、未安装 SDK、
未访问凭证或执行上传。逐文件 inventory.json 仅本地留存，内容是路径、
字节、SHA256、图头尺寸/音频头元数据及源依赖信息，不是媒体。

## 实际结构及原始字节

原 R50-restored-clean/wechat/game.json：compileType=game 的项目，
deviceOrientation=portrait，8项小写字段 subpackages。所有 name 与
native const groups 完全一致、root 路径和大小写真实存在、无嵌套根、
无大小写折叠冲突，均非独立分包。

| name | root | 原文件数 | 原始字节 | MiB | 图数 | 原根 game.js |
|---|---|---:|---:|---:|---:|---|
| main | 项目根 |21|2,076,177|1.980|6|有 |
| visitorArt | visitor-art/ |4|1,395,652|1.331|3|有 |
| wardrobeArt | wardrobe-art/ |3|1,958,138|1.867|2|有 |
| kitchenSkin | kitchen-skin/ |11|1,124,654|1.073|10|有 |
| encounterArt | encounter-art/ |4|1,267,838|1.209|3|有 |
| facilityArt | facility-art/ |5|2,112,197|2.014|4|有 |
| figureArt | figure-art/ |2|1,124,442|1.072|1|有 |
| mapArt | map-art/ |5|1,396,733|1.332|5|**缺失** |
| motionArt | motion-art/ |2|649,302|0.619|2|**缺失** |
| 合计 | |57|13,105,133|12.498|36| |

主包源统计包括 project.config.json 和9个WAV；实际编译成品是否
包含、转换、压缩需正式编译器确认。固定 Stage4 源替换量（未保存
合成源码）：native game.js 12,127B，rules.js 90,549B，screen.js
284,611B。原媒体及路径不变、两条新文本入口合计181B，预计源码
主包2,163,056B（2.063MiB），总13,192,193B（12.581MiB），59文件。
这些不是官方生成的包。

腾讯云官方 [代码包](https://www.tencentcloud.com/zh/document/product/1219/68071)
与 [分包加载](https://www.tencentcloud.com/zh/document/product/1219/68072)
文档（前者2025-02-24）提供保守可核限额：主包4M、总20M，
普通分包无单独限额、独立分包4M。小游戏并非小程序，**facilityArt
2.014MiB不是2MiB超限证据**。投影原始字节低于上述保守阈值，但
微信开放文档 [代码包](https://developers.weixin.qq.com/minigame/dev/guide/base-ability/code-package.html)
与 [分包加载](https://developers.weixin.qq.com/minigame/dev/guide/base-ability/subPackage/useSubPackage.html)
本工具无法加载，当前微信后台如有新额度/兼容限制无法独立核定。
腾讯云平台产品文档不替代真实微信项目的正式编译及后台校验。

## 入口问题及最小候选

一方分包文档说明目录root的game.js为入口；实际 mapArt、motionArt
缺该文件，其余6包均用仅注释的text入口。无实际SDK，不宣称已遭遇
编译错误；按既有结构补齐无副作用入口可明确满足目录形式。两个新文件
均在本独立候选目录，不写原wechat根：

- entries/map-art/game.js → 新路径 map-art/game.js，89B，
  SHA 78f29cabd5afef99ae917733b832afe96699a87e2045ada474ca9a57a1f4b19f
- entries/motion-art/game.js → 新路径 motion-art/game.js，92B，
  SHA 22250a9ff0c2a5f41b27c9c28c9eaa0c6dc3fe9e4dd33fa0d7f24fb3c35d3207

两文件Node语法检查通过，原包不存在这些路径，虚拟集合加入二者后
8/8目录入口均在，原资源、声明及地址不变。没有新图片、脚本逻辑或循环。
package-additions.json 记录原树、原game.json、Stage4五哈希及仅新增路径和源哈希。
原game.json SHA 219891450f8b5e040c012cab63fe8da18b2ccfbb27e1b03fe4cf713a7809d68f；
原57文件规范路径/字节/逐文件SHA的JSON树指纹
1108922c873022b22fbe36a3f5ed15544bf7ecd16914f58e7ee097e4634bedb7。

## 实际图集与加载依赖

- 36张图、9个WAV均存在；native groups路径生成法唯一覆盖36/36；
  没有漏列图、未知直接引用或重复运行时key。仅读取图头尺寸，不读取
  或输出图像像素。
- 启动按原loadArt请求core和kitchenSkin共16图，首次触摸触发其他20图
  的分包，成功回调再createImage。loadSubpackage name/root及回调契约参见
  [官方 minigame-api-typings](https://github.com/wechat-miniprogram/minigame-api-typings/blob/master/test/game.test.ts)。
  字段拼写与声明匹配；加载/重试/前后台时序由独立native mock验证，
  不能称SDK实测。
- CommonJS主包三依赖 ./rules、./screen、./trail 均存在。
- 主包：rooms29 1254²；scenes940²（2×2）；cats/icons880²（4×4）；
  guardian512²（2×2）；旧skin512×341保留，未发现锁定画面直接绘制引用。
- mapArt：greenhouse/clocktower1254²，r43Rooms1152²，endings880²，
  r43Environment768²（2×2）。motionArt两张768×384，4×2实际192²单元。
- 角色：wardrobe768×1536和768²（4列192单元），恰好8+4服装行；
  founders/flight/visitors/kitchen-visitors/stove-visitors704×528，
  pantry704²（4列176单元）。规则19猫各有唯一对应图集行，不能据此
  宣称静图具备逐帧新动作。actors880²（4×4）。
- 设施：devices25480×640（11用/12格）、devices23480²（9/9）、
  finalMachines480×640（12/12）、machines480×1600（30/30）、
  facilityArt480×320（6/6），每格160²。Stage4规则真实目录
  **68/68类型均唯一映射**，没有裁片超界或丢设备。
- kitchenSkin gateArt384²（2×2）、hudIcons256×192（4×3，64²）、
  vfx34384²（3×3，128²）、六个九宫格界面图；devices23见上。
- 9个16kHz/16bit/mono WAV，0.1875或0.28125秒，名称匹配全部直接声效调用。

36图按4B/px全展开估72,588,352B（69.2256MiB）；首启16图21,147,424B
（20.1678MiB），只是RGBA像素内存估算，不是纹理上传、GPU双缓冲、
JS/Canvas总内存实测。未降低画质、移动原画或压缩文件来伪造包体。
H5组合45媒体内容已有完整性检查，但H5不是微信小游戏发布根。

## 正式SDK与发布边界

官方 [miniprogram-ci README](https://github.com/wechat-miniprogram/miniprogram-ci-dist/blob/master/README.md)
给出项目类型miniGame、合法appid及项目路径，Project创建需私钥或路径；
预览上传需管理员提供上传密钥和IP白名单。源码项目AppID字段存在但属于
占位、非真实格式，无独立私有配置。未输出其值、未寻找密钥。
PATH未发现可核实开发者工具/相关CLI；项目与工作区Node resolver未找到
miniprogram-ci及小游戏API typings。仅在这些限定位置核查，不宣称机器
任意目录绝对没有工具。

因此**未执行正式微信开发者工具编译、CI编译、预览生成、二维码、
上传、提审或发布**，当前无法核实真实编译包字节及真机入口执行。
正式验证需已授权SDK/合法项目配置、正式编译后读取实际包大小，
并在真实Android/iPhone测试8组加载、画质/音效、断网重试、
生命周期及旧存档；不能用Node语法或mock代替。

## 可复核

package-audit.py 默认内存构建固定Stage4五源、读原树所有文件元数据，
检查目录、图集与真实规则枚举。--verify-additions package-additions.json
重算并核对新增文件和原树。可选 --inventory 只产生本目录新JSON；
不生成发布包。最终模式显式提供 --checkout、--game、--release、
--screen-sha --rules-sha --entry-sha --host-sha --native-sha 五确切SHA，
调用本项目 assemble-release.py build_sources（源码生成器，**不是微信SDK**），
检查新native宿主仍保持36路径/8分包、最终manifest两条入口元数据。
最终锁到达再运行。
