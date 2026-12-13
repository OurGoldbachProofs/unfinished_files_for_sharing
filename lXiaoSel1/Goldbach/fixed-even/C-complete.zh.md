# C　完整素数集的非负除数恒等式与同一偶数上的斜率超额

## 1　结论和适用界限

令 \(N\) 为充分大偶数，\(L=\log N,\ X=N^{1/6},\ Y=N/X,\ R=X/L^B\)，其中 \(B\) 是下文选定的充分大绝对常数。写
\[
 D(b)=\prod_{\ell\mid b,\ \ell>2}\frac{\ell-1}{\ell-2},\quad
 \mathfrak S_b=2D(b)\prod_{\ell>2}(1-(\ell-1)^{-2}).
\]
产品中 \(\ell\) 均为素数。设 \(P(N)=\sum_{p+q=N}\log p\log q\)，只数有序真素数对。对 \(1\le k<Y\) 设
\[
 F_k=\sum_{\substack{p+kq=N,\ q>X\\p,q\ {\rm prime},\ p\nmid N}}\log p\log q,\qquad
 M_k=1_{(k,N)=1}\mathfrak S_ND(k)(N/k-X).
\]
非互素的 \(k\) 有 \(F_k=0\)。模型 \(M_k\) 来自 \(q(N-kq)\) 在 \(\ell\mid kN\) 上有一个根、其余处有两个根，以下没有假设逐个斜率的渐近式。\(F_1=P(N)+O(XL^2)\)，因为 \(p\mid N,\ p+q=N\) 只可能是 \(p=q\)。

**固定偶数的二择一。** 任给 \(0<\epsilon<2/9\)，有 \(c,\delta>0\) 只依赖于 \(\epsilon\)，使每个充分大偶数至少满足下列一项。

1. \(P(N)\ge cN\mathfrak S_N\)，从而真表示数至少 \(cN\mathfrak S_N/L^2\)。
2. 至少 \(N^\delta\) 个与 \(N\) 互素的整数 \(N^\delta<k\le N^{5/6-\delta}\) 满足 \(F_k>(11/9-\epsilon)M_k\)。

第二项仍是同一个指定 \(N\)，斜率上的超额是漏点的必要条件。尚未排除第二项，因而没有证明所有 \(N\) 的二素数结论。辅助行 \(p+kq=N\) 的总数本身不充当母题的证明。

## 2　Selberg 平方权与一个导数

下文 \(r,t,l\) 在平方自由、与 \(N\) 互素、至多 \(R\) 的整数中取值。\(s\) 在 1 的实邻域内。对 \(\ell\nmid N\) 设
\[
 g_s(\ell)=\frac{\ell-1}{(\ell-2)\ell^s+1},\quad
 h_s(\ell)=\frac{g_s(\ell)}{1-g_s(\ell)},\quad H(s)=\sum_l h_s(l),
\]
两函数按乘法延至平方自由数。在 1 处分别为 \(1/(\ell-1),1/(\ell-2)\)。对任意 \(\lambda_1=1\)，写
\[
 W(k)=\Big(\sum_{r\mid k}\lambda_r\Big)^2=\sum_{a\mid k}\beta_a,\quad
 \beta_a=\sum_{[r,t]=a}\lambda_r\lambda_t,\quad
 Q(s)=\sum_a\beta_a g_s(a).
\]
令 \(y_l(s)=\sum_{l\mid r}\lambda_r g_s(r)\)。由于 \(1/g_s((r,t))=\sum_{l\mid(r,t)}1/h_s(l)\)，
\[
 Q(s)=\sum_l y_l(s)^2/h_s(l),\quad \sum_l\mu(l)y_l(s)=1,\quad Q(s)\ge 1/H(s).
\]
有限 Möbius 反演保证可取等号。**固定**在 \(s=1\) 取等的系数，即 \(y_l(1)=\mu(l)h_1(l)/H(1)\)。于是
\[
 Q(1)=1/H(1),\qquad Q'(1)=-H'(1)/H(1)^2,
\]
因为两个光滑实函数在内点相切。写
\[
 H_b(z)=\sum_{\substack{d\le z,\ (d,b)=1\\d\ {\rm squarefree}}}\prod_{\ell\mid d}(\ell-2)^{-1},\qquad
 t_b=\sum_{\ell\mid b}\frac{\log\ell}{\ell-1}
\]
（\(b\) 偶数）。反演给出
\(\lambda_r=\mu(r)D(r)H_{Nr}(R/r)/H_N(R)\)。
故 \(|\lambda_r|\le D(r)\le\tau(r)\)，\(|\beta_a|\le\tau(a)^4\)，\(W(k)\le\tau(k)^4\)。

## 3　完整素数的非负总量

置 \(m=N-p\)。因 \(q>X>R\) 时 \(W(kq)=W(k)\)，有
\[
 \sum_{k<Y}W(k)F_k=
 \sum_{\substack{p<N\\p\nmid N}}\log p\,W(m)
 \left(\log m-\sum_{d\mid m,\ d\le X}\Lambda(d)\right)
 +O(N^{11/12+o(1)}). \tag{1}
\]
此处及下文 \(p,q\) 指真素数。括号恰是 \(d\mid m,\ d>X\) 的 \(\Lambda(d)\) 之和，非负。删去其中的非一次幂成本至多
\(N^{1+o(1)}\sum_{X<q^j\le N,\ j\ge2}q^{-j}\ll N^{1+o(1)}X^{-1/2}\)，用至多 \(u^{1/2}\log_2 u\) 个不超过 \(u\) 的非一次幂分段即可。

在右端按 \(a,d\) 展开。模数 \(w=[a,d]\le R^2X=\sqrt N/L^{2B}\)，由于 \(p\nmid N\) 只留 \((d,N)=1\)。用通常无条件最大型 Bombieri–Vinogradov 定理，所用形式见 [R4 对最大型的核对](../abc-20261212-r4/reviews/C-signed.zh.md) 第 2 节。记 \(\mathcal E(w)=\max_{y\le N,(b,w)=1}|\theta(y;w,b)-y/\varphi(w)|\)。首项 \(\log(N-p)\) 用分部求和至 \(N-1\)，变差 \(O(L)\)，积分为 \(N(L-1)+O(L)\)。去掉 \(p\mid N\) 每个进程至多损失 \(L\) 的 \(\theta\) 权。按 \(r,t,d\mid w\) 计重，误差
\[
 \ll L\sum_{w\le\sqrt N/L^{2B}}\tau(w)^5(\mathcal E(w)+L)=o(N).
\]
确实 \(\mathcal E(w)+L\ll NL/w\)，\(\sum_{w\le N}\tau(w)^{10}/w\ll(1+L)^{1024}\) 可用 \(\tau^{10}\le d_{1024}\)，再用 Cauchy 和最大型定理取节省 \(L^{2000}\) 并相应放大 \(B\)。得到
\[
 N^{-1}\sum W(k)F_k=
 \sum_a\frac{\beta_a}{\varphi(a)}
 \left(L-1-\sum_{d\le X,(d,N)=1}\Lambda(d)\frac{\varphi(a)}{\varphi([a,d])}\right)+o(1). \tag{2}
\]

令 \(c_N=t_N-\sum_{\ell\nmid N}\log\ell/(\ell-1)^2\)，\(\gamma\) 为欧拉常数。\(a=1\) 时内和为 \(\log X-\gamma-c_N+O_A(L^{-A})\)，任意固定 \(A\) 成立。由素数定理分部求和与 \(-\zeta'/\zeta(1+u)=1/u-\gamma+O(u)\) 得 \(\sum_{d\le X}\Lambda(d)/d=\log X-\gamma+O_A(L^{-A})\)。去掉 \(\ell\mid N\) 损失 \(t_N+O(L/X)\)，改 \(1/d\) 为 \(1/\varphi(d)\) 在其余素数上增加 \(\log\ell/(\ell-1)^2\)，截尾误差 \(O(L/\sqrt X)\) 可按 \(\ell\le\sqrt X\) 与其余分开。

若 \(\ell\mid a\)，在 \(d=\ell^j\) 上分母改动再增加 \(\log\ell\,(\ell-2)\ell^{1-j}/(\ell-1)\)。求和至无穷为 \(\kappa_\ell\log\ell\)，其中 \(\kappa_\ell=1-1/(\ell-1)^2\)。合计尾误差 \(O(RL/X)\)，因 \(\ell\mid a\) 必有 \(\ell\le R\)。以上误差乘 \(\sum_a|\beta_a|/\varphi(a)\ll L^{O(1)}\) 后仍为 \(o(1)\)，取 \(A,B\) 充分大。注意 \(g'_1(\ell)/g_1(\ell)=-\kappa_\ell\log\ell\)。因此
\[
 N^{-1}\sum W(k)F_k=(\log Y-1+\gamma+c_N)Q(1)+Q'(1)+o(1). \tag{3}
\]

## 4　独立计算斜率模型

定义平方自由支撑的乘法函数 \(b_N\)，在 \(\ell\mid N\) 上为 \(-1\)，其余为 \(1/(\ell-2)\)。因 \((a,N)=1\)，
\[
 1_{(aj,N)=1}D(aj)=D(a)\sum_{d\mid j,(d,a)=1}b_N(d).
\]
写 \(B_a(s)=\mathfrak S_ND(a)a^{-s}\sum_{(d,a)=1}b_N(d)d^{-s}\)。逐素数直接得 \(B_a(s)=B_1(s)g_s(a),\ B_1(1)=1,\ B'_1(1)=c_N\)。对 \(z\ge N^{2/5}, z\le N,\ \nu=0,1\)，
\[
 \sum_{\substack{k\le z,\ a\mid k\\(k,N)=1}}
 \frac{\mathfrak S_ND(k)}k(1-\nu k/z)
 =(\log z+\gamma-\nu)B_a(1)+B'_a(1)
 +O\left(N^{o(1)}a^{-1}(a/z)^{1/4}\right). \tag{4}
\]
将 \(k=adn\) 代入，内和为 \(\log(z/(ad))+\gamma-\nu+O(ad/z)\)，尾和同样由 \(\sum_d|b_N(d)|d^{-1/2}\ll N^{o(1)}\) 控制，保留 \(1/4\) 次以吸收对数。因 \(a\le R^2\le N^{1/3}\)，乘 \(\beta_a\) 求和的误差 \(o(1)\)。取 \(z=Y,\nu=1\)，得到
\[
 \sum W(k)M_k=\sum W(k)F_k+o(N). \tag{5}
\]
若 \(Y\) 为整数，端点模型恰为零。

为算绝对量，均匀于偶数 \(b\le N^2,\ z\ge1\) 有
\[
 H_b(z)=\frac{\log z+\gamma+t_b}{\mathfrak S_b}+O(z^{-1/4}b^{o(1)}). \tag{6}
\]
确实其 Dirichlet 级数为 \(\zeta(1+s)\) 乘
\[
 \prod_{\ell\mid b}(1-\ell^{-1-s})
 \prod_{\ell\nmid b}(1+\ell^{-s}/(\ell-2))(1-\ell^{-1-s}).
\]
后者在零点的值为 \(1/\mathfrak S_b\)，对数导数为 \(t_b\)，系数绝对值乘 \(d^{1/4}\) 可和且总和 \(\ll b^{o(1)}\)。与调和和卷积，余项和尾项用 \((d/z)^{1/4}\) 控制即得。Mertens 估计与在 \(L^2\) 处分割给 \(t_b\ll\log L\)。由 \(h'_1(\ell)/h_1(\ell)=-\ell\log\ell/(\ell-1)\)，
\[
 \frac{-H'(1)}{H(1)}
 =\frac{\sum_l h_1(l)(\log l+t_l)}{H_N(R)}
 =(1/2+o(1))\log R .
\]
最后一步用 (6) 在 \([R^\rho,R]\) 上分部求和，固定 \(\rho>0\)，小段以单调性控制后令 \(\rho\downarrow0\)，避免在整个小段累计 \(b^{o(1)}\) 误差。故 (3)–(5) 分别给出
\[
 \sum W(k)F_k=(11/2+o(1))N\mathfrak S_N,\qquad
 \sum_{2\le k<Y} W(k)M_k=(9/2+o(1))N\mathfrak S_N. \tag{7}
\]

## 5　两端消去与超额个数

一致地，\(1\le k<Y,\ (k,N)=1\) 时
\[
 F_k\ll N\mathfrak S_ND(k)/k. \tag{8}
\]
实取 \(U=N/k\ge X\)，对 \(q\le U\) 的 \(q(N-kq)\) 用二维上筛，筛至 \(U^{1/20}\)，小素数值的例外至多 \(2U^{1/20}\)。每个素数上根数为上文所列，平方自由模 \(d\) 的余项至多 \(2^{\omega(d)}\)。固定筛参数例如层 \(U^{1/2}\) 与筛限 \(U^{1/20}\)，标准上界筛误差 \(\ll U^{1/2}\log^{O(1)}U\)，主项 \(\ll UD(kN)/\log^2 U\)。也可直接沿用 [短窗稿](C-half-gap.zh.md) 第 3 节的平方权证明。乘 \(L^2\) 并用 \(\log U\ge L/6\) 即得。

固定 \(0<\eta<1/20\)。对 \(2\le k\le N^\eta,\ (k,N)=1\)，所有 \(r\mid k\) 的平方自由项都小于 \(R\)，由 (6) 一致得
\[
 \lambda_r=\mu(r)\left(1-\frac{\log r-t_r}{\log R+\gamma+t_N}\right)+O(N^{-c_0})
\]
其中 \(c_0>0\) 绝对。因为 \(\log r-t_r\) 在平方自由数上可加，除 \(k=\ell^j\) 外对除数的主项和为零，素数幂时主项和 \(\ll \log\ell/L\)。故
\[
 \sum_{\substack{2\le k\le N^\eta\\(k,N)=1}}W(k)D(k)/k\ll\eta^2+o(1)
\]
由 \(\sum_{\ell\le z}\log^2\ell/\ell\ll\log^2 z\) 和高幂收敛可知。另一端用 (4) 在 \(z=Y,N^{5/6-\eta}\) 取 \(\nu=0\) 相减，得到
\[
 \sum_{\substack{N^{5/6-\eta}< k\le Y\\(k,N)=1}}W(k)D(k)/k=6\eta+o(1).
\]
由 (8) 两端实际行的贡献之和 \(\ll(\eta+\eta^2+o(1))N\mathfrak S_N\)，不必在 \(k\) 接近 \(Y\) 时对 \(F_k/M_k\) 作任何断言。

中段每行 \(W(k)F_k\le N^{1-\eta+o(1)}\)。若超额行少于 \(N^{\eta/2}\)，它们的和为 \(o(N)\)。其余中段由 (7) 的模型非负性，至多贡献
\((11/9-\epsilon)(9/2+o(1))N\mathfrak S_N\)。
所以 \(P(N)\ge F_1\ge(9\epsilon/2-O(\eta)-o(1))N\mathfrak S_N\)。先按 \(\epsilon\) 取足够小的 \(\eta\)，再令 \(\delta=\eta/2\)，即为第 1 节结论。实际上超额成立的区间可取更窄的 \((N^{2\delta},N^{5/6-2\delta}]\)。

## 6　为何能检出共同删点

在 (1) 右端删去 \(m=N-p>X\) 为素数的所有 \(p\)，每项 \(W(m)=1\)，故损失恰为 \(F_1\)。在 \(D(N)\) 有界的尺度，(8) 及 \(p,q<\sqrt N\) 任一端小的平凡界表明所删至多 \(O(N/L^2)\) 个。确实有无穷多这类 \(N\) 使损失 \(\gg N\)。在 \([Z,2Z]\) 内取模 12 分别为 1 和 11 的素数对，按素数定理总权 \(\gg Z^2\)。按和 \(N\) 聚合，\(\sum_{N\le4Z}D(N)^2\ll Z\)，由 \(D(n)^2\) 展开为平方自由除数和且局部增量 \(O(1/\ell)\) 可得。因此 (8) 排除 \(D(N)>K\) 的损失 \(\ll Z^2/K\)，取足够大固定 \(K\) 后必有 \(12\mid N,\ D(N)\le K,\ P(N)\gg N\)。

由非负性，对剩余的 \(p\ge\sqrt N\) 乘 \(1+O(1/\log p)\) 只会改变 \(o(N)\) 的总量，较小 \(p\) 总额至多 \(N^{1/2+o(1)}\)。故 [共同删点](C-same-set.zh.md) 中一侧删除并保持补项算术函数的操作不能保住 (3) 的原主项。这使用完整素数在一批小模上的加权误差，区别于仅有平移平均或反射 Liouville 矩。整个论证未用蓝题、红题、GRH 或 EH，也没有假设辅助行逐点满足模型。
