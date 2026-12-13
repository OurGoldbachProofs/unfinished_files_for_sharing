# Actual marked prime triples on long quadratic graphs

12 December 2026. Paper deduction during the [source search](live-exploration.md), using the [long-graph estimates](long-prime-graphs.md) and the classical linear sieve. No GRH input is used here. The conclusion concerns a positive part of a signed moment. It does not bound the net C4 error.

## 1. Result and relation to the signed test

Fix $0<a<1/100$ sufficiently small and use the data of [C4 §1](../slopes/joint.md). Write $N$ for a sufficiently large even integer, $L=\log N$ and
\[
 \rho=1/4-a,\quad
 D(n)=\prod_{\ell\mid n,\ \ell>2}\frac{\ell-1}{\ell-2},\quad
 S=2D(N)\prod_{\ell>2}(1-(\ell-1)^{-2}).
\]
Here and below $\ell$ is prime. Take
\[
                 N^{13/100}\le Q,\qquad 2Q\le N^{2/15}.
\]
Let $\mathcal Q$ be the primes $Q\le q<2Q$ with $q\nmid N$. Choose the independent uniform integer coefficients of [the long-graph note §1](long-prime-graphs.md), renaming the intercepts $B_0,D_0$ to distinguish them from C4 notation:
\[
 \frac{N}{40Q^2}\le A,C\le\frac{N}{32Q^2},\qquad
 \frac{N}{4Q}\le B_0,D_0\le\frac{3N}{10Q}.
\]
Set $k_q=Aq+B_0,\ j_q=Cq+D_0,\ F(q)=N-qk_q,\ G(q)=N-qj_q$. There are no wraps. Both $F(q),G(q)$ lie in $[N/4,3N/4]$.

There are constants $c_a,\kappa_a>0$ such that with probability at least $\kappa_a$ in these boxes, the number of $q\in\mathcal Q$ satisfying **all** the following conditions is at least $c_a S^2 Q/L^5$.

* $F(q)$ and $G(q)$ are primes.
* $k_q\ne j_q$, both slopes are squarefree, and every prime factor of either slope exceeds $q$.
* Both original C4 weights $w_{qk_q},w_{qj_q}$ are at least $c_a$. In particular $q$ really is the smallest prime factor of each complete complement.

The unit restrictions $(k_q,N)=(j_q,N)=1$ follow at prime values since $F(q)>k_q$ and $G(q)>j_q$ for large $N$.

On these triples both signed entries $G_{qk_q},G_{qj_q}$ from [the marked-prime note](marked-prime-errors.md) are positive and $\gg_a L/S$, since $\Lambda^\sharp_y\ll L^{1/10}$, with $y=\exp(L^{1/10})$. Here $G_{qk}$ denotes a signed entry, distinct from the polynomial $G(q)$. For any auxiliary prime $N/Q<p<2N/Q$, the contribution of the indicated triples alone to the sampled expression
\[
               \sum_{q\in\mathcal Q,\ k_q\ne j_q}
                \frac{p^2}{BB_q}\, G_{qk_q}G_{qj_q}
\]
is $\gg_a L^{-1}$, using $B\ll_a N/L$ and $B_q\ll_a N/(QL)$ of [C4 §2](../slopes/joint.md). Also $c_{qk_q},c_{qj_q}\gg_a1$ there because $A_q/V_q\ll_a S/L=o(1)$. Opposite signs at other labels can cancel this contribution. The coefficient boxes used here do not have the full uniform-intercept law of the earlier variance calculation.

## 2. A linear sieve with the small primes held out

Use the original scan of H. Iwaniec, *A new form of the error term in the linear sieve*, Acta Arith. 37 (1980), 307–320, local GL-W0008 scan, SHA-256 a6a962b15345953fe522160e0323df2bee9b29a93102c9fba2ad2c9b047d70e9. The inputs are (1) p. 308, the delay equations p. 309, the nonnegative remainder formulas pp. 310–311 and Lemmas 2–3 p. 313.

For each $q$ sieve primes $y\le\ell<z_q=q+1/2$ with $\omega(\ell)=1$, level $Z_q=z_q^{27/10}$ and $s=27/10$. The dimension-one condition (1) follows uniformly from Mertens' estimate, since removing primes from the product can only decrease it. Put
\[
 P_y=\prod_{\ell<y}\ell,\quad C_y=\prod_{\ell<y}(1-1/\ell)^{-1},\quad
 V_q^*=\prod_{y\le\ell<z_q}(1-1/\ell).
\]
Use the two Rosser weights $\lambda^\pm_{q,d}$ of p. 313, restricted to products of primes in this sieve. They satisfy $|\lambda^\pm_{q,d}|\le1$, are zero unless $d<Z_q$ is squarefree, and
\[
 T_q^-(k)\le1_{\ell\nmid k\ \forall\, y\le\ell<z_q}\le T_q^+(k),\qquad
 T_q^\pm(k)=\sum_{d\mid k}\lambda^\pm_{q,d}.
\]
The pointwise inequalities follow from Lemma 2 on a singleton and the signs of the remainders. Define $M_q^\pm=\sum_d\lambda^\pm_{q,d}/d$. Averaging over a complete residue system for the sifted primes gives $M_q^-\le V_q^*\le M_q^+$. Lemma 3 gives the other sides
\[
 M_q^+\le (F_s+o(1))V_q^*,\qquad M_q^-\ge(f_s-o(1))V_q^*,\qquad
 F_s=\frac{2e^\gamma}s,\quad f_s=F_s\log(s-1).
\]
The formula for $f_s$ follows by integrating $(s f_s)'=F_{s-1}$ from $2$ to $s<3$. In particular $2\log(1.7)>1$, so uniformly
\[
 M_q^+(2M_q^--M_q^+)\gg (V_q^*)^2,\qquad V_q^*/C_y\asymp L^{-1}.      \tag{1}
\]

## 3. Replacement on a single line

Let $A_y(k)=1_{(k,P_y)=1}$ and $P^\sharp(x)=C_y A_y(x)$ for positive integers. With $P(x)=1_{x\ {\rm prime}}\log x$, put $x=N-qk$ and
\[
 R_q^\pm(k)=A_y(k)T_q^\pm(k)P(x),\qquad
 H_q^\pm(k)=\frac{M_q^\pm}{C_y}P^\sharp(k)P^\sharp(x).
\]
For either sign, arbitrary fixed complex $b_q$ and every fixed $U>0$,
\[
 \mathbb E_{A,B_0}\left|\sum_{q\in\mathcal Q}b_q
             (R_q^\pm(k_q)-H_q^\pm(k_q))\right|^2
          \ll_U Q L^{-U}\sum_q|b_q|^2.                                  \tag{2}
\]

First replace $P(x)$ by $P^\sharp(x)$ in $R_q^\pm(k)$. Truncate $A_y(k)$ by the alternating inclusion-exclusion sum through degree $j=\lceil C_U\log L\rceil$. A difference requires at least $j$ distinct prime factors below $y$. Among $1\le k<p$ the fraction of such integers is at most
\[
      \sum_{\substack{e\mid P_y\\\omega(e)=j}}1/e
              \le (e_{\rm nat}\sum_{\ell<y}1/\ell\,/j)^j,
\]
where $e_{\rm nat}=\exp(1)$. This is smaller than any prescribed power of $L^{-1}$ by choosing $C_U$ sufficiently large. For each fixed $A$, the intercept law has maximal atom $O(1/p)$. The truncated and untruncated weights are bounded by $O(L\tau(k)^2)$ after including the prime or model factor. Thus Cauchy and the elementary divisor moments used in (6) of the long-graph note bound the mean square of their difference by any desired logarithmic saving. The resulting error in (2) follows from Cauchy in $q$.

The truncated product has a divisor expansion with coefficients of modulus at most one, since the two prime ranges are disjoint. Its level $Z$ satisfies
\[
 QZ\le Q\max_q Z_q\, y^j\le N^{(2/15)(37/10)+o(1)}
             = N^{37/75+o(1)} < N^{1/2-1/200}.
\]
Apply (3) of the long-graph note and remove the truncation.

Next replace $T_q^\pm(k)$ by its scalar $M_q^\pm$ inside $A_y(k)P^\sharp(x)$. Use the very same Fourier proof of (3) on the table
\[
 1_{x\in I}A_y(k)P^\sharp(x)\,(T_q^\pm(k)-M_q^\pm),\qquad I=[N/4,3N/4].
\]
It has mean square bounded by a power of $L$ in every row. Only the small-denominator estimate (5) needs a check. Take any $r\le L^R$ for fixed $R$, one class $k\equiv b\bmod r$ and any interval $J$ of slopes with $x\in I$. Every $d$ occurring in $T_q^\pm$ is coprime to $rP_y$ for large $N$. For every fixed $V$,
\[
 \sum_{\substack{k\in J,\ k\equiv b\bmod r\\d\mid k}}
        A_y(k)P^\sharp(N-qk)
   =\frac{|J|}{dr}\,\mathcal V_{q,b,r}
            + O_{V,R}((p/d)L^{-V}),                                    \tag{3}
\]
where $\mathcal V_{q,b,r}$ is independent of $d$.

Indeed if any $\ell\mid r$ divides $b(N-qb)$ then both sides have zero main term and the sum vanishes. Otherwise, on the single class modulo $dr$, each $\ell<y$, $\ell\nmid r$, forbids the one or two residues $0,N/q\bmod\ell$. Thus $\mathcal V_{q,b,r}$ equals $C_y$ times the product of the remaining local proportions. The alternating brackets through degrees $j'-1,j'$ for even $j'\asymp_V\log L$ have the prescribed density accuracy by $\sum_{\ell<y}2/\ell=O(\log L)$. Endpoint errors cost at most $C_y\sum_{e\le y^{j'}}2^{\omega(e)}=N^{o(1)}$, absorbed since $p/d\gg N^{1/2}$. This also proves (3) for $d=1$.

The main terms cancel **exactly** after summing (3) with the coefficients and subtracting $M_q^\pm$ times the assertion with $d=1$. The error pays for $\sum_{d\le Z_q}1/d\ll L$, the $r$ classes and partial summation against the small residual phase, by increasing $V$. Thus (5) of the long-graph note holds even per row for this substitution, proving (2). The disjoint prime ranges prevent a fixed relative sieve error from being multiplied by a growing number of frequencies.

## 4. Two true primes with two rough slopes

Write $R_q(k)=1_{P^-(k)>q}P(N-qk)$, with $P^-(k)$ the least prime factor. For the slopes in the coefficient boxes,
\[
 R_q(k)R_q(j)\ \ge\
 R_q^-(k)R_q^+(j)+R_q^+(k)R_q^-(j)-R_q^+(k)R_q^+(j).
\]
Indeed the difference is the sum of the product of the two nonnegative upper errors and the two lower errors each multiplied by the opposite nonnegative upper bound. Sum with weights $\log q$. For each of the three products use (2) twice, conditioning on the other coefficient pair. The expected squared norms of the outside weights are $O(Q L^{O(1)})$ by the divisor bound and the intercept law. By increasing $U$ and applying Markov's inequality, outside a proportion $O_V(L^{-V})$ for any fixed $V$, the three sums all agree with the corresponding $H$ sums up to $O(Q L^{-10})$. Consequently by (1)
\[
 \sum_{q\in\mathcal Q}(\log q)R_q(k_q)R_q(j_q)
 \ge c L^{-2}\!
       \sum_{q\in\mathcal Q}(\log q)
       P^\sharp(k_q)P^\sharp(j_q)P^\sharp(F(q))P^\sharp(G(q))
    -O(Q L^{-10})                                                       \tag{4}
\]
for an absolute $c>0$.

For each $\ell<y$ let $\nu_\ell$ count the nonzero classes $q\bmod\ell$ on which any of the four polynomials vanishes. On tuples with $\nu_\ell<\ell-1$ for every such $\ell$, none of these polynomials is identically zero modulo $\ell$ and $\nu_\ell\le6$. Exactly as for (10) in the long-graph note, the last sum before multiplication by $cL^{-2}$ equals
\[
                 Q\,\mathcal C+O_V(Q L^{-V}),\qquad
 \mathcal C=C_y^4\prod_{\ell<y}(1-\nu_\ell/(\ell-1)).                    \tag{5}
\]
For clarity, the same alternating brackets now use densities at most $6/(\ell-1)$ and moduli $e\le y^{O_V(\log L)}<Q^{1/3}$. The number of reduced classes is at most $6^{\omega(e)}\le\tau(e)^3$ and weighted maximal Bombieri–Vinogradov applies at scale $2Q$. The labels $q\mid N$ cost only $L^{O(1)}$.

### A positive proportion of coefficient boxes have the correct scale

We show that $\mathcal C\gg S^2$ on a set of probability $\gg1$. First impose $A,C\equiv0\bmod210$ and $B_0,D_0\equiv u\bmod210$ with $u$ avoiding $0,N$ modulo each of $2,3,5,7$. This is possible since $N$ is even, and costs a fixed positive proportion. The label class $1$ is allowed at all four primes.

Work conditionally on those congruences. For $11\le\ell<y$ exclude the event $\ell\mid(A,B_0)$ or $\ell\mid(C,D_0)$. This suffices for nondegeneracy of all four polynomials. The total probability excluded is at most $2\sum_{n\ge11}1/n^2+o(1)<1/4$. Indeed the four coefficients are independent progressions of step $210$, each of length $\gg N/Q^2\gg N^{7/10}$. Their joint law modulo any $m\le y^2$ coprime to $210$ differs from uniform residues by $O(m N^{-7/10})$ in total variation, by counting each class separately and telescoping the four factors.

For $\ell\nmid N$ in this range define
$X_\ell=4/\ell-\nu_\ell/(\ell-1)$,
also on excluded tuples. Under the uniform law modulo $\ell$ each unit label makes the two linear values independent uniform residues, each with exactly two forbidden values, $0$ and $N/q$. Hence $\mathbb E X_\ell=4/\ell^2$. Also $\mathbb E X_\ell^2\ll1/\ell^2$, since degeneracy has probability at most $2/\ell^2$ and otherwise $\nu_\ell\le6$. Distinct primes give independent variables under uniform residues modulo their product. In our conditional law the total error in the second moment of the sum is $O(y^4N^{-7/10})=o(1)$. Thus
\[
          \mathbb E\left|\sum_{\substack{11\le\ell<y\\\ell\nmid N}}
                        X_\ell\right|^2\ll1.
\]
Outside an additional probability at most $1/4$ the sum is bounded below by a fixed negative constant.

On the surviving tuples, for $\ell\nmid N$ the logarithm of the local factor in $\mathcal C$ is $X_\ell+O(\ell^{-2})$. For $\ell\mid N$ the two quadratic conditions at unit labels coincide with the linear ones, so $\nu_\ell\le2$ and the local logarithm is at least
$2\log((\ell-1)/(\ell-2))-O(\ell^{-2})$
for $\ell\ge11$. The missing large prime factors of $N$ contribute $O(L/y)$ to $\log D(N)$. The first four primes contribute bounded factors bounded away from zero. This proves the asserted $\mathcal C\gg S^2$ with probability $\gg1$.

It follows from (4) and (5), dividing by $L^3$, that with probability at least a fixed $\kappa>0$, at least $c_0 S^2 Q/L^5$ labels have prime reflected values and two genuinely $q$-rough slopes, for an absolute $c_0>0$.

## 5. Keeping the full marks away from zero

We give a separate uniform upper estimate for the discarded observations. Put $K=N/q$. For a squarefree slope $k$ with $P^-(k)>q$, take $r$ its largest prime factor and $k=d r$. We require $qk\in[N/4,3N/4]$ and $N-qk$ prime. Then $U=K/d\gg N^{13/100}$, $r\le U$ and $(qd,N)=1$. A common divisor of $qd,N$ would divide the prime $N-qk>qd$. The two-root upper sieve gives
\[
       \#\{r\le U:r,N-qd r\ \mathrm{prime}\}
                 \ll S D(qd) U/(\log U)^2\ll S K/(d L^2).               \tag{6}
\]
This uses the argument of [the complete-sum calculation, §5, (8)](../../../C-complete.zh.md) with $\log U\ge(13/100)L$ up to a constant. Explicitly, sieve $r(N-qd r)$ at $U^{1/20}$ with level $U^{1/2}$. There are two roots away from $qdN$ and one at its prime divisors, by coprimality. The dimension-two upper bound is $O(UD(qdN)/\log^2 U)$, the summed remainder is $O(U^{1/2}\log^{O(1)}U)$ by the bound $2^{\omega(m)}$ for squarefree moduli $m$, and small prime values cost $O(U^{1/20})$. Here $D(qd)\ll1$ since every prime in $qd$ is $\ge N^{13/100}$ and $qd<N$. The possible $d$ have $\sum 1/d\ll1$ by the prime harmonic sum over $[N^{13/100},N]$. This gives $O(SK/L^2)$ candidates.

Let $\Xi(k)$ denote the unsquared expression defining $w_{qk}$. Since $2(13/100)>\rho$, every subset of two or more prime factors contributes zero. Thus, writing $t_\ell=\log\ell/L$,
\[
              \Xi(k)=1-\!\!\sum_{\substack{\ell\mid qk\\t_\ell<\rho}}
                                (1-t_\ell/\rho).
\]
For fixed $0<\xi<a$, the candidates with $|\Xi(k)|\le\xi$ number at most
\[
                         O((\xi+o(1))SK/L^2).                         \tag{7}
\]

Indeed if $r<N^\rho$ then all factors enter, giving
$\Xi(k)=1-\omega(qk)+1/\rho+O(1/L)$,
since $qk\in[N/4,3N/4]$. The distance of $1/\rho$ from the nearest integer is $4a/\rho$ for the indicated $a$, excluding this case. If $r\ge N^\rho$ and only $q$ enters, $\Xi(k)=t_q/\rho\ge0.52$. Otherwise mark any one entering prime $\ell\mid d$ and put $d=\ell d'$. With $d',q$ fixed, the constraint $|\Xi(k)|\le\xi$ places $t_\ell$ in an interval of length $2\rho\xi$, because $r$ does not enter. Over primes $\ell\ge N^{13/100}$ in such an interval the reciprocal sum is $O(\xi+1/L)$ uniformly by Mertens' estimate. The sum over $d'$ costs $O(1)$ in harmonic weight. Summing (6) proves (7).

A nonsquarefree $q$-rough slope requires $\ell^2\mid k$ for some $\ell>q$, so there are $O(K/q)$ such slopes even without the reflected prime condition. Each slope at a fixed label has probability $O(1/K)$, and the two coordinates are independent for that label. Therefore the expected number of labels counted in §4 but failing squarefreeness or $|\Xi|>\xi$ on at least one side is
\[
 \ll (Q/L)\big((\xi+o(1))S/L^2+1/Q\big)\big(S/L^2+1/Q\big)
 \ll (\xi+o(1)) S^2Q/L^5.
\]
Coincidence of the two slopes costs an additional $O(Q^2/(N L))$ in expectation by the maximal atom bound and independence. Choose $\xi$ sufficiently small in terms of $a,c_0,\kappa$ before taking $N$ large. Markov's inequality then leaves probability at least $\kappa/2$ of retaining at least $c_0 S^2 Q/(2L^5)$ good labels on the event of §4. This proves §1 with a fixed positive threshold at most $\xi^2$.

## 6. What remains unknown

The lower bound uses a monotone vector-sieve inequality followed by an upper estimate for a thin discarded set. It does not justify replacing the full $w^*$ by signed short-divisor weights inside an absolute discrepancy. In particular, the sign of the **sum** of the two-coordinate errors in C4 has not been determined. Even the positive-triple argument is restricted to a range where $Q z_q^{2.7}$ lies below the distribution level and no two marked prime factors can sum to less than $\rho$ on the logarithmic scale. For $q>N^{1/3}$ the exact roughness condition forces the slope itself to be prime, which these estimates do not reach.
