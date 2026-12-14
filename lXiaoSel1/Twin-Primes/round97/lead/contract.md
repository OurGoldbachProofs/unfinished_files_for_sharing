# R97q · A single nonreal contraction and an explicit fixed-shift discrepancy

**Status.** This gives an unconditional inequality from existing inputs and an open sufficient estimate. It is not an estimate of the required size. It uses the original two integer endpoints; the comparison is a specified small-prime sieve on the very same interval. No real Liouville estimate or replacement of actual primes by a reference distribution is presumed. This is an alternative to [R97m.2](parity-square.md), not additional credit in that account.

## 1. The contraction

Fix either \(h=2\) or \(h=-2\) throughout. Write
\[
 L=\log X,\quad \mathfrak S_2=2\prod_{p>2}(1-(p-1)^{-2}),\quad
 H=\mathfrak S_2 X/L^2,\quad
 [A]_f=H^{-1}\sum_{X<n\le2X}f(n+h)A(n),\quad P=1_{\mathbb P},
 \qquad B_X=[P(n)]_P.
\]
Use \(\Omega\) with multiplicity and \(\omega\) without. Let
\[
 z=\frac{-1+i\sqrt{11/5}}6,\quad
 W_j=-\frac{\Im z^j}{\Im z},\quad
 a_X=\frac14-\frac{(\log L)^2}{L},\quad
 R(n)=\sum_{d\mid n}\mu(d)F(d),\quad F(d)=(1-\log_X d/a_X)_+,
\]
\[
 U_f=[W_{\Omega(n)}R(n)^2]_f,\qquad V_f=[R(n)^2]_f .
\]
For the **actual primes**, with \(m=.6001\) (or \(m=.6094\) with the stronger input),
\[
 \boxed{\quad U_P+\tfrac43 B_X\ \ge\ \frac{16m-4}{45}+o(1),
              \qquad U_P+\tfrac43 B_X\ \le\ \frac43+o(1).\quad}       \tag{1}
\]
The first threshold is .12448 (respectively \(>.12778666\)). The second inequality is not close enough. For instance \(\liminf_X U_P\le0\) would give \(\limsup_X B_X\ge .09336\) (respectively .09584).

The point is to keep the entire square just **inside** the half level and use a contracting completely multiplicative twist. Indeed \(|z|^2=4/45\), and
\[
 W_1=-1,\quad W_2=1/3,\qquad W_{j+2}=-W_{j+1}/3-4W_j/45,
 \quad W_3=W_4=-1/45,\quad |W_j|\le19/2025\ (j\ge5)
\]
by induction. In particular the third and fourth layers have the same small cost. By [R97m.2 §3](parity-square.md) (R75 or R95r-B and R76c for **both** directions) we have
\[
 M_X+B_X\ge m+o(1),\quad
 M_X=[1_{n=pq,\ X^{.265}<p<q,\ p,q\ {\rm prime}}]_P .
\]
The ramp is **exactly** 1 both there and on primes. Also \(V_P=4+o(1)\): expand the square; the moduli are \(t=[d,e]<X^{1/2}e^{-2(\log L)^2}\). The Bombieri–Vinogradov error is summable even after the weight \(\tau(t)^2\), by the usual Cauchy and divisor-moment argument (see §2). The main term is the odd-modulus calculation of [R97m §4](moment.md), no external marks, giving \(1/a_X+o(1)\); that calculation is uniform for one breakpoint in a compact interval bounded away from 0, and only the support of the error sum needs the displayed gap. Equivalently in the proof of R97m take the derivative \(a_X^{-1}1_{[0,a_X]}\) and excise fixed small strips around \(1/4\), then shrink the strips. We have used no distribution beyond the classical half level here. Consequently
\[
 -B_X+M_X/3-(V_P-B_X-M_X)/45\le U_P\le -B_X+(V_P-B_X)/3,
\]
giving (1).

## 2. Fixed local reference, including the progression errors

Take \(Y=\exp(\sqrt L)\) and, on \(m'\in(X+h,2X+h]\), put
\[
 P_Y(m')=\frac{1_{P^-(m')>Y}}{\log m'\prod_{p\le Y}(1-1/p)},\qquad
 D_X=U_P-U_{P_Y}.
\]
This is a **weight**, not a Boolean imitation of the primes. On the interval it is \(O(L^{-1/2})\). It has the following comparison for every fixed \(A,C>0\), some \(B=B(A,C)\):
\[
 \sum_{q\le\sqrt X L^{-B}}\tau(q)^C
 \left|\sum_{\substack{X<n\le2X\\q\mid n}}
                \big(P(n+h)-P_Y(n+h)\big)\right|\ll_{A,C} X L^{-A}. \tag{2}
\]
Even q give zero. For odd q the true prime count has main term \(\phi(q)^{-1}\int_X^{2X}du/\log(u+h)\) by BV at the fixed class h, with the stated summable error. To add the divisor weight, use Cauchy between the unweighted sum of absolute errors at a higher saving and the weighted sum using the trivial \(O(X\tau(q)/q)\) bound, since \(\sum_{q\le X}\tau(q)^{2C+1}/q\ll L^{O_C(1)}\).

For the reference apply successive even and odd Bonferroni cuts at \(J=2\lceil(\log L)^2\rceil\) and \(J-1\) to the primes \(\le Y\) not dividing q. For each resulting product d the simultaneous congruences have density \(1/(qd)\) by CRT and a bounded counting error, also with an interval endpoint; use partial summation for the log weight. The simultaneous rounding cost for all q, even with the divisor weights, is at most \(X^{1/2+o(1)}\), because \(Y^J=X^{o(1)}\). The omitted main-term width is at most
\((\sum_{p\le Y}1/p)^J/J!\), smaller than \(L^{-A'}\) for every fixed \(A'\), even after the polynomial-log costs. After normalizing, the density multiplying the integral is
\[
 \frac1q\prod_{p\mid q,\ p\le Y}(1-1/p)^{-1}
    =\frac1{\phi(q)}(1+O(L/Y)).
\]
This proves (2). In particular \(V_{P_Y}=4+o(1)\) by the identical support and (2).

We also have
\[
 [P(n)]_{P_Y}=1+o(1),\qquad
 [1_{\Omega(n)=2}R(n)^2]_{P_Y}=v+o(1),\qquad
 v=16(\log(4/3)-1/4)+\log 3.                                    \tag{3}
\]
For the first formula repeat the Bonferroni cuts on \(n+h\), now with n prime. Each product d gives residue \(-h\) for n; even d give zero. For odd d use the model \(1/\phi(d)\) by BV with endpoint maximum; \(d\le Y^J\) and d occurs once. The width is bounded by the same factorial argument with \(1/(p-1)\) for odd p. Thus the local ratio is
\(\prod_{2<p\le Y}(1-1/(p-1))/\prod_{p\le Y}(1-1/p)=\mathfrak S_2+o(1)\).
The integral of the two inverse logs is \((1+o(1))X/L^2\).

For the second formula write \(n=pq,\ p\le q\). The range \(\sqrt X<p\le\sqrt{2X}\) has \(O(X/L^2)\) pairs even before the reference weight, so costs \(o(1)\). If \(p\le Y\), then \(R(n)^2\ll(\log_X p)^2\); the PNT upper bound on q and \(\sum_{p\le Y}(\log_X p)^2/p\ll1/L\) give total \(O(L^{-1/2})\). For \(Y<p\le\sqrt X\), q is the free prime, all odd d as above are coprime to p, and q has residue \(-h\bar p\pmod d\). The BV theorem with maximum over classes applies uniformly for each p on scale \(X/p\ge\sqrt X\); the errors sum over p by the harmonic bound. Here \(R(n)=\min(1,\log_X p/a_X)\). As before the local ratio is \(\mathfrak S_2+o(1)\); the two log denominators are now \(L\) and \(L-\log p\) up to bounded additive errors. By Mertens or partial summation the result is
\[
    \int_0^{1/2}\frac{\min(1,4x)^2}{x(1-x)}\,dx=v .
\]
In particular (3) did **not** assume that there are any genuine twin primes.

## 3. The missing signed estimate

From (3) and §1 the reference obeys
\[
 L_0+o(1)\le U_{P_Y}\le U_0+o(1),\qquad
 L_0=-1+v/3-(3-v)/45,\quad U_0=-1+v/3+19(3-v)/2025 .
\]
In particular \(-.461680<L_0\) and \(U_0<-.42064163\). On the **same X sequence**
\[
 \boxed{\quad \frac{16m-4}{45}-U_0+o(1)\ \le\
                  D_X+\tfrac43 B_X\ \le\ \tfrac43-L_0+o(1).\quad}    \tag{4}
\]
Thus \(\limsup_X D_X\le1.795014\) is proved, whereas
\[
 \liminf_X D_X<.54512163\quad
       \text{(or }<.54842829\text{ with the stronger input)}
                                                                    \tag{5}
\]
would suffice. More precisely take a sequence realizing the liminf of \(D_X\), which is bounded by (1)–(3) and \(B_X\le V_P\); then \(\limsup_X B_X\) is at least \(3/4\) times the difference between the left constant in (4) and that liminf. The discrepancy is **not** asserted to be small.

For clarity the single complex sum requested by (5) is
\[
 \begin{split}
 C_X(t)&=\mu^2(t) z^{\omega(t)}
      \sum_{\substack{[d,e]=t}}\mu(d)\mu(e)F(d)F(e),\\
 D_X&=-\frac1{H\Im z}\Im\!
    \sum_{t\le\sqrt X e^{-2(\log L)^2}} C_X(t)
       \sum_{X<tm'\le2X} z^{\Omega(m')}\big(P(tm'+h)-P_Y(tm'+h)\big).
 \end{split}                                                       \tag{6}
\]
Indeed multiplication of the two divisor legs gives the lcm and the power twist factors completely even when \((m',t)>1\). At each prime of a squarefree t there are three choices of membership, giving
\[
              |C_X(t)|\le (3|z|)^{\omega(t)}=(2/\sqrt5)^{\omega(t)},
       \quad m'>\sqrt X e^{2(\log L)^2}.
\]
One may subtract **any** bounded-power divisor probes
\[
                 \sum_{\substack{d\mid m'\\td\le\sqrt X L^{-B}}}
                           c_{t,d},\qquad |c_{t,d}|\le\tau(td)^{C}
\]
from \(z^{\Omega(m')}\) in (6) at cost \(o(1)\), using (2) with exponent \(C+1\) and \(A>2\). In particular expanding \(z^{\Omega(m')}=\sum_{d\mid m'}h_z(d)\), multiplicative \(h_z(p^j)=(z-1)z^{j-1}\), only the region \(td>\sqrt X L^{-B}\) survives to this accuracy. No claim of such a saving on longer probes is made.

The t coefficients also satisfy the size bound
\[
             \sum_{t\le X}\frac{|C_X(t)|}{\phi(t)}\ll L^{|z|}.
\]
Indeed the inner sum in \(C_X(t)\) equals \(\sum_{d\mid t}\mu(t/d)R(d)^2\). Summing the cofactor by the Euler product costs \(O(L^{|z|})\). On squarefree \(d>1\) pair at \(p=P^-(d)\); Lipschitz continuity gives \(|R(d)|\ll 2^{\omega(d)}\log_X p\). The weighted sum left is therefore bounded by
\[
 O\left(1+\sum_{p\le X}\frac{(\log_X p)^2}{p}
             \left(\frac{L}{\log p}\right)^{4|z|}\right)=O(1)
\]
since \(4|z|<2\), by log dyads. These size estimates are not the fixed-shift cancellation in (5). The group \(t=1\) still contains the prime endpoint with coefficient \(-1\) in \(U_P\); this is not a method to deduce its scarcity or abundance from BV alone.

## 4. Shorter fixed radii

With fixed \(0<a<1/4\) in place of \(a_X\), any available true prime-or-semiprime lower bound \(m_a+o(1)\) in which the smaller factor is \(>X^a\) suffices. Replace 4 by \(1/a\) in (1) and \(v\) in (3) by
\[
            \frac{-a-\log(1-a)}{a^2}+\log\frac{1-a}{a},
\]
and the remaining reference mass \(3-v\) by \(1/a-1-v\). The lcm support is now below \(X^{2a}\) and \(m'>X^{1-2a}\). The original \(m=.6094\) already gives a positive threshold on \(U_P\) for \(a>1/(16m)\). Other fixed choices are alternatives, not additive improvements.
