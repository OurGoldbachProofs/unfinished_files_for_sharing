# R88 LD10 · 无辅助粗筛、严格越平方根的合数模

**主式。** 在 [LD9](fixed-smooth.md) 之外另作一次直接转移，不把两式当作两份收益。这里 \(d,m,n=dm\) 都**无最小素因子限制**，也不先筛平方，\(d>\sqrt X\) 严格成立。对移动端，整个 n 的最大素因子必须不超过 \(2\sqrt X\exp(-(\log X)^{1/4})\)。真实双素计数等于 2 加上这个有号长和再加 \(o(1)\)。这个长和仍未获所需的单侧界。固定幂版可用既有三槽分布再把 d 截点前推；低幂处能得到绝对小界，未推广到移动端。

## 1. 同一归一与可调用的两档

沿 LD9 的 \(I=(X,2X],h=\pm2\)（各自固定），\(P,L,v,H,\mathfrak S_2,[\,]\) 及 \(B=[P]\)。选以下一档：

* **I.** \(D=\sqrt X e^{L^\eta}\)，任意固定 \(0<\eta<1/3\)。取 \(A=2X/D\)，或取 \(A=X^\alpha\) 对任意固定 \(0<\alpha<1/2\)。
* **II.** \(D=X^\delta,\ A=X^\alpha,\ \delta>1/2,\ 0<\alpha,\ \delta+2\alpha<5/8\) 固定。

两档均设 \(T=2X/A,\ z(n)=\prod_{p\le A}p^{\nu_p(n)}\)。终有 \(A<D\le T<X\)，且 \(\log_X A\) 的下界为正。令
\[
 c(t)=
 \begin{cases}\displaystyle\sum_{j\mid t}\frac{\mu(j)}{1-v(j)},&t\le T,\\
              0,&t>T,\end{cases}\qquad
 w=\mu*c,\qquad
 W=\frac1{HL}\sum_{\substack{dm\in I,\ d>D,\ m>1\\P^+(d)\le A}}
       w(d)\log m\,P(dm+h).
\]
d 有合数支撑，不是“近似素数”支撑；保留 \(w(d)\) 在非平方自由 d 上的值。I 档移动端 \(T=D\)，约束 \(P^+(d)\le A\) 等价于 \(P^+(dm)\le A\)，因为 \(m<2X/D=A\)。不论哪档，\(m=1\) 面由 \(\log m\) **精确消零**。结论为
\[
 \boxed{[1_{P^-(n)>A}]=K+W+o(1)},\qquad
 K=
 \begin{cases}
 2,&A=2X/D,\\
 \omega(\delta_0/\alpha)/\alpha,&A=X^\alpha,\quad
 \delta_0=1/2\ {\rm (I)},\ \delta_0=\delta\ {\rm (II)} .
 \end{cases}                                                          \tag{1}
\]
\(\omega\) 是 [LD9 §1](fixed-smooth.md) 的 Buchstab 函数。移动端由 \(A^3>2X\)，除双素外仅有 \(n=pq,\ A<p\le\sqrt{2X}\) 的两素乘积。按 p 固定，对 \(q,pq+h\) 施 [LD8 §2](composite.md) 的两根上筛，归一成本
\(\ll\sum_{A<p\le\sqrt{2X}}1/p\ll L^{\eta-1}\)，故
\[
             B=2+W+o(1),\qquad
             \liminf(-W)<2\ \Longrightarrow\ \limsup B>0.                \tag{2}
\]
特别 \(\liminf(-W)<2\) 未证。首项为 2 并非对 B 的下界。

## 2. 乘法有限差代替粗筛

对 \(t\le T\)，\(R=\operatorname{rad}(t)\)，有
\[
 c(t)=\int_0^\infty e^{-(1-v(R))y}\prod_{p\mid t}(e^{-yv(p)}-1)\,dy .
\]
这是每个分母积分后再乘开。取 \(b>0\) 使 \(1-v(T)\ge b\)，即
\[
 |c(t)|\le b^{-1},\qquad
 |c(t)|\le v(P^-(t))/b^2\quad (t>1).                                   \tag{3}
\]
任给大固定 \(u_0\) 或取 \(u_0=\log L,\ Y_0=X^{1/u_0}\)，下文用后者。式 (3) 使含任意 \(\le Y_0\) 素因子的系数都为 \(O(1/u_0)\)。Y₀ 仅为估计误差的内部界，**不进入测试**。

还有长和逐项的便利界。\(d<X\) 时，以绝对值补全到全部 \(t\mid d\)，把每个 \(c(t)\) 的上式写成 \(e^{-y}\prod_{p\mid t}(e^{yv(p)}-1)\) 的绝对值积分。乘 \(|\mu(d/t)|\) 后每个素因子的局部和为 \(e^{yv(p)}\) 若 \(p\parallel d\)，为 \(2(e^{yv(p)}-1)\le e^{2yv(p)}\) 若 \(p^2\mid d\)。因此
\[
 |w(d)|\le (1-v(d))^{-1}\quad(d<X),\qquad
 |w(d)v(m)|\le1+\log 2/\log(3/2)<3
\]
在 W 的真非零行上成立（n 必奇，\(m\ge3\)，故 \(d\le2X/3\)）。若 d 平方自由，同 LD9 §1 有 \(\mu(d)w(d)\ge1\)，但不可在 \(d>T\) 处以 \(\mu(d)/(1-v(d))\) 替换 w。特别在移动端不能删 \(p^2\mid d\) 或 \(3\mid d\) 的行而不付费。

令 \(F(n)=\sum_{d\mid z(n)} w(d)v(n/d)\)。若 \(z=z(n)<n\)，则 \(z\le T\)，有
\[
           F(n)=1_{z=1}+(v(n)-1)c(z),                                  \tag{4}
\]
因 \(w(d)=\mu(d)/(1-v(d))\) 于 \(d\le T\)。对 \(P^-(n)\le Y_0\)，相应小素必在 z，由 (3)、\([1]\ll L\) 知第二项成本 \(O(1/u_0)\)。其余以 [LD2 §4](../../round86/long-divisors/rough.md) 的整数上筛给 \([1_{P^->Y_0}]\ll u_0\)，价 \(O(u_0/L)\)。

若 \(z=n\)，则 \(F(n)=\sum_{t\mid n}c(t)\Lambda(n/t)/L\)。高次幂贡献的真计数（不计位移素）\(\ll \sum_{t\le T}L\sqrt{X/t}\ll L\sqrt{XT}=o(H)\)。素商必须为 \(p\in(A/2,A]\)，写 \(n=pt\)。若 t 含小素 \(\le Y_0\)，由 (3) 和 Brun–Titchmarsh（模 p，奇素、固定 h、\(X/p\ge X^{.49}\)），成本
\[
       \ll u_0^{-1}L\sum_{A/2<p\le A}\frac1p\ll 1/u_0 .
\]
余下 \(P^-(t)>Y_0\)，固定 p，在 \(X/p<t\le2X/p\) 筛 \(pt+h\) 与 t，同 LD2 §4，一次成本 \(\ll u_0H/p\) 未归一，合计 \(O(u_0/L)\) 已归一。这里 \(p\gg Y_0\)，缺该素处一根仅损有界倍。故
\[
                    [F]=[1_{P^->A}]+o(1).                              \tag{5}
\]
不需要原始 \(m\mapsto P(dm+h)\) 在固定 d 的准独立性。

## 3. 短和，先删分布误差

置 \(M_A(Z)=\sum_{d\le Z,\ d\ {\rm odd},\ P^+(d)\le A}\mu(d)/\phi(d)\) 和
\(N_A(D)=\sum_{d\le D,\ d\ {\rm odd},\ P^+(d)\le A}\mu(d)/((1-v(d))\phi(d))\)。
在短段 \(w(d)v(n/d)=\mu(d)+(v(n)-1)\mu(d)/(1-v(d))\)。有
\[
 [F]-W=[1]M_A(D)+[v(n)-1]N_A(D)+o(1).                                 \tag{6}
\]

* I 档：两权分别取共同端点 \(y\asymp X\) 再分部，\(1-v(D)\gg1\)。[LD1 (4)](../../round86/long-divisors/ledger.md) 中的 BV 与 [BFI III（Fiorilli Thm 1.2，页 1–2）](https://arxiv.org/pdf/1108.0439v1#page=2) 给绝对 \(\pi\) 误差和 \(O_C(X L^{-C})+O(X(L^\eta+\log L)^3/L^3)=o(H)\)，故允许按 \(P^+(d)\) 先选。h 是固定的非零单位剩余类，模数仅奇数。
* II 档：用 [LD4 §1](../../round86/long-divisors/factor-block.md) 及[批28 三槽分组 §1](../../community/batch28/smooth-tail.md)，输入为 [Pascadi v2 Def 1.1、Thm 1.3(i)](https://arxiv.org/html/2505.00653v2#S1)。真实平方自由 d 的每枚素因子指数 \(\le\alpha\)，故每个前缀加末素三倍至多 \(\delta+2\alpha<5/8\)。任取固定 \(0<\varepsilon<\alpha/2\)，大于 \(X^\varepsilon\) 的素因子逐枚设槽，其下按降序刚达到 \(X^\varepsilon\) 就合成一槽，余下一槽。合槽指数最多 \(2\varepsilon\)，故同样满足前缀界。用最小/最大素因子以及去最小素因子后仍低于 \(X^\varepsilon\) 确保唯一表示。槽数有定界，留足固定余量后按 LD4 分盒，级可取严格在 \((\delta+2\alpha,5/8)\) 的数。可强制各槽避 2。对任意共同 d 截点都可作此处理，故再分部允许 \(1/(1-v(d))\) 乘子；n 端只用 1 与 \(v(n)-1\)。这里**不能**把任意 d 的绝对 \(\pi\) 误差先求和。

## 4. 必须保留的主项

设 \(M(Z)=\sum_{d\le Z,\ d\ {\rm odd}}\mu(d)/\phi(d)\)。依 [LD1 (3)](../../round86/long-divisors/ledger.md)，对任意固定 C，
\[
 M(e^y)\ll_C(1+y)^{-C}\ (y\ge0),\qquad
 \int_0^\infty M(e^y)dy=\mathfrak S_2.
\]
后一式是 \(\sum(-\mu(d)\log d)/\phi(d)\) 的分部。沿[批28 §2 (4)](../../community/batch28/smooth-tail.md)，有
\[
 M_A(X^x)=M(X^x)+\int_0^x M(X^{x-t})\,\frac{\omega(t/\alpha_X)}{\alpha_X}\,dt+O_C(L^{-C}),
 \qquad \alpha_X=v(A),\quad 0\le x\le v(D).                               \tag{7}
\]
确实，逐素反卷积保留 \(q\) 的权 \(\prod_{p^j\parallel q}(p-1)^{-j}\)，\(P^-(q)>A\)。按 k 枚大素展开，\(k=O(1)\)，重复素费 \(O(1/A)\)。每轴在对数坐标用 PNT 任意对数精度换 \(dt/t\)，对其余轴固定时 M 截后变差 \(O(L)\)；所得密度由 LD9 (8) 化为 \(\omega(t/\alpha_X)/\alpha_X\)。只用 \(\alpha_X\gg1\)，不需端点绝对不移动。

由 (7) 对 \(x=v(D)\) 先乘 L 再换 \(y=\log D-tL\)，得 \(L M_A(D)\to\mathfrak S_2 K\)。固定幂时由 \(\omega\) 在 \(>1\) 处连续及绝对可积的 M 支配。移动端时 **不能**直接在跳点取右极限，所用事实是
\[
     \log(D/A)=2L^\eta-\log 2\longrightarrow\infty .
\]
故每一固定 \(y\ge0\) 终满足 \(t=(\log D-y)/L>\alpha_X\) 及 \(t<2\alpha_X\)，密度等于 \(1/t\to2\)。若 \(D/A\) 一直有界，该结论一般不可照搬。又由 (7) 及 M 可积，
\(\int_0^{v(D)}|M_A(X^x)|dx=O(1/L)\)，故 Abel 给 \(N_A(D)=O(1/L)\)。用 \([1]\sim L/\mathfrak S_2,\ [v(n)-1]=O(1)\)，(6) 恰为 K，无附加主项。联同 (5) 证 (1)。

**数字范围。** II 档取 \((\alpha,\delta)=(.005,.614)\) 有 \(.614+.010=.624<5/8\)。依 [LD9 §4](fixed-smooth.md) 对**真实记录**的 \(j=23\) 上下筛与 Buchstab 阶乘界，
\[
 \limsup|W|
 \le200\left(\frac{b_{23}}{1-b_{23}}+\frac2{99!}\right)<10^{-61}.
\]
因 \(\delta/\alpha>100\)，可沿用 LD9 的保守 99!。此处 \(\Omega(d)\ge123\)，这不是对有大素因子的 .4 或移动取值的估价。也可取 \((.0025,.619)\) 并以 \(400\) 代 \(200\)，同一界仍够。仅对整体 W；加入任意符号子片、固定 m 或别的截断均须重验。

**有限重放。** 运行 **py -3 -B no_presieve_check.py**。取 \(X=65536,D=1024,A=128\)，\(AD=2X\)，低阶素 log 舍去至 20 位二进制，再完全可加，有理数逐行测试 (4)、\(\Lambda\) 展开、真 m 支撑及系数界。正负方向各 5708 个实际位移素数，长非零项各 4107、4089，其中重复素 d 有 1533、1470 项，含 3 或 5 的有 2811、2789 项。小例只说明不可将这些项在点态删除，不评价极限。

**归属。** 乘法反演、小权末端和固定粗记录承 [LD9](fixed-smooth.md) 及 [R88b](../literature/smooth-vector.md)，短价用上列外部定理和本组已有合并引理。这里的步骤是用最小素给 (3) 的保真小因子压缩，把 T 与 D 精确对齐，原位去除辅助预筛，同时把所有短端改用 (7)。不是早先各项收益之和，不声称首创或完成双素数定理。
