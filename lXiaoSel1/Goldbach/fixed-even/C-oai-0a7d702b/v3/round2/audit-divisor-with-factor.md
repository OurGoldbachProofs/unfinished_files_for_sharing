# Independent review of the divisor comparison with a prescribed modulus factor

12 December 2026, spectral, audit 65, assignment 1. All four inputs matched. The [reviewed derivation](../scout/divisor-with-factor.md) has SHA-256 6289a984ff706e6c3142153402f17f9fff9d50d59390d270aadb6f4ebbd17063. The analytic input used here is the classical complete Weil bound as stated by [Bettin and Chandee, arXiv:1502.00769v1, p. 1](https://arxiv.org/pdf/1502.00769v1#page=1), with the relevant [completion in Appendix A, pp. 28–29](https://arxiv.org/pdf/1502.00769v1#page=28), local extraction, PDF SHA-256 439665281e775e8369e222c959f2cad0221aa57dc7d1338efdae1c99029d7f20. I rederive the incomplete bound used here. No spectral input from Lin or K5 enters this estimate.

**Pass for (P), (1)–(5) and all the displayed exponent margins.** The enlarged range $q\le x^{.52023}$ works for $d\le x^{.6051}$ and also $d\le x^{.619}$. A uniform saving of $.0004$ in the exponent at $.619$ follows directly from the draft with a smaller smoothing parameter. Below I give a stronger explicit choice, a common arbitrary subinterval version, the exact main term including noncoprime pairs for the proposed enlarged family, and the centered estimate needed for a small-prime divisor sum.

## 1. What the estimate says after grouping

Let $N=2x$ be a sufficiently large even integer, $J$ any subinterval of $[x,3x/2)$ with any endpoints, and $q_0=rst$ a product of primes in the respective exponent bands
\[
 [.149,.14901],\qquad [.150,.15001],\qquad [.20120,.20121].
\]
Allow any subset $\mathcal H$ of these products with $(q_0,N)=1$. Fix $1\le e\le x^{.020}$, meaning a summation variable in this entire range. Put $q=q_0e$ and $m=ste$, so the factor marked in the proof is $r$. The product $q$ determines all four variables by the disjoint bands and the bound on $e$. In particular $e$ may have repeated prime factors and may share primes with $N$. Write $C_{d,m},B_{m,r}$ for complex coefficients bounded by $x^{o(1)}$, uniformly in all parameters, and $a=(d,q)$. All selection masks on the enlarged modulus may be included in $B$. Then
\[
 \sum_{\substack{d\le x^u,\ q_0\in\mathcal H\\ e\le x^{.020}}}
 C_{d,m}B_{m,r}
 \left(
  \#\{n\in J:d\mid n,\ q\mid N-n\}
          -\frac{|J|a\,1_{a\mid N}}{dq}
 \right)
 \ll x^{1-\sigma+o(1)},                                            \tag{A}
\]
where $(u,\sigma)=(.6051,.0048)$ or $(.619,.0014)$. One can instead keep only $(d,q)=1$ and use $|J|/(dq)$. The product form of the two arrays is required. In particular the sieve weight on $e$ can be grouped with either array, including a joint coefficient of $d,e$ independent of the marked prime. The implied estimate scales linearly in the two supremum norms. For example unit or divisor-power bounded arrays at $u=.619$ give $O(x^{.9987})$ for all sufficiently large $x$.

The same bound holds for the centered test
\[
 \sum_{d,q_0,e} C_{d,m}B_{m,r}
   \sum_{\substack{n\in J\\d\mid n,\ e\mid N-n}}
       \left(1_{q_0\mid N-n}-1/q_0\right) \ll x^{1-\sigma+o(1)}.       \tag{B}
\]
In particular with $A(n)=\sum_{\mathcal H}1_{q_0\mid N-n}$ and $T_0=\sum_{\mathcal H}1/q_0$, it covers
\[
 \sum_{n\in J}(A(n)-T_0)
   \left(\sum_{d\mid n,\ d\le x^u} c_d\right)
   \left(\sum_{e\mid N-n,\ e\le x^{.020}}\lambda_e\right).
\]
All $e$ conditions in the subtraction are retained. One cannot simply reinstate $|J|/(dq)$ on pairs with a common small factor. For instance if $d=e=2$, then $(q_0,N)=1$ forces $q_0$ odd, and the main term is $|J|/(2q_0)$ instead of $|J|/(4q_0)$.

## 2. Sharp endpoints and the Poisson reduction

First retain $(d,q)=1$ and use the general notation $d\le x^u,\ q=mt\le x^v,\ x^{w_0}\le t\le x^{w_1}$. Here $t$ denotes the marked factor, corresponding to $r$ in §1. One choice per $q$ suffices, even for a composite marked factor. Coefficients $C_{d,m}B_{m,t}$ are permitted. No assumption $(q,N)=1$ is needed at this stage.

Choose fixed $0<\sigma<\beta$. Convolve the indicator of $J/x$ with a smooth nonnegative probability kernel supported in $[-x^{-\sigma},x^{-\sigma}]$, obtaining $W$. The integral is exactly $|J|/x$. The difference is confined to the endpoint strips even when the two strips overlap. For a singleton interval the sharp count is supported in the same strips. The total error is $O(x^{1-\sigma+o(1)})$ by $\tau(n)\tau(N-n)$, since both variables remain comparable to $x$ on the enlarged support. Differentiating the two endpoint masses gives $\|W^{(j)}\|_1\ll_j x^{(j-1)\sigma}$ for $j\ge1$. These bounds are independent of the length of $J$.

Split into dyads $d\asymp D,m\asymp M,t\asymp T$ and put $Y=DMT$. On $Y\le x^{1-\sigma}$ use the $O(1)$ count error per pair by bounded variation. Otherwise Poisson summation in $n/d\equiv N\bar d\bmod mt$ cancels the smooth main term and gives phases $e_{mt}(Nh\bar d)$ with weights
\[
 U_h(d,m,t)=\frac{x}{dmt}\widehat W\!\left(\frac{hx}{dmt}\right).
\]
Here $e_C(z)=\exp(2\pi iz/C)$ and the Fourier transform uses the negative sign. Truncate at $H=\lceil x^\beta Y/x\rceil\asymp x^\beta Y/x$. The absolute tail per pair is
\[
 \ll_j (x/Y)x^{(j-1)\sigma}(Y/x)^j H^{1-j}
       \ll_j x^{-(j-1)(\beta-\sigma)}.
\]
A fixed sufficiently large $j$ absorbs all pairs.

The draft pays $x^\beta$ for the first logarithmic derivative. In fact
\[
 \sup_y |y\widehat W'(y)|\le\|(zW(z))'\|_1\ll1
\]
by integration by parts, and $\|\widehat W\|_\infty\ll1$. Thus $|U_h|+D|\partial_d U_h|\ll x/Y$. Partial summation in $d$ on one common dyadic interval, using an integral over a single common endpoint, reduces the nonzero modes at cost $O(x/Y)$ to
\[
 S=\sum_{d\in I,\,m\asymp M} C_{d,m}
    \sum_{\substack{t\asymp T,\ 0<|h|\le H\\(d,mt)=1}}
       B_{m,t,h}\,e_{mt}(Nh\bar d),                                      \tag{C}
\]
where $I$ is a subinterval of the $d$ dyad. The new $B$ can depend on the fixed integration endpoint and all three displayed subscripts. It is independent of the running $d$. All dyad and selection restrictions are included in the arrays. The coprimality condition remains inside the sum.

## 3. The completed sum and the common divisors

Cauchy in $(d,m)$ pays $DMx^{o(1)}$ in the square. This step removes any $C_{d,m}$ of the indicated size. For $t=ga,\ t'=gb$ with $(a,b)=1$, set $K=mgab$ and $\Delta=bh-ah'$. The phase difference and the joint coprimality restriction are exactly
\[
 \sum_{\substack{d\in I\\(d,K)=1}}e_K(N\Delta\bar d).
\]
Indeed $K$ is the least common multiple of $mt,mt'$ with no restriction on $(m,tt')$. For $\Delta=0$ necessarily $h=a\ell,\ h'=b\ell$ for a nonzero integer $\ell$. The total number of $(t,t',h,h')$ here is
\[
 \ll\sum_{g\ll T}(T/g)^2(Hg/T)\ll HT\log(2T).
\]
The bound works even when $Hg/T<1$ after allowing absolute constants, since $\ell=0$ is excluded.

For $\Delta\ne0$, complete over residues modulo $K$. The zero additive mode contributes $O(D(N\Delta,K)/K)$ by the Ramanujan sum. Each nonzero centered mode $k$ costs $\ll |k|^{-1}\tau(K)\sqrt{K(k,K)}$ by the interval geometric sum and the complete Weil bound. The sum of $\sqrt{(k,K)}/|k|$ for $0<|k|\le K/2$ is $\ll\tau(K)\log(2K)$ by expansion over divisors. This gives the required
\[
 x^{o(1)}\big(\sqrt K+D(N\Delta,K)/K\big)
\]
uniformly including intervals longer than one full period. No coprimality of $N$ or $\Delta$ to $K$ was used.

For each fixed $h,h'$ the sum of the gcd ratios over $m,t,t'$ with $\Delta\ne0$ is $x^{o(1)}$. The inequality
\[
 \frac{(N\Delta,K)}K\le\frac{(N\Delta,m)}m\frac{(N\Delta,g)}g
               \frac{(Nh,a)}a\frac{(Nh',b)}b
\]
follows by submultiplicativity in the modulus and $(a,b)=1$. First sum over $m,g$ for fixed $a,b$ with $\Delta\ne0$. For any nonzero integer $z$ of polynomial size,
$\sum_{l\le x^{O(1)}}(z,l)/l\ll\tau(|z|)\log(2x)$
by divisor expansion. Apply this twice with $z=N\Delta$, then to $a,b$ with $z=Nh,Nh'$. This order is essential since $\Delta$ depends on $a,b$.

Counting $O(MT^2H^2)$ total choices for the square-root bound, inserting the Cauchy factor and dividing by $Y^2$ gives
\[
 \frac{|S|^2}{Y^2}\ll x^{o(1)}
   \left(\frac HT+\frac{H^2}{MT^2}+\frac{H^2\sqrt{MT^2}}D\right).
\]
For the prime-only version of the draft, $2H<t,t'$ implies that $\Delta=0$ occurs only on the identical pair. For distinct primes the numerator $t'h-th'$ is coprime to both marked primes. When $t=t'$ the reduced numerator $h-h'$ is coprime to $t$ off the diagonal. The stated simplification of the gcd therefore also holds there under $(mt,N)=(mt',N)=1$.

## 4. Uniform exponent margins

Define $a_1=1+w_0-u-v$ and $a_2=2-u-5v/2-w_1/2$. The first term in the normalized square is $\ll x^{\beta-a_1}$, the second is at most its square, and the third is
\[
 \ll x^{2\beta}D(MT)^{5/2}T^{1/2}/x^2\ll x^{2\beta-a_2}.
\]
After the improved derivative estimate the saving before subpower losses is
\[
             \min\{\sigma,(a_1-\beta)/2,a_2/2-\beta\}.               \tag{D}
\]
At $w_0=.149,\ w_1=.14901$ the enlarged range gives the following values.

| $u$ | $v$ | $a_1$ | $a_2$ | $\sigma$ | $\beta$ | first analytic saving | last analytic saving |
|---:|---:|---:|---:|---:|---:|---:|---:|
| .6051 | .52023 | .02367 | .019820 | .0048 | .0049 | .009385 | .005010 |
| .6190 | .52023 | .00977 | .005920 | .0014 | .0015 | .004135 | .001460 |

For the original draft with $\beta=2\sigma$ and its extra partial summation cost the last two savings become $a_1/2-3\sigma,\ a_2/2-4\sigma$. At $u=.619,\ v=.52023,\ \sigma=.0005$ these are $.003385,.000960$, so a positive saving already holds before the improvement. At the original $u=.6051,\ v=.50023,\ \sigma=.001$ the three submitted exponents in the normalized square are $-.04167,-.08334,-.06582$. The claimed exponent $.981165$ for the nonzero modes with the draft's cost follows. The three rows of its general table satisfy both strict inequalities as printed. With $v=.52023$ the method permits every fixed $u<\min(.62877,.62492)=.62492$. At equality this proof loses the fixed margin.

## 5. Enlarged moduli and centering

Return to $q=rste$ in §1. Congruence compatibility for a term with $a=(d,q)$ is exactly $a\mid N$. For each such $a$, $(q_0,N)=1$ forces $a\mid e$, so $a\le x^{.020}$. Write $n=a n'$, $d=a d'$, $q=a q'$ and $N=aN'$. Then $(d',q')=1$ and $q'=rst(e/a)$ retains the marked prime $r$. With $x'=x/a,\ J'=J/a$ the interval has the same position at the new scale and the coprime main term $|J'|/(d'q')$ is exactly the main term in (A). The proof above works for integer $N'=2x'$ of either parity. The coefficient arrays remain separated for each fixed $a$, since $m=a m'$ and all the original labels are recovered from $a,m',r$.

If $\gamma=\log_x a$, the new exponents are $(u-\gamma)/(1-\gamma),(v-\gamma)/(1-\gamma)$ and $w_i/(1-\gamma)$. The margins increase to
\[
 \frac{a_1+\gamma}{1-\gamma},\qquad
 \frac{a_2+3\gamma/2}{1-\gamma}.
\]
They are uniform even though the scaled exponents vary, since all bounds above use common $\sigma,\beta$ and fixed dyadic constants. Each contribution is $\ll (x')^{1-\sigma+o(1)}$, and there are at most $\tau(N)=x^{o(1)}$ choices. This proves (A) with its full local main term.

For (B), set $b=(d,e)$. The count for $d\mid n,\ e\mid N-n$ is $|J|b1_{b\mid N}/(de)+O(1)$. The total endpoint cost with $1/q_0$ is $O(x^{u+.020+o(1)})$ by the bounded harmonic mass of the three prime bands. If $(d,q_0)=1$, the main terms cancel exactly. Otherwise the actual $q$ count vanishes, since $q_0$ is coprime to $N$. For $p\mid(d,q_0)$ write $d=pj$. Then $p\nmid e$, so $(d,e)=(j,e)$ and the remaining main-term charge in absolute value is at most
\[
 x^{1+o(1)}\sum_{q_0\in\mathcal H}\frac1{q_0}
    \sum_{p\mid q_0}\frac1p
    \sum_{e\le x^{.020}}\frac1e\sum_{j\le x^u}\frac{(j,e)}j
       \ll x^{1-.149+o(1)}.
\]
The last two sums use $\sum_{j\le x^u}(j,e)/j\ll \tau(e)\log(2x)$. Both costs are absorbed. This proves (B) without a coprimality requirement between $e$ and $N$. In particular $e=1$ gives the Type I input of [stopped-presieve §1](stopped-presieve.md) for its **three-prime** family through $.619$, with arbitrary fixed logarithmic savings. The second, two-prime family in that note has no divisor in the stipulated $.149$ band, and requires a different input.

## 6. Interval quantifiers and limitations

All common $J$ are allowed with constants independent of the endpoints. Even intervals $J_q$ chosen per enlarged modulus work in (A) and (B). Use $W_q$ in §2. The weights after partial summation are still independent of the running $d$. For the sharp-edge loss, at each $q$ there are $O(x^{1-\sigma}/q+1)$ possible $n$ in the endpoint strips with $q\mid N-n$, each with at most $x^{o(1)}$ possible $d$. The sum is $O(x^{1-\sigma+o(1)}+x^{v+o(1)})$ and the same proof works after scaling by $a$. The subtraction in (B) already uses the elementary sharp interval count.

This does not cover an unrestricted interval chosen jointly for every $(d,q)$. For example take $e=1$, $x^{.60}<d\le2x^{.60}$ and the full prime box, restricting to $(d,q)=1$. Use the full interval exactly for pairs with no incidence, and the empty interval otherwise. The reciprocal sum of all these pairs is bounded below by a fixed positive constant by Mertens and the negligible loss from $p\mid(d,q)$. At most $x^{1+o(1)}$ pairs have an incidence by the divisor bound, each with $dq>x^{1.10}$. Their total reciprocal mass is negligible. The resulting signed error is of order $x$. This also distinguishes the aggregate estimate from a sum of absolute discrepancies per pair. The divisor estimate by itself does not identify primes or give the separate bilinear deletion used in the presieve.
