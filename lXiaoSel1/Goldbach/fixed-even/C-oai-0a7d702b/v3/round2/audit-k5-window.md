# Independent paper check of the K5 switch and the signed window

12 December 2026. Reviewer nt_scout, audit 50, first assignment. All four fixed hashes matched. The [window draft](../scout/k5-window.md) has SHA-256 eee19ed022cd75a5cf2f5ad5f056f1dabc1326211985c5e13fc3a46313f14b73. I checked the frozen K5 extraction, SHA-256 cd2a94615bd8ed1779b2bbb10b208291aaae93fc66cc0641f1f3881cec2bded4. Its header identifies the [Zenodo source](https://zenodo.org/records/24956994/files/A-prime-plus-a-product-of-two-or-three-large-primes.pdf) by PDF hash c4c9d7d25e9a7af9dda4399cdb4d043853a1e1954848bb485d623aa358f66d55. The web reader did not return that PDF here, so the detailed K5 page checks use the pinned local text.

**Verdict.** The application of Proposition 5.3, the sieve subtraction, the $3.443$ coefficient, and the three signed tests pass on paper with the stated external input. The conclusion concerns the genuine reflected prime weights. It is conditional on the preprint's estimate, without a separate GRH assumption. The dispersion proof in K5 §§7–8 is outside my review. Numerical integration has a separate reviewer. I use its stated lower endpoints only to check the final implications. Section 3 gives a single-sequence way to apply the lower sieve that avoids any need to choose its weights separately for different primes within a short interval.

## 1. What Proposition 5.3 permits

In K5 pp. 12–13 the relevant lines are 1066–1069 for well-factorability, 1071–1093 for the shared hypotheses of Proposition 5.2, 1094–1121 for Proposition 5.3, and 1123–1182 for Lemma 5.4. The use of a variable integer residue $a=N$ is licensed by Proposition 5.3's explicit enlarged bound $0<|a|\le X(\log X)^{A_0}$. The product-box scale is $X=PM$, the logarithm in the draft is $L=\log x$, $x=N/2$, and $\Pi=x/(2L)$. On a retained box $x/3<X\le x$ eventually, hence $\log X=L+O(1)$.

The required coefficient on $p$ is the indicator of primes in an interval of $[P,2P]$. The other coefficient can be any fixed 1-bounded array in $[M,2M]$. There is no minimum relative length of the prime interval in Proposition 5.3. The explicit squarefree-divisor clause permits the restriction $d\mid\prod_{\ell<Q,\ell\nmid N}\ell$ without needing to prove that this restriction preserves well-factorability. The prime-row coefficient $c_r$ may be zero off eligible primes in the short interval, and it vanishes whenever $(r,N)>1$. The estimate controls a signed sum of remainders. Taking absolute values term by term in that sum would not be justified.

## 2. Fixed five-factor regions and the first sieve

Let $U$ be as stated in the window, a fixed symmetric finite union of polytopes with $t_i\ge.148$ and $\sum_i t_i=1$, using $t_i=\log p_i/\log n$. A genuine sorted tuple in the original product range has all $p_i\ge(x/2)^{.148}$ and its least prime is at most $x^{.2}$. A half-open partition of ratio $1+1/L$ has $O(L^2)$ cells in each coordinate. Keep just boxes meeting the sorted region and product interval. For their lower endpoints $P$ and $M$ as in the draft,
\[
 \frac{x}{2(1+1/L)^5}<PM\le x,\qquad x^{.14}<P\le x^{.2}.
\]
Every prime in the enlarged boxes exceeds $x^{.14}$ and $v$ lies in $[M,(1+1/L)^4M]\subset[M,2M]$ eventually. Requiring the four remaining primes to be ordered inside their intervals gives a 0–1 function of $v$ by unique factorization. All coupling of $p$ with $v$ is removed after selecting boxes. Even if the first two intervals coincide, the prime indicator remains an interval. Any fixed product has at most five possible distinguished prime factors. Choosing that factor fixes the ordered remaining tuple, and the disjoint intervals fix the box. This gives multiplicity at most five over all rectangles together.

The enlarged products lie in a relative $O(1/L)$ thickening of $(x/2,x]$, and the normalized log coordinates move by $O(1/L)$ or less. A lost strict ordering can occur only in a strip about an equality plane. Products with a repeated prime cost $O(x^{1-.14})$ times an absolute multiplicity by summing over square divisors. For the other products sandwich by arbitrarily small fixed enlargements of the support, the product interval and the ordering planes. The ordinary prime number theorem on the last prime and Mertens on the other four give density $1/\prod t_i$ in projection coordinates, with common scale $x/(2L)$. Symmetry leaves $1/5!$ on the sorted region since its tie planes have zero measure. Then shrink the enlargements. This proves the upper bound (4), including lower-dimensional pieces. The same proof with the model progression count of [the Möbius window §2](../scout/mu-window.md) gives the model identity on the original region. Its auxiliary exponent $.14$ is still strictly below $.148$. The argument does not assume the least-prime cutoffs of the named sets in K5 Lemma 6.2.

The $O(L^{10})$ boxes of size at most $x^{.21}$ together cost $o(\Pi)$ even at weight $O(L)$. In the other boxes $pv\asymp x$ and $N-pv\ge x/2$ eventually since $pv\le(1+1/L)^5x$. The original prime values all survive the upper sieve at $z_t=x^{25/128}L^{-4}$. Enlargement adds nonnegative contributions. The final conversion from counts to $a_n$ is bounded above by $(L+O(1))/S(N)$, where $S(N)$ has an absolute positive lower bound.

For sieve primes $\ell\nmid N$, use $\omega(\ell)=\ell/(\ell-1)$. The prime 2 is absent. The ratio of $W_N(u)$ to the full Mertens product has local factor $1-1/(\ell-1)^2$ at odd primes outside $N$, factor $\ell/(\ell-1)$ at odd primes dividing $N$, and factor 2 at 2. This gives $W_N(u)=(1+o(1))S(N)e^{-\gamma}/\log u$ uniformly at $u\ge x^\sigma$ for fixed $\sigma>0$, since the log of the omitted tail is $O((1+L)/u)$. The dimension-one inverse product bound with an absolute constant holds on all subintervals by comparison with the product over all odd primes and Mertens. One may take zero weights on prime powers above the first when needed for a higher-power condition.

Take $\sigma>0$ sufficiently small, for instance below $.1$, and $z_s=x^\sigma$. The ordinary upper sieve at level $x^{.49}$ gives (5). To check the remainder input, in the two-array argument of [Möbius window §2.1](../scout/mu-window.md) the arrays have squared norms $O(P),O(M)$, with $P,M\gg x^{.14}$ and $\max(P,M)\ll x^{.86}$. For a primitive conductor dyad of scale $R$ after separating the imprimitive multiplier, the large sieve bound before its harmonic weight is
\[
 \ll x/R+\sqrt{xP}+\sqrt{xM}+R\sqrt x .
\]
Here $R\le x^{.49}$ and large conductors start at a sufficiently large fixed log power. The last three terms have a power saving. Small conductors use Siegel–Walfisz at the endpoints of the prime interval, which needs no lower bound on its length. Omitting primes dividing the imprimitive multiplier costs $O(L)$ terms. The principal term has no unit loss for squarefree moduli built from primes below $z_s$, all smaller than the product factors. This gives an arbitrary fixed log saving in the sum of absolute remainders per box. Even the version of the first sieve with a $3^{\omega(d)}$ absolute weight follows by Cauchy, since $|R_d|\ll xL/d$ by bounded product multiplicity and $\sum_{d\le x}9^{\omega(d)}/d\ll L^9$. This avoids the minimum-length issue in the separate convolution statement (T3) quoted by K5.

## 3. Buchstab subtraction and well-factorable lower sieve

By the least sieving prime identity the count at $z_t$ is the count at $z_s$ minus $\sum_{z_s\le\ell<z_t,\ell\nmid N} S(\mathcal B_\ell,\mathcal P,\ell)$. Dropping the last incomplete interval of the partition with ratio $1+L^{-4}$ gives an upper bound. Within a complete interval $I_Q=[Q,(1+L^{-4})Q)$,
\[
 S(\mathcal B_\ell,\mathcal P,\ell)
 \ge S(\mathcal B_\ell,\mathcal P,Q)
              -\sum_{\substack{Q\le\ell'<\ell\\\ell'\in\mathcal P}}|\mathcal B_{\ell\ell'}| .
\]
The direction of this error matters since the lower bound is subtracted. For two distinct primes the total number across all boxes with $pv\equiv N\bmod\ell\ell'$ is $O(x/(\ell\ell')+1)$ by the multiplicity bound of §2. Brun–Titchmarsh gives $O_\sigma(L^{-5})$ for the harmonic mass in one interval since $\log(Q L^{-4})\gg_\sigma L$. There are $O(L^5)$ intervals, and the sum of the squares of the prime counts is at most $z_t^2$. This gives $O_\sigma(xL^{-5}+z_t^2)=o(x/L^2)$ for the total cost before conversion to prime log weights.

The precise classical input can be taken as [Wu, *Chen's double sieve*, Lemma 2.2, pp. 219–220](https://www.impan.pl/shop/publication/transaction/download/product/82961#page=6), with the order-one definition immediately preceding it. I also checked Iwaniec, *A new form of the error term in the linear sieve*, printed pp. 308–309. The latter theorem's displayed bilinear remainders use a specified level split. The all-splits form required by K5 Definition 5.1 is explicit in Wu's order-one statement and in K5 Lemma 5.4. I rely on that form, not on a quantifier interchange in the original display.

For clarity there is a direct way to use even a version not specifying simultaneous choice over sequences. At fixed rectangle and $Q$ take **one multiset** consisting of the disjoint union with repetitions of all $\mathcal B_\ell$ for $\ell\in I_Q\cap\mathcal P$. Its sieve count at $Q$ is exactly the sum of the separate counts. If there are no such primes skip this interval. Otherwise its main mass is
\[
 X_Q=|\mathcal C|\sum_{\ell\in I_Q\cap\mathcal P}\frac1{\ell-1}>1
\]
since $|\mathcal C|>x^{.21}$ and $\ell<z_t<x^{.21}$. Use sieve primes below $Q$ not dividing $N$ and the same $\omega$. For $d$ dividing their squarefree product, $d$ is coprime to every such $\ell$ including at an integral endpoint $Q$. The remainder is therefore
\[
 \sum_{\ell\in I_Q\cap\mathcal P}
 \left(\#\{(p,v)\in\mathcal C:pv\equiv N\bmod\ell d\}
                    -\frac{|\mathcal C|}{\varphi(\ell d)}\right).
\]
This supplies one bounded list of well-factorable weights per $Q$ and box before any application of Proposition 5.3, with no dependence on the individual row $\ell$. Applying K5 Lemma 5.4 to each sequence using its stated weight independence gives the same required estimate.

Take $0<\epsilon_1<1/8$ and $0<\eta<\min(\sigma/2,.005)$. The level $D_Q=X^{1/2-\eta}Q^{-1/2}$ tends to infinity by a fixed power. All lower-sieve and dispersion conditions hold:
\[
 X^\eta\le Q\le x^{25/128}L^{-4}\le X^{25/128},\quad
 Q\le D_Q^{1/2}\iff Q\le X^{(1-2\eta)/5},\quad
 X^\eta\le P\le X^{1/3}.
\]
In particular $(1-2\eta)/5>.198>25/128$. Use $R=Q$, $a=N$ and $c_r=1_{r\in I_Q\cap\mathcal P}$ in (3). The short interval is contained in $[Q,2Q]$. The lower-sieve main term has error $O(\epsilon_1)+o_{\epsilon_1,\sigma}(1)$ in its bracket. The finitely many signed remainder sums have $d$ restricted by a common squarefree product as allowed in Proposition 5.3. The total dispersion cost is $O_{\epsilon_1}(x L^{15-A_0})$ over the boxes and intervals for fixed $A_0>20$.

The correction from the restricted numerator in (3) to $|\mathcal C|$ is bounded absolutely. For any one prime $p_0\mid pv$,
\[
 \sum_{\substack{\ell,d\le x\\p_0\mid\ell d}}\frac1{\varphi(\ell d)}
 \le 2\sum_{\ell\le x}\frac1{\varphi(\ell)}
       \sum_{\substack{d\le x\\p_0\mid d}}\frac1{\varphi(d)}
 \ll L^2/p_0
\]
by $\varphi(p_0m)\ge(p_0-1)\varphi(m)$. The weight has modulus at most one by the split $1\cdot D_Q$, with only a bounded number of such weights for fixed $\epsilon_1$. There are at most five factors, all $>x^{.14}$. Disjointness of the intervals in $\ell$ and bounded multiplicity over boxes show that the sum of the corrections is $o(x/L^2)$. Thus the lower-sieve application supplies the required subtraction with no assumption of absolute dispersion in $d$.

## 4. Limit and the coefficient 3.443

Write $u=L/\log\ell$, $u_0=128/25$. Uniformly on the full intervals,
\[
 \frac{\log D_Q}{\log Q}=\frac{u-1}{2}-\eta u+o_\sigma(1).
\]
The sieve product contributes $S(N)e^{-\gamma}u/L$ to leading order while the harmonic prime sum gives $du/u$ with the endpoints reversed. Replacing $1/(\ell-1)$ by $1/\ell$ costs a vanishing error. The terms with $\ell\mid N$ have reciprocal mass $O(L/x^\sigma)$, and the last incomplete interval and $L^{-4}$ in $z_t$ shift the lower integration endpoint by $o(1)$. For fixed $\sigma$ the sieve arguments are on a compact set with a continuous lower function. After multiplication by the final log-prime weight the upper coefficient is therefore
\[
 e^{-\gamma}\left(\frac{F(.49/\sigma)}{\sigma}
 -\int_{u_0}^{1/\sigma} f((u-1)/2-\eta u)\,du
 +O(\epsilon_1/\sigma)+o(1)\right).
\]
Sum over boxes using (4), take the limsup in $x$ first, then send $\eta,\epsilon_1$ to zero for fixed $\sigma$, and only then send $\sigma$ to zero. This avoids varying the constants in Proposition 5.3 with $x$. Since $F(s)-1=O(e^{-s})$, the first main term is $1/\sigma+o(1)$ in the final limit. The conversion by $(L+O(1))/S(N)$ leaves no singular-series factor.

For $T>2$ the differential identity gives
\[
 \int_2^T(1-f(s))\,ds
   = T-2-[(T+1)F(T+1)-3F(3)]\ \longrightarrow\ 2e^\gamma-3 .
\]
Thus with $s_0=(u_0-1)/2=103/50$ and $sf(s)=2e^\gamma\log(s-1)$ on $[2,4]$,
\[
 e^{-\gamma}\left(u_0+2\int_{s_0}^\infty(1-f(s))\,ds\right)
     =4-e^{-\gamma}+4\int_2^{103/50}\frac{\log(s-1)}s\,ds .
\]
The last term is at most $4\int_0^{3/50}t\,dt/2=(3/50)^2$ by $\log(1+t)\le t$. With the stated elementary enclosure $e^\gamma<1.783$, the gap to $3.443$ is at least
\[
 \frac{3443}{1000}-\left(4-\frac{1000}{1783}+\frac9{2500}\right)
               =\frac{2251}{8915000}>0 .
\]
This proves the advertised constant on every fixed region, subject to the stated input. The positive margin permits the limiting argument without making an effective assertion on the first applicable $N$.

## 5. From genuine reflected primes to the three signed tests

Use $\nu\in\{.1498,.1499,.1500\}$, $0<\varepsilon<10^{-5}$ fixed, $\zeta=\nu-2\varepsilon>.148>1/7$, $z=x^\zeta$, $Y=x^{1/2-2\varepsilon}$ and $D=x^{1/2-\varepsilon}$. These last two cutoffs belong to the signed test and are independent of the level inside the K5 switch. The weight
\[
 \lambda_j(d)=\mu(d)1_{d_+\le Y}(1+(j-1)1_{\Omega(d_+)=3})
\]
has modulus at most five. In particular $-5$ is the value on a squarefree divisor made up of precisely three large primes with product at most $Y$. With extra small prime factors the value is $-5\mu(d_-)$ for such a large part, and a square factor always gives zero.

By [the signed window (4)](../scout/ford-window.md), scaling by five if necessary, $\sum_n w_n H_j(n)=o_\varepsilon(\Pi)$. If $p=P^-(n)<z$, pair the eligible divisors $d,pd$ with $p\nmid d$. Their large part is common, so the signs cancel whenever $pd\le D$. Powers of $p$ higher than the first have coefficient zero. This leaves exactly $D/p<d\le D$, including for nonsquarefree $n$. For primes $n$ in the original interval only the divisor one contributes. Since $\sum_p b_p\sim\Pi$ there, we obtain
\[
 \sum_{x/2<p\le x}a_p+\mathcal M_j
 =\Pi-\sum_{\substack{x/2<n\le x,\ n\ {\rm composite}\\P^-(n)\ge z}}w_nH_j(n)
          +o_\varepsilon(\Pi).
\]

On the remaining rough support every divisor equals its large part and the cutoff becomes $d\le Y$. There are at most six prime factors with multiplicity and $|H_j|\le5\cdot 2^6$. Summing over a repeated prime costs $O(x^{1-\zeta}L)=o(\Pi)$ including weights. The step from $\log x$ to $\log n$ has relative error $O(1/L)$. Discard width $10\varepsilon$ about singletons $t_i=\nu$ and all nonempty proper subset sums equal to $1/2$ in the common domain $t_i\ge.148$. This covers discrepancies in both cutoffs for sufficiently large $x$ depending on $\varepsilon$. The finitely many strips have volume $O(\varepsilon)$ under the bounded densities on this domain. The model identity and the fourfold prime upper bound of [the Möbius window §2](../scout/mu-window.md), still valid above $.148$ by the auxiliary exponent $.14$, bound the total cost by $O(\varepsilon\Pi)+o_\varepsilon(\Pi)$. This argument fixes each strip before taking the large-$x$ limit. No uniform asymptotic for shrinking regions is needed.

Away from these strips, sum over subsets of mass below $1/2$ with sign $(-1)^{|S|}$ and multiplier $j$ for triples only. Four elements have mass above half. For an even number of factors the pure sum vanishes since complements have equal signs and the full sum is zero.

* Two factors contribute zero. With three the value is $-2$ when all are below half and zero when one is above. Together with the leading one this gives the model term $B_3=1-F_3(1)/3+\int_{2\nu}^{1/2}F_2(t)F_1(1-t)\,dt$ in the notation of the draft.
* With four factors exactly one triple lies below half when one factor exceeds half, and otherwise none. This costs $(j-1)W_4$ with $W_4=\frac16\int_{3\nu}^{1/2}F_3(t)F_1(1-t)\,dt$. With six, ten triples out of twenty lie below half, costing $(j-1)W_6$ with $W_6=10F_6(1)/720$.
* With five, all singletons are below half. If $R$ pairs exceed half then exactly $R$ complementary triples are admitted. Thus $H_j=1-5+10-R-jR=6-(1+j)R$. Two disjoint large pairs are impossible. A triangle of large pairs would use more than $3/4$, leaving less than $.296$ for two factors. Pairwise intersecting edges without a triangle form a star, unique in its center when three or more edges occur. Hence $R\le4$.

Use $-wH_j=bH_j-aH_j\ge bH_j-a(H_j)_+$. The true upper estimate at $k=3.443$ applies only to the nonnegative five-factor positive part. Retain the full sign in the model. Let $V_r^*=V_5(R=r)$, $I_5=\int dV_5$, $J=2\int R\,dV_5$, $T_3=V_3^*+4V_4^*$ and $T_4=V_4^*$. For $j=1$ the positive part adds $2\,1_{R=4}$ to the signed value. For $j=2$ it adds $3\,1_{R=3}+6\,1_{R=4}$. Passing from $j=2$ to $j=5$, the signed value decreases by $3R$, but its positive part decreases by exactly $3\,1_{R=1}$. Therefore
\[
\begin{aligned}
 C_1&=B_3+(k-1)(-6I_5+J)-2kT_4,\\
 C_2&=B_3+(k-1)(-6I_5+\tfrac32J)-3kT_3+6kT_4-W_4-W_6,\\
 C_5&=C_2+3(kV_1^*-\tfrac12J-W_4-W_6).
\end{aligned}
\]
The final coefficient of $J$ is $3(k-2)/2>0$ after combining terms. A lower bound on $J$ suffices in that combined expression. The isolated difference $C_5-C_2$ would require the opposite direction on $J$. Use upper $T_4$ for $C_1$, upper $T_3$ and lower $T_4$ for the other two, and lower $V_1^*$ for the last.


## 6. Geometry, error budget and the exact endpoint

For (7), a center $c$ with three large edges satisfies $c>1/4$, since otherwise the center and three incident leaves alone have sum greater than one. Also $c\le1-4\nu$. Fix $i=3,4$ incident leaves and put $b=\max(\nu,1/2-c)$, $d_i=(1-c-ib-(4-i)\nu)_+$. There are $5\binom4i$ choices of center and selected leaves. This counts a four-star four times when $i=3$, precisely as required by $T_3$. Projected leaf volume is $d_i^3/6$. For a nonempty slice the product of the four leaves is at least $b^i\nu^{4-i}(1+d_i/b)$ by expanding about their lower endpoints. For the lower bound on $T_4$, the product is at most $((1-c)/4)^4$ by AM–GM. Dividing by $5!$ gives prefactors $1/36$ and $1/144$ and the stated directions in (7).

For (8), choose the unique large pair in ten ways. Given remaining coordinates $a,b,c\ge\nu$, let $t=a+b+c<1/2$ and $m=\max(a,b,c)\le t-2\nu<t/2$. The interval for one chosen coordinate is $(1/2-t+m,1/2-m)$ up to measure-zero boundaries, since both chosen coordinates must be at most $1/2-m$. Its lower endpoint exceeds $m$. No two remaining coordinates make a large pair. Integration over that interval against $1/[v(1-t-v)]$ yields
\[
  \frac2{1-t}\log\frac{1/2-m}{1/2-t+m}.
\]
Multiplying by $10/120$ gives the claimed prefactor $1/6$. The log is positive and has second derivative $(1/2-t+m)^{-2}-(1/2-m)^{-2}\ge0$ in $m$. First lower-bound $1/(abc)$ by $27/t^3$. The resulting triangle measure is uniform with projected area $(t-3\nu)^2/2$. By inclusion-exclusion the maximum of three uniform simplex components has tail $3(1-u)_+^2-3(1-2u)_+^2+(1-3u)_+^2$, whose integral from zero to one is $11/18$. Thus the mean after shifting and rescaling is $\bar m=\nu+(11/18)(t-3\nu)$. Jensen gives (8) with $(t-2\bar m)/(1-t)=(15\nu-2t)/(9(1-t))\in(0,1)$.

Subject to the independent numerical verification, the row $.1498$ gives $C_5\ge.000033177193$. Its gap above $.00003$ is $.000003177193$. First choose a sufficiently small **fixed** $\varepsilon$ so the loss $O(\varepsilon)$ is at most $.0000015$. Next take every even $N$ sufficiently large depending on this choice so the remaining loss is at most $.0000015$. A genuine miss makes the entire prime sum vanish, including any central representation. It follows that $\mathcal M_5\ge .00003\Pi$ with slack at least $.000000177193\Pi$. The dashes for the other two choices at that exponent do not establish negativity. No explicit $\varepsilon$ or finite threshold for $N$ is proved.

Finally, [the Möbius window §5](../scout/mu-window.md) still applies. If $1<n_-<x^\varepsilon$, $Yx^\varepsilon=D$ allows complete cancellation on the small part. Otherwise on the remaining small-factor support the first ordered prefix reaching $x^\varepsilon$ lies in $x^\varepsilon\le m<x^{\nu-\varepsilon}$. Every large factor is on the complementary side $r$. A shared prime is assigned only to the $m$ side for nonzero divisors. The right weight after separation has modulus at most $5\tau(r)$, the left at most $\tau(m)$. Dividing the right weight by five and using the same three Fourier comparisons gives loss $O(5L^3)$. The displayed $o_\varepsilon(x/L^4)$ fixed-even Type II estimate would therefore suffice. It is still an open input. The paper implication requires no GRH and confers no unconditional Goldbach conclusion.
