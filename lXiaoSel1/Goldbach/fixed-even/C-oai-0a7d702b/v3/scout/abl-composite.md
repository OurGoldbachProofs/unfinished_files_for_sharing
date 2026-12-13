# ABL with a composite factor and a variable three-prime layer

12 December 2026. Paper extension of [abl-divisor](abl-divisor.md) for review. The external estimate is the same [Assing–Blomer–Li Theorem 2.3, pp. 4–5](https://arxiv.org/pdf/2005.13915v1#page=4). Both the prime-label ordering and a sharp cutoff on their combined exponent can be retained.

## 1. General condition

Let $N=2x$ be even. For fixed $u,v,b,w_0,w>0$ assume
\[
 \begin{gathered}
    d\le x^u,\quad m\le x^b,\quad x^{w_0}\le t\le x^w,\quad
    m\ {\rm odd},\quad (t,N)=1,\\
    mt\le x^v,\qquad
    v+b<1,\quad u+w<1,\\
    h_0=u+v-1 < w_0,\qquad
    h_0+3w<25/32,\qquad u+2v+w<2,\qquad 3u+v+w<3 .
 \end{gathered}                                                         \tag{1}
\]
Here $mt\le x^v$ must hold across the Cartesian support of the two arrays. The same proof works blockwise if $MT\ll x^v$ on every retained dyadic block. Then [abl-divisor (1)](abl-divisor.md) holds for arbitrary independent $x^{o(1)}$-bounded arrays on these indices, with $t$ allowed to be composite. It also suffices for the first strict inequality on $h_0$ to have $DM\ll x^{1-\eta}$ on each retained block for fixed $\eta>0$, since $H/T\ll x^{2\epsilon}DM/x$.

## 2. Proof of the extension

Proceed through [abl-divisor §2](abl-divisor.md) with exactly the same smoothing, partial summation in $d,m$, Cauchy in $(d,m)$, and smooth extension of the nonnegative square over $d$ and odd $m$. Conditions $v+b<1$ and $u+w<1$ ensure $D\gg M$ and both variables are polynomially large on retained blocks. Write $H=\lceil x^{2\epsilon}DMT/x\rceil$ for the dual cutoff and $B=DMT^2$ for the normalization of the expanded square. For **all** $t,t'$ set
\[
       t=ga,\quad t'=ga',\quad (a,a')=1,\quad
       s=gaa'=[t,t'],\qquad \Delta=a'h-ah'.
\]
Brackets denote least common multiple. The combined phase is $e_{ms}(N\Delta\bar d)$ with $(d,ms)=1$. Terms with $\Delta=0$ have $(h,h')=(a\ell,a'\ell)$ with a nonzero integer $\ell$. For each $g$ there are $O((T/g)^2 Hg/T)$ such quadruples. Their normalized total is $O(x^{o(1)}H/T)$, including repeated $t$ and all other coincidences.

For $\Delta\ne0$ separate the signs, split $g\asymp G$ dyadically, and take $S\asymp T^2/G,\ Z_1\asymp HT/G$ for the ABL modulus slot and frequency limit. Split $s$ into a bounded number of ABL dyads within this range. Use exactly $r=2,\ R=1,\ a_{\rm ABL}=2N,\ q_{\rm ABL}=1$ as in [abl-divisor §3](abl-divisor.md). In particular all primes of $s$ are odd and no condition of coprimality between $m$ and $s$ is needed. For this block put
\[
 b_{n,2,s}=\sum_{\substack{[t,t']=s,\ (t,t')\asymp G\\a'h-ah'=\pm n}}
             a_{t,h}\overline{a_{t',h'}},
\]
with one fixed sign and conjugating the array when needed. All bounds on the summation indices from the earlier proof are retained. For fixed $s$ there are at most $\tau(s)^2$ pairs $(t,t')$ of divisors. At fixed $t,t',n$, the possible $(h,h')$ differ by multiples of $(a,a')$ and thus number $O(1+HG/T)$. This second multiplicity requires a new argument.

For $\ell\mid(2N)^\infty,\ \ell\le 2Z_1$ put $b^{(\ell)}_{n,2,s}=b_{\ell n,2,s}$. We prove
\[
          \ell^{7/32}\|b^{(\ell)}\|_2^2
               \ll x^{o(1)} T^2 H^2 .                                 \tag{2}
\]
If $G\le T/H$ the multiplicity is $x^{o(1)}$. For fixed $g$, both $a,a'$ are units mod $\ell$. In the test $\ell\mid a'h-ah'$ let $f=(h,\ell)$, so $f\mid h'$. Sum over $O(H^2/f^2)$ pairs of frequencies, $O(T/G)$ choices for $a$ and $O(Tf/(G\ell)+1)$ choices for $a'$, which lies in a single class mod $\ell/f$. After summing over $f\mid\ell$ and $g\asymp G$ this gives
\[
     \|b^{(\ell)}\|_2^2\ll x^{o(1)}\frac{T^2H^2}{G}
                      \left(\frac1\ell+\frac GT\right).
\]
But $\ell\ll HT/G\le(T/G)^2$, so multiplication by $\ell^{7/32}$ is harmless.

If $G>T/H$, there are $O(T^2/G)$ possible $s$ and $O(HT/(G\ell))$ nonzero multiples of $\ell$ in the frequency range. The coefficient bound is $x^{o(1)}HG/T$. Consequently
\[
  \|b^{(\ell)}\|_2^2
    \ll x^{o(1)}\frac{T^2}{G}\frac{HT}{G\ell}
                 \left(\frac{HG}{T}\right)^2
    =x^{o(1)}\frac{H^3T}{\ell}
    \ll x^{o(1)}\frac{H^2T^2}{\ell}.
\]
This proves (2), including $\ell=1$. The number of these $\ell$ is $x^{o(1)}$ by the Rankin bound of [abl-divisor §4](abl-divisor.md). In ABL, all four costs increase with the nonnegative parameters $S,Z_1$. Bound them by $O(T^2),O(TH)$ respectively. Thus [abl-divisor (4)](abl-divisor.md) applies unchanged at each $G$. The logarithmic count of $G$ and all other partitions is absorbed by strict margins in (1). The distinct treatment of repeated primes by Weil in the original proof is unnecessary here.

## 3. Three-prime cells

For ordered prime labels of exponents $\alpha\le\beta\le\chi$ put $\sigma=\alpha+\beta+\chi$. The tested intervals and weights refer to $x$. Use a second sieve with arbitrary independent coefficients on $e\le x^E$ and $(e,N)=1$. Assume the three primes are coprime to $N$ and $E<\alpha$. Choose any one label of exponent $\xi$ and use $t$ equal to that prime times $e$, leaving the other two in $m$. Within separated bins the choice is unique by size. The following cellwise inequalities, with fixed positive margins at all points of the cell, suffice:
\[
 \begin{aligned}
 &2\sigma+E-\xi<1,\qquad u+\xi+E<1,\\
 &u+\sigma-1<\xi,\qquad u+\sigma-1+3\xi+4E<25/32,\\
 &u+2\sigma+\xi+3E<2,\qquad 3u+\sigma+\xi+2E<3.                      \tag{3}
 \end{aligned}
\]
Indeed $b=\sigma-\xi,\ v=\sigma+E,\ w=\xi+E$ in the upper bounds, while $DM\ll x^{u+\sigma-\xi}$ gives the first saving independently of $e$. For nonconstant labels take sufficiently fine cells before substitution. Sharp layer cuts can use the same power-sized savings and thin relative mesh of [abl-layer §2](abl-layer.md) for Type I. The smaller-prime masks in $\lambda_e$ are independent of the other labels.

For example, in the whole range $\alpha>.14868,\ \sigma\le.525$, take $\xi=\alpha\le.175$, $u=.623$, $E=.027$. Then $u+\sigma-1\le .148<.14868$ and
\[
    u+\sigma-1+3\xi+4E\le .781<25/32.
\]
The four other left sides of (3), in their displayed order, are at most $.92832,\ .825,\ 1.929,\ 2.623$. Thus this uniform range includes $.6051$ with a $.020$ cofactor level. Alternatively for $\alpha=.15,\beta=.17,\sigma=.525$, choose $\xi=\beta$ to cover $u=.641,\ E=.020$ with strict slack. This can pay for $2(\alpha+\beta)+.001$ in a sufficiently small cell.

For $u=.6051,\ E=.034,\ \sigma\le.525$ with the same prime floor, one can split at $\alpha=.165$. For $\alpha\le.165$ use (3), with $u+\sigma-1+3\alpha+4E\le.7611$. For $\alpha>.165$ use the smallest prime alone as $t$ and put $e$ with the other two primes in $m$. Then $h_0\le.1641<.165$ and $h_0+3w\le.6891$ with $w=.175$. In this latter case $v+b$ need not be read from (3), since the $e$ is in $m$. Directly $v+b\le .559+(.559-.165)=.953$. The other inequalities of (1) have room as well. These are Type I estimates. A K5 grouping for the good bands on the enlarged layer and bounds for the signed residuals are separate questions.
