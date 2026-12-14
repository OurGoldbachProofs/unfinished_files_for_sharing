# R88c · A common Boolean parity stress test for the whole smooth vector

**What fails.** The total-variation transfer [R88b (2)](smooth-vector.md) is strong enough to pass arbitrary label colors. But even coupling its two orientations to a single Boolean output, with all its rough short tests measured relative to the genuine primes, does not by itself give a strict twin margin. Below the **input primes and all input factorizations are genuine**, and only the shifted indicator is changed. This is not a counterexample for the true primes, nor a simulator for their multiplicative identities. It gives a concrete rejection test for any argument purporting to use just these premises.

## 1. Scope and formula

Use all notation of [R88b](smooth-vector.md), \(h=\pm2\). Write \(\lambda(n)=(-1)^{\Omega(n)}\) for Liouville, \(w_0=\exp(L^{1/3})\), and \(W(k)=\prod_{p\le w_0}(1-1/p)^{-1}1_{p\nmid k}\). A star on \(V_a,E_a,[\,]\) replaces **only** \(P(n+h)\) by the same Boolean table \(P^*(n+h)\) in both orientations. There exist tables (one for each X) such that

1. On the enlarged dyad every hit has \(P^-(k)>w_0\); it has neither a true nor a starred prime at distance 2. In particular \(V_1^*=0\).
2. For the same \(D=X^{1/2-o(1)}\) as R88b and any fixed \(k_0\ge 1\), simultaneously for \(h=\pm2\),
\[
  \sum_{d\le D}\tau(d)^{k_0}
  \sup_{I'\subseteq I}
  \left|\sum_{\substack{n\in I'\\ d\mid n}}J(n)
                  \big(P^*(n+h)-P(n+h)\big)\right|=o(H),               \tag{1}
\]
where \(I'\) is an interval. In particular the full short side used by R88b cannot distinguish the two.
3. In the same table and **summed over all** \(1\le a\le A\) with \(J(a)=1\),
\[
 \sum_{a\in\mathcal A}\left|V_a^*-\frac{1-\lambda(a)}{a(1-v(a))}\right|
  +\sum_{a\in\mathcal A}|E_a^*+K_a-V_a^*|=o(1).                       \tag{2}
\]
Thus \(E_1^*=-2+o(1)\). For even \(\Omega(a)\), \(V_a^*=0\) **exactly**. For the signed statistic \(R^*=[f']^*-m_*\), (2) and the negligible balanced band give \(R^*=2+m_*+o(1)=1.7873645\ldots+o(1)\). In particular it misses the sufficient .71512 threshold. These conclusions concern this table only.

## 2. Why one table can serve both orientations

For every pair \(k_-=6j-1,\ k_+=6j+1\) meeting \([X-4,2X+4]\), let \(n\) be the other member when defining the probability at k. Set
\[
 t(k)=
 \begin{cases}
   W(k)(1+\lambda(n))/\log k,&J(n)=1,\\
   P(k),&J(n)=0 .
 \end{cases}                                                        \tag{3}
\]
Set the other residues to zero. Since \(W(k)\ll L^{1/3}\), the two probabilities sum to at most one eventually: if a retained true prime has probability 1, the other member must be switched and gets probability zero. Make one categorical choice per pair (left, right or neither), independently across pairs. All neighbors at distance 2 outside a given pair are multiples of 3. This proves property 1, including the no-true-neighbor statement, not just a small expectation.

If \(J(n)=1\) and \(k=n+h\), either \(k\) is a multiple of 3 and its model weight is zero, or the other member of the pair in (3) is precisely n. Hence on **either** rough sample
\[
              \mathbb E P^*(n+h)=W(n+h)(1+\lambda(n))/\log(n+h).
\]
The mod-3 assignment is essential: two independently drawn tables for the orientations would not be the same countertest. Outside these samples no common orientation-wise equality with true primes is posited.

## 3. The short measurements

The previous [R3 short-divisor proof, eq. (3)](../../round03/literature/liouville-short-divisor-barrier.md) gives, for odd \(M\le X^{1-\eta}\), fixed \(\eta>0\), each interval in the dyad and every fixed B,
\[
 \sum_{M\mid n} W(n+h)\lambda(n)\ll_{B,\eta}(X/M)L^{-B}.
\]
The proof applies unchanged for either sign since all odd local shifts are units. Its input is the classical multiplicative-function BV transfer [Granville–Shao, Theorem 1.1(b), p.2](https://arxiv.org/pdf/1706.05710v1#page=2) for completely multiplicative Liouville, the usual BV theorem for its restriction to primes, and the uniform Möbius exponential-sum estimate for small moduli as in R3. No assertion about cancellation of \(\lambda(n)P(n+h)\) is used.

The corresponding **unsigned** formula on the same interval \(I'\) is
\[
 \sum_{\substack{n\in I'\\M\mid n}} W(n+h)
             =\frac{|I'|}{\phi(M)}+O_{B,\eta}((X/M)L^{-B}).             \tag{4}
\]
Indeed truncate the local inclusion-exclusion through consecutive orders \(2l,2l+1\), \(l=\lceil C_B\log L\rceil\). After removing 2 by oddness, all odd primes \(\le w_0\) not dividing M each prohibit one class in the remaining integer variable; those dividing M are already safe. The total floor error is \(w_0^{O(l)}=X^{o(1)}\) before the polylog normalizer, and the absolute gap is bounded by \((X/M)(\sum_{p\le w_0}1/p)^{2l+1}/(2l+1)!\) plus this floor error. The normalizer cancels the surviving product except for the primes of M at most \(w_0\). The omitted factor for primes of M above \(w_0\) differs from 1 by \(O(L/w_0)\), harmless here. Partial summation with \(1/\log(n+h)\) in both formulas gives exactly the usual logarithmic-integral main term for each modulus.

For clarity, one must still impose \(J(n)\). Use both block polynomials of [LD2 (5)–(6)](../../round86/long-divisors/rough.md) above and below **on the two nonnegative measures**, genuine and expected. A rough divisor d is forced first. Each odd modulus \(M=de\) satisfies \(e\le Y^{4r+4}\), \(M\le X^{1/2}/Y\), and splitting M into d and e is unique. For the true measure use absolute BV with maximal endpoints, as in R88b. For the expected measure use (4) and the signed estimate, which have the same principal term. The multiplicities are at most \(O((1+\log L)2^{u k_0})=L^{O_{k_0}(1)}\) and the harmonic sum over all M up to X costs \(O(L)\). Thus both sets of discrepancy errors are \(o(H)\) in aggregate, including variable \(I'\). The main-term upper/lower gap, **after summing over e**, is
\[
 \ll H u \left(\sum_{d\le D}J(d)\tau(d)^{k_0}/\phi(d)\right)o(u^{-N})
       \ll_{k_0} H u^{1+2^{k_0}}o(u^{-N})
\]
for every fixed N, by LD2 at \(r=\lceil\log u\rceil\) and the rough Euler product. This yields (1) for the expected table. The argument concerns fixed \(k_0\), not super-growing divisor powers.

## 4. Actual prime inputs, and how to pay every boundary

If \(J(a)=1,\ a\le A\), every q counted in \(V_a\) is a genuine prime above \(U\). Thus \(\lambda(aq)=-\lambda(a)\). For comparison, uniformly for **any** \(J(a)=1,\ a\le 2U\), ordinary prime BV and the local product give
\[
 \sum_{\substack{q\ {\rm prime}\\ aq\in I}}
       \frac{W(aq+h)}{\log(aq+h)}
  = \frac{H}{a(1-v(a))}\left(1+O(1/L)\right).                          \tag{5}
\]
Indeed \(P^-(a)>Y>w_0\). With prime q in \((X/a,2X/a]\), every odd prime \(p\le w_0\) excludes one reduced class of q. Truncate as above; the moduli \(w_0^{O(l)}=X^{o(1)}\) lie within BV at the scale \(X/a\gg X^{.4}\). The model gap now uses \(\sum_{2<p\le w_0}1/(p-1)\), also \(O(1+\log L)\), and the averaged errors absorb the whole polylog loss, as in [R3 (4)](../../round03/literature/liouville-short-divisor-barrier.md). The normalized local factor is \(2\prod_{2<p\le w_0}(1-(p-1)^{-2})=\mathfrak S(1+O(1/w_0))\). PNT at \(X/a\), and \(\log(aq+h)=L+O(1)\), give (5). Multiplication by \(1-\lambda(a)\) now proves the first part of (2) in expectation, with total cost \(O(u/L)\).

To use (4) of R88b one must check the **new** label against the actual exceptions, not presume it is prime. For either sign \(\mathbb E[J]^*\ll u\) by (1) at \(d=1\) in expectation. The error in its full smooth-part identity (5) there therefore costs \(O(u^2/L)\). Two giant primes in n cost \(O(b_0^2/u)\) by (5) here with \(a=Q_1 z\), enlarging the interval of the second prime; \(a<2U\) automatically. The all-smooth-n true-prime-quotient exception \(U<t\le2U\) costs \(O(u^3/L)\) by the same formula and rough dyadic reciprocal estimate. Higher powers can be counted without weights. These nonnegative exceptional costs tend to zero in probability by Markov, including the supremum over the unit label tests of R88b since their displayed majorants are independent of the tests. The same estimate (5) pays the balanced semiprime band \(A<p\le\sqrt{2X}\) at cost \(O(b_0/u)\). This gives the stated value of \(R^*\) by \(\int_0^{1/2}2w(v)\,dv/[v(1-v)]-m_*=2+m_*\).

Finally for a fixed orientation and its rough rows at most one nonzero candidate comes from any pair, or one can group the two summands by pair. Hoeffding and a union bound over the at most polynomially many d and interval endpoints give fluctuations at most \(O(\sqrt{(X/d)L})\) for each d in (1) with probability tending to one; their weighted sum for \(d\le D\) is \(O(X^{3/4}L^{O_{k_0}(1)})=o(H)\). For each prime-axis label use the same bound at a instead of d; again the total is \(o(H)\). Taking the intersection with the exceptional-cost bounds proves (1) and (2) for a common realization by [R88b §§2–3](smooth-vector.md). A diagonal choice is possible for any countable sequence of fixed integer \(k_0\)'s; a fixed \(k_0=1\) already gives the transfer.

## 5. Diagnostic and veto rule

Run **py -3 -B both_signs_check.py**, a deterministic-seed example with \(X=2^{18},Y=5,w_0=3,A=89\), not asymptotic parameters. Both orientations use one table. Each has 21,385 excluded true-q trials with \(\lambda(a)=1\), and all are absent from the fake output. In that excluded group the genuine output instead has 2,186 / 2,212 hits. This distinguishes a finite table, not a theorem about a limiting proportion.

For a proposed convex or signed recombination, insert \(E_a=(1-\lambda(a))/(a(1-v(a)))-K_a\), \(V_a=(1-\lambda(a))/(a(1-v(a)))\), taking the \(o(1)\) errors in total variation. A strict twin conclusion using only (1), (2)'s transfer equation, bounded-label consequences, Boolean output, local roughness and the retained genuine input interpretation is impossible. A genuinely new constraint must fail for this test **or** use further information not included. For example, the output multiplicative Sidon property in [R4](../../round04/literature/multiplicative-sidon-row-bridge.md) is not assumed, and the table does not encode a factorization of the shifted output as a prime. In particular inserting \(P^*\) into another proof where primality of that output is used would require an entirely separate check. No claim that every previously priced correlation or every modulus is preserved follows.
