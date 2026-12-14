# R94 LD27 · 一低一高的反商：负号占比与两种临界速度

沿 [LD25](../../round93/long-divisors/left.md)、[LD26](../../round93/long-divisors/mixed.md)。\(h=\pm2\) 分别固定，\(m=n+h,\ X<n\le2X,\ L=\log X,\ell=\log L,\ H=\mathfrak S X/L^2\)，\(\mathfrak S=2\prod_{p>2}(1-(p-1)^{-2})\)。写
\(\langle f,g\rangle=H^{-1}\sum f(n)g(m),\ [g]_{-h}=\langle P,g\rangle\)，P 真素；改 h 方向时可移有界个端点。实阶
\[
 C_k(n)=\sum_{d\mid n}\mu(d)(1-\log_n d)^k,\qquad 0^0:=0,\quad n>1.
\]
不去偶数、重复素或素幂。除前述项目输入（包括 LD26 的 Hughes 转用）外无需新的分布猜想。不主张优先性。

## 1. 结论

任意随 X 移动的实数 \(0\le k\le1\le j\le2\)，令
\[
 a=1-k,\quad b=j-1,\quad U_k=L^a A_k-1,\quad
 \epsilon=(1+\log\ell)/\ell,
\]
\(A_k\) 是 LD25 §2 的连续正函数，\(A_1=1\)。一致有
\[
 \boxed{\begin{split}
 \langle |C_k|, C_j\rangle
       &=[C_j]_{-h}+ j U_k+O(L^a\epsilon),\\
 \langle |C_k|, |C_j|\rangle
       &=[|C_j|]_{-h}+(2-L^{-b})U_k+O(L^a\epsilon),\\
 |\langle C_k,C_j\rangle|+|\langle C_k,|C_j|\rangle|
       &\ll_\delta L^{(.5+\delta)a},\qquad 0<\delta<1/4.
 \end{split}}                                                      \tag{1}
\]
前两行仅需 LD25 的短模工具和 [LD21](../../round92/long-divisors/edge.md) 的正价。最后一行中，第二个绝对相关要新付漏带和重复素，不能仅由 LD26 的有号界推出。若 \(a\ell\to\infty\)，则对 \(\sigma,\tau=\pm1\)，
\[
 \frac{\langle(\sigma C_k)_+,(\tau C_j)_+\rangle}
      {\langle |C_k|,|C_j|\rangle}
  =\frac14\left(1+\frac{\tau j}{2-L^{-b}}\right)+o(1).                \tag{2}
\]
固定 \(1<j\le2\) 时右端负号**合计** \((2-j)/4+o(1)\)；若 \(b\ell\to d<\infty\)，则为 \((1-e^{-d})/(2(2-e^{-d}))+o(1)\)。这是原样本上按 \(|C_k C_j|\) 的占比，不是按行数。若 \(a\ell\) 有界，(1) 保留两种真素行价；没有用 (2) 穿入一阶对。

## 2. 反商与重复素

令
\[
 V_j(m)=\sum_{l\mid m}\mu(l)(\log_m l)^j,\quad
 \xi=1-\log_m\operatorname{rad}(m),\quad
 M_u(m)=\prod_{p\mid m}(1-e^{-u\log_m p}),\quad K_u(m)=e^{-u\xi} M_u(m).
\]
反商用 \(\log_m l\) 而非 \(\log_m(m/l)\)。对 \(\omega(m)\ge2,\ 0<b<1\)，LD21 §2 的两次分部给
\[
 V_j=c_b\int_0^\infty M_u u^{-2-b}du,\quad
 |C_j|=c_b\int_0^\infty K_u u^{-2-b}du,\quad
 c_b=\frac{b(1+b)}{\Gamma(1-b)}\ll b(1-b).
\]
故
\[
                |C_j|=2 C_1+V_j+\mathcal E_j.                        \tag{3}
\]
这里 \(\mathcal E_j\le0\) 于 \(\omega\ge2\)，即上两积分之后者减前者。于真素 \(V_j=-1\)，故 \(\mathcal E_j=0\)；合数素幂按 (3) 定义，均为 \(O(1)\)。在 \(j=1,2\) 对任意 m 余项皆为 0，由逐行连续或直接展开（在 \(\omega=1\) 用 \(C_j(p^r)=1-(1-1/r)^j\)）。特别，不能把有平方因子的行一律按方自由定价。

以下 \(B_t\) 为 LD21 §3 的正上包，\(t'=\min(t,L)\)。对 \(t\ge1\)，
\[
 \begin{split}
 \langle B_t, |C_j|+|V_j|+C_1\rangle&\ll t',\\
 \langle B_t,|\mathcal E_j|\rangle&\ll t' b L^{-b}+O(X^{-1/3}).
 \end{split}                                                       \tag{4}
\]
第一行：当 \(\omega(m)\ge2\)，有 \(K_u\le M_u\le u^2B_1\) 于 \(u<1\)，其余 \(\le B_u\)。用 LD21 (4)；将 \(u^2\) 或 \(\min(u,L)\) 分段积分再乘 \(c_b\)，一致有界。真素轴单付 LD21 (4)，合数素幂可略。第二行：对 \(0<u\le L\)，
\[
       \langle B_t,M_u-K_u\rangle\ll t' u^2/L.                       \tag{5}
\]
确实差只在某个 \(p^2\mid m\) 时出现，先用 \(1-e^{-u\xi}\le1\)。若 \(1\le u\le L\)，将 \(1-e^{-u\log_m p}\le2u\log p/L\) 提出一次，其余因子保留去 p 的 \(B_u\)，付 LD21 (4) 强制平方版。若 \(0<u<1\) 且 \(\omega(m)\ge2\)，其余素另提 u 并保去 p 的 \(B_1\)；若只有一个不同素，则保留 \(1-e^{-u\xi}\le u\)，去 p 的 \(B_1=1\)。两档 \(p\le X^{.01}\) 求和用 \(\sum_p(\log p)/p^2<\infty\)，包括 2。较大 p 直接 \(O(X^{.99})\) 行，小 u 档仍有 \(u^2\)。这证明 (5)；\(u>L\) 则用 \(O(t'L)\)。分段积分乘 \(c_b\) 即得 (4)，其中 \(bL^{-b}\ll1/\ell\)。

## 3. 真双行上计算反商

记 \(d(t)=L G(t/L)/\mathfrak S\)，G 为 LD25 (4)，\(d(t)\asymp t'\)。取 \(T=C\ell\) 的固定 C 充分大。则 \(T\le t\le\infty\) 时，
\[
 \langle K_t,C_j\rangle=d(t)\big(j+O(1/L)\big),\qquad
 \langle K_t,V_j\rangle=d(t)\big(-L^{-b}+O(1/\ell)\big).               \tag{6}
\]

在 \(n=x\) 处设 \(s=t/\log x,\ r=\log(x+h)\)。写 \(K_t(n)=\Phi_s(n)=\sum_{d\mid n}h_s(d)\) 如 LD25 §3。将 d 截至 \(X^{.1}\)，真实和除 H 后至多 \(O(L^{-10})\)，由该处 Rankin 证明（右轴逐点 \(O(1)\)，亦可用除数矩）。对 \(l\mid m\) 两个权统一处理。
* \(l\le X^{.55}\) 时逐 d,l 取 CRT 主项 \(1_{(d,l)\mid2}/[d,l]\)，方括号是最小公倍数。 \(h_s(d)\) 变化率按 LD25 §3；两个幂权沿 x 单调且有界。总取整误差除 H 前 \(O(X^{.65})\)。
* \(l>X^{.55}\) 写 \(m=ql\)，\(q\ll X^{.45}\)。固定 q，\(ql\equiv h\bmod d\)，\(\mu(l)\) 按 LD25 §3 三支的无中心 μ-BV，非单位的偶支移出一次 2 后取 l 的奇半值（即 \(l=2l'\)，\(l'\) 奇）。共同端 \( (x+h)/q\) 或其半，均 \(\gg X^{.55}\)，下限 \(X^{.55}\) 同样公用。所查模 \(\le X^{.1}\)，每模有界重数。两个权为 \((\log q/r)^j,(1-\log q/r)^j\)，对 \(\log x\) 的变化率一致有界，\(q=1\) 单列。故先对模求和再积分，用 \(\sum1/q\ll L\)，除 H 后也是 \(O(L^{-10})\)。这里用的是 μ 的无中心估计，不是把素数任意配到长模。
* 将 CRT 主项中的 d 补全， \(1/[d,l]\le2/(dl)\) 于允许对，损失 \(O(L)\) 由 LD25 的 Rankin 余量吸收。

在主项中以 \(l^{-v}\) 作形式标记。对 \(v>0\)，令 \(H_p=H_p(s)=(1-p^{-s})/(p-p^{-s})\)，则
\[
 \begin{split}
 F^\sharp(s,v)&=\sum_{d,l}
 \frac{h_s(d)\mu(l)1_{(d,l)\mid 2}}{[d,l]}l^{-v}\\
 &=\frac{1+(1-2^{-v})H_2}{2}
    \prod_{p>2}\big(A_p-p^{-1-v}\big)
    =G(s) Z_s(v)/\zeta(1+v),\\
 &\hspace{10mm} A_p=1-1/p+(1-1/p)H_p,\quad Z_s(0)=1.
 \end{split}                                                       \tag{7}
\]
在奇 p 处 \(p\mid m\) 强迫 \(p\nmid n\)，而 \(2\mid m\) 正是 \(2\mid n\)，条件在偶数上的第一轴局部均值是 \(H_2\)。因子故如上。具体，\(g_p=(A_p-1/p)/(1-1/p)\) 为 G 在奇 p 的因子。令 \(w=p^{-v}\)，则 \(Z_s\) 的奇 p 因子
\[
 \frac{A_p-w/p}{g_p(1-w/p)}
   =\frac{A_p}{g_p}+\frac{A_p-1}{g_p}\sum_{r'\ge1} w^{r'}p^{-r'}
\]
常数项为 \(1+O(p^{-2})\)，\(g_p\ge1/2\)。2 因子为
\((1+(1-w)H_2)/(2-w)\)。故 \(Z_s(v)=\sum_z z_s(z)z^{-v}\) 有
\(\sum|z_s(z)|z^{1/4}\ll1\) 一致于 \(s>0\) 及 \(\infty\)。每个局部在 \(v=0\) 都是 1。

记 \(T_s(l)=\sum_{zu=l}z_s(z)\mu(u)/u,\ W_s(y)=\sum_{l\le e^y}T_s(l)\)。则 \(W_s(y)\ll_N(1+y)^{-N}\) 对 \(y\ge0\) 任意固定 N 成立，由 PNT 与上式将 z 在 \(e^{y/2}\) 切开。且
\(\int_0^\infty W_s(y)\,dy=1\)，因为 \(Z_s(v)/\zeta(1+v)=v\int_0^\infty W_s(y)e^{-vy}dy\)，在 \(v=0\) 除 v 取极限。保留原上限 \(\log l\le .55L\) 分部，始点取 \(0^-\)，有
\[
 \begin{split}
 \sum T_s(l)(1-\log l/r)^j&=j/r+O(L^{-2}),\\
 \sum T_s(l)(\log l/r)^j&=-j r^{-j}\int_0^\infty y^b W_s(y)dy+O_N(L^{-N})
              =-r^{-1}\big(L^{-b}+O(1/\ell)\big).
 \end{split}
\]
前式用截段内 \((1-y/r)^b=1+O(y/r)\)；后式由 \(\int y^b W_s(y)dy=1+O(b)\)，在 0 附近只付 \(|\log y|\)，并用 \(bL^{-b}\ll1/\ell\)。反商的负号来自分部，不是对正核的符号猜测。乘 \(G(s)\) 再取 \(H^{-1}\int_I dx\)，由 LD25 §2 的对数导数，两端分母改 L 只费相对 \(O(1/L)\)。得 (6)。

## 4. 不丢低端符号

令 \(J_t=(-1)^{\omega}K_t,\ D=L^{.5+\delta}\)。则
\[
           |\langle J_t,|C_j|\rangle|\ll_\delta\min(t,D).              \tag{8}
\]
当 \(t\le D\) 只需 (4)，\(t<1\) 时有 \(K_t\le t B_1\)。当 \(t>D\)，(3) 中 \(C_1\) 用 LD26 (4)。\(V_j\) 用 LD26 (3)，权为
\(w(q,m)=(1-\log_m q)^j\)，对两对数变量皆一致 Lipschitz，\(q=1\) 另取 1。漏标部分用 LD26 §4 的 B 上包，照 (4) 第一行积分即可，所费 \(O_\delta(D)\)。

若对 \(\mathcal E_j\) 只代 (4) 将不够。合数素幂可略；对于其余行直接用 (3) 中 \(K_u-M_u\) 的积分，\(0<u<T\) 由 (5) 所费
\[
       \ll c_b\, t' L^{-1}\int_0^T u^{-b}du\ll T.
\]
对 \(u\ge T\) 用全行
\(\langle J_t,K_u\rangle,\langle J_t,M_u\rangle\ll L^{-5}\)。
第一式是 LD25 (6)，第二式以
\(M_u(m)=\sum_{e\mid m}\mu(e)\exp(-u\log e/\log m)\)
（这里 \(e\) 是除数）代该处 \(K_u\)：一次项高度仍 \(p^{-u/\log m}\)，高次项为 0，截 \(e\le X^{.1}\) 的 Rankin 与变差、三支无中心 μ-BV 逐字适用。两者对真素 m 没有差，合数素幂在这一积分中仍可略。两端点 \(b=0,1\) 没有校正。得 (8)。

## 5. 合账

按 LD25 §2 取 \(\nu_k\)。当 \(k<1\)， \(C_k=-\int J_t\,d\nu_k,\ |C_k|=\int K_t\,d\nu_k\)。由 (8) 与
\(\int\min(t,D)d\nu_k=D^a/\Gamma(1+a)\)
得 (1) 第三行第二项，第一项即 LD26 (5)。\(k=1\) 用 (4) 单真素上包。对前两行，先在低轴只保 \(\omega(n)\ge2\)。小 \(t<T\) 用 (4) 的第一行，上包改为 \(t^2 B_1\) 于 \(t<1\)；大 \(t\ge T\) 恢复全轴，再用 (3)–(6)。两次边界依 LD25 §4 (7) 共费
\(O(a+T^a-1)=O(L^a\epsilon)\)；合数素幂的支出可略。主系数
\[
 \int_{t\ge T}d(t)d\nu_k(t)=L^a A_k-1+O(L^a\epsilon)
\]
同 LD25 §4（\(t<T\) 的 Euler 除去项不可忽略）。(4) 第二行及 (6) 的误差积分 \(O(L^a/\ell)\)。最后加回真素 n；\(k=1\) 直接用 \(C_1=P\) 除合数素幂外逐行成立。得 (1)。因 \(A_k\) 一致正，\([|C_j|]_{-h}\ll1\)，若 \(a\ell\to\infty\)，则分母 \(\sim (2-L^{-b})L^aA_k\)，两个含低端符号的量皆相对趋 0。正部展开得 (2)。

**复算**：[reverse_check.py](reverse_check.py) 检验 (3) 的空位、重复素、全行两种移动卷积与反商，(7) 的奇偶局部、分部方向和离散四符号。系数或比例的有限样本不是无穷界的证明。
