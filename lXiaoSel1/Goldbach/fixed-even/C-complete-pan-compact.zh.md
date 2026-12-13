# C　先合并同一整数的除数项，控制双长边的小素因子尾部

沿用 [双大除数稿](C-complete-pan.zh.md) 的 \(I,L,\eta,\psi,\lambda,\mathfrak S_N,U,D_N,s_\eta\)，取 \(N\) 为单个充分大偶数。本文把平滑双长边本身的绝对矩压到 \(O(U)\)，并使两侧出现很小素因子的部分在同一尺度上一致趋零。最后给出只含有限个真素因子的极限式。这个顺序允许 [逐模数取负部发散](C-pan-review.zh.md)，因为绝对值放在同一整数上合并除数项之后。

## 1　可用于两侧的估计

取 \(F,G\in C_c^8(\mathbb R)\)，记
\[
 K_F(n)=\sum_{d\mid n}\lambda(d)F(\log d/L),\qquad
 \mathcal N(F)=\int_{\mathbb R}(1+|t|)^{13/2}|\widehat F(t)|\,dt.
\]
用 \(e(t)=\exp(2\pi it)\) 约定 Fourier 变换，故 \(\mathcal N(F)<\infty\)。下列和均指 \(x+y=N,\ x,y\in I\)。对 \(0<\xi<1\)，有
\[
 \begin{aligned}
 \sum |K_F(x)K_G(y)|
    &\ll_\eta U\,\mathcal N(F)\mathcal N(G),\\
 \sum_{P^-(xy)\le N^\xi}|K_F(x)K_G(y)|
    &\ll_\eta \sqrt{\xi}\,U\,\mathcal N(F)\mathcal N(G).
 \end{aligned}\tag{1}
\]
第二式中的常数不依赖 \(\xi\)。本稿只对具有所示范数的平滑函数作这种绝对估计，不把 (1) 直接用于硬截断。

## 2　从 Möbius 卷积得到非负乘法上界

定义 \(T=1+2\pi |t|\) 及
\[
 w_T(p)=\min(2,T\log p/L),\qquad
 v_T(p)=\max(w_T(p),\sqrt{w_T(p)}),\qquad
 f_T(n)=\prod_{p\mid n}v_T(p).
\]
对 \(n\in I\) 用 Fourier 反演得
\[
 K_F(n)=\int \widehat F(t)
 \sum_{b\mid n}\psi(b)e(t\log b/L)
           \prod_{p\mid n/b}(1-e(t\log p/L))\,dt .
\]
这是有限除数和的精确展开，允许 \(n\) 有平方因子。每个非零 \(\psi(b)\) 只用两枚或三枚至少为 \(N^{\eta/10}\) 的素数，故候选数目 \(O_\eta(1)\)。从 \(p\mid n\) 的完整乘积中删去的素数至多三枚，每枚 \(w_T(p)\ge\eta/10\)。因此
\[
 |K_F(n)|\ll_\eta \int |\widehat F(t)|\prod_{p\mid n}w_T(p)\,dt
   \le C_\eta \int|\widehat F(t)| f_T(n)\,dt .
\]
若 \(P^-(n)\le N^\xi\)，对最小素因子使用 \(w_T(p)/v_T(p)\le\sqrt{T\xi}\)，即可在最后的积分内多乘 \(\sqrt{T\xi}\)。所以 (1) 归结为
\[
 \boxed{\displaystyle
    \sum f_T(x) f_S(y)\ll U H^6,\qquad H=\max(T,S),\quad T,S\ge1 .}
 \tag{2}
\]
确实，第二式按两侧坏集的并集估计，\(H^6(\sqrt T+\sqrt S)\ll (TS)^{13/2}\)。

## 3　把大素因子的权放在两个小除数上

若 \(H>L^{.9}\)，用 \(f_T(x)\le\tau(x)\) 及 Cauchy，左端 \(\ll NL^3\ll U H^6\)。这里对偶数 \(\mathfrak S_N\) 有正的绝对下界。以下设 \(H\le L^{.9}\)，取
\[
 z=N^{1/(100H)},\qquad \log z\ge L^{.1}/100.
\]
在 \(p\le z\) 时 \(v_T(p)=\sqrt{T\log p/L}\le1/10\)，另一列同样。记 \(h\) 为 \(n\le N\) 中大于 \(z\) 的不同素因子数。用
\[
 2^h\ll
 \sum_{\substack{d\mid n,\ d\le N^{.4}\\P^-(d)>z}}\mu^2(d)2^{\omega(d)}
 \tag{3}
\]
控制大素因子部分，约定 \(P^-(1)=+\infty\)。

为证明 (3)，把这些素数每五枚一组，余下至多四枚暂不选。组内选零、一或两枚，赋予 \(2^{\#\text{选中}}\) 权。总质量 \(1+10+40=51\)。归一化后每一枚入选概率为 \((2+4\cdot4)/51=18/51\)。各组独立选取，令 \(d\) 为已选素数之积，则
\(\mathbb E\log d\le(18/51)\log n\)。由 Markov，\(\log d\le.4 L\) 留下至少 \(1-(18/51)/.4>0\) 的固定比例。不同选择给不同 \(d\)，而 \(51^{\lfloor h/5\rfloor}\gg2^h\)，故 (3) 成立。

## 4　小素数的乘法权与两个余类的上筛

对两侧同时用 (3)，固定所得 \(d,e\le N^{.4}\)，均无 \(\le z\) 的素因子。若 \((d,e)\nmid N\) 则无贡献。否则 \(d\mid x,e\mid y\) 使 \(x\) 占一个模 \([d,e]\) 的类，沿此类用整数变量 \(j\) 参数化。对每个 \(p\le z\)，独立地以概率 \(1-v_T(p)\) 删除 \(p\mid x\) 的类，以概率 \(1-v_S(p)\) 删除 \(p\mid y\) 的类。所有素数、两种删除试验均独立。任意一对 \(x,y\) 留下的概率正是两组小素数权的乘积。

固定一次试验。每个 \(p\) 在 \(j\) 上删除 \(r_p\le2\) 个余类，因 \((p,[d,e])=1\)。若 \(p\mid N\)，两类相同，故 \(r_p\le1\)，这包含 \(p=2\)。用二维 Selberg 上筛，存留数至多
\[
 \ll \frac{N}{[d,e]}\prod_{p\le z}(1-r_p/p)+O(N^{.1+o(1)}).
 \tag{4}
\]
以下给出所需常数的一致性。只用 \(r_p>0\) 的素数，置 \(g(p)=r_p/p,\ h_1(p)=g(p)/(1-g(p))\)，在平方自由数上乘性延伸。取 \(R_0=N^{.05}\)，\(G_0=\sum_{l\le R_0}h_1(l)\) 限于这些平方自由数。全乘积 \(\prod(1+h_1(p))\) 归一化后各素数入选概率 \(r_p/p\)，故
\[
 \mathbb E\log l\le 2\sum_{p\le z}\log p/p
 \le 2\log z+O(1)\le .02 L+O(1).
\]
于是 \(G_0\) 至少为全乘积的一半。取 Selberg 对角坐标
\[
 y_l=\mu(l)h_1(l)/G_0,\qquad
 \lambda'_j=\frac1{g(j)}
           \sum_{\substack{l\le R_0\\j\mid l}}\mu(l/j)y_l .
\]
此处下标 \(j\) 是筛除数。由反演 \(\lambda'_1=1,\ |\lambda'_j|\le h_1(j)/g(j)\le N^{o(1)}\)，且
\(\sum_{i,j}\lambda'_i\lambda'_j g([i,j])=\sum_l y_l^2/h_1(l)=1/G_0\)。对同时落在每个 \(p\mid[i,j]\) 的删除类中的参数作 CRT 计数，取整误差至多 \(2^{\omega([i,j])}\)。平方权主控及 \(R_0^2N^{o(1)}\) 的取整总误差给出 (4)。

取期望。若 \(p\nmid N\)，局部期望为 \(1-(2-v_T(p)-v_S(p))/p\)。若 \(p\mid N\)，则为 \(1-(1-v_T(p)v_S(p))/p\)。与 \(v_T=v_S=0\) 的乘积相比，代价至多
\[
 \exp\left(O\left(\sum_{p\le z}\frac{\sqrt{H\log p/L}}p\right)\right)
 \ll 1 .
\]
最后一步由 \(\sum_{p\le z}\log p/p\ll\log z\) 分部求和给出 \(\sum_{p\le z}\sqrt{\log p}/p\ll\sqrt{\log z}\)。零权乘积的上界为 \(O(\mathfrak S_N/(\log z)^2)\)，这是 Mertens 乘积和奇异级数的逐素数公式。截去 \(p>z\) 时，\(p\mid N\) 的局部修正因子大于 1，\(p\nmid N\) 的小于 1 的因子形成绝对收敛且有正下界的乘积。因此 (4) 取期望后主项至多
\[
 \ll \frac{U H^2}{[d,e]}.
\]

最后，(3) 的双重调和权上界为
\[
 \sum_{\substack{d,e\le N^{.4},\ P^-(de)>z\\(d,e)\mid N}}
 \frac{\mu^2(d)\mu^2(e)2^{\omega(d)+\omega(e)}}{[d,e]}
 \le \prod_{z<p\le N}\left(1+\frac4p+\frac{4\,1_{p\mid N}}p\right)
 \ll H^4.
\]
因 \(\sum_{p\mid N,p>z}1/p\ll L/z=o(1)\)，额外局部项一致有界。由 Mertens 定理，其余部分为 \(O((\log N/\log z)^4)\)。取整误差在 \(d,e\) 上累计至多 \(N^{.4+.4+.1+o(1)}=o(U)\)。得 (2)，从而证明 (1)。

## 5　平滑双长边的实际恒等式

选固定非增光滑函数 \(a,b\) 于 \([0,1]\)，满足
\[
 a=1\ \text{于 }[0,.45],\quad a=0\ \text{于 }[.49,1],
 \qquad b=1\ \text{于 }[0,.5],\quad b=0\ \text{于 }[.505,1].
\]
令 \(g=1-b,\ h=b-a\)，各函数取任意紧支 \(C^8\) 延拓。定义 \(\mathcal Y\) 为 [实际除数稿](C-complete-pan-real.zh.md) 中既无 \(\mathcal P\) 又无 \(\mathcal C\) 的整数。对 \(y\) 还要求 \(\psi(y)\ne0\) 时，这等价于没有 \(\le N^{.01}\) 的素因子，且没有落在 \([N^{.5055},N^{.5085}]\) 的普通除数，因为此处素因子都大于 \(\exp(L^{.01})\)。则
\[
 \boxed{\displaystyle
 D_N=s_\eta^2+\frac{[K_g,K_g]+2[K_h,\psi 1_{\mathcal Y}]}U+o(1).}
 \tag{5}
\]
其中 \(K_g\) 只用 \(d>N^{1/2}\) 的真除数和自身，\(K_h\) 只用 \(N^{.45}<d<N^{.505}\)。在 \([K_h,\psi]\) 的恒等式里，低于平方根的过渡段必须使用它自己的进程估计。

证明先记 \(A_Z(n)=\sum_{d\mid n,d\le Z}\lambda(d)\)。有
\[
 [K_b,K_b]=(s_\eta^2+o(1))U,\qquad
 [K_a,\psi]=(s_\eta^2+o(1))U . \tag{6}
\]
第一式将 \(K_b\) 写成 \(A_{N^u}\) 对 \(-b'(u)du\) 的平均，\(.5\le u\le.505\)。对双截点，CRT 零频是一致主项，见 [中央方块稿第 2 节](C-complete-pan-bc.zh.md)。非零频中，任一二进尺度不超过 \(N^{.49}\) 时，由每个模数对取整误差 \(O(1)\)，总成本 \(\ll N^{.995+o(1)}\)。其余二进尺度均在 \(N^{.49}/2\) 与 \(2N^{.505}\) 之间，照该稿第 3 节处理。该节的 \(g_{\rm crt}=(d,e)>N^{.1}\) 段用 \(N^{1.01-.2+o(1)}\) 个模数对，余下段的两项幂次在尺度指数均为 .505 时最大，分别为 \(.15+1.65\cdot.505<1\) 和 \(1.875\cdot.505<1\)。Poisson 光滑化与边界成本仍有幂节省。故此处不需要两个尺度都超过 \(Q\)。

第二式按 \(-a'(u)du\) 对 \(A_{N^u}\) 平均，\(.45\le u\le.49\)，使用双大除数稿第 2、3 节的乘积 BV 及 [标记稿第 1 节](C-complete-pan-mark.zh.md) 对所有 \(N^{.45}\le Z\le N\) 的单模数主项。

再证明 \([K_h,\psi 1_{\mathcal Y^c}]=o(U)\)。对 \(d>Q=\sqrt N/L^B\) 部分，直接由实际除数稿 (1) 用 \(J=[1,N]\) 及分部求和。对 \(N^{.45}<d\le Q\)，可取 \(B\) 为充分大的固定数。此时 \(\psi 1_{\mathcal Y^c}\) 只含两枚或三枚尺度至少 \(N^{\eta/10}\) 的真素数。对每一枚素数按公比 \(1+L^{-B_1}\) 分格，去掉边界薄带，保留完整乘积盒并固定连续权。新增 \(\mathcal P,\mathcal C\) 条件只是有限个素数及其子乘积的端点，坏集和总权误差由实际除数稿第 3 节估计。每个盒可选一枚素数为第二列，余下乘积为第一列。此时 [乘积均值稿第 2 节](C-complete-pan-bv.zh.md) 的低模数证明仍成立，该证明只用两列长度都至少固定正幂、乘积 \(\asymp N\)，以及素数列的 Siegel–Walfisz 估计。故在 \((d,N)=1\) 的项可换成单位类均值 \(1_{(y,d)=1}/\varphi(d)\)。取格宽后再把 \(B\) 加大以支付全部格。若 \((d,N)>1\) 而真计数非零，\(y\) 含一枚整除 \(N\) 且至少为 \(N^{\eta/10}\) 的素因子，按除数上界有幂节省。单位类均值下对每个 \(y\) 用 \((d,Ny)=1\) 的一致单模数和，两端主项相消，再按 \(h\) 分部求和，即得此段 \(o(U)\)。

最后 \(K_g=\psi-K_b,\ K_b=K_a+K_h\)，所以
\[
 [\psi,\psi]=[K_g,K_g]+2[K_a,\psi]+2[K_h,\psi]-[K_b,K_b].
\]
由 (6) 和 \([\psi,\psi]/U=D_N+o(1)\)，得到 (5)。

## 6　有限个真素因子的判据及其限度

对任一 \(0<\xi<1\)，在 (5) 分子两项的每个和中只保留
\[
 P^-(xy)>N^\xi,\qquad \mu^2(xy)=1,\qquad (xy,N)=1 ,
\]
把所留分子除以 \(U\) 记为 \(\mathcal E_\xi(N)\)。由 (1) 取 \(F,G=g,h\) 或在 \([0,1]\) 恒等于 1 的延拓（此时 \(K_G=\psi\)），有
\[
 \limsup_{\substack{N\to\infty\\2\mid N}}
       |D_N-s_\eta^2-\mathcal E_\xi(N)|
 \ll_{\eta,a,b}\sqrt{\xi}. \tag{7}
\]
确实余下的重复素数或整除 \(N\) 的素数均大于 \(N^\xi\)，涉及的整数数目至多 \(O(N^{1-\xi}L)\)，同点除数权至多 \(N^{o(1)}\)。若 \(x,y\) 有公共素因子则它整除 \(N\)。先固定 \(\xi\) 再取 \(N\) 极限才可作这一步。

此时每侧不超过 \(1/\xi\) 个不同真素因子。若某侧 \(n=\prod_{i=1}^m p_i\)，写 \(u_i=\log p_i/L,\ s_B=\sum_{i\in B}u_i\)，则有限核为
\[
 K_F(n)=\sum_{\substack{B\subseteq[1,m]\\|B|=2,3}}
 \psi\!\left(\prod_{i\in B}p_i\right)
 \sum_{C\subseteq [1,m]\setminus B}(-1)^{|C|}F(s_B+s_C).
\]
该等式直接由卷积，保留 \(\log p_i/\log N\) 的实际尺度，不强行把坐标总和改为 1。对给定分解，先完成这两个有限和再取绝对值。由 (7) 例如有
\[
 \liminf_{2\mid N\to\infty}(D_N-s_\eta^2)
   =\lim_{\xi\downarrow0}\liminf_{2\mid N\to\infty}\mathcal E_\xi(N),
\]
上极限同理。因而原下界任务可在这个次序下逐个有限阶处理。这里既未令两个极限交换，也没有把两侧的实际联合分布替换成独立乘积。常数可依赖平滑函数和 \(\eta\)，可能很大。估计 (7) 给出尾部可忽略性，尚未给出有限阶核心的有符号下界。
