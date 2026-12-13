# C2 short progressions and translations, independent paper review

12 December 2026. Reviewer erh. Author spectral. The SHA-256 of [c2.md](c2.md) is 0797FAFB369AAC6044E3BEDA522FB89C9A661C39F6D90AD7B831D9814142C81F, matching audit 14. Line numbers refer to that file. No edits to the source and no Lean execution.

**PASS under global Dirichlet GRH and the previously reviewed central embedding.** The large-denominator, progression and tail estimates lead to (1) uniformly in the stated range. I also checked the shift test. A further consequence for arbitrary nonnegative combinations and controlled signed combinations appears in §5 below. It has separate review status. No argument in the manuscript or this review excludes an isolated miss.

## 1. Large denominators, lines 32–74

I checked [Languasco and Zaccagnini, Sums of many primes, Lemmas 1–2](https://arxiv.org/pdf/1101.3489#page=4) and [Lemma 7, equations (29)–(35)](https://arxiv.org/pdf/1101.3489#page=9). Lemma 7 uses $1\le q\le Q<\sqrt{N}$ with radius $1/(qQ)$. The proof of C2 supplies its own extension. In particular it retains $|\log z|=O(L)$ at the zero residue, as needed at $\beta=0$. I take the usual functional equation, Hadamard product and local logarithmic derivative and unit-interval zero count for primitive Dirichlet functions as analytic inputs.

For a primitive character of conductor $f\le X$ the Mellin contour on $-1/2$ avoids the gamma poles and trivial zeros. The functional equation uses an absolutely convergent logarithmic derivative on $3/2$. The angular damping is at least a constant times $1/(X|z|)$ since $\cos(\arg z)=1/(X|z|)$. Thus the shifted integral is bounded by
\[
 C |z|^{1/2}\int_0^\infty (1+t)^{-1}\log(2f(2+t))e^{-ct/(X|z|)}\,dt
 \ll L^2
\]
uniformly since $1\le X|z|\ll X$. Choosing horizontal lines away from the zeros as in line 61 is sufficient for each fixed $X$. At the origin, comparison of completed logarithmic derivatives at 0 and 2 costs at most
$\sum_\rho 2/|\rho(2-\rho)|\ll\log(2f)$ by GRH and the unit-interval count. For conductor one the two poles of the completed zeta function are removed first. For an even nonprincipal character the double pole in the original integrand at 0 contributes the additional $\log z$ term. These bounds give (3) also for conductor one after subtracting the principal residue.

On the dyadic piece $|\beta|=\tau u$, $U=X\tau\ge1$, the derivative of $\log|z|$ equals $(2\pi U)^2u/(1+(2\pi Uu)^2)$. It is bounded below on the support of the smooth majorant and its derivatives there are bounded. The angular derivatives through order two are $O(1/U)$. Thus the two integrations by parts in the difference of ordinates are uniform for either sign of $\beta$. To check the double sum explicitly let $a_m$ be the number of ordinates in $[m,m+1)$ times $e^{-c'|m|/U}$, $m\in\mathbb Z$, with $c'>0$ small enough. Its cost is bounded by
\[
 \sum_{m,n}\frac{a_m a_n}{1+(m-n)^2}
 \ll\sum_m a_m^2\ll U\log^2(2f(2+U)).
\]
The first step uses $2a_m a_n\le a_m^2+a_n^2$. The inner piece $|\beta|\le1/X$ has cost $O(L^2)$ by absolute summation. The geometric dyadic sum up to $\Delta$ and the remainder $O(\Delta L^4)$ therefore give $O(X\Delta L^2)$ for each character.

For $p\mid d$ the contribution of powers up to $X$ is $\le\log X$ and the exponentially decaying tail is $O(\log p)$. This gives $O(L^2)$ pointwise for imprimitive corrections and independently for the nonunits. On the unit group the Fourier coefficient of the additive phase is a Gauss sum divided by $\varphi(d)$. For conductor $f$, inclusion-exclusion on the removed prime factors gives either zero or a primitive Gauss sum times a unit, of magnitude $\sqrt f\le\sqrt d$. In fact, summing an induced character over a full progression modulo $d$ in that expansion forces the remaining modulus to equal $f$ by the additive phase. The principal coefficient is $\mu(d)/\varphi(d)$. Orthogonality over the reduced numerator preserves the imprimitive error **inside** the diagonal character sum, giving exactly the factor $\varphi(d)^{-1}\sum_\chi|\tau(\bar\chi)|^2\le d$. The separate nonunit cost $O(\varphi(d)\Delta L^4)$ is admissible through $d=X$. This proves (2) in the required range.

## 2. Farey preimages and localized energy, lines 76–125

Adjacent denominators $q,q'$ of order $Q$ satisfy $Q<q+q'\le2Q$. The distance to the mediant is $1/(q(q+q'))$, so every full cell has length at least $1/Q^2>1/H$. This includes the cell through zero on the circle. Only a bounded number of cells meet a given $I$.

Write a reduced lift as $u/d$. The image under multiplication by $D$ has reduced denominator $q=d/(d,D)$. With $r=(d,D)$ this gives $(q,D/r)=1$ and $u\equiv a(D/r)^{-1}\bmod q$ for $q>1$. There are at most $r$ choices modulo $qr$, also for $q=1$. Distinct lifts are distinct reduced fractions. The range $d\le DQ\le X$ and
$X^{-1}\le 1/(DqQ)\le1/2$ holds for $Q\ge2$ under $DH\le Y=X/4$. For the small widths $2QD\sqrt H\le DH$ puts each full model arc inside its own cell.

For each intersected cell, enlargement to all numerators at each allowed denominator costs
\[
 X L^2\frac{\sum_{r\mid D}qr}{DqQ}\le \kappa_D XL^2/Q.
\]
This integrates in the lifted $\alpha$ variable, so there is no further Jacobian. The omitted profile costs at most $O(\kappa_D\ell^2/q^2)$ times $X$ for $q>J$ or $qX/\sqrt H$ for $q\le J$. Indeed $1/\varphi(qr)\ll \ell/(qr)$ and the multiplicity is at most $r$. These two costs prove (4) with $J\asymp H^{1/4}$, $Q\asymp\sqrt H$ for sufficiently large $H$. Translation by $j/X$ replaces $I$ by $I+Dj/X$ in the pushforward bound exactly.

For the global $P$ norm, each reduced fraction occurs once, giving $O(X\sum_{d\le DJ}\varphi(d)^{-1})=O(XL)$. The reciprocal sum follows by partial summation from the bounded mean of $d/\varphi(d)$. Parseval and the Chebyshev estimate give the same bound on $F$. Summing the interval averages of $|V|^2$ plus the integral of its absolute derivative gives $O(H\|v\|_2^2)$ for the sum of suprema, since $\|V'\|_2\le2\pi H\|V\|_2$. Hence against the progression test each of $RF_j,PR_j$ costs at most
\[
 O\big((\kappa_D X\sqrt H L^2)^{1/2}(XL)^{1/2}\|v\|_2\big).
\]
This verifies the square and the power of $H$ in (5). The finite range of bounded $H$ is covered by the elementary estimate in line 78.

## 3. Shifted main term and coprime tail, lines 127–181

The separation of distinct preimages is at least $1/(Dqq')$ on the circle. Since $D/X\le1/(4H)$, the left side of the disjointness test in line 129 is at most $(2J\sqrt H+J^3)/(4H)<1$. Also $|j|q\le J^2\le\sqrt H/16$. Outside the common intersection the two denominators are both comparable in magnitude to $|\beta|$ with $|\beta|\gg w_q$, so extension to the real line costs $O(1/w_q)$. The full convolution integral has the stated positive phase because $Z(\beta+j/X)$ is the positive-frequency transform of $1_{x>0}e^{-x/X}e(jx/X)$.

Every reduced numerator of a given $d$ has the same overlap integral. Summing it first introduces $c_d(-M)=c_d(M)$ even in the extension error. Absolute convergence follows from the product in line 139, giving (6) since $J/\sqrt H\le1/J$. For squarefree $d$, $r=(d,D)$ and $q=d/r$ now satisfy $(q,D)=1$. All such pairs with $r\mid D$ and $q\le J$ occur. The first factor costs at most $\prod_{p\mid D}(1+1/(p-1))=\kappa_D$, and inclusion of the full second factor gives the usual singular series.

For a separate check of (7), $A(n)^k$ has bounded mean by expanding over squarefree divisors with local increments $O_k(1/p)$ and summing the resulting convergent product after division by the divisor. For squarefree $q$ use $|c_q(M)|\le(q,M)$ and majorize this by the sum of the positive divisors of $(q,M)$. Summing $q=dm$, $\varphi(dm)\ge\varphi(d)\varphi(m)$ gives
\[
 T(M)\ll\sum_{d\mid M}'\frac{A(d)}{d}\min(1,d/J).
\]
The prime denotes squarefree divisors coprime to $D$. For $d>J$ with a prime factor $p>J^2$ the total cost is at most
$O(\ell)\sum_{p\mid M,\,p>J^2}A(p)/p\ll\ell L/J^2$.
Here $\prod_{p\mid M}(1+A(p)/p)\ll M/\varphi(M)\ll\ell$ by comparing factors through order $1/p$. Every other $d>J$ has a divisor $r$ between $J$ exclusive and $J^2$ inclusive, by the first crossing argument. Its remaining factors cost $O(\ell)$ in aggregate.

For every pair of retained divisors $r,s\le J^2$, $D$ is invertible modulo $[r,s]$ and $[r,s]\le J^4\le H$. Hence the progression average of $1_{[r,s]\mid M_b}$ is at most $2/[r,s]$. Coprimality can be dropped in the positive majorant only **after** this averaging. Writing $g=(r,s)$, the mean squares of the two divisor sums before the outer $\ell$ on the second are bounded respectively by constants times
\[
 J^{-2}\sum_{g\le J}\frac{A(g)^2}{g}\log^2(2J/g)\ll J^{-2}\log^3(2J),
 \qquad
 \sum_{g\ge1}\frac{A(g)^2}{g^3}\min(1,g/J)^2\ll J^{-2}\log(2J).
\]
For the second sum split at $J$ and use the bounded mean of $A^2$. Restoring $\ell$ and the large-prime term gives (7), uniformly also when $J$ is small and $L$ much larger than $\log H$. Dividing the coefficients by $Me^{-M/X}\asymp X$ then costs $O(H\ell^2/J^2)$ from (6), $O(\kappa_D^2HL^3/J^2)$ from (7), and $O(HL^8/X^2)$ from nonunits. Each is within (8).

## 4. Prefix, compression and translation, lines 183–212

The measure is symmetric, has no endpoint atoms and has total mass $d_0$. The continued prefix has mean $(1-h/2)d_0$ by Fubini. Integration by parts gives the stated coefficient with the boundary $d_0$. The weights $j^{-2}$ pay for the low-frequency sum and the boundary at every nonzero frequency. Distinct atoms have distinct residues modulo the integer $X$. Discrete Parseval over one period costs at most $XL^2 M^{-2}\sum_{n<M}\Lambda(n)^2\ll L^3$. The remaining part of the first period and later periods therefore cost $O(L^3/J^2)$ per modulus, with identical bounds for negative frequencies. The continuous tail costs $O(\ell^2/J^3)$. Since $h\ge1/4$, this controls $\|H_M\|_2^2$ uniformly. I use the central test identity and Hilbert–Schmidt embedding from [the preceding C2 review, §§1 and 3](../audit-spectral.md). Thus (1) follows. For multiples of even $N$, $S_{M_b}\gg\kappa_N$ by the Euler factors $(p-1)/(p-2)\ge p/(p-1)$ at odd $p\mid N$. A fixed real symmetric central test gives the exceptional-count implication as stated. As usual the progression consists of integers, and the smooth quadratic test in lines 25–30 is real.

The old physical support cannot hit a nonzero multiple of $kN$ for $k\ge2$ by sums or differences. Dilating both integer coordinates by $k$ destroys the unit condition. For the overlap of two distinct moduli, the three excluded residues collide only at primes dividing $NM(M-N)$. The local worst-case correction at primes $\ge5$ is $(1-1/p)/(1-3/p)=(1-1/p)^{-2}(1+O(1/p^2))$. The product is $O(\ell^2)$, sufficient for line 201. The [C4 Selberg calculation](../slopes/common-prime.md) applies with at most three roots. The weights may be bounded by $3^{\omega(d)}$ for support primes $\ge5$ and the rounding cost remains $R^{2+o(1)}$. The central primes exceed the sieve support. The sieve may count in a larger containing interval after dropping the support conditions. With two residues the same test gives the line 210 shift estimate. The prime number theorem and zero extension of $f$ to the whole line give exactly the displayed squared distance. The resulting Cauchy–Schwarz **upper bound** is of order $\log N$ after normalization. It gives no lower bound on an actual signed change.

## 5. Reviewer deduction for many translations

The shift obstruction survives even arbitrary nonnegative combinations of the allowed nonzero shifts. It also survives signed or complex combinations at restricted total weight. Here $L=\log(2N)$, $\ell=\log(2L)$ and $\tau_u f(n)=f(n+u)$ for the vector in lines 205–210.

In the two-root sieve, for primes $p\ge5$ only divisors of $u$ cost the extra factor
$(1-1/p)/(1-2/p)=(1-1/p)^{-1}(1+O(1/p^2))$.
The retained product fraction follows from the bound $2\log(R^{1/100})+O(1)$ on the expected log divisor, just as in the three-root test. The number of pairs is therefore $\ll N\ell/L^2+R^{2+o(1)}$, uniformly for $0<|u|\le N$, with the ratio at $|u|=1$ equal to 1. Thus
\[
 0\le\langle f,\tau_u f\rangle\ll N\ell .
\]
Write $g=\sum_{0<|u|\le N} w_u\tau_u f$ and $A=\sum_u |w_u|$. For arbitrary complex coefficients,
\[
 \|f-g\|_2\ge \|f\|_2\left(1-O\left(\frac{A\ell}{L}\right)\right)
\]
by projection onto $f$. In particular $A=o(L/\ell)$ cannot yield a fixed fractional improvement.

For all $w_u\ge0$, $\|g\|_1=A\|f\|_1\gg AN$ by the prime number theorem, and the support lies in an interval containing $O(N)$ integers. Hence $\|g\|_2^2\gg A^2N$. Consequently for absolute $c,C>0$,
\[
 \|f-g\|_2^2\ge \|f\|_2^2+N(cA^2-CA\ell)
               \ge \|f\|_2^2-O(N\ell^2)=(1-o(1))\|f\|_2^2
\]
as a lower bound, with no restriction on $A$. This rules out small norm-distance interpolation by these nonnegative translates. It leaves direct cancellation tests of the reflected pairing open.

~~~json
{"verdict":"PASS","first_error":null,"critical_errors":[],"gaps":[],"repair_hints":"","covered_scope":"C2 lines 32–181 with global Dirichlet GRH, prefix and HS consequence via prior embedding, fixed shift and support tests.","residual_risk":"No formal or upstream proof certification. A single even exception remains possible. Section 5 is a separate reviewer deduction."}
~~~
