# Direct arithmetic spectrum with absolutely summable negative time

12 December 2026. Batch 16, author nt_scout. Paper calculation. Uses the elementary pair upper sieve and the real window estimates of the [moving-window review §§1–3](audit-c3-moving.md). No GRH, zero statistics, arithmetic contour displacement, or conjectured error estimate at any fixed even number is used. This changes the observable of [the rate test](c3-rate.md). All statements below concern the direct spectrum alone.

## 1. What the change buys and costs

Take $N$ large and even, $L=\log N$, $B=\log L$. Keep the exact center $1/2$, the moving weight $W=W_B$ of [the original section](c3-moving.md), its convolution $F=W*W$, and both dilations in [the arithmetic expression](../ratios/adaptive-budget.md#2-a-one-sided-fourier-norm-using-all-multiples-explicitly). Put
\[
 \beta=1.01,\qquad z=\beta+iu,\qquad
 g_{\rm dir}(\tau)=e^{\beta\tau}(\mathscr D(\tau)-\mathscr P(\tau)),\qquad
 f_{\rm dir}(u)=\frac1{2\pi}\int_{\mathbb R}g_{\rm dir}(\tau)e^{iu\tau}d\tau .
\]
Here $g_{\rm dir}(0)$ equals the original arithmetic discrepancy at zero exactly. The multiplier is fixed before looking at any prime-pair data. Negative time is included on the entire half-line.

**Results.** Uniformly for all such $N$,
\[
 \|g_{\rm dir}\|_1+\|f_{\rm dir}\|_\infty\ll1,\qquad
 |f_{\rm dir}(u)|\ll B\exp(-c e^{|u|/2-B}),\quad c>0.                 \tag{1}
\]
For every fixed $0\le\theta<2$ define
\[
 h(u)=\log^+\left((1+u^2)|f_{\rm dir}(u)|/B^\theta\right),\qquad
 E=\{h>0\},\qquad b_N=\int_{\mathbb R}h(u)\,du ,
\]
using zero at a zero of the transform. Then
\[
 \begin{aligned}
 \text{every }N:\qquad &b_N\le(8-4\theta)B\log B+O_\theta(B),\qquad
 |E|\le4B+O(\log\log B),\\
 \text{on misses}:\qquad &b_N=(8-4\theta)B\log B+O_\theta(B),\qquad
 |E|=4B+O_\theta(B/\log B).                                      \tag{2}
 \end{aligned}
\]
In particular negative times need not cost an exponential in this test. The upper bound from absolute estimates saturates in leading order on any missed even number. A fixed proportional budget saving would suffice, but would also force many central representations at **every fixed multiple** of the number, as quantified in §6.

## 2. The direct sum and the local sieve

Write $a_k=(\varphi(N)/N)\mathfrak S(kN)$, $d_k=k/\varphi(k)$, with the even Goldbach singular series of the original test. The Euler factors give $a_1\asymp1$, $a_k\ll d_k$, and more precisely $a_k\asymp [kN/\varphi(kN)]/[N/\varphi(N)]$ with absolute constants. For $X=kN$ define measures on $(0,1)$ by
\[
 \mu_k=\frac{\varphi(N)}{kN^2}
   \sum_{\substack{m+n=kN\\(mn,N)=1}}\Lambda(m)\Lambda(n)\,\delta_{m/(kN)},
 \qquad \nu_k=\mu_k-a_k\,dr,\qquad \lambda_k=\mu_k+a_k\,dr .
\]
Thus $|\nu_k|\le\lambda_k$. For every interval $J\subset(0,1)$,
\[
            \lambda_k(J)\ll a_k(|J|+B^{-1}).                         \tag{3}
\]
Indeed, use [the upper sieve calculation, §2](../audit-dilation.md#2-upper-sieve-and-model-lines-3152) on $m\in XJ$ rather than on the whole interval. For completeness the forbidden residue count is $\omega(p)=1$ for $p\mid X$, otherwise $2$. For a squarefree $d$ the count is $X|J|\omega(d)/d+O(\omega(d))$ by CRT. At $Z=X^{1/12}$ the finite Selberg square with $g(p)=\omega(p)/p$, $h(p)=g(p)/(1-g(p))$ has main quadratic form $1/G$ where $G=\sum_{d\le Z}^{\rm sf}h(d)$, and coefficients bounded by $d$. This follows by prescribing $\sum_{l\mid d,\ d\le Z}^{\rm sf}\lambda_d^{\rm sv} g(d)=\mu(l)h(l)/G$ for squarefree $l\le Z$ and inverting, with $\mu(l)$ the Möbius function. The total rounding cost is $O(Z^6)$ by the coefficient bound and $\omega(d)\le d$. Restrict to products of primes up to $Y=Z^{1/C}$ with $C$ an absolute large constant. Under the product weights $h$ the expected log of the product is $\sum_{p\le Y}g(p)\log p\ll\log Y$. At least half the weight thus lies below $Z$, giving
\[
 G\gg\prod_{p\le Y}(1-g(p))^{-1}
 \gg\frac{\varphi(X)}X\log^2 X.
\]
The primes $\le Z$ in either coordinate cost at most $2Z$ pairs. Multiply by $\log^2 X$ and add $O(\sqrt X\log^3 X)$ for proper prime powers. After normalization the main term is $O(a_k |J|)$, the remaining error $O(X^{-1/2}\log^3 X)=o(B^{-1})$ uniformly for $X\ge N$. The unit restriction only decreases this upper bound. This proves (3).

For $v>0$ put
\[
 P_v(r)=W(vr)W(v(1-r)),\quad
 A_k(v)=v\int_0^1P_v(r)\,d\nu_k(r),\quad
 C_k(u)=\int_0^\infty v^{\beta+iu}\int_0^1P_v(r)\,d\nu_k(r)\,dv .
\]
Since $v\int P_v(r)dr=F(v)$, substitution gives the exact identities
\[
 \mathscr D(\tau)-\mathscr P(\tau)
 =\sum_{k\ge1}\big(A_k(ke^\tau)-A_k(2ke^\tau)\big),\qquad
 \boxed{ f_{\rm dir}(u)=\frac{1-2^{-z}}{2\pi}\sum_{k\ge1} k^{-z} C_k(u) .} \tag{4}
\]
The outer factor $v$ accounts for the $e^\tau$ in $\mathscr D$ and the normalization by $k$ in $\mu_k$. In particular the second dilation gives exactly $2^{-z}$. Absolute exchanges are verified next.

## 3. Size, variation and bandwidth

The reviewed elementary estimates give $W(x)\ll B/(1+B^2(x-1/2)^2)$ for $x>0$, $W(x)\ll B^{-1}x^{-2.04}$ for $x\ge1$ and $W(x)\ll B^{-1}x^{1.04}$ for $x\le1/4$. We claim
\[
 \int P_v\,d\lambda_k\ll a_k
 \begin{cases}
 B^{-2}v^{2.08},&v<1/4,\\
 B/(1+B^2(v-1)^2),&1/4\le v\le2,\\
 B^{-1}v^{-2.04},&v>2.
 \end{cases}                                                     \tag{5}
\]
For $v\ge1/4$, split $r$ according to consecutive unit intervals of $B(vr-1/2)$. Each has length at most $4/B$, so (3) gives $\int W(vr)d\lambda_k\ll a_k$ by summing inverse squares. The same holds for $1-r$. At least one of $|vr-1/2|,|v(1-r)-1/2|$ is at least $|v-1|/2$. Use the supremum bound on that factor and the just-proved integral bound on the other in the middle range. For $v>2$ one argument is at least $v/2$, so the corresponding tail bound applies. For $v<1/4$ both are small. This proves (5).

Consequently, for the entire real frequency axis,
\[
 |C_k(u)|\ll a_k,\qquad
 |C'_k(u)|\ll a_k\,(\log B)/B .                                   \tag{6}
\]
For the derivative insert $|\log v|$ in the integral against $v^\beta$ times (5). In the middle range $|\log v|\ll |v-1|$. The large tail requires $\beta<1.04$, with cost $O(a_k/[B(1.04-\beta)^2])$. The first estimate holds also with absolute values under both integrals. The series $\sum k^{-\beta}a_k$ converges uniformly in $N$ since $a_k\ll d_k$ and
\[
 \sum_{k\ge1}d_k k^{-\beta}
 =\zeta(\beta)\prod_p(1+p^{-\beta}/(p-1))\ll 1+(\beta-1)^{-1}.
\]
This proves (4) and the first bound of (1), including the total absolute negative-time cost. The trade is explicit. For $\beta\downarrow1$ the elementary majorant for the sum grows as $(\beta-1)^{-1}$. At the other endpoint the available positive-time spatial decay limits this argument to $\beta<1.04$. Both losses are bounded at the chosen fixed value.

For the tail use ordinary Fourier convolution in $\log v$ with *different* weights on the smaller and larger coordinates. The moment formula from [the window review §3](audit-c3-moving.md#3-uniform-mellin-and-gamma-envelopes) gives
\[
 |W^*(\sigma+ix)|\ll\exp(-c_0 e^{|x|-B})\qquad(0\le\sigma\le2.01)
\]
for some $c_0>0$. Indeed the Bessel argument has real part at least $\cos(1.51)e^{|x|-B}>0$, and the defining moment is convergent throughout this range by the two tails of $W$. For $0<r\le1/2$ write
\[
 \int_0^\infty v^{z}P_v(r)dv
 =\frac1{2\pi}\int_{\mathbb R}
 W^*(ix)W^*(2.01+i(u-x))r^{-ix}(1-r)^{-2.01-i(u-x)}\,dx .
\]
The spatial powers cost at most $2^{2.01}$, and reversing the coordinates handles $r>1/2$. One height has size at least $|u|/2$, so reserving half its exponential decay and integrating the other factor gives $O(B\exp(-c e^{|u|/2-B}))$. Equations (3) and (4) now yield (1). No vertical displacement of an arithmetic Dirichlet series entered this computation. The expressions in time are continuous, by locally uniform convergence using (5) at large $k$. Fourier inversion gives $g_{\rm dir}(\tau)=\int f_{\rm dir}(u)e^{-iu\tau}du$ everywhere.

For comparison with the original positive half-line, on a miss the target arithmetic term at $0\le\tau\le\log2$ costs $O(B^2N^{-1/2}L^3)$ by proper powers. Above that range, and for all other multiples or their extra dilations at $\tau\ge0$, the spatial bound with one large coordinate gives an aggregate $O(e^{-(1.04-\beta)\tau})$ after damping. At $v=2$ use either large-coordinate bound. Thus
\[
 g_{\rm dir}(\tau)=-a_1 e^{\beta\tau}F(e^\tau)+O(e^{-0.03\tau})
   +O(B^2N^{-1/2}L^3)1_{[0,\log2]}(\tau)\qquad(\tau\ge0).
\]
The constants $|g_{\rm dir}(0)|/(a_1B)\to2/(3\pi)$ and $\int_0^\infty |g_{\rm dir}|^2/(a_1^2B)\to1/(5\pi)$ persist. In the latter limit put $s=B(e^\tau-1)$ as in the review, bounding the rescaled squared integrand by $C(1+s)^{2\beta-1}/(1+s^2)^2$, which is integrable.

## 4. Local freezing and a nonvanishing constant term

Let
\[
 T_B(u)=\int_0^\infty v^{\beta+iu-1}F(v)\,dv .
\]
Uniformly for $|u|\le2B$,
\[
             T_B(u)=(1-|u|/(2B))^2+O(B^{-1/8}).                    \tag{7}
\]
Here is the rate with $\beta$ fixed as above. Use the purely real-window calculation in [the rate proof §1](c3-rate.md#1-rate-for-the-rescaled-profile). For $w_B(s)=B^{-1}W(1/2+s/B)$ with zero extension and $w(s)=\pi^{-1}(\sin s/s)^2$ it gives
$\|w_B*w_B-w*w\|_\infty\ll B^{-3/8}$ and both convolutions are bounded by $C/(1+s^2)$. These follow by approximating the original Fourier weight by $1_{[-B/2,B/2]}$ in $L^1$ to error $O(1)$, using the sinc approximation on $|s|\le B^{1/4}$ and the inverse-square bound outside. In $T_B$ put $s=B(v-1)$. The amplitude is $(1+s/B)^{\beta-1}(w_B*w_B)(s)$. On $|s|\le B^{1/4}$ the factor preceding the convolution is $1+O(B^{-3/4})$ and the phase differs from $us/B$ by $O(B^{-1/2})$. The uniform convolution error costs $O(B^{-1/8})$ after integration on this range. The omitted tails cost $O(B^{-1/4})$ by integrating $(1+s/B)^{0.01}/(1+s^2)$ on $s\ge-B$ and the analogous unweighted bound on the limit. Finally $\widehat{w*w}(\xi)=(1-|\xi|/2)_+^2$. This proves (7).

On misses, $\mu_1$ has mass $O(N^{-1/2}L^3)$. Uniformly in $r$ the absolute radial integral of $v^\beta P_v(r)$ is $O(B)$ by the convolution estimate of §3 at frequency zero. Hence
\[
 C_1(u)=-a_1T_B(u)+O(BN^{-1/2}L^3).                               \tag{8}
\]
This step uses no bound on other multiples beyond the sieve.

On an interval $I$ of length at most one with center $u_0$, freeze the slowly varying coefficients only, and extend the resulting expression into the lower half-plane:
\[
 F_{u_0}(\zeta)=\frac{1-2^{-\beta-i\zeta}}{2\pi}
              \sum_{k\ge1} k^{-\beta-i\zeta} C_k(u_0),
                 \qquad\Im\zeta\le0.
\]
By (6) there is an absolute constant $M>1$ such that
\[
 |F_{u_0}(\zeta)|\le M,\qquad
 \sup_{u\in I}|f_{\rm dir}(u)-F_{u_0}(u)|\ll (\log B)/B,\qquad
 |F_{u_0}(u_0-iY)-C_1(u_0)/(2\pi)|\ll 2^{-Y}\quad(Y>0).               \tag{9}
\]
Indeed the series converges absolutely and uniformly in the closed lower half-plane. All nonconstant frequencies after the two dilations have the form $\log j$ with $j\ge2$. The variable $\zeta$ acts only on this frozen Dirichlet series. No continuation of $C_k$ to arbitrary complex heights is asserted.

Assume a miss and $|u_0|\le 2B-B^{31/32}$. Write $\delta=\min(1,2-|u_0|/B)$. Then (7)–(8) give $|C_1(u_0)|\gg\delta^2$, since $\delta^2\ge B^{-1/16}$. Choose $Y=C(1+\log(1/\delta))$ with a sufficiently large absolute $C$ to get $|F_{u_0}(u_0-iY)|\gg\delta^2$. The half-plane subharmonic inequality gives
\[
 \int_\mathbb R\frac{Y}{\pi((u-u_0)^2+Y^2)}
        \log\frac{M}{|F_{u_0}(u)|}\,du
 \le \log\frac{M}{|F_{u_0}(u_0-iY)|}.
\]
For example apply Jensen after mapping the disk center to $u_0-iY$ and use Fatou on the nonnegative logarithmic loss. The boundary series is continuous at finite points. On $I$ the Poisson density is $\gg1/Y$. Consequently
\[
           \int_I\log^- |F_{u_0}(u)|\,du
             \ll (1+\log(1/\delta))^2 .                             \tag{10}
\]
Here $\log^- t=\max(0,-\log t)$. This bound allows zeros on the boundary.

## 5. Sharp leading order of the clipped cost

For $|u|\le2B$ write $J(u)=\log^+((1+u^2)/B^\theta)$. On each interval of §4,
\[
       \int_I h(u)\,du\ \ge\ \int_I J(u)\,du
                     -O\big((1+\log(1/\delta))^2\big).              \tag{11}
\]
Where $|F_{u_0}|\ge B^{-1/2}$, (9) gives $|f_{\rm dir}|\ge |F_{u_0}|/2$ for all large $B$, so the loss is bounded by $\log2+\log^- |F_{u_0}|$. On the complementary set the loss is at most $J\le2\log B+O(1)\le 5\log^-|F_{u_0}|$. Use (10).

Cover $[-2B+B^{31/32},2B-B^{31/32}]$ by consecutive unit intervals with at most two shorter end intervals. The sum of the errors in (11) is $O(B)$ since $\int_0^1(1+\log(1/x))^2dx<\infty$ and the endpoint terms are $O(\log^2 B)$. The omitted strips cost $O(B^{31/32}\log B)=o(B)$. Also
\[
          \int_{-2B}^{2B}J(u)du=(8-4\theta)B\log B+O(B).
\]
For the lower bound integrate $(2-\theta)\log B+2\log(|u|/B)$, which is a pointwise lower bound away from zero. For the upper bound use $J\le(2-\theta)\log B+O(1)$. This proves the budget lower bound on misses.

For all $N$ the second estimate of (1) implies $h=0$ for $|u|\ge 2B+2\log(C_0\log B)$ with sufficiently large $C_0$. Indeed the exponential there dominates the cubic initial polynomial cost, and the product with $1+u^2$ decreases farther out. Throughout the remaining interval $h\le(2-\theta)\log B+O(1)$ by the first estimate of (1). This proves both upper bounds of (2). Dividing the lower bound on misses by the same supremum gives the lower measure estimate. This proves (2), with no appeal to the Hardy propagation proof for the original section.

## 6. A noncircular choice of target and its strength

An example of a sufficient independent estimate would be the following. Fix $\theta=0$ and require, for all sufficiently large even $N$,
\[
  \left|\{u\in[B/2,B]: |f_{\rm dir}(u)|\le B^{-1/4}\}\right|\ge B/100.
                                                                        \tag{12}
\]
All parameters and the measured band are prescribed in advance. This would force a fixed leading-order deficit in (2), since on the set in (12) the integrand loses at least $(\log B)/4-O(1)$ against its global upper bound. The absolute sieve does not imply (12). An alternate formula for the arithmetic part, suitable for testing such an estimate without first finding a target representation, uses only absolutely convergent Dirichlet series. Put $\sigma=(1+\beta)/2=1.005$, $s=\sigma+ix$, $t=\sigma+i(u-x)$, $Y_\chi(s)=\sum_n\Lambda(n)\chi(n)n^{-s}$ for all characters modulo $N$ including the principal. Then
\[
 \begin{aligned}
 f_{\rm dir}(u)=\frac{1-2^{-z}}{2\pi}
  \left\{\frac{N^{z}}{2\pi N}\int_{\mathbb R} W^*(s)W^*(t)
      \sum_{\chi\bmod N}\chi(-1)Y_\chi(s)Y_{\bar\chi}(t)\,dx
     - T_B(u)\sum_{k\ge1}a_k k^{-z}\right\}.                       \tag{13}
 \end{aligned}
\]
Indeed ordinary Fourier convolution on the two fixed lines produces the factors $(m/N)^{-s}(n/N)^{-t}$, while orthogonality produces $\varphi(N)1_{m+n\equiv0\bmod N,\ (mn,N)=1}$. In the arithmetic expression the outside coefficient is $\varphi(N)/N^2$, and $s+t=1+z$. This proves (13) including the normalization. The factor $N^z$ must be kept. Absolute values taken before character summation lose order $N^\beta$ up to polynomial factors in $B$. The uniform bound (1) uses orthogonality first and the short-interval upper sieve. Thus there is no claim that arbitrary cancellation on the right of (13) is cheap. Its principal character has not been removed separately.

In fact for fixed $\epsilon>0$, $0\le\theta<2$, and integer $K\ge1$, the condition
\[
              b_N\le(8-4\theta-\epsilon)B\log B                    \tag{14}
\]
implies that there are constants $c,C>0$ depending only on $\epsilon,\theta,K$ such that, for all sufficiently large $N$ satisfying (14) and **each** $1\le k\le K$, $X=kN$ has
\[
 \#\{(p,p'):\ p,p'\ {\rm prime},\ p+p'=X,\ |p-X/2|\le CX/B\}
            \ \ge\ c\,\frac{X^2}{B\varphi(X)\log^2 X}.              \tag{15}
\]
This tests the strength of a prospective budget upper bound as well as its applicability.

**Proof.** If (14) holds, comparison with $J$ on $[-2B,2B]$ shows that the integral of the positive part of $J-h$ there is at least $(\epsilon/2)B\log B$ for all large $B$. Its pointwise maximum is at most $3\log B$. After deleting strips of width $\eta B$ at both ends for fixed sufficiently small $\eta>0$, a subset of measure $\gg_\epsilon B$ remains where $J-h\ge c_\epsilon\log B$, with $c_\epsilon>0$. Indeed the strips cost at most $6\eta B\log B$ and the points with smaller difference cost at most $4c_\epsilon B\log B$. At those points $|f_{\rm dir}|\le B^{-c_\epsilon}$ by definition of the two clipped logs. Choose a unit interval centered at $u_0$ with $|u_0|\le(2-\eta/2)B$ on which such a subset has measure bounded below by a positive constant.

Along any sequence of these choices with $N\to\infty$, one has $C_k(u_0)\to0$ for every fixed $k$. Otherwise pass to a subsequence with all $k^{-\beta-iu_0}C_k(u_0)$ converging coordinatewise and at least one nonzero limit. The series
\[
       D_N(w)=\sum_{k\ge1} k^{-\beta-iu_0}C_k(u_0) k^{-iw}
\]
converge uniformly on $\Im w\le0$ along this subsequence to the corresponding bounded continuous series $D_\infty$, analytic inside, by the summable majorant in (6). The least index with nonzero limiting coefficient gives $D_\infty(-iY)\ne0$ for some sufficiently large fixed $Y$ by factoring out that index to the power $-Y$. But by (9) and $|1-2^{-\beta-iu}|\ge1-2^{-\beta}$ on the real axis, $|D_N(w)|=o(1)$ on subsets of $[-1/2,1/2]$ of measure bounded below. Uniform convergence implies that $D_\infty$ vanishes on a set of positive measure there, contradicting the same Poisson inequality as in (10) at $-iY$. This proves the assertion, uniformly for $k\le K$ by finiteness.

By (7), $|T_B(u_0)|\gg_\epsilon1$. Hence for each $k\le K$
\[
 \int_0^1\!\int_0^\infty v^\beta P_v(r)\,dv\,d\mu_k(r)
          \ge |C_k(u_0)+a_kT_B(u_0)|\gg_\epsilon a_k .
\]
The part with $|r-1/2|>C/B$ costs $O(a_k/C+a_k/B)$ for $C\ge1$. To see this, the two tails in $v$ follow from (5). For $1/4\le v\le2$, one of the two coordinates has distance from $1/2$ at least $v|r-1/2|>C/(4B)$. It can be taken as the coordinate of larger distance, also at distance at least $|v-1|/2$. Use the supremum on that factor and the integrated bound on the other to obtain $O(a_k B/(1+C^2+B^2(v-1)^2))$. Integration in $v$ gives the claim. Choose $C$ large. The remaining central mass of $\mu_k$ must be $\gg_\epsilon a_k/B$ since the radial integral is everywhere $O(B)$. Proper powers contribute $O(X^{-1/2}\log^3 X)$, so the definition of $\mu_k$ and the two logarithms bounded by $\log X$ imply (15).

As a limitation check, replace the arithmetic measures by zero at $k=1$ and by the exact model $a_k\,dr$ for every $k\ge2$. These are nonnegative test measures satisfying (3), and (7)–(11) still force the full leading cost. They are not asserted to arise from primes. This shows why upper-sieve control, absolute summability, and even exact model agreement at all higher multiples cannot alone yield a deficit. No estimate of (12) or (14) on the genuine arithmetic data has been proved.
