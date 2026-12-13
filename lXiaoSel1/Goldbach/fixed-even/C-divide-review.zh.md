# C　先除筛权因子与连续权的独立复核

**二择一、幂数量级和无权计数版均通过。** [定稿](C-complete-divide.zh.md) SHA-256 为 `9FFCDD6D1035FA8A4B824096013F8514FB6BFAF12B5DBD87C6259BB2CC644054`。下文复核其 \(\epsilon\) 先于 \(x,\delta,c\) 的量词。给定 \(0<\epsilon<\log(4/3)\)，可以选固定 \(0<x<1/6,\ \delta,c>0\)，对每个充分大偶数，若 \(P(N)<cN\mathfrak S_N\)，则至少 \(N^\delta\) 个互素斜率 \(N^{2\delta}<k\le N^{1-x-2\delta}\) 满足原稿的严格超额。这里“互素”只指各 \(k\) 与 \(N\) 互素。**仍缺排除这些超额行的估计。**

## 1　去掉 \(X\ge R\) 的依据

沿用[平权稿](C-complete.zh.md)及其[独审](C-complete-review.zh.md)的真权、局部因子、异常行和最大型 BV。令 \(m=N-p,\ X=N^x,\ Y=N/X,\ \rho=1/4-x/2,\ R=N^\rho/L^B,\ L=\log N,\ Z=\log R\)。在
\[
 \sum_{d\mid m,\ d>X}\Lambda(d)W(m/d)
\]
中展开 \(W(m/d)=\sum_{a\mid m/d}\beta_a\)。这里 \(a\mid m/d\) 等价于 **\(ad\mid m\)**，允许 \(a,d\) 共有素因子。固定 \(a\) 后补全 \(\sum_{d\mid m/a}\Lambda(d)=\log(m/a)\)，即得原稿 (1)。这避开了在 \(X<R\) 时一般失效的 \(W(m/d)=W(m)\)。单素数补项 \(m>X\) 只给 \(\log m\,W(1)\)。高次幂总费用 \(\ll N^{1+o(1)}X^{-1/2}\)，不必要求 \(x\) 随 \(N\) 下降。

已排除 \(p\mid N\)，故只保留 \((ad,N)=1\)。模数 \(w=ad\le R^2X=\sqrt N/L^{2B}\)，所有产生该项的 \(r,t,d\) 都整除 \(w\)。权的重数及 \(\theta\) 前缀误差仍由平权稿同一 BV 估计支付。\(\log(m/a)\) 可在 \(1\le m\le N\) 使用，哪怕 \(m<a\) 时延拓取负数，所计进程在这段没有 \(a\mid m\) 的点；总变差与端值仍为 \(O(L)\)。主积分为 \(N(L-1-\log a)+O(L)\)。

若素数 \(\ell\mid a\)，则 \(\varphi(a)/\varphi(a\ell^j)=\ell^{-j}\)。原内和相对 \(a=1\) 的变动连同 \(-\log a\) 在此处为
\[
 -\log\ell+
 \frac{\log\ell}{(\ell-1)^2}(1-\ell^{-J}),
 \qquad J=\lfloor\log X/\log\ell\rfloor .
\]
因 \(X<\ell^{J+1}\)，有 \(\ell^{-J}/(\ell-1)^2\ll X^{-1}\)，\(J=0\) 亦成立。补足后的量正是 \(g'_1(\ell)/g_1(\ell)\)。总修正误差每个 \(a\) 至多 \(O(\log a/X)\)，乘 \(\sum_a |\beta_a|/\varphi(a)\ll L^{O(1)}\) 仍幂小。模型的调和卷积误差按[独审第 1 节](C-complete-review.zh.md)在任意 \(z\ge N^{3/5}\) 可取 \(O(N^{o(1)}R/\sqrt z)=o(1)\)。因此真和与模型和同为
\[
 N\{(\log Y-1+\gamma+c_N)Q(1)+Q'(1)\}+o(N).
\]
模型的 \(k=Y\) 端点若出现，权 \(N/k-X=0\)，不需要定义该点的相对偏差。

## 2　变分系数

为便于核对先按 \(I=\int_0^1 f=1\) 归一，这不改变 \(\lambda\)。\(h=h_1,\ u_r=\log r/Z\)。由平权稿 (6)，\(\sum h(r)\delta_{u_r}\) 除以 \(Z/\mathfrak S_N\) 弱收敛至均匀测度。记 \(y_r(s)=\sum_{r\mid d}\lambda_d g_s(d)\)，仅在 \(s=1\) 处以 \(y_r(1)=\mu(r)h(r)f(u_r)/G_f\) 规定系数。求导时固定 \(\lambda\)。\(Q(s)=\sum y_r(s)^2/h_s(r)\) 的导数有两类项。

1. 同一 \(r\) 上的系数为
\(\sum_{\ell\mid r}[\ell/(\ell-1)-2\kappa_\ell]\log\ell=-\log r+O(\log L)\)，其中 \(\kappa_\ell=1-1/(\ell-1)^2\)。除以 \(\mathfrak S_N\) 后趋于 \(-\int_0^1 u f(u)^2du\)。
2. \(r,r\ell\) 的项为正，原因是 \(y'_r\) 中有负号，而 \(\mu(r\ell)=-\mu(r)\)。内和系数 \(\kappa_\ell h(\ell)=\ell/(\ell-1)^2\)。其带 \(\log\ell\) 的素数和在 \(\ell\le R^v,\ \ell\nmid rN\) 上为 \(vZ+O(1+\log L)\)，一致于 \(0\le v\le1,\ r\le R\)。因此对 \(C^1\) 函数分部求和给稿中余项。交叉项除以 \(\mathfrak S_N\) 后的极限为 \(2\int_{u<v}f(u)f(v)\,du\,dv=1\)。

故写 \(A=(1-x)/\rho\)，总量除以 \(N\mathfrak S_N\) 趋于 \(1+T_f\)，而模型去掉 \(k=1\) 后趋于 \(T_f=\int_0^1(A-u)f(u)^2du\)。Cauchy 给
\[
 T_f\ \ge\ \left(\int_0^1\frac{du}{A-u}\right)^{-1}
 =\frac1{\log(A/(A-1))},
\]
等号由归一化的 \(1/(A-u)\) 达到。在该函数族内最优比值为 \(1+\log(A/(A-1))\)。\(x\downarrow0\) 时 \(A\downarrow4\)，从下方逼近 \(1+\log(4/3)\)。这没有给出 \(x=0\) 的端点声明，也没有对任意依赖素因子结构的筛权证明全局最优性。

## 3　两端和条数

对 \(C^1\) 正 \(f\)，原稿的分层反演可直接在每个 \(y_r\) 处检查。半径 \(R^u\) 的平权乘 \(H_u\) 后，该坐标为 \(\mu(r)h(r)1_{u_r\le u}\)。将 \(f(1)-\int_{u_r}^1 f'(v)\,dv\) 代回正好给原稿系数。平方前先对 \(r\mid k\) 求和再 Cauchy，故积分上界确实带 \((H_u/G_f)^2\)。

- 取 \(0<\eta<1/20,\ 3\eta<\rho\)。\(u\ge3\eta/\rho\) 时 \(R^u/k\ge N^{2\eta}/L^B\ge N^\eta\) 对 \(k\le N^\eta\) 成立。用平权稿 (6) 后，缩放的 \(\lambda_{r,u}\) 主项是 \(\mu(r)\) 乘常数加素因子可加函数。至少两个不同素因子时除数和消去，所有误差项即使乘 \(\tau(k)\) 仍幂小。素数幂行由 \(\sum_{\ell\le N^\eta}\log^2\ell/\ell\ll(\eta L)^2\) 支付，费用 \(O_{x,f}(\eta^2)+o(1)\)。
- \(u<3\eta/\rho\) 时不应用短端展开。调和模型取 \(z=Y\)，由 \(Q_u=1/H_u,\ Q'_u/Q_u\le uZ+O(\log L)\) 及 \(H_u\le H_1\asymp G_f\asymp Z/\mathfrak S_N\)，缩放后的全调和质量 \(\ll_{x,f} L H_u/(\mathfrak S_NG_f^2)+o(1)\ll_{x,f}1\)。这是对变动 \(u\) 一致的上界，包含 \(u=0\)。积分费用 \(O_{x,f}(\eta)\)。
- 长端两个调和模型相减，导数项完全抵消，留下 \(\eta L Q(1)/\mathfrak S_N+o(1)=O_{x,f}(\eta)+o(1)\)。转到真和用逐行上筛 \(F_k\ll_x N\mathfrak S_ND(k)/k\)，仅需 \(\log(N/k)\ge xL\)。不要求 \(k\) 靠近 \(Y\) 时有逐行相对上界。

给定 \(\epsilon\) 后先使 \(1+1/T_f>1+\log(4/3)-\epsilon/2\)，再取 \(\eta\) 使两端真和费用小于 \(\epsilon T_f/4\)。每条中段贡献至多 \(N^{1-\eta+o(1)}\)，故不足 \(N^{\eta/2}\) 条超额行只贡献 \(o(N)\)。其余中段最多贡献 \((1+\log(4/3)-\epsilon)(T_f+o(1))N\mathfrak S_N\)，从而 \(P(N)\ge F_1\ge(\epsilon T_f/4-o(1))N\mathfrak S_N\)。取 \(\delta=\eta/2\) 即得所述幂数量级。无权计数先对加权结论用 \(\epsilon/2\)，然后除以 \(L\log(N/k)\)，利用 \(Xk/N\le N^{-2\delta}\) 及放回删去的真素数对即可保留严格缺口。

## 4　只要求连续时的补充核查

原稿限定严格正 \(C^1\)，已覆盖最优轮廓。若将“连续”按固定严格正 \(C^0\) 理解，结论也可保留。第 2 节交叉项用连续函数的分段常数逼近，内层归一化误差一致为 \(o(1)\)，因为移位函数族共享连续模与有界性。对归一化 \(\int f=\int g=1\) 的两函数取差系数 \(\lambda(f)-\lambda(g)\)，令 \(W_\Delta\) 为该差系数的除数和平方。此时第一系数为零，模型的调和展开及对角公式仍适用，不使用第一系数等于 1。\(y_r\) 的归一化轮廓一致趋于 \(f-g\)，故交叉极限为 \((\int(f-g))^2=0\)，有
\[
 \sum_{k\le Y,\ (k,N)=1}\frac{D(k)}k\,W_\Delta(k)
 =\int_0^1(A-u)(f(u)-g(u))^2\,du+o(1).
\]
给定容差，先取固定正 \(C^1\) 函数 \(g\) 一致逼近 \(f\) 并归一化。短端用 \(W_f\le2W_g+2W_\Delta\)，差项用非负全和上界，最后取 \(\eta\) 足够小。这只给可压至任意小的费用，无须声称一般连续函数具有 \(O_f(\eta)\) 的速度。

本页只核稿件中的数学推论。未作优先权审定、发布、编译或整体哥德巴赫验收。
