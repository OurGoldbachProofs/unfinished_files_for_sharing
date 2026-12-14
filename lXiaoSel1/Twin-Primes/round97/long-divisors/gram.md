# R97 LD48 · 真条件 Gram 的指数权与两阶收集矩

**范围。** 固定 \(h=\pm2\) 之一。取 [LD47 §1](conditional-coupon.md) 的整数 t、\(\epsilon,\delta,\beta_t,s_t,T_t,a_t,Y_t\)，记 \(u_t=a_t=(T_t-\beta_t)/s_t\)。在 [R97m](../lead/moment.md) 低角等式上加一个归一精确、可在**逐 t 正部**意义下使用的算子余项。无正孪生下界。不把正定性容许的反测当成整数表。独立于 LD45–46 的 W 上界。

## 1. 结论及混合项

令 \(L=\log X,\ H=\mathfrak S X/L^2\) 同前。令 \(V_N\) 为区间 \([0,1]\) 上次数 \(\le N\) 的复多项式。下用共轭线性在第一腿。写
\[
 \begin{split}
  D_m g&=\sum_{d\mid m}\mu(d)\int_{\log_m d}^1 g(x)\,dx,\quad
       \mathcal B_t(g,l)=\frac{s_t\phi(t)}{H}
     \sum_{Y_t<m\le2Y_t}1_{\mathbb P}(tm+h)\overline{D_m g}D_m l,\\
 E_t(g,l)&=\mathcal B_t(g,l)-\langle g,l\rangle,\qquad
 \|g\|_\lambda^2=\int_0^1|g(x)|^2e^{2\lambda x}dx .
 \end{split}
\]
对每个固定 \(N\ge1,\ M>0\)，有
\[
 \boxed{\quad\sum_t\frac1{\phi(t)}
   \left(\sup_{\substack{0\le\lambda\le M\\g,l\in V_N\setminus\{0\}}}
       \frac{ e^{\lambda u_t}|E_t(g,l)|}{\|g\|_\lambda\|l\|_\lambda}
         -3\right)_+=o(1).\quad}                                      \tag{1}
\]
同理将两个指数范数中的 x 改为 \(1-x\)。不需对所有 t 选同一多项式或同一 \(\lambda\)，且与 LD47 单矩的帽可同时用。不声称 \(N,M\) 随 X 动或每个孤立 t 皆有相对误差界。只用 BV 可取 \(T_t=.5\)；更长的两证书沿 [Maynard I (1.3)–(1.5)](https://arxiv.org/html/2006.06572v2#S1.Thmtheorem1)。

令 \(i,j\ge1\) 固定，\(g_j(x)=j(1-x)^{j-1}\)，\(D_mg_j=C_j(m)\)。特别有
\[
 \begin{split}
 &\sum_t\frac1{\phi(t)}\left(
   \left|\mathcal B_t(g_i,g_j)-\frac{ij}{i+j-1}\right|-
   3\inf_{\lambda\ge0}e^{-\lambda u_t}\|g_i\|_\lambda\|g_j\|_\lambda
                         \right)_+=o(1),\\
 &\sum_t\frac1{\phi(t)}\left(
   \left|\mathcal B_t(g_j,g_j)-\frac{j^2}{2j-1}\right|-
   3 j^2\sqrt{\frac{\pi}{j-1}}(1-u_t/2)^{2j-2}
                         \right)_+=o(1) \quad(j\ge2).                \tag{2}
 \end{split}
\]
第一式的下确界在与 X 无关的紧区间内：\(u_t\le11/21\)，两范数可各限制到 \([.7,.8]\)。第二式取 \(\lambda=(j-1)/(1-u_t/2)\)，在 \(x=u_t/2\) 展开 \(\log(1-x)\) 至一次，二阶余 \(\le-(x-u_t/2)^2/2\)，用整条高斯积分。空标 t=1 因而给
\[
 \limsup_{X\to\infty}
 \left|\frac1H\sum_{X<m\le 2X}1_{\mathbb P}(m+h) C_j(m)^2
                  -\frac{j^2}{2j-1}\right|
     \le 3 j^2\sqrt{\pi/(j-1)}\,(3/4)^{2j-2}.                        \tag{3}
\]
也可用 (1) 取别的基、差项及奇偶组合。例：固定多项式 g，\(Jg(x)=g(1-x)\)，则 \(D_m Jg=(-1)^{\omega(m)+1}D_mg\) 在方自由行上成立；重素的总价为 \(o(1)\)（见下）。故在 \(\mathcal B_t(g_i,Jg_j)\) 有真实带奇偶的混合项，中心为 \(ij\,{\rm B}(i,j)\)，但 (1) 两范数对它并不同时集中在低角，不能把 (3) 的指数率照搬。

## 2. 只留一枚真素得统一截面上界 4

先给出所需乘积输入上界，以便在任意选行后控制非低角。对任何子族 \(\mathcal A_X\) 令
\[
 m_X=\sum_{t\in\mathcal A_X}\phi(t)^{-1},\qquad
 {\cal N}_X=\sum_{t\in\mathcal A_X}\frac{s_t}{H}
   \sum_{\substack{Y_t<m\le2Y_t\\ \mu^2(m)=1}}
      1_{\mathbb P}(tm+h)\,\delta_{\ (\log_m p:p\mid m)} .
\]
皆读对称函数。从某个子列取 \(m_X\to m_0\)；在每个固定阶 r、任意内紧非负连续对称函数 F 上，
\[
              \limsup_X {\cal N}_X(F)
                     \le 4m_0\int_{\Sigma_1}F\,d\nu_r^1 .           \tag{4}
\]
此处 F 在别阶为 0，一阶也允许；\(\nu_r^1=dy_1\cdots dy_{r-1}/(r!\prod y_i)\)，一阶为单位点。系数 4 不依赖 r 和标签余量；只要求各 r 固定后取 X 极限。

证明。按顺序标出 m 的前 \(r-1\) 枚素数，除以 \(r!\)，写 \(a=t p_1\cdots p_{r-1}\)，最后 q 仍为真素，\(X<aq\le2X\)。F 在前坐标用 \(\log_{Y_t}p_i\) 和末坐标 \(1-\sum_{i<r}\log_{Y_t}p_i\) 计算，位移一致 \(O_r(L^{-1})\)。可直接使用半径 \(C_r/L\) 的连续上包，紧支撑稍扩大，故系数与 q 无关。允许重叠只增加该非负上界。于是 a 上的系数 \(c_a\ge0\)（含 \(s_t\)、\(1/r!\)）一致有界，因为全部素因子 \(\ge X^\xi\) 对某固定 \(\xi>0\)；同理每个 aq 的重数有界。除 \(a=1\)（单独用普通 BV）外，两轴均 \(\gg X^\xi\)，可适当缩小 \(\xi\)。

记这组不要求 \(aq+h\) 为素时的总质量为 \(M_X\)。PNT 给出末素的个数
\(X/(a s_t L\,y_r)(1+o(1))\)，\(y_r\) 为上述末坐标。再按 Mertens 对前 \(r-1\) 轴取极限，按 \(Y_t\) 缩放在紧集上一致；\(1/t=(1+o(1))/\phi(t)\) 一致。故
\(M_X=(X/L)(m_X\int F\,d\nu_r^1+o(1))\)。
对任何固定 \(\gamma<1/2\) 和 \(A>0\)，有
\[
 \sum_{\substack{d\le X^\gamma\\d\ {\rm odd}}}
 \left|\sum_{X<aq\le 2X,\ aq\equiv-h\ (d)} c_a1_{\mathbb P}(q)
             - M_X/\phi(d)\right| \ll_A X L^{-A}.                 \tag{5}
\]
给细节。主特征应排除 \((aq,d)>1\)，但出现交集必由 \(p\ge X^\xi\) 引起，每个 aq 只有有界个素因子，\(\sum_{p\mid d,\ d\le X}1/\phi(d)\ll L/(p-1)\)，故总差省幂。其余按倍率 \(1+L^{-B}\) 将双曲窗切成 \(L^{O(B)}\) 矩形。仅内部矩形使用字符；两条边带总损由整数个数、每个 aq 重数有界得 \(O(XL^{1-B}+X^\gamma)\)，先固定 \(B>A+5\)。

矩形两轴在 \(A_0,Q_0\) 倍长段，\(A_0Q_0\asymp X\)。对 \(d=br\) 按导子 r（本段临时字母）分类，\(1/\phi(br)\le1/(\phi(b)\phi(r))\)。固定 b，两轴只附加与 b 互素的条件。在 \(1<r\le L^{B'}\) 用 q 的 Siegel–Walfisz，互素排除最多 \(O_\xi(1)\) 枚素，用任意多对数次节省；\(B'\) 随 B 取充分大。其余 \(r\asymp R\)，Cauchy 与标准乘性大筛给每 b（未乘 \(1/\phi(b)\)）至多
\[
 \ll\frac{L}{R}\sqrt{(A_0+R^2)(Q_0+R^2)A_0 Q_0}
  \ll L\left(X/R+ X^{1-\xi/2}+X^{1/2}R\right).
\]
可参 [Granville–Shao §5 的同一大筛步骤](https://arxiv.org/pdf/1706.05710#page=13)；此处只是原始特征大筛，两个序列分别有界，q 也不必带对数。对 b 的倒数费用 \(O(L)\)，因 \(R\le X^\gamma\)，可付所有格数。最后边界的主项同样按整数个数及调和费，得 (5)。

对真 \(aq+h\) 素的指标，用
\(\left(\sum_{d\mid aq+h,\ d\ {\rm odd}}\mu(d)(1-\log_X d/\eta)_+\right)^2\)
作上包，其中 \(\eta<1/4,\ 2\eta<\gamma\)。展开后同一模至多 \(\tau^2\) 重，(5) 配单模粗界 \(O(X\tau(d)/d)\) 和固定除数矩即可 Cauchy 吸收。主项由 [R97m §4](../lead/moment.md) 的无标乘积模型恰为
\(M_X(\mathfrak S/(\eta L)+o(1/L))\)，注意这里取**奇**模且 shift 换为 \(-h\)。除 H 再令 \(\eta\uparrow1/4\)，即 (4)。

## 3. 从整数抽出保低角和反射的同一算子

在 §2 的子列上再抽子列，使每阶的内紧测试都收敛。由 (4) 和局部弱紧性，极限为 \(b(y)d\nu^1\)，\(0\le b\le4m_0\)。取 (4) 中归一总量 1 的算子（见 [LD47 §3](conditional-coupon.md) 或 [R97m §3](../lead/moment.md)）
\[
 D_y g=\sum_{A\subseteq[r]}(-1)^{|A|}\int_{y_A}^1g(v)dv,\qquad
           K=D^*bD,\quad 0\le K\le4m_0 I,\qquad JK=KJ .             \tag{6}
\]
对多项式 g,l 有
\[
              \sum_{t\in\mathcal A_X}\frac{\mathcal B_t(g,l)}{\phi(t)}
                             \ \longrightarrow\ \langle g,K l\rangle .    \tag{7}
\]
实际上 \(D_mg\) 在 \(\omega(m)>\deg g+1\) 时由有限差分消失。固定阶小坐标配对给 \(|D_mg|\ll_g\log_{Y_t}P^-(m)\)。与 [LD47 (3)](conditional-coupon.md) 同法，留最大一次素为 q，重复积 \(m/\mathrm{rad}(m)>Y_t^{.1}\) 先按整数付。若最小 p 的 \(v=\log_{Y_t}p\) 足小，则 q 与 p 不同；两根上筛后每阶 r 的这份平方损失，乘 \(\phi(t)s_t/H\) 后为
\[
 \ll_{g,r}\sum_{p\le Y_t^\zeta}\frac{v^2}{p}(1+\log(1/v))^{r}
           +o(1)\ll_{g,r}\zeta^2(1+|\log\zeta|)^r+o(1).
\]
用的是其余素均不小于 p，附幂由几何级数，一次素轴外新增局部因子 \(\prod_{p\mid t}(p-1)/(p-2)=1+o(1)\)。大于该小端的平方因子按整数计均可略。特别对给定有限维多项式空间，\(\mathcal B_t\) 有与 t 无关的范数界（紧段留 q 后其余倒数和有界），后用以取网。

现改用阶跃函数 g,l，并在整数侧改用
\[
      D_{m,t}^{X}g=\sum_{d\mid m}\mu(d)
        \int_{\min(1,\log_{Y_t}d)}^1g(v)dv .
\]
则 (7) 仍成立，右侧不变。为明确这里的跨阶费用：每条腿为有限个基于 \(Y_t\) 的一次斜坡之和。[R97m §§1–2](../lead/moment.md) 的真有号平方**绝对**阶尾在这里仍可用。将其中 X 换为 \(Y_t\)，q 的上筛换成 \(q,tMq+h\)（此处 \(m=Mq\)），仍为 \(O(r^3Y_t/(M\log^2 Y_t))\)，与 LD47 一样。此后恒以 \(\log_{Y_t}\) 计相位，原二频乘积的 Euler 核、\(1+T/\log Y_t\) 以及频尾均无改动，得任意固定 \(1<\rho<3/2\)
\[
 \frac{\phi(t)s_t}H\sum_{Y_t<m\le2Y_t}
          1_{\mathbb P}(tm+h)\rho^{\omega(m)} |D_{m,t}^Xg|^2\ll_{g,\rho}1 .
\]
端点为 1 的斜坡亦同（傅里叶帐篷宽度仅须固定正数）。固定阶时再按前段配对及整数计数；在内紧方自由段 \(\log_{Y_t}\) 与 \(\log_m\) 位移为 \(O(1/L)\)，故得 (7)。这里不用对每行中每个 m 任意改斜坡。

若所选 t 全有 \(u_t\ge u>0\)，则
\[
 E=K-m_0I,\quad \|E\|\le3m_0,\qquad
           1_{[0,A]} E\,1_{[0,B]}=0\quad(A+B\le u).                \tag{8}
\]
最后的乘法算子等式先对 \(A+B<u\) 的阶跃函数证。用 \(D_{m,t}^X\) 展开，模数 \(q=t[d,e]\le X^{\beta_t+s_t(A+B)}\)（方括号指 lcm），与 \(T_t\) 有固定余量，偶 q 不计。除原 BV 档外，用 LD47 §2 完全相同的两个 Maynard 分法，把那里的余因子 d 换成 \([d,e]\)。模数重数 \(\le\tau(q)^3\)，Cauchy 与 (5) 后的步骤一样。模型中
\(1/\phi(t[d,e])\) 可分开，因若不互素则公共素因子 \(\ge X^\epsilon\)，排除费为 \(O_\epsilon(X^{-\epsilon}L^{O(1)})\)；详见 [R97m §4](../lead/moment.md)。余下的双腿主项用该节 (5) 的模型计算，原变量 \(v=\log_X d\) 下两导数为 \(-g(v/s_t)/s_t,-l(v/s_t)/s_t\)，故主项内积多 \(1/s_t\)，恰被本稿 \(\mathcal B_t\) 的 \(s_t\) 抵消。于是 (7) 的右侧等于 \(m_0\langle g,l\rangle\)。密度及截短支撑再令其恢复，给 (8) 含等号。至此，低角和完整多项式都由**同一**抽出子列和同一个 K 实现。

## 4. 收缩作用及逐行总变差

记 \(M_\lambda g(x)=e^{-\lambda x}g(x)\)。由 (8)，
\[
       \| M_\lambda E M_\lambda\|\le e^{-\lambda u}\|E\|
                         \qquad(\lambda\ge0).                       \tag{9}
\]
为免假设 E 有函数核，取等长小区间投影 \(P_i\)，右端 \(x_i\)。块 \(P_i E P_j\) 在 \(x_i+x_j\le u\) 时为零。在其余块上乘
\(e^{\lambda u}e^{-\lambda x_i}e^{-\lambda x_j}
 =e^{-\lambda|x_i-(u-x_j)|}\)
不增算子范数：该核为 \(e^{it x_i}e^{-it(u-x_j)}\) 对 Cauchy 概率密度 \(\lambda/(\pi(\lambda^2+t^2))\) 的平均（零参取零点质量）。即在左右各乘一个分块酉算子再平均。分块乘子按算子范数收敛即得 (9)。它还给任意多列的指数权交叉测试，不损所取列数。反射版来自 \(JK=KJ\)。

若 (1) 失败，取 \(\|g\|_0=\|l\|_0=1\)。由 §3 逐 t 一致有界及 \(\sum_t1/\phi(t)\ll_\epsilon1\)，在某子列有总 \(1/\phi\) 质量不趋零的行，其式中比数 \(>3+\eta\)，其中 \(\eta>0\) 固定。对 g,l、\(\lambda\in[0,M]\)、复数转正相位及 \(u_t\in[\delta,11/21]\) 取有限细网，u 舍向下；连续性统一，故可选**共同** g、l、\(\lambda\ge0\)、\(u>0\)及相位 \(|\xi|=1\)，在一个 \(m_X\to m_0>0\) 的子族上
\[
     \Re(\xi E_t(g,l))>(3+\eta/2)e^{-\lambda u}
                           \|g\|_\lambda\|l\|_\lambda,\qquad u_t\ge u .
\]
由 (7) 累加取极限，与 (8)–(9) 矛盾，因为 \(M_\lambda^{-1}g\) 的范数恰为 \(\|g\|_\lambda\)。这证明 (1)，不需要将任意实标签 t 的条件极限逐点与整数 t 匹配。

## 5. 为什么只读传播区时不能继续压指数

在空标 \(u=1/2\) 上，令 U 分别在两个半区间内反射，即
\(x\mapsto 1/2-x\) 或 \(3/2-x\)，取 \(K=I-U\)。则 \(0\le K\le2I,\ K1=0,\ KJ=JK\)，满足 (8) 的支撑（块边界为零测）；同时
\[
 |\langle g_j,(K-I)g_j\rangle|
 \ge j^2\int_0^{1/2}
   \left((3/4)^2-(x-1/4)^2\right)^{j-1}dx
 \gg j^{3/2}(3/4)^{2j-2}
\]
（取 \(|x-1/4|\le1/(8\sqrt j)\)）。所以仅据 (6) 的范数、反射及 (8) 的传播区，(3) 的阶不能再改。**这个 U 不是形状反例**，例如尚未施加 \(D^*bD\) 的密度表示；[LD47](conditional-coupon.md) 的实际形状反测才有该表示，且其所有低角扩至 .533，故 (1)–(3) 的极限算子约束也全部兼容。不能由此推出真实误差达到该阶。

同目录 `py -3 -B gram48.py` 验有限 Gram、导数幂与分块压缩；它不以小样本推断数论极限。
