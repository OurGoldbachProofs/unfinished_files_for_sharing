# Removing the marked part of the actual Möbius boundary

12 December 2026. Paper reduction for the signed quantity [mu-window (1)](mu-window.md). Conditional on the Karalis–Cleveland preprint estimate specified below. This application does not require the signed-band extension in [the Hughes draft](hughes-reflected.md) or the latter's register proof. The complementary sum remains open.

## 1. Inputs and conclusion

Let $N$ be even, $x=N/2$, $L=\log N$. Use $x/2<n\le x$, $\nu=0.1515$, a fixed $0<\varepsilon<10^{-4}$, $z=x^{\nu-2\varepsilon}$, $D=x^{1/2-\varepsilon}$, $Y=x^{1/2-2\varepsilon}$, and the notation of [mu-window §1](mu-window.md), so
\[
             H(n)=\sum_{\substack{d\mid n,\ d\le D\\d_+\le Y}}\mu(d),
        \qquad w_n=\frac{P(N-n)-P^\sharp(N-n)}{S(N)} .
\]
Here $d_+$ is the full product of prime factors at least $z$, with multiplicity. The logarithm $L$ in this note is $\log N$, while the original model cutoff remains $y=\exp((\log x)^{1/10})$.

The nonclassical input is [Karalis–Cleveland K1, Zenodo 24832945, (2.2), Definition 2.1, (2.5), Corollary 2.8, pp. 9–12](https://zenodo.org/records/24832945/files/A-bilinear-estimate-at-a-Goldbach-target.pdf#page=12), local text, PDF SHA-256 239c85329ac78bcfa5f3a6d4a55d5a9af25226f7b955d850a01c048898ff6a8b. Its Hypothesis 1.1 requires a fixed zero-free half-plane $\Re s>\beta_0$ for all Dirichlet $L$-functions, $\beta_0<1$. We use the preprint's actual Corollary 2.8 as an input, with that hypothesis. This is not an independent verification of its proof. The extension to shorter products in [K2 Proposition 4.5, p. 23](https://zenodo.org/records/24866937/files/One-residue-class-for-almost-all-moduli.pdf#page=23) is unnecessary. The three-way decomposition and marked bands also occur in [Li–Liu–Luo–Song §3 and Appendix B](https://hexagonmath.org/pdf/2612.01196v1#page=3), where the reflected factors are Möbius and Liouville.

Fix $0<\theta<1/2$ and $A_*>0$. For sufficiently large **fixed** integers $K,B$ chosen as below use the consecutive bands
\[
 \lambda_i=2^i B\log L,\qquad
     \mathcal P_i=\{e^{\lambda_i}<p\le e^{2\lambda_i}:p\text{ prime},\ p\nmid N\},
 \quad i=0,\dots,J-1,
\]
where $J$ is maximal with $2^J B\log L\le L^\theta$. Write $\omega_i(n)=\#\{p\in\mathcal P_i:p\mid n\}$, and $b(n)=\#\{i:\omega_i(n)>0\}$. Let
\[
        \mathcal R=\{x/2<n\le x:b(n)<6K\},\qquad W=\exp(2^J B\log L).
\]
Thus $\exp(L^\theta/2)<W\le\exp(L^\theta)$, $W<z$ eventually. Then
\[
 \boxed{\begin{aligned}
  \sum_{x/2<n\le x,\ b(n)\ge6K}w_n H(n)&\ll_{\varepsilon,A_*,\theta} xL^{-A_*},\\
  \mathcal M_\varepsilon(N)
      &=\sum_{\substack{n\in\mathcal R\\P^-(n)<z}} w_nH(n)
                      +O_{\varepsilon,A_*,\theta}(xL^{-A_*}),\\
        \#\mathcal R &\ll x L^{-\theta}(\log L)^{6K+1}.
 \end{aligned}}                                                         \tag{1}
\]
The implied constants also depend on the fixed choices and the hypothesis. The second line is the same signed boundary because on $P^-(n)<z$ the least-prime pairing identity of [mu-window §3](mu-window.md) holds exactly. In the residual sum, up to an error of the same size, one can require that some prime factor of $n$ lies in $(W,z)$. Choosing $\theta$ arbitrarily close to $1/2$ bounds the number of remaining integers by $O_\delta(x L^{-1/2+\delta})$ for any fixed $\delta>0$, with different fixed parameters. This size alone does not bound their weighted signed contribution at scale $x/L$.

## 2. The input with all mark weights equal to one

Choose any $K$ bands with consecutive chosen indices differing by at least three, so their scales grow by factors of at least eight. Let $\mathcal A$ be the products of exactly one prime from each chosen band, and
\[
              F(t)=\sum_{\substack{a\in\mathcal A\\a\mid t}}\gamma(t/a),
                           \qquad |\gamma|\le1 .
\]
For every fixed $A'>0$ choose $K$ sufficiently large, then $B$ sufficiently large, so that uniformly on all subintervals $I\subset(x/2,x]$
\[
                            \sum_{n\in I} w_n F(n)\ll_{A'} xL^{-A'}.     \tag{2}
\]
The normalization $V^{-1}$ of K1 (2.5) is harmless as $V\asymp_K1$.

Here is the precise application. Use $\theta_2=\theta$, $\zeta=(1+\theta)/2$, $\iota=(1-2\theta)/4$, $\varrho=1/2$ in K1 (2.2), and the exclusion modulus $N^*=N$. Thus $\theta<\zeta<1$, $\theta+\iota<\varrho<1-\theta-\iota$, and the bands meet Definition 2.1 with any prescribed lower exponent once $B$ is large enough. Insert $Z=\exp(L^\zeta)$ in the sifted Vaughan identity on $u=N-n\in[N/2,3N/4)$. Restrict to $(n,N)=1$ through the cofactor since every mark is prime to $N$. The model cost of the restriction is $\ll xL^{O(1)}y^{-1/2}$, and since $a>1$ and $n/a$ is large, a prime $u$ never causes such an exclusion. Prime powers cost $x^{1/2+o(1)}$.

The Type II term has $u=mr$ with $m,r>x^{1/5}$, coefficients
\[
 \mu(m)R_Z(m)1_{(m,N)=1},\qquad
 \beta_r=R_Z(r)1_{(r,N)=1}\sum_{\ell\mid r,\ell>x^{1/5}}\Lambda(\ell).
\]
Here $R_Z$ is the indicator of no prime factor $\le Z$. The bound $|\beta_r|\le L$ holds. After dyadic localization apply K1 Corollary 2.8 directly with $\delta=1/6,\ \eta=1/4,\ C=2$, $N-I\subset[N/4,3N/4]$, and the prescribed $\gamma$ as $c$. No extra dependence on $a$ occurs. There are $O(L^2)$ boxes, so take the required saving in K1 larger than $A'+3$.

The Type I terms are the two sums written in [the Hughes draft §2.1](hughes-reflected.md) with the present $Z$ and $F$. That argument only uses [Hughes 2612.15815v1 Lemmas 21–23, pp. 19–21](https://arxiv.org/pdf/2612.15815v1#page=19) and classical estimates. In particular $a\ge L^B$, $a\le\exp(KL^\theta)$, $\sum_{a\in\mathcal A}1/a=O_K(1)$. After expanding the sieve divisors up to $x^{1/100}$ the moduli are at most $x^{0.41}$ and coprime to $N$. The conductor splitting formula there has error $\ll xL^{C_2}R_0^{-1/3}$ with $R_0\le L^{B/10}$. Choose $R_0=L^{3(A'+C_2+5)}$ and then $B$ large enough. The rough $d$ tail and the Rankin truncations now save $\exp(-c L^{1-\zeta})$ for some $c>0$. The ratio of the two resulting Euler products is $1+O(L/y)$ whenever nonzero. The switch from $p\le y$ to $p<y$ costs $\ll xL^{O(1)}y^{-1/2}$. This proves (2) under the stated input.

## 3. Pigeonholing the marks in each divisor

Integers with a repeated band prime cost at most $O(xL^{C_3-B/2})$ even with the divisor expansions used below. Indeed $\sum_{p>L^B}x/p^2\ll xL^{-B}$, $|w_n|\ll L$, and the expanded multiplicities below are bounded by a fixed power of $\tau(n)$ independent of $K$, since the marks are from disjoint bands. Use Cauchy and the usual fixed divisor moments. Increase $B$ after choosing all required savings.

For $b(n)\ge6K$ greedily select the first $2K$ occupied bands spaced by at least three indices. This is possible since each selection deletes at most three occupied indices. The choice depends only on the counts $\omega_i(n)$. Fix the resulting ordered index set $J_0$. Insert
\[
            1=\frac1{\prod_{i\in J_0}\omega_i(n)}
              \sum_{\substack{p_i\in\mathcal P_i,\ p_i\mid n\\i\in J_0}}1 .
\]
For each divisor $d$ in $H(n)$ partition the tuples according to the subset $I_0=\{i\in J_0:p_i\mid d\}$. If $|I_0|\ge K$ take $T_0$ to be its first $K$ indices and set $\delta_0=1$. Otherwise take the first $K$ indices of $J_0\setminus I_0$ and set $\delta_0=0$. In either case let
\[
              a=\prod_{i\in T_0}p_i,\qquad n=ah,\qquad d=a^{\delta_0}e.
\]
Off the discarded squares $a$ is coprime to $h$, $e\mid h$, $\mu(d)=(-1)^{K\delta_0}\mu(e)$ and $d_+=e_+$ since $a$ is entirely below $z$. The remaining mark choices are precisely primes from the other selected bands dividing $h$, with the prescribed inclusion or exclusion in $e$. Also $\omega_i(n)=\omega_i(h)+1_{i\in T_0}$. Hence the tests for the greedy set and $b(n)\ge6K$ and the reciprocal multiplicities are functions of $h$ alone.

More explicitly let $c(h,e)$ be the product of $(-1)^{K\delta_0}\mu(e)1_{e_+\le Y}$, the two pattern tests using the shifted counts of $h$, and the number of allowed remaining choices divided by the product of those shifted counts over $J_0$. Put it equal to zero on failure of the tests. The count of remaining choices is at most $\prod_{i\in J_0\setminus T_0}\omega_i(h)$, so $|c(h,e)|\le1$. For a fixed pattern the signed sum now has the form
\[
      \sum_{\substack{a\in\mathcal A\\x/2<ah\le x}}
           w_{ah}\sum_{e\mid h}c(h,e)\,1_{a^{\delta_0}e\le D}.          \tag{3}
\]
The outer sum includes all $h$. Remove the restriction excluding repeated band primes at the stated cost. Indeed for any $n$ the expanded sum of absolute coefficients in (3) is at most $\sum_{a\mid n}\tau(n/a)\le\tau(n)^2$. All patterns together contribute a multiplicity of at most $O_K((\log L)^{2K})$ in this bound. Below this and any other fixed power of $\log L$ can be absorbed in $L$ for sufficiently large $N$.

If $\delta_0=0$ the inner sum is already a cofactor weight. If $\delta_0=1$ subdivide $(x/2,x]$ into $O(L^{C_4})$ intervals of endpoint ratio at most $1+L^{-C_4}$. On an interval with left endpoint $t_0$ replace the threshold by $t_0e\le Dh$. This is a cofactor test and costs, over **all** intervals for this pattern,
\[
 \ll L\sum_{x/2<n\le x}\tau(n)^2
           1_{\exists d\mid n,\ D<d\le(1+L^{-C_4})D}
 \ll x L^{C_5}\big(L^{-C_4}+1/D\big)^{1/2}.                           \tag{4}
\]
The first inequality holds since $d=ae$ divides $n$ even after filling in the discarded squares. The second uses Cauchy and $\sum_{D<d\le(1+L^{-C_4})D}x/d\ll x(L^{-C_4}+1/D)$. Take $C_4$ large enough for a saving $L^{-A_*-3}$ in (4).

In both cases the resulting cofactor weight on each interval is bounded by $\tau(h)$. Truncate away $\tau(h)>L^{C_6}$ at total cost over the intervals
\[
           \ll L^{1-C_6}\sum_{a\in\mathcal A}\sum_{h\le x/a}\tau(h)^2
                       \ll_K x L^{4-C_6}.
\]
Take $C_6>A_*+8$. Divide the remaining weights by $L^{C_6}$ and apply (2) with $A'>A_*+C_4+C_6+5$. All needed exponents before choosing $K$ are absolute or depend only on the requested savings. Take $K$ large enough for (2), then $B$ large enough for that input and all discarded-square costs. There are at most $\binom J{2K}2^{2K}\ll_K(\log L)^{2K}$ patterns. Summing proves the first line of (1). No absolute bound on the true unmarked sign has entered.

## 4. The exceptional set and the surviving factor

For any choice of at most $6K-1$ retained bands, sieve out all primes in the remaining bands. Inclusion-exclusion through an even order $j\asymp C_7\log L$ gives an upper estimate equal to $x$ times the full survival product, with error $O(xL^{-3}+W^{O(j)})$. Indeed the prime harmonic sum is $O(\log L)$, giving an alternating-bracket gap bounded by $(e\,O(\log L)/j)^j$ with $C_7$ sufficiently large. All retained products are at most $W^j=x^{o(1)}$. By Mertens the full survival product is
\[
     \ll_K \frac{B\log L}{\log W}\ll_{K,B} L^{-\theta}\log L,
\]
since removing a band costs a bounded factor and $\sum_{p\mid N,\ p>L^B}1/p\ll L^{1-B}$. Sum over $O_K((\log L)^{6K})$ choices to obtain the last line of (1).

Finally the product of the prime factors of $n$ below $z$, including multiplicity, must be at least $x^\varepsilon$ for $H(n)\ne0$ on $P^-(n)<z$. Otherwise the complete small-divisor sum vanishes since $x^\varepsilon Y=D$. If no prime factor lies in $(W,z)$, the $W$-smooth part is thus at least $x^\varepsilon$. Rankin with exponent $1/\log W$ bounds the number by $\ll x L^{O(1)}\exp(-c_\varepsilon L^{1-\theta})$. With $|H(n)|\le\tau(n)$ and $|w_n|\ll L$ this is negligible. This proves the last support assertion.

For $A_*>2$ a putative miss still forces, under K1 and the estimates of [mu-window](mu-window.md), a positive multiple of $x/L$ in the residual signed sum. Both the exceptional-set bound and the surviving factor restriction are compatible with such a miss. In particular no estimate in this note covers the contribution with only a few prime factors of fixed positive exponent.
