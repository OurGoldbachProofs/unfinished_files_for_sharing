# R92r-B · 一张无限的假素表，两向共用：无号 .5469，有号 .0277

**对象。** 输入 n 的所有因子与奇偶都是真值。只把输出 \(P(n+h)\) 换成一个布尔值。用 [R92r-A](flat-barrier.md) 的 Chebyshev 补偿和 [R91r-D](../../round91/repository/boolean-barrier.md) 的双向抽样。标记分解允许把有号输入因数从后者的 \(10^{-6}\) 移到 \(1/36\) 以下，并用一张表处理所有 X；代价是**不再**要求所有合数层内部都有正密度。这是真筛信息的反测，不是原始素数的反例。

## 1. 同一表的测试

沿 R92r-A §1 记 \(D\ge4,\ l=D^{-2},\ b=e/D^2,\ T=e/D\)，下面的 \(e\) 是自然常数。令 \(P\) 为真素指示，\(h=\pm2\) 各自；\(L=\log X,\ \ell=\log L,\ u=\ell/\sqrt{\log\ell}\)，
\(\mathfrak S=2\prod_{p>2}(1-(p-1)^{-2})\)，\(H=\mathfrak S X/L^2,\ I=(X,2X]\)，\([G]^*_h=H^{-1}\sum_{n\in I}G(n)P^*(n+h)\)。

存在固定 \(P^*:\mathbb N\to\{0,1\}\)，不依赖 X 或 h，使每个距离 2 的真素与星点不相邻，任意两星点也不相邻：
\[
 P(n)P^*(n+h)=P^*(n)P^*(n+h)=0 .
\]
星点个数 \(\sum_{j\le X}P^*(j)\sim X/L\)，且大 j 的星点全有
\(P^-(j)>j^{3/u(j)}\)，其中 \(u(j)\) 用 j 代 X。对 \(A_h(n)=P^*(n+h)\log(n+h)\)，一切固定 \(0<\nu<1-T,\ 0<\alpha<l\) 与 \(B>0\)，同时有
\[
 \sum_{\substack{n\in I',d\mid n\\3\nmid n}} \xi(n) A_h(n)=
 \begin{cases}
  {\bf1}_{(d,6)=1}|I'|/(2\varphi(d))+O_B((X/d)L^{-B}),
                   &\xi=1,\qquad d\le X^\nu,\\
  O_B((X/d)L^{-B}),&\xi=\mu,\lambda,\qquad d\le X^\alpha .
 \end{cases}                                                          \tag{1}
\]
在所有子区间 \(I'\subset I\) 上一致，常数可依固定参数。若只要求**一个** h 的真素×星消失，可不用 \(3\nmid n\) 而换主项为 \({\bf1}_{2\nmid d}|I'|/\varphi(d)\)。这里是输入倍数 \(d\mid n\)，不是任意剩余类，不是 \(d\mid n+h\)。

此外对 \(C_j(n)=\Lambda_j(n)/\log^j n,\ R_t(n)=\sum_{d\mid n}\mu(d)(t-\log_n d)_+\)，有
\[
 [C_j]^*_h=j-e_j+o(1),\qquad
 [1_{3\nmid n}R_t]^*_h=1+o(1)\quad(0<t<1-T),                          \tag{2}
\]
固定阶 j 与固定 t，\(e_j\) 即 R92r-A (6) 的正亏损（\(e_1=1\)）。对 \(1/4<\beta<1/2\) 且 \(\beta>b\)，设 \(T_\beta^*=\sum_{n\in I,P^-(n)>X^\beta}P^*(n+h)\)，\(C_\beta^*\) 再限 \(\Omega(n)=2\)（与 (2) 的整数下标不同），则
\[
        T_\beta^*=C_\beta^*,\qquad
        C_\beta^*/H\longrightarrow 2\log\frac{1-\beta}\beta .           \tag{3}
\]
例如 \(D=6\) 同时可用 \(\nu=.5469,\ \alpha=.0277\)；按 [R75 的原输入窗](../../round75/repository/same-sample-upper.md)，\(\beta=.302,.30438\) 的星表极限分别是 \(1.675584170775\ldots,\ 1.653053226833\ldots\)。两向分别成立，不相加。真实 \(C_\beta\) 的上界不等于 (3)；这里仅解释为什么只用这些输入倍数及部分层量不能区分素点。

## 2. 哪些上游估计真正需要

将输出 j 划入固定的 \((U,2U],\ U=2^r\)，用 \(w=U^{4/u(U)},\ V(w)=\prod_{p\le w}(1-1/p)\)，
\(W(j)={\bf1}_{P^-(j)>w}/V(w)\)。每个 I 平移后只涉常数个 \(U\asymp X\)，以下在各分段单独证明，约定 j 总在本段。由 [R89b §§1–2](../../round89/literature/nested.md)、[R89c (2)](../../round89/literature/riesz-realization.md)：
* 对任何固定 \(\eta>0,\ q\le X^{1-\eta}\)，
\[
 \sum_{n\in I',q\mid n}W(n+h)
  =1_{2\nmid q}|I'|/\varphi(q)+O_B((X/q)L^{-B}),\qquad
 \sum_{n\in I',q\mid n}\lambda(n)W(n+h)\ll_B (X/q)L^{-B}.                \tag{4}
\]
这里取 \(n=qv\)，预筛的合成模为 \(X^{o(1)}\)，在 v 的实际长度调用 [R3 无中心 BV](../../round03/literature/liouville-short-divisor-barrier.md)；\(\lambda(q)\) 只是一常数。前后截断的误差用正计数付。只要 v 的尺度为固定正幂即可，不要求沿所有 q 同时应用一次 BV。
* 对固定有限层，方自由 n 的全部素因子 \(>X^\epsilon\)，其中 \(\epsilon>0\) 固定。若形状 \(x(n)=(\log_n p:p\mid n)\)，则 \((L/(\mathfrak S X))\sum_I W(n+h)\) 的形状测度在这些内区趋于
\(\nu_k=dx_1\cdots dx_{k-1}/(k!\prod_i x_i)\)，\(k=1\) 是素点。这里及下文坐标对称。分段后质量按长度相加；实证是留一枚真素轴作 BV，其他素用 PNT，盒逼近可对有限超平面间断测试使用。对 \(u^{-1}1_{P^-(n+h)>w}\) 则有 [R89c (3)](../../round89/literature/riesz-realization.md) 的末大素上价。

补齐两个展开。奇 q 时令
\[
 M(q)=\frac{\mu^2(q)}q
       \prod_{p>2,\ p\nmid q}\left(1-\frac1{p(p-1)}\right).
\]
对同一 q 范围和同一误差，
\[
 \sum_{n\in I',q\mid n}\mu(n)W(n+h)\ll_B(X/q)L^{-B},\qquad
 \sum_{n\in I',q\mid n}\mu^2(n)W(n+h)
              = M(q)|I'|+O_B((X/q)L^{-B}).                           \tag{5}
\]
偶 q 两项全零。不方自由 q 无需算。方自由时对两项分别展开 \(\mu=\lambda\mu^2\) 或单独 \(\mu^2\)，对奇 \(s\le X^{\eta/4}\) 调用 (4) 于 \([q,s^2]\le X^{1-\eta/2}\)，系数 \(\mu(s)\)。有
\[
  \sum_{\mu^2(s)=1}q/[q,s^2]\ll L,\quad
  \sum_{\substack{s>K\\\mu^2(s)=1}}q/[q,s^2]
       \le K^{-1/2}\zeta(3/2)\prod_{p\mid q}(1+p^{-1/2}).
\]
拆 \(s=s_1s_2,\ s_1\mid q,(s_2,q)=1\) 即得，第二式中末积 \(X^{o(1)}\)。故筛后真尾乘 \(W\ll L\) 或主项尾乘 \(O(\log(2qs))\) 都有幂省（后者可用 \([q,s^2]/\varphi([q,s^2])\ll L\) 在 \(s\le X\)，更远处按 dyad 合并）。Euler 展开中 \(p\mid q\) 只升一幂，付 \(1-1/p\)，与 \(1/\varphi(q)\) 合并正是 \(1/q\)，得 (5)。

## 3. 保持标记的原空间端点

取 [平表 §2](flat-barrier.md) 同一
\[
 k(n)=\#\{p\mid n:n^l<p\le n^b\},\qquad
 A(n)=1+\lambda(n)F(k(n)).
\]
\(0\le A\le2,\ A(p)=0\)，这里**不用**平表 §5 的二值化。先对 \(W(n+h)A(n)\) 作单向、不排 3 的期望计算。无号项展开 (3)（指平表的 Newton 式），固定 r 枚不同标记素的无序积 \(R\le(2X)^T\) 后，截出单区间 \(I_R\)，扰动用 (4) 第二式，\(q=[d,R]\ll X^{\nu+T}\)。原标记合价 \(d\sum_R1/[d,R]\ll_D1\)，余量充分。无号主项来自 (4) 第一式。

有号时 \(\alpha+T<1\)，且 \((d,R)=1\)。两种基线 \(\xi=\lambda,\mu\) 用 (4)、(5)。乘扰动后分别为 1 与 \(\mu^2\) 乘 F，用 (4)、(5) 无号主项；对奇 d，它们各自对原 d 的相对标记乘子为
\[
      \prod_{p\mid R}\frac1{p-1},\qquad
      \prod_{p\mid R}\frac{p-1}{p^2-p-1}.                           \tag{6}
\]
d 非方自由时第二基价为零，仍按零乘右式。两者逐 p 均为 \(1/p+O(1/p^2)\)。因此固定实位置 \(v\in I'\) 后，v 对应 r 标记乘子的和都是 \(1/r!+O_{D,B}(L^{-B})\)，因为 \(\log(b/l)=1\)，正是平表 (4) 的同一分部。故常数项及所有 r 标记之和按 \(\mathbb EF({\rm Pois}(1))=0\) 消掉。不能先把 \(n^l,n^b\) 直接冻结到 X。以上允许 \(3d\) 代 d，于是减去 \([3,d]\) 的公式就给 (1) 的主项与误差。

每对 \(j,j'=6t\pm1\) 的两个星点边际为
\[
        \Pr(P^*(j)=1)=\frac{W(j)}{\log j}\,A(j') .
\]
若做单向，则把 \(A(j')\) 换成 \(A(j-h)\)。每对取一枚独立均匀随机数，左点和右点事件各占 \([0,1]\) 的左、右端，其余位置均为零；全部有限小对舍去。边际 \(O(1/u(j))\)，故一对不可能同时出现，相邻的其他候选已被 3 剔除。双向时 \(3\nmid n,\ j=n+h,\ W(j)>0\) 必有 \(j'=n\)，故期望计算生效。无素性和无两星性逐点严格；不要求 \(P(j)P^*(j)=0\)。

按对合并，每个 (1) 测试的独立项振幅平方和 \(O(L^2X/d)\)。共同的偏差上界可取 \(O(L^2\sqrt{X/d})\)，Hoeffding 对整 X、所有端点、d、h 的失败概率可求和。Borel–Cantelli 给一条无限表；任意实端点用整数相邻窗或端点取整。用 d=1 合并双向无号式，两个样本恰好分占 \(j\equiv1,5\bmod6\)（端点 \(O(1)\)），得星点总数断言。

## 4. 逐层代入，非只有均值

对第 k 个形状层的内区，去掉 \(\log(n+h)\) 的公共尺度后，星测度为
\[
   (1+(-1)^k F(K(x)))\,d\nu_k(x),\qquad
   K(x)=\#\{i:l<x_i\le b\}.                                         \tag{7}
\]
这是 §2 的留末真素轴公式，已截内区时 \(3\nmid n\) 自动。有限超平面分段没有边界原子，素点则直接由边际零处理。注意 (7) 的扰动不是紧支。要推出 (2) 中的 \(C_j\)，用 \(0\le C_j(n)\le \min(1,j\log_n P^-(n)),\ C_j(n)=0\) 若 \(\omega(n)>j\)。普通及星表均可截内区：

* \(n/\operatorname{rad} n>X^{1/4}\) 有 \(>X^{1/8}\) 的平方根因子，先以计数舍掉。固定 \(2\le k=\omega(n)\le j\) 时至少有一个只出现一次的素因子 \(s\ge X^{1/(2k)}\)，否则所有重素的全贡献至多 \(X^{1/2}\)，其余不足 \(X^{1/2}\)。
* 取 \(0<\epsilon<1/(2j)\) 再趋零。若 \(p=P^-(n)\le X^\epsilon\)，用 [R89c (3)](../../round89/literature/riesz-realization.md) 对 s 作末素轴（只用星边际 \(\ll u^{-1}1_{P^->w}\)，含 \(3\mid n\)），其余各素按所有重数求倒数和，得到归一化总价
\[
 \ll_j \sum_{p\le X^\epsilon}\frac{\log p}{L(p-1)}
       \left(1+\sum_{p\le q\le3X}\frac1{q-1}\right)^{k-2}
 \ll_j\epsilon(1+|\log\epsilon|^{k-2}).
\]
普通整数用 \(L/X\) 归一化及 s 的普通素数上界给同一式。k=1 的非素幂层、内区重素均按大平方舍去。

所以 \([C_j]^*_h\) 的期望与普通实权 \((L/X)\sum_I C_j(n)A(n)\) 之差趋零；后者由平表 (2) 得 \(j-e_j+o(1)\)，不是把普通 \(\lambda\) 均值误作带 \(W(n+h)\) 的均值。固定 j 的有界权可同时按 §3 集中；先整 X 再移端。

对 \(3\nmid n\) 的 \(R_t\) 直接在 (1) 先按 d 分部，取 \(t<\nu<1-T\)，积分主项为
\[
 \frac{1}{2H}\int_I\frac{dv}{\log(v+h)}
       \sum_{(d,6)=1}\frac{\mu(d)}{\varphi(d)}(t-\log_v d)_+.
\]
各 d 插权有界变差，任意对数余项足以求和。内和为 \((2\mathfrak S+o(1))/\log v\)：Dirichlet 级数
\(\prod_{p>3}(1-p^{-s}/(p-1))=\zeta(1+s)^{-1}B(s)\)，其中 B 在 \(\Re s\ge-1/4\) 绝对收敛，\(B(0)=2\cdot(3/2)\prod_{p>3}(1-1/(p-1)^2)=2\mathfrak S\)。卷积后用 PNT 给 \(\sum\mu(m)(y-\log m)_+/m\to1\) 且有界，支配收敛即得。故前面的 \(1/2\) 恰好抵消；本式未对 \(3\mid n\) 开票。

最后 \(P^-(n)>X^\beta,\ \beta>1/4\) 使 \(\Omega(n)\le3\)。\(\beta>b\) 使 \(k(n)=0\)，故 A 在奇数重数上是零，偶数重数上是 2；这里“奇数重数”指 \(\Omega(n)\) 奇。合并 (7) 与重素删除即得 (3)，因二素层总质量为
\(\frac12\int_\beta^{1-\beta}dx/(x(1-x))=\log((1-\beta)/\beta)\)。
对所有固定 \(\beta\) 可先取有理端点、用单调性及极限连续性夹逼。这个诊断也给出明确的弱点：**任一真实奇层正价**都会排除对应完整假表；更一般的表未被排除，不可反推真素对。
