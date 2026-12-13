# R74 · Refining two distinct lower-tail integrations

This is a paper calculation on the original fixed shift \(h_0=\pm2\), each sign separately. Keep the conventions, analytic inputs and order of limits of [R73](../../round73/lead/ratio-five.md) and [R73c](../../round73/correlation/sixth.md). Neither new integration invokes a change to a distribution theorem. We change a pair replacement in the minorant for the original sample, then a triple replacement in a different sieve used for pricing the removed classes. No assumption about the bigraded parity discrepancy is used.

## 1. Shared elementary bound

Set \(G(x,v)=e^{-\gamma}f(x/v)/v\) for \(x>2v\), and zero for \(x\le 2v\), where f is the ordinary dimension-one lower profile. For \(2<s=x/v\le5\) one has \(\partial_xG=2c(s)/x^2\). Use
\[
 c(s)=\frac{s}{s-1}-\log(s-1)\quad(2<s\le4),\qquad
 c(s)\ge\frac{s}{s-1}-\log(s-1)
   +\left(\frac{s}{s-1}-\frac{s-4}{6}\right)I_*(s-2)\quad(4\le s\le5).
\]
Here \(I_*\) is the explicit two-atanh-term integral in R72 §1; the second claim is R73 §2. The derivative bracket c is nonincreasing throughout by inspection and the delay equations. For \(s_i=2+i/K,\ 1\le i\le3K\), take floors of M times the displayed lower bounds at right endpoints and running minima, obtaining \(c_i\) with terminal \(c_{3K+1}=0\). The log used inside \(I_*\) has a positive coefficient: truncate the atanh series at power 43, and for the subtracted log add the upper tail \(2z^{45}/(45(1-z^2))\), \(z=(x-1)/(x+1)\) at argument x.

For old and new total levels bounded above and below by B and D, selected sum S ending at v, and \(D>\max(B,S+2v)\), use the increment
\[
 {\cal P}=\frac2M\sum_{i=1}^{3K}(c_i-c_{i+1})
     \left(\frac1{\max(B-S,2v)}-\frac1{\min(D-S,s_i v)}\right)_+ .
\]
This is a lower bound on the difference of the actual two limiting coefficients, including the case where the old term was absent. On \(B\ge S+2v\) take the low corner in both S and v; on \(B\le S+2v\) start at \(2v\) and take the high corner in both. Indeed the difference in the latter case is the minimum of \(1/(2v)-1/(D-S)\) and \((1/2-1/s_i)/v\); the former is R16 §4. When both cases are possible take the smaller *summed* corner cost.

## 2. Inside the lower trial for \(T_{.265}\)

Use a descending selected pair with logarithmic exponents \(u>v\), \(u<.2,\ u+3v<B_0=\max(4/7,(1+u)/2)\). Keep exactly the modification of [R15](../../round15/lead/two-mark-gate.md) on favorable cells: take the whole pair in the distinguished slot at
\[
 D_2=\theta(u+v),\qquad\theta(t)=\min((1+t)/2,1-3t/2),\qquad D_2>B_0 .
\]
The displayed strict tests imply \(1/7<u+v<2/7\) and \(B_0-u-v>2v\). These are exactly the routing and residual conditions of R15 §2. The earlier restrictions such as \(u+v>.18,\ v>.07,\ (B_0-u-v)/v<4\) are unnecessary for that routing: they restricted only the old pricing region. The sign is positive in the lower estimate. Before changing the pair, its lower polynomial has total level \(B_0\). On the initial \(u<1/7\) piece this follows from the even Rosser test, on \(u>1/7\) from the upper test in the least-factor removal, since \(v<\min(u,(1-u)/4)\). In both cases the exact survivor identity permits the change. The main terms, not just individual lower bounds, are given by G by R15 §3.

Replace the old two-mark computation **in full**, with \(K=1024,M=10^5\). The first corner always applies. In Second74.cs, \(R=140000\), u and v are lower integer indices and U,V the respective successors. Levels are in units of \(1/(2R)\); use the low old level for the acceptance test and the high one for B. D uses the low edge on the increasing part and high edge on the decreasing part. At \(S=(u+v)/R\) the scaled residual endpoints are b,d. The first surviving index is the one after \(\lfloor Kb/(2v)\rfloor-2K\) and the number of boundaries strictly before d is at most \(3K\), computed with \(Kd-1\). This explains the prefix difference with positive reciprocal rounded down and all charged reciprocals rounded up. The mesh width squared cancels against the harmonic measure; divide down by UV. The cut \(v\ge .05\) only discards gains. The largest numerator \(4RK10^{10}=5.7344\cdot10^{18}\) and each prefix (below \(5\cdot10^{16}\)) fit signed 64-bit; the final addition is checked.
 
The 82,831,145 eligible boxes certify at least .062838563147526 above R15's base \(\tfrac72\log3-4\log2-2\log(159/135)\). The R73 third and later comparisons used an old *upper envelope* including \(\theta(u+v)\) whether or not it had actually been selected. Thus all those certified gains still apply. The R36b rejection contribution is wholly disjoint.

## 3. The opposite upper trial on a true product

Price the actual products removed in [R72 §3](../../round72/lead/fourth-slots.md). On a real input prime axis \(u\in[.279,.309)\) take the same descending output marks \(p>q>r,\ p<.2\) as in [R71 §2](../../round71/lead/three-slots.md). Before the third mark, the level is bounded above by \(\max(.6,\theta(p+q))\). If the third term is present, it is a negative lower tail, otherwise zero. Exactly as in R71 choose the best D from slot 2 (any pair containing r, or all three), slot 3 (a singleton), slot 1 (any two or three of sum below u), using this choice only for \(D>\max(B,S+2r)\), \(S=p+q+r\). This is a saving on an upper bound. Use §1 with \(v=r,\ K=128,\ M=10^4\). The fourth saving of R72 can be retained unchanged since its third upper envelope includes **all** these choices. The two grids need not match: intersect their strict cells before using the limiting argument.

In Selector74.cs, \(R=8000\), levels are in units of \(1/(10R)\). The old upper test B may even exceed .625 in which case the cell is discarded. The low and high corners differ by 30 level units in S and one mesh unit in r; use separate prefix arrays. The common numerator \(20RK10^{11}=2.048\cdot10^{18}\), and \(r\ge.025\) keeps each weighted prefix below \(9\cdot10^{16}\). Divide each positive integer increment by the product of the three upper indices, rounding down. Keep the same .001 input bins as R71. No gain from R71's third table is counted twice.

## 4. Bounds and replay

Additionally take R72's fourth calculation on the finer mesh \(R=2000\), without changing its 13 input bins. Its prefix heights are safe: \(20\cdot32 R10^{12}=1.28\cdot10^{18}\), and the largest possible weighted reciprocal at \(s=1\) is below \(1.34\cdot10^{18}\), so two positive terms still fit. Replace, do not supplement, the old fourth calculation. Both this and the new third entry dominate the earlier stored increments in every bin.

Run **py -3 -B round74/lead/price.py --replay** in the project root, using Python 3, NumPy, PowerShell 7 and assertions. [price.py](price.py.txt) reconstructs §2 on every run. With the switch it also rebuilds §3 and the finer R72 fourth table. Older tables have their own upstream replays. The code sums using rational brackets from R28 and the exact same disjoint-class calculation as R72. It gives
\[
 \liminf T_{.265}/H>.90874200543,\quad
 \limsup \frac{\#\{X<n\le2X:\ n+h_0\text{ prime},\ P^-(n)>X^{.279},\
       \Omega(n)=3\}}{H}<.197068543947.
\]
The first includes the sixth contribution .003999440573047066 and leaves the former fifth price unchanged. For fixed \(h_0=2\) and \(h_0=-2\) **separately** the lower bounds on \(\liminf N_\beta/H\), as defined in R73, are:

| \(\beta\) | bound, strict |
|---|---:|
| .300 | .05955 |
| .302 | .02880 |
| .303 | .01346 |
| .3035 | .00580 |
| .3038 | .001216 |
| .30387 | .0001459 |

At .30387 the pair cost is below .389595158996. A replacement of the fifth position inside the existing \(B_5\) envelope may be incorporated by subtracting its former value .0068216712972351 and adding the new one. Nothing here forces \(\Omega(n)=1\).
