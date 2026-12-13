# FP · Only the two smallest primes can move

**Unsolved.** Let \(m\ge3\) be integral. For large integral X set
\[
 L=\log X,\quad Y_i=\exp(16^{i-1}L^{1/m}),\quad
 Q=\operatorname{lcm}\{1,\ldots,\lfloor(\log L)/2\rfloor\},\quad
 G=\prod_{p\mid Q,\ p>3}\frac{p-1}{p-2}
\]
where p denotes a prime. Draw primes independently and uniformly:
\[
  b\in(X^{1/3},1.05X^{1/3}],\qquad h\in(X,1.1X],\qquad
  t_i\in(Y_i,(1+.01/m)Y_i]\quad(1\le i\le m).
\]
Put \(a=\prod_i t_i\). Let E be the event:

1. \(6abh-1\) is prime and \((6abh+1,Q)=1\).
2. There are new primes \(t'_1,t'_2\) from the first two respective intervals, **both** different from their old values. For
   \(a'=a\,t'_1t'_2/(t_1t_2)\) we have
   \[
        a'\equiv a\bmod Q,\qquad |\log(a'/a)|\le1/(mL),\qquad
                           6a'bh+1\text{ prime}.
   \]

Is
\[
               \liminf_{m\to\infty}\liminf_{X\to\infty}
                          LG\,\mathbb P(E)>0 ?                        \tag{FP}
\]
All logs are natural. The eligibility in (1) is necessary: every small modulus in Q remains unchanged after the replacement. Only existence is required, not uniform counts in every short interval.

## 1. What has and has not been paid

Take \(A=1\) in [many-moduli](many-moduli.md): \(\log Q=(1/2+o(1))\log L\). For each sufficiently large fixed m, the scaled probability of (1) alone is \((3/4+o_m(1))DP_QG^2\), bounded below away from zero. Moreover if we keep index 1 but let the partner be a uniformly random j other than 1, the analogous claim follows with a much larger replacement count. In fact the calculation there gives, for each such m and X large, at most \(O(\sqrt m)\) partners for which the scaled probability falls below \(1/2\): average the conditional failure probability in (3) and use the bound \((3/4)DP_QG^2\ge9/8\). Nothing forces **2** to avoid this set.

Why specify the two smallest positions? They use the shortest two inputs and leave a common cofactor of maximal order among the available pairs. For given b,h and \(c=\prod_{i>2}t_i\), consider the numbers \(u=t_1t_2\) in the prescribed intervals. The resulting prime p and its partner \(p'\) satisfy
\[
     p'-p=2+6bhc(u'-u),\qquad Q\mid u'-u,\qquad
                    |u'-u|\le2u/(mL).
\]
The problem asks for this localization at **one fixed scale**, not a nonzero result somewhere across m different scales. This is not the twin-prime conjecture. The integer \(u'-u\) cannot be zero by factorization.

Two possible entries:

* In [two-metrics (7)](two-metrics.md) bound the energy of the two residuals \(V(F_\pm-DG)\) just for \(S=\{1,2\}\). Having both \(o(1)\) in the successive limits suffices, by §4 of many-moduli with no j average. A single-slot **bounded** cost does not give this. The target uses only a lower probability, so even the individual energy conditions are stronger than necessary.
* Alternatively let \(N\) count the permitted plus replacements, and on the minus-prime eligible sample scale it to \(Z=NHL/(Gn_1n_2)\). A uniform positive lower bound for \(\mathbb E Z\) and finite upper bound for \(\mathbb E Z^2\) in the successive limits would suffice by Cauchy. The first is a signed correlation question; the second allows upper sieves, but two distinct replacements may share one of their two primes. Keep these shared-prime terms separate rather than discarding them by independence. A lower bound with a different omitted pair for every X does not answer FP.

## 2. Stress test on the actual integer positions

Fix m large and X sufficiently large. Write \(V,W_\pm\) as in [many-moduli](many-moduli.md) with \(B_0>3\). There exist **synthetic** binary labels on the integer outputs, of weights \(\widetilde F_\pm=(\log N_\pm)1_{\text{label}}\), for which all of the following hold at this height. The labels are not claimed to be prime indicators.

* Each individual sign passes the estimate against \(W_\pm\) with normalized absolute error \(\le L^{-R}\) for any prescribed fixed R, for every bounded rectangular test with at least **three** free small positions. That is, the weight is a product of a complex function of those free positions and a complex function of the other record entries; each has modulus at most one.
* The single-position energies of \(V(\widetilde F_\pm-DG)\) at the FP parameters stay bounded uniformly in the iterated limit. For fixed \(a,a'\), if \(a=a'\) **or** they differ in at least one position above 2, the simulated product of opposite signs agrees with its model product in mean over b,h within \(L^{-R}\). In particular the exact, unmodified diagonal has positive limiting weight.
* Yet \(LG\,\mathbb P(E)=o_m(1)\) for the labels.

For the construction, divide the records into blocks by \(b,h,t_3,\ldots,t_m\). Give each block an independent fair sign. Opposite sign outputs cannot coincide, by reduction modulo 3, and each output for one sign uniquely identifies its record. Write \(p_\pm=W_\pm/\log N_\pm\ll \log L/L\). On a plus block activate the plus output with probability \(2p_+\); conditional on its activation, also activate the minus output with probability \(p_-\). In the remaining cases of that block do not activate the minus output. In a minus block never activate plus, and activate minus with probability \(2p_-(1-p_+)\). Use fresh independent random variables per record.

This gives the correct marginals and joint activation probability \(p_-p_+\) at equality. Across different blocks there is independence. For a fixed pair \(a,a'\) the average over b,h uses independent block sets for different b,h, with terms \(O(L^2)\). Hoeffding therefore gives failure probability \(\le 2\exp(-X^{1/2})\) for tolerance \(L^{-R-2}\) for large X; there are \(X^{o_m(1)}\) choices of the pair. The mean of the diagonal model product tends to
\(9\prod_{p>3}(1-2/(p-1))(1-1/p)^{-2}>0\)
by the two-root version of §4 of two-metrics on a single t, omitting the Q condition: the forbidden residues are distinct, use \(2^{\omega(d)}\) classes in place of one. For completeness the extra multiplicities are allowed by Cauchy. For \(d\le Y^{.1}\) let \(e_d\) be the largest absolute prime count error in a reduced class on the interval at scale Y. Then
\[
 \sum_{d\le Y^{.1}}2^{\omega(d)}e_d
   \le (\sum_d e_d)^{1/2}(\sum_d4^{\omega(d)} e_d)^{1/2}.
\]
The first sum saves every fixed logarithmic power by maximal prime Bombieri–Vinogradov, and the second is \(O(Y(\log Y)^5)\) by \(e_d\ll Y(1+\log Y)/d\) and \(4^{\omega(d)}\le\tau_4(d)\). The same weights do not alter the factorial tail since the sum of local excluded proportions is still \(O(\log\log L)\).

For same-sign distinct records with the same b,h, each product expectation is at most four times its model product by conditional independence given the block signs. The equal-record term in a one-slot expansion costs \(O(HL^2/n_i)\). Apply (7) of two-metrics and the uniform bound for \(E_{\{i\}}(W_\pm')\) in many-moduli. These estimates on expected energies hold simultaneously for a realization by the same Hoeffding argument over b,h, since the entire integrand after resampling is bounded by \(O(HL^2)\), a fixed power of L.

For a rectangular test, fix real signs on the free product; average the signed errors over it before taking the absolute value. Each free set contains some position outside 1,2, so two independent redraws there land in distinct blocks unless at least this position agrees. For each complementary record the variance is \(O(L^2/\min_i n_i)\), and the expected absolute value saves every fixed logarithmic power. The average of these absolute values over complementary records controls *all* complementary coefficients. It concentrates by independent b,h at the same tolerance. Even enumerating every sign choice on the free variables costs only \(\exp(X^{o_m(1)})\); use convexity and split complex functions into real and imaginary parts.

Finally, any success in E for the labels requires the initial minus output to be activated on a **plus** block. This has probability at most \(p_-p_+\) for each record, so the expected scaled frequency of E is \(O(G(\log L)^2/L)=o_m(1)\). Markov gives a realization with scaled frequency still tending to zero together with all the preceding conclusions. The model prediction on the true diagonal and the absence of useful redraws in the prescribed two slots can thus coexist at the level of these tests. This separates statistical information, not the logical truth of the corresponding prime statements.
