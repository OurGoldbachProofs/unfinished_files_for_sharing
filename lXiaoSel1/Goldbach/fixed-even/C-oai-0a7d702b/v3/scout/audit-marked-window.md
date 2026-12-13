# Independent audit of the marked Möbius boundary

Astra, non-author review for audit 47, assignment 4. The reviewed [marked-window.md](marked-window.md) has SHA-256 329908fb56219852752651c86ee1b05657d440a99d72e472d49a1959bd798961, equal to the frozen entry.

**Verdict.** I find the three claims in (1), the surviving factor condition and the conditional miss implication valid under the *stated* external input. The threshold replacement is one-sided and its cost sums once across the partition. The paper never obtains a power-scale estimate on the residual sign. In §5 I obtain a sharper count showing that the surviving factor condition alone removes a negligible fraction of the counted set.

## 1. Check against the pinned text

I retrieved the [original K1 PDF, record 24832945](https://zenodo.org/records/24832945/files/A-bilinear-estimate-at-a-Goldbach-target.pdf?download=1#page=12), 833643 bytes, SHA-256 239c85329ac78bcfa5f3a6d4a55d5a9af25226f7b955d850a01c048898ff6a8b. The extracted pages 2 and 9–12 agree after removing whitespace with the local text, whose own SHA-256 is 82e76e604dcc75d020a13a33dacef041fada5765a6a284923d057a7402af5374. The theorem invoked is Corollary 2.8 in this version. Its zero-free assumption is Hypothesis 1.1, a common constant $\beta_0<1$ for all Dirichlet characters. This audit checks the implication using that corollary. It does not verify the preprint's underlying determinant argument or the zero-free assertion.

The original (2.2) requires $\theta_2+\iota<\varrho<1-\theta_2-\iota$. With the proposed values the two endpoints are $1/4+\theta/2$ and $3/4-\theta/2$, strictly on either side of $1/2$. Also $\theta<\zeta=(1+\theta)/2<1$ and $0<1-\zeta<1/2$. Definition 2.1 asks for a ratio at least 7 between successive selected $\lambda_i$, not between the endpoints in prime size. Spacing three indices gives ratio at least 8. The initial scale is at least $B\log L$, the last selected scale is $\le L^\theta/2$, the primes lie in the prescribed half-open bands excluding divisors of $N^*=N$, and $K$ is fixed before $N$ grows. Thus all selections are valid for the original parameters. In particular these applications do not require the later relaxation of (2.2).

In K1 (2.5), $G_c=V^{-1}\sum_{a\mid n,\ a\in\mathcal A}c(n/a)$ with $V=\prod_i V_i$ on the selected bands. Uniformly $1/2\le V_i\le1$ eventually by (2.3), so the form in the reviewed paper equals $V G_c$. There is **no** individual prime coefficient. The dependency of the mark exponent on $K$ and the requested saving is legitimate by taking $B$ last.

Let $u=N-n$ with $x=N/2$ and $n\in I\subset(x/2,x]$. Then $u\in N-I\subset[N/2,3N/4)$, hence within the corollary's product interval for $\eta_{\rm K1}=1/4$. The two Vaughan variables exceed $U=x^{1/5}$. Every active dyadic lower endpoint exceeds or equals $U/2>N^{1/6}$ eventually. Restrict the first variable to the intersection of its dyad with $(U,\infty)$. Its coefficient is exactly K1's $\nu(m)1_{(m,N)=1}$, where K1's $\nu$ here denotes $\mu R_Z$ for $Z=\exp(L^\zeta)$, unrelated to the exponent $.1515$. The second coefficient may include the cutoff $r>U$, the dyad, $R_Z(r)$ and the coprimality test. Its absolute value is at most $\sum_{\ell\mid r}\Lambda(\ell)=\log r\le L$ on the active range, admissible with $C=2$. Here $\ell$ ranges over all positive integers, including prime powers. Both coprimality tests are automatic when $(n,N)=1$.

The corollary itself allows a sharp condition $mr\in N-I$ with these two dyads. Its statement does **not** impose $M_1M_2\ge N/4$ for the original dyadic endpoints or require that the entire rectangle lie within the product interval. Applying Theorem 2.6 directly to each original rectangle without the extra subdivision could fail. The preprint already handles this in the corollary. Its second coefficient and unit cofactor function are arbitrary, even if they depend on $N$ and the particular pattern. There are $O(L^2)$ dyad pairs. A saving exponent $A'+4$ in the corollary leaves room after summation. The corollary incorporates the extra exponent in its own choice of $k_0$.

## 2. Uniform Type I calculation

I checked the needed part of [the reflected draft §2.1](hughes-reflected.md) against [Hughes, Lemmas 21–23](https://arxiv.org/pdf/2612.15815v1#page=19) and [the sifted Vaughan decomposition](https://arxiv.org/pdf/2612.15815v1#page=22). The use of their proofs matters because the shift is growing and the mark spacing differs. The following gives the uniformity checks independently of the subsequent register analysis.

* Restricting to $(n,N)=1$ means replacing $\gamma(h)$ by $\gamma(h)1_{(h,N)=1}$ since every $a$ is a unit modulo $N$. If $u=N-n$ is prime then $n\le u$, and the sole equality possibility $n=u=x$ is impossible on the product support with $a,h>1$. If $B_y(u)\ne0$ the discarded indices have a common prime with $N$ of size at least $y$. Their number is $O(xL/y)$, and $|F(n)|\le\tau(n)$ gives cost $O(xL^{O(1)}y^{-1/2})$ by Cauchy. A change between strict and weak cutoff at $y$ has the same bound. Prime powers cost $x^{1/2+o(1)}$ including multiplicities. The factor $1/S(N)$ is bounded.
* The rough indicator is completely multiplicative. In the first Type I term write $\log k=\log u-\log d$ for $u=dk$. The second term has $u=d\ell k$, $d,\ell\le U$. In both, expand $R_Z(k)$ by squarefree sieve divisors $e\le E=x^{1/100}$. Expand the model at $y$ similarly. Any lost term requires a smooth divisor of $u$ exceeding $E$. Rankin at $1/\log Z$ gives an exceptional count $O(xL^{O(1)}\exp(-cL^{1-\zeta}))$. Fixed moments of divisors of $u$ and of $N-u$ suffice by Hölder. The resulting moduli $j=de,d\ell e,e$ are $\le x^{.41}$ and can be restricted to $(j,N)=1$ by the support. Their grouped coefficient bounds involve fixed divisor powers and log powers independent of $K$. The $\log u$ factor costs at most $O(L)$ by partial summation over subintervals.
* For the character splitting, if $ah\equiv N\bmod j$ with $(j,N)=1$, then $a$ is a unit modulo $j$. The total absolute progression bound is $\sum_{a\in\mathcal A}(x/(aj)+1)\ll_K x/j$ since $\sum_a1/a=V$ and $|\mathcal A|=x^{o(1)}$. In the large-sieve calculation of Hughes Lemma 21, a dyadic size $M$ for $a$ and conductor size $R$ give the bound
\[
 \ll R\sqrt x+\sqrt{xM}+x/\sqrt M+x/R
\]
before log losses. Here $R\le x^{.41}$, $M\ge L^B/2$ and $M\le\exp(KL^\theta)=x^{o(1)}$, and the other coefficients are arbitrary bounded functions of $h$. There is no dependence on a fixed residue. After dyadic and Perron costs the bound is $O(xL^3(R^{-1}+L^{-B/2}))$. For $R\le L^{B/10}$ the first term dominates. The Hölder step of Lemma 22 uses a first absolute moment with the large-sieve bound and a divisor-weighted moment $\ll xR L^{O(1)}$ by character counting. Exponents $2/3,1/3$ respectively give the $R^{-1/3}$ saving. Above $L^{B/10}$ subtract the low conductors from the full progression bound just proved and use the summed large-sieve bound for the high conductors. This gives $O(xL^{C_2}R_0^{-1/3})$ for the discarded part above $R_0\le L^{B/10}$ with $C_2$ independent of $K,B$ and the residue.
* At conductor $r\le R_0<y<Z$ the condition $r\mid j$ reduces to $r\mid e$. The residual coprimality test in the conductor expansion is $(j,nN)=1$. For the rough $d$ factor, Lemma 23's convolution argument works with $nN\le 2x^2$. In the absolute Euler bound at $1/(2\log Z)$ the extra primes above $Z$ dividing $nN$ cost $1+O(L/Z)$. The tail above $U^{1/2}$ then saves $\exp(-cL^{1-\zeta})$ up to logs. Below that threshold the classical Möbius estimates save $\exp(-c\sqrt L)$, sufficient since $1-\zeta<1/2$. Consequently the sum of $\mu(d)/\varphi(d)$ on this rough coprime support is negligible, and the sum with $-\mu(d)\log d$ in the numerator has leading value $C_Z(1+O(L/Z))$ with $C_Z=\prod_{p\le Z}(1-1/p)^{-1}$. The common-prime error in separating $d,\ell$ is $O(L^{O(1)}/Z)$ by summing $p^{-2}$ over $p>Z$ and using $\varphi(d\ell)\ge\varphi(d)\varphi(\ell)$. Thus the log-free rough sum kills the $\log u$ and second Vaughan parts, leaving the positive $C_Z$ from $-\log d$.
* On extending the $e$-sum to the full sieve product, the Rankin argument with local weights $1/(p-1)$ again saves every log power. For $s=Z,y$ the surviving conductor coefficient, before the harmless rough error, is
\[
 C_s\,\frac{\mu(r)}{\varphi(r)}1_{(r,nN)=1}
          \prod_{\substack{p\le s\\p\nmid rnN}}
               \left(1-\frac1{p-1}\right).
\]
Here $C_s$ uses the weak cutoff after the endpoint adjustment. The expression vanishes simultaneously on both sides for nonsquarefree $r$ or $(r,nN)>1$. Since $2\mid N$, no other zero arises. The ratio of the nonzero coefficients at $Z$ and $y$ equals
\[
 \prod_{\substack{y<p\le Z\\p\mid nN}}\frac p{p-1}
 \prod_{\substack{y<p\le Z\\p\nmid nN}}\left(1-\frac1{(p-1)^2}\right)
       =1+O(L/y).
\]
Only log powers are lost in summing the low conductors and characters against $F$. This verifies the model comparison uniformly. In particular $y$ need not exceed the marking primes.

This establishes (2) with the external corollary. No signed coefficient extension of K1, no polylogarithmic version of a fixed-shift Hughes assertion, and no GRH estimate beyond the specified K1 input is involved.

## 3. Pattern choice, divisor separation and threshold errors

Write $n=ah$ again. If a band prime divides $n$ twice, the set of all such $n$ has size $\ll xL^{-B}$ even summing over all bands. For a fixed pattern the absolute coefficient after filling the omitted squares is at most $\sum_{a\mid n}\tau(n/a)\le\tau(n)^2$. This also dominates the original divisor sum. The resulting absolute cost per pattern is
\[
 \ll L\left(\sum_{n\le x}\tau(n)^4\right)^{1/2}(xL^{-B})^{1/2}
 \ll x L^{17/2-B/2}.                                                  \tag{A}
\]
There is no divisor exponent depending on $K$.

On the remaining integers a greedy choice of an occupied band skips at most two further occupied indices, so $6K$ occupied bands provide the required $2K$. The tuple average divides by the product of the **numbers of distinct prime divisors** in the selected bands. For each tuple and divisor $d$ the membership subset $I_0$ is unique. Either $I_0$ or its complement supplies $K$ specified labels. In the inclusion case, divide $d$ by their product $a$, and in the exclusion case leave $d$ intact. Off the discarded squares $(a,h)=1$, so in either case $e=d/a^{\delta_0}$ is a divisor of $h$. The multiplier is $(-1)^{K\delta_0}\mu(e)$ and $d_+=e_+$ since $W<z$.

Conversely a given $a,h,e$ on this support and the remaining marked primes satisfying the pattern reconstruct the original labeled divisor. For a band contributing to $a$, the count for $n$ is $1+\omega_i(h)$ even when other primes from the same band divide $h$. For the other bands it is $\omega_i(h)$. Thus every pattern test and denominator is independent of $a$ once $h,e$ are fixed. The remaining tuple count is at most the product of the counts in the unextracted selected bands. The normalized coefficient is bounded by one, and the filled-in sum over all $(a,h)$ only changes the answer by (A). This is exactly where the absence of phases on the marked primes is used.

For $\delta_0=0$ the threshold is $e\le D$, already independent of $a$. For $\delta_0=1$, use disjoint half-open subintervals with left endpoint $t_0$ and right endpoint $\le(1+\delta)t_0$ for $\delta=L^{-C_4}$. The actual test is $ne\le Dh$. Replacing it by $t_0e\le Dh$ can only add terms. On the difference,
\[
            D<ae=ne/h\le (1+\delta)D,\qquad ae\mid n .
\]
This divisibility holds after the squares have been filled in, since $e\mid h$ suffices. Taking absolute values of the changed terms, the union of intervals uses each integer $n$ once. Hence the total error per pattern is at most
\[
 \ll L(xL^{15})^{1/2}
       \left(\sum_{D<d\le(1+\delta)D}\frac xd\right)^{1/2}
 \ll xL^{17/2}(\delta+D^{-1})^{1/2}.                                  \tag{B}
\]
There is no extra factor $L^{C_4}$ in (B). The post-replacement weight in each interval is bounded by $\tau(h)$. For $\tau(h)>L^{C_6}$ the total loss over intervals is bounded by
\[
 L^{1-C_6}\sum_{a\in\mathcal A}\sum_{h\le x/a}\tau(h)^2
                  \ll_K xL^{4-C_6}
\]
using $\sum 1/a=V$. For the rest, divide by $L^{C_6}$ to qualify as $c(h)$ and pay back this factor and the number of intervals when applying (2).

## 4. A consistent order of choices

For example, take integer ceilings of $C_4=2A_*+26$, $C_6=A_*+10$, then $A'=A_*+C_4+C_6+6$. Use Corollary 2.8 with $A=A'+4$, $C=2$, $\delta_{\rm K1}=1/6$, $\eta_{\rm K1}=1/4$ and the fixed parameters in §1. Choose fixed $K$ at least its required $k_0$. Let $C_2$ bound the conductor losses from §2 and put $R_0=L^{3(A'+C_2+5)}$. Finally take integer $B$ at least
\[
 \max\{B'_0(K),\ 30(A'+C_2+5),\ 2A_*+30,\ 2\}.
\]
This leaves room for the $\log u$ partial summation and ensures $R_0\le L^{B/10}$. Formulae (A), (B), the cofactor truncation and the rescaled application of (2) all save at least $A_*+3$ powers of $L$ per pattern for large $N$. The number of patterns is at most $\binom{J}{2K}2^{2K}\ll_K(\log L)^{2K}$ since $J=O(\log L)$. For these fixed choices this is eventually $\le L$ and there are eventually enough bands. No saving exponent has to be chosen in response to a growing $K$.

## 5. The remaining mass

Put $b(n)=\#\{i:\omega_i(n)>0\}$ and $d_0=6K-1$. Write
\[
 v_i=\prod_{p\in\mathcal P_i}(1-1/p),\quad
 V_{\rm empty}=\prod_{i=0}^{J-1}v_i,\quad
 W=\exp(2^J B\log L).
\]
The following more precise count follows by the same elementary inclusion-exclusion as in the paper,
\[
 \boxed{\displaystyle
 \#\mathcal R=(1+o(1))\,\frac{x}{2}\,
              \frac{B\log L}{\log W}\,\frac{J^{d_0}}{d_0!}.}             \tag{C}
\]
The factor $\log W$ keeps the rounding of $J$ explicit. To check this, for any union of bands the number avoiding all its primes equals $x/2$ times the corresponding survival product with error $O(xL^{-3}+W^{O(j)})$, $j\asymp C_7\log L$. The two consecutive Bonferroni bounds have main-term gap at most $x(\mathrm e\sum 1/p\,/j)^j$ and each divisor count incurs at most a unit endpoint error. The selected squarefree moduli are $\le W^{O(j)}=x^{o(1)}$ and are each counted once per bracket. The gap has the claimed size for large enough fixed $C_7$ since $\sum 1/p=O(\log L)$.

For an exact set $T$ of occupied bands with $|T|\le d_0$, require emptiness outside $T$ and include-exclude also the empty events within $T$, costing at most $2^{d_0}$ applications. Its main density is $V_{\rm empty}\prod_{i\in T}(1-v_i)/v_i$. By Mertens and $\sum_{p\mid N,\ p>L^B}1/p=O(L^{1-B})$,
\[
 V_{\rm empty}=(1+o(1)) B\log L/\log W,\qquad
 v_i=\tfrac12+o(1)
\]
uniformly. Consecutive bands cover all primes in $(L^B,W]$ except the excluded divisors of $N$. As $J\to\infty$ with fixed $d_0$, the sum over $T$ is dominated by $|T|=d_0$. All bracket errors together are negligible. This proves (C), which implies the stated upper bound even with one fewer $\log L$ factor. In particular $\#\mathcal R\asymp_{K,B,\theta}x L^{-\theta}(\log L)^{6K}$.

**Surviving factor.** Choose $2\theta<\gamma<1$. The upper sieve with the same consecutive brackets on $W<p\le\exp(L^\gamma)$ bounds the number having no prime factor in $(W,z)$ by $O(xL^{\theta-\gamma})=o(\#\mathcal R)$, since $\exp(L^\gamma)<z$ eventually. Thus imposing the existence of a prime factor in $(W,z)$ alone preserves the full main term (C).

Even an additional demand that the small-prime part be larger than $x^\varepsilon$ leaves a positive proportion at the counting level. For $p\in(x^{.10},x^{.14}]$ prime, $W<p<z$ eventually and $b(ph)=b(h)$. The proof of (C) on $(x/(2p),x/p]$ has the same uniform relative error since $x/p\ge x^{.86}$ and all bracket periods used for individual terms are $x^{o(1)}$. Summing over $p$ counts $(\log(1.4)+o(1))\#\mathcal R$ incidences by Mertens. Each integer has at most ten such labels. This gives a lower bound $(\log(1.4)/10+o(1))\#\mathcal R$ for the additional size condition together with the surviving factor condition. These are counts of candidate indices only. They assert no comparable lower bound on the support of $H$ or on its signed correlation with $w$.

**Actual weights.** If $P^-(n)<z$ and the entire part $n_-$ below $z$ is at most $x^\varepsilon$, then for each admissible $d_+\le Y$ dividing $n$ all divisors $d_-\mid n_-$ are allowed since $x^\varepsilon Y=D$. Their Möbius sum is zero. Therefore $H(n)\ne0$ requires $n_->x^\varepsilon$ in this case. If no prime factor lies in $(W,z)$, then $n_-$ is $W$-smooth. Its required size gives an upper count
\[
 x\exp(-\varepsilon\log x/\log W)
       \prod_{p\le W}(1-p^{-1+1/\log W})^{-1}
   \ll xL^{O(1)}\exp(-c_\varepsilon L^{1-\theta}).
\]
Cauchy with $\sum_{n\le x}\tau(n)^2\ll xL^3$, $|H|\le\tau$ and $|w|\ll L$ absorbs this even with any prescribed log saving. The inequality at the exact endpoint $x^\varepsilon$ only strengthens the stated support.

Finally, if $p=P^-(n)<z$, pairing $d,pd$ with $p\nmid d$ cancels exactly on $d\le D/p$ because $(pd)_+=d_+$, $\mu(pd)=-\mu(d)$ and all higher $p$-powers have zero Möbius weight. Every marked index has $P^-(n)<z$ since $W<z$. This proves the second line of (1) from the first with the stated sign. By [mu-window (2)](mu-window.md) a miss forces a positive multiple of $x/\log x$ in the residual signed sum after choosing $\varepsilon$ sufficiently small and then $N$ sufficiently large, for instance with $A_*>2$. The counting estimates are much larger than this scale. Neither (C) nor the cutoff reduction supplies the missing upper bound.
