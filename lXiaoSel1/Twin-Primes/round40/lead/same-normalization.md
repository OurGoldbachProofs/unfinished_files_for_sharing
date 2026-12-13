# R40 · Compare the same cumulative rough-Chen statistic, not two different cutoffs

Reference only: Marshall Ratliff, [Rough Chen pairs with exponent 0.300816, v4](https://zenodo.org/records/24441524/files/rough_chen.pdf), 21 November 2026, pp. 1–2, Theorem 1.1. The [record](https://zenodo.org/records/24441524) ([metadata](https://zenodo.org/api/records/24441524), field metadata.notes) contains an author's correction explicitly withdrawing two earlier stronger claims. This note is a comparison against one preprint, not a priority search or an independent verification of its proof. The local v4 copy has MD5 804542be15dfdd754112824404ea1c3a.

Write \(R_\alpha(x)\) for the number of primes \(5\le p\le x\) for which \(\Omega(p-2)\le2\) and \(P^-(p-2)>(p-2)^\alpha\). Divide by \(2C_2 x/(\log x)^2\), with \(C_2=\prod_{\ell>2}(1-(\ell-1)^{-2})\) over primes. Here are lower bounds on the liminf:

| α | v4, Thm 1.1 | R38 manuscript, rounded down |
|---:|---:|---:|
| .296 | .0766 | .09385 |
| .300 | .0129 | .03136 |
| .3008 | .00025 | .01892 |
| .300816 | .000002 | .01867 |
| .302 | no comparison from that theorem | .000297 |

For the right column, [R38](../../round38/lead/rough-302.md) uses \(X<n\le2X\), \(p=n+2\), and \(P^-(n)>X^\alpha\). A failure of \(P^-(n)>n^\alpha\) on this sample forces a semiprime with least prime \(t\in(X^\alpha,(2X)^\alpha]\). Its reciprocal mass is \(O(1/\log X)\) by PNT. By [R38b §2](../../round38/repository/dense-core.md) on this selected side, the number with \(n+2\) prime is \(o(H)\); the other prime is \(>\sqrt X\) for large X. Thus the same lower coefficient works on the dyad with the pointwise cutoff. Sum on the first J disjoint dyads below \(x-2\) for any fixed J; their normalized lengths tend to \(1-2^{-J}\). Then let J tend to infinity.

All five prices use the same certified terms from R38; the last subtraction in that proof applies throughout \(.279<\alpha\le.302\). To replay from the R38 lead directory:

    py -3 -B -c "from rough_302 import *; pairs=[('.296','.09385'),('.300','.03136'),('.3008','.01892'),('.300816','.01867'),('.302','.000297')]; assert all(quote(F('.279'),F(x))>F(y) for x,y in pairs)"

These are internal deductions, not certified records or counts of twin primes.
