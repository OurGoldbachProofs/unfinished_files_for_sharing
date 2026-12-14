# R92r-C · 同一布尔输出的全部单位类 BV，及必须区分的非单位测试

本页沿用 [R92r-B](shifted-barrier.md) 的**同一次**反向配对构造与符号。该稿 §4 “k=1 的非素幂层”指合数素幂。取固定整数 \(D\ge6\)，故 \(T=e/D<1/2,\ l=D^{-2},\ b=e/D^2\)。输出变量记作 j，真素指示 P；\(L=\log X,\ell=\log L\)。以下是与真素相近的**假表**，不对真实孪生定理作推断。

## 1. 结论

可以让 B 的所有结论同时满足：每个固定 \(\eta>0,\ A>0\)，写 \(Q=X^{1/2-\eta}\)，则
\[
 \sum_{q\le Q}\max_{(c,q)=1}\ \sup_{J\subset(X,2X]}
 \left|\sum_{j\in J,\,j\equiv c(q)}P^*(j)\log j-\frac{|J|}{\varphi(q)}\right|
          \ll_{\eta,A,D} XL^{-A}.                                      \tag{1}
\]
这里 J 是区间，口径为任意**严格**半级，非 \(Q=\sqrt X/L^{C(A)}\)。用经典真素 BV 可把主项换成 \(P(j)\log j\) 真和。对比之下，
\[
 \sum_{X^{.1}<p\le X^{.2}\ {\rm prime}}
      \sum_{X<j\le2X,\,p\mid j} P^*(j)\log j=(\log 2+o(1))X .            \tag{2}
\]
真 P 的左侧恒零；每个 j 只会出现至多 10 次。故正比例星点必为合数，即使它们都没有次幂级下界 \(j^{3/u(j)}\) 以下的素因子。

同一表同时通过 [LD16](../../round91/long-divisors/coupon.md) 型的大阶混合测试，及 [LD21](../long-divisors/edge.md) 一阶增量的**单真输入绝对价**。写 \([G]^*=[G]^*_h,\ [G]=H^{-1}\sum_{n\in I}G(n)P(n+h)\)，h 各取 ±2，未删 \(3\mid n\)。对任何常数 \(1/2<\sigma<1\) 及 \(A>0\)，一致于所有实 \(k\ge2\)：
\[
 |[C_k]^*-[C_k]|\ll_{\sigma,A,D}\sigma^k+L^{-A},\qquad
 C_k(n)=\sum_{d\mid n}\mu(d)(1-\log_n d)^k.                              \tag{3}
\]
对 \(0\le a\le1/2\)，写 \(D_a=|(C_{1+a}-C_1)/a|\)（0 处用右导数），一致有
\[
       [D_a]^*=\int_1^L t^{-1-a}\,dt+O_D(1).                            \tag{4}
\]
(3) 不等于固定阶误差趋零，(4) 绝非有号增量或双导数测试。

## 2. CRT 与逐模最大化

只需证星权的期望。按独立的 \(6t\pm1\) 对合并，每一行每个区间的振幅平方和 \(\ll L^2 X/q\)。Hoeffding 取误差 \(O(L^2\sqrt{X/q})\)，端点、模、类、两种测试仅多项式个，失败概率可求和，总误差 \(\ll L^2\sqrt{XQ}\)。取可数个参数并用单调性即可同表。下文按星表 dyad \(U<j\le2U,\ U\asymp X\) 分段，记 \(w=U^{4/u(U)},\ V=\prod_{p\le w}(1-1/p)\)。B 中 \(j\equiv\pm1\pmod6\) 时
\[
 \mathbb E(P^*(j)\log j)= W(j)\{1+\lambda(v)F(k(v))\},\
 W(j)=1_{P^-(j)>w}/V,\qquad v=j\mp2 .
\]
其余 j 上 W 已为零。这里 λ 完全乘性，k 数 \(v^l<p\le v^b\) 的不同素因子，F 是 B 用的 D 次多项式。

对单位类的 W 单独项，沿 [R89b §§1–2](../../round89/literature/nested.md) 带状 Bonferroni，令 \(r_0=\lfloor\ell/(\log\ell)^{3/4}\rfloor\)，每带取 \(2(r_0+i)\) 阶。上包及上减下的单缺口和均为小素方自由模 \(e_0\le E=w^{4r_0+6}=X^{o(1)}\) 的展开，单模系数 \(O(1+\ell)\)。排去 \(p\mid q\) 后各带局部和仍有界、存活率有正下界，误差相对全乘积为 \(O_C(L^{-C})\) 对任意 C（\(r_0\log r_0/\ell\to\infty\)）。每个 \(e_0\perp q\) 列仅有一 CRT 类，取整总费 \(\ll L(1+\ell)E\)。归一化后主项是
\[
 \frac{|J|}{q}\prod_{p\mid q,\,p\le w}(1-1/p)^{-1}
       =|J|/\varphi(q)+O_C((X/q)L^{-C}),
\]
因 \(p\mid q,p>w\) 只费 \(O(L/w)\)。对 (2) 取 \(q=p>w,c=0\)，同一式给 \(|J|/p\)。因上包与真 W 的差非负，将后者替成上包再乘 \(\lambda F\) 的绝对误差亦由同一缺口控制；此后才逐 \(e_0\) 处理扰动。

分两种 j 模 6，合并 \(j\equiv c(q),\,e_0\mid j\)，须 \((e_0,6q)=1\)。令 \(h=\pm2\) 使 \(v=j-h\)，
\[
 g=(c-h,q)=(v,q),\quad y=v/g,\quad Y=X/g,\quad R=[6,q/g]e_0 .
\]
有 \((g,6)=1\)。即使 \((g,q/g)>1\)，y 仍在模 R 的一个单位类：分别对 \(6,q/g,e_0\) 验证，第三个用 \(v\equiv-h\bmod e_0\)。不相容的列无贡献。(2) 特别有 \(g=1\)。对每个 q 取最坏 c,J 后可将 g 放大为所有合格因子求和。固定 g,R 后 \((q,e_0)\) 种数 \(\ll\tau(R)\)，因为 \(q/g\mid R\) 决定 \(e_0\)。有
\[
 Y\ge X^{.5+\eta},\qquad R\le R_g=6QE/g\le\sqrt Y X^{-\eta+o(1)} .
\]
对 (2) 另取 \(\eta=.25\)。于是只需对固定 g 求 \(\sum_{R\le R_g}\tau(R)\max_{\rm unit}\sup_J\) 的上界 \(O_C(YL^{-C})\)；\(\sum_g1/g\le1+L\) 足以合并。V 的倒数及截断系数仍只有固定对数幂。

## 3. 标记冻结与双轴

把全 v 范围等距分格，每格至多 \(X/L^{C_0}\)，格数 \(O(L^{C_0})\)，\(C_0>C+20\)。J 两端的不完整格用 \(O_D(YL^{-C_0}/R+1)\) 付。只在这节无号 BV 的**有 λ 扰动项**中，在每整格以左端 t 冻结标记窗为 \(t^l<p\le t^b\)。不这样处理 B 的有号主项。误差分两类：

* 跨界的 p 若整除 g，则 g 只有 \(O_D(1)\) 个可能 p，每素至多两个端点格，舍掉这些格。
* \(p\nmid g\) 则必有 \(p\mid y,\ p\nmid R\)。固定 \(x=l,b\) 及一格，跨界 p 数 \(\ll X^xL^{-C_0}+1\)，倒数和 \(\ll L^{-C_0}\)。每素按 CRT 计 \(\ll YL^{-C_0}/(Rp)+1\)。各整格加起来 \(\ll YL^{-C_0}/R+X^b\)。

故连 \(\tau(R)\) 都付得起：\(\sum_{R\le R_g}\tau(R)/R\ll L^2,\ X^bR_g\ll YX^{-1/2+b+o(1)}\)。此处取整误差不可只按整 dyad 估每一格。

固定格、g，令 m 为 g 在冻结窗中的不同素因子数。用
\(F(m+z)=\sum_{r=0}^D c_{m,r}\binom zr\)，系数 \(O_D(1)\)。\(z=\#\{p\mid y:p\nmid g,\ t^l<p\le t^b\}\)。故各阶除常数与 \(\lambda(g)(-1)^r\) 外为卷积
\[
                       (H_r*\lambda)(y),
\]
其中 \(H_0=1_{\{1\}}\)，\(H_r\) 是 r 枚**不同**窗素、不整除 g 的无序乘积指示。无需 \(M\mid y\) 与 \(y/M\) 互素。

**精确外部输入。** [Granville–Shao, arXiv:1706.05710v1, §3 (3.1), Lemma 3.1](https://arxiv.org/pdf/1706.05710v1#page=5) 取 \(\Xi=\{1\}\)，因子非必乘法、绝对值至多 1。以每个格端点除 g 为长度 \(x\asymp Y\)。对 \(r\ge1\)，\(H_r(M)\ne0\Rightarrow X^l\ll_D M\ll_D X^T\)，余轴 \(s\le x/M\ll xX^{-l}\)，故二轴的 \(x/\log^{C'}x\) 截断对任何固定 \(C'\) 均无影响。核对其 (3.1) 在 \(\sqrt x\le N\le x\) 及任意预定指数 A′：
* λ 的所有进程和 \(O_{A'}(N/\log^{2A'}N)\) 由 \(\lambda=1_{\rm square}*\mu\)、Davenport 与加法正交；模 R 的单位平均也一样。其 \(\ell^2\) 范数为 \(\sqrt N\)。
* \(H_r\) 限到 N 的单位类偏差 \(O_{A',D}(N/\log^{2A'}N)\)。模 \(R>L^{2A'+5}\) 用 \(N/R+1+N/\varphi(R)\)，小模排序 r 枚素数、先放开次序后除以 \(r!\)，固定前 \(r-1\) 枚积 \(M_0\)；若与 R 不互素则两边均无贡献，否则末素在一段内用 Siegel–Walfisz。非空端点 \(\ge t^l\)，故任意对数省可用，\(\sum 1/M_0\ll_D1\)；与前项重素或除 g 须逐列扣的末素只有 \(O_D(1)\) 个，总费 \(O_D(N/X^l)\)。若截断的 \(\ell^2\) 范数 \(B_N<\sqrt N/\log^{A'}N\)，直接用 \(2B_N^2\)；否则上述估计已给 (3.1)。

因此取原文 \(B'=A'/7-1,\ C'=2B'+2\)，可在 \(R\le R_g\) 求和至单位平均，误差 \(\ll YL^{-(B'-3)/2}\)。\(r=0\) 用同文 Thm 1.1(b)：λ 及 Dirichlet 逆 \(\mu^2\) 都在其类 \(\mathcal C\)（局部对数导数系数绝对值至多 \(\Lambda\)），素上为负素指示、SW 如上；亦可直接用 [R3](../../round03/literature/liouville-short-divisor-barrier.md)。

从单位平均到零：固定 \(M\le O(X^T)\) 后 s 长度 \(N'=x/M\gg X^{.5-T}\)，故
\[
 \sum_{\substack{s\le N'\\(s,R)=1}}\lambda(s)
  =\sum_{d\mid R}\mu(d)\lambda(d)\sum_{s\le N'/d}\lambda(s)
  \ll_C N'L^{-C}
\]
对一切固定 C，一致于 R；\(d\le\sqrt{N'}\) 用 λ 的 PNT，大者用 \(\tau(R)=X^{o(1)}\)。再用 \(\sum H_r(M)/M\ll_D1\) 与 \(\sum1/\varphi(R)\ll L\)。乘回 \(\tau(R)\) 时，格上原卷积每项 \(O_D(1)\)，最大行和 \(E_R\ll_D Y/R\)。由
\(\sum\tau(R) E_R\le(\sum E_R)^{1/2}(\sum\tau(R)^2E_R)^{1/2}\)
至多多费固定对数幂并折半省量，A′ 在 \(C_0\) 之后任选，故格数可承受。至此 (1) 成立；(2) 取指定 p 后由 Mertens 得到。

## 4. 同一星表的大阶真比较

沿 [LD17 §2 (5),(6)](../long-divisors/dual.md) 写
\(N(n)=(\int_0^1|R_t(n)|^2dt)^{1/2}\)。有
\[
               [N]^*+[N]\ll_D1 .                                        \tag{5}
\]
为清楚起见，两端同证。只考虑奇 n。沿该节的参数 \(\kappa=10^{-5},\ w_i=2^{-i}\kappa L/8,\ Z_i=e^{w_i},\ u_i=L/w_i\)，首层使 \(r=\prod_{p\mid n,p\le Z_i}p\le X^\kappa\)；首层之前尚无成功时，从上一个素带抽 f 到 \(rf>X^\kappa\) 首次成立；若 \(i=0\) 取 \(f=1\)。锁定 \(r,f\) 后 \(b_0=rf\le X^{5\kappa/4}\)，由该节得
\(N(n)\ll2^{2u_i}J_{w_i}(r)\)，且对每个固定 \(C'>0\)，
\[
 \sum_r G_*(r)r^{C'/w_i}J_{w_i}(r)/r\ll_{C'}1,\qquad
 G_*(d)=\prod_{p\mid d}p/(p-2).
\]
f 的同式去 J 后由单带 Euler 积有界。首层失败至 \(w_i\le L^{1/20}\) 的例外按原文 Rankin 和 \(N\le\tau\) 忽略。

固定 \(b_0\mid n\) 时，第一轴禁 \(p\le Z_i,\ p\nmid r\) 整除 n，第二轴禁 \(p\le w\) 整除 \(n+h\)，星点概率 \(\ll(\log w)/L\)。真素轴则直接以 \(X^{\kappa/8}\) 作第二截止。沿 [R90r §3 (6)](../../round90/repository/power-records.md) 双根上筛，最大截止最终至多 \(X^{\kappa/8}\)，除 \(p\mid b_0\) 只需 \(G_*(b_0)\)；故星点期望或真素列数
\(\ll X G_*(b_0)/(b_0 w_i L)\)。归一化并用 \(i>0\) 时 \((b_0/X^\kappa)^{C'/w_i}>1\)，总价
\(\ll_{C'}\sum_i u_i2^{2u_i}\exp(-1_{i>0}\kappa C' u_i)\ll1\)
取 \(C'\) 充分大。星表用 \(\sum N^2\le\sum\tau^2\ll XL^3\) 及同对 Hoeffding 实现 (5)。

逐 d 正部积分给
\(C_k=k(k-1)\int_0^1(1-t)^{k-2}R_t\,dt\)。
取 \(1-\sigma<t_0<1/2\)。\(t\le t_0\) 时，奇 d 下 \(j=n+h\equiv h\bmod d\) 是单位类，偶 d 无输出，\((t-\log_n d)_+/\log(n+h)\) 变差及上界 \(O(1/L)\)。由 (1) 与真素 BV，\([R_t]^*-[R_t]\ll_C L^{-C}\) 一致成立。\(t\ge t_0\) 由 (5) 付
\(O(k^2(1-t_0)^{k-2})=O_\sigma(\sigma^k)\)。对 \(2\le k\le L^2\) 合并即证 (3)，再大时 \(C_k-1\ll\tau(n)e^{-L/2}\) 一致，常数权用 (1)。

## 5. 真正能复刻的临界导数量

沿 [LD21 §§2–5](../long-divisors/edge.md) 全部**输入** n 的素因子均不动。其 (2) 写
\(D_a=c_a\int_0^\infty\widetilde K_t t^{-2-a}dt\) 于 \(\omega(n)\ge2\)，\(c_a=(1+a)/\Gamma(1-a)\)，其中
\[
 \widetilde K_t=1_{\omega(n)\ge2}e^{-t(1-\log_n\operatorname{rad}n)}
        \prod_{p\mid n}(1-e^{-t\log_n p}).
\]
星表可无损重复单轴上包与主项两步，细节如下。

* 对 \(t\ge1\)，用 LD21 的 \(B_t\) 随机单根禁筛，\(2<p\le \exp(10^{-5}L/t)\)，禁根概率 \(1-2t\log p/L\)。固定选择上截 \(2(24+i)\)，模 \(\le X^{.001}\)，全部调用 (1) 的单位类 h 与分部去 \(\log(n+h)\)。Mertens 给 \([B_t]^*\ll \min(t,L)\)，\(t<1\) 则 \(\widetilde K_t\le t^2 B_1\)。对重数修正 \(p^2\mid n,\ p\le X^{.01}\)，略去本 p、在其余禁筛的每模 d 上改用 \(p^2d\)，主价多 \(O(1/p^2)\)。在 p 汇总前只抛一次 BV 误差：模数的唯一平方因子 p 及余部 d 均可恢复，\(p^2d\le X^{.021}\)，\(p=2\) 直接无星。故提取因子 \(O(t\log p/L)\) 后在 \(t\le L\) 的费用 \(\ll t^2/L\)，不要求单个 p 的相对 BV。更大平方、合数素幂直接数，真素 n 本来没有星邻。
* \(10^8\le t\le L\) 时，按 LD21 §4 取 \(s=t/(L+2)\) 及 \(t/(L-1)\) 夹 \(\prod_{p\mid n}(1-p^{-s})\)。去 \(p>\exp(L/\sqrt t)\) 只费相对 \(O(\sqrt t e^{-\sqrt t/2})\)，其余禁根概率改为 \(p^{-s}\)。带上截 \(2(\lfloor\sqrt t/200\rfloor+i)\)，逐带单缺口校正，各自只用 (1) 在 \(X^{.021}\) 以下同一 h 的单位类，系数 \(O(1+\ell)\)；因此相对费用 \(O(t^{-1})\) 足够。主项 Euler 积 \(\prod_{p>2}(1-p^{-s}/(p-1))=\mathfrak S s(1+O(s))\)，故
\( [\widetilde K_t]^*=t\{1+O(t^{-1}+t/L)\}\)。

对 \(t^{-2-a}\) 积分，低端及 \(t>L\) 费用均 \(O(1)\)，\(a\int_1^Lt^{-1-a}dt\le1\)，得 (4)。此处不要求星表满足 Hughes 对真素的消去输入；不能直接转用 [LD22](../long-divisors/half.md) 的有号结论。

有限脚本 [full_row_check.py](full_row_check.py) 只检 CRT 约化、不同重标恢复、软筛与平方插入的代数，不为 BV 或极限的证据。
