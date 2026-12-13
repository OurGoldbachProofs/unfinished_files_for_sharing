# AD · Two complementary signs along adjacent inputs

**Open on the exact diagonal.** Section 2 uses the project's modification of the proof of [Hughes v1](https://arxiv.org/html/2612.15815v1), not the conclusion of a theorem about two primes in that paper. Sections 3–4 are independent of this modification. All averages below are counting averages.

## 1. Question and a nearby theorem

Let \(m\) be a positive integer fixed before the integer \(X\to\infty\). Put
\[
 L=\log X,\quad B=X^{1/3},\quad Y_i=L^{m16^{i-1}}\ (1\le i\le m),\quad
 A_0=\prod_iY_i,\qquad x=A_0BX.
\]
Independently select the following primes, uniformly subject to the indicated conditions:
\[
 \begin{array}{ll}
 t_i\in(Y_i,(1+.01/m)Y_i],& t_i\equiv1\pmod3,\\
 b\in(B,1.05B],& b\equiv1\pmod3,\\
 h\in(X,1.10X],& h\equiv-1\pmod3 .
 \end{array}
\]
Write \(a=\prod_i t_i\), and let \(a'\) be an independent copy of a; their common support is \(\mathcal A\). Put
\[
 \Phi(n)=(\log n)1_{n\ {\rm prime}},\quad
 N_1=abh+2,\qquad N_2=a'b(h+2)-2,\qquad
 J_X(a,a')=\mathbb E_{b,h}\Phi(N_1)\Phi(N_2).
\]
In particular **h is prime but h+2 is not required to be prime**. The residue classes force \(N_1\equiv1,\ N_2\equiv-1\pmod3\), so there is no obstruction at 3. The question is
\[
  \boxed{\displaystyle\liminf_{m\to\infty}\liminf_{X\to\infty}
                     \mathbb E_a J_X(a,a)\ \ge 1\ ?}                 \tag{AD}
\]
No single specified a or b is requested. The two output primes on the diagonal would differ by \(2(ab-2)\), not by two.

Here is an **off-diagonal** result under the input specified in §2. Let
\[
 \mathfrak C(a,a')=9\prod_{p>3}
 \frac{\Pr_{b,h\in\mathbb F_p^\times}
          (p\nmid (abh+2)(a'b(h+2)-2))}{(1-1/p)^2},
\]
where every p denotes a prime and the local draws are independent uniform units. For all sufficiently large fixed m,
\[
 \mathbb E_{a,a'}\big|J_X(a,a')-\mathfrak C(a,a')\big|
                       \ll_m L^{-250}.                              \tag{1}
\]
In particular one may restrict to \(0<|a'/a-1|\le L^{-100}\), even with \((a,a')=1\), with conditional mean absolute error \(O_m(L^{-150})\). Indeed \(1<a/A_0<1.02\); grouping into \(O(L^{100})\) intervals of width \(L^{-100}\) gives matching probability \(\gg L^{-100}\) by Cauchy. The probability of any matching prime is \(O_m(L^{-m}\log L)\) by prime counting in fixed classes. Thus almost all these close pairs have \(J_X=\mathfrak C+O(L^{-50})\); they share the same b and the same h in both tests. This cannot be restricted further to \(a=a'\) by paying any of these powers.

## 2. The two replacements

Apply [FL update §1, (B)](../batch13/fl-update.md) with precision 300, \(w=(\log x)^{B_0}\), \(B_0\ge400\) fixed large enough for that precision, and \(m\) sufficiently large after these choices. All cutoffs in that proof except m and \(C_\flat=m/2\) are fixed independently of m: choose the exponents for 300 in place of 50 and increase m accordingly. The argument there requires \(\log x\asymp L\), not \(\log x/L\to1\): here \(\log x=(4/3)L+O_m(\log L)\), so \(m\log L>(m/2)\log\log x\) eventually, and the upper log-band bounds are unaffected. Keep the full prime bands of (B) and restrict a only in the coefficients. Increase m further so \(m>B_0+2\). Both \(N_i\) lie in \((x,2x]\) for large X. Let \(\Lambda_w(v)=1_{P^-(v)>w}\prod_{p\le w}p/(p-1)\).

* Fix \(a'\). To replace \(\Phi(N_1)\) by \(\Lambda_w(N_1)\), use \(\nu=-2,\ n=bh\) in (B). The prime factors b and h are in disjoint ranges, so n uniquely determines them. Put \(\Phi(N_2)\) in the n coefficient; it costs \(O(L)\). The a coefficient is chosen as a phase of the sum of errors in that row, separately for each a.
* After this replacement fix a. For the other sign take \(\nu=2,\ n=b(h+2)\). Sum the weights \(\Lambda_w(abh+2)\) over **all representations** of n by allowed b and h, imposing primality on h. This coefficient is \(O(L)\): n has at most four prime divisors above B for large X, and each b determines h. Choose the phase separately in each \(a'\) row. Neither application needs a coefficient depending jointly on the two free inputs of (B).

In either application the difference between \(\Phi\) and the von Mangoldt function at proper powers costs \(O(x^{1/2+o(1)})\) per fixed opposite multiplier: each power v has \(O(\tau_3(v\pm2))\) encodings. The number of triples at fixed opposite multiplier is \(\asymp_m x/(L^2(\log L)^m)\) by prime counting in fixed classes and unique factorization. Thus the cost in mean absolute row error is \(O_m(L^{3-300}(\log L)^m)\); the triangular inequality works in this order even though the frozen variable changes between steps.

Evaluate the remaining \(\Lambda_w\) product uniformly in a and \(a'\). The local factors at 2,3 give 9. For \(3<p\le w\) neither multiplier is divisible by p. Given b a unit, the prohibited h classes are the union of the nonzero values among
\[
         -2/(ab),\qquad -2+2/(a'b).
\]
Use Bonferroni at the two adjacent orders starting at \(\lceil100\log L\rceil\) for the union of bad **prime** events. For each squarefree modulus d that arises, each b selects at most \(2^{\omega(d)}\ll L^{70}\) reduced h classes by CRT. The primes h in their prescribed cell are uniform for these tests: apply the classical Bombieri–Vinogradov theorem to moduli \(3d\), largest reduced class error and interval differences. Each d occurs at most once per truncation, \(d\le \exp(O_{B_0}((\log L)^2))\), so arbitrary fixed log precision (say 500) suffices. In normalized form the resulting function of b is a class count divided by \(\varphi(d)\). Use the same theorem on b at scale B: summing over \(\varphi(d)\) unit classes cancels this divisor and leaves the same \(L^{70}\) cost. Division by the prime-cell sizes uses the fixed-modulus prime number theorem with arbitrary log saving; the resulting relative errors times the local masses are harmless since their unsigned sum is \(O((\log w)^2)\). Both truncations now have the CRT expectations. Their factorial tail is smaller than any fixed inverse log power since the sum of the bad probabilities is at most \(\sum_{3<p\le w}2/(p-1)=O_{B_0}(1+\log\log L)\). The factor \(O((\log w)^2)\) from the model normalization is harmless. Section 3 extends the product past w with error \(O_m(1/w+L^{-m})\), proving (1).

## 3. Size of the model and the diagonal

For \(p\nmid aa'\), the second class is zero at \(b=1/a'\) and the two classes coincide at \(b=1/a+1/a'\) if that is nonzero. These exceptional b values are distinct. With \(r=p-1\), the normalized factor is
\[
 \left(1+\frac1r\right)^2
 \left(1-\frac2r+\frac{1+1_{p\nmid a+a'}}{r^2}\right).
\]
It lies between \((1-r^{-2})^2\) and \(1-r^{-2}+2r^{-3}+2r^{-4}\le1\). At \(p\mid aa'\) at most one prohibited value remains, giving the same lower bound and an upper bound \(1+O(1/p)\). These latter p exceed \(L^m\) and there are at most \(2m\). Consequently the product converges and
\[
  81/16\le\mathfrak C(a,a')\le 9+o_m(1),
\]
using \(\prod_{j\ge4}(1-j^{-2})=3/4\). On \(a=a'\) the generic larger factor always applies when \(p\nmid a\); the limiting prediction is strictly above the target 1. This local calculation is not a theorem on the true joint hits.

## 4. What a positive answer would pay for

For fixed \(e=ab\), let \(R_e=\mathbb E_h\Phi(eh+2)\Phi(e(h+2)-2)\). We have an unconditional upper envelope
\[
 R_e\ll\prod_{p\mid e(e-1)(e-2),\ p>3}(1+C/p),\qquad
             \sup_{a\in\mathcal A}\mathbb E_b R_{ab}^2\ll 1           \tag{2}
\]
for large X at each fixed m, with absolute constants. Here are details to avoid assuming uniform boundedness in e.

For \(p>3\) the number \(r_p\) of roots in h of \(h(eh+2)(e(h+2)-2)\) is between 1 and 3 and is 3 except at the listed primes. Put \(Z=X^{1/10},\ g(p)=r_p/p,\ k(p)=g(p)/(1-g(p))\), extending multiplicatively on squarefree support with primes \(>3\). Put \(G=\sum_{d\le Z} k(d)\) on that support. In the Selberg square on the three forms take coefficients \(\lambda_j\) supported there to Z, determined by
\[
 u_d=\sum_{d\mid j}\lambda_j g(j)=\mu(d)k(d)/G .
\]
Möbius inversion gives \(\lambda_1=1\) and \(|\lambda_j|\le1\), since
\(\prod_{p\mid j}(1+k(p))\sum_{l\le Z/j,(l,j)=1}k(l)\le G\).
The density quadratic form is \(\sum_{d\le Z}u_d^2/k(d)=1/G\) by the divisor expansion of \(1/g((i,j))\). On a simultaneous hit the square is 1. Summing over all integer h in range bounds the hit count by \(O(X/G+X^{.2+o(1)})\), using at most \(3^{\omega([i,j])}\) floor errors per pair. In the product of \(1+k(p)\) up to \(X^{.01}\) the associated random divisor has expected logarithm at most \(.03L+O(1)\). At least half the mass therefore has divisor \(\le Z\). Mertens' product gives \(G\gg L^3/\prod_{p\mid e(e-1)(e-2),p>3}(1+C/p)\); divide by the prime h count and multiply by \(O(L^2)\).

To square and average the envelope, absorb \(p\mid a\) at \(1+o_m(1)\). The other terms expand with nonnegative coefficients bounded by \(C'^{\omega(d)}/d\) on squarefree d. Above \(B^{.4}\) their total for a fixed e is at most \(B^{-.4}(1+C')^{\omega(e(e-1)(e-2))}=o(1)\). Below it there are at most \(3^{\omega(d)}\) b classes; a zero class at any prime contributes nothing since \(b>B\). Bombieri–Vinogradov for \(3d\) applies, with bounded error weights \((3C')^{\omega(d)}/d\), and \(\sum_d(3C')^{\omega(d)}/(d\varphi(d))\) converges. This proves (2).

Under (AD) the mean of \(R_e\) is ultimately at least \(1/2\) for every sufficiently large fixed m. By (2) and Cauchy a positive fraction of e would satisfy \(R_e\ge1/4\), hence each admits \(\gg X/L^3\) prime h with both outputs prime. In total this gives \(\gg_m x/(L^4(\log L)^m)\) **distinct pairs** at the prescribed gaps: their difference determines e, then the first value determines h, and factorization recovers a and b. This would pay for a common adjacent input with two opposite signs, not a bounded gap as e grows.

## 5. How to try to attack (AD)

Split off the \(\Lambda_w\) factors. Each one-error term on the diagonal now has the *other* model factor, not the unrestricted independent copy from §2; a useful intermediate result would bound those two errors by expanding the other small-prime divisibility conditions and controlling their joint masks. The genuinely new target is a signed lower bound for the product of the two residuals on the same a. One route is to retain the equality of the two small products by orthogonality, and seek an averaged bilinear estimate that sums the diagonal frequencies before taking absolute values. Multiplying (1) by \(|\mathcal A|\) loses the saving. Another is to group by \(b(h+2)\) and insert the exact companion \(abh+2\) into the trace calculation; it now depends on the active product, so boundedness of that companion is not enough. See [the stress test](adjacent-stress.md). Even control of an interval of near matches as in §1 does not bridge the exact equality.
