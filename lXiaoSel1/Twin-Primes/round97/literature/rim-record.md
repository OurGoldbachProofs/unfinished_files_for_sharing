# R97-L41 · The −2 lives on a single tiny-prime record, in one parity

Use [L39](rim.md) and its true shifted-prime scale, not an average over the shift. The transfer below includes all powers of the small primes and allows the endpoint of the largest-prime window to be chosen separately for every small part. Its two new outputs are localization of the signed charge and the continuous profile on the scale of the small-prime threshold. The only extra input for the final full-sample reduction is [L33](sharp-record.md). The ordinary Dickman function arises here from a harmonic signed divisor sum, not by assuming independence of two primes.

## 1. Actual sample, exact support

Write \(L=\log X,\ \ell=\log L,\ H=\mathfrak S_2 X/L^2,\ \mathfrak S_2=2\prod_{p>2}(1-(p-1)^{-2})\) and
\[
 [F]=H^{-1}\sum_{X<n\le2X}1_{\mathbb P}(n+h)F(n),\quad
 h=\pm2\ \text{fixed},\quad A(n)=\sum_{e\mid n,\ e<\sqrt n}\mu(e),
 \quad\lambda=(-1)^\Omega .
\]
Fix \(0<\beta<1/2\). Take \(\alpha>0\) sufficiently small depending on \(\beta\), and put
\[
 U=L^\alpha,\quad Y=e^U,\quad
 b(n)=\prod_{p\le Y}p^{v_p(n)},\quad
 v(n)=\log(\sqrt n/P^+(n)),\quad T=L^\beta,\quad
 \mathcal B=\{0<v(n)\le T\}.
\]
For each \(j=0,1\), some \(c>0\), and \(b\) running over all possible records, we have
\[
 \boxed{\displaystyle
  \sum_b\left|[1_{\{b(n)=b\}}1_{\mathcal B}\lambda(n)^j A(n)]
             +2(-1)^j 1_{\{b=1\}}\right|\ll L^{-c}.}                \tag{1}
\]
The absolute value is **after** summation within a given b. For the empty record there is also a profile, locally uniformly in \(u\ge0\):
\[
 \boxed{\displaystyle
 [1_{\{b(n)=1,\ 0<v(n)\le uU\}} A(n)]
       =-2e^{-\gamma}\int_0^u \rho(s)\,ds+O_u(L^{-c}).}             \tag{2}
\]
Here \(\gamma\) is Euler's constant and \(\rho=1\) on \([0,1]\), \(s\rho'(s)=-\rho(s-1)\) on \(s>1\). In particular already \(0<v\le U\) contributes \(-2e^{-\gamma}+o(1)\); the larger rim in (1) is evaluated directly, without summing uncontrolled errors in (2).

The exact implication for the mother problem is
\[
 \boxed{\displaystyle
 B_X+[1_{\mathcal L}A]=2+O(L^{-c}),\qquad B_X=[1_{\mathbb P}(n)],\quad
 \mathcal L=\big\{\mu^2(n)=1,\ \Omega(n)\ge3\ {\rm odd},\
        P^-(n)>e^{L^\alpha},\ P^+(n)<\sqrt n\,e^{-L^\beta}\big\}.}     \tag{3}
\]
Indeed choose \(\alpha\) also within [L33 (2)](sharp-record.md). Repeated primes above Y cost \(O_A(L^{-A})\) by the count of multiples of squares and Cauchy with divisor moments. On a squarefree composite of even order A is zero; above the square root A vanishes for every composite. A prime square at equality is negligible. Subtract just the \(b=1,\ j=0\) instance of (1) from L33 (2). A liminf below 2 for the second term of (3) would suffice, but we have not established it. Neither −2 nor the first part of (2) can be charged again to (3).

## 2. Repeated factors and the reflected sharp cut

For any n set \(c_n=n/\operatorname{rad}(n)\). For **nonsquares**
\[
 \lambda(n)A(n)=-\lambda(c_n)A_{c_n}(n),\qquad
 A_a(n)=\sum_{e\mid n,\ e<\sqrt n/a}\mu(e).                          \tag{4}
\]
In fact replace each squarefree divisor by its complement in the radical and use the zero total of the Möbius divisors (for \(n>1\)). The complementary threshold is \(\operatorname{rad}(n)/\sqrt n=\sqrt n/c_n\); neither threshold is an equality. In the actual sum remove squares and all n with a repeated prime \(>Y\) as in §1. Thus \(c_n=c_b=b/\operatorname{rad}(b)\) is known from the record. We prove a common estimate for \(A_a\) with \(a=a_b\in\{1,c_b\}\) chosen independently for each b. In paying absolute corrections one may always bound its absolute value by \(|A|\) on the remaining n by (4).

Temporarily label \(n=dm\) by any prime d of the range in L39, \(v=\log(\sqrt n/d)\in(0,T]\), \(y=e^v\). Exclude \(d^2\mid n\). As in L39 (4) the divisor sum on m has total zero, so
\[
 A_a(n)=-\sum_{e\mid m,\ e<y/a}\mu(e)
         -\sum_{e\mid m,\ e<ay}\mu(m/e).                            \tag{5}
\]
This is the reason for the two **different** cut lengths. The labels \(d<P^+(n)\) can be charged absolutely before (5) by [L39 §4](rim.md), at cost \(O(T^2/L)\) in the normalized sum over b. The exclusion of repetitions above Y or of squares can be restored after expansion at negligible cost. The same remarks apply for any subinterval of the rim per b.

Define
\[
 V(Y)=\prod_{2<p\le Y}(1-1/(p-1)),\qquad
 \pi_Y(b)=\frac1{\phi(b)}\prod_{2<p\le Y}\left(1-\frac{\phi(b)}{\phi(bp)}\right)
          =\frac{V(Y)}b\prod_{p\mid b}\frac{p-1}{p-2},
\quad
 M_Y(t)=\sum_{\substack{e<\exp t\\P^-(e)>Y}}\mu(e)/\phi(e).
\]
We use only odd Y-smooth b, including 1. In particular \(M_Y(t)=0\) for \(t\le0\). The label estimate is
\[
 \boxed{\displaystyle
 \sum_b\sup_{I_b\subset(0,T]}
 \left|[1_{\{b(n)=b,\ v(n)\in I_b\}}A_{a_b}(n)]
       +\frac{2\pi_Y(b)}{\mathfrak S_2}
        \sum_{f\mid b}\mu(f)\int_{I_b} M_Y(v-\log(a_b f))\,dv
 \right|\ll L^{-c},}                                               \tag{6}
\]
where each \(I_b\) is one interval. We justify (6) next; the constants absorb any change in the positive exponent c.

## 3. Transfer, including the model at primes dividing b

Choose \(\beta<\theta<1/2\), then \(0<\kappa<\min(\beta/4,(\theta-\beta)/6,(1-2\theta)/3)\). Take \(0<\alpha<\kappa\). It suffices to handle \(b\le\exp(L^{2\alpha})\). Indeed larger b are negligible even with fixed powers of divisor weights by Rankin at \(1/U\) and Cauchy, as in L33: the tilted harmonic product is \(L^{O(1)}\). This removes also the tail of the right side in (6) since \(\sup_{t\le T}|M_Y(t)|\ll1+T\).

In each of the two sums in (5), write \(m=e r'\). Replace \(1_{\mathbb P}(der'+h)\) by \(\Lambda_z(der'+h)/\log(der'+h)\) as in [L39 §2](rim.md), where \(z=L^{B_0}\) is a sufficiently large fixed log power and \(\Lambda_z(w)=1_{P^-(w)>z}\prod_{p\le z}(1-1/p)^{-1}\). The proof there applies with the following particulars.
* Use the four starts of [Hughes v1 Thm 36](https://arxiv.org/html/2612.15815v1#S10) with start exponent \(\kappa\). Every chosen prime is **above Y**, so b is read on the external integer G remaining after selection. The arbitrary phase per b, \(a_b\), the endpoint cut in v and the two differing shifts \(\pm2\log a_b\) in \(\log r'-\log e-\log d\) are consequently external. Smoothing these log cuts over \(L^{-J}\) as in L39 leaves one common frequency character on the selected prime product. For the boundary loss where b selects its own ends, write \(e=f w,\ f\mid b,\ m=b w r,\ P^-(wr)>Y\). For fixed d,b,f,w the log conditions cut \(\log r\) in intervals of length \(O(L^{-J})\) at each edge. Dropping the roughness for this cost gives
\[
 \ll L^{O(1)} \sum_{d,b,f,w}\left(XL^{-J}/(dbw)+1\right)
       \ll X L^{O(1)-J}+X^{1/2+o(1)}
\]
since \(w\le2\exp(T+L^{2\alpha})\) and \(b\le\exp(L^{2\alpha})\). Here d ranges as in L39. The selected-band multiplicity, \(\tau(n)\) cutoff and accidental high-square terms are exactly as in L39. The signed preprint input used is the second display of Theorem 12 with the starts in Theorem 36.
* On the doubly sparse side simply drop all record conditions after taking absolute values. The short e is at most \(\exp(T+L^{2\alpha})\), still below the top bands, and \(r'>X^{.49}\). Thus the price is again \(O(L^{\beta-\theta+2\kappa+o(1)})\), not a sum of this bound once per b. The record is unique on each original factorization.

On the model side now write \(m=b w r,\ e=f w\) as above. The first coefficient in (5) is \(\mu(f)\mu(w)\); the second is \(\mu(b/f)\mu(r)\). For each d,b,w,f, the remaining r is in an interval of scale \(W=X/(dbw)>X^{.49}\), satisfying \(P^-(r)>Y\).
* In the second sum the signed model costs \(O_A(WL^{-A})\) for every prescribed A. The identity \(\mu(r)1_{P^-(r)>Y}=\sum_{j k=r,\ P^+(j)\le Y}\mu(k)\) removes the roughness exactly. Truncate j at \(\exp(L^{2\alpha})\) by the same harmonic tilt. For each remaining j use the odd-prime inclusion-exclusion through \(2\lceil\ell^2\rceil\) in the translated condition as in L37 §3. The elementary symmetric tail bound and rounding cost are as there. An intersection of modulus q is empty if it shares a prime with dbwj; otherwise it gives one reduced class, paid by maximal Möbius BV. Here oddness is included by the identity; we take the global model factor 2 and test **only the odd primes** after the identity. Since r is already odd in the original model this step is exact.
* For the first term, the model density of r, after imposing \(P^-(r)>Y\), is \(b\pi_Y(b)\) to arbitrary log saving for \(B_0\) large. Indeed 2 cancels the odd density; at odd \(p\le z\) with \(p\nmid b\) the two forbidden classes are distinct and the normalized survivor density is \(1-1/(p-1)\). At \(p\mid b,\ p\le z\), only 0 is forbidden in r, giving normalized density 1. For \(z<p\le Y\) the actual model uses \(1-1/p\); replacing it by \(1-1/(p-1)\) off b or 1 on b costs \(O((1+\log b)/z)\) by summing \(p^{-2}\) off b or \(p^{-1}\) on b. These products are realized by the same Bonferroni argument as L37 §3, since each odd prime has at most two forbidden classes and the number of tested tuples is \(\exp(O(\ell^2 L^\alpha))=X^{o(1)}\). No prime of d or w lies in this range.

Thus after partial summation and summing w, the model is the negative of
\[
 \sum_{d\ {\rm prime}}\frac{\pi_Y(b)}d
   \int_{\substack{X<t\le2X\\v=\log(\sqrt t/d)\in I_b}}
           \sum_{f\mid b}\mu(f)M_Y(v-\log(a_b f))
              \frac{dt}{\log(t+h)}
\]
up to the precision in (6). Strictly, the coefficient of \(\mu(w)\) first contains \(1/w\), not \(1/\phi(w)\): replacing it costs any log power since \(P^-(w)>Y\), \(\log w\ll T\), so \(w/\phi(w)=1+O(T/Y)\). All preceding errors can be summed using \(\sum_b\tau(b)/b\ll(1+U)^2\) on odd Y-smooth b and \(\sum_{w\le\exp(T+L^{2\alpha})}1/w\ll T\). The ordinary harmonic prime sum on d can now be integrated by PNT; the total variation in v of \(M_Y\) on this range is \(O(1+T)\). We justify replacement of the two logarithm denominators by \(2/L^2\) in §4.

## 4. A renewal measure with no surviving nonempty record

For ordinary \(M\) as in [L39 §3](rim.md), including zero for nonpositive argument, the exact relation is
\[
 V(Y) M_Y(v)=\sum_{k} \nu_Y(k) M(v-\log k),\qquad
 \nu_Y(k)=V(Y)\prod_{p^j\parallel k}(p-1)^{-j}
\]
with k odd Y-smooth. This is inversion of the odd-prime small Euler factors; the measure has total 1 and \(\sum_k\nu_Y(k) k^{1/U}=O(1)\) by the same geometric products as [R97y §3](../lead/deconvolve.md). Thus
\(\int_\mathbb R |M_Y(v)|dv=O(U)\), since \(V(Y)\asymp1/U\) and M has integrable absolute moments of all orders. Also \(\sum_b\pi_Y(b)\tau(b)\ll U\) by its Euler product. The denominator replacement in §3 therefore has normalized cost \(O((1+T)U^2/L)=O(L^{-c})\). This proves (6).

For all b under the initial truncation and \(f\mid b\) one has \(\log(a_b f)\le 2L^{2\alpha}=o(T)\). By the tilt on \(\nu_Y\), the mass of \(\log k>T/2\) is \(O(e^{-T/(2U)})\). By L39 (5), uniformly,
\[
 V(Y)\int_0^T M_Y(v-\log(a_b f))\,dv
    =\int_0^\infty M(v)\,dv+O_A(L^{-A})
    =\mathfrak S_2+O_A(L^{-A}).
\]
Now \(\sum_{f\mid b}\mu(f)=1_{\{b=1\}}\), and \(\pi_Y(1)=V(Y)\). This yields (1) for \(j=0\) and for \(A_{c_b}\) in place of A; (4) changes the sign on the sole surviving record and proves (1) for \(j=1\). There is no interchange with an infinite sum of fixed-order asymptotics.

To see (2), fix \(U_0>0\). On \(0<s\le U_0\), expand \(M_Y(Us)\) by the number of distinct primes, bounded by \(U_0\). Mertens with PNT errors on the compact log interval \([1,U_0]\) and deletion of equal primes give, for every fixed A,
\[
 M_Y(Us)=\sum_{j\ge0}\frac{(-1)^j}{j!}
   \int_{\substack{t_i>1\\\sum t_i<s}}\prod_i\frac{dt_i}{t_i}
   +O_{A,U_0}(L^{-A}).
\]
The empty integral is 1. For uniformity in s, replace the one-dimensional measures successively: conditioned on all other coordinates, each is applied to one interval. The displayed sum is \(\rho(s)\): differentiating at a noninteger s and using \(s=\sum t_i\) on the boundary eliminates one of the denominators, giving \(s\rho'(s)=-\rho(s-1)\); the remaining continuity is immediate. Finally \(U V(Y)=\mathfrak S_2 e^{-\gamma}+O_A(L^{-A})\). Substituting this in (6) for \(b=1\) proves (2).

**Scope.** These signed limits concern the moving subpower cutoff and the real prime on the other leg. They provide neither a rate when \(\alpha\to0\) nor the asserted liminf for the rough and smooth odd composite remainder. The finite companion [rim-record97.py](rim-record97.py) exercises the exact identities, local normalization and the two genuine shifts.
