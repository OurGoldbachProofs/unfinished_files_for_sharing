# R90r-C · 分数次正部的双轴绝对收敛（实际差 2）

**范围。** [R90r-B](raw-records.md) 的高频估计还有一项用途：允许比一次折线更尖，且两轴同时为真实整数，没有预筛或平方自由前提。与 [LD14](../long-divisors/linear.md) 同期、独立取法；该稿是一次权上保留一枚末素，允许较大的截点。本页用双列除数而不预留末素，所得三种量的适用截点并不相同。不主张文献优先性，以下为纸证。Hölder 估计是对同一真样本上的绝对值，均值等式是有号的，两者均不是双素下界。

## 1. 原尖与分数尖

沿用 \(I=(X,2X],\ h=\pm2\) 之一，\(m=n+h,\ L=\log X,\ H=\mathfrak S X/L^2,\ \mathfrak S=2\prod_{p>2}(1-(p-1)^{-2})\)，P 为素数指示。取
\[
 0<\alpha<.5,\quad
 \sqrt2-\tfrac12<\rho\le1,\quad 1\le z<(\rho+\tfrac12)/\sqrt2,\qquad
 0<\beta<\rho+\tfrac12-\sqrt2\,z.
\]
定义 \(\omega(n)\) 为不同素因子数，
\[
 F_{a,\rho}(n)=\sum_{d\mid n}\mu(d)(a-\log_n d)_+^\rho,\qquad
                       \alpha\le a\le .510 .
\]
不除以 \(a^\rho\)。下列非负量称为可用列：
\[
 Z(n)=z^{\omega(n)}\left\{
 \begin{array}{ll}
 |F_{a,\rho}(n)|,&\text{原列},\\[2pt]
 |F_{a,\rho}(n)-F_{a',\rho}(n)|/|a-a'|^\beta,
      &\alpha\le a'\le.510,\ a'\ne a,\\[2pt]
 L^\beta\,1_{\{2\mid n\text{ 或 }\mu^2(n)=0\}}|F_{a,\rho}(n)|,
      &\text{重素及偶数列}.
 \end{array}\right.                                                   \tag{1}
\]
截点可随 X 动，但非逐 n 动。两轴可以独立选任意一行和任意许可的固定参数。那么
\[
 \boxed{\quad
 \frac LX\sum_{n\in I} Z(n)
   +\frac1H\sum_{n\in I} Z(n)\,1_P(m)
   +\frac1H\sum_{n\in I} Z(n)\,\widetilde Z(m)\ll1 .\quad}             \tag{2}
\]
常数允许依赖固定参数。特别 \(\rho=1,z=1.06,\beta=.0007\) 或
\(\rho=.92,z=1.003,\beta=.001\) 合法。任意正负部都可按 \((\omega(n),\omega(m))\) 分层而不留逃逸的质量；例如两边同 z>1，原列不带 z 的双侧绝对尾在 \(\omega(n)+\omega(m)\ge K\) 上是 \(O(z^{-K})\)。任意固定层上**不**据此用普通密度代替真密度。

不带 z 的有号总量，记 \(c(a,\rho)=\rho a^{\rho-1}\)，则
\[
 \begin{aligned}
 (L/X)\sum_{n\in I} F_{a,\rho}(n)&=c(a,\rho)+o(1),\\
 H^{-1}\sum_{n\in I}F_{a,\rho}(n)P(m)&=c(a,\rho)+o(1)
                          && (a\le1/2),\\
 H^{-1}\sum_{n\in I}F_{a,\rho}(n)F_{b,\rho'}(m)&=
                    c(a,\rho)c(b,\rho')+o(1) &&(a,b\le.510).          \tag{3}
 \end{aligned}
\]
尤其第二式**没有**自动越过 1/2。

## 2. 频带与一枚被指定的素因子

固定 \(0<\kappa\le\min(10^{-5},\alpha/100)\)，\(u_0\) 为充分大的**固定**数，如 \(u_0=10^4/\kappa\)。取 \(Y=e^b,\ L^{1/20}/2\le b\le L/u_0,\ u_b=L/b\)。r 取平方自由 Y 光滑数 \(r\le X^\kappa\)，允许 2。置
\[
 A_r(x)=\sum_{a_0\mid r}\mu(a_0)(x-\log a_0)_+^\rho,\quad
 g_r=\frac{G_*(r)}r r^{D/b} z^{\omega(r)},\quad
 G_*(r)=\prod_{2<p\mid r}p/(p-2)
\]
其中 D 为任一固定非负实数。对三行分别置
\[
 (B_r(x),q_r)=
 (A_r(x),1),\
 \big((A_r(x)-A_r(x+t))/\Delta^\beta,1\big),\
 \big(L^\beta A_r(x),\sum_{p\mid r}1/p\big),
 \qquad |t|\le2\Delta L,\quad 0<\Delta\le1.
\]
第三行的 \(q_r\) 是**整数上筛后**的乘子，下文从重复素或 2 得来，不是第三行点态的上界。以下所有 \(O(u_b^C)\) 都允许固定参数依赖，C 取固定常数。

对 \(\omega(r)\ge2\)，有
\[
 \sum_r g_r q_r\left(b^{-1}\int_{\mathbb R}|B_r(x)|^2dx\right)^{1/2}
                     \ll L^\rho u_b^C .                              \tag{4}
\]
该界即便在各范数内对 t 取允许的上确界（先积分再取）也成立。先把 \(x_+^\rho\) 正则化成 \(x_+^\rho e^{-\varepsilon x}\)，Fourier 变换为 \(\Gamma(1+\rho)(\varepsilon+i\xi)^{-1-\rho}\)。按 [R90r-B §2](raw-records.md) 作 Plancherel，最后用 Fatou 去正则化。取 \(v=b|\xi|\)。在 \(T\le v<2T,\ T=1,2,4,\dots\)，开根后的频幅为
\[
 \ll_\rho b^\rho T^{-1/2-\rho}
 \left(T^{-1}\int_T^{2T}
                \prod_{p\mid r}|1-e^{iv\log p/b}|^2dv\right)^{1/2}
\]
乘分别为 \(1,\ O((T u_b)^\beta),\ L^\beta\) 的因子。第二行用 \(|1-e^{it\xi}|\le2 |t\xi|^\beta\)。

未乘上述额外因子时，乘积部分的均方根按 \(g_r\) 求和，继续用
\(h_p=\sqrt2\min(1,T\log p/b)\) 倾斜。R90r-B (4) 两积对数上界中的 \(\sqrt2\) 改为 \(\sqrt2 z\)；添 2 只损常数，故根号均值和 \(\ll T^{\sqrt2 z}(\log(3T))^{O(1)}\)。若按 \(g_r q_r\) 标一素，则两积各多出至多
\[
 C_D\sum_{p\le Y}\frac{\min(1,T\log p/b)}{p^2}
       \ll_D \min(1,T/b).
\]
这是把 \(q_r\) 同时放到 Cauchy 的两份测度，将标定素从欧拉积中单独提出；两份在该素都能用 \(O_D(\min(1,T\log p/b)/p)\)。开根后仍多同一因子。于是第三行的 \(L^\beta\) 抵成 \(O((Tu_b)^\beta)\)。\(v<1\) 用 \(\prod_{p\mid r}(v\log p/b)\)，积分平方的幂至少 \(4-2-2\rho\ge0\)，按欧拉积有 \(O_D(1)\)，标一素则为 \(O_D(1/b)\)。由 \(\sqrt2 z+\beta<\rho+1/2\)，高频 dyad 收敛，得 (4)。

**原子不能遗漏。** 对 \(\omega(r)\ge2\)，
\[
 \sum_r g_r q_r\sup |B_r(x)|\ll L^\rho u_b^C
 \quad\left(\min(x,x+t)\ge\alpha L/2,\ t\text{ 按相应行解释}\right).     \tag{5}
\]
当 \(\rho=1\) 时实际为零。若 \(\rho<1\)，由
\(x^\rho=C_\rho\int_0^\infty(1-e^{-vx})v^{-1-\rho}dv\)
及 \(\log r\le\kappa L\)，原列绝对值至多
\[
 C_\rho\int_0^\infty e^{-v(\alpha/2-\kappa)L}
       \prod_{p\mid r}\min(1,v\log p)\,\frac{dv}{v^{1+\rho}} .
\]
第二行额外乘 \(O((vL)^\beta)\)，由两个实指数之差直接得；第三行乘 \(L^\beta\)。令 \(s=vL\)。按 \(g_r\) 对至少两素的 r 求和，乘积和在 \(s\le1\) 至多 \(O_D(s^2)\)、在 \(s\ge1\) 至多 \((1+s)^{O_D(1)}\)，由 Mertens 的同一切法。标一素时小 s 处改成 \(O_D(s^2/L)\)，因标定的一次和 \(\ll_D s/L\)；大 s 处多 \(O_D(s/L)\)。指数尾可积，得 (5)。这里若直接说分数次差仍紧支撑就是错误的。

\(r=1\) 以原列 \(O(L^\rho)\)、第二行同级处理。单素 r=p，原列全轴上界 \((\log p)^\rho\)，差分版用
\(O(L^\beta(\log p)^{\rho-\beta})\)，由单调凹函数的增量与 \(O((\Delta L)^\rho)\) 插值得到。乘 \(g_p q_p\) 求和各为 \(O_D(L^\rho)\)，第三行也只付 \(O_D(L^\beta\sum_p(\log p)^\rho/p^2)\)。这两类不使用全轴平方积分。

## 3. 离散双端的回推

可以先限第二行的 \(\Delta=|a-a'|\ge L^{-200}\)。否则用每个 d 的 \(\rho\)-Hölder 性，除以 \(\Delta^\beta\) 后至多 \(\Delta^{\rho-\beta}\)。其余项可用 \(O(L^\beta 2^{\omega(n)})\)，而 \(z<1.061\)，故所有列（除去这份小量）都由 \(O(L\tau(n)^2)\) 上包。配四次除数矩和 Cauchy，在 (2) 三种归一下均可忽略。于是后续平滑和变差所费都是定次对数。

对 \(y\asymp X,\ 1\le c_0\le X^{2\kappa}\)，置
\[
 x=a\log y-\log c_0,\qquad t=(a'-a)\log y
\]
（不用 t 的两行令 t=0）。对 Y 粗 \(d_0\le(3X)^{.510}\)，用 [R90r-B §3 (6)](raw-records.md) 的同一调和测度代换；此处支撑的 \(\log_Y d_0\le .52u_b\)。得
\[
 \sum_r g_r q_r
  \sum_{d_0}\frac{|B_r(x-\log d_0)|}{d_0}\ll L^\rho u_b^C .             \tag{6}
\]
允许 \(c_0\) 依 r 指定。单素以下取前节末的界乘调和总量 \(O(u_b)\)；其余用 (5) 付 d₀=1，密度项在长 \(O(u_b)\) 的 \(\log_Y d_0\) 段上用 Cauchy，故多 \(O(\sqrt{u_b})\) 乘 (4)。变差至多定次对数乘 \(\tau(r)\)，由逐项单调正部即可，测度代换的 \(L^{O(1)} e^{-c\sqrt b}\) 误差在 r 端按带权 Euler 上包仍可吸收。

**重复与缩级。** 取 \(b_j=L/(2^j u_0),\ Y_j=e^{b_j}\)，截至最小的 \(j_*\) 使 \(b_{j_*}\le L^{1/20}\)。先删任一输入端有 \(p^2\mid n,\ p>Y_{j_*}\) 或 \(Y_{j_*}\) 以下**不同**素因子乘积超过 \(X^\kappa\) 的例外，按 R90r-B §3 的平方尾、Rankin 与上述除数矩，两轴同取也可忽略，不按 \(\omega\) 硬截。对每个实际整数 n 找到首个
\[
       j\le j_*,\quad r=\prod_{p\le Y_j,\ p\mid n}p\le X^\kappa .
\]
以下该轴取 \(b=b_j,\ Y=Y_j\)。当 \(j\ge1\)，在 \(Y<p\le Y^2\) 的因子中按序选不同素，首次使
\(X^\kappa<b_0=r f\le X^{2\kappa}\)，f 是所选乘积；\(j=0\) 取 \(f=1\)。则
\(z^{\omega(n)}\le z^{u_b+1}z^{\omega(r)}\)。原 Möbius 和中有贡献的 d 唯一为
\[
         d=a_0 c_0 d_0,\quad a_0\mid r,\quad c_0\mid f,\quad
 d_0\mid n/b_0,\quad (d_0,f)=1,\quad P^-(d_0)>Y .
\]
合并 \(a_0\) 后，逐 \(c_0,d_0\) 取绝对值正是
\((\log n)^{-\rho}|B_r(a\log n-\log c_0-\log d_0)|\)，另有 \(|\mu(c_0d_0)|\le1\)。于此后可将 d₀ 放到 (6) 的全范围，只保留真整除 \(b_0d_0\mid n\) 及 \(p\le Y,\ p\nmid r\) 不除 n。**不要求 \(p\mid r\) 在 n 内恰好一次**。对 (1) 第三行：若 n 偶，则 \(2\mid r,\ q_r\ge1/2\)，付常数倍即可；若 n 奇，必有某 \(p\mid r\) 满足 \(p^2\mid n\)，指定这枚 p 把真整除改为 \(b_0d_0p\mid n\)，因 \((d_0f,p)=1\)。求和可能重计，方向为上包。下述真算术先按指定 p 处理，主价中的 \(1/p\) 才汇成 \(q_r\)。

**付主价。** 每端在 (2) 各自的归一内，先固定 \(j,r,f,c_0\)，其单端价格至多常数乘
\[
 \frac{L^{1-\rho}}b\,
 z^{u_b+1}\frac{z^{\omega(r)}G_*(r f)}{r f}\ q_r
 \sum_{d_0}\frac{|B_r(a\log y-\log c_0-\log d_0)|}{d_0},               \tag{7}
\]
另加可忽略误差；更精确地，可用 (6) 证明中的逐 r 上界替代所示 d₀ 和，或在 \(y\asymp X\) 上取均匀积分。**双端主价是先在同一 y 取两式，第二式改 y 为 \(y+h\)，再积分**。下面分开验证。

* 普通和真素轴：如 R90r-B §3 (7)–(8)，\(M=b_0d_0\) 或 \(b_0d_0 p\)，取 \(n=Mk\)。只筛 n 上 \(p_1\le Y,\ p_1\nmid r\) 的剩余素；真素档另筛 \(Mk+h\) 至 \(X^{.001}\)。上价分别是 \(O(XG_*(M)/(Mb))\) 与 \(O(XG_*(M)/(MbL))\)，因为 \(X/M\gg X^{.48}\)；\(G_*(d_0)=1+o(1)\)。用 \(n/X\) 长 \(L^{-D_1}\) 的格，沿前稿先在格内固定 y，再按 (6) 付款。正部幂取值变化 \(\ll\tau(r)L^{-D_1\rho+30}\)，取如 \(D_1=300\)，可使用 \(\sum_r g_r\tau(r)\ll_D b^{O(1)}\)。这给 (7)，不要求选定的 p 与 r 互素。
* 双整数：两端各施上述无素轴的上包，真实合计**不用独立假设**。分 n 奇、偶。奇则 r、r′ 均奇，按 \(M\mid n,M'\mid n+h\) 在奇类计。偶则 r、r′ 各含一枚 2、其余因子为奇，M、M′ 各恰有一次 2（偶时第三行不再指定 p）。改写 \(n=2N,\ (M/2)\mid N,\ (M'/2)\mid N+h/2\)，N 不限奇偶。两种都是奇模；各处允许除素 2 占用的整数另有 2 幂。按 R90r-B §3 用正容斥上包，筛每轴 \(\le Y\) 的**未占用奇素**，两根同时活跃时在奇素处不重。取截度 \(2(24+i)\)，追加模 \(g_1g_2\le\max(Y,Y')^{100}\le X^\kappa\)。固定全部辅助选择后，双列长
\(\le X^{.510+4\kappa+o(1)}\) 看似多出一点；实际在 R89r §2 的 \(X^{.51002}\) 输入中可直接改成 \(.51005\)：第一个指数为
\[
          .15+.70\cdot1.02010+.25\cdot .51005<.99159
\]
而第二个 \(<.957\)。故仍可用 \(O(X^{.993+o(1)})\)。奇 n 的相位及系数同 [R89r §2](../../round89/repository/central-rows.md)，偶 n 改为 \(e(-k(h/2)\overline D/F)\) 而无 \((-1)^k\)，仍是同一 [BC (1.2)](https://arxiv.org/pdf/1502.00769v1#page=2) 的固定整数 \(\pm1\)；D、F 分别是加上 \(g_1,g_2\) 的两列。两轴 \(B_r\) 的绝对值在相应对数变量均是 \(\rho\)-Hölder、常数 \(\ll L^{30}\tau(r)\)。取 \(n/X\) 及 \(\log d_0,\log d'_0\) 宽 \(X^{-2\cdot10^{-6}}\) 的磨光。对真实和或积分，误差总价是 \(O(X^{1-2\cdot10^{-6}\min(\rho,\rho')+o(1)})\)，因固定 n 的分解数、模数积分的调和总权以及 \(z^{u_b}\) 皆 \(X^{o(1)}\)。导数预算仍是 \(X^{2\cdot10^{-6} j+o(1)}\) 到总阶 30。只需冻结 \(X^{5\kappa+o(1)}\) 套选择：两枚 \(b_0,b'_0\)，追加模，及既定整数的因子。故非零频全入幂余。零频则按 CRT 相容性先计每素，未筛或受迫素最多损 \(G_*(MM')\)，二根上包给常数倍 \(G_*(MM')/(b b')\)。**之后**取消左右互素上界，得 (7) 两端之积（偶时尺度 2 只改常数）。

最后求和。每 f 仅付 \(\tau(f)\) 种 \(c_0\)，当 \(j>0\) 插 \((r f/X^\kappa)^{D/b}\)，故 \(f\) 部分 \(\ll_D1\)（只在一带，逐素 \(p^{D/b}\le e^{2D}\)）。式 (6) 对 r 取和，得每端每级至多
\[
             O_D\left(u_b^{C+1}z^{u_b+1}
                           e^{-1_{j\ge1}D\kappa u_b}\right).
\]
小格或测度代换的定次对数误差也用同一 Rankin 插入。取固定 \(D\kappa>\log z+1\)，则除 \(j=0\) 外几何可和；\(j=0\) 的 \(u_b=u_0\) 固定。**这个绝对尾的常数可以很大**，不把它拿去当小 k 的有限标价。至此证 (2)。

## 4. 有号值的独立核算

先给所需的 Möbius 矩。对 \(y\asymp X,\ 0\le v\le\alpha L/3\)，经典零点自由区的 Möbius PNT 给
\[
 \sum_{d\ge1}\frac{\mu(d)}d
        \left(a-\frac{v+\log d}{\log y}\right)_+^\rho
       =\frac{c(a,\rho)}{\log y}
               +O_\alpha\left(\frac{1+v}{L^2}\right).                \tag{8}
\]
取 \(\log d\le\ell^3,\ \ell=\log L\)；以 \(a-v/\log y\) 为中心 Taylor 至二次，三次余的绝对和 \(O_\alpha(\ell^{12}/L^3)\)。其外直接按单调性与 PNT 付任意对数省。零、一、二阶 \(\sum\mu(d)(\log d)^j/d\) 分别为 \(0,-1,O(1)\)，由 \(1/\zeta(1+s)\) 在零点的展开及同一尾界即得。把一阶系数回移 v 即为 (8)。

普通式在各 d 上以单调部分求和换计数成 \(dy/d\)，取整总损 \(O(X^{.510})\)。真素式先取 \(a\le1/2-C_2\ell/L\)，\(C_2\) 充分大，在各公共端点用 BV；真素迫 d 奇，故主积分用 \(dy/\log(y+h)\) 乘奇 d 上的密度 \(1/\varphi(d)\)。权在每一真实进程上的变差至多常数；直接用带端点最大值的 BV。模型的 Dirichlet 级数
\[
       \prod_{p>2}(1-p^{-s}/(p-1))=\frac{A(s)}{\zeta(1+s)}
\]
中 \(A(0)=\mathfrak S\)，且 A 的系数按 \(n^{1/10}\) 加权绝对可和。展开 A 以后，\(v=\log n\) 超过 \(\alpha L/3\) 的部分由加权尾和 \(\sum_{d\le3X}1/d\) 支付，余下用 (8)。这给 (3) 第二式的内部版，其余 \(a\le1/2\) 靠 (2) 的第二行真素绝对差付 \(O((\ell/L)^\beta)\)。不是把真素离散轴直接换成普通轴。

双整数式先以 (2) 第三行舍偶 n。两列 d,e 奇，分解只在 \((d,e)=1\) 上。两列长度 \(\le (3X)^{.510}\)；以 §3 同一磨光及 BC 付非零频，**没有**在固定 d,e 上假定均匀。零频为 \(dy/(2de)\)，相应级数
\[
 \tfrac12\prod_{p>2}(1-p^{-1-s}-p^{-1-t})
            =\frac{A_2(s,t)}{\zeta(1+s)\zeta(1+t)} .
\]
有 \(A_2(0,0)=\mathfrak S\)，系数按 \((n_1n_2)^{1/10}\) 加权绝对可和（逐奇素去掉两条线性项，剩余的绝对价 \(O(p^{-2+2/10})\)）。和上式一样剔除任一大平移，双用 (8) 后积分，得 (3)。

**仅有限层的读法。** 设 \(Z_1=F_{a,\rho}/c(a,\rho),\,Z_2=F_{b,\rho'}/c(b,\rho')\)。如果 \(a,b\le1/2\)，则形式上的双差
\[
 H^{-1}\sum_{n\in I}(Z_1(n)-P(n))(Z_2(m)-P(m))=B_X-1+o(1)
\]
是 (3) 的线性推论，不能作为独立的下界。这两项一般有正负号；即使 \(a=b,\rho=\rho'\)，位移 2 的内积也不是平方范数。真正新增的是 (2) 让这些式子的各层正负部分别可统一截断，及 \(\rho<1\) 的门槛。
