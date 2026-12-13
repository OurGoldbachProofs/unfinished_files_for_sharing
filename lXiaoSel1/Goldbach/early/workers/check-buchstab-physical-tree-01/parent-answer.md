# Independent audit decision card

- **Exact and repaired:** the strict least-prime-factor recurrence, Möbius expansion, repeated factors, unit leaves, unchanged physical intervals, non-coprime prime exceptions, rational ratio tests, lower approximation \(L_a\), and the scalar error recurrence are valid after the qualifications below.
- **Corrections to the parent answer:** the \(N=30\) tree was not fully expanded to a uniform cutoff despite claiming no omitted branch; the scalar discussion was too close to an impossibility claim; and the formal sieve level \(Q>r y_r^2\) is sufficient, not literally necessary when moduli \(>U\) are exactly zero.
- **Source status:** no paper or bibliographic record was available for authentication. The stated direct-sum, Split, and \(\rho_j\) mechanism is therefore only a quoted conditional premise. The abstract fact that orthogonal direct sums have max operator norm is independently true, but its attribution and constants are unchecked.
- **Negative conclusion:** disjoint physical leaves do not turn the root scalar into an orthogonal direct sum. A coherent nonnegative perturbation makes the triangle bound sharp on a valid small tree.
- **Not an impossibility theorem:** an \(\ell^2\), covariance, or genuinely correlated estimate can improve the sum, but no such estimate is supplied.
- **Open:** the required one-sided or mean-square estimate on actual shifted-prime progression errors, at a level strong enough to beat parity. No Goldbach conclusion or new exponent follows.

## 1. Exact physical identities

Write
\[
P(z)=\prod_{\ell<z,\ \ell\ {\rm prime}}\ell,
\qquad
A_m(J)=\sum_{\substack{n\in S_N\cap J\\m\mid n}}a_n.
\]
For arbitrary positive \(M\), interval \(J\), and \(z<y\),
\[
\boxed{S(M,y;J)=S(M,z;J)-
\sum_{\substack{z\le \ell<y\\\ell\ {\rm prime}}}S(M\ell,\ell;J).}
\tag{1}
\]

Indeed, put \(k=n/M\). A term in \(S(M,z;J)\) but not in \(S(M,y;J)\) has \(k>1\) and a unique least prime factor \(\ell\in[z,y)\). Then \(k/\ell\) has no prime factor below \(\ell\), so it is in \(S(M\ell,\ell;J)\). Conversely, a child term has \(k=\ell h\), with \(h\) free of primes below \(\ell\); hence \(\ell\) is the least prime factor of \(k\), including when \(\ell\mid h\). Thus repeated factors are followed correctly. No condition \((\ell,M)=1\) is needed.

If \(k=1\), then \(n=M\) has no least prime factor and is never subtracted. This is the unit leaf. Empty branches are simply zero.

The interval is **not rescaled** in the child: it remains the original \(n\)-interval \(J\). If one reindexes by \(t=n/(M\ell)\), the corresponding quotient interval is
\[
J'=\{t:M\ell t\in J\},
\]
together with the translated restriction \(M\ell t\in S_N\). Using \(J\) as a \(t\)-interval would be incorrect.

Möbius inversion gives, without any coprimality restriction,
\[
\boxed{S(M,z;J)=\sum_{d\mid P(z)}\mu(d)A_{Md}(J).}
\tag{2}
\]
Here \(d\) is squarefree, but \(Md\) need not be: if \(p\mid M\) and \(p\mid d\), then \(p^2\mid Md\). Such terms are mandatory. For example, the path for \(27\) includes \(M=3,9,27\).

More generally, for any arithmetic function \(B_m(J)\), define
\[
T_B(M,z;J)=\sum_{d\mid P(z)}\mu(d)B_{Md}(J).
\]
Then (1) also holds for \(T_B\). To see this, expand the added squarefree divisors of \(P(y)/P(z)\) according to their largest prime factor. This proves that the modeled quantity need not come from a common nonnegative weight in order to satisfy the recurrence.

## 2. Moduli sharing primes with \(N\)

Suppose \(m\mid n\) and \(a_n=1\). Put \(p=N-n\), which is prime, and \(g=(m,N)\). Since \(g\mid N\) and \(g\mid n\), one has \(g\mid p\). Therefore
\[
g=1\quad\text{or}\quad g=p.
\]
The case \(p=2\) gives the even integer \(n=N-2\), excluded from \(S_N\). Thus the exact exceptional contribution is
\[
\xi_m(J)=
\begin{cases}
1,&(m,N)=p\text{ is odd prime},\ m\mid N-p,\ N-p\in S_N\cap J,\\
0,&\text{otherwise}.
\end{cases}
\tag{3}
\]
This remains true for squareful \(m\): for example, \((9,30)=3\), not \(9\).

For the unweighted prime indicator, the exception is a **prime**, not a prime power. If one instead uses \(\Lambda(N-n)\), then \(N-n=p^k\) is possible and \((m,N)\) can be \(p^j\); those prime-power contributions, weighted by \(\log p\), must be removed separately. The parent’s unweighted formula is correct, but it cannot be copied unchanged into a \(\Lambda\)-weighted calculation.

If all non-coprime progressions were discarded, the exact correction to a node would be
\[
X(M,z;J)=
\sum_{\substack{p\mid N\\p\ {\rm odd\ prime}}}
\mathbf 1_{\{N-p\in S_N\cap J\}}
\mathbf 1_{\{M\mid N-p\}}
\mathbf 1_{\{((N-p)/M,P(z))=1\}}.
\tag{4}
\]
For the disjoint positive leaves used below, each exceptional \(n=N-p\) occurs at most once, so their total discarded contribution is at most \(\omega_{\rm odd}(N)\).

## 3. A real model and exact error recurrence

Put \(U=N-3\) and
\[
\mathcal I(J)=\int_3^{N/2}\frac{\mathbf 1_{\{N-t\in J\}}}{\log t}\,dt.
\]
A concrete model is
\[
\widehat A_m(J)=
\begin{cases}
0,&m>U\text{ or }2\mid m,\\
\xi_m(J),&(m,N)>1,\\
\mathcal I(J)/\varphi(m),&(m,N)=1.
\end{cases}
\tag{5}
\]
Define
\[
\widehat S(M,z;J)=\sum_{d\mid P(z)}\mu(d)\widehat A_{Md}(J),
\quad
e_m=A_m-\widehat A_m,
\quad
E=S-\widehat S.
\]
Then
\[
\boxed{E(M,z;J)=\sum_{d\mid P(z)}\mu(d)e_{Md}(J)}
\tag{6}
\]
and, because both \(S\) and \(\widehat S\) satisfy (1),
\[
\boxed{E(M,y;J)=E(M,z;J)-
\sum_{z\le\ell<y}E(M\ell,\ell;J).}
\tag{7}
\]

No invalid factorization through \(\varphi(Md)\) is needed. If \(p\nmid M\),
\[
\frac{\varphi(M)}{\varphi(Mp)}=\frac1{p-1},
\]
whereas if \(p\mid M\),
\[
\frac{\varphi(M)}{\varphi(Mp)}=\frac1p.
\]
These are the repeated-prime local factors.

## 4. Repaired physical lower approximation

Fix \(\kappa>0\), put
\[
z_0=(1+\kappa)\sqrt U,
\qquad
y_r=\max\left\{r,(1+\kappa)\sqrt{\frac Ur}\right\},
\]
and, for \(a>1\),
\[
J_r=S_N\cap[r^{a/(a-1)},U].
\]
Let \(\mathcal R\) be any selected set of odd primes \(r<z_0\), and define
\[
\boxed{L_a(N)=S(1,z_0;S_N)+
\sum_{r\in\mathcal R}S(r,y_r;J_r).}
\tag{8}
\]

The root node has no composite survivor: a composite \(n\le U\) has a prime factor at most \(\sqrt U<z_0\). Hence it counts only prime \(n\). In a ratio node, \(q=n/r\le U/r\) has no prime factor below \(y_r>\sqrt{U/r}\), so \(q\) is prime or \(1\). The interval excludes \(q=1\), and the strict sieve cutoff gives \(q\ge y_r\ge r\). Moreover,
\[
rq\ge r^{a/(a-1)}
\iff q^{a-1}\ge r.
\]
Thus every ratio-leaf term is an admissible semiprime. The smaller prime factor is unique, so these leaves and the prime leaf are disjoint. Consequently
\[
0\le L_a(N)\le Y_a(N).
\tag{9}
\]
At \(a=1\), omit the ratio sum.

For \(a=u/v>1\) in lowest terms, the exact tests are
\[
r^v\le q^{u-v},
\qquad
n^{u-v}\ge r^u.
\tag{10}
\]
No floating-point logarithm is needed. At \(a=2\), prime squares are included; for \(1<a<2\), \(r^2\) is not included.

The corresponding model and exact full error are
\[
\widehat L_a=\widehat S(1,z_0;S_N)
+\sum_{r\in\mathcal R}\widehat S(r,y_r;J_r),
\tag{11}
\]
\[
\boxed{\mathcal E_a(N)=
\sum_{d\mid P(z_0)}\mu(d)e_d(S_N)
+\sum_{r\in\mathcal R}\sum_{d\mid P(y_r)}
\mu(d)e_{rd}(J_r).}
\tag{12}
\]
Thus a one-sided estimate \(\mathcal E_a\ge-\Delta_N\) would give
\[
Y_a(N)\ge \widehat L_a(N)-\Delta_N.
\tag{13}
\]
No such estimate is proved here.

## 5. Coefficient aggregation and possible norm changes

Partition the finite integer domain into disjoint atomic intervals \(I\) on which membership in every \(J_r\) is constant; endpoint singleton atoms may be used. By additivity,
\[
\mathcal E_a=\sum_{m,I}C_{m,I}e_m(I),
\tag{14}
\]
where
\[
C_{m,I}=
\sum_t\sum_{\substack{d\mid P(z_t)\\M_td=m}}
\mu(d)\mathbf 1_{\{I\subseteq J_t\}}.
\tag{15}
\]
Equal moduli must be combined before taking absolute values. This accounts for overlapping intervals, repeated factors, and distinct paths reaching the same modulus.

For the displayed lower approximation, a fixed \(m\) can arise from the prime node and from ratio nodes \(r\mid m\). In the latter case \(d=m/r\) is squarefree; \(d\) may contain \(r\), producing \(r^2\mid m\). The multiplicity is at most
\[
1+\omega(m)
\]
for this particular family. It should not silently be replaced by one.

The three budgets are therefore:

1. **Absolute leaf bounds.** If \(|E_t|\le\rho_t\), then
   \[
   |\mathcal E_a|\le\sum_t\rho_t.
   \tag{16}
   \]
2. **Known-mass normalization.** If
   \[
   |E_t|\le\rho_t W_t
   \]
   for genuinely known positive scales \(W_t\), then
   \[
   |\mathcal E_a|\le\sum_t\rho_tW_t.
   \tag{17}
   \]
   Unknown physical masses, guessed local main terms, or zero model masses do not justify relative estimates.
3. **Mixed/correlated progression error.** Pointwise bounds give
   \[
   |\mathcal E_a|\le\sum_{m,I}|C_{m,I}|\eta_{m,I}.
   \tag{18}
   \]
   If instead
   \[
   \sum_{m\le Q}\sup_I|e_m(I)|\le B_Q,
   \]
   and all nonzero coefficients have \(m\le Q\), then
   \[
   |\mathcal E_a|\le B_Q\max_{m,I}|C_{m,I}|.
   \tag{19}
   \]
   An \(\ell^2\) estimate
   \[
   \sum_{m,I}|e_m(I)|^2\le V
   \]
   gives
   \[
   |\mathcal E_a|\le V^{1/2}
   \left(\sum_{m,I}|C_{m,I}|^2\right)^{1/2}.
   \tag{20}
   \]

Similarly, for leaf errors \(E_t\),
\[
\left|\sum_tE_t\right|
\le \sqrt T\left(\sum_t|E_t|^2\right)^{1/2}.
\tag{21}
\]
This is a valid norm change and can beat the triangle bound if a global mean-square estimate is available. If one only has \(|E_t|\le\rho\), it returns \(T\rho\), so disjointness alone gives no gain.

At the physical \(n\)-level, disjoint leaf indicators make their coefficient vector \(0\)-\(1\). Thus an \(\ell^2\) error on a common residual sequence would yield a useful aggregate estimate. But the present progression model is not automatically the restriction of one common residual sequence, and no relevant \(\ell^2\) estimate is supplied.

## 6. Complete \(N=30\) check

Here
\[
S_{30}=\{15,17,19,21,23,25,27\},
\]
and
\[
(a_n)=(0,1,1,0,1,1,1).
\]
First,
\[
S(1,2)=S(1,3)+S(2,2),\qquad S(2,2)=0.
\]
Expanding every node with \(M\le27\) to cutoff \(11\) gives
\[
\begin{aligned}
S(1,3)=&
S(1,11)+S(3,11)+S(5,11)+S(7,11)\\
&+S(9,11)+S(15,11)+S(21,11)+S(25,11)+S(27,11)+Z,
\end{aligned}
\]
where every term in
\[
\begin{aligned}
Z={}&S(35,7)+S(49,7)+S(45,5)+S(63,7)+S(75,5)+S(105,7)\\
&+S(147,7)+S(125,5)+S(175,7)+S(81,3)+S(135,5)+S(189,7)
\end{aligned}
\]
is zero because its modulus exceeds \(27\). This is the complete pruned expansion; the parent answer stopped several nodes at intermediate thresholds while claiming a uniform full expansion.

The nonzero terminal values are
\[
S(1,11)=3,\qquad S(25,11)=1,\qquad S(27,11)=1,
\]
so
\[
S(1,2)=S(1,3)=5.
\]
The zero unit leaves include \(S(15,11)\) and \(S(21,11)\). Repeated-factor paths give \(25\) and \(27\).

Examples of mandatory same-modulus aggregation are
\[
A_9:\ -1\text{ in }S(3,11),\quad +1\text{ in }S(9,11),
\]
\[
A_{15}:\ +1,-1,-1,+1
\]
from \(S(1,11),S(3,11),S(5,11),S(15,11)\), and
\[
A_{25}:\ -1\text{ in }S(5,11),\quad +1\text{ in }S(25,11).
\]
Thus squareful moduli cannot be dropped.

For a coherent aligned-error test, use the positive leaves
\[
L_2^*=S(1,11)+S(25,11)=4.
\]
Fix the model at the original data and perturb the weight by
\[
a'_n=a_n+\frac{\varepsilon}{2}\mathbf1_{n=17}
+\frac{\varepsilon}{2}\mathbf1_{n=25}.
\]
This is one nonnegative synthetic weight. Its progression errors are
\[
e_m(J)=\frac{\varepsilon}{2}
\mathbf1_{\{17\in J,\ m\mid17\}}
+\frac{\varepsilon}{2}
\mathbf1_{\{25\in J,\ m\mid25\}}.
\]
Hence \(e_1\) can equal \(\varepsilon\), while the only other nonzero progression errors occur at \(m=5,17,25\) and are at most \(\varepsilon/2\), uniformly over intervals. Nevertheless,
\[
E(1,11)=\frac{\varepsilon}{2},
\qquad
E(25,11)=\frac{\varepsilon}{2},
\qquad
\mathcal E_2^*=\varepsilon.
\]
Thus the scalar triangle bound is sharp in this admissible synthetic class. This is not a claim about actual shifted primes and not a counterexample to Goldbach. Independently choosing signs for every \(e_m\) would generally violate progression nesting and is not needed.

## 7. Distribution level and the additional estimate

The full expansion has formal moduli up to \(M_tP(z_t)\), but \(A_m=0\) for \(m>U\). One cannot, however, discard coefficients with \(Q<m\le U\).

For a truncated lower-bound sieve, choose real coefficients
\[
\beta^-_{z,D}(d),\qquad d\mid P(z),\ d\le D,
\]
satisfying
\[
\sum_{d\mid g}\beta^-_{z,D}(d)\le\mathbf1_{(g,P(z))=1}.
\]
Then, because \(a_n\ge0\),
\[
S(M,z;J)\ge
\sum_{d\le D}\beta^-_{z,D}(d)A_{Md}(J).
\]
For the prime and ratio nodes define
\[
H=\sum_t\sum_{d\le D_t}\beta^-_t(d)\widehat A_{M_td}(J_t),
\]
\[
R_t=\sum_{d\le D_t}\beta^-_t(d)e_{M_td}(J_t),
\qquad
R=\sum_tR_t.
\]
Then the precise conditional route is
\[
Y_a(N)\ge L_a(N)\ge H+R.
\]
A sufficient signed input is
\[
\boxed{R\ge-\Delta_N,\qquad H>\Delta_N.}
\tag{22}
\]
Alternatively, if
\[
\sum_tR_t^2\le V_N,
\tag{23}
\]
then
\[
|R|\le\sqrt{T V_N},
\]
so it suffices that
\[
\boxed{H>\sqrt{T V_N}.}
\tag{24}
\]
Equations (22)–(24) are explicit linear-sieve remainder estimates, not a relabeling of the desired prime count. A covariance estimate can improve the factor \(\sqrt T\); disjointness alone does not.

The conventional one-dimensional linear-sieve lower factor is zero for \(s\le2\). At the prime node,
\[
s=\frac{\log D}{\log z_0},
\]
so positivity requires \(D>z_0^2>U\). At a ratio node it requires \(D_r>y_r^2\), and
\[
r y_r^2\ge (1+\kappa)^2U>U.
\]
A simple sufficient progression-level requirement is \(M_tD_t\le Q\), although terms with modulus \(>U\) are exactly zero here. The relevant nonzero remainder range still extends toward \(U\), and cannot be covered by silently dropping coefficients.

Standard Bombieri–Vinogradov gives, after partial summation, a collective two-sided estimate only to about
\[
Q\asymp \frac{\sqrt N}{(\log N)^B}.
\]
At the prime node this gives \(s\to1\), not \(s>2\). At a ratio node,
\[
s_r\approx\frac{\log(Q/r)}{\log y_r},
\]
which is also below the positive lower-sieve range. This is the classical parity comparison. The exact prime/non-coprime exceptions and repeated-prime factors alter local constants, not this obstruction. The fixed-depth \(N=30\) tree says nothing about the growing-depth asymptotic tree.

The semiprime part can also be written as
\[
\sum_{r\in\mathcal R}
\sum_{\substack{q\in I_r\\q\ {\rm prime}}}
\mathbf1_{\{N-rq\ {\rm prime}\}},
\]
where
\[
I_r=
\left[
\max\left\{y_r,\frac{N}{2r},r^{1/(a-1)}\right\},
\frac Ur
\right].
\]
Its coefficients are all \(1\). A \(\Lambda\)-form is
\[
\sum_r\sum_{q\in I_r}\Lambda(q)\Lambda(N-rq),
\]
but prime powers in both slots must be removed. Existing progression estimates do not automatically provide the required bilinear correlation. The design scale is \(N/\log^2N\), not a proved pointwise main term.

## 8. Reproducible integer fixture — unexecuted

The following uses only the Python standard library. It exhaustively checks the listed finite grids; it has **not** been run here.

```python
from math import gcd, isqrt, sqrt

def isprime(x):
    if x < 2:
        return False
    if x % 2 == 0:
        return x == 2
    d = 3
    while d <= isqrt(x):
        if x % d == 0:
            return False
        d += 2
    return True

def primes_below(z):
    # Strict convention: p < z, including nonintegral z.
    return [p for p in range(2, int(z) + 1)
            if p < z and isprime(p)]

def P(z):
    ans = 1
    for p in primes_below(z):
        ans *= p
    return ans

def squarefree_divisors(z):
    ans = [(1, 1)]                    # (d, mu(d))
    for p in primes_below(z):
        ans += [(d * p, -mu) for d, mu in ans]
    return ans

def SN(N):
    return [n for n in range(N // 2, N - 2) if n % 2 == 1]

def A(N, m, J):
    return sum(int(isprime(N - n)) for n in SN(N)
               if J[0] <= n <= J[1] and n % m == 0)

def S(N, M, z, J):
    Pz = P(z)
    return sum(int(isprime(N - n)) for n in SN(N)
               if J[0] <= n <= J[1] and n % M == 0
               and gcd(n // M, Pz) == 1)

def S_from_A(N, M, z, J):
    return sum(mu * A(N, M * d, J)
               for d, mu in squarefree_divisors(z))

def T_from_B(B, M, z, J):
    return sum(mu * B(M * d, J)
               for d, mu in squarefree_divisors(z))

def xi(N, m, J):
    g = gcd(m, N)
    if g == 1 or not isprime(g) or g == 2:
        return 0
    n = N - g
    return int(n in SN(N) and J[0] <= n <= J[1] and n % m == 0)

def phi_rational(n, u, v):
    if isprime(n):
        return 1
    for r in range(2, isqrt(n) + 1):
        if isprime(r) and n % r == 0:
            q = n // r
            if isprime(q) and r <= q and r**v <= q**(u-v):
                return 1
    return 0

def lower_L(N, u, v, kappa=1.0):
    U = N - 3
    z0 = (1 + kappa) * sqrt(U)
    L = S(N, 1, z0, (N // 2, U))
    if u > v:
        assert u % (u - v) == 0       # fixture uses a=3/2 and 2
        for r in primes_below(z0):
            if r == 2:
                continue
            y = max(r, (1 + kappa) * sqrt(U / r))
            cut = r ** (u // (u - v))
            L += S(N, r, y, (cut, U))
    return L

Ns = [30, 42, 60, 100]
thresholds = [2, 3, 5, 7, 11, 13]
Ms = [1, 3, 5, 9, 15, 25, 27]

for N in Ns:
    U = N - 3
    Js = [(N // 2, U),
          (N // 2, min(U, N // 2 + 7)),
          (max(N // 2, U - 9), U),
          (N // 2, N // 2),
          (U, U)]

    for M in Ms:
        for J in Js:
            for z in thresholds:
                assert S(N, M, z, J) == S_from_A(N, M, z, J)
                for y in thresholds:
                    if z < y:
                        rhs = S(N, M, z, J) - sum(
                            S(N, M * ell, ell, J)
                            for ell in primes_below(y)
                            if z <= ell < y)
                        assert S(N, M, y, J) == rhs

    # Exact non-coprime exception, including squareful moduli.
    for m in range(1, U + 1):
        for J in Js:
            if gcd(m, N) > 1:
                assert A(N, m, J) == xi(N, m, J)

# Recurrence for an arbitrary progression model, not induced by weights.
def synthetic_B(m, J):
    return (m * m + 3 * J[0] + 5 * J[1]) % 17

for M in Ms:
    for J in [(0, 0), (2, 9), (15, 27), (30, 60)]:
        for z in thresholds:
            for y in thresholds:
                if z < y:
                    rhs = T_from_B(synthetic_B, M, z, J) - sum(
                        T_from_B(synthetic_B, M * ell, ell, J)
                        for ell in primes_below(y)
                        if z <= ell < y)
                    assert T_from_B(synthetic_B, M, y, J) == rhs

# Check the physical lower approximation on two rational parameters.
for N in Ns:
    for u, v in [(3, 2), (2, 1)]:
        Y = sum(int(isprime(N - n)) * phi_rational(n, u, v)
                for n in SN(N))
        assert lower_L(N, u, v) <= Y
```

## Closing ledger and verdict

- **Indices:** root \((1,z_0)\); ratio nodes \((r,y_r,J_r)\); every child prime \(z\le\ell<y\), including \(\ell\mid M\); every squarefree \(d\mid P(z)\), including \(d\) sharing primes with \(M\); every odd prime exception \(p\mid N\).
- **Nonempty parameter test:** for \(a=3/2\), \(r=3\), the interval is \(J_3=S_N\cap[27,U]\), which is nonempty for sufficiently large \(N\); its exact ratio test is \(3^2\le q\), equivalently \(q\ge9\).
- **Sign:** unconditionally \(Y_a\ge L_a\); conditionally \(Y_a\ge H-\Delta\) under the signed remainder estimate. Positivity is not established.
- **Verdict:** exact tree identities verified; source mechanism unauthenticated and non-transferable; aggregate gains possible only with additional correlated or one-sided arithmetic control; parity and the actual shifted-prime estimate remain open. No new exponent is obtained.
