# R87r-B · 两原数同时全粗的异长双除数墙

**纸笔归约。** 原数 \(n,n+h\) 均为真实整数，无旁乘数、无改动后的素数表。这里把 [LD2 的单边筛](../../round86/long-divisors/rough.md) 与 [R87r 斜墙](anisotropic.md) 接在**同一项**上；不是将两个主项相加。用通常 BV、PNT、Mertens 与 [Pascadi 2611.34917v1 (4.11)](https://arxiv.org/html/2611.34917v1#S4.E11)（用法经 R87r §2）。不用 Hughes 或未证的粗素相位界。

## 1. 新余项和可核数字

用 \(h=\pm2\) 各自，\(I=(X,2X],m=n+h,L=\log X,\ell=\log L\)，
\(H=\mathfrak S_2 X/L^2,\ \mathfrak S_2=2\prod_{p>2}(1-1/(p-1)^2)\)，
\(B_X=H^{-1}\sum_{n\in I}1_\mathbb P(n)1_\mathbb P(n+2)\)。
固定档 \((u,r)=(4096,15),(10000,20)\)，或 \(u\to\infty,\ u\le\ell,\ r=\lceil\log u\rceil\)。置
\[
  Y=X^{1/u},\quad R(a)=1_{P^-(a)>Y},\ R(1)=1,\qquad
  s=u/2-4r-7,\quad D=Y^s,\quad \lambda=(4r+4)/u .
\]
记 \(x=\log_X\max(d,e), y=\log_X\min(d,e)\)，
\(P=\max(.5,x+\lambda), S=\max(.5,y)\)，\(\delta=.001\)（亦可取更小固定正数）。令
\[
 {\cal T}=\{10P+5S\le8-\delta,\quad 243P+146S\le207-\delta\}.
\]
保留的双尾为
\[
 W=\frac{1}{\mathfrak S_2 X}
 \sum_{n\in I}R(n)R(m)
 \sum_{\substack{d\mid n,\ e\mid m\\d,e>D,\ (d,e)\notin{\cal T}}}
 \mu(d)\mu(e)\log(n/d)\log(m/e).
\]
这里两个余商不为 1 方能有贡献，因此均 **大于 Y**，两端均为合数。两粗端可将 \(\mu(d)\mu(e)\) 改成 \((-1)^{\Omega(d)+\Omega(e)}\) 而误差 \(o(1)\)：任一端含 \(p^2,\ p>Y\) 的原数仅 \(O(X/Y+\sqrt X)\) 个，两个除数函数乘积用 Cauchy 及四次矩。

设
\[
 b=\frac{4(7/5)^{2r}}{(2r)!\,[1-(7/5)^2/((2r+1)(2r+2))]},\qquad
 \epsilon_{u,r}=4u^4 b/(1-b)+7u^4/\lfloor s\rfloor!.
\]
则
\[
 \boxed{\begin{array}{ll}
 \limsup |B_X-1-W|\le\epsilon_{u,r},&u\text{ 固定档},\\
 B_X=1+W+o(1),&u\to\infty .
 \end{array}} \tag{1}
\]
数值均为充分保证，不取浮点边界：

| \(u,r\) | \(\log_X D\) | \(\lambda\) | 余域必有 | 误差严格小于 |
|---|---:|---:|---|---:|
|4096,15| .483642578125 | .015625 | \(de>X^{1.017}\) | \(5\cdot10^{-13}\) |
|10000,20| .4913 | .0084 | \(de>X^{1.032}\) | \(1.4\cdot10^{-25}\) |

例如第二档 \((x,y)=(.54,.501)\) 被删：两左端为 \(7.989,\ 206.4072\)。第一档 \((.532,.501)\) 被删。增长档终有 \(de>X^{1.048}\) 才保留。乘积断言在 \(y\le .5\) 时按最小 \(y=s/u\) 代，\(y\ge .5\) 时固定 x+y 的最坏端在 \(y=.5\)。固定档只要 \(\limsup W>-1+\epsilon_{u,r}\) 即足，增长档则需严格 \(>-1\)。**尚无这一有号下界。** 这与 D 较高而无真实粗端条件的 R87r 是替换关系。

## 2. 三个整数主项与共同 Bonferroni

定义 \(A(n)=\sum_{d\mid n,d\le D}R(d)\mu(d)\log(n/d)\)，\(J(n)\) 同式取 \(d>D\)。在 \(R(n)=1\) 上 \(A+J=\Lambda\)；对 m 同理。先在 \(\mathfrak S_2 X\) 标度计算
\[
 R(n)R(m)\big(A(n)\Lambda(m)+\Lambda(n)A(m)-A(n)A(m)+J(n)J(m)\big). \tag{2}
\]
求和即 \(B_X+o(1)\)，因为两端合格素数全保留，真素幂附加成本 \(X^{1/2+o(1)}\)，素数权换 L 用通常二线性式上筛及相对误差 \(O(1/L)\)。

两项混合各依 [LD2 §§2–3](../../round86/long-divisors/rough.md)，中心为
\[
 Q=e^{-\gamma}\big((u-s)\rho(s)+\int_0^s\rho(t)\,dt\big),
 \qquad |Q-1|\le(u-s+2)/\lfloor s\rfloor ! .
\]
这里 \(\rho\) 为 Dickman 函数。直接使用 Λ 版 BV；另一端为质数时其 R 条件自动，素幂可在首尾统一忽略；\(\log m/\log n\) 不在此式内。交换方向只平移两端点 h。原单端筛局部概率 \(1/(p-1)\)，下述双端概率为 \(2/p\)，前者逐素较小。

现在对 AA 及 \(JJ\,1_{\mathcal T}\) 的**真双端条件**，先强制 n 奇，再对奇 \(p\le Y\) 排除 \(p\mid nm\)。一素一事件；不是把两边截阶各付一遍。沿 LD2，按
\((Y^{1/2^{i+1}},Y^{1/2^i}]\) 分块，\(k_i=2(r+i)\)，
\(U_i\) 为至 \(k_i\) 阶的容斥，\(D_i\) 为第 \(k_i\) 阶无符号项。
\[
 U-\sum_iD_i\prod_{j\ne i}U_j\le R(n)R(m)\le U=\prod_i U_i.
\]
按 \(\mu(d)\mu(e)\) 正、负分别选方向，上下两次做。所有 d,e 只取 Y 粗且互素；否则原和为零。对任一展开项记分配给 n、m 的平方自由乘积为 a、c，均奇，\((a,c)=1\)，
\[
 ac\le Y^{\sum_i k_i/2^i}=Y^{4r+4}=X^\lambda .                  \tag{3}
\]
这条共用约束决定 §1 中 \(\lambda\) **只加在大坐标一次**。

零频相对于 \(1/(2de)\) 来算。每个 p 两不同根，局部坏率 \(g_p=2/p\)，故无坏根精确基准为
\(V_2=\prod_{2<p\le Y}(1-2/p)=(1+O(1/\log Y))\,2\mathfrak S_2 e^{-2\gamma}/\log^2Y\)。
令 \(V_i=\prod_{p\text{ in }i}(1-g_p)\)，
\(a_*=\sum_i e_{k_i}((g_p)_{p\text{ in }i})/V_i\)。
上下期望之差至多 \(V_2a_*e^{a_*}\)；单端同式将 \(V_2\) 换为单端基准，\(a_*\) 不增。固定 i 时 \(\sum g_p\to2\log2<1.4,\ V_i\to1/4\)。全 i 以 LD2 的阶乘估计 \(\sum g_p\le8,\ V_i\ge e^{-24}\) 控制，故固定 r 时 \(\limsup a_*\le b\)，增长档有 \(a_*\ll_A u^{-A}\) 任 A。无需把有限常数估计对 r 非一致地外推。

以 \(\sum_{d\le 3X} R(d)|\mu(d)|/\phi(d)\le(1+o(1))u\)、\(\log(n/d)\le L+O(1)\) 估。每个双端区的归一筛误差至多 \((1+o(1))u^4 a_*e^{a_*}\)，每个混合区至多 \((1+o(1))u^2 a_*e^{a_*}\)。固定档按 \(b e^b\le b/(1-b)\) 覆盖四项。

## 3. 非零频与零频分账

AA 的每组条件模 \(2deac\) 只一类；\(D^2X^\lambda\) 控所有组：\(da,ec\) 分别按 \(\le Y\) 和 \(>Y\) 的素因子唯一复原；选第 i 个差项至多再付 \(O(1+\ell)\)。总取整及 Abel 误差
\(O((1+\ell)L^2D^2 X^\lambda)=o(X)\)，因 \(2s/u+\lambda=1-(4r+10)/u\)。

对 \(JJ\,1_{\mathcal T}\)，先在**实际非负粗端指示**下把尖窗内部平滑，边缘 \(L^{-40}\) 代价由 R87r §2 的 Cauchy \(o(X)\)；然后上下筛。Poisson 变量是 \(n/(da)\)，模 \(2ec\)，相位保持
\((-1)^k e(-kh\overline{da}/(2ec))\)，逆元模 ec。三轴为 \(da,ec,|k|\)，前两轴系数都可有号。以下逐项保证 (4.11) 所需独立性：

* 对每块固定 a,c 各自所取的素数个数（合计至多 \(k_i\)），再定所用差项。由于只有 \(O(1+\ell)\) 块，共 \(\exp(O(\ell\log(2+\ell)))=X^{o(1)}\) 项。每一轴由合并数唯一拆回；同一素数不能两用由两轴互素保证。不只有 \(a\mid da\) 的上包。
* \(D<d,e\) 分离；符号由各自的 μ 值分离。两条斜界可按两种 d、e 顺序及 .5 截断展开为有界个单乘积幂比较，按 R87r 秩差 Fourier 做，\(\ell^1\) 代价为 \(L^{O(1)}\)。只分离原 d,e，不把斜界误改到 \(da,ec\)。振幅中的 \(\log d,\log e\) 提至相应系数（各损 \(O(L)\)）；其余是 \(\log(Xt),\log(Xt+h)\) 及新相位尺度的光滑函数。
* 一点落在真域 (3) 时，增广的两个对数指数之和至多 \(x+y+\lambda\)，最大一个至多 \(x+\lambda\)。对任意 \(A\ge B>0\)，降序后各自截底 .5 再算 \(A\cdot\text{大}+B\cdot\text{小}\)，上界是 \(AP+BS\)：若增广小端过 .5 由总和与最大值，若不过则直接。故两个不等式在 dyad 舍尾后仍有 \(\delta/2\) 余量，[R87r §2](anisotropic.md) 的同一非零频证明给固定幂省，吸收前述分解次数。

两个区域的中央积分除以 \(\mathfrak S_2 X\) 后，至 \(o(1)\) 皆为
\[
 e^{-2\gamma}
 \sum_{(d,e)\text{ in region}} \frac{R(d)R(e)\mu(d)\mu(e)}{de}
       (u-\log_Yd)(u-\log_Y e).                                         \tag{4}
\]
已可去互素条件：共素因子 \(p>Y\) 的倒数和由 \(O(u^2\sum_{p>Y}p^{-2})\) 控；把 \(1/d,1/e\) 换成 \(1/\phi(d),1/\phi(e)\) 也只损 \(O(u^{O(1)}/Y)\)，因每个 Y 粗数至多 \(2u\) 枚素因子。尖窗还原、Mertens 及换 \(\log n,\log m\) 为 L 的各个误差均 \(o(1)\)，因 \(u\ll1+\ell\)（固定档也终成立）。

AA 的 (4) 为 \(Q^2+o(1)\)。另一域固定 d 后 e 在 \((D,y_d]\) 或空，\(y_d\le X\)，因 \(\mathcal T\) 对每个变量单调。以 [LD2 (8)](../../round86/long-divisors/rough.md) 的 \(F_Y(t)=\rho(t)+O((1+u)^2/\log Y)\) 部分求和，e 内和绝对值至多 \(3u/\lfloor s\rfloor!+O((1+u)^3/\log Y)\)。外 d 权绝对总额至多 \((1+o(1))u^2\)。由 \(2Q-Q^2=1-(Q-1)^2\)，合计 Dickman 尾不超过 \(7u^4/\lfloor s\rfloor!+o(1)\)。这就给出 (1)。

## 4. 余项的绝对规模

表中两档及增长档均有 \(de>X^{1.017}\)（增长档取充分大 X）。因此非零贡献的余商 \(a'=n/d,\ c'=m/e\) 互素奇数，\(a'c'\le 5 X^{.983}\)。固定上述 Y 粗余商后，原 n 在模 \(2a'c'\) 的单一类；对奇 \(p\le Y\) 仍有两根，另取 §2 的上筛、仅令 \(r=4\)。在这个更粗糙的成本计算中 \(a_*=O(1)\) 已够，故数目
\[
 \ll X/(a'c'\log^2Y)+Y^{40}.
\]
后一项是按 \(q\le Y^{20}\) 连同每 q 的至多 \(2^{\omega(q)}\le q\) 个取整损失。这里无须 d,e 上的任何附加条件。因 \(40/4096<.017\)，所有余商对的总取整误差即使乘两对数仍 \(o(X)\)。余商倒数双和 \(O(u^2)\) 给
\[
 |W|_{\rm termwise\ absolute}\ll u^4.
\]
因此包络也可任慢增长；**不是**有号和小于 1。与单端 LD2 的 \(O(u^2)\) 数字并非同一对象。

重放 [rough_wall_check.py](rough_wall_check.py) 核有理常数、斜界余量、合模与两端真实小例；不重证上游解析定理。
