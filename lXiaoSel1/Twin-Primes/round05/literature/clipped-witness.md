# R5 / A simultaneous witness against the capped and uncapped gates

**Paper separation result for review.** The new cap \(K=12/5\) avoids charging spectacular individual rows. Yet even an edit with **all ordinary rows at most \(2+o(1)\)**, all Boolean PSD moments and shared-factor exclusions to a subpower radius, has a capped moment greater than 4.89543 in units of \(S^2M_0\). This is about the listed information, not a disproof of any genuine prime estimate.

## 1. The table

Use the notation \(X<m\le2X\), \(n=m+2\), \(a=.175\), \(q=P^-(m)>X^a\) prime, \(L=\log X\), \(\ell=\log L\), \(Z=\exp(L/\ell^3)\), \(M_0=X/L,\ H=SX/L^2\) of [the row PSD note](row-psd-radius.md) and \(x_q,y_q,w_q,g(u)\) of [the adaptive-debit note](../lead/adaptive-debit.md). In particular \(u=\log_X q\), \(w_q=M_q/M_0\), \(x_q\) is normalized by \(S M_q\) on the **two-/three-factor input**, \(y_q\) has the same denominator on the **entire rough least-q input**. Never deduce a lower bound on x from one on y alone. Write \(\theta(n)=(\log n)1_{\mathbb P}(n)\).

Take the [R4 hybrid](../../round04/literature/localized-parity-models.md) at the increased output cutoff of [R5 §4](row-psd-radius.md). Keep the true label if \(P^-(m)\le Z\). Otherwise mark independently with probability
\[
 \frac{W_Z(n)(1+\lambda(m))}{\log n},\qquad
 W_Z(n)=\prod_{p\le Z}\frac p{p-1}1_{p\nmid n},\quad
 \lambda(m)=(-1)^{\Omega(m)}.
\]
Use \(V(n)=(\log n)1_{\rm marked}\) on this latter set and \(\theta(n)\) elsewhere. These are probabilities because \(2W_Z=O(L/\ell^3)=o(L)\). Every fixed-power rough input eventually lies in the edited part and all marks satisfy \(P^-(n)>Z\). Every realization gives valid Boolean moments of any degree (take point evaluation); in particular the covariance constraints hold with zero covariance. The construction does not remove composites with all factors larger than Z. It is a different table on each dyadic scale, not a completely multiplicative representation of primes.

## 2. Explicit row law, including the leave-one-out statistic

Let stars denote statistics after replacing \(\Lambda\) by V. For \(X^a<q\le\sqrt X\), let
\[
 D(u)=1+[\log((1-2u)/u)]_+ \quad(u<1/3),\qquad
 D(u)=1\quad(1/3\le u\le1/2).
\]
Uniformly on these q there exist simultaneous realizations with
\[
 x_q^*=\frac{2}{D(u)}+o(1),\qquad
 y_q^*=\frac{2(1+c_3(u/(1-u)))}{D(u)}+o(1),                       \tag{1}
\]
where \(c_3(b)=0\) for \(b\ge1/3\). In particular \(0\le x_q^*\le2+o(1)\).

**Proof.** Only h prime in \(m=qh\) can contribute to \(x^*\): the other h have two factors and \(\lambda(qh)=-1\). With \(T=X/q\ge\sqrt X\), the primes \(T<h\le2T\) automatically exceed q. On these h the expectation is \(2W_Z(qh+2)\). For any fixed \(A\),
\[
 \sum_{T<h\le2T,\ h\ {\rm prime}} W_Z(qh+2)
 =S_Z(\pi(2T)-\pi(T))+O_A(T L^{-A}),
\quad S_Z=2\prod_{2<p\le Z}(1-(p-1)^{-2}).
\]
This is the [R3 last-prime calculation, (4)](../../round03/literature/liouville-short-divisor-barrier.md) before summing over fixed products: truncate the exclusion at consecutive orders \(2J,2J+1,\ J=\lceil c_A\ell\rceil\). Every odd product \(e\) tested is \(\le Z^{2J+1}=X^{o(1)}\) and enforces one reduced class \(h\equiv-2/q\bmod e\). Ordinary Bombieri--Vinogradov at both endpoints is uniform in this choice of classes. The difference of the two principal expansions is bounded by \((\sum_{2<p\le Z}1/(p-1))^{2J+1}/(2J+1)!\), which absorbs any fixed logarithms by choice of \(c_A\). The Euler factor at 2 is 2. The omitted tail of \(S_Z\) is \(O(1/Z)\).

For \(y^*\), the only other contribution is \(h=r s t\) with prime \(q\le r\le s\le t\). Larger odd \(\Omega(h)\) would imply \(m>X^{6a}>2X\). Fix \(r,s\) and repeat with \(qrs\) in place of q and t in the clipped prime interval \((T/(rs),2T/(rs)]\cap[s,\infty)\). For a nonempty interval \(T/(rs)\ge q/2\); the endpoints are comparable. The total errors are acceptable since \(\sum 1/(rs)=O(1)\) over such pairs. Thus \(V\) has expected row sum \(2S_Z\) times the corresponding prime and three-prime populations, up to \(O_A(T L^{-A})\). The latter population is
\[
 (c_3(u/(1-u))+o(1))\,T/((1-u)L)
\]
by [the R5 uniform capacity estimate](../repository/low-row-occupancy.md) (the same monotone mesh proof applies up to \(u=1/2\), taking zero past the support). Endpoints equal to q cost \(O(T/q+1)\). For both row sums the variables for distinct h are independent and bounded by \(2L\); Hoeffding at \(20 L^{3/2}\sqrt T\) and the union bound over q make this \(o(T/L)\) deviation simultaneous. With \(M_q=(g(u)+O(1/L))T/L\), \(g(u)=D(u)/(1-u)\), this proves (1). The same estimates can be intersected with the R4 tests for any fixed finite list of parameters.

For \(\sqrt X<q\le\sqrt{2X}\) only a prime h in \([q,2X/q]\) is possible. If the interval has length \(\ge T/L^5\), the proof above with clipped endpoints (and arbitrary log accuracy) gives \(x_q^*=2+o(1)\) by the PNT with log savings. Their total mass is \(O(1/L)\) by the prime count. For the shorter rows use \(M_q\le T/L^5+1,\ x_q^*\ll L\), giving \(o(1)\) even in the normalized second moment.

Adding the left-out term changes the normalized capped or raw statistic by \(O(\sqrt X L^2/M_0)\). Indeed the minimum is 1-Lipschitz, and each row has diagonal cost \(O(L^2)\). Consequently for every **fixed** \(K\ge2\), the same limit holds:
\[
 \frac{\mathcal P_K(V)}{S^2M_0},\
 \frac{\mathcal P(V)}{S^2M_0}
 \longrightarrow 4\int_{7/40}^{1/2}\frac{du}{u(1-u)D(u)}
 =4\log2+4\int_1^{26/7}\frac{dt}{(1+t)(1+\log t)}.              \tag{2}
\]
Here the capacity measure is \(g(u)du/u\) by Mertens, and \(t=1/u-2\) below \(1/3\). This is **not** an independence approximation to the clipped statistic: the entire vector of normalized rows is already controlled.

The limit is in \((4.8954332,4.8954335)\). witness-trapezoid.py verifies this with rational rounding: the integrand is a product \(AB\), \(A=(1+t)^{-1}\), \(B=(1+\log t)^{-1}\). On this interval, \(A,|A'|,A''\le 1/2,1/4,1/4\) respectively and \(B,|B'|,B''\le1,1,3\). Both derivatives of order one are nonpositive, so \(0\le(AB)''\le9/4\). The trapezoid upper rule has error at most length times squared mesh times \( (9/4)/12\). Logarithms are bounded by a positive atanh series and geometric tail. The arithmetic replay verifies only the constants.

## 3. Compatibility with current numerical information

1. By [R3 §3](../../round03/literature/liouville-short-divisor-barrier.md), [R4 §1](../../round04/literature/localized-parity-models.md) and [R2 rational brackets](../../round02/lead/two-shell-independent.json), in H units the prime input has zero hits, two/three input \(2c_2=3.10119\ldots\), four/five input \(2c_4=.10637\ldots\), and the entire rough input \(2(c_2+c_4)=3.20756\ldots\). Any pooled cap above 3.208 is satisfied. This checks the **pooled number**, not every proof step behind alternative caps. It also explains why a first-moment upper bound near 3.45 is not enough.
2. The compulsory low-band cost \(b(u)=2\log(.6/u-2)/(.6-u)\) on \((.175,.2)\) obeys \(0<b(u)<15/7<2/(1-u)\) by \(\log(10/7)<3/7\). Hence \(y^*\ge x^*\ge b(u)/g(u)+o(1)\) by the explicit table, **not** by inferring compulsory x from compulsory y. Both the BFI upper for x and the cap \(\max(10/3,2/(1-u))\) hold with room.
3. With \(\kappa_*=\min((1-u)/2,1-5u/2)\) for \(.175\le u<2/7\), the sharper ceiling \(2/(\kappa_* g(u))\) is at least \(4/D(u)\). Even \(y^*\) is below this ceiling: \(c_3(b)\le(1/b-3)^2/4\le36/49\) for \(7/33\le b\le1/3\), by inserting \(\log((1-b-t)/b)\le (1-2b-t)/b\) and \(1/t\le1/b\) in [the c3 integral](../repository/low-row-occupancy.md). For larger b the coefficient vanishes. This verifies the advertised stronger positive-side **numerical constraint**, without relying on its proof for actual primes.
4. The [detached-mark lower estimate](../sieve/r5-detached-mark.md) for \(q\) in \((.24,.26]\) without a least-factor constraint also holds at both \(a=.175\) and \(a=.156\). The h-prime contribution alone is \(2/(1-u)\ge 2/.76\) in units \(H/q\), while whenever \(2a<\kappa_*\le.38\) one has \(2\log((\kappa_*-a)/a)/\kappa_*<2/.76\). Indeed the function is increasing there (\(\kappa_*/(\kappa_*-a)>\log((\kappa_*-a)/a)\)), and \(\log(.224/.156)\le.068/.156<.5\). This applies to every nonnegative selector up to the stated uniform additive error.

## 4. Compatibility with the signed modulus lemma, not just its numerical consequences

Conditional on [the R5 prime-support transfer, §2](../repository/prime-support-transfer.md), the hybrid also satisfies its signed discrepancy statements. Here are the additional bookkeeping details for this specific class; they do not assert compatibility with arbitrary extensions at zero slack.

Work first with log-prime weights. Let \(b_d\) be a recombined admissible modulus coefficient, \(d=d_0\prod p_i\le X^{.6-50\delta+\delta/10}\), with \(d_0\le X^{\delta/10}\) supported below \(v=X^\eta\) and the large list sorted under the positive support, including an optional mark. To bound the edit against true labels on \(\sum_{d\mid m}b_d\), first restrict to \(P^-(d)> Z\). This affects only \(d_0\) for large X. The fluctuation \(V-\mathbb EV\) on the edited region has the same simultaneous interval Hoeffding estimate as in R3. The part with \(W_Z\lambda(m)\) is negligible by [R4 §3](../../round04/literature/localized-parity-models.md) with increased cutoff. It remains to compare \(W_Z-\theta\) on the switched region. Expand the input restriction by the same consecutive Bonferroni orders, bounding the unsigned gap against \(O(L)\). Its total cost is
\[
 \ll_\eta L\left(X(1+\log X)\frac{(\sum_{p\le Z}1/p)^{2J+1}}{(2J+1)!}
                + X^{.6} Z^{2J+1}\right)\ll_A X L^{-A}.
\]
Each extra odd modulus e is supported on primes \(\le Z\), squarefree, \(e\le Z^{2J+1}=X^{o(1)}\), with signed weight bounded by one; even e have no contribution since both outputs vanish on even m. The small slot \(d_0 e\) determines its two factors uniquely because \(P^-(d_0)>Z\). It is therefore still 1-bounded and supported on primes \(<v\). Its new size is \(\le X^{\delta/10+o(1)}\le X^{\delta/5}\), while all prefix cuts on large primes stay unchanged.

This enlargement is harmless in the **proof** of the signed transfer: the medium-axis first group has room \(X^{-\delta}\) before this slot, the one-long error still uses only \(X^{.6+10\delta+o(1)}\) as a safe upper bound, and the two-long branch still has \(d e<X^{.6}\) with room below \((X/M)^{2/3-.003}\) for \(M\ll X^{8\delta}\). Thus the same argument supplies the true signed main term. The model main term is the same to arbitrary log accuracy: the CRT product normalized by \(W_Z\) gives \(X/\varphi(de)\) up to the missing odd factors of d greater than Z, with a total \(O(XL^{O(1)}/Z)\) Euler cost and \(X^{.6+o(1)}\) rounding cost as in [R4 §4](../../round04/literature/localized-parity-models.md). These estimates apply on all clipped intervals needed for partial summation, so they also hold for count weights with the usual integrated main term. No absolute sum over unfactored true-prime errors at level .6 was used.

**Scope.** The table does not inherit the exact divisor expansion of \(\Lambda(n)\) at large divisors of n, its complete absence on semiprimes n, or test families conditioning simultaneously on all large input and output factors. Nothing in this note rules out obtaining new genuine arithmetic information from those conditions. It does rule out saving the current gap solely by discarding unusually high normalized rows or by adding the listed low-band constraints and subpower PSD exclusions.
