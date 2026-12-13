## Conditional bridge

Treat (i)–(iv), the quoted spectral return, the rough-slot SW/principal lemma, and the global equality bound only as named conditional inputs. No component is upgraded here to an independently accepted theorem.

Put \(L=\log x\), \(D=D_{\rm sm}\), and \(R=R_{\rm prod}\).

### 1. Joint smooth/rough blocks

The factorization gives
\[
q_2=s_0r_0,\qquad q_3=t_0u_0,\qquad
d=s_0t_0,\qquad r=r_0u_0,
\]
hence exactly
\[
q_2q_3=dr,\qquad DR\asymp Q_2Q_3.
\]
Consequently
\[
YR\asymp (QD)\frac{Q_2Q_3}{D}=QQ_2Q_3.
\]
Thus \(d\) is not an independent large parameter once the \(Q_2,Q_3\) block is fixed. Moreover, using \(Q<Ux^{-\sigma}\), \(Q_3\ge1\), and the first strict reserve,
\[
\begin{aligned}
YR
&\ll Ux^{-\sigma}Q_2Q_3\\
&\le x^{-\sigma}U^2Q_2Q_3^2
<x^{1-9\sigma}
\le x^{1-\delta}.
\end{aligned}
\]
Also \(D\le y^2=x^{2/\log\log x}\), so eventually
\[
Y=QD<Ux^{-\sigma}D\le Ux^{-\delta}.
\]

The factors \(s_0,t_0\) are collected jointly in \(\eta_d(r)\); all original \(q_2,q_3\) intervals and factorization multiplicities remain there. Hence there is no additional representation count. The parent has only
\[
N_{\rm blk}\ll L^{C_{\rm blk}}
\]
actual \((D,R)\) blocks, not one block for every \(d\).

The variable \(d\) remains inside the Gram/principal argument because its actual modulus is \(\ell=qd\), its coefficients are \(\eta_d(r)\), and the spectral return is \(E_3(d)\). There is no original external \(1/d\). The only \(D^{-1}\) is the one in
\[
E_2=\sum_{d\sim D}\frac{E_3(d)}d,
\]
which was bought by the strict spectral power and is already included in hypothesis (iii).

### 2. Cauchy assembly

Let \(S^{\ne}\) denote the block after removing exact equality, with retained normalized \(\beta\). Write the errors in (i) as \(\varepsilon_j\). Since \(M\) is real,
\[
\begin{aligned}
S_1-2\Re S_2'+S_3'
={}&\varepsilon_1-2V\Re E_1-2\Re\varepsilon_2\\
&+P+V\Re E_2+\Re\varepsilon_3.
\end{aligned}
\]
The \(M-2M+M\) cancellation is exact. The truncated \(E_1\) is zero because
\[
H_1\le x^{-9\sigma}L^5/Q_3<1.
\]
This does not assert that the full nonzero Poisson sum is zero: its omitted tail is already in the stated error.

Choose the logarithmic exponent \(K\) in both the \(O_A\) terms and the principal estimate. By (ii), at the same actual \(d\)-support,
\[
P\ll_K \frac{VU^2}{YL^K}.
\]
By (iii),
\[
|E_2|\ll \frac{U^2}{Y}x^{-\sigma/2}.
\]
Using the Gram nonnegativity, the two \(RUx^{o(1)}\) errors, and the fixed logarithmic loss from (i),
\[
S_1-2\Re S_2'+S_3'
\ll
\frac{U^2L^{C_1}}Y
+\frac{VU^2}{YL^K}
+RUx^{o(1)}
+\frac{VU^2}{Y}x^{-\sigma/2}.
\]
Therefore
\[
\begin{aligned}
|S^{\ne}|^2
\ll VYL^{C_0}\bigg(
\frac{U^2L^{C_1}}Y
+\frac{VU^2}{YL^K}
+RUx^{o(1)}
+\frac{VU^2}{Y}x^{-\sigma/2}
\bigg),
\end{aligned}
\]
and hence, after renaming fixed logarithmic exponents,
\[
\boxed{
|S^{\ne}|
\ll
U\sqrt V\,L^{C_*}
+\sqrt{xYR}\,x^{o(1)}
+x^{1-\sigma/4}L^{C_*}
+\frac{x}{L^{K/2}}.
}
\]
Thus the proposed square-root errors are correct. In particular, the spectral term uses the saved \(D^{-1}\); replacing \(Y\) by \(Q\) would be incorrect.

### 3. Equality bookkeeping

For positive \(a\), the exact-equality contribution is not zero. Since \((a,qdr)=1\), on \(mn=a\) one has
\[
1_{mn\equiv a\pmod{qdr}}-\frac{1_{(mn,qdr)=1}}{\phi(qdr)}
=1-\frac1{\phi(qdr)}.
\]
For \(a<0\), there are no positive equality solutions. The equality first moment is bounded by divisor estimates as
\[
F_{\rm eq}\ll YR\,x^{o(1)}.
\]
There is again no \(1/d\) factor.

There are two consistent bookkeeping choices:

1. **Global parent route:** remove equality once before all truncations and use the supplied global bound \(x^{0.8+o(1)}\). Every later block is then equality-free, and no blockwise \(F_{\rm eq}\) is added.
2. **Standalone block route:** analyze the original block and add \(F_{\rm eq}\) once. Summing over disjoint blocks gives at most \(L^{C_{\rm blk}}x^{1-9\sigma+o(1)}\).

These routes must not be combined. Neither relies on cancellation of the equality term.

### 4. Normalization and logarithmic choices

Let the original coefficient satisfy \(|\widetilde\beta_m|\le\tau(m)^{B_\beta}\). On
\[
\tau(m)\le L^{C_\tau}
\]
put
\[
\beta_m=L^{-B_\beta C_\tau}\widetilde\beta_m,
\]
so \(|\beta_m|\le1\). Every retained-block estimate must therefore be multiplied by \(L^{B_\beta C_\tau}\).

For a requested final exponent \(A\):

1. Include all fixed losses from (i), endpoint decompositions, and the block count in a constant \(C_{\rm loss}\), and choose
   \[
   A_1\ge A+C_{\rm loss}+1.
   \]
2. Choose \(C_\tau\) after \(A_1\) and the fixed divisor-moment constants, sufficiently large that the smooth-part and large-\(\tau\) tails cost \(x/L^{A_1}\).
3. Set
   \[
   A_0=A_1+B_\beta C_\tau.
   \]
4. Choose \(K\ge2A_0\) in the principal and \(O_A\) estimates. After restoring beta normalization and summing blocks, the principal contribution is then \(x/L^A\) up to the already included fixed losses.
5. The SW exponent cannot be universal. In the supplied principal argument, for an unweighted saving \(K\), take the conductor cutoff
   \[
   b=K+3.
   \]
   If \(M\) is the fixed divisor-moment exponent, require the rough-slot SW input with exponent \(B_{\rm SW}\) satisfying
   \[
   2B_{\rm SW}\ge 3b+M+K+1.
   \]
   Thus \(B_{\rm SW}\) is chosen after \(K\), and the principal lemma is invoked at that accuracy.
6. Choose the fixed source separation cutoff \(C_{\rm sep}\) after these exponents, large enough for the required rapidly decaying tails. Its fixed support-decomposition loss is part of \(C_{\rm loss}\); it is not an \(x^\epsilon\)-mesh.
7. Finally choose \(x_0\) so that \(y^2\le x^{\sigma-\delta}\), \(H_1<1\), all strict reserves hold, and every displayed power saving dominates the fixed logarithms.

Indeed,
\[
U\sqrt V=\sqrt{xU}\le x^{1-\delta/2},
\]
because \(V\ge x^\delta\), while
\[
\sqrt{xYR}\le x^{1-9\sigma/2+o(1)},\qquad
YR\,x^{o(1)}\le x^{1-9\sigma+o(1)}.
\]
These, the spectral \(x^{1-\sigma/4}\), the global \(x^{0.8+o(1)}\), and the beta-tail bound are all absorbed into \(x/L^A\). No mesh count or \(x^\epsilon\) is used to manufacture a logarithmic saving.

### Conditional conclusion and audit

Summing the \(O(L^{C_{\rm blk}})\) actual blocks gives
\[
\boxed{\mathcal D_{\rm local}\ll_A \frac{x}{(\log x)^A}}
\]
for every fixed \(A\), conditionally on the pinned release and parameter tests, (i)–(iv), all named spectral primary inputs and the corrected Bessel bound, the rough-slot SW/principal estimate at the chosen \(B_{\rm SW}\), the beta-tail estimate, the equality bookkeeping, and the fixed block decomposition.

The audit is consistent: Cauchy is squared before taking the displayed square roots; the real-part coefficient is \(-2\); \(P\) enters once; only the truncated \(E_1\) is zero; beta normalization is restored; signed \(a\) and complex coefficients are retained; smooth-factor correlations remain in \(\eta_d(r)\); and no unsupported factor \(1/d\) or representation multiplicity has been inserted. This is not a GRH proof and does not claim the physical-policy, below-half, long-branch, or numerical-\(a\) cases.
