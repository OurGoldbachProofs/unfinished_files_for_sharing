# R40 · Prime progressions on both axes of a complete product array

**Main consequence.** Put \(L=\log X\) and \(H\) as in [R38](../../round38/lead/rough-302.md). Fix any integers \(s,t\ge3\). At every sufficiently large X, at least one of the following holds.

1. The primes n with \(X<n\le 2X\) and \(n+2\) prime contain \(\gg_s X^2/L^{2s}\) increasing s-term arithmetic progressions.
2. For **each** \(h=\pm2\) there are \(\gg_{s,t}X^2/L^{s+t+st-1}\) choices of an increasing s-term progression \(p_1,\ldots,p_s\) of primes and an increasing t-term progression \(q_1,\ldots,q_t\) of primes such that
\[
 X^{.302}<p_i\le\sqrt X<q_j,\qquad X<p_iq_j\le2X,\qquad
                    p_i q_j+h\ \text{is prime for all }i,j .
\]
The outputs in each array are distinct. The two common differences need not agree; the two signs may give different arrays. No assertion is made that case 2 is impossible. In particular if twins have zero normalized mass, it is case 2 that must hold on all sufficiently large scales. The progression lengths here are arbitrary **fixed** lengths; the larger dimensions in [R38's non-progression version](../../round38/repository/dense-core.md) are not asserted for arithmetic progressions.

## 1. A general product lemma

Use (1)–(2) of the [uniform progression lemma](progression-lemma.md); write \(D(n)=\exp(\sum_{\ell\mid n}1/\ell)\) for nonzero n, summing over primes. Suppose P and Q are between \(X^\epsilon\) and \(X^C\), for fixed \(\epsilon>0,C\). Let \(a_1,\dots,a_m\) be a fixed number m of distinct primes between those bounds, with
\[
 D\left(\prod_{i<i'}(a_i-a_{i'})\right)\le M .
\]
Also allow the case \(m=1,a_1=1\). Use disjoint pools of primes \(p\asymp P,q\asymp Q\), each disjoint from all anchors \(a_i\); implicit scale factors are fixed. Suppose an arbitrary bipartite graph on these pools has
\[
 \gg PQ/L^{m+2}\quad\text{edges, all satisfying}\quad
                         a_i p q+h\ \text{prime for every i}.
\]
Then it has
\[
                              \gg P^2Q^2/L^{s+t+mst}                    \tag{3}
\]
complete s-by-t arrays with both vertex lists increasing arithmetic progressions. The implicit constants may depend on all fixed parameters and the initial density constant. Edges may have extra restrictions; the selected array consists only of original edges.

For fixed q, the forms in p are p itself and the m shifted forms, with determinants having prime factors only from \(2q\prod_{i<i'}(a_i-a_{i'})\). The slopes are units at all small primes (take a fixed sufficiently small \(\kappa\) in the progression lemma). The degree is \(\ll P/L^{m+1}\) uniformly. By PNT there are \(O(Q/L)\) candidate q. Hence \(\gg Q/L\) of them have degree \(\gg P/L^{m+1}\). Applying (2) there, the number of incidences of one q with all s vertices of an increasing p-progression is
\[
                           \gg P^2 Q/L^{(m+1)s+1}.                    \tag{4}
\]
The converse grouping needs control of exceptional determinants, proved next.

## 2. A bounded moment over prime progressions

Write \(p_j=u+jd,\ 0\le j<s,\ d\ge1\), with all \(p_j\asymp P\) distinct primes in the p pool. The new forms in q are q and \(a_i p_j q+h\). Their determinants have product \(E'\ne0\): equality of two distinct slopes of shifted forms is impossible by disjointness and unique factorization. For each fixed \(B\ge0\),
\[
                     \sum_{u,d} D(E')^B\ll_B P^2/L^s .               \tag{5}
\]

Here is a proof with the uniformities. For fixed \(d\ll P\), the number of progressions above with \(u\equiv b\bmod n\), \(n\le P^{1/4}\), is
\[
                 \ll_s \frac{P}{nL^s}D(dn)^s .                      \tag{6}
\]
Apply the **single interval upper calculation** of the progression lemma to \(\prod_{j<s}(u+jd)\), omitting sieve divisors not coprime to n. CRT with the given class gives length divided by n as main length; the same \(O(R^4)\) error is harmless even for the largest n. The omitted primes have local hit probability zero, so (3) of that lemma has \(D(dn)^s\) on the right; its derivative bound covers this extra exceptional integer of polynomial size. Take \(R=P^\eta\) with \(\eta\) as small as necessary. This argument does not require uniform distribution of primes modulo n.

The factors of \(E'\) from identical anchors, identical indices, and the unshifted q are supported on primes dividing
\(2d(s!)\prod_i a_i\prod_{i<i'}(a_i-a_{i'})\prod_j p_j\).
Their D-factor is \(O_{s,M}(D(d))\). For unequal anchors and unequal indices the remaining product is
\[
       T(u)=\prod \big((a_i-a_{i'})u+(ja_i-j'a_{i'})d\big)
\]
over the corresponding unordered pairs. Ignore its prime divisors dividing the anchor differences at the cost of another bounded factor. At each other prime there are \(O_{s,m}(1)\) roots. Expand the remaining D-factor to power B over squarefree \(n\mid T(u)\) with coefficients
\(\prod_{\ell\mid n}(e^{B/\ell}-1)\le C_B^{\omega(n)}/n\), where \(\omega\) counts distinct prime divisors. For \(n>P^{1/4}\) this costs \(P^{-1/4+o(1)}\) per progression by the divisor bound on the nonzero integer \(T(u)=P^{O(1)}\) in magnitude. For smaller n use (6) on at most \(O_{s,m}(1)^{\omega(n)}\) root classes and sum, using convergence of \(\sum C^{\omega(n)}D(n)^s/n^2\). The cost at d is \(\ll P D(d)^{s+B}/L^s\). Finally \(\sum_{d\ll P}D(d)^A\ll_A P\) for every fixed A by the same squarefree expansion and counting multiples. This proves (5), including when T is the empty product.

## 3. Completion and application

For fixed p-progression the number of common q is at most \(O(D(E')^{ms+1} Q/L^{ms+1})\) by (1) of the progression lemma. Thus \(D(E')>T_0\) contributes \(O(T_0^{-1}P^2Q/L^{ms+s+1})\) to (4) by (5) with \(B=ms+2\). Take \(T_0\) a sufficiently large fixed constant. By (5) at zero there are \(O(P^2/L^s)\) progressions, and among those retained the preceding upper bound is \(O_{T_0}(Q/L^{ms+1})\). Hence \(\gg P^2/L^s\) progressions each have \(\gg Q/L^{ms+1}\) common q. The second application of (2) of the progression lemma gives \(\gg Q^2/L^{(ms+1)t}\) progressions of q per retained progression of p. This proves (3).

For the main consequence, if the twin count is \(>.0001H\) apply the progression lemma to \(x,x+2\). Otherwise apply [the last row of the R38 dense-core result](../../round38/repository/dense-core.md) for each sign. It gives \(\gg L\) disjoint left dyads of size P, each carrying \(\gg X/L^3\) edges as there, with \(Q=X/P\). Apply (3) at \(m=1,a_1=1\), then sum over these dyads. The arrays are different because their first axes are in disjoint dyads.

This is a paper consequence conditional only on the stated upstream analytic theorems and their transfers. It gives a structural consequence of a sparse twin sample, not a positive lower bound for that sample.
