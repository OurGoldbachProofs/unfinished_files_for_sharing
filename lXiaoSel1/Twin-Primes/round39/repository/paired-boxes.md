# R39 · Complete prime arrays for both signs on the same first axis

This paper consequence of [R37, folded rows](../../round37/repository/folded-rows.md) and elementary counting concerns actual primes, with neither an unproved sign estimate nor a parity model. The two signs need **not** work at a common full input. The arities are not prescribed. In particular this does not prove twins.

## 1. Quantifiers

Put \(L=\log X,\ \ell=\log L,\ k=\lfloor\sqrt{.13 L/\ell}\rfloor,\ R=\lceil X^{.03}\rceil\).
For every fixed \(J>0\) and all sufficiently large X, the following holds for all odd \(D<d\le2D,\ d\le X^{.04}\), except \(O_J(D/L^J)\) values in each such dyad \(D\ge1/2\). This includes \(d=1\) and every odd d up to any fixed power of L, by choosing J. Write \(Y=X/d\).

There are more than \(.0013 L\) distinct dyads \(P<p\le 2P\), \(P=2^j\), each with this property:

* For every integer \(1\le M\le X^{.1}\) one can choose **the same k distinct primes** \(p_i\) in that dyad and in \((Y^{.18},Y^{.181}]\) for both signs \(h=2,-2\). For each sign one of the following arrays consists entirely of primes:
\[
       dp_i r_{h,j}+h\quad(1\le i\le k,\ 1\le j\le R),
 \qquad\text{or}\qquad
       dp_i q_{h,a}r_{h,j}+h\quad(1\le i,a\le k,\ 1\le j\le R).
\]
* All products before adding h are in \((X,2X]\). All displayed variable factors are primes \(>Y^{.18}\). The coordinate pools p and all used q and r are disjoint, with distinct elements in each coordinate. The output primes of the two arrays together are distinct. No disjointness across different dyads is asserted.
* Within each coordinate the chosen primes are congruent modulo M, in a class not prescribed in advance. More generally, one can require each coordinate to lie in one cell of any partition into at most \(X^{.1}\) cells, separately specified by coordinate. Arrays may depend on these partitions. The arity pattern can be fixed before specifying them; one pattern occurs on at least a quarter of the displayed dyads.

## 2. A joint supply before choosing the arities

Let \(e=dp\). The maps \((d,p)\mapsto e\) are injective on our domain, since \(p>X^{.1728}>d\); also \(e\le X^{.21376}\). Apply R37 at \(\beta=.25,\ s=.22,\ c=.0281\), simultaneously for both signs. As in [prime-extensions §2](../lead/prime-extensions.md), the exceptional e have total reciprocal mass \(O_K(L^{1-K})\) for every fixed K. Then
\[
 \sum_{D<d\le2D}\ \sum_{p:\,dp\ {\rm exceptional}}\frac1p
 \ll_K D L^{1-K}
\]
with the restrictions above. Take \(K>J+2\) and discard all d losing more than \(1/L\). For each remaining d the good p have reciprocal sum \(>.0055\) by Mertens since \(\log(181/180)>.00554\). There are at most \(.0015L\) intersecting dyads for large X; each has reciprocal sum \(\le4.02/L\) by PNT, since \(\log 2/.1728<4.02\). Hence more than \(.0013L\) dyads have good reciprocal sum \(>.1/L\), as \((.0055-.0015\cdot.1)/4.02>.0013\).

Fix such a dyad and put \(U=Y/P\). There are \(>P/(10L)\) good p. For each p and each sign the R37 count supplies \(\gg U/L^2\) quotients \(m_h\in(U/2,2U]\), each prime or semiprime, satisfying \(X<dpm_h\le2X\), \(dpm_h+h\) prime. Each quotient factor exceeds \((Y/p)^{.22}\ge Y^{.18018}\). Take the Cartesian product of the two lists for this p. Pairs involving a square, sharing p with either quotient, or sharing a prime between quotients cost
\[
 O(U^{3/2}+U^2/Y^{.18})=o(U^2/L^4)
\]
by counting multiples and summing \(O((U/t)^2)\) over \(t>Y^{.18}\) up to \(2U\). Thus \(\gg PU^2/L^5\) tuples \((p,m_+,m_-)\) remain. In a fixed positive fraction of these the two arities are fixed. Write a prime quotient as r and a semiprime as \(q r,\ q<r\). If j of the two quotients are semiprimes, pigeonhole the j dyads \(Q<q\le2Q\) jointly. This gives
\[
                         \gg PU^2/L^{5+j}
\]
tuples. The axis scales T are P, and U on a prime side or \(Q,U/Q\) on a semiprime side. Their product is \(PU^2\); the ranges are within fixed factors of these scales. Every T is \(\gg X^{.1728}\), and each final r scale is \(\gg X^{.39312}\), since \(U\ge Y^{.819}\) and \(Q\le\sqrt{2U}\).

## 3. Keeping arbitrary cells

Independently color primes uniformly with \(3+j\) colors. Demand a specific different color on each axis. Each tuple uses distinct entries and survives with a fixed positive probability, so some coloring retains the displayed order of magnitude. This ensures disjoint pools even between tuples. Each ambient prime axis has size \(O(T/L)\) by PNT. Given the partitions, discard cells on any axis having fewer than \(T/(X^{.1}L^5)\) elements of its pool. Counting through the other axes bounds this loss by \(O(PU^2/L^{7+j})\). Consequently some profile of surviving cells has tuple density
\[
                            \delta\ge c_0 L^{-2}
\]
for an absolute \(c_0>0\), by averaging against the products of the cell sizes. All chosen cell sizes are at least \(X^{.0728-o(1)}\), those for r at least \(X^{.29312-o(1)}\).

## 4. Two applications of convexity, not one per sign in succession

In a bipartite relation of density \(\eta\), left size n, \(n\eta\ge2k\), some k distinct left vertices share at least the fraction \((\eta/2)^k\) of the right set. Indeed sum \(\binom{\deg}{k}\) over the right set, use discrete convexity at \(\lfloor n\eta\rfloor\), and divide by \(\binom nk\).

Apply this first to p versus the **joint tuple** of all remaining axes. These k common p have a joint neighbor set of density at least \(\eta'=(\delta/2)^k\). Project this set separately onto each sign. Each projection has density at least \(\eta'\) in its own ambient axes, because the fiber over any point has size at most the full opposite product. Each projected point works with all k first vertices on its own sign. A prime side now has far more than R choices. On a semiprime side use the lemma once more from q to r, permissible since \(n_q\eta'\ge X^{.0728-o(1)}\). The common r count is at least
\[
 n_r(\eta'/2)^k\ \ge\
 X^{.29312-o(1)}\exp(-2k^2\ell-O(k^2+k))
 \ \ge\ X^{.03312-o(1)}>R .
\]
This yields the two complete arrays. Their entries within one sign are distinct by unique factorization and the disjoint pools. Opposite-sign equality would imply \(d\mid4\), hence \(d=1\); then some \(n,n+2,n+4\) would all have no factor 3, impossible. No equality of the inputs, and no simultaneous dual primality at a fixed input, is needed.

[paired_boxes.py](paired_boxes.py) checks the fixed exponent and logarithm margins by rational arithmetic; it does not check the underlying sieve estimates.
