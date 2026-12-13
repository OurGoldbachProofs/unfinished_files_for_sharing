# Independent audit of the free-variable variance criterion

12 December 2026. Reviewer nt_scout. The four SHA-256 values in audit 39 matched the files at review time. The main input is [ford-variance.md](ford-variance.md), SHA-256 67d063402120af9d831135f142aae859fa7d956054c698643aa37bd58ba1a170. The prerequisites are [the compact test](ford-compact.md), [its earlier review](audit-ford-compact.md) and [the original distribution estimate](../scout/ford-window.md). I take compact (2) with its stated support convention as input.

**Verdict.** Equations (1)–(5) in the variance paper pass at paper level. The argument is for each fixed even $N$ and does not average over $N$. The required upper bound for ordered prime pairs remains open. Section 5 below gives the precise conditional transfer from the Möbius window. Section 6 records two additional estimates for the Cauchy loss, independent of the pass verdict.

Use the notation of the main input. In particular $x=N/2$, $L=\log x$, $\Pi=x/(2L)$, $y=\exp(L^{1/10})$, $0<\eta<\zeta/2$, $\kappa=\eta/2$, $R=x^\kappa$ and $K=\lfloor1/\eta\rfloor$. All parameters and the finite partition are fixed before taking $N$ large. The right variable is an integer in $\mathscr R=[x^{1-\zeta},x^{1-\eta}/2]$. For each $r$ write $X_r=x/r$, $m_r=\pi(X_r)-\pi(X_r/2)$ and $F_r=\sum_{X_r/2<p\le X_r}a_{pr}$, with primes in the last sum. As $2x^\eta\le X_r\le x^\zeta$, the ordinary prime number theorem gives uniformly
\[
 m_r=(1+o_\eta(1))X_r/(2\log X_r)\gg_\eta x^\eta/L.
\]
In particular all denominators are positive eventually.

## 1. Weight and complete averages

Expanding $c_q(r)=\sum_{d\mid(q,r)}d\mu(q/d)$ and writing $q=dj$ gives exactly the stated coefficients $\gamma_d$ of the square root polynomial. They vanish for nonsquarefree $d$. For squarefree $d$, map pairs $(a,j)$ with $a\mid d$, $(j,d)=1$ and $j\le R/d$ squarefree to $aj\le R$. This map is injective, since $(aj,d)=a$, and
\[
 \sum_{a\mid d}1/\varphi(a)=d/\varphi(d).
\]
It follows that $|\gamma_d|\le1$ and $\gamma_1=1$. Thus $W\ge0$ and $W(r)=1$ if $P^-(r)>R$.

For $G(u)$ the local convolution identity is
\[
 (1-t/\ell)(1+t/(\ell-1))
  =1+t/(\ell(\ell-1))-t^2/(\ell(\ell-1)).
\]
The auxiliary multiplicative coefficients $h$ on the right satisfy $\sum |h(d)|(1+\log d)<\infty$ by the prime Euler bounds and $\sum h(d)=1$. Hence
$G(u)=\sum_{d\le u}h(d)(\log(u/d)+O(1))=\log u+O(1)$, where the omitted tail times $\log u$ is bounded by the logarithmic moment.

For squarefree $q$, $c_q$ is the product of the local functions $\ell 1_{\ell\mid r}-1$ of mean zero and second moment $\ell-1$. CRT gives mean $1/G(R)$ for the square. On any interval $I$ of real length $H$, expanding in $\gamma_d\gamma_e$ replaces a multiple count by $H/[d,e]+O(1)$, so the total rounding cost is $O(R^2)$. In the presence of $\ell\mid r$ replace the denominator by $[\ell,d,e]$, giving the same absolute error for each $\ell$. No estimate for the size of the full CRT period is needed.

When $\ell\mid r$ and $\ell<y<R$, the terms with indices $j,\ell j$ cancel if $(\ell,j)=1$ and $j\le R/\ell$. Indeed $c_{\ell j}(r)=(\ell-1)c_j(r)$ there. The residual complete mean conditional on $\ell\mid r$ is exactly
\[
 G(R)^{-2}\sum_{\substack{R/\ell<j\le R\\(j,\ell)=1}}\frac{\mu^2(j)}{\varphi(j)}.
\]
The unconditional count takes the additional factor $H/\ell$ in front of this expression and has the preceding rounding error. Since $G(R)-G(R/\ell)\ll\log\ell+1$ and $\sum_{\ell<y}(\log\ell+1)/\ell\ll\log y$, the sum of the main bounds for these primes is $O_\eta(H\log y/L^2)$.

## 2. Exchanging the variables, endpoints and small factors

For each prime $p$ the right interval is $\mathscr R\cap(x/(2p),x/p]$. Nonempty intervals require $x^\eta<p\le x^\zeta$, with a possible isolated endpoint at the upper edge. Full length $x/(2p)$ occurs for $2x^\eta\le p\le x^\zeta/2$. Each of the two remaining dyadic strips has prime harmonic weight $O_\eta(1/L)$ by the prime number theorem. Thus the total length equals $(x/2)(\log(\zeta/\eta)+o(1))$ by Mertens. This proves
\[
 V=\sum_{r\in\mathscr R}W(r)m_r=(V_0+o(1))\Pi,\qquad
 V_0=\log(\zeta/\eta)/\kappa>0.
\]
Summing the conditional estimates in §1 over all primes $p$ and $\ell<y$ gives
\[
 \sum_{P^-(r)<y}W(r)m_r
 \ll_\eta \Pi\,\frac{\log y}{L}+x^\zeta yR^2,                 \tag{A}
\]
where all such $r$ are in $\mathscr R$. The same bound covers the rounding in $V$. Here $\zeta+2\kappa=\zeta+\eta<.25$ and $y=x^{o(1)}$, so the last term is negligible even after any fixed power of $L$. This proves (2). Also $b_n\ll\log y$ since $S$ is bounded below. Therefore the contribution of the same $r$ to $\sum W(r)\sum_p b_{pr}$ is $o(\Pi)$, using $(\log y)^2/L=L^{-4/5}$. This will give an equality version of (4).

## 3. The two first moments at one fixed even integer

For both steps I checked [Sedunova, Theorem 1.1, p. 636](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.1098.pdf#page=3). It takes the maximum over reduced residues and upper endpoints inside the sum over moduli. At a fixed power below level $1/2$ it gives any fixed logarithmic saving. On the dyadic intervals used here, the passage from the von Mangoldt sum to the prime log weight costs $O(\sqrt T\log^2 T)$ per modulus at scale $T$. At level $T^{.34}$ or lower the total is negligible. Partial summation then gives the prime count version. The main term may use the actual full prime count by the modulus-one estimate and $\sum_{q\le T}1/\varphi(q)\ll\log T$.

### 3.1. The model on one right row

Fix $r$ with $P^-(r)\ge y$. At each $\ell<y$ dividing $N$, the prime variable $p>X_r/2\ge x^\eta$ is automatically a unit, as is $r$. Thus $N-pr$ is a unit there. Otherwise the single forbidden residue $p\equiv N/r\bmod\ell$ is reduced. The latter set excludes 2 because $N$ is even. For any selected subset of these primes the intersection is one reduced residue modulo their product. The alternating inclusion-exclusion bounds through consecutive degrees $j-1,j$ with $j$ even and $j\asymp C\log L$ involve only moduli $\le y^j=x^{o(1)}\le X_r^{1/3}$ eventually. Each squarefree modulus occurs at most once in each bound.

The two main terms bracket the full Euler product times $m_r$, with gap relative to $m_r$ at most
\[
 \frac{1}{j!}\left(\sum_{\substack{\ell<y\\\ell\nmid N}}\frac{1}{\ell-1}\right)^j
 \le \left(\frac{O(\log L)}j\right)^j .
\]
Choosing $C$ large makes this smaller than any prescribed inverse power of $L$. The maximal theorem at $T=X_r$ applies separately to each row, uniformly since $\log X_r\ge\eta L$. There is no requirement that $r$ be small relative to $X_r$. It enters as a unit in the residue. All errors can absorb $C_y/S\ll \log y$. The remaining multiplier is
\[
 \frac{C_y}{S}\prod_{\substack{\ell<y\\\ell\nmid N}}(1-1/(\ell-1))=1+o(1).
\]
The numerator product including $C_y$ gives precisely the factors of $S$ below $y$, including 2. The logarithmic error from the omitted tail is $O(1/y+\sum_{\ell\mid N,\ell\ge y}1/\ell)=O(L/y)$. This proves (3) uniformly on the indicated rows. Combining it with (A) proves $\sum W(r)\sum_p b_{pr}=V+o(\Pi)$.

### 3.2. The unrestricted first moment of the true weights

Write
\[
 E_m=\sup_{J\subseteq(x/2,x]}\left|\sum_{\substack{n\in J\\m\mid n}}w_n\right|,
\]
with the supremum over intervals. I checked that the maximal version of the window's (4) gives $\sum_{m\le x^{.34}}E_m\ll_A xL^{-A}$ for every fixed $A$. For $(m,N)=1$ the quoted theorem applies to the reflected interval and the reduced class $N\bmod m$. For the model exclude sieve primes dividing $m$, since the reflected value is automatically a unit there. The same two alternating brackets with local fractions $1/\ell$ cost $x^{o(1)}$ endpoint errors per $m$, uniformly in $J$. The model density after multiplication by $C_y$ and before division by $S$ is
\[
 \frac1m\prod_{\substack{\ell\mid m\\\ell<y}}(1-1/\ell)^{-1}
   =\frac{1+O(L/y)}{\varphi(m)}.
\]
The bracket gap times $C_y$ is at most $L^{-B}/m$ in density for arbitrary chosen $B$ after increasing $C$. Both errors sum with any required logarithmic saving. When $(N,m)>1$, the true term vanishes since the reflected number is at least $x>m$. A common prime below $y$ kills the model as well. The remaining moduli have total reciprocal weight $\ll L\sum_{\ell\mid N,\ell\ge y}1/\ell\ll L^2/y$, sufficient even with the trivial model bound. Endpoints, including isolated points, are absorbed in the count errors.

After expansion of $W$, a triple $(p,d,e)$ gives $m=p[d,e]$ and an interval in $n$ equal to $p\mathscr R\cap(x/2,x]$. The modulus is at most $x^{\zeta+\eta}<x^{.34}$. Each of $p,d,e$ divides $m$, so the number of triples per modulus is at most $\tau(m)^3$. We have $E_m\ll xL/m$ by direct counting. The inequality $\tau^6\le\tau_{64}$ follows prime by prime from $(1+1/(a+1))^6\le 1+63/(a+1)$ on successive exponents $a\ge0$. Hence
\[
 \sum_m \tau(m)^6 E_m \ll xL\sum_{m\le x^{.34}}\tau_{64}(m)/m\ll xL^{65},
 \qquad
 \sum_m \tau(m)^3 E_m\ll_A xL^{(65-A)/2}.
\]
All modulus sums here stop at $x^{.34}$. Taking $A>67$ suffices. This verifies the first equality in (4) without a mixed moment assumption and proves
\[
                    \sum_{r\in\mathscr R}W(r)F_r=V+o(\Pi).          \tag{B}
\]

## 4. Variance, matching and the single-even hypothesis

The diagonal is
\[
 D_{\rm diag}=\sum_r\frac{W(r)}{m_r}\sum_p a_{pr}^2
       \ll L^2\sum_r W(r)\ll_\eta V L^3/x^\eta=o(\Pi).
\]
Since $Q$ counts ordered distinct pairs, expansion and (B) give
\[
 \mathcal E=\sum_r \frac{W(r)}{m_r}(F_r-m_r)^2
       =Q+D_{\rm diag}-2\sum_r W(r)F_r+V
       =Q-V+o(\Pi).                                                 \tag{C}
\]
Thus the inequality (5) follows. There is no extra factor of two on $Q$.

In compact (2), discard a row if the real interval $(X_r/2,X_r]$ touches or crosses any band edge. This includes rows originally outside $\mathscr R$ whose interval meets the allowed prime range. Each lost prime belongs to some $[x^{u_i}/2,2x^{u_i}]$. For a fixed such $p$, every original product $n=pr$ has $P^-(n)\ge x^\eta$. Use [the general sieve bound (A) of the compact review](audit-ford-compact.md) at $e=p$, $U=x^{\min(\eta/2,.01)}$, and $r_\ell=0$. This citation avoids any ambiguity about the restricted choices of $e$ stated in compact (5). It gives total mass $\ll_\eta x/(pL)$ for $a_{pr}+b_{pr}$. The sum of $1/p$ over these finitely many strips is $O_\eta((h+1)/L)$ for $h$ fixed bands. Together with $|A_j|\le2^K$ on the support, this costs $o(\Pi)$. Dependence on the fixed partition, including its number of endpoints, is harmless.

Every retained row has $x^\eta<X_r/2<X_r<x^\zeta$. Its prime interval lies inside a unique band. The squarefreeness and roughness restrictions on the right now depend on $r$ alone. Extend $A(r)=A_j(r)$ by zero off the retained right support $\mathscr A$. There $P^-(r)\ge x^{u_{j+1}}>R>y$, so $W=1$ and (3) holds. The accumulated model replacement costs $o(1)\,2^K\sum_{\mathscr A}m_r\le o(1)\,2^K V=o(\Pi)$. A miss with compact margin $c=.001$ therefore forces
\[
 (c-o(1))\Pi\le\sum_{\mathscr A} A(r)(F_r-m_r)
       \le \left(\sum_{\mathscr A} m_r|A(r)|^2\right)^{1/2}
                \mathcal E^{1/2}.
\]
The first quadratic sum is at most $4^K V$. Divide by $\Pi^2$ after squaring, use (C) and $V/\Pi\to V_0$, and take a liminf along any unbounded sequence of misses. This gives exactly $10^{-6}/(4^K V_0)$ in (1). The proposed $10^{-7}/(4^K V_0)$ upper tolerance is strictly smaller. It would suffice even just along all sufficiently large candidate misses. An average over $N$ can leave an unbounded exceptional set and does not imply this condition. The reduction supplies no such pair upper bound.

## 5. Transfer to the Möbius window

I use [mu-window.md](../scout/mu-window.md), SHA-256 c5b4f285b9fdf8d333b45e6a09430578f857f3357787c8cb474da5b7273cb0ff, only as a conditional input. Its five-factor estimate and numerical constant have a separate reviewer. Assuming its (2), the same framework transfers with $\zeta=.1515-2\varepsilon$ and for example $c=.0017$. One must first smooth the divisor cutoff. The following checks specify the interface.

* Write $\lambda(d)=\mu(d_-)g(d_+)$ with $g(h)=\mu(h)1_{h\le Y}$. This has $|g|\le1$ and $\zeta>1/7$ for the allowed $\varepsilon$. For a cutoff $\Phi$ as in the compact paper, vanishing identically from $1/2-5\varepsilon/4$ onwards, define $H_\Phi$ using this $\lambda$. The hard $H$ agrees with $H_\Phi$ on $P^-(n)\ge z$ since the only contributing divisors there satisfy $d\le Y$. Therefore
\[
 \sum_{P^-(n)<z} w_n(H(n)-H_\Phi(n))
  =\sum_{d\le D}\lambda(d)(1-\Phi(t(d)))\sum_{d\mid n}w_n=o_\varepsilon(\Pi)
\]
by window (4). All $n$ sums retain $x/2<n\le x$. This step uses the full signed sum before any deletion. One need not control the absolute cost of smoothing on the small-prime region.
* The compact Fourier product, the small-factor bound, and the square-divisor deletion still apply since $|g|\le1$ and at most six large factors occur. On the retained squarefree support, adding the least prime to $d\mid r$ reverses $\lambda$ with no change to $d_+$. Hence the same band coefficients and collision estimates apply. One can choose $\varepsilon$, then $\Phi$, then $0<\eta<\zeta/2$, then a finite mesh so the thin-region, small-prime and combined mesh losses each cost at most $.00004\Pi$ up to vanishing errors. Indeed $.001870232-3(.00004)>.0017$. If only the weaker conclusion $\mathcal M_\varepsilon\ge .0017\Pi$ were available, one would instead take $c<.0017$.
* The estimates in §§1–4 remain valid with the decreased upper exponent. In particular $x^{\zeta+\eta}<x^{.34}$. The new lower threshold in (1) is $2.89\cdot10^{-6}/(4^K V_0)$ with $V_0$ evaluated at the new parameters. No unrestricted switch from the hard boundary sum straight to the variance is needed.

## 6. Additional bounds on the Cauchy loss

These deductions use the same support and are supplementary to the audit. They apply to either smoothed coefficient above. A positive upper bound $D_*$ for
\[
 \limsup_{N\to\infty}\mathcal D_N,\qquad
 \mathcal D_N=\Pi^{-1}\sum_{r\in\mathscr A} m_r |A(r)|^2
\]
gives the lower threshold $c^2/D_*$ for $(Q-V)/\Pi$ along misses by §4.

### 6.1. A direct polynomial bound

Since retained $r$ are squarefree and $0\le\Phi\le1$ on the positive axis, $|A(r)|\le 2^{\omega(r)}$. Uniformly $m_r\le(1+o_\eta(1))\Pi/(\eta r)$. Dropping all size constraints except the individual prime-factor range gives
\[
 \mathcal D_N\le \frac{1+o_\eta(1)}{\eta}
    \prod_{x^\eta\le\ell\le x^{1-\eta}}(1+4/\ell)
  =\frac{(1-\eta)^4}{\eta^5}+o_\eta(1).
\]
The last equality uses Mertens and the summability of prime reciprocal squares. This removes the factor exponential in $K$ from the original Cauchy estimate.

### 6.2. A bound independent of the least-prime cutoff for fixed smoothing

Use the Fourier convention $\widehat\Phi(\xi)=\int\Phi(t)e^{-i\xi t}dt$. Put
\[
 I(t)=\int_0^t\frac{2-2\cos v}{v}\,dv,\qquad
 B_{\Phi,\zeta}=\frac1{2\pi\zeta^2}
   \int_{\mathbb R}|\widehat\Phi(\xi)|
         \sqrt{\min(\zeta\xi^2,2|\xi|)}\,e^{I(\zeta|\xi|)/2}\,d\xi .
\]
Then $\limsup \mathcal D_N\le B_{\Phi,\zeta}^2$. To see this, for each retained $r$ put $u=u_j$ in its unique band, and write $v_r=\log X_r/L\ge u$. The Fourier integrand for $A(r)$ after removing $\widehat\Phi(\xi)/(2\pi)$ is
\[
 T_\xi(r)=(1-e^{i\xi u})
     \prod_{\substack{\ell\mid r\\\ell<z}}(1-e^{i\xi t(\ell)})
     \sum_{d\mid r_+}g(d)e^{i\xi t(d)}.
\]
Here $r_+$ is the part supported on primes at least $z$. The last factor has squared modulus at most $4^{\omega(r_+)}$. The coefficient from the row count and the shift is bounded using
\[
 m_r/\Pi=(1+o_\eta(1))/(r v_r),\qquad
 \frac{|1-e^{i\xi u}|^2}{v_r}
 \le\min(\xi^2u,4/u)\le \min(\zeta\xi^2,2|\xi|).
\]
Write $M(\xi)=\min(\zeta\xi^2,2|\xi|)$. By squarefreeness and extension to unrestricted subsets of primes,
\[
 \frac1{\Pi}\sum_{r\in\mathscr A}m_r |T_\xi(r)|^2
 \le(1+o_\eta(1))M(\xi)
 \prod_{x^\eta\le\ell<z}\left(1+\frac{2-2\cos(\xi t(\ell))}{\ell}\right)
 \prod_{z\le\ell\le x}(1+4/\ell).
\]
For each fixed $\xi$ the product on large primes tends to $\zeta^{-4}$. The small-prime product tends to
$\exp(\int_\eta^\zeta (2-2\cos(\xi t))\,dt/t)\le\exp(I(\zeta|\xi|))$
by Mertens on the fixed exponent interval and the negligible squared reciprocal terms. At fixed $\eta$ both products together are bounded uniformly in $\xi$ by $\prod_{x^\eta\le\ell\le x}(1+4/\ell)=O_\eta(1)$. Apply the triangle inequality in the weighted Euclidean norm to the Fourier integral, then dominated convergence to the displayed majorant after taking square roots. This gives the asserted $B_{\Phi,\zeta}$ bound. It is finite since $I(t)\le1/2+4\log^+t$ for $t>0$ and $\widehat\Phi$ is rapidly decreasing.

Consequently one can use
\[
 D_*=\min\{4^K V_0,\ (1-\eta)^4/\eta^5,\ B_{\Phi,\zeta}^2\}.
\]
The last option is independent of $\eta$ and the partition in the limiting threshold. The limiting argument still fixes both first. It gives no uniform onset in $N$ as $\eta\downarrow0$, and no guarantee that the Fourier option is numerically smaller for every fixed choice of parameters.

No Lean check, submission or priority claim is part of this audit.
