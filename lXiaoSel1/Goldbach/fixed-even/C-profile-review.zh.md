# C 审稿　连续 Selberg 权与同点斜率

**独审通过。** [C-profile.zh.md](C-profile.zh.md) 的 SHA-256 为 658A6C7B881997A07CAE94240D5FB115506DC0D4F023CAF916CE1A97ACAD7D3F。复算支持其必要条件，包括排除 \(k>Y/2\)。所用分布输入是普通的最大型 Bombieri–Vinogradov（BV），不要求逐模主项。在固定分界和稿中正 \(C^1\) 形状类里，优化正确。这里没有给每个斜率的真数上界来排除另一个分支。下文第 4 节另有一条本次推导的加强，须由非作者另审。本审未编译或外发。

沿用 \(L=\log N,\ X=N^{1/6},\ Y=N/X,\ R=X/L^B,\ Z=\log R\) 和原稿的 \(\mathcal S,\lambda,W,g,h,B_0,Q,D\)。所有渐近均对充分大偶数 \(N\)，\(B\) 取足够大的固定数。

## 1　展开真实行和 BV

1. 在不超过 \(R\)、平方自由、与 \(N\) 互素的向下封闭集合上，倍数反演给
\[
 \lambda_dg(d)=\frac{\mu(d)h(d)}G
 \sum_{\substack{a\le R/d\\(a,d)=1}} h(a) f(t_{da}) .
\]
内和至多 \((\max f/\min f)G\)，故 \(\lambda_1=1\) 且 \(|\lambda_d|\ll_f h(d)/g(d)\)。乘积分界在 \(L\) 处，Mertens 上界与大因子数 \(\le\log d/\log L\) 给 \(h(d)/g(d)\ll(1+\log\log N)^C\)。因此 \(W(k)\ll \tau(k)^2(1+\log\log N)^{2C}=N^{o(1)}\) 对 \(k\le N\) 一致。平方非负允许最后取加权平均。
2. \(n=N-p\) 且 \(q>X>R\) 时，\(W(n/q)=W(n)\)，即使 \(q^2\mid n\) 也如此。若 \((k,N)>1\) 且 \(p+kq=N\)，必有 \(p\mid N\)，全体此类行费用至多 \(N^{o(1)}\)。若改用[平权稿](C-complete.zh.md) 的 \(p\nmid N\) 约定，在 \((k,N)=1\) 行中被删的仅有 \(p=q\mid N\)，同样可忽略。扣除 \(a\le X\) 的 \(\Lambda(a)\) 后，大素数幂的费用用整数倍数计数。对 \(p>\sqrt X\) 以 \(2/p^2\) 求和，对 \(p\le\sqrt X\) 从首个超过 \(X\) 的幂开始，每枚至多 \(2/X\)，合计 \(O(X^{-1/2})\)，附带对数和 \(W\) 仍有幂次节省。
3. 展开后模数 \(m=[d,e]\) 或 \([d,e,a]\)，最大 \(R^2X=N^{1/2}/L^{2B}\)。若 \((a,N)>1\) 仅可能出现前述例外素数。其余用
\[
 E_m=\max_{y\le N}\left|\theta(y;m,N)-y/\varphi(m)\right| .
\]
对 \(\log(N-p)\) 在 \(p\le N-1\) 做分部求和只费 \(O(L)\)，积分为 \(N(L-1)+O(1)\)。同余组的 \(d,e,a\) 均是 \(m\) 的约数，故总误差至多 \(L^{O(1)}\sum_m\tau(m)^3E_m\)。对 \((m,N)=1\) 用 Cauchy，一因子平方由 \(\sum_m E_m\ll_A N/L^A\) 控制，另一因子平方至多
\[
 \sum_m \tau(m)^6 E_m\ll N L^2\sum_{m\le N}\tau(m)^6/m\ll N L^{66}.
\]
末步用 \(\tau^6\le\tau_{64}\)。先固定要求的节省再选 \(B\)。若 BV 给的是 \(\psi\)，每模改用 \(\theta\) 费 \(O(\sqrt N L^2)\)，总模数仍可由 \(B\) 吸收。最大型的同余类可以随 \(N\) 改变。
4. 写 \(l=[d,e]\)。\(p^j\le X\) 时，\(1/\varphi([l,p^j])\) 相对 \(g(l)\) 的系数在 \(p\nmid l\) 时为 \(g(p)p^{1-j}\)，在 \(p\mid l\) 时为 \(p^{1-j}\)。差恰是 \((1-g(p))p^{1-j}\)。因 \(p\mid l\) 保证 \(p\le R<X\)，一次项全有，符号是扣减。高次项须用下一节的有号 \(Q_p\) 界。

## 2　模型与二次型

- \(B_0(lj)=B_0(l)(1*c_l)(j)\) 在各个素幂上成立。写 \(A_l(s)=\sum c_l(a)/a^s\)。逐素数相消，2 处是 \(2(1-1/2)=1\)，\(p\mid l\) 处是 \(p(p-2)(p-1)^{-2}\cdot (p-1)/(p-2)\cdot p^{-1}=1/(p-1)\)，故 \(\mathcal S(N)B_0(l)A_l(1)/l=g(l)\)。对数导数 \(A_l'(1)/A_l(1)\) 在 \(p\mid N\) 处给 \(+\log p/(p-1)\)，在 \(p\nmid lN\) 处给 \(-\log p/(p-1)^2\)。加上 \(-\log l\) 才是原稿的局部 \(-(1-g(p)^2)\log p\)。
- \(y=Y/l\) 至少为 \(N^{1/2}\)。调和展开的短尾与端点费可由 \(\sum |c_l(a)|a^{-1/2}\ll N^{o(1)}\) 支付，因 \(p\nmid N\) 部分的积绝对收敛，\(p\mid N\) 部分至多 \(2^{\omega(N)}\)。所得 \(l^{-1}y^{-1/4}N^{o(1)}\) 乘 \(\tau(l)^2\) 及系数后仍能求和。精确上端 \(k=Y\) 即使是整数，其模型为零。
- 删去含 \(p\) 的 \(d\) 后，对角坐标从 \(y_r\) 变为 \(y_r-y_{rp}\)（\(p\nmid r\)）。相减正得原稿的
\[
 Q_p=\sum_{p\nmid r}\{2y_ry_{rp}+(1/h(p)-1)y_{rp}^2\}/h(r).
\]
\(|y_{rp}|\le(\max f/\min f)h(p)|y_r|\)，且 \(0<h(p)\le1\)。故 \(|Q_p|\ll h(p)Q\)。真实项 \(j\ge2\) 的系数和至多 \(g(p)\)，模型系数差为 \(g(p)(1-g(p))\)，两者均花费 \(O(Q)\)。该界依赖有号二次型，不能对 \(\lambda_d\lambda_e\) 逐项取绝对值后照搬。

## 3　常数与原结论范围

把 \(h\) 的 Dirichlet 级数除以 \(\zeta(1+s)\)。对 \(p\nmid N\)，剩余局部一次系数 \(h(p)-1/p=O(p^{-2})\)，二次系数 \(-h(p)/p=O(p^{-2})\)。\(p\mid N\) 只剩一次系数 \(-1/p\)。因此绝对和及其一阶对数矩至多 \((1+\log\log N)^C\)，在零点取积即 \(1/\mathcal S(N)\)。所以
\[
 H_0(T):=\sum_{r\le T}h(r)=\frac{\log T}{\mathcal S(N)}+O((1+\log\log N)^C).
\]
此证明对一切 \(T\ge1\) 成立。于是 \(G\sim ZI/\mathcal S(N)\)，\(Q\sim \mathcal S(N)J/(ZI^2)\)，其中 \(I=\int_0^1 f,\ J=\int_0^1 f^2\)。

\(D\) 中平方部分用 \((1-g)(1-h)=1-2g\)，包括 \(p=3\) 处等于零。交叉部分符号为正，因为 \(\mu(rp)=-\mu(r)\) 且 \((1-g)h=g\)。由 \(\sum_{p\le y}g(p)\log p=\log y+O(1)\)（从 3 起）和 \(\sum_{p\mid Nr,p>2}g(p)\log p\ll1+\log\log N\) 得一致的部分求和误差。两次积分中的 \(2\int_0^1 f(t)\int_t^1 f(u)\,du\,dt=I^2\)。故
\[
 \frac{(\log Y)Q+D}{\mathcal S(N)}
 =1+\frac{\int_0^1(5-t)f(t)^2\,dt}{I^2}+o(1).
\]
常数形状给 \(11/2\)。以 \(f(t)=1/(5-t)\) 达到 Cauchy 下限，此时 \(I=\log(5/4),\ J=1/20\)，总价 \(C_*=1+1/I=5.4814201177\ldots\)。若 \(N\) 漏掉双素数，删去 \(k=1\) 后真实总价不变，模型总价变为 \(C_*-1+o(1)\)，比值 \(C_* /(C_*-1)=1+I=1.2231435513\ldots\)。模型对允许的 \(k<Y\) 严格正。去掉 \(k>Y/2\) 的费用见下节式 (A)。由此给出同一偶数上某个斜率的必要条件，未断言固定斜率满足此式，也没有排除有多个大超额。

## 4　附加推导　将优化常数接到多项式条数（另待非作者复核）

**命题。** 取固定 \(0<\epsilon<\log(5/4)\)，有 \(c,\eta>0\) 只依赖于 \(\epsilon\)，使每个充分大偶数 \(N\) 至少满足下列一项。

- \(P(N)=\sum_{p+q=N}\log p\log q\ge cN\mathcal S(N)\)，只数真素数有序对。
- 至少 \(N^\eta\) 个互素于 \(N\) 的整数 \(N^\eta<k\le N^{5/6-\eta}\) 满足
\[
 F_k>(1+\log(5/4)-\epsilon)M_k .
\]

可按平权稿要求 \(p\nmid N\)，因为第 1 节已支付这个改动。以下先对任意固定正 \(C^1\) 函数给出两端代价。

### 上端

对 \(Y N^{-b}\le T<Y,\ 0<b\le1/4\)，模型谐和和相减给
\[
 \sum_{T<k<Y} W(k)B_0(k)/k
 =\frac{Q}{\mathcal S(N)}\log(Y/T)+o(1).                     \tag{A}
\]
确实，固定 \(l\) 用第 2 节的卷积对 \(T/l<j<Y/l\) 求和，调和和相减只留 \(\log(Y/T)\)，误差至多 \(l^{-1}(T/l)^{-1/4}N^{o(1)}\)。因 \(T/l\ge N^{1/4}\)，总误差有幂次节省。故 \(T=Y/2\) 时右边为 \(o(1)\)，\(T=YN^{-b}\) 时为 \(O_f(b)+o(1)\)。

对所有 \(1\le k<Y,\ (k,N)=1\)，有
\[
 0\le F_k\ll N\mathcal S(kN)/k,\qquad
 0\le M_k\le N\mathcal S(kN)/k .
\]
前者可直接按 \(T'=N/k\ge N^{1/6}\) 筛 \(q,N-kq\)。取 \(z'=(T')^{1/20}\)，加回任一素数小于等于 \(z'\) 的 \(O(z')\) 行，筛平方展开取整损失 \(O((z')^6)\)。奇素数 \(\ell\mid kN\) 禁一类，其余禁两类，故上筛主项 \(O(T'\mathcal S(kN)/\log^2 T')\)。乘 \(L^2\) 仍是所需界。这个论证与[双筛推导](C-red-budget-review.zh.md)末段相同，只需允许小筛素数整除 \(k\)，该情形 \(N-kq\) 恒为单位，恰只禁掉 \(q\equiv0\)。因此 (A) 同时控制两种加权费用除以 \(N\mathcal S(N)\)。

### 下端　一次改变 Dirichlet 级数的指数

将 \(f\) 在 \(t>1\) 取零，延拓记为 \(\widetilde f\)。取固定大实数 \(z\)，\(\sigma=z/Z\)，先让 \(N\) 趋于无穷。以下 \(\ell\nmid N\)，\(r,a\) 遍历所有与 \(N\) 互素的平方自由数。设
\[
 g_\sigma(\ell)=\frac{\ell-1}{(\ell-2)\ell^{1+\sigma}+1},\quad
 h_\sigma(\ell)=\frac{g_\sigma(\ell)}{1-g_\sigma(\ell)},\quad
 c_\ell=\frac{g_\sigma(\ell)}{g(\ell)},\quad
 v(\ell)=h(\ell)(1-c_\ell)\ge0 .
\]
各函数按平方自由乘法延拓。逐素数有
\[
 1+h=(1+h_\sigma)(1+v),\qquad c_\ell h=h_\sigma(1+v).
\]
置
\[
 G_\sigma=\sum_{k\ge1} B_0(k) k^{-1-\sigma}
 =\prod_{\ell\nmid N}(1+h_\sigma(\ell)).
\]
在平方自由数上取概率 \(\Pr(r)=h_\sigma(r)/G_\sigma\)，写
\[
 U_r=\sum_a v(a)\widetilde f\left(\frac{\log[r,a]}Z\right),\qquad
 V=\sum_{a\le R}v(a).
\]
这里 \([r,a]\) 为最小公倍数。所有 \(U_r\) 都是有限和，且 \(0\le U_r\le\|f\|_\infty V\)。有精确恒等式
\[
 \sum_{k\ge1}\frac{W(k)B_0(k)}{k^{1+\sigma}}
 =\frac{\mathbb E U_r^2}{(\mathbb E U_r)^2},
 \qquad \mathbb E U_r=G/G_\sigma.                              \tag{B}
\]

**验证。** 对任一有限支撑函数 \(F\)，按最小公倍数逐素数分组给
\[
 \sum_{r,a}h_\sigma(r)v(a)F([r,a])=\sum_b h(b)F(b).
\]
取 \(F(b)=\widetilde f(t_b)\) 得均值式。又在权 \(B_0(k)k^{-1-\sigma}/G_\sigma\) 下，平方自由数 \(l\) 整除 \(k\) 的概率为 \(g_\sigma(l)\)，由 Euler 因子直接计算。于是左边为 \(G_\sigma\sum_r y_{r,\sigma}^2/h_\sigma(r)\)，其中
\[
 \begin{aligned}
 y_{r,\sigma}
 &=\sum_{r\mid d}\lambda_d g_\sigma(d)
 = c(r)\sum_{(a,r)=1}\mu(a)\!\prod_{\ell\mid a}(1-c_\ell)y_{ra}\\
 &=\frac{\mu(r)c(r)h(r)}G\sum_{(a,r)=1}v(a)\widetilde f(t_{ra})
 =\frac{\mu(r)h_\sigma(r)}G U_r .
 \end{aligned}
\]
第一行用 \(\lambda_dg(d)=\sum_{d\mid b}\mu(b/d)y_b\) 换序。末式用 \(a\) 在 \(r\) 的素因子上可任取子集，额外因子 \(\prod_{\ell\mid r}(1+v(\ell))\) 正好补齐。代回即 (B)。

**估计相对方差。** \(G_\sigma=\zeta(1+\sigma)A_1(1+\sigma)\)，\(A_1(1)=1/\mathcal S(N)\)。在 \(s\ge1\)，\(|A_1'(s)/A_1(s)|\ll1+\log\log N\)，由第 2 节相同的局部导数求和。故对固定 \(z\)，
\[
 G_\sigma\sim \frac1{\sigma\mathcal S(N)},\qquad
 \mathbb E U_r\sim zI,\qquad
 \mathbb E\frac{\log r}Z
 =\frac1Z\sum_{\ell\nmid N} g_\sigma(\ell)\log\ell\ll \frac1z .
\]
最后一步用 \(g_\sigma(\ell)\le 2\ell^{-1-\sigma}\) 和 \(\sum_{\ell\le y}\log\ell/\ell\ll\log(2y)\) 的部分求和。令 \(\Delta=z^{-1/2}\)。由上面最小公倍数的计数恒等式，
\[
 \frac{H_0(R)}{G_\sigma}\le V,\qquad
 \Pr(r\le R^\Delta)V\le\frac{H_0(R^{1+\Delta})}{G_\sigma}.
\]
第二式只用 \(a\le R,\ r\le R^\Delta\Rightarrow[r,a]\le R^{1+\Delta}\)。Markov 给其概率至少 \(1-O(1/\sqrt z)\)。第 3 节算得两端的 \(H_0/G_\sigma\) 分别为 \(z+o_z(1)\)、\((1+\Delta)z+o_z(1)\)，故 \(V=O(z)\) 且 \(0\le V-H_0(R)/G_\sigma\ll\sqrt z+o_z(1)\)。这里 \(o_z(1)\) 表示固定 \(z\) 后令 \(N\to\infty\)，大 \(O\) 常数不随大 \(z\) 增长。

在 \([r,a]\le R\) 时用 \(0\le t_{[r,a]}-t_a\le t_r\)。在 \([r,a]>R,\ a\le R\) 时单独支付截断跳跃。故
\[
 \mathbb E|U_r-U_1|
 \le \|f'\|_\infty V\,\mathbb E t_r
 +\|f\|_\infty\{V-H_0(R)/G_\sigma\}\ll_f\sqrt z+o_z(1).
\]
从而 \(\operatorname{Var}U_r\le\mathbb E|U_r-U_1|^2\ll_f z^{3/2}+o_z(1)\)。在 (B) 扣去 \(k=1\) 的恰好 1，且 \(k\le R^{1/z}\Rightarrow k^\sigma\le e\)，得到
\[
 \limsup_{\substack{N\to\infty\\2\mid N}}
 \sum_{2\le k\le R^{1/z}}\frac{W(k)B_0(k)}k\ll_f z^{-1/2}.   \tag{C}
\]
此处没有用 \(f\) 的零延拓在 1 附近连续。上端用过的同一真数上筛使 (C) 同时控制下端真数与模型。

### 完成二择一

取 \(f(t)=1/(5-t)\)，\(\beta=1+\log(5/4)-\epsilon\)。总量扣除 \(k=1\) 后得
\[
 \frac{\sum_{2\le k<Y,\ (k,N)=1} W(k)(F_k-\beta M_k)}
 {N\mathcal S(N)}
 =\epsilon(C_*-1)-\frac{F_1}{N\mathcal S(N)}+o(1).
\]
若第一项不成立，取 \(c=\epsilon(C_*-1)/4\)，则 \(F_1\le P(N)<cN\mathcal S(N)\)。先定足够大 \(z\)，再定足够小 \(b>0\)，据 (A)、(C) 可使两段总费用小于 \(\epsilon(C_*-1)/2\)。所余 \(R^{1/z}<k\le YN^{-b}\) 的正超额合计至少为固定正常数倍 \(N\mathcal S(N)\)。单项除以 \(N\mathcal S(N)\) 至多 \(N^{o(1)}/k\le N^{-1/(6z)+o(1)}\)，这里用 \(D(k)\le N^{o(1)}\) 与第 1 节的平方权界。于是取 \(0<\eta<\min(b,1/(6z))\)，充分大时至少 \(N^\eta\) 个斜率达到所述严格超额。参数依赖于固定 \(\epsilon\)，未给接近临界值时仍一致的条数幂次。
