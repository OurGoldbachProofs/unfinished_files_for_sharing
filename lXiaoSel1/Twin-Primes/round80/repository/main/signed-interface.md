# 主站直链工具实际代入：有号 Chen 权与 R80 不是同一检验

**结论。** 在当前整数差 2、同一尖锐 dyad，可直接套用外部工具的有限不等式；在仅看带内不同素因子至多一枚的子样本上，有一个已知正总量、尚缺有号估计的门。它不证明双素正密度，不改变 R80 的双合数比例。这里引用的 R77 数值沿用项目纸笔分析的假设与误差层级，不是本仓 Lean 形式化的数字。

## 1. 查到的精确工具

- 主站 [CGandGameEngineLearner/goldbach-proofs 的 SieveParity 清单](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b7915e0f7172b5a939700f953cc5a8b577d6841e/research/problems.json) 的 17 项均指向同一个外部工具库或其材料。下述具体文件是顺同库进一步检出的，不是把主站某道题的完成状态当证据。
- 外库 [Visio-Vanitas/goldbach-sieve-parity-toolkit](https://github.com/Visio-Vanitas/goldbach-sieve-parity-toolkit/blob/45d84ca2e8d1cbf91c205cdf0f42d087002edae4/lean/SieveParity/ZeroZ0ChenWeightedLiouville.lean#L274-L301)，commit 45d84ca2e8d1cbf91c205cdf0f42d087002edae4，文件 lean/SieveParity/ZeroZ0ChenWeightedLiouville.lean，Git blob 54af1235f8dbe97a8cd136c44e3ca355ce0019f6，SHA-256 444c14cd5b1b875b66c7238566ef132521db8978cd418d9e89d1020d4f59fdd5。
- 全名 SieveParity.ZeroZ0ChenWeightedLiouville.zero_z0_chen_weighted_goldbach_sum（274–301）；295–297 行实际逐 n 调同命名空间 zero_z0_chen_weighted_pointwise_inequality（198–272）；36–55 行给出 Ω（按重数）、λ、非严格粗限、带内无重素集合、P₃* 和带内平方事件。仅导入 Mathlib 四项（1–4），该文件源码有证明体；没有把外引 GRH 或 Type II 当作此有限不等式的前提。此为查源和人工代入，未启动 Lean，未复核内核或生产裁决。
- 它允许任意有限 \(S\subset\{1,\ldots,z_1^3-1\}\)，自然数 \(2\le z_0\le z_1\)。记 \(Y(n)=1_{\{n>0,\ \forall p\mid n,\ p\ge z_0\}}\)，带内素集合 \(Q(n)=\{q\mid n:q\ \mathrm{prime},\ z_0\le q<z_1\}\)，令 \(k=|Q(n)|\)。只需 \(w^-(n)\le Y(n),\ w^+(n,q)\ge Y(\lfloor n/q\rfloor),\ w^+(n,q)\ge0\)（上权假设对所有自然数 q）。令 \(W=w^- -\frac12\sum_{q\in Q(n)}w^+(n,q)\)。则
\[
 \sum_{n\in S} W(n)(1-\lambda(n))
 \le 2\#\{n\in S:n\ {\rm prime},n\ge z_0\}
 +\#P_3^*(S)+\#\mathrm{SqBand}(S).
\]
没有 \(W\ge0\) 要求；没有签名和小或主项正的结论。

## 2. 固定 +2 代入，先不改权

取 \(a=.161,\ b=.46,\ z_0=\lfloor X^a\rfloor+1,\ z_1=\lfloor X^b\rfloor+1\)，
\(S=\{X<n\le2X:n+2\ {\rm prime}\}\)。带内恰是 \(X^a<q\le X^b\)；足够大 X 时 \(2X<z_1^3\) 且 \(2X<z_0 z_1^2\)，因为 \(3b=1.38,\ a+2b=1.081\)。唯一带内素只出现一次的粗三素数至少为 \(z_0 z_1^2\)，故 \(P_3^*\) 为空。带内平方事件至多
\(\sum_{q>X^a}\lfloor2X/q^2\rfloor=O(X^{1-a})=o(H)\)，其中 \(H=\mathfrak S_2 X/\log^2 X\)，\(\mathfrak S_2=2\prod_{\ell>2}(1-1/(\ell-1)^2)\)。因此
\[
 2B\ \ge\ H^{-1}\sum_{n\in S}(W(n)-W(n)\lambda(n))-o(1),
 \qquad B=H^{-1}\sum_{X<n\le2X}P(n)P(n+2).
\]
直接取 \(w^-=Y,\ w^+(n,q)=Y(\lfloor n/q\rfloor)\)，满足所有上、下权条件；即使 q=0，Lean 的自然数取整除法结果为零，Y(0)=0。对每个带内整除的 q，\(Y(n/q)=Y(n)\)，故 \(W=Y(1-k/2)\)。它确实可负，例如三枚不同带内素。全样本 W 的正总量不由上式保证；本报告未证它的正下界。具体地，忽略平方后，粗三素数至少有两枚带内素、粗五素数均在带内（\(4a+b>1\)），粗数至多六素；所以原左边是 \(2HB\) 减去全部三素均在带内的计数、再减三倍粗五素计数，加 \(o(H)\)。不能省略这两笔扣款，亦不能用截断权的下界去替换原权。

## 3. 真正能保证正总量的版本

利用引理对 S 的自由度，只把上式再用在 \(S'=S\cap\{k\le1\}\) 上；这等于在原 S 上另定义 \(W_+=Y(1-k/2)_+\)，不是原权的重新命名。没有用素数对结果来选 S′：只检查 n 的小素因子。主项仍为 \(2HB\)，因为双素一定保留。除带内平方外，正权只能落在素数（权 1）或两个素因子的数（一枚在带内则权 \(1/2\)，均不在则权 1）。事实上 \(k=0\) 的粗三素数至少 \(z_1^3\)，\(k=1\) 则前节给出的 \(z_0 z_1^2\) 下界也适用于 \(\Omega\ge3\)。于是对**同一方向、全 dyad**
\[
 A_X:=H^{-1}\sum_S W_+,\quad D_X:=H^{-1}\sum_S W_+\lambda,
 \qquad D_X=A_X-2B+o(1).
\]
这一步等号是另外作出的形状分类，不是原 Lean 不等式的等号。

[项目 R77 §1](../../../round77/lead/fifth.md) 的三个单向真计数界给 \(P^- > X^{.2}\) 且 \(\Omega\le2\) 的真样本（下称 \(P_2\)，包含素数）：
\[
 \liminf H^{-1}\#\{n\in S:P^-(n)>X^{.2},\ \Omega(n)\le2\}
 > 2.3697276-1.317082-.049195=1.0034506.
\]
这里三素、四素的上界以另一端为真素的非负子集使用，五素端薄层是 \(o(H)\)。只取 n+2 素这一方向，不把两个方向计数相加。上述每个 \(P_2\) 至少付半价，因为两枚带内素的乘积至多 \(X^{.92}<X\)，素数另有半价。因此
\[
 \liminf(A_X-\tfrac12B)>.5017253,\qquad
 \liminf(D_X+\tfrac32B)>.5017253.
\]
所以 \(\liminf D_X<.5017253\) 足够推出 \(\limsup B>0\)，且可保 \(\frac23(.5017253-\liminf D_X)\) 这一正余量。只知 \(\limsup D_X<.5017253\) 则可加强为 \(\liminf B>0\)。**尚未证明其中任何一个有号上界**；已证明的是无符号总量下界和条件归约。此正价取决于 R77；没有把 Lean 辅助结果当作分析估计。更严格地说，单靠本节 \(W_+\) 形状也可直接推出等式，外库的独立优势是容许一般上、下筛权，甚至负值，而不是为 λ 自动提供相消。

[项目 R80](../../lead/unweighted.md) 与 [其带窗版](../../lead/band.md) 统计两个端点都合数或两个端点的最小素因子都在带内；归一为 \(Hc^2\) 或 \(H m_A^2\)。此处只对 n+2 真素取样，用的是 \(H\) 归一和 λ 的**带权单侧上界**。不能把 .5017253 同 R80 的 .879、.997 直接比较，更不能把一个门的预算挪到另一个门。
