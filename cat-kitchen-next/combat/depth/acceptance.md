# 新独立模块：真实大厅脚点稳定深度排序

## 精确来源、隔离和交接

基线是GitHub四模块 checkpoint cc71c2eb 的保留恢复目录 kitchen-next-20261203/restore-git-4a2830f，用原恢复 tools/assemble-r50.py 的 build(R50-restored-clean, checkout, True, True) 在内存重组，经唯一script SHA提取，不保存完整嵌入素材HTML或完整composed源：

|阶段|screen SHA256|entry SHA256|
|---|---|---|
|四模块原基线|7615204232b7c79eeed451e47bed6df0b6851977dfbf7ec45853e200bb57f3c2|66382ee3bba48a282bcfbd5510b2786ae509651b95712c01e324e63b1c5690a3|
|仅新depth模块实际独立|e8d912d1812425a2517afcf8d419321d7fc1c41cb0b4a5dd8224591b83e0e5f9|f5583483f409af778745512991b053d8cbd562b23e824787a58760a3ebdcacf8|

两侧实际 rules SHA 1df141b57568b8bc01234e3b30d27dcba57f1091c869cf0100bc4cede1d44437 完全同。没有照搬此前未持久化历史RB12源码或补丁；本次从该四模块复现真实问题再新写独立源。原恢复目录、R50素材、路径规则、存档和备份不改。没有图片生成/截图/持久化/传输、私库或GitHub上传。父任务可自行提交这组常规纯源码并回读；此处仅本地文本交付。

- lobby-depth.js SHA 72c3495b281ce6906b483041001eed12e9623d719e3bc9e4669595f4a21612f3，新独立module。
- r50-depth-adapter.py SHA ee47b6fa82db19ce250c42637aea7ba537d8213902e29fe4e1b7de2cfe9ea792。入口 adapt_screen(base_screen,module_source) 校验上述合成四模块精确screen SHA+本模块SHA及唯一完整角色绘制块。返回 module_source+LF+changed_base；错版本及错模块拒绝。与父任务其它本轮独立module可在同一基线去每个precise prefix后做拒绝冲突的diff合并，最后按独立prefix再组合。不依赖其它本轮未验证源码。
- lobby-depth.test.js SHA af5ab0501312d25e43ee56bf491034c521c3090986b56eec6e386efaf2f0b57e，Node单测：真实Y排序、同Y稳定旧序、原数组不变、每callback一次、空队列、任一非法Y时保持原插入顺序的审慎fallback；已通过。内存组合script node --check、错base/module hash实际拒绝通过。

## 真实问题与局部算法

现四模块真正 mapSelect 先画全部助手，再画玩家，再画active追兵。纵屏下实际追香行走可以交叉；拥有更靠屏幕下方的脚点者应该更前，错序会让实际后方身体画在前方。先用原入口复现：map0/320 t1.961 mate1实际world foot (180,234.83)、player (180,232)，前者在更大的投影Y305.97894、后者302.99999，实际draw sequence9先/10后；两个源alpha≥32在实际变换后有250个共同逻辑像素中心样本，所以不是透明边框假重叠。map18/390 t5.006 player world (161,281)、scout (161,275)，玩家实际前景Y426.22269>后景419.90690，却先画seq10、后景seq11后，300共同alpha中心样本。这两个情况来自合法真实公共节点触摸、真实行进和等待追兵，非人工变更状态。

模块只画层次，不参与碰撞/时间：ordered(entries) 拷贝旧插入顺序，不改变输入，比较实际投影footY升序；相同footY由第一次插入位置稳定排序（helpers索引→player→scout，保持原相对位置）；paint每个已有paint闭包一次。adapter只替换mapSelect中已登记world点与真实route overlay之后的角色块。enqueue runner使用现有runnerPos+project、不用图像框顶部判断深度。helper的显示时间、衣装index、原size、原姿势age、grounded逻辑完整保留；scout的 scoutOrientation.lobby(s,f.chaser,activeLayout.nodes) 仍在每active绘制frame调用一次，用同样heading.moving和heading.face，不重写已经持久化的朝向模块。

该画面角色全部排序后，原来scout函数内badge取消，只把原trailBadge45调用移到队列后一次，仍是原闻香猫标签、颜色、close±偏移、宽和原守卫；玩家我牌/脚环照旧。Scout body的橙环仍由原body helper内部绘一次。原 trailBadge45 在clamp前明确拒绝脚点在scene外；这比body的±size扩边cull更严格，不可能仅因分离标签产生全body cull的伪标签。实际两宽也检查了这一点。未新增阴影、胶片、sprite、热区、地图层、移动、UI、强制相机或动作；不能用排序来声称角色身体不再真实重合。

## 真实入口试验方法（非截图、非性能）

actual-depth.py 从上述精确四模块build提取真实 rules/trail，在Node VM用它们实际 Rules.create、trailCalibrate standard、固定seed305419896及trailLobbyInit生成新合法foyer，默认玩家outfit0；后续仅正常用户入口的Chromium原生触摸/拖动与虚拟时间，无直接改规则或存档。两个手机尺寸320×568、390×844 DPR2，map0中央、map18环形。每组从继续选房→真全览→合法等待助手→实触公开节点1/13→聚焦、真实＋、真实拖动→真全览→选择真空房。map18额外在规则≥4秒真实追兵出现后，再zoom/pan实际将追兵拖出画面、回全览、真实点空房以入座。直接包裹当前Rules.trailLobbyStep/Aim读取真实world、goal和状态，无写操作。实际脚点来自更新后的真实at/next/progress，对照实际源画同帧Canvas drawImage切片的房投影，不用估计摄像头；记录同帧实际绘制seq、角色真实源cell、affine rect、mirror、画面中badge和对应实际ellipse stroke次数。

既有R50原PNG仅本地读取alpha≥32数值和bbox；用实际draw affine和镜像回采每个两个真实角色共同的逻辑像素中心，限制于真实stage。共同alpha样本是数值轮廓相交，不是导出的实际抗锯齿后像素，不是视觉眼验。重叠计数仅纳入真实脚投影Y差>1逻辑px，且有共同alpha；after仍检查真实重叠，不能通过移演员让数值假改善。同时采集顺序逆转、原规则落点、cull、镜像、状态和触点。所有日志仅纯数值/文本。

## 实际前后数据

|map/屏|每版采样数/真动作|真实反序共同alpha前→后|共同alpha重叠事件仍相同 / 最大真实共同采样中心|最终状态SHA一致|
|---|---:|---:|---:|---|
|0/320|64/8|4→0|16 / 321|86dd0612447db76c2440f5f83453fac1385ff1566b6427970edc7adf63ed7c6f|
|0/390|64/8|4→0|17 / 310|同上|
|18/320|110/13|3→0|8 / 298|430844ab7265e4c68cde2c1c82293753ec2630745ef0f4b41373da987938f701|
|18/390|110/13|3→0|8 / 300|同上|

8个精确入口真实页，696实际采样、84真触摸/拖动动作；14/14反序重叠事件降为0而非所有身体真实重叠清零。4/4完整最终状态SHA、全体Aim序列及native动作序列完全同；map0各房2真入座、无追罚，map18各房2真入座、真实追罚食材−8/HP−4，前后一致。全部共同真实runner世界位置、at/next/goal/progress、source crop、mirror相同。950个完全同实际相机的角色draw矩形前后最大偏差0（比较器容限1e−7）；339对真实共脚Y的actor原相对次序完全保留。实际房投影数值、route残差仅浮点；helper alpha底锚最大1.5173e−5逻辑px，前后一致。默认玩家原frame支撑小偏≈0.266逻辑px亦原样不动，未声称新增motion；两件助手的旧静态姿势仍旧静态素材。

真实追兵map18每宽每版38个active采样，实际左向水平边三个source mirror比较/宽均0错，root已恢复的scout facing没有被破坏。320基线/候选实际body+橙环35→34、badge各33；390 body+环各35、badge各31。所有body、环、badge逐实际foot与真实stage/±size扩边条件一一核对，无多画；分别实际触摸pan至body完全cull，之后全览恢复body/环/牌并回到合法真实入座。所有玩家牌/绿环也按实际foot一次，无重复。没有新增hit目标。

**保留中间采样负面，不冒称全部帧相机逐位一样**：在320两组共5个拖动中间sample，原生移动事件与Canvas采样到相邻move步，ox差12（48总拖动一步1/4）或36.25（145总拖动一步1/4）；同一规则logical time/world完全同，所有最终拖动端点、touch输入坐标、回fit、非拖动时刻相机投影完全相同。map18/320因此body完全cull次数3→4、扩边仍body但足点屏外2→1（38个active sample总数相同），实际逐帧守卫是对各自该帧真实camera测算，全部正确。另两组390所有camera sample严格相同。该差异逐条在compare-results保留；不当作相机改动或删失负例。不是人类帧时/性能证据；0 pageError。

## 复现与交付

- node kitchen-next-20261203/depth/lobby-depth.test.js
- PYTHONDONTWRITEBYTECODE=1 python kitchen-next-20261203/depth/actual-depth.py --out kitchen-next-20261203/depth/<new-before>.jsonl（当前精确原四模块）
- 同脚本加 --after、新日志名（明确禁止覆盖旧日志）实际读取独立adapter/module。可加 --map 0/18 或 --width 320/390 精简。原运行证据 before.jsonl/after.jsonl。
- PYTHONDONTWRITEBYTECODE=1 python kitchen-next-20261203/depth/compare.py 纯数据验证已存双宽结果（4/4全状态、同Y、同camera rectangles、独立前后alpha逆序等断言），结果 compare-results.json，同时含原source alpha bbox数字；没有图数据字段、未改原图。
- 此专项仅大厅2拓扑真触摸代表局和深度修复，不宣称第三拓扑、13衣装、夜访/战斗画面、正式微信编译或手机真机全部通过。没有新手绘原画、动画或全局玩法调整，不复用历史未持久化文件，不上传。SHA256.txt 核验所有源和证据。
