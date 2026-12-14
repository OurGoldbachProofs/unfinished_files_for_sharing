# R97-L6 · A moving rough diagonal with only BV for the centered marks

Alternative to [L4](three.md) and [L5](selberg.md), preserving the genuine marked structure of [R97e](../lead/pure.md) instead of replacing the marks by residue classes. This is a **different observable**. Fix either \(h=\pm2\) separately, \(L=\log X,\ X<n\le2X,\ n+h\) prime, normalize by \(H=\mathfrak S_2 X/L^2\). Use L4's \(B_X,F,D_2,u_i,b_i,v_p\). Choose any \(Y=Y_X\to\infty\) with \(c=(\log Y)/L\to0\), and put
\[
 k=\lceil\log(1/c)\rceil,\qquad D=\sqrt X \exp(-L^{1/4})Y^{-4k-7}.
\]
Thus \(D=X^{1/2-o(1)}\), with a reciprocal-prime edge of size \(o(1)\); this is not an implicit choice of an unspecified subsequence. For \(Y<p\le D\) prime take \({\cal R}_p=\{Y<r\le Y^2:r\ {\rm prime},\ r\ne p\}\), \(A_p=\sum_{r\in{\cal R}_p}1/(r-1)\) and \(\nu_p(n)=\sum_{r\in{\cal R}_p}1_{r\mid n}\). Define
\[
 M_i^{(Y)}(n)=\sum_{\substack{Y<p\le D,\ p\mid n\\p\ {\rm prime}}}
         b_i(v_p)D_2(\log_n p)(1-\nu_p(n)/A_p),\quad
 T_i^{(Y)}=[1_{P^-(n)>Y,\ \Omega(n)\ge3}(u_iF-M_i^{(Y)})].
\]
Then
\[
 B_X+T_0^{(Y)}=4+o(1),\qquad
 \liminf_X(B_X+T_1^{(Y)})\ge .87696365627962.                       \tag{1}
\]
The lower bounds still do not supply the strict reverse estimate. The indicator at the moving scale is part of the definition. Even if the same numerical tests appear on the right, switching between these different T's without a comparison is not justified by their definitions.

## 1. A common elementary bracket of short support

For the odd primes through Y take disjoint groups \(Y^{2^{-j-1}}<\ell\le Y^{2^{-j}}\), \(j\ge0\), omitting empty groups; there are \(O(1+\log\log Y)\). Let \(n_j\) count distinct primes in group j dividing n and \(K_j=k+j\). Write
\[
 U_j=\sum_{a=0}^{2K_j}(-1)^a\binom{n_j}{a},\quad E_j=\binom{n_j}{2K_j},
 \qquad U=\prod_j U_j,\qquad E=\sum_j E_j\prod_{m\ne j}U_m .
\]
By Bonferroni \(0\le U_j-1_{n_j=0}\le E_j\) and all upper factors are nonnegative. On odd integers,
\[
          U-E\le1_{P^-(n)>Y}\le U.                                \tag{2}
\]
Expand in squarefree divisors e supported through Y. Coefficients of U are bounded by one; those of E by the number of groups. Every exponent used is bounded by
\(\log_Y e\le \sum_{j\ge0}2(k+j)2^{-j}=4k+4\).

Take the random independent model in which odd \(\ell\le Y\) divide n with probability \(1/(\ell-1)\). By Mertens the sum of these probabilities in each group is absolutely bounded by some C, and hence each group's no-hit probability is bounded below by an absolute positive constant (all individual probabilities are at most \(1/2\)). The expectation of \(E_j\) is at most \(C^{2K_j}/(2K_j)!\). Put \(R_k=\sum_{j\ge0} C^{2(k+j)}/(2(k+j))!\). Independence, (2) and \(1+t\le e^t\) give
\[
 \mathbb E E\ll R_k\prod_{3\le\ell\le Y,\ \ell\ {\rm prime}}
        (1-1/(\ell-1))\ll R_k/\log Y .
\]
Indeed each \(\mathbb E U_j\) divided by its no-hit probability is at most \(1+O(C^{2K_j}/(2K_j)!)\). Uniformly as \(c\to0\), \(R_k=o(c^A)\) for every fixed A.

## 2. Subtract with the same moving cutoff

For each p compare
\([1_{p\mid n}1_{P^->Y}D_2(\log_n p)]\) to
\(\sum_{r\in{\cal R}_p}[1_{pr\mid n}1_{P^->Y}D_2(\log_n p)]/A_p\).
For fixed p the positive weight \(D_2(\log_n p)\) has supremum and total variation \(O(v_p)\) on the dyad. Use (2) on the two sides separately. In the prime model of BV, the common upper polynomial U has the **same** mean on both sides: each p,e term has main factor \(1/(\phi(e)(p-1))\), each p,r,e term adds \(1/(r-1)\), and the r sum is exactly \(A_p\). The excluded r=p is absent from both expressions. No information about individual e distributions beyond the BV sum is presumed. Repeated p,r in n do not create repeated labels. Mertens gives \(A_p=\log 2+o(1)\) uniformly.

The sum of absolute model discrepancies is thus bounded by the E price
\[
    \ll L\,\mathbb E E \sum_{p\le D}\frac{v_p}{p-1}\ll R_k/c=o(1).
\]
For the actual errors, \(pre\le D Y^{4k+6}\le\sqrt X\exp(-L^{1/4})\). The collapsed modulus determines e by the primes through Y and gives at most two assignments of the other primes. The coefficients cost only \(O(1+\log\log Y)\). The maximal version of [ordinary BV, Vaughan pp.1,3](https://personal.science.psu.edu/rcv4/Bombieri.pdf#page=3), with partial summation as in L4 §2, pays these errors in total by \(o(H)\) before normalization. This proof gives the absolute sum over p **after** the centered r average, in particular \([1_{P^->Y}M_i^{(Y)}]=o(1)\). It gives no such bound with absolute values taken on the individual r residues.

## 3. End effects, including the two-step limit

For any such Y, \([1_{P^-\le Y}|F|]=o(1)\). Indeed first fix the number of distinct primes up to K. For any fixed \(\epsilon>0\) eventually \(Y\le X^\epsilon\); use [LD12 §2 (5)](../../round89/long-divisors/riesz.md)'s true small-minimum bound on these fixed layers, then let \(\epsilon\downarrow0\). The one-prime-power exception is negligible and LD12 (1) gives a geometric tail as \(K\to\infty\). This is not an unproved moving-parameter version of a fixed-cell distribution theorem. Thus the signed prices on \(P^->Y\) agree with L4's uncut F and \(u_1 F\) prices up to \(o(1)\).

Every surviving semiprime with least p through D has precisely this one marked p; the cofactor exceeds \(Y^2\) and the centering factor equals one. The remaining semiprime edge including squares costs \(O(c(4k+7)+L^{-3/4})=o(1)\) by L4 §3. There is no prime term inside the marked sum. This proves (1) by L4's layer accounting. On [R97f's E](../lead/block.md), \(Y^2<X^{.02}\) and \(D>X^{.47}\) eventually, so its negative-region calculation likewise continues to give \(\liminf(B_X+T_{0,\mathrm{off}\ E}^{(Y)})>6.27489154\); there is no further addition of that same block.

Alternatively, for each sufficiently small **fixed** c use the same k and \(D=X^{1/2-(4k+7)c}\) without the exponential buffer. BV then has a fixed c margin. The centered upper discrepancy is \(O(R_k/c)\) after \(\limsup_X\); the top semiprime price is \(O(c(4k+7))\). The LD12 small-minimum cost tends to zero after \(\limsup_X\) followed by \(c\downarrow0\). Thus \(\lim_{c\downarrow0}\limsup_X|B_X+T_0^{(Y)}-4|=0\) and \(\liminf_{c\downarrow0}\liminf_X(B_X+T_1^{(Y)})\ge.87696365627962\). No uniform decay in X at a **single** fixed c is claimed.

[diagonal97.py](diagonal97.py) checks 56,000 exact integer bracketing tuples and 50 finite model cancellations, not an asymptotic assertion.
