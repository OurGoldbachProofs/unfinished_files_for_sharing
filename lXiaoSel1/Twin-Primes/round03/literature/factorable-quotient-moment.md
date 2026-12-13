# R3 / literature: a paid mean square for a family of quotient tests

**Status:** paper derivation for nonauthor review. This is a bound with **actual prime slopes** and **actual shifted von Mangoldt values**. The price is a restricted divisor-polynomial test on the *quotient*. It does not establish the prime-quotient or rough-semiprime-quotient test. No novelty, computability or formal verification claim.

## Statement and scaling

Let \(L=\log X\), \(0<\rho<1/2\) fixed, \(q\) prime in \(\mathcal Q\subset (Q,2Q]\), \(Q\ge X^\rho\). Choose \(k=2\) or \(3\), respectively \(\theta_2=4/7,\ \theta_3=5/8\), with \(\epsilon>0\) fixed small,
\[
 (2Q)^k\le D\le X^{\theta_k-\epsilon},\qquad R=D/(2Q).
\]
For every split \(R=R_1\cdots R_k\), \(R_i\ge1\), suppose a **single** complex sequence \(b\) can be written as \(b_1*\cdots*b_k\) (Dirichlet convolution), with \(|b_i|\le1\) and support \(\le R_i\). In particular \(|b|\le 1\) by an extreme split. Put
\[
 B(h)=\sum_{d\mid h}b(d),\quad
 W_w(n)=\prod_{\ell\le w,\ \ell\ {\rm prime}}\frac{\ell}{\ell-1}1_{\ell\nmid n},\quad
 E_q(w)=\sum_{X<qh\le2X} B(h)(\Lambda-W_w)(qh+2).
\]
We call this \(W_w\) the local model (\(\Lambda_w\) elsewhere), **not** the primorial. For \(2\le w\le \exp(L^{1/3})\), define the deterministic missing Euler terms
\[
 \Delta_q(w)=\sum_{\substack{d\le R\\d\ {\rm odd}}}
 b(d)\frac{X}{qd}\left[\frac{qd}{\varphi(qd)}
   -\prod_{\substack{\ell\mid qd\\\ell\le w}}\left(1-\frac1\ell\right)^{-1}\right],
\]
where all products over \(\ell\) are over primes, regardless of their multiplicity. Then for every fixed \(A>0\)
\[
 \sum_{q\in\mathcal Q}|E_q(w)-\Delta_q(w)|
       \ll_{A,\epsilon,\rho} X L^{-A},\qquad
 \sum_{q\in\mathcal Q}|E_q(w)-\Delta_q(w)|^2
       \ll_{A,\epsilon,\rho} \frac{X^2}{Q L^A}. \tag{1}
\]
Uniformity is in the permitted parameters, the subset of slopes and the common \(b\). In particular the team's \(w=\exp(L^{1/3})\) permits removal of \(\Delta_q\) with arbitrary log savings. For fixed \(w=L^{10}\), the uncorrected squared sum is \(\ll X^2/(Q L^{16})\) by the elementary bound below (no arbitrary-\(A\) claim there). For a constant \(w\), the deterministic correction generally cannot be discarded.

For \(Q=X^{.175}\), the supremal level exponents **for these quotient divisor tests** are \(4/7-.175=.396428\ldots\) and \(5/8-.175=.45\), approached with fixed slack; the corresponding allowable slope exponents are \(u<2/7\) and \(u<5/24\). These numbers are not exponents of a theorem for \(h\) prime.

## Proof

1. **Capacity and choice of signs.** Give each slope any weight \(|a(q)|\le1\), zero elsewhere. The sequence \(\lambda=a*b\), divided by \(C_\rho=\lceil1/\rho\rceil+1\), is \(k\)-fold well-factorable at level \(D\). Indeed for an arbitrary split \(D=T_1\cdots T_k\), put \(a\) in a slot \(j\) with \(T_j\ge D^{1/k}\ge 2Q\), splitting \(b\) at \(R_j=T_j/(2Q), R_i=T_i\) for \(i\ne j\). In the combined slot, \(|(a*b_j)(n)|\) is at most the number of distinct primes \(q\ge X^\rho\) dividing \(n\le D<X\), hence at most \(C_\rho\). Dividing that slot by \(C_\rho\) proves the assertion. Crucially, this is true for *every* split with the same total sequence, not only for its displayed factorization. No squarefree condition on \(qd\) is needed.

2. **True prime input.** For \(k=2\) use [BFI Thm. 10](https://doi.org/10.1007/BF02399204) in the prime-counting form [Lichtman Def. 2.1, Thm. 2.2, p. 5](https://arxiv.org/pdf/2109.02851#page=5); for \(k=3\) use [Pascadi v2, Def. 1.1 and Thm. 1.3(i)](https://arxiv.org/html/2505.00653v2#S1). These apply to the signed sum at fixed residue **+2**, over odd moduli \(r\), at level \(D\) with at least \(\epsilon/2\) slack uniformly at all \(y\in[X+2,2X+2]\). Their errors for \(\pi(y;r,2)-\pi(y)/\varphi(r)\) are \(O_{A,\epsilon,\rho}(X L^{-A})\) after summation against \(\lambda(r)\). Apply partial summation on this interval (increase the requested exponent), and use the classical PNT with arbitrary log savings for the full prime log mass, since \(\sum_{r\le D}|\lambda(r)|/\varphi(r)\ll_\rho L\). Proper prime powers cost \(O_\rho(X^{1/2+o(1)})\) with all fixed powers of \(L\) absorbed: for each power \(n\) only divisors of \(n-2\) contribute, their number at most \(X^{o(1)}\). Even moduli allow only powers of 2 and are covered by this error. Hence
\[
 \sum_{q\in\mathcal Q}a(q)\left[
 \sum_{X<qh\le2X}B(h)\Lambda(qh+2)
 -\sum_{\substack{d\le R\\d\ {\rm odd}}} b(d)\frac X{\varphi(qd)}\right]
  \ll_{A,\epsilon,\rho}X L^{-A}. \tag{2}
\]
Here expansion of \(B\) simply sets \(h=dm\); for \(r=qd\) the exact condition is \(X+2<n\le2X+2,\ n\equiv2\bmod r\). No extra condition on \(m\) survives. An exceptional real character is not silently assumed absent: the two quoted signed AP estimates are unconditional as stated; their possible ineffectivity is inherited here. In particular we have introduced neither a GRH claim nor an effective numerical start.

3. **Model with a moving modulus.** For odd \(r=qd\le D\), put \(m=h/d\). Every prime \(\ell\le w\) dividing \(r\) leaves \(rm+2\) nonzero modulo \(\ell\); each remaining prime excludes exactly one class. Truncating inclusion-exclusion at consecutive even and odd orders \(2J,2J+1\), \(J=\lceil C_A\log L\rceil\), the count for a product \(e\) of excluded primes is \(X/(re)+O(1)\) by CRT. The number of such terms is \(\le 2w^{2J+1}=X^{o(1)}\) uniformly. The two truncated main products differ by at most \((\sum_{\ell\le w}1/\ell)^{2J+1}/(2J+1)!\), where the sum is \(O(1+\log L)\) by Mertens. Taking \(C_A\) sufficiently large absorbs the factor \(\prod_{\ell\le w}(1-1/\ell)^{-1}\ll\log(2w)\) and any requested log power. Consequently
\[
 \sum_{X<rm\le2X} W_w(rm+2)
 =\frac Xr\prod_{\substack{\ell\mid r\\\ell\le w}}(1-1/\ell)^{-1}
  +O_A\big((X/r)L^{-A}+X^{o(1)}\big).
\]
For even \(r\) the model vanishes identically. Summing over \(d\) costs at most \(O_A((X/Q)L^{1-A}+R X^{o(1)})\) per slope. The second term has a fixed power saving versus \(X/Q\) since \(D\le X^{5/8}\). Thus (2) also bounds \(\sum_q a(q)(E_q-\Delta_q)\) after adjusting \(A\).

4. **From signs to squares.** Now set \(a(q)=\overline{E_q-\Delta_q}/|E_q-\Delta_q|\) for a nonzero row and zero otherwise. This is permitted by step 1 and proves the first bound of (1). For every row, \(\sum_{X<qh\le2X}|B(h)|\le\sum_{d\le R}(X/(qd)+1)\ll (X/Q)L\). Both \(\Lambda\) and \(W_w\) are \(O(L)\), and the absolute deterministic terms are \(\ll(X/Q)L^2\) by \(r/\varphi(r)\ll L\). Thus
\[
 \sum|E_q-\Delta_q|^2
 \le\max_q|E_q-\Delta_q|\sum|E_q-\Delta_q|
 \ll \frac XQ L^2\frac{X}{L^{A+2}}.
\]
This is a consequence of the uniform signed *first* moment, not an invocation of a prime-quotient variance theorem.

5. **Truncation cost.** The bracket in \(\Delta_q\) is bounded by \((qd/\varphi(qd))\sum_{\ell\mid qd,\,\ell>w}1/\ell\) by the finite product inequality. With \(qd/\varphi(qd)\ll L\), the possible \(q\)-term is at most \(1/Q\); the other primes cost
\[
 \sum_{d\le R}\frac1d\sum_{\substack{\ell\mid d\\\ell>w}}\frac1\ell
 \le (1+\log R)\sum_{\ell>w}\ell^{-2}\ll L/w.
\]
Hence \(\max_q|\Delta_q|\ll(X/Q)L^2(1/Q+1/w)\), proving the advertised corollaries with at most \(2Q\) slopes. Even \(b\) supported on a fixed prime \(p_0>w\), \(b(p_0)=1\), is an admissible example for growing \(R\) (assign \(p_0\) to the largest slot). Then the omitted \(p_0\)-factor gives a nonvanishing fixed relative bias for constant \(w\). This illustrates why fixing the model and demanding arbitrary savings without the correction is unsafe.

## Consumption and boundary

The same statements hold for a fixed finite combination of admissible \(b\)'s, or polynomially many in \(L\) with polynomial total cost if one increases \(A\) before summation and keeps the deterministic corrections. There is no assertion for unrestricted \(q\)-dependent \(b\). At true quotient test size \(X/(Q L)\) one requires a square saving on the scale \(X^2/(Q L^3)\) per dyadic prime-slope block, not just \(X^2/(Q L)\). Equation (1) beats that scale **on the displayed class only**.

For clarity, the Möbius inverse of \(1_{\mathbb P}(h)\) under \(1*b\) has \(b(p)=1\) at every prime, so no fixed truncation at \(R\ll X/Q\) equals that function identically on all positive integers. This alone is not a no-go for a restricted dyadic approximation; the missing point is a sufficiently accurate approximation with controlled norm on the actual rows, including the rough-composite remainder. Even when \(R>\sqrt{X/Q}\), arbitrary sieve coefficients on \([1,R]\) need not satisfy the factorability of step 1. Neither the upper-only variant of Pascadi Thm. 1.3(ii), nor a distribution theorem for unweighted quotients, can simply be substituted.
