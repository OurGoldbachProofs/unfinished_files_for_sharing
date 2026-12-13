# A maximal prime-progression bound outside a set of targets

12 December 2026, spectral, batch 30, third assignment. All seven batch input digests matched. The result below concerns genuine primes and does not use K5, a zero-free hypothesis or a model sequence. It permits arbitrary sets of moduli depending on the target, including products of three primes. A specified even integer may still be exceptional.

## 1. Statement

Let $X$ be large, $L=\log X$, $0<\kappa<1/2$, $1\le Y\le X^{1-\kappa}$, and fix $A>0$, $B\ge0$. Write
\[
 \theta(I;q,a)=\sum_{\substack{p\in I\ {\rm prime}\\p\equiv a\bmod q}}\log p,
 \qquad
 E(q,a)=\sup_{I\subseteq[X,3X]}
      \left|\theta(I;q,a)-\frac{|I|}{\varphi(q)}\right|
\]
for subintervals, with $|I|$ real length. Except for at most
\[
              O_{\kappa,A,B}\!\left((1+Y^2/X)L^{C_{\kappa,A,B}}\right)             \tag{1}
\]
integers $N\in[2X,4X]$, one has
\[
 \boxed{\displaystyle
 \sum_{\substack{q\le Y\\(q,N)=1}}\tau(q)^B E(q,N) \le X L^{-A}.}                  \tag{2}
\]
The constant in the polylogarithm may depend on the requested savings. The exceptional set depends on $X,Y,\kappa,A,B$. For each good $N$ the conclusion holds simultaneously for all restrictions of the modulus sum and arbitrary signs, with even the intervals selectable separately. In the application $x=N/2$, $[x,3x/2)\subseteq[X,3X]$. The theorem applies also to every integer target without the parity restriction.

I use the maximal Bombieri–Vinogradov theorem and the multiplicative large sieve in [Sedunova, *A logarithmic improvement in the Bombieri–Vinogradov theorem*, Theorem 1.1 p. 636 and (1.2) p. 640](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.1098.pdf#page=3), local source lines 66–81, 396–418. PDF SHA-256 45f6fe6061be96d5c375f1061876b425ad8315ba24b8578874d76b2f6a9f8722. The use of the first theorem permits ineffective constants.

## 2. Reducing to primitive characters

First take $B=0$. For any reduced $a\bmod d$, define $P_1(I,a)=\theta(I;1,a)-|I|$ and for $d>1$ put
\[
 P_d(I,a)=\frac1{\varphi(d)}\sum_{\chi\bmod d}^{*}
      \overline{\chi(a)}\,T_I(\chi),\qquad T_I(\chi)=\sum_{p\in I}\chi(p)\log p.
\]
The star means primitive. Since $p\ge X>Y$, inducing a character changes none of the prime terms. The unique primitive inducing character and orthogonality give
\[
 \theta(I;q,a)-|I|/\varphi(q)
       =\sum_{d\mid q}\frac{\varphi(d)}{\varphi(q)}P_d(I,a).
\]
Consequently the left side of (2) with $B=0$ is at most
\[
                 O(L)\sum_{\substack{d\le Y\\(d,N)=1}}\sup_I |P_d(I,N)|.         \tag{3}
\]
Indeed $\varphi(d)/\varphi(dh)\le1/\varphi(h)$ and $\sum_{h\le Y}1/\varphi(h)\ll L$, the latter by $h/\varphi(h)=\sum_{e\mid h}\mu^2(e)/\varphi(e)$ and the convergent product $\prod_p(1+1/(p(p-1)))$.

For any fixed $C>0$ take $D_0=X^{1/2}L^{-K}$ with $K=K(C)$ sufficiently large. Möbius inversion of the last character identity gives
\[
 \sum_{d\le D_0}\max_{(a,d)=1}\sup_I|P_d(I,a)|
 \le\sum_{d\le D_0}\sum_{e\mid d}\frac{\varphi(e)}{\varphi(d)}
                   \max_{(b,e)=1} E(e,b)
 \ll_C XL^{-C}.
\]
Here and below the conductor cutoff may be further restricted to $Y$. Apply maximal Bombieri–Vinogradov at $3X$ with an extra logarithm for the $d/e$ sum. Two initial segments suffice for every interval, using limits at open endpoints. Replacing the von Mangoldt sum by the prime sum costs $O(\sqrt X L^2)$ per modulus before summation, absorbed by the choice of $K$. No averaging over $N$ is used in this step.

## 3. An arbitrary set of bad targets

Take a conductor block $D<d\le2D$, truncated at $Y$ if needed, with $D\ge D_0$. For a set $\mathcal E\subset[2X,4X]\cap\mathbb Z$ of size $H$ write
\[
 \Sigma=\sum_{N\in\mathcal E}
      \sum_{\substack{D<d\le\min(2D,Y)\\(d,N)=1}}\sup_I |P_d(I,N)|.
\]
Choose a maximizing interval and a unit phase for each $(N,d)$ so the resulting summand is real and nonnegative. There are finitely many possible subsets of primes, and the primitive sums for $d>1$ have no length term. Embed the integer range in a binary partition of a consecutive interval of length a power of two $O(X)$, padding by zeros. Each chosen interval of integers is a disjoint union of at most two blocks at each of $O(L)$ scales. At one scale let $b$ range over its disjoint blocks and $c_{N,d,b}$ denote the chosen phase on the blocks used, zero elsewhere and zero for nonunits. Thus $\sum_b |c_{N,d,b}|^2\le2$.

By Cauchy, the absolute contribution at that scale is at most the product of the square roots of
\[
 \begin{aligned}
 U &=\sum_b\sum_{d\sim D}\sum_{\chi\bmod d}^*|T_b(\chi)|^2,\\
 V &=\sum_b\sum_{d\sim D}\frac1{\varphi(d)^2}
       \sum_{\chi\bmod d}^*
        \left|\sum_{N\in\mathcal E}c_{N,d,b}\overline{\chi(N)}\right|^2.
 \end{aligned}
\]
The multiplicative large sieve at $2D$, dropping its weight $d/\varphi(d)\ge1$, gives
\[
 U\ll (X+D^2) X L^2 .
\]
The prime arrays of the blocks are disjoint at this scale. In $V$ enlarge the squared-character sum to all characters. Orthogonality, then $\sum_b|c_{N,d,b}c_{N',d,b}|\le2$, give
\[
 V\le 2\sum_{d\sim D}\frac1{\varphi(d)}
       \sum_{N,N'\in\mathcal E}1_{d\mid N-N'}
 \ll HL+H^2 D^{-1}X^{o(1)}.
\]
Indeed, a nonzero difference has at most $\tau(|N-N'|)=X^{o(1)}$ positive divisors and $1/\varphi(d)\le \tau(d)/d$. The diagonal only needs the reciprocal totient sum above. In particular the argument does not require a common choice of signs for different $N$ or different $d$.

After summing the scales,
\[
       \Sigma^2\ll X(X+D^2)L^5\left(H+H^2 D^{-1}X^{o(1)}\right).                  \tag{4}
\]
Take $\mathcal E$ to be all integers for which the inner sum defining $\Sigma$ exceeds $XL^{-C}$. If $H>0$, use $\Sigma\ge HXL^{-C}$. The relative cost of the term quadratic in $H$ is
\[
             \ll L^{2C+5} X^{o(1)}(1/D+D/X)=o(1),
\]
uniformly from $D_0$ through $Y$, since $\kappa$ is fixed. Absorbing it proves
\[
               H\ll (1+D^2/X)L^{2C+5}.
\]
Taking a union over the $O(L)$ conductor blocks and using (3) with $C>A+3$ proves the assertion for $B=0$.

For $B>0$ the trivial bound $E(q,N)\ll XL\tau(q)/q$ holds since $q\le X$ and $\varphi(q)^{-1}\le\tau(q)/q$. Thus $\sum_{q\le Y,(q,N)=1}\tau(q)^{2B}E(q,N)\ll X L^{O_B(1)}$. For an integer $j\ge 2B+1$, $\tau(n)^j\le\tau_{2^j}(n)$ follows prime-power by prime-power by assigning each exponent position its subset of the $j$ divisors. The harmonic sum of the latter function is at most $(1+\log Y)^{2^j}$. Apply Cauchy with measure $E(q,N)$ and increase the saving requested for $B=0$. This proves (1)–(2).

## 4. Numerical range for the direct test

For the three-prime box $[.149,.14901]\times[.150,.15001]\times[.20120,.20121]$ in base $x=N/2$, take $Y=(2X)^{.50023}$. The exceptional bound is $O_A(X^{.00046}L^{C_A})$. The factors are uniquely identifiable from their disjoint intervals. This conclusion has an absolute discrepancy and arbitrary fixed logarithmic savings on the complement of this set.

For the comparison with threshold $T=x^{.500001}$, take prime dyads $r\in(x^{.149},2x^{.149}]$, $s\in(x^{.150},2x^{.150}]$, $t\in(2x^{.201001},4x^{.201001}]$. Then $2T<rst\le16T$. The exceptional bound at $Y=16(2X)^{.500001}$ is $O_A(X^{.000002}L^{C_A})$. The reciprocal mass of the dyadic products prime to $N$ is of order $L^{-3}$ by the prime number theorem, since the omitted primes dividing $N$ have negligible reciprocal mass. The theorem still saves any fixed log power on this thinner collection.

For each fixed $\eta>0$, every subinterval of $[2X,4X]$ with length at least $X^{.000002+\eta}$ therefore contains good even targets for the latter test when such an interval exists and $X$ is sufficiently large. This says nothing about whether any prescribed target belongs to the exceptional set. In particular it cannot rule out a Goldbach miss or replace an all-target theorem.
