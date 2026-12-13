RIGOROUS_PARTIAL_RESULT

# C　空带条件、相对误差与投影损失的独立复核

**PASS。** 按项目采用 Dirichlet GRH 和逐列 KC 输入，接受原稿 (1)–(5)、条件化后的大因子极限及 Liouville、Möbius 加权消去。未投影时的两条件概率总变差距离趋 1，换用不相交新带后投影距离趋 0。二者考察的信息不同。下文还定量核对了新投影无法辨认的素数质量尺度。没有得到 \(1+1\)。

| 冻结来源 | SHA-256 |
|---|---|
| [空带稿](C-complete-kc-empty.zh.md) | `7B0795D1AF37971A1DB9FCE70A8AF7915F8BE9DEA2E5197F63483B6A6DC08AAE` |
| 分工 | `5F63F38E618534DC61956904FBBCB706FBBE440EF356F8988B9001F702151265` |
| [投影稿](C-complete-kc-projection.zh.md) | `AA6E92C5B364817546DA0A53C91B7DF23FE462DFB02E5EBE7D42B73B3D2BB4EA` |
| [投影独审](C-complete-kc-projection-independent.zh.md) | `39405E27FA472714F09E185E19995658BA230626535D2CF124C4366DF3332746` |
| 粗数奇偶判据第 3–10 行 | `3009F212AD6BAE4E16A8F9914D79DED97D71ED935C35B64B09D253207F05F3DA` |

## 1　任意小素数集的密度

令 \(N\) 为充分大偶数，\(L=\log N,\ I=[N/4,3N/4]\cap\mathbb Z,\ H=\#I\)。记 \(P(m)=L1_{\mathbb P}(N-m)1_{(m,N)=1}\)，\(Q(m)=1_{(m,N)=1}\mathfrak S_{Nm}\)。固定 \(0<\gamma<1/2,\ z=e^{L^\gamma}\)，任选 \(\mathcal E\subseteq\{p\le z:p\ {\rm prime},\ p\nmid N\}\)。令 \(U\) 表示 \(I\) 中不被任何 \(p\in\mathcal E\) 整除的整数，\(P_0=\prod_{p\in\mathcal E}(1-1/(p-1))\)。

在 \(U\) 上用相邻奇偶阶 Bonferroni，取 \(s\sim C_D\log L\)。因为 \(\sum_{p\in\mathcal E}1/(p-1)\ll\log L\)，主项尾由 \(\sum_{j>s}(C\log L)^j/j!\) 控制，\(C_D\) 足够大即小于 \(L^{-D-2}\)。涉及的平方自由模数 \(r\) 与个数均不超过 \(z^{s+1}=N^{o(1)}\)。真素数用 \(\log(N-m)\) 时每模由全特征前缀估计给 \(H/\varphi(r)+O(\sqrt N L^2)\)。去除素数幂及 \(N-m\mid N\) 同样在误差内。模型每模为 \(H/\varphi(r)+O(N^{3/4+o(1)})\)，见投影独审 §2。两种误差求和均为 \(O_D(H L^{-D})\)，一致于 \(\mathcal E\)。在已筛出的非负真计数上换回 \(L\) 权仅改变相对 \(O(1/L)\)。

取满集时，把 \(P_0\) 除以 \(\prod_{p\le z}(1-1/p)\)。若 \(p\mid N\)，包括 2，商中给 \(p/(p-1)\)。若 \(p\nmid N\)，则给 \(p(p-2)/(p-1)^2\)。余下 \(p>z\) 的局部对数误差总和
\[
 \ll\sum_{p>z}p^{-2}+\sum_{p\mid N,\,p>z}1/p\ll L/z.
\]
由 Mertens 乘积，
\[
 \min_{\mathcal E}P_0=(e^{-\gamma_{\rm E}}+o(1))\mathfrak S_N L^{-\gamma}.
\]
所以 \(P_0\gg L^{-\gamma}\)，可把此前的绝对误差吸收到相对 \(O(1/L)\) 内。这证明 (1)、(2)，也说明满集时因子 2 已计入。

## 2　更换投影和双空层

在 \(U\) 内，\(P\) 的非零点数恰为 \(P(U)/L\)，同时 \(Q(m)\ll\log L\)。因此 \(\sum_U\min(P,Q)=o(HP_0)\)。由两总量均为 \((1+o(1))HP_0\)，绝对差和为 \((2+o(1))HP_0\)。分别归一后用 \(\frac12\sum|\cdot|\) 的总变差约定得到 1 的极限。这也适用于以删除集恰为 \(\mathcal E\) 的旧投影观测 \(U\) 时，因为全空的带计数使每个点只对应一个原像。若删除的因子范围比 \(\mathcal E\) 更大，则不能无条件把该原像性质用于整个 \(U\)。

固定 \(\gamma<\alpha'<\beta'<1/2\)，令 \(\mathcal B'\) 是新完整带的素数并集，\(\Delta=\beta'-\alpha'\)。新投影 \(\pi'\) 保留去掉 \(\mathcal B'\) 后的整数，故识别 \(U\)。对 \(0\le f\le1\)，在 \(U\cap\mathcal R'\) 取权 \(1_U f\) 调用投影稿 (1)。其余点的非空带能被至多 \(k-1\) 组连续三带覆盖。只有 \(O_k((\log L)^{k-1})\) 种覆盖，未覆盖带的素数并记为 \(\mathcal C\)。每种的 \(P_0(\mathcal C)\ll_k L^{-\Delta}\)，因去掉固定个完整带仅改有界倍数。对 \(\mathcal E\cup\mathcal C\) 用第 1 节，指数换成 \(\beta'\)。两组素数不交，因此主项精确分解为 \(HP_0P_0(\mathcal C)\)。合并得
\[
 P(U\setminus\mathcal R')+Q(U\setminus\mathcal R')
 \ll_k H P_0 L^{-\Delta}(\log L)^{k-1}.
\]
故 (4) 成立。取投影正偏差的指标，\(HL^{-6}=o(HP_0)\)，用第 1 节总量校准后令 \(\epsilon\downarrow0\)，即 (5)。重叠的新旧带不能直接乘两个避开概率，此处按原稿的严格分离参数计算。

还有一个下界。设 \(U'=U\cap\{m:p\nmid m\ \forall p\in\mathcal B'\}\)。在 \(U'\) 上新投影也保留了整个整数，且与其他点的投影不交。因此在这一子层取逐点偏差的符号，其余取零，可得
\[
 \sup_{|f|\le1}\left|\sum_{m\in U} f(\pi'(m))(P(m)-Q(m))\right|
 \ge (2+o(1))HP_0P_0(\mathcal B')\asymp HP_0 L^{-\Delta}.
\]
这个下界与 (5) 一致。它来自实际双空层，独立于 (4) 上界的松紧。

## 3　条件化的阶乘测度和符号

设 \(q_i>N^c\) 为互异素数，\(d=\prod_iq_i\le N^{1-\xi},\ (d,N)=1\)，\(c,\xi>0\) 固定。前述 Bonferroni 各模数 \(r\) 终与 \(d\) 互素，\(dr\le N^{1-\xi/2}\)。对模型逐项估计，全部幂次误差至多
\((N/d)^{3/4}N^{o(1)}=O_{\xi,D}(H L^{-D}/d)\)。
又 \(d/\varphi(d)=1+o_c(1)\)，阶乘尾可取任意精度。得到
\[
 \sum_{m\in U,\,d\mid m}Q(m)=HP_0/\varphi(d)+O_{\xi,D}(H L^{-D}/d).
\]
对有序不同素因子赋质量 \(t_i=\log q_i/L\) 并乘 \(\prod_i t_i\)。开单纯形的紧内域上各轴误差求和只需 \(\sum_{q\le N}(\log q)/(Lq)\ll1\)，除以 \(P_0\) 后仍可忽略。由投影独审 §4，阶乘质量递推及无放回抽样均只用正性、总质量趋 1 和每点 \(\sum_i t_i\le1\)，条件化后均保留。于是无边界逃逸，递减排列的含重数大因子向量有 \({\rm PD}(1)\) 极限。

在上式插入 \(\chi=\lambda\) 或 \(\mu\)，写 \(m=du\)。在投影独审 §3 的 \(\chi*g\) 卷积表中，把 \(\mathcal E\) 当作需排除的素因子。对 \(p\in\mathcal E\)，分别取 \(g(p^j)=1_{j=1}\) 或 1，正次幂上卷积值均为零。令 \(\sigma=L^{-\gamma}<1/4\)。对新增素数，\(\sum_{p\in\mathcal E} p^{-1+\sigma}\le e\sum_{p\le z}1/p\ll\log L\)。对 \(p\mid Nd\)，小于等于 \(L^2\) 时 \(p^\sigma\le2\)，其余至多 \(O(L)\) 个，贡献 \(\ll L^{-1+2\sigma}\)。其他素数的 Euler 因子为 \(1+O(p^{-2+\sigma})\)，总乘积有界。故
\[
 \sum_a |g(a)|a^{-1+\sigma}\ll L^{O(1)},\qquad
 \sum_{a>\sqrt{N/d}}|g(a)|/a\ll L^{O(1)}e^{-\xi L^{1-\gamma}/2}.
\]
小 \(a\) 用投影独审已从项目 GRH 推导的零相位消去，故有号和 \(\ll_{\xi,D} H L^{-D}/d\)。经 \(HP_0\) 归一化，带符号的阶乘测度在紧内域趋零，边界由正测度控制。新带内平方的 \(P,Q\) 总成本 \(\ll NL e^{-L^{\alpha'}}=o(HP_0)\)，故 (5) 可连同 \(\lambda,\mu\) 和固定前几坐标转回真素数侧。最后由总质量 1 的尾和控制亦可取完整 \(\ell^1\) 弱极限。取满集时，删掉 \(N-m\mid N\) 的极少数素数不影响条件极限。

## 4　能否消费到指定偶数

条件模型中 \(m\) 为素数的概率为 \((1+o(1))\mathfrak S_N/(LP_0)\)。满集时为 \((e^{\gamma_{\rm E}}+o(1))L^{\gamma-1}\)，其余 \(\mathcal E\) 不超过这一尺度。第 2 节实际双空层的相对绝对偏差与该概率之比至少 \(\gg L^{1-\gamma-\Delta}\)，而 \(\Delta<1/2-\gamma\)。因此仅靠投影总变差达不到该精度。

本地判据要求 \(N<z^3\)，并对 \(2\le p<N,\ 2\le N-p\)、每个补数素因子 \(r\ge z\) 的全体项给严格小于项数的符号和。若在这一门槛下能从中段子集找出奇数阶，全体的严格不等式自动成立。当前门槛 \(z=e^{L^\gamma}\) 满足 \(z^3/N\to0\)，无法排除三因子及更高奇数阶。核心缺口是粗度不足。

**有限复算。** 取 \(N=2,30,42,74,210,2310\)，用 \(3,5,7,11,13,17\) 的前缀做 36 次截断 Euler 因子比较。再取各前缀中不整除 \(N\) 的素数的空集、隔一取一及全集，\(d=19\cdot23,\ 1\le u\le64\)。以精确有理数检查 13,824 组带排除条件的 Liouville、Möbius 卷积，均相符。未运行 Lean、写入平台或判断优先性。
