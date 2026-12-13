RIGOROUS_PARTIAL_RESULT

# Independent audit of the Jordan signal and the exponential first moment

12 December 2026. Second assignment of audit 94, reviewer synthesis_audit. All four digest bindings matched. The packet has SHA-256 3e3ec3d0eef9387b01f3d253b22b908e44db180d0a8f33ac67ca4312bee0c0c8. I checked §§4–5 of [the review under examination](audit-jordan-rigidity.md), SHA-256 9c0105525c6007ac280a18cb0247d4ab437c4adcfa93116d1f6ee3c394fc7579, against [the rigidity paper](jordan-rigidity.md), SHA-256 e982348d0d50e0076de09378a7dda1318436654a1416cc2deaf237ca87e07a31.

**Verdict.** Both sections pass on paper with the stated arithmetic inputs. The dual bound applies on the two indicated branches with their respective hypotheses. The first-moment estimate holds for genuine reflected primes at every fixed $0<b\le .1663$ and uses only classical distribution and sieve inputs. It concerns the upper limit in $N$ at each fixed $s$. The constants in that resulting inequality can be chosen uniformly in $s\ge1$. Neither the comparison nor the frequency argument proves a vanishing centered variance.

Sections 1–3 below audit the original arguments. Sections 4–5 give a separate quantitative refinement. With an absolute implied constant and the same order of limits,
\[
 \boxed{\displaystyle
 \limsup_{N\to\infty,\ 2\mid N}\frac{|T_s-V_s|}{\Pi}
 \ll \frac{s^{4/\pi}}{1+bs}\exp\big(-(1/2-b)s\big),\qquad s\ge1 .}         \tag{A}
\]
The same right side controls $|Y_s^\pm-Z_s^\pm|$ on any common sequence of even targets. At fixed $b>0$ the polynomial cost at the endpoint is $O_b(s^{4/\pi-1})$. The simpler uniform frequency majorant alone gives (A) with exponent 2 in place of $4/\pi$. No estimate with $s=s(N)$ is claimed.

## 1. Dual cost and the signed support

Use $N=2x$, $L=\log x$, $\Pi=x/(2L)$, $I=(x/2,x]$, $t(v)=\log_x v$ and $S=S(N)$ the binary singular series. Set
\[
 a_n=1_{\mathbb P}(N-n)\log(N-n)/S,\qquad
 b_n=(C_y/S)1_{(N-n,\prod_{\ell<y}\ell)=1},\qquad w_n=a_n-b_n,
\]
where $y=\exp(L^{1/10})$ and $C_y=\prod_{\ell<y}(1-1/\ell)^{-1}$. Prime products and sums indexed by $\ell$ use primes only. Let $u=t(x/r)$ and use $0<u\le b$, $p\in\mathcal P_r=(x/(2r),x/r]\cap\mathbb P$, $m_r=\#\mathcal P_r>0$, $F_r=\sum_p a_{pr}$ and
\[
 A_s(r)=\alpha_s(u)J_s(r),\qquad \alpha_s(v)=1-e^{-sv},\qquad
 J_s(r)=\prod_{\ell\mid r}\alpha_s(t(\ell)).
\]
Use $T_s=\sum A_s F_r$, $V_s=\sum A_s m_r$ and $Q_s$ on ordered distinct slopes as in [jordan-tail §1](jordan-tail.md). In this proof $b$ is the maximum slope exponent and $b_n$ is a model weight.

The inputs of [scale-pairs §§3–4](scale-pairs.md), with [the supporting review](audit-scale-pairs.md), have the following exact uses.

* In the ordinary branch take $b=.1663$ and $c=.00102$ from [the compact test (1)](ford-compact.md) before any finite partition losses. In the marked branch take $b=.14970$ and $c=.00145$ from [the full-layer test (4)–(5)](full-layer.md), retaining all its extra inputs, including the extended estimate (T).
* Fix the admissible smooth cutoffs and one sufficiently large finite $J$, then $\eta=b/2^J$. Along every unbounded sequence of misses the complete-row coefficient $B(r)$ satisfies
\[
 \liminf_N\frac{\sum B(r)(F_r-m_r)}{\Pi}\ge c,\qquad
 \limsup_N\frac{\sum m_rB(r)^2/b_j^{3/2}}{\Pi}\le B_*^2,
 \quad b_j=b/2^{j+1},\quad b_j<u\le2b_j .
\]
The transfer to complete rows uses only fixed-$J$ estimates, including removal of boundary strips and collisions of factors near the least prime. The uniform dual constant $B_*$ is obtained after the $N$ limit. This support contains no $r$ outside $\eta<u<b-2\varepsilon$, $r$ squarefree and $P^-(r)>x/r$. No averaging in $N$ is used.

On this support every distinct prime exponent of $r$ exceeds $\eta$. Thus $\omega(r)\le\lfloor1/\eta\rfloor$ and
\[
 A_s(r)\ge h_\eta(s)=(1-e^{-s\eta})^{1+\lceil1/\eta\rceil}
                       \qquad(s>0).
\]
Each cutoff difference uses nonnegative arguments and lies between $-1$ and $1$. The two possible multipliers have absolute value at most two, including the $3/2$ marker. Counting divisors therefore allows $|B(r)|\le C_\eta=8\cdot2^{\lceil1/\eta\rceil}$. For $d<\eta$, weighted Cauchy gives
\[
 \left(\Pi^{-1}\sum B(F-m)\right)^2
 \le E_s(d,N)\,D_s(N),\quad
 E_s=\Pi^{-1}\sum_{d<u\le b}A_s(F_r-m_r)^2/m_r,\quad
 D_s=\Pi^{-1}\sum_{B\ne0}m_r B(r)^2/A_s.
\]
Inserting $A_1/A_1$ gives $D_1\le C_\eta^2h_\eta(1)^{-2}V_1/\Pi$. The second input above instead gives
\[
                \limsup_N D_s(N)\le
                  (b/2)^{3/2} B_*^2/h_\eta(s),
\]
since each $b_j\le b/2$. The direction of stripping off the inverse band power is essential.

The difference between $E_s$ and the centered expression $Z_s=(Q_s-2T_s+V_s)/\Pi$ comes from the omitted signed tail and the fixed-range diagonal. The latter costs $O(L^2x^{1-d}/\Pi)=o_d(1)$, and the former has absolute value $O(\max(1,s)^2d)$ by [jordan-tail (2)](jordan-tail.md) on the original three nonnegative sums. Taking $N$ first, then $d\downarrow0$ at fixed $\eta,s$, yields
\[
 Z_1^-\ge \frac{c^2h_\eta(1)^2}{C_\eta^2 M_1},\qquad
 Z_s^-\ge \frac{c^2h_\eta(s)}{(b/2)^{3/2}B_*^2},
 \quad M_s=s\int_0^b\alpha_s(t)\frac{dt}{t}.
\]
Here the signs refer to the lower limit along the given sequence. Since $h_\eta(s)\to1$ at fixed $\eta$, the second formula gives the claimed bound at infinity upon uncentering. The alternative argument must first center the $1/s$ bound at the previous endpoint $\zeta$, then enlarge the endpoint for the nonnegative truncated variance and pass to the centered limits. This agrees with the reviewed text. No fixed positive lower margin on misses at every smaller $b$ follows.

## 2. The fixed-range comparisons needed before Fourier inversion

Work with fixed $s\ge1$ and $0<d<b$. Write $B_r=\sum_{p\in\mathcal P_r}b_{pr}$. The replacement
\[
             \sum_{d<u\le b} A_s(r)|B_r-m_r|=o_{s,d}(\Pi)               \tag{B}
\]
uses the actual cofactor weight, with no squarefreeness or roughness assumption on the full statistic. The mass with $P^-(r)<y$ is $O_{s,d}(\Pi\log y/L)+o_{s,d}(\Pi/L)$ by [jordan-tail (9)](jordan-tail.md) after interchanging $p,r$. The fixed prime harmonic range is bounded, and $x/p\ge x^{1-b}$. This estimate absorbs $B_r/m_r\ll\log y$. On rough rows the prime slope variable exceeds $x^d/2$. Its one reduced forbidden class at each $\ell<y$ with $\ell\nmid N$ and no additional restriction at $\ell\mid N$ give the multiplier
\[
   \frac{C_y}{S}\prod_{\ell<y,\ \ell\nmid N}(1-1/(\ell-1))=1+O(L/y).
\]
Bonferroni brackets of order $O_A(\log L)$ and the maximal prime distribution theorem at scale $x/r$ justify this model uniformly on the rough rows as in [the model check §3](audit-jordan-signal.md). In particular the factor at 2 belongs to $S$. This proves (B).

For $0<\Delta<1/2$ fixed, let
\[
 E_m'=\sup_{I'\subseteq I}
           \left|\sum_{n\in I',\ m\mid n}w_n\right|
\]
with interval supremum. Then $\sum_{m\le x^{1/2-\Delta}}E_m'\ll_{A,\Delta}xL^{-A}$ for each $A$. This uses the maximal Bombieri–Vinogradov theorem in [the preceding check §5](audit-jordan-signal.md), with prime powers removed at total cost $O(x^{1-\Delta}L^2)$. For $(m,N)=1$ the model density before division by $S$ is $(1+O(L/y))/\varphi(m)$ on the full interval coordinate, from sifting the free multiples of $m$. Bonferroni costs an arbitrarily small inverse log relative to $1/m$ and $x^{o(1)}$ endpoint error per modulus. When $(m,N)>1$ the true term is zero. Any surviving model term requires a common prime at least $y$, and such moduli have total reciprocal mass $O(L^2/y)$. Thus nonunits have the required saving as well.

Now keep any divisor coefficients $\mu(h)e^{-s t(h)}\chi_p(t(h))$ with $|\chi_p|\le1$ and $ph\le x^{1/2-\Delta}$ on their support. The variable $n=pr$ is in an interval and divisible by $ph$, including when $p\mid h$. The monotone factor $\alpha_s(t(xp/n))$ has variation at most one there. Hence the contribution against $w_{pr}$ after summation is at most a constant times
\[
 \sum_{m\le x^{1/2-\Delta}}\tau(m)E_m'
      \ll_{A,\Delta} (xL^{-A}\cdot xL^5)^{1/2}=o_\Delta(\Pi)
                  \qquad(A>7).                                         \tag{C}
\]
Use $E_m'\ll xL/m$ and $\tau^2\le\tau_4$. This is uniform for bounded coefficients fixed for each pair $p,h$, since each $p$ is a divisor of $m=ph$. A cutoff depending on $p$ and $N$ is allowed by this argument.

## 3. The reviewer's polynomial bound

Choose $\gamma<c_0<c_1<1/2-b$ with $\gamma>0$ and use one cutoff equal to one through $c_0$ and zero from $c_1$. Equation (C) applies. Extend the remaining multiplier smoothly as in the reviewed proof. With $R=1+|\xi|$ its transform is $O_{b,\gamma}((1+s)^{20}e^{-c_0s}R^{-20})$. For $n=pr$ a true row point, $x/r<2p\le p^2$ implies $\alpha_s(u)\le2s t(p)$. Put $D_\ell(R)=\min(2,Rt(\ell))$. Then
\[
 \alpha_s(u)\prod_{\ell\mid r}|1-e^{i\xi t(\ell)}|
             \le 2s\prod_{\ell\mid n}D_\ell(R).
\]
A missing factor at $p$ is at least $t(p)$, and when $p\mid r$ all divisors are already present. This comparison also works at every zero of an oscillatory factor. For $k=\#\{\ell\mid n: Rt(\ell)\le1\}$ there are at most $R$ other distinct divisors that are prime, since $\log_x\operatorname{rad}(n)\le1$. Doubling $R$ doubles all $k$ small factors, so the total cost of the slope multiplicity is at most $(R+k)2^{-k}\le R+1$ against the new product. With [the absolute majorant (A)](audit-jordan-signal.md) this gives $O(s R^{17}\Pi)$ uniformly in $d$. This calculation retains the extra factor $s$ and counts distinct prime factors only.

Integrating $R^{-3}$ and using (B), (C) and the tail estimate proves
\[
 \limsup_N |T_s-V_s|/\Pi
  \ll_{b,\gamma}s(1+s)^{20}e^{-c_0s}+O(s^2d).
\]
Send $d\downarrow0$ after $N\to\infty$. For $s\ge1$ the polynomial times $e^{-(c_0-\gamma)s}$ is at most $2^{20}(21/(e(c_0-\gamma)))^{21}$ by maximizing $s^{21}e^{-(c_0-\gamma)s}$. This gives exactly the exponential estimate under review. The argument neither replaces $T_1$ by $V_1$ nor takes a joint large-$s$, large-$N$ limit.

## 4. A sharper absolute moment at one prescribed slope

We give an independent bound sufficient for (A). Fix a prime $p\le x^b$, and let
\[
 W_{p,x}(\xi)=
 \sum_{n\in I,\ p\mid n}(a_n+b_n)
       \prod_{\ell\mid n/p}|1-e^{i\xi t(\ell)}|,\qquad
 R=1+|\xi|,\quad V=x^{.01}.
\]
The following bounds include the weights at all prime factors of $n/p$ and all repeated-prime cases:
\[
 \sup_{p\le x^b}\frac{p W_{p,x}(\xi)}{\Pi}\ll R^2,\qquad
 \limsup_{N\to\infty}\sup_{p\le x^b}\frac{p W_{p,x}(\xi)}{\Pi}
                                      \ll R^{4/\pi}.                      \tag{D}
\]
The first bound is uniform in $\xi$ at every sufficiently large even target. In the second, take the upper limit for each fixed $\xi$.

### 4.1. A fractional sieve retaining its linear exponential cost

For $e\le x^{.6663}$ and arbitrary $0\le r_\ell\le1$ for $\ell\le V$ one has
\[
 \sum_{n\in I,\ e\mid n}(a_n+b_n)
        \prod_{\substack{\ell\mid n\\\ell\le V,\ \ell\nmid e}}r_\ell
  \ll \frac{\Pi}{e}\left(\frac{e}{\varphi(e)}\right)^2
          \exp\left(\sum_{\ell\le V}\frac{r_\ell}{\ell}\right).           \tag{E}
\]
This extends the range and retains a coefficient one in the exponential compared with [the compact audit §3](audit-ford-compact.md). Write $n=ej$. For the true term require $N-ej$ to survive deterministic exclusions at primes through $V_1=V$, for the model at primes below $V_1=y$. This costs at most a constant times $\log(V_1)/S$ in either case. Drop all restrictions at primes of $e$. At each remaining prime through $V$ also exclude the zero residue of $j$ independently with probability $1-r_\ell$. Expected survival of these random restrictions produces the desired product. At an active prime denote the number of distinct forbidden residues by $\rho_\ell\le2$. It is less than $\ell$ because at 2 simultaneous exclusions coincide for even $N$.

For each realization apply the square of [jordan-tail §3](jordan-tail.md) at radius $x^{.05}$ with local probabilities $\rho_\ell/\ell$ on the active primes. The expected log divisor in the Euler weights is at most $2\log V+O(1)<.021L$, so a fixed positive mass is retained. Interval rounding costs at most $O(x^{.30})$ by the crude sixth-power bound. Indeed there are two indices $d_1,d_2\le x^{.05}$, the coefficients are bounded by $d_i$, and the residue count is at most $d_1d_2$. Even after multiplying by $O(L)$ this error is absorbed by $\Pi/e$ since $1-.6663=.3337>.30$. Thus we need only the expected Euler product.

Relative to the two ordinary Mertens products through $V$ and $V_1$, primes of $e$ cost at most $(e/\varphi(e))^2$ together. At a prime of $N$ with both possible tests the ratio is at most $(1-1/\ell)^{-1}$, costing $O(S)$ together by the singular series product. At other primes with both tests the ratio is
\[
     \frac{1-2/\ell+r_\ell/\ell}{(1-1/\ell)^2}
                 \le \exp(r_\ell/\ell+O(\ell^{-2})).
\]
With only the random test the corresponding ratio is $1+r_\ell/(\ell-1)\le\exp(r_\ell/\ell+O(\ell^{-2}))$. The constants in the square-summable errors are absolute since $0\le r_\ell\le1$. Multiplying these ratios and using $\log V=.01L$ proves (E).

### 4.2. Bounding the frequency product

Put $f_\ell=|1-e^{i\xi t(\ell)}|$ and, on $\ell\le V$, write
\[
     r_\ell=\min(1,f_\ell),\qquad v_\ell=(f_\ell-1)_+,\qquad
     f_\ell=r_\ell(1+v_\ell),\qquad r_\ell+v_\ell=f_\ell .
\]
The factors above $V$ cost at most $2^{100}$. Drop any remaining factor at $p$ at cost at most 2, covering $p\mid n/p$. For the set $\mathcal L$ of prime divisors $\ell\le V$ of $n$ other than $p$,
\[
   \prod_{\ell\in\mathcal L}(1+v_\ell)
      \le 2\!\!\sum_{\substack{h\le\sqrt x\ {\rm squarefree}\\
                           \ell\mid h\ \Rightarrow\ \ell\in\mathcal L}}
                           \prod_{\ell\mid h}v_\ell .                    \tag{F}
\]
In fact the subset law on the right before truncation has independent inclusion probabilities $v_\ell/(1+v_\ell)\le1/2$ after normalization. Couple it by uniform random variables to the law with inclusion probabilities $1/2$. For the latter at least half the subsets have product at most $\sqrt{x}$ by complement pairing, since $\prod_{\mathcal L}\ell\le x$. Decreasing inclusion probabilities can only increase the retained fraction. This proof includes the empty set.

For every contributing $h$ the condition on $n$ is $ph\mid n$ with $(p,h)=1$ and $ph\le x^{.6663}$. Apply (E) at $e=ph$ after dropping the factors $r_\ell\le1$ on $h$. The new Euler factor from summing $h$ is at most
\[
      \prod_{\ell\le V}
         \left(1+\frac{v_\ell}{\ell}(1-1/\ell)^{-2}\right)
          \ll \exp\left(\sum_{\ell\le V}v_\ell/\ell\right).
\]
Since $p/\varphi(p)\le2$, we have proved
\[
       \frac{p W_{p,x}(\xi)}{\Pi}
            \ll \exp\left(\sum_{\ell\le V}\frac{f_\ell}{\ell}\right).      \tag{G}
\]
For arbitrary $\xi$ split at $U=x^{.01/R}$. On $\ell\le U$ use $f_\ell\le R\log\ell/L$ and $\sum_{\ell\le U}\log\ell/\ell=\log U+O(1)$ for $U\ge2$. On $U<\ell\le V$ use $f_\ell\le2$ and Mertens. Together these give at most $2\log R+O(1)$ in the exponent. If $U<2$, then $R\gg L$ and the full reciprocal sum suffices.

For fixed $\xi$ the exponent tends to $\int_0^{.01}|1-e^{i\xi t}|\,dt/t$ by Mertens and the bound $|\xi|t$ at zero. For $\xi\ne0$ change variables to $v=|\xi|t$. The periodic function $2|\sin(v/2)|$ has mean $4/\pi$, and the primitive of its deviation from the mean is bounded. Partial summation from 1 onward thus bounds the integral by $(4/\pi)\log R+O(1)$ with an absolute constant. The integral is zero for $\xi=0$. This proves both assertions of (D).

## 5. A cutoff adapted to the slope

Take $s\ge4$ fixed and set $c_p=1/2-t(p)$. Let $\rho$ be a fixed smooth function with values in $[0,1]$, zero through $-1$ and one from $-1/2$ onwards. Use
\[
 \chi_p(v)=1-\rho(s(v-c_p)),\qquad
 G_{p,s}(v)=\rho(s(v-c_p))e^{-sv}.
\]
The cutoff is one near zero since $c_p\ge.3337>1/s$. On its positive support $ph\le x^{1/2-1/(2s)}$ for $v=t(h)$, so (C) holds at the fixed gap $\Delta=1/(2s)$. There is no requirement that the cutoff be independent of $p$ across terms having the same modulus.

The extension $G_{p,s}$ already decays exponentially on the right. With $\Psi(v)=\rho(v)e^{-v}$ and transform kernel $e^{-i\xi v}$,
\[
       |\widehat G_{p,s}(\xi)|=s^{-1} e^{-s c_p}|\widehat\Psi(\xi/s)|,
       \qquad |\widehat\Psi(v)|\ll(1+|v|)^{-4}.                          \tag{H}
\]
Expanding the Fourier remainder on $h\mid r$ gives exactly $\prod_{\ell\mid r}(1-e^{i\xi t(\ell)})$ by Möbius inversion. This step precedes absolute values. For $n=pr$ use $\alpha_s(u)\le\min(1,2s t(p))$. For $d<u\le b$ extend the nonnegative majorant at each $p$ to all $n\in I$ divisible by $p$. By (B), (C), (H), and $|w_n|\le a_n+b_n$, the normalized first-moment error on that truncated interval is at most
\[
 o_{s,d}(1)+O\!\left(
  e^{-s/2}\sum_{p\le x^b}\frac{\min(1,2st(p)) e^{s t(p)}}p
  \int_{\mathbb R}|\widehat\Psi(v)|
        \sup_{p'\le x^b}\frac{p' W_{p',x}(s v)}{\Pi}\,dv
                       \right).                                        \tag{I}
\]
For **fixed** $s$, the first bound in (D) gives an integrable majorant since $|\widehat\Psi(v)|(1+s|v|)^2$ is integrable. The second bound in (D) now gives an upper limit for the integral of $O(s^{4/\pi})$, with an absolute implied constant. This uses the upper-limit form of dominated convergence after fixing $s$. For the prime sum, Mertens at fixed $s$ gives the limit
\[
        \int_0^{bs}\min(1,2v)e^v\,\frac{dv}{v}\ll \frac{e^{bs}}{1+bs}.
\]
The missing small exponents cost $O_s(\epsilon)$ through $t(p)\le\epsilon$ by the prime log harmonic sum. The last bound is immediate for $bs\le1$, and follows by splitting at $bs/2$ for $bs>1$.

By [jordan-tail (2)](jordan-tail.md), the remaining $0<u\le d$ costs $O(s^2d)$. Let $d\downarrow0$ after the large-$N$ bound in (I). This proves (A) for $s\ge4$. On $1\le s<4$ the same arithmetic tail estimate through $b$ supplies the result on increasing the absolute constant. Finally $Y_s-Z_s=2(T_s-V_s)/\Pi+V_s/\Pi-M_s$, and $V_s/\Pi\to M_s$ at each fixed $s$. Both upper and lower limits transfer with the claimed precision.

The sharper frequency estimate is a paper deduction for the one-prime moment. The centered pair upper estimate remains open. No external posting, proof build or priority check is attached to this local review.

~~~json
{"verdict":"PASS","critical_errors":[],"gaps":[],"repair_hints":"","covered_scope":"Sections 4 and 5 of audit-jordan-rigidity.md, including the weighted dual cost on the two stated signal branches and the exponential first moment for fixed s on genuine reflected-prime rows. Sections 4 and 5 of this report separately derive a polynomial bound at the exponential endpoint.","residual_risk":"The marked signal retains its external inputs. No simultaneous limit with s growing with N and no centered pair upper bound is proved. The separate refinement has no independent review in this report."}
~~~
