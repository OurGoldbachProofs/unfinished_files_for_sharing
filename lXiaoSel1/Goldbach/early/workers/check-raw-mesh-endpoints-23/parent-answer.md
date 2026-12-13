## Verdict: **FAIL as submitted, but repairable**

The constant-cap mesh strategy is essentially sound, and the full-to-rough comparison has the correct sign **provided \(V_N\) is the direct product**
\[
V_N(y)=\prod_{p<y}(1-g_N(p)).
\]
However, the submitted proof is not complete and has one genuine logical gap.

### First real gap: the rounded rank cutoff is not part of CC

The proof establishes \(c\ge\lambda_{\rm rough}\) only for ranks \(j\le J\), then argues that \(\lambda_{\rm rough}\) vanishes above \(J\). That does not by itself imply \(c\ge\lambda_{\rm rough}\) above \(J\): at an odd rank \(j>J\), the rounded coefficient can be \(-1\), in which case
\[
-1=c(d)<0=\lambda_{\rm rough}(d).
\]
Likewise, §6 begins with “Let \(c(d)\ne0\), with rank \(j\le J\),” but the written CC does not impose that property.

The theorem therefore needs the explicit condition
\[
\boxed{c(d)=0\quad\text{when }\omega(d)>J.}
\]
With this rank truncation, the tail comparison is valid. Without it, the submitted theorem is not proved and may be false.

The submission also omits the requested uniform \(V_N(N^c)\) interface. A proof is supplied below.

---

# 1. Exact repaired conditional theorem

Fix
\[
\rho_0=\frac{19}{96},\qquad w=N^\omega,\qquad z=N^{\rho_0},
\]
with \(0<\omega<\rho_0\). Fix \(\Theta,\omega,J\), the finite raw policy, its finite historical labels, and then a fixed \(\tau>0\), all before letting \(N\to\infty\). Require
\[
J>\frac{\Theta}{\omega}+2.
\]

The actual source hypothesis should use the requested stronger cap bound
\[
0<L_{i,\sigma}\le \frac{\Theta}{500}.
\]
The proof itself only uses \(L_{i,\sigma}\le\Theta\), so the candidate’s weaker bound is not an analytic error, but it is not the exact consumer interface.

Let \(\mathcal H\) be the finite set of all possible historical gate records
\[
(i,\sigma,L_{i,\sigma}),
\]
including the odd historical rank \(i\), exact coarse label/equality record \(\sigma\), and literal constant cap. Let
\[
M=|\mathcal H|.
\]
The records and equality conventions must be independent of \(N,\tau\), prefix-local, immutable under extension, and invariant when the prime universe is restricted from
\[
Q_N=\{p<z:p\nmid N\}
\]
to
\[
Q_N^{\rm R}=\{p:w\le p<z:p\nmid N\}.
\]
Boundary labels must be assigned exactly, not by an analysis-only approximation.

Also require:

1. Every first exclusion of the raw policy is odd.
2. The rounded coefficient is explicitly truncated above \(J\):
   \[
   c(d)=0\qquad(\omega(d)>J).
   \]
3. For a final even rank, the rounded acceptance tests use the closed lower endpoints; for a final odd rank, they use strict upper endpoints.
4. The mesh coordinate widths in \(t_h=\log_N p_h\) are at most \(\tau\).

Define the direct sieve product
\[
V_N(y)=\prod_{p<y}(1-g_N(p)),
\qquad
g_N(p)=
\begin{cases}
1/(p-1),&p\nmid N,\\
0,&p\mid N.
\end{cases}
\]

Then the corrected conclusions are:

### Coefficientwise comparison
\[
\boxed{c(d)\ge \lambda_{\rm rough}(d)}
\]
for every rough squarefree \(d\).

### Divisor lower bound
If
\[
P_{\rm rough}=\prod_{p\in Q_N^{\rm R}}p,
\]
then for every integer \(n\), including \(n<0\) and \(n=0\),
\[
\boxed{
\sum_{\substack{d\mid n\\d\ \mathrm{rough\ supported}}}c(d)
\ge \mathbf 1_{(n,P_{\rm rough})=1}.
}
\]
Here only positive squarefree coefficients occur; divisibility of negative \(n\) is interpreted in the usual way, and every positive integer divides \(0\).

### Raw-to-rounded estimate
For all sufficiently large \(N\),
\[
\boxed{
V_N(w)\sum_d c(d)g_N(d)
\le
\sum_d\lambda_T(d)g_N(d)
+
\left(C_{\rm mesh}\tau+
O_{M,\omega,\rho_0,J}\!\left(\frac1{\log N}\right)\right)V_N(z),
}
\]
where one valid explicit nonoptimized constant is
\[
\boxed{
C_{\rm mesh}
=
\frac{16}{3}\,
JM(J+2)\,
\frac{\rho_0}{\omega^2}
\left(1+\log\frac{\rho_0}{\omega}\right)^{J-1}.
}
\]
There is no \(\tau^{-J}\) loss.

If the source’s \(K\) already counts complete historical records \((i,\sigma,L)\), then \(M=K\), recovering the candidate’s constant. If \(K\) counts only coarse labels, then \(M\le KJ\), so the safe replacement is \(K\mapsto KJ\), giving a factor \(KJ^2\) in the slab count.

### Support
Every nonzero rounded coefficient satisfies
\[
\boxed{d\le N^{\Theta+(J+2)\tau}.}
\]

These conclusions remain conditional on the source actually supplying the finite constant-cap construction and the rank cutoff. No such construction is established here.

---

# 2. Recheck of the core proof

## 2.1 Raw support and rough cutoff

For
\[
H_i(\mathbf t)=\sum_{h<i}t_h+3t_i,
\qquad
S_j=\sum_{h\le j}t_h,
\]
a retained odd-rank raw tuple satisfies
\[
S_j<H_j<L_j\le\Theta.
\]
For even \(j\ge2\), decreasing order gives \(t_j\le t_{j-1}\), hence
\[
S_j
=S_{j-2}+t_{j-1}+t_j
\le S_{j-2}+2t_{j-1}
<H_{j-1}<L_{j-1}\le\Theta.
\]
Thus raw support is indeed \(d\le N^\Theta\).

For rough tuples, \(t_h\ge\omega\), so a retained rank-\(j\) raw tuple has
\[
j\omega\le S_j<\Theta.
\]
Thus \(\lambda_{\rm rough}\) vanishes for \(j>J\). This part is correct.

## 2.2 Coefficientwise comparison after adding the cutoff

At even final rank, raw retention gives \(H_i<L_i\) at every historical odd gate. Hence
\[
H_i^-\le H_i<L_i,
\]
so the closed lower rounded test passes and \(c=1\).

At odd final rank, if \(c=-1\), then every upper rounded test passes:
\[
H_i^+<L_i.
\]
Since \(H_i\le H_i^+\), every raw strict test passes, so \(\lambda_{\rm rough}=-1\).

Thus \(c\ge\lambda_{\rm rough}\) through rank \(J\). Above \(J\), the newly explicit cutoff gives \(c=0=\lambda_{\rm rough}\).

The exact tie cases are safe:

- Raw equality \(H_i=L_i\) is a raw failure.
- At even final rank, \(H_i^-\le L_i\) may still pass, but then
  \[
  H_i^-\le L_i=H_i,
  \]
  so the tuple lies in the gate slab.
- At odd final rank, \(H_i^+=L_i\) fails because the rounded test is strict.
- A raw-retained odd tuple can be rounded to zero, which is why \(c\) need not be a prefix tree.

The candidate’s argument is correct once the cutoff is stated.

---

# 3. First-exit identity, signs, and integer cases

For a finite decreasing prime universe \(Q\), the identity
\[
\sum_{d\mid Q}\lambda(d)h(d)
=
\prod_{p\in Q}(1-h(p))
+
\sum_{P\in\mathcal E(Q)}
h(P)\prod_{\substack{p\in Q\\p<\min P}}(1-h(p))
\]
has the correct sign.

Indeed, an odd first-exit prefix contributes
\[
(-1)^{|P|}h(P)\prod_{p<\min P}(1-h(p))
=
-h(P)\prod_{p<\min P}(1-h(p))
\]
to the full product expansion, while its raw coefficient is zero. Moving these negative contributions to the other side gives the displayed plus sign.

Taking \(h\equiv1\) gives
\[
\sum_{d\mid Q}\lambda(d)\ge\mathbf1_{Q=\varnothing}.
\]
For \(n\ne0\), use the rough prime divisors of \(n\); for \(n=0\), use all of \(Q_N^{\rm R}\). This handles negative integers and zero exactly as claimed.

No prefix-tree property of \(c\) is used: coefficientwise comparison is applied only after the raw identity has produced the lower bound.

---

# 4. Uniform moving-center reciprocal-prime estimate

For moving
\[
a_N,b_N\in[\omega,\rho_0],\qquad a_N\le b_N,
\]
Mertens’ reciprocal-prime theorem gives
\[
\sum_{N^{a_N}\le p<N^{b_N}}\frac1p
=
\log\frac{b_N}{a_N}
+
O_\omega\!\left(\frac1{\log N}\right).
\]
The cumulative error at \(N^{a_N}\) is uniform because \(a_N\ge\omega\). Endpoint changes contribute at most \(O(N^{-\omega})\).

Also,
\[
\sum_{p\ge N^\omega}\left(\frac1{p-1}-\frac1p\right)
\le
\sum_{n\ge N^\omega}\frac1{n(n-1)}
=O(N^{-\omega}).
\]
Therefore
\[
\sum_{N^{a_N}\le p<N^{b_N}}\frac1{p-1}
=
\log\frac{b_N}{a_N}
+
O_\omega\!\left(\frac1{\log N}\right)
\]
uniformly. For a closed interval, both endpoint corrections are at most \(O(N^{-\omega})\), so the same estimate remains valid.

In particular, for any moving interval of exponent width \(\delta\),
\[
\sum_{N^\alpha\le p\le N^\beta}\frac1{p-1}
\le
\frac{\beta-\alpha}{\omega}
+
O_\omega\!\left(\frac1{\log N}\right),
\]
after intersecting with \([\omega,\rho_0]\).

For the full rough range,
\[
U_N:=\sum_{w\le p<z}\frac1{p-1}
=
\log\frac{\rho_0}{\omega}
+
O_\omega\!\left(\frac1{\log N}\right),
\]
so eventually
\[
U_N\le B_{\omega,\rho_0}
:=1+\log\frac{\rho_0}{\omega}.
\]

These estimates are uniform over all moving centers arising from the finite cap states and all unrestricted coordinates.

---

# 5. Mesh slabs and the explicit constant

With
\[
D_J=J+2,
\]
the coefficient sum in \(H_i\) is \(i+2\), so
\[
0\le H_i-H_i^-\le D_J\tau,\qquad
0\le H_i^+-H_i\le D_J\tau.
\]

Every nonzero \(c-\lambda_{\rm rough}\) is \(1\):

- At even final rank, raw failure and lower-rounded acceptance imply
  \[
  H_i^-\le L_{i,\sigma}\le H_i.
  \]
- At odd final rank, raw acceptance and upper-rounded failure imply
  \[
  H_i<L_{i,\sigma}\le H_i^+.
  \]

Hence every mismatch lies in one of finitely many original slabs
\[
|H_i(\mathbf t)-L_{i,\sigma}|\le D_J\tau.
\]
There is no union over mesh cells.

For a fixed final rank \(j\) and historical record, fix every coordinate except \(t_i\). The slab restricts \(t_i\) to an interval of width at most
\[
\frac{2D_J}{3}\tau.
\]
After dropping order and distinctness and extending over all primes, its contribution is at most
\[
\left(
\frac{2D_J}{3\omega}\tau+
O_\omega\!\left(\frac1{\log N}\right)
\right)B_{\omega,\rho_0}^{\,j-1}.
\]
There are at most \(JM\) final-rank/historical-record slabs.

Because \(V_N\) is the direct product,
\[
\frac{V_N(w)}{V_N(z)}
=
\prod_{w\le p<z}(1-g_N(p))^{-1}.
\]
Since \(N\) is even, \(g_N(2)=0\), and for large \(N\),
\[
\frac{V_N(w)}{V_N(z)}
\le
\prod_{\substack{w\le p<z\\p\ge3}}
\left(1-\frac1{p-1}\right)^{-1}.
\]
The factorization
\[
\left(1-\frac1{p-1}\right)^{-1}
=
\left(1-\frac1p\right)^{-1}
\left(1-\frac1{(p-1)^2}\right)^{-1}
\]
and
\[
\prod_{n=2}^{m}\left(1-\frac1{n^2}\right)^{-1}
=\frac{2m}{m+1}<2
\]
give, from Mertens’ product theorem,
\[
\frac{V_N(w)}{V_N(z)}
\le 8\frac{\rho_0}{\omega}
\]
for all sufficiently large \(N\). This yields exactly
\[
C_{\rm mesh}
=
\frac{16}{3}JM(J+2)
\frac{\rho_0}{\omega^2}
B_{\omega,\rho_0}^{J-1}.
\]

The error is uniform over moving centers. Its notation should include the finite state count \(M\) or the policy \(T\); it is not literally only \(O_{\omega,\rho_0,J}\) unless that finite dependence is suppressed by convention.

No \(\tau^{-J}\) factor occurs because all remaining \(j-1\) coordinates are bounded by the fixed unrestricted reciprocal-prime sum \(U_N^{j-1}\).

---

# 6. Full-to-rough comparison

The direct-product convention gives
\[
\prod_{p\in Q_N}(1-g_N(p))=V_N(z)
\]
and
\[
\prod_{p\in Q_N^{\rm R}}(1-g_N(p))
=
\frac{V_N(z)}{V_N(w)}.
\]

A rough first-exit prefix is exactly a full first-exit prefix whose smallest prime is at least \(w\). This uses decreasing order and restriction-invariant prefix labels.

For such a prefix \(P\),
\[
\prod_{\substack{p\in Q_N\\p<\min P}}(1-g_N(p))
=
V_N(w)
\prod_{\substack{p\in Q_N^{\rm R}\\p<\min P}}(1-g_N(p)).
\]
This is exact at \(p=w\):

- \(V_N(w)\) contains only \(p<w\);
- the rough tail contains \(w\le p<\min P\);
- if \(\min P=w\), the rough tail is empty.

Multiplying the rough first-exit identity by \(V_N(w)\) gives the full product term and precisely the full exits with smallest prime at least \(w\). The omitted full exits have smallest prime below \(w\), and all their terms are nonnegative. Therefore
\[
V_N(w)\sum_d\lambda_{\rm rough}(d)g_N(d)
\le
\sum_d\lambda_T(d)g_N(d).
\]
Combining this with the slab estimate gives the corrected raw-to-rounded inequality.

---

# 7. Rounded support, including the closed lower corner

Assume \(c(d)\ne0\) and write its rank as \(j\le J\).

For odd \(j\),
\[
H_j^+
=
\sum_{h<j}t_h^+ +3t_j^+
<L_j\le\Theta.
\]
Since \(t_j^+\ge t_j\ge\omega\),
\[
S_j
\le \sum_{h<j}t_h^+ +t_j^+
=H_j^+-2t_j^+
<\Theta.
\]

For even \(j\ge2\), the final historical gate is \(j-1\), and the closed lower test gives
\[
H_{j-1}^-\le L_{j-1}\le\Theta.
\]
Using actual decreasing order,
\[
\begin{aligned}
S_j
&\le \sum_{h\le j-2}t_h+2t_{j-1}\\
&\le \sum_{h\le j-2}t_h^-+2t_{j-1}^-+j\tau\\
&=H_{j-1}^-+j\tau-t_{j-1}^-.
\end{aligned}
\]
No positivity of the lower endpoint is needed. Since
\[
t_{j-1}^-\ge t_{j-1}-\tau\ge\omega-\tau,
\]
one gets
\[
S_j
\le \Theta+(j+1)\tau-\omega
\le \Theta+(J+1)\tau
\le \Theta+(J+2)\tau.
\]
Thus
\[
d\le N^{\Theta+(J+2)\tau}.
\]

This uses only the actual decreasing tuple and the closed lower test. It does not assume that a raw-admissible point exists in the mesh cell or that the lower corner itself is ordered.

---

# 8. Requested uniform \(V_N(N^c)\) interface

Let \(N\to\infty\) through positive even integers, and fix \(c>0\). Define
\[
V_*(y)=\prod_{2<p<y}\left(1-\frac1{p-1}\right).
\]
For \(p>2\),
\[
1-\frac1{p-1}
=
\frac{p-2}{p-1}
=
\left(1-\frac1p\right)
\left(1-\frac1{(p-1)^2}\right).
\]
Hence ordinary Mertens and
\[
C_2=\prod_{p>2}\left(1-\frac1{(p-1)^2}\right)
\]
give
\[
\begin{aligned}
V_*(y)
&=
2\prod_{p<y}\left(1-\frac1p\right)
\prod_{2<p<y}\left(1-\frac1{(p-1)^2}\right)\\
&=
\frac{2e^{-\gamma}C_2}{\log y}(1+o_y(1)).
\end{aligned}
\]

Because \(N\) is even, \(g_N(2)=0\), while for \(p>2\),
\[
1-g_N(p)=
\begin{cases}
1-\frac1{p-1},&p\nmid N,\\
1,&p\mid N.
\end{cases}
\]
Therefore, exactly,
\[
V_N(y)
=
V_*(y)
\prod_{\substack{p\mid N\\2<p<y}}\frac{p-1}{p-2}.
\tag{8.1}
\]

Now set \(y=N^c\). Let
\[
\mathcal M_N=\{p:p\mid N,\ p>2,\ p\ge N^c\}.
\]
If \(k=|\mathcal M_N|\), then
\[
k\,c\log N
\le \sum_{p\in\mathcal M_N}\log p
\le \log N,
\]
so
\[
k\le \frac1c.
\]
Consequently, uniformly in the factorization of \(N\),
\[
\begin{aligned}
1
\le
\prod_{p\in\mathcal M_N}\frac{p-1}{p-2}
&=
\prod_{p\in\mathcal M_N}\left(1+\frac1{p-2}\right)\\
&\le
\exp\left(\frac{1/c}{N^c-2}\right)\\
&=1+O_c(N^{-c}).
\end{aligned}
\]
Thus
\[
\prod_{\substack{p\mid N\\2<p<N^c}}\frac{p-1}{p-2}
=
\frac{C_N}{C_2}\left(1+O_c(N^{-c})\right),
\]
where
\[
C_N=C_2\prod_{\substack{p\mid N\\p>2}}\frac{p-1}{p-2}.
\]
The error is uniform over even \(N\), not merely pointwise in \(N\).

For \(c\ge1\), the same argument remains valid. In fact, for positive even \(N>2\), no prime \(p>2\) dividing \(N\) can satisfy \(p\ge N^c\): for \(c>1\) this is immediate, and for \(c=1\), equality would force \(p=N\), impossible for even \(N>2\). Thus the missing product is actually empty in this range.

Using \(y=N^c\) in the fixed-product asymptotic,
\[
V_*(N^c)
=
\frac{2e^{-\gamma}C_2}{c\log N}(1+o_c(1)).
\]
Substituting into (8.1) gives
\[
\boxed{
V_N(N^c)
=
\left(\frac{2e^{-\gamma}}c+o_N(1)\right)
\frac{C_N}{\log N},
}
\]
uniformly as \(N\to\infty\) through positive even integers, for every fixed \(c>0\).

This uses only ordinary Mertens and the fixed twin-prime product. It is not an Elliott–Halberstam assumption.

---

# 9. Constant-cap versus varying-cap interpretation

The candidate’s sentence “A finite approximation to a varying cap is not enough” is too broad and should be replaced by the following distinction:

- If the actual raw policy continues to use a genuinely varying cap \(L_i(\mathbf t)\), and a finite approximation is introduced only in the analysis, then CC is not satisfied.
- If the source constructs a genuinely finite, fixed, piecewise-CONSTANT raw policy on coarse boxes, with exact labels and boundary rules, then it can satisfy CC even if it was designed to approximate an ideal varying cap.

A varying-cap equality branch such as \(L_1(t)=3t\) is only a warning that the varying-cap theorem is different. It is not a counterexample to the frozen constant-cap theorem and must not be used as one.

The exact consumer requirement is therefore:

1. The source must provide the actual finite coarse historical tag set.
2. The raw policy must use literal fixed constants on those tags.
3. Equality and boundary labels must be exact and \(N\)-independent.
4. Histories must be immutable and restriction-invariant.
5. The rounded coefficient must have the explicit rank cutoff above \(J\).
6. Every raw first exclusion must be odd.

No such source construction is proved here, so no claim is made that the actual source has CC. Whole-box factorization licenses remain outside this generic mesh/support theorem.

## Final status

- **Submitted proof:** FAIL due to the unstated rounded rank cutoff and omission of the requested \(V_N\) interface; the state-count notation and varying-cap wording also need correction.
- **Corrected analytic theorem:** valid, with the explicit finite constant above, **CONDITIONAL** on the source supplying the frozen finite constant-cap construction, exact boundary labels, and rank cutoff.
- **No numerical \(K\), \(G(a)\), global raw density, compiler, or whole-box license is claimed.**
