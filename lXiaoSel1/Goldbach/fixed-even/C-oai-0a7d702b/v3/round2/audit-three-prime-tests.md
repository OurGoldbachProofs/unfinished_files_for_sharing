# Which of the two tests survives a reallocation

12 December 2026. Independent paper check by dioph, audit 62, assignment 3. All four frozen input hashes matched. The [reviewed paper](three-prime-tests.md) has SHA-256 75A2E7E9EB7C4CCC525182B4F054A8CD9128D171FE902308ED12FD396EF5D0C3. Scope is §§1, 2, 4. I use the [maximal progression theorem](three-prime-direct.md), SHA-256 38770694DD9A80DEC5DC7F43BCAD8425FAFFB8784EFFF8161283E8D126D0684C, as checked in [audit 61](audit-three-prime-direct.md), and the earlier [model mass](audit-switched-wall.md) and [capacity calculations](audit-variable-cap-realization.md). No new claim on the external papers of §3, no Lean execution.

**Verdict.** Both signs and additive scales, the stated exceptional-set bounds and the obstruction for the indicated grouping test pass. The positive change requires the original allocation. The negative change survives every admissible reallocation in [the stated template](variable-cap-wall.md), even with the larger ceiling $3.44$. One precision qualification is needed in §2. More than three powers of log in the relative error are sufficient. They are not necessary. An explicit coefficient at exactly three powers suffices as proved in §3 below.

## 1. Triple box and the two allocations

Use $N=2x$, $L=\log x$, $\Pi=x/(2L)$, $S=S(N)$, $I=(x/2,x]$, $J=[x,3x/2)$, $\nu=.14868$, $T=x^{.500001}$, $X_0=x/(2T)$. The model is $b_n$ and the comparison changes are $w_n^*=a_n^*-b_n$. For each modulus $q$ count all its multiples in $I$. Three disjoint prime intervals supply unique labels. In the open box, $x^{.50020}<q<x^{.50023}$. In the dyads, $2T<q\le16T$. Every prime of $q$ is below $T$. A compensator has one prime above $T$ and its remaining part below $X_0$, so none can be divisible by $q$. An erased triple would have to equal $q<x/2$. The remaining possible changes are nonnegative.

In the open box put $\sigma=1-\log_x q\in[.49977,.4998]$. For $n=qp_1p_2$ with distinct primes $p_i\ge x^{.21}$, their product is below $X_0$ and every cross exponent is at most $.49101$. In the dyads, $\sigma=.499999+O(1/L)$ and the largest cross exponent is at most $.491+O(1/L)$. The product inequality there follows from $q>2T$ even if $q/(2T)$ approaches one. All these products belong to the all-small-pair class $\mathcal F$. The model asymptotic with one final prime gives uniformly
\[
 \frac{\Pi}{q}\left(\frac12\int_{.21}^{\sigma-.21}
          \frac{dv}{v(\sigma-v)}+o(1)\right)
 =\frac{\Pi}{q}\left(\frac1\sigma\log\frac{\sigma-.21}{.21}+o(1)\right).
\]
The factorial is for the unordered pair. A repeated prime costs $O(L\sqrt{x/q})$, negligible even on the dyads. All fixed multipliers are units at the model sieve primes. The final prime scale exceeds $x^{.21}$, so the same maximal distribution and Bonferroni proof works above the original compensator level. No short interval of relative length comparable to $q/(2T)-1$ needs a prime number theorem.

The two specific choices have positive uniformly bounded-below increments on $\mathcal F$. Hence their total changes are $\gg\Pi\sum_q1/q$. Conversely all affected completions are covered by the same estimate at floor $\nu$ and bounded multiplier $2.44$. Any repeated or fixed-prime collisions can be discarded for an upper bound. This gives the matching order. The harmonic mass is a positive constant in the limit for the open box and $\asymp L^{-3}$ on the dyads. Removing primes dividing $N$ costs a power saving. The model main term for these prime products is $(1+o(1))x\sum_q1/q\,/(2S)$, so the relative change is of order $S/L$.

For the adaptive comparison of [the avoidance check §2](audit-avoid-triples.md), the change vanishes **pointwise** on both boxes. The construction protects all triples in $[T,x^{.502}]$ and $16T<x^{.502}$ eventually. Enlarging any of the three factor intervals to include all integers in the same range cannot restore the signal. A composite factor below $x^{2\nu}$ has a prime factor below $x^\nu$, where every modification vanishes. Thus §1 supplies no separation of that comparison by the indicated asymptotic test. This does not assert equality of the genuine prime sequence to the model.

## 2. Two unrestricted integer factors

Let $u\in(.225,.22501)$ and $v\in(.27520,.27521)$, $u=\log_x r$, $v=\log_x d$. Count all factorizations with $(rd,N)=1$. The same small-factor argument removes every term with a composite factor from the **difference**. On changed rows $r,d$ are primes uniquely identified by their disjoint intervals. Now $2T<q=rd<x^{.50022}$ eventually and $\sigma=1-u-v\in(.49978,.49980)$. No compensator can contribute. For every prime $m\in(x/(2q),x/q]$, all three primes of $q m$ are distinct, above $x^\nu$ and below $X_0$. The class $\mathcal C$ is fully erased, with mass
\[
 D_q=(1+o(1))\Pi/(q\sigma).
\]
The pair $rd$ is too large for $\mathcal F$. It must be the distinguished pair of any $\mathcal G$ completion, whose remaining triple contributes at most
\[
 \frac{\Pi}{q}\left(\frac{c F_3(\sigma)}6+o(1)\right),
 \qquad c=2.44\ \text{or }2.30.
\]
Here $F_3$ is the ordered convolution of three copies of $1_{v\ge\nu}/v$. Dropping the remaining cuts costs in the safe direction, and the six permutations apply only to the residual triple. This upper bound uses no hypothesis on the choice of individual increments except their ceiling. Since the residual triangle has area $(\sigma-3\nu)^2/2$, the positive fraction of $D_q$ is at most
\[
 c\,\frac{(1/2)(1/2-3\nu)^2}{12\nu^3}+o(1)
  \ <\ \begin{cases}
       .090067+o(1)&(c=2.44),\\
       .084900+o(1)&(c=2.30).
       \end{cases}
\]
Mertens on the two prime variables yields a total difference at most $-(.909+o(1))\Pi I_2$ in the first case, or $-(.91510+o(1))\Pi I_2$ in the second, where $I_2=\iint du\,dv/(uv(1-u-v))$ over the given box. The same signs and constants hold when one counts prime pairs only.

The one-sided avoidance of §1 does not require removing the positive completion here because its visible triple is below $X_0$. Even allowing that completion gives the bound above. Under the stronger pointwise protection of the symmetric interval $[x^{.495894},x^{.504106}]$ from [the additional calculation](audit-avoid-triples.md), the residual triple has exponent in $(.49978-O(1/L),.49980]$, within the protected band. Its increment vanishes identically. The coefficient of the negative change in units $\Pi I_2$ is then exactly $1+o(1)$ in magnitude.

## 3. Relative precision in the integer test

Define $R=\sum_{r,d}1/\varphi(rd)$ over the same coprime integer factorizations and put $\Delta_u=\Delta_v=.00001$. The model main term is $xR/(2S)$ with arbitrary inverse-log additive saving by [the model progression estimate §4](switched-wall.md), since all moduli are below $x^{.66}$ and multiplicities are at most $\tau(q)$. For actual prime log weights before division by $S$ the comparison main term is $xR/2$.

Write $\rho=\varphi(N)/N$. For any fixed $0<a<b$ and $e_0\ge1$, Möbius inversion on $N$ and the interval harmonic sum give
\[
 \sum_{\substack{x^a/e_0<j<x^b/e_0\\(j,N)=1}}\frac1j
     =\rho(b-a)L+O(\tau(N)e_0 x^{-a}).
\]
The error also holds for scaled endpoints below 1. Use $r/\varphi(r)=\sum_{e_0\mid r}\mu^2(e_0)/\varphi(e_0)$ and take $e_0\le x^b$ coprime to $N$. The error after summing is $O(\tau(N)L x^{-a})$. The main Euler product is at most
\[
 \prod_{\ell\nmid N}\left(1+\frac1{\ell(\ell-1)}\right)
 \le\exp\left(\sum_{k\ge3}\frac1{k(k-1)}\right)=e^{1/2}
\]
because $N$ is even. By $1/(rd)\le1/\varphi(rd)\le1/(\varphi(r)\varphi(d))$ it follows uniformly that
\[
 (1-o(1))\rho^2\Delta_u\Delta_v L^2
 \le R\le (e+o(1))\rho^2\Delta_u\Delta_v L^2.
\]
Here $\rho^{-1}\ll\log L$ and $S\asymp\rho^{-1}$ by the absolutely convergent correction to the Euler factors. Thus the relative loss has order $(S/L)^3$ in this coprime **integer** test. For a uniform numerical sufficient condition, use $S\ge1$, $\rho\le1/2$ and $I_2\ge\Delta_u\Delta_v/(.22501\cdot.27521\cdot.5)$. The relative loss is at least
\[
 \left(\frac{4(.909)}{e(.22501)(.27521)(.5)}-o(1)\right)L^{-3}
  >(43.2-o(1))L^{-3}.
\]
In particular, if $A_2(p)$ counts these integer factorizations with $rd\mid N-p$, a sufficient genuine-prime test would be
\[
 \sum_{p\in J,\ p\ {\rm prime}}A_2(p)\log p\ \ge\ (1-40/L^3)\,xR/2 .
\]
This is only a target for all even $N$. It demonstrates why a controlled coefficient at three logarithms suffices. An unspecified $O(L^{-3})$ relative error need not suffice, and a power saving beyond three logarithms is convenient.

## 4. Exceptional targets and a narrower negative test

For $N\in[2X,4X]$ the reflected range $J$ lies within $[X,3X]$. In the maximal theorem take $B=2$ to cover both integer masks, since a factorization into three integers is counted at most $\tau(q)^2$ times. The interval and coprimality may depend on $N$. For $Y=(2X)^{.50023}$ the maximum exception count for the two open boxes together is $O(X^{.00046}\log^C X)$, with exponent $.00044$ if only the two-factor open box is used. For $Y=16(2X)^{.500001}$ the count is $O(X^{.000002}\log^C X)$. The genuine error after division by $S$ is at most $X(\log X)^{-A}$ and the model has a similar arbitrary saving. Taking $A>4$ suffices for all the displayed absolute gaps including the positive dyadic test for the original choices. The exceptional set can depend on the requested savings. These conclusions do not address a specified target inside it.

The robust negative test also has a dyadic version at this smaller exceptional exponent. Take $r\in(x^{.225},2x^{.225}]$ and $d\in(2x^{.275001},4x^{.275001}]$. Then $2T<rd\le8T$, the small-factor argument still applies and $\sigma<1/2$ tends uniformly to $.499999$. The mass computations in §2 apply since $m\le x/q<X_0$ for the erased prime and the overcount for the positive triple needs no upper cutoff. The prime-pair harmonic mass is $\asymp L^{-2}$ by PNT. The negative difference has magnitude $\gg x/L^3$ uniformly over the template. It is therefore detected by the same maximal theorem outside $O(X^{.000002}\log^C X)$ targets, independently of the triple-box avoidance.

## 5. Seven factors and two indivisible modulus slots

The four strict inequalities of the reviewed §4 agree with [the earlier exponent check](audit-direct-factor.md). Write $\theta=u+v+w>1/2$ for the sum of modulus exponents, $p$ for the partial product exponent of the other variable. With $u=0$ the second and fourth inequalities require $v>2p+2\theta-1>2p$ and $v<2-2p-3\theta<.5-2p$, impossible if $p>1/8$.

For seven factors in the indicated neighborhood, a single factor has exponent below $.1486$ and above $1/8$, forcing this impossible choice. For two factors $p<.2972$ so at least two modulus primes are outside $u$. If $w>0$, then $2p+v+2w\ge2(2/7-.0016)+3(.1486)>1.014$. If $w=0$, then $p+\theta+4v>(2/7-.0016)+.5+8(.1486)>1.972$. For three factors $1-2p\le .147658<.1486$, forcing $v=w=0$ in the second inequality, impossible since $u=\theta>p$. At least four factors give $2p>1$. The margins tolerate the $O(1/L)$ change of logarithmic base.

For two indivisible factors the choice $(.2752,.225,0)$ has smallest slack above $.0105$ at $p=2/7$ and above $.0477$ at $p=1/3$. At $p=1/4$, $u=0$ is excluded, and the smaller exponent must be in $u$. The larger exceeds $.25$ and cannot be in $w$ by the second inequality. With the larger in $v$, $p+\theta+4v<57/32$ gives $v<.2578125$, so the smaller is above $.2421875$. For five equal factors the singleton choice $p=.2$ forces $u=0$ and the pair choice $p=.4$ forces $v=w=0$. Larger choices fail $2p<1$. This proves the stated conflict between four and five equal factors under the same grouping rule. It concerns exponents of indivisible factors, without excluding a different method or a weighted combination that handles surviving patterns.
