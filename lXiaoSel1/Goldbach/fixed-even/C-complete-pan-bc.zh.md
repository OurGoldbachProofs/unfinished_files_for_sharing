# C　双大合数模的中央部分可消去

沿用 [双大除数稿](C-complete-pan.zh.md)，\(Q=\sqrt N/L^B,\ L=\log N\)，固定 \(0<\eta<1/10\)。这里只消去双大除数展开中的一块。采用项目 [早先的 Bettin–Chandee 迁移推导](../early/workers/unconditional-support-15/vector-bettin-chandee.md) 的同一指数范围。本次处理双合数的 Möbius 卷积权、硬区间、与 \(N\) 共享因子的模数及所有合格二进盒的求和。没有提升单侧素数或合数进程的 BV 水平。

## 1　可去掉的范围

将 \(Q<d,e\le3N/4\) 分为二进矩形 \(D/2<d\le D,\ E/2<e\le E\)，容许首尾截短。写 \(a=\log D/L,\ b=\log E/L\)。固定 \(\delta>0\)，若
\[
 e_1(a,b)=\tfrac3{20}+\tfrac7{10}(a+b)+\tfrac14\max(a,b)\le1-\delta,
 \qquad e_2(a,b)=\tfrac78(a+b)+\tfrac18\max(a,b)\le1-\delta,\tag{1}
\]
则对任意固定 \(A>0\)，
\[
 \sum_{x+y=N,\ x,y\in I}
 \left(\sum_{d\mid x,\ d\ {\rm in\ box}}\lambda(d)\right)
 \left(\sum_{e\mid y,\ e\ {\rm in\ box}}\lambda(e)\right)
 \ll_{A,\delta,\eta}N/L^A.\tag{2}
\]
所以所有合格盒的合计为 \(o(U)\)。平衡方块可到任意固定的 \(\theta<17/33\)，即两个除数都在 \((Q,N^\theta]\)。若一边只到指数 \(1/2+o(1)\)，另一边可到任意固定的 \(\theta<10/19\)。两个等号端点都不在已证范围内。这里消去的是这些双大除数的**有符号合计**。

## 2　零频

先加强双大除数稿小模数核的余项。记其 \(T_0=N^{1/10}\) 及
\(W(Z)=\sum_{am\le Z}\psi(a)\mu(m)/(am)\)。由该稿 (3) 和带任意固定对数幂节省的 PNT，
\[
 W(Z)=s_\eta/L+O_{A,\eta}(L^{-A})\qquad (N^{1/5}\le Z\le N).
\]
二元系数 \(h^{(2)}_N(j,k)\) 的局部生成因子见该稿第 3 节。取 \(\sigma=1/\log L\)，则
\[
 \sum_{j,k}|h^{(2)}_N(j,k)|(jk)^\sigma\ll\mathfrak S_N.
\]
确实 \(p\nmid N\) 处的绝对非平凡部分是 \(O(p^{-2+2\sigma})\)。\(p\mid N\) 处的绝对因子为 \(1+(1/p-1/p^2)p^{2\sigma}/(1-p^{\sigma-1})^2\)。和零次矩的比值之积有界，因为 \(p\le L\) 时 \(p^{2\sigma}-1\ll\sigma\log p\)，其余整除 \(N\) 的素数至多 \(L/\log L\) 枚，每项 \(p^{-1+2\sigma}\le e^2/L\)。故 \(jk>N^{1/5}\) 的绝对和比 \(\mathfrak S_N\) 小任意对数幂。

在任意矩形截点 \(Q\le Z_1,Z_2\le3N/4\) 上重复双大除数稿的卷积拆分，核的公因子误差仍是 \(N^{-\eta/10+o(1)}\)，因为证明中只使用调和和及除数界。由上式对 \(W(Z_1/j)W(Z_2/k)\) 求和得到
\[
 \sum_{d\le Z_1,e\le Z_2}
 \frac{\lambda(d)\lambda(e)}{de}(d,e)1_{(d,e)\mid N}
 =s_\eta^2\mathfrak S_N/L^2+O_{A,\eta}(L^{-A}).
\]
已吸收 \(\mathfrak S_N\ll L^{O(1)}\)。每个盒四角相减，零频主项严格抵消。

## 3　非零频

采用 [Bettin–Chandee, *Trilinear forms with Kloosterman fractions*, Theorem 1](https://arxiv.org/abs/1502.00769v1) 的三线性估计。此处按本机公开主仓快照声明第 64–81 行 核对所需形式，该文件 SHA-256 为 `2B2075A530B4A95457D1E59D1E25B1E4D53AE86C7971AE1DA530A980B7753B27`。沿用已存结果，不声称本次另作编译或公理审计。对 \(k\asymp K,m\asymp M,n\asymp V,\ (m,n)=1,\ \vartheta\in\mathbb Z\setminus\{0\}\)，任意三列系数的相位 \(e(\vartheta k\bar m/n)\) 三线性和的绝对值，至多为三个 \(\ell^2\) 范数之积乘
\[
 \ll_\epsilon ((|\vartheta|+KMV)(M+V))^\epsilon
 (1+|\vartheta|K/(MV))^{1/2}
 \big((KMV)^{7/20}(M+V)^{1/4}
      +(KMV)^{3/8}(K(M+V))^{1/8}\big).\tag{3}
\]

先按 \(g=(d,e)\mid N\) 切开。不整除时同余式无解且零频为零。由 \(a,b\ge1/2-o(1)\) 及 (1)，\(a,b<.53\) 对充分大 \(N\) 成立。若 \(g>N^{1/10}\)，原区间计数减去 CRT 均值的误差每对至多常数，模数对总计至多
\(N^{o(1)}DE/N^{1/5}\)（对 \(g\mid N\) 求和）。每个系数 \(N^{o(1)}\)，已有幂节省。

固定其余 \(g\)，写 \(d=gm,e=gn,\ X=N/g,\ M=D/g,\ V=E/g\)。令 \(x=gm r\)，要求 \(r\equiv X\bar m\bmod n\)。先将区间指示函数换为关于 \(x/N\) 的光滑权 \(w\)，端点过渡宽 \(N^{-\rho}\)，各阶导数 \(O_j(N^{j\rho})\)，其中 \(\rho>0\) 待选。Poisson 的非零项为
\[
 \frac{X}{mn}\sum_{k\ne0}\widehat w(kX/(mn))e(kX\bar m/n).
\]
符号约定不影响估计。在正、负两个二进 \(k\) 段分别用 (3)，取 \(\vartheta=\pm X\)。在归一化的三个二进变量上用分部求和分离光滑因子。具体地，三变量各至多一次求导后的绝对上界为
\[
 \ll \frac{X}{MV} N^{O(\rho)}(1+KX/(MV))^{-6}.
\]
只需对 \(\widehat w\) 的前三阶导数用固定次分部积分。截短子区间的三个系数范数不会增加，三维分部求和只引入绝对常数。此步必须保留 \((1+XK/(MV))^{1/2}\)，因为 \(X\) 随原偶数增长。

令 \(a'=\log M/\log X,\ b'=\log V/\log X\)。将 (3) 乘以 \(X/(MV)\) 和范数上界 \((KMV)^{1/2}N^{o(1)}\)，在 \(K=MV/X\) 代入，所得两项幂次正是 \(X^{e_1(a',b')}, X^{e_2(a',b')}\)。一般 \(K\) 只须另乘
\((1+z)^{1/2}z^{17/20}\) 与 \((1+z)^{1/2}z\)，\(z=KX/(MV)\)。再乘上述衰减因子后二进可和，亦包括 \(MV<X\) 的情形。因 \(a'\le a,\ b'\le b\)，(1) 有同样余量。先取 \(\rho,\epsilon\) 足够小，累计所有 \(g\mid N\) 仍有幂节省。

最后将光滑窗换回硬窗。非零计数差只涉及 \(O(N^{1-\rho}+1)\) 个 \(x\)，每点两侧的绝对除数权之积为 \(N^{o(1)}\)，零频差同样有幂节省，因为 \(\sum_{d,e\le N}(d,e)/(de)\ll(1+\log N)^3\)。这证明 (2)。

## 4　实际剩余

令 \(\mathcal B\) 为不满足 (1) 的盒集合，\(\mathcal E(D,E)\) 为 (2) 左侧。按双大除数稿，
\[
 D_N=s_\eta^2+U^{-1}\sum_{(D,E)\in\mathcal B}\mathcal E(D,E)+o(1).
\]
在 \(\eta=2^{-44}\) 时，若对全部充分大偶数证明上式剩余和至少 \(-.005 U\)，仍足够推出所需真素数结论。此处未证明该不等式。尤其 \(d\) 或 \(e\) 接近 \(N\) 的长边并未处理，混合长边也不能用 (2) 当成单侧 BV 估计删去。
