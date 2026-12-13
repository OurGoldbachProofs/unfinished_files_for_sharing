## Verdict

The proposed interface is valid, but only under an explicit **finite, prefix-local, constant-cap hypothesis**. Under that hypothesis, all four targets hold. The estimate does not use a count of mesh cells and contains no \(\tau^{-J}\) loss.

The hypothesis is genuinely stronger than allowing a continuously varying cap. In particular, a positive-dimensional exact branch on which \(L_i(\mathbf t)\equiv H_i(\mathbf t)\) can invalidate the narrow-interval argument. Such a branch is not covered by the theorem below.

---

## 0. Exact constant-cap interface

Fix \(\omega,J\), and the finite raw policy \(T\). Let
\[
Q_N=\{p<z:p\nmid N\},\qquad
Q_N^{\rm R}=\{p:w\le p<z:p\nmid N\}.
\]
The following is the precise extra input used.

### (CC)

1. There is a finite set \(\mathfrak S_{T,\omega,J}\) of exact historical cap/tag states, independent of \(N,\tau\). A state records the odd rank and any equality or tie information relevant to that historical gate.
2. For every state \(\sigma\) at odd rank \(i\le J\), there is a fixed number
   \[
   L_{i,\sigma}\in(0,\Theta]
   \]
   independent of \(N,\tau\) and of all mesh endpoints.
3. The tag of an ordered prefix is determined exactly by the prefix, with fixed equality/tie conventions. It does not change when the ambient prime universe is restricted from \(Q_N\) to \(Q_N^{\rm R}\).
4. Refining a coarse region preserves its exact tag, including on boundaries. Thus the cap used by \(c\) is the actual constant cap of the exact label, even when a mesh endpoint lies outside the coarse region.
5. No historical tag or cap changes after a descendant is seen.

Let \(K\) be the total number of possible historical states \((i,\sigma,L_{i,\sigma})\). If the source counts tags separately from ranks, one should replace \(K\) below by \(KJ\).

No mesh-density or finite-realization estimate is assumed.

---

## 1. Raw support and pointwise comparison

Write
\[
H_i(\mathbf t)=\sum_{h<i}t_h+3t_i.
\]
For a cell, define
\[
H_i^-=\sum_{h<i}t_h^-+3t_i^-,
\qquad
H_i^+=\sum_{h<i}t_h^++3t_i^+.
\]
Since every coordinate gap is at most \(\tau\),
\[
0\le H_i-H_i^-\le (i+2)\tau,
\qquad
0\le H_i^+-H_i\le (i+2)\tau. \tag{1}
\]

### 1.1. Raw support

If a nonzero raw coefficient has odd rank \(j\), then its final gate passes:
\[
S_j<H_j<L_j\le \Theta.
\]
If \(j\ge2\) is even, the last gate is \(j-1\), and descending order gives
\[
t_j\le t_{j-1}.
\]
Hence
\[
S_j
=S_{j-2}+t_{j-1}+t_j
\le S_{j-2}+2t_{j-1}
<H_{j-1}
<L_{j-1}\le\Theta.
\]
Thus every raw-supported \(d\) satisfies
\[
d\le N^\Theta. \tag{2}
\]

For a rough tuple, every \(t_h\ge\omega\). Therefore a nonzero rough raw coefficient of rank \(j\) has
\[
j\omega\le S_j<\Theta.
\]
Consequently, if
\[
J>\frac{\Theta}{\omega}+2,
\]
then \(\lambda_{\rm rough}\) vanishes at every rank \(j>J\). The tail cutoff therefore does not affect the comparison.

### 1.2. Coefficientwise comparison

At rank \(0\), both coefficients are \(1\).

Let \(1\le j\le J\).

#### Even final rank

Here \(c(d)\in\{0,1\}\) and \(\lambda_{\rm rough}(d)\in\{0,1\}\). If the raw tuple is retained, then for every historical odd gate \(i\le j\),
\[
H_i<L_i.
\]
Since \(H_i^-\le H_i\),
\[
H_i^-<L_i,
\]
and in particular \(H_i^-\le L_i\). Thus the rounded coefficient is also \(1\). Therefore
\[
c(d)\ge\lambda_{\rm rough}(d)
\]
at even rank.

The non-strict lower test is endpoint-safe: even if \(H_i^-=L_i\), acceptance causes no problem for the comparison.

#### Odd final rank

Here \(c(d)\in\{0,-1\}\). If \(c(d)=-1\), then for every historical odd gate,
\[
H_i^+<L_i.
\]
Since \(H_i\le H_i^+\),
\[
H_i<L_i,
\]
so the raw tuple is retained and \(\lambda_{\rm rough}(d)=-1\). Hence again
\[
c(d)\ge\lambda_{\rm rough}(d).
\]

A raw-retained odd tuple may be dropped because the rounded rule uses the conservative strict upper test. For example, it is possible that
\[
H_i<L_i=H_i^+.
\]
Then the raw test passes, while the rounded odd test fails. This is exactly why \(c\) need not be a prefix tree.

At an actual raw equality \(H_i=L_i\), the odd rounded test also fails because \(H_i^+\ge H_i=L_i\). Thus equality cannot produce a negative coefficient discrepancy.

Combining these cases and the tail observation gives
\[
\boxed{c(d)\ge\lambda_{\rm rough}(d)}
\]
for every actual prime tuple, including all boundary cases.

---

## 2. The raw odd-first-exit identity and the sieve consequence

Let \(Q\) be any finite prime universe, ordered decreasingly, and let \(\lambda\) be a raw policy with the prefix-locality property above. Let
\[
\mathcal E(Q)
\]
be the set of first-excluded odd prefixes.

For any multiplicative \(h\) with \(h(1)=1\),
\[
\boxed{
\sum_{d\mid Q}\lambda(d)h(d)
=
\prod_{p\in Q}(1-h(p))
+
\sum_{P\in\mathcal E(Q)}
h(P)
\prod_{\substack{p\in Q\\p<\min P}}(1-h(p)).
} \tag{3}
\]

### Proof of (3)

Expand
\[
\prod_{p\in Q}(1-h(p))
=
\sum_{d\mid Q}(-1)^{\omega(d)}h(d).
\]
Every subset \(d\) has a unique decreasing ordering.

If no odd historical gate fails along that ordering, its expansion term is exactly the raw term \(\lambda(d)h(d)\).

Otherwise, let \(P\) be the first failed odd prefix. Every subset whose first failure is \(P\) consists of \(P\), followed by an arbitrary subset of primes smaller than \(\min P\). Since \(P\) has odd rank, the total contribution of all these subsets is
\[
-h(P)\prod_{\substack{p\in Q\\p<\min P}}(1-h(p)).
\]
Thus the full product expansion equals the raw sum minus the sum of these first-exit contributions. Rearranging gives (3).

### 2.1. The unweighted divisor consequence

Take \(h\equiv1\). All terms on the right of (3) are nonnegative. The product term is \(1\) if \(Q=\varnothing\) and \(0\) otherwise. Hence
\[
\sum_{d\mid Q}\lambda(d)\ge \mathbf 1_{Q=\varnothing}. \tag{4}
\]

For \(n\ne0\), take
\[
Q_n=\{p\in Q_N^{\rm R}:p\mid n\}.
\]
For \(n=0\), take \(Q_0=Q_N^{\rm R}\), using the convention that every positive integer divides \(0\). Since the rough universe is finite, all sums are finite.

Let
\[
P_{\rm rough}=\prod_{p\in Q_N^{\rm R}}p.
\]
Then \(Q_n=\varnothing\) exactly when \((n,P_{\rm rough})=1\), including \(n=0\). Applying (4) and then \(c\ge\lambda_{\rm rough}\) coefficientwise gives
\[
\boxed{
\sum_{\substack{d\mid n\\d\text{ rough-supported}}}c(d)
\ge
\mathbf 1_{(n,P_{\rm rough})=1}
}
\]
for every integer \(n\), including \(n=0\).

No tree property of \(c\) was used.

---

## 3. Uniform reciprocal-prime estimates

The needed Mertens input is uniform in moving endpoints.

For \(N\to\infty\) and arbitrary
\[
a_N,b_N\in[\omega,\rho_0],\qquad a_N\le b_N,
\]
the standard Mertens estimate gives
\[
\sum_{N^{a_N}\le p<N^{b_N}}\frac1p
=
\log\frac{b_N}{a_N}
+O_\omega\!\left(\frac1{\log N}\right), \tag{5}
\]
uniformly in \(a_N,b_N\). Indeed, the error in the cumulative estimate at \(N^{a_N}\) is uniform because \(N^{a_N}\ge N^\omega\), and endpoint inclusion can change the sum by at most \(N^{-\omega}\).

For \(p\ge3\),
\[
\frac1{p-1}=\frac1p+\frac1{p(p-1)}.
\]
The second term summed over \(p\ge N^\omega\) is \(O(N^{-\omega})\). Therefore
\[
\boxed{
\sum_{N^{a_N}\le p<N^{b_N}}\frac1{p-1}
=
\log\frac{b_N}{a_N}
+O_\omega\!\left(\frac1{\log N}\right)
} \tag{6}
\]
uniformly in the moving endpoints. In particular,
\[
\sum_{N^{a_N}\le p<N^{b_N}}\frac1{p-1}
\le
\frac{b_N-a_N}{\omega}
+O_\omega\!\left(\frac1{\log N}\right). \tag{7}
\]

Taking \(a_N=\omega\), \(b_N=\rho_0\), with the exact half-open convention \(w\le p<z\), gives
\[
\sum_{w\le p<z}\frac1{p-1}
=
\log\frac{\rho_0}{\omega}
+O_\omega\!\left(\frac1{\log N}\right). \tag{8}
\]
The inclusion of \(p=w\) is handled exactly; an endpoint prime contributes at most \(O(w^{-1})\).

### 3.1. The sieve-product ratio

Because \(N\) is even, \(g_N(2)=0\). Also, removal of primes dividing \(N\) only replaces a sieve factor by \(1\), which helps the upper estimate:
\[
\frac{V_N(w)}{V_N(z)}
=
\prod_{w\le p<z}(1-g_N(p))^{-1}
\le
\prod_{\substack{w\le p<z\\p\ge3}}
\left(1-\frac1{p-1}\right)^{-1}. \tag{9}
\]
For \(p\ge3\),
\[
\left(1-\frac1{p-1}\right)^{-1}
=
\left(1-\frac1p\right)^{-1}
\left(1-\frac1{(p-1)^2}\right)^{-1}.
\]
Moreover,
\[
\prod_{n=2}^{m}\left(1-\frac1{n^2}\right)^{-1}
=\frac{2m}{m+1}<2,
\]
so the second-factor product is at most \(2\). Mertens' product theorem then gives
\[
\frac{V_N(w)}{V_N(z)}
\le
8\,\frac{\rho_0}{\omega} \tag{10}
\]
for all sufficiently large \(N\). The constant \(8\) is deliberately loose. Any finite small-\(N\) exceptions can be absorbed into the final \(o_N(1)\).

---

## 4. The mesh discrepancy estimate

Set
\[
D_J=J+2.
\]
By (1), for every historical gate \(i\le J\),
\[
H_i^+-H_i,\ H_i-H_i^-\le D_J\tau. \tag{11}
\]

### 4.1. Every discrepancy lies in an original gate slab

The coefficient difference is always \(0\) or \(1\).

If the final rank is even and the difference is \(1\), then the raw coefficient is \(0\) but the rounded coefficient is \(1\). Hence some raw odd gate \(i\le j\) fails:
\[
H_i\ge L_i,
\]
while the rounded lower test passes:
\[
H_i^-\le L_i.
\]
Thus
\[
H_i^-\le L_i\le H_i,
\]
and by (11),
\[
|H_i-L_i|\le D_J\tau. \tag{12}
\]

If the final rank is odd and the difference is \(1\), then the raw coefficient is \(-1\) but the rounded coefficient is \(0\). Some upper historical test fails:
\[
H_i^+\ge L_i,
\]
while the raw test passes:
\[
H_i<L_i.
\]
Again,
\[
H_i<L_i\le H_i^+,
\]
so (12) follows.

Therefore every nonzero difference is contained in a union over:

- a final rank \(j\le J\);
- an odd historical rank \(i\le j\);
- one of the finitely many exact historical cap states \(\sigma\);

of the slab
\[
\left|H_i(\mathbf t)-L_{i,\sigma}\right|\le D_J\tau. \tag{13}
\]

This is a union of finitely many original affine gate slabs, not a union over fine mesh cells.

### 4.2. Bounding one slab

Fix \(j,i,\sigma\). Consider all decreasing distinct rough prime tuples
\[
(p_1,\ldots,p_j)
\]
in the slab. Their weighted contribution is at most
\[
\sum_{p_1,\ldots,p_j}
\prod_{h=1}^j g_N(p_h)
\mathbf 1_{\{|H_i-L_{i,\sigma}|\le D_J\tau\}}. \tag{14}
\]
For an upper bound:

- drop decreasing order;
- drop distinctness;
- drop all coarse-label restrictions;
- extend over all primes in \([w,z)\);
- use \(g_N(p)\le1/(p-1)\).

After fixing every coordinate except \(t_i\), the slab condition becomes
\[
\left|
\sum_{h<i}t_h+3t_i-L_{i,\sigma}
\right|
\le D_J\tau.
\]
Thus \(t_i\) lies in an interval of width at most
\[
\frac{2D_J}{3}\tau.
\]
Intersect this interval with \([\omega,\rho_0]\). By (7), the weighted prime sum in that moving interval is at most
\[
\frac{2D_J}{3\omega}\tau
+O_\omega\!\left(\frac1{\log N}\right), \tag{15}
\]
uniformly in all choices of the other coordinates.

The remaining \(j-1\) coordinates are unrestricted. Define
\[
U_N=\sum_{w\le p<z}\frac1{p-1}.
\]
By (8), for large \(N\),
\[
U_N\le B_{\omega,\rho_0}:=
1+\log\frac{\rho_0}{\omega}. \tag{16}
\]
Consequently, one slab contributes at most
\[
\left(
\frac{2D_J}{3\omega}\tau
+O_\omega\!\left(\frac1{\log N}\right)
\right)
B_{\omega,\rho_0}^{\,j-1}. \tag{17}
\]

There are at most \(KJ\) choices of final rank and historical state. Multiplying by (10) gives
\[
V_N(w)\sum_d(c(d)-\lambda_{\rm rough}(d))g_N(d)
\le
\left[
C(T,\omega,J)\tau+o_N(1)
\right]V_N(z), \tag{18}
\]
where one explicit nonoptimized choice is
\[
\boxed{
C(T,\omega,J)
=
\frac{16}{3}\,
KJ(J+2)\,
\frac{\rho_0}{\omega^2}
\left(1+\log\frac{\rho_0}{\omega}\right)^{J-1}.
} \tag{19}
\]
If the supplied \(K\) counts labels but not historical ranks, replace \(K\) in (19) by \(KJ\).

All \(o_N(1)\) terms are uniform over moving interval centers and over the finite cap states. With the standard quantitative Mertens form they may be taken to be \(O_{\omega,\rho_0,J}(1/\log N)\). Here \(\tau\) is fixed before \(N\).

No \(\tau^{-J}\) factor appears.

---

## 5. Full-to-rough raw comparison

Apply (3) with \(h=g_N\).

For the full universe \(Q_N\),
\[
\prod_{p\in Q_N}(1-g_N(p))=V_N(z),
\]
because primes dividing \(N\) contribute the factor \(1\).

For the rough universe,
\[
\prod_{p\in Q_N^{\rm R}}(1-g_N(p))
=
\frac{V_N(z)}{V_N(w)}. \tag{20}
\]

A rough first-exit prefix is exactly a full first-exit prefix whose final, hence smallest, prime is at least \(w\). This uses:

- descending order;
- prefix-local labels and histories;
- the fact that no prime below \(w\) can occur before a final prime \(\ge w\).

For such a first exit \(P\), since \(\min P\ge w\),
\[
\prod_{\substack{p\in Q_N\\p<\min P}}(1-g_N(p))
=
V_N(w)
\prod_{\substack{p\in Q_N^{\rm R}\\p<\min P}}(1-g_N(p)). \tag{21}
\]
This identity is exact at the boundary \(p=w\):

- \(V_N(w)\) contains only \(p<w\);
- the rough product contains \(w\le p<\min P\);
- if \(\min P=w\), the rough product contains no \(p=w\), as required.

Thus multiplying the rough identity by \(V_N(w)\) reproduces exactly the full product term and all full first-exit terms whose final prime is at least \(w\). The remaining full first exits have final prime \(<w\), and every such contribution is nonnegative because
\[
g_N(P)\ge0,\qquad 1-g_N(p)\ge0.
\]
Therefore
\[
\boxed{
V_N(w)\sum_d\lambda_{\rm rough}(d)g_N(d)
\le
\sum_d\lambda_T(d)g_N(d).
} \tag{22}
\]

Combining (18) and (22) yields the desired raw-to-rounded comparison:
\[
\boxed{
V_N(w)\sum_d c(d)g_N(d)
\le
\sum_d\lambda_T(d)g_N(d)
+
\left[C(T,\omega,J)\tau+o_N(1)\right]V_N(z).
} \tag{23}
\]

---

## 6. Genuine support bound for \(c\)

Let \(c(d)\ne0\), with rank \(j\le J\), and write
\[
d=p_1\cdots p_j,\qquad S_j=\sum_{h\le j}t_h.
\]

### 6.1. Odd rank

The final historical gate is \(i=j\), and the rounded test is strict:
\[
H_j^+
=
\sum_{h<j}t_h^++3t_j^+
<L_j\le\Theta.
\]
Since \(t_j^+\ge t_j\ge\omega>0\),
\[
S_j
\le
\sum_{h<j}t_h^++t_j^+
=
H_j^+-2t_j^+
<\Theta. \tag{24}
\]

### 6.2. Even rank

Let \(j\ge2\). The last historical odd gate is \(i=j-1\), and the rounded lower test is
\[
H_{j-1}^-
=
\sum_{h\le j-2}t_h^-+3t_{j-1}^-
\le L_{j-1}\le\Theta. \tag{25}
\]
Actual descending order gives \(t_j\le t_{j-1}\), so
\[
\begin{aligned}
S_j
&\le
\sum_{h\le j-2}t_h+2t_{j-1}\\
&\le
\sum_{h\le j-2}t_h^-+2t_{j-1}^-+j\tau\\
&=
H_{j-1}^-+j\tau-t_{j-1}^-.
\end{aligned}
\]
No nonnegativity of the lower endpoint is needed. Since
\[
t_{j-1}^-\ge t_{j-1}-\tau\ge\omega-\tau,
\]
we obtain
\[
S_j
\le
H_{j-1}^-+(j+1)\tau-\omega
\le
\Theta+(j+1)\tau
\le
\Theta+(J+1)\tau. \tag{26}
\]
Thus one may use the same constant
\[
C_J^{\rm sup}:=J+2
\]
as in the slab estimate:
\[
\boxed{
d\le N^{\Theta+(J+2)\tau}.
} \tag{27}
\]

This handles the endpoint case \(H_{j-1}^-=L_{j-1}\) directly. No admissible interior point or raw-retained point in the cell is assumed.

### 6.3. Reserve choice

If a separately supplied small-prime support exponent is \(\ell_\beta\), choose \(J\) first, and then choose fixed \(\tau>0\) such that
\[
\ell_\beta+(J+2)\tau<0.001. \tag{28}
\]
This is only a support-budget statement. It does not prove any whole-box factorization license; those remain separate inputs.

---

## 7. Constant caps versus continuously varying caps

The theorem above does not cover a cap function
\[
L_i=L_i(\mathbf t)
\]
merely because it is continuous, Lipschitz, or piecewise affine.

The exact additional interface is:

> The source must supply a finite exact partition of all relevant prefixes such that, on each tag, every active cap is literally a fixed constant \(L_{i,\sigma}\), and the mesh uses that exact constant on boundaries and equality labels.

A finite approximation to a varying cap is not enough.

### Dangerous positive-measure equality

Suppose an exact coarse branch has
\[
L_i(\mathbf t)\equiv H_i(\mathbf t)
\]
on a positive-dimensional region. This already breaks the constant-cap model.

For example, at rank \(1\), let a branch have
\[
L_1(t_1)=3t_1.
\]
Then
\[
H_1(t_1)=3t_1=L_1(t_1),
\]
so the raw strict test always fails. But for an even rank-2 descendant, the lower rounded test satisfies
\[
H_1^-=3t_1^-\le3t_1=L_1(t_1)
\]
throughout the branch. Thus the rounded coefficient can be \(+1\) on an entire positive-width region while the raw coefficient is \(0\). When fixing all coordinates except \(t_1\), the condition \(H_1-L_1=0\) does not constrain \(t_1\) to a short interval. The resulting discrepancy can be order one, not \(O(\tau)\).

By contrast, an exact equality label
\[
H_i=L_{i,\sigma}
\]
with \(L_{i,\sigma}\) genuinely constant is harmless. It is kept exactly, and its discrepancy is contained in the constant-cap slab (13). The special-coordinate interval argument still applies. Likewise, exact ties between two fixed cap constants are harmless finite-label events.

---

## 8. What remains for the physical source

The argument proves the interface only after the source supplies the following:

1. The finite exact historical tag set.
2. Literal constant caps on those tags, not continuously varying caps.
3. Exact equality/tie conventions.
4. Prefix-locality and invariance under restriction to the rough universe.
5. The finite policy and its raw gates themselves.
6. Separately, the whole-box factorization licenses required by the beta assembly.

No mesh-density estimate, global policy realization, numerical integration, or small-prime numerical proof was used. The raw source itself is not proved here.
