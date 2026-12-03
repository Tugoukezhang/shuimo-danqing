# 组合门叶定向复验（原独立REPORT不改）

本次仅两实际代表流程，不重复矩阵。父任务分别提供两个精确组合；直接通过 assemble-combat.py build(base,checkout,combat) 在内存验证完整screen/rules/entry。原R50资源与输入只读；无截图、图像读回、组装HTML写盘、生产源码改动、规则/钱包/位置注入、上传或性能测量。真实DPR2 Chromium 390×844。独立原报告仍在此目录，以下明确哪些是同状态配对、哪些不是。

## A. pre-night六模块迁灶、追香、屏外

精确screen c048c8a6a5b842a030b5284f6408774a1d202c2d9d81fbaeb525799e2bee186b；rules a93153ecd1dfaeeec048f2a91d7c8b82a37f535b30387216c59dfeacb74f3ff5；entry bdece512a817c1ed411d1c787ffa60410d99f15b21b37aa37b2c699132e045a0。含impact对wall实际shake/paintedDoor修改，因此观察记录真实逻辑door与实际绘制paintedDoor两值、真实原叶descriptor及source。

实际原入口追香巡灶/新手→room3入座→合法撤离确认→真实放大4次→回全览→真实备用room2入座。1/1 PASS、16 native taps与独立V2 offscreen代表触点精确相等、0 JS。实际扣12，HP及规则座位有效。真实5内侧阈帧（离3进2）的相关原叶均paintedDoor=door=90，cell0原source [0,0,192,192]，单次且在迁厨真实绘制之后，descriptor误差≤0.000019959逻辑px；实际外侧2及未到阈2为正常原背景单叶。与独立V2 offscreen配对5/5真实目标矩形、对应原门descriptor精确相等；独立RAF采样点/离进各帧数量有差别，不谎称相同trace根。追香猫实际catMotion41在每阈帧真实绘制、较远保持旧排序；本代表未恰采到同阈≤24的近外侧优先序（独立V2双宽实测已证明），不冒称本次触发了该分支。

真实屏外：root投影(522.253805,809.793959)超clip[0,54,360,697.076923]，不存在“我 · ”标签；回全览原root(315.789474,564.117409)恢复“我 · 65”。未强制camera。全路线自然进备用灶。

## B. 最终含night-action组合 390闭门穿越

精确screen864898d9a67344ad5076b1e00cccc057f96ee8ab43857efb9d82c8ac572d68d7；rules仍a93153ecd1dfaeeec048f2a91d7c8b82a37f535b30387216c59dfeacb74f3ff5；entrye96770c19638a7d6ee7db4ce0133747be3a6ef41747c672c18b5e53a3c3441a0。实际标题→掘地猫新手→选房0→真实门口施掘地→跨门→餐台→返回出口。1/1 PASS、10native taps坐标与独立V2同一390路径精确相等。16/16完整实际night状态（含time、root、foot、door、at/next/goal、食物/体力）、控制表、原wall descriptor完全相同。

实际闭门74、真实隧道通，进阈5/退阈5，唯一单原cell0在猫body后；最大当前实际绘制rect误差≤0.000018494逻辑px，外侧gate和远处仍原单叶背景。普通门拍真实姿态0，合法掘地技能pose2对应founders [352,176,176,176]，退门实际pose1（既有静图1/0交替），不把新绘制状态选择冒称原创连续手绘。实际回出口仍live HP7/食物0（提前返回，非胜利），无JS错误。未测试其它图/猫/终局或重新跑迁灶于最终夜访组，原独立V2用例与此两代表互补。

## 验证文件

migration-combined-six.py --candidate --offscreen --width 390 --log migration-six-390.jsonl 与 night-combined-final.py --candidate --width 390 --case tunnel --log night-final-390.jsonl；从workspace根实际调用完整路径。两脚本写新数字文本log，既有log不覆盖。COMBINED-SHA256SUMS逐项验证；本报告不替代真实设备、微信编译、手绘或目视验收。
