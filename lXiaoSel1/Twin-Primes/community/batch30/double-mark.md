# Mark every eligible divisor: a two-coordinate credit and a smaller triple remainder

Local refinement of the batch30 tool, not a new task ID. This is a sufficient test, not an upper estimate for its unpaid part. All limits below are for a fixed \(h=+2\) or \(-2\), separately. Inputs retain their upstream status.

## 1. The claim and the common upper bound

Throughout use [least-band §1](least-band.md): \(P=1_{\mathbb P},\ H=2X\prod_{\ell>2,\ \ell\ {\rm prime}}(1-(\ell-1)^{-2})/\log^2 X,\ [g]=H^{-1}\sum_{X<n\le2X}g(n)P(n+h),\ B=[P]\).
Write \(V_j(I)=[1_{\mu^2(n)=1,\Omega(n)=j,\log_X P^-(n)\in I}\,F(n)]\) with \(F(n)=\sum_{d\mid n}\mu(d)(1-2\log_n d)_+^2\), omitting I for the whole layer. On the ordered product simplex \(x\le y\le z,\ x+y+z=1\), or on \(0<x\le1/2\) for two factors, put
\[
 D_2=4x(1-x),\qquad D_3=8xy-2(1-2z)_+^2,\qquad
 d\xi(x)=\frac{dx}{x(1-x)},\qquad d\nu=\frac{dx\,dy}{xyz}.
\]
Here x is the exponent of the least prime. We can use exponents to base n in fixed functions or base X in interval tests. The difference is \(O(1/\log X)\); null boundaries on all relevant compact sets follow from [least-band §2](least-band.md) by box refinement. The product bounds there apply unchanged on \(1/7\le x<1/3\), since a true smallest factor is still a medium axis and the discarded shared-prime correction is \(O(L^{C'}X^{-1/7+o(1)})\). At the top endpoint take a thin box with a medium axis of size at most \(1/3+O(1/\log X)\) as in [LD13](../../round90/long-divisors/prices.md). Thus for simultaneous subsequential limits of **unweighted** true hits in units H one has \(\mu_2\le K\,d\xi,\ \mu_3\le K\,d\nu\), \(K=3.243310\); no ordered factorial is missing.

For any function \(\psi\) write \(J_2(\psi)=[1_{\mu^2(n)=1,\Omega(n)=2}\psi(\log_n P^-(n))]\); this already contains the specified weight, **not** a second factor F. Take
\[
 a=1/7,\qquad b=2/7,\qquad
 \lambda(t)=1_{a<t\le b}\min(4t^2,.26),\qquad
 R=V_2-J_2(\lambda)+V_3((0,a]).
\]
The weight left in the two-prime term is nonnegative. We obtain
\[
  \limsup\{J_2(\lambda)+V_3((a,1])\}<1.303399003,\qquad
  \liminf(B+R)>
    \begin{cases}2.54720094&\text{either sign},\\
                  2.54791827& h=-2\text{ with R93r-A} .
    \end{cases}                                                     \tag{1}
\]
This uses [LD31 (1)](../../round95/long-divisors/phase.md), \(\liminf(B+V_2+V_3)>3.85059995\), **instead of** LD13 or LD30 on the same total. The sufficient inequality \(\liminf R\le\) the corresponding threshold remains open. Its ordinary model \(2+4\log2-\pi^2/6-M(a)-\int\lambda\,d\xi\) is in \((2.5419923,2.5420601)\), where \(M(a)=\int_{x>a}D_3d\nu\) as in LD13. The odd-layer-zero stress profile still has \(B=0,\ R=4-2\int\lambda\,d\xi>3.69428\). Neither model evaluates R for primes.

## 2. A quotient cap that does not require the least factor

For any fixed, bounded, nonnegative piecewise continuous \(\psi\) supported on \((a,b]\), the simultaneous limits satisfy
\[
 \int\psi\,d\mu_2+\int_{x>a}(\psi(x)+\psi(y))\,d\mu_3
 \le\int_a^b C(t)\psi(t)d\xi(t)-G(\psi),
 \qquad d(t)=\min((1-t)/2,1-5t/2),\quad C(t)=2(1-t)/d(t).          \tag{2}
\]
We use \(G(\psi)\ge0\) only on \(a<t\le.206\), as specified below. C equals 4 up to \(1/4\) and increases to 5 at b. The important detail is the **plus** sign between the first and second coordinates. A two-prime row has only its smaller prime eligible. A three-prime row can have two eligible primes, both counted in (2), and its largest cannot be eligible. At first take compact subintervals of the open ranges and finally remove fixed thin strips using the product caps.

Start with the prime at \(n+h\); for **each** prime divisor of n with exponent t in the marked band, upper-sieve the quotient to just below \(d(t)/3\) at level approaching \(d(t)\). Since \(d(t)/3\le a<t\), all the requested incidences are included. This holds when a marked y has another, smaller factor x in the quotient, because we impose \(x>a\). All extra incidences have the correct sign. The limiting upper price against \(dt/t\) is \(2/d(t)\) by the linear-sieve value at ratio 3, with the small presieve of [R15 §§1–3](../../round15/lead/two-mark-gate.md).

For clarity, the two-slot suffix is an **upper** one with square-prefix tests. In [R15 §2](../../round15/lead/two-mark-gate.md)'s marked routing, use t for the single marked prime and d for the remaining level. For a medium Heath–Brown axis \(2\sigma\le\rho\le1/3+\sigma\), if \(\rho\le d-10\sigma\) put t in slot 2 and the suffix in slots 1,3 with capacities \(\min(\rho-\sigma,d-50\sigma)\) and its complement to \(d-50\sigma\). Use \(2d+t\le1,\ 2d+5t\le2\). Otherwise \(t>1/4\); put t in slot 1, with remaining slots 1,2 of capacities \(\rho-\sigma-t,\ t+d-\rho-49\sigma\), slot 3 empty. These are positive on the compact ranges with sufficiently small \(\sigma\), since \(d>t\) for \(t<b\) and \(t+d>1/3\). The tests use \(\rho+t+d-49\sigma<1,\ 5(t+d)-3\rho-245\sigma<2\). In either case the reduced square tests allow the two bins and the reserve covers the tiny modulus on slot 1. The no-medium case has \(t+d\le5/8\), with slack after shrinkage, as required in [R27 §3](../../round27/correlation/axis-lower.md). The mark exceeds every upper-suffix prime and the convolution and disjointness checks are the cited ones; no assertion of uniformity at one fixed prime is needed. This is the same distribution argument, not a use of the lower sign of R15's replacement.

On \(a<t\le.206\) take precisely the positive second-position change of [fractional §2](fractional.md), with t in place of x and \(d=(1-t)/2\). It extends down to a because \(t>d/3\) in the interior; the two additional tests in fractional (2) are still enforced. The Rosser identity on the distinct eligible primes of the quotient and the two separate **polynomial means** are unaffected by the order of the true factors in the integer. With \(v>w\) the first two marked exponents of this upper list, \(b_0=d-v-w,\ b_*=\min(3w,\theta(u)-t-v-w)\), the saved amount is
\[
 G(\psi)=\iiint_{\rm selected}2(1/b_0-1/b_*)_+\psi(t)
                        \frac{dt\,dv\,dw}{tvw}.
\]
Only the better legal placement is used once per cell; selection can be restricted to any fixed union of inner cells. For \(\psi=\lambda\) the script uses cells in §4; for the additional test in §5 take \(G=0\).

## 3. The two-coordinate debit

The choice \(4t^2\) was suggested by the lead's two-mark proposal: \(4x^2+4y^2\ge8xy\). A hard ceiling .26 trims its upper end; any uncovered excess is charged rather than presumed absent. From (2), and then box domination **only for the excess**, the left price in (1) is bounded by
\[
 \begin{split}
 \int_a^b C\lambda\,d\xi-G(\lambda)
   + K\int_{x>a}(D_3-\lambda(x)-\lambda(y))_+\,d\nu
 &=\int_a^b C\lambda\,d\xi-G(\lambda)
   +K\{M(a)-I_{\rm one}-I_{\rm two}\},\\
 I_{\rm one}&=\int_a^b\lambda(x)\log\!\frac{1-x-b}{b}\,d\xi(x),\\
 I_{\rm two}&=\frac12\int_a^b\int_a^b
     \frac{\min(D_3,\lambda(x)+\lambda(y))}{xy(1-x-y)}\,dx\,dy.    \tag{3}
 \end{split}
\]
These are identities for the bills. Indeed if \(x\le b<y\), then \(D_3(x,y)\ge D_3(x,x)\ge4x^2\): the derivative in y is \(8x\) or \(8(z-y)\), and the minimum is \(8x^2-2(4x-1)_+^2\). Hence the covered amount is exactly \(\lambda(x)\). Integrate over \(b<y\le(1-x)/2\). When both x and y are eligible, \(z\ge1-2b>b\), and symmetry gives half a square. When \(x>b\) there is no covered amount.

For \(h=-2\) only, in this **last, uncovered** region \(x>b\) replace \(K\int_{x>b}(30/49)d\nu\) by \((30/49)(3/20)\). This uses [R93r-A](../../round93/repository/lean-triangle.md) exactly as in [least-band §4](least-band.md), because \(D_3\ge30/49\) there. The source saving is \(>.0007173255\) relative to the present K. We do not use any other cell credits there or any other total rough-layer payment with (3).

## 4. Integer receipt

Run `py -3 -B double_mark_check.py` with NumPy. All decisions are by integers or fractions; model masses use the existing directed log and LD13 routines and the alternating Machin formula as in fractional. With \(N=3500,\ R_0=7N,\ N\le i,j<2N,\ c=i+1\), the lower exponents of a cell are \(i/R_0,j/R_0\). Write \(\ell_i=\min(400i^2,26R_0^2)\), using the one-sided value at a. On one such interval bound the mass of \(\lambda d\xi\) between
\[
 \ell_i/(100R_0 c(R_0-c)),\qquad
 \ell_c/(100R_0 i(R_0-i)).
\]
Multiply the upper bound by \(C(c/R_0)\) for the bill and the lower bound by a downward log of \((R_0-c-2N)/(2N)\) for the single-mark credit. The log routine sums the first 16 positive odd powers of the atanh series, rounding down at every step. For the square, both \(D_3\) and the sum of the two marked weights are nondecreasing in each variable (the derivatives after the break are \(8(z-x),8(z-y)\)). Before the outer half, each cell contributes at least
\[
 \frac{\min\{800ij-200(2(i+j)-R_0)_+^2,\ell_i+\ell_j\}}
      {100R_0(i+1)(j+1)(R_0-i-j)} .
\]
Round these contributions down and the bill up at scale \(10^{17}\). In the square sum, interchange i,j, with diagonal cells counted once.

For G the mesh is **\(R_1=3500\)** and indices are those of [fractional §4](fractional.md) with \(500\le i<721,\ k\ge\lceil R_1/40\rceil\). Replace its front factor \(4\alpha(R_1-i-1)\) by \(4i\), since \(\lambda(t)/t=4t\) here. The two floors and the signed 64-bit bounds on the inner sum remain valid, and the outer accumulation uses Python integers. Receipt:
\[
 \begin{array}{rl}
 M(a)<.432803068,\qquad &\int C\lambda\,d\xi<.632687647,\\
 I_{\rm one}>.082432314,\qquad&I_{\rm two}>.141845782,\\
 \#\text{positive change cells}=3,849,705,\qquad&G(\lambda)>.0055997651.
 \end{array}
\]
Use the unrounded endpoints for (1). The script verifies the numerical implications of the given analytic inputs, not those inputs themselves.

## 5. A saving even on the unchanged \(Z_{.163}\) test

This is an **alternative** to (1). For [fractional (1)](fractional.md)'s \(Z=V_2-\alpha V_2((a_0,c])+V_3((0,a_0])\), take \(a_0=.163,\ \alpha=.568,\ c=71/321\). Define
\[
   \eta(t)=4a_0(2t-\alpha(1-a_0))\,1_{.238<t\le.25}.
\]
Then
\[
  \liminf(B+Z-J_2(\eta))>
     \begin{cases}2.67198612&\text{either sign},\\
                   2.67226315& h=-2\text{ with R93r-A}.
     \end{cases}                                                      \tag{4}
\]
Thus even if one omits the extra subtraction on the left, relative to the same LD31 total the lower threshold is higher by \(>.00001218\). Do not count this together with (3).

To check this, consider only \(x>a_0\) in the triple integral. Before the added marks, fractional (4) and [R95a (4)](../../round95/lead/overlap.md) use the common excess
\(E=(D_3-\alpha D_2(x)1_{x\le c})_+\). On the new marked incidences,
\[
             E\ge\eta(x)+\eta(y).
\]
Indeed if \(x\le c\) then y alone can be marked; \(x+y<1/2\) and
\(4x(2y-\alpha(1-x))\ge\eta(y)>0\). Otherwise, if either is marked then \(c<x\le1/4\), hence \(D_3\ge8c^2>2\eta(1/4)\). The marked region misses the one-sided sector \(x>2/7\).

The old charged density for E is at least 3.14 times ordinary measure throughout this marked region. Below .206 it is K. Above .206 use **the particular piecewise density chosen for the old certificate**, not an assertion of a lower bound for the true density: the R95a base is \(3.24065186\ldots\), and the taken grid discount is \(<.1\) by the `w.max()<10**14` check at scale \(10^{15}\) in [overlap95.py](../../round95/lead/overlap95.py). On omitted cells set the discount to zero. The old integral with this density is bounded by the rounded bill and includes the old conservative cell debits. We now charge the smaller \(E-\eta(x)-\eta(y)\ge0\) against that same density, and apply (2) to \(\eta\), restricting its triple measure to \(x>a_0\). Each two-prime incident row also pays \(J_2(\eta)\). The cost is at most \(4\int\eta\,d\xi\). At a fixed marked t the other two factors are in increasing order with smaller exponent from \(a_0\) to \((1-t)/2\), so the ordinary mass of triple incidences is
\(\log((1-t-a_0)/a_0)d\xi(t)\), including both marks when present. The reduction in total bill is therefore at least
\[
 \left(3.14\log\frac{.75-a_0}{a_0}-4\right)
       \int_{.238}^{.25}\eta(t)\,d\xi(t)>.00001218 ,
\]
where using \(t(1-t)\le.25\cdot.75\) suffices. Substitution of LD31 in place of LD30 gives (4). Neither (1) nor (4) establishes a nonzero lower bound for B alone.
