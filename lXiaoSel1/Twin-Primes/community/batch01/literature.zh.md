# 本地文献与推导边界

**来源层级。** 题卡不是文献原句。A 的证明自足；原文仅是动机或说明将来应用需要的工具。B 的目标是团队提出的研究问题，**没有一条被下列论文证明**。编号在本文中是对接研究材料的位置，不能在拟投题面泄露本地资料。

## 已核验：题录与指定原式

- Z：[P. Turán, On the twin-prime problem, II](https://doi.org/10.4064/aa-13-1-61-89)，Acta Arith. 13(1) (1967), 61–89。OpenAlex、Crossref 按此 DOI 先后核对题名、年和页码一致。本地原扫描、印刷页 65 定理 I、88 页 §19 及附录的符号核对见 [导子研究](../../round13/correlation/turan-window.md) §§1–4。全模数层为固定正偶差；ZB 的导子带、阶筛选与截高是后来的切片，不来自原定理。采用共轭特征在 −2 的值，不是特征在 2 的值。低导子的后续工作 [R13c](../../round13/correlation/turan-low.md) 仍未覆盖 ZB 的真导子区间。
- H：[Hua Loo-keng, A direct attempt to goldbach problem](https://link.springer.com/article/10.1007/BF02107617)，Acta Math. Sin. New Ser. 5(1) (1989), 1–8。OpenAlex、Crossref、出版社目录核对一致；原扫描 pp.1–3 式 (1.1)–(1.14) 与 p.7 §6 见 [逐式核查](../../round13/sieve/hua-pan.md) §1。该论文主题为两数之和；本题不照搬其分数部分中的记号。
- H：潘承洞，[A New Attempt on Goldbach Conjecture](https://camath.fudan.edu.cn/cambcn/ch/reader/create_pdf.aspx?falg=1&file_no=03B414&quarter_id=4&year_id=1982)，Chinese Annals of Mathematics 3(4) (1982), 555–560，本地扫描 pp.555–556 式 (4)–(7)、pp.558–559 式 (14)–(17)。[逐式核查](../../round13/sieve/hua-pan.md) §§2,4。只借鉴保留双长有号项，不把反射改为差二后的式子归给原作者。没有添加未查实的 DOI。
- PA/MA/FA/RA/CA 的数学依据是 [本批自足证明](proofs.md) 与 [非作者纸审](review-red.md)。PA 另用 有理区间封证，不是从文献直接摘取的常数。HA 是对仿射行的有限数论估计，ZA 是对加权诱导组的有限反演；两者也不以论文可用性为前件。

## 二次确认：仅在说明潜在应用时使用

- HB：[OpenAI/math 指定版本的最终仿射声明](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/TwoPointCorrelations/FinalMain.lean#L10-L16)，依赖证明链及量词见 [R10](../../round10/lead/007-fixed-fibers.md)。源代码级核对，不是本批重新构建。先给衰减指数，再给固定斜率和常数项，隐含常数在它们之后；不足以控制同时增长的 B,Q。
- P：[A. Pascadi, On the exponents of distribution of primes and smooth numbers, v2](https://arxiv.org/abs/2505.00653v2)，2025-06-29 版，§4 Def. 4.3、Prop. 4.4 (4.15)。原分组范围及系数审核见 [R6](../../round06/sieve/r6-parity-axis.md)；没有声称对任意模权成立。PA 的确定性积分不涉及对素数的额外假设。PB 的另两个数值输入依赖 [R6 纸面结算](../../round06/lead/handoff.md)。
- M：[非最小标记](../../round09/sieve/r9-compensated-marker.md) §§1–5、[正标记](../../round08/lead/positive-marker.md) §3。以独立 Bernoulli 算主项后，真实移位仍须单独支付平均分布余项，不能把 MA 的模型条件化当作此余项。
- F：[Guth–Maynard, New large value estimates for Dirichlet polynomials](https://arxiv.org/abs/2405.20552)，Cor. 1.4 用在 [低频扣除](../../round07/lead/curved-window.md)，不是稠密频率的符号结论。[R8](../../round08/lead/averaged-window.md) 对固定间距作精确重构和稀疏区剔除。
- R、C：[行统计及限幅](../../round05/lead/adaptive-debit.md) §§1,4、[调整后的共同门槛](../../round06/lead/handoff.md) §§2–3。题卡有条件的数值后果同时使用 |E|/M₀ 与 (B+N(E))/H 两项外部估计；不从抽象方差或凸下界单独推出。

## 待核、未核

- **待核**：这些应用在不同版本、其他库中是否已经有等价题或更强结果。项目纸审不是全面数学文献的优先权调查，更不是对上述所有外部结论的再证明。
- **未核**：七个开放目标的真伪、项目 Lean 精确题面和工具链可用性、任何对外发布资格。以上没有通过臆测补齐。
