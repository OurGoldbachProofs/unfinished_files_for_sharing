## Corrected conditional bridge

All component results below are used only at their stated paper-level conditional scopes.

Put \(L=\log x\), \(D=D_{\rm sm}\), \(R=R_{\rm prod}\), and \(\ell=qd\). Write
\[
X=\mathbf 1_{mn\equiv a\pmod{\ell r}},\qquad
C=\frac{\mathbf 1_{(mn,\ell r)=1}}{\varphi(\ell r)},\qquad
E=\mathbf 1_{mn=a}.
\]

### 1. Equality bookkeeping

Since \((a,\ell r)=1\), \(E=1\) implies \(X=1\) and \(C=1/\varphi(\ell r)\). Thus the original bracket on the equality support is \(1-C\), not zero.

I use the global channel-deletion route. Before truncation, replace \(X\) by \(X-E\), while leaving \(C\) unchanged. The frozen cleaned bracket is therefore
\[
(X-E)-C.
\]
On \(mn=a\), this retains the reciprocal mean \(-C\), and the difference from the original bracket is exactly \(1\). The reviewed global estimate for this deletion gives
\[
\mathcal D_{\rm original}
=\mathcal D_{\rm channel\text{-}clean}
+O\!\left(x^{0.8+o(1)}\right).
\]
For \(a<0\), \(E=0\), so there is no equality contribution. No blockwise equality term is subsequently added.

If “without equality” instead meant deleting the entire bracket on \(E\), that would not literally be the frozen Gram expression: one must first restore \(-CE\), at cost \(O(YR\,x^{o(1)})\) per block. The final equality contribution would then be \((1-C)E\). That alternative would replace, not supplement, the global deletion route. In a standalone block route, the corresponding linear equality error is
\[
O(YR\,x^{o(1)}),
\]
and summing actual blocks gives \(O(L^{C_{\rm blk}}x^{1-9\sigma+o(1)})\). I do not combine these routes.

### 2. Joint factor blocks and reserves

The factorization gives
\[
q_2=s_0r_0,\quad q_3=t_0u_0,\quad
d=s_0t_0,\quad r=r_0u_0,
\]
and hence
\[
q_2q_3=dr,\qquad DR\asymp Q_2Q_3.
\]
Consequently
\[
R\asymp \frac{Q_2Q_3}{D},\qquad
Y=QD,\qquad YR\asymp QQ_2Q_3.
\]
Using \(Q<Ux^{-\sigma}\) and the first strict reserve
\[
U^2Q_2Q_3^2<x^{1-8\sigma},
\]
one obtains
\[
YR\ll Ux^{-\sigma}Q_2Q_3
=x^{-\sigma}\frac{U^2Q_2Q_3^2}{UQ_3}
\ll \frac{x^{1-9\sigma}}{UQ_3}
\le x^{1-9\sigma}.
\]
This is stronger than the broader component requirement \(YR\le x^{1-\delta}\), where \(\delta=\sigma/3\).

Also \(D\le y^2=x^{2/\log\log x}\). Thus, eventually,
\[
D\le x^{\sigma-\delta}=x^{2\sigma/3},
\qquad
Y=QD\le Ux^{-\delta}.
\]

All factorizations \(d=s_0t_0\), \(r=r_0u_0\), including their multiplicities and all original \(q_2,q_3\) intervals, are already contained in the exact coefficient \(\eta_d(r)\). Hence there are only \(O(L^{C_{\rm blk}})\) actual \((D,R)\) blocks, not one block per \(d\) or per representation.

The modulus remains \(\ell=qd\), and \(\eta_d(r)\) remains inside the Gram form. There is no original external \(1/d\). The only such factor is in the reviewed spectral return
\[
E_2=\sum_{d\sim D}\frac{E_3(d)}d,
\]
where \(\sum_{d\sim D}1/d=O(1)\), and the strict spectral power supplies
\[
|E_2|\ll \frac{U^2}{DQ}x^{-\sigma/2}
=\frac{U^2}{Y}x^{-\sigma/2}.
\]

### 3. Positive \(q\)-majorization and Cauchy

Choose a fixed nonnegative \(\psi\) majorizing the actual \(q\)-support and use
\[
\Psi(q)=\psi(q/Q)\mathbf 1_{(q,a)=1}
\]
at the outer, nonnegative Gram stage. This removes the arbitrary coefficient and support of \(\gamma_1(q)\) by Cauchy before any signed decomposition. It does not widen \(S_1,S_2',S_3'\) separately. The resulting \(E_3\) has exactly the unmasked unit \(q\)-sum covered by the spectral review.

For a cleaned block \(S\), hypothesis (i) therefore gives
\[
|S|^2\ll VYL^{C_{\rm out}}
\bigl(S_1-2\Re S_2'+S_3'\bigr),
\]
with a nonnegative Gram expression. Write the component errors as \(\varepsilon_j\). Since \(M\) is real,
\[
S_1-2\Re S_2'+S_3'
=\varepsilon_1-2\Re\varepsilon_2+\Re\varepsilon_3
+P+V\Re E_2,
\]
because the truncated \(E_1\) is exactly zero. This does not set the full Poisson sum to zero; its tail is already in \(\varepsilon_2\).

Choose the requested accuracy in both the \(O_A\) estimates and the principal lemma to be \(K\). Then
\[
G:=S_1-2\Re S_2'+S_3'
\ll
\frac{U^2L^{C_1}}Y
+\frac{VU^2}{YL^K}
+RUx^{o(1)}
+\frac{VU^2}{Y}x^{-\sigma/2}.
\]
Here the second term includes both the two \(O_K\) errors and \(P\), since
\[
P\ll_K \frac{VU^2}{YL^K}.
\]
Therefore
\[
\boxed{
|S|
\ll
U\sqrt V\,L^{C_*}
+\sqrt{xYR}\,x^{o(1)}
+x^{1-\sigma/4}L^{C_{\rm out}/2}
+xL^{-(K-C_{\rm out})/2}.
}
\]
Thus the square roots are taken after Cauchy, the real-part coefficient is \(-2\), and the spectral term uses the earned \(D^{-1}\).

### 4. Parameters and logarithms

Fix a final target \(A\).

1. Let \(C_{\rm loss}\) include the actual block count and all fixed endpoint/support-decomposition logarithms. Choose
   \[
   A_1\ge A+C_{\rm loss}+1.
   \]
2. With the fixed divisor-moment constants already determined, choose \(C_\tau\) so that the large-\(\tau\) tail is \(O(xL^{-A_1})\). On the retained support define
   \[
   \beta_m=L^{-BC_\tau}\widetilde\beta_m,
   \]
   so \(|\beta_m|\le1\). Restoration will cost \(L^{BC_\tau}\).
3. Set
   \[
   A_0=A_1+BC_\tau.
   \]
4. Choose
   \[
   K\ge 2A_0+C_{\rm out}.
   \]
   Then the normalized principal block contribution is \(O(xL^{-A_0})\); after beta restoration and summing blocks it is \(O(xL^{-A})\).
5. Let \(M\) be the fixed weighted divisor-moment exponent in the reviewed principal lemma. For its unweighted saving \(K\), take
   \[
   b=K+3,\qquad
   2B_{\rm SW}\ge 3b+M+K+1.
   \]
   The rough-slot SW input is chosen at this \(B_{\rm SW}\), after \(K\), not at a universal exponent. The beta-restoration cost is already included in \(K\).
6. Choose \(C_{\rm sep}\) after these parameters, sufficiently large for the close-pair/source-separation tails. The direct-entry divisor-moment and Cauchy constants are independent of \(C_{\rm sep}\). Any later \(C_{\rm sep}\)-dependent fixed logarithms in strict-power prespectral terms are absorbed by their existing negative powers after choosing the final \(x_0\).
7. Choose \(x_0\) after all constants so that all strict reserves, \(H_1<1\), \(D\le x^{\sigma-\delta}\), and every fixed logarithm domination hold.

Finally,
\[
U\sqrt V=\sqrt{xU}\le x^{1-\delta/2},
\qquad
\sqrt{xYR}\le x^{1-9\sigma/2+o(1)},
\]
while the spectral term is \(x^{1-\sigma/4}L^C\). These, the global \(x^{0.8+o(1)}\) equality error, and the beta tail are all \(O_A(xL^{-A})\). No \(x^\epsilon\)-mesh is used.

Hence, conditionally on the frozen entry estimates, the spectral primary inputs and corrected Bessel bound, the rough-slot SW/principal lemma at the chosen accuracy, the beta-tail estimate, and the stated block decomposition,
\[
\boxed{\mathcal D_{\rm local}\ll_A \frac{x}{(\log x)^A}}
\]
for every fixed \(A\). This remains a conditional paper-level local medium statement: no GRH, physical-policy, below-half, long-branch, or new/numerical-\(a\) case is claimed. Only the ordinary divisor bound for \(\widetilde\beta\) is used; no small-prime beta third-modulus extension is asserted.
