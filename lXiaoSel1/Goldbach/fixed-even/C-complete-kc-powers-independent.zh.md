RIGOROUS_PARTIAL_RESULT

# C　任意复权的能量估计与素模二次幂族独立复核

**PASS。** 在项目采用的 Dirichlet GRH 口径下，接受[原稿](C-complete-kc-powers.zh.md) (1)–(7) 的纸面推导、\(B_r\) 集规模、模数好集对全部允许仿射位置的一致性及单点限制。第 148 行的一处辅助带上界需按带定义区分，见第 6 节，不影响结论。没有得到原始未取模的幂序列结论或单个指定偶数的下界。

cycle121 核对的原稿 SHA-256 为 `6CBFBD9263604393343939072BE22E315AA6AB0B6EE6E64E5CCB28B3D2D38575`。分析输入是[平移稿第 2 节](C-complete-kc-shifted.zh.md) `89843B247A84BC4A80E64F7C2F3C9441DC239C6269CB3B486D8648A6EE4978DA`，已在[平移独审第 1 节](C-complete-kc-shifted-independent.zh.md) 从全特征 GRH 重新推导。下文不借用关于少表示集合的其他数值结论，不评判优先权。

## 1　从真素数和到每个偶数的主弧系数

记 \(L=\log N,\ \ell=\log L,\ I=[N/4,3N/4]\)，目标 \(M\in[7N/8,9N/8]\cap2\mathbb Z=\mathcal H\)。记
\[
 S(\alpha)=\sum_{p\in I}\log p\,e(p\alpha),\quad J(\xi)=\int_I e(\xi t)dt,\quad
 \Delta_M=N/2-|M-N| .
\]
所有 \(p\) 都是素数，\(e(u)=e^{2\pi i u}\)。目标权和 \(B(M)=\int_0^1 S(\alpha)^2e(-M\alpha)d\alpha\)，对应有序对。这里必须用 \(S^2\)，差分卷积的 \(|S|^2\) 只用于估计。

对 \(q\le\sqrt N,\ (a,q)=1\)，全部素数都在模 \(q\) 单位群内。展开 \(e(an/q)=\sum_\chi u_\chi\chi(n)\)，归一化群 Parseval 给 \(\sum_\chi|u_\chi|^2=1\)，\(u_{\rm principal}=\mu(q)/\varphi(q)\)。每个乘法特征在 \(|v|\le N\) 的误差为 \(O(\sqrt{N(1+|v|)}L^5)\)，故取 \(v=N\xi\)、\(|\xi|\le1\)，
\[
 S(a/q+\xi)=\frac{\mu(q)}{\varphi(q)}J(\xi)
 +O\!\left(\sqrt{qN(1+N|\xi|)}\,L^5\right).
\]
此处的 \(\sqrt q\) 来自 \(\sum|u_\chi|\le\sqrt{\varphi(q)}\)。只用到原加法扭和，未用平移稿中附加的 Gram 参数范围。

取 \(Q=N^{1/4}\)，每个既约分数按模 1 只取一次，\(q=1\) 包括圆周上的零点。主弧半宽 \(Q/(qN)\)，与另一分母 \(q'\) 的两半宽之和乘 \(qq'\) 至多 \(2Q^2/N<1\)。弧并总长 \(O(Q^2/N)\)。在弧上 \(q(1+N|\xi|)\le 2Q\)，误差 \(O(N^{5/8}L^5)\)。由 \(|J(\xi)|\ll N/(1+N|\xi|)\)，所有弧上主项的绝对积分至多
\[
 \sum_{q\le Q}\varphi(q)\frac{|\mu(q)|}{\varphi(q)}
   O\left(\log(1+Q/q)\right)\ll QL .
\]
展开平方的交叉项和误差平方共付
\[
 O\left(N^{7/8}L^6+N^{3/4}L^{10}\right)\ll N^{9/10}
\]
并且一致于 \(M\)。

先把同分母的相位求和，得到 \(\mu^2(q)c_q(M)/\varphi(q)^2\)。截断的 \(J(\xi)^2e(-M\xi)\) 积分补全后，实线 Fourier 反演给 \(1_I*1_I(M)=\Delta_M\)，每个 \(q\) 的积分尾至多 \(O(Nq/Q)\)。记 \(\omega_q=\mu^2(q)|c_q(M)|/\varphi(q)^2\)，则补积分和延长奇异级数的误差合计
\[
 \ll N\left(\sum_{q\le Q}(q/Q)\omega_q+\sum_{q>Q}\omega_q\right)
 \le NQ^{-1/2}\sum_q q^{1/2}\omega_q .
\]
末和在 \(p\mid M\) 的因子为 \(1+\sqrt p/(p-1)\)，其余为 \(1+\sqrt p/(p-1)^2\)。后者乘积收敛，前者对数贡献在 \(p\le L\) 时至多 \(O(\sum_{j\le L}j^{-1/2})=O(\sqrt L)\)，在 \(p>L\) 时至多 \(O((\log M)/(\sqrt L\log L))\)。故总误差 \(\ll N^{7/8}\exp(O(\sqrt L))\ll N^{9/10}\)。去掉绝对值后的完整局部积为
\[
 \mathfrak S_M=
 \prod_{p\mid M}\frac p{p-1}\prod_{p\nmid M}\left(1-\frac1{(p-1)^2}\right).
\]
其中 \(2\mid M\) 给 2。由 \(R(M)=(B(M)-\mathfrak S_M\Delta_M)/N\) 定义，每点主弧归一误差为 \(O(N^{-1/10})\)。

## 2　余弧能量与全部整数阶数

在余弧中取 Dirichlet 逼近，\(q\le\lfloor\sqrt N\rfloor,\ |\xi|\le2/(q\sqrt N)\)。可先约分，分母变小不破坏上界。若 \(q\le Q\)，弧外条件强迫 \(qN|\xi|>Q\)，若 \(q>Q\) 则直接成立 \(q(1+N|\xi|)>Q\)。两者都给
\[
 Q<q(1+N|\xi|)\le3\sqrt N.
\]
以 \(q/\varphi(q)\ll L\) 和前述扭和，主项 \(\ll NL/Q\)，误差 \(\ll N^{3/4}L^5\)。故
\[
 \sup_{\mathfrak m}|S|^2\ll N^{3/2}L^{10},\qquad
 \int_0^1|S|^2d\alpha=\sum_{p\in I}\log^2p\ll NL.
\]

令 \(\gamma\) 为任意复权，在 \(\mathcal H\) 外补零。定义 \(\widehat\gamma(\alpha)=\sum_M\gamma(M)e(-M\alpha)\)。对每个整数 \(r\ge1\)，用 \(p_0=2r\)，Hölder 与整数卷积的 Parseval 给
\[
 \begin{aligned}
 \frac1N\int_{\mathfrak m}|S|^2|\widehat\gamma|
 &\le N^{-1}\left(\int|S|^2\right)^{1-1/p_0}
      \left(\sup_{\mathfrak m}|S|^2\right)^{1/p_0}
      \|\widehat\gamma\|_{p_0}\\
 &\ll L\left(\sqrt N L^9\,\mathcal E_r(\gamma)\right)^{1/(2r)},
 \qquad \mathcal E_r(\gamma)=\sum_{t\in\mathbb Z}|\gamma^{*r}(t)|^2 .
 \end{aligned}
\]
两个分析常数分别升至 \(1-1/p_0\) 与 \(1/p_0\)，乘积至多它们的最大值。因此合并主弧即原稿 (1)，常数和开始适用的尺度均不依赖 \(r\)。这允许随 \(N\) 增长的阶，也适用于 \(r=1\)。

对任意概率权 \(\nu\) 支撑在 \(|R|\ge b>0\) 的点上，取 \(\gamma(M)=\nu(M)\overline{R(M)}/|R(M)|\)。卷积三角不等式给 \(\mathcal E_r(\gamma)\le\mathcal E_r(\nu)\)。当 \(N\) 足够大到主弧误差 \(\le b/2\) 时，有同时对所有 \(r\) 成立的
\[
 \mathcal E_r(\nu)\ge N^{-1/2}L^{-9}(c b/L)^{2r}
\]
且 \(c>0\) 绝对。这是 (2)。因 \(\Delta_M/N\ge3/8\) 且 \(\mathfrak S_M\) 有正绝对下界，完全缺失表示的点符合某固定 \(b\)。

## 3　直接的 \(B_r\) 结论

允许元组中重复选点。若相等的 \(r\) 项整数和只来自排列，则每个和的有序重数至多 \(r!\)。对各和分别用 Cauchy 再求和给 \(\mathcal E_r(|\gamma|)\le r!\|\gamma\|_2^{2r}\)。在坏的 \(T>0\) 个点上取均匀概率，得到
\[
 T\le(cb)^{-2}(r!)^{1/r}L^2(\sqrt N L^9)^{1/r}
 \ll_b r L^2(\sqrt N L^9)^{1/r}.
\]
当 \(r=\lfloor L/(6\ell)\rfloor\)，\(1/r=6\ell/L+O(\ell^2/L^2)\)，末括号为 \((1+o(1))L^3\)，所以是 \(O_b(L^6/\ell)\)。

取最大的 2 幂 \(q\le(N/16)^{1/r}\)，则 \(q\asymp L^6\)。当 \(N\) 充分大时 \(r\ge2\)，\(\mathbb F_{q^r}\) 的乘法生成元 \(\eta\) 不在任何真子域内，因其阶 \(q^r-1\) 大于真子域乘法群的阶。因此 \(\eta\) 在 \(\mathbb F_q\) 上的最小多项式次数为 \(r\)，且所有 \(\eta+u\) 非零。令 \(\eta^{a_u}=\eta+u,\ 0\le a_u\le q^r-2\)。若两个 \(r\) 项指数和模 \(q^r-1\) 相等，则对应首一多项式 \(\prod(T+u_i)\) 的差在 \(\eta\) 处消失，差的次数小于 \(r\)，只能为零。唯一分解给两多重集相同。故整数等和也只有排列。倍增后直径小于 \(2q^r\le N/8\)，可用偶平移放入长度 \(N/4\) 的目标带。非零整倍与整平移都保持整数等和性质。

## 4　模幂的有序等和与可选择的素模数

固定 \(1/2<\theta\le1,\ \tau=2\theta-1>0\)，取
\[
 X=N^\theta/32,\quad K=\lceil L^{3+2/\tau}\rceil,\quad
 r=\left\lfloor\frac{\tau L}{4\ell+(\tau/\theta)\log\ell}\right\rfloor .
\]
阶数最终趋于无穷。定义 \(T(\alpha)=\sum_{j<K}e(2^j\alpha)\)。这里只使用互异幂的非空带符号和不为零。最大项大于所有较低幂之和，故对 \(u_j=\cos(2\pi2^j\alpha)\) 或全部取正弦，都有 \(\int_0^1\prod(1+s u_j)d\alpha=1\)。不要求重复幂的有序等和只有排列。

在 \(|s|\le1/2\) 用 \(v-\log(1+v)\le2v^2\) 于 \(v=su_j\)，再积分得 \(\int\exp(s\sum u_j)\le e^{2Ks^2}\)。对 \(|s|>1/2\) 用 \(|s|\le2s^2\) 得同界。若 \(|T|\ge t\)，实部或虚部绝对值至少 \(t/\sqrt2\)。取 \(s=\pm t/(4\sqrt2 K)\)，四个单边概率合计至多 \(4\exp(-t^2/(16K))\)。因此
\[
 \int_0^1|T|^{2r}\le8r\int_0^\infty t^{2r-1}e^{-t^2/(16K)}dt
 =4(16K)^r r!.
\]
这正控制把 \(2^j\) 作普通整数时两边完全相等的有序元组数。

对每个其余元组，非零和差 \(D\) 满足 \(\log|D|\le K\log2+\log r=O(K)\)。故在 \([X,2X]\) 中至多有 \(O_\theta(K/L)\) 枚不同素因子。该段有 \(\asymp_\theta X/L\) 枚素数。把 \(A_m\) 定义为两边 \(r\) 项等和模 \(m\) 的有序元组数，则额外碰撞数的平均至多 \(O_\theta(K^{2r+1}/X)\)。Markov 排除比例 \(O_\theta(1/L)\) 后有
\[
 A_m\le4(16K)^r r!+L K^{2r+1}/X.
\]
再对 \(2^i-2^j,\ i<j<K\) 单独作同一计数，排除比例 \(O_\theta(K^3/X)=o_\theta(1/L)\)。其余素数 \(m\) 同时满足 (6) 和 \(x_j=2^j\bmod m\) 全部互异。模数筛选只涉及 \(x_j\) 的互异性和循环群上的 \(r\) 次卷积平方和。给定候选素数表、\(K,r\) 后，也可直接在通过互异性检查的模数中取 \(A_m\) 最小者，就一定满足上界。这里没有效率断言。

## 5　所有允许平移和整倍上的误差

对一个合格 \(m\)，令 \(M_j=a+d x_j\in\mathcal H,\ d\ne0\)。两个普通整数 \(r\) 项和相等时，先在整数中消去 \(ra\)，再除以 \(d\)，由此得到 \(x_j\) 的整数等和，进而是模 \(m\) 等和。无需 \((d,m)=1\)，负的 \(d\) 也成立。因为 \(x_j\) 互异，赋予 \(M_j\) 模为 \(1/K\) 的相位权，不会将多枚权合并至同一点。其整数能量至多 \(A_m/K^{2r}\)。这个上界同时适用全部位置，不必对 \(a,d\) 求并集。

取相位消去每个 \(R(M_j)\) 的符号并用 (1)。由 \((x+y)^{1/(2r)}\le x^{1/(2r)}+y^{1/(2r)}\) 及 \(r!\le r^r\)，有
\[
 K^{-1}\sum_j|R(M_j)|
 \ll N^{-1/10}+
 L(\sqrt N L^9)^{1/(2r)}
 \left(\sqrt{r/K}+(LK/X)^{1/(2r)}\right).
\]
这里 \(4^{1/(2r)}16^{1/2}\le8\)，已吸收入绝对常数。取整造成的影响可逐项核实。置 \(D_1=4\ell+(\tau/\theta)\log\ell\)，则
\[
 \frac L{4r}=\frac{D_1}{4\tau}+O_\theta(\ell^2/L),\qquad
 \frac{\log L}{r}=O_\theta(\ell^2/L).
\]
因此 \(L^{O_\theta(1)/r}=1+o(1)\)，并且
\[
 N^{1/(4r)}=(1+o(1))L^{1/\tau}\ell^{1/(4\theta)},\qquad
 N^{-\tau/(4r)}=(1+o(1))L^{-1}\ell^{-\tau/(4\theta)}.
\]
逐一代入两个括号项，得
\[
 \begin{aligned}
 L N^{1/(4r)} L^{9/(2r)}\sqrt{r/K}
 &\ll_\theta L^{1+1/\tau}\ell^{1/(4\theta)}
 L^{-1-1/\tau}\ell^{-1/2}
 =\ell^{-\tau/(4\theta)},\\
 L N^{1/(4r)} L^{9/(2r)}(LK/X)^{1/(2r)}
 &= L N^{-\tau/(4r)}(32 L^{10}K)^{1/(2r)}
 \ll_\theta\ell^{-\tau/(4\theta)} .
 \end{aligned}
\]
这个平衡使用 \(-1/2+1/(4\theta)=-\tau/(4\theta)\)。于是 (5) 得证。常数可依赖固定 \(\theta\)，没有声称对 \(\theta\downarrow1/2\) 一致。

任何 \(|u_j|\le1\) 的测试都由绝对均值控制。取阈值 \(\ell^{-\tau/(8\theta)}\) 应用 Markov，坏比例至多 \(O_\theta(\ell^{-\tau/(8\theta)})\)。因 \(\mathfrak S_M\Delta_M/N\) 有固定正下界，剩余点的相对误差同阶。每对权 \(\log p\log q=L^2(1+O(1/L))\) 一致，还原普通有序计数只需将主项除以 \(L^2\)。

当 \(N\) 偶时，\(a=N-2,\ d=2\) 的首点 \(M_0=N\)。所有 \(x_j\in[1,m-1]\)，故
\[
 0\le M_j-N\le2m-4\le N^\theta/8 ,
\]
确实全部置于 \(\mathcal H\)。\(\theta=1\) 时 \(K=\lceil L^5\rceil\)，均值 \(O(\ell^{-1/4})\)。\(\theta=3/4\) 时 \(K=\lceil L^7\rceil\)，均值 \(O(\ell^{-1/6})\)。这些均值允许首点自身落在坏点中。

## 6　单点代价与 KC 任意末列

在单位质量圆周上
\[
 \mathcal E_r(\gamma)^{1/(2r)}
 =\|\widehat\gamma\|_{2r}\ge\|\widehat\gamma\|_2
 =\|\gamma\|_2\ge|\gamma(M_0)|.
\]
故直接使用 (1) 时，能量项预算至少为 \(L|\gamma(M_0)|\)，这是对给定上界表达式的限制。若把多条估计以系数 \(v_i\) 叠加再作三角不等式，且 \(\sum_i v_i\gamma_i(M_0)=1\)，总预算仍至少为 \(L\)。这不说明真实误差有正下界。

只在一个点给标量向量赋值 \(-\mathfrak S_{M_0}\Delta_{M_0}/N\)，其余为零。用 \(p\le L\) 和 \(p>L\) 分开估计素因子，前段用 Mertens 乘积，后段用 \(\#\{p>L:p\mid M_0\}\ll L/\log L\)，得非零坐标仅 \(O(\log L)\)。因此它满足 (1) 的预算。支撑在固定偏差集合的概率权若存在只能是单点质量，能量为 1，符合 (2)。任何上述模幂位置的绝对均值至多 \(O((\log L)/K)\)，也符合 (5)。这个向量只测试推论的逻辑强度，未保留真素数卷积的全部约束。

在 [KC 标记稿 (2)](C-complete-kc-marked.zh.md) 中，\(k\) 固定，\(V\gg_k1\)。原稿第 148 行的 \(a\le e^{kL^\beta}\) 适用于最终标记范围。若指全部备选带，仅从 \(\lambda_k\le L^\beta\) 得到 \(a\le e^{2kL^\beta}\)。二者都给 \(a\) 的候选数 \(N^{o(1)}\)，推论不变。改动 \(|c(z)|\le1\) 的至多 \(N^{1-\eta}\) 个位置，每个新旧差至多 2。固定 \(a,z\) 后，若有贡献则 \(mn=N-az>0\)，最多 \(\tau(N-az)=N^{o(1)}\) 个有序因子对。其余固定对数幂系数可吸收，故变化量至多 \(N^{1-\eta+o(1)}=o(NL^{-A})\)，\(A>0\) 固定。

取 (2) 的 \(r=1\)，坏点集合上的均匀概率给其大小 \(O_b(\sqrt N L^{11})\)。若每个目标至多有 \(N^{1/2-\eta}\) 个原像，则坏点全部原像数 \(\ll_b N^{1-\eta}L^{11}\le N^{1-\eta/2}\) 最终成立。只标一个坏点可容许 \(N^{1-\eta}\) 个原像。这个检验仅约束直接改末列系数的做法，不排除其他变量产生额外约束。

## 7　复算记录与边界

1. 用 \(1\le q\le63\) 中的平方自由分母和 \(120\le M<200\) 的偶数，对照 \(c_q(M)=\sum_{j\mid(q,M)}j\mu(q/j)\) 与局部乘积，共 1,560 项。
2. 在二元多项式商域中枚举有限域构造。对 \((q,r)=(4,2),(8,2),(4,3),(16,2),(4,4),(8,3),(4,5),(8,4)\)，用原始多项式二进制系数的整数编码分别为 \(19,67,67,285,285,529,1033,4179\)。以变量的剩余类作生成元，非零子域元素按指数步长 \((q^r-1)/(q-1)\) 取出。枚举带重复的 \(r\) 元多重集，模等和种数依次为 \(10,36,20,136,35,120,56,330\)，均为 \(\binom{q+r-1}r\)。
3. 取 \(K=5,7,10,13\)，\(r=1,2,3,4\)，对 \(3\le m\le63\) 的素数直接作整数卷积和模卷积。保留互异的 192 组参数，用 \(d=-2m,2,4m\) 及 \(a=10^6\) 核对 576 个仿射整数能量。全部等于取余后普通整数能量。192 组中有 130 组的普通整数能量严格小于 \(A_m\)，有 106 组严格大于未取余 \(2^j\) 的能量。故两个步骤的界确实不能当成等式。

有限复算只检查局部因子与重数，不替代渐近证明。本次没有独立复编主仓、核验外部工作所列指数、作优先权结论或提交材料。
