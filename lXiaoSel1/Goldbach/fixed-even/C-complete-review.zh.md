# C　完整斜率和与漏点放大倍数的非作者复核

**核心二择一通过。** [作者稿](C-complete.zh.md) SHA-256 为 `BE562F51CE32FB835E4D0FD2A84F0A2BA451C05D573442569B8B7BA83B1E9FB4`。独立推导后逐项对照作者式 (1)–(8)。这里 \(G_N(R),B_N\) 对应作者的 \(H_N(R),c_N\)，下文 \(\beta_\ell\) 专指小素数幂截断和，区别于作者的筛权系数。原稿 \(t_b=\sum_{\ell\mid b}\log\ell/(\ell-1)\) 也须用于奇数 \(b=l,r\)，只有 \(H_b\) 要 \(b\) 偶。第 4 节说明如何在共同删点时选择同一条子列。

## 1　两端主项可以精确对账

记 \(L=\log N,\ X=N^{1/6},\ Y=N/X,\ R=X/L^B\)。\(N\) 为充分大偶数，
\[
 \mathfrak S_N=2C_2\prod_{\ell\mid N,\ \ell>2}\frac{\ell-1}{\ell-2},
 \quad C_2=\prod_{\ell>2}\frac{\ell(\ell-2)}{(\ell-1)^2}.
\]
所有筛除数均平方自由、与 \(N\) 互素。令 \(g_\ell=1/(\ell-1),\ h_\ell=g_\ell/(1-g_\ell)=1/(\ell-2)\)，
\(G_M(y)=\sum_{a\le y,(a,M)=1}\mu^2(a)h(a)\)，\(G=G_N(R)\)，\(Q=G^{-1}\)。取
\[
 \lambda_d=\mu(d)\prod_{\ell\mid d}(1+h_\ell)\,G_{dN}(R/d)/G,\qquad d\le R .
\]
因展开乘积所得的各项都在 \(G\) 内，\(|\lambda_d|\le1\)。\(W(k)\le\tau(k)^2=N^{o(1)}\) 对 \(k\le N\) 一致。以下两式比首项核对多保留一层常数。置
\[
 g_\ell(s)=\frac{\ell-1}{(\ell-2)\ell^s+1},\quad
 Q(s)=\sum_{d,e}\lambda_d\lambda_e g_{[d,e]}(s),\quad
 B_N=\sum_{\ell\mid N}\frac{\log\ell}{\ell-1}
       -\sum_{\ell\nmid N}\frac{\log\ell}{(\ell-1)^2}.
\]
对任意给定 \(A>0\)，将 \(B\) 取得依赖于 \(A\) 的充分大常数。真加权和与模型加权和各自均为
\[
 N\{Q(\log Y+\gamma-1+B_N)+Q'(1)\}+O_A(N/L^A).                 \tag{*}
\]
\(Q'(1)\) 中保持权 \(\lambda\) 不变。以下给出独立推导。

**筛权求导。** 在独立 Bernoulli 模型中取 \(P(I_\ell=1)=g_\ell\)，令 \(W=(\sum_d\lambda_d\prod_{\ell\mid d}I_\ell)^2\)。Selberg 对角化给 \(\min_{\lambda_1=1}EW=1/G\)。在最优点改变单个 \(g_\ell\) 时，权的导数项为零，因为其自由坐标的一阶偏导为零，固定坐标 \(\lambda_1\) 导数为零。于是
\[
 E(WI_\ell)=g_\ell Q+g_\ell(1-g_\ell)\partial_{g_\ell}Q
 =g_\ell Q-Q^2 h_\ell G_{N\ell}(R/\ell).
\]
\(R/\ell<1\) 时和为零。链式法则给
\[
 Q'(1)=Q^2\sum_{\ell\le R,\ell\nmid N}\frac{\ell}{\ell-1}
 h_\ell G_{N\ell}(R/\ell)\log\ell.                               \tag{2}
\]
这里 \(\ell/(\ell-1)\) 只在首项近似中可以删去。

**真和。** 若 \(q>X,\ p+kq=N\)，则 \(W(k)=W(N-p)\)。有 \(p\nmid N\) 就自动有 \((k,N)=1\)。若保留 \(p\mid N\) 的行，固定每个这样的 \(p\) 后 \(\sum_{q\mid N-p}\log q\le L\)，额外总量至多 \(N^{o(1)}\)。把大素因子和写为 \(\log(N-p)-\sum_{\ell^j\le X,\ell^j\mid N-p}\log\ell\) 后，还要扣除 \(\ell^j>X,\ j\ge2\) 的幂。按 \(\ell\le\sqrt X\) 与其余分别求几何尾，\(\sum_{\ell^j>X,j\ge2}\log\ell/\ell^j\ll(\log X)/\sqrt X\)，故这笔误差至多 \(N^{1+o(1)}X^{-1/2}\)。

对余下的真素数外权使用最大型 Bombieri–Vinogradov 及分部求和。合并模数 \(m=[d,e,\ell^j]\le XR^2=\sqrt N/L^{2B}\)。若 \(\ell\mid N\)，\(p\) 只能等于 \(\ell\)，已在上段删去。其余均为单位类。给定 \(m\) 的合并权绝对值至多 \(O(L\tau(m)^3)\)。以 \(E_m\) 表示最大前缀误差，有 \(E_m\ll NL/m\)，故
\(\sum_{m\le XR^2}\tau(m)^3 E_m\le(\sum E_m)^{1/2}(\sum\tau(m)^6 E_m)^{1/2}\)，第二平方和仅损固定对数幂。可用 \(\tau^6\le\tau_{64}\) 和调和级数。换 \(\psi\) 为 \(\theta\) 每模损 \(O(\sqrt N L^2)\)，增大 \(B\) 即可。对 \(\log(N-p)\) 的前缀分部到 \(N-1\)，其总变差 \(\le L\)，主积分为 \(N(L-1)+O(L)\)。

记 \(\beta_\ell=\sum_{j\ge1,\ell^j\le X}\ell^{1-j}\)。在 \(\ell\mid N-p\) 的筛项上，提升至 \(\ell^j\) 的密度比精确为 \(\ell^{1-j}\)。故真和除以 \(N\) 后的主项是
\[
 (L-1)Q-\sum_{\ell\nmid N}\beta_\ell\log\ell\,E(WI_\ell).
\]
后一式的导数部分以 \(\ell/(\ell-1)\) 替代 \(\beta_\ell\) 只费 \(O((\log X)/\sqrt X)\)，由同一素数幂尾界及 \(h_\ell\ll1/\ell\) 得到。常数部分为
\[
 \sum_{\ell\nmid N}\beta_\ell g_\ell\log\ell
  =\log X-\gamma-B_N+O_A(L^{-A}).
\]
这是将 \(\sum_{m\le X}\Lambda(m)/m=\log X-\gamma+O_A(L^{-A})\) 中 \(\ell\mid N\) 的项删去，余下乘 \(\ell/(\ell-1)\)。前一公式由素数定理的常规对数幂余项分部和 \(-\zeta'(1+s)/\zeta(1+s)=1/s-\gamma+O(s)\) 得出。删去的尾中 \(\ell\mid N,\ \ell>X\) 的贡献至多 \(O(L/X)\)。这就得到 (*)。

**模型和。** 令 \(f_N(k)=1_{(k,N)=1}\prod_{\ell\mid k,\ell>2}(1+h_\ell)\)。对平方自由 \(m=[d,e]\)，有
\[
 \sum_{m\mid k}f_N(k)k^{-s}=\zeta(s)H_N(s)g_m(s),\quad
 H_N(s)=\prod_{\ell\mid N}(1-\ell^{-s})\prod_{\ell\nmid N}(1+h_\ell\ell^{-s}).
\]
因此 \(H_N(1)=1/\mathfrak S_N,\ H_N'(1)/H_N(1)=B_N\)。写 \(H_Ng_m=\sum b_m(v)v^{-s}\)。在 \(\Re s=1/2\) 绝对系数和 \(\sum |b_m(v)|/\sqrt v\ll N^{o(1)}/\sqrt m\)，因 \(\ell\mid m\) 的局部因子化为 \((1+h_\ell)\ell^{-s}\)，其余 \(\ell\nmid N\) 的绝对乘积收敛。对 \(1/k-1/Y\) 求和，内层调和和给
\[
 \sum_{m\mid k,\ k\le Y} f_N(k)(1/k-1/Y)
 =(\log Y+\gamma-1)H_N(1)g_m(1)+(H_Ng_m)'(1)
 +O(N^{o(1)}/\sqrt{mY}).
\]
确实 \(v\le Y\) 的内层误差为 \(O(v/Y)\)，补至 \(v>Y\) 用 \(1+\log(v/Y)\ll\sqrt{v/Y}\)。展开 \(W\) 的模数合并重数 \(\le\tau(m)^2\)，总误差 \(O(N^{o(1)}R/\sqrt Y)\)。乘 \(N\mathfrak S_N\) 后即 (*)。

## 2　主常数与小斜率

对所有偶数 \(M\le N^2\)，\(G_M(y)\) 的 Dirichlet 级数分解为
\[
 \zeta(1+s)\prod_{\ell\mid M}(1-\ell^{-1-s})
 \prod_{\ell\nmid M}(1-\ell^{-1-s})(1+h_\ell\ell^{-s}).
\]
余因子在 \(\Re s=-1/4\) 的绝对系数和 \(\ll N^{o(1)}\)，因为一次项系数 \(h_\ell-\ell^{-1}=O(\ell^{-2})\)，二次项 \(O(\ell^{-2})\)。同上作调和卷积得
\[
 G_M(y)=\frac{\log y+C_M}{\mathfrak S_M}
        +O(N^{o(1)}y^{-1/4}),\qquad
 C_M=\gamma+\sum_{\ell\mid M}\frac{\log\ell}{\ell-1}.
\]
\(\ell\nmid M\) 的局部因子在零点的对数导数为零。\(C_M\ll1+\log\log N\) 由在 \(\log N\) 处分割求和得到。对 \(M=N\) 可将余项中的 \(N^{o(1)}\) 在 \(y\ge N^\delta\) 固定任意 \(\delta>0\) 时吸收。故 \(Q\sim\mathfrak S_N/\log R\)，且分部求和给 \(\sum_{a\le R}\mu^2(a)1_{(a,N)=1}h(a)\log a\sim G\log R/2\)（先截至 \(N^\delta\) 以上，再令 \(\delta\downarrow0\)）。(2) 省去 \(\ell/(\ell-1)\) 的误差 \(\ll Q\)。于是 (*) 的首项为
\[
 NQ\big(\log Y+\tfrac12\log R+o(L)\big)
 =(11/2+o(1))N\mathfrak S_N .
\]

对 \((k,N)=1,\ 1<k\le N^{2\eta}\)，先固定 \(0<\eta<1/50\)。另有精确消去式
\[
 G\sum_{d\mid k}\lambda_d=\sum_{a\mid\operatorname{rad}k}\mu(a)G_{kN}(R/a).
\]
将左侧按 \(v=dj\) 收集，\((v,k)\) 的每个素因子贡献 \(h_\ell(1-1/g_\ell)=-1\)，故得此式。所有 \(R/a\ge N^{1/6-2\eta-o(1)}\)。展开 \(G_{kN}\) 可见，若 \(k\) 有至少两个不同素因子，则常数与 \(\log a\) 的 Möbius 和均消失，\(W(k)\ll N^{-c}\) 对某绝对 \(c>0\) 成立。若 \(k=\ell^j\)，则
\[
 \sum_{d\mid k}\lambda_d=\frac{\log\ell}{G\mathfrak S_{kN}}+O(N^{-c}).
\]
所以
\(\sum_{1<k\le N^{2\eta}}W(k)f_N(k)/k\ll \eta^2+o(1)\)，用到 \(\mathfrak S_{kN}\ge\mathfrak S_N\) 和 \(\sum_{\ell\le t}\log^2\ell/\ell\ll\log^2t\)。上端 \(Y N^{-\eta}<k<Y\) 的同一调和费用是 \((6\eta+o(1))\)。这是在模型卷积中删去 \(-1/Y\) 项，再对两个端点作差，两次导数相消，余项仍幂小。

## 3　从总量到超额斜率

逐行所需上界可直接证明。令 \(y=N/k\ge X\)，只看 \((k,N)=1\)。筛 \(n(N-kn)\)，每素模根数为 \(\rho(\ell)=1\) 若 \(\ell\mid kN\)，否则为 2。尤其 \(\rho(2)=1\)。取 Selberg 支撑 \(z=y^{1/10}\)，按局部密度 \(\rho(\ell)/\ell\) 的最小二次型得候选数至多
\[
 y/G_*(z)+O(z^2\log^{O(1)}z+z),\quad
 G_*(z)=\sum_{a\le z}\mu^2(a)\prod_{\ell\mid a}\frac{\rho(\ell)}{\ell-\rho(\ell)} .
\]
这里用 CRT 每模误差至多 \(\prod_{\ell\mid m}\rho(\ell)\le \tau(m)\)，权绝对值至多 1，小素数例外 \(n\le z\) 或 \(N-kn\le z\) 各至多 \(z\) 个。取 \(\ell\le z^{1/8}\) 的完整 Euler 乘积，按乘积质量抽样下 \(\log a\) 的均值 \(\le2\sum_{\ell\le z^{1/8}}\log\ell/\ell=\tfrac14\log z+O(1)\)。因此 \(a\le z\) 至少保留固定比例。逐因子与 \(\prod(1-1/\ell)^{-2}\) 比较，得 \(G_*(z)\gg\log^2 z/\mathfrak S_{kN}\)。乘 \(\log p\log q\le L^2\)，并用 \(\log y\ge L/6\)，得到一致
\(F_k\ll N\mathfrak S_{kN}/k\)。

令 \(M_k=1_{(k,N)=1}\mathfrak S_{kN}(Y/k-1)X\)。漏点时 \(F_1=0\)，一般总有 \(F_1\le P(N)\)，\(W(1)M_1=(1-o(1))N\mathfrak S_N\)。若原稿第一项以常数 \(c=\varepsilon\) 不成立，按上界去掉两端及 \(k=1\)，真和在
\(N^{2\eta}<k\le YN^{-\eta}\) 上还剩至少 \((11/2-\varepsilon-O(\eta)-o(1))N\mathfrak S_N\)。模型总量剔除 \(k=1\) 后至多 \((9/2+o(1))N\mathfrak S_N\)。先给定 \(0<\varepsilon<2/9\)，再取足够小的 \(\eta=\eta(\varepsilon)>0\)，中段
\[
 \sum W(k)\big(F_k-(11/9-\varepsilon)M_k\big)_+
 \gg_\varepsilon N\mathfrak S_N .
\]
每一项至多 \(N^{1-2\eta+o(1)}\mathfrak S_N\)，故有至少 \(N^\eta\) 个不同单位斜率超过该比例。在漏点假设下，取最大值又可直接由全域两端总量给出 \(11/9-o(1)\)。计数的幂指数依赖容差，不能据此固定同一正指数并让容差任意趋零。整项结论是每个假设漏点的必要条件，未提供排除这些偏大的斜率的上界。


## 4　删除试验及检查范围

在原稿式 (1) 右侧剔除 \(N-p=q>X\) 的素数补项，因 \(q>R\)，损失恰为 \(F_1\)。在 [C-same-set](C-same-set.zh.md) 中若事先任取了一条 \(N_j\)，不能直接声称每个该点的损失都大。可以同时满足旧构造和本次下界。原稿第 6 节对 \([Z,2Z]\) 内模 12 分别为 1、11 的素数求和给 \(\gg Z^2\) 真权。由 \(\sum_{N\le4Z} D(N)^2\ll Z\) 及逐行上界，去掉 \(D(N)>K\) 的量至多 \(O(Z^2/K)\)，固定充分大 \(K\)。剩余每个 \(N\) 的贡献至多 \(O_K(Z)\)，故实际有 \(\gg_K Z\) 个 \(12\mid N,\ D(N)\le K,\ F_1\gg_K N\) 的候选。上一步 \(N_{j-1}\) 固定后，能与某个 \(p\le10N_{j-1}\) 配对的 \(N\) 只有 \(O_{N_{j-1}}(Z/\log Z)\) 个。因此逐次可选同一条严格分离的富表示子列。共同删除这些表示中的所有外端只会进一步降低非负和，余下的 \(1+O(1/\log p)\) 修正总计 \(o(N)\)。这一结论只说明此观测能检出上述删除。

普通最大型 BV 的使用范围与 [R4 审核](../abc-20261212-r4/reviews/C-signed.zh.md) 一致。另以有理数对 \((N,R)=(2,61),(30,55),(66,46)\) 核过筛平方和、单素数插入及 \(1\le k<170\) 的上述精确消去式，均匹配。这些小值只检查恒等式，未用于估计充分大阈值。全文为本地纸面复核，没有重编、发布或提供逐点 Goldbach 证明。
