# R97r-AH · 动宽下的真模微部绝对误差

**RIGOROUS_PARTIAL_RESULT（纸证，待非作者核）。** 把 [R97z.1](../lead/moving-wall.md) 的移动超半分布与 [LD59 §2](../long-divisors/rough-moduli.md) 的正调和 Selberg 平方接起来。新的桥是先让 **\(F-P=E\) 的短乘子有号行消掉**，不在 LD58/59 母定理中把固定 \(\lambda,\eta\) 换成趋零。能保真素与原固定 \(h\)；不声称所有长模或任意余商权都给逐行分布。

## 1. 有号自由商的短系数，现在是真素

固定 \(h=\pm2\) 之一，\(L=\log X,\ 0<\tau<1,\ \Delta=L^{\tau-1},\ D=\sqrt X e^{L^\tau}\)。用 R97z.1 (1)–(3) 的 \(F=P+E,\ 0\le E\ll1,\ C_E=\pi_X^{-1}\sum_{m\sim X}E(m)\ll\Delta^2\)，并记
\[
 e_f(d)=\pi_X^{-1}\sum_{m\sim X} f(m)
                    \left(1_{m\equiv h\ (d)}-\frac1{\phi(d)}\right),
 \quad \pi_X=\pi(2X)-\pi(X),\quad \varepsilon_d=e_P(d).
\]
取固定 \(0<\eta<\min(\xi/5,10^{-3})\)，其中 \(\xi>0\) 是该稿 (3) 的常数。对**可逐 r 变化**的各单区间 \(I_r\subset[X^{.49},D]\) 及任意固定 \(A,B\)，
\[
 \boxed{\quad
 \sum_{\substack{r\le X^{3\eta}\\2\nmid r}}\tau_2(r)^B
 \left|\sum_{\substack{d\in I_r,\ 2\nmid d\\r\mid d}}\varepsilon_d\right|
                         \ll_{A,B,\tau,\eta}L^{-A}.\quad}          \tag{1}
\]
对 F 用 (1) 的原逐模绝对，将相同 d 的所有 r 合并，\(\sum_{r\mid d}\tau_2(r)^B\le\tau_2(d)^{B+1}\)。对 E 用 (3) 取 \(d=rq\)，q 是**无权**奇整数区间 \(I_r/r\subset[X^{.48},X^{.5+\xi}]\)，不加 \((q,r)=1\)。各 r 外仍绝对；两项相减得真 P。归一 \(\pi_X\) 只花一个 L，预留任意 log 次即够。没有用 \(\sum E\) 的普通小量来消 signed 行。

另一方面逐奇 d 的 \(E(m)\ge0\) 给
\[
       (\varepsilon_d)_+\le |e_F(d)|+C_E/\phi(d).                 \tag{2}
\]
(1) 删除的是有号短系数总和，(2) 只删真正部；必须先有前者才能换真绝对。

## 2. 任择微部集合：固定小幂至亚幂都允许

在同一 \(I=(Q,Q']\subset[X^{.49},D]\) 写 \(w=\log(Q'/Q)\)。给门 Y，令 A(d) 为 d 的 \(\le Y\) 素因子**含重**的完整积；给任意 \(0\le\alpha_s\ll\tau_2(s)^B\)（可后择），只支持奇 \(s\le X^\eta\)。令 \(3\le R\le\min(Y,X^\eta)\)、\(R\to\infty\)。则
\[
 \boxed{\quad
  \sum_{\substack{d\in I\\2\nmid d}}\alpha_{A(d)}|\varepsilon_d|
   \ll \Delta^2\,\frac w{\log R}\sum_s\frac{\alpha_s}{\phi(s)}
                  +O_{A,B,\tau,\eta}(L^{-A}).\quad}                \tag{3}
\]
没有扔弃「A 太大」后还声称覆盖它；\(\alpha_s=0\) 时自然不计。对所有 Y、R 的该范围统一，不用先取小 \(\lambda>0\) 的子列。

证明：沿 LD59 (4) 用
\(W_R(k)=(\sum_{a\mid k}\lambda_a)^2\)、\(\lambda_1=1\)、a 奇方自由、\(a\le R\)、\(|\lambda_a|\le2^{\omega(a)}\)。取 \(V(d)=\sum_{s\mid d}\alpha_s W_R(d/s)\)。在 \(A(d)=s\) 时，\(P^-(d/s)>Y\ge R\) 给 \(W_R(d/s)=1\)，故 \(V(d)\ge\alpha_{A(d)}\)，所有 V 非负。其展开的短模是 \(r=s[a,b]\le X^{3\eta}\)，展开系数 \(\ll\tau_2(r)^{B+5}\)，允许三内部因子公素；另 \(V(d)\ll\tau_2(d)^{B+5}\)。由 (1) 先消 \(\sum_{d\in I}V(d)\varepsilon_d\)，再用 \(|u|=2u_+-u\) 与 (2) 得
\[
    \sum_{d\in I}\alpha_{A(d)}|\varepsilon_d|
    \le 2 C_E\sum_{d\in I}\frac{V(d)}{\phi(d)}+O_A(L^{-A}).        \tag{4}
\]
这里的 \(e_F\) 有原 \(\tau^B\) 绝对界，不重收另一个 E。

为算普通价，依 \(\phi(sk)\ge\phi(s)\phi(k)\) **先用正平方**：
\[
 \sum_{d\in I}\frac{V(d)}{\phi(d)}
 \le\sum_s\frac{\alpha_s}{\phi(s)}
                     \sum_{\substack{k\in I/s\\k\ {\rm odd}}}\frac{W_R(k)}{\phi(k)}
 =\sum_s\frac{\alpha_s}{\phi(s)}
                  \left(\frac{C_o w}{J_R}+O(X^{-c_0})\right).
\]
最后等号按奇调和 CRT（如 LD61 §4）：平方展开后 \([a,b]\mid k\) 的局部密度为
\(\rho_p=p/(p^2-p+1)=h_p/(1+h_p)\)，**恰是 LD59** 的 \(\rho_p\)，不同于 \(1/(p-1)\)。短模 \([a,b]\le X^{2\eta}\)、下端 \(Q/s\ge X^{.49-\eta}\)，截 \(\sum_{\ell\mid k}\mu^2(\ell)/\phi(\ell)\) 于 \(X^{.2}\)，统一地给 \(O(X^{-.1})\) 单项误差；平方的 \(\ll X^{2\eta}L^{O(1)}\) 系数总和仍有幂余。LD59 的 \(J_R\sim C_o\log R\) 与 \(\sum_{a,b}\lambda_a\lambda_b\rho_{[a,b]}=1/J_R\) 即 (3)。\(\sum\alpha_s/\phi(s)\ll L^{O_B(1)}\) 足以吸收幂余。无需在真实素数上假定局部独立。

例：Y 固定小正幂、\(R=X^{\eta/2}\le Y\)、只取 \(\alpha_1=1\)。所有 Y-粗 d 及其中的真素 d，单个 dyad \(w\le\log2\) 的真输出**逐模绝对**误差（未归一）\(\ll H\Delta^2+O_A(HL^{-A})\)。保留任意后择 d 子集同样有效。此时末 t 仍是自由商；绝不将 (3) 直接乘任意 \(t\) 权。

## 3. 一次真正余商粗门代入（只正幂粗的 q 子族）

在 R97y 的原 \(\kappa=.20,\ Y_0=e^{L^{.20}},\ \beta<1/3\) 中，取 \(\alpha=.590,\ \tau=.595\)，且 **q 子族**满足 \(P^-(q)>X^{.1}\)，\(q\in I\subset(D_{\rm old},\sqrt X e^{L^\alpha}]\)；m 仍用原 \(P^-(m)>Y_0\)，输入 dyad 和真 \(P(qm+h)\) 不变。这里 \(D_{\rm old}\) 是 R97y 的门，不是上面 F 的 D。输出 m 变量在本节写成实际 \(qm+h\)，不换成粗参考来估真分布。得
\[
 \sum_{q\in I,\ P^-(q)>X^{.1}}
 \left|\sum_{\substack{X<qm\le2X\\P^-(m)>Y_0}}
                  P(qm+h)-\frac{\pi_X V(Y_0)}{\phi(q)}\right|
                            \ll H L^{-.02}+o(H),                 \tag{5}
\]
\(V(Y_0)=\prod_{2<p\le Y_0}(1-1/(p-1))\)。可恢复 \(\mu^2(qm)=1\) 和合 q 的原支撑（先对实际 m 加权付 \(X/Y_0\) 的重复 n 支撑；q 的合数限制直接做子集）。因此在此**同原权有真 q 支持**的子族，可对 \(C^*(q)\) 或任意后择有界 q 权使用 (5)；因为 \(q\) 至多 5 个素因 counted with multiplicity，此处 \(C^*\) 确实一致有界。没有说全原长和的这个子族主项为零。

细节：沿 R97y §2 对 m 粗门截 Möbius 于 \(J_0=2\lceil(\log L)^2\rceil\) 枚素，改变量的绝对和仍由整数支撑、固定除数矩给任意 log 省。模 \(d=qe\) 的完整 \(X^{.1}\)-微部恰 \(A(d)=e\) 且 \(e\le e^{J_0 L^\kappa}\), \(\phi(qe)=\phi(q)\phi(e)\)。取 \(\alpha_s=1\) 只限这些可能的 e，\(\sum_s\alpha_s/\phi(s)\ll L^\kappa\)。所有 d 覆盖于一窗 \(I^*=(Q_-,Q_+ e^{J_0L^\kappa}]\)，其 log 宽 \(O(L^\alpha)\)，且上端 \(<D\)（\(\tau>\alpha>\kappa\)）。按原 q 取绝对后，用 (3) 对 \(I^*\) 总收费，\(R=X^{\eta/2}\)；归一从 \(\varepsilon\) 回乘 \(\pi_X/H\asymp L\)。幂为 \(\alpha+2\tau-2+\kappa=-.02\)。最后小素模型截尾恢复 \(V(Y_0)\)；h 的 \(O(1)\) 输出端点在整批模和上由固定除数矩小掉。故 (5) 是原真素端的一个有界权接口，不是任意余商网络或全 \(.2\)-亚幂粗 q 的完成。
