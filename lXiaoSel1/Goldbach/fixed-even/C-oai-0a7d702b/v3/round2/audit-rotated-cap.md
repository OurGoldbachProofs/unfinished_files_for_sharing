# Rotating the subtracted prime, independent paper audit

12 December 2026. Reviewer nt_scout, second assignment of audit 59. All five pinned hashes matched. The reviewed [rotated cap](../scout/rotated-cap.md) has SHA-256 fea046640016f25dd9469914989fd39c43258494cb2d287e42f6f17d36d3ff90. The [numerical grid](../scout/rotated-cap.py) is assigned to a separate reviewer.

**Verdict.** The two rotations, their applicability across fixed regions, and the passage from the stated grid gains to the claimed envelope pass on paper. This is an implication from K5 Proposition 7.1 and the standard sieve and prime-counting inputs. I do not independently certify the preprint's internal dispersion proof or recompute the grid. Sections 2–3 below give direct splits also for the old level and initial upper sieve. These make all three positions usable with the same dispersion input.

## 1. Exact source conditions and prime boxes

I checked the saved K5 source, lines 1633–1698 for [Proposition 7.1, printed p. 18](https://zenodo.org/records/24956994/files/A-prime-plus-a-product-of-two-or-three-large-primes.pdf#page=18) and the local Iwaniec scan, printed pp. 308–309, SHA-256 a6a962b15345953fe522160e0323df2bee9b29a93102c9fba2ad2c9b047d70e9. Theorem 1 is on the right half of [scan page 2](https://matwbn.icm.edu.pl/ksiazki/aa/aa37/aa37127.pdf#page=2). It gives upper and lower bounds for $D=D_1D_2$, $D_i>1$ and $2\le z\le D^{1/2}$. For fixed $0<\rho<1/3$ its remainders are signed sums of fewer than $\exp(8\rho^{-3})$ separated products with unit-bounded coefficients depending at most on $D_1,D_2,\rho$. The final sentence permits the joint restriction $mn\mid P_{\mathcal P}(z)$. Strict endpoints $m<D_1,n<D_2$ cause no change after zero extension.

Sort the five prime factors and use half-open intervals $(H,(1+1/L)H]$ as in [the paired-prime calculation](../scout/paired-prime-cap.md). For five distinct interval labels all comparisons between factors are automatic. Dropping the radial and shape restrictions after retaining the boxes gives exactly the same rectangle of products for each designation of a single prime. Unique factorization gives multiplicity one, and the complementary four-prime indicator is one-bounded. Each factor exceeds $x^{.14}$. The selected prime interval lies in $(P,2P]$ and the four-prime support in $(M,2M]$, with $X=PM\asymp x$, independent of the selection. Every exponent $p=\log P/\log X$ differs from the normalized coordinate of a genuine tuple meeting the box by $O(1/L)$. The prime arrays satisfy K5's uniform Siegel–Walfisz and roughness conditions by its statement preceding Proposition 7.1. The moving residue $N=2x$ obeys $0<N\le X(\log X)^2$ for large $x$.

Radial enlargement moves the product endpoints by relative $O(1/L)$ and shape enlargement by $O(1/L)$ on a finite polytope partition. As in [the earlier window §§2.1–2.2](../scout/k5-window.md), the harmonic prime count for all boxes is at most $(V_5(U)+o_U(1))\Pi$ and the number of boxes is $O(L^{10})$. Boxes of cardinality at most $x^{.21}$ cost $o(\Pi)$ even with a log weight. Repeated interval labels are confined to vanishing strips about tie planes. The old $3.443$ bound on a fixed strip followed by shrinking the strip suffices. Alternatively the initial upper sieve in §2 below alone gives a fixed finite coefficient on such strips. For that coarse use designate the smallest prime, keep the other four internally ordered, drop the order across the split and allow multiplicity at most five by the choice of designated factor. The strip has harmonic volume tending to zero. Thus those boxes need no rotation or additional preprint input.

Take $\mathcal P$ to be primes outside $N$. The dimension-one weights $\omega(r^a)=r/(r-1)$ for $r\in\mathcal P$ and zero otherwise give the usual $1/(r-1)$ local proportions. Prime two is absent. The inverse product condition follows by comparison with all odd primes and the convergent correction $\prod_{r\ge w,r>2}(1+1/[r(r-2)])=1+O(1/w)$. At each included prime the sum over exponents $a\ge2$ is $1/(r-1)^2$. Hence both conditions on p. 308 have absolute constants and the sieve error in braces is $O(\rho)+o_\rho(1)$ for $D$ a fixed positive power of $X$. Uniformly on the needed range,
\[
 V_N(z)=(1+o(1))S(N)e^{-\gamma}/\log z ,
\]
by Mertens with the excluded-prime correction and relative tail $O((1+L)/z)$.

## 2. Initial sieve and the unrotated level

Write $i,j,k$ for upper exponents of the three modulus positions. The four tests are $i\le p-\eta$ and
\[
 \begin{aligned}
 E_2&=2p+j+2k\le1-8\eta,\\
 E_3&=7/32+p+i+5j+2k\le2-15\eta,\\
 E_4&=2p+i+4j+3k\le2-15\eta,
 \end{aligned}
\]
allowing an additional $O(1/L)$ in the third for $N\asymp X$. Upper support bounds suffice for all smaller dyadic scales.

For the initial upper sieve one may retain the prior [absolute-remainder argument](audit-k5-window.md). A direct alternative from Proposition 7.1 uses the smallest prime with $p\in[.148,.2]+O(1/L)$ and the middle modulus fixed at one, on scale $1/2$. Choose
\[
  (i,j,k)=(p-2\eta,0,.49-p+2\eta).
\]
Then $(E_2,E_3,E_4)=(.98+4\eta,1.19875+2\eta,1.47+4\eta)$. These satisfy the tests with strict slack for sufficiently small $\eta$. Both free ranges are positive powers. Use Iwaniec (7) and (9) with $D=X^{.49}$, $z_s=x^\sigma$, where $\sigma<1/9$ is fixed, giving the same limiting upper function $F(.49/\sigma)$ as in the draft's cited argument. The separated remainders are covered by §4 below with the middle modulus fixed.

For the lower sieve put $Q=X^t$, $u=1/t$ and $z_t=x^{25/128}L^{-4}$. Keep full intervals $[Q,(1+L^{-4})Q)$ between $z_s$ and $z_t$ as in the cited calculation. Thus $t\le25/128$ for large $x$. Put $d_0=(1-t)/2$. The unrotated choice with the middle position occupied by $\ell$ is
\[
 (i,j,k)=(p,t,d_0-p),\qquad p\in[.148,.2]+O(1/L).
\]
It gives
\[
 E_2=1,\qquad E_3=1+7/32+4t\le2,\qquad
 E_4=3/2+5t/2\le509/256.
\]
Decrease $i$ by $2\eta$ and $k$ by $38\eta$. This gives reductions $(76,78,116)\eta$ in the three exponents and the first test follows immediately. Both free ranges remain positive powers. The level $X^{d_0-40\eta}$ has the same limit as the previous one when $\eta\downarrow0$ at fixed $\sigma$. This directly recovers the baseline without separately requiring Proposition 5.3. It also supplies the fallback on every cell where a new option is unused.


## 3. The two rotations

Only use $128/25\le u\le9$. In position one take $i=t$, $j+k=d_1$. Solving $E_2=1$, $E_3=2$ gives
\[
 d_1=153/256-7p/8-t/8,\quad
 j=25/128+(p-t)/4,\quad k=103/256-9p/8+t/8.
\]
Substitution gives $E_4=509/256-3(p-t)/8<2$. With $.148\le p\le.1775$ one has $.21<k<.27$. If the limiting level exceeds $4t$, reduce $j$ to reach $4t$. This keeps both free exponents positive since $4t\ge4/9$. Now reducing $j$ by a further $40\eta$ drops the three exponents by $(40,200,160)\eta$. For the first constraint the integer gate $na>TU$ on a cell with $p\ge a/T$ and $u\ge n/U$ gives
\[
 p-t\ge a/T-U/n\ge1/(Tn)\ge1/(20000\cdot9000)
\]
in the limiting geometry. Choose $\eta$ smaller than one tenth of this positive bound and then $x$ sufficiently large. This also covers the $O(1/L)$ from the boxes and from converting a prescribed prime interval to its dyadic range. The gate permits a very small fixed $\eta$, with no assertion about effective starting size.

In position three take $i=p$, $k=t$, $j=d_3-p$. The three tests become
\[
 p+d_3+2t\le1,\quad 7/32-3p+5d_3+2t\le2,\quad
 -p+4d_3+3t\le2.
\]
They give the three upper bounds in (3) of the draft exactly. On $.220\le p\le.314$ retain this option only if its capped value is at least $d_0$. Since $d_0\ge103/256$ and $4t\ge4/9$, the free ranges then have exponents at least $.220$ and $103/256-.314$ respectively, before vanishing endpoint shifts. The adjustment $i\mapsto i-2\eta$, $j\mapsto j-38\eta$ reduces $(E_2,E_3,E_4)$ by $(38,192,154)\eta$ and pays for the first constraint as well.

For either rotation the capped limiting exponent is at least $d_0$ whenever an improvement is used. Thus the lower parameter after losses satisfies
\[
 \frac{\log D}{\log Q}\ge(u-1)/2-40\eta u\ge2.06-360\eta>2 .
\]
The same lower threshold holds for the fallback, since $(u-1)/2-40\eta u$ is increasing for sufficiently small $\eta$. The cap $4t$ is only used on the improved interval, where the baseline parameter is already at most four. Hence Iwaniec's range $Q\le D^{1/2}$ holds everywhere.

## 4. Buchstab subtraction, separation and the large common divisor

For each fixed product rectangle with $C$ products, the multiset $\mathcal B$ consists of the corresponding positive $N-vw$. Every prime being counted survives at $z_t$. Buchstab subtracts the counts of multiples of $\ell$ surviving through $\ell$, where $\ell\in\mathcal P$. Leaving out a final incomplete prime interval weakens the subtraction. Replacing the sifting threshold $\ell$ by $Q$ requires paying same-interval pairs of distinct primes dividing the product difference. For fixed $\sigma$, Brun–Titchmarsh gives harmonic weight $O_\sigma(L^{-5})$ per interval. With $O(L^5)$ intervals the total error over all boxes is $O_\sigma(xL^{-5}+z_t^2)=o(x/L^2)$ by bounded representation multiplicity. This is valid when the selected factor varies with $Q$ since the underlying products do not change.

At fixed $Q$ choose a single rotation and two free ranges for the entire prime interval. Iwaniec (8), (9) with those two ranges and $z=Q$ have the same coefficients for all $\ell$ in it. Equivalently apply the theorem once to the multiset union of all the $\mathcal B_\ell$ with multiplicity. Its main mass is $C\sum_\ell1/(\ell-1)$, and the joint divisor condition $mn\mid P_{\mathcal P}(Q)$ implies $(mn,\ell)=1$. The resulting remainder is the sum over $\ell$ of the remainders with main term $C/[(\ell-1)\varphi(mn)]$. No uniformity in an arbitrary sign chosen separately for each $\ell$ is needed.

For $q=\ell mn$ the signed remainder before adjustment differs from K5's $\Delta(q)$ by
\[
 -\frac1{\varphi(q)}\sum_{(vw,q)>1}\alpha_v\beta_w.
\]
For each contributing product, all of its at most five prime divisors are above $x^{.14}$. Since $\varphi(ab)\ge\varphi(a)\varphi(b)$ and $\sum_{k\le X}1/\varphi(k)\ll\log(2X)$, the total absolute adjustment per box and interval is $O(XL^3 x^{-.14})$. Only this correction is summed absolutely at this step.

Impose $m,n\mid P_{\mathcal P}(Q)$ individually and expand the remaining coprimality by $\sum_{e\mid(m,n)}\mu(e)$. For fixed $e$ the two divisibility restrictions separate. The $\ell$ array is an interval of primes outside $N$ in the required position. All arrays are one-bounded, and the condition on each modulus variable is coprimality to $N$, with no mutual coprimality hypothesis in the cited K5 statement. Square moduli that appear during expansion are therefore permissible. The prime interval can be placed in a dyadic support with lower endpoint just below $Q$ to include $\ell=Q$ when necessary. The free variables split into $O(L^2)$ dyadic pairs, starting at scale $1/2$. Apply K5 only to these signed sums, taking its fixed saving exponent large enough for all $e\le L^{A+8}$, dyadic pairs, boxes and intervals.

For the remaining terms, all three choices satisfy $q\ll X^{153/256}$ before losses. Indeed their limiting total exponents are bounded as follows.
\[
 \begin{aligned}
 t+d_1&=153/256-7(p-t)/8,\\
 t+d_0&=(1+t)/2\le153/256,\\
 t+d_3&\le\min\{1-(p+t),57/160+3(p+t)/5\}\le153/256 .
 \end{aligned}
\]
For the last inequality the affine functions meet at $p+t=103/256$. The initial upper sieve has the smaller total $.49$. Bounded multiplicity of the product support gives $|\Delta(q)|\ll X/q+1+X/\varphi(q)\ll X/\varphi(q)$. Writing $m=em',n=en'$ and using $\varphi(e^2)=e\varphi(e)$, the tail is at most
\[
 O\!\left(XL^3\sum_{e>L^{A+8}}\frac1{e\varphi(e)}\right)
       \ll_A XL^{-A}.
\]
The last step follows by dyadic summation of the reciprocal totients. This argument also treats the initial upper sieve by replacing the prime array with the fixed modulus one.


## 5. Coefficient, endpoints and domain coverage

At fixed $\sigma,\eta,\rho$ let $x$ tend to infinity first. The lower main term includes $V_N(Q)\sim S(N)e^{-\gamma}/\log Q$ and the prime weight $1/(\ell-1)$. Prime harmonic summation with $u=\log X/\log Q$ gives $du/u$ in reversed order. The local factor contributes $u/\log X$, so the gain integrates against $du$, without another factor of $u$ or $1/u$. Excluded primes of $N$ have negligible harmonic mass. On each cell one may retain the old level or select one of the two new levels. The same subtracted interval cannot be used twice. For a fixed finite grid, omitting vanishing strips at $p$ and $u$ endpoints has zero limiting cost. All exponent conversions use $X\asymp x$ and the same product of five lower endpoints.

Let $\rho,\eta\downarrow0$ next at fixed $\sigma$, then $\sigma\downarrow0$. The lower sieve error from fixed accuracy is $O(\rho/\sigma)$ before the second limit. The prime weight is bounded by $(L+O(1))/S(N)$ on the retained support. With no improvement the resulting coefficient is the one checked in [the prior window audit §4](audit-k5-window.md),
\[
 K_0=e^{-\gamma}\left(128/25+2\int_{103/50}^\infty(1-f(s))\,ds\right)<3.443.
\]
On $128/25\le u\le9$ the baseline argument $s_0=(u-1)/2$ belongs to $[2.06,4]$. Iwaniec's formula gives $G(s)=e^{-\gamma}f(s)=2\log(s-1)/s$ there, increasing because $s/(s-1)-\log(s-1)\ge4/3-\log3>0$. The alternatives are $d_1/t$ and $d_3/t$ capped at four, exactly the formulas in the draft. Taking a fixed-cell lower bound on their best $G$ value and an upper bound on the old $G$ value gives a lower bound on the additional subtraction. If the difference is nonpositive simply retain the old choice. This also explains why a clipped value of two is harmless for an ineligible or very small alternative. The certificate's rule chooses the maximum of the two valid lower candidate arguments on that cell before comparing with the old one.

The geometry of the cases is complete. The lowest-coordinate grid covers $[.148,.1715]$. Independently the largest-coordinate grid covers $[.220,.290]$. When the largest coordinate is at least $.290$ and the smallest is at least $.1715$, the smallest is at most $.1775$ and the largest at most $1-4(.1715)=.314$. In a smallest-coordinate cell with lower endpoint $a/T$, the full remaining range of the largest lies in $[.290,1-4a/T]$, as used for the combined option. In the uncovered central region write $m=\min_i t_i$ and $b=\max_i t_i$. Then
\[
 .378625\le .25+.75m\le m+b\le .25+.75b\le .415,
\]
since $b\ge(1-m)/4$ and $m\le(1-b)/4$. The selected pair is in the qualifying interval of [the paired estimate](../scout/paired-prime-cap.md), and the minimum denominator on this narrower interval is at least $.583425$. Thus the resulting coefficient is below $3.429$. Except for null faces, these cases exhaust the simplex. They do not require all pair sums to be below half.

Subject to the separately audited grid gains above $.014$ on the first three cases, $K_0<3.443$ yields the common upper bound $3.429$. The listed smaller caps use the same calculation on their individual intervals. To combine with the pair-dependent coefficients, partition the sorted simplex by the fixed bins and the active affine branches for the ten pair sums, then refine by a fixed mesh and use an upper coefficient on each piece. Symmetrize the pieces. The boundaries are contained in finitely many null hyperplanes at each stage, and the bounded coefficients on the continuous branches converge under refinement. Taking the large-$x$ limit at each fixed stage proves the integrated minimum on every stated fixed polytope union, including any further fixed $R=0$ restriction. The argument supplies neither an asymptotic formula nor an arbitrary signed prime discrepancy estimate.
