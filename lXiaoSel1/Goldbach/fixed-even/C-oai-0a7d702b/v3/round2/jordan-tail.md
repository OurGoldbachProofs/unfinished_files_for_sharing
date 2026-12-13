RIGOROUS_PARTIAL_RESULT

# Jordan weights on all slope scales

12 December 2026. Author synthesis_audit for batch 47, SHA-256 b3b80142fbbdab40cfe28e0737ea61d433005199e21cfc440ec280742b5307cf. Resumed under batch 49, SHA-256 a9c9dafd6d5abf300d281213854c3fcc535843800f14f0b55172e919506567e9. All four prior and eleven current bound input digests matched. The argument uses no two-slope dispersion estimate or four-mark premise. This paper concerns genuine reflected primes at each sufficiently large even integer. It gives an arithmetic mass, uniform short-slope estimates, and an upper bound for each fixed real $s\ge1$.

## 1. Statistic and conclusions

Use the rows of [scale-pairs §1](scale-pairs.md). Write $N=2x,\ L=\log x,\ \Pi=x/(2L)$ and $S=S(N)=2C_2\prod_{\ell\mid N,\ \ell>2}(\ell-1)/(\ell-2)$, where $C_2=\prod_{\ell>2}(1-1/(\ell-1)^2)$ and $\ell$ ranges over primes. For $x/2<n\le x$ put $a_n=1_{\mathbb P}(N-n)\log(N-n)/S$. Take $X_r=x/r$, $u=\log X_r/L$, $0<u\le\nu\le .1663$, and
\[
 \mathcal P_r=(X_r/2,X_r]\cap\mathbb P,\qquad
 m_r=\#\mathcal P_r,\qquad F_r=\sum_{p\in\mathcal P_r}a_{pr}.
\]
Rows with $m_r=0$ are omitted. With $\alpha=s/L$ define
\[
 B_s(u)=1-e^{-su},\qquad J_s(r)=\prod_{\ell\mid r}(1-\ell^{-\alpha}),
 \qquad A_s(r)=B_s(u)J_s(r).
\]
Only distinct prime factors enter. For an interval $I\subseteq(0,\nu]$ let
\[
 V_s(I)=\sum_{u\in I} A_s(r)m_r,\qquad
 T_s(I)=\sum_{u\in I} A_s(r)F_r,\qquad
 Q_s(I)=\sum_{u\in I}\frac{A_s(r)}{m_r}
       \sum_{\substack{p,q\in\mathcal P_r\\p\ne q}} a_{pr}a_{qr}.
\]
The outer sums are over integer rows, and the pairs are ordered. Drop the argument for $I=(0,\nu]$. For each fixed $s,\nu$,
\[
             \frac{V_s}{\Pi}\longrightarrow
       M_s(\nu)=s\int_0^\nu(1-e^{-st})\,\frac{dt}{t}.                     \tag{1}
\]
Uniformly for all $s\ge1$ and $0\le\eta\le\nu\le .1663$, with an absolute implied constant,
\[
 \frac{V_s((0,\eta])+T_s((0,\eta])+Q_s((0,\eta])}{\Pi}
                  \ll s^2\eta .                                         \tag{2}
\]
In particular the choice $\eta=s^{-24}\le\nu$ costs $O(s^{-22})$. The numerator in (2) can be restricted to any subsets with the original weights and denominators.

Set $K=4$ classically or $K=K_0<3.442001717036$ taking [Karalis–Cleveland Proposition 5.3](https://zenodo.org/records/24956994/files/A-prime-plus-a-product-of-two-or-three-large-primes.pdf#page=12) as external input, with the constant from [the preceding review §4](audit-scale-tail.md). For $0\le t\le\nu$ write
\[
 \rho(t)=\tfrac14-\tfrac t2,\qquad
 H_{s,K}(t)=\min\left\{K,\frac1{1-e^{-s\rho(t)}}\right\}.
\]
For each fixed $s\ge1,\ 0<\nu\le .1663$,
\[
 \begin{aligned}
 \limsup_{N\to\infty,\ 2\mid N}\frac{T_s}{\Pi}
   &\le s\int_0^\nu H_{s,K}(t)B_s(t)\,\frac{dt}{t},\\
 \limsup_{N\to\infty,\ 2\mid N}\frac{Q_s}{V_s}
   &\le K\frac{s}{M_s(\nu)}\int_0^\nu H_{s,K}(t)B_s(t)\,\frac{dt}{t}
      \le K\min\left\{K,\frac1{1-e^{-s\rho(\nu)}}\right\}.              \tag{3}
 \end{aligned}
\]
Thus the simpler bound $K^2$ always holds. At large fixed $s$ the stronger bound is $K+O(e^{-.16685s})$ since $\rho(.1663)=.16685$. No lower bound or first-moment asymptotic for genuine primes is assumed. In particular the limit claim in (1) is for $V_s$. Equations (1) and (2) do not use the preprint. For the experiment in [jordan-first-pairs §1](jordan-first-pairs.md) replace the upper endpoint $\nu$ here by its $\zeta$. Choosing $u<\zeta$ changes each sum by at most $O(x^\zeta L^2)=o(\Pi)$, because there is at most one integer row at equality and $m_r\le x^\zeta$ there. This comparison uses only the definition of that statistic.

## 2. Arithmetic mass

For $x^{.4}\le Y\le x$ and arbitrary fixed $A>0$ one has
\[
       \sum_{r\le Y}J_s(r)=\frac{Y}{\zeta(1+\alpha)}+O_A(YL^{-A})          \tag{4}
\]
uniformly in $\alpha=s/L>0$. Use $J_s(r)=\sum_{d\mid r}\mu(d)d^{-\alpha}$ and split at $D=\sqrt Y$. For $d\le D$ integer counting costs $O(D)$ in total. The missing main series beyond $D$ is $O_A(L^{-A})$ by partial summation from $\sum_{d\le t}\mu(d)\ll_A t(\log t)^{-A-3}$, for example [Lee and Leong, Theorem 1.1](https://arxiv.org/pdf/2208.06141v4#page=1). One can first estimate all partial sums of $\mu(d)/d$ past $D$ and then insert the decreasing factor $d^{-\alpha}\le1$. For the actual terms with $d>D$, write $r=kd$ and sum over $k\le Y/D$. For each $k$, the sum on $D<d\le Y/k$ is $O_A((Y/k)L^{-A-3})$ by the same bound and monotonicity. This proves (4), including its uniformity. In particular $\sum_{r\le Y}J_s(r)\ll sY/L$ for $s\ge1$, since $\zeta(1+\alpha)\ge1/\alpha$.

For a fixed interval $I=(a,c]$ with $0<a<c\le\nu$ put
\[
       I_p=[x^{1-c},x^{1-a})\cap (x/(2p),x/p].
\]
Interchange $p,r$ and use partial summation in (4) on $I_p$. The function $B_s(\log_x(x/r))$ is monotone of variation at most one. The error summed over $x^a/2<p\le x^c$ is $O_{a,A}(xL^{-A})$, by the bounded harmonic prime sum there. Endpoints of real intervals use either one-sided limit of the counting function. Since $1/\zeta(1+s/L)=s/L+O_s(L^{-2})$ for fixed $s$,
\[
 V_s(I)=\frac{s}{L}\sum_p\int_{I_p} B_s(\log_x(x/r))\,dr+o_{s,a}(\Pi)
        =\left(s\int_a^c B_s(t)\frac{dt}{t}+o_{s,a}(1)\right)\Pi.           \tag{5}
\]
Indeed the integral sum equals the integral in $r$ of $B_s(u)m_r$ with $m_r$ defined for real $r$ by the same prime window. The prime number theorem gives $m_r=(1+o_a(1))X_r/(2\log X_r)$ uniformly. Substitute $dr/r=-L\,du$.

For the small end use slabs $P<X_r\le2P$ with $P=1,2,4,\ldots$, clipping the last slab at $x^\eta$. Each contributes at most
\[
  \frac{s\log(2P)}{L}\frac{O(P)}{\log(2P)}
       \sum_{r\le x/P}J_s(r)\ll s^2x/L^2
\]
to $V_s$. A nonempty tail has $\eta L\ge\log2$, so its slab count is $O(\eta L)$. This proves the mass part of (2). Send $a\downarrow0$ after the large-$x$ limit in (5) to obtain (1). The density $sB_s(t)/t$ extends to $s^2$ at zero.

## 3. A randomized divisibility sieve for short slopes

We use a finite square calculation. If local hits at a finite set of primes are independent of each other with probabilities $0<h_\ell<1$, put $g_\ell=h_\ell/(1-h_\ell)$ and extend $g,h$ multiplicatively to squarefree supported indices. Let
\[
 G_D=\sum_{d\le D}g(d),\qquad
 \lambda_d=\frac{\mu(d)}{G_D}\prod_{\ell\mid d}(1+g_\ell)
                    \sum_{\substack{b\le D/d\\(b,d)=1}}g(b)
                  \quad(d\le D).
\]
All sums use the stated support. Then $\lambda_1=1,\ |\lambda_d|\le1$ by adjoining divisors of $d$ injectively to $b$ inside $G_D$. The square
\[
 \left(\sum_{d\le D}\lambda_d\prod_{\ell\mid d}1_{\ell\ {\rm hit}}\right)^2
\]
majorizes survival pointwise, and its independent mean is $1/G_D$. Indeed $\sum_{a\mid d,\ d\le D}\lambda_d h(d)=\mu(a)g(a)/G_D$ by divisor inversion. Expanding $1/h((d,e))=\sum_{a\mid(d,e)}1/g(a)$ in the mean of the square gives the assertion.

Take $k=1$ or $2$ distinct prime slopes $p_i\le 2x^\nu$. On a real interval $D_r$ of length $H$ where $x/2<p_i r\le x$ for all $i$, define $\mathcal H_1=1$ and
\[
   \mathcal H_2=\prod_{\substack{\ell\mid p_1-p_2\\\ell\ge5}}
                     (1+5/\ell).
\]
Then uniformly
\[
 \sum_{r\in D_r}J_s(r)\prod_{i=1}^k1_{\mathbb P}(N-p_i r)
   \ll H\,\frac{s S^k}{L^{k+1}}\mathcal H_k
                   +x^{.20+o(1)}.                                       \tag{6}
\]
If any $p_i\mid N$ there are no hits of the required primality conditions since $x>p_i$. This removes slope 2. It also suffices to estimate the case $(p_1\cdots p_k,N)=1$. An even $r$ gives no genuine term.

Put $z=x^{.01}, D=x^{.10}$. At each prime $5\le\ell<z$ other than the slopes, independently activate the exclusion of $r\equiv0\bmod\ell$ with probability $\ell^{-\alpha}$. Always exclude all roots of $N-p_i r\bmod\ell$. A local hit means that at least one of these exclusions occurs. The expectation of survival over activations majorizes the summand of (6), because a genuine reflected prime exceeds $z$ and unused factors of $J_s$ are at most one. In the complete residue mean, averaging both residues and activations, the hit probabilities are
\[
 h_\ell=
 \begin{cases}
 1/\ell & \ell\mid N,\\
 (1+\ell^{-\alpha})/\ell & k=2,\ \ell\nmid N,\ \ell\mid p_1-p_2,\\
 (k+\ell^{-\alpha})/\ell &\text{otherwise}.
 \end{cases}
\]
The first case retains the common zero root, regardless of activation. Omitting this case entirely could lose a factor growing with $N$. The other roots are nonzero, with a collision exactly as displayed. The square above uses these averaged probabilities, with one coefficient list independent of the activation outcomes.

Normalize $\prod_{\ell}(1+g_\ell)$ as the law of a squarefree integer with inclusion probabilities $h_\ell$. Its expected logarithm is at most $3\sum_{\ell<z}\log\ell/\ell\le3\log z+O(1)$. Markov gives $1/G_D\ll\prod_\ell(1-h_\ell)$ since $\log D=10\log z$. For the generic product over all $5\le\ell<z$,
\[
 \begin{aligned}
 \prod_\ell\left(1-\frac{k+\ell^{-\alpha}}{\ell}\right)
 &\ll L^{-k-1}\exp\left(\sum_\ell\frac{1-\ell^{-\alpha}}{\ell-k-1}\right)
 \ll s L^{-k-1}.
 \end{aligned}
\]
In the exponential one may replace the denominator by $\ell$ at cost $O(1)$ in the sum. For $s\le L$, use $1-\ell^{-\alpha}\le\alpha\log\ell$ through $x^{1/s}$ at cost $O(1)$ and Mertens above it at cost at most $\log s+O(1)$. For $s>L$ use the full prime reciprocal sum $\log L+O(1)$. These estimates have absolute constants.

Changing the generic factor at $\ell\mid N$ costs at most $(\ell-1)/(\ell-k-1)$. The product of these ratios is $O(S^k)$, since division by $((\ell-1)/(\ell-2))^k$ leaves $1+O(\ell^{-2})$. For $k=2$ each remaining collision costs at most $1+1/(\ell-3)\le1+5/\ell$. Omitting the slopes costs $O(1)$. Finally, for fixed activations expand the two copies of the divisor sum in the square. A term $d,e\le D$ has at most $3^{\omega([d,e])}=x^{o(1)}$ residue classes. Each class has interval discrepancy $O(1)$. The total cost $O(D^2x^{o(1)})$ is uniform in the activations, so averaging proves (6). Independence of the residue coordinates was used only for the complete mean.

## 4. Summing without the diagonal

On $P<X_r\le2P$ the slope window is contained in $(P/2,2P]$. For $k=1,2$ the sum of $\mathcal H_k$ over ordered distinct slopes in the enlarged interval is $O(P^k/\log^k(2P))$. For $k=2$ this is [the collision calculation (6)](scale-tail.md). To recall the proof, expand with squarefree coefficients $5^{\omega(d)}/d$ on divisors of the nonzero difference $m=|p_1-p_2|\le2P$. Terms with $d>\sqrt P$ cost at most $P^{-1/2}6^{\omega(m)}\ll1$ per pair. For $d\le\sqrt P$ the common residue is reduced by distinctness, and Brun–Titchmarsh on the second slope gives $O(P/(\varphi(d)\log(2P)))$. Sum over the first slope and use convergence of $\prod_{\ell}(1+5/(\ell(\ell-1)))$. The bounded slabs follow by increasing the constant.

On nonempty rows $1/m_r\ll\log(2P)/P$ by the prime number theorem or the trivial bound for bounded $P$. For each ordered slope tuple intersect the slab with all original windows. This gives one interval of length $O(x/P)$ to which (6) applies. Using $B_s(u)\le s\log(2P)/L$, its slab bound after summation for $T_s$ when $k=1$ and $Q_s$ when $k=2$ is
\[
 \begin{aligned}
 &\ll\frac{s\log(2P)}L\left(\frac{L}{S}\right)^k
       \left(\frac{\log(2P)}{P}\right)^{k-1}
       \frac{P^k}{\log^k(2P)}
       \left(\frac{x}{P}\frac{s S^k}{L^{k+1}}+x^{.20+o(1)}\right)\\
 &\ll s^2 x/L^2+s x^{.20+\nu+o(1)}
 \ll s^2 x/L^2 .
 \end{aligned}
\]
Here $S\gg1$ and $s\ge1$. As in §2, $O(\eta L)$ slabs suffice whenever the tail is nonempty. This proves (2). No pair with coincident slopes was used in (6) or in its summation.

## 5. A weighted first-moment upper bound on a fixed interval

Fix $I=(a,c]$, $0<a<c\le\nu$, and fix $s$. We prove
\[
       T_s(I)\le \frac{1}{1-e^{-s\theta}}V_s(I)+o_{s,a,c,\theta}(\Pi)
            \qquad (0<\theta<\rho(c)).                                  \tag{7}
\]
Use the finite square of §3 with $D=x^\theta$ separately for each eligible prime $p$ in (5). We can omit $p\mid N$. Now the averaged divisibility probability, relative to the prime progression main term for $N-pr$, is
\[
        h_\ell=\frac{\ell^{-\alpha}}{\ell-1},
           \quad \ell\le D,\quad \ell\nmid Np .
\]
These primes are odd. Activate the exclusion of $r\equiv0\bmod\ell$ with probability $\ell^{-\alpha}$ independently. Dropping the factors at all unused primes gives a pointwise majorant after expectation of the square. To see the precise density, for a term $d,e$ put $k=[d,e]$. Its activation expectation contains $k^{-\alpha}$ and its integer condition is $k\mid r$. In the prime variable $v=N-pr$ this is the reduced class $N\bmod pk$ since $(k,Np)=1$ and $p\nmid N$. After returning to $dr$ the progression main density is
\[
      \frac{p\,k^{-\alpha}}{S\varphi(pk)}
            =\frac{p}{S(p-1)}h(k).
\]

The progression errors sum to $o(\Pi)$. Indeed $pk\le x^{c+2\theta}$ with $c+2\theta<1/2$. Use [Sedunova, Theorem 1.1](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.1098.pdf#page=3) at scale $2x$, with maxima in both endpoint and reduced residue. Prime powers cost $O(\sqrt{x}L^2)$ per modulus. Thus for the maximal prime log interval error $E_m$ in $[x,3x/2]$, summed over $m\le x^{c+2\theta}$, $\sum E_m\ll_A xL^{-A}$ for every fixed $A$. Partial summation with the monotone bounded $B_s$ costs an absolute factor. At modulus $m$ there are at most $\tau(m)^3$ triples $(p,d,e)$ since all three divide $m$. The bound $E_m\ll xL/m$, Cauchy and $\tau^6\le\tau_{64}$ give
\[
       \sum_m\tau(m)^3 E_m
             \ll_A (xL^{-A}\cdot xL^{65})^{1/2}=o(\Pi)
\]
on taking $A>67$. Here $\tau_{64}$ counts ordered factorizations into 64 positive integers. Therefore the independent quadratic mean in §3 yields
\[
       T_s(I)\le
       \sum_{\substack{p\\p\nmid N}}\frac{p}{S(p-1) G_D(p)}
                       \int_{I_p}B_s(\log_x(x/r))\,dr+o(\Pi),             \tag{8}
\]
where $G_D(p)$ is computed with the new $h_\ell$.

We need the exact leading coefficient of this sieve sum at varying $N$. Let $g_0$ have squarefree support coprime to $Np$, with $g_0(\ell)=1/(\ell-2)$ there. For the actual $g(\ell)=\ell^{-\alpha}/(\ell-1-\ell^{-\alpha})$ in (8),
\[
       g(d)=g_0(d)d^{-\alpha}\left(1+O_s(\log L/L)\right)
                              \qquad(d\le D)
\]
on this support. The local ratio is $(1+(1-\ell^{-\alpha})/(\ell-2))^{-1}$. Sum its logarithmic loss using $\sum_{\ell\mid d}\log\ell/\ell\ll\log L$, by splitting at $L$.

To evaluate $g_0$ convolve $n\mapsto1/n$ with a multiplicative $b$ whose local polynomial on allowed primes is
\[
      (1-T/\ell)(1+T/(\ell-2))
       =1+\frac{2T-T^2}{\ell(\ell-2)}
\]
and on excluded primes is $1-T/\ell$. Then $\sum b(n)=1/S(Np)$ by the Euler product, including the factor $1/2$ at 2. Moreover $\sum |b(n)|\ll\log L$ and $\sum |b(n)|\log n\ll(\log L)^2$. Indeed the allowed primes have convergent absolute product and logarithmic moment, while $\prod_{\ell\mid Np}(1+1/\ell)\ll\log L$ and $\sum_{\ell\mid Np}\log\ell/\ell\ll\log L$ as $Np\le x^2$ eventually. Consequently
\[
           \sum_{d\le Z}g_0(d)=\frac{\log Z}{S(Np)}+O((\log L)^2)
                    \quad(Z\ge1).
\]
This follows by the harmonic sum in the convolution, bounding the omitted tail times $\log Z$ by the logarithmic moment. Partial summation with $d^{-\alpha}$ gives main term $(1-D^{-\alpha})/(\alpha S(Np))$ and the same order of error. Since $p>x^a/2$, $S(Np)=(1+o_a(1))S$ uniformly for $p\nmid N$, and $S\ll\log L$. Thus
\[
        G_D(p)=(1+o(1))\frac{L}{sS}(1-e^{-s\theta}).
\]
Insert this in (8), use $p/(p-1)=1+o(1)$, and restore the omitted primes to the positive main integrals. Comparison with (5) proves (7).

## 6. Transfer of the positive-part estimate

Still on fixed $I$, set $y=\exp(L^{1/10})$. The rows with some $\ell<y$ dividing $r$ carry negligible mass even with a fixed power of $\log L$ attached. Indeed, uniformly for $x^{.8}\le Y\le x$,
\[
        \sum_{\substack{r\le Y\\P^-(r)<y}}J_s(r)
                \ll_s \frac{Y\log y}{L^2}+Yyx^{-.35}.                    \tag{9}
\]
For each $\ell<y$ write $r=\ell^j v$, $j\ge1$, $(\ell,v)=1$. The weight is $(1-\ell^{-\alpha})J_s(v)$. For $\ell^j\le x^{.35}$ use $1-\ell^{-\alpha}\le s\log\ell/L$ and (4) at $Y/\ell^j$. Summing these terms costs the first bound since $\sum_{\ell<y}(\log\ell)/(\ell-1)\ll\log y$. The larger powers cost $O(Yx^{-.35})$ per prime by geometric summation. Using $Y=x/p\ge x^{1-c}$ in (9) and the bounded harmonic prime sum gives the negligible $V_s(I)$ contribution. On all fixed-interval rows the ordinary two-root sieve gives $F_r/m_r\ll_a\log L$ by [the two-root calculation §1](audit-pair-upper.md). Hence the rows removed in (9) are negligible also for $T_s(I)$ and for $Q_s(I)$.

Choose any $K'>K$. Apply [the unweighted positive-part estimate](../scout/prime-row-tail.md) with its exponents $\eta'=a/2,\ \zeta'=c$. They have $\eta'<\zeta'/2$, and $[x^{1-c},x^{1-a})\subseteq[x^{1-c},x^{1-a/2}/2]$ eventually. The [row review](audit-prime-row-tail.md) gives every fixed strict threshold above $K_0$ under its stated input. Thus on the remaining rows
\[
        E_r=(F_r-K'm_r)_+,\qquad \sum E_r\ll_{A,I,K'}xL^{-A}
\]
for every fixed $A$. The weight $A_s(r)\le1$ introduces no loss. Since $F_r\le K'm_r+E_r$, and pointwise
\[
   \frac1{m_r}\sum_{\substack{p,q\in\mathcal P_r\\p\ne q}}a_{pr}a_{qr}
           \le K' F_r+\frac{F_r}{m_r}E_r ,
\]
we get $T_s(I)\le K'V_s(I)+o(\Pi)$ and $Q_s(I)\le K'T_s(I)+o(\Pi)$. The displayed inequality uses the bound on $\sum_{q\ne p}a_{qr}$ by $K'm_r+E_r$ for each $p$. It requires no estimate on a sum of diagonal terms.

Combine with (7) on a finite partition of $(\eta,\nu]$ at fixed $0<\eta<\nu$. Take the large-$x$ upper limits first, then let $\theta\uparrow\rho(c)$ on each interval and $K'\downarrow K$. With (5) these give upper sums for the integrals in (3), since $H_{s,K}(t)$ is continuous and nondecreasing. Refine the partition and send $\eta\downarrow0$ using (2). Finally divide by the positive limit in (1) for the pair ratio. These passages require no uniform fixed-interval theorem at a moving lower endpoint.

The remaining numerical gap above one in (3) persists even as $s$ tends to infinity after $x$. This is an upper estimate for the distinct-pair statistic and gives no exclusion of exceptional even integers on its own. No Lean check, submission or claim of priority is made here.
