# A common residue class and simultaneous representations in individually high rows

12 December 2026. C4 follow-up to [the distinct-slopes note](joint.md), using a different orientation. This is a necessary condition for a missed even integer, conditional only on the cited internal complete-box sieve result and standard arithmetic inputs. No upper bound contradicting it is available here. Statements concern one even integer at a time.

## 1. Input and conclusion

Let $L=\log N$ and retain $S,D$ from [the preceding note](joint.md). Take
\[
 \tau=1.3333347,\quad \sigma=10^{-5},\quad \eta=10^{-6},\quad
 w=\sqrt{\log L},\quad W=\prod_{\ell\le w}\ell,\quad
 D_W=\prod_{\ell\le w,\ \ell\nmid N}\frac{\ell-1}{\ell-2}.
\]
Products use primes. Thus $W=L^{o(1)}$, $D_W\ll\log w$. Suppose $N$ is sufficiently large, even and has no representation by two primes over its **full range**.

There are fixed $a,c>0$, a scale $N^a\le K\le N^{1-a}$, a unit residue $b\bmod W$ and a set $\mathcal J$ of $h$ distinct slopes such that

* $K\le k<(1+\eta)K$, $(k,N)=1$, $P^-(k)>N^a$ and $(N-bk,W)=1$ for every $k\in\mathcal J$. We have $h\ge cK/(L(\log w)^2)$.
* Each $k\in\mathcal J$ individually has more than $1.3335 S D(k)N/(kL\log(N/k))$ prime representations $p+kq=N$ in the full range.
* Write $Q=N/K$ and let $\mathcal Q_b$ be the primes $q\nmid N$, $q\equiv b\bmod W$ in $[\sigma Q/(1+\eta),(1-\sigma)Q]$, and $M_b=\#\mathcal Q_b$. Put $d_*=SD_W/L$. Every selected slope also has more than $1.3334 M_b d_*$ hits within this same class. For **each fixed integer $r\ge2$**, a positive proportion (depending on $r$ and the fixed parameters) of the ordered distinct $r$-tuples in $\mathcal J$ have
\[
 \boxed{\displaystyle
 \#\{q\in\mathcal Q_b:\ N-k_iq\text{ prime for every }1\le i\le r\}
 > \tau^r M_b d_*^r\,G_r(\mathbf k).}                         \tag{1}
\]
Here $G_r$ is the full remaining local factor in (2) below. The proportion can be taken on tuples with $|G_r-1|=o(1)$. The construction of the class and set can be the same for every fixed $r$, with the lower bound on $N$ allowed to depend on $r$.
* There is also a growing-order consequence without the local normalization. For any fixed $0<\gamma<a$, at least one set of $\lfloor\gamma L/\log L\rfloor$ distinct individually high slopes in this same $\mathcal J$ shares at least $N^{a-\gamma-o(1)}$ primes in $\mathcal Q_b$. This last conclusion does not assert (1) for growing $r$.

For example the $r=2$ factor is $1.7777814222\ldots$. This is a lower bound on a joint representation ratio among selected rows. Taking roots does not improve the earlier single-row constant. The choice of $b$ handles the fact that a data-selected set of high slopes need not be equidistributed even modulo 3.

For an ordered distinct tuple set
\[
 G_r(\mathbf k)=
 \prod_{\ell>w,\ \ell\nmid N}
 \frac{1-\nu_\ell(\mathbf k)/(\ell-1)}{(1-1/(\ell-1))^r},
 \qquad
 \nu_\ell(\mathbf k)=\#\{k_i\bmod\ell:\ell\nmid k_i\}.              \tag{2}
\]
This is the local correction conditional on $q$ being prime in the selected progression. For $\ell\mid N$ all slopes are units so the $N-k_iq$ impose no further restriction on a unit $q$. For $\ell\le w$ all the restrictions have been met by construction. For all other $\ell$ the forbidden nonzero $q$ residues are exactly $N/k_i\bmod\ell$ for unit $k_i$. Relative to independent prime density at the $r$ outputs the full local product is $(SD_W)^rG_r$. The use of $L$ in $d_*$ costs a relative $O_r(1/L)$ for fixed $r$ since every $N-k_i q$ lies between $(\sigma-\eta(1-\sigma))N$ and $N$. We make no prime-tuple conjecture.

## 2. Obtain a dense set of individually high slopes

Use the strict gap in [the split-weight paper, §§4–5](../../../C-complete-split.zh.md), checked in [the independent review](../../../C-split-review.zh.md). Repeating that argument on $I=[\sigma N,(1-\sigma)N]$ is valid because both summands are comparable with $N$ and the full miss covers $I$. Fix a sufficiently fine **constant** mesh. For an interior excess box, write $k$ as the product of all but the largest prime factor, leaving the latter as $q$. The passage in [the complete-box proof, §5](../../../C-complete-whole.zh.md) gives a fixed positive harmonic mass of $k$ satisfying
\[
 R_{k,I}>1.33356\,\frac{(1-2\sigma)S D(k)N}{kL\log(N/k)}.         \tag{3}
\]
More explicitly, the first inequality (3) of the split-weight paper has a fixed positive margin before the mesh and truncation choices. Reserve part of it above $1.33356$ for the box average. Replacing the first $m-1$ coordinate denominators $\log(N-p)$ by $L$ costs $o(1)$ for the fixed mesh, by the boundary estimate there. Each such $k$ has factors bounded below by a fixed power, and $\log(N/k)/L$ has a fixed positive lower bound. Thus $D(k)=1+o(1)$ and the two-root upper sieve bounds each row by a fixed multiple of the benchmark. A positive mass in weights $D(k)/(k(1-\log k/L))$ above (3) follows, hence $\sum_{\rm high}1/k\gg1$. This step uses the box proof, not merely the statement that polynomially many slopes are high.

Split into $O_\eta(L)$ intervals $[K,(1+\eta)K)$. One interval contains a set $\mathcal H$ of $h_0\gg K/L$ high unit slopes. Decrease $a$ to keep all the strict factor and scale lower bounds. Each selected slope satisfies the claimed full-range bound since $1.33356(1-2\sigma)>1.3335$.

Let $\mathcal Q$ initially be the primes $q\nmid N$ in the interval defining $\mathcal Q_b$, without the progression condition, and put $M=\#\mathcal Q$. The interval contains all $q$ used in (3). Discarding primes dividing $N$ costs $O(L)$ per row. Also $M\le(1+o(1))Q/\log Q$ uniformly since $Q\ge N^a$. The bipartite edge count $E$ for $k\in\mathcal H,\ q\in\mathcal Q$ with $N-kq$ prime satisfies
\[
 \frac{LE}{SMh_0}\ \ge\ \frac{1.33356(1-2\sigma)}{1+\eta}-o(1)>1.3335.  \tag{4}
\]


## 3. A uniform upper sieve in a fixed unit class

For a unit $b\bmod W$ take any ordered distinct $r$-tuple of slopes from $\mathcal H$ with $(N-bk_i,W)=1$. For each fixed $r\ge1$ one has
\[
 \#\{q\in\mathcal Q_b:\ N-k_iq\text{ all prime}\}
       \ll_{a,r} M_b d_*^r G_r(\mathbf k).                     \tag{5}
\]
In particular $G_1= D(k)$ for the rough slopes here. This is an upper bound only, with constants independent of the class.

Here are details to allow for the growing $W$. Write $q=b+Wz$ so the $z$ interval has length comparable with $Z=Q/W$. For primes $\ell>w$, the restrictions on the $r+1$ forms exclude $\omega_\ell=1$ root if $\ell\mid N$ and $1+\nu_\ell$ otherwise. No roots occur for $\ell\le w$. Take $R_1=Z^{1/20}$ and $Y_1=R_1^{1/(20(r+1))}$. All primes counted exceed $Y_1$. Let $g(\ell)=\omega_\ell/\ell$ for $w<\ell\le Y_1$, and restrict divisors to squarefree products of these primes. For sufficiently large $N$, $0<g(\ell)<1/2$.

The elementary Selberg square with $\lambda_1=1$ and support $d\le R_1$ has minimum main density
\[
 \left(\sum_{d\le R_1}\prod_{\ell\mid d}\frac{g(\ell)}{1-g(\ell)}\right)^{-1}.
\]
This follows by the same finite diagonalization as in [§2 of the Selberg-weight proof](../../../C-complete.zh.md), valid for any such multiplicative $g$. In particular $|\lambda_d|\le\prod_{\ell\mid d}(1-g(\ell))^{-1}\le2^{\omega(d)}$. The total CRT rounding error is at most $R_1^{2+o(1)}$ since an lcm has at most $(r+1)^{\omega([d,e])}$ roots. The denominator displayed above retains at least half the full product. Indeed in the independent model of divisors with inclusion probabilities $g(\ell)$ the expected log-product is at most $(r+1)\log Y_1+O_r(1)<(\log R_1)/2$. Markov gives the claim. The resulting upper bound is
\[
 \ll Z\prod_{w<\ell\le Y_1}(1-\omega_\ell/\ell)+R_1^{2+o(1)}.
\]

For $\ell>w$, $1-\omega_\ell/\ell$ equals $(1-1/\ell)$ times the conditional passing probability on units. Insert the baseline $(1-1/\ell)^{r+1}$. The correction on $\ell>w$ is exactly the local factor of $S^rG_r$. At $\ell\le w$ the correction for omitting the baseline entirely is $(1-1/\ell)^{-r-1}$, giving the factors of $(W/\varphi(W))(SD_W)^r$ there. Extending the normalized product beyond $Y_1$ costs a factor $1+o_{a,r}(1)$ uniformly. Away from divisors of $N\prod k_i\prod_{i<j}(k_i-k_j)$ each local correction differs from 1 by $O_r(\ell^{-2})$. The other primes cost $O_r(1/\ell)$ each and number $O_r(L)$. The lower bound $G_r\gg_r1$ follows since $\nu_\ell\le r$ and $w>2r+2$ eventually. Mertens' bound gives $(\log Y_1)^{-r-1}\ll_{a,r} L^{-r-1}$ for the baseline. Finally Siegel–Walfisz gives $M_b=(1+o(1))M/\varphi(W)\asymp Q/(\varphi(W)\log Q)$ uniformly in unit classes. These estimates prove (5), absorbing the power-saving rounding term.

## 4. Select one class before specifying the order of the moment

Let $\mathcal H_b=\{k\in\mathcal H:(N-bk,W)=1\}$, $h_b=\#\mathcal H_b$. Every $k$ is compatible with exactly a fraction $1/D_W$ of the unit classes by CRT. All actual edges in a class have compatible slopes, since their output primes exceed $w$. Let $E_b$ count them. For nonempty classes define
\[
 T_b=E_b/(M_b h_b d_*),\qquad
 \mu_b=M_b h_b D_W/(M h_0).
\]
We have $\sum_b\mu_b=1+o(1)$ by the uniform prime counts, and $\sum_b\mu_b T_b=LE/(SMh_0)$. The one-row case of (5) gives $T_b\ll_a1$ uniformly. Classes with $h_b<h_0/(\log w)^2$ have total weight at most $D_W/(\log w)^2=o(1)$. Hence by (4) there is a class with
\[
                 h_b\ge h_0/(\log w)^2,\quad T_b>1.33345.        \tag{6}
\]
Fix this class. Within $\mathcal H_b$ retain just those rows having more than $1.3334 M_b d_*$ hits in $\mathcal Q_b$. Call the resulting set $\mathcal J$, with cardinality $h$. The cap (5) at $r=1$ and the gap in (6) give $h\gg_a h_b$. Write $T_+$ for the ratio of the number of retained edges to $M_b h d_*$. Thus $T_+>1.3334$. Selection has made no use of the eventual order $r$.


## 5. Local factors for a data-selected set

The average below is uniform for any selected $\mathcal J$ of the indicated size and roughness. For ordered distinct $r$-tuples with uniform counting probability,
\[
                            \mathbb E|G_r-1|=o_{a,c,r}(1).       \tag{7}
\]
Indeed, except at primes dividing $\prod k_i\prod_{i<j}(k_i-k_j)$, the factor in (2) is $1+O_r(\ell^{-2})$. All the factors are at least $1-O_r(\ell^{-2})$, and those dividing $\prod k_i$ cost in total $1+O_{a,r}(N^{-a})$ by roughness. Thus for a sufficiently large fixed $C_r$,
\[
 1-O_r(1/w)\le G_r\le (1+O_{a,r}(1/w))
    \prod_{i<j}F(|k_i-k_j|),\quad
 F(t)=\prod_{\ell>w,\,\ell\mid t}(1+C_r/\ell).
\]
Put $m=\binom r2$. It suffices by Hölder to show $\mathbb E F(|k-j|)^m\le1+o(1)$ for a uniformly chosen distinct pair. Expand $F(t)^m=\sum_{d\mid t} f(d)$ with squarefree support on primes $>w$ and $0\le f(\ell)\le C'_r/\ell$.

For $1<d\le L^8$ all slopes are units modulo $d$. For any unit residue $v$,
\[
 \#\{j\in\mathcal J:j\equiv v\bmod d\}\ll_a K/(\varphi(d)L).
\]
Enlarge the set to all integers in the interval with least prime factor above $N^a$. Fix the product $u$ of their prime factors other than a largest one. The last prime lies in $[K/u,(1+\eta)K/u)$ with $K/u\gg N^a$, in a single unit class if $(u,d)=1$. Siegel–Walfisz gives $O_a(K/(u\varphi(d)L))$, and $\sum 1/u=O_a(1)$ by the prime harmonic bound. Consequently the contribution for $1<d\le L^8$ is at most
\[
 O_{a,c,r}((\log w)^2)
   \left(\prod_{\ell>w}(1+C'_r/(\ell(\ell-1)))-1\right)
     \ll_{a,c,r}(\log w)^2/w.
\]
For $d>L^8$ use $j\ne k$. There are at most $2K/d$ such $j$ congruent to $k$, even among all integers of the interval. Thus this part costs
\[
 O_{a,c}(L(\log w)^2)\sum_{d>L^8}f(d)/d
 \ll_{a,c,r} L^{-3}(\log w)^2
\]
because $\sum f(d)/\sqrt d\le\prod_\ell(1+C'_r\ell^{-3/2})<\infty$. This proves (7), without assuming equidistribution of the chosen high slopes.

## 6. Count the common primes

For $q\in\mathcal Q_b$ let $d_q$ be its number of neighboring slopes in $\mathcal J$. Write $(d)_r=d(d-1)\cdots(d-r+1)$. The average of the left side of (1) divided by $M_b d_*^r$ equals
\[
 \frac1{M_b}\sum_{q\in\mathcal Q_b}\frac{(d_q)_r}{(h)_r d_*^r}
 \ \ge\ T_+^r-O_r((h d_*^r)^{-1}).
\]
Indeed $(d_q)_r\ge d_q^r-\binom r2 h^{r-1}$ by counting repeated slots. Use the denominator bound $(h)_r\le h^r$ on the original nonnegative numerator and Jensen. The error vanishes for fixed $r$. By (5), the ratio for each tuple is $\ll_{a,r}G_r$. By (7) the exceptional set $|G_r-1|>\sqrt{\mathbb E |G_r-1|}$ has vanishing probability and contributes $o(1)$ to both means. If the expectation vanishes the exceptional set is empty. On the rest the bound is uniform. Since $1.3334^r>\tau^r$, a fixed positive fraction must satisfy (1). This proves the claimed result on simultaneous high rows.

For the growing order $r=\lfloor \gamma L/\log L\rfloor$ use $(d_q)_r\ge(d_q-r)_+^r$ and convexity instead. The mean number of common neighbors is at least
\[
 M_b(T_+ d_*-r/h)^r\ge N^{a-\gamma-o(1)}
\]
since $h\ge N^{a-o(1)}$, $M_b\ge N^{a-o(1)}$, and $T_+ d_*\gg1/L$. At least one tuple has this many common primes. This argument does not invoke (5) or (7) at growing order.

## 7. Remaining obstruction

The simultaneous observations grow as powers of the single-row excess in (6). They are subject to the same caveat as any high-moment test. The upper constants of (5) also grow with the dimension. No bound close to the local benchmark, at the stated density of high slopes, has been obtained here. To contradict (1) it would suffice, for one fixed $r$, to prove that uniformly in such scales, classes and slope sets only a vanishing fraction of near-unit-local tuples can exceed the threshold. No such general uniform theorem has been used. The support-filtered signed test in [the preceding note](joint.md) probes a different observable.
