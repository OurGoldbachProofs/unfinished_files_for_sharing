# R16 | A simultaneous upper-sieve gain on the true .265 parity sum

This is an improvement of an **absolute upper estimate**, using genuine shifted primes. It is not a proof of preferential cancellation of either parity. The [R15 normalization](../../round15/lead/two-mark-gate.md) is unchanged. With
\(H=\mathfrak S X/\log^2 X,\ a=.265,\ \alpha=.154,\ b=.260,\)
\(T_c=\#\{m\in(X,2X]:P^-(m)>X^c,\ m+2\text{ prime}\}\) and \(D_a\) the sum of \((-1)^{\Omega(m)}\) over the \(T_a\)-set, we obtain
\[
 \limsup D_a/H \ \le\ \limsup T_a/H\ <\ 3.21578.
\]
The previous numerical estimate in this family was 3.24693. There is still no new unconditional upper bound below 1 for \(D_a/T_a\).

## 1. A common expansion with two different first labels

Recall the exact inequality from [R15 three-mark-cap](../../round15/lead/three-mark-cap.md)
\[
 T_a/H\le T_\alpha/H-\tfrac12 M+\tfrac12 E,
\quad M=H^{-1}\sum_{T_\alpha}k,\quad E=H^{-1}\sum_{T_\alpha}(k-2)_+,
\]
where k counts distinct prime divisors in \((X^\alpha,X^b]\). We **keep** E unchanged and refine the upper estimate of the first two terms. At their original parameters write
\[
 \theta(t)=\min((1+t)/2,1-3t/2),\quad d_0(u)=\max(.6,\theta(u)).
\]
All levels are logarithms to base X. Use R5's presieve with large primes above \(X^\eta\); the small upper factor is nonnegative. Let \(A^\pm_z(c)\) denote the large Rosser polynomials of level z on primes of exponent below c (and above the presieve), with cubic prefix tests at odd positions for + and even for −. We suppress the cell-end reductions and fixed positive slacks until §2.

For the upper bound on \(T_\alpha\), every possible first selected q of exponent \(u\le\alpha\) passes its cubic test \(3u<.6\); it contributes
\(-A^-_{d_0-u}(u)\) on \(m/q\), after the constant. For \(-M/2\), a marked q with \(\alpha<u\le b\) contributes
\(-A^-_{d_0-u}(\alpha)/2\) on \(m/q\). In the latter case it is not required to be least. These are exactly the large components of R15. The small lower correction on M is left untouched. Accordingly put
\(j(u)=1\) below \(\alpha\), \(1/2\) above it, and \(c=\min(\alpha,u)\). We need upper bounds on
\(-j(u)A^-_{d_0-u}(c)\)
in the sense of a valid replacement for the corresponding negative survival indicator, not pointwise comparison to the old polynomial.

Write \(u>v>w\) for a descending list of **selected prime divisors**, with \(v<c\). A negative survival indicator below c equals \(-1\) plus a sum, over selected single primes p below c, of the indicator of survival below p. Similarly a positive indicator at p equals 1 minus a sum over single primes h below p of survival below h. These exact identities use distinct primes only and are valid even for non-squarefree inputs. The polynomial expansion before modification has a positive upper tail after selecting p, and a negative lower tail after selecting h if \(u+v+3w<d_0\); that negative term is omitted otherwise. This follows by moving the parity of the cubic tests by one place at each selection.

First **replace** the upper tail after q,p by the upper polynomial at level \(d_1-u-v\) with
\[
 d_1=\max\big(d_0,\theta(u+v)\big).
\]
This is made only on strict cells giving an increase (and may be omitted elsewhere). Next, after q,p,h, consider the following choices of a new total level:
\[
 \begin{array}{ll}
 \theta(u+w) &\text{if }u+w+2v<\theta(u+w),\\
 \theta(v+w) &\text{if }v+w+2u<\theta(v+w),\\
 \theta(u+v+w) &\text{without a single remaining factor.}
 \end{array}
\]
Use the best available choice \(d_2\) only if
\(d_2> d_*=\max(d_1,u+v+3w)\).
The lower tail on primes below h then has level \(d_2-u-v-w\). Where the old negative term was omitted, it is legal to insert this lower polynomial with a minus sign: the omitted minorant was 0, and the new minorant is also below the survival indicator. These replacements use the indicator identities, so no monotonicity of the polynomials themselves is required. The only coefficient outside this expansion is \(j(u)\) times the same small-prime upper weight. An unchanged lower after the first stage may have a lower total level than \(d_1\); using the larger nominal level in the cost of the second stage is conservative by monotonicity of f below.

## 2. Payment of the new terms

Unchanged terms and old terms restricted to a specified first, second or third position are paid as in [R5 §§2–5](../../round05/repository/prime-support-transfer.md), [R15](../../round15/lead/three-mark-cap.md) and [R16 nonadjacent slots](../repository/third-mark.md). For each increase the marked product t satisfies
\(.2<t<4/15\), since \(\theta(t)>.6\). Thus \(x=\theta(t)-t>1/3\) and we need **only** the first routing with the product in slot 2. At the first change the unmarked list is an upper tuple; its odd cubic tests imply all square-prefix tests by using the preceding odd test for an even position. At the second change a remaining single prime, if any, obeys its square test by construction. For the lower tail the first prime obeys the square test because \(2w<d_2-u-v-w\); thereafter an even cubic test, or the preceding even one, implies all square tests. Adding the unmarked single prime to each tail prefix gives the claimed total x.

For precision, fix compact cells with strict positive gain, ordering, and square-test margins, discard boundaries, and first choose distribution slack \(\delta\) sufficiently small in terms of those margins. Freeze t at its upper edge, the unmarked single prime at its upper edge for capacity purposes, and use total unmarked budget \(x-50\delta\), decreasing if needed for a refined cell. Split the square-prefix list greedily between slots 1 and 3 of exponent capacities \(\min(\rho-\delta,x-50\delta)\) and the complement to \(x-50\delta\), where \(X^\rho\) is the medium SW variable of the R5 argument. The tests are \(2x+t\le1,\ 2x+5t\le2\); \(2\delta\le\rho\le1/3+\delta\), so x has a strict margin. The small weight goes in slot 1. The new total level never exceeds \(5/8\). Ordered constraints across the slots are separated as in [R16 §2](../repository/third-mark.md), including the comparisons of a tail with a distinguished prime. For fixed \(\eta>0\) the bounded number of ordered prime factors permits this separation and bounded multiplicity. We use no assertion of distribution to arbitrary weights up to this level.

## 3. Actual main terms

By the even and odd first-failure integrals of [R13 §5](../../round13/sieve/rosser-sign.md), [R15 §3](../../round15/lead/two-mark-gate.md) and [R16 §3](../repository/third-mark.md), the normalized tail main terms are
\[
 U(z,v)=e^{-\gamma}F(z/v)/v,\qquad G(z,w)=e^{-\gamma}f(z/w)/w .
\]
The equalities for old tails matter: no subtraction of two upper bounds is being used. Specifically the odd failure excess over survival divided by the survival density is \(F(s)-1\), and the even deficit is \(1-f(s)\); the last-prime density ratio is the initial cutoff exponent divided by the last selected exponent. They follow by monotone limits of the finite-cutoff integrals as \(\eta\) decreases to zero at fixed slack, then taking slack to zero on refined cells. For the omitted lower term use \(f(2)=0\), explaining the maximum in \(d_*\). For the first change \(d_0-u-v>v\) since \(d_0-u\ge.35>2\alpha\). The main-term improvements, measured with \(j(u)\) and harmonic measure \(du\,dv/(uv)\) or \(du\,dv\,dw/(uvw)\), are
\[
 U(d_0-u-v,v)-U(d_1-u-v,v),
\qquad
 G(d_2-u-v-w,w)-G(d_*-u-v-w,w).
\]
They telescope through the **intermediate** level \(d_1\); we do not subtract two changes relative to the same baseline. As usual the changes need only be made on the selected boxes, and can be made on finer subdivisions of those boxes.

The derivative of U in the first argument, with sign reversed, is at least \(2c(s)/z^2\), where \(s=z/v\) and
\(c(s)=1\) through 3, \(c(s)=1-\frac{s}{s-1}\log(s-2)\) on \([3,4]\), 0 thereafter. This follows from [R16 §3](../repository/third-mark.md). For G the derivative is \(2c(s)/z^2\) with \(s=z/w,\ c(s)=s/(s-1)-\log(s-1)\) on \([2,4]\), and is nonnegative thereafter. Monotonicity follows also from \(sf'(s)=F(s-1)-f(s)\ge0\). Both profiles used are nonincreasing on their relevant domains.

## 4. Directional certificate

[Run prefix_budget.py](prefix_budget.py) with NumPy, Python 3, assertions enabled. The logarithms in the lower profiles are enclosed by 21 rational atanh terms with the positive geometric tail; \(c_i\) is rounded down to thousandths at \(s_i=i/10\), starting at i=30 for U and 21 for G, both through i=40. Each improvement is bounded below by
\[
 2\sum_i(c_i-c_{i+1})
 \left(\frac1{B-S_0}-\frac1{\min(D-S_0,s_i z_0)}\right)_+ ,
\]
with a zero final coefficient after 40, where \(B,D\) are the old and new total levels, \(S_0\) is the sum of selected exponents and \(z_0\) is the last one. Use upper B, lower D, and lower \(S_0,z_0\) on a box: at fixed B,D both the difference of the two moving reciprocals and the difference against the fixed reciprocal increase with \(S_0\). Every denominator in the harmonic measure uses an upper endpoint. The code works in units \(1/(2R)\) for levels, \(1/R\) for exponents, and \(10^{-12}\) for reciprocal terms before multiplying by the slope thousandths. Bounds and per-slice maxima are asserted for 64-bit arithmetic; outer sums are unbounded Python integers. Only strictly ordered subregions are used. In particular including an upper bound for a hypothetical first change even if it was not counted can only reduce the second certified improvement.

At \(R=3000\) the unweighted directed savings in units \(10^{-15}\) are
\[
 (9431821474246,\ 750637308637,\ 8453035248404,\ 25779259066607)
\]
in the order first U, first M, second U, second M. Thus the total saved is at least
\(62299609820544/(2\cdot10^{15})=.031149804910272\).
Subtracting it from the R15 directed value \(3.24692851714390\) in [parity_budget.py](../../round15/lead/parity_budget.py) gives the claimed bound. This estimates \(D_a\) through the total, **not** through cancellation. It does not entail a positive twin count.
