# Review of the ABL divisor estimate and the enlarged cofactor sieve

12 December 2026, spectral. Audit 67, third assignment. All four frozen inputs matched. The [reviewed paper](../scout/abl-divisor.md) has SHA-256 b34e0254a3baf016867e25b8b966c1dc49b2d635d6c21c7133c469cb98bfa054.

**Pass for (1) through $u=.627$ and for the stated use in the stopped presieve.** In the three-prime application the auxiliary divisor can run up to $x^{.0498}$ under the specified coprimalities and coefficient separation. The first estimate holds for every common interval, with an absolute power saving. The presieve uses the additional K5 bilinear input. Section 6 gives a separate extension to the two subsequent subproduct ranges of [four-small](four-small.md). This is a review of how to apply the cited theorems. It does not verify their spectral proofs from first principles or infer a prime discrepancy bound from an integer divisor bound.

## 1. Original theorem

I inspected the typeset statement in [Assing, Blomer and Li, *Uniform Titchmarsh divisor problems*, arXiv:2005.13915v1, pp. 3–5](https://arxiv.org/pdf/2005.13915v1#page=4), SHA-256 a7a0a12d7c53f69bf267384c1d72a9078f5bdf0c4f3e5d451743f5964af1a357. The local extraction can obscure the inverse bar on $rd$. The relevant theorem is 2.3. In the notation of that theorem take the auxiliary congruence modulus $q=1$ and $c_0=d_0=1$. Write $Z$ for the theorem's $N$ and $A$ for its positive integer $a$. Its phase is $e_{sc}(An\overline{rd})$ with $(rd,sc)=1$. It permits $A$ to grow and does not require $(A,sc)=1$.

The five scales $C,D,Z,R,S$ are at least one. Coefficients $b_{n,r,s}$ are supported on $(0,Z]\times(R,2R]\times(S,2S]$. The smooth weight has compact support in $(C,2C]\times(D,2D]\times\mathbb R_{>0}^3$ and derivative bounds of order $\nu$ by a constant times $(c^{-\nu_1}d^{-\nu_2}n^{-\nu_3}r^{-\nu_4}s^{-\nu_5})^{1-\epsilon_0}$. The squared estimate, up to powers $(ACDZRS)^{2\epsilon'+O(\epsilon_0)}$, is
\[
 \begin{split}
 &A^\gamma\sum_{\ell\mid A^\infty,\ \ell\le2Z}
  \ell^\gamma\big[CS(RS+Z/\ell)(C+RD)+ASZR\big]
       \sum_{n,r,s}|b_{\ell n,r,s}|^2\\
 &\hspace{8mm}+
   \big[C^2DS\sqrt{R(RS+Z)}+D^2ZR\big]\sum_{n,r,s}|b_{n,r,s}|^2 .       \tag{A}
 \end{split}
\]
Here $\gamma=7/32$ uses $2\theta$ with the admissible $\theta=7/64$ on p. 3. In particular the last term has no $1/S$, and the full first bracket carries the factor $A^\gamma$. The specialization agrees with K5 Lemma 7.2, pp. 18–19. The theorem's two small exponents may be fixed sufficiently small after the arithmetic margins are known. No GRH clause is used.

## 2. Interval, smoothing and separation

Write $N=2x$, $J\subset[x,3x/2)$, $u=.627$, $v=.55003$, $w_0=.20120$, $w=.20121$. The data are $d\le x^u$, odd $m\le x^{.34882}$ and a prime $t\in[x^{w_0},x^w]$ with $(t,N)=1$. All three coefficients are bounded by fixed subpower envelopes, with $t$ separated from $(d,m)$. The stated product $c_d\beta_m\alpha_t$ suffices. In the proof one can also combine $c_d\beta_m$ into a bounded array in $d,m$, since it is removed in Cauchy. A joint arbitrary coefficient linking $m$ and $t$ would survive there.

Take $\epsilon=10^{-5}$. On two strips of length $O(x^{1-\epsilon})$ the total count is $O(x^{1-\epsilon+o(1)})$ by $\tau(n)\tau(N-n)^2$ for the number of factorizations at each point. The main term on the same lengths costs this much by harmonic summation. This covers short intervals and singleton or open endpoints. On longer intervals smooth inside the endpoints to obtain $W(n/x)$ with $\|W^{(j)}\|_1\ll_j x^{(j-1)\epsilon}$ for $j\ge1$. The estimates are uniform in the endpoints of one common interval.

On geometric blocks with scales $D,M,T$, $Y=DMT\le x^{1-\epsilon}$ costs $O(x^{1-\epsilon+o(1)})$ in total using bounded variation on each progression. Else
\[
 D\gg x^{1-v-\epsilon},\qquad
 M\gg x^{1-u-w-\epsilon},\qquad
 M\ll D,\quad M\ll T^3.
\]
In particular $D,M$ are above one, and the blocks of ratio $6/5$ can be placed inside $[1.2D,1.5D]$ and $[1.2M,1.5M]$. The scale changes cost only bounded factors.

Poisson on the class $n/d\equiv N\bar d\bmod mt$ uses $(d,mt)=1$ and removes the exact smooth length main term. The nonzero modes have the stated phase and weight. For $H=\lceil x^{2\epsilon}Y/x\rceil$ the absolute tail per triple is
\[
 \ll_j (x/Y)x^{(j-1)\epsilon}(Y/x)^j H^{1-j}
 \ll_j x^{-(j-1)\epsilon}.
\]
Taking fixed large $j$ handles all triples. The ceiling changes $H$ by a bounded factor since $Y>x^{1-\epsilon}$. With $h_0=u+v-1$, $H\ll x^{h_0+2\epsilon}=o(T)$. On the retained frequencies the Fourier argument is $O(x^{2\epsilon})$. The weight and the derivatives $D\partial_d,M\partial_m,DM\partial_d\partial_m$ applied to it are bounded by $O((x/Y)x^{4\epsilon})$. This uses just the first two Fourier derivatives of a bounded weight of fixed compact support.

Two-dimensional partial summation gives the value at the upper corner, the two single integrals of edge derivatives and the double integral of the mixed derivative. The evaluation points in each integral are **common** to all indices. The measure factors cancel the differentiation scales. Consequently the cost is one copy of $(x/Y)x^{4\epsilon}$, and the remaining coefficients $a_{t,h}$ are independent of $d,m$ for that evaluation. This step makes the smooth extension of the square legitimate.

## 3. Expansion of the square

Use Cauchy on $(d,m)$ and pay $DMx^{o(1)}$ in the square. Extend the nonnegative sum of squares in $d$ and odd $m$ using smooth real majorants of the two intervals. They are fixed dilates supported strictly inside $(1,2)$ on their scaled axes. All old selection masks on $d,m$ disappear except oddness of $m$. The condition $(d,mt)=1$ stays inside the $t,h$ sum. The divisor arrays therefore leave a smooth weight on both variables in the expanded square. Normalize that expansion by $B=Y^2/(DM)=DMT^2$.

Identical $(t,h)$ indices contribute $O(x^{o(1)}H/T)$. For $t=t'$ and $h\ne h'$ the nonzero numerator $N(h-h')$ is coprime to $t$ because $2H<t$ and $(t,N)=1$. Thus its gcd with $mt$ is its gcd with $m$ even if $t\mid m$. The smoothed completion follows from [Bettin–Chandee (A.1)](https://arxiv.org/pdf/1502.00769v1#page=28) by partial summation, or from [the direct Weil completion §3](audit-divisor-with-factor.md). For fixed numerator $z\ne0$, $\sum_{m\asymp M}(z,m)/m\ll \tau(|z|)$ by expanding over divisors. The normalized repeated-prime contribution is bounded by
\[
 x^{o(1)}\left(\frac{H^2\sqrt{MT}}{DT}+\frac{H^2}{MT^2}\right)
 \ll x^{o(1)}\left(TH^2/D+(H/T)^2\right).
\]

If $t\ne t'$ then $s=tt'$ and the common denominator is $ms$, independently of shared factors of $m,s$. The numerator is $N\Delta$ with $\Delta=t'h-th'$. Its vanishing would imply $t\mid h$, impossible. Split the signs before regrouping. Conjugating the negative part also conjugates its complex coefficients. Put $n=|\Delta|\le Z$ for a common $Z\asymp TH$, and use $O(1)$ dyads $S<s\le2S$, $S\asymp T^2$.

In (A) set $C=M,c=m,R=1,r=2,A=2N$. The congruence $(2d,sm)=1$ is exactly the required restriction because $s$ is odd. It both enforces odd $m$ and allows cancellation of 2 in $2Nn\overline{2d}\bmod sm$. The index $r=2$ belongs to $(1,2]$. This avoids using $r=1$ outside the theorem's support. Smooth multipliers equal to one on the supported $n,r,s$ can use fixed cutoffs around $r=2$, $s/S\in[1,2]$, a fixed lower cutoff below $n=1$ and an upper cutoff at scale $Z$. They satisfy the derivative bounds even when $n$ is small. No smoothness is required of $b$ itself.

For fixed ordered distinct primes the map $(h,h')\mapsto\Delta$ is injective since $2H<\min(t,t')$. For fixed $s$ there are at most two orders. Thus the squared coefficient norm is bounded up to $x^{o(1)}$ by the representation count. This remains true for $\sum |b_{\ell n,2,s}|^2$ with the condition $\ell\mid\Delta$. Since $t,t'$ are units modulo every $\ell\mid(2N)^\infty$, setting $g=(h,\ell)$ forces $g\mid h'$. There are $O(H^2/g^2)$ choices of the nonzero frequencies, $O(T)$ choices of $t$, and at most $O(Tg/\ell+1)$ choices of $t'$ by its forced class modulo $\ell/g$. Summing over $g\mid\ell$ gives
\[
   \sum_{n,s}|b_{\ell n,2,s}|^2\ll x^{o(1)}T^2H^2(1/\ell+1/T).
\]
Here $\ell\le2Z\ll TH\ll T^2$, so $\ell^\gamma(1/\ell+1/T)\ll1$. The number of eligible $\ell$ is at most $(2Z)^\delta\prod_{p\mid2N}(1-p^{-\delta})^{-1}$ for each fixed $\delta>0$. The product is $x^{o(1)}$ for fixed $\delta$ because $\omega(2N)=o(\log x)$ by the factorial lower bound on distinct prime products. Taking $\delta$ arbitrarily small proves the norm estimate (3) uniformly in the target.

## 4. Exponent calculation and explicit saving

The squared sum for distinct primes is bounded from (A) by
\[
 x^{o(1)}T^2H^2
 \left[x^\gamma(MT^4D+xT^3H)+M^2DT^3+D^2TH\right].
\]
Inserting $H\asymp x^{2\epsilon}DMT/x$ and dividing by $B^2$, the first two terms are bounded together by $x^{-1+\gamma+4\epsilon}T^3H$. The last two become $TH^2/D$ and $H^3/(M^2T)$. The normalized exponents are therefore at most $-b_2+6\epsilon,-b_3+4\epsilon,-b_4+6\epsilon$ with the following margins. The diagonal has exponent at most $-b_1+2\epsilon$ before the outer Cauchy square root.

| $u$ | $b_1=w_0-h_0$ | $b_2=25/32-h_0-3w$ | $b_3=2-u-2v-w$ | $b_4=3-3u-v-w$ |
|---:|---:|---:|---:|---:|
| .6051 | .04607 | .02249 | .09363 | .43346 |
| .6270 | .02417 | .00059 | .07173 | .36776 |

The limiting term at $.627$ saves $.00053$ in the square divided by $B^2$ with $\epsilon=.00001$. Two square roots and the $4\epsilon$ partial summation loss leave $.0000925$ before arbitrary small powers. Choose the two small parameters in (A) to cost strictly less than the remaining margin, for example less than $.00002$ in the final exponent. The diagonal and repeated prime terms have greater slack. The boundary cost $x^{.99999+o(1)}$ is then largest. Thus **$O(x^{.999995})$** is valid uniformly for the fixed subpower envelopes and all common intervals in (1). The proof does not give a sum of absolute discrepancies separately for every $(d,m,t)$, nor a choice of interval varying jointly with those indices.

## 5. Use with the original three labels

Let the prime bands be labelled $a,b,c$ with exponent upper bounds $.14901,.15001,.20121$ respectively. Set $m=abe,\ t=c$, with $e\le x^{.0498}$ and $(abce,N)=1$. All four labels are recovered from $mt$ in this family, since $e$ is smaller than every prime band. One has $m\le x^{.34882}$, $mt\le x^{.55003}$, $m$ odd, and $c$ prime to $N$. Any coefficient depending on $a,b,e$ can enter $\beta_m$, and the $c$ coefficient must be separate. In the downstream three-slot applications use just an independently chosen $\lambda_e$ and the three prime indicators. A mask on $abe$ permitted by (1) may fail to separate when the K5 grouping changes.

For $h\le x^{.6051}$ and $Q=abce$ the true count on $h\mid v,\ Q\mid N-v$ is zero if $(h,Q)>1$ by $(Q,N)=1$. The comparator has exactly the same vanishing. Expanding coprimality for $v=hj$ gives
\[
 \sum_{\substack{v\in J\\h\mid v}}\frac{1_{(v,Q)=1}}{\varphi(Q)}
 =1_{(h,Q)=1}
      \left(\frac{|J|}{hQ}+O\left(\frac{\tau(Q)}{\varphi(Q)}\right)\right).
\]
The summed endpoint cost is $O(x^{.6051}L^4)$ since $\tau(Q)/\varphi(Q)\le\tau_4(Q)/Q$. The comparator can be replaced, against bounded weights, by $T_0\sum_e\lambda_e1_{(v,e)=1}/\varphi(e)$ with $T_0=\sum_{abc}1/(abc)$, costing $O(x^{1-.149}L^2T_0)$ by the harmonic and shared-prime estimates of [the stopped presieve review §§1–2](../scout/audit-stopped-presieve.md). On $x^{.09}$-rough integers the $e$ indicator is one. Earlier in the sieve it must be retained. The center is not in general $T_0\sum_e\lambda_e/e$.

For the stopped presieve, $R\le x^{.604}$ and the unstopped prefix of size at most $x^{.0005}$ lie inside the displayed Type I range. The $K5$ calls in the first two rows below are admissible up to the same independent external input as before. Uniqueness bounds the weighted progression count by $\tau(N-v)$, and the comparator is $O(L^2)$. Thus the previous Cauchy moment estimates on discarded sets still work. The proof needs only that $e$ has the indicated size and is coprime to $N$ with a separate unit-bounded coefficient. For the simultaneous divisor calculation with a marker $d$ from [three-S-cover](three-S-cover.md) and a second sieve index $f$, put $D_1=df\le x^{.61509}$ in the first array and $abe$ in the second. The coefficients of $D_1$ and $abe$ are independent, the oddness and coprimality hypotheses hold, and the same $O(x^{.999995})$ error applies. This verifies the range of that step without assuming a new joint sieve constant at any larger sifting cutoff.

## 6. Additional check of the subsequent subproduct bands

The four K5 margins for a subproduct exponent interval $[l,u_0]$ and slot exponents $i,j,k$ are
\[
    l-i,\qquad 1-2u_0-j-2k,\qquad
    57/32-u_0-i-5j-2k,\qquad 2-2u_0-i-4j-3k .
\]
The table gives these in units $10^{-5}$. The first two rows are the presieve ranges in the reviewed paper. The remaining rows use a different grouping to cover both good intervals in [four-small §2](four-small.md) even at the enlarged $e$ cutoff.

| range | slots | four margins |
|---|---|---|
| .00001–.05000 | $1,c,abe$ | 1, 115, 2756, 4870 |
| .05000–.09000 | $e,c,ab$ | 20, 2075, 3736, 6830 |
| .14903–.19900 | $a,c,be$ | 2, 117, 2757, 4872 |
| .19900–.24900 | $ae,c,b$ | 19, 77, 2737, 4832 |
| .24900–.25105 | $c,be,a$ | 4779, 7, 3192, 5042 |
| .25105–.27400 | $ce,b,a$ | 4, 397, 20817, 15392 |
| .30100–.34900 | $ab,c,e$ | 198, 119, 2758, 4874 |
| .34900–.36000 | $abe,c,1$ | 18, 7879, 6638, 12634 |
| .36000–.40030 | $bc,ae,1$ | 878, 59, 3568, 5294 |
| .40030–.42490 | $ace,b,1$ | 28, 19, 20628, 15014 |

Every slot weight separates for the three independent labels and the independent $\lambda_e$. If a slot equals 1 take its dyadic scale $1/2$. A single $\epsilon_{\rm K5}=10^{-7}$ fits all the required losses $\epsilon_{\rm K5},8\epsilon_{\rm K5},15\epsilon_{\rm K5},15\epsilon_{\rm K5}$ for large enough $x$ after the uniform $O(1/L)$ exponent changes. The fourth and fifth good-interval breakpoints do not place new restrictions on the admissible products. They merely prescribe a choice of grouping. Endpoints of the good intervals must retain the conventions of the original deletion. The proof uses its full rectangles with a fixed choice of subproduct, uniform Siegel–Walfisz and roughness of the selected array, product scale $X\asymp x$, and the resulting permission for the large common shift $N$. A joint sieve weight depending arbitrarily on multiple K5 slots, or a conditional choice of $e$ depending on the running prime variable, has not been justified.

Here is the exact arithmetic check.

~~~python
a,b,c,e=14901,15001,20121,4980
rows=[(1,5000,0,c,a+b+e),(5000,9000,e,c,a+b),
      (14903,19900,a,c,b+e),(19900,24900,a+e,c,b),
      (24900,25105,c,b+e,a),(25105,27400,c+e,b,a),
      (30100,34900,a+b,c,e),(34900,36000,a+b+e,c,0),
      (36000,40030,b+c,a+e,0),(40030,42490,a+c+e,b,0)]
for p,P,i,j,k in rows:
    L=(p-i,100000-2*P-j-2*k,178125-P-i-5*j-2*k,200000-2*P-i-4*j-3*k)
    assert min(L)>0
    print(p,P,L)
for u in (60510,62700):
    h=u+55003-100000
    print(u,20120-h,78125-h-3*c,200000-u-2*55003-c,300000-3*u-55003-c)
~~~
