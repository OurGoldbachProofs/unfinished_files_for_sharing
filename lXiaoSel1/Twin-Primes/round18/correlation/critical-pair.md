# R18 · A marked two-or-three-factor output at the critical two-tag cost

**Paper result for review.** We keep the actual shift \(n=h+2\) and require *both* integers to be composite. The sign of h can be prescribed, with all its factors above \(X^{.265}\). The proof uses [Pascadi v2, Prop. 4.4](https://arxiv.org/html/2505.00653v2#S4) at strict power margins, ordinary product Bombieri–Vinogradov (BV), the linear sieve, and a reverse estimate on a thin four-prime box. It does **not** specify the parity of n, nor does it control the ratio on the original prime-output test.

## 1. Statement

Let \(L=\log X,\ S=2\prod_{\ell>2}(1-(\ell-1)^{-2})\) over primes, \(H=SX/L^2\). For a prime r call \(\log_X r\) its exponent. Let
\[
 U=(.373,.375],\quad P=(.125,.127],\quad
 b=.125,\quad c=.366,\quad \delta=.375-c=.009 .
\]
In \(X<h\le2X\) use the following two disjoint sets of genuine prime products. Endpoints refer to exponent intervals.

* \(\mathcal H_2\): two prime factors, one in U.
* \(\mathcal H_3\): three prime factors, one in U and one in \((.266,.310]\).

The complementary prime in the second case has exponent in \([.315,.361+o(1)]\), so the labels are unique. In both cases \(P^-(h)>X^{.265}\). Let \(\mathcal N\) consist of n with \(\Omega(n)=2\) or 3, \(P^-(n)>X^b\), and **at least one** prime factor in P. In this definition \(\Omega\) counts multiplicity; membership does not count the possible labels. In fact n has least prime in P.

Then, for all sufficiently large X, writing \(T_i=\#\{h\in\mathcal H_i:h+2\in\mathcal N\}\),
\[
 T_2>1.18\cdot10^{-5}H,\qquad T_3>1.16\cdot10^{-6}H,\qquad
 T_2+T_3<.00099H.                                                  \tag{1}
\]
Thus on these two-composite rows the actual average of \(\lambda(h)\) is in \((-.977,.9977)\). This is **not** a claim about twins or about a signed marginal over all rough pairs. It does not force \(\lambda(h)=\lambda(h+2)\) even once. The estimates also hold for the reflected shift, separately, by changing the residue. A fixed smooth nonnegative weight of unit integral supported in \((1,2)\) may be inserted throughout.

The unconditioned masses \(\#\mathcal H_i\sim M_i X/L\), by integrating the final prime using the PNT and then the others by reciprocal-prime sums, are
\[
 M_2=\int_U\frac{du}{u(1-u)}>.008,\qquad
 M_3=\int_U\int_{.266}^{.310}\frac{dv\,du}{uv(1-u-v)}>.002376 .
\]
The inequalities use the arithmetic–geometric mean. Put \(J_P=\log(.127/.125)\), \(J_U=\log(.375/.373)\). All arithmetic limits below keep U and P fixed.

## 2. A pointwise inequality and the critical coincidence

We may ignore nonsquarefree integers in these rough products at the end: on either side the number with a repeated factor \(>X^b\) is \(O(X^{1-b})=o(H)\), and the possible labels below are bounded in number. For squarefree n let p run over primes in P dividing n, requiring that \(r=n/p\) have no factor \(\le X^b\). Let \(k(r)\) count primes dividing r in the exponent interval \((b,c]\). Form the signed score
\[
         W(n)=\sum_p (1-k(r)/2),
\]
including only the indicated p. Put \(E(n)\) equal to the number of such labels for which r is a product of three primes, **two** of them of exponent \(>c\). Then
\[
                     1_{\mathcal N}(n)\ \ge\ W(n)-E(n)/2 .          \tag{2}
\]
Indeed for \(\Omega(r)\ge3\) a positive score requires at most one small label, hence at least two factors above c. Three above c are impossible, as are four total with two above c since \(2c+2b>.875\). The remaining factor must therefore be counted by k and the score equals \(1/2\). For a true two- or three-factor output there are at most two p labels; if there are two then each is counted in the other's k, hence their entire positive score is at most one. This avoids losing a factor of two by label multiplicity.

The parameter choice is dictated by a critical equality. At nominal total level \(5/8\), mark \(p=X^{1/8}\), leaving level \(1/2\). The dimension-one lower coefficient for roughness \(1/8\) is \(4\log3\), and the half cost of all second labels through \(3/8\) is exactly
\[
          \int_{1/8}^{3/8}\frac{dv}{v(1/2-v)}=4\log3.
\]
No surplus at this point follows by dropping the endpoint alone. Pulling the second label down by \(\delta\) saves a term linear in \(\delta\), while (2) leaves only a strip of area \(O(\delta^2)\) **that must be estimated on the other orientation**. We use fixed powers with strict margins rather than the nominal endpoint.

## 3. Direct lower estimate of the signed score

Set \(d=.6237,\ D=d-.127=.4967\). We claim for each i that
\[
 \liminf_X H^{-1}\!\sum_{h\in\mathcal H_i}W(h+2)
 \ \ge\ M_i J_P\left(
      \frac2D\log(D/b-1)-\int_b^c\frac{dv}{v(D-v)}
                   \right).                                        \tag{3}
\]
For the p term use a lower sieve for r to \(X^b\) of limiting level D, since \(2<D/b<4\). For the p,q term mark a second distinct prime q of exponent v and use the upper sieve of limiting level \(D-v\) on \(n/(pq)\), still to \(X^b\). The ratio is in \((1,3)\), so the coefficient before halving is \(2/(D-v)\). The p and q lie above the cutoff. For these sieve estimates one may count n divisible by \(pq\) without any residual squarefree condition and correct the repeated factors on the actual bounded scores as in §2. Do not count \(q=p\). The diagonal in the harmonic masses is negligible.

Here are details of the distribution step, in exponent notation. Use the prime of h in U as SW axis of exponent u in a product box; the complementary coefficient is 1-bounded by the disjoint intervals. The three modulus exponents \(x,y,z\) of Prop. 4.4 must satisfy with room
\[
      x<u,\qquad 2u+y+2z<1,\qquad 2u+5y+2z<2 .
\]
Use \(z=0\), guiding capacities \(u,d-u\) in the first two slots. Indeed \(u+d\le .9987\) and \(5d-3u\le1.9995\). Put p in the **second** slot and, when present, q in the **first**. The positive residual capacities are \(u-v,d-u-.127\) for two labels and \(u,d-u-.127\) for one. Their sums are \(D-v,D\), respectively.

More precisely fix a small slack \(\tau>0\), use cells of fixed exponent width below \(\tau/10\) in u and v, reduce the first guiding capacity below the lower endpoint of u by \(\tau\), and use \(d-\sup u-\tau\) for the second. In the first reserve room for the small sieve label of exponent at most \(\tau/10\). Use large Rosser levels reduced by \(4\tau\) from D or \(D-\sup v\). The lower Rosser support has the prefix-square property: the first square fits since \(2b<D-4\tau\), and each later index uses its own even cubic or the preceding even test. For the upper support the odd cube and its immediate successor suffice. Thus decreasing-order greedy placement of the residual large primes into the two remaining capacities always works: if both slots rejected a prime, the remaining capacity product would be smaller than its square. Neither marker is included in these prefix tests.

Use the small/large construction of [R5 §§2–3](../../round05/sieve/r5-detached-mark.md) and [R2 §§3–4](../../round02/repository/pascadi-upper.md): for small primes below \(X^\xi\), \(\xi\ll\tau\), take a positive upper and signed lower at the reserved depth, using \(U_0 L_1+L_0-U_0\) for the total lower, and \(U_0U_1\) for the upper. Use the exact limiting sieving functions of [R13 §5](../../round13/sieve/rosser-sign.md), or their usual lower and upper inequalities here. Take X first, then \(\xi\downarrow0\), then remove the slack and refine the fixed cells. The factor 2 is omitted since h is odd. All sieve divisors and p,q are prime-to-h because their primes are below \(X^{.265}\), **except possibly q**. After exact recombination, dropping q-coprimality in the main term costs \(o(H)\): at most three such q per h, of reciprocal weight \(O(X^{-.265})\), times at worst fixed powers of L from the other modulus sums. Each marked prime has density \(1/(p-1)\) or \(1/(q-1)\), yielding \(J_P\) and \(dv/v\); the roughness product is asymptotic to \(Se^{-\gamma}/(bL)\).

For clarity, freeze each slot assignment on an occupied dyadic tuple of the sieve primes before separating all cross-slot comparisons by the exact finite Fourier procedure of R2 §4. The tags are recognizable in each slot as the sole possible prime above \(X^b\). Separate \(p\ne q\) by the disjoint tests \(p<q\) and \(p>q\), including when their exponent cells overlap. Pre-separation common primes between slots are permitted in Prop. 4.4. After removing the reserved small label the remaining prime indices in a slot are recoverable by order. For fixed \(\xi,\tau\) this gives bounded coefficients and only a fixed log-power cost, absorbed by the distribution estimate. The SW prime axis is an interval indicator on its dyadic scale as in R2 §2. One may partition actual h products into cells of ratio \(1+L^{-10}\) and use inward or outward whole boxes as needed: endpoint strips have unsieved \(o(H)\) count by elementary interval counting, with bounded p,q multiplicity on the original products. The shift is always residue \(-2\) on the h product. This proves (3).

## 4. The reverse corner estimate, retaining both narrow widths

On a missing-label event \(n=p r\), write the three primes of r as one small prime and two big primes of ordered exponents \(x\le y\), both \(>c\). The small exponent equals
\(1-\log_X p-x-y+O(1/L)>b\), so \(x+y\le .75+O(1/L)\). The area of the ordered \((x,y)\) triangle in the limit is \(\delta^2\): in nonnegative coordinates \(x-c,y-c\) the full simplex has side \(2\delta\) and the order divides the area by two. In \(X/L\) units the total **marked** four-prime mass is at most
\[
          M_E=\frac{.002\delta^2}{b^2 c^2}.                        \tag{4}
\]
Indeed p ranges over a width .002 and the four densities have denominator at least \(b^2c^2\). Integrate the small prime last by PNT on compact interior cells, or use the prime harmonic measure and boundary clipping as for the input products. Count p as an assigned coordinate, not as a uniquely smallest prime. Ordered big primes account for each label once, and collisions cost \(o(H)\).

Now estimate on this **n-product**, requiring a prime s in U dividing \(h=n-2\), and sieve \(h/s\) through \(X^{.05}\) at level \(X^{.124}\). This is an upper test for either \(\mathcal H_i\); h has no factor \(\le X^{.05}\). Use ordinary product BV up to exponent \(.375+.124=.499\), as in [R17 §2](../../round17/lead/polylog-dilations.md), residue \(+2\) for n. On directional outer product boxes all four factors exceed \(X^b\); one may use p as the prime axis. The complementary coefficients count boundedly many assignments; divide by an absolute multiplicity bound before applying BV. Both factor blocks have polynomial length, and the long prime axis satisfies SW, exactly the hypotheses in that proof with .125 in place of .265. The combined modulus has a unique s above the sieve cutoff, so upper-sieve coefficients need no additional factorization. For the ordinary product BV upper sieve one may use the unmodified linear upper weights, supported below the given level with bounded coefficients. Coprime restrictions in the main term can be dropped for s because we can first factor the small-prime main term, none of whose primes divide the input. Alternatively their correction is \(O(X^{-.373}L^{O(1)})\) per marked product. Shifted endpoints differ by at most two integers. Thus the usual upper at ratio \(.124/.05=2.48\) gives
\[
 \limsup_X H^{-1}\!\sum_{h\in\mathcal H_i}E(h+2)
    \le M_E J_U\frac{2}{.124}.                                   \tag{5}
\]
In particular both the p-width in (4) and the u-width through \(J_U\) survive reversal. Bounding E over all h without the marked u would not give this proof.

## 5. Evaluation and interpretation

The integral in (3) equals \(D^{-1}\log(c(D-b)/(b(D-c)))\). Directed checks in [critical_constants.py](critical_constants.py) give
\[
 J_P>.01587,\quad J_U<.00538,\quad
 \frac2D\log(D/b-1)-\frac1D\log\frac{c(D-b)}{b(D-c)}>.120,\qquad
 M_E J_U/.124<.00000336 .
\]
Combining (2), (3), and (5) proves both lower bounds in (1). For the combined upper keep only the p marker and the roughness test, use product BV on h up to \(.127+.37=.497\) and the upper sieve at \(.37/.125=2.96\). This gives
\[
 \limsup_X (T_2+T_3)/H\le\frac{2J_P}{.37}
     \left(\frac{.002}{.373\cdot.625}
      +\frac{.002\cdot.044}{.373\cdot.266\cdot.315}\right)<.00099.
\]
The sign interval follows since the signed numerator is \(T_2-T_3\). Inserting a smooth nonnegative V of unit integral is justified by freezing its value on fine product cells as in §3; all leading masses use \(\int V=1\).

Finally [R18's congruent extensions](../lead/congruent-extensions.md) apply to **these h** despite neither endpoint being prime: \(h+2\) is rough above \(X^b\), so its unit test at \(d\le L^B\) holds in the class 1. All but \(o(H)\) rows of each type therefore have both parity extensions to genuine tilted primes, even preserving the chosen congruence. The result (1) itself uses no such extension theorem. An unmarked signed test with \(n\) prime remains genuinely different; the present lower counts must not be added to it.
