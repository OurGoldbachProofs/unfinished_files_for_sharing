# Audit of the reflected lattice, trace and register estimate

12 December 2026. Reviewer dioph, first assignment in audit 44. The [draft](hughes-reflected.md) and source text H have SHA-256 A2B698724372B4F86E6B40AC265CD698BD693CFF8AC7D200BB6DE924D1B6DED5 and 095A0FC473FA5C1A0B2FFD3DEF514CF9BDC042D9799FA5A839690AC5941063F0 respectively. Both agree with the frozen inputs. Line numbers for H below refer to the local text of [Hughes, arXiv:2612.15815v1](https://arxiv.org/pdf/2612.15815v1). I cross-checked the register passages against v1.

**Decision.** I find the transfer in draft §§3–4 through (7) valid at paper level conditional on the indicated register norm bound. H's proof supplies that bound in the stated abstract setting. Its fixed-shift bilinear theorem by itself would not justify the moving shift. The lattice, count with determinant $\pm N$, block argument and endpoint projection in the draft provide the additional arithmetic steps. I have not independently certified all of H's internal analytic lemmas or any formal proof. This review does not decide the separate major-arc, GRH, Type I or original Goldbach questions.

## 1. Endpoint arithmetic and the Cauchy step

Write $N=2x$, $MT\asymp x$, $M,T\ge x^{1/6}$ as in draft (2). All of $m,k,r,s$ in an endpoint pairing are units modulo $N$ and $Z$-rough, with the two $\alpha$ factors bounded by one and two $\beta$ factors bounded by $2L$. The bands are disjoint, have lower endpoint at least $f$, and lie below $Z$. Keep $(a,N)=(b,N)=1$.

For $a\asymp Y$, nonzero terms have $|h|\ll x/Y$ even after separation of the endpoints of the product interval. Cauchy followed by extending a sum of squares over $h$ therefore costs $O(x/Y)$. For fixed $a$,
\[
 \sum_{\substack{n\asymp x\\ n\equiv N\bmod a}}\tau(n)^2
 \le 4\sum_{\substack{d\ll x^{3/4}\\(d,a)=1}}
       \tau_3(d)\left(O(x/(ad))+O(1)\right)\ll (x/Y)L^3 .
\]
Indeed $\tau^2\le\tau_4$, and omitting a largest factor leaves a product $d\ll x^{3/4}$. The omitted factor belongs to one progression because $(a,N)=1$. The rounding term is absorbed since $Y=x^{o(1)}$. This and Cauchy give absolute raw cost $O(xL^5/Y)$ per pair. The number of pairs sharing a band prime is $O(\sum_{p>f}(4Y/p)^2)=O(Y^2/f)$.

For coprime $a,b$, the equality of the two integer cofactors is equivalent to
\[
             t=bmk-ars=N(b-a).
\]
The equality implies $a\mid N-mk$ and $b\mid N-rs$ in the reverse direction by coprimality. For $j=t/N$ the raw term is thus $1_{j=b-a}$, with $\psi_1(j/Y)=1$ on its support. In (4), $N\mid t$ forces $rs\equiv b\bar a\,mk\bmod N$. At the present scales each product determines $O(1)$ candidate values of the other, in both directions. Thus $2\tau(mk)\tau(rs)\le\tau(mk)^2+\tau(rs)^2$ and $|\mathfrak M_1|\ll L^{3A_0}/Y$ give $O(xL^{5+3A_0}/Y)$ absolute comparison cost per pair. This includes pairs sharing primes. Their total contribution in both sums can be discarded. On coprime pairs $t=0$ even gives zero here, since $mk=a\ell$ would contradict $Z$-roughness of $mk$ and $a>1$ having a band prime below $Z$. The weaker bound in the draft suffices too.

Independent unit phases with prescribed means give the desired expectation on coprime $a,b$ because each prime appears in just one of them. On joined lists the common $D$ contributes $|\sigma(D)|^2=1$. Using the pairing specified at draft lines 106–111 produces $\sigma(a)\overline{\sigma(b)}\alpha_m\overline{\alpha_r}\beta_k\overline{\beta_s}$, with $\det(P,Q)=Dt$. If the inner product convention is conjugate-linear in the first argument, take the vector $\overline{F_\sigma}$ in that quadratic form. All norm estimates are unchanged.

## 2. Which lattice copies are counted

Use the physical coordinate of smaller scale as the short coordinate in each fixed $d_0$ block, even if some actual points have their geometric sizes in the other order. The homomorphism $P\mapsto P_{\rm long}-\rho P_{\rm short}\pmod N$ is onto. Its kernel has index $N$, and its projection onto the short coordinate is all of $\mathbb Z$.

For endpoint support both coordinates are units modulo $N$. The short one determines the unique block label by $\rho=P_{\rm long}/P_{\rm short}\bmod N$. Two unit endpoints share a label exactly when $N\mid\det(P,Q)$, equivalent to $N\mid t$ because every prime in $D$ avoids $N$. For a point with unit coordinates any common divisor of the two coordinates is coprime to $N$ and can be divided out in the lattice. Hence its primitivity there is equivalent to ordinary primitivity. If a prime divides $Dbm$ and $s$, it must exceed $Z$, divide $m$ and be coprime to $N$. It then divides $j=t/N$. Since the kernel requires $|j|\ll Y=o(Z)$, this is impossible for $j\ne0$. The other endpoint has the same property.

Internal states may have nonunit coordinates and may occur in several blocks. These are separate copies. A diagonal restriction on the endpoints is built into $F_\sigma$. No path is allowed to change blocks. Consequently the extra copies affect the upper trace calculation but introduce no multiplicity into the desired pairing. In bounding the endpoint norm one counts at most $16A/\prod G$ multiples in the first coordinate and $O(B)$ choices in the second. The unit condition permits at most one block. For $C_*^2=\prod_i (J+1)!\,V_i^{-(J+1)}$,
\[
       C_*^2\sum_G(\prod G)^{-1}\le1,\qquad
       \|F_\sigma\|_*^2\ll AB L^2 .
\]
This is the harmonic estimate in [H p. 32, (8.4)](https://arxiv.org/pdf/2612.15815v1#page=32), lines 2856–2871.

The kernel coefficient $d_0/D$ contributes $1/D$ after division by $d_0$. Combining $C_*^2$ with $\prod_i(V_i(J+1))^{-1}$ gives $\prod_i J!V_i^{-(J+2)}$. The $J!$ counts the orders of the shared list in each band. This leaves the fixed external factor $\prod_i V_i^{-2}$ and the probability of distinct harmonic draws avoiding both endpoints and all divisors of $N$. Each draw has point mass $O_c(1/f)$, and $N$ has $O(L)$ prime divisors. The loss is $O_{c,K}(((J+1)^2+JL)/f)$, sufficient against the absolute estimates of §1. This argument justifies using the **original** $V_i$ even though primes dividing $N$ are forbidden in the lists.

## 3. The determinant-$\pm N$ count in (5)

Consider the count of auxiliary matrices before intersecting with the physical rectangle $W$. If (5) is read as a count already in $W$, its physical second-coordinate interval should also be intersected with $[1,2]$ after normalization. The later path calculation imposes this restriction.

A primitive point $P$ of a given lattice extends to an oriented lattice basis $(P,C)$ with determinant $N$. All such complements differ by an integer multiple of $P$, as is seen by writing them in a basis of this lattice. Put the short coordinate first, swapping the rows only when $A>B$. Then
\[
  g=\begin{pmatrix}u&c'\\ v&d'\end{pmatrix},
  \quad \Delta=\det g=
     \begin{cases}N&A\le B,\\ -N&A>B,\end{cases}
  \quad 0\le c'<u,\quad (u,c')=1 .
\]
The half-open range specifies the unique complement, and the gcd is one because of the short-coordinate projection. The short and long coordinates of $P$ need not be relatively prime. Conversely if $\alpha u+\beta c'=1$, put $\rho=\alpha v+\beta d'\pmod N$. Then $\rho u\equiv v$ and $\rho c'\equiv d'$ by the determinant identity. The same Bézout equation implies uniqueness. The lattice spanned by the two columns is contained in this block and has the same index $N$. This proves a bijection between matrices and rooted block copies without imposing unit conditions on internal roots.

### Local count and Fourier error

Use $S=S_0$ squarefree, $(S,N)=1$, and $g_0\bmod S$ of determinant $\Delta$. Fix $u\equiv u_0\bmod S$. A pair $(c',v)\bmod uS$ has to satisfy
\[
 c'\equiv c_0,\quad v\equiv v_0\pmod S,\qquad
 (c',u)=1,\qquad
 c'v\equiv ud_0'-\Delta\pmod{uS}.
\]
This is exactly the condition that $d'=(\Delta+c'v)/u$ be an integer of the required class. Let $S_1=(u,S)$ and $S_2=S/S_1$, so $(S_2,uS_1)=1$. At primes of $S_1$ the determinant class forces $c_0,v_0$ to be units, because $\Delta$ is a unit there. Modulo $uS_1$ take any unit $c'\equiv c_0\bmod S_1$ and solve uniquely for $v$. It automatically has residue $v_0$ modulo $S_1$. Modulo $S_2$ both coordinates are prescribed and consistent. Thus the size of the allowed set equals
\[
 \frac{\varphi(uS_1)}{\varphi(S_1)}
     =u\prod_{p\mid u,\ p\nmid S}(1-1/p).
\]
This remains valid when $(u,N)>1$. The value forced for $v$ may be a nonunit.

The only complete-sum input is [H (9.1), p. 39](https://arxiv.org/pdf/2612.15815v1#page=39), lines 3518–3528, for general integer arguments. It follows from the fourth moment by counting the triples with
$m\mid(y_1+y_2)(z_1-y_1)(z_1-y_2)$.
The linear map to these three factors has kernel size at most two modulo $m$ and assigning a factorization $m=d_1d_2d_3$ bounds their count by $2m^2\tau_3(m)$. Orthogonality adds $m^2$, and the orbit under multiplication and inverse multiplication by units has size $\varphi(m/(h,k,m))$. This gives the displayed $m^{3/4+\epsilon}(h,k,m)^{1/4}$ bound with no unit requirement on the second argument.

CRT and the additive condition at $S_1$ give the draft's average of Kloosterman bounds with arguments
$\gamma h+j_0 u,\gamma k(ud_0'-\Delta)$, for $\gamma S_2\equiv1\bmod uS_1$. Reducing the common gcd first modulo $u$ gives a bound $|h|$ when $h\ne0$, and $|k|(u,N)$ when $h=0$ and $k\ne0$. Restoring the modulus $uS_1$ loses at most $S_1$. For $0<\max(|h|,|k|)\le u^{.02}$, applying (9.1) with $\epsilon=.005$ therefore gives
\[
 O\big(u^{.76} S^2 (u,N)^{1/4}\big).
\]
The change from determinant one costs the indicated divisor of $N$, with no factor $N^{1/4}$.

For the normalized interval in $c'/(uS)$ the length is $|I_3|/S$, with $0\le c'<u$. Split $B'I_2$ into periods and an endpoint remainder modulo $uS$. The total normalized length of the pieces is $B'|I_2|/(uS)$. On each rectangle in the torus take smooth upper and lower approximations at width $u^{-.01}/100$, as in H lines 3561–3582. The zero-mode error is $O(u^{.99})$. There are $O(u^{.04})$ low modes. For the tail, a scaled smooth mollifier gives coefficient bound $C_D(1+u^{-.01}|h|/100)^{-D}$ per coordinate. Taking $D\ge14$ gives tail mass $O(u^{-.07})$ outside the low square, sufficient against the trivial size $u$. Intervals shorter than the width can use zero as minorant. The count for fixed $u$ is consequently
\[
 \frac{B'|I_2||I_3|}{S^2}
    \prod_{p\mid u,\ p\nmid S}(1-1/p)
 +O\!\left((1+B'/u)u^{.99}S^2(u,N)^{1/4}\right).
\]
Use $\sum_{u\asymp A'}(u,N)^{1/4}\le 16A'\sum_{d\mid N}d^{-3/4}\le 16A'\tau(N)$ on the indicated range. Since $A'\le B'$ and $A'\ge x^{1/6}$, the summed error is $O(A'B'x^{-1/600+o(1)})$.

For the main term expand the product over squarefree divisors prime to $S$. The progression with $u\equiv u_0\bmod S$ and $d\mid u$ has density $1/(Sd)$ there, even when $u_0$ is not a unit modulo $S$. Summing yields
\[
 \frac{A'|I_1|}{S\zeta(2)}
       \prod_{p\mid S}(1-p^{-2})^{-1}+O(\log(2A')).
\]
The formula $|\mathrm{SL}_2(\mathbb Z/S)|=S^3\prod_{p\mid S}(1-p^{-2})$ gives (5). This proof does not invoke the determinant-one lemma with a moving determinant as a free parameter.

## 4. Returning to physical coordinates and estimating the path count

With $r=c'/u$, the ratio in the other row is
\[
                  d'/v=r+\Delta/(uv).
\]
Restoring original row order gives $g_+$ with determinant $N$ in both cases. Its first physical ratio is $r_P=r$ if $A\le B$ and $r_P=r-N/(uv)$ if $A>B$. The sign in the second case is essential. Retain this real lift in $\tau(z)=z_1+r_P z_2$, taking values modulo one only in the good tests. In the notation of [H p. 24](https://arxiv.org/pdf/2612.15815v1#page=24), the real parameter is $\varrho=-r_P$, which is allowed. At a primitive $z$, any $w_z$ with $\det(z,w_z)=1$ gives a lattice basis $(g_+ z,g_+ w_z)$ and the test ratio $\tau(w_z)/\tau(z)\bmod1$. There is no ordinary primitivity requirement on $g_+z$ inside paths. The identities
\[
 \det(g_+ z,g_+ z')=N\det(z,z'),\qquad
 (g_+z)_1=P_1\tau(z)
\]
give the exact kernel (4.1) of H and the test at each endpoint. In particular $D\mid\det(z,z')$ and the argument in H is now $\det(z,z')/D$. No extra $N$ survives in this argument.

On the physical window, any two first coordinates have ratio in $[1/16,16]$, as do the $\tau$ values. With $e_1$ the root this gives $1/16\le\tau(z)\le16$. Subtracting $z_2/\tau(z)$ along an edge costs $O(d_0Y)$ by the determinant identity. Indeed the difference equals $\det(z,z')/(\tau(z)\tau(z'))$ and the support of the smooth kernel requires $|\det(z,z')|\ll d_0Y$. Since $N/(uv)\ll1/(d_0Y)$ and $r\in[0,1)$, both components of any visited $z$ are $O(Rd_0Y)$ up to length $2R$. The implied constant is independent of $N$. Taking this box slightly larger gives the finite model set with no loss on these paths.

For every allowed list prime $p$, $g_+$ is invertible modulo $p$. Thus $p\mid(g_+z)_1$ exactly when the line $[z]_p$ equals the kernel of its first row. Repeated occurrences prescribe the same line or give no solution. For any fixed nonzero determinant modulo $p$, there are $p-1$ nonzero rows with the specified kernel and $p$ completions of each row. This remains the count after the row swap. The resulting proportion is $1/(p+1)$. By CRT, for the distinct path primes with product $S$, (5) yields the model factor $\prod_{p\mid S}(p+1)^{-1}$. There are at most $S^2$ classes to add. Excluding primes of $N$ from the lists is needed for this step.

A path contains at most $K(J+1+2R)$ distinct primes since each step changes one per band. Thus $\log S\ll_K L^{2\theta+2\kappa}=o(L)$. Moreover $\log(d_0Y)\ll_K(J+1)L^\theta$. Counting all positions in the box, all lists and all path steps gives logarithmic cardinality
\[
 O_K\big(R\log(Rd_0Y)+R(J+1)L^\theta\big)=o(L).
\]
The same estimate with an additional $O_K((J+1)\log(J+1)+R\log L)$ covers the total absolute weights including $C_*^2$. This uses $2\theta+3\kappa<1$ and fixed $K,A_0$. It would not apply to bands of arbitrary fixed positive power of $x$.

### Dependence of the tests on continuous root parameters

On the parameter box $(s,t_0,r)=(u/A',v/B',c'/u)$ replace the integer basis by its real formula. Both row shifts $0,\Delta/(A'B'st_0)$ have bounded first derivatives because $A'B'=AB\asymp d_0Y x$. For $z_2\ne0$, solving a position boundary for $r$ gives an expression of the form
\[
       \frac{\text{endpoint}/s-z_1}{z_2}
                 -\text{row shift}
\]
or its $t_0$ analogue. The derivatives in $s,t_0$ are bounded, including when the second physical row is the shorter one. For $z_2=0$ only coordinate boundaries occur.

The test ratio $\tau(w_z)/\tau(z)$ is an increasing function of $r_P$ on the relevant interval with derivative $1/\tau(z)^2$. Its variation there is bounded, and the ratio is considered modulo one. Each equality for a distance-to-integers test produces at most $O(1+|m|)$ levels for an integer multiplier $m$. These become graphs in $r$ translated by the physical first-row shift. The number and magnitudes of multipliers in both tests, including all free tuples in H (4.3), are $x^{o(1)}$ by the list and band sizes. A change of the total exceptional weight in the second test requires a change of some constituent indicator. Therefore its boundary is contained in this union as well. The position constraints can be imposed first, so no pole at $\tau(z)=0$ is encountered.

Cubes of side $x^{-1/3600}$ touching any boundary have volume $x^{-1/3600+o(1)}$ in total. At most $O(x^{1/1200})$ cubes use (5), including an upper estimate on the boundary cubes. The accumulated count error is $O(ABx^{-1/1200+o(1)})$, and boundary volumes contribute $O(ABx^{-1/3600+o(1)})$. Classes, path weights and numbers of paths cost only $x^{o(1)}$, so $O(ABx^{-1/4000})$ is valid. This proves the analog of [H (8.6), pp. 33–34](https://arxiv.org/pdf/2612.15815v1#page=33) after summing the closed paths. Its real integral carries factor $AB/\zeta(2)$ and sums **separate** starting-list moments. The short and long intervals are exchanged when the rows were swapped. The trace is over block copies of states, with $C_*^2$ multiplying the ordinary trace.

For bad endpoints use single edges rooted at the failing vertex, reversing the edge if necessary. In either ordering the comparison has $O(Y)$ possible determinant quotients and size $O(L^{3A_0}/Y)$, while the raw term has one quotient. At fixed determinant the number of positions is at most 16 by H (4.2). At the root the test argument is a translate of $r$, preserving the circle measure. The failure bound in [H (8.5), p. 33](https://arxiv.org/pdf/2612.15815v1#page=33), lines 2888–2904, holds with these parameters. The first test costs $O((J+1)^K Y^{-1/2})$. For the second, $w_{i+1}\ge8cw_i$ and $w_1\ge L^\kappa$ give at most $\exp(w_{i^*}/6)$ candidates for $DZ$ in H's notation. The pair union bound followed by Markov gives $O_K(f^{-5/12})$. Both costs are $O_K(f^{-1/3})$. The root-list probability sums to at most one after $C_*^2$, the omission factor is an average, and the new prime factors have total weight at most one per band by $\sum_p 1/(V_i(p+1))\le1$. This proves the analog of H (8.7) with cost $O(AB(L^{3A_0}f^{-1/3}+x^{-1/4000}))$.

## 5. Does H supply the low-sector norm?

Yes, as an intermediate estimate of its proof. The point is the direction of implication. A bound for one scalar moment in H (4.5) would be insufficient to infer the norm used in draft (6). Here is the source chain I checked.

* [H pp. 23–24](https://arxiv.org/pdf/2612.15815v1#page=23), lines 2032–2050, 2096–2118, 2162–2173, specifies the abstract band, real parameter and finite position hypotheses. In particular $L\le f\le\exp(L^\kappa)$, $w_1\ge\log f$, $cw_K\le L^\theta$, $w_{i+1}>cw_i$ are enough there. The stronger spacing here suffices. The abstract theorem does not require the fixed-shift completion of H Lemma 31.
* [H p. 25](https://arxiv.org/pdf/2612.15815v1#page=25), lines 2178–2275, constructs the register operator $\mathscr A$ and the list vectors $u_G$. On a common list prime the edge forces equal projective lines because $D$ divides the determinant. Lemma 25 identifies the path integral with register moments. The vacuum vectors satisfy $\sum_G\|u_G\|^2\le1$. Each application of $\mathscr A$ or its adjoint increases the size of the excited set by at most $K$.
* [H p. 26, (5.6) and Lemma 26](https://arxiv.org/pdf/2612.15815v1#page=26), lines 2280–2319, gives a norm bound for each compressed component in terms of its line-basis matrix and a direct operator bound for the component $(\emptyset,\emptyset)$. In particular the latter is $O(L^{\theta-A_0}+Y^{-.1}\log Y+L^{3A_0}f^{-1})$. The line-basis map is a coisometry by the Parseval identity for the projected line vectors and respects the sector size.
* [H pp. 27–28, Lemma 27 and proof of Theorem 24](https://arxiv.org/pdf/2612.15815v1#page=27), lines 2462–2481 and 2524–2528, bounds each remaining line-basis matrix. With $B_0=KR$ and $\epsilon_H=B_0(J+1)^{-K}+B_0^K f^{-1/4}$, the bound is
\[
 \ll_K \epsilon_H^{1/2}
      +B_0^K L^{3A_0}(f^{-1/2}+Y^{-.05}) .
\]
The required $\epsilon_H\le K+1$ follows from $R(J+1)^{-K}\le1$, $R\le L$ and $f=\exp(L^\kappa)$. The clean bound and the sum over the other at most $4^K$ components, by the triangle inequality **before** taking moments, give
\[
 \|\Pi_{B_0}\mathscr A\Pi_{B_0}\|
 \ll_{c,K,A_0,\theta,\kappa} L^{\theta-A_0}
       +\sqrt{R(J+1)^{-K}}+ L^{K+3A_0+1} f^{-1/20}.
\]
This is (6). H also explicitly applies the bound to individual vectors on [p. 35](https://arxiv.org/pdf/2612.15815v1#page=35), lines 3126–3141.

Let $D_N$ be the diagonal projection retaining states whose active list contains no prime dividing $N$. It acts on the state label, not on the register directions. Thus it commutes with $\Pi_{B_0}$ and $\|\Pi_{B_0}D_N\mathscr A D_N\Pi_{B_0}\|\le\|\Pi_{B_0}\mathscr A\Pi_{B_0}\|$. Keep the original good tests and all their auxiliary prime choices. Recomputing the tests after deletion could change them and would need a separate justification. Restricting the states as in the draft simply inserts $D_N$ before and after each step. Starting at each retained $u_G$, the positive moment of order $R$ is the squared norm of an alternating word of length $R$. Every intermediate vector stays in $|E'|\le KR$, so the sum of these moments is bounded by the last norm upper bound to power $2R$ times $\sum_G\|u_G\|^2\le1$. This argument does not rely on monotonicity of high powers under projection.

## 6. Returning to the pairings

With $J=\lfloor L^\kappa\rfloor$, $R=\lceil L^{\theta+2\kappa}\rceil$, one has $R\le L$ eventually and $R\log L=o(L)$. The stated $A_0>E_*+2$, $K>(2E_*+4)/\kappa$ give a strict margin in every term of (6), so its right-hand side including constants is eventually at most $L^{-E_*}$. The trace count error $O(ABx^{-1/4000})$ is absorbed into $O(AB L^{-2RE_*})$.

Each nonempty block contains $O(d_0Y)$ primitive lattice positions. For a fixed root $P$, the values of $\det(P,Q)/N$ are integers of size $O(AB/N)=O(d_0Y)$. Two points of the lattice with the same value differ by an integer multiple of $P$ by its lattice primitivity. The first-coordinate interval allows only $O(1)$ such translates. The number of lists per position is at most $L^{O_K(J+1)}$, because the first coordinate is $\le x^{2}$ for large $x$ and has $O(L)$ prime divisors. Hence, for the number $n_\rho$ of states,
\[
 \log n_\rho\ll_K \log(d_0Y)+(J+1)\log L=o(R)
\]
on nonempty blocks. There is no factor equal to the number $N$ of blocks.

For $T_\rho=\operatorname{tr}((A_\rho A_\rho^*)^R)$, the elementary estimate
$\|A_\rho\|\le T_\rho^{1/(2R)}$ and
$\|F_\rho\|_*^2\le C_*^2 n_\rho\|F_\sigma\|_\infty^2$
give exactly the displayed inequality in draft §4.3 by splitting off $\|F_\rho\|_*^{1/R}$. Hölder over blocks gives the upper bound
\[
 \left(\sum_\rho\|F_\rho\|_*^2\right)^{1-1/(2R)}
 \left(C_*^2\sum_\rho T_\rho\right)^{1/(2R)}
 \left(\max_\rho n_\rho\ \|F_\sigma\|_\infty^2\right)^{1/(2R)}
 \ll AB L^{2-E_*}.
\]
The same bound applies to the desired quadratic form with either inner-product convention. The bad-endpoint contribution uses $\|F_\sigma\|_\infty^2\le4L^2$ and the estimate of §4. Since $AB/d_0=YMT\asymp xY$, summing over $O(L)$ choices of $d_0$ costs $O(xY L^{3-E_*})$ plus errors saving every fixed logarithmic power. With $E_*>2D_*+14$, this suffices for draft (7).

The cancellation proved in these sections is for the difference from the comparison operator. Bounding the comparison itself requires the separate major-arc argument. No estimate obtained here extends to an unrestricted large multiplier by varying $K$ with $x$ or by dropping the separated-band hypotheses.
