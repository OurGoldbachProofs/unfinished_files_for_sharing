# Audits 89 and 90. Real Jordan damping and the ordered pair excess

Astra, lean_check. Independent paper review completing audit 89 under audit 90. All five original and all seven resumption input hashes match. The two papers are [jordan-signal.md](jordan-signal.md), SHA-256 ae9b98c4fa19ced7a9c5e0d00308cacaca57c072b01a42127d26879b66b4810d, and [jordan-first-pairs.md](jordan-first-pairs.md), SHA-256 63d09da016be34ff5138d7aba15779108c8cfb5e720c260d1caae9a6cf187d08.

**Verdict.** Both implications pass for the actual normalized prime weights, assuming the cited upstream criteria under their respective hypotheses. The signed reversal, the two absolute Fourier bounds, all-cofactor row allocation, unrestricted first moment on the fixed slope range and ordered distinct-pair deduction are valid. The common bound 158 can be replaced by 25 in the ordinary route and 30 in the marked route. The resulting additive excesses in units of $\Pi$ are at least $1.65\cdot10^{-9}/s$ and $2.32\cdot10^{-9}/s$ respectively, for every sufficiently large **fixed** $s$ along misses. These estimates do not prove the desired upper bounds. No upstream spectral proof or Lean build is certified by this review.

## 1. Inputs, normalization and the stronger pointwise constants

Take even $N=2x$, $L=\log x$, $I=(x/2,x]$, $\Pi=x/(2L)$, $t(d)=\log d/L$ and $S=S(N)$. The weights $a_n=P(N-n)/S$, $b_n=P^\sharp(N-n)/S$, $w_n=a_n-b_n$ use prime log weight $P$ and the small-prime sieve model of [the signed window](../scout/ford-window.md), with $y=\exp(L^{1/10})$ and $P^\sharp=C_y1_{P^-\ge y}$, $C_y\asymp\log y$. Fix the route and admissible sufficiently small $\varepsilon$ first. Let $\zeta=\nu-2\varepsilon>1/7$, $z=x^\zeta$, $Y=x^{1/2-2\varepsilon}$. The large part $n_+$ contains primes at least $z$, with multiplicity, and $n_-=n/n_+$. For positive integers at most $x$, $\Omega(n_+)\le6$.

* In the ordinary route $\nu=.1663$, $\sigma=.00102$. Use the original $g$ of [the signed window §1](../scout/ford-window.md) and $C_n=0$. The [ordinary compact test](ford-compact.md) needs neither K5 nor (T). In $R(n)=\sum_{h\mid n_+}g(h)$ there are at most six negative singleton terms, twenty negative triple terms and fifteen positive pair terms besides the unit. This counting also holds for repeated primes since each divisor with a given multiplicity has at least one realization by a labelled subset of the six slots. The pair restriction $Z<h\le Y$ can only reduce that count. Hence $-25\le R(n)\le16$.
* In the marked route $\nu=.14970$, $\sigma=.00145$. Take [full-layer (4)–(5)](full-layer.md), with its additional inputs including (T). Here $g(h)=\mu(h)1_{h\le Y}(1+1_{\Omega(h)=3})$ and $C_n$ is $3/2$ times the number of marked divisors. For $m\le6$ **distinct** large primes write $a,p,t,q$ temporarily for the numbers of singleton, pair and triple squarefree divisors through $Y$, and marked triples respectively. Then
\[
       R(n)=1-a+p-2t-\tfrac32q.
\]
The two triple classes are disjoint since every mark exceeds $x^{.500001}$. Each triple in either class contains three pairs counted in $p$. For marks this follows from the bound $.21550$ per label and $.431<.5-2\varepsilon$. A pair has at most four third labels, so $3(t+q)\le4p$ and $t+q\le20$. Therefore $2t+\tfrac32q-p\le\tfrac54(t+q)\le25$. Since $a\le6$ and $p\le15$, we get $-30\le R(n)\le16$. Prime powers add no extra terms here by the Möbius coefficient and the distinct-prime marks.

Denote the corresponding upper bound on $|R|$ by $C=25$ or $30$. These bounds apply to both $n$ and $r$ below. When bounding a sum of absolute individual coefficients before cancellation one can keep 158, which has no effect on the limiting excess constant.

## 2. Absolute Fourier control, arbitrary $s$ and the sign

Use the local estimates of [the compact sieve check (A)](audit-ford-compact.md#3-the-fractional-sieve-including-true-prime-weights). For clarity the positive product estimate we need is
\[
 \sum_{n\in I}(a_n+b_n)
        \prod_{\ell\mid n,\ \ell<z}\min(2,Bt(\ell))
          \ll \Pi B^{16}\qquad(B\ge1).                              \tag{A}
\]
The sum with $P^-(n)<x^\eta$ is $\ll \Pi\eta B^{17}$, and the versions with the product over all prime divisors have the same bounds. Here $\ell$ denotes a prime and each divisor occurs once in the product. These are bounds on a positive majorant, independent of any cancellation in the large-divisor coefficient of [the finite witness](frequency-witness.md).

Indeed, for $U=x^{.01/B}\ge2$ and $V=x^{.01}$, keep the factors $Bt(\ell)$ at $\ell\le U$ and bound the factors above $V$ by $2^{100}$. The distinct divisors in $(U,V]$ split greedily into at most four batches of product at most $x^{.30}$. Every closed batch followed by another contributes more than $x^{.29}$. The subsets of the largest batch, with weights $15^{\omega(d)}$, pay for the factor 2 on every prime in the middle set. Enlarge to all such squarefree $d\mid n$ with $d\le x^{.30}$. The sieve estimate on multiples of $d$ applies because $\sum_{\ell\le U}Bt(\ell)/\ell\ll1$, and costs $x(d/\varphi(d))^2/(d\log U)$. The resulting Euler product is
\[
 \prod_{U<\ell\le V}\left(1+\frac{15}{\ell}
                              (\ell/(\ell-1))^2\right)\ll B^{15}
\]
by Mertens. This proves (A). For $x^\eta\le U$ charge one $p<x^\eta$ and use the same estimate at $pd\le x^{.31}$, restoring the factor $Bt(p)$. The additional cost is $O(\sum_{p<x^\eta}Bt(p)/p)=O(B\eta)$. Otherwise $B\eta>.01$ suffices. For $U<2$ use the normalized trivial bound $O(L^3)$ from $\sum_{n\le x}\tau(n)$ and $a_n+b_n\ll L$. Here $B\gg L$, and if the restricted sum is nonempty then $\eta L>\log2$ as well. This proves the required uniformity, including the rough support.

Let $s\ge1$, $\alpha_s(v)=1-e^{-sv}$, $U_n(s)=\prod_{\ell\mid n_-}\alpha_s(t(\ell))$ and $J_s(n)=\prod_{\ell\mid n}\alpha_s(t(\ell))=\sum_{d\mid n}\mu(d)d^{-s/L}$. For $0<\rho<\min(.01,\varepsilon/3)$ cut the small divisor variable using $\chi=1$ through $\rho$ and zero from $2\rho$ on the positive axis. In $\sum_I w_n R(n)U_n^{\rm cut}(s)$, the first branch is an ordinary divisor test at modulus $hd$ with $hd\le x^{.5-2\varepsilon+2\rho}<x^{.5-\varepsilon}$. The parts are recovered uniquely from the threshold $z$. The signed Type I estimate of the original window applies. The marked branch uses [full-layer (3)](full-layer.md) with independent short coefficient $\mu(d)d^{-s/L}\chi(t(d))$. All contributing $d$ are below $z$ and below $x^{.027}$. This gives $o_s(\Pi)$ on **all** $I$.

Extend $F_s(v)=(1-\chi(v))e^{-sv}$ on $[0,1]$ by zero to the left and by a fixed smooth cutoff beyond 1, vanishing by 2. The extension is smooth because the difference vanishes near zero. With the convention $\widehat F(\xi)=\int F(v)e^{-i\xi v}dv$ we have
\[
 |\widehat F_s(\xi)|\ll_\chi (1+s)^{20}e^{-\rho s}(1+|\xi|)^{-20}.
\]
This follows from the $L^1$ norms at orders 0 and 20. Every relevant $v$ is at least $\rho$ on the support of $F_s$ and its derivatives. Fourier inversion followed by the triangle inequality yields
\[
 \sum_I(a_n+b_n)|U_n(s)-U_n^{\rm cut}(s)|
 \le \frac1{2\pi}\int |\widehat F_s(\xi)|
        \sum_I(a_n+b_n)\prod_{\ell\mid n_-}|1-e^{i\xi t(\ell)}|\,d\xi
 \ll_\chi \Pi(1+s)^{20} e^{-\rho s}.
\]
Here (A) is used with $B=1+|\xi|$, leaving integrable decay of order four. The estimate includes all repeated factors by the squarefree Möbius expansion. Further,
\[
 0\le U_n(s)-J_s(n)\le 6e^{-\zeta s} U_n(s)
\]
and (A) applies at $B=1+s$. In particular the limiting absolute size of $\Pi^{-1}\sum_I w_nR(n)J_s(n)$ is at most a constant times
$(1+s)^{20}e^{-\rho s}+(1+s)^{16}e^{-\zeta s}$.

To see the direction, let $T$ denote the original smooth signed marker. Its total sum against $w$ is $o(\Pi)$, and on the rough set $P^-\ge z$ one has $T=R$ because the cutoff is one through $Y$. On misses the lower limit of the normalized small-prime part of $wT$ is at least $\sigma$. To pass from either compact input to all small primes, apply its absolute $O_\Phi(\eta)$ deletion and its $o_\eta(1)$ square-error estimate, take the lower limit at fixed $\eta$ and then let $\eta\to0$. Thus the **upper** limit on the rough set of $\Pi^{-1}\sum wR$ is at most $-\sigma$. The normalized rough $(a+b)$ mass is bounded by the two-root sieve, and $J_s=1+O(e^{-\zeta s})$ there. Subtracting this rough upper limit from the all-integer lower bound proves (1) of the signal paper with $\sigma-10^{-6}$ once $s$ is sufficiently large. No interpolation coefficients enter this step.


## 3. Equal allocation, endpoints and the uniform row mean

Write $\eta=s^{-24}$, $X_r=x/r$, $u=t(X_r)$, $\mathcal P_r=(X_r/2,X_r]\cap\{\text{primes}\}$, $m_r=\#\mathcal P_r$, $F_r=\sum_{p\in\mathcal P_r}a_{pr}$, $B_r=\sum_{p\in\mathcal P_r}b_{pr}$. Until the final extension take $\eta<u<\zeta$ and omit empty rows. Use $A_s(r)=\alpha_s(u)J_s(r)$ and $D(r)=R(r)/(1+\omega(r_-))$. Every $o_s$ below is taken as $x\to\infty$ with **both** $s$ and $\eta$ fixed. The dependence on the frozen cutoffs is implicit.

In the small-prime sum of §2 distribute each summand among its $k=\omega(n_-)>0$ distinct prime divisors below $z$ with share $1/k$. The total absolute cost of dropping shares at $p<x^\eta$ is at most $O(C\Pi\eta(1+s)^{17})$ by (A), since the shares lost on any $n$ sum to at most one. At $p\ge x^\eta/2$ the total cost of all pairs $(n,p)$ with $p^2\mid n$ is $O(CL x\sum_{j\ge x^\eta/2}j^{-2})=o_s(\Pi)$ in the original or row weights. Otherwise for $n=pr$, $p<z$ we have
\[
   R(n)=R(r),\qquad k=1+\omega(r_-),\qquad
   J_s(n)=\alpha_s(t(p))J_s(r).
\]
No restriction on smaller prime divisors of $r$ is needed.

For all $p\ge x^\eta/2$ one has $t(p)\ge\eta/2$ eventually and $J_s(n)\ge\alpha_s(\eta/2)J_s(r)$, also for $p\mid r$. Hence the mass $\sum_{p,r}(a_{pr}+b_{pr})J_s(r)$ with $pr\in I$ there is $O_s(\Pi)$ by (A), since each $n$ occurs at most $2/\eta$ times. Replacing $\alpha_s(t(p))$ by $\alpha_s(u)$ costs $O_s(\Pi/L)$ because $|u-t(p)|\le\log 2/L$. The switch from the prime cut $x^\eta\le p<z$ to the row cut affects only $p$ in the union of $[x^\eta/2,2x^\eta]$ and $[z/2,2z]$. Each such $p$ costs $O_s(x/(pL))$ before summing. Indeed apply the extended sieve (A) in [the compact audit §3](audit-ford-compact.md) at $e=p$, $U=x^{.01/(1+s)}$ with local omission factors $1-e^{-s t(\ell)}$ for $\ell\le U$, $\ell\ne p$. Their prime harmonic sum is $O(1)$, and dropping all other factors including any at $p$ only increases $J_s(r)$. This use of the extended version avoids a restriction on $e$ relative to $U$. The sum of $1/p$ in those endpoint intervals is $O_s(1/L)$.

Here is the mean estimate for the remaining positive weights. For fixed $s>0$, $\delta=s/L$ and $x^{.7}\le T\le x$,
\[
 H_s(T):=\sum_{r\le T}J_s(r)
 =\frac{T}{\zeta_{\rm Riemann}(1+\delta)}+O_{s,A}(T L^{-A})
 =(s+o_s(1))T/L.                                                     \tag{B}
\]
For $d\le\sqrt T$ in the Möbius expansion the floor replacement costs at most $\sqrt T$. On $d>\sqrt T$ first sum over complementary divisors $j\le\sqrt T$. The classical summatory Möbius bound $\sum_{d\le v}\mu(d)\ll_B v(\log v)^{-B}$ and partial summation on $(\sqrt T,T/j]$ give $O_{s,B}((T/j)L^{-B})$ for the inner $d^{-\delta}$-weighted sum. Summing over $j$ costs at most one logarithm. The complementary infinite main-term tail for $\mu(d)d^{-1-\delta}$ is $O_{s,B}(L^{1-B})$ by the same bound and integration of $v^{-1}(\log v)^{-B}$. Taking $B>A+2$ and using the residue at 1 proves (B) uniformly on this range.

Summing over $p$ first now gives $\sum_r J_s(r)m_r\ll_s\Pi$, since $x/p\ge x^{1-\zeta}$ and the prime reciprocal sum is $O_s(1)$. To bound rows with $P^-(r)<y$, write $r=\ell^j r'$ with $\ell^j$ exact for each offending prime. For $\ell^j\le x^{.1}$ use the factor $\alpha_s(t(\ell))\le s\log\ell/L$ and drop $(r',\ell)=1$ only after factoring. Then $T=x/(p\ell^j)\ge x^{1-\zeta-.1}>x^{.7}$, so (B) gives total
\[
 \ll_s \frac{\Pi}{L}\sum_{\ell<y}\frac{\log\ell}{\ell-1}
 \ll_s \Pi\frac{\log y}{L}.
\]
For larger powers use the trivial bound on $J_s$ and $\sum_{\ell<y}\sum_{j:\ell^j>x^{.1}}\ell^{-j}\ll yx^{-.1}$, costing $O_s(x^{.9}y)$. Even with the pointwise $O(\log y)$ model multiplier, both bounds are $o_s(\Pi)$.

For the other rows $B_r=(1+o_s(1))m_r$ uniformly by [the fixed-row argument §3](ford-variance.md). The enlarged endpoints still have $X_r\ge x^\eta$ at fixed $\eta$. For each $\ell<y$ not dividing $N$ exactly one reduced residue of $p$ is forbidden, and none is forbidden for $\ell\mid N$. Bonferroni through degree $O_A(\log L)$ uses moduli $y^{O_A(\log L)}=x^{o(1)}\ll X_r^{1/3}$, so maximal prime distribution supplies any fixed log saving, uniformly in $r$. The density multiplier is
\[
 \frac{C_y}{S}\prod_{\ell<y,\ \ell\nmid N}(1-1/(\ell-1))=1+o(1).
\]
The omitted Euler factors have total logarithmic error $O(1/y+L/y)$ including the prime divisors of $N$. Thus $\sum_r A_s(r)|B_r-m_r|=o_s(\Pi)$, also sufficient for the signed replacement since $|D|\le C$. Combining the allocation with §2 gives, along misses,
\[
 \liminf\frac1\Pi\sum_r A_s(r)D(r)(F_r-m_r)
     \ge \sigma-10^{-6}-O(C s^{-7})\ge \sigma-2\cdot10^{-6}           \tag{C}
\]
for every sufficiently large fixed $s$.

## 4. Quadratic cost

Reverse the summation in $\sum_r A_s(r)m_rD(r)^2$. The replacement of $u$ by $t(p)$ costs $O_s(\Pi/L)$ by the mass bound from (B), and the boundary cost is $o_s(\Pi)$ by (B) summed over the two fixed-ratio prime intervals. Repeated $p$ may again be deleted. For each $n$ with $k=\omega(n_-)\ge1$ there are at most $k$ contributions, each at most $C^2J_s(n)/k^2$. In particular
\[
 \sum_r A_s(r)m_rD(r)^2\le C^2\sum_{n\in I}J_s(n)+o_s(\Pi)
                      =(C^2s+o_s(1))\Pi .
\]
There is no factor $\log(1/\eta)$ in this limiting upper bound. Applying weighted Cauchy to (C), whose right side is positive, proves
\[
 \liminf\frac1\Pi\sum_r A_s(r)\frac{(F_r-m_r)^2}{m_r}
          \ge \frac{(\sigma-2\cdot10^{-6})^2}{C^2s}.                \tag{D}
\]

## 5. Independent first moment and the second Fourier bound

The model substitution in §3 used no miss assumption. It remains to bound $\sum_{r,p}A_s(r)w_{pr}$. Expand $J_s(r)$ and insert a smooth cutoff equal to 1 through $.20$ and zero from $.25$ on the positive axis. For every contributing pair $p,d$ one has $pd\le x^{.1663+.25}=x^{.4163}$. The conditions on $n=pr$ reduce to $pd\mid n$ and an interval in $I$. Partial summation of the monotone $\alpha_s(t(xp/n))$ costs a bounded factor.

Write $E_m$ for the maximum over subintervals of $I$ of $|\sum_{m\mid n}w_n|$ there. The [window §2](../scout/ford-window.md) and [fixed-row §3](ford-variance.md) give $\sum_{m\le x^{.4163}}E_m\ll_A xL^{-A}$. In detail, for $(N,m)=1$ use maximal Bombieri–Vinogradov at a fixed power gap below $1/2$ on the reflected prime interval, removing higher prime powers at cost $O(x^{.4163+.5}L^2)$ in total. For the model, Bonferroni gives the density $m/\varphi(m)$ up to relative $O(L/y)$ and arbitrary inverse log error before division by $S$, with $x^{o(1)}$ endpoint error per modulus. When $(N,m)>1$ the prime weight vanishes. A nonzero model contribution then requires a common prime at least $y$, and these moduli have total reciprocal mass $O(L^2/y)$. This proves the stated maximal bound. Each modulus has at most $\tau(m)$ representations as $pd$, including $p\mid d$. Since $E_m\ll xL/m$ and $\tau(m)^2\le\tau_4(m)$,
\[
   \sum_{m\le x^{.4163}}\tau(m)^2E_m\ll xL^5,\qquad
   \sum_{m\le x^{.4163}}\tau(m)E_m=o(\Pi)
\]
by Cauchy. Hence the cutoff contribution is $o_s(\Pi)$.

For the remaining part apply §2 with $\rho=.20$ as the lower edge of the error and with the present upper edge $.25$. At frequency $\xi$ take $B=1+|\xi|$ and $D_\ell=\min(2,Bt(\ell))$. For $p\in\mathcal P_r$ and $n=pr$,
\[
  \prod_{\ell\mid r}|1-e^{i\xi t(\ell)}|
       \le\prod_{\ell\mid r}D_\ell
       \le (2/\eta)\prod_{\ell\mid n}D_\ell.
\]
If $p\mid r$ the two majorant products are identical. Otherwise the extra factor at $p$ is at least $\eta/2$. This divides only by a positive majorant and remains valid at zeros of the oscillatory product. Counting at most $2/\eta$ choices for $p\mid n$ and applying (A) over **all** prime divisors proves (3) of the pair paper. Taking absolute values before the frequency integration now costs at most
\[
 O\!\left(\Pi\,\eta^{-2}(1+s)^{20} e^{-.20s}
              \int_{\mathbb R}(1+|\xi|)^{-4}d\xi\right).
\]
After the $N$ limit the normalized error is $O(s^{48}(1+s)^{20}e^{-.20s})$. In particular for all even integers and every $H>0$,
\[
   \limsup_{N\to\infty}\frac1\Pi
        \left|\sum_r A_s(r)(F_r-m_r)\right|\ll_H s^{-H}.             \tag{E}
\]
Only this bound survives the first limit. The $o_s$ terms of §§3–5 are not asserted uniform in growing $s$.

## 6. Ordered prime pairs, diagonal and arithmetic check

Replacing $u$ by $t(p)$ and using the endpoint estimates from (B) gives
\[
  \lim_{N\to\infty}\Pi^{-1}\sum_r A_s(r)m_r
      =s\int_\eta^\zeta(1-e^{-su})\,du/u.
\]
Indeed at each interior prime $p$ the mean on $(x/(2p),x/p]$ is $(s+o_s(1))\Pi/p$ in sum form, so prime harmonic summation on the fixed slope interval applies with no additional factor of two. The loss compared with $M_s$ is at most $s^2\eta=s^{-22}$ since $1-e^{-su}\le su$.

On the restricted rows the diagonal satisfies
\[
 \sum_r\frac{A_s(r)}{m_r}\sum_{p\in\mathcal P_r}a_{pr}^2
 \ll L^2\sum_r A_s(r)\ll L^2 x^{1-\eta}=o_s(\Pi).
\]
This proof requires only $m_r>0$ and the row count. In particular it makes no diagonal estimate at subpower prime scales. On each retained row use
\[
 \frac{F_r^2}{m_r}=m_r+2(F_r-m_r)+\frac{(F_r-m_r)^2}{m_r}.
\]
Removing the diagonal gives exactly the ordered distinct-pair sum with divisor $m_r$. Each remaining pair outside the restricted rows has nonnegative weight. Thus (D) and (E) imply along any unbounded sequence of misses
\[
 \liminf_{N\to\infty}\left(\frac{\mathcal Q_s(N)}{\Pi}-M_s\right)
 \ge \frac{(\sigma-2\cdot10^{-6})^2}{C^2s}-s^{-22}-O_H(s^{-H}).
\]
For the two routes the leading constants are respectively $259081/156250000000000=1.6581184\cdot10^{-9}$ and $32761/14062500000000>2.32967\cdot10^{-9}$. Their strict margins absorb both error terms for sufficiently large fixed $s$. The original $158$ also gives strict margins above the two constants in the pair paper. Exact rational check follows.

~~~python
from fractions import Fraction as F
for num,C,old,new in [(1018,25,4,165),(1448,30,8,232)]:
    assert F(num,10**6*158)**2 > F(old,10**11)
    gain=F(num,10**6*C)**2
    assert gain > F(new,10**11)
    print(C, gain, float(gain))
~~~

Finally $0\le A_s(r)(1+D(r)/C)\le2$. Its normalized sum against $F_r-m_r$ has lower limit at least $(\sigma-3\cdot10^{-6})/C$ by (C) and (E), with the **positive** sign before $D/C$. The pair statistic itself has no signed coefficient. The improved constants concern an additive excess, with $\varepsilon,\zeta$ fixed first, then sufficiently large $s$ fixed, and $N\to\infty$ last. A matching uniform upper estimate on the true-prime statistic remains a separate task. This audit gives no effective onset for $s$ or result with $s=s(N)$.
