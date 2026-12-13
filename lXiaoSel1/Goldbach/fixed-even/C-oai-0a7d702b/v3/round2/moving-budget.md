# The moving-modulus budget after two Cauchy inequalities

Astra, lean_check, batch 42, 12 December 2026. All five frozen inputs matched. The [proposal](../scout/three-sevenths-proposal.md) has SHA-256 90733bdf9c55972ed874bca8a8de4238948dbf6826af844c28d058779e8e7109. This is an independent **conditional** derivation. It gives the transfer and exponents assuming the mixed-cusp estimate (M). It does not prove (M) or invoke a fixed-residue theorem for the moving integer $A=N=2x$. Compare Li, lines 3490–3900. The large-residue phase is retained here.

## 1. Conclusion and assumptions

Use $P=x^p,\ M\asymp x/P,\ T=x^t,\ Q=x^{d-t}$ up to fixed factors, $n\asymp P,\ m\asymp M,\ s\asymp T$ prime, $q\asymp Q$ an integer, $(qs,A)=1$. Take independent unit-bounded arrays $\alpha_n,\beta_m,\gamma_s,\lambda_q$. Constant multiples are harmless. Assume that $\alpha_n$ is supported on integers with all prime factors at least $x^{.06760}$ and has uniform Siegel–Walfisz estimates including the auxiliary exclusion integer, for instance the form in K5 lines 1633–1654. It suffices to have the class estimate to arbitrary log powers for polylogarithmic moduli with one fixed divisor-power loss on the exclusion integer. The bounded convolutions of two or three prime intervals in [the application](vanishing-four.md) satisfy this by fixing all but one prime as in [the grouped-product check](audit-four-small.md).

Conditional on (M) as specified in §5, for every fixed $B>0$ we obtain
\[
 \sum_{n,m,q,s}\alpha_n\beta_m\lambda_q\gamma_s
 \left(1_{mn\equiv A\bmod qs}-
          \frac{1_{(mn,qs)=1}}{\varphi(qs)}\right)
 \ll_B x(\log x)^{-B}.
\]
This holds throughout each closed range below with $.500001\le d\le .547$ and $.5-t/2-.00002\le p$.

| Choice | $t$ | Upper $p$ | Auxiliary exponent $a$ |
|---|---|---:|---:|
| I | $[.14868,.151]$ | $.435$ | $.026$ |
| II | $[.14868,.156]$ | $.438$ | $p-.401$ |

The original small factor of size at most $x^{.027}$ stays inside $q$, together with the other two large modulus primes. In separated boxes those primes are recoverable and the cofactor is then unique. Arbitrary joint dependence between the coefficients of $q$ and $s$ is outside this claim. Uniformity holds on proportional intervals and for arrays cut to shorter intervals when the SW constants remain uniform. A fixed power of $\log x$ in the number of independent boxes can be paid by increasing the requested saving.

Write $E=x^a$. Choose a **single** prime $\ell\asymp E$ with $\ell\nmid A$. There are enough by the prime number theorem. In choice II, $E=P/x^{.401}$ uses only the fixed $n$ scale before any summation or Cauchy inequality. Never pick a different $\ell$ for different $n$ inside one dyad. Since $.02098\le a\le .037$, every $n$ is a unit modulo $\ell$ and $s\ne\ell$. The original cofactor could contain $\ell$. Removing the entire subarray $\ell\mid q$ costs $O(x^{1+o(1)}/E)$ for incidence and main term separately. Indeed there are $O(Q/E)$ such $q$, each incidence at fixed $n,s,q$ has $O(M/(QT))$ possible $m$ since $M\gg QT$, and $1/\varphi(qs)\ll x^{o(1)}/(QT)$. This removal depends only on $q$ and the external dyad. No average over auxiliary primes occurs.

## 2. Reduction to a centered progression

Separate the part
\[
 \mathcal D=\sum_{n,m,q,s}\alpha_n\beta_m\lambda_q\gamma_s\,1_{(n,s)=1}
 \left(1_{mn\equiv A\bmod qs}-\frac{1_{mn\equiv A\bmod q}}s\right).
\]
The rest equals, to $O(x^{1+o(1)}/T)$, the $q$-only discrepancy multiplied by $\sum_s\gamma_s/s$. For $(q,s)=1$ use $1/(s-1)=1/s+O(1/s^2)$ and discard the multiples of $s$ in $n$ or $m$ in the local main term. The analogous loss on the $q$ incidence from $s\mid n$ follows by counting $O(P/T)$ such $n$ per $s$ and $O(M/Q)$ possibilities for $m$. If needed, pairs $s\mid q$ cost $O(x^{1+o(1)}/T)$ directly in each expression by $O(Q/T)$ choices of $q$ for fixed $s$. Thus one keeps the full product of the two arrays in $\mathcal D$.

For the $q$ discrepancy apply character orthogonality and split nonprincipal characters by primitive conductor $k\mid q$. For $k\le(\log x)^R$ the $n$ sum is $\ll_B kP\tau(q)^{C_0}(\log x)^{-B}$ by SW with exclusion $q$, since the nonprincipal character sums to zero over reduced classes. Their number costs a fixed log power and $\sum_{q\asymp Q}\tau(q)^{C_0}/\varphi(q)$ also costs only a fixed log power. For $k\asymp K>(\log x)^R$ set $q=bk$. At fixed $b$ use primitive character sums of the original arrays cut by coprimality to $b$. Cauchy and the multiplicative large sieve give a bound, divided by $PM$ and up to a fixed log power, of
\[
  \frac{\sqrt{(P+K^2)(M+K^2)}}{K\sqrt{PM}}
  \ll K^{-1}+P^{-1/2}+M^{-1/2}+K/\sqrt{PM}.
\]
Here the number of $b$ is $O(Q/K)$ and the character normalization is $O((\log x)^{O(1)}/Q)$. As $Q\ll x^{.39832}$ this suffices for any log saving by choosing $R$ first and then the small-conductor SW accuracy.

Remove $n\mid A$ from $\mathcal D$ for $O(Mx^{o(1)})$ by incidence counting and $\tau(A)=x^{o(1)}$. This matters on extending the $m$ interval. Write
\[
 F\asymp P/(QE),\quad H\asymp QT^2/M,\qquad
 f_0=p-d+t-a,\quad h_0=p+d+t-1,\quad g=t-h_0=1-p-d,\quad D=2p+t-1 .
\]
Thus $F,H$ have exponents $f_0,h_0$. In both ranges $0<f_0<.0676$, $0<h_0<t$ and $d+a>p$ with fixed margins. In particular $M/(QT)=x^{g+o(1)}$. Fixed endpoint factors are harmless.

## 3. First dispersion, repeated prime and zero mode

Apply Cauchy to $\mathcal D$ over $(q,m,n\bmod\ell)$, at cost $O(QME)$ in the square. Extend the $m$ sum with a nonnegative fixed smooth majorant and keep $q$ restricted by $(q,A\ell)=1$. Its weight can be left outside the next inner sum. The target scale of the first second moment is
\[
 W_0=MP^2/(QE),\qquad QMEW_0=(MP)^2 .
\]
On expansion, $n_i$ are units modulo $q s_i$ and $n_1\equiv n_2\bmod q\ell$. For equal $n_i$ the sum of absolute incident prime weights is at most $\tau(|mn-A|)$ because $mn\ne A$. The remaining centered sum is bounded by $\sum_s1/s=O(1)$. Summing only on $mn\equiv A\bmod q$ costs $O(MP x^{o(1)})$, a ratio $x^{-f_0+o(1)}$.

For unequal $n_i$, write $n_1-n_2=q\ell f$, $0<|f|\ll F$. Their common divisor must divide $f$ by the unit conditions, hence they are coprime by the prime-factor floor. If $s_1=s_2$ a double incidence would require $q\ell s_1\mid n_1-n_2$, impossible. The two cross terms and the product of centers cost $O(W_0/T)$ using $O(P^2/(QE))$ pairs per $q$, $O(M/(QT))$ single-incidence choices at fixed prime and $O(M/Q)$ choices for the center.

When $s_1\ne s_2$, the double congruence gives one class modulo $q s_1s_2$, even if $q$ shares one of the two primes. The two moduli have gcd $q$. The zero Fourier modes have common magnitude proportional to $1/(q s_1s_2)$ and signs $+,-,-,+$. The nonzero modes of either single incidence or the center are negligible to arbitrary powers by smooth Poisson since $M/(QT)\gg x^{.015}$. For the double progression take $1\le |h|\ll Hx^\epsilon$ up to a negligible tail. Its phase is
\[
 \mathrm e_{n_1s_2}\!\left(Ah\ell f\overline{n_2s_1}\right)
 \mathrm e\!\left(\frac{Ah}{q s_1s_2n_1}\right).
\]
Indeed write $m=(A+b q s_1)/n_1$. The other incidence requires $b s_1 n_2\equiv A\ell f\bmod n_1s_2$, which also ensures integrality of $m$. This allows $(n_1,s_2)>1$. The second phase is generally of order one in its argument. Keep it. Its scaled derivatives and those of the smooth Poisson weight through each fixed order cost $x^{O(\epsilon)}$ since $A\asymp PM$. On proportional boxes Fourier inversion in scaled $q,n_1,s_1,s_2,h$ gives separated weights with total cost $x^{O(\epsilon)}$ by integration by parts. This separation is done before replacing $q$ by the quotient, avoiding derivatives in a difference of close $n_i$. For signed $h$ one can use a smooth cutoff of scale $Hx^\epsilon$ and put $h\ne0$ into the discrete coefficient.

## 4. Second Cauchy, repeated labels and the Ramanujan mode

Use Cauchy over $(n_1,n_2,f,s_2)$. Before enlargement there are $O(x^{o(1)}P^2T/E)$ choices, since each unequal pair with $n_1\equiv n_2\bmod\ell$ gives only divisor-many $f$. The quotient $q$ and its masks are outside the inner sum over $s_1,h$. The off-diagonal first moment is bounded by
\[
 x^{O(\epsilon)+o(1)}\frac M{QT^2}
         (P^2T/E)^{1/2}Z^{1/2},\qquad Z_0=P^2T^3/E .
\]
With $Z=Z_0$ this is the scale $W_0$. Enlarge the nonnegative square over $n_1,n_2$ with fixed smooth majorants, keeping $(n_1,n_2)=1$, $n_1\equiv n_2\bmod\ell$, $(n_1,\ell)=1$, $(n_2,s_2)=1$ and the independent $0<|f|\ll F$. The inner restriction is $s_1\ne s_2$, $(s_1,n_1)=1$.

Set $s=s_2$. For different inner primes put $j=2,\ r=s_1s_1',\ \Delta=h s_1'-h's_1$. For equal primes put $j=1,\ r=s_1,\ \Delta=h-h'$. Thus in both cases $r\asymp T^j$ is squarefree. The phase is $\mathrm e_{n_1s}(A\ell f\Delta\overline{r n_2})$ with $(r n_2,n_1s)=1$. The only $\Delta=0$ terms have equal primes and equal frequencies since $2Hx^\epsilon<\min s_i$. They cost $O(x^{O(\epsilon)}T^2HFP^2/E)$. Relative to $Z_0$ this is $FH/T$ of exponent $D-a$.

For $\Delta\ne0$, write $c=n_1s$ and use smooth Poisson in $n_2\equiv n_1\bmod\ell$. Its prefactor is $P/(\ell c)\asymp 1/(ET)$, and its length is $L_0\asymp ET$ before enlargement. With $S(b,k;c)=\sum_{z\bmod c}^*\mathrm e_c(b\bar z+kz)$, the complete factor is
\[
 \mathrm e_{\ell}(k\bar s) S(A\ell f\Delta\bar r,k\bar\ell;c)
 =\mathrm e_{\ell}(k\bar s) S(A f\Delta\bar r,k;c).
\]
The first phase uses $n_1\bar c\equiv\bar s\bmod\ell$. The equality follows by rescaling the summation unit. Only now replace the mask $s\mid c,\ \ell\nmid c$ by $1_{s\mid c}-1_{s\ell\mid c}$ in the final expression. There is no inverse of $\ell$ modulo $c$ left in the extended sum.

At $k=0$ take the absolute Ramanujan bound $(A f\Delta,c)$. At fixed $f,h,h',s_1,s_1'$ the nonzero integer $z=A f\Delta$ is independent of $s$. The sum over $n_1$ is at most $O(P\tau(|z|)(z,s))$ and $\sum_{s\asymp T}(z,s)\ll T\tau(|z|)$ by divisor summation. Thus the mode costs $x^{O(\epsilon)+o(1)}PT^j F H^2/E$ with ratio to $Z_0$ of exponent $f_0+2h_0-p+(j-3)t$. This covers all $H^2$ ordered frequency pairs also in the repetition case.

## 5. What (M) must deliver and both endpoints

At fixed $r,s$ put $u=s$ or $s\ell$, $C=PT$, $v=|f\Delta|\asymp V$, $|k|\asymp L$. The required estimate is precisely for a smooth sum of $S(A v\bar r,\pm k;c)$ on $c\asymp C,\ u\mid c,\ (c,r)=1$ with separate coefficients $a_v,b_k$, $|b_k|\le1$. Its required upper bound from the proposal is
\[
 x^{o(1)} C\sqrt r\,\|a\|_2\sqrt L
 (1+\sqrt A/(ru))^{1/2}(1+VL/(ru))^{1/2}
 (1+C^2r/(A VL))^{7/64}.                                      \tag{M}
\]
A small adjustable power loss in place of $x^{o(1)}$ suffices. Here $ru$ is squarefree, $(A,ru)=1$, and the phase depending on $\ell,s,k$ is part of $b_k$. No condition $(v,A)=1$ or $(vk,ru)=1$ may be assumed. The smooth factors left are the majorant at $c/(sP)$, the reciprocal of $c/C$ and the transform at $kP/(\ell c)$, with fixed dyadic cutoffs. The two Poisson enlargements by $x^\epsilon$ allow fixed-order derivatives at cost $x^{O(\epsilon)}$ and negligible tails by arbitrary fixed higher orders. Write
\[
 V_j=FH T^{j-1},\qquad L_0=ET,\qquad
 \log_x V_j=2p+(j+1)t-1-a+O(1/\log x).
\]
Then $V\ll V_jx^\epsilon,\ L\ll L_0x^\epsilon$ and $A V_jL_0\asymp C^2T^j$. Thus (M) is needed only up to $AVL/(C^2r)\ll x^{2\epsilon}$ with both signs.

At fixed distinct primes and ordering, $\Delta$ determines $h,h'$ by reduction modulo the two primes and $2Hx^\epsilon<\min s_i$. Given $v$, there are divisor-many choices for $f$ and $\Delta$, and $r$ gives at most two orders. When $j=1$, each $\Delta=h-h'$ has $O(Hx^\epsilon)$ realizations. Thus, after sign splitting, at each $r,s$ the squared coefficient norm is at most $x^{O(\epsilon)+o(1)}W_j(V)$ with
\[
 W_2(V)=\min(FH^2,V),\qquad W_1(V)=H^2\min(FH,V).
\]
The second bound uses **both** the possible $H$ multiplicity and the shorter support. There are $O(T^{j+1})$ choices of $r,s$. Multiplying (M) by this count and $1/(ET)$, then dividing by $Z_0$ and squaring, gives up to the adjustable losses
\[
 \left(\frac{Z_j(V,L)}{Z_0}\right)^2
 \ll \frac{T^{3j-4}W_j(V)L}{P^2}
   (1+\sqrt A/(ru))(1+VL/(ru))
   \left(\frac{V_j L_0}{VL}\right)^{7/32}.
\]
One may clip the enlarged endpoints to $V_j,L_0$ in exponent calculations at a further $x^{O(\epsilon)}$ cost. Write $\theta=7/32$, $\lambda=0$ for $u=s$ and $\lambda=a$ for $u=s\ell$. The dependence on $L$ is increasing because $1-\theta>0$. Hence use $L=L_0$ for all $V$. For $j=1$ the same argument gives $V=V_1$. For $j=2$ growth holds up to $V_*=FH^2$, and from there the expression is a positive combination of $V^{-\theta}$ and $V^{1-\theta}$, convex in $\log V$. Its maximum lies at $V_*$ or $V_2$. The ratio $V_2/V_*=T/H$ has exponent $g$.

With $[w]_+=\max(0,w)$ the exact upper exponents for these squared ratios are
\[
\begin{aligned}
 b_1&=2p+2d+4t-3+[.5-2t-\lambda]_+,\\
 b_2&=p+d+6t-2+[.5-3t-\lambda]_+,\\
 R_1&=b_1+[D-\lambda]_+,\\
 R_2&=b_2+[D-\lambda]_+,\\
 R_*&=b_2+\theta g+[D-g-\lambda]_+.
\end{aligned}
\]
The maximum over both levels is at $\lambda=0$. In these ranges $\max(R_2,R_*)$ there simplifies to $p+d+3t-1.5+\max(D,\theta g)$. Replacing the local density factor by its top value at the breakpoint would waste part of the margin.

## 6. Endpoints, rate and range limits

All bounds below omit the arbitrarily small power losses. Columns I and II use the ranges of §1 with all three moving coordinates correlated as stated there. The entries for $k=0$ and $\Delta=0$ are exponents relative to $Z_0$, without squaring.

| Quantity | I | II |
|---|---:|---:|
| $d-t$ | $.349001$ to $.398320$ | $.344001$ to $.398320$ |
| $f_0$ | $.001320$ to $.059999$ | $.002680$ to $.056999$ |
| $h_0$ | $.074321$ to $.133000$ | $.074321$ to $.141000$ |
| least $g$ | $.018$ | $.015$ |
| least $d+a-p$ | $.091001$ | $.099001$ |
| largest $D-a$ | $-.005$ | $-.005$ |
| largest $k=0,\ j=2$ | $-.307$ | $-.302$ |
| largest $k=0,\ j=1$ | $-.458$ | $-.458$ |
| exponent of $L_0$ | $.174680$ to $.177000$ | $.173320$ to $.193000$ |
| exponent of $V_1$ | $.122640$ to $.146000$ | $.124000$ to $.151000$ |
| exponent of $V_*$ | $.196961$ to $.279000$ | $.198321$ to $.292000$ |
| exponent of $V_2$ | $.271320$ to $.297000$ | $.272680$ to $.307000$ |

The following are the maxima of each **squared** spectral ratio.

| Range | $u$ | $R_1$ | $R_*$ | $R_2$ |
|---|---|---:|---:|---:|
| I | $s$ | $-.213$ | $-.0580625$ | $-.044$ |
| I | $s\ell$ | $-.260$ | $-.0870625$ | $-.091$ |
| II | $s$ | $-.186$ | $-.02671875$ | $-.015$ |
| II | $s\ell$ | $-.255$ | $-.07571875$ | $-.079$ |

Each expression is affine or convex piecewise affine, so it suffices for maxima to test the eight vertices of the corresponding prism. In II, $3t+a$ can reach $.505$ and the positive part in $b_2$ is essential. This integer calculation uses units of $10^{-6}$.

~~~python
from fractions import Fraction as F
from itertools import product
for adaptive in (False,True):
    rows=[]
    for t,d in product((148680,156000 if adaptive else 151000),(500001,547000)):
        for p in (499980-t//2,438000 if adaptive else 435000):
            a=p-401000 if adaptive else 26000
            f=p-d+t-a
            h=p+d+t-1000000
            g=t-h
            D=2*p+t-1000000
            assert 0<f<67600 and 0<h<t and D<a and d+a>p
            row=[]
            for l in (0,a):
                b1=2*p+2*d+4*t-3000000+max(0,500000-2*t-l)
                b2=p+d+6*t-2000000+max(0,500000-3*t-l)
                row.extend((b1+max(0,D-l),b2+F(7,32)*g+max(0,D-g-l),
                            b2+max(0,D-l)))
            rows.append(row)
    print([max(col) for col in zip(*rows)])
~~~

For the final centered sum $\mathcal D$, the exponent savings from the first diagonal, $\Delta=0$, and a negative squared spectral ratio $R$ are respectively $f_0/2$, $(a-D)/4$, and $-R/8$ before small losses. Thus (M) with sufficiently small losses permits fixed power savings on $\mathcal D$, for example $.0005$ in I and $.001$ in II. The SW step only gives arbitrary logarithmic savings on the original discrepancy. In II an additional loss $x^\xi$ in the unsquared (M) would still give some power saving if $2\xi<.015$ with room for all other losses.

Holding other endpoints fixed and demanding a uniform strict power margin gives the following **limits of this calculation**.

* In I raising the upper $p$ alone requires $p<.4375$ from $D<a$. Raising the upper $d$ alone requires $d<.54832$ from $f_0>0$ at the moving lower $p$.
* In II raising the upper $p$ alone requires $p<.443$. At $.443$ both $D-a$ and the top $3p+d+4t-2.5$ reach zero. Raising the upper $d$ alone requires $d<.54968$ since $f_0=.401-d+t$. Raising only the upper $t$ gives $t<.15975$ from the top spectral exponent. The other displayed inequalities stay strict up to each such separate limiting value, except at the stated ties.

No extension of the separate ABL, K5, combinatorial or sieve inputs is implicit in these endpoint tests. The outer proof still needs a uniform mixed-cusp estimate with precisely the support and smoothness used in §5.
