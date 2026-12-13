## Independent check: corrected conditional lemma

The submitted argument is not valid at lower-dimensional atoms. The asserted implication from a positive endpoint/factorization reserve to “empty or singleton” is false. Equality strata may contain actual prime tuples. The repair is to price every lower-dimensional atom in an ambient affine strip; no reserve or singleton assertion is needed.

### 1. Ambient wall geometry

Fix \(j\le J\) and let
\[
B_j=[\eta _0,\rho _0]^j.
\]
After the fixed finite disjoint refinement, regard every labelled atom as a relatively open polyhedral piece. Preserve all ancestor and branch labels in this refinement. Geometrically identical equations may be deduplicated, but distinct coefficient labels must not be erased.

First classify every defining affine form \(L\):

- If \(L\equiv0\), its equality or inequalities are tautological.
- If \(L\equiv c\ne0\), they have fixed truth value, or the equality is empty.
- Only ambient nonconstant forms are normalized, using
  \[
  L(t)=c+\ell\cdot t,\qquad \|\ell\|_\infty=1.
  \]
  No zero-gradient form is normalized.

Let \(\mathcal H_j\) consist of all nonconstant ambient original walls: ordering, support, endpoint, ancestor/branch, interval-label, and equality forms. For every lower-dimensional atom \(A\), its affine hull is a proper affine subspace of \(\mathbb R^j\). Hence it lies in at least one ambient nonconstant hyperplane \(H_A=0\), obtainable from the active original equalities or fixed linear combinations thereof. Add one such form for each lower-dimensional affine hull. This remains true even when some defining form restricts identically to zero on that hull: its ambient gradient can still be nonzero.

The mesh hyperplanes themselves are not added to \(\mathcal H_j\). Their number grows with \(\delta^{-1}\), and summing their strip volumes would not be \(O(\delta)\). Instead, if a mesh cell has \(\ell^\infty\)-diameter at most \(D_j\delta\), then:

- a cell crossing a full-dimensional support boundary lies within \(D_j\delta\) of that fixed boundary;
- a cell meeting a lower-dimensional atom lies within \(D_j\delta\) of its ambient hyperplane.

Thus, for a fixed mesh constant \(c_j\), the changed support is contained in
\[
\mathcal W_{j,\delta}
=
\bigcup_{L\in\mathcal H_j}\{t\in B_j:|L(t)|\le c_j\delta\}.
\tag{1}
\]
This is precisely the geometric input supplied by the parallel construction. Exact retention of odd products is stronger than necessary. If an odd terminal or equality piece is deleted, its tuples are allowed here because they lie in the ambient strips in (1).

For \(L(t)=c+\ell\cdot t\), choose \(i\) with \(|\ell_i|=1\). Fubini gives
\[
\operatorname{vol}\{|L|\le c_j\delta\}\cap B_j
\le 2c_j\delta(\rho _0-\eta _0)^{j-1}.
\]
Since \(1/(t_1\cdots t_j)\le\eta _0^{-j}\) on \(B_j\),
\[
K_{\rm geom}
=
\sum_{j=1}^J
2c_j\eta _0^{-j}(\rho _0-\eta _0)^{j-1}
|\mathcal H_j|
\tag{2}
\]
is finite and depends only on the fixed policy, labels, \(J,\eta _0\) and mesh convention—not on \(N\), \(\delta\), or the number of grid cells.

Under the frozen parity construction, \(a_N(d)\) is \(+1\) only for even squarefree \(d\), and \(-1\) only for odd squarefree \(d\), while
\(\lambda_N(d)=\mu(d)\mathbf 1_T(d)\). Hence
\[
|a_N(d)-\lambda_N(d)|\le1.
\]
If one used arbitrary coefficients in \(\{-1,0,1\}\) without this parity restriction, the safe factor would be \(2\).

### 2. Reciprocal-prime mass, including equality atoms

Define
\[
\nu_N=\sum_{\substack{p\\
\eta _0\le \log p/\log N\le\rho _0}}
\frac1p\,
\delta_{\log p/\log N}.
\]
Mertens’ theorem in fixed positive-exponent intervals gives, uniformly in the factorization of \(N\),
\[
\nu_N\Rightarrow \frac{dt}{t}
\quad\text{on }[\eta _0,\rho _0].
\]
Indeed, intervals converge first, and finite box approximations then give convergence on continuous functions. Endpoint inclusion changes a reciprocal-prime sum by at most \(N^{-\eta _0}=o(1)\).

Taking finite tensor products,
\[
\nu_N^{\otimes j}\Rightarrow
\mu_j:=\frac{dt_1\cdots dt_j}{t_1\cdots t_j}.
\]
Every set in (1) is closed and has boundary of \(\mu_j\)-measure zero because its boundaries are ambient nonconstant affine hyperplanes. Portmanteau, equivalently a finite ambient-box outer approximation, therefore yields
\[
\nu_N^{\otimes j}(\mathcal W_{j,\delta})
\le \mu_j(\mathcal W_{j,\delta})+\omega_{N,\delta}
\le K_{\rm geom}\delta+\omega_{N,\delta},
\tag{3}
\]
where \(\omega_{N,\delta}\to0\) uniformly over even \(N\), with \(\delta\) fixed before \(N\).

For an upper bound, one may drop prime ordering, distinctness and the restrictions \(p\nmid N\). Thus (3) bounds the reciprocal \(1/d\)-mass of all changed tuples, including exact equality and lower-dimensional atoms. No singleton or arithmetic exclusion is used.

For rough squarefree \(d\) of rank at most \(J\),
\[
\frac1{\phi(d)}
=\frac1d\prod_{p\mid d}\left(1-\frac1p\right)^{-1}
\le \frac{(1-N^{-\eta _0})^{-J}}d.
\tag{4}
\]
Consequently,
\[
\sum_{\text{changed }d}\frac{|a_N(d)-\lambda_N(d)|}{\phi(d)}
\le
(1-N^{-\eta _0})^{-J}
\bigl(K_{\rm geom}\delta+\omega_{N,\delta}\bigr).
\tag{5}
\]

Rank zero is separately unchanged by the stipulated construction, so it contributes no wall mass.

### 3. Exact \(V_N(w)\) factor

Put \(w=N^{\eta _0}\) and
\[
M(w)=\prod_{2<p<w}\left(1-\frac1{p-1}\right).
\]
For even \(N\), exact separation of prime divisors below and above the cutoff gives
\[
V_N(w)
=
M(w)\frac{C_N}{C_2}
\prod_{\substack{p\mid N\\p\ge w}}\frac{p-2}{p-1}.
\tag{6}
\]
The endpoint convention is exact: \(V_N\) omits \(p<w\), whereas rough primes satisfy \(p\ge w\). Hence a prime divisor \(p=w\), if possible, belongs to the final product in (6).

Mertens’ product theorem gives
\[
M(w)
=
2\prod_{p<w}\left(1-\frac1p\right)
\prod_{2<p<w}\left(1-\frac1{(p-1)^2}\right)
\sim \frac{2e^{-\gamma}C_2}{\log w}.
\]
The factors in the final product of (6) are at most one. Therefore, for sufficiently large \(N\), uniformly over even \(N\),
\[
V_N(N^{\eta _0})
\le
\frac{4e^{-\gamma}}{\eta _0}\frac{C_N}{\log N}
=:K_V\frac{C_N}{\log N}.
\tag{7}
\]
Combining (5) and (7) proves
\[
V_N(w)\sum_{d\ {\rm rough}}
\frac{|a_N(d)-\lambda_N(d)|}{\phi(d)}
\le
\frac{C_N}{\log N}K_V(1-N^{-\eta _0})^{-J}
\bigl(K_{\rm geom}\delta+\omega_{N,\delta}\bigr).
\tag{8}
\]
Thus any prescribed wall error is obtained by choosing fixed
\(\delta>0\) sufficiently small before \(N\). The remaining error is
\(o(C_N/\log N)\), uniformly over even \(N\), because
\(\omega_{N,\delta}\to0\) is a scalar Mertens/weak-convergence error independent of the factorization of \(N\).

### 4. Absolute rough mass

Since \(|a_N(d)|\le1\), dropping all masks, ordering, squarefreeness and \(p\nmid N\) restrictions gives
\[
\sum_{d\ {\rm rough}}\frac{|a_N(d)|}{\phi(d)}
\le
\sum_{j=0}^J
\left(
\sum_{N^{\eta _0}\le p\le N^{\rho _0}}\frac1{p-1}
\right)^j.
\]
For sufficiently large \(N\),
\[
\sum_{N^{\eta _0}\le p\le N^{\rho _0}}\frac1{p-1}
\le
2\left(1+\log\frac{\rho _0}{\eta _0}\right).
\]
Hence one may take
\[
K_{\rm abs}
=
\sum_{j=0}^J
\left[
2\left(1+\log\frac{\rho _0}{\eta _0}\right)
\right]^j.
\tag{9}
\]

### 5. Signed beta attachment

The density calculation requires the following explicit inputs, not merely the notation \(B^\pm\):

1. \(B^\pm(m)=\sum_{q\mid m}b^\pm(q)\);
2. every \(q\) in the support has only prime factors \(<w\) and satisfies \((q,N)=1\);
3. the corresponding multiplicative divisor-density identity is available, so a rough \(d\) contributes
   \[
   \frac1{\phi(d)}L_\pm;
   \]
4. for the chosen fixed \(\varepsilon_\beta>0\),
   \[
   |L_\pm-V_N(w)|\le\varepsilon_\beta V_N(w).
   \tag{10}
   \]

No nonnegativity of \(L_-\) is assumed.

Because \(d\) has no prime factor below \(w\), and \(I_0\) is the small-prime indicator,
\[
I_0(n/d)=I_0(n).
\tag{11}
\]
Define
\[
\mathcal A_N(n)=
\sum_{\substack{d\mid n\\d\ {\rm rough}}}
a_N(d)
\begin{cases}
B^+(n/d),&a_N(d)>0,\\
B^-(n/d),&a_N(d)<0,
\end{cases}
\]
with zero terms omitted. If \(a_N(d)>0\), then
\[
a_N(d)B^+(n/d)\ge a_N(d)I_0(n/d).
\]
If \(a_N(d)<0\), multiplying \(B^-\le I_0\) by the negative coefficient reverses the inequality:
\[
a_N(d)B^-(n/d)\ge a_N(d)I_0(n/d).
\]
If \(a_N(d)=0\), the premise \(a_N\ge\lambda_N\) gives
\(\lambda_N(d)\le0\), and \(I_0\ge0\) gives
\[
0\ge\lambda_N(d)I_0(n/d).
\]
Using (11), every attached summand dominates the raw summand. Thus the raw pointwise majorant transfers.

By the stated multiplicative density premise,
\[
D(\mathcal A_N)
=
\sum_d\frac{a_N(d)}{\phi(d)}
L_{\operatorname{sgn}a_N(d)},
\]
while the raw small-prime tensor has density
\[
V_N(w)\sum_d\frac{\lambda_N(d)}{\phi(d)}.
\]
Using the same \(a_N\) in both terms,
\[
\begin{aligned}
\left|D(\mathcal A_N)-V_N(w)\sum_d\frac{\lambda_N(d)}{\phi(d)}\right|
&\le
V_N(w)\sum_d\frac{|a_N(d)-\lambda_N(d)|}{\phi(d)}
\\
&\quad+
\varepsilon_\beta V_N(w)
\sum_d\frac{|a_N(d)|}{\phi(d)}
\\
&\le
V_N(w)\sum_d\frac{|a_N(d)-\lambda_N(d)|}{\phi(d)}
+\varepsilon_\beta K_{\rm abs}V_N(w).
\end{aligned}
\tag{12}
\]
Choose \(\varepsilon_\beta\) so that
\[
\varepsilon_\beta K_VK_{\rm abs}
\]
is below the desired fraction of \(\varepsilon\), and then choose the fixed wall parameter \(\delta\) from (8). Both choices depend only on the fixed policy, \(J,\eta _0\), mesh convention and beta data, and are made before \(N\). This gives
\[
D(\mathcal A_N)
=
V_N(w)\sum_d\frac{\lambda_N(d)}{\phi(d)}
+O\!\left(\varepsilon\frac{C_N}{\log N}\right)
+o\!\left(\frac{C_N}{\log N}\right).
\]

### Self-audit and conditional status

- **Lower-dimensional/equality atoms:** included in ambient strips; no empty/singleton theorem is invoked.
- **Odd terminal leaves:** deletion is permitted in this general lemma only through the priced changed set. The parallel exact-odd construction is stronger and is not reproved here.
- **Rank zero:** assumed unchanged, as stipulated.
- **Coinciding intervals and labels:** labels survive the disjoint refinement; duplicate geometric equations do not create multiplicity. Exact diagonals and nearby diagonal strips are both covered by ambient affine walls.
- **Prime divisors of \(N\):** exclusions are dropped only in upper bounds; divisors above \(w\) are treated exactly in (6).
- **Remaining conditional inputs:** the parallel finite construction and \(a_N\ge\lambda_N\); the actual beta support/coprimality and density closeness; the multiplicative density identity; and the raw policy’s actual numerical density. Endpoint licences, global squarefreeness/masks, the finite labelled atom/tensor theorem, whole-box tensor compatibility and any identification with a previously named source coefficient are not verified here.
