# A fixed-shift lower bound for a whole signed output strip

**B34 · Local paper calculation.** The input is exactly [B33 §§1,3](../batch33/center.md). The bounds below are unconditional *on the cited local paper proofs of the upper-sieve transfers*, not on either open B33 lower estimate. They do not establish an asymptotic for products of primes in shifted boxes. No other shift, true-prime output, or model is inserted.

## 1. The actual block

Let \(X\to\infty\) through integers, \(L=\log X\), \(H=\mathfrak S_2X/L^2\), \(\mathfrak S_2=2\prod_{\ell>2\ {\rm prime}}(1-(\ell-1)^{-2})\). Set \(a=1/7,\ b=2/7\).
For \(X<n\le2X\), take \(m=n+2\) and
\[
 G_X(n)=
 \begin{cases}
 w(\log_n p),&n=pq,\ X^a<p<q,\ p,q\ {\rm prime},\\
 0,&\text{otherwise},
 \end{cases}\qquad
 w(t)=4t(1-t)-1_{a<t\le b}\min(4t^2,13/50).
\]
Put \(W_0=\int_a^{1/2}w(t)\,dt/(t(1-t))\in(1.27574556219,1.27574556220)\), as enclosed in [B33](../batch33/center_check.py). Write
\[
 Z(m)=\sum_{d\mid m}\mu(d)(1-2\log_m d)_+,\quad
 T_{>c}=\frac1H\sum_{X<n\le2X}G_X(n) Z(m)
 1_{\{\mu^2(m)=1,\ k=\omega(m)\ge4\ {\rm even},\
 P^+(m)<\sqrt m,\ P^-(m)>m^c\}} .
\]
This is the actual signed T restricted only at its least factor. For \(1/6\le c<1/4\) it consists solely of four distinct primes \(r_i\) (the six-fold equality is excluded). With \(x_i=\log_m r_i,\ \sum x_i=1\) it has \(\max x_i<1/2\). By complementary subset expansion, or B33 §3,
\[
 -Z(m)=4\min(\min x_i,1/2-\max x_i)=1-4\max_i |x_i-1/4|=:D(x).
\]
Let
\[
 I(c)=\frac1{4!}\int_{x_i>c,\ \sum x_i=1}
        D(x)\frac{dx_1\,dx_2\,dx_3}{x_1x_2x_3x_4}.
\]
We prove
\[
 0\le\limsup_X(-T_{>c})\le 3.57326\, I(c).                         \tag{1}
\]
In particular
\[
 \boxed{\liminf_X T_{>7/32}>-.01085822,\qquad
        \liminf_X(T_{>7/32}+W_0 I(7/32))>-.00698156.}              \tag{2}
\]
The second is the deficit relative to the ordinary reference for **this strip**. A broader, alternative consequence is \(\liminf_X T_{>1/6}>-.171247\). It includes (2); the two bounds cannot be added.

## 2. Switching direction before applying a positive sieve

Use \(m\), not \(n\), as the actual product of primes in the distribution theorem. Set \(Y_z(n)=1_{P^-(n)>X^z}\). For any nonnegative bounded symmetric Riemann-integrable f of four exponents summing to 1, supported on \(\min x_i\ge 1/6\), one has
\[
 \limsup_X\frac1H\sum_{\substack{X+2<m\le2X+2\\m=r_1r_2r_3r_4\\
                       r_1<r_2<r_3<r_4\ {\rm prime}}}
     f(x) Y_z(m-2)
 \le U(z)\int f\,d\nu_4,\qquad
 d\nu_4=\frac{dx_1dx_2dx_3}{4!\prod_i x_i},                       \tag{3}
\]
where
\[
 U(z)=\begin{cases}
 \displaystyle\frac{10}3\left(1+\int_1^{.6/z-2}\frac{\log v}{1+v}\,dv\right),
                  &a\le z<1/5,\\[2mm]
 3.243310,&z=1/5 .
 \end{cases}
\]
Here the reversed sign \(-2\) merely rewrites \(n=m-2\). We give the transfer details because [R76c's stated theorem](../../round76/correlation/cap.md) alone only lists two and three prime inputs above .265.

* Split into fixed small boxes in the ordered exponents, with ordinary counts \((\int_{\rm box}f\,d\nu_4+o(1))X/L\) when the permutation copies are included in the integral. This follows by the prime number theorem on the largest prime and Mertens on the other three; sorting accounts for \(4!\). Use step majorants, with thin outer boxes at boundaries. The \(O(1/L)\) changes from \(\log_m\) to \(\log_X\), and order ties, are covered before shrinking these boxes. One can keep all enlarged boxes above .16 and the smallest axis below .26. The dyad translation costs at most four rows. A repeated prime in these boxes costs \(O(X^{1-.16}+\sqrt X)=o(H)\) by counting multiples of squares.
* In the transfer proof [R84c §1](../../round84/lead/joint.md), [R80 §1](../../round80/lead/clip.md), take the genuine smallest prime of exponent \(u\in[.16,.26]\) as the medium rough Siegel–Walfisz axis. The other three primes have bounded product multiplicity. In dyadic boxes with disjoint ordered axes the two coefficients are independent before the product cutoff; use the same interval separation as there. No balanced HB expansion or opposite primality is needed. The same four-prime use above .206 is recorded in [R86b §1](../../round86/lead/fixed-axis.md); only the wider alternative here may meet opposing primes. Actual progressions are reduced at odd moduli. The nonunit principal correction per product after recombination is
\[
 \ll\sum_{d\le X,\ (d,m)>1}\tau(d)^C/\phi(d)
 \ll L^{C'}\sum_{r\mid m,\ r\ {\rm prime}}1/r\ll L^{C'}X^{-.16}.
\]
Indeed peel off a prime r and sum a fixed divisor power over the remaining modulus. For (2) the input primes already exceed all individual sieve primes.
* At \(z<.2\) retain only the original upper Rosser construction of limiting level .6. Its odd cubic tests pass through the first label since \(3z<.6\), and the base slot placement of R80 is unchanged by the smaller cutoff. Use the same exact small-prime indicator and its unsigned bracket error there. The local root density is \(1/(\ell-1)\) at odd primes; 2 is automatic. Thus the ordinary multiplier in H units is \(e^{-\gamma}F(.6/z)/z\), equal to the first formula by the linear-sieve upper function on \([3,4.2]\). No higher-position saving is used here.
* At .2 take the full, single nested upper polynomial of R76c §§2–3, approaching the first cutoff from below as in R84c. On each strict gain the group in slot 2 has exponent \(.2<t<4/15\), residual level \(D=\min((1-t)/2,1-5t/2)>1/3\). The two outer slots \(u-\sigma,D-u-49\sigma\) are positive. After reduction, \(2D+t\le1,\ 2D+5t\le2\) have slack; the omitted labels and suffix have the square prefixes in that proof. This is the same [Pascadi v2 Prop. 4.4](https://arxiv.org/html/2505.00653v2#S4) application, not a distribution estimate for arbitrary moduli of exponent .6. Thus the common multiplier is at most \(10/3-.090023419712347<3.243310\). The four savings are within one expansion. As in those inputs, fix all cutoffs, placements and slacks before taking X large, remove the small-prime bracket error, then shrink slacks and boundary neighborhoods. This proves (3).

For \(z_j=a+j(1/5-a)/8\) and \(h(t)=4t-8t^2\), use the nonnegative majorant
\[
 G_X(n)\le h(a)Y_a(n)+
   \sum_{j=0}^7\big(h(z_{j+1})-h(z_j)\big)Y_{z_j}(n)
        +(1-h(.2))Y_{.2}(n).                                       \tag{4}
\]
There is one exception: \(X^a<p\le(2X)^a\). For each such p count q and \(pq+2\) by the two-root upper sieve through \((X/p)^{1/1024}\) of [B33 §1](../batch33/center.md), since the opposed product avoids those primes. The cost is \(O(X/(pL^2))\); summed over p this is \(o(H)\). This treats the actual jump of w, not a fictitious continuous extension. Else \(t=\log_n p>a\), and \(t>z_j\) implies \(p>X^{z_j}\). On \(a<t\le.2\), \(w=h\) is increasing and (4) rounds it up to the next step, while above .2 the right side is 1. No term is subtracted from an upper bound. Its price is
\[
 C_8=h(a)U(a)+\sum_{j=0}^7(h(z_{j+1})-h(z_j))U(z_j)
                 +(1-h(.2))U(.2)<3.57326.
\]
With a single step the same computation gives only 3.598596. Apply (3) to \(f=D\,1_{\min x_i>c}\) to obtain (1).

## 3. Two exact simplex moments

Put \(\delta=1-4c\le1/3\), \(x_i=c+\delta y_i\). For uniform simplex probability in y write
\[
 P=\prod_i(1-\delta+4\delta y_i),\quad D=1-4\delta\max_i|y_i-1/4|,\quad
 I(c)=\tfrac{16}9\delta^3\,{\bf E}(D/P).
\]
The factor uses ordinary simplex volume \(1/6\). By concavity of \(\log P\) (minimum at a vertex) and AM–GM, \(v=(1-\delta)^3(1+3\delta)\le P\le1\). Therefore
\[
 A+B\le{\bf E}(D/P)\le A+B/v,\qquad
 A={\bf E}D,\quad B={\bf E}[D(1-P)].
\]
Sort \(y_1\le\ldots\le y_4\); the gaps \(z=(4y_1,3(y_2-y_1),2(y_3-y_2),y_4-y_3)\) are uniform on the simplex, since the Jacobian cancels the ordering factor. Now \(1/2-y_1-y_4=(z_2-3z_4)/6\). For any polynomial g of these gaps,
\[
 {\bf E}[Dg]={\bf E}[(1+\delta-4\delta y_4)g]
 -\tfrac\delta6{\bf E}[z_2 g(z_1,z_2+3z_4/4,z_3,z_4/4)] .
\]
This changes variables only on \(z_2>3z_4\), with Jacobian \(1/4\). Using \({\bf E}z^\alpha=6\prod\alpha_i!/(3+|\alpha|)!\):

| c | A | B | upper bound for I |
|---:|---:|---:|---:|
| \(7/32\) | \(55/64\) | \(400151/27525120\) | \(11094613/3651056640\) |
| \(1/6\) | \(5/8\) | \(4147/68040\) | \(29347/612360\) |

The first row gives \(3.57326 I<.01085822\) and \((3.57326-W_0)I<.00698156\); the second gives the stated broader bound. [quarter_check.py](quarter_check.py) computes the moments as products of affine forms. For each upper profile it changes variables to \(q=(.6/z-3)/(.6/z-1)\le3/8\) and integrates \(2\operatorname{atanh}(q)/(1-q)\); the tail after degree N of the integrand is at most \(2q^{N+2}/(1-q)\) *after integration*. All price assertions are rational; small-integer diagnostics do not enter them.

## 4. What is still needed

Let \(T_{\le c}=T-T_{>c}\). With \(c=7/32\), a sufficient outstanding estimate for the T part is
\[
 \liminf_X T_{\le c}\ \ge\ T_0+W_0 I(c)-.00001844,\qquad
 T_0=(1-2\log2)W_0.                                                   \tag{5}
\]
Alternatively an absolute lower bound \(-.4889550\) for that remainder suffices by (2). Neither is proved. In concrete box terms the missing input is a **joint signed discrepancy**. Take the ordered prime products on m with even \(4\le k\le K\), \(\eta\le x_{\min}\le c,\ x_{\max}<1/2\). For each shape cell the measure to compare is the sum of \(G_X(m-2)/H\) versus \(W_0\,d^{{k-1}}x/(k!\prod x_i)\) (symmetrize the shape). Integrate the difference against \(\sum_J(-1)^{|J|}(1-2\sum_{i\in J}x_i)_+\) before taking the lower limit. A shortfall at most .00001844 in the iterated limit \(X\to\infty,\ \eta\downarrow0,\ K\to\infty\) would suffice by [B33 §§1,4–5](../batch33/center.md). At fixed K the small-factor price tends to zero, and the k-tail has an absolute bound, not a fitted numerical constant. The switch above gives an upper comparison. It does not give the lower comparison on positive pieces such as six near-equal factors. In particular it is not valid to trade two upper estimates against each other.

Independently A₂ still requires \(pq+2=rs\) with **four actual prime factors**. A prime-or-semiprime conclusion on either end does not force their simultaneous presence. [Evans, Correlations of almost primes, Thms 1.1 and 1.3](https://arxiv.org/pdf/2102.12297#page=2) allows exceptional shifts in both statements. Theorem 1.1 has the correct order of magnitude but requires a factor of size \(X^{o(1)}\) where this input has \(p>X^{1/7}\). Theorem 1.3 has a larger natural scale: an error small relative to \(H(\log\log X)^2\) need not be small relative to H. Neither gives the fixed \(+2\), two-sided weighted lower bound of B33. This is a check of specific routes, not a claim about all possible approaches. The distinct additional low-segment condition in B33 is unchanged.
