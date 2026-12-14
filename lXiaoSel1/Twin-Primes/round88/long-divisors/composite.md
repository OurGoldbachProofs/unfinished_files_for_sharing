# R88 LD8 · 消去长素模：只留合数模的真素有号余量

**范围。** 固定 \(h=\pm2\)，逐个方向。纸笔归约与一个可控的补偿项，不是双胞胎定理。与 [LD7](../../round87/long-divisors/complementary.md) 的带权 R 预算分开；这次**直接**作用于未加权的双素数。核心只需 [LD2 §§2–4](../../round86/long-divisors/rough.md) 的短端 BV、Mertens、PNT 和初等上筛。§5 的附加数值上界另用项目内高阶分布；可以删掉它，不影响恒等式、支撑及充分条件。

## 1. 命题

取 \(I=(X,2X],\ L=\log X,\ v(z)=\log z/L,\ P=1_{\mathbb P},\
 \mathfrak S_2=2\prod_{p>2}(1-(p-1)^{-2}),\ H=\mathfrak S_2X/L^2\)，
\([b]=H^{-1}\sum_{n\in I} b(n)P(n+h)\)，\(B=[P]\)。两向的 B 只差 \(O(1/H)\)。令 \(u=u(X)\to\infty\) 为任意满足 \(u\le\log L\) 的速度，并设
\[
 r=g=\lceil\log u\rceil,\quad s=u/2-4r-7,\quad
 a=(s-g)/u,\quad b_0=4r+7+g,\quad
 Y=X^{1/u},\quad D=Y^s,\quad A=Y^{s-g}=X^a.
\]
记 \(J(n)=1_{P^-(n)>Y}\)，\(J(1)=1\)。考虑
\[
 \boxed{\displaystyle W_h=
 \frac{-1}{HL}\sum_{\substack{dm\in I,\ d>D,\ m>Y\\ P^+(d)\le A}}
 J(dm)\,\mu(d)\left(1+\sum_{p\mid d}\frac{v(p)}{1-v(p)}\right)
               \log m\,P(dm+h) .}                                        \tag{1}
\]
这里 p 始终是素数。d 必为**合数**而非素数，\(n=dm\) 至少三枚素因子；正向借款只来自 \(\Omega(d)\ge3\) 为奇的行。还有
\[
 P^+(n)\le\max(A,2X/D)=X^{1/2+o(1)},\qquad
 X^{1/2-o(1)}<d<2X/Y .
\]
借款和还款均只对**真实的 \(dm+h\) 素数**计算。再记非负量
\[
 G_h= \frac1H\!\sum_{\substack{n=Qpt\in I,\ Q>A,\ Y<p,t\le A\\
                   Q,p,t\ {\rm distinct\ primes}}}
          P(n+h)\,\frac{v(p)v(t)}{1-v(p)} .                                \tag{2}
\]
p,t **有序**；Q 唯一。则
\[
 \boxed{\displaystyle B=2-\log2-W_h+G_h+o(1),\qquad 0\le G_h\ll1.}         \tag{3}
\]
因此 \(\liminf W_h<2-\log2=1.30685281944\ldots\) 是充分条件。**未知**；这是新余量的门，不能直接与 LD2 的 1 或 R 的 .71512 比较。若举例只证到 \(1.3068528\)，按 (3) 仍有严格余量。若用绝对值逐项上估，沿 LD2 §4 仅给 \(O(u^2)\)，不足；(3) 本身只给有号 \(O(1)\)，不保证有利常数。

## 2. 翻转标记：对素商恰好相抵

定义只在 1 和素数有支撑的系数
\[
 c(1)=-1,\qquad c(p)=
 \begin{cases}
 0 & p\le Y,\\
 v(p)/(1-v(p)) & Y<p\le A,\\
 -1 & p>A.
 \end{cases}
 \qquad \lambda=\mu*c .
\]
每个 d 用真正的 Dirichlet 卷积，**无**互素附加条件。\(d\le2X\) 时
\(\left|\lambda(d)\right|\le 1+\sum_{p\mid d}|c(p)|\le 1+3v(d)\le5\) 终成立，因为 \(a>1/3\)。全项
\[
 U=\left[J(n)\sum_{d\mid n}\lambda(d)v(n/d)\right]
   =\left[J(n)\sum_{z\mid n} c(z)\Lambda(n/z)/L\right]
   =-B+o(1).                                                              \tag{4}
\]
第一步是 Möbius 反演。为证明末步，凡 n 粗但不平方自由，数量
\(O(X\sum_{p>Y}p^{-2}+\sqrt X)=O(X/Y+\sqrt X)\)。有权计数仍为 \(o(H)\)，用 Cauchy、\(\sum_{n\le2X}\tau(n)^2\ll XL^3\) 和 \(Y\) 快于 L 的任意固定幂。以后按需删去、补回这一集合，代价均已包括。

对平方自由 n，素数 n 给 \(-v(n)=-1+O(1/L)\)；由通常二线性式上筛 \(B\ll1\)。三素以上给零。对真半素 \(n=pQ,\ p<Q\) 只有 Q 能大于 A，或二者皆大于 A，因为 \(A^2<X\)。在 \(Y<p\le A<Q\) 的行，右端两标给
\[
        c(p)v(Q)+c(Q)v(p)
        =\frac{v(p)}{1-v(p)}(v(n)-1)=O(v(p)/L).
\]
按固定 p 对 \(Q,pQ+h\) 上筛，其 \(Q\asymp X/p\gg\sqrt X\)，真实行数 \(O(H/p)\)。特殊局部因子 \(p\) 的损失有界，\(\sum_{p\le A}v(p)/p\ll1\)。两大素例外只需 \(A<p\le\sqrt{2X}\)，倒数质量 \(O(b_0/u)\)；按同一上筛其全部代价消失。含 \(p\le Y\) 的半素原就不需计入 (4)。这证明了 (4)。

上筛的统一性也可直接从 LD2 §4 的整数证法得到。对固定奇粗 k、\(X/k\ge X^{.35}\)，筛整数 z 使 \(z,kz+h\) 均素；对全部 \(p\le X^{1/1024}\) 取两根，2 只一根，\(p\mid k\) 的奇素去掉第二根。局部损失 \(\prod_{p\mid k}(p-1)/(p-2)=1+o(1)\) 因 \(\Omega(k)=O(u),p>Y\)。用该节偶截 r=32 的上多项式，筛误常数有界，取整 \(O(X^{268/1024})\ll X/(kL^2)\)。这也证明以下用到的 \(O(H/k)\) 估计。

## 3. 短端的 −1 是一个必须保留的边缘

设 \(U_{\le D}\) 是 (4) 截 \(d\le D\) 后的量。[LD2 §§2–3](../../round86/long-divisors/rough.md) 同一上下多项式给
\[
 U_{\le D}
  =u e^{-\gamma}\!\sum_{d\le D}\frac{J(d)\lambda(d)}{\phi(d)}
                            (1-v(d))+o(1),                              \tag{5}
\]
\(\gamma\) 为 Euler 常数。这里短 d 上任意一致有界的系数都可以，因 Y-光滑筛模与 d 在合模中唯一恢复，先用**绝对** BV 再作选择。粗 d 的倒数权总质量至多
\(\prod_{Y<p\le D}(1+ p/(p-1)^2)\ll u\)，故 LD2 的任意负 u 幂筛损仍够。用同一上界，于 \(0\le H_1(d)\le 5\) 也有
\[
 \left[J(n)\sum_{d\mid n,\ d\le D}H_1(d)\right]
 \ll u\sum_{d\le D}J(d)H_1(d)/\phi(d)+o(1).                              \tag{6}
\]

展开 \(\lambda\)。在 \(d=pt\) 以 \(\phi(p)\phi(t)\) 代 \(\phi(pt)\) 的相对误差至多 \(1/Y\)，按绝对费 \(O(u^2(1+\log u)/Y)=o(1)\)。LD2 (8)
给 \(F_Y(z)=\sum_{t\le Y^z}J(t)\mu(t)/\phi(t)=\rho(z)+O((1+s)^2/\log Y)\)
在 \(0\le z\le s\) 一致，\(\rho\) 是 Dickman 函数。对 t 分部求和，含 t=1，得到
\[
 \begin{split}
 k(w)&=e^{-\gamma}\left[(u-s)\rho(s-w)+\int_0^{s-w}\rho(z)dz\right],\\
 U_{\le D}
 &= -k(0)+\sum_{Y<p\le D}\frac{c(p)}{p-1} k(\log_Yp)+o(1).
 \end{split}                                                             \tag{7}
\]
同 [R87 混标 §3](../../round87/literature/edge-mix.md)，但现在素标下限为 Y，系数仍有界。每素误差 \(O(u(1+s)^2/\log Y)\) 乘倒数和 \(O(1+\log u)\) 可付。

* \(0\le w\le s-g\) 时，\(\rho(z)\le1/\lfloor z\rfloor!\)，\(\int_0^\infty\rho=e^\gamma\)，故 \(k(w)=1+O((u+2)/g!)\)。无标给 \(-1+o(1)\)，小素标给 \(\int_{1/u}^a dt/(1-t)+o(1)=\log2+o(1)\)。
* \(A<p\le D\) 时 \(c(p)=-1\)。此处不可把 k 换成 1。用 Mertens 和 \(k\) 的 \(O(u)\) 变差（两项各自单调）可改成
\[
 -e^{-\gamma}\int_0^g
     \frac{(u-s)\rho(z)+\int_0^z\rho}{s-z}\,dz+o(1)=-1+o(1).
\]
分母上 \((u-s)/(s-z)=1+O(b_0/u)\)，第二项 \(O(g/u)\)，给出所列极限。这里 Mertens 误差 \(O(u/\log Y)\) 足够。

故 \(U_{\le D}=\log2-2+o(1)\)。直觉是原短端需要一个负符号，而大素标从 D 以下极薄的一带又拿走一个单位；不是把两个完整除数恒等式相加。

## 4. 长端的真三素补偿与遗漏付费

在平方自由 n 上，\(d>D,\ P^+(d)\le A\) 的权正好是 (1) 的系数；\(m=1\) 被 log 消掉。若 \(P^+(n)>2X/D\)，则 n 中去掉该最大素后余积 \(<D\)，不可能有这类 d。就算 n 不平方自由，(1) 自身也有同一支撑结论（最大素不整除 d，必须整除 m）。其余长项看 n 中有几枚 \(>A\) 的大素。

**恰一枚 Q。** 写 \(n=Qz\)，所有 \(P^+(z)\le A,\ Q\nmid z\)。对 \(b\mid z\)，
\[
 \lambda(Qb)=-\sum_{p\mid b}c(p)\mu(b/p)
 \quad\Longrightarrow\quad
 \sum_{b\mid z}\lambda(Qb)v(z/b)
       =-\sum_{p\mid z}c(p)\Lambda(z/p)/L.                               \tag{8}
\]
原 \(-\mu(Qb)\) 与 \(c(Q)\mu(b)\) 精确相消。这是对**所有** b 的式子。右端只剩 z 为两枚不同小素的真计数，恰为 \(-G_h\)。在长端调用 (8)，须还回遗漏的 \(Qb\le D\)。此时
\(A<Q\le D,\ b\le Y^g,\ |\lambda(Qb)|\le2g/u\)；条件 \(Q>A\) 使 Q 唯一。用 (6) 去掉 n 上额外选择后该价至多
\[
 \ll u\frac gu\left(\sum_{A<Q\le D,\ Q\ {\rm prime}}\frac1{Q-1}\right)
         \left(\sum_{b\le Y^g}\frac{J(b)}{\phi(b)}\right)+o(1)
 \ll g^3/u+o(1)=o(1).
\]
这里大素倒数质量 \(O(g/u)\)，粗 b 的倒数和 \(O(g)\)。不需要在 m 上取有号的素数分布。

**两枚 \(Q_1<Q_2\)。** 至多两枚，因 \(A^3>2X\) 终成立。写 \(n=Q_1 Q_2 z\)，\(z\le2X/A^2\le Y^{2b_0+1}\)。去掉所有轴切口后，按 \(Q_1,z\) 固定，用 §2 上筛真 \(Q_2,Q_1z Q_2+h\)，因为 \(X/(Q_1z)\ge A/2\)。每行长除数绝对价 \(O(\tau(z))\)，总归一损失
\[
 \ll \sum_{A<Q_1\le\sqrt{2X}}\frac1{Q_1}
     \sum_{z\le Y^{2b_0+1}}\frac{J(z)\tau(z)}z
 \ll b_0^3/u=o(1)
\]
（第一和只取素数；第二和以 \(\prod_{Y<p\le Y^{2b_0+1}}(1-1/p)^{-2}\) 上包）。因此
\(U=U_{\le D}+W_h-G_h+o(1)\)，与 (4) 合得 (3)。由 §2 上筛真 \(Q,ptQ+h\)，
\(G_h\ll(\sum_{p\le A}v(p)/p)^2\ll1\)。此处没有偷偷把三素的 Λ 项换成平均密度。

## 5. 可选的还款上价与复验

取 [R76c (1)](../../round76/correlation/cap.md) 的同一三素输入上筛 \(K<3.243310\)。原文数值例从 .265 起，这里须另作转移。先限 \(v(p),v(t)\ge\epsilon>0\)，用两形上筛可知丢失的 G 质量 \(O(\epsilon)+o(1)\)。在每个固定指数小盒中最小真素轴在 \([\epsilon,.26]\)（因为 \(Q>A,\ v(p)+v(t)\le.5+o(1)\)），可原样作 R76c §1 的粗 SW 轴；先取其内部 \(\delta\ll\epsilon\)，余两素乘积的系数重数至多 2。使用原文 §2 调槽仅要求正裕量的轴 \(\le1/3+\delta\)，不需 HB3 对半分支。比较中的 \(1_{(n,d)=1}/\phi(d)\) 在应用后去掉：原权每模 \(L^{O(1)}\)，对每一个真三素 n，模 d 有公因子的倒数总损失 \(O(L^{O(1)}\sum_{p\mid n}1/p)\ll L^{O(1)}X^{-\epsilon}\)。这不用假定真 n 的各素因子均超过上筛截止。先用固定小盒上包边界再缩网，权也由小盒上角逼近；最后 \(\epsilon\downarrow0\)。普通 PNT 对 p,t 后对 Q 求和，含 p,t 两种顺序得
\[
 \limsup G_h\le K
 \int_{\substack{x,y>0\\x+y<1/2}}
       \frac{dx\,dy}{(1-x)(1-x-y)}
 =\frac K2(\log2)^2 .
\]
于是 \(\limsup W_h<2.085982\)，还高于 1.3068528，**不是**所需的真有号节省。不能拿这一上价当作补偿项 G 的下界。

运行 **py -3 -B composite_check.py**。数值门用 \(\log2=2\operatorname{atanh}(1/3)\) 有理区间向外取整。有限例 \(X=2^{18},Y=2,A=89,D=481\) 是人工小阈值，不拟合渐近参数；在真实两向位移素数行、平方自由 n 上，以每个小标 \(c_i\) 与每个 \(\log p\) 为形式符号，按整数系数逐行验证全和、切短和 (8) 含漏项的等式。两向恰一大素各有 12301、12332 行，其中漏项非零 208、209 行，真三素补偿 3979、4042 行。不可据此删除漏项而不估价。
