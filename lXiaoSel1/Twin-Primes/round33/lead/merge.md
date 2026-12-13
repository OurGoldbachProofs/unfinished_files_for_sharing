# R33 · Centering after eliminating the giant prime

**Integer reduction, not an estimate of the outstanding signed discrepancy.** The coefficients in the two tests of R32 were incompatible. Here we reprice all the differences at once: the divisor is never required to have a factor above the square root, and the top exponent can be reduced from .99997 to .9998 while retaining the earlier sufficient signed threshold. No Elliott–Halberstam assumption enters this deduction. The improvements concern sufficient conditions only.

## 1. Statement and test

Use [R32 giant-filter §1](../../round32/repository/giant-filter.md), including the exact test \(\mathcal D^*_{h,\sigma}\), but with the following changes. The sign is \(h=\pm2\), P means prime, F is the product of four primes with exactly three exponents in \((.144,.272]\), the other above .272. Exponents are logarithms to base X. Write \(H=\mathfrak S X/\log^2 X\), \(J_h=H^{-1}\sum_m V(m/X)P(m+h)F(m)\) and \(PP=[P,P]\), with the same smooth nonnegative V of integral one in \((1,2)\). For a fixed \(0<e\le1/4400\), set \(\lambda=23e/19,\ \kappa=17/4,\ w=X^\sigma\). Use precisely the kernel \(K_e(t)=t(t-\lambda)+e^2 q(t/e)\) of [R32 centered §1](../../round32/lead/centered.md); it vanishes on \([0,e]\).

Use squarefree d with
\[
 X^{.49}<d<X^{1-e},\qquad w<P^-(d),\quad P^+(d)\le\sqrt X,
 \qquad \#\{p\mid d:p>X^{.001}\}\le40.                              \tag{1}
\]
This last cap is not on the entire number of prime factors. With D the list of prime exponents of d and \(I_h=\int V(u/X)\,du/\log(u+h)\), our signed test is
\[
 \mathcal D_{h,\sigma}^{\rm m}=\frac1H\sum_{d\text{ in (1)}}
 \mu(d)\Psi(D)K_e(1-\log_X d)
 \left(\sum_{\substack{d\mid m\\P^-(m)>w}}V(m/X)P(m+h)
       -\frac{I_h}{\varphi(d)}\prod_{2<p\le w}(1-1/(p-1))\right).
\]
Each ordered mark list A of j distinct indices in D contributes \(x_A C_j(A)\) to \(\Psi(D)\), where \(x_A\) is the product of its exponents and \(0\le j\le3\). With \(v=1-\sum A,\ W_*=1_{\{x,y,z,v\}\in F,\ \max\le1/2}/(6xyzv)\), zero outside this support, take
\[
\begin{aligned}
 C_0&=\kappa,\qquad C_1(x)=\kappa c_1(x),\qquad
 c_1(x)=\frac{2-x-\lambda}{(1-x)(1-x-\lambda)},\\
 C_2(x,y)&=\kappa(3+3\,1_{x+y\ge1/2}),\\
 C_3(x,y,z)&=\begin{cases}
 \kappa c_3(v),&v>1/2,\\
 (18\kappa-W_*)/(1-4\lambda),&v\le1/2,
 \end{cases}\qquad
 c_3(v)=\frac{5v+1-3\lambda-c_1((1-v)/3)}{v(v-\lambda)} .
\end{aligned}                                                        \tag{2}
\]
The W-test is symmetric over **all four** arguments. There is no extra sign on the odd marks in the physical sum.

For either sign we prove
\[
 \liminf_{\sigma\downarrow0}\liminf_{X\to\infty}
 (J_h+\kappa PP-\mathcal D_{h,\sigma}^{\rm m})\ge N_e.                 \tag{3}
\]
The certificate [merge.py](merge.py) gives:

|e|using R20 test A for the density bound|using only R31's BV density bound|
|---|---:|---:|
|1/5000|.13035|.12357|
|1/20000|.15604|.15438|
|1/4400|.12561|.11789|

The parameter e changes the price as well as the upper limit. In particular the first row on the left would give \(PF+8.5 PP\ge .20070-o(1)\) **if** the iterated lower limit of the two-way average of this signed test were at least \(-.03\). We have no such bound.

## 2. Minorant on unweighted factor lists

On total-one lists U take the alternating subset sum over \(D\subseteq U_{\le1/2}\), with \(\Psi(D)\) but the polynomial \(K_0(t)=t(t-\lambda)\) instead of the cutoff. There is no cap at this stage. Call the result \(T^0\). Then off null label equalities,
\[
                 T^0(U)\le \kappa1_P(U)+1_F(U).                      \tag{4}
\]
In fact \(2\le c_1\le6.01\), and it is convex by expanding it as \(1/(1-x)+1/[(1-x)(1-x-\lambda)]\). On \(1/2\le v\le1\), \(3\le c_3(v)\le6.01\). For the lower bound the unperturbed numerator less \(3v^2\) is at least \(11/144\): multiply by \((2+v)^2\) and use the increasing polynomial in giant-filter §2 with value \(11/16\) at \(1/2\). The numerator changes by at most \(12\lambda\), since \(c_1-c_{1,0}\le9\lambda\). The upper follows from \((5v-1)/v^2\le6\). By the same four vertices checked in giant-filter §2, \(0\le W_*\le18\kappa\). Thus each \(C_j/\kappa\) is nonnegative and bounded by \(b_j=(1,6.01,6,18.03)_j\).

Extract the j marks. Let p be the unique giant part above 1/2, or zero. The residual finite differences over zero, one, two, or more eligible unmarked parts are respectively
\[
           p(p-\lambda),\quad u(2p+u-\lambda),\quad 2uv,\quad0 .
\]
Each unordered mark set contributes multiplicity \(j!\) and sign \((-1)^j\). Without a giant there are at least three parts. For three parts divide by their product: the sum becomes \(12\kappa(1-3\lambda)-2\kappa\sum c_1(x_i)\le0\). For four, the same division gives
\[
 4\sum_{i<j} C_2(x_i,x_j)-6\sum_i(x_i-\lambda) C_3(U\setminus\{x_i\})
 =108\kappa-6(18\kappa-W_*)=6W_* ,
\]
using complementary pairs. For five only nonpositive terms survive; larger lists give zero.

With a giant p and k other parts \(u_i\), the singleton is \(\kappa(1-\lambda)\le\kappa\). For \(k\ge1\) divide by \(\kappa\prod u_i\). At \(k=1\) (2) gives zero. At \(k=2\) the value is
\[
 2-\sum_{i=1}^2 c_1(u_i)(2p+u_{3-i}-\lambda)+6p(p-\lambda)
 \le-6p(1-p)+(4-6p)\lambda\le0.
\]
At \(k=3\) the value \(-2\sum_i c_1(u_i)+6(5p+1-3\lambda)-6p(p-\lambda)c_3(p)\) is nonpositive by convexity. For \(k=4\) it is bounded by \(72-18(7p+1-4\lambda)<0\), since each triple leaves the complementary total \(p+u_i\) and \(c_3\ge3\). At \(k\ge5\) all surviving terms are nonpositive. This proves (4); we have not set a large-prime discrepancy to zero.

## 3. Ordinary integral

Use the ordinary factor-list measures \(\mu_{\sigma,v}\) of [R31](../../round31/repository/signed-second.md). As \(\sigma\downarrow0\) the unrestricted residual polynomial sum at total v has ordinary integral \(2v-\lambda+o(1)\) for fixed \(v>0\), by the singleton and pair contributions. Excluding the giant adds the unrestricted sum with that part deleted; integrate this against \(dp/p\) from \(1/2\) to v. Empty residuals cost zero. The combined integral tends to
\[
 2R(v)=\begin{cases}
 2v-\lambda,&0<v\le1/2,\\
 1+2v\log(2v)-\lambda(1+\log(2v)),&v>1/2.
 \end{cases}
\]
The singleton and pair integrals are uniformly bounded, so integration through small v causes no difficulty.

Put \(s=1-v\), \(g=(1-4\lambda)^{-1}\), \(a=.144\). The ordinary contribution of F with no giant satisfies
\[
 f_*\ge .10639-\frac{(.5-3a)^3}{36a^3(1-3a)}>.1012.
\]
Indeed the omitted simplex has \(x,y,z\ge a,\ x+y+z<.5\); on it \(xyz(1-x-y-z)\ge a^3(1-3a)\) by increasing each marked variable. Marking cancels each reciprocal coordinate. The free volume densities at totals s for one to three marks in \([0,1/2]\) are \(1_{s\le1/2},\ \min(s,v),\ (s^2-3(s-.5)_+^2)/2\). The integral of \(W_*\) over the three labels is \(4f_*\), and by symmetry the average complementary v there is \(1/4\). Consequently
\[
 \begin{split}
 M=\lim_{\sigma\downarrow0}\int T^0\,d\mu_{\sigma,1}
   &=2\kappa J+(2-4\lambda)gf_*,\\
 J&=R(1)+\int_0^{.5} R(v)(6v-9g(.25+v-2v^2))\,dv\\
 &\hspace{12mm}+\int_{.5}^1 R(v)(-c_1(s)+3s-s^2 c_3(v)/2)\,dv .
 \end{split}                                                         \tag{5}
\]

## 4. Residual cost and transfer

For the prime row after taking weak limits at fixed \(\sigma\), use \(\nu\le C\mu_{\sigma,1}\) for \(C=4\), or \(C=3.269\) with the additional test A argument in [R32 centered §2](../../round32/lead/centered.md). Put \(\delta=\nu-\mu_{\sigma,1}\). Replace \(K_0\) by \(K_e\) **only in the signed difference integral**. At fixed marks the unrestricted error is the signed \(E_e\) of centered (2); its ordinary mean is \(o(1)\) uniformly at residual totals \(\ge6e\), and its ordinary absolute integral is below \(3.14e+o(1)\). Hence centering permits the factor \(C/2\), independently of whether the giant was selected. More precisely the restricted error is the unrestricted error plus, on lists with a giant, the unrestricted error on deleting it. For the first term center on the whole residual space; for the second, mark the giant and center at the resulting smaller total. This is valid because the ordinary Palm measure of the extra mark has density \(dp/p\), and the domination is preserved on disintegration. No centering is used at totals below \(6e\).

The high-total cost is at most \(3.14e(C/2)A+o(1)\), where the term \(1+\log(2v)\) includes the deleted-giant payment and \(W_*\) is dropped only for this upper bound:
\[
 A=\kappa\left[1+\log2+\int_0^{.5}(6v+9g(.25+v-2v^2))\,dv
 +\int_{.5}^1(1+\log(2v))(c_1(s)+3s+s^2 c_3(v)/2)\,dv\right].
\]
On free residual lists of total below \(6e\), the ordinary absolute error integral is at most \(44e^2+o(1)\) by centered (4). With no deletion, for \(j>0\) use the volume density bound \(1/(j-1)!\); for \(j=0\) the total is one. With a deletion, the marks have sum below .5 and \(1/p\le2\). The cost of both short cases is at most \((C-1)Be^2+o(1)\), with
\[
 B=\kappa\sum_{j=0}^3 b_j\left(\frac{88}{2^j j!}
               +1_{j>0}\frac{44}{(j-1)!}\right).
\]
To impose the cap, apply giant-filter §4 unchanged except for the price sum \(<32\kappa\): the high-total ordinary absolute integral of the unrestricted cutoff differences is below 3, the short free integral below .001 by centered §4, the giant-excluded one below 6 at high totals. The cost is bounded by \(3\kappa\cdot32\cdot7\cdot1100\cdot7^{38}/38!<.00001\). Finally below .49 use ordinary BV as in R31 §5, with the same true presieve, harmonic subtraction and order of limits. Thus by (4)
\[
 N_e=M-3.14e(C/2)A-(C-1)Be^2-.00001
\]
is admissible. The rational script lower-bounds M and upper-bounds A and B. For \(v>.5\) it takes 100000-grid upper endpoints for R and the numerator of \(c_3\), lower endpoints for its denominator, and the larger \(c_1(s),s^2\) on each interval. The negative bracket in (5) uses the smaller positive term \(3s\). All logs there are rounded up by sixteen positive atanh terms plus an explicit tail allowance.

## 5. Connection to the open bound

Take \(\mathcal Z\) of [R32 zz-linear](../../round32/correlation/zz-linear.md), with one direction fixed, and \(\overline{\mathcal D}^{\rm m}=(\mathcal D_{2,\sigma}^{\rm m}+\mathcal D_{-2,\sigma}^{\rm m})/2\). The same-X argument of [R32 joint](../../round32/lead/joint.md) yields
\[
 5.25\limsup_X PP\ \ge\
 \limsup_{\sigma\downarrow0}\limsup_X(\mathcal Z+\overline{\mathcal D}^{\rm m})
   +1.9508^2-.0021-3.6099879500324+N_e.
\]
With \(e=.0002,\ C=3.269\), a same-subsequence bound of at least \(-.3238\) on this signed sum would suffice. It is not proved. In particular the square-root restriction applies to \(\mathcal D^{\rm m}\), **not yet** to the separate term \(\mathcal Z\) in this display.
