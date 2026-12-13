# AX1 · Redraw a single small prime

**Unsolved research target.** This is about a one-dimensional average on actual prime records, not a consequence of the finite equality example.

## 1. Statement

For integers \(m\ge 2\) and sufficiently large integers X, put \(Y_i=(\log X)^{m16^{i-1}}\), \(B=X^{1/3}\). Independently and uniformly choose primes
\[
 t_i\in(Y_i,(1+.01/m)Y_i],\quad b\in(B,1.05B],\quad
 h\in(X,1.10X],\qquad t_i,b\equiv1,\ h\equiv2\pmod 3.
\]
Set \(e=b\prod t_i\). Choose i uniformly, independently from 1 to m. Independently redraw just \(t_i\) in its prescribed prime class and interval to form \(e'\). Write \(\Phi(v)=(\log v)1_{v\text{ prime}}\). Is
\[
        \liminf_{m\to\infty}\liminf_{X\to\infty}
         \mathbb E\,\Phi(eh+2)\Phi(e'(h+2)-2)\ \ge 1?               \tag{AX1}
\]
The sample does not test \(h+2\) for primality. For sufficiently large fixed m the redraw can be required to be different without affecting the limits. The expected mass of a coincident draw is \(O_m((\log X)^{2-m}\log\log X)\). Unlike [AD](../batch14/adjacent-rows.md), this problem neither requires nor rewards preserving **all** small factors. And unlike [the two-position result](two-switches.md), it allows just **one** new factor.

An affirmative answer supplies many distinct pairs of output primes for which the inputs share b, h and exactly \(m-1\) small primes, in the following precise sense. Put \(a=e/b,\ n_i=\#\{\text{allowed }t_i\}\) and let \(n_b,n_h\) count the two other prime sets. For every sufficiently large fixed m and all sufficiently large X there are
\[
    \gg\frac{n_b n_h\prod_i n_i}{(\log X)^2}\min_i n_i
\]
distinct **ordered output pairs**. Indeed take half the target for large m and X, discard unchanged redraws, and use \(\Phi\ll\log X\). The first output minus two determines \(a,b,h\) by factorization, and the second determines \(e'\) and the changed index. The gap is \((e'-e)h+2e'-4\), not two. There is no legitimate implication from this to the original twin-prime conjecture.

## 2. What is left to estimate

Use the notation of [the analytic note](two-switches.md). With a random i and the other coordinates fixed, put
\[
             U_j=P_iF_j-D_j\qquad(j=1,2).
\]
Under the printed estimate used there,
\(\mathbb E D_jU_{3-j}=o_m(1)\) for each sufficiently large fixed m: the factor \(D_j\) does not see the slots, so project the other factor on a fixed K-subset before Cauchy. Therefore the remaining **signed** estimate is
\[
            \liminf_m\liminf_X\mathbb E U_1 U_2\ \ge 1-D_{12}.       \tag{2}
\]
There are at least two useful attacks.

1. Take one-slot second moments relative to the local predictions. If the two limiting upper bounds for \(\mathbb E U_j^2\) have geometric mean less than \(D_{12}-1\), Cauchy suffices. Analyze the two *same-sign* forms with distinct redraws first, keeping the possible \(t-t'\) factors rather than bounding each separately by its worst case. The dimension-four argument in the note pays a bounded constant, not the price in (2).
2. A signed attack needs no separate loss for the two terms. The projection expansion (8) there limits attention to components missing between 1 and \(K-1\) slots. For example, one can try estimating the covariance of the two signs in a common long-prime sum while preserving one-index agreement classes before the absolute value. A bound only after averaging **another** free index does not suffice: every component missing just one index disappears. Nor does knowing the original AD diagonal suffice as statistical information; see the stress test below.

## 3. Stress test at the actual integer locations

This is a synthetic labelling, **not a counterexample about primes**. For every sufficiently large fixed m and large X there are binary labels at the integer output locations, of weight \(\widetilde\Phi(v)=(\log v)1_{\text{label at }v}\), supported on survival to the fixed-power w of the analytic note. Let \(W=\Lambda_w\). For \(a,a'\) from the short slots write \(\Delta(a,a')\) for the number of positions in which their prime tuples differ. Suppress b,h in \(N_1(a)=abh+2,\ N_2(a')=a'b(h+2)-2\).

* For **every** \(a,a'\) with \(\Delta=0\) or \(\Delta\ge2\), the average over b,h of the simulated product differs from that of the model product by at most \(L^{-250}\), \(L=\log X\). The same holds with either simulated factor replaced by the model at **all** pairs. Hence the AD test succeeds, and even pointwise in the complete multiplier pair the two-or-more-position tests succeed.
* For \(\Delta=1\) the simulated product has mean \(o_m(1)\) over b,h, uniformly. Hence AX1 fails for the labels.
* In each output separately one can retain all rectangular tests with \(\ge2\) free small positions S: for \(\xi\) of those positions, \(\gamma\) of all remaining coordinates including b,h, both complex and bounded by one,
\[
             |\mathbb E\,\xi\gamma(\widetilde\Phi-W)(N_j)|
                                      \le L^{-250}.                   \tag{3}
\]
This is a statement within the given sample only. It does not impose a full analogue of Hughes on other samples.

Here is the construction. Index the second outputs by \(z=a b(h+2)=N_2+2\); associate the first output with the same z. The first output determines its representation, and the two output classes modulo 3 are different, so the only multiple representations requiring care are those of z. In z strip *all powers* of primes in the m allowed slots, including from \(h+2\); call the remaining integer d. The same b,h with a different a always gives the same d. At each d independently draw a uniform binary vector of m offset bits \(c_i\), and independent fair bits \(u_{i,p}\) for all ordered pairs with p a prime in a slot other than i. Form the vector over \(\mathbb F_2\)
\[
          Z_i(z)=c_i+\sum_{j\ne i}\ \sum_{p\ {\rm in\ slot}\ j}
                       v_p(z)u_{i,p}\pmod 2 .
\]
For a fixed z the vector is uniform. For \(z,z'\) at the same b,h the difference vector is uniform on all coordinates except those i for which no slot other than i changed; on those i it is zero. Indeed the common factor \(b(h+2)\) cancels in the valuations, even for repeated primes; each remaining nonzero linear form uses its own independent family of bits. The offsets make the difference independent of the original vector.

Write \(p_v=W(v)/\log v\ll_m\log L/L\). Give \(z-2\) a positive label only when \(Z(z)\) is all ones, then with conditional probability \(2^m p_{z-2}\). For each associated first output v:

* if \(z-2\) has label one, give v a positive label with probability \(p_v\);
* otherwise give it a positive label only when \(Z(z)\) is all zeros, then with probability \(2^m p_v(1-p_{z-2})\).

Use independent fresh uniforms for the tests at distinct integer positions. The probabilities are valid for large X at fixed m. Each label has marginal \(p_v\), since in the all-zeros case \(z-2\) is necessarily off. At equal a both labels occur with probability \(p_v p_{z-2}\). For at least two changes the two vectors are independent, and z is different, so the two labels are independent. For exactly one change, an all-zeros vector and an all-ones vector cannot coexist. Both labels at v and \(z'-2\) can occur only via the first branch at v. Both second outputs are on with probability \(2p_{z-2}p_{z'-2}\) because one vector bit is shared. The desired cross probability is exactly \(2p_vp_{z-2}p_{z'-2}\); multiplying by the two logarithms gives \(O_m((\log L)^3/L)\). These computations use a single label for each integer, irrespective of the number of representations of z.

## 4. One realization for all tests

For fixed a or fixed \(a,a'\), partition the averages over b,h by d. Each d contains the large prime b, since b is outside the allowed small slots. There are at most five choices for b from any d by size, hence each independent block has relative measure \(O(L/B)\) among b,h. Every product is \(O(L^2)\), so Hoeffding gives deviations at most \(L^{-251}\) with failure probability at most \(2\exp(-B/L^{520})\) for each test for large X. There are only \(L^{O_m(1)}\) pairs. This proves the first two conclusions simultaneously with probability tending to one.

For (3), fix S, j and real signs \(\xi\) on the free tuples, and a complementary record. Average \(\xi(\widetilde\Phi-W)\) over the free slots. Its mean over the construction is zero. In its variance two draws differing at two or more positions have independent labels; the remaining pairs have fraction \(O_m(L^{-m}\log L)\) by a union bound on at least one common position. Thus the expected absolute value of the inner average is \(O_m(L^{1-m/2}\sqrt{\log L})\). Average these absolute values over the complementary records. The d-partition still has maximal mass \(O(L/B)\), since d depends only on b,h. Apply Hoeffding with the same conservative \(L^{-251}\) tolerance and tail as above. The supremum over real \(\gamma\) is covered by this absolute-value average. For real \(\xi\) it is enough to test signs by convexity. The total number of tests is at most \(\exp(L^{O_m(1)})\), negligible against the exponential in B. Finally split both complex coefficient vectors into real and imaginary parts. This proves (3) for m sufficiently large and establishes all assertions in the same realization.

For the reverse logical direction [the previous stress test](../batch14/adjacent-stress.md) gives the full model average at every distinct pair of multipliers and zero at equality; it passes the one-change lower target but not AD. Both examples concern statistical implications, **not** logical independence of statements for prime numbers.
