# Independent review of the five-factor and variance addenda

12 December 2026. Reviewer spectral. The five frozen digests in audit 42 match. My assignment is the second one, covering [the positive-part addendum §6](../scout/audit-mu-window.md) by lean_check and [the transfer and Fourier addenda §§5–6](audit-ford-variance.md) by nt_scout. I checked them against [the Möbius window](../scout/mu-window.md), [the compact argument](ford-compact.md), [its scope corrections](audit-ford-compact.md), [the signed window](../scout/ford-window.md) and [the original variance argument](ford-variance.md). The variance manuscript has SHA-256 67d063402120af9d831135f142aae859fa7d956054c698643aa37bd58ba1a170.

**Pass.** The two refinements can be used together. At fixed parameters chosen as in §3, on any unbounded sequence of even misses,
\[
 \liminf \frac{Q-V}{\Pi}\ \ge\ \frac{8.41\cdot10^{-6}}{D_*},
 \qquad
 D_*=\min\{4^{\lfloor1/\eta\rfloor} V_0,\ (1-\eta)^4/\eta^5,\
                           B_{\Phi,\zeta}^2\}.                           \tag{A}
\]
All terms are evaluated with $\zeta=.1515-2\varepsilon$ and the corresponding fixed parameters. The numerator is $.0029^2$. Retaining this particular margin requires reducing the three fixed losses used in the original transfer at $.0017$. The upper bound on $Q-V$ needed to rule out misses remains open. This is a paper review with rational arithmetic, with no GRH input or formal proof.

## 1. The five-factor signs

Use $x=N/2$, $L=\log x$, $\Pi=x/(2L)$, $\nu=.1515=303/2000$ and the window $x/2<n\le x$. Write $w_n=a_n-b_n$ with both weights nonnegative. The signed identity for the prime contribution starts with $\Pi-\mathcal M_\varepsilon$ and **subtracts** the rough-composite sum of $w_n H(n)$. For the lower bound use
\[
                 -w_n H(n)=b_n H(n)-a_n H(n)\ge b_n H(n)-a_n H(n)_+ .
\]
The model retains the full signed $H$. Only the cost in the positive prime weight is replaced by the positive part.

On the limiting simplex $t_i\ge\nu$, $\sum t_i=1$, the five-factor count $R$ of pairs above $1/2$ lies between 0 and 4. Two large pairs cannot be disjoint. If there is no common vertex, a pair avoiding the common vertex of two intersecting pairs creates a triangle, which precludes any further pair. Thus $R=4$ requires a star. Off the deleted hyperplanes the singleton, pair and triple terms give $H=1-5+(10-R)-R=6-2R$. The values of $H_+$ at $R=0,1,2,3,4$ are $6,4,2,0,0$. In particular $H_+=6-2R+2\,1_{R=4}$ is a nonnegative step function on finitely many symmetric polytope regions. The fourfold upper bound in the Möbius manuscript (4) applies to that function directly. Applying it separately to the negative coefficient of $R$ would have the wrong direction.

With $dV_5=dt_1\cdots dt_4/(5!\prod t_i)$ and $J=2\int R\,dV_5$, the saving over the earlier affine upper bound is exactly
\[
 \Delta=4\int(6-3R/2-H_+)\,dV_5
      =2\int_{R\le3} R\,dV_5
      =J-8\int_{R=4}dV_5 .                                           \tag{B}
\]
The fourfold factor uses the upper estimate at fixed power loss in the distribution level, then the limsup in $x$ and finally that loss tending to zero. As in the original manuscript, at fixed $\varepsilon$ the cutoff and subset-sum bands have $O(\varepsilon)$ volume and bounded weights. Filling them back costs $O(\varepsilon\Pi)+o_\varepsilon(\Pi)$. Neither the multiplicity of the pairs nor the new step function changes this order.

For a star center $c$, $1-c>4(1/2-c)$ gives $c>1/3$. Hence every large pair having both entries at most $1/3$ contributes to the first integral in (B). For a specified pair of sum $s\in(1/2,1-3\nu]$ the allowed subinterval $[s-1/3,1/3]$ lies inside $[\nu,s-\nu]$. Integrating $dt/(t(s-t))$ gives the ratio
\[
 \frac{\log((1/3)/(s-1/3))}{\log((s-\nu)/\nu)} .
\]
It decreases, so its minimum occurs at $s=1091/2000$. For the two logarithms there, take $z=(u-1)/(u+1)$ for $u=2000/1273,788/303$, respectively. The polynomial $2\sum_{j=1,3,\dots,11}z^j/j$ is a lower bound, and adding $2 z^{13}/(13(1-z^2))$ gives an upper bound. I obtain a numerator greater than $.45177086$ and denominator below $.95576545$ by rational comparison. The ratio exceeds $.47$. The complement density $F_3(1-s)$ is nonnegative. Summing over the ten specified pairs and multiplying by $2/5!$ gives $\Delta\ge .47J$ with precisely the normalization of (B).

## 2. Numerical cross-check

I used my [previous rational trapezoid check §5](../scout/audit-ford-window.md) with $M=3{,}000{,}000$, $K=10^{16}$, $a=1515M/10000$ and the five layers through $F_5$. The formula for the propagated error there uses
\[
 E_k=k(1-k\nu)\left(E_{k-1}+\frac{\sup|F_{k-1}''|}{12M^2}\right)+1/K.
\]
This follows by bounding $k(t-k\nu)/t$ on $[k\nu,1]$ and using one-sided endpoint values on the support. At nodes I used signed 64-bit arrays for the scaled values and Python integers for products and sums. The endpoint comparisons and quadrature errors were rational. For reproducibility replace the four final integrals of that check by
\[
 B_3=1-F_3(1)/3+J_{21}(2\nu,1/2),\quad I_5=F_5(1)/120,\quad
 J=J_{23}(1/2,1-3\nu)/6,\quad C=B_3-18I_5+2J ,
\]
where $J_{ij}(s,t)=\int_s^t F_i(v)F_j(1-v)\,dv$. Reverse the two ends whenever multiplying by a negative scalar. My run gave these enclosures in units of $10^{-12}$, rounding only after each full expression.

| Term | Lower | Upper |
|---|---:|---:|
| $B_3$ | 71826861419 | 71826861599 |
| $I_5$ | 4110498104 | 4110498107 |
| $J$ | 2060914618 | 2060914667 |
| $C$ | 1959724733 | 1959725049 |

These imply the lower endpoints used by the positive-part addendum. I retain its weaker endpoints throughout the joint test,
\[
 C+\Delta\ \ge\ .001959724104+.47(.002060914525)
                    =.00292835393075 .                               \tag{C}
\]

**Separate geometric check.** One can also verify the saving directly by bounding the last term of (B). For each of five choices of star center $c\in[1/3,1-4\nu]$, the four leaves each exceed or equal $\max(\nu,1/2-c)$. Their remaining sum after this translation is
\[
 d(c)=1-c-4\max(\nu,1/2-c).
\]
At fixed $c$ their projection volume is at most $d(c)^3/6$. Each density is at most $3/(5!\nu^4)$ since $c\ge1/3$. The function $d(c)$ rises with slope 3 up to $c=1/2-\nu$ and falls with slope $-1$ thereafter. Its height is $b=1/2-3\nu$ and $\int d(c)^3\,dc=b^4/3$. Thus
\[
 \int_{R=4}dV_5\le\frac{b^4}{144\nu^4},\qquad
 C+J-\frac{8b^4}{144\nu^4}>.00356865516 .
\]
This stronger check is an additional deduction here. The verdict (A) uses only the separately audited estimate (C).

## 3. Simultaneous choice of cutoffs and fixed losses

Take $0<\varepsilon<10^{-4}$ sufficiently small, $\zeta=\nu-2\varepsilon>1/7$, $z=x^\zeta$, $D=x^{1/2-\varepsilon}$ and $Y=x^{1/2-2\varepsilon}$. The hard divisor coefficient is
\[
 \lambda(d)=\mu(d)1_{d_+\le Y}
       =\mu(d_-)\,g(d_+),\qquad g(h)=\mu(h)1_{h\le Y}.
\]
The small and large parts are relatively prime even if their own factors repeat. Fix a smooth compactly supported $\Phi$ as in the compact paper, equal to one on $[0,1/2-7\varepsilon/4]$, zero from $1/2-5\varepsilon/4$ onward and in $[0,1]$ on the positive half-line. The exponents satisfy
\[
 1/2-2\varepsilon<1/2-7\varepsilon/4
          <1/2-5\varepsilon/4<1/2-\varepsilon.
\]
Thus the smooth weight is supported below $D$, and $H_\Phi(n)=H(n)$ for $P^-(n)\ge z$ because every contributing divisor there is at most $Y$. Using the full interval of $n$,
\[
 \sum_{P^-(n)<z}w_n(H(n)-H_\Phi(n))
  =\sum_{d\le D}\lambda(d)(1-\Phi(t(d)))\sum_{d\mid n}w_n=o_\varepsilon(\Pi),
 \qquad t(d)=\log d/L.
\]
This uses the original divisor-distribution estimate on a signed sum and precedes both the small-factor and square deletions.

The compact small-factor argument applies since $\zeta>1/7$, so at most six prime factors at least $z$ occur with multiplicity and $|g|\le1$. For the small part the Fourier divisor sum gives one factor $1-e^{i\xi t(\ell)}$ for each distinct prime divisor below $z$. The proof of compact (3) then bounds deletion below $x^\eta$ by $O_\Phi(\eta x/L)$ with constant independent of $\eta$. At fixed $\eta$ repeated primes subsequently cost $O_\eta(x^{1-\eta}L)=o_\eta(\Pi)$. For squarefree $n=pr$, $p=P^-(n)<z$, one has $\lambda(pd)=-\lambda(d)$ for $d\mid r$. This gives the sign $\Phi(t(d))-\Phi(t(d)+t(p))$.

Fix $0<\eta<\zeta/2$ and then a finite mesh $\eta=u_0<\cdots<u_h=\zeta$ of width at most $\Delta_0$. The retained rough mass is $O_\eta(\Pi)$ by [the general sieve bound (A)](audit-ford-compact.md) at $e=1$. Replacing $t(p)$ by its left endpoint costs $O_{\eta,\Phi}(\Delta_0)\Pi$ by bounded derivative and $\Omega(n)\le\lfloor1/\eta\rfloor$. For a second distinct prime $p'$ in the same band use that same sieve at $e=pp'\le x^{2\zeta}<x^{.34}$, with all additional constraints imposed up to $x^{\min(.01,\eta/2)}$. This bounds the mass by $O_\eta(x/(pp'L))$. Summing over collisions uses $\sum_j\log^2(u_{j+1}/u_j)\ll_\eta\Delta_0$, with vanishing endpoint errors at fixed mesh.

One can take the following three successive loss allowances in units of $\Pi$.

| Fixed loss | Choice made to control it | Allowance |
|---|---|---:|
| Rough thin strips, including filling back | $\varepsilon$ before $\Phi$ | $.000009$ |
| Small-prime deletion | $\eta$ after $\Phi$ | $.000009$ |
| Freezing and same-band collisions together | mesh after $\eta$ | $.000009$ |

The remaining constant from (C) is at least $.00290135393075$. All vanishing errors are absorbed at sufficiently large $N$ after these choices. This uses the full constant before losses. Merely knowing a lower bound $.0029\Pi$ on the hard window would require a smaller margin after transfer. The original transfer at $.0017$ is separately valid because $.001870232-3(.00004)=.001750232$.

## 4. Complete right rows and ordered pairs

Set $X_r=x/r$, $v_r=\log X_r/L$ and discard any row with $(X_r/2,X_r]$ touching a band edge, including equality. Every lost prime lies within a factor two of a boundary $x^{u_i}$. The same general sieve with $e=p\le x^\zeta$ gives a mass $O_\eta(x/(pL))$ for each originally allowed prime $p$ on the rough support. The harmonic sum on finitely many such boundary strips is $O_{\eta,h}(1/L)$. Multiplication by $2^K$, $K=\lfloor1/\eta\rfloor$, is harmless at fixed parameters.

On each retained row $r$ the full prime interval lies inside one band with left endpoint $u=u_j$, and $r$ is squarefree with $P^-(r)\ge x^{u_{j+1}}$. In particular
\[
 x^{1-\zeta}\le r\le x^{1-\eta}/2,\qquad
 \eta\le u\le v_r\le\zeta,\qquad
 W(r)=1,\qquad P^-(r)> y=\exp(L^{1/10}).
\]
Here $W$ is the free-integer Selberg square with radius $x^\kappa$, $\kappa=\eta/2$. Let $\mathscr A$ denote the retained shell of rows and extend $A(r)=A_j(r)$ by zero elsewhere. Each row has only one band, so no partition multiplicity enters $\mathcal D_N$. The upper bound $|A(r)|\le 2^{\omega(r)}$ follows from the difference of two values in $[0,1]$.

I use $F_r,m_r,V,Q$ on all free rows as in [the variance manuscript](ford-variance.md). The model on a retained row has sum $(1+o(1))m_r$ by the small-prime progression calculation there. For the global first moment, the expansion of $W$ requires only moduli $p[d,e]\le x^{\zeta+\eta}<x^{.34}$. The multiplicity per modulus is at most $\tau^3$, absorbed by maximal divisor distribution. The complete model mass at $P^-(r)<y$ is negligible by the conditional bound in [the variance review §2](audit-ford-variance.md) since $(\log y)^2/L=o(1)$. Thus the earlier variance proof applies with the new exponent,
\[
 V/\Pi\to V_0=\log(\zeta/\eta)/\kappa,\qquad
 \sum_{r\in\mathscr R}W(r)F_r=V+o(\Pi).
\]
The diagonal is $O(L^2\sum W(r))=o(\Pi)$ from $m_r\gg_\eta x^\eta/L$. The model substitution on $\mathscr A$ alone costs $o(1)2^K V=o(\Pi)$. In particular the lower bound from the signed window and the variance expansion give
\[
 (.0029-o(1))\Pi\ \le\sum_{\mathscr A} A(r)(F_r-m_r),\qquad
 \mathcal E_N:=\sum_{\mathscr R}\frac{W(r)}{m_r}(F_r-m_r)^2
             =Q-V+o(\Pi).
\]
The sign on the linear sum comes from subtracting the boundary term in the prime lower bound. There is no factor $1/2$ on the ordered off-diagonal. Weighted Cauchy on $\mathscr A$, where $W=1$, gives
\[
 (.0029-o(1))^2\le\mathcal D_N\,\mathcal E_N/\Pi,\qquad
           \mathcal D_N=\Pi^{-1}\sum_{\mathscr A}m_r |A(r)|^2.         \tag{D}
\]

## 5. Fourier and polynomial costs

The ordinary PNT at scale $X_r\ge2x^\eta$ gives $m_r/\Pi=(1+o_\eta(1))/(r v_r)$ uniformly. The elementary bound and $W=1$ on $\mathscr A$ give $\limsup\mathcal D_N\le4^K V_0$. Alternatively, using $v_r\ge\eta$ and expanding over arbitrary subsets of primes in $[x^\eta,x^{1-\eta}]$ gives
\[
 \mathcal D_N\le\frac{1+o_\eta(1)}{\eta}
       \prod_{x^\eta\le\ell\le x^{1-\eta}}(1+4/\ell)
   =\frac{(1-\eta)^4}{\eta^5}+o_\eta(1).
\]
All primes of a retained $r$ lie in this interval. The removed restrictions occur only in a nonnegative majorant.

With $\widehat\Phi(\xi)=\int\Phi(t)e^{-i\xi t}\,dt$, inversion on the two shifted values of $\Phi$ gives
\[
 A(r)=\frac1{2\pi}\int\widehat\Phi(\xi)T_\xi(r)\,d\xi,\quad
 T_\xi(r)=(1-e^{i\xi u})\prod_{\substack{\ell\mid r\\\ell<z}}
 (1-e^{i\xi t(\ell)})\sum_{d\mid r_+}g(d)e^{i\xi t(d)}.
\]
The positive shift $+u$ in the second argument explains the positive exponential. The large sum has squared magnitude at most $4^{\omega(r_+)}$ on the squarefree support. The shift factor satisfies
\[
 \frac{|1-e^{i\xi u}|^2}{v_r}
 \le \min(\xi^2u,4/u)
 \le M(\xi):=\min(\zeta\xi^2,2|\xi|).
\]
The second entry uses the geometric mean of $\xi^2u$ and $4/u$. Removing restrictions **after** this bound and after squaring gives
\[
 \sum_{r\in\mathscr A}\frac{m_r}{\Pi}|T_\xi(r)|^2
 \le (1+o_\eta(1))M(\xi)
   \prod_{x^\eta\le\ell<z}
     \left(1+\frac{2-2\cos(\xi t(\ell))}{\ell}\right)
   \prod_{z\le\ell\le x}(1+4/\ell).
\]
The $o_\eta(1)$ from the prime count is uniform in $\xi$. At each fixed $\xi$ the products tend to
\[
 \zeta^{-4}\exp\left(\int_\eta^\zeta
       (2-2\cos(\xi t))\frac{dt}{t}\right)
 \le\zeta^{-4}e^{I(\zeta|\xi|)},\qquad
 I(s)=\int_0^s(2-2\cos t)\frac{dt}{t}.
\]
This follows by Mertens on fixed prime-exponent intervals and a squared reciprocal error tending to zero. Both products together are bounded by $O_\eta(1)$ uniformly in $\xi$. Apply Minkowski in the weighted Euclidean space, then dominated convergence to the square root of the displayed majorant multiplied by $|\widehat\Phi|$. This proves
\[
 \limsup\mathcal D_N\le
 \left(\frac1{2\pi\zeta^2}\int_{\mathbb R}
    |\widehat\Phi(\xi)|\sqrt{M(\xi)}\,e^{I(\zeta|\xi|)/2}\,d\xi\right)^2
 =B_{\Phi,\zeta}^2 .
\]
Near zero $I(s)\le s^2/2$ and above one $I(s)\le1/2+4\log s$. The final expression is finite by rapid decay of $\widehat\Phi$ and positive since $\Phi$ is nonzero. No uniform rate for $\eta\downarrow0$ or narrowing the smoothing transition is asserted.

All three upper bounds apply to the same $\mathcal D_N$ and the same fixed choices, so their minimum is valid. Taking the liminf in (D) gives (A) since $D_*>0$ and $\mathcal E_N\ge0$. Choosing a smaller upper threshold than (A) on all sufficiently large candidate misses would be sufficient. The argument supplies no such upper threshold.
