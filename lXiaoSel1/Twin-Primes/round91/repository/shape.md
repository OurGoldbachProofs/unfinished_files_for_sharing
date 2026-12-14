# R91r-A · 真双端最小素的负矩；不预筛的分层与双轴签名反测

**范围。** [R90r-C](../../round90/repository/fractional.md) 已给平方自由条件以外的真上包和几个有号总量。本页把“标一次重复素”改成“付最小素的负幂矩”，**非空项是在每个 n 取绝对值，不是先在一格求有号和**。于是两边真实因子形状可在一个子序列上同时读出，所有已付分数矩在这个极限中都没有逃逸质量。最后给一张正的双端形状表，连真素层、偶合数层在同一个空间都明确标出，检验这些约束的不足。反测是线性约束的可行解，不是整数解、不是独立性断言，不给正的双素下界。

## 1. 真绝对上价

沿用 R90r-C 的 \(I=(X,2X],\ m=n+h,\ h=\pm2,\ P=1_{\mathbb P},\ L=\log X,\ H=\mathfrak S X/L^2,\ \mathfrak S=2\prod_{p>2}(1-(p-1)^{-2})\)。设
\[
 0<\alpha<1/2,\quad \alpha\le a\le .510,\quad
 \sqrt2-\tfrac12<\rho\le1,\quad
 1\le z,\quad 0<\eta,\quad 0\le\beta,\qquad
 \sqrt2 z+\eta+\beta<\rho+\tfrac12 .
\]
令
\[
 D_a(n)=\sum_{d\mid n}\mu(d)(a-\log_n d)_+^\rho,\qquad
 R(n)=\frac L{\log P^-(n)},\qquad
 Z_a(n)=z^{\omega(n)}R(n)^\eta |D_a(n)|.
\]
还允许将绝对值换成 \(|D_a(n)-D_{a'}(n)|/|a-a'|^\beta\)，其中 \(a'\) 在同一区间且不等于 a。截点可随 X 动，不能逐 n 调。R90r-C (2) 仍成立：
\[
 \frac LX\sum_I Z_a(n)+\frac1H\sum_I Z_a(n)P(m)
    +\frac1H\sum_I Z_a(n)\widetilde Z_b(m)\ll1.                       \tag{1}
\]
两端参数独立，可单独不取负矩。常数可依赖各固定参数；不声称对 \(\eta\downarrow0\) 一致。特别对 \(2\le Y,Y'\le X\)，原列或差分列去掉负矩后，另限 \(P^-(n)\le Y\) 的三价均为 \(O((\log Y/L)^\eta)\)，双端各限一枚分别 \(\le Y,\le Y'\) 得两份幂的**乘积**。一个例子：一次尖角 \(z=1,\ \beta=0\) 可取任意 \(0<\eta<3/2-\sqrt2\)。对 \(z=1.003,\rho=.92\)，取 \(\eta=.001,\ \beta=.0005\) 仍可。若只取原列，\(\beta\) 可直接取零。

### 证明

仅列对 [R90r-C §§2–3](../../round90/repository/fractional.md) 的必要改动。用该稿固定 \(\kappa,u_0\) 和缩级 \(w=L/(2^ju_0),\,u_w=L/w,\,Y_j=e^w\)。一个整数按其首个合格 j 分组；此处 \(r=\prod_{p\le Y_j,p\mid n}p\)，不是含重的小部。若 \(r=1\)，只多 \(u_w^\eta\)。否则在**固定 r 后**给它加乘
\[
 q_r=\sum_{p\mid r}(L/\log p)^\eta\ \ge R(n)^\eta.                    \tag{2}
\]
这枚标记与真实除数的有号展开无关，也不在取绝对值前拆它。没有额外筛模。对 \(s>0\)，由 Mertens 或按 \(\log p\) 二进分块，
\[
 \sum_{p\le e^w}\frac{\min(1,s\log p/L)}p(L/\log p)^\eta
 \ll_\eta s^\eta,\qquad
 \sum_{p\le e^w}\frac{s\log p/L}p(L/\log p)^\eta
 \ll_\eta s(w/L)^{1-\eta}.                                           \tag{3}
\]
第一式按 \(\log p\le L/s\) 和其补集用两个几何级数，需 \(0<\eta<1\)。特别当 \(s>L/\log2\) 时整和 \(\ll_\eta L^\eta\)。这消除了按“有一枚小素”直接累加时多出的一份 \(\log\log X\)。

R90r-C §2 的 \(g_r=G_*(r)r^{D/w}z^{\omega(r)}/r\) 不变，\(D\) 为固定倾斜常数。对至少两枚素的 r，在 Plancherel 的 \(T\ge1\) 频带给 Cauchy **两份**测度都乘 (2)。把该素从各自欧拉积中提出，代价分别不超过常数倍的 (3) 首项，取 \(s=Tu_w\)：两积的该因子分别用
\(\sqrt2\min(1,T\log p/w)\) 及 \(|1-e^{it\log p/w}|^2/(\sqrt2\min(1,T\log p/w))\)；后者在 \(T\le |t|\le2T\) 也满足同一上价。开根相乘多 \(O_D((Tu_w)^\eta)\)，不是两倍幂。连差分一起，频级之和由
\[
 \sum_{T=1,2,4,\ldots} T^{\sqrt2 z+\eta+\beta-\rho-1/2}
                  (\log(3T))^{O(1)}
\]
控制。低频 \(v<1\) 仍用 \(\prod_{p\mid r}v\log p/w\)，(3) 第二式给 \(O(u_w^\eta)\)；至少两因子保证原零频可积。原子 \(d_0=1\) 的实 Laplace 积分中以 (3) 取原变量 \(s=vL\)，小 s 一枚标记 \(O(s)\)，另有一枚 \(O(s)\)；大 s 只多 \(O(s^\eta)\)，指数尾可付。\(r=p\) 的增量界乘 (2) 后求和，用
\[
 L^{\beta+\eta}\sum_{p\le e^w}(\log p)^{\rho-\beta-\eta}/p
 \ll L^{\beta+\eta}w^{\rho-\beta-\eta}\le L^\rho.
\]

其余步骤使用旧证明中原列或差分列，**不是重素列**：不增加真实整除次数。\(q_r\le L^{\eta+1}O(1)\) 的粗界只在坏平方、过小 \(\Delta\)、BV 型变差或磨光误差中使用。取整格仍可取 \(L^{-300}\)，非零频总组合数仍 \(X^{5\kappa+o(1)}\)，偶侧换成 \(n=2N\) 不变。最后在每端的 \(j>0\) 价只添 \(u_w^{O(1)}\)，仍由 \(\exp(-D\kappa u_w)z^{u_w}\) 控制，取 \(D\kappa>1+\log z\) 后可和。这给 (1)。∎

## 2. 整张双端形状表：可抽取什么

令 \(\Sigma_k=\{x_i>0,\ \sum_{i=1}^k x_i=1\}\)，按对称标号写；\(\Sigma_1=\{1\}\)。对 \(n=p_1\cdots p_k\) 平方自由，\(\Delta_n\) 表示 \(x_i=\log_n p_i\) 的**均匀全排列点质量**。非平方自由时置零。\(P_\Sigma=1_{\Sigma_1}\)，
\[
 D_a(x)=\sum_{A\subseteq[k]}(-1)^{|A|}
                   \left(a-\sum_{i\in A}x_i\right)_+^\rho,
 \quad \varepsilon(x)=(-1)^k,\quad
 d\nu_k(x)=\frac{dx_1\cdots dx_{k-1}}{k!\prod_i x_i}.
\]
\(\nu_1\) 取单位点，\(\nu=\sum_{k\ge1}\nu_k\)。不要把整张表当概率；它在小素面有无限质量。记
\[
 {\cal M}_{h,X}=H^{-1}\sum_{n\in I}\Delta_n\otimes\Delta_{n+h}.
\]
从任意趋无穷的 X 序列可抽出子序列，使 \({\cal M}_{h,X}\) 在开单纯形的可数直和平方上同时模糊收敛到两个非负 Radon 测度 \({\cal M}_\pm\)，且后者互为转置。确实在固定紧集上两边都 \(\gg X^\epsilon\) 粗（指最小素因子），初等两根上筛至 \(X^{\min(\epsilon/2,.001)}\) 给 \(O_\epsilon(H)\) 个样本，故可对固定 k,l 和离边界距离逐一抽取。反向平移只有 O(1) 个端点。普通单端 \((L/X)\sum\Delta_n\) 模糊收敛到 \(\nu\)，见 [LD12 §3](../../round89/long-divisors/riesz.md) 的逐素 PNT 与去标号。

有以下**不是单靠模糊收敛**的加强。任一端取 \(P_\Sigma,D_a,|D_a|\) 或固定差分，允许乘任意逐层连续一致有界函数，诸如 \(\varepsilon\)；普通单端与真双端的测试极限皆可按上列测度读取。并可加 \(z^k(\min_i x_i)^{-\eta}\)，只要仍满足 §1 的严格余量。确实先略增 \(z,\eta\) 仍可用 (1)；余下未截指标 \(\omega\ge K\) 与小素面 \(\min_i x_i\le t\) 的**绝对尾**分别有指数、幂次小量，一致可去；点层 \(P_\Sigma\) 配 \(P_\Sigma\) 直接有两根上筛。截断后逐层用连续紧支撑测试，再去截断。真绝对上价 (1) 已经计入非平方自由样本；要从有号总量回到方自由表，任一端非方自由的贡献也可忽略：固定 \(t>0\) 时先用小素面，或有 \(p^2\mid n,\ p>X^t\) 故仅 \(O(X^{1-t}+\sqrt X)\) 个 n，定次除数界 \(X^{o(1)}\) 足够，再令 \(t\downarrow0\)。

因此所有实际极限表都满足，\(c_a=\rho a^{\rho-1}\)，
\[
 \int D_a\otimes D_b\,d{\cal M}_h=c_a c_b \quad(a,b\le.510),
 \qquad
 \int P_\Sigma\otimes D_a\,d{\cal M}_h=
 \int D_a\otimes P_\Sigma\,d{\cal M}_h=c_a\quad (a\le.5).             \tag{4}
\]
这是 [R90r-C (3)](../../round90/repository/fractional.md) 的真层解释，允许两端不同 \(\rho\)。上述抽取只一次，随后对每个许可的固定测试皆成立；\(D_a\) 不必作为抽取参数。若同时还要截点 a 在紧区间内一致，可先取有限网格，用 (1) 的差分行（取一个有余量的正 \(\beta\)）控间隙。这也给各层**正负部分**积分的 \(\ell^1(k,l)\) 收敛，未给每层一个预测值。

## 3. 反测与精确可行区间

在普通表上同时有
\[
            \int D_a\,d\nu=c_a,\qquad
            \int\varepsilon D_a\,d\nu=0\qquad (0<a\le.510).           \tag{5}
\]
第一式同上。第二式可直接在整数上证明：用 \(\lambda=(-1)^\Omega\)，先计入全部 n，然后置 \(n=dq\)，\(\mu(d)\lambda(d)=\mu^2(d)\)。对给定 \(d\le(2X)^{.510}\)，\(X/d\gg X^{.48}\)，余 q 上的 \(\lambda(q)\) 区间和由 PNT 的任意对数省与单调分部给 \(O_A((X/d)L^{-A})\)；PNT 版本由 \(\lambda=1_{\rm square}*\mu\) 及截平方根变元至 \(L^{2A+4}\) 即得。合计 \(o(X/L)\)，再用 §2 去非方自由与边界。此法也证明任意 \(.510<a<1\) 的普通算术抵消，但 (5) 此处只读已付可积范围。

下面给 [LD12 §6](../../round89/long-divisors/riesz.md) 单端反测的双端强化。对整个 \(-1\le\theta\le1\) 取同一族非负表
\[
 d{\cal N}_\theta(x,y)=(1-\theta\varepsilon(x)\varepsilon(y))\,
                                 d\nu(x)d\nu(y).                      \tag{6}
\]
两向均取它。它的每一轴真素**按形状定义**都是 \(P_\Sigma\)，没有将一个 k>1 的点涂成 k=1。它同时满足：

* (4) 的所有无穷多个等式，甚至 \(a\le.510\) 的混合版；这是 (5) 及绝对可积后合法的 Fubini，不是增加真表的穿越范围。
* (1) 型几何绝对尾、最小素负矩和差分控制。直接用 \({\cal N}_\theta\le2\nu\otimes\nu\) 与普通上价。这是同阶控制，不承诺保留任何未写出的数值最优常数。
* 任意一轴固定为真素时，另一轴逐层恰为 \((1+\theta(-1)^k)d\nu_k\)，故也通过单轴 \(3.243310\,\nu_k\) 型上界。可是
\[
             (P_\Sigma\otimes P_\Sigma)[{\cal N}_\theta]=1-\theta.
\]
因此 **仅这些非负表、矩约束与逐层两倍普通上包** 所允许的双素价恰是闭区间 \([0,2]\)：不用正性以外的假设便无法把零排掉。这里“逐层两倍”是故意在反测类另加的较强约束，**不称已对真表证明**；删除它后依然至少含 \([0,2]\)。

在 \(\theta=1\) 的这张表上，所有同奇偶的配对都消失；例如任意小素面之外的半素×半素也全零。这是可检验的特征，不是所有满足 (4)、双素价为零的表都必须如此；**发现某一处同奇偶正量只能淘汰这一特定解**。下页给可复算的整数布尔版本；它不假装把 (6) 的每个双合数形状积分也在真整数上实现。
