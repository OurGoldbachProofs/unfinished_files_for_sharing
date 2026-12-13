# Testing 007 and 011 on the two affine graphs

12 December 2026. Author nt_scout, batch 10. Paper deductions and reading of sources. No Lean run. The labels 007 and 011 here mean the September families in [openai/math at 0a7d702b](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints). The source manifest gives paths, lines, Git blob IDs and full-text links for the 30 local text files. The source reader checked their Git blob IDs. Full papers are [007](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026/final.pdf) and [011](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Weighted-Dilation-Graphs-Smooth-Shifted-Primes-and-Totient-Fibers-September-24-2026/paper.pdf).

The transferable analytic calculation is the Type I argument from 011. It gives near-square-root distribution **at each fixed label**, a local projection with separately chosen progressions, and a pointwise cap on the actual prime contribution. Its Type II and graph estimates and the ordinary correlations in 007 leave the signed two-prime bound open. The shorter proof of [marked-prime-errors (1)–(5)](marked-prime-errors.md) stands separately and does not require the strengthening below.

## 1. A maximal Type I estimate for a single label

Use the [joint C4 definitions](../slopes/joint.md) and [marked extension](marked-prime-errors.md). Thus $N$ is even, $a>0$ fixed and small, $L=\log N$, $N^a<q\le N^{1/2-a}$ a prime with $q\nmid N$, $K=K_q=N/(2q)$ and $x_k=N-qk$. The nonnegative profile $w^*_{qk}$ vanishes outside $K/2\le k\le 3K/2$ or unless $k$ is squarefree with every prime divisor $>q$. It keeps the original square of the alternating truncated affine sum and omits the unit restriction on $k$. Put
\[
 W(J)=\sum_{k\in J}w^*_{qk},\qquad
 W_{d,b}(J)=\sum_{\substack{k\in J\\k\equiv b\bmod d}}w^*_{qk},\qquad
 \Delta(d)=\max_{(b,d)=1}\sup_J |W_{d,b}(J)-W(J)/\varphi(d)|.
\]
The supremum ranges over intervals with arbitrary endpoints.

**Claim.** For every fixed $M,C>0$ there is $D=D(a,M,C)$ such that, uniformly in $N,q$,
\[
 \sum_{d\le \sqrt K/L^D}\tau(d)^C\Delta(d)
 \ll_{a,M,C} K L^{-M}.                                      \tag{1}
\]
All positive moduli occur. Each modulus can have its own class and interval, chosen after seeing the data. The scale in the error is $K$. In contrast the original [joint (7)](../slopes/joint.md#3-a-simultaneous-estimate-with-the-same-prime-on-both-slopes) uses the product scale $N$ after summation over $q$, so its larger sieve level for the full Selberg square does not follow here.

**Proof.** Adapt 011 §6, lines 199–272 with its two classical inputs, lines 101–124. That proposition uses an odd squarefree modulus, specified class, smooth cutoff and total error $O(x(\log x)^{-D}+X_A(\log x)^{-18})$. We give the changes needed for (1).

First take $C=0$ and any desired saving $L^{-M_0}$. The part $k=r$ prime has weight of bounded supremum and variation $O_a(1)$, so partial summation and maximal Bombieri–Vinogradov suffice. Use [Sedunova, Theorem 1.2](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.1098.pdf#page=3) with both maxima inside the sum. The printed theorem subtracts $u/\varphi(d)$ at the moving endpoint $u$. Applying it also at modulus 1 and using $\sum_{d\le N}1/\varphi(d)\ll L$ gives the version centered at $\psi(u)/\varphi(d)$ with one extra initial log saving. With upper endpoint $3K/2$, removing proper powers in the two sums costs $O(K L^{2-D})$ in aggregate. Partial summation with $1/\log r$ and the profile is uniform in $J$.

For composite $k$ write $k=tr$ uniquely with $r$ its largest prime, $t>1$ squarefree, $P^-(t)>q$, and $r>P^+(t)$. Abbreviate the composite part of the weight by $w$. Orthogonality on the reduced class introduces the principal-character error
\[
 \sum_{d\le\sqrt K}\frac1{\varphi(d)}\sum_{(k,d)>1} w(k)
 \ll_a K\sum_{\ell>q,\ \ell\ {\rm prime}}\frac1\ell
     \sum_{\substack{d\le\sqrt K\\\ell\mid d}}\frac1{\varphi(d)}
 \ll_a K L N^{-a}.
\]
Indeed the number of multiples of $\ell$ up to $3K/2$ is at most $3K/(2\ell)$, and $\varphi(\ell c)\ge(\ell-1)\varphi(c)$, with $\sum_{c\le N}1/\varphi(c)\ll L$. Nonprincipal characters modulo $d$ come from primitive characters of conductor $f>1$ with $d=cf$. The induced character is $\chi(rt)1_{(rt,c)=1}$ with $\chi$ primitive modulo $f$. We use $\varphi(cf)\ge\varphi(c)\varphi(f)$, which allows $(c,f)>1$.

For $f\le L^{C_0}$ fix $t$. The prime $r$ is restricted to an interval with upper endpoint at most $X_t=3K/(2t)$ and lower endpoint at least $q$. The profile in $\log r/L$ has total variation and supremum $O_a(1)$ by the positive-part formula. Siegel–Walfisz on $r$ and partial summation give $O_{a,C_0,B_0}(X_tL^{-B_0})$ for any $B_0$ before excluding primes dividing $c$. The character sum follows by summing over its reduced classes with extra log saving. The exclusion costs $O_a(1)$ primes since $r>N^a$. Here $\log X_t\asymp_a L$ whenever a contribution exists. As $\sum_t 1/t\ll_a1$ by the prime harmonic sum on $(N^a,N]$, and $t\le3K/(2N^a)$, the total after $\sum_c1/\varphi(c)$ and the conductor sum is
\[
 O_{a,C_0,B_0}\big((KL^{-B_0}+K/N^a)L^{C_0+1}\big).
\]
This leaves arbitrary savings by taking $B_0$ large.

For larger $f$ fix $c$ and use dyads $f\asymp F$, $t\asymp T$, $r\asymp R_1$, with $TR_1\asymp K$ and $T,R_1\gg N^a$. We need separated coefficients independent of $f,\chi,J$ for the large sieve. On each such dyad the joint weight, including the interval, is a sum of terms
\[
 \eta_i(J)\alpha_i(t)\gamma_i(r),\qquad
 |\alpha_i|,|\gamma_i|\le1,\qquad
 \sum_i\sup_J|\eta_i(J)|\ll_a L^2.                              \tag{2}
\]
Here the coprimality restrictions for $c$ are included separately in the vectors. To verify (2), use the following three separations.

* For the product interval take $m=\lceil100N^2\rceil$, $a_r=\lfloor m\log r\rfloor$, $b_t=\lfloor m\log t\rfloor$, with variables individually restricted to $1\le r,t\le N$. The scores $a_r+b_t$ attached to distinct products increase strictly with the product, since the spacing of $m\log n$ for distinct integers $n\le N^2$ exceeds 2. Scores for equal products may differ, but their ranges are disjoint from the ranges for other products. An interval in $rt$ therefore cuts out a single score interval on this finite set. Expand its indicator on a cyclic group of size $\lceil4m\log(2N)\rceil$. The normalized coefficients are bounded by $1$ at zero and $O(1/|j|)$ at each nonzero centered frequency, by the geometric sum. These bounds hold before choosing the interval. Its total coefficient envelope is $O(L)$, and each phase separates exactly.
* The inequality $r>P^+(t)$ is an interval for the difference $r-P^+(t)$, separated by the same argument with cyclic size $4N+1$ and coefficient envelope $O(L)$.
* Split $t$ according to the bounded number of prime factors, ordered increasingly. A term in the alternating sum uses the logarithm of $q^\iota r^\kappa u(t)$, where $\iota,\kappa\in\{0,1\}$ and $u(t)$ is the product of a fixed subset of those ordered factors. Extend $s\mapsto(1-s/\rho)_+$ on $[0,4]$ continuously and piecewise linearly with period 8. The arguments $\log(q^\iota r^\kappa u(t))/L$ lie in that interval. The Fourier coefficients are $O_a((1+|j|)^{-2})$ by integration on the linear pieces. Every phase separates, and the finite sums and square still have absolute coefficient mass $O_a(1)$.

The primitive multiplicative large sieve and Cauchy now bound the contribution at this $c$ and these dyads, before the outside $1/\varphi(c)$, by
\[
 \frac{O_a(L^2)}F\sqrt{(T+F^2)(R_1+F^2)TR_1}
 \ll_a K L^2\left(F^{-1}+T^{-1/2}+R_1^{-1/2}+\frac F{\sqrt K}\right).
\]
The class character has modulus at most one. The placement of the supremum in (2) permits the maximizing interval to vary with $d$. The first term saves by $F\gg L^{C_0}$ and the last by $F\le\sqrt K/L^D$, up to absolute endpoint constants. The dyadic sums and $\sum_c1/\varphi(c)$ cost at most $O(L^4)$. Take $C_0,D$ sufficiently large for $M_0$, then take $B_0$ sufficiently large. This proves the unweighted assertion.

Finally $\Delta(d)\ll_a K/\varphi(d)$ by counting a class on the original interval. Cauchy gives the weighted estimate using $\sum_{d\le N}\tau(d)^{2C}/\varphi(d)\ll_C L^{O_C(1)}$ from its positive Euler product and Mertens. Increase $M_0$ in advance. This proves (1).

## 2. A local projection with separate progressions

Let $y=\exp(L^{1/10})$ and use the [marked Cramér model](marked-prime-errors.md#1-a-statement-uniform-in-every-prime-label) at scale $N$. Set
\[
 d_y=\prod_{\ell\mid d,\ \ell<y}\ell,\qquad
 c_y(d,b)=1_{(N-qb,d_y)=1}
          \prod_{\ell\mid d_y,\ \ell\nmid N}\frac{\ell-1}{\ell-2}.
\]
Here and below products indexed by $\ell$ are over primes. For every fixed $0<\delta<1/2$ and $M,C>0$,
\[
 \sum_{d\le K^{1/2-\delta}}\tau(d)^C\max_{(b,d)=1}\sup_J
 \left|\sum_{\substack{k\in J\\ k\equiv b\bmod d}}
 w^*_{qk}\left(\frac{\Lambda^\sharp_y(x_k)}S-c_y(d,b)\right)\right|
 \ll_{a,\delta,M,C} K L^{-M}.                                  \tag{3}
\]

If the indicator in $c_y$ is zero both terms vanish. Otherwise primes $\ell<y$ dividing $dN$ impose no extra condition on this class and this support. For the other primes use odd and even Bonferroni truncations of degrees $j-1,j$, with even $j\asymp C_1\log L$. For each resulting squarefree modulus $e$ we have $(e,dNq)=1$. Hence the simultaneous test $k\equiv b\bmod d$, $e\mid x_k$ is one reduced class modulo $de$, with discrepancy from $W_{d,b}(J)/\varphi(e)$ at most
\[
                \Delta(de)+\Delta(d)/\varphi(e).
\]
All $de\le K^{1/2-\delta}y^j\le K^{1/2-\delta/2}$. The first discrepancy costs (1) with divisor exponent $C+1$, since there are at most $\tau(de)$ choices of $d$ for a given product. For the second use $\sum_{e\le N}1/\varphi(e)\ll L$. The gap of the independent brackets is at most
$W_{d,b}(J)(e_{\rm nat}\,O(\log L)/j)^j$, where $e_{\rm nat}=\exp(1)$. The bound $W_{d,b}(J)\ll_a K/d$ lets us sum the gaps against $\tau(d)^C$ at cost $K L^{O_C(1)}$ times that ratio to the power $j$. Take $C_1$ and the saving in (1) sufficiently large. Multiplication by $C_y/S\ll L$ is then harmless. The independent product is the product of [marked (1)](marked-prime-errors.md) with the factors at $\ell\mid d_y,\ell\nmid N$ removed. Its normalized value is $c_y(d,b)(1+O((1+L)/y))$, and $c_y(d,b)\ll \log y$ by Mertens. This proves (3). It allows an adaptive class and interval per modulus, with arbitrary bounded scalar coefficients. It gives no simultaneous sum over all classes without an additional cost.

## 3. A cap for each actual prime row

Let $u_q(X)=B_q^{-1}\sum_{k\in\mathcal K_q}w_{qk}1_{\mathbb P}(x_k)\log(x_k)/S$ and $h_q=A_q/B_q$. Then
\[
 A_q\asymp_a K/L,\quad h_q=1+O_a(L^{-1}),\qquad
 0\le u_q(X)\le
 \left(\frac4{1-\log q/L}+O_a\!\left(\frac{\log L}L\right)\right)h_q.
                                                                    \tag{4}
\]
In particular the signed row $t_q$ of [marked (3)](marked-prime-errors.md#2-a-signed-two-prime-error-with-the-same-c4-moment) is bounded uniformly in every eligible prime label.

The upper bound for $A_q$ is [joint (3)](../slopes/joint.md#2-arithmetic-normalization-and-the-first-moment). For the lower bound keep prime $k\in[K/2,3K/2]$ not dividing $N$. These primes exceed $q$ and $N^\rho$ for large $N$. Their profile is $\min(1,\log q/(\rho L))^2\gg_a1$. The prime number theorem gives $\gg_a K/L$ choices after removing at most $O(L)$ divisors of $N$. The estimate for $h_q$ follows.

Apply (1) with $C=4$ and $M=6$, take its $D>0$ and set $R_*=K^{1/4}/L^{D/2}$. Use the finite Selberg square of [C-complete §§2,4](../../../C-complete.zh.md) with the even base $b=Nq$ in place of $N$ and radius $R_*$. Write this auxiliary square as $U_*(x)=\sum_{e\mid x}\beta_e^*$. Then $\beta_e^*$ is supported on $e\le R_*^2$, $(e,Nq)=1$, has modulus at most $\tau(e)^4$, and $\sum_e\beta_e^*/\varphi(e)=1/H_{Nq}(R_*)$. On $I$ the square majorizes $1_{\mathbb P}$. Each $e\mid x_k$ is one reduced class of $k$, so (1) gives
\[
 \sum_k w^*_{qk} U_*(x_k)=\frac{W(\mathbb R)}{H_{Nq}(R_*)}+O_a(KL^{-6}).
\]
The left side includes the original unit slopes and only adds nonnegative terms. From [C-complete (6)](../../../C-complete.zh.md) and $Nq\le N^2$,
\[
 H_{Nq}(R_*)=\frac{\log R_*+\gamma+t_{Nq}}{\mathfrak S_{Nq}}
               +O(R_*^{-1/4}N^{o(1)}),\quad
 \mathfrak S_{Nq}=S(1+O(N^{-a})),\quad
 t_{Nq}=\sum_{\ell\mid Nq}\frac{\log\ell}{\ell-1}=O(\log L).
\]
Split at $L^2$ and use Mertens for the last estimate. Also $W(\mathbb R)=A_q+O_a((K/N^a+1)L)$ as in marked §2. Multiplying the bound by $L/(SB_q)$ and using $\log R_*=(L-\log q)/4+O_a(\log L)$ gives (4), absorbing the smaller additive error via $h_q\gg_a1$. This is a cap for an individual label, weaker at large $q$ than the averaged coefficient near 4 implicit in joint. Its role is to control rare rows. It does not force $t_q$ small.

For the single-label extension of [weighted graphs (1)](../deep/weighted-graphs.md), (1) and (4) hold also on squarefree integer labels $q$ coprime to $N$ with all prime factors at least $z_Q=\exp((\log Q)^{1/10})$. The Type I proof uses $q$ only as the displayed size cutoff and one fixed argument of the positive parts. In (4) use $\mathfrak S_{Nq}/S=1+O(L/z_Q)$, still harmless. For (3) on those labels take $y=z_Q$ to ensure $(q,P_y)=1$. No such uniform extension is asserted for the all-factor profile.

A useful consequence for clipping is that at prime labels, for every fixed $A>0$ and uniformly in intervals $J$,
\[
 \sum_{k\in J}|G_{qk}|
 \le\left(1+\frac4{1-\log q/L}+O_{a,A}\!\left(\frac{\log L}{L}\right)\right)
       W(J)+O_{a,A}(K L^{-A}).                                  \tag{5}
\]
Indeed apply the same Selberg calculation to $W(J)$ with $M>A+2$, add proper powers at cost $O_a(\sqrt N L^2)$ and the model contribution from marked (1). For a union of a fixed power of $L$ disjoint intervals, (5) follows with changed constants by increasing the initial saving. Thus a small marked mass controls the true absolute mass in any such union, with the stated additive accuracy. A graph-dependent union can be used in this dense inequality but need not be independent of the random slots in a sampling argument.

## 4. The two graphs and what the internal estimates allow

The [affine graphs](../deep/affine-graphs.md) use an auxiliary prime $p\asymp N/Q$ on each dyadic block $Q\le q<2Q$. Given the event $R$ that both map slopes $A,C$ are in $[0,\lfloor pQ^{-1/2+\sigma}\rfloor)$, the two intercepts are still independent uniform residues. Write $k=[Aq+B_0]_p,\ j=[Cq+D_0]_p$. On a wrap-free piece the reflected arguments are
\[
 P_1(q)=N-Aq^2-(B_0-mp)q,\qquad
 P_2(q)=N-Cq^2-(D_0-np)q.
\]
Three costs matter before choosing an external estimate.

1. If $k\ne j$ then $|P_1-P_2|=q|k-j|\ge q>N^a$. Even after division by $q$, under the conditional block marginals the probability that **any** label has $|k-j|\le N^a$ is
\[
 \ll \sum_Q Q(2N^a+1)/p \ll N^{-a}.
\]
This is a union bound using only the intercepts and the dyadic upper limit $Q\le N^{1/2-a}$. The chance that either map slope vanishes in any block is $\ll\sum_Q Q^{1/2-\sigma}/p\ll_a N^{-a(1/2+\sigma)}$ using $p>2Q$. Each event is too rare for the original sufficient probability $N^{-a\sigma/2}$ in [marked (5)](marked-prime-errors.md). These are size comparisons with that sufficient criterion.
2. There are $O(1+Q^{1/2+\sigma})$ pieces. Deleting all pieces shorter than $Q^{1/2-\sigma-\delta_0}$ for fixed $\delta_0>0$ costs $O_a(L^5Q^{-\delta_0})$ in the marked statistic for every seed, by the absolute per-label bound $O_a(L^5/Q)$. A full-block error $Q\log^{-A} Q$ applied separately on each surviving piece can still lose a polynomial factor. A result scaled to the window length, or a single aggregate estimate, is needed.
3. The restrictions on graph slopes have joint probability $\asymp Q^{-1+2\sigma}$ before conditioning in a block. A bound for exceptional unrestricted seeds of size merely $\log^{-A} Q$ as a fraction cannot be divided by this probability and retain a useful error. An exceptional set for starting points of integer intervals can sometimes be handled by a grid instead, as in §5. These are different sample spaces.

### 011

* Groups and graph, lines 20–118. Write $L_x=\log x$ and $T_x=\log L_x$. The source permits an $x$-dependent family with $\sum_\nu\sup|K_\nu|\le L_x^{C_1}$, and the coefficients depend on the big-group labels specified there. Each physical mark in a group divides the position, and the displacement is $k_0D$ where $0<|k_0|\le L_x^{C_2}$ and $D$ has $J$ prime factors from each of $O(T_x)$ groups. All group primes are $\le\exp(L_x^d)$ with $d<0.47$ fixed. Thus $|k_0D|\le\exp(O_J(T_x L_x^d))=N^{o(1)}$ for polynomial reference scales in $N$. This fails the displacement test above for the two actual arguments.
* Local transference, lines 162–187 requires $\sup_\Theta\|\mathcal T(\Theta)\|\le L_x^{-E_{\rm id}}$. Pairing, lines 1261–1333 allows an arbitrary second vector within the stated norm. The first must be independent of the mark list with supremum $\le\exp(O(\sqrt{L_x}))$, both norms $\le X^{1/2}L_x^{C_3}$, and the bound is $X L_x^{-E+2C_3}$ over $[X,2X)$. Neither the second vector nor the frequency supremum changes the set of edges. Moreover the prime labels, marked slopes and their products have no prime divisors in these groups. At scale $x\asymp N$ one can take $y=\exp(L^{0.48})$ in marked (1)–(5), which also removes such divisors from every nonzero model or prime entry $x_k$ after proper powers are dropped. The physical marking rule would remove those endpoints entirely.
* Uniform residue replacement, lines 236–289 has genuine flexibility. A fixed compatible path uses a modulus of size $\exp(o(L_x))$ and the alternating expansion costs $\exp(o(L_x))$ terms. Counting each class on an arbitrary translated interval of length at least $x^\gamma$ still costs $O(1)$ before normalization, i.e. $\exp(-\gamma L_x+o(L_x))$ in aggregate. The stated lemma deals with the path residue factors. In (3) the class counts for the marked profile instead come from (1). Applying the same counting argument directly to $\Lambda(P_1(q))\Lambda(P_2(q))$ would require a new distribution estimate.
* Shifted correlations, lines 41–88 permits $x$-dependent sequences, bounded residual coefficients and an interval in the designated rough slot. At least the first $\alpha$ must have harmonic discrepancy $\le L_x^{-B}$ on **all** intervals against characters and twists up to $L_x^B$, including principal characters. The rough slot, compulsory marks, $0<|k_0|\le L_x^C$, $Z=xL_x^{O(1)}$ and derivative bounds on $\Psi$ persist. Its arbitrary fixed log saving concerns the indicated harmonic sum. A cutoff changing by order one over a polynomially smaller subinterval of the position violates the first derivative bound.
* Type II, lines 86–116 allows an arbitrary bounded $\beta$ and puts interval restrictions into the tested $\alpha$. The saving $x L_x^{-D_*}$ refers to $mn=2u+1$ with the source candidate weight $A(u)$ and smooth outer cutoff. The determinant, lines 389–404 is $mh'-m'h=k_0$. The analogous C4 identity $x_k j-x_j k=N(j-k)$ instead has a factor $N$. Even after removing that factor, point 1 above rules out a frequent small shift. The freedom in $\beta$ gives no specialization to the desired two-prime array.

### 007

* Introduction, lines 20–92 and setup, lines 3–43 give one absolute power of $\log X$ for Liouville with fixed affine coefficients. The bounded multiplicative Elliott result is qualitative with the stated distance hypothesis. Affine reduction, lines 7–50 uses $l=a_1a_2$, $c_0=\min(a_2b_1,a_1b_2)$, $h=|a_1b_2-a_2b_1|$ and the difference $P(lX+c_0)-P(c_0)$. The progression estimate scales with the full endpoint, with no compensating $1/l$. Moving affine coefficients and a short late interval therefore pose two separate costs even before the change of arithmetic functions.
* Set $U=(\log X)^{1/A}$ with $A\ge1000$. Rough Fourier bounds, lines 35–51 allow every subset of the indicated rough integers in $D,2D)$ for $\tfrac12\exp(U^{0.995})\le D\le\exp(2U)$. [Rough-shift correlation, lines 124–225 gives $O_{h,l}(U^{-21/20})$ after averaging all $v\le Y$ and shifts $hz$ weighted by $1/z$. The residue Fourier expansion has absolute mass one. The two estimates of the shifted vector use $\sqrt{2h+1}$ and $2h+1$. A fixed subset of $z$ cannot encode a choice $z=z(v)$, and the short-interval Fourier input keeps the supremum outside the starting-point integral.
* Trace, lines 208–218 averages over origins in an interval of length at least $X^{1/2}$. Spectral estimate, lines 151–161 excludes at most an $\exp(-2\lfloor U\rfloor)$ fraction of such origins. This subpower fraction concerns origins, not graph seeds. Prefix conversion and final constants, lines 254–330 use $R_U=h\exp(100U+1)$, $M=\lceil\exp(103U)\rceil$ and a term proportional to $R_U/M$. A polynomially growing $h$ would invalidate even the required $M>R_U$. The final saving exponent is $1/(200\cdot 6WA)$ with thresholds depending on the fixed data. There are no excluded final scales for fixed data.
* The qualitative graph, lines 3–100 does allow arbitrary bounded vertex functions and coefficients $|a_d|\le1$. It keeps fixed $h$, a specialized core and center divisor kernel multiplying the edge $x\mapsto x+hd$, and a limsup as the averaging length tends to infinity with graph parameters fixed. It cannot supply an arbitrary changing kernel at the specified finite $N$.

## 5. Contrast with short-interval uniformity on the label

[Matomäki, Radziwiłł, Shao, Tao and Teräväinen, v2, (1.1), (1.4), Theorem 1.1(ii)](https://arxiv.org/html/2411.05770v2#S1) allow the polynomial phase to vary inside the supremum on each good starting window. At label scale $Q$ and $Q^{1/3+\varepsilon}\le h\le Q^{1-\varepsilon}$, the saving for $\Lambda-\Lambda^\sharp$ is $h\log^{-A} Q$ outside a set of starting points of measure $O_A(Q\log^{-A} Q)$, for each fixed $A$ and the fixed quadratic torus. [Graph transfer](graph-arxiv.md) and [its audit §§1–2](audit-graph-arxiv.md) give the grid argument. Here is the version including the scalar row normalizers for the label extension.

Choose $0<\sigma<1/6$ and $1/3<\nu<1/2-\sigma$, $h=\lfloor Q^\nu\rfloor$. Actual bad windows occupy integer starting cells, so averaging the grid offset gives $O_A((Q/h)\log^{-A}Q)$ bad full cells, independently of the seed. Split every good cell at wraps of both maps. The number of resulting pieces is $O(Q/h+Q^{1/2+\sigma})$. On each piece permit a linear combination of quadratic phases with total absolute coefficient sum $\le L^C$, independently chosen for that piece, each multiplied by a function with supremum plus total variation $\le L^C$. Every prefix is an allowed subprogression, so partial summation costs at most that variation norm. A bounded number of extra cuts for windows and inequalities per piece is harmless. The resulting good-cell error is
\[
 \ll_A (Q/h+Q^{1/2+\sigma})h L^{2C}\log^{-A} Q.
\]
On the bad cells and two end fragments use the pointwise discrepancy $O(L)$ for total cost $O_A((Q\log^{-A}Q+h)L^{2C+1})$. Thus the sum of label discrepancies is $O_{a,C,M,\nu,\sigma}(QL^{-M})$ for every fixed $M$, uniformly in all allowed seeds. One pair of divisibility tests has phase mass one. The model here is defined at reference scale $Q$, whereas (3) used the reflected scale $N$.

For the **label** extension set $K_0=H/Q$ and extend $A_q,B_q,V_q$ before the label restrictions as in [weighted graphs §3](../deep/weighted-graphs.md). To see bounded variation directly, each fixed $k$ has an interval of admissible integer $q$ in the block, with $(k,N)=1$ independent of $q$. On its marked support the positive-part formula uses a bounded number of monotone summands as $q$ varies, giving variation $O_a(1)$ including both jumps. For $V_q$ there are only interval indicators. Summing with $D(k)$ costs $O_a(K_0)$ since $\sum_{k\le 2K_0}D(k)\ll K_0$ by expanding the product and using $\prod_{\ell>2}(1+1/(\ell(\ell-2)))<\infty$. The same variation bound holds for $B_q$. Uniformly $V_q\gg K_0/S$ by joint (3), whose elementary counting proof holds for every integer $q$, and $B_q\gg K_0/L^2$. Hence $A_q/V_q$, $Qp^2/(BB_q)$ and $1/\log q$ have supremum plus variation at most a fixed log power, by the difference formula for reciprocals and $B\gg H/L$. The cuts defining the central window and diagonal and the two normalized logs are likewise allowed. Excluding nonunit and nonsquarefree rough labels from the model costs only $O(L(Q/z_Q+1)+Q/z_Q+\sqrt Q)$ positions, by counting multiples of prime divisors of $N$ at least $z_Q$ and of prime squares above $z_Q^2$. Proper powers on the prime side are negligible.

The remaining masks $w^*_{q,k(q)}$ and the actual two reflected prime discrepancies have no such variation estimate here. In particular (3) concerns sums along a **fixed** row over $k$, and the last grid argument concerns sums over varying labels with a restricted class of tests. Neither supplies a joint bound for the two marked true-prime errors along the sampled curves. The signed criterion of [marked §3](marked-prime-errors.md#3-the-conditional-graph-criterion-survives) remains open.
