# C　平滑混合模数只留下另一侧的固定粗数

沿用 [标记稿](C-complete-pan-mark.zh.md) 的 \(0<\rho,\ 1/2<\theta,\ \rho+\theta<17/33\) 和 [双大除数稿](C-complete-pan.zh.md) 的 \(\psi,\lambda=\mu*\psi\)。令 \(W\in C^{600}(\mathbb R)\) 支撑在 \([1/2,\theta]\)，\(G\in C^1[0,1]\)，均为固定函数。记
\[
 K_W(x)=\sum_{d\mid x}\lambda(d)W(\log d/L),\qquad
 F_G(y)=\sum_{e\mid y}\lambda(e)G(\log e/L).
\]
则
\[
 \boxed{
 [K_W,F_G]=
 \sum_{\substack{x+y=N,\ x,y\in I\\P^-(y)>N^\rho}}
 K_W(x)F_G(y)+O_{W,G,\rho,\eta,\theta}(N L^{-2.3}).}\tag{1}
\]
因而对每个这样的平滑混合权，右侧只需处理最多 \(\lfloor 1/\rho\rfloor\) 个真素因子组成的整数 \(y\)。最上端 \(G(1)\) 可以非零。这里的 \(600\) 只是便于验证的固定阶数。没有对任意尖锐长边 \(J\) 声称同等删减。

## 1　中等素因子与很小素因子分开处理

取
\[
 Z=\exp(L^{.01}),\qquad Y=\exp(L^{.99}),\qquad
 \mathcal P=\{p:Z\le p\le N^\rho\}.
\]
充分大时 \(Y<N^{\eta/10}\) 且 \(Y<N^\rho\)。标记稿 (1) 在两边的任意区间上一致，故按 \(W,G\) 作两次分部求和，含 \(p\in\mathcal P\) 的 \(y\) 的有符号贡献小于 \(N\) 乘任意对数负幂。余下要删的 \(y\) 无该范围内的素数，但至少含一枚 \(p<Z\)。下面对这部分直接估绝对值。

写 \(x=rs\)，其中 \(r\) 只含 \(\le Y\) 的素因子，\(s\) 与它们互素。对 \(i\mid r,\ j\mid s\) 有
\(\lambda(ij)=\mu(i)\lambda(j)\)，因为 \(\psi\) 只支撑于素因子至少 \(N^{\eta/10}\) 的整数。并且 \(|\lambda(j)|\ll_\eta1\)，因 \(j\le N\) 最多只有 \(10/\eta\) 枚如此大的素因子，\(\psi\) 的非零除数至多用其中三枚。若 \(r\) 至少有 600 个不同素因子，任取其中 600 枚。在 \(i\) 的和中对这些素数做差分，每步位移为 \(\log p/L\le L^{-.01}\)。由反复积分，
\[
 |K_W(x)|\ll_{\eta,W}L^{-6}\tau(x).
\]
其余位置仍有 \(|K_W(x)|\ll_{\eta,W}\tau(x)\)。这里并未假设 \(r\) 平方自由，因 \(i\) 含平方因子时 \(\mu(i)=0\)。同理对所要删的 \(y\)，只取一枚 \(p<Z\) 做一次差分就有
\[
 |F_G(y)|\ll_{\eta,G}L^{-.99}\tau(y).
\]
当然也有无条件的 \(|F_G(y)|\ll_{\eta,G}\tau(y)\)。前一类 \(x\) 的总贡献即便只用此平凡界也至多
\(O(NL^{-3})\)，因 \(\sum_{n\le N}\tau(n)^2\ll NL^3\)。

## 2　两项四次矩

令 \(\mathcal X\) 表示 \(x\le N\) 中至多有 599 枚不同的 \(\le Y\) 素因子者，\(\mathcal Y\) 表示 \(y\le N\) 中无 \(\mathcal P\) 素因子者。两者都对取除数封闭。对其中任一集合 \(\mathcal D\)，
\[
 \sum_{n\in I\cap\mathcal D}\tau(n)^4
 \ll \frac NL \sum_{m\le N,\ m\in\mathcal D}\frac{\tau(m)^4}m .
\]
确实先乘 \(\log n\asymp L\)，再按 \(\log n=\sum_{p^j\parallel n}j\log p\) 分开，令 \(n=p^j m\)。对固定 \(m\) 放宽 \(p^j\le N/m\) 即可，因为
\(\sum_{p^j\le t} j(j+1)^4\log p\ll t\)，由 Chebyshev 界及 \(j\ge2\) 部分的平方根节省得到。

对 \(\mathcal X\)，小素数部分至多 599 枚，调和权总成本为 \(O((1+\log L)^{599})\)，由
\(\sum_{j\ge1}(j+1)^4/p^j=16/p+O(1/p^2)\)
及 Mertens 定理得到。大于 \(Y\) 的素数部分放宽为 Euler 积，成本至多
\(O((L/\log Y)^{16})=O(L^{.16})\)。对 \(\mathcal Y\)，两段 Euler 积的成本至多
\(O_\rho((\log Z)^{16})=O_\rho(L^{.16})\)。因此
\[
 \sum_{x\in I\cap\mathcal X}\tau(x)^4+
 \sum_{y\in I\cap\mathcal Y}\tau(y)^4
 \ll N L^{-.84+o(1)}. \tag{2}
\]

## 3　交集的两余类上筛

若 \(x\in\mathcal X,\ N-x\in\mathcal Y\)，令 \(f\) 为所有在 \([Z,Y]\) 中整除 \(x\) 的不同素数之积，至多 599 枚，故 \(f\le Y^{599}=N^{o(1)}\)。固定 \(f\)，令 \(x=f m\)。对 \(Z\le p\le Y,\ p\nmid fN\)，须同时去掉 \(m\equiv0,N\bar f\bmod p\) 这两个不同的余类。于是这样的 \(x\) 个数至多
\[
 \ll \frac Nf \prod_{\substack{Z\le p\le Y\\p\nmid fN}}(1-2/p)
 +O(N^{1/3}).
\]
以下给出直接平方筛验证。取平方自由 \(d\le R=N^{1/10}\) 只用这些素数，局部密度 \(g(p)=2/p\)，\(h(p)=g(p)/(1-g(p))\)。在维数二的 Selberg 平方权中取
\(G_0=\sum_{d\le R} h(d)\)，对角坐标 \(y_d=\mu(d)h(d)/G_0\)，即 \(y_d=\sum_{d\mid k}\xi_k g(k)\)。有限反演得 \(\xi_1=1\)、\(|\xi_k|\le\prod_{p\mid k}(1-2/p)^{-1}\le N^{o(1)}\)，且二次型
\(\sum \xi_j\xi_k g([j,k])=\sum y_d^2/h(d)=1/G_0\)，由
\(1/g((j,k))=\sum_{d\mid(j,k)}1/h(d)\) 即得。每个合并模数上取整误差至多 \(2^{\omega([j,k])}\)，总计 \(R^2N^{o(1)}\)。将全体 \(h(d)\) 按总和标准化，素数独立入选概率为 \(2/p\)，故 \(\log d\) 的期望至多 \(2\sum_{p\le Y}\log p/p\ll\log Y=o(\log R)\)。由 Markov 不等式，\(G_0\) 至少占全乘积一半，证明上式。

排除 \(fN\) 的额外因子为 \(1+o(1)\)，因为 \(p\ge Z\) 且 \(\omega(fN)=O(L)\)。又 \(\sum_f1/f\ll(1+\log L)^{599}\)，所有取整误差相加仍是 \(O(N^{1/3+o(1)})\)。由 Mertens 定理得到
\[
 \#\{x\in I:x\in\mathcal X,\ N-x\in\mathcal Y\}
 \ll N (\log Z/\log Y)^2 L^{o(1)}
 =N L^{-1.96+o(1)}. \tag{3}
\]

## 4　合并和适用边界

对尚需删除的点用 \((4,4,2)\) 的 Hölder 不等式并代入 (2)、(3)，总绝对贡献至多
\[
 \ll L^{-.99}\big(NL^{-.84+o(1)}\big)^{1/2}
                 \big(NL^{-1.96+o(1)}\big)^{1/2}
 =N L^{-2.39+o(1)}.
\]
与中等素因子的有符号消去合并，得到 (1)。右侧若 \(y\) 有平方因子，则其素数底至少为 \(N^\rho\)，可按总数 \(O(N^{1-\rho})\) 和逐点次幂权忽略。因而可在固定有限阶有序单纯形上讨论长边的权。仍须处理 \(x\) 的真实行及 \(P^-(y)>N^\rho\) 部分，尤其平衡半素数与三素数。这一删除没有证明混合项本身小于逐偶数门槛。
