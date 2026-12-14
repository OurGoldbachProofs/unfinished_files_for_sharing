# R97h · A strictly negative block inside the original high-order recursive test

**Paper statement.** We extract specified summands, not a subset of integers on which every summand has a sign. No new term of total mean zero is appended. Inputs: the kernels and ordinary BV estimates of [R97g](recursive.md), and the genuine one-or-two-prime quotient lower bound [R97-L1 (1)](../literature/forced.md) with **its** stated earlier paper inputs. This is not a positive lower bound for twins. No priority claim.

## 1. Block and sign

Take either fixed \(h=+2\) or fixed \(h=-2\), \(L=\log X,\ H=\mathfrak S_2 X/L^2\), with \(\mathfrak S_2=2\prod_{r>2\ \mathrm{prime}}(1-(r-1)^{-2})\). Write
\[
 [f]_d=H^{-1}\sum_{X<dm\le2X}1_{\mathbb P}(dm+h) f(m),\qquad [f]=[f]_1.
\]
Use exactly \(k=3,\ \delta\to0,\ \delta\ge1000\log L/L\), and \(F,C_d,a_d^*,M_3,A,B_X,B_3^\triangle,T_{\ge5}\) of R97g. In particular \(B_X=[1_{\mathbb P}]\), \(B_3^\triangle\) counts squarefree triples with every factor below \(\sqrt n\), and
\(T_{\ge5}=[1_{\Omega(n)\ge5}(F(n)-M_3(n))]\).

Take **all** \(d=pq<X^{1/4}\) with \(3<p<q\) prime. Put \(x=\log_X p,\ y=\log_X q,\ \beta=x+y,\ H_d=1/2-\beta\) (the slack, not the normalization), \(Y_d=X^{\zeta}\). As in L1 use

| class | \(\beta\) | \(\zeta\) | \(c\) |
|:--|:--|:--|:--|
| A | \((0,1/15)\) | .17 | .530 |
| B | \([1/15,2/15)\) | \(.19(1-\beta)\) | .605 |
| C | \([2/15,.17)\) | \(.19(1-\beta)\) | .461 |
| D | \([.17,.25)\) | \(.18(1-\beta)\) | .336 |

For each d define the following signed kernel and block:
\[
 \mathcal L_d(m)= C_d(m)-
   \sum_{\substack{r\mid m,\ r\le Y_d\\r\ {\rm prime},\ r\nmid d}} C_d(r) C_{dr}(m/r),
 \qquad S_X=-\sum_d[1_{\Omega(m)\ge3}a_d^*(dm)\mathcal L_d(m)]_d .       \tag{1}
\]
The r-sum is over **distinct** divisors, including 3. We obtain
\[
 \boxed{-3.260<\liminf S_X\ \le\ \limsup S_X<-.2419.}                  \tag{2}
\]
The same proof bounds the pre-cancellation absolute price over **all** orders of m, namely
\[
 \mathcal C_X=\sum_d\left[ |a_d^*(dm)|\left(|C_d(m)|
       +\sum_{r\ {\rm as\ in}\ (1)} |C_d(r)|\,|C_{dr}(m/r)|\right)\right]_d,
 \qquad \limsup \mathcal C_X<56.                                      \tag{3}
\]
Here each square is retained as a square, not replaced by the lcm expansion with absolute coefficients.

Why is this a block of the old weight? In R97g (6), for three distinct primes in \(d r\) with \(d r\le X^{1/2-\delta}\), the degree-two polynomial has vanishing third difference. Consequently
\[
  a_{dr}^*(n)=-\sum_{\substack{1<e<dr\\e\mid dr}}a_e^*(n)C_e(dr/e).
\]
The contribution of \(e=d\) here to \(-M_3\) is \(+a_d^*(n)C_d(r)C_{dr}(n/(dr))\). Pair exactly this directed summand with the original \(-a_d^*(n)C_d(n/d)\) for every selected d and r as in (1). We have \(\beta+\zeta\le .385\), so all these divisors are available for large X. Distinct arrows into one triple are different summands, not a multiple charge of the full triple. The **same** high-order condition \(\Omega(n)\ge5\) is \(\Omega(m)\ge3\), even with powers. No assertion about the sign of any whole triple coefficient or any whole row follows.

Writing \(T_{\rm rest}=T_{\ge5}-S_X\), we have on the same X
\[
 B_X-2B_3^\triangle+T_{\rm rest}=4-S_X+o(1).
\]
In particular \(\liminf(T_{\rm rest}-2B_3^\triangle)\le4.2419\) would suffice for \(\limsup B_X>0\): take a subsequence approaching the liminf and use the strict uniform margin in (2). This is **a different remaining test**. The liminf bound is open. Do not add this to any earlier cap for \(T_{\ge5}\) or transfer it to [R97f](block.md).

## 2. The actual quotient readout, with a total-variation error

Let
\[
 Q_d=[1_{\{1\le\Omega(m)\le2,\ P^-(m)>Y_d,\ (m,d)=1,\ \mu^2(m)=1\}}]_d,\quad
 w(u,H)=\min(1,4u/H)^2,\quad D(t)=4t(1-t),
\]
\[
 b(x,y)=D(x)w(y,1/2-x)+D(y)w(x,1/2-y)-8xy .
\]
We prove
\[
 \sum_d\left|[1_{\Omega(m)\ge3}a_d^*(dm)\mathcal L_d(m)]_d
                   -b(x,y)Q_d\right|=o(1).                         \tag{4}
\]
This in particular permits any adaptive bounded coefficient of the pair, not of its cofactor.

For clarity, (6) of R97g for a pair reads exactly
\[
 a_d^*(n)=8\log_n p\log_n q-D(\log_n p)C_p(q)-D(\log_n q)C_q(p).
\]
Since neither prime is 3, the prime evaluations of the two squares approximate \(w\) with uniform \(O(1/L)\) error by R97g (7)–(8). Therefore
\[
 a_d^*(n)=-b(x,y)+O(1/L),\qquad
 |a_d^*(n)|+|b(x,y)|\ll xy .                                         \tag{5}
\]
For the latter use \(|C_p(q)|\ll y^2,\ |C_q(p)|\ll x^2\); the finitely many primes \(\le P_3\) other than 3 obey these bounds as well, since the trigger is 3 and the inner sum is \(1+a_{p,q}=O(y)\) for \(q\ne3,p\), and likewise on interchanging p,q. In exactly the same way \(|C_d(r)|\ll v_r^2,\ v_r=\log_X r\), for \(r>3,\ r\nmid d\); \(C_d(3)=-1\).

Here are the BV details. Expand the two squares **separately** as in R97g §3, for the respective outer divisors \(e=d\) and \(e=dr\). There is never a product of two nonconstant squares on the integer being summed. All triggers \(\ell_e\) are 3, or 5 when \(3\mid e,\ 5\nmid e\), or 7 or 11 if necessary. With \(H_e=1/2-\log_Xe\ge .115\), all moduli are
\[
 e j\le 11 X^{.5-H_e/2}\le 11 X^{.4425}< X^{.45}.
\]
For each modulus l there are at most \(4\tau(l)^4\) preimages: choose d, r or its absence, the trigger branch, and two squarefree divisors of prescribed lcm. Fixed coefficients and the supremum plus total variation of \(a_d^*\) or its absolute value cost \(O(1)\). With the same classical BV input as R97g take \(\sum E(l)\ll XL^{-600}\), available since the level has fixed power slack. Cauchy with \(E(l)\ll XL\tau(l)/l,\ \sum_{l\le X}\tau(l)^9/l\ll L^{512}\) absorbs all preimages. Exact cancellation of the modeled two terms, or the absolute evaluation in R97g (7), now gives
\[
 \sum_d |[a_d^*(dm)\mathcal L_d(m)]_d|=o(1),                            \tag{6}
\]
\[
 [|C_e|]_e=(1+O(1/L))\,\frac{8}{H_e\phi(e)}
         \prod_{s\mid e,\ s\ {\rm prime}}\frac{s-1}{s-2}
         +\mathrm{err}_e,\qquad \sum_{d}(|\mathrm{err}_d|+
                     \sum_r|\mathrm{err}_{dr}|)=o(1),                \tag{7}
\]
with r as in (1), omitting the divisibility by m when indexing outer sums. Indeed the absolute multiplier \((1+(\ell_e-3)/(\ell_e-1))\) times the trigger factor \((\ell_e-1)/(\ell_e-2)\) is exactly 2, even at \(\ell_e=3\); the remaining 4 is \(L/\log Z_e\) times \(H_e\).

It follows that the absolute price (3) is bounded, and the part \(x\le\epsilon\) is \(O(\epsilon)+o(1)\) for any fixed small \(\epsilon>0\): use \(\sum_{r\le X}v_r^j/(r-2)=O(1)\) for odd primes and \(j=1,2\), with the portion \(r\le X^\epsilon\) bounded by \(O(\epsilon^j)+o(1)\), and pay r=3 separately. Without the factor \(xy\) the price is at most \(O((1+\log L)^2)\). Thus replacing \(a_d^*(n)\) by \(-b\) costs \(o(1)\) absolutely.

On \(1\le\Omega(m)\le2\), \(\mathcal L_d\) is **exactly** the indicator of no prime \(r\le Y_d,\ r\nmid d\) in m. Indeed the largest prime of m is \(\ge X^{(1-\beta)/2}\), larger than all radii and triggers in (1), and larger than \(Y_d\). For \(m=rs\) with \(r\le Y_d,\ r\nmid d\), \(C_d(rs)=C_d(r)\) and \(C_{dr}(s)=1\). If \(r\mid d\) it is excluded by the coprimality in the inner Selberg square and is not the trigger; no subtraction occurs. Prime powers of m cause no exception. On \(x>\epsilon\), any loss from imposing \(\mu^2(m)=1,\ (d,m)=1\) on surviving low rows costs \(o(1)\) in total: it requires a square of a prime \(>X^{\min(\epsilon,.13)}\) in n, and there are boundedly many pair choices per n. On \(x\le\epsilon\), \(Q_d\) is bounded by this low-layer indicator's price and hence controlled as above. First send X to infinity and then \(\epsilon\) to zero. Subtracting the low-order terms from (6) proves (4), including its sign.

## 3. Two one-sided estimates, not an asserted ordinary density

On \(x>\epsilon\), L1 gives
\[
 \sum_d\left(\frac{c}{(1-\beta)\phi(d)}-Q_d\right)_+=o(1).
\]
For the other sign use
\[
 \sum_d\left(Q_d-\frac{2}{H_d\phi(d)}\right)_+=o(1) .                 \tag{8}
\]
Indeed, as an upper bound retain **any** m with \(P^-(m)>Y_d\), on the genuine progression \(dm+h\). The odd local densities are \(1/(s-1)\) for primes \(s\nmid d\); omit the primes of d, with a relative change \(1+O(X^{-\epsilon})\). Take residual level \(X^{.5-\eta-\beta}\) for arbitrarily small fixed \(\eta>0\). On every class the limiting ratio \(H_d/\zeta\) lies in \((1,3)\); the linear upper sieve gives \(2/(H_d-\eta)\) per \(1/\phi(d)\) in these units (the initial branch \(e^{-\gamma}F(s)=2/s\)). On compact cells first take a common slightly lower level and the lower end of the cutoff. The remainders are summable by ordinary BV to \(X^{.5-\eta}\) with at most \(\tau(l)\) choices of the outer d. The usual fixed presieve and cutoff approximation, then mesh and \(\eta\to0\), give (8); a subset of the d may be selected first, including just those above their modeled upper cap. The factor \(\phi(d)^{-1}\) has bounded sum at fixed \(\epsilon\). This uses no distribution of a single quotient in an individual progression beyond the aggregate assertion. For the class boundary cells use the corresponding one-sided intervals.

Put \(\Delta=\{0<x<y,\ x+y<1/4\}\) and \(b_\pm=\max(\pm b,0)\). By (4), signs, and reciprocal prime summation we get
\[
 \begin{split}
 \liminf(-S_X)&\ge \int_\Delta
     \left(\frac{c\,b_+}{1-x-y}-\frac{2b_-}{H_d}\right)\frac{dx\,dy}{xy},\\
 \limsup(-S_X)&\le \int_\Delta\frac{2b_+}{H_d}\frac{dx\,dy}{xy}.          \tag{9}
 \end{split}
\]
Here and below \(H_d=1/2-x-y\) also denotes the corresponding continuous variable. The \(x\le\epsilon\) contributions are removed by the **absolute** bound following (7). The upper price on the negative part in (9) is important; b is not nonnegative everywhere.

For comparison (7) and the same limiting argument give the actual pre-cancellation cost
\[
 \lim \mathcal C_X =
 \int_\Delta \frac{8|b|}{H_d}\left(2+
    16(\log(4/3)-1/4)+\log\frac{3\zeta}{H_d-\zeta}\right)
            \frac{dx\,dy}{xy}.                                       \tag{10}
\]
The first two unit terms come from the parent and its \(r=3\) child. For the rest use \(|C_d(r)|\to w(v_r,H_d)\) with uniform additive \(O(1/L)\) for \(r>3,\ r\nmid d\), and integrate \(w(u,H_d)/(u(H_d-u))\) over \(0<u\le\zeta\); here \(\zeta>H_d/4\). This gives precisely the other terms after extracting \(1/H_d\). To justify the passage first cut \(x,v_r>\epsilon\), so removed coincidences in the weighted prime sums and the local factors \((s-1)/(s-2)\) for these primes have vanishing effects, and then use the same absolute small-prime bounds. At \(r=3\) the factor \(1/(3-2)=1\) is exact.

## 4. Reproduction and what remains

Run **py -3 -B signedpairs97.py** here. On the \(N=6000\) mesh put
\[
 R(x,y)=4(1-x)\min(1/y,16y/(.5-x)^2),\qquad b/(xy)=R(x,y)+R(y,x)-8 .
\]
Use the low numerator and high denominator for each of the two branches for a lower endpoint (conversely for upper). In cell \(i,j\) the lower endpoint for R is \(4(N-i-1)\min(1/(j+1),64j/(N-2i)^2)\), rounded down. This avoids division by zero at the coordinate axes. A diagonal or slanted-boundary cell has half area; the two cuts never coincide here. Use the smallest applicable c; for (10) enlarge \(\zeta\) to .19 and take the lower endpoint of \(H_d\). Upper logs use 16 positive atanh terms and a geometric tail. Directed sums for the 563,250 cells in units \(10^{-13}\) are

* L1 contributions A–D at least \(28287864914,\ 492394982600,\ 528101666586,\ 1396552908239\);
* the subtracted adverse part at most \(26108459174\), giving net at least \(2419228963165\);
* the other side of (9) at most \(32596031989621\), and (10) at most \(552541458410738\).

The script also checks the actual directed summand expansion and exact low-layer selector on small square kernels using common toy radii, bit-length logarithms, and true shifted prime tests. These are algebra checks only. In particular the sign in (2) does not follow from finite data. The expanded absolute cost is much larger than the signed lower receipt. Nor does (4) separate prime cofactors from semiprime cofactors. The genuinely open assertion concerns the remaining signed terms **on the same high-order rows**, not the existence of the marked pairs.
