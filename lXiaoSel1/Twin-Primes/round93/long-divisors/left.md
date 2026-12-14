# R93 LD25 · 一阶左侧：真素与真移位，两端重复素的联合定价和符号相图

**口径。** [LD24](square.md) 的 \(I,h=\pm2,L=\log X,\ell=\log L,\mathfrak S,H,\langle\ ,\ \rangle,[\,]_h\)，\(B=[P]_h\)；换向 h 或平移 I 的有界端点误差均可略。两端始终是**同一行** \(n,n+h\)，不舍重素。绝对价只需经典 BV 和 [LD21](../../round92/long-divisors/edge.md) 的上筛；有号价另按规定处引 [LD19](../../round92/long-divisors/complement.md)、LD24。未判优先，非孪生结论。

## 1. 一次读清相图

令 \(0\le k,j\le1,\ a=1-k,\ b=1-j\)。允许依 X 变化。定义
\[
 C_k(n)=\sum_{d\mid n}\mu(d)(1-\log_n d)^k,\qquad 0^0:=0
\]
（在此截断中按 \(k\downarrow0\)），故 \(C_0=-\mu\)，\(C_1=\Lambda/\log n\)，\(n>1\)。本区间上 \(|C_k|\le1,\ C_k=(-1)^{\omega-1}|C_k|\)，\(\omega\) 数不同素。§2 定义连续且严格正的常数 \(A_k,D_{k,j}\)，满足
\(D_{k,1}=A_k,\ A_1=1,\ D_{k,j}=D_{j,k}\)。有**一致**的
\[
 \begin{split}
 [|C_k|]_h &= B-1+L^a A_k + O(L^a \epsilon_a),\\
 \langle |C_k|,|C_j|\rangle &= B-1+L^{a+b}D_{k,j}
                         +O(L^{a+b}(\epsilon_a+\epsilon_b)),\\
 \langle C_k,|C_j|\rangle &=[C_k]_h+[|C_j|]_{-h}-B
                         +O(L^{a+b}(\epsilon_a+\epsilon_b)),\\
 \epsilon_a &= L^{-1}+L^{-a}(a+\ell^a-1)
             \ll(1+\log\ell)/\ell.                                  \tag{1}
 \end{split}
\]
反向同理，最后一式的上界由 \(\ell^a-1\le a(\log\ell)\ell^a\) 得到。式中刻意保留了 \(B\)；例如 \(a\ell,b\ell\to c,d\) 有限时双绝对价是 \(B-1+e^{c+d}+o(1)\)。在此窄带无权省去 B。

对任意固定 \(0<\delta<1/4\)，有
\[
 \begin{split}
 |[C_k]_h|&\ll_\delta L^{(1/2+\delta)a},\\
 |\langle C_k,C_j\rangle|&\ll_\delta
       L^{\max(a,b)+2\delta\min(a,b)},\\
 \max(a,b)\ell\to\infty&\quad\Longrightarrow\quad
                  \langle C_k,C_j\rangle=o(L^{a+b}) .                \tag{2}
 \end{split}
\]
最后一行**不要求**两参数都离开窄带，不是直接套第二行。特别，若 \(a\ell\to\infty,\ b\ell\to d\in[0,\infty]\)，则按质量
\(|C_k(n) C_j(n+h)|\) 的符号比例为
\[
 \boxed{\quad
  \frac{\langle(\sigma C_k)_+,(\tau C_j)_+\rangle}
       {\langle |C_k|,|C_j|\rangle}
           \longrightarrow \frac{1+\tau e^{-d}}4,\quad
      \sigma,\tau\in\{\pm1\}.\quad}                                   \tag{3}
\]
故有一端远离窄带时，积号已平分；两端均远离时，四象限均为 \(1/4\)。若只读一端 \(a\ell\to\infty\)，另一端取真素指示 P，则两号各占 \(1/2+o(1)\)。这是权重下的频率，不是每一固定素因子数层的未加权频率。\(k=j=0\) 退回两端方自由的情形，主结论针对从这里一直移动至临界带时的统一误差。

## 2. 正核，原生 Euler 常数

沿 LD24 写 \(J_t,K_t\)。对 \(0<k<1\)，在 \((0,\infty]\) 取正测度
\[
 d\nu_k(t)=\frac{k}{\Gamma(1-k)}\,\frac{dt}{t^{1+k}},
 \qquad d\nu_0=\delta_\infty .
\]
则 \(C_k=-\int J_t\,d\nu_k,\ |C_k|=\int K_t\,d\nu_k\)。对 \(k>0\) 是将分部所得 \(y^k=\int(1-e^{-ty})\,d\nu_k\) 用于 \(y=1-\log_n d\)；常数在所有 d 上相消，按素展开有号部分。\(J_\infty=\mu\)。因 \(K_t\le1-e^{-t}\)，得 §1 逐点断言；\(k=1\) 直接验证。

先冻结 \(s=t/L\) 作 \(K_t\) 的比较，写
\[
 \Phi_s(n)=\prod_{p^m\Vert n}(1-p^{-s}) p^{-(m-1)s}.
\]
在 \(s=\infty\) 按极限取 \(\mu^2\)。令 \(z_p(s)=p^{-s},\ H_p(s)=(1-z_p(s))/(p-z_p(s))\)；
\[
 \begin{split}
 G(s)&=\prod_{p>2}\big(1-1/(p-1)+H_p(s)\big),\\
 F(s,v)&=Q_2(s,v)\prod_{p>2}\left(1-\frac2p+
              \frac{p-1}{p}\{H_p(s)+H_p(v)\}\right),\\
 Q_2(s,v)&=\frac12+\frac{(1-z_2(s))(1-z_2(v))}4
                \left(\frac{z_2(s)}{2-z_2(s)}
                     +\frac{z_2(v)}{2-z_2(v)}\right).
 \end{split}                                                         \tag{4}
\]
**这是新的 F，不是 LD20 的无空位乘积。** 真素另一轴时，n 在奇 p 处恰有 \(m\ge1\) 次的局部概率为 \(p^{-m}\)，在 2 处恒奇。两个整数轴时，奇 p 处两端至多一端可整除，恰 m 次的是 \((1-1/p)p^{-m}\)；2 处要么都奇，要么一端恰一次，另一端恰 \(m\ge2\) 次，后一种指定顺序密度为 \(2^{-m-1}\)。求和即得 (4)。例如 \(G(\infty)=\prod_{p>2}(1-1/(p(p-1)))\)，\(Q_2(\infty,\infty)=1/2\)。

以下一致于正实参数直至 \(\infty\)，写 \(s_*=s\wedge1\)：
\[
 \begin{split}
 G(s)&\asymp s_*,\qquad F(s,v)\asymp s_*v_*,\\
 G(s)&=\mathfrak S s(1+O(s)),\qquad
 F(s,v)=sG(v)(1+O(s))\quad(0<s\le1).                                 \tag{5}
 \end{split}
\]
事实上在 \(G\zeta(1+s)\)、\(F\zeta(1+s)\zeta(1+v)\) 中，每个奇 p 的因子均为 \(1+O(p^{-2})\)，一阶导数 \(O((\log p)/p^2)\) 一致，因 \(H_p(s)=(1-z_p(s))/p+O(p^{-2})\) 且余项逐 z 微分后仍为 \(O(p^{-2})\)。正因子低端逐项代入，得到前一积在 \(s=0\) 等于 \(\mathfrak S\)，后一积在 \(s=0\) 等于 \(G(v)\zeta(1+v)\)，这是因为奇 p 的原因子为 \((1-1/p)(1-1/(p-1)+H_p(v))\)，2 处 \(1/2\) 恰抵 \(\zeta(1+s)\) 中该因子。零端用 \(1/\zeta(1+s)=s(1+O(s))\)。另有
\(|s\partial_s\log G|+|s\partial_s\log F|\ll1\)，由上述界及 \(s\sum_p(\log p)p^{-1-s}\ll1\)（PNT 分部）即得。

定义
\[
 A_k=\mathfrak S^{-1}\int G(s)d\nu_k(s),\qquad
 D_{k,j}=\mathfrak S^{-1}\iint F(s,v)d\nu_k(s)d\nu_j(v)\quad(k,j<1).
\]
因为 \(s_*d\nu_k(s)\) 质量恰为 \(1/\Gamma(2-k)\)，在 k 趋0、1时分别弱趋 \(\delta_\infty,\delta_0\)，(5) 说明这两个常数连续延至闭区间并一致离开0，端点值如 §1（正紧化区间上的 \(F/(s_*v_*)\) 在两个端点都取连续延拓）。

## 3. 足够大的双参数：实幂修正与有号消去

对任意 \(N>0\)，先取 \(T=C_N\ell\) 的常数足够大。一致于 \(t,u\ge T\)，含 \(\infty\)，有
\[
 \begin{split}
 [K_t]_h&=\frac{L}{\mathfrak S}G(t/L)(1+O(1/L))+O_N(L^{-N}),\\
 \langle K_t,K_u\rangle&=\frac{L^2}{\mathfrak S}F(t/L,u/L)(1+O(1/L))
                                    +O_N(L^{-N}),\\
 \langle J_t,K_u\rangle&\ll_N L^{-N}.                                \tag{6}
 \end{split}
\]
最后一式不能把第二核换成 \(J_u\)。取 \(t=u=\infty\) 时仅为 \(\mu,\mu^2\) 的消去。

证明。**展开时不必真的冻结**。令 \(s=t/\log n\)，有
\[
 K_t(n)=\Phi_s(n)=\sum_{d\mid n} h_s(d),\quad h_s=\mu*\Phi_s,\quad
 h_s(p)=-z_p,\qquad h_s(p^m)=-(1-z_p)^2 z_p^{m-2}\quad(m\ge2).
\]
\(J_t\) 则用 \(q\mid n\) 的展开 \(\sum q^{-s}\mu(n/q)\)。令 \(s_0=t/(L+2)\)，令乘法上包 \(V(p)=p^{-s_0},V(p^m)=p^{-s_0(m-2)}\ (m\ge2)\)，覆盖两种展开中单个系数的绝对值。取 \(\lambda=\min(s_0/2,1/8)\)。由 Euler 展开
\[
    \sum_d\frac{V(d)d^\lambda}{\varphi(d)}
       \ll \zeta(1+s_0-\lambda)\ll1+1/s_0 .
\]
确实除一次项外每个局部尾为 \(O(p^{-7/4})\)，一次项中把 \(1/(p-1)\) 换成 \(1/p\) 也只费可和余。故 \(d>X^{.1}\) 后的 \(V(d)/\varphi(d)\) 尾为任意所需 \(O(L^{-B_0})\)，只需 \(C_N\) 对 \(B_0\) 足够大。真实整数上的绝对余 \(R(n)=\sum_{d\mid n,d>X^{.1}}V(d)\) 也有
\(\sum_{n\le3X}R(n)\ll XL^{-B_0}\)，\(\sum R(n)^2\ll (XL^{-B_0}\sum_{n\le3X}\tau(n)^3)^{1/2}\)，故双端都可截在 \(X^{.1}\)，除 H 的损失预先多取 \(B_0\) 吸收。涉及 \(s=\infty\) 时用同一证明的极限。

对 \(x\in[X,2X]\) 与 \(t/\log x\) 以及另一端 \(u/\log(x+h)\)，各展开系数（μ 的算术振荡除外）绝对值至多1，总变差 \(O(1)\)。每个素幂因子对 \(s\partial_s\) 求导有界，用 \(z e^{-z}\ll1\) 对 \(z=s k'\log p,\ k'=1,m-2\)，且 \(x\partial_x\) 多 \(O(1/L)\)，\(\omega(d)\ll L\)。对 q 的幂亦然。

于是首式按 d 用经典 BV 与分部求和，真素 \(n+h\) 只查奇 d 的单位类 h；主项是 \(H^{-1}\int_I G(t/\log x)dx/\log(x+h)\)。双正式在 \((d,e)\mid 2\) 时用唯一 CRT 类，主项密度 \(1/[d,e]\)，总取整误差除 H 前 \(O(X^{.2})\)。主项展开按上述 Rankin 补全，因 \(1/[d,e]\le2/(de)\)，逐素即 (4)。于是为 \(H^{-1}\int_I F(t/\log x,u/\log(x+h))dx\)。用 (5) 后的导数界将两主项参数内部的对数换成 L，相对费 \(O(1/L)\)。

最后一式令 \(n=qd\)，\(e\mid n+h\)。固定 \(q\le X^{.1}\)，d 的权为 \(\mu(d)\)，第二轴系数 \(h_{u/\log(x+h)}(e)\)。按 [LD19 §2 (4)](../../round92/long-divisors/complement.md) 的无中心 μ-BV（由 [Granville–Shao, 1706.05710v1 Thm 1.1(b)](https://arxiv.org/pdf/1706.05710v1#page=2)）处理以下类，**e 不限方自由**：
* \((q,e)\nmid2\) 无解。余下令 \(g=(q,e)\)，则 \((q/g)d\equiv-h/g\bmod(e/g)\)。若 \(e\) 奇或 \(g=2\)，这是单位类。
* 若 \(e=2E\) 且 q 奇，则 \(d=2d'\)，非零时 \(\mu(d)=-\mu(d')\) 且 \(d'\) 奇，反向取奇 \(d'\) 即可。因此是模 \([2,E]\) 的一个单位类，因 \(qd'\equiv-h/2\bmod E\)，即使 E 偶也成立。

固定 q，每模至多有界重数。取共同上端 \(x/q\) 或 \(x/(2q)\gg X^{.9}\) 后求和，模 \(\le X^{.1}\)，分部的积分先对 e 求和再积分（上述 \(x\partial_x\) 一致有界）。故除 H 前代价 \(\ll_A\sum_{q\le X^{.1}}(X/q)L^{-A}\) 对所有固定 A 成立。截尾时先按 N 选 \(B_0\)，不随参数增大。这完成 (6)。

## 4. 补回边界，统一穿过 1

在 \(\omega\ge2\) 行上写 \(D_k' =|C_k|\)，其余置零；故 \(D_1'=0\)。真素上 \(C_k=1\)；合数素幂在下面各估计中一律付 \(O(X^{-1/2}L^3)\)。令 \(t'=t\wedge L\)，\(b_*(t)=t'\)（\(t\ge1\)），\(b_*(t)=t^2\)（\(t<1\)）。[LD21 §3](../../round92/long-divisors/edge.md) 给 \(\widetilde K_t=1_{\omega\ge2}K_t\) 的单端上包 \(\ll b_*(t)\) 和双端上包 \(\ll b_*(t)b_*(u)\)。不去素数时首段改成 t 仍成立，因 \(K_t\le tB_1\) 于 \(0<t<1\)，\(B_1\) 如 LD24。无穷参数按极限包括。

对于 \(0\le k<1,\ 1\le Z\le L\)，直接积分（\(k=0\) 单列）得
\[
 \begin{split}
 &\int t'\,d\nu_k=L^a/\Gamma(1+a),\quad
 \int_{t\ge Z}d\nu_k\ll a,\qquad
 \int_{t<Z} b_*(t)\,d\nu_k\ll a+Z^a-1,\\
 &\int_{t<Z} t\,d\nu_k= k Z^a/\Gamma(1+a)=1+O(a+Z^a-1).
 \end{split}                                                         \tag{7}
\]
取 (6) 的 \(N=5,\ Z=T\)。故实际无素轴 \(D_k'\) 在 \(t<T\) 的贡献为 \(O(L^a\epsilon_a)\)，双轴再乘另一端的 \(O(L^b)\)。在 \(t\ge T\) 将 \(\widetilde K_t\) 换回 \(K_t\)，恢复一端真素的费用为 \(O(a)\) 或双端 \(O(a L^b)\)（真双素上筛 \(\ll1\)，另一轴真素混合用 LD21 (4)），合数素幂如前。这也适用于有号版本。注意 \(T^a-1\ll a+\ell^a-1\)。

在 (6) 的 Euler 主项里，从 \(t\ge T\) 延至全域则**不能**略去 \(t<T\)。单端全价 \(L^a A_k\)，因 \(t=Ls\) 后 \(d\nu_k(t)=L^{-k}d\nu_k(s)\)，也含 \(k=0\)。由 (5)、(7)，应减的短价
\[
 \frac L{\mathfrak S}\int_{t<T}G(t/L)d\nu_k(t)
            =1+O(L^a\epsilon_a).
\]
此处 \(O(t/L)\) 的相对误差积分用
\(L^{-1}\int_{t<T}t^2d\nu_k\ll a T^{1+a}/L\)，在 \(k=0\) 积分为零。双端短 t、全 u 的价同理为
\(L^b A_j+O(L^{a+b}\epsilon_a)\)，因 \(F(s,v)=sG(v)(1+O(s))\) **一致于 v**。双短为 \(1+O(L^{a+b}(\epsilon_a+\epsilon_b))\)。故由容斥，设 \(H_k^+=L^a A_k,\ H_{k,j}^+=L^{a+b}D_{k,j}\)，
\[
 \begin{split}
 [D_k']_h&=H_k^+-1+O(L^a\epsilon_a),\\
 \langle D_k',D_j'\rangle
  &=H_{k,j}^+-H_k^+-H_j^++1+O(L^{a+b}(\epsilon_a+\epsilon_b)).
 \end{split}
\]
当任一端阶数为1，对应左式直接为零、对应右边主项恰为零，无需定义 \(\nu_1\)。双无素有号×绝对式
\(\langle(-1)^{\omega-1}D_k',D_j'\rangle\)
由 (6) 最后一式和刚才的真实截断费只剩同一个误差。逐项加回素层便得 (1)。

## 5. 各符号的占比

由 [LD24 §§1–2](square.md)，有号真素单轴界
\(|[J_t]_h|\ll_\delta\min(t,L^{.5+\delta})\)（\(t<1\) 用 \(tB_1\)）。故由 (7) 立即给 (2) 第一行。在双有号式用 §4 同一分拆，设 \(Z=L^\delta\)。任一轴 \(t<Z\) 取绝对上包；两轴都不低于 Z 时用 LD24 (2) 的去素版。得
\[
 \begin{split}
 |\langle C_k,C_j\rangle|
 \le\;& C_\delta L^{(1/2+\delta)(a+b)}\\
     &+C\{ (a+L^{\delta a}-1)L^b+(b+L^{\delta b}-1)L^a\}.
 \end{split}                                                          \tag{8}
\]
第一项已包含两条单素与一条双素；第二项常数**不依赖** \(\delta\)。若一阶恰等于1则直接用第一项。由 \(a,b\ge0\)，(8) 蕴含 (2) 第二行。再除以 \(L^{a+b}\)，用
\(0\le (L^{\delta a}-1)L^{-a}\le\delta,\ aL^{-a}\le1/\ell\)。
若 \(\max(a,b)\ell\to\infty\)，第一项的比值先趋0，再让 \(\delta\downarrow0\)，得第三行。

最后在 (3) 条件下，分母 \(\sim L^{a+b}D_{k,j}\)，方向 \(\langle C_k,|C_j|\rangle\) 除以此量由 (1)–(2) 趋0。反向
\(\langle |C_k|,C_j\rangle\) 除以分母等于
\(L^{-b}A_k/D_{k,j}+o(1)\)，即趋 \(e^{-d}\)（d 有限时用 \(D_{k,1}=A_k\) 和一致连续）。双有号比也趋0。展开两个正部即 (3)。若 \(a\ell,b\ell\) 均有限，本稿不提供远带符号定律；须保留 LD24 (6) 的残量与真素对。

复验：[left_check.py](left_check.py) 检查实际重数展开、2 的两类估值、奇素条件率、μ-BV 中偶模恢复、全阶小样本符号和边界代数。没有用有限数据推断极限。
