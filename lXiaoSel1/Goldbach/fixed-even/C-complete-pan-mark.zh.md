# C　混合项能限制到另一侧没有中等素因子的集合

沿用 [双大除数稿](C-complete-pan.zh.md)、[短素数色散稿](C-complete-pan-short.zh.md) 与 [次幂稿](C-complete-pan-subpower.zh.md) 的定义。给定 \(0<\epsilon<1,\ \rho>0,\ \theta>1/2,\ \rho+\theta<17/33\)。置
\[
 Z=\exp(L^\epsilon),\qquad
 \mathcal P=\{p\text{ 素数}:Z\le p\le N^\rho\},
 \qquad \omega_{\mathcal P}(y)=\sum_{p\in\mathcal P}1_{p\mid y}.
\]
对任意区间 \(J\subset[1,N]\)，定义
\[
 K(x)=\sum_{\substack{d\mid x\\Q<d\le N^\theta}}\lambda(d),\qquad
 F_J(y)=\sum_{\substack{e\mid y\\e\in J}}\lambda(e).
\]
则任意 \(A>0\) 下有
\[
 \boxed{
 \sum_{\substack{x+y=N,\ x,y\in I\\ \omega_{\mathcal P}(y)>0}}
 K(x) F_J(y)\ll_{A,\eta,\epsilon,\rho,\theta} N/L^A .}\tag{1}
\]
可将 \(K\) 的模数段缩成任意子区间。标记的素因子允许落在长除数 \(e\) 中，也允许落在乘子 \(y/e\) 中，包括 \(e\asymp N\) 的情形。结论只针对混合项中有 \(K\) 的一侧。所用 \(\lambda=\mu*\psi\) 的两端主项一致性至关重要。

## 1　混合项对单枚素数乘积的均值为零

先以
\[
 F(y)=\sum_{p\mid y,\ p\in\mathcal P'}\alpha_{y/p},\qquad
 |\alpha_m|\le \tau(m)^j
\]
替代 (1) 中的 \(1_{\{\omega_{\mathcal P}>0\}}F_J\)，其中 \(\mathcal P'\) 是 \(\mathcal P\) 内任意区间，\(j\) 固定。证明同样的任意对数节省。\(p\mid N\) 的项可先删除，因为这类 \(y\) 至多 \(O(NL/Z)\) 枚，且 \(|K(x)|\le\tau(x)^2,\ |F(y)|\le\tau(y)^{j+1}\)，用 Cauchy 及固定阶除数矩即可。

取 \(a=(d,N)\)，\(d=a k,\ X=N/a\)。只留 \(a<N^{\eta/20}\)，大 \(a\) 由 \(a\mid x\) 的个数及 \(\tau(N)=N^{o(1)}\) 有幂节省。令 \(y=p m\) 且 \(p\nmid N\)，则 \(a\mid y\) 等价于 \(a\mid m\)，写 \(m=a m'\)。剩余进程为 \(m'p\equiv X\bmod k,\ (k,X)=1\)。由下节证明的色散估计，求和后可把它换为 \(1_{(m'p,k)=1}/\varphi(k)\)，总计误差 \(O_A(N/L^A)\)。

对每个 \(y\in I\)，换后求和的模数系数为
\[
 \sum_{\substack{a\mid(N,y)\\a<N^{\eta/20}}}
 \sum_{\substack{Q/a<k\le N^\theta/a\\(k,N/a)=(k,y/a)=1}}
 \frac{\lambda(ak)}{\varphi(k)}.
\]
每个非零 \(\psi(b)\) 的素因子均 \(\ge N^{\eta/10}\)，所以
\(\lambda(ak)=\mu(a)1_{(a,k)=1}\lambda(k)\)。确实这时 \(b\mid ak\) 蕴含 \(b\mid k\)，且 \(\mu(ak/b)\) 在 \((a,k)>1\) 时为零。故内外互素条件合为 \((k,Ny)=1\)。由双大除数稿第 2 节单模数和及下列一致加强，上式是 \(O_A(\tau(y)L^{-A})\)。再用调和分拆或除数矩对 \(y\) 求和，得到所需结论。

这里的一致加强指对任意偶数 \(R\le N^2\)，任意 \(N^{.45}\le T\le N\)，
\[
 \sum_{\substack{k\le T\\(k,R)=1}}\frac{\lambda(k)}{\varphi(k)}
 =\frac{s_\eta\mathfrak S_R}{L}+O_{A,\eta}(L^{-A}).
\]
重复双大除数稿 (4)，其单变量 Euler 系数 \(h_R\) 满足
\(\sum |h_R(k)| k^{1/\log L}\ll\mathfrak S_R\)：对 \(p\nmid R\) 绝对非平凡部分为 \(O(p^{-2+1/\log L})\)，对 \(p\mid R\) 用 \(\sum_{p\mid R}(p^{1/\log L}-1)/p\ll1\)，按 \(p\le L\) 与 \(p>L\) 拆开即可。故 \(k>N^{1/5}\) 的尾部小于任意对数幂，余下用中央方块稿第 2 节的 \(W\) 一致式。删去 \(\psi\) 中整除 \(R\) 的大因子仍然只付幂小成本。两端相减完全抵消主项，\(Q/a\) 在有效范围内。

## 2　短素数估计的量词

以下核对 [短素数稿第 2–4 节](C-complete-pan-short.zh.md) 适用于本处的移动参数，特别是 \(p\) 只要求 \(p\ge\exp(L^\epsilon)\) 与模数可能含公共因子。固定 \(a\) 后按二进段记 \(m'\sim M,\ p\sim V,\ k\sim D\)，则
\[
 MV\asymp X,\quad V\ge Z/2,\quad D\gg Q/a,\quad
 VD\ll N^{\theta+\rho}/a\ll X^{17/33}N^{-\delta}
\]
对某固定 \(\delta>0\) 成立。特别有 \(D/M\ll N^{-.4}\)。系数可先除以 \(\tau(a)^{j+1}\)，分别由 \(\tau(m')^j,\tau(k)\) 控制。证明任意对数幂节省后，再按
\(\sum_{a\mid N}\tau(a)^{j+1}/a\ll L^{O_j(1)}\) 累计。

先以公比 \(1+L^{-J_0}\) 切 \(m',p\) 盒，端点薄带及光滑扩张如次幂稿第 3 节，扩张后 \(0<m'p<X\)。薄带按每点的除数函数固定次幂及 Cauchy 处理，进程主项的模数权只付调和对数幂。对每盒，Cauchy 的长变量端只付 \(M L^{O_j(1)}\)。短素数稿平方估计有如下四点量词变化。

1. 零频内 \(g\le L^{B_2}\) 的小模数使用 Siegel–Walfisz。因 \(\log V\gg L^\epsilon\)，\(L^{B_2}\ll(\log V)^{(B_2+1)/\epsilon}\)，可得任意 \(L^{-A}\)。去掉整除 \(N k_1k_2\) 的素数至多 \(O(L)\) 枚。带权模数和用
\(\sum_{g\mid k,\ k\sim D}\tau(k)\ll D\,\tau(g)L/g\)。
2. 零频内 \(g>L^{B_2}\) 的上界除以 \(MV^2\) 后至多
\[
 \ll L^2\sum_{L^{B_2}<g\le2D}\tau(g)^2
 \left(\frac1{g^2}+\frac{1}{Vg}+\frac1{g\varphi(g)}\right).
\]
取 \(B_2\) 大即可。互素反演的取整误差仍由 \(D/M\) 的幂差吸收。
3. 真计数中相等素数的对角按 \(\tau(|m'p-X|)^4\) 求和，以次幂稿 (3) 的除数矩得到相对成本 \(L^{O(1)}/V\)。不同素数且 \(g>L^{B_3}\) 的可行三元组数 \(O(MV^2/L^{B_3})\)。带权模数选择至多 \(\tau(|m'p_1-X|)^2\tau(|m'p_2-X|)^2\)，故由 Cauchy 及同样的矩得到相对成本 \(L^{-B_3/2+O(1)}\)。相应原始零频按上项计费。
4. 小 \(g\) 非对角振荡原样用短素数稿的三线性估计。那里所需的额外条件只有 \(V\) 大于 \(g\) 和 \(VD\) 的固定幂余量。两者均成立，模数系数增加的除数幂由该幂余量支付。

先定网格精度，再把各盒节省取足，得到第 1 节所用的指标替换。没有假设短区间素数定理，素数子区间上的误差按整段上端的绝对误差处理。

## 3　抽取标记，恢复长模数段

除去 \(p^2\mid y\) 对某个 \(p\in\mathcal P\) 成立的点，计数 \(O(N/Z)\)，由固定阶除数矩可忽略。给每个 \(p\mid y,\ p\in\mathcal P\) 权 \(1/\omega_{\mathcal P}(y)\)，写 \(y=pm\)。此时 \((p,m)=1\)，故
\[
 \begin{aligned}
 F_J(pm)&=\sum_{\substack{r\mid m\\r\in J}}\lambda(r)
 +\sum_{\substack{r\mid m\\pr\in J}}\lambda(pr),\\
 \lambda(pr)&=-\lambda(r)+\sum_{b\mid r}\mu(r/b)\psi(pb),\qquad
 \omega_{\mathcal P}(pm)=1+\omega_{\mathcal P}(m).
 \end{aligned}
\]
第二式按卷积中除数是否含 \(p\) 拆分。需要检验的 \(b\) 至多为素数或平方自由半素数。

将 \(p\) 在 \(\mathcal P\) 上用公比 \(1+L^{-J_1}\) 的网格切开。每格固定一个实数代表值，在上述右侧以代表值替代 \(p\)。计算 \(\psi(pb)\) 时把代表值当作与 \(b\) 因子不同的一个带对数坐标的变量，仍保留总和尺度、阈值及 \(C\) 权。除以 \(1+\omega_{\mathcal P}(m)\) 后得到只依赖 \(m\) 的 \(\alpha_m\)，由固定次幂的 \(\tau(m)\) 控制（常数因子可整体提出）。对每格应用第 1 节并以任意额外对数幂支付格数。

对此替换的误差，逐个 \(m\) 考虑。对每个 \(r\mid m,b\mid r\)，\(pr\in J\)、\(N^{1/10}\le pb\le N\)、\(p\ge(pb)^\eta\) 与 \(b\) 各素因子至少 \((pb)^\eta\) 都只有常数个边界。因此每个 \(m\) 最多 \(O(\tau(m)^2)\) 个跳变格。固定二进 \(p\sim V\) 时，每格至多 \(O(V L^{-J_1})\) 个整数，因为 \(V\gg Z\)。对 \(m\asymp N/V\) 求和，再累积二进段，坏对总数至多 \(N L^{-J_1+O(1)}\)。其余格的 \(C\) 在归一化对数坐标上分段光滑且连续，权误差至多 \(O(\tau(m)^2 L^{-J_1})\)。两种误差都可用 Cauchy 和固定阶除数矩支付，因为同一个 \(y\) 的分解重数不超过 \(\tau(y)\)。恢复被排除的平方因子和整除 \(N\) 的标记时也作同一处理。先选 \(J_1\) 后取第 1 节节省，证明 (1)。

## 4　剩余与限制

一般区间 \(J\) 的混合和 \([K,F_J]\) 现在可限制到 \(\omega_\mathcal P(y)=0\)，只损失任意对数幂。此集合在 \(I\) 中的整数个数
\[
 \ll_{\rho,\epsilon}N L^{-1+\epsilon}.
\]
例如对全整数用线性上筛，筛素数只取 \(\mathcal P\)，水平 \(N^{1/2}\) 的余项有幂余量，Mertens 乘积为 \(O(\log Z/\log N)\)。这一整数密度仍大于两三因子主项的目标尺度，不能直接舍去。特别取 \(J=(N^\theta,N]\) 时，(1) 的合计还可和既有短素数结果对照。真正多得到的范围是对任意单独区间 \(J\) 都能作此删除，包括有界乘子的端点。若 \(e=y\) 本身是平衡半素数且两因子均 \(>N^\rho\)，则它仍留在未处理端，不能据此推出主项达到 \(99.94\%\)。
