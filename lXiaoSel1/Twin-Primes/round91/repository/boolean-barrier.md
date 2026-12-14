# R91r-D · 伪输出、真因子：无号 .533 与有号固定幂同时保留

**所证界面。** 在真整数上保留输入的真素因子与符号，输出换成一张取值 0、1 的表。双向共用一张表，每个 X 另取；真素×星、星×星的固定差 2 命中数都是零。即便如此，输入 \(d\mid n\) 的无号测试可保到 \(X^{.533}\)，\(\mu,\lambda\) 的有号测试都保到 \(X^{.000001}\)，每模、每子区间误差任意对数。还保留每个合数层内区的严格正密度及以下低子积与固定阶收集矩。这不同于 [R88d (2)](../../round88/literature/compensated-shadow.md) 的“无号近 1、有号亚幂”，**不**宣称无号近 1 与这里的同一有号固定幂可同时成立。此稿没有改变原稿的外部定理，没有验证真素输出的这些界，也没有造出一套真正的素数。

## 1. 实际约定与结果

令 \(I=(X,2X],\, h=\pm2,\, L=\log X,\ell=\log L,\,u=\ell/\sqrt{\log\ell},\,w=X^{4/u}\)，
\(H=\mathfrak S X/L^2,\ \mathfrak S=2\prod_{p>2}(1-(p-1)^{-2})\)，
\(W(j)=1_{P^-(j)>w}/\prod_{p\le w}(1-1/p)\)，\(P=1_{\mathbb P}\)，\(\lambda=(-1)^\Omega\)，
\[
       \tau=.533,\quad a=1-\tau=.467,\quad \delta=10^{-6}.
\]
存在支撑在 \(P^-(j)>w\) 的布尔表 \(P^*(j)\)，同时对两向、所有 \(n\in I\) 有 \(P(n)P^*(n+h)=P^*(n)P^*(n+h)=0\)。令 \(A_h(n)=P^*(n+h)\log(n+h)\)。对所有固定 \(B>0\)、子区间 \(I'\subset I\) 同时有
\[
 \sum_{\substack{n\in I',\,d\mid n\\3\nmid n}} F(n) A_h(n)
 =
 \begin{cases}
 1_{(d,6)=1}\,|I'|/(2\varphi(d))+O_B((X/d)L^{-B}),
             &F=1,\quad d\le X^\tau,\\
 O_B((X/d)L^{-B}), &F=\mu,\lambda,\quad d\le X^\delta .
 \end{cases}                                                     \tag{1}
\]
若只做一个指定 h 的表，可取消 \(3\nmid n\)，首主项改为 \(1_{2\nmid d}|I'|/\varphi(d)\)，仅该向承诺真素×星为零。下文总用双向表，除 (1) 外不加 \(3\nmid n\)。这是**输入因数**测试；例如不能替换成 \(d\mid n+h\) 或任意非零剩余类。

令 \([T]^*_h=H^{-1}\sum_{n\in I}T(n)P^*(n+h)\)。沿用 [R91r-B](cycle-barrier.md) 的形状、测度 \(\nu_k=dx_1\cdots dx_{k-1}/(k!\prod x_i)\)、\(\nu=\sum_{k\ge1}\nu_k\)，素点 \(o=(1)\)。每层内对称形状 \(x(n)=(\log_n p:p\mid n)\) 只在方自由 n 读。对有限层的紧支连续测试 T 有
\[
    [\mu^2 T(x(n))]^*_h\longrightarrow\int(1+f)T\,d\nu,
 \quad f(o)=-1,\qquad \sup_{x\ne o}|f(x)|<.993554 .                \tag{2}
\]
此处 f 在 §2 给定；它对所有 R91r-B (1) 的低子积可积核（截点 \(\tau\)）给 \(\int fT\,d\nu=0\)。由 (2) 不能对任意可积核擅自传回整数；§5 另付真实端价。特别对一次折线 \(R_b(n)=\sum_{d\mid n}\mu(d)(b-\log_n d)_+\) 和广义权 \(C_j(n)=\sum_{d\mid n}\mu(d)(1-\log_n d)^j\)，
\[
 [R_b]^*_h=1+o(1)\quad(0<b\le.533),\qquad
 [C_j]^*_h=j-e_j+o(1),\qquad e_1=1,\quad
       e_j\sim c_*\, .467^j/j,\qquad .349388016517<c_*<.349388016518 . \tag{3}
\]
先固定参数令 X 趋无穷，再谈 j 极限。双形状表 \(1-f(x)f(y)\) 仍同时通过双端至少一侧低的全部可积测试，并给 \(ij-e_i e_j\)；**不把**该表的两个合数端宣称为整数上已实现。

## 2. 紧支撑的扰动，逐个钉死已选真素再消项

用 [R91r-B §2](cycle-barrier.md) 的 N 粒均匀单纯形 \(\xi\)，定义
\[
 E_{N,r}=\{\text{每粒}>\delta,\ \text{最大 r 粒和}<a\},\qquad
 s_{N,r}=\Pr(E_{N,r}),\qquad q_{N,r}(x)=g_{N,r}(x)
\]
其中 g 按前篇 (4) 之前的投箱、箱内均匀分裂定义，**增加每粒下界**。\(r=1,2\)。给定 \(z=-1,\ldots,-r\)（本稿 r 至多 2），\(F_{N,r,z}(x)=z^k q_{N,r}(x)\)。它们都是紧支：层 \(k\le N\)，每个 \(x_i>\delta\) 才可能非零。以下更强的**逐点**公式是关键。若已选向量 x 有 l 个正坐标，可为空，且 \(t=\sum x_i\le\tau\)，则
\[
 \mathcal H_F(x):=
 \sum_{k\ge1}\frac{1}{k!}\int_{\substack{y_i>0\\\sum y_i=1-t}}
    F(x,y)\frac{dy_1\cdots dy_{k-1}}{\prod y_i}=0 .                  \tag{4}
\]
k=1 的分母仍是 \(y_1=1-t\)。这里 x 并非概率向量，列表 \((x,y)\) 才是；否则只得几乎处处版本就不能代入指定的实际素因子。

直接展开多项式投箱，给已选各箱指定正载荷 \(n_1,\ldots,n_l\)，剩 \(v=N-\sum n_i\) 枚粒；给余 k 箱赋载荷 \(m_1+\cdots +m_k=v\)，各为正。投箱的单因子 \(x_i^{n_i}/n_i!\) 乘箱内切分密度 \((n_i-1)!/x_i^{n_i-1}\) 正好是 \(x_i/n_i\)，y 侧同理。故对 y 积分抵去 \(\prod y_i\)，切分内部与各箱和一起换为全部 v 粒坐标，Jacobian 为 1（每箱最后一粒用箱和减其余）；此时微粒事件完全不读余粒如何分箱。故在 \(N!z^l\prod x_i/n_i\) 乘同一体积之外，余系数是
\[
    \sum_{k=1}^v\frac{z^k}{k!}
       \sum_{\substack{m_1+\cdots +m_k=v\\m_i\ge1}}\frac1{\prod m_i}
      =[u^v] (1-u)^{-z}=\frac{z(z+1)\cdots(z+v-1)}{v!}.              \tag{5}
\]
余量至少 a，故有体积只能 \(v>r\)，系数为零。载荷 1 的箱为零维单纯形，不改变此论证。若 x 为空则无已选箱，同法证明。式 (4) 与 R91r-B (3) 的轮换法都可用；仅后者自动覆盖整体可积而单个子项未必可积的核。

记 \(K=14,M=768,\ s_N=s_{N,1},\ t_N=s_{N,2}\)，
\(B_9=218362331/(2\cdot1891607760),\ B_{10}=1589397/(2\cdot37531900)\)。设
\[
 \begin{split}
 C&=\frac{Ks_K+\sum_{N=9,10}B_N N(3-N)t_N}{M s_M},\\
 D&=s_K+2\sum_{N=9,10}B_N t_N-C s_M,\\
 f(x)&=\frac{\varepsilon(x)}D
       \left[q_{K,1}(x)+(4-2^k)\sum_{N=9,10}B_Nq_{N,2}(x)-C q_{M,1}(x)\right],
 \qquad \varepsilon(x)=(-1)^k .
 \end{split}                                                        \tag{6}
\]
于是 \(f(o)=-1\)，(4) 对 f 成立，另有
\[
                     \int \varepsilon f\,d\nu=0.                       \tag{7}
\]
事实上 \(\int q_{N,r}\,d\nu=N s_{N,r}\)，\(\int2^k q_{N,r}\,d\nu=N(N+1)s_{N,r}\)，用前篇 (4) 与排列的循环母函数即可。两者代回正是 C 的选取。由前篇 (7)，合数处 \(0\le (2^k-4)\sum B_N q_{N,2}(x)\le1\)；故 \(|f|\le(1+C)/D\) 在合数上成立。把 \(\xi_i=\delta+(1-N\delta)\xi'_i\) 代入前篇 (6) 的最大两粒容斥或最大一粒的普通容斥，再乘 \((1-N\delta)^{N-1}\)，得
\[
 .028842552992<C<.028842552993,\quad
 1.035517571390<D<1.035517571391,\quad
 .006446069658<1-(1+C)/D<.006446069659 .
\]

## 3. 从单纯形到每个 d：保留变动的 \(\log n\)

写 \(b(n)=\mu^2(n) f(x(n))\)（非方自由置零），则两向各自
\[
 \sum_{\substack{n\in I',\,d\mid n}} W(n+h)b(n)
       \ll_B (X/d)L^{-B}\quad(1\le d\le X^\tau),\qquad
 \sum_{n\in I'} W(n+h)\lambda(n)b(n)\ll_B XL^{-B}.                  \tag{8}
\]
注意非零时 \(P^-(n)>n^\delta>X^\delta\)，故 (8) 原式均自动带 \(3\nmid n\)，且第二式中 \(\lambda\) 可换 \(\mu\)。对 \(d\le X^\delta,\ d>1\) 的有号测试，扰动在其倍数上逐点为零。

**证明。** d 非方自由、有小素 \(\le X^\delta\)、或因数过多时第一式直接成立。否则将其 l 枚不同素数依任一固定顺序记入 x。写余商为 k 枚素数之积，\(1\le k\le M-l\)，按标号有序求和除 \(k!\)。仅需所有素数均 \(>X^\delta\)。先允许重合，误差至多 \(O_M(L (X/d) X^{-\delta})\)：若重合于 d 的素数，余商中需含这枚；否则余商含 \(>X^\delta\) 的平方底。一个余商最多 \(M!\) 种排列，且 \(W\ll L\)。第二式只取 d=1，在每层加 \((-1)^k\)。

**逐变量系数的变差。** 把每个 \(q_{N,r}\) 按载荷展开，固定箱内的相对切分比例（均匀 simplex 先取样后缩放）。其分布不依赖箱质量。保持所有素因子或连续变量不变，只让一枚素数 q 变动。所有形状分量的分子是常数或 \(\log q\)，共同分母为 \(\log n=\log(\text{其余积})+\log q\)。故固定相对切分下的每条事件约束乘上分母，成为 \(\log q\) 的线性不等式；共同截集是区间，端点严格性无妨。投箱概率因子是有限个取值 \([0,1]\) 单调函数的乘积再乘常数，故每一变量的总变差有仅依赖 M 的上界，平均后仍然成立。包括 k=1 和带有原子箱的情况。这一步避免了在固定 d 下把零测切口凭感觉忽略。

先留最后一枚 q 用 [R89c (2)](../../round89/literature/riesz-realization.md)。固定其余积 A，\(X/A\gg X^\delta\) 才有贡献，\(P^-(A)>X^\delta>w\)（空积亦可）；在所有子区间中用
\[
 \sum_{q\ {\rm prime}} W(Aq+h)
    =\mathfrak S\int\frac{dq}{\log q}
                 +O_{\delta,B'}((X/A)L^{-B'}).
\]
这是素数 BV 在真长度 \(X/A\) 上筛输出至 w，再用 PNT；[R89b §1](../../round89/literature/nested.md) 的固定起阶使筛模 \(X^{o(1)}\)，局部乘积截尾 \(O(1/w)\)。按上段分部可插入 f。其后其余变量依次只用普通 PNT 分部，已有的连续变量按 Fubini 固定；所有误差合计 \(O_{B,\delta,M}((X/d)L^{-B})\)，因为每一其余因子在 \([X^\delta,3X]\) 的真素倒数和或积分 \(\int dt/(t\log t)\) 都是 \(O_\delta(1)\)。上限 M 很大但**固定**。

设连续变量为 \(p_1,\ldots,p_k,\ v=d\prod_i p_i,\ y_i=\log p_i/\log v\)，d 上的 x 也以 v 归一。则
\[
 \prod_{i=1}^k\frac{dp_i}{\log p_i}
       =\frac{dv}{d\log v}\,\frac{dy_1\cdots dy_{k-1}}{\prod y_i},
       \qquad y_k=1-\frac{\log d}{\log v}-\sum_{i<k}y_i .            \tag{9}
\]
右边首分母是整数 d 乘 \(\log v\)。由先取各 \(\log p_i\)，再用 \(\log v=\log d+\sum_i\log p_i\) 替代最后一列，余列缩放贡献 \((\log v)^{k-1}\)。原先 \(p_i>X^\delta\) 限制在 f 非零时自动满足。故第一主项是
\(\mathfrak S\int_{I'}\mathcal H_f(x(v))\,dv/(d\log v)\)；
每个 v 都有 \(\sum x_i\le\tau\)，由 (4) 恒零。第二主项同理是
\(\mathfrak S\int_{I'}dv/\log v\int\varepsilon f\,d\nu=0\)，由 (7)。若偷换成 \(\log X\)，这一逐点消项就不能直接给任意对数精度。

## 4. 共同布尔表与强制小因子试验

对每一对 \(j=6t\pm1,\ n=6t\mp1\) 都取边际
\[
                 p_j^*=\frac{W(j)}{\log j}(1+b(n)).
\]
在 I 及其固定宽邻域取，区间外不需要的 j 置零。其余同余类边际为零。边际在 \([0,O(1/u)]\)，所以两者之和小于 1。各对独立取均匀随机数，左点在数值低于其边际时选，右点在数值高于一减其边际时选。每对至多一个，且所有距离 2 的可能输出对都在同一对；真素 n 处 \(b(n)=-1\)，另一个相邻方向必遇 3 的倍数。因此所述两种乘积严格为零。对 \(3\nmid n,\ j=n+h\)，若 \(W(j)>0\)，就必有 n 是 j 的对应伙伴，故期望正是 \(W(j)(1+b(n))\)（已乘输出对数）。单方向表直接用 \(n=j-h\)，抽样仍以同一对为单位。

未变形的 W 项沿 [R89b §2](../../round89/literature/nested.md) 及 [R88d §3](../../round88/literature/compensated-shadow.md) 的第一步：在 \(d\mid n\) 中取 \(n=dv\)；偶 d 无行，奇 d 上筛 \(dv+h\) 时每个奇 \(p\le w,\ p\nmid d\) 剔一单位类，奇类另付 2。无号期望为 \(|I'|/\varphi(d)\) 到 \(O_B((X/d)L^{-B})\)，因为 \(p\mid d,\ p>w\) 只差 \(O(L/w)\)，截断模 \(X^{o(1)}\)，\(X/d\ge X^{1-\tau}\)。有号 \(\lambda\) 用 [R3 无中心 BV (2)](../../round03/literature/liouville-short-divisor-barrier.md) 在 v 的真尺度；正负截断差用无号价。同样适用 d 到 \(3X^\tau\)。对 \(\mu\) 及 \(d\le3X^\delta\)，非方自由 d 自动零；其余写 \(\mu(n)=\lambda(n)\sum_{r^2\mid n}\mu(r)\)，在 \(r\le X^{1/10}\) 用前述 \(\lambda\) 价于 \([d,r^2]\)，因 \(d\sum_{r\ge1}1/[d,r^2]=\zeta(2)\prod_{p\mid d}(1+1/p-1/p^2)\ll L\)（d 方自由）；更大 r 总费 \(O(XL X^{-1/10})\) 够用。加 \(3\nmid n\) 即减去 \([d,3]\) 行。合并 (8) 给 (1) 的期望。各项随机波动按对合并后 Hoeffding，所有整数端点、d、h 与三种测试同时 \(O(L^{3/2}\sqrt{X/d})\)，概率趋 1；这比任意指定对数误差小。总误差按 d 求和至相应上限仍有任意对数省。

**边界。** u 只决定假输出的预筛深度，不能拿它当有号 d 的上限；后者是固定的 \(X^\delta\)。另一方面输出真素性、输出因数的整张身份或乘法 Sidon 条件并不成立或不由这里保证。无号 .533 与有号 .000001 不足以套要求无号 \(\nu<1\) 全域的定理。对 \(3\mid n\) 未承诺双向逐模转移。

## 5. 真实低素尾、全收集矩与精确常数

在有限层紧盒内所有坐标有固定正下界且无重素。用 [R89c (2)](../../round89/literature/riesz-realization.md) 留一枚真素轴，再按 §3 同法将剩余变量化积分，或在紧盒按连续函数逼近。f 的不连续集至多为有限个超平面截口的并：固定载荷，箱内随机切分时，等号事件若涉及非恒定的某箱比例，则为零测（即使两粒恰为同箱仅有的两粒，其和是恒定，按下种情形）；若只涉及整箱质量则落在这些超平面。k=1 点层单算。故有界连续权及乘 f 均可用。除去输出对数 \(1/\log(n+h)=(1+O(1/L))/L\)，还原 (2) 的期望。

**低端绝对质量。** 固定 \(0<\alpha\le b\le.533\)。对任意 \(\eta>0,\ z>1\) 满足 \(\sqrt2 z+\eta<3/2\)，有
\[
   H^{-1}\sum_I z^{\omega(n)}
    (L/\log P^-(n))^\eta |R_b(n)|\,p^*_{n+h}\ll_{\alpha,\eta,z}1.       \tag{10}
\]
这里 \(3\mid n\) 也纳入。按 [R91r-A §1](shape.md)、[R90r-C §§2–3](../../round90/repository/fractional.md) 的**单整数配真素绝对上价**，用 \(p_j^*\ll u^{-1}1_{P^-(j)>w}\)。仅需改最后上筛：固定小记录与 \(D_0=b_0 d_0\le X^{.533+2\kappa+o(1)}\) 时，取 \(n=D_0v\)，\(X/D_0\gg X^{.46}\)。仍筛 n 未占奇素到该稿本层 \(Y_j\)，而 \(D_0v+h\) 筛到 w 而不是 \(X^{.001}\)，最终 \(w<X^{.001}\)；两轴根不同时付两根。若 \(D_0\) 偶则无行。对奇 \(D_0\)，原 [R90r-B §3 (7)–(8)](../../round90/repository/raw-records.md) 的上界只由 \(1/L\) 换成 \(O(1/\log w)\)，再乘 \(1/u\) 恰是 \(O(1/L)\)；两根上筛的截度 \(2(24+i)\) 追加模 \(\le X^{.100}\)，故 \(X^{.46}\) 仍够。对数小格及 \(\log d_0\le.533L+O(1)\) 的调和测度代换不变（在 \(Y_j\) 标度上将长度上限 .52 改 .54）；全线平方及负矩价不变。这里**不涉及** R90r-C 双整数的 Kloosterman 幂域。故 (10) 成立；这也给 \(3\mid n\) 总贡献 \(O(L^{-\eta})\)，不能直接对这一部分套共同表的 \(d\mid n\) 公式。

由 (10)，先限 \(\omega\le k_0\) 且 \(P^-(n)>X^\epsilon\)，重复素用大平方删除，再取 \(k_0\to\infty,\epsilon\downarrow0\)，两项余价 \(O(z^{-k_0}+\epsilon^\eta)\)。普通绝对价及积分同样有界（同法省去第二根）。故 \(\mathbb E[R_b]^*\to\int(1+f)R_b\,d\nu=1\)：扰动项由前篇消项，普通项由 \(\sum_{d\mid n}\mu(d)(b-\log_n d)_+\) 的普通均值或 [R90r-C (8)](../../round90/repository/fractional.md)，普通取整 \(O(X^{.533})\)。对 \(C_j\)，任意整数上 \(C_j\le j\log_n P^-(n)\)，且 \(\omega(n)>j\) 时为零，见 [LD16 §1](../long-divisors/coupon.md)。因此固定 j 的低端用 [R89c §3 (3)](../../round89/literature/riesz-realization.md) 的末素轴即可：先删 \(n/\operatorname{rad}n>X^{1/4}\) 的大平方行，固定 \(2\le k\le j\) 时至少一个未入额外重数的大素 s 满足 \(s\ge X^{1/(2k)}\)，否则额外重数与其根共至多 \(X^{1/2}\)，其余严格不足 \(X^{1/2}\)。最小素 \(p\le X^\epsilon\) 与 s 不同。每个其余素按一切重数求倒数和 \(\sum_{r\ge1}q^{-r}=1/(q-1)\)；故小素代价至多
\[
 O_j\left(\sum_{p\le X^\epsilon}\frac{\log p}{L(p-1)}
  \Big(1+\sum_{p\le q\le 3X}\frac1{q-1}\Big)^{k-2}\right)
 \ll_j \epsilon(1+|\log\epsilon|^{k-2})
\]
（p,q 为素数，按 \(\log p/L\) 二进分带）。k=1 的素幂直接删。无小素的重复行同前。这些论证先在期望；固定有限多测试用前述独立对集中，平方幅度和 \(O(\sum_I\tau(n)^2)\ll XL^3\)。紧盒用有理端点及对角选择，j 取可数族；所有固定 b 也可共用，实现时以 \(L^{-6}\) 网对星价减期望集中，再用 \(\sum_I\tau(n)/H\ll L^3\) 插值。故有共同表给 (1)–(3)。

最后按 [R91r-C (2)–(6)](coupon-barrier.md) 在有最小粒限制的事件上**不改**插入次序，记 \(\ell_j\) 为 j 次按粒质量抽中不同粒的数。对 f 取负矩得
\[
 D e_j=
 \Pr(E_{K,1},\ell_j=1)-C\Pr(E_{M,1},\ell_j=1)
       +2\sum_{N=9,10} B_N\Pr(E_{N,2},\ell_j\le2).
\]
首项与第二项分别按一粒端点，各给
\(N d_{N,1}(a) a^{j+1}/j\) 的等价式，其中
\[
 d_{N,1}(a)=(N-1)\sum_{i=0}^{N-1}(-1)^i\binom{N-1}i
       [1-a-(N-1)\delta-i(a-\delta)]_+^{N-2}
\]
是给定某一粒在 a 左端的未归一化密度，直接平移后容斥。第三项中每个 N 的概率相应为
\(\binom N2(1-N\delta)^{N-2}d_N((a-2\delta)/(1-N\delta))a^{j+1}/j\) 的等价式，\(d_N\) 如前篇 (7)；Jacobian 使指数少一次。这给正的 \(c_*\)。运行 py -3 -B boolean_barrier.py 精确有理核 C、D、余宽、首项常数，及 \(v=1,\dots,26\) 和四种 z 下 (5) 的 104 个有限比较。脚本同时给 \(\delta=10^{-8}\) 例，其合数余宽 \(>.01892\)。数值验证不替代 (4)、BV 或布尔表存在性证明。
