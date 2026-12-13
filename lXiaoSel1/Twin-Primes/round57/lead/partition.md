# R57 · Quantitative coupling to the whole Poisson–Dirichlet partition

**Scope.** Local paper deduction of [R56](../../round56/lead/exterior.md), which uses Hughes v1 Theorem 36 as printed. For \(p-1\) the limiting Poisson–Dirichlet law for each fixed number of largest factors was already stated and proved in [the September 2026 OpenAI preprint, Theorem main](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-Poisson-Dirichlet-Law-for-Prime-Predecessors-September-24-2026/build/sections/01-introduction.tex). We do **not** claim that qualitative law as new. Here the interval, progression, quantitative scale, and the simultaneous small-prime and sign labels are specified. No priority claim is made.

## 1. Statement

Write \(\mathbf v(n)\) for the decreasing list of \(\log r/\log n\), one entry for each prime factor r of \(n>1\), with multiplicity and padded by zeros. Its sum is one. Given independent uniforms \(U_i\in(0,1)\), let
\[
        B_i=U_i\prod_{j<i}(1-U_j),\qquad \mathbf P=(B_i)^\downarrow .
\]
Thus \(\mathbf P\) has the Poisson–Dirichlet law of parameter one. The residual mass after d steps has expectation \(2^{-d}\), so the sum is one almost surely.

For \(p,X,H,h,a,m,L=\log X,\ell=\log L\) as in R56 §1, fix \(0<\alpha<1/2\) and use its small cutoff \(U=\exp(L^\alpha)\), record B and model \(B_*\). There is a coupling of
\[
          (B(p-h),\lambda(p-h),\mathbf v(p-h))
                 \quad\text{and}\quad (B_*,E,\mathbf P),
\]
where the **three comparison coordinates are independent**, E being a fair sign, such that except on an event of probability
\[
                         O_\varepsilon(L^{\alpha-1/2+\varepsilon})   \tag{1}
\]
the two discrete labels match and
\[
 \|\mathbf v(p-h)-\mathbf P\|_1\le 6/\sqrt L,\qquad
 |v_j(p-h)-P_j|\ll_{\beta,h}\ell^2/L
           \quad\text{if }\max(v_j(p-h),P_j)>3/\sqrt L.             \tag{2}
\]
The constants may depend on the fixed parameters. Matching the discrete labels in this coupling does not assert that the actual labels are independent of the exact partition at infinite precision.

In particular without the small-prime label, (1) improves to \(O_\varepsilon(L^{-1/2+\varepsilon})\) by taking \(\alpha\) small. This also bounds the 1-Wasserstein distance in the metric \(1_{\rm signs\ differ}+\|\cdot\|_1\), by integrating (2). For every fixed k,
\[
 \sup_{\substack{t\in[0,1]^k\\ s=\pm1}}
 \left|\Pr\{\lambda(p-h)=s,\ v_j(p-h)\le t_j\ (j\le k)\}
       -\tfrac12\Pr\{P_j\le t_j\ (j\le k)\}\right|
                  \ll_{k,\varepsilon} L^{-1/2+\varepsilon}.         \tag{3}
\]
The bounds hold for every fixed \(h\ne0\), uniformly in the reduced classes \(a\bmod m,\ m\le L^\tau\) and \(XL^{-\beta}\le H\le X\). For k=1 summing both signs gives a quantitative largest-factor law. For the full partition we are using a metric, **not** total variation: the latter is one for a discrete distribution against this continuous one.

## 2. Coupling ordinary integers by a stopped sampling rule

Let N be uniform in \((X-h,X+H-h]\). We give a direct argument so the change of interval does not require an identification of a short-interval version of another coupling theorem. Set
\[
        t_0=X-h,\qquad \Delta=H/t_0,\qquad C=\beta+8.
\]
We peel off prime factors, maintaining an integer uniform in \((t,(1+\Delta)t]\) conditional on the **history of selected primes and successful sticks**. Stop if \(\log t\le\sqrt L\), or after \(d=\lceil8\ell\rceil\) successful steps.

At an active step write \(R=\log t\). On the current uniform integer M, reserve mass \((\log r)/\log(3t)\) for every **distinct** prime \(r\le t/L^C\) dividing M. The sum is at most one since \(M\le3t\). Assign the leftover probability to failure. Conditional on selecting r, the integer \(M/r\) is exactly uniform on the new interval with endpoint \(t/r\). Equivalently we can first draw the prime or the failure by its marginal and then draw the conditional integer; on failure stop and use the actual conditional distribution of M. Conditional distributions of the unused cofactor can be generated recursively. This prescription maintains the exact marginal of N, including repeated prime divisors.

Order the prime choices increasingly in the new uniform stick \(U_i\), followed by failure. Conditional on the past, for \(2\le y\le t/L^C\) their cumulative probability up through y is
\[
 \frac{\sum_{r\le y,\ r\ {\rm prime}}(\log r)
                    (\Delta t/r+O(1))}
      {(\Delta t+O(1))\log(3t)}
             =\frac{\log y+O_{\beta,h}(1)}{R}.                       \tag{4}
\]
Use Mertens' \(\sum_{r\le y}(\log r)/r=\log y+O(1)\), and
\(\sum_{r\le y}\log r\ll y\); the loss \(L^{-C}/\Delta\) is negligible. The jumps in (4) are \(O(1/R)\), since \((\log r)/r\) is bounded. Thus failure has conditional probability \(O(\ell/R)\), and on success
\[
                       |\log r-RU_i|\ll1 .                           \tag{5}
\]
Keep all future uniforms independent also on stopping. The total failure probability is \(O(\ell^2/\sqrt L)\). With probability \(1-O(\sqrt L\,2^{-d})\) the residual stick mass after d steps is at most \(1/\sqrt L\), by Markov.

Let \(S_i=L\prod_{j\le i}(1-U_j)\). From (5), after any i successful steps
\[
             |\log t-S_i|\ll i+1,\qquad
                    |\log r_i-L B_i|\ll i+1 ,
\]
by induction starting at \(\log t_0=L+O(1)\). At the stopping time outside the two exceptional events both remaining log masses, including the factor \(1+\Delta\) on the integer side, are at most \(\sqrt L+O(\ell)\). Matched fragments have total discrepancy \(O(\ell^2)\) on this scale. Divide by L; normalizing by \(\log N\) instead costs \(O(1/L)\). Sorting does not increase the sum of absolute differences, by the two-term rearrangement inequality and truncation. The largest unpaired terms are below \(2/\sqrt L\); sorting the matched lists alone perturbs individual entries by at most their maximum paired error. In particular (2) holds for N with the first constant 3 in place of 6. For the coordinate assertion, an entry above \(3/\sqrt L\) on either sorted list has its matched-list entry on the other side above \(2/\sqrt L\), so no unpaired term can displace it.

## 3. From the integer to the prime

Take \(\alpha<\theta<1/2\) with \(1/2-\theta<\varepsilon/3\). Use the R56 coupling by common mass on the countable triples, with its error parameter less than \(\varepsilon/3\), to match B, the sign, and the product T of all factors above \(Z=\exp(L^\theta)\). On the comparison side one can first sample the independent \(B_*,E\) and the joint \((N,\mathbf P)\) from §2, and then sample the prime via the conditional coupling given \(B_*,E,T(N)\). Thus the required independence is preserved.

Except with probability \(O(L^{-3})\), the logarithm of the Z-smooth part on each side is at most \(C_1\ell L^\theta=o(\sqrt L)\), by R56 §3 (for the actual prime one may simply count all multiples and divide by the prime count, taking \(C_1\) larger). When T matches, its prime multiset matches exactly. The remaining entries on both sides have total mass \(o(1/\sqrt L)\), and renormalizing the identical entries changes their total by \(O(1/L)\). This proves the first bound of (2). Moreover the sorted lists on N and \(p-h\) agree above \(2/\sqrt L\) up to \(O(1/L)\) per entry, since this part comes entirely from T. The proof in §2 used only that the threshold \(3/\sqrt L\) exceeds \(2/\sqrt L\) by more than the paired error; the same reasoning applies after this \(O(1/L)\) change. Combining the exceptional probabilities proves (1)–(2).

## 4. Uniformity in the ranked thresholds

The expected number of PD fragments in an interval \(J\subset(0,1]\) is \(\int_J du/u\). For a direct check, the expectation on intervals bounded away from zero is finite because the sum is one, and it obeys the recursion from the first stick: the intensity is Lebesgue measure plus the average of its copies scaled by \(1-U_1\). The density \(1/u\) solves this recursion. Uniqueness on each \([a,1]\), \(a>0\), follows by iteration: the residual scale after d sticks is less than a with probability tending to one, and a measure restricted to \([a,1]\) has finite mass. The same argument shows that almost surely no fragment is at any specified positive endpoint.

For \(t_j\ge4/\sqrt L\) the probability of a threshold error on the good event of (2) is therefore \(O(\ell^2/\sqrt L)\) for each j. For a smaller threshold an error requires \(P_j\le5/\sqrt L\). This implies at least one of the first j unsorted fragments is at most \(5/\sqrt L\). For fixed i, \(B_i\) is distributed as the product of i independent uniforms, whose probability of lying below v is \(v\sum_{b=0}^{i-1}\log^b(1/v)/b!\), by repeated integration. The cost is \(O_k(\ell^{k-1}/\sqrt L)\). Summing proves (3). If the small-prime label is retained one may additionally impose any event on it, with the error of (1).

**Boundary.** These estimates do not single out the prime case of the predecessor or prove a fixed-gap prime-pair lower bound. In particular they cannot distinguish a probability of order \(1/L\) from zero.
