# Target exceptions for a maximal progression test

12 December 2026. nt_scout, audit 61. [The frozen draft](three-prime-direct.md) has the requested SHA-256 38770694dd9a80dec5dc7f43bcad8425faffb8784efff8161283e8d126d0684c.

**Verdict.** The theorem and both example exponents pass. The phases and intervals may be chosen separately for every target and modulus. The number of exceptional integer targets has the claimed bound. This gives no conclusion for a designated target. In §5 I give two optional extensions, disjoint-interval square variation and removal of the fixed power gap from the modulus endpoint. Section 6 compares the quantifiers with related theorems.

## 1. Input and conductor reduction

I checked [Sedunova, JTNB 31 (2019), Theorem 1.1, p. 636](https://www.numdam.org/item/10.5802/jtnb.1098.pdf#page=3) and [the multiplicative large sieve (1.2), p. 640](https://www.numdam.org/item/10.5802/jtnb.1098.pdf#page=7), also in the local extraction, lines 66–81 and 396–418. The first is a maximal von Mangoldt estimate with both endpoint and reduced-residue maxima inside the modulus sum. The second is a primitive-character mean square on an arbitrary consecutive integer interval, with weight $d/\varphi(d)$ and constant at most the length plus the squared modulus endpoint. The first input admits ineffective constants.

Write $L=\log X$, $R_q(I,a)=\theta(I;q,a)-|I|/\varphi(q)$, and $E(q,a)=\sup_I|R_q(I,a)|$. For $q\le Y<X$, every prime in $[X,3X]$ is a unit modulo $q$, so every character of conductor $d\mid q$ has exactly its primitive values on those primes. For a unit $a\bmod q$ this also holds at $a$. Each primitive character of conductor $d\mid q$ induces exactly one character modulo $q$, even when $d$ and $q/d$ are not coprime. Thus
\[
 \varphi(q)R_q(I,a)=\sum_{d\mid q}\varphi(d)P_d(I,a),
\]
where $P_1(I,a)=\theta(I;1,a)-|I|$ and $P_d$ for $d>1$ is the primitive average in the draft. The length term occurs exactly once. For $q=1$ the identity is immediate. Möbius inversion is applied to the signed identity at a common interval and a common integer representative $a$, before any maximum.

The inequalities $\varphi(dh)\ge\varphi(d)\varphi(h)$ and
\[
 \sum_{h\le Y}1/\varphi(h)\le(1+\log Y)\prod_p\left(1+\frac1{p(p-1)}\right)
\]
give (3) by the triangle inequality. The reciprocal sum follows by expanding $h/\varphi(h)$ over squarefree divisors. The same argument in the inverse direction bounds the sum of the primitive maxima through $D_0$ by $O(L)$ times the sum of ordinary maxima through $D_0$. One can truncate either sum at $Y$. This direction uses that a reduced class modulo $d$ stays reduced at every divisor of $d$.

Take $D_0=\sqrt X L^{-K}$ with $K$ sufficiently large for the desired saving $C$. Maximal Bombieri–Vinogradov at $3X$ applies, allowing extra logarithms for the inverse direction. Differences of two initial segments suffice for every real interval including single points and either endpoint convention, by one-sided limits. The sum over prime powers of exponent at least two is $O(\sqrt X L^2)$ per modulus, so the total correction after inversion is $O(XL^{3-K})$. Increasing $K$ gives the primitive small-conductor bound $O_C(XL^{-C})$ uniformly in the target. No exceptional set arises here.

## 2. Phases, dyadic decomposition and the two norms

Fix a truncated block $D<d\le\min(2D,Y)$ above $D_0$, a set $\mathcal E$ of $H$ distinct integers in $[2X,4X]$, and the sum $\Sigma$ in the draft. For sufficiently large $X$, $D_0>1$, so all these primitive sums have no length term and a maximizing prime subset exists. For each reduced pair $(N,d)$ choose a maximizing interval with value $z_{N,d}$ and multiply by $\overline z_{N,d}/|z_{N,d}|$ if nonzero. Choose zero otherwise and for nonunits. This converts $\Sigma$ to a single complex sum whose value is real and nonnegative. A phase is attached to the entire interval, not chosen anew for each character.

Pad the support inside a binary interval of length $O(X)$ and use maximal dyadic subintervals of each selected integer interval. At most two occur at each length, since any further complete adjacent siblings would merge. At a fixed scale the corresponding coefficient $c_{N,d,b}$ on the block $b$ therefore satisfies $\sum_b|c_{N,d,b}|^2\le2$. Regroup first and then apply Cauchy in $(b,d,\chi)$ to
\[
 \sum_{b,d,\chi}^{*} T_b(\chi)
       \frac1{\varphi(d)}\sum_{N\in\mathcal E}c_{N,d,b}\overline{\chi(N)} .
\]
There is no absolute value inside either character sum other than the squares produced by Cauchy. Disjointness at this scale and the large sieve with endpoint $2D$ imply
\[
 U=\sum_{b,d,\chi}^{*}|T_b(\chi)|^2
 \ll(X+D^2)\sum_{X\le p\le3X}(\log p)^2
 \ll (X+D^2)XL^2.
\]
Here deleting $d/\varphi(d)\ge1$ weakens the estimate safely. For the other norm, add all nonprimitive characters only after squaring. Orthogonality gives an upper bound
\[
 V\le\sum_d\frac1{\varphi(d)}
 \sum_{\substack{N,N'\in\mathcal E\\ N\equiv N'\bmod d\\(NN',d)=1}}
        \sum_b c_{N,d,b}\overline{c_{N',d,b}}
 \le 2\sum_d\frac1{\varphi(d)}
       \sum_{N,N'\in\mathcal E}1_{d\mid N-N'} .
\]
The middle sum is real by its squared origin. To obtain the last inequality first take absolute values and use Cauchy on the block coefficients. Consequently no correlation or common choice of phases across different targets, moduli or intervals is assumed.

The diagonal contributes $O(HL)$. For a nonzero target difference of size at most $2X$ the divisor count is $X^{o(1)}$ uniformly, and $1/\varphi(d)\le\tau(d)/d$. This gives $V\ll HL+H^2D^{-1}X^{o(1)}$. The argument needs distinct targets, as supplied by the exceptional set. Summing the square-root bounds over $O(L)$ scales, then squaring, proves
\[
 \Sigma^2\ll X(X+D^2)L^5\left(H+H^2D^{-1}X^{o(1)}\right).
\]
The powers here allow two from the crude prime norm, two from summing scales and one from the diagonal.

## 3. Exception count and divisor weights

For the block's bad set $\Sigma\ge HXL^{-C}$. If $H=0$ there is nothing to absorb. Otherwise divide by $H^2X^2L^{-2C}$. The off-diagonal contribution is
\[
 \ll L^{2C+5}X^{o(1)}(D^{-1}+D/X)
 \ll L^{2C+5}X^{o(1)}(L^K X^{-1/2}+X^{-\kappa})=o(1).
\]
This is uniform for every block in the draft. Hence $H\ll(1+D^2/X)L^{2C+5}$. Taking the union of blocks gives at most $O((1+Y^2/X)L^{2C+6})$ exceptions. Outside the union the two logarithms, one from conductor summation and one from the number of blocks, give $O(XL^{2-C})$ for the unweighted sum. If $Y\le D_0$ there are no large blocks.

For $B>0$ use $E(q,N)\ll XL\tau(q)/q$ from the number of integers in one class and the length term. Set $j=\lceil2B+1\rceil$, $R=2^j$. The injection for $\tau(p^a)^j\le\tau_R(p^a)$ sends $(e_1,\ldots,e_j)$ to the counts $m_S$ of positions $1\le h\le a$ with $\{r:e_r\ge h\}=S$, for all $2^j$ subsets $S$. The counts sum to $a$ and recover each $e_r=\sum_{S\ni r}m_S$. Multiplication over primes gives the stated inequality. By summing the ordered factorization convolution harmonically, $\sum_{q\le Y}\tau_R(q)/q\le(1+\log Y)^R$. Thus
\[
 \left(\sum\tau(q)^B E(q,N)\right)^2
 \le \left(\sum E(q,N)\right)\left(\sum\tau(q)^{2B}E(q,N)\right)
 \ll \left(\sum E(q,N)\right) X L^{R+1}
\]
over the reduced moduli. Taking the unweighted saving $A_0=2A+R+2$ and then $C>A_0+3$ absorbs all fixed constants for sufficiently large $X$. Arbitrary restrictions, signs or complex coefficients of modulus at most one follow by termwise domination. No union over such choices is required.


## 4. The two modulus families

For $x=N/2$ one has $X\le x\le2X$ and $[x,3x/2)\subseteq[X,3X]$. For the fixed bands the exponent sum is at most $.50023$, hence $1+Y^2/X\ll X^{.00046}$. The three dyads have product in $(2x^{.500001},16x^{.500001}]$ and $1+Y^2/X\ll X^{.000002}$. In both examples the chosen $Y$ fits a fixed power gap, for example $\kappa=.49$ eventually. The bands and eventually the dyads are disjoint, fixing the three labels. On each dyad $[x^c,2x^c]$ or its fixed multiple the reciprocal mass is asymptotic to $(\log2)/(cL)$ by PNT. Removing primes dividing $N$ costs $O(LX^{-.149})$ in each sum. Therefore $L^{-3}$ is the correct order for the three dyads. A subinterval of target length $X^{.000002+\eta}$ contains at least half that length minus $O(1)$ even integers, exceeding the total exceptional count for fixed $\eta>0$ and large $X$. This does not locate any given even integer among the good targets.

## 5. Two supplementary strengthenings

These are the reviewer's deductions, without a separate independent review here.

**Disjoint intervals.** Replace $E(q,N)$ by
\[
 E_2(q,N)=\sup_{\mathcal I}\left(\sum_{I\in\mathcal I}|R_q(I,N)|^2\right)^{1/2},
\]
where $\mathcal I$ ranges over finite families of pairwise disjoint real intervals in $[X,3X]$. The same exceptional power follows. Conductor reduction and its inverse use the triangle inequality for the Euclidean norm before taking the supremum. For small conductors,
\[
 E_2(q,N)^2\le E(q,N)\sup_{\mathcal I}\sum_{I\in\mathcal I}|R_q(I,N)|
       \ll E(q,N)XL\tau(q)/q .
\]
This follows by summing the nonnegative prime counts and the lengths on disjoint intervals separately. Sum the square roots by Cauchy and take a larger logarithmic saving from maximal Bombieri–Vinogradov. For large conductors, dualize the Euclidean norm with a coefficient vector of norm at most one for each selected family. At a given scale each interval contributes at most two blocks, disjoint across all intervals of that family. Thus $\sum_b |c_{N,d,b}|^2\le2$ still holds. The proof of both large-conductor norms is unchanged. The same trivial upper bound $E_2\ll XL\tau(q)/q$ suffices for the weighted step.

**Uniform modulus endpoint.** The exceptional estimate with a larger logarithmic power holds even for $1\le Y\le X$. It can be vacuous near $X$. For $Y\ge X/2$ it follows from counting all targets trivially. Otherwise all preceding identities are valid. The elementary bound $d/\varphi(d)\le\sum_{h\le d}1/\varphi(h)\ll L$ follows from the squarefree expansion. For fixed $N$ a nonzero absolute difference occurs at most twice. Hence by Hölder
\[
 \sum_{N'\ne N}\tau(|N-N'|)
 \ll H^{3/4}\left(\sum_{n\le2X}\tau(n)^4\right)^{1/4}
 \ll H^{3/4}(XL^{15})^{1/4}.
\]
Use $\tau^4\le\tau_{16}$, then count the last factor trivially and sum the other fifteen harmonically. The new second norm is
\[
 V\ll HL+\frac{H^2}{D}(X/H)^{1/4}L^{19/4}.
\]
Set $\lambda=1+D^2/X$. For a nonempty bad set the block inequality becomes
\[
 1\ll \lambda L^{2C+5}/H
        +(\lambda/D)L^{2C+9}(X/H)^{1/4}.
\]
If $H>\lambda L^{8C+40}$ the first term tends to zero and the second is at most $L^{-1}\lambda^{3/4}X^{1/4}/D$. For $D\ge\sqrt X$ this is $O(L^{-1}\sqrt{D/X})$. For smaller blocks it is $O(X^{-1/4}L^{K-1})$. Both tend to zero uniformly, giving a contradiction. Union over blocks gives the exceptional bound with logarithmic exponent $8C+41$. This argument works also with $E_2$ above. It gives a nontrivial range $Y=X/(\log X)^R$ when $R$ is sufficiently large in terms of the requested savings. At a single prescribed target the diagonal in the second norm still obstructs an all-target conclusion.

## 6. Nearby theorems and distinctions

The comparison was a targeted primary-source check. I searched for variants of “Bombieri–Vinogradov almost all shifts”, “Elliott–Halberstam almost all residues exceptional set”, maximal and variational Barban–Davenport–Halberstam, and uniform prime progressions to three-factor large moduli. It is not a priority survey.

* [Lewko and Lewko, arXiv:1111.6190v2, Theorem 4, p. 2](https://arxiv.org/pdf/1111.6190v2#page=2) take the maximal sum of squared prime-count discrepancies over interval partitions separately for each reduced residue and modulus, then sum over residues and moduli. Their bound is of order $xQ\log^3 x$ for $x/(\log x)^A\le Q\le x$. [Lemma 16 and its subsequent application, pp. 8–10](https://arxiv.org/pdf/1111.6190v2#page=8) use the same two-block dyadic structure and primitive-character reduction. Their prime-support interval begins at one, so induced characters can cost prime terms there. In the present draft they cost none. Their theorem does not directly give the draft's exceptional target count for $Q\asymp X^{.50023}$. The present argument bounds a sparse set of common integer targets across all moduli via the nonzero differences of those targets.
* [Maynard, large moduli I, arXiv:2006.06572v2, Theorem 1.1 and Corollary 1.2, p. 3](https://arxiv.org/pdf/2006.06572v2#page=3) give absolute discrepancies for a fixed residue and moduli with a conveniently sized divisor. The constant depends on that residue. For a product above $x^{1/2}$ the first and second inequalities in Theorem 1.1 force the first factor to be nontrivial and smaller than $x^{.1}$, since $(Q_1Q_2)^7Q_1^5<x^4$. No such divisor occurs in the three bands here.
* [Maynard, large moduli III, arXiv:2006.08250v1, Theorems 1.1–1.2, p. 3](https://arxiv.org/pdf/2006.08250v1#page=3) permit much stronger residue uniformity in their own ranges. Theorem 1.2 is particularly close for three factors. Its $Q_2<x^{1/20-7\delta}$ and $Q_3<x^{1/10-4\delta}/Q_2^{3/5}$ force both corresponding actual factors to equal one in our rough bands. But the required lower bounds $Q_2>x^{40\delta}$ and $Q_2 Q_3>x^{1/10+12\delta}$ leave $Q_1<x^{.4-11\delta}$, which cannot carry the whole modulus. Theorem 1.1 has a weaker error and requires a factor scale at most $x^{.1}$, with the other scale near $x^{.4}$ in the small-$\delta$ range. Thus neither supplies the desired estimate here for every prescribed $N$.

I did not verify an exact published match to this particular combination of interval maximum, shared target, arbitrary signed restrictions and exception count in the bounded search. No claim of novelty follows.
