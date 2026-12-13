# R24c · Both signs at and above the H scale on the same one-window population

This sharpens [R24b](one-window-two-parities.md) by inspecting which axis actually needs the long sifting cutoff in [R24a](shift-two-coefficient.md). Same paper inputs and same shift, not an independent verification of the cited preprints. The population with \(b=1\) is still outside the precise estimate.

## 1. A shorter auxiliary sieve

Keep \(Z_*=\exp(L^{1-\kappa})\) in the upstream determinant argument. In the replacement quotient \(U_k(v)\) only, use the shorter cutoff
\[
                w_*=\exp((\log L)^2),\qquad
       V_*=\prod_{\ell\le w_*}(1-1/\ell).
\]
In particular **do not** shorten the required sifting of the second axis, the genuine labeled prime p. In [Hughes v1 §8](https://arxiv.org/html/2612.15815v1#S8), the endpoint identity through (8.4), lines 854–860, permits the first axis to have factors from the chosen bands. The proof of primitivity in 861–863 needs only the second axis sifted through \(Z_*\): a common prime divisor of \(Dbm\) and s in the **source notation** must exceed \(Z_*\), cannot divide \(Db\), and then divides the small nonzero determinant. The other position is identical. Zero determinant is treated by an absolute divisor bound there. No such roughness of m is used in the determinant moment. In 933–935 the only unit property needed for the simplified first-axis proof is that both its support and its conjugate are coprime to \(q\ll L^{A_0}\), automatic here. In 960–963 the special Möbius estimate was already **replaced** by the centered interval estimate of R24a (1). Every R24a check of that estimate survives: \(w_*\) exceeds each fixed log power, \(1/V_*\ll(\log L)^2\), and the surviving divisors in the absolute Bonferroni estimate are only \(\exp(O((\log L)^3))\). Thus R24a (2) applies to these shortened **first** axes by that same proof, not by a new statement attributed to Hughes.

In R24b put \(P_2=\sqrt X\exp(-\sqrt L)\). Since \(\theta<1/2\), the analogue of its (2) now has upper bound \(\sqrt{X/b}\exp(-\tfrac12\sqrt L)\) throughout \(b\le B_*=\exp(Y(\log L)^2)\). The preliminary two-root proxy cost in R24b §3 uses w* rather than \(Z_*\), with the corresponding reciprocal normalization \(1/(LV_*)\). The relative profile replacement cost is now \(O((\log L)^2/L)\). The omitted balanced F strip in §2 costs \(O(HM/\sqrt L)=o(H)\). The ordinary factor count in §5 has relative error \(O((1+\log B_*)/L)=o(L^{-1/2})\), and the product normalization error is \(O(1/w_*+L/z)\). In particular on the full population (1) of R24b holds with \(M/\sqrt L\) replacing \(M L^{-\kappa/2}\), uniformly even when \(M\ge1\) stays bounded. Fixed C and implied constants do not depend on M.

## 2. A tail with a smaller-than-H error

Take \(M\to\infty\) and \(1\ll R\to\infty,\ R\le2\log M/\log\log M\). Let \(A_R=\sum_{b>y^R}1/b\) over window-supported b. For each \(j,k=1,2,3,\ \epsilon=0,1\), put
\[
 S_{jk}^\epsilon(R)=
 \sum_{\substack{X<m\le2X\\ b>y^R}} W_j(m)\lambda(m)^\epsilon Y_k(m+\nu).
\]
Here b always denotes the actual window part of m. Then
\[
                 S_{jk}^\epsilon(R)=1_{\epsilon=0}\, c_jc_k H A_R
           +O\left(H(1+\log M)^C e^{-R\log R+O(R)}\right).                 \tag{1}
\]
The prime case is [R23 upper tail](../../round23/correlation/upper-tail.md). We detail the two adjustments to R24b for the other two cases.

* The cutoff on b is one more interval per h, handled by Perron on \(m=at\) after choosing the heavy color. The \(\xi(a)\) factor changes by a product of one-bounded complex prime weights. Neither this Mellin parameter nor its cofactor term enters the long-axis criterion. The independent product cutoff \(vp-\nu\) is as in R24a. On light lists sum over fixed b instead. For the true endpoint upper-sieve h and \(bh+\nu\), both rough through \(X^{.01}\), with the latter automatic as a result of \(Y_k\); this costs \(O(X/(bL^2))\) per b by R23. For each proxy label p first write \(v=v_0+bu\) with \(p v_0\equiv\nu\pmod b\), so \(h=p u+(p v_0-\nu)/b\). Upper-sieve h through \(X^{.01}\), v through \(w_*\), on length \(X/(pb)\gg X^{.5-o(1)}\). The two roots are distinct at odd primes not dividing bp by the determinant \(\pm2\). The prime p is above the sieve range, all primes in b exceed \(w_*\), and at 2 the two oddness conditions coincide. This costs \(O(X/(pbL\log w_*))\) before the factor \(O(\log w_*/L)\). A Selberg square at level \(X^{.10}\) suffices. After summing the bounded p-harmonic mass, (3) of R23 upper tail on each light list proves the error in (1).
* For the missed balanced F strip use the same two forms but with both cutoffs \(X^{.01}\); the loss from primes dividing b is \(1+O(L/z)\) since none makes the v-form identically zero. Its total cost is \(O(H A_R/\sqrt L)\). In the proxy evaluation retain b unchanged until the very last sum. All relative errors just listed in §1 are \(O(L^{-1/2})\) or smaller; in particular they cost \(O(H A_R/\sqrt L)\) by (2) of R23 upper tail. The BV and coefficient errors save sufficiently many powers of L; \(e^{-R\log R}\ge L^{-2}\) eventually here. On the unsigned side one uses the actual \(A_R\), not an asymptotic estimate. On the signed side the interval result of R23 outer matching §4 at \(d=1\), together with R23 upper tail §3, gives \(\left|\sum_{b>y^R}\lambda(b)/b\right|\ll e^{-R\log R+O(R)}\). The fixed-b upper estimates also cover the discarded repeated-prime cases by the earlier global power saving. This proves (1).

For example \(R=\sqrt{\log M}\) gives \(A_R=M^{1-o(1)}\) and absolute error \(o(H)\). All nine products of the three outer classes and three actual opposite classes are covered.

## 3. A calibrated comparison of the same magnitude as the core

For **any fixed \(\omega>0\)** take \(R=R(X)\) such that \(A_R=\omega+O(1/z)\). Such a choice exists: by R23 upper tail (2) the choices \(R=(1\pm\delta)\log M/\log\log M\), for any fixed \(0<\delta<1\), bracket \(\omega\) for large X. The jump at any value of R is the reciprocal of a single integer b, hence at most \(1/z\). The first crossing therefore gives \(R=(1+o(1))\log M/\log\log M\). It follows from (1) that
\[
         S_{jk}^\epsilon(R)=1_{\epsilon=0}\omega c_j c_k H
                    + O\big(H M^{-1+o(1)}\big).                          \tag{2}
\]
This is a disjoint population of **comparable measure**, not a proof that its law transfers to unmarked pairs. To make the distinction precise, form the union of \(b=1\) and \(b>y^R\). On the latter the total number of edges is \(\omega c^2 H+o(H)\), with \(c=c_1+c_2+c_3\), the equal-parity fraction tends to \(1/2\), and the odd-endpoint fraction tends to \(\beta=1/2-(c_2-1-c_3)/(4c)\). Its contribution to the **unnormalized** equality statistic \(\sum\lambda(m)\lambda(m+\nu)\) is \(o(H)\). Thus the equality statistic on the union equals that on \(b=1\) up to \(o(H)\), while the sum of the two endpoint signs changes by \(\omega c(c_2-1-c_3)H+o(H)\). This gives exact corrections, not a reason to erase the original summand.

There is also a fixed-width version. By §1, for any sufficiently large **fixed** \(M_0\), setting \(y=z^{M_0}\) in range makes the two fractions on the entire one-window sample arbitrarily close in limsup distance to \(1/2,\beta\) as \(M_0\) is increased, since \((1+\log M_0)^C/M_0\to0\). In particular both exceed .496 for every sufficiently large fixed choice. By [R24 lead](../lead/rough-pairs.md), the original \(b=1\) edges then have a positive proportion \(\gg 1/M_0\) not tending to zero with X. This existence statement does not give a small or explicit permissible \(M_0\), and gives neither .496 threshold on the original edges alone.
