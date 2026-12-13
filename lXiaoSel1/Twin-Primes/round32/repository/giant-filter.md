# R32 · A signed test requiring no modulus with a factor above the square root

**Paper reduction on actual integers.** This changes the coefficient polynomial in [R31](../../round31/repository/signed-second.md), rather than assuming the contributions containing a large prime vanish. The inequality below is unconditional given the cited standard inputs. The required lower bound for the remaining signed expression is **not proved**. The separate comparison with ZZ uses the additional paper inputs of [batch 05](../../community/batch05/arithmetic-targets.md).

## 1. Result and explicit test

Use the dyadic smooth unit-mass V, shift \(h=\pm2\), prime indicator P, \(H=\mathfrak S X/\log^2X,\ b_0=[P,P]\), \(I=(a,b]=(.144,.272]\), and F with three marked primes in I and the fourth above b, as in R31. Here \(J_h=H^{-1}\sum_m V(m/X)P(m+h)F(m)\), \(PF=J_2+J_{-2}+o(1)\). The following parameters are fixed:
\[
 \epsilon=.00003,\qquad \kappa=17/4,\qquad
 K(z)={z\over\epsilon}\int_\epsilon^{2\epsilon}(z-r)_+\,dr.
\]

All exponents are logarithms to base X. The test uses **only** squarefree divisors d satisfying
\[
 X^{.49}<d<X^{1-\epsilon},\quad X^\sigma<P^-(d),\quad
 P^+(d)\le X^{1/2},\quad \#\{p\mid d:p>X^{.001}\}\le40 .             \tag{1}
\]
The .49 may be replaced by any fixed exponent in \((0,1/2)\). The bound 40 does not limit the number of factors at or below \(X^{.001}\). Write D for the list of prime exponents of d. For an ordered selection of j distinct indices A in D write \(x_A=\prod_{i\in A}x_i\), \(\rho=1-\sum A\), and define
\[
 \Psi_*(D)=\sum_{j=0}^3\ \sum_{A\subseteq_oD,\#A=j} x_A C_j(A).
\]
The coefficients, including the empty choice, are as follows:
\[
 \begin{aligned}
 C_0&=\kappa,\\
 C_1(x)&=\kappa\,c_1(x),\qquad c_1(x)=(2-x)/(1-x)^2,\\
 C_2(x,y)&=\begin{cases}3\kappa&x+y<1/2,\\6\kappa&x+y\ge1/2,\end{cases}\\
 C_3(x,y,z)&=
 \begin{cases}
   \kappa\,c_3(\rho),&\rho>1/2,\\
   18\kappa-W_*(x,y,z,\rho),&\rho\le1/2 ,
 \end{cases}\\
 c_3(v)&=(5v+1-c_1((1-v)/3))/v^2,\qquad
 W_*(x,y,z,v)={1_{\{x,y,z,v\}\in F,\ \max(x,y,z,v)\le1/2}\over6xyzv}.
 \end{aligned}                                                     \tag{2}
\]
Use zero for \(W_*\) off its support. The labels in \(W_*\) are unordered: the fourth prime need not be the unmarked one. There is no factor \((-1)^j\) in the price; Möbius acts on the entire selected divisor.

Use the same physical discrepancy as in R31, now with (1)–(2). Explicitly, for \(w=X^\sigma,\ I_h(X)=\int V(u/X)du/\log(u+h)\), let
\[
 \mathcal D^*_{h,\sigma}(X)={1\over H}\sum_{d\text{ in (1)}}
       \mu(d)\Psi_*(D)K(1-\log_Xd)
   \left(\sum_{\substack{m:\ d\mid m\\P^-(m)>w}}
             V(m/X)P(m+h)
         -{I_h(X)\over\varphi(d)}\prod_{2<p\le w}(1-1/(p-1))\right).
\]
Then for each sign
\[
 \boxed{\displaystyle
   \liminf_{\sigma\downarrow0}\liminf_{X\to\infty}
     (J_h+4.25 b_0-\mathcal D^*_{h,\sigma}(X))\ge .12529 .}          \tag{3}
\]
Set \(\overline{\mathcal D}^*=(\mathcal D^*_{2,\sigma}+\mathcal D^*_{-2,\sigma})/2\) for the same X, V and cutoff. Two consequences:

* An iterated lower bound \(\liminf_\sigma\liminf_X\overline{\mathcal D}^*\ge-.03\) would give \(\liminf_X(PF+8.5b_0)\ge.19058\).
* More directly, by [batch 05 (1)](../../community/batch05/arithmetic-targets.md),
\[
 5.25\limsup_X b_0\ \ge\
       \limsup_{\sigma\downarrow0}\limsup_{X\to\infty}
         \left([Z,Z]+\overline{\mathcal D}^*\right)-3.4846979500324. \tag{4}
\]
Thus **3.485 on the joint observable** would suffice; for example the preceding signed lower bound and \(\limsup_X[Z,Z]\ge3.515\) for the same V would suffice. Equation (4) does not add maxima attained at different X.

## 2. A minorant on every ordinary factor simplex

Use the real prime-row weak limits \(\nu\le4\mu_{\sigma,1}\) from [R31 §2](../../round31/repository/signed-second.md). Thus their signed differences from the ordinary measure satisfy \(|\delta\nu|\le3\mu_{\sigma,1}\). All following pointwise assertions are off fixed factor-equality hyperplanes of zero measure. For total-one lists U define
\[
 \mathcal T^0(U)=\sum_{D\subseteq U_{\le1/2}}
               (-1)^{\#D}\Psi_*(D)(1-\textstyle\sum D)^2 .
\]
There is no forty-label restriction at this stage. We claim
\[
                         \mathcal T^0\le \kappa 1_P+1_F .             \tag{5}
\]

First note \(2\le c_1\le6\) on \([0,1/2]\). For \(1/2\le v\le1\), \(3\le c_3(v)\le6\). The upper follows from \(c_1\ge2\), and for the lower multiply by \(v^2(2+v)^2\): the test reduces to \(-3v^4-7v^3+9v^2+21v-11\ge0\), positive at \(1/2\) and increasing since its derivative is at least \(21-15v\). The maximum of \(W_*\) is below \(18\kappa=76.5\). Indeed minimise \(\log(xyzv)\) at the vertices, labelling v as the unique part above b. Up to permutation the vertices are
\[
  (.144,.144,.212,.5),\quad(.144,.144,.272,.44),\quad
  (.144,.272,.272,.312),\quad(.184,.272,.272,.272).
\]
In particular all the prices are nonnegative, and \(0\le\Psi_*\le31\kappa\) since the ordered products in each degree sum to at most one.

Expand \(\Psi_*\) by its ordered marked list A. Its sign is \((-1)^j\) after removing A from the remaining subset selection. Let p be the single exponent \(>1/2\) if present, and zero otherwise. Upon this removal the quadratic differences over the remaining **eligible** parts have respective values
\[
  p^2,\quad u(2p+u),\quad2uv,\quad0
\]
for zero, one, two, and more than two eligible parts, respectively; u and v denote the remaining eligible parts. This follows by taking successive finite differences of the quadratic. A given unordered list A receives multiplicity \(j!\).

**No giant part.** There are at least three parts up to null sets. Divide by the product of all parts. With three parts the sum is \(12\kappa-2\sum_i C_1(x_i)\le0\): each complementary pair has sum above \(1/2\). With four parts the sum is
\[
       4\sum_{i<j} C_2(x_i,x_j)-6\sum_i x_i C_3(U\setminus\{x_i\}).
\]
Exactly one pair in each of the three complementary pairings has sum below \(1/2\). Thus the first sum including its multiplier is \(108\kappa\); the second cancels this constant and leaves \(6W_*(U)\). This is exactly the price \(1_F/\prod x_i\) on this support. With five parts only the negative triple-mark terms remain; with more than five, every term is zero. This proves (5) here.

**One giant p.** The singleton gives \(\kappa\). With k additional parts \(u_i\) let \(s=\sum u_i=1-p\), and divide by \(\kappa\prod u_i\). Every pair of these k parts has sum below \(1/2\), and every selected triple leaves a complement above \(1/2\).
For \(k=1\) the answer is \(2p+u_1-p^2c_1(u_1)=0\).
For \(k=2\) it is
\[
 2-c_1(u_1)(2p+u_2)-c_1(u_2)(2p+u_1)+6p^2\le-6p(1-p).
\]
For \(k=3\) it is
\[
   -2\sum c_1(u_i)+6(6p+s)-6p^2 c_3(p)\le0
\]
by convexity of \(c_1=1/(1-x)+1/(1-x)^2\) and (2). For \(k=4\) the expression is
\[
    72-6\sum_i (2p+u_i)c_3(p+u_i)\le72-18(7p+1)<0.
\]
For \(k=5\) only nonpositive triple terms remain, and for \(k>5\) there is no contribution. This proves (5) without any estimate of prime discrepancies for moduli containing a giant. In particular the giant contribution was not assumed to be small.

## 3. Ordinary comparison

For \(v\in[0,1]\) put \(R(v)=v\) up to \(1/2\) and \(R(v)=1/2+v\log(2v)\) above. For an arbitrary remaining list the alternating quadratic sum with the giant excluded is the unrestricted sum **plus** the unrestricted sum on deleting the giant, if present. This follows by pairing subsets which do and do not include it. The ordinary average of the unrestricted sum at total v is \(v+(v-2\sigma)_+\) for \(v\ge\sigma\): the singleton and pair terms, respectively. The extra integral over an omitted giant tends to \(\int_{1/2}^v 2(v-p)dp/p\) for \(v>1/2\). Thus the limiting multiplier is \(2R(v)\) uniformly. An empty residual has zero quadratic sum.

Ordered marks cancel their reciprocal coordinates. Write \(f_*=m(F\,1_{\max\le1/2})\) for the ordinary mass. By [the ordinary F calibration](../../community/batch05/arithmetic-targets.md), and discarding all marked triples of sum below \(1/2\) by their simplex volume,
\[
     f_*\ge .10639-(.5-3a)^3/(36a^3\cdot .5)>.10053 .
\]
The price of \(W_*\) in the ordinary integral is \(2f_*\): v is at most \(1/2\), and by symmetry its average in the integrand weighted by \(W_*\) is \(1/4\). The remaining contribution is \(2\kappa J\), where \(s=1-v\) and
\[
 \begin{split}
  J={}&R(1)+\int_0^{1/2} v(18v^2-3v-9/4)\,dv\\
     &+\int_{1/2}^1 R(v)
        \left\{-\frac{1+v}{v^2}+3s-\frac{s^2}{2}c_3(v)\right\}dv .
 \end{split}
\]
Indeed the free volume densities for one, two and three labelled coordinates in \([0,1/2]\) at total s are \(1_{s\le1/2},\ \min(v,s),\ (s^2-3(s-1/2)_+^2)/2\). This gives each term by (2), with alternating signs. The directed computation in [giant_filter.py](giant_filter.py) gives \(J>-.00450\) and hence
\[
                      \lim_{\sigma\downarrow0}\int\mathcal T^0\,d\mu_{\sigma,1}>.1628. \tag{6}
\]
For reproducibility the second integral uses intervals of width \(1/400000\). Take R at the upper endpoint, the first negative term at the lower v, the positive term at the smaller s, and the product \(s^2 c_3\) at the larger s with upper numerator and lower denominator for \(c_3\). The braces are negative. The logs use sixteen positive atanh terms with argument \((2v-1)/(2v+1)\le1/3\), upward rounding and one final unit of size \(10^{-15}\) for the tail. All comparisons in the script are integer or rational.

## 4. Smoothing, a tail bound and the small moduli

Write \(\mathcal T^\epsilon\) for the same selection sum with \(K(1-\sum D)\) in place of the square. The comparison in (5) uses the **unsmoothed** polynomial. We smooth only against \(\delta\nu\). At fixed selected marks A, write \(C^\epsilon,C^0\) for the unrestricted alternating subset sums at the remaining total with K and the square respectively, as in [R31 (6)](../../round31/repository/signed-second.md). From R31 (6)–(7), the ordinary integral of \(|C^\epsilon-C^0|\) at fixed total \(v\ge7\epsilon\) is at most \(7.825\epsilon+o(1)\); on free lists of total below \(7\epsilon\) it is at most \(75.5\epsilon^2+o(1)\), including the singleton correction. The empty list costs zero. Excluding the giant adds a term with integrated bound
\[
                       7.825\epsilon\log2+151\epsilon^2+o(1)
\]
uniformly in the initial total: integrate the fixed-total bound against \(dp/p\) for giant p and the short-total integral with \(1/p\le2\).

The volume for j labelled entries up to \(1/2\) with total at most one is \(V_j=(1-j/2^j)/j!\), and for \(j>0\) its density in the total is at most \(1/(j-1)!\). Thus using (5) of R31 for \(|\delta\nu|\) with factor 3, and \((c_j)=(1,6,6,18)\) here denoting coefficient bounds in units of \(\kappa\), we get
\[
 \left|\int(\mathcal T^\epsilon-\mathcal T^0)\,d\delta\nu\right|
 \le 3\kappa\epsilon\sum_{j=0}^3 c_j
  \left\{V_j(1.694\cdot7.825+151\epsilon)
       +1_{j\ge1}\frac{75.5\epsilon}{(j-1)!}\right\}+o(1)
 <1250\epsilon+o(1).
\]
The \(o(1)\)'s are for \(\sigma\downarrow0\).

To impose the cap in (1), use [R31 (11)](../../round31/repository/signed-second.md) on residual labels in \((.001,.5]\), never counting a giant. After extracting a set of excess labels, the remaining test is again \(C^\epsilon\) with the giant excluded. Its absolute ordinary integral for \(v\ge7\epsilon\) is below 6: the unrestricted bound 3, plus at most \(3\log 2+2\cdot .001\) on deleting a possible giant. Its free-list integral for totals below \(7\epsilon\) is below .001 as before, since no giant can occur. The threshold for extracted labels is at least \(41-3=38\). Using \(7^l/l!\) for their mass and \(1000\cdot 7^{l-1}/l!\) for their total-size density, the same inversion gives an overall cost at most
\[
                   3\kappa\cdot31\cdot7\cdot1100\,7^{38}/38!<.00001.
\]
All estimates and the arithmetic comparison in [R31 §5](../../round31/repository/signed-second.md) apply to the remaining bounded coefficient, with the extra restriction \(P^+(d)\le X^{1/2}\) a fixed selection cutoff. Thus after the capped smoothing the signed difference integral equals \(\mathcal D^*_{h,\sigma}\) in the stated limits: below .49 by ordinary Bombieri–Vinogradov, and for the subtracted term by ordinary harmonic summation. In particular the conditioning weights and the sign are unchanged. Equation (3) follows from (5), (6), and \(.1628-1250\epsilon-.00001=.12529\).
