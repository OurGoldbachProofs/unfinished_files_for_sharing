# Independent audit of rough prime labels on the two quadratic graphs

12 December 2026. Reviewer spectral, author erh. Paper review under audit 31. I matched the SHA-256 values of [the rough-graph note](rough-prime-graphs.md), [the long-graph estimate](long-prime-graphs.md) and [the earlier sampling law](../deep/short-list.md) with the three frozen inputs. The first is 90e26eb7dd5b5ce98b57a61613d0c5c44cb2f70dbf22a85909c059fefc0c7312.

**Verdict.** The two-sided roughness, both positive lower bounds on the actual marks, the count $\gg_a S^2Q/L^5$ with probability $\gg_a 1$, and the normalization $\gg_a L^{-1}$ for the selected positive terms pass. Here $a$ is fixed sufficiently small, $N$ is any sufficiently large even integer, and $N^{13/100}\le Q$ and $2Q\le N^{2/15}$. The probability is over the two independent coefficient pairs for this prescribed $N,Q$. There is no uniform choice of a successful tuple for different $N$ or $Q$, no signed lower bound on the full sample, and no assumption that $N$ is a miss. The calculation uses the previously [reviewed long-graph estimate (3)](audit-long-prime-graphs.md) and the classical linear sieve. It requires no GRH.

## 1. Actual support and the sieve at the label prime

Write $L=\log N$, $y=\exp(L^{1/10})$, $z_q=q+1/2$, $Z_q=z_q^{2.7}$ and $p$ for the auxiliary prime in $(N/Q,2N/Q)$. For each label in the stated block,
\[
 0.275N\le q(Aq+B_0)\le 0.725N
\]
by the four endpoints, and the same holds for the second coordinate. All slopes lie strictly between 0 and $p$. For each fixed $A$ and $q$, the slope $k_q$ has maximal atom $O(Q/N)=O(q/N)$ by the uniform intercept, and the same is true for $j_q$. The two slopes at that label are independent. Slopes at different labels on a graph need not be independent.

I read pp. 308–313 of H. Iwaniec, [*A new form of the error term in the linear sieve*](https://doi.org/10.4064/aa-37-1-307-320), in the local scan, SHA-256 a6a962b15345953fe522160e0323df2bee9b29a93102c9fba2ad2c9b047d70e9. The inputs are Lemmas 2–3 on p. 313, the definitions of the remainders on pp. 310–311, condition (1) on p. 308, and the delay equations on p. 309.

Use only the primes $y\le\ell<z_q$ and density $1/\ell$. Condition (1) with dimension one has an absolute constant by Mertens for the full prime product, and deleting primes can only reduce that product. Lemma 3 uses this condition, so no estimate on a sequence of actual quadratic prime values is being assumed. The two ranges $z_q\le Z_q$ and $z_q\le Z_q^{1/2}$ both hold. Lemma 2 on a singleton gives the pointwise brackets because the discarded sifting counts are nonnegative. The two weights are supported on squarefree $d<Z_q$ by the alternating prefix constraints in their definition. In particular the last constrained prime cubed dominates that prime and a possible following smaller prime. For the exceptional one-prime case without a constraint one has $d<z_q<Z_q$.

The prime $q$ is included for all large $N$, since $y<q<z_q$ and there is no prime between $q$ and $z_q$. Thus
\[
 A_y(k)\,1_{\ell\nmid k\ \text{for }y\le\ell<z_q}
   =1_{P^-(k)>q}.
\]
This includes the exclusion $q\nmid k$. A term of the lower sieve need not vanish at a multiple of $q$, and it need not be nonnegative there. Only the pointwise ordering is used.

For $s=2.7$, $F_s=2e^\gamma/s$ and $sf_s=\int_2^s 2e^\gamma/(v-1)\,dv$. Here $\gamma$ is Euler's constant. The p. 313 errors are $o(1)$ relative to $V_q^*$ uniformly because the dimension constant is fixed and $\log Z_q\asymp L$. Averaging the pointwise brackets over a period gives $M_q^+\ge V_q^*>0$. Therefore
\[
 2M_q^--M_q^+\ge
 \big(F_s(2\log(1.7)-1)-o(1)\big)V_q^*,
 \qquad 2\log(1.7)-1=0.0612565\ldots>0 .
\]
Also $V_q^*/C_y=\prod_{\ell<z_q}(1-1/\ell)\asymp1/L$. These give the positive coefficient in (1) and the exact scale $L^{-2}$ after division by $C_y^2$.

## 2. Both single-coordinate replacements, including $q\mid d$

For any requested logarithmic saving truncate the first indicator $A_y(k)$ at degree $j=\lceil C\log L\rceil$ by inclusion-exclusion. A discrepancy implies at least $j$ distinct small prime divisors. Its probability for a uniform integer $1\le k<p$ is bounded up to an absolute constant by
\[
 \frac{(\sum_{\ell<y}1/\ell)^j}{j!}.
\]
This follows by counting multiples of squarefree products and using $\lfloor(p-1)/e\rfloor\le p/e$. The same bound up to a constant holds for the actual law by the atom bound. Since $\sum_{\ell<y}1/\ell=O(\log L)$, choosing $C$ large makes this smaller than any prescribed $L^{-V}$. Before truncation and afterwards the product with $T_q^\pm$ and either prime weight is $O(L\tau(k)^2)$. Cauchy and the eighth divisor moment therefore give any prescribed mean-square saving per label. Cauchy in the label sum costs at most $Q\sum|b_q|^2$ times that saving.

The two factors use disjoint prime sets, so each retained divisor has at most one decomposition and its coefficient is bounded by one. The level fits the initial long-graph range since
\[
 Q\max_q Z_q\,y^j\le N^{37/75+o(1)}<N^{1/2-1/200}.
\]
The gap between $37/75$ and $1/2-1/200$ is positive. The long-graph estimate permits arbitrary dependence of the fixed short-divisor coefficients on the label. A term with $q\mid d$ gives a modulus divisible by $q^2$ in the reflected progression. Neither the level bound nor maximal Bombieri–Vinogradov in the base estimate requires squarefree moduli, and $q\nmid N$. This checks the first substitution, including removal of the truncation. No moduli beyond exponent $1/2$ are needed.

For the second substitution, fix a major frequency denominator $r\le L^R$, a slope class $b\bmod r$ and a divisor $d$ from $T_q^\pm$. Now $r<y$, $(d,rP_y)=1$ and $(q,P_y)=1$. In particular these conditions hold when $q\mid d$. The two restrictions on $k$ determine one class modulo $dr$. For $\ell\mid r$ this class is either excluded identically by $\ell\mid b(N-qb)$ or passes identically. For $\ell<y$, $\ell\nmid r$, it excludes
\[
 \{0,Nq^{-1}\}\pmod\ell,
\]
one class if $\ell\mid N$, two otherwise. This follows since $\ell\nmid dr$, and it applies also to $\ell=2$, where $N$ is even and $q$ odd. Thus the main density including $C_y$ is independent of $d$ even though it depends on $q,b,r,N$. The product with one local factor per remaining prime follows by CRT.

For the alternating brackets take even $j'\asymp_{V,R}\log L$ with large fixed coefficient. Their density difference is at most $(\sum_{\ell<y}2/\ell)^{j'}/j'!$, and their total endpoint error is $O(C_y\sum_{e\le y^{j'}}2^{\omega(e)})=N^{o(1)}$. Since $p/d\gg N^{1-37/75}$ for $d<Z_q$, the latter fits $(p/d)L^{-V}$ even on a very short slope interval. This proves (3) of the rough-graph note, also with $d=1$. Subtracting $M_q^\pm$ times that case cancels the main term exactly by the definition of $M_q^\pm$. Summing the error over $d$ costs $O(L)$ in harmonic weight. The $r$ classes and partial summation against the residual major phase cost fixed powers of $L$, all absorbed before division by $p$.

The Fourier table for the second substitution has mean square $L^{O(1)}$ in each row by divisor moments. The minor-frequency argument of the base estimate uses only that bound, the geometry of the coefficient box and the support in the field representatives. The major-frequency estimate just proved is per row. The new main term is precisely
\[
 M_q^\pm A_y(k)P^\sharp(N-qk)
   =(M_q^\pm/C_y)P^\sharp(k)P^\sharp(N-qk).
\]
This proves (2) with outside weights fixed independently of the sampled coordinate.

## 3. Product inequality and local model size

For each coordinate write $R_i^-\le R_i\le R_i^+$, $R_i\ge0$, $R_i^+\ge0$. The exact difference between $R_1R_2$ and the three-term lower expression is
\[
 (R_1^+-R_1)(R_2^+-R_2)
 +(R_1-R_1^-)R_2^++(R_2-R_2^-)R_1^+.
\]
All terms are nonnegative, also at a label dividing either slope. For each of the three products telescope $R_1^{\pm}R_2^{\pm}-H_1^{\pm}H_2^{\pm}$ by changing one coordinate at a time, with the appropriate signs in each slot. Conditional on the entire other graph the outside coefficients, including $\log q$, are fixed for (2). Their expected squared norm is $O(Q L^{O(1)})$ from the atom and divisor bounds. Thus the three errors are simultaneously $O(Q L^{-10})$ outside probability $O_V(L^{-V})$ by choosing the saving in (2) first large enough. Using §1, the common model coefficient for each $q$ is
\[
 \frac{2M_q^-M_q^+-(M_q^+)^2}{C_y^2}\gg L^{-2}.
\]
This yields the asserted lower bound (4) for prime outputs with two true rough slopes. The signs of the separate lower weights never need to be prescribed.

For nondegenerate tuples let $\nu_\ell$ count forbidden unit labels. The two linear and two quadratic polynomials have at most six roots in total over a field. The small-prime model sum therefore uses a CRT product of $\nu_\ell$ classes at each retained squarefree modulus, at most $6^{\omega(e)}\le\tau(e)^3$. The real labels exceed $y$. The alternating brackets have arbitrary log accuracy by the same factorial estimate, and all retained $e\le y^{O_V(\log L)}<Q^{1/3}$. The weighted maximal prime progression estimate in [the base calculation §2](long-prime-graphs.md) at scale $2Q$ is uniform in these classes and pays the divisor weights. Endpoints and omitted primes $q\mid N$ cost $L^{O(1)}$, since $C_y\ll L^{1/10}$ and $N$ has $O(L)$ distinct prime factors. This gives (5) with arbitrary fixed log saving for each admissible tuple.

For the positive-probability lower bound on $\mathcal C$, choose $u$ avoiding $0,N$ at $2,3,5,7$, possible since $N$ is even. Impose the displayed congruences modulo 210 in the note. Their probability tends uniformly to $210^{-4}$ and at each of these primes label $1$ is allowed. In this conditional law all four integer intervals become independent progressions of step 210, of lengths $\gg N^{7/10}$. For $m\le y^2$ coprime to 210 their joint law differs from uniform residues modulo $m$ by $O(mN^{-7/10})$ in total variation, by counting each progression and telescoping. Excluding primes $11\le\ell<y$ where one linear polynomial is identically zero costs probability at most $2\sum_{n\ge11}n^{-2}+o(1)<1/4$. The quadratic polynomials cannot be identically zero without that same degeneracy.

For $\ell\nmid N$ use $X_\ell=4/\ell-\nu_\ell/(\ell-1)$ on all tuples before exclusion. Under uniform coefficients modulo $\ell$, a fixed unit label makes the two slope values independent uniform residues. The chance of no forbidden value among them is $(1-2/\ell)^2$. Hence $\mathbb E X_\ell=4/\ell^2$. Outside degeneracy $|X_\ell|\ll1/\ell$, and degeneracy has probability $\le2/\ell^2$ with $|X_\ell|\ll1$ there. Therefore $\mathbb E X_\ell^2\ll\ell^{-2}$. For distinct primes the ideal mixed moment factors by CRT. The joint law error summed over all pairs is $O(y^4N^{-7/10})=o(1)$. The conditional second moment of $\sum_{\ell\nmid N} X_\ell$ over this range is bounded independently of $N,Q$. Thus a fixed lower cutoff on that sum loses at most an additional $1/4$ probability, without assuming independence after excluding degeneracy.

For surviving tuples the local log contributions are $X_\ell+O(\ell^{-2})$ when $\ell\nmid N$. When $\ell\mid N$, at a unit label each reflected test is equivalent to the corresponding linear one. Thus $\nu_\ell\le2$ and
\[
 -4\log(1-1/\ell)+\log(1-\nu_\ell/(\ell-1))
 \ge 2\log((\ell-1)/(\ell-2))-O(\ell^{-2}).
\]
These expansions are uniform for $\ell\ge11$. The omitted large prime factors of $N$ give $O(L/y)$ in $\log D(N)$. The first four primes have a uniform positive lower factor and those dividing $N$ among them contribute only bounded factors to $D(N)$. Hence $\mathcal C\gg S^2$ on an event of absolute positive probability. Combining with (4) and (5) and dividing by at most $L^3$ per genuine triple gives at least $c_0 S^2Q/L^5$ labels with probability at least $\kappa>0$. The $Q L^{-10}$ and arbitrarily small log-power errors are absorbed since $S\gg1$.

## 4. Discarding small marks on either side

Here put $K=N/q$, twice the normalization $K_q$ of [joint §1](../slopes/joint.md). A squarefree slope $k$ with $P^-(k)>q$ lies in $[K/4,3K/4]$ and exceeds 1. Let $r$ be its largest prime factor and $d=k/r$. Then $U=K/d\ge r>N^{13/100}$ and $qd\le 3N/(4r)<N/4$ eventually. If $N-qdr$ is prime in $I$, it cannot be divisible by a prime factor of $qd$, so $(qd,N)=1$. In particular the unit restriction is automatic for the entire $k$, since $k<N/4$ as well.

For fixed admissible $d$, sieve $r(N-qd r)$ on $1\le r\le U$. There is one forbidden residue at $\ell\mid qdN$ and two elsewhere by $(qd,N)=1$. In particular there is just one at 2. An independent elementary upper sieve verification uses a Selberg square supported on squarefree $e\le Z=U^{1/12}$. With $g(\ell)$ the forbidden count divided by $\ell$, the diagonal denominator is $\sum_{e\le Z}^{\rm sf}\prod_{\ell\mid e}g(\ell)/(1-g(\ell))$. Restriction to products of primes $\ell\le Z^{1/C}$ retains at least half the Euler product by the expected-log argument, for fixed large $C$. This gives a lower bound $\gg\log^2 U\ \varphi(qdN)/(qdN)$. Inversion gives coefficients bounded by $e$ since $1/(1-g(\ell))\le\ell$. Total CRT rounding costs $O(Z^6)$ and the exceptions with a prime value $\le Z$ cost $O(Z)$ by injectivity of both linear forms. Consequently the count is
\[
 \ll \frac{qdN}{\varphi(qdN)}\frac{U}{\log^2 U}
 \ll \frac{S K}{d L^2}.
\]
Here $N/\varphi(N)\asymp S$, every prime of $qd$ exceeds or equals $N^{13/100}$, and $qd<N$. The possible squarefree $d$ satisfy $\sum_d 1/d\le\prod_{N^{13/100}\le\ell\le N}(1+1/\ell)=O(1)$. This verifies (6) uniformly.

For the exact mark on $qk$, every pair of factors has log-exponent sum at least $0.26>\rho$. Hence only the empty and singleton subsets survive before squaring, giving precisely $\Xi$ in the note. If $r<N^\rho$ then
\[
 \Xi=1-\omega(qk)+1/\rho+O(1/L).
\]
For fixed $0<a<1/100$ the distance of $1/\rho$ from the nearest integer is $4a/\rho>a$. This excludes $|\Xi|\le\xi$ for fixed $0<\xi<a$ and all sufficiently large $N$. If $r\ge N^\rho$ and only $q$ enters, $\Xi=t_q/\rho\ge0.52$. Equality at the cutoff of any factor contributes zero as required. Otherwise choose an entering $\ell\mid d$, put $d=\ell d'$, and hold $d',q$ fixed. On this part of the support $r$ contributes zero and $\Xi$ is an affine function of $t_\ell$ of slope $1/\rho$. Thus $|\Xi|\le\xi$ imposes an interval of length $2\rho\xi$ on $t_\ell\ge0.13$. Mertens bounds the corresponding reciprocal prime sum by $O(\xi+1/L)$ uniformly in its location. The reciprocal sum over $d'$ is bounded as for $d$. Multiple choices of the marked prime only enlarge this upper estimate. Applying (6) yields (7), with the constant independent of how small the fixed $\xi$ is.

There are $O(K/q)$ nonsquarefree rough slopes by the sum of reciprocal squares above $q$. The maximal atom bound is $O(1/K)$ in either coordinate, so at a fixed label the good-or-discarded prime and rough event on one side costs at most $O(S/L^2+1/Q)$ in probability. Its discarded part costs $O((\xi+o(1))S/L^2+1/Q)$. By independence of the two graphs at this label and summing over at most $O(Q/L)$ labels, the expected two-sided loss is
\[
 \ll (\xi+o(1))S^2Q/L^5.
\]
Coincidences cost at most $O(Q^2/(NL))=o(S^2Q/L^5)$ by the same atom bound. These are **unconditional** expectations in the coefficient boxes. Markov therefore costs less than $\kappa/2$ in probability at loss threshold $c_0 S^2Q/(2L^5)$ after fixing $\xi$ small enough and then $N$ large. Intersecting with the event in §3 retains a positive proportion. There is no conditioning of the independence estimate on success of the local product. Both retained marks equal $\Xi^2>\xi^2$ with $q$ the actual least prime of each squarefree complement. A common $c_a>0$ can be taken below both $\xi^2$ and $c_0/2$.

## 5. Original normalizers and precise scope

At the retained labels the prime outputs belong to $I$ and exceed the respective slopes. Thus both slopes lie in $\mathcal K_q$ and $w^*=w$. By [the marked definition](marked-prime-errors.md), $G_{qk}=w^*_{qk}(\Lambda(N-qk)-\Lambda_y^\sharp(N-qk))/S$. The prime term equals $L+O(1)$ and $\Lambda_y^\sharp\ll L^{1/10}$. Each entry is positive and $\gg_a L/S$. By [joint §2](../slopes/joint.md), $A_q\ll_a K_q/L$, $V_q\asymp K_q/S$, so $A_q/V_q=O_a(S/L)=o(1)$ and both centered marks are bounded below by a positive constant for large $N$.

Keep $B$ summed over the full C4 label range and $B_q=A_q+K_q/L^2$. The same bounds give $B\ll_a N/L$, $B_q\ll_a N/(QL)$, using the bounded prime harmonic sum over $[N^a,N^{1/2-a}]$. Thus every auxiliary prime $N/Q<p<2N/Q$ gives
\[
 \frac{p^2}{BB_q}\gg_a \frac{L^2}{Q},\qquad
 \sum_{\text{retained }q}\frac{p^2}{BB_q}G_{qk_q}G_{qj_q}
 \gg_a \frac{S^2Q}{L^5}\frac{L^2}Q\frac{L^2}{S^2}=\frac1L.
\]
Coincidences have already been removed. The retained set is defined independently of $p$. The probability and constants are uniform over the stated $Q$ range for each large even $N$. The coefficient box uses intervals with no wrap. The [full-intercept sampling result](../deep/short-list.md) uses a different law. Neither a transfer of its variance to this box nor any lower bound on the net signed sum is justified by counting this positive subset.
