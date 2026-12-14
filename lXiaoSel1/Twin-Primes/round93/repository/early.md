# R93r-D · A pair of opposite profiles and the missing fourth-mark offers

Paper estimates; same limiting order and inputs as [R93r-A](lean-triangle.md), [B](switch.md), [C](cusp.md) and its [log addendum](cusp-log.md). No appeal to the refined certificate in A §5. No extra distribution theorem or Lean build. The estimate in **both** directions below needs no repository three-prime theorem. It uses the project sieve and ordinary analytic inputs.

As in [R75](../../round75/lead/rolling.md), take \(X<n\le2X,\ n+h_0\) prime, fixed \(h_0=2\) or \(-2\) separately; \(T_a\) adds \(P^-(n)>X^a\) and \(N_a\) also adds \(\Omega(n)\le2\). Normalize by \(H=2\prod_{p>2}(1-1/(p-1)^2)X/\log^2 X\) (product over primes). We obtain
\[
\begin{array}{c|c|c}
   &\text{direction}&\text{strict lower bound on liminf, divided by }H\\\hline
 T_{.265}&\text{both separately}& .91794860354251\\
 N_{.3045}&\text{both separately}&.00079275\\
 N_{.304551}&\text{both separately}&.0000144\\
 N_{.3046}&h_0=-2\text{ only}&.00008105\\
 N_{.304605}&h_0=-2\text{ only}&.00000475
\end{array}
\]
Here \(h_0=-2\) means the nonspecified endpoint is p+2 with p prime. It is **not** asserted that this endpoint is prime. The last decimal of an admissible cutoff is not an upper bound for what other estimates may achieve.

## 1. Extend the upper profile through seven

Use the positive lower slope table from [C §1](cusp.md) through six; write \(J(x)=\int_4^x I(t-2)\,dt/(t-1)\) for \(x\ge4\), zero below. For the *negative of the upper* profile \(-U(x,v)=-e^{-\gamma}F(x/v)/v\), the derivative is \(2c_+(s)/x^2\), \(s=x/v\). By the same delay equations,
\[
 c_+(s)=1 \quad (1\le s\le3),\qquad
 c_+(s)=1+I(s-1)+\int_4^{s-1} J(t)\,\frac{dt}t
  -\frac{s}{s-1}\big(\log(s-2)+J(s-1)\big)\quad(3\le s\le7).
\]
An integral with upper limit below four is zero here. Indeed \((sF)'=f(s-1)\); through \(s-1=6\) the lower right side uses \(\log(s-2)+J(s-1)\) with prefactor \(2e^\gamma/(s-1)\). Thus \(c_+'(s)=-e^{-\gamma}s f'(s-1)/2\le0\) away from the breaks. This extends [R72 §1](../../round72/lead/fourth-slots.md). Retain zero lower slope beyond seven.

For \(s_i=3+i/K,\ i=0,\ldots,4K\), take nonnegative decreasing integers \(c_i\le M c_+(s_i),\ M=10^5\), \(c_{4K+1}=0\). [slopes93.py](slopes93.py) computes them, \(c_0=M\). The logarithm bounds and directed trapezoids are as in C §1, now also using \(I(x)\) up to x=6. The same derivative bounds on \(\log(v-1)/v\) hold to 6, and the log series at argument at most 5 has the same geometric remainder. On [4,6], \(|J|\le4/3,\ |J'|\le2/3,\ |J''|\le5/9\) using \(I(t-2)\le2\). Hence \(|(J(t)/t)''|\le5/36+1/12+1/24<1\). At the j-th mesh step use error \(j/(12K^3)\) for each outer integral; for I twice that, allowing each earlier enclosure in the required direction. At K=1024 the integral-ratio entries \(s=3,4,5,6,7\) are \(100000,22302,3282,313,21\). The increment formula (1) and two-corner inequality (2) in C apply mutatis mutandis from ratio one, using index 0 for the slab ending at 3.

## 2. Both second positions and one third position

Write \(\theta(t)=\min((1+t)/2,1-3t/2)\). Use the *same options* on both second-position problems. For \(u>v,\ u<.2,\ S=u+v\):

* Inside \(T_{.265}\), [R74 §2](../../round74/lead/two-prices.md) gives \(B_0=\max(4/7,(1+u)/2)\) with \(u+3v<B_0\). Take \(D=\theta(S)>B_0\) and the lower profile through six. No part of the rejected-pair contribution is used here.
* On the opposite sieve, in pricing a **removed true product**, [R72 §1](../../round72/lead/fourth-slots.md) takes \(B=.6,\ D=\theta(S)>.6\); use the negative of the upper profile through seven. Necessarily \(.2<S<4/15,\ v<2/15,\ .6-S>1/3\). The old low v mesh cutoff could have been omitted; the smaller one here drops only nonnegative gains. This second replacement has no dependence on the true SW prime exponent in [.278,.305]. The old third envelope above these marks already includes \(\theta(S)\) even if unused.

[Pair93.cs](Pair93.cs) takes \(R=140000,\ K=1024,\ Q=10^{10}\), level units \(1/(2R)\), lower indices \(v\ge R/28,\ v<R/7,\ u>v\) and \(u\ge R/14\), upper harmonic denominators. As in R74, require the high \(u+3v\) against the low parent for the first calculation. Use upper parent, lower D, low S and low v in the reciprocal differences. For any fixed slope cut each difference is nondecreasing in S and v there: write it as the positive part of the minimum of \(1/(B-S)-1/(D-S)\) and \(1/(B-S)-1/(s_i v)\). The split points count cuts at most the parent residual ratio and strictly below the new one, respectively. Floor the first reciprocal and ceil the charged ones. The maximum numerator is \(4RKQ<5.74\cdot10^{18}\); the largest denominator in the slope prefix is \(2(R/7)7K<2.87\cdot10^8\). With v at least \(1/28\) in real units each prefix is below \(6\cdot10^{16}\). The resulting prices **replace**, not supplement, .062838563147526 and .014699938849160, respectively.

For position three inside T, use [R73 §1](../../round73/lead/ratio-five.md) on \(u>v>w>0,\ u<1/4,\ u+v>1/4,\ u+3v<B_0\), with \(B_0=\max(4/7,(1+u)/2)\). The actual total level on the parent is at most
\[
 B_2=\max(4/7,(1+u)/2,1-3(u+v)/2),\qquad A=B_2-S,\quad S=u+v+w.
\]
The **actual** prior residual exceeds w by the original accepted-pair test. This is the negative position with an upper tail; we allow \(D=\theta(u+w)\) or \(D=\theta(v+w)\) if \(2u+v+w<\theta(v+w)\) for the latter choice. Replace only where \(D>B_2\). No extra term on a pair that failed the test is used. These are precisely R16 third-mark §2 offers, still covered by the R73 fourth-price envelope and subsequent calculations irrespective of which one was actually used. The new price **replaces** .06294077306485.

Use C §2 with the uniform three-coordinate law; \(A_0\) is the four-corner average of \(B_2\) in \(u,v\) minus \(\bar S\), an upper bound for \(\mathbb EA\) by convexity. For either t use the affine chord of \(\theta(t)\) on the interval, subtract S, taking \(d_+=\theta(t_-)-S_-,\ d_-=\theta(t_+)-S_+\). The residual is between those endpoints with midpoint expectation since the chord slope is \(\le1\). Use the larger mean among eligible offers, checking the extra test throughout the cell for \(t=v+w\). After dropping cells with nonpositive lower d or with mean d not exceeding \(A_0\), use opposite corners \((d_+,w_-),(d_-,w_+)\) in the negative terms as in C (2). Keep the upper cuts with \(s_i>A_0/\bar w\). The score averaged before restoring harmonic measure is a lower bound by Jensen and the two chords as in that proof. Division by upper u,v,w indices restores a lower harmonic price since the pointwise best gain is nonnegative.

[Bend93.cs](Bend93.cs) and [BendFine93.cs](BendFine93.cs) differ only in class name and \(K=512,1024\), with \(R=11200,22400\) respectively. They use the same Q, units \(1/(8R)\) and \(w\ge1/56\). The first array index retained is \(\max(0,\lfloor KA_0/\bar w\rfloor-3K+1)\). Pay splits the other sum at the number of cuts strictly below its endpoint ratio, with zero-based thresholds starting at 3. The integer unit \(16RQ\) prices twice Q times the reciprocal, so divide by twice the three upper indices' product. \(16RQK<3.68\cdot10^{18}\); each prefix is at most \(M(112Q+1)\); end≥100 is checked, and \(M\lceil16RQ/100\rceil<3.59\cdot10^{18}\). More sharply, the two ends differ by at most \(4\cdot6+8\cdot3=48\); their mean exceeds \(A_0>\bar w\) in the positive cells. All cumulative increases in the scripts are checked for overflow.

## 3. A new fourth subregion with no charges further down the same branch

This optional last increment is small; a coarse and a fine conclusion that **omit it completely** are given below. For \(u>v>w>h>0\) writing h for a mark, put \(z=u+v,\ t=z+w,\ S=t+h\). Require
\[
 z+h<1/4,\quad S+2h<4/7,\quad
 D=\max(\theta(t),\theta(S))>B:=\max(4/7,(1+z+h)/2).
\]
The initial pair is accepted since \(u+3v<2z<1/2\). The previous third bound and **every** fourth offer of [R71c §1](../../round71/correlation/fifth.md) are at most B by monotonicity on \([0,1/4]\). In fact \(B_4=B\) there: the group \(u+v+h\) itself passes the square test since \(z+h+2w<1/4+z<1/2\). The fourth term is present whatever the earlier decisions because \(S+2h<4/7\). This positive lower-polynomial term permits replacing its own limiting price by that at D. The legitimate extra price is at least \(G(D-S,h)-G(B-S,h)\). This begins at the old upper **level** envelope B, not at the third position, so the [R72c](../../round72/correlation/two-corners.md) and R73 fourth gains are counted only once.

To route the replacement, put the first three marks or all four into the identified slot, according to which offer is used. The marked sum lies strictly between \(1/7\) and \(2/7\) because \(D>4/7\). In the first case the remaining marked h has square test \(t+2h<D\); in the second case there is no leftover mark. All subsequent square-prefix tests hold by \(S+2h<D\) and the even cubic tests below h. This is [R16 fourth §1](../../round16/repository/fourth-mark.md) with one more allowed member of the same group: at most \(4!\) label orders after Fourier separation, the same residual routing and possible medium-axis switch. The negative small-prime correction is unaltered, as are the fixed strict margins, sharp-cell subdivision before taking limits, and restriction of old terms to their own prefix cells. No comparison of polynomials by monotonicity is made.

For the fifth and sixth positions in [R74c](../../round74/correlation/high5.md) and [R75c](../../round75/correlation/high6.md) every previous candidate triple sum or pair sum is **at most \(u+v+h\)**. Indeed for later labels \(h>z'>y'\), the lists are \(u+z',v+w+z',u+h+z',v+h+z',w+h+z'\) and \(u+y',v+w+y',u+h+y',u+z'+y'\). Hence none can beat \(B_4=B\). Positions 7–18 in R75 need \(u+\) a later mark \(>1/4\), impossible here. Thus no descendants with a credited improvement are sacrificed on the replaced branch.

To integrate, for fixed z,w the allowable v ranges from w to z/2. Its density integrates to
\[
              \int_w^{z/2}\frac{dv}{v(z-v)}
                      =\frac{\log((z-w)/w)}z.
\]
[Missing93.cs](Missing93.cs), \(R=14000,K=512\), uses lower indices \(h\ge R/28,w>h,z>2(w+1)\); tests z+h and \(S+2h\) on the upper faces. In units \(1/(2R)\), B uses the high z+h and each new mark sum uses its own lower bound for \(\theta\), from the low increasing and high decreasing lines. Use the low S and low h exactly as in §2; only lower-profile cuts through 6. Divide by the upper h index before combining fixed w,z. For \(\log((z-w)/w)\) use \(y=(z-2(w+1))/z\) at the lower z and upper w, first 15 positive terms of \(2\operatorname{atanh}(y)\), directing powers and quotients down at scale \(10^8\). Multiply this into the aggregated h price by quotient and remainder and divide down by the two other upper indices. Intermediates in the prefix obey the smaller-scale analogue of Pair93; powers multiply integers \(\le10^8\) and the largest logarithm integer is below \(5\cdot10^8\). The two final sums and the split quotient product use checked arithmetic.

## 4. Integrated receipt

Run **py -3 -B early93.py --replay** here to rebuild the new integer tables. With **--short**, rebuild all except the second Bend run, and with neither flag only check hashes and final rational accounting. The C# code is local to the project and does not execute outside sources. The driver uses the previous C and log addendum receipts.

| price | positive / eligible cells | scaled down by \(10^{15}\) |
|---|---:|---:|
| lower pair, replaces R74 |108163239| .063641465561649 |
| upper pair, replaces R72 |80864779| .015057215126237 |
| third, shorter assembly |333634680| .063444389272351 |
| third, fine **instead** |2673565346| .063638015701899 |
| fourth **additional** |35044461| .000005365531340 |

Subtracting the two replaced lower-trial entries and adding §3 gives \(\Delta_T=.001505510582512\) in the fine version. Start with .91644309296 of R75 and add \(\Delta_T\). For the two- and three-prime lists in C and its addendum, **subtract** the new upper-pair improvement \(\Delta_U=.015057215126237-.014699938849160\) times their ordinary masses. Take only
\(m_2(.278,.3045)>.12844410098864\) and \(m_3(.278,2/7)>.01665409962303\) as guaranteed mass; the former uses 24 positive log terms, the latter [A's](lean-triangle.md) two endpoint enclosures. The slight extension at the left is that of B §2. The upper-pair comparison is against .6, with the same third envelope, so (3) of C is unchanged. The .2–.206 subtraction is again independent.

For either sign, instead of using the repository input keep all of [R74](../../round74/lead/two-prices.md)'s triple cost .197068543947 **above .279**, without an additional third-position or pair credit for triples even on the left. Use B's old charge on .278–.279 and take only the C gain .00034656283065 on two-prime inputs. Algebraically, subtract \(.197068543947-.15-\text{price}(2/7,\mathrm{triple},1)\) from C's pre-credit ledger and add back only the two-prime credit, the same lower-trial increase and the two-prime part of the upper-pair saving. The .15 cancels out exactly in this version.

Without §3, the **short** third calculation already gives \(N_{.30453}/H\) of liminf \(>.000135\) in both directions separately, and \(N_{.30459}/H\) of liminf \(>.0000346\) in the p+2 direction. The **fine** version without §3 still gives \(>.0000756\) at .3046 for p+2 and \(>.0000090\) at .304551 in both directions. The displayed estimates at the top include §3.
