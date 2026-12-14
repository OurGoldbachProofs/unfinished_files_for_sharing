# R89c · 同一布尔表上的完整平方截断轮廓；乘法碰撞的定量分离

**结果。** [LD12 §6](../long-divisors/riesz.md) 的抽象轮廓能在整数上实现。固定输入的素因子全部取**真素数**，输出用一张 0/1 表同时接 \(n-2,n+2\)，所有平方截断的线性总量都对，即使没有任何一次孪生命中。绝对高层及小素端都实付，非假定交换极限。另一方面，这一表在正半素输入上必有 \(\gg X^2/(uL^7)\) 个四点等积碰撞，远强于 [R4 (2)](../../round04/literature/multiplicative-sidon-row-bridge.md) 的抽样界；§5 给任意粗输出集合的版本。真素输出没有任何这种碰撞。**这是真假表分离与替换障碍，不是 V 或 R 的真上界。**

## 1. 共同表与结论

\(I=(X,2X], L=\log X,\ell=\log L,\ H=\mathfrak S X/L^2,\ \mathfrak S=2\prod_{p>2}(1-1/(p-1)^2)\)，\(P=1_{\mathbb P}\)，\(h=\pm2\)。真价 \([g]=H^{-1}\sum_{n\in I}g(n)P(n+h)\)，星价 \([g]^*\) **只**将输出的 \(P\) 改成 \(P^*\)。\(\omega\) 数不同素数，\(\Omega\) 数重数，\(\lambda=(-1)^\Omega\)。用 [R89b §1](nested.md)
\[
 u=\ell/\sqrt{\log\ell},\ Y=X^{1/u},\ Z=Y^{1/3},\ J_w(t)=1_{\{P^-(t)>w\}},
 \quad V(w)=\prod_{p\le w}(1-1/p),\ W_w=J_w/V(w).
\]
\(w=Y\) 或 \(Y^4\) 各有表。写 \(c=V(Y)/(V(Z)-V(Y))\to1/2,\ r=(1+c)J_Y-cJ_Z\)，固定 \(-1\le\theta\le1\)。对每一对 \(j,j'\) 即 \(6i-1,6i+1\)，输出 j 的边际为
\[
 t(j)=W_w(j)\{1+\theta\lambda(j')r(j')\}/\log j .
\]
只需覆盖 I 平移两端及对应伙伴；其余位置置零。边际非负且 \(O(1/u)\)；各对独立均匀抽一个数 U，左点在 \(U<t_{\rm left}\) 时取 1，右点在 \(U>1-t_{\rm right}\) 时取 1。故无两个相差 2 的星点。对 \(3\nmid n\)，在 \(j=n+h\) 上若 \(W_w(j)>0\)，则 \(j'=n\)。因此 \(\theta=1\) 时甚至**真素输入、星表输出**的交集也空。不可据此把 [R89b (2)](nested.md) 中包含 \(3\mid n\) 的全标签有号公式同时授予两向；对一个指定 h 则可改用 \(j'=j-h\) 的边际，以下证明同样成立。

对 \(0<\alpha\le a\le1/2\) 记 \(f_a(t)=(1-t/a)_+^2,\ F_a(n)=\sum_{d\mid n}\mu(d)f_a(\log_n d)\)，
\(D_{a,k}(x)=\sum_{S\subset[k]}(-1)^{|S|}f_a(\sum_{i\in S}x_i)\)，
\(d\nu_k=dx_1\cdots dx_{k-1}/(k!\prod_i x_i)\) 在开单纯形上，\(k=1\) 为单位点。存在**同一**表序列，对两向与任一固定 \(\alpha>0\)，每个 \(\sigma=\pm1\)，
\[
 \sup_{\alpha\le a\le1/2}\sum_{k\ge1}
 \left|[1_{\omega=k}(\sigma F_a)_+]^*
 -(1+\theta(-1)^k)\int(\sigma D_{a,k})_+d\nu_k\right|=o(1),\qquad
 \sup_a[1_{\mu^2=0}|F_a|]^*=o(1).                                      \tag{1}
\]
并保留任意固定 k、远离坐标面的普通盒（边界零测，按无序对称计数）及其连续有界权。这里并未给无权无限质量的全单纯形指定概率。

## 2. 固定层内部的真素输入

先限 \(k\) 固定、每个 \(x_i=\log_n p_i\ge\epsilon>0\)、方自由。此时 \(r(n)=1\)，\(\lambda(n)=(-1)^k\)。将一个标号素数留作变量 q，其他 \(k-1\) 枚乘积记 M。固定 M 后 \(R=X/M\gg X^\epsilon\)。任一 \(q\in I/M\) 子区间 \(\mathcal J\)，
\[
 \sum_{q\in\mathcal J}P(q)W_w(Mq+h)=
 \mathfrak S(1+O_k(X^{-\epsilon}+L/w))\sum_{q\in\mathcal J}P(q)
   +O_{\epsilon,B}(RL^{-B}) .                                           \tag{2}
\]
确实用 [R89b §1](nested.md)：截断阶 \(\lfloor\ell/(\log\ell)^{3/4}\rfloor\) 的模上界 \(w^{4r_0+4}=X^{o(1)}\)，任意固定 \(\epsilon\) 最终都在素数 BV 允许范围，且局部因子 \(p\mid M,p\le w\) 为空。各坐标盒对给定其他素数只截 q 一个区间；排除重复 q 的开销按大平方因子整体删除即可。由 Mertens，\(\sum_M 1/M\ll_{k,\epsilon}1\)（按标号多重计亦然）。故除去 \(1/\log(n+h)=(1+O(1/L))/L\)，(2) 将星期望转回 \( (L/X)\sum g(n)\) 的普通价乘 \(1+\theta(-1)^k\)。再除 \(k!\)、用 [LD12 §3](../long-divisors/riesz.md) 的普通单纯形积分，即得固定盒。有限网格上下逼近连续函数，\((\sigma D_{a,k})_+\) 在固定层对 a 的 Lipschitz 常数只依赖 \(\alpha,k\)，故主张在内区一致。k=1 直接取 M=1。

## 3. 真的小素和任意高层，不能省略

此处可能 \(3\mid n\)，只用 \(0\le t(n+h)\ll u^{-1}J_w(n+h)\)。在 [LD12 §2](../long-divisors/riesz.md) 的证明中复用整数分组与三阶差，不将星表当素数筛。给出需要改动的最后一个素数轴的全部价格：

固定 \(M=n/s\)，其中 s 为未定素数，\(R=X/M\ge X^{\alpha/(2k)}/2\)，\(k=\omega(n)\ll L/\ell\)，故 \(R\to\infty\) 一致。M 偶时无贡献。M 奇时，令 \(T=R^{1/1024}\)，筛 s 至 T，筛 \(Ms+h\) 至 \(\min(w,T)\)。按 [LD2 §4](../../round86/long-divisors/rough.md) 的上筛（超过 w 后只保留一个坏根，常数及展开余不增），
\[
 \sum_{R<s\le2R}P(s)t(Ms+h)
 \ll u^{-1}\left(\frac{kR}{\log T\log\min(w,T)}+R^{268/1024}\right)
 \ll_\alpha k^3 R/L^2.                                                \tag{3}
\]
局部共因子损耗 \(\prod_{p\mid M,p>2}(p-1)/(p-2)\ll k\)，第二步用 \(1/\log T\ll_\alpha k/L\)，\(1/\log\min(w,T)\ll_\alpha\max(k,u)/L\)，且取整余可吸收到前项。s 本身超过 T。(3) 恰是 LD12 (3) 的价格，并非直接拿真素界控制假星。

为说明未丢逃逸项，\(v=n/\operatorname{rad}(n)>X^{\alpha/8}\) 以大平方、\(|F_a|\le\tau\) 及 \(\sum\tau^2\ll XL^3\) 删除。余者在 \(k\ge\lceil24/\alpha\rceil+3\) 时，用三枚最小不同素 \(p_1,p_2,p_3\) 配成八项，记 \(y_i=\log p_i/L\)。三阶差 \(O_\alpha(y_1y_2)\)，只存于 LD12 (2) 的宽 \(O(y_3)\) 窗，强迫两边各有未入 v 的大素 \(r',s\ge X^{\alpha/(2k)}\)。\(\sum_v1/v\le k,\ \sum_{r'}1/r'\ll_\alpha k y_3\)，末 s 用 (3)。未指定的 \(k-5\) 枚有两侧选择，谐和价不超过 \(2^{k-5}(\log(1/y_3)+C)^{k-5}/(k-5)!\)。按 \(e^{-j-1}<y_3\le e^{-j}\) 分箱，前三素带权倒数价 \(O(e^{-3j})\)。合得
\[
 \limsup_X\sup_a\mathbb E[1_{\omega\ge K}|F_a|]^*
      \ll_\alpha K^5(2/3)^K .
\]
固定 \(k\ge2\) 的最小素 \(\le X^\epsilon\) 用一次差 \(O_{\alpha,k}(y_1)\)，余素仍有可选的大 s，按同一估计及 LD12 (5)，代价 \(O_{\alpha,k}(\epsilon(1+|\log\epsilon|^{k-2}))\)。无小素的重复因子用大平方删除，k=1 的高素幂可直接删除。故 §2 足以推出 (1) 的期望版本；普通积分的相同绝对控制已由 LD12 给出。

## 4. 取同一表，读出判据

在 a 的 \(L^{-6}\) 网格上，对 k 到 \(2L\)、两个方向、正负部、额外的重复指示分别作 Hoeffding。按对合并后平方幅度和 \(O(\sum_n\tau(n)^2)=O(XL^3)\)，所以偏差同时 \(\le X^{3/4}\) 的概率趋一；合计仍 \(o(H)\)。对任意 a 可用 \(\operatorname{Lip}_a F_a(n)\ll_\alpha\tau(n)\) 和 \(\sum\tau/H\ll L^3\) 插值，层绝对值求和只计每个 n 一次。各固定盒可先取有理端点可数族再作对角选取，\(\alpha\downarrow0\) 同理。以下有界的额外测试亦同时集中。

用 LD12 (7)–(8) 的 \(G_a(1)=2/a,\ G_a(-1)=0\)，有
\[
 [F_a]^*=2/a+o(1),\quad B^*=[P]^*=1-\theta+o(1),\quad
 V^*=[1_{\mu^2=1,\Omega\in\{2,3\}}F_{1/2}]^*
      =2(1+\theta)+(1-\theta)(4\log2-\pi^2/6)+o(1).
\]
尤其 \(\theta=1\) 给 \(B^*=0\) 精确，\(V^*\to4\)。[LD13 (4)](../../round90/long-divisors/prices.md) 的真充分门为 \(\liminf V<3.79095\)，星表的奇高层反而趋零；这些线性总价及逐层粗上价本身不能给出所需 V 上界。取 [R89b §3](nested.md) 的正半素 \(F^+=f'+P\)，\(C_F=1+m_*=.78736451013754\ldots\)，则 \([F^+]^*\to(1+\theta)C_F,\ R^*=[f']^*-m_*\to\theta(2+m_*)\)。这是**模型极限**，不是说真轴也取这些值。

## 5. 可定量分离，但没有免费的正收益

令 \(\mathcal A\subset I+h\) 只含 \(P^-(j)>w\) 的整数，\(w=Y\) 或 \(Y^4\)。设 N 是其中合数的个数，\(C_4(\mathcal A)\) 为四个**不同**整数有一种两两等积配对的无序四元组数。则存在绝对常数使
\[
 K\ll X/(w\log w)+X^{3/4},\qquad
 C_4(\mathcal A)\gg (N-K)_+^4\,\log w/X^2.                             \tag{4}
\]
证明：每个合数只选 \(j=p m,\ p=P^-(j)\) 一条边；按 \(D\le p<2D\) 二进箱，记两侧 p、m 的实际顶点数为 t、s，边数为 e。因为 m 也没有小于 D 的素因子，
\(t\ll D/\log D,\ s\ll X/(D\log D)\)。后式可对 \(m\le3X/D\) 用 LD2 §4 一根上筛至 \(D^{1/1024}\)；\(D\le\sqrt{2X+2}\) 足以吸收取整余。稀箱 \(e<4(s+t\sqrt s)\) 合计至多 K，按两端几何和即得 (4) 的 K 界。
在余箱，\(\sum_m\binom{\deg(m)}2\ge e^2/(4s)\ge4t^2\)。把这些对按两素顶点分组，再用 Cauchy，矩形至少 \(\gg e^4/(st)^2\gg e^4(\log D)^4/X^2\)。由唯一选边，矩形的四个整数互不相同，每个四整数集合至多给一个这样的矩形，也不跨箱复用。最后
\[
 (N-K)_+^4\le \Big(\sum_{\rm dense}e^4(\log D)^4\Big)
              \Big(\sum_{D\ge w/2}(\log D)^{-4/3}\Big)^3
      \ll (\log w)^{-1}\sum_{\rm dense}e^4(\log D)^4
\]
（二进 D）。这证明 (4)，不损失 R4 式中的第三次 \(X/w\)。

应用一：在 \(\theta=1\) 星表中，每一方向限 \(F^+(n)>0\) 或仅限半素的一块固定正体积盒，星命中 \(\gg H\)。其中真素输出的期望 \(O(H/u)\)，因为真命中这一粗盒的数为 \(O(H)\)（如 LD12 (6) 对该盒，或直接两根筛），而每一边际 \(O(1/u)\)。再作 Markov，可兼取真输出在星命中内只有 \(o(H)\)。故这处 \(N\gg H\)，由 (4) 至少 \(\gg X^2/(uL^7)\) 个真整数碰撞。相反，素数集合由唯一分解没有一个碰撞。

应用二：对任意非负 \(0\le g\le1\)，记 \(\mathcal U=\{j\in I+h:P^-(j)>w\}\)。若 \(\delta>0\)，则
\[
 0\le\sup_{\mathcal A\subseteq\mathcal U}
 \left\{\sum_{j\in\mathcal A}g(j-h)-\delta C_4(\mathcal A)\right\}
 -H[g]\ \ll K+(X^2/(\delta\log w))^{1/3}.                               \tag{5}
\]
下界取真素，右端为 \(N-c\delta(N-K)_+^4\log w/X^2\) 的初等极大值界。因此只要 \(\delta X/(uL^5)\to\infty\)，(5) 的误差就为 \(o(H)\)，可取 \(g=F^+\) 或 V 的二、三素非负权（单权至多 1）。这是一个允许很小惩罚系数的变分接口；优化若仍把真素当作任取的零碰撞集合，**不会**自动给出任何优于原目标的上界。若再把高层、另一种删法或相同的 \(R\) 相加，会双计。

## 6. 有限复演

运行 py -3 -B riesz_realization_check.py。固定 \(X=2^{22}, Y=w=5,Z=1,\theta=1\)（小尺度演示，非渐近参数倒推），统一随机种子。实际真素输入，分别检查两向无星真素交、层和、每个矩形的代表例四整数不同且等积。两向 \(h=-2,+2\) 的正半素星样本合数边数 50006、50165；同素因子二进箱内矩形数 47152、49530。浮点平方截断只用于代数诊断，不用于证明 (1) 或真价格。
