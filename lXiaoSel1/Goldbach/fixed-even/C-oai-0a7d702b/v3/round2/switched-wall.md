# A comparison surviving a 3.44 cap and prescribed-factor distribution tests

12 December 2026. Batch 27. This is a construction of artificial weights. It distinguishes the direct divisor information in [Karalis–Cleveland, Definition 5.1 and Proposition 5.2](https://zenodo.org/records/24956994/files/A-prime-plus-a-product-of-two-or-three-large-primes.pdf#page=12) from the information acquired by switching to a different sequence. The latter is represented here **only by a numerical upper envelope** on rough factor regions. This note does not purport to simulate primality, every use of Proposition 5.3, or all congruences available to a genuine prime sequence. No GRH or K5 theorem is needed to construct the comparison.

## 1. Statement

Use the normalization of [the first comparison](prime-free-wall.md), its [paper audit](audit-prime-free-wall.md) and [numerical audit](audit-prime-free-numeric.md). For each sufficiently large even $N$, put
\[
 x=N/2,\quad L=\log x,\quad \nu=.14868,\quad
 \delta=.000001,\quad T=x^{1/2+\delta},\quad y=\exp(L^{1/10}),
 \qquad b_n=\frac{C_y}{S(N)}1_{(N-n,\prod_{p<y}p)=1}
 \quad(x/2<n\le x).
\]
There is a nonnegative weight $a_n^*$ with these simultaneous properties:

* $a_p^*=0$ for primes $p$, and $a_n^*\le 3.44 b_n$ everywhere. In particular every nonnegative fixed rough five-factor test satisfies the switched upper envelope $3.443$ of [the proposed K5 application](../scout/k5-window.md), by the model mass calculation there.
* Put $w_n^*=a_n^*-b_n$. It vanishes on every multiple of an integer $m$ with $2\le m\le x^\nu$. Thus **all** the homogeneous bilinear tests on this range agree, even with arbitrary coefficients.
* For every $d\le T$ the sum of $w_n^*$ over multiples of $d$ vanishes exactly. For any fixed $A,B>0$ the construction can be made to satisfy
\[
 \sum_{d\le T}\tau(d)^B\max_I
       \left|\sum_{n\in I,\ d\mid n}w_n^*\right|\ll_{A,B}xL^{-A},            \tag{1}
\]
where $I$ is any subinterval. One family suffices for all fixed powers.
* For the same family, any $R\ge 1/2$ and $D\ge1$ such that
\[
                       2R\le T,\qquad 2 R D \le T x^\nu,                \tag{2}
\]
and any well-factorable $\lambda$ of level $D$ as in K5, the terms
\[
                     \lambda(d)\sum_{rd\mid n}w_n^*
                 \quad(R\le r\le2R,\ d\le D)                         \tag{3}
\]
are zero individually on the full interval. Arbitrary subintervals, even different for every $r,d$, give arbitrary fixed logarithmic savings after summing absolute values in (3). This includes restrictions to divisors of a chosen integer. It holds in particular at the prescribed-factor levels $R\le X^{25/128}$, $D=X^{1/2-\eta}R^{-1/2}$ with fixed $\eta>0$, $X\asymp x$, in the direct reflected divisor test. These levels reach only $RD\ll x^{.597657}$, whereas (2) allows $2RD\le x^{.648681}$.

A proof of positivity from only the listed controls with short side up to $x^{.14868}$ is consequently impossible. This is not an optimality claim. The provisional positive criterion at $x^{.1498}$ requires a bigger short side. Neither observation supplies genuine cancellation on the missing range.

## 2. Moving the half-level boundary

Take each cell of [the first comparison, §2](prime-free-wall.md) and keep its notation, with all changed factors strictly above $x^\nu$. Change the upper cutoff on each singleton in $\mathcal C$ and each pair in $\mathcal F$ to
\[
                           X_0=x^{1/2-\delta}/2.
\]
Every complementary pair in $\mathcal C$ and complementary triple in $\mathcal F$ now exceeds $T$ since $n>x/2$. For each compensator $dq$ the residual prime $q$ exceeds $T$ as well. The only visible divisors on the changed support are still the empty product, the singletons, and exactly the pairs specified in the original construction. None of the other terms change. In particular (with $M$ denoting the cell mass under $b$)
\[
 t=\frac{M(\mathcal P)-2M(\mathcal C)}{6M(\mathcal F)}
\]
still makes the empty marginal cancel after removing $\mathcal P,\mathcal C$, adding $t$ times the mass of $\mathcal F$, erasing $tM_{pq}(\mathcal F)$ from each pair compensator, and adding $M_p(\mathcal C)+3tM_p(\mathcal F)$ to each singleton compensator. Changes on each class are proportional to $b$. The earlier uniform prime-product mass estimates used only a fixed positive exponent floor, at most five factors and finitely many hyperplane cuts, and hold unchanged at the present parameters.

Write $B=1-2V_3(\max v_i<1/2)$, $U=V_5(\max(v_i+v_j)<1/2)$ using projected simplex measure $dv_1\cdots dv_{k-1}/(k!\prod_i v_i)$ at this **new floor**. Let $B',U'$ use $1/2-\delta$ in place of $1/2$. Then
\[
 \begin{split}
 B\le B'&\le B+\delta(1/2+\delta-2\nu)/\nu^3,\\
 U'\ &\ge U-\frac{10\delta(1/2-2\nu)(1/2+\delta-3\nu)^2}{240\nu^5}.
 \end{split}
\]
Indeed for a specified singleton in the lost strip, the second coordinate ranges over length at most $1/2+\delta-2\nu$. There are three choices and the volume is multiplied by two. For a specified pair use its sum, its first coordinate, and two free coordinates from the residual triple. The Jacobian has absolute value one. Their respective lengths or areas are at most $\delta$, $1/2-2\nu$, $(1/2+\delta-3\nu)^2/2$. Take a union bound over ten pairs.

The [integer certificate](switched-wall-certificate.py) applies the original star bounds at $\delta=0$ and then the last two inequalities. The no-triangle test used there needs only $2\nu>1/4$. The computed outward inequalities are
\[
 B>.05600534,\quad B'<.05614753,\quad U'>.0038358335,\qquad
 \frac{B'}{6U'}<2.439606.
\]
The singleton and pair cost bounds use monotonicity of $sF_j(s)$ from the first comparison. Writing $t_0=B'/(6U')$ they satisfy
\[
 (1-2\nu)t_0F_3(1-2\nu)/6<.809,\qquad
 (1-\nu)\left(F_2(1-\nu)/2+3t_0F_4(1-\nu)/24\right)<1.949 .
\]
Thus the first removal is feasible and both kinds of addition stay below the stated cap with strict slack for the uniform $o(1)$ errors. For (1) divide the half-interval into $\lceil L^J\rceil$ cells. The two boundary cells cost at most $O(L(x L^{-J}/d+1))$ for each $d$. Use the usual divisor-power mean bounds and choose $J$ sufficiently large, then take a slow diagonal as in the previous paper. The power gap in $T=o(x)$ absorbs the additive terms.

## 3. Why well-factorability alone misses the modification

If $rd$ has a prime factor $\le x^\nu$, all changed terms vanish pointwise. Otherwise, if $D<x^\nu$, the only relevant $d$ is 1. If $D\ge x^\nu$, split
\[
                            D_1=x^\nu,\qquad D_2=D/x^\nu .
\]
Write $\lambda=\lambda_1*\lambda_2$ using this split. Since $d$ has no prime factor at most $D_1$, the only possible term has the first divisor equal to 1. Thus $\lambda(d)\ne0$ forces $d\le D_2$. In both cases (2) gives $rd\le T$. This proves (3). For subintervals use $|\lambda|\le1$ from the trivial split, at most $\tau(h)$ decompositions of $h=rd$, and (1). The argument extends to $k$-fold well-factorable weights by assigning $k-1$ consecutive factors the limit $x^\nu$ when possible, or factoring the entire level into $k-1$ such limits otherwise.

This is a support phenomenon. It applies to the difference from the model for the **same** reflected residue $N\bmod rd$, never to an arbitrary congruence of the changed sequence or to the full switched distribution on the different variable $N-pv$.

## 4. Direct comparison to the coprime progression main term

For $(h,N)=1$ and $h\le x^{.66}$, the model obeys, uniformly in $I$,
\[
 \sum_{n\in I,\ h\mid n} b_n
 =\frac{|I|}{h S(N)}\prod_{p\mid h,\ p<y}(1-1/p)^{-1}
 +O_C\left(\frac{x}{hL^C}+x^{o(1)}\right).
\]
Here $|I|$ is interval length. Use Bonferroni brackets of adjacent orders near $(\log L)^2$ for $N-hm$ on $m\in I/h$ at primes $p<y$ not dividing $h$. Each product modulus costs at most 1 counting error, and even the largest product is $y^{O((\log L)^2)}=x^{o(1)}$. The tail is bounded by the exponential series with sum of prime reciprocals $O(\log L)$, giving the claimed accuracy for any $C$. The omitted Euler factors above $y$ are $1+O(L/y)$ in relative product. Summing absolute errors with any fixed divisor power therefore gives $O_A(xL^{-A})$ relative to the main term $|I|/(\varphi(h)S(N))$. In the sense of this log-weighted local progression analogue the direct congruence tests in §1 also hold with the coprime main term. This does not assert a single global distribution statement for all shifts.

One can perform the separate log-height thinning of the previous comparison as well. For all $h\le x^{.66}$, the centered interval bound $O(L^2\sqrt{x/h})$ summed with fixed divisor powers is $O(x^{.83} L^{O(1)})$. In applying this to (3), retain all terms for the random fluctuations, including those with small factors. The short bilinear tests and fixed rough-region estimates survive as in §6 of the previous paper. Thinning gives neither exact equalities nor pointwise domination. The deterministic version above needs no thinning.
