# R70c · A strict lower-side jump at a one-half deficit

**Status and scope.** Supplement to [threshold](../lead/threshold.md). The final claim on actual primes uses [R68 (3)](../../round68/lead/extremal.md), including the project's modified Hughes register argument; this is not a theorem quoted from the printed Hughes paper. The extremizing subsets for the truncated model below require no such modification. No Lean verification or priority claim.

Use all notation of R68 with \(k=10,\ c=10^{-5},\ A=.3\), i.e. \(b=.3\) for arbitrary integers and \(b=1.3\) for sets of primes. Let \(h\in\{-1,1\}\) be fixed. Then
\[
 \liminf_{Y\to\infty}\lambda\,\sup_S\Pr_d(F_h(d,S)\le1/2)
 \ \ge\ \log 54000+\log1000\,(1-5^{-1/48})
 \ >\ 11.12\ >\ \log60001 .                                       \tag{1}
\]
The last logarithm is the neighboring constant from the side of deficits **greater** than \(1/2\). For numerical slack one may check
\(10.8967<\log54000<10.8968,\ 6.9077<\log1000,\ 1.6094<\log5,\ \log60001<11.003\)
by reducing to \(\log2\) and arguments in [1,2] and taking 20 terms of
\(2\sum_{j\ge0}((x-1)/(x+1))^{2j+1}/(2j+1)\), with geometric upper tail. Use \(1-e^{-v}\ge v-v^2/2\) at \(v=1.6094/48\).
This disproves extending that neighboring formula to the boundary in general; it does not determine the optimal boundary value.

## 1. Preparing one common set S

Write \(L=\log Y,\ \ell=\log L,\ \lambda=\log\ell,\ z=c\ell\).
Let \(m=\lfloor\lambda/48\rfloor,\ J=6m\); take Y sufficiently large that \(m\ge2\). Use J equal-size labels divided into a strong group of \(3m+1\) and a weak group of \(3m-1\). Each label will stand for a separate progression of q. At one auxiliary prime \(J<p_*<2J\) below z choose distinct nonzero residues for the labels. At the subsequent primes assign **nonzero** residues as follows, using a different residue for every indicated group at a given prime.

1. \(z<p\le .01\ell\). Assign a single class for the entire strong group and a second for the entire weak group.
2. \(.01\ell<p\le .05\ell\). Put the weak group and two fixed strong labels into one class of size \(3m+1\). Partition the remaining \(3m-1\) strong labels into \(m-1\) triples and a pair; assign a separate class to each. These tiny classes will let a second event complete a deficit.
3. \(.05\ell<p\le .54\ell\). Assign one class to \(3m+1\) labels; rotate this group one position round the J labels at successive primes. The other labels have no obligation at this prime.

At every step there are enough nonzero classes. Each label's progression has modulus \(M\) with
\[
 \log M=(.05-c+(.54-.05)/2+o(1))\ell=(.295-c+o(1))\ell.
\]
Indeed the last segment imposes exactly \(3m+1\) obligations in each period of J primes. There are \(O(\ell/\lambda)\) primes there, with \(\log p=\lambda+O(1)\), and the incomplete period costs \(O(J\lambda)=o(\ell)\). The auxiliary prime is negligible. In each progression take the first \(\lceil Y/(J L^b)\rceil\) terms in \((Y,2Y]\) of the desired kind (integers, respectively primes). These exist by elementary counting or Siegel–Walfisz, since the moduli are \(<L^{.298}\) eventually and the progressions are reduced. The disjoint union S has at least \(Y/L^b\) elements.

## 2. Paying for the unassigned primes

In the model \(M_h(d,S)\) of R68, all primes \(z<p\le .54\ell\) have total normalization
\[
                       B=1+(\log 54000+o(1))/\lambda,                \tag{2}
\]
by PNT and partial summation. On this part retain just the forced zero classes, bounding the other indicators by one. On the tail \(.54\ell<p\le w=L^{B_0}\), the normalized product averaged over each selected label is **at most** \(1+o(1/\lambda)\), uniformly in d and the label.

Here is a verification of this last assertion. For each label the actual selection is its progression intersected with a prefix interval and, in the prime case, primality. The residue forbidden by each tail prime is a single nonzero class since d has prime factors above w. In the independent model its probability is \(1/p\) for integers and \(1/(p-1)\) for primes. Thus the normalized survival factor is 1 for integers, and \(1-1/(p-1)^2\le1\) for primes. To transfer the product estimate, truncate with consecutive Bonferroni orders around \(100\ell\). The unweighted sum of the probabilities is \(O(\log\ell)\), so the independent gap, even times the normalization \(O(\ell)\), is \(O(L^{-10})\). Integer rounding or the maximal-residue classical Bombieri–Vinogradov bound for primes at the two endpoints gives errors smaller than this, after choosing sufficient precision. In detail each squarefree tail product v has just one combined class modulo \(Mv\), distinct moduli within one label; \(Mv\le\exp(O(\ell^2))\). All are reduced when needed. The main term at modulus Mv relative to the main term at M is \(1/v\) or \(1/\varphi(v)\). The original count differs from its main term to arbitrary log precision as well. The exact endpoints depend only on the chosen label and Y, so the theorem applies at each of them; the cost of dividing by the selected size is \(O(J L^b/Y)\). No union over d is taken inside the discrepancy bound since it is maximal over classes. These estimates prove the desired uniform upper bound.

Consequently if at least \(3m+1\) different labels have a hit forbidden at a low prime throughout their progression, then
\[
 M_h(d,S)\le(1/2-1/J)B(1+o(1/\lambda))
                  \le 1/2-2/\lambda                               \tag{3}
\]
eventually, since \(\lambda/J\to8\) and \(\log54000/2<5.45\). The phrase “forbidden” means that **no** q in that label can give a prime for that d.

## 3. The extra event

For a class a assigned at p let its event be \(d\equiv-h/(Wa)\pmod p\). If it occurs this entire class is forbidden. The d residues at all these low primes are uniform independent units to TV error \(o(1/\lambda)\) by the R68 §4 Siegel–Walfisz comparison: their combined modulus is \(L^{.54-c+o(1)}\). Each specified class has probability \(1/(p-1)\) in that comparison; different classes at one p give disjoint events.

The event that at least one class of size \(3m+1\) is forbidden, in any of the three segments, has probability \((\log54000+o(1))/\lambda\). Additionally take the intersection of

* a weak-class event in the first segment, of probability \((\log1000+o(1))/\lambda\);
* at least one triple event in the second segment.

The two parts are independent in the unit model. The sum of the probabilities of the triple events over primes is
\[
     (m-1)\sum_{.01\ell<p\le .05\ell}\frac1{p-1}\to\frac{\log5}{48}.
\]
The maximum per prime tends to zero, so the second probability tends to \(1-5^{-1/48}\). A weak class and any such triple cover \(3m+2\) labels, since all triples are strong. Overlap with a class of size \(3m+1\) being forbidden costs \(O(1/\lambda^2)\) by considering only the weak and the size-\((3m+1)\) events (disjoint at the same prime). Thus (3) holds with the lower probability asserted in (1). Finally (3) of R68 and Markov transfer the model inequality to the asserted bound on \(F_h\) with error \(O(\lambda L^{-\nu})=o(1/\lambda)\).

In particular, a lower-bound argument using only one large class per prime misses a constant contribution at this boundary. It is the *joint* occurrence of a class just below one-half and a tiny additional disjoint class that contributes to (1).
