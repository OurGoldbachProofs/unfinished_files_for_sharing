# R11. What the pinned primitive Dirichlet GRH statement would buy

**Explicitly conditional here.** We take the standard primitive-character GRH conclusion as input G₀, *if* independently accepted. Static source inspection found the declaration below. No Lean execution or independent replay occurred; no GRH assumption is inserted in the unconditional estimates elsewhere. The analytic transfer in §§2–5 is our paper argument, **not** a Lean theorem of that repository.

## 1. Pin and theorem path

Pin: [openai/math@0a7d702ba75db81ba09de7600adeefcd637588c1](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1). File prefix here is **lean/OAI/NumberTheory/ExtendedRiemannHypothesis/**. [FormalConjectures.lean:179–208](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/FormalConjectures.lean#L179-L208) declares **OAI.NumberTheory.GRH.generalized_riemann_hypothesis** itself as a solution theorem listed in [lean/ComparatorChallenges/ExtendedRiemannHypothesis.json](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/ComparatorChallenges/ExtendedRiemannHypothesis.json). Quantifiers: every natural $q\ne0$, every primitive complex Dirichlet character modulo q, every complex s with $L(\chi,s)=0$ not in the embedded integer set **OAI.NumberTheory.GRH.trivialZeros** (lines 46–49), has $\Re s=1/2$. In particular this covers *every* primitive modulus and height, including conductor 1, not just a fixed list. There is no GRH hypothesis on that declaration and it has a proof body. The solution manifest permits propext, Quot.sound and Classical.choice, not a premise giving the desired zero statement. This is distinct from checking what axioms the compiled proof actually uses. At conductor one the value assigned at s=1 by a total Lean function is not the meromorphic residue; the simple pole and its residue in (3) below are classical inputs, not obtained by evaluating that function at one.

Actual calls, not just imports: for $q=1$, line 186 invokes **OAI.NumberTheory.ExtendedRiemannHypothesis.riemannHypothesis** at Main.lean:24–25, which invokes CriticalLine.riemannHypothesis (Rational.lean:85) with dedekindZeta_criticalLine. Otherwise line 208 invokes the file-private GRH.regularOffLine (124–154); it invokes **OAI.NumberTheory.ExtendedRiemannHypothesis.exists_artinLFunction** at 129, the finite omitted set at 134 and the cyclotomic Euler factor comparison at 154. [Main.lean:38–45](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Main.lean#L38-L45) uses artinCriticalStrip_of_criticalLine (LFunction/CriticalStrip.lean:40) on **OAI.NumberTheory.ExtendedRiemannHypothesis.dedekindZeta_criticalLine** at Main.lean:16–21. Its line 21 applies critical_line_of_comparison (Comparison/CriticalLine.lean:22) to Primes.primeTarget (Primes/Theorem.lean:123), hasDigitPrimes (Primes/Digit/Exists.lean:128), arithmeticBound (Activation/Theorem.lean:109) and gainLowerBound (Comparison/UnboundedGain.lean:32), each within OAI.NumberTheory.ExtendedRiemannHypothesis. Coverage here is that path, not an audit of the full 631-file subtree, imported mathematics or an equivalence proof for all definitions.

## 2. Statement and the part not requiring G₀

Let $L=\log X$, $H=SX/L^2$ as in [R8b](../../round08/correlation/adaptive-zero-window.md), with $I=(X,2X]$, $I'=I+2$. Use its actual adaptive input
$$
 F(m)=c_1 1_{E_1(a)}(m)+\xi_{2,q}1_{E_2(a)}(m)+\xi_{3,q,s}1_{E_3(a)}(m),
 \qquad 7/40\le a<1/3,
$$
where $E_j$ has j prime factors above $X^a$ counted with multiplicity, q,s are the first two in increasing order where applicable, the coefficients are bounded and the coefficient on primes is constant. Let G be the prime indicator on $I'$ or the prime plus three-prime indicator there with all factors above $X^\beta$ for $1/4\le\beta<1/3$. Put $g_0=1$ or $1+c_3(\beta)$ respectively. For a sufficiently large fixed A, put
$$
 \mathfrak G=\bigcup_{r\le X}\ \bigcup_{c\bmod r}^{*}
       \{\alpha:\|\alpha-c/r\|\le1/(r^2 L^A)\}.
$$
Under G₀ one has
$$
 \frac1H\int_{\mathfrak G}e(2\alpha)\widehat F(\alpha)
                 \overline{\widehat G(\alpha)}\,d\alpha
       =g_0\frac LX\sum_{m\in I}F(m)+o(1).
 \tag{1}
$$
The genuinely new conditional region has $R^2Y\le X/L^A$ for $Y=X/(R^2L^A)$ and $R\le Q_0=\sqrt X/L^{A/4}$. The much larger denominators are elementary. In fact on a dyad $R\ge Q_0$, for either input B,
$$
 \int_{\text{dyad union}}|\widehat B(\alpha)|^2\,d\alpha
 \ll \frac{X+R^2}{R^2L^A}\sum_n|B(n)|^2.
 \tag{2}
$$
Apply the elementary additive large sieve to the reduced rationals at **each fixed offset**, using spacing $1/(4R^2)$, and integrate over offsets of magnitude at most $1/(R^2L^A)$. This also follows by the derivative proof of [R9 §3](../../round09/correlation/complete-numerator.md). Summing (2) over the dyads from $Q_0$ to X costs $O((L^{-A/2}+L^{1-A})X)$. Cauchy pays every subset of this high tail unconditionally. We only need the union for smaller r.

## 3. Genuine effect of G₀ on primitive polynomials

Use the smooth cutoffs of [R8a §2](../../round08/correlation/zero-window.md) on the prime and triple output, and on the prime part of F. The transition $L^{-100}$ and omission of repeated triple factors by the symmetric ordered-triple convention cost $o(H)$ on any disjoint union by Parseval. In detail, the ordered product divided by six gives weight 1 for distinct factors; the difference is supported on at most $\sum_{p>X^\beta}O(X/p^2)$ integers. The ordered model itself is then used without deleting repeated tuples again. Do not smooth or assume multiplicativity of the adaptive pair and triple coefficients of F.

For a primitive character $\chi$ of conductor $\le X$, a smooth prime axis of length $M_i\gg X^{1/4}$ in a dyadic box has
$$
 \sum_p w_i(p/M_i)\chi(p)p^{it}
  =1_{\chi=\mathbf1} P_i(t)+E_i(t),
\quad
 \begin{cases}
 |P_i(t)|\ll M_i L^C (1+|t|)^{-10},\\
 |E_i(t)|\ll M_i^{1/2} L^C\log^2(2+|t|).
 \end{cases}
 \tag{3}
$$
Here and below C denotes fixed exponents independent of A. The first term is the residue at $1+it$ of the explicit formula with weight $w_i(y)/\log(M_i y)$. For the second term use the proof of [R8a (4)](../../round08/correlation/zero-window.md), **without** cutting the zero sum: each nontrivial zero now has real part $1/2$, and summing the rapidly decaying factors $(1+|t+\gamma|)^{-10}$ using the usual $O(\log(2f(2+|u|)))$ local zero count in a unit interval at u for conductor f costs at most $O(L+\log(2+|t|))$. The moved contour and prime powers are harmless with this allowance. Excluding any one specified prime from an axis costs $O(1)$ in E. Thus this is uniform in conductor and all heights, not an extrapolation of the earlier fixed-height truncation.

For one, two or three such axes of product length $M=\prod M_i$, the common Mellin product has an all-E term
$$
 |D_{\rm reg}(t)|\ll \sqrt M\, L^C\log^6(2+|t|)
$$
and only for conductor one a remainder containing a P factor, bounded by $M L^C(1+|t|)^{-7}$. Put $z=X(\alpha-c/r)$. After the common product cutoff, the former has
$$
 \int_{-Y}^{Y}|B_{\rm reg}(z)|^2\,dz\ll M L^C\max(1,Y),\qquad 0<Y\le X.
 \tag{4}
$$
Use the double Plancherel operator in R8a §3 on $|t|\le100\max(1,Y)$; on its complement integrate its kernel $K_z(t)$ by parts ten times, obtaining $O(L^C |t|^{-10})$ uniformly. The tail squared integral is bounded by the stated cost even at $Y<1$, because the amplitude of the all-E term is $\sqrt M$, **not** M. A pole-containing term after the cutoff satisfies
$$
 |B_{\rm pole}(z)|\ll M L^C (1+|z|)^{-3}.
 \tag{5}
$$
For $|z|\ge1$, integrate by parts in the kernel on $|t|\le |z|$ (the smooth whole-product argument is in $[1,3]$, so the phase derivative is bounded away from zero in units of $|z|$); the remaining t tail follows from the power seven. This treats mixed terms with only one pole factor as well.

## 4. Numerator orthogonality and the complete residue kernel

For $r\le Q_0$ there is at most one prime $p>X^\beta$ dividing r and it occurs to exponent one. For primes on either side use $g=1$. For a triple n first take $g=(n,r)$ and $v=r/g$. If $g=1$ simply exclude p from each axis when it exists. If $g=p$ specify the **first** position occupied by p in the ordered tuple, fix that axis and exclude p only from the preceding axes. The two remaining primes are units modulo $v<X^{1/4}$, even if a later position is again p. This partitions the tuples once; no independence assumption on repeated factors is needed. In every case $n=gk,\ (k,v)=1$, $M\asymp X/g$ for the free dyads, and the phase in k is $e(ck/v)e(zgk/X)$. The common product cutoff has argument $gk/X$, so (4)–(5) use **z**, not $z/g$.

Expand the rational phase by all characters modulo v (each induced from a primitive one). Their unit restriction is automatic, so the primitive versions can be used in the polynomials. Coefficients are $\tau_v(\bar\chi_v)\chi_v(c)/\varphi(v)$ and have magnitude at most $\sqrt v/\varphi(v)$. Over reduced c modulo r, each unit modulo v has multiplicity $\varphi(r)/\varphi(v)$. Orthogonality therefore bounds the sum of regular squared norms over numerators at one r in the $d\alpha=dz/X$ measure by
$$
 \ll L^C\frac{\varphi(r)v}{\varphi(v)^2}\,\varphi(v)
       \frac{M}{X}\max(1,Y)
 \ll L^C r\max(1,Y).
$$
Use $\varphi(r)\le g\varphi(v)$. Logarithmically many product boxes cost fixed extra powers. On dyad $R\le r<2R$ this gives
$$
 O\big(L^C R^2\max(1,Y)\big)
 \ll X L^{C-A/2}.
 \tag{6}
$$
For nonnegative squared norms enlarging to complete arcs is legitimate. Thus after summing over dyads this is negligible against the other genuine transform on the disjointly assigned set by Parseval and Cauchy, once A is fixed sufficiently large.

The pole-containing terms are independent of c: their coefficient is $\mu(v)/\varphi(v)$. By (5) and $\varphi(r)\le g\varphi(v)$, each full pole transform at r is
$$
 \frac{X}{\varphi(r)}\,b_r(z),\qquad |b_r(z)|\ll L^C(1+|z|)^{-3}.
 \tag{7}
$$
On the lower-denominator union give priority to smaller denominators. As in [R8a (2)](../../round08/correlation/zero-window.md), at most $O(rL^{1-A})$ numerators at r are cut: replace $X^{\theta-1}$ there by $L^{-A}$. By (7) the pole energy on all those cut numerators at one dyad is $O(X L^{C+1-A})$, using $\varphi(r)^{-1}\ll L/r$. This pays the restoration of complete arcs by Cauchy, since each dyad has disjoint arcs and the opposite transform on it has squared energy $O(X)$ (or $O(X L^C)$ for a pole part). No incomplete numerator cancellation is asserted.

## 5. Fixed frequency 2, adaptive inputs, and limits of the transfer

At $r\le L^B$ with B a sufficiently large fixed constant, use (6) and the tail (7) to restrict to $|z|\le L^{B_0}$ with fixed $B_0$ chosen after B. The inner arcs lie inside the widths and are uncut for large X if $A>B+2$, by the cut count. Return to the sharp original inputs there, using Parseval on their disjoint union. The adaptive SW calculation of [R8 literature §2](../../round08/literature/adaptive-hybrid-arcs.md) gives precisely the right side of (1), including the local factor S in H.

For larger r the prime part of F is treated by (3)–(7) too. Pairing the two complete pole terms costs $O(X L^C\sum_{r>L^B}1/\varphi(r)^2)$ because $|c_r(2)|\le2$ for the Ramanujan sum and the sole c dependence is $e(2c/r)$. This is negligible.

For the other F parts, pairing with (7) and integrating z gives a sum over m of
$$
 F(m)\frac{c_r(m+2)}{\varphi(r)}\,U_r(m/X),\qquad
 U_r(s)=\int_{|z|\le X/(r^2L^A)}\overline{b_r(z)}\,e(z(s+2/X))\,dz .
$$
By (7), $\|U_r\|_\infty+\operatorname{Var}_{[1,2]}U_r\ll L^C$. Thus [R8b §§4–6](../../round08/correlation/adaptive-zero-window.md) apply with $f=1$, no Mellin twist, and no squarefree restriction on r. For clarity, the only adjustments needed are:

* For $(m,r)>1$ fix a common prime $p>X^a$, so $p\nmid m+2$. Writing $r=pv$ gives $(r,m+2)=(v,m+2)$ even when $p\mid v$. Hence $\sum_{r\asymp R,p\mid r}|c_r(m+2)|/\varphi(r)\ll L^2\tau(m+2)/p$ by divisor expansion. The total nonunit cost per dyad is $O(X^{1-a+o(1)})$.
* On units the multiplicative Fourier coefficient of $c_r(m+2)/\varphi(r)$ at a character of conductor h is bounded by $3h/\varphi(r)^2$, from the frequency-one and frequency-two Gauss sums of [R7 §4](../../round07/correlation/signed-arcs.md). This holds with no restriction on r. The two axes, common endpoint Fourier envelope, and the large sieve of R8b (7)–(9) now cost
$$
 \ll XL^C\big(R^{-1}+X^{-a/2}+R/\sqrt X\big)
$$
per dyad (use $f=1$ on the penultimate line of (9)). The selector remains arbitrary on q or the ordered first two primes, **not** on the final prime or an arbitrary individual product. The upper endpoint $Q_0$ pays the last term.

The constants C in the large-r estimates are fixed by the cutoffs, Plancherel, the fixed number of factors and arithmetic separation before B,A are chosen. Choose B large enough for the dyadic savings, then A much larger than B and all those constants, then $B_0$ large for the low-r tail. This proves (1) conditional on G₀ and the stated classical analytic bridges.

### Concrete P statistic and non-implications

For $a=.265$, $F=1_I R_a(\lambda-.14)$ and prime G, (1) gives the normalized contribution
$$
 .86\log(147/53)-1.14(1+c_3(.265))+o(1)<-.37383+o(1).
$$
Thus if the normalized dyadic twin count is $o(1)$ on some scales, the complementary integral must carry at least $.37474+o(1)$ on those scales by [R9 §1](../../round09/correlation/complete-numerator.md). It is **not** shown to be smaller. In particular the union has measure $O(L^{1-A})$, not most of the circle. The same main term was already present on the smaller unconditional R8 domain; it must not be added again. Separately (2) pays the high tail without any zero theorem.

The input G₀ is a zero-location assertion. The bridge uses, independently, the classical explicit formula from Mellin inversion of the logarithmic derivative, the functional equation and contour bounds, the local count of zeros including multiplicity, prime-power removal, and the elementary harmonic-analysis and sieve arguments identified above. None is asserted to follow from the wording of the terminal Lean theorem alone. The result is an **integrated** estimate uniform for the allowed bounded row selectors $\xi$, including those chosen using the labels. It does **not** bound individual real additive offsets throughout the circle by square-root cancellation, nor an arbitrary selector depending on the final factor. Without G₀, only the smaller [R8c](../../round08/correlation/triple-correction.md) union and elementary high tail have been paid here.
