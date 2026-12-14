# R97b · A true negative slice of the signed W test

**Status.** Paper bound using the parent papers' sieve and distribution inputs; fixed \(h=2\) or \(h=-2\) separately. This is a lower bound for real composite inputs with a **prime** neighbor. It gives no positive lower bound for twins. The cut in the remaining signed test changes, not the old upper charge on W.

## 1. Result and accounting

Use [R97a](signed.md)'s \(H,[\,],x,F,B_X,G_c,\Sigma_W\), and set
\(I=(.182,.189]\). In the true sample, in the same H units, we obtain
\[
 \liminf [1_{x\in I,\ \mu^2(n)=1,\ \Omega(n)\in\{2,3\}}]>.00647536,
 \qquad
 \liminf [1_{x\in I}F]>.0016771598.                                      \tag{1}
\]
The second assertion is **signed**, not just the two- and three-prime mass: it includes all actual five-prime debits. In particular this piece of (2) in R97a has
\[
 \limsup\Sigma_{W,I}=\limsup(-2[1_{x\in I}F])<-.0033543197.
\]
On the constructed Boolean table of R96e this same piece is identically zero eventually, regardless of the row quotas. This is one more test that that particular construction fails, not a universal barrier.

Let \(S_{\rm out}=\Sigma_W-\Sigma_{W,I}\), evaluated by setting the multiplier to zero on I. Keeping all other inputs of R97a unchanged,
\[
 \liminf(3B_X+S_{\rm out})>.79392356427062+.0033543197>.79727788.
                                                                         \tag{2}
\]
Thus \(\liminf S_{\rm out}<.79727788\) suffices for a positive subsequence; \(\liminf S_{\rm out}\le.00335431\) suffices for the **strong** negative test of R97a. Both remaining assertions are open. Do **not** add .0033543197 to an unchanged signed statistic, or subtract the lower bound again from a sieve upper price. The coefficient \(-2\) here is the coefficient of the removed slice itself, not the coefficient \(-3\) in the rearranged identity (3) of R97a.

## 2. Put the actual least prime in the modulus

Write \(t=\log_X p\in I\) with p the proposed least factor, and set
\(d=(1-t)/2,\ \theta(y)=\min((1+y)/2,1-3y/2)\).
Work on the genuine input \(n+h\) prime, \(p\mid n\), and sieve \(n/p\) through p. This counts each squarefree survivor with \(x\in I\) exactly once. Here \(2t<d<4t\), so the unaltered lower mean per \(dt/t\) is
\[
 g(d,t),\qquad g(z,w)=
 \begin{cases}0& z\le2w,\\ (2/z)\log(z/w-1)&2w<z\le4w.\end{cases}
\]
For the distribution, this is the one-exterior-label version of [batch 30, witness-credit §2](../../community/batch30/witness-credit.md), **not** a lower bound at a fixed prescribed p. The p label is in slot 2, leaving d in slots 1 and 3: \(d>1/3,\ 2d+t=1,\ 2d+5t=1+4t<2,\ d+t<5/8\). The lower list's first square holds by \(2t<d\); descending order and the even cubics give all subsequent square tests. The lower comparison, mean and its restrictions to the first two cells use [R15 §§1–3](../../round15/lead/two-mark-gate.md) with this placement.

For the first two distinct selected large primes dividing \(n/p\), of exponents \(t>u>v>0\), put \(D_0=d-u-v\). Their old positive contribution is the lower tail at \(D_0\) to cutoff v when \(D_0>2v\), otherwise absent. Use only cells where \(D_0<4v\). In **one** of
\[
 (y,e)=(u+v,t),\qquad (t+v,u),
\]
group the first entry into slot 2, leaving the prime with exponent e free. Require
\[
 s=\theta(y)-y>1/3,\qquad s>2e,\qquad
 E=\min(4v,\theta(y)-t-u-v)>2v.
\]
Take the better legal E, or do not change this cell. On the selected cells the positive increment per \(dt\,du\,dv/(tuv)\) is
\[
                         g(E,v)-g(D_0,v).                                \tag{3}
\]

For clarity, the local indicator on a cofactor with k distinct large eligible divisors is
\(1_{k=0}=1-k+\sum_{u>v}1_{\text{no eligible divisor below }v}\):
the sum counts \(k-1\) if positive k. The pair need not consist of consecutive factors. Each positive term may be separately replaced by a legal lower polynomial, including a previously omitted pair. With the original small pre-sieve weights, \(U_0 A+L_0-U_0\) is still a lower bound because \(U_0\ge0\) and A is below the actual large survivor. No pointwise ordering of two lower polynomials is needed.

For the new tail, the unused label e exceeds v. Its square is paid by \(s>2e\); the lower list starts below v and \(E>2v\), and later squares follow as above. The total for the two open slots stays s if E is trimmed. For the HB3 medium axis \(2\epsilon\le l\le 1/3+\epsilon\) use open capacities \(l-\epsilon,s-l-49\epsilon\) after the usual interior shrink, appending the small presieve to the first. The additional tests \(2s+y\le1,\,2s+5y\le2\) and the no-medium bound \(\theta(y)\le5/8\) are exactly those of [batch 31 §2](../../community/batch31/bridge.md) and [R27](../../round27/correlation/axis-lower.md); the grouped prime product has bounded multiplicity. The receipt depends only on exponent cells, **not** on arbitrary row weights split between slots. Distribute old and new polynomials on their own placements. Use the same limiting procedure as in witness-credit: fix inner margins, a small presieve and finitely many cells first, separate order comparisons and threshold cuts, let X grow, then remove the small-sieve error and the reserves. For the exact cutoff p one may use the upper endpoint of a refined t-cell excluding p itself, ignoring repeated p in the target at negligible cost. The discrepancy at the shrinking faces is bounded by the compact product-box argument below. Each selected prime contributes \(1/(p_i-1)\); there is no factor \(1/2\) on the ordered selected pair. The limiting linear-sieve means are needed for the individual polynomial tails, not merely two lower bounds subtracted from one another.

## 3. Remove the actual four- and five-prime contaminants

Use \(d\xi=dt/(t(1-t))\) and \(r=t/(1-t)\). In this band layers above five are absent for sufficiently large X. The compact fixed-product cap [LD12 (6)](../../round89/long-divisors/riesz.md) with a true least SW axis and \(K=3.243310\) bounds orders four and five by
\[
 K C_3(r)\,d\xi,\quad K C_4(r)\,d\xi,
 \qquad C_3(r)=\int_r^{1/3}\frac{\log((1-2y)/y)}{y(1-y)}\,dy,\quad
 C_4(r)\le\frac{(1-4r)^3}{144r^3(1-3r)}.                                \tag{4}
\]
These are **integrated** estimates on fixed cells. Normalize the other factors by \(1-t\). For three remaining coordinates the least is y, the second runs to \((1-y)/2\); integrating the last two densities gives the stated log. For four remaining coordinates use the translated simplex of volume \((1-4r)^3/6\), divide by \(4!\), and bound their product below by \(r^3(1-3r)\) (move excess into one coordinate). Both costs decrease with r; for the last bound \(r^3(1-3r)\) increases until \(1/4\). The fixed-box cap applies on the full compact bands with ties of zero limiting measure, not to a pointwise conditional law. Replacing \(\log_X p\) by \(\log_n p\) in the densities and F weights costs \(o(1)\).

On order two \(D_2=4t(1-t)\ge8t^2\). On order three \(D_3=8ty-2(1-2z)_+^2\) for ordered exponents \(t,y,z\) of total one; it is nondecreasing in y since the derivative in the second region is \(8(z-y)\), so \(D_3\ge8t^2\). Order four has weight zero. For five coordinates every pair sums to less than \(1/2\), since the other three each exceed \(.182-o(1)\); every triple exceeds \(1/2\). Expansion gives \(D_5=8\sum_i x_i^2-2\ge-2/5\). Thus if A is the lower density from §2 per \(d\xi\) and \(N=A-K(C_3+C_4)\), a valid lower price for the **signed** statistic is
\[
                     8t^2 N-\tfrac25 K C_4.                              \tag{5}
\]
A nonnegative lower value of N is used on every retained cell. No claim is made that the two- or three-prime subcounts alone are positive.

## 4. Directed receipt

Run [branch97.py](branch97.py) with Python 3 and NumPy. Units are \(1/R,\ R=8000\). For lower integer endpoints \(t,u,v\), write \(T=t+1,\ U=u+2,\ V=v+2\). Run 56 rows \(1456\le t<1512\), use pairs only for \(u,v\ge200,\ U\le t,\ u>v,\ v<800\), step 2 in u,v. Integer t here denotes a grid index only. For the sum y in either placement with endpoints \(y_-,y_+\) and unused upper endpoint \(e_+\), let \(P=\min(R+y_-,2R-3y_+)\), require \(3(P-2y_+)>2R,\ P-2y_+>4e_+\). Take the larger eligible P. The old upper level is \(B=\lceil(R-t)/2\rceil-u-v\) and the new lower level \(E=\min(4v,\lfloor P/2\rfloor-T-U-V)\). Require \(B<4v,\ E>2V\). The function g is increasing in its first entry through \(4v\) and nonincreasing in the second. Consequently
\[
 \frac{4R}{UV}\big(g(E,V)-g(\max(B,2v),v)\big)_+
\]
is a lower increment after integrating the u,v cell; g here takes integer arguments. Sum these directed increments to obtain \(g_t\). A valid lower density A per \(d\xi\) is
\(4\log((R-3T)/(2T))+(1-T/R)g_t\).
Evaluate (4) at \(r=t/(R-t)\) by 1500 left rectangles for \(C_3\) (both factors decrease) and the displayed bound for \(C_4\). In (5) take \(8(t/R)^2\) and multiply the row by \(R/[T(R-T)]\), also for the unweighted N.

For each log use \(2\sum_{j=1,3,\ldots,21}(a/b)^j/j\) at \(0\le a/b\le1/2\) with scale \(10^7\). After flooring the initial power and the two multiplications for each step, the power error in scale units is below 2 by contraction; the log error including the tail is below 100. Use opposite rounding on subtracted terms. The NumPy kernel uses signed 64-bit integers: powers multiply at most \(10^7\cdot 32000\) before a division, \(|R g|\) in a positive payment is below 50, and the last multiplication is bounded by \(50\cdot10^7\cdot4\cdot10^5\). The row sum before dividing by \(10^{12}\) is below \(300000\cdot 50\cdot 4\cdot10^{12}/200^2\); the outer ledger is rational.

The script reports 3,254,575 upgrades. In \(10^{-14}\) units the lower minima for N and (5) are respectively 692976218978 and 121423407228. The integrated N, signed and twice-signed floors are 647536215238, 167715988612 and 335431977224. For comparison the certificate using **only the unmodified lower level** gives negative (5) even after replacing negative N by zero in all 56 cells. This last comparison is about these bounds only, not optimality.
