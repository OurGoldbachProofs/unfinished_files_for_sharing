RIGOROUS_PARTIAL_RESULT

# Independent review of summable tails for genuine prime pairs

12 December 2026. Reviewer synthesis_audit, second assignment of audit 85. All four bound input digests matched, as did all eight in batch 45. The review packet has SHA-256 f8b210131e431a1609b86a929753ee2c39c702da1b52fadeb4e0934e7595ea3d. The [paper under review](scale-tail.md) has SHA-256 78a2746b4e004f5a52df54da04b13149c945d6a5bf8494d19b4f02ce743204ed. I use the definitions in [scale-pairs §1](scale-pairs.md).

**Verdict.** Equations (1) and (2) and the diagonal counterexample pass on paper. For each fixed $0<\nu\le .1663$ the genuine ordered distinct-pair ratio has lower limit at least one and upper limit at most four through the even integers. Under Karalis–Cleveland Proposition 5.3 the upper limit is at most $K_0$, with $3.44200171703537<K_0<3.44200171703544$. The estimate for the short slopes alone is uniform in the first omitted index $J$, including moving $J$, and uses only classical results. It even permits absorbing the additive error in (1). None of these bounds establishes the coefficient one needed by the proposed sufficient test. This review assigns no Lean, conjecture or submission credit.

## 1. Conditioning, parity and the sieve

Write $N=2x,\ L=\log x,\ \Pi=x/(2L)$, and $S(N)=2C_2\prod_{\ell\mid N,\ \ell>2}(\ell-1)/(\ell-2)$ with $C_2$ the twin-prime product over odd primes. Thus $S\gg1$ and $S\ll\log L$, the latter by splitting the product at $L$, using Mertens below it and $O(L/\log L)$ prime factors above it. In a band put $b=\nu/2^{j+1}$ and $R=x^{b/2}$. The square $W_R$ depends only on divisibility at primes up to $R$. Its unsquared polynomial has coefficients of magnitude at most one because the map $(h,a)\mapsto ha$ with $(h,d)=1,\ h\le R/d,\ a\mid d$ is injective and $ha\le R$. The square has complete mean $1/G$ by orthogonality, where $G=\sum_{a\le R}\mu^2(a)/\varphi(a)=\log R+O(1)$ and $G\asymp1+\log R$ even at $R<2$.

For a squarefree $d$ in the complete residue model, conditional on $d\mid r$, factor each squarefree Ramanujan index as $ah$ with $(a,d)=1$ and $h\mid d$. Then $c_h(r)/\varphi(h)=1$. Distinct remaining $c_a$ are orthogonal and each has second moment $\varphi(a)$. Thus the conditional second moment of the polynomial is
\[
 G^{-2}\sum_{\substack{a\le R\\(a,d)=1}}\frac{\mu^2(a)}{\varphi(a)}
               \left(\sum_{h\mid d,\ h\le R/a}\mu(h)\right)^2
 \le \frac{4^{\omega(d)}}{G}.
\]
No independence of $W_R$ and the primality events is used here.

For genuine hits, $p\mid N$ or $q\mid N$ is impossible since the reflected primes are at least $x>2x^\nu$. This removes the slope 2. An even $r$ also gives no hit. More generally $(r,N)>1$ precludes hits since $r\le x/2$. Retaining such rows in a nonnegative upper sieve and leaving 2 and 3 unsifted costs only an absolute factor. For $\ell\in\mathcal U$ as in the paper, both forbidden classes are distinct units. Given all zero-residue indicators, the hits at these primes are independent with parameter $h_\ell=2/(\ell-1)$ on nonzero residues and zero on zero residues. These are exactly the independent reference laws conditioned to avoid hits on the selected zero coordinates.

With $g=h/(1-h)$ locally, the stated divisor coefficients satisfy
\[
 \sum_{a\mid d,\ d\le D}\lambda_d h(d)
 =G_2^{-1}\sum_{n\le D}g(n)\sum_{a\mid d,\ d\mid n}\mu(d)
 =\mu(a)g(a)/G_2
\]
for admissible $a\le D$. All supports in this calculation are squarefree subsets of $\mathcal U$. The complete reference mean of the square is therefore $1/G_2$. The full Euler law on divisors gives expected log at most $2\log z+O(1)$, so the probability retained at $D=z^{10}$ is at least $.7$ eventually. Conditioning on the zero coordinates costs at most the reciprocal probability of the conditioning event since the square is nonnegative. Expanding this cost and applying the previous display for the conditional mean of $W_R$ gives
\[
 \mathbb E(W_R\mathcal B)\le
 \frac{1}{G_2G}\prod_{\ell\in\mathcal U}(1+4g(\ell)/\ell).
\]
The extra product is bounded absolutely, since $g(\ell)=2/(\ell-3)\le5/\ell$.

The reference survival product over all $5\le\ell<z$ is $O(L^{-2})$. Deleting primes of $N$ costs $O(S^2)$ by the identity in §2 of the paper. Deleting the slopes costs $O(1)$ and deleting the remaining primes of $p-q$ costs at most $\mathcal H(|p-q|)$, since each reciprocal factor is $1+2/(\ell-3)$. The restriction $p\ne q$ is essential. Passing to an actual interval after expanding the two squares takes at most $R^2D^2$ choices of indices, each with at most $2^{\omega([f_1,f_2])}=x^{o(1)}$ consistent classes. Overlap of a zero condition with a forbidden unit class is inconsistent. Thus interval rounding costs $O(R^2x^{.20+o(1)})$. The full CRT period is irrelevant to that cost.

## 2. Uniform sum and a small strengthening

On the prime slab $(P/2,2P]$, expand the loss $\mathcal H(m)$ with squarefree coefficients $5^{\omega(d)}/d$. For $m=|p-q|\in[1,2P]$ the tail $d>\sqrt P$ is bounded by $P^{-1/2}6^{\omega(m)}=O(1)$. For $d\le\sqrt P$ the distinct prime pair has $(p,d)=1$ whenever $d\mid m$. Brun–Titchmarsh for the second prime and a prime upper bound for the first give (6) by convergence of $\prod_\ell(1+5/(\ell(\ell-1)))$. For bounded $P>1$ all the estimates hold by enlarging the absolute constants.

On $P<X_r\le2P$, with the last slab clipped to the band, $1/m_r\ll\log(2P)/P$ on the included rows. The intersection with the two original prime windows is a single interval of length $O(x/P)$ even at boundary slabs. Thus the main term for $Q_j$ in one slab is $O(b^{3/2}x/(G\log(2P)))$. The errors are $O(x^{.20+3b+o(1)})$ since $R^2=x^b$ and $P\le x^{2b}$. Their exponent is at most $.44945+o(1)$. Every nonempty band has $2bL\ge\log2$ and $O(1+bL)$ slabs. Hence there are $O(L)$ slabs in total. Within one band $\sum_P1/\log(2P)\ll1$ even for $x^b$ bounded. This yields
\[
 Q_{\ge J}/\Pi\ll\sum_{j\ge J}\sqrt{b_j}+O(x^{-.55055+o(1)}).
\]
If any omitted band contributes then $2b_J L\ge\log2$, so the power error is $o(\sqrt{b_J})$. Otherwise the left side is zero. In particular, uniformly for all $J\ge0$ and sufficiently large $x$,
\[
                  Q_{\ge J}/\Pi\ll\sqrt{\nu}\,2^{-J/2}.
\]
Positivity extends this bound to subsets of ordered pairs with the original row denominators. Recomputing $m_r$ after restricting pairs is outside this assertion.

## 3. Fixed bands and the two possible caps

Fix $j$ before taking any asymptotic limit. The row interval is $[x^{1-2b},x^{1-b})$. Its intersection with $(x/(2p),x/p]$ has full length $x/(2p)$ for $x^b\le p\le x^{2b}/2$ up to endpoint conventions. The two complementary edge strips have prime harmonic mass $O_j(L^{-1})$. Since $G=(b/2)L+O(1)$, the weight mean and total rounding $O(x^{2b}R^2)$ give $V_j/\Pi\to2\log2\sqrt b$. In the conditional square at $d=\ell<y=\exp(L^{1/10})$ the inner sum vanishes for $a\le R/\ell$. The remaining weight mean is $O_j((1+\log\ell)/L^2)$. The unconditional cost also has a factor $1/\ell$. This proves the nonrough mass estimate in (8), with interval errors $O_j(x^{3b}y)$.

The first moment uses [the detailed two-step check](audit-ford-variance.md) with the actual row endpoints above. I checked the placement of both maxima in [Sedunova, Theorem 1.1](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.1098.pdf#page=3), PDF SHA-256 45f6fe6061be96d5c375f1061876b425ad8315ba24b8578874d76b2f6a9f8722. For the true weight versus its rough model the common divisibility modulus after expansion is $m=p[d,e]\le x^{3b}\le x^{.24945}$. Every triple is made of divisors of $m$, so multiplicity at most $\tau(m)^3$ is absorbed by Cauchy and arbitrary log saving. If $(N,m)>1$ the true sum vanishes, and a common prime below $y$ also kills the model. The remaining reciprocal mass is $O(L^2/y)$. For the model on a rough row the Bonferroni moduli $y^{O(\log L)}$ are eventually below $X_r^{1/3}$. Each is tested at a single reduced residue in $p$. The local product divided by its model normalization cancels $S$ to relative error $O(L/y)$. In particular at 2 the rough row and its slopes are odd and the model factor 2 is exactly the even-target factor of $S$. The nonrough mass already computed absorbs the $O(\log y)$ trivial model bound. This verifies the equality for the first moment in (8) at each fixed even target.

For [the row positive-part estimate](../scout/prime-row-tail.md), take $\eta=b/2,\ \zeta=2b$. Then $\eta<\zeta/2,\ \zeta\le .1663$ and $x^{1-b}<x^{1-b/2}/2$ eventually. The entire band is included. Its $R=x^{b/2}$ differs from the radius in the row paper, but only the **unweighted** positive-part theorem is used. The classical rectangular estimate there gives every threshold above four by taking the level $x^{1/2-\delta}$ and the upper sieve at its square root. In particular the first array is a prime interval and controls small conductors independently of the rough-row mask.

For the sharper estimate I checked [Karalis–Cleveland, Proposition 5.3 and Lemma 5.4](https://zenodo.org/records/24956994/files/A-prime-plus-a-product-of-two-or-three-large-primes.pdf#page=12), PDF SHA-256 c4c9d7d25e9a7af9dda4399cdb4d043853a1e1954848bb485d623aa358f66d55. I take the proposition as external input and use [the row review §§1–4](audit-prime-row-tail.md). At scale $X=PM\asymp x$ choose $0<\delta<\min(\eta/4,\sigma/2,.005)$ for fixed initial subtraction exponent $\sigma>0$. Then $X^\delta\le P\le X^{1/3}$ and $N\le X(\log X)^A$ eventually. The prime interval array and the arbitrary rough-row mask are both allowed. With $H$ the left endpoint of a prescribed-prime block and $D_H=X^{1/2-\delta}H^{-1/2}$,
\[
 X^\delta\le H\le x^{25/128}L^{-4}\le X^{25/128},
 \qquad H\le D_H^{1/2}
\]
by $25/128<(1-2\delta)/5$. The primes in the block are restricted to units modulo $N$ and the common sieve product uses primes below $H$ coprime to $N$. The squarefree-divisor version of the proposition permits exactly this support. The simultaneous lower sieve is on the union with multiplicities for the whole block. It has one common signed coefficient list. The replacement of unit numerators costs $O_j(xL^3/y)$ per block by summing $1/\varphi(\ell d)$ at prime divisors of $pr$, all at least $y$. The errors from two prescribed primes in one block cost $O_{j,\sigma}(xL^{-B-1}+x^{50/128})$ for ratio $1+L^{-B}$ by Brun–Titchmarsh and the bounded multiplicity of $pr$. Thus arbitrarily strong fixed log saving survives the subdivision. The rough mask selecting large rows is common to the enlarged prime intervals of a row bin. A strict intermediate threshold absorbs their $1+o_j(1)$ relative enlargement. This justifies every fixed threshold $K>K_0$ in the transfer, including those smaller than the earlier rounded $3.443$.

On all rows in this fixed band $F_r/m_r\ll_j\log L$ by [the two-root check §1](audit-pair-upper.md). The nonrough rows therefore contribute $o_j(\Pi)$ to the second moment. On the rest, for $E_r=(F_r-Km_r)_+$,
\[
 \sum W_R E_r\ll_j
    (xL^{16}\cdot xL^{-A}\log L)^{1/2},
 \qquad F_r^2/m_r\le KF_r+(F_r/m_r)E_r.
\]
Here $W_R^2\le\tau^4\le\tau_{16}$ and $m_r\le x/r$. Taking $A>24$ proves the upper cap. The diagonal on this band is $O_j(V_j L^3 x^{-b})=o_j(\Pi)$ since $m_r\gg_j x^b/L$. Hence the nonnegative sum of $b^{3/2}W_R(F_r-m_r)^2/m_r$ is $Q_j-V_j+o_j(\Pi)$. This identity counts ordered pairs.

Only finitely many fixed bands are used before passage to the limit. For $V_N$ the same interval mean and partial summation give $\sum_{r\ {\rm in\ band}} W_R(r)/r\ll (1+bL)/G+R^2 x^{2b-1}\ll1$. The elementary bound $m_r\ll x/(rbL)$ gives $V_j/\Pi\ll\sqrt b$. Thus $V_N/\Pi\to2\log 2\,\sqrt\nu/(\sqrt2-1)>0$. Use the uniform $Q$ tail for the upper bound and its nonnegativity for the lower bound. Send $J$ to infinity after the large-$x$ limits, then take the infimum over strict $K$. No positive-part estimate at the limiting endpoint or simultaneous K5 estimate as $b$ tends to zero is needed.

## 4. Independent enclosure of the sharper constant

The change $s=(u-1)/2$ takes the endpoint $128/25$ to $103/50$. In the limiting linear sieve coefficient, $\int_2^\infty(1-f(s))\,ds=2e^\gamma-3$ follows by integrating $(sF(s))'=f(s-1)$ from 3 and using $s(F(s)-1)\to0$. Thus the coefficient is
\[
 e^{-\gamma}\left(\frac{128}{25}
      +2\int_{103/50}^\infty(1-f(s))\,ds\right)
 =4-e^{-\gamma}+4\int_0^{3/50}\frac{\log(1+t)}{2+t}\,dt.
\]
Here $sf(s)=2e^\gamma\log(s-1)$ on the short interval $2\le s\le103/50$. The initial upper level $.49$ disappears since $(F(.49/\sigma)-1)/\sigma\to0$ as $\sigma\downarrow0$.

For a separate two-sided check, put $A_n=H_n-\log n-1/(2n)+1/(12n^2)$. Its successive difference $A_n-A_{n+1}$ at $v=(2n+1)^{-1}$ has coefficients $2/(2j+1)-2+4j/3$ at $v^{2j+1}$ for $j\ge1$. These are zero at 1 and positive thereafter. Subtracting $1/(120n^4)$ from $A_n$ subtracts $(4/15){2j\choose3}$ from the coefficients for $j\ge2$. This cancels the term at 2 and dominates strictly for $j\ge3$ since $(2j-1)(2j-2)>15$. Both sequences tend to $\gamma$, so $A_n-1/(120n^4)<\gamma<A_n$. For $n=512$ bound $\log2$ by the first twenty odd terms at $1/3$ and their geometric tail. On the short integral use products of twelve and thirteen terms of each alternating expansion. The lower polynomials are nonnegative. The following check uses rational arithmetic throughout.

~~~python
from fractions import Fraction as F
from math import factorial

def integral(k):
    return 4 * sum(F((-1)**(j+1),j) * F((-1)**i,2**(i+1))
                   * F(3,50)**(j+i+1)/(j+i+1)
                   for j in range(1,k+1) for i in range(k))

def expminus(a,k):
    return sum((-a)**j/factorial(j) for j in range(k+1))

n = 512
v = F(1,3)
lo = 2*sum(v**(2*j+1)/(2*j+1) for j in range(20))
hi = lo + 2*v**41/41/(1-v*v)
H = sum(F(1,i) for i in range(1,n+1))
B = H-F(1,2*n)+F(1,12*n*n)
g0 = B-9*hi-F(1,120*n**4)
g1 = B-9*lo
assert 0 < g0 < g1 < 1
k0 = 4-expminus(g0,20)+integral(12)
k1 = 4-expminus(g1,21)+integral(13)
assert F('3.44200171703537') < k0 < k1 < F('3.44200171703544')
~~~

This independently implies the upper rounding in the draft.

## 5. Tiny slopes and the diagonal

Fix $3\nmid N$, for instance through powers of two. On $x/5<r<x/4$ the only prime slope is $3$. Here $\log4/(2L)<b_j<\log5/L$ and $R_j<\sqrt5<3$. A prime $v=N-3r$ forces $r$ odd and therefore $W_j(r)=1$, even if the radius crosses 2. For every sufficiently large $x$ these rows are inside the statistic at any fixed positive $\nu$. The prime number theorem in either reduced class modulo 3 gives
\[
 \#\{5x/4<v<7x/5:\ v\ {\rm prime},\ v\equiv N\bmod3\}
 =\left(\frac{3}{40}+o(1)\right)x/L .
\]
Each such prime gives one row with $m_r=1$, zero distinct-pair contribution, and diagonal contribution $\gg L^{1/2}/S^2$ before summing and dividing by $\Pi$. Since $L/S\to\infty$, the same row lower bound holds for the uncorrected variance $b_j^{3/2}W_j(F_r-m_r)^2/m_r$. The ratio to either $\Pi$ or $V_N$ diverges. This is compatible with the negligible diagonal at any fixed finite set of bands.

~~~json
{"verdict":"PASS","critical_errors":[],"gaps":[],"repair_hints":"","covered_scope":"Equations (1) and (2) and Section 6 of scale-tail.md for the genuine ordered distinct-pair statistic at fixed positive nu at most 0.1663. The tail estimate is uniform in J. The sharper cap assumes Karalis-Cleveland Proposition 5.3.","residual_risk":"External sieve and distribution theorems are inputs. Neither cap settles the required coefficient one. No Lean verification or Goldbach conclusion."}
~~~
