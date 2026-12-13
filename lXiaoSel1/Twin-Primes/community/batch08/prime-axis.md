# PA · Allow cancellation along the largest prime in the modulus

**One open arithmetic question, with a weaker fixed-box formulation in §4.** This is a sufficient input for the earlier [signed estimate](arithmetic-targets.md), not a conclusion of it. The split into zero or one medium prime in §4 there is *not* counted as two additional tasks.

## 1. Stronger maximal version (not a separate card)

For fixed \(h\in\{-2,2\}\) and a fixed nonnegative smooth V compactly supported in \((1,2)\), put
\[
 E_h(q)=\sum_{q\mid m}V(m/X)1_{\mathbb P}(m+h)
             -\frac1{\varphi(q)}\int_X^{2X}\frac{V(u/X)}{\log(u+h)}\,du .
\]
The sum means positive integers m divisible by q. Let \(P^+(k)\) be the largest prime factor with \(P^+(1)=1\). For positive odd squarefree k with \(P^+(k)\le X^{.45}\), define
\[
 M_h(k)=\sup_{1\le Y\le\sqrt X}
 \left|\sum_{\substack{p\ {\rm prime},\,P^+(k)<p\le Y\\X^{.49}<kp<X^{.9999}}}
                E_h(kp)\right|.
\]
Is it true for each h and V, along positive integers \(X\to\infty\), that
\[
                            \sum_k M_h(k)=o(X/\log^2 X)?            \tag{PA}
\]
The k sum is finite because empty sums are zero. The prime in the inner sum is a factor of the **modulus**, not the sampled prime \(m+h\).

An absolute estimate summed over all odd squarefree moduli through \(X^{.9999}\) would suffice, since \(p=P^+(kp)\) is unique. Conversely (PA) asks for neither individual absolute values inside the p sum nor any modulus containing a prime beyond \(\sqrt X\) or a second prime above \(X^{.45}\). No formal strict implication between unsolved prime statements is asserted. For a k with \(N\) consecutive prime entries an alternating artificial error vector \(+1,-1,+1,\ldots\) has maximal initial sum one and full absolute mass N. In the opposite direction single-entry rows allow no averaging at all.

## 2. Transfer to the signed lower bound

Assume (PA) for both h, for the same V of mass one. We prove
\[
       \lim_{\sigma\downarrow0}\limsup_X|\mathcal D_{h,\sigma}|=0     \tag{1}
\]
for the test of (1) in [the signed estimate](arithmetic-targets.md). In fact it suffices to assume (PA) on a common subsequence for a subsequential conclusion.

The coefficients \(a_d=\mu(d)\Psi'(D)K_e(1-\log_X d)\) are bounded absolutely. Split into their positive and negative parts **before** applying upper and lower presieves. Hold \(\sigma\) fixed and small. Apply [R30 §2](../../round30/repository/eh-transfer.md) to the exclusion of primes \(2<r\le w=X^\sigma\) from m. The factor 2 is automatic on the true prime row at large X. In block \(w^{2^{-j-1}}<r\le w^{2^{-j}}\) use upper Bonferroni through degree \(2\lceil\sigma^{-1/2}\rceil+2j\) and for the lower bound subtract the sum of the one-block differences times the other upper bounds. In each envelope every auxiliary squarefree \(\ell\) has coefficient \(|b_\ell|\le1\), since the correction terms have exactly one overfull block. Its primes are \(\le w\) and \(\ell\le X^{O(\sqrt\sigma)}\). Choose \(\sigma\) sufficiently small that \(\ell<X^{.0001}\), so
\[
                  X^{.49}<d\ell<X^{.9999}.
\]
In the main terms each block has local weight \(1/(r-1)\) at r and bounded reciprocal sum. Its relative truncation error has a factorial tail; by R30 the sum of these relative errors is \(O_A(\sigma^A)\) for every A. The full normalised harmonic comparison costs at most \(O(\sigma^{-2})\): one \(O(1/\sigma)\) from \(I_h\prod_{2<r\le w}(1-1/(r-1))/H\) and another from \(\prod_{w<r\le X}(1+1/(r-1))\). Thus main-term errors vanish after the two limits.

For the remainder, choose \(p=P^+(d)\), \(k=(d/p)\ell\). This is possible since \(d>X^{.49}\). Then \(p>P^+(k)\), \(P^+(k)\le X^{.45}\) by the **second** large prime restriction, and k is odd squarefree. In the reverse direction k uniquely specifies \(\ell=\prod_{r\mid k,r\le w}r\) and \(d/p=k/\ell\). The sieve coefficient, whether it is zero or not, does not vary with p. Nor does the sign \(\mu(d)=-\mu(k/\ell)\).

For fixed k impose all remaining d tests by zero extension in p. As a function of \(x=\log_X p\) on the allowed interval, the resulting positive or negative coefficient has norm plus total variation bounded by \(O_\sigma(1)\), uniformly in k and X. Indeed there are at most \(1/\sigma\) primes in \(k/\ell\) on nonempty rows. Each marked summand of degree at most three has finitely many fixed linear cut points in x: the complementary totals in EC, the half threshold, the F test, and in the repair the one-medium threshold and three-label sum. The cutoff on the number above .001 gives only a further jump. On all pieces the rational functions have bounded derivatives since singleton denominators have \(1-x\ge.5\), the large complementary denominator uses \(v>.5\), and on the support of W all four labels are at least .144. The kernel is piecewise smooth with bounded derivative. An indicator of the square-root endpoint, either strict or weak, costs one jump. Positive and negative parts do not increase variation.

Summation by parts in p therefore bounds the contribution for k by \(O_\sigma(M_h(k))\), even though the maximizing endpoint may vary with k. At fixed \(\sigma\) the (PA) hypothesis pays these errors after normalisation. Sending \(\sigma\downarrow0\) proves (1). This argument would not follow merely from a signed total over all k, or from a limsup over X chosen separately for opposite h.

Consequently \(PF+8.5PP\ge .2202-o(1)\), where \(PF=[P,F]+[F,P]\). By the joint comparison, \(\limsup_X[Z,Z]\ge3.50\) for the same V would now give infinitely many twins. (PA) is not known here and does not by itself give the separate ZZ input. With the classical density comparison alone the conditional PF threshold becomes .2064 and it would suffice to have \(\limsup_X[Z,Z]\ge3.507\).

## 3. Concrete ways to attack the maximal version

1. **Spread over prime factors of the modulus.** Write \(m=kpr\). On dyadic boxes \(k\asymp K,p\asymp P\) the complementary integer has scale \(X/(KP)\), still at least a fixed small power on the top boundary. Keep \(p>P^+(k)\) when interchanging p and r. Decompose the varying upper endpoint into dyadic intervals on the prime index (at most a logarithmic covering cost). A bound with log savings on the sum of the corresponding maximal errors over k would be actual payment. An estimate only on the whole p interval does not imply the needed maximum.
2. **Separate the sparse and dense rows.** Near \(P^+(k)\) a p interval can be so small that no cancellation is forced. First try to control those by an upper bound on the number and harmonic weight of compatible k, and retain the signed inner sum in the remaining rows. For the latter a maximal large-sieve estimate after expanding the shifted prime could use the freedom to factor k, not two uncontrolled co-large primes. Slicing into fixed p values and taking absolute values first destroys this possible gain.
3. **Acceptance.** A partial result must specify ranges of k,p, the complementary scale, uniformity in the endpoint, the actual residue h, the precise saving relative to \(X/\log^2X\), and what is left at top level. Either one sign on a genuine range or both signs at a lower level is meaningful if labelled partial. Synthetic errors, distribution at shifts averaged over h, or the replacement of \(m+h\) by its smooth model do not resolve (PA).

## 4. The proposed question PA: fixed prime intervals suffice

For the same h,V, take any **fixed rational** \(0<\gamma<\alpha<\beta<1/2\), \(\gamma\le .45\). Is it true that
\[
 \boxed{\ \sum_{\substack{k\ {\rm odd\ squarefree}\\
          X^{.49-\alpha}<k<X^{.9999-\beta}\\P^+(k)\le X^\gamma}}
  \left|\sum_{X^\alpha<p\le X^\beta,\ p\ {\rm prime}} E_h(kp)\right|
                   =o(X/\log^2X)\ ?\ }                              \tag{B}
\]
This is the only arithmetic card. There is no supremum and no uniformity in any of the three exponents. In particular the gap \(\alpha-\gamma>0\) can be arbitrarily small **but is fixed before taking the limit**. The maximal version would imply (B) by subtracting two initial segments. Instead of controlling such maxima as functions of the cofactor, one can retain a fixed prime sum with no cuts depending on k.

**Claim.** Assuming (B) alone for both signs implies (1) and the consequences at the end of §2.

**First freeze the selected labels, before expanding the presieve.** Fix a sufficiently small \(\sigma\). At this stage \(d\) is composed entirely of primes above \(w\), so its sorted list has bounded length. For each length partition exponent space by dyadic rational endpoints, with mesh tending to zero. Approximate \(a_d\) by a constant on each box, zero on boxes not contained in its support or intersecting a cut plane. Retain only boxes with distinct separated coordinate intervals (leave at least one full interval between neighbours). These choices include all the cuts in §2, including the thresholds at \(\sigma,.001,.45,.5\) and the total-size boundaries \(.49,1-e\). More precisely, discard boxes meeting any of the finitely many hyperplanes **where a coefficient formula or admissibility test changes**, ignoring tests identically constant on a stratum. The approximants, denoted \(a^{(j)}\), are uniformly bounded and converge off a finite union of hyperplanes.

For clarity, write \(A_d\) for the true presieved prime sum divided by H, \(B_d\) for the nonnegative subtracted main term divided by H, both as in §1 of the signed estimate. We have
\[
           \lim_{j\to\infty}\limsup_X
           \sum_d |a_d-a_d^{(j)}|(A_d+B_d)=0                        \tag{2}
\]
at fixed \(\sigma\). For \(B_d\) this is ordinary harmonic summation on selected lists with density proportional to \(\prod dx_i/x_i\), uniformly integrable at this fixed cutoff. For \(A_d\), repeated prime factors of m cost \(o(1)\) at fixed \(\sigma\); each remaining list of m has at most \(2^{O(1/\sigma)}\) selections. By [R31 §2](../../round31/repository/signed-second.md), every subsequential weak limit is dominated by \(4\mu_{\sigma,1}\). On the support the selection is **proper**, since its total is below \(1-e\) and the full list has total one. Thus any proper selected sublist has an absolutely continuous coordinate law under this domination (use a complementary coordinate for the sum constraint); the empty selection never qualifies. At each fixed j all discontinuities are null, so the limiting upper bound is at most four times the ordinary integral of the sum of the absolute errors over sublists. Bounded convergence gives (2). This also justifies dropping pairs of adjacent prime bands at this stage. Applying a mesh approximation only after expanding all absolute auxiliary divisor weights would not be justified by (2).

**Now freeze one box and presieve.** Its last interval is \((\alpha,\beta]\), with \(\beta<.5\). Every earlier prime is below a fixed rational exponent \(\gamma<\alpha\) with \(\gamma\le.45\). Choose \(\gamma\ge\sigma\), possible since the last interval is strictly above \(\sigma\) and \(\sigma<.001\); with no earlier prime just choose any such rational \(\gamma\). Put \(d=d_0p\) with p in the entire last interval. Every allowed \(d_0\) satisfies \(d_0>X^{.49-\alpha}\), \(d_0<X^{1-e-\beta}\), by the closed-box margins. For each envelope in §2, \(k=d_0\ell\) therefore lies in the range of (B); \(P^+(k)\le X^\gamma\). Its coefficient is constant in p, with \(d_0,\ell\) recovered uniquely by splitting k at w. The **whole** interval occurs, since the sign, all selection tests, and the approximated price have been frozen before introducing \(\ell\). Hence (B) controls the expanded remainder on this box in absolute value. There are finitely many boxes at fixed \(\sigma,j\), however large this number.

The harmonic truncation cost is still \(O_A(\sigma^A)O(\sigma^{-2})\) after summing over the boxes: they are disjoint as selected lists, and estimates for the two envelopes use the uniformly bounded absolute price. Take X to infinity, refine j using (2), and only then send \(\sigma\) to zero. This proves the claim without using the moving-endpoint hypothesis.

## 5. A narrower attack and what would count

One may fix the two prime-band endpoints and first seek an estimate for \(k\asymp K\), with \(k\) divisible by a divisor in a chosen power interval. The dual coefficient is an arbitrary sign on k only. After writing \(m=kpr\), this leaves a genuine prime variable p independent of that sign and of the cofactor cut. Compare the true prime at \(kpr+h\) with the local density **after** summing p. For \(K\) close to the top, r is short; testing a bilinear dispersion bound in p and one factor of k in that regime would address a different issue than improving ordinary small-modulus estimates. A usable partial result records the k-factor coverage and a saving that survives the sum over boxes in K (for example, a fixed extra logarithmic power on dyadic K alone may be lost). No numerical sample or cancellation over k without its arbitrary sign resolves (B).
