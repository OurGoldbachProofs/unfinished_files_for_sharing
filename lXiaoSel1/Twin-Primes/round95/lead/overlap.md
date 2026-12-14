# R95a · Fractional payment on the next least-prime band and a signed, adaptive remainder

**Status.** Paper calculation on [LD13 (4)](../../round90/long-divisors/prices.md), [batch30 §§1–3](../../community/batch30/least-band.md) and the previous distribution and sieve inputs below. It concerns the true fixed shifts \(h=\pm2\) **separately**. Only the stronger minus row uses the one-sided source in [R93r-A (1)](../../round93/repository/lean-triangle.md), read as there, without a new Lean run. The new operation is to spend part, not necessarily all, of a semiprime weight against a triple already charged on the same integer. This is a change to sufficient tests, **not a proof that any test is met**.

## 1. One unchanged quantity and two alternatives

Use \(\mathfrak S=2\prod_{p>2}(1-(p-1)^{-2}),\ H=\mathfrak S X/\log^2 X\), primes p, and
\[
 [g]=H^{-1}\sum_{X<n\le2X}g(n)1_{\mathbb P}(n+h),\qquad
 B=[1_{\mathbb P}],\qquad F(n)=\sum_{d\mid n}\mu(d)(1-2\log_n d)_+^2 .
\]
Let \(V_j(I)=[F1_{\{\mu^2(n)=1,\Omega(n)=j,\log_X P^-(n)\in I\}}]\), \(V_j=V_j((0,1])\). Use \(a=.182,\ b=.206,\ u=2/7\) and **keep**
\[
 W=V_2((0,a])+V_2((b,1])+V_3((0,a]).
\]
With
\[
 \alpha=.568,\quad c=\frac{\alpha}{2+\alpha}=\frac{71}{321},\quad
 I=(b,c],\quad W_*=W-\alpha V_2(I),
\]
the results are
\[
\begin{array}{c|c|c}
 &\liminf(B+W)>&\liminf(B+W_*)>\\ \hline
 h=\pm2\ {\rm separately}&2.74708571&2.71893427\\
 h=-2\ {\rm only}&2.74736275&2.71921130 .
\end{array}                                                        \tag{1}
\]
The first column raises the previous same-W thresholds 2.7465657 and 2.7466261. The second prices a different, smaller test; its ordinary reference is less by \(4\alpha(c-b)=.03449759501557\ldots\), not by the actual amount spent on the right.

In fact split I into \(I_i=I\cap(i/R,(i+1)/R]\), \(R=18000,\ 3708\le i\le3981\). For the **same observed sample** define
\[
        W_\diamond=W-\sum_i(\alpha V_2(I_i)-t_i)_+,                     \tag{2}
\]
with deterministic charges in §4, each positive, totalling .028151447532690. Both first-column inequalities still hold with \(W_\diamond\) in place of W. In particular one may use just the coarser correction \((\alpha V_2(I)-.028151447532690)_+\). For any row and its matching scalar, a liminf of the scalar at most the displayed threshold would give \(\limsup B>0\). Neither a model value nor an unsigned upper bound for a different weight verifies such an input.

## 2. Joint payment lemma

For two primes put \(x=\log_n p_1\) for the smaller prime. For three in increasing order let \(x,y,z\) be their exponents to base n and \(t=\log(z/y)\). On fixed compact bands the exponent convention relative to X moves only null boundaries, by the ordinary upper prices on slightly enlarged boxes. Let
\[
 d\xi=\frac{dx}{x(1-x)},\quad L(x)=\log((1-2x)/x),\quad
 D_2=4x(1-x),\quad D_3=8xy-2(1-2z)_+^2,\quad y=\frac{1-x}{1+e^t}.
\]
These are the actual F weights. The ordinary triple mass is \(d\nu=d\xi\,dt=dx\,dy/(xyz)\) on \(0\le t\le L(x)\). Write \(\mu_2,\mu_3\) for simultaneous limiting unweighted true measures divided by H on the indicated compact bands, and \(\pi(x,t)=x\). With
\[
 K=1215623893230371/375000000000000-.001011851410971
   =3.240651863870018\ldots,
\]
use the two bounds
\[
 \mu_2+\pi_*\mu_3\le4\,d\xi\quad (x\in I),\qquad
 \mu_3\le (K-\omega(x,y))d\nu\quad (b<x\le1/3).                    \tag{3}
\]
Here \(\omega\ge0\) is the true-cell discount of §3, zero on any omitted region.

The first assertion is the single true least-prime mark in [R84a §2](../../round84/lead/threshold.md), now to \(c<.222\). On the genuine prime at \(n+h\), mark \(p_1\mid n\), put it in slot 2, and use the upper suffix of level \(d=(1-x)/2\) and cutoff just below \(d/2<x\). It includes the desired cases, once for their true least prime. Repeated factors are negligible and all extras have the right sign. Indeed \(d>.389>1/3,\ 2d+x=1,\ 2d+5x=1+4x<2\), and \(d+x<.611<5/8\). Thus a medium axis s in the HB3 reduction takes \(s-\sigma,d-s-49\sigma\) as the open slots with the standard reserve; the no-medium case uses [R27 §3](../../round27/correlation/axis-lower.md). The square-prefix upper list fits, with exact small presieve and then removal of the margins as in batch30 §2. Per \(dx/x\) the upper coefficient is \(2/d\), giving 4 against \(d\xi\). This does not use a lower-polynomial expansion on an absent child. The second assertion uses the opposite orientation: the true product boxes on n and a positive upper sieve for primality at \(n+h\), not a second copy of the first bound. Compact boxes and refinement ensure absolute continuity for the needed limits, and the inequalities hold for every subsequential limit.

For any nonnegative charge \(\lambda(x)\) on \(J\subset I\), the elementary dual bound is
\[
 \int_J\lambda\,d\mu_2+\int_{\pi^{-1}(J)}D_3\,d\mu_3
 \le 4\int_J\lambda\,d\xi+
       \int_{\pi^{-1}(J)}(K-\omega)(D_3-\lambda)_+\,d\nu.            \tag{4}
\]
Indeed use the first inequality in (3) on the common part and the second only on the positive excess. No stochastic or independence assumption occurs.

Take \(\lambda=\alpha D_2\), and \(r=\log((2-\alpha)/\alpha)\). On I, \(r\le L(x)\) and \(e^r>1/(1-2x)\). Hence \(z>1/2\) when \(t\ge r\), \(D_3(x,r)=\lambda(x)\), and \(D_3\) decreases in t. Thus the **base** increment on the right of (4), compared with charging \(K\int D_3d\nu\) without any semiprimes, is exactly
\[
 \begin{split}
 J_0(J)
  &=4\alpha |J|(4-Kr)-8K\int_J
               \log\frac{2(1-2x)}{(2-\alpha)(1-x)}\,dx .             \tag{5}
 \end{split}
\]
The second term is the entire price of the \(t>r\) strip, because \(D_3=8x(1-x)/(1+e^t)\) on it. On the full I this deletes more than .00671655543992 from the first term. The unadjusted increment is less than .02789660680544. We must still **return** the old cell discounts on the amounts no longer priced at K; §4 does so.

The selection of \(\alpha\) is structural. Ignoring the small \(\omega\), the marginal fee per unit of ordinary semiprime mass at a fixed x is \(4-Kr\) when the threshold cuts the interior. Equality with unit marginal cost gives \(r=3/K\); we took a nearby rational fraction and stopped at \(L(c)=r\). The coefficient 1 here is a design target only. Inequalities (3)–(5) hold without any lower bound for the two-prime measure.

## 3. Actual discount on the residual, not a discount on the whole layer

For \(h=-2\) only, use \(\mu_3\{x>u\}\le3/20\) from R93r-A (1) with \(U=\lfloor2X\rfloor,\ Y=\lfloor X\rfloor-2\). The prime being counted is \(n-2\), \(p+2=r_1r_2r_3\) with increasing distinct primes, \(r_1r_2^2<U\); cover the transition from \(X^u\) to \(U^u\) by thin boxes, and use \(U-Y=X+O(1)\). Here \(D_3\ge d_u=30/49\), by maximizing the sum of squares on the exponent simplex. Price **only** \(d_u\) with the source. Thus relative to the base K charge save
\[
 E=d_u\{K m_3(u)-3/20\}>.00064147051542,
\]
where \(m_3(s)=\int_{x>s}d\nu\). On that same region the cell discount can now apply only to \(D_3-d_u\). Without the source put \(E=d_u=0\). No other high-sector discount is carried over, and in particular the old .00006039 comparison is not added again.

For the cell prices use [R86b §§1,2,4](../../round86/lead/fixed-axis.md) with [R84c §§1–3](../../round84/lead/joint.md), [R85e](../../round85/lead/second-bridge.md). The single update is allowing the **uniform** 278 row from [R93r-B §2](../../round93/repository/switch.md), not the averaged Cusp93 row. To specify exactly what is reused:

* On cells \(i/R<x\le(i+1)/R,\ j/R<y\le(j+1)/R\) take \(i\ge3708,\ j\ge i+2,\ j+1\le k-2,\ k=R-i-j\). The third coordinate satisfies \((k-2)/R\le z<k/R\). Use the better upper option through .2, namely K or the R74 third/fourth replacement on either eligible axis (now .278 to .309). The 278 extension still allows either genuine axis: the SW prime is chosen on the input box before the test, the other two primes form a bounded-multiplicity product, and all input factors exceed the opposed .2 cutoff. Attach only to this option the better actual opposed least-prime subtraction from the R84c or R86b fixed-first-axis rows. This subtraction uses x, regardless of whether the upper construction used x or y. It counts a disjoint part of the genuine opposite .2-rough set and is not applied to a prime-only count.
* Compare with the entire R28 alternative only at \(i/R\ge .21\), without attaching that subtraction. This gives \(\omega\) on each retained cell exactly as in [joint86.py](../../round86/lead/joint86.py), except for the extension by the stored third numerator 83944610933623 with the same first fourth-position bin. Old comparisons, including order and tie exclusions, are unchanged. Each chosen bound holds on further fixed subdivisions: only uniform input-axis prices are used. The HB placements and old sieve/distribution proofs are inputs, not replaced by numerical quadrature here.
* Every comparison is after fixed compact restriction and before removing margins. Faces cost zero by the coarse product bound. Thus the upper envelope can be integrated against the actual nonnegative weight, not merely against the minimum on two macroscopic strips.

## 4. Receipt and the order of the choices

Use [overlap95.py](overlap95.py), Python 3 with NumPy, from this directory. It takes the old integer rows as data, runs no Lean or C# search, and uses only fractions outside the integer cell calculation. The weight at the lower corner is bounded from below by
\[
       d_{ij}=\frac{8ij-2(R-2(k-2))_+^2}{R^2}.
\]
This follows from the form of \(D_3\) in §2. Use a floor at \(10^{-6}\), and subtract an upward-rounded debit to the same unit: \(d_u\) when the cell can meet \(x>u\), and, for a selected i with \(I_i\ne\varnothing\), \(4\alpha(i+1)(R-i-1)/R^2\). Take the positive part. In the one-sided case the first subtraction is safe even on straddling cells since we only use a lower bound for the remaining nonnegative credit. The same convention applies to the last partial interval \(I_{3981}\). For the harmonic measure of each full cell use \(R/((i+1)(j+1)k)\). Multiply by the discounted rate, floor at \(10^{-15}\), then multiply by the directed weight, floor again. All other cells get zero credit.

The 3,935,365 cells reproduce the old unweighted discounts 1893983329762 and 1163768472703 (units \(10^{-15}\)) before enabling the 278 row. With 278 and the new weights, the **only** discounts subtracted from the base are:

| Direction | no J | all I |
|---|---:|---:|
| either, without source | 1808363311628 | 1553522584507 |
| minus, with source | 1443926152037 | 1189085424916 |

The rates in the program are \(<10^{14}\) integer units, multiplied by at most 18000 before division; the resulting per-cell amount is \(<10^8\), the two directed weight factors at most \(10^6\); each row sum before conversion to Python integers is safe in signed 64-bit. With \(M_3(b)=\int_{x>b}D_3d\nu\), the total discounted bills for \(V_3((b,1])\) and \(V_3((b,1])+\alpha V_2(I)\), respectively, are bounded above by
\[
\begin{array}{c|cc}
 & K M_3(b)-E-\text{left credit}& K M_3(b)-E+J_0(I)-\text{right credit}\\ \hline
 {\rm either} &.66929178468526&.69744323221781\\
 {\rm minus}  &.66901475132942&.69716619886198
\end{array}
\]
Use [LD13 (5)](../../round90/long-divisors/prices.md) for the directed \(M_3\) calculation, and subtract each upper bill from \(3.79095-.374572497\). This gives (1) since the band \((a,b]\) of **both** weights has already been paid once by batch30.

For (2), put \(t_i=J_0(I_i)+\) the difference of the two credits on the i-th row, rounding **up** as in the script. This difference is independent of the sign since \(I\cap(u,1/3]=\varnothing\). To reproduce exact upper rounding use the primitive
\[
 x\log(2/(2-\alpha))+
 (1-2x)(1-\log(1-2x))/2-(1-x)(1-\log(1-x))
\]
at the two endpoints of (5); evaluate every log with argument in \([1,3]\) by the atanh series through odd power 97 and the geometric upper tail starting at 99. Round the total row debit up to units of \(10^{-15}\). The 274 rows total 28151447532690 units; **--table** prints the rows \(i,\mathrm{lost}_i,10^{15}t_i\) with integer lost credit also in these units (LF-separated SHA-256 prefix ce8ff44c4f1b). For every subset of the 274 intervals apply (4) just on its union and the unmodified triple price elsewhere. The new upper bill is at most the no-J bill plus the sum of the selected \(t_i\). This is a fixed finite family, so the maximal applicable lower bound can be chosen **after** observing the sample at X. It gives exactly (2), with the same strict slack. In particular the argument does not put signs chosen at X into a distribution theorem.

## 5. Diagnostics, not prime estimates

For the old ordinary profile \(W<2.746262020\) in the sense of [batch30 §4's model](../../community/batch30/least-band.md), the gap to the minus-row threshold is now \(>.00110073\). For \(W_*\) it is \(>.00744687\). The adaptive test removes at least as much as the one-interval excess. But on the odd-empty, double-even abstract profile, the original W value is 3.808 and the positive-part correction in (2) is only about .040844, far short of crossing the sufficient threshold. Thus this joint estimate does not exclude the abstract obstruction. It is not a signed estimate on the remaining full prime sample, nor an unconditional lower bound for twins.
