# R87r · 不等长 Kloosterman 槽：双长墙的斜边可以再外推

**纸笔归约，不是双素正下界。** 沿用 [R86r double-wall](../../round86/repository/double-wall.md) 的整数样本、两侧 \(c=1\)、\(D_0=\sqrt X\exp(-L^{1/10}),\ D_*=\sqrt X\exp(L^{1/4}),\ L=\log X\)。这里只换双长支付区及其相容的两端单独筛。依据的是 [Pascadi, arXiv:2611.34917v1, Thm 4.7 证明式 (4.11)](https://arxiv.org/html/2611.34917v1#S4.E11)，**不是**把 Cor.4.10 直接换参数。将上游定理、已有 BV/BFI III 及 Maynard I 当作输入；本稿不独立重证这些论文。

## 1. 结论与严格新增域

固定 \(0<\delta\le10^{-3}\)。写 \(p=\log_X\max(d,e),s=\log_X\min(d,e)\)。付清域为
\[
 \mathcal T_\delta:\qquad
 d,e>D_0,\qquad 10p+5s\le8-\delta,\qquad 243p+146s\le207-\delta.       \tag{1}
\]
两式必须**同时**成立。其 \(\delta=0\) 的闭极限多边形在 \(p\ge s\ge1/2\) 的顶点为
\((1/2,1/2),(207/389,207/389),(19/35,18/35),(11/20,1/2)\)。
不付开端点。等高方向容许任何固定指数 \(<207/389\)；不等高的极端是趋近 .55 而不是 .55144（后一数遗漏首个条件）。例如 \((p,s)=(.548,.501)\) 时旧 Cor.4.10 的 \(325p+64s=210.164>207\)，新式分别 7.985、206.31。这里比较指数区域，不主张该小盒本身有固定正质量。

可选地，令 \(\mathcal M_\delta\) 为奇数 \(d>D_*\)，存在除数 \(u\mid d\)，\(x=\log_X d,v=\log_X u\) 满足
\[
 2x-v\le1-\delta,\qquad 7x+5v\le4-\delta,\qquad 19x+v\le10-\delta.     \tag{2}
\]
包含 R86r 原 \(.515\)、.031–.078 整体掩码，也可用它的任意子集。标记可以是合数。\(x\le(11-2\delta)/21\)。设 \(\mathcal R_\delta\) 为两奇数 \(d,e>D_*\) 不在 (1) 内且二者均不在 \(\mathcal M_\delta\)。则 \(h=\pm2\) 各有
\[
 B_X=1+\frac1{\mathfrak S_2X}\sum_{\substack{X<n\le2X\\2\nmid n}}
 \sum_{\substack{d\mid n,\ e\mid n+h\\(d,e)\in\mathcal R_\delta}}
 \mu(d)\mu(e)\log(n/d)\log((n+h)/e)+o(1).                           \tag{3}
\]
与旧式为替换关系。若限于 \(325p+64s\le207-\delta\)，因 p≥s，第二条件自动、第一条件由 \(15\cdot207/389<7.99\) 得到。以 R86r 原始 \(de\le X^{1.026}\) 或 \(\max(d,e)\le X^{.515}\) 亦包含于 (1)，因两端下限均为 \(X^{.5-o(1)}\)。若保留一条超出本式的别种整行，须重新核其交叉，不能并入一个主项。式 (3) 的有号余项 limsup **严格**大于 −1 尚未取得。

## 2. 从 (4.11) 到异长价格，算非零频

限定 \(d,e\) 互素奇数。沿 R86r §2，将 n 的尖端换成边缘宽 \(L^{-40}\) 的 \(V_X\)；对任意除数子集两端总误差
\(\ll L^2 (XL^{-40})^{1/2}(\sum_{n\asymp X}\tau(n)^2\tau(n+h)^2)^{1/2}=o(X)\)。
奇余商 \(n/d\equiv e-h\bar d\bmod 2e\)（\(\bar d\) 模 e），Poisson 非零相位是
\((-1)^k e(-kh\bar d/(2e))\)。以 \(a=|k|\) 为第三独立变量，分正负，\(\vartheta=\pm1\)。因 \(h=\pm 2\) 恰整除，不能套任意奇 h。对 \(d,e\) 两轴的尺度分别取 \(M,N\)（较长记作 M），\(a\asymp A\)。振幅为
\[
 Y\int V_X(t)\log(Xt/d)\log((Xt+h)/e)e(-kYt)\,dt,\qquad Y=X/(2de).
\]
分部积分后，至多每变量一次的全部对数混合导数
\(\ll_B L^{O_B(1)}(X/(MN))(1+A X/(2MN))^{-B}\)，任意固定 B。实际 (1) 中 \(MN<X^{1.11}\) 足够；\(A>X^{.15}\) 由此取 B 足大平凡求和可忽略。要锐切 (1)，将两式各写成两种位置的幂乘积上限（共四次），每次按 R86r 的合并秩 Fourier 分离，总代价 \(O(L^4)\)。仅需对所有三维前缀盒统一控制，支持再乘 d 轴或 e 轴任意掩码仍成立。

[原文 §4.4 一带](https://arxiv.org/html/2611.34917v1#S4.E11) HTML L1527、1642–1645、1667–1672：取 \(\theta=7/64\)，任意放大参数 \(J\ge1\)（原文写 L），M≥N，两者次序相反仍取较长 M 在右。三列系数任意，范数平方积 \(\ll MNA\)。故平方估计去掉该积与 \((MN)^{o(1)}\) 后，右端为
\[
 \mathcal B(M,N,A,J)=A^2+\frac{M^2}J+\frac{M^{3/2}A}{\sqrt J}
 +\frac{MN\sqrt A}{J^{3/2}}
 +A N^{3/2}J^2\left(1+\frac{AM^3}{N^3J^8}\right)^{1/8}
 \left(1+\frac{M^3}{N^2J^7}\right)^{7/64}.                          \tag{4}
\]
这里 \(M<N\) 互反时的 \(e(\vartheta a/(mn))\) 在原文已用 Taylor 分开。若改为直接调 Thm 4.7 (4.10)，由逐项代数加权几何均值也得 (4)：每对 \(KJ^b,DJ^{-t}\) 的平衡值至多二者之和，J≥1 又给 \(K\le KJ^b\)。

置 \(A_0=MN/X\)，只作简化，不在虚拟长度上调用定理。Abel 后 dyad 绝对值平方
\[
 \ll X^{1+o(1)}\frac{A}{A_0}(1+A/(2A_0))^{-2B}\mathcal B(M,N,A,J)
 \ll X^{1+o(1)}\mathcal B(M,N,A_0,J).
\]
第二步由 A 的单调性及放大 t≥1 倍至多损 \(t^2\)。故 \(A_0<1/2\) 也可。以下对非空盒取
\(P=\max(.5,\log_XM), S=\max(.5,\log_XN)\)。
固定 J 时 (4) 对 M,N,A 分别单调（N 的最差余幂 \(3/2-3/8-2\theta>0\)），故可用 \(X^P,X^S,X^{P+S-1}\) 上包。盒内有一点满足 (1)，或夹在 §3 的单掩码与 \(e\le D_0\) 之内，则夹断后仍有
\[
 P\ge S\ge.5,\qquad 10P+5S\le8-\delta/2,\quad
 243P+146S\le207-\delta/2
\]
（相对 dyad 端点只差 \(O(1/L)\)，\(D_0\) 损 \(o(1)\)；单掩码域两轴均 ≤\(X^{11/21}\)）。特别 \(P\le.55\)。

取 \(J=X^{2P-1+\eta},\ \eta=\delta/512\)，令 \(t=P+S-1\)。前四项指数为
\[
 2t,\quad1-\eta,\quad1.5P+S-.5-\eta/2,\quad1+1.5(S-P)-1.5\eta ,
\]
均 ≤\(1-\eta\)。第五项首括号的分式指数 \(7-12P-2S-8\eta\le0\)。去掉幂 1 后的相对指数为
\[
 \max\left\{\frac{10P+5S-8}{2}+2\eta,\
             \frac{243P+146S-207}{64}+\frac{79}{64}\eta\right\}
 \le-\eta.
\]
因此全部非零频加起来 \(O_\delta(X^{1-\delta/2048})\)（仅就平滑式；选定 δ 后，固定幂的对数成本与上游 \(o(1)\) 一起吸收）。锐窗恢复另付 \(o(X)\)。除数区 (1) 外没有在此步被定价。

## 3. 零频、短片与掩码交叉

**零频。** (1) 中固定 d 后，e 为 \((D_0,y_d]\)，上端为四个单调上限的最小，非空时 \(y_d<X^{.56}\)。在奇数 CRT 密度 \(1/(2de)\) 的积分中，对每一 d 在 e 两端各用 [R86r (2)](../../round86/repository/double-wall.md)：
\[
 \sum_{\substack{e\le y\\(e,2d)=1}}\frac{\mu(e)}e\log(m/e)
       =2d/\phi(d)+O_A(L^{-A}).
\]
两端相消，外和损 \(O(L^2)\)。交换 d,e 亦然，因此限 (1) 且单独一端加任意集合仍为 \(o(X)\)。此步**不**主张 e、d 同时各受任意掩码的零频为零。

**分开两端。** 先用 R86r §1 的 \(A\Lambda+\Lambda A-AA\) 恰还一个主项，长侧从 \(D_0\) 起。令 \(\mathcal E=(D_0,D_*]\cup\mathcal M_\delta\) 仅取奇数；第一段按 [LD1 (4)](../../round86/long-divisors/ledger.md) 的 BFI III，第二段在 \(u,d/u\) 两 dyad 用 [Maynard I v2 Thm 1.1 (1.3)–(1.5)](https://arxiv.org/pdf/2006.06572v2#page=3)，因为 (2) 给出固定严格余量；取其论文参数 \(<\delta/1000\)，共同端点 \(x\asymp X\) 与 dyad 扩张可吸收。多见证只在绝对误差外取上包，模型里 d 只留一次。故 d∈\(\mathcal E\) 对完整 Λ 的和，与对 \(e\le D_0\) 的和有相同模型
\[
 \int_X^{2X}\sum_{d\in\mathcal E}\frac{\mu(d)}{\phi(d)}\log(t/d)\,dt .
\]
后者非零频用 §2（e 可小至 1），零频只用一次 e 短端式，正好还模型。两者相减得到 d∈\(\mathcal E\) 的整长行 \(o(X)\)。交换得整长列 \(o(X)\)。

**不重扣。** 先扣整个 (1)，其外的上述整长行、列各仍为 \(o(X)\)（由首段单端集合版）。两者交集为空，因为 \(\mathcal E^2\) 的两指数至多 \(11/21\)，\(15\cdot11/21<8-\delta,\ 389\cdot11/21<207-\delta\)。故交叉不曾被定价两次。由此得 (3)。

[anisotropic_check.py](anisotropic_check.py) 用分数验证顶点、示例与 \(\delta=.001\) 的各项余量，运行 py -3 -B round87/repository/anisotropic_check.py。它只核代数，不核上游解析定理。
