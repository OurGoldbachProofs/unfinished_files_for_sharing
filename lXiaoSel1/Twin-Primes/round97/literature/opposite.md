# R97-L38 · Opposite signs on disjoint true blocks, and the fixed-order generating function

**Input and limitation.** This is the fixed-order extension of [L37](prime-peak.md), using its stated Hughes v1 and maximal Möbius BV inputs. No inclusion-exclusion extrapolation in a growing number of prime factors is made. In particular the first three nonzero signed prices below have positive sum, **not** a positive lower bound for the full sharp sum or for twins.

## 1. The blocks

Keep \(h=\pm2\) fixed, \(H=\mathfrak S_2 X/L^2,\ L=\log X,\ \ell=\log L\), and the true average
\([F]=H^{-1}\sum_{X<n\le2X} P(n+h)F(n)\) with P the prime indicator. Let
\[
   d=P^+(n),\quad m=n/d,\quad u=\log(\sqrt n/d),\quad y=e^u,\quad
   b=\prod_{p\le y}p^{v_p(m)},\quad r=m/b,\quad
   A(n)=\sum_{a\mid n,\ a<\sqrt n}\mu(a).
\]
For fixed \(0<\beta<1/2\), put \(T=L^\beta\). For each **fixed** integer \(k\ge0\), take
\[
  {\cal E}_k=\{d^2\nmid n,\ 0<u\le T,\ \mu^2(b)=1,\ \omega(b)=k\},
  \qquad D_b(v)=\sum_{\substack{a\mid b\\\log a<v}}\mu(a).
\]
Here \({\cal E}_0\) is exactly L37. Within every block,
\[
                        A(n)=-(1+\mu(m))D_b(u).                       \tag{1}
\]
Indeed \(y\) is not an integer on this sample. Subtract from the zero sum on m all divisors \(m/e\) with \(e<y\), then add all divisors \(de\) with \(e<y\). Every such e divides b and \(\mu(m/e)=\mu(m)\mu(e)\) because b is squarefree and coprime to r. No assumption on the rest of m is needed.

Let \(\mathcal S(b)=\prod_{p>2,p\mid b}(p-1)/(p-2)\), let \(V,V_2\) be as in L37, and for a bounded function G on the finitely many possible D values put
\[
 W_{k,G}(v)=\sum_{\substack{b\ {\rm odd},\ P^+(b)\le e^v\\
                      \mu^2(b)=1,\ \omega(b)=k}}
            \frac{\mathcal S(b)}b G(D_b(v)),\qquad (P^+(1)=1).
\]
For \(f=1,\mu^2,\mu\) respectively take \(J_f=V,V_2,0\). There is \(c>0\) (depending on the fixed parameters) such that
\[
 \boxed{[1_{{\cal E}_k} f(m)G(D_b(u))]
       =\frac2{\mathfrak S_2}\int_0^T J_f(v) W_{k,G}(v)\,dv
         +O_{k,\beta,G}(L^{-c}).}                                   \tag{2}
\]
In particular, for each value of D, squarefree m with the two parities have equal mass up to \(O(L^{-c})\); this is on a true prime sample. The condition on b alone does not require m squarefree.

## 2. Proof of the integer transfer

We spell out the changes to L37 to avoid inferring a sum of arbitrary-row errors from a supremum over only one record. Temporarily take d any prime in \(\mathcal D=(\sqrt X e^{-T},\sqrt{2X}]\). Take **all** odd squarefree b of order k with \(P^+(b)\le e^T\); initially let \(P^+(b)\le y_{d,b}\le e^T\) and \(I_{d,b}\subset(X,2X]\) be constant on each row. Sum \(n=dbr\) with \(P^-(r)>y_{d,b}\). Then (3) of L37 holds with the **additional sum over b outside the absolute value**, replacing \(f(m)\) on the left by \(f(br)\), and the main coefficient by
\[
                  \frac{\mathcal S(b)}{d b}J_f(\log y_{d,b}).
                                                               \tag{3}
\]
Indeed:
* The harmonic cost of all b, even weighted by \(\mathcal S(b)\), is \(O_k((1+\ell)^k)\). Discard \(\Omega(n)>C\ell\) as in L37, taking C larger to pay for a crude \(O(L^k)\) possible b per n. In the sparse part take r as the variable on which occupancy is tested, using eligible octaves with log lower endpoint \(\ge\log y_{d,b}\). With each d,b fixed, \(r>X^{.49}\) for sufficiently large X. The terminal largest prime of r and the true shifted prime therefore cost exactly as in L37 §2, with \(1/b\) and local factor \(\mathcal S(b)\) inserted, and the pattern count is still \(L^{o(1)}\).
* In the transferred part, write \(n=ag\) with a the product of the selected primes, all larger than \(y_{d,b}\). Thus \(db\mid g\). In the external coefficient one sums over the at most two possible d and \(O_k((1+\ell)^k)\) choices of b dividing \(g/d\), restricted to \(\Omega(g)+K_0\le C\ell\). The choice rule, inverse multiplicity, y-test and the phase for each row use \(g/(db)\) and its known added occupancies. Since \(f(br)=f(b)f(r)\), the only new factor is a bounded row weight. The phase on a is common by the same endpoint smoothing and Fourier inversion as L37. Square errors still have a polynomial log multiplier; smoothing errors count \(O(XL^{-D}/(db)+1)\) integers per row and there are at most \(X^{1/2+o(1)}\) rows. The Hughes error allows any fixed log saving here.
* For the model put \(W=X/(db)>X^{.49}\) in L37 §3 and replace the leading coefficient d there by db. At an odd \(p\mid b\) the forbidden shifted root is absent, while \(p\mid r\) is forbidden. For \(p\le z\) the resulting normalized factor is **1**, instead of \(1-1/(p-1)\); this gives \(\mathcal S(b)\). At the at most k such primes exceeding z this adjustment costs \(O_k(1/z)\) in aggregate. For the signed calculation, any tested odd modulus sharing a factor with db gives no admissible shifted root; the remaining moduli still determine one unit class, so the maximal Möbius BV argument is unchanged. This proves (3) in the asserted convention, with any exponent \(c_0<\theta-\beta-\kappa'\) in L37.

For each d,b restrict to \(P^+(b)\le y=\sqrt n/d\) and \(0<u\le T\) before freezing. Split also at \(\log a=u\) for \(a\mid b\), at most \(2^k\) breaks. The grid of L37 §4 works: the monotone row variations telescope on each piece, at a loss \(O_k((1+\ell)^k)\) after the b sum. Squares at d remain negligible. For another prime \(p>d\) dividing m write \(m=pE\); then \(E=bE'\), \(E\le2e^{2u_0}\) with \(u_0=\max(0,\log(\sqrt X/d))\) and \(P^-(E')>e^{u_0}\). Thus the Euler loss over E is at most \(O_k((1+\ell)^k)\) by the b harmonic bound and L37. The nonlargest d cost \(O_k(L^{\beta-1}(1+\ell)^k)\) on our scale. Finally weighted PNT in d for each b works with the same bounded number of pieces and harmonic loss. The logarithm replacement in L37 costs \(O_k(L^{\beta-1}(1+\ell)^{k+1})\). This proves (2).

## 3. Local limit at fixed order

Assume \(G(0)=0\); e.g. \(G(w)=w\) or the indicator of any nonzero D value. With \(D_{\bf x}(t)=\sum_{S\subseteq[k]}(-1)^{|S|}1_{\sum_{i\in S}x_i<t}\), define
\[
 I_{k,G}=\frac1{k!}\int_{(0,1]^k}G(D_{\bf x}(1))\prod_i\frac{dx_i}{x_i}.
\]
For \(k=0\) use \(G(1)\); for \(k=1\) the continuous value is zero. The integral is absolutely convergent and
\[
                      W_{k,G}(v)=I_{k,G}+O_{k,G}(v^{-1/3})
                       \qquad(v\ge 2).                            \tag{4}
\]
To see this for \(k\ge2\), let \(w=v^{-1/2}\) and take v large. If the smallest coordinate \(x_1\le w\) and D is nonzero then pairing at 1 gives a subset of the other coordinates with sum in \([1-x_1,1]\). One of those coordinates is \(\ge1/(2k)\). For a fixed choice and fixed other coordinates its harmonic measure costs \(O_k(x_1)\); the remaining \(k-2\) independent integrals cost \(O_k((1+|\log x_1|)^{k-2})\) since none is smaller than \(x_1\). This proves convergence with a lower-strip cost \(O_k(w(1+|\log w|)^{k-2})\). For the discrete version \(x_p=\log p/v\), the large coordinate costs \(O_k(x_1+v^{-2})\) by PNT, and \(\sum_{p\le e^{vw}}x_p/p\ll w\), the other sums costing \(O_k((1+\log v)^{k-2})\). On the rest all primes exceed \(e^{\sqrt v}\); removing repetitions and replacing \(\mathcal S(b)\) by 1 costs \(O_k(e^{-\sqrt v/2})\). Replace each prime reciprocal measure by \(dx/x\) successively. In that variable the integrand is a step function with at most \(2^k\) breakpoints, and on \([w,1]\) PNT gives any fixed inverse power of v in interval error. This proves (4). For \(k=1\) the possible equality \(p=e^v\) costs \(O(e^{-v})\).

Consequently the right side of (2) for \(J=V,V_2\) is
\[
  2\beta e^{-\gamma}\ell I_{k,G}+
  \frac2{\mathfrak S_2}\int_0^\infty
    \left(J(v)W_{k,G}(v)-1_{v>1}\frac{\mathfrak S_2 e^{-\gamma} I_{k,G}}v\right)dv
  +O(L^{-c'})
\]
for some \(c'>0\), by the Mertens estimates in L37. In particular for \(G(w)=w\), put \(I_k=I_{k,G}\). Equations (1)–(2) give
\[
 [1_{{\cal E}_k} A]=-2\beta e^{-\gamma}\ell I_k-C_k+O(L^{-c'}),
\]
with \(C_k\) the constant just displayed for \(J=V\).

## 4. The leading coefficients sum to zero

Define \(I_k(t)\) by the integral for \(I_k\) with the cube replaced by \((0,t]^k\); thus \(I_k(1)=I_k\). For \(t\ge1\), any coordinate larger than 1 cannot enter an included subset, so
\[
           I_k(t)=\sum_{j=0}^k I_j\,\frac{(\log t)^{k-j}}{(k-j)!}.
\]
For \(0<t<1\) the absolute bound from §3 suffices. Now integrate the cutoff itself against an exponential density. By scaling and expanding the finite difference,
\[
  \int_0^\infty e^{-s} I_k(t/s)\,ds
       =\frac1{k!}\left(\int_0^t(1-e^{-x})\frac{dx}x\right)^k .
\]
Fubini is valid even for the sharp kernel: for each s scale by s, use the absolute integral on \((0,1]^j\) and the same polynomial in \(\log_+(t/s)\) as above. Equivalently truncate all coordinates away from zero first. For \(t\to\infty\) replacing the left by its polynomial expression in \(\log(t/s)\) costs \(o(1)\) from \(s>t\); the integral in parentheses on the right is \(\log t+\gamma+O(e^{-t}/t)\). Equating the constant terms of the resulting polynomials in \(\log t\) gives
\[
              \boxed{\sum_{k\ge0} I_k z^k=\frac{e^{\gamma z}}{\Gamma(1-z)}}.
\]
Indeed multiplication by \(\Gamma(1-z)\) corresponds coefficientwise to integrating \(s^{-z}\) against \(e^{-s}ds\). Thus
\[
 I_0=1,\quad I_1=0,\quad I_2=-\pi^2/12,\quad I_3=-\zeta(3)/3,\quad
 I_4=\zeta(4)/16.
\]
For instance \({\cal E}_2\) contributes only on \(p<q\le y<pq\), where \(D_b=-1\), \(A=1+\mu(m)\). The two positive coefficients in the A sum at \(k=2,3\) together exceed the magnitude of the negative one at \(k=0\). But the reciprocal Gamma function is entire, so **all the fixed-order leading coefficients sum absolutely to zero**. This is a statement about the coefficients, not interchange of limits in (2), a summation formula for the \(C_k\), or proof that unbounded orders have a negligible total. Repeated factors in b have not been counted.

Run the sibling script opposite97.py for discrete identities, small local probabilities, the exact polynomial recurrence and real shifted examples.
