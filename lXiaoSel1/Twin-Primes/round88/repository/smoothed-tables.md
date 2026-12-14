# R88r-B · 全记录逼近半指数：对称磨光与逐模压缩

**性质。** [R88r 32F7ABFE](signed-tables.md) 的独立延伸。改变的是**中点签名权**，不是固定差、真素指标、样本或小素记录的精度。使用该稿证明中引用的同一组经典输入。以下只改动证明所需处；不将新结论倒灌到原尖角权。两种版本没有新的 B 下界。

## 1. 两版结论

令 \(V_0=\log Y\)，取对称概率核 \(\nu_X\)，有界支撑 \([-W,W]\)。将原 \(f_d(n)\) 换成
\[
       K_\nu(x)=\int (x+v)_+\,d\nu_X(v),\qquad x=\log(\sqrt n/d).
\]
相应短和记 \(U_\nu\)，平方自由、正 Möbius 指标分别给 \(V_\nu,E_\nu\)。因
\[
 K_\nu(x)-K_\nu(-x)=x,\qquad K_\nu(x)=x_+\quad (|x|\ge W),               \tag{1}
\]
有 \(V_\nu=E_\nu+P_*/2\) **逐点**：奇数个不同素数时，配对的相对号为负，所以用 (1) 即回到原式；偶数个时两权皆用相同的 \(U_\nu\)；非平方自由时两侧皆零。支撑上没有任意打折。沿用 [R88r §1](signed-tables.md) 的全记录 \(\pi(n)=\{3\le p\le Y:p\mid n\}\) 与 \(\ell^1\) 归一，有
\[
 \mathcal M(V_\nu,V_{\nu'})=\mathcal M(V_\nu,P_*)+o(1)=\mathbf0+o(1),
 \quad
 \boxed{\mathcal M(E_\nu,E_{\nu'})=\tfrac14 B_X\,\mathbf0+o(1)}.          \tag{2}
\]
同条件下可取两种不同核（每轴一枚）。混合反向亦同。这里 \(\mathbf0\) 是双空档**单位质量**；\(h=\pm2\) 各自成立。允许如下两档：

* 窄版：\(V_0=L^\theta,\ 0<\theta<1/2\) 固定。取 \(W=V_0\)，\(d\nu_X(v)=\phi(v/V_0)dv/V_0\)，其中 \(\phi\) 是任一固定偶非负 \(C^\infty\) 概率密度、支撑在 \([-1,1]\)，如正规化的 \(\exp(-1/(1-x^2))\) 内截。仅改 \(d\in(\sqrt n/Y,\sqrt n Y)\)。§3 另给有限阶盒核。
* 移动版：\(\ell^2\le V_0=o(\sqrt L/\ell)\)，例如 \(V_0=\sqrt L/\ell^{1.01}\)。取 §4 指定的对称盒卷积，\(W=O(\ell V_0)=o(\sqrt L)\)。无需固定幂裕量。达到等阶 \(\sqrt L/\ell\) 尚不由此证。

**一个独立于 \(B_X\) 的消项。** 若两核均获许可，\(C=E_{\nu_1}-E_{\nu_2}\) 完全由支撑 \(|\log(\sqrt n/d)|\le\max W_i\) 的**偶**函数测试组成。它与另一许可的 \(E_{\nu'},V_{\nu'},P_*\) 的全记录矩阵均为 \(o(1)\)，反向亦然。这是对中点附近真标记的有号估计；由于首项对所有许可核相同，不能叠加制造正数。

## 2. 共用部分

沿原 §§2–4 取 \(J=\lceil10^5\ell\rceil\)、小平方层 \(j,i\le L^{1000}\)，改用
\[
 T_0=10(W+J V_0)=o(\sqrt L),\quad Q=\sqrt X e^{T_0},\qquad
 \sigma=1/T_0,
\]
两轴时用较大 W。（窄版也满足移动版对 \(V_0\) 的大小要求。）此处只需 \(W\ge V_0\)。平均平移后的截断 \(\sqrt y e^v\) 仍为 \(X^{1/2+o(1)}\)，故平方自由与表长的共同截尾、原 (4) 的纯空主项均不变；F 的系数尾为 \(L^{O(1)}e^{-.2L/V_0}\)。全记录、b 平方、模型容斥的总项数 \(\exp(O(JV_0))=e^{o(\sqrt L)}\) 可被 PNT 误差吸掉。双 V 的额外容斥统一截至 \(\lfloor\sqrt L\rfloor\) 而非固定 \(L^\eta\)，每侧额外模至多 \(Y^{\sqrt L}=X^{o(1)}\)，真和及模型截尾 \(O(Xe^{-c\sqrt L})\)，端点和铰链磨光精度 \(e^{-2\sqrt L}\)，代入 [R88r §3](signed-tables.md) 的 BC 界不改幂余。所有平移下均匀，直接积分。

混合式仍用原 (5) 的 BV、BFI III、BT 三价，低模及两类截尾同前。高 q 固定 \(r\) 后 \(d=q_0b,\ b\mid r\)，按原 (6) **先合并**。唯一新增因子为
\[
 \mathcal K(s)=\int e^{sv}\,d\nu_X(v),\quad s=\sigma+it,\qquad
 D_q(s)=\prod_{2<p\le Y,\ p\mid q}(1+|1-p^{-s}|).
\]
\(|\mathcal K(s)|\le e^{W/T_0}\ll1\)，故先在真和及模型各截至 \(|t|\le L^{40}\) 仍够。Abel 使用同一真实端 y，故其中的绝对误差在积分前仍以
\[
 O\left(\frac{L(1+|s|)}{|s|^2}
 \sum_{Q_0<q\le Q}|\Delta_q(y)|\,D_q(s)\,|\mathcal K(s)|\right)             \tag{3}
\]
上界，导数积分按 \(dy/X\)。可以事前剔除已另付的模数。这一步既未对每个记录重付一次 (5)，也未把可测的端点逐模变动。

## 3. 窄版：系数高矩与频率衰减

取任意固定整数 \(a>(1-\theta)/(1-2\theta)\)，置 \(b_a=(3^a-1)/a\)。延用原 (7) 的非负除数展开，有
\[
 \sum_{Q_0<q\le Q} D_q(s)^a/\phi(q)
 \ll_a T_0\ell\,(1+\min(1,|t|)V_0)^{a b_a}.                               \tag{4}
\]
只需初等 Mertens：在 \(|t|\log p\le1\) 用
\((1+|1-p^{-s}|)^a-1\ll_a |s|\log p\)，素倒数加权和为 \(O_a(1)\)。其余用 \(3^a-1\) 和素倒数之差。每阶矩固定后 (4) 的常数可很大，不令 a 随 X 增长。

由 BFI III、BT 和 Hölder，
\[
 \sum |\Delta_q(y)|D_q(s)
 \ll_a X\,\ell^{O(1)}
      (T_0/L)^{3-2/a}(1+\min(1,|t|)V_0)^{b_a}.
\]
对每个固定 \(N>b_a+1\)，由分部积分
\(|\mathcal K(s)|\ll_{\phi,N}(1+|t|V_0)^{-N}\)。也可取 N 份 \([-V_0/N,V_0/N]\) 的均匀分布的卷积，因
\(\left|\sinh z/z\right|\le e^{|\Re z|}\min(1,1/|z|)\)。
于是 (3) 的积分最多
\[
 O_{a,\phi}\!\left(X\ell^{O(1)} L T_0 (T_0/L)^{3-2/a}\right)
 =X L^{(4-2/a)\theta-2+2/a+o(1)}=o(X).                                \tag{5}
\]
这里 \(\int_{|t|\le L^{40}}(1+|s|)|s|^{-2}dt\ll T_0+\ell\)。例如 \(\theta=.40\) 可用 \(a=4,\ N=22\)，指数 \(-.1\)。固定二次 Cauchy 即使加上足够平滑的核，也只直接给 \(\theta<1/3\)。

## 4. 移动版：坏模先付，余模逐个压乘子

令 \(R=200\ell/\log\ell\)。剔掉
\[
 Z(q)=V_0^{-1}\sum_{p\le Y,\ p\mid q}\log p>R .
\]
可在插 Mellin **之前**直接以 BT 和每模 \(4^{\omega(q)}\) 个表示支付。事实上
\[
 \sum_{q\le Q,\ Z(q)>R}\frac{4^{\omega(q)}}{\phi(q)}
 \le e^{-R\log\ell/2}
   \prod_{p\le Q}\left(1+\frac{4p}{(p-1)^2}
             e^{1_{p\le Y}(\log\ell)(\log p)/(2V_0)}\right)
 \ll L^{-96+o(1)}.
\]
因凸性，新增指数成本至多 \(O(\sqrt\ell)\sum_{p\le Y}\log p/(pV_0)\ll\sqrt\ell\)。未去模中只需考虑存在截后表示的 q，故其 \(\le Y\) 的不同素因子数不超过 \(2J\)。于是
\[
 D_q(s)\le\min\{e^{Rz},3^{2J}\},\qquad z=|s|V_0 .
\]
取 \(I=\lceil\log_2 R\rceil,\ N_i=\lceil8R/2^i\rceil+10J\,1_{i=0}\)；核为对 \(0\le i\le I\) 的 \(N_i\) 份 \([-2^iV_0,2^iV_0]\) 均匀分布求卷积。于是
\[
 W=V_0\sum_i2^i N_i\ll V_0(R\log R+J)\ll \ell V_0,\qquad
 |\mathcal K(s)|\le e^{W/T_0}\prod_i\min(1,(2^i z)^{-1})^{N_i}.
\]
若 \(z<2/R\) 则 \(D_q\le e^2\)。若 \(2/R\le z\le2\) 选最小 i 使 \(2^iz\ge2\)，则 \(2^iz<4\) 且 \(N_i\ge2Rz\)，单该层 \(2^{-N_i}\) 可抵 \(e^{Rz}\)。若 \(z>2\) 则 \(2^{-10J}\) 胜过 \(3^{2J}\)。因此原先逐模不可忽略的乘子，现在有**逐模一致** \(D_q|\mathcal K|\ll1\)。在 (3) 只用 BFI III 和 \(\int(1+|s|)|s|^{-2}dt\ll T_0\)（同样截频），即得
\[
                   O(X T_0^4/L^2)=o(X).
\]
本次不再损任何 \(\ell^{O(1)}\)，所以允许上述任意缓慢的小 o。高阶盒卷积次数虽随 X 增长，§2 先对**单个平移**用 BC 与模型，再按概率积分，没有求随 X 增长阶数的导数，也没有展开盒角的指数倍数。∎
