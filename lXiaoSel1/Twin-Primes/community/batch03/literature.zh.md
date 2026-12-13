# 第三批题录和范围

三条有限工具题来源为[本地完整证明](finite-interfaces.md)，不是把外部论文结论作 Mathlib 已有引理。两道开放上界的前件来源为[本地纸面推导](arithmetic-targets.md)，未假定上界已证。读过原始 PDF、HTML 与本地项目报告，未用搜索摘要代替定理。

## 已核验

- Alexandru Pascadi, [On the exponents of distribution of primes and smooth numbers, arXiv:2505.00653v2](https://arxiv.org/pdf/2505.00653v2#page=20)，PDF pp.20–21，Definition 4.3 / Proposition 4.4、(4.15)，以及 [p.24, (5.3), Proposition 5.2](https://arxiv.org/pdf/2505.00653v2#page=24)。真实卷积变量中一组须粗且满足 Siegel–Walfisz，模数分三组分别有界、与固定位移互素。不能直接代入任意长除数权，亦不要求三组模数彼此互素。M5 用的是先分配，再分离有序与截断条件。M6 的两组可共用素数，按商计整除时必须保留平方。R20 的折叠改动只在有严格分配余量的单元有效。
- [M4](M4-two-composites.md) §§1–5、[M5](M5-switching.md) §§1–5、[M6](M6-exact-low-factors.md) §§1–5 均有非作者纸审。M4 有一份有限特例被旧题覆盖，故不列为新题。M5 的有限区间是对同一并集上保持常数的测试，不能等同 [R17 所有小选择矩](../../round17/correlation/finite-cycles.md)。
- [CI 正权](../../round20/sieve/CI-folded.md) §§1–5 和 [CI 消参](../../round20/sieve/CI-observable.md) §§1–3，见测试记录。相邻粗数块自身的下界来自带符号主权、超额标记校正和小模数误差。将无界估计拆成无标与有标两块后，哪一块用上极限、哪一块用下极限见[分工](arithmetic-targets.md)。

## 二次核验

- [R5](../../round05/repository/prime-support-transfer.md) §§2–3 的粗轴、[R11](../../round11/sieve/fixed-double-rough.md) §2 的小筛上下、[R13](../../round13/sieve/rosser-sign.md) §5 的首次失败正递推、[R19](../../round19/lead/balanced-axis.md) §§2–5 的双长变量：对应 M5、M6 与 CI 中辅助量转移。M4 使用了[另一篇预印本的局部估计](https://arxiv.org/html/2611.34917v1#S4)，最终 Y0/Y1 归约不使用该双长模数输入。
- [R15](../../round15/lead/three-mark-cap.md)、[R16](../../round16/lead/folded-upper.md)：交错筛的核算按旧级再新级逐步改写，不把两次节省在同一旧级上重复相加。[R20 进一步修正](../../round20/correlation/fourth.md) 的检验结果另列，不是 Y0/Y1 题面的前提。未从不同上界之间的数值差推断新的孪生素数下界。
- 本机题库缓存里有 L-goldbach-fixed-even-rosser-first-failure-subset-monotonicity 的 proved 条目；把其中各素数密度都取成 1 就恢复 M4 的有限候选。这里的 proved 只复述快照状态，不代表本轮做了 Lean 重验。

## 待核 / 未核

- 上述文献采用指定预印本版本。期刊版是否有替代编号、站点正式 public source、不同工作区的语义相撞、最新权限、分台路线与锁定工具链的 Lean 检验均待核。未开展全球首发审计。
- Y0 和 Y1 尚未获得所求解析估计；局部已付的 M6 见证块及独立乘积诊断都不能充当估计。三条有限工具绝不能替代这些探索项。
