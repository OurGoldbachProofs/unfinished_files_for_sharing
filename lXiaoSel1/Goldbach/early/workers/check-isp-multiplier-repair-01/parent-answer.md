## Decision card

**Reject as a complete constrained audit; retain only the correctly calculated identities.**

**Fatal to any direct algebraic transfer:** the source cancellations occur in one nilpotent variable. With distinct prime colors, Boolean idempotence produces different divisor indicators, so elementary-symmetric cancellation is only a signed sum across different arithmetic remainders. Moreover, \(\Re F\) is not sign-safe, while \(|F|^2\) loses cancellation. This does not rule out a genuinely new arithmetic estimate.

**Repairable mistakes:**  
1. The claimed \(Q^\sigma\)-weighted upper-tail inequality has the wrong direction; negative moments control the low range, not the upper tail.  
2. Every repeated-\(\lambda_i\) copy needs its own prime label in the exact weighted norm.  
3. The endpoint-free root-of-unity example does not answer the required endpoint-constrained problem; the forced second power sum supplies positive lower bounds for \(d\ge3\).  
4. Weighted grouping is not monotone.  
5. Palette counts must exclude primes dividing \(N\), and a fixed palette is not valid for every \(N\).

The unweighted \(d=3\) costs, aggregate-\(\ell^1\)/coefficient-sup duality, and finite fixture survive after checking. No usable arithmetic improvement or new \(a\) is obtained. No external source or tool verification was performed.

## Corrected theorem/norm table

### 1. Formal cancellation versus Boolean expansion

Treating the supplied source data as input,

\[
g(z)=\operatorname{tr}_{<d}(1-z^2)^{-1/\nu},\qquad
H(z)=(1-z^2)g(z)^\nu=1\pmod{z^d}.
\]

If \(H(z)=\prod_j(1-u_jz)\), this is equivalent to

\[
e_k(u)=0\quad(1\le k<d),
\]

and Newton’s identities give

\[
p_k(u):=\sum_j u_j^k=0\quad(1\le k<d).
\]

This is an identity in one common nilpotent variable.

For distinct odd prime colors \(l_j\nmid N\), let \(X_j=1_{l_j\mid n}\), so \(X_j^2=X_j\). Then

\[
F(n)=\prod_j(1-u_jX_j)
=\sum_{S\subseteq J}c_{l_S}1_{l_S\mid n},
\qquad
l_S=\prod_{j\in S}l_j,
\]

where

\[
c_{l_S}=(-1)^{|S|}\prod_{j\in S}u_j.
\]

Thus

\[
\sum_{|S|=k}c_{l_S}=(-1)^ke_k(u),
\]

but the absolute coefficients generally do not vanish. The functions \(1_{l_S\mid n}\) have distinct squarefree-divisor indices.

For \(P=\prod_jl_j\), the exact distinct-color weighted norm is

\[
W_\sigma:=\sum_{m\mid P}|c_m|m^{-\sigma}
=\prod_j(1+|u_j|l_j^{-\sigma}).
\]

In particular, if the nonzero source roots are \(\lambda_1,\ldots,\lambda_m\), each of their \(\nu\) copies must have a separate prime:

\[
W_{\sigma,\mathrm{src}}
=(1+l_-^{-\sigma})(1+l_+^{-\sigma})
\prod_{i=1}^{m}\prod_{s=1}^{\nu}
\left(1+|\lambda_i|l_{i,s}^{-\sigma}\right).
\]

The expression \(\prod_i(1+|\lambda_i|l_i^{-\sigma})^\nu\) is valid only if all copies of \(\lambda_i\) share the same prime. Conversely, the unweighted formula

\[
L_{\mathrm{src}}=4\prod_{i=1}^{m}(1+|\lambda_i|)^\nu
\]

is valid because unweighted factors do not depend on the prime labels. If all colors are at least \(3\),

\[
W_{\sigma,\mathrm{src}}
\le (1+3^{-\sigma})^2(1+\tau3^{-\sigma})^{\nu m}.
\]

Let \(\ell_{N,1}<\ell_{N,2}<\cdots\) be the odd primes not dividing \(N\). For \(M\) distinct active colors,

\[
P\ge\prod_{r=1}^{M}\ell_{N,r}.
\]

If all colors are at most \(Q\), the necessary count is

\[
M\le \pi(Q)-1-\omega_{\rm odd}(N;Q),
\]

where \(\omega_{\rm odd}(N;Q)\) counts distinct odd prime divisors of \(N\) not exceeding \(Q\).

### 2. Correct tail inequalities

For \(\sigma>0\), negative moments give only the low-range estimate

\[
\sum_{m\le Q}|c_m|
\le Q^\sigma\sum_m|c_m|m^{-\sigma}.
\]

For \(m>Q\), \(m^{-\sigma}<Q^{-\sigma}\), so they do not supply the claimed upper-tail bound. Valid alternatives are

\[
\sum_{m>Q}|c_m|
\le Q^{-s}\sum_m|c_m|m^s
=Q^{-s}\prod_j(1+|u_j|l_j^s),\qquad s>0,
\]

or, using finite support,

\[
\sum_{m>Q}|c_m|\le P^\sigma W_\sigma.
\]

If \(Q\ge P\), the tail is exactly zero.

### 3. Endpoint-constrained lower bounds

Assume the list contains \(-1,+1\), and every other weight has modulus at most \(\tau\).

- \(d=1\): there is no moment condition. The endpoint list gives active count \(2\), weight sum \(2\), distinct-color coefficient mass \(4\), and coefficient sup \(1\).
- \(d=2\): only \(p_1=0\) is required, and the endpoints already satisfy it. The same lower bounds hold.
- \(d\ge3\): \(p_1=p_2=0\). The endpoints contribute \(0\) to \(p_1\) and \(2\) to \(p_2\), so the interior weights \(I\) satisfy
  \[
  \sum_{j\in I}u_j^2=-2.
  \]
  Hence
  \[
  2\le\sum_{j\in I}|u_j|^2
  \le\tau^2\#I,\qquad
  2\le\tau\sum_{j\in I}|u_j|.
  \]
  Therefore
  \[
  \#I\ge\left\lceil\frac2{\tau^2}\right\rceil,\qquad
  \#\{j:u_j\ne0\}\ge2+\left\lceil\frac2{\tau^2}\right\rceil,
  \]
  \[
  \sum_j|u_j|\ge2+\frac2\tau.
  \]

For distinct colors,

\[
L=4\prod_{j\in I}(1+|u_j|).
\]

Writing

\[
q=\left\lfloor\frac2{\tau^2}\right\rfloor,\qquad
r=\frac2\tau-q\tau,
\]

concentration of masses \(0\le t_j\le\tau\) minimizes the product, giving

\[
L\ge4(1+\tau)^q(1+r).
\]

These are necessary bounds; higher moments may strengthen them for \(d>3\). They are sharp for \(d=3,\tau=1/2\): use

\[
-1,\quad +1,\quad
4\text{ copies of }i/2,\quad
4\text{ copies of }-i/2.
\]

Then

\[
H(z)=(1-z^2)\left(1+\frac{z^2}{4}\right)^4
=1\pmod{z^3},
\]

with active count \(10\), weight sum \(6\), and distinct-color mass \(4(3/2)^8\). This is endpoint-permissible but is not the supplied source construction.

### 4. Cost of the supplied source construction

Let

\[
k=\left\lfloor\frac{d-1}{2}\right\rfloor,\qquad m=2k,\qquad
b_k=\frac{(1/\nu)_k}{k!}.
\]

The polynomial \(g\) has degree \(m\). Thus it has \(m\) nonzero roots; when \(d\) is even, one of the \(d-1\) factors is a padded zero. The active source slots number

\[
M_{\rm src}=2+\nu m.
\]

For \(m>0\), the leading coefficient gives

\[
\prod_{i=1}^{m}|\lambda_i|=b_k.
\]

AM–GM and Jensen therefore yield

\[
\sum_j|u_j|
\ge2+\nu m b_k^{1/m},
\]

and

\[
L_{\rm src}
=4\prod_{i=1}^{m}(1+|\lambda_i|)^\nu
\ge4(1+b_k^{1/m})^{\nu m}.
\]

These are lower bounds for this particular construction, not for every endpoint list. Its distinct-color coefficient sup is exactly \(1\).

### 5. Exact source \(d=3,\tau=1/2,\nu=25\)

Here

\[
g(z)=1+\frac{z^2}{25}
=\left(1-\frac{i}{5}z\right)\left(1+\frac{i}{5}z\right),
\]

so the list is

\[
-1,\quad +1,\quad
25(i/5),\quad25(-i/5),
\]

with five explicit zero slots. Thus \(D=57\), \(M=52\), and

\[
H(z)=(1-z^2)\left(1+\frac{z^2}{25}\right)^{25}
=1-\frac{13}{25}z^4+\cdots.
\]

The forced sums are

\[
p_1=0,\qquad p_2=2-50/25=0,
\]

while \(p_4=52/25\). The exact costs are

\[
\sum_j|u_j|=12,\qquad
L_F=4\left(\frac65\right)^{50},\qquad
\sup_m|c_m|=1.
\]

The signed degree-one and degree-two sums vanish, but their absolute sums are

\[
12,\qquad
1+2\cdot50\cdot\frac15+\binom{50}{2}\frac1{25}=70.
\]

For distinct primes,

\[
L_{\Re F}
=2\left[\left(\frac65\right)^{50}
+\left(\frac45\right)^{50}\right],
\qquad \sup|\Re c_m|=1.
\]

It is not a minorant: choose eight \(i/5\)-colored primes dividing an odd squarefree \(n\), no other active color dividing \(n\), and choose the palette to avoid divisors of \(N=n+3\). Then \(N-n=3\) is prime and

\[
\Re F(n)=\Re(1-i/5)^8=-\frac{3824}{390625}<0.
\]

Also,

\[
|F|^2=(1+3X_-)(1-X_+)
\prod_{j=1}^{50}\left(1+\frac{X_j}{25}\right),
\]

so

\[
\sum_jv_j=-4,\qquad
L_{|F|^2}=8\left(\frac{26}{25}\right)^{50},\qquad
\sup|c_m|=3.
\]

Thus nonnegativity is retained, but the linear cancellation is not.

### 6. Repeated and conjugate colors

If slots \(J_r\) share one prime color \(X_r\), then exactly

\[
\prod_{j\in J_r}(1-u_jX_r)=1-w_rX_r,
\qquad
w_r=1-\prod_{j\in J_r}(1-u_j).
\]

Hence the final norms are

\[
L=\prod_r(1+|w_r|),\qquad
W_\sigma=\prod_r(1+|w_r|l_r^{-\sigma}).
\]

The unweighted inequality

\[
1+|w_r|\le\prod_{j\in J_r}(1+|u_j|)
\]

is valid. Weighted monotonicity is false: for \(u_1=u_2=-1/2\) and \(l^{-\sigma}=1/10\),

\[
1+\frac{|w|}{10}=\frac98
>
\left(1+\frac1{20}\right)^2.
\]

A conjugation-closed group gives a real factor; under the source modulus restrictions it is nonnegative. If the effective factorized function is real on every Boolean pattern, all effective weights are real. If its effective common-variable polynomial is \(1\bmod z^3\), then \(p_1=p_2=0\), and realness forces every \(w_r=0\). Thus no nontrivial real effective factorization retains that congruence.

For the \(d=3\) source list, pairing conjugates on the same prime gives

\[
F_{\rm pair}=(1-X_0)\prod_{r=1}^{25}\left(1+\frac{X_r}{25}\right),
\]

with effective polynomial

\[
(1-z)\left(1+\frac z{25}\right)^{25}
=1-\frac{13}{25}z^2+\cdots,
\]

and mass \(2(26/25)^{25}\). It is nonnegative but can exceed \(1\). Putting all source slots on one prime gives the valid positive encoding

\[
F=1-X,
\]

with one effective coordinate, mass \(2\), and sup \(1\), but no surviving source moments.

### 7. Exact positive-measure fixture

Take \(N=1004=2^2\cdot251\). Color \(-1,+1,i/5,-i/5\) by \(3,5,7,11\), respectively, and the remaining 48 active slots by distinct primes \(>1001\). All colors are odd, do not divide \(N\), and the latter divide no \(n\le1001\). Locally,

\[
F=(1+X_3)(1-X_5)(1-iX_7/5)(1+iX_{11}/5),
\]

with, for example,

\[
c_3=1,\ c_5=-1,\ c_7=-i/5,\ c_{11}=i/5,\ 
c_{77}=1/25,\ c_{231}=1/25,\ c_{1155}=-1/25.
\]

All rows below have prime \(N-n\):

| \(n\) | active colors | \(N-n\) | \(F(n)\) | \(|F(n)|^2\) |
|---:|---|---:|---:|---:|
| \(505=5\cdot101\) | \(5\) | \(499\) | \(0\) | \(0\) |
| \(513=3^3\cdot19\) | \(3\) | \(491\) | \(2\) | \(4\) |
| \(721=7\cdot103\) | \(7\) | \(283\) | \(1-i/5\) | \(26/25\) |
| \(693=3^2\cdot7\cdot11\) | \(3,7,11\) | \(311\) | \(52/25\) | \(2704/625\) |
| \(541\) prime | none | \(463\) | \(1\) | \(1\) |
| \(793=13\cdot61\) | none | \(211\) | \(1\) | \(1\) |

The last two rows show no fixed-palette sensitivity between a palette-rough prime and a palette-rough semiprime.

### 8. Remainder norms and truncation

Let \(A_m=\sum_{m\mid n}a_n=M_m+R_m\), with the actual real weights \(a_n=1_{N-n\ \mathrm{prime}}\).

- Coordinatewise, if \(|R_m|\le\delta_m\), then for real remainders
  \[
  \sup\left|\sum c_mR_m\right|
  =\max_\theta\sum_m\delta_m
  \left|\Re(e^{-i\theta}c_m)\right|
  \le\sum_m|c_m|\delta_m.
  \]
- If \(\sum_{m\le Q}|R_m|\le E\), then
  \[
  \left|\sum_{m\le Q}c_mR_m\right|
  \le E\max_{m\le Q}|c_m|.
  \]
  This is exact dual-norm behavior. Hence the exponential unweighted \(L\) does not itself rule out an aggregate Bombieri–Vinogradov estimate.
- For positive \(\omega_m\),
  \[
  \left|\sum c_mR_m\right|
  \le
  \left(\sum\frac{|c_m|^2}{\omega_m}\right)^{1/2}
  \left(\sum\omega_m|R_m|^2\right)^{1/2}.
  \]

Exact truncation includes both main and remainder tails:

\[
\sum_n a_nF(n)
=\sum_{m\le Q}c_mM_m+\sum_{m\le Q}c_mR_m
+\sum_{m>Q}c_m(M_m+R_m).
\]

Also,

\[
0\le A_m\le \frac{N}{2m}+1.
\]

These are conditional norm estimates, not prime-distribution results; no bilinear or covariance cancellation is assumed.

### Self-audit

The formal identities, Boolean expansions, endpoint bounds, source-specific bounds, repeated-color formulas, and finite arithmetic were checked algebraically. The source paper itself was not externally verified. The fixture uses only the specified positive prime-complement measure; it says nothing about \(B_a\). A fixed palette must either depend on \(N\) or be used only for \(N\) avoiding its primes. If \(d,\tau,\nu\), the palette, or \(Q\) grows, all product and tail conclusions must be re-evaluated. No new value of \(a\), general parity obstruction, or usable arithmetic improvement is claimed.
