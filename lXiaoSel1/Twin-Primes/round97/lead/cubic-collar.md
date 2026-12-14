# R97z.5 · A cubic loss and a signed density on a wider collar

Keep the genuine fixed shift \(h=\pm2\) one direction at a time, and the
**same** variables as in [R97z.2](bilateral.md): \(n=qm\sim X\),
\(L=\log X,\ \ell=\log L,\ H=\mathfrak S X/L^2,\ P=1_{\mathbb P}\),
\(Y=\exp(L^\kappa)\), \(c=L^{\kappa-1}\). Use the smooth f of
[R97r](smooth.md), \(R(r)=\sum_{d\mid r}\mu(d)f(\log_X d)\),
\(C^*(q)=\mu(q)(\sum_{r\mid q}R(r)^2-2)\),
\(U_X=H^{-1}\sum_{n\sim X}P(n+h)(-1)^{\Omega(n)}R(n)^2\).
For \(0<\alpha,\kappa<1\) fixed, put
\[
 \begin{split}
 M_{X,\alpha,\kappa}
  &=\frac1H\sum_{\substack{qm\sim X,\ \mu^2(qm)=1,\ P^-(qm)>Y\\
                 q>\sqrt X\exp(L^\alpha),\ q\ {\rm composite}}}
                          C^*(q)P(qm+h),\\
 T_I(F)&=\frac1H\sum_{\substack{qm\sim X,\ \mu^2(qm)=1,\ P^-(qm)>Y\\q\in I}}
                          C^*(q)F(qm+h),\\
 I&=(\sqrt X\exp(w_1),\sqrt X\exp(w_2)],\quad
                   -L^\alpha\le w_1\le w_2\le L^\alpha .
 \end{split}
\]
A prime q in this interval has \(R(q)=1\), so contributes zero.
The \(m=1\) part of M stays included. Use either \(h_0=\kappa\), or
if \(\kappa<1/2\) optionally \(h_0=1/2\) with the additional preprint input
[Hughes v1, Theorems 12 and 36](https://arxiv.org/html/2612.15815v1#S10)
as in R97z.2 §4. Set \(a=\max(\alpha,h_0)\).

**Claims.** Uniformly in these intervals, for every \(\epsilon>0\),
\[
 \boxed{\displaystyle
 T_I(P)=\big(J_f+O_f(c+L^{\alpha-1})\big)\frac{w_2-w_1}{L}
               +O_\epsilon(L^{3a-2-h_0+\epsilon}),}                \tag{1}
\]
where \(J_f=-\mathcal K_f'(.5)\in[5.0264068087069991,5.0264068087069992]\);
\(\mathcal K_f=g*g\), \(g=-f'\) on the positive half-line, zero to the left.
The constants may depend on all fixed exponents and f.
Consequently
\[
 \boxed{\begin{array}{ll}
  2\alpha<1+h_0,\ w_2-w_1\asymp L^\alpha:
       &T_I(P)\sim J_f(w_2-w_1)/L,\\
  3\alpha<2+h_0:
       &M_{X,\alpha,\kappa}=U_X+\mathcal K_f(.5)+o(1).
 \end{array}}                                                     \tag{2}
\]
For the second conclusion the original \(\liminf\) lower bound on
\(M+(1+z^2)B_X\) in [R97y](deconvolve.md) transfers unchanged.
Thus for the **same** \(0<\kappa<1/3\), the longer interval terminates
at any fixed \(\alpha<(2+\kappa)/3\), or \(\alpha<5/6\) with the optional
input. The asymptotic in the first line includes \(\alpha<3/4\)
with the latter input. These are **signed**, not absolute, statements.
The segment has positive leading sign whenever that asymptotic applies.
They are not an estimate at a fixed power above \(X^{1/2}\) and do
not suffice to give a positive twin-prime lower bound.

## 1. Improving the discrepancy before moving the least prime

We use the short-anchor notation of R97z.2 §2. Fix \(a<\eta<\tau<1\),
\(T=\exp(L^\eta),\ \Delta=L^{\tau-1}\); p is 1 or a prime in
\((Y,T]\). For each p allow \(\ell^{O(1)}\) choices of lists
\(\mathcal S_p\) of odd primes \(\le T\), containing all odd primes
through Y. Let \(I_p(b)\) indicate avoiding the list,
\(V_p=\prod_{s\in\mathcal S_p}(1-1/s)\), \(0\le u_p\le1\).
Both d,b are odd, \(pdb\sim X\), and d runs in a single interval
\(\mathcal J_p\) of logarithmic length \(w_p\) inside
\([\sqrt X T^{-3},\sqrt X T^3]\). The choices may depend on p and its
list. Write \(P_Y(t)=1_{P^-(t)>Y}/(\log t\prod_{p'\le Y}(1-1/p'))\).
We claim the first line of R97z.2 (3) with a **third** power:
\[
 \frac1H\sum_p u_p\sum_{d\in\mathcal J_p} I_p(d)
    \left|\sum_b I_p(b)(P-P_Y)(pdb+h)\right|
 \ll L\Delta^3\sum_p\frac{u_p}p(1+w_p)V_p^2+O_A(L^{-A}) .           \tag{3}
\]
The outer sum includes the list choices. Restrictions on d may be
added arbitrarily on the left. The Hölder convention for a nonnegative
\(W(pd)\) with \(\sum_{j\le2X}W(j)^k/j\ll_k L\) for all fixed positive
integers k is unchanged: a bound \(O(L^b)\) in the applications can
be replaced by \(O_\epsilon(L^{b+\epsilon})\) with the weight inserted,
using the \(O_k(L^{4+o(1)})\) moment bound from R97z.2.

Choose \(0<\rho<\min(.001,\xi/40)\), where \(\xi\) is from
[R97z.1 (3)](moving-wall.md). Expand the b sieve through
\(J=2\lceil\ell^2\rceil\) primes as in R97z.2 §2, with divisor e.
All \(pde\le\sqrt X\exp(L^\tau)\); prime-count endpoint shifts and
truncation tails cost arbitrary log savings. If d has a prime factor
in \(\mathcal B=[X^{10000\Delta},X^\rho]\), apply
[R97z.4 (1)](prime-tag.md) directly to P. Thus its main term is
R97z.2 (4) with numerator \(\pi_h=\sum_{n\sim X}P(n+h)\), which agrees
with the comparison for \(P_Y\) to arbitrary logarithmic accuracy there.
The number of representations of \(pde\) costs at most a fixed divisor
power times the list-choice bound. This part is finished **before**
opening any restriction on d.

The other d avoid the entire new band \(\mathcal B\), disjoint from
all lists. Let \(\widetilde U(d)\) be the block upper polynomial
\(U_1\) of [R97z.3 §1](first-term.md) on this band only (intersect
each block at \(X^\rho\) with the band). It is nonnegative, at least
one for d avoiding the band, and has squarefree divisors \(r\le X^{10\rho}\)
with coefficients bounded by one. In the independent model with
probabilities \(1/s\) its expectation is
\[
 \ll\prod_{s\in\mathcal B\ {\rm prime}}(1-1/s)\ll_\rho \Delta .
\]
Here the block prime reciprocal sums are uniformly bounded even at
the truncated edges, so the proof of the product bound in R97z.3
applies. In consequence
\[
 \sum_{d\in\mathcal J_p,\ d\ {\rm odd}}
       \frac{I_p(d)\widetilde U(d)}{\phi(d)}
       \ll_\rho (1+w_p)V_p\Delta+O_A(L^{-A}).                      \tag{4}
\]
Indeed \(d/\phi(d)=1+O(L/Y)\) on the indicated support. Replace
\(I_p(d)\) by its even upper Bonferroni polynomial through J.
Sum \(1/d\) over odd multiples of \(fr\), where f is the list divisor.
Since \((f,r)=1\), the main sum factors, with \(w_p/2\) times the two
expectations. The list expectation is \(V_p+O_A(L^{-A})\), and
reciprocal rounding costs \(O(X^{-.47})\) per divisor among at most
\(X^{10\rho+o(1)}\) terms.

Now use \(F=P+E\) of R97z.1 (1) on this remaining d set. The excess
main term is \(O(\Delta^2 X/L)\) times the density in R97z.2 (4),
which is \(\ll V_p/(p\phi(d))\). Hence (4) gives exactly the right
charge in (3). For the **actual** E term, first take positivity and
majorize the absence of the new band by \(\widetilde U(d)\).
No other arbitrary d restriction is retained here. Expand the d
and b lists to J and \(\widetilde U\) completely. Then \(d=frq'\),
the outer modulus is \(pefr\le X^{10\rho+o(1)}\le X^\xi\) and the
odd \(q'\) is free in \(\mathcal J_p/(fr)\subset[X^{.48},X^{.5+\xi}]\).
Thus R97z.1 (3) applies exactly as a **single unweighted interval**.
All splittings cost fixed divisor powers and the list-choice factor.
Restore the exact d list first and the e model next. This is the
same restoration as in R97z.2 §2: the extra \(\widetilde U\)
costs at most one divisor power, absorbed in the factorial tail
against harmonic divisor moments. The local probability for e is
\(\phi(pd)/\phi(pds)\), also when \(s\mid pd\).
This leaves the entire E mass times a factor
\(\ll V_p/(p\phi(d))\), summed with \(I_p(d)\widetilde U(d)\).
A second use of (4) completes (3). The free-variable estimate was
not used with weights on \(q'\).

## 2. Keep the discrepancy on both the common and changing intervals

The case without Hughes takes \(\theta=\kappa\) and regards every n
as sparse. In the optional case take \(\kappa<\theta<1/2\) arbitrarily
close to \(1/2\). Use the **unchanged** rich/sparse partition in
R97z.2 §§3–4, first on n, with the same four families, same smooth
square, two leg choices, shifted-prime normalization, Y and interval.
The rich part of \(T_I(P-P_Y)\) costs \(O(L^{-10})\) there; no new
uniformity in that input is needed. The squarefree cut can be removed
from each application of (3) at arbitrary log saving by the same
repeat argument, since the least prime exceeds Y.

For \(P^-(n)>T\) take \(p=1\) and sieve through T. By (3) with
the weight convention and Mertens the discrepancy costs
\(O(L^{3\tau-2-\eta+\epsilon'})\). Otherwise move the least prime
\(p\in(Y,T]\) as in R97z.2 §3. Each list excludes primes through p
and any forbidden octaves, after inclusion-exclusion enforcing a
prescribed sparse occupancy on n. There are \(\ell^{O(1)}\) lists
per p, \(V_p\ll1/(\log p+L^\theta)\). The assignments to \(n=pdb\)
give
\[
 C^*(d)1_I(d)+C^*(pd)1_{I/p}(d).
\]
On the intersection, the coefficient is
\(-\mu(d)\sum_{r\mid d}R(pr)^2\) with absolute value at most
\((\log_X p)^2 W(pd)\), as in R97z.2 (6). In particular this coefficient
is still independent of b. Use **(3) with its subtraction**, not a
bound by total mass, even on the intersection. The resulting cost is
\[
 \ll L^{1+\eta+\epsilon'}\Delta^3
       \sum_{Y<p\le T}\frac{(\log_Xp)^2}{p\log^2p}
     \ll L^{3\tau-4+\eta+2\epsilon'} .
\]
Here and below W may include the extra Fourier moment in R97z.2 (6).
On the two changes of membership the logarithmic widths are at
most \(\log p\). Use (3) with \(u_p=1\); the cost is
\[
 \ll L^{1+\epsilon'}\Delta^3
       \sum_{p\le T}\frac{1+\log p}{p(\log p+L^\theta)^2}
     \ll L^{3\tau-2-\theta+2\epsilon'} .
\]
All list-choice powers have been absorbed. Since \(\eta+\theta<2\)
and \(\eta>\theta\), taking \(\eta,\tau\) close enough to a,
\(\theta\) close enough to \(h_0\) and then \(\epsilon'\) small gives
\[
                  |T_I(P-P_Y)|\ll_\epsilon L^{3a-2-h_0+\epsilon}.   \tag{5}
\]
If \(\alpha\le\kappa\) one can also omit this pairing altogether:
choose \(a=\kappa\), use just the Y sieve and \(p=1\), and get
\(O_\epsilon(L^{\kappa+\alpha-2+\epsilon})\) even for arbitrary
coefficients on q bounded by \(1+\max_{d\mid q}|C^*(d)|\) in the
discrepancy. This last extension is **not** for the density in (1).

## 3. The ordinary interval, including short increments

By the ordinary CRT calculation in R97z.2 §2 with the Y list only,
\(T_I(P_Y)\) equals, to arbitrary log accuracy, the difference at
\(s_j=.5+w_j/L\) (upper minus lower) of the short model
\[
                 \frac{\pi_h}H V(Y)
                 \sum_{q\le X^s,\ P^-(q)>Y}\frac{C^*(q)}{\phi(q)}.
\]
The endpoint is \(X^s=X^{1/2+o(1)}\) and the CRT errors remain
\(X^{1/2+o(1)}\) in raw units. Apply [R97z.3 (9)](first-term.md)
to both ordinary sums: before multiplying by \(\pi_h V(Y)/H\) their
model is
\[
       -\rho_D(s/c)+\int_0^s F_c(u)\rho_D((s-u)/c)\,du .
\]
Here \(\rho_D\) is Dickman's function, zero at negative arguments;
the normalization factor is
\(b_X e^{-\gamma}/c+O_A(L^{-A})\), \(b_X=L\pi_h/X=1+O(1/L)\).
The initial term and \(u<.25\) have arbitrary log savings by the
factorial tail and \(c=L^{\kappa-1}\). For \(.25\le u\le.7\),
\(F_c(u)=-\mathcal K_f(u)+O_f(c^2)\) uniformly by
[LD66 §§3–4](../long-divisors/rough-window.md).

It matters here not to pay \(O(c^2)\) for **each** endpoint:
the unit-mass kernel \(k_c(t)=e^{-\gamma}\rho_D(t/c)/c\)
has total variation \(2e^{-\gamma}/c\) on the full real line,
jump at zero included. Thus convolution of the bounded \(O_f(c^2)\)
error (set to zero outside the stated interval) changes by at most
\(O_f(c|s_2-s_1|)\). For the smooth part one may extend
\(-\mathcal K_f\) smoothly from \([.25,.7]\) to a compactly supported
function, at arbitrary log cost here. Differentiate its convolution
and use the first moment c of \(k_c\). Uniformly between the endpoints
the derivative is \(J_f+O_f(c+L^{\alpha-1})\); multiplying by \(b_X\)
does not change this error. This proves (1) on combining with (5).

When \(\alpha<h_0\), \(3a-2-h_0=2h_0-2\) need not be less than
\(\alpha-1\) if \(h_0=\kappa>1/2\). In precisely that case use
the sharper unpaired estimate at the end of §2:
\(\kappa+\alpha-2<\alpha-1\). If \(h_0=1/2\) then
\(2h_0-2=-1<\alpha-1\). For \(\alpha\ge h_0\) the strict
inequality needed is \(2\alpha<1+h_0\). This proves the first
line of (2). For the second, if \(3\alpha<2+h_0\), (1) on
\(w_1=0,\ w_2=L^\alpha\) gives \(o(1)\). Subtract that interval
**once** from \(M(0)\) of R97z.3 (1) on the identical Y:
\(M(0)=U_X+\mathcal K_f(.5)+o(1)\). This proves the claim.
No meaning of an absolute sum over the original signed q interval is
assigned to this subtraction.
