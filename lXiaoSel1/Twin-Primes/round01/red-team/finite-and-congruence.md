# R1: exact slack and which low-order models actually fail

Paper draft. Sources: pinned conditional contract, [lead notation](../lead/B1-contract.md). The constructions here do not assert anything about the number of twins in the full interval.

## 1. Strictness, absolute value, and slack

Write \(T=N(P\sqcup C_1)\), \(B=N(P)\), \(Z=N(D_0)\), \(C=|C_1|>0\), \(D=|D_0|>0\). For \(L\le T,\ U\ge Z,\ \Delta=p(C_1)-p(D_0),\ g=L/C-U/D\),
\[
 B=C(g-\Delta)+(T-L)+(C/D)(U-Z).
\]
Consequently the signed strict inequality with exact bounds is equivalent to a prime hit; with inexact bounds it requires a prime-hit count exceeding the two slacks. The absolute test imposes the additional upper inequality \(B<(T-L)+(C/D)(U-Z)+2Cg\). A large excess of twins can therefore make the absolute test fail. Substituting \(T\) in a formula for \(\Delta\) and dropping \(-B/C\) never supplies a strict gain. For a relative bound \(\Delta\le\varepsilon\), \(B>0\) follows if \(\varepsilon<g\); arithmetic integrality does not turn \(\varepsilon=g\) into strict positivity. Empty samples or zero total weights are not probability experiments. In a weighted positivity argument requiring only existence, vanishing of a sum if there are no hits needs no sign restriction; interpreting masses as probabilities and bounding counts from masses does.

An actual small equality case, unlike a zero-gap toy, is \(P=\{7\}, C_1=\{35\}, D_0=\{33\}\). Indeed \(7+2=9\), \(35+2=37\), \(33+2=35\); the exact gap and signed advantage both equal 1 and there is no prime hit. This is only a finite-set example, not a dyadic-interval example. For the opposite direction \(P=\{5,11,17\}, C_1=\{25,33\}, D_0=\{35\}\) gives \(B=3,\ \Delta=-1,\ g=1/2\); the absolute condition fails even with a positive gap.

## 2. Exact low-order parity model

Let \(j>k\) and take the uniform laws on the even- and odd-parity halves of \(\{0,1\}^j\). All marginals on at most \(k\) bits agree exactly, since a free bit toggles the parity without touching the selected bits. Tag the odd-parity half as \(P\), the even half as \(C_1\), and use an independent tagged copy of the odd half as \(D_0\). The parity test then satisfies \(p(C_1)=1,\ p(D_0)=p(P)=0\), despite agreement on the restricted marginals. The test can be thinned by an independent common uniform seed without changing this conclusion. This is an information model, not a model of primality. [Polymath8b, §8](https://arxiv.org/pdf/1407.4897#page=68) explicitly treats the analogous discussion for stronger sieve inputs as heuristic; we do not assert a general impossibility theorem for all analytic methods.

## 3. A true arithmetic subensemble countermodel at all large scales

**Claim.** Fix any integer \(Q\) and \(W=\mathrm{lcm}(6,1,\ldots,Q)\). In the interval \((X,2X]\), for all large \(X\), one can select three unweighted subsets \(P,C_1,D_0\) of sizes \(\asymp_W X/\log X\) satisfying:

1. \(P\) consists of true primes, \(C_1\) of composites with \(P^-(m)>X^{1/12}\), \(D_0\) of composites with \(X^{1/48}<P^-(m)\le X^{1/24}\).
2. All three have exactly uniform distributions modulo \(W\) over the reduced classes. Hence their marginal distributions agree for every modulus at most \(Q\), and jointly for all such moduli.
3. For \(A(m)=1_{\mathbb P}(m+2)\) and \(t=\mathfrak S_2/\log X\), one has \(B=0,\ T/C\ge1.34453t,\ Z/D\le1.00001t\). With exact \(L=T,\ U=Z\), one has \(\Delta=g\ge0.34452t\). In particular the proposed numerical sieve inequalities and exact agreement of all these congruence statistics do **not** imply the desired smaller one-sided advantage.

**Scope.** These are deliberately selected subsets, or equivalently full sets with outcome-dependent zero-one weights. They are NOT the full natural sampler, and this does not refute the signed bound for the full sampler. Keeping \(Q\) fixed as \(X\to\infty\) is essential to the proof below. One may take \(Q\to\infty\) along a sufficiently sparse diagonal, not to a prescribed power of \(X\).

**Proof of supply.** Work in an arbitrary fixed reduced residue \(r\bmod W\). To get real hits require additionally \(\gcd(r+2,W)=1\); at least one such class exists by CRT (choose \(r=-1\)). For \(C_1\) take \(e=1/12\) and use a prime \(q\in(X^{1/10},X^{1/8}]\); for \(D_0\) take \(e=1/48\) and \(q\in(X^{1/40},X^{1/32}]\). In both cases require \(q\mid m\). Count pairs \((q,m)\) with \(m\equiv r\bmod W\), \(p=m+2\) prime, and sieve out all primes \(\ell\le X^e\) not dividing \(W\) from \(m\). The primes dividing \(W\) already do not divide \(m\). For squarefree \(d\) supported on the sieving primes, \(q>X^e\), hence \(W,q,d\) are pairwise coprime for large \(X\). The conditions
\[
 p\equiv r+2\pmod W,\qquad p\equiv2\pmod{qd}
\]
give one reduced progression, with density on the \(d\)-part \(1/\phi(d)\). Use the multiset of pairs (the item to be sieved is \(m\)); its model mass is
\[
 M=\frac{\pi(2X+2)-\pi(X+2)}{\phi(W)}
          \sum_q\frac1{q-1}\asymp_W X/\log X
\]
by the prime number theorem. For sieve level \(D_*=X^{1/4}\) the sum of absolute remainder terms over \(d\le D_*\) is \(O_{W,A}(X/\log^A X)\) for any fixed \(A\), by Bombieri–Vinogradov at both endpoints: \(Wqd\le W X^{3/8}\), and the modulus determines the pair \((q,d)\) uniquely since \(q\) is the unique large prime in \(qd\). The local factors \(1/(\ell-1)\) give a dimension-one product \(\asymp_W1/\log X\); the prime 2 was excluded. The linear lower sieve with \(s=\log D_*/\log X^e=3\) or \(12\) has \(f(s)>0\). It gives \(\gg_W X/\log^2 X\) pairs. The multiplicity per \(m\) is bounded since \(q>X^{1/40}\). The surviving \(m\) have precisely the required roughness or annulus membership, and \(m/q>1\). Thus every admissible class in each composite layer has \(\gg_W X/\log^2 X\) actual hits.

For nonhits choose a fixed odd prime \(\ell_0\nmid W\) and require \(m\equiv-2\bmod\ell_0\). For \(P\), the prime number theorem in the fixed progression modulo \(W\ell_0\) gives \(\gg_W X/\log X\) primes. For the composite layers take \(m=q h\) with \(q\) in the indicated window and \(h\) prime in the resulting reduced class modulo \(W\ell_0\). The fixed-modulus prime number theorem is uniform here over the finitely many classes and the range \(X/q<h\le 2X/q\). Summing over \(q\) gives \(\gg_W X/\log X\) such nonhits; \(q<h\) avoids double counting. This works in every reduced class. The large-\(X\) condition ensures \(m+2>\ell_0\).

**Selection.** Put \(M_W=\phi(W)\) and \(K_W=\#\{r\bmod W:\gcd(r(r+2),W)=1\}>0\). In each reduced class, select \(n=\lfloor c_W X/\log X\rfloor\) entries per set, using a sufficiently small fixed \(c_W>0\). In \(P\) select only nonhits; in each admissible class select \(\lceil 1.34453\,t\,n M_W/K_W\rceil\) hits in \(C_1\) and \(\lfloor1.00001\,t\,n M_W/K_W\rfloor\) hits in \(D_0\); fill every remaining slot with nonhits. All the supplies just proved suffice after decreasing \(c_W\) once. Counting gives the claim.

**References for standard inputs:** [Maynard, §1, eqs. (1.1)–(1.2)](https://arxiv.org/pdf/2006.06572#page=2) for fixed-modulus PNT and BV; the standard lower linear sieve as recorded in [Li–Liu, §2.2–2.3, Lemma 2.3](https://arxiv.org/pdf/2606.05224#page=8). No stronger result of the latter paper is assumed.

## Decision

The failure is localized to inferences from scalar total bounds, finite congruence marginals or arbitrary selected samples. The independent [leading-bit argument](leading-bit-obstruction.md) concerns **full** uniform samples but a **different** test. Neither rules out a fixed-shift estimate on the full sampler. For the latter, a separate arithmetic investigation is necessary. Do not regard disjoint sample support as an efficient classifier unless a cost bound is given; conversely, inversion hardness alone does not preclude a cheap distinguishing feature.
