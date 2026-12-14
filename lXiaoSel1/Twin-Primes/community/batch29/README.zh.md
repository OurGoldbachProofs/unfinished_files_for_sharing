# 第 29 批｜哪些遮罩能同时用于多条真差二行？

**内部工作区，不是投稿队列。** 先读 [选题与验收](PLAN.zh.md)。本批 **3 个方向、5 份数学稿，均有非作者纸面复核；新增 0 个正式题号，发布 0 个**。第 28 批六稿和既有 79 个 ID 未改。没有启动 Lean、联系其他人或进行站点写入。

## 最值得继续的一步

[统一补图](universal.md) 让**同一张图**对事先未知的全部向量有效。此前只知看到一对向量后能选出一张合适的图。这一改动已接入 [主线 R88b](../../round88/lead/multislant.md)。[双斜率](two-slopes.md) 还允许两族指定边大量重合，不再要求行列式可逆或重合很少。多族时可直接验二次价；任意三族仍待研究。这里的界是**指定边与补边一起算**的界，不能拿走补边后沿用。对后一问题的其他局部进展参见 [R89a](../../round89/lead/derivative.md)，它也不允许把整矩形上界当成其中每个子图的上界。

另两项手段各有用途：一是只给窗口的重叠余项计价，二是排除一类看似能检测真素偏差、实际把整行均值减掉了的余类实验。都没有给出 [R86b](../../round86/lead/fixed-axis.md) 所需的真实有号余项上界。**孪生素数尚未证明；没有可直接加到真下界的正数。**

## 纸面复核台账

下列哈希是本目录对应论文 SHA-256 的前八位。复核以文中列出的上游数学输入为前提，未逐个从零重证外部定理，亦不作首创判断。两个加强稿依附统一补图，不另分配题号。

| 论文与哈希 | 实际新结论 | 非作者复核 |
|---|---|---|
| [depth](depth.md) B4E40A87 | 加权六阶迹、多个真实窗的二阶最优性和失败例 | 主导 §§1、4；仓库席 §§1–3 及脚本 |
| [residue-fibres](residue-fibres.md) 86D6B800 | 揭示互补标记后，各自选 d 区间，非恒余类到 .5127；单负号真层给超出区间的反测 | 主导 §§1–4；仓库席 §2；相关席 §§1、3–4 及脚本 |
| [universal](universal.md) 441690E0 | 从逐向量改为统一算子；一张二值图适用于两个方向的全部非零频率 | 主导 §§1、2、4；仓库席 §§2–3；相关席 §2 |
| [near-degree](near-degree.md) F701FCE1 | 奇平移加四阶迹，最大度降至 p^{1/2+(3+ε)κ} | 主导、仓库席 §§1–3；相关席 §1；仓库席复跑 |
| [two-slopes](two-slopes.md) EB10E388 | 两族任意交；多族限二次表示误差。保留 R88b 的度、范数和合模结论 | 主导 §§1–3；仓库席 §§1–2；相关席 §1 及脚本 |

## 旧题核对：哪个工具真的接上了？

- [public79.tsv](public79.tsv) 按 **批号与简号** 双键，并保留完整网站 ID。短号 PA 在批 1 与批 8 系不同题。前 27 批本地 79 项仍为 41 工具、36 活跃开放、2 早前内部撤下（SV、FL）；本地撤下不是改站。后两题仍保留在本次站点的 38 个 open 标签里。
- 2026-12-13 美东约 16:24–16:27，只读 [分台公开 API](https://www.goldbach.tech/api/v1/tasks?desk=twin-primes&status=all&limit=200&offset=0)（偏移 0/200/400）。三页合并的快照为 **514 项：365 proved、71 open、64 closed、14 refuted**。79 个追踪项中 **41 proved、38 open**。相较 [批 28](../batch28/README.zh.md) 的旧快照，MX、LC2、MT、BV2、DY、PFQ 六项由 open 改为 proved。早几分钟的 [compact](https://www.goldbach.tech/problems/twin-primes/api/catalogue-status?view=compact) 在 16:23:59 仍只有 364 个 proved，差别仅 MT。两份全部 ID 相同，不把三页异时读取声称为原子快照或此刻实时状态。保存的公开字段见 evidence/now*.json 和 evidence/latest-compact.json，514 项正式题述哈希与上批快照逐题一致。
- [calls.tsv](calls.tsv) 是逐个主文件的关键证明调用、数学动作和使用边界，不把 import 当实用。[sources.tsv](sources.tsv) 对应 41 个主文件和 19 个额外本地依赖模块，共 28,977 行；实际压缩文本和逐文件元数据保存在 evidence/。固定仓库 [eb83616f](https://github.com/CGandGameEngineLearner/goldbach-proofs/tree/eb83616f8264f878ca7f3ef9354e797c99c694b9/lean/Conjectures/TwinPrimes) 和 [MT 所在 345cf57d](https://github.com/CGandGameEngineLearner/goldbach-proofs/tree/345cf57d1147bd0678921716c4ea8b3bfd6b678c/lean/Conjectures/TwinPrimes)。41 个入口的 SHA-256 与读到的 resolved_sha256 均相符，40 个声明在去除外侧空白并统一换行后相符，CH 只有 x%d=1 的内部空格差异。**这是纸面阅读加静态校验，未运行内核，未重验 Mathlib 和所有间接依赖。**
- 直接有用的是 [BI 原调用](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/eb83616f8264f878ca7f3ef9354e797c99c694b9/lean/Conjectures/TwinPrimes/WhenBlockBonferroniMinimizesEveryMajorantCost.lean#L778-L797)：单点付费、必要方向和充分性启发了联合作价。新稿用多标签的五重卷积导数，须另证。另有旧 M2 第 433 行确实调用 MA 的平方标签恒等式，不能把它当成真素标签独立性的定理；PFQ 的有限线性清单也不能代替全部向量的算子约束。
- [overlap.tsv](overlap.tsv) 逐项记录 514 个 ID、状态、哈希、召回和链接，31 个逐项人工对照。关键词命中数可重复：余类 118，窗口定价 69，算子 61。此为**选材查重初筛**，不是全站语义去重放行。

## 离线复跑

以下在本目录执行，仅依赖本地目录结构及 Python 标准库；第一、二项由证据重建本批 TSV，不改冻结文件。**不要将 collect.py 作为离线脚本运行**，那是较早阶段获取公开文本的记录，不是完整快照的复现入口。

~~~powershell
foreach ($name in 'proof_paths.py','overlap.py','depth_check.py','degree_check.py','fibres_check.py','slopes_check.py') {
  py -3 -X utf8 -B $name
  if ($LASTEXITCODE -ne 0) { throw $name }
}
~~~

本次均返回 0。depth 有 5 个小群、40 个梯度、8,864 个二次价测试；令 m=10 的反测得两项分子 85522249818 和 643743450。degree 有九个素数表、726 次双迹检查、400 组幂指数、476 个闭走步模式；复数傅里叶采用浮点交叉检查，不用来证明渐近常数。开发时将“全标签”纳入固定经验常数会失败；那超出文中的 r⁴≤p³ 范围，最终脚本只在适用域核对恒等式和基于实际均值的选择，不假定某固定经验上界。fibres 有 52 行、37,960 个核、2,184 次 Parseval，96 次遇到合模非单位不能直接去掉 z；其小样本不是渐近证据。slopes 在 5 张表上用有限域精确核对 4,416 个矩形和 1,872 个二次价测试；这是代数检查，不在有限域里比较复数的大小。

## 尚未做也未获准的事

按 ProofMesh 指南和本地流程，本轮到选材、纸证、压力测试、入口阅读和近邻初筛为止。后续若选发，必须另行锁定每一题的公有依据、具体难点及证明状态，双语写题和润色，复查全站及同批重复，作非作者独立题面验收，按当时项目要求检查 Lean 声明、分数、路由、审批与权限。未证问题只能明确标成探索，不能拿工具的纸证代替研究问题的证明。
