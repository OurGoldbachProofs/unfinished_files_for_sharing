# 题录与范围｜第二批

四个有限命题的来源为本地 [有限证明稿](finite-interfaces.md)，不是将另一篇论文中的定理改了数字。下面核的是**应用**的输入和已有内部路线，不主张独创性。公开原文来源为 arXiv 与作者所在大学页面；没有使用第三方摘要作为定理原文。

## 已核验

1. James Maynard, [Primes in arithmetic progressions to large moduli I](https://arxiv.org/pdf/2006.06572v2#page=3)，arXiv 2006.06572v2，2021-04-05，p.3, Theorem 1.1, (1.3)–(1.5)。对固定非零剩余类，三个约束是 Q₁Q₂²、Q₁¹²Q₂⁷、Q₁²⁰Q₂¹⁹ 分别低于 x 的 1、4、10 次幂再减固定 100ε；两个因子的绝对偏差总和允许任意固定对数节省。M3 只在固定余量内用。移动截点在各固定 T 估计后对角化。另见同文 [p.2 (1.2)](https://arxiv.org/pdf/2006.06572v2#page=2)，普通 BV 的素数计数表述。
2. R. C. Vaughan, [The Bombieri–Vinogradov Theorem](https://personal.science.psu.edu/rcv4/Bombieri.pdf#page=1)，§1，p.1 (1)–(4)。加权素数、素数幂与普通素数计数的区分。M2 和 M3 在真正置换分母前都先按实际最小公倍数归并，应用剩余类 +2；没有外推普通 BV 到任意半幂以外的模数。
3. H2 的有限证明来自中国剩余定理、初等平方因子分解与调和级数尾界。M2 的有限证书来自正交展开和分组。C2 的有限证书只需 Lipschitz 不等式和凸性。M3 的有限命题用整除和显式幂指数比较，应用分布以前不需要上面两个外部输入。独立纸面核对见 审查记录。

## 二次确认

- [R10 行列式行与长截断](../../round10/literature/determinant-two-liouville.md) §3 用于比较 H2 粗尾；没有以固定仿射参数的相关估计处理运动行。
- [R9 补偿标记](../../round09/sieve/r9-compensated-marker.md) §§1–4 与 [原支持最优性](../../round09/sieve/r9-marker-optimality.md) §1。M2 留下双侧相同的确定主项；M3 把大标记除数支持扩到更大范围，旧类极值证书不排斥它。另核 [R1 产品盒上筛](../../round01/repository/two-shell.md)，固定 T 的半素数尾只使用上界 4c_T，未假设精确相关。
- [R3 分母与端点](../../round03/repository/factorial-moment.md) §§2–3、[R6 质量和正部上界](../../round06/red/cap-and-biparity.md) §§1–2 是 C2 应用层输入，非有限版前提。没有把分布于全部行的正部小量写成逐行成立。

## 待核及未核

正式站的最新题库语义、候选正式公开来源、来源固化版本、权限及 Lean 均待核。未知 CN 和 M3 的比值没有被任何已核文献证明，不能作已知输入。未做全球优先权调查，不作首发、已发表、无类似结果或形式化状态的宣称。
