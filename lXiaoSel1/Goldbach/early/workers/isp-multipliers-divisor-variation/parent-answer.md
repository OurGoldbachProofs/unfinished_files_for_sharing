## Working runner response: M78 transfer derivation and self-audit

### 1. What the source construction proves formally

Let

\[
h(z)=(1-z^2)^{-1/\nu},\qquad
g(z)=h(z)\pmod {z^d},
\]

where \(g\) is truncated to degree \(<d\). Since \(g-h=O(z^d)\),

\[
g(z)^\nu=h(z)^\nu+O(z^d)=(1-z^2)^{-1}+O(z^d).
\]

Factoring

\[
g(z)=\prod_{i=1}^{d-1}(1-\lambda_i z)
\]

with zero factors padded if necessary, the source slots give

\[
H(z):=(1+z)(1-z)
 \prod_{i=1}^{d-1}(1-\lambda_i z)^\nu
 =(1-z^2)g(z)^\nu
 =1\pmod {z^d}.
\]

The signs are important:

- slot \(u=-1\) gives \(1+z\);
- slot \(u=+1\) gives \(1-z\);
- a zero slot gives the inert factor \(1\).

Thus the source identity is correct in one common formal variable. It uses no information about primes.

For

\[
H(z)=\prod_j(1-u_jz)=\sum_{k\ge 0}(-1)^k e_k(u)z^k,
\]

the congruence is equivalent to

\[
e_k(u)=0\qquad(1\le k<d).
\]

Newton’s identities then give

\[
\sum_j u_j^k=0\qquad(1\le k<d).
\]

These are formal moment cancellations, not cancellations among arithmetic remainders indexed by different divisors.

---

## 2. Cost of the source list versus universal lower bounds

### 2.1 Universal lower bound for any formal list

Any nontrivial complex list satisfying

\[
\prod_j(1-u_jz)=1\pmod {z^d}
\]

must have at least \(d\) nonzero weights. Indeed, with fewer than \(d\) nonzero factors, the product has degree \(<d\), while its leading coefficient is nonzero, contradicting the vanishing of all coefficients in degrees \(1,\ldots,d-1\).

This lower bound is sharp. If \(\zeta\) is a primitive \(d\)-th root of unity and \(0<\rho\le\tau\), then

\[
u_j=\rho\zeta^j,\qquad 0\le j<d,
\]

satisfies

\[
\prod_{j=0}^{d-1}(1-u_jz)=1-\rho^dz^d.
\]

Hence the universal bounds are only:

\[
\#\{j:u_j\ne0\}\ge d,
\]

while

\[
\sum_j|u_j|=d\rho,\qquad
\prod_j(1+|u_j|)=(1+\rho)^d
\]

can be made arbitrarily close to \(0\) and \(1\), respectively. Thus there is no universal positive lower bound on the sum of absolute weights or on the independent-divisor \(\ell^1\) mass. This root-of-unity list is a congruence-list, not the source’s endpoint-containing construction.

### 2.2 Exact source-specific cost

Write

\[
k=\left\lfloor\frac{d-1}{2}\right\rfloor,\qquad
m=2k.
\]

Then

\[
g(z)=\sum_{j=0}^{k}\frac{(1/\nu)_j}{j!}z^{2j}.
\]

Because \(g\) is even:

- if \(d\) is odd, all \(d-1\) source roots \(\lambda_i\) are nonzero;
- if \(d\) is even, one of the \(d-1\) factors is zero.

Thus the number of nonzero source slots is

\[
M_{\rm src}=2+\nu m
=
\begin{cases}
2+\nu(d-1),&d\ \text{odd},\\
2+\nu(d-2),&d\ \text{even}.
\end{cases}
\]

The full source slot count remains

\[
D=\nu(d-1)+2d+1,
\]

with the explicit \(2d-1\) zero slots and any padded zero \(\lambda_i\) copies inert.

For \(m>0\), put

\[
b_k=\frac{(1/\nu)_k}{k!}.
\]

Since the leading coefficient of \(g\) is \(b_k\),

\[
\prod_{i=1}^{m}|\lambda_i|=b_k.
\]

Therefore

\[
\sum_{i=1}^{m}|\lambda_i|
 \ge m b_k^{1/m},
\]

and hence the source construction has the source-specific lower bounds

\[
\sum_j|u_j|
=2+\nu\sum_i|\lambda_i|
\ge 2+\nu m b_k^{1/m}.
\]

With distinct primes assigned to the nonzero slots, the unweighted independent-divisor coefficient mass is exactly

\[
L_{\rm src}
=\prod_j(1+|u_j|)
=4\prod_{i=1}^{m}(1+|\lambda_i|)^\nu.
\]

Jensen’s inequality for \(\log(1+e^x)\) gives

\[
L_{\rm src}
\ge
4\left(1+b_k^{1/m}\right)^{\nu m}.
\]

The source bound \(|\lambda_i|\le\tau\) gives

\[
\sum_j|u_j|\le 2+\nu m\tau,
\qquad
L_{\rm src}\le 4(1+\tau)^{\nu m}.
\]

The coefficient supremum is exactly

\[
\sup_m|c_m|=1,
\]

because the constant coefficient is \(1\), the endpoint weights have modulus \(1\), and all other source weights have modulus at most \(1\).

For a weighted divisor norm,

\[
\sum_{m\mid P}|c_m|m^{-\sigma}
=
(1+l_-^{-\sigma})(1+l_+^{-\sigma})
\prod_i(1+|\lambda_i|l_i^{-\sigma})^\nu.
\]

If all colored primes are at least \(3\), this is at most

\[
4(1+\tau 3^{-\sigma})^{\nu m}.
\]

For \(\sigma>0\), the discarded unweighted tail satisfies

\[
\sum_{\substack{m\mid P\\m>Q}}|c_m|
\le
Q^\sigma\sum_{m\mid P}|c_m|m^{-\sigma}.
\]

There is no finite upper bound on the active product \(P=\prod l_j\) unless the palette is constrained. The minimum product for \(M\) distinct odd primes is the product of the first \(M\) odd primes. To color all active primes below \(Q\), it is necessary that

\[
\pi(Q)-1\ge M.
\]

---

## 3. Transfer to Boolean divisibility variables

Let the nonzero slots have distinct odd prime colors \(l_j\), and put

\[
X_j(n)=1_{l_j\mid n},\qquad X_j^2=X_j.
\]

For distinct colors,

\[
F(n)=\prod_j(1-u_jX_j(n))
=\sum_{S\subseteq J}
(-1)^{|S|}\prod_{j\in S}u_j\,
1_{\prod_{j\in S}l_j\mid n}.
\]

Thus, for squarefree \(m=\prod_{j\in S}l_j\),

\[
c_m=(-1)^{|S|}\prod_{j\in S}u_j.
\]

This is the critical distinction:

- setting every \(X_j=z\) gives the source polynomial
  \[
  \prod_j(1-u_jz);
  \]
- actual divisibility gives
  \[
  X_S=\prod_{j\in S}X_j=1_{l_S\mid n},
  \]
  with a different divisor \(l_S\) for each subset.

Consequently,

\[
\sum_{|S|=k}c_{l_S}=(-1)^ke_k(u)
\]

may vanish, but the individual coefficients do not vanish. The cancellation is across different arithmetic remainders.

The functions \(1_{m\mid n}\), for squarefree divisors \(m\mid P\), are linearly independent. One can realize any Boolean pattern by CRT:

\[
n\equiv
\begin{cases}
0\pmod {l_j},&j\in S,\\
1\pmod {l_j},&j\notin S,
\end{cases}
\qquad n\equiv1\pmod2.
\]

For a fixed finite palette, every such pattern occurs in \([N/2,N-3]\) for all sufficiently large \(N\). Hence no algebraic relation among the distinct divisor indicators can reproduce the common-variable cancellation.

In particular, if \(u_j\ne0\), then

\[
c_{l_j}=-u_j\ne0.
\]

So the transferred function is not identically \(1\), even though its common-variable reduction is \(1\bmod z^d\).

---

## 4. Repeated colors and Boolean idempotence

If a set \(J_r\) of slots is assigned the same Boolean variable \(X_r\), then

\[
\prod_{j\in J_r}(1-u_jX_r)
=
1-w_rX_r,
\]

where

\[
\boxed{\quad w_r=1-\prod_{j\in J_r}(1-u_j).\quad}
\]

This is not the same as replacing \(X_r\) by a nilpotent \(z\). Since \(X_r^k=X_r\), all powers collapse to the first power.

Grouping repeated slots never increases the unweighted \(\ell^1\) expansion mass. Indeed,

\[
1-\prod_{j\in J}(1-u_j)
=
u_{j_1}+(1-u_{j_1})u_{j_2}+\cdots,
\]

so

\[
\left|1-\prod_{j\in J}(1-u_j)\right|
\le
\prod_{j\in J}(1+|u_j|)-1.
\]

Therefore

\[
1+|w_J|\le\prod_{j\in J}(1+|u_j|).
\]

The same is true for the weighted factor with \(l_J^{-\sigma}\in[0,1]\). Grouping can, however, increase the coefficient supremum: many small weights can combine into an effective weight larger than \(1\).

### Real factorized obstruction

Suppose the grouped product is real-valued on all Boolean patterns. By uniqueness of the squarefree-divisor expansion, every effective weight \(w_r\) must be real. If its common-variable polynomial also satisfies

\[
\prod_r(1-w_rz)=1\pmod {z^3},
\]

then

\[
\sum_r w_r=0,\qquad \sum_r w_r^2=0.
\]

For real \(w_r\), the second identity forces every \(w_r=0\). Thus:

\[
\boxed{\text{For }d\ge3,\text{ no nontrivial real-valued factorized Boolean encoding can retain the full source congruence.}}
\]

This does not rule out a real linear expansion such as \(\Re F\); it rules out a product of real Boolean linear factors.

### Conjugate slots

If conjugate weights \(u,\bar u\) are put on the same prime, then

\[
(1-uX)(1-\bar uX)
=
1-(2\Re u-|u|^2)X.
\]

This factor is nonnegative because its two possible values are \(1\) and \(|1-u|^2\). More generally, grouping all slots in a conjugation-closed group gives a nonnegative real factor.

If conjugate slots remain on distinct primes, their terms occur at different divisors and cannot be combined before applying an arithmetic remainder norm.

---

## 5. Exact \(d=3,\tau=1/2,\nu=25\) fixture

The source condition is

\[
\nu\ge d\tau^{-d}=3\cdot 2^3=24.
\]

Choose the allowed perfect square

\[
\nu=25.
\]

Then

\[
g(z)=\operatorname{Trunc}_{<3}(1-z^2)^{-1/25}
=1+\frac{z^2}{25},
\]

so

\[
g(z)=\left(1-\frac{i}{5}z\right)
     \left(1+\frac{i}{5}z\right).
\]

Thus

\[
\lambda_1=\frac{i}{5},\qquad
\lambda_2=-\frac{i}{5},
\]

both of modulus \(1/5\le1/2\).

The slots are:

- one \(-1\);
- \(25\) copies of \(i/5\);
- \(25\) copies of \(-i/5\);
- \(5\) zero slots;
- one \(+1\).

Hence

\[
D=25(2)+7=57,
\]

with \(52\) nonzero active slots. The common-variable polynomial is

\[
H(z)
=(1+z)(1-z)
 \left(1-\frac{i}{5}z\right)^{25}
 \left(1+\frac{i}{5}z\right)^{25}
=(1-z^2)\left(1+\frac{z^2}{25}\right)^{25}.
\]

Therefore

\[
H(z)=1+O(z^4)=1\pmod {z^3}.
\]

The exact power sums are

\[
p_1=-1+1+25\frac{i}{5}+25\frac{-i}{5}=0,
\]

\[
p_2=1+1+25\left(-\frac1{25}\right)
       +25\left(-\frac1{25}\right)=0.
\]

The source symmetry also gives

\[
p_3=0.
\]

For reference,

\[
p_4=1+1+50\frac1{625}=\frac{52}{25},
\]

and Newton’s identity gives

\[
e_4=-\frac{p_4}{4}=-\frac{13}{25},
\]

which agrees with

\[
H(z)=1-\frac{13}{25}z^4+\cdots.
\]

The congruence itself forces \(e_1=e_2=0\), equivalently \(p_1=p_2=0\); \(p_3=0\) is an additional evenness property of this particular source polynomial.

### Distinct-prime coefficient costs

For the \(52\) nonzero slots,

\[
\sum_j|u_j|
=1+1+25\frac15+25\frac15
=12.
\]

The full independent-divisor \(\ell^1\) mass is

\[
\boxed{\quad
L_F=4\left(\frac65\right)^{50}.
\quad}
\]

The first two degreewise absolute sums are:

\[
\sum_j|c_{l_j}|=\sum_j|u_j|=12,
\]

while

\[
\sum_{|S|=2}|c_{l_S}|
=
1+2\cdot 50\cdot\frac15
+\binom{50}{2}\frac1{25}
=1+20+49=70.
\]

But the corresponding signed sums are exactly

\[
\sum_j c_{l_j}=-\sum_j u_j=0,
\]

and

\[
\sum_{|S|=2}c_{l_S}=e_2(u)=0.
\]

This is the cheap falsifier: the elementary-symmetric cancellation is real, but it sums coefficients sitting at different divisors.

### Real part

For distinct primes,

\[
\Re F(n)=\sum_{S}\Re(c_{l_S})1_{l_S\mid n}.
\]

Because the common-variable polynomial has real coefficients,

\[
\sum_{|S|=k}\Re(c_{l_S})=0,\qquad k=1,2.
\]

Thus \(\Re F\) retains the formal common-variable cancellation as a real linear expansion.

Its exact unweighted \(\ell^1\) mass is

\[
\boxed{\quad
L_{\Re F}
=
2\left[\left(\frac65\right)^{50}
+\left(\frac45\right)^{50}\right].
\quad}
\]

Indeed, a subset of the \(i/5\) and \(-i/5\) slots has a real coefficient precisely when the two selected counts have the same parity. The endpoint factor contributes four coefficients of absolute value \(1\).

Its first two degreewise absolute sums are

\[
2,\qquad 50,
\]

rather than \(12,70\). Its coefficient supremum is still \(1\).

However, \(\Re F\) is not a nonnegative minorant. Choose eight distinct \(\lambda=i/5\) colors, let \(n\) be their product, choose the remaining palette so that no other active prime divides \(n\), and set

\[
N=n+3.
\]

Then \(N\) is even, \(N-n=3\) is prime, and

\[
F(n)=\left(1-\frac{i}{5}\right)^8.
\]

Its real part is

\[
\Re\left(1-\frac{i}{5}\right)^8
=
-\frac{3824}{390625}<0.
\]

Thus \(\Re F\) can be negative on a point where the physical measure \(a_n=1\).

### Modulus square

For distinct colors,

\[
|F(n)|^2
=
\prod_j(1-u_jX_j)(1-\bar u_jX_j)
=
\prod_j(1-v_jX_j),
\]

where

\[
v_j=u_j+\bar u_j-|u_j|^2
=2\Re u_j-|u_j|^2.
\]

For the present list:

\[
v(-1)=-3,\qquad v(+1)=1,\qquad
v(\pm i/5)=-\frac1{25}.
\]

Hence

\[
|F|^2
=(1+3X_-)(1-X_+)
 \prod_{j=1}^{50}\left(1+\frac{X_j}{25}\right).
\]

This is real and nonnegative, but its common-variable polynomial has

\[
\sum_jv_j=-3+1-50\frac1{25}=-4,
\]

so the linear cancellation is already lost. Its exact costs are

\[
\sum_j|v_j|=6,
\]

\[
L_{|F|^2}
=8\left(\frac{26}{25}\right)^{50},
\]

and

\[
\sup_m|c_m|=3.
\]

---

## 6. Repeated-color variants in the \(d=3\) fixture

### Natural conjugate pairing

Put the \(-1\) and \(+1\) slots on one prime, so their Boolean product is

\[
(1+X)(1-X)=1-X.
\]

Pair one \(i/5\) slot and one \(-i/5\) slot on each of \(25\) further primes. Then

\[
\left(1-\frac{i}{5}X\right)
\left(1+\frac{i}{5}X\right)
=1+\frac{X}{25}.
\]

Thus

\[
F_{\rm pair}(n)
=(1-X_0)\prod_{k=1}^{25}\left(1+\frac{X_k}{25}\right).
\]

This is a real nonnegative factorized encoding. Its costs are:

\[
M=26,\qquad
\sum|w_r|=1+25\frac1{25}=2,
\]

\[
L=2\left(\frac{26}{25}\right)^{25},
\qquad
\sup|c_m|=1.
\]

Its effective common-variable polynomial is

\[
H_{\rm pair}(z)
=(1-z)\left(1+\frac{z}{25}\right)^{25}.
\]

The linear coefficient cancels:

\[
-1+\frac{25}{25}=0.
\]

But the quadratic coefficient is

\[
\frac{\binom{25}{2}}{25^2}-1
=
\frac{300}{625}-1
=
-\frac{13}{25}.
\]

So grouping preserves the first moment here but not the second. This is exactly the cost of replacing nilpotence by \(X^2=X\).

### All conjugate slots on one prime

Put all \(25\) copies of \(i/5\) and all \(25\) copies of \(-i/5\) on one prime. Their factor is

\[
\left(1-\frac{i}{5}X\right)^{25}
\left(1+\frac{i}{5}X\right)^{25}
=
\left(1+\frac{X}{25}\right)^{25}
=
1+cX,
\]

where

\[
c=\left(\frac{26}{25}\right)^{25}-1>1.
\]

If the two endpoints are grouped on a second prime, then

\[
F=(1-X_0)(1+cX_1).
\]

This is nonnegative and uses only two primes. Its costs are

\[
\sum|w_r|=1+c=\left(\frac{26}{25}\right)^{25},
\]

\[
L=2(1+c)=2\left(\frac{26}{25}\right)^{25},
\]

and

\[
\sup|c_m|=c>1.
\]

Thus fewer coordinates come at the cost of a larger coefficient supremum.

### One-prime encoding

Assign every nonzero source slot to the same prime. Because the list contains the \(+1\) slot,

\[
\prod_j(1-u_j)=0,
\]

and therefore the effective weight is \(1\). Hence

\[
\boxed{\quad F(n)=1-X(n).\quad}
\]

This is an admissible repeated-color encoding with:

\[
M=1,\qquad \sum|w|=1,\qquad L=2,\qquad \sup|c_m|=1.
\]

It is real, nonnegative, and lies in \([0,1]\). It also discards all source moment information. It is the cheapest Boolean collapse, not a transfer of the source cancellation.

---

## 7. Small exact arithmetic fixture

Take

\[
N=1004=2^2\cdot251.
\]

Color:

- the \(-1\) endpoint by \(3\);
- the \(+1\) endpoint by \(5\);
- one \(i/5\) slot by \(7\);
- one \(-i/5\) slot by \(11\);
- the remaining \(48\) nonzero slots by distinct primes \(>1001\).

All these primes are odd and none divides \(1004\). The five zero slots need no colors. Since the remaining primes exceed \(1001\), they divide none of the \(n\)'s below.

The locally relevant factor is

\[
F_{\rm loc}
=(1+X_3)(1-X_5)
 \left(1-\frac{i}{5}X_7\right)
 \left(1+\frac{i}{5}X_{11}\right).
\]

Its nonzero reassembled coefficients include

\[
\begin{aligned}
&c_1=1,\quad c_3=1,\quad c_5=-1,\quad c_{15}=-1,\\
&c_7=-\frac{i}{5},\quad c_{11}=\frac{i}{5},\quad
c_{77}=\frac1{25},\\
&c_{21}=-\frac{i}{5},\quad c_{33}=\frac{i}{5},\quad
c_{35}=\frac{i}{5},\quad c_{55}=-\frac{i}{5},\\
&c_{105}=\frac{i}{5},\quad c_{165}=-\frac{i}{5},\\
&c_{231}=\frac1{25},\quad c_{385}=-\frac1{25},\quad
c_{1155}=-\frac1{25}.
\end{aligned}
\]

The following are actual points of the positive measure:

| \(n\) | factorization | \(N-n\) | active pattern | \(F(n)\) | \(\Re F(n)\) | \(|F(n)|^2\) |
|---:|---:|---:|---|---:|---:|---:|
| 505 | \(5\cdot101\) | 499 prime | \(X_5=1\) | \(0\) | \(0\) | \(0\) |
| 513 | \(3^3\cdot19\) | 491 prime | \(X_3=1\) | \(2\) | \(2\) | \(4\) |
| 721 | \(7\cdot103\) | 283 prime | \(X_7=1\) | \(1-i/5\) | \(1\) | \(26/25\) |
| 517 | \(11\cdot47\) | 487 prime | \(X_{11}=1\) | \(1+i/5\) | \(1\) | \(26/25\) |
| 693 | \(3^2\cdot7\cdot11\) | 311 prime | \(X_3=X_7=X_{11}=1\) | \(52/25\) | \(52/25\) | \(2704/625\) |
| 651 | \(3\cdot7\cdot31\) | 353 prime | \(X_3=X_7=1\) | \(2-2i/5\) | \(2\) | \(104/25\) |
| 541 | prime | 463 prime | no active divisibility | \(1\) | \(1\) | \(1\) |
| 793 | \(13\cdot61\) | 211 prime | no active divisibility | \(1\) | \(1\) | \(1\) |

The last two rows are especially important: at the same \(N\), a palette-rough prime and a palette-rough semiprime both have \(F=1\) and both have \(a_n=1\).

This fixture uses only direct primality checks. It makes no assertion about a value of \(a\).

---

## 8. Remainder norms

Let

\[
A_m=\sum_{m\mid n}a_n=M_m+R_m
\]

and let \(c_m\) be the final coefficient after all repeated-color terms have been combined at the same divisor.

### 8.1 Coordinatewise bounds

If the actual remainders are real and satisfy

\[
|R_m|\le\delta_m,
\]

then the exact supremum over that real box is

\[
\boxed{\quad
\sup_{|R_m|\le\delta_m}
\left|\sum_m c_mR_m\right|
=
\max_{\theta\in[0,2\pi)}
\sum_m\delta_m
\left|\Re(e^{-i\theta}c_m)\right|.
\quad}
\]

Consequently,

\[
\left|\sum_m c_mR_m\right|
\le
\sum_m|c_m|\delta_m.
\]

For real coefficients, this simplifies to the exact expression

\[
\sum_m|c_m|\delta_m.
\]

If one instead allows arbitrary complex disk-valued remainders, the exact bound is \(\sum|c_m|\delta_m\). The distinction matters because the actual \(R_m\) are real.

Independent sign alignment is a model-test supremum. It need not be realizable by the single positive prime sequence \(a_n\).

### 8.2 Aggregate \(\ell^1\) remainder bound

If

\[
\sum_{m\le Q}|R_m|\le E,
\]

then

\[
\boxed{\quad
\left|\sum_{m\le Q}c_mR_m\right|
\le
E\max_{m\le Q}|c_m|.
\quad}
\]

This is exact as a dual-norm statement, even for complex \(c_m\) and real \(R_m\). Therefore the exponential unweighted source mass

\[
4(1+\tau)^{\nu m}
\]

does not by itself rule out a useful estimate under an aggregate Bombieri–Vinogradov-type hypothesis. For the distinct-color source construction, the coefficient supremum is exactly \(1\).

### 8.3 Weighted quadratic dispersion

For positive weights \(\omega_m\), let

\[
\|R\|_{2,\omega}
=
\left(\sum_m\omega_m|R_m|^2\right)^{1/2}.
\]

Then

\[
\boxed{\quad
\left|\sum_mc_mR_m\right|
\le
\left(\sum_m\frac{|c_m|^2}{\omega_m}\right)^{1/2}
\|R\|_{2,\omega}.
\quad}
\]

This is the appropriate dual norm. A correlated covariance model would instead require the quadratic form \(c^*\Sigma c\); no such covariance or cancellation is assumed here.

No genuine bilinear estimate is introduced. In particular, no unsupported cancellation among the \(R_m\)'s is used.

---

## 9. Truncation at \(m\le Q\)

A truncation must include both the discarded remainder and the discarded main term. The exact identity is

\[
\sum_n a_nF(n)
=
\sum_{m\le Q}c_mA_m
+
\sum_{m>Q}c_mA_m,
\]

hence

\[
\sum_n a_nF(n)
=
\sum_{m\le Q}c_mM_m
+
\sum_{m\le Q}c_mR_m
+
\sum_{m>Q}c_m(M_m+R_m).
\]

Thus the tail is not merely \(\sum_{m>Q}c_mR_m\).

Since \(a_n\ge0\) and the interval has length about \(N/2\),

\[
0\le A_m
\le
\#\{n\in[N/2,N-3]:n\ {\rm odd},\ m\mid n\}
\le
\frac{N}{2m}+1.
\]

Therefore a distribution-free tail bound is

\[
\left|\sum_{m>Q}c_mA_m\right|
\le
\sum_{m>Q}|c_m|
\left(\frac{N}{2m}+1\right).
\]

Alternatively, using positivity directly,

\[
\sum_{m>Q}c_mA_m
=
\sum_n a_n
\sum_{\substack{m>Q\\m\mid n}}c_m,
\]

so any pointwise bound on the inner tail transfers directly.

For a fixed finite palette, \(P=\prod l_j\) is fixed. Hence for all sufficiently large choices of \(Q\), one can take \(Q\ge P\), and there is no algebraic truncation tail at all. This does not apply automatically if \(d,\tau,\nu\), or the palette grows with \(N\).

---

## 10. Prime versus semiprime sensitivity

For a fixed finite palette, if \(n\) is not divisible by any colored prime, then every \(X_j(n)=0\), and hence

\[
F(n)=\Re F(n)=|F(n)|^2=1.
\]

In particular:

- for fixed palette and sufficiently large \(N\), every prime \(n\in[N/2,N-3]\) is larger than all palette primes and therefore has \(F(n)=1\);
- if \(n=rq\) with both \(r\) and \(q\) outside the palette, then again \(F(n)=1\).

Thus the finite Boolean palette has no sensitivity to the distinction between a rough prime and a rough semiprime. Near \(a=1\), it can detect semiprimes whose small factor lies in the palette, but not semiprimes with both factors outside it.

The fixture gives an exact finite instance: for \(N=1004\),

\[
541\ \text{is prime},\qquad 793=13\cdot61,
\]

both are palette-rough, both have \(F=1\), and both have prime complements \(463\) and \(211\).

This is an obstruction to a direct finite-palette transfer. It is not a theorem about \(G(a)\), and it does not use or imply any particular numerical threshold for \(a\).

---

## 11. Mandatory self-audit

### Calculated identities

- The source polynomial identity
  \[
  (1-z^2)g(z)^\nu=1\pmod {z^d}
  \]
  is correct.
- The endpoint signs are \(1+z\) and \(1-z\).
- The \(d=3,\nu=25\) factorization is exactly
  \[
  1+\frac{z^2}{25}
  =
  \left(1-\frac{i}{5}z\right)
  \left(1+\frac{i}{5}z\right).
  \]
- The distinct-prime expansion, repeated-color aggregation, \(\Re F\), and \(|F|^2\) expansions are exact.
- The fixture values and prime complements are explicit finite checks.

### Proved lower bounds and impossibilities

- Any nontrivial formal list satisfying the degree-\(d\) cancellation has at least \(d\) nonzero weights.
- There is no positive universal lower bound on \(\sum|u_j|\) or independent-divisor \(\ell^1\) mass.
- The source’s own construction has the stated root-product and Jensen lower bounds.
- Distinct divisor indicators are linearly independent, so common-variable cancellation does not annihilate their individual coefficients.
- For \(d\ge3\), no nontrivial real-valued factorized Boolean product can retain the full common-variable cancellation.
- Repeated coloring obeys \(X^k=X\), not nilpotence.
- A finite palette cannot distinguish palette-rough primes from palette-rough semiprimes.

### Conditional bounds

- The coordinatewise, aggregate-\(\ell^1\), and weighted-quadratic remainder estimates are norm-dual bounds.
- Their suprema allow independent sign choices and are therefore model tests, not automatically properties of the actual prime sequence.
- No Bombieri–Vinogradov estimate, bilinear estimate, or covariance cancellation has been assumed.

### Parameter regimes

- In the fixture, \(d,\tau,\nu\), the palette, and \(N\) are fixed.
- For fixed \(d,\tau,\nu\) and a fixed finite palette, the active product \(P\) is fixed as \(N\to\infty\).
- If \(d,\tau,\nu\), or the palette grows with \(N\), the slot count, prime availability, active product, truncation, and remainder norms must all be re-audited.
- Zero slots are inert and do not require prime colors.
- Repeated-prime configurations must be grouped before taking coefficient norms.

### Final falsifiable conclusion

The source lemma’s moment cancellation is valid in its common nilpotent variable. It does **not** transfer automatically to distinct arithmetic divisibility variables:

1. In the exact \(d=3,\nu=25\) source list, the signed degree-one and degree-two sums vanish, but the absolute distinct-divisor sums are \(12\) and \(70\).
2. \(\Re F\) retains the formal summed cancellation but can be negative on a point where \(a_n=1\).
3. \(|F|^2\) is nonnegative but loses the cancellation immediately.
4. Conjugate same-prime grouping gives a positive real encoding, but the natural grouping cancels only the linear moment and leaves quadratic coefficient \(-13/25\).
5. The one-prime repeated coloring gives the valid positive encoding \(F=1-X\), but discards the source moments entirely.
6. Under an aggregate remainder norm, the source’s coefficient supremum is \(1\), so its exponential unweighted \(\ell^1\) mass alone is not a valid impossibility argument.

This falsifies the specified direct transfer, independently of whether the source ISP theorem is correct. It neither proves nor disproves \(G(a)\), supplies no new admissible value of \(a\), and uses no unsupported parity or prime-distribution input.
