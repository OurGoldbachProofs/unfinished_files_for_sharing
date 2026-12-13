# A five-shape identity at the secondary scale

12 December 2026, batch 32. This is a paper reduction for a progression discrepancy at a specified even integer. It assumes the small-prime transfer (P) below and the bilinear input [Karalis–Cleveland, Proposition 7.1](https://zenodo.org/records/24956994/files/A-prime-plus-a-product-of-two-or-three-large-primes.pdf#page=18). It does not assert that the five errors are small. It uses no prime-free comparison for the identity.

## 1. Statement and exact hypothesis

Use $N=2x$, $J=[x,3x/2)$, $L=\log x$, $\Pi=x/(2L)$ and the three-prime moduli of [the direct minorant](direct-minorant.md). In particular $A(v)=\#\{q\in\mathcal H:q\mid N-v\}$, $T=\sum_{q\in\mathcal H}1/q$. Put $W(v)=A(v)-T$. All boxes below are cut by the exponents $\log p/\log x$ of prime factors of **the integer $v$**, not of $N-v$. Let
\[
 S=[.098,.151],\quad M=[.274,.301],\quad G=[.424,\infty).
\]
Let $U$ be the remaining part of $[.09,\infty)$, using exactly these closed bad bands. For a set $D$ let $D^*$ mean the positive integers all of whose prime factors have exponent in $D$. Our precise presieve input is that for all $B>0$, all intervals $J'\subset J$ and $R\in[\sqrt x,\sqrt{3x/2}]$,
\[
 \sum_{\substack{v\in J'\\P^-(v)\ge x^{.09}}}
 W(v)\sum_{\substack{d\mid v,\ d\le R\\d\in(S\cup M\cup G)^*}}
                     \mu(d)\ll_B xL^{-B}. \tag{P}
\]
An $o(x/L)$ presieve at a fixed weight is insufficient for this use. The dedicated [stopping-divisor argument](stopped-presieve.md) is the separate input for (P).

For a word $F$ in $S,M,G$ count each squarefree $v\in J$ once if its factors have precisely those multiplicities, all factors are at most $\sqrt v$, and **no nonempty proper subproduct** has exponent in $U$. Call this set $V_F$. Write
\[
 D_F=\sum_{v\in V_F}(\log v) W(v),\qquad
 D_{\mathbb P}=\sum_{\substack{v\in J\\v\ {\rm prime}}}(\log v)W(v).
\]
The result, at every sufficiently large even integer, for each fixed $A_0>0$, is
\[
 D_{\mathbb P}=2D_{SGG}+2D_{MMG}+2D_{S^4G}-4D_{S^3M^2}
                         +20D_{S^7}+O_{A_0}(xL^{-A_0}).                    \tag{1}
\]
Here the notation for a word is unrelated to powers of a set. In particular the unique minus sign cannot be dropped in a one-sided bound without another estimate. The same proof works without the log weight. By PNT, replacing $D_{\mathbb P}$ by $\sum_{p\in J}A(p)\log p-xT/2$ costs an admissible error. The main terms of the five **composite** sums are defined with the exact weights, not by first-order simplex approximations.

## 2. Transfer to subproducts and a moving square root

Use (P) at fixed $R$. First remove the $v$ with an individual prime $p$ in $U$. The weights on the cofactor $b=v/p$ are
\[
 1_{P^-(b)\ge x^{.09}}\frac{\sum_{d\mid b,\ d\le R,\ d\in(S\cup M\cup G)^*}\mu(d)}
 {1+\#\{\ell\mid b:\ell\ \mathrm{prime},\ \log_x\ell\in U\}}.
\]
They are bounded and independent of $p$. This is the [good-prime argument](audit-direct-factor.md) with the variable cutoff still frozen. Repeated prime factors cost $O(x^{1-.09})$, using the number of multiples of squares of integers above the floor and $A(v)\le20$ on $J$. In estimates over prescribed factorizations, cover a thin enlargement of $J$ if needed, still with $0<N-v\ll x$. There is no division by a variable number of representations in the bilinear theorem. After this deletion, all factors of $v$ are in the three bad bands.

To allow $R=\sqrt v$, partition $J$ into $O(L^K)$ intervals of lengths $\le xL^{-K}$ and use square roots of their left endpoints. A change can only involve $v=dm$ with $d\asymp\sqrt x$ and $0\le m-d\ll\sqrt x L^{-K}$. The global count of such pairs is $O(xL^{-K}+\sqrt x)$. Apply (P) and the preceding deletion on each interval with the saving exponent enlarged by $K+O(1)$. All these bounds are uniform if $J$ is first cut by an extra interval. Partial summation permits the factor $\log v$. In particular $K$ may be chosen large depending on $A_0$. What remains is
\[
 \sum_{\substack{v\in J\cap(S\cup M\cup G)^*\\ v\ {\rm squarefree}}}
       W(v)(\log v) H(v)\ll_{A_0}xL^{-A_0},\qquad
 H(v)=\sum_{d\mid v,\ d<\sqrt v}\mu(d).                                  \tag{2}
\]
The strict cutoff is immaterial on this support.

Next remove any $v$ with a nonempty proper subset of prime factors of product $u$ and $\log_x u\in U$. We give the details because selecting such a subset by information depending jointly on both coefficient arrays would not justify a direct call to the bilinear theorem. Use $k\le10$ labelled prime factors, count ordered tuples, and divide by $k!$. Repeated factors are negligible as before. Partition each factor scale into intervals of ratio $1+L^{-C}$, split also at the band endpoints. There are $O(L^{10(C+1)})$ boxes. Discard crossing boxes for the product endpoints, membership of any subproduct in an eligible band of [the table](direct-box.md), and each comparison $d^2<v$ for a subproduct $d$. The total loss before the log weight is $O(x L^{-C}+x^{1-.09}+\sqrt{x})$, with constants depending only on the bounded factor count and number of cuts. Indeed, for a fixed boundary $x^\theta$ of a subproduct the possible $d$ are in a multiplicative $1+O(L^{-C})$ strip. Counting multiples gives $O(xL^{-C}+x^{1-\theta})$ by reciprocal summation. All fixed boundaries used here have $\theta\ge.09$. For $d^2=v$ use $v=dm$ with $m=d(1+O(L^{-C}))$. For total product endpoints count the integers in the endpoint strips directly. Ordered factorizations have bounded multiplicity. These strip bounds are for the entire discarded union, not per box.

On each remaining eligible box the choice of the first eligible subset in a fixed ordering is constant and so is $H(v)$. The log weight may be restored by partial summation, using the preceding argument with all possible extra interval endpoints. Group the chosen coordinates into $u$ and all others into $b$. Each coefficient counts ordered prime tuples, bounded by $10!$. Permitting common factors between the two groups, and repetitions inside each, incurs the same negligible square error. For the first array verify the Siegel–Walfisz condition by fixing all but one prime. If the fixed product is not coprime to the test modulus or exclusion integer then both terms vanish. Otherwise the remaining prime runs over a single interval with a reduced residue and the prescribed coprimality condition. Apply the single-prime interval assertion on p. 18 of K5, with arbitrary log saving. The product of the upper endpoints of the other intervals is at most a constant times the lower scale of $u$ divided by the lower scale of that prime, whose logarithm exceeds $.09L$. This gives the required uniform constants for the convolution after constant rescaling. All its primes exceed the roughness cutoff. Unique labels of the three modulus factors and the same four exponent margins as [in the factor audit](audit-direct-factor.md) are valid for the exponent of $u$, irrespective of its being composite. The other array is bounded and unrestricted. The principal contribution $1_{(v,q)=1}/\varphi(q)$ differs from $1/q$ after summing by $O(x^{1-.149}T)$ up to logarithms, by counting multiples of any of the three factors. Choose the saving in K5 larger than the number of logarithmic powers in the partition plus $A_0+3$. This removes the entire eligible union from (2). No joint restriction on the independent arrays was imposed inside a rectangular call.

## 3. Exact remaining cases

A prime contributes 1 to $H$. A squarefree composite with a prime $p>\sqrt v$ contributes zero, since the retained divisors are precisely those of $v/p>1$. If $k$ is even then each complementary pair of divisors has equal Möbius signs, so $H$ is half the full sum and is zero.

Let the remaining multiplicities be $(i,j,k')$ of $S,M,G$, with odd sum at least three. Any two $S$ factors have exponent sum at least $.196>.151$, hence at least $.274$ by the deletion. Their sum is less than $.424$, hence at most $.301$. Any three $S$ have sum at least $3(.274)/2>.301$ and therefore at least $.424$. These inequalities also hold if the subset is all the factors, in the sense that its exponent would have to reach 1, which a pair or a triple of $S$ cannot. Each $G$ exponent is at most $.5+O(1/L)$. In units of $.001$, put
\[
   b(i)=\max\big(98i,\ 137i\,1_{i\ge2},\ (424i/3)\,1_{i\ge3}\big).
\]
The last two bounds sum over all pairs or triples. Thus
\[
 b(i)+274j+424k'\le1000,\qquad
 151i+301j+500k'\ge1000
\]
for large $x$, as there are finitely many possibilities and $1+O(1/L)$ tends to 1. The [exact enumeration](five-odd.py) gives the table. Each listed tuple has an interior example. The examples near total exponent 1 can be shifted by $O(1/L)$ to an interior point of $J$ with distinct prime labels.

| Word | Example exponents | numbers of eligible divisors by cardinality starting at 0 | $H$ |
|---|---|---|---:|
| SGG | $.12,.44,.44$ | $1,3$ | $-2$ |
| MMG | $.28,.28,.44$ | $1,3$ | $-2$ |
| $S^4G$ | $.142$ four times and $.432$ | $1,5,6,4$ | $-2$ |
| $S^3M^2$ | $1/7$ three times and $2/7$ twice | $1,5,9,1$ | $4$ |
| $S^7$ | $1/7$ seven times | $1,7,21,35$ | $-20$ |

For a triple all pairs exceed the cutoff by complementing. In $S^4G$ the four cross pairs are above it, all six small pairs below. In $S^3M^2$ only the pair of $M$ factors is above it. Complementing pairs also accounts for the retained triples in both five-factor cases. For seven factors every triple is below the cutoff. This proves (1).

## 4. Consumer

For the two specific comparisons of [the separation audit, §4](audit-direct-separation.md), a sufficient condition is that the limsup of
\[
   \frac{D_{SGG}+D_{MMG}+D_{S^4G}-2D_{S^3M^2}+10D_{S^7}}
        {\mathfrak S(N)\Pi T}
\]
be at most $.95$. Indeed the right side of (1), divided by $\mathfrak S(N)\Pi T$, would then be at most $1.9+o(1)$, below the smaller model increment. No such upper estimate has been established. A comparison reallocating away from the whole layer can pass this single test, as shown in [the subsequent audit](audit-avoid-triples.md). Even its complete solution would therefore not prove Goldbach. The subproduct argument and (2) apply separately to any other fixed bands with verified arithmetic inputs, which is why a second test uses a different modulus family.
