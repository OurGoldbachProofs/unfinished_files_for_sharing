# Decision card

- **Finite arithmetic:** the four bases and 22 savings give the claimed \(E_{\mathrm{up},14}\), and the November constants give strict
  \[
  E_{\mathrm{up}}<E_{\mathrm{up},14},\qquad
  K-E_{\mathrm{up},14}-2u>9.65\cdot10^{-8}.
  \]
  This checks only aggregation of supplied operands. None of the \(4+22\) underlying one-sided analytic cell bounds, their disjointness, or the two incremental interpretations is independently verified by those integers.
- **Parent-answer error:** the coprimality main term satisfies
  \[
  \sum_d\frac{\rho(d)}{\phi(d)}X_W^{(d)}
  =\sum_mW(m)\sum_{(d,m)=1}\frac{\rho(d)}{\phi(d)},
  \]
  not a divisor sum. Thus the parent’s \(H_\rho(m)=\sum_{d\mid m}\rho(d)/\phi(d)\) positivity argument does not bound the required main term. Its prime-power kernel also omits the endpoint \(j=v_p(n)\).
- **Repair:** for the stated physical support, every relevant \(m\) has at most \(k\) prime factors at least \(cN^\alpha\). A direct union bound proves
  \[
  \left|\sum_{(d,m)=1}\frac{\rho(d)}{\phi(d)}
  -\sum_d\frac{\rho(d)}{\phi(d)}\right|
  \ll_{k,c}MN^{-\alpha}\log N.
  \]
  No positivity of a divisor kernel is needed, and signed \(\rho\) causes no difficulty.
- **Conditional physical consequence:** if one and the same actual \(\rho_N\) satisfies the quoted support bound and (a), (b), (c), then for nonnegative physical weights the weighted prime count has the expected scalar main term, up to the stated distribution error and negligible early-prime and coprimality errors.
- **Remaining source gap:** the finite ledger does not prove the existence of one actual integer-indexed coefficient satisfying all three conclusions simultaneously. Nor are the repository, TeX files, or named external theorems authenticated here. No separate “positive-product lemma” remains necessary for this deduction.
- **Scope:** this is not a proof of Goldbach and introduces no new exponent.

---

## 1. Finite upper ledger

Using only the frozen November operands, with common denominator \(D=10^{14}\),

\[
\begin{aligned}
B&=668896321070235+76020940667+11960259849166+12313775\\
 &=680932614173843,\\
S&=4761400066826,
\end{aligned}
\]

so

\[
E_{\mathrm{up},14}=\frac{B-S}{D}
=\frac{676171214107017}{10^{14}}.
\]

Also

\[
K=\frac{8452171}{1250000}
=\frac{676173680000000}{10^{14}},
\]

hence

\[
K-E_{\mathrm{up},14}
=\frac{2465892983}{10^{14}}.
\]

For the stated rational \(E_{\mathrm{up}}\), exact cross multiplication gives

\[
E_{\mathrm{up},14}-E_{\mathrm{up}}
=
\frac{19189411325286637577085119328279690380257280000}
{10^{14}\cdot1475913550962201227946780619099353215139840000}>0.
\]

Writing \(u=a/b\) as supplied, put

\[
Q=(2465892983-9650000)b-2a\,10^{14}.
\]

Then

\[
Q=
261791144948729074216387998567592695709941760000>0,
\]

and therefore

\[
K-E_{\mathrm{up},14}-2u-\frac{965}{10^{10}}
=\frac{Q}{10^{14}b}>0.
\]

Thus the arithmetic directions are correct. The two \(u\)-losses are both budgeted positively; no unknown realization or approximation error is assigned a favorable nonpositive sign.

### What the operands do and do not certify

- The four base numerators may be added **if** they are genuine upper bounds for their cells.
- The 22 saving numerators may be subtracted **if** they are genuine lower bounds.
- The last two savings may be added only as increments over the stated earlier same-parent bound, not as full integrals.
- The 22 savings are all positive, but positivity alone proves no analytic bound.
- Disjointness of cells and same-parent bookkeeping are not encoded in the integers.

Consequently, from the supplied text, the number of independently checked analytic one-sided cell inequalities is \(0\) out of \(26\). The arithmetic aggregation itself is exact.

### Reproducible exact-arithmetic code

This code is supplied but was not run here.

```python
from fractions import Fraction as F

D = 10**14

base = [
    668896321070235,
    76020940667,
    11960259849166,
    12313775,
]

saving = [
    3507783546602, 1005163763573, 136378695993,
    96281257455, 4209783419, 3908979560,
    1525398138, 187855687, 387157212,
    236377744, 846201484, 500857555,
    50721206, 11743733, 94105689,
    1543640141, 590010094, 1304343681,
    357686854, 37235787, 97705, 607514,
]

assert len(base) == 4
assert len(saving) == 22
assert all(x > 0 for x in base + saving)

B = sum(base)
S = sum(saving)
assert B == 680_932_614_173_843
assert S == 4_761_400_066_826
assert B - S == 676_171_214_107_017

E14 = F(B - S, D)
K = F(8452171, 1250000)
assert K - E14 == F(2_465_892_983, D)

Eup = F(
    int("9979702576710911234850619807816847864907359959"),
    int("1475913550962201227946780619099353215139840000"),
)

u = F(
    int("145007961227048312210593427530128000784681"),
    int("11807308407697609823574244952794825721118720000"),
)
assert u > 0

cross_e = (B - S) * Eup.denominator - D * Eup.numerator
assert cross_e == (
    19_189_411_325_286_637_577_085_119_328_279_690_380_257_280_000
)
assert cross_e > 0
assert E14 - Eup == F(cross_e, D * Eup.denominator)

margin = F(965, 10**10)       # 9.65e-8
delta_num = 2_465_892_983
q = (delta_num - 9_650_000) * u.denominator - 2 * u.numerator * D

assert q == (
    26_179_114_494_872_907_421_638_799_856_759_269_570_909_941_760_000
)
assert q > 0
assert K - E14 - 2*u - margin == F(q, D * u.denominator)

print("base sum       =", B)
print("saving sum     =", S)
print("E_up,14        =", E14)
print("E14-E_up cross =", cross_e)
print("strict q       =", q)
```

---

## 2. Finite signed separation toy

This is only a logical separation toy, not an asymptotic counterexample.

Let \(N=26\), small sieve prime set \(\{3\}\), and possible support
\[
D=\{1,3,7,21\}.
\]
Define
\[
\alpha=(1,-1,1,0),\qquad \beta=(1,-1,-3,1)
\]
on \(1,3,7,21\), respectively. Then

\[
\begin{array}{c|c|c|c}
(3\mid n,\ 7\mid n)&\mathbf 1_{3\nmid n}&R_\alpha(n)&R_\beta(n)\\ \hline
(0,0)&1&1&1\\
(1,0)&0&0&0\\
(0,1)&1&2&-2\\
(1,1)&0&1&-2
\end{array}
\]

Thus \(\alpha\) satisfies the pointwise majorization, while \(\beta\) does not. At \(n=0\), all four moduli divide zero and \(R_\beta(0)=-2\).

The scalar densities are
\[
\sum_d\frac{\alpha(d)}{\phi(d)}=\frac23,\qquad
\sum_d\frac{\beta(d)}{\phi(d)}=\frac1{12}.
\]

For \(W(m)=1\) on \(1\le m\le21\), the residue discrepancies are exactly zero for both arrays, but
\[
\sum_mW(m)R_\alpha(26-m)=17,\qquad
\sum_mW(m)R_\beta(26-m)=6.
\]
There are seven prime differences \(26-m\in\{5,7,11,13,17,19,23\}\). Mixing pointwise information from \(\alpha\) with density and distribution information from \(\beta\) would give the false upper \(6<7\).

Counts are: four possible support moduli, two support prime slots \(3,7\), one small sieve slot \(3\), three nonzero moduli for \(\alpha\), four for \(\beta\), and seven physical prime slots. The toy demonstrates why one coefficient is essential; it does not require or refute a product-positivity lemma.

---

## 3. Exact identities and the corrected kernel

Let
\[
X_W^{(d)}=\sum_{(m,d)=1}W(m),
\qquad
A_N=\sum_d\frac{\rho_N(d)}{\phi(d)},
\]
where labels are simply retained as separate summands. Since the support is finite, rearrangement is exact:

\[
\boxed{
\sum_d\frac{\rho_N(d)}{\phi(d)}X_W^{(d)}
=
\sum_mW(m)\sum_{(d,m)=1}\frac{\rho_N(d)}{\phi(d)}.
}
\]

The inner condition is \((d,m)=1\), not \(d\mid m\).

For completeness, the parent’s divisor-kernel endpoint is also corrected as follows. If
\[
H_\rho(n)=\sum_{d\mid n}\frac{\rho(d)}{\phi(d)}
\]
and \(R=\rho*1\), then \(\rho=\mu*R\). For \(p^a\parallel n\) and \(p^j\parallel e\), the local factor in the convolution with \(R(e)\) is

\[
\begin{cases}
1-\dfrac1{p-1},&j=0,\\[1ex]
\dfrac1{p^j},&1\le j<a,\\[1ex]
\dfrac1{p^{j-1}(p-1)},&j=a\ge1.
\end{cases}
\]

The last line is the missing endpoint: when \(j=a\), \(p\nmid n/e\), so the \(k=p\) term is absent. These factors are nonnegative, so the divisor-kernel positivity can be repaired, but it still does not apply to the coprimality identity above.

---

## 4. Quantitative large-prime lemma

Let
\[
X=N^{599/1000},\qquad
D_N=\{d\le X:\mu^2(d)=1,\ (d,N)=1\}.
\]
Assume \(\rho_N\) is supported in \(D_N\) and \(|\rho_N(d)|\le M\).

For a prime \(\ell\), define
\[
Q_N(\ell)=
\sum_{\substack{d\in D_N\\\ell\mid d}}
\frac{|\rho_N(d)|}{\phi(d)}.
\]

If \(\ell\mid N\) or \(\ell>X\), then \(Q_N(\ell)=0\). Otherwise write \(d=\ell e\). Squarefreeness gives \((\ell,e)=1\), and hence

\[
Q_N(\ell)
\le
\frac{M}{\ell-1}
\sum_{\substack{e\le X/\ell\\\mu^2(e)=1}}
\frac1{\phi(e)}.
\]

The elementary bound
\[
\sum_{e\le y}\frac{\mu^2(e)}{\phi(e)}\ll\log(2y)
\]
follows from
\[
\frac{\mu^2(e)}{\phi(e)}
=\frac{\mu^2(e)}e\sum_{r\mid e}\frac1{\phi(r)}
\]
for squarefree \(e\), because
\[
\sum_{r\ge1}\frac1{r\phi(r)}<\infty
\]
and the remaining harmonic sum is \(O(\log(2y))\). Therefore

\[
\boxed{
Q_N(\ell)\ll \frac{M\log N}{\ell-1}.
}
\]

Now let a supported physical \(m\) be a product of at most \(k\) primes, counted with multiplicity, each at least \(cN^\alpha\). Its number of distinct prime factors is at most \(k\). Since
\[
\{d:(d,m)>1\}\subseteq\bigcup_{\ell\mid m}\{d:\ell\mid d\},
\]
the union bound gives

\[
\begin{aligned}
\left|
\sum_{(d,m)=1}\frac{\rho_N(d)}{\phi(d)}
-A_N
\right|
&\le \sum_{\ell\mid m}Q_N(\ell)\\
&\ll \frac{kM\log N}{cN^\alpha}.
\end{aligned}
\]

Thus

\[
\boxed{
\left|
\sum_{(d,m)=1}\frac{\rho_N(d)}{\phi(d)}
-A_N
\right|
\ll_{k,c}MN^{-\alpha}\log N.
}
\]

There is no \(N^{599/1000}\) factor: the cutoff contributes only through the logarithmic sum.

For \(m=N\), the difference is exactly zero because every support modulus satisfies \((d,N)=1\):
\[
\sum_{(d,N)=1}\frac{\rho_N(d)}{\phi(d)}=A_N.
\]

Consequently, for arbitrary signed weights on the stated support,

\[
\boxed{
\left|
\sum_d\frac{\rho_N(d)}{\phi(d)}X_W^{(d)}
-A_NX_W^{(1)}
\right|
\ll_{k,c}
MN^{-\alpha}\log N\sum_m|W(m)|.
}
\]

This estimate is valid for signed \(W\); only the later physical majorization requires positivity.

If the stated polylog weight bounds are written as
\[
\|W_N\|_\infty\ll_W(\log N)^{B_W},
\]
then the number of labelled factorizations with at most \(k\) factors and product at most \(CN\) is \(O_{k,C}(N(\log N)^{k-1})\). Hence, for some fixed \(B\),
\[
\sum_m|W_N(m)|\ll_WN(\log N)^B,
\]
and the coprimality error is
\[
O_{W,k,c,M}\!\left(N^{1-\alpha}(\log N)^{B+1}\right)
=o_{A,W}\!\left(\frac{N}{\log^A N}\right)
\]
for every fixed \(A\), since \(\alpha>0\).

---

## 5. Conditional physical assembly

Assume now that the source supplies **one** coefficient \(\rho_N\) satisfying the quoted support bound and (a), (b), (c), and let \(W_N\ge0\).

Put
\[
z=N^{19/96},\qquad
\mathcal P_N=\{\ell<z:\ell\text{ prime},\ \ell\nmid N\}.
\]

For a prime \(q=N-m\):

- If \(q\ge z\), no member of \(\mathcal P_N\) divides \(q\).
- If \(q\mid N\), then \(q\notin\mathcal P_N\).
- The only exceptions are primes \(q<z\) with \(q\nmid N\).

Define
\[
E_{\mathrm{early}}
=
\sum_{\substack{m<N,\ N-m\text{ prime}\\
N-m<z,\ (N-m,N)=1}}W_N(m).
\]
With fixed label multiplicity and the stated bounded/polylog normalization,
\[
E_{\mathrm{early}}
\ll_W \|W_N\|_\infty\,\#\{q<z:q\text{ prime}\}
\ll_WN^{19/96}(\log N)^{O_W(1)}
=o_{A,W}\!\left(\frac N{\log^A N}\right).
\]

For every non-early prime difference, (a) gives \(R_N(N-m)\ge1\); for every integer, it gives \(R_N(N-m)\ge0\). Therefore

\[
\sum_{\substack{m<N\\N-m\text{ prime}}}W_N(m)
\le
E_{\mathrm{early}}
+\sum_mW_N(m)R_N(N-m).
\]

The right sum may include all labels in the weight support, including \(m>N\), because those added terms are nonnegative. At \(m=N\), every positive support modulus divides zero, and (a) gives
\[
R_N(0)=\sum_{d\in D_N}\rho_N(d)\ge0.
\]
Thus the endpoint cannot create a false negative contribution. Its main-term coprimality error is exactly zero, as shown above.

Finite rearrangement gives the moving-residue identity

\[
\sum_mW_N(m)R_N(N-m)
=
\sum_d\rho_N(d)
\sum_{m\equiv N\pmod d}W_N(m).
\]

Applying (c) to the same \(\rho_N\),

\[
\sum_mW_N(m)R_N(N-m)
=
\sum_d\frac{\rho_N(d)}{\phi(d)}X_W^{(d)}
+O_{A,W}\!\left(\frac N{\log^A N}\right).
\]

The large-prime lemma then gives

\[
\sum_d\frac{\rho_N(d)}{\phi(d)}X_W^{(d)}
=
X_W^{(1)}\sum_d\frac{\rho_N(d)}{\phi(d)}
+O_{k,c,M}\!\left(
N^{-\alpha}\log N\sum_m|W_N(m)|
\right).
\]

Finally, since \(X_W^{(1)}\ge0\), conclusion (b) may be multiplied by it:

\[
\sum_d\frac{\rho_N(d)}{\phi(d)}
\le (K+o(1))\frac{C_N}{\log N}.
\]

Combining these estimates, and taking the distribution exponent one larger when necessary,

\[
\boxed{
\sum_{\substack{m<N\\N-m\text{ prime}}}W_N(m)
\le
(K+o(1))\frac{C_N}{\log N}X_W^{(1)}
+O_{A,W}\!\left(\frac N{\log^A N}\right).
}
\]

All unknown signed errors have been bounded above by their absolute values. No favorable sign is used.

### Order of limits

Fix \(k,c,\alpha,C,M\), the finite weight family, and a target error exponent \(A\). For each sufficiently large even \(N\), use the one coefficient \(\rho_N\) supplied for that \(N\). Apply (a), (b), (c), and the support lemma to that same coefficient. Only then let \(N\to\infty\) through even integers. No separate coefficient is selected for pointwise majorization, scalar density, or distribution.

For signed \(W\), the exact identities and absolute coprimality estimate remain valid. The physical upper does not follow automatically: multiplying \(R_N(q)\ge1\) by a negative weight reverses the inequality, and \(X_W^{(1)}\) may be negative. A positive envelope or positive/negative decomposition would have to be separately admissible and controlled by the source theorem.

---

## 6. Surviving moduli and prime slots

Let \(\pi_{<}(x)\) count primes strictly below \(x\).

- **Ambient possible support:**
  \[
  |D_N|=\sum_{d\le X}\mu^2(d)\mathbf1_{(d,N)=1}.
  \]
  The actual nonzero support is unknown and can be smaller.

- **Small sieve slots:**
  \[
  |\mathcal P_N|
  =
  \pi_{<}(N^{19/96})
  -
  \#\{\ell\mid N:\ell<N^{19/96}\},
  \]
  with distinct prime divisors counted once.

- **At \(n=0\):** every modulus in \(D_N\) survives the divisor condition.

- **At a prime \(q\):**
  \[
  \{d\in D_N:d\mid q\}
  =
  \{1\}\cup
  \begin{cases}
  \{q\},&q\le X,\ q\nmid N,\\
  \varnothing,&q>X\text{ or }q\mid N.
  \end{cases}
  \]
  Thus there are one or two possible modulus slots. If \(q<z\) and \(q\nmid N\), these are the two slots \(1,q\), but (a) only gives the right side \(0\); these are precisely the early primes removed above.

- **Coprimality at a labelled product \(m\):** only active prime slots
  \[
  L_m=\{\ell\mid m:\ell\nmid N,\ \ell\le X\}
  \]
  can remove ambient support moduli. There are at most \(k\) such slots. The exact possible-support count is
  \[
  \sum_{J\subseteq L_m}(-1)^{|J|}
  \sum_{\substack{e\le X/\prod_{\ell\in J}\ell\\
  \mu^2(e)=1\\
  (e,N\prod_{\ell\in J}\ell)=1}}1.
  \]
  This is inclusion-exclusion over at most \(2^k\) subsets. Actual nonzero \(\rho_N\)-moduli cannot be counted without the coefficient.

---

## 7. Higher-distribution comparison and dependency status

| quoted source or layer | quoted value | relation to \(599/1000\) | audit status |
|---|---:|---:|---|
| Lichtman, arXiv:2309.08522, Thm. 1.7 | \((5-7/32)/8=153/256=0.59765625\) before \(\epsilon\) | short by \(43/32000\) | quoted only; insufficient by itself |
| Pascadi, arXiv:2505.00653v2, Thm. 1.3 | \(5/8=0.625\) | exceeds by \(13/500\) | requires verification of the actual coefficient’s hypotheses |
| Pascadi specific upper linear-sieve case | \(3/5=0.6\) | exceeds by \(1/1000\) | requires the actual coefficient to be that specific sieve coefficient |
| Chan current-medium/supplementary proposition | \(599/1000\) | stated target | must be proved for the actual \(\rho_N\) |
| finite November ledger | \(K-E_{\mathrm{up},14}-2u>9.65\cdot10^{-8}\) | exact arithmetic | checked conditionally on the 26 cell assertions |
| one actual \(\rho_N\) for (a), (b), (c) | — | essential bridge | **not proved by the 22 numbers** |
| coprimality main-term repair | \(O_{k,c}(MN^{-\alpha}\log N)\) pointwise | no new exponent | proved above |
| physical upper | scalar main term plus errors | — | conditional on the simultaneous coefficient theorem |

The Lichtman and Pascadi statements are treated only as quoted primary-input claims; neither has been source-authenticated here. Pascadi’s larger exponents cannot silently replace Chan’s proposition. Lichtman’s quoted exponent is below the required support scale.

The first unverified analytic theorem is therefore the construction and analysis of one genuine integer-indexed \(\rho_N\) that simultaneously has the stated support, pointwise majorization, scalar upper bound, and moving-residue distribution estimate, with the finite certificate attached to that same coefficient. Once that theorem and the quoted cell bounds are granted, the repaired coprimality estimate removes the alleged need for a separate positive-product lemma.
