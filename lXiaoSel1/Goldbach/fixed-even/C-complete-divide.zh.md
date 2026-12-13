# C　先除掉权的因子，再对补数展开

[平权稿](C-complete.zh.md) 与 [连续权稿](C-profile.zh.md) 的分界 \(X\ge R\) 可以去掉。这里给出不同的完整素数求和式，并把两端消去推广到连续权。沿用平权稿的 \(P(N),F_k,M_k,D,\mathfrak S_N\)，尤其只取真素数且排除外层的 \(p\mid N\)。

## 1　固定偶数结论

任给 \(0<\epsilon<\log(4/3)\)，有固定 \(0<x<1/6,\ \delta,c>0\)，使每个充分大偶数 \(N\) 至少满足下列一项。

- \(P(N)\ge c N\mathfrak S_N\)。
- 取 \(X=N^x\)，则有至少 \(N^\delta\) 个 \(N^{2\delta}<k\le N^{1-x-2\delta},\ (k,N)=1\)，满足
\[
 F_k>(1+\log(4/3)-\epsilon)\,\mathfrak S_ND(k)(N/k-N^x).
\]

可将第二项的 \(F_k\) 换成 \(p+kq=N\) 的**全部有序真素数对数**超过
\[
 (1+\log(4/3)-\epsilon)\mathfrak S_ND(k)
 \frac{N/k}{\log N\log(N/k)}.
\]
为此先对加权版用 \(\epsilon/2\)，然后用 \(Xk/N\le N^{-2\delta}\) 及 \(\log p\log q\le\log N\log(N/k)\)。尚无逐 \(N\) 排除第二项的论证。

## 2　不要求 \(X\ge R\) 的恒等式

固定 \(0<x<1/6,\ \rho=1/4-x/2,\ X=N^x,\ Y=N/X,\ R=N^\rho/L^B,\ L=\log N\)。下文固定 \(B\) 充分大。对平权稿第 2 节的一般平方权 \(W\) 只要求 \(\lambda_1=1,\ |\lambda_r|\ll\tau(r)\)，支撑限制不变。写 \(m=N-p\)。直接交换整除条件，精确有
\[
 \sum_{\substack{d\mid m\\d>X}}\Lambda(d)W(m/d)
 =\sum_{a\mid m}\beta_a
 \left(\log(m/a)-\sum_{\substack{d\mid m/a\\d\le X}}\Lambda(d)\right). \tag{1}
\]
左边非负，右边允许 \(\beta_a\) 变号。取外层完整真素数 \(p<N,\ p\nmid N\) 的 \(\log p\) 和。一次幂部分恰为 \(\sum_k W(k)F_k\)，高幂成本 \(O(N^{1+o(1)}X^{-1/2})\)。若删去 \(m>X\) 为真素数的 \(p\)，即使 \(m\le R\)，(1) 左边仍为 \(\log m\,W(1)=\log m\)，完整损失恰为 \(F_1\)。

此时小模数是 \(ad\le R^2 X=\sqrt N/L^{2B}\)，不必取最小公倍数。按平权稿第 3 节同一最大型 BV 估计，模 \(w=ad\) 的每个 \(r,t,d\) 仍都整除 \(w\)。\(\log(m/a)\) 可在 \(m\ge1\) 上直接积分，变差不超过 \(L\)。所以
\[
 \frac1N\sum_k W(k)F_k
 =\sum_a\frac{\beta_a}{\varphi(a)}
 \left(L-1-\log a-
 \sum_{d\le X,(d,N)=1}\Lambda(d)\frac{\varphi(a)}{\varphi(ad)}\right)+o(1).
\]
若 \(\ell\mid a\)，对 \(d=\ell^j\) 内和局部因子从 \(1/\varphi(\ell^j)\) 变为 \(1/\ell^j\)。包括 \(-\log a\) 的总改动为
\[
 -\log\ell+\log\ell\sum_{\ell^j\le X}\left(\frac1{\varphi(\ell^j)}-\frac1{\ell^j}\right)
 =-\left(1-\frac1{(\ell-1)^2}\right)\log\ell + O(\log\ell/X).
\]
在 \(J=\lfloor\log X/\log\ell\rfloor\) 之后的差为 \(\ell^{-J}/(\ell-1)^2\ll1/X\)，包含 \(J=0\)。因此全体 \(a\) 的此类误差乘 \(|\beta_a|/\varphi(a)\) 后 \(o(1)\)，无须 \(R/X\) 变小。写 \(g_s,Q(s),c_N\) 如平权稿，则
\[
 \frac1N\sum_k W(k)F_k=(\log Y-1+\gamma+c_N)Q(1)+Q'(1)+o(1). \tag{2}
\]
同式对 \(M_k\) 成立。平权稿 (4) 的证明仅需 \(a/z\le N^{-c_1}\) 一致，其中 \(c_1>0\) 固定。这里 \(a\le N^{1/2}, z\ge N^{3/5}\) 足够。以上等式的 \(o(1)\) 也可按任意固定对数幂节省选取 \(B\)。

## 3　总量与斜率比

\(Z=\log R,\ t_r^*=\log r/Z\)。对固定严格正的 \(C^1[0,1]\) 函数 \(f\)，令
\[
 G_f=\sum_{r\le R}h_1(r)f(t_r^*),\qquad
 y_r(1)=\mu(r)h_1(r)f(t_r^*)/G_f.
\]
求和仍只取与 \(N\) 互素的平方自由数。由反演，\(|\lambda_r|\ll_f D(r)\)。记 \(I=\int_0^1 f,\ J_f=\int_0^1 f^2\)。连续权稿第 3 节的对角计算对任意固定 \(\rho>0\) 都成立，以下用 (2) 的精确导数再核算一次。由平权稿 (6) 对固定 \(u>0\) 有 \(H_N(R^u)/H_N(R)\to u\)，故用连续测试函数即得
\[
 G_f\sim ZI/\mathfrak S_N,\qquad Q(1)\sim \mathfrak S_N J_f/(ZI^2).
\]
固定 \(\lambda\) 作导数，\(\kappa_\ell=1-1/(\ell-1)^2\)。在 \(y_r=y_r(1)\) 处
\[
 y'_r(1)=-y_r\sum_{\ell\mid r}\kappa_\ell\log\ell
 -\sum_{\ell\nmid Nr,\ r\ell\le R}\kappa_\ell\log\ell\,y_{r\ell}.
\]
代入 \(Q=\sum_r y_r^2/h_s(r)\) 作导数，使用
\(\sum_{\ell\mid r}\ell\log\ell/(\ell-1)-2\sum_{\ell\mid r}\kappa_\ell\log\ell=-\log r+O(\log L)\)。
对角项除以 \(\mathfrak S_N\) 趋于 \(-I^{-2}\int_0^1 t f(t)^2dt\)。交叉项为
\[
 \frac2{G_f^2}\sum_r h_1(r)f(t_r^*)
 \sum_{\ell\nmid Nr,\ \ell\le R/r}
 \frac{\ell\log\ell}{(\ell-1)^2}\, f(t_r^*+\log\ell/Z).
\]
因 \(\kappa_\ell h_1(\ell)=\ell/(\ell-1)^2\)，Mertens 与分部求和给内和 \(Z\int_{t_r^*}^1 f(v)dv+O_f(1+\log L)\)，均匀于 \(r\)，删去 \(\ell\mid Nr\) 只损失 \(O_f(\log L)\)。所以交叉项除以 \(\mathfrak S_N\) 趋于 \(2I^{-2}\int_0^1 f(t)\int_t^1 f(v)dv\,dt=1\)。

令 \(A=(1-x)/\rho\)，则
\[
 \frac{\sum_k W(k)F_k}{N\mathfrak S_N}
 =1+T_f+o(1),\qquad
 \frac{\sum_{k\ge2} W(k)M_k}{N\mathfrak S_N}
 =T_f+o(1),\qquad
 T_f=\frac{\int_0^1(A-t)f(t)^2dt}{I^2}.
\]
平权给 \(T_f=A-1/2\)，比值 \(1+1/T_f\) 随 \(x\downarrow0\) 趋于 \(9/7\)。取 \(f(t)=1/(A-t)\)，由 Cauchy 给本族最小 \(T_f=1/\log(A/(A-1))\)，比值趋于 \(1+\log(4/3)\)。这里只按 \(\epsilon\) 先选固定 \(x>0\) 使比值与极限相差小于 \(\epsilon/2\)，不向 \(x=0\) 作一致性推断。

## 4　连续权的短端和长端

短端需避免把各个 \(\lambda_r\) 的小误差与过多除数直接累加。设 \(H_u=H_N(R^u)\)，\(\lambda_{r,u},W_u\) 是半径 \(R^u\) 的平权，支撑外补零。由 \(f(t)=f(1)-\int_t^1 f'(u)du\) 和有限反演的线性，
\[
 \lambda_r=\frac{f(1)H_1}{G_f}\lambda_{r,1}-
 \int_0^1 f'(u)\frac{H_u}{G_f}\lambda_{r,u}\,du.
\]
对除数求和再平方，以 Cauchy 控制
\[
 W(k)\ll_f W_1(k)+\int_0^1(H_u/G_f)^2 W_u(k)\,du.
\]
固定 \(0<\eta<1/20\) 并使 \(3\eta<\rho\)。在 \(u\ge3\eta/\rho,\ k\le N^\eta,\ (k,N)=1\) 时，\(R^u/k\ge N^{\eta}\) 对充分大 \(N\) 成立。平权稿 (6) 因而可用于所有平方自由 \(r\mid k\)，乘回 \(H_u/G_f\) 后得
\[
 \frac{H_u}{G_f}\lambda_{r,u}
 =\frac{\mu(r)}{\mathfrak S_N G_f}
 (uZ+\gamma+t_N-\log r+t_r)+O(N^{-c_\eta}),\qquad
 t_b=\sum_{\ell\mid b}\frac{\log\ell}{\ell-1}.
\]
所以在 \(2\le k\le N^\eta\) 除素数幂外主项消失，\(k=\ell^j\) 时其除数和 \(\ll_f\log\ell/L\)。乘 \(D(k)/k\) 后平方和贡献 \(\ll_f\eta^2+o(1)\)，常数可依赖固定 \(x\)。

当 \(u<3\eta/\rho\)，直接用全长非负模型的调和版本。平权稿 (4) 取 \(\nu=0,z=Y\)，有 \(Q_u(1)=1/H_u,\ 0\le Q'_u(1)/Q_u(1)\le uZ+O(\log L)\)。因此一致有
\[
 (H_u/G_f)^2\sum_{k\le Y,(k,N)=1}W_u(k)D(k)/k
 \ll_f \frac{L H_u}{\mathfrak S_N G_f^2}+o(1)\ll_f1.
\]
积分区间长 \(O_x(\eta)\)，故整个短端开销 \(O_{x,f}(\eta)+o(1)\)。长端在 \(z=Y,N^{1-x-\eta}\) 将调和式相减，开销 \(\eta LQ(1)/\mathfrak S_N+o(1)=O_{x,f}(\eta)+o(1)\)。同一上筛因为 \(N/k\ge N^x\)，给 \(F_k\ll_x N\mathfrak S_ND(k)/k\)。先固定 \(x,f\)，再取 \(\eta\) 充分小，两端真实贡献除以 \(N\mathfrak S_N\) 之和可压到 \(\epsilon T_f/4\) 以下。中段每行 \(W(k)F_k\le N^{1-\eta+o(1)}\)。若超额行不足 \(N^{\eta/2}\)，从总量减去其余行得 \(P(N)\ge F_1\ge(\epsilon T_f/4-o(1))N\mathfrak S_N\)。取 \(\delta=\eta/2\) 即得结论。

## 5　既有工作与未解处

本机 1982 年潘承洞论文读卡 记录了论文第 556、558–560 页按除数拆开加权表示，两个余项由 Bombieri 处理，留下第三个余项。本稿与之共有完整素数、小模平均和除数恒等式。这里用 (1) 同时接触 \(p+kq=N\) 的多条正权行，以去掉 \(k=1\) 后的**超额个数**作消费者。没有从读卡断言两种余项等价，也没有证明潘文所余项。与 [R4 的符号分割](../abc-20261212-r4/C/signed.zh.md) 相比，此处不把素数判别化成 Liouville 符号，而直接计算带 \(\log q\) 的全斜率均值。既有二维上筛只给依赖于 \(x\) 的逐行大常数，没有推出第 1 节所需的罕见超额。此处只作局部方法比较，不主张首创。
