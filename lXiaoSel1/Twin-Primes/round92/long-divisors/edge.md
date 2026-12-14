# R92 LD21 · 实阶贴近一时的真素混合绝对价：临界 \(1/\log\log X\)

**范围。** 同一整数的两端，不删重复素。以下是**新添权的绝对值**，不是将有号和替成正和，也不是 \(\Lambda\Lambda\) 的主项。[LD20](moving.md) 的完整双阶展开只作为记号和零点常数的来源，证明不需它的非零频估计。输入是经典 BV、PNT、Mertens，及两端粗筛的基本容斥；不主张文献优先性。

## 1. 结论与符号

令 \(h=\pm2\) 分别固定，\(I=(X,2X], L=\log X,\ell=\log L,\mathfrak S=2\prod_{p>2}(1-(p-1)^{-2}),\ H=\mathfrak S X/L^2\)，
\(\langle A,B\rangle_X=H^{-1}\sum_{n\in I}A(n)B(n+h)\)，\(P\) 是真素指示。对实阶 \(k\ge1\) 定义
\[
 C_k(n)=\sum_{d\mid n}\mu(d)(1-\log_n d)^k,\qquad C_1(n)=\Lambda(n)/\log n.
\]
对 \(0\le a\le1/2\)，记
\[
 U_a(n)=
 \begin{cases}
  (C_{1+a}(n)-C_1(n))/a,&a>0,\\
  \partial_k C_k(n)|_{k=1},&a=0,
 \end{cases}
 \quad D_a=|U_a|,\qquad W_a=\int_1^L t^{-1-a}dt=
 \begin{cases}
 (1-L^{-a})/a,&a>0,\\ \ell,&a=0 .
 \end{cases}
\]
求导时 \(0\log0=0\)。一致于 \(0\le a,b\le1/2\) 有
\[
 \boxed{\quad
 \langle D_a,P\rangle_X=W_a+O(1),\qquad
 \langle D_a,D_b\rangle_X=W_a W_b+O(1+W_a+W_b).\quad}                \tag{1}
\]
反向 \(P,D_b\) 同样。特别两式在相应的参数趋 0（包括取 0）时都是等价式。第一导数的真素加权绝对价是 \(\ell+O(1)\)，两个导数的乘积绝对价是 \(\ell^2+O(\ell)\)。若用原增量，\(a\to0^+\)，则有
\[
 \langle |C_{1+a}-C_1|,P\rangle_X\sim1-L^{-a}.
\]
这在 \(a\sim c/\ell\) 时趋 \(1-e^{-c}\)。把两端均改为原增量，\(a,b\to0^+\)，等价式右边为 \((1-L^{-a})(1-L^{-b})\)，两速率可任意不等。**不是**说真有号移动能达到这个绝对价。

当 \(\omega(n)\ge2\) 时逐点 \(U_a(n)=(-1)^{\omega(n)}D_a(n)\)。故该门的缺口可指定为真正的奇偶差；当 n 是奇素数时增量为零，亦不需花费已有 PP。

## 2. 正的积分核

置 \(x_p=\log_n p,\ x_\emptyset=1-\sum_{p\mid n}x_p\ge0\)，
\[
  K_t(n)=e^{-t x_\emptyset}\prod_{p\mid n}(1-e^{-t x_p}),
    \quad \widetilde K_t(n)=1_{\omega(n)\ge2}K_t(n).
\]
这里 p 是不同素数。对 \(\omega(n)\ge2\)，常数及一次项在有号子集上均消掉。对 \(0<a<1\)，
\[
 y^{1+a}=\frac{a(1+a)}{\Gamma(1-a)}\int_0^\infty
                  (e^{-ty}-1+ty)t^{-2-a}\,dt\qquad(y\ge0)
\]
由两次分部得。把 \(y=1-\log_n d\) 代入，指数和按素因子拆开，得
\[
 D_a(n)=c_a\int_0^\infty \widetilde K_t(n)t^{-2-a}\,dt,\qquad
 c_a=(1+a)/\Gamma(1-a)\quad(\omega(n)\ge2).                          \tag{2}
\]
原符号是 \((-1)^{\omega(n)}\)。\(K_t\) 在 \(0<t\le1\) 上至多 \(t^2\)，其余至多 1，故 \(a=0\) 也由支配收敛成立，\(D_a\ll1\) 一致。若 \(n=p^r\)，直接 \(C_k(n)=1-(1-1/r)^k\)，增量在素数为零，在 \(r>1\) 有 \(D_a\ll1\)。合数素幂行 \(\ll \sqrt X L\)，给两式 (1) 只付 \(o(1)\)。同时记录真正的有号核
\[
         (-1)^{\omega(n)}K_t(n)
                =\sum_{dq=n}\mu(d)\,q^{-t/\log n}.                  \tag{3}
\]
它对重复素也成立，说明两种符号分拆涉及的是互补变量 q 上的正幂衰减，而非给另一端真素配一个匿名符号。

## 3. 上包和量级

对 \(t\ge1\) 写 \(y_t=\exp(cL/t)\)，取固定 \(c=10^{-5}\)，并设
\[
 B_t(n)=\prod_{\substack{p\mid n,\ 2<p\le y_t}}\frac{2t\log p}L,\qquad
 b(t)=
 \begin{cases}t^2,&0<t<1,\\\min(t,L),&t\ge1.\end{cases}
\]
对 \(n\asymp X\)，\(K_t\le B_t\) 于 \(t\ge1\)；对 \(t<1\)，\(\widetilde K_t\le t^2B_1\)：每个不同素因子可提出一个 t，至多舍去多出的 t，其余各小素的因子仍保留。两根上筛给
\[
 \begin{split}
 \langle B_t,B_u\rangle_X&\ll\min(t,L)\min(u,L),\\
 \langle B_t,P\rangle_X&\ll\min(t,L)\qquad(t,u\ge1).
 \end{split}                                                        \tag{4}
\]
若再强制 \(p^2\mid n,\ p\le X^{.01}\)，两行各多乘 \(O(p^{-2})\)，且允许先从两端的 B 中去掉 p。

这里及后文的容斥细节如下。\(B_t\) 是随机粗筛指示的期望：对 \(2<p\le y_t\)，独立以概率 \(1-2t\log p/L\) 禁止 \(p\mid n\)。另一端同样；真素作上包时取强制禁止所有 \(2<p\le X^c\) 整除。对每次固定选择，指定 \(p^2\) 时略掉 p，余模按最大截点 Y 的带
\((Y^{1/2^{i+1}},Y^{1/2^i}]\)（\(i=0,1,\ldots\)）分组，奇素每处最多两个不同禁根。只取非空带。固定 \(r=24\)，各带上截 \(k_i=2(r+i)\) 次 Bonferroni 后相乘。展开模至多 \(Y^{4r+4}\)，每模根数 \(\le2^{\omega(d)}\)。在已指定的 \(p^2\) 类上计数主项多 \(1/p^2\)，整数截尾的总误差 \(\ll Y^{4r+4} L\) 可略。与 [R90r §3 (6)](../../round90/repository/power-records.md) 同理，主项至多为全 Euler 存活率的常数倍：每带的禁根概率和有绝对上界，存活乘积有绝对正下界，截断相对误差由可和的阶乘尾控制。若 \(Y<2\) 不需筛。按 \(1-2/p\le(1-1/p)^2\) 把两端分开，取回期望时每端的 Euler 代价至多
\[
 \prod_{2<p\le y_t}\left(1-\frac{1-2t\log p/L}p\right)
      \ll \min(1,t/L)
\]
（Mertens 与 \(\sum_{p\le y}\log p/p\ll1+\log y\)；\(y_t<2\) 直接用 1，常数可依 c）。略掉一个素数的修正有界。得 (4)。因而全 t,u 有
\[
 \langle\widetilde K_t,P\rangle_X\ll b(t),\qquad
 \langle\widetilde K_t,\widetilde K_u\rangle_X\ll b(t)b(u).           \tag{5}
\]

## 4. 主区的一致渐近

取绝对大常数 \(T_0=10^8\)。对 \(T_0\le t,u\le L\)，有
\[
 \begin{split}
 \langle\widetilde K_t,P\rangle_X
    &=t\{1+O(t^{-1}+t/L)\},\\
 \langle\widetilde K_t,\widetilde K_u\rangle_X
    &=tu\{1+O(t^{-1}+u^{-1}+t/L+u/L)\}.
 \end{split}                                                         \tag{6}
\]
常数与 t,u 无关，不以 \(t\gg\log L\) 为条件。

**重数及空位。** 先把 \(\widetilde K_t\) 换成 \(\prod_{p\mid n}(1-e^{-t\log_n p})\)。在 \(\omega(n)=1\) 且 n 真素时，用 (4) 及初等双素上筛，合价在两式中分别 \(\ll1\) 和 \(\ll u\)，素幂忽略。重数效应只在某个 \(p^2\mid n\) 时出现。\(p>X^{.01}\) 直接数全整数得 \(\ll X^{.99}\) 行；小 p 各用 (4) 的附加版本并额外提出该因子 \(1-e^{-t\log_n p}\le2t\log p/L\)，包括 \(p=2\)。因 \(\sum_p(\log p)/p^2\ll1\)，所费相对 \(O(t/L)\)。另一端相同，逐端操作不引入独立假设。

**固定幂与高素。** 新积由单调性可在 \(s=t/(L+2)\) 与 \(s=t/(L-1)\) 两个
\(M_s(n)=\prod_{p\mid n}(1-p^{-s})\) 间夹逼；另一端用 \(s'=u/(L+2)\) 或 \(u/(L-1)\)。取 \(v=t\) 或 \(\min(t,u)\)，\(Z=\exp(L/\sqrt v)\)。去掉 \(p>Z\) 的因素只需相对 \(O(\sqrt v e^{-\sqrt v/2})\)：每个数这样的素因子至多 \(2\sqrt v\)，各 \(p^{-s}\le e^{-\sqrt v/2}\)。Euler 乘积亦同，因
\(\sum_{p>Z}p^{-1-s}\ll e^{-s\log Z}(1+1/s)/\log Z\) 由 PNT 上界与分部得。

**截断与真实级别。** 在 \(p\le Z\) 处仍用独立随机禁根，概率 \(p^{-s}\) 或 \(p^{-s'}\)。对第一式，因 \(n+h\) 为真素，n 必奇，只查奇素的 \(p\mid n\)，主密度 \(1/(p-1)\)。对第二式查 n 与 \(n+h\) 两根，在 p=2 两根**重合**，只计并集。固定选择，按 §3 同带，令 \(r=\lfloor\sqrt v/200\rfloor\)，各带上截 \(k_i=2(r+i)\)，下截 \(k_i+1\)，记为 \(A_i,B_i'\)。各带真指示 \(I_i\in\{0,1\}\)，则
\[
  0\le \prod_i A_i-\prod_i I_i
      \le\sum_i(A_i-B_i')\prod_{j\ne i}A_j .
\]
展开模 \(\le Z^{4r+6}\le X^{.021}\)，带数 \(O(1+\ell)\)。首式的每个展开模 d 是奇方自由、只用素数 \(n+h\equiv h\bmod d\) 这一单位类，同一上乘积或每一项单带差内每模至多一次；故经典 BV 在两个共同端点给误差 \(O_B(XL^{-B})\)，任意固定 B，PNT 归一后的基量为 \(X/L\cdot(1+O(1/L))\)。这里未将真素改为筛出者。第二式每模最多 \(2^{\omega(d)}\) 根，取整总费 \(X^{.021+o(1)}\)。两种算术中的主项等价于独立的各素禁根事件相乘，单带相对截尾 \(\ll C^{k_i+1}/(k_i+1)!\)，对 i 求和 \(\ll v^{-2}\)。这对任何选择成立。故可取期望，得两个主项（除 H 前）分别为
\[
 \frac XL(1+O(L^{-1}+v^{-1}))
       \prod_{p>2}\left(1-\frac{p^{-s}}{p-1}\right),\qquad
 X(1+O(v^{-1}))F(s,s'),
\]
其中 F 正是 [LD20 §1](moving.md) 的二元积。2 处因子 \(1-(2^{-s}+2^{-s'}-2^{-s-s'})/2\) 来自同一偶数类。由 [LD16 §4](../../round91/long-divisors/coupon.md) 的一元 Euler 展开及 LD20 中 G 的绝对收敛，这两积分别为 \(\mathfrak S s(1+O(s))\) 与 \(\mathfrak S ss'(1+O(s+s'))\)；在 \(0<s,s'\le2\) 可取绝对常数。因此上述取整和 BV 误差可统一吸收。还原 s,s' 及重数修正即得 (6)。

## 5. 积分与门

由 (5)，
\[
 \begin{split}
 \int_0^\infty b(t)t^{-2-a}dt&=W_a+O(1),\\
 \int_{T_0}^L(t^{-1}+t/L)t^{-1-a}dt&\ll1.
 \end{split}
\]
\((0,T_0)\) 与 \((L,\infty)\) 的费用各 \(O(1)\)。在 (2) 代入 (6)，双端发生一端在外时由 (5) 上包；因 \(c_a=1+O(a)\)、\(aW_a\le1\)，即得 (1)，及 \(a,b\to0\) 的等价式。

特别，当 \(a,b\to0^+\)，\(a\ell,b\ell\to c,d\in[0,\infty]\)，有
\[
 \langle |C_{1+a}|,|C_{1+b}|\rangle_X
   =\langle P,P\rangle_X+(1-e^{-c})+(1-e^{-d})
                             +(1-e^{-c})(1-e^{-d})+o(1).             \tag{7}
\]
合数素幂可忽略，其余三项分属一真素或无真素的**绝对**混合。可以令一个参数恒零；不能置换 (7) 的绝对值并声称有号项仍取正。例如若真能证明某个 c 下
\(\liminf\langle C_{1+a},P\rangle_X>1-e^{-c}\)，则给出定量孪生正下界；(1) 给的只是允许这样相减的价，并非这条假设本身。符号见 (3)。

复验入口 [edge_check.py](edge_check.py)，核两向重复素、奇偶号、2 处共根和容斥阶数，并以有限对数样本复核导数符号；不把小规模对数值当作渐近界。
