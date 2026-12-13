# GR · Two rough surrogate labels agree asymptotically on all reflection sums but disagree at gap 2

**Working theorem (not about actual prime labels).** This answers the logarithmic-loss version of the question in §5. It only uses elementary and probabilistic inputs and [batch23 matching-model §§1–4](../batch23/matching-model.md); the optional comparison to true Λ there is not needed.

## 1. Simultaneous statements

Use \(L=\log X,\ l=\log L,\ h=\log l,\ z(X)=X^{\sqrt h/l}\) for X sufficiently large, \(I_X=(X,2X]\). Put
\[
 \mathfrak S(t)=2\prod_{p>2}\left(1-\frac1{(p-1)^2}\right)
 \prod_{\substack{p\mid t\\p>2}}\frac{p-1}{p-2}
\]
for nonzero even t, zero for odd t. Write \(s_*=\mathfrak S(2)\).

There are two **fixed infinite** sets \(A_i\) of positive integers with \(P^-(n)>z(n)\) on their support. Define \(F_i(n)=1_{A_i}(n)\log n,\ f_i=F_i1_{I_X},\ R_i=f_i*f_i\) with ordered integer convolution. They obey all the following, as X runs through the large integers:

* \(A_0\) has no two entries at distance 2; \(\sum f_1(n)f_1(n+2)\sim s_*X\). The sets differ at only \((2s_*+o(1))X/L^2\) points in \(I_X\).
* The two labels separately satisfy the progression and Gowers tests (1),(2) of batch23 with all the parameters there. Every fixed length admissible pattern of distinct affine forms without a constant ±2 gap has the same local law for both, even with moving coefficients as in §2. Label 1 also has that law when a pair differs identically by 2.
* In particular for every \(2X<s\le4X\) and fixed \(C>0\), writing \(T_X(s)=\#\{n:n,s-n\in I_X\}\),
\[
 R_i(s)=T_X(s)\mathfrak S(s)+O_C(X/L^C).                              \tag{1}
\]
This also holds with **all** summands \(1\le n<s\), main term \(s\mathfrak S(s)\) and error \(O_C(s/(\log s)^C)\) for every large s. No claim for true primes is made.
* Nevertheless
\[
 (2s_*^2+o(1))X^2\ \le\ \sum_s(R_0(s)-R_1(s))^2\ \ll\ X^2 L.            \tag{2}
\]
The common reflection estimates are much stronger in aggregate than just (1). The lower bound comes from [RG §4](finite-interfaces.md) with zero extension in a cyclic group longer than 6X. It is applicable also without equality of the two masses or of their energies.

## 2. A simultaneous affine-form estimate for the unconditioned law

Start at a sufficiently large power of two, setting earlier probabilities zero. For \(B\le n<2B\) with B a power of two set \(p_n=W_{z(2B)}(n)/\log n\) where \(W_y(n)=\prod_{\ell\le y}(1-1/\ell)^{-1}1_{\ell\nmid n}\) over primes. By Mertens these probabilities are ≤1/4 after increasing the start. All potential twins are the disjoint pairs \(6j-1,6j+1\) and both members belong to the same such dyad (a power of two is not divisible by 6). All other sites are zero. Take independent indicators of probabilities p for label 1. On each pair let p,r be its two probabilities. If its bits are 11, replace by 10 for label 0; if 00, replace by 01 with probability \(pr/((1-p)(1-r))\), otherwise leave alone. Use independent auxiliary coins. Each endpoint retains its marginal, and only the right endpoint changes, with probability 2pr. Distinct pair blocks are independent. Neither label requires independence across the two labels themselves.

Fix \(t\ge1,C,J\ge1,\ 0<\delta,\varepsilon<1\). On any integer subinterval I of \((X,2X]\) of length \(H\ge X^\delta\), use distinct primitive integral affine forms \(u_i(n)=a_i n+b_i,\ a_i\ne0,\ |a_i|,|b_i|\le X^J\), with all values between \(X^\delta\) and \(X^J\). Primitive means \((a_i,b_i)=1\). For \(d\le H^{1-\varepsilon}\) use any class \(c\bmod d\) with \((d,\prod_i u_i(c))=1\). For label 0 assume no two forms differ identically by ±2; otherwise its count is exactly zero. Then for each label k on every prefix I' of I, the unconditioned expected value of \(\sum_{n\in I',\,n=c(d)}\prod_i F_k(u_i(n))\) is
\[
 \frac{|I'|}{d}
 \prod_\ell(1-1/\ell)^{-t}
       \begin{cases}1&\ell\mid d,\\ 1-\nu_\ell/\ell&\ell\nmid d,\end{cases}
       +O(H/(d L^C)),                                                 \tag{3}
\]
where \(\nu_\ell\) counts the roots in the union modulo the prime \(\ell\). A zero factor is allowed: the corresponding prime is at most t and all tuples are then excluded. In particular one cannot prescribe the price of the triple \(n,n+2,n+4\) ignoring the prime 3.

Except at \(O_t(1)\) collisions of equal sites or (for label 0) dependent pair blocks, the expected product is the product of the W factors. Indeed any nonidentical equal or ±2 relation with unequal slopes singles out at most one n, and label 1 is independent across distinct sites. Errors \(O_{t,J}(L^t)\) suffice here. Split I' into \(O_{t,J}(L)\) consecutive pieces with dyad cutoffs fixed. Apply the block Bonferroni comparison of batch23 §3 with a ceiling \(z(4X^{J+1})\); probability per prime is ≤t/ℓ, primes dividing d have no effect, and the progression coordinate has invertible slope d at the others. Its squarefree moduli \(e\le X^{o(1)}\) and cost \(O(e)\) per monomial give total rounding cost \(X^{o(1)}\), negligible since \(H/d\ge X^{\delta\varepsilon}\). The block width can pay any fixed power of L including the \(O(L^t)\) normalizations.

To extend each piece to the full product, let \(Y=z(X^\delta)\). Above Y the local factors, even with only a subset of forms active, are \(1+O_t(\ell^{-2})\) except for primes dividing
\[
 d\prod_i a_i \prod_{i<j}(a_i b_j-a_j b_i).
\]
No determinant is zero by primitivity, distinctness and positivity. Exceptional factors are \(1+O_t(1/\ell)\), total error \(O_{t,J}(L/Y)\). Small-prime normalizations cost only a fixed power of L. This proves (3) uniformly. In particular the sum of the products \(p_n p_{n+2}\) over \(n,n+2\in I_X\) is \((s_*+o(1))X/L^2\); also \(\sum_{I_X}p_n\sim X/L\).

In the product probability space, the counts concentrate about these expectations: every block variable affects at most 2t summands as the forms are nonconstant, each \(O(L^t)\). The bounded differences inequality gives failure probability \(\le2\exp(-X^{\delta\varepsilon/2})\) at the permitted error for large X, using only \(O_t(H/d+1)\) blocks. The symmetric-difference count similarly concentrates at error \(o(X/L^2)\), e.g. \(X/L^3\), using independent pair blocks and a possible boundary loss of two points.

## 3. Maximal energy on adjacent dyads

For B a large power of two write \(U=[B,4B)\) and
\[
 Z_B=\sum_s\max_{I\subset U} \left|\sum_{n,m\in I,\ n+m=s} Y_{nm}\right|^2,\qquad
 Y_{nm}=F_0(n)F_0(m)-F_1(n)F_1(m).
\]
Here I ranges over **intervals**, independently for each s. We claim \(\mathbb E Z_B\ll B^2\log B\) in the unconditioned product space.

Treat zero sites outside the pair blocks as deterministic singletons. For fixed s, pairs n,m within one block necessarily have \(|n-m|\le2\), so their entire contribution to the squared norm, before combining with the rest, is \(O(B(\log B)^4)\). In all other ordered pairs the two blocks are independent, so \(\mathbb E Y_{nm}=0\). With \(t_n=\Pr(F_0(n)\ne F_1(n))\),
\[
 \mathbb E |Y_{nm}|^2\ll (\log B)^4(t_np_m+p_nt_m),
\]
by expanding the difference in its two factors and using independence across blocks.

For each s separately, the graph on the remaining n joining two terms if they use a common block has bounded degree: a block with two sites is used by at most four n. Greedily color by at most eight colors. Within each color the variables are independent. As n increases the condition \(n,s-n\in I\) selects a consecutive interval of the ordered terms, even after restricting to a color. Its maximum absolute partial sum is at most twice the maximum absolute prefix sum. Doob's squared maximal inequality and Cauchy over colors thus give
\[
 \mathbb E Z_B
 \ll B(\log B)^4+(\log B)^4
                 \left(\sum_{n\in U} t_n\right)\left(\sum_{m\in U}p_m\right)
 \ll B^2\log B .
\]
The last step uses §2. No independence among different sums s is imposed.

## 4. One realization, all estimates

It would not suffice to choose a new labeling for each X. Here is a way to impose the energy control everywhere without losing the exponentially concentrated events. In the product space write \(V_j\) for all pair observations and coins on \([2^j,2^{j+1})\). With an absolute sufficiently large constant K, the event \(Z_{2^j}>K4^j\log(2^j)\) has probability at most 1/16 and uses only \(V_j,V_{j+1}\). Call a value of \(V_j\) safe if under the original next-block distribution its conditional failure chance is at most 1/4. Its marginal probability of safety is at least 3/4. Start sufficiently late by sampling a safe block from its conditional law. At every step draw the next independent original block **conditioned** both on safety of this next value and on not failing the preceding two-block test. For any safe predecessor the permitted probability is at least 1/2.

This infinite sequential law gives the upper bound (2) simultaneously, since \(2^j\le X<2^{j+1}\) implies \(I_X\subset[2^j,2^{j+2})\) for integral X. On any r consecutive blocks its joint measure is at most \(2^r\) times the original one, by conditioning also on the past. All tests in (3) or the two-label discrepancy counts use \(O_{\delta,J}(\log X)\) consecutive blocks, and have only polynomially many parameter choices for fixed exponents. Thus their exponentially small original failure probabilities remain summable. The same applies to batch23's original Gowers concentration: a single block **pair** affects \(O_k(H^k)\) cubes in an interval of length H; with \(O(H)\) pairs and normalization of order \(H^{k+1}\), bounded differences give an exponentially small exception at any fixed inverse log threshold for the normalized cube moment. On the product law the termwise expectation is the deterministic product of marginal differences off the \(O_k(H^k)\) cubes with two sites equal or in the same pair. The deterministic estimate of batch23 §4 then applies. Taking a countable intersection for integer accuracies and t,J,D,k and rational positive lower bounds δ,ε suffices.

Finally (1) uses \(u_1(n)=n,\ u_2(n)=s-n\); for very short intersections take a prefix difference in a longer interval or just pay \(O(X^{1/2}L^2)\) when the length is below \(X^{1/2}\). For the full sums discard \(n\le s^{2/3}\) or \(s-n\le s^{2/3}\), and partition the rest into dyadic pieces (in n) of base \(X\gg s^{2/3}\); take δ=1/2 and J=2. The sum of all rounding and short-interval errors is negligible. The main factor \( \mathfrak S(s)\ll \log s\) by Mertens. The same application with \(u_2(n)=n+2\) to label 1 yields the stated pair count. Since a single changed site can remove at most one pair, any such model needs \(\ge (s_*+o(1)) X/L^2\) changes, regardless of the construction.

## 5. Open question GR

Use only this self-contained subproblem: two infinite sets of positive integers, without a gap 2 in the first set, with \(P^-(n)>z(n)\) on sufficiently large entries of both. Require (1) uniformly for both at every fixed C, the stated gap-2 asymptotic in the second and \(O(X/L^2)\) symmetric difference. Can the last upper bound in (2) be replaced by \(O(X^2)\) for **all** large integer X? Extra progressions and pattern tests above are not required in the question.

The logarithmic loss in this construction comes from multiplying a sparse set of changes by a second sparse endpoint. It is not a local density factor paid at 2 or 3. One possible way forward is a coupled balancing construction: retain endpoint constraints but correlate distant changes so that \(\widehat{f_0-f_1}\) is smaller where \(\widehat{f_0+f_1}\) is large. A converse would have to exhibit a penalty growing beyond RG for these sparse positive supports. Either outcome diagnoses the precision needed for extracting a *particular* difference from reflection estimates. It would not establish an asymptotic for prime pairs. A first quantitative milestone in either direction is to improve the upper exponent of L below 1, or prove the quotient by \(X^2\) is necessarily unbounded along some sequence.
