# R96r-C · 真除数标记在短 Fourier 弧上的整矩阵均匀化

**结论的范围。** 锁定社区 [CGandGameEngineLearner/goldbach-proofs](https://github.com/CGandGameEngineLearner/goldbach-proofs/tree/b7915e0f7172b5a939700f953cc5a8b577d6841e/lean/Conjectures) 的既有整数碰撞、循环 DFT 和加性大筛源码，新增的是下面的纸证，**并非**仓库已有该命题。没有编译 Lean。弧上保留真同址主项；只对有算子范数控制的混合，不声称全一系数、任意随频率变的掩码、或真孪生下界。

## 1. 不需要给所选条目补边

令 \(0<\beta<1/2\) 固定，\(X<n\le2X\)，行按真素 \(X^\beta<p\le\sqrt{2X}\) 编号。
任取复数 \(a_p(n)\)，满足 \(|a_p(n)|\le1\)，且非零须 \(p\mid n\)。记
\[
 F(\alpha)=\sum_n a(n)e(-n\alpha),\quad
 \Delta=\sum_n a(n)a(n)^*=\int FF^*,\qquad e(t)=\exp(2\pi it).
\]
允许每个 p 复制固定常数次，系数可各不相同。一切结论也适用于两个系数族的交叉块，用两族堆叠即可。\(\Delta\) 的条目是真同一 n 上的乘积，特别是有重标时**不**自行对角化。取 Haar 概率测度于 \(\mathbb R/\mathbb Z\)，或均匀测度于 \(\frac1N\mathbb Z/\mathbb Z\)、整数 \(N\ge4X\)。

对任意固定
\[
 0\le\rho<\max\{\beta/2,\min(2\beta/3,1/7)\}
\]
存在 \(c>0\)，使所有弧 I（后者取连续的一段格点，可穿过零），\(\ell=|I|\ge X^{-\rho}\)，均有
\[
 \boxed{\quad\left\|\ell^{-1}\int_I FF^*-\Delta\right\|_{S_1}
             \ll X^{1-c}.\quad}                                         \tag{1}
\]
这里 \(S_1\) 是奇异值之和，故 (1) 可同时检验任意算子范数 \(\le1\) 的矩阵 A，A 可看过同一批记录与弧后选择，但在该弧上固定。隐常数只依赖上述固定参数。若某个指示掩码归一化前算子范数已大，不能免费做该检验；部分置换、对角截断则没有这一损失。误差小于 \(X/(\log X)^A\) 的任意固定对数档。

## 2. 短窗口内投影与第四迹

先证 Fejér 版本。取 \(\rho<\sigma\) 仍满足同一严格上限，\(r=\lfloor X^\sigma\rfloor\)，于是 \(r<p\)。写
\(K_r(t)=r^{-1}|\sum_{k=1}^r e(kt)|^2\)。
对任意中心 \(\alpha\)，令 \(u\in{\cal U}=[0,\lfloor3X\rfloor]\cap\mathbb Z\)，
\[
 v_u=\sum_{u<n\le u+r} a(n)e(-n\alpha),\qquad
 \int K_r(t-\alpha)F(t)F(t)^*\,dt=r^{-1}\sum_u v_u v_u^*.                 \tag{2}
\]
因为含一对 n,n' 的窗口数正是 \((r-|n-n'|)_+\)。离散版没有非零频率绕回，中心也可为任意实数。下文 \(\mathbb E\) 对 u 均匀。令 \(P_p(u)\) 指示 \((u,u+r]\) 内有 p 的倍数，它恰在模 p 的 r 个类上为一。每行至多见一项，每个 n 至多有 \(O_\beta(1)\) 个标记，故
\[
 |v_{u,p}|\le P_p,\quad\|v_u\|_2^2\ll r,\quad
 \mathbb E P_p\ll r/p,\quad
 \mathbb E P_pP_q\ll r^2/(pq)\quad(p\ne q),
\]
最后由 CRT 及 \(pq\le2X\)。对相同 p 的条目（含复制）(2) 恰等于 \(\Delta\) 的该条目。

分开复制块和 \(p\asymp M,\ q\asymp N_1\) 的二进块。为简写以下用 \(N_1=U\)，取 \(M<p\le2M,\ U<q\le2U\)，必要时转置共轭使 \(M\le U\)。测试矩阵去掉同 p 对角再限块后算子范数 \(\le2\)，除二后记为 A。要证
\[
 r^{-1}\mathbb E|v_{u,M}^* A v_{u,U}|\ll X^{-c_0}.                      \tag{3}
\]
(3) 的左侧 \(\ll r/\sqrt U\)，由每行绝对和 \(\ll\sqrt U\) 及上面的双类估计。因此 \(\sigma<\beta/2\) 已全过；否则 \(\sigma<\min(2\beta/3,1/7)\)，只须处理 \(U\le X^{2\sigma+\epsilon}\)，其中 \(7\sigma+2\epsilon<1\)。

取 \(T=U^{1/6}\)。将 \(|A_{pq}|>1/T\) 的条目分出：每行、每列绝对和 \(\le T\)（平方和 \(\le1\)），直接对 (3) 贡献 \(\ll rT/U\)，算子范数 \(\le T\)。余矩阵 B 满足
\[
 \|B\|_{\rm op}\le1+T,\quad |b_{pq}|\le1/T,\quad
 \max\{\max_p\sum_q|b_{pq}|^2,\max_q\sum_p|b_{pq}|^2\}\le1,\quad b_{pp}=0.
\]
记 \(P_M,P_U\) 为上述占位指示的对角投影。余项在 (3) 至多是常数倍的
\((\mathbb E\|P_M B P_U\|_{S_4}^4)^{1/4}\)：先对真向量用算子范数，再以第四迹上界，不要求向量与投影独立。待估第四次方为
\[
 \sum_{p,p'}\mathbb E P_p P_{p'}
       \left|\sum_{q\notin\{p,p'\}} b_{pq}\overline{b_{p'q}} P_q\right|^2.   \tag{4}
\]

把 \(P_q=r/q+(P_q-r/q)\) 分开，用两倍平方和。常数部分对 \(p\ne p'\) 为
\[
 \ll (r/M)^2\|B\,{\rm diag}(r/q)\,B^*\|_{HS}^2
 \ll r^4T^2/(MU^2)\ll r^4/M^{8/3};
\]
中间用 \(\|B\|_{HS}^2\ll M\)。对 \(p=p'\) 单列为 \(\ll r(r/U)^2\)。两项均有幂省。

余项固定 \(p,p'\)，令 \(d=[p,p']\)。把 \(P_pP_{p'}=1\) 写成模 d 的 \(r^2\) 或 r 个类（后者为同素），每类 \(u=u_0+dt\)。对 q 不等于两者，
\[
 P_q(u)-r/q=\sum_{1\le j<q}c_{j,q}e(ju/q),
 \qquad \sum_{1\le j<q}|c_{j,q}|^2=(r/q)(1-r/q).
\]
频率 \(jd/q\) 模一互异，间隔 \(\ge(4U^2)^{-1}\)，因 \(q\nmid d\) 且各 q 是不同的素数。用 §4 的对偶加性大筛，每类上 (4) 内部的中心化平方**求和**至多
\[
 \ll (X/d+U^2)\frac rU\sum_q|b_{pq}|^2|b_{p'q}|^2 .
\]
乘类数、除 \(\#{\cal U}\)，再用
\(\sum_{p,p',q}|b_{pq}|^2|b_{p'q}|^2\ll M,\ \sum_{p,q}|b_{pq}|^4\ll M/T^2\)，总上界为
\[
 \ll\frac{r^3}{MU}+\frac{r^3MU}{X}+\frac{r^2}{UT^2}+\frac{r^2MU}{XT^2}.    \tag{5}
\]
每项有幂省，特别是第二项用 \(7\sigma+2\epsilon<1\)，第三项用 \(2\sigma<4\beta/3\)。这证明 (3)。把 (2) 对中心积分恰还原 \(\Delta\)，所以不同 p 的中心项也满足同一幂省（不是宣称它恒零）。汇合 \(O(\log^2 X)\) 块，得到
\(\|K_r*(FF^*)-\Delta\|_{S_1}\ll X^{1-c_1}\) 一致成立。

## 3. 还原真弧与一次实际测试

先取 \(0\le A\le I_{\rm op}\)，令 \(g=F^*AF,\ m=\mathrm{tr}(A\Delta)\ll X\)，故 \(g\ge0,\ K_r*g=m+O(X^{1-c_1})\)。取 \(d_0=\sqrt{\ell/r}\)，离散时向上取整至格距的整倍。则 \(rd_0\gg X^{(\sigma-\rho)/2}\)，且 \(d_0/\ell\ll X^{-(\sigma-\rho)/2}\)。将 I 放宽两端各 \(d_0\)，用核在 \(\|t\|\ge d_0\) 外总量 \(O(1/(rd_0))\)，得
\[
 \int_I g\le\ell m+O(Xd_0+\ell X^{1-c_1}).
\]
同法任一 \(d_0\) 长的段上 \(\int g\ll Xd_0\)。反向将 I 各端收缩 \(d_0\)，积分 \(K_r*g\)。外侧的 g 按距收缩弧 \(kd_0\) 至 \((k+1)d_0\) 分段，\(k\ge1\)；每层至多两段，核 \(\ll1/(rk^2d_0^2)\)，漏入量 \(\ll \ell X/(rd_0)\ll Xd_0\)。两界合并，任一 Hermitian 压缩分成正、负部，得 (1)。

特别对 \(a_{p,h}(n)=1_{\{n=pq,\ q>p\ {\rm prime},\ n+h\ {\rm prime}\}}\)，\(h=\pm2\)，各 n 最多一项，因 p,q 唯一且两符号不能同为素（3 的障碍）。因此全双符号的 \(\Delta\) 对角元恰为各行真命中数。取 \(\beta=.206,\ \rho=.1373\) 时，[R96c](../lead/occupancy.md) 的 J 内每个 \(H M_p\) 恰是其中之一。在各行乘上 \(8v^2\le1\) 及 \(\chi_p=1_{\{m_p-k_v+3.233L_v>0\}}\)，令 \(A_{\rm diag}\) 为该乘积对角阵，同号可加任意零对角压缩 C，得同一观察
\[
 T_X=\frac1{\ell H}\int_I F_h^*(A_{\rm diag}+C)F_h
 -\sum_{p\in J} 8v^2\chi_p\sigma_p(k_v-3.233L_v)+O(X^{-c_2}).
\]
这里仅留 J 内的行，\(p\in J\) 指 \(\log_Xp\in J\)，可减小正的 \(c_2\) 吸收对数。该公式容许看过真行再选最恶混合；**不是**证明 \(m_p\simeq1\) 或 (1) 给出新的空档。对非唯一真标记则要保留同 n 重叠的相应双线性项。

## 4. 源码入口、确切前提及局部重放

以下路径相对所锁版本的 lean/Conjectures。实际复核关键调用和有限输入，不把类比当作 Lean 已形式化的新结论。

* Goldbach/SelbergSharpLargeSieve.lean 的完整前缀为 Conjectures.Goldbach.SelbergSharpLargeSieve_aux.GoldbachBDHSharp.OAI.Ostmann。用的是 **sieve_dual_energy_bound** :1100–1123，而非误把 :1199–1213 的 separated_additive_sieve 当反向。:166–167 的 sieveHalfPhase 是 \(\exp(i\pi t)\)，:421–422 的 CircleSeparated 对每个整数平移测试。有限指标集 \((q,j)\)，\(\delta=(4U^2)^{-1}>0\)，\(x_{q,j}=jd/q\)，复系数 \(b_{pq}\overline{b_{p'q}}c_{j,q}e(ju_0/q)\)，长度为该进程中 t 的个数，实 J 为首 t，所得常数正是长度 \(+1/\delta\)。:1068–1098 的 sieve_dual_energy_identity 展开 sieve_phase_gram :992 和 sieve_pair_kernel :1054–1066；:1105–1106 两次 twisted_cosecant_bound（:1013–1032 以相位扭转化到 :944–960 cosecant_hilbert_bound），:913–940 以 Hermitian 矩阵实谱、三点恒等式和 :491 平方行界控制范数。后续 :1208、1212 才由该对偶界经共轭和 finite_matrix_duality 回到正向。这里没有假设素数分布。
* TwinPrimes/ThinSwitchPartnerCollisions.lean :29–50 的 Conjectures.TwinPrimes.ThinSwitchPartnerCollisions 以其参数 \(Y=2X\)（X 整数）实代：\(p\ne229,\ Y^9\le p^{20},\ p^{100}\le Y^{49}\)，p 素；\(q>p,\ q\le Y\) 素，\(pq-2\) 素且 \(Y<2pq\le2Y\)。故行数 \(w_p\) 恰为负向 \(\Delta_{pp}\)。取 \(\beta=.44,\rho=.219\)。对这些行任意 Hermitian 压缩 A，令 \(\chi_p=A_{pp}\)，任意有限分箱 \(f:p\mapsto i\)（全域可随意延伸）及实数 \(b_i\)，由 (1) 得
\[
 \left|\ell^{-1}\int_I F^*AF\right|\le
 \sum_i |b_i|\left|\sum_{p\in B_i}\chi_p\right|
 +\sqrt{\sum_p\chi_p^2\ E(b)}+O(X^{1-c}),\qquad
 E(b)=\sum_p(w_p-b_{f(p)})^2.
\]
:53–68 用 sum_fiberwise 和实 Cauchy；:70–82 由 collision_loss :3–14 及 collision_count :16–26 得最小值为
\(E(m)=\sum_p(w_p+\mathrm{col}_p)-\sum_i|B_i|m_i^2\)，\(m_i\) 为箱均值（空箱置零），\(\mathrm{col}_p\) 为同 p 下有序不同 q 对。原件只负责**对角**的有限代数；不是对任意 p 的素值预言。
* TwinPrimes/CosinePlancherel.lean :80–81 的 Conjectures.TwinPrimes.CosinePlancherel 在任意非零循环阶 N、实 f 下精确给 \(\sum_k\cos(4\pi k/N)|\mathrm{DFT}f(k)|^2=N\sum_j f(j)f(j+2)\)。:3–78 的 dft_sum_mul 在 :10 用 AddChar.sum_mulShift；:102–131 用实共轭和本地平移，:134、150 分别用 dft_comp_neg 与 dft_sum_mul，随后取实部。伴读独立文件 TwinPrimes/ShiftFourierPhase.lean :3–9，复 f 用 Equiv.addRight 2 将平移转为正相位；前一文件不是调用该文件。取上列负号行之和为 f 时右侧恰零：若 n+2 命中则 n 素，不能同时为半素。这是检验不能把平移写成可无偿获得正量的理由。

运行 py -3 -B gram96.py --source，锁四个 blob 并对真行检查有限代数、弧和 Fejér 转移。频率矩阵上的浮点仅作交叉检查，非渐近证明。
