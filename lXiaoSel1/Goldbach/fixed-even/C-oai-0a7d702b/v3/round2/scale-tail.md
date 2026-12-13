# Summable tails for the all-scale ordered pair statistic

12 December 2026. dioph, batch 45, first assignment. All eight fixed input hashes matched. The [scale statistic](scale-pairs.md) has digest 56130C0EF720857C50F359582958A8270E63AA1B4E3D6C35B768B3BB9EF2EFEC. This is a paper estimate for each sufficiently large even target.

**Result.** For $0<\nu\le .1663$ fixed, let $Q_N,V_N,\Pi,b_j$ be as in that paper. The ordered distinct-pair tail satisfies
\[
 \frac{Q_{\ge J}}{\Pi}\ll \sum_{j\ge J}\sqrt{b_j}+o(1)
                  \ll \sqrt\nu\,2^{-J/2}+o(1) .                       \tag{1}
\]
The error can be taken uniform in $J\ge0$. The same proof bounds the tail sum after restricting to any subset of its rows or ordered pairs. Combining it with the fixed-band input gives
\[
 1-o(1)\le \frac{Q_N}{V_N}\le
 \begin{cases}
    4+o(1) &\text{by the classical estimates},\\
    K_0+o(1),\quad K_0<3.442001717037
       &\text{using Karalis–Cleveland Proposition 5.3}.
 \end{cases}                                                          \tag{2}
\]
The second line takes the [preprint estimate](https://zenodo.org/records/24956994/files/A-prime-plus-a-product-of-two-or-three-large-primes.pdf#page=12) as in [the fixed-row argument](../scout/prime-row-tail.md) and [its review](audit-prime-row-tail.md). The sharper number is an enclosure of the unrounded constant there. The tail proof uses neither that preprint nor the mixed-cusp result. Section 6 shows that adding the diagonal back at all scales gives an unbounded ratio along a sequence of even integers.

## 1. Notation and interval averaging

Put $N=2x$, $L=\log x$, $\Pi=x/(2L)$, $S=S(N)$ the binary singular series, and $a_n=1_{\mathbb P}(N-n)\log(N-n)/S$ for $x/2<n\le x$. Band $j$ has
\[
 b=b_j=\nu/2^{j+1},\qquad Y=x^b,\qquad R=\sqrt Y,\qquad
 Y<X_r=x/r\le Y^2,\qquad
 \mathcal P_r=(X_r/2,X_r]\cap\mathbb P,\quad m_r=\#\mathcal P_r.
\]
Rows of zero mass are omitted. With
\[
 G=G(R)=\sum_{a\le R}\frac{\mu^2(a)}{\varphi(a)},\qquad
 W_R(r)=\left(\frac1G\sum_{a\le R}\frac{\mu(a)c_a(r)}{\varphi(a)}\right)^2 ,
 \qquad c_a(r)=\sum_{d\mid(a,r)} d\mu(a/d),
\]
write
\[
 Q_j=b^{3/2}\sum_{r\ {\rm in\ band}}\frac{W_R(r)}{m_r}
                 \sum_{\substack{p,q\in\mathcal P_r\\p\ne q}}a_{pr}a_{qr},
 \qquad
 V_j=b^{3/2}\sum_{r\ {\rm in\ band}} W_R(r)m_r .
\]
Thus $Q_{\ge J}=\sum_{j\ge J}Q_j$ and $Q_N=Q_{\ge0}$, with the analogous notation for $V_N$. From [the square calculation §2](ford-variance.md), $G\asymp1+\log R$ for $R\ge1$. The unsquared weight has the divisor expansion
\[
 \sum_{\substack{d\mid r\\d\le R}}\gamma_d,\qquad
 \gamma_d=\frac{\mu(d)d}{\varphi(d)G}
             \sum_{\substack{h\le R/d\\(h,d)=1}}\frac{\mu^2(h)}{\varphi(h)} .
\]
For squarefree $d$ the inner sum multiplied by $d/\varphi(d)$ counts the distinct terms indexed by $h\ell$, $\ell\mid d$, in $G$. Thus $|\gamma_d|\le1$ with squarefree support. In particular an interval sum of $W_R$ is its complete mean times length plus $O(R^2)$.

The key point is to preserve the order of that mean after imposing two primality tests. Regard $r$ temporarily as uniform in complete residues at the finitely many primes under consideration, independently across primes. The model is used only for the main terms from CRT. For a squarefree integer $d$ supported on these primes one has
\[
 \mathbb E(W_R\mid d\mid r)
 =\frac1{G^2}
   \sum_{\substack{a\le R\\(a,d)=1}}\frac{\mu^2(a)}{\varphi(a)}
       \left(\sum_{\substack{h\mid d\\ h\le R/a}}\mu(h)\right)^2
 \ \le\ \frac{\tau(d)^2}{G}.                                          \tag{3}
\]
Indeed for a prime $\ell$, $c_\ell(r)=\ell 1_{\ell\mid r}-1$. Under the conditioning, $c_h(r)=\varphi(h)$ for $h\mid d$. Factoring a squarefree Ramanujan index into its part in $d$ and the remaining $a$ gives the inner sum. The remaining $c_a$ are orthogonal with mean squares $\varphi(a)$. In particular the exact mean at $d=1$ is $1/G$. This proof also covers $R<2$.

## 2. A simultaneous sieve with the correct weight mean

Fix two distinct primes $p,q$ with $p,q\le 2x^\nu$. Let $I$ be any interval on which $x/2<pr,qr\le x$ at the integer points under consideration, and let $H=|I|$. Uniformly in the interval and $1\le R\le x^{\nu/4}$, even at the smallest slopes, we obtain
\[
 \sum_{r\in I}W_R(r)1_{\mathbb P}(N-pr)1_{\mathbb P}(N-qr)
 \ll
 \frac{H}{G(R)}\frac{S^2}{L^2}\,\mathcal H(|p-q|)
       +R^2 x^{.20+o(1)},\qquad
 \mathcal H(m)=\prod_{\substack{\ell\mid m\\\ell\ge5\ {\rm prime}}}
                   \left(1+\frac5\ell\right).                         \tag{4}
\]
If $p\mid N$ or $q\mid N$ the left side is zero since the reflected numbers are at least $x$. Otherwise put $z=x^{.01}, D=x^{.10}$ and use the primes
\[
        \mathcal U=\{5\le\ell<z:\ \ell\nmid Npq(p-q)\}.
\]
For each of them the two forbidden residue classes $N\bar p,N\bar q\bmod\ell$ are nonzero and distinct. Let $B_\ell$ denote the event $\ell\mid r$, and $C_\ell$ the event of hitting either forbidden class. Given the complete vector of the $B_\ell$ at all primes through $\max(z,R)$, the $C_\ell$ are independent. They are absent when $B_\ell=1$ and otherwise have probability
\[
                     h_\ell=2/(\ell-1).
\]
The conditional probability accounts for the zero residue already being absent. We must not impose a separate primality test at primes of $p-q$ as if there were still two distinct roots.

Use an auxiliary reference law under which all the $C_\ell$ are independent with probabilities $h_\ell$, including at primes with $B_\ell=1$ in the actual law. We first choose **one** square for this reference law, independently of the vector $B$. On squarefree divisors supported on $\mathcal U$ put $g(\ell)=h_\ell/(1-h_\ell)=2/(\ell-3)$ and extend $g,h$ multiplicatively. Write
\[
 G_2=\sum_{d\le D}g(d),\qquad
 \lambda_d=\frac{\mu(d)}{G_2}
     \prod_{\ell\mid d}(1+g(\ell))
     \sum_{\substack{b\le D/d\\(b,d)=1}}g(b),\qquad
 \mathcal B=\left(\sum_{d\le D}\lambda_d\prod_{\ell\mid d}1_{C_\ell}\right)^2 .
\]
Every index in these formulas has the stated squarefree support. The same divisor-adjoining argument yields $|\lambda_d|\le1$ and $\lambda_1=1$. Thus $\mathcal B$ majorizes survival of the two forms through these primes. The reference expectation is $1/G_2$. Indeed, expanding $1/h((d,d'))$ as $\sum_{a\mid(d,d')}1/g(a)$ gives
\[
 \mathbb E_{\rm ref}\mathcal B
   =\sum_{a\le D}\frac1{g(a)}
                  \left(\sum_{\substack{a\mid d\\d\le D}}\lambda_d h(d)\right)^2 ,
\]
and the inner sum is $\mu(a)g(a)/G_2$ by divisor inversion. To lower-bound $G_2$, normalize the full product $\prod_{\ell\in\mathcal U}(1+g(\ell))$ as the law of a squarefree integer whose prime inclusion probabilities are $h_\ell$. Its mean log is at most
\[
         \sum_{\ell<z,\ \ell\ge5\ {\rm prime}}\frac{2\log\ell}{\ell-1}
                  \le 2\log z+O(1).
\]
Since $\log D=10\log z$, Markov gives $1/G_2\ll\prod_{\mathcal U}(1-h_\ell)$ uniformly.

Given the vector $B$, the law of the hits agrees with the reference law conditioned to have no hits at primes where $B_\ell=1$. Hence by nonnegativity
\[
 \mathbb E(\mathcal B\mid B)\le \frac1{G_2}
               \prod_{\substack{\ell\in\mathcal U\\\ell\mid r}}(1+g(\ell)).
\]
The full weight $W_R$ is measurable with respect to $B$. Expanding the last product and using (3) and $\Pr(d\mid r)=1/d$ gives
\[
 \begin{aligned}
 \mathbb E(W_R\mathcal B)
 &\le \frac{1}{G_2G}
        \prod_{\ell\in\mathcal U}\left(1+\frac{4g(\ell)}{\ell}\right)\\
 &\ll \frac{1}{G}
        \prod_{\ell\in\mathcal U}\left(1-\frac2{\ell-1}\right).
 \end{aligned}                                                        \tag{5}
\]
The first Euler product is absolutely bounded since $g(\ell)\le5/\ell$. This is where the full $1/G$ survives. A pointwise divisor bound for $W_R$ would lose this factor on the short-slope end.

For all primes $5\le\ell<z$ the product of $1-2/(\ell-1)$ is $O(L^{-2})$ by comparison with $(1-1/\ell)^2$ and Mertens. Deleting primes dividing $N$ costs $O(S^2)$, since
\[
 \left(1-\frac2{\ell-1}\right)^{-1}
      =\left(\frac{\ell-1}{\ell-2}\right)^2
                  \left(1+\frac1{(\ell-1)(\ell-3)}\right)
\]
and the extra product converges. Deleting $p,q$ costs at most a fixed constant. Deleting the remaining primes of $p-q$ costs at most $\mathcal H(|p-q|)$. This proves the required complete mean.

Finally expand the two squares on the actual interval before using the complete mean. For each choice $d_1,d_2\le R$ and $f_1,f_2\le D$ the associated conditions on $r$ require zero residues on the first pair of supports and one of two specified residues on the second pair of supports. Inconsistent choices are empty. Consistent choices have at most $2^{\omega([f_1,f_2])}=x^{o(1)}$ classes, each with discrepancy $O(1)$ from its length times CRT density. The total error is $O(R^2D^2 x^{o(1)})$ even on very short intervals. Every genuine pair survives since both reflected primes exceed $z$. This proves (4) without identifying finite interval residues with independent random variables.

## 3. Average of the coincident-root loss

Uniformly for real $P>1$ we have
\[
 \sum_{\substack{p,q\in(P/2,2P]\ {\rm prime}\\p\ne q}}
                  \mathcal H(|p-q|)
                \ll \frac{P^2}{\log^2(2P)} .                           \tag{6}
\]
Bounded $P$ is immediate. Expand $\mathcal H(m)$ over squarefree $d\mid m$ with coefficients $5^{\omega(d)}/d$ supported on primes at least five. For $d>\sqrt P$ and $1\le m\le2P$, their sum is bounded by $P^{-1/2}6^{\omega(m)}\ll1$. This is the step requiring distinct primes. For $1<d\le\sqrt P$ fix $p$. A distinct prime $q\equiv p\bmod d$ is possible only if $(p,d)=1$. Brun–Titchmarsh bounds their number by $O(P/(\varphi(d)\log(2P)))$ since $d\le\sqrt P$. The same order for $d=1$ follows from the ordinary prime upper bound. Sum over $p$ and use
\[
 \sum_d\frac{5^{\omega(d)}\mu^2(d)}{d\varphi(d)}
      =\prod_\ell\left(1+\frac5{\ell(\ell-1)}\right)<\infty .
\]
This proves (6) for the ordered pairs with no loss depending on $N$ or the slope scale.

## 4. Summing over the dyads and the small bands

Split $(Y,Y^2]$ for $X_r$ into intervals $(P,2P]$ with $P=2^hY$, $h\ge0$, truncating the last interval. On one such slab $\mathcal P_r\subset(P/2,2P]$, and
\[
          1/m_r\ll\log(2P)/P
\]
on nonempty rows by PNT for intervals $(X_r/2,X_r]$ for large $X_r$ and the trivial bound for bounded $X_r$. After fixing $p,q$ in this enlarged prime range, keep the exact intersection with $x/2<pr,qr\le x$ and the slab for $x/r$. This gives an interval of length $O(x/P)$. Insert (4) and use $a_{pr}a_{qr}\le (L+O(1))^2/S^2$ on an actual prime pair. By (6), the contribution of the slab to $Q_j$ is at most
\[
 \begin{split}
 &\ll b^{3/2}\frac{L^2}{S^2}\frac{\log(2P)}P
       \left(
           \frac{xS^2}{P G L^2}\frac{P^2}{\log^2(2P)}
           + R^2 x^{.20+o(1)}\frac{P^2}{\log^2(2P)}
       \right)\\
 &\ll \frac{b^{3/2}x}{G\log(2P)}
                  + x^{.20+3b+o(1)} .
 \end{split}                                                          \tag{7}
\]
The last exponent uses $R^2=x^b,\ P\le x^{2b},\ S\gg1$. Since $b\le.08315$, it is at most $.44945+o(1)$. A nonempty band needs $2bL\ge\log2$, so at most $O(\log(2L))$ bands matter, with $O(1+bL)$ slabs per band. Their total count is $O(L)$, and all errors in (7) together are $O(x^{.44945+o(1)})$.

Within each band $\sum_P1/\log(2P)\ll1$ since there are $O(1+\log Y)$ terms and $\log(2P)\ge\log(2Y)$. Now $G\gg1+bL$, so the main part of $Q_j/\Pi$ is
\[
                 \ll \frac{b^{3/2}L}{1+bL}\le \sqrt b .
\]
This proves (1), in fact with additive error $O(x^{-.55055+o(1)})$ independent of $J$. The estimate also applies to moving tails $J=J(x)\to\infty$. It makes no appeal to uniformity in a vanishing lower exponent in the fixed-band distribution theorem.

## 5. From fixed-band row caps to (2)

Fix $j$ and keep $b=b_j$ fixed in the following estimates. The [variance argument](ford-variance.md) with [the first-moment check](audit-pair-upper.md) gives
\[
 \begin{split}
 V_j/\Pi&\longrightarrow 2(\log 2)\sqrt b,\\
 b^{3/2}\sum_{r\ {\rm in\ band}}W_R(r)F_r&= V_j+o_j(\Pi),\\
 b^{3/2}\sum_{\substack{r\ {\rm in\ band}\\P^-(r)<y}}W_R(r)m_r
   &\ll_j\Pi\log y/L+O_j(x^{3b}y),\qquad y=\exp(L^{1/10}) .
 \end{split}                                                          \tag{8}
\]
Here $F_r=\sum_{p\in\mathcal P_r}a_{pr}$. To check endpoints, the band is $[x^{1-2b},x^{1-b})$, the prime slope scale lies in $(x^b/2,x^{2b}]$, and the sieve radius is exactly $x^{b/2}$. Interchanging $r,p$ gives full length $x/(2p)$ except in fixed-ratio intervals about $x^b$ and $x^{2b}$ whose harmonic masses are $O_j(1/L)$. The weight-mean error after summing the primes below $y$ is $O_j(x^{2b}R^2 y)$ as in the cited proof. For the first moment the progression modulus after expansion is at most $x^{2b}R^2=x^{3b}\le x^{.24945}$, with divisor-bounded multiplicity and one common interval per term. Thus the maximal progression theorem applies with room. On the $y$-rough rows the model has mean $(1+o_j(1))m_r$ uniformly, and the discarded rows cost $o_j(\Pi)$ even with the model factor $O(L^{1/10})$. These checks avoid changing the radius or omitting the upper half of the band. The diagonal is negligible on each fixed band because $m_r\gg_j x^b/L$ there.

Use the **unweighted positive-part bound** (1) in [the prime row paper](../scout/prime-row-tail.md), with the range $\eta=b/2,\ \zeta=2b$. These parameters have $\eta<\zeta/2$, and $[x^{1-2b},x^{1-b})$ lies inside its tested row range eventually. Restriction to our band only decreases that positive-part sum. The weight used in a different application of the positive-part theorem plays no role. For any fixed $K>4$ classically, or $K>K_0$ under K5, choose the strict intermediate coefficient in [the fixed-band review §§3–4](audit-prime-row-tail.md). Thus
\[
 \sum_{\substack{r\ {\rm in\ band}\\P^-(r)\ge y}}(F_r-Km_r)_+
                      \ll_{A,j,K} xL^{-A}
\]
for every $A$. The ordinary two-root sieve on $p$ gives $F_r/m_r\ll_j\log L$ at fixed $j$ by [the pair review §1](audit-pair-upper.md). Therefore the omitted nonrough rows contribute $o_j(\Pi)$ even to the weighted second moment by (8). On the rest $W_R\le\tau^2$ and $\sum W_R^2m_r\ll x L^{16}$. With $E_r=(F_r-Km_r)_+$, Cauchy gives
\[
  \sum_{P^-(r)\ge y} W_R(r) E_r
    \ll_j \left(xL^{16}\cdot (\log L) \sum_{P^-(r)\ge y}E_r\right)^{1/2}
\]
on this band. Applying $F_r^2/m_r\le K F_r+(F_r/m_r)E_r$ here, taking $A>24$ and using (8), gives $Q_j\le K V_j+o_{j,K}(\Pi)$. On the other hand expansion of the nonnegative weighted variance with the negligible fixed-band diagonal gives $Q_j\ge V_j-o_j(\Pi)$.

Sum over $j<J$ at fixed $J$. For the omitted part use (1) in the upper bound and nonnegativity in the lower bound. The corresponding $V_N$ converges in units $\Pi$ to $2\log 2\,\sqrt\nu/(\sqrt2-1)>0$ by [the mass calculation](scale-pairs.md). Take the large-$x$ limits before $J\to\infty$, then take the infimum over fixed $K$. This proves (2).

For reproducibility the [unrounded K5 constant](audit-prime-row-tail.md) is
\[
                  K_0=4-e^{-\gamma}+4\int_0^{.06}
                                         \frac{\log(1+t)}{2+t}\,dt .
\]
An upper bound uses the first nine positive/negative alternating terms for the log and the first nine terms of the geometric series for $1/(2+t)$, both positive upper bounds on this interval. For Euler's constant use $\gamma<H_n-\log n-1/(2n)+1/(12n^2)$ at $n=256$, where $H_n$ is the harmonic sum. Indeed the displayed upper sequence decreases to $\gamma$. Its successive difference expanded at $y=1/(2n+1)$ has coefficients $2/(2j+1)-2+4j/3$ on $y^{2j+1}$ for $j\ge1$, zero at $j=1$ and positive thereafter. Use the positive odd series for $\log 2$ and the exponential series through degree 15 for a lower bound on $e^{-\gamma}$. The following rational check gives the stated upper endpoint.

~~~python
from fractions import Fraction as Q
from math import factorial
h = Q(3,50)
U = 4*sum(Q((-1)**(i+1),i)*Q((-1)**j,2**(j+1))*h**(i+j+1)/(i+j+1)
          for i in range(1,10) for j in range(9))
n = 256
g = (sum(Q(1,k) for k in range(1,n+1))
     -16*sum(Q(1,(2*j+1)*3**(2*j+1)) for j in range(15))
     -Q(1,2*n)+Q(1,12*n*n))
a = Q('.577215664904')
assert g < a
c = 4-sum((-a)**j/factorial(j) for j in range(16))+U
assert -(-c*10**12//1) == 3442001717037
~~~

## 6. Why the diagonal cannot be restored on all scales

Take $3\nmid N$, for instance $N$ a large power of two. For $4<X_r<5$, equivalently $x/5<r<x/4$, the only prime in $\mathcal P_r$ is 3. This part of $Q_N$ vanishes. But $b_j\asymp1/L$ there, $R_j<\sqrt5$, and a prime $N-3r$ forces $r$ odd so $W_j(r)=1$. The prime number theorem in the reduced class $N\bmod3$ on $(5x/4,7x/5)$ gives $(3/40+o(1))x/L$ such rows. Thus the extra diagonal from replacing ordered distinct pairs by $F_r^2$ contributes in units $\Pi$ at least
\[
         \gg \frac{\sqrt L}{S(N)^2}\ \longrightarrow\ \infty ,
\]
since $S(N)\ll\log L$. The same obstruction applies to replacing the full statistic by the uncorrected all-scale variance. Fixed-band variance and (1) avoid it by removing the diagonal before controlling tiny slopes.

The bound in (2) controls the entire stated statistic but still leaves a fixed gap to the sufficient coefficient one. No resolution of the simultaneous-primality bound at that precision, or of the Goldbach conjecture, follows from this tail estimate.
