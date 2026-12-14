# R97k · Remove an unattenuated bulk of the original high-row statistic

**Scope.** Fix \(h=+2\) or \(h=-2\) separately. Use [R97g](recursive.md), [R97i](tight.md), and the proved measure setup of [R97j §§2,4](volterra.md), including the [R97-L9 Fourier-tent estimate](../literature/sloping-square.md). We need no Maynard or Li input. The operation below is **not** continuation of R97j (2) out of its range. We keep the original unit coefficient, restrict the core's size, prove an exact square identity and control the error of an independent order truncation. No positive twin-prime lower bound or claim of priority.

## 1. What is proved, and what is left

As usual write
\[
 [f]=\frac1H\sum_{X<n\le2X}1_{\mathbb P}(n+h)f(n),\quad
 H=\mathfrak S_2X/\log^2X,\quad
 \mathfrak S_2=2\prod_{p>2\ \rm prime}(1-(p-1)^{-2}),\quad B_X=[1_{\mathbb P}].
\]
For integer \(k\ge3\) fixed take \(D=X^{1/2-\delta}\) with \(1000\log\log X/\log X\le\delta\to0\). On odd squarefree parents \(1<d\le D,\ 1\le\Omega(d)<k\) use exactly R97i (1):
\[
 R_d^{\rm hi}=-[1_{d\mid n,\,\Omega(n)\ge k+2}\,a_d^*(n)K_d(n/d)],\quad
 K_d(m)=C_d(m)-
  \sum_{\substack{j\mid m,\ \Omega(j)=k-\Omega(d)\\\mu^2(dj)=1,\ dj\le D}}
            C_d(j)C_{dj}(m/j).
\]
The coefficients, trigger factors and Selberg squares are those of R97g (4)–(7). Put
\[
     \beta_k=\tfrac12(1-e^{-k/25}),\qquad
     \mathcal E_k(X)=\sum_{X^{\beta_k}<d\le D}R_d^{\rm hi}.
\]
We prove the following estimate **on the high rows themselves**, with an absolute implied constant for all sufficiently large k:
\[
 \boxed{\quad
 \limsup_{X\to\infty}\left|\sum_{d\le X^{\beta_k}} R_d^{\rm hi}-4\right|
                       \ll e^{-k/80}.\quad}                          \tag{1}
\]
There is no order factor such as \((z/k)^{\Omega(d)}\) here. In fact §5 controls every earlier cutoff \(X^{(1-e^{-w})/2}\), \(0\le w\le k/25\), against its own limiting transform. The **parent** is cut, not the child: all arrows of that parent remain with it.

With the sharp middle \(A(n)=\sum_{b\mid n,\,b<\sqrt n}\mu(b)\), put
\[
  J_k(X)=\sum_{\substack{3\le j\le k+1\\j\ \rm odd}}
            [\,1_{\Omega(n)=j}\mu^2(n) A(n)\,].
\]
Then
\[
 \boxed{\quad\limsup_X |B_X+J_k(X)+\mathcal E_k(X)|\ll e^{-k/80}.\quad}  \tag{2}
\]
Indeed [LD12 (1)](../../round89/long-divisors/riesz.md) gives \([F]=4+o_X(1)\) and \(\limsup_X[1_{\Omega(n)\ge k+2}|F|]\ll k^5(2/3)^k\) for the quadratic ramp F of R97g (repeated factors cost \(o_X(1)\) there). By R97g (1)–(2), the low contribution of \(F-M_k\) is \(B_X+J_k(X)+o_X(1)\); on squarefree even orders the sharp terms cancel, and at bounded orders the repeated-factor sharp price is negligible. The high part of \(-M_k\) is exactly the sum of our parent rows. Substitute (1). Thus
\[
   \lim_{k\to\infty}\liminf_X\{J_k(X)+\mathcal E_k(X)\}
                      =-\limsup_X B_X .
\]
A strictly negative value is still **unproved**. The estimate puts the high-row difficulty in genuinely near-middle parent moduli, but the low sharp terms, including their dependence on k, remain. Neither a count of the moduli nor their tiny log-width bounds their combined signed price.

## 2. An exact square identity

For \(s>0,\ \rho\ge0\) and a real function f on the half-line define
\[
 \Delta_y f(x)=\sum_{S\subseteq[j]}(-1)^{|S|}f(x+y_S),\qquad
 \mathcal M_{\rho,s}(f)=
   \sum_{j\ge0}\frac{\rho^j}{j!}\int_{(0,\infty)^j}
       e^{-s\sum y_\ell}|\Delta_y f(0)|^2\prod_{\ell=1}^j\frac{dy_\ell}{y_\ell},
\]
with the empty term \(f(0)^2\). For compactly supported real Lipschitz functions (also sums with a constant),
\[
 \boxed{\qquad
 \mathcal M_{1,s}(f)=f(0)^2+\frac1s\int_0^\infty e^{-s x}|f'(x)|^2\,dx.
 \qquad}                                                            \tag{3}
\]
To prove this, polarize first at \(f(x)=e^{-a x},g(x)=e^{-b x}\), \(a,b\ge0\). The series for their inner product equals
\[
 \exp\!\left\{\int_0^\infty e^{-sy}(1-e^{-ay})(1-e^{-by})\,\frac{dy}y\right\}
     =\frac{(s+a)(s+b)}{s(s+a+b)}=1+\frac{ab}{s(s+a+b)} .
\]
The middle equality follows by integrating elementary exponentials in a parameter. This is exactly the right-hand bilinear form. Finite combinations therefore give an isometry into the Hilbert direct sum on the left. For the extension put \(v=e^{-x}\) and approximate the derivative of \(f(-\log v)\) in \(L^2[0,1]\) by polynomials. This function is constant near zero and Lipschitz; integration back with the same value at 1 gives uniform convergence and convergence on the right, where the derivative measure becomes \(v^{s+1}dv\). The isometry makes the images Cauchy. For each fixed j the differences converge pointwise, hence coincide almost everywhere with that component of the limit. This proves (3).

Use R97j's reciprocal slices \(d\mu_j^t\) (eliminate the last axis, with factor \(1/(j!\prod y_\ell)\)) and set
\[
 f_a(x)=(1-x/a)_+,\qquad K_j(t)=\int|\Delta_y f_{1/4}(0)|^2\,d\mu_j^t.
\]
This \(K_j(t)\) is the deterministic j-axis density, **not** the arithmetic \(K_d(m)\) in §1. Then
\[
 \boxed{\qquad K(t):=\sum_{j\ge1}K_j(t)=\min(16t,4)\quad
                          \text{for a.e. }t>0 .\qquad}               \tag{4}
\]
Indeed slicing at \(t=\sum y_\ell\), (3) gives transform
\(\int_0^\infty e^{-st}K(t)dt=16(1-e^{-s/4})/s^2\), the transform of the displayed right side. Uniqueness needs only polynomial density: multiply the difference by \(e^{-t}dt\), a finite signed measure, and push forward by \(v=e^{-t}\). All its polynomial moments vanish. The almost-everywhere form suffices under every convolution below.

## 3. Pay for missing orders: an explicit two-color inequality

We need an absolute convolution estimate slightly past the unweighted radius. Put
\[
  K_\rho(t)=\sum_{j\ge1}\rho^j K_j(t),\qquad
  \kappa_\rho(w)=K_\rho(1-e^{-w})\quad(w>0).
\]
For \(\rho=4/3\) we show
\[
              \int_0^\infty e^{-13w/2}\kappa_\rho(w)\,dw
                         <1088/1089<1 .                              \tag{5}
\]
Set \(\theta=1/3\). Split the j axes of \(\mathcal M_{1+\theta,s}(f_a)\) into two colors with respective intensities 1 and \(\theta\). For each fixed vector in the second color apply (3) to its difference of \(f_a\) as a function of x. Derivation commutes a.e. with these finite differences, and Tonelli applies to all the squared terms, giving
\[
 \mathcal M_{1+\theta,s}(f_a)
 =\mathcal M_{\theta,s}(f_a)+
    \frac1{s a^2}\int_0^a e^{-s x}
            \mathcal M_{\theta,s}\big(1_{[0,a-x]}\big)\,dx.           \tag{6}
\]
Point values at the jump affect at most a null set in (6). The first term minus 1 is at most \(\theta(1-e^{-sa})/(sa)^2\) by (3).

For \(j\ge1\), the difference at zero of \(1_{[0,t]}\), regarded as a function of t and zero at negative t, is an alternating sum of half-line indicators with zero total coefficient. Its Fourier transform off zero is
\(\prod_{\ell}(1-e^{-i\xi y_\ell})/(i\xi)\), using radians. It is compactly supported, so this formula is valid for Plancherel. Consequently
\[
 \begin{split}
 \int_0^\infty\{\mathcal M_{\theta,s}(1_{[0,t]})-1\}\,dt
 &=\frac1{2\pi}\int_{\mathbb R}
     \frac{(1+(\xi/s)^2)^\theta-1}{\xi^2}\,d\xi\\
 &=\frac{2\theta}{\pi s}\int_0^\infty(1+v^2)^{\theta-1}dv
 <\frac8{9s}.
 \end{split}                                                        \tag{7}
\]
For the first equality use Tonelli and \(\int_0^\infty e^{-sy}|1-e^{-i\xi y}|^2dy/y=\log(1+(\xi/s)^2)\), by differentiation in \(\xi\). For the second integrate by parts; bound the last integral by \(1+\int_1^\infty v^{-4/3}dv=4\), and use \(\pi>3\).

Set \(s=11/2,\ a=1/4\). Bound the excess over 1 inside (6) using (7), and keep the constant part exactly. Then
\[
 \mathcal M_{4/3,s}(f_a)-1
 \le\frac{(1+\theta)(1-e^{-sa})+8/9}{(sa)^2}
 < \frac{(1+8/9)64}{121}=\frac{1088}{1089},
\]
since \(11/8<\log 4\) (use the first two positive atanh terms of \(\log2\)). The left side of (5) is \(\int_0^1(1-t)^{11/2}K_{4/3}(t)dt\), bounded by this Laplace price. This proves (5).

For use below recall from R97j (7) that
\[
 A_i=f_i-\sum_{j<i} A_{i-j}*\kappa_j^{(0)},\qquad
 E_i\le f_i+\sum_{j<i} E_{i-j}*\kappa_j^{(0)},\qquad
 \kappa_j^{(0)}(w)=K_j(1-e^{-w}),
\]
where the sums use \(j\ge1\), the \(A_i,E_i\) integrate the continuum coefficient and its absolute value, and \(f_1=2(1+e^{-w}),\ f_2=2(1-e^{-w}),\ f_i=0\) otherwise. Applying (5) to partial sums and using monotone convergence yields
\[
             \int_0^\infty e^{-13w/2}\sum_{i\ge1}\rho^i E_i(w)\,dw
                       \ll1,\qquad \rho=4/3 .                         \tag{8}
\]
In particular unweighted summation of the signed convolution identity on bounded w-intervals is justified.

## 4. The unattenuated solution is stable

Write \(A_*(w)=\sum_{i\ge1}A_i(w)\). By (4), (8) the equation is
\[
       A_*=4-A_* *\kappa,\quad
       \kappa(w)=\min(16(1-e^{-w}),4).
\]
Use its continuous representative. Put \(b=\log(4/3)\),
\(g(w)=16 e^{-w}1_{0<w<b}\) and \(G(w)=\int_w^\infty g(v)dv\). Thus \(\kappa=4-G,\ \kappa(0)=0\),
\(\int g=4,\ \int G=\int w g(w)dw=4-12b\).
Differentiate on the half-line:
\[
 A_*(0)=4,\qquad A_*'=-g*A_*,
 \qquad A_*'+4A_*= (G*A_*)'=4G-G*g*A_* .
\]
With \(r(w)=e^{-4w}\) this gives \(A_*=4r+4r*G-r*G*g*A_*\). The last kernel has norm strictly below one in \(L^1(e^{w/2}dw)\):
\[
 \int_0^\infty e^{w/2}(r*G*g)(w)\,dw
 \le \frac4{4-1/2}\,e^{b}(4-12b)<1
\]
using \(b>2/7\). Apply the resulting contraction first on finite intervals, then increase their lengths. This proves absolute integrability with the indicated exponential weight. Now \(A_*'=-g*A_*\) is integrable, so \(A_*(w)\to0\). Integrating the derivative gives \(\int_0^\infty A_*=1\). In particular
\[
           \left|4\int_0^W A_*(w)dw-4\right|\ll e^{-W/2}.             \tag{9}
\]
The sign in the differentiated equation and the subtraction of \(G*g*A_*\) are both important.

## 5. Pass to the actual, unattenuated high rows

We prove the uniform comparison
\[
 \limsup_X\sup_{0\le W\le k/25}
 \left|\sum_{d\le X^{(1-e^{-W})/2}} R_d^{\rm hi}
           -4\int_0^W A_*(w)\,dw\right|
 \ll (1+k)^2\exp\!\left(-k\left(\log(4/3)-41/150\right)\right).        \tag{10}
\]
Here are the details of the truncations.

* First cut by the **core** \(t=d/(d,U)\). The discrepancy from a cut on d is \(o_X(1)\) at each fixed k, uniformly in W. The changed rows have \(\log_X d\) within \(\log_X U=O_k(1/L)\) of the threshold. By R97i (4) we may bound their total by the absolute low-incidence sum there plus \(o_X(1)\). Remove tiny non-trigger primes at the cost in R97i (5), then let their cutoff tend to zero after X. On compact cuts, if d contains a non-trigger prime, fix the other factors and confine this prime to the shrinking interval. The two-root bound on the largest complementary prime in R97i §2 and the vanishing reciprocal cost of the restricted prime give \(o_X(1)\) uniformly. Here one may drop repeat restrictions for an upper bound, just as there. If d consists only of primes in U, R97i (6) gives \(O_k(1/L)\) and the unrestricted low-incidence count grows only as \(O_k((1+\log L)^k)\).
* By R97i (3) the core-cut sum can be replaced at \(o_X(1)\) by \(\sum_{t>1,w_t\le W} a_t^*(X)R_t\). Choose \(Y=P_k\) there. Replace each \(R_t\) by the **full** \(G_t=[1_{t\mid n,\,3\nmid n}W_t(n/t)]\) of R97j (11). This second step has a cost, estimated below. For the full measure, R97j (12) gives \(4\int_0^W\sum_{i<k}A_i(w)dw+o_X(1)\), uniformly. By (8), the price of inserting the remaining formal orders \(i\ge k\) is \(O(\rho^{-k}e^{13W/2})\).
* For the cost of \(G_t-R_t\), make all compact cuts exactly as in R97j §4 using \(w_t\le k/25\le k\). In particular, the extra small-prime test uses the conditional square Gram and the margin \(u_k/4\) there, not an assumption on the actual quotient's factorization. The omitted complementary orders \(j=\Omega(n/t)\) are included in \(j\ge k+1-i\), where \(i=\Omega(t)<k\). We recall (6) of R97j in the slightly larger fixed range needed here:
\[
    \sum_{j\ge1}\rho'^{\,j-1}
       \int\mathcal W_{u/4}(y)\,d\mu_j^{1/2+u}(y)
           \ll u^{-\rho'},\qquad
     0<u<1/2,\qquad \rho'\in\{4/3,7/5\}.                            \tag{11}
\]
The same Fourier-tent proof applies. The last-axis elimination costs at most 2; the inactive price is \(\le(4/u)^{\rho'}\). At separated frequencies the integrable majorant uses \((1+|v|)^{-2}(1+|v'|)^{\rho'-2}\) for \(2|v'|<|v|\) or its transpose. At comparable dyadic size T the bound is \(O(T^{2\rho'-3}\int_0^{4T}(1+w)^{-\rho'}dw)=O(T^{-1/5})\), summable. Both constants are absolute.

For \(w\ge\log2\), take the bound (13) of R97j exactly as stated, costing \(O(i^2)\) because the largest t-prime has exponent at least \(1/(4i)\). For \(0<w<\log2\) use instead the **largest complementary prime**. Its exponent is at least \(1/(2j)\); fixing the other primes and using the same two-root estimate costs \(O(j^2)\). To check the slice, the t-primes are now all free in the reciprocal limit, with factor \(1/i!\). Their sum fixes s for the complementary slice. The remaining \(j-1\) variables have factor \(1/(j-1)!\); restore the missing reciprocal of the largest complementary exponent (at most 1), then use the largest restriction to divide by j. The resulting measure is exactly the same one as (13), apart from \(j^2\) replacing \(i^2\). The sieve constants are absolute on the compact cuts after X tends to infinity. Vanishing strips and repetitions are handled before taking the open-simplex bounds. Thus no k-dependent constant is lost in (11) from the shift condition.

Use \(1\le \rho^{-k+i}\rho^{j-1}\) on the unwanted orders. For \(w<\log2\), absorb \(j^2\rho^{j-1}\ll(7/5)^{j-1}\) and use the bounded price (11) since \(u\ge1/4\). Elsewhere use (11) at \(\rho=4/3\), and \(i^2\le k^2\). With \(|du|=u\,dw\), the total limsup cost up to W is at most
\[
 C(1+k)^2 \rho^{-k}\int_0^W e^{w/3}
                 \sum_{1\le i<k}\rho^i E_i(w)\,dw
       \ll (1+k)^2 \rho^{-k} e^{(13/2+1/3)W},                        \tag{12}
\]
by (8). All absolute prices were taken on the whole window before restricting W, so these bounds are uniform. Since \((13/2+1/3)/25=41/150\), this proves (10). Finally set \(W=k/25\) and apply (9). The inequality \(\log(4/3)>2/7+2/(3\cdot7^3)>41/150+1/80\) absorbs the polynomial factor. This proves (1).

The order of limits is essential throughout. Formula (2) is a scale localization of an exact signed obstruction. The near-middle remainder contains actual high-order incidences, including prime powers; it has not been priced by its width. A visible constant 4 in (1) cancels the old total 4 and must **not** be used as an extra positive main term.
