## English derivation

### 1. Exact least-prime-factor identity

Let

\[
P(z)=\prod_{\substack{\ell<z\\ \ell\ {\rm prime}}}\ell .
\]

For every positive integer path product \(M\), interval \(J\), and \(z<y\),

\[
\boxed{
S(M,y;J)
=
S(M,z;J)
-
\sum_{\substack{z\le \ell<y\\ \ell\ {\rm prime}}}
S(M\ell,\ell;J).
}
\tag{1}
\]

Indeed, for a term counted by \(S(M,z;J)\), put \(k=n/M\). If \(k=1\), it has no least prime factor and is never subtracted. If \(k>1\), let \(\ell\) be its least prime factor. It is removed before \(y\) exactly when \(z\le \ell<y\), and then

\[
\frac{n}{M\ell}
\]

has no prime factor below \(\ell\), so the term belongs to \(S(M\ell,\ell;J)\). The least prime factor is unique, so the subtracted sets are disjoint.

No condition \((\ell,M)=1\) is used. If \(\ell\mid M\), then \(M\ell\mid n\) means that \(n\) contains one more factor \(\ell\) than \(M\) already records. This is precisely the repeated-factor branch. For example, the repeated factor \(3\) in \(27=3^3\) follows the path

\[
S(3,3)\longrightarrow S(9,3)\longrightarrow S(27,3).
\]

Unit leaves also cause no problem: \(n=M\) remains in every \(S(M,y;J)\).

The same classification gives the exact progression expansion

\[
\boxed{
S(M,z;J)
=
\sum_{d\mid P(z)}\mu(d)\,A_{Md}(J).
}
\tag{2}
\]

This remains true when \(d\) and \(M\) share primes. Thus squareful moduli such as \(Mp\), with \(p\mid M\), are mandatory; they are not errors or duplicate squarefree divisors.

---

### 2. Moduli sharing primes with \(N\)

Let \(g=(m,N)\). If \(m\mid n\) and \(a_n=1\), then \(p=N-n\) is prime and

\[
g\mid N,\qquad g\mid n,
\]

so \(g\mid p\). Hence either \(g=1\), or \(g=p\) is an odd prime and \(n=N-p\). The prime \(2\) gives \(n=N-2\), which is even and therefore outside \(S_N\).

Thus the exact exceptional contribution to \(A_m(J)\) is

\[
\xi_m(J)=
\begin{cases}
1,&(m,N)=p\text{ is an odd prime},\quad
m\mid N-p,\quad N-p\in S_N\cap J,\\
0,&\text{otherwise}.
\end{cases}
\tag{3}
\]

If all non-coprime progressions are discarded, the corresponding correction to a sieve node is exactly

\[
X(M,z;J)=
\sum_{\substack{p\mid N\\p\text{ odd prime}}}
\mathbf 1_{\{N-p\in S_N\cap J\}}
\mathbf 1_{\{M\mid N-p\}}
\mathbf 1_{\{((N-p)/M,P(z))=1\}}.
\tag{4}
\]

For the positive, disjoint terminal leaves used below, each \(n=N-p\) can occur in at most one leaf. Hence the total discarded exception is at most

\[
\omega_{\rm odd}(N),
\tag{5}
\]

and can instead be retained exactly by (3).

---

### 3. An explicit real arithmetic approximation

For an interval \(J\), define

\[
\mathcal I(J)
=
\int_{3}^{N/2}
\frac{\mathbf 1_{\{N-t\in J\}}}{\log t}\,dt .
\]

This is the prime-number-theorem mass for the corresponding interval of \(p=N-n\).

A concrete progression model is

\[
\widehat A_m(J)=
\begin{cases}
0,&m>U:=N-3,\\
0,&2\mid m,\\
\xi_m(J),&(m,N)>1,\\
\dfrac{\mathcal I(J)}{\varphi(m)},&(m,N)=1.
\end{cases}
\tag{6}
\]

For \((m,N)=1\), the progression is \(p\equiv N\pmod m\). Because \(m\) is then odd, the odd-prime restriction is automatic apart from the excluded prime \(2\).

Define

\[
\widehat S(M,z;J)
=
\sum_{d\mid P(z)}\mu(d)\widehat A_{Md}(J),
\tag{7}
\]

and

\[
e_m(J)=A_m(J)-\widehat A_m(J),\qquad
E(M,z;J)=S(M,z;J)-\widehat S(M,z;J).
\]

Then

\[
\boxed{
E(M,z;J)
=
\sum_{d\mid P(z)}\mu(d)e_{Md}(J)
}
\tag{8}
\]

and, because both the physical and modeled quantities obey (1),

\[
\boxed{
E(M,y;J)
=
E(M,z;J)
-
\sum_{z\le\ell<y}
E(M\ell,\ell;J).
}
\tag{9}
\]

The arithmetic local factors must not be factorized as though \((M,d)=1\). If \(p\nmid M\),

\[
\frac{\varphi(M)}{\varphi(Mp)}=\frac1{p-1},
\]

whereas if \(p\mid M\),

\[
\frac{\varphi(M)}{\varphi(Mp)}=\frac1p.
\]

This is the relevant repeated-prime Buchstab arithmetic.

---

### 4. A concrete physical lower approximation to \(Y_a(N)\)

Put \(U=N-3\), and fix a constant \(\kappa>0\). Let

\[
z_0=(1+\kappa)\sqrt U.
\]

Then \(S(1,z_0;S_N)\) counts exactly the weighted prime \(n\)'s: no composite \(n\le U\) can survive, and \(1\notin S_N\).

For \(a>1\), let \(\mathcal R\) be a selected set of odd primes \(r<z_0\); the default choice can be all such primes. Define

\[
y_r=
\max\left\{r,(1+\kappa)\sqrt{\frac Ur}\right\},
\tag{10}
\]

and

\[
J_r=
S_N\cap
\left[r^{a/(a-1)},U\right].
\tag{11}
\]

If \(a=u/v\in(1,2]\) is rational in lowest terms, use the exact integer comparisons

\[
r\le q^{a-1}
\iff
r^v\le q^{u-v},
\]

and

\[
n=rq\ge r^{a/(a-1)}
\iff
n^{u-v}\ge r^u.
\tag{12}
\]

No floating-point logarithms are needed.

Now define

\[
\boxed{
L_a(N)
=
S(1,z_0;S_N)
+
\sum_{r\in\mathcal R}S(r,y_r;J_r).
}
\tag{13}
\]

This is a genuine lower approximation:

- In \(S(r,y_r;J_r)\), \(k=n/r\le U/r\) has no prime factor below \(y_r>\sqrt{U/r}\). Thus \(k\) is prime or \(1\).
- The interval \(J_r\) excludes \(n=r\), because \(r^{a/(a-1)}>r\).
- Hence \(n=rq\) with \(q\) prime and \(q\ge y_r\ge r\).
- The interval enforces \(r\le q^{a-1}\).
- Different \(r\)-leaves are disjoint because the smaller prime factor is unique.
- The prime leaf is disjoint from all ratio branches.

Therefore

\[
0\le L_a(N)\le Y_a(N).
\tag{14}
\]

For \(a=1\), the sum over \(r\) is omitted, leaving only the prime leaf.

The corresponding explicit real approximation is

\[
\widehat L_a(N)
=
\widehat S(1,z_0;S_N)
+
\sum_{r\in\mathcal R}\widehat S(r,y_r;J_r),
\tag{15}
\]

and the exact root error is

\[
\boxed{
\begin{aligned}
\mathcal E_a(N)
&=L_a(N)-\widehat L_a(N)\\
&=
\sum_{d\mid P(z_0)}
\mu(d)e_d(S_N)
+
\sum_{r\in\mathcal R}
\sum_{d\mid P(y_r)}
\mu(d)e_{rd}(J_r).
\end{aligned}
}
\tag{16}
\]

Consequently,

\[
Y_a(N)\ge \widehat L_a(N)+\mathcal E_a(N).
\tag{17}
\]

A one-sided estimate

\[
\mathcal E_a(N)\ge -\Delta_N
\]

would give the certified lower bound

\[
\boxed{
Y_a(N)\ge \widehat L_a(N)-\Delta_N.
}
\tag{18}
\]

An absolute estimate \(|\mathcal E_a(N)|\le B_N\) gives the same formula with \(\Delta_N=B_N\).

---

### 5. Why the source's disjoint-fiber maximum does not transport

In the source mechanism, the two operators live on orthogonal direct-sum blocks, so the norm of their direct sum is the maximum of the two norms. That is an operator-norm statement.

Here the underlying \(n\)-sets are disjoint, but the root output is the scalar sum

\[
L_a(N)=\sum_t S_t.
\]

Even if two groups of leaves could be called “fibers,” their scalar errors enter as

\[
E_{\rm root}=E^-+E^+,
\]

not as an orthogonal direct-sum output. Thus

\[
|E^-+E^+|
\le |E^-|+|E^+|,
\]

and equal positive errors give the sum, not the maximum. The source recurrence

\[
\rho_j\le \rho_{j-1}+\gamma_j
\]

therefore has no automatic scalar analogue. The corresponding tree bound is instead

\[
|E(M,y;J)|
\le
|E(M,z;J)|
+
\sum_{z\le\ell<y}|E(M\ell,\ell;J)|.
\tag{19}
\]

Disjointness prevents double-counting physical \(n\)'s; it does not make progression errors independent or orthogonal.

---

### 6. The three error budgets

#### A. Absolute leaf errors

Suppose the positive terminal leaves \(t\) satisfy

\[
|E_t|\le \rho_t.
\]

Then

\[
|\mathcal E_a(N)|
\le
\sum_t\rho_t.
\tag{20}
\]

If there are \(T\) leaves and all \(\rho_t\le\rho\), the worst-case bound is \(T\rho\), not \(\rho\) or \(\rho/2\).

This bound is sharp as a matter of information. Abstractly, all leaf errors may be chosen with the same sign. More importantly, a coherent nonnegative perturbation can realize that alignment; this is shown explicitly below.

#### B. Errors normalized by genuinely known masses

Suppose one has an additional estimate

\[
|E_t|\le \rho_t \mathfrak M_t,
\tag{21}
\]

where \(\mathfrak M_t\) is a positive, genuinely computable scale, for example a proved positive value of \(\widehat S_t\). Then

\[
|\mathcal E_a(N)|
\le
\sum_t\rho_t\mathfrak M_t.
\tag{22}
\]

Again, no maximum appears.

The actual physical mass \(S_t\) is not known a priori. If \(\mathfrak M_t=0\), a relative estimate gives no information at all. A zero-mass leaf may be nonempty as an unweighted set, so a nonnegative perturbation can make it positive. Thus replacing \(\mathfrak M_t\) by an unknown local count, or by a guessed local main term, is not a valid error normalization.

#### C. Mixed or correlated progression errors

The actual error is not a vector of independent leaf errors. It is the signed linear functional (16) of the same progression errors. Partition the endpoints of all intervals \(J_r\) into disjoint atomic intervals \(I\). By additivity of \(A_m\), the root error can be written

\[
\mathcal E_a(N)
=
\sum_{m,I} C_{m,I}e_m(I),
\tag{23}
\]

where

\[
C_{m,I}
=
\sum_t
\sum_{\substack{d\mid P(z_t)\\M_td=m}}
\mu(d)\mathbf 1_{\{I\subseteq J_t\}}.
\tag{24}
\]

Equal moduli must have their coefficients added before taking absolute values. This accounts for:

- different paths reaching the same \(m\);
- repeated-prime squareful moduli;
- nested or overlapping intervals;
- exact cancellations between positive and negative Möbius coefficients.

Given pointwise bounds \(|e_m(I)|\le \eta_{m,I}\), the information-only bound is

\[
|\mathcal E_a(N)|
\le
\sum_{m,I}|C_{m,I}|\eta_{m,I}.
\tag{25}
\]

If instead

\[
\sum_{m\le Q}\sup_I|e_m(I)|\le B_Q,
\]

then

\[
|\mathcal E_a(N)|
\le
B_Q\max_{m,I}|C_{m,I}|
\]

is available, but it still does not produce the source's two-block maximum. An \(\ell^2\) or variance estimate gives

\[
|\mathcal E_a(N)|
\le
V^{1/2}
\left(\sum_{m,I}|C_{m,I}|^2\right)^{1/2}.
\tag{26}
\]

Any real gain must come from proved cancellation or covariance in the actual \(e_m\), not from disjointness of the physical leaf sets.

---

### 7. Coherent aligned-error example

The following is a coherent, nonnegative synthetic example, not an arbitrary assignment of signs to progression errors.

Take the small exact tree below with \(N=30\), and choose the \(a=2\) lower approximation

\[
L_2=S(1,11;J_0)+S(5,5;J_5),
\]

where

\[
J_0=S_{30},\qquad J_5=S_{30}\cap[25,27].
\]

It will be checked below that \(L_2=4\).

Fix the approximation at the original physical data, and replace the nonnegative weight by

\[
a'_n=a_n+\frac{\varepsilon}{2}\mathbf 1_{\{n=17\}}
                 +\frac{\varepsilon}{2}\mathbf 1_{\{n=25\}}.
\]

Thus every progression changes coherently:

\[
e_m(J)=
\frac{\varepsilon}{2}
\mathbf 1_{\{17\in J,\ m\mid17\}}
+
\frac{\varepsilon}{2}
\mathbf 1_{\{25\in J,\ m\mid25\}}.
\tag{27}
\]

In particular, uniformly over every interval \(J\),

\[
|e_1(J)|\le\varepsilon,\qquad
|e_5(J)|,|e_{17}(J)|,|e_{25}(J)|\le\frac{\varepsilon}{2}.
\tag{28}
\]

But the two disjoint positive leaves have errors

\[
E(1,11;J_0)=\frac{\varepsilon}{2},
\qquad
E(5,5;J_5)=\frac{\varepsilon}{2}.
\]

The \(n=25\) perturbation cancels from \(S(1,11)\) through the terms \(A_1-A_5\), and remains in \(S(5,5)\) through \(A_5\). Hence

\[
\mathcal E_2=\varepsilon
=
E(1,11;J_0)+E(5,5;J_5),
\tag{29}
\]

not \(\max\{\varepsilon/2,\varepsilon/2\}\).

This example is uniform over \(J\), uses one nonnegative weight, and respects all nesting relations among the \(A_m\). It is synthetic because it is not the actual shifted-prime indicator. It proves that no argument using only progression error magnitudes, linearity, and nonnegativity can replace the sum by a maximum.

By contrast, choosing

\[
e_{m,I}=\eta_{m,I}\operatorname{sgn}(C_{m,I})
\]

would attain the coefficientwise worst case, but generally violates the additive and nesting relations of actual progression counts. That is the independently chosen, nonphysical error example.

The approximation in this example is fixed before the perturbation; the perturbation is selected after the finite tree is known. That is the appropriate adversarial test for an implication based only on error bounds. It is not evidence that the actual prime sequence has such aligned errors.

A zero-mass warning is also immediate: \(S(15,5;J_0)=0\) in the original data, but adding a nonnegative weight at \(n=15\) makes it positive. Thus a zero main or zero physical mass cannot support a relative-error normalization without an additional arithmetic theorem.

---

### 8. Exact algebraic check with \(N=30\)

This is an algebraic exact check, not a code execution.

Here

\[
S_{30}=\{15,17,19,21,23,25,27\},
\]

and

\[
\begin{array}{c|rrrrrrr}
n&15&17&19&21&23&25&27\\ \hline
N-n&15&13&11&9&7&5&3\\
a_n&0&1&1&0&1&1&1
\end{array}
\]

The factor paths are

\[
15=3\cdot5,\quad
17,19,23\text{ prime},\quad
21=3\cdot7,\quad
25=5^2,\quad
27=3^3.
\]

Let \(J_0=S_{30}\). The root is \(S(1,3;J_0)\), since the only prime below \(3\) is \(2\), and all \(n\) are odd. Expanding all branches through the cutoffs \(3,5,7,11\) gives

\[
\begin{aligned}
S(1,3)
={}&S(1,11)+S(3,3)+S(5,5)+S(7,7),\\
S(3,3)
={}&S(3,5)+S(9,3),\\
S(3,5)
={}&S(3,7)+S(15,5),\\
S(3,7)
={}&S(3,11)+S(21,7),\\
S(9,3)
={}&S(9,5)+S(27,3),\\
S(5,5)
={}&S(5,7)+S(25,5).
\end{aligned}
\tag{30}
\]

No prime branch index is omitted. The \(2\)-branch is empty. Therefore the complete terminal reconstruction is

\[
\begin{aligned}
S(1,3;J_0)
={}&S(1,11)+S(3,11)+S(21,7)+S(15,5)\\
&+S(9,5)+S(27,3)+S(5,7)+S(25,5)+S(7,7).
\end{aligned}
\tag{31}
\]

The exact terminal values are

\[
\begin{array}{c|rrrrrrrrr}
\text{leaf}
&S(1,11)&S(3,11)&S(21,7)&S(15,5)&S(9,5)&S(27,3)&S(5,7)&S(25,5)&S(7,7)\\ \hline
\text{value}
&3&0&0&0&0&1&0&1&0
\end{array}
\]

so

\[
S(1,3;J_0)=3+1+1=5.
\tag{32}
\]

The non-coprime exceptions are essential:

\[
A_3=A_9=A_{27}=1
\]

from \(p=3\), \(n=27\), and

\[
A_5=A_{25}=1
\]

from \(p=5\), \(n=25\). These are exactly the fixed-prime exceptions described by (3).

There are also explicit same-modulus cancellations in (31):

- \(A_9\) occurs with coefficient \(-1\) in \(S(3,11)\) and \(+1\) in \(S(9,5)\).
- \(A_{15}\) occurs with coefficients
  \[
  +1\quad\text{in }S(1,11),\qquad
  -1\quad\text{in }S(3,11),\qquad
  +1\quad\text{in }S(15,5),\qquad
  -1\quad\text{in }S(5,7),
  \]
  whose sum is zero.

These are not optional algebraic conveniences; they encode repeated factors and prevent \(15\) from being assigned simultaneously to the least-factor-\(3\) and least-factor-\(5\) branches.

For the physical payoff,

\[
Y_2(30)=3+1=4,
\]

with the prime leaf contributing \(3\) and \(S(25,5)\) contributing \(1\). The triple-factor leaf \(S(27,3)\) is not a semiprime. Moreover, \(25=5^2\) qualifies only at \(a=2\), because

\[
5\le 5^{a-1}\iff a=2.
\]

Thus the check also demonstrates that a terminal object with at most two prime factors is not automatically a \(\Phi_a\)-leaf at intermediate \(a\).

---

### 9. Distribution level, modulus constraints, and parity

For \((m,N)=1\), \(A_m(J)\) is an ordinary prime count in one reduced residue class. Thus standard prime-in-progression estimates apply. In particular, Bombieri–Vinogradov supplies a two-sided collective estimate roughly to

\[
Q\asymp \frac{\sqrt N}{(\log N)^B},
\]

uniformly in the residue \(N\bmod m\), with the usual interval/partial-summation qualifications. The non-coprime cases are the exact exceptions (3).

For the literal expansion (7):

- \(d\) is squarefree;
- \(Md\) can be squareful;
- the formal product bound is \(M P(z)\);
- terms with \(Md>U\) vanish physically and are set to zero in (6).

Hence the literal finite expansion has effective moduli at most \(U\), although the formal product \(M P(z)\) can be much larger. Without a distribution estimate up to that effective range, the full expansion is not controlled.

For a truncated lower-bound sieve polynomial supported on \(d\le D\), the required progression moduli are \(Md\), so one needs

\[
Md\le Q.
\tag{33}
\]

At the prime leaf, the one-dimensional linear-sieve parameter is

\[
s=\frac{\log D}{\log z_0}.
\]

The standard lower-bound function vanishes for \(s\le2\). Thus a positive linear-sieve lower bound at \(z_0>\sqrt U\) requires approximately

\[
D>z_0^2\asymp U,
\tag{34}
\]

not \(D\asymp\sqrt U\).

At the ratio branch \(M=r\), one needs

\[
D_r>y_r^2,\qquad rD_r\le Q,
\]

and therefore

\[
Q>r\,y_r^2.
\tag{35}
\]

For the cutoff (10), this is at least on the scale \(U\), and can be larger for the \(r>U^{1/3}\) branches. Thus the physical prime certification and the semiprime quotient certification both encounter the same parity barrier. The altered local factors \(1/(p-1)\) and \(1/p\) change the constants, but not the one-dimensional parity obstruction.

At

\[
Q\asymp \sqrt N\,(\log N)^B,\qquad
z_0=(1+\kappa)\sqrt U,
\]

one has \(s\to1\), well inside the zero-lower-factor range. This is the classical parity/sifting comparison requested.

The fixed-depth check with \(3,5,7,11\) does not evade this: its depth is fixed. The asymptotic tree has \(z_0,y_r\) growing with \(N\), and the number of possible progression moduli and intervals grows with \(N\) and with the ratio cutoff. No fixed-depth norm calculation transfers automatically to that growing-depth tree.

---

### 10. What a positive result would have to prove

The semiprime part of (13) can be written explicitly as

\[
B_a(N)
=
\sum_{r\in\mathcal R}
\sum_{\substack{q\in I_r\\q\ {\rm prime}}}
\mathbf 1_{\{N-rq\ {\rm prime}\}},
\tag{36}
\]

where

\[
I_r=
\left[
\max\left\{
y_r,\frac{N}{2r},r^{1/(a-1)}
\right\},
\frac{U}{r}
\right].
\tag{37}
\]

The coefficients are all \(1\); the important restrictions are the prime condition on \(q\), the interval \(I_r\), and the prime condition on \(N-rq\). The corresponding analytic form is a bilinear prime sum such as

\[
\sum_{r\in\mathcal R}
\sum_{q\in I_r}
\Lambda(q)\Lambda(N-rq),
\tag{38}
\]

with the usual removal of prime powers or logarithmic normalization. Existing progression estimates for \(A_m\) do not by themselves control this bilinear prime correlation.

A viable lower-sieve route would need explicit lower-bound coefficients \(\lambda_{r,d}^-\) and a one-sided estimate for

\[
\mathcal R_N
=
\sum_{r\in\mathcal R}
\sum_{d\le D_r}
\lambda_{r,d}^-\,e_{rd}(J_r),
\tag{39}
\]

together with the analogous prime-leaf remainder. A sufficient condition would be

\[
\mathcal R_N\ge -\Delta_N,
\qquad
\widehat L_a(N)>\Delta_N.
\tag{40}
\]

Alternatively, a genuine variance estimate such as

\[
\sum_{r\in\mathcal R}
\left|
\sum_{d\le D_r}
\lambda_{r,d}^-e_{rd}(J_r)
\right|^2
\le V_N
\tag{41}
\]

could yield a Cauchy bound, but the root would still acquire the appropriate number-of-fibers factor. A covariance estimate that proves cancellation could do better. Neither a one-sided estimate nor such a variance inequality is supplied by the Split norm mechanism.

---

## Self-audit

1. **Exact identity:** Verified algebraically. It includes repeated factors, squareful path products, unit leaves, empty leaves, arbitrary intervals, and moduli sharing primes with \(N\). No \((M,\ell)=1\) assumption was made.

2. **Physical exceptions:** The prime divisors of \(N\) were retained exactly. If discarded, their correction is (4), and for the disjoint positive lower approximation it is at most \(\omega_{\rm odd}(N)\).

3. **Ratio condition:** For rational \(a=u/v\), the comparisons are exact integer-power comparisons (12). At \(a=1\), only the prime leaf remains. The terminal interval certifies the ratio; the sieve cutoff separately certifies that the quotient is prime.

4. **Repeated-prime arithmetic:** The main term uses \(\varphi(Md)\), not an invalid factorization. If \(p\mid M\), the local modulus factor changes from \(1/(p-1)\) to \(1/p\).

5. **Root error:** The exact error is (16), and the recursive version is (9). Same-modulus terms are aggregated before absolute values, including squareful moduli and interval additivity.

6. **Max transport:** Not justified. The source's orthogonal direct-sum norm controls an operator norm; the physical root is a scalar sum of overlapping progression errors. The coherent \(N=30\) perturbation gives two positive leaf errors whose sum exceeds their maximum.

7. **Synthetic versus nonphysical examples:** The perturbation at \(17\) and \(25\) is induced by one nonnegative weight and is uniform over intervals. Independent sign choices for every \(e_m\) are a separate, generally nonphysical worst-case construction.

8. **Timing of errors:** The real approximation is fixed first. The coherent perturbation is selected after the tree is known. This is valid for testing what follows from magnitude information alone, but it is not a claim about the actual shifted primes.

9. **Zero-mass leaves:** A zero physical or modeled mass does not justify relative control. The leaf \(S(15,5)\) in the exact check is a concrete example.

10. **Product constraints:** Full inclusion-exclusion has formal product \(MP(z)\), while effective physical moduli are at most \(U\). Truncated sieve polynomials require \(Md\le Q\). Squareful terms such as \(9,25,27\) occur in the exact check.

11. **Parity:** The prime leaf needs \(z_0>\sqrt U\). At \(Q\asymp\sqrt U\) up to logarithms, the standard one-dimensional lower-sieve factor is zero. No parity estimate or shifted-prime correlation estimate was assumed.

12. **Small check:** All branches through \(3,5,7,11\) were included, and the root reconstructs to \(5\) exactly. The same-modulus cancellations \(A_9\) and \(A_{15}\) are explicit. This is an algebraic check, not a numerical experiment or a proof for large \(N\).

### Index ledger

- Root prime leaf: \(M=1,\ z=z_0\).
- Ratio leaves: \(M=r,\ z=y_r\), one for each selected odd prime \(r<z_0\).
- Recursive children: every prime \(\ell\) with \(z\le\ell<y\), including \(\ell\mid M\).
- Full progression expansion: every squarefree \(d\mid P(z)\), including \(d\) sharing primes with \(M\).
- Exception indices: odd prime \(p\mid N\), with \(n=N-p\).
- Small-tree leaves:
  \[
  (1,11),(3,11),(21,7),(15,5),(9,5),(27,3),(5,7),(25,5),(7,7).
  \]

### Nonempty parameter test

Take \(a=3/2\), retain \(r=3\), set

\[
z_0=(1+\kappa)\sqrt{N-3},
\qquad
y_3=(1+\kappa)\sqrt{\frac{N-3}{3}},
\]

and use

\[
J_3=S_N\cap[27,N-3].
\]

For sufficiently large \(N\), this interval is nonempty, and the corresponding terminal counts only \(n=3q\) with \(q\) prime, \(q\ge y_3\), and \(3\le q^{1/2}\). Its expected scale is compatible with an \(N/\log^2N\) contribution, but no positivity theorem is obtained here.

### Sign of the lower bound

Unconditionally,

\[
L_a(N)\le Y_a(N).
\]

Conditionally on a one-sided remainder,

\[
Y_a(N)\ge \widehat L_a(N)-\Delta_N.
\]

The sign of the latter is not presently established by the supplied Split mechanism.

### Verdict

- **Verified:** the physical least-factor recurrence, the exact error recurrence, the non-coprime exception handling, the repeated-factor arithmetic, and the small algebraic reconstruction.
- **Negative:** disjoint physical fibers do not yield a nontrivial max-error gain after scalar summation and overlapping progression moduli are tracked.
- **Conditional:** a positive payoff could follow from a sufficiently strong one-sided arithmetic remainder or a genuine variance/covariance estimate leaving \(\widehat L_a-\Delta_N>0\).
- **Open:** the required actual shifted-prime estimate and any new admissible value of \(a\). The unproved \(1.63\ldots\) value was not used.
