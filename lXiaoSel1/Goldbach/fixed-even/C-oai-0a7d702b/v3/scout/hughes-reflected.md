# Reflected products of separated bands

12 December 2026. **First draft for independent proof review.** The claim below is conditional on GRH for Dirichlet $L$-functions and the register norm estimate in a recent preprint. It does not establish the fixed-power input [mu-window (3)](mu-window.md), or a binary Goldbach theorem. No Lean execution or verification has been done here.

## 1. Source and proposed conclusion

Write H for [S. D. Hughes, *Two-point Chowla and multiplicative functions at shifted primes*, 2612.15815v1](https://arxiv.org/pdf/2612.15815v1), submitted 9 December 2026, text, PDF SHA-256 a30be129bd79ce346a8f570bc9ee379bd5770c707cb1b65cec4af2ccf64c5bda. H, [Theorem 12 p. 5](https://arxiv.org/pdf/2612.15815v1#page=5), estimates $\Lambda(ah-\nu)-\Lambda_w(ah-\nu)$ with **fixed** nonzero $\nu$. Its bilinear Theorem 28, pp. 28–29, also has fixed shift. H explicitly cautions about this in [Remark 44 p. 44](https://arxiv.org/pdf/2612.15815v1#page=44). Below the prime argument is $N-ah$ for $N=2x$, which changes the geometry and the major arcs. Constants hidden in H for fixed $\nu$ are not used as uniform constants.

Let $L=\log x$, fix $c\ge2$, $0<\theta<1/2$, $0<\kappa<\min(\theta,(1-2\theta)/3)$, and put
\[
 f=\exp(L^\kappa),\quad Z=\exp(L^{1-\kappa}),\quad
 y=\exp(L^{1/10}),\quad U=x^{1/5},\quad E=x^{1/100}.
\]
Use $K$ ordered bands $\mathcal P_i=(e^{w_i},e^{c w_i}]$ of primes as in [H §2 p. 7](https://arxiv.org/pdf/2612.15815v1#page=7), where $w_1\ge L^\kappa$, $w_{i+1}\ge8c w_i$, $c w_K\le L^\theta$. Write $\mathcal A=\{p_1\cdots p_K:p_i\in\mathcal P_i\}$, $V_i=\sum_{p\in\mathcal P_i}1/p\asymp_c1$. Allow any independent weights $\xi(p)$ of modulus at most one, with $\xi(a)=\prod_{p\mid a}\xi(p)$. Set $P(n)=1_{n\text{ prime}}\log n$, $R_z(n)=1_{P^-(n)>z}$, $\Lambda_z(n)=R_z(n)\prod_{p\le z}(1-1/p)^{-1}$.

**Claim under the two inputs above.** For every fixed $A>0$ choose a sufficiently large fixed $K$. Uniformly over large even $N$ and these choices of bands and weights,
\[
 \sum_h\left|\sum_{\substack{a\in\mathcal A\\x/2<ah\le x}}
      \xi(a)\big(P(N-ah)-\Lambda_y(N-ah)\big)\right|\ll_A xL^{-A}.    \tag{1}
\]
The implied constants may depend on the fixed parameters. One can replace $p\le y$ in the model by $p<y$. A single extra cutoff prime changes the sum by $\ll x L^{O(1)} y^{-1/2}$ by Cauchy and $\sum_{n\le x}\tau(n)^2\ll xL^3$.

The support is crucial. Each $a$ has $K$ distinct prime factors in specified bands and
\[
              f^K\le a\le\exp(KL^\theta)=x^{o(1)},\qquad
              h=x^{1-o(1)}
\]
on the summation range. A unit phase $\gamma(h)$ can take the sign of the inner sum. Thus the estimate covers arbitrary bounded functions of the cofactor, including a prime restriction, but gives no pointwise bound at a prescribed cofactor. It does not cover a single prime factor of fixed positive exponent. For fixed $\varepsilon>0$, these $a$ are eventually all below $x^\varepsilon$.

### External input map

* The nonclassical input is H, [§§4–7 pp. 23–28](https://arxiv.org/pdf/2612.15815v1#page=23), specifically the bound for the **operator norm on the sectors $|E'|\le KR$** inside the proof of Theorem 24, (4.5), (5.4), Lemmas 25–27. We specify its use in §4 below. The mere assertion about a single moment at one vector would not suffice.
* The elementary complete-sum bound needed for a root count is H, [(9.1) p. 39](https://arxiv.org/pdf/2612.15815v1#page=39). The character large sieve, Vaughan identity, PNT and principal twisted Möbius estimate are used in the forms of H, [§3 pp. 19–23](https://arxiv.org/pdf/2612.15815v1#page=19) and [Lemma 30 p. 30](https://arxiv.org/pdf/2612.15815v1#page=30). The roles of the residue and the new coprimality conditions are checked below.
* GRH is used only for **nonprincipal** character sums of $\mu R_Z$ with conductor potentially of order $N$. We derive the bound below directly from zero-freeness in $\Re s>1/2$. No application of GRH to an arbitrary Cauchy weight or an arbitrary truncation of the Möbius function is asserted.

## 2. Reduction to a bilinear estimate

By duality put $F(t)=\sum_{ah=t,\ a\in\mathcal A}\xi(a)\gamma(h)$ with $|\gamma|\le1$, giving $|F(t)|\le\tau(t)$. We may restrict to $(t,N)=1$ by setting the weights on band primes dividing $N$ and on cofactors noncoprime to $N$ to zero. Indeed if $n=N-t$ is prime with $x\le n<3x/2$ then $(n,N)=1$ for sufficiently large even $N$ since $0<t<n$ except possibly at $t=x$, where $x$ would have to be prime and $t=ah$ composite. For the model, a common prime must exceed $y$ and the cost is $\ll xL^{O(1)} y^{-1/2}$ by Cauchy over $t$, since $\sum_{p\mid N,\ p>y}1/p\ll L/y$. Prime powers cost $x^{1/2+o(1)}$.

Use Vaughan's decomposition on $\Lambda(n)R_Z(n)F(N-n)$ for $x\le n<3x/2$, as on [H p. 22](https://arxiv.org/pdf/2612.15815v1#page=22). Prime powers of small primes are negligible. The Type II term has $n=mk,\ m,k>U$, coefficients
\[
       \mu(m)R_Z(m),\qquad c_U(k)R_Z(k),
       \qquad c_U(k)=\sum_{\ell\mid k,\ell>U}\Lambda(\ell)\le\log k.
\]
Both factors may be restricted to units modulo $N$. Dyadically localize $m,k$ and use Perron at half-integer endpoints for $mk$, truncated at $x^3$. This costs $O(L)$ in the integral of the absolute kernel and error $\ll x^{-2}$ per product of size $\asymp x$, before divisor weights. Thus it suffices, with any fixed desired $D_*>0$, to prove
\[
 \sum_{ah+mk=N}\xi(a)\gamma(h)\alpha_m\beta_k\ll xL^{-D_*},            \tag{2}
\]
where $a\in\mathcal A$, $(a,N)=1$, $m\sim M$, $k\sim T$, $MT\asymp x$, $M,T\ge x^{1/6}$. Here $\alpha_m=\mu(m)R_Z(m)1_{(m,N)=1}m^{iv}$ on a subinterval, $|v|\le x^3$, and $\beta_k$ is arbitrary of modulus $\le 2L$ on a subinterval with $R_Z(k)=1,\ (k,N)=1$. An arbitrary extra restriction on $h$ is absorbed in $\gamma$.

### 2.1. Type I and the model match

For clarity, the other two sums in Vaughan's identity have $n=dk$ with $d\le U$, coefficients $\mu(d)R_Z(d)(\log n-\log d)R_Z(k)$, and $n=d\ell k$ with $d,\ell\le U$, coefficients $-\mu(d)\Lambda(\ell)R_Z(d\ell)R_Z(k)$. Expand $R_Z(k)$ by Möbius divisors $e$ composed of primes $\le Z$, truncating at $E$. Do the same with $R_y(n)$ for the model. These truncations cost $O(x L^{O(1)}\exp(-c_1L^\kappa))$ for some $c_1>0$. Indeed any lost term has the full $Z$-smooth part of $n$ larger than $E$. The count is $\ll x E^{-1/\log Z}\prod_{p\le Z}(1-p^{-1+1/\log Z})^{-1}\ll x L^{O(1)}e^{-L^\kappa/100}$, and Cauchy pays fixed divisor moments of $n$ and $N-n$.

Group the resulting divisors as $j=de,d\ell e$ or $e$ and omit $(j,N)>1$. They satisfy $j\le x^{0.41}$, with fixed divisor and log bounds on the weights $W_j$. Handle the factor $\log n$ by summation by parts on the interval in $t=N-n$. For each subinterval $I$ the needed Type I formula is
\[
 \sum_j W_j\sum_{t\in I,\ t\equiv N\ (j)}F(t)
 =\sum_{r\le R_0}\sum_{\psi\bmod r}^*\overline{\psi(N)}
       \sum_{t\in I} F(t)\psi(t)V_r(t)+O(x L^{C_2}R_0^{-1/3}),
 \quad V_r(t)=\sum_{\substack{r\mid j\\(j,tN)=1}}\frac{W_j}{\varphi(j)}. \tag{3}
\]
Here $R_0$ is an arbitrarily large fixed log power, hence $R_0\le f^{1/10}$. In H Lemmas 21–22, (3.1) remains uniform because the moduli are coprime to $N$, so $a$ must be a unit mod $j$ in any contributing progression. Each $a$ allows at most $O(x/(aj)+1)$ choices of $h$. Lemma 21 has no dependence on the residue, and the proof of Lemma 22 uses the residue otherwise only through characters of modulus at most one in absolute value. Thus (3) follows with $C_2$ fixed independently of $R_0$. The large-sieve estimate there uses only $a$ in dyadic ranges $Y\gg f$, $Y=x^{o(1)}$, and $h\ll x/Y$ with arbitrary bounded weights.

As $r\le R_0<Z$, the condition $r\mid j$ requires $r\mid e$. The rough $d$ sum with weight $\mu(d)/\varphi(d)$ and $(d,tN)=1$ is exponentially small in $L^\kappa$, and with weight $-\mu(d)\log d/\varphi(d)$ is $\prod_{p\le Z}(1-1/p)^{-1}(1+O(L/Z))$ up to the same type of error, by H Lemma 23. Its proof works for $tN\le2x^2$ since the only size bound needed is $O(L)$ distinct prime factors. For the $d\ell$ sum omit common prime divisors with cost $O(L^{O(1)}/Z)$ by summing $\sum_{p>Z}p^{-2}$, using $\varphi(d\ell)\ge\varphi(d)\varphi(\ell)$, then separate. Thus only the $-\log d$ term survives. Its remaining factor in (3) is
\[
 \prod_{p\le Z}(1-1/p)^{-1}
       \sum_{\substack{e\mid\prod_{p\le Z}p,\ r\mid e\\(e,tN)=1}}
          \frac{\mu(e)}{\varphi(e)} ,
\]
up to the preceding errors, where extending $e>E$ is harmless by the same Rankin bound with reciprocal totients. For the model replace $Z$ by $y$. These expressions vanish together if $r$ is nonsquarefree or $(r,tN)>1$. Otherwise their ratio is $1+O(L/y)$ by multiplying the local ratios $1-(p-1)^{-2}$ for $y<p\le Z,\ p\nmid tN$ and $p/(p-1)$ at the remaining primes. Here 2 divides $N$, so no zero factor at 2 occurs. The sums over small conductors and characters cost at most log powers, and choosing $R_0$ large enough proves that the Type I terms give the stated model with error $O_A(xL^{-A})$.

## 3. Cauchy and a comparison operator

Take $J=\lfloor L^\kappa\rfloor$, $R=\lceil L^{\theta+2\kappa}\rceil$ and the smooth functions $\psi_0,\psi_1$ and arcs $\mathfrak M_1$ of [H §4 pp. 23–24](https://arxiv.org/pdf/2612.15815v1#page=23). Here $\psi_0$ is supported on $[1,4]$ and forms a dyadic partition, $\psi_1$ equals one on $[-4,4]$ and has compact support, and the arcs are centered at fractions of denominator $\le L^{A_0}$ with radius $2L^{A_0}/Y$. The parameter $A_0$ is a large fixed constant. Split $a\asymp Y$ with $\psi_0(a/Y)$. Cauchy in $h$ costs $O(x/Y)$ in the square. After dropping $\gamma$, extend the $h$ sum to all integers, allowed since we sum squared moduli. Thus the required second moment $Q_Y$ is the sum over $a,b\in\mathcal A$ coprime to $N$ of
\[
 \xi(a)\overline{\xi(b)}\psi_0(a/Y)\psi_0(b/Y)
 \sum_{(N-mk)/a=(N-rs)/b\in\mathbb Z}
              \alpha_m\overline{\alpha_r}\beta_k\overline{\beta_s}.
\]
An inessential fixed factor $\prod_i V_i^{-2}$ can be inserted as in H. The target is $Q_Y\ll xY L^{-2D_*-4}$. Pairs $(a,b)>1$ number $O(Y^2/f)$ since the common prime exceeds $f$. For fixed $a$, the sum of $\tau(N-ah)^2$ on $N-ah\asymp x$ is $\ll(x/Y)L^3$ by H p. 30, using $(a,N)=1$ and $\tau^2\le\tau_4$. Deleting the largest factor of four leaves a divisor $\ll x^{3/4}$ with at most $4\tau_3(d)$ choices, and the progression in $h$ is reduced. Cauchy thus disposes of these pairs with arbitrary log savings.

For $(a,b)=1$ the condition is $t=bmk-ars=N(b-a)$. With $j=t/N$ the comparison term is zero if $N\nmid t$, and otherwise equals
\[
       H_N(t;a,b)=\psi_1(j/Y)
              \int_{\mathfrak M_1}e(\theta'(j-b+a))\,d\theta'.          \tag{4}
\]
Define $Q_Y^{\rm maj}$ by using (4) for every $a,b$. Since $N\mid t$ implies $rs\equiv b\bar a\,mk\bmod N$, there are $O(1)$ choices of the product $rs$ for each product $mk$, and conversely. This replaces the $O(|\nu|)$ bound at [H p. 31](https://arxiv.org/pdf/2612.15815v1#page=31). By $2uv\le u^2+v^2$ and the divisor moment, the absolute cost per pair is $\ll xL^{5+3A_0}/Y$. Pairs sharing a prime can again be removed. Even the absolute sum over all pairs of the raw and comparison terms is $\ll xY L^{5+3A_0}$. For either term $t=0$ costs $\ll xL^{5+3A_0}$ after restricting to coprime pairs. Indeed the raw equality then fails, and $mk=a\ell,\ rs=b\ell$ with $\ell\ll x/Y$ in the comparison.

### 3.1. An enlarged congruence lattice

In the remaining difference replace $\xi(a)\overline{\xi(b)}$ by $\sigma(a)\overline{\sigma(b)}$ with independent unit phases of mean $\xi(p)$ on the allowed primes and take expectation. This uses $(a,b)=1$. Follow [H pp. 32–33](https://arxiv.org/pdf/2612.15815v1#page=32) with lists $G=(G_i)$ of $J+1$ distinct primes from each band, **excluding primes dividing $N$**. Joining two lists means their intersection in each band has $J$ elements. Write $D$ for the product of the common primes, $b$ for the product of those removed from $G$, $a$ for the product of those added to obtain $G'$. Localize $d_0\le D<2d_0$. Put
\[
    A=d_0 Y M,\quad B=T,\quad W=[A,16A]\times[B,2B],\quad
    P=(Dbm,s)^{\rm t},\quad Q=(Dar,k)^{\rm t}.
\]
Then $\det(P,Q)=Dt$. For a fixed pair of scales call the shorter coordinate the one with smaller scale $A,B$, breaking ties by the first coordinate. For each residue $\rho\bmod N$ use the lattice
\[
 \mathcal L_\rho=\{P\in\mathbb Z^2:P_{\rm long}\equiv\rho P_{\rm short}\pmod N\}.
\]
It has covolume $N$. In each block take all points of $W$ primitive **in this lattice**, with states $(P,G)$ whenever $\prod G\mid P_1$. Points in different blocks are separate copies. Define the root coordinate $r_P=C_1/P_1\bmod1$ for any oriented lattice basis $(P,C)$ with determinant $N$. It is well-defined.

On joined states in a common block take the edge kernel of H (4.1), (4.4), using $\det(P,Q)/N$ in place of $\det(z,z')$. This means the edge vanishes unless $D\mid\det(P,Q)/N$, and otherwise it uses $j=\det(P,Q)/(ND)$ in the raw-minus-comparison formula (4), times the factors $d_0/D$, the dyadic weights and $\prod_i(V_i(J+1))^{-1}$. Write $K_{\rm ar}$ for this operator before imposing goodness and $A_{\rm ar}$ after imposing both endpoint tests [H (4.3) and the preceding test](https://arxiv.org/pdf/2612.15815v1#page=24) at $r_P,r_Q$. Use the constant
\[
             C_*^2=\prod_i (J+1)!\,V_i^{-(J+1)}
\]
in the state inner product. The endpoint function as in H (8.3) is
\[
 F_\sigma(P,G)=1_{(P_1P_2,N)=1}
    \overline{\sigma(\prod G)}\,\alpha_{P_1/\prod G}\,\overline{\beta_{P_2}}.
\]
We use the pairing with terms $F_\sigma(P,G)\overline{F_\sigma(Q,G')}$. On units modulo $N$ the block is unique, and sharing it is equivalent to $N\mid\det(P,Q)$. A point in the endpoint support is primitive in the lattice exactly when it is primitive in $\mathbb Z^2$, since a common divisor of its coordinates is coprime to $N$. If a prime divides both $Dbm$ and $s$ it exceeds $Z$, is coprime to $N$, and divides $t=Nj$ because all primes of $Db$ are below $Z$. For $0<|j|\ll Y<Z$ this is impossible. The other endpoint is identical. The already bounded case $j=0$ may be removed or enlarged at the same cost. Thus no nonzero terms are lost and projecting onto the desired primitive unit endpoints is exact. Also
\[
                   \|F_\sigma\|_*^2\ll AB L^2
\]
by the harmonic sum over lists [H (8.4) p. 32](https://arxiv.org/pdf/2612.15815v1#page=32), since a point contributing to the norm is in just one block.

Dividing the pairings by $d_0$ and summing over its dyadic values yields, as on H p. 36, the desired difference weighted by the probability that the $J$ independent harmonic draws per band have no repetitions, avoid $a,b$ and avoid primes dividing $N$. Indeed $C_*^2\prod_i(V_i(J+1))^{-1}=\prod_i J!V_i^{-(J+2)}$, and $1/D$ is the harmonic weight. The omitted probability is $\ll_K (J+1)^2/f+KJL/f$ by a union bound. Together with the preceding absolute estimates this costs less than any prescribed log power. The number of scales is $O(L)$.

## 4. Trace transfer for the enlarged blocks

The arithmetic replacement for [H Lemma 32 pp. 33–35](https://arxiv.org/pdf/2612.15815v1#page=33) is given here. The purpose of enlarging the blocks is that **all roots now have a uniform count**, without an imposed local condition at each prime dividing $N$.

### 4.1. Counting the roots

Write $A'=\min(A,B)$, $B'=\max(A,B)$. Reorder the rows of an oriented lattice basis so that the shorter coordinate comes first. It then has form
\[
        g=\begin{pmatrix}u&c'\\v&d'\end{pmatrix},\qquad
        \det g=\Delta=\pm N,\quad (u,c')=1,\quad 0\le c'<u .
\]
The sign is negative if rows were exchanged. The gcd condition follows since the short-coordinate projection of $\mathcal L_\rho$ is all of $\mathbb Z$. Conversely any such matrix determines a unique root and block. Indeed $(v,d')$ is a multiple of $(u,c')$ modulo $N$ by Bézout and the determinant, with unique multiplier, and equality of lattice indices gives a basis. The bounds on $c'$ choose a unique complement. Let $r=c'/u$. For squarefree $S_0=x^{o(1)}$ coprime to $N$, fix a matrix class $g_0\bmod S_0$ of determinant $\Delta$. For intervals $I_1,I_2\subset[1,16]$, $I_3\subset[0,1)$ the number with $(u/A',v/B',r)$ in their product and $g\equiv g_0\bmod S_0$ is
\[
 \frac{A'B'|I_1||I_2||I_3|}{\zeta(2)|{\rm SL}_2(\mathbb Z/S_0)|}
                 +O(A'B'x^{-1/600+o(1)}).                            \tag{5}
\]

For details adapt H Lemma 35, p. 39. For $u\equiv u_0\bmod S_0$, count $c',v\bmod uS_0$ with $(c',u)=1$, prescribed residues $c_0,v_0\bmod S_0$, and $c'v\equiv ud_0'-\Delta\bmod uS_0$, where $d_0'$ denotes the prescribed second diagonal entry. Write $S_1=(u,S_0)$, $S_2=S_0/S_1$. Modulo $u S_1$ one chooses a unit $c'\equiv c_0\bmod S_1$ and $v$ is forced. Modulo $S_2$ both entries are fixed. The count is $u\prod_{p\mid u,\ p\nmid S_0}(1-1/p)$. For the Fourier coefficient with frequencies $h,k$ the CRT and the $c_0$ condition give the upper bound
\[
 \frac1{S_1}\sum_{j_0\bmod S_1}
    |K_{uS_1}(\gamma h+j_0u,\gamma k(ud_0'-\Delta))|,
 \qquad \gamma S_2\equiv1\bmod uS_1 .
\]
If $0<\max(|h|,|k|)\le u^{0.02}$, the common gcd with $uS_1$ is at most $S_1u^{0.02}(u,N)$. Therefore H (9.1) bounds this by $\ll u^{0.76} S_0^2(u,N)^{1/4}$. Bracket the two interval indicators on the torus at scale $u^{-0.01}/100$ by smooth cutoffs. Zero frequency costs $O(u^{0.99})$ in smoothing error, the $O(u^{0.04})$ low frequencies cost $\ll u^{0.80}S_0^2(u,N)^{1/4}$, and the rest cost $O(u^{0.93})$ by smooth Fourier decay as in H. Split $B'I_2$ into periods of $uS_0$ and a remainder. The resulting error per $u$ is $\ll (1+B'/u) u^{0.99} S_0^2(u,N)^{1/4}$. Since
\[
   \sum_{u\asymp A'}(u,N)^{1/4}
       \ll A'\sum_{d\mid N}d^{-3/4}\ll A'\tau(N)=A'x^{o(1)}
\]
and $B'\ge A'\ge x^{1/6}$, the error in (5) follows. The zero-frequency main term is unchanged from H, by expanding $\prod_{p\mid u,\ p\nmid S_0}(1-1/p)$ and summing over $u\in A'I_1$ in its prescribed class. This proves (5).

### 4.2. Pullback, tests and coherent paths

Restore the original row order, obtaining an oriented basis $g_+$ of determinant $N$. For a point represented by $z$ in this basis the first physical coordinate divided by that of the root equals $\tau(z)=z_1+r_P z_2$ where we take the real lift
\[
              r_P=r\ \text{if }A\le B,\qquad
              r_P=r+\Delta/(uv)\ \text{if }A>B .
\]
The other physical coordinate ratio uses the other of $r,r+\Delta/(uv)$. Both coefficients and all first derivatives in the normalized root coordinates are $O(1)$ since $AB\asymp d_0Y x$ and $N=2x$. Primitivity in the lattice is now precisely primitivity of $z$. At $g_+ z$ the test coordinate is $\tau(w_z)/\tau(z)\bmod1$ with $\det(z,w_z)=1$. The edge kernel pulls back exactly to H (4.1) since $\det(g_+z,g_+z')=N\det(z,z')$. For each prime $p$ in a list the divisibility condition on the first coordinate is $[z]_p=\ker((g_+)_{1,\cdot}\bmod p)$, which is a line since $(p,N)=1$.

Along a path of length at most $2R$ from $e_1$, the bound $|\det(z,z')|\ll d_0Y$ and $1/16\le\tau(z)\le16$ give $|z_2|\ll R d_0Y$ by differencing $z_2/\tau(z)$. Thus $|z|\ll R d_0Y$ with an absolute implied constant, without a factor $N$. Use as real model positions the primitive $z$ in this bound with $g_+z\in W$, taking the bound large enough to be inactive along the paths. H Theorem 24 applies to these positions since any two first-coordinate ratios have quotient in $[1/16,16]$ and $e_1$ belongs to the set.

For each path take the product $S_0$ of its distinct list primes, all coprime to $N$. As in H (U3), $\log S_0\ll_K L^{2\theta+2\kappa}=o(L)$, and the sum of absolute path weights including $C_*^2$ is $x^{o(1)}$ since $R\log(Rd_0Y)\ll_K L^{2\theta+3\kappa}+O(R\log L)=o(L)$. Indeed each vertex and list is selected among $\exp(O_K(\log(Rd_0Y)+(J+1)L^\theta))$ possibilities. A prime used several times must have the same line at each occurrence. For a coherent path, (5) gives probability $\prod_{p\mid S_0}(p+1)^{-1}$ in the main term because a uniform determinant-$\Delta$ class has a uniform first-row kernel at each $p$. The number of residue classes summed over is $x^{o(1)}$.

To use (5) on the actual position and good-test region, first partition the normalized parameter box into cubes of side $x^{-1/3600}$. On fixing $u/A',v/B'$, $r_P$ varies by translation of $r$. The derivative of $\tau(w_z)/\tau(z)$ with respect to $r_P$ is $1/\tau(z)^2$ and is bounded above and below on the relevant set. Thus each test boundary is a union of $x^{o(1)}$ graphs in $r$ with bounded derivatives in the other coordinates, by the size of the integer multipliers and the number of products in H (4.3). For position boundaries with $z_2\ne0$ solve the appropriate ratio equality for $r$ using its nonzero coefficient $z_2$; the derivatives are again bounded. With $z_2=0$ only box boundaries occur. Hence the boundary cubes have volume $x^{-1/3600+o(1)}$. The total number of cubes is $O(x^{1/1200})$. Applying (5) on each cube, including an upper estimate on boundary cubes, gives a total error $O(ABx^{-1/4000})$ even after summation over paths. This proves the trace equality of H (8.6) in our enlarged blocks, with the integral over the normalized shorter and longer root coordinates and $r$. For length-one paths with a bad endpoint the same proof gives H (8.7). Indeed at a root $r_P$ is a translate of $r$, so the bad set has measure $O_K(f^{-1/3})$ by the two tests and H (8.5). For the other endpoint reverse the edge. The one-step sums are bounded by H (4.2), with one allowed determinant in the raw term and $O(Y)$ determinants times $O(L^{3A_0}/Y)$ in the comparison.

### 4.3. Register norm and return to the endpoints

The specific preprint input used here is the upper bound
\[
 \|\Pi_{KR}\mathscr A\Pi_{KR}\|
 \ll L^{\theta-A_0}+\sqrt{R(J+1)^{-K}}+
                     L^{K+3A_0+1}f^{-1/20}                            \tag{6}
\]
for the register lift $\mathscr A$ of H §5 with the sector projection of (5.3)–(5.4). This is the norm estimate obtained from the sum of the compressed block norms in H Lemmas 26–27 and the proof of Theorem 24 with its parameter $C=1$, valid since $R\le L$, $R(J+1)^{-K}\le1$ for large $K$ and $f\ge L^{4K+1}$. In particular (6) concerns the full bands and the original good tests. In the register description restrict to states whose active lists $G$ contain no prime dividing $N$. The resulting diagonal projection commutes with the sector projections. It can only decrease the compressed norm. The initial vector for each separate list is still in the sector with zero excitations, and each step raises the number by at most $K$. Hence the argument of H (5.4), also applied separately as on H p. 35, bounds the sum of the required moments by the right side of (6) to power $2R$, since the sum of squared root-vector norms is at most one. This explains why deleting the disallowed primes is permissible while keeping the original $V_i$ and tests.

Choose $E_*>2D_*+14$, then $A_0>E_*+2$ and $K>(2E_*+4)/\kappa$. The right side of (6) is $\le L^{-E_*}$ eventually. The trace error from §4.2 is negligible even here since $R\log L=o(L)$. We obtain
\[
         C_*^2\operatorname{tr}((A_{\rm ar} A_{\rm ar}^*)^R)
                                  \ll AB L^{-2RE_*}.
\]
Every block has $O(d_0Y)$ primitive positions. If nonempty, fix a primitive root in it. Every position in the same block has determinant with the root a multiple of $N$ of size $O(AB)=O(d_0YN)$, and at a fixed determinant there are $O(1)$ positions because two solutions differ by an integer multiple of the root in the lattice. Thus each block has $\ll d_0Y L^{O_K(J+1)}$ states, whose $1/(2R)$-th power is bounded. This replaces the $O(|\nu|)$ adjacent-interval loss in [H p. 35](https://arxiv.org/pdf/2612.15815v1#page=35).

For completeness, write $F_\rho$ for the endpoint restriction to a block and $T_\rho$ for its unweighted trace of the positive $R$-th power. By spectral Hölder,
\[
 |\langle F_\rho,A_{\rm ar} F_\rho\rangle_*|
 \le \|F_\rho\|_*^{2-1/R}
     (C_*^2 T_\rho\,\#\mathrm{states}_\rho\,\|F_\sigma\|_\infty^2)^{1/(2R)}.
\]
Use Hölder again on summing blocks and $\|F_\sigma\|_\infty\le 2L$. The result is $\ll AB L^{2-E_*}$. The bad-endpoint bound of §4.2 costs $\ll AB L^2(L^{3A_0}f^{-1/3}+x^{-1/4000})$. After division by $d_0$ and summation as in §3.1 we get
\[
                 Q_Y-Q_Y^{\rm maj}\ll xY L^{-2D_*-5}.                 \tag{7}
\]

## 5. Large conductor on the comparison arcs

The key new feature is $N\mid bmk-ars$ in (4). Do not use the six-variable character expansion at cost $N^6$. Write $\theta'=h_0/q+\lambda/Y$ with $(h_0,q)=1$, $q\le L^{A_0}$, $|\lambda|\le2L^{A_0}$. These arcs are disjoint for large $x$. All six variables are units mod $qN$ since $q<f$ and the four bilinear variables are $Z$-rough units mod $N$.

Set $u=bmk,\ v'=ars$. Split the condition $N\mid u-v'$ by $u/v'\equiv1+N c_0\bmod qN$, $c_0\bmod q$, retaining only unit right sides. Then $(u-v')/N\equiv c_0v'\bmod q$. Expand the residue condition by all $\chi\bmod qN$ with factor $1/\varphi(qN)$. The remaining finite phase $e(h_0(c_0v'-b+a)/q)$ expands into a sum of products of six characters modulo $q$ with total coefficient mass at most $q^6$. This argument includes $(N,q)>1$. The continuous phase times cutoff is
\[
   \psi_1\!\left(\frac{u-v'}{NY}\right)
   e\!\left(\frac{\lambda(u-v')}{NY}\right)e\!\left(\lambda(a-b)/Y\right).
\]
In the coordinates $\log(u/(YMT)),\log(v'/(YMT))$ the first two factors have smooth compactly supported extensions with all derivatives of order $j$ bounded by $O_j((1+|\lambda|)^j)$ since $MT/N\asymp1$. Fourier inversion in those two coordinates has total absolute cost a fixed log power. Outside frequencies $\le L^{A_0+2}$ in absolute value its $L^1$ cost is smaller than every prescribed log power, by repeated integration by parts.

After normalization the prefactor, including arc width but before integrating $d\lambda$, is
\[
              \frac{(YMT)^2}{Y\varphi(qN)}\ll xY L^{O(1)} .
\]
For either set of three variables the normalized product has form $B_\chi M_\chi T_\chi$, where
\[
 \begin{aligned}
 B_\chi&=Y^{-1}\!\sum_{b\in\mathcal A,(b,N)=1}\eta_b\,\chi(b),\\
 M_\chi&=M^{-1}\!\sum_{m\sim M}\mu(m)R_Z(m)\,\chi(m)\chi_m(m)m^{it},\\
 T_\chi&=T^{-1}\!\sum_{k\sim T}\beta'_k\,\chi(k).
 \end{aligned}
\]
Here $|\eta_b|\ll1$ is supported on $Y\le b\le4Y$, $|\beta'_k|\le2L$, $\chi_m$ is a character mod $q$, and subintervals are allowed. Characters can be conjugated throughout. On the retained frequencies $|t|\le 2x^3$. The outer sums and arc integrals cost only fixed log powers, so by Cauchy it suffices to prove for arbitrarily large fixed $H_0$
\[
            \sum_{\chi\bmod qN}|B_\chi M_\chi T_\chi|^2\ll L^{-H_0}.    \tag{8}
\]
The bound $L^{O(1)}$ for the discarded Fourier tails follows at once from $|B_\chi|\ll1$ and
\[
             \sum_{\chi\bmod qN}|M_\chi T_\chi|^2\ll L^{O(1)}.         \tag{9}
\]
Indeed $mk\asymp x$ has at most $O(1)$ representatives per residue class, the convolution coefficient is bounded by $2L\tau(mk)$, and $\varphi(qN)\ll x L^{A_0}$. This proves (9) at arbitrary frequencies and handles $|B_\chi|\le L^{-H_1}$ with $H_1$ large enough.

For the other characters set $j_0=\lfloor\log(qN/2)/\log(4Y)\rfloor$. Equality of products of $j_0$ band terms modulo $qN$ forces equality in $\mathbb Z$. Given the product, the number of ordered representations is at most $(j_0!)^K$ by unique factorization in the distinct bands. Orthogonality gives
\[
  \sum_{\chi\bmod qN}|B_\chi|^{2j_0}
    \ll qN\, Y^{-j_0}\exp(O_K(j_0\log(2j_0)))=x^{o(1)} .
\]
Indeed $\log Y\gg L^\kappa$, $\log Y\ll_K L^\theta$. Since $L^{2H_1j_0}=x^{o(1)}$, there are at most $x^{o(1)}$ such characters. Only one $\chi$ makes $\chi\chi_m$ principal modulo $qN$. For it H Lemma 30 with the trivial character handles any fixed log saving. The extra exclusion of prime factors of $N$ costs $O(L/Z)$ after normalization since $m$ is $Z$-rough. For all other $\chi$ the next estimate gives a fixed power saving, proving (8) and hence $Q_Y^{\rm maj}\ll xY L^{-2D_*-5}$.

### 5.1. A GRH estimate for the actual truncated Möbius coefficient

Let $\omega$ be nonprincipal of modulus $\le x^2$. Under Dirichlet GRH, uniformly for $M\in[x^{1/6},2x]$, $I\subset[M,2M]$ and $|t|\le2x^3$,
\[
      \sum_{m\in I}\mu(m)R_Z(m)\omega(m)m^{it}
                                  \ll M^{9/10} L .                    \tag{10}
\]
Here $Z=\exp(L^{1-\kappa})$ and the roughness condition is essential to the following easy bound.

For $\Re s\ge0.54$ the partial sums of a nonprincipal character over periods give $|L(s,\omega)|\ll x^2(1+|s|)$ by partial summation. GRH gives a holomorphic logarithm in $\Re s>1/2$ agreeing with the Euler logarithm on $\Re s>1$, also for imprimitive characters since the omitted Euler factors have zeros only on $\Re s=0$. Borel–Carathéodory on disks centered at $2+i t'$ of radius $1.46$, using the bounded Euler logarithm at the center, gives $|\log L|\ll\log(x(2+|t'|))$ on the inner radius $1.43$. Cauchy's estimate then gives $|L'/L|\ll\log(x(2+|t'|))$ on $\Re s\in[0.60,2]$. For $\Re s\ge2$ use the Euler series.

Apply truncated Perron to $-L'/L(s+i t',\omega)$ at a half-integer endpoint $H\ge2$ and height $(xH)^{10}$, from $1+1/\log H$ to $0.60$. The half-integer spacing bounds the truncation error by $O(H\log^2(2H)/(xH)^{10})$, by summing $1/|H-n|$ on $n\asymp H$ and using absolute convergence elsewhere. The horizontal integrals are $O(H\log(xH)/(xH)^{10})$ for $|t'|\le x^6$. Hence
\[
       \sum_{n\le H}\Lambda(n)\omega(n)n^{-it'}
           \ll H^{0.60}\log^2(xH)\qquad(|t'|\le x^6).
\]
The same proof works with $\log(xH(2+|t'|))$ in place of $\log(xH)$ for arbitrary heights, using Perron height $(xH(2+|t'|))^{10}$. Remove prime powers trivially and use partial summation on the prime sum, now with the imaginary twist already inside. Consequently
\[
  \prod_{p>Z}(1-\omega(p)p^{-s})
      =\sum_{m\ge1}\mu(m)R_Z(m)\omega(m)m^{-s}
                  \quad (\Re s>1)
\]
extends holomorphically by its log series to $\Re s>0.60$. On $\Re s\ge0.90,\ |\Im s|\le x^6$ that logarithm is $O(L^2 Z^{-0.30}+Z^{-0.80})=o(1)$ by the preceding estimate for the linear prime term and absolute convergence of the higher terms. The product is bounded by two. Apply truncated Perron once more at half-integer endpoints of $I$, height $x^5$, shifting to $\Re s=0.90$ and translating by $-it$. This yields (10) since the vertical integral costs $O(M^{0.90}L)$ and the horizontal and truncation errors are negligible. In particular the bound is uniform through the moving cutoffs after the one-variable Perron separation. It is not a consequence of pointwise bounds on $1/L$ alone.

Combining (7), (8) and the preceding reductions gives the claimed implication (1), conditional on the indicated inputs and subject to independent review of this draft.

## 6. Checks still needed and scope

The main independent review targets are (i) the projected norm in H §§5–7 for lists avoiding primes of $N$, (ii) the enlarged lattice and the root count (5) when the shorter row is the second physical coordinate, (iii) the $qN$ conductor decomposition with $q$ noncoprime to $N$, and (iv) the support of the actual $\mu R_Z$ coefficient in Type II. The cited register argument is a preprint-level input. This note does not certify its full internal proof, the author's formalization, or GRH. Formula (1) estimates genuine reflected primes averaged against these sparse products for a prescribed even $N$. Missing is any comparable signed estimate on the integers with no such factorization, particularly when the short coordinate is a prime of fixed positive exponent. The parameters $K,\theta,\kappa$ cannot be varied with $x$ on the evidence here. The trace transfer specifically requires $2\theta+3\kappa<1$.
