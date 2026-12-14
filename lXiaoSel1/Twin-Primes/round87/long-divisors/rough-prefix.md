# R87 LD6 · 真固定幂粗样本上，长除数前缀仍可有号计价

**结论范围。** [LD2](../../round86/long-divisors/rough.md) 的条件是整个 n 粗；[LD3](../../round86/long-divisors/prefix.md) 的余乘数 m 自由。后者不能直接用于前者。这里把 LD2 的筛余模拼进 [LD4 §1](../../round86/long-divisors/factor-block.md) 的三槽，连同另一个端点算子算出真粗样本的一族长模。使用 [Pascadi v2，定义 1.1、定理 1.3(i)](https://arxiv.org/html/2505.00653v2#S1) 作为外部输入，不重证、不对剩余区域或素数分布指数主张突破。本稿**不是把 LD2、LD3 两个主项相加**。

## 1. 口径和可复用的粗尾算子

\(X<n\le2X,\ h=\pm2\) 分开，\(P=1_{\mathbb P},\ L=\log X,\ \ell=\log L,\ \mathfrak S=2\prod_{p>2}(1-(p-1)^{-2}),\ H=\mathfrak S X/L^2\)。记 \(l(a)=\log_Xa,\ Y=X^{1/u},\ J(n)=1_{P^-(n)>Y}\)，含 \(J(1)=1\)。\(\rho,\gamma\) 分别是 Dickman 函数、Euler 常数。

取 \(a=p_1\cdots p_j,\ v_i=l(p_i)\) 为严格递减的素数标，\(S=\sum v_i\)。j 固定，\(\mathbf v\) 在有界多面体 \(\mathcal P\) 内，边界可用 LD4 (1) 比较（有理系数线性约束已足）；\(v_j\ge v_*> \beta>1/u\)，固定 \(\beta\)。取
\(F(\mathbf v)\) 为有限个分坐标有界、Riemann 可积权的乘积之和，\(G\in C^2[0,\beta]\)，c 固定，\(d=at,\ t\le X^\beta,\ b=\beta u\)。写 \(dV=\prod_i dv_i/v_i\)，所有积分含严格降序，\(V=\int_{\mathcal P}dV\)。我们计价
\[
 W=\frac1{HL}\sum_{\substack{\mathbf v\in\mathcal P,\ t\le X^\beta\\
             X<atm\le2X}}
 \mu(at) F(\mathbf v)G(l(t)) (c\log(atm)-\log(at)) J(atm)P(atm+h).    \tag{1}
\]
以下假定 \(j\) 各素轴及 t 已按此顺序通过 LD4 三箱前缀测试，固定小盒上角为 \(b_i,\beta\)，共同级 \(q<5/8\)。固定 \(u,r\) 时再要求
\[
              \sum_i b_i+\beta+(4r+6)/u\le q,\qquad r\ge1.             \tag{2}
\]
若 \(u=u(X)\to\infty,\ u\le\ell,\ r=\lceil\log u\rceil\)，只需 \(\sum b_i+\beta<q\) 留固定余量。记
\[
 b_r=\frac{2(.7)^{2r}}{(2r)!}\Big(1-\frac{.49}{(2r+1)(2r+2)}\Big)^{-1}<1,
 \quad A=\|F\|_\infty\|G\|_\infty \max(|c|,|c-q|).
\]
则
\[
 \begin{split}
 W&=(-1)^j\int_{\mathcal P} F(\mathbf v)\mathcal K_{u,\beta,c}G(S)\,dV+
 \mathcal E_X,\\
 \mathcal K_{u,\beta,c}G(S)&=e^{-\gamma}\left[
 (u(c-S)-b)\rho(b)G(\beta)+
 \int_0^b\big(G(y/u)-(c-S-y/u)G'(y/u)\big)\rho(y)\,dy\right].           \tag{3}
 \end{split}
\]
固定参数下 \(\limsup |\mathcal E_X|\le A V u b\,b_r/(1-b_r)\)。增长版 \(\mathcal E_X=o(1)\)，而算子一致趋于 \(G(0)-(c-S)G'(0)\)。这还原了 LD4 的自由尾算子，但其用途不同：**整个 \(n\) 现在没有任何 \(\le Y\) 的素因子**。当 \(G=1,c=1\) 时，可直接用
\[
 \limsup\left|W-(-1)^j\int_{\mathcal P} F\,dV\right|
 \le \|F\|_\infty V
 \left(\frac{ub\,b_r}{1-b_r}+\frac{u+2}{\lfloor b\rfloor!}\right).       \tag{4}
\]

## 2. 新的余模如何穿过三槽

预先要求 \(J(t)=1\)，故 \(J(d)=1\)。对 n 的余筛，使用 LD2 (5) 的各奇素区间
\((Y^{1/2^{i+1}},Y^{1/2^i}]\)，上截 \(k_i=2(r+i)\)，上多项式 \(U_i\) 和末项 \(D_i\)，以及 \(U=\prod U_i,\ E=\sum_i D_i\prod_{j\ne i}U_j\)。n 偶时 \(P(n+h)=0\)。在奇 n 上
\[
             |J(n)-(U-E/2)|\le E/2,\qquad E\ge0 .
\]
若用独立概率 \(1/(p-1)\)，真实无命中概率 \(V_Y=\prod_{2<p\le Y}(1-1/(p-1))\)。其与中点多项式期望也只差 \(\mathbb E E/2\)，而 LD2 (6) 给出
\(\limsup \mathbb E E/V_Y\le b_r/(1-b_r)\)，增长版此比任意负 u 幂小。这一取中点步骤避免给有号和用错单向不等式或误算两份整价。

展开 U、E，模为 \(de\)，其中 e 是奇、平方自由、Y-光滑的整数，\(\log_Y e\le\sum_i k_i/2^i=4r+4\)。若直接把 e 当一槽，其平方之外还多付两次全 e 长度；(2) 并无此余量。采用以下拆法：

* 固定 r 时取固定 \(I_0\) 使 \(\sum_{i>I_0} k_i/2^i=2(r+I_0+2)/2^{I_0}\le1\)。每个 \(i\le I_0\) 枚举所取素数个数（不超过 \(k_i\)，被 D 指定时恰为 \(k_i\)），每个素数直接一槽，上界 \(X^{2^{-i}/u}\)，同区间降序确保唯一。所有 \(i>I_0\) 折成**一槽**，上界 \(X^{2(r+I_0+2)/(2^{I_0}u)}\)。该整数的分解已决定每一个余区间的计数、截断及符号，故只需单槽权，无任意多个跨槽比较。E 中所指区间逐一处理，至多 \(O(1+\ell)\) 个。所有槽的总上界指数 \(\le(4r+4)/u\)，每槽不超过 \(1/u\)，故排在 t 之后完全通过 (2)。
* 增长版把 e 整体一槽，所有余筛系数由 e 内部决定，总上界指数 \(o(1)\)，不增加随 X 变的槽数。

在原和先替换成中点，另以 \(E/2\) 乘 \(L(A+O(1/L))\mu^2(t)\) 控制误差。**两式**都满足 LD4 §1 的有号分布假设：\(\log(at)\) 分槽，\(\log n\) 在共同端点分部，\(J(t),G(l(t)),\mu(t)\) 均为单 t 权；小素分区和素数降序正是单槽条件或比较。必要时忽略 \(J(t)\) 外的大素公因子问题，因为 \(t\le X^\beta<p_j\)。逐式换为 \(1/\phi(de)=1/(\phi(d)\phi(e))\) 共同真素模型，分布总差任意对数省。再把中点期望替回 \(V_Y\)，两份半价合为一份，用
\[
 \sum_{t\le X^\beta}J(t)\mu^2(t)/\phi(t)
       \le\prod_{Y<p\le X^\beta}(1-1/p)^{-1}\le (1+o(1))b,\quad
 \sum_{\mathbf v\in\mathcal P}1/\phi(a)=V+o(1).
\]
后一求和按素元组计，来自 Mertens；规格 \(X V_Y/(HL)=(1+o(1))u e^{-\gamma}\)。由此得 (3) 所列 \(\mathcal E_X\) 预算，未要求对每个 d 取绝对值的高阶 BV。

## 3. 算子及实价

在中心模型中 \(\log n/L=1+O(1/L)\)，PNT 及 \(V_Y\) 的相对误差 \(O(1/\log Y)\) 乘 \(O(ub)\) 仍消失。LD2 (8) 给
\(\sum_{t\le Y^y}J(t)\mu(t)/\phi(t)=\rho(y)+O((1+b)^2/\log Y)\) 在 \(0\le y\le b\) 一致。对权 \(G(y/u)(c-S-y/u)\) 分部求和，**保留 t=1**（下端从 \(0^-\) 起），再乘 \(u e^{-\gamma}\)，得 (3)。这一步误差 \(O(u(1+b)^2/\log Y)=o(1)\)。最后对 a 用 Mertens；在增长版先以 \(\rho(y)\le1/\lfloor y\rfloor !,\ \int_0^\infty\rho=e^\gamma\) 取算子一致极限，再取素标积分，不需带增长因子的 Riemann 和误差。固定版同一尾界给 (4)。

取 LD3 (1) 的 \(1\le j\le16,\ v_j\ge.005,\ .524<S\le.610,\ S_{i-1}+3v_i\le.622\)，以及 \(\beta=.004,\ q=.624,\ u=10000,\ r=20,\ I_0=8\)。上角误差至多 \(16\cdot10^{-5}\)（各前缀测试至多 \(18\cdot10^{-5}\)），故
\[
 .61016+3(.004)=.62216,\qquad
 .61016+.004+.0086=.62276<.624 .
\]
\(b=40\)，(4) 的括号 \(<1.23\cdot10^{-44}\)。这是固定 u 的**渐近 limsup 误差，不是给定 X 的有效误差**。对这一族 d 的真 m 仍在 \(X^{.386}<m<2X^{.476}\)。

\(F=1\) 给 LD2 有号尾内的实价；[LD7](complementary.md) 及 [R87 文献席混标](../literature/edge-mix.md) 用
\[
 F=-\left(1+\sum_{i=1}^j \frac{w(v_i)}{1-v_i}\right),\quad
 w(v)=\tfrac12\,1_{(.161,.170]\cup(.206,.46]}(v)+1_{(.46,\infty)}(v).
\]
原因是 \(v_i\le .622/3\)，混标的高素不可能进 d，t 又无标；\(\mu(d/p_i)=-\mu(d)\) 对此窗成立，包括 t 含平方时两侧同为零。最多三枚有效标，\(|F|<3\)。这里计价条件是 \(J(n)\)，**不再交** LD5 的稀带算术筛，也不交其它任意实测权。

## 4. 网格复验和未付量

运行 **py -3 -B rough_prefix_check.py**（不加 -O），全整数下上界。将 \(v\) 分成 \((i/R,(i+1)/R]\)，\(R=6000\)，单轴 \(dv/v\) 费用夹在 \(1/(i+1),1/i\) 间。按 i 递减，下界每格最多一枚、线性条件用最坏端；上界允许重复并放弃重复的阶乘、用最好端。后者忽略各条件未必能同时成立，只会放大。状态为已选枚数 k 和左端分子和 z；同时更新普通质量 M 与带价 C。加入一枚时
\[
       (M,C)\longmapsto (M,C+M w(v)/(1-v))\,\int_{\rm bin}dv/v .
\]
跳点都在格边上，取角值并按 \(10^{-30}\) 向外圆整。各 j 的 d 互斥，只对确有 t 尾条件的 d 取和，结果（两列均为**绝对价**，不是逐点取绝对）：

| 前缀 j | \(F=1\) | \(F\) 取上式 |
|---|---:|---:|
| 偶 | \((.04712149,.05847742)\) | \((.05091846,.06324508)\) |
| 奇 | \((.04766928,.05903102)\) | \((.05152345,.06385613)\) |

第一列普通偶为正、奇为负；第二列偶为负、奇为正。网格**不能宣布两者净差有利**。若只剥去偶前缀，保留奇前缀和所有其它未付项，则在 LD2 的反号账上，\(\liminf E_{\rm rest}\le1.04712\) 足以推出 \(\limsup B>0\)。在 LD7 的 R 账上，\(\liminf R_{\rm rest}\le.766038\) 足以把原 R 推到 [R86b §4](../../round86/lead/fixed-axis.md) 的 .71512 以下。两个充分条件均未证，均不是原残差自身变小的结论。
