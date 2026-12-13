# C　漏点要求许多分离的素因子区间同时超额

这里把 [完整斜率](C-complete-divide.zh.md) 的必要条件加强为同一个 \(N\) 上的分布要求。关键是对每个小素数 \(\ell\) 先限制 \(\ell\mid k\)，再对相邻的两个对角系数作差。它们的主项相消，因而这批斜率的总贡献很小。留下的斜率具有有界个数的、彼此分离的大素因子。结论仍允许漏点，未获二素数定理。

## 1　精确量词

沿用 \(L=\log N,\ D(k),\mathfrak S_N\)。取 \(U=\log(4/3)\) 可只用 [连续权推导](C-complete-divide.zh.md)。另取 \(U=0.28768816\) 时还使用 [识别大素因子的权](C-complete-tag.zh.md)。固定 \(0<\epsilon<U\) 与常数 \(A_0\ge0\)。存在 \(a,\xi,c>0,\ J\in\mathbb N\) 只依赖于所选常数。对每个充分大偶数 \(N\)，以及任意区间
\[
 I\subset [N/4,3N/4],\qquad H=|I|\ge N/(4 L^{A_0}),
\]
至少有下面一项成立。区间按左开右闭理解。

1. 在 \(p\in I\) 内有至少 \(cH\mathfrak S_N/L^2\) 个有序真素数对 \(p+q=N\)。
2. 存在 \(1\le j\le J\) 和至少 \(cL^j\) 组二进区间
\[
 [K_i,2K_i),\qquad K_i=2^{b_i},\quad b_1<\cdots<b_j,
\]
使每一组中至少 \(c\prod_i K_i/L^j\) 个不同的整数 \(k=\ell_1\cdots\ell_j\)，\(\ell_i\) 为各区间中的真素数，满足 \((k,N)=1\) 及
\[
 \#\{p\in I,\ q\ {\rm prime}:\ p\ {\rm prime},\ p+kq=N\}
 >(1+U-\epsilon)\frac{\mathfrak S_N D(k)H}{k L \log(N/k)}. \tag{1}
\]
右端中的 \(q\) 由 \(p,k\) 唯一确定。所有这些 \(k\) 的因子都大于 \(N^a\)，且 \(N/k>N^a\)。这 \(j+1\) 个数 \(\ell_1,\ldots,\ell_j,N/k\) 中任意两个的对数差绝对值至少 \(\xi L\)。因 \(q\in[N/(4k),3N/(4k)]\)，将 \(N/k\) 换为实际的 \(q\) 时也有 \(\xi L/2\) 的分离。

此外，若 \(N\) 为漏点，取上述任意非空有限批区间，则可选出同一个 \(j\)、同样阶数的区间组与组内 \(k\)，使每个选中 \(k\) 都在这批区间的至少 \(c\) 比例中满足 (1)。各 \(k\) 的好区间清单可以不同。譬如把中段等分为 \(\lfloor L^{A_0}\rfloor\) 段即可。单个 \(I\) 的结论也蕴含至少 \(cL\) 个不同二进尺度 \(K\)，各有至少 \(cK/L\) 个超额的 \(k\in[K,2K)\)。常数 \(c\) 统一取各处足够小值。

## 2　先定位外层素数

按前稿固定小 \(x>0,\ \rho=1/4-x/2,\ X=N^x,\ Y=N/X,\ R=N^\rho/L^B,\ Z=\log R\)，其中 \(B\) 可依赖 \(A_0\)。按所选版本取对角系数
\[
 y_r=\mu(r)h(r)w_r/G,\qquad
 w_r=f(\log r/Z)+b\,1_{\exists p\mid r,\ p>R^{2/3}},\quad
 G=\sum_r h(r)w_r,\quad f(t)=((1-x)/\rho-t)^{-1}.
\]
这里 \(b=0\) 或 \(1/200\)。所有 \(r\) 仍为不超过 \(R\) 且与 \(N\) 互素的平方自由数。\(h(p)=1/(p-2),\ g(p)=1/(p-1)\)。沿用 \(\lambda,W,Q\)，特别是 \(Q=Q(1)\ll\mathfrak S_N/L,\ G\asymp L/\mathfrak S_N\)。

令 \(F_{k,I}\) 为前稿 \(F_k\) 中再要求 \(p\in I\) 的部分，仍取 \(q>X,\ p\nmid N\)。用于比较的正模型取
\(M_{k,I}=1_{(k,N)=1}\mathfrak S_ND(k)H/k,\ k\le Y\)。
此处模型延至整个 \(k\le Y\)，统一用调和求和式。按先除后展开稿 (1) 求和，最大型 BV 在任意两个端点相减均有效。完整误差取 \(O(N/L^{A_0+2})=o(H)\)，高幂误差 \(N^{1-x/2+o(1)}=o(H)\)。由于 \(H^{-1}\int_I\log(N-t)\,dt=L+O(1)\)，
\[
 H^{-1}\sum_{k\le Y}W(k)F_{k,I}=(\log Y+\gamma+c_N+O(1))Q+Q'(1)+o(1).
\]
模型由 [平权稿](C-complete.zh.md) (4) 取 \(\nu=0,z=Y\)，得到去掉 \(O(1)\) 的同式。故按前稿常数计算，有固定 \(T>0\) 使
\[
 \frac{\sum W F_{k,I}}{H\mathfrak S_N}=1+T+o(1),\qquad
 \frac{\sum_{2\le k\le Y}W M_{k,I}}{H\mathfrak S_N}=T+o(1),\qquad T^{-1}>U-\epsilon/2 .
\]
最后一个不等式按 \(\epsilon\) 预先选 \(x>0\) 足够小即可，所有误差均匀于 \(I\)。

逐行上筛在长度 \(H/k\ge N^x/(4L^{A_0})\) 的 \(q\) 区间上做。模 \(d\) 的根数和余项上界与起点无关，取筛限 \((H/k)^{1/20}\) 并乘 \(L^2\)，得
\(F_{k,I}\ll_x H\mathfrak S_ND(k)/k\)。
若第 1 项不成立，取 \(c\) 小于 \(\epsilon T/8\)，则 \(F_{1,I}\le cH\mathfrak S_N\)。令 \(E_I\) 为 \(k\ge2\) 上 \(F_{k,I}>(1+U-\epsilon)M_{k,I}\) 的行。由总量减去其余行及逐行上界，
\[
 \sum_{k\in E_I} W(k) D(k)/k \gg_{x,\epsilon}1. \tag{2}
\]
任一这样的 \(k\) 满足 (1)，因为逐对权重至多 \(L\log(N/k)\)。

## 3　同时排除任一小素因子

固定小 \(0<a<\min(x/2,\rho/4)\)。对每个 \(\ell\le N^a,\ \ell\nmid N\) 的素数定义
\[
 \lambda^{(\ell)}_d=1_{\ell\nmid d}(\lambda_d+\lambda_{\ell d}),
 \qquad W^{(\ell)}(j)=\left(\sum_{d\mid j}\lambda^{(\ell)}_d\right)^2,
\]
并在支撑外将原系数置零。于是 \(W(\ell j)=W^{(\ell)}(j)\)，无论 \(\ell\mid j\) 与否。令 \(Q_\ell(s)\) 为替换系数后的型，局部 \(g_s\) 沿用平权稿。对 \(\ell\nmid r\) 新的对角变量恰为
\[
 y^{(\ell)}_r=y_r+(g(\ell)^{-1}-1)y_{r\ell}
 =\frac{\mu(r)h(r)}G(w_r-w_{r\ell}),
\]
其中 \(w_{r\ell}=0\) 若 \(r\ell>R\)。对 \(\ell\mid r\) 则 \(y^{(\ell)}_r=0\)。在 \(r\le R/\ell\) 时，大素因子标记不变，差 \(\ll\log\ell/Z\)。在 \(R/\ell<r\le R\) 时，平权稿 (6) 给这段 \(\sum h(r)\ll(\log\ell)/\mathfrak S_N\)，均匀误差为负幂量级，因为 \(R/\ell\ge N^{\rho/2}\)。因此
\[
 Q_\ell(1)=\sum_r (y^{(\ell)}_r)^2/h(r)
 \ll \mathfrak S_N(\log\ell)/L^2. \tag{3}
\]

还需系数无关的 \(|Q_\ell'(1)|\ll LQ_\ell(1)\)。直接按先除后展开稿第 3 节的 \(y'_r(1)\) 求导。对角项显然满足。交叉项以
\(2|y_r y_{rp}|\le h(p)y_r^2+y_{rp}^2/h(p)\)
控制，第一项用 \(\sum_{p\le R}h(p)\log p\ll L\)，第二项按 \(rp=s\) 合并用 \(\sum_{p\mid s}\log p\le L\)。这些式子对任意实系数都适用，没有用 \(\lambda^{(\ell)}_1=1\)。

因 \(D(\ell j)\le D(\ell)D(j)\) 且 \(D(\ell)\le2\)，把平权稿 (4) 用于 \(W^{(\ell)}\) 和 \(z=Y/\ell\)，得到
\[
 \sum_{\substack{k\le Y,\ (k,N)=1\\ \ell\mid k}} W(k)D(k)/k
 \le \frac{2}{\ell}\sum_{\substack{j\le Y/\ell\\(j,N)=1}}W^{(\ell)}(j)D(j)/j
 \ll \frac{\log\ell}{\ell L}+\frac{N^{-c_1}}\ell .
\]
这里 \(c_1>0\) 可取绝对常数，因为 \(Y/\ell\ge N^{3/5}\)，展开模数至多 \(R^2\le\sqrt N\)，且新系数仍 \(\ll \tau(d)\)。将 (3) 与导数界代入后再按 \(\ell\) 求和，得小因子并集的总成本 \(O(a)+o(1)\)，隐含常数与 \(a\) 无关。

取 \(a\) 充分小，(2) 仍有固定正比例落在所有素因子均大于 \(N^a\) 的 \(k\) 上。这些 \(k\) 的 \(\Omega(k)\le J=\lfloor1/a\rfloor\)，所以 \(W(k)D(k)\ll_a 1\)。去掉有平方因子的 \(k\) 所损失的调和质量
\(\ll L\sum_{\ell>N^a}\ell^{-2}=o(1)\)。于是存在 \(\delta_0>0\) 使每个失败的第 1 项都迫使
\[
 \sum_{k\in E_I,\ k\ {\rm squarefree},\ P^-(k)>N^a}1/k\ge\delta_0. \tag{4}
\]
此处 \(P^-(k)\) 为最小素因子。可适当减小 \(a\) 以严格满足 \(N/k>N^a\)。

## 4　从调和质量到分离区间及同时性

按 \(\Omega(k)=j\) 及素因子升序分组，再按 \(b_i=\lfloor\log_2\ell_i\rfloor\) 分盒。每组 \(j\) 至多 \(O_a(L^j)\) 个盒，每盒由素数计数的初等上界至多有 \(O_a(\prod K_i/L^j)\) 个候选 \(k\)，故调和质量至多 \(O_a(L^{-j})\)。去掉任意两个因子对数差小于 \(\xi L\) 的盒，以及任一因子与 \(N/k\) 对数差小于 \(\xi L\) 的盒。若盒中有坏点就去掉整个盒。每种坏情形对 \(b_i\) 是厚度 \(O_a(\xi L+1)\) 的线性带，后者的线性式为 \(\sum b_i+b_h-\log_2 N\)。固定其余坐标即可计数，故至多 \(O_a(\xi L^j+L^{j-1})\) 个盒被去掉。固定小 \(\xi>0\)，(4) 剩余至少 \(\delta_0/2\)。

选调和质量最大的一组 \(j\)。每盒质量上界 \(O_a(L^{-j})\)，盒总数 \(O_a(L^j)\)。所以至少 \(\gg L^j\) 个盒各有 \(\gg L^{-j}\) 的合格质量，乘回 \(\prod K_i\) 即得第 2 项。若直接按 \(k\in[K,2K)\) 分盒，一条产品尺度最多汇合 \(O_a(L^{j-1})\) 个原盒，因为 \(\sum b_i\) 只能取 \(O_a(1)\) 个值。故每尺度质量 \(O_a(1/L)\)，相同论证给出至少 \(\gg L\) 个超额稠密的产品尺度。

最后，若整批区间的第 1 项均失败，则上述分离后的 (4) 对整批平均仍大于等于 \(\delta_0/2\)。全部候选 \(k\) 的总调和质量至多某个 \(C_a\)，由盒数和每盒上界得出。去掉合格比例低于 \(\delta_0/(4C_a)\) 的 \(k\)，余下的不同 \(k\) 总调和质量仍至少 \(\delta_0/4\)。再按上段选 \(j\) 和盒即得同时性。区间数可随 \(N\) 任意改变，因为每个区间的估计对端点一致。

此处没有把多元素数乘积当作二素数表示。实际未解的是排除 (4) 在一个指定偶数上的大规模真素数对超额。单用逐行上筛上界仍不足。
