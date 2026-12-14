# R97x · A record-dependent Liouville reflection, and where the sharp version fails

**Inputs.** [R97s §2](hyperbola.md), [R97u §§1–2,5](nested-transfer.md), [R97w](pivot.md), and [LD61](../long-divisors/dispersion.md) including its unweighted-interval dispersion estimate (2) on the *excess sequence only*. We use the latter as a paper input, not a formal verification. Unlike R97w, the positions of the cuts and the functions smoothing them are selected separately on each actual record, even after the counts are given.

## 1. The result

Fix **one** of \(h=\pm2\). Set
\[
 L=\log X,\quad \mathfrak S=2\prod_{p>2}\big(1-(p-1)^{-2}\big),\quad
 H=\mathfrak S X/L^2,\qquad
 [U]=\frac1H\sum_{X<n\le2X,\ n\ {\rm odd}}1_{\mathbb P}(n+h)\,U(n).
\]
For \(Y=X^c\), write \(S(n)=\prod_{p\le Y}p^{v_p(n)}\), **including powers**, and \(\lambda(n)=(-1)^{\Omega(n)}\). A record is the exact integer \(s=S(n)\), and \(\omega(s)\) counts distinct prime factors. Take \(m\ge1\) an integer, \(0\le R<m/2\), \(T\ge0\), with \(c(1+T)\) sufficiently small. Take \(0<\epsilon\le1\), and at each s independently select
\[
 \tfrac12-Tc\le a_s\le\tfrac12+Tc,\qquad
 F_s\in C^m(\mathbb R),\quad
 F_s(z)=1\ (z\le-1),\quad F_s(z)=0\ (z\ge1),\qquad
 \max_{0\le i\le m}\|F_s^{(i)}\|_\infty\le C_m .
\]
The last constant is any fixed bound. Put
\[
 D_s(n)=\sum_{d\mid n}\mu(d)\,F_s\!\left(\frac{\log_n d-a_s}{\epsilon c}\right),
 \qquad
 {\cal H}_R(\epsilon)=1+\int_\epsilon^1 v^{-2R}\,dv .
\]
Use \(0^0=1\). For either \(e=0,1\), uniformly at \(\exp(-1/c)\le\epsilon\le1\),
\[
 \boxed{\displaystyle
 \limsup_{X\to\infty}\sum_s R^{\omega(s)}
       \sup_{a_s,F_s}\big|[1_{S=s}\lambda(n)^e D_s(n)]\big|
      \ \ll_{R,m,C_m}\ c^2(1+T)^3{\cal H}_R(\epsilon).}               \tag{1}
\]
All parameters are fixed before X tends to infinity. The lower cutoff on \(\epsilon\) refers only to the treatment of very large s, not to the transfer on \(s\le X^{1/24}\). For \(R=1,m=3\) the price is \(O(c^2(1+T)^3/\epsilon)\) on **all** records without any attenuation. At fixed T take \(\epsilon=c^{2-\delta}\), \(0<\delta<2\): the smoothing width in the exponent is \(c^{3-\delta}\) and the result is \(O(c^\delta)\). The Liouville sign is that of the whole integer, not just the recorded part.

For \(\epsilon=0\) replace the kernel by \(1_{\log_n d<a_s}\). Then
\[
 \boxed{\displaystyle
 \limsup_X\sum_{s\le X^{1/24}}R^{\omega(s)}
     \sup_{a_s}\big|[1_{S=s}\lambda(n)^e D_s(n)]\big|
          \ll_R c^2(1+T)^3,\qquad 0\le R<1/2.}                      \tag{2}
\]
On exactly j distinct recorded labels with this product cutoff the unweighted price in (2) is \(O(2^j c^2(1+T)^3)\) with an absolute constant. The record cutoff is not cosmetic: for \(T=1\) and **every** fixed \(R>0\), the expression with *all* s in the sharp version has infinite liminf, for each sign test \(e=0,1\). This concerns independently selected cut positions, not the common-cut result of R97w.

The most direct prime/composite interpretation of (1) at \(R=1\) uses both signs on the same data: their half-difference isolates odd order, and the half-sum isolates even order. In the odd part the prime contributes 1 to the divisor sum. Thus for any allowed choices,
\[
 [1_{\mathbb P}(n)] +
 [1_{\Omega(n)\ {\rm odd},\, n\ {\rm composite}}D_{S(n)}(n)]
       =O(c^2(1+T)^3/\epsilon)+o_{X;c,T,\epsilon}(1).
\]
One may keep the empty record and any collection of others, imposing this restriction on the second term. This still leaves a **signed** composite sum; no individual total order is being evaluated.

## 2. Transfer to intervals shorter than the small-prime scale

Here and in §3 first work with \(P^-(n)>X^\sigma\) for arbitrary fixed \(0<\sigma<c\), and squarefree records \(s\le X^{1/24}\) with \(P^-(s)>X^\sigma\). At fixed parameters repetitions in n are negligible by summing multiples of \(p^2\). Write
\[
 b=\log_Xs,\quad K=1+T+b/c,\quad
 a_{s,t}=\tfrac{L}{X}\sum_{X<n\le2X,\ n\ {\rm odd}}1_{\mathbb P}(n+h)
              1_{S(n)=s,\,t\mid n/s},\qquad
 \pi(s)=\frac1{\phi(s)}
    \prod_{2<p\le Y}\left(1-\frac{\phi(s)}{\phi(sp)}\right).
\]
Use \(P^-(t)>Y\), \(y=\log_Xt\). For each s let I be any one interval in
\([.1,.5+(T+1)c]\), of length \(w\) (both may depend on s). The following estimate is meant **in aggregate**: the positive part of the excess of the left side over a sufficiently large absolute constant times the right side, summed over the indicated s and multiplied by L, tends to zero:
\[
  \sum_{y\in I}
        |a_{s,t}-\pi(s)/\phi(t)|
       \ \ll\ \pi(s)\,(Kc)^2 K\,(w+1/L).                           \tag{3}
\]
This convention also permits a bounded number of uses per s and any bounded multiplier at fixed cutoffs, by taking suprema before summation. It is not a claim of a relative estimate for each individual modulus.

We give details of the shortening in (3). It is important not to delete the restriction on y when summing the unweighted modulus in LD61. On any interval as above, if every prime of t lies in \((Y,X^B]\) or above \(X^\chi\) with \(\chi=.002\), the sum of \(1/\phi(t)\) is
\[
                  \ll (w+1/L)(1+B/c).                             \tag{4}
\]
Insert \(y=\sum_{p\mid t}\log_Xp\) on squarefree t, which is bounded below by .1; the marked prime costs \(O(w+1/L)\) by Mertens, and the unmarked Euler product is \(O(1+B/c)\). Repeats can be omitted at a total negligible cost at fixed cutoffs. The same bound holds with no restriction on t using \(B=1\). Thus if \(Kc\) exceeds a sufficiently small absolute constant the crude R97s (2) proves (3), since \(st\le X^{.56}\); the implied constants may depend on the absolute input constants.

In the other case use R97u §2 with the longer allowance
\(\lambda'=T+1+\lceil b/(2c)\rceil\) in place of its long-side parameter. Set
\[
 d_*=(1-b)/2-y+v/2,\quad
 v=\max(\{0\}\cup\{\log_X p:p\mid t,\ p\le X^\chi\}),\quad
 l=\lfloor(d_*)_+/c\rfloor.
\]
On this band \(v\le b+2(T+l+2)c\), so (4) costs \(O((w+1/L)(K+l))\). For \(l\ge32\) the two signs in R97u (2)–(3) give a cost per unit model mass
\(O((Kc)^2 B_l^*)\) with a polynomially weighted factorial tail, and an additional capped error smaller than any power of c. To see the stated factor, at order i the width is \(O((K+i)c)\); the first order used is \(\min(N,\lfloor l/16\rfloor)\), \(N=\lfloor a/(16c)\rfloor\) for a small absolute a. The price of the initial difference is already bounded by the factorial tail at this order. This sums to (3). The \(l<32\) positive parts, and the negative parts with total micro-product exponent at least \((64+2\lambda')c\), follow with the same factor and no factorial localization from R97u and LD61 §3.

For the remaining negative parts use exactly LD61 (4)–(6). In its notation \(t=D l'\), D the product of the factors through \(X^\rho\), \(\rho>0\) a small absolute constant, and \(\log_XD<(64+2\lambda')c\). Intersect the interval for \(\log_X l'\) with \(I-\log_XD\) **before** using LD61 (2). For fixed multipliers the free modulus \(q=l'/f\) still runs over just one interval; its lower endpoint remains above \(X^{.48}\) on taking the small absolute cutoff on \(Kc\) as in LD61. Even if the maximizing interval varies with s, a fixed combined small modulus has at most a divisor power of splittings. In LD61 (7) the harmonic main term is proportional to the logarithmic interval length times the upper-sieve mean \(O(1/(\rho L))\); it is therefore \(O(w+1/L)\), instead of \(O(c(1+\lambda'))\). The harmonic summation error remains power-saving. The D Euler product costs \(O(1+\lambda')=O(K)\); the nonnegative excess sequence has ordinary mass \(O((Kc)^2)\). This proves (3). Grouping s by \(\lfloor b/c\rfloor\) uses only finitely many classes at fixed c. The standard relative \(O(1/L)\) from the prime count can be included in the aggregate remainder since \(L\sum_s\pi(s)\ll_\sigma 1\) on this restricted sample. All log-power errors in this argument are aggregate errors.


## 3. Integrating the sharp and smoothed cells

Use \(x_q=\log_X q\) and \(v_s=\log_Xs\). On the sample above \(X^\sigma\) one may use \(\log_X d\) instead of \(\log_n d\). Indeed their difference is \(O(1/L)\). For smooth cuts a Lipschitz estimate at fixed cutoffs suffices, since the normalized total divisor mass is bounded by R97u §4 at \(\sigma\). In the sharp case the endpoint error is bounded on intervals of width \(O(1/L)\) for t after writing \(d=u t,\ u\mid s,\ P^-(t)>Y\). The crude R97s (2), (4) above and \(L\sum\pi(s)\ll_\sigma1\) make the total negligible, **even for the chosen positions per s**. Strict and non-strict cuts are equivalent only in this restricted argument. The same estimate allows any endpoint equality on this sample in the following reflection:
\[
 \lambda(n)D_s(n)=-\sum_{d\mid n}\mu(d)
        F_s^*\!\left(\frac{\log_n d-(1-a_s)}{\epsilon c}\right),
 \qquad F_s^*(v)=1-F_s(-v).                                       \tag{5}
\]
Indeed \(n\) is squarefree, \(\lambda(n)\mu(d)=\mu(n/d)\), and the total sum of \(\mu\) on its divisors is zero. Use \(\log_n\) before freezing the cuts. For the sharp case the new cut includes equality. The discarded nonsquarefree terms have not been reflected. We may now prove the estimates for \(e=0\).

For nonempty s with least factor p, \(x=\log_Xp\), the function to be used at \(y=\log_Xt\) is
\[
   H_s(y)=\sum_{u\mid s}\mu(u) F_s((y+\log_Xu-a_s)/(\epsilon c)).
\]
Use the analogous strict step for a sharp cut. The action on t uses coefficients \(\mu(t)H_s(y)\). This function vanishes below \(a_s-b-\epsilon c\) as well as above \(a_s+\epsilon c\). For the **model** sum the variation in y is bounded at fixed \(\sigma,c\). Consequently, in summing \(\mu(t)/\phi(t)\) on rough t, we can use the Stieltjes measure of \(\rho(y/c)\), including its unit atom at 0, where \(\rho\) now denotes Dickman's function. This is R97t §§3–4 or R97v (6); the error tends to zero uniformly by compactness of the endpoint range, the fixed bound on orders and uniform convergence of each cumulative prime-factor integral (with the atom treated separately). On the displayed support the atom is absent and the density has size \(O_N(c^N)\) for every fixed N. Thus an interval of width w carrying coefficients of modulus at most M contributes at most \(O_N(c^N w M)\) there, plus the error on the original whole function. For the true-minus-model part (3) gives \(O((Kc)^2 K w M)\) after the row mass \(\pi(s)\) is factored out, with vanishing aggregate remainder. When \(s=1\), the model integral on the full step or smooth function is \(O_N(c^N)\) by partial summation against \(\rho\); the absolute discrepancy over t through the endpoint is \(O(c^2(1+T)^3)\) in H units by LD61 (1), \(R_{\rm there}=1,\lambda'=T+1\). We used \(L\pi(1)\ll1/c\).

For the nonempty s we have \(L\pi(s)\ll 1/(c\phi(s))\) at fixed \(\sigma\) for X sufficiently large (the product of corrections on its own factors tends to 1 uniformly). Also
\[
                K^3\ll (1+T)^3 \exp(b/c).
\]
Hence after removing the common factor \(c^2(1+T)^3\), it suffices to sum the following costs:
\[
   \frac{R^{\omega(s)}e^{b/c}}{\phi(s)}
       \ \times\ \sum_{\rm intervals} M\,\frac wc .                \tag{6}
\]
There can be a sum of functions on overlapping intervals: use (3) and the model estimate before combining. The analysis of the total of (6) uses Mertens at fixed \(\sigma\) and then bounds independent of \(\sigma\).

**Case A: no recorded prime has \(x_q\le\epsilon c\)** (includes all sharp records). Pair the two terms differing by p. For each of the \(2^{\omega(s)-1}\) pairs the support is of width at most \(x+2\epsilon c\le3x\); the bound on the coefficient is \(O(1)\). For a sharp cut the width is just x. With \(v=x/c\) and the other primes unordered, the j-label cost with the R factor omitted is at most an absolute multiple (depending on the fixed smoothness bound when used) of
\[
                2^j\int_0^1 e^v
                \frac{\big(\int_v^1 e^u\,du/u\big)^{j-1}}{(j-1)!}dv
             \ll 2^j,                                             \tag{7}
\]
exactly the convergent integral of R97w (7). On retaining R and summing j, the lower limit is at least \(\epsilon\), and the bound is \(O_R(\int_\epsilon^1 v^{-2R}dv)\), since \(\int_v^1(e^u-1)du/u=O(1)\). In the sharp case take \(R<1/2\).

**Case B: at least one prime has \(x_q\le\epsilon c\)**. Put \(s=s_0s_1\) with \(s_0\) comprising these primes. At each of the \(2^{\omega(s_1)}\) divisor translates from \(s_1\), take the full finite difference in the primes of \(s_0\). It is supported on an interval of width at most \(2\epsilon c+\log_Xs_0\), since the constant part cancels. Order the distinct factors of \(s_0\) by increasing size and put \(u_i=x_{q_i}/(\epsilon c)\). By the fundamental theorem of calculus on the first \(\min(m,\omega(s_0))\) factors, then trivial differences, its modulus is bounded by
\[
           C_m 2^{\omega(s_0)}\prod_{i\le\min(m,\omega(s_0))}u_i .
\]
The factors of \(s_1\) in (6) therefore cost \(O_R(\epsilon^{-2R})\) by the tilted Euler product. The factors of \(s_0\) cost \(O_{m,R}(\epsilon)\). Indeed, absorb \(2+\sum u_i\) and the tilt into a fixed constant times \(\prod e^{2u_i}\). Up to order m each \(u_i\) cancels a reciprocal and the resulting integrals are bounded. Beyond m, after fixing the m-th smallest \(u\), the remaining Euler sum is \(O_R(u^{-2R})\), and the first \(m-1\) factors cost \(O_m(u^{m-1})\); the integral \(\int_0^1 u^{m-1-2R}du\) converges by assumption. The product of the two costs is \(O_{m,R}(\epsilon^{1-2R})\), absorbed by (1).

These arguments only use bounds on functions of the record before taking limits. For example signs, positions or functions can all be selected afresh on every finite X. No independence of two true complementary factors was used.

## 4. Reinstating the small primes and the large records

We provide details because the variable positions make it unsafe to discard a tail merely using a bound for one fixed cut. In this section use **distinct** factors in increasing order, even on nonsquarefree records. Write
\[
 {\cal W}_{u}(s)=(2R)^{\omega(s)}
    \prod_{i\le\min(m,\omega(s))}\frac{\log q_i}{u L},
 \quad q_i\text{ the distinct factors of }s,\quad P^+(s)\le X^u .
\]
For \(uL\ge\log\sqrt3\), \(0\le A\le A_0\) and \(A/(uL)\le1/10\), the following uniform moment bound holds on odd s:
\[
   \sum_s {\cal W}_{u}(s)e^{A\log_Xs/u}\,\pi_u(s)\ll_{A_0,R,m}\frac1{uL}.
                                                                    \tag{8}
\]
Here \(\pi_u\) is the exact-power model at this cutoff. To prove it multiply the summands by \(uL\) and remove the common survival factor by Mertens. The local weight for a prime q present at any positive power, before the product of up to m small factors and the \(2R\) per prime, is
\[
 \frac{(q-1)^2}{q(q-2)}\frac{q^{A/(uL)}}{(q-1)(1-q^{-1+A/(uL)})}
      =\frac{q^{A/(uL)}}q+O(q^{-1.8}).
\]
Indeed \(\pi_u(q^k)\) relative to the empty record has local ratio \((1-1/q)/((1-1/(q-1))\phi(q^k))\). The sum of the differences from \(1/q\) is bounded in terms of \(A_0\), using \(\sum_{q\le X^u}(\log q)/q\ll uL\). Thus the Euler cost above the m-th smallest normalized exponent v is \(O_R(v^{-2R})\) with the fixed tilt allowed. On a halving range of v, each of the first m primes after multiplying by its normalized exponent costs \(O_{A_0}(v)\) up to that endpoint by Mertens. Summing \(v^{m-2R}\) gives (8), and the part having fewer than m factors is even simpler. At fixed u the part with least \(q\le X^\sigma,\ \sigma\downarrow0\) is \(o_{u,A_0}(1/(uL))\) in that order of limits: each fixed dyad has a factor \(O(\sigma/u)\) if \(m>1\), and the dyads themselves have a summable majorant. For \(m=1\) simply start below \(\sigma/u\). This is a bound for nonempty records.


Let \(\xi=1/24\). For \(b\le\xi\) in (1) apply the same differentiation bound in the **entire** small part at u=c. The normalized weight including the R factor is bounded pointwise by
\[
        C_m\epsilon^{-m}{\cal W}_c(S)\,2^{1/c},
\]
since the remaining number of primes is at most \(1/c+O(1/L)\) and \(\log n\ge L\). A constant factor 2 is harmless. By R97s (2) with \(t=1\), a record in this range has true mass \(\ll L\pi(s)\). Thus the part with \(P^-(s)\le X^\sigma\) disappears by (8) as \(\sigma\) decreases **at fixed** \(c,\epsilon\). All repeated-factor samples are covered by this argument or by the negligible large-square error in §2. In particular the positivity or exact parity of any omitted terms was not needed.

For \(b>\xi\), the following absolute bound suffices for every fixed M:
\[
      \limsup_X[1_{S>X^\xi}\,{\cal W}_c(S)] \ll_{R,m,M}\exp(-M/c).    \tag{9}
\]
Here is the weighted form of the descent in R97u §5. Take the first \(u=c/2^j\), \(j\ge1\), for which \(s'=S_{X^u}\le X^\xi\); the notation denotes the small part through \(X^u\). Necessarily \(2uL\ge\log3\). For \(uL\) above a sufficiently large fixed constant, bound \({\cal W}_c(S)\) by \({\cal W}_u(s')\max(1,2R)^{2/u}\): increasing the denominator of a factor and adding another factor at most 1 never increases the product of the m smallest fractions. If \(s'>X^{\xi/2}\), use R97s (2) at u with \(t=1\) and (8) with \(A=A_0\); this costs \(O(u^{-1}e^{-A_0\xi/(2u)})\) before the indicated multiplier. If \(s'\le X^{\xi/2}\), choose a product t with multiplicities of \(\lfloor\xi/(5u)\rfloor\) primes from \((X^u,X^{2u}]\) dividing n. There are more than \(\xi/(4u)\) factors in this band since the preceding small part exceeded \(X^\xi\). Now \(s't\le X^{\xi/2+2\xi/5}\), and R97s (2) applies. The harmonic sum for t with tilt \(e^{A_0\log_Xt/u}\) is bounded in terms of \(A_0\) by Mertens on this band and geometric series for prime powers. The tilt gains at least \(\exp(-A_0\xi/(6u))\). Sum the \(s'\) term by (8) at zero tilt. Choosing \(A_0\) sufficiently large in terms of \(M,R\) pays the multiplier and the geometric sum down to \(uL\ge10A_0\). If \(uL<10A_0\), then the preceding small part exceeding \(X^\xi\) consists only of primes bounded by \(e^{20A_0}\). At least one of this fixed finite list occurs to a power whose size exceeds \(X^{\xi/\pi(e^{20A_0})}\), where \(\pi\) in this exponent is the prime counting function. Counting multiples pays for all the weights since \(\max(1,2R)^{\omega(n)}=X^{o(1)}\). This proves (9). Applying it with M large compared with m pays \(\epsilon^{-m}2^{1/c}\) and proves (1).

For sharp cuts with \(b\le\xi\), pair at the least factor even if there are powers. For each of the at most \(2^{\omega(s)-1}\) translates the part of a divisor above Y lies in an exponent interval of width \(x+O(1/L)\) above .1. R97s (2) and (4) with \(B=1\) bound the lost sample with \(P^-(s)\le X^\sigma\) by a constant depending on c times
\[
              L\sum_{P^-(s)\le X^\sigma}
                     (2R)^{\omega(s)}\frac{x}{c}\pi(s).
\]
Here \(x=\log_XP^-(s)\ge(\log3)/L\), so no uniformity in a vanishing interval was needed beyond (4). This tends to zero in the two limits by (8) with \(m=1\). For the single-order assertion use \(R=1/4\) in this last removal only, at fixed j, and then (7). This proves (2).

## 5. Failure at the sharp endpoint without the product cutoff

Take \(T=1,\ \epsilon=0,\ R>0\), with c fixed and small. It suffices to force a large number of genuine rows in which the recorded identity itself contains a squarefree divisor u with
\[
                   .5-c/32<\log_Xu<.5-c/64.                        \tag{10}
\]
Fix \(N=\lceil1/c\rceil\). One may choose N disjoint open exponent intervals inside \((c/3,2c/3)\), one for each prime of u, such that every choice satisfies (10). Indeed the mean \((.5-3c/128)/N\) is interior; choose distinct nearby points averaging to this value and shrink all the intervals. Their Mertens masses are positive and their product depends only on c.

Fix \(\tau>0\) sufficiently small in terms of c and \(0<\sigma<\tau\). Count
\[
    n=u p k,\qquad X^\sigma<p\le X^\tau\ {\rm prime},
    \qquad P^-(k)>X^\tau,\qquad P(n+h)=1
\]
on the original dyad. For a fixed sufficiently large absolute sieve order M, the R97s §2 block lower \(U_M-V'_M\) on k has model at least half its full survival; its modulus support with up attached has exponent
\(<.5-c/64+(4M+7)\tau<.5-c/128\) on choosing \(\tau\) small. Ordinary Bombieri–Vinogradov therefore gives a lower bound for the normalized count of representations
\[
          \gg_c\ \sum_u\frac1{\phi(u)}
                     \sum_{X^\sigma<p\le X^\tau}\frac1{p-1}
               +o_{X;c,\sigma,\tau}(1)\ \gg_c\ \log(\tau/\sigma)
                   +o_{X;c,\sigma,\tau}(1).
\]
The odd input requires the usual coprime h condition on odd moduli, which is automatic; the output prime itself enforces odd n. The model survival on k is \(\gg1/(\tau L)\) and after multiplication by \(L/\mathfrak S\) is bounded below uniformly in \(\sigma\). The combined modulus permits only a fixed divisor-power multiplicity, so the BV step follows also with the lower coefficients by Cauchy as in R97s. Repetitions are negligible at fixed \(\sigma\). Here p is unique, and there are at most \(2^{2/\tau}\) choices of u per n at large X; \(\tau\) was chosen once in terms of c. The same lower bound with a different positive constant holds for the actual rows.

Membership in the union of these rows (prior to removal of repetitions above Y) is detectable from S. Every such n has at most \(1+2/\tau\) factors, and every prime factor exceeds \(X^\sigma\). For each eligible s select one u in (10) as above. On these rows all other divisors \(d\ne u\) satisfying \(u/2\le d\le2u\) together make an \(o_{X;c,\sigma,\tau}(1)\) contribution to the normalized count, even with bounded multiplicities. Indeed on each of the finitely many fixed-order simplexes with coordinates above \(\sigma\), equality of the sums of two distinct subsets defines a null hyperplane. The width here tends to zero: cover first by fixed boxes of arbitrarily small total ordinary measure and apply the true fixed-box upper bound in [LD11 §3](../../round89/long-divisors/odd.md), via [R76c](../../round76/correlation/cap.md), as used in [LD12 §3](../../round89/long-divisors/riesz.md). Only orders at least three occur. There are finitely many subset choices; the discarded repetitions were already negligible. This argument does not use any asymptotic for fixed orders from a theorem on growing orders.

Now vary the cut for each eligible s between
\[
              a_-=\frac{\log u}{\log(2X)},\qquad
              a_+=\frac{\log u}{\log X}.
\]
Both are admissible. For every \(X<n\le2X\) the difference of the two strict steps includes u, and any other divisor in the difference lies in the negligible band just proved. Hence for \(e=0\) the difference between the two signed sums on this record is \(\mu(u)[1_{S=s}]\) up to errors whose absolute sum tends to zero on these records. For \(e=1\) use the reflected cut positions \(1-a_+,1-a_-\) and (5), with non-strict inequalities. A possible equality for u at \(n=2X\) costs at most a single integer over all records. The maximum of the two absolute values is at least half the absolute difference in each case. Finally \(R^{\omega(s)}\ge\min(1,R^{1+2/\tau})\) on these rows. The resulting lower bound is a positive multiple, depending on \(c,R\) but not \(\sigma\), of \(\log(\tau/\sigma)\) in liminf in X. Send \(\sigma\) to zero.

This is a genuine distinction between a common sharp threshold and taking an independent maximum at every record, even when all individual cuts are within c of the middle on a fixed exponent scale. It does not assert that any fixed test used in (1) has a nonzero prime surplus.

A finite companion [reflect97.py](reflect97.py) checks the reflection, record split, derivative bounds and the necessity of treating a nearest recorded divisor separately; it is not an analytic input.
