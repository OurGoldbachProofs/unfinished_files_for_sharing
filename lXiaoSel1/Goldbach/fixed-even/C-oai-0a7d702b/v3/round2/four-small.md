# A moving-residue prime discrepancy reduced to four patterns with no large factor

12 December 2026. Batch 34, with the cofactor weights needed in batch 35. The external distribution input is [Karalis–Cleveland, Proposition 7.1](https://zenodo.org/records/24956994/files/A-prime-plus-a-product-of-two-or-three-large-primes.pdf#page=18). No GRH is used. This strengthens a signed reduction, not a proof of Goldbach.

## 1. An independently weighted auxiliary modulus

Let $N=2x$, $L=\log x$, $J=[x,3x/2)$. Put
\[
 \mathcal H=\{q=rst:(q,N)=1,\ r,s,t\ {\rm prime},\
 (\log_x r,\log_x s,\log_x t)\in
 [.149,.14901]\times[.150,.15001]\times[.20120,.20121]\},
 \qquad T=\sum_{q\in\mathcal H}1/q.
\]
Choose real $|\lambda_e|\le1$ supported on $e\le x^{.020}$ coprime to $N$. The weights are independent of the three prime labels and of $v$. Define
\[
 A_\lambda(v)=\sum_{\substack{q\in\mathcal H,e\\qe\mid N-v}}\lambda_e,\qquad
 M_\lambda=T\sum_e\lambda_e/\varphi(e).
\]
For any set of integers $U\subset J$, define $D(U)=\sum_{v\in U}(\log v)(A_\lambda(v)-M_\lambda)$. Write $D_P$ for $U=J\cap\mathbb P$. Use the following bands, different from those of [the preliminary five-shape argument](five-odd.md):
\[
 S=[.09000,.14903],\qquad M=[.27400,.30100],\qquad G=[.42490,\infty).
\]
Call a squarefree product in $J$ admitted if all primes belong to these bands and **every nonempty subproduct** has exponent in their union. Write $D_{ij}$ for $D$ on the admitted products with $i$ factors in $S$, $j$ in $M$ and none in $G$. All exponent tests are on $\log_x$, including the exact endpoints. For every fixed $A>0$,
\[
 D_P=-6D_{13}+6D_{32}+30D_{51}+90D_{70}+O_A(xL^{-A}).             \tag{1}
\]
In particular the conclusion keeps the secondary scale when $M_\lambda$ itself has size $1/L$. The [finite certificate](four-small.py) uses exact rational arithmetic.

## 2. Why all other products can be removed

Use the following weight on $v$. Write $i,j,k$ for distinct prime counts in $S,M,G$ and $h$ for the number of primes dividing $v$ with $\sqrt v<p\le x^{.577}$. Set
\[
 H=1-i-j-h+\binom i2+2ij+\binom j2-3\binom i2j-3\binom i4 .       \tag{2}
\]
In the penultimate term the notation means $-3j\binom{i}{2}$. Temporarily freeze the lower cutoff in $h$ at $R\in[\sqrt x,\sqrt{3x/2}]$. All terms are squarefree divisor polynomials on primes of exponents at least $.09$, with absolute coefficients at most 3, supported through $x^{.604}$ since the maximum of $.577,2(.301),.301+2(.14903),4(.14903)$ is $.602$.

Apply [the extended stopped presieve (A)–(B)](../scout/audit-stopped-presieve.md), based on [its original proof](stopped-presieve.md) and the [factored divisor estimate](../scout/divisor-with-factor.md) with [independent verification](audit-divisor-with-factor.md). Its Type I range through $.6051$ suffices. Thus the sum of $H(A_\lambda-M_\lambda)$ on the squarefree $.09$-rough support is $O_A(xL^{-A})$ uniformly in every subinterval with $R$ fixed. The center is valid **after** this presieve. Before sifting use $1_{(v,qe)=1}/\varphi(qe)$. Replacing $1_{(v,q)=1}/\varphi(q)$ by $1/q$ after summing loses at most $O(x^{1-.149}L^2)$ against a bounded polynomial. On sifted rows $(v,e)=1$.

Here is the grouping for removing every individual or grouped prime product $u$ with exponent in the two good bands. In the table an entry is a product of modulus labels in the corresponding K5 slot. The cutoff of $e$ is $.020$.

| exponent of $u$ | slot 1 | slot 2 | slot 3 |
|---|---|---|---|
| $(.14903,.22350]$ | $r$ | $t$ | $se$ |
| $(.22350,.27400)$ | $te$ | $s$ | $r$ |
| $(.30100,.37500]$ | $rs$ | $t$ | $e$ |
| $(.37500,.42490)$ | $ste$ | $r$ | 1 |

For endpoints $l,u_0$ and slot upper exponents $a,b,c$, the margins $l-a$, $1-2u_0-b-2c$, $57/32-u_0-a-5b-2c$, $2-2u_0-a-4b-3c$ in units $10^{-5}$ are respectively
\[
 (2,1177,6267,8912),\quad(229,397,23797,18372),\quad
 (198,879,6118,8614),\quad(378,119,24008,18294).
\]
Thus a fixed K5 parameter $10^{-7}$ is sufficient for these calls. Slot coefficients are independent and bounded by one since the small part $e$ is uniquely recovered and the three prime bands are disjoint. No factorability hypothesis on $\lambda_e$ is used. The grouped prime sequence has Siegel–Walfisz with the required coprimality restriction by fixing all but one prime, as detailed in [the subproduct argument, §2](five-odd.md).

To spell out the partition, first freeze $R$ on a fine partition of $J$, then restore $\sqrt v$. Changes require $v=pm$ with $|p-m|\ll\omega\sqrt x+1$, giving $O(\omega x+\sqrt x)$ possibilities, for relative mesh $\omega=L^{-B}$. Partition the at most eleven prime axes at that same ratio and the band boundaries. Remove boxes meeting a decision boundary, including $R^2=v$ when relevant, $p^2=v$, the upper stop $x^{.577}$ and the ends of $J$. A subproduct within relative $O(\omega)$ of $x^\theta$ gives $O(x(\omega+x^{-\theta}))$ possible multiples; all such cuts have $\theta\ge.09$. Use the preceding near-square bound for $p^2=v$. Each integer has bounded multiplicity in these labelled factorizations. The aggregate error from each such set $\mathcal E$ against $A_\lambda-M_\lambda$ is $\ll|\mathcal E|^{1/2}x^{1/2}L^{O(1)}$ since $|A_\lambda(v)|\ll\tau(N-v)$ and $|M_\lambda|\ll L^2$. The same argument permits removing and restoring repeated factors. Choose $B$ large in terms of $A$. On retained boxes $H$ and the choice of a first offending subset are constant. Apply K5 on each resulting rectangle, counting ordered prime tuples with division by the factorial of the factor count. The principal term is the one above. The loss of a fixed power of $L$ in the number of rectangles is paid by choosing a sufficiently high saving exponent. Restore $\log v$ by partial summation with uniform interval endpoints. These steps give
\[
       \sum_{v\ {\rm admitted}}H(v)\log v\,(A_\lambda(v)-M_\lambda)
                   \ll_A xL^{-A}.                                      \tag{3}
\]
The square-root restoration and prime-factor partition can be done in succession, so their boundary estimates count unions of strips at each step.

## 3. Complete count classification

The sum of two $S$ exponents is in $[.274,.301]$ since it exceeds $.14903$ and is below $.42490$. Three $S$ exponents sum to at least $3(.274)/2>.301$, so their sum is at least $.42490$. Each $S,M$ pair has sum at least $.42490$ by the same band test. In units of $10^{-5}$ the exponent sum of $S,M$ together therefore has lower bound
\[
 \max\left(27400j+\max(9000i,13700i\,1_{i\ge2},42490i\,1_{i\ge3}/3),
           42490\min(i,j)+9000(i-j)_++27400(j-i)_+\right)
\]
and upper bound $14903i+30100j$. For the second lower bound pair off as many $S$ and $M$ factors as possible. Compare the remaining total with $42490k$, taking $\log_x v=1+O(1/L)$. All strict exclusions have fixed slack. The complete list surviving these necessary tests is as follows. It need not be assumed that each set of inequalities is sufficient.

| $k$ | $(i,j)$ | $h$ | $H$ |
|---:|---|---:|---:|
| 2 | $(0,0)$ | 1 | 0 |
| 2 | $(1,0)$ | 0 | 0 |
| 1 | $(1,1),(3,0)$ | 1 | 0 |
| 1 | $(0,1),(0,2),(1,0),(2,0),(2,1),(4,0)$ | 0 | 0 |
| 0 | $(1,3),(3,2),(5,1),(7,0)$ | 0 | $6,-6,-30,-90$ |

For two $G$ and no other factor exactly one is above the square root, and its exponent is at most $.57510+O(1/L)$, hence below $.577$. For the other two-$G$ case neither is above the square root. For one $G$ the bounds just given locate that prime on the correct side of each cutoff. On primes $H=1$. Substitution in (3) proves (1).

## 4. A useful one-sided consequence

If $\sum_{e\mid m}\lambda_e\ge0$ for all $m$, then $A_\lambda\ge0$. For each of the three rows with positive coefficient in (1), $6,30,90$ are bounded by $6\binom i3$. Each such triple of $S$ factors has sum at least $.42490$, and every other prime of that row has exponent at least $.09$. Thus an upper bound needs only a weighted count of multiples of those triples sifted at $.084$, and the ordinary model volume of $SM^3$. No estimate on $D_{ij}$ has been assumed to derive (1). See the independent joint-weight estimates for the quantitative application.
