# C　空带条件化，稀薄层的相对精度与单点边界

沿用 [投影稿](C-complete-kc-projection.zh.md) 的 \(N,L,I,H,P_N,Q_N\)。这里 \(P_N\) 每个真素数行的质量为 \(L\)，\(Q_N\) 在 \((m,N)=1\) 处的质量为 \(\mathfrak S_{Nm}\)。仍采用项目 Dirichlet GRH 及该稿的 KC 输入。以下给出两个不同结论。原投影在空带层的绝对误差接近最大可能值。更换投影可把这一层保留为条件，获得相对于它自身质量的分布结果。

## 1　条件层和精度

固定 \(0<\gamma<1/2\)，令 \(\mathcal E\) 为任意子集
\[
 \mathcal E\subset\{p\le e^{L^\gamma}:p\text{ 素数},\ p\nmid N\},
 \qquad U=\{m\in I:\forall p\in\mathcal E,\ p\nmid m\},
 \quad P_0=\prod_{p\in\mathcal E}(1-1/(p-1)).
\]
可选择原来所有带的并、若干带的并，或所有准许的素数。由于 \(N\) 为偶数，2 不在 \(\mathcal E\)。对每个固定 \(D>0\)，一致有
\[
 \begin{aligned}
 \sum_{m\in U,\ (m,N)=1}1_{\mathbb P}(N-m)\log(N-m)
        &=H P_0+O_D(H L^{-D}),\\
 Q_N(U)&=H P_0+O_D(H L^{-D}),\\
 P_N(U)&=(1+O(1/L))H P_0.                                      \tag{1}
 \end{aligned}
\]
由投影稿 (3) 的同一 Bonferroni 证明，阶数为 \(O_D(\log L)\)，模数及其个数都为 \(N^{o(1)}\)。允许的集合不需为整带，只用素数上界和倒数和。最小 \(P_0\) 由取满集合达到，这时
\[
             P_0\sim e^{-\gamma_{\rm E}}\mathfrak S_N L^{-\gamma},
                                                                    \tag{2}
\]
其中 \(\gamma_{\rm E}\) 是 Euler 常数。将积除以 \(\prod_{p\le e^{L^\gamma}}(1-1/p)\) 后得到截断的 \(\mathfrak S_N\)，丢失的 \(p\mid N,\ p> e^{L^\gamma}\) 因子对数和 \(O(Le^{-L^\gamma})\)，故一致。特别 \(P_0\gg L^{-\gamma}\)。

在原来删除的素数恰为 \(\mathcal E\) 时，投影于 \(U\) 上保留 \(m\) 本身。注意
\[
 \sum_{m\in U}\min(dP_N(m),dQ_N(m))
       \ll\frac{\log L}{L}P_N(U)=o(H P_0).
\]
因为真素数处 \(dP_N=L\)，而 \(\sup_{m\in I}\mathfrak S_{Nm}\ll\log L\)。所以在此层，
\[
 \boxed{\displaystyle
 \sum_{m\in U}|dP_N(m)-dQ_N(m)|=(2+o(1))H P_0 .}                \tag{3}
\]
这是未除以 2 的绝对质量和。若以通常概率总变差距离计，两条件概率的距离趋于 1。因原投影保留空带标志，任何只依靠原投影绝对误差的精化均受此下界限制。单侧的稠密标记估计也未对空带的个别点作肯定断言。

## 2　更换带后的正向结论

再固定 \(\gamma<\alpha'<\beta'<1/2\)，仅在 \([L^{\alpha'},L^{\beta'}]\) 的对数范围创建投影稿的完整带、投影 \(\pi'\) 和有足够分离带的集合 \(\mathcal R'\)。原条件 \(U\) 由 \(\pi'\) 完全识别。对每个固定 \(\epsilon>0\) 和 \(0\le f\le1\)，有
\[
 \sum_{m\in U} f(\pi'(m))\,dP_N(m)
 \le(1+\epsilon)\sum_{m\in U} f(\pi'(m))\,dQ_N(m)
  +O_\epsilon(HL^{-6})
  +O_k\left(H P_0 L^{-(\beta'-\alpha')}(\log L)^{k-1}\right).     \tag{4}
\]
证明时在 \(U\cap\mathcal R'\) 直接应用投影稿 (1)。对其余位置，贪心覆盖只需保留至多 \(3(k-1)\) 个新带。未保留的新带与 \(\mathcal E\) 不交，故两种零占用的主概率相乘。对其并集用 (1)，将 \(\gamma\) 临时换成 \(\beta'\)。固定选带总数 \(O_k((\log L)^{k-1})\)，给出 (4) 的最后一项。

在 (4) 取投影后正偏差的指示，再用 (1) 校准并令 \(\epsilon\downarrow0\)，得到
\[
 \boxed{\displaystyle
 \sup_{|f|\le1}
 \left|\sum_{m\in U} f(\pi'(m))(dP_N(m)-dQ_N(m))\right|
                 =o(H P_0).}                                   \tag{5}
\]
因此 (3) 与 (5) 可在同一层成立。后一式牺牲的是新带内素因子的具体值。两组带若重叠，在 \(U\) 内重叠部分没有可用素因子，须只对剩余带计算分解数及零占用概率。任何有限次更换后，全部已用带同时为空的部分仍然存在。

## 3　条件下的符号与大素因子

在 \(P_N\) 限制到 \(U\) 并归一后，投影稿 (6) 的大因子 \({\rm PD}(1)\) 极限、Liouville 加权趋零与 Möbius 加权趋零全部成立。此处给出更换条件后的两个检验。

第一，对不同素数 \(q_i>N^c\)，固定 \(c,\xi>0\)，若 \(d=\prod_iq_i\le N^{1-\xi}\) 且 \((d,N)=1\)，则
\[
     \sum_{m\in U,\ d\mid m}dQ_N(m)
         =\frac{H P_0}{\varphi(d)}+O_{\xi,D}(H L^{-D}/d).
\]
用投影稿 (4) 对 \(d\) 乘上 Bonferroni 诸模数，后者与 \(d\) 互素，乘积仍不超过 \(N^{1-\xi/2}\)。该式底层的 \(O((N/d)^{3/4}N^{o(1)})\) 绝对误差可以逐项累加，阶乘尾任意小。于是以 \(H P_0\) 归一的阶乘测度仍在每个开单纯形内趋于 Lebesgue 测度，质量归纳、抽样排序和边界处理完全不变。

第二，对 \(\chi=\lambda\) 或 \(\mu\)，将投影稿 (7) 的卷积中 \(p\in\mathcal E\) 的局部系数改成排除整除 \(p\)。即对 \(\lambda\)，令 \(g(p)=1,\ g(p^j)=0\ (j\ge2)\)，对 \(\mu\)，令 \(g(p^j)=1\ (j\ge1)\)。仍有 \(\sum |g(a)|/a\ll L^{O(1)}\)。原来平方根次幂的尾界改取 \(\sigma=L^{-\gamma}\)，此时有
\[
             \sum_{a\ge1}\frac{|g(a)|}{a^{1-\sigma}}
                         \ll L^{O(1)} .
\]
对新增素数由 \(p^\sigma\le e\) 和 Mertens 得到。对 \(p\mid Nd\) 可在 \(L^2\) 处分开，前面 \(p^\sigma\le2\)，后面按 \(O(L)\) 个素因子及 \(p^{-1+\sigma}\le L^{-2+2\sigma}\) 控制。其余 Euler 因子绝对收敛。故 \(a>\sqrt{N/d}\) 的相对尾至多 \(L^{O(1)}\exp(-\xi L^{1-\gamma}/2)\)。余下用原稿的 Möbius 和 Liouville 消去，得到任意固定对数幂节省。因 \(P_0\gg L^{-\gamma}\)，除以 \(P_0\) 后仍足够。带符号测度继续由正测度支配，最后用 (5) 转回真实的 \(P_N\)。

特别是取满 (2) 中的小素数后，在 \(x=N-m\in I\) 为真素数、\(P^-(m)>e^{L^\gamma}\) 的条件下，有 \(\Pr(\Omega(m)\text{ 为奇数})\to1/2\)，并且再指定最大因子固定幂阈值时仍有对应的极限分配。\(m\) 与 \(N\) 不互素只可能 \(x\mid N\)，其数可忽略。

## 4　为何仍不能逐点

所有 \(m\in I\) 中的素数都落在 \(U\) 内。代入 \(Q_N\)，这一原子类型的条件概率为
\[
              (1+o(1))\frac{\mathfrak S_N}{L P_0}.
\]
在 (2) 的条件下为 \((e^{\gamma_{\rm E}}+o(1))L^{\gamma-1}\)。要求合数总质量严格小于真实的条件总量，与要求出现素数表示等价。若通过模型相减来做，须在该相对尺度内留出正裕量。式 (4) 未覆盖的空带误差相对量级 \(L^{-(\beta'-\alpha')}(\log L)^{k-1}\) 仍远大于此尺度。更直接地，全部新带也为空的那一层上，(3) 对并集照样成立。

公开的粗数奇偶判据 要求 \(N<z^3\)，使合格补数只能是素数或二因子。这里的 \(z=e^{L^\gamma}\) 不满足此条件，仍允许三枚乃至更多素因子。故第 3 节的严格符号消去不能直接送入该判据。
