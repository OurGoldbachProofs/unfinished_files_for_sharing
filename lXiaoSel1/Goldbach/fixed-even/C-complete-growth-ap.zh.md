# C　删净一段增长模的零类仍可保留高精度整除均值

这是 [增长素模稿](C-complete-growth.zh.md) 第 2 节对照权的独立加强。目的仅为检测哪些输入足以排除漏点。外层 \(p=N-n\) 可以是合数，不能用这个对照替换真实素数去证明或否定母题。

## 1　量词和结果

沿用 [普通整数对照](C-complete-parity.zh.md) 的 \(W\)（固定小模）和 \(U\)，令 \(L=\log N\)，\(\mathcal P=\{b\ {\rm prime}: B<b\le2B,\ b\nmid NW\}\)，\(V=\prod_{b\in\mathcal P} b\)。对照为
\[
 \omega_N^*(n)=\mathfrak S_N D(U)D(V)D_{\neg WV}(n)
 1_{(n,N)=1} 1_{(N-n,WV)=1}\,(1+\lambda_{\rm L}(n)).
\]
取固定 \(0<\eta<1,\ A>0\)。令 \(J\) 为大于 \(4A+100\) 的固定整数。当
\[
 e^{\sqrt L}\le B,\qquad (2B)^{J+1}\le N^{\eta/1000},
\]
有
\[
 \sum_{b\in\{1\}\cup\mathcal P}
 \sup_{a,r,y}\frac aN
 \left|
 \sum_{\substack{1\le n\le y,\ a\mid n\\N-n\equiv r\bmod Wb}}\omega_N^*(n)
 -\frac y{\varphi([a,Wb])}
 \right|\ll_{W,\eta,A} L^{-A}. \tag{1}
\]
其中 \(a\le N^{1-\eta},\ (a,Nb)=1,\ 0\le y<N\)，\(r\) 为模 \(Wb\) 的单位类，满足 \(r\equiv N\bmod(a,W)\)；在 \(b>1\) 时只取 \(r\not\equiv N\bmod b\)。\(b=1\) 对应原来的固定小模。结论在区间端点、\(a,r\) 上同时成立。

因此取 \(B=\exp(\sqrt L)\)，同一权对所有事先固定的 \(\eta,A\) 均有 (1)，门槛可随它们变动。若用 \(B=N^\theta\)，则先固定需要的精度与模数范围，再选足够小的 \(\theta>0\)。不主张这个固定 \(\theta\) 同时支持任意大的 \(A\)。由 (1) 乘回 \(N/a\)，再按 \(a\) 计重求和，可以支付任意事先指定的固定幂除数函数和对数权，所需代价只需加到 \(A\) 中。这包括增长素模稿第 1 节实际用到的外层进程误差。全部模数的零类依旧同时为空，且素数补项仍为零。

## 2　大导子的 Liouville 平均

先证以下辅助估计。令 \(N^{\eta/2}\le T\le 2N,\ Q_0=(2B)^{J+1}\le T^{1/100}\)，\(d\) 只取 \(V\) 的至多 \(J+1\) 个不同素因子之积，包括 1。任意固定 \(D>0\) 有
\[
 \sum_d\max_{\substack{W'\mid W,\ r_0\bmod W'\\ (s,d)=1,\ 0\le t\le T}}
 \left|\sum_{\substack{n\le t,\ n\equiv r_0\bmod W'\\n\equiv s\bmod d}}
 \lambda_{\rm L}(n)\right|\ll_{W,\eta,J,D} T L^{-D}. \tag{2}
\]

固定模 \(W'\) 中先去掉 \(g=(r_0,W')\)，以 \(n=gm\) 和完全乘法性转为模 \(W'/g\) 的单位类。展开为有限个固定模特征 \(\psi\)。对模 \(d\) 的单位类按特征正交展开。每个特征来自唯一导子 \(q\mid d\) 的本原特征 \(\chi\)。写 \(d=qh\)，多出的 \(1_{(m,h)=1}\) 以 \(e\mid h\) 容斥，再用 \(\lambda_{\rm L}\) 完全乘法性和 \(m=ez\)，只多 \(2^{J+1}\) 个不同端点。因 \(\sum_{h\mid V}1/\varphi(h)=\prod_{\ell\mid V}(1+1/(\ell-1))\ll1\)，足以估计
\[
 \sum_{q\mid V,\ q\le Q_0}
 \frac1{\varphi(q)}
 \sum_{\chi\bmod q}^{*}
 \max_{t\le T}\left|\sum_{n\le t}\lambda_{\rm L}(n)\psi(n)\chi(n)\right|.
\]
星号为本原特征。\(q=1\) 由普通整数对照第 1 节的固定模估计支付，任意小端点用平凡界即可。余下 \(q>B\)。

用 \(\lambda_{\rm L}(n)=\sum_{h^2\mid n}\mu(n/h^2)\)。在 \(h>T^{1/20}\) 后对每个特征的费用 \(\ll T^{19/20}\)，乘 \(Q_0\) 仍有幂次节省。对小 \(h\) 设 \(P=T/h^2\ge T^{9/10}\)。需要对 Möbius 和在 \(Q<q\le2Q,\ B/2\le Q\le Q_0\) 上证明
\[
 \sum_{\substack{Q<q\le2Q\\(q,W)=1}}
 \frac1{\varphi(q)}
 \sum_{\chi\bmod q}^*
 \max_{v\le P}\left|\sum_{n\le v}\mu(n)\psi(n)\chi(n)\right|
 \ll_W P L^{C_1}/Q + P^{1/2} Q^2 . \tag{3}
\]
右端按二进模段和小 \(h\) 求和即为 \(O_D(TL^{-D})\)，因 \(Q\gg e^{\sqrt L}\)，且 \(Q_0\le T^{1/100}\)。

**证明 (3)。** 设 \(z=P^{1/4},\ \mu_s=\mu 1_{n\le z},\ \mu_l=\mu-\mu_s\)，用精确卷积
\[
 \mu=2\mu_s-\mu_s*\mu_s*1+\mu_l*(\mu_l*1).
\]
前两项对每个特征费用 \(O_W(z+z^2 q)\)，因为 \(\psi\chi\) 非主且周期至多 \(Wq\)。按模求和即给第二项。末项按 \(m\sim M,n\sim K\) 二进分割，\(M,K\gg z,\ MK\le P\)，系数分别由 1 与 \(\tau\) 控制。将固定 \(\psi\) 吸收到系数中。对随特征变化的 \(mn\le v\) 可以一致拆开，用 \(v'=\lfloor v\rfloor+1/2,\ \sigma=1/\log(2P)\) 及截断 Perron 核
\[
 1_{mn\le v}=
 \frac1{2\pi i}\int_{\sigma-iP^4}^{\sigma+iP^4}
 \left(\frac{v'}{mn}\right)^s\frac{ds}{s}+O(P^{-3}).
\]
确实 \(mn\le4P,\ |\log(v'/(mn))|\gg1/P\)，无限核的两尾分部积分即得误差。拆开后 \(v'^\sigma=O(1)\)，积分只费 \(O(L)\)。对两个 Dirichlet 多项式用 Cauchy 和本原特征大筛
\[
 \sum_{Q<q\le2Q}\frac q{\varphi(q)}
 \sum_\chi^*\left|\sum_{m\sim M}a_m\chi(m)\right|^2
 \ll (M+Q^2\log(2Q))\sum_{m\sim M}|a_m|^2 .
\]
此弱形式可直接由本原特征 Gauss 和与正交化到约分点的加性大筛。具体地，每个本原特征用模 \(q\) 的 Gauss 和展开，模长 \(\sqrt q\)，放大到全部特征再正交给出单位分子上加性和的平方和。各点圆周间距 \(\ge 1/(4Q^2)\)，几何和 Gram 矩阵行绝对和至多 \(O(M+Q^2\log(2Q))\)，用对偶即得。因 \(Q^2\log(2Q)\ll z\)，单个双线性块总费用
\[
 \ll \frac{L^{O(1)}}Q
 \sqrt{(M+Q^2\log(2Q))(K+Q^2\log(2Q))MK}
 \ll P L^{O(1)}/Q.
\]
这里用 \(\sum_{n\le K}\tau(n)^2\ll K\log^3(2K)\)，二进块数也仅为对数幂。Perron 截断的总误差可并入此界，故 (3) 与 (2) 成立。

## 3　截断容斥与主项

对 (1) 固定 \(b,a,r\)，置 \(T_a=N/a\ge N^\eta,\ V_0=W/(a,W)\)。写 \(n=aj\)，则 \(j\bmod V_0 b\) 为唯一一类，其模 \(b>1\) 时为单位类。固定小模 \(W\) 和增长模 \(b\) 的单位性已自动满足。按普通整数对照，把其余局部因子写成
\[
 D_{\neg WV}(a)\sum_{d\mid j}g(d),\quad
 g(\ell)=
 \begin{cases}
 0&\ell\mid aWV,\\
 -1&\ell\mid N,\ \ell\nmid W,\\
 1/(\ell-2)&\ell\nmid aNWV .
 \end{cases}
\]
这里 \(g\) 乘法、平方自由支撑。统一上界 \(G(d)\) 可取平权稿 \(|b_N(d)|\)，于是
\(\sum G(d)/d\ll(\log L)^{O(1)},\ \sum G(d)/\sqrt d\le N^{o(1)}\)。
所有外部乘积 \(\mathfrak S_ND(U)D(V)D_{\neg WV}(a)\ll_W(\log L)^{O(1)}\)。在对 \(V\) 的零类容斥之前，先丢弃 \(d>N^{\eta/4}\)，逐 \(b\) 绝对误差归一化后 \(\ll N^{-\eta/8+o(1)}\)，乘 \(2B\) 仍可忽略。

余下写 \(j=dt\)。若 \(\ell\mid V,\ell\mid a\) 则 \(\ell\nmid N-adt\) 自动成立，\(b\) 的条件亦已处理。对其余 \(\ell\mid V,\ \ell\nmid ab\)，排除 \(N-adt\equiv0\bmod\ell\)。精确容斥保留 \(c\mid V,\ (c,ab)=1,\ \omega(c)<J\) 的项。余项逐点绝对值由恰含 \(J\) 个因子的交集计数控制，这是有限二项式交错和恒等式。每一交集中 \(t\) 落在模 \(V_0bc\) 的唯一类，模 \(bc\) 为单位类。在这里 \(b=1\) 也适用。故余项逐 \(b\) 至多
\[
 (\log L)^{O(1)}
 \left[\frac{T_a}{b}\left(\sum_{\ell\mid V}\frac1\ell\right)^J
 +N^{\eta/4+o(1)}(2B)^J\right].
\]
同一取整误差上界适用于全部保留项的无符号计数。归一化后在 \(b\) 上求和用 \(\sum_{\ell\mid V}1/\ell\ll1/\log B\ll L^{-1/2}\)，得到 \(O(L^{-A})\)。

带符号项的截断和用 (2)。为说明上确界的顺序，先把每个模数 \(b\) 对 \(T_a\) 的最大值放大到 \(N^\eta\le T_a\le N\) 各二进段上最大值之和。在 \(T_a\in[P/2,P]\) 中对每个保留的 \(d\) 固定 \(T=P/d\ge N^{\eta/2}\)，将 \(|g(d)|\) 换成 \(G(d)\)，对剩余类及端点取 (2) 的最大值。导出模 \(bc\) 至多出现 \(J+1\) 次，因为拆出 \(b=1\) 或一个素因子即可。在 \(b\) 上求和并乘归一化因子 \(\le2/P\)，一段一项费用 \(\ll G(d)L^{-D}/d\) 乘固定对数幂。任取 \(D\) 足够大，再求 \(d\) 与二进段之和，即为 \(O(L^{-A})\)。

无符号主项可补回完整欧拉积，\(d\) 的尾和及 \(c\) 的高阶项同上。其归一化前的值为
\[
 \frac{y}{aV_0 b}
 \mathfrak S_ND(U)D(V)D_{\neg WV}(a)
 \prod_{\ell}(1+g(\ell)/\ell)
 \prod_{\ell\mid V,\ell\nmid ab}(1-1/\ell).
\]
当 \(\ell\mid V\) 而 \(\ell\nmid ab\) 时，外层校正与最后一个因子正好抵消；若 \(\ell\mid V,\ell\mid ab\)，则留下 \(\ell/(\ell-1)\)。其余局部计算同固定模稿。总乘积恰为
\[
 \frac W{\varphi(W)}\frac b{\varphi(b)}
 \prod_{\ell\mid a,\ell\nmid W}\frac{\ell}{\ell-1}.
\]
这给出 \(y/\varphi([a,Wb])\)，证明 (1)。

## 4　消费者和严格界限

取 \(W=1,\ \eta=1/2\)，把 (1) 中的 \(a\) 代为先除后展开时的联合模 \(a'd\le\sqrt N\)。对每个 \(b\) 按 \(\tau(a)^6\log^{O(1)}N\) 放大，求和只需提高固定精度 \(A\)。当 \(b\mid a\) 且 \(r\ne N\bmod b\) 时进程本来为空，故本稿对 \((a,b)=1\) 的限制没有遗漏消费者。再取 \(\theta\) 同时满足增长素模稿与本稿的预算，便能用同一对照权同时通过完整斜率、全部好模的允许类及相应高精度整除估计。这个现象依赖选定的单段模数和给定 \(N\)，并未处理外层必须全部是真素数、所有增长模的所有联合条件，或跨 \(N\) 的同一支撑。
