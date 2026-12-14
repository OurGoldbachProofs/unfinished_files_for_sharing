# R97r-Z · R97q 原复相：余商精确秩与粗门的真素带转移

**结论。** 沿 [R97q (6)](../lead/contract.md) 和 [q.2](../lead/contract-card.md) 的同一固定 \(h=\pm2\)、真实素数 \(n+h\)、\(Y=\exp(\sqrt{\log X})\)、原 \(C_X(t)\)、原非实 \(z\) 与原模型 \(P_Y\)。可支付 \(t\) 或 \(m=n/t\) 命中足够多指定短素带的一整块，允许保留 \(\Omega(m)\) 的确切值及任选共同的粗门；**不**是低标剩余小于 .67996531。不同于 B55/B56 的高导子频带，不改 R97q 的半级和常数。

## 1. 钉住定理与实际参数

Hughes [arXiv:2612.15815v1, p.5 Theorem 12](https://arxiv.org/pdf/2612.15815v1#page=5)，[pp.7–8 Lemma 14 与 (2.2)](https://arxiv.org/pdf/2612.15815v1#page=7)。本文只使用 Theorem 12 的**第二**个和，不把第一和的 Möbius-type 约束加到复 \(z\) 上。取原文 \(c=2,\vartheta=1/4,\kappa=1/16\)。标准起点 \(w_1=L^\kappa,\ w_{i+1}=8c w_i,\ c w_i\le L^\vartheta,\ L=\log X\)，\( \mathcal P_i=(\exp w_i,\exp(cw_i)]\cap\mathbb P\)。令 \(\varpi(n)=\#\{i:\omega_i(n)>0\}\)，\(\omega_i(n)=\#\{p\in\mathcal P_i:p\mid n\}\)。给定所需 log 精度，可取一个固定 \(K=K(A)\)，与 \(X\) 无关；\(T\) 为 \(K\) 个带号，\(\mathcal A_T\) 是各带恰取一素的乘积。

真正输入的上界是：对任意 \(|\xi(p)|\le1,\ \xi(a)=\prod_{p\mid a}\xi(p)\)（\(a\in\mathcal A_T\)），每个共同 cofactor \(s\) 内先合 a、然后对 \(1\le s\le \lfloor 2X\rfloor+|h|\) 取绝对（更外无项、无短商下限），
\[
 \sum_s\left|\sum_{\substack{a\in\mathcal A_T\\X<as+h\le2X}}\xi(a)
      \big(\Lambda(as+h)-\Lambda_Y(as+h)\big)\right|
       \ll_{A,h} XL^{-A}.
 \tag{1}
\]
用 \(x=X,\ \nu=-h,\ w=Y\)，于是 \(L^B\le Y\le \exp(L^{1-\kappa})\)；\(Y\) 的定义和 [R97q §2](../lead/contract.md#2-fixed-local-reference-including-the-progression-errors) 完全相同，\(\Lambda_Y(u)/\log u=P_Y(u)\)。把区间改为 \(X<as\le2X\) 只差 \(O_h(1)\) 个 n 值，按 \(X^{o(1)}\) 的除数价付。内和任意有界的 \(s\)-权可在 (1) 外乘；没有声称对固定 a 也成立。

作者公开实现钉到 [源码 28ea3aa5158a55520946b1fee0b41584eee14483](https://github.com/scottdhughes/chowla-shifted-primes-lean/tree/28ea3aa5158a55520946b1fee0b41584eee14483)。[AuditOpenItems.thm_cofactor_joint, 41–50](https://github.com/scottdhughes/chowla-shifted-primes-lean/blob/28ea3aa5158a55520946b1fee0b41584eee14483/src/AuditOpenItems.lean#L41-L50) 调 `JointThmCof.std`，四个显式文献参数为 `ArcsZS.FordZeta`、`ArcsMS.KhaleZF`、`ArcsMS.FordHurwitz`、`ArcsMS.SWIK`；[JointStdBody, 65–80](https://github.com/scottdhughes/chowla-shifted-primes-lean/blob/28ea3aa5158a55520946b1fee0b41584eee14483/src/JointThmCof.lean#L65-L80) 的第二支是上述绝对和，`std` 在 [975–989](https://github.com/scottdhughes/chowla-shifted-primes-lean/blob/28ea3aa5158a55520946b1fee0b41584eee14483/src/JointThmCof.lean#L975-L989) 从 low-start 体专门化到标准起点。作者 [v1.0.0 的 nanoda 复验记录](https://github.com/scottdhughes/chowla-shifted-primes-lean/blob/v1.0.0/docs/NANODA-REPLAY.md) 是该带文献假设的源定理，不是本次代入的 Lean 复验。本文是以打印 Theorem 12 为输入的纸证，不重证分析引擎。

## 2. 真同权结论

写 \(P=1_{\mathbb P},\ E(u)=P(u)-P_Y(u)\)，并沿 R97q 令
\[
 z=\frac{-1+i\sqrt{11/5}}6,\quad r=|z|=2/\sqrt{45},\qquad
 C(t)=\mu^2(t)z^{\omega(t)}
          \sum_{[d,e]=t}\mu(d)\mu(e)F(d)F(e),\quad
 F(d)=(1-\log_X d/a_X)_+.
\]
\(a_X=1/4-(\log L)^2/L\) 和另案固定半径 .212 两者可分别使用；q.2 的 .67996531 专属原移动半径。真有号差值为
\[
 HD_X=-\frac1{\Im z}\Im\sum_{X<tm\le2X} C(t)z^{\Omega(m)}E(tm+h).
\]
全程保留反方向实际素数，包含 \((t,m)>1\) 和 \(\Omega\) 的重数。设 \(Z\ge1\) 是任选的**共同**粗限，可随 \(X\) 移动。对每个目标 \(A>0\) 选 \(K\)，则
\[
 \sum_{t,j}\left|C(t)
     \sum_{\substack{X<tm\le2X,\ \Omega(m)=j\\
                         \varpi(m)\ge K,\ P^-(m)>Z}} z^j E(tm+h)\right|
       \ll_{A,h} XL^{-A},                                           \tag{2}
\]
以及
\[
 \sum_j\left|\sum_{\substack{X<tm\le2X,\ \Omega(m)=j\\
              \varpi(t)\ge K>\varpi(m),\ P^-(m)>Z}}
                 C(t)z^j E(tm+h)\right|\ll_{A,h} XL^{-A}.            \tag{3}
\]
因此对原 \(D_X\) 任选 \(A>2\) 后只余 \(\varpi(t),\varpi(m)<K\)，误 \(o(1)\)；也可在去掉的部分按原余商确切阶取绝对再付款。(2) 允许再按 t 逐行取绝对，(3) **不**作这个声称。

**清理对数及重素。** 共同改用 \(X<as\le2X\) 后，有
\[
 E(as+h)=\frac{\Lambda(as+h)-\Lambda_Y(as+h)}{\log(as+h)}
\]
除真 \(\Lambda\) 的高次素幂之外；这部分有 \(O(X^{1/2+o(1)})\) 个 n，乘任意固定个除数幂仍幂小。将 \(1/\log(as+h)\) 换为 \(1/\log(as)\) 的点差 \(O_h((XL^2)^{-1})\)，再用
\(\int_0^1 (as)^{-\sigma}d\sigma= (1-(as)^{-1})/\log(as)\)。尾差 \(O((XL)^{-1})\)，与 \(O(L)\) 输出权和普通整数除数矩相乘仍是 \(O(L^{O(1)})\)。积分内把 \(a^{-\sigma},s^{-\sigma}\) 各给本轴，皆不增范数。含任一带素 \(p^2\mid n\) 的 n 至多 \(O(X\exp(-L^\kappa))\) 个；任一展开在同一 n 的重数至多 \(\tau(n)^2\)（加 \(T\) 个数至多 \(O((\log L)^K)\)）。普通整数除数高矩和 Schwarz 足以把这一异常付到任意 log 误。这里只为正交标签剥离去带素平方，**不**要求 \(\mu^2(n)=1\)。

**(2)：首标在余商。** \(F_T(m)=1\) 定义为第一个 \(K\) 个命中带正是 T，置
\(\rho_T(v)=\prod_{i\in T}(1+\omega_i(v))^{-1}
 \prod_{j<\max T,\ j\notin T}1_{\omega_j(v)=0}\)。
除带平方后，Lemma 14 给 \(F_T(m)=\sum_{a\mid m,\ a\in\mathcal A_T}\rho_T(m/a)\)；\(\sum_T F_T=1_{\varpi(m)\ge K}\)。以任意 \(|b(t,j)|\le1\) 对偶。写 \(m=av,\ s=tv\)，使 \(\Omega(m)=K+\Omega(v)\)；粗门完全因子化。每个 T 与 \(\sigma\) 的 (1) 权为
\[
 \xi(p)=z\,p^{-\sigma}1_{p>Z},\qquad
 \Gamma(s)=s^{-\sigma}\!
    \sum_{t\mid s} C(t) z^{\Omega(s/t)}\rho_T(s/t)
           b(t,K+\Omega(s/t))1_{P^-(s/t)>Z}.
\]
这是合并**所有**真实 t 后的同一 s 权，而不是先对 t 各花一次误差；\(|\xi|\le r<1,\ |\Gamma(s)|\le\tau(s)\) 因 \(3r<1\) 和每素三种 lcm 成员选择。先截 \(\tau(s)\le L^{D}\)，于是 (1) 只损 \(L^D\)。截外 \(\tau(s)>L^D\) 强迫 \(\tau(n)>L^D\)；用 \(L\sum_{n\asymp X}\tau(n)^2 1_{\tau(n)>L^D}\ll XL^{8-D}\)，以及 T 的个数。取 \(D>A+12\)，(1) 的精度预先取 \(A+D+4\)；K 随此精度固定，\((\log L)^K=o(L)\) 无循环。对 b 逐项择共轭相位即 (2)。

**(3)：首标在原 t，其余 m 低标。** 保留对偶 \(b(j)\)，并只让 \(\varpi(m)<K\)。令 \(\mathcal F(t')=(1-|t'|/a_X)_+\)，其 Fourier 核 \(\widehat{\mathcal F}(u)=a_X(\sin(\pi a_Xu)/(\pi a_Xu))^2\) 非负且积分恰 1。原 \(F(d)=\mathcal F(\log_X d)\)。展开两份 \(F\) 后的 \(C(t)\) 被 Fourier 双积分正式表达为
\[
 C(t)=\iint\widehat{\mathcal F}(u)\widehat{\mathcal F}(v)\ \mu^2(t)
       \prod_{p\mid t} c_{u,v}(p)\,du\,dv,\quad
 c_{u,v}(p)=z\{-e(u\log_Xp)-e(v\log_Xp)+e((u+v)\log_Xp)\}.
\]
三项分别是 \(p\) 只属 d、只属 e、同时属 d,e，最后一正号。于是 \(|c_{u,v}(p)|\le3r<1\)，**不**需要截 Fourier 高频。此处 t 可以遍历 n 的所有除数，因为 Fourier 积分还原的 \(C(t)\) 在原半级截点外为零；没有在积分内假设 t 仍短。现在从 t 抽首 \(K\) 带 \(a\)，\(t=ad,\ s=dm\)。除带平方外 \((a,d)=1\)，取
\[
 \xi(p)=c_{u,v}(p)p^{-\sigma},\qquad
 \Gamma(s)=s^{-\sigma}\!
 \sum_{d\mid s}\mu^2(d)\Big(\prod_{p\mid d}c_{u,v}(p)\Big)
  \rho_T(d)\ z^{\Omega(s/d)} b(\Omega(s/d))
       1_{\varpi(s/d)<K,\ P^-(s/d)>Z}.
\]
仍 \(|\Gamma|\le\tau(s)\)，且 \(m=s/d\) 的精确真标签未变。不论原 \(m,t\) 是否共素均可。完全同价使用 (1)，两次 Fourier 的总绝对质量为一。t 侧与 (2) **互斥先切**，故无重复支付。对 b 逐 j 择相位得 (3)。

## 3. 真实非空示例与停止线

在 t=1 行，\(C(1)=1\)。冻结 T 为最先 K 个带，取 \(a\in\mathcal A_T,\ b\in\mathbb P,\ X<ab\le2X\)。b 自动在全部带之上，\(m=ab\) 有确切 \(\Omega(m)=K+1\)，且由 m 唯一恢复 a 与 b。若 \(Z\) 取低于首带，此子族同样入 (2)。它在真 \(ab+h\) 为素时不是只有形式量：以 (1) 在 s=b 上取素指示，去输出素幂和输出 log 如上；输出模型以 Bonferroni 阶 \(2\lceil(\log L)^2\rceil\) 展开 \(Y\) 筛，再以 ordinary BV 在 **真 b** 轴上付 \(d\le Y^{2\lceil(\log L)^2\rceil}=X^{o(1)}\)，所有 d 与 a 互素（已在 a 的素因子自动许可）。奇 d 的类为 \(-h\bar a\)，2 则因两侧皆奇不进筛。主密度 \(\mathfrak S_2\prod_{p\mid a}(p-1)/(p-2)=\mathfrak S_2(1+o(1))\)，误随 \(\sum_{a\in\mathcal A_T}1/a=O_K(1)\) 汇总。两向各得 \(((\log 2)^K+o(1))H\) 条，原行复权是非零的 \(z^{K+1}\)。这只是标记层的一个真子样本；不当作原弱门额外候选或剩余上界。

**未付者：** \(t=1,m\in\mathbb P\) 全不命中足够带；[R97ℓ](../lead/annulus.md) 的每个固定 k 的幂粗 \(P^-(n)>n^{e^{-14k}}\) 更使任何正因子 t,m 皆无标，不能改变先 X 后 k。\(Z\) 若高于所有带，(2) 字面为空；(3) 仍可在 t 有标时对真实粗 m 用，但不能碰幂粗 n。真实近半未标仍存在，(2)–(3) 不能把小模几何收支变成独立的 \(\Omega\)-TV。

| 邻近接口 | 最早不匹配点 |
|---|---|
| 同作者 [v1 Theorems 3,7](https://arxiv.org/pdf/2612.15815v1#page=3) | 不要求命中，但 t=1 即使取最合适的 \(F=r^{\Omega}\)、\(\delta=r\)，除输出 log 后只得 \(O(XL^{-2+r/2+\eta})\)，超 H 一个 \(L^{r/2+\eta}\)。任何准用 \(F\ge|z|^{\Omega}\) 的 \(\sum F(p)/p\) 同时至少 \(r\log L-O(1)\)、\(\delta\log L-O(1)\)，故其通用右式不能通过另选 \(F,\delta\) 把这段幂余补出。若再加固定幂粗，(1.1) 在小素段迫 \(\delta=0\)，仍只给 \(O(H L^\eta)\)。|
| 同作者 [Corollary 11](https://arxiv.org/pdf/2612.15815v1#page=4) | 精确 \(\Omega\) 的一般差仍大；渐近需 \((j-1)/\log\log X\) 在 \((0,3)\) 的固定紧子集，不能读 q.2 的固定 \(j=1,2,3\) 真层。|
| Ford [arXiv:2408.03803v4, pp.3–4 Theorems 1–2](https://arxiv.org/pdf/2408.03803v4#page=3) | BV 给 \(Z(1/2)\)，可把 \(p+h\) 的小素记录真正做到 log 小 TV；但变量只是 \(p\le y\) 的算术标记，不观察大素余商的整个 \(\Omega\)，对固定幂 \(y=X^\epsilon\) 的首误还不随 X 衰减。|
| [R97s (6)](../lead/hyperbola.md#4-a-complex-band-centred-at-2-on-actual-shifted-primes)；[社区 ABL 实入口](abl-entry.md) | 前者 \(z_X\to2\)、全 n 的正倾斜秩而非 q 的固定 \((-1+i\sqrt{11/5})/6\) 和逐模余商；后者素轴误差够，但连模内额外余商权也没有。|

所以本轮不是再上裸 AP 层或改中心，而是**同样本的真权子族已付、无标整块仍开**。没有更改 .67996531、未发题、未跑 Lean。
