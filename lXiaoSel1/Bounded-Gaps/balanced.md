# A coherent bilinear removal at the top of the 37-shift support

**Paper argument, not independently reviewed. No final gap theorem.**
This concerns actual integer products and actual progression errors,
not a model. It combines elementary centring at a divisor, two applications
of Cauchy's inequality, Poisson summation, and the prime-modulus Weil
bound for classical Kloosterman sums. For the already sub-half shared
modulus use [Polymath8a, Definition 2.5 and Theorem 2.9](https://arxiv.org/pdf/1402.0811#page=9).
No fixed-integer residue theorem is applied to a changing CRT class.
We do not claim a literature priority for the estimate.

## 1. Statement

Let $MN\asymp X$, $M,N\ge X^c$, $c>0$ fixed, and take two sequences
$u_m,v_n$ on dyadic intervals of these scales, bounded by $L^C$,
$L=\log X$. Assume $v$ satisfies the Siegel–Walfisz property of
Polymath8a, including coprimality insertions. Complex sequences may be
split into real and imaginary parts. For each prime fix a nonzero class,
coherently extended by CRT to classes $a_l$ at squarefree moduli $l$.
These prime classes may depend on $X$. Write
\[
 D_l=\sum_{m,n}u_m v_n
 \left(1_{mn\equiv a_l\bmod l}-\frac{1_{(mn,l)=1}}{\varphi(l)}\right).
\]
Consider moduli $l=qr$, $q\asymp Q$, $r\asymp R$, $l$ squarefree.
Set $H=QR^2/M$. Suppose that for some fixed $\delta>0$,
\[
 \begin{gathered}
 Q\le X^{-\delta}\min(N,M),\qquad QR\ge N X^\delta,\qquad
 QR\le X^{.55},\qquad H\ge X^\delta,\\
 H^2\sqrt Q\,R^2\le N X^{-\delta}.                                           \tag{1}
 \end{gathered}
\]
Then uniformly in the coherent classes, for any fixed $A,D>0$,
\[
 \sum_{l}\tau(l)^D|D_l|\ll X L^{-A}.                                         \tag{2}
\]
One may take any subset of these moduli. A finite union or a log-power
number of dyadic sets works with common fixed slack. Neither $u$ nor $v$
may depend on the individual modulus. A sharp additional condition
$X<mn\le2X$ is allowed by splitting the $m$ interval into relative
pieces of width $L^{-B}$ and intersecting the $n$ interval accordingly,
provided the SW hypothesis persists upon interval restriction.
The two boundary strips cost $\ll X L^{-A}$ after summation for sufficiently
large $B$ by the elementary divisor counting in kl2-hb.md §5; here
$.55+.4<1$.

If $QR=X^s,R=X^v,N=X^\alpha$, the last inequality of (1), up to
subpower factors, is $2.5s+3.5v+\alpha<2$. At $s=.5399$, $\alpha=.5$,
one may use $.0405\le v\le.0425$. This parameter illustration does not
claim that the rounded 37-dimensional weight fills its entire nominal
support. Section 6 exhibits a nonzero box at $s>.53841$.

## 2. Centre only the private modulus

It suffices to prove a signed estimate with arbitrary coefficients
$|\lambda_{q,r}|\le1$ and arbitrary subsets of pairs, by assigning each
$l$ one factorization and taking its phase. Insert $\tau(l)^D$ afterwards
by Cauchy with measure $|D_l|$, since $|D_l|\ll XL^{C'}/l$ as follows
from divisor counting. Fixed log-power coefficients also cost only log
powers.

Take $Z=L^B$ with $B$ arbitrarily large but fixed. We may assume
$P^-(r)>Z$, with possibly reduced slack. Indeed write $r=r_0r_1$ with
$r_0$ its full $Z$-smooth part. For any fixed $0<\epsilon<\delta/10$
discard $r_0>X^\epsilon$: multiplying the harmonic sum of these pairs
by $r_0^{1/\log Z}$ costs only a log power by the Euler product
($p^{1/\log Z}\le e$ at $p\le Z$), while the threshold saves
$X^{-\epsilon/\log Z}$. Otherwise transfer $r_0$ to $q$ and re-dyadize;
$QR$ stays comparable, $Q$ grows by at most $X^\epsilon$ up to constants,
$H$ shrinks by at most this factor and $H^2\sqrt Q R^2/N$ does not
increase by a power. Assigning one factorization per $l$ prevents
duplicate pairs after moving the primes.

Put
\[
 B_{q,r}(m,n)=1_{mn\equiv a_q\bmod q}\,1_{(n,r)=1}
                    (1_{mn\equiv a_r\bmod r}-1/r).
\]
Replacing the kernel in $D_{qr}$ by $B_{q,r}$ leaves $D_q/r$ and
errors of total size $\ll X L^{C'}/Z$. In detail the exact remainder
after these two terms has three parts: the $q$-class with $(n,r)>1$
divided by $r$, the principal term for $q$ with $(mn,r)>1$ divided by
$r$, and the difference between $1/r$ and $1/\varphi(r)$ on the
primitive principal term. For a prime $p\mid r$, count $t=mn$ with
$t\equiv a_q\bmod q$ and $p\mid t$ as a progression for $t/p$ modulo
$q$ with divisor cost $\tau(t)\le2\tau(t/p)$. This gives
$\ll XL^{C'}/(qp)$ since $qp\le X^{.55+o(1)}$ and the short divisor test
of kl2-hb.md §5 applies. The principal errors follow by ordinary counting
and $\sum_{p\mid r}1/p\ll L/Z$. Finally $Q\le X^{1/2-\delta+o(1)}$, so
$\sum_{q,r}|D_q|/r\ll_A X L^{-A}$ by bilinear BV. The exponent $C'$
throughout can be chosen independently of $B$.

By Cauchy in $q,m$, with a nonnegative smooth dyadic majorant
$\Psi(m/M)$ equal to one on the original support, it remains to show
\[
 T:=\sum_q\sum_m\Psi(m/M)
       \left|\sum_{r,n}\lambda_{q,r}v_n B_{q,r}(m,n)\right|^2
       \ll_A \frac{MN^2}{Q} L^{-A}.                                         \tag{3}
\]
The first Cauchy cost squared is $O(QM L^{2C})$.

## 3. Coincidences and zero terms

Expand (3), with private moduli $r_1,r_2$ and variables $n,n'$.
Both require the same $q$-condition, so $n'=n+kq$ with $|k|\ll N/Q$.
Write $g=(r_1,r_2)$. All raw sequence coefficients are bounded by log
powers. The following estimates for (3) allow a fixed extra log power.

* For $k=0$, the joint actual hit counts $t=mn$ in a single primitive
  class modulo $q[r_1,r_2]$. This is $\ll X L^{C'}/(q[r_1,r_2])$
  by short divisor counting: $QR^2=M H$ is $<X^{.6}$ in the applications.
  More generally (1) gives $R^4Q^{5/2}\le M^2 N/R^2$ and hence
  $(QR^2)^3\le M^2 N\sqrt Q$, which by $Q<N$ and $MN\asymp X$
  implies $QR^2\le X^{2/3+o(1)}$; in that case use the same greedy
  short-divisor argument with $X^{.25}$ in place of $X^{.4}$. The
  mixed and constant parts have the same or smaller cost. Summing gives
  $\ll XL^{C'}$ since $\sum_{r_1,r_2\asymp R}(r_1,r_2)/R^2\ll L$.
  This saves $Q/N$ in (3).
* Suppose $k\ne0$, $g>1$. The terms with at least one $-1/r_i$ cost
  $\ll (MN^2/Q)L^{C'}/Z$: discard the other variable's support after
  bounding its coefficient, use $O(N/Q)$ choices of $k$, and count
  $mn$ in the $qr_1$-class for the first actual hit (or $mn'$ in the
  $qr_2$-class for the other). The two constant terms use just the
  $q$-class. The number of such ordered pairs of private moduli is
  $\ll R^2/Z$ by summing over common primes $>Z$.
* For $g>1$ keep the joint actual hit only. Coherence at $g$ forces
  $g\mid k$. Write $g\asymp G$, $b=qg$, $s_i=r_i/g\asymp S=R/G$,
  $n'=n+b j$, $0<|j|\ll N/(QG)$. Here $(b,s_1s_2)=(s_1,s_2)=1$.
  There is at most one residue for $m$ modulo $bs_1s_2$.
  The zero frequency after Poisson costs
  \[
       \ll L^{C'} (QG)S^2\frac{N^2}{QG}\frac{M}{QG S^2}
       = L^{C'}\frac{MN^2}{QG}.
  \]
  Sum dyadically from $G\gg Z$. Only $QG\ll N$ can occur.
* For $g=1$ keep the two **centred** factors together. Use the same
  notation with $G=g=1$. Conditional on the $q$-class, their product
  has zero average by CRT, so there is no zero frequency. For each
  $s_i=r_i$ the local Fourier coefficient is the actual-hit exponential
  if $s_i\nmid h$, zero otherwise, since the constant $1/s_i$ cancels
  exactly at multiples of $s_i$. This is true for composite $s_i$ too.

## 4. The second Cauchy inequality

Let $e_d(x)=\exp(2\pi i x/d)$ with inverses read modulo the subscript.
The combined modulus $bs_1s_2\asymp QR^2/G$ is at least a constant
times $(QR)^2/N\gg N X^{2\delta}$ since $QG\ll N$.
Put $H_G=H/G$. Poisson in $m$ in either remaining case of §3 gives a
factor $M/(bs_1s_2)\asymp1/H_G$, a smooth Fourier weight and, for
$h\ne0$, the phase
\[
 e_b(ha_b\overline{s_1s_2}\,\bar n)
 e_{s_1}(ha_{s_1}\overline{bs_2}\,\bar n)
 e_{s_2}(ha_{s_2}\overline{bs_1}\,\overline{n+bj}).                          \tag{4}
\]
Set it to zero wherever a required inverse in $n$ or $n+bj$ is
undefined. This encodes **all** their local coprimality restrictions.
If $g=1$ also impose the two frequency exclusions in §3.
All coefficients except $v_n\overline{v_{n+bj}}$ and (4) are independent
of $n$. Fix an arbitrarily small $\varepsilon>0$ and restrict to
$1\le|h|\le H_G X^\varepsilon$ by rapid decay, with arbitrary power
savings. In a nonempty block $H_G\ge X^{-\varepsilon}$.

For fixed $q,g,j$, the inside sum in $n$ has the form
\[
 H_G^{-1}\sum_{n\asymp N}v_n\overline{v_{n+bj}}
                    \sum_{\xi}c_\xi z_\xi(n),\qquad
 \xi=(s_1,s_2,h),
\]
where $z_\xi$ is (4), $|c_\xi|\ll1$, and the number of tuples is
$\ll S^2 H_G X^\varepsilon$. Apply Cauchy in $n$, enlarging to the
whole dyadic interval **after removing** the $v$ coefficients. Put
$P=s_1s_2$, $P'=s'_1s'_2$, $D=hP'-h'P$. For $D=0$ there are at most
$S^2 H_G X^{O(\varepsilon)+o(1)}$ pairs of tuples: group by the common
signed product $hP'=h'P$ and use the divisor bound. Each such correlation
costs at most $O(N)$. For $D\ne0$ we claim
\[
 \left|\sum_{n\asymp N}z_\xi(n)\overline{z_{\xi'}(n)}\right|
 \ll X^{o(1)} \sqrt{QG}\,S^2
             \sqrt{(b,D)(P,h)(P',h')}.                                     \tag{5}
\]

Indeed complete the interval modulo $b[P,P']$, which exceeds $N$ by
the preceding product bounds. Each complete Fourier mode factors over
the primes. For $p\mid b$, the inverse phase has zero coefficient exactly
when $p\mid D$, by coherence and invertibility of the private factors;
hence the classical Weil bound gives $2\sqrt p$ or the trivial $p$ in
the exceptional case. At each prime in just one of $P,P'$ the phase is
a single shifted inverse plus a linear character, so the same estimate
applies, with exception $p\mid h$ or $p\mid h'$. At primes in both take
the trivial $p$. Its cost is already covered by $\sqrt{PP'}$, since
these primes occur twice in the product. Interval completion has log cost.
This proves (5) without any assumption of cancellation for a two-pole
rational function or over changing residue representatives.

## 5. Averaging the bad gcds

For fixed nonzero $D$, the total $\sum_{q,g}\sqrt{(qg,D)}$ is
$\ll QG X^{o(1)}$ over the indicated dyadic blocks: each $b=qg$ has
subpower multiplicity, and one sums $\sqrt d$ over divisors $d\mid D$
with $d\mid b$. This averaging is valid because $D$ depends only on
$s_1,s_2,s'_1,s'_2,h,h'$; enlarge their ranges to the common dyadic
bounds after taking absolute values of the completed sums. Likewise
$\sum_{1\le|h|\le H_G X^\varepsilon}\sqrt{(P,h)}
\ll H_G X^{\varepsilon+o(1)}$. These two estimates are separate:
do the $q,g$ average first.

There are $O(N)$ triples $q,g,j$ at each dyadic $G$. Summing the
second Cauchy estimate over those triples by Cauchy again, using (5),
gives the following bound for the nonzero contribution to (3):
\[
 X^{O(\varepsilon)+o(1)} N^2S^2
 \left((S^2H_G)^{-1/2}
       +\left(\frac{\sqrt{QG}S^2}{N}\right)^{1/2}\right).                     \tag{6}
\]
Explicitly, before the last square root, the sum of the expanded inner
squares over $q,g,j$ is at most
$X^{O(\varepsilon)+o(1)}N\left(NS^2H_G+S^4H_G^2\sqrt{QG}S^2\right)$.
The prefactor from the two Cauchy operations is $O(L^{2C}N/H_G)$
outside that square root. Dividing (6) by $MN^2/Q=N^2 R^2/H$ gives
\[
 X^{O(\varepsilon)+o(1)}
 \left(\sqrt{Q/M}\,G^{-1/2}
     +\left(\frac{H^2\sqrt Q R^2}{N}\right)^{1/2}G^{-11/4}\right).
\]
This is power-saving by (1). Choosing $B$ large for §3 finishes (3)
and hence (2).

## 6. A nonvanishing instance in both the shifts and the arithmetic shell

Use the precise archived trial in [trial37.md](trial37.md) and the
rough weight in [rough-core.md](rough-core.md). In this section a prime
interval $(a,b]$ refers to $\log_X p$. Take the selected squarefree
modulus to have the fixed wheel $W$ and six other distinct primes:
\[
 3\times(.09642,.09643],\qquad 2\times(.10382,.10383],\qquad
 1\times(.04151,.04152].
\]
The non-wheel product exponent lies in $(.53841,.53847]$. Use the last
prime for $r$, and the wheel and first five for $q$. The shared exponent
is $.49690$ to $.49695$, plus $o(1)$. Every selected colour assignment
in trial37.md (6) with **at least two distinct colours among the first
three primes** has a positive collected coefficient here. In fact
the three first primes fit on the original root (total $.28926$ to
$.28929$); the other three fit the companion (total $.24915$ to
$.24918$). The sum of the floored cell indices lies respectively in
16340–16343 and 14074–14077. No coordinate in the first group has more
than two primes; even the entire second group is below the single-axis
cap $14689h$. The radial coefficients are positive throughout these
ranges; use the erased cell $j=0$ in the companion. No selected prime
can occur on both sides, since $.53841+.04151>.5399$. The six selections
have the same positive product sign; all unselected constant terms are
positive. Assignments with all six primes monochromatic do not fit, since their combined
size exceeds twice the single-axis cap. The estimate covers these zero
coefficients as well.

For the actual integer $t$, take one prime from each interval
\[
 (.2449,.2451],\quad(.25445,.25455],\quad(.241,.2412],\quad(.2591,.2597].
\]
These are disjoint, so each product has a unique such representation.
Take the first two as $n$ and the last two as $m$ and restrict
$X<t=mn\le2X$. Here $\alpha\in(.49935,.49965]+o(1)$. The intersection
has positive logarithmic volume on the sum-one hyperplane, e.g.
$(.245,.2545,.2411,.2594)$. Every singleton exponent is above $.235$
and below $.4635$; every pair is above $.464$. In rough-core.md (4)
the only surviving term is the order-four logarithm, giving exactly
$W_4=-6$, **not zero**. The logarithm in $\mathcal F=-6\log t$ splits
as $\log n+\log m$. The $n$-sequence satisfies SW: for log-power moduli
fix the first prime and apply classical Siegel–Walfisz to the second,
with the dyadic and interval cutoffs, using partial summation for the
log. Excluding primes dividing an auxiliary integer costs at most its
number of prime divisors times $O(N X^{-.2449}L)$; for larger than
log-power moduli use the direct count $O(L(N/q+1+N/\varphi(q)))$
with sufficiently large log-power threshold. This is the required
divisor-loss version. The numerical inequalities (1) hold with fixed
slack.

For each global choice of CRT colours the modulus sum of the absolute
errors therefore has arbitrary log saving. As in trial37.md §5,
averaging over choices restores the sum over the six active prime colours
at cost $36^6$; the signed coefficients are log-power bounded in this
box, uniformly. Thus the **progression discrepancy** of this piece may
be removed. In the uncentred formulation (2) of rough-core.md one must
**keep its coprime mean**, not drop the whole physical piece. This proof
does not cover unbalanced product types, other modulus splits without
(1), or the complete signed sum required for 168.

Replay: python -B balanced_check.py. The script tests the rational
bounds, active cells and local Fourier decomposition, not the analytic
theorem. 

## 7. 独审清单（作者自查；未独审，不作已证结论）

本节仅标出最可能改变结论的接口。请审阅者独立核验，尤其区分
$r$ 是私人模数、$q$ 是共享模数；在 trial37.md 的旧记号中，轮模乘上
所有被选的素数才等于此处的 $qr$。$W$ 固定，已含于 $q$。

1. **真实四素系数与 SW。** 对 §6 四个互不相交的素数段，令
   $v_n=1_{n=p_1p_2}$，$u_m=1_{m=p_3p_4}$。在 $t=mn$ 的真实整数上，
   $\theta_B$ 只可能取 1，所有二素乘积均在 $U$ 支持之外，所以
   $\log_* U$ 的四次项给 $-4!/4=-6$，其它项为零。
   因此 $W_4=-6$ 为常数，$\ell(t)=\log n+\log m$ 分成两项，
   不是把依赖 $m$ 的筛权塞给 $v_n$。给 $v$ 加子区间和 $\log n$ 后，
   对任意固定 $A$ 先用直接计数处理模数 $d>L^{A+4}$，
   利用 $1/\varphi(d)\ll\log(2d)/d$；对小模数固定 $p_1$ 之后，
   $p_2$ 的交段仍是一个区间，所有非空端点均在固定正幂以上，
   逐端点使用经典 Siegel–Walfisz，按 $1/p_1$ 求和只付 log。
   若排除与辅助整数 $a$ 的公因子，对每个 $p\mid a$ 至多损失
   $O((N/p+1)L)$，且此处 $p\ge X^{.2449}$，可多付 $\tau(a)$。
   这正是原始 BV 输入 [Definition 2.5(ii), Theorem 2.9](https://arxiv.org/pdf/1402.0811#page=9)
   所需的形式。另查边条总损失先以 $O(L^C)$ 的 $u,v$ 代回乘积
   计数，再用短除子法，不需要短区间 SW。
2. **共享模数的中心化。** 固定 $q$，由同一套逐素赋色得到的各 $a_{qr}$
   在 $q$ 上一致。精确差核（以下省略下标 $a_q$ 的剩余类）为
   \[
   \begin{aligned}
    (1_{qr}-P_{qr})-B_{q,r}-\tfrac1r(1_q-P_q)
     ={}&-\tfrac1r 1_q1_{(n,r)>1}
       +\tfrac1r P_q1_{(mn,r)>1}\\
       &+P_q1_{(mn,r)=1}(1/r-1/\varphi(r)),\\
    P_l={}&1_{(mn,l)=1}/\varphi(l).
   \end{aligned}
   \]
   验算三个误差的符号、$Z=L^B$ 预处理和 $q$ 侧 BV。
   $1/r$ 是对整周期 $m$ 求均值，不是 $1/\varphi(r)$。
   真实混合系数的颜色平均在整套解析估计**外**做，不对变化的
   $a_{qr}$ 任意取最大值。任意相位系数只依赖于模数，不依赖 $m,n$。
3. **重复素因子和对角。** $qr$ 无平方，单个素数被两个原始标签重复
   选择时 CRT 仍是一次同余。§6 非零例中指数还排除了这种重复。
   但第一次 Cauchy 后 $r_1,r_2$ 可能共享素因子，不能当作互素。
   $(r_1,r_2)=g>1$ 时先估两条单命中项和常数项（按 $k$ 固定，
   只计 $mn$ 或 $mn'$；不能给每个 $n$ 多付一次取整）。联合项
   强迫 $g\mid k$；因无平方，$qg,r_1/g,r_2/g$ 两两互素。
   $k=0$ 独立计算，应付 $\sum_{r_1,r_2}(r_1,r_2)/R^2\ll L$。
   第二次 Cauchy 后 $P,P'$ 的公共素数按 $p$ 平凡估计，
   计入 $\sqrt{PP'}$，不要求双极点 Weil。若 $p\mid h$，单独出现的
   素数也必须多付一次 $\sqrt p$；(5) 特别保留了这些 gcd。
4. **Poisson 零频。** $g=1$ 时，逐个 $s_i$ 的中心化使局部变换为
   实际命中的相位乘 $1-1_{s_i\mid h}$，包括 $s_i$ 为合数。
   所以全局零频严格为零。$g>1$ 时只保留联合项，它的零频
   不为零，但模数是 $qg s_1s_2$，$k$ 步长为 $g$，
   两者给相对 $1/G$，可从 $G\gg Z$ 起求和。
5. **非零频、对角和均方。** (4) 的三个逆元必须分别是
   $s_1s_2n,bs_2n,bs_1(n+bj)$ 的逆。先固定 $q,g,j$ 再对 $n$
   做 Cauchy，去掉 $v_n\overline{v_{n+bj}}$ 后才能完成和。
   $D=0$ 由 $hP'=h'P$ 的相同整数乘积计数，不假设 $h$ 与 $P$ 互素。
   $D\ne0$ 必须先固定频率和四个私模因子再对 $q,g$ 平均坏 gcd；
   只在取绝对值后扩大范围。检查 $b[P,P']\ge bP\gg (QR)^2/N\gg N$，
   以免遗漏长区间次数。检查 (6) 除以目标后两项指数分别对应
   $Q/M$ 与 $H^2\sqrt Q R^2/N$ 开平方。
6. **结论范围。** 真实盒最坏幂裕度 .0024，固定轮模及 dyadic 裕度
   只消耗 $o(1)$；非零权例要求前三素至少两色。真实未中心化
   加权和中仍须保留互素主项。不能据此删除完整四素层，更不能
   据此宣布 168。

**独立纸审记录**：随后由非作者筛席完成 §§1–6 的独立纸面审阅，核
Polymath8a 原 PDF pp.9/11，三项剩余、两类零频、重复素因子、
第二轮 Cauchy 后的幂和、$W_4=-6$，并复跑脚本；该席未发现
此盒消项的阻断点。仅为项目内独立初审，不含 rough-core.md 全链、
一般形式化核验、原创性认定或 168 总结论。
