# Actual row weights in the corrected two-slope calculation

12 December 2026, spectral. Addendum to [the corrected proof](pair-dispersion-corrected.md), SHA-256 f2539cf7d1a8ace0c776acc7e1ae408a918e0c144a1fb822daed95586bde3c52. Same [mixed-cusp input (M)](mixed-cusp.md). The historical [failed proof](pair-dispersion.md) is unchanged. The supported statistic has **one opened product against one centered large-divisor test**. There is no conclusion here for two prime indicators.

## 1. Row statistic and windows

Let $N=2x$, $L=\log x$, $\Pi=x/(2L)$ and use the singular series $S$ of [the pair experiment](scale-pairs.md). To avoid confusion write $u_r=\log_x(x/r)$ and $u=\log_x B$ for the dyadic prime slope scale. Use **all** positive integral rows $r$ with $u_r$ in the specified interval, $\mathcal P_r$ the primes in $(x/(2r),x/r]$, $m_r=\#\mathcal P_r$, omitting empty rows. For ordered distinct $a,b\in\mathcal P_r$ let $v=N-ar$, $w=N-br$. Both are in $[x,3x/2)$. Use dyadic boxes
\[
  a,b\asymp B,\quad n\asymp P=x^p,\quad m\asymp M\asymp x/P,\quad
  D\asymp x^{d_0-u-t},\quad s\asymp T=x^t,\quad s\text{ prime}.
\]
Use independent arrays $\alpha_n,\beta_m,\gamma_D,\lambda_s$ of modulus at most one on the corresponding boxes. Assume
$P^-(n),P^-(m),P^-(D)\ge x^{.04}$, taking $P^-(1)=\infty$. For each box form
\[
 \mathcal E(H)=
 \sum_r\frac{H(r)}{m_r}
 \sum_{a\ne b\in\mathcal P_r}\frac{\log v}{S}
 \sum_{nm=v}\alpha_n\beta_m
 \sum_{D,s}\gamma_D\lambda_s\left(1_{Ds\mid w}-\frac{1_{D\mid w}}s\right).
                                                                  \tag{1}
\]
In the fixed case the arrays may vary with both slopes. In the grouped case $\lambda_s$ is common for each $b$, the other arrays may depend on both. One may sum $O(L^C)$ boxes with fixed bounded overlap in $(a,b,n,m,D,s)$ for the assertions below. Use an overlap bound independent of any damping parameter. In particular one can take a grid of ordinary dyads cut at fixed exponent endpoints.

| Case | $p$ | $d_0$ | $t$ | Upper $u$ | Divisor cutoff exponent $\tau$ |
|---|---|---|---|---:|---:|
| Grouped, Selberg | $[.3829,.3831]$ | $[.5001,.5003]$ | $[.1449,.1451]$ | $.0416$ | $.0208$ |
| Fixed, Jordan | $[.4299,.4301]$ | $[.50005,.50030]$ | $[.0799,.0801]$ | $.1663$ | $.003$ |

Bounded factors in the dyad endpoints are harmless. In the first line fix any band index $k\ge2$ of [scale pairs §1](scale-pairs.md) at any of its three values of $\nu$. Put $\beta=\nu/2^{k+1}$, $\beta<u_r\le2\beta$. For the exact weight $H(r)=\beta^{3/2}W_k(r)$ defined there,
\[
                     |\mathcal E(H)|\ll_k x^{1-\delta_k}
                       \qquad(\delta_k>0).                         \tag{2}
\]
Indeed $2\beta\le .041575$ and $\beta\le .0207875$. This is a fixed-band estimate. The two largest bands are excluded.

In the second line use any fixed $0<\zeta\le .1663$, $0<u_r<\zeta$ and the exact [Jordan weight](jordan-first-pairs.md)
\[
 H(r)=(1-e^{-\sigma u_r})J_\sigma(r),\qquad
 J_\sigma(r)=\prod_{\ell\mid r,\ \ell\ {\rm prime}}(1-\ell^{-\sigma/L}).
\]
For every sufficiently large fixed real $\sigma$,
\[
       \limsup_{N\to\infty,\ N\ {\rm even}}
          \frac{|\mathcal E(H)|}{\Pi}
           \ll (1+\sigma)^{20} e^{-.0005\sigma}.                   \tag{3}
\]
There is no lower exponent restriction in (3). It includes the full product over distinct prime factors of $r$. The implied constant is independent of $\sigma$ for the stated bounded multiplicity. The lower bound for the necessary excess in [the actual Jordan test](jordan-first-pairs.md) concerns two true prime weights, with a second logarithmic normalization. Neither that normalization on arbitrary markers nor that support is obtained by (3).

## 2. Short divisor weights and the full phase

First restrict $u_r\ge\eta>0$ fixed and replace the arithmetic part of $H$ by
\[
                   \sum_{j\mid r,\ j\le x^\tau}\omega_j,\qquad
                         |\omega_j|\le d(j)^C,                      \tag{4}
\]
where $d(j)$ counts divisors. The Selberg square has this form by expanding [its linear sum](ford-variance.md) and combining two indices by least common multiple. The support is squarefree up to $x^\beta$ and the absolute coefficient is at most $3^{\omega(j)}$, using $\omega(j)$ for the number of distinct prime factors. The Jordan truncation will use $\omega_j=\mu(j)e^{-\sigma\log_x j}\chi(\log_x j)$ with a smooth cutoff equal to one through $.0015$ and zero from $.003$.

The following harmless exclusions are convenient. Each costs a power of $x$ against the unnormalized length $x/a$ per pair, or against its sum in the case of exceptional slopes. All divisor powers on the original rows cost $x^{o(1)}$, since the argument $w$ is positive and the sum of $1/s$ on a prime dyad is bounded.

* Delete $a\mid N$ or $b\mid N$. Only $O_\eta(1)$ slopes per scale are exceptional, among $O(B)$ choices. Use the uniform bound $1/m_r\ll L/B$ on this range.
* Insert $(nm,N)=1$ into the two independent arrays. A lost prime $\ell\mid N$ dividing $v$ has size at least $x^{.04}$ and divides $r$. Summing over such primes saves a power.
* Put $A=N(b-a)$. Require $(aDs,bA)=1$ and $s\ne a$. In a true incidence a prime of $Ds$ equal to $b$ is impossible. One dividing $A$ must divide $v$ as well, by $w=N-br$ and $v=N-ar$. Each such prime is at least $x^{.04}$, and counting $r$ in the resulting residue class suffices since $(a,A)=1$. The same argument covers $D$ in the centering term. Exceptional $s\mid abA$ in that term cost $O(T^{-1}x^{o(1)})$ relatively. At $s=a$ in the true incidence, $w\equiv0\bmod a$ fixes $r\bmod a$.
* Require $(j,ab)=1$, since otherwise $a\mid r$ or $b\mid r$. Also $(j,N)=1$ and $(j,D)=1$ follow from the previous restrictions and $j\mid r$, $D\mid w$. Every $s$ exceeds $x^\tau$.

For now omit the monotone and interval row factors and $1/m_r$, retaining the congruences. Dyadically split $j\asymp x^\ell$ with $0\le\ell\le\tau$, including $j=1$. Write
\[
       q'=aD,\quad q=q'j,\quad d=d_0+\ell,\quad Q=x^{d-t}.
\]
To include $j\mid r$ the progression for $v=nm$ has to be
\[
               v\equiv N\bmod aj,\qquad bv\equiv A\bmod q's
                                                                    \tag{5}
\]
in the incidence, omitting $s$ in the centering term. The congruences agree modulo $a$ because $A=bN-aN$. The residues are units, including when $(j,b-a)>1$. There is no need for $(q,bA)=1$.

Cauchy over $(D,j,m)$ costs $O(QM x^{o(1)}/a)$ in the square, or $O(BQM x^{o(1)})$ with both slopes grouped. Retain $D,j$ until the second square. The number of possibilities given $q$ is at most $d(q)$. Extend $m$ smoothly on the nonnegative square. In the notation of [the corrected proof §§2–3](pair-dispersion-corrected.md), the two $n$'s again agree modulo $q$, and all the first-square bounds apply. More explicitly, put $F=4P/Q$, $H_0=QT^2/M$, $H_*=H_0x^{o(1)}$. A repeated $n$ costs $x^{-(p-d+t)+o(1)}$ relatively by the divisor bound and $M\gg Q$. For distinct ones let $n_1-n_2=qf$, $0<|f|\le F$. They are coprime since $F<x^{.04}$ and $n_i$ is a unit modulo $q$. Delete $b\mid f$ at relative cost $x^{o(1)}/b$ by counting nonzero differences and then $m$ in its progression. Insert $(n,s)=1$ in each copy as before. At equal distinguished primes simultaneous incidence would force $s\mid f$, and the other terms cost $O(x^{o(1)}/T)$ relatively. For distinct primes $i,s$ the common solution has modulus $qis$. Thus the four Poisson zero terms cancel and the single nonzero modes are negligible since $M/(QT)$ grows by a power.

Set
\[
    c=b n_1s,\quad z=n_2-n_1s\bar s_b,\quad
    X\equiv A j f\overline{zi}\pmod c,\qquad
    X\equiv N\overline{Di}\pmod j,                                   \tag{6}
\]
where $\bar s_b$ in $z$ is an integer inverse modulo $b$. We have $(c,j)=1$, $(zi,c)=1$. For $\mu=(A+q'iX)/(bn_1)$ use
\[
 z(A+q'iX)\equiv A n_1(1-s\bar s_b)\pmod{b q'n_1s}.
\]
It proves integrality of $\mu$, even at $b\mid n_1$. Adding back $n_1s\bar s_b(A+q'iX)\equiv A n_1s\bar s_b\bmod q'n_1s$ gives $n_2(A+q'iX)\equiv A n_1\bmod q'n_1s$. Hence the two $q'i,q's$ conditions hold. Since
$b(n_1\mu-N)=a(DiX-N)$, (6) gives $n_1\mu\equiv N\bmod aj$ and the same for $n_2$. Thus with $\mathrm e(t)=\exp(2\pi it)$ and $\mathrm e_d(t)=\mathrm e(t/d)$ the exact character is
\[
 \boxed{\displaystyle
 \mathrm e_{qis}(h\mu)
  =\mathrm e_c(Ahf\,\overline{zi})\
   \mathrm e_j(hN\,\overline{cDi})\
   \mathrm e\left(\frac{Ah}{bqis n_1}\right).}                       \tag{7}
\]
Indeed the rational term containing $X$ has denominator $cj$. This yields both inverse factors by CRT. In particular replacing $q'$ throughout by $q$ with unchanged residue $A$ would generally be wrong.

## 3. Price of the extra character

Separate the final factor of (7) by the smooth argument of the corrected proof. Before the second square, the counts over $n_1,n_2,f,s,D,j$ are still $\ll x^{o(1)}P^2T/a$ for fixed slopes and $\ll x^{o(1)}BP^2T$ with the slopes also grouped. The nonzero difference fixes $q$ once $f$ is given, and $D,j,f$ together cost a divisor power. The second-square targets remain $P^2T^3/a$ and $BP^2T^3$.

In that **nonnegative square** split the outer rows by $j$ and $l=N\overline{cD}\bmod j$. Within such a segment the extra character simply replaces $\xi(h,i)$ in the corrected proof by
\[
                        \xi(h,i)\mathrm e_j(hl\overline i).
\]
All $i$ exceed $j$. Forget the restriction defining $l$ and the remaining restrictions involving $j,D$ when enlarging the square. No hidden multiplicity is lost, since given $j,n_1,n_2,f,a$ the old $D$ is unique. In the fixed case retain $a\mid n_1-n_2$ and $(n_1,a)=1$. In the grouped case keep $b$ fixed, free $g=b-a$ with $0<|g|\le2B$, and then sum over $b$. In this case $i,s>2B$ so the exclusions on $i$ can be imposed without $a$. In both cases retain $(z,c)=1$. All the enlarged squares now have the form in [the corrected proof §4](pair-dispersion-corrected.md). In particular the $k$ array includes $\mathrm e_{a b}(k\bar s)$ for fixed slopes and $\mathrm e_b(k\bar s)$ for grouped slopes. The latter is used separately for each $b$. The conditions $i,s\ne a$ and $(is,bA)=1$ give the required levels in the fixed case.

The total enlargement factor is at most $\sum_{j\le x^\tau}j\ll x^{2\tau}$. It occurs once in the second square. Add $2\tau$ to the determinant-zero and $k=0$ relative exponents, and $4\tau$ to the **squared** spectral exponents in the corrected (6). With $\rho=0$ for fixed and $\rho=1$ for grouped, the former exponents are bounded by
\[
  2p+t+\rho u-1+2\tau,\qquad
  (p-d+t)+2(p+d+t-1)-p+\rho u+2\tau .
\]
In applying the spectral bounds, the combination
\[
 (3-\rho)u+\big(1/2-(3-i)t-(3-\rho)u/2\big)_+\qquad(i=0,1)
\]
is increasing in $u$. Evaluate it at the upper endpoint. Using separate worst endpoints otherwise gives the following rational bounds.

| Case | $p-d+t$ range | Determinant | $k=0$ | Distinct squared | Repeated squared |
|---|---|---:|---:|---:|---:|
| Selberg | $[.0067,.0281]$ | $-11/2000$ | $-173/1000$ | $-1521/160000$ | $-1381/5000$ |
| Jordan | $[.0065,.01015]$ | $-537/10000$ | $-1547/4000$ | $-8031/640000$ | $-55927/320000$ |

In both rows $p+d+t>1$, $p+d<1$ with fixed gaps. Thus $H_*=o(T)$ and the previous Bessel and truncation checks carry through with this value of $d$. This proves a power saving for (4), relative to $x/a$ per fixed pair or $xB$ for the grouped sum, before the row normalization.

## 4. The row factor and the uncut Jordan tail

For $u_r\ge\eta$ the remaining factors of (1) can be retained. For each pair use the interval restrictions on $r=(N-v)/a$, including both moving prime intervals. On this support $x/r\asymp B$, $m_r\gg B/L$ by the prime number theorem, and $m_r$ has variation $O(B)$, since both counting endpoints are monotone. Extend $m_r$ by the same counting formula to real $r$ on this interval. The reciprocal has supremum plus variation $O(L^2/B)$. Multiply by the interval indicator, $\log v/S$ and the bounded monotone factor $1-e^{-\sigma u_r}$ or the constant $\beta^{3/2}$. The resulting variation and supremum are $O(L^3/B)$, using $S\gg1$.

On the variable $\log(v/x)$ extend the prescribed values at integers $v\asymp x$ as a step function with jumps only at midpoints between successive grid points. Set it to zero outside the needed grid in a fixed compact interval and convolve with a smooth probability kernel of radius $c_0/x$ with $c_0$ sufficiently small. Integer values are unchanged. A fixed larger period gives Fourier coefficients bounded by
\[
        O(L^3/B)\min(1,1/|h|,x/h^2),
\]
using the supremum, total variation and integral of the absolute second derivative respectively. At $h=0$ use the first bound. The envelope sums to $O(L^4/B)$ uniformly in the slopes. Each Fourier mode of $v=nm$ separates into powers of $n,m$ of modulus one, with the remaining coefficient absorbed into the pair-dependent array. In particular the common $\lambda_s$ remains common. Summing over slope dyads and the other $O(L^C)$ boxes proves (2) and a power saving for the truncated Jordan product with fixed $\eta$. For the Selberg case take $\eta=\beta$.

For the rest of (3) we give estimates on the original rows before the exclusions. Write $t(d)=\log_x d$ only in this section. Independently of the second prime slope, the absolute contribution of the $n,m,D,s$ sums, summed also over the original boxes, is
\[
                  \ll 1_{P^-(v)\ge x^{.04}}.                         \tag{8}
\]
In fact a rough $v$ has boundedly many factorizations. Only a bounded number of divisors of $w$ have all prime factors at least $x^{.04}$, since at most 25 prime factors of $w$, counted with multiplicity, exceed or equal $x^{.04}$ for large $x$. For the first incidence both $D,s$ are so bounded in number. For the centering term the sum of $1/s$ on $x^{.0799}/O(1)\le s\le O(x^{.0801})$ is bounded. Use the overlap condition of §1. Thus summation over $b$ with $1/m_r$ costs at most an absolute factor. This point is important for the size of the tail.

We record directly the consequence of [the compact sieve §2, (4)–(5)](ford-compact.md) used here. Put $y=ar\in(x/2,x]$, $V=x^{.01}$ and $U=x^{.01/R}$, $R\ge1$. For $U\ge2$ and any positive integer $e\le x^{.30}$,
\[
 \frac{L}{S}\!
 \sum_{\substack{y\in(x/2,x],\,e\mid y\\P^-(N-y)\ge x^{.04}}}
 \prod_{\substack{\ell\mid y,\ \ell\le U\\\ell\nmid e}}R t(\ell)
       \ll \frac{x}{e\log U}\left(\frac e{\varphi(e)}\right)^2 .       \tag{9}
\]
Here and below the product indices $\ell$ are primes. In the proof of that sieve the only use of the true prime weight on this side was its upper bound by $O(L/S)$ times absence of prime divisors through $V$ in $N-y$. Our rough condition implies exactly the same absence. For clarity, in $y=ej$ impose this deterministic sieve and independently forbid $y\equiv0\bmod\ell$ with probability $1-Rt(\ell)$ at $\ell\le U$, omitting both constraints at primes dividing $e$. The two residues coincide only at primes of $N$, including 2. The level $x^{.07}$ Selberg upper square there has remainder $O(x^{.42})$ and bounded diagonal loss since the mean logarithm of the selected divisor is at most $.021L$. Its expected local product is
$\ll S(e/\varphi(e))^2/(\log U\log V)$ by the same calculation. Multiplication by $L/S$ gives (9).

First take $0<u_r\le\eta<.01$ with $\eta$ fixed. The outer factor satisfies
$1-e^{-\sigma u_r}\le \sigma\log(2a)/L$. Use $e=a$, $R=1+\sigma$ in (9). For each $\ell\le U$ with $\ell\mid y$ and $\ell\ne a$, one has $\ell\mid r$, so the corresponding factors of $J_\sigma(r)$ are at most $Rt(\ell)$. All others are bounded by one. By (8)–(9) the absolute contribution of these rows, divided by $\Pi$, is at most
\[
       O\left(\sigma(1+\sigma)
                 \sum_{a\le x^\eta,\ a\ {\rm prime}}
                        \frac{\log(2a)}{aL}\right)
                 \ll \sigma(1+\sigma)(\eta+L^{-1}).                 \tag{10}
\]
This includes rows with only small prime slopes. No lower bound on $m_r$ was used here.

On $u_r>\eta$ put $R=1+|\xi|$, $d_\ell=\min(2,Rt(\ell))$. The frequency estimate from (9) is
\[
 \frac{L}{S}\sum_{\substack{y\in(x/2,x]\\P^-(N-y)\ge x^{.04}}}
                       \prod_{\ell\mid y}d_\ell
                 \ll \Pi R^{16}.                                    \tag{11}
\]
Indeed primes above $V$ give at most $2^{100}$. For $m$ distinct primes in $(U,V]$ dividing $y$, their product can be split greedily into at most four parts each at most $x^{.30}$. Four closed parts with primes left would each exceed $x^{.29}$. The largest part by number has at least $m/4$ primes, giving $2^m\le\sum_{e\mid y}15^{\omega(e)}$ when restricted to squarefree middle-prime divisors $e\le x^{.30}$. Their summed cost in (9) is $\ll R^{15}$ by the Euler product of $1+15(1-1/\ell)^{-2}/\ell$ and Mertens. The remaining $1/\log U$ costs $O(R/L)$. If $U<2$, use the divisor bound in sum, $O(xL^2)$ before dividing by $\Pi$, which suffices since $R\gg L$.

For the omitted Jordan kernel take a smooth function equal to $(1-\chi(t))e^{-\sigma t}$ on $[0,1]$, extended by zero below 0 and smoothly cut off by 2. Its Fourier transform with phase $e^{-i\xi t}$ is $\ll (1+\sigma)^{20} e^{-.0015\sigma}R^{-20}$ by integration by parts. The divisor sum at frequency $\xi$ is $\prod_{\ell\mid r}(1-e^{i\xi t(\ell)})$ by Möbius inversion. In absolute value this is at most $(2/\eta)\prod_{\ell\mid y}d_\ell$, since $t(a)\ge\eta/2$ eventually, and the only possible missing factor is at $a$. Each $y$ occurs for at most $2/\eta$ such prime slopes. Equations (8) and (11) and Fourier inversion now give a normalized cost
\[
              \ll \eta^{-2}(1+\sigma)^{20} e^{-.0015\sigma}.
\]
For each sufficiently large fixed $\sigma$ take $\eta=e^{-.0005\sigma}$ and then let $N$ tend to infinity. Combining with (10) proves (3). This argument gives no uniform power of $x$ as $\sigma$ varies.

## 5. Reproducible checks and limits

Run [the local script](pair-dispersion-weight.py) in the v3 directory.

~~~powershell
py -3 -X utf8 -B round2/pair-dispersion-weight.py
~~~

SHA-256 c18b49c239cbcf6b7e602ef77c678e5cdba829fbc74df03e6f00bdaad538cc75. The run exited zero. It compares (6)–(7) with a direct solution of the congruences in 47,541 cases. These include 33,136 with $j>1$, 2,265 with $(j,b-a)>1$, 7,117 with $b\mid n_1$, and 8,874 with $is\mid D$. The power table uses exact rational arithmetic. These are checks of the finite identities and exponents only.

The supported $v$ in (1) is a product with a divisor in a specific positive-power interval. A prime $v$ has **no** such divisor. The centering is for the marked incidence $Ds\mid w$ conditional on $D\mid w$, with $s^{-1}$ appropriate to a free progression. Further decomposition and sieve estimates would be needed on both sides to compare (1) to a genuine prime-pair count.
