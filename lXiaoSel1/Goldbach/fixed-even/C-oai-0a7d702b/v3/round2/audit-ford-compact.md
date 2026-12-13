# Independent audit of the compact least-prime reduction

12 December 2026. Reviewer nt_scout, independent of the author of the compact reduction. Audit 38, first assignment only. The [compact paper](ford-compact.md) has SHA-256 b596d0d1150100f3535f2636519dd2c7825598b0cecf30e4ac6c91cf79376b70 and the [window input](../scout/ford-window.md) has SHA-256 4c56ecb7f2afecc230a8be5eec1e472e5c010107c1de3d7e1dfacbffb1d077e0. Both match the batch. The second review, involving my own signed weights, is outside this report.

**Decision.** Equations (1)–(5) of the compact paper pass at paper level. In particular (3) is linear in $\eta$ with an implied constant independent of $\eta$. The degree 17 Fourier cost suffices for both the prime and model measures. The finitely many bands can be fixed before $N$ is chosen. I give a shorter verification of the same-band error below by sifting multiples of $pp'$ directly. No bound on the signed correlations in (2) has been obtained.

I use two conventions implicit in the proof. The cutoff vanishes on $[1/2-5\varepsilon/4,\infty)$, as required for the Type I support. The bound for $A_j(r)$ is on the summation support of (2), or after zero extension outside the required rough range. These are the actual uses in the proof.

## 1. Original arithmetic input

[Ford–Maynard (8.5), p. 65](https://arxiv.org/pdf/2407.14368v1#page=65) gives the coefficient pattern for the singleton, pair and triple cuts. The original display has strict and weak boundaries at one half, and the graph of those coefficients is used here only after moving beyond the thin boundary regions. The numerical constant here is taken from the [window calculation §§3–5](../scout/ford-window.md) at $\nu=.1663$ with the [separate window review](../scout/audit-ford-window.md). It is not imported from an assumption on an abstract bounded sequence. The published coefficient formula alone would not justify the arithmetic bound with $a_n=P(N-n)/S$.

Write $x=N/2$, $L=\log x$, $\Pi=x/(2L)$, $z=x^{\nu-2\varepsilon}$, $Y=x^{1/2-2\varepsilon}$ and $D=x^{1/2-\varepsilon}$. The relevant ordering is
\[
 1/2-2\varepsilon < 1/2-7\varepsilon/4
 < 1/2-5\varepsilon/4 < 1/2-\varepsilon.
\]
Thus $\lambda(d)\Phi(t(d))$ is bounded by one and supported on $d\le D$. Equation (4) of the window gives $\sum_n w_n H_\Phi(n)=o_\varepsilon(\Pi)$ uniformly for this bounded coefficient. On $P^-(n)\ge z$, every surviving divisor has $d=d_+\le Y$, so the cutoff is identically one there. In particular it equals one on the $d=1$ term of a prime $n$, whose other divisor exceeds $Y$. All upper-sieve thin-strip estimates and the sign calculation in the window therefore transfer on the rough terms.

The sign can be checked directly. From the full divisor estimate,
\[
 \sum_p a_p=\sum_p b_p
  -\sum_{P^-(n)<z}w_n H_\Phi(n)
  -\sum_{\substack{n\ {\rm composite}\\P^-(n)\ge z}} w_n H_\Phi(n)
  +o_\varepsilon(\Pi)
\]
on the same interval. On the good rough composites $H_\Phi\le0$ and $a_n\ge0$, so the last negative sum there is bounded below by $\sum b_n H_\Phi(n)$. The prime-model contribution plus this last sum has the lower bound $(C-O(\varepsilon)-o_\varepsilon(1))\Pi$ from the window. In this review it suffices that $C\ge .001060188$.

## 2. Fourier expansion, distinct primes and logarithmic cost

For a given $n$ the sum over divisors factors exactly after Fourier inversion:
\[
 H_\Phi(n)=\frac1{2\pi}\int_{\mathbb R}\widehat\Phi(\xi)
 \prod_{\substack{\ell\mid n\\\ell<z}}(1-e^{i\xi t(\ell)})
 \sum_{d_+\mid n_+}g(d_+)e^{i\xi t(d_+)}\,d\xi.
\]
Here $n_+$ contains all primes at least $z$ with multiplicity. The factors below $z$ occur once because of Möbius, even for nonsquarefree $n$. Since $7(\nu-2\varepsilon)>1$, $\Omega(n_+)\le6$ and the final sum is bounded by $\tau(n_+)\le64$. Taking the absolute value of the Möbius coefficients before forming the product would lose the small factor in (3).

Use $R=1+|\xi|$, $V=x^{.01}$ and $U=x^{.01/R}$. When $U\ge2$, all primes $\le U$ are below $z$, and their factors have modulus at most $r_\ell=R\log\ell/L\le .01$. The number of distinct primes above $V$ is at most 100. Let $m$ be the number between $U$ and $V$. The greedy batching of the compact paper works because every closed batch followed by a new prime has product greater than $x^{.30}/V=x^{.29}$ and the product of all batches is at most $x$. There are at most four batches. The largest contains $b\ge m/4$ primes and the sum of $15^{\omega(d)}$ over its subset products is $16^b\ge2^m$. Each product is squarefree, divides $n$ and is at most $x^{.30}$. The empty subset covers $m=0$. This proves compact (4).

## 3. The fractional sieve, including true prime weights

I verify the following slightly wider form of compact (5). Use $2\le U\le V$, $0\le r_\ell\le1$ with $\sum_{\ell\le U}r_\ell/\ell\ll1$, and **any** positive integer $e\le x^{.34}$. Then, with $\kappa_e=e/\varphi(e)$,
\[
 \sum_{\substack{x/2<n\le x\\e\mid n}}(a_n+b_n)
        \prod_{\substack{\ell\mid n,\ \ell\le U\\\ell\nmid e}}r_\ell
       \ll \frac{x\,\kappa_e^2}{e\log U}.                            \tag{A}
\]
The constant depends only on the bound for the sum of $r_\ell/\ell$. The Fourier choices satisfy it by $\sum_{\ell\le U}\log\ell/\ell=\log U+O(1)$ with $R\log U/L=.01$ and $U\ge2$.

Write $n=ej$. In the prime term impose avoidance of $N-ej=0$ modulo primes through $V_1=V$, at cost $O(L/S)$, since $N-n\ge x>V$. In the model term use primes below $V_1=y=\exp(L^{1/10})$ at cost $O(\log y/S)$, with $y<V$ eventually. Discard all restrictions at primes dividing $e$, which can only enlarge these nonnegative terms. At each remaining prime $\ell\le U$ impose avoidance of $j=0$ with independent probability $1-r_\ell$. The expectation of the survival indicator for the random restrictions equals the product in (A). A prime with two restrictions has coincident roots exactly when it divides $N$. In particular two distinct roots cannot occur at 2.

For each realization and each active prime write $\rho_\ell$ for the number of distinct forbidden residues, so $1\le\rho_\ell<\ell$ and $\rho_\ell\le2$. Use squarefree divisors from the active primes only. For $d$ the forbidden progression count has main term $x\rho(d)/(2ed)$ and error $O(\rho(d))$, where $\rho(d)=\prod_{\ell\mid d}\rho_\ell$. Put $g(\ell)=\rho_\ell/\ell$, $h(\ell)=g(\ell)/(1-g(\ell))$ for this sieve alone. At $Z_0=x^{.07}$ prescribe
\[
 \sum_{d\le Z_0,\ l\mid d}\lambda^{\rm sv}_d g(d)=\mu(l)h(l)/G,
 \qquad G=\sum_{l\le Z_0}h(l).
\]
Inversion gives $\lambda^{\rm sv}_1=1$ and $|\lambda^{\rm sv}_d|\le h(d)/g(d)\le d$. Expanding the square gives diagonal value $1/G$ by the identity for $g([d,d'])$ in the [direct sieve §2](c3-direct.md). The total rounding term is
$O((\sum_{d\le Z_0}|\lambda^{\rm sv}_d|\rho(d))^2)=O(Z_0^6)=O(x^{.42})$.
Under the full finite Euler weights $h(l)$ the expected $\log l$ is
\[
 \sum_\ell g(\ell)\log\ell\le 2\sum_{\ell\le V}\frac{\log\ell}{\ell}
          \le .021L
\]
eventually. Markov therefore retains at least $1-.021/.07$ of the full mass under the cutoff. This yields the stated sieve main bound with $\prod(1-\rho_\ell/\ell)$ uniformly in the random choices.

For the expected product compare to the two separate Mertens products at $U,V_1$. At primes dividing $e$ the loss is at most $(1-1/\ell)^{-2}$, giving $\kappa_e^2$. At a prime of $N$ with both constraints the ratio is at most $(1-1/\ell)^{-1}$. Their product is bounded by $N/\varphi(N)\ll S$, by the defining Euler product. At other primes with both constraints the expected factor is $1-2/\ell+r_\ell/\ell$, whose ratio to $(1-1/\ell)^2$ is at most $1+4r_\ell/\ell$. With only the random constraint the ratio is at most $1+2r_\ell/\ell$. The deterministic-only factors agree. Independence gives a total bound $O(S\kappa_e^2/(\log U\log V_1))$. Both initial weights now cancel the $S$ and cost at most a fixed multiple of $\log V_1/S$. Finally $x^{.42}L\ll x^{.66}/L\ll x/(e\log U)$ for $e\le x^{.34}$. This proves (A) and covers all $e\le x^{.31}$ used in compact (5).

## 4. Uniformity of the small-factor deletion

For $\eta\le1/(100R)$ every $n$ in the deletion contains a prime $p<x^\eta\le U$. The selected $d$ of §2 has no factor $\le U$, so the outside choice $e=pd$ in (A) simply requires restoring $r_p$ once, even for $p^2\mid n$. Since $\kappa_{pd}\le2\kappa_d$, the additional harmonic factor is
\[
                 \sum_{p<x^\eta} r_p/p\ll R\eta .
\]
This is also true if $x^\eta<2$ by the empty sum. For $\eta>1/(100R)$, drop the least-factor condition and use $e=d$ at cost $1\le100R\eta$. The unrestricted harmonic sum on $d$ is bounded by
\[
 \prod_{U<\ell\le V}\left(1+\frac{15}{\ell}(1-1/\ell)^{-2}\right)
 \ll \exp\left(15\sum_{U<\ell\le V}1/\ell\right)\ll R^{15}.
\]
The higher-order terms cost a bounded Euler product uniformly down to $U=2$. Together with $1/\log U=100R/L$ the exponent is $1+15+1=17$.

When $U<2$ we have $R>L/(100\log2)$. The compact paper's $O(xL^2)$ crude bound suffices for sufficiently large $N$ at fixed $\eta$. For a uniform variant, keep the factor belonging to the least prime $p<x^\eta$ at cost $R\eta$ and bound the remaining factors by $\tau(n)$ up to an absolute constant. Since $a_n+b_n\ll L$, the result is $O(R\eta x L^2)\ll\eta R^{17}x/L$ as well. Integrating this frequency bound against $|\widehat\Phi|/(2\pi)$ gives (3), with a constant bounded by an absolute multiple of
$\int(1+|\xi|)^{17}|\widehat\Phi(\xi)|d\xi<\infty$. In particular the constant need not be uniform over all smooth cutoffs. The choice of $\eta$ after fixing $\Phi$ is essential.


## 5. Order of the choices and reduction to squarefree inputs

First take $\varepsilon\in(0,.001)$ sufficiently small that the thin-layer loss in §1 is at most $.00001\Pi$ up to vanishing errors. Fix an admissible smooth cutoff. Next take a sufficiently small fixed $\eta\in(0,\zeta)$ so the bound in (3) is at most $.00001\Pi$, remembering $x/L=2\Pi$. This order of choice permits constants depending on $\Phi$ even when $\varepsilon$ is very small. For the remaining nonsquarefree inputs the count is bounded by
\[
 \sum_{m\ge x^\eta}x/m^2\ll x^{1-\eta}.
\]
Moreover $\Omega(n)\le\lfloor1/\eta\rfloor$, so $|H_\Phi(n)|\le\tau(n)\le2^{\lfloor1/\eta\rfloor}$. With $a_n+b_n\ll L$ this costs $o_\eta(\Pi)$. The lower constant before absorbing vanishing terms is at least $.001060188-.00002=.001040188$, leaving room for (1) with $.00102$. All error absorptions are for sufficiently large $N$ after fixing the parameters. In particular this does not establish the result for a choice $\eta=\eta(N)$ tending to zero.

On a miss the prime sum on the left vanishes, so $\mathcal T_{\Phi,\eta}\ge .00102\Pi$. On its support write $n=pr$ with the unique least prime $p<z$. Squarefreeness gives $p\nmid r$ and $\lambda(pd)=-\lambda(d)$ for $d\mid r$, since adding this small prime does not affect $d_+$. Thus the stated difference of cutoff values is exact. Replacing $t(p)$ by the left endpoint $u_j$ costs at most $\tau(r)\|\Phi'\|_\infty\Delta$ pointwise. The total of $a_n+b_n$ over $P^-(n)\ge x^\eta$ is $O_\eta(\Pi)$ by (A) with $e=1$, $U_0=x^{\min(\eta/2,.01)}$ and $r_\ell=0$ for all $\ell\le U_0$. This gives an error $O_{\eta,\Phi}(\Delta)\Pi$ in the weighted sum.

On this range $|A_j(r)|\le\tau(r)\le2^{\lfloor1/\eta\rfloor}$ because both cutoff values are in $[0,1]$. The bound holds as well for the resulting sum (2), whose right variable is rough and satisfies $x^{1-\zeta}/2<r\le x$. Only the product interval couples the two variables there. If the coefficient is required on a larger domain, extend it by zero outside the allowable range. The raw formula need not be uniformly bounded on arbitrary integers. For example take a last band with $u_j>.14$ and let $r$ be the product of all primes in $(x^{.40},x^{.41})$. Each singleton has $\lambda=-1$ and cutoff difference one, the empty divisor contributes zero and all pairs and larger divisors exceed $Y$. The sum tends to minus infinity. Such $r$ exceed $x$, so this causes no problem for (2).

## 6. A direct same-band error bound

Two distinct primes $p,p'$ in one of the half-open bands satisfy
\[
 e=pp'<z^2=x^{2\zeta}<x^{.3326}<x^{.34}.
\]
Apply (A) with this $e$, the same $U_0$ and all $r_\ell=0$. Neither of the two primes is sifted out by $U_0$. Since $\kappa_{pp'}^2\le16$, the total mass on rough multiples of this pair is at most $O_\eta(x/(Lpp'))$. The same bound with a changed constant holds after inserting the absolute value of $A_j$. Summing over all ordered pairs can only overcount the excluded inputs. For each fixed partition put
\[
 s_j=\sum_{x^{u_j}\le p<x^{u_{j+1}}}p^{-1}
       =\log(u_{j+1}/u_j)+o(1).
\]
By Mertens and the telescoping sum,
\[
 \sum_j s_j^2\le \left(\max_j s_j\right)\sum_j s_j
 \le(\Delta/\eta)\log(\zeta/\eta)+o_{\eta,\{u_j\}}(1).
\]
Endpoint changes of a single prime cost at most $x^{-\eta}$ per endpoint. Consequently the collision loss is $O_\eta(\Delta)\Pi+o_{\eta,\{u_j\}}(\Pi)$. This proof uses no additional free prime. In the original proof two factors alone cannot have product in the interval since $z^2<x/2$. For three or more, leaving a third prime free also gives a valid sieve scale since $x$ divided by all fixed factors is at least $x^\eta$ whenever the tuple is feasible.

After collisions are removed, the other prime factors must all be at least $x^{u_{j+1}}$. Conversely that condition and the squarefree restriction on $r$ force the displayed $p$ to be the unique least factor of the squarefree product. The closed-left, open-right band convention counts each product exactly once, including a possible endpoint prime. No factor at $z$ is a left variable.

Take a fixed sufficiently fine partition after $\eta,\Phi$ are fixed, for example a uniform partition with a sufficiently large finite number of bands. The two losses involving the mesh can be made strictly less than $.00002\Pi$ in total, with room for the vanishing terms at sufficiently large $N$. This proves (2) at $.001\Pi$ on every such miss. A bound $.0009\Pi$ from above for the whole sum, or a separate $o(x/\log x)$ estimate for each fixed band, would contradict it. The fractional sieve controls positive mass. Establishing a signed upper bound of that size at each fixed even integer remains open in this argument.

This is a paper review of the stated reduction. No Lean or submission was run.
