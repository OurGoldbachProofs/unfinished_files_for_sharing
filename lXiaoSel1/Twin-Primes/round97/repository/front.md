# R97r-N · 全形状、真素轴、无衰减的增长秩过渡

**范围。** 固定 \(h=+2\) 或 \(h=-2\)，各自成立。使用 [R97ℓ](../lead/annulus.md) 的原 \(Q_k\)，[R97r-L](transition.md) 的已核 Maynard I 共同端点推论以及 [R97r-M](root.md) 的正链和有号卷积。不要求一个先指定的标落进固定带，不按总素数个数引入衰减。此稿是对 **(n,S) 关联** 的带符号主项，不是对不同 n 的互斥分割。

## 1. 全首形状的结论

沿前稿 \(H=\mathfrak S_2 X/\log^2 X,\ [f]=H^{-1}\sum_{X<n\le2X}1_{\mathbb P}(n+h)f(n)\)。对方自由合数 n 写 \(x=(\log_n p:p\mid n)\)。给定首标子集 S，记 \(i=|S|\)，\(\beta=x_S=\sum_{r\in S}x_r<1/2,\ u=1/2-\beta,\ w=\log(1/(2u))\)，商秩 \(j=|S^c|\)。原递推的首系数
\[
 b(z)=g(z)-\sum_{\emptyset\ne E\subsetneq[\#z]}
 b(z|_E)\mathcal W_{(1/2-z_E)/4}(z|_{E^c}),
 \quad g_1=4z_1(1-z_1),\quad g_2=8z_1z_2,\quad g_{i>2}=0,
\]
其中 \(\mathcal W_a(y)=|\sum_{F\subseteq[\#y]}(-1)^{|F|}(1-y_F/a)_+|^2\)。

令 \(i=i(k)\to\infty,\ i=o(\sqrt{k\log k})\)。固定 \(v\in\mathbb R\)（也可在任意给定紧集内变），
\[
  w_0=k-i+v\sqrt k,\qquad I=(w_0-1,w_0+1].
\]
只在 \(\mathcal D_k=\{\mu^2(n)=1,\ k+2\le\Omega(n)\le80k,\ \min x_r>e^{-14k}\}\) 上取
\[
     Q_{k,i,v}(n)=-1_{\mathcal D_k}
           \sum_{\substack{|S|=i,\ \beta<1/2\\w\in I}}
                        b(x|_S)\mathcal W_{u/4}(x|_{S^c}).
\]
这就是 R97ℓ 高项在该宽二窗、该秩上的**全部原事件**。则
\[
 \boxed{\displaystyle
 \lim_{k\to\infty}\limsup_{X\to\infty}
 \left|\frac{(-1)^i(i-1)!}{16 w_0^{\,i-1}}[Q_{k,i,v}]-\Phi(v)\right|=0 .}     \tag{1}
\]
\(\Phi\) 是标准正态分布函数。特别 \(i/\sqrt k\to\alpha\in[0,\infty)\) 且 \(i\to\infty\) 时，若分母改为 \(16 k^{i-1}\)，主项须改成 \(e^{\alpha(v-\alpha)}\Phi(v)\)。这按 \(\log(w_0/k)\) 展开即得。中心 \(v=0,\ i\sim\sqrt{k}\) 的这个改写给 \(1/(2e)\)，不是 \(1/2\)。

全窗正负仍按 i 交替，其自然尺度 \(16w_0^{i-1}/(i-1)!\) 很大。不能把 (1) 看成每秩误差为 \(o(H)\)，更不能把它们直接求和去掉 \(B_X+[Q_k]\) 中的部分。**未得**孪生正下界或真总和精度。

## 2. 真样本保留的起始标记

固定 k 先取 X 极限。令
\[
 \theta=i^{-1/2},\quad \zeta=\theta(w_0+1),\quad
 b_* = e^{-\zeta},\quad c_0=k^{-4},\quad c=b_* c_0,\quad a=u/4,
 \qquad N_*=2 w_0^{i-1}/(i-1)! .
\]
此处 \(a<c<c_0\)，\(w\asymp k\)；\(b_*\) 对本次 X 极限是正的常数，允许极小。沿 R97r-M (3),(9) 的首切片 \(E_i,A_i\) 有
\[
 \mathcal B=4\int_I E_i(w)dw\ll N_*\exp(Ci^2/k)=N_* i^{o(1)},
\quad
 4\int_I E_i^{\rm bad}(w)dw
 \ll N_*i^{o(1)}(i/k+e^{-c_1\sqrt i})=o(N_*).                          \tag{2}
\]
这里 bad 是没有任何坐标在 \([b_*,.099]\)；因 \(b_*\le e^{-\theta w}\)，(9) 可直接用。上式 \(i^{o(1)}\) 允许绝对常数；\(i^2/k=o(\log i)\) 由 \(i\le\sqrt k\) 和其反面分别可见。窗内 \(N_i(w)/N_* =1+O(i/k)\)。

以下引用 [R97ℓ (3),(4),(8),(13)](../lead/annulus.md) 和 [R97r-L §§2、4.1](transition.md)，说明好坏区域都能在真样本中使用 (2)。以奇方自由首积 t、\(P^-(t)>P_{81k}\)、\(\log_X\) 定义 \(x|_S,b_t,u,w\)，\(m=n/t,\ Z_t=X^a\)；\(\mu_t(f)=[1_{t\mid n,\,3\nmid n}W_t(m)f(n)]\) 是 R97g 排除 \(6t\) 的非负 Selberg 平方，\(g_t=4\prod_{p\mid t}(p-1)/(p-2)/(u\phi(t))\)。对所有这些 t 及按好坏分区分别有
\[
     \sum_t |b_t||\mu_t(1)-g_t|=o_X(1),\qquad
     \sum_t b_t g_t\longrightarrow4\int_I A_i^\circ(w)\,dw
\]
（绝对版同理，上标指相应区域）。全阶平方去 \(i+j>80k\)、去最小坐标过小，合计极限绝对价 \(O(e^{-k/80})\)；固定 k 删微小坐标、去重复素、在有限正截面还原 \(\log_n\)、连续方权及标签端点，只有 \(o_X(1)\) 限价。后述高截、低截夹逼都先在全平方上作，唯真正低截 \(i+j<k+2\) 不可当成小误差。坏 t 因全平方非负可以整段丢弃，付 (2) 第二项和上述绝对价。

在好 t 上令 \(N=\#\{p\mid m:p\nmid t,\ Z_t<p\le X^c\}\)。置 \(\lambda=w+\log(8c_0)-\zeta=\log(c/a)\)。对大 k，\(k/2<\lambda<2k\)。按 [R97r-L (4)–(5)](transition.md) 的同一证明，
\[
 \limsup_X\sum_{t\ \mathrm{good}} |b_t|\sum_{\ell\ge0}
    |\mu_t(1_{N=\ell})-g_t\,{\rm Pois}_\lambda(\ell)|
                              \ll e^{-100k}\mathcal B.                \tag{3}
\]
唯一参数变化：100k 个槽合模
\(t[r,s]_{\rm lcm}d\,3^\iota\le3X^{1/2-u/2+100 b_*/k^3}\)。取 [Maynard I v2 p.3 Cor.1.2](https://arxiv.org/pdf/2006.06572v2#page=3) 的 \(\delta'=\eta=b_*/8\)。t 含因子 \(X^{b_*}\le t_0\le X^{.099}\)，其下界严格强于 \(2\delta'+\eta\) 所需指数，上界严格低于两个上端点，且 \(100/k^3<1/8\)。共同端点 \(X+h,2X+h\) 均可用。所有参数依 k 固定，容许逐 t 选误差符号；不要求统一的 Maynard 常数随 k 变化。与 L 同样先取模误差再用截断容斥，主因子 \(1/\phi(d)\) 仅含大于 Z 的标。

## 3. 丢失的中段只付波动，不付均值

若直接用 R97r-L (6) 补回 \(>c\) 的全部坐标，代价会含 \(\log(1/c)\asymp \zeta\)，通常大于 \(\sqrt k\)，这不证明 (1)。以下只以无号上筛比较丢失中段的偏离事件。不假设其真实分布是 Poisson，也不假设它与 N 独立。

在商切片 \(\Sigma_s,\ s=1/2+u\) 上，取 \(d\mu_j^s\) 同 R97r-M（倒数切片），以 \(\sum_{j\ge1}\mathcal W_a(y)d\mu_j^s\) 为正测度。总量 \(1/a\)，可用 [LD47 (4)](../long-divisors/conditional-coupon.md) 的逐 s 极化，或仅用 R97k (4) 的几乎处处版本。后者已够：总量按 \(s/a\) 缩放为 \(a^{-1}\) 倍的固定核，\(s/a=4+4e^w\)（此处 \(s=1/2+u\)），在 w 上无例外质量。令 \(M=\#\{y_r:c<y_r\le c_0\}\)，\(0\le d\le100k\)，则
\[
 a\sum_{j\ge1}\int\binom M d\mathcal W_a(y)d\mu_j^s
                     =\frac{\zeta^d}{d!}.                            \tag{4}
\]
确实选中的 d 坐标均 \(>a\)，不会进入任何非零子集项。其和 \(\sigma\le100/k^3\)，故 \(s-\sigma>a\)，余下至少一粒。阶乘拆出 \(1/d!\) 后，剩余平方和恰 \(1/a\)，再乘 \(\big(\int_c^{c_0}dy/y\big)^d\)；当 \(d\ge1\)，若使用几乎处处版本，只要把第一个已选坐标最后积分即可。

用 L (5) 的有限容斥，按 \(a\mathcal W_a\,d\mu\) 归一后 M 与 \({\rm Pois}(\zeta)\) 的全变差 \(\ll e^{-100k}\)。设 \(T=\sqrt k\,i^{-1/8}\)。有
\[
 a\sum_j\int 1_{|M-\zeta|>T}\mathcal W_a\,d\mu_j^s
    \ll e^{-c_2 i^{1/4}},
\]
因为 Poisson 用指数矩两侧至多 \(2\exp(-T^2/(2(\zeta+T)))\)，\(T^2/\zeta\asymp i^{1/4},\ T/\zeta\to0\)。在真实的 \(i+j\le80k\) 上，将 [R97ℓ (3)](../lead/annulus.md) 用于相同事件，首系数取绝对值。对 k 固定，有限阶先逐个上包后把非负积分扩到全阶。该式的 \(i^2\) 损失也足以吸收，偏离事件的极限总代价
\[
                 \ll i^2 e^{-c_2i^{1/4}}\mathcal B=o(N_*).           \tag{5}
\]
这是普通平方域到**真素数域**的单向传递。M 的边界用开闭端零测面处理。另由 [R97r-L (6)](transition.md) 用 \(c_0\) 而非 c，\(J=\lceil32\log k\rceil\)，丢掉 \(j-M-N>J\) 仅 \(O(k^{-5}\mathcal B)\)。有限形状内平方自由保证 \(j-M-N\ge0\)。

## 4. 同权归并

在上述可忽略的绝对误差外，事件 \(i+j\ge k+2\) 介于
\[
    N\ge k+2-i-\zeta+T
          \quad\text{与}\quad
    N\ge k+2-i-\zeta-T-J
\]
之间。两端 (3) 的 Poisson 主价概率皆为
\[
     \Phi(v)+O\left(i^{-1/8}+i^{-1/2}
                      +\frac{\log k}{\sqrt k}+\frac ik\right).
\]
这里分子 \(w+i-k=v\sqrt k+O(1)\) 用了 \(-\zeta\) 的**同号平移**，分母 \(\sqrt\lambda/\sqrt k=1+O(i/k+i^{-1/2}+\log k/k+k^{-1/2})\)；正态误差见 L §4。先按每个 t 在正平方中比较，再乘 \(|b_t|\) 付误差或乘 \(b_t\) 计主项。由 (2) 误差合为 \(o(N_*)\)，故
\[
   \limsup_X\left| [Q_{k,i,v}]
       + 4\Phi(v)\int_I A_i(w)\,dw\right|=o(N_*).
\]
代 R97r-M (3) 和宽二 I，立即得 (1)。

**界线。** 固定 i 不随 k 增大时无 (2) 的坏区消失，也没有 (5) 的相对趋零；尤其本稿不给单素首标在中心的渐近。增长秩所得仍是大主项下的相对极限。对 \(i\) 更大、同一窗内不同秩相消，以及真低阶尖截断的比较均未解决。配套 [front97.py](front97.py) 只核有限标记系数、正态平移方向和参数链，不从数表猜极限。
