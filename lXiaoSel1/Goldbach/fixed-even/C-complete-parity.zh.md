# C　用完整的整数分解检验斜率路线的边界

这是对 [对称完整计数](C-complete-simplex.zh.md) 所用信息的检验。以下外层 \(p=N-n\) 是普通整数，**不具备真素数支撑**。所有内层 \(q_i\) 保持真素数，各行共同来自同一个非负外层权，乘积分解和取向交换完全一致。这个权只在当前 \(N\) 固定后定义，不能解释为所有尺度上的同一套素数，更不是真素数反例。

## 1　给定任意有限批小模

设 \(W\) 为任意预先固定的正整数，\(U=\prod_{\ell\mid W,\ \ell\nmid N}\ell\)，其中 \(\ell\) 表示素数。令 \(D_{\neg W}(n)\) 为 \(D(n)\) 的乘积去掉所有 \(\ell\mid W\) 的因子。沿用 [平权稿](C-complete.zh.md) 的 \(\mathfrak S_N,D\)，写 \(\lambda_{\rm L}(n)=(-1)^{\Omega(n)}\)。对 \(1\le n<N\) 置
\[
 \omega_N(n)=\mathfrak S_N D(U)\,D_{\neg W}(n)
 1_{(n,N)=1}\,1_{(N-n,W)=1}\,(1+\lambda_{\rm L}(n)).
\]
将外层的 \(1_{p\ \mathrm{prime}}\log p\) 换成 \(\omega_N(N-p)\)。补数为素数时权严格为零。

尽管如此，任给固定 \(C>0,\ \eta>0\)，对全部 \(a\le N^{1-\eta},\ (a,N)=1\)，每个单位类 \(r\bmod W\) 满足 \(r\equiv N\bmod(a,W)\)，任一 \(0\le y<N\)，均有
\[
 \sum_{\substack{n\le y,\ a\mid n\\ N-n\equiv r\bmod W}}\omega_N(n)
 =\frac y{\varphi([a,W])}
 + O_{W,C,\eta}\left(\frac N{a\log^C N}\right). \tag{1}
\]
不相容类的和为零，非单位类也为零。对相容单位类求和便给 \(y/\varphi(a)\) 主项。因此以 \(a\mid N-p\) 为条件的最大型小模估计、任意给定的有限批外层同余条件和它们的联合版本都不足以看出这个漏点。这里没有声称一般增长模数上所有外层剩余类也满足同一估计。

**证明。** 写 \(n=aj,\ V=W/(a,W)\)，同余条件给出 \(j\bmod V\) 的唯一一类。对 \(\ell\mid(N,W)\) 已自动有 \(\ell\nmid j\)。其余局部条件写成
\[
 D_{\neg W}(a)\sum_{d\mid j} b(d),\qquad
 b(\ell)=
 \begin{cases}
 0 &\ell\mid aW,\\
 -1 &\ell\mid N,\ \ell\nmid W,\\
 1/(\ell-2)&\ell\nmid aNW,
 \end{cases}
\]
\(b\) 乘法且平方自由支撑。因此 \((d,V)=1\)，无符号项按 \(j=dt\) 后的 \(t\) 类计数即可。记 \(B=\sum b(d)/d\)。欧拉因子给
\[
 \mathfrak S_N D(U)D_{\neg W}(a) B
 =\frac W{\varphi(W)}
 \prod_{\ell\mid a,\ell\nmid W}\frac{\ell}{\ell-1}.
\]
右端除以 \(aV\) 恰为 \(1/\varphi([a,W])\)。由于 \(\sum |b(d)|d^{-1/2}\ll N^{o(1)}\)，去尾与取整的误差 \(\ll N^{o(1)}(N/a)^{1/2}\)，满足 (1)。

带符号项用 \(\lambda_{\rm L}(adt)=\lambda_{\rm L}(ad)\lambda_{\rm L}(t)\)。固定模 \(V\) 任一剩余类的 Liouville 前缀和为 \(O_{V,A}(T/\log^A(2T))\)，可由通常 Davenport 的 Möbius 指数和估计作有限 Fourier 展开，并用
\(\lambda_{\rm L}(t)=\sum_{h^2\mid t}\mu(t/h^2)\) 在 \(h=T^{1/4}\) 分段。若 \(y/a<(N/a)^{1/2}\)，直接计数即可。否则把 \(d\) 在 \((N/a)^{1/4}\) 处分开，小 \(d\) 的内段长度至少 \((N/a)^{1/4}\)，且 \(\sum |b(d)|/d\ll (\log\log(3N))^{O(1)}\)。大 \(d\) 由负半阶绝对和节省幂次。取 \(A\) 足够大即得 (1)。因此 (1) 乘任意固定幂除数函数后累计，仍能按需保留任意固定对数幂节省。

## 2　斜率与对称计数

对分盒稿的中段 \(I\)，在 \(k\le N^{1-\eta},\ (k,N)=1\) 且 \(q=(N-p)/k>X\) 在整个 \(I\) 自动成立时，外层替换后
\[
 F^{\omega}_{k,I}=\sum_{q\ {\rm prime},\ N-kq\in I}\log q\,\omega_N(kq)
 =(1-\lambda_{\rm L}(k))\mathfrak S_ND(k)\frac{|I|}{k}
 +O_{W,A,\eta,A_0}\left(\frac N{k\log^A N}\right). \tag{2}
\]
确实 \(q\gg N^\eta\)，去掉 \(q\mid N\) 的影响可忽略，\(D_{\neg W}(kq)=D_{\neg W}(k)(1+O(N^{-\eta}))\)。在 \(\ell\mid U,\ \ell\nmid k\) 处，单位类 \(q\) 中允许的比例为 \((\ell-2)/(\ell-1)\)，恰消去 \(D(U)\) 的相应因子。若 \(\ell\mid U,\ \ell\mid k\)，没有单位类被禁，该因子恰补回 \(D(k)\) 中漏掉的因子。对固定模应用通常素数定理得 (2)。若斜率模型在 \(q=X\) 处还要截断，则把 \(|I|/k\) 改为实际 \(q\) 区间长度即可。

对 [单纯形稿](C-complete-simplex.zh.md) 内任一固定、边界为零测集、远离零坐标和相等坐标的盒 \(B\subset\Delta_m\)，给每个外层整数 \(p=N-\prod q_i\in I\) 权 \(\omega_N(N-p)/\log p\)，记所得完整计数为 \(T_I^\omega(B)\)。则
\[
 \frac{L^2T_I^\omega(B)}{H\mathfrak S_N}
 =(1+(-1)^m)\nu_m(B)+o(1). \tag{3}
\]
固定前 \(m-1\) 个因子令积为 \(k\)，取最后一个 \(q=q_m\)。此时 \(\lambda_{\rm L}(k)=(-1)^{m-1}\)，且 \(\log p\log q=L^2(u_m+O(1/L))\)，\(u_m\) 有固定正下界。用 (2)，再对先定的各素因子用调和和，得 \(du_i/u_i\) 的各因子，并由最后的 \(\log q\) 得 \(1/u_m\)。坐标用 \(\log(N-p)\) 或 \(L\) 的差是一致 \(O(1/L)\)，固定边界邻域的成本按各素因子调和和控制后令邻域缩小。由此得到 (3)，不需关于乘积的独立性假设。

## 3　检验结果

所有内层素因子都是真实且唯一分解，换取向也在同一权上进行。偶数个因子的分离区域整体可达模型的两倍，奇数个因子全为零。这解释了为什么 [完整斜率](C-complete-divide.zh.md) 的外层完整性虽能检出原先的一侧删点，单独依赖 (1) 及其线性组合却仍不能把 (1) 所容许的分布全部排除。**局限**在于这里外层可能为合数，权随 \(N\) 改变，也没有核对反射矩、跨尺度短窗或所有增长模的全部单位类条件。新输入若要有区分力，需利用超出这批条件的外层素性或联合关系。
