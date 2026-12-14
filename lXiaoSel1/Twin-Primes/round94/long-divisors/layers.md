# R94 LD29 · 低轴乘固定层、正负两项全分：任一有界高阶的真四象限

沿 [LD27](reverse.md)、[LD28](boxes.md) 及其上游 \(H,\ I,\ \langle f,g\rangle,\ [g]_{-h}=\langle P,g\rangle,\ C_j,\ V_j,\ J_t,\ K_t,\ B_t,\ d(t),\ A_k\)；\(h=\pm2\) 分别固定，\(m=n+h,\ L=\log X,\ell=\log L\)。P 为真素指示。系数 C 的分母为每个整数自身的对数，保留素幂与偶数。纸稿，LD28 仍依赖其 §2 对 Hughes 的修改；不是孪生结论。

## 1. 结果及实数例子

固定 \(2\le J<\infty,\ 0<\delta<1/4\)。允许 \(0\le k\le1,\ 2\le j\le J\) 随 X 任意移动。记
\[
 a=1-k,\quad U_k=L^a A_k-1,\quad \epsilon=(1+\log\ell)/\ell,\qquad
 M_{j,r}=[z^r]\frac{\Gamma(j+z)}{\Gamma(j)\Gamma(z)},\quad
 A(j)=\sum_{r\ge1}|M_{j,r}|.
\]
不要混淆 \(A_k\)（低阶正核 Euler 常数）与 \(A(j)\)（普通形状绝对质量）。则对每个固定 \(r\ge1\)，设 \(F_r=1_{\omega=r}C_j\)，有
\[
 \boxed{\begin{split}
 \langle |C_k|,F_r\rangle&=[F_r]_{-h}+U_k M_{j,r}+O_r(L^a\epsilon),\\
 \langle |C_k|,C_j\rangle&=[C_j]_{-h}+U_k j+O(L^a\epsilon),\\
 \langle |C_k|,|C_j|\rangle&=[|C_j|]_{-h}+U_k A(j)+O(L^a\epsilon),\\
 |\langle C_k,F_r\rangle|+|\langle C_k,C_j\rangle|
             +|\langle C_k,|C_j|\rangle|&\ll_r L^{(.5+\delta)a}.
 \end{split}}                                                         \tag{1}
\]
隐常数还依 J，末行可依 \(\delta\)。**未把原素行替成普通形状**。若 \(a\ell\to\infty\)，双符号 \(\sigma,\tau\in\{\pm1\}\) 有
\[
 \boxed{\ \frac{\langle(\sigma C_k)_+,(\tau C_j)_+\rangle}
              {\langle |C_k|,|C_j|\rangle}
       =\frac14\left(1+\frac{\tau j}{A(j)}\right)+o(1).\ }                \tag{2}
\]
在固定 \(j\) 及 \(M_{j,r}\ne0\) 的每个固定右层，改以 \(|F_r|\) 计，左符号各占一半加 \(o(1)\)。当 \(j\in(2,3)\) 时
\[
 A(j)=2(\psi(j)+\gamma_{\rm E}),\qquad
 A(5/2)=16/3-4\log2
\]
（\(\psi\) 是 digamma）。在 \(j=5/2\) 时右负号总占比趋向
\(\tfrac12(1-(5/2)/(16/3-4\log2))\)，严格正。这里的比例是 \(|C_k(n)C_j(n+h)|\) 质量比，不是行数。固定整数阶 j 的右负质量恒为零。若 \(a\ell\) 有界，(2) **不**从 (1) 推出；尤其 \(k=1\) 不能略去原素行。

## 2. 形状常数与逆商分层

设 \(l=\lceil j\rceil\)，形状 \(\mathbf x=(x_1,\ldots,x_r),\ x_i>0,\sum x_i=1\)。记
\[
   D_j(\mathbf x)=\sum_{S\subset[r]}(-1)^{|S|}(1-x_S)^j,\qquad
   x_S=\sum_{i\in S}x_i .
\]
则 \(M_{j,r}= \frac1{r!}\int D_j(\mathbf x)\prod_i x_i^{-1}\,dx_1\cdots dx_{r-1}\)（r=1 是 1）。确因一次配对给 \(|D_j|\le 2^{r-1}J\min x_i\)，选最大轴（\(\ge1/r\)）消去该分母，用最小值层糕的 \(\int_0^1|\log z|^{r-1}dz\) 控余项，绝对可积。以 \(x_i^{v-1},v>0\) 正则化。留 k′ 个因子的项用 Beta 后，权和成为
\[
 \frac{\Gamma(v)^r}{r!\Gamma(j+rv)}
    \sum_{k'=0}^r(-1)^{r-k'}\binom r{k'}
          \frac{\Gamma(j+k' v)}{\Gamma(k' v)}.
\]
\(k'=0\) 项为零。有限差消去 \(<r\) 阶，令 \(v\downarrow0\) 恰得所定义系数。

对实际 m，令 \(x_p=\log_m p,\ \xi=1-\sum_{p\mid m}x_p\ge0\)，不要求 \(\xi=0\)。若 \(\omega(m)=r\le l\)，则 \(C_j\ge0\)：写为 \(y^j\) 在 \(\xi\) 出发、步长 \(x_p\) 的 r 重向前差，导数 \(j(j-1)\cdots(j-r+1)y^{j-r}\ge0\)，奇点由先平移再取极限处理。若 \(j=l\) 为整数，r 大于 l 的项为 0；若 \(l-1<j<l,\ r\ge l\)，有
\[
 C_j=(-1)^{r+l} c_j\int_0^\infty K_u u^{-1-j}du,\qquad
 V_j=(-1)^l c_j\int_0^\infty M_u u^{-1-j}du,
 \qquad c_j=\frac{\Gamma(1+j)|\sin\pi j|}{\pi},
                                                                         \tag{3}
\]
\(M_u=\prod_{p\mid m}(1-e^{-u x_p}),\ K_u=e^{-u\xi}M_u\)。
直接在 \(e^{-uy}\) 减去到 \(l-1\) 次项后分部 l 次，积分等于 \(\Gamma(-j)y^j\)；低次多项式部分在 r 重差中消去。特别 \(M_{j,r}\) 有相应严格符号（非整数 j 的所有层非零）。生成函数在 \(|z|<j\) 解析，对整数 j 是多项式，故
\[
 \sum_{r\ge1}M_{j,r}=j,\qquad \sum_{r\ge1}(-1)^r M_{j,r}=0,\qquad
 A(j)=2\!\sum_{\substack{r<l\\ r\not\equiv l\ (2)}} M_{j,r}.             \tag{4}
\]
最后一步将 \(r\ge l\) 上的 \(|M_{j,r}|\) 换成 \((-1)^{l+r}M_{j,r}\)。因此 \(A\) 连续、\(A(j)\ge j\)，非整数严格大于 j。\(l=3\) 时仅 \(2M_{j,2}\)，由 Gamma 在 0 的展开得所述。计算 (4) 在普通积分上进行，没有对真实层和交换无穷极限。

同理得到实际 m 上的**有限**分解
\[
 |C_j|=(-1)^l V_j+
  2\!\sum_{\substack{r<l\\ r\not\equiv l\ (2)}} F_r+\mathcal E_j .        \tag{5}
\]
无平方时 \(V_j=(-1)^{\omega} C_j\)，误差零。有平方时：
* \(r<l\) 有 \(|\mathcal E_j|\ll_J\xi\)，由子集换补集后各幂底只差 \(\xi\)。
* \(r\ge l\) 且 j 非整数，\(\mathcal E_j\) 是 (3) 的 \(K_u-M_u\) 积分乘 \(c_j\)。整数 j 时本支误差恒 0。

## 3. 上包与真正有号的两种用途

沿 LD27 记 \(t'=\min(t,L)\)。对 \(t\ge1\)（含 \(\infty\)）及固定 r，有
\[
 \begin{split}
  \langle B_t, |C_j|+|V_j|+|F_r|\rangle &\ll_r t',\\
  \langle B_t,|\mathcal E_j|\rangle &\ll t'(1+\ell)^{O_J(1)}/L.          \tag{6}
 \end{split}
\]
对低层 \(r<l\)，\(C_j,V_j\) 逐最小素配对均为 \(O_J(\min x_p)\)，用 LD28 §6 最后两段的最大一次真素上筛；即便左轴改为 \(1_{\varpi<K}\) 也仍得首式，只要将 \(t'\) 换为 \(L^{.5+\delta}\) 并按 LD28 选带。低层的 \(\xi\) 用同一次上筛：去掉可忽略的超高幂与大素平方后，最大真素是一次，其余素的调和价中有一枚重素带额外 \((e-1)\log p/L\)，以 \(\sum_p\sum_{e\ge2}(e-1)(\log p)p^{-e}<\infty\) 支付，其余只损 \((1+\ell)^{O_J(1)}\)。

高层用 (3)。在 \(0<u<1\) 时 \(M_u\le u^l B_1\)，在 \(u\ge1\) 时 \(M_u\le B_u\)。由 [LD21 §3](../../round92/long-divisors/edge.md)，\(c_j\ll_J\min(l-j,j-l+1)\)，故两段 \(u^l,u'\) 的积分给首式。整数端可逐行连续，或用 \(r=l\) 的 \(l!\prod x_p\)；漏标版只需用 [LD26 §4](../../round93/long-divisors/mixed.md) 对 \(B_u\) 的漏标上包。对 \(M_u-K_u\) 于 \(0<u<1\)，同 [LD27 §2 (5)](reverse.md) 强制 \(p^2\mid m\) 并去 p，提出 \(2u\log p/L\)，其余至少 \(l-1\) 个因子再提 \(u^{l-1}\) 并留去 p 的 \(B_1\)。故本档价 \(\ll t'u^l/L\)；在 \([1,L]\) 沿用 LD27 的 \(t'u^2/L\)，更高用 \(t'L\)。合并时
\(c_j/(l-j)\ll_J1,\ c_j\int_1^L u^{1-j}du\ll_J1\)，即使 \(j\downarrow2\) 也成立。得次式。

取 \(D=L^{.5+\delta}\)。由 (6)，在 \(t\le D\) 时 \(\langle J_t,V_j\rangle,\langle J_t,C_j\rangle,\langle J_t,|C_j|\rangle\) 模至多 \(O(t)\)，\(t<1\) 时用 \(K_t\le tB_1\)。若 \(t>D\)，前两个用 LD26 (3) 配合上述漏标版：分别以
\(w(q,m)=(1-\log_m q)^j,(\log_m q)^j\) 作输入，固定 J 后两对数方向的 Lipschitz 常数一致有界。最后一个由 (5) 用 LD28 (2) 付有限多个 \(F_r\)，(6) 次式直接付误差 \(O((1+\ell)^{O_J(1)})=O(D)\)。积分同 LD28 §1 即得 (1) 末行，\(k=1\) 用 \(C_1\le B_1\) 除合数素幂外；这些行上右轴有界，故可略。注意：只将 LD26 用于**线性** \(V_j,C_j\)；不能让它直接读取 \(\omega\) 或绝对值。

## 4. 固定层的短模计算

对 \(T=C_{r,J}\ell\)，常数取充分大，\(T\le t\le\infty\)，有
\[
    \langle K_t,F_r\rangle=d(t)(M_{j,r}+O_r(\ell^{-2})),\qquad
    d(t)=L G(t/L)/\mathfrak S\asymp t' .                               \tag{7}
\]
G 用 [LD25 §2](../../round93/long-divisors/left.md) 的定义，保留真实重复素的局部。证明如下。

1. 先去 m 上 \(P^-(m)\le X^\beta,\ \beta=\ell^{-4}\) 的行。用 LD28 §6 最大真素筛法，\(|F_r|\ll_{J,r}\min x_p\)。最低素的层糕只积分至 \(2\beta\)，故归一价
\(O_{J,r}(t'\beta(1+|\log\beta|)^{r-1})\ll t'/\ell^2\)。若 r=1，删的是幂行。余 m 可去重素，因大于 \(X^\beta\) 的平方占 \(O(X^{1-\beta})\) 行。
2. 按 LD25 §3 展开 \(K_t=\sum_{d\mid n}h_{t/\log n}(d)\)，截到 \(d\le X^{1/(20r)}\)。该处 Rankin 尾的 .1 改成 \(1/(20r)\) 后先加大 \(C_{r,J}\)，真实和及局部主项误差各可压至 \(O(L^{-6})\)。置 \(m=Qp\)，p 最大真素，其余 r−1 素相异有序赋标并除 \((r-1)!\)。则 \(Q\le(3X)^{1-1/r}\)。仅奇 d 有贡献，且 \((Q,d)=1\)。固定 Q 后，在 \(p\asymp X/Q,\ p>P^+(Q),\ p>X^\beta\) 做最大端点 BV，单位类 \(p\equiv h\bar Q\bmod d\)。系数 \(D_j(\mathbf x)\) 及 \(h_{t/\log n}(d)\) 随 p 的总变差 \(O_{J,r}(1)\)：各 \(x_i\) 和 \(x_r=1-\sum_{i<r}x_i\) 单调，后者 h 系数用 LD25 的导数界。于是误差除 H 前
\(\ll_{R,r}\sum_Q (X/Q)L^{-R}\) 可任意次省；没有对每个 Q 使用一个待证的素对渐近。
3. 补回 d 后在不含 Q 的奇素 p′ 处给
\(1+\sum_{b\ge1}h_{t/\log n}(p'{}^b)/\varphi(p'{}^b)=1-1/(p'-1)+H_{p'}(t/\log n)\)
（LD25 记号）。去掉 \(p'\mid Q\) 的因子只损 \(O_r(X^{-\beta})\) 相对价。故主项为
\[
 \frac1{H(r-1)!}\int_I G(t/\log n)
 \sum_Q\frac{D_j(\log_m p_1,\ldots,\log_m p_{r-1},\log_m(m/Q))}
              {Q\log(m/Q)}\,dn ,
\]
其中 \(Q=p_1\cdots p_{r-1}\) 为有序赋标，\(p_i>X^\beta,\ m/Q>\max(X^\beta,P^+(Q))\)；r=1 时取 \(Q=1\)。
4. 固定 n 处理 Q，重复的赋标禁令可放掉：两个标签相等的调和尾 \(O(X^{-\beta})\) 乘对数幂。逐标签以 \(dx_i/x_i\) 换 \(1/p_i\)，因固定其余时上述域在该标签上是区间，\(x_r\ge1/r\)，\(D_j/x_r\) 变差 \(O_{J,r}(1)\)，PNT 分部误差为任意逆对数，余轴调和损至多 \((1+\ell)^{O_r(1)}\)。保留 \(\log(m/Q)=x_r\log m\)。补回薄端仍只费 \(\ll\ell^{-2}\)；任一最大轴给全积分的 \(1/r\)。用 LD25 (5) 后的导数界换两处分母为 L，即得 (7)。

对另外两个线性权有
\[
 \langle K_t,C_j\rangle=d(t)(j+O_J(1/L)),\qquad
 \langle K_t,V_j\rangle=d(t)O_J(1/L).                                \tag{8}
\]
即 LD27 §3 (6) 的有界高阶版。其截模、长段 µ-BV 及 \(Z_s(v)\) 反演不改；分部后第一式用 \((1-y/\log m)^{j-1}=1+O_J(y/L)\) 于 \(y\le.55L\)。第二式由 \(j(\log m)^{-j}\int_0^\infty y^{j-1}|W_s(y)|dy\ll_J L^{-2}\)，以 \(j\ge2\) 为要点。

## 5. 合账

在 \(t\ge T\) 用 (5)–(8) 与 (4)，得到
\[
  \langle K_t,|C_j|\rangle=d(t)(A(j)+O(\ell^{-2})).
\]
对三项逐项按 LD25 §4 与 LD27 §5 回填。明确地，\(k<1\) 时
\(|C_k|=\int K_t\,d\nu_k(t)\)。先限左端 \(\omega\ge2\)。小 t 用 (6)，\(0<t<1\) 左端上包为 \(t^2 B_1\)，故短段合费 \(O(a+T^a-1)\ll L^a\epsilon\)；大 t 阶段暂恢复素行只花 \(O(a)\)，由 (6) 在 \(t=1\) 的上包及 \(\nu_k([T,\infty])\ll a\)。合数素幂行可略。由 LD25 (5),(7)，\(\int_{t\ge T}d(t)d\nu_k(t)=U_k+O(L^a\epsilon)\)。最后加回对应的真实素行，三式分别即 (1) 的前三行；\(k=1\) 直接成立。均匀 \(U_k\asymp L^a\) 只在 \(a\ell\to\infty\) 下使用，此时 (6) 保证真实素行低一阶，正部按 \(2(\sigma C_k)_+=|C_k|+\sigma C_k\) 展开证明 (2)。右层固定时，\(C_j\) 在每层符号恒定，故 (1) 同给左符号比。

复算见 layers_check.py：整数行直接检查 (5) 的有号两支、至六阶整数的 Gamma 多项式系数及 (4)，半整数由有理对数夹逼；不以有限样本认证解析界。
