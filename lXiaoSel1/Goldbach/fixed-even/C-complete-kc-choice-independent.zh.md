# C　窄窗门槛与乘积矩形四点检验独审

**结论**　按项目 Dirichlet GRH 及下列既有输入，[窄窗稿](C-complete-kc-shift-threshold.zh.md) (1)–(6) 通过纸审。[四点稿](C-complete-kc-choice.zh.md) 的 (*) 足以推出两、三因子加权质量的渐近式，继而给每个充分大偶数 \(G_N>.665\)。**本次只证明充分性。(*) 仍未证。** 窄窗结论没有提供该四点和的估计。两条路线的第一轴、区间和 \(y\) 各自按原稿取值，不可相互换用。

| 固定对象 | SHA-256 |
|---|---|
| [窄窗稿](C-complete-kc-shift-threshold.zh.md) | C2AF76C2015D5AA4D19B2CB5F58B7860D7D5A45172FAA710E395E27E7A6A385F |
| [四点稿](C-complete-kc-choice.zh.md) | 5470455F3A577494C34E1D18F43F63EB0824E2E88EB301358608F76CE586201C |
| [共用平移独审](C-complete-kc-shift-gram-independent.zh.md) | 91F5B5AE4DABAF3D4C3898D51201DD1F652521F36C65911D2E2323EF6E10CE1C |
| [短区间稿](C-step-log-square.zh.md) | E4214E705F3B665E2D7C1E3150797468BD012F6627738B8D8D75FFB7B62C03E9 |
| [短区间独审](C-step-log-square-independent.zh.md) | CD064F726F55055BA5989EAF5B64ECF51661791D161EC9E461218AAC67528EDB |
| [两、三因子判据](C-two-three-only.zh.md) | 9450238991C593FBE453B8926C90DBA310965A810287783AAF1E169624A0790C |
| [判据复核](C-positive-finite-review.zh.md) | 5E771CF7B8C4463B3F664550D33ECF854350677BE1A56D3BE53576732EB256EB |
| [乘积换元](C-conditioned-rows.zh.md) | 483C9003100629EC1A466629B92702013FF0E6AE8E3415F92B591946C27591DE |
| 本轮分工 | 44EEA68DF099C23D162DD49C1DF697FA7ABDDA0742AAA5DD6ED1B32FAF4A3A74 |

## 一　四点总和如何给出有号盒估计

本节 \(I=[N/4,3N/4]\)，\(H_I=N/2\)，\(L=\log N\)，\(y=e^{\sqrt L}\)，\(U_*=H_I\mathfrak S_N/L^2\)。令 \(R=R_A\) 为原稿中**整个整数矩形**上的实矩阵，支撑外先置零。记
\[
T_A=\operatorname{tr}((RR^*)^2)=\sum_{a,a'}\left(\sum_b R(a,b)R(a',b)\right)^2 ,
\]
记 \(F_A\) 为 (*) 中这一档只取 \(a\ne a',\ b\ne b'\) 的部分。直接容斥，补回量为
\[
D_A=T_A-F_A
=\sum_a\left(\sum_b R(a,b)^2\right)^2+
\sum_b\left(\sum_a R(a,b)^2\right)^2-
\sum_{a,b}R(a,b)^4\ge0.
\]
行列数为 \(O(A),O(N/A)\)，\(\sup|R|\ll L\)。于是
\[
\sum_A D_A\ll L^4\sum_A (N^2/A+NA)
\ll L^5N^{2-.0009}=o(\mathfrak S_N^4N^2/L^3).
\]
这里 \(A=2^j,\ N^{.0009}\le A\le\sqrt N\)，偶数的奇异级数有绝对正常数下界。因此 (*) 与 \(\sum_A T_A=o(\mathfrak S_N^4N^2/L^3)\) 等价。即使不同档的 \(F_A\) 有不同符号，\(\sum_A|F_A|\le\sum_A(T_A+D_A)\)，不能靠跨档相消掩盖大档。

在 \(\log p_i/L\) 坐标中先固定一个带标号的盒，所有因子 \(p_i>N^{.00095}\)。取 \(a=p_1\le\sqrt N\)，\(b=\prod_{i=2}^mp_i,\ m=2,3\)。由 \(N-ab\in I\) 等价于 \(ab\in I\)，有 \(N/(8A)\le b\le3N/(4A)\)。每个所需的 \(a\) 在唯一一档，且 \(A>a/2>N^{.0009}\) 对充分大 \(N\) 成立。首轴指示列记作 \(u_A\)，第二轴各 \(b\) 的带标号分解数记作 \(v_A\)。先不加入跨轴排序和最小坐标等非矩形条件。

单个素数轴由素数定理给 \(\|u_A\|_2^2\ll A/L\)，\(m=2\) 时 \(\|v_A\|_2^2\ll N/(AL)\)。\(m=3\) 时，对每枚 \(p>N^{.00095}\)，若另一枚的上限 \(3N/(4Ap)\) 低于 \(N^{.00095}\) 则无项，否则计数 \(\ll N/(ApL)\)。Mertens 给 \(\sum_{N^{.00095}<p\le N}1/p=O(1)\)。又 \(v_A(b)\le2\)，故平方和亦 \(\ll N/(AL)\)。这些界对外包盒仍成立。

对这一个盒的有号误差，取 \(c_A=\|u_A\|_2\|v_A\|_2\)。谱范数的四次方不超过 \(T_A\)，从而加权 Hölder 给
\[
\begin{aligned}
\left|\sum_A \langle u_A,R_Av_A\rangle\right|
&\le\sum_A c_A T_A^{1/4}\\
&\le\left(\sum_A c_A^{4/3}\right)^{3/4}
       \left(\sum_A T_A\right)^{1/4}\\
&\ll \frac{\sqrt N}{L}L^{3/4}
     \,o\!\left(\frac{\mathfrak S_N\sqrt N}{L^{3/4}}\right)
=o(\mathfrak S_NN/L).
\end{aligned}
\]
这一步没有令 \(R_A\) 吸收随 \((a,b)\) 任意改变的权，也没有把 (*) 限制到素数子矩形。恰是完整矩形的非负四阶迹允许在两轴各取所需向量。\(O\) 代替 (*) 中的 \(o\) 会留下未知常数，不能据此得出同一渐近结论。

## 二　粗数主项、排序和去权

固定第二轴的 \(b\)。首轴的素数、盒面、倍长段、\(\sqrt N\) 上限以及 \(ab\in I\) 合在一起只给素数 \(a\) 一个区间 \(J_b\subset[A,2A)\)。每个 \(p\le y\) 均不整除 \(b\) 或 \(a\)。若 \(p\mid N\) 则 \(N-ab\not\equiv0\bmod p\)，其余 \(p\) 排除 \(a\equiv N\bar b\bmod p\) 这一个单位类。特别 \(2\mid N\)，没有模 2 的矛盾。

对这些禁止条件作相邻奇偶阶容斥，阶数取 \(k\asymp_E\log L\) 且常数足够大。截断模数至多 \(y^{k+1}=N^{o(1)}\)，不同模数的个数也不超过此数。模 \(d\) 的主项是 \(\operatorname{Li}(J_b)/\varphi(d)\)，其中 \(\operatorname{Li}(J_b)=\int_{J_b}dt/\log t\)。由项目全特征前缀、去素数幂及分部求和，单个单位类误差 \(\ll\sqrt A\log^2(2dA)\)。端点可任意开闭。由
\[
\frac{\big(\sum_{2<p\le y}1/(p-1)\big)^{k+1}}{(k+1)!}
\le\left(\frac{O(\log L)}{k+1}\right)^{k+1}
\]
可取得任意预定对数幂误差，包括乘 \(V_y^{-1}\ll\sqrt L\) 的成本。令
\[
S_y=V_y^{-1}\prod_{\substack{p\le y\\p\nmid N}}(1-1/(p-1)).
\]
每个 \(b\) 的粗数加权计数为 \(S_y\operatorname{Li}(J_b)+O_E(AL^{-E}+\sqrt A\,N^{o(1)})\)。\(S_y\) 对 \(p\mid N\) 的因子为 \(p/(p-1)\)，对其余 \(p\) 的因子为 \(p(p-2)/(p-1)^2\)。大于 \(y\) 的因子总对数误差 \(O(L/y)\)，故 \(S_y=(1+o(1))\mathfrak S_N\)。用上一节第二轴的总重 \(O(N/(AL))\) 并对各档求和，误差至多
\[
O_E(NL^{-E})+N^{1-.00045+o(1)}=o(\mathfrak S_N N/L)
\]
只需固定 \(E>1\)。把 \(\operatorname{Li}(J_b)\) 换回该区间素数数目可用同样估计。

于是对每个固定盒，真素数对数权的总量等于 \(\mathfrak S_N\) 乘对应素因子元组数，加上 \(o(\mathfrak S_N N/L)\)。由[乘积换元 §3](C-conditioned-rows.zh.md)，写 \(x=\prod_i p_i,\ t_i=\log p_i/\log x\)，连续模型为
\[
\prod_i\frac{dp_i}{\log p_i}
=\frac{dx}{\log x}\frac{dt_1\cdots dt_{m-1}}{\prod_i t_i},
\qquad \sum_i t_i=1 .
\]
也可逐轴用素数定理替成积分，因每个固定其余因子后的合法区间都在 \(p_i>N^{.00095}\)，且上端 \(\ll N/\prod_{j\ne i}p_j\)，其余素因子倒数和有界。外包盒按带标号计，模型此时也按带标号积分。

排序从小到大，故真正首因子不超过 \(\sqrt x<\sqrt N\)。取网格宽 \(\delta\) 先固定再趋零。对 \(x\in I\) 有 \(\log p_i/L=t_i+O(1/L)\)，可使所有待用盒的坐标下界严格大于 .00095。最小坐标 .001、相邻坐标相等、首坐标 \(1/2\) 和各固定网格面，在此截断单纯形上都是零测集。与边界相交的盒按带标号全取，重复计数至多 \(3!\)，其中也包括相同素因子。其模型总质量随 \(\delta\downarrow0\) 趋零。**先用非负的真素数权和非负的粗数权分别作内外夹逼**，有号差本身不能按集合包含夹逼。内部盒顺序严格、分解唯一，平方自由自动成立。\(c_2,c_3\) 在有序闭域非负且连续，特别 \(1-2t_3=t_1+t_2-t_3\le t_1\) 保证 \(c_3\) 非负。可用各盒上下确界夹住它们，先让 \(N\to\infty\)，再细化固定网格。没有要求 (*) 对随 \(N\) 变细的全体盒给统一相对误差。

真素数 \(N-x\) 在 \(I\) 内，对数权除以 \(L\) 后为 \(1+O(1/L)\)。所以除以 \(U_*\) 后恰得 \(A_m=s_m+o(1)\)。由[判据及其数值复核](C-positive-finite-review.zh.md)的
\[
G_N+A_2+A_3>3.7931,\qquad s_2+s_3\le 2+4\log2-\pi^2/6<3.128
\]
可推出充分大时 \(G_N>.665\)，因为 \(3.7931-3.128=.6651\)。这一消费使用判据自身的已核输入和项目单位类前缀，没有再把窄窗结论当作额外假设。

## 三　四点式的反例检查与限制

重复行、重复列已在第一节付清。即使行列各异，仍可能发生 \(ab=a'b'\) 或 \(ab'=a'b\)。固定相等的乘积后按除数个数计，跨档总量至多 \(O(L^5\sum_{n\le N}\tau(n)^2)=N^{1+o(1)}\)，不构成明显反例。某个 \(p>y\) 同时整除 \(N\) 和任一因子的行列，按倍数比例及取整估计，在全部矩形中的占比至多 \(O(L/y+L N^{-.0009})\)，乘回四点的 \(O(L^4)\) 和档数也足够小。

另一方面，不能只凭有界、行列和小或支撑条件推出 (*)。例如在同一矩形上把 \(R_A\) 改成 \(1_I(N-ab)(-1)^{a+b}\)，按行或列求和均有界，但每个完整四角的乘积为 1。在 \(A\le a,a'\le1.1A,\ .3N/A\le b,b'\le .4N/A\) 内已有 \(\gg N^2\) 个不同四角。这个对照只反驳删除算术结构的版本，没有给出真实 \(R_A\) 的反例。固定偶数下异行异列的真实四点抵消仍是完整的开放输入。

## 四　窄窗的归一、总量与稀疏端

本节改用窄窗稿的 \(I=[N/3,2N/3]\)，\(X=N/3\) 为实长度，\(s=|b-a|W,\ \kappa=s/\varphi(s),\ H=bWK,\ \gamma=K\kappa/L\)，且 \(1\le K\le L^4,\ a\ne b,\ .9\le a/b\le1.1,\ (ab,W)=1\)。这里 \(y=e^{L^\eta},\ \beta<\eta<1-\beta\)。记 \(n=h+a(m-h)/b\)。原稿第 25 行若 \(g\) 为复列，准确表达为 \(\sum_m(Y-Z)(m)g(m)=\sqrt{b/a}\,\mathcal B_{a,b}(P-U,\bar g)\)，该处的 \(\mathcal B\) 取新 \(H\) 并把第一轴定义在较大区间。实权无此区别。不能把长平移稿的误差直接带到新 \(H\)。

固定 \(h\) 后，\(n\) 在长 \((a/b)X\) 的实区间的 \(h\bmod a\) 类中。非单位类的 \(P,U\) 均为零，因 \(a\le M<y\) 且 \(n\asymp N\)。单位类用项目素数前缀和[平移独审 §2](C-complete-kc-shift-gram-independent.zh.md)的粗数截断，主量各为 \(aX/(b\varphi(a))\)，绝对误差 \(O_C(Ne^{-C L^\beta})\)。总共有 \(O(bK)\) 个 \(h\)，预先增加 \(C\) 即可。对 \(W\mid h,\ (a,h)=1\) 作 Möbius 反演，任意一致有界变差权 \(\xi\) 的总量为 \(bK(\varphi(a)/a)\int\xi+O(\tau(a))\)。可比性与互素迫使 \(a,b>L/10\)，且 \(a/\varphi(a)=1+o(1)\)。由 \(\tau(a)\le2\sqrt a\) 得窄窗稿 (4)。同算区间指示函数得真素数原子总数 \(O(NK/L)\)。

当 \(\gamma\) 有界，逐原子截顶有
\[
\min\!\left(\sum_i y_i,\kappa\right)\le\sum_i\min(y_i,\kappa)
\quad(y_i\ge0).
\]
每个真素数原子把 \(\min(w\log n,\kappa K)\) 换成 \((\log n)\min(w,\gamma)\) 的损失 \(O(1)\)。除 \(K\) 后总损 \(O(N/L)\)。故 \(\sum_m\min(Y,C_s)\le X\int\min(w,\gamma)+o(X)\)。分别从两边总量减去此重叠即得正部、负部各自的下极限，再相加得 (1)。\(\gamma\to0\) 时总量也给反向界。

在 \(\sum Y^2\) 中同 \(h\) 项为 \((1+o(1))X(L/K)\int w^2\)。异 \(h\) 时 \(h'=h+bWj,\ n'=n+\sigma sj,\ 0<|j|\le K\)。固定 \(n\) 后 \(h\) 在模 \(aW\) 的一个类中，故至多 \(O(K)\) 项。对 \(d=\sigma sj\) 用两线性式上筛。为核对分母，写 \(g(p)=\nu_p/p,\ h_0(p)=g(p)/(1-g(p))\)，在平方自由数上乘法延拓，\(R=N^{1/20}\)，\(G=\sum_{r\le R}\mu^2(r)h_0(r)\)。取支撑在平方自由数的权满足
\[
\sum_{r\mid k,\ k\le R}g(k)\lambda_k=\mu(r)h_0(r)/G.
\]
反演给 \(\lambda_1=1,\ |\lambda_k|\le\prod_{p\mid k}(1-g(p))^{-1}\ll L^2\)。由 \(g([i,j])=g(i)g(j)\sum_{r\mid(i,j)}1/h_0(r)\) 得主二次式为 \(1/G\)。余类取整误差总计 \(\ll R^2L^{O(1)}\)，因为 \(\nu([i,j])\le\tau(i)\tau(j)\)。\(d\) 为偶数使 \(g(2)<1\)。限 \(p\le R^{1/10}\) 的 Euler 积中 \(\log r\) 的平均至多 \((.2+o(1))\log R\)，故至少一半积质量在 \(r\le R\)。这给 \(G\gg L^2/\mathfrak S_{|d|}\)。带回两个对数权得 \(O(N\mathfrak S_{|d|})\)。

因 \(s\) 含全部 \(p\le L/10\)，而 \(j\le L^4\) 在此范围外仅有有界枚素因子，\(\mathfrak S_{|sj|}/\kappa=1+O(1/L)\)，即 (5)。于是异 \(h\) 总费 \(O(N\kappa)\)。中心化另费 \(O(N\kappa)\)，和对角相比为 \(O(\gamma)\)。这给常数中心的 (2)。

## 五　粗数中心和长端估计

对 \(Z^2\) 的同 \(h\) 项，用 \(U^2=V^{-1}U\) 得 \(O(NL^\eta/K)\)。对异 \(h\) 部分，非负性允许把 \(n\) 放至 \(I_*=(a/b)I+[-2sK,2sK]\)，把 \(h\) 放至模 \(aW\) 的全类。带权 \(h\) 总量为 \((bK/a)B_j+O_w(1)\)，其中 \(B_j=\int w(u)w(u+j/K)\,du,\ \sum_j B_j=K+O_w(1)\)。小素数截断对 \(n,n+\sigma sj\) 禁止 \(0,-\sigma sj\)，给主量 \(|I_*|\mathfrak S_{|sj|}\) 和任意固定精度的 \(O_C(Ne^{-C L^\beta})\)。因 \(|I_*|=(a/b)X+O(sK)\)，且 \(sK=N^{.1+o(1)}\)，乘回 \(K^{-2}\) 并求和得到
\[
\sum Z^2\le X\kappa+O_w(N(L^\eta/K+\kappa/K+\kappa/L)).
\]
两列 \(Y,Z\) 仅支撑于 \((m,s)=1\)，所以 \(\sum Z C_s=\kappa\sum Z\)。结合 (4) 和 \(\kappa\ll\log L\)，得 (6)。当 \(\gamma\to0\)，(6) 为 \(o(NL/K)\)，用二范数三角不等式转移 (2)。正部支撑 \(\#\{Y>0\}\ll NK/L\) 配合上式给 \(\sum_{Y>0}Z\ll N\sqrt{\gamma+L^{\eta-1}}=o(N)\)，故同样饱和。若 \(\gamma\to c>0\)，用单位类数 \(O(N/\kappa)\) 及 (6) 得 \(\sum|Z-C_s|=o(N)\)，转移 (1)。

最后核对 (3)。由 \(h\equiv m\bmod b,\ W\mid h\)，可以写 \(n=m+(a-b)z,\ z\equiv\bar b m\bmod W\)。故 \(r(m)=(1+(a-b)\bar b)m\bmod s\) 是乘单位的置换，且 \(h/H=\sigma(n-(a/b)m)/(sK)\)。令 \(\Delta=sK\)。[短区间稿 (2)](C-step-log-square.zh.md) 的 \(1/100\le\Delta\le N/500,\ s\le N/8\) 均满足。对 \(\Delta E_r'\) 的核 \(-\xi'\) 可取一个积分为 1 的非负光滑核在其支撑上严格为正，再用足够大的常数倍盖住 \(|\xi'|\)。由 \(\int\xi'=0\)，两归一化非负核的主项相消。因此积分上界对函数和该导数均为 \(O_w(N\Delta L^2)\)。

固定 \(m\bmod s\) 的取样间距为 \(as/b\ge.9s\)，居中的长 \(s/2\) 区间互不交且在积分范围内。不同类由置换分给不同 \(E_r\)。逐段用微积分和 Cauchy 后求和，费用
\[
\ll K^{-2} N\Delta L^2(s^{-1}+s/\Delta^2)\ll NL^2/K .
\]
由单位类支撑和 (6)，归一绝对误差至多常数倍
\[
\frac{L}{\sqrt{\kappa K}}+
\sqrt{\frac{L^\eta}{\kappa K}+\frac1L}
\ll\frac{L}{\sqrt{\kappa K}}+L^{-1/2}.
\]
所以对**每个固定归一窗口都要求**最坏权误差 \(o(1)\) 时，\(\gamma\to\infty\) 必要。若有有限聚点 \(c\)，可固定一个峰高超过 \(c\) 的窗口使 (1) 右端为正。对一个事先锁定、峰值不超过 \(c\) 的窗口，(1) 本身没有这一推论。\(\gamma/L\to\infty\) 足够。该下界涉及任选检验权，不强制反射真素数权达到最坏值。

## 六　有限核对

独立用有理数核验上筛的主二次式，取 \(R=40,\ |d|=2,6,30,420\)，26 个平方自由索引下均得 \(1/G\)。第一次试算中空乘积为整数，除法落入浮点后精确等式断言失败，统一使用有理数单位元后逐项一致。另在 \(N=240,480,960\) 的 11 个小矩形以整数权 \(1_I(n)(64\,1_{\mathbb P}(n)-35\,1_{(n,210)=1})\) 测试 \(n=N-ab\)，四重枚举与迹减去补回量完全一致，带分解重数的两轴也满足四次方范数不等式。此处只验线性代数和重数，未用小例推测 (*) 的渐近真值。未编译 Lean，未外发。
