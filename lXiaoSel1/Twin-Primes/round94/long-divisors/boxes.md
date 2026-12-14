# R94 LD28 · 固定层真素积的移位消去：从双线性证明中减去一个可付的模型

纸稿。条件输入是 [Hughes, arXiv:2612.15815v1 §8](https://arxiv.org/html/2612.15815v1#S8) 的证明及其上游、经典 SW 和 [LD19 §2](../../round92/long-divisors/complement.md) 的 μ-BV。§2 的修改是本稿桥接，**不是**把真素乘积代入原文定理 28 的 admissible 假设。不声称优先性、形式化或双素渐近。

## 1. 结论

仍取 [LD24](../../round93/long-divisors/square.md) 的 \(h=\pm2,\ I=(X,2X],\ L=\log X,\ell=\log L,\ H=\mathfrak S X/L^2,\ m=n+h,\ \langle A,F\rangle=H^{-1}\sum_{n\in I}A(n)F(m)\)，不预筛。
\[
 J_t(n)=\sum_{dq=n}\mu(d)q^{-t/\log n},\quad J_\infty=\mu,\qquad
 C_j(n)=\sum_{dq=n}\mu(d)(\log_n q)^j\quad(0^0=0).
\]
固定整数 \(r\ge1\)、固定 \(A\ge1,\ 0<\delta<1/4\)。F 是 **有标真素** 的权：
\[
 F(m)=\sum_{\substack{\prod_{i\le r}p_i^{e_i}=m,\ p_i\text{ 相异真素}\\
                       p_i\in I_i,\ e\in\mathcal E}}
        \Psi_e(\log_X p_1,\ldots,\log_X p_r).
\]
\(I_i\subset [2,3X]\) 为任意区间，\(\mathcal E\subset\mathbb N_{\ge1}^r\) 任意；允许依 X。权模至多 1，Lipschitz 常数至多 \(L^A\)（最大范数）。则一致有
\[
 \boxed{\sup_{L^{1/2+\delta/2}\le t\le\infty}
           |\langle J_t,F\rangle|\ll_{r,A,\delta} L^{1/2+\delta}.}           \tag{1}
\]
特别固定 \(\omega(n+h)=r\) 或固定 \(\Omega(n+h)=r\)，有
\(\sum_{n\in I}\mu(n)1_{\rm 该层}(n+h)\ll X L^{-3/2+\delta}\)；
前者各取 \(1/r!\)，后者按不同因子数求和且固定 \(\sum e_i=r\)。
若另有 \(|\Psi_e(x)|\le C\min_i x_i\)，则
\[
 |\langle J_t,F\rangle|\ll \min(t,L^{1/2+\delta}),\qquad
 |\langle C_k,F\rangle|\ll L^{(1/2+\delta)(1-k)}\quad(0\le k\le1).         \tag{2}
\]
第一式全 \(0<t\le\infty\)。这包括 \(F=1_{\omega=r}C_j\) 一致于 \(1\le j\le J\)，J 固定：写
\(C_j=\sum_{S\subset[r]}(-1)^{|S|}(1-\sum_{i\in S}x_i/\sum e_i x_i)^j\)，
按最小单素作一次差；在 \(\sum e_i x_i\ge1\) 上 Lipschitz 常数 \(O_{r,J}(L)\)，其余处可将分母抬至 1，超出 \([0,1]\) 的底数截断。常数倍缩放允许。第二式按 \(0<k<1\) 用
\(C_k=-k\int_0^\infty J_t\,dt/(t^{1+k}\Gamma(1-k))\)；
积分的 \(1/(1-k)+1/k\) 被前因子补掉。\(C_0=-\mu\)，\(C_1=\Lambda/\log n\) 为 \(-\lim_{t\downarrow0}J_t/t\)。

以下置
\[
 \eta=\delta/2,\quad \lambda=L^{-1/2+\delta/4},\quad
 \vartheta=1/2-\eta/4,\quad
 0<\kappa<\min(\vartheta,(1-2\vartheta)/3,\eta),\quad
 Z=\exp(L^{1-\kappa}),\quad U=X^{1/5}.
\]
取 \(\kappa\) 充分小、固定 \(c\ge2\) 充分大使
\(\gamma=(\vartheta-\kappa)\log c/\log(8c)>1/2-\eta/2\)。
按 LD24 §1 取 \(w_1=L^\kappa,\ w_{i+1}=8cw_i,\ cw_i\le L^\vartheta\) 的素带 \((e^{w_i},e^{cw_i}]\)；\(\varpi(n)\) 数占用带数。所谓“有标”指 \(\varpi(n)\ge K\)，K 是充分大的固定数，最后定。以下“任意次省”指除 H 前可做到 \(O_D(XL^{-D})\) 对事先指定的大常数 D，涉及标带时 K 可依 D。

## 2. 需要的双线性版本

用 Hughes 上引文 HTML L747–759 的记号，取 \(x=X,\ \nu=-h\)；暂以 \(a_1\sim M,k'\sim N'\) 代其 \(m,k\)。若
\(MN'\asymp X,\ M,N'\ge X^{1/6}\)，第二轴 \(|\beta_{k'}|\le L^C\) 只支持素因子全 \(>Z\) 的数，第一轴 \(|\alpha_{a_1}|\le1\)；两轴均限二进区间内的子区间。仍令 \(A_T\) 是各选定带各一素之积，\(\xi\) 其上乘法，\(\gamma_0\) 任意，二权模至多 1。则
\[
  \sum_b\gamma_0(b)\sum_{a\in A_T}\xi(a)
    \sum_{a_1 k'+\nu=ab}\alpha_{a_1}\beta_{k'}\ll X L^{-D_*}                \tag{3}
\]
在下列替换条件下也成立：给定固定 \(C,D_*\) 后取足够大的固定 B、\(K_0=|T|\)，对一切 \(q\le L^B,\ \chi\bmod q,\ s_0\mid q^\infty,\ |\tau|\le X^2\)，要求
\[
 \left|\frac1M\sum_{\substack{s_0\mid a_1\\(a_1/s_0,q)=1}}
       \alpha_{a_1}\chi(a_1/s_0)a_1^{i\tau}\right|\le L^{-B}/s_0 .             \tag{4}
\]
不要求原 admissible 的特殊分解。说明如何移植，避免将 (4) 错当无系数约束。

* §8 L810–932 至多用第一轴模界。Cauchy 后 (8.3) 的端点仍是
\(\bar\sigma(\prod G)\alpha_{P_1/\prod G}\bar\beta_{P_2}\)；L859 明许第一轴含带素。原始端点本原则只需第二轴粗性（L861–863）。(8.4) 和无主弧算子估计不拆 \(\alpha\)。依 L932 先定 \(E_*,A_0,K_0\)。
* L933–959 主弧仅有 \(q\ll_\nu L^{A_0}\)，经六角色和 Mellin 化，(8.14) 的 Dirichlet 多项式均方上包仍是 \(L^{2C+3}(1+T'/X)/s_0\)（区间长 \(T'\ge1\)）；因乘积系数受 \(L^C\tau(n/s_0)1_{s_0\mid n}/X\) 控制。尾截断同原，留 \(|\tau|\le 2X L^{A_0+1}\)。为达 (8.15) 抽出第一带、付变换 \(O(L^{2A_0})\) 和 \(O(L)\) 次 dyad。令抽出素和为 \(P_s(\tau+u)\)。
* 在 \(|P_s|\le L^{-A_s}\) 处由上述均方得 \(O(L^{-2A_s+2C+4+A_0}/s_0)\)；余下原 Lemma 34（L979–984）给单位区间族上第二轴多项式的上确界**平方和** \(\ll L^{2C+1}\)，不限任意移位 u。故 (4) 给该部 \(O(L^{-2B+2C+1}/s_0^2)\)。这替原 L960–963 对第一轴的特殊调用，任意所需 \(A_\dagger\) 均可。共轭以反频率和共轭特征同付。原 L933–935 的角色、弧数、积分与双 \(s_0^{-1/2}\) 代价照旧；例如 \(\prod_{p\mid q}(1-p^{-1/2})^{-1}\ll q^{O(1)}\)。先增 \(A_s,B>A_0+2\) 到足够、再取 \(C_{\flat}\) 满足所有下限，\(w_1=L^\kappa\) 自动够大。没有逐频用稀点数代替平方和。

## 3. 中央盒：从真实第一轴中剥走小模偏置

现限 \(e_i\le C_r(1+\ell)\)，无重复性先不设（§6 用容斥）。第二轴 \(k'\) 由若干标签幂相乘，皆 \(>Z\) 的素，且
\(X^{.17}\le k'\le X^{.5-3\lambda}\)；第一轴是其余标签，含一枚一次素 \(p\asymp P,\ P\gg X^{1/(4r)}\)（这里 P 是尺度）。标签各限指定区间，p 的区间 J 在一个二进段内。暂不加 \(\Psi\)。

设 \(w=L^{B+3}\)，第一轴除 p 外的素按 \(\le w\) 和 \(> w\) 两种分支逐枚拆开，对应产品 u,v 与表示数 \(c_u,b_v\)，（均只需保留 \(u,v\le3X\)），各 \(O_r(1)\)：素值支撑至多 r 且每个槽只取一个值。\(u\le\exp(O_{B,r}((1+\ell)^2))\)。给出真轴和模型轴
\[
 \alpha_{\rm tr}(a)=\sum_{uvp=a,\ p\in J} c_u b_v,\quad
 \alpha_0(a)=\sum_{uy=a}c_u\Lambda_w(y)\rho(y),\qquad
 \rho(y)=\sum_v\frac{b_v1_{y/v\in J}}{v\log(y/v)} .                       \tag{5}
\]
此处 \(p\) 取真素，\(\Lambda_w(y)=1_{(y,\prod_{p\le w}p)=1}\prod_{p\le w}(1-1/p)^{-1}\)，非有效项直接置零。\(\|\rho\|_\infty+\mathrm{Var}(\rho)\ll_r1\) 由 \(\sum_v |b_v|/v\ll_r L\) 及 \(1/\log P\ll_r 1/L\)。模型中 u 正是 a 的 w-光滑部分，故两轴模值均 \(\le L^3\)（充分大 X）。可再乘同一 \(a\) 的区间截断。

主张 \(L^{-3}(\alpha_{\rm tr}-\alpha_0)\) 满足 (4)。所需扭转 PNT 与自由和如下，\(\mathcal J\subset[Y,2Y],\ X^{1/(6r)}\le Y\le 3X,\ |\tau|\le X^2,\ q\le L^B\)，对所有固定 R：
\[
 \begin{split}
 \sum_{p\in\mathcal J}\chi(p)p^{i\tau}
     &=1_{\chi=\chi_0}\int_{\mathcal J} y^{i\tau}\frac{dy}{\log y}
         +O_R(YL^{-R}),\\
 \sum_{y\in\mathcal J\cap\mathbb N}\Lambda_w(y)\chi(y)y^{i\tau}
     &=1_{\chi=\chi_0}\int_{\mathcal J} y^{i\tau}dy+O_R(YL^{-R}).
 \end{split}                                                               \tag{6}
\]
小频 \(|\tau|\le 2L^{R+30}\) 用任意次 SW、自由整数按模周期取和与分部。第二行先展开 \(\Lambda_w\)，容斥因子 \(e\mid\prod_{p\le w}p\) 可截 \(e\le X^{1/(20r)}\)，因
\(\sum_{e>X^{1/(20r)}}1/e\ll(\log w)e^{-L/(20r\log w)}\)
（和仅及这些 e，Rankin 指数 \(1/\log w\)）。仅 \((e,q)=1\) 存活，主特征自由密度 \(\varphi(q)/q\) 正抵未用于容斥的 \(p\mid q\)；非主零。

高频用 Hughes L793–801 的同一零区与对数估计，以原高参数 \(X^3\) 获 \(\Delta^{-1}=10.5\log(q+2)+61.5(\log(3X^3))^{2/3}(\log\log(3X^3))^{1/3}\)。在 \(11\le|\Im z|\le2X^3,\ \Re z\ge1-\Delta/8\) 上，由其 L796 的盘与 Cauchy，有 \(|L'/L(z,\chi)|\ll\ell/\Delta\)，而 \(|L(z,\chi)|\ll L^2\)。对 \(-L'/L\) 及 \(L\) 在 \(z=s-i\tau\) 做 Perron，高 \(L^{R+20}\)，初线 \(1+1/\log Y_0\)，相应长度 \(Y_0=Y\) 或 \(Y/e\)。取半整端，系数 \(\le\log(3Y_0)\)（在端点附近），截断余 \(O(Y_0 L^2/L^{R+20}+L)\)；移至 \(1-\Delta/8\) 无极点，横边 \(O(Y_0 L^3/L^{R+20})\)，竖边 \(O(Y_0^{1-\Delta/8} L^4)\)。去真幂后分部除 log；自由和的各 e 只多付 \(\sum 1/e\ll\log w\) 及归一。两行形式主项在高频自身 \(O(Y/|\tau|)\)；此处不在高频扭转下移动积分端点，半整数只用于截断求和。得 (6)。

在 (4) 固定 u，则 \(s_0\) 必为 u 的 q-部，\(\chi(u/s_0)u^{i\tau}\) 两侧相同。真和先固定 v，第一行；模型以第二行和 \(\rho\) 分部，在 y 积分内按 v 取出 (5)。主特征下换 \(y=vp\) 两积分完全相等，非主则都无主项。总误差除 M 后 \(\ll_R L^{-R+O(1)}/s_0\)，用 \(\sum_{s_0\mid u}1/u\ll L/s_0\) 和 \(\sum_v |b_v|/v\ll_r L\)。故先按所需 \(B\) 定 w，再增 R，不循环。

## 4. 模型没有吞掉真正的主项

估计 (5) 第二项与 \(J_t1_{\varpi\ge K}\) 的配对，\(t\ge L^{1/2+\eta}\)。按
\(\Lambda_w\) 展开容斥数 e，截 \(e\le X^{\lambda/20}\)；其尾由 §3 的 Rankin 换阈得任意次省（真实计数中每个 e 的倍数 \(\le3X/e\)，固定次除数权由 Cauchy 及除数矩吸收）。

第一端单独用 \(W=\exp(L^\vartheta)\) 作界，记 \(S_W\) 为 W-光滑集合，\(R_W\) 其互补意义下的 W-粗集合（1 属两者）。令 \(v_0=t/\log n,\ f_{v_0}=\mu*\mathrm{id}^{-v_0}\)。精确式为
\[
 J_t(n)1_{\varpi(n)\ge K}
   =\sum_{s'q'f'd'=n}
      1_{s',f'\in S_W,\ q'\in R_W}\,
      1_{\varpi(s')\ge K}f_{v_0}(s')\,q'^{-v_0}\mu(d').                 \tag{7}
\]
因 \(\mu*1_{S_W}=\mu1_{R_W}\)，合回时 s′ 只能是 n 的完整 W-光滑部。截 \(s',q',f'\le X^{\lambda/20}\)；光滑尾用
\(L\exp(-\lambda L/(20\log W))\)，q′ 尾用 \(\exp(-t\lambda/21)\)，均任意次省。**此处不用 Z 截 s′**，否则没有该余量。

于是 \(n=l d',\ l=s'q'f'\le X^{3\lambda/20}\)，模
\(E=k' u e\le X^{.5-\lambda}\)，\(ld'\equiv -h\bmod E\)。固定 l，按 [LD25 §3](../../round93/long-divisors/left.md) 分 \((l,E)\nmid 2\) 无解，\(E\) 奇或 \((l,E)=2\) 取单位类，余 \(E=2E',\ l\) 奇取 \(d'=2d''\)，\(\mu(d')=-\mu(d'')\) 于奇 d″，模 \([2,E']\) 单位类，模的重数有界。正好能用无中心 μ-BV：
\[
 \sum_{E\le X^{.5-\lambda}}
  \sup_{\mathcal J\subset [X/l,2X/l]}
   \left|\sum_{\substack{d'\in\mathcal J\\ld'\equiv-h\bmod E}}\mu(d')\right|
    \ll_R (X/l)L^{-R}\quad (\mathcal J\text{ 区间}).                    \tag{8}
\]
共同端点版用 LD19 §2 (4)，因 \(\sqrt{X/l}/X^{.5-\lambda}\gg L^C\) 对任意 C。要改最大端点，只将该范围分为 \(L^{R+4}\) 级的等距网，先用足够深的共同端点界，再逐模付 \(O(X/(l E L^{R+4})+1)\)。加固定次 \(\tau(E)\) 幂时以 \(O(X/(lE))\) 作第二上界再 Cauchy。

分部得模型任意次省。确因 (5) 的 \(\rho((n+h)/(u k'))\) 变差有界，(7) 随 n 的连续部分亦然（按 LD24 §2，\(x\partial_x f_{t/\log x}(s')\ll(1+\omega(s'))/L\)，q′ 权同样）；m 的任何区间限制可加上，E 和 l 的表示数各为固定次除数幂，\(\sum_l \tau(l)^3/l\ll L^{O(1)}\)。此步未先去标再试图扣回漏集。

另一方面 (5) 两轴之差由 (3) 支付：先以相对宽 \(L^{-B_1}\) 的网细分两轴，保留完全在 \(I+h\) 的格，将 \(t/\log n\) 冻于格内一点。边界与权差在原始绝对价 \(O(\tau(m)^{O_r(1)}L^3)\) 下按固定次除数矩与 Cauchy 可任意次省，\(B_1\) 仅依所需精度。对冻结后的 \(f_{v_0}(n)1_{\varpi(n)\ge K}\)，按 [LD24 §1](../../round93/long-divisors/square.md) 取最早 \(K_0\) 个带 T，
\[
  \xi(a)=\prod_{p\mid a}f_{v_0}(p),\qquad
  \gamma_0(b)= f_{v_0}(b)\prod_{i\in T}(1+\omega_i(b))^{-1}
    \prod_{i\in T^-}1_{\omega_i(b)=0}\,1_{\#(T\cup\{i:\omega_i(b)>0\})\ge K}.
\]
\(T^-\) 为未选中且在最后一个已选带前的带。允许 \(K\ge K_0\)，最后的附加判断仅依 b 和 T。带素平方的坏行由 \(O(X\exp(-L^\kappa))\) 和除数矩吸收；重数倒权即 Hughes L203–211。应用 (3)，预留 \(L^3\) 及格数损，\((1+\ell)^{K_0}\) 最终由 L 吸收。先定 \(B_1,D_*\)，再得 (4) 的 B、由 (5) 取 w，前两者不需依 w。

## 5. 单个巨素时仍用原始双线性

若 \(m=Q p,\ p>X^{.82}\) 为一次巨素，余标 \(Q\le3X^{.18}\) 按 \(\le Z\) 或 \(>Z\) 分成 \(Q=s q'\)，两系数分别有界，各自可见。以 \(\Lambda(p)/\log p\) 在指定区间 J 上替素指示，真幂 \(p=b^j,j\ge2\) 的代价 \(\ll X^{.18}\sqrt X L^{O(1)}\)。p 限 Z-粗仍精确。现在光滑、粗都以 Z 为界。用
\(\Lambda(p)=\sum_{d_0 r_0=p}\mu(d_0)\log r_0\)，两因子都粗。把 [LD26 §§2–3](../../round93/long-divisors/mixed.md) 里的 \(q_0\) 换成 \(z=q'r_0\)，注意**不**只取 \(r_0\)。

* \(d_0\le U\)：自由粗轴 \(r_0\)。用光滑容斥 \(f\mid r_0\)，截 \(f\le X^{.01}\)。模 \(s q'd_0 f\le X^{.40}\)。
* \(d_0>U,\ z>U\)：II 型，取两轴 \(a_1=s d_0,\ k'=z\)。
* \(z\le U\) 时 \(d_0>U\) 自动。置 \(V=U/z\)，由
\(\mu=\mu_{\le U}+\mu_{\le V}-\mu_{\le U}*\mu_{\le V}*1+
\mu_{>U}*(1_{\{1\}}-\mu_{\le V}*1)\)
分成负 I 型 \(d_0=d_1d_2d_3,\ d_1\le U,\ z d_2\le U\) 及 II 型 \(d_0=r'm_2,\ r'>U,\ m_2>V\)。I 型对自由粗轴 \(d_3\) 展开如上，模 \(s z d_1d_2 f\le X^{.42}\)，因 \(s\le Z^{O_r(1+\ell)}\le X^{.01}\)；II 型取 \(a_1=s r',\ k'=z m_2\)，系数中有
\(-\sum_{d_2\mid m_2,\ z d_2\le U}\mu(d_2)\)。

I 型直接用 (7)–(8)；\(f\) 尾由 Z-光滑 Rankin 费 \(O(L\exp(-.01L^\kappa))\) 后 Cauchy。\(\log r_0/\log p\) 只在自由轴指定区间内分部，模数表示数仍由固定次除数幂上包。II 型中 \(\alpha\) 除以标签常数后正是 Hughes 原 admissible：为 s 的计数乘粗部 Möbius 及粗部 \(>U\) 指示。\(k'\) 粗且 \(>U\)，其上读取 \(q',r_0\) 及可能的 \(m_2,d_2\)，含 \(\log r_0\)，因此只需截 \(\tau(k')> L^{C_0}\) 的稀薄大值以界 \(\beta\)，固定次除数矩可任意次省。区间 \(J\) 约束 \(p=a_1 k'/(s q')\) 可能跨轴，故将 \(a_1,k',s,q'\) 分别按相对宽 \(L^{-B_2}\) 细分，保完全位于 J 与 \(I+h\) 的矩形，冻结 \(1/\log p\) 和 \(t/\log n\)；s 可在 \(a_1\) 恢复。边界损失在乘固定次除数幂前仅
\[
   \ll XL^{-B_2}+1+\sum_{Q\le3X^{.18}}(XL^{-B_2}/Q+1)
   \ll XL^{1-B_2}+X^{.18}
\]
个可能整数，因 p 在两端附近，且 \(Qp\asymp X\)。再用 Cauchy。余按 §4 末段以原定理 28 消去。所有网与截值依所需精度先定，随后 \(C,D_*,K_0\)；最终 K 取两处所需 K₀ 的大者。

## 6. 覆盖、漏标及低 t

先丢 \(e_i>C_r(1+\ell)\)，因 \(\sum_{p}\sum_{e>E}p^{-e}\ll 2^{-E}\)，取 \(C_r=100r^2\) 即远小于 (1) 所需。若有 \(p_i>Z,\ e_i\ge2\) 同理由平方尾可丢。因此在原样本每行有一次素 \(\ge X^{1/(2r)}\)；权绝对重数至多 \(r!\)。合并相同标签来作相异性容斥时，指数相加至多放大 r 倍，区间取交、权函数对角限制，各项内可再次丢 \(>Z\) 的平方（按固定 r 每行赋值仍有限）。

先在原样本丢存在一次素 \(p\) 满足 \(|\log_X p-.5|\le4\lambda\) 的行。若存在，则 \(r\ge2\) 且余数 \(m/p\asymp X/p\) 含一次素 \(\gg X^{1/(3r)}\)。按这枚素用素数上界、余各标签取倒数，个数
\(\ll_r (X/p)(1+\ell)^{r-2}/L\)；再用 \(\sum_p1/p\ll\lambda\) 在该带求和，得到 \(O_r(X\lambda(1+\ell)^r/L)\)，可吸入 (1)。并列标合并后保留各原槽的删带限制。

在未丢部分、\(t\ge L^{1/2+\eta}\)，先只估有标。对各 e 和相异性容斥分支按上述阈值、\(X^{.82},X^{.18}\) 及相对宽 \(L^{-A_1}\) 的素格切分，\(A_1>A+10\)。权 \(\Psi_e\) 格内冻结；总误差按原整数的有界重数（容斥后仍 \(O_r(1)\)）足够。若某一次素 \(>X^{.82}\)，走 §5。否则按格选第二轴：

1. 有一次素 \(p>X^{.5+4\lambda}\)，取除 p 外全部 \(>Z\) 的标签作第二轴。其积至少 \(X^{.18-o(1)}\)，至多 \(3X^{.5-4\lambda}\)。
2. 否则各一次素 \(\le X^{.5-4\lambda}\)。若有 \(\ge X^{.18}\) 的一次素，取它作第二轴；若无，从格的下端按固定次序逐枚加入 \(>Z\) 的标签直至积首次 \(\ge X^{.18}\)，上端积至多 \(2X^{.36}\)。

只需保留与样本有交的格；边界乘积比为 \(1+O_r((1+\ell)L^{-A_1})\)，故第二轴满足 §3 范围。余第一轴必有一次素 \(\gg X^{1/(4r)}\)，可由格上端选最大。再分 \(w\) 和二进边界（跨轴的 dyad 高度约束只在一轴上乘区间）。§§3–4 适用。格数 \(L^{O_{r,A_1}(1)}\)，先预留此损后应用有标估计，再选 K，得所求。

最后**只在原始整和**估漏标，亦可用于低 t；不在各格分别付绝对价。固定除一枚大素 \(p\gg X^{1/(3r)}\) 外的积 Q，按 \(p\asymp X/Q\) 作双根上筛。对 p 禁至 \(X^{10^{-6}/r}\) 的小素，若漏标则对 \(n=Qp-h\) 另禁除至多 K−1 允许带外的全部带素；奇素两根互异，除 Q 的素直接免去第二根，至多 r 枚。按 [LD21 §3](../../round92/long-divisors/edge.md) 的初等分带上界（用固定阶起始参数 32，因 \(134\cdot 10^{-6}/r<1/(6r)\)，取整误亦可吸收）及 Mertens，枚举允许带后计数
\[
     \ll_{r,\delta,K} \frac{X}{QL}\,(1+\ell)^K L^{-\gamma}.
\]
用 \(\sum_Q1/Q\ll_r(1+\ell)^{r-1}\) 合回证 (1)。固定 r 幂不同仅增加
\(\sum_{p\le3X}(p^{-2}+p^{-3}+\cdots)=O(1)\) 的素调和代价。

对 \(1\le t\le L^{1/2+\eta}\)，不禁带，改用 \(|J_t|\le B_t\) 的随机禁根（LD24 §1）；为适合 p 的长度可将 \(B_t\) 截点降为 \(\exp(10^{-6}L/(rt))\)，只放大上包。其均价代替 \((1+\ell)^K L^{-\gamma}\) 为 \(O_r(t/L)\)。\(0<t<1\) 时由任一素的 \(1-e^{-t x}\le t x\) 得 \(|J_t|\ll t B_1\)（\(2\) 素或截点以上同样成立）。加最小权后 \(\sum_Q(\min_i\log_X p_i)/Q\ll_r1\)：对其余 \(r-1\) 枚取最小，层糕上界 \(O_r(\int_0^1(1+|\log z|)^{r-1}dz+1)\)，r=1 时直接有界。故 (2) 亦证。

**范围。** (1) 仅固定层，不能对随 X 走的 r 求和，也未给有号固定层 \(o(H)\)。让 \(k\) 在 1 下侧趋近 1 时 (2) 至多给同尺度有界，并不把邻点真素对化为独立。有限检查见 boxes_check.py，只检验分解。
