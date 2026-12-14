# R97r-H · A new outer shoulder for the genuine prime / one-or-two-prime quotient

Paper computation for each fixed \(h=+2,-2\) separately. Inputs: [R97g](../lead/recursive.md), [R97h](../lead/signed-pairs.md), [L1](../literature/forced.md) §2–3, [L3](../literature/reverse.md) §1 and their earlier transfer estimates. It does **not** prove a positive lower bound for twins. The new placement uses **separated** marks, not arbitrary coefficients of the pair. L3 already used the intact placement up to .263 in another accounting problem.

## 1. Statement and signs

As in R97h write \(L=\log X,\ H=\mathfrak S_2 X/L^2,\ \mathfrak S_2=2\prod_{l>2\ \rm prime}(1-(l-1)^{-2})\), and
\[
 [g]_d=H^{-1}\sum_{X<dm\le2X}1_{\mathbb P}(dm+h)g(m).
\]
Take **all** \(d=pq,\ 3<p<q\) prime, with \(x=\log_Xp,\ y=\log_X q,\ \beta=x+y\) and \(1/4\le\beta<.302\). Put \(H_d=1/2-\beta,\ Y_d=X^{a(1-\beta)}\), where \(a\in\{.17,.175,.18\}\) is the deterministic cell choice in §3. Use the exact same \(k=3,\delta\to0,C_d,a_d^*,T_{\ge5}\) as R97h. Define
\[
 \mathcal L_d(m)=C_d(m)-
  \sum_{\substack{r\mid m,\ r\le Y_d,\ r\nmid d\\ r\ {\rm prime}}} C_d(r) C_{dr}(m/r),
 \qquad S_{\rm out}=-\sum_d[1_{\Omega(m)\ge3}a_d^*(dm)\mathcal L_d(m)]_d .
\]
Then
\[
 .02139258164901<\liminf(-S_{\rm out})\le\limsup(-S_{\rm out})<2.506079;
 \qquad \limsup\mathcal C_{\rm out}<40.647,                                     \tag{1}
\]
where \(\mathcal C_{\rm out}\) uses R97h (3)'s pre-cancellation absolute integrand on these pairs. In particular \(S_X+S_{\rm out}\) with the original \(S_X\) of R97h satisfies
\[
 \limsup(S_X+S_{\rm out})<-.26331547
\]
using that paper's directed price \(2419228963165/10^{13}\), **not** its coarser displayed .2419. On taking \(T'=T_{\ge5}-S_X-S_{\rm out}\), the sufficient bound becomes \(\liminf(T'-2B_3^\triangle)\le4.26331547\). This is an **open bound on a different remainder**. No credit against an already priced whole \(T_{\ge5}\), against \(T_1\), or against a sieve upper price is inferred.

Indeed use R97g (6): in the coefficient of a triple \(dr\) the polynomial of degree two has vanishing third difference, so the directed term from \(d\) in \(-M_3\) is \(+a_d^*C_d(r)C_{dr}\). We have \(\log_X(dr)\le.302+.18(1-.302)=.42764\), hence all these arrows occur. Even if the same triple occurs in R97h, its **parent** d there has \(\beta<1/4\), so this is a different summand. The argument applies to \(\Omega(dm)\ge5\) exactly, including powers. No terms are created.

Put \(D(t)=4t(1-t)\), \(w(t,h')=\min(1,4t/h')^2\),
\[
 b(x,y)=D(x)w(y,.5-x)+D(y)w(x,.5-y)-8xy,
\quad
 Q_d=[1_{1\le\Omega(m)\le2,\ P^-(m)>Y_d,\ (m,d)=1,\ \mu^2(m)=1}]_d.
\]
The key sign simplification here is \(y\ge1/8\), so \(w(y,.5-x)=1\) and
\[
 \frac{b(x,y)}{xy}=\frac{4(1-x)}{y}
       +4(1-y)\min\left(\frac1x,\frac{16x}{(.5-y)^2}\right)-8>0.               \tag{2}
\]
In fact \(1-x-2y=1-\beta-y>.396\). By the proof of R97h (4),
\[
 -S_{\rm out}=\sum_d b(x,y)Q_d+o(1).
\]
Here the requisite changes to its ranges are as follows. The child slack is \(>.0723\), so even its trigger times both square lengths gives modulus \(\le11X^{.5-.0723/2}<X^{.47}\); the same BV argument works. On the low rows the largest prime is at least \(X^{(1-\beta)/2}\), larger than all radii and triggers and than \(Y_d\), so the exact selector before removing squares is the same. For \(x\le\epsilon\), \(|b|+|a_d^*|\ll xy\) and the absolute price there is \(O(\epsilon)+o(1)\) by the same square transfer. For \(x>\epsilon\) the square losses have a fixed power saving. Finally \(1<H_d/\log_X Y_d<3\), \(H_d/4<\log_X Y_d\). Thus R97h (8),(10) still apply: the upper prices for \(-S_{\rm out},\mathcal C_{\rm out}\) respectively integrate
\[
 \frac{2b}{xyH_d},\qquad
 \frac{8b}{xyH_d}\left(2+16(\log(4/3)-1/4)+
             \log\frac{3a(1-\beta)}{H_d-a(1-\beta)}\right)
\]
against \(dx\,d\beta\) on \(0<x<\beta/2\), \(1/4\le\beta<.302\). For the lower price it suffices to work with fixed compact interior cells; the omitted part is nonnegative.

## 2. Why one can go beyond the intact mark

Write \(\theta(u)=\min((1+u)/2,1-3u/2)\), and allow either
\[
                \Theta=\theta(\beta)\quad\text{or}\quad\Theta=\theta(y).
\]
With \(R=\Theta-\beta\), seek \(t=R/(1-\beta)\ge.462\). Always \(t\le1/2\) on our region. For a fixed cell using one of these placements with \(t\ge t_0\ge.462\) throughout and with fixed a, a lower density for the **integrated** \(\sum_d b Q_d\), per \(b(x,y)\,dx\,dy/(xy(1-\beta))\), is
\[
 c(t_0,a)=\frac{2}{t_0}\log(t_0/a-1)
     -3.24331\left(\frac{.562}{a}-1-\log(1/a-1)\right).                \tag{3}
\]
One may always use zero instead. Formula (3) is shorthand for a lower sum/liminf, not for a pointwise law. It is enough to take compact subboxes with coefficient 1, then approximate continuous b from below on those boxes; the x,y mesh tends to zero **inside** each cell. In particular, no arbitrary post-selected pair weight is put into two slots.

Here are the placement and transfer details. The lower Rosser list on m has prefix squares at R by its alternating cubic descent and the strict initial \(2a(1-\beta)<R\). For the first placement keep pq intact in slot 2 as at L3. For the second place only q in slot 2 and prepend p, of exponent x, to that list. Write \(B=\beta,y\), respectively, for the middle load, and \(R_0=\Theta-B\). We have
\[
 2R_0+B\le1,\qquad 2R_0+5B\le2,\qquad R_0>1/3.
\]
For the last inequality if \(B\le1/4\) then \(R_0\ge.375\). Otherwise \(R_0=1-5B/2\), and \(R_0\ge.462(1-B)\) from \(R\ge.462(1-\beta)\); hence \(B\le.538/2.038<.264\). In the split case \(2x\le .302<R_0\); all later square tests hold by adding x to the suffix tests. Greedy packing therefore puts those entries into capacities \(v,R_0-v\) in slots 1 and 3 for every \(0\le v\le1/3\). The test does not require p to be bigger than the first suffix entry.

Apply precisely L1 §2's compact-cell reserve and R27 transfer: use a true HB3 medium exponent \(l\) with design \(v=l-\eta\); divide the labels and cutoff, but not v, by \(1-100\eta\) before testing, scale capacities back for the reserve, and use a common level just below the infimum after scaling. The strict tests persist on compact interiors; the other inequalities have the same two scaled margins as L1. No-medium terms have full level at most \(5/8\) before scaling. These are placements on **witnessing dyadic tuples**, not different main terms for individual HB3 pieces. On a compact rectangular subbox the p and q indicators have separate weights; bounded multiplicities follow from both exponents bounded away from zero. The constraints on the original sieve list, including its order, are unchanged. For nonrectangular faces first use inner boxes, refining as needed. To pass a constant cutoff one may use the **largest** requested cutoff on each inner box in the lower sieve. Remove higher shapes above the **smallest** cutoff on that box using the least prime of m for the genuine SW axis as at L1 §3. The two cutoffs have the same limit. Vanishing boundary strips, ties, repeated large factors and the omission of p,q from the sieve are paid exactly as there. The absolute cap for higher shapes is inside the ordinary integral, not subtraction of two true upper bounds.

The lower response is \(2\log(t/a-1)/t\), increasing here by differentiation (\(2<t/a<3\)); the upper deletion costs the second term in (3), since \(5<1/a<6\). The denominator \(1-\beta\) occurs only once. Passing from x,y to x,\(\beta\) has Jacobian 1.

## 3. Directed receipt

Run **py -3 -B outer97.py** (pure integers and rational fractions). Use \(N=4000,\ S=10^{16}\), cells \(N\beta\in[j,j+1],\ 2Nx\in[i,i+1]\), \(0\le i\le j,\ N/4\le j<.302N\), ignoring endpoint choices of zero limiting measure. The area is \(1/(2N^2(1+1_{i=j}))\). In units \(1/(2N)\) the x and y enclosures are \([i,i+1]\), \([2j-i-1,2j+2-i]\). Work in units \(1/(4N)\) for the lower endpoints of \(\Theta\):
\[
 T_0=4N-6(j+1),\qquad T_1=\min(2N+2j-i-1,4N-3(2j+2-i)).
\]
Take the larger T (tie: intact) and round \((T-4j-4)/(4N-4j-4)\) down to \(10^{-4}\). This is a valid lower ratio since \((\Theta-\beta)/(1-\beta)\) decreases with \(\beta\) at fixed height. If the rounded ratio is below .462 take \(a=.18\), price 0; otherwise choose the largest nonnegative directed floor (3) among the three a values, tie by larger a. The table for Buchstab is the same upper Riemann recursion as at L1. Each log uses the first 21 positive atanh terms, with a geometric remainder added for upper bounds. Formula (2) uses positive numerator minima and denominator maxima on each branch separately for the lower price, and conversely for the upper. At \(x=0\) the upper of the second branch uses just the linear numerator branch. The upper estimate for the last logarithm in the absolute price uses \(a=.18\), upper \(1-\beta\) and lower \(H_d\). All final cells are rounded **outwards** before summation.

Positive cells and lower prices, in units \(1/S\):

| whole-cell bidder | count | floor |
|--|--:|--:|
| intact | 44440 | 151209372910449 |
| split, \(\beta<.263\) | 10816 | 18238101754402 |
| split, \(.263\le\beta<.30\) | 35755 | 44442217021065 |
| split, \(.30\le\beta<.302\) | 145 | 36124804195 |

Sum 213925816490111; intact-only comparator on the **same** mesh 162668818941205 (not a claim of optimality). Net upper 25060782837029012 and pre-cancellation upper 406464908843346852. In the split cells the sums are proved before conditioning on the two labels; the stronger arbitrary-pair TV conclusion of L1 is **not** inferred there.
