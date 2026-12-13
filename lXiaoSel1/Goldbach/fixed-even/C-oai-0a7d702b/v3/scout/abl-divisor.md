# A factored Type I estimate with a secondary sieve of length $x^{.0498}$

12 December 2026. Paper derivation for review. The external spectral estimate is [Assing, Blomer and Li, *Uniform Titchmarsh divisor problems*, Theorem 2.3 pp. 4–5](https://arxiv.org/pdf/2005.13915v1#page=4), local extract lines 263–310, PDF SHA-256 a7a0a12d7c53f69bf267384c1d72a9078f5bdf0c4f3e5d451743f5964af1a357. Its auxiliary-modulus-one specialization with $2\theta=7/32$ is [K5 Lemma 7.2 pp. 18–19](https://zenodo.org/records/24956994/files/A-prime-plus-a-product-of-two-or-three-large-primes.pdf#page=18). For a repeated peeled prime we use [Bettin–Chandee (A.1), p. 28](https://arxiv.org/pdf/1502.00769v1#page=28). No K5 bilinear or Lin spectral assertion is used in this Type I estimate.

## 1. Claim

Take an even integer $N=2x$ and any interval $J\subset[x,3x/2)$. Let $u=.627$,
\[
 v=.55003,\qquad w_0=.20120,\qquad w=.20121,\qquad m_0=.34882=v-w .
\]
Let $|c_d|,|\beta_m|,|\alpha_t|\le x^{o(1)}$ be arbitrary arrays supported on
\[
 d\le x^u,\qquad m\le x^{m_0},\quad m\ {\rm odd},\qquad
 x^{w_0}\le t\le x^w,\quad t\ {\rm prime},\quad (t,N)=1.
\]
The labels are independent. Then for some fixed $\kappa>0$,
\[
 \sum_{(d,mt)=1}c_d\beta_m\alpha_t
 \left(\#\{n\in J:d\mid n,\ mt\mid N-n\}-\frac{|J|}{dmt}\right)
        \ll x^{1-\kappa}.                                                \tag{1}
\]
In particular the direct family with prime bands $[.149,.14901]$, $[.150,.15001]$, $[.20120,.20121]$ and extra modulus $e\le x^{.0498}$ coprime to $N$ is allowed. Peel the third prime $t$. Put the first two primes and $e$ in $m$. All three are recoverable from $m$ by size, so any unit-bounded weight on this triple of data, including any sieve coefficient of $e$ alone, may be used. The result does not allow a joint coefficient connecting $m$ and $t$.

The four numerical margins used in the proof are as follows. Write $h_0=u+v-1$.
 
| $u$ | $w_0-h_0$ | $25/32-h_0-3w$ | $2-u-2v-w$ | $3-3u-v-w$ |
|---:|---:|---:|---:|---:|
| .6051 | .04607 | .02249 | .09363 | .43346 |
| .6270 | .02417 | .00059 | .07173 | .36776 |

## 2. Reduction keeping the $m$ coordinate smooth

Choose a small fixed $\epsilon>0$ sufficiently below all four margins. Smooth the two endpoints at width $x^{1-\epsilon}$ inside $J$. If the interval is shorter than twice that width use the trivial divisor bound for the whole count and harmonic summation for the main term. Otherwise the same argument bounds the cost of smoothing by $O(x^{1-\epsilon+o(1)})$. Write the weight $W(n/x)$ with $\|W^{(j)}\|_1\ll_j x^{(j-1)\epsilon}$ for $j\ge1$. Split $d,m,t$ into geometric blocks of factor at most $6/5$ and scales $D,M,T$; use cuts such that the $d,m$ blocks lie inside $[1.2D,1.5D]$, $[1.2M,1.5M]$. Put $Y=DMT$. For $Y\le x^{1-\epsilon}$ the bounded-variation discrepancy per triple is $O(1)$. On all remaining blocks $D\gg x^{1-v-\epsilon}\gg M$, $M\gg x^{1-u-w-\epsilon}$, and $M\ll T^3$.

Poisson summation in $n/d\equiv N\bar d\bmod mt$ leaves, after removal of the smooth main term, the phases $e_{mt}(Nh\bar d)$ weighted by
\[
    U_h(d,m,t)=\frac{x}{dmt}\widehat W\left(\frac{hx}{dmt}\right),
    \qquad e_C(y)=\exp(2\pi i y/C).
\]
Truncate to $0<|h|\le H=\lceil x^{2\epsilon}Y/x\rceil$ as in [the elementary estimate](divisor-with-factor.md), with tail $O_j(x^{-(j-1)\epsilon})$ per triple by $j$ integrations by parts. Here $H\ll x^{h_0+2\epsilon}=o(T)$. The function $U_h$ and its first logarithmic derivatives in $d,m$, including the mixed one, are all $O((x/Y)x^{4\epsilon})$, by compact support of $W$ and $|hx/(dmt)|\ll x^{2\epsilon}$.

Apply partial summation in **both** $d$ and $m$. The common integration endpoints belong to their respective blocks, the product cost is $O((x/Y)x^{4\epsilon})$, and it remains to bound uniformly
\[
 S_0=\sum_{d\in I,m\in I'}c_d\beta_m
       \sum_{\substack{t,\ 0<|h|\le H\\(d,mt)=1}} a_{t,h} e_{mt}(Nh\bar d),       \tag{2}
\]
where $I,I'$ are block subintervals and $|a_{t,h}|\le x^{o(1)}$. In the integrals the coefficients $a_{t,h}$ contain the normalized derivatives evaluated at the fixed endpoints, independent of the summation variables $m,d$. This independence is necessary below.

By Cauchy in $(d,m)$ pay $DM x^{o(1)}$ for the square. Majorize the remaining nonnegative square sum by extending $d$ and odd $m$ with fixed smooth nonnegative weights $U(d/D),V(m/M)$ supported in $(1,2)$ and at least one on $[1.2,1.5]$. In particular all restrictions in $\beta_m$ except oddness have disappeared. The normalization for this extended square sum is
\[
                      B=Y^2/(DM)=DMT^2.
\]

## 3. Coincident primes and the off-diagonal form

On expanding the square, identical $(t,h)=(t',h')$ contribute $O(x^{o(1)}H/T)$ after division by $B$. If $t=t'$ and $h\ne h'$, the modulus is $mt$ and the numerator is $N(h-h')$. The smoothed incomplete Weil estimate in $d$ gives
\[
        \ll x^{o(1)}
        \left(\sqrt{MT}+\frac{D\gcd(N(h-h'),m)}{mt}\right)
\]
because $t\nmid N(h-h')$. The smooth bound follows by partial summation from (A.1). The gcd sum divided by $m$ over $m\asymp M$ costs at most $O(\tau(|N(h-h')|))$. Thus the normalized total is
\[
      \ll x^{o(1)}\left(\frac{H^2\sqrt{MT}}{DT}+\frac{H^2}{MT^2}\right).
\]
The first term is $O(TH^2/D)$ since $M\ll T^3$, and the second is at most $(H/T)^2$.

For distinct primes set $s=tt'$, $\Delta=t'h-th'$. Then $\Delta\ne0$ because $H<\min(t,t')$. The two inverse phases combine to
\[
              e_{ms}(N\Delta\bar d),\qquad (d,ms)=1.
\]
This remains valid if $m$ shares factors with $s$. Fix a sign of $\Delta$ and put $n=|\Delta|\le Z_1$ with $Z_1\asymp TH$. Conjugate the negative-sign sum, including its coefficients, before bounding it. Form $b_{n,2,s}$ by summing $a_{t,h}\overline{a_{t',h'}}$ (or its conjugate) over the corresponding representations. Split $s$ into $O(1)$ dyads $(S,2S]$ with $S\asymp T^2$. Other $r$ slots have zero coefficient.

The parameters of ABL Theorem 2.3 are
\[
 q_{\rm ABL}=1,\quad a_{\rm ABL}=2N,\quad R=1,\quad r=2,\quad
 C=M,\quad c=m,\quad D=D,\quad N_{\rm ABL}=Z_1 .
\]
Indeed $(2d,ms)=1$ precisely imposes odd $m$ and the original coprimality, since $s$ is odd. Also $2Nn\overline{2d}\equiv Nn\bar d\bmod ms$. Choosing $r=2$ respects the open left endpoint of $(R,2R]$. The smooth function is $U(d/D)V(m/M)$ times smooth cutoffs equal to one on the coefficient support in $n,r,s$. For $n$ take a fixed lower cutoff below 1 and an upper cutoff at scale $Z_1$; for $r,s$ use their scales. All mixed derivatives satisfy the cited bounds with arbitrarily small fixed loss. No smoothness of $b$ is required.

## 4. Divisors supported on primes of the shift

Write $\gamma=7/32$. For $\ell\mid(2N)^\infty$, $\ell\le2Z_1$, put $b^{(\ell)}_{n,2,s}=b_{\ell n,2,s}$. Then
\[
 \|b\|_2^2+\sum_{\substack{\ell\mid(2N)^\infty\\\ell\le2Z_1}}
        \ell^\gamma\|b^{(\ell)}\|_2^2\ll x^{o(1)}T^2H^2.                 \tag{3}
\]
For fixed ordered distinct primes the map $(h,h')\mapsto t'h-th'$ is injective because $2H<\min(t,t')$. For fixed $s$ there are at most two orders. Thus it suffices to count representations with $\ell\mid t'h-th'$.

Every supported $t,t'$ is a unit modulo $\ell$. Fix $g=\gcd(h,\ell)$. The congruence forces $g\mid h'$, giving $O(H^2/g^2)$ choices of the two nonzero frequencies. For each $t$ there is a unique possible class for $t'\bmod \ell/g$ after division by $g$. Bound it by counting all integers in that class, costing $O(Tg/\ell+1)$. Summing over $g\mid\ell$ gives
\[
      \|b^{(\ell)}\|_2^2\ll x^{o(1)} T^2H^2(1/\ell+1/T).
\]
Since $\ell\ll TH\ll T^2$, multiplication by $\ell^\gamma$ is harmless. The number of eligible $\ell$ is $x^{o(1)}$ uniformly in $N$. For every fixed $\delta>0$ it is at most $(2Z_1)^\delta\prod_{p\mid2N}(1-p^{-\delta})^{-1}$ and $\omega(2N)=o(\log x)$. This proves (3).

## 5. Four costs and conclusion

With $Z_1\ll TH\ll T^2$, $M\ll D$, ABL and (3) bound the **square** of the off-diagonal sum of §3 by
\[
 x^{o(1)} T^2 H^2\left[
    x^\gamma\{M T^4 D+x T^3 H\}
          +M^2 D T^3 + D^2 T H\right].                                 \tag{4}
\]
Here and for this use of ABL, $x^{o(1)}$ means a bound by any fixed positive power with its own constant. One chooses the theorem's two small parameters sufficiently small relative to the strict margins. In (4) the first two terms come from $CS(RS+Z_1/\ell)(C+RD)$ and $a_{\rm ABL}SZ_1R$. The final two come from $C^2DS\sqrt{R(RS+Z_1)}$ and $D^2Z_1R$.

Divide (4) by $B^2$. The first two terms are together bounded, up to the small power, by
\[
  x^\gamma\frac{T^2 H^2}{DM}
   +x^{1+\gamma}\frac{TH^3}{D^2M^2}
   \ll x^{-1+\gamma+4\epsilon}T^3H
   \ll x^{-25/32+h_0+3w+6\epsilon}.
\]
The last two are
\[
       \frac{TH^2}D\ll x^{u+2v+w-2+4\epsilon},
       \qquad
       \frac{H^3}{M^2T}\ll x^{3u+v+w-3+6\epsilon}.
\]
All have strictly negative exponent by the table. The ratio $H/T$ has exponent at most $h_0-w_0+2\epsilon$. Taking a square root for (4) and another for Cauchy in §2 still leaves a power saving over $Y$ in (2). Choose $\epsilon$ small enough to absorb the $x^{4\epsilon}$ loss in partial summation. Summing logarithmically many blocks and including smoothing proves (1).

## 6. Interface to the stopped presieve

Use (1) with $u=.6051$ and the additional sieve modulus $e\le x^{.0498}$. Under the indicated coprimalities $(q e,N)=1$, the local comparison in [audit 65c §2](audit-stopped-presieve.md) remains exact. The same proof gives (TI) there since the sum of $\tau(qe)/\varphi(qe)$ still costs at most $O(L^4)$. The larger cutoff requires a new check of the bilinear slots in that audit. In its notation, for $p$ from $.00001$ to $.05$ one may use $(1,c,abe)$ and for $.05$ to $.09$ use $(e,c,ab)$. The four respective margins before the small K5 losses at these endpoints are
\[
 (.00001,.00115,.02756,.04870),\qquad
 (.00020,.02075,.03736,.06830).
\]
The first exponent in each row uses the lower endpoint of $p$, the last three use the upper endpoint. The multiplicity and exceptional-support arguments of the audit are unchanged. The resulting presieve gives arbitrary logarithmic accuracy for $R\le x^{.604}$, conditional on that separate K5 input. There is no claim here that all remaining composite factors have been removed.
