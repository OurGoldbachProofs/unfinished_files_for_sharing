# C　中等素因子标记的独审与不重叠剩余式

核对 [C-complete-pan-mark.zh.md](C-complete-pan-mark.zh.md) 冻结稿，SHA-256 `F6956DA5E203B0305E237B3C643674C00404387541203C92C44F621ADB3F928E`。沿用[潘式分解](C-pan-review.zh.md)、[中央盒](C-pan-bc-review.zh.md)、[短素数](C-pan-short-review.zh.md)、[短整数](C-pan-long-review.zh.md)与[次幂尺度](C-pan-subpower-review.zh.md)的复核结果。

**结论。** 对任意单个区间 \(J\subset[1,N]\) 及 \(K\) 的任意模数子区间，冻结稿式 (1) 成立，误差常数不依赖端点。第 4 节给出不重复扣除的剩余和 \(\mathcal R_N\)。在 \(\eta=2^{-44}\) 时，若能证明
\[
 \liminf_{\substack{N\to\infty\\2\mid N}}\frac{\mathcal R_N}{U}\ge-.007 ,
\]
则所有充分大偶数满足 \(G_N>.0001303922\)。该有符号下界尚未证明。

## 1　非单位模数与短素数色散

写 \(Z=\exp(L^\epsilon),\ \mathcal P=[Z,N^\rho]\cap\mathbb P\)，其中 \(0<\epsilon<1,\ \theta>1/2,\ 0<\rho<17/33-\theta\)。先取单列短素数乘积权 \(\sum_{p\mid y,\ p\in\mathcal P'}c_{y/p}\)，\(\mathcal P'\) 为子区间，\(|c_m|\ll\tau(m)^j\)。某个标记 \(p\mid N\) 的点数 \(\ll NL/Z\)，按固定阶除数矩和 Cauchy 可先删。分层 \(a=(d,N)\) 后，若 \(a\ge N^{\eta/20}\)，按 \(a\mid x\) 和每点除数界，总代价 \(N^{1-\eta/20+o(1)}\)。

其余置 \(d=ak,\ X=N/a,\ y=pam'\)。因为 \(p\nmid N\)，条件 \(a\mid y\) 恰好要求 \(a\mid y/p\)。对 \(m'p\equiv X\bmod k,\ (k,X)=1\) 换入均值 \(1_{(m'p,k)=1}/\varphi(k)\) 后，固定 \(y\) 的系数为
\[
 \sum_{\substack{a\mid(N,y)\\a<N^{\eta/20}}}
 \sum_{\substack{k\in J_K/a\\(k,X)=(k,y/a)=1}}
 \frac{\lambda(ak)}{\varphi(k)} ,
 \qquad J_K\subset (Q,N^\theta].
\]
若 \(b\mid ak,\ \psi(b)\ne0\)，则 \(b\) 的每个素因子至少 \(N^{\eta/10}>a\)，所以 \(b\mid k\) 且与 \(a\) 互素。若 \((a,k)>1\)，\(\mu(ak/b)=0\)。否则 \(\mu(ak/b)=\mu(a)\mu(k/b)\)。于是
\[
 \lambda(ak)=\mu(a)1_{(a,k)=1}\lambda(k),
 \qquad (k,a)=(k,X)=(k,y/a)=1\iff(k,Ny)=1 .
\]
不需要假设 \(a\) 与 \(X\) 互素。

对任意正偶数 \(R\le N^2\)，单模数主项在 \(N^{.45}\le T\le N\) 一致为
\[
 \sum_{\substack{k\le T\\(k,R)=1}}\lambda(k)/\varphi(k)
 =s_\eta\mathfrak S_R/L+O_{A,\eta}(L^{-A}).
\]
确实，原 \(W\) 主项只依赖 \(N,\eta\)。剔除 \(b\) 中整除 \(R\) 的大因子只付 \(N^{-\eta/10+o(1)}\)。原单变量 Euler 系数取绝对值和 \(1/\log L\) 阶矩，\(p\mid R\) 中 \(p\le L\) 的局部乘积相对增量由 \(\sum_{p\le L}\log p/(p\log L)\) 控制，\(p>L\) 至多 \(2L/\log L\) 枚，每个非平凡部分 \(O(1/L)\)。故尾 \(k>N^{1/5}\) 的成本为 \(O(\mathfrak S_R e^{-L/(5\log L)})\)，前段的 \(W\) 参数至少 \(N^{.25}\)。取 \(R=Ny\)，因 \(Q/a>N^{.45}\)，同一 \(y,a\) 下两个端点的主项完全相同。端点开闭至多另付 \(N^{-.45+o(1)}\)。获得 \(O_A(\tau(y)L^{-A})\) 后再乘短素数权并求和。

指标替换的新增误差也可以支付。对固定 \(a\)，取 \(m'\asymp M,\ p\asymp V,\ k\asymp D\)，\(MV\asymp X,\ V\ge Z/2\)，\(VD\ll X^{17/33}N^{-\delta}\)，某固定 \(\delta>0\)。两列除以 \(\tau(a)^{j+1}\) 的相应因子后，长端二次矩为 \(ML^{O_j(1)}\)，模数权至多 \(\tau(k)\)。沿用[短素数独审](C-pan-short-review.zh.md)的平方和尺度 \(MV^2\) 及[次幂尺度独审](C-pan-subpower-review.zh.md)的窄光滑窗，整个扩大过程中 \(0<m'p<X\)。

- 小 \(g=(k_1,k_2)\le L^{B_2}\) 时，\(\log V\gg L^\epsilon\) 保证 Siegel–Walfisz 可支付任意固定 \(L\) 幂。删去 \(p\mid Nk_1k_2\) 只付 \(O(L)\) 枚，两端截短按整段的绝对误差估计。
- 大 \(g\) 的中心化零频由稿中第 2 节第 2 项的和控制。用 \(\sum_{g\le 2D}\tau(g)^2/g\ll L^{O(1)}\) 和 \(\varphi(g)\gg\sqrt g\)，相对成本至多 \(L^{O(1)}(L^{-B_2/2}+V^{-1})\)。互素反演舍入由 \(D/M\ll N^{-.4}\) 支付。
- 记 \(q_{m'p}=\tau(X-m'p)\)。对角用 \(\sum_{m',p}q_{m'p}^4\ll X L^{O(1)}\)。大 \(g>L^{B_3}\) 非对角真计数只占 \(O(MV^2/L^{B_3})\) 个三元组，带权选择数的二次矩至多 \(O(V\sum_{m',p}q_{m'p}^8)\ll MV^2L^{O(1)}\)。故 Cauchy 后相对成本为 \(L^{-B_3/2+O(1)}\)。对应原始零频由同样的模数对计费。
- 小 \(g\) 非对角的三线性输入有 \(V\gg g\) 与 \(VD\) 的固定幂余量。附加除数重数只损失次幂量。网格薄带用乘积的除数矩，取网格精度后再提高每盒的对数节省。

最后用 \(\sum_{a\mid N}\tau(a)^{j+1}/a\ll L^{O_j(1)}\) 恢复所有 \(a\)。整个步骤未把与 \(N\) 不互素的模数直接丢掉。

## 2　任意 \(J\)、标记重数与两列分离

先排除某一标记 \(p\) 满足 \(p^2\mid y\) 的点，个数 \(\ll N/Z\)。对余下 \(y\) 中每个标记 \(p\) 写 \(y=pm\)，则 \((p,m)=1\)，且
\[
 1_{\omega_\mathcal P(y)>0}
 =\sum_{p\mid y,\ p\in\mathcal P}\frac1{1+\omega_\mathcal P(m)} .
\]
此处右侧的 \(m=y/p\) 随求和项而定。对每个 \(r\mid m\)，按卷积中除数是否含 \(p\) 得
\[
 F_J(pm)=\sum_{r\mid m}
 \left[(1_{r\in J}-1_{pr\in J})\lambda(r)
 +1_{pr\in J}\sum_{b\mid r}\mu(r/b)\psi(pb)\right].
\]
第一项同时覆盖了标记落在 \(y/e\) 及 \(e\) 两种情况。第二项仅需考虑 \(b\) 为素数或平方自由半素数。固定 \(p\) 网格代表值后，将它作为独立的对数坐标，不将实数代表值代入离散素数判定。除以 \(1+\omega_\mathcal P(m)\) 后，全部长端系数只依赖 \(m\)，绝对值至多 \(O(\tau(m)^2)\)。与另一侧 \(\lambda(d)\) 无任何额外耦合。

对每个 \(m,r,b\)，条件 \(pr\in J\) 最多两个端点，\(pb\) 的高度与粗度限制也只有固定个端点。排序改变时 \(C\) 连续。故每个 \(m\) 至多 \(O(\tau(m)^2)\) 个跳变格，开闭端点均计入相邻格。固定 \(p\asymp V\) 时，每格的整数个数 \(\ll VL^{-J_1}+1\ll VL^{-J_1}\)，因为 \(V\ge Z/2\)。坏对总数
\[
 \ll \sum_{V\ \mathrm{dyadic}} VL^{-J_1}
         \sum_{m\asymp N/V}\tau(m)^2
 \ll NL^{-J_1+O(1)}.
\]
可由坏对覆盖的 \(y\) 只会更少。每个 \(y\) 的标记重数至多 \(\tau(y)\)，所以其总误差即使乘 \(|K(N-y)|\) 也只用 \(\tau(y)^3\tau(N-y)^2\) 的固定阶矩。好格的连续权误差再有 \(L^{-J_1}\) 因子。第 1 节的单列估计应用于整格时先补齐先前排除的 \(y\)，其总成本也受同一矩控制。故任意区间的端点可随 \(N\) 取定，隐常数无需依赖端点；若端点按 \(x\) 或 \(y\) 逐点变化，则没有这一结论。

## 3　无标记集合能删到哪里

设 \(\mathcal E=\{y\in I:\omega_\mathcal P(y)=0\}\)。一个直接上界为 \(|\mathcal E|\ll_{\rho,\epsilon}NL^{-1+\epsilon}\)。可用 Selberg 平方权筛去 \(\mathcal P\)，平方根权的支撑取 \(r<N^{1/4}\)，局部密度 \(1/p\)，筛分母为 \(\sum_{r<N^{1/4}}1/\varphi(r)\)，仅计由 \(\mathcal P\) 中素数组成的平方自由数。未截乘积 \(\prod_{p\in\mathcal P}(1-1/p)^{-1}\asymp_\rho L^{1-\epsilon}\)。按该乘积质量归一，\(\log r\) 的期望为 \(\sum_{p\in\mathcal P}\log p/p\le2\rho L\)，故至少 \(1-8\rho>0\) 的质量保留在支撑内。平方权逐对 CRT 误差 \(O(N^{1/2})\)。这也核实了上界的方向。

此上界不能直接支付有权的 \(o(U)\)。例如固定 \(J=[N/4,3N/4]\)，取 \(y\in I\) 为对数最小坐标在 \([.4,.45]\) 内的平方自由半素数。由乘积素数定理有 \(\gg N/L\) 枚，均没有标记且 \(F_J(y)=\lambda(y)=\psi(y)\gg1\)。这只说明单边的集合规模，未推出这些点的 \(K(N-y)\) 的符号或大小。

未标记部分还有两条可用的限制。若 \(e\mid y,\lambda(e)\ne0\)，必有 \(b\mid e,\psi(b)\ne0\)。其至少两枚不同素因子都 \(\ge N^{\eta/10}>Z\)，故均 \(>N^\rho\)。因此原短素数稿中同一 \(\rho\) 的 \(\lambda_s(e)\) 自动为零。与此同时，写 \(t\) 为 \(y\) 中所有小于 \(Z\) 的素因子的完整乘积，\(Y=\exp(L^\epsilon(\log L)^2)\)。由 Rankin 界，\(\sigma=1/\log Z\) 时
\[
 \#\{y\le N:t>Y\}\le
 NY^{-\sigma}\prod_{p<Z}(1-p^{-1+\sigma})^{-1}
 \ll N e^{-(\log L)^2}L^{O(1)} .
\]
这里 \(p^\sigma\le e\)，乘积由素数倒数和估计。可在任意固定阶除数权下删去这部分。于是逐盒未标记端可限于小素因子总积 \(\le Y\)，且至少有两个大于 \(N^\rho\) 的不同素因子。这个限制没有估算其有符号配对。

## 4　不重叠的剩余和

在 \((Q,3N/4]\) 作二进分段，并沿 \(N^\theta\) 再切开，记段为 \(J_i\)，对应 \(F_i=F_{J_i}\)。把指标分为 \(\mathcal K\)（不超过 \(N^\theta\)）和 \(\mathcal H\)（超过 \(N^\theta\)）。定义对称的有序盒集合 \(\mathcal D\)，依下述次序加入。

1. 先加入满足[中央盒](C-complete-pan-bc.zh.md)两条指数不等式且有固定正余量的盒。余量取足够小使 \(\mathcal K\times\mathcal K\) 全部加入，因 \(\theta<17/33\)。
2. 再从剩下的盒加入任一方向满足[短整数](C-complete-pan-long.zh.md)或[次幂条件](C-complete-pan-subpower.zh.md)的整盒。两边用完整 \(\lambda\)。固定指数余量，先选足以累计 \(O(L^2)\) 盒的对数节省，再选相应乘子下限。一个盒只有一个位置，两种判据均适用也只加入一次。

记 \([f,g]=\sum_{x+y=N,\ x,y\in I}f(x)g(y)\)。在剩余的 \(\mathcal K\times\mathcal H\) 盒上才用标记定理，令
\[
 \boxed{\displaystyle
 \mathcal R_N=
 \sum_{\substack{i,j\in\mathcal H\\(i,j)\notin\mathcal D}}[F_i,F_j]
 +2\sum_{\substack{i\in\mathcal K,\ j\in\mathcal H\\(i,j)\notin\mathcal D}}
 [F_i,1_\mathcal E F_j].}
\]
第一项已经是有序双和，第二项的 2 来自交换 \(x,y\)。没有对第一项作端点标记删除。由[潘式首式](C-complete-pan.zh.md)和整盒误差可加性，
\[
 D_N=s_\eta^2+\mathcal R_N/U+o(1).
\]
由于第 3 节的 \(\lambda_s(e)=0\)，此时不能再把旧短素数稿的同一混合项从剩余中扣一次。

还有一种便于核对的等价写法。第二项可替换为
\[
 2[K,\ \psi\,1_{\{P^-(y)>N^\rho\}}]+o(U),
 \qquad K=\sum_{i\in\mathcal K} F_i.
\]
先在混合边恢复已删整盒，因整盒及其标记部分均为 \(o(U)\)。这等于回到全混合边 \(2[K,\psi-A_{N^\theta}^{\lambda}]\) 的精度。由[短素数独审第 4 节](C-pan-short-review.zh.md)的同一 CRT 论证，将右侧系数改为完整 \(\lambda\)，有 \([K,A_{N^\theta}^{\lambda}]=o(U)\)。零频按完整前缀在左侧作差，右侧低于 \(N^{.47}\) 的非零频用逐对取整，其他盒用中央盒估计。最后在 \(J=[1,N]\) 上应用标记定理，因 \(\psi\) 支撑的每枚素因子至少 \(N^{\eta/10}>Z\)，无标记条件即为 \(P^-(y)>N^\rho\)。这两种表达描述同一个剩余，不能相加。

## 5　回到素数对的数值门槛

取 \(\eta=2^{-44}\)。[有号行稿](C-sign-row.zh.md)与[独审](C-sign-row-review.zh.md)给出任一共同极限上
\[
 G\ge D_{23}-s^2+(4-s)^2-.33728-.416576,
 \qquad s=2+4\log2-\pi^2/6 .
\]
此处 \(D_{23,N}\) 额外要求两整数与 \(N\) 互素。若 \(C_\eta(x)>0\) 且 \((x,N)>1\)，则某 \(p\mid N\) 满足 \(p\ge(N/4)^\eta\) 且 \(p\mid x\)。这种大素因子至多 \(O_\eta(1)\) 枚，每枚对应 \(O_\eta(N^{1-\eta})\) 个 \(x\)。另一侧同理。两权不超过 1，\(\mathfrak S_N\gg1\)，故 \(D_N-D_{23,N}=O_\eta(N^{1-\eta}/U)=o(1)\)。\(\psi\) 在中央区间多出的 \(\log y/L\) 已在潘式化归时以 \(O_\eta(U)\) 的粗配对界处理。固定截点边界为模型零质量，且由单侧边际控制，无须另扣反方向的尾部费用。

令 \(s_1=3.12765466>s\)。由 \(0\le s-s_\eta\le(4+8\log2)\eta<10\eta\)，有 \(s^2-s_\eta^2<2s_1\cdot10\cdot2^{-44}\)。若 \(\liminf\mathcal R_N/U\ge-.007\)，任何共同极限均满足
\[
\begin{aligned}
 G&\ge (4-s_1)^2-.33728-.416576
       -2s_1\cdot10\cdot2^{-44}-.007\\
 &=\frac{11200606081191943029727}{85899345920000000000000000}
 >.0001303922 .
\end{aligned}
\]
本机用有理数复算，最后差额为 \(1388122119029727/85899345920000000000000000>0\)。若有无穷多偶数违反严格结论，抽取这一序列的共同极限即矛盾。这里只给出了一个充分的有符号下界。现有各区域的消去和无标记集合的大小都未证明该下界。
