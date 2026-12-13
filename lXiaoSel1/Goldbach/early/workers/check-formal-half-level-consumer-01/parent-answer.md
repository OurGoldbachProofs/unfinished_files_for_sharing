## Verdict

There is no missing condition in the requested **positive-excess** assembly. The two pinned declarations cover the large-\(r\), coprime, nonsquare part of \(B_b(N)\), and the remaining cases are elementary:

1. \(r<N^\tau\);
2. \(r=q\);
3. \(\gcd(rq,N)>1\).

The exact split at \(p=(1-\varepsilon)N\), the strict \(r<q\) in the sources, and the inequalities \(q^b<r\le q\) are all compatible.

One scope correction is essential: the result proved below is

\[
\forall\delta>0\;\exists N_0\;\forall N\ge N_0,\quad
B_b(N)\le \bigl(8\log(1/b)+\delta\bigr)\Theta(N),
\]

not an eventual bound with \(\delta=0\). The optional comparison with Li's theorem does not need \(\delta=0\); one can choose a small positive rational excess, for example \(\delta=1/1000\).

This is only a consumer assembly of the two public terminal statements. It does not replay the BV/sieve argument and is not a second analytic mechanism.

---

## 1. Quantifier and parameter ledger

Fix

\[
\frac12<b<1,\qquad \delta>0.
\]

Set

\[
a=1+b,\qquad
\beta=\frac{b}{1+b}=\frac{a-1}{a}.
\]

Then

\[
\frac32<a<2,\qquad \frac13<\beta<\frac12.
\]

Choose \(\varepsilon>0\) so small that

\[
\varepsilon<
\min\left\{
\frac1{10},
\frac{\beta}{3},
\beta-\frac13
\right\},
\]

and also so small that, with

\[
\tau=\beta-\varepsilon,
\]

one has

\[
(8+9\varepsilon)
\log\frac{1-\tau}{\tau}
<
8\log\frac1b+\frac{\delta}{4}.
\tag{1}
\]

This is possible because

\[
\tau\longrightarrow\beta
\]

and

\[
\log\frac{1-\beta}{\beta}
=
\log\frac{1/(1+b)}{b/(1+b)}
=
\log\frac1b,
\]

so

\[
(8+9\varepsilon)\log\frac{1-(\beta-\varepsilon)}
{\beta-\varepsilon}
\longrightarrow 8\log\frac1b.
\]

The displayed source hypotheses then hold:

- Chen:
  \[
  \frac13<\tau<\frac12,\qquad
  0<\varepsilon<\frac1{10}.
  \]
  The upper inequality is automatic because
  \(\tau<\beta<1/2\).

- Endpoint:
  \[
  \frac32<a<2,\qquad
  0<\varepsilon<
  \min\left\{\frac1{10},\frac{a-1}{3a}\right\},
  \]
  since
  \[
  \frac{a-1}{3a}=\frac{\beta}{3}.
  \]

Set

\[
\eta=\frac{\delta}{8},
\]

so that the two source error terms contribute \(2\eta=\delta/4\).

Finally define

\[
\kappa
=
\tau\left(1+\frac1b\right)
=
1-\varepsilon\left(1+\frac1b\right)<1.
\tag{2}
\]

In fact \(\kappa>0\), since \(b>1/2\), \(1+1/b<3\), and \(\varepsilon<1/10\).

The eventual thresholds will be chosen in this order:

\[
N_C=N_C(\tau,\varepsilon,\eta),\qquad
N_P=N_P(a,\varepsilon,\eta),
\]

from the two public declarations, followed by a uniform elementary-error threshold \(N_E\). Then take

\[
N_0=\max\{N_C,N_P,N_E,3\}.
\]

No parameter is chosen depending on \(N\).

---

## 2. Combining the two public upper bounds

Let \(U_C(N)\) be exactly the set in `ChenG3SwitchedUpper`, and let \(U_P(N)\) be exactly the set in `PandingEndpointBound`, with the common \(\tau=\beta-\varepsilon\).

The endpoint clauses are exactly complementary:

\[
p<(1-\varepsilon)N
\quad\text{in }U_C,
\]

and

\[
(1-\varepsilon)N\le p
\quad\text{in }U_P.
\]

There is no gap or duplicated endpoint. Both retain \(2\le p<N\).

For every even \(N\) beyond the two source thresholds,

\[
\begin{aligned}
|U_C(N)|
&\le
\left(8\log\frac{1-\tau}{\tau}+\eta\right)\Theta(N),\\
|U_P(N)|
&\le
\left(9\varepsilon\log\frac{1-\tau}{\tau}+\eta\right)\Theta(N).
\end{aligned}
\]

Hence

\[
|U_C(N)|+|U_P(N)|
\le
\left(
(8+9\varepsilon)\log\frac{1-\tau}{\tau}
+2\eta
\right)\Theta(N).
\tag{3}
\]

Both are cardinalities of distinct first primes \(p\), not counts of \((p,r,q)\) tuples.

---

## 3. Exhaustion of \(B_b(N)\)

Let

\[
B_b(N)=
\#\left\{
p<N:
\begin{array}{l}
p\text{ prime},\\
N-p=rq,\quad r,q\text{ prime},\\
q^b<r\le q
\end{array}
\right\}.
\]

For a given \(p\), choose any witnessing pair \((r,q)\). No uniqueness is needed. The following union is exhaustive:

\[
B_b(N)\subseteq
S(N)\cup Q(N)\cup G(N)\cup U_C(N)\cup U_P(N),
\tag{4}
\]

where:

- \(S\): a witness has \(r<N^\tau\);
- \(Q\): a witness has \(r=q\);
- \(G\): a witness has \(\gcd(rq,N)>1\);
- otherwise the chosen witness satisfies
  \[
  r<q,\qquad N^\tau\le r,\qquad \gcd(rq,N)=1,
  \]
  and the exact \(p\)-endpoint split puts \(p\) in \(U_C\) or \(U_P\).

The sets need not be disjoint; the cardinality union bound is sufficient. Because every set is a set of primes \(p\), multiple witnesses cannot cause tuple overcounting.

### 3.1. Small \(r\)

Suppose

\[
r<N^\tau,\qquad q^b<r.
\]

Since \(q,r\) are positive and \(b>0\),

\[
q<r^{1/b}<N^{\tau/b}.
\]

Therefore

\[
rq<N^\tau N^{\tau/b}
=N^{\tau(1+1/b)}
=N^\kappa,
\]

using (2). Thus

\[
p=N-rq>N-N^\kappa.
\]

Consequently every such \(p\) is an integer in the interval

\[
(N-N^\kappa,N),
\]

so, uniformly in the representation,

\[
|S(N)|\le \lceil N^\kappa\rceil+1.
\tag{5}
\]

This does not count semiprime representations; it only counts possible integer values of \(p\).

### 3.2. Squares

If \(r=q\), then

\[
N-p=q^2.
\]

Distinct \(q\)'s give distinct \(q^2\)'s and hence distinct \(p=N-q^2\). Since \(p\ge2\),

\[
q^2<N,
\]

so \(q<\sqrt N\). Therefore

\[
|Q(N)|\le \sqrt N+1.
\tag{6}
\]

This is exactly the part excluded by the sources' strict condition \(r<q\).

### 3.3. Non-coprime representations

Suppose

\[
\gcd(rq,N)>1.
\]

Choose a prime \(\ell\mid \gcd(rq,N)\). Since \(r,q\) are prime, \(\ell=r\) or \(\ell=q\), hence \(\ell\mid rq\). Also \(\ell\mid N\), so

\[
\ell\mid N-rq=p.
\]

As \(p\) is prime, \(p=\ell\). Therefore

\[
p\mid N.
\]

Thus every such distinct \(p\) is a distinct prime divisor of \(N\), and

\[
|G(N)|\le \omega(N).
\tag{7}
\]

Moreover,

\[
2^{\omega(N)}\le N,
\]

because the product of the distinct prime divisors of \(N\) divides \(N\) and is at least \(2^{\omega(N)}\). Hence

\[
\omega(N)\le \log_2 N
=\frac{\log N}{\log 2}.
\tag{8}
\]

This remains valid for primorial-like \(N\); in fact such \(N\) only make the crude bound closer to the true maximal order of \(\omega(N)\).

---

## 4. Uniform control of \(\Theta(N)\)

Write

\[
C_N=C_2
\prod_{\substack{\ell\mid N\\ \ell>2}}
\frac{\ell-1}{\ell-2}.
\]

The product defining

\[
C_2=\prod_{p>2}\left(1-\frac1{(p-1)^2}\right)
\]

is positive. Indeed,

\[
\sum_{p>2}\frac1{(p-1)^2}
\le
\sum_{m\ge2}\frac1{(m-1)^2}<\infty,
\]

and all factors are strictly positive. The standard positive-product criterion therefore gives \(C_2>0\).

Every finite factor in \(C_N\) is greater than \(1\):

\[
\frac{\ell-1}{\ell-2}>1
\qquad(\ell>2).
\]

Therefore, uniformly in \(N\),

\[
C_N\ge C_2>0.
\tag{9}
\]

For \(N\ge2\),

\[
\Theta(N)
=
C_N\frac{N}{(\log N)^2}
\ge
C_2\frac{N}{(\log N)^2}.
\tag{10}
\]

This is the only uniform estimate needed. No upper bound for \(C_N\) is required, so primorial-like even integers cause no problem.

From (5), (6), (7), and (8), the total elementary contribution is bounded by

\[
E(N)
\le
N^\kappa+\sqrt N+\frac{\log N}{\log2}+4
\]

after absorbing ceilings and constants. By (10),

\[
\frac{N^\kappa}{\Theta(N)}
\le
\frac1{C_2}N^{\kappa-1}(\log N)^2\longrightarrow0,
\]

\[
\frac{\sqrt N}{\Theta(N)}
\le
\frac1{C_2}N^{-1/2}(\log N)^2\longrightarrow0,
\]

and

\[
\frac{\log N}{\Theta(N)}
\le
\frac1{C_2}\frac{(\log N)^3}{N}\longrightarrow0.
\]

Thus

\[
E(N)=o(\Theta(N))
\]

uniformly along all integers, hence along all even integers. Choose \(N_E\) so that

\[
E(N)\le \frac{\delta}{4}\Theta(N)
\qquad(N\ge N_E).
\tag{11}
\]

---

## 5. Final estimate

For every even \(N\ge N_0\), (3), (4), (11), (1), and \(2\eta=\delta/4\) give

\[
\begin{aligned}
B_b(N)
&\le
E(N)+|U_C(N)|+|U_P(N)|\\
&\le
\frac{\delta}{4}\Theta(N)
+
\left(
(8+9\varepsilon)\log\frac{1-\tau}{\tau}
+\frac{\delta}{4}
\right)\Theta(N)\\
&<
\left(
8\log\frac1b+
\frac{\delta}{4}+
\frac{\delta}{4}+
\frac{\delta}{4}
\right)\Theta(N)\\
&<
\left(8\log\frac1b+\delta\right)\Theta(N).
\end{aligned}
\]

Therefore

\[
\boxed{
\forall \frac12<b<1,\ \forall\delta>0,\ \exists N_0,\
\forall N\ge N_0,\ N\ \text{even},
\quad
B_b(N)\le
\left(8\log\frac1b+\delta\right)\Theta(N).
}
\]

---

## 6. Implementable Lean skeleton

The following is an interface skeleton, not a claimed compiled file. The `sorry` markers are deliberate proof obligations corresponding to the paper proof above. The definitions of `ChenSet` and `EndSet` copy the displayed source predicates, including the exact endpoint inequalities.

```lean
import Conjectures.Goldbach.ChenG3SwitchedUpper
import Conjectures.Goldbach.PandingEndpointBound

namespace M78

open Classical
open scoped BigOperators

noncomputable def C2 : ℝ :=
  ∏' p : Nat.Primes,
    if 2 < p.1 then
      1 - 1 / ((p.1 : ℝ) - 1) ^ 2
    else 1

noncomputable def Theta (N : ℕ) : ℝ :=
  (C2 *
    ∏ p ∈ N.primeFactors.filter (2 < ·),
      (((p : ℝ) - 1) / ((p : ℝ) - 2))) *
    (N : ℝ) / (Real.log (N : ℝ)) ^ 2

/-- The prime-factor predicate used in `B_b`. -/
def Rep (b : ℝ) (N p r q : ℕ) : Prop :=
  r.Prime ∧ q.Prime ∧
  (q : ℝ) ^ b < (r : ℝ) ∧
  r ≤ q ∧
  N - p = r * q

noncomputable def BSet (b : ℝ) (N : ℕ) : Finset ℕ :=
  (Finset.Ico (2 : ℕ) N).filter fun p : ℕ =>
    p.Prime ∧ ∃ r q : ℕ, Rep b N p r q

/-- Exact predicate from `ChenG3SwitchedUpper`. -/
noncomputable def ChenSet (τ ε : ℝ) (N : ℕ) : Finset ℕ :=
  (Finset.Ico (2 : ℕ) N).filter fun p : ℕ =>
    p.Prime ∧
    (p : ℝ) < (1 - ε) * (N : ℝ) ∧
    ∃ r q : ℕ,
      r.Prime ∧ q.Prime ∧ r < q ∧
      (N : ℝ) ^ τ ≤ (r : ℝ) ∧
      Nat.Coprime (r * q) N ∧
      N - p = r * q

/-- Exact predicate from `PandingEndpointBound`. -/
noncomputable def EndSet (τ ε : ℝ) (N : ℕ) : Finset ℕ :=
  (Finset.Ico (2 : ℕ) N).filter fun p : ℕ =>
    p.Prime ∧
    (1 - ε) * (N : ℝ) ≤ (p : ℝ) ∧
    ∃ r q : ℕ,
      r.Prime ∧ q.Prime ∧ r < q ∧
      (N : ℝ) ^ τ ≤ (r : ℝ) ∧
      Nat.Coprime (r * q) N ∧
      N - p = r * q

noncomputable def SmallSet (b τ : ℝ) (N : ℕ) : Finset ℕ :=
  (Finset.Ico (2 : ℕ) N).filter fun p : ℕ =>
    p.Prime ∧
    ∃ r q : ℕ, Rep b N p r q ∧ (r : ℝ) < (N : ℝ) ^ τ

noncomputable def SquareSet (b : ℝ) (N : ℕ) : Finset ℕ :=
  (Finset.Ico (2 : ℕ) N).filter fun p : ℕ =>
    p.Prime ∧
    ∃ r q : ℕ, Rep b N p r q ∧ r = q

noncomputable def GcdSet (b : ℝ) (N : ℕ) : Finset ℕ :=
  (Finset.Ico (2 : ℕ) N).filter fun p : ℕ =>
    p.Prime ∧
    ∃ r q : ℕ,
      Rep b N p r q ∧ ¬ Nat.Coprime (r * q) N

lemma C2_pos : 0 < C2 := by
  /-
  Compare the logarithms/deficits with the convergent series
  ∑ n ≥ 1, 1/n² and use the positive infinite-product criterion.
  -/
  sorry

lemma Theta_lower {N : ℕ} (hN : 2 ≤ N) :
    C2 * (N : ℝ) / (Real.log (N : ℝ)) ^ 2 ≤ Theta N := by
  /-
  Every finite factor is ≥ 1, hence the finite product is ≥ 1.
  Use `C2_pos`.
  -/
  sorry

lemma card_small_le
    {b τ κ : ℝ} {N : ℕ}
    (hb : 0 < b) (hN : 2 ≤ N)
    (hκ : κ = τ * (1 + 1 / b)) :
    ((SmallSet b τ N).card : ℝ) ≤
      (Nat.ceil ((N : ℝ) ^ κ) : ℝ) + 1 := by
  /-
  From q^b < r and r < N^τ derive
  rq < N^(τ(1+1/b)) = N^κ.
  Hence N - N^κ < p < N.
  -/
  sorry

lemma card_square_le {b : ℝ} {N : ℕ} :
    ((SquareSet b N).card : ℝ) ≤ Real.sqrt (N : ℝ) + 1 := by
  /-
  If r = q, then q² = N - p < N. The map q ↦ N - q² is injective.
  -/
  sorry

lemma card_gcd_le {b : ℝ} {N : ℕ} (hN : 2 ≤ N) :
    ((GcdSet b N).card : ℝ) ≤
      Real.log (N : ℝ) / Real.log 2 + 1 := by
  /-
  A prime divisor ℓ of gcd(rq,N) divides p = N-rq.
  Since p is prime, p = ℓ and p ∣ N.
  Bound the number of distinct prime factors by log₂ N.
  -/
  sorry

lemma exists_error_threshold
    {κ δ : ℝ} (hκ : κ < 1) (hδ : 0 < δ) :
    ∃ NE : ℕ, ∀ N : ℕ, NE ≤ N →
      (N : ℝ) ^ κ + Real.sqrt (N : ℝ) +
        Real.log (N : ℝ) / Real.log 2 + 4
        ≤ δ / 4 * Theta N := by
  /-
  Use `Theta_lower`; the three ratios are respectively
  N^(κ-1) log²N, N^(-1/2) log²N, and log³N/N.
  -/
  sorry

lemma exists_epsilon
    {b δ : ℝ}
    (hb : 1 / 2 < b) (hb1 : b < 1) (hδ : 0 < δ) :
    ∃ ε : ℝ,
      0 < ε ∧
      ε < 1 / 10 ∧
      ε < b / (3 * (1 + b)) ∧
      1 / 3 < b / (1 + b) - ε ∧
      (8 + 9 * ε) *
          Real.log
            ((1 - (b / (1 + b) - ε)) /
             (b / (1 + b) - ε))
        < 8 * Real.log (1 / b) + δ / 4 := by
  /-
  The first four conditions follow from
  1/3 < β < 1/2 and β/3 > 0.
  The last follows from continuity at ε = 0.
  -/
  sorry

lemma public_upper_sum
    {b ε η : ℝ}
    (hb : 1 / 2 < b) (hb1 : b < 1)
    (hε0 : 0 < ε) (hε10 : ε < 1 / 10)
    (hεP : ε < b / (3 * (1 + b)))
    (hτ : 1 / 3 < b / (1 + b) - ε)
    (hη : 0 < η) :
    let τ := b / (1 + b) - ε
    ∃ NP : ℕ, ∀ N : ℕ, NP ≤ N → Even N →
      (((ChenSet τ ε N).card : ℝ) +
       ((EndSet τ ε N).card : ℝ)) ≤
        (((8 + 9 * ε) * Real.log ((1 - τ) / τ) + 2 * η) *
          Theta N) := by
  /-
  Instantiate:
    ChenG3SwitchedUpper τ ε η
  and
    PandingEndpointBound (1+b) ε η.

  For the second theorem, prove
    ((1+b)-1)/(1+b) = b/(1+b)
  and transport its local τ.  Unfold the source lets to `C2` and
  `Theta`, then take the maximum of the two returned thresholds.
  -/
  sorry

lemma BSet_subset_union
    (b τ ε : ℝ) (N : ℕ) :
    BSet b N ⊆
      SmallSet b τ N ∪
      SquareSet b N ∪
      GcdSet b N ∪
      (ChenSet τ ε N ∪ EndSet τ ε N) := by
  /-
  For p ∈ BSet choose a witness r,q.

  First split on Nat.Coprime (r*q) N.
  If coprime, split on r = q.
  If r ≠ q, Nat r ≤ q gives r < q.
  Then split on r < N^τ.
  In the remaining case split on
    p < (1-ε)N  versus  (1-ε)N ≤ p.
  -/
  sorry

theorem half_level_upper
    (b δ : ℝ)
    (hb : 1 / 2 < b) (hb1 : b < 1) (hδ : 0 < δ) :
    ∃ N₀ : ℕ, ∀ N : ℕ, N₀ ≤ N → Even N →
      ((BSet b N).card : ℝ) ≤
        (8 * Real.log (1 / b) + δ) * Theta N := by
  obtain ⟨ε, hε0, hε10, hεP, hτ, hA⟩ :=
    exists_epsilon hb hb1 hδ
  let β : ℝ := b / (1 + b)
  let τ : ℝ := β - ε
  let κ : ℝ := 1 - ε * (1 + 1 / b)
  let η : ℝ := δ / 8
  obtain ⟨NP, hNP⟩ :=
    public_upper_sum hb hb1 hε0 hε10 hεP hτ
      (by dsimp [η]; linarith)
  obtain ⟨NE, hNE⟩ :=
    exists_error_threshold
      (κ := κ)
      (δ := δ)
      (by
        dsimp [κ]
        have : 0 < ε * (1 + 1 / b) := by positivity
        linarith)
      hδ
  refine ⟨max (max NP NE) 3, ?_⟩
  intro N hN hEven
  have hsub := BSet_subset_union b τ ε N
  have hcard :
      ((BSet b N).card : ℝ) ≤
        ((SmallSet b τ N).card : ℝ) +
        ((SquareSet b N).card : ℝ) +
        ((GcdSet b N).card : ℝ) +
        ((ChenSet τ ε N).card : ℝ) +
        ((EndSet τ ε N).card : ℝ) := by
    /-
    Apply `Finset.card_le_card` to `hsub`, followed repeatedly by
    `Finset.card_union_le`; then cast the cardinality inequalities
    from ℕ to ℝ.
    -/
    sorry
  have hsmall := card_small_le
    (τ := τ) (κ := κ) (N := N)
    (by linarith) (by omega)
    (by
      dsimp [κ, τ, β]
      ring)
  have hsquare := card_square_le (b := b) (N := N)
  have hgcd := card_gcd_le (b := b) (N := N) (by omega)
  have herr := hNE N (le_trans (le_max_right _ _) hN)
  have hpub := hNP N (le_trans (le_max_left _ _) hN) hEven
  /-
  The remaining arithmetic uses:
    2η = δ/4,
    hA,
    hsmall, hsquare, hgcd, herr, and hpub.
  `linarith` after substituting the common `Theta N` factors
  should close the numerical inequality.
  -/
  sorry

end M78
```

The most direct implementation of `public_upper_sum` is:

```lean
Conjectures.Goldbach.ChenG3SwitchedUpper τ ε η
  hτ hτupper hε0 hε10 hη
```

and

```lean
Conjectures.Goldbach.PandingEndpointBound (1 + b) ε η
  haLower haUpper hε0 hεEndpoint hη
```

with a proof that its local

```lean
((1 + b) - 1) / (1 + b) - ε
```

equals the common `τ`. The source-local `C2`, `Theta`, and `Classical.propDecidable` lets then need only be unfolded or discharged by `simpa`/`convert`.

---

## 7. Optional comparison with Li's Theorem 1.1

Take

\[
b=\frac{391}{500}=0.782.
\]

Then

\[
1+b=\frac{891}{500}=1.782.
\]

Since \(q^b<r\) is the strict upper-factor condition, its complement in the sorted two-prime-factor class is

\[
r\le q^{391/500},
\]

or, for positive \(r,q\),

\[
r^{500}\le q^{391}.
\]

Thus the parameter arithmetic agrees with the proposed \(G(891/500)\) relation.

### 7.1. Prime remainders and the unit

If \(N-p=q\) is prime, its sorted “at most two factors” representation is conventionally

\[
N-p=1\cdot q.
\]

It belongs to the complementary class because

\[
1^{500}=1\le q^{391}.
\]

Thus prime remainders should not be subtracted from \(D_{12}-B_b\); they are precisely the \(r=1\) cases.

If the convention includes the unit remainder \(N-p=1\), omitting it changes the count by at most one, corresponding to the single possible prime \(p=N-1\). This one-point discrepancy is harmless only after using \(\Theta(N)\to\infty\).

### 7.2. Normalization

The Lean-side normalization is

\[
\Theta(N)=C_N\frac{N}{(\log N)^2},
\qquad
C_N=C_2\prod_{\substack{\ell\mid N\\\ell>2}}
\frac{\ell-1}{\ell-2},
\]

with no factor \(2\). The comparison is valid only if Li's quoted constant \(1.9728\) uses this same unweighted, distinct-first-prime normalization. On the supplied description it does. This is not established by either Lean declaration and should be checked against the paper's displayed definition. If the paper used \(2C_2\), the coefficient would have to be rescaled before comparison.

### 7.3. A positive-excess choice is enough

The exact zero-excess statement is not supplied. Instead choose

\[
\delta=\frac1{1000}.
\]

For a rigorous elementary bound, put

\[
x=\frac{500-391}{500+391}=\frac{109}{891}.
\]

Then

\[
\log\frac{500}{391}
=
2\operatorname{arctanh}x
=
2\sum_{k\ge0}\frac{x^{2k+1}}{2k+1}.
\]

Since the denominators after the first term are at least \(3\),

\[
\log\frac{500}{391}
\le
2\left(
x+\frac{x^3}{3(1-x^2)}
\right).
\]

For \(x=109/891\), the right side is

\[
\frac{218}{891}
+
\frac{1\,295\,029}{1\,045\,143\,000},
\]

and direct rational comparison gives

\[
\frac{218}{891}
+
\frac{1\,295\,029}{1\,045\,143\,000}
<
\frac{9859}{40000}.
\]

Therefore

\[
8\log\frac{500}{391}
<
8\cdot\frac{9859}{40000}
=
1.9718,
\]

and hence

\[
8\log\frac{500}{391}+\frac1{1000}
<
1.9728.
\]

Numerically,

\[
8\log\frac{500}{391}\approx1.96720431,
\]

so the residual after choosing \(\delta=1/1000\) is approximately

\[
1.9728-1.96720431-0.001
\approx 0.00459569>0.
\]

Thus, conditional on the imported theorem

\[
D_{12}(N)\ge1.9728\,\Theta(N)
\]

with identical normalization, the positive-excess Lean assembly gives, eventually,

\[
D_{12}(N)-B_{391/500}(N)
\ge
c\,\Theta(N)
\]

for an explicit \(c>0\). If the unit is omitted, the right side becomes at worst \(c\Theta(N)-1\), which is still positive eventually because \(C_N\ge C_2>0\) implies \(\Theta(N)\to\infty\).

This is only a conditional link to the imported analytic lower bound. Li's theorem is not present in either Lean declaration, and nothing here implies the full target \(G(1)\).

---

## 8. Source, CI, and scope ledger

- **Public source statements/proof terms:** The two declarations and source hashes were supplied in the prompt. Their proof bodies, six-module static closure, and absence of textual `axiom`, `sorry`, or `native_decide` declarations are source metadata supplied by the scout. I did not independently inspect or replay them.

- **Hosted CI:** The reported “Goldbach CI / formal Lean verdict” success is evidence that the repository's hosted jobs passed at that commit. It does not, by itself, prove the literal axiom closure of these two declarations, especially because the commit contains unrelated tasks.

- **Local status:** No direct local kernel replay was performed by the source scout, and I have performed no Lean execution in this response. The stated toolchain is v4.36.

- **Axiom caveat:** Absence of explicit `axiom` declarations or `native_decide` text does not imply that a theorem is independent of `Classical.choice`, `propext`, or `Quot.sound`. The relevant checks remain:
  ```lean
  #print axioms Conjectures.Goldbach.ChenG3SwitchedUpper
  #print axioms Conjectures.Goldbach.PandingEndpointBound
  ```
  followed by `#print axioms` on the assembled theorem.

- **Accepted scope:** The paper argument establishes the positive-excess upper conditional on the two public declarations. The Lean block above is an unexecuted skeleton. The Li comparison is an external analytic input, not a formal consequence of the pinned Lean sources.

- **Publication overlap/novelty:** I do not know from the supplied material whether the current publication already contains this exact two-terminal-statement combination or the specific \(b=391/500\) corollary. The quoted Theorem 1.1 supplies only the lower bound in this comparison. No novelty or finality claim is warranted.
