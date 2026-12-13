# 红二与蓝组的独立接口及依赖复核

**接口通过。** 若蓝组与红二两条声明各自成立，则直接推出每个充分大偶数的 \(1+1\)。现有公开组装定理没有给出数值起点。此次只读本机公开快照和已收录的主仓记录，不判断在途答案，不重查 CI，不编译或重放证明。与主稿的量词判断一致。

## 1　逐字匹配及逐点推理

本机较新的完整主仓快照是 8d11e31，Git 提交为 `8d11e31de3b785b146854c2d5013bc02fec9c500`，提交时间 2026-12-10 23:37 UTC。独立从该树读两条原声明，按 UTF-8、LF 对比。

| 对象 | 核对结果 |
|---|---|
| [蓝组源码末段](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/8d11e31de3b785b146854c2d5013bc02fec9c500/lean/Conjectures/Goldbach/LiouvilleReflectedMoments.lean#L35331-L35349) | 题面 SHA-256 为 `232bce19342c4dca55542622139743c81b02227d3b78693bb47fad12b404c86b`，全文包含该声明。全源 Git blob 为 `9fc75f42ea5c0fba3eaa575b2cbd431451a3572e`，与主仓回读所报 blob 相同。 |
| 红二公开题面 | SHA-256 为 `508018ec26fff19b8080831d9f83a0fd9076ea6aff81e1743e7f07fc9a2bc3d3`，与该树任务 JSON 的 statement 相同。题面中没有在途证明。 |
| [组装声明及完整证明](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/8d11e31de3b785b146854c2d5013bc02fec9c500/lean/Conjectures/Goldbach/Red2BlueReduction.lean#L1-L31) | 全源 Git blob 为 `c28f49113d784c7f9a6da1a09752c8536d4a7f76`，与主仓回读相同。只导入 Mathlib，第 16 至 19 行取两个前提，证明结束于第 31 行。 |

独立从蓝组任务 JSON 按首个最终量词切分，将公共定义与蓝、红两个结论顺次放入括号，按箭头拼接后在组装源码整段精确命中。此处 \(B(N)\) 是单位外权下两个 Bool 通道都通过。测试的是 \(p<N\) 真素数，截点 \(l<p\le u\le N\)，\(0<q,d\le\log(N+2)\)，任意 \(r<q,\ p\bmod q=r,\ d^2\mid N-p\)。商为正整数 \(a=(N-p)/d^2\)，权为 \(\mu(a)t^{\Omega(a)}\) 或 \((-t)^{\Omega(a)}\)，\(0\le t\le1\)。两边的预算同为 \(\#\{p<N\}/\log\log(N+16)\)，没有互素、平方自由或与 \(N\) 互素的额外筛选。

记 \(G(N)\) 为存在素数 \(p<N\) 使 \(N-p\) 也为素数。对 \(N\ge4\) 的偶数，红二为 \(\neg G(N)\Rightarrow\neg B(N)\)。经典逻辑下即 \(B(N)\Rightarrow G(N)\)。蓝组给某个 \(N_B\) 以上每个偶数的 \(B(N)\)。所以取 \(\max(4,N_B)\) 即可，每个目标都在**同一个 \(N\)** 上完成推理，两素数允许相同。这里没有几乎处处到逐点的缺口。反过来，若已经有每个偶数的 \(G(N)\)，红二也会平凡成立。故检查红二证明来源尤其重要。

## 2　有限段与一个真实反验

\(N=10\) 已能排除将蓝组直接改成所有偶数的做法。取 \(q=d=1,\ r=l=0,\ u=10,\ t=1,\ b=\mathrm{false}\)。对应补数为 \(8,7,5,3\)，带重数因子个数为 \(3,1,1,1\)，总和 \(-4\)。因 \(\log\log26>1\)，其绝对值严格超过预算 \(4/\log\log26\)。此点 \(10=3+7\)，红二与这个失败完全相容，任何有效 \(N_B\) 都必须大于 10。

若已有从 4 至偶数 \(F\) 的完整验证，接上这条推论的一项充分条件是证明可取 \(N_B\le F+2\)，或另证覆盖所有中间偶数。存在一个有限起点不能保证它落在任何预定上限以内。还须检查验证本身的起点。例如本机[FinitePostBoundaryThrough786432](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/8d11e31de3b785b146854c2d5013bc02fec9c500/lean/Conjectures/Goldbach/FinitePostBoundaryThrough786432.lean#L154-L155)只给 \(4\cdot10^{18}+524290\le n<4\cdot10^{18}+786434\) 中的偶数。该声明单独不能充当从 4 连续覆盖的证明。本审没有判定现有全部有限计算的最高纪录。

## 3　隐藏输入与循环依赖的证据边界

蓝组最终类型没有外置 GRH 前提。实际证明明确使用了主仓的 GRH 路线。蓝稿第 23 行导入 `New.Main`，第 25561–25563 行使用 `New.zeros_on_line New.grh`，第 28191 行还向孪生素数的 Möbius 矩引理提供 `New.zeta_zeros_on_line New.grh`。按该树 lakefile 的 GRH 库映射，真正路径为 `lean/Migrated/lsernau/grh-lean/grh_show_term/src/`。其中 New/Main.lean 的零点引理确实带前提。该前提由 New/Reduction/OneSidedBound.lean 第 239 行的 `theorem grh : DirichletLNonvanishingRightOfHalf := by` 提供。Statements.lean 定义覆盖任意非零模数与全部 Dirichlet 特征。这里不能错取同名的 ResearchSupport 目录或 compact 版本。未独立复证或重编此 GRH 依赖链。

对 8d11e31 的蓝组源码递归追踪非 Mathlib 的普通导入，按上述路径解析，结果如下。

- 含蓝组自身共 811 个模块，Conjectures 9 个、Lib 495 个、New 306 个、Statements 1 个。未遇未解析的非标准模块或导入环。外部导入头只遇到 Mathlib。9 个社区模块为蓝组、Erdos.P12、Erdos.P971、TwinPrimes.UnconditionalShort、TwinPrimes.MoebiusMoments、Goldbach.BinaryShiftShortMixedEnergy、Goldbach.MoebiusShiftedPrimesLargeShift、Goldbach.GrhProgressionError、Goldbach.FareyHyperbolaRectangles。
- 对照另一完整主仓树 `66a1873259ef2d3d3484ba4d5c8053dcadfe99bf`，811 个源码 Git blob 一致。两份保留 CRLF 或混合换行的文件另按 git show 原字节核对。两树均锁 Lean v4.36.0 与 Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`。闭包中各文件统一 LF 后取 SHA-256，按模块名排序，每行写模块名、一个空格、小写摘要和 LF，再对整串取 SHA-256 得 `69467a53e3b3d4970f3aa2e6dbe97d7b7c2a069b8b2e6ce50ba2ecaeab99db3f`。本轮主仓回读只比对了蓝、桥两文件，未据此推定当前全部依赖文件未变。
- 静态导入图未见蓝组回引红二、组装声明或整体 Goldbach 结论模块。去注释的文本筛查未见显式 axiom、sorry、admit、sorryAx、native_decide、ofReduceBool 等记号。此项只属源码筛查，未执行内核依赖追踪或 `#print axioms`。
- 红二公开任务元数据列出的 RoughFifthBridge 只导入 Mathlib。任务的建议依赖不决定在途答案实际采用的依赖。若一份答案只是拿尚待红二的组装结论反证红二，当然不能闭合。单独导入蓝组或以一个独立证明的 Goldbach 结论推红二，都不能仅凭名称判成循环。需在最终公开证明与确切版本上检查所用声明、定理依赖、公理及是否把目标作为未消去的前提。

**结论边界。** 现有证据能确认同型接入，未发现已公开蓝、桥方向的循环。没有关于在途红二证明无循环、已被接受或已完成全部无条件验证的裁决。
