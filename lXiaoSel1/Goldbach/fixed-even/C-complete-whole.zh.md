# C　把平方权放在完整补数上，超额门槛提高至 \(4/3\)

[先除后展开](C-complete-divide.zh.md) 与 [因子标记](C-complete-tag.zh.md) 把权放在 \(k=(N-p)/q\) 上。[完整计数](C-complete-simplex.zh.md) 使各个 \(q\) 重新对称。由此可以直接把权放在 **\(n=N-p\) 本身**，不再为抽出一个 \(\log q\) 支付导数项。实际总量与基准总量均趋于 4，基准的真素数补项占 1。若实际这一项消失，其余完整总量之比就接近 \(4/3\)。

## 1　逐偶数结论

取 \(L=\log N\)，\(D(n)=\prod_{\ell\mid n,\ell>2}(\ell-1)/(\ell-2)\)，\(\mathfrak S_N=2D(N)\prod_{\ell>2}(1-1/(\ell-1)^2)\)，乘积取素数。对左开右闭 \(I\subset[N/4,3N/4]\) 令 \(H=|I|\ge N/(4L^{A_0})\)，其中 \(A_0\ge0\) 任意固定。取 \(0<\epsilon<1/3\)。存在 \(a,c,\delta_*>0\) 和固定整数 \(M\)，使每个充分大偶数 \(N\) 和每个这样的 \(I\) 至少满足以下一项。

1. \(p\in I,\ p+q=N\) 的有序真素数对数至少 \(cH\mathfrak S_N/L^2\)。
2. 在 [完整计数](C-complete-simplex.zh.md) 第 1 节的有序单纯形 \(\Delta_m\) 上，某个 \(2\le m\le M\) 对每个 \(1/L\le\delta\le\delta_*\) 都有至少 \(c\delta^{1-m}\) 个步长 \(\delta\) 的完整盒 \(B\)，满足
\[
 T_I(B)>(4/3-\epsilon)\frac{H\mathfrak S_N}{L^2}
 \int_B\frac{du_1\cdots du_{m-1}}{u_1\cdots u_m}. \tag{1}
\]
这里 \(T_I(B)\) 直接数 \(p+q_1\cdots q_m=N,\ p\in I,\ q_1<\cdots<q_m\) 的全部真素数组合，\(u_i=\log q_i/\log(N-p)\)，盒用前 \(m-1\) 个坐标的半开正方网格。盒内 \(u_1>a,\ u_{i+1}-u_i>a\)。此外存在至少 \(c N^a\) 个与 \(N\) 互素、位于 \(N^a<k<N^{1-a}\) 的不同整数，满足
\[
 \#\{p\in I,\ p+kq=N,\ p,q\ {\rm prime}\}>
 (4/3-\epsilon)\frac{H\mathfrak S_ND(k)}{kL\log(N/k)} . \tag{2}
\]

若 \(N\) 为漏点，任意非空有限批允许区间可先统一选择 \(m\)，每张网格中上述数量的盒各自在至少 \(c\) 比例的区间上满足 (1)。式 (2) 也可统一选一批 \(k\)，每个在至少 \(c\) 比例的区间上成立。若使用全长斜率计数 \(R_k(N)\)，则以 \(N\) 代替 (2) 右端的 \(H\) 仍有对应结论，见第 5 节。以上均为低二素数计数所迫使的异常，尚未排除第 2 项。

## 2　实际与基准的完整补数总量

取小固定 \(0<\alpha<1/12\)，\(\rho=1/4-\alpha/2,\ R=N^\rho/L^{B_0},\ Z=\log R\)，其中 \(B_0\) 充分大。以下使用 [平权稿](C-complete.zh.md) 第 2 节的平权，包括平方自由、与 \(N\) 互素的支撑。明确地，
\[
 H_b(t)=\sum_{\substack{d\le t,\ (d,b)=1\\d\ {\rm squarefree}}}
 \prod_{\ell\mid d}\frac1{\ell-2},\qquad
 \lambda_r=\mu(r)D(r)\frac{H_{Nr}(R/r)}{H_N(R)},\qquad
 W(n)=\left(\sum_{r\mid n}\lambda_r\right)^2=\sum_{d\mid n}\beta_d .
\]
令 \(J=N-I,\ n=N-p,\ M_N(n)=\mathfrak S_ND(n)1_{(n,N)=1}\)。模型是确定的整数权。对实际项仅取真素数 \(p\in I\)，可先去掉 \(p\mid N\)，其影响 \(N^{o(1)}\)。有
\[
 \sum_{p\in I,\ p\nmid N}\log p\,W(N-p)
 = H\sum_{d\le R^2}\frac{\beta_d}{\varphi(d)}+o(H/L)
 =\left(\rho^{-1}+o(1)\right)\frac{H\mathfrak S_N}L . \tag{3}
\]
第一步仅需最大型 Bombieri–Vinogradov，展开模数 \(d\le R^2\)，\(|\beta_d|\le\tau(d)^4\)，按平权稿第 3 节的 Cauchy 加权处理。第二步是平方权对角恒等式 \(Q(1)=1/H_N(R)\)，以及平权稿 (6)。所有误差对 \(I\) 一致。

独立地，若 \((d,N)=1\) 且 \(d\) 平方自由，则
\[
 \sum_{n\in J,\ d\mid n} M_N(n)=\frac{H}{\varphi(d)}
 +O\!\left(N^{o(1)}\sqrt{N/d}\right). \tag{4}
\]
写 \(n=dj\)，按平权稿第 4 节展开 \(M_N(dj)=\mathfrak S_ND(d)\sum_{e\mid j,\ (e,d)=1}b_N(e)\)，其中 \(b_N\) 平方自由支撑，在 \(\ell\mid N\) 上为 \(-1\)，其余为 \(1/(\ell-2)\)。取整及尾项由 \(\sum|b_N(e)|/\sqrt e\le N^{o(1)}\) 控制，欧拉积给出主项。将 (4) 乘 \(\beta_d\) 求和得
\[
 \sum_{n\in J}M_N(n)W(n)=\left(\rho^{-1}+o(1)\right)\frac{H\mathfrak S_N}L . \tag{5}
\]
总误差至多 \(N^{3/4+o(1)}\)。在 \(J\) 的真素数 \(n\) 上，\(W(n)=1\)，故素数定理给其在 (5) 中的贡献恰为 \((1+o(1))H\mathfrak S_N/L\)。在 (3) 中，若第 1 项失败，同一部分至多 \(cH\mathfrak S_N/L\)。

## 3　小素因子的总开销

对每个 \(\ell\le N^\alpha,\ \ell\nmid N\)，写 \(n=\ell j\)。如 [分盒稿](C-complete-box.zh.md) 第 3 节，将 \(\lambda_r\) 换成
\(\lambda^{(\ell)}_r=1_{\ell\nmid r}(\lambda_r+\lambda_{\ell r})\)，得到 \(W(\ell j)=W^{(\ell)}(j)\)。新对角变量在 \(\ell\nmid r\) 上为
\[
 y_r^{(\ell)}=\frac{\mu(r)h(r)}{H_N(R)}1_{R/\ell<r\le R},
 \qquad h(r)=\prod_{p\mid r}(p-2)^{-1},
\]
其余为零。故
\[
 Q_\ell=\sum_r (y_r^{(\ell)})^2/h(r)\ll
 \mathfrak S_N\log\ell/L^2.
\]
这一界的常数可对上述全部 \(\alpha\) 统一，因为 \(R/\ell\ge N^{1/10}\) 对充分大 \(N\) 成立。展开 \(W^{(\ell)}(j)\) 的模 \(d\) 不含 \(\ell\)，整除条件是 \(\ell d\mid n\)，有
\[
 \ell d\le N^\alpha R^2=\sqrt N/L^{2B_0}.
\]
因此 (3) 与 (4) 仍能对所有 \(\ell,d\) 一次求和。固定模数 \(w=\ell d\) 至多增加 \(\tau(w)\) 倍计重，新系数仍由固定幂除数函数控制。两种完整总量中含有任意这类小因子的部分，分别至多为
\[
 H\sum_{\ell\le N^\alpha,\ \ell\nmid N}\frac{Q_\ell}{\ell-1}+o(H/L)
 \ll(\alpha+o(1))\,H\mathfrak S_N/L. \tag{6}
\]
这里用的是非负权的并集上界。若 \(\ell\mid N\)，含该因子的 \(n\) 在两侧已经排除。其余 \(n\) 的 \(\Omega(n)\le1/\alpha\)，从而 \(W(n)\ll_\alpha1\)，又 \(D(n)=1+o(1)\)。这些 \(n\) 中带平方因子的个数 \(\ll N\sum_{\ell>N^\alpha}\ell^{-2}\ll N^{1-\alpha}\)，在两侧均可忽略。

取 \(\Gamma=4/3-\epsilon/3\)。把 (3) 的合数部分减去 \(\Gamma\) 倍的 (5) 合数部分，并只保留所有素因子大于 \(N^\alpha\) 的平方自由 \(n\)。以 \(H\mathfrak S_N/L\) 归一化后，差至少为
\[
 \rho^{-1}-c-\Gamma(\rho^{-1}-1)-O(\alpha)-o(1).
\]
在 \(\alpha\downarrow0,\ c\downarrow0\) 时趋于 \(\epsilon\)。先取 \(\alpha\) 再取 \(c\) 充分小，余量保持正的固定下界。

## 4　对称去权与完整盒

对 \(n=q_1\cdots q_m\) 的有序坐标，定义
\[
 \Psi_m(\mathbf u)=
 \left[\sum_{S\subset\{1,\ldots,m\}}(-1)^{|S|}
 \left(1-\frac{\sum_{i\in S}u_i}{\rho}\right)_+\right]^2.
\]
一致有 \(W(n)=\Psi_m(\mathbf u)+o(1)\)。这由单纯形稿 (3) 取常数形状、去掉大因子标记、直接用全部 \(m\) 个坐标得出。亦可由 \(H_N(R^v)\mathfrak S_N/Z\to v\) 在 \([0,1]\) 的一致性及去掉 \(d\mid n\) 所含素因子的代价 \(O_\alpha(N^{-\alpha})\) 直接核实。函数 \(\Psi_m\) 连续且分片 Lipschitz。

记 \(\mu_{m,I}(B)=L^2T_I(B)/(H\mathfrak S_N)\)，\(d\nu_m=du_1\cdots du_{m-1}/\prod_i u_i\)。对分离区域，模型的归一化计数确为 \(\nu_m\)。给定前 \(m-1\) 个素数，积记 \(k\)，最后一个素数 \(q_m\in J/k\) 的区间长 \(H/k\)，且 \(N/k\gg N^\alpha\)。在固定内盒中，素数定理一致给
\[
 \#\{q_m\in J/k\}=(1+o(1))\,\frac{H}{k L u_m}
\]
其中 \(u_m=1-\log k/L+O(1/L)\)。其余 \(m-1\) 个素因子按调和和给各 \(du_i/u_i\)，排除与 \(N\) 不互素的影响 \(o(1)\)。排序与盒边界按任意固定薄带逼近，正如单纯形稿第 4 节。每个 \(n\) 恰数一次，无取向重数。

为同时控制边界和小盒，单纯形稿 (5) 的逐行上筛给真实测度在边长 \(\delta\ge1/L\) 的盒上质量 \(\ll_\alpha\delta^{m-1}\)。具体地，先定 \(k\)，长 \(H/k\) 的区间上对 \(q_m,N-kq_m\) 两根上筛，得到 \(\ll_\alpha H\mathfrak S_ND(k)/(kL^2)\)。前 \(m-1\) 个坐标各自调和质量 \(\ll_\alpha\delta+O_\alpha(1/L)\)。这一步只需各坐标大于 \(\alpha/2\)，无需预先分离。模型侧用素数上界同样成立。故可去掉 \(u_1\) 与 \(\alpha\) 距离过近、或相邻坐标过近的固定薄带，费用先按 \(\alpha\) 固定后再使其足够小。其余闭区域记为 \(D_m\)。

因为 \(\log p/L=1+O(1/L)\)，第 3 节有符号差给出
\[
 \sum_{m=2}^{\lfloor1/\alpha\rfloor}
 \int_{D_m}\Psi_m\,d(\mu_{m,I}-\Gamma\nu_m)\gg_{\epsilon}1. \tag{7}
\]
对任意批低计数区间取平均仍然成立。先选一个 \(m\) 保留固定正差，再去掉边界盒并以盒内代表值代替 \(\Psi_m\)，误差 \(O_\alpha(\delta)\)。取固定足够小的 \(\delta_*\)，由每盒质量上界和 \(\Psi_m\ge0\) 得到 \(\gg\delta^{1-m}\) 个盒使平均测度超过 \(\Gamma\nu_m(B)\)。在每盒 \(\nu_m(B)\gg\delta^{m-1}\)，故有固定比例的区间超过 \((4/3-2\epsilon/3)\nu_m(B)\)。这证明 (1)，并留下恢复斜率的余量。

## 5　恢复单个斜率与全长结论

在第 4 节选出的固定步长 \(\delta_*\) 网格取一个平均超额盒 \(B\)。把前 \(m-1\) 个因子的坐标改成 \(\log q_i/L\)，保留同一盒的约束。沿边界宽 \(O(1/L)\) 的损失 \(o(1)\) 已由上面的每盒上界控制。因整个盒远离相等坐标，第 \(m\) 个素数在 \(J/k\) 时自动大于前面的每一个。这样 \(k\) 的清单 \(\mathcal K\) 独立于 \(I\)，全盒实际计数正是各行之和，至多差归一化 \(o(1)\)。基准有
\[
 \sum_{k\in\mathcal K,(k,N)=1}
 \frac{D(k)}{k(1-\log k/L)}=\nu_m(B)+o(1).
\]
这是同一调和和计算。非互素实际行只可能 \(p\mid N\)，已可忽略。由逐行上界，每行除以 (2) 右端的基准均至多固定常数。故必有固定正的调和质量落在平均行比超过 \(4/3-2\epsilon/3\) 的 \(k\) 上。每个这样的 \(k\) 至少在固定比例的区间满足 (2)。因 \(k>N^{\alpha/2}\) 且 \(N/k>N^{\alpha/2}\)，取 \(a\) 充分小即得所述多项式个数。

要用 \(N\) 代替 \(H\)，先按 \(\epsilon\) 取小固定 \(\sigma>0\)，将单一区间改成 \(I=[\sigma N,(1-\sigma)N]\)。以上每处中段条件只用到 \(p,N-p\asymp N\)，故同一证明有效，常数允许依赖 \(\sigma\)。对 \(\epsilon/2\) 应用 (2)，选 \((1-2\sigma)(4/3-\epsilon/2)>4/3-\epsilon\)，再将实际计数放宽到全长即得。由此获得指定偶数上的严格门槛增益，尚无足够强的上界排除这些超额。
