# R86r · 长除数第一稿独审，及整块裸 Möbius 价

**纸核 PASS，整块扩张待独审。** [LD1](../long-divisors/ledger.md) C5222C86 的 (1)–(7) 方向与主项均合。下面另给一个可以直接接入 (7) 的新等式：可把裸版本中删除的 \(\mathcal J\) 换为整个 \(\mathcal M\)，但**不可沿用常数 1**。结果适用于 \(h=2,-2\) 分别。不是更强的孪生下界或对 R85 的独立收益。

## 1. 入口与核查范围

- [Maynard I v2 p.3 定理 1.1](https://arxiv.org/pdf/2006.06572v2#page=3) 对固定 a、两因子各与 a 互素，给 \(\pi(x;q_1q_2,a)-\pi(x)/\phi(q_1q_2)\) 的双因子绝对和上界，不要求因子之间互素。a=h 取固定 ±2。q₁ 的指数在 .037 到 .074，q₂ 与之互补至 .518；三项指数依次至多 .999、3.996、9.916（端点倍数另加 \(O(1/L)\)）。固定 \(\epsilon=10^{-6}\) 合 (1.3)–(1.5)。允许对有多个见证的 d 在误差绝对和中重复覆盖，**不允许**这样算带符号主项。只在共同端点调用再作 Abel。
- [Fiorilli v1 定理 1.2 pp.1–2 引 BFI III](https://arxiv.org/pdf/1108.0439v1#page=2) 是固定剩余类、区间 \((Q',Q]\) 的素数计数绝对误差，主尺度为 \((\theta-1/2)^2 x/\log x+O_A(x(\log\log x)^2/\log^3 x)\)，乘一次区间倒 φ 质量，另加 \(O_{a,A}(x/\log^A x)\)。本次核到该明文与 [作者更正说明](https://arxiv.org/abs/1903.01371)，未取到 1989 全文，不称复核其原证明。代 \(Q=\sqrt X e^T,Q'=\sqrt X L^{-C}\)，在 \(x=y+h\asymp X\) 共同端点，倒 φ 质量 \(\ll T+\ell\)，故未加权误差 \(\ll X(T+\ell)^3/L^3+O_A(XL^{-A})\)。\(Q'\) 以下用 BV，各 d 的端权 \(w_c\) 与导数总损 \(\ll T+\ell+1+|c-.5|L\)；不能把最大端点放进 BFI 的模和里面。令 \(T=L^{1/4}\)，除 \(HL=\mathfrak S_2 X/L\) 后，\(c=.5,1\) 分别 \(\ll L^{-1},L^{-1/4}\)。这里不是 well-factorable 的 BFI I。
- [原 Lean 短端](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b7915e0f7172b5a939700f953cc5a8b577d6841e/lean/Conjectures/TwinPrimes/UnconditionalShort.lean#L10957-L10975) blob 3b9fa1d00409bc8a7f8aa9b67b57f4ddb97b257c，Conjectures.TwinPrimes.UnconditionalShort，实际调用 TP35Rate.mertens_log_rate、TwinShortGlue.short_limit、TwinShortAP.tendsto_short_sub_model、TP35Hyperbola.hyperbola_log_rate、hc_moebius_aux_hyperbola。窗为 \(X<p<51X/50\)，形如 \(\log p\cdot(-\mu(d)\log d),d\mid p+2\)，在 LD1 的 n 记法下 \(n=p+2,h=-2,c=0\)。不是整 dyad 的未加权常数。[DivisorBridge:146–184](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b7915e0f7172b5a939700f953cc5a8b577d6841e/lean/Conjectures/TwinPrimes/DivisorBridge.lean#L146-L184) blob ca4e38b46285828d3172ed5247cfd9a8d3296f82，L151 用已有长端余量 \(h_\kappa\)，L160–184 才得真素。旧主表见 [R80 覆盖稿 L35–40](../../round80/repository/main/coverage.md)。只核本地源，不跑 Lean。
- LD1 (3) 的零值与导数是 \(0,\mathfrak S_2\)，故初段只给一次主项，增补的整区间模型为差，不能再加一次。删除 \(\mathcal J\) 时 8 枚下端标已超 .518，至多七枚上端标乘积 \(\le X^{.497}\)；余乘数至少 \(X^{.003}\)，交叉素的恢复费有幂省，两端导数常数相消。(7) 中负号使 \(\mu(d)=-1\) 的素数 d 给正借项。中性规 \(c=1\) 的 \(m=1\) 权为零，\(m=2\) 不可行；余项严格上界小于 1 才会由此单独推出 \(\limsup B>0\)。没有此估计。
- [ledger_check.py](../long-divisors/ledger_check.py) 2535EBA3 重放：8191 个 n 的形式对数向量等式、三组 Maynard 指数有理比较、八组有限浮点账相符。\(X=10^5,c=1,T=.1\)，两个方向的素数对计数各 936，裸尾分别 \(h=-2:666.49305142,\ h=2:152.56921333\)。脚本小 X 两例的标注带 \((X^{.065},X^{.071}]\) 均无可用奇素，故**没有**用这些样本验证分析性的 J 删除。

## 2. 原 \(\mathcal M\) 补集的唯一表示

用 LD1 原符号，\(s_0=1/2,\ s_1=.518,\ u=.037,\ v=2u=.074,\ D_*=\sqrt X\exp(L^{1/4})\)。记
\[
 \mathcal K=\{D_*<d\le X^{s_1}:2\nmid d\}\setminus\mathcal M,\qquad
 \mathcal M=\{d\text{ 在该区间内为奇数}:\exists e\mid d,\ X^u\le e\le X^v\}.
\]
有精确等价
\[
 d\in\mathcal K\quad\Longleftrightarrow\quad
 d=A b,\quad A<X^u,\quad P^-(b)>X^v
 \quad\text{（在同一奇数区间内）}.                              \tag{8}
\]
没有中间素因子，所有 \(<X^u\) 的素因子含重数之积若达到 \(X^u\)，按任一顺序首次越线便给 \(<X^{2u}\) 的见证。逆向每个除数不是小于 \(X^u\) 就大于 \(X^v\)。故 A 唯一且 \((A,b)=1\)。由于 \(7v=s_1\)，严格下限保证 \(1\le\Omega(b)\le6\)。

令 \(\rho\) 是 Dickman 函数，\(\rho(x)=1\) 对 \(0\le x\le1\)，\(x\rho'(x)=-\rho(x-1)\) 对 \(x>1\)。定义
\[
 D_v(s)=\rho(s/v),\quad
 J_c=\big[D_v(s)+(c-s)D_v'(s)\big]_{s_0}^{s_1}.
\]
则对任意固定实 c 和任一方向，
\[
 \frac1{HL}\sum_{d\in\mathcal M}\mu(d)
       \sum_{md\in (X,2X]} P(md+h)w_c(md,d)=-J_c+o(1).             \tag{9}
\]
这里 (9) 是**裸**贡献，非去均值后的误差。

## 3. 证明与取极限顺序

先用 LD1 (5) 消去 \(\mathcal M\) 上的去均值误差。整区间模型为 \(o(1)\)，故只须算 \(\mathcal K\) 的模型再取负。固定 \(n\in(X,2X]\)，设 \(c_n=c\log n/L,\ \sigma=s_0+L^{-3/4},\ t=\log A/L\)。对 b 按 \(k=1,\ldots,6\) 个不同大素展开 \(\mu(b)/\phi(b)\)。在素数权 \(1/(p-1)\) 下，\(\log_X p\in(v,s_1]\) 的区间测度可换成 \(dz/z\)，任意区间的误差 \(O_B(L^{-B})\) 来自常规 PNT 与部分求和。每次固定其余素，待替换变量只有一个区间及有界变差权；总质量 \(O(1)\)，重复素误差 \(O(X^{-v})\)。乘 \(1/k!\) 后的累计函数为
\[
 F(s)=\sum_{k=1}^{6}\frac{(-1)^k}{k!}
  \int_{\substack{z_i>v,\ \sum z_i\le s}}\prod_i\frac{dz_i}{z_i}
   =D_v(s)-1\quad(0\le s\le s_1).
\]
等号可不引外部估计：对单纯形面乘 \(\sum z_i=s\)，按 k 个同等坐标消一分母得 \(s F'(s)=-1-F(s-v)\)；首段 \(F=0\)，在上端也无第七项。于是 \(\mathcal K\) 的固定 n 模型（未乘 \(P(n+h)\)）是
\[
 L\sum_{\substack{A<X^u\\2\nmid A}}\frac{\mu(A)}{\phi(A)} I_n(t)+o(1),
 \quad I_n(t)=\int_{\sigma-t}^{s_1-t}(c_n-t-z)\,dD_v(z).          \tag{10}
\]
替换误差可先取 \(B=6\)，因为 \(\sum_{A\le X}1/\phi(A)=O(L)\)。

由 LD1 (3) 同一卷积证明，对任实 \(Y\ge3\) 两部分和余项为 \(O_B((\log Y)^{-B})\)，不用固定 X 幂的下界。故 \(A>\exp(L^{1/5})\) 在 (10) 中以 Abel 求和忽略，因 I 在 \(0\le t\le u\) 有一致有界的变差。其余 A 上作一阶展开， \(I_n''=O(1)\)（所有端点远离 \(v,2v\)），总余项 \(\ll L^{-1}\sum_{A\le\exp(L^{1/5})}\log^2 A/\phi(A)\ll L^{-2/5}\)。常数项因 \(\sum\mu/\phi\) 的零值消失；线性项因 \(\sum\mu(A)\log A/\phi(A)\to-\mathfrak S_2\)，给
\[
 -\mathfrak S_2 I_n'(0)
 =\mathfrak S_2\big[D_v(s)+(c_n-s)D_v'(s)\big]_{\sigma}^{s_1}.
\]
这里 \(c_n=c+O_c(1/L)\)，\(\sigma=s_0+o(1)\)，总误差对 n 一致。乘 \(P(n+h)\) 求和后除 \(HL\)，用 PNT 即得 (9)。

## 4. 纸面符号、定向区间与真正剩余

\(J_c=\int_{s_0}^{s_1}(c-s)D_v''(s)\,ds\)，且 \(D_v''(s)=D_v(s-v)/s^2+D_v(s-2v)/(s(s-v))>0\)。数值取 [mask_dickman.py](mask_dickman.py) FAFCFC3E（运行 **py -3 -B mask_dickman.py**），全有理上下界，128 阶和 180 阶相符。

| 规范 c | M 中的裸贡献 \( -J_c\) | 删除后的标尺 \(1-J_c\) |
|---|---|---|
| 1 | (−.0000212756121256, −.0000212756121255) | (.9999787243878744, .9999787243878745) |
| 1/2 | (.0000003412458138, .0000003412458139) | (1.0000003412458138, 1.0000003412458139) |
| 0 | (.0000219581037532, .0000219581037533) | (1.0000219581037532, 1.0000219581037533) |

区间证书：在 \(0\le z\le1\) 写 \(\rho(n-z)=\sum_k c_{n,k}z^k\)，n=1 为常值，其余系数非负且
\((k+1)n c_{n,k+1}=c_{n-1,k}+k c_{n,k}\)，常数项由前段在接点的值减去正阶和。此级数延拓到 \(z=3/2\) 的和至多 \(4^n\)：由前一行的延拓除 \(n-z\) 积分，\((3/2)/(n-3/2)\le3\)，逐行归纳。此延拓只为界尾，非声称同一段公式在另一实区间仍是原 \(\rho\)。故截 K 阶时未计项 \(\le4^n(2/3)^{K+1}\)。逐行上、下端反向代入常数项，给表中外包。

令 \(\widetilde{\mathcal D}_{c,h}^r\) 等于 LD1 (7) 的第二式把 \(\mathcal J\) 换成 \(\mathcal M\)，并将内和改为对全部 \(m\ge1\) 用 \(w_c\)。则
\[
 B=1-J_c-\widetilde{\mathcal D}_{c,h}^r+o(1).
\]
仅 c=1 时可再限奇数 \(m\ge3\)。因此 \(c=1\) 的 **充分条件** \(\liminf\widetilde{\mathcal D}_{1,h}^r\le.99997872\) 将给 \(\limsup B>4.38\cdot10^{-9}\)。此条件未证；这个数字不是由换规范获得的孪生正收益，亦不与 LD1 原阈值 1 相加。
