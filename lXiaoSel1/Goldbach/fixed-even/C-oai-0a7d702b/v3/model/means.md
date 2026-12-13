# The common arithmetic means and the extra local factor in the row

Use the notation of [global.md](global.md). This proves the deterministic versions of (2) and (3) for $F(x)$ in (5), with the inner variable of (3) weighted by $P(q)$. All estimates here hold for every sufficiently large even $N$. The only probabilistic step is the later selection in [global.md, §3](global.md#3-a-single-choice-for-all-tests).

## 1. The two progression inputs

We use the ordinary maximal Bombieri–Vinogradov theorem for the prime weight $P$ in reduced classes, at moduli $N^{o(1)}$ and lengths $T\ge N^{\delta/2}$. Changing from the von Mangoldt weight to $P$ costs at most $O(\sqrt{T}\log^2(2T))$ per modulus. We also use the following Liouville estimate. For fixed $W$, fixed $K$, $J=\lceil K\ell\rceil$, $Q_0=z^{J+1}$, any $W'\mid W$ and $N^{\delta/2}\le T\le 2N$,
$$
 \sum_{\substack{v\le Q_0,\ v\ {\rm squarefree}\\(v,W)=1,\ \omega(v)\le J+1}}
 \max_{r_0\bmod W',\ (s,v)=1,\ 0\le u\le T}
 \left|\sum_{\substack{t\le u,\ t\equiv r_0\bmod W'\\ t\equiv s\bmod v}}\lambda(t)\right|
 \ll_{W,K,D,\delta,\nu} T L^{-D}
 \qquad(D>0).
\tag{6}
$$
Here $\omega$ counts distinct prime factors. This is the estimate in [growth AP, §2](../../../C-complete-growth-ap.zh.md) with the small-conductor amendment of [rough integers, §2](../../../C-complete-rough.zh.md). The [prior audit](../../../C-growth-ap-review.zh.md) treats the earlier range. The following details explain why the variable cutoff, the moving endpoints and the extra filter below do not require a stronger distribution theorem.

First $Q_0=N^{O_K(\ell^{1-\nu})}=N^{o(1)}\le T^{1/100}$ eventually. Remove $(r_0,W')$ using complete multiplicativity, then use characters of the remaining fixed modulus, denoted by $\psi$. For a character modulo $v$ induced by the primitive $\chi$ modulo $d\mid v$, remove the extra coprimality with $v/d$ by inclusion-exclusion. There are at most $2^{J+1}$ terms, each with a new endpoint still at most $T$. Since $v$ is squarefree, summing the factors $1/\varphi(v/d)$ costs $O(\log(2Q_0))$, by the Euler product over primes up to $Q_0$. Thus up to a fixed power of $L$ it suffices to bound
$$
\sum_{\substack{d\le Q_0\\(d,W)=1}}\frac1{\varphi(d)}
 \sum_{\chi\bmod d}^{*}\max_{u\le T}
   \left|\sum_{t\le u}\lambda(t)\psi(t)\chi(t)\right|.
$$
For $d\le L^{D_1}$ use Fourier expansion of the bounded periodic factor, costing $O_W(d)$, and the classical Davenport bound for the additive Möbius sum with arbitrary log saving. It also applies to the Liouville sum by
$\lambda(t)=\sum_{h^2\mid t}\mu(t/h^2)$ and splitting $h$ at $T^{1/4}$. Prefixes shorter than $\sqrt T$ can be bounded trivially. Choose the Davenport saving after fixing $D_1$.

For the remaining dyadic blocks $Q<d\le2Q$, $Q\ge L^{D_1}/2$, use the same square-divisor identity with cutoff $h\le T^{1/20}$. Larger squares cost $O(Q_0T^{19/20})$ over all conductors. For $P_0=T/h^2\ge T^{9/10}$ the Möbius bound needed on a block is
$$
\sum_{\substack{Q<d\le 2Q\\(d,W)=1}}\frac1{\varphi(d)}
 \sum_{\chi\bmod d}^{*}\max_{u\le P_0}
 \left|\sum_{n\le u}\mu(n)\psi(n)\chi(n)\right|
 \ll_W P_0L^{C}/Q+\sqrt{P_0}\,Q^2 .
$$
Indeed put $\mu_s=\mu 1_{n\le P_0^{1/4}}$, $\mu_l=\mu-\mu_s$. The identity
$\mu=2\mu_s-\mu_s*\mu_s*1+\mu_l*(\mu_l*1)$ follows by expanding $\mu*1$ as the identity for Dirichlet convolution. The first two terms cost $O_W(P_0^{1/4}+\sqrt{P_0}\,d)$ per character since $\psi\chi$ is nonprincipal. In each dyadic piece of the last term both lengths $M_1,M_2$ are $\gg P_0^{1/4}$ and $M_1M_2\le P_0$ using lower endpoints. Coefficients are bounded by $1$ and $\tau$. Separate the moving product cutoff by Perron's integral with real part $1/\log(2P_0)$, height $P_0^4$ and half-integral cutoff $\lfloor u\rfloor+1/2$. The error per pair is $O(P_0^{-3})$ by the half-integer spacing. After absolute values the varying endpoint contributes only a bounded factor and the integral costs $O(\log(2P_0))$. Cauchy and the multiplicative large sieve give a bound, including fixed log losses, of
$$
 \frac{L^{O(1)}}Q
 \sqrt{(M_1+Q^2\log(2Q))(M_2+Q^2\log(2Q))M_1M_2}
 \ll P_0L^{O(1)}/Q .
$$
Here $Q^2\log(2Q)\ll P_0^{1/4}$ and $\sum_{n\le M_2}\tau(n)^2\ll M_2\log^3(2M_2)$. Summing in $h,Q$ and then taking $D_1$ large pays any required fixed power, including the earlier $2^{J+1}$ factor. This proves (6).

## 2. Simultaneous progressions for the outer variable

Write $m=N-x=a t$, $T=N/a$, $W'=W/(W,a)$. In an admissible progression of (2), $t$ occupies one class modulo $W'b$, which is a unit modulo $b$ if $b>1$. Its interval has length $|I|/a$. In the presence of $R_z(x)$ we can omit $(x,N)=1$ at a negligible cost. For each prime $p\mid N$ with $p>z$, $p\mid x$ means $p\mid t$. This costs at most $O(T/(bp)+1)$ points. Summing the normalized errors, including $C_z$, costs
$$
 \ll L^2\left((1+\log L)/z + z N^{-\delta}\right).
$$
We use $z$ larger than any fixed power of $L$ and $z=N^{o(1)}$.

For the unsigned term, sieve $x$ by removing one class of $t$ for each $p\le z$ not dividing $aWb$. The other local conditions are automatic by coprimality and the unit residue of $x$. The resulting main term is
$$
 \frac{|I|}{[a,Wb]} C_z\prod_{\substack{p\le z\\p\nmid aWb}}(1-1/p)
 = \frac{|I|}{\varphi([a,Wb])}(1+O(L/z)).
$$
The error here is harmless after summing in $b$, since $[a,Wb]\ge ab$ and $m/\varphi(m)\ll\log\log(3m)$. 

For the signed term allow any $1\le y\le z$. It vanishes if $R_y(a)=0$. Otherwise extract $\lambda(a)$ and sieve $t$ for the joint conditions $R_z(x)R_y(t)$. At primes dividing $W'b$ the class either already satisfies the condition on $t$ or the entire contribution is zero. For other primes the forbidden classes are as follows.

* The class $t=0\bmod p$ is forbidden if $p\le y$, or if $p\le z$ divides $N$ and the condition on $x$ has not already been imposed. A duplicate class is removed once.
* The nonzero class $t=N\bar a\bmod p$ is forbidden for $p\le z$ with $p\nmid aNWb$.

These cover all primes: if $p\mid W$ but $p\nmid W'$, then $p\mid a$, and $R_y(a)=1$ already excludes its relevance to the $t$ sieve. At every prime there are at most two distinct forbidden classes.

For both calculations truncate inclusion-exclusion before order $J$. Pointwise its absolute remainder is at most the sum of intersections of exactly $J$ distinct forbidden events, by the alternating binomial identity. This applies after multiplication by $\lambda(t)$ as well. Distinct-root intersections at one prime are empty. Put $S=\sum_{p\le z}1/p\le 2\ell$ for large $N$. The combined cost of the tails and unsigned roundings in the normalized sum in (2) is
$$
 \ll L(1+\log L)\frac{(2S)^J}{J!}
      + L\,2^{J+1}z^{J+1}N^{-\delta}.
$$
Indeed an intersection at a squarefree product $c$ has at most $T/(bc)+1$ points. There are at most $2^J$ choices per product. The main-product tail obeys the same factorial bound. Choose $K$ sufficiently large in terms of the desired precision. Stirling's inequality and $z^{J+1}=N^{o(1)}$ give any fixed inverse log power.

For the retained signed terms put the zero-class primes in $h$ and the nonzero-class primes in $c$. We have $(h,cW'b)=1$, $(c,Wb)=1$, and $hc\le z^J$. Substitute $t=hu$. The factor $\lambda(h)$ has absolute value one and $u$ is in one class modulo $W'bc$, a unit modulo $bc$. Thus (6) applies. For clarity, first enlarge the supremum in $a$ to a sum over $O(L)$ dyadic ranges $T\in[P_1/2,P_1]$, taking maxima within each. For each fixed $h$ use (6) at $P_1/h\ge N^{\delta/2}$. The modulus $v=bc$ occurs for at most $J+2$ choices of $b$ including 1. Dropping all restrictions which only shrink the sum, each range after normalization costs
$$
 \ll_W C_z(J+2)L^{-D}\sum_{h\le z^J}\frac1h .
$$
Take $D$ sufficiently large. This proves the deterministic (2), uniformly in the additional roughness cutoff $y$. No supremum over $a$ has been removed from inside the $b$-sum. We will also use that the signed part **by itself** satisfies the same error estimate, with main term zero.

## 3. Simultaneous slope means

Put $T=N/k\ge N^\delta$. We first remove prime $q\le z$ or $q\mid N$, losing at most $O((z+L)L^2)$ per row. Even after summing over $b$ at normalized cost this is $N^{-\delta+o(1)}$. For the remaining primes $q$, $(x,N)=1$ is automatic and
$$
 1+\lambda(kq)R_y(kq)=1-\lambda(k)R_y(k).
$$
For $b>1$ we have $q\equiv(N-r)\bar k\bmod b$, a unit. The condition $R_z(N-kq)$ forbids precisely one nonzero class $q\equiv N\bar k\bmod p$ at each $p\le z$, $p\nmid Nkb$. We can use the whole prime progression sum in each expansion term, retaining a common restriction $q>z$ and deleting primes dividing $N$ once in the original sum. Equivalently, for the latter deletion apply it only after imposing the sieve on the set of primes $q>z$. The restriction $q>z$ is an endpoint cutoff. If its main term is restored at the end the interval changes by at most $z$, already negligible.

Truncate the forbidden classes before order $J$ as above. For a product $c$ of at most $J$ such primes, the intersection is one reduced class modulo $bc$. Both the retained terms and the order-$J$ remainder can use the maximal Bombieri–Vinogradov bound on $P$ up to $z^{J+1}$. Indeed, after the same dyadic decomposition of $T$, the normalized errors summed over $b$ are bounded by $O(C_z(J+2)L^{1-D})$ for any $D$, since the modulus $bc$ has at most $J+2$ decompositions. The main-term tails cost at most
$$
 \ll C_z\left(1+\sum_{2<p\le z}\frac1{p-1}\right)
 \frac{(\sum_{2<p\le z}1/(p-1))^J}{J!},
$$
again arbitrarily small in inverse log powers. Taking the interval endpoints in the admissible integer range only changes a length by $O(1)$.

The surviving coefficient multiplying $(1-\lambda(k)R_y(k))|I|/(k\varphi(b))$ is
$$
 C_z\prod_{\substack{p\le z\\p\nmid Nkb}}\left(1-\frac1{p-1}\right)
 = S_N D(k)D(b)\,(1+O(L/z)).
$$
The $p=2$ factor is 2 since $N$ is even. An odd prime away from $Nkb$ contributes $1-(p-1)^{-2}$. A divisor of $Nkb$ has an additional $(p-1)/(p-2)$. The infinite tail on the untouched primes costs $O(1/z)$ and the tail on divisors of $Nkb$ costs $O(L/z)$. This proves (3) for the means. In particular the exact denominator for a fixed allowed class at prime $b>1$ is $b-2$. Replacing it by $b-1$ at small $b$ would give a false formula.

All estimates above concern the specified moduli and cutoffs. A proof of a stronger distribution theorem for the real primes does not transfer automatically to these examples.
