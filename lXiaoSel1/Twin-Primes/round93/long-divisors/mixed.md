# R93 LD26 · 混阶墙：不对称分拆后将整条余商权交给双线性定理

沿 [LD24](square.md)、[LD25](left.md) 的真实 \(n,n+h,\ h=\pm2\) 分别固定，\(I=(X,2X],L=\log X,\ell=\log L,H=\mathfrak S X/L^2\)，不删偶、重复素、素幂。记 \(\langle f,g\rangle=H^{-1}\sum_{n\in I} f(n)g(n+h)\)，
\[
 C_k(n)=\sum_{dq=n}\mu(d)(\log_n q)^k,\qquad 0^0:=0,\quad k\ge0 .
\]
故 \(C_0=-\mu,C_1=\Lambda/\log n\)。输入除 LD19–25 所列者外，用 [Hughes arXiv:2612.15815v1 §8 Thm 28](https://arxiv.org/html/2612.15815v1#S8)，HTML L747–759、L196–202；应用其**原参数**，不假设另一轴是大素处取 −1 的乘法函数。本稿只作项目纸笔推导，不认定优先性。

## 1. 结果

令 \(F,G,W,\mathcal D_m,Z_{k,j}\) 为 [LD20 §§1–3](../../round92/long-divisors/moving.md) 的**有号** Euler 主项及其算子、零频。在 \(s,t>0\)，
\[
 F(s,t)=(1-2^{-1-s}-2^{-1-t}+2^{-1-s-t})
        \prod_{p>2}(1-p^{-1-s}-p^{-1-t}),\qquad W=F/(st).
\]
取 \(W\) 在闭正象限的连续延拓，故零轴 F 为 0。它不是 LD25 的绝对价。任固定 \(0<\delta<1/4,\ 1/2<\sigma<1\)。有：

1. **双低阶强化。** 对 \(0\le k,j\le1\)，
\[
  \boxed{|\langle C_k,C_j\rangle|
         \ll_\delta L^{(.5+\delta)(2-k-j)}.}                         \tag{1}
\]
这替换 LD25 (2) 第二行，尤其当仅有一端在临界带内时有定量省。
2. **混阶。** 对所有 \(0\le k\le1\le j<\infty\)，任意 \(A>0\)，令 \(E=L^{(.5+\delta)(1-k)}\sigma^j\)。则
\[
 \begin{split}
 \langle C_k,C_j\rangle
     &= H^{-1}\int_I Z_{k,j}(x)\,dx+O_{\delta,\sigma,A}(E+L^{-A}),\\
     &= \frac{L^2}{\mathfrak S} F(k/L,j/L)+
         O_{\delta,\sigma,A}\big(k\min(j,L)/L+E+L^{-A}\big).
 \end{split}                                                         \tag{2}
\]
[LD20 (5)](../../round92/long-divisors/moving.md) 任意固定 m 阶的积分展开亦成立，误差为 \(O_{\delta,\sigma,m,A}(k\min(j,L)/L^{m+1}+E+L^{-A})\)。顺序可交换（反向 h，平移固定个端点）。特别
\[
  j\ge C\ell,\ C>\tfrac{1}{2\log 2}
   \quad\Longrightarrow\quad \langle\mu,C_j\rangle=o(1).
\]
若 \(C>(A+1/2)/\log 2\) 则为 \(O_A(L^{-A})\)；此处对 \(\delta,\sigma\) 的选择可只依 A，若要求在临界常数附近一致则隐常数还依 C 与该临界常数的距离。固定 \(0<k<1\) 且 \(j\ge C\ell,\ C>(1-k)/(2\log2)\)，(2) 是相对渐近，因主项 \(\asymp k\min(j,L)\)。没有得出 \(k=j=1\) 的非零下界。

## 2. 有标第一轴，第二轴的统一有号核

令 \(J_t(n)=\sum_{dq=n}\mu(d)q^{-t/\log n}\)，含 \(J_\infty=\mu\)，沿 LD24 置 \(B_t\) 与带参数 \(\vartheta,\kappa,c,\gamma\)，以 \(\eta=\delta\) 选到 \(\gamma>1/2-\delta/2\)。记 \(Z=\exp(L^{1-\kappa}),\ U=X^{1/5}\)。写 \(\varpi(n)\) 为 n 占的不同微素带数。对 \(m=n+h\) 考虑
\[
 D_w(m)=\sum_{qd=m}\mu(d)w(q,m).
\]
假设 \(|w|\le1\)，在 \(2\le q\le m,\ X/2\le m\le3X\) 对 \(\log q,\log m\) 一致 Lipschitz（常数至多 10），\(q=1\) 可有独立的同类 \(\log m\) 权。对任一固定 \(A>0\)，存在固定 K 使
\[
  \boxed{\langle J_t 1_{\varpi\ge K}, D_w\rangle\ll_{A,\delta} L^{-A}
      \quad (L^{1/2+\delta}\le t\le\infty).}                        \tag{3}
\]
K 不依 w,t。允许 \(w=(\log_m q)^j,\ 0\le j\le2\)（\(q=1\) 取 0），\(w=(b-1+\log_m q)_+,\ 0\le b\le1\)，也允许 \(w=q^{-u/\log m}\) 对任意 \(0\le u\le\infty\)。后一项 \(q\ge2\) 的一阶导数由 \(v e^{-v}\le1\) 控制，\(u=\infty\) 在 \(q=1\) 取 1。不声称可加入任意非光滑条件。

称素因子全 \(\le Z\) 为光滑、全 \(>Z\) 为粗，1 兼属。分拆
\[
      m=s m_0,\quad s\text{ 光滑},\ m_0\text{ 粗};
      \qquad d=a d_0,\quad q=b q_0,\quad ab=s,\quad d_0q_0=m_0 .
\]
只需 \(s\le X^{.01}\)；下文多次略去含光滑因子 \(>X^{.01}\) 的整数。因
\(\sum_{r>X^{.01},P^+r\le Z}1/r\ll L\exp(-.01 L^\kappa)\)
（Rankin 指数 \(1/\log Z\)，素数欧拉积相对普通调和积只增有界因子），其倍数总数 \(O_A(XL^{-A})\) 对任意固定 A。即使附乘 \(\tau(n)^C\tau(m)^C\) 也用 Cauchy 和固定次除数矩作任意次省。以下原始分拆及截尾每步单行的绝对和都由固定次除数幂控制。

* \(d_0\le U\)：I 型，余下 \(q_0\) 是自由粗轴。
* \(d_0>U,\ q_0>U\)：II 型，以 \(r=d_0,\ k'=q_0\)。
* \(q_0\le U\) 时 \(d_0=m_0/q_0>U\) 自动。对**每个**这样的 \(q_0\) 取 \(V=U/q_0\)，在粗整数 d 上用
\[
 \mu=\mu_{\le U}+\mu_{\le V}
       -\mu_{\le U}*\mu_{\le V}*1
       +\mu_{>U}*(\mathbf1_{\{1\}}-\mu_{\le V}*1).
\]
这是乘开并用 \(\mu*1=\mathbf1_{\{1\}}\) 的恒等式。前两项在 \(d_0\) 为 0。第三项 I 型，\(d_0=d_1 d_2 d_3,\ d_1\le U,\ q_0 d_2\le U\)，自由粗轴 \(d_3\)。末项 II 型，\(d_0=r m_2\)，\(r>U\)，括号强制 \(m_2>V\)，故 \(k'=q_0 m_2>U\)。

**I 型。** 用 \(\sum_{f\mid y,\ f\ {\rm 光滑}}\mu(f)\) 恢复自由粗轴 y 的粗性，截 \(f\le X^{.01}\)。于是模
\(e=s d_0 f\) 或 \(s q_0d_1d_2 f\)，最多 \(X^{.42}\)，条件仅为 \(e\mid m\)。第一种 \(q=m/(a d_0)\) 随 m 变，恒大于 2；第二种 \(q=b q_0\) 已定。每个 e 的表示数至多 \(\tau(e)^6\)。这里必须用 \(q_0\) 进入 V，不把 \(q_0 U^2\) 当作小模。

第一端写 \(n=s' n_0\)，\(s'\) 光滑，\(n_0\) 粗，则 \(\varpi(n)=\varpi(s')\)。令 \(v=t/\log n,\ f_v=\mu*\mathrm{id}^{-v}\)，幂的无穷端按极限。原权为
\[
 1_{\varpi(s')\ge K} f_v(s')
    \sum_{\substack{q'\mid n_0\\ q'\ {\rm 粗}}}
       q'^{-v}(\mu*1_{\rm 光滑})(n_0/q').
\]
此式在求和 \(s'\mid n\) 时可不要求 \(n_0\) 粗，因为 \(\mu*1_{\rm 光滑}=\mu1_{\rm 粗}\)；非粗 \(n_0\) 自动为零。截 \(s',q'\) 和最后卷积中的光滑因子 \(f'\) 各 \(\le X^{.01}\)；\(q'\) 的截断用 \(q'^{-v}\le e^{-.009t}\) 于被删项。故 \(n=l d'\)，\(l=s'q'f'\le X^{.03}\)，表示数 \(\le\tau(l)^3\)，余相位 \(\mu(d')\)。系数为上述平滑权乘积与仅依已定因子的离散因子。沿 \(x=n\) 有绝对值及对 \(\log x\) 的变化率 \(O(1)\)：\(f_v(s')\) 用 LD24 §2 的 \((1+\omega(s'))/L\)；对 \(w\) 用假设。积分取共同端点。

固定 l，\(\mu(d')\) 和 \(e\mid ld'+h\) 按 [LD25 §3](left.md) 的三种情形转为模 \(\le X^{.42}\) 的单位类，模的重数有界（偶 e 只要求在应有时取 \(d'=2d''\)，并令 \(d''\) 奇）。对共同端点 \(x/l\) 或 \(x/(2l)\gg X^{.97}\)，[LD19 §2 (4)](../../round92/long-divisors/complement.md) 的无中心 μ-BV 给总误差 \(\ll_B (X/l)L^{-B}\) 对任意 B，未计 e 的表示数。加 \(\tau(e)^6\) 仍同：逐 e 平凡界 \(O(X/(le))\)，Cauchy 另一端只付 \(\sum_{e\le X}\tau(e)^{12}/e\ll L^{O(1)}\)。分部积分先按 e 求和，再对共同 x 积分，最后 \(\sum_{l\le X}\tau(l)^3/l\ll L^{O(1)}\) 即得 (3) 中 I 型结论。**没有先把有标条件丢掉**，否则扣回漏集时会留下大除数幂。

## 3. II 型为什么是真正可调用的矩形

将 \(m=M_1 k',\ M_1=s r\)。\(r>U,\ k'>U\) 均粗，故 \(s\) 可在 \(M_1\) 上唯一恢复。两种 II 型在冻结下述权前，除了 \(\mu(r)\) 外，剩余系数是
\[
 \sum_{ab=s}\mu(a) w(b q_0,m),\qquad
 \begin{cases}
   q_0=k' &\text{第一种};\\[2pt]
   \displaystyle\sum_{\substack{q_0\mid k'\\q_0\le U}}
       \left(-\sum_{\substack{d_2\mid k'/q_0\\q_0 d_2\le U}}
                 \mu(d_2)\right) \ \text{对前式按 }q_0\text{ 加权求和}
                    &\text{第二种}.
 \end{cases}
\]
第二种因 \(k'>U\) 已无 \(\mathbf1_{\{1\}}\) 的贡献。把 \(\tau(s),\tau(k')>L^{C_0}\) 的任一情形删去；由固定次除数矩及前一节总重数上包，取 \(C_0=C_0(A)\) 足够即可。阈值均为各轴独自可见。

对 \(M_1,k',q_0\) 分别按相对宽 \(L^{-B}\)（1 单列）剖分，B 先依 A 选得充分大。跨 I 两端的乘积格丢弃；总误差用长度 \(O(XL^{-B}+1)\) 上的原重数和 Cauchy 支付。其余格冻结 \(m\) 与 \(q_0\) 于格内代表（可取 \(m\) 上端、\(q_0\) 下端），\(b\) 仍为 s 的因子，故 \(bq_0\le m\)。权差 \(O(L^{-B})\)。冻结第一轴的 \(t/\log n\) 于 \(m-h\) 的对应代表，代价也为 \(O(L^{-B})\) 乘原重数。形成 \(O(L^{3B+3})\) 个矩形之和，其 \(\alpha,\beta\) 系数分别为
\[
 \alpha_{M_1}=\mu(r)1_{r>U} g_0(s),\qquad
 \beta_{k'}=1_{k'\ {\rm 粗},\ k'>U}\,\beta'_0(k').
\]
此处 \(g_0(s)\) 含上述按 \(ab=s\) 的冻结和及截断，\(\beta'_0(k')\) 含对应的 \(q_0\) 格条件和系数；两者分别界以 \(L^{C_0}, L^{2C_0}\)。将前者除以 \(L^{C_0}\) 后符合原文的 admissible 定义（频率 0）；两轴高度皆 \(\gg X^{1/5}\)，分格可放进各自二进制区间且落在原文 \(M,N'\ge X^{1/6},MN'\asymp X\)。混合变量 \(q_0d_2\le U\) 留在 \(\beta\) 一轴，无需把它作成任意跨轴条件。

对冻结后 \(f_v(n)1_{\varpi(n)\ge K}\)，用 LD24 §1 最早 K 带的抽取式，选 \(K=K_0\) 为 Hughes Thm 28 在 \(C=2C_0+1,\ D_*>A+C_0+3B+12\) 的常数。此时任一带素的平方坏行只付任意逆对数费，原来的平方坏行绝对总重数用 Cauchy 即可。每一格、每一带选择有
\[
 M_1 k'+\nu=a' b',\qquad \nu=-h,\qquad
 \xi(a')=\prod_{p\mid a'} f_v(p),\qquad
 \gamma_0(b')= f_v(b')\rho_T(b').
\]
\(a'\) 各带一枚，\(b'\) 只读自身，\(\rho_T\) 为同带重数的倒权与早空条件。两权模至多 1，\(w_1=L^\kappa\) 满足启动条件。整格已在样本内；所用 γ 不要求筛性，亦无须让 \(f_v\) 的大素位恰为 −1。原文给每格每 T 除 H 前 \(O(XL^{C_0-D_*})\)，合回 \(O((1+\ell)^K)\) 个 T 和全部矩形即证 (3)。常数选择未令 K 决定 B 或 \(C_0\)。

## 4. 漏集还原与双低阶的加强

写 \(D=L^{.5+\delta}\)，\(N(m)=\|R_{\bullet}(m)\|_{L^2[0,1]}\)。[LD23 §2 (5)](../../round92/long-divisors/quadrants.md) 及 LD21 §3 的证明同样给
\[
 \langle 1_{\varpi<K},N+C_1\rangle\ll_\delta D,\qquad
 \langle 1_{\varpi<K},B_u\rangle\ll_\delta D\min(u,L)\quad(u\ge1),
\]
这里 K 取 (3) 的任一固定值（隐常数亦依 K）。确实，在 LD23 的 \(rf\mid m\) 后用禁根 \(p\nmid n\) 替代第一轴随机禁根，至多 K−1 个允许带的枚举和其余带价共 \(O((1+\ell)^K L^{-\gamma})\)，被 \(D/L\) 吸收；与第二轴的奇根仍不同，\(p\mid rf\) 时仍只付 \(G_*(rf)\)，后续 r,f 与各层完全相同。\(B_u\) 版照 LD24 §1，真素 \(C_1\) 版取所有小奇素在第二轴禁根，素幂另付。

于是对 \(0<t\le\infty\)，有
\[
 \begin{split}
 \int_0^1 |\langle J_t,R_b\rangle|\,db
     &\ll_\delta \min(t,D),\\
 |\langle J_t,C_j\rangle|&\ll_\delta\min(t,D)
                          \qquad(1\le j\le2),\\
 |\langle J_t,J_u\rangle|&\ll_\delta\min(t,D)\min(u,D)
                          \qquad(0<u\le\infty).                   \tag{4}
 \end{split}
\]
第一行当 \(t\le D\)，用 \(|J_t|\le B_t\)（\(t<1\) 用 \(tB_1\)）及 LD23 (5)；当 \(t>D\)，有标部分依 b 逐个用 (3)，漏集保留 N。第二行同理，\(C_j\) 直接入 (3)，漏集用 LD23 §4 的真素与 \(\widetilde K_u\) 积分，\(u<1\) 上包 \(u^2B_1\) 吸收 \(1/\Gamma(2-j)\) 的消失；\(j=2\) 用第一行，\(j=1\) 用素轴。第三行只需补一轴 \(t>D\)，另一轴 \(u\le D\)：当 \(u<1\) 用 \((q^{-u/\log m}-1)/u\) 作 w（常数项相消，含 \(q=1\)，两对数方向导数有界），否则直接用 \(q^{-u/\log m}\)，再用漏集两界。两轴都大已由 LD24 (2)，两轴都小由 LD21 (4)。

对 \(0\le k<1\) 用 LD25 的 \(C_k=-\int J_t d\nu_k(t)\)，有
\(\int\min(t,D)d\nu_k(t)=D^{1-k}/\Gamma(2-k)\)。由 (4) 得到 (1)，含一轴为1时用第二行或 LD25，两个 1 用双素上筛。还得到
\[
 \int_0^1|\langle C_k,R_b\rangle|db\ll_\delta D^{1-k},
 \qquad |\langle C_k,C_j\rangle|\ll_\delta D^{1-k}\quad(1\le j\le2). \tag{5}
\]
\(k=1\) 的第一式直接用 LD23 (5)，第二式由 LD23 §4。

## 5. 与短模的交接，零轴不冒领主项

记 \(\mathcal Z_{k,b}(x)\) 为 \(Z_{k,j}(x)\) 把第二权换成 \((b-\log_{x+h} e)_+\)；在零次幂都取严格正支撑。对任意固定 \(\epsilon>0,\ A'>0\) 与 \(b\le.5-\epsilon\)，
\[
     \langle C_k,R_b\rangle
     =H^{-1}\int_I\mathcal Z_{k,b}(x)\,dx+O_{\epsilon,A'}(L^{-A'})
                  \qquad(0\le k\le1).                             \tag{6}
\]
证明。\(d\le X^{.49}\) 直接逐 \(d,e\) 按 CRT，变化率有界或直接用单调性，取整费用除 H 前 \(O(X^{.99})\)。余下零频在每 e 先对 d 用 [LD19 §2 (3)](../../round92/long-divisors/complement.md) 的 PNT 与分部，奇偶分支同该处，单调权一直收至 \(d<x\)，故 \(\ll_B L^{-B}/e\)。真实余段 \(qd=n,\ d>X^{.49},\ q\le2X^{.51}\)，完全对应 LD19 §3 的三支。以 \((\log_n q)^k\) 代其正部权；\(q=1\) 是零项，在其余处按 \(\log q,\log n\) 一致 Lipschitz。固定小 q 时仍用共同上端，新增 \(d>X^{.49}\) 也是共同截点（若不在原段内就忽略）。其余分格时该截点切进 d 轴，不需要新边界费。四个端点、排序后的长轴 SW 条件按 LD19 §3，尤要保留 \(q=2q'\) 或 \(d=2d'\) 的分别处理。故用该稿的 μ-BV、Granville–Shao (3.2) 即得 (6)。

统一有
\[
                 H^{-1}\int_I|\mathcal Z_{k,b}(x)|\,dx\ll1.
\]
事实上按 LD20 §3 的 \(G=\sum g_{uv}u^{-s}v^{-t}\) 绝对反卷积，两内核为
\(\sum_d\mu(d)d^{-1}(1-\log_x(ud))_+^k\) 与
\(N_1(b\log(x+h)-\log v)/\log(x+h)\)，\(N_1\) 同 LD19 §2。第二个 \(O(1/L)\)；第一个当 \(\log u\le L/4\) 时在 \(d\le X^{1/4}\) 分部，用 \(V(y)=\sum_{d\le e^y}\mu(d)/d\ll_B(1+y)^{-B}\)，得 \(O(k/L+L^{-B})\)，后段直接用 V 与权的有界变差；大 u 由 \(\sum|g_{uv}|(uv)^{1/4}<\infty\) 和平凡估计支付。

对于 \(j\ge2\)，以 \(j(j-1)(1-b)^{j-2}\) 积分。可令 \(j\le L^2\)，更大先截于 \(L^2\) 费用任意省，见 LD20 §2。取 \(.5+\epsilon<\sigma\)，在 \(b\le.5-\epsilon\) 用 (6)；其余整体用 (5)、零频上界与 \(j^2(.5+\epsilon)^{j-2}\ll_\sigma\sigma^j\)。\(1\le j<2\) 则直接用 (5)，零频同一上界按质量 j 的正积分或 \(b=1\) 原子。得 (2) 首行。

最后仍按 LD20 §3 展开**原始** \(Z_{k,j}\)。低阶一端 \(l=\log x,\ z=\log u\) 时，若 \(z\le l/4\) 则先限 \(d\le e^{l/4}\) 分部，得
\[
   \frac{k}{l}\int_0^{l/4} V(y)
            \left(1-\frac{z+y}{l}\right)^{k-1}dy
             +O_A(L^{-A}).
\]
这是因为积分外全尾连同截点均由 V 控制；\(k=0\) 第一项为零，仍有相同余。积分内 \((z+y)/l\le1/2\)，LD20 (6) 的小参数证明不需要 \(k\ge1\)，故按同一多项式展开；主积分各项再以 V 延至无穷，余 \(O_m((k/l)l^{-m-1}(1+z)^{m+1})+O_A(L^{-A})\)。大 u 的原项和展开项均按反卷积尾略去。第二端仍用 LD20。两轴卷积后乘 \(H^{-1}\) 积分，可预留任意固定多档对数，得 §1 多阶结论。特别 \(m=0\) 把两个对数分母换成 L 的误差按 LD20 §3 一阶界即得 (2)；在 \(k=0\) **整个**展开主项为零，不能将 \(O_A(L^{-A})\) 简写成带 k 因子的误差。

**边界与复算。** 取 \(k=0,\ j=C\ell\)，(2) 的第二误差所含指数为 \(.5+\delta+C\log\sigma\)；先按严格余量选参。若 \(j\) 不大，未付的漏集绝对价格不能用 (3) 擅自去掉。特别一阶、一阶乃至 LD24 的双临界方形仍开着。[mixed_check.py](mixed_check.py) 用整数核验带重数、光滑/粗两种反演、两型分拆（逐个 q 保留系数）、非对称小模及端点 C₀，不是数值证明 Hughes 或 GS 估计。
