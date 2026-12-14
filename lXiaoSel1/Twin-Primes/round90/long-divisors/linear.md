# R90 LD14 · 原尖一次斜坡：真素轴上的可和绝对尾与截点连续性

**工具结论。** 这页处理的是一次权，不是 [LD12](../../round89/long-divisors/riesz.md) 的平方权，也不是 [LD11](../../round89/long-divisors/odd.md) 的阶跃。阶跃的两号普通绝对总价都会发散，见 [R89a](../../round89/literature/odd-energy.md)。现证明一次权在**原 dyad、固定真实移位素数、全部不同素因子层**上的绝对总价一致有界，且可多付 \(1.06^{\omega(n)}\)；甚至截点的变化有 Hölder 估计。一次权的半点有号总量已有 [R88r](../../round88/repository/signed-tables.md) 等法；此处不是把旧价再用一次。新的用途是把原尖的真有号量逐层拆开而没有未计的大 k 逃逸。没有得到正孪生下界，也不主张优先权。

## 1. 准确陈述

固定 \(h=\pm2\) 之一，\(I=(X,2X],\ L=\log X,\ \ell=\log L,\ \mathfrak S_2=2\prod_{p>2}(1-1/(p-1)^2),\ H=\mathfrak S_2X/L^2\)，
\([g]=H^{-1}\sum_{n\in I} g(n)P(n+h),\ \langle g\rangle=(L/X)\sum_{n\in I}g(n)\)，P 为素数指示。以下用 \(\|g\|=[|g|]+\langle |g|\rangle\)。令
\[
 R_a(n)=\sum_{d\mid n}\mu(d)(a-\log_n d)_+,\qquad
 F_a=R_a/a,\qquad \omega(n)=\#\{p:p\mid n\}.
\]
对任意固定
\[
 0<\alpha<1/2,\quad 1\le z<3/(2\sqrt2),\qquad 0<\beta<3/2-\sqrt2 z ,
\]
所有 \(a,b\in[\alpha,1-\alpha]\)，有
\[
 \boxed{\quad\|z^\omega F_a\|\ll_{\alpha,z,\beta}1,\qquad
       \|z^\omega(F_a-F_b)\|\ll_{\alpha,z,\beta}|a-b|^\beta .\quad}        \tag{1}
\]
a,b 可以随 X 变，**不**对每个 n 任取不同 a,b。两边样本均包含重素。由此 \(\limsup\|1_{\omega\ge K}F_a\|\ll_{\alpha,z} z^{-K}\)；且对每个固定 k 可由通常简单素盒计算普通极限、以 [LD12 (6)](../../round89/long-divisors/riesz.md) 同法给真上价。§5 说明具体的有号结论。

主要困难是一次权的朴素两次差在高层只给临界级数。以下从真整数 n 留一枚大素 q 供上筛；其余列在**已经取绝对值以后**放开，按频率 T 做加权二矩，绝不把 \(P(n+h)\) 换成平均密度。需要保持来自 dyad 中点的振荡，否则 §4 的分部损失会越过临界。

## 2. 留一枚真素，写成旋转的乘积

先证 \(R_a\) 版本，除以 a 即可。固定
\[
 z<z_1<3/(2\sqrt2),\quad \lambda=\sqrt2 z_1,\quad
 c=z_1^2/\lambda,\quad \lambda/2+c+\beta<3/2 .                          \tag{2}
\]
于是 \(1/2<c<1\)。误差中的小正数 \(\epsilon\) 取充分小。k 表示 \(\omega(n)\)。\(k=1\) 由 PNT 和两根上筛处理素数行，素数幂合数 \(O(\sqrt X L)\)；这里素数行的 \(R_a=a\)。可删 \(k>20\ell\) 或 \(v=n/\operatorname{rad}(n)>X^{1/10}\)，因为 \(|R_a|,\operatorname{Lip}_a R_a\le2^k\)。前者用
\(\sum_{n\le2X}(4z)^k\ll X L^{4z-1}\)
再乘 \(2^{-20\ell}\)；后者有大于 \(X^{1/20}\) 的平方根除子，配 Cauchy 和固定次除数矩。上述初等矩界由对素因子子集展开 \(C^{\omega(n)}=\sum_{d\mid n}\mu^2(d)(C-1)^{\omega(d)}\) 再取 Euler 上包即得，\(C\ge1\)。

在余下每个 n 选最大的不除 v 的素数 q，写 \(n=Mq,\ q\nmid M\)。被 v 占用的不同素乘积至多 v，所以 \(q\ge X^{1/(2k)}\)。固定 M 后 \(Y_0=X/M\ge X^{1/(2k)}/2\)，\(k=1+\omega(M)\)。[LD12 (3)](../../round89/long-divisors/riesz.md) 的初等两根上筛直接给
\[
 \#\{q\in(Y_0,2Y_0]:q,Mq+h\in\mathbb P\}\ll k^3\,X/(ML^2).
\]
M 偶时无真行，普通行只需 \(\ll k X/(ML)\) 枚 q。证明只用 \(q,Mq+h\) 排至 \(Y_0^{1/1024}\) 及 \(\prod_{p\mid M,p>2}(p-1)/(p-2)\ll k\)，重素也可。故对任意每行有界量 \(D(n)\)，若沿上述分解有 \(|D(n)|\le A_M\)，则删例外后
\[
        \|z^\omega D\|\ll_{z,z_1}\sum_{P^+(M)\le2X}\frac{z_1^{\omega(M)}}M A_M . \tag{3}
\]
右端是上包，因 \(k^3 z^k\ll z_1^{k-1}\)，还把 M 放到所有仅含 \(\le2X\) 素因子的正整数。若只对某个量 D 用 (3)，不需要在 Euler 展开里再次选 q。

写 \(y_p=\log p/L,\ t>0,\ \xi=\log(n/X)/L\in(0,\log2/L]\)。由 \(x_+=x/2+\pi^{-1}\int_0^\infty(1-\cos tx)t^{-2}dt\)，对 \(k\ge2\) 常数与线性项在 Möbius 和内抵消，所以
\[
 R_a(n)=-\frac{L}{2\pi\log n}
 \Re\int_0^\infty e^{2iat(1+\xi)}
                 \prod_{p\mid n}(1-e^{-2ity_p})\,\frac{dt}{t^2}.           \tag{4}
\]
小频 \(0<t<1\) 将每素因子上包为 \(2ty_p\)，积分因 k 至少 2 而收敛；对 a 求导相同。由 (3)，以 \(y_q\le2\) 和
\(\prod_{p\le2X}(1+2z_1 y_p/(p-1))\ll1\)
得其所需界。对大频 \(t>L^5\) 取界 \(2^k\)，差分再乘 \(O((t|a-b|)^\beta)\)，上面矩界使归一代价至多 \(O(L^{2z+1-5(1-\beta)})\) 乘相应常数或 \(|a-b|^\beta\)。

余频在 \([T,2T]\) 中取任意共同子区间 J，\(1\le T\le L^5\)。按 q 是否进子集把 (4) 的振子分成 \(\sigma=1,-1\) 两个：
\[
 e^{i b_\sigma t} A_{\sigma,M}(t),\quad
 b_\sigma=(2a-1+\sigma)(1+\xi),\quad
 A_{\sigma,M}(t)=e^{i(1-\sigma)t\log M/L}\prod_{p\mid M}(1-e^{-2ity_p}).
\]
原式取第一减第二。注意 \(|b_\sigma|\ge2\alpha\)。对每个 a，b 的允许区间长度 \(\ll 1/L\)，下文取该区间上确界，故 \(\xi\) 可依赖具体 q。

## 3. 倾斜二矩与带导数的 Euler 界

记 \(Q=\min(T,L),\ w_p=\min(1,Ty_p),\ W(M)=\prod_{p\mid M}\lambda w_p,\ Z(M)=z_1^{2\omega(M)}/W(M)\)。从此关于 M 的和均限 \(P^+(M)\le2X\)。有
\[
 \sum_M W(M)/M=\prod_{p\le2X}(1+\lambda w_p/(p-1))\ll Q^\lambda,           \tag{5}
\]
由 Mertens 与 \(\sum_{p\le U}\log p/p\ll\log U\) 分到 \(y_p=1/T\) 得。对 \(t,s\in[T,2T]\) 设 \(\Delta=1+|t-s|,\ A_M=A_{\sigma,M}\)，则
\[
 \begin{split}
 H(t,s)&=\sum_M \frac{Z(M)}M A_M(t)\overline{A_M(s)}
       =\prod_{p\le2X}(1+B_p),\\
 B_p&=\frac c{w_p}(1-e^{-2ity_p})(1-e^{2isy_p})
             \sum_{j\ge1}p^{-j} e^{i(1-\sigma)(t-s)j y_p}.
 \end{split}
\]
这里只是记号，二元 H 与初始归一 H 不同。有限素集上每个几何级数绝对收敛。所需的两界为
\[
 |H(t,s)|\ll_\epsilon Q^{c+\epsilon}(1+Q/\Delta)^c,\qquad
 |\partial_t H(t,s)|\ll_\epsilon Q^{c+\epsilon}(1+Q/\Delta)^c
                                       (Q^{-1}+\Delta^{-1}).              \tag{6}
\]

证明：令 \(y_0=\max(1/T,\ell^4/L)\)。对 \(y_p\le y_0\)，有
\(|B_p|\ll w_p/p,\ |\partial_t B_p|\ll y_p/p\)。
因此这部分乘积绝对值 \(\ll_\epsilon Q^\epsilon\)，导数再乘 \(O(y_0)\)：若 \(y_0=1/T\)，直接由加权倒数和得常数；否则 \(Q\ge L/\ell^4\)，小素 Euler 乘积至多固定的 \(\ell\) 幂。即使有零因子，逐项求导用 \(\prod(1+|B_p|)\) 也有效。且 \(y_0\ll_\epsilon Q^{-1+\epsilon}\)。

对余素 \(p>\exp(Ly_0)\) 有 \(w_p=1\)，可取对数导数。去掉平方及以上误差以及 j≥2 项，对数与其一阶导数各损失至多 \(O(\sum p^{-2})\ll e^{-\ell^4}\)。j=1 乘积展开的实部（除 \(c/p\)）为
\[
              1+\cos(2(t-s)y_p)-\cos(2ty_p)-\cos(2sy_p)
\]
对两号一样；复数则是对应的四个单指数，符号共轭或对换。因 \(p\ge\exp(\ell^4)\)，由通常经典 PNT 的指数余及分部求和，
\[
 \sum_{\exp(Ly_0)<p\le2X}\frac{e^{i\tau y_p}}p
   =\int_{y_0}^{1+\log2/L}e^{i\tau y}\frac{dy}{y}+O_B(L^{-B})
\]
对任意固定 B 以及 \(|\tau|\le 8L^5\) 一致，给两边再乘 \(y_p,y\) 亦同（振幅的总变差至多 L 的固定次幂）。无频项积分 \(\le\log Q+O(1)\)；频率 \(2t,2s\) 的积分因 \(Ty_0\ge1\) 皆 \(O(1)\)；差频按 \(y=1/\Delta\) 切开并在右侧分部，至多 \(\log^+(Q/\Delta)+O(1)\)。导数使无频常数消失，余项是 \(\int e^{i\tau y}dy\) 型，界 \(O(1/T+1/\Delta)\)。将小素界中的 \(\epsilon\) 预先缩小，即得 (6)。

## 4. 保外相位分部，付自适应位移

对 \(j=0,1,2\) 与 \(|b|\ge2\alpha\)，写
\[
 I_{j,M}(b)=\int_J e^{ibt}A_M(t)t^{j-2}\,dt,\quad
 \mathcal E_j(b)=\sum_M Z(M)|I_{j,M}(b)|^2/M .
\]
由展开平方并**保留** \(e^{ib(t-s)}\)，先对 t 分部一次得
\[
 \mathcal E_j(b)\ll_{\epsilon,\alpha}
     T^{2j-3} Q^{c+\epsilon} (Q^c+T/Q).                                \tag{7}
\]
细节是，固定 s，除了 \(T^{2j-4}Q^{c+\epsilon}\) 外，端点损 \(O(Q^c)\)，积分由 (6) 只需付
\[
 \int_0^{2T}(1+(Q/(1+v))^c)\{T^{-1}+Q^{-1}+(1+v)^{-1}\}\,dv
        \ll Q^c+T/Q .
\]
这是 \(0<c<1,\ T\ge Q,\ \log(2T)\ll_c Q^c\) 的直接积分；再积 s 长度至多 T。若先对 t,s 各自取绝对值就会失去 (7)。

让 b 在 §2 对固定 a、\(\sigma\) 所许的区间 \(J_*\) 内变化。对每个 M 用微积分基本定理及 \(I'_{j,M}=iI_{j+1,M}\)，再在 M 上 Cauchy，得到 \(j=0,1\) 时
\[
 \begin{split}
 \sum_M Z(M)\sup_{J_*}|I_{j,M}|^2/M
 &\le\mathcal E_j(b_{\rm left})+
          2\int_{J_*}\sqrt{\mathcal E_j(b)\mathcal E_{j+1}(b)}db\\
 &\ll_{\epsilon,\alpha} T^{2j-3} Q^{c+\epsilon}
                         (Q^c+T/Q)(T/Q).                               \tag{8}
 \end{split}
\]
这里 \(1+T/L\asymp T/Q\)。将 (5)、(8) 在 (3) 里 Cauchy 合并，令 \(D_{a,T}(n)\) 表示 (4) 中 J 的贡献，例外已剔除，则
\[
 \|z^\omega D_{a,T}\|+T^{-1}\|z^\omega\partial_a D_{a,T}\|
 \ll_{\alpha,\epsilon}Q^{\lambda/2+c-3/2+\epsilon}(T/Q)^{-1/2}.             \tag{9}
\]
因为导数只多费 \(2(1+\xi)t\)，且开方时可用 \(Q^c+T/Q\le2 Q^c(T/Q)\)。估计中 \(\lambda,c,z,z_1\) 依 (2) 固定。对 a,b 差有 (9) 右侧再乘 \(O(\min(1,T|a-b|))\)，故也可乘 \(O(T^\beta|a-b|^\beta)\)。由 (2) 选定 \(\epsilon\) 后 \(T\le L\) 与 \(T\ge L\) 两侧的二进和均有界，因 \(\beta<1/2\)。这就证明了 (1)。

## 5. 半点的逐层解释和限制

* 固定 k，按 [LD12 (5)](../../round89/long-divisors/riesz.md) 的最小素配差，换一次斜坡仍有 \(O_{\alpha,k}(\min_p y_p)\)，故任一归一下，最小素不超过 \(X^\epsilon\) 的部分绝对价至多 \(O_{\alpha,k}(\epsilon(1+|\log\epsilon|^{k-2}))+o(1)\)（\(k\ge2\)）。固定 k 在余下部分有重素时删去大平方即可，k=1 直接删真幂；最后 (1) 可取 \(z>1\) 一致截去高层。所以两价的重复素总绝对贡献 \(o(1)\)。每固定 k 的普通极限和正负部分别在 \(d\nu_k=dx_1\cdots dx_{k-1}/(k!\prod x_i)\) 上取值；在真侧以 LD12 (6) 的相同盒上界，**不能**直接用普通值。
* 均匀 \(a\in[\alpha,1/2]\)，有 \([F_a]=1/a+O_{\alpha,\beta}((\ell/L)^\beta)\)，任 \(0<\beta<3/2-\sqrt2\)。先限 \(a\le1/2-C\ell/L\)，C 充分大，BV 在共同端点后分部，奇模 \(\mu(d)/\varphi(d)\) 零阶、一次矩 [LD1 (3)](../../round86/long-divisors/ledger.md) 使内和为 \(\mathfrak S_2/(a\log n)+O_\alpha(L^{-3})\)；固定 \(\alpha\) 下 PNT 误差有任意对数省，故归一误差 \(O_\alpha(L^{-1})\)。其余 a 用 (1) 在 \(z=1\) 与下侧端点比较。这里是在**无掩码**总式中用 BV；(1) 的绝对比较本身也允许在两式上乘同一模长至多 1 的任意输入权。没有声称带这种权后仍有 \(1/a\) 主项。
* 在 \(a=1/2\) 处，平方自由 n 的奇 k 只剩真素 \(F_{1/2}=1\)：\(k\ge3\) 配补集用 \((1-2t)_+-(2t-1)_+=1-2t\) 求全差。k=2 为 \(2\min x_i\)。对偶 k≥4 且 \(\max x_i\ge1/2\) 亦为零；k=4 为非正，因四区间卷积的二阶导数在中心非正，参 [LD13 (2)](prices.md)。故设 \(S_k=[1_{\mu^2=1,\omega=k}F_{1/2}]\)，有
\[
 B+\sum_{k\ge2,\ k\ {\rm even}}S_k=2+o(1),\qquad
 \sum_{k\ge K}|S_k|\ll_z z^{-K}\quad(1<z<3/(2\sqrt2)).
\]
不只签名总量可交换，所有正负部分别也可交换。此估计不确定各偶层真价，尤其不排除真素一项为零。LD13 的二、三素门是**另一条**等式，不能把两式当两个独立正收益。普通轴的奇层空、偶层加倍轮廓仍通过：普通 \(F_{1/2}\) 的有号总量是 2（将 \(1/\varphi(d)\) 换成 \(1/d\) 并对全模用标准 Möbius 矩，取整余 \(O(\sqrt X)\)），其中素数层恰 1，所以加倍全部偶层而删奇层仍为 2。

数值入口 **py -3 -B linear_check.py**：有理数核对 (2)、(9) 的显式余量，及根单位有限域上两号 Euler 有限积、频率导数、q 拆分和人工可加长度下的整数配对。有限回放不是 (1) 的证明。
