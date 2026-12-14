# LD51 · 中点失明在一张双向整数布尔表上实现；有号幂级的确切分界

**对象。** [LD50](centre.md) 的连续模型可以落回整数。输入 n、所有因数及符号都是真值，只替换输出 \(P(n+h)\)。不同于直接用 [R92r-B](../../round92/repository/shifted-barrier.md) 的正幂微标，此处要使整个高偶层在每个固定紧盒内消失，且保留两端低阶检验。所得表不是真素数表，不给孪生素数的上下界，也不声称实现在两个任意合数层上的联合模型。

## 1. 结论和量词

\(h=\pm2,\ I=(X,2X],\ L=\log X,\ \ell=\log L,\ H=\mathfrak S X/L^2,\ \mathfrak S=2\prod_{p>2}(1-(p-1)^{-2})\)。记 \(P\) 为素指示，\(\lambda=(-1)^\Omega\)，\(\omega\) 数不同素数。**任意预定** \(\sigma(X)\ge0,\ \sigma(X)\to0\)，可找同一张无限布尔表 \(P^*\)（依赖这个函数，不依赖 h、X），逐点有
\[
        P(n)P^*(n+h)=P^*(n)P^*(n+h)=0.
\]
其密度满足 \(\sum_{j\le X}P^*(j)\sim X/L\)，大 j 星点的最小素因子 \(>j^{3/u(j)}\)，其中 \(u(X)=\ell/\sqrt{\log\ell}\)。两向各自、所有子区间 \(I'\subset I\)、任何固定 B 同时有
\[
 \sum_{\substack{n\in I',\,d\mid n\\3\nmid n}}\xi(n)\log(n+h)P^*(n+h)
 =
 \begin{cases}
 1_{(d,6)=1}\,|I'|/(2\phi(d))+O_B((X/d)L^{-B}),&
       \xi=1,\quad d\le X^{.533},\\
 O_B((X/d)L^{-B}),&
       \xi=\mu,\lambda,\quad d\le X^{\sigma(X)} .
 \end{cases}                                                       \tag{1}
\]
只测输入倍数，不测任意剩余类。下列形状结论**不加** \(3\nmid n\)。写
\([T]^*=H^{-1}\sum_{n\in I}P^*(n+h)T(n)\)，\(x_i=\log_n p_i\) 在方自由输入读。沿 LD50 §1 显式档 \(\tau=.533,\ c=.467,\ N=29,\ M=16\)，此处以 \(H_0(x)=1+\varepsilon(x)(2q(x)-1)\) 记其单侧密度，\(\varepsilon(x)=(-1)^l,\ l=\#x\)。在任有限层紧支连续对称测试 T 上
\[
   [\mu^2 T(x)]^*\longrightarrow\int T H_0\,d\nu,\qquad
   d\nu_l=\frac{dx_1\cdots dx_{l-1}}{l!\prod_i x_i},\quad\sum_i x_i=1.   \tag{2}
\]
并对每个固定有限折线组合 \(R=\sum_a c_a\sum_{d\mid n}\mu(d)(a-\log_X d)_+,\ 0<a<1\) 有
\[
 \sum_{l\ge1}\left|[1_{\omega=l}R^2]^*-
    \int H_0\left|\sum_a c_a A_x(a)\right|^2 d\nu_l\right|\to0,\qquad
 A_x(a)=\sum_S(-1)^{|S|}(a-x_S)_+.                                     \tag{3}
\]
这里系数取实数。故 LD50 §§3–4 的非对称折点下尾与各标量门可原样套入，**同表**
\([1_{\omega\ge30}R_{1/2}^2]^*\to0\)，其中 \(R_{1/2}\) 是单个半点折线。该尾不是从逐层极限直接交换而得。反之，把 (1) 的任一种有号检验扩大到任意固定幂 \(X^\alpha,\alpha>0\)（即使只沿无穷子列），则与 (2) **矛盾**。这是对本形状的确切分界，不是对所有表的分界。

## 2. 变动微层与只挂一标的补偿

将输出 j 划入固定 \((U,2U],\ U=2^r\)。只论充分大的段，以下参数用 U 而非 X。取整数
\[
 D=\left\lfloor\min\left\{(\log\log U)^{1/4},
   (2\sup_{U/3\le x\le3U}\sigma(x))^{-1/2}\right\}\right\rfloor,\quad
 b=D^{-2},\quad \delta=4b,\qquad w=U^{4/u(U)}.
\]
零上确界对应无穷。则 \(D\to\infty,\ \sigma(X)\le b/2,\quad w<U^{b/2}\) 最终成立。用 [R92r-A §2](../../round92/repository/flat-barrier.md) 的 Chebyshev 多项式
\[
 \mathcal F_D(k)=(T_D(1-2k/D^2)-m_D)/(1-m_D),\quad
 m_D=\mathbb E_{Z\sim{\rm Pois}(1)}T_D(1-2Z/D^2)<0 .
\]
故 \(|\mathcal F_D|\le1\) 在整数 \(0\le k\le D^2\)，\(\mathcal F_D(0)=1\)，且有统一界 \(-.50\le\mathcal F_D(1)\le0\) 对充分大 D。确实 \(T_D(1-2/D^2)\to\cos2\in(-.42,-.41)\)，\(m_D\ge 2/e-1-o(1)>-.27\)，后者只用 \(Z=0\) 和原稿中 \(Z>D^2\) 的阶乘尾。

写 \(Q^\delta_{N,r;c}\) 为 LD50 §1 的全占、切分后最大 r 粒和小于 c，**并要求每粒严格大于 \(\delta\)**。取
\[
 q_\delta(x)=
 \frac{Q^\delta_{29,1;c}(x)-2^{-16}(2^l-2)Q^\delta_{16,2;c}(x)}
      {Q^\delta_{29,1;c}(o)},\qquad o=(1).
\]
仍有 \(0\le q_\delta\le1,\ q_\delta(o)=1\)。确实 LD50 的插切点耦合每次新切均匀落在总长 1 上，遇到距旧端点 \(\le\delta\) 的危险长度 \(\le 58\delta\)，故 \(Q^\delta_{29,1;c}\ge(1-2\cdot29^2\delta)Q^\delta_{16,2;c}\)，足抵系数最大 \(1-2^{-15}\)。点层分母损不超过 \(29\cdot.533^{28}+29\cdot28\delta\)。当最小箱 \(\le.36\) 时全占损至少 \(.64^{29}\)；否则非点层只有二箱，按 LD50 的 8+8 事件，条件坏率只需再加 \(16\cdot7\delta/.36\)。两者原有严格余量，故上界也稳。

**新补偿。** 令 \(k(x)=\#\{i:b<x_i\le eb\}\)。若 \(k=1\)，记唯一标为 y，置
\[
  J_\delta(x)=Q^\delta_{200,1;.45}\left((x_i/(1-y))_{i\ne i_y}\right),
\]
其余情形（包括空余）置零。余部非零时每个别的箱 \(>(1-y)\delta>eb\)，故唯一标条件自动满足；这与 \(q_\delta\) 的支撑不交。取
\[
       c_D=\frac{2\int q_\delta\,d\nu}{\int J_\delta\,d\nu},\qquad
       V_\delta=2q_\delta-c_DJ_\delta .
\]
分母等于 \(200\,Q^\delta_{200,1;.45}(o)\int_b^{eb}dy/(y(1-y))\)，由拆出唯一标及 [R91r-D §§2–3](../../round91/repository/boolean-barrier.md) 的投箱积分。分子不超 \(58/Q^\delta_{29,1;c}(o)\)。因 \(Q^\delta_{200,1;.45}(o)\ge1-200(.55)^{199}-200\cdot199\delta\)，最终 \(0\le c_D<.31\)。设
\[
 \mathcal A(n)=1+\lambda(n)\left(-\mathcal F_D(k(n))
                  +\mu^2(n)V_\delta(x(n))\right),                     \tag{4}
\]
其中 \(k(n)\) 数 \(n^b<p\le n^{eb}\) 的不同素因子。非方自由不读形状。于是 \(0\le\mathcal A\le2,\ \mathcal A(p)=0\)：首修正仅在 \(k=0\) 将系数从 \(-1\) 改为 \(-1+2q_\delta\)；第二修正仅在 \(k=1\)，系数在 \([-.31,.50]\) 内。所有固定紧盒上最终 \(k=0,\ J_\delta=0,\ q_\delta\to q\) 逐点。若省掉第二修正，在 \(d=1\) 的有号检验会多出正的 \(X/L\) 量级（乘输出对数后），不能用第一修正替代。

## 3. 逐 d 消去和整数过渡

对任意已选列表 x，总量 \(t\le.533\)，余变量 z 取总量 \(1-t\)，按剩余坐标数的阶乘计价，逐点有
\[
    \int \varepsilon(x,z)V_\delta(x,z)\,d\nu^{1-t}(z)=0,\qquad
    \int V_\delta\,d\nu=0.                                           \tag{5}
\]
第二式是 \(c_D\) 的定义。对第一式的 \(q_\delta\) 用 R91r-D (4)–(5)：固定已选载荷及其粒子，剩 v 枚粒在余箱中分组，符号 \(a^{\#\rm boxes}\) 的多项式系数是 \(\prod_{i=0}^{v-1}(a+i)/v!\)，这里 \(a=-1\) 或 \(-2\)。未选质量至少 .467，最大一粒（两粒）限制强迫 \(v>1\)（\(v>2\)），每粒下限不读分组。对 \(J_\delta\)，若微标已在 x 中，删标并把其余质量按 \(1-y\) 归一；若不在，先从 z 中取标 y，再作同样处理。后一情形取标重数恰将 \(1/k!\) 换成 \(1/(k-1)!\)；无余者为零。第一情形未选质量至少 \(.467/(1-y)\)，第二情形至少 \((.467-y)/(1-y)\)，两者均严格大于 .45，故余粒至少二，\(a=-1\) 即消。若已选 x 上不合标记限制则零。此为逐点，不是对 x 几乎处处。

记 \(W(j)=1_{P^-(j)>w}/\prod_{p\le w}(1-1/p)\)。先无 \(3\nmid n\) 限制，将 \(I'\) 切到当前输出段。计算 \(\xi(n) W(n+h)\mathcal A(n)\) 在 \(d\mid n\) 的和。这里使用 [R92r-B §§2–3](../../round92/repository/shifted-barrier.md) 的 (4)–(6)：对任意固定 \(\eta>0,\ q\le X^{1-\eta}\)，\(\xi=1,\lambda,\mu,\mu^2\) 时 \(W(n+h)\xi(n)\) 在 \(q\mid n\) 上每单位长度主项（奇 q）分别为
\[
      1/\phi(q),\quad 0,\quad 0,\quad
      \mu^2(q)q^{-1}\prod_{p>2,\ p\nmid q}(1-1/[p(p-1)]).
\]
偶 q 全零。子区间误差 \(O_{B,\eta}((X/q)L^{-B})\)；w 与该稿完全一致。基线 1 项直接代入。

**Chebyshev 项**：Newton 系数为 \(\Delta^r\mathcal F_D(0)\)，绝对值 \(\le2^r,\ 0\le r\le D\)，乘 \(\binom{k(n)}r\)。固定 r 枚不同标记素的积 R 后约束是单区间，模 \(q=[d,R]\ll X^{.533+e/D}\)。无号时乘 \(\lambda\) 恰无主项。误差可以在 D 增长时相加：所有可能标记素都在 \(((X/2)^b,(3X)^{eb}]\)，倒数和 \(\le2\)；d 中这样的素数至多 \(2D^2\)，故
\[
      \sum_R 2^{\omega(R)}d/[d,R]\le 3^{2D^2}e^4=L^{o(1)} .
\]
有号时 d 与标记互素，\(\lambda^2=1,\ \mu\lambda=\mu^2\)。R92r-B (6) 的标记乘子均为 \(1/p+O(1/p^2)\)。在每个实数位置 v 上，标记带 \((v^b,v^{eb}]\) 中乘子和 \(1+O_B(L^{-B})\)，平方和 \(O_B(L^{-B})\)，按素数定理分部，因 \(b\ge(\log\log U)^{-1/2}\)。r 标乘子和与 \(1/r!\) 相差不超 \(O_B((1+r^2)2^r L^{-B}/r!)\)，直接按重合与首矩误差分拆。加权和的主值 \(\sum_{r=0}^D\Delta^r\mathcal F_D(0)/r!=\mathbb E\mathcal F_D(Z)=0\)，误差可和。以上均可在所用范围内把 d 替为 \([3,d]\)。

**形状项**：非零时方自由，至多 201 枚素数且均 \(>X^b\)。有号 \(1<d\le X^{\sigma(X)}\) 直接空；\(d=1\) 用 (5) 第二式。无号 d 上用 (5) 第一式。具体转移如下：

* 固定 d 诸真素，余 k 枚按有序求和除 \(k!\)。只需各素 \(>X^{b/2}\)，先许重合，额外总价 \(O(L(X/d)X^{-b/2})\)，因余商含指定大素或大平方底。单变量变差一致有界：固定箱内切分比例后所有线性事件乘共同分母 \(\log n\) 即成区间；删唯一标后分母变为 \(\log(n/p)\)，仍是线性的。投箱概率由固定个数的有界单调因子乘积构成，积分回切分比例仍有界。对标的位置求和也只有 201 项。
* 留余商中**最大**一枚素 q，打破并列按原位置，区间条件仍如前。其指数至少 \(.467/201\)。其余积 A 各素 \(>X^{b/2}>w\)，故 [R89c (2)](../../round89/literature/riesz-realization.md) 的输出预筛 BV 在真长度 \(X/A\gg X^{.002}\) 上可用，主密度 \(\mathfrak S\)，误差 \(O_B((X/A)L^{-B})\)。此处不需 A 的素因子大于固定幂，只需 \(P^-(A)>w\) 保预筛局部乘积，且 \(w\) 超所有 L 幂。对 q 分部后，其余素数逐一用通常 PNT 分部。已有连续变量固定后同样做，长度小至 \(X^{b/2}\) 也给任意对数误差。合计损至多 \((C+\log(1/b))^{201}=L^{o(1)}\) 的调和和或积分。
* 连续变量取 \(v=d\prod_i p_i,\ z_i=\log_v p_i\)；R91r-D (9) 给 \(dv/(d\log v)\) 乘单纯形倒数测度。已选 d 按 v 归一为 x，\(\sum x_i\le .533\)；若 d 含 3 或 2 已空，不需放宽截面。故形状主项逐 v 由 (5) 消掉，余量满足 (1)。

最后按 R92r-B §3 在每一对 \(j=6i\pm1,\ n=6i\mp1\) 以边际
\[
             \mathbb P(P^*(j)=1)=\frac{W(j)}{\log j}\mathcal A(n)
\]
抽取，每个 j 用自己的 U 定义参数；同对用一枚均匀随机数的两端，跨对独立。两边际和 \(O(1/u)<1\)，有限小对舍去，别处置零。合格输出只可能是这些对中的一员。对应输入若真素则边际为零，另一侧相邻输入是 3 的倍数。故两个禁止乘积逐点成立。\(3\nmid n\) 时若 \(W(n+h)>0\)，其配偶必为 n。由上面 d 减 \([3,d]\) 得 (1) 的期望。按对 Hoeffding，所有整端点、方向、d 同时的偏差可取 \(O(L^2\sqrt{X/d})\)，失败概率对整数 X 可和；实端点只需相邻整数区间（所用 d 范围和参数按原实 X）。d=1 无号两向分别读两类输出，故总数与粗度如所述。

## 4. 形状、真小素及平方卷积

先看期望。任固定层内紧盒，\(3\nmid n\)，按 §3 同样的末素 BV，形状计数的 \(\log n\) 不可直接冻结为 \(\log X\)，但输出因子 \(1/\log(n+h)\) 在已控正总量后可换 \(1/L\)。紧盒上最终 \(k=0\)，§2 的有界点态极限与盒逼近给 (2)；\(l=1\) 为零。\(A_x(a)\) 的 \(\log_n\) 与 \(\log_X\) 之别在固定紧盒为 \(O_l(1/L)\)。

过渡到 (3) 不能仅用有限层。用 [R97m §2](../lead/moment.md) 的双频平方估计，惟最后一个素 q 的价格改用 [R89c (3)](../../round89/literature/riesz-realization.md)。具体地，先取 \(1<\rho<\eta<3/2\)，用 \(2^{\omega(n)}\) 的平凡幅度，\(\omega>30\ell\) 及 \(n/\operatorname{rad}(n)>X^{1/10}\) 的 \(\rho^\omega R^2\) 整数总价为 \(o(H)\)，分别用 \(2^{-30\ell}\sum(8\rho)^\omega\) 及大平方底配 Cauchy。其余 \(l=\omega\) 时 q 取最大一次素，\(n=qM,\ Y=X/M\gg X^{1/(2l)}\)。即使 \(3\mid n\)，用 \(P^*(n+h)\) 的边际 \(\ll u^{-1}1_{P^-(n+h)>w}\) 及上述 R89c，在每段有
\[
    \sum_{Y<q\le2Y}P(q)\,\mathbb E P^*(Mq+h)\ll l^3 Y/L^2 .
\]
就是在 \(Y^{1/1024}\) 以下保第一根，第二根仅保到与 w 的较小者。故 \(l^3\rho^l\ll_{\rho,\eta}\eta^{l-1}\) 后，与 R97m 同样在 M 上用 \(\eta^{\omega(M)}/M\) 及 \(0<\log_X(qM)-1\le(\log2)/L\) 的上确界。相位仍含 M 全部幂次，双频 T 档平方范数仍为 \(O(T^{2\eta-3})\) 在 \(1\le T\le L\)，在 \(L<T\le L^6\) 为 \(O_\epsilon(L^{2\eta-3+\epsilon}L/T)\)，更高尾 \(O(L^{4\eta-12})\)。故 \(\mathbb E[\rho^\omega R^2]^*=O_{R,\rho}(1)\)。在 \(l\le l_0\) 上小素 \(p=P^-(n)\le X^\epsilon\) 按 p 配对，\(R=O_{l_0,R}(\log_X p)\)，仍用末素价格给 \(O_{l_0,R}(\epsilon^2(1+|\log\epsilon|)^{l_0})+o(1)\)，无小素时平方底按整数计数直接删。这就给 (3) 的期望版。

同时实现：有理端点紧盒可数；每个 l 和每对折点（作交叉积）对 \([\,\cdot\,]^*\) 与其期望之差用按对 Hoeffding，未除 H 的振幅平方和 \(\ll\sum_{n\le2X}16^{\omega(n)}\ll XL^{15}\)。可同时取误差 \(X^{3/4}\) 于全部 \(l=O(L)\)、两个折点 \(L^{-8}\) 网、所有整数 X；网外用 \(\sum 4^{\omega(n)}\ll XL^3\) 和单项 Lipschitz 插值，实 X 的区间按整数取整，底数变化 \(O(1/(XL))\) 同付。故可选同一张表，有 (2) 与 (3)。这里 LD50 的两合数端联合密度没有被声称等于整数表的联合测度。

## 5. 为何不能把 (1) 的有号上限改成固定正幂

假设沿一子列有 (1) 且某个 \(\xi=\mu\) 或 \(\lambda\) 可用至 \(X^\alpha,\ \alpha>0\)。先定很小的 \(\epsilon>0\)，\(r=\lfloor\min(\alpha,.5)/(10\epsilon)\rfloor\)。令 \(J(n)=1_{P^-(n)>X^\epsilon}\)。在 \(3\nmid n\) 的行仅筛 \(5\le p\le X^\epsilon\)，偶行由无号 d=2 已经可忽略。照 [LD2 (5)–(6)](../../round86/long-divisors/rough.md) 以分块 Bonferroni 上和 U 代 J，模数不超 \(X^{(4r+4)\epsilon}\)。将 (1) 先分部去输出对数；按模合计的误差在 H 下为 \(o(1)\)，因系数 \(O(1+\ell)\) 且模倒数和 \(O(L)\)。插 U 的有号和没有主项；误差用非负 U−J 的同稿差多项式上包，按无号 1/φ 主项估计。其独立模型坏率 \(1/(p-1)\)，故在 H 下（沿该子列）
\[
       \limsup_X |[\xi J]^*|\ll \epsilon^{-1} b_r e^{b_r},\qquad
       b_r\ll 6^{2r}/(2r)! .                                        \tag{6}
\]
此处总价 \(O(1/\epsilon)\) 由 \(L\prod_{5\le p\le X^\epsilon}(1-1/(p-1))\) 得，(6) 右端随 \(\epsilon\downarrow0\) 趋零。

然而固定 \(\epsilon\) 时 J 只读有限层紧盒，重复素按整数计数去，\(x_i>\epsilon\) 的边界是零测（点层另计），故 (2) 给极限
\[
   \int_{\min x_i>\epsilon}\varepsilon H_0\,d\nu
   =2\int_{\min x_i>\epsilon}q\,d\nu
    -2\int_{\min x_i>\epsilon,\ l\ {\rm odd}}d\nu .
\]
首项 \(\le58/Q_{29,1;c}(o)\)；末项只取三层 \(x_1,x_2\in(\epsilon,.1)\) 已至少按 \(\log^2(1/\epsilon)\) 量级发散。矛盾。这也解释了为何不能直接拿具有固定有号幂级的旧假表、再声称它具有这里的中央消光形状。

复算：同目录 py -3 -B integer51.py。检验切点安全界、单微标的余循环恒消、Chebyshev 变阶归一，以及 (6) 与三层的有限量级对照。有限计算不替代无限表证明。
