# C　平滑混合权与固定粗数限制的复核

核对 [C-complete-pan-smooth.zh.md](C-complete-pan-smooth.zh.md)，SHA-256 `CFC24453FACE2D3202BB8B18B065C2A8B41969EA43E209AA70DE02E7A6AF0233`。沿用[标记稿的独立复核](C-pan-mark-review.zh.md)。冻结稿式 (1) 对所列固定函数成立。其新增结论是把长边上的 \(y\) 限至 \(P^-(y)>N^\rho\)，包括 \(G(1)\ne0\) 的情形。误差估计需要控制两侧权函数的导数，不能直接替换[不重叠剩余式](C-pan-mark-review.zh.md)中的硬区间。

## 1　标记消去与差分

仍取 \(L=\log N,\ Z=\exp(L^{.01}),\ Y=\exp(L^{.99})\)。因 \(\eta,\rho>0\) 固定，对充分大 \(N\) 有 \(Z<Y<\min(N^{\eta/10},N^\rho)\)。\(W\) 支撑在 \([1/2,\theta]\) 对应 \(Q<d\le N^\theta\)，故[标记稿](C-complete-pan-mark.zh.md)的两边区间一致估计可用。分别对 \(W(\log d/L)\) 与 \(G(\log e/L)\) 作 Abel 求和，代价至多为两函数的上确界及总变差之和的乘积。含中等素因子的 \(y\) 的贡献有任意对数幂节省。

对 \(j\le N\)，能参与非零 \(\psi(b)\) 的 \(p\mid j\) 均至少 \(N^{\eta/10}\)，至多 \(10/\eta\) 枚不同素数。\(b\) 只能是其中两枚或三枚的平方自由乘积，故 \(\lambda(j)=O_\eta(1)\)。对 \(i,j\) 互素且 \(i\) 的所有素因子小于 \(N^{\eta/10}\)，有 \(\lambda(ij)=\mu(i)\lambda(j)\)。不需 \(i\) 平方自由。

若 \(x\) 有至少 600 个不同的 \(\le Y\) 素因子，任取其中 600 枚 \(p_i\)，把其完整素数幂从 \(x\) 剔除后剩下 \(x_0\)。对每个 \(j\mid x_0\)，原除数和只余 \(\lambda(j)\) 乘 600 次函数差分，步长 \(h_i=\log p_i/L\)。高次素数幂项因 Möbius 因子为零而消失。反复用微积分基本定理，
\[
 \left|\prod_i(1-\mathsf T_{h_i}) W(\log j/L)\right|
 \le \|W^{(600)}\|_\infty \prod_i h_i\le \|W^{(600)}\|_\infty L^{-6},
 \qquad \mathsf T_h W(t)=W(t+h).
\]
所以 \(|K_W(x)|\ll L^{-6}\tau(x)\)。对任一含 \(p<Z\) 的 \(y\) 同理做一次差分，得 \(|F_G(y)|\ll L^{-.99}\tau(y)\)。所用 \(G\) 的两自变量均在 \([0,1]\)，无需在端点外延拓。第一类 \(x\) 配任意 \(y\) 时，用 \(\sum_{n\le N}\tau(n)^2\ll NL^3\) 和 \(|F_G(y)|\ll\tau(y)\) 已得 \(O(NL^{-3})\)。

## 2　取除数封闭的两个集合

记 \(\mathcal X\) 为至多有 599 枚不同的 \(\le Y\) 素因子的整数集合，\(\mathcal Y\) 为无 \([Z,N^\rho]\) 内素因子的整数集合。二者均对取除数封闭。对任一集合 \(\mathcal D\)，将 \(\log n=\sum_{p^a\parallel n}a\log p\) 代入四次矩。写 \(n=p^a m\)，因 \((p,m)=1\) 得 \(\tau(n)^4=(a+1)^4\tau(m)^4\)。只在此后放宽 \(p^a\le N/m\) 及 \(m\in\mathcal D\)，从而
\[
 \sum_{n\in I\cap\mathcal D}\tau(n)^4
 \ll L^{-1}\sum_{m\le N,\ m\in\mathcal D}\tau(m)^4
 \sum_{p^a\le N/m}a(a+1)^4\log p
 \ll \frac NL\sum_{m\le N,\ m\in\mathcal D}\frac{\tau(m)^4}m .
\]
最后一步的素数幂和在 \(p^a\le t\) 上至多 \(O(t)\)。\(a=1\) 用 Chebyshev 界，\(a\ge2\) 的总量 \(O(\sqrt t(1+\log t)^6)=O(t)\)。

局部非平凡和 \(u(p)=\sum_{a\ge1}(a+1)^4 p^{-a}=16/p+O(1/p^2)\)。对 \(\mathcal X\) 的小素因子，截到 599 个不同素数后只付
\(\sum_{i=0}^{599}(\sum_{p\le Y}u(p))^i/i!\ll(1+\log L)^{599}\)。
其余 Euler 积至多 \(O((\log N/\log Y)^{16})=O(L^{.16})\)。对 \(\mathcal Y\) 的两段 Euler 积用 \(O_\rho((\log Z)^{16})=O_\rho(L^{.16})\)。故两集合的四次矩均 \(\ll NL^{-.84+o(1)}\)。

## 3　两余类筛与相交规模

若 \(x\in\mathcal X,\ N-x\in\mathcal Y\)，取 \([Z,Y]\) 内整除 \(x\) 的不同素数的完整集合，其乘积为 \(f\le Y^{599}=N^{o(1)}\)。对 \(m=x/f\)，每个 \(Z\le p\le Y,\ p\nmid fN\) 必须同时避开 \(0\) 与 \(N\bar f\bmod p\)。两者相异。略去 \(p\mid fN\) 的条件只会扩大上界。

取 \(R=N^{1/10}\)，对这些筛素数令 \(g(p)=2/p,\ h(p)=2/(p-2)\)。在由这些素数生成的平方自由 \(d\le R\) 上令 \(G_0=\sum h(d)\)。有限反演给出
\[
 \xi_k=\frac{\mu(k)}{g(k)G_0}\sum_{k\mid d,\ d\le R} h(d).
\]
有 \(\xi_1=1\)，甚至 \(|\xi_k|\le1\)，因为
\(G_0\ge\prod_{p\mid k}(1+h(p))\sum_{t\le R/k,\ (t,k)=1}h(t)\)，且 \(h(k)/g(k)=\prod_{p\mid k}(1+h(p))\)。按 \(1/g((j,k))=\sum_{d\mid(j,k)}1/h(d)\) 对角化，平方权密度正好为 \(1/G_0\)。CRT 的余项至多
\(\sum_{j,k\le R}2^{\omega([j,k])}\le(\sum_{j\le R}\tau(j))^2\ll R^2 L^2\)。

在无截断乘积上，按质量 \(h(d)\) 归一后 \(p\) 的出现概率为 \(2/p\)，\(\log d\) 的期望 \(O(\log Y)=o(\log R)\)，故 \(G_0\) 保留至少一半乘积。删去 \(p\mid fN\) 的局部代价 \(\exp(O(L/Z))=1+o(1)\)。Mertens 乘积给
\[
 1/G_0\ll \prod_{Z\le p\le Y}(1-2/p)\ll(\log Z/\log Y)^2=L^{-1.96}.
\]
对可行 \(f\) 求和，\(\sum_f1/f\ll(1+\log L)^{599}\)，个数至多 \(Y^{599}\)。故交集规模 \(\ll NL^{-1.96+o(1)}\)。这里用的是逐整数两余类上筛，没有将两个边际计数相乘。

## 4　合并

对剩余 \(x\in\mathcal X,\ y\in\mathcal Y\) 且 \(p<Z\) 整除 \(y\) 的点，用一次差分及 \((4,4,2)\) 的 Hölder 不等式。总损失为
\[
 O\left(L^{-.99}(NL^{-.84+o(1)})^{1/4+1/4}
                  (NL^{-1.96+o(1)})^{1/2}\right)
 =O(NL^{-2.39+o(1)}).
\]
加回中等标记的有符号估计及 600 次差分的 \(O(NL^{-3})\)，即得稿中 \(O(NL^{-2.3})=o(U)\)。留下的 \(y\) 含大素数平方时，可按 \(\sum_{p>N^\rho}N/p^2\ll N^{1-\rho}\) 与逐点除数界忽略。其余确实只含固定有限枚真素数，尚未控制这些 \(y\) 配对下的 \(K_W(x)\)。特别是 \(W\) 的 600 阶导数进入常数，不能从固定光滑权自动推到随 \(N\) 逼近硬窗的权。
