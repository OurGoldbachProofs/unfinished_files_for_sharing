# C　乘积矩形的第一轮检验，去掉所有宽主弧并只保留一列的二点上界

本修订据[独立纸审](C-rectangle-first-independent.zh.md)更正[初稿](C-rectangle-first.zh.md) §3 中 $\sum_a J_a^*$ 漏掉的 $L$，注明 §1 的截断模数和全特征输入，并列出 §3 可用的普通最大型 Bombieri–Vinogradov 定理（BV）版本。保留 (2) 的定义和全部数值门槛。

**结论。** §1 宽主弧使用项目给定的 Dirichlet GRH 单进程估计。§2–6 的充分性链可直接用普通 BV 及已经独审的[两三因子判据](C-two-three-only.zh.md)，无需 §1 的主弧删除或 GRH。[原四点式 (*)](C-complete-kc-choice.zh.md) 仍未证。以下证明原序列的一段宽主弧在 (*) 的尺度上可无损删去。另把充分输入降成一个**固定精度、单侧、三变量**的非对角上界 (2)。(*) 蕴含 (2)。直接对真实算术量处理后，(2) 的对角、粗数与真素数的交叉量、粗数自身及无权边界成本都已付清。还未得到 (2) 的上限常数，故没有证明二元哥德巴赫猜想。未使用 KC 的多标记结论推零标记。

## 1　宽主弧与小模数

$N$ 为趋于无穷的偶数，$L=\log N,\ I=[N/4,3N/4],\ H=N/(2L),\ S=\mathfrak S_N$。置
\[
 P(n)=1_{\mathbb P}(n)\log n,\quad V_z=\prod_{p\le z}(1-1/p),\quad
 y=e^{\sqrt L},\quad U_y(n)=V_y^{-1}1_{P^-(n)>y},\quad F=1_I(P-U_y).
\]
只在正整数上用前两种算术权。$e(t)=\exp(2\pi it)$。本节使用的进程输入为 $1\le q\le N$、$(c,q)=1$ 时，任意 $J\subset[1,X]$ 区间上 $\sum_{n\in J,\ n\equiv c(q)}P(n)=|J|/\varphi(q)+O(\sqrt X L^2)$，$2\le X\le N$。参见全特征 twistedPrefix 及单位类转移。前者显式取项目 Goldbach.GRH，覆盖主特征与非本原特征。后者把主项转成单位类的 $t/\varphi(q)$。取两前缀之差，扣除高次素数幂及端点取整的总费 $O(\sqrt X L^2)$，$|J|$ 取实长度。固定 $0<\beta<1/2$，记 $Q=e^{L^\beta}$，
\[
 \Omega_X=\bigcup_{q\le Q,\ (r,q)=1}\{\alpha\bmod1:\|\alpha-r/q\|\le Q/X\}.
\]
对每个固定 $C$，
\[
 \sup_{\alpha\in\Omega_N}\left|\sum_n F(n)e(n\alpha)\right|\ll_{\beta,C} N Q^{-C}. \tag{1}
\]

确实，先对 $q\le Q$ 每个余类及 $I$ 的任意子区间求和。非单位类两权均为零。单位类上粗数条件只需排除 $p\le y,\ p\nmid q$，用相邻的 $k-1,k$ 阶容斥，$k\asymp L^\beta$。截断的平方自由 $d\le y^k$，个数至多 $y^k$，合成模数 $qd\le Qy^k\le y^{k+1}=N^{o(1)}$。主项尾除 $V_y$ 后至多
\[
 \ll\sqrt L\frac{(O(\log L))^k}{k!}=O_{\beta,C}(Q^{-C})
\]
对任意固定 $C$ 成立。故粗数主项亦为 $|J|/\varphi(q)$。求和至多 $Q$ 类，再分部求和支付 $O(Q)$ 即得 (1)。由 $|\Omega_N|\ll Q^3/N$，这部分逆变换在每一个整数点均为 $O_C(Q^{-C})$。代入全部 $R_A(a,b)=F(N-ab)$，每档至多 $O(N^2)$ 个矩形，其余三角点权至多 $O(L)$，故删去总费 $o(S^4N^2/L^3)$，含 $A\asymp\sqrt N$。

还可在 $A\le N^{1/2-\delta}$、固定 $\delta>0$ 上删去**每行按 $b$ 变换**的 $\Omega_{N/A}$。先抛除有 $p>y,\ p\mid(a,N)$ 的行，占比 $\ll L/y$，因为有贡献时 $p\le2A$。余行按 $b\bmod q$ 分成 $N-ab$ 的模 $aq$ 进程。非单位公因子必有 $\le y$ 的素因子，故两权均为零。单位类的粗数主项相对真素数多因子 $\prod_{p\mid aq,p>y}(1-1/p)=1+O(L/y)$。此时真素数进程的模数为 $aq$，粗数整数计数的合成模数为 $aqd\le 2AQy^k\le N^{1/2-\delta+o(1)}$，取整项只有 $y^k=N^{o(1)}$ 个。取整误差总和仍为 $N^{o(1)}$，且 $\sqrt N L^2=o((N/A)Q^{-C})$。同样分部求和及逆变换可删掉这段行频率。平衡端未取得同样的逐行声明。这两种删除分别作用于原矩阵，未主张两次投影可交换。它们排除了相应小分母主弧单独造成所需规模的障碍，不能排除其余频率的集中。

## 2　新的充分输入

对整数 $b$ 令 $X=N/b,\ u=\log X/L$。只取以下五带，分点归右，最右端纳入。$\rho$ 按表选，$z=N^\rho$，$w(b)=1_{P^-(b)>z}$。

| $u$ | $\rho$ | 带上端 $+42\rho$ |
|---|---:|---:|
| $.001$ 至 $.05$ | $.0009$ | $.0878$ |
| $.05$ 至 $.25$ | $.005$ | $.46$ |
| $.25$ 至 $.4$ | $.002$ | $.484$ |
| $.4$ 至 $.46$ | $.0009$ | $.4978$ |
| $.46$ 至 $.49$ | $.0002$ | $.4984$ |

写 $\mathcal P_b=\{a\text{ 素数}: X/4\le a\le3X/4\}$，$K_b=\#\mathcal P_b\asymp X/(uL)$，
\[
 M_b=\sum_{a\in\mathcal P_b}P(N-ab),\qquad D_b=\sum_{a\in\mathcal P_b}U_y(N-ab),\qquad
 C_N=\sum_b wuK_b .
\]
以下求和均在五带内。对每个充分大偶数只要求
\[
 \boxed{\quad T_N:=\sum_b\frac{wu}{K_b}
  \sum_{\substack{a,a'\in\mathcal P_b\\a\ne a'}}P(N-ab)P(N-a'b)
 \ \le\ 1.0001\,S^2 C_N .\quad} \tag{2}
\]
这是两个真素数线性式在同一列的关联，斜率 $a,a'$ 本身也取真素数，$b$ 是一列粗整数。没有第二个列参数 $b'$，没有把 $N$ 平均，也不要求对每个固定的 $a,a'$ 作素数对猜想。以下证明
\[
 (*)\Longrightarrow (2)\Longrightarrow G_N>.06.
\]
第一箭头只作强弱比较，第二箭头独立于 (*)。这里 $G_N$ 为 $I$ 中有序真素数对数除以 $SH/L$，沿用[原判据](C-two-three-only.zh.md)。

## 3　首矩与混合项

令 $\epsilon=10^{-12}$。本节无须 (2)。有
\[
 C_N\le236H,\qquad
 \left|\sum_b wu M_b-S C_N\right|\le\epsilon S C_N,\qquad
 D_b=(S+O_E(L^{-E}))K_b\quad(w=1) . \tag{3}
\]
最后一式对任意固定 $E$。对 $w=1$，$b$ 无小于等于 $y$ 的素因子，$a$ 也大于 $y$。在 $a$ 轴上每个 $p\le y,\ p\nmid N$ 恰禁一个单位类，$p\mid N$ 不禁单位类。按 §1 的容斥和进程估计，由 $X\ge N^{.001}$，可付 $N^{o(1)}\sqrt X L^2$，得主系数
\[
 V_y^{-1}\prod_{\substack{p\le y\\p\nmid N}}(1-1/(p-1))=S(1+O(L/y)).
\]

**固定精度的粗列截断。** 每带各自把 $y<p\le z$ 分成
$\max(y,z^{2^{-j-1}})<p\le z^{2^{-j}}$，$j\ge0$，忽略空块，另设 $p\le y$ 为首块。每块的禁因子概率在整数模型为 $1/p$，在真素数进程模型为 $1/(p-1)$ 若 $p\nmid N$，为零若 $p\mid N$。两模型在首块均无大小为 1 的单项，因为 $2\mid N$。首块交替容斥取上偶阶 $2\lceil(\log L)^2\rceil$ 和下一奇阶。其概率和为 $O(\log L)$，截断差由阶乘尾给出任意对数幂节省，相对完整乘积亦然。其余第 $j$ 块概率和由 Mertens 至多 $\log 2+o(1)<1$，完整乘积至少 $1/4$。取上偶阶 $18+2j$ 与下一奇阶，两者期望之差相对完整乘积至多 $4/(19+2j)!$。

为避免把有符号下截断直接相乘，令各块上界为 $B_j$，上减下为 $E_j$，包括首块。逐点
\[
 \prod B_j-\sum_j E_j\prod_{k\ne j}B_k\ \le w\le\ \prod B_j .
\]
由非负上界与差的望远镜展开即得。两个模型下按块独立，$\sum_{j\ge0}4/(19+2j)!<4\cdot10^{-17}$，故合成上下界的模型值均在完整乘积相对 $10^{-14}$ 以内，充分大时成立。两个界都是 $\sum_{d\mid b}\lambda_d$，系数绝对值至多 1，因为各块素因子分解唯一，差项只允许一个块恰取下一奇阶。支撑
\[
 d\le N^{o(1)} z^{\sum_{j\ge0}(19+2j)/2^j}=N^{42\rho+o(1)} .
\]

**真计数。** 固定带 $[\alpha,\sigma]$ 和其中可能的素数 $a$，令 $J_a$ 为使 $a\in\mathcal P_b$ 的实 $b$ 区间与该带的交，$J_a^*=\int_{J_a}u(t)\,dt$。因 $\rho<\alpha$，$a>z$。逐个 $d$ 求和时，整数模型给 $J_a^*/d+O(1)$。素数模型若 $(ad,N)>1$ 则真项为零，因该公因子的素因子小于 $N/4$。否则按模 $ad$ 的 $N$ 类及分部求和得
\[
 \sum_{b\in J_a,d\mid b}u(b)P(N-ab)
   =\frac{a}{\varphi(a)}\frac{J_a^*}{\varphi(d)}
       +O(\sqrt N L^2).
\]
项数至多 $N^{\sigma+42\rho+o(1)}$，表中最坏指数 $.4984$。故所有误差总和为 $o(HL^{-E})$，任意固定 $E$ 可用。删去 $a\mid N$ 的模型量至多 $O(N^{1-.001}L)$，$a/\varphi(a)=1+O(N^{-.001})$。上、下界主项分别取自刚才两个模型，完整乘积之比为 $S(1+O(L/z))$。于是得到 (3) 的首矩相对精度。

为核规模，先按素数 $a$ 求和，交换求和与积分。积分内 $K_t\sim N/(2t u(t)L)$ 在整带一致，故
\[
 \sum_{a\ {\rm prime}}J_a^*
 =\int_{N^{1-\sigma}}^{N^{1-\alpha}}u(t)K_t\,dt
 =(1+o(1))H\int_{N^{1-\sigma}}^{N^{1-\alpha}}\frac{dt}{t}
 =(1+o(1))HL(\sigma-\alpha).
\]
乘以整数模型通过率 $V_z\sim e^{-\gamma}/(\rho L)$，此时 $L$ 才消去，得到
\[
 C_N/H=(1+\delta_N)e^{-\gamma}\sum_{\rm bands}(\sigma-\alpha)/\rho,\qquad
 |\delta_N|\le 10^{-13}
\]
对充分大 $N$ 成立。和为 $386.111\ldots$，$e^{-\gamma}<.61$，所以 $C_N<236H$ 且 $C_N\asymp H$。这里没有把固定阶粗筛的不变小误差写成 $o(1)$。

**普通 BV 的适用范围。** 上述 (3) 也可完全由[半径稿 §3](C-complete-half.zh.md) 所用的普通最大型 BV 支持。给定 $A_0>0$，取相应 $B_0$，有
\[
 \sum_{q\le\sqrt Z/(\log Z)^{B_0}}\ 
 \max_{(c,q)=1}\max_{t\le Z}
 \left|\sum_{\substack{n\le t\\ n\equiv c\bmod q}}\Lambda(n)
             -\frac{t}{\varphi(q)}\right|
 \ll_{A_0} Z(\log Z)^{-A_0}.
\]
在首矩中取 $Z=N$。固定一带，$q=ad\le N^{.4984+o(1)}$，其中 $a$ 是唯一大于 $z$ 的素因子，故同模数没有额外重数。五带可分别求和。进程的两端随 $a$ 改变，单调有界的 $u$ 仅付常数。逐模去掉高次素数幂合计 $O(N^{.9984+o(1)})$。取 $A_0$ 足够大即得原精度。

对于 $D_b$，逐个 $w=1$ 的 $b$ 取 $Z=X=N/b$，粗数条件的容斥限于相邻的 $k-1,k$ 阶，$k\asymp(\log L)^2$。此处 $d\le y^k=N^{o(1)}\le X^{1/10}$，余类可依赖 $b$。按模数求和后扣除高次幂总费至多 $\sqrt X N^{o(1)}$，再以 $1/\log t$ 分部，乘 $V_y^{-1}\ll\sqrt L$。由 $\log X\ge .001L$，给定 $E$ 后取 $A_0$ 足够大即可得 (3) 末式，且对各列一致。这是对模数的平均，不提供逐模平方根误差，也未给 §1 的任意 $Q^{-C}$ 节省。以下两条蕴含只用 (3) 及原矩形定义，故在此版本中均不依赖 GRH。

**方差。** 由 $P(n)^2\le L P(n)$、$\min K_b\gg N^{.001}/L$，对角成本 $o(S^2H)$。展开平方得
\[
 Y:=\sum_b\frac{wu}{K_b}(M_b-SK_b)^2
   =T_N-S^2 C_N+\xi_N S^2 C_N,\qquad |\xi_N|\le3\epsilon. \tag{4}
\]
把 $SK_b$ 换为 $D_b$ 的总差为 $o(S^2H)$，由 (3) 和交叉项的非负性即得。特别地，真混合项 $\sum wuM_bD_b/K_b$ 在 $S^2C_N$ 的 $2\epsilon$ 相对范围内，粗粗项为 $S^2C_N+o(S^2H)$。故 $T_N\ge(1-3\epsilon)S^2 C_N$，纯非对角自身有不可忽略的主量。

## 4　为什么原 (*) 足够

记 $T_A^{(4)}=\operatorname{tr}((R_A R_A^\ast)^2)$。由[四点式独审 §一](C-complete-kc-choice-independent.zh.md)，补回原对角后 (*) 给 $\sum_A T_A^{(4)}=o(S^4N^2/L^3)$。每个 $b$ 至多交三个 $a$ 的二倍尺度，因为最大与最小值之比为 3。全部尺度属于原稿范围，$a\ge N^{.001}/4$，$a\le3N^{.49}/4$。在每档令 $v_A$ 为该档全部真素数指标。原矩阵的 $I$ 截断自动选出正确区间。相关列有 $K_b\gg A/L$。因 $wu\le1$，
\[
 \sum_b\frac{wu}{K_b}(M_b-D_b)^2
 \ll\sum_A (L/A)\|R_A^\ast v_A\|_2^2
 \ll\sum_A (T_A^{(4)})^{1/2}
 \ll L^{1/2}\left(\sum_A T_A^{(4)}\right)^{1/2}
 =o(S^2 H).
\]
其中 $\|v_A\|_2^2\ll A/L$。联立 (3)、(4) 即得 (2)。这也解释了采用有界的粗列指示函数，若在这里换成任意无界平方权，谱估计的原结论未必够用。

## 5　怎样从 (2) 得到指定偶数

仍用[两三因子判据](C-two-three-only.zh.md) 的 $c_2,c_3,\nu_m$，只保留最小坐标 $t_1\in[.001,.49]$ 的二、三阶，模型质量记为 $s'$。被去掉的平衡部分只有二阶，质量恰为 $\int_{.49}^{.5}4\,dt=.04$。由[半径稿 (4)](C-complete-half.zh.md) 的真实边际 $\mathcal S\le4\nu$，删去的实际归一化质量至多 $.16+o(1)$，且 $s'\le3.128-.04$。此处只取固定闭区间的极限上界。

对每列定义非负系数
\[
 V(b)=
 \begin{cases}
 4u(1-u),& b\text{ 为素数},\\
 8uv-2(1-2t)_+^2,& b=pq,\ p<q\text{ 为素数},\
 v=\log p/L\ge u,\ t=\log q/L,\\
 0,&\text{其余}.
 \end{cases}
\]
满足 $V(b)>0$ 的列均有 $w=1$，因每带 $\rho<u$。在 $\mathcal P_b$ 上 $a< N/b$，故第二种情形 $a<p$，第一种 $a<b$。真最小坐标 $\log a/\log(ab)=u+O(1/L)$，其余坐标同理。替换排序与分界时的薄带由 $\mathcal S\le4\nu$ 控制，先用固定小邻域再收缩即可。为明确两向，若原有序三元组在 $v\ge u$ 处被排除，真实首两坐标之差必为 $O(1/L)$。反向所取组均已排序。两阶在 $.001,.49$ 和各带分点同样只改变零测边界。去掉 $\log(N-ab)$ 的相对误差为 $O(1/L)$。所以若 $A'$ 为保留部分的实际归一化量，则
\[
 A'=\frac{\sum_b V(b) M_b}{SH}+o(1),\qquad
 \sum_b V(b)K_b=(s'+o(1))H,\qquad
 \sum_b V(b)^2K_b/u <9.5H .
\]
后两式按[乘积坐标换元](C-conditioned-rows.zh.md) 与固定远零盒的素数定理。最后一式的二阶积分不超过 $\int_0^{1/2}16(1-u)du=6$，三阶由 $0\le c_3\le8uv$ 得
\[
 \int_0^{1/3}\int_u^{(1-u)/2}\frac{64v}{1-u-v}\,dv\,du
 \le64(5/18)(\log2-1/2)<3.45 .
\]
因此由 (2)、(4) 和 Cauchy，
\[
 A'\le s'+\sqrt{9.5\cdot236\cdot.000101}+o(1)< s'+.476+o(1).
\]
结合 $G_N+A_2+A_3>3.7931$ 得
\[
 G_N\ge 3.7931-.16-(3.128-.04)-.476+o(1)
      =.0691+o(1)>.06 .
\]
这里的 $1.0001$ 是**仍需证明的二点常数**，没有用到四素数上筛可以提供这种常数的假设。

## 6　实际做到的上界及剩余困难

不假定 (2) 时可证 $T_N\ll S^2 C_N$。固定 $w=1$ 的 $b$，若 $(b,N)>1$ 则 $M_b=0$。否则 $a,N-ab$ 同为真素数要避开 $p\le X^{1/100}$ 的根。根数为 $\nu(p)=1$ 当 $p\mid Nb$，其余为 2，尤其 $2\mid N$。普通 Selberg 平方上筛给
\[
 \#\{a\in\mathcal P_b:N-ab\text{ 素}\}
 \ll X\mathfrak S_{Nb}/\log^2 X .
\]
简核常数依赖。对这些小素数置 $g(p)=\nu(p)/p,\ h(p)=g(p)/(1-g(p))$，平方自由乘法延拓。半径 $R=X^{1/4}$。$G=\sum_{d\le R} h(d)$ 限平方自由及小素因子，至少为完整乘积的一半，因为该乘积概率模型下 $\mathbb E\log d\le(.02+o(1))\log X$。取 $\sum_{d:\,r\mid d}g(d)\lambda_d=\mu(r)h(r)/G$，故 $\lambda_1=1,\ |\lambda_d|\le\prod_{p\mid d}(1-g(p))^{-1}\ll\log^2 X$。对角化给主项至多 $X/G$，余类取整误差至多 $O(R^2\log^{O(1)} X)$，用 $\nu([d,e])\le\tau(d)\tau(e)$。Euler 积及 Mertens 给 $1/G\ll\mathfrak S_{Nb}/\log^2 X$。因 $b$ 无 $\le N^{.0002}$ 的素因子，$\mathfrak S_{Nb}=(1+o(1))S$ 一致。故 $M_b\ll SK_b/u$。由 $u\ge.001$ 与 (3) 得所称有界倍数。

这是与所需上界同阶的估计，常数不足。固定 $b$ 后，这一筛法控制单列最大可能质量，无法证明真列相对均值平方的超额仅有万分之一。反之，若存在无穷多 $G_N\le.06$，这些偶数上 (2) 必失败。下一步真正需要处理的是有界粗列上 $a\ne a'$ 的加权关联偏大能否发生，不能单凭去重、宽主弧删除或平方和非负排除。
