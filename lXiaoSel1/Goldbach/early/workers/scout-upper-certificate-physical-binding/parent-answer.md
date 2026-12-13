## 1. Finite upper ledger

All 26 operands are integers over the common denominator \(10^{14}\). I use only the frozen November constants stated in the question; neither October JSON headline is used.

### Base upper operands

| id | numerator |
|---:|---:|
| \(U_1\) | 668,896,321,070,235 |
| \(U_2\) | 76,020,940,667 |
| \(U_3\) | 11,960,259,849,166 |
| \(U_4\) | 12,313,775 |
| **sum** | **680,932,614,173,843** |

### Lower saving operands

| id | numerator | id | numerator |
|---:|---:|---:|---:|
| 1 | 3,507,783,546,602 | 12 | 500,857,555 |
| 2 | 1,005,163,763,573 | 13 | 50,721,206 |
| 3 | 136,378,695,993 | 14 | 11,743,733 |
| 4 | 96,281,257,455 | 15 | 94,105,689 |
| 5 | 4,209,783,419 | 16 | 1,543,640,141 |
| 6 | 3,908,979,560 | 17 | 590,010,094 |
| 7 | 1,525,398,138 | 18 | 1,304,343,681 |
| 8 | 187,855,687 | 19 | 357,686,854 |
| 9 | 387,157,212 | 20 | 37,235,787 |
| 10 | 236,377,744 | 21 | 97,705 \(I\) |
| 11 | 846,201,484 | 22 | 607,514 \(I\) |
|  |  | **sum** | **4,761,400,066,826** |

Here \(I\) marks the two gains which the prompt says are increments over an earlier same-parent bound, not full integrals.

Therefore

\[
E_{\rm up,14}
=\frac{680932614173843-4761400066826}{10^{14}}
=\frac{676171214107017}{10^{14}}
=6.76171214107017.
\]

The normalization is

\[
\frac{10^{14}}{1250000}=80,000,000,
\]

so

\[
K=\frac{8452171}{1250000}
=\frac{676173680000000}{10^{14}}.
\]

Hence

\[
K-E_{\rm up,14}
=\frac{2465892983}{10^{14}}.
\]

### Comparison with the stated analytic \(E_{\rm up}\)

Let

\[
E_{\rm up}
=\frac{9979702576710911234850619807816847864907359959}
 {1475913550962201227946780619099353215139840000}.
\]

Direct cross multiplication gives

\[
\begin{aligned}
&676171214107017
 \cdot1475913550962201227946780619099353215139840000\\
&\qquad-
10^{14}
 \cdot9979702576710911234850619807816847864907359959\\
&=
19,189,411,325,286,637,577,085,119,328,279,690,380,257,280,000>0.
\end{aligned}
\]

Thus the comparison is strict:

\[
E_{\rm up}<E_{\rm up,14}.
\]

### The two-\(u\) margin

Write

\[
u=\frac{a}{b},
\]

with

\[
a=145007961227048312210593427530128000784681,
\]

\[
b=11807308407697609823574244952794825721118720000.
\]

Since

\[
9.65\cdot10^{-8}=\frac{965}{10^{10}}
=\frac{9,650,000}{10^{14}},
\]

the exact numerator of the strict comparison is

\[
\begin{aligned}
Q
&=(2465892983-9650000)b-2a\,10^{14}\\
&=26,179,114,494,872,907,421,638,799,856,759,269,570,909,941,760,000>0.
\end{aligned}
\]

Consequently,

\[
K-E_{\rm up,14}-2u-\frac{965}{10^{10}}
=
\frac{Q}{10^{14}b}>0.
\]

So the claimed finite inequality follows exactly:

\[
E_{\rm up}<E_{\rm up,14},
\qquad
K-E_{\rm up,14}-2u>9.65\cdot10^{-8}.
\]

This is an upper ledger with both losses budgeted as \(+u\). No error is credited with a favorable nonpositive sign.

## 2. What is and is not checked about the 26 cells

The arithmetic directions are correct:

- If each listed base is a genuine upper bound, the four bases may be added.
- If each listed saving is a genuine lower bound, it may be subtracted.
- The two entries marked \(I\) may be added only as increments to the same earlier parent; they must not also be interpreted as full parent integrals.

From the supplied operands I have checked:

- all 22 saving numerators are positive;
- the four-base sum;
- the 22-saving sum;
- the subtraction;
- the common-denominator normalization;
- the exact \(E_{\rm up}<E_{\rm up,14}\) comparison;
- the exact two-\(u\) strict margin.

I have **not** independently checked any of the underlying \(4+22\) one-sided analytic cell bounds. The primary input calls the savings “certified,” but it supplies no cell domains, integral formulas, derivative bounds, interval enclosures, or parent identifiers. Thus, from the supplied text, the number of independently verified analytic cell inequalities is zero. The arithmetic is verified; the analytic certifications remain primary-input assertions.

Likewise, disjointness of the cells and the incremental interpretation of the last two gains are not encoded in the 26 integers. They cannot be verified by adding the numbers.

## 3. Reproducible exact-arithmetic code

No execution is claimed here. The following uses only `Fraction` and hard-coded primary-input integers.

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
    3507783546602,
    1005163763573,
    136378695993,
    96281257455,
    4209783419,
    3908979560,
    1525398138,
    187855687,
    387157212,
    236377744,
    846201484,
    500857555,
    50721206,
    11743733,
    94105689,
    1543640141,
    590010094,
    1304343681,
    357686854,
    37235787,
    97705,
    607514,
]

assert len(base) == 4
assert len(saving) == 22
assert all(x > 0 for x in saving)

B = sum(base)
S = sum(saving)
e14_num = B - S

assert B == 680_932_614_173_843
assert S == 4_761_400_066_826
assert e14_num == 676_171_214_107_017

E14 = F(e14_num, D)
K = F(8452171, 1250000)

assert E14 == F(676_171_214_107_017, D)
assert K - E14 == F(2_465_892_983, D)

eup_num = int(
    "9979702576710911234850619807816847864907359959"
)
eup_den = int(
    "1475913550962201227946780619099353215139840000"
)
Eup = F(eup_num, eup_den)

u_num = int(
    "145007961227048312210593427530128000784681"
)
u_den = int(
    "11807308407697609823574244952794825721118720000"
)
u = F(u_num, u_den)

# E14 - Eup, before reduction.
cross_e = e14_num * eup_den - D * eup_num

assert cross_e == (
    19_189_411_325_286_637_577_085_119_328_279_690_380_257_280_000
)
assert cross_e > 0
assert E14 - Eup == F(cross_e, D * eup_den)

# 9.65e-8 = 9,650,000 / 10^14.
margin = F(965, 10**10)
K_D = K * D
assert K_D.denominator == 1

delta_num = K_D.numerator - e14_num
q = (delta_num - 9_650_000) * u_den - 2 * u_num * D

assert q == (
    26_179_114_494_872_907_421_638_799_856_759_269_570_909_941_760_000
)
assert q > 0
assert K - E14 - 2*u - margin == F(q, D * u_den)

print("base sum       =", B)
print("saving sum     =", S)
print("E_up,14        =", E14)
print("E14-E_up cross =", cross_e)
print("strict q       =", q)
```

## 4. Finite signed toy: why one coefficient is essential

This is a logical-separation toy, not a counterexample to the asymptotic theorem. It deliberately uses a finite support cap of 21 rather than \(N^{599/1000}\).

Take

\[
N=26,\qquad z_{\rm toy}=4,
\]

and sieve prime slots

\[
\mathcal P=\{3\},
\]

since \(2\mid26\) and \(3\nmid26\). Let the ambient squarefree support be

\[
D=\{1,3,7,21\},
\]

all coprime to \(26\). Define two integer-valued signed arrays:

\[
\begin{array}{c|rrrr}
d&1&3&7&21\\ \hline
\alpha(d)&1&-1&1&0\\
\beta(d)&1&-1&-3&1
\end{array}
\]

### Pointwise test

The right side of (a) is \(1_{3\nmid n}\).

\[
\begin{array}{c|c|c|c}
\text{divisibility state}&1_{3\nmid n}&R_\alpha(n)&R_\beta(n)\\ \hline
3\nmid n,\ 7\nmid n&1&1&1\\
3\mid n,\ 7\nmid n&0&0&0\\
3\nmid n,\ 7\mid n&1&2&-2\\
3\mid n,\ 7\mid n&0&1&-2
\end{array}
\]

Thus \(\alpha\) satisfies the pointwise majorization. The \(\beta\)-array fails at \(n=7\) and \(n=21\), and also at \(n=0\):

\[
R_\beta(0)=1-1-3+1=-2.
\]

The aggregate values are

\[
\sum_d\frac{\alpha(d)}{\phi(d)}
=1-\frac12+\frac16=\frac23,
\]

and

\[
\sum_d\frac{\beta(d)}{\phi(d)}
=1-\frac12-\frac36+\frac1{12}=\frac1{12}.
\]

So aggregate density can be taken from \(\beta\), while pointwise majorization comes only from \(\alpha\).

Now let

\[
W(m)=1\qquad(1\le m\le21).
\]

The coprimality sums and residue sums are exactly

\[
\begin{array}{c|r|r|r|r}
d&X_W^{(d)}&\phi(d)&X_W^{(d)}/\phi(d)&
\sum_{m\equiv26\pmod d}W(m)\\ \hline
1&21&1&21&21\\
3&14&2&7&7\\
7&18&6&3&3\\
21&12&12&1&1
\end{array}
\]

Thus the distribution discrepancy in (c) is exactly zero for both arrays. Their summed sieve functionals are

\[
T_\alpha=21-7+3=17,
\]

\[
T_\beta=21-7-9+1=6.
\]

But

\[
26-m\in\{25,24,\ldots,5\}
\]

contains the seven primes

\[
5,7,11,13,17,19,23.
\]

Hence using pointwise majorization from \(\alpha\), but density and distribution from \(\beta\), would produce the false upper \(6<7\). No single coefficient array has simultaneously the properties being combined.

This toy also shows why one cannot simply factor out \(X_W(1)\) in the main term. For the same \(\alpha\),

\[
\sum_d\frac{\alpha(d)X_W^{(d)}}{\phi(d)}=17,
\]

whereas

\[
X_W(1)\sum_d\frac{\alpha(d)}{\phi(d)}
=21\cdot\frac23=14.
\]

The inequality \(17\le14\) is false. Signed coefficients make termwise replacement of \(X_W^{(d)}\) by \(X_W(1)\) invalid.

### Toy counts

- Ambient support moduli: \(4\), namely \(1,3,7,21\).
- Support prime slots: \(2\), namely \(3,7\).
- Sieve prime slots: \(1\), namely \(3\).
- Nonzero moduli for \(\alpha\): \(3\), namely \(1,3,7\).
- Nonzero moduli for \(\beta\): all \(4\).
- Pointwise-surviving coefficient arrays: exactly one, \(\alpha\).
- Physical prime slots \(N-m\): \(7\).
- Distribution discrepancies: zero in all four modulus rows.

## 5. What (a), (b), and (c) do give for one genuine \(\rho_N\)

Assume now that the theorem has supplied one and the same \(\rho_N\) in all three conclusions.

Let

\[
z=N^{19/96},\qquad
\mathcal P_N=\{l<z:l\ {\rm prime},\ l\nmid N\},
\qquad
P_N=\prod_{l\in\mathcal P_N}l.
\]

For a prime \(q\):

- If \(q\ge z\), no prime in \(\mathcal P_N\) divides \(q\), so (a) gives \(R_N(q)\ge1\).
- If \(q\mid N\), then \(q\) is excluded from \(\mathcal P_N\), and again \(R_N(q)\ge1\), even if \(q<z\).
- The only early prime cases not majorized automatically are primes \(q<z\) with \(q\nmid N\).

Thus, for nonnegative \(W_N\),

\[
\sum_{\substack{m<N\\N-m\ {\rm prime}}}W_N(m)
\le
\sum_{m<N}W_N(m)R_N(N-m)+E_{\rm early}.
\]

The early term is over \(N-m\) prime, \(N-m<z\), \(N-m\nmid N\). Under the stated bounded-label/product hypotheses, its natural bound is at most a polylogarithmic factor times \(N^{19/96}\), hence \(o(N/\log^A N)\) for every fixed \(A\). That bound still needs to be checked against the manuscript’s precise weight normalization.

For \(m=N\), the argument is \(N-m=0\). Every positive support modulus divides zero, and the finite convention gives

\[
R_N(0)=\sum_{d\in D_N}\rho_N(d)\ge0
\]

directly from (a). Therefore adding the \(m=N\) term to a nonnegative sieve majorant cannot create a false prime contribution.

### Exact residue expansion

Expanding the same \(\rho_N\) gives

\[
\begin{aligned}
\sum_m W_N(m)R_N(N-m)
&=\sum_m W_N(m)\sum_{d\mid N-m}\rho_N(d)\\
&=\sum_d\rho_N(d)
  \sum_{m\equiv N\pmod d}W_N(m).
\end{aligned}
\]

The residue is therefore \(N\bmod d\), not zero and not a fixed residue independent of \(N\). Conclusion (c), if proved for this same \(\rho_N\), gives

\[
\sum_m W_N(m)R_N(N-m)
=
\sum_d\frac{\rho_N(d)}{\phi(d)}X_W^{(d)}
+O_{A,W}\!\left(\frac{N}{\log^A N}\right),
\]

where

\[
X_W^{(d)}=\sum_{(m,d)=1}W_N(m)
\]

is a genuinely \(d\)-dependent coprimality sum. Labels must not be collapsed unless the weight definition itself has already aggregated them.

## 6. The valid positive-product consequence of (a)

Despite the signs of \(\rho_N\), (a) implies a useful positivity statement.

Set

\[
h(n)=\frac1{\phi(n)}
\]

and

\[
H_\rho(n)=\sum_{d\mid n}\frac{\rho(d)}{\phi(d)}.
\]

Since \(R=\rho*1\), Möbius inversion gives \(\rho=\mu*R\). Therefore

\[
H_\rho(n)
=\sum_{e\mid n}R(e)
 \sum_{k\mid n/e}\mu(k)h(ek).
\]

The inner kernel factors over primes. If \(p^a\parallel n\), its local factor is

\[
\begin{cases}
1-\dfrac1{p-1},&p\nmid e,\\[1ex]
\dfrac1{p^j},&p^j\parallel e,\quad j\ge1.
\end{cases}
\]

Indeed, in the second case,

\[
\frac1{\phi(p^j)}-\frac1{\phi(p^{j+1})}
=\frac1{p^j}.
\]

All local factors are nonnegative; the first is zero at \(p=2\) and positive for \(p>2\). Since (a) gives \(R(e)\ge0\) for every \(e\),

\[
H_\rho(n)\ge0
\]

for every positive integer \(n\).

Consequently,

\[
\begin{aligned}
\sum_d\frac{\rho(d)}{\phi(d)}X_W^{(d)}
&=\sum_d\frac{\rho(d)}{\phi(d)}
   \sum_{(m,d)=1}W(m)\\
&=\sum_m W(m)\sum_{d\mid m}\frac{\rho(d)}{\phi(d)}\\
&=\sum_m W(m)H_\rho(m).
\end{aligned}
\]

This is the precise positive-product consequence that can be obtained from (a), with the coprimality in \(X_W^{(d)}\) handled exactly. It does not require \(\rho(d)\ge0\).

It does, however, require \(W\ge0\) to infer positivity or to replace \(W\) by a positive envelope.

## 7. Strict residual after positivity

Conclusion (b) is the scalar inequality

\[
\sum_d\frac{\rho_N(d)}{\phi(d)}
\le (K+o(1))\frac{C_N}{\log N}.
\]

The weighted main term is

\[
M_N(W,\rho)
=\sum_d\frac{\rho_N(d)}{\phi(d)}X_W^{(d)}.
\]

Because \(X_W^{(d)}\) depends on \(d\), and \(\rho_N\) is signed, (b) does not by itself imply

\[
M_N(W,\rho)
\le X_W^{(1)}
\sum_d\frac{\rho_N(d)}{\phi(d)}.
\]

The toy above explicitly disproves that implication: \(17>14\).

Therefore the manuscript still needs a quantitative positive-product majorant or Euler-factor lemma that bounds the actual \(M_N(W,\rho)\) by the scalar functional represented by \(E_{\rm up}\), with the relevant realization and approximation losses. The stated polylog mixed-Euler-derivative and geometric hypotheses may be intended for that lemma, but the supplied three conclusions do not contain its inequality.

The residual is therefore strict:

\[
\boxed{\text{(a)+(b)+(c) as quoted give the expansion and positivity, but not the required quantitative weighted main-term upper bound.}}
\]

## 8. Large-prime slots and surviving moduli

Let

\[
X=N^{599/1000}.
\]

The ambient possible support is

\[
D_N=\{d\le X:\mu^2(d)=1,\ (d,N)=1\},
\]

so its exact cardinality is

\[
|D_N|
=\sum_{d\le X}\mu^2(d)1_{(d,N)=1}.
\]

The actual support is only the subset on which \(\rho_N(d)\ne0\), which is not supplied.

For a fixed prime \(l\), the possible support moduli divisible by \(l\) are exactly

\[
D_{N,l}
=\{le:e\le X/l,\ \mu^2(e)=1,\ (e,lN)=1\}.
\]

Hence

\[
|D_{N,l}|
=
\sum_{\substack{e\le X/l\\(e,lN)=1}}\mu^2(e),
\]

and this is zero if \(l>X\) or \(l\mid N\). No other moduli are omitted.

Using \(|\rho_N(d)|\le M\),

\[
\begin{aligned}
\sum_{\substack{d\in D_N\\l\mid d}}
\frac{|\rho_N(d)|}{\phi(d)}
&\le
\frac{M}{l-1}
\sum_{\substack{e\le X/l\\\mu^2(e)=1\\(e,lN)=1}}
\frac1{\phi(e)}\\
&\ll \frac{M\log N}{l-1}.
\end{aligned}
\]

Thus for \(l\ge N^\alpha\), there is no factor \(N^{599/1000}\) to pay. If \(l>X\), the sum is exactly zero.

Other exact counts implied by the pointwise statement are:

- At \(n=0\), every modulus in \(D_N\) survives the divisor condition \(d\mid0\).
- For a prime \(q\), the only possible surviving divisors are \(1\), and \(q\) itself when \(q\le X\) and \(q\nmid N\):
  \[
  R_N(q)=\rho_N(1)+
  \begin{cases}
  \rho_N(q),&q\le X,\ q\nmid N,\\
  0,&q>X\text{ or }q\mid N.
  \end{cases}
  \]
- For a labelled product of at most \(k\) prime slots, there are at most \(2^k\) squarefree divisor slots before applying the cutoff and \((d,N)=1\); repeated prime slots only reduce that number.

The small sieve-prime slot count is

\[
\pi(N^{19/96})
-\#\{l\mid N:l<N^{19/96}\},
\]

with distinct prime divisors counted once.

The supplied 22-number certificate contains no modulus labels or prime-slot labels, so no finer finite count from its cells can be reproduced from the operands alone.

## 9. Higher-distribution comparison

| source | quoted exponent | relation to \(599/1000\) | audit consequence |
|---|---:|---:|---|
| Lichtman, arXiv:2309.08522, Thm. 1.7 | \(153/256=0.59765625\) before \(\epsilon\) | short by \(43/32000=0.00134375\) | cannot by itself cover support through \(N^{599/1000}\) |
| Pascadi, arXiv:2505.00653v2, Thm. 1.3, triply well-factorable case | \(5/8=0.625\) | exceeds by \(13/500\) | requires the actual \(\rho_N\) to satisfy the stated well-factorability hypotheses |
| Pascadi, specific upper linear-sieve case | \(3/5=0.6\) | exceeds by \(1/1000\) | requires the actual \(\rho_N\) to be that specific upper linear-sieve coefficient; implied constants depend on the fixed \(a\) |
| Chan’s claimed current-medium proposition plus supplementary decomposition | target \(599/1000\) | exactly the stated support scale | must be proved for the actual coefficient; it is not supplied by the finite ledger |

Neither named theorem may silently be substituted for Chan’s proposition. Lichtman’s quoted exponent is too short. Pascadi’s theorem is potentially above the cutoff, but only after verifying its hypotheses for the actual integer-indexed coefficient and tracking its constants.

## 10. Dependency table

| layer | exact dependency | status |
|---|---|---|
| normalization | common denominator \(10^{14}\); \(K=8452171/1250000\) | checked |
| chronology | frozen November operands only | checked; October JSON values not used |
| 4 base bounds | true base cell \(\le U_i\) | arithmetic operands checked; analytic bounds not independently checked |
| 22 savings | true saving \(\ge L_j\) | arithmetic operands checked; analytic bounds not independently checked |
| cell bookkeeping | disjoint cells or valid same-parent increments | asserted in prompt; not encoded or independently checked |
| finite aggregation | \(E_{\rm up,14}=676171214107017/10^{14}\) | checked |
| analytic rational comparison | \(E_{\rm up}<E_{\rm up,14}\) | checked exactly |
| upper margin | \(K-E_{\rm up,14}-2u>9.65\cdot10^{-8}\) | checked exactly |
| single coefficient | one actual \(\rho_N\) simultaneously satisfies support, (a), (b), (c) | **first unverified analytic theorem** |
| actual coefficient identity | the vector in (a) is exactly the vector whose functional is bounded by the finite certificate | unverified |
| positive-product positivity | \(H_\rho(n)=\sum_{d\mid n}\rho(d)/\phi(d)\ge0\) | follows from (a) |
| weighted main term | \(\sum_d\rho(d)X_W^{(d)}/\phi(d)\) bounded by the certified scalar functional | missing from the quoted (a)(b)(c); requires a separate lemma |
| distribution | aggregate residue discrepancy for the same \(\rho_N\) | assumed in (c); proof not supplied |
| \(N-m=0\) | \(R_N(0)\ge0\) | follows from (a) |
| early primes | prime differences below \(N^{19/96}\), not dividing \(N\) | must be removed/bounded separately |
| error signs | realization and approximation errors budgeted as \(+u,+u\) | finite arithmetic checked; no favorable sign assumed |
| physical constant | use the same \(\rho_N\), exact \(X_W^{(d)}\), moving residue \(N\bmod d\), and correct \(C_N\) normalization | conditional on the two unresolved analytic gates |
| Chen lower count/bad-count assumption | not used in this audit | independent |

## Bottom line

The finite upper arithmetic is internally consistent:

\[
E_{\rm up}<E_{\rm up,14},
\qquad
E_{\rm up}+2u<K
\]

with more than the stated \(9.65\cdot10^{-8}\) margin after the two positive \(u\)-losses.

What is not proved by those numbers is the analytic bridge to one genuine integer-indexed sieve coefficient. The first unverified analytic step is Chan’s own current-medium/supplementary proposition establishing that the same \(\rho_N\) is used in (a), (b), and (c), and that the certified functional is the functional of that actual coefficient.

Even after granting that proposition, the quoted conclusions provide positivity of the product divisor sums but not, by themselves, the required quantitative bound for the \(d\)-dependent main term. A separate positive-product majorant/Euler-factor lemma is necessary. The finite 22-number computation does not prove that lemma, the higher-distribution proposition, the weight distribution estimate, or the physical upper bound.
