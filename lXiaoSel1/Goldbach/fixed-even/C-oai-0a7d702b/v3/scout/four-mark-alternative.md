# A fixed-even-integer replacement for the dispersion input in the four-mark row bound

12 December 2026. Paper draft for batch 49. Independent derivation of the restricted analytic input. The sieve geometry and arithmetic enclosure in [four-mark-row](four-mark-row.md) are separate work under review. No Lean run or acceptance claim.

## 1. Scope and source boundaries

For the particular products in that note, **one can keep all four exponent inequalities and the limiting coefficient 3.391153**, subject to verification of the internal arguments here and in the companion calculation. The change to the sieve is to put the entire small-prime restoration divisor into the first modulus slot. The other two slots then have only fixed-power prime factors. This permits a different centering in the dispersion argument and an elementary treatment of common factors. The proof below uses no unverified preprint theorem. It does use a published spectral estimate for a variable integer in the numerator.

* [Karalis–Cleveland, Proposition 7.1 and (7.1), pp. 17–18](https://zenodo.org/records/24956994/files/A-prime-plus-a-product-of-two-or-three-large-primes.pdf#page=18), local extraction, lines 1655–1714. This preprint is the source of the exponent region and of the spectral strategy. The explanation there identifies a fourth inequality different from the one in Lichtman, the fixed-residue issue in earlier reductions, and an auxiliary variable of size one in the Kloosterman bound. Quoting the earlier results as if the shift could be $N\asymp x$ does not justify this use.
* In the same extraction, 7.2 is the spectral input, 7.3–7.6 cover Shiu, Poisson, a mean-square estimate and the smooth-part reduction, 7.7–7.10 the centered variance and exceptional terms. The following proof replaces these reductions on the restricted support. The nonzero-frequency strategy of 7.11–7.14, especially the auxiliary primes and coefficient norm (lines 2560–2787), the reciprocal phase (7.16) (lines 2795–2818) and the spectral budgets (7.18)–(7.21) (lines 2876–3085), is rederived below. The choice of the base-modulus center is related to [moving-dispersion §2](../round2/moving-dispersion.md).
* [Assing–Blomer–Li (ABL), Uniform Titchmarsh divisor problems, Advances in Mathematics 393 (2021), 108076](https://doi.org/10.1016/j.aim.2021.108076), [author publication list](https://www.math.uni-bonn.de/people/blomer/publications.html), [public version, Theorem 2.3, pp. 4–5](https://arxiv.org/pdf/2005.13915v1#page=4), local extraction, lines 186, 263–318. The bound explicitly allows arbitrary positive integer $a$. The last term is $D^2NR$, with no saving by division by $S$. The choice $2\theta=7/32$ is the Kim–Sarnak bound used there. The formula was checked in the public author version. No claim of a line-by-line comparison with the journal typesetting is made.
* The projected Rosser argument in the companion calculation was motivated by [Wang–Zhu–Song §§3–4](https://arxiv.org/pdf/2612.04863v1#page=7). The pointwise first-excluded-prefix argument in [four-mark-row §3](four-mark-row.md) gives the projection signs directly. For the full densities see [Iwaniec, A new form of the error term in the linear sieve, Acta Arith. 37 (1980), p. 313, Lemmas 2–3, (12)–(13)](https://matwbn.icm.edu.pl/ksiazki/aa/aa37/aa37127.pdf#page=4), local scan. Use the odd/even cube tests with $z\le D$ for the upper and $z\le D^{1/2}$ for the lower. For $g(\ell)=1/(\ell-1)$ on primes $\ell\nmid N$, the dimension-one upper product bound follows from the full odd-prime product. Removing any primes dividing $N$ can only decrease the interval products of $(1-g)^{-1}$. In particular there is no shift-dependent sieve constant here.

## 2. A dispersion statement on the required support

Write $u\sim U$ for $U<u\le 2U$, allowing $U=1/2$ for a singleton. Let $X=PM\asymp x$, $a=N=2x$, $L=\log X$. Fix $\eta,\xi,\delta>0$. Assume $X^\eta\le P\le X^{1/3+o(1)}$. Let $\alpha_n$ be the indicator of primes in any interval in $n\sim P$, and let $\beta_m$ be arbitrary with modulus at most one on $m\sim M$. Define
\[
 \Delta(k)=\sum_{n,m}\alpha_n\beta_m
 \left(1_{k\mid mn-a}-\frac{1_{(mn,k)=1}}{\varphi(k)}\right).
\]
Use three independent 1-bounded coefficients $\gamma_q,\kappa_r,\lambda_s$ on $q\sim Q,r\sim R,s\sim S$, all supported on integers coprime to $a$. Every prime factor of $rs$ is greater than $X^\xi$. The integer 1 is allowed. There is no such restriction on $q$. Suppose
\[
\begin{aligned}
 Q&\le PX^{-\delta}, & P^2R^2 S&\le X^{1-\delta}, & QRS&\le MX^{-\delta},\\
 a^{7/32}PQR^2S^5&\le X^{2-\delta},&
 P^2QR^3 S^4&\le X^{2-\delta}.
\end{aligned}                                                     \tag{1}
\]
Then for every fixed $A$,
\[
              \sum_{q,r,s}\gamma_q\kappa_r\lambda_s\Delta(qrs)
                  \ll_A X L^{-A}.                                  \tag{2}
\]
The implied constant may depend on the fixed exponents and on the comparison constants in $X\asymp x$. No averaging in $a$ is used. The proof gives a power saving after removal of the base-modulus mean. In the estimates below $X^{o(1)}$ allows an arbitrarily small fixed power chosen after the strict margins have been fixed.

### Base modulus and centering

Remove primes $n\mid a$ first. They number $O_\eta(1)$ and cost $\ll (M+QRS)X^{o(1)}$ in (2), since each is invertible modulo $qrs$. This also prevents $mn=a$ when the $m$ range is enlarged. Call the remaining indicator $\alpha$ again.

The base estimate
\[
               \sum_{q\sim Q,\ (q,a)=1}|\Delta(q)|\ll_A X L^{-A}     \tag{3}
\]
holds even for $Q\le X^{1/2-\delta'}$ with $\delta'>0$ fixed. Expand the discrepancy by nonprincipal multiplicative characters. Conductors $d\le L^B$ cost at most $O(L^{2B})$ characters per modulus. The prime sum is $O_{B,C}(PL^{-C})$ by Siegel–Walfisz, uniformly in the interval, since $P\ge X^\eta$. Removing primes dividing $q$ or $a$ changes it by $O_\eta(1)$. For $d\sim D$ larger, write $q=hd$ and fix $h\ll Q/D$. Impose $(m,h)=(n,h)=1$ in the coefficients. The primitive characters take care of $d$. Apply Cauchy and the character large sieve
\[
 \sum_{d\sim D}\sum_{\chi\bmod d}^{*}
   \left|\sum_{j\sim J}b_j\chi(j)\right|^2
             \ll (J+D^2)\sum_j|b_j|^2 .
\]
Using $1/\varphi(q)\ll L/Q$ and summing over $h$ gives, after division by $X$, at most
\[
        O\left(L(D^{-1}+P^{-1/2}+M^{-1/2}+D/\sqrt X)\right).
\]
Sum over dyadic $D$ with $B,C$ sufficiently large. This proves (3).

Write $\rho=rs$ and replace the discrepancy kernel by
\[
             U_{q,\rho}(m,n)=1_{q\rho\mid mn-a}-\rho^{-1}1_{q\mid mn-a}.
                                                                    \tag{4}
\]
The difference contributes $\Delta(q)/\rho$ plus an error bounded pointwise by
\[
  \frac{1_{(mn,\rho)>1}+O_\xi(X^{-\xi})}{\rho\varphi(q)} .
\]
Indeed $\varphi(q\rho)/(\rho\varphi(q))$ is the product of $1-1/\ell$ over primes of $\rho$ absent from $q$. There are $O_\xi(1)$ such primes. Counting multiples in the two dyads bounds the summed error by $X^{1-\xi+o(1)}$. Equation (3) controls the other part by harmonic summation. One can also restrict (4) to $(n,\rho)=1$, since the first term vanishes otherwise and the second costs $O(X^{1-\xi+o(1)})$ by the same multiples count and $M/q+1\ll M/q$. Always $(n,q)=1$ for large $X$ by (1).

## 3. Dispersion and the moving residue

By Cauchy in $q,m$, the squared sum with kernel (4) is at most a constant times $QM$ times
\[
 \mathcal V=\sum_{q\sim Q,\ (q,a)=1}\sum_m \Psi(m/M)
 \left|\sum_{r,s,n:\ (n,rs)=1}
        \kappa_r\lambda_s\alpha_n U_{q,rs}(m,n)\right|^2 .
\]
Take $\Psi$ smooth, nonnegative, compactly supported in $(0,\infty)$ and at least 1 on $[1,2]$. We seek $\mathcal V\ll MP^2 X^{-c_0}/Q$ for some fixed $c_0>0$.

Expand with subscripts 1, 2 and $\rho_i=r_i s_i$. Every surviving term requires $q\mid n_1-n_2$ since $m$ is invertible modulo $q$. For $n_1=n_2$ the cost is $MP X^{o(1)}$. Indeed $mn-a\ne0$, so the possible $q$ and each genuine divisor pair $r,s$ cost only a divisor power, and each center costs $\sum_{r,s}1/(rs)\ll1$. This saves $Q/P$.

For $n_1\ne n_2$ and $(\rho_1,\rho_2)>1$, some common prime $\ell>X^\xi$ divides both. If both congruences are genuine then $q\ell\mid n_1-n_2$ and $q\ell\mid mn_1-a$. The cost is
\[
 \ll X^{o(1)}\sum_{q\sim Q}\sum_{\ell>X^\xi}P\,\frac{P}{q\ell}\,
                        \frac M{q\ell}
      \ll \frac{MP^2}Q X^{-\xi+o(1)} .
\]
Here $q\ell\le P$ whenever a distinct pair is possible and the remaining divisors of the two nonzero integers cost $X^{o(1)}$. For the mixed products a genuine congruence costs $O(M/(q\rho_i))$ by (1). For two centers the basic count is $O(M/q)$. Together with the center weights both cases cost the same displayed bound, since
\[
 \sum_{r,s:\ell\mid rs}\frac1{rs}\ll\frac1\ell,\qquad
 \sum_{r_1,s_1,r_2,s_2:\ (\rho_1,\rho_2)>1}\frac1{\rho_1\rho_2}
                      \ll X^{-\xi}.
\]
No restriction on $(q,\rho_i)$ has been introduced.

Suppose now $n_1\ne n_2$, $q\mid n_1-n_2$ and $(\rho_1,\rho_2)=1$. Put
\[
               f=(n_1-n_2)/q\ne0,\qquad D=q\rho_1\rho_2 .
\]
For the two genuine congruences write $m=(a+q\rho_1 l)/n_1$. Then
\[
 mn_2-a=q(n_2\rho_1 l-af)/n_1,\qquad
 l\equiv af\,\overline{n_2\rho_1}\pmod {n_1\rho_2}.
\]
The inverse exists since $n_1,n_2$ are distinct primes, $(n_i,\rho_i)=1$ and $(\rho_1,\rho_2)=1$. Conversely the displayed congruence makes $m$ integral by $q f=n_1-n_2$. The class $m_0\bmod D$ is therefore given by
\[
          m_0/D\equiv a/(D n_1)+
              af\,\overline{n_2\rho_1}/(n_1\rho_2)\pmod 1.           \tag{5}
\]
This identity works even for $q$ sharing primes with $\rho_2$.

The mixed congruences have periods $q\rho_1,q\rho_2$, and the two centers give period $q$. Poisson summation in $m$ cancels the zero frequencies exactly, with coefficients $(1-1-1+1)M\widehat\Psi(0)/D$. The nonzero frequencies with a center are negligible to any fixed power by (1) and rapid decay. Put
\[
 F=P/Q,\qquad H=X^{\delta/10}QR^2S^2/M .
\]
The remaining frequencies truncate at $1\le |h|\le H$ with arbitrary power accuracy. If $H<1$ this finishes the proof. Otherwise
\[
      FH/S=X^{\delta/10}P^2R^2S/X\le X^{-9\delta/10},              \tag{6}
\]
so in particular $H\le S$ and $S$ is a positive power of $X$.

Write $e(t)=\exp(2\pi i t)$ and $e_c(t)=e(t/c)$. The smooth factor
\[
       D^{-1}\widehat\Psi(hM/D)e\big(ha/(D n_1)\big)
\]
has mixed logarithmic derivatives of any fixed orders bounded by $O((QR^2S^2)^{-1})$ on the dyads. Indeed $a/(M n_1)\ll1$, and each power of $|h|M/D$ is absorbed by Schwartz decay. Thus the first summand in (5) has been retained for the moving shift. Split $h$ by sign and dyad. Partial summation on the real coordinates $h,q,r_1,r_2,s_1,s_2,n_1$ leaves independent interval restrictions in those coordinates. It suffices, uniformly for all such boxes, to bound
\[
 \mathcal T=\sum
 \alpha_{n_1}\overline{\alpha_{n_2}}\kappa_{r_1}\overline{\kappa_{r_2}}
 \lambda_{s_1}\overline{\lambda_{s_2}}
          e_{n_1r_2s_2}(ah f\,\overline{n_2r_1s_1})
      \ll P^2R^2S^2 X^{-c_1}                                      \tag{7}
\]
for some $c_1>0$ with the coprimalities, integrality of $q=(n_1-n_2)/f$, and ranges above. The multiplier outside (7) is $O(M X^{o(1)}/(QR^2S^2))$.

## 4. The coefficient norm after Cauchy

Keep $(s_1,h)$ inside and write $b=n_2r_1,\ c=n_1r_2s_2$. One has $(b,c)=1$ and the only remaining coupled restriction on $s_1$ is $(s_1,c)=1$. The number of outer tuples $(f,n_1,n_2,r_1,r_2,s_2)$ is at most $P^2R^2 S X^{o(1)}$, since $f\mid n_1-n_2$. For each $(f,b,c)$ the multiplicity is at most $\tau(b)\tau_3(c)$. Put $B=PR,\ C=PRS$. Choose distinct primes $p_0,p_1\ll\log X$ avoiding $a$ by the elementary Chebyshev estimate for the product of small primes. They avoid all supported $b,c,s_1$ by the fixed lower bounds on prime factors.

Cauchy on the outer variables and enlargement using smooth nonnegative majorants give
\[
 \begin{aligned}
 |\mathcal T|^2&\ll X^{o(1)}P^2R^2S\,\mathcal W,\\
 \mathcal W&=\sum_{1\le |f|\le F}
 \sum_{\substack{(b,c)=1\\(b,p_0)=(c,p_1)=1}}
   \Psi_1(b/B)\Psi_2(c/C)
    \left|\sum_{s,h:\ (s,c)=1}\lambda_s
                           e_c(ah f\,\overline{b s})\right|^2 .
 \end{aligned}                                                       \tag{8}
\]
Here $s=s_1$. Choose majorants supported on fixed multiples of $B,C$ and at least 1 on the required product intervals. After expansion each splits into a bounded number of smooth dyadic pieces. The target for $\mathcal W$ is $P^2R^2S^3$ with a power saving.

Open the square. The contribution of $hs'=h's$ is $\ll X^{o(1)}FHS BC$ by counting factorizations of a nonzero integer. This saves by (6). For the remaining terms put
\[
       z=ss'\asymp S^2,\quad w=|f(hs'-h's)|,\quad
       1\le w\le W=4FHS\le S^2 .
\]
Group the two signs separately, conjugating the sum of negative sign if needed. The phase is now $e_c(aw\,\overline{zb})$. Let $\beta_{z,w}$ denote the grouped coefficient for one sign, including the products $\lambda_s\overline{\lambda_{s'}}$ or their conjugates. This notation is local to the spectral calculation. For each positive integer $d$,
\[
             \sum_{z,w}|\beta_{z,dw}|^2
                  \ll X^{o(1)} F(HS)^2/d.                           \tag{9}
\]

To prove (9), let $R(s,s',k)$ count choices of $h,h'$ with $hs'-h's=k\ne0$. For fixed $z$ and total signed integer $fk$, the choices of $(s,s',f,k)$ cost $X^{o(1)}$ by factorization. Thus by Cauchy the norm is bounded by $X^{o(1)}$ times the sum of $R(s,s',k)^2$ over $s,s',k,f$ with $d\mid fk$. Counting nonzero $f$ costs at most $2F(d,k)/d$. Use $(d,k)\le\sum_{t\mid d,\ t\mid k}t$. We claim
\[
 \sum_{s,s',k\ne0:\ t\mid k}R(s,s',k)^2
                              \ll X^{o(1)}(HS)^2/t.                 \tag{10}
\]
Group by $g=(s,s')$, writing $s=g\sigma,\ s'=g\sigma'$. A solution for fixed $s,s',k$ has $O(1+Hg/S)$ companions by the spacing of the solutions of the linear equation. The integer $k/g$ is a nonzero multiple of $t/(t,g)$ of size $O(HS/g)$. For each such value choose $h,\sigma'$ in $O(HS/g)$ ways. The nonzero product $h'\sigma$ is then fixed and has at most $X^{o(1)}$ factorizations. Consequently the count at fixed $g$ before the companion factor is $\ll X^{o(1)}(HS/g)^2(t,g)/t$. Sum with the companion factor using $H\le S$ and $\sum_{g\le2S}(g,t)/g\ll\tau(t)\log(2S)$. It suffices to consider $d\le W$. This proves (10) and then (9) by summing over divisors of $d$.

## 5. Spectral substitution with no fixed-shift hypothesis

For a dyad $z\sim Z$ with $Z\asymp S^2$, use ABL Theorem 2.3 with auxiliary modulus 1, variables $c,d_{\rm ABL}=b$ in the smooth sums, and coefficient labels
\[
  n_{\rm ABL}=p_0p_1w,\qquad r_{\rm ABL}=p_1 z,\qquad s_{\rm ABL}=p_0.
\]
The corresponding scales are $p_0p_1W,p_1 Z,p_0/2$, all at least 1. The smooth factor in the last three variables can be a compactly supported plateau, equal to one on the label ranges. For $n$ use a smooth lower cutoff below 1 and a smooth upper cutoff beyond $p_0p_1 W$. This gives the logarithmic derivative bounds required in the theorem, including for $n$ near 1. The support condition on the first two variables follows by splitting the majorants in (8) into smooth dyadic pieces.

Because $(p_0,z)=1$, the ABL restriction $(p_1zb,p_0c)=1$ is precisely $(p_0,b)=1$, $(p_1,c)=1$ and $(zb,c)=1$. The phase is
\[
 e_{p_0c}\big(a p_0p_1w\,\overline{p_1zb}\big)
                 = e_c\big(aw\,\overline{zb}\big).
\]
There is no prime of $p_0p_1$ dividing $a$. Thus in the norm of ABL's dilated array at $d\mid a^\infty$, only labels with $d\mid w$ occur, and (9) applies without any loss in $d$. Write $\|\beta_d\|^2=\sum_{z,w}|\beta_{z,dw}|^2$ in this dyad.

Absorbing the auxiliary logarithmic factors, the square of each off-diagonal spectral bound is at most
\[
 X^{o(1)}\left[
 a^{7/32}\sum_{d\mid a^\infty} d^{7/32}
   \left\{C(Z+W/d)(C+ZB)+aWZ\right\}\|\beta_d\|^2
 +\left\{C^2 B\sqrt{Z(Z+W)}+B^2WZ\right\}\|\beta_1\|^2
 \right].                                                         \tag{11}
\]
Here the two small loss exponents of ABL can be chosen after $\delta$. The sum $\sum_{d\mid a^\infty}d^{-25/32}$ is $X^{o(1)}$ by the Euler product over $\ell\mid a$, since $\omega(a)\ll\log X/\log\log X$. In particular large prime powers in the moving numerator require no further assumption.

We have $W=4X^{\delta/10}P R^2 S^3/M$. The four costs in (11) satisfy
\[
 \begin{aligned}
 C(Z+W/d)(C+ZB)&\ll P^2R^2 S^5, &
 aWZ&\ll X^{\delta/10}P^2R^2 S^5,\\
 C^2 B\sqrt{Z(Z+W)}&\ll P^3 R^3 S^4, &
 B^2 WZ&\ll X^{\delta/10}P^3 R^4 S^5/M\ll P^3 R^3 S^4.
 \end{aligned}
\]
For the last inequality use $RS/M\ll X^{-\delta}$. Also $F(HS)^2=X^{\delta/5}P Q R^4 S^6/M^2$. Substitution into (11) and division by $(P^2R^2 S^3)^2$ gives at most
\[
  \frac{X^{3\delta/10+o(1)}}{X^2}
       \left(a^{7/32}PQR^2S^5+P^2 Q R^3 S^4\right)
                         \ll X^{-7\delta/10+o(1)} .
\]
This gives the required power saving in (8), then (7) and the variance. The constants in the mean estimate (3) are uniform in the reduced residue. This proves (2) for each $N$.

## 6. Scope in the four-mark calculation

Use $p=\log_x P$. The order of slots in [four-mark-row (2)](four-mark-row.md) is
\[
               i=\log_x Q,\qquad j=\log_x S,\qquad k=\log_x R .
\]
Up to $O(1/\log x)$, (1) requires strict margins in
\[
 i\le p,\qquad 2p+j+2k\le1,\qquad
 p+i+5j+2k\le57/32,\qquad 2p+i+4j+3k\le2,
\]
and $i+j+k<1-p$. The last constraint is automatic in the application, where $p\le1/3+o(1)$ and the total nominal cap is at most $153/256=0.59765625$.

Take the fixed compact pieces of the sieve argument, with its own geometric slack $\delta_{\rm geom}>0$. Change the third bullet in [four-mark-row §3](four-mark-row.md) by attaching the restoring divisor $e\le x^{\epsilon_0}$ to **slot $i$**. In every geometric packing that slot has capacity $p-\delta_{\rm geom}$. Choose $\epsilon_0$ sufficiently smaller than this slack, and then choose the coarse threshold $w=x^{\xi_0}$ with $\xi_0\ll\epsilon_0$, as before. Take the box widths sufficiently small after fixing $\xi_0$. The strict inequalities survive the extra exponent in $i$ and the dyadic losses. The geometric test with no $i$ term is unchanged. The two remaining slots contain only primes at least $w$, so take $\xi=\xi_0/2$ in (1). Empty slots at 1 are admissible. The restoring divisor is uniquely the part of the first product below $w$ in prime support. Therefore the coefficient on that product remains bounded by the same fixed factorial after the labels have been grouped. The choice of upper or lower restoring weights is fixed within each signed cell. This gives three independent coefficients, as required in (2). For the unmarked level $.49$ use (3) directly, since the entire restored level stays strictly below $1/2$.

Consequently the full factorable range in that calculation is recovered on the indicated support. In particular the caps $v(t)=\min((1+t)/2,57/64-3t/2)$ and $153/256-3t/8$ may be used with fixed losses. The maximum of $v$ is $153/256$ at $25/128$. This states a supremum for these caps. It does not assert a level $153/256$ for arbitrary moduli or arbitrary coefficients on their products. No optimality over other methods is claimed.

With the arithmetic enclosure of [four-mark-row §4](four-mark-row.md) and [its script](four-mark-check.py), the quoted rational upper endpoint is
\[
 \frac{619338375340421851444867}{182633618300000000000000}
           < 3.391153 .
\]
This is the companion calculation's numerical input, not a new independent numerical certification. For a prime interval $J$ in the dyad $P$ and an arbitrary set $E$ on the dyad $M$ with $P^-(m)\ge\exp((\log x)^{1/10})$ and $N-nm\asymp x$, the resulting row bound is
\[
 \sum_{m\in E,\ n\in J\cap\mathbb P}
       1_{\mathbb P}(N-nm)\frac{\log(N-nm)}{\mathfrak S(N)}
 \le 3.391153\,|E|\#(J\cap\mathbb P)+O_A(x(\log x)^{-A}).             \tag{12}
\]
Here $\mathfrak S(N)=2C_2\prod_{\ell\mid N,\ell>2}(\ell-1)/(\ell-2)$ and $C_2=\prod_{\ell>2}(1-1/(\ell-1)^2)$. Equation (12) uses the companion sieve proof and its stated arithmetic. Equations (1)–(11) are independent of both. As a separate fallback with no spectral estimate, (3) alone permits the usual linear upper sieve at $D=x^{1/2-\epsilon}$, cutoff $D^{1/3}$, giving limiting coefficient $2/(1/2-\epsilon)$ and hence the infimum 4. The replacement of the coprime main count by the unrestricted count on these rough rows has total cost $\ll X L^2\exp(-(\log x)^{1/10})$ by summing $1/\varphi(d)$ over multiples of each prime factor.

## 7. Ordered pairs with a common cofactor

Use [jordan-tail §§1, 5–6](../round2/jordan-tail.md) with its notation. In particular $u=\log_x(x/r)$, $\mathcal P_r=(x/(2r),x/r]\cap\mathbb P$, $m_r=\#\mathcal P_r$, $a_{pr}=1_{\mathbb P}(N-pr)\log(N-pr)/\mathfrak S(N)$, $F_r=\sum_{p\in\mathcal P_r}a_{pr}$ and
\[
 A_s(r)=(1-e^{-su})\prod_{\ell\mid r}(1-\ell^{-s/\log x}).
\]
Write $K=3.391153$ assuming (12), and take a fixed $K'>K$. On each fixed interval $\eta<u\le\nu\le.1663$, (12) gives
\[
 \sum_{r:\ P^-(r)\ge\exp((\log x)^{1/10})}(F_r-K'm_r)_+
                                      \ll_{A,\eta,K'} xL^{-A},       \tag{13}
\]
with the interval restriction understood. Indeed split $r$ into multiplicative intervals of ratio $1+L^{-3}$, enlarge the prime interval to the common union and take $E$ to be just the rows exceeding the threshold. The union has $(1+o_\eta(1))m_r$ primes uniformly by the prime number theorem. If it crosses a dyadic boundary split into at most two dyads. All products in the enlarged rectangles still satisfy $N-pr\asymp x$. The fixed gap to $K'$ absorbs the enlargement. Sum the logarithmic errors with increased $A$, as in [prime-row-tail §3](prime-row-tail.md).

For each nonempty row put $E_r=(F_r-K'm_r)_+$. Positivity gives
\[
 \frac{A_s(r)}{m_r}\sum_{p\ne q\in\mathcal P_r}a_{pr}a_{qr}
       \le K' A_s(r)F_r+A_s(r)(F_r/m_r)E_r .
\]
The last term sums to $o(x/L)$ on the rough rows by $A_s\le1$, $F_r/m_r\ll L$ and (13). The discarded rows are negligible for fixed $s$ by [jordan-tail (9)](../round2/jordan-tail.md) and the pointwise two-root sieve there. The short end $0<u\le\eta$ costs $O(s^2\eta)\Pi$ by its (2), with $\Pi=x/(2\log x)$. Thus its conclusion (3) can use $K=3.391153$ when (12) is available. Explicitly, with $V_s=\sum A_s(r)m_r$, $Q_s$ the ordered pair sum above, $M_s(\nu)=s\int_0^\nu(1-e^{-st})\,dt/t$ and $\rho(t)=1/4-t/2$,
\[
 \limsup_{N\to\infty,\ 2\mid N}\frac{Q_s}{V_s}
 \le K\,\frac{s}{M_s(\nu)}\int_0^\nu
          \min\{K,(1-e^{-s\rho(t)})^{-1}\}
          (1-e^{-st})\frac{dt}{t}
 \le K\min\{K,(1-e^{-s\rho(\nu)})^{-1}\}.
\]
Take $x\to\infty$ first, then $K'\downarrow K$ and $\eta\downarrow0$. No uniform row theorem for moving $\eta$ is inferred.

For the actual upper endpoint $\zeta$ in [jordan-first-pairs (1)](../round2/jordan-first-pairs.md), the needed upper excess in units of $\Pi$ over $M_s(\zeta)$ must be below $4\cdot10^{-11}/s$ in the ordinary case, or $8\cdot10^{-11}/s$ with the additional full-layer inputs, along an unbounded sequence of fixed $s$. The displayed upper estimate instead permits excess of order $(K-1)s\log s$ as $s\to\infty$. This is the remaining pair gap. The dispersion estimate controls one prime slope with an arbitrary bounded cofactor coefficient. It gives no signed cancellation for two slopes after the same cofactor has been selected.

### Local evidence identifiers

* K5 extraction SHA-256 cd2a94615bd8ed1779b2bbb10b208291aaae93fc66cc0641f1f3881cec2bded4. The recorded PDF digest is c4c9d7d25e9a7af9dda4399cdb4d043853a1e1954848bb485d623aa358f66d55.
* ABL extraction SHA-256 0e494f9e69db5063943c812bf44ca226780c15526509ca2222921a381734c669. The recorded PDF digest is a7a0a12d7c53f69bf267384c1d72a9078f5bdf0c4f3e5d451743f5964af1a357.
* Iwaniec scan SHA-256 a6a962b15345953fe522160e0323df2bee9b29a93102c9fba2ad2c9b047d70e9.
* [Companion sieve calculation](four-mark-row.md) SHA-256 3ee6bf893cc338bf6d5e7d0654d0161370681e69cfff41d23c9a1e46e48a5148, [arithmetic script](four-mark-check.py) SHA-256 54055809aba6103f659d0842fe606610ff48e6981ab2dc176d836c0d01c246f7.
