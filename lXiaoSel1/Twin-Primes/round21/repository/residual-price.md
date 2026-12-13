# R21b · A larger debit from the surviving zero- and one-label composites

**Paper deduction.** We keep the same output \(I=P+F\) (a prime or an actual pair of primes each \(>X^{.265}\)) as [joint §1](../lead/joint.md). We enlarge the opposite input only inside the *actual spare support of the pointwise upper bound*. This replaces the [R21 paired price](paired-price.md); the two debits are not additive.

## 1. Two usable debits

Use \(q=.260,\ z=.154,\ a=.265\), and exponents to base X. Define:
* \(G_0\): h is a product of three primes, all exponents above q. Designate the **largest** exponent u.
* \(G_1\): h is a product of a prime of exponent in \((z,q]\) and two primes of exponents above q. Designate the **smaller of the latter two** as u.

In both cases require \(l<u\le U\), and use \(G_0+\beta G_1\) with the following two separate choices:
\[
\begin{array}{c|ccc|c}
 \beta&l&U&b & \liminf [G_0+\beta G_1,I]_\pm\ \text{strictly above}\\
 0&.368&.378&.406&.00036376\\
 1/2&.358&.380&.440&.00285755
\end{array}                                                        \tag{1}
\]
Here b is the price endpoint, **not** a twin count. The two shifts both obey the indicated bound. The numbers are joint lower bounds; in particular the second does not give a lower bound on the one-label component alone. Repeated factors cost \(o(H)\), and the rule choosing u is unambiguous on distinct factors.

For the second line, write \(W,E\) as in [joint](../lead/joint.md). By their exact value on the z-rough population and nonnegativity elsewhere,
\[
          W+E\ \ge\ I+G_0+\tfrac12G_1
\]
pointwise on the scale, because the three sets on the right are disjoint. Thus on symmetrizing as in joint,
\[
 \limsup\{Q+\tfrac12([P,P]+\langle F,F\rangle)\}
   \le\frac{(1+c_2)\,3.09276+.11410901-.00285755}{2}<3.179531.       \tag{2}
\]
Only the correction of [E mass §2](../correlation/e-mass.md) on I is used once. If the majorant is different and excludes one-label composites, only the first line applies, provided it still covers \(I+G_0\). In particular the new charge is not to be subtracted a second time on \(G\subset G_0\).

## 2. Densities and high prices

The density of the designated input is \(m(u)\,du/u\) in \(X/L\) units, where
\[
\begin{split}
 t(u)&=\min(q,1-2u),\\
 m_0(u)&=\frac1{1-u}\min\left\{\log\frac{1-u-q}{q},
                            \log\frac{u}{1-2u}\right\},\\
 m_1(u)&=\frac1{1-u}\log\frac{t(u)(1-u-z)}{z(1-u-t(u))},\qquad
 m(u)=m_0(u)+\beta m_1(u).
\end{split}
\]
Indeed in \(G_0\) the smaller remaining exponent ranges from \(\max(q,1-2u)\) to \((1-u)/2\). In \(G_1\) the marked small prime ranges from z to \(t(u)\), so the remaining large prime is at least as large as the designated one. Integrate \(dy/(y(1-u-y))\) in each case. The same prime number theorem and Mertens estimates as [paired price](paired-price.md) apply with these additional product/order cuts; all exponents stay above the fixed z.

Use the linear price \(w(v)=(b-v)_+/(3b-1)\), the same d, and the **same .265 output roughness** as there. This gives
\[
 \liminf [G_0+\beta G_1,I]_\pm \ \ge\
 \int_l^U\left\{m(u)\big(Y_-(u)-A(u)\big)
       -\int_u^b\frac{2w(v)g(v)}{v(d(v)-u)}\,dv\right\}\frac{du}{u},    \tag{3}
\]
where the displayed \(Y_-,A\) of [paired price §2](paired-price.md) use the current b, and
\(g(v)=\log((1-v-a)/a)/(1-v)\) still uses \(a=.265\). The low-label term and the baseline apply to the chosen prime r of exponent u as a pure SW axis, with the other two actual prime axes in their own boxes. Distinct factor order and the designated position are fixed in each disjoint box. Formula (3) uses **one** upper estimate for the high cost, not two:

* Its summation is over true output triples n marked by \(p\mid n\) of exponent \(v>u\). If v is below .3675 there can be two such marks in a single n. We count both, as required by the sum of prices. The density \(g(v)\,dv/v\) counts a designated prime times an unordered pair, with no restriction that the mark be largest. Thus there is no missing multiplicity or cut at .3675.
* In the reversed estimate insert the h-side prime r in slot one and use the n-side prime p as SW coordinate, exactly as before. For each fixed r and h the two input types are disjoint and their total price is at most one. Drop the type and ordering requirements for this upper bound. Since
\((d(v)-u)/2\le(.625-.358)/2<z\),
both types survive the upper sieve with half-residual cutoff. Hence the **single** payment \(2/(d(v)-u)\) covers both. Missing arithmetic coprimalities are negligible since every original input prime is above \(X^z\); the level margins, cutoff limits and diagonal-strip argument of [paired price §2](paired-price.md) still hold. In particular the diagonal product BV residue is reduced and \(.5-b\ge.06\).
* At most three primes occur on the a-rough output, and \(3b>1\). Thus every three-prime output is canceled with the same vanishing end correction as before. No replacement was made in any prime-output test on a fixed cofactor.

The [directed integer calculation](residual_price.py) is the previous calculation with a modified lower mass. On a cell \([x,y]\), bound \(m_0\) from below by using y in the first log, x in the second and x in \(1/(1-x)\); for \(m_1\) use \(t(y)\) and x in the log and x in the outside reciprocal. At fixed t the ratio \((1-u-z)/(1-u-t)\) increases with u because \(t>z\); at fixed u the expression increases with t. The script certifies positivity before multiplying the signed cell lower charge by the lower reciprocal on the outer interval. The two lower sums are .00036376342787 and .00285755872658.
