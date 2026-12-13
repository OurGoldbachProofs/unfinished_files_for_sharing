# Independent review of the rectangular exponent .561

12 December 2026, spectral. Audit 77, first assignment. Both frozen file hashes matched. The [reviewed note](../scout/rectangular-561.md) has SHA-256 4de1d37af8d861443a3635ce978745b682a75a0298cffe1ed824eb973cfce2ba.

**Paper pass for (1) as stated.** The four arrays can be complex, divisor-bounded and supported on arbitrary integers in their respective ranges, including overlapping prime factors. The interval is common to all terms. The two external estimates are ABL Theorem 2.3, lines 263–310 and K5 Proposition 7.1, lines 1633–1698, the latter a preprint. I checked their use with the [ABL specialization](audit-abl-divisor.md), [composite extension](audit-abl-composite.md) and [section 7 review](audit-k5-section7.md). This is a deduction using those inputs.

## 1. Type I on all blocks

Write $t=b$, $m=ace$. The mask $(mt,N)=1$ factors, so the $t$ weight remains separate. In every sub-convolution each input index divides the output $j$, hence even the sum of absolute representation weights is bounded by $\tau(j)^B$ with $B=4\lceil C\rceil+4$. This is $x^{o(1)}$ uniformly, sufficient for Type I.

Use $D,M,T$ for the local scales of $d,m,t$, and $Y=DMT$. For $t\le x^{.001}$ the summed unit endpoint errors cost $x^{.630+.367+.001+o(1)}$. For the remaining blocks use a smoothing width $x^{1-\delta}$ with $\delta=10^{-5}$. At either edge the incidence count per integer is $x^{o(1)}$ by the divisor bound on $v$ and $N-v$, both comparable to $x$. The main-term edge cost follows by harmonic summation. This also handles an interval shorter than twice that width. For $Y\le x^{1-\delta}$ use bounded variation in each class. Otherwise
\[
 D\gg x^{.439-\delta},\qquad M\gg x^{.176-\delta},
 \qquad M\ll x^{.367},\qquad DM\ll x^{.997}.
\]
In particular $D\gg M$ and $H/T\ll x^{-.003+2\delta}$ for $H=\lceil x^{2\delta}Y/x\rceil$. A minimum $t$ exponent exceeding $.191$ is unnecessary.

For clarity, the phase after Poisson, partial summation in both $d,m$ and the Cauchy square is $e_{ms}(N\Delta\bar d)$, with $s=[t,t']$, $g=(t,t')$, $\Delta=(t'h-th')/g$. Here $[\, ,\,]$ denotes lcm. For $\Delta=0$ the normalized count is $O(x^{o(1)}H/T)$ by summing $(T/g)^2 Hg/T$ over $g$. For $\Delta\ne0$ the ABL assignment $q=1,r=2,R=1,A=2N,c=m$ imposes exactly $(d,ms)=1$ and odd $m$ since $s$ is odd. Common factors of $m,s$ are harmless. For $g\asymp G$ the coefficient norm squared on multiples of $\ell\mid (2N)^\infty$ is, up to subpower factors,
\[
 \ll
 \begin{cases}
 T^2H^2G^{-1}(\ell^{-1}+G/T),&G\le T/H,\\
 TH^3/\ell,&G>T/H .
 \end{cases}
\]
Indeed the multiplicity for fixed $s,\Delta$ is at most $\tau(s)^2 O(1+HG/T)$. In the first case fix $f=(h,\ell)$, so $f\mid h'$ and $t'/g$ is fixed modulo $\ell/f$ by $t/g,h,h'$. In the second case square the multiplicity and count possible $s$ and nonzero multiples of $\ell$ in $|\Delta|\ll HT/G$. Both estimates absorb $\ell^{7/32}$ since $\ell\ll (T/G)^2$ in the first case. Summing eligible $\ell$ costs $x^{o(1)}$ by Rankin.

With normalization $(DMT^2)^2$ for the squared off-diagonal sum, ABL therefore gives the three bounds
\[
 x^{-25/32+4\delta}T^3H,\qquad TH^2/D,\qquad H^3/(M^2T)
\]
up to arbitrarily small powers. After substituting $H\asymp x^{2\delta}DMT/x$, the scale monomials are $DMT^4, DM^2T^3, D^3MT^2$, all increasing in all variables. The respective exponents at the simultaneous maxima are $-.00825+6\delta,-.054+4\delta,-.355+6\delta$. The diagonal and off-diagonal savings after Cauchy, the latter also after the ABL square root, exceed $.0014$ after the $4\delta$ partial summation loss and before arbitrarily small powers. Thus the edges, tails and logarithmic block counts permit for instance $O_C(x^{.999995})$ overall.

For $(d,q)=1$, inclusion-exclusion on $v/d$ in the comparator gives $|I|/(dq)+O(\tau(q)/\varphi(q))$. Both sides vanish for $(d,q)>1$. The total endpoint cost is $O_C(x^{.630}L^{O_C(1)})$ using $q/\varphi(q)\le\tau(q)$. This proves (2).

## 2. Bilinear conditions and truncations

For $X=PM\asymp x$, $N=2x\le X\log^2X$ eventually. In millionths, if the row endpoints are $l,h$ and the slot caps are $i,j,k$, the four worst margins are
\[
 l-i,\quad 10^6-2h-j-2k,\quad1781250-h-i-5j-2k,\quad
 2000000-2h-i-4j-3k .
\]
The first minimum uses the smallest $P$, the other three use the largest $P$, and each occurs at the upper slot caps. This covers the full ranges of real parameters. The $1781250$ accounts for the residue factor $N^{7/32}$. My exact calculation below from the two tables gives

| rows | respective column minima | union of closed intervals in millionths |
|---|---|---|
| 11 | 10, 1000, 150, 28800 | [10,82000], [120100,282000], [314100,419000] |
| 8 in the earlier cell | 10, 1700, 28950, 59800 | [10,90000], [140300,282000], [295000,429000] |

All four losses $.1,.8,1.5,1.5$ in these units and $O(1/L)$ changes of scale fit eventually. The singleton one is in $(1/2,1]$. K5 requires each slot to be coprime to $N$ and imposes no pairwise restriction among them. For the earlier cell with arbitrary integer weights use $u=.592$, $m=bce$, $t=a$. Then $\log_x(DM)\le.98530+o(1)$, $v+b_{\rm mod}=.9267$, $u+w=.73210$, and the three spectral margins are $.23555,.20110,.55050$. Small $t$ costs $x^{.98630+o(1)}$.

Reproduce the table check in the v3 directory.

~~~python
from decimal import Decimal
from pathlib import Path
def check(path, caps, scale):
    a,b,c,e = caps
    cap = {'1':0, 'a':a, 'b':b, 'c':c, 'e':e}
    bounds = []
    intervals = []
    for line in Path(path).read_text(encoding='utf8').splitlines():
        if not line.startswith(('| 0.', '| .')):
            continue
        s,I,J,K,row = (z.strip() for z in line.split('|')[1:-1])
        assert sorted((I+J+K).replace('1','')) == sorted('abce')
        i,j,k = (sum(cap[t] for t in z) for z in [I,J,K])
        l,h = (int(Decimal(t)*10**6) for t in s.replace(' to ',chr(8211)).split(chr(8211)))
        v = [l-i,10**6-2*h-j-2*k,1781250-h-i-5*j-2*k,2*10**6-2*h-i-4*j-3*k]
        assert v == [scale*int(m) for m in row.split(',')]
        bounds.append(v)
        if intervals and intervals[-1][1] == l:
            intervals[-1][1]=h
        else:
            intervals.append([l,h])
    print(len(bounds), list(map(min,zip(*bounds))),intervals)
check('scout/rectangular-561.md',[120000,194000,206000,41000],1)
check('round2/empty-pattern.md',[140100,154100,206200,33000],10)
~~~

Each row partitions the four labels. Removing slot coefficients with $\tau(q_i)>L^D$ separately leaves three independent arrays. For a removed tuple, $\tau(q)\ge\tau(q_i)$ even with overlap. Consequently its aggregate absolute weight at fixed $q$ is at most $L^{-D}\tau(q)^{B+1}$. For the two terms of $F(v)$ the resulting pointwise loss is bounded by
\[
 L^{-D}\left(\tau(N-v)^{B+2}+\sum_{q\le x^{.561}}\tau(q)^{B+2}/q\right).
\]
After allowing $\tau(v)$ representations in a bilinear rectangle the cost is $x L^{-D+O_C(1)}$, by Cauchy and fixed divisor moments. This argument concerns the original $v\in I$ only. Each retained slot may be divided by $L^{BD}$ and its dyads summed at a total cost $O(L^{3BD+3})$. Choose $D$ after the desired saving per rectangle, then the K5 saving after $D$. No subpower bound is substituted for a logarithmic loss.

## 3. Presieving and final deletion

For every fixed $k$, Cauchy on the separate moments of $\tau(v)$ and $\tau(N-v)$ gives $\sum_{v\in I}\tau(v)^k|F(v)|^2\ll x L^{O_{k,C}(1)}$. Thus a set of size $\ll xL^{-K}$ with multiplicities $\ll\tau(v)^2$ costs $\ll x L^{-K/2+O_C(1)}$.

I checked the [stopping calculation](stopped-presieve.md) with these moments. The short prefix joined to $d$ is uniquely recoverable by size of its prime factors and has exponent at most $.6295$. For the crossing prefix $f=ar$ use local $a$ for its part supported on primes $\le Z=x^{2/(\log L)^3}$. The part $a>x^{.0001}$ costs $\ll xL\exp(-.00005(\log L)^3+O(\log L))$ incidences. Otherwise $r$ has exponent between $.0004$ and $.00051$. Join $a$ to $v/f$ so that the product scale is retained. The restricted Möbius array on $r$ meets K5 by freezing all but the largest prime. The remaining interval has prime scale $\ge Z/2$, and summing reciprocal frozen products costs $O(L)$. This suffices for fixed uniform Siegel–Walfisz data with arbitrary log saving. The second coefficient is truncated by its divisor count, independently of the modulus slots.

With mesh $\omega=L^{-J}$ the product endpoints, prefix tests, ordering ties and cofactor truncation have total unweighted exceptional support
\[
 \ll xL^2(\omega+Z^{-1}+x^{-.0005})+x^{.00051}+xL^{4-J}.
\]
These are the [global strip counts](../scout/audit-stopped-presieve.md) before weighting. Each prefix is a divisor of $v$ with a unique splitting. Removal of a prime in $[x^{.00001},x^{.082})$ uses the reciprocal of one plus the number of such distinct primes in its cofactor, since the prime divides no allowed $d$. This step adds $O(\omega xL+x^{.082}+x^{1-.00001})$ exceptional incidences including squares. The coefficient $W$ is bounded by $2^{12}$ throughout since $13(.082)>1$. Hence (3) follows by choosing $J$ large for the weighted errors and increasing the bilinear saving for the polynomial number of rectangles.

The mixed and double-middle terms of $H$ use divisor exponents at most $.4342,.6282$. For the root test the global boundary $v=pm$, $|p-m|\ll\omega\sqrt{x}+1$ costs $O(\omega x+\sqrt{x})$ integers. In the subsequent deletion count ordered prime tuples with $k\le12$ and divide by $k!$. Allow repeated factors with $O(x^{1-.082})$ exceptional integers. Every subproduct boundary has at most $O(x\omega+x^{1-\theta})$ integers by counting multiples in the exponent-$\theta$ strip. These global bounds permit the same moment argument. Each retained box fixes $H$ and the eligible subset, with full Cartesian groups. Their coefficients have multiplicity bounded by $12!$. Fixing all but one prime of the chosen group gives uniform Siegel–Walfisz data by the prime interval bound at scales $\gg x^{.082}$ and harmonic summation. Thus no joint cutoff enters K5.

Finally, two small factors are excluded by their sum. Every small-middle sum is at least $.419$. With no large factor only one small and three middle could reach total exponent $1+O(1/L)$, and those would cost at least $1.0168$. With two large factors no middle fits. Without a small factor $h=1$ by squarefreeness and the upper exponent $.581+O(1/L)$. With a small factor $h=0$ since the complementary product has exponent at least $.501$. For a single large factor the four possible composite pairs $(i,j)=(1,0),(0,1),(0,2),(1,1)$ give $h=0,0,0,1$ respectively. In the last case its exponent is between $.5658$ and $.581+O(1/L)$. These strict bounds cover all endpoint equalities. Hence $H$ vanishes on every residual composite and is one on primes. Uniform partial summation and the ordinary PNT give (1), with $(p,q)=1$ automatic on primes.

One free phase can take the absolute value after the three other sums. Joint signs on all moduli are outside the argument. Three primes above $x^{.14868}$ with product above $x^{.5}$ cannot fit the four slots, since $a=e=1$ would force exponent at most $.400$. The fixed-even Goldbach obligation remains open.
