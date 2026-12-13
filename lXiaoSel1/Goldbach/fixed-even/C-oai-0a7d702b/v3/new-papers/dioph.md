# Family 383 and the fixed-even Goldbach rows

12 December 2026. Author derivation for batch 05. Parent OPEN. The estimates below apply to a single integer at a time. Sections 1–3 give a conditional use of the new manuscripts. Section 4 gives a separate elementary reduction of the actual signed composite statistic, using [joint.md](../slopes/joint.md) as input. Section 5 tests stronger mechanisms on the proposed prime clusters. None supplies the missing sign.

## 1. Precisely which inputs are being used

The three December 11 editions in the [December 12 release](https://raw.githubusercontent.com/openai/math/0a7d702ba75db81ba09de7600adeefcd637588c1/history.md) are pinned at [openai/math 0a7d702ba75db81ba09de7600adeefcd637588c1](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1). I checked the checkout revision and the named source paths. The repository README describes manuscripts at varying stages of verification. Theorem numbers below refer to that revision. The paths for Lean begin in lean/OAI. This is a static reading of statements and selected proof steps. No compiler, kernel, Comparator, external acceptance or full proof review is claimed. In particular the row deductions here are at paper level.

* The abc conjecture, lines 128–156, 188–197, 229–249, 252–272. Theorem A gives a six-level tower threshold and an effective multiplier for coprime positive triples. D counts exceptional logarithmic scales. Its counting argument at 4921–4960 requires widely separated heights. Many rows at the same $N$ do not give such a list. The effective one-target argument at 4962–4999 uses the Vojta manuscript's Appendix A. In Lean the classical route uses ABC/Main.lean 45–63 via Rational/Reduction and FiniteObstruction. The effective entry 22–35, 56–86 instead invokes Rational/Deduction 143–147 and OneTarget 9–11, which combines simultaneous transport and the price obstruction. See the [cutoff comparison](../lean/claim-map.md). The useful extra here is **Theorem B on moving squarefree binary forms**. Its proof sets up a sequence of small-height moving coefficients at 5089–5105, controls primitive reduction and splitting at 5180–5198 and feeds a negative sum of local minima to the finite obstruction at 6244–6289. The curve version C recovers B at 6644–6658. I found no direct Comparator target for B or C among the two abc configurations.
* Vojta's conjecture and strong Bombieri–Lang, lines 223–296, 403–452, 7888–7906. Theorem A on one fixed smooth proper pair, with reduced normal-crossings boundary and big error bundle, is sufficient below. A finite prime contributes **once even when many coordinates meet the boundary**. This is explicit in Vojta/Statements.lean 211–218, where one indicator is summed per prime. Vojta/Main.lean 45–65 fixes the exceptional set before the Weil heights and the additive constant after them. HeightAndFiniteness 24–41 lifts the closed-point result, TruncatedBound 16–18 reduces to an integer Jacobian estimate, and Jacobian/IntegerBound 20–24 uses the shared abc finite obstruction with a Witt certificate. This is a common proof ingredient, so the two routes below do not independently validate the underlying manuscripts. EffectiveVojta/SolverTheorems 356–396 transfers encoding, coverage and correctness of partial recursive solvers. No computation of the cut or its degree is needed here. Theorem B requires a positive slope below the geometric threshold on the specified open. Theorem C for nonempty boundary requires integral sections over one fixed finite-type ring. Inverting each new prime in a different ring gives no uniform count.
* Effective Zilber–Pink, lines 187–268, bounds the sum of degrees of optimal subvarieties after fixing the embedded ambient mixed Shimura variety. Defect means special-closure dimension minus dimension. Lines 1170–1266 count normalized Chow forms using individual bounds and a family reduction. Lines 12733–12780 distinguish generic Hodge tensors from extra tensors at a chosen point for the listing procedure. EffectiveTheorems 910–981 transports projective degree, optimality and formula codes. Theorems 39–67 and Assembly/Reduction 33–51 separate the recursive degree bound from the listing algorithm. The latter uses connectedness, a canonical model and an algebraic embedding.

The Comparator configurations ClassicalABC, EffectiveABC, TruncatedVojta, EffectiveVojta and EffectiveZilberPink name respectively 3, 6, 3, 3 and 2 theorem targets and allow propext, Classical.choice and Quot.sound. These are specifications of checks. Neither the product-of-lines specialization below nor the cotangent-plane test has a checked local Lean bridge.

## 2. A uniform sparse tail on individual rows

Let $L=\log N$, $1\le k\le N$, $(k,N)=1$, and $y_t=N-kt$ for integer indices with $1\le y_t\le N$. Write $b(y)=y/\operatorname{rad}(y)$. No condition on the primality of $t$ or $y_t$ is imposed. In particular this also applies with the fixed slope and the varying index interchanged whenever the new fixed slope is a unit modulo $N$.

**Consequence of Vojta A.** Fix $0<\delta<\epsilon<1$. In any block of indices of diameter at most $N^\delta$, at most $O_{\delta,\epsilon}(1)$ have $b(y_t)\ge N^\epsilon$. Therefore in any interval of length $T$ their number is
\[
                  O_{\delta,\epsilon}(1+T N^{-\delta}).              \tag{1}
\]
The implied constants have no dependence on $N,k$ or the interval. This is a saving even on arbitrarily short polynomial-length rows.

Choose a rational $0<\eta<\epsilon-\delta$ and a fixed integer $m$ with $m(\epsilon-\delta-\eta)>2$. Apply A over $\mathbb Q$ in degree one, with the product model over $\mathbb Z$, to
\[
 X=(\mathbb P^1)^m,\qquad D=\bigcup_i\{x_i=0,1,\infty\},\qquad
 K_X+D=A=\mathcal O(1,\ldots,1).
\]
The identity of line bundles follows from degree $-2+3=1$ on each factor. The boundary has simple normal crossings and $A$ is ample. Use the sum of ordinary logarithmic heights. Thus for a fixed proper closed $Z$ and a constant $C$, outside $Z$,
\[
      (1-\eta)\sum_i h(x_i)\le
       \sum_{\ell:\,x\bmod\ell\in D}\log\ell+C .
\]
The discriminant term vanishes. A fixed finite set of omitted primes would only decrease the count.

In a nonempty block fix an anchor $t_0$ with output $y_0$. Choose any $m$ non-anchor bad indices $t_i$, allowing repetition. Set $y_i=y_{t_i}$, $d_i=(y_i,y_0)$ and $x_i=y_i/y_0$. Since $(y_0,k)=1$, $d_i\mid |t_i-t_0|$. These coordinates avoid the boundary. In lowest terms the numerator, denominator and difference are $y_i/d_i,y_0/d_i,k(t_i-t_0)/d_i$ up to sign. All prime divisors of the denominators and all those from $k$ cost at most $\log(y_0 k)$ **in total**. Hence outside $Z$,
\[
 \begin{aligned}
 \sum_i(\log y_i-\log d_i)-m\eta L
 &\le (1-\eta)\sum_i h(x_i)\\
 &\le \log(y_0 k)+\sum_i
     \big(\log\operatorname{rad}(y_i)+\log(|t_i-t_0|/d_i)\big)+C.
 \end{aligned}
\]
The two gcd losses cancel. This forces $m(\epsilon-\delta-\eta)L\le2L+C$, impossible for large $N$.

It remains essential to handle the exceptional set. All tuples from the Cartesian power of the bad non-anchor ratios belong to the **same** $Z$. Its intersection with the affine chart lies in the zeros of a fixed nonzero polynomial. If the set of ratios had more elements than the maximum individual degree, successive univariate interpolation would force the polynomial to be identically zero. The ratios are distinct as functions of their indices, so adding back the anchor proves the block bound. Partitioning gives (1). An effective polynomial could in principle be used with a prescribed constant, but no practical size for the cutoff is inferred.

**Alternative using abc B alone.** For central outputs $y_i\ge cN$ take $m$ distinct bad indices in a block of diameter $H$, with the first as anchor. At $P=(y_1:k)$ use
\[
 F(X,Y)=Y\prod_{i=1}^{m}(X-(t_i-t_1)Y).
\]
This primitive squarefree binary form has degree $m+1$, height at most $m\log(1+H)$ and $F(P)=k\prod_i y_i$. Its rational contact sum is $\log\operatorname{rad}(k\prod_i y_i)$. Theorem B yields
\[
 (m-1-\eta)(L+\log c)
 \le L+m(1-\epsilon)L+C_{1,m+1,\eta}(1+m\log(1+H)).
\]
For $m\epsilon>2+\eta$, some fixed sufficiently small positive $\delta$ gives a contradiction at $H=N^\delta$. This version does not supply the full exponent range in (1). Granville's [ABC Allows Us to Count Squarefrees](https://dms.umontreal.ca/~andrew/PDF/polysq3.pdf), Theorem 5 and the translated-product argument in the proof of Theorem 8, give useful fixed-form context. One cannot silently let the offsets vary with $N$ in a bound whose constant depends on the form. No priority claim is made.

## 3. Actual common input prime, squarefree outputs

Use the notation and intervals of [common-prime.md, §1](../slopes/common-prime.md). In particular $Q=N/K\ge N^a$, $W=\prod_{\ell\le w}\ell=L^{o(1)}$, and $\mathcal Q_b$ consists of the actual input primes in the specified interval with $q\equiv b\bmod W$ and $q\nmid N$. Fix $r\ge1$ and any compatible unit slopes $k_i$ in the stated range. Thus $(k_i,N)=1$ and $(N-bk_i,W)=1$. Write
\[
 \nu_{\ell^2}=\#\{k_i\bmod\ell^2:\ell\nmid k_i\}.
\]
For each fixed $A>0$, (1) and Siegel–Walfisz give uniformly
\[
 \boxed{\displaystyle
 \sum_{q\in\mathcal Q_b}\prod_{i=1}^r\mu^2(N-k_iq)
 =M_b\prod_{\ell>w,\ \ell\nmid N}
       \left(1-\frac{\nu_{\ell^2}}{\varphi(\ell^2)}\right)
 + O_{a,r,A}(M_b L^{-A}).}                                      \tag{2}
\]
The product concerns **individual** squarefreeness. Two outputs may share a prime. Since $r$ is fixed it equals $1+O_r(1/w)$. There is no claim for $r$ growing with $N$.

To see this put $\kappa=a/(4r)$ and truncate $\mu^2(y)=\sum_{d^2\mid y}\mu(d)$ at $d\le N^\kappa$. Any omission requires $b(y)\ge d>N^\kappa$. Apply (1) with $\epsilon=\kappa$ and $\delta=\kappa/2$ to each slope. Even allowing the divisor bound $N^{o_r(1)}$ for products of truncated sums, the total cost is $O((1+QN^{-\kappa/2})N^{o_r(1)})$, negligible since $M_b=Q L^{-1-o(1)}$ up to fixed factors.

For a tuple of squarefree divisors put $d=[d_1,\ldots,d_r]$. Each nonempty system $d_i^2\mid N-k_i q$ imposes a unique residue mod $d^2$, since any prime of $d_i$ dividing $k_i$ gives no solution. For a prime of $N$, the input is a unit and so is every slope, hence no output is divisible by it. Compatibility removes all primes of $W$. At most $(2^r-1)^{\omega(d)}$ tuples have a given lcm. For $\max d_i>L^B$ use the integer cap $O(Q/d^2+1)$ and $d\le N^{r\kappa}$. Their total contribution is
\[
      \ll_r Q L^{-B/2}+N^{r\kappa+o_r(1)}
\]
by the convergent series with terms $(2^r-1)^{\omega(d)}d^{-3/2}$. Choose $B$ sufficiently large in terms of $A,r$.

For $\max d_i\le L^B$, the modulus $W d^2$ is polylogarithmic in $Q$. Each compatible class is a unit class. The [Siegel–Walfisz estimate](https://arxiv.org/pdf/1710.08403#page=3) on the given interval supplies the fraction $1/\varphi(d^2)$ of $M_b$ with arbitrary log saving after summing the $O(L^{Br})$ tuples. Omitting primes of $N$ costs $O(L)$ per tuple. Extending the main term costs $O_r(M_b L^{-B/2})$ by the analogous convergent series with $d^{1/2}/\varphi(d^2)$ in place of $d^{-3/2}$. Locally the excluded unit classes are exactly $N/k_i\bmod\ell^2$ for unit slopes. Inclusion–exclusion gives (2).

For a single row, elementary summation of $Q/d^2+1$ for $d$ up to $\sqrt N$ pays an unwanted $O(\sqrt N)$, significant when $Q\ll\sqrt N$. Equation (1) removes that particular loss. On the opposite orientation in joint.md the row length is already $\gg N^{1/2+a}$, so that loss is harmless there.

For the prime-cluster test in common-prime.md (1), prime outputs count at most the left side of (2). For tuples with $G_r=1+o(1)$ the threshold divided by $M_b$ is $\tau^r d_*^r G_r=L^{-r+o(1)}$. The squarefree upper bound divided by $M_b$ tends to one. This gap is a factor $L^{r-o(1)}$ even with an arbitrarily accurate error in (2). A squarefree semiprime has the same ratio $b(y)=1$ as a prime.

## 4. A separate, unconditional support reduction for the signed composite statistic

Here all letters revert to [joint.md, §§1–4](../slopes/joint.md). In particular $q$ is now the fixed outside prime of a row, $Q=1/H_N(R)$ is the Selberg main coefficient, and $Y(x)=U(x)\log x\,1_{\rm composite}/S$. This calculation uses the internal estimates (3), (4), (9), (10) there and the [folded square estimate](../../../C-complete-whole.zh.md) §3. It requires none of the three December claims.

For $0\le\theta\le a$ define
\[
     Y_\theta(x)=Y(x)\,\mu^2(x)\,1_{\{P^-(x)>N^\theta\}} .
\]
For fixed sufficiently small $a>0$,
\[
             |J(Y)-J(Y_\theta)|\ll_a \theta+o_a(1)               \tag{3}
\]
uniformly for this range of $\theta$. In particular the change is $o_a(1)$ at $\theta=0$ or $\theta=L^{-1/2}$. At the latter choice both actual output composites can be taken squarefree with every prime factor above $\exp(\sqrt L)$. The centered coefficient $c_{qk}$ still contains the full unrestricted unit comparator.

**Proof.** Put $T=Y-Y_\theta$, $D_0=U\log x/S$, and let $\mathcal B$ be the set of $x\in I$ with a prime divisor at most $N^\theta$ or any square prime divisor. On the $u$ side the nonzero $w_{qk}$ are bounded by a constant depending on $a$ and have unique orientation, with $P^-(N-x)>N^a$. Use a second copy $U'$ of the same Selberg square at radius $N^a$, with the same exclusion of primes of $N$. It equals one on this rough support and is nonnegative elsewhere. On the $v$ side use $A_q/V_q\ll_a S/L$ and at most $1/a$ distinct prime divisors $q>N^a$ per $N-x$. Every contributing $x$ has $(x,N)=1$. The mean for $q$ has mass $B_q/B$, where $B\asymp_a N/L$. Hence
\[
 \begin{aligned}
 \mathbb E u_q(T)&\ll_a \frac{L^2}{NS}
     \sum_{\substack{x\in\mathcal B\\(x,N)=1}}U(x)U'(N-x),\\
 \mathbb E v_q(T)&\ll_a \frac{L}{N}
     \sum_{\substack{x\in\mathcal B\\(x,N)=1}}U(x).
 \end{aligned}                                                     \tag{4}
\]

For clarity take $U'$ either as above or identically one and set $Q'=1/H_N(N^a)\ll_a S/L$ or $Q'=1$, respectively. For a prime $\ell\le N^a$ with $\ell\nmid N$ and $j=1,2$, impose $\ell^j\mid x$. Expand both squares and coprimality to $N$. Each compatible system of congruences has rounding error $O(1)$. Since the coefficients are bounded by fixed divisor powers, the total rounding error summed over both choices of $j$ and all such $\ell$ is
\[
             O(N^{2\rho+3a+o(1)})=O(N^{1/2+a+o(1)}).
\]
The main density has a factor $\varphi(N)/N\ll 1/S$. At each prime $p\nmid N$ of the sieve the two divisibility indicators for $x,N-x$ have states $00,10,01$ with probabilities $(p-2)/p,1/p,1/p$. At **each** allowed state the ratio to the law of independent Bernoulli variables with mean $g_p=1/(p-1)$ is $(p-1)^2/(p(p-2))$. The product of these ratios over $p>2$ converges. The square condition $j=2$ contributes an additional $1/\ell$ conditional on $\ell\mid x$, because all other tests there are squarefree. Nonnegativity thus bounds the main count by
\[
       \ll (N/S)\,g_\ell \ell^{1-j}\, Q_\ell Q',
       \qquad Q_\ell=\mathbb E_g[U\mid\ell\mid x]
                 \ll_a S\log\ell/L^2 .
\]
The restriction $a<1/20$ ensures the cited fold is uniform at this radius. Summing $j=1$ up to $N^\theta$ and $j=2$ up to $N^a$ costs
\[
       \ll_a (N/S)\, Q'\,\frac{S}{L^2}(1+\theta L)
\]
by $\sum_{p\le z}\log p/(p-1)\ll1+\log z$ and $\sum_p\log p/(p(p-1))<\infty$. For squares of primes above $N^a$ the crude count $\ll N^{1-a}$ and the divisor bound for the two weights suffice. Inserting into (4) proves $\mathbb E(u_q(T)+v_q(T))\ll_a\theta+o_a(1)$.

Finally set $D_q=u_q(D_0)+v_q(D_0)$. By (9) of joint.md, $D_q\le O_a(1)+e_q$ with $\|e\|_2=o_a(1)$ and $\|D\|_2=O_a(1)$. Both $|z_q(Y)|$ and $|z_q(Y_\theta)|$ are at most $D_q$, and $|z_q(T)|\le u_q(T)+v_q(T)\le D_q$. The difference of the two squared norms is bounded by $2\mathbb E[D_q(u_q(T)+v_q(T))]\ll_a\theta+o_a(1)$ by Cauchy. The removed diagonals cost $o_a(1)$ by (10) of joint.md, proving (3).

Consequently a full miss still forces the lower bound $1/9-o_*(1)$ with $Y_{L^{-1/2}}$ in place of $Y$. This narrows the support of the missing signed upper bound. It gives no deficit below $1/9$. With $\theta$ a fixed positive power threshold the constant in $O_a(\theta)$ must be paid.

## 5. What happens on the actual simultaneous prime hits

Take the fixed $r$ and the distinct slopes of common-prime.md. A hit has $p_i=N-k_i q$ prime with $p_i\ge cN$, where $c=\sigma-\eta(1-\sigma)>0$ in that note. All $k_i$ and $q$ are $O(N^{1-a})$ and units modulo $N$. The $p_i$ are pairwise distinct and prime to $N$.

**Direct radical and height tests.** For a single primitive triple, $\operatorname{rad}(Nk_iq p_i)\ge q p_i\gg N^{1+a}$ for large $N$. Even a central prime summand alone supplies $\log N-O(1)$ in the radical count. For a common $q$ the binary form $XY\prod_i(X-k_iY)$ at $(N:q)$ has degree $r+2$ and contact sum at least $\sum_i\log p_i\ge rL-O_r(1)$. This already meets the $(r-\eta)L$ requirement of abc B. The coefficient height term only relaxes the inequality. On $(\mathbb P^1)^r$ with the same boundary as §2, $x_i=p_i/N$ has total height $rL$, and the very same distinct output primes pay that much up to $O_r(1)$. Adding every pairwise ratio to artificially raise dimension also imposes equations such as $x_{ij}x_{jk}=x_{ik}$. The enlarged tuples need not escape the exceptional subset, unlike the Cartesian grid used in §2.

**Even the stronger cotangent test.** Vojta TeX 5254–5267, 5348–5358, 5816–5824, 5856–5889 and 5952–5964 treat an algebraic plane $W_0$ of arbitrary rank $1\le s\le r$ in the logarithmic cotangent fibre and allow an arbitrary finite field of definition $E$. The determinant is that of the tautological **subbundle**. The authors compare its height to the projected local Euler charge $\mathcal E(x,W_0)$, with an extra tolerance and a fixed exceptional set.

In the preceding product, $\Omega^1(\log D)=\bigoplus_i\mathrm{pr}_i^*\mathcal O(1)$. Fix the identifications given on each factor by $dt/(t(t-1))$ corresponding to the section vanishing at infinity. Trivialize the $i$th fibre by the basis dual to the primitive vector $(p_i,N)$. It is integral at all finite places and has norm $1/N$ at infinity under max norms. Use coordinates in these bases for $W_0$, and let $P=(P_I)$ denote its Plücker vector. The determinant metric in the cited lines, or the product formula in these coordinates, gives
\[
                 h_{\det W_0}(x,W_0)=sL-h(P)+O_r(1).               \tag{5}
\]
Indeed the determinant norm is the maximum minor norm at finite places and $N^{-s}$ times that norm at infinity, up to bounded metric comparison.

Choose $I$ of size $s$ with $P_I\ne0$. At each $p_i$ for $i\in I$ the only contact is the simple zero in coordinate $i$. For $j\ne i$, $p_i\nmid p_j$ and $p_i\nmid k_jq$, the latter because both factors are smaller than $p_i$. All $p_i$ are good for large $N$. Thus the Euler functional modulo $p_i$ on the rational lattice is a unit times the $i$th coordinate, by the residue formula. At $u\mid p_i$ in $E$ let $e_u$ be the ramification index and choose an integral basis matrix for the saturated local plane, with basis vectors in columns. Its largest minor has absolute value one because the plane lattice is saturated. If $m_u$ is the minimum valuation of the entries in row $i$, the loss of length from full charge there is $\min(e_u,m_u)$, using the scalar extension of the functional from the rational point. This is at most the valuation of its minor on $I$, by expansion along row $i$. With $n_u=[E_u:\mathbb Q_{p_i}]/[E:\mathbb Q]$ the normalized lost log charge is at most
\[
          n_u\log(\|P\|_u/|P_I|_u).
\]
The prime sets used for different $i$ are disjoint. Summing and extending to all places bounds the total loss by $h(P)$, by the product formula for $P_I$. The full charges at those rational primes sum to $\sum_{i\in I}\log p_i$. Thus
\[
  \mathcal E(x,W_0)\ge sL-O_{r,c}(1)-h(P)
                   \ge h_{\det W_0}(x,W_0)-O_{r,c}(1).
\]
The stronger inequality is therefore automatically satisfied up to bounded error on these hits, **uniformly even for planes chosen after seeing the data**. This calculation also works for central pairwise coprime squarefree outputs whose prime divisors avoid the other boundary contacts, ignoring the bounded mass of the fixed bad primes. It does not exclude all possible geometric constructions.

**A concrete Zilber–Pink test.** Use the modular example in the Zilber–Pink manuscript at 249–257. In the fixed $S=Y(1)^{r+1}$ with its usual affine projective embedding, use the rational curve
\[
   t\longmapsto (1/t,\ N/(N-k_1 t),\ldots,N/(N-k_r t)).
\]
Its irreducible closure in $S$ has degree at most $r+1$ by clearing the distinct linear denominators. Thus even the ambient variety and the degree bound here can be held fixed as $N$ varies. The [description of modular special subvarieties](https://arxiv.org/pdf/1905.00827#page=2) requires for a proper special locus a CM coordinate or a modular relation between coordinates. The [modular polynomial construction and Theorem 20.13](https://math.mit.edu/classes/18.783/2015/LectureNotes20.pdf) give integer coefficients and monicity in the output coordinate. CM values of $j$ are algebraic integers. At a hit each coordinate is a rational noninteger with its own denominator prime, respectively $q,p_1,\ldots,p_r$. No coordinate is CM. A modular equation is impossible since a coordinate integral at the other coordinate's denominator prime cannot have a nonintegral output under a monic integral equation. This argument works in either ordering, taking the prime of the output denominator. The distinct poles give the analogous obstruction identically along the curve.

Hence a hit has full special closure and defect $r+1$, whereas the curve has defect $r$. Such a point is never optimal. Even a uniform degree bound or an exact list of all optima cannot cap the number of these hits. In a toric version, $q,p_1,\ldots,p_r$ are already multiplicatively independent by unique factorization. Recording the repeated $q$ in extra coordinates instead places the entire parametrized family on the same diagonals.

## Decision

The useful transfer from the new Diophantine claims is a uniform estimate on large repeated factors, yielding (2) for prime inputs. A separate check of the older signed statistic permits (3) without those claims. For the original objective one still needs a pointwise signed estimate on that remaining squarefree composite support, or a prime-output upper bound incompatible with the positive proportion of inflated clusters in [common-prime.md](../slopes/common-prime.md). Neither all-even conclusion follows here. No statement is made about the truth of Goldbach or about the exhaustion of unrelated methods.
