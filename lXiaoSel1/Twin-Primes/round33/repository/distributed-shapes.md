# R33 · Delete distributed shapes of the actual signed modulus

**Integer transfer on the same V, X, h and presieve.** In [merge §1](../lead/merge.md) and [giant-filter §1](../../round32/repository/giant-filter.md) the moduli satisfying the coverage test below can be removed. The removal costs zero in their iterated limits. The signed estimates on the *remaining* moduli are still open. We use the distribution propositions already required by [R5 §2](../../round05/repository/prime-support-transfer.md), not an Elliott–Halberstam hypothesis.

In the part \(X^{.50}<d<X^{.60}\) of either test, with its existing squarefreeness, small and large prime restrictions and forty-label cap, coverage removes more than **15.2% of the \(1/\varphi(d)\) mass**, and more than **3.4% even with the absolute merge coefficient attached**. These are lower bounds on the reference mass removed in this particular band, **not** fractions of a signed discrepancy or of the proof of a conjecture. No improvement to either test's numerical threshold is taken on that account.

## 1. Which d are deleted?

Write \(D=(v_1,\ldots,v_k)\) for the exponents \(\log_X p\) of the primes in d and \(t=\sum_i v_i\). Set
\[
 \theta(y)=\min((1+y)/2,1-3y/2),\quad
 \beta=\sigma(4\lceil\sigma^{-1/2}\rceil+6),\quad \eta=\sigma^{1/4}.
\]
The proof works with any positive \(\eta=\eta(\sigma)\to0\) fixed before X tends to infinity. A partition of the **indices** of D into three possibly empty slots has masses \(x,y,z\), \(x+y+z=t\). For each such partition take the closed interval
\[
 \left[\,x+\eta\,1_{x>0},\quad x+\theta(y)-t-\beta-\eta\,\right],           \tag{1}
\]
ignoring empty intervals. Delete d if their union contains \([0,1/3]\). This is finite at every fixed \(\sigma\); it is a Boolean combination of linear inequalities at each fixed k. The assignment may vary with the point of the interval being covered.

Here is a cheap sufficient test. Reserve any subset of indices of mass y in slot two. List the others as \(r_1\ge\cdots\ge r_m\); take
\[
 g=\max\bigl(0,\max_i\{r_i-\textstyle\sum_{j>i}r_j\}\bigr).
\]
It suffices that
\[
   g+2\eta+\beta\le\theta(y)-t,\qquad
   1/3+\eta+\beta\le\theta(y)-y.                                 \tag{2}
\]
Indeed g is the maximum gap between consecutive subset sums of the r's, including 0 and their total. Adding the largest r to the smaller list takes the union of its subset sums with their translate; a gap larger than the old maximum can arise only between their disjoint hulls. Conversely each positive difference defining g is itself a gap, as using any earlier term already gives at least \(r_i\). Varying x through these sums in (1) now covers continuously through the last endpoint. In particular y can be a *single* prime exponent in \((.2,4/15)\), though the coverage test is more general. As another example, take y=.25 with remaining exponents
\[
 .075,\ .063,\ .055,\ .045,\ .034,\ .028,\ .021,\ .016,\ .011,\ .006,\ .003.
\]
Here \(t=.607,\ g=.003,\ \theta(y)-t=.018\); the slot inequalities even tolerate \(\beta=.0076,\ \eta=.001\). This illustrates a shape and adjacent open cells, not the existence of any particular shifted-prime pair.

## 2. Why the arithmetic cost vanishes

Fix \(\sigma\) sufficiently small. Denote by \(R_h(d)\) the parenthesized discrepancy in merge, by \(A(D)\) its full signed coefficient or that of giant-filter, and by \(\mathcal C\) the covered subfamily of the corresponding test. We claim
\[
 \limsup_{X\to\infty}\left|H^{-1}\sum_{d\in\mathcal C} A(D) R_h(d)\right|
          \ll_B \sigma^B\qquad(B>0).                               \tag{3}
\]
The constants can depend on fixed smoothing parameters. This is **not** an absolute sum of progression errors.

Use the actual odd presieve of [R30 transfer §2](../../round30/repository/eh-transfer.md): blocks \(w^{2^{-j-1}}<p\le w^{2^{-j}}\), \(w=X^\sigma\), even Bonferroni degrees \(2\lceil\sigma^{-1/2}\rceil+2j\), and one extra degree in exactly one block at a time for the lower correction. The two expansions have coefficients of modulus at most one (the uniquely offending block is recoverable), supported on auxiliaries \(a_0\le X^\beta\). Their small primes separate them uniquely from d. The main terms bracket the odd product with relative errors \(O_B(\sigma^B)\) for every B by the factorial-tail proof there. We do **not** use its conditional hypothesis (D); we give the needed distribution in this restricted geometry next.

At fixed k first take product boxes in the labelled \(v_i\), with common side length \(<\eta/(1000(k+1))\), touching a covered list. Sum the ordered tuples divided by \(k!\) when projecting onto symmetric weights. Include repeats for now. Choose \(\delta=\min(10^{-6},\eta/100)\). For any medium axis \(u=\log_X N\) in \([2\delta,1/3+\delta]\), use a partition of the touching list covering \(\min(u,1/3)\). Apply it on the whole box, putting \(a_0\) in slot **three**. In exponent language the three conditions of [Pascadi v2, Prop. 4.4, (4.15)](https://arxiv.org/html/2505.00653v2#S4) are, with a little slack,
\[
 x<u,\qquad 2u+y+2(z+\beta)<1,\qquad 2u+5y+2(z+\beta)<2 .
\]
The last two follow from \(u\le x+\theta(y)-t-\beta-\eta+\delta\). The first has margin \(\eta\) when x is nonzero; when x is zero the first product remains 1 and \(u\ge2\delta\). The box variation and dyadic rounding still leave margin at least \(\delta\) for large X. Split each product dyadically. Each slot coefficient is bounded in terms of k only: the small part is determined and the prime labels can be assigned in at most \(k!\) ways. Product boxes require no cross-slot order. The residues are the fixed \(h=\pm2\), coprime to these odd moduli.

This replaces **only the support placement** in R5 §2.1. In particular the residue symbol in its proof is now h, the presieve cut between modulus labels is w, and the sieve cutoff \(z_0\) on the Heath-Brown variables is separate. To clarify that the unmarked-axis argument survives the increase beyond .6:

* For \(\Lambda(n)\), \(n=m+h\), retain \(P^-(n)\ge z_0=X^{1/(\log\log X)^3}\), use the threefold Heath-Brown identity on the dyadic range and retain the coprimality in the principal comparison until returning to primes. Proper powers and the shift of endpoints cost \(X^{1/2+o(1)}\) or less with the original bounded modulus coefficients. The SW estimate for a clipped rough \(\mu,1,\log\) axis and complementary divisor truncations are [R5 §§2.2–2.3](../../round05/repository/prime-support-transfer.md), unchanged for each fixed \(\sigma\). Prop. 4.4 applies whenever there is a medium axis, with its own \(\epsilon=\delta/100\). Full-product cutoffs are restored with the original recombined weights as there.
* By (1), \(t+\beta\le5/8-\eta\) on the witness, and the whole box still has \(d a_0<X^{5/8}\). With no medium axis there are one or two free long axes. In R5 §2.4 the one-axis total rounding error is now \(O(X^{5/8+10\delta+o(1)})\). With two free long axes the short product is \(\ll X^{8\delta}\) and \(5/8<(1-8\delta)(2/3-.003)\); [Maynard II v1, Prop. 5.2](https://arxiv.org/pdf/2006.07088v1#page=7) still gives the required logarithmic savings, absolute over the recombined moduli.

This proves the box distribution estimate to arbitrary logarithmic accuracy. Partial summation handles the fixed smooth V and removes \(\log n\); the principal prime integral is \(I_h\) by the ordinary PNT with arbitrary logarithmic savings. The \(\varphi(d a_0)^{-1}\) factors separate. Repeated large primes cost \(o(H)\) in the actual and reference box sums: one can omit them directly after the presieve comparison by summing \(p^2\mid m\), \(p>w\), with bounded label multiplicities at fixed cutoff, and similarly in the harmonic sums.

To pass from boxes to the coefficient, approximate its positive and negative parts separately from outside and inside by simple box functions using only boxes touching the support. At fixed \(\sigma\) there are finitely many lengths, and all cuts and price jumps are contained in finitely many hyperplanes per length. The ordinary harmonic box masses converge by prime summation to \(d\mathcal N_\sigma=\prod_i dv_i/v_i\) divided by \(k!\); hence boundary costs vanish with mesh at fixed \(\sigma\). Nonnegativity of the actual measure and the same upper comparison on touching boxes justify this step for the true counts. Finally the limiting summed absolute reference cost is \(O(\sigma^{-2})\): the prices are uniformly bounded by the mark estimates in merge and giant-filter, the total free harmonic mass is at most \(\exp(\int_\sigma^1dv/v)=1/\sigma\), and the presieved \(I_h/H\) contributes \(O(1/\sigma)\). The factorial savings absorb this loss. This proves (3) in the stated order of limits, including when \(\eta\) varies with \(\sigma\). A version with a different small-factor cutoff uses its own \(\beta\) and Bonferroni error, not the error (3) by default.

## 3. Harmonic size from a renewal equation

Use free lists as above, stratified by their sum s. Write \(c_*=e^{-\gamma}\). The unrestricted positive-total density is \(n_\sigma(s)=\omega(s/\sigma)/\sigma\) with \(\omega\) Buchstab, so \(\sigma n_\sigma(s)\to c_*\) for fixed s positive, with bound 1. The empty list has unit atom. These facts also follow from [R30 transfer §3](../../round30/repository/eh-transfer.md). We compute the volume covered by just (2), taking as y the largest label.

For \(\Delta>0\), let \(a_\sigma(s,\Delta)\) denote the positive-total density of the lists with \(g\le\Delta\). Read a bad list **from the smallest part upward**, stopping just before the first part larger than the mass already read plus \(\Delta\). The already-read prefix is good; if its sum is u, the whole remaining nonempty list has all entries \(>u+\Delta\). Conversely these two properties give that decomposition uniquely. Splitting labels costs no extra binomial since the factorials separate. Thus at \(s>\Delta>\sigma\),
\[
 n_\sigma(s)-a_\sigma(s,\Delta)
   = n_\Delta(s)+\int_0^{(s-\Delta)/2} a_\sigma(u,\Delta)
           \frac{\omega((s-u)/(u+\Delta))}{u+\Delta}\,du.          \tag{4}
\]
The first term accounts for an empty good prefix. For \(s\le\Delta\) every list is good. By induction on successive doubling intervals and bounded convergence, \(\sigma a_\sigma(s,\Delta)/c_*\) tends to \(f(s/\Delta)\) with
\[
 f(v)=1\quad(0<v\le1),\qquad
 f(v)=1-\int_0^{(v-1)/2} f(u)\frac{\omega((v-u)/(1+u))}{1+u}\,du
 \quad(v>1).                                                     \tag{5}
\]
Here \(n_\Delta(s)\) is bounded independently of \(\sigma\). The function f is continuous by (5), the boundedness of f and the piecewise continuity of \(\omega\). It is nonincreasing: evaluate the limit at the common total \(s=1\) with \(\Delta=1/v\), and use nesting. Set \(f(0)=1\). Strict inequalities and fixed positive margins subsequently tending to zero give the same limiting measure by continuity.

In the band \(.50<t<.60\), choose a single \(y\in(.10,4/15)\) with \(\Delta=\theta(y)-t>0\). All leftover parts have sum \(s=t-y\). The larger endpoint inequality of (2) has strict limiting slack for this y. If the leftover list is good for \(\Delta\), its largest member r satisfies
\(r\le(s+\Delta)/2=(\theta(y)-y)/2\). For \(y\ge.2\) this is at most y. For \(y<.2\) it equals \(\Gamma=(1-y)/4\). Removing the largest r leaves a good list. Hence the cost of insisting that y really be largest, even when \(y<.2\), is at most
\[
 \int_y^\Gamma f((s-r)/\Delta)\,\frac{dr}{r}
       \le f((s-\Gamma)/\Delta)\log(\Gamma/y).
\]
This uses \(s>\Gamma\), so no empty residual intervenes; there is no multiplicity loss once y is largest. Consequently a lower bound on the removed free mass, after multiplication by \(\sigma/c_*\), is the integral over those t and y, against \(dt\,dy/y\), of
\[
 \left[f((t-y)/\Delta)
       -1_{y<.2} f((t-y-\Gamma)/\Delta)\log(\Gamma/y)\right]_+ .       \tag{6}
\]
One may take \(\Gamma=(1-y)/4\) everywhere in this formula. To see directly that the shrinking nonzero \(\beta,\eta\) in (2) do not compromise it, first use \(g\le\Delta-\xi\) on \(\Delta>\xi,\ \theta(y)-y>1/3+\xi\) for fixed \(\xi>0\), still bounding the cost by the original \(\Delta\) and \(\Gamma\). Then let \(\xi\downarrow0\). All residual densities used here are bounded after scaling, and the integrations are away from y=0.

The forty-label cap removes normalized mass at most \(2\cdot7^{41}/41!\) in the limit: choose any 41 parts above .001, with total free harmonic weight at most \((\log1000)^{41}/41!\), and give the remaining list the empty atom plus its gross density bound \(1/\sigma\) on \((0,1]\). Here \(c_*>1/2\), e.g. from the Buchstab bounds below. In the denominator, omitting the forty-label cap only increases the mass. There can be at most one part \(>.5\) and the nonempty remainder has the same unrestricted density. The single giant alone costs a bounded atom-integral before scaling and hence vanishes. Thus this normalized denominator is at most
\[
    \int_{.5}^{.6}\big(1-\log(2t)\big)\,dt=.2-.6\log(1.2).
\]
All harmonic measures describe the iterated limits of \(1/\varphi(d)\) by fixed-cutoff prime summation; using \(1/d\) instead gives the same values.

## 4. Directed certificate

[practical.py](practical.py) uses integers and rational numbers only for tests. For \(1\le v\le2\) use \(\omega(v)=1/v\); after 2 it is between .5 and .568, and after 2.5 it is at least .555. Indeed on \([2,3]\) the value is \((1+\log(v-1))/v\). The upper bound follows by maximizing \(1+\log z-.568(1+z)\); the lower bound on either subinterval follows from concavity of its numerator and endpoint checks. On \([3,3.5]\) use \(v\omega(v)\ge1+\log2+(v-3)/2\); thereafter propagate by \((v\omega(v))'=\omega(v-1)\). The few exponential and log comparisons are certified by positive Taylor or atanh terms.

For (5), set \(v=i/n,\ n=64\), take cells \(j/n\le u\le(j+1)/n\) up to \((v-1)/2\). Where the Buchstab argument is in \([1,2]\), the kernel with cell width lies between \(1/(i-j)\) and \(1/(i-j-1)\). Else use the preceding constant bounds divided by \(n+j+1\) and \(n+j\), taking the outer bounds across a crossing. Include a partial terminal cell only on the upper integral. Monotonicity of f supplies the two endpoints of each cell. This gives rational lower and upper arrays through \(v=32\). Treat later arguments by zero lower and the last upper.

The integral (6) uses square cells of side \(1/6000\), bounding \(\Delta\) by the smaller of the two linear upper bounds at each extremal endpoint. Use the larger t, smaller y and smaller \(\Delta\) for the first argument of f, and the smaller t, larger y, larger \(\Gamma\) and larger \(\Delta\) for the second. For \(z=\Gamma/y>1\) use \(\log z\le (z-1/z)/2\). The certificate gives (6) above .013799 even after the cap loss, and the fraction above .1522. In this band the deleted shape therefore has positive *main-term mass* rather than only isolated examples.

For the merge coefficient multiply \(1/\varphi(d)\) by \(\Psi(D)K_e(1-t)\) (the modulus of the signed coefficient). Throughout the denominator the multiplier divided by \(\kappa\) is at most
\[
 (1+6.01t+6t^2+18.03t^3)(1-t)^2
 \le .25+6.01/8+6/16+18.03(.6)^3(.4)^2<2.
\]
The last inequality uses separate maxima. On the subfamily counted by (6), every label is below \(4/15\), so the ordered pair products sum to at least \(t^2-(4/15)t\). Keep only degrees zero to two of the nonnegative price. The multiplier divided by \(\kappa\) is at least
\[
    (1+1.2t+3t^2)(1-t)^2(1-\lambda/.4)
       \ \ge\ 2.8(.4)(.4-\lambda),
\]
by differentiation. The certified weighted fraction thus exceeds .034. These reference-volume comparisons are independent of the cancellation claim (3); the latter removes precisely a signed *sum*, not the discrepancy for each modulus separately.
