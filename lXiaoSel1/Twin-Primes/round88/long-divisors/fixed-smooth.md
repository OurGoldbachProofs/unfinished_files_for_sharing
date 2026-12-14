# R88 LD9 · 固定幂光滑除数的全向量转移

**结论。** 在真 \(P(n+h)\) 上，长除数 d 必为合数，可强制所有素因子 \(\le X^\alpha\)（任意固定 \(0<\alpha<1/2\)）。其有号和等于粗数记录减去一个 Dickman–Buchstab 边界项，**所有记录合计**的误差为 \(o(1)\)。例如 \(\alpha=.005\) 时能给出 \(10^{-61}\) 级别的绝对有号界；而 \(\alpha=.4\) 时有一个足以推出双素数的门，**未证**。两者是不同的权，不能外推。小 \(\alpha\) 的结论不靠 R76c；只有最后的 .4 充分门及可选的界用项目既有筛价。

本稿把 [LD8](composite.md) 的增长粗筛与 [R88b](../literature/smooth-vector.md) 的多标反演用于固定幂。R88b 取 \(A=X^{1/2-o(1)}\)、\(a\le A\)，其 \(V_a\) 末轴是真素数；此处不用那条结论。这里允许任意多枚 \(>A\) 的因子、高于 A 的光滑标签，短价不再是一个移动窄边积分。两份不相加。仅用 [LD2](../../round86/long-divisors/rough.md) 已述的普通 BV、初等上筛、PNT、Mertens 和下面的实积分。

## 1. 接口

同 LD8 的 \(I=(X,2X]\)，两个固定方向 \(h=2,-2\) 各自计算，
\[
 P=1_{\mathbb P},\quad L=\log X,\quad v(t)=\log_X t,\quad
 H=2\prod_{p>2}(1-(p-1)^{-2}) X/L^2,\quad
 [f]=H^{-1}\sum_{n\in I}f(n)P(n+h).
\]
取 \(u\to\infty,\ u\le\log L,\ r=\lceil\log u\rceil,\ s=u/2-4r-7,\ Y=X^{1/u},\
 D=Y^s,\ J(n)=1_{P^-(n)>Y}\)，包含 \(J(1)=1\)。固定 \(\alpha\) 后令
\[
 A=X^\alpha,\quad T=2X/A,\quad
 z(n)=\prod_{p\le A}p^{\nu_p(n)},\qquad
 \mathcal A=\{a\le T:J(a)=1,\ P^+(a)\le A\}.
\]
\(P^+(1)=1\)。对 \(a\in\mathcal A\)，在 \(a\mid t,\ t\le T\) 定义
\[
 c_a(t)=\sum_{j\mid t/a}\frac{\mu(j)}{1-v(aj)},\qquad
 w_a=\mu*c_a ,
\]
其余 \(c_a(t)=0\)。令
\[
 V_a=[1_{z(n)=a}],\qquad
 W_a=\frac1{HL}\sum_{\substack{dm\in I,\ d>D,\ m>Y\\ P^+(d)\le A}}
 J(dm)P(dm+h)\,w_a(d)\log m .                                           \tag{1}
\]
在 \(V_a\) 中 n 自动满足 J。令 \(\rho\) 为 Dickman 函数；\(\omega(x)=0\) 于 \(x<1\)，于 \(x\ge1\) 令 \(x\omega(x)=1+\int_1^{x-1}\omega(t)dt\)（上端低于 1 时积分记 0）。对 \(a\le D\) 置 \(b=s-\log_Y a\)，
\[
 K_a=\frac{e^{-\gamma}}{\phi(a)}
 \left[u\rho(b)+\frac1\alpha\int_0^b\rho(t)\omega\!\left(\frac{b-t}{\alpha u}\right)dt\right],
 \qquad K_a=0\quad(a>D).                                                \tag{2}
\]
\(\gamma\) 是 Euler 常数。则
\[
                        \boxed{\sum_{\mathcal A}|W_a+K_a-V_a|=o(1).}      \tag{3}
\]
特别 \(K_1\to\omega(1/(2\alpha))/\alpha\)，当且仅就区间 \(.25\le\alpha<.5\) 而言该值恒为 2。和中 \(d\) 仅含 \(\le A\) 的因子，故
\(\Omega(d)\ge\lceil1/(2\alpha)\rceil\) 终成立，\(dm\) 还至少多一枚因子，且 \(P^+(dm)\le 2X/D\)。不能再把 (1) 的 d,m 按偏好删行，(3) 可适应的只是 a 上的权。\(V_a\) 与 (1) 的原 n 不必互斥；特别 \(V_1\) 与 (1) **互斥**，这条转移不是在同一批 n 上以正性相加。

权的末段不能误读。\(d\le T\) 时
\(w_a(d)=1_{a\mid d}\mu(d/a)/(1-v(d))\)，而 \(d>T\) 必须保留截断卷积。若 \(a\mid d,\ \mu^2(d)=1,\ d<X\)，有
\[
 \frac1{1-v(a)}\le \mu(d/a)w_a(d)\le\frac1{1-v(d)}.
\]
事实上 \(c_a(at)=\int_0^\infty e^{-y(1-v(a))}\prod_{p\mid t}(1-e^{yv(p)})dy\) 于 \(at\le T\)；各项同号，补全到 \(at\le d<X\) 只会增加。因 \(d\le2X/Y\)，这也给 \(v(m)|w_a(d)|\le1+O(u/L)\)。

## 2. 全项与边界

以下所有误差统一于任意复数 \(|\xi(a)|\le1\)，在 \(\mathcal A\) 外伸零。令 \(c=\sum\xi(a)c_a,\ w=\mu*c\)，则
\[
 w(d)=\frac{(\mu*\xi)(d)}{1-v(d)}\ (d\le T),\qquad
 |c(t)|\ll_\alpha \tau_3(t)\ (t\le T),
\]
其中 \(\tau_k=\mathbf1^{*k}\)，后式因 \(1-v(t)\ge\alpha/2\) 且 \(\sum_{a\mid t}\tau(t/a)=\tau_3(t)\)。用
\(F(n)=\sum_{d\mid z(n)} w(d)v(n/d)\)。
若 n 至少一枚素因子 \(>A\)，则 \(z=z(n)\le T\)，由完整除数格得
\[
                F(n)=\xi(z)+(v(n)-1)c(z).                               \tag{4}
\]
故不用猜 \(n/z\) 是否平方自由、几素或落在哪个子窗。

为付代价，给 \(p=1\) 或素数 \(A/2<p\le A\) 有
\[
             [J(n)1_{p\mid n}\tau_3(n/p)]\ll u^3/p.                      \tag{5}
\]
拆 \(n/p\) 为三份，选最大一份 m，另两份积 t 满足 \(t\le(2X/p)^{2/3}\)，计 \(\le3\tau(t)\) 次。对每个 \(J(t)=1\) 的 t，筛 m 的全区间，长度 \(X/(pt)\gg X^{1/6}\)。沿 LD2 §4，筛到 \(X^{1/4096}\)，对所有素排 \(ptm+h\) 被整除，另在 \(\ell'\le Y\) 排 \(\ell'\mid m\)；2 处根重合。奇素 \(\ell'\mid pt\) 皆 \(>Y\)，所损局部积 \(1+o(1)\)，因为 \(\Omega(pt)\le2u\)。上筛多项式取 LD2 §4 的 32，计数 \(\ll X/(ptL\log Y)\)，取整 \(O(X^{268/4096})\) 已吸收。再用
\(\sum_{t\le2X}J(t)\tau(t)/t\ll u^2\) 的 Euler 积，证 (5)。因此 (4) 的第二项总价 \(O_\alpha(u^3/L)=o(1)\)。

若 \(z(n)=n\)，由 \(\mu*\log=\Lambda\) 得 \(F(n)=\sum_{t\mid n} c(t)\Lambda(n/t)/L\)。此时 \(\xi(n)=0\)。真素商只能在 \((A/2,A]\)，按 (5) 再和 \(\sum 1/p\ll_\alpha1/L\) 付 \(o(1)\)。高次幂需 \(p^2\mid n,\ p>Y\)，总量 \(\ll X/Y\)；在 J 上 \(\tau_k(n)\le k^{2u}\) 只是固定对数幂，故也为 \(o(1)\)。综上
\[
                        [JF]=\sum_a\xi(a)V_a+o(1).                       \tag{6}
\]

## 3. 无漏项的短价

截 \(d\le D<T\) 用 LD2 §§2–3 的有号上下多项式和普通 BV，得
\[
 [JF_{\le D}]=u e^{-\gamma}
    \sum_{\substack{d\le D\\P^+(d)\le A}}
        \frac{J(d)(\mu*\xi)(d)}{\phi(d)}+o(1).
\]
合模时删尽 \(\le Y\) 的素即恢复 d，BV 只乘 \(O((1+\log L)2^{2u})\)；剩余筛误是
\(O(u\sum_{d\le D}J(d)\tau(d)/\phi(d))=O(u^3)\) 乘任意负 u 幂，归一误同 LD2 为 \(O(u^3/\log Y)=o(1)\)。拆出 a 以 \(\phi(a)\phi(d/a)\) 代 \(\phi(d)\) 的相对误差 \(O(u/Y)\) 仍可付。故每个 \(\xi(a)/\phi(a)\) 的价为 \(ue^{-\gamma}\) 乘
\[
 G(b)=\sum_{\substack{t\le Y^b\\P^+(t)\le A}}\frac{J(t)\mu(t)}{\phi(t)}
     =\sum_{\substack{q\le Y^b\\P^-(q)>A}}R(q)F_Y(b-\log_Y q),             \tag{7}
\]
其中 \(F_Y(x)=\sum_{t\le Y^x}J(t)\mu(t)/\phi(t)\)，\(R(q)=\prod_{p^j\parallel q}(p-1)^{-j}\)。这是逐素几何级数的**确切**反卷积，非平方自由 q 上不能写 \(R(q)=1/\phi(q)\)。若 \(a>D\)，原价直接为零。

由 LD2 (8)，可将 \(F_Y\) 换成 \(\rho\)，一致误差 \(O((1+s)^2/\log Y)\) 乘 \(\sum R(q)\ll_\alpha1\)（只取式中范围）。按 \(q>1\) 的 k 枚素因子展开，\(k\le1/(2\alpha)\)；允许重复并按 \(1/k!\) 计与原和的差 \(O_\alpha(1/A)\)，因为只在重素处有差异，\(\sum_{p>A}1/(p-1)^2\ll1/A\)。把每个 \(\log_Xp\) 轴上 \(1/(p-1)\) 换成 \(dx/x\)，逐轴 Mertens 加分部求和误差 \(O_\alpha(1/L)\)：固定其余轴，权单调至截点，再跳到零，变差 \(\le2\)。于是
\[
 G(b)=\rho(b)+
 \int_0^{b/u}\rho(b-ux)\sum_{k\ge1}\frac{f_\alpha^{*k}(x)}{k!}\,dx
 +O_\alpha((1+s)^2/\log Y),\quad f_\alpha(x)=1_{x>\alpha}/x,              \tag{8}
\]
这里为普通加法卷积。将 k 枚坐标之和 x 分入各因子后分母恰好损失一枚，故和密度 M 满足
\(xM(x)=1+\int_0^{x-\alpha} M(t)\,dt\) 于 \(x>\alpha\)，在 \(x<\alpha\) 为零。即 \(M(x)=\omega(x/\alpha)/\alpha\)（端点单点无关）。换 \(t=b-ux\) 即 (2)。合计误差 \(O_\alpha(u^2(1+s)^2/\log Y)=o(1)\)，因 \(\sum J(a)/\phi(a)\ll u\)（\(a\le T\)）。把短价代回 (6)，\(m=1\) 的长项为零，余 m 在 J 上都 \(>Y\)；取相位即证 (3)。

## 4. 真正可付的一段与目前的断口

若 \(0\le\beta<1/2-\alpha\) 固定，记 \(\mathcal A_\beta=\mathcal A\cap[1,X^\beta]\)。因 \(b\gg u\)，LD2 的 \(\rho(t)\le1/\lfloor t\rfloor!\)、\(\int_0^\infty\rho=e^\gamma\) 与 \(\omega\) 在 \((1,\infty)\) 连续且有界给出
\[
 \sup_{\mathcal A_\beta}\left|\phi(a)K_a-
     \frac1\alpha\omega\left(\frac{1/2-v(a)}{\alpha}\right)\right|=o(1).     \tag{9}
\]
此处是一致 **逐 a** 收敛，不拿它代替 (3) 中的可和误差。令 \(j\ge1\) 是固定整数，假定
\[
 \beta+(4j+4)\alpha<1/2,\qquad k=\lfloor(1/2-\beta)/\alpha\rfloor,\qquad
 b_j=\frac{2\cdot .7^{2j}}{(2j)!}\left(1-\frac{.49}{(2j+1)(2j+2)}\right)^{-1}<1 .
\]
则对任意
\[
 \boxed{C>\frac1\alpha\left(\frac{b_j}{1-b_j}+\frac{2}{(k-1)!}\right)
 \quad\Longrightarrow\quad
      \sum_{a\in\mathcal A_\beta}(|W_a|-C/\phi(a))_+=o(1).}                 \tag{10}
\]
故这一片**真素轴长和**确能控制，并非只控制算出的模型。证明分两步：

1. 对 \(x>2\)，\(\omega'(x)=(\omega(x-1)-\omega(x))/x\)。在 \((1,2)\) 导数模至多 1；归纳每段 \((l,l+1)\) 的上界是 \(1/l!\)，因为新上界至多是它与前一上界中较大者的 \(1/l\)。所以极限存在；由 (8) 的卷积式在 \(\alpha=1\) 的同一代数，
\(\int_1^\infty e^{-tx}\omega(x)dx=\exp(\int_1^\infty e^{-tx}dx/x)-1\)；
乘 t 并令 \(t\downarrow0\)，即得极限 \(e^{-\gamma}\)（与 LD2 §3 互逆）。故 \(x\ge k\) 时偏离至多 \(2/k!\)。
2. 对 \(V_a\) 写 \(n=am\)，恰需 \(P^-(m)>A\)。a 奇，真素位移迫使 m 奇。在 m 上用 LD2 (5) 的上下多项式，把 Y 改 A，r 改 j。模数为 \(a q\le X^{\beta+(4j+4)\alpha}\)，**允许 q 与 a 共享素数**：条件是在 m 而非 n 上追加根。固定合模 M 的系数和 \(\ll (1+\log L)\tau(M)\)，先按 \(M\) 合并再 BV。以 BT 的 \(|\Delta_M|\ll X/(L\phi(M))\) 及 \(\sum_{M\le X}\tau(M)^2/\phi(M)\ll L^4\) 配 Cauchy 与任意对数精度 BV，得全标签合计误差 \(o(1)\)。局部禁根概率在奇素 \(p\nmid a\) 为 \(1/(p-1)\)，在 \(p\mid a\) 则为 \(1/p\)。相对 LD2，生存乘积改变 \(1+O(u/Y^2)\)，各块的相对误差上界不增。因此得某个 \(\sum|\epsilon_a|=o(1)\)，
\[
 |V_a-e^{-\gamma}/(\alpha\phi(a))|
 \le\frac{1}{\alpha\phi(a)}
 \left(\frac{b_j}{1-b_j}+o(1)\right)+|\epsilon_a| .
\]
这里 Mertens、PNT 与上括号的误差一致。与 (9) 逐项比较，利用 C **严格**留量吸收全部逐项 \(o(1)/\phi(a)\)，再仅对 (3) 及 \(\epsilon_a\) 求和，得 (10)。

有理核验例（最后一列是可取 C）：

| \(\alpha\) | \(\beta\) | \(j\) | \(C\) |
|---|---:|---:|---:|
|1/100|0|11|\(10^{-20}\)|
|1/200|0|23|\(10^{-61}\)|
|1/400|1/4|23|\(10^{-61}\)|

当 \(\beta=0\)，(10) 即 \(\limsup|W_1|\le C\)。末行不是所有 \(|W_a|\) 可先无损求和；保留 \(1/\phi(a)\) 的上界与可和超额。这里的价来自对真记录 V 的低级筛，**不是对 \(d>\sqrt X\) 的一般模数逐个给出素数定理**。

相反，\(\alpha=.4\) 时 \(K_1\to2\)，而 \(V_1\) 由真素数与两素乘积组成。由 [R76c (1)](../../round76/correlation/cap.md) 的既有上筛，两素贡献的 limsup 至多 \(3.243310\log(3/2)\)（素数平方可直接去掉）。所以对 \(M_\alpha=-W_1\)，
\[
  \liminf M_{.4}<2-3.243310\log(3/2)=.68495096022\ldots
   \quad\Longrightarrow\quad \limsup[P]>0 .
\]
此处连 \(j=1\) 的条件都不满足，(10) **不能**用于此门。这不与 LD8 或 R86b 的任何余量相加。

**复验。** 运行 **py -3 -B fixed_smooth_check.py**。价格用有理数与对数的有界 atanh 尾，(7) 逐 d 到 5000 检查素幂。有限算例 \(X=2^{16},Y=3,D=231,A=19,43\) 非渐近参数；只把素数 log 近似为 20 位二进制，按完全可加性延至整数，逐项用有理数检查标签、长短端、式 (4) 和光滑余项。两向共 \(6041+6064+7107+7133=26345\) 个逐行标记核验；\(d>T\) 非零项分别 218、265、1486、1264，说明忽略此面并非点态恒等。小例不核验极限或新颖性。
