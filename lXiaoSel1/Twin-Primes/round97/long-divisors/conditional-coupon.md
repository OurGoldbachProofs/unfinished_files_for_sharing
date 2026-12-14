# R97 LD47 · 逐个真标的全收集矩、截面 Gram 与同表零素点

**结论。** 固定 \(h=2\) 或 \(-2\) 分别成立。第一部分给出真 \(tm+h\) 素数下的广义 Mangoldt 逐标总误差，粗标可任意选，适配 [Maynard I, Thm 1.1](https://arxiv.org/html/2006.06572v2#S1.Thmtheorem1) 或只取 BV。第二部分证明：即便附加**对每个标形状**的低侧 Gram 等式、反射对称、正性、素分支和 [R97ℓ](../lead/annulus.md) 的截阶比较，单凭下述条件全收集矩误差仍不能迫出正双素。反测只说连续形状数据，不说整数上的一切逐素标签。沿 [LD14](../../round90/long-divisors/linear.md)、[LD16](../../round91/long-divisors/coupon.md)、[R91r-B](../../round91/repository/cycle-barrier.md)、[R91r-C](../../round91/repository/coupon-barrier.md)；不主张文献优先。

## 1. 按真实整数 t 逐行取绝对值

令 \(L=\log X,\ \mathfrak S=2\prod_{p>2}(1-(p-1)^{-2}),\ H=\mathfrak S X/L^2\)。取固定 \(0<\delta,\epsilon<1/2\)。允许任意一组奇数 t，无重复，均满足
\[
  \beta_t=\log_X t\le\tfrac12-\delta,\quad P^-(t)\ge X^\epsilon,
  \quad s_t=1-\beta_t,\quad Y_t=X/t,\quad
  [g]_t=\frac{s_t}{H}\sum_{Y_t<m\le2Y_t}1_{\mathbb P}(tm+h)g(m).
\]
包括 \(t=1\)，不要求 m 或 t 无平方。令
\[
 R_a(m)=\sum_{d\mid m}\mu(d)(a-\log_m d)_+,\quad
 C_j(m)=\sum_{d\mid m}\mu(d)(1-\log_m d)^j
       =j(j-1)\int_0^1(1-a)^{j-2}R_a(m)\,da\quad(j\ge2).
\]
这是 m 的 j 次全收集概率（重素给空位），而非 \(tm\) 的全收集概率。

每个 t 自选 \(1/2\le T_t\le11/21\)。下列任一证书即足：

* 取 \(T_t=1/2\)，不需 Maynard；
* 固定 \(u\mid t,\ v=\log_X u\)，取 \(T_t\le\min((1+v)/2,(4-5v)/7,(10-v)/19)\)；
* 取 \(T_t\le\min(1-\beta_t,(4+5\beta_t)/12,(10+\beta_t)/20)\)。

例如第二条在 \(v=1/21\) 可至 \(11/21\)，第三条在 \(\beta_t=.475\) 可至 .52375；窗口内逐 t 代实际值。置
\[
 a_t=(T_t-\beta_t)/s_t,\quad q_t=1-a_t=(1-T_t)/s_t.
\]
对 \(0<\sigma<3/2-\sqrt2\)，有常数 \(C=C_{\delta,\sigma}\) 使对每个固定 \(j\ge2\)
\[
 \boxed{\quad\lim_{X\to\infty}\sum_t
  \left( \left|[C_j]_t-\frac j{\varphi(t)}\right|
        -\frac{Cj^{1-\sigma}q_t^j}{\varphi(t)}\right)_+=0 .\quad}       \tag{1}
\]
没有逐个稀疏 t 的相对渐近、也不声称 j 随 X 变化。可在正部内乘任意对固定 j 有界的非负逐行权。空标 t=1 时 [LD16 (1)](../../round91/long-divisors/coupon.md) 的原价更强（无 j 幂），此处优势在大族同用。

## 2. 证明 (1)：过界处的短程振荡

有 \(\sum_t 1/\varphi(t)\ll_\epsilon1\)，由把 \(p\ge X^\epsilon\) 的局部几何级数相乘可得；每个 \(D\le2X\) 至多由 \(O_\epsilon(1)\) 个 t 写成 \(D=td\)，包括共素。对任意固定小 \(\zeta>0\) 和任意逐 t 选择 \(\zeta\le b_t\le a_t-\zeta\)，
\[
               \sum_t |[R_{b_t}]_t-1/\varphi(t)|=o(1).                 \tag{2}
\]
仅用奇 d；偶 d 使移位素数为偶，大 X 下为空。全部模 \(D=td\) 满足 \(\eta=\log_X D\le T_t-\zeta/3\)。后两条证书取 Maynard 的 \(q_1=u\) 或 \(d\)，\(q_2=D/q_1\)，写 \(w=\log_X q_1\)。三项指数为
\[
      2\eta-w,\qquad 7\eta+5w,\qquad 19\eta+w.
\]
分别代 \(w=v\) 或 \(\eta-\beta_t\)，严格低于 \(1,4,10\)，各有固定余量。按两模 dyad 上端，可用该文 (1.3)–(1.5) 的绝对值和；(1.2) 为 BV 档。以 y 为 \(tm\)，在每个共同端 \(y+h\) 求和，权的 y 导数几乎处处 \(\ll1/(yL)\)，绝对连续；先计绝对误差再积分，毋须逐模不同端的最大值。故可替成
\(dy/(\varphi(td)\log(y+h))\)，PNT 与总谐和费至多多项式对数。这里和 [LD1 §3](../../round86/long-divisors/ledger.md) 一样，固定移位作既约余类。

对每个 t，去掉 \(d\) 与 \(t\) 的共素修正、即以 \(1/\varphi(d)\) 代 \(\varphi(t)/\varphi(td)\)，绝对损失至多
\(\sum_{p\mid t}\sum_{p\mid d,\ d\le 2X}1/\varphi(d)\ll_\epsilon L X^{-\epsilon}\)，由 \(\varphi(pm)\ge(p-1)\varphi(m)\)。对 \(y\in[X,2X]\)，令 \(r=\log(y/t)=s_tL+O(1)\)，由 [LD1 (3)](../../round86/long-divisors/ledger.md)
\[
 \sum_{d\ {\rm odd}}\frac{\mu(d)}{\varphi(d)}(b_t-r^{-1}\log d)_+
       =\frac{\mathfrak S+o(1)}r
\]
一致。于是恰得 (2)，其中 \(s_t\) 为必要归一。

还需两个**无号**界，对大 X 一致于 t、\(0<a<1\) 及 \(a',b'\in[\delta/3,3/4]\)：
\[
 [|R_a|]_t\ll\frac{\min(a,1-a)^{-1/2}}{\varphi(t)},\qquad
 [|R_{a'}-R_{b'}|]_t\ll_{\delta,\sigma}
                    \frac{|a'-b'|^\sigma}{\varphi(t)} .             \tag{3}
\]
说明 [LD14 §§2–4](../../round90/long-divisors/linear.md) 与 [LD16 (5)](../../round91/long-divisors/coupon.md) 在这里的统一性。把 LD14 原区间尺度全部换为 \(Y_t\)。先去 \(k=\omega(m)>20\log\log Y_t\) 或 \(m/\operatorname{rad}(m)>Y_t^{.1}\) 的异常集，用原整数矩界及 \(|R|,\operatorname{Lip}R\le2^k\)。其余留最大的一次素 q，写 \(m=Mq\) 时 \(q\ge Y_t^{1/(2k)}\)。只改两根上筛为 q 与 \(tMq+h\)，其价仍 \(\ll k^3Y_t/(M\log^2Y_t)\)：偶 M 为空，额外局部因子至多
\(\prod_{p\mid t}(p-1)/(p-2)=1+o_\epsilon(1)\)，取整余只用每模的根数，不随系数增。k=1 同理，纯幂另用整数个数。故取绝对后 [LD14 (3)](../../round90/long-divisors/linear.md) 的余部 M 及随后的全部频档不再见 t。取 \(z=1,\beta=\sigma\) 得内段 Hölder；未除以 a 时，端点分部只损一次 \(1/\min(a,1-a)\) 再开根，见 LD16 (5)。尺度换算 \(s_t(Y_t/\log^2Y_t)/(X/L^2)=1/(ts_t)\) 完成 (3)。

因 \(\delta\le a_t\le11/21\)，以 \(b_t=a_t-\zeta\) 接上 (2)。在 \(a\ge a_t\) 先减该端值；由 (3) 在内段用 Hölder，靠 1 则 \(a-a_t\) 有正下界，两处统一主控
\[
 \frac{C_{\delta,\sigma} (a-a_t+\zeta)^\sigma(1-a)^{-1/2}}{\varphi(t)}.
\]
在 \(\zeta\le a\le a_t-\zeta\) 用 (2) 一致结果，其余两个短段由 (3) 付 \(O_\epsilon(j^2\sqrt\zeta)\)。固定 j 后依次 \(X\to\infty,\zeta\downarrow0\)，由
\(j(j-1)q_t^{j-3/2+\sigma}{\rm B}(1+\sigma,j-3/2)\ll_\sigma j^{1-\sigma}q_t^j\)，即 (1)；此处每个 t 的主控在合计前扣除，故有正部表述。

## 3. 截面上的恒等及严格正定的补空间

以下只谈形状。令 \(\Sigma_s\) 为总质量 s 的各正坐标单纯形直和，在 l 层消去末坐标，权
\(d\nu_l^s=dy_1\cdots dy_{l-1}/(l!\prod y_i)\)。一粒点质量 \(1/s\)，缩放 \(\nu^s\) 至总量 1 得 \(\nu^1/s\)。设
\[
 D_y g=\sum_{A\subseteq[l]}(-1)^{|A|}\int_{y_A}^{s} g(v)\,dv,
 \quad y_A=\sum_{i\in A}y_i,\qquad
 \int_{\Sigma_s}|D_y g|^2d\nu^s=\int_0^s|g(v)|^2dv.                  \tag{4}
\]
最后等式对**各个** \(s>0\) 和 \(g\in L^2(0,s)\) 成立。确实先在 \(0<s<B\) 取多项式 g，原函数 \(v\mapsto\int_{\min(v,B)}^B g\) 在该段与积分上限改为 s 只差常数，非空层差分会消掉。由 [R97k (3)–(4)](../lead/bulk.md) 切片并对 Laplace 变换用唯一性，得几乎处处 s 的等式。对任意两单项式极化后，两侧各按同次幂缩放，故对每个 s 成立。再对固定 s 用多项式稠密性；每个 y 的有限和连续于 g 的二范，极限正是 (4) 的函数。这里不需要把几乎处处的形状定理当成逐标定理。

用 [R91r-C §2](../../round91/repository/coupon-barrier.md) 的**同一张表**。记
\[
 \tau=.533,\quad d_*=1-\tau=.467,\quad
 A_9=\frac{218362331}{1891607760},\quad A_{10}=\frac{1589397}{37531900}.
\]
在总量 1 的 x 上，令 \(q_N(x)\) 为 N 个独立粒子按坐标概率投箱，箱均非空，再各箱按载荷均匀切分（独立的均匀 simplex）后，最大两粒之和 \(<d_*\)（事件 E）的联合概率。写 \(o=(1)\)、
\[
 R=(1+2\sum_N A_N q_N(o))^{-1},\quad
 f(x)=R(-1)^{\#x}\{1-(2^{\#x}-4)\sum_N A_N q_N(x)\},\quad h(x)=1+f(x). \tag{5}
\]
此处 h 表示一边定为素点时的密度，不再是前两节的位移；双端密度 \(1-f(x)f(x')\)。由 R91r-B (6)–(7)、R91r-C §2，
\( .89988<R<.89990,\ h(o)=0,\ 1-R\le h(x)\le1+R\) 对所有非素点成立。

固定任意正标向量 \(z=(z_1,\ldots,z_b)\)，也容许空向量，\(\beta=\sum z_i<\tau,\ s=1-\beta\)。把 \(h_z(y)=h(z,y)\) 放在残余截面 \(\Sigma_s\)，不平均 z。定义
\[
 K_z=D^*h_zD,\qquad Jg(v)=g(s-v).
\]
则
\[
 \begin{split}
   &K_z1=h(z,s)1,\quad K_z J=J K_z,\quad 0\le K_z\le(1+R)I,\\
   &\langle g,(K_z-I)l\rangle=0\quad
      (\operatorname{supp}g\subset[0,A],\ \operatorname{supp}l\subset[0,B],\
                     A+B\le\tau-\beta),\\
   &K_z\ge(1-R)I \quad (b\ge1),\qquad
     K_\emptyset|_{\{1\}^\perp}\ge(1-R)I,\quad
            \ker K_\emptyset=\mathbf C1.                             \tag{6}
 \end{split}
\]
说的是双线性型，即使无函数型积分核也有意义。除中行外直接由 (4)、\(D_y1=s\,1_{\{l=1\}}\)（此处 l 指层数）、\(D_yJ=(-1)^{\#y+1}D_y\) 及密度界成立。中行说明低角完全一致；反射后另一个角也一致。

**逐标证明。** 对任意整体绝对可积的
\[
       T(y)=\sum_{A\subseteq[\#y]}\Phi(y|_A),\quad
       \Phi=0\text{ 若所选总和超过 }\tau-\beta
\]
有 \(\int_{\Sigma_s} f(z,y)T(y)d\nu^s=0\)。单独 \((-1)^{\#y}\) 项由 [R91r-B (5)](../../round91/repository/cycle-barrier.md) 缩放即得，余可固定 N。先按 \((z_1,\ldots,z_b,s)\) 分入 N 粒，载荷 \(n_i,r\)，任何箱为空记零；标箱独立均匀切，残余 s 按 r 粒均匀切。再取独立均匀排列 \(\pi\in S_r\)，仅将这 r 粒按循环合并成 y。按非空载荷条件展开后，R91r-B (4) 的残余版本是
\[
 s\int_{\Sigma_s}q_N(z,y)U(y)\,d\nu^s
     =\mathbb E\{1_E\,r\,\mathbb E_\pi U(y)\}.                        \tag{7}
\]
两侧均已平均载荷；给定 r 时右侧内层仅作用于余箱，左侧 \(q_N\) 对应余箱按 \(y_i/s\) 投、命中全余箱、按各载荷切分。标箱切分与此独立，E 在循环前判定。式 (7) 由 R91r-B 的循环长条件密度证明逐项适用，\(r=1\) 的一粒点也适用；对可积 U 可先验绝对值。取 \(U(y)=(-m)^{\#y}T(y),m=1,2\)，因 \(q_N\) 只见有界层而无发散问题（可先限 \(\#y\le N\)）。固定具体选中循环，剩余粒数 a 对应质量至少 \(s-(\tau-\beta)=d_*\)，E 强迫 \(a\ge3\)。未选排列贡献
\((-m)(1-m)\cdots(a-1-m)=0\)，完成逐标消项。对 (6) 的中行用 \(T=\overline{D_yg}D_yl\)，按所选并集分组，整体可积来自 (4)。逐标论证不依靠从积分零式中挑一个依赖测试的例外零集。

## 4. 与真全收集矩和 R97ℓ 同时比较

有
\[
 C_j(y/s)=D_y\left(\tfrac j s(1-v/s)^{j-1}\right),\qquad
 s\int_{\Sigma_s} C_j(y/s)d\nu^s=j .
\]
第二式由 R91r-C (3)，不是把无穷测度空间上的常数当二范可积。对 (7) 的 r 粒再独立按残余归一质量抽 j 次，记碰中的不同微粒数为 l。则
\[
 s\int_{\Sigma_s} h_z C_j\,d\nu^s-j=
 R(-1)^b\left[-1_{j=1}-\sum_N A_N\mathbb E\left\{1_E
 \left(2^{b+1}1_{l=2}+(4-2^{b+1})1_{l=1}\right)\right\}\right].      \tag{8}
\]
仍约定空箱载荷记零。给定已中粒集合，所有循环均要被命中；先排这 l 粒，再顺序插入其他粒而不得新开循环。故 \(r\mathbb E_\pi[\alpha^{\#y}1_{\rm 全循环命中}]=\alpha(\alpha+1)\cdots(\alpha+l-1)/(l-1)!\)。代 \(\alpha=-2,-1\) 并乘 \(2^b,-4\)，连同 R91r-C (3) 的单独奇偶项得 (8)。

特别 \(j\ge2\) 时，偏差绝对值统一 \(\ll(d_*/s)^j\)。非零载荷要求 \(b\le9\)，E 上 \(r\ge3\)，而只中一或两粒意味着全部抽样落入至多 \(\binom{10}2\) 个候选二粒箱之一，每个概率质量小于 \(d_*/s\)。因 \(1-11/21>.467\)，这小于 (1) 所容许的指数率。在数论端 \(1/\phi(t)\) 是每行的参比质量；若仅按粗标对数盒汇总，PNT 把这些权变为标坐标的 \(\prod dz_i/z_i\)（无序 b 标除以 \(b!\)，重复幂的参比质量 \(o(1)\)），残余截面对 j 的参比恰为 (8) 左侧使用的 \(s\,d\nu^s\)。模型比较的是这类归一矩，不是给定每个具体整数 t 的真素分布。对 b=1 的单素标，(8) 的偏差甚至总非负，j=1 恰为 R；但空标的 j=1 总量是零。不能把一条有号估计的误差帽当作有利的负号。

**检查 R97ℓ。** 在这张表上一侧密度为 h 时，(i) \(\int hF\,d\nu^1=4\)：F 为总量不超过 .5 的低子积测试，非空各层的普遍积分及绝对尾见 [LD12](../../round89/long-divisors/riesz.md)，特别 (8) 在 a=1/2 给 4。(ii) [R97ℓ (3)](../lead/annulus.md) 的任意非负截面估计直接由 \(h\le2\) 给出，甚至不需 \(i^2,j^2\)。对 (4) 固定已选向量 z 的残余平方，为 \(D_y(1_{[0,u/4]}/(u/4))\) 的平方，\(u=.5-\beta\)。其积分由 (6) 恰为 \(4/u\)，因两个长度和为 \(u/2\le\tau-\beta\)。上式与 \(u\,dw\) 抵消，故每有限 W 的全余阶积分恰为 \(4\int_0^W A_i(w)\,dw\)，绝对价用 \(E_i\) 同理；拆选余二组的阶乘正由子集数补齐。(iii) 从而该稿 (2) 的逐点恒等、(3)–(4) 的截阶、§§3–5 的纯积分估计全部仍适用，F 的绝对尾乘 2 即够。故同一 \(Q_k\) 有 \(|\int h Q_k d\nu^1|\ll e^{-k/80}\)。这没有判定真实 \(Q_k\) 的符号。

**两笔旧标量上界也未击中。** 该表 \(B=0\)，[LD45](weighted.md) 的 W 满足 \(1.89(10/7-1.6/7)<W<20/7\)：二素密度恒为 \(1+R\)，普通扣款至多在 \([1/7,2/7]\) 积 \(4t/(1-t)\le1.6\)，故同时满足 [LD46](tilted.md)。若 U 指 V75 原始 \(1/75<x_{\min}\le1/7\) 的二三素 F 和，则
\[
  1.89\cdot4(1/7-1/75)<U<
  8(1/7-1/75)+.63(4\log2-\pi^2/6)<1.76 .
\]
因为三素 F 非负、普通全层见 LD12 (9)，且 R91r-B (7) 给三素密度 \(\le1-R(1-.587)<.63\)。故 \(U+W>3.2\)，也不违反已有约 2.52 的下门和 U 约 1.91 的上帽。这里只检查这些标量，不说每个中间筛等式、真实整数身份或全部新奇偶约束都匹配。

**复算。** 同目录 `py -3 -B coupon47.py`；固定微粒按全排列精确枚举 (6) 低角及 (8) 的有限核心，并以两向小素例验原始收集矩。只作归一和符号检查，不以有限例证极限。
