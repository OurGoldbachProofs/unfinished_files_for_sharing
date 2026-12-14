# R89 LD11 · 半值平台的奇层长除数式与逐层正弦积分

**范围。** 在 [R13b](../../round13/lead/central-odd-rough.md) 的单真素项上改动对称权。取正宽度**半值平台**，再把最大素数在根号两侧的一条窄带整行付掉。得到只在平方自由、奇数枚真素、无巨素的 n 上求和的真长式；其中三素是正项，五素只有一个星形区能给正项。另把普通轴上的每个固定 k 层的**纯有号**价精确化成正弦系数。后者不是 \(P(n+h)\) 真轴的价。没有估出真高层与差额，没有新的正孪生下界。

## 1. 真素轴与严格长侧

沿 [LD1](../../round86/long-divisors/ledger.md)，\(I=(X,2X],h=2,-2\) 各自固定，
\(P=1_{\mathbb P},L=\log X,\ell=\log L,\mathfrak S_2=2\prod_{p>2}(1-1/(p-1)^2),H=\mathfrak S_2X/L^2\)，
\([f]=H^{-1}\sum_{n\in I} f(n)P(n+h)\)，\(B=[P]\)。固定
\[
  0<\eta<\gamma<1/3,\quad T=L^\eta,\quad Y=e^{L^\gamma},\quad
  0<\Delta\le1,\quad 0<c\le e^{-\Delta},\quad A=c\sqrt X e^{-T}.
\]
取固定不降 Lipschitz 函数 \(g:\mathbb R\to[0,1]\)，在 \((-\infty,0]\) 取 0，在 \([\Delta,\infty)\) 取 1。记
\[
 t_d=\log(d/\sqrt n),\quad W(t)=\tfrac12(1-g(t-T)+g(-t-T)),\quad
 \mathcal A(n)=\sum_{d|n}\mu(d)W(t_d),\quad J=1_{P^->Y}.
\]
对奇 \(k\ge3\) 令 \(\mathcal S_k=\{n\in I:\mu(n)=-1,\ \Omega(n)=k,\ P^-(n)>Y,\ P^+(n)\le A\}\)。定义
\[
 U_k(n)=1_{\mathcal S_k}(n)
 \sum_{\substack{dm=n\\ d>\sqrt n\,e^T,\ m>1}}
       \mu(d)\big(g(t_d-T)-1_{\Omega(m)=1}/k\big).
\]
则
\[
 \boxed{\quad B=\sum_{k\ge3,\ k\ {\rm odd}}[U_k]+o(1)
             =2[1_{\mathcal S_3}]+\sum_{k\ge5,\ k\ {\rm odd}}[U_k]+o(1).\quad}       \tag{1}
\]
这是同一 X 下的有限和。每个实际 d 都是合数，\(Y<m<\sqrt n e^{-T}\)，括号在 \([0,1]\)。\(\Omega(m)=1\) 是本来就有的余商的精确判定，不用另一素轴的概率替它。全式只用一个真 \(P(n+h)\)，外项 \(d=n\) 已消掉。式 (1) 不能与 [LD10](../../round88/long-divisors/no-presieve.md) 的 \(B=2+W_{\rm LD10}+o(1)\) 当成两份独立收益；两者支撑、系数与有无 J 也不逐行相同。

**真转移的证明。** 先有
\[
                        [J\mu^2\mathcal A]=o(1).                             \tag{2}
\]
重述细节以防移动平台误用逐模最大值。去掉 J 内的非平方自由禁令，受影响 n 数 \(O(X/Y)\)，由 Cauchy 和 \(\sum_{n\le 2X}\tau(n)^2\ll XL^3\) 足付。真 \(P(n+h)\) 强制 n 奇。在 d 上保留 \(P^-(d)>Y\)，将 J 展开至 \(r|n,\ P^+(r)\le Y,\ \omega(r)\le K=\lceil10^4\ell\rceil\) 的 \(\mu(r)\) 和。因模 \(q=rd\) 唯一分裂，两套逐 n 权都至多 \(\tau(n)\)；不同只在 n 有至少 \(K+1\) 个不同小素时发生，数目至多
\(2X(\sum_{p\le Y}1/p)^{K+1}/(K+1)!\ll XL^{-2000}\)。

所得 \(q\le\sqrt{2X}\exp(T+\Delta+K\log Y)\)，每模系数绝对值 \(\le1\)，随 n 的导数几乎处处 \(O_g(1/n)\)，绝对连续。用 [LD1 §2](../../round86/long-divisors/ledger.md) 的 **BFI III**（[Fiorilli Thm 1.2](https://arxiv.org/pdf/1108.0439v1#page=2)）及其下的 BV，对每个共同端点 \(x=y+h,\ X\le y\le2X\)，绝对误差和
\[
 \sum_{q\ {\rm as\ above}}|\pi(x;q,h)-\pi(x)/\varphi(q)|
 \ll X (K L^\gamma+T+\ell)^3/L^3 + O(XL^{-6})=o(H).
\]
这里只对奇模求和。先取总绝对值再沿 y 分部，故可支付 W。中心项为 \(\sum_r\mu(r)/\varphi(r)\) 乘
\(\sum_{P^-(d)>Y}\mu(d)W(\log(d/\sqrt y))/\varphi(d)\)。前一因子绝对和 \(O(\log Y)\)，后一因子在所有上述 y 一致为 \(O_N(L^{-N})\)，任固定 N。确实按 [LD1 (3)](../../round86/long-divisors/ledger.md) 对奇模 Mertens 和卷积补回
\(\prod_{2<p\le Y}(1-p^{-s}/(p-1))^{-1}\)，其非负系数在 \(s=-1/\log Y\) 的和 \(L^{O(1)}\)（小素单列，余用 Mertens）。超过 \(X^{1/8}\) 的卷积变量由 Rankin 付 \(L^{O(1)}e^{-L^{1-\gamma}/8}\)，其余可在 \(\sqrt y e^{-T-\Delta}/X^{1/8}\gg X^{1/3}\) 起用 (3)，W 的总变差为 1。由普通 PNT 即得 (2)。

**严格光滑。** 对平方自由 n，\(W(t)+W(-t)=1\) 使偶 \(\Omega(n)\) 的和为 0。真素时 \(\mathcal A=1\)。若 n 合数且 \(p=P^+(n)\ge\sqrt n e^{T+\Delta}\)，按 p 是否整除 d，和为 \(\sum_{d|n/p}\mu(d)=0\)。在
\(A<p<\sqrt n e^{T+\Delta}\) 对 J 内平方自由奇合数 \(n=pv\)，v 有至少两枚真素。每个 \(d|v,\ d<v\) 满足 \(d\le v/Y<\sqrt n e^{-T-\Delta}\)，每个含 p 且不等于 p 的除数大于 \(\sqrt n e^{T+\Delta}\)。故只剩 \(v,p\) 两处与整段相消不同，\(|\mathcal A|\le2\)。固定 p，用 [LD2 §4](../../round86/long-divisors/rough.md) 的两根上筛于 v，筛 \(pv+h\) 至 \(X^{1/1024}\)、v 至 Y，计数
\(\ll X/(p L\log Y)\)，因 \(p>X^{.49}\)、长度 \(\gg X^{.49}\)、筛的总格点余 \(\ll X^{268/1024}\)。该 p 带的倒数和 \(\ll (1+T)/L\)，故归一损失
\[
                             O((1+T)/\log Y)=o(1).                           \tag{3}
\]
此处用 \(\eta<\gamma\)，不把带内未经配对的 \(\tau(n)\) 当作有界。

**长侧化。** 在 \(\mathcal S_k\) 上配 \(d,n/d\)，因 \(\mu(n/d)=-\mu(d)\)，中央 \(|t_d|\le T\) 逐对为零，外侧给
\(-\mathcal A=\sum_{d|n,\ t_d>T}\mu(d)g(t_d-T)\)。其中 \(d=n\) 恰给 \(-1\)。每个 \(p|n\) 都有 \(t_{n/p}\ge T+\Delta,\ \mu(n/p)=1\)，所以删去 \(d=n\) 后分别在这 k 处减 \(1/k\) 正确，亦可改为 \(\log p/\log n\)。于是 \(U_k=-\mathcal A\) 在该层逐点成立。(2)–(3) 给出 (1)，三素时三项各 \(2/3\)。这里 T 的选择使 d 全在真实平方根**严格上方**，而不是只限制标记的一部分。

## 2. 五素的星形符号

在 \(\mathcal S_5\)，按真素写 \(n=p_1\cdots p_5\)，\(z_{ij}=W(-t_{p_i p_j})\)。单素全在 W=1 端，四素全在 W=0 端。按二、三素配对，
\[
                    U_5=-6+2\sum_{i<j} z_{ij}.                              \tag{4}
\]
有 \(z_{ij}>0\) 的两条边必须相交，否则两对乘积 \(>n e^{-2T-2\Delta}\) 留给第五素的空间小于 Y。相交边族或者共用一点，或者包含三角形而只能有该三条边。故
\[
            -6\le U_5\le2,\qquad U_5>0
            \Longrightarrow\text{四边共顶且四个权之和大于 3}.
\]
这不是五素层恒负。当无过渡边时，有四边共顶就给 \(+2\)，该中心必是最大素；完全无边给 \(-6\)。

## 3. 固定层的绝对可积性与真素上包

设 \(k\ge3\) 固定奇数，\(\Delta_k=\{x_i>0,\ \sum_{i=1}^k x_i=1\}\)，\(dx=dx_1\cdots dx_{k-1}\)，
\[
 A_k(x)=\sum_{S\subset[k]}(-1)^{|S|}1_{\sum_{i\in S}x_i<1/2},
 \qquad d\nu_k=\frac{dx}{k!\prod_i x_i}.
\]
在 \(\max x_i>1/2\) 上 \(A_k=0\)，与去巨素相容。则 \(\int|A_k|d\nu_k<\infty\)，并有
\[
 \frac L X\sum_{n\in I}U_k(n)\longrightarrow-\int A_k\,d\nu_k,\qquad
 \limsup[(\pm U_k)_+]\le 3.243310\int(\mp A_k)_+\,d\nu_k .                   \tag{5}
\]
第二式使用项目 [R76c §1](../../round76/correlation/cap.md) 的分布及价输入；第一式与 (1) 不需该输入。

先核切小素尾的绝对价格。按最小素 p 把 \(\mathcal A(n)\) 拆成
\(\sum_{b|n/p}\mu(b)(W(t_b)-W(t_b+\log p))\)。有贡献必
\(-T-\Delta-\log p<t_b<T+\Delta\)。令 \(p\le X^\epsilon,\ \epsilon<.01\)，则 b 与 \(n/(pb)\) 均 \(>X^{.47}\) 终成立。各拆一枚最大真素 r、s，均 \(>X^{.45/k}\)。固定 p 和其余 \(k-3\) 枚真素及分配位置。由于 \(n\in I\)，可能的 r 受制在一个对数长度 \(O(\log p)\) 的区间（b 除 r 外已定，\(\log p\ge\log Y\gg T\)），故其倒数和为 \(O_k((\log p)/L)\)。最后 \(n=Ms\) 以 PNT 上界或真 \(s,Ms+h\) 两根上筛计数，代价分别为 \(O_k(X/(ML))\) 或 \(O_k(X/(ML^2))\)；这里 \(M/\varphi(M)=1+o(1)\)，两根筛可取 [LD2 §4](../../round86/long-divisors/rough.md) 的截点改为 \(X^{1/(2000k)}\)，其余 \(X^{268/(2000k)}\) 够用。于是两种归一的绝对尾都
\[
 \ll_k \sum_{Y<p\le X^\epsilon}\frac{\log p}{pL}
             (1+\log(L/\log p))^{k-3}
 \ll_k \epsilon(1+|\log\epsilon|^{k-3}),                                    \tag{6}
\]
末式按 \(\log p\) 二分并用 Mertens。相同的连续论证给可积性：取最小 \(x\) 配 S 是否含它后，一侧和在 \([1/2-x,1/2]\)，两侧各有坐标 \(\gg_k1\)。消去一侧大坐标，另一侧大坐标区间长度 \(O(x)\)，抵消 \(dx/x\)，余坐标只损 \(O_k((1+|\log x|)^{k-3})\)。

在 \(x_i\ge\epsilon\) 上，普通轴由 Mertens 逐素与末轴 PNT 给 \(d\nu_k\)（先有序再除以 \(k!\)），重复素可忽略。所有半和边界、\(\max x_i=1/2\) 都有零体积；固定小盒上下夹后才缩网。真上价在每个正盒取最小真素作 SW 轴，其指数 \(\in[\epsilon,1/3+o(1)]\)，余 \(k-1\) 素乘积重数 \(\le(k-1)!\)。这和 [LD8 §5](../../round88/long-divisors/composite.md) 转用 R76c 的理由一样：先固定 \(\delta\ll\epsilon\)，历史槽仅需这条中轴，比较项公因子去除的归一损失为 \(L^{O(1)}\sum_{p|n}1/p=o(1)\)，粗上筛误切边在同样的小盒上先上包。边界的盒可用普通两根价 \(O_{k,\epsilon}(1)\) 倍体积。最后令 \(\epsilon\downarrow0\) 得 (5)。常数随 k 的 (6) 不支持交换 \(k\to\infty\) 与 \(X\to\infty\)。

## 4. 普通价的闭式，不假定孪生或全阶分布

对所有固定奇 \(k\ge3\)，
\[
        I_k=\int A_k\,d\nu_k=(-1)^{(k-1)/2}\frac{\pi^{k-1}}{k!}.              \tag{7}
\]
证明：令 \(a>0\)，先把被积式乘 \(\prod x_i^a\)。由 §3 可作控制收敛。独立正变量 \(Z_j\) 的密度取 \(z^{a-1}e^{-z}/\Gamma(a)\)，用 \(z_j=x_j\sum z_i\) 直接换元，正则后积分等于
\[
 \frac{\Gamma(a)^k}{k!\Gamma(ka)}
 \sum_{S\subset[k]}(-1)^{|S|}
 \Pr\left(\sum_{j\notin S}Z_j-\sum_{j\in S}Z_j>0\right).
\]
用 \(1_{v>0}=\tfrac12+\lim_{r\downarrow0}\pi^{-1}\int_0^\infty e^{-rt}\sin(tv)\,dt/t\)（\(v\ne0\)，即反正切）；无零原子，常数相消。交换期望先对 \(r>0\)，小 t 只需一阶矩。独立性与 Gamma 积分给 Fourier 差幂
\[
 ((1-it)^{-a}-(1+it)^{-a})^k
 =(2i)^k(1+t^2)^{-ka/2}\sin^k(a\arctan t).
\]
取虚部；现在对每个固定 a 在 \(r=0\) 也绝对可积。对 \(a\downarrow0\)，
\[
 \int_0^\infty (1+t^2)^{-ka/2}\sin^k(a\arctan t)\frac{dt}t
    =\frac{\sin^k(a\pi/2)}{ka}+O_k(a^k).
\]
确实 \(t\le1\) 直接用 \(at\)；\(t>1\) 以 \(t^{-ka}\) 换首因子，点误差 \(\ll_k at^{-2-ka}\)，以常角 \(\pi/2\) 换反正切产生的 k 次幂误差 \(\ll_k a^k/t\)。由 \(\Gamma(a)^k/\Gamma(ka)\sim k a^{1-k}\) 合成 (7)。

特别 \(\int_{\max x_i<1/2}d\nu_3=\pi^2/12\)。令 \(C_j=-\sum_{3\le k\le j,\ k\ {\rm odd}}I_k\)，则
\[
\begin{array}{c|r|r}
 k&-I_k&C_k\\ \hline
 3& 1.6449340668&1.6449340668\\
 5&-0.8117424253&0.8331916416\\
 7& 0.1907518241&1.0239434657\\
 9&-0.0261478478&0.9977956179
\end{array}
\]
序列 \(C_j\) 收敛至 1 是 \(\sin\pi=0\) 的恒等式。即使这些普通价绝对可和，也不说明真素价或其绝对包络能逐层求和。

## 5. 尚缺的单向控制

例如取
\[
 \mathcal D_9=
 \sum_{k=3,5,7,9}\left(\frac L X\sum_{n\in I}U_k(n)-[U_k]\right)
    -\sum_{k\ge11,\ k\ {\rm odd}}[U_k].
\]
由 (1)、(5)、(7)，\(B=C_9-\mathcal D_9+o(1)\)，故
\(\liminf \mathcal D_9<.99779\) 足够。**这是充分条件，不是刚证明的余量。** 尤其 (5) 是正负部分各自的上价，既不能给 \([1_{\mathcal S_3}]\) 正下界，也不控制所有高 k。欲作为独立输入须控制同一个 \(P(n+h)\) 下的差额，而不是普通轴再算一次。

运行 **py -3 -B odd_check.py**。前半用 Machin 恒等式的交错有理截断复核 \(.99779<C_9<.99780\)。后半在 \(X=2^{22},Y=2,e^T=5/4,e^{T+\Delta}=4/3,c=5/6\) 的有限参数，以公分母 \(31n\) 检验 \(g(t_d-T)=\mathrm{clip}_{[0,1]}((144d^2-225n)/(31n))\)。实际枚举 \(P(n+h)=1\) 上奇平方自由行，检验半值配对、严格长侧吸收及三、五层。按 \(h=-2,+2\) 计三素 7367、7449 行，五素 6117、6002 行，其中正 1223、1237，负 4396、4243，余 0；七素各 2 行。此有限例不证明渐近误差或门槛。
