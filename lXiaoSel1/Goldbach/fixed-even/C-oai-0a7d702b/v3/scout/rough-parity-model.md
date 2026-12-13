# A parity perturbation invisible to subpower marks and divisor tests

12 December 2026. Deterministic test of the [marked-window reduction](marked-window.md). The construction is an artificial nonnegative weight. It is not a sequence supported on reflected primes. The claims about distribution use the explicitly stated Dirichlet GRH hypothesis. They do not imply any failure of the true prime estimates.

## 1. Model and exact claims

Let $N$ be a large even integer, $x=N/2$, $L=\log x$, $x/2<n\le x$ and $I$ any subinterval of that range. Use the exact Cramér kernel of [mu-window §1](mu-window.md)
\[
  y=e^{L^{1/10}},\quad C_y=\prod_{p<y}(1-1/p)^{-1},\quad
  b_n=\frac{C_y}{S(N)}1_{(N-n,\prod_{p<y}p)=1},
\]
where $S(N)=2\prod_{p>2}(1-(p-1)^{-2})\prod_{p\mid N,p>2}(p-1)/(p-2)$ is bounded below by an absolute positive constant. Thus $b_n\ll L^{1/10}$ uniformly. Write $\lambda_{\rm L}(n)=(-1)^{\Omega(n)}$ for Liouville. Fix $1/10<\beta<1$ and define
\[
        W=e^{L^\beta},\qquad F(n)=\lambda_{\rm L}(n)1_{P^-(n)>W},
        \qquad a_n^*=b_n(1+F(n)),\qquad w_n^*=a_n^*-b_n.
\]
Take $F(1)=1$. For testing all the marked estimates with fixed upper exponent $\theta<1/2$ one can take $\beta=1/2$. More generally one may choose $\beta$ above any fixed proposed exponent $\theta<1$.

* The model has $0\le a_n^*\le2b_n$ and $a_n^*=0$ at **every** prime $n$ in the interval.
* $w_n^*$ vanishes identically if any prime $\le W$ divides $n$. Every weighted test supported on a hit in the bands of [marked-window](marked-window.md) or [hughes-reflected](hughes-reflected.md) is therefore zero, regardless of the coefficient sizes. On products of large primes the bound in [mu-window (4)](mu-window.md) holds with 2 in place of 4.
* Assume Dirichlet GRH. For every fixed $\epsilon,A>0$ the following per-modulus estimate holds, uniformly in **all** positive $d\le x^{1-\epsilon}$, without any restriction on $(d,N)$, the prime-factor sizes of $d$, or the associated conductors,
\[
 \boxed{\sup_I\left|\sum_{\substack{n\in I\\d\mid n}} w_n^*\right|
                         \ll_{\epsilon,A,\beta}\frac{x}{d L^A}.}        \tag{1}
\]
In fact (1) holds up to $d\le x\exp(-L^{\beta+\delta})$ for any fixed $0<\delta<1-\beta$, with the implied constant depending on $\delta$ instead of $\epsilon$. In particular for every fixed integer $k\ge1$
\[
          \sum_{d\le x^{1-\epsilon}}\tau_k(d)
               \sup_I\left|\sum_{n\in I,\ d\mid n}w_n^*\right|
                   \ll_{\epsilon,A,\beta,k}x L^{-A}.                   \tag{2}
\]
Here $\tau_k$ counts ordered factorizations into $k$ positive integers. Use (1) with $A+k+1$ and $\sum_{d\le x}\tau_k(d)/d\ll_k L^k$.
* The condition in (1) is the correct divisor test $N-n\equiv N\bmod d$. For **arbitrary residue** $n\equiv b\bmod d$, set $g=(b,d)$. We also prove, for $d\le x^{1-\epsilon}$ and fixed $0<\eta<1/4$,
\[
 \sup_I\left|\sum_{n\in I,\ n\equiv b\ (d)}w_n^*\right|
       \ll_{\epsilon,A,\beta,\eta}\frac{x}{d L^A}+(x/g)^{1/2+\eta}.     \tag{3}
\]
In particular the full saving in (1) holds uniformly over all residues when $d\le x^{1/2-\epsilon}$. No such all-residue claim at level $x^{1-\epsilon}$ is made.

The construction reflects the zero-hit obstruction quantified for a related squarefree count in [Lin, Proposition 1.5 and §5.3](https://zenodo.org/records/24635814/files/QuantitativeReflectedChowla_RoughPrimeParity.pdf#page=3). Here the perturbation uses the reflected local model itself. The proof of (1) is given below to track the moving arithmetic progression **inside** this kernel.

## 2. Uniform rough Liouville estimates

For $1\le X\le x$ define the character sum
\[
         T(X,\chi)=\sum_{m\le X} F(m)\chi(m),
\]
where $\chi$ is any character modulo $q\le x^2$, including imprimitive characters. The cutoff $W$ always comes from $x$.

### 2.1. Principal characters

Uniformly for any fixed $0<\delta<1-\beta$ and $X\ge\tfrac14\exp(L^{\beta+\delta})$,
\[
            T(X,\chi_0)\ll_{A,\beta,\delta}X L^{-A}                   \tag{4}
\]
for every fixed $A$. We include the details because treating a principal character by a conductor saving would fail. First replace Liouville by Möbius on the $W$-rough integers. Any difference comes from a square of a prime $>W$, costing $O(X/W)$. The condition $(m,q)=1$ costs at most $O(XL/W)$ since there are $O(L)$ prime factors of $q$ and only those above $W$ matter. With $P^+(1)=1$ the identity
\[
      \mu(m)1_{P^-(m)>W}=(\mu*1_{P^+\le W})(m)
\]
follows on prime powers. For the smooth divisor $s\le\sqrt X$ use the classical PNT estimate $\sum_{n\le t}\mu(n)\ll t e^{-c\sqrt{\log t}}$, and for the other divisors use
\[
  \sum_{s>\sqrt X,\ P^+(s)\le W}\frac1s
      \le X^{-1/(2\log W)}\prod_{p\le W}(1-p^{-1+1/\log W})^{-1}
      \ll L^{O(1)}e^{-(\log X)/(2\log W)} .
\]
The product bound follows by Mertens, as $p^{1/\log W}\le e$ and the finitely many small factors are bounded for large $W$. The resulting bound is
\[
      \ll X L^{O(1)}
       \left(e^{-c'\sqrt{\log X}}+ e^{-(\log X)/(2\log W)}+1/W\right).
\]
This gives (4) since $\log X/\log W\gg L^\delta$. This part is independent of GRH.

### 2.2. Nonprincipal characters under Dirichlet GRH

For every fixed $0<\eta_0<1/4$ and every nonprincipal $\chi\bmod q$, $q\le x^2$,
\[
                    T(X,\chi)\ll_{\eta_0,\beta} X^{1/2+\eta_0}L.       \tag{5}
\]
In particular the constant does not depend on the primitive conductor, the ratio of modulus to conductor, or any factorization of the modulus.

Here are details for the uniform cutoff. Write $\sigma_0=1/2+\eta_0/2$ and $\sigma_1=1/2+\eta_0$. The nonprincipal character sums over periods imply $|L(s,\chi)|\ll_{\eta_0} q(1+|s|)$ on $\Re s\ge1/2+\eta_0/8$ by partial summation. Dirichlet GRH gives a single holomorphic logarithm in $\Re s>1/2$ agreeing with the Euler logarithm on $\Re s>1$. For an imprimitive character the omitted Euler factors have zeros only on $\Re s=0$. Borel–Carathéodory on disks centered at $2+it$ with radius $3/2-\eta_0/8$ bounds $|\log L(s,\chi)|$ on radius $3/2-\eta_0/4$ by $O_{\eta_0}(\log(x(2+|t|)))$, since the center has bounded Euler logarithm. Cauchy's estimate then gives the same bound for $L'/L$ on $\sigma_0\le\Re s\le2$, with a changed $\eta_0$-constant, and the Euler series suffices to the right.

For $H\ge2$ a half-integer and any real $t$, truncated Perron applied to $-L'/L(s+it,\chi)$, from $1+1/\log H$ to $\sigma_0$ at height $(xH(2+|t|))^{10}$, now gives
\[
       \sum_{m\le H}\Lambda(m)\chi(m)m^{-it}
                \ll_{\eta_0} H^{\sigma_0}\log^2(xH(2+|t|)).
\]
Indeed the vertical integral uses the logarithmic derivative bound and the integral of $1/|s|$. The horizontal pieces cost $O_{\eta_0}(H\log(xH(2+|t|))/\mathrm{height})$ and the truncation costs $O(H\log^2(2H)/\mathrm{height})$ by summing the reciprocal distances from $H$ on $m\asymp H$ and using absolute convergence elsewhere. Subtract prime powers at cost $O(\sqrt H\log^2(2H))$ and use partial summation with the oscillatory factor already included. Hence for $\sigma\ge\sigma_1,\ |t|\le x^5$,
\[
     \left|\sum_{p>W}\chi(p)p^{-\sigma-it}\right|
                         \ll_{\eta_0} L^2 W^{-\eta_0/2}.
\]
The same argument on compacta with $\sigma>\sigma_0$ shows local uniform convergence there. Consequently
\[
      \prod_{p>W}(1+\chi(p)p^{-s})^{-1}
        =\sum_{m\ge1}F(m)\chi(m)m^{-s}\quad(\Re s>1)
\]
extends by its log series to $\Re s>\sigma_0$. The log of the product on $\Re s\ge\sigma_1,\ |\Im s|\le x^5$ has modulus $\ll_{\eta_0}L^2W^{-\eta_0/2}+W^{-2\eta_0}=o(1)$, the second term coming from the absolutely convergent higher powers. Thus the product is bounded by two there for sufficiently large $x$. Perron on this product at the half-integer $\lfloor X\rfloor+1/2$ and height $x^4$, shifted to $\sigma_1$, gives (5). The endpoints $X<2$ are immediate. This argument uses no claim that arbitrary multiplicative coefficients inherit a GRH estimate.

## 3. The Cramér kernel and nonreduced classes

Consider a residue class $n\equiv b\bmod d$. Set $g=(b,d)$, $D'=d/g$, $b'=b/g$, $X=x/g$. If $P^-(g)\le W$ the sum vanishes. Otherwise $n=gm$ gives $F(n)=\lambda_{\rm L}(g) F(m)$, including common prime factors of $m,g$, and $m\equiv b'\bmod D'$ is a unit class (trivial when $D'=1$). Also $g$ is a unit at every prime below $y$.

For $p<y$ dividing $N$, the condition $p\nmid N-gm$ is automatic on $F(m)\ne0$. At $p<y$ dividing $D'$ it is fixed by $b'$. If it fails the whole sum vanishes. Discard all these fixed tests after checking them, so the remaining sieve primes form $\mathcal P=\{p<y:p\nmid ND'\}$. For $e$ squarefree composed of these primes, the conditions $m\equiv b'\bmod D'$ and $e\mid N-gm$ are one **reduced** class modulo $D'e$, since $(e,gN D')=1$.

Use Bonferroni through degrees $j-1,j$ with even $j\asymp C_A\log L$ large enough. Although $F$ changes sign, the absolute error in replacing the indicator by either bracket is bounded by their nonnegative gap, after multiplication by $|F(m)|\le1$. Summed over $m$ in the specified interval and class, the gap costs at most
\[
   \frac{X}{D'}\frac{(\sum_{p<y}1/p)^j}{j!}+O(y^j)
      \ll_A \frac{x}{d} L^{-A-4}+ O(y^j).
\]
The constant $C_A$ exists since $\sum_{p<y}1/p=O(\log L)$. The number of retained $e$ is at most $y^j=\exp(O_A(L^{1/10}\log L))$, and each modulus $D'e$ is at most $x^2$.

Expand each reduced class by characters. The principal-character total before the kernel normalization is
\[
 \ll_{A',\beta,\delta} X L^{-A'}\sum_e\frac1{\varphi(D'e)}
 \ll_{A',\beta,\delta} \frac{X}{D'} L^{-A'+2}
\]
by (4), since $\sum_e1/\varphi(e)\le C_y$ and $D'/\varphi(D')\ll L$. Both interval endpoints for $m$ are $\asymp X$ in the range of (4), taking a slightly smaller $\delta$ if needed. The normalized bound follows by choosing $A'>A+5$ since $C_y/S(N)\ll L^{1/10}$. All nonprincipal characters together contribute at most
\[
      O_{\eta_0,\beta}\left(L^{1+1/10} y^j X^{1/2+\eta_0}\right)
\]
after normalization. For each $e$ the number of characters cancels against $1/\varphi(D'e)$ in this bound. Thus conductors near $D'e$, small conductors with many induced representatives, and even moduli with many prime-power factors have the same cost. If $d\le x^{1-\epsilon}$, take $\eta_0=\eta/2$ and absorb both $L^{1+1/10}y^j$ and the bracket endpoint error using $X\ge x^\epsilon$. This proves (3). For $b=0$ we have $g=d,\ D'=1,\ X=x/d$. Even in the extended range $X\ge\exp(L^{\beta+\delta})$ we have $\log(y^j)=o(\log X)$ and (4) applies. Taking $\eta_0=1/8$ proves (1).

### 3.1. Optional projection onto the actual unit support

Prime $N-n$ forces $(n,N)=1$ except for a possible endpoint $n=x$ when $x$ is prime. Define
\[
              a^{**}_n=a^*_n 1_{(n,N)=1},\qquad b'_n=b_n1_{(n,N)=1}.
\]
The per-modulus bound (1) holds for $a^{**}-b'$ as well. If $(d,N)>1$ the new sum vanishes. Otherwise the projection only discards terms where some $p\mid N,\ p>W$ divides $n$, since $w^*$ is supported on the $W$-rough integers. The cost is $\ll L^{1/10}(x/d)\sum_{p\mid N,p>W}1/p\ll(x/d)L^2/W$. More generally (3) survives since any common prime forced by $(b,d,N)>1$ makes the sum zero, and in the remaining cases the additional primes exceeding $W$ divide $N$ but not $d$, so the CRT costs at most $x/(dp)+1$ per prime.

Against the **unprojected** $b$, the aggregate (2) still holds for $a^{**}-b$ because $b$ can be nonzero on $(n,N)>1$ only for common primes $p\ge y$. Indeed the extra total absolute cost is
\[
 \ll L^{1/10}\sum_{p\mid N,\ p\ge y}\sum_{d\le x}
        \tau_k(d)\frac{x}{[d,p]}
 \ll_k x L^{k+2}/y .
\]
For $p\mid d$ write $d=pe$ and use $\tau_k(pe)\le k\tau_k(e)$; for $p\nmid d$ use $[d,p]=pd$. The per-modulus saving against unprojected $b$ is asserted only when $(d,N)=1$ for this projected variant. The unprojected pair $(a^*,b)$ satisfies (1) for every modulus as stated. Similarly the cost of projecting $a^*$ while keeping $b$ in a marked test with fixed divisor-bounded weights is negligible by Cauchy and the same common-prime observation.

## 4. Actual size of the artificial boundary

This example produces a large sign with exactly the coefficient of [mu-window (1)](mu-window.md), not merely a large absolute mass. Keep that note's $\nu,\varepsilon,D,Y,z,H$ and $\Pi=x/(2\log x)$. Write $\mathcal M^*_\varepsilon$ for the corresponding signed sum with $w^*$. By (2) and the same least-prime pairing,
\[
 \mathcal M^*_\varepsilon(N)
       =-\sum_{\substack{x/2<n\le x\\P^-(n)\ge z}} w_n^* H(n)+o_\varepsilon(\Pi).
\]
For large $N$, $z>W$. On these rough integers $w_n^*=(-1)^{\Omega(n)} b_n$. Discard repeated primes and the same width-$10\varepsilon$ bands as in [mu-window §3](mu-window.md) at cost $O(\varepsilon\Pi)+o_\varepsilon(\Pi)$, using $|w_n^*|\le b_n$. Then $H=1$ on the primes, zero on all even factor counts, $-2$ on the balanced triples and zero on the other triples, and $6-2R$ on the five-factor region, where $R$ counts pairs with log coordinates summing above $1/2$. Thus the model formula there gives
\[
   \mathcal M^*_\varepsilon(N)
        =\big(B_3+6I_5-J+O(\varepsilon)+o_\varepsilon(1)\big)\Pi,
       \qquad 0.094347630\le B_3+6I_5-J\le0.094510241 .
\]
The endpoints use the outward integer intervals in [mu-window §4](mu-window.md). Since the difference between $a^{**}$ and $a^*$ is negligible at this scale by §3.1, the same formula holds with $a^{**}-b$. In particular the artificial miss is compatible with all the subpower marked estimates and the long divisor tests and has positive signed boundary at scale $\Pi$.

This rules out an inference using **only** the properties verified here. It does not test arguments using the actual prime support beyond the small local sieve, or additional correlations with coefficients depending on the prime factorization of the reflected argument. The gap is concentrated on numbers with no subpower marks at the chosen scale.
