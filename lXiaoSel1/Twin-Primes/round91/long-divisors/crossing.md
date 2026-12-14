# R91 LD15 · 同一真素轴穿过半点：去掉对数损的有号折线与五大素面

## 1. 结论和使用口径

沿 [LD14](../../round90/long-divisors/linear.md)，\(I=(X,2X]\)，固定一个 \(h=\pm2\)，\(P=1_{\mathbb P}\)，\(L=\log X\)，\(\mathfrak S=2\prod_{p>2}(1-1/(p-1)^2)\)，\(H=\mathfrak S X/L^2\)，\([F]=H^{-1}\sum_I F(n)P(n+h)\)。记
\[
 R_a(n)=\sum_{d\mid n}\mu(d)(a-\log_n d)_+ .
\]
不乘平方自由指标、无预筛。以下每次先固定 \(0<\delta\le10^{-6}\)，再让 X 趋无穷，O 常数绝对。则
\[
 \boxed{\quad\limsup_X \big|[R_{1/2+\delta}]-1\big|\ll\delta .\quad}       \tag{1}
\]
即单端**有号**一侧穿越量按线性速度封顶；不是逐 n 差的绝对值和。相比 [R90r-B](../../round90/repository/raw-records.md) 固定 u 的 \(O((1+\log u)^3/u)\)，此处不保全部小素身份，不在除数模上加小筛；但可在**大素部**先分后取绝对值。与 [LD14 (1)](../../round90/long-divisors/linear.md) 的点态绝对 Hölder 位移界不同。

精确可拆形式：令
\[
 W=3\delta L,\quad Y=e^W,\quad U=X^{.1-3\delta},\quad
 b(d)=\prod_{p>U}p^{v_p(d)},\qquad
 K_y(d)=\delta\,\psi\big((\log_y d-1/2)/\delta\big).
\]
\(\psi\) 为实或复连续函数，支撑于 \([-1,1]\)，分布二阶导数为总变差至多 4 的有限测度。例如 \(\psi(s)=(1-|s|)_+\)。故 \(\|\psi\|_\infty+\mathrm{Lip}(\psi)\ll1\)。对每个整数 b 设
\[
 \begin{split}
 T_b&=\left[\sum_{d\mid n:\ b(d)=b}\mu(d) K_n(d)\right],\\
 M_b&=\frac1H\int_X^{2X}\sum_{d\ {\rm odd}:\ b(d)=b}
       \frac{\mu(d)}{\phi(d)}K_y(d)\,\frac{dy}{\log(y+h)} .
 \end{split}
\]
则有如下**同一批真轴与模主项**的分层估计（\(\Omega\) 计重）：
\[
 \boxed{\quad
 \limsup_X\sup_\psi\sum_{\Omega(b)=j}|T_b-M_b|
 \ll\begin{cases}
 e^{-c/\delta},&j=0,\\
 \delta,&1\le j\le4,\\
 \delta^5,&j=5 .
 \end{cases}\quad}                                                     \tag{2}
\]
\(c>0\) 是绝对常数，\(j\ge6\) 时两端恒零（X 充分大）。总式没有独立调 \(\psi\) 的权限，但支持任意逐 b 的模长至多 1 的外权，b 是原除数 d 的大素部，不是 n 的全记录。先合 d 大素部再读其余项，不能反过来累加。只需新增的一端是 \(P(n+h)\)，没有调用双素密度。

## 2. 真进程切分，及等价整数主项

先在两表中同时剔除 d 含任意一枚 \(Y<p\le U\) 的部分，指剔除这一部分的**差**。在支撑上 \(d\le (2X)^{1/2+\delta}\)，于任意共同端点 \(x=y+h\asymp X\) 应用 [Maynard I, v2 p.3 Cor.1.2](https://arxiv.org/pdf/2006.06572v2#page=3)，真移位 a=h，取其参数 \(\delta'=1.2\delta,\ \eta=.2\delta\)。确有
\[
 2\delta'+\eta=2.6\delta<3\delta,\qquad
 .1-7\delta'/5-\eta=.1-1.88\delta>.1-3\delta,\qquad
 .5-19\delta'-\eta>.1 .
\]
故共同端点的奇模绝对误差和 \(\ll_{A,\delta}XL^{-A}\)，同一模不按可选素标个数重计。对 \(\log y\) 分部，权及其几乎处处一阶导数一致有界；逐模先作差、在每个 y 上合计绝对误差再积分，毋须逐模最大。PNT 以任意对数精度替换 \(d\pi(y+h)\)，因 \(\sum_{d\le 2X}1/\phi(d)\ll L\)。于是这批的全部 b 差价为 \(o_\delta(1)\)。此处没有把 Maynard 常数当作对 \(\delta\downarrow0\) 一致。

以下仅需对**缺段** \(d=bc,\ P^-(b)>U,\ P^+(c)\le Y\) 证明两表各自的上价（1 允许在两侧）。用整数读模型：
\[
 g(n)=\mathfrak S\,1_{2\nmid n}\prod_{p\mid n,\ p>2}\frac{p-1}{p-2}.
\]
任意奇 d 和区间 \(J\subset I\)，
\[
       \sum_{n\in J,\ d\mid n}g(n)=\frac{|J|}{\phi(d)}+O(L^2).            \tag{3}
\]
确实把奇素积展开为 \(a\mid n\) 上的 \(G(a)=\mu^2(a)\prod_{p\mid a}(p-2)^{-1}\)（限奇 a）；\(\sum_{a\le y}G(a)\ll\log(2y)\)，由 Euler 上包即知。主项为
\(\mathfrak S|J|/2\sum_a G(a)/[d,a]\)，这里方括号为最小公倍数。每个 \(p\nmid d\) 的 \(1+1/[p(p-2)]\) 抵消奇素常数，\(p\mid d\) 则再乘 \(p/(p-1)\)，余 \(1/d\)。取整和恢复 \(a>2X\) 的调和尾共费 \(O(L^2)\)。故 \(M_b\) 可换成 \([\,\cdot\,]\) 中把 \(P(n+h)\) 改为 \(g(n)/\log(n+h)\) 的整数模型；全 b 分部误差因 \(d\le X^{.501}\) 为 \(o_\delta(1)\)。不将模型套至单个真样本。

## 3. 小素部合并的 L¹ 估计

记 \(G_*(r)=\prod_{p\mid r,p>2}p/(p-2)\)。取 \(L^{1/20}/2\le w\le W,\ Z=e^w\)；r 为奇平方自由 Z 光滑数，\(t\asymp X\)。记
\[
 \mathcal K_{r,t}(x)=\sum_{c\mid r}\mu(c)
           \delta\log t\,\psi\big((x+\log c-\tfrac12\log t)/(\delta\log t)\big).
\]
其支撑长度 \(\le\log r+2\delta\log t\)，x 与 \(\log t\) 的 Lipschitz 常数 \(\ll\tau(r)\)。有
\[
 \sum_r\frac{G_*(r)}r r^{1/w}\int_{\mathbb R}|\mathcal K_{r,t}(x)|\,dx
        \ll W^2 .                                                       \tag{4}
\]
对 \(r=1\) 直接计 \(O(W^2)\)；对 \(r=p\) 计 \(O(W\log p)\)，由 Mertens 求和。当 \(\omega(r)\ge2\)，置
\(F_r(x)=\sum_{c\mid r}\mu(c)(x-\log c)_+\)，\(A_w(r)=(w^{-1}\int|F_r|^2)^{1/2}\)。[R90r-B §2 (2)–(4)](../../round90/repository/raw-records.md) 的倾斜 Plancherel 价为
\[
 \sum_r\frac{G_*(r)}r r^{1/w}(1+\log r/w)A_w(r)\ll w
       \qquad(\omega(r)\ge2).
\]
该处频率 T 的节省为 \(T^{\sqrt2-3/2}\) 乘固定对数幂；这里不给每个 c 单算绝对值。以 \(\psi''\) 的有限测度表 \(\psi(s)=\int (v-s)_+\,d\psi''(v)\)，平移及反射得 \(\|\mathcal K_{r,t}\|_2\le4\sqrt w A_w(r)\)。Cauchy 乘支撑平方根即得 (4)。亦可在左端对每个 r 先取 t 或 \(\psi\) 的上确界，**在** x 积分之后。

## 4. 回到真轴与模型，不引入额外筛模

在真表、模型都只用奇 n。记 \(r_j=\prod_{p\mid n,p\le Z_j}p\)，\(Z_j=e^{w_j},\ w_j=2^{-j}W\)，显式只记录不同素。取 \(\kappa=.001\)，首个 \(j\ge0\) 使 \(r_j\le X^\kappa\)，截至 \(w_j\le L^{1/20}\) 的第一层。若仍失败，则 n 数目 \(\ll XL e^{-\kappa L^{19/20}}\) 由对小素平方自由除数用 \(r^{1/w_j}\) 得；配 Cauchy、定阶除数矩与 \(g\le C\tau\) 可忽略。这里不会因 \(\delta\) 固定和 \(X\to\infty\) 的顺序丢失上价。

固定一层，记 \(r=r_j,\ w=w_j,\ Z=Z_j\)。\(j=0\) 置 \(f=1\)；\(j\ge1\) 时从 \(Z<p\le Z^2\) 的不同真因子中按大小顺序选取，至
\(X^\kappa<b_0=rf\le X^{2\kappa}\)
首次成立，\(j=0\) 也记 \(b_0=r\)。每个缺段 d 的非零项分解唯一为
\[
                  d=c\,c_0 d_0,\quad c\mid r,\quad c_0\mid f,\quad
         (c_0d_0, r)=1,\quad(d_0,f)=1,\quad P^-(d_0)>Z .
\]
在 \(j=0\) 时 \(d_0=b\)，且 \(P^-(d_0)>U\)。在 \(j\ge1\) 时，d₀ 可含 \((Z,Y]\) 中不在 f 的素，**仍无** \((Y,U]\) 素因子，大素部仍为 b。每个固定 \(c_0,d_0\) 的 c 之和正好给 \(\mathcal K_{r,n}(\log(c_0d_0))/\log n\) 乘 \(\mu(c_0d_0)\)，因为 r 中每素均已在 n 上，与大素部标签无关。取绝对值后才可丢掉若干支撑。重复素无妨，真实条件总给 \(M=b_0d_0\mid n\)。由支撑 \(X^{.49}<d_0<X^{.501}\)（因 \(c c_0\le X^{.002}\)），于是 \(M<X^{.503}\)。

先说共同代价。将 n 轴按 \(\log n\) 切成宽 \(L^{-20}\) 的格，末格可外扩到同宽。对于每个 \(d_0\)，在格内冻结 t 代 n 进 \(\mathcal K\)。以真实剩余 \(q=n/M\)，在 \(p\le Z,\ p\nmid r\) 的奇素排 q 的零根，真素档亦在 \(p\le X^{.001}\) 排 \(Mq+h\) 的根。由 [R90r §3 (6)](../../round90/repository/power-records.md) 的初等两根上筛，格内真实 q 数至多
\[
       \ll\frac{X L^{-20}}{M w L}G_*(r).
\]
这里 \(G_*(fd_0)=1+o(1)\)，且 q 区间长 \(\gg X^{.49}\)。模型档不查第二根，少一个 L 分母，但补 \(g(n)/\log(n+h)\ll G_*(r)/L\)；实际 \(p\le Z\) 小素恰在 r 内，第一根仅损 \(\prod_{p\mid r}p/(p-1)\)。二者相乘正是 \(G_*(r)\)。故合并 \(1/\log n\) 及 H 后，两档都至多是对各 t 格的均匀平均、在每个 t 取
\[
 \ll\frac1w\sum_{r,f,c_0}\frac{G_*(r)}{rf}
      \sum_{d_0}\frac{|\mathcal K_{r,t}(\log(c_0d_0))|}{d_0} .          \tag{5}
\]
冻结误差以 \(O(\tau(r)L^{-20})\) 替代分子即可，且 \(\sum_r G_*(r)\tau(r)/r\ll w^2\)，\(\sum_f\tau(f)/f\ll1\)（限单带），\(\sum_{d_0\le2X}1/d_0\ll L\)，故共 \(o(1)\)，对 \(O(\log L)\) 层亦然。

**首层。** 在 \(d_0=b\) 轴再按 \(\log b\) 切宽 \(L^{-20}\) 的格。每格的 \(1/b\) 和至多 \(O(L^{-20}/L)\)：以一枚 \(>U\) 真素作最后轴，经典 PNT 给每个固定其余积的该价，余积在 \((U,2X]\) 中素因子组成，倒数和 \(O(1)\)。因此把 (5) 内和以
\(O(L^{-1}\int|\mathcal K_{r,t}(x)|dx)\)
控制，加先前同级冻结误差即可（格内上确界与均值相差 \(O(\tau(r)L^{-20})\)）。由 (4) 总价 \(\ll W/L\)。\(b=1\) 不可能；\(\Omega(b)=5\) 时五素必均在
\[
                    X^{.1-3\delta}<p\le X^{.1+14\delta},
\]
因 \(b\le(2X)^{.5+\delta}\)，每一枚其余素的倒数和 \(O(\delta)\)。故这层再得 \(\delta^4\)。格内追加的上边界只用以删支持，末素的 PNT 上包可放宽到整格。

**以后各层。** 合 c 后可忘掉 \(d_0\) 除 Z 粗以外的限制。上式同样切格，Z 粗的 \(1/d_0\) 质量由 [R90r §3 (6)](../../round90/repository/power-records.md) 单根筛至 Z，至多 \(O(L^{-20}/w)\)。改 (5) 内和为 \(O(w^{-1}\int|\mathcal K_{r,t}|)\) 及同级冻结误差。插入 \((rf/X^\kappa)^{1/w}\ge1\)，由 (4) 及 \(\sum_f\tau(f)f^{1/w}/f\ll1\)，每层得
\[
                \ll (W/w)^2 e^{-\kappa L/w} .
\]
按 j 求和为 \(O(e^{-c/\delta})\)，可取 \(c=\kappa/4\)。此上包在合 c 后已对每个 \(c_0,d_0\) 取绝对值；放开标签时不再加 b 的个数。至此证 (2)。

## 5. 推论、限制及可核入口

先忘掉 b 标签，再取 \(\psi(s)=(1-|s|)_+\)，有逐点恒等式
\[
       \sum_b T_b=[R_{1/2+\delta}-2R_{1/2}+R_{1/2-\delta}].
\]
模型合计是 \(o_\delta(1)\)，因为支撑的 d 在 \(X^{.49}\) 以上，奇模 \(\mu(d)/\phi(d)\) 的 Mertens 和有任意对数省 [LD1 (3)](../../round86/long-divisors/ledger.md)，而权变差有界。再用 [LD14 §5](../../round90/long-divisors/linear.md) 的两个短端各为 \(1+o(1)\)，得 (1)。相同证明给任一 \(\psi\) 的**合计** \(O(\delta)\)，不意味着每个 \(M_b\) 是零。阶跃函数不满足 \(\psi''\) 的有限变差条件。特别将 (1) 除以 \(\delta\) 后只有 \(O(1)\)，不是导数为 0。两价不是对 d 与互补 d′ 同时任意分组；不声称真实双素项有额外正收益。

数值入口：**py -3 -B crossing_check.py**。有理核对参数、逐素主项和真实两号有限样本上“先分大素部、再合小素、再按允许素层缩级”的整数恒等式。为在小样本中出现各分支，有限检验使用独立示意截点和加性整数长度；不以数值代替 (1)–(2) 的极限证明。
