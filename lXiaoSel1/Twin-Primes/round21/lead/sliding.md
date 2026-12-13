# R21c · A moving cofactor cutoff, with the second correction paid in reverse

**Paper derivation, for review.** We improve the joint bound on the *two orientations combined*. There are no dilations. This replaces the bounding steps of [joint.md](joint.md); it is not additive. It still does not prove that the even share is below one.

## 1. Two nonnegative corrections, one of them moving

Use \(P,F,G,I=P+F,Y=P+F+G,\langle\, ,\,\rangle,b,Q,Z,c_2,\bar D,\bar T\) of [joint.md](joint.md). The rough cutoff of Y remains .265. Write \(T_z(j)=1_{P^-(j)>X^z}\); put
\[
 a=1/7,\qquad h=1/4,\qquad t(v)=\max(.6-v,(1-v)/2),\quad
 \rho(v)=5t(v)/16\quad(a\le v\le h).
\]
For primes p use \(v=\log_X p\) and define
\[
 M(j)=\sum_{\substack{p\mid j\\a<v\le h}}T_{\rho(v)}(j/p),\qquad
 K=T_a-M,\qquad B=T_h-K .
\]
We have \(B\ge0\): on \(T_h\) the sum is empty, and on \(T_a-T_h\) the least factor is charged because \(\rho(v)\le v\), strictly for \(v>a\). Off \(T_a\) the difference is just M. This works for repeated factors too. In particular \(Y\le K+B\). The factor tests defining B are supported on integers all of whose prime factors exceed \(X^{15/128}\), since \(5t(h)/16=15/128\). They are bounded finite combinations of ordered prime-product boxes and linear cuts on exponents.

For the *other* test use the [half-price correction E](../correlation/e-mass.md) of R20, always with .154 and .260:
\[
   Y\le W+E,\qquad g_{1/2}\le 3.09276,\qquad
 e=\lim m_X(E)>.03517188172,\qquad \limsup\langle E,T_h\rangle<.11410901.
\]
Here \(m_X\) uses \(X/\log X\) units. For the last bound it matters that [the underlying reverse proof](../../round17/repository/product-refund.md) upper-tests all numbers without divisors through \(X^{.210}\), not just primes. \(T_h\) is inside this support. These two tests will be used in sequence:
\[
 \begin{split}
 \langle I,Y\rangle&\le\langle I,K\rangle+\langle I,B\rangle\\
          &\le\langle I,K\rangle+\langle W,B\rangle+\langle E,B\rangle,\\
 \langle E,B\rangle &=\langle E,T_h\rangle-\langle E,T_a\rangle+\langle E,M\rangle .
 \end{split}                                                       \tag{1}
\]
The second inequality uses only \(I\le Y\le W+E\) and \(B\ge0\); in particular the two signed polynomials are **not multiplied**. All the endpoints in the final comparisons are actual nonnegative counts. One may first work with smooth nonnegative weights of mass one as in CI, then majorize the dyadic interval by smooth cutoffs of integral arbitrarily close to one; only the final nonnegative left side needs this passage. The smooth reversal under translating by two costs \(o(1)\) at fixed auxiliary parameters since the weights on rough inputs are bounded there.

## 2. Direct signed upper on K

Use the identical layout and order of limits of [CI §§2–3](../../round20/sieve/CI-folded.md) and [the fourth replacement](../../round20/correlation/fourth.md). The changes are as follows.

1. Use the true small survival factor, an upper polynomial for \(T_a\) at level .6, and subtract a lower polynomial on \(j/p\) **at cutoff \(\rho(v)\)** and residual level \(t(v)\) for each mark. Use unit price. The small survival factor on \(j/p\) equals that on j. For \(v<.2\) the first marked prime may enter the full upper support since \(3v<.6\); for \(v>.2\) use slot 2 of Pascadi, with both residual tests \(2t(v)+v\le1\), \(2t(v)+5v\le2\). The first residual square fits since \(2\rho(v)<t(v)\); also \(t(v)\ge.375>1/3\). Use compact cells and fixed slack before taking limits. On an arbitrarily thin strip around .2 one may use the detached level \((1-v)/2\) from either side, with the same limiting integral. At \(v=a\) use one-sided cells and the exact strict cutoff. The variable comparison is an exponent-linear inequality on either side of .2, hence uses the same finite Fourier separation as CI (clear the fixed denominators). Equivalently, for an upper on K one may replace \(\rho\) by its cell **maximum**, capped by v, which only weakens the marked lower bound; then refine the partition.
2. In the expansion at the first prime of exponent v, allow the next one only below \(\min(v,5t(v)/16)\), interpreting t by the same formula for \(v<a\). This is exactly v on \(v<a\). The total old level remains \(\max(.6,\theta(v))\), with \(\theta(z)=\min((1+z)/2,1-3z/2)\). Apply the R16 second and third replacements and R20 fourth replacement **inside this reduced list only**. Each uses the same descending choices, singleton square tests and residual upper/lower prefixes. No enlarged modulus range is involved. The old and new limiting tail coefficients are evaluated as in the cited notes on each fixed compact cell; allowing the first cutoff to vary does not change any later cutoff in an already selected cell.
3. The fixed inputs P and F are among those covered by CI §3, including the Heath-Brown decomposition on any balanced primes and the no-middle-axis rectangular estimate. True repeated input factors above a fixed positive power cost \(O(X^{1-c})\) before bounded weights. No AP estimate on arbitrary moduli is needed. The same CI transfer, applied to each term of B, gives \(\limsup\langle W,B\rangle\le3.09276\,m(B)\), where \(m(B)=\lim m_X(B)\). It is allowed that M has either sign in a linear combination; B itself is nonnegative.

Put \(B_0(x)=\int_1^x\log z/(1+z)\,dz\) and
\[
 J=\int_a^h\frac{dv}{v t(v)}
        =\tfrac53\log(8/5)+2\log(4/3).
\]
The upper linear-sieve ratio is \(.6/a=4.2\), the lower one \(t/\rho=3.2\). Hence
\[
 \limsup\langle I,K\rangle
 \le (1+c_2)\left\{\tfrac{10}3(1+B_0(11/5))
                 -2\log(11/5)J-\Gamma\right\},
 \qquad \Gamma=.038254931127632.                                    \tag{2}
\]
[variable_folds.py](variable_folds.py) keeps the R16 mesh 3000 and the R20 fourth mesh 1400, unit prices. On a first cell \([u/R,(u+1)/R]\) put \(t_2=2R\,t((u+1)/R)\). A second cell of upper numerator V is eligible only if \(V<u,\ 32V<5t_2\). First cells touching a or .2 are omitted. Thus all improvements occur inside the legal reduced list. The two totals are \(60793031917444/(2\cdot10^{15})\) and \(7858415168910/10^{15}\). We did not keep the larger total from a different cutoff.

## 3. Ordinary mass and the reverse payment

With the Buchstab function \(\omega\) normalized by \(u\omega(u)=1\) on \([1,2]\) and \((u\omega(u))'=\omega(u-1)\) above 2, fixed-factor simplex integration gives
\[
 m(B)=4\omega(4)-7\omega(7)
       +\frac{16}{5}\int_a^h\omega((1-v)/\rho(v))\frac{dv}{v t(v)}.
\]
Indeed on a residual interval of total exponent z the density of a quotient rough through exponent y is \(\omega(z/y)/y\). Multiply the reciprocal-density simplex by the sum of its coordinates as in [e-mass](../correlation/e-mass.md), sum over all lengths and use the change of variable \(u=z/y\); this gives the stated delay equation with the one-prime initial value. For M one marked prime contributes \(dv/v\), with no sorting factor for it. Coincidences of large prime factors have zero limiting mass. The argument of the omega function in the integral belongs to \([6,6.4]\).

For \(\langle E,T_a\rangle\), a genuine E input has four, five or six prime factors and at least three in \((.154,.260]\), up to negligible repetitions. There is a SW axis of exponent \(u\in[.25,.45]\) up to \(o(1)\).
If a single factor lies there use it; if all are smaller there must be at least five factors and the two smallest have sum in \([.308,.4+o(1)]\). If the largest exceeds .45 choose the two smallest others: their sum is at least .308 and at most \(2(.55+o(1))/3\). Use these on disjoint boxes with the product SW proof of R17. The two-slot level .55 meets \(.55+u\le1,\ 5(.55)-3u\le2\). After slack, the first square fits as \(2a<.55\); later square tests follow from the even cubics. This gives
\[
 \liminf\langle E,T_a\rangle\ge L_*e,\qquad
 L_*=\tfrac{40}{11}\log(57/20).
\]
For \(\langle E,M\rangle\), take a genuine least factor of E (exponent at most \(1/4+o(1)\)). Use each mark in slot 2, remaining level \(x=(1-v)/2\) and cutoff \(\rho(v)\). The slot tests \(2x+v=1,\ 2x+5v\le2\) hold for \(v\le.25\), and the residual upper tuple has all square-prefix tests. Here \(3\le x/\rho(v)\le3.2\), so that
\[
 \limsup\langle E,M\rangle\le U_* e,\qquad
 U_*=(1+B_0(6/5))\!\int_a^h\frac{2\,dv}{v x}
     =4\log2\,(1+B_0(6/5)).
\]
These two transfers use the same slack, small cutoffs and recombination rules as the preceding steps, applied to the actual E input. Marked powers do not cause repeated large moduli since \(\rho(v)<v\) on the open interval. Here \(U_*<L_*\), so the lower bound on e is the appropriate one.

## 4. Combined conclusion

variable_check.py uses directed rationals. The grid for omega stores integer enclosures of \(u\omega(u)\), monotone, at mesh \(1/100000\): for the update on the past cell \([(j-1)/N,j/N]\) divide the left stored integer by j rounding down, the right by \(j-1\) rounding up. The interval from 6 to 6.4 uses upper numerator at the right and lower denominator at the left. Its output is
\[
 m(B)<.756793,\qquad
 \limsup\langle E,B\rangle\le .11410901+(U_*-L_*)\cdot.03517188172<.078537.
\]
Combining all unrounded enclosures in (1) and (2) gives
\[
 \limsup\langle I,Y\rangle<6.060770,\quad
 \limsup(Q+b/2+\langle F,F\rangle/2)<3.030248,\quad
 \limsup(\bar D-.26346\bar T)/H<2.231899.
\]
Only the second and third inequalities use the [genuine opposite triple](../repository/paired-price.md) debit .00027510. Both signs enter the first bound; these do not imply an individual upper estimate on either sign. The last quantity would need a nonpositive upper along an unbounded sequence. The actual imbalance need not be close to its upper bound.
