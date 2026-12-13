# Audit 77. Secondary pair test and the loss on four prime factors

Astra, lean_check, 12 December 2026. Independent paper and numerical review of [secondary-pair-test.md](secondary-pair-test.md), SHA-256 c5c0d72b63837a784811193e5bc4db53f531e7ea5e0096499c706c7f1f5a7100. Both frozen files in audit 77 and all five in batch 37 matched. I use the cited sieve, ABL and K5 inputs at the level of their stated results and the prior transfer checks. I did not reprove the underlying spectral theorems or run Lean.

**Verdict.** The signed identity, tolerances, unconditional-in-the-row lower estimate subject to those inputs, and continuous obstruction all pass. The proposed bound $.00446$ on the four-factor excess is sufficient. The exact scalar that matters is $(D_4-4D_5)/B$. Section 5 below bounds the positive relief from $D_5$ using another allowed divisor polynomial. To reach $\liminf P_{\rm pr}/B\ge .9731845$ one necessarily has $\limsup D_4/B<.004515653$. The argument does not prove that the true primes satisfy this upper bound. The continuous example in §6 concerns the indicated observations alone.

## 1. Matching both normalizations

I use the notation of the reviewed paper, in particular $\beta=.39265,\ \alpha=.28555,\ l=.10720,\ E=.0295$. For the upper Rosser coefficients the first omitted descending prefix has odd length. Summing over eligible suffixes gives its negative sign times a zero-one survival indicator. This proves pointwise upper majorization including nonnegativity. Taking independent local expectations yields $Z\ge V$. With $s=3$, [the Iwaniec input and dimension check](audit-two-weights.md) give $Z\le (2e^\gamma/3+o(1))V$. The local ratio $(1-1/(p-1))/(1-1/p)$ at $p\nmid N$ equals $1-1/(p-1)^2$. Primes dividing $N$ instead contribute $p/(p-1)$ to the ratio, including 2. Hence $V=(1+o(1))3e^{-\gamma}\mathfrak S/(EL)$ uniformly. Thus $B/(\mathfrak S\Pi T)=LZ/\mathfrak S$ has exactly the claimed bounds. In particular $B\gg x/L$ since the two reciprocal prime sums have positive fixed limits. Arbitrary logarithmic savings may be divided by $B$.

The [baseline progression estimate](switched-wall.md#4-direct-comparison-to-the-coprime-progression-main-term) applies on every $h=qe$ here. Uniqueness of labels, $(h,N)=1$, $h\le x^{.529512}$ and $q/\varphi(q)=1+O(x^{-.214500})$ give the baseline $xTZ/2$ after multiplying by $\mathfrak S$. The sum over the absolute $e$ weights costs at most $O(L^2)$. Multiplication by $\mathfrak S\ll\log L$ is harmless at arbitrary log accuracy.

For [the dense comparison](variable-cap-wall.md), $q>2x^{.500001}$ eventually, and no factor of $q$ exceeds $x^{.500001}$. A compensator divisible by $q$ would have to contain it in its short part below $X_0$, impossible. The prime completion of $q$ has exponent $.499988$ to $.499990$ up to $O(1/L)$, lies below $X_0$, and produces an erased triple. Every positive completion has distinguished pair $q$ with an unordered triple left. No prime of a changed row lies below $z$, so the inner Rosser sum equals one. By [the fixed-multiplier calculation](audit-switched-wall.md) and the triangle bound the fraction restored is at most
\[
 \frac{2.44(1/2)(1/2-3\nu)^2}{12\nu^3}+o(1)
 =\frac{13875982625}{154063208439}+o(1),\qquad \nu=.14868.
\]
Here $12=2\cdot3!$ applies to the triangle and the three residual labels. In units $\mathfrak S\Pi T$, twice the remaining fraction is $1.81986636\ldots$ and the upper loss is bounded by $1/.499988+o(1)=2.00004800\ldots+o(1)$. Thus $1.818$ and $2.001$ work simultaneously, even for variable increments. The implied upper ratio is $1-1.818E/2=.9731845$ and the upper loss ratio is below $2.001 E\cdot2/3=.039353$ in the limit. This is a comparison for the common upper polynomial.

## 2. Divisor and grouped-product estimates

I substituted the new indices in [the ABL audit §§2–4](audit-abl-divisor.md). The prime $r$ is separated from odd $m=te$, with unique recovery of the latter coefficient and $(r,N)=1$. On long blocks $1-v_0=.470488>.315011$, $1-u-w=.177599>0$, $.315011<3w_0$, and $h_0=.137412$. The four margins, in millionths, are $77088,335,118575,432287$. The critical one leaves $(335-6)/4-4=78.25$ millionths before the remaining arbitrarily small losses. The oddness condition and distinct-prime norm are unchanged. The local center on multiples of $h$ is zero for common factors and otherwise gives $|J'|/(hqe)+O(\tau(qe)/\varphi(qe))$. Summation costs $O(x^u L^4)$ beyond the length term. Replacing the center by $M$ is valid after roughness at $.09$, when the $e$ indicator is one and the loss from $q$ is $O(x^{1-.2145}L^2T)$ against bounded weights.

For K5, lines 1633–1698 my integer substitutions are below. The third column of savings already pays $7/32$ for the moving residue. Each row uses separated slots with individually identifiable coefficients. Scale $1/2$ contains the integer one.

~~~python
r,t,e=214501,285511,29500
rows=[(10,50000,0,r,t+e),(50000,107200,e,r,t),
      (285550,335000,t,r,e),(335000,392650,t+e,r,0)]
for p,P,i,j,k in rows:
    print(p-i,10**6-2*P-j-2*k,1781250-P-i-5*j-2*k,
          2000000-2*P-i-4*j-3*k)
# 10 55477 28723 96963
# 20500 77 1023 41563
# 39 56499 29234 97985
# 19989 199 1084 41685
~~~

All four rows allow the stated $\epsilon=10^{-7}$, including the losses $8\epsilon$ and $15\epsilon$ and eventual $O(1/L)$ scale changes. The [stopped presieve](stopped-presieve.md) requires only $.60736+.0005=.60786<.6079$ for the unstopped part. The retained rough factor of the stopped prefix lies inside the first row, and rejoining the smooth part to the other factor preserves $X\asymp x$. The fixed-largest-prime argument for the first coefficient has $\log(2P/h)\ge 2L/(\log L)^3$, sufficient even after the harmonic sum. The moment loss $L^{68}$ of [the weighted check](../scout/audit-stopped-presieve.md) is absorbed by $D'>2C+200$. The subsequent grouped prime arrays satisfy the uniform prime-interval condition by leaving a free prime above $x^{.09}$ in the first group. Matching repeated labels costs a square-divisor exceptional set. The signed modulus sum stays inside the estimate.

The moving cutoff is equivalent to a bound from below on the complementary product. Freezing it over relative mesh $\omega$ loses only $O(x\omega+x^{1-\beta})$ multiples over the whole interval. Subsequent fixed subset cuts have the same bound with the corresponding exponent. Bounded marked multiplicity and Cauchy with $|A-C|\ll\tau(N-v)+L^2$ preserve arbitrary log powers. Increase the input saving to cover all partitions and partial summation. This proves the transfer in (3) for each specified polynomial, without giving it for a selected unmarked pattern in isolation.

## 3. Cancellation and the surviving volumes

With one $G$ prime and nonempty $U$ the Möbius part sums to zero. The inner sum over supersets of $F$ contributes $(1-2)^{|U|-|F|}/2$. This is paired with the opposite coefficient on the large prime times $U\setminus F$ precisely when $F$ meets the complementary cutoff. With two $G$ primes, all $S$ primes together have exponent below $\beta$, all one-$G$ marks fit, and $1-1/2-1/2=0$ for each $S$ subset. An isolated prime contributes one.

For all-$S$ products each triple reaches $\beta$ since $3l>\alpha$ and the open gap is excluded. Eight or more labels violate the smallest triple bound. At seven the largest pair exceeds $\alpha$ by $2/7>\alpha$, forcing the three smallest to total at most $3(1-\beta)/5+o(1)<\beta$. At six a small fourth-fifth pair gives total $\le3.5\alpha=.999425$. Otherwise $l+\beta/2>\alpha$ forces $t_1+t_5\ge\beta$, while $t_6\le1-2\beta+o(1)$. This gives total $\ge8\beta-2-o(1)>1$. At five a small first pair and large first-third pair give total $\ge3\beta-\alpha/2>1$. If both pairs are small, $2(\alpha-l)<\beta$ forces the second-third pair to be small, again giving total $\le3.5\alpha$. At four all pairs reach $1-2\alpha>\beta$. The resulting sums are
\[
 H_4=1-4+6(3/2)=6,\qquad H_5=1-5+10(3/2)-10(7/2)=-24 .
\]
For five labels **every** triple fits because its complementary pair reaches $\beta$. The resulting sign is $D_{\rm pr}=-6D_4+24D_5+o(B)$, with arbitrary inverse-log additive precision as in (4).

The four deficits give projected simplex volume $(4\alpha-1)^3/6$ before division by $4!$. AM–GM and the extreme product $\alpha^3(1-3\alpha)$ give
\[
 .005111828352\le V_4\le 3194892720000/534028178315677<.005982630.
\]
The sorted five gaps give Jacobian $1/5$ and weights $(3,6,4,2)$. The minimal exponent is at least $(4\beta-1)/3=.1902$, as the other four each reach $\beta-t_1$. The stated weaker floor $.18$ gives $V_5\le823543/2293235712000<3.60\cdot10^{-7}$. The exact row charge using the rounded bound is
\[
 (6\cdot .00446+24\cdot .000000360)\,2/E=334608/184375<1.815.
\]
Also $.745 V_4<.00445706$. Both sufficient tests in §4 of the paper are valid.

## 4. Alternative lower bound

The additional alternating pair coefficients cancel by summing over all $S$ supersets when a $G$ prime is present, except on exactly two $S$ coordinates with their sum $\ge1/2$. There cannot then be two $G$ primes. No five-factor pair qualifies. On four labels every complementary pairing has at least one qualifying side. Excess beyond three pairs costs $o(B)$ in the center by the thin strip around $1/2$, and its incidence helps the lower bound since $A\ge0$. The unordered two-prime integration contributes a factor $1/2$, canceled by the two logarithms from integrating $1/(t(s-t))$. I replayed the displayed rationals and obtained $38906449169$ in units $10^{-12}$.

I also used an independent series. Set $d=4\alpha-1$, $q_0=2d/(1+d)$ and $w=2s-1$. The integral for $V_h$ is
\[
 2\int_0^d\frac{-\log(1-2(d-w)/(1+d))}{1-w^2}\,dw.
\]
Multiplying the two positive series and integrating monomials gives the following rational bracket. The discarded geometric and logarithmic tails are bounded at $w=d$ and $w=0$, respectively.

~~~python
from fractions import Fraction as F
from math import factorial as f
d=F('0.1422')
q=2*d/(1+d)
K,J=22,8
Q=2*sum(d**(2*j+1)*q**k*f(2*j)*f(k)/(k*f(2*j+k+1))
        for k in range(1,K+1) for j in range(J+1))
err=2*d*(q**(K+1)/(K+1)+d**(2*J+2)*q)/((1-d*d)*(1-q))
assert Q*10**16//1==389039242027707
assert -(-(Q+err)*10**16//1)==389039242027711
~~~

Hence $V_h<.0389039242027711$ and $\liminf P_{\rm pr}/B\ge 1-24V_5-2V_h>.92218353$. This remains short of the comparison target.

## 5. How necessary is the four-factor estimate?

Here is an additional deduction from (3). Put $\epsilon_x=\log_x(3/2)$. Mark a three-prime divisor $d\le R(v)$ with distinct, sorted $S$ exponents $t_1\le t_2\le t_3$, sum $U$, subject to
\[
 t_1+t_2\ge\beta,\qquad 2t_1+1-U\ge2\beta-\epsilon_x.
\]
This coefficient depends only on $d,x$ apart from the existing cutoff. Its new face is the intersection of the three tests $2t_i+1-U\ge2\beta-\epsilon_x$. Crossing any one costs $O(x(\omega+x^{-l}))$ integers. Indeed fix the other two primes, restrict the remaining prime to the induced relative $O(\omega)$ strip above a constant times $x^l$, count multiples and sum the other two reciprocal primes over $S$. These reciprocal sums are bounded. Thus the proof of (3) applies with the same accuracy.

Every member of $\mathcal C_5$ has exactly ten such marks. Both missing coordinates add to at least $\beta$, and each plus $t_1$ reaches $\beta$, proving the second test even with the moving total exponent. For any eligible mark the complementary exponent lies in $[\beta,1+\epsilon_x-3\beta/2]$, whose upper endpoint is below $\beta+l$. A complement containing a $G$ prime must consist of that single prime, with just one mark on the tuple. A complement consisting only of $S$ primes must contain at least two, and the classification then forces $\mathcal C_5$. Write $H'$ for the resulting class of three $S$ and one $G$ with this mark, and $D_{H'}=P_{H'}-MW_{H'}$. It follows that
\[
               10D_5+D_{H'}=O_C(xL^{-C}).
\]

In the projected limiting volume of $H'$ set $y=1-U$, $\delta=2-5\beta$, $u=t_1+t_2-\beta$, $v'=t_2-t_1$, $w=t_3-t_2$. The last three variables are nonnegative with Jacobian $1/2$ back to sorted coordinates. The tests $y\ge\beta$ and $2t_1+y\ge2\beta$ become
\[
   3u+v'+2w\le\delta,\qquad u+3v'+2w\le\delta .
\]
On $u\ge v'$ only the first binds and reads $3(u-v')+4v'+2w\le\delta$. Reflection gives the other half. After the Jacobian the unweighted projected volume is at most $\delta^3/144$. Sorting the three $S$ primes and specifying the unique $G$ prime have already canceled all labeling factors. The boundaries moved by $O(1/L)$ have zero limiting volume.

The continuous constraints imply $1\ge4\beta-3t_1$ by adding the two remaining $S$ floors $\beta-t_1$ and $y\ge2(\beta-t_1)$. Thus $t_1\ge.1902>\beta/3$. If $t_1\le\beta/2$ then $t_1t_2t_3\ge t_1(\beta-t_1)^2\ge(\beta/2)^3$ by monotonicity on this interval. The other case is immediate. Using $P_{H'}\ge0$ yields
\[
 \limsup D_5/B
 \le\frac{\delta^3}{1440\beta(\beta/2)^3}
 =\frac{44118375000}{3803140674212881}<.000011600511 .
\]
As $P_{\rm pr}/B=1-6(D_4-4D_5)/B+o(1)$, a lower limit at least $.9731845$ forces
\[
 \limsup D_4/B\le .00446925+
     4\frac{44118375000}{3803140674212881}<.004515653 .
\]
Conversely $\limsup D_4/B<.00446781$ suffices for strict separation at the same target by $D_5/B\ge -V_5+o(1)$. The paper's $.00446$ is a convenient rounded sufficient test. The necessity statement concerns this **numerical target**. A particular comparison with more prime loss can be easier to separate.

## 6. Scope and robustness of the continuous obstruction

For the signed bundle the only visible marks are empty, a single $S$, an unmerged $S$ pair and a single merged $G$ pair. A nonempty larger list has weight at least $1-\alpha=.71445>.6079$ or the full weight one. The four multiplicity sums are $1-6+8+3-6$, $1-3+2$, $1-1$, $-1+1$, all zero. Tuple coincidences can be counted with multiplicity. Relative to a baseline pair of retained $S$ coordinates and a $G$ coordinate of size $y$, the six negative images have density ratio
\[
  \frac{6/4!}{1/2!}\,y\int_{y-\alpha}^{\alpha}
                 \frac{du}{u(y-u)}=\log(\alpha/(y-\alpha)).
\]
Indeed the endpoints ensure both integrated labels are at least $1-3\alpha>l$. The ratio is below $\log 2<.7$. Multiplying by $1.4$ leaves that measure positive. The prime loss lies between $.0429393581568$ and $.050254088$ by §3. This exceeds the entire comparison loss allowance while leaving a positive prime atom.

One can even trim the original four labels to $\alpha'=.28550$ in this construction. The same argument works with prime loss at least $8.4\cdot256(4\alpha'-1)^3/144>.04275$. Every nonempty exponent subproduct of the displayed tuples then has exponent $p\in[.14350,.28550]$ or $p\ge .42900$. Neither range supports a direct K5 grouping of the two indivisible modulus primes, even allowing extra parts of $e$ in arbitrary slots. Write $i,j,k$ for the three slot exponents and use the necessary inequalities $i<p,\ 2p+j+2k<1,\ p+i+5j+2k<57/32$.

* For $p\ge.429$, either some prime is outside $i$ and $j+2k\ge.214500$, or both are inside and $p>i\ge.500010$. Both contradict the second inequality.
* For $p\le.28550$ the larger prime cannot enter $i$. If the smaller is there, $p>.214500$. Putting the larger in $j$ forces $p+i+5j>1.8565$ and putting it in $k$ forces $2p+2k>1.00001$.
* If neither enters $i$, both together in $j$ or both in $k$ immediately violate one of the last two inequalities. Splitting them gives $j+2k\ge.714510$ and $2p\ge.28700$.

Thus the trimmed witness also avoids detection by direct exponent regroupings of this form. This does not turn it into a sequence on the integers or enforce all consequences of arithmetic estimates, arbitrary fine coefficients, or other shifted comparisons. A proof of the missing row bound, or a different arithmetic argument for separation, is still required.
