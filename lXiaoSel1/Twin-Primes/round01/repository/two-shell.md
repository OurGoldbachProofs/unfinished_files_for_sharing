# R1 paper note: a two-shell target and an unconditional upper bound on every other shell

2026-12-13 UTC. For independent paper review. No assertion of novelty, Lean validation, or resolution of twin primes. Companion [inventory](repository-audit.md), exact-arithmetic script, [bounds](constants.json).

## Contract and result

Take integral $X\to\infty$, $I=[X,2X-2]$, $L=\log X$, $\mathfrak S=2\prod_{p>2}(1-(p-1)^{-2})$, $M=\mathfrak S X/L^2$, $t=\mathfrak S/L$. Let $P^-(n)$ be the least prime factor, $\Omega(n)$ count factors with multiplicity. For $b=39/250=.156$ or $.17$ set
$$D_k=\{n\in I:P^-(n)>X^b,\ \Omega(n)=k\},\qquad H_k=\#\{n\in D_k:n+2\text{ prime}\},\qquad R_b=\sum_{k\ge1}H_k.$$
All primes of $I$ exceed $X^b$, hence $T=H_1=R_b-\sum_{k\ge2}H_k$ counts twins. Eventually $k\le\lfloor1/b\rfloor$ for our two fixed choices. All tests use shift **plus two**.

For $b=.156$ we obtain
$$R_b/M \ge 3.163142600+o(1),\qquad (H_4+H_5+H_6)/M \le 0.456010+o(1),\qquad |D_2\cup D_3|/(X/L)\le 2.485414+o(1).$$
Therefore this **unproved** input on any unbounded sequence of these same scales suffices:
$$ H_2+H_3\le (1.08+o(1))\,t\,|D_2\cup D_3|. \tag{U23}$$
Indeed $3.163142600-0.456010-1.08(2.485414)>0.0228$, so this would imply $T\ge0.0228 M$ eventually along the sequence. It asks about a single test on only two composite strata; it does not require a control annulus, all-adversary hardness or the HL asymptotic. It is stronger than mere infinitude in the conclusion it would deliver. The sieve used for the other shells only yields coefficient **4**, not 1.08.

## 1. Lower sieve

Standard inputs: J. Wu, [On values taken by the largest prime factor of shifted primes](https://doi.org/10.1017/S144678871800023X), (2.1) (Bombieri–Vinogradov with both maxima and $\pi(y)/\varphi(d)$), Lemma 3.1 (Rosser–Iwaniec linear sieve; [pp. 135, 137–138](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/72EAECCAFD5999EB571250462322EF91/S144678871800023Xa.pdf/on-values-taken-by-the-largest-prime-factor-of-shifted-primes.pdf)), PNT and Mertens' theorem; in §2 [multiplicative large sieve, Drappeau Lemma 3.3](https://arxiv.org/pdf/1504.05549#page=8), [Siegel–Walfisz, Zorin-Kranich Thm 5.4](https://arxiv.org/pdf/1403.4085#page=17). Prime powers contribute $O(\sqrt Y\log^2Y)$ in the latter and partial summation gives prime-character sums. No effective initial scale is claimed.

Sieve $p-2$ over primes $p\in[X+2,2X]$. For odd squarefree $d$ the count with $d\mid p-2$ has main term $(\pi(2X)-\pi(X+1))/\varphi(d)$; (2.1) gives summed absolute error $O_A(X/L^A)$ for $d\le D=X^{1/2}/L^B$, $B$ sufficiently large. The prime 2 need not be sieved. For odd primes $\ell$, $g(\ell)=1/(\ell-1)$ and
$$ V(z)=\prod_{2<\ell\le z}(1-g(\ell))=(\mathfrak S+o(1))e^{-\gamma}/\log z$$
by $1-1/(\ell-1)=(1-1/\ell)(1-1/(\ell-1)^2)$. Mertens' error $O(1/\log z)$ and the converging tail $O(1/z)$ give Wu's product condition. With $z=X^b$, $s=\log D/\log z=1/(2b)+o(1)\in(2,4)$, $f(s)=2e^\gamma\log(s-1)/s$, integrating $uF(u)=2e^\gamma$ for $1\le u\le3$. Consequently
$$R_b/M\ge r(b)+o(1),\qquad r(b)=4\log((1-2b)/(2b)). \tag{1}$$

## 2. Uniform product-shell upper bound

For each fixed $k\ge2$ here, set $u_k=1-\sum_{j<k}u_j$ and
$$ c_k(b)=\frac1{k!}\int_{\min_i u_i\ge b}\frac{du_1\cdots du_{k-1}}{u_1\cdots u_k}.$$
We claim
$$ |D_k|=(c_k(b)+o(1))X/L,\qquad H_k\le (4c_k(b)+o(1))M. \tag{2}$$
Ignore repeated factors at cost $\sum_{X^b<r\le\sqrt{2X}}2X/r^2=O(X^{1-b})=o(M)$; an integer has at most $k!$ ordered prime tuples. Other products appear precisely $k!$ times.

**Mass.** Fixing the first $k-1$ factors with product $d$, the final prime is in $[X/d,(2X-2)/d]$, constrained above $X^b$. Where $\sum_{j<k} u_j\le1-b$, $u_j=\log p_j/L$, PNT gives $(1+o(1))X/(d L u_k)$ uniformly. Endpoint changes cost $O_k(X^{1-b})$ in total since $d\ll X^{1-b}$ and multiplicities are bounded. The boundary strip $1-b<\sum_{j<k}u_j\le1-b+(\log 2)/L$ contributes $o(X/L)$: use $O(X/(dL))$, and $\sum_{X^u<p\le X^v}1/p\to\log(v/u)$ on $[b,1]$. Products of these finite measures converge on regions of boundary measure zero; enclose the strip in a fixed-width strip then shrink that width. This also works for endpoints $(1+o(1))X,(2+o(1))X$.

**Outer boxes.** Partition each prime axis above $X^b$ into half-open geometric cells of ratio $1+L^{-2}$. Retain boxes meeting the interval-product range; there are $O_k(L^{3k})$. Every tuple belongs to only one box. Their combined ordered mass is at most $(k!c_k(b)+o(1))X/L$ by the preceding estimate, since all products lie in $[X(1+L^{-2})^{-k},2X(1+L^{-2})^k]$. No short interval asymptotic is being assumed.

**Congruences.** In one box write the product as $uv$, $u$ the first prime, $U,V$ the two scales with $UV\asymp X$ and $U,V\gg X^b$. Its count factors into a convolution of nonnegative sequences $\alpha_u,\beta_v$ supported at $U,V$, bounded by $1,(k-1)!$ by unique factorization. For box mass $Z$, for each fixed $A$ and $B$ sufficiently large uniformly over boxes,
$$\sum_{\substack{d\le D\\d\ {\rm odd}}}\left|\sum_{uv\equiv-2\bmod d}\alpha_u\beta_v-Z/\varphi(d)\right|\ll_{A,b,k}X/L^A. \tag{3}$$

* For the principal character, products not coprime to $d$ have a prime factor $r>X^b$ dividing $d$. There are $O_k(X/r)$ per $r$. Since $\varphi(rs)\ge\varphi(r)\varphi(s)$ and $\sum_{s\le D}1/\varphi(s)\ll\log(2D)$, the total error is $O_k(X L\sum_{r>X^b}1/(r(r-1)))=O_k(X^{1-b}L)$. The reciprocal-totient bound follows by summing $n/\varphi(n)=\sum_{j\mid n}\mu^2(j)/\varphi(j)$.
* Write $d=f h$ for each remaining character, of conductor $f>1$. Each primitive character $\chi\bmod f$ induces at most one at $d$ with the factor $1_{(uv,h)=1}$. At fixed $h$ this restriction factors and remains in **both** sequences. The phase from $-2$ has modulus one, and $1/\varphi(fh)\le1/(\varphi(f)\varphi(h))$.
* For $f\le L^J$, Siegel–Walfisz gives $\sum\alpha_u\chi(u)1_{(u,h)=1}\ll_{J,H,b} UL^{-H}$ for any fixed $H$. Omitting primes dividing $h$ costs only $O(L)$, and the estimate is uniform at both endpoints. The second sum is $O_k(V)$. Summing with the reciprocal totients costs $O(L^{J+1})$, absorbed by $H$.
* For $f\sim F>L^J$ and fixed $h$, use $1/\varphi(f)\le(f/\varphi(f))/F$ and Cauchy–Schwarz over primitive characters. The multiplicative large sieve bounds the result before the $1/\varphi(h)$ factor by
$$\ll_k F^{-1}\{(U+F^2)(V+F^2)UV\}^{1/2}\ll_k X/F+X/\sqrt U+X/\sqrt V+\sqrt X F.$$
Summing over dyadic conductors and $h$ costs $O(L^2)$. Choose $J,B>A+4$; $F\le D$, and the middle terms have a power saving. Truncated dyads can be extended after taking absolute values. This proves (3).

**Upper sieve.** Sieve $uv+2$ in each box at $z'=D^{1/2}$. All primes of size $\asymp X$ pass. The local density remains $1/(\ell-1)$ for odd primes; coprimality is accounted for in (3). With $s'=2$ and $F(2)=e^\gamma$, the upper bound is $(4+o(1))\mathfrak S Z/L+O_{A,k,b}(X/L^A)$ uniformly. Take $A>3k+4$ before choosing $B$ and sum over actual ordered masses. Divide by $k!$ and restore repeated factors. This proves (2).

## 3. The earlier Goldbach split, and what not to combine

For $b=.17$, $a=.18$, an older accounting identity splits rough composites according as they have a divisor in $[X^a,2X^{1-a}]$. Outside this central region, $n=rq$ with primes $X^b<r<X^a$, $q>2X^{1-a}$. In fact if a prime exceeds the upper cutoff its complementary divisor is below $X^a$ and must be prime since $X^{2b}>X^a$. Otherwise if all primes are below $X^a$, multiplying until first crossing $X^a$ yields a central divisor, since $X^{2a}\le 2X^{1-a}$. The converse is immediate. Changing the old endpoint at $X^b$ costs $O(X^{1-b})$ integers at most.

Drop $q>2X^{1-a}$ for an upper bound. The argument of §2 for $r\in(X^b,X^a)$ with the second factor prime gives
$$ H_{\rm skew}/M\le4\int_b^a\frac{du}{u(1-u)}+o(1)=4\log\frac{a(1-b)}{b(1-a)}+o(1).$$
Here $r<q$ is forced so no extra $1/2$. The discarded constraint can matter only if $r$ is within a fixed factor of $X^a$, of capacity $o(X/L)$. For $b=.17$ the upper coefficient is below $0.277119098$, versus (1) at $2.653176869\ldots$; $2.37$ units for the remaining central composite hits would suffice. This is for $+2$, not the old reflection $2X-n$.

**Do not combine eliminations blindly.** Charging factor 4 both for skew products and for every $\Omega\ge4$ leaves the central two/three-factor budget below $0.975$ times its natural capacity at $.17$, or below $0.874$ at $.156$. A generic natural-rate bound would no longer suffice. Keeping all of $D_2\cup D_3$ instead yields the workable target 1.08. These comparisons are about this budget, not an impossibility theorem.

## 4. Arithmetic certification and scope

$c_2=\log((1-b)/b)$. By symmetry and $\sum u_i=1$,
$$c_k=\frac{1}{(k-1)!}\int_{\substack{u_i\ge b,\ i<k\\\sum_{i<k}u_i\le 1-b}}\prod_{i<k}\frac{du_i}{u_i}.$$
The script divides each axis into 8192 intervals of width $(1-kb)/8192$. It rounds scaled reciprocal factors up at lower corners of all cells meeting the simplex interior for upper bounds, and down at upper corners of contained cells for lower bounds. Exact integer polynomial multiplication sums these products by total grid index, using a base larger than the mass of the entire polynomial power to prevent carries. For logs it brackets the arctanh series by a geometric tail. Output is rounded outward. This certifies only continuum constants; no numerical computations substitute for the analytical argument.

Outstanding: establish (U23) or another adequate joint one-sided estimate without inserting $T$ or invoking a conjecture of similar strength. Replacing (U23) by $H_2+H_3<R_b-H_{\ge4}$ would just rename $T>0$. No historical proof or theorem about a different shift supplies (U23) in this note.
