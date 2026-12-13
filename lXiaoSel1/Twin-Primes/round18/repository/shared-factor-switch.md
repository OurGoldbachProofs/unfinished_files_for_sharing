# R18b · Change the sign of the rough kernel, keeping a genuine old prime and one of its large factors

**Paper deduction.** The marked part uses the uniform formula in [R18 congruent extensions, §§1–3](../lead/congruent-extensions.md), hence [Hughes v1, Theorems 36 and 12](https://arxiv.org/html/2612.15815v1#S10), not independently reproved here. The other upper estimates need only ordinary BV and the linear sieve. We do not obtain an upper bound less than one for the original sign ratio. We quantify what must vanish if the ratio is to tend to one. In particular a positive retention fraction in §4 would be a genuine parity saving but would still not by itself prove the twin-prime conjecture.

## 1. A common factor at the same scale

Keep \(a=.265,\ L=\log X,\ H=S X/L^2\), and the original \(T=B_{\rm twin}+C_2+C_3,\ D=C_2-B_{\rm twin}-C_3\). Here h is in \((X,2X]\), \(P^-(h)>X^a\), and \(h+2\) is prime. Write an old two-factor hit \(h=rq\) with r the smaller prime. We retain old hits with
\[
       a<u=\log r/L\le .468.
\]
Fix any \(b>0\) and partition \((X,2X]\) into \(J=\lceil L^b\rceil\) equal half-open cells \(I_j\). In the same cell as h, form
\[
 {\cal U}_{r,j}=\{m=r p_1 p_2\in I_j:\quad
             p_1<p_2\ {\rm primes},\quad p_1>X^a,\quad p_1,p_2\ne r\}.
\]
For a modulus \(d\le L^b\), restrict to \({\cal U}(h,d)=\{m\in{\cal U}_{r,j}:m\equiv h\pmod d\}\).

For any fixed \(0<\eta<1/2\), take the **even** k amongst the two choices of [R18](../lead/congruent-extensions.md) at exponent B there equal to b, and accuracy \(A>2b+10\). Write
\[
 Z_d(m)=
 \frac{\sum_{v\in{\cal V}_k(d,1)}\theta_{\mathbb P}(vm+2)}
      {S_d |{\cal V}_k(d,1)|}.
\]
Then, apart from \(o(H)\) old hits, **for every** \(d\le L^b\), all but an \(o(1)\) proportion of \({\cal U}(h,d)\) have \(Z_d(m)=1+o(1)\). In particular on each such m there are \(\gg Q/(\varphi(d)L^{1+\eta})\) genuine primes \(vm+2\). These obey
\[
 |m-h|\le X/L^b,\quad vm+2\equiv m+2\equiv h+2\pmod d,\quad
 \gcd(m,h)=r,\quad \lambda(h)=1,\quad \lambda(m)=\lambda(vm)=-1.
\]
The congruence and the small displacement concern different quantities: **m**, not vm, is near h. Both h and m have all prime factors \(>X^{.265}\). Unlike merely changing the parity of the multiplying label, the sign of the **rough kernel itself** has been reversed. The new true prime is \(vm+2\), not necessarily \(m+2\). Here \(v>1\) is an even-length product of distinct primes, \(P^-(v)>\exp(L^\eta)\), and \(v=X^{o(1)}\). The original prime \(h+2\) is present throughout.

There are more than \(.027H\) such old rows for all sufficiently large X **if** \(B_{\rm twin}\le.01H\). Indeed [R16](../../round16/repository/fourth-mark.md) gives \(T>.87048H\) and [R6](../../round06/sieve/r6-parity-axis.md) gives \(C_3<.320021H\). The balanced part of \(C_2\), where the smaller prime exceeds \(X^t\), has the upper bound
\[
         C_2(>t)\le \left(4\log\frac{1-t}{t}+o(1)\right)H
                 \quad (.450\le t\le .468).                   \tag{1}
\]
For this, apply the ordered two-prime box proof of [R17 §2](../../round17/lead/polylog-dilations.md) to \(rq+2\), including the lower cut \(r,q>X^t\), and with multiplier 1. Specifically that proof's product BV estimate takes no multiplier in the input sequence and the residue \(-2\) is reduced at every odd modulus; the dimension-one sieve through \(X^{.2}\) gives the coefficient 4. The mass in \(X/L\) units is the ordered density \(\int_t^{1/2}du/(u(1-u))\); repeated prime squares cost \(O(\sqrt X)\). At .468 the coefficient in (1) is below .512701. Subtract these bounds from T, allowing also the \(o(H)\) exceptional set.

## 2. Why matching each old row does not exhaust the marked estimate

Write \(Y=X/r,\ \Delta=Y/J\). Uniformly in r, j and the indicated unit class of \(p_1p_2\) modulo d, we have
\[
 \#{\cal U}(h,d)=(g(u)+o(1))\frac{\Delta}{\varphi(d)L},\qquad
 g(u)=\frac{1}{1-u}\log\frac{1-u-a}{a}.                          \tag{2}
\]
Here \(q\) and r are larger than d. To verify (2), first take \(X^a<p_1\le\sqrt Y\). Then \(p_2\in (I_j/r)/p_1\) is larger than \(p_1\), and must be in one reduced class. Uniform prime SW at the two endpoints gives, for fixed arbitrary F,
\[
 \frac{\Delta}{\varphi(d)p_1 L(1-u-\log_X p_1)}(1+O(1/L))
                  +O_{b,F}\left(\frac{Y}{p_1 L^F}\right).
\]
All scales are positive powers of X; choose F larger than \(2b+5\). Sum by the PNT / Mertens, obtaining the integral \(\int_a^{(1-u)/2} dt/(t(1-u-t))=g(u)\). For \(\sqrt Y<p_1\le\sqrt{2Y}\) forgetting order gives the same upper bounds but the reciprocal prime mass is \(O(1/L)\), so this is an error only. Excluding r costs \(O(Y/r+1)\). This proves (2), including its d=1 version, with positive uniform lower constant since \(1-.468-2a=.002\).

For each m in the rough interval put
\[
 E(m)=\max_{d\le L^b}
       |Z_d(m)-1_{(m+2,d)=1}|.
\]
By [the R18 uniform formula](../lead/congruent-extensions.md), \(\sum_m E(m)\ll X L^{-A}\). On each \({\cal U}(h,d)\) the indicator is one since \(h+2\) is a large prime. For a fixed r there are \(O(Y)\) old rows even before imposing primality; (2) bounds the reciprocal of each new population by \(O(L^{1+2b}/Y)\). Thus
\[
 \sum_{h\ {\rm retained}}
     \max_{d\le L^b}\frac1{\#{\cal U}(h,d)}
        \sum_{m\in{\cal U}(h,d)}|Z_d(m)-1|
       \ll L^{1+2b}\sum_m E(m)=o(H L^{-2}).                      \tag{3}
\]
In the first inequality enlarge to all three-factor m divisible by each fixed r; every m has at most three such labels. No modulus count is lost because the maximum error was available **before** the enlargement. Two applications of Markov, e.g. with old-row threshold \(L^{-2}\) and new-row threshold \(L^{-1}\), give the assertion of §1.

## 3. A price that pays each unmarked triple at most once

For \(d=1\) set \(Y_1(m)=L1_{\mathbb P}(m+2)/S\). Use the descending weight W on \(a<u\le.468\):
\[
\begin{array}{c|ccccc}
 \text{right endpoint of interval}&.450&.455&.460&.465&.468\\
 W(u)&.030&.023&.015&.0075&.003
\end{array}
\]
The first interval starts just above a; all left endpoints are open, right endpoints included. Define the two nonnegative totals over the same retained old hits, **including any exceptions in (3)**,
\[
 M=\sum_{h} W(u)
   \frac{\sum_{m\in{\cal U}_{r,j}} Z_1(m)}{\#{\cal U}_{r,j}},
 \qquad
 U=\sum_{h} W(u)
   \frac{\sum_{m\in{\cal U}_{r,j}} Y_1(m)}{\#{\cal U}_{r,j}} .
\]
Here M uses the tilted true prime \(vm+2\), U the unmarked true prime \(m+2\). By (3), \(M=\sum_h W(u)+o(H)\). On the other hand,
\[
                         U\le 4 C_3+o(H).                     \tag{4}
\]
To see this, let \(N_{r,j}\) count the old hits in each cell for fixed r. We have the uniform estimate
\[
 N_{r,j}\le \frac{(4+o(1))S\,\Delta}{(1-u)^2 L^2}.
\]
Use ordinary prime BV at the two endpoints of \(I_j/r\) to sieve primes q by \(rq+2\). More explicitly, for any fixed small \(\epsilon>0\), through \(Y^{.2}\) at level \(Y^{1/2-\epsilon}\), every odd sieve prime is below r (since \(u>.265\)), so the local density is \(1/(p-1)\). The residue \(-2\bar r\) is reduced at each modulus. BV gives arbitrary inverse-log savings in Y, hence also against \(\Delta=Y/J\) for fixed b. The unsieved count is \((1+o(1))\Delta/\log Y\) uniformly by the PNT. The linear upper sieve as in R17 gives \(2/(1/2-\epsilon)\) times \(S\Delta/\log^2Y\); now send \(\epsilon\downarrow0\). The statement is a uniform limsup, not an endpoint claim at level \(1/2\).

For each genuine m with \(m+2\) prime the multiplier paid in U at its r-label is therefore at most
\[
          4\,W(u)/\omega(u)+o(1),\qquad
 \omega(u)=(1-u)\log((1-u-a)/a),
\]
by (2). The sum of \(W(u)/\omega(u)\) over eligible labels in a single m is at most 1. Indeed \(\omega\) decreases. If all eligible exponents are \(\le.4\), use \(3(.030)/\omega(.4)<1\). If one exceeds .4, the other two are \(\le.335+O(1/L)\) by total degree and the least-prime cut. The large label has ratio \(<.78\) by checking each right endpoint, and \(.78+2(.030)/\omega(.335)<1\) with strict margin. This proves (4).

## 4. What saturation would force, and what is not proved

Put \(x=(T-D)/(2T)=(B_{\rm twin}+C_3)/T\). Let \(t_i,w_i\) denote the successive right endpoints and weights above with \(w_6=0\). The step representation, (1), and \(T/H>.87048\) give
\[
 \frac{M}{T}\ge
 \sum_{i=1}^5(w_i-w_{i+1})
       \left(1-x-\frac{4\log((1-t_i)/t_i)}{.87048}\right)+o(1)
 >.00671-.030x+o(1).
\]
The rational checks are in [swap_check.py](swap_check.py), using the positive series for each log with the geometric upper tail. Hence if \(D/T\to1\) on any sequence, M remains \(\gg T\) there and \(U/M\to0\). More quantitatively, **if** \(U\ge \xi M-o(H)\) for a fixed \(0<\xi\le1\) along unbounded X, then
\[
       D/T\le1-\frac{2(.00671)\xi}{4+.030\xi}+o(1)
           \le1-.0033\,\xi+o(1).
\]
This asks only for positive retention of genuine unmarked, shared-r, opposite-kernel hits rather than their full asymptotic. It is **not proved here**. Even retaining 100% in this test would not alone reach the earlier twin threshold .264. In particular the marked law, whose analytic input needs a growing product v, must not be extrapolated to the single multiplier 1.
