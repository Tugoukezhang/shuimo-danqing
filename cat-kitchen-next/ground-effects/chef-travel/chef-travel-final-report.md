# Stage7 A1+A2 最终实际迁灶伤态/朝向窄复验

协调人锁定远端 `d1f15f99af820ed19853431bb246c32b18e7b860`，从 `restore-git-ground-d1f15f9/assemble-ground-effects.py` + 固定Stage6/4/3 recovery + 原R50内存合成。以下五项实际锁完全匹配：
- screen `4c11269643c2c7ba2cf5cefc762f72925160bed9f7f5a9c681f8c265cc5e2173`
- rules `7537a8f6e987cffa7710d91b419e00c2a67ee67d83ffef019a06b5672eff7de9`
- entry `167d0184ae4f6a294ee1b3a1ed7c3de0b789c425e65bf2f07766f5006907d519`
- host `4fce83a029913d0f824338d9fc5f769b606e49121b5670a50560d56d1aea41b2`
- native `ed54f25576af07ec35a46275db41c72c14101bba7efe4b987411aaa5c14e7fa9`

仅抽真实 **320×568 map9（错层支廊）房1→0**，与独立A2同实际native路线。重新空档，实际地图选择、追香激活4.1秒后选空房、真实入座损4食材2耐久、真实撤离扣12、实际公共门停留、zoom/返全览、点真实备用房、追伤12、t5正常入座、主厨51。22 trusted native触控，实际路径无 pageerror，未注入任何规则状态或损伤。20ms诊断RAF步进使对应实际轨迹可比较，非真机性能。

225/225 所有对应迁灶帧，原独立A2与最终组合的 stateSHA/raw保存SHA、`R.retreatPosition` world/root screen、真实trace、HP/追伤/侦察猫、targets、门叶绘制参数顺序hash、`chefMotion` 全参数完全一致；所有seat/withdrawal/hold/arrival原始保存SHA与native坐标顺序完全一致。真实100左横、8纵、117hold，所有face/moving正确；86有实际先前横向证据的纵/停保持本厨朝向、93默认hold走路sheet实际首cell，39未知初始段不猜方向。没有以改逻辑脚点产生镜像效果。

**A1静态实际镜像缺口封闭（此代表路径）**：独立A2的47个实际迁灶受伤 pose2 帧已正确传face=-1，但基准静态fallback未镜像（Canvas矩阵a为+）。最终组合47/47实际同一 `actors` sheet pose2裁切 `[440,0,220,220]` 变为负矩阵a，source、size、实际draw顺序不变。A1真实alpha支撑锚为219/220（A1 module已有数值支持，非本测试新像素测量）；47帧由实际绘图矩形推算 `rect.y+rect.h*219/220` 与真实foot最大误差 **0.00001670** 逻辑px，水平矩形中心相对真实foot.x最大误差 **0.00000953** 逻辑px。例：原独立 pose2 y256.473681，最终y253.717713，规则foot295.631579,size42.105263，源图不变，实测矩阵符号+1→−1。这是A1预期画图支撑对齐，不是原路由/身体规则根改动。47伤帧画图矩形变化、其余178画图矩形未变（1e−6阈）。这里迁灶追伤按真实行进朝向，不冒称已验证战斗攻击来源方向；A3另验。

本窄复验只证明此真实左/纵/停/伤代表组合，不重跑另五地图。先前独立6路径1379配对详见 `chef-travel-report.md`。无真机/微信编译、目视艺术、真正独立前后手绘动作、真实像素图或性能通过宣称。未写生产/原件/完整H5/媒体或远端。

- `chef-travel-final.py` SHA `350dabec459a9f1ec32c8980770319b297e3edb474e13de0e519fb5272203548`
- `chef-travel-final.jsonl` SHA `dbc16011ebdb3e68cc0767fa86bebf9385632f74131a6d5fbb9dd9a574fc9101`
- 独立报告 `chef-travel-report.md` SHA `f5c457a8a48610334abfc187eec3c1eeb6ae01a6fa7d5533b19720dee52ebed3`
