# A two-divisor estimate when the modulus has one factor in a given range

12 December 2026. Paper derivation, subject to independent review. The starting idea is the Type II dispersion in [K. Lin, Zenodo 24659384, §2.1, pp. 4–5](https://zenodo.org/records/24659384/files/Spectral3422_UnconditionalTruncatedGoldbach.pdf#page=4), local extract, lines 181–248, SHA-256 93012caba781b62559321967677e751dd25b4013c0ab45f6b87bdc7de89eeb13 of the public PDF. Lin states results for truncated Möbius weights. We use no asserted spectral estimate or theorem from that preprint. The external analytic input here is classical Weil completion, as in [Bettin–Chandee Lemma 1 (A.1), p. 28](https://arxiv.org/pdf/1502.00769v1#page=28) with $k=\delta=1$.

## The original prime box for review

Let $N=2x$ be even and $J=[x,3x/2)$. Let $q\le x^{.50023}$ run over any subfamily of $q=tm$ where $x^{.149}\le t\le x^{.14901}$ is prime and $(q,N)=1$. Choose a single such factor for each $q$. Then for $d\le x^{.6051}$ and arbitrary $x^{o(1)}$-bounded arrays $c_d,b_q$, including signs and arbitrary dependence on $N$, one has
\[
 \sum_{\substack{d\le x^{.6051},\ q\le x^{.50023}\\ (d,q)=1}}
 c_d b_q
 \left(\#\{n\in J:d\mid n,\ q\mid N-n\}-\frac{|J|}{dq}\right)
 \ll x^{.999+o(1)}.                                                 \tag{P}
\]
Here $b_q=0$ outside the chosen family. If $(d,q)>1$ then divisibility would imply $(d,q)\mid N$ and there is no actual count under the box hypothesis. The omitted formal main terms require their own estimate if later reinstated.

Take $\epsilon=.001$. Smooth $1_J$ with a fixed smooth transition scaled to $x^{1-\epsilon}$ at each endpoint, inside $J$, writing the result $W(n/x)$. The cost in the count is $O(x^{.999+o(1)})$ by $\tau(n)\tau(N-n)$ on the two edge strips. The main term changes by at most $x^{.999+o(1)}$ by harmonic summation. In each dyad $d\asymp D,\ m\asymp M,\ t\asymp T$, set $Y=DMT$. Dyads with $Y\le x^{.999}$ cost this much in total by bounded variation and the elementary $O(1)$ discrepancy per pair. In other dyads put $H=\lceil x^{.002}Y/x\rceil\ll x^{.10733}$. We have $H<t$ for large $x$.

Write $n=dk$ with $k\equiv N\bar d\bmod mt$. Poisson summation in $k$ gives the zero mode $x\int W/(dmt)$ and nonzero modes
\[
        U_h(d,m,t)e_{mt}(Nh\bar d),\qquad
        U_h=\frac{x}{dmt}\widehat W\left(\frac{hx}{dmt}\right).
\]
Use $\widehat W(y)=\int W(z)e^{-2\pi i yz}\,dz$. For $|h|>H$ the absolute tail per pair is $O_j(x^{-.001(j-1)})$ by $j>1$ integrations by parts, using $\|W^{(j)}\|_1\ll_j x^{.001(j-1)}$. For the rest,
\[
          |U_h|+D|\partial_d U_h|\ll (x/Y)x^{.002}.
\]
This uses $|hx/(dmt)|\ll x^{.002}$ and bounded $\widehat W,\widehat W'$. On a fixed common dyadic interval $[D_0,D_1]$ of the $d$ variable substitute
\[
 U_h(d,m,t)=U_h(D_1,m,t)-\int_{D_0}^{D_1}1_{d\le y}\partial_y U_h(y,m,t)\,dy.
\]
Thus after paying $(x/Y)x^{.002}$ it suffices to bound the sum (3) below over a common subinterval $I$ of that dyad, with coefficients depending on $m,t,h$ and the fixed integration endpoint, independent of $d$. In particular the assignment $q\mapsto(t,m)$ and all masks on $q$ remain in these coefficients. The sole joint condition $(d,mt)=1$ remains inside (3).

Cauchy in $(d,m)$ gives the factor $DM x^{o(1)}$ for $|S|^2$. The two choices of $(t,h)$ in the expanded square are denoted $(t,h),(t',h')$. Their diagonal $t=t',h=h'$ contributes $\ll x^{o(1)}H/T$ after division by $Y^2$. In all other cases the sum in $d$ is
\[
        \sum_{d\in I,(d,C)=1} e_C(N\Delta\bar d),\qquad
        (C,\Delta)=
        \begin{cases}
          (mt,h-h')&t=t',\\
          (mtt',t'h-th')&t\ne t'.
        \end{cases}
\]
Here $(C,\Delta)$ denotes an ordered pair. The inverse modulo $C$ reduces to both original inverses. In both cases $\Delta\ne0$ and $\gcd(N\Delta,C)=\gcd(\Delta,m)$, using $2H<\min(t,t')$ for large $x$ and $(mt t',N)=1$. Weil completion as in the cited (A.1) gives $O(x^{o(1)}(\sqrt C+D\gcd(\Delta,m)/C))$. The square-root part over $O(MT^2H^2)$ choices contributes $x^{o(1)}H^2\sqrt{MT^2}/D$ in the normalized square. For the other part each fixed $t,t',h,h'$ has $\sum_{m\asymp M}\gcd(\Delta,m)/m\ll\tau(|\Delta|)$ by divisor expansion. There are $O(T^2H^2)$ choices divided by $tt'$ for distinct primes, or $O(TH^2)$ divided by $t$ for repeated primes. This contributes $\ll x^{o(1)}H^2/(MT^2)$ in the normalized square.

We obtain uniformly
\[
 \frac{|S|^2}{Y^2}\ll x^{o(1)}
  (x^{-.04167}+x^{-.08334}+x^{-.06582}).
\]
Indeed the last exponent is $.004+.6051+2.5(.50023)+.14901/2-2$. Taking square roots and paying $(x/Y)x^{.002}$ makes this contribution $\ll x^{.981165+o(1)}$ per dyad. This proves (P) after summing and including smoothing. The same proof allows any slightly larger $u$ in place of $.6051$ with corresponding margins.

## General statement

Take $N=2x$ even, $J=[x,3x/2)$ and fixed $0<u,v<1$, $0<w_0\le w_1\le v$. Suppose
\[
  u+v-1<w_0,\qquad u+\tfrac52v+\tfrac12 w_1<2.                   \tag{1}
\]
For any two arrays $|c_d|,|b_q|\le x^{o(1)}$ with $b_q=0$ unless some divisor $t\mid q$ satisfies $x^{w_0}\le t\le x^{w_1}$, there is a fixed $\kappa>0$ such that
\[
 \sum_{\substack{d\le x^u,\ q\le x^v\\(d,q)=1}}
 c_d b_q
 \left(\#\{n\in J:d\mid n,\ q\mid N-n\}-\frac{|J|}{dq}\right)
 \ll x^{1-\kappa}.                                                 \tag{2}
\]
The arrays may depend on $N$. The choice of factor can vary with $q$. It need not be prime or coprime to $N$ or $q/t$. We do not require $b_q$ to split over this factorization. Coprimality of $d,q$ in (2) is essential to its stated main term.

For example, with $w_0=.149,\ w_1=.14901$ one obtains the following margins in (1).

| $u$ | $v$ | $1+w_0-u-v$ | $2-u-5v/2-w_1/2$ |
|---:|---:|---:|---:|
| .648 | .50023 | .00077 | .026920 |
| .577 | .53800 | .03400 | .003495 |
| .501 | .56500 | .08300 | .011995 |

## Proof

Choose a small fixed $\epsilon>0$. The preliminary steps of [bc-divisors §2](bc-divisors.md) are recalled here. Smooth the interval on edge strips of width $x^{1-\epsilon}$ using a bounded smooth $W(n/x)$ supported on $[1,3/2]$ and with $\|W^{(j)}\|_1\ll_j x^{(j-1)\epsilon}$ for $j\ge1$. The change including the corresponding zero frequency costs $O(x^{1-\epsilon+o(1)})$ by the divisor bound for $n,N-n$ and harmonic summation. For each supported $q$ choose a single admissible divisor and write $q=mt$. Split $d,m,t$ into dyadic ranges of sizes $D,M,T$, respectively, intersected with the original restrictions. Take $Y=DMT$. Thus $D\ll x^u$, $MT\ll x^v$, and $x^{w_0}\ll T\ll x^{w_1}$ in every nonempty block. If $Y\le x^{1-\epsilon}$ use the $O(1)$ error per pair by bounded variation. Otherwise Poisson summation in $n/d$ cancels the smooth main term and gives nonzero frequencies with phase $e_{mt}(Nh\bar d)$ and weight
\[
             \frac{x}{dmt}\widehat W\left(\frac{hx}{dmt}\right).
\]
Here $e_C(y)=\exp(2\pi i y/C)$ and bars are modular inverses. Truncate at $H=\lceil x^{2\epsilon}Y/x\rceil$ with negligible total error, by $j$ integrations by parts giving $O_j(x^{-(j-1)\epsilon})$ for the tail per pair. In this range the weight and its first logarithmic derivative in $d$ are $O((x/Y)x^{2\epsilon})$ by compact support. Partial summation in $d$ alone therefore reduces the estimate, at this cost, to sums
\[
 S=\sum_{d\in I} c_d \sum_{m\asymp M}
       \sum_{\substack{t\asymp T,\ 0<|h|\le H\\(d,mt)=1}}
           b_{m,t,h}\ e_{mt}(Nh\bar d),                            \tag{3}
\]
where $I$ is any subinterval of the $d$ range, and $|b_{m,t,h}|\le x^{o(1)}$ with all selection masks included. In the integral form of partial summation a common integration endpoint is used for all $m,t,h$. No interval condition depending on $d$ is introduced in these coefficients.

We claim
\[
       \frac{|S|^2}{Y^2}
        \ll x^{o(1)}
        \left(\frac HT+\frac{H^2}{MT^2}+
                       \frac{H^2\sqrt{MT^2}}{D}\right).             \tag{4}
\]
Cauchy–Schwarz in $(d,m)$ costs $DM x^{o(1)}$ in the square. Expand the remaining square and write
\[
       t=ga,\quad t'=gb,\quad (a,b)=1,\quad
       C=mgab,\quad \Delta=bh-ah'.
\]
For each $m,t,t',h,h'$ the inner sum is exactly
\[
        \sum_{d\in I,\ (d,C)=1} e_C(N\Delta\bar d).
\]
This uses $\operatorname{lcm}(mt,mt')=C$ and the same inverse reduced to each modulus. If $\Delta=0$ then $(h,h')=(a\ell,b\ell)$ for a nonzero integer $\ell$. For fixed $g$ the number of choices is $O((T/g)^2 Hg/T)$. Summing over $g\ll T$ gives $O(HT\log(2T))$, including $t=t'$ and $h=h'$. The trivial bound in $d$, the $m$ count and the Cauchy factor give the first term of (4).

For $\Delta\ne0$, Weil completion gives
\[
        \ll x^{o(1)}\left(\sqrt C + D\,\frac{(N\Delta,C)}{C}\right).
\]
Indeed the complete zero mode is a Ramanujan sum. For each nonzero additive completion index $k$ taken with $|k|\le C/2$, its interval coefficient after division by $C$ is $O(1/|k|)$, and the complete sum is at most $\tau(C)\sqrt{C(k,C)}$. This suffices by divisor expansion. The square-root term over $O(MT^2H^2)$ choices gives the last term of (4) since $C\ll MT^2$.

For the remaining term the total gcd ratio at each fixed pair $h,h'$ is $O(x^{o(1)})$. In fact
\[
 \frac{(N\Delta,C)}{C}
 \le \frac{(N\Delta,m)}m\frac{(N\Delta,g)}g
      \frac{(Nh,a)}a\frac{(Nh',b)}b,                               \tag{5}
\]
by coprimality of $a,b$. For each fixed $a,b$ with $\Delta\ne0$ enlarge the $m,g$ sums to all positive integers up to a fixed power of $x$, dropping all masks. Each sum is $\ll\tau(|N\Delta|)\log(2x)$ by expanding the gcd over divisors. Bound these uniformly and then enlarge the $a,b$ sums, applying the same argument to $Nh,Nh'$, also nonzero and polynomial in $x$. Thus the gcd contribution before the Cauchy factor is $O(DH^2x^{o(1)})$, which proves the middle term of (4).

Finally $H/T\ll x^{2\epsilon+u+v-1-w_0}$, and $H^2/(MT^2)\le (H/T)^2$. The last term is
\[
         \ll x^{4\epsilon}D(MT)^{5/2}T^{1/2}/x^2
         \ll x^{4\epsilon+u+5v/2+w_1/2-2}.
\]
Taking $\epsilon$ sufficiently small in terms of the two strict margins in (1) absorbs the partial summation loss after taking square roots, as well as the dyadic count. This proves (2).

## Scope for the direct family

A modulus $q_0=rst$ from [the direct minorant](../round2/direct-minorant.md) has a divisor in the stipulated $.149$ band. The same holds for every product $q=q_0 e$. Hence arbitrary divisor coefficients up to $x^{.577}$ on the $n$ side can be combined with arbitrary weights on $q_0e\le x^{.538}$ on the $N-n$ side. Multiple descriptions of a modulus cost at most divisor powers. Restrictions $q\perp N$ can be imposed on the entire modulus if needed. Non-coprime pairs and any sieve main term must be treated in the actual application.

For a triple of prime factors of $n$ with one exponent at least $.424$, the complementary pair has product $\le(3/2)x^{.576}$, within this range with a little presieve room. This applies to the SGG and MMG types. A divisor marker for the pair can also count products with more prime factors or a larger leftover prime. Thus (2) by itself does not delete these triple discrepancies or identify a prime. A valid polynomial comparison must account for all of the marker's support.
