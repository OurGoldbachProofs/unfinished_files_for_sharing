# R86r · Du Part58 与整数奇偶工具笔记的整数真双长测试

**结论。** 每个 \(h=2,-2\) 分开，尖锐窗 \(X<n\le2X\)。沿用 \(L=\log X,\ \mathfrak S_2=2\prod_{p>2}(1-(p-1)^{-2}),\ H=\mathfrak S_2X/L^2\) 和 \(B_X=H^{-1}\sum 1_{\mathbb P}(n)1_{\mathbb P}(n+2)\)。取
\[
 D_*=\sqrt X\exp(L^{1/4}),\quad T=X^{1.026},\quad U=X^{.515}.
\]
令 \(\mathcal M_0\) 为 \((D_*,U]\) 中有一除数落在 \([X^{.031},X^{.078}]\) 的奇数。令
\[
 \mathcal W=\{(d,e):d,e\text{ 奇},\ d,e>D_*,\ de>T,\ \max(d,e)>U,\ d,e\notin\mathcal M_0\}.
\]
这里 d,e 分别不得属于 \(\mathcal M_0\)，不是只要求至少一个不属于。则
\[
 \boxed{B_X=1+\frac1{\mathfrak S_2 X}
 \sum_{\substack{X<n\le2X\\2\nmid n}}\ \sum_{\substack{d\mid n,\ e\mid n+h\\(d,e)\in\mathcal W}}
 \mu(d)\mu(e)\log(n/d)\log((n+h)/e)+o(1).}                    \tag{1}
\]
若任一小侧 \(d\) 或 e 在 \((D_*,U]\) 仍出现，必有唯一分解 \(d=A b,\ A<X^{.031},\ P^-(b)>X^{.078},\ \Omega(b)\le6\)：累乘全部 \(\le X^{.078}\) 素因子，首次到达下限前，每个因子只能小于 \(X^{.031}\)，首次到达不超过 \(X^{.062}\)。反向也成立。且 \(d=n\) 或 \(e=n+h\) 时权为零，故非零项**两端均合数**，两余商是互素奇数，各至少 3，乘积 \(<5X^{.974}\)。至今未证 (1) 中归一和的上极限严格大于 \(-1\)。无条件的非严格下限 \(-1\) 从 \(B_X\ge0\) 自动获得。

**与旧账关系。** [R9 §§1–4](../../round09/lead/power-fibers.md) 是平滑支持、\(\log(D/d)\) 规范、\(de>X^{1.02}\)。本稿的增量是把 Poisson 整个频率块用作第三个自由变量、对两端同时去掉适用分布的除数行、以及在同一尖锐窗用 \(\log(n/d)\) 消去自除。借用的 [Du Part58](https://github.com/429349613/fq-char2-superpoly-chowla/blob/b043e1bbab75e5b879cc5148f8a2e52795516a6a/lean/SuperPolyChar2/Part58SingleWallReduction.lean#L22-L59) 是双短、两混、双长三角的组织，不是任何整数估计。参考笔记《整数破奇偶工具包》7–13、19 行提供全除数改规范与秩差比较；此处不假定 n 无平方，不搬函数域零取整误差。不同规范、不同余项均不叠加主项。

## 1. 先付三项，除数行不是逐 d 等分布

限制 n 奇，以 \(m=n+h\) 记另一端；偶起点至多有两个相邻二次幂支持，且真素对无损。写
\[
 \Lambda(n)=\sum_{d\mid n}\mu(d)\log(n/d)=A(n)+R(n),\quad
 A(n)=\sum_{d\mid n,\ d\le D_0}\mu(d)\log(n/d),\quad
 D_0=\sqrt X\exp(-L^{1/10}).
\]
原式为 \(A\Lambda+\Lambda A-AA+RR\)。两项混合各给 \(\mathfrak S_2 X+o(X)\)，由通常 BV 在共同端点、残类 \(h,-h\) 和 [LD1 (3)](../long-divisors/ledger.md)；一次 Abel 用 \(\log(n/d)\) 无碍。Λ 的非素素幂即使有除数权也只费 \(X^{1/2+o(1)}\)；对素数向 Λ 加 \(\log m\) 使用同一 Abel，模型上 \(\sum\Lambda\sim X\)。以下各式端点平移 h 均为常数。两端 Λ 中真素权 \((1+O(1/L))L^2\)；由经典二线性式上筛 \(B_X=O(1)\)，故归一只损 \(o(1)\)。

对固定奇 d、\(d\le X\)，在 \(y\in[X^{.48},X^{.6}]\), \(m\asymp X\) 上一致有
\[
 \sum_{\substack{e\le y\\(e,2d)=1}}\frac{\mu(e)}e\log(m/e)
   =\frac{2d}{\phi(d)}+O_A(L^{-A}).                              \tag{2}
\]
确因 Euler 分解为 \(\zeta(1+s)^{-1}\prod_{p\mid 2d}(1-p^{-1-s})^{-1}\)，零值为零，导数为 \(2d/\phi(d)\)。将第二因子指标 u 在 \(\sqrt y\) 处分：短 u 用普通 Möbius PNT 任意对数省，其质量与对数矩为 \(L^{O(1)}\)；长 u 的 \(\sum(1+\log u)/u\ll y^{-1/8}\prod_{p\mid2d}(1-p^{-1/2})^{-1}\ll y^{-1/8}X^{o(1)}\)。这是带 d 一致的误差，不是对 d 固定后再取极限。对 AA 用奇数 CRT，\((d,e)=1\) 必要，主项密度 \(1/(2de)\)，总取整与部分求和误差 \(O(D_0^2 L^2)=o(X)\)。在内层用 (2)，再用 LD1 (3)，亦得 \(\mathfrak S_2 X+o(X)\)。所以三项净为一次主项。

## 2. 对真双长的低三角和方角付价

定义
\[
 \mathcal T=\{d,e>D_0:\ de\le T\ \text{或}\ \max(d,e)\le U\}.
\]
**引理。** 在 RR 中限 \(\mathcal T\)，可再限 d 属任意集合（或交换 d,e，不能同时任意限两端），贡献都是 \(o(X)\)。首先将 dyad 指示换为光滑 \(V_X(n/X)\)，支撑在 \([1,2]\)，两端各宽 \(L^{-40}\) 外等于 1，\(0\le V_X\le1,\|V_X^{(j)}\|_\infty\ll_j L^{40j}\)。误差至多 \(O(L^2\sum_{\rm ends}\tau(n)\tau(m))=o(X)\)，由两次 Cauchy 与 \(\sum_{n\le 3X}\tau(n)^4\ll XL^{15}\)。此处理对每个子集统一，无需将光滑结果对快变窗套用。

固定 d 的 e 截止为 \(y_d=\max(T/d,U1_{d\le U})\)，区间非空时 \(D_0<y_d\le X^{.526+o(1)}\)。对 \(n=db\)，奇 b 满足 \(b\equiv e-h\overline d\bmod 2e\)，逆元只需模 e。Poisson 的零项即主密度 \(1/(2de)\) 在带权实积分上；内 e 用 (2) 的两端相减为 \(O_A(L^{-A})\)，整个零项为 \(o(X)\)。交换后同样成立。

对非零频 k，置 \(Y=X/(2de)\)。相位及振幅为
\[
 (-1)^k {\rm e}\!\left(-\frac{kh}2\frac{\overline d}e\right),\qquad
 Y\int V_X(t)\log(Xt/d)\log((Xt+h)/e)\,{\rm e}(-kYt)\,dt .
\]
分 \(d\asymp M,e\asymp N,|k|\asymp A\) 与 k 符号。两矩形与两曲边以包含排除计算，乘积限制 \(de\le T\) 只作一次：把 d 与 \(T/e\) 并入同一秩序表，长度 J，差读模 \(2J\)，用 \([0,J-1]\) 指示精确 Fourier 反演，\(\ell^1\) 成本 \(O(\log(2J))=O(L)\)，每个相位可分离。振幅及各对数变量至多各一次的混合导数，任意固定 B 下
\[
 \ll_B L^{O_B(1)}Y_0(1+A Y_0)^{-B},\qquad Y_0=X/(2MN).
\]
这由分部积分吸收全部 \(kY\) 幂，故三维 Abel 只损此因子。\(A>X^{.06}\) 尾在 \(MN\ll X^{1.03}\) 下任意幂小。其余对每个子盒套 [Bettin–Chandee (1.2), p.2](https://arxiv.org/pdf/1502.00769v1#page=2)：参数 \(\vartheta=\pm1\)，第三变量是整块 \(|k|\)，范数积 \(\le (AMN)^{1/2}\)，不是逐 k 付 \(A\)。各固定任小 \(\epsilon>0\) 下得到
\[
 X^{O(\epsilon)}Y_0(1+AY_0)^{-B}
 \big\{(AMN)^{.85}(M+N)^{.25}+(AMN)^{.875}(A(M+N))^{.125}\big\}.
\]
对两项分别用 \(z^{.85}/(1+z)^B,\ z/(1+z)^B\ll1\)，\(z=AY_0\)，外包为
\[
 X^{O(\epsilon)}
 \big\{X^{.15}(MN)^{.70}(M+N)^{.25}
          +(MN)^{.875}(M+N)^{.125}\big\}.
\]
在 \(de\le T\) 取 \(MN\ll X^{1.026},\ M+N\le X^{.526+o(1)}\)；在方角取 \(MN\ll X^{1.030}, M+N\ll X^{.515}\)。第一项指数依次 .9997、.99975，第二项至多 .966。固定充分小 \(\epsilon\) 可付所有对数损失，证毕。一般三角 \(1+\delta\) 第一指数为 \(.975+.95\delta\)，故容许 \(\delta<1/38\)；方角 \(1/2+\delta'\) 第一指数为 \(.975+1.65\delta'\)，容许 \(\delta'<1/66\)。两者均不声称开端点。

## 3. 两端真删除，为什么不用估两个掩码相乘

令 \(\mathcal E=\{D_0<d\le D_*:\ d\text{ 奇}\}\cup\mathcal M_0\)。对每个端点，此族的 Λ 混合式等于
\[
 \int_X^{2X}\sum_{d\in\mathcal E}\frac{\mu(d)}{\phi(d)}\log(t/d)\,dt+o(X).       \tag{3}
\]
前段用 [LD1 (4)](../long-divisors/ledger.md) 的 BV 与 BFI III，增加 \(\log(t+h)\) 时总误差 \(O(X L^{-1/4})+o(X)\)。后段用 [Maynard I v2, Theorem 1.1](https://arxiv.org/pdf/2006.06572v2#page=3) 固定类 ±2，(1.3)–(1.5) 左指数至多 \(2(.515)-.031=.999,\ 7(.515)+5(.078)=3.995,\ 19(.515)+.078=9.863\) 加 \(O(1/L)\)。枚举见证的重数只上界绝对余项；模型中 d 只出现一次。两段均在每个共同端点先求绝对误差和再积分，普通 PNT 误差吸收 \(L^{O(1)}\) 总变差。反向 (3) 将 t 换为 \(t+h\)。

而同一 d 族与 \(e\le D_0\) 的合计也等于 (3)。非零频用 §2 原估计的方角版，允许 \(e\le D_0\)（不再要求下端，\(MN\gg X^{.49}\)，允许 \(e=1\)；小 e 频率尾更小）。零频用 (2) 一次，不是两端差。于是 RR 上 \(d\in\mathcal E\) 总价 \(o(X)\)。**(3) 本身不要求是零**，两次同一模型相消；这和 [单轴 M 裸价](long-mask.md) 的非零常数不冲突。

由 §2，限到 \(\mathcal T\) 外仍能扣这一整行，同理整列。二者交集不在余区内，因为 \(\mathcal E^2\subset\{d,e\le U\}\)。故一次先扣整 \(\mathcal T\)，再扣其外的整行整列，不会误把双掩码零频当成零。余下正是 (1)。若不引 BFI III，可直接把 \(D_*\) 换为 \(D_0\) 并省去前段；若再不引 Maynard，也仍有 \(\mathcal T\) 的删除。

## 4. 证据强度

这是整数重新证明的归约，未重跑 Lean、未将函数域命题作为整数输入，也未证明剩余门。真端点符号来自同一 n 的同一个乘积；不能把 (1) 的余项当作 [LD1](../long-divisors/ledger.md) 的独立增益。可复验算术、形式对数和边界见 [wall_check.py](wall_check.py)。
