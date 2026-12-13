# Goldbach 逐路核对：第二阶段交接

只核 [CGandGameEngineLearner/goldbach-proofs@b7915e0f](https://github.com/CGandGameEngineLearner/goldbach-proofs/tree/b7915e0f7172b5a939700f953cc5a8b577d6841e) 的 Goldbach 任务卡。**1438/1438 是逐卡查源与逐路接口覆盖，不是 1438 份证明已人工验对。** 没有由这些入口得到真实孪生素数的无条件正下界。本阶段没有运行 Lean、外仓程序、发帖、改站或改变第一阶段证据。

## 一、使用这份清单

- 先看 83 组接口，每组含来源、样本、假设、能迁移什么、缺哪些点。54 个具名路线在仓内有 route.json；其余 648 份 route 为空，按原 track 含无标签组拆成 29 组，不充作新路线。带 R/ 的为前者，L/ 为后者。命名与分组据 路线清单。
- 第一阶段固定表 按统一台账顺序，第二阶段逐卡明细 按 research/gaps.json 的 gaps 数组顺序。**仅用 id 连接，不用行号。** #n 是后者从 1 数的序号，不是网站编号。entryOrTaskURL 指向具体声明或卡片行，sourceExcerpt 为自动保留的证明步骤节选，phase2FamilyInterface 是同组共读说明，不是对该行独立证明的断言。245 个参照点 是定位线索，含同一组算术复算中的 7 个分散参照，非额外覆盖。
- [一阶段说明](audit.zh.md) §2 核卡 #202–369 的 168 项同族公式，§3 给五对正反的精确 ID 与逻辑，§4 逐一核 #1258–60 的前提，§5 核实际移位、平方层的额外结论和 Chen 的口径。逐项 Desk 未经另证即 unchecked；对此表仅 #1252 有公开状态留证，不用来判定证明正确。
- [直接代入](transfers.zh.md)：#879 给固定 −2 奇模整数矩形的带符号误差，#852 付真素两轴的高导子段；低导子仍须单独处理。注意整轴和真素轴的适用级别不同。[线性测量与二次账检验](weights.zh.md)：在 R80 同一真粗支撑、同一差二样本中给出三种对照；它们的平方质量相同，但相对原指示多了恰好 2T，不能假装亦符合指示约束。属附加推论，非仓内卡的原结论。

|核对组号|位置|卡数|在源|仅题面|
|---|---|---:|---:|---:|
|1–29|旧 track|648|616|32|
|30–49|具名 1–20|314|270|44|
|50–61|具名 21–32|190|140|50|
|62–71|具名 33–42|210|171|39|
|72–83|具名 43–54|76|67|9|
|合计||1438|1264|174|

### 手工与机械核对不能相加

|第二阶段层次|一阶段人工入口|一阶段静态源码|一阶段仅卡|合计|
|---|---:|---:|---:|---:|
|source-excerpt：人读所选声明 / 核心量词或其结尾、证明调用节选，不代表从头至尾核源|33|165|0|198|
|manual-from-stage1：仍沿用首批人工读入口|13|0|0|13|
|integer-replay：第 21 组同族公式逐模复算，不表示有 Lean 源|2|161|5|168|
|task-excerpt：人读任务原文或关键片段，缺对应声明|0|0|40|40|
|family-only：保留逐卡静态或仅题面线索，仅同组作数学判断|0|890|129|1019|
|合计|48|1216|174|1438|

一阶段 full-manual 为 0；二阶段也不声称任何大文件通篇逐行重证。静态复扫处理 1264 文件共 2,093,836 行。signals.tsv 给原位置、命题表面线索和计数；关键词只供筛查，例如 finiteField 亦匹配 ZMod，不意味着模数必为素。qualified-mentions.tsv 对注释/字符串清理后的其他卡的精确全名检索，按来源、去向、段位合并为 655 条（686 次，导入 408、入口证明范围 83、其他 130、局部同名 34 条）；没有命中 174 个缺源名或三张矛盾 Ratios 名。sensitive-tokens.tsv 标记 59 份文件中的 88 条需关注的词面位置。**全名不命中不能推断没有间接调用**；覆盖不了打开命名空间、别名、缩写、同名、上游文件、编译产物、宏及传递依赖。

## 二、容易错接或多算的点

1. **固定 q 的另一张 Ratios 卡不能并判。** [#1254 L-goldbach-ratios-prescribed-classes](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b7915e0f7172b5a939700f953cc5a8b577d6841e/research/gaps.json#L27892) 是题面。∀q 在 ∃C **之前**，所以不能用 #1258–59 令 q→∞ 而 C 公用。更直接：q=2 无原始字符，唯一角色由 1 诱导，两种 Me 和 prim 的数量全零，题面采用 Lean 总函数的值，模型项与实际和都零。取 ω=1/4，任意 η₀>0、B=0、C=1 即过此 Ratios 前提。余类 a=b=1 时卡片已要求从后项 GRH 推充分大偶数有两个奇素相加。它非差二估价；不声称反驳此卡。
2. **宽弧四矩的反证可独立再算。** [#975 DenominatorCutoffFourthMomentFloor L233–236](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b7915e0f7172b5a939700f953cc5a8b577d6841e/lean/Conjectures/Goldbach/DenominatorCutoffFourthMomentFloor.lean#L233-L236)。取 D=⌊n^(1/3)⌋，H=256 D⌊log₂(n+2)⌋²。最终 32D≤√n、H≤√n；去掉 q≤D、宽 H/(qn) 的弧，使用同一素数 log 权后四矩 ≥ n³/(12582912 D²) ≥ n^(7/3)/12582912，取 η=1/6 已与 #580 上界不相容。这与 #675 在源反面一致，照搬到另一弧宽或 5/2 指数则不成立。
3. **Li–Liu S 的量词。** [#1053 LiLiuHypothesisSRefutation](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b7915e0f7172b5a939700f953cc5a8b577d6841e/lean/Conjectures/Goldbach/LiLiuHypothesisSRefutation.lean#L14662-L14731)。L13553–58 给按 N 局部 GRH 后在 1−width 右侧无零的定义；L14165、14291–95、14408–13 在全局输入 ∀N,GRH N 下否定满足最终 width≥1/(4log^j N) 的相应版本（固定 j）。L14559–76、14712–31 在入口取 j=1、h(N)=√(N σ(N)/(4 log⁴N))，任意下限以上存在某个偶 N 和实数 x∈(1−1/(4log N),1)，使一特征因子为零且积趋零。入口末行调用 GoldbachSpectral435.all_local_of_primitive LFunction_eq_zero_re_of_isPrimitive。此处只核接口与具体输入来源，未核上游零点证明；不能断言每个 N、不限宽度，亦不能据此断言 #1052 另一假说为假。
4. **B13 中的同名量。** [#1376](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b7915e0f7172b5a939700f953cc5a8b577d6841e/lean/Conjectures/Goldbach/B13ResidualDyadicMeanSquare.lean#L7-L181)、[#1378](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b7915e0f7172b5a939700f953cc5a8b577d6841e/lean/Conjectures/Goldbach/B13ResidualShortWindowConcentration.lean#L27035-L27209) 和仅题面 [#1377](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b7915e0f7172b5a939700f953cc5a8b577d6841e/research/gaps.json#L30829) 直到 mean 的定义，去空白和开头括号后同文。前二者合到 M(n,⌊√n⌋)=o(1)，其中 M 是能量 e(n+2j) 的窗均值。但 e(n)≤M(n,⌊√n⌋)+o(1) 没有对应源；只给两个均值即使对非负能量也不够，如 e(n)=1_{n=2^j}。#1369 的 residual 则是积分，不是这三张的 farCount+insideHigh+outsideLow+outsideHigh；#1375 给以 insideLow 起的另一等价式，#1374 含 reverseCorrection，不能同名短接。
5. **真移位和内部零点调用。** [#1347 MoebiusShiftedPrimesSubexpShift L10353–60](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b7915e0f7172b5a939700f953cc5a8b577d6841e/lean/Conjectures/Goldbach/MoebiusShiftedPrimesSubexpShift.lean#L10353-L10360) 的正偶移位可取 2。此处非仅见 import：L10359 调 mod8_main_theorem_subexp，L10190–95 取 Θ=1/2 且 jb:=GoldbachSubexp.grh_half，L8–13 调 New.zeros_on_line New.grh。入口无显式 GRH 前件，不表示本审查核过该对象；同时 o(π(x)) 的全体误差不直接满足带门 o(x/log²x)。
6. **#965 奇角色可原式代入。** [OddCharacterMixedMoment L5–52](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b7915e0f7172b5a939700f953cc5a8b577d6841e/lean/Conjectures/Goldbach/OddCharacterMixedMoment.lean#L5-L52)。取素 N>4X+10，在单位群上设 F(a)=C(a)、G(a)=C(a+2) 当 X<a≤2X，外部补 0。则 G(−a)=0 于 F 的支撑，所以未经归一的差二量恰为 (2/φ(N)) Σ_{χ 奇} conj(TF(χ)) TG(χ)，TW=Σ_a W(a)χ(a)。这是改写，不是下界；不能把混合项替为非负平方。

## 三、独立复算入口与留存

仅用自写的 Python 标准库。当前目录执行 py -3 -B source_check.py 核 1438 个 ID 与前表的命题、Desk 和审计标签，按精确 ID 而非行并接；核 [#1308](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b7915e0f7172b5a939700f953cc5a8b577d6841e/lean/Conjectures/Goldbach/FiniteResidueRough510510.lean#L19-L42) 的 255255 个偶余类全部命中互素条件；#1251 半对数截止的整数等价对 2≤n≤10⁴ 的 6082 个无平方数成立；#1353 的 Ω 截断以 n 自身作尺度的小检验包含 .161 门下 15 个 Ω=5 和 2 个 Ω=6，未推渐近；#965 取 N=257 用 Φ₂₅₆(T)=1+T¹²⁸ 整数多项式余数，三个算例值 4、−4、−67。另 py -3 -B weights_check.py 与 py -3 -B transfer_check.py 见相应附注。有限检验均不重放 Lean。

要重建二阶段，先复制本目录和上层固定台账、索引、第一阶段证据到工作副本，保持相对路径，然后在副本本目录执行 py -3 -B scan_phase2.py --gitdir <该提交只读 bare Git 目录>，再 py -3 -B summarize.py；脚本读取 batch01.txt 至 batch05.txt，重写派生表，不写外仓。SHA256：

- ../goldbach.tsv：01f6ab272c2ae5302e06827613d2d41669118c4a01a13da39768928faf9bc5d6
- phase2.tsv：995a70f8d0fe552d929db678fdb8cf9d3cf42056262d526364132ec1fb034d21
- interfaces.tsv：2ed1488e8da7daa07f92c62581e579e2fa65202278048b8c2f43ccb1bd7b2fb2
- anchors.tsv：cff2f6f69ae1c9c3946533f7a9fb3c3fbce9cfd05a8353f119f9ad9ccc78d5dc
