# Review of the weighted two-slope addendum

12 December 2026. Audit 93, second assignment. All five fixed inputs matched. The paper under review is [pair-dispersion-weight](pair-dispersion-weight.md), SHA-256 e793932ee8a8f8f2378baa0c7167c7f7a284f4d7a8fe1d2cccca1c44bbc882e6. Its [script](pair-dispersion-weight.py) has SHA-256 c18b49c239cbcf6b7e602ef77c678e5cdba829fbc74df03e6f00bdaad538cc75.

**Verdict.** Equations (2) and (3) pass on the stated support, conditional on [the mixed-cusp bound (M)](mixed-cusp.md). I checked the application of that input, with the reported normalizations, and took its spectral theory as given. The Selberg result is for one fixed band $k\ge2$. The Jordan result allows every row in $0<u_r<\zeta$ but takes $N\to\infty$ at fixed sufficiently large $\sigma$. Both conclusions require the marked centered test in (1) and an opened first product. They supply no prime-pair estimate. Only the first side carries $\log v/S$. There is no claim here for a second logarithm applied to arbitrary marked tests in the Jordan assertion.

The dyadic implicit constants must be fixed. For enlarged constant-factor boxes replace $4P/Q$ in the difference cutoff by $C_*P/Q$ with a sufficiently large fixed $C_*$. This convention also applies to the smooth extensions. No power changes. In the grouped estimate the common prime array for each $b$ includes its support after zero extension. A slope-dependent restriction on that support within a box would need separate justification. The uniform bound on the number of boxes containing each tuple is needed in the full Jordan tail.

## 1. Actual row weights

With $\beta=\nu/2^{k+1}$ the exact [scale weight](scale-pairs.md) uses $R=x^{\beta/2}$ and
\[
 G(R)=\sum_{d\le R}\mu^2(d)/\varphi(d),\qquad
 W_k(r)=\left(\sum_{e\mid r,\ e\le R}\gamma_e\right)^2,\quad
 \gamma_e=\frac{\mu(e)e}{\varphi(e)G(R)}
       \sum_{d\le R/e,\ (d,e)=1}\frac{\mu^2(d)}{\varphi(d)} .
\]
Expanding $c_d(r)$ and writing its index as $e$ times an integer coprime to $e$ gives this identity directly, as in [ford-variance §2](ford-variance.md). For each squarefree $e$ and each contributing $d$, every $d e'$ with $e'\mid e$ enters $G(R)$, with no duplicates. Summing $1/\varphi(e')$ gives $e/\varphi(e)$, so $|\gamma_e|\le1$. The two divisors in the square have lcm $j\le R^2$, squarefree, with at most $3^{\omega(j)}$ ordered pairs per $j$. Hence the actual unsigned square has the required signed short-divisor expansion. For all three choices of $\nu$ and $k\ge2$,
\[
       \beta\le.0207875<.0208,\qquad 2\beta\le.041575<.0416.
\]
This leaves $\beta^{3/2}$ and the interval restriction outside the arithmetic expansion. The lower band endpoint is strictly positive for each fixed $k$.

For [the Jordan test](jordan-first-pairs.md) the identity is
\[
 J_\sigma(r)=\sum_{j\mid r}\mu(j)e^{-\sigma t(j)},\qquad t(j)=\log j/\log x .
\]
Use a fixed smooth cutoff equal to one up to $.0015$ and zero from $.003$. This gives the short expansion with coefficients of modulus at most one. It includes all prime powers in $r$ through their distinct prime divisors and imposes no roughness on $r$. The omitted part is treated in §5 below.

First impose $u_r\ge\eta>0$ fixed. For each slope pair, both membership conditions give intervals in $r=(N-v)/a$, hence in $v$. On their intersection $x/r\asymp B$, $m_r\gg B/L$ uniformly by the prime number theorem and $m_r$ has total variation $O(B)$ as a difference of monotone counting functions. Thus $1/m_r$ has variation plus supremum $O(L^2/B)$. After multiplication by the interval indicators, $\log v/S$ and either bounded monotone damping or $\beta^{3/2}$, this becomes $O(L^3/B)$. Extension at the integer values of $v$ to midpoint steps on the $\log(v/x)$ axis and smoothing on radius $c/x$ preserve those values for a sufficiently small absolute $c$. The derivative has $L^1$ norm $O(L^3/B)$ and the second derivative has $L^1$ norm $O(xL^3/B)$. The resulting Fourier coefficient envelope sums to $O(L^4/B)$ by the pointwise bounds $1,1/|h|,x/h^2$ in units of $L^3/B$. Each Fourier mode of $v=nm$ separates. At a common frequency its slope-dependent scalar can enter $\alpha_n$, preserving the common $\lambda_i$ in grouping. This supplies the claimed normalization even for the exact stepwise $m_r$.

## 2. Congruences, exclusions and the first square

At a fixed positive lower exponent, removing $a\mid N$ or $b\mid N$ loses $O_\eta(1)$ possible slopes per dyad. The row count per pair is $O(x/B)$, all divisor powers cost $x^{o(1)}$, and $1/m_r\ll L/B$. These exceptions therefore save a power after summing pairs. On the other rows a common prime of $nm$ and $N$ divides $r$ and is at least $x^{.04}$. A prime factor of $Ds$ equal to $b$ is impossible in a genuine incidence. A prime factor of $Ds$ dividing $A=N(b-a)$ in a genuine incidence divides $v$ by $bv-A=aw$ and $b\nmid A$. Its size is at least $x^{.04}$ and it fixes a residue of $r$ since $a\nmid A$. Each of these counts is bounded by $O(x/(a\ell)+1)$ per such prime $\ell$. The same applies to $D$ in the center. Excluded $s\mid abA$ in the center have total reciprocal weight $O(T^{-1}x^{o(1)})$. The incidence at $s=a$ imposes one residue of $r\bmod a$. The deletion $(j,ab)>1$ imposes $a\mid r$ or $b\mid r$. Finally $(j,N)=(j,D)=1$ follows from $j\mid r$, $(nm,N)=1$ and $D\mid w$. Every distinguished prime is larger than $j$. These costs remain power savings with the short arithmetic weight because its absolute divisor sum is $x^{o(1)}$.

Put $q'=aD$, $q=q'j$, $Q=x^{d-t}$ where $d=d_0+\ell$ for the $j\asymp x^\ell$ dyad. The two congruences for $v$ are $v\equiv N\bmod aj$ and $bv\equiv A\bmod q'i$ for the first distinguished prime $i$, dropping $i$ in the center. The overlap of moduli is exactly $a$ and the residues agree there. The resulting class is a unit at $q$ since the $j$ component uses $N$. In particular **$(A,j)=1$ is unnecessary**. At $i\mid n$ only the center can contribute. The cost for each $D,j,i$ is at most $O(i^{-1}(P/i+1)(M/Q+1))$, giving the relative $T^{-1}x^{o(1)}$ saving.

Cauchy over $D,j,m$ costs $QM/a$ up to divisor powers, or $BQM$ with the pairs grouped. The first-square targets are $MP^2/(aQ)$ and $BMP^2/Q$. The congruence at $q$ forces $n_1\equiv n_2\bmod q$ with $n_1,n_2,m$ units there. Even after enlargement $bnm-A\ne0$ since $b\nmid A$. This gives a divisor bound on the absolute inner sum. The repeated-$n$ cost is relatively $Q/P$ up to subpowers. Otherwise $f=(n_1-n_2)/q$ is nonzero of size at most $F\asymp P/Q<x^{.04}$. A common prime divisor of $n_1,n_2$ would divide $f$, a contradiction. Removing $b\mid f$ costs $x^{o(1)}/b$ relatively, by counting nonzero multiples of $bq$ of size $O(P)$ and $O(M/Q)$ possible $m$ per pair. For $i=s$ the two incidences would imply $s\mid f$, impossible. The three remaining products sum over $s$ to $O(M/(QT))$ per $q,n_1,n_2$, since $M\gg QT$ by a power. For $i\ne s$ the common period is $qis$ even if $is\mid D$. The four Poisson means cancel with signs $+,-,-,+$. The terms with at least one center have negligible nonzero modes by $M/(QT)\gg x^\epsilon$.

For the double incidence let $c=bn_1s$, $z=n_2-n_1s\bar s_b$. Then $z\equiv -qf\bmod b$ and $z\equiv n_2\bmod n_1s$, so $(z,c)=1$. Also $(i,c)=(j,c)=1$. Define
\[
 X\equiv A j f\,\overline{zi}\pmod c,\qquad
 X\equiv N\overline{Di}\pmod j,\qquad \mu=\frac{A+q'iX}{bn_1}.
\]
Multiplying the first congruence by $q'zi$ and adding $zA$ gives
\[
 z(A+q'iX)\equiv A n_1(1-s\bar s_b)\pmod{q'c}.
\]
The right side vanishes modulo $bn_1$, proving integrality even when $b^2\mid n_1$. Adding back the term with $n_1s\bar s_b$ proves $bn_2\mu\equiv A\bmod q's$. The $n_1$ congruence follows directly. Also $b(n_1\mu-N)=a(DiX-N)$ vanishes modulo $aj$, and $q\mid n_1-n_2$ transfers this to $n_2$. The residual rational phase is $X/(cj)$, yielding
\[
 e_{qis}(h\mu)=
 e_c(Ahf\overline{zi})\,e_j(hN\overline{cDi})\,
 e\left(\frac{Ah}{bqis n_1}\right).
\]
The last phase has uniformly bounded normalized derivatives after multiplication by the Schwartz factor because $A/(bMP)\ll1$ with the same property on $a/B,b/B$. Use the subpower Poisson threshold of [moving-dispersion (7)](moving-dispersion.md) with $H_0=QT^2/M$ and $H=H_0 x^{o(1)}$.

## 3. Detaching the added weight and checking (M)

The outer count in the second Cauchy step is $\ll P^2T x^{o(1)}/a$ for fixed slopes, and $\ll BP^2T x^{o(1)}$ grouped. For fixed $a$ the nonzero difference is divisible by $a$, and $f,D,j$ have only divisor multiplicity. In grouping $a$ itself divides the difference. The factor from first Poisson is $M/(QT^2)$, so the final square targets are $P^2T^3/a$ and $BP^2T^3$.

Only **after** this Cauchy step split the nonnegative sum by $j$ and $l=N\overline{cD}\bmod j$. For each split piece replace the inner $(h,i)$ array by its product with $e_j(hl\bar i)$. There is no additional $c$ dependence since $l$ is fixed and $i>j$ is prime. The equality defining $l$ and the dependence of $D$ on the remaining labels can now be discarded. Indeed $D=(n_1-n_2)/(ajf)$ was unique once the outer labels were fixed. This costs at most $\sum_{j\le x^\tau}j\ll x^{2\tau}$ on the last square. In grouping keep $b$ fixed and enlarge $g=b-a$ to nonzero integers $|g|\ll B$. The $i,s$ restrictions involving $g,a$ disappear since $T$ exceeds $B$ by a power. The lower independent limit on $u_r$ remains necessary at this stage.

Use $j_0=a$ fixed and $j_0=1$ grouped, distinguishing the old level from the new divisor $j$. Retain $(z,c)=1$ and $n_2\equiv n_1\bmod j_0$ with $(n_1,j_0)=1$. For $r_0=ii'$ and $\Delta=hi'-h'i$ the phase is $e_c(A f\Delta\overline{r_0 z})$. For $i=i'$ and $h\ne h'$ cancel $i$ and use $r_0=i,\Delta=h-h'$. At zero determinant, necessarily $i=i'$ and $h=h'$ since $H=o(T)$. This costs $B^\rho FH/T$ relatively before splitting, where $\rho=0$ fixed and $\rho=1$ grouped. For other terms Poisson in $n_2=z+n_1s\bar s_b$ gives the transform
\[
 \frac P{j_0c}\sum_k \widehat\Psi_2(kP/(j_0c))\,
   e_{j_0b}(k\bar s)\, S(A f\Delta\overline{j_0r_0},k;c).
\]
In fact the two CRT constants are $e_b(k\overline{j_0s})$ and $e_{j_0}(k\overline{bs})$. Their product is the displayed character. The unit sum uses the change $z=j_0 z'$ modulo $c$. At $k=0$ the Ramanujan bound and $\sum_{n_1\asymp P}(A f\Delta,bs n_1)\ll bsP\tau(|A f\Delta|)$ give relative $B^\rho FH^2/P$ before splitting.

For $k\ne0$ write $C=BPT$, $K_0=j_0BT$, $J=B^\rho$. The bound (M) applies for each fixed $b,r_0,s$ in the grouped case, and for each fixed $a,b,r_0,s$ otherwise. The spectral data are
\[
 \begin{array}{c|ccccc}
 &r_{\rm sp}&u_{\rm sp}&A_{\rm sp}&\text{first index}&\text{second index}\\
 \hline
 \text{fixed}&a r_0&bs&|N(b-a)|&|f\Delta|&|k|\\
 \text{grouped}&r_0&bs&N&|g f\Delta|&|k|
 \end{array}
\]
after separating signs. Both signs are covered by (M) using conjugation and inversion of the unit variable if needed. The level $D_{\rm sp}=r_{\rm sp}u_{\rm sp}$ is squarefree with $r_{\rm sp}>1$, and the multiplier is coprime to it by the prime exclusions. The $c$ range is precisely $bs\mid c$, $(c,r_{\rm sp})=1$ after the permitted enlargements. The $k$ character is independent of the running modulus. The $l$ twist belongs in the first array. The normalized weight $(C/c)\Psi_1(c/(bsP))\widehat\Psi_2(kP/(j_0c))$ with dyadic cutoffs has bounded derivatives through order 15 by Schwartz decay. No smoothness of either arithmetic array is used.

Let $i=0,1$ in the rest of this section index distinct and repeated distinguished primes. Define $V_i=JFH T^{1-i}$. At the two upper lengths the ratio $C^2r_{\rm sp}/(A_{\rm sp}V_i K_0)$ equals $B/|b-a|$ up to constants and subpowers for fixed slopes, and is comparable to one up to subpowers grouped. Thus $Y$ in (M) is at most a subpower for every retained dyad. For distinct primes, $\Delta$ determines $h,h'$ uniquely per ordered prime pair by reduction modulo each prime. In the repeated case the difference allows $O(H)$ choices. Counting $g,f$ as divisors gives the following bounds for the first arrays' summed squared norms at first dyad $V$,
\[
       T^3\min(JFH^2,V)x^{o(1)},\qquad T^2H^2\min(JFH,V)x^{o(1)}.
\]
After Cauchy over $r_0,s$ and summing the grouped bounds over $b$, the squared ratios excluding the three spectral factors are at most
\[
 B^{1-\rho}\frac{T^2 K}{P^2}\min(JFH^2,V),\qquad
 B^{1-\rho}\frac{H^2 K}{P^2 T}\min(JFH,V)
\]
up to subpowers. These reproduce [the corrected argument §5](pair-dispersion-corrected.md) with the new $d$ and the stated level. The enlarged weights cost an additional $x^{4\tau}$ on these squared ratios.

## 4. Independent exponent check

For a sharper cross-check use each dyad's actual exponent $\ell$ in the cost $x^{2\ell}$ from the split. Write
\[
 f_*=p-d+t,\quad h_*=p+d+t-1,\quad k_*=(2-\rho)u+t,\quad
 C_*=u+p+t,\quad r_i=(1-\rho)u+(2-i)t,\quad D_i=r_i+u+t.
\]
Here $C_*$ denotes a scale exponent. The two unsquared relative exponents are $\rho u+f_*+h_*-t+2\ell$ and $\rho u+f_*+2h_*-p+2\ell$. For the spectral terms put
\[
 v_i=\rho u+f_*+h_*+(1-i)t,\quad y_i=\rho u+f_*+(2-i)h_*,
 \quad A_*=1+(1-\rho)u.
\]
The power of $K$ increases even allowing the loss $7/32$ on its reciprocal, so put $\log_x K=k_*$ up to subpowers. For $\log_x V=v\le y_i$ growth of the minimum factor beats the possible reciprocal loss. For $y_i\le v\le v_i$ the remaining cost is convex in $v$ and in $\alpha=\log_x A_{\rm sp}\in[1,A_*]$ up to subpowers. Its maximum can therefore be bounded using just endpoints in both. This yields
\[
 \begin{aligned}
 E_i={}&(1-\rho)u+k_*-2p+y_i+4\ell+
 \begin{cases}2t&i=0,\\2h_*-t&i=1\end{cases}\\
 &+\max_{\alpha\in\{1,A_*\},\,v\in\{y_i,v_i\}}
 \left((\alpha/2-D_i)_++(v+k_*-D_i)_+
        +\tfrac7{32}(2C_*+r_i-\alpha-v-k_*)_+\right).
 \end{aligned}
\]
This is a maximum of convex piecewise affine functions of the five box variables $u,p,d_0,t,\ell$, with $d=d_0+\ell$. It is bounded by the maximum over corners. The endpoint $u=0$ is included only for this numerical majorization. The actual first-square estimates use $u_r\ge\eta>0$.

| Case | Zero determinant | Zero frequency | Distinct squared | Repeated squared |
|---|---:|---:|---:|---:|
| Grouped | $-11/2000$ | $-971/5000$ | $-2359/160000$ | $-1383/5000$ |
| Fixed | $-537/10000$ | $-1951/5000$ | $-7729/320000$ | $-4231/20000$ |

All are within the paper's conservative bounds. The difference exponents $f_*$ range over $[.0067,.0281]$ and $[.0065,.01015]$, respectively. Both have $0<h_*<t$, $M\gg QT$ by fixed powers, $P\gg B,T$ and $Q\gg B$. After the two Cauchy steps positive savings survive. The normalization envelope of §1 turns $xB$ in grouping into $x$ up to logarithms and turns $x/a$ summed over $O(B^2)$ fixed pairs into $O(x)$ up to logarithms. Fixed polylogarithmic box counts can be absorbed.

## 5. Jordan tail under the actual rough product condition

On the original rows $v,w\in[x,3x/2)$. If $v=nm$ contributes then $P^-(v)\ge x^{.04}$ and $\Omega(v)\le25$ for large $x$. The same upper count applies to the prime factors of $w$ of size at least $x^{.04}$, with multiplicity. Thus the number of factorizations and the number of marked divisors in the true incidence are bounded. In the center use the same bound on $D\mid w$ and
\[
 \sum_{c x^{.0799}\le s\le C x^{.0801},\,s\ {\rm prime}}1/s=O(1)
\]
by Mertens, with fixed $c,C$. Uniform bounded overlap of the original boxes allows these absolute bounds before any arithmetic expansion. For fixed first slope $a$ summing the second slope and dividing by $m_r$ then costs at most a constant, also when $m_r=1$.

Here is a direct check of the variant of [ford-compact (5)](ford-compact.md). Write $y=ar$, $R\ge1$, $V=x^{.01}$, $U=x^{.01/R}\ge2$, $e\le x^{.30}$. For $y=ej'$ ignore the sieve at primes dividing $e$. Else forbid $N-y\equiv0\bmod\ell$ up to $V$ and independently also forbid $y\equiv0\bmod\ell$ up to $U$ with probability $1-Rt(\ell)$. The actual condition $P^-(N-y)\ge x^{.04}$ implies the first avoidance. At 2 the forbidden classes coincide since $N$ is even. For any realization let $\rho_\ell$ be the number of forbidden classes, so $\rho_\ell<\ell$. The Selberg square of radius $x^{.07}$ has main factor $\ll\prod(1-\rho_\ell/\ell)$ since the full diagonal Euler mass has mean log divisor at most $2\sum_{\ell\le V}\log\ell/\ell\le.021L$. Markov retains a fixed fraction. For example, the usual Selberg coefficients of modulus at most one give a CRT error bounded by $\sum_{d,d'\le x^{.07}}2^{\omega([d,d'])}\ll x^{.28}$ even by $2^{\omega([d,d'])}\le dd'$. The looser $O(x^{.42})$ also suffices.

For the expectation over random choices the deterministic and random roots coincide at $\ell\mid N$. The cost there is at most $N/\varphi(N)\ll S$ relative to the two ordinary products. The cost at omitted primes of $e$ is at most $(e/\varphi(e))^2$. For distinct roots the random deletion contributes $\exp(O(\sum_{\ell\le U}Rt(\ell)/\ell))=O(1)$. Mertens and $\log V=.01L$ now yield
\[
 \frac L S\sum_{\substack{x/2<y\le x,\ e\mid y\\P^-(N-y)\ge x^{.04}}}
  \prod_{\substack{\ell\mid y,\ \ell\le U\\ \ell\nmid e}} Rt(\ell)
       \ll \frac{x}{e\log U}(e/\varphi(e))^2 .
\]
The CRT error times $L/S$ is negligible uniformly since $x/e\ge x^{.70}$. In this display and below $\ell$ in products denotes a prime.

For $0<u_r\le\eta<.01$, the first slope satisfies $a\le x^\eta$ and $1-e^{-\sigma u_r}\le\sigma\log(2a)/L$. Take $e=a$ and $R=1+\sigma$. Each small prime of $y$ except $a$ divides $r$, with Jordan factor at most $Rt(\ell)$. The normalized cost is
\[
 O\left(\sigma(1+\sigma)
        \sum_{a\le x^\eta,\ a\ {\rm prime}}\frac{\log(2a)}{aL}\right)
                 \ll \sigma(1+\sigma)(\eta+L^{-1}).
\]
Here $U\ge2$ eventually at each fixed $\sigma$. This step does not require a prime counting lower bound in very short rows.

For $u_r>\eta$ and Fourier parameter $\xi$ put $R=1+|\xi|$, $d_\ell=\min(2,Rt(\ell))$. Each $y$ occurs for at most $2/\eta$ first slopes, since $t(a)\ge\eta/2$ eventually. Omitting the possible factor at $a$ in the product over primes of $y$ costs at most another $2/\eta$. The frequency bound after summing $y$ is $O(\Pi R^{16})$ before these losses. Indeed primes above $V$ cost at most $2^{100}$. Among $m$ primes of $y$ in $(U,V]$ one can select at least $m/4$ with product at most $x^{.30}$ by greedy packing, since four completed groups with primes left would each exceed $x^{.29}$. Summing $15^{\omega(e)}$ over subsets of the selected group dominates $2^m$. Apply the displayed sieve estimate to all such squarefree middle-prime divisors $e$ and bound their total cost by
\[
 \prod_{U<\ell\le V}\left(1+\frac{15}{\ell(1-1/\ell)^2}\right)
                       \ll R^{15}.
\]
The last factor $R$ is from $1/\log U$. If $U<2$, then $R\gg L$ and the crude $O(L\sum_{y\le x}\tau(y))=O(xL^2)$ suffices.

For the omitted kernel $(1-\chi(t))e^{-\sigma t}$ on $[0,1]$ the smooth compact extension supported in $[.0015,2]$ gives Fourier bound
\[
 O((1+\sigma)^{20}e^{-.0015\sigma}(1+|\xi|)^{-20}).
\]
Möbius inversion yields the exact product over distinct primes of $r$ with factors $1-e^{i\xi t(\ell)}$ bounded by $d_\ell$. The integrable fourth power of reciprocal frequency left after multiplication gives normalized cost $O(\eta^{-2}(1+\sigma)^{20}e^{-.0015\sigma})$. Take $\eta=e^{-.0005\sigma}$ first, at fixed sufficiently large $\sigma$, then $N\to\infty$ through even integers. This proves the bound (3) with the stated uniform dependence. The power saving on the truncated part may deteriorate as $\eta$ tends to zero. This argument does not permit $\sigma$ to grow with $N$.

## 6. Finite checks and evidence

I read the supplied Python program before running it in the local v3 directory. It uses only standard-library integer arithmetic and rational comparisons. It checks the CRT via a second construction, and clears the phase denominator at $h=1$, which suffices for integral frequencies. The exact command was

~~~powershell
py -3 -X utf8 -B round2/pair-dispersion-weight.py
~~~

Exit code 0. The output was

~~~text
CRT [total, j>1, (j,b-a)>1, b|n, is|D, f<0, j=9 or 25]: [47541, 33136, 2265, 7117, 8874, 43955, 7396]
Selberg Fmin Fmax determinant k0 distinct^2 repeated^2
67/10000 281/10000 -11/2000 -173/1000 -1521/160000 -1381/5000
Jordan Fmin Fmax determinant k0 distinct^2 repeated^2
13/2000 203/20000 -537/10000 -1547/4000 -8031/640000 -55927/320000
~~~

I also used the following independent finite check locally through standard input with Python assertions enabled. It searches lifts of just the first residue, tests the other three conditions directly and uses the separated $l$ twist. It includes both signs of $A$, $b^2\mid n_1$, $a\mid D$, nonunit $A$ at $j$ and negative $f$. The numerical part evaluates the endpoint analysis of §4 directly from the three spectral factors. The final CRT counter counts rejected $b\mid f$ cases and is separate from the valid count.

~~~python
from math import gcd
from fractions import Fraction as Q
from itertools import product
N=26
cnt=[0]*10
for a,b in ((5,11),(11,5)):
 A=N*(b-a)
 for i,s in ((17,19),(19,17)):
  for D,j in product((1,a,i,s,i*s,a*i*s,i*i,s*s),(1,3,7,9)):
   q0=a*D
   q=q0*j
   for n,f in product(range(1,126),(-11,-5,-4,-3,-2,-1,1,2,3,4,5,11)):
    y=n-q*f
    if y<=0 or gcd(n,q*i*y)>1 or gcd(y,q*s)>1: continue
    c=b*n*s
    z=y-n*s*pow(s,-1,b)
    if f%b==0:
     assert z%b==0
     cnt[-1]+=1
     continue
    m0=A*pow(b*n,-1,q0*i)%(q0*i)
    sols=[m for m in range(m0,q*i*s,q0*i)
           if (b*y*m-A)%(q0*s)==0 and (N-n*m)%(a*j)==(N-y*m)%(a*j)==0]
    assert len(sols)==1
    m=sols[0]
    u=A*f*pow(z*i,-1,c)
    l=N*pow(c*D,-1,j)%j
    assert (b*n*m-q*i*u-q0*i*c*l*pow(i,-1,j)-A)%(b*n*q*i*s)==0
    for r,ok in enumerate((True,gcd(j,b-a)>1,n%b==0,n%(b*b)==0,y%b==0,
                            D%a==0,D%(i*s)==0,A<0,j==9)):
     cnt[r]+=ok
print("CRT",cnt)
for rho,U,pl,ph,dl,dh,tl,th,tau in (
 (1,41600,382900,383100,500100,500300,144900,145100,20800),
 (0,166300,429900,430100,500050,500300,79900,80100,3000)):
 values=[]
 for row in product((0,U),(pl,ph),(dl,dh),(tl,th),(0,tau)):
  u,p,d,t,j=(Q(x,10**6) for x in row)
  d+=j
  f=p-d+t
  h=p+d+t-1
  k=(2-rho)*u+t
  C=u+p+t
  assert 0<f<Q(1,25) and 0<h<t and t>j
  res=[rho*u+f+h-t+2*j,rho*u+f+2*h-p+2*j]
  for i in (0,1):
   r=(1-rho)*u+(2-i)*t
   lev=r+u+t
   V=rho*u+f+h+(1-i)*t
   Y=rho*u+f+(2-i)*h
   assert 0<Y<=V
   Amax=1+(1-rho)*u
   assert 2*C+r-Amax-V-k==0
   base=(1-rho)*u+k-2*p+((2*t) if i==0 else 2*h-t)+Y+4*j
   res.append(base+max(max(0,A/2-lev)+max(0,v+k-lev)+
                      Q(7,32)*max(0,2*C+r-A-v-k)
                      for A in (Q(1),Amax) for v in (Y,V)))
  values.append(res)
 print("grouped" if rho else "fixed",*[str(max(s)) for s in zip(*values)])
~~~

Exit code 0. The output was

~~~text
CRT [39260, 16897, 5894, 1511, 5767, 9564, 9228, 20283, 8238, 8401]
grouped -11/2000 -971/5000 -2359/160000 -1383/5000
fixed -537/10000 -1951/5000 -7729/320000 -4231/20000
~~~

Finite tests do not establish asymptotic cancellation. The analytic argument depends on the cited (M), and the use of the centered test remains essential. A prime $v$ cannot have the factorization in either window, since both $P$ and $M$ grow by fixed powers. Further arithmetic input would have to bridge both that first support and the second conditional divisor test.

### Additional local source digests

* [Corrected two-slope calculation](pair-dispersion-corrected.md) f2539cf7d1a8ace0c776acc7e1ae408a918e0c144a1fb822daed95586bde3c52.
* [Mixed-cusp input](mixed-cusp.md) 0dbd966458074b6846d7a8f8ce51459a6ec9d68a81fb83f2a9de2831f5090ccc.
* [Poisson truncation](moving-dispersion.md) 7dfd4ddf3dd4ce40dcf429edc5499e1d05ef18a43b2a5d24c1c9c6bdc4282089.
* [Scale weights](scale-pairs.md) 56130c0ef720857c50f359582958a8270e63aa1b4e3d6c35b768b3bb9ef2efec.
* [Selberg expansion](ford-variance.md) 67d063402120af9d831135f142aae859fa7d956054c698643aa37bd58ba1a170.
* [Jordan test](jordan-first-pairs.md) 63d09da016be34ff5138d7aba15779108c8cfb5e720c260d1caae9a6cf187d08.
* [Compact sieve](ford-compact.md) b596d0d1150100f3535f2636519dd2c7825598b0cecf30e4ac6c91cf79376b70.
