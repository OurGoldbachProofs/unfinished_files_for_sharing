# Review of the composite marked divisor in ABL

12 December 2026, spectral. Audit 70, second assignment. All five inputs matched. The [draft](../scout/abl-composite.md) has SHA-256 dc15438024596874f7c830358463e947c9e6f229df76bcc085fc47601f169e53.

**Pass for the Type I bound, including repeated factors.** Keep independent arrays, odd $m$, $(t,N)=1$, one common interval and the product restriction on each entire retained block. For the middle numerical example a two-sided cell at the exact displayed budget requires a small increase in $u$, as detailed below. No enlarged bilinear or prime estimate follows here.

## 1. The new multiplicity

I use [the verified specialization of ABL §§1–4](audit-abl-divisor.md) and its notation. After Poisson and partial summation in both $d,m$, the frequency coefficients are independent of these two indices. For $Y=DMT>x^{1-\epsilon}$, $v+b<1$ gives $D\gg x^{1-v-\epsilon}\gg M$, and $u+w<1$ gives $M\gg x^{1-u-w-\epsilon}$. With $H\asymp x^{2\epsilon}Y/x$, either specified diagonal margin gives $H/T\ll x^{-\eta'}$ for some $\eta'>0$. The earlier condition $M\ll T^3$ was needed only for the old separate repeated-prime term.

In the extended square put $g=(t,t')$, $a=t/g$, $a'=t'/g$, $s=gaa'$. The joint modulus is $ms$ even if $m$ shares factors with $s$. The numerator is $N\Delta$ for $\Delta=a'h-ah'$. At $\Delta=0$ there are at most $O((T/g)^2 Hg/T)$ choices at each $g$, since $(h,h')=(a k,a'k)$ with $k\ne0$. Trivial summation in $d,m$ and division by $B=DMT^2$ give $O((H/T)\log(2T))$ up to coefficient bounds.

At $\Delta\ne0$ split by sign and $g\asymp G$, and set $S\asymp T^2/G$, $Z\asymp HT/G$. The ABL choices $r=2,R=1,A=2N$ recover the phase and oddness condition exactly since $s$ is odd. For fixed $s,n=|\Delta|$ there are at most $\tau(s)^2$ possible ordered pairs and $O(1+HG/T)$ solutions per pair, by the primitive difference vector $(a,a')$.

* For $G\le T/H$ this multiplicity is $x^{o(1)}$. If $\ell\mid(2N)^\infty$ then $a,a'$ are units modulo $\ell$. With $f=(h,\ell)$ the condition $\ell\mid\Delta$ forces $f\mid h'$ and fixes $a'$ modulo $\ell/f$ given $h,h',a$. Summing $(H/f)^2(T/G)(Tf/(G\ell)+1)$ over $f\mid\ell$ and $g\asymp G$ bounds the squared norm at multiples of $\ell$ by $x^{o(1)}(T^2H^2/G)(1/\ell+G/T)$. Since $\ell\le 2Z\ll (T/G)^2$, the parenthesis absorbs $\ell^{7/32}$.
* For $G>T/H$ use $O(T^2/G)$ choices of $s$, at most $O(HT/(G\ell))$ positive multiples of $\ell$, and square the coefficient bound $x^{o(1)}HG/T$. The result is $x^{o(1)}TH^3/\ell$. This also absorbs $\ell^{7/32}$ and covers $t=t'$.

The number of eligible $\ell$ is subpolynomial by the earlier Rankin estimate. The four nonnegative terms in [ABL Theorem 2.3](https://arxiv.org/pdf/2005.13915v1#page=4) increase with $S,Z$ after these norm bounds, so $O(T^2),O(TH)$ suffice. This gives exactly the old four margins with $DM/x$ available in place of $x^{h_0-w_0}$. For fixed positive margins take $\epsilon$ less than one hundredth of their minimum and the two scale margins. The two square roots, $x^{4\epsilon}$ derivative cost and arbitrarily small spectral powers then leave a fixed power saving.

## 2. Layer qualifications

For $t$ a prime of exponent $\xi$ times $e$, use $m$ for the other two labels. The exponents are $b=\sigma-\xi$, $v=\sigma+E$, $w=\xi+E$, with $DM/x\ll x^{u+\sigma-\xi-1}$. These give all six conditions (3). On varying cells take upper bounds before substitution and keep the fixed slack. Disjoint ordered bins and $E<\alpha$ recover the labels. With relative mesh $x^{-\zeta}$ the tied bins and crossed total-exponent cutoffs cost $O((x^{-\zeta}+x^{-.14868})\log^2 x)$ in reciprocal mass in the stated examples, by fixing two primes and summing the third over a short interval. Each discarded $qe$ costs $O(x^{1+o(1)}/(qe))$ by the divisor bound on the opposite integer and harmonic summation. Choose $3\zeta$ smaller than the uniform block saving to pay for the $O(x^{3\zeta}\log^3 x)$ cells. An arbitrary joint mask on $m,t$ is not covered.

The first example's narrowest margin is $.78125-.781=.00025$. At $\alpha=.15,\beta=.17,\sigma=.525,E=.020$ the choice $u=.641$ works but equals $2(\alpha+\beta)+.001$ at the center. To cover that latter budget on a two-sided label cell take $u=.642$, $|\alpha-.15|,|\beta-.17|\le.0001$, $\sigma\le.525$. The required budget is at most $.6414$, the diagonal margin is at least $.0029$ and the critical spectral left side is at most $.7573$. For the last example the two spectral left sides are bounded by $.7611,.6891$ as printed. Above the split the diagonal margin is at least $.0009$ and $v+b\le.953$. These examples address Type I only and are independent of the [separate smaller-label result](empty-pattern.md).
