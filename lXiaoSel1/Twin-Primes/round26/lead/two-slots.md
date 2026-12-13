# R26 · Two placements for a long mark and a positive surplus on the true shift

**Result and limits.** Conditional only on the same paper inputs as [R25](../../round25/lead/signed-pairs.md), in particular [Pascadi v2, Prop. 4.4](https://arxiv.org/html/2505.00653v2#S4), the proof below gives
\[
 \liminf_{X\to\infty}
 \frac{\#\{X<j\le2X: P^-(j),P^-(j+2)>X^h\}}
 {2\prod_{p>2}(1-(p-1)^{-2})X/\log^2X}
 >
 \begin{cases}
 .001861 &h=.360,\\
 .000288 &h=.36006,\\
 .000026 &h=.36007 .
 \end{cases}
\]
This is a paper derivation with directed computational sublemmas. It is not a claim of independent validation of the external inputs. Each endpoint has at most two prime factors, counted with multiplicity. The estimate does **not** force even one endpoint to be prime.

## 1. Common test at the enlarged cutoff

Use the R24–25 notation with \(L=\log X\), H the displayed denominator, V a smooth nonnegative weight supported inside \((1,2)\) of integral 1, \([A,B]=H^{-1}\sum V(j/X)A(j)B(j+2)\), \(\langle A,B\rangle=([A,B]+[B,A])/2\), and \(m_X(A)=(L/X)\sum V(j/X)A(j)\). Write \(Y=1_{P^->X^h}\) and take \(.36\le h<.5\). Its ordinary single mass tends to \(m_h=1+\log((1-h)/h)\).

Take \(a=.144,\ b=.272,\ T=1_{P^->X^a}\), and let k count the distinct prime divisors in \((X^a,X^b]\). Set
\[
 K=T(1-k/2),\qquad E=T(k/2-1)_+,\qquad J=K+E,\qquad C=J-Y\ge0.
\]
Use [CI §§2–3](../../round20/sieve/CI-folded.md) with the ordered limits there and the [R25 half-price convention](../../round25/lead/signed-pairs.md). The same fixed auxiliary W equals K on T and dominates it everywhere by the least-factor recursion. Its first downward label v (all label sizes are exponents to base X) has price 1 through a and 1/2 from a to b. It is followed by the lower tail through \(\min(v,a)\) at limiting remaining level
\[
 t(v)=
 \begin{cases}
 .6-v &v\le.2,\\
 \min((1-v)/2,\,1-5v/2)&v>.2 .
 \end{cases}
\]
Take the detached formula also on a vanishing strip just below .2 to keep the earlier cube test strict. The new range above \(4/15\) **does not** use the maximum of the two formulas: \(t(.272)=.320\), not .328. Use the R25 second/third/fourth positions only on the old certified cells; no gain on the new segment is needed. Their charged blocks all end by .225, as checked in the old block replay. The extended first range is independent of these branches.

## 2. Placement when the remaining level drops below one third

Here is the additional check needed for the transfer against a genuine input, including W itself expanded into fixed ordered prime boxes at fixed presieve. In the new range \(.266<v\le.272\) let \(x=1-5v/2,\ d=x+v\). Freeze upper cell endpoints for v, hence use lower estimates for x and d. We have \(x\ge.320>2a,\ x-v\ge.048,\ d\le.601\). Every lower-tail list can be split into two groups at any prescribed capacities adding up to \(x-50\delta\): the first square fits, the even cube tests imply the remaining square-prefix tests also at odd positions by descending order, and greedy placement thus works. As in CI take the positive slack \(\delta\) before shrinking the small-presieve and cell errors.

For a genuine or Heath-Brown medium Siegel–Walfisz axis of exponent \(2\delta\le u\le1/3+\delta\), use slot 1 with capacity \(u-\delta\) before the small presieve (its extra modulus costs at most \(\delta/10\)). Denote the remaining slot capacities by \(q_2,q_3\).

* If \(u<x-50\delta\), put the mark in slot 2 and use slots 1 and 3 for the tail. Then \(q_2=v,\ q_3=x-u-49\delta\). The two tests (4.15) are
\[
 2u+q_2+2q_3\le 1-98\delta,\qquad
 2u+5q_2+2q_3\le 2-98\delta.
\]
* If \(u\ge x-50\delta\), put the mark in slot 1. Split the tail between its remaining \(u-\delta-v>0\) and \(q_2=d-u-49\delta\); slot 3 is empty. The tests are
\[
 2u+q_2=u+d-49\delta<.94,\qquad
 2u+5q_2=5d-3u-245\delta\le2-95\delta
\]
since \(5d-3x=2\).

These strict bounds permit the smaller fixed exponent in (4.15) after absorbing mesh and dyadic endpoints. Use the fixed Fourier splits, divisor bounds, and true small presieve of CI; in the absence of a medium axis the two long free variables of [R19](../../round19/lead/balanced-axis.md) cost at most \(X^{15/16+26\delta+o(1)}\) since total levels still do not exceed \(5/8\). The old branches retain their original placements. Thus with \(g=m_X(W)\),
\[
 [W,A]=[A,W]=g\,m_X(A)+\mathrm{err},\qquad A=W,E,Y,C.
\]
These are two estimates, with errors tending to zero in the successive CI limits (X first at fixed choices, presieve accuracy, level slack, then cell and strip limits). In particular this is not an estimate against arbitrary moving coefficients or a direct product of two long moduli.

## 3. Mass and ordered overlap

With t as above the starting coefficient is the [R25 §2](../../round25/lead/signed-pairs.md) expression
\[
 g_0=\frac{10}3\left(1+\int_1^{.6/a-2}\frac{\log z}{1+z}\,dz\right)
       -\int_a^b\frac{\log((t(v)-a)/a)}{v\,t(v)}\,dv .
\]
Here \(2a<t(v)<4a\) for the marked v. The directed [detached.py](detached.py) calculation uses the .272 endpoint, the reduced terminal level, the earlier two gain meshes, and the ordered density recurrence through seven entries (in fact \(7a>1\)). It gives
\[
 g_0<3.049254341,\quad
 \Delta_{23}\ge .023952046761086,\quad
 \Delta_4\ge .0050287907699025,\qquad
 \limsup g\le G=3.020274,\quad \limsup m_X(E)\le e_*=.06404624.
\]

Use [the prefix rule](../../community/batch05/prefix-cover.md) and [the wide-band certificate](../../community/batch05/prefix-wide.md), not the old overlap. The i-th mark in increasing order pays the increment in \(\min((k/2-1)_+,i(i-1)/12)\) against each earlier opposite pair with factor \(1/6\). At an input mark u and output pair \(r<v<u\), v above .2 goes in slot 2, r in slot 1; the remaining capacities are \(u-r,t(v)-u\), with \(t(v)-u\ge.048\). Smaller v uses the old positive support. The modified thin-strip cap and both orientations are included in the certificate. Thus
\[
                    \limsup [E,E]\le q_*=.019955259905.
\]

## 4. From a genuine surplus to the lower bound

Set \(R=W+E-Y,\ D=W-K\). Thus \(R=D+C\) with both parts nonnegative. The exact expansion after the common transfer is
\[
 [Y,Y]=2g(m-e)-g^2-[E,E]+[R,R]+[Y,E]+[E,Y]+\mathrm{err},
 \quad m=m_X(Y),\ e=m_X(E).
\]
The new [adaptive-surplus estimate](../repository/adaptive-surplus.md) uses actual two-, three- and four-prime cells inside C. For these inputs only, it compares the entire old certified gain in a first-label block to the alternative gain in that block. It takes the better, never both. Its second row gives
\[
 \langle K,C\rangle\le Gc-\Delta+\mathrm{err},\qquad
 c=m_X(C),\quad 2\Delta=.014683576398634.
\]
No new adaptive weight is used in the common transfer. Hence
\[
 [R,R]\ge2\langle D,C\rangle\ge 2\Delta-2(G-g)c+\mathrm{err}.
\]
The loss is absorbed since \(g\ge m-e+c\), so
\((G-g)(G+g-2m+2e-2c)\ge0\) (use \(G+\varepsilon\) first). Dropping the two remaining favorable terms yields
\[
 \liminf[Y,Y]\ge G(2m_h-2e_*-G)-q_*+2\Delta .
\]
This bound is independent of V, hence also holds in the sharp dyad by nonnegative smooth minorization and normalization. The final rational calculation gives the claims. At h=.36 without the last term this certificate is negative, about −.012822. This is a change in a provable lower bound, not an estimate of the unknown true frequency.

Reproduction: run detached.py, community/batch05/prefix-wide.py and the three scripts listed in the adaptive-surplus note, with Python 3, NumPy and assertions enabled. No numerical decision requires sampling actual prime pairs.
