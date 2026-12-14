# R96e · What the short-arc Gram estimate can and cannot see

**Status.** Negative certificate for a specified list of tests, not a model of all the inputs used in the project. No obstruction for actual primes is inferred. We take ordinary Bombieri–Vinogradov (BV) as in the earlier papers. No new distribution beyond level \(1/2\) is used. This concerns the same fixed shifts as [R96c](occupancy.md), and the uniformity in [R96r-C](../repository/gram.md).

## 1. An interpolation lemma on genuine semiprime inputs

Write \(X=2^j,\ L=\log X,\ H=\mathfrak S_2 X/L^2\) with the twin singular series, and
\[
 Y=\exp(L/(\log L)^2),\quad Z=Y^{1/4},\quad
 {\cal J}_X=\{p\text{ prime}:.206<v_p=\log_Xp\le .25\},\quad
 \sigma_p=((p-1)(1-v_p))^{-1}.
\]
For each large dyad, each \(p\in{\cal J}_X\) and each \(h=\pm2\), prescribe **arbitrary** numbers \(0\le m_{p,h}\le4\). These are an array, not predictions for prime rows. There exists **one Boolean set** \({\cal A}\subset\mathbb N\), simultaneously on all the dyads and for both signs, with the following properties. Write \(A(k)=1_{\cal A}(k)\) and \(P(k)=1_{\mathbb P}(k)\).

* In \(X<k\le2X\), all selected k have \(Y<P^-(k)\le Y^2\), so are genuine composites. Both \(k-2,k+2\) lie outside \(\mathbb P\cup{\cal A}\). The finitely many unused initial dyads are empty.
* In every sufficiently large dyad the number selected in each of the two unit classes modulo 3 is **exactly** the number of primes there. In addition, for every fixed \(A_0>0\),
\[
 \sum_{d\le Z}\max_{a\bmod d}\ \sup_{I}
 \left|\sum_{k\in I,\ k\equiv a(d)} (A(k)-P(k))\right|
 +\sup_{\alpha\in\mathbb R,\,I}
 \left|\sum_{k\in I} (A(k)-P(k))e(\alpha k)\right|
 \ll_{A_0} X L^{-A_0}.                                                \tag{1}
\]
Here and below I is any subinterval of the dyad, \(e(t)=\exp(2\pi i t)\).
* For both signs and all such p,
\[
 \sum_{X<pq\le2X,\ q\ {\rm prime}} A(pq+h)=\lfloor H\sigma_p m_{p,h}\rfloor . \tag{2}
\]
Thus the error per normalized row is at most \(1/(H\sigma_p)\ll X^{-3/4}L^2\), not merely a weak limit. More precisely put \(\tau_{p,h}=H\sigma_p m_{p,h}/X\) and
\[
 W_d=\prod_{\ell\mid d,\ \ell>2}(\ell-2)/(\ell-1).
\]
Uniformly for every p and sign,
\[
 \sum_{d\le Z}\max_{a\bmod d}\sup_I
 \left|\sum_{\substack{k\in I,\ k\equiv a(d)\\k=pq+h,\ q\ {\rm prime}}} A(k)
 -\frac{1_{(a(a-h),d)=1}\tau_{p,h}|I|}{\phi(d)W_d}\right|
 \ll_{A_0} \frac Xp L^{-A_0}.                                         \tag{3}
\]

The k and \(pq\) cutoffs in the row claims are consistent because we exclude all outputs within distance 3 of every dyadic boundary. The homogeneous prescriptions (2) are only on these dyads, not arbitrary overlapping windows. In (3) and (1) the subintervals are arbitrary, including ones shorter than the error. Row data in (2) range over genuine pairs of primes p and q with \(p<q\); only the *output* primality in the original question has been replaced. No assumption of primality for a new target is being inferred from congruence, Fourier or Gram tests.

## 2. A common Boolean output law

For \((k,6)=1\) set \(h=h(k)=2\chi_3(k)\), where \(\chi_3\) is the nonprincipal real character modulo 3, and \(n=k-h\). This is the unique neighbor at distance 2 coprime to 3. Use
\[
 K(k)=1_{Y<P^-(k)\le Y^2},\qquad
 J(n)=1_{P^-(n)>Z},\qquad
 D(n)=1_{\exists\,\ell\ {\rm prime},\ \sqrt Y<\ell\le Y,\ \ell\mid n}.
\]
Two pools, both requiring K, are disjoint:

1. A prescribed row, \(n=pq\) with \(p\in{\cal J}_X,\ q\) prime. The label p is unique, \(q>p>Y^2\) for large X. Either fixed sign h in \(k=pq+h\) forces \(h=h(k)\) when \(K(k)=1\), since neither k nor \(pq\) is divisible by 3.
2. A filler, requiring \(D(n)=1\). This n has a prime divisor \(\le Y\), and is larger than it.

The unused neighbor is a large multiple of 3. The used neighbor n is composite in both pools and fails K, at the upper end in pool 1 and at the lower end in pool 2. Since n is in the same dyad, **any** subcollection of the two pools has the required two-sided exclusions.

Put
\[
 V(t)=\prod_{\ell\le t}(1-1/\ell),\quad
 W(t)=\prod_{2<\ell\le t}(1-1/(\ell-1)),\quad
 C=(V(Y)-V(Y^2))(1-W(Y)/W(\sqrt Y)),\quad
 R=W(Y)-W(Y^2).
\]
Products here are over primes. Put \(T_h=\sum_{p\in{\cal J}_X}\tau_{p,h}=O(L^{-2})\). On the prescribed pool take initial probabilities
\[
 u_p(k)=\tau_{p,h}p\log((k-h)/p)/R;
\]
on the filler pool take
\[
 u_0(k)=\big(1/\log k-J(n)T_h/W(Z)\big)/C.                             \tag{4}
\]
By Mertens, \(C,R,W(Z)\asymp1/\log Y\), and \(T_h/W(Z)=o(1/L)\); the weights are in \([0,o(1)]\) and the filler weight is positive. The second term of (4), not a constant thinning, corrects the progression bias from the true q's. In particular a residue with \(k-h\) visibly divisible by a small prime cannot have the same correction as a unit residue of \(k-h\).

## 3. Progression accounting; normalizing the quotas

First take \(d\le6Z\) divisible by 6, with all its prime factors \(\le Z\), and a unit class a modulo d, so h is fixed. For other d in (1),(3) pass to \([6,d]\) and sum the at most six lifts. For (3) the fraction of lifts which survive the two unit requirements at a new prime is exactly the one prescribed by \(1/(\phi(d)W_d)\) after summing (one compatible class above a missing 2 or 3). A nonunit class gives no outputs and no primes here for sufficiently large X.

If \((a-h,d)=1\), a prescribed row before weighting has main density in k
\[
 \frac{R}{p\log((k-h)/p)\phi(d) W_d}.
\]
Indeed \(q\equiv(a-h)p^{-1}\pmod d\) is a unit. At every new odd prime \(\ell\le Y^2\) the condition \(\ell\nmid pq+h\) removes one unit class; subtract the two cutoffs. An incompatible row vanishes. The filler before weighting has main density \(C/\phi(d)\): condition on k a unit at each small prime, then the forbidden neighbor root costs \(1/(\ell-1)\) for \(\sqrt Y<\ell\le Y\). With the additional J this is multiplied by \(1_{(a-h,d)=1} W(Z)/W_d\). Consequently the weighted filler and prescribed main densities respectively are
\[
 \frac{1}{\phi(d)\log k}
 -\frac{1_{(a-h,d)=1}T_h}{\phi(d)W_d},\qquad
 \frac{1_{(a-h,d)=1}T_h}{\phi(d)W_d}.
\]
They add to the prime main density. Individual prescribed rows have the density in (3).

Here are quantitative justifications for these main terms, including the moduli sum. In each finite difference of sieving conditions use the two Bonferroni truncations at consecutive orders \(K_0,K_0+1\) with \(K_0=\lceil C_{A_0}\log L\rceil\). The sum of local densities at new primes is \(O(\log L)\), so the omitted model mass is bounded by \((C'\log L)^{K_0}/K_0!\) times the starting mass, with arbitrary log savings on increasing \(C_{A_0}\). Each prime forbids at most two distinct classes; we do not count a repeated root twice. The moduli \(de\) involved obey
\[
 de\le6Z\,Y^{2(K_0+1)}=X^{o(1)}.
\]
For integer fillers count residue classes with error 1 per class, giving \(X^{o(1)}\) total, even summed over d. For a true row use BV at scale \(Q=X/p\) in the variable q. All residue classes used in this sieve on q are units. Each modulus occurs at most a fixed divisor power many times from the choice of d, e and local roots. The weighted BV version with any fixed divisor power follows by Cauchy from BV with a larger log saving and the trivial bound \(O(Q\tau(m)/m)\) for the prime-counting discrepancy at \(m\le Q^{1/3}\); \(\sum_{m\le Q}\tau(m)^b/m\ll_b(\log Q)^{O_b(1)}\). This also handles the maximum over residue classes and intervals, including real endpoints. Partial summation costs a bounded factor for each smooth weight above. Throughout, \(\sum_{d\le6Z}1/(\phi(d)W_d)\ll L^{O(1)}\) by the Euler product. Thus (3) and the progression part of (1) hold in expectation to arbitrary log power (use BV once more for actual primes). All constants are uniform over the prescriptions. Omitting the fixed boundary strips is harmless.

For each target row of nonzero prescription rescale its initial probabilities by the ratio of its desired mass \(X\tau_{p,h}\) to its total initial probability. This ratio is \(1+O_A(L^{-A})\) for **every** fixed A, also for tiny prescriptions: apply the unscaled row result with prescription 1, then use linearity. Within each sign rescale filler probabilities to make the expectation of the whole sign exactly its actual prime count. The latter adjustment is again \(1+O_A(L^{-A})\) by (1) on the class modulo 3 and the filler mass \(\asymp X/L\). Thus the two sets of rescaled probabilities remain valid, and the estimates still hold: for the moduli sum use the corresponding main densities and the just proved uniform bounds on the summed errors, not an extra factor Z.

## 4. Fourier estimates before rounding

Here is a verification for the entire circle, independent of how the row array was chosen. For fixed desired log power use \(B_0\) sufficiently large. Within \(L^{B_0}/X\) of any reduced \(a/b,\ b\le L^{B_0}\), the progression assertion with higher saving, followed by partial summation, proves the desired estimate. Else take a reduced approximant with
\[
 b\le X^{1-\eta},\qquad |\lambda|=|\alpha-a/b|\le 2/(b X^{1-\eta}),\qquad
 \eta=.03 .
\]
All sieve truncations below may be made as in §3: pointwise absolute truncation errors are bounded by the next elementary sum, with total \(O_A(XL^{-A})\) by the same argument at modulus 6. The modulus cutoff E, absorbing fixed factors, is \(X^{o(1)}\). Ignore the near-one rescalings for this step or incorporate the fixed row scalars in the p weights.

For the filler this leaves sums over progressions of moduli \(e\le E\), with at most \(\tau(e)^{O(1)}\) occurrences per modulus, and uniformly bounded smooth weights and variations. Thus we sum \(\min(X/e,1/\|\alpha e\|)\) with those multiplicities up to an absolute factor. If \(b\nmid e\), each term is \(O(b)\), sufficient. For \(b\mid e\), either \(b>L^{B_0}\), in which case the total is \(O(XL^{O(1)}\tau(b)^{O(1)}/b)\), or \(|\lambda|>L^{B_0}/X\), giving \(O(L^{O(1)}/|\lambda|)\). Both suffice.

For target rows group \(p\asymp P,\ Q=X/P\), fixing the sign. The coefficient on p is bounded and arbitrary, and that on q is bounded by \(O(L)\). A single cutoff has terms
\[
 S_e=\sum_{pq+h\in I,\ e\mid pq+h} a_p b_q e(\alpha pq).
\]
Here the index e on S is an odd squarefree integer, while \(e(t)\) is the additive exponential. We may omit prime 2 from the sieve since p,q are odd. The sign class needs no further condition after sieving at 3. By Cauchy first in e with weights \(1/e\), then in p and opening the q pair, the squared total on this dyad is
\[
 \ll L^{O(1)}PQ
 \sum_{e\le E} e \sum_{|j|\ll Q/e}
     \min(P/e,1/\|\alpha e^2j\|).                                    \tag{5}
\]
Indeed the two q's must differ by \(ej\); there are \(O(Q)\) choices for one of them, and p lies in a single progression modulo e intersected with one interval. All q's are coprime to e. The \(j=0\) part inside the large sum is \(O(PE)\). For \(b\ge X^\eta\), group nonzero integers \(u=e^2|j|\ll QE\), paying \(X^{o(1)}\) for multiplicity and the outer e. Standard block spacing gives
\[
 \sum_{1\le u\ll QE}\min(P,1/\|\alpha u\|)
 \ll (1+QE/b)(P+b\log(2b)).
\]
Use blocks of length \(\max(1,\lfloor b/8\rfloor)\), whose points are separated by \(\gg1/b\). This saves a power as \(P\gg X^{.206}, Q\gg X^{.75}\) and \(b\le X^{1-\eta}\).

For \(b<X^\eta\), \(|\lambda|e^2|j|=o(1/b)\). Nonresonant terms \(b\nmid e^2j\) inside (5) contribute \(O(bQE)\). Resonant nonzero terms contribute at most
\[
 O\left(PQ\sum_{e\le E}\frac{(b,e^2)}{be}\right)
 \ll PQ(\log X)\tau(b)/\sqrt b .
\]
Indeed if \(s\mid e^2\), e is a multiple of \(\prod_{\ell^\nu\Vert s}\ell^{\lceil\nu/2\rceil}\ge\sqrt s\). Expand the gcd over divisors \(s\mid b\). This suffices for \(b>L^{B_0}\), and otherwise use \(O(L^2/|\lambda|)\) for all resonances by the harmonic sum in e and j. These estimates prove (5) gives the required arbitrary log saving on taking \(B_0\) large enough.

For completeness the ordinary prime minor-arc estimate used here follows by the same block bound. Take a fresh Dirichlet approximant of denominator \(b\le X/L^{B_0}\), so \(b>L^{B_0}\) off the indicated major arcs and the error is \(\le1/b^2\) (increase the major radii by 2 for integer roundoff). Put \(U=X^{.01}\). The convolution identity
\[
 \Lambda=\Lambda_{\le U}+\mu_{\le U}*\log-\mu_{\le U}*\Lambda_{\le U}*1
                       +\mu_{>U}*(\Lambda_{>U}*1)
\]
has Type I moduli \(d\le U^2\) with coefficients and partial summation costs \(O(L^{O(1)})\), using \(\sum_{t\mid d}\Lambda(t)=\log d\). For \(d\asymp D\), the spacing estimate on \(\min(X/D,1/\|\alpha d\|)\) costs \(O((X/b+D+b)L)\): when \(b>4D\), no point is closer than \(1/(2b)\) to an integer, eliminating the \(X/D\) term. The last convolution has both variables \(>U\) and coefficients \(O(L)\). Cauchy as in (5) with only \(e=1\) bounds its squared dyadic sum by \(O(L^{O(1)}X(X/U+X/b+b))\). Removing prime powers and applying partial summation proves the comparison with actual primes on minor arcs.

## 5. Simultaneous rounding and the precise limitation

Round the final probabilities by independent Bernoulli coins on one dyad. With positive probability for all large X every discrepancy from expectation in the counts above (before summing over d) is \(\le X^{.6}\), and this also holds for the real and imaginary parts of the Fourier sums on a mesh of spacing \(X^{-4}\). Indeed there are only polynomially many interval endpoints, prime labels, modulus–residue pairs and mesh points; Hoeffding with at most \(O(X)\) summands suffices. The derivative is \(O(X^2)\). Include the two filler totals among the tests. Change at most \(O(X^{.6}+1)\) choices within each row to hit the required integer part, and at most \(O(X^{.6}+X^{.25})\) in each sign's filler pool to obtain the exact prime counts. There is enough room since the pre-rounding probabilities are \(o(1)\) and each filler has expected mass \(\asymp X/L\). These changes cost \(O(X^{.85+o(1)})\) in (1), and \(O(X^{.6+o(1)})\) per p in (3), including the modulus sum. Selecting such a result on each dyad proves all assertions.

Apply [R96r-C (1)](../repository/gram.md) to these very data with \(a_{p,h}(n)=1_{\{n=pq,\ q\ {\rm prime}\}} A(n+h)\). The Gram center is exactly diagonal with entries (2), for the same two-sign argument as for actual primes. Thus on **every** admitted arc, e.g. length \(\ge X^{-.1373}\), even the adaptive zero-diagonal perturbations are power-small, while the diagonal can interpolate the entire cube (2). For the positive-part projection in [R96c (1)](occupancy.md) the test integral returns the prescribed statistic to \(o(1)\), since the positive part is 1-Lipschitz and there are \(O(X^{.25})\) labels. In particular the two illustrative profiles \(1\) throughout and \(2,0\) on alternating primes can now be realized **on true semiprimes** while preserving (1), (3) and the Gram estimate; with the no-receipt cutoff \(k_v=4\) their separated limiting ranges are those in R96c §4. The exponents have the same weak row masses on each fixed subinterval in the two examples.

This does **not** say the Gram matrices or the arc integrals of the two tables coincide. They have different centers. It says that the **error statement relative to the center**, even jointly with (1) and the conditional local-density law (3), does not determine that center or rule out such different occupancies. The model does not preserve actual primality of outputs, all fixed-power-rough tests, all large-modulus BV or signed conditional inputs, nor the full Riesz or sieve ledger. A successful use of these arcs for an upper bound on \(W_c-G_X^*\) must add a constraint on the central counts or a frequency estimate sensitive to their size, not merely a small mixing error. It is not a disproof of a route using stronger information.
