# R97r-AG · 动壁误差的双粗收费：原有号整条近根带可消

**RIGOROUS_PARTIAL_RESULT（纸证，待非作者核）。** 输入是 [R97z.1 (1)–(3)](../lead/moving-wall.md) 的移动宽度 \(F=P+E\)（BFI II 原文复核见 [moving-wall-audit](moving-wall-audit.md)）、[R97y (5),(7),(8)](../lead/deconvolve.md) 的普通权矩及短卷积。不换 R97y 的 \(Y,f,R,C^*,h\)、真 \(P(qm+h)\) 或 \(H=\mathfrak S_2 X/L^2\)。未作 Lean 重跑。本结果直接消去下面的**整条实际 q 区间**，不要求富标、最小素配对或换参考；不叠 R97r-AB/AC/AE/AF，不改变门数 2.17586184757。

## 1. 精确结论和同样本阈值

原 \(0<\kappa,\beta<1/3,\ Y=e^{L^\kappa},\ D=\sqrt X e^{L^\beta}\)。固定
\[
 \beta<\alpha<1,\qquad \max(\alpha,\kappa)<\tau<1,\qquad
 s_0:=1+2\kappa-\alpha-2\tau>0.
\]
取任意确定的一个 \(\mathcal J=(Q_-,Q_+]\subset(D,\sqrt X e^{L^\alpha}]\)（可令 \(Q_-=D\)）；也可沿原 q 门取所有这些 q。其 log 宽 \(w=\log(Q_+/Q_-)\ll L^\alpha\)，两端的 \(\log_X Q_\pm\to1/2\)。记
\[
 {\cal Q}_{\mathcal J}=\{(q,m): q\in\mathcal J\ {\rm composite},\
 X<qm\le2X,\ P^-(qm)>Y,\ \mu^2(qm)=1\}.
\]
真有号结论是
\[
 \boxed{\qquad H^{-1}\sum_{{\cal Q}_{\mathcal J}} C^*(q)\,P(qm+h)=o(1)
                          \qquad(h=+2\ \hbox{或}\ -2\ \hbox{各自}).} \tag{1}
\]
例如 R97y 取 \(\kappa=.20,\beta<1/3,\alpha=.44,\tau=.45\)，有 \(s_0=.06\)；旧整带 BFI 仅以 \(\alpha<1/3\) 直接过，这里到 \(\sqrt X e^{L^{.44}}\) 且不换一条记录的原权。一般充分范围 \(\alpha<(1+2\kappa)/3\)：在 \(\tau>\max(\kappa,\alpha)\) 取足够靠左即可；\(\alpha<\kappa\) 时 RHS 条件亦自动有余。结论 (1) 只改可从原 \(M_X\) 消去的 q 段，没给其剩余上界。

## 2. 先正上包 E，保两个粗度；自由 q 只在后面出现

用 R97z.1 的 \(\Delta=L^{\tau-1}\) 与 (2)–(3)：\(E\ge0\)、\(\sum E\ll X\Delta^2/L\)。以下输出 dyad \((X+h,2X+h]\) 与输入 \(qm\in(X,2X]\) 一致；与 R97z.1 的端点相差 \(O_h(1)\) 个输出。它们实价 \(\ll X^{o(1)}\)（按 \(\tau(qm)\)），模型价也是任意对数省后可舍；延拓 E=0、F=P 在原输出 dyad 外亦可。取奇 \(q,m\)（因 E 的真输出粗且 h 偶）。对奇 u 令
\[
 U(u)=\prod_{i\ge0}\sum_{j=0}^{2(i+1)}(-1)^j {N_i(u)\choose j}
       =\sum_{d\mid u}\lambda_d,\quad
 N_i(u)=\#\{p\mid u:\ p>2,\ Y^{2^{-i-1}}<p\le Y^{2^{-i}}\}.
\]
每块偶 Bonferroni，\(\lambda_d\in[-1,1]\)，d 奇方自由，\(\log d\le 8\log Y\)，\(U\ge1_{P^-(u)>Y}\ge0\)。各块取独立 Bernoulli，只要 \(0\le g(p)\le1/2\)、\(\sum_{p\ {\rm in\ block}}g(p)\ll1\)，同块阶乘余与 Mertens 给
\[
       {\bf E}_g U\ll\prod_{2<p\le Y}(1-g(p)).                    \tag{2}
\]
实为每块超精确生存的加价至多 \(C^{2i+3}/(2i+3)!\)，而块内生存有固定下界；余的相对乘积收敛。

放宽合模及方自由，只在**非负**的 E 和上以 \(U(q)U(m)\) 换两个粗门；展开 \(f\mid q,\ e\mid m\)，写 \(q=fq'\)。q' 此时在一个真正自由的奇整数窗 \(\mathcal J/f\)；固定短乘子 \(r=ef\le e^{16L^\kappa}\le X^\xi\)（\(\xi\) 为 R97z.1 (3) 的固定数），端点落在该式许可范围。这里允许 \((e,f)>1\)、\((r,q')>1\)；按 ef 只有 \(\tau_2(r)\) 个分解。两套筛系数**先展开**再按此加所有 signed errors，正性只用于前一步。由 (3)，上包除了 \(O_A(XL^{-A})\) 就是
\[
 \Big(\sum_{u\sim X}E(u)\Big)
 \sum_{q\in\mathcal J,\ 2\nmid q}\frac{U(q)}{\phi(q)}
                      \sum_e \lambda_e \frac{\phi(q)}{\phi(qe)} . \tag{3}
\]
这是先对自由 q' 用原分散，再重新取 \(fq'=q\)，所以不能在用 (3) 前私添 \(|C^*(q)|\)。

对固定原 q，内部 e 的模型是有乘积结构的：
\(g_q(p)=1/p\) 当 \(p\mid q\)，否则 \(1/(p-1)\)。由 (2)，其值在 \([0,O(L^{-\kappa})]\) 内，统一于 q；两种局部值的生存比至多 \(\prod_{p>2}(1+1/[p(p-2)])<\infty\)，不是以“两侧小素独立”偷换条件。对 q 的粗门，用普通奇调和恒等式（见 [LD61 §4 (7)](../long-divisors/dispersion.md)）：
\[
 \sum_{\substack{q\in\mathcal J,\ q\ {\rm odd}\\ f\mid q}}\frac1{\phi(q)}
 =C_o w\prod_{p\mid f}\frac{p}{p^2-p+1}+O(X^{-.1}),\quad
 C_o=\tfrac12\prod_{p>2}(1+1/[p(p-1)]) .
\]
简核：由 \(q/\phi(q)=\sum_{j\mid q}\mu^2(j)/\phi(j)\) 在 \([f,j]\) 倍上取奇调和；\(j\le X^{.2}\) 的逐项误差 \(\ll 1/Q_-\)，其余由 \([f,j]\ge j\) 与 \(\sum_{j>X^{.2}}1/(j\phi(j))\ll L/X^{.2}\) 付。代回 f 短和仍幂省。此 Bernoulli 参数恰 \(g_*(p)=p/(p^2-p+1)\)，由 (2) 可合回 \(U(q)\)，所以外 q 价 \(\ll w L^{-\kappa}+X^{-.09}\)。

(3) 因而给原支持上
\[
  H^{-1}\sum_{{\cal Q}_{\mathcal J}} E(qm+h)
                  \ll \Delta^2 L^{1+\alpha-2\kappa}+O_A(L^{-A})
                  \ll L^{-s_0}.                                 \tag{4}
\]
未使用 (1) 去证明关于 P 的逐 q BV；也未用脱离上述两份粗度的 E 密度平方。

## 3. 把原 C* 放回来，不把 LD61 当加权定理

对任意固定 \(p_0\ge1\)，正性 \(F=P+E\ge E\) 允许在 moment 端丢两个粗门及其余限制。用 R97z.1 (1) 的 \(\tau_2(q)^{3p_0}\) 权（\(|C^*(q)|^{p_0}\ll_f \tau_2(q)^{3p_0}\)）回复普通模型；R97y (5) 带 \(q/\phi(q)\ll L\) 给
\[
  \sum_{q\le X}\frac{|C^*(q)|^{p_0}}{\phi(q)}\ll_{p_0,f} L^2 .
\]
因此
\[
       H^{-1}\sum_{{\cal Q}_{\mathcal J}}
                 |C^*(q)|^{p_0}\,F(qm+h) \ll_{p_0,f} L^3.
\]
关键是 L 的指数**不随 \(p_0\) 增长**；只以平凡除数高矩替代 R97y (5) 不够。以 E 为测度作 Hölder，由 (4)
\[
 H^{-1}\sum_{{\cal Q}_{\mathcal J}}|C^*(q)|\,E(qm+h)
       \ll L^{-s_0+(s_0+3)/p_0}=o(1)                              \tag{5}
\]
取 \(p_0>(s_0+3)/s_0\) 固定即可。例 \(s_0=.06,p_0=128\)，得指数 \(-.03609375\)。这是对 E 的绝对价，不对真剩余 P 直接拆绝对。

## 4. F 的有号和：两普通端同值，故相减为零

现在保持全部 \(C^*(q)\) 的符号，求 \({\cal Q}_{\mathcal J}\) 上的 F 和。沿 R97y §2：当 n 粗且有重素时 \(p^2\mid n\) 的总支撑 \(\ll X/Y\)，在 \(|F|\ll1\) 下按固定除数矩舍。先限制 \(P^-(q)>Y\)，对 m 粗门用真 Möbius 展开，截 \(J_0=2\lceil(\log L)^2\rceil\) 枚小素；仍由整数支撑和除数矩压到任意负 log 幂。每个模 \(q e\) 唯一恢复 q,e（大小素互斥），\(\phi(qe)=\phi(q)\phi(e)\)；最高模
\(\sqrt X\,\exp(L^\alpha+J_0L^\kappa)\le\sqrt X e^{L^\tau}\)。
所以直接用 R97z.1 (1) 而非旧 BFI III，恢复 \(V(Y)\) 的全 Euler 和，得
\[
 \sum_{{\cal Q}_{\mathcal J}} C^*(q)F(qm+h)
   =\Big(\sum_{u\sim X}F(u)\Big)V(Y)\{S(Q_+)-S(Q_-)\}+o(H).
\]
q 端的素 q 已逐点 \(C^*(q)=0\)；此带 \(m\asymp X/q=X^{1/2+o(1)}\)，没有 m=1。普通 R97y §§3–4 严格只需 \(\log_X Q_\pm\to .5\)、\(\log Y=L^\kappa=o(L)\)，逆 Euler 截端取任一 \(\kappa<a<1\)，这是普通整数步骤，旧 BFI 的 \(a<1/3\) 在这里没用。故 \(LV(Y)S(Q_\pm)\to-\mathfrak S_2{\cal K}_f(.5)\) 两端相同；\(\sum F\sim X/L\)，得到 F 带的 \(o(H)\)。从中扣 (5) 证明 (1)，不是再领两次 \({\cal K}_f(.5)\)。

到 \(\alpha+2\tau\ge1+2\kappa\) 时 (4) 不再有负指数；本附没有给该窗口或远端真有号上界。最后若另研究 AD 的高粗代数，原总平方能无损改用高粗时，同一推导也允许 \(\kappa>.5\) 与 \(\sqrt X e^{-L^\alpha}\) 的相邻短端（两端指数仍 \(.5+o(1)\)），但那是**另一个等价化校验**，未用在 (1)。
