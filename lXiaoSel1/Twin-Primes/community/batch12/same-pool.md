# SV. Opposite shifts with the replacement primes in the same interval

**Research question, not solved.** The background estimates below are taken from [R43, §§2–3](../../round43/lead/one-change.md), including the externally stated Hughes and Pascadi inputs identified there; the present argument does not independently verify those theorems. This problem does not ask to prove twin primes in disguise. It addresses an intermediate constraint which was not imposed in the three-pool conclusion of R43.

## 1. Sample and proposed bound

Use positive integer \(X\to\infty,\ L=\log X\), natural logarithms. Fix
\[
 R=10000,\quad W=\prod_{r\le R,\ r\text{ prime}}r,\quad
 c_W=\prod_{r>R,\ r\text{ prime}}(1-(r-1)^{-2}),\quad
 Z=L\varphi(W)/W.
\]
For each **fixed** integer \(m\ge1\), choose \(e=\prod_{i=1}^m t_i\), with independent uniform primes
\[
 t_i\equiv1\bmod W,\qquad
 Y_i<t_i\le (1+.01/m)Y_i,\qquad Y_i=L^{m16^{i-1}}.
\]
Use two further prime pools, \(P=(X^{.35},1.1X^{.35}]\cap\mathbb P,\ Q=(X^{.65},1.1X^{.65}]\cap\mathbb P\). In either pool use only the classes \(+1,-1\bmod W\). For \(r,s=\pm1\), let \(D_{rs}(e)\) be Z times the proportion of pairs of primes \(p\in P,\ q\in Q\) in those respective classes for which \(epq-2rs\) is prime. The classes are nonempty for all sufficiently large X by PNT at fixed W; when defining a whole limit use only these X. The opposite signs are forced by reduction modulo 3, and the chosen output is a unit at every prime in W. Put
\[
         A(e)=(D_{++}+D_{--})/2,\qquad
         B(e)=(D_{+-}+D_{-+})/2 .
\]
Thus A uses the shift **−2**, B the shift **+2**. In each the two rectangles are averaged with equal weights, not pooled by size.

The problem, with the order of limits part of the statement, is
\[
            \liminf_{m\to\infty}\liminf_{X\to\infty}
                           \mathbb E_e[(A(e)-B(e))^2]\le .95 .       \tag{SV}
\]
One may fix an arbitrarily large admissible m before passing to an X subsequence, then let m increase. No uniformity at growing m is intended.

## 2. Inputs at two powers

For every sufficiently large fixed m, the following hold:
\[
 \mathbb E_e D_{rs}=c_W+o(1),\qquad
 D_{rs}(e;U,V)\le K c_W\big(uv+1/(R-2)\big)+o(1),\quad K=10/3,      \tag{4}
\]
where \(D_{rs}(e;U,V)\) retains hits only on arbitrary subsets U of the p class and V of the q class, with proportions u and v, but keeps the full original class denominators. The second bound is uniform in the choices and in e. The notation K here is a price, not Hughes's number of bands.

Specifically use [one-change (4)–(5)](../../round43/lead/one-change.md), multiplying its normalization by \(c_W\). Only those inputs are needed, **not** the requirement on R for the separate three-pool argument. Their proofs apply at every fixed \(R\ge10\). For (4) of that note one uses [boosted](../../round43/repository/boosted.md) at \(x=eX\) with \(N=X^{.35}, M=eX^{.65}\). Since e is at most a fixed log power and all its prime factors tend to infinity, the exponent range and local factor \(G(e)=1+o(1)\) are unchanged. The character calculation deletes no modes for the arbitrary subsets without paying their \(1/(R-2)\) error. For (5) of that note there is no missing band here. Take the m consecutive bands beginning at \(m\log L\) in log coordinates. For each fixed m exceeding the two fixed Hughes constants for start and count, these bands satisfy the same conditions at \(x_*=X\prod Y_i\); all tuples lie between \(x_*\) and \(1.21e^{.01}x_*<2x_*\), with \(e^{.01}\) the usual exponential. Distinct scales recover the tuple from its product. The sample size is \(\gg_{m,W}x_*/(L^2(\log L)^m)\). The same model calculation on q with ep fixed therefore gives the stated mean. Equivalently one can introduce one unused final band to match (5) exactly, allowing the fixed widths \(1+.01/m\) in that proof. The direct argument above avoids any dependence on a missing index. Finally \(1\ge c_W\ge1-1/(R-1)\) by the elementary reciprocal-square tail over integers.

## 3. What an affirmative answer would force

For each vertex p in a given class of P, define its two degrees to Q by the fraction of q giving hits in each of the two partner classes, multiplied by Z. One of these is for +2, the other for −2. Use the same definition starting in Q. Let \(d_+(x),d_-(x)\) be the degrees by **shift**, not by partner class.

Take \(\lambda=10^{-5}\). Color each vertex by its larger degree, breaking ties arbitrarily. Call the vertex mixed if both degrees are at least \(\lambda\). Each degree is bounded above by a constant \(C\ge1\) independent of X and e for sufficiently large X at fixed m. Indeed the ordinary two-form upper sieve on the partner variable y and \(exy\pm2\) (x the fixed vertex) gives \(O(Y/\log^2Y)\) for partner scale Y: the exceptional primes dividing ex affect this by a bounded product since m is fixed and all factors grow. One may drop the partner class for this upper bound and pay a fixed W cost when dividing by its size. This is the power-partner case of [R43 §3](../../round43/lead/one-change.md).

Call e successful if in at least one of the four vertex classes a fraction \(>\lambda/C\) of its vertices is mixed. If e is not successful, restricting each rectangle to both endpoints of its required color loses at most \(4\lambda\) in its D value. Per side, an incorrectly colored vertex that is not mixed has required degree less than \(\lambda\), and the mixed vertices contribute at most C times their proportion. With \(x,y\) the proportions colored −2 in the two P classes and \(z,w\) the corresponding proportions in Q, (4) gives
\[
   A\le K(xz+yw)/2+\xi,\qquad
   B\le K((1-x)(1-w)+(1-y)(1-z))/2+\xi,\quad
   \xi=K/(R-2)+4\lambda+o(1).
\]
Take the error in \(\xi\) uniformly nonnegative. Set \(A'=(A-\xi)_+/K,\ B'=(B-\xi)_+/K\) there and put \(A'=B'=0\) on successful e. Then \(|A-B|\ge K|A'-B'|\) everywhere. By (4) each of A and B is \(<4\) for large X. If the success probability tends to zero along a subsequence, (4) yields
\[
 \liminf\mathbb E(A'+B')\ge
             \frac{2(1-1/(R-1))-2K/(R-2)-8\lambda}{K}>.5997 .
\]
By [RV §3](finite-interfaces.md) applied on that subsequence,
\[
            \liminf\mathbb E[(A-B)^2]\ \ge K^2\Phi(.5997)>.956 .       \tag{5}
\]
For any fixed m as above with inner liminf below .953, there is therefore an unbounded subsequence with a positive fraction of e successful (in fact the fraction is bounded away from zero whenever the moment is below .953 at large X). An affirmative answer to (SV) supplies arbitrarily large such m.

Each successful e gives many common vertices x, in P or in Q. For each such x put \(a=ex\). There are then \(\gg_{W,m}Y/L^2\) primes \(p_+\) in the **same partner pool** as the \(\gg_{W,m}Y/L^2\) choices of primes \(p_-\), such that
\[
                        a p_++2,\qquad a p_- -2
\]
are prime. Here \(Y=X^{.65}\) when x is in P and \(Y=X^{.35}\) when x is in Q. All inputs are squarefree with \(m+2\) factors. In particular \(p_+/p_-\) lies between \(1/1.1\) and \(1.1\). The partner primes are distinct by reduction modulo 3. This last restriction is important: neither a fixed partner nor \(a=1\) follows. Nothing here proves that the two prime outputs differ by 2. In contrast, R43's unconditional-in-this-framework comparison permits the two partners to be in pools at very different powers.

## 4. Tests of the remaining difficulty

* First moments and assigned colours are insufficient. Use the sharp examples in [RV §§1,3](finite-interfaces.md) at \(s=3/5\). Randomize over exchanging colours and swapping both class pairs, then scale the four **individual** rectangle capacities by \(K c_W\). The four means are \(c_W\); assigned colours are disjoint and the resulting fluctuation is \(K^2 c_W^2 F(3/5)>.96\). This is an abstract weighted model even satisfying the rectangular bounds (by constant density on each allowed subrectangle in the corresponding normalization), not a model of the prime sequence. A second model, constant normalized density \(c_W\) on each full rectangle, gives zero fluctuation and allows overlap.
* Writing \(D_1,D_2\) for the two diagonal counts and \(D_3,D_4\) for the off-diagonal ones, one must retain the cross term between \(D_1+D_2\) and \(D_3+D_4\) with the correct sign **at the same e**. Assigning an independent e to the second factor would give an irrelevant square of a first moment. The diagonal in which both prime pairs are identical has contribution \(O_{W,m}(L^2/(\#P_r\#Q_s))=o(1)\); coincidences on just one axis are likewise negligible by the crude bound \(O_{W,m}(L^2/\min(\#P_r,\#Q_s))\). All remaining terms still contain a common small-prime product. These observations suggest attacking the off-diagonal covariance rather than the two signs in isolation.
* The dyadic-e version, a stronger almost-everywhere bound, or requiring every class to contain a shared vertex would all change the problem. No such assertion is used. The proposed estimate remains open.
