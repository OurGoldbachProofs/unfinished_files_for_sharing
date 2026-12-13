# Prime values of two quadratic polynomials with the same prescribed constant

12 December 2026. Paper deduction in the [C4 search](live-exploration.md), using the maximal Bombieri–Vinogradov theorem and elementary estimates. This is a separate calculation from [the restricted slope bound](graphs.md). No compilation, proof acceptance or priority claim.

## 1. An unconditional estimate in the coefficient boxes of interest

Let $N$ be any sufficiently large even integer, $L=\log N$, $0<a<1/4$ fixed,
$N^a\le Q$, $2Q\le N^{1/2-a}$. Let $\mathcal Q$ consist of primes $Q\le q<2Q$ with $q\nmid N$. Choose integers $A,B,C,D$ independently and uniformly with
\[
 \frac{N}{40Q^2}\le A,C\le\frac{N}{32Q^2},\qquad
 \frac{N}{4Q}\le B,D\le\frac{3N}{10Q}.
\]
Put $k_q=Aq+B,\ j_q=Cq+D$, and
\[
 F(q)=N-qk_q,\qquad G(q)=N-qj_q .
\]
All the reflected values lie in $I=[N/4,3N/4]$. The same lengths work for suitable intervals of other fixed positive relative widths. No floor or wrap occurs.

Write $P(x)=1_{x\ {\rm prime}}\log x$, $y=\exp(L^{1/10})$, $C_y=\prod_{\ell<y}(1-1/\ell)^{-1}$ and $P^\sharp(x)=C_y1_{(x,\prod_{\ell<y}\ell)=1}$, with $\ell$ always prime. This is the [Cramér model in (1.1)](https://arxiv.org/pdf/2411.05770v2#page=2). Consider two unrelated arrays of divisor weights
\[
 W_q(k)=\sum_{\substack{d\mid k\\d\le Z}}\lambda_{q,d},\quad
 |\lambda_{q,d}|\le \tau(d)^c,\quad Q Z\le N^{1/2-\eta}                 \tag{1}
\]
and $W'_q(j)$ of the same type, for fixed $c\ge 0$ and $\eta>0$. The coefficients may depend arbitrarily on $q,N$ and have either sign. The arrays are fixed before their graphs are chosen.

**Two-graph estimate.** For every $M>0$ and any fixed $|\alpha_q|\le L^c$,
\[
 \mathbb E\sup_{J\ {\rm interval}}\left|
 \sum_{q\in\mathcal Q\cap J}\alpha_q W_q(k_q)W'_q(j_q)
   \{P(F(q))P(G(q))-P^\sharp(F(q))P^\sharp(G(q))\}\right|^2
 \ll_{a,c,\eta,M} Q^2 L^{-M}.                                          \tag{2}
\]
In particular the error is $O(Q L^{-T})$ outside a proportion $O(L^{-T})$ for every fixed $T>0$, by choosing $M=3T$. The estimate also holds for subcollections of the labels, using zero coefficients.

**One-graph estimate with arbitrary outside weights.** For any complex numbers $b_q$ independent of $(A,B)$,
\[
 \mathbb E_{A,B}\sup_{J\ {\rm interval}}\left|
 \sum_{q\in\mathcal Q\cap J} b_q W_q(k_q)
       \{P(F(q))-P^\sharp(F(q))\}\right|^2
 \ll_{a,c,\eta,M} Q L^{-M}\sum_q|b_q|^2.                                 \tag{3}
\]
Thus the other coordinate can carry the entire original marked signed weight if only one coordinate is being replaced.

**Prime triples.** For each $N$ a positive proportion of the coefficients in these boxes are locally admissible as defined in §4. Outside a proportion $O_{a,T}(L^{-T})$ of the whole box, each admissible tuple has
\[
 \#\{q\in\mathcal Q:F(q),G(q)\text{ prime}\}\gg_a Q L^{-16/5}.           \tag{4}
\]
One can also require $k_q\ne j_q$ after excluding identical lines and at most one crossing per remaining tuple.

The [fixed-even C4 test](../slopes/joint.md) imposes an extra condition on **each** line, most critically that every prime factor of $k_q,j_q$ exceed $q$. The scope of (1) and the resulting limitation are made explicit in §5.

## 2. Small denominators in the slope Fourier transform

Take a prime $p\in(N/Q,2N/Q)$ and represent $\mathbb F_p$ by $0,\ldots,p-1$. For $e(u)=\exp(2\pi i u)$ define
\[
 f_q(k)=1_{N-qk\in I}W_q(k)\{P(N-qk)-P^\sharp(N-qk)\},\qquad
 \widehat f_q(h)=p^{-1}\sum_{k=0}^{p-1} f_q(k)e(-hk/p),
\]
setting $f_q$ to zero off the indicated interval. Every valid slope belongs to this representative range. Put $H=L^R$ for a fixed positive $R$ to be chosen later. Call $h$ major if
\[
  |h/p-b/r|\le 2H/(rp)\quad\text{for some }1\le r\le H,\ b\in\mathbb Z.
\]
There are $O(H^2)$ such frequencies. For fixed $r$, use the $O(H)$ possible integers $rh-bp$, each determining $h$ modulo $p$. For every fixed $U>0$ we have
\[
 \sum_{q\in\mathcal Q}|\widehat f_q(h)|\ll_{a,c,\eta,R,U} Q L^{-U}
                         \qquad (h\text{ major}).                      \tag{5}
\]

Here are details. We repeatedly use $\sum_{n\le X}\tau(n)^v/n\ll_v(1+\log X)^{O_v(1)}$ for fixed $v\ge0$, by the Euler product and Mertens' estimate. In particular
\[
 \max_q p^{-1}\sum_k |f_q(k)|^2\ll_c L^{O_c(1)},                         \tag{6}
\]
since $|W_q(k)|\le\tau(k)^{c+1}$ for $k\ge1$. The same bound holds for each of the two terms separately.

Split $k$ into the $r$ residues modulo $r$ and expand $W_q$. Partial summation of $e(-(h/p-b/r)k)$ costs $O(1+H)$, leaving sums over intervals. For each residue, $d\mid k$ either gives no solution or a single class $k\equiv v\bmod [d,r]$, with $[d,r]$ the least common multiple. The corresponding $x=N-qk$ runs through one class $N-qv$ modulo
\[
                         m=q[d,r]\le 2QZH\le N^{1/2-\eta/2}.
\]
For a reduced class $s\bmod m$ and interval $I'\subset I$, write $E_m$ for the maximum over such $s,I'$ of the error in replacing $\sum_{x\in I',\ x\equiv s\bmod m}P(x)$ by $|I'|/\varphi(m)$, where $|I'|$ denotes real length. The [classical maximal Bombieri–Vinogradov theorem, Sedunova, Theorem 1.1 p. 636](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.1098.pdf#page=3), gives, for every fixed $V>0$,
\[
             \sum_{m\le N^{1/2-\eta/2}} \tau(m)^v E_m\ll_{\eta,v,V}N L^{-V}.
                                                                         \tag{7}
\]
Indeed prime powers cost $O(\sqrt N L^2)$ per modulus before weighting. Apply Cauchy to the unweighted bound and $\sum_m\tau(m)^{2v} E_m\ll_v NL^{O_v(1)}$, the latter from $E_m\ll NL\tau(m)/m$. For fixed $r$, each $m=q[d,r]$ determines $q$ and $d$ up to at most $\tau(m)^2$ choices, with coefficient cost $\le\tau(m)^c$. Thus (7) is applicable even with the coefficients depending on $q$.

The same main term for $P^\sharp$ holds on each reduced class with error $O_{V,\eta}((N/m)L^{-V})$. Indeed, omit primes dividing $m$ and use the alternating inclusion-exclusion brackets of consecutive degrees $j-1,j$ with even $j\asymp_V\log L$ sufficiently large. Each remaining prime imposes one forbidden class among the progression indices. The cumulative endpoint cost is $O(C_y y^j)=N^{o(1)}$. The density gap before applying $C_y$ is at most $(e\sum_{\ell<y}1/\ell\,/j)^j$, smaller than any specified power of $L^{-1}$ by the choice of the constant in $j$. The main density after applying $C_y$ is
\[
 \prod_{\substack{\ell\mid m\\\ell<y}}(1-1/\ell)^{-1}
       =\frac{m}{\varphi(m)}(1+O(L/y)).
\]
The total error after summing in $q,d$ is still $O(NL^{-V'})$ for any prescribed $V'$ by increasing $V$.

For a nonreduced class $P$ vanishes because $x\ge N/4>m$. If any common prime is $<y$, $P^\sharp$ vanishes too. Any remaining common prime $\ell\ge y$ must divide $d$ and $N$, since $q\nmid N$, $r<y$, and $d\mid v$. Its total cost for each residue modulo $r$ is negligible by $P^\sharp\ll L$, $N/m\le N/(qd)$, and
\[
 \sum_{\substack{d\le Z\\\exists \ell\ge y,\ \ell\mid (d,N)}}\frac{\tau(d)^c}{d}
 \ll_c L^{O_c(1)}\sum_{\ell\mid N,\ell\ge y}1/\ell\ll_c L^{O_c(1)}/y.
\]
This uses $\tau(\ell n)\le2\tau(n)$. The losses $r(1+H)$ are fixed powers of $L$. Dividing by $p\asymp N/Q$ proves (5).

## 3. All other frequencies and completion of the replacement

For a fixed label interval first enlarge the $B$ average of the nonnegative square to the whole field, at bounded cost, using the periodic representatives of $f_q$. Indeed the chosen intercept interval has length $\asymp p$ and no original $Aq+B$ wraps. Absorb the interval into $b_q$. Orthogonality reduces the problem to
\[
 \sum_{h\bmod p}\mathbb E_A
     \left|\sum_q b_q\widehat f_q(h)e(hAq/p)\right|^2 .                 \tag{8}
\]
At major $h$ use Cauchy with (5) and $\max_q|\widehat f_q(h)|\ll_c L^{O_c(1)}$ by (6). Their combined cost is $O_{a,c,\eta,R,U'}(Q L^{-U'}\sum|b_q|^2)$ for arbitrarily large fixed $U'$.

For any other $h$, Dirichlet approximation with cutoff $\lfloor p/H\rfloor$ gives coprime integers $b,r$ with
\[
                    H<r\le p/H,\qquad |h/p-b/r|\le1/r^2 .
\]
The first inequality follows from the definition of the major set. Let $s$ be the number of available $A$, so $s\asymp p/Q$. For $\theta=h/p$, the absolute row sum of the Gram matrix of the exponentials in (8) is bounded by
\[
 \sum_{|n|\le 2Q}\min\{1,1/(s\|n\theta\|)\}
 \ll (1+Q/r)(1+(r/s)\log(2r))\ll_a Q L/H.                             \tag{9}
\]
At distance zero use $1$. To see the first bound, partition the integers into intervals of length $\lfloor r/2\rfloor$. Within each interval the points $n\theta$ on the circle are separated by at least $1/(2r)$, so counting the closest two trivially leaves a harmonic sum. For the last inequality use $Q/p\ll N^{-2a}$, $H<r\le p/H$, $1/Q\le N^{-a}$. Applying $2|uv|\le|u|^2+|v|^2$ to the matrix, summing in $h$ and invoking Parseval and (6), the remaining cost is
\[
                 \ll_{a,c} Q L^{O_c(1)} H^{-1} \sum_q|b_q|^2.
\]
Choose $R$ first in terms of the required saving, then choose the exponent in (5). This proves (3) for a fixed interval. To take the supremum, pad the label range to a dyadic integer interval of length $O(Q)$ and decompose each subinterval into at most two dyadic intervals at each scale. Cauchy costs $O(L)$ times the sum of squares over all dyadic intervals. At each scale the norms $\sum_{q\in J}|b_q|^2$ add exactly, so the additional cost is $O(L^2)$, absorbed by increasing the prescribed saving.

For (2), telescope the two products. In the first term condition on the entire second graph, taking $b_q=\alpha_q W'_q(j_q)P(G(q))$. Its expected squared norm is $O_c(QL^{O_c(1)})$ by (6) for the separate prime term and the bounded cost of enlarging the intercept range. In the other term reverse the roles and use $P^\sharp(F(q))$ in the outside weight. This proves (2). In particular there is no assumption of independence between the primalities of the two polynomial values.

## 4. A lower bound with true prime values

For a prime $\ell$ set
\[
 \nu_\ell=\#\{t\in(\mathbb Z/\ell\mathbb Z)^\times:F(t)G(t)\equiv0\bmod\ell\}.
\]
Call a tuple admissible if $\nu_\ell<\ell-1$ for every prime $\ell$. Then $\nu_\ell\le4$, since neither polynomial can vanish identically modulo any $\ell$. Uniformly in every admissible tuple and for every fixed $V$,
\[
 \sum_{q\in\mathcal Q}(\log q)P^\sharp(F(q))P^\sharp(G(q))
  =Q C_y^2\prod_{\ell<y}\left(1-\frac{\nu_\ell}{\ell-1}\right)+O_{a,V}(Q L^{-V}).
                                                                         \tag{10}
\]
In fact $q\ge Q>y$. Omitting $q\mid N$ costs $O(L^3)$ or less. Use the same alternating brackets as in §2, now with independent densities $\nu_\ell/(\ell-1)$ whose sum is $O(\log L)$. For each squarefree product $d$ retained, the Chinese remainder theorem leaves $\prod_{\ell\mid d}\nu_\ell\le\tau(d)^2$ reduced classes for the simultaneous divisibility constraints. All products are at most $y^j=N^{o(1)}<Q^{1/3}$. The weighted maximal estimate (7) at scale $2Q$ pays for their summed errors, including the prime-power correction. This proves (10).

For $\ell\ge7$ use the lower bound $1-4/(\ell-1)$ in each factor, and for $\ell=2,3,5$ use admissibility. Mertens' estimate gives
\[
 C_y^2\prod_{\ell<y}\left(1-\frac{\nu_\ell}{\ell-1}\right)
                 \gg(\log y)^{-2}=L^{-1/5}.
\]
Here $(1-4/(\ell-1))(1-1/\ell)^{-4}=1+O(\ell^{-2})$ for $\ell\ge7$. Apply (2) with unit weights and $\alpha_q=\log q$ to get (4), since a triple contributes at most $L^3$. The upper bound for the exceptional proportion is absolute with respect to the entire box, without conditioning on the unknown prime count.

Admissibility has probability $\gg1$ uniformly for fixed $a$ and large $N$. Impose $A\equiv C\equiv0\bmod30$, $B\equiv D\equiv N-1\bmod30$, which guarantees the class $1$ at the first three primes. This costs a fixed positive proportion. For $\ell\ge7$ only a polynomial vanishing identically can cause an obstruction, requiring $\ell\mid N$ and $\ell\mid(A,B)$ or $\ell\mid(C,D)$. After the congruences modulo $30$, the probability of $\ell\mid(A,B)$ is at most $(1/\ell+O(Q^2/N))(1/\ell+O(Q/N))$. Thus the union has conditional probability at most
$2\sum_{n\ge7} n^{-2}+o_a(1)<1$,
as $N$ has $O(L)$ prime factors. Identical lines have proportion $O(Q^3/N^2)=O(N^{-1/2-3a})$, and distinct lines cross at most once. All the conclusions are uniform in the prescribed common constant $N$.

## 5. What this covers in C4

In the [Selberg square](../slopes/joint.md), let $R_0=N^{1/4-a}/L^{B_0}$ denote the sieve level. Since $\beta_e$ has squarefree support and $|\beta_e|\le\tau(e)^4$, one has the exact splitting
\[
 U(qk)=\sum_{\substack{d\mid k\\q\nmid d}}\beta_d
          +\sum_{\substack{d\mid k\\q\nmid d}}\beta_{qd}.
\]
The second sum in full satisfies (1), with $Z=R_0^2/Q$. In the first sum all terms $d\le N^{1/2-\eta}/Q$ satisfy (1). Either part can be multiplied by an outside coefficient depending arbitrarily on $q$. With the normalization $p^2/(BB_q)\ll_a L^3/Q$ from C4, (3) absorbs also a second coordinate with squared norm $O_a(Q L^{O(1)})$, such as $w^*_{qj}(P-P^\sharp)(N-qj)/S$ from [the marked-prime reduction](marked-prime-errors.md). Here $B,B_q$ denote the C4 normalizers, distinct from the intercept named $B$ in §§1–4. The gain works block by block and costs any prescribed logarithmic power after summing $O(L)$ blocks.

The marked quantity requires the product of the entire profile with $1_{P^-(k)>q}$ and squarefreeness, or another valid way to account for the chosen least prime factor. The exact divisor expansion of the first indicator reaches far beyond (1). In particular if $q>N^{1/3}$ then $k<N/q<q^2$ on the support, so the condition selects **prime** $k$. The theorem has no such weight on the same coordinate as $P(N-qk)$. Also, a positive proportion of unweighted prime triples does not imply any upper bound on a signed marked moment. The step from (4) to the C4 sign remains open.
