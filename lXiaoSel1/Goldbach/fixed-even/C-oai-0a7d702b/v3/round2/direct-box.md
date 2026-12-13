> **CORRECTION during audit 57. Equation (2) and the separation claim are withdrawn.** The denominator in (2) is $L\Pi T/S(N)$, but the extra mass in the final paragraph is a constant times $\Pi T$. The relative gain is only of order $S(N)/L$, which tends to zero. Thus (1) does not separate these measures. Equation (1) and Sections 2–4 are independent of this error. [Frozen audit input](direct-box-audit57-original.md). The historical draft follows for inspection.

# A direct prime-progression test through the half level, separating two examples

12 December 2026, batch 30, paper implication. The analytic input is [Karalis–Cleveland, Proposition 7.1](https://zenodo.org/records/24956994/files/A-prime-plus-a-product-of-two-or-three-large-primes.pdf#page=18), in the scope of [this paper check](audit-k5-section7.md). We also use the ordinary fundamental lemma of the linear sieve, Siegel–Walfisz and PNT. The two examples use earlier estimates for the model. No GRH input. This test is for a product of three primes as the modulus itself, with a moving residue comparable to the main variable. Neither the full Goldbach statement nor a general distribution theorem at this level is asserted.

## 1. What the test distinguishes

Let $N=2x$ run over large even integers, $L=\log x$, $I=(x/2,x]$, $J=[x,3x/2)$, $\Pi=x/(2L)$. Set
\[
 \mathcal H=\{q=rst:(q,N)=1,\ r,s,t\ {\rm prime},\
 (\log_x r,\log_x s,\log_x t)\in
 [.149,.14901]\times[.150,.15001]\times[.20120,.20121]\},
 \qquad T=\sum_{q\in\mathcal H}1/q .
\]
The three factors are uniquely labelled, $x^{.50020}\le q\le x^{.50023}$, and $T$ tends to a positive constant by Mertens (the excluded primes have negligible harmonic weight). Define $A(v)=\sum_{q\in\mathcal H}1_{q\mid N-v}$ on $J$. Our test is
\[
    \limsup_{N\to\infty}\frac{\sum_{v\in J,\ v\ {\rm prime}}A(v)}{\Pi T}
                         \le 1.449.                                     \tag{1}
\]
In contrast, with $a^*$ the specific unrounded comparison from either [the 3.44 construction](switched-wall.md) or [the 3.30 construction, §5](variable-cap-wall.md),
\[
 \liminf_{N\to\infty}
   \frac{\sum_{n\in I} A(N-n)a_n^*}{L\Pi T/S(N)}
                 \ \ge\ 1+.36\cdot 1.7=1.612.                          \tag{2}
\]
For the actual $a_n=1_{\mathbb P}(N-n)\log(N-n)/S(N)$, (1) gives upper bound $1.449$ in the normalization (2) since $\log v=L+O(1)$. These inequalities distinguish the measures at an explicitly specified statistic, not merely by their pointwise definitions. The test need not exclude a redistributed comparison, still less a genuine Goldbach miss.

## 2. Product information available for A

Fix a sufficiently small $\eta>0$. For prime $p$ with $\log_x p$ in the following good bands, one has for every interval within such a band and any one-bounded coefficients $\beta_b$
\[
     \sum_{p,b:\ pb\in J}1_{p\ {\rm in\ interval}}\beta_b
                     (A(pb)-T)\ll_{C,\eta} xL^{-C}                       \tag{3}
\]
for every fixed $C$. Write $Q_i$ for the scales of the three modulus factors in K5 (an empty place is 1 with scale $1/2$). The table gives a choice of their contents, and is not an appeal to the factorability of a sieve weight.
 
| prime exponent | first | second | third |
|---|---|---|---|
| $[\eta,.098]$ | 1 | $t$ | $rs$ |
| $[.151,.233]$ | $r$ | $t$ | $s$ |
| $[.233,.274]$ | $t$ | $s$ | $r$ |
| $[.301,.375]$ | $rs$ | $t$ | 1 |
| $[.375,.424]$ | $rt$ | $s$ | 1 |

For the proof, cut the prime and cofactor variables into intervals of ratio $1+L^{-B}$, $B$ chosen large in terms of $C$. Boxes meeting a product boundary of $J$ can be discarded at cost $O(x L^{1-B})$ since $A(v)=O(1)$ on $J$ and each $v$ has at most $O_\eta(1)$ eligible prime divisors. The same holds for the slight enlargement at those boundaries. Endpoints can be assigned disjointly. In every retained rectangle the product of lower scales is $X\asymp x$ and $N\le X\log^2 X$ eventually. The prime interval indicator is rough in the K5 sense and has its uniform Siegel–Walfisz property. The three independent modulus arrays are indicators of the indicated products in dyadic ranges, with nonunits of $N$ removed. The two-prime arrays are one-bounded by unique factorization. No ordering constraints link arrays.

If $p$ has exponent in $[l,u]$ and the upper exponents of the modulus groups are $\alpha,\beta,\gamma$, the required strict inequalities with room for fixed sufficiently small K5 parameter are
\[
  l>\alpha,\quad 2u+\beta+2\gamma<1,\quad
  u+\alpha+5\beta+2\gamma<57/32,\quad
  2u+\alpha+4\beta+3\gamma<2 .
\]
The [certificate](direct-box-certificate.py) verifies the last three margins exceed $.00050$ and the first exceeds this except in row 1 where it is at least $\eta$. Converting the scales to logarithms to base $X$ costs only $O(1/L)$. The K5 saving absorbs all logarithmically many partitions. For each $q$ the principal term from K5 uses $1_{(pb,q)=1}/\varphi(q)$. Replacing this by $1/q$ gives $O(x^{1-.149})$ total error up to logarithms: the relative totient change is $O(x^{-.149})$, and the number of products in $J$ divisible by any of the three primes is $O_\eta(x^{1-.149})$ at bounded multiplicity for each $q$. Summing over $q$ costs only the bounded harmonic mass. This proves (3).

## 3. Presieving a polynomial and deleting good factors

Let $i(v),j(v)$ count the distinct prime factors in the respective log bands $S=[.098,.151]$, $M=[.274,.301]$. Let $G=[.424,\infty)$. Assign shared endpoints to the bad bands. Write
\[
 H(v)=1-i(v)-j(v)/2+\binom{i(v)}{2}+i(v)j(v)/2
              = (i(v)-1)(i(v)-2+j(v))/2 .
\]
This is a bounded linear combination of divisor tests of sizes $d\le x^{.452}$, each with coefficient of absolute value at most one. Only the empty set, one prime, two distinct $S$ primes and one $S$ times one $M$ occur. The sum of the absolute coefficients weighted by $1/d$ is bounded by an absolute constant by Mertens.

On multiples of each such $d$, presieve $v$ by primes $<x^\eta$ with level $x^{.02}$. For a squarefree product $e$ of the sifting primes, $(de,q)=1$ for the $q$ with $(d,q)=1$. Counting $v\in J$ by CRT in $v\equiv N\bmod q,\ v\equiv0\bmod de$ gives $|J|/(qde)+O(1)$, and for $(q,d)>1$ the count is zero. Consequently the sifted main term before sieving for $d$ is $|J|T_d/d$ with $T_d=\sum_{q:(d,q)=1}1/q$, local factors $1/p$ and total absolute remainder for this $d$ at most $O(x^{.02}\#\mathcal H)$. Use the same ordinary sieve for weight $T$ instead of $A$. The sum of remainders over $d$ is $O(x^{.97223})$. Also $|T_d-T|\ll x^{-.149}$ by fixing a prime of $d$ in one of the three defining intervals. Thus the fundamental lemma with $s=.02/\eta$ and Mertens give, with $\eta\downarrow0$ after the limsup in $N$,
\[
 \lim_{\eta\downarrow0}\limsup_N
 \frac1{\Pi T}\left|\sum_{v\in J,\ P^-(v)\ge x^\eta}H(v)(A(v)-T)\right|=0. \tag{4}
\]
Indeed the relative sieve error is exponentially small in $s$ at large $s$, times the factor $O(1/\eta)$ on division by $\Pi$; the fixed small constant in $T$ does not affect the limit. This is an ordinary one-dimensional sieve on $v$, not on a sequence already assumed to consist of primes.

Within (4) discard every $v$ possessing a prime factor in a good interval of §2 (excluding endpoints given to bad bands). Terms with any square prime factor $\ge x^{2\eta}$ in the sense $p^2\mid v,\ p\ge x^\eta$ cost $O_\eta(x^{1-\eta})$ since $A$ and $H$ are bounded. On squarefree $v$ with at least one good prime write $v=pb$ in all ways with $p$ good. Use
\[
       \beta_b=1_{P^-(b)\ge x^\eta}\frac{H(b)}{1+\#\{p'\mid b:\ p'\ {\rm good}\}},
\]
with $P^-(1)=\infty$. The coefficient is bounded, the prime indicator is unrestricted within its interval, and the total over all choices is precisely $H(v)$ since $H(pb)=H(b)$. Reintroducing nonsquarefree $pb$ in (3) costs the same power saving up to a constant depending on $\eta$. Apply (3) after constant rescaling. What remains no longer depends on $\eta$ and consists exactly of products of primes in $S,M,G$.

## 4. The surviving main term

On this last support $H$ is nonnegative. Indeed for $i=0$ one has $j\le2$ since three $M$ factors alone have exponent at most $.903$ and any further allowed factor other than $S$ would make the total exceed $1+o(1)$. All other cases follow from the factorization of $H$. The prime rows have $H=1$. Thus (4) gives (1) once the model contribution of surviving composites is at most $.449\Pi$ before multiplying by $T$.

At each fixed factor count use the prime harmonic simplex measure with total exponent one, as in [the five-factor calculation](../scout/k5-window.md). Different bands have separate factorial denominators. This use is for ordinary counts on $J$, of length $x/2$ just like $I$. Let $i,j,k$ count $S,M,G$. Set $s_0=.44>\log(.151/.098)$, $m_0=.10>\log(.301/.274)$. No more than two $G$ factors can occur. When $k=2$ and $H\ne0$ only the two-factor case contributes, at most $\log(.576/.424)<.31$. For $k=1$ the mass without $H$ is bounded by
\[
 \frac{s_0^i m_0^j}{i!j!\,\max(.424,1-.151i-.301j)}
\]
by eliminating the large factor. For $k=0$, insert the sum of the coordinates, equal to one, and eliminate the canceled coordinate in each term. The bound becomes
\[
                \frac{s_0^i m_0^j}{i!j!}(i/s_0+j/m_0).
\]
Omit impossible counts by their total floor or ceiling. The [integer calculation](direct-box-certificate.py) sums these bounds times $H$ to less than $.44851$. All equality faces have zero limiting mass, and the finitely many fixed factor counts suffice. This proves (1).

## 5. Why the two comparisons fail

Apply [the model progression estimate §4](switched-wall.md) to get $\sum_{n\in I} A(N-n)b_n=(1+o(1))xT/(2S(N))$. For any $q\in\mathcal H$ none of the changes on its multiples is negative. The three primes alone have product below $x/2$, and any compensator contains a prime larger than $x^{.500001}$ with all its other factors of product less than $x^{.499999}$, so it cannot be a multiple of $q$.

The total five-factor simplex mass at floor $.14868$ is less than $.00521$ by $F_5(1)/120$ in the [earlier recurrence](switched-wall-certificate.py) (upper endpoint $.005209599$ rounded up). The numerator $B'$ is above $.056$. In the first comparison the increment multiplier on the all-small-pairs class $\mathcal F$ thus exceeds $.056/(6\cdot.00521)>1.7$ for large $N$. In the second, the common rescaling of $2.30$ and $4/3$ gives limiting increment on $\mathcal F$ equal to $B'/(6V_5(\mathcal F)+(4\cdot(4/3)/2.30)V_5(\mathcal G))$, also larger than this bound as the two classes are disjoint. This holds uniformly in the cells used for the constructions.

For each fixed $q$, complete it by two distinct primes with log sizes at least $.2045$ and sum $\sigma+O(1/L)$ where $\sigma=1-\log_x q\in[.49977,.4998]$. The two remaining primes are individually at most $x^{.2953}$. Every pair product is below $x^{.499999}/2$ for all large $x$, so all belong to $\mathcal F$. By [the fixed-divisor model mass estimate](prime-free-wall.md) the $b$ mass is
\[
 \frac{x}{2qL}\left(\frac1\sigma\log\frac{\sigma-.2045}{.2045}+o(1)\right)
\]
uniformly, by the same last-prime BV proof with the indicated lower cutoff. The bracket exceeds $.36$ since $\sigma<1$ and $\log((\sigma-.2045)/.2045)\ge 2(\sigma-.409)/\sigma>.36$. Sum these masses with multiplicity over $q$. After applying the increment multiplier and the normalization the gain is at least $.36\cdot 1.7 S(N)$ in the limit. Here $S(N)\ge1$, by enlarging the twin-prime product to all integers $\ge3$. One may use a fixed lower bound $.36$ before multiplying by the possibly growing singular series. This gives (2).

This distinguishes two explicit distributions. It is not a bound on every arrangement consistent with those earlier marginal constraints. In particular the calculation does not itself exclude a zero on all prime indices.
