# R97r-AC · 同权相邻宽带：可验的富标转移与双稀绝对断点

**RIGOROUS_PARTIAL_RESULT（纸面接口；不把参考表当真素）。** 原 R97y 的 \(f,R,C^*,h,H\) 均不变。此处查 [R97r-AB](du-integer-collar.md) 后紧邻的首条 BFI 未付宽带；不重算旧价格。按 [Hughes v1 (2.2)](https://arxiv.org/html/2612.15815v1#S2) 原文归约，富标部分的**同权真素－参考差**可付。剩下双稀差。其参考端的 dyad 绝对质量可以发散，故不能用双稀“很少”就把两边拆绝对。没有声称真实双稀有号价发散，也没有降低门。

## 1. 原宽带及 BFI、LC2 的先后断点

固定 AB 所用 \(\kappa,\beta,\gamma,\sigma\)；\(L=\log X,\ \ell=\log L,\ Y=\exp(L^\kappa)\)，
\[
 Q=\sqrt X\,e^{L^\gamma},\qquad
 \mathcal J=(Qe^{L^\sigma},\,Qe^{L^\gamma}],\qquad P=1_{\mathbb P},\quad
 P_Y(n)=\frac{1_{P^-(n)>Y}}{\log n\,\prod_{p\le Y}(1-1/p)}.
\]
这是接在 AB 已付薄带 \((Q,Qe^{L^\sigma}]\) 之后的原 \(q>D\) 区间。若沿 AB 对整个 \(\mathcal J\) 用同一合模 BFI，\(\vartheta-1/2\asymp L^{\gamma-1}\)，模区间的谐宽 \(\asymp L^\gamma\)。**除以 H** 后的现成上包是 \(O(L^{3\gamma-1})\)，不能吸收，尚未付 \(C^*\)。

令 \(\mathcal W(f_0)=\sum C^*(q) f_0(qm+h)\)，原求和条件为 \(q\in\mathcal J,\ X<qm\le2X,\ P^-(qm)>Y,\ \mu^2(qm)=1,\ q\) 合数。这个和未除 H，且每边真正的条件都只有这一套；\(P_Y\) 只是指定对照。

LC2 的冻结入口 [JointQuadraticPriceForTwoPairsWithLiveColumnWeights.lean:46–82](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/eb83616f8264f878ca7f3ef9354e797c99c694b9/lean/Conjectures/TwinPrimes/JointQuadraticPriceForTwoPairsWithLiveColumnWeights.lean#L46-L82)（eb83616f…；blob 38e9dcf3…）在 L49–57 先给四个非负 \(q_i\le x_i y_i\)，\(x=(a,1-a,b,1-b),\ y=(u,v,1-u,1-v)\)；L76–82 才用 `Joint.params/reduce/bound/cert/unique` 得最优常数。它不估真实变模均值。原 [B14 应用 §§1–2](../../community/batch14/paired-variance.md) 还依赖“两列相同微素 + 条件均值已知”的输入。此处 \(C^*(q)(P(qm+h)-P_Y(qm+h))\) 是同 \(q,m\) 的有号量，没有这组容量或条件均值，光把有号量拆四格不能调用 LC2。

## 2. 只做一个转移接口：原富标部分

固定 \(\theta\) 满足 \(\max(\kappa,\gamma/2)<\theta<1/2\)，再取足够小固定 \(\kappa'<\min(\kappa,\theta,(1-2\theta)/3)\)。\(c=2\)，用四个起点 \(2^{-j}L^{\kappa'}\)（\(j=0,1,2,3\)），每系步长 16；只启用完整且底端 \(\ge \log Y\)、顶端 \(\le L^\theta\) 的八度。它们分属四系、底顶边各缺至多一个八度。在一系有 \(K_0\) 个合格命中，称该轴富；优先 q 轴，再 m 轴，同轴按第一可用系。根据 Hughes v1 L196–222 的 (2.2) 及[§10 定理 36，L1021–1029](https://arxiv.org/html/2612.15815v1#S10) 对四个非标准起点的明确扩展，每个所需固定对数省可先选 \(K_0,B\)，然后统一于 \(\xi,T\)、各起点、\(L^B\le w\le \exp(L^{1-\kappa'})\)；取 \(w=Y,\ \nu=-h\) 固定（没有逐个 q 的素分布结论）。

精确平方权不是障碍：以同一个 \(C^\infty\) 紧支延拓 f 及 \(e(x)=e^{2\pi i x}\)，对平方自由 q 有
\[
 \begin{split}
 \sum_{r\mid q}R(r)^2
  &=\iint\widehat f(t)\overline{\widehat f(u)}
        \prod_{p\mid q} (1+B_{t,u}(p))\,dt\,du,\\
 B_{t,u}(p)&=(1-e(t\log_Xp))(1-e(-u\log_Xp)),\qquad |B_{t,u}(p)|\le4.
 \end{split}                                                      \tag{1}
\]
这来自每个 r 的 Fourier 式，再对所有 r 逐素合并；不是用正上包替换原权。乘上 \(\mu(q)\) 只使每个 \(1+B\) 多一个负号，\(-2\mu(q)\) 单列。

q 富时从 q 每个最先 K₀ 合格命中带选一素，记其积 a、\(q=ab\)。权 (1) 在 a 上乘性，局部模≤5，可除 \(5^{K_0}\)；q 的截点用原 \(\log q=\log a+\log b\) Fourier 拆开，仍只加乘性相位。m 富而 q 非富时从 m 选 a，q 保持在外余商；q 非富条件仍能判。每次由 \(s=qm/a\) 的除数恢复所有剩余分解，允许系数是有界除数幂，不能把 s 固定成待统计的某一个 m。最先命中带的 \(\rho_T\) 用 Hughes L203–214：对选中轴的剩余部分按 \(1/(1+\omega_i)\) 平均选择。其它三系的先后判定与 a 的带不相交，故可在余商上判。方自由门先在 s 保留；误放 \((a,s)>1\) 的 n 必有 \(p^2\mid n,\ p>Y\)，逐 n 的合计由固定除数幂控制，\(O(X/Y)\) 支撑可丢；真实 prime powers 同样可丢。

严 q 端点先在 \(\log q\) 平滑到宽 \(L^{-D_0}\)，端点绝对价按 \(\sum_q X/q\) 与固定除数矩 Cauchy 为 \(O(XL^{-D_0/2+O(1)})\)：q 约 \(\sqrt X e^{o(L)}\)，受影响整数 q 数 \(O(Q'L^{-D_0}+1)\)。平滑函数及其二阶导的 L¹ 范数至多 L 的固定幂，故 Fourier L¹ 也是固定对数幂。真实 \(1/\log(qm+h)\) 作为 \(\log(qm)\) 同样拆开，不把素数指标换成别的权。截 \(\tau(s)\) 于足够大的固定 L 幂，界外用 \(\tau(n)>L^A\)、固定除数矩和 \(|\Lambda-\Lambda_Y|\ll L\) 先付；每 n 的所有选择有固定除数幂总代，K₀ 与系的列数只再带 \(O_{K_0}(\ell^{K_0})=L^{o(1)}\)。先定精度与端点平滑及除数截断，再由原式选 K₀。故
\[
            \mathcal W_{\rm rich}(P-P_Y)=o(H).                    \tag{2}
\]
不声称逐 q 的绝对分布。

原 \(\mathcal W(P_Y)\) 本身可付 \(o(H)\)：q 固定且 \(P^-(q)>Y\)，m 的当下 dyad 两小素条件用 CRT，奇 \(p\le Y\) 互斥两根，2 一个根，除去 \(\Lambda_Y\) 的归一后模型因子只余 \(V(Y)=\prod_{2<p\le Y}(1-1/(p-1))\)。同 AB，平方和条件和 \(q/\phi(q)-1=O(L/Y)\) 的代价可忽略；(7)–(8) 的普通切片两端均 \(L V(Y)S\to-\mathfrak S_2\mathcal K_f(.5)\)。此处只有局部整数 CRT 与普通切片，不再次用 BFI。于是 (2) 将原问题准确写成
\[
      \boxed{\mathcal W(P)=\mathcal W_{\rm sparse,sparse}(P-P_Y)+o(H).} \tag{3}
\]
两边保持**相同**原有号 \(C^*\)，不把稀参照另扣。

## 3. 双稀不能靠绝对；一个同参考表的真素因子见证

直接绝对价先选 q、m 各最大素 \(p,r\)。q 的 log 带给 \(p\) 倒数价 \(L^{\gamma-1+o(1)}\)，再筛真 \(r,qr(\cdot)+h\) 两根已付 H；q、m 的其余因素各允许 \(L^{1-\theta+o(1)}\) 谐质量（至多常数个活跃八度；上端沿 \(e^{L^\theta}\) 之后未受约束）。(1) 的正 Fourier 上包每素是 \(1+M_t(p)\)，不省掉整个这份质量。得到的指数是 \(1+\gamma-2\theta\)，**不是** \(\gamma-2\theta\)。参考端也不能只用 \(P_Y\ll L^{\kappa-1}\) 乘一条素数计数；混合深度的两根筛才能取消这额外 \(L^\kappa\)。

更具体地，只在 (3) 的**既定参考端**给一族真因子见证，不造替代整数表。取固定 \(\psi\in(\theta,1)\) 使 \(2(\psi-\theta)>1-\gamma\)，令
\[
      {\cal P}_0=\{p:e^{L^\theta}<p\le e^{L^\psi}\text{ prime}\}.
\]
选平方自由互素 \(a,b\) 只用 \({\cal P}_0\)，均至多 \(20\ell\) 因子。真素 \(p_1\) 取固定窄指数区间 \((.25-\delta,.25-\delta/2]\)，真素 \(p_2\) 使 \(q=p_1p_2a\in\mathcal J\)，真素 \(r\) 使 \(m=rb,\ X<qm\le2X\)。因 \(v_a,v_b\le20\ell L^{\psi-1}=o(1)\)，\(p_2\) 落另一个近 .25 的区间，r 近 .5；p₁/p₂/r 与所有微素互异，每个 \((q,m)\) 表示唯一。不声称相应 n 之间没有关联：本来数的是除数记录。两侧都在 \(e^{L^\theta}\) 之上，**零标记**。\(q,m\) 真粗、n 平方自由及原合模保留。

这族上 \(|C^*(q)|\) 一致离零。先令 \(P_0=p_1p_2\) 且两指数均为 .25，\(u_0=1-f(.25)\)。此时
\[
       \sum_{d\mid P_0}R(d)^2-2=2u_0(3u_0-2)<0.
\]
R97r §2 的未平滑斜率介于 .8 和 1，普通 \(Y_0(.48)>.384\)，凹性与极小平滑误给 \( .51<u_0<.652<2/3\)。由连续性先选上述固定 \(\delta\) 足够小。加 a 的变化也一致为 \(o(1)\)：在 (1) 的 \(|t|,|u|\le L^{(1-\psi)/4}\) 上，\(\sum_{p\mid a}|B_{t,u}(p)|\ll \ell L^{-3(1-\psi)/2}\)，所以 \(\prod(1+B)=1+o(1)\)；余频用 \(5^{\omega(a)+2}\) 与 f Schwartz 付。故符号恰为一个固定负号乘 \(\mu(a)\)，且整个 |C*|≥一固定正数。

BV 与小素 CRT 可在 r 真轴逐 \(q,b\) 用：\(W=X/(qb)\gg X^{.49}\)，\(q b\) 与 \(p\le Y\) 互素，\(1_{P^-(qbr+h)>Y}\) 保留至 \(J=2\lceil\ell^2\rceil\)，模 \(\le Y^J=W^{o(1)}\)。对奇 p 排除 r 的一个单位类，2 无碍；相同的 V(Y) / Cramér 乘积给 \(\mathfrak S_2+o(1)\)，BV 有任意预留 log 节省且最大类一致。因而
\[
        \sum_{W<r\le2W,\ r\ {\rm prime}} P_Y(qbr+h)
                         \gg X/(q b L^2)
\]
在本族上统一。\(p_1\) 固定指数带的谐价有正常数，固定 a、p₁ 后 \(p_2\) 的谐价 \(\asymp L^{\gamma-1}\)（两端 PNT 与长度 \(L^\gamma-L^\sigma\)）。最后
\(\sum_{a,b}1/(ab)\gg L^{2(\psi-\theta)}\)：无计数截断为 \(\prod_{p\in{\cal P}_0}(1+2/p)\)，a 或 b 的 \(20\ell\) 尾由 2 倍倾斜去掉。于是
\[
 \boxed{\frac1H\sum_{\rm sparse,sparse}|C^*(q)|P_Y(qm+h)
           \gg L^{\gamma-1+2(\psi-\theta)}\longrightarrow\infty.}  \tag{4}
\]
甚至正、负两边的参考绝对量都如此：a 奇偶两半的未截断差在同一和中恰 \(\prod_{p\in{\cal P}_0}(1-1/p+1/p)=1\)，而其总量趋无穷且截尾可忽略。**(4) 仅是指定 Cramér 参考，不是关于真 \(P(qm+h)\) 的下界。** 它准确否定把 (3) 的两个稀腿拆开各按逐项绝对付到 \(H\) 的做法；如用更强真实算术工具保留两端同一符号，(3) 还可能很小。没有由 (3)–(4) 声称固定差二或新数值门。
