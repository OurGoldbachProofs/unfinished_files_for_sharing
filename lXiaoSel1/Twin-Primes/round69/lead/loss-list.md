# R69 · Multiple simultaneous empty rows and their Poisson scale

**Status.** Internal paper deduction, with the proof-level prime comparison of [R68 §§1–2](../../round68/lead/extremal.md) as input. It is not an assertion from the printed Hughes theorem. Only **fixed-order** independence of the auxiliary prime coordinates is needed below, even where the number of forms grows.

## 1. Results

Keep \(Y,L=\log Y,\ \ell=\log L,\ \lambda=\log\ell,\ z=c\ell,\ W=\prod_{p\le z}p\), the k-factor product law d and the two classes of S in [R68](../../round68/lead/extremal.md). In particular \(k=6,8,10,\ b+c<E_k-2.002\), and S has at least \(Y/L^b\) members in \((Y,2Y]\). Put \(A=b\) for arbitrary integers, \(A=b-1\) when S must consist of primes, always \(A>0\). Set
\[
                          C=\log(1+A/c).
\]
Choose m different signed slopes \((a_i,h_i)\), \(1\le a_i\le z/4\) integers and \(h_i=\pm1\). The list may change with Y. Fix any nonnegative \(\delta_Y=o(1)\), including identically zero. Let
\[
 F_i(d,S)=\frac{L\varphi(W)}{W|S|}\#\{q\in S:a_iWdq+h_i\text{ prime}\},
 \qquad N=\#\{i:F_i\le\delta_Y\}.
\]
For **fixed** \(m\ge j\ge1\),
\[
 \boxed{\displaystyle
  \sup_S\Pr_d(N\ge j)\sim\binom mj(C/\lambda)^j .}                 \tag{1}
\]
In particular for the two neighbors \(-1,+1\) of \(Wdq\), the largest possible probability that **neither** sign is found anywhere on S has order \(\lambda^{-2}\), with leading constant \(C^2\). On the other hand just **one or more** missing has constant \(2C\) on scale \(\lambda^{-1}\).

When \(m/\lambda\to u\in(0,\infty)\), for each fixed \(j\ge1\),
\[
 \boxed{\displaystyle
  \sup_S \Pr_d(N\ge j)\ \longrightarrow\
                         \Pr(\mathrm{Pois}(uC)\ge j).}                \tag{2}
\]
The supremum is outside the probability. This is an extremal law, not a Poisson assertion for every S. A single sequence of prime or integer progressions as appropriate attains all the limiting tails, in fact convergence in total variation for (2). The different prime hits may use different q.

## 2. The low-prime approximation with a moving cutoff

Take an integer \(D>m+4\) in (1), or \(D=6\) in (2). Put \(V=\ell\lambda^D\). The truncated value \(\widetilde M_i\) is the mean over S of
\[
       \prod_{z<p\le V}
                  (1-1_{a_iWdq+h_i\equiv0\ (p)})/(1-1/p).
\]
Uniformly for our lists and tests and for each fixed \(\gamma>0\),
\[
     \Pr_d\left(|F_i-\widetilde M_i|>\gamma\right)
                          \ll_{\gamma,b,c,D}\lambda^{-D-1}.           \tag{3}
\]
Indeed [R68 (3)](../../round68/lead/extremal.md) still gives a power saving in L for the full model up to \(w=L^{B_0}\): replace Wq by \(a_iWq\) in the external support, gaining only \(L^{o(1)}\) in the density cost, and use that every prime factor of \(a_i\) already divides W. The common scale factor \(\varphi(W)/W\) is unchanged. For the full versus low second moment follow R68 §3. The Bonferroni/Bombieri–Vinogradov comparison is uniform up to w; the sizes of the moduli are still at most \(\exp(O(\ell^2))\). The normalizing factor for the low range is \(1+O_{c,D}(\log\lambda/\lambda)\) by partial summation. At \(p>V\) only divisors of \(qq'(q-q')\) have exceptional first-order cost when \(q\ne q'\); the diagonal costs \(O(\ell^2/|S|)\). With \(T=V\) and \(t=T\log T/(2a)\) as in the proof of R68 (5), the exponential moment there is bounded by
\[
          \exp\left(\frac{b\ell+O_a(1+\sqrt T\log T)}t\right)
                         =1+O_{a,b,D}(\lambda^{-D-1}).
\]
This proves (3) by the same second-moment subtraction, not by taking a limit for a fixed cutoff.

One further convention: **any fixed number** of distinct low primes have independent uniform d residues among units up to error \(O_{D,J,M}(L^{-M})\) in total variation, for any fixed number J and precision M. Freeze all but the last product factor, use Siegel–Walfisz at \(U=\exp(L^{1/4000})\), and remove repetitions. The combined modulus for J coordinates is at most \(V^J=L^{o(1)}\). This allows summing errors over all fixed-length prime lists from this range. We do not use Siegel–Walfisz on the product of the full growing exposure range.

## 3. The same budget for one or several tests

For a prime \(z<p\le V\) let \(a_p(E)\) denote the fraction of S lying in a set E of residues mod p. If a set \(\mathcal H\) of such primes each admits a choice of at most r residues of total mass \(\ge 1-\gamma\), where r is fixed, then
\[
  (1-\gamma)\sum_{p\in\mathcal H}\log p\le (A+o(1))\ell,
 \quad
 \limsup\lambda\sum_{p\in\mathcal H}\frac1{p-1}
              \le C_\gamma:=\log\left(1+\frac{A}{(1-\gamma)c}\right). \tag{4}
\]
The first assertion here means an asymptotic upper bound, with \(\gamma\in(0,1)\) fixed. Indeed the entropy of each coordinate is bounded by \(\log2+\log r+\gamma\log p\). The product M of these primes is at most \(\exp(O(V))=Y^{o(1)}\), with \(M/\varphi(M)=1+o(1)\). As in R68 §4, ordinary counting or Brun–Titchmarsh bounds each joint atom by \(O(L^A/M)\). In the comparison of these two entropy bounds absorb \((\log2+\log r)|\mathcal H|\) as \(O_r(1/\log z)\) times \(\sum_{\mathcal H}\log p\); one cannot use the number of primes up to V as \(o(\ell)\). The reciprocal bound follows by filling in increasing order from z.

## 4. Why simultaneous failures need different primes

First fix j distinct tests and demand that they all fail. All constants in this paragraph may depend on j. At each low prime p let
\[
 B_{p,i}(d)=\{q\in S : q\equiv-h_i/(a_iWd)\pmod p\},
        \qquad R_p=|S|^{-1}\sum_i |B_{p,i}(d)| .
\]
The j classes at a given p are different since \(0<|h_i a_l-h_l a_i|<p\) for \(i\ne l\); thus \(R_p\le1\). Its independent-coordinate expectation is at most \(j/(p-1)\). For the sum T of the \(R_p\), write \(E_a\) for the **ordered** sum of all a-fold products with distinct primes. Fixed-coordinate independence gives
\[
          \mathbb E_d E_{j+1}
              \ll_{j,c,D}(\log\lambda/\lambda)^{j+1}.                \tag{5}
\]

Fix small \(\gamma\in(0,1/(4j+4))\). By (3), except with probability \(O_\gamma(\lambda^{-D-1})\), joint failure means that for each test a fraction at most \(\gamma/(4j)\) of S survives the low holes. Thus \(T\ge j-\gamma/4\). Let \(\mathcal P\) consist of the j largest \(R_p\), breaking ties by increasing p. Since each summand is at most 1,
\[
 E_j\ge T(T-1)\cdots(T-j+1)\gg_j1,\qquad
 E_{j+1}\ge E_j\sum_{p\notin\mathcal P} R_p .
\]
These follow by summing over the next unused coordinate. Hence except for an additional \(o(\lambda^{-j})\) probability from (5), the last sum of \(R_p\) is at most \(\gamma/4\). At least \(1-\gamma/2\) of S then has **all j tests killed among these j primes**, by the union bound over the j survivors and all other hits. Each such q must give a bijection between primes and killed tests. In particular each chosen prime belongs to \(\mathcal H\) in (4), now defined to contain every prime with some j classes of mass at least \(1-\gamma\).

For each particular j-element set of primes, how many d-vectors of nonzero residues can achieve this? For a given q there are at most \(j!\): a bijection determines each d residue (no bijection is possible if q vanishes at a chosen prime). Average over q. At most \(j!/(1-\gamma/2)\) vectors can cover a fraction \(1-\gamma/2\). By the fixed-coordinate rule of §2 their total probability, summed over all j-sets, is at most
\[
       \frac1{1-\gamma/2}\left(\sum_{p\in\mathcal H}\frac1{p-1}\right)^j
                       +o(\lambda^{-j}).
\]
This bounds the joint failure of the specified j tests by \((C^j+o(1))\lambda^{-j}\) after sending \(\gamma\downarrow0\). A union bound gives the upper side of (1).

For (2) apply the **single-test** argument before summing over primes, with \(j=1\) in (3)–(5) and D=6. With probability \(1-O_\gamma(m(\log\lambda/\lambda)^2)=1-o(1)\), each failed test has a prime p whose corresponding single class has mass at least \(1-\gamma\). Use \(\mathcal H\) defined by this one-class condition; the class is unique. Ignore the class zero, since it cannot be a hole. Thus N is at most the number R of primes in \(\mathcal H\) whose d-coordinate puts **some** test at the heavy class. Each such prime pays probability \(m/(p-1)\) in the independent model and cannot pay for two tests. The sum of these probabilities has limsup at most \(u C_\gamma\) by (4), while their maximum tends to zero. Along any subsequence on which this sum converges to v, the falling factorial moments of R tend to \(v^a\) at each fixed order a: apply §2 to each distinct a-tuple and bound the independent diagonal by the maximum probability times a bounded sum for \(a\ge2\). By the factorial Bonferroni inequalities (equivalently, moment determinacy), R converges to \(\mathrm{Pois}(v)\). Applying this reasoning to a sequence of optimizing sets S, then sending \(\gamma\) to zero, proves the upper bound of (2).

## 5. One common family of sharp examples

As in [R68 §5](../../round68/lead/extremal.md), let S be the appropriate full progression of integers or primes \(q\equiv1\bmod M\), where M is the product of primes \(z<p\le(c+A-\xi)\ell\) for \(0<\xi<A\). For each such p there are exactly m distinct d residues that force the corresponding tests to fail outright. Put \(C'=\log(1+(A-\xi)/c)\).

For fixed m and j specified tests, sum over injective assignments of these tests to j primes dividing M. Each assignment has model probability \(\prod 1/(p-1)\), and their sum is \((C'/\lambda)^j(1+o(1))\): repeated primes cost \(O_j(\ell^{-1}\lambda^{1-j})\). Any two distinct assignments which can hold together involve at least \(j+1\) primes. The sum of the joint probabilities over such pairs is \(O_{m,j}(\lambda^{-j-1})\) by grouping on the number of distinct primes. This applies also to assignments for different j-subsets of the tests. All estimates survive §2. Taking the union gives the lower bound of (1) after \(\xi\downarrow0\).

For growing m as in (2), the number of primes dividing M which kill some test converges to \(\mathrm{Pois}(uC')\) by the same fixed factorial moments. The probability that any test is killed twice among these primes is at most
\[
           m\left(\sum_{p\mid M}\frac1{p-1}\right)^2+o(1)=o(1).
\]
These forced failures alone give the desired lower bound. A single sufficiently slowly decreasing choice of \(\xi\to0\) keeps the size constraint by the prime number theorem and Siegel–Walfisz, while moving \(C'\to C\). This gives the limiting tails simultaneously, hence total variation convergence by truncation.

In particular at the scale \(m\sim u\lambda\) the **smallest** probability of finding at least one genuine prime somewhere in S for every test tends to \(e^{-uC}\). Neither this nor the stronger fixed-m estimate gives hits at a common q.
