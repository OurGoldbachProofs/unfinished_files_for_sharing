# C　指定平移时，用分离权恢复真素数的代价

用于检验 [KC 标记计数](C-complete-kc-marked.zh.md) 的一种去标记尝试。若想把
\[
       x+q=N,\qquad q=h+az,\qquad x+az=N-h
\]
送入原估计，真素数条件落在 \(h+az\) 上。KC 末列允许任意有界 \(c(z)\)。本文放宽到任意多个 \(\gamma(a)c(z)\) 的有号和，量化其在一个实际标记矩形上恢复真素数的必要代价。以下是项目 Dirichlet GRH 下的纸面推论，适用于**每个**指定的平移，没有关于 \(h\) 的例外集。

## 1　系数代价与秩

令 \(N\) 为充分大偶数，\(L=\log N\)。任取整数 \(-2N\le h\le-N\)，置 \(D=N-h\)。令 \(A=N^{o(1)}\)，选任意非空
\[
 \mathcal A\subset [A,1.02A]\cap\mathbb N,\quad K=|\mathcal A|,\quad
 (a,hD)=1,\quad \max_{a\in\mathcal A}|a/\varphi(a)-1|=o(1).
\]
取
\[
 \mathcal J=\mathbb Z\cap[(N/3-h)/A,(N/2-h)/A],\quad
 Z=|\mathcal J|\asymp N/A,\qquad
 \mathcal Z=\{z\in\mathcal J:(z,D)=1\}.
\]
对整个矩形有 \(N/3\le q=h+az\le .55N\)，余数 \(x=N-q\) 在 \([.45N,2N/3]\)。这里 \((x,D)=(az,D)=1\) 恰对应末列的互素条件。记
\[
 P_{a,z}=1_{\mathbb P}(h+az),\quad
 \rho=\varphi(D)/D,\qquad
 \sigma=\prod_{p\mid D,\ p\nmid h}\frac{p-2}{p-1}.
\]
若 \(2\mid D\) 则 \(2\mid h\)，故 \(\sigma>0\)。有
\[
 \rho\gg 1/\log L,\qquad
 \sigma/\rho
 =\prod_{p\mid D,\ p\nmid h}\left(1-\frac1{(p-1)^2}\right)
     \prod_{p\mid D,\ p\mid h}(1-1/p)^{-1}\gg1.                   \tag{1}
\]
第一界用 \(p\le L\) 的 Mertens 乘积和 \(p>L\) 的素因子个数。所有估计对上述范围一致。

设复矩阵 \(B\) 在整个 \(\mathcal A\times\mathcal Z\) 上满足
\(\|P-B\|_F\le\delta\|P\|_F\)，下标 \(F\) 表示各元素模平方和的平方根。对每个固定 \(0\le\delta<1/\sqrt2\) 有
\[
 \boxed{\displaystyle
 \frac{\operatorname{rank}B}{K}\ge
      \frac12\left(\sqrt{1-\delta^2}-\delta\right)^2-o(1).}        \tag{2}
\]
而且对任意有限分解 \(B_{a,z}=\sum_j\gamma_j(a)c_j(z)\)，
\[
 \boxed{\displaystyle
 \sum_j\|\gamma_j\|_\infty\|c_j\|_\infty
       \ \ge\ (1/\sqrt2-\delta-o(1))\sqrt{\frac{\sigma K}{\rho L}} .} \tag{3}
\]
还有另一种适用场合。若 \(0\le B\le P\) 且 \(\sum B\ge\eta\sum P\)，固定 \(0<\eta\le1\)，则不要求上述平方误差，(3) 仍成立，只需把前因子换成 \(\eta/\sqrt2-o(1)\)。

## 2　真素数的一阶量与局部密度

先证每行素数个数为 \((1+o(1))\sigma Z/L\)。对 \((z,D)=1\) 用 Möbius 反演，固定 \(e\mid D\) 且 \(e\mid z\) 时，真素数处于模 \(ae\) 的 \(h\) 类，区间实长 \(aN/(6A)=a(Z+O(1))\)。当 \((h,e)=1\)，[平移稿第 2 节所引 twistedPrefix](C-complete-kc-shifted.zh.md) 和特征正交给对数权主项为实长除以 \(\varphi(ae)\)，误差 \(O(\sqrt N L^2)\)。该声明对任意模数有效，这里 \(ae\le N^{1+o(1)}\)，真素数幂的删除也含在此误差中。当 \((h,e)>1\)，素数须整除 \(h\)，付 \(O(L^2)\) 已足够。因 \((a,D)=1\)，求和后得到
\[
 \frac a{\varphi(a)}(Z+O(1))
      \sum_{e\mid D,\ (e,h)=1}\frac{\mu(e)}{\varphi(e)}
       +O(N^{1/2+o(1)})
 =(1+o(1))Z\sigma.
\]
再用 \(\log q=L+O(1)\)。因此
\[
 |\mathcal Z|=(1+o(1))\rho Z,\qquad
 \|P\|_F^2=\sum P=(1+o(1))K Z\sigma/L.                            \tag{4}
\]
前式直接反演即可，误差 \(O(\tau(D))\)。

固定 \(0<\epsilon<1/4\)，置 \(Y=N^\epsilon,\ Q=N^{1/2-\epsilon},\
 u=1/2-2\epsilon\)。引入实测试矩阵
\[
 T_{a,z}=1_{(h+az,D)=1}
    \sum_{\substack{Y<d\le Q\\(d,aD)=1}}
       \frac{\mu(d)c_d(h+az)}{\varphi(d)},\qquad
 H_a=\sum_{\substack{Y<d\le Q\\(d,aD)=1}}\frac{\mu^2(d)}{\varphi(d)} .
\]
这里 \(c_d(v)=\sum_{b\bmod d}^{*}e(bv/d)\) 为 Ramanujan 和，与分离权中的 \(c_j\) 无关。对 \(q=h+az\) 素数且 \(q\nmid D\)，有 \(q>Q\)，故 \(T_{a,z}=H_a\)。一行只有 \(O(1)\) 个 \(q\mid D\) 的素数。

一致有
\[
                         H_a=(u+o(1))\rho L.                    \tag{5}
\]
为核对变动模数，令 \(C=aD\)，把 \(\mu^2(n)1_{(n,C)=1}/\varphi(n)\) 写成 \(1/n\) 与乘性函数 \(g_C\) 的 Dirichlet 卷积。若 \(p\mid C\)，仅 \(g_C(p)=-1/p\) 非零，若 \(p\nmid C\)，仅 \(g_C(p)=-g_C(p^2)=1/(p(p-1))\) 非零（均指正次幂）。于是 \(\sum g_C(n)=\varphi(C)/C\)，且
\[
 \sum |g_C(n)|\log(2n)
 \ll \prod_{p\mid C}(1+1/p)
    \left(1+\sum_{p\mid C}\frac{\log p}{p}\right)
 \ll (\log L)^2 .
\]
末步按 \(p\le L\) 与 \(p>L\) 分开，用 Mertens 及 \(\log C=O(L)\)。调和和卷积给前缀 \((\varphi(C)/C)\log t+O((\log L)^2)\)，对 \(n>t\) 的补尾用 \(\log n\ge\log t\)。结合 (1) 及 \(\varphi(a)/a=1+o(1)\)，得到 (5)。

## 3　Gram 矩阵的每个非对角项

置 \(J_0=u\rho^2\sigma ZL\)。对固定 \(\epsilon\)，下式按算子范数成立。
\[
                         TT^*=(\mathrm{Id}+o(1))J_0.            \tag{6}
\]
计算第 \(a,b\) 项，把 \(z\) 放回 \(\mathcal J\)，带条件
\[
 (z,D)=(h+az,D)=(h+bz,D)=1.
\]
对每对分母 \(d,f\) 展开
\(c_d(v)=\sum_{j\mid d,\ j\mid v}\mu(d/j)j\)，并对三条互素条件分别反演。每项只有一组一元线性同余，在本区间的计数等于 \(Z\) 倍完整周期密度加 \(O(1)\)，不相容项为零。总取整误差至多
\[
 O\left(\tau(D)^3
      \left(\sum_{d\le Q}\frac{\sum_{j\mid d}j}{\varphi(d)}\right)^2\right)
 =O(Q^2 N^{o(1)}).
\]
完整周期平均中，模 \(D\) 的限制与 \(d,f\) 互素，独立给出 \(0\le\kappa_{ab}\le1\)。对角时 \(\kappa_{aa}=\rho\sigma\)，因为每个 \(p\mid D\) 排除 \(z=0,-h/a\bmod p\)，这两类在 \(p\mid h\) 时重合。

再把 \(c_f\) 写为其共轭，用加法特征。乘以 \(a,b\) 后频率仍分别为既约分母 \(d,f\)，故只允许 \(d=f\)。此时两个分子满足 \(a t=b t'\bmod d\)，保留的常数相位之和为
\(\sum_{t\bmod d}^*e(h(1-a\bar b)t/d)=c_d(h(b-a))\)，最后一步用 \(b\) 为单位。于是
\[
 (TT^*)_{ab}
 =Z\kappa_{ab}\sum_{\substack{Y<d\le Q\\(d,abD)=1}}
    \frac{\mu^2(d)c_d(h(b-a))}{\varphi(d)^2}
       +O(N^{1-2\epsilon+o(1)}).                                \tag{7}
\]
当 \(a=b\) 时分母和为 \(H_a\)。当 \(a\ne b\) 时 \(w=h(b-a)\ne0\)，\(|w|\le N^{1+o(1)}\)，绝对和至多
\[
 Y^{-1/2}\prod_{p\mid w}\left(1+\frac{\sqrt p}{p-1}\right)
           \prod_{p\nmid w}\left(1+\frac{\sqrt p}{(p-1)^2}\right)
 \ll N^{-\epsilon/2}\exp(O(\sqrt L)).
\]
用 \(p\le L\) 和 \(p>L\) 分开即可。因 \(K=N^{o(1)}\) 且 \(J_0=N^{1+o(1)}\)，每行非对角绝对和及取整误差均为 \(o(J_0)\)。对角由 (5) 给出 (6)。

## 4　消费

由 (4)–(6) 及第 2 节在真素数上的取值，
\[
 \|T\|_{\rm op}=(1+o(1))\sqrt{J_0},\qquad
 \|T\|_F=(1+o(1))\sqrt{KJ_0},\qquad
 \frac{\langle T,P\rangle}{\|T\|_F\|P\|_F}=\sqrt u+o(1).          \tag{8}
\]
最后一式分子为 \((u+o(1))\rho\sigma KZ\)。这正是加入 \(1_{(h+az,D)=1}\) 后局部密度在归一比值里消去的地方。

取 \(E\) 为 \(B\) 的列空间的正交投影，设
\(\alpha=\|(1-E)P\|_F/\|P\|_F\le\delta\)，
\(\beta=\|ET\|_F/\|T\|_F\le (1+o(1))\sqrt{\operatorname{rank}B/K}\)。
投影两部分各作 Cauchy，
\[
 \sqrt u+o(1)\le\beta\sqrt{1-\alpha^2}+\alpha\sqrt{1-\beta^2}
       =\sin(\arcsin\alpha+\arcsin\beta).
\]
若 \(\delta<\sqrt u\)，必有
\(\beta\ge\sqrt u\sqrt{1-\delta^2}-\delta\sqrt{1-u}-o(1)\)。
先固定 \(\epsilon\) 取下极限，再令 \(\epsilon\downarrow0\)，即得 (2)。

同理 \(\Re\langle T,B\rangle\ge(\sqrt u-\delta-o(1))\|T\|_F\|P\|_F\)。每个分离权的内积绝对值至多
\[
       \|T\|_{\rm op}\sqrt{K|\mathcal Z|}\,
                       \|\gamma_j\|_\infty\|c_j\|_\infty .
\]
由 (4)、(8) 得 (3)。若使用 \(0\le B\le P,\ \sum B\ge\eta\sum P\)，在 \(q\mid D\) 外逐项有 \(\langle T,B\rangle\) 的系数 \(H_a\)，被排除的总质量仅 \(O(K)\)。于是可用 \(\eta\sqrt u-o(1)\) 取代 \(\sqrt u-\delta-o(1)\)。这证明了非负下权结论。

## 5　与实际标记的交集及不能推出的事

沿用 [KC 稿第 1 节](C-complete-kc-marked.zh.md) 选定的固定 \(k\) 个互不相交素数带，中心取 \(D=N-h\)。例如取 \(0<\alpha<\beta<1/2\)，\((\log D)^\alpha\le\lambda_i\le(\log D)^\beta\)，相邻比至少 7。令 \(P_i=e^{\lambda_i}\)，在每带只看 \(P_i<p_i\le(1+1/(100k))P_i\)，删去整除 \(hD\) 的素数。以 \(A=\prod_iP_i\) 取全部乘积 \(a=\prod_i p_i\)，则
\[
 A\le a\le1.02 A,\qquad
 K\asymp_k A\prod_i\lambda_i^{-1}=N^{o(1)},\qquad
 K/L^C\longrightarrow\infty\quad\text{对每个固定 }C .
\]
这是普通素数定理，删去的 \(O(L)\) 枚无关紧要。所有标记互素与 \(\varphi(a)\) 条件均符合第 1 节。故即便允许独立的首列系数 \(\gamma(a)\)，逐项用三角不等式支付分离和的代价也超过每个固定对数幂。该代价无法由仅给某个固定 \(DL^{-B_0}\) 的误差预算吸收。实际 KC 声明还没有赋予任意首列权，这里只是在放宽的可分离表示类别中推导必要代价。

范围有三个限制。

1. 这里测试的是整个实际矩形上的 \(1_{\mathbb P}(h+az)\)。没有要求在 \(x=mn\) 的某个特殊薄支撑上仍有同样的秩下界，也没有证明 KC 可以独立抽取本文矩形。
2. 同一 \(q\) 可以有多个 \(a\)。若先在同一 \(q\) 的所有标记上相加，只要求相加后为素数权，本文没有给有号抵消后的必要代价。若要求非负且逐格只在素数上有值，才可直接使用第 1 节的非负版本。
3. 这项检验没有对真实 \(x=N-q\) 也为素数的联合数量给出下界。它识别出一种失效的去标记步骤，不能排除直接控制有号和或使用另一项算术输入。
