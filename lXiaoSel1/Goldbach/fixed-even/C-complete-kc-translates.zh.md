# C　平移后覆盖指定真素数与同一大模数上的两侧计数

沿用 [Vaughan 逐列稿 (1)](C-complete-kc-vaughan.zh.md) 的项目 Dirichlet GRH 与 KC 输入。原坐标中，若 \(q=N-p\) 本身为素数，则没有可用标记。本页在有限个不同的偶数 \(T_i=N-h_i\) 上应用该估计，使原题要检验的 \(q\) 几乎全部可写成 \(q=h_i+az\)。同时在同一个 \(z\) 上计数 \(p=T_i-a'z\)。两者之和精确为 \(N+(a-a')z\)。对角 \(a=a'\) 的困难将在第 5 节单列。

## 1　结论

固定任意 \(A,D,E>0\)，\(0<\alpha<\beta<1/2\)。令 \(N\) 为充分大偶数，\(L=\log N,\ \ell=\log L,\ I=[N/3,2N/3],\ H=N/3\)。存在只依赖这些固定参数的正整数 \(r,k\) 和 \(r\) 个偶数 \(0<h_i<N^{1/4}\)，使下述结论成立。

除 \(O(N L^{-A})\) 个例外，对每一个真素数 \(q\in I\)，可选 \(i,a,z\) 及 \(k\) 条带，满足
\[
 \begin{gathered}
      q=h_i+az,\qquad T_i=N-h_i,\qquad (az,T_i)=1,\\
 L^\alpha\le\lambda_1,\quad 7\lambda_j\le\lambda_{j+1},
 \quad \lambda_k\le L^\beta,\qquad
 a=\prod_{j=1}^k p_j,\qquad
 e^{5\lambda_j/4}\le p_j\le e^{7\lambda_j/4},\quad p_j\ {\rm prime}.
 \end{gathered}
\]
记 \(\mathcal A\) 为每个完整带 \(e^{\lambda_j}<p\le e^{2\lambda_j}\) 内各取一枚 \(p\nmid T_i\) 所得的乘积集。对**同一组选取**，所有实区间
\[
         B\subset[0.9a,1.1a],\qquad |B|\ge aL^{-D}
\]
同时有
\[
 \begin{aligned}
 K(B)&=\#(\mathcal A\cap B)\asymp_k |B|/\lambda_k,\\
 \frac{1}{K(B)}
 \sum_{\substack{a'\in\mathcal A\cap B\\T_i-a'z\ {\rm prime}}}
                    \log(T_i-a'z)
          &=\mathfrak S_{T_i z}+O(L^{-E})
           =\mathfrak S_N(1+O(1/\ell))+O(L^{-E}).                 \tag{1}
 \end{aligned}
\]
这里 \(\mathfrak S_n=2\prod_{p>2}(1-(p-1)^{-2})\prod_{p>2,p\mid n}(p-1)/(p-2)\)。例外是按 \(q\) 计数，允许先指定 \(A\) 再取固定带数。所有结论都逐个 \(N\) 成立。

特别地，可分别取 \(a<a'\le a(1+L^{-D})\) 与 \(a(1-L^{-D})\le a'<a\)。在指定的同一大模数 \(z\) 上，有
\[
   p\equiv N-q\bmod z,\qquad
   0<\pm(p+q-N)\le N L^{-D},\qquad
   z\ge (N/4)e^{-3L^\beta}.                                      \tag{2}
\]
两个方向各有 \(\gg_k \mathfrak S_N a/(\lambda_k L^{1+D})\) 个真素数 \(p\)。在 \(q\) 已给定的条件下，此处只能选出某个这样的模数。没有对所有预先指定的 \(z\) 作断言。

## 2　取有限个平移并排除公因子

取 \(r(\beta-\alpha)>A+3\)，\(w=L/10,\ W=\prod_{p\le w}p\)。令
\[
              h_i=(j+i)W,\qquad 1\le i\le r.
\]
可以选择一个 \(1\le j\le N^{1/10}\)，使所有 \(T_i=N-h_i\) 同时没有 \(w<p\le L^{A+6}\) 的素因子。事实上对每个这样的 \(p\)，恰有 \(r\) 个互异的 \(j\bmod p\) 被排除。由 Mertens，
\[
 \prod_{w<p\le L^{A+6}}(1-r/p)\to (A+6)^{-r}>0 .
\]
对包含排除用相邻奇偶截断，足够大的固定截断阶就能把误差压到这一常数的一半以下，因为 \(\sum r/p=O_{A,r}(1)\)。模数的选择与余类个数均为固定对数幂，取整误差 \(o(N^{1/10})\)。由素数定理 \(W=N^{1/10+o(1)}\)，于是有上述大小的 \(h_i\)。

对真素数 \(q\in I\)，\(m_i=q-h_i\) 没有 \(p\le w\) 的素因子。若 \((m_i,T_i)>1\)，必有 \(p\mid T_i,\ p>L^{A+6}\)，且 \(q\equiv h_i\bmod p\)。按整数计数，即使先对 \(i,p\) 求并，也只有
\[
              O_r(L(N/L^{A+6}+1))=O(N L^{-A-4})
\]
个例外。因此可同时要求所有 \((m_i,T_i)=1\)。又 \(p\le w\) 时 \(p\mid T_i\) 等价于 \(p\mid N\)，而 \(z\mid m_i\) 无这样的素因子。对任意 \(b\le N^2\)，
\[
   \sum_{p>w,\ p\mid b}\frac1{p-2}
      \ll \frac{\log b}{w\log w}\ll1/\ell.
\]
这说明 \(\mathfrak S_{T_i z}/\mathfrak S_N=1+O(1/\ell)\) 一致成立。此处选择 \(h_i\) 含小素数乘积，正是为了保留 \(N\) 的局部因子。

## 3　同时缺少标记的整数只有任意给定的对数幂小量

以 \(\lambda_j^*=(4/3)^j L^\alpha\)，\(j\ge0,\ \lambda_j^*\le L^\beta\) 建网。各中心区间
\[
            [5\lambda_j^*/4,\ 7\lambda_j^*/4]
\]
的并包含 \([2L^\alpha,L^\beta]\)，相邻有重叠。令 \(\mathcal P\) 为 \(2L^\alpha\le\log p\le L^\beta\) 的素数集合，并删去所有整除 \(\prod_i T_i\) 的素数。每枚 \(p\in\mathcal P\) 指定给第一个覆盖 \(\log p\) 的中心区间。删去的倒数和为 \(O_r(L e^{-2 L^\alpha})\)。

给定 \(k\)，若 \(m_i\) 所占的中心区间中不能选出 \(k\) 个、任意两个索引相差至少 7，则按最小索引贪心选取，每次覆盖它和随后 6 个索引。全部已占索引落入至多 \(k-1\) 组这样的覆盖。每个 \(i\) 对应 \(O_k((1+\ell)^{k-1})\) 种可能。覆盖内的素数倒数和 \(O_k(1)\)，因为每个中心区间的首尾对数比有界。

若所有 \(i\) 都失败，固定各自的覆盖。对 \(p\in\mathcal P\)，凡其指定索引在第 \(i\) 个覆盖外，必须排除 \(q\equiv h_i\bmod p\)。这些余类因 \(h_i-h_{i'}=(i-i')W\) 且 \(p>w>r\) 互异。记其个数为 \(\nu(p)\)。对整数 \(q\in I\) 用上侧包含排除截断，阶数为充分大的偶数 \(\asymp_{A,k,r}\ell\)。所用模数及余类总数至多
\(\exp(O_{A,k,r}(L^\beta \ell))=N^{o(1)}\)，阶乘尾由 \(\sum_p\nu(p)/p=O_r(\ell)\) 控制，可小至 \(O(L^{-A-4})\)。而
\[
 \prod_{p\in\mathcal P}\left(1-\frac{\nu(p)}p\right)
 \le\exp\left(-r\sum_{p\in\mathcal P}\frac1p+O_{k,r}(1)\right)
 \ll_{k,r} L^{-r(\beta-\alpha)} .
\]
对全部覆盖求并后例外仍至多 \(O_{A,k,r}(NL^{-A-2})\)。这一估计已按所有整数计费。其余 \(q\) 中只要满足第 2 节的公因子条件，就存在一个 \(i\) 与 \(k\) 个可选标记。\((4/3)^7>7\) 确保完整带之间的间距。先选 \(r\)，第 4 节再按精度选有限的 \(k\)，不影响这里的幂节省。

## 4　每一组的移动窗口及坏列数

固定 \(i\) 与一组合法带，取 \(T=T_i\) 作为 [Vaughan 稿](C-complete-kc-vaughan.zh.md) 的偶数。可选稍宽的固定 \(0<\alpha'<\alpha<\beta<\beta'<1/2\) 保证带在该稿的范围中。对 \(z\) 与 \(T\) 互素定义
\[
 \begin{aligned}
 P(x)&=1_{\mathbb P}(x)\log x,\\
 R(z)&=\sup_{J\subset[T/4,3T/4]}
  \left|\sum_{a'\in\mathcal A,\ T-a'z\in J}
                     (P(T-a'z)-\mathfrak S_{Tz})\right|.
 \end{aligned}
\]
对每个固定 \(F>0\)，可选同一个足够大的固定 \(k\)，使所有组均有
\[
                     \sum_z R(z)\ll_F N L^{-F}.                  \tag{3}
\]
为避免把一致于窗口的结论直接移进求和号，取步长至多 \(N L^{-M}\) 的等分网，\(M>F+4\)。先对全部 \(O(L^{2M})\) 个网格区间使用该稿 (1)，取其中节省指数 \(F+2M+2\)。对任意 \(J\)，两端遗漏的格子按每个 \(z\) 至多 \(O(N L^{-M}/z+1)\) 个整数 \(a'\)，每项绝对值 \(O(L)\)。只需对 \(z\le N e^{-L^\alpha}\) 求和。总损失 \(O(NL^{2-M}+NL e^{-L^\alpha})\)，证明 (3)。

取 \(G>D+E+3,\ F>G+A+3\)。把 \(R(z)>(N/z)L^{-G}\) 的列删去。对每个 \(z\) 至多 \(O(N/z)\) 个 \(q=h_i+az\)，由 (3) 这些坏列总共涉及 \(O(NL^{G-F})\) 个 \(q\)。即使对所有 \(r\) 个平移及 \(O_k((1+\ell)^k)\) 个带组取并集，例外仍在总预算内。于是每个未删 \(q\) 的**每个**合规中心分解都可以使用。

固定一个这样的分解。对 \(B\subset[0.9a,1.1a]\)，\(T-a'z=N-q+(a-a')z\) 在 \([T/4,3T/4]\) 内，因为 \(q\in I,\ h_i=o(N)\) 且 \(|a-a'|z\le q/10\)。窗口指标可由 \(T-a'z\) 的单个区间表示。故误差至多 \((N/z)L^{-G}\ll a L^{-G}\)。

再看 \(K(B)\)。令 \(b\) 遍历前 \(k-1\) 个完整带的任意乘积，空积取 1。最后一带的候选区间 \(B/b\) 完全落在其带内。事实上选定的末因子距两端在对数尺度上至少为 \(\lambda_k/4\)，而换前 \(k-1\) 个因子造成的总变化至多
\(\sum_{j<k}\lambda_j\le\lambda_k/6\)，再换 \(a\) 为 \(a'\in B\) 只多变 \(O(1)\)。因 \(|B|\ge a L^{-D}\) 且 \(a/b\gg e^{\lambda_k}\)，由项目 GRH 的素数定理或任意对数幂误差的素数定理，在 \(B/b\) 内的素数个数一致为 \(\asymp |B|/(b\lambda_k)\)，删去整除 \(T\) 的至多 \(O(L)\) 枚亦然。完整带不重叠，\(\sum_b1/b\asymp_k1\)，故 \(K(B)\asymp_k|B|/\lambda_k\)。这一步只需对末因子取短区间，避免对每个因子各损一个 \(L^{-D}\)。上面误差除以 \(K(B)\) 后为 \(O_k(L^{-E})\)。证明 (1)，并因 \(a\le e^{2\sum_j\lambda_j}\le e^{3L^\beta}\) 得到 (2)。

## 5　离指定点还缺什么

在第 1 节取 \(A>4,\ E>1\)，令 \(\mathcal Q\) 为余下的真素数 \(q\)。固定任一合规选择，定义
\[
  B_q=(a,a(1+L^{-D})],\qquad
  \overline P_q=K(B_q)^{-1}\!
       \sum_{a'\in\mathcal A\cap B_q}P(T_i-a'z).
\]
于是得到只含真素数的配对计数
\[
       \sum_{q\in\mathcal Q}(\log q)\overline P_q
                      =(1+o(1))H\mathfrak S_N.                    \tag{4}
\]
由 (1) 逐 \(q\) 使用均值，再用素数定理即可。还可以先乘任意依赖 \(q\) 的绝对值不超过 1 的权，主项相应换成 \(\mathfrak S_N\sum_{q\in\mathcal Q}c(q)\log q\)，误差为 \(o(H\mathfrak S_N)\)。

真正指定点的对数权计数满足
\[
 \sum_{q\in I\cap\mathbb P}(\log q)P(N-q)
 = H\mathfrak S_N(1+o(1))
       +\sum_{q\in\mathcal Q}(\log q)
          \big(P(T_i-az)-\overline P_q\big).                       \tag{5}
\]
因为例外贡献至多 \(O(NL^{2-A})\)。若没有任何表示，则括号中第一项在每个 \(q\) 上都是零，后者仍有 (1) 的全额主项。若直接要求 (5) 末项大于 \(-(1-\delta)H\mathfrak S_N\) 且 \(\delta>0\) 固定，这在渐近量级上等价于要求指定点已有固定比例的正下界。没有从 (1) 推出这种新输入。

具体的精度损失可逐列核算。即使 \(a\) 处原值为 \(\log(N-q)\)，只把这一项改为零，对同一分解试验中任何一个窗口均值的影响至多
\[
              \frac L{K(B)}\ll_k L^{1+\beta+D}e^{-L^\alpha}.
\]
它小于任何固定对数幂误差。这里只量化一个点对单列均值的影响，不断言同时删去大量位置仍通过所有平移的检验。公式 (4) 说明缺少可用标记的障碍可通过平移消除到任意固定对数幂精度，但同列内的逐点相关仍未解决。两侧计数所得位移即使最小也至少为 \(z\)，并非小于 1 的整数误差。
