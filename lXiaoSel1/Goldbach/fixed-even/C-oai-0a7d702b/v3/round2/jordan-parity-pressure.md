RIGOROUS_PARTIAL_RESULT

# How small can the Jordan pair excess be in a parity model?

12 December 2026. Second assignment of batch 50, author synthesis_audit. All seven input SHA-256 values matched. The packet digest is ecb143bc18f0ee52ecf7b1da476dadd9dd18d180506bfa7097add19e411a7f8d. The examples are artificial nonnegative sequences with zeros at prime indices. They do not have reflected-prime support.

## 1. Three different responses to increasing the parameter

Use [the Jordan statistic](jordan-tail.md) with $N=2x,\ L=\log x,\ \Pi=x/(2L)$, singular series $S=S(N)$, $I=(x/2,x]$, and $0<\nu\le .1663$. Put
\[
 t(d)=\log_x d,\qquad X_r=x/r,\qquad u=t(X_r),\qquad
 f_s(v)=\frac{1-e^{-sv}}v,\qquad s\ge1 .
\]
For all $0<u\le\nu$ set $\mathcal P_r=(X_r/2,X_r]\cap\mathbb P$, $m_r=\#\mathcal P_r$, $F_r(a)=\sum_{p\in\mathcal P_r}a_{pr}$, and
\[
 A_s(r)=(1-e^{-su})\prod_{\ell\mid r}(1-\ell^{-s/L}).
\]
The prime factors in the product are distinct. Sum over integer rows with $m_r>0$ and use ordered pairs in
\[
 V_s=\sum_r A_s(r)m_r,\qquad T_s(a)=\sum_r A_s(r)F_r(a),\qquad
 Q_s(a)=\sum_r\frac{A_s(r)}{m_r}
         \sum_{\substack{p,q\in\mathcal P_r\\p\ne q}}a_{pr}a_{qr}.
\]
Use $M_s=s\int_0^\nu f_s(u)\,du$, so $V_s/\Pi\to M_s$ and $M_s\sim s\log s$ at large $s$. For each example the following limits exist through **all even integers** at fixed $s$:
\[
 C_s(a)=\lim_{N\to\infty}\frac{Q_s(a)-2T_s(a)+V_s}{\Pi},\qquad
 P_s(a)=\lim_{N\to\infty}\left(\frac{Q_s(a)}{\Pi}-M_s\right).
\]
An open upper endpoint in $u$ gives the same limits. In particular the $\zeta$ of [jordan-first-pairs](jordan-first-pairs.md) can serve as $\nu$ here.

* For the original Liouville perturbation, $C_s=M_s$ exactly and $P_s=M_s+o(1)$ as $s\to\infty$.
* For the cubic perturbation, $C_s=\mathfrak c M_s+O_\nu(s)$ with
\[
       \mathfrak c=\frac{7052168083357364051}{45000000000000000000}
                        =.156714846296830\ldots,\qquad P_s-C_s=o(1).
\]
* For a single further perturbation, fixed independently of $s$, both $C_s$ and $P_s$ tend to the **same finite positive constant** $C_\infty(\nu)$. The exact convergent expression is (13). Certified, nonoptimized enclosures are

| Upper exponent | Lower | Upper |
|---|---:|---:|
| $.1663$ | $291.888$ | $291.890$ |
| $.14970$ | $282.935$ | $282.936$ |
| $.14956$ | $282.855$ | $282.857$ |

Thus the third example has limiting relative excess $\lim_N Q_s(a)/V_s-1\sim C_\infty(\nu)/(s\log s)$. This answers a question of **order**, without minimizing the finite constant. The common properties specified below cannot force the absolute excess in units of $\Pi$ to diverge. In the smaller class retaining exact pointwise agreement on the rough part, a positive constant lower bound holds when $\nu>.14950$.

## 2. One deterministic sequence for each example

Take [the original parity model](../scout/rough-parity-model.md) and [the previous comparison](model-pair-signal.md). Fix $1/10<\beta<1$ once. Put
\[
 y=e^{L^{1/10}},\quad B=e^{L^\beta},\qquad
 b_n=\frac{\prod_{\ell<y}(1-1/\ell)^{-1}}{S}
          1_{(N-n,\prod_{\ell<y}\ell)=1},\qquad
 w_n^*=b_n(-1)^{\Omega(n)}1_{P^-(n)>B}.
\]
Use $a_H(n)=b_n+H(n)w_n^*$ on $I$. A function $H$ here acts on the list of $t(\ell)$ for distinct prime divisors of $n$. We use the same notation on real lists, with each position counted once. The original has $H=1$. For the cubic set $c=.14950$ and
\[
 H(n)=g\left(\sum_{\ell\mid n,\ t(\ell)\le c}t(\ell)\right),\qquad
 g(v)=1-10v+25v^2-16v^3.
\]
Here $|g|\le1$ on $[0,1]$ by the two stationary points $(25\pm\sqrt{145})/48$ and the endpoints.

For the third sequence put $\delta=1/64$ and, for integers $j\ge0$, define
\[
 b_j=\delta 4^{-j},\quad I_j=(b_j/4,b_j],\quad
 K_j=256\cdot4^j,\quad d_j=(9+4j)2^j,\qquad
 k_j(n)=\#\{\ell\mid n:t(\ell)\in I_j\}.
\]
Use the Chebyshev polynomial $\mathcal T_m$ of the first kind and define
\[
 h_j(k)=
 \frac{\mathcal T_{d_j}((K_j+1-2k)/(K_j-1))}
      {\mathcal T_{d_j}((K_j+1)/(K_j-1))},\qquad
 H(n)=\prod_{j\ge0}h_j(k_j(n)).                                          \tag{1}
\]
The dependence on $N$ enters through $t$ and the common model only. In particular no degree, bin or coefficient is chosen after seeing $s$ or a prime test. At every $n$ only finitely many counts are positive and $h_j(0)=1$. For $n\le x$ the count $k_j$ is at most $K_j$ since each counted exponent exceeds $1/K_j$. Prime powers cause no extra counts. For $1\le k\le K_j$,
\[
 |h_j(k)|\le \operatorname{sech}(2d_j/\sqrt{K_j})
                 \le 2e^{-(9+4j)/8}.                                    \tag{2}
\]
Indeed the numerator argument lies in $[-1,1]$, and the inverse hyperbolic cosine in the denominator is $2\operatorname{artanh}(1/\sqrt{K_j})\ge2/\sqrt{K_j}$. These estimates also apply to real lists of total length at most one, where length means the sum of the exponents. All three artificial sequences are between zero and $2b_n$, vanish at every prime index in $I$ for large $x$, and coincide on $P^-(n)>x^c$. They each equal $b_n$ when $P^-(n)\le B$.

## 3. Uniform survival of the divisor tests

For each sequence, every fixed $A>0$ and every $d\le x^{.547}$,
\[
 \sup_{I'\subseteq I}
   \left|\sum_{n\in I',\,d\mid n}(a_H(n)-b_n)\right|
                      \ll_{A,\beta}x/(dL^A),                             \tag{3}
\]
where $I'$ ranges over intervals. For the original this follows from [the unconditional divisor estimate (C)](../scout/audit-unconditional-rough-parity.md), which applies through $x^{1-\epsilon}$ for every fixed $\epsilon>0$. For the cubic the three extra marked primes give exponent at most $.547+3c=.99550$ as in [the earlier proof §2](model-pair-signal.md).

For (1) the **entire** degree cost is
\[
             \Theta=\sum_{j\ge0} b_j d_j
                 =\frac1{64}\sum_{j\ge0}(9+4j)2^{-j}=\frac{13}{32}.
                                                                            \tag{4}
\]
Fix $d$ before expanding. In the $j$th bin set $v=k_j(d)$ and count only new distinct primes in $n$ outside $d$, say $k$. On $d\mid n$, the factor is exactly $h_j(v+k)$. Its Newton expansion is
\[
           h_j(v+k)=\sum_{i=0}^{\min(d_j,K_j-v)}
                        \binom{k}{i}\Delta^i h_j(v),\qquad
           \Delta h_j(v)=h_j(v+1)-h_j(v).
\]
This is valid because $k\le K_j-v$, including $k=0$, and the polynomial degree is $d_j$. Every used coefficient has magnitude at most $2^i$ by the bound on feasible counts. Each binomial chooses an unordered subset of new primes. Multiplying the expansions gives one coefficient $c_e(d)$ per squarefree product of selected primes, with
\[
        (e,d)=1,\qquad e\le x^\Theta,\qquad |c_e(d)|\le2^{\omega(e)} .
\]
The constant term includes the factors $h_j(v)$ of bins already hit by $d$, and their product has magnitude at most one. For fixed $x$ the bins below $t(2)$ have no primes, hence no terms to add. Exact prime powers in $d$ or $n$ leave the argument unchanged. In particular there is no loss exponential in $\omega(d)$.

Apply the original estimate (C) to multiples of $de\le x^{.95325}$ with saving $A+3$. The loss is bounded by $\sum_{e\le x}2^{\omega(e)}/e\le(1+L)^2$. This proves (3) uniformly, without a degree error depending on the smallest occupied bin. It implies any fixed divisor-bounded absolute sum of these interval discrepancies through this level with arbitrary log saving.

All three examples consequently have the same successive signed compact limits from [the earlier comparison §6](model-pair-signal.md) at rough floors strictly above $c$. Indeed the all-integer smooth divisor tests have level at most $.547$ and hence negligible discrepancy by (3). The complementary rough discrepancy is identical pointwise. The small-prime deletion and square-divisor estimates there apply since $|a_H-b|\le b$. This assertion uses the same order of the lower and smoothing limits as in that comparison. It does not assert equality at a fixed lower cutoff. The subpower tests supported on a divisor prime at most this fixed $B$ vanish pointwise. These statements concern multiples of $d$ and the specified compact and small-prime tests. They confer no general progression estimate on the modified weights.

## 4. Reduction to integrals at fixed $s$

For each example, define $H(u,t_1,\ldots,t_k)$ by its real-list rule from §2 with a distinguished first label $u$. Define
\[
 \mathcal A_s^\pm(G)=\int_0^\nu f_s(u)\!
      \sum_{k\ge1}\frac{(\pm1)^k}{k!}
      \int_{\substack{t_i>0\\\sum t_i=1-u}}
             G(u,t_1,\ldots,t_k)\prod_{i=1}^k f_s(t_i)\,d\mathbf t\,du.    \tag{5}
\]
The inner measure is $dt_1\cdots dt_{k-1}$ with the last variable determined by the sum, including evaluation at $1-u$ for $k=1$. The series converges absolutely for bounded $G$ since $0<f_s(t)\le s$ and the simplex volume is $(1-u)^{k-1}/(k-1)!$. We claim
\[
 \lim_N T_s(a_H)/\Pi=M_s-\mathcal A_s^-(H),\qquad
 C_s(a_H)=\mathcal A_s^+(H^2),\qquad
 P_s(a_H)=C_s(a_H)-2\mathcal A_s^-(H).                                   \tag{6}
\]

Here are the details of the truncations for these particular artificial weights.

1. The arithmetic bound in [jordan-tail (2)](jordan-tail.md) gives $V_s((0,\eta])/\Pi\ll s^2\eta$ at every cutoff. On $0<u\le L^{-1/2}$ use $a_H\ll L^{1/10}$, so even the normalized squared row means times this mass cost $O_s(L^{-3/10})$. At $u>L^{-1/2}$ one has $m_r\gg e^{\sqrt L}/L$ uniformly. Consequently the diagonal in $F_r^2$ divided by $m_r$ and multiplied by $A_s$ costs $o_s(\Pi)$ on this latter part. This argument uses the artificial ceiling only. There is no corresponding diagonal assertion here for actual primes.

2. The rows with $P^-(r)<y$ have $V_s$ mass $\ll_s\Pi L^{-9/10}\log L+o_s(\Pi L^{-1})$. Apply [jordan-tail (9)](jordan-tail.md) at $Y=x/p\ge x^{1-\nu}$ and use $\sum_{p\le x^\nu}1/p\ll\log L$. This absorbs the factor $O(L^{1/5})$ from a squared mean. On $u>L^{-1/2}$ and $P^-(r)\ge y$ one has $F_r(b)/m_r=1+o(1)$ uniformly by [the model row calculation](audit-model-pair-signal.md). The prime scale has logarithm at least $\sqrt L$, and the inclusion-exclusion moduli are at most $y^{O_A(\log L)}$ there. The available maximal prime theorem therefore absorbs all fixed logarithmic losses. It follows that $F_r(a_H)/m_r\le2+o(1)$ on these rows. Thus for fixed $s$ the part $u\le a$ costs $O_s(a)+o_s(1)$ in the normalized moments as $N\to\infty$.

3. On $a<u\le\nu$ fix $0<\xi<\min(a/2,.1)$. Rows with $P^-(r)\le x^\xi$ have $V_s$ mass $\ll_{a,s}\xi\Pi+o_{a,s}(\Pi)$ by the proof of (9) there, replacing $y$ by $x^\xi$ in the divisor count and using $\sum_{x^a/2<p\le x^\nu}1/p=O_a(1)$. The rows below $y$ were handled separately. The remaining $r$ have at most $1/\xi$ prime factors with multiplicity. Repeated factors among them cost $o_{a,s,\xi}(\Pi)$ by summing the counts $O(x/(p\ell^2))$ over $p$ and $\ell>x^\xi$, since a multiple count up to $x/p$ is bounded by $x/(p\ell^2)$. In each row the $O_\xi(1)$ possible slopes dividing $r$ are negligible in the normalized mean by $m_r\gg_a x^a/L$.

4. Now $p$ and all prime factors of $r$ exceed $B$ eventually. The prime factorization of $r$ gives labels $t_1,\ldots,t_k$. Since $t(p)=u+O(1/L)$, for the surviving rows
\[
        F_r(a_H)/m_r=1-(-1)^k H(u,t_1,\ldots,t_k)+o(1).                \tag{7}
\]
For (1) this replacement is exact in the multiplier off the finitely many strips of width $O(1/L)$ around bin endpoints above $a/2$. For the cubic the threshold at $c$ requires the same deletion and the smooth part has bounded derivative. The strips have negligible mass by surrounding them with fixed neighborhoods and then shrinking those neighborhoods using [jordan-tail (5)](jordan-tail.md). The approximating lists have total length one, so all bounds used for (1) continue to hold.

5. Use $m_r/\Pi=(1+o_a(1))/(ru)$ uniformly. The harmonic measures of prime factors at exponents in $[\xi,1]$ converge to $dt/t$ by Mertens. The contribution from a squarefree $r$ with $k$ labels has factor $1/k!$ upon ordering. The constraint $u=1-\sum_i t_i$ changes the last coordinate to $du$ with absolute Jacobian one. In this integral the discontinuities lie on finitely many null hyperplanes. Hence squaring the centered mean in (7) gives exactly the truncated positive integral in (5), and its linear deviation gives the negative of the signed integral. At fixed $a$ send $\xi\downarrow0$, then $a\downarrow0$. The bounds above and absolute convergence of (5) justify both passages. Finally $Q_s-2T_s+V_s$ equals the sum of $A_s(F_r-m_r)^2/m_r$ less the weighted diagonal, so (6) follows. A row at a single exponent costs $O(x^\nu L^{1/5})=o(\Pi)$ even in the second moment.

## 5. Two exact convolution identities

Let $F$ denote the measure $f_s(t)dt$ on the positive half-line. For convolution of measures,
\[
         \sum_{k\ge0}\frac{(\pm1)^k F^{*k}}{k!}
     =\begin{cases}
       \delta_0+s\,dt & (+),\\
       \delta_0-s e^{-st}\,dt & (-).
      \end{cases}                                                       \tag{8}
\]
Indeed $f_s(t)=\int_0^s e^{-zt}\,dz$, so its Laplace transform at $w>0$ is $\log((w+s)/w)$. Exponentiation with the two signs gives $1+s/w$ and $1-s/(w+s)$. The series have absolutely convergent transforms and continuous densities away from zero by the simplex bound in §4. This also proves the pointwise density identities on $t>0$.

Fix $u$ and expand a symmetric function $G(u,\mathcal L)$ on the list $\mathcal L$ of cofactor labels by subsets,
\[
 G(u,\mathcal L)=\sum_{\mathcal D\subseteq\mathcal L} c_u(\mathcal D),
 \qquad c_u(\mathcal D)=\sum_{\mathcal E\subseteq\mathcal D}
               (-1)^{|\mathcal D|-|\mathcal E|}G(u,\mathcal E).
\]
For $H$ itself the coefficients vanish unless the sum of the selected labels is at most $\theta$, with $\theta=0$ for the original, $3c$ for the cubic, and $\Theta$ for (1). The last assertion follows by taking differences in each count, with an initial shift by one in the bin containing $u$ if there is such a bin. Then $|c_u(\mathcal D)|\le2^{|\mathcal D|}$ because $u+\theta<1$ at all these parameters. Selecting $j$ labels in (5) leaves their factorial $1/j!$ and the convolution exponential for the rest. Its argument $1-u-\sum_{\mathcal D}t_i$ is positive, at least $1-\nu-\theta$. Thus the atom at zero never enters. For the negative sign (8) yields
\[
 |\mathcal A^-_s(H)|
 \le M_s e^{-(1-\nu-\theta)s}
            \exp\left(2\int_0^1 f_s(t)\,dt\right)
 \ll (1+s)^4 e^{-(1-\nu-\theta)s}.                                       \tag{9}
\]
The majorant also verifies absolute summability of the subset expansions by using the positive density $s$ in place of the signed density. Here $\int_0^1 f_s\le1+\log s$ for $s\ge1$. This proves the asserted $o(1)$ comparison of both excesses. In the original example (8) directly gives $C_s=M_s$ and $\mathcal A^-_s(1)=-s\int_0^\nu f_s(u)e^{-s(1-u)}du$.

For $H^2$ in (1), the same argument works with $2d_j$ and $2\Theta=13/16<1-\nu$. For the cubic square it works on $0<u\le\min(.05,\nu)$, since $6c=.897<.95$. In both cases the residual positive convolution density is exactly $s$. After extracting $s f_s(u)\,du$ the remaining computation equals the expectation of $G=H^2$ with a Poisson random measure on the marked interval of intensity $f_s(t)dt$. For a direct verification, a Poisson count of mean $\lambda$ has expected binomial coefficients $\lambda^i/i!$. With independent labels of density $f_s/\lambda$ on the interval, expansion over their subsets therefore reproduces exactly the $j$-label integrals after (8). Equivalently disjoint bins have independent Poisson counts. This rule is applied to polynomials with the specified support budget. It does not assert that all prime divisors of a row are independent. For (1) one can first keep finitely many bins, taking the others to have factor one. The subset series is dominated by $\exp(2\int_0^1 f_s)$ and the positive integral on actual lists by (5) for $G=1$. Thus the degree growth on adding bins causes no limiting error at fixed $s$.

## 6. The cubic coefficient

On $u\le\min(.05,\nu)$ let $U$ be the sum of Poisson labels in $(0,c]$ from §5. Its raw moments through degree six satisfy
\[
 D_0(s)=1,\qquad
 D_i(s)=\sum_{h=1}^{i}\binom{i-1}{h-1}D_{i-h}(s)
                              \int_0^c t^h f_s(t)\,dt .
\]
This follows by choosing the block of equal occurrences containing the first position. The integral is $c^h/h+O_h(s^{-h})$. Thus the moments converge with error $O(1/s)$ to rational numbers $D_i$ obtained by using $c^h/h$. The shift $u$ in $g(U+u)$ changes its squared expectation by $O(u)$ uniformly since the first six moments are bounded. Hence this part of (5) is
\[
 s\int_0^{\min(.05,\nu)} f_s(u)
                \left(\sum_{i=0}^6 [z^i]g(z)^2\,D_i+O(u+1/s)\right)du.
\]
The remaining part is $O_\nu(s)$ by $|H|\le1$ on the actual simplex and (8). The coefficients of $g^2$ are $(1,-20,150,-532,945,-800,256)$. Dotting with $D$ gives precisely $\mathfrak c$ in §1. This recovers the rational number of [the earlier fixed-radius limit](audit-model-pair-signal.md) from the present measure.

## 7. The product of count polynomials

For (1) let
\[
 \lambda_j(s)=\int_{I_j} f_s(t)\,dt,\quad
 \lambda_j^\nu(s)=\int_{I_j\cap(0,\nu]} f_s(t)\,dt,\quad
 L_j(z)=\sum_{k\ge0}h_j(k)^2\,\frac{z^k}{k!}.
\]
Write $D_\nu=(\delta,\nu]$ when $\nu>\delta$ and the empty interval otherwise. The Poisson calculation in §5 gives
\[
 C_s=
 s\exp\left(-\int_0^\delta f_s(t)\,dt\right)
   \prod_{j\ge0} L_j(\lambda_j(s))
   \left(\int_{D_\nu} f_s(u)\,du+
     \sum_{j\ge0}\lambda_j^\nu(s)
                \frac{L'_j(\lambda_j(s))}{L_j(\lambda_j(s))}\right).       \tag{10}
\]
In fact a distinguished $u\in I_j$ increases that count by one. Its expected local square changes from $e^{-z}L_j(z)$ to $e^{-z}L'_j(z)$. For $u>\delta$ there is no change. At fixed $s$ the total Poisson intensity in $(0,\delta]$ is finite. For the justification of the infinite product and the subsequent $s$ limit we need bounds including the formal polynomial values past feasible counts.

Put $q=\log4$. For $0\le z\le q$, (2) bounds $h_j(k)^2$ for $1\le k\le K_j$ by $a_j=4e^{-9/4-j}$. For every integer $k\ge0$ we also have
\[
    |h_j(k)|\le\sum_{i\le d_j}\binom{k}{i}2^i\le3^k,                     \tag{11}
\]
since $d_j<K_j$ and the Newton coefficients at zero are controlled by feasible values. The terms with $k\ge K_j$ in either $L_j$ or $L'_j$ are bounded in sum by $18\cdot6^{-K_j}$, using $9q<12.6$, $K_j\ge256$, the factorial lower bound $(k/e)^k$, and the ratio of successive majorants. Consequently
\[
      0\le L_j(z)-1\le 3a_j+18\cdot6^{-K_j},\qquad
      0\le L'_j(z)\le4a_j+18\cdot6^{-K_j}.                              \tag{12}
\]
Both right sides are summable. This proves the passage from finite bin products to (10) as well as dominated convergence when $s\to\infty$. For each $j$, $\lambda_j(s)\to q$ and $\lambda_j^\nu(s)\to q_j^\nu=\int_{I_j\cap(0,\nu]}dt/t$.

Finally $\int_0^\delta f_s(t)\,dt=\log(s\delta)+\gamma+o(1)$. To see the constant, compare $\int_0^n(1-e^{-t})dt/t$ with $H_n=\int_0^n(1-(1-t/n)^n)dt/t$. The difference tends to zero by domination by 1 near zero and $e^{-t}/t$ above 1. Monotonicity between integer endpoints gives the real version. The same identity explains the growth of $M_s$. We obtain
\[
 \boxed{\displaystyle
 C_\infty(\nu)=\frac{e^{-\gamma}}{\delta}
       \prod_{j\ge0}L_j(q)
       \left(\log^+(\nu/\delta)
                +\sum_{j\ge0}q_j^\nu \frac{L'_j(q)}{L_j(q)}\right).}        \tag{13}
\]
This is finite and positive. For example $L'_j(q)\ge h_j(1)^2>0$, and some whole bins occur at every $\nu>0$. Formula (9) proves that $P_s$ has this same limit. The weight (1) was never changed as the parameter increased.

## 8. Reproducible numerical brackets

For the three listed exponents $\nu>\delta$ every $q_j^\nu=q$. In (13) use bins $0\le j<16$. The omitted sum of $a_j$ is less than $8\cdot10^{-8}$ by the geometric series. Equation (12) allows an upper product multiplier $1+10^{-6}$ and an additive upper error $10^{-6}$ in the logarithmic derivative sum. Lower bounds use positivity. For each included bin sum $k=0,\ldots,30$ in both $L_j$ and its derivative. The tail from $31$ through $K_j-1$ costs at most $2(1.4)^{31}/31!$ and the remaining tail is bounded as in (12). An allowance of $10^{-24}$ suffices. The bracket for $e^{-\gamma}$ follows by the harmonic-number and exponential series bounds of [audit-scale-tail §4](audit-scale-tail.md).

For exact arithmetic use $\mathcal T_m(1-2v)$ expanded at $v=0$. Its series starts at one, and the ratio of term $h+1$ to term $h$ is $-2v(m^2-h^2)/((h+1)(2h+1))$ by the Chebyshev differential equation. For $k\le31$ and $j\le15$, $2|v|m^2\le2\cdot30\cdot69^2/255$. Beyond degree 128 the ratio in magnitude is below $.04$, so twice the absolute last term more than covers the remainder. The following exact rational calculation prints the lower floors and upper ceilings in thousandths.

~~~python
from fractions import Fraction as F
from math import factorial
def log_interval(z):
    v=(z-1)/(z+1)
    t=2*sum(v**(2*j+1)/(2*j+1) for j in range(160))
    return t,t+2*v**321/(321*(1-v*v))

def cheby(j,k):
    m=(9+4*j)*2**j
    v=F(k-1,256*4**j-1)
    term=total=F(1)
    for h in range(min(m,128)):
        term*=-2*v*(m*m-h*h)/((h+1)*(2*h+1))
        total+=term
    err=2*abs(term) if m>128 else 0
    return max(0,abs(total)-err),abs(total)+err

def outward(t):
    return (F(int(t[0]*10**14),10**14),F(1+int(t[1]*10**14),10**14))

z=outward(log_interval(F(4)))
P=[F(1),F(1)]
D=[F(0),F(0)]
for j in range(16):
    den=cheby(j,0)
    assert den[0]>0
    h2=[]
    for k in range(32):
        num=cheby(j,k)
        h2.append(outward(((num[0]/den[1])**2,(num[1]/den[0])**2)))
    def local(shift,i):
        return sum(h2[k+shift][i]*z[i]**k/factorial(k)
                   for k in range(31))+i*F(1,10**24)
    A=outward([local(0,i) for i in range(2)])
    B=outward([local(1,i) for i in range(2)])
    for i in range(2):
        P[i]*=A[i]
        D[i]+=z[i]*B[i]/A[1-i]
P[1]*=1+F(1,10**6)
D[1]+=F(1,10**6)
E=[F('.56145948356'),F('.56145948358')]
for nu in [F('.1663'),F('.14970'),F('.14956')]:
    L=outward(log_interval(64*nu))
    C=[64*E[i]*P[i]*(D[i]+L[i]) for i in range(2)]
    print(nu, C[0]*1000//1, -(-C[1]*1000//1))
~~~

The returned pairs are $(291888,291890)$, $(282935,282936)$ and $(282855,282857)$, respectively. The cubic fraction follows independently from

~~~python
from fractions import Fraction as F
from math import comb

c=F('.14950')
D=[F(1)]
for i in range(1,7):
    D.append(sum(comb(i-1,h-1)*c**h*D[i-h]/h for h in range(1,i+1)))
z=sum(x*y for x,y in zip(D,[1,-20,150,-532,945,-800,256]))
assert z==F(7052168083357364051,45000000000000000000)
~~~

## 9. What this establishes about a minimum

Consider any artificial weights bounded between zero and $2b_n$ and agreeing with the original on $P^-(n)>x^c$, where $c=.14950<\nu$. Even without a limit formula for their other rows,
\[
 \liminf_{N\to\infty}\frac{Q_s-2T_s+V_s}{\Pi}
                     \ge\int_c^\nu f_s(u)f_s(1-u)\,du.                   \tag{14}
\]
Indeed the full artificial diagonal vanishes by §4. Keep only rows with $r$ prime and $c+\epsilon<u<\nu$. Here $t(r)=1-u>c$, and every slope exceeds $x^c$ eventually. The index $pr$ has two prime factors so $F_r/m_r=2+o(1)$ uniformly by the model row estimate. Integrating this part of the nonnegative square by Mertens gives the displayed bound after $\epsilon\downarrow0$. Its large-$s$ limit is $\log(\nu(1-c)/(c(1-\nu)))>0$.

Thus bounded positive order for the centered statistic is sharp in this class at the listed exponents. The examples also respect (3), the fixed subpower support restriction and the stated common signed compact limits. Equation (14) uses the additional pointwise agreement on rough indices. It is not claimed for every sequence satisfying just those linear tests. The construction shows that the common information listed here cannot force growth to infinity even for the uncentered excess $Q_s/\Pi-M_s$. It leaves open the optimum finite constant and all conclusions that require the actual reflected-prime support. No formal verification or external submission is part of this calculation.
