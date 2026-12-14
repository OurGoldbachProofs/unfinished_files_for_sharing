# R97z.3 · The first moving term on the original long-modulus side

Use the notation of [R97y](deconvolve.md). In particular \(h=\pm2\) separately,
\(n\sim X\) means \(X<n\le2X\), \(P=1_{\mathbb P}\), \(L=\log X\),
\(\ell=\log L\), \(\mathfrak S=2\prod_{p>2}(1-(p-1)^{-2})\),
\(H=\mathfrak S X/L^2\), \(v_d=\log_Xd\), and \([W]=H^{-1}\sum_{n\sim X}P(n+h)W(n)\).
Keep exactly the [R97r](smooth.md) smooth f, \(g=-f'\),
\(R(r)=\sum_{d\mid r}\mu(d)f(v_d)\), \(C^*(q)=\mu(q)(\sum_{r\mid q}R(r)^2-2)\),
\(U_X=[(-1)^\Omega R^2]\), and \(\mathcal K_f(u)=\int_0^u g(t)g(u-t)dt\).
Take any positive function c with \(c\to0,\ cL/\ell^2\to\infty\) and
\[
 Y=X^c,\qquad D_\lambda=X^{1/2}Y^\lambda .
\]
In particular this includes \(c=L^{\kappa-1}\) for every fixed
\(0<\kappa<1\). Let \(\lambda\) range over any fixed compact subset of the real line. Define
\[
 M(\lambda)=\frac1H\sum_{\substack{qm\sim X,\ \mu^2(qm)=1,\ P^-(qm)>Y\\
                       q>D_\lambda,\ q\ {\rm composite}}} C^*(q)P(qm+h).
\]
Then **in this one limit**, including \(m=1\),
\[
 \boxed{\begin{aligned}
 M(\lambda)&=U_X+\mathcal K_f(.5+(\lambda-1)c)+o(c),\\
 M(\lambda_1)-M(\lambda_2)&=J_f(\lambda_2-\lambda_1)c+o(c),\\
 J_f&=-\mathcal K_f'(.5)\in[5.0264068087069991,5.0264068087069992].
 \end{aligned}}                                                    \tag{1}
\]
In the second line \(\lambda_1<\lambda_2\); the difference is the **actual**
sum on \(D_{\lambda_1}<q\le D_{\lambda_2}\). Prime q here have
\(R(q)=1=R(1)\) and \(C^*(q)=0\). The derivative evaluation, including exact
ties before smoothing, is [LD66 §5](../long-divisors/rough-window.md).
For example \(\lambda_1=0,\lambda_2=1\) prices the full first band
positively, not a subtraction twice from one gate. The same individual X,
Y and h are needed for both cutoffs.

**Scope.** LD66 holds with c fixed before X and controls a broader range
of \(\lambda\) in that order of limits. The \(o(c)\) here is **not**
inferred from any uniformity in that result. [R97z.2](bilateral.md)
covers much wider intervals to lower precision. Here no Hughes is used.
This paper does not bound the remaining long term below the sufficient
threshold in R97y. In particular the bound
\(\limsup_X(M(\lambda)+1.36067 B_X)\le4.780472016\) for \(B_X=[P]\)
is the [LD67](../long-divisors/two-ramps.md) price transferred through
the first line, **not** an estimate for the distance of the actual
liminf to the threshold.

## 1. A moving absolute estimate

Let \(\pi_h=\sum_{n\sim X}P(n+h)\),
\(V(Y)=\prod_{2<p\le Y}(1-1/(p-1))\). Choose a smooth compact extension
of f to the left, \(d\nu(t)=|\widehat f(t)|dt\), using \(e^{2\pi itx}\).
Write
\[
 m_t(p)=\min(4,4\pi^2 t^2 v_p^2),\quad
 W(q)=1+\int\prod_{p\mid q}(1+m_t(p))\,d\nu(t).
\]
R97y (5) or Fourier inversion gives
\(|C^*(q)|\ll_f W(q)\ll_f \tau_2(q)^3\), where \(\tau_2\) counts divisors.
We prove, with any fixed \(\Lambda>0\),
\[
 \boxed{\displaystyle
 \frac1H\sum_{\substack{q\le D_\Lambda\\P^-(q)>Y}} W(q)
    \left|\sum_{\substack{qm\sim X\\P^-(m)>Y}}P(qm+h)
                     -\frac{\pi_h V(Y)}{\phi(q)}\right|=o(c).}      \tag{2}
\]
Using \(X/L\) here **in place of** the actual prime count would charge
its relative error on the entire absolute budget and is not intended.

Use the even upper polynomials \(U_i(m)\), error polynomials \(V'_i(m)\)
of [R97s §2](hyperbola.md) at Y. They are products of even cuts of order
\(2(i+j)\) on the odd primes in the j-th block
\((Y^{2^{-j-1}},Y^{2^{-j}}]\), \(j\ge0\), or for the error, a sum with
one factor replaced by its next binomial. Their coefficients are bounded
by one, their squarefree divisors d are \(\le Y^{4i+6}\), and on odd m
\[
 0\le U_i-I\le V'_i,\qquad I=1_{P^-(m)>Y}.
\]
They work in independent indicator models as well, with odd-prime
probabilities \(1/(p-1)\) or \(1/p\) chosen separately. The empty
probability in every such model is \(\ll V(Y)\), since the ratios are
at most \(1+1/(p(p-2))\) locally. Uniformly, \(U_1\) has expectation
\(\ll V(Y)\), \(V'_i\) has expectation \(\ll B_iV(Y)\) with
\(B_i=(C/i)^{2i}\) by the block Mertens bound and factorial series.

Take \(N=\lceil c^{-1/2}\rceil\), telescope \(U_N=\sum_{i=1}^N T_i\)
with \(T_1=U_1,\ T_i=U_i-U_{i-1}\) for \(i>1\). Majorize respectively by
\[
 Z_1=U_1,\qquad Z_i=V'_i+V'_{i-1}\quad (i>1).
\]
Thus \(Z_i\ge|T_i|\) pointwise, \({\bf E} Z_i\ll b_i V(Y)\) with
\(b_1=1,\ b_i=B_i+B_{i-1}\) for \(i>1\). In this section model
expectations without a conditioning modulus use \(1/(p-1)\), so the
model for a polynomial T in a q row is \(\pi_h{\bf E}T/\phi(q)\).
We will bound the terminal error by \(V'_N\), using positivity of
the moving upper proxy (see the end of §3). This permits arbitrarily
slow decrease of c. No absolute estimate of the **monomial coefficients**
will replace \(Z_i\) in the wall fee.

## 2. Only small anchors on the difficult side

Fix the \(\xi>0\) of [R97z.1 (3)](moving-wall.md) and
\(0<\rho<\min(.001,\xi/40)\) once. Take an **arbitrary fixed**
\(0<\epsilon<\rho/3\) and next let X grow. At stage i put
\[
 \Delta_i=(\Lambda+4i+8)c,\qquad
 \mathcal J_i=(\sqrt X\,Y^{-(4i+7)},D_\Lambda],\qquad
 w_i=(\Lambda+4i+7)\log Y .
\]
Only q in \(\mathcal J_i\) matter, since below it \(qd\le\sqrt X/Y\)
and [BV](deconvolve.md) handles this stage with arbitrary log saving.
Indeed \(qd\) determines q as its part above Y. In all such uses
fixed divisor powers are harmless by Cauchy with the single-modulus
trivial bound, and the prime endpoints are common.

Inside \(\mathcal J_i\), if q has any divisor
\(a\in[X^\epsilon,X^\rho]\), choose one deterministically. Use
[Maynard I v2, Thm 1.1, p.3](https://arxiv.org/pdf/2006.06572v2#page=3)
as in R97s with ordered slots \(a,qd/a\). For their exponents x,y,
uniformly in i,
\[
 x+2y\le1-\epsilon+o(1),\quad 12x+7y\le3.5+5\rho+o(1),\quad
 20x+19y\le9.5+\rho+o(1).
\]
All have **fixed** margins. The absolute theorem, fixed fine exponent
boxes and the same recovery give arbitrary log saving. No hypothesis
that a is prime or that the two slots are coprime is used.

Consequently, in this interval, only
\[
 q=AB,\quad P^-(A)>Y,\quad A<X^\epsilon,\quad P^-(B)>X^\rho         \tag{3}
\]
need consideration. Indeed no prime lies between \(X^\epsilon\) and
\(X^\rho\), and if the product A of the smaller primes reached
\(X^\epsilon\), its first crossing would be \(\le X^{2\epsilon}\).
In particular \(X^{.48}<B<X^{.51}\) for X large. We have
\[
 W(q)\ll_\rho W(A),\qquad
 \sum_{\substack{A<X^\epsilon\\P^-(A)>Y}}
       \frac{W(A)}{\phi(A)}\ll_f \frac{\epsilon}{c}.                 \tag{4}
\]
For the first bound use at most \(1/\rho\) prime factors of B, with
local weights at most 5. For the second, use the Euler product over
\(Y<p<X^\epsilon\) with factor \(1+(1+m_t(p))p/(p-1)^2\).
Plain Mertens gives \(\ll\epsilon/c\) and the extra part at most
\((2+|t|)^{O(1)}\) as in R97y (5). This is integrable.
All main estimates in (4) are independent of \(\epsilon\) once X is
sufficiently large depending on it.

## 3. Paying the positive error at each order

Take \(F_i=P+E_i\) from [R97z.1](moving-wall.md) with
width \(\Delta_i\). For clarity, the same proof there applies
**uniformly** to these widths. Indeed \(\Delta_i=o(1)\) uniformly and
\(L\Delta_i\ge cL\gg\ell^2\). The initial coarse expansion, Fouvry and
fixed-margin placements keep their original *fixed* parameters.
In the three BFI II tests with a logarithmic first margin it suffices
that the log margin exceeds a sufficiently large fixed multiple of
\(\ell\), here true even after \(O(1)\) losses. The boundary counts
and the proof of the dispersed estimate (3) there are uniform in the
moving linear intercepts. Finally \(1/L=o(\Delta_i)\) in the volume
bound (2) there. This uses the proof, **not** uniformity of the
implied constant as an input exponent varies. In particular
\(\sum E_i\ll \Delta_i^2 X/L\) with an absolute constant.

Apply R97z.1 (1) on the q rows (3), stage i, with \(T_i\) on m.
The errors for \(F_i\) give arbitrary log savings with absolute values
before the sum over q, since \(qd\le X^{.5+\Delta_i}\). The shift of
the two common endpoints by h costs at most \(X^{o(1)}\) in raw units,
using divisor bounds. Returning from \(F_i\) to P costs two terms:

* **Model.** The excess normalization \(\sum E_i\) multiplies
  \(|{\bf E}T_i|\le{\bf E}Z_i\ll b_iV(Y)\) and the q harmonic budget.
  For fixed A the B interval has log length \(w_i\).
  Its \(1/\phi(B)\) mass with \(P^-(B)>X^\rho\) is
  \(\ll_\rho w_i/L\); this follows by leaving one large prime free
  and summing all remaining harmonic factors, or from (6) below.
* **Actual.** Drop all extra q selection and signs on this error
  only. Bound \(T_i\) by \(Z_i\) and the roughness of B by
  \(\widetilde U(B)=\sum_{r\mid B}u_r\), the even \(U_1\) at
  \(X^\rho\), supported on \(r\le X^{10\rho}\). Both are nonnegative.
  After (4), the charge before division by H is at most a constant
  depending on \(\rho\) times
\[
 \sum_A W(A) \sum_{B\in\mathcal J_i/A,\ B\ {\rm odd}}\widetilde U(B)
          \sum_{ABm\sim X} Z_i(m) E_i(ABm+h).                       \tag{5}
\]
Here A retains the restrictions in (3). Expand \(Z_i=\sum_{d\mid m}z_d\)
and \(\widetilde U\) **only now**. For fixed \(A,d,r\) the modulus
is \(AdrD\) with \(D=B/r\) an **unweighted** odd variable in the
single interval \(\mathcal J_i/(Ar)\). We have
\(Adr\le X^{\epsilon+10\rho+o(1)}\le X^\xi\) and
\(X^{.48}\le D\le X^{.5+\xi}\). Thus R97z.1 (3) applies. Splittings,
absolute coefficients and \(W(A)\) cost only fixed powers of
\(\tau_2(Adr)\); the interval can depend on the splitting. No condition
such as \((B,d)=1\) or \((A,r)=1\) is introduced. The main term of (5),
up to the same negligible endpoint shifts, is
\[
 \Big(\sum E_i\Big)\sum_A W(A)
     \sum_{B\in\mathcal J_i/A,\ B\ {\rm odd}}
       \frac{\widetilde U(B)}{\phi(AB)}\,{\bf E}_{AB} Z_i .
\]
The model recovered in the d sum uses
\(\phi(AB)/\phi(ABp)=1/p\) if \(p\mid AB\), \(1/(p-1)\) otherwise.
This is exactly why the bound \({\bf E}_{AB} Z_i\ll b_iV(Y)\)
is valid even after dropping the restriction on B.

For completeness the remaining harmonic bound is
\[
 \sum_{B\in\mathcal J_i/A,\ B\ {\rm odd}}\frac{\widetilde U(B)}{\phi(B)}
                        \ll_\rho w_i/L .                          \tag{6}
\]
Use \(1/\phi(B)=B^{-1}\sum_{k\mid B}\mu^2(k)/\phi(k)\). Summing over
odd multiples of r first gives main term
\[
 \frac{w_i}2\prod_{p>2}\left(1+\frac1{p(p-1)}\right)
                    \prod_{p\mid r}\frac{p}{p^2-p+1}
\]
for squarefree odd r. Indeed the inner main harmonic factor is
\(1/[k,r]\) times \(w_i/2\). The per-r error is
\(O(L X^{-.48})\) from reciprocal-sum rounding for \(k\le X\)
and the Euler tail \(O(w_i/X)\). This stays negligible after summing
\(r\le X^{10\rho}\). Restore the signed coefficients \(u_r\); in this
independent model each probability lies between \(1/p\) and \(1/(p-1)\),
so the block estimate gives \(O(1/(\rho L))\) for the expectation
of the upper polynomial. This proves (6). Also
\(\phi(AB)\ge\phi(A)\phi(B)\), in the direction needed for (5).

Combining both charges, since \(LV(Y)\ll 1/c\), stage i costs at most
\[
 C_{f,\rho}\, L\Delta_i^2 b_i V(Y)\frac{\epsilon}{c}\frac{w_i}{L}
     +O_{\epsilon,\Lambda,A_0}(L^{-A_0})
 \ll_{f,\rho} \epsilon\, c\, (i+\Lambda+2)^3 b_i
     +O_{\epsilon,\Lambda,A_0}(L^{-A_0}).
\]
Here \(A_0\) can be arbitrarily large; the first implied constant is
**independent** of \(\epsilon\). There are at most \(O(\sqrt L)\) stages. For \(I-U_N\) take
the nonnegative \(V'_N\), replace P by \(F_N\) from above on all
\(q\le D_\Lambda\), and use (1) of R97z.1. Just as in (4), the full
rough \(W(q)/\phi(q)\) sum costs \(O_f(1/c)\). Thus this last charge
including its model term is \(\ll_f B_N/c^2+O_{A_0}(L^{-A_0})=o(c)\).
Sum the factorial series, divide by c,
take the limsup in X and then let \(\epsilon\downarrow0\), with
\(\rho\) unchanged. This proves (2). In particular no one-sided
comparison was subtracted from another, and no Maynard margin was
sent to zero simultaneously with X.

## 4. Quantitative pruning and the ordinary transform

We need the true square with small factors removed to precision
\(o(c)\), rather than just \(o(1)\). In fact
\[
               [1_{P^-(n)\le Y}R(n)^2]\ll_f c^2 .                 \tag{7}
\]
Here are details uniform in this range. Discard \(n/\operatorname{rad}(n)>
X^{.1}\) at power cost: n then has a square divisor \(>X^{.1}\),
so count by the sum of reciprocal squares and use Cauchy with divisor
moments. Otherwise the product of the exponent-one primes is
\(\ge X^{.8}\). Write \(k=\omega(n)\), let q be the largest such
prime and \(m=n/q\), so \(q\ge X^{.8/k}\). If \(P^-(n)\le Y\),
m contains a prime \(\le Y\): otherwise q would be the least and
sole exponent-one prime, impossible since \(c<.8\).
Fourier inversion as in R97y (5) works even with prime powers:
\[
 |R(n)|^2\ll_f\int\prod_{p\mid n}m_t(p)\,d\nu(t).
\]
Use \(m_t(q)\le4\), and the elementary two-linear-form upper sieve
on \(q,mq+h\) with \(X/m\ge X^{.8/k}/2\). For odd m the count
is \(\ll k^2 H\,m^{-1}m/\phi(m)\), since each odd prime not
dividing m has two distinct forbidden residues and the local loss
at primes dividing m is
\(\prod_{p\mid m,p>2}(p-1)/(p-2)\ll m/\phi(m)\).
The constant is absolute (for bounded \(X/m\) use trivial counting).
Now \(k^2\ll2^{\omega(m)}\). After marking a prime \(p\le Y\) in m,
its Euler charge is
\(\ll\sum_{p\le Y}m_t(p)/p\ll t^2 c^2\), including valuations,
and the other factors have total \(O((2+|t|)^{O(1)})\) by the
split Mertens bound in R97y (5). This proves (7).

Among rough n, repeats have arbitrarily small logarithmic cost even
after expanding the divisor sums, by \(O(X/Y)\) and divisor moments.
Use R97y (2) on the remaining n and then (2) above. With
\(a=.5+\lambda c\) this gives
\[
 M(\lambda)=U_X-\frac{\pi_h}H V(Y)
       \sum_{\substack{q\le X^a\\P^-(q)>Y}}\frac{C^*(q)}{\phi(q)}
       +o(c).                                                    \tag{8}
\]
For the model on the right it is useful to check *directly* that
[LD66 §4](../long-divisors/rough-window.md) applies with moving c.
Write \(\rho_D\) for Dickman's function and \(F_c(u)\) for the
signed continuum density there:
\[
 F_c(u)=\sum_{j\ge1}\frac{(-1)^j}{j!}
 \int_{\substack{y_i>c\\\sum y_i=u}}
   \left|\sum_{S\subseteq\{1,\ldots,j\}}(-1)^{|S|}f(y_S)\right|^2
             \frac{dy_1\cdots dy_{j-1}}{y_1\cdots y_j},
 \qquad y_S=\sum_{i\in S}y_i .
\]
The full sum in (8), before the \(\pi_h V/H\) factor, is
\[
 -\rho_D(a/c)+\int_0^a F_c(u)\rho_D((a-u)/c)\,du+O_A(L^{-A}) .    \tag{9}
\]
Indeed, on j labels \(y_i>c\), the integrand weight for \(C^*\)
and each first partial derivative have size \(O_f(1+5^j)\), by
summing \(4^{|S|}\) over subsets. Replace \(1/\phi(q)\) by \(1/q\)
and restore prime diagonals with errors \(\ll_f L^{O(1)}/Y\) by
\(q/\phi(q)=1+O(L/Y)\), \(\sum_{p>Y}1/p^2\ll1/Y\) and the
exponential series over labels (the j-th term has denominator \(j!\)).
On \((c,1]\) ordinary prime reciprocal measure in \(v_p\) differs
from \(dy/y\) on intervals by \(O_A(L^{-A})\) for **every** A:
use the classical PNT remainder, since \(\sqrt{\log Y}/\ell\to\infty\).
Telescope the replacement one coordinate at a time. The cutoff
\(\sum y_i\le a\) introduces at most one jump, and the variation
per coordinate is \(O_f(1+5^j)\). Total loss before the arbitrary
saving is at most
\(\ll_f\sum_{j\ge1} j5^j(C+\log(1/c))^{j-1}/j!=L^{O(1)}\).
Expanding the subset sum and separating the selected labels from
the others gives (9) by the signed harmonic simplex identity for
\(\rho_D\), with the empty subset and \(-2\) together contributing
\(-1\) times the unselected sum.

By [LD66 §§3–4](../long-divisors/rough-window.md), the continuum
identities give \(|F_c(u)|\le\int g^2\) for all \(u>0\),
\(F_c(u)=-\mathcal K_f(u)+O_f(c^2)\) uniformly on \([.25,.7]\),
and \(e^{-\gamma}\rho_D(t)dt\) is a probability with mean 1 and second
moment \(3/2\), with factorial tail. In particular (9) is \(O_f(c)\).
Now \((\pi_h/H)V(Y)=e^{-\gamma}c^{-1}(1+O(1/L))\) by PNT
and Mertens with remainder at Y. The \(1/L=o(c)\) relative error
can be released **after** the signed summation. Taylor expansion at
\(a-c\) gives \(-\mathcal K_f(a-c)+O_f(c^2+1/L)\) for the signed
short price in (8), proving (1).

**Check boundaries.** The strip can have either sign for the
difference at finite X. The \(o(c)\) from (2) is not effective here.
The formulas are not uniform down to \(Y=(\log X)^C\). The coefficient
of \(B_X\) and the sufficient test for \(M\) do not improve simply by
exactly determining this first shrinking term.
