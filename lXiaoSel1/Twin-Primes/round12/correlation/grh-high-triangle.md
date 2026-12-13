# R12 — Under G₀ the true dense obstruction needs three large conductors at once

**Conditional paper certificate.** Use precisely the primitive Dirichlet GRH input G₀ and classical bridges of [R11 §§1–3](../../round11/correlation/grh-window.md). Its pinned declaration is [OAI.NumberTheory.GRH.generalized_riemann_hypothesis](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/FormalConjectures.lean#L179-L208). This is not an independent Lean replay. The projection in §4 is elementary and unconditional; the new application to the full prime statistic uses G₀. The final example concerns bounds on arrays, not the arithmetic truth of the desired sign.

## 1. Statement

Use [R9](../../round09/correlation/complete-numerator.md): \(X\) a large integer, \(L=\log X,\ I=(X,2X],\ I'=I+2,\ S=2\prod_{p>2}(1-(p-1)^{-2}),\ H=SX/L^2\), b the dyadic twin count divided by H. On the integers put
\[
 F(m)=1_I(m)1_{P^-(m)>X^{.265}}(\lambda(m)-.14),\qquad
 G(n)=1_{I'}(n)1_{\mathbb P}(n).
\]
Write \(\mu_*=.86\log(147/53)-1.14(1+c_3(.265))<-.37383\), the density in R9, with \(c_3(a)=\int_1^{1/a-2}\log t\,dt/(1+t)\). Keep a fixed nonnegative \(w\in C_c^\infty(1,2)\) of integral one. Put
\[
 Q=\sqrt X L^B,\quad D=X/Q,\quad
 J_Q=\sum_{j\ge1}w(j/Q)\sim Q,\quad W(x)=\sum_{j\ge1} w(xj)/(xj).
\]
Take B a sufficiently large **fixed** constant. For \(Q/L^{10}<r\le 2Q\) let \(\chi,\psi\) run over all characters modulo r, \(f_\chi\) the conductor, \(e(t)=\exp(2\pi i t)\) and
\[
 \tau_r(\chi;a)=\sum_{c\bmod r}^{*}\chi(c)e(ac/r),\qquad
 a_\chi=\frac{\tau_r(\bar\chi;1)}{\sqrt{\varphi(r)}}\sum_m F(m)\chi(m),\quad
 b_\psi=\frac{\tau_r(\bar\psi;1)}{\sqrt{\varphi(r)}}\sum_n G(n)\psi(n).
\]
These are the **sharp** sums with the imprimitive characters themselves (zero off units). For a sufficiently large fixed A, define
\[
 \mathcal T_r=
 \sum_{\substack{\chi,\psi\bmod r\\
  \min(f_\chi,f_\psi,f_{\chi\bar\psi})>r/L^A}}
 a_\chi \overline{b_\psi}\,
 T_{\chi\psi},\qquad T_{\chi\psi}=\frac{\tau_r(\chi\bar\psi;2)}{\varphi(r)} .
\]
Then, conditional on G₀,
\[
 \boxed{\quad
 \frac{\sum_{Q/L^{10}<r\le 2Q} W(r/Q)\mathcal T_r}{QJ_QH}
 =H^{-1}\sum_m F(m)G(m+2)-\mu_*+o(1).
 \quad}                                                     \tag{1}
\]
The expression is real by conjugation and \(c\mapsto-c\). By [R9 §1](../../round09/correlation/complete-numerator.md) its left side plus \(2b\) is at least \(.37474+o(1)\), using the earlier sieve inputs there. In particular a signed upper bound of .374 on the left along any unbounded scales would suffice for infinitely many twins. No such bound is shown.

The changes from [R9c](../../round09/correlation/elongated-modulus.md) are the almost square-root scale instead of \(Q>X^{7/12}\), the simultaneous character and quotient-conductor cutoff, and the quantitative consequences in §5. The new representation has only genuine prime/product polynomials, with no continuous offsets. It is **not** an additional main term to add to R11 or R9.

## 2. Removing the smaller moduli

Write \(\widehat F(\alpha)=\sum_m F(m)e(\alpha m)\) and likewise for G. Use the exact R9c delta decomposition with \(K_r(t)=\sum_c^*e(2\alpha)\widehat F(\alpha)\overline{\widehat G(\alpha)}\), \(\alpha=c/r+t/X\) inside the sum. Moduli \(r>D L^{10}\) have multiplier \(W(r/Q)\) on \(K_r(0)\); moduli \(r\le D L^{10}\) contribute
\[
 E_w(r/Q) K_r(0)+\frac{Q^2}{X}\int_\mathbb R V(rt/D) K_r(t)\,dt
\]
before the common division by \(QJ_Q\), with \(E_w(x)=O_j(x^j)\) for every fixed j and V a Schwartz function with \(V(0)=1\) as proved in R9. The atoms cost \(o(H)\) after division: use the additive large sieve at spacings \(\gg (D L^{10})^{-2}\) for total absolute samples \(O(X^2)\), then divide by \(QJ_Q\). The middle range \(D L^{10}<r\le Q/L^{10}\) also costs \(o(H)\), by the same R9c bound \(\ll (D/R+R/Q)X/L\) per dyad \(r\asymp R\) and geometric summation.

For the low integrals the energy bound of R9 §3 applies to the absolute Schwartz weights: the radii in the circle variable are \(1/(Qr)\), and the denominators satisfy \(r\le D L^{10}<Q\), so its packing argument is unchanged. The squared weighted norm of either transform in the dt measure summed over all these centers is \(O(X^2)\). Thus smoothing as in R11 §3 at relative transition \(L^{-100}\), and counting ordered prime products divided by their factorials, costs \(o(XH)\) before the factor \(Q^2/X\). For repetitions the squared coefficient discrepancy is \(O(\sum_{p>X^{.265}} X/p^2)\).

For each of F and G use the regular/pole splitting proved in R11 §§3–4. It applies to F here because its coefficients on the three factor counts are constant, so the same smooth boxes with one, two or three prime axes suffice. For each r there is at most one prime \(p>X^{.265}\) in r, to the first power, since \(r<X^{.53}\). For nonunits, fix the first occurrence of p and use the one or two remaining axes modulo \(r/p\), just as for the triple case in R11. The pole transform is independent of c and bounded by \(XL^C(1+|t|)^{-3}/\varphi(r)\). The regular transforms satisfy
\[
 \sum_c^*\int |V(rt/D)|\,|\mathrm{reg}(c,t)|^2\,dt
 \ll rX L^C\max(1,D/r)
\]
by (4) and the orthogonality calculation there (dt rather than \(dt/X\)), summing dyadic t tails by Schwartz decay. For \(|t|>X\) even trivial bounds suffice. Their total squared norm is at most \(X D^2 L^{C+20}=X^2 L^{C+20-2B}\), while the total squared pole norm is \(O(X^2 L^{C'})\). Here C and the other unspecified log exponents are fixed independently of B. Cauchy therefore removes all terms with a regular factor for B sufficiently large.

For pole-pole terms the complete numerator gives the Ramanujan sum \(c_r(2)\) of magnitude at most 2. Thus \(r>L^{B_1}\) contributes at most \(O(X^2 L^C\sum_{r>L^{B_1}}\varphi(r)^{-2})=o(XH)\) with \(B_1\) large enough. For smaller r, truncate at \(|t|\le L^{B_2}\) for sufficiently large fixed \(B_2\) using the displayed pole bound. Return to the original inputs by the same error estimates and replace \(V(rt/D)\) by 1 at negligible cost since \(D\) exceeds every log power. The [R7 §3](../../round07/correlation/signed-arcs.md) SW integral, with only the prime term on G, gives \((\mu_*+o(1))XH\); that calculation allows any sufficiently large fixed log powers. Multiplying by \(Q^2/X\) and dividing by \(QJ_Q\) gives \((\mu_*+o(1))H\). We are left with (1) but with \(K_r(0)\) instead of \(\mathcal T_r\).

## 3. Exact polynomials at the retained r

For any nonprincipal \(\chi\bmod r\), both raw character sums defining \(a_\chi,b_\chi\) are \(O(\sqrt X L^C)\). Here are details to avoid requiring smoothness of the final sums. On a prime dyad \(M\gg X^{.265}\), for any subinterval and real \(|t|\le X^4\),
\[
 \sum_{p\ {\rm in\ subinterval}} \chi(p)p^{it}\ll\sqrt M L^C.      \tag{2}
\]
Use its primitive nonprincipal inducer and remove primes dividing r at cost \(O(L)\). In the R11 explicit formula use a smooth approximation to the sharp subinterval with endpoints moved to half-integers and transition width \(X^{-10}\) **in the rescaled variable** \(p/M\); this does not change the sum. If empty, there is nothing to estimate. On any fixed bounded real-part strip the Mellin transform of that weight divided by \(\log(Mu)\), in variable u, is
\(\ll (1+|v|)^{-1}(1+X^{-10}|v|)^{-3}\) at imaginary part v. Indeed the first derivative has bounded integral and the fourth has integral \(O(X^{30})\) in log coordinates. Thus the sum over zero ordinates shifted by t costs \(L^C\) by the local zero count, and the moved contour at \(-1/2\) costs the same up to its scale factor; the residue at 0 and prime powers are harmless. This proves (2) using G₀, not the false assertion of rapid decay with constants independent of the transition.

For ordered products separate the product interval by Perron at half-integer endpoints with real part \(1/L\), height \(X^4\), keeping only dyads of product \(\asymp X\). The pointwise truncation error is \(O(X^{-3})\), and the integral costs \(O(L)\); (2) on every axis gives the claim. To revert from ordered to exact counts, squares and cubes are trivial. On a repeated-prime triple \(p^2q\), sum (2) over q for each p, then sum \(O(\sqrt X L^C/p)\) over p; cubes correct duplicate conventions at negligible cost. This proves the asserted raw bounds. The same proof with one large prime p fixed and one or two free axes has bound \(O(\sqrt{X/p} L^C)\) for a nonprincipal character on the free product.

For these r the nonunit part on F is negligible. Indeed whenever present it still has the form \(m=pu\) with just one \(p>X^{.265}\) dividing r to the first power. With \(r=pv\) the remaining u is a prime or a two-prime product, all its factors \(>X^{.265}>v\), and has phase \(e(cu/v)\). Its number of factors determines F exactly, including the case \(p\mid u\). Expand in characters modulo v. Orthogonality and \(|\tau_v(\chi;1)|\le\sqrt v\) bound the nonprincipal squared norm summed over c by \(O(r(X/p)L^C)\), since each unit modulo v occurs \(\varphi(r)/\varphi(v)\) times. The principal term is \(O((X/p)/\varphi(v))=O(XL/r)\) pointwise. The ordinary unit principal terms on either side are also \(O(XL/r)\). There are no nonunits on G. Because \(r>\sqrt X L^{B-10}\), all these discarded pieces have norms \(o(\sqrt{rX}L^{-C_1})\) for any required fixed \(C_1\), by taking B sufficiently large beforehand.

For the unit terms the transform on c is \(\varphi(r)^{-1/2}\sum_\chi a_\chi\chi(c)\), and similarly for b. By (2) and the Gauss bound,
\[
 |a_\chi|+|b_\chi|\ll\sqrt X L^C,\qquad
 \|a\|_2+\|b\|_2\ll\sqrt{r X} L^C                                 \tag{3}
\]
with principal coordinates now set to zero. The discarded pieces above therefore cost \(o(Q^2 H)\) by Cauchy and \(W(r/Q)\ll Q/r\). The remaining numerator is exactly \(\sum_{\chi,\psi} a_\chi\overline{b_\psi} T_{\chi\psi}\).

## 4. A projection on the conductor of the quotient

Without restriction the matrix T is unitary: it represents multiplication by \(c\mapsto e(2c/r)\) on the unit group in a normalized character basis (up to transpose). Removing \(\chi\) with \(f_\chi\le r/L^A\) costs at most
\[
 \ll r X L^{C-A/2} \tau(r)^{1/2}
\]
at r by (3), since each possible conductor f occurs at most f times and there are at most \(\tau(r)\) divisors. Here \(\tau(r)\) with no character denotes the divisor function. Restricting \(\psi\) costs the same.

For \(d\mid r\), mask T by \(f_{\chi\bar\psi}\mid d\). This matrix is the multiplication matrix for the conditional mean of \(e(2c/r)\) over units in the same residue modulo d. Indeed these are precisely the Fourier coordinates of that function that descend to d. For a unit \(c_0\bmod d\) the conditional mean is
\[
 \frac{\varphi(d)}{\varphi(r)}
 \sum_{\substack{c\bmod r\\ c\equiv c_0\bmod d\\ (c,r)=1}}e(2c/r).
\]
The sum has magnitude at most 3. To see this, write \(s=r/d\) and use inclusion-exclusion in divisors \(k\mid s\) with \((k,d)=1\), requiring \(k\mid c\). The class modulo \(dk\) has \(s/k\) lifts and its geometric sum is zero unless \(s/k\mid2\); those two possibilities cost at most \(1+2\). This proof includes repeated prime factors and even r. Thus the masked operator norm is at most \(3\varphi(d)/\varphi(r)\). By divisor Möbius inversion the norm for the exact conductor h is at most
\[
 \frac{3}{\varphi(r)}\sum_{d\mid h}\varphi(d)
 =\frac{3h}{\varphi(r)} .
\]
Removing every \(h\le r/L^A\) therefore changes the operator by \(O(L^{1-A}\tau(r))\), even with the two axis projections already imposed. This exploits orthogonality, not the entrywise Gauss bound. Hence the sum of all three deletion costs, weighted by \(W(r/Q)\), is \(o(Q^2 H)\) for large fixed A, using \(\sum_{r\le 2Q}\tau(r)\ll QL\). This proves (1).

## 5. A simultaneous population forced by few twins

All unspecified log powers here are fixed. If \(b=o(1)\) along some scales, there is a constant \(\eta>0\) such that on each sufficiently large such scale **at least \(Q/L^C\) different r** have
\[
 \mathcal T_r \ge \eta r X/L^2 .
 \tag{4}
\]
One may additionally require \(\tau(r)\le L^{C_2}\) and norm at most 2 for the masked operator. In fact the unmasked unit form costs \(O(r X L^C)\) per r by (3); remove the exceptional large divisor counts first using \(\sum\tau(r)\ll QL\) and \(C_2\) sufficiently large. The total mask costs from §4 are absolute, so they remain negligible on this exceptional set. Take A much larger than \(C_2\). On the good r, any contributions below (4) together contribute from above \(O(\eta Q^2 X/L^2)\), whereas (1) requires a fixed positive multiple of \(Q^2 X/L^2\). Each retained weighted term is \(O(Q X L^C)\). This gives the asserted count.

For each such r at least \(r/L^{C'}\) distinct \(\chi\) have **row** real part at least \(\eta X/(2L^2)\). Indeed smaller rows contribute from above at most half of (4), while the absolute total on any k rows is at most \(O(X L^C\sqrt{kr})\) by (3) and the norm 2. The same holds for columns. Each individual pair costs \(O(XL^C/\sqrt r)\) by \(|\tau_r(\nu;2)|\le3\sqrt r\), proved in [R7 §4](../../round07/correlation/signed-arcs.md). Thus there are also at least \(r^{3/2}/L^{C'}\) pairs with positive real contribution. Across all r there must be at least \(Q^2/L^{C''}\) **distinct primitive inducing characters** on each axis: any such conductor exceeds \(Q/L^{10+A}\), so it can occur for at most \(2L^{10+A}\) moduli. This does not claim that every positive row contains many positive columns with large column sums.

## 6. Why square-root caps and energy alone stop here

This is a test of the estimates, not a model of Möbius or prime arithmetic. Even on prime r in a fixed subinterval of \((Q,2Q)\) where \(W(r/Q)\gg_w1\), the masked bilinear operator can attain the required total scale with bounded arrays. Let \(u_c=\sqrt{K X/L}\,\sigma_{\{\pm c\}}\) for independent random signs on pairs of opposite units modulo r, with K any fixed positive constant, and \(v_c=e(2c/r)u_c\). Use their unitary character coefficients for \(a,b\) respectively. The coordinates are \(O_{K}(\sqrt X)\) simultaneously for a choice of signs, by the elementary subgaussian bound and a union bound over characters: each real or imaginary part is a sum of independent signs with sum of squared scalar coefficients \(O(KX/L)\). Thus (3) holds even with the single-coordinate logarithms dropped. The full bilinear form equals \(\varphi(r) K X/L\). Removing principal coordinates changes it by \(O_K(X\sqrt{r/L})\), and deleting the diagonal changes it by \(O_K(X/L)\) since \(T_{\chi\chi}=-1/(r-1)\). These are **all** the exclusions for prime r.

By the ordinary prime number theorem, summing these arrays on the indicated prime r and using zero arrays elsewhere gives at least a positive constant times \(K Q^2 X/L^2\), even though the summed squared norms are \(O_K(Q^2 X/L^2)\), below the global large-sieve allowance \(O(Q^2 X/L)\). There is no claim that the arrays at different moduli come from the same integer sequences or from actual critical zeros. The calculation explains quantitatively why a mere single-character GRH cap, even with small-conductor deletion and the stated energy bounds, does not force the desired signed upper bound. A further cross-character or cross-modulus arithmetic input distinguishing the genuine arrays is needed.
