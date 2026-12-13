# Independent check of the reflected major arcs and the rough Möbius estimate

12 December 2026. Reviewer nt_scout. Audit 44, second assignment. I checked the SHA-256 of [the draft](hughes-reflected.md), a2b698724372b4f86e6b40ac265cd698bd693cff8ac7d200bb6de924d1b6ded5, and of the local source text, 095a0fc473fa5c1a0b2ffd3def514cf9bdc042d9799fa5a839690ac5941063f0. Both match the batch.

**Verdict.** Draft §§5–5.1, lines 192–254, pass on paper under the stated Dirichlet GRH input and the principal twisted estimate of Hughes. In particular the proof works with $(q,N)>1$. The argument gives the estimate on the full comparison form needed in §3, retaining the actual $\mu R_Z$ coefficient from §2. This verdict does not audit the lattice, trace, register norm, or Type I assertions, and does not promote the full draft to an unconditional theorem.

## 1. Source and input boundary

I compared [Hughes, arXiv:2612.15815v1](https://arxiv.org/abs/2612.15815v1) with the supplied text. The band and arc cutoffs are those on [pp. 23–24](https://arxiv.org/pdf/2612.15815v1#page=23), local lines 2045–2087. [Theorem 28](https://arxiv.org/pdf/2612.15815v1#page=28), local lines 2540–2564, has a shift-dependent implied constant and threshold. [Remark 44](https://arxiv.org/pdf/2612.15815v1#page=44), local lines 3879–3885, explicitly warns about growing shifts. The treatment on [pp. 36–37](https://arxiv.org/pdf/2612.15815v1#page=36), local lines 3230–3402, is a template for multiplicative separation. The use here of a character family of modulus $qN$ and a different continuous scale needs a separate proof. The actual short-sum input used below for the principal case is [Lemma 30, p. 30](https://arxiv.org/pdf/2612.15815v1#page=30), local lines 2646–2666.

Use $N=2x$, $L=\log x$, $f=\exp(L^\kappa)$, $Z=\exp(L^{1-\kappa})$, $0<\kappa<\min(\theta,(1-2\theta)/3)$ and $\theta<1/2$. For a nonempty block $\log Y\gg L^\kappa$, $\log Y\ll_K L^\theta$, since each of the $K$ factors in any band product exceeds $f$ while each is at most $\exp(L^\theta)$. Also $M,T\ge x^{1/6}$ and $MT\asymp x$, hence both are $\ll x^{5/6}$ and eventually at most $2x$.

Draft line 49 prescribes $\alpha_m=\mu(m)R_Z(m)1_{(m,N)=1}m^{iv}$ on a subinterval, $|v|\le x^3$. The factor on $r$ is the conjugate with the same kind of cutoff. Each remaining factor on $k,s$ is bounded by $2L$ and supported on $Z$-rough units modulo $N$. These properties persist after one-variable Perron separation of the original product range. Cauchy in $h$ has already removed the arbitrary cofactor phase. The comparison form defined in lines 80–87 is summed on **all** $a,b$ coprime individually to $N$ and uses the indicator $N\mid bmk-ars$ and the kernel (4). This definition is essential. Tests for common band primes, determinants equal to zero, endpoint goodness, or primitivity that are used in estimating the difference of the forms are absent from this full comparison form. Keeping such joint restrictions inside the products below would require a separate argument. Under (7) no such extra argument is needed.

## 2. Finite character decomposition without a coprimality assumption on the moduli

Set $u=bmk$, $v'=ars$, $Q=qN$, $q\le L^{A_0}$. On this support all six variables are units modulo $Q$, since $q<f<Z$ eventually and each is a unit modulo $N$. Define
\[
 \mathcal C=\{c\bmod q:(1+Nc,Q)=1\}.
\]
The map $c\mapsto1+Nc\bmod Q$ is injective on classes modulo $q$. Its image on $\mathcal C$ consists of exactly the units that are 1 modulo $N$. Equivalently, the number of classes is
\[
 \#\mathcal C=q\prod_{\substack{p\mid q\\p\nmid N}}(1-1/p)
             =\varphi(qN)/\varphi(N).
\]
This follows by excluding one class modulo each prime of $q$ not dividing $N$. A prime dividing both excludes no class. When $N\mid u-v'$, the unit $u(v')^{-1}\bmod Q$ therefore selects exactly one $c$. On this fiber $u-v'\equiv Ncv'\bmod qN$, which implies $(u-v')/N\equiv cv'\bmod q$ by integer division of the congruence and its modulus. Inverting $N$ modulo $q$ would be invalid in general.

For $\theta'=h_0/q+\lambda/Y$, the exact finite identity is
\[
 \begin{aligned}
 &1_{N\mid u-v'}\,e\!\left(\frac{h_0}{q}\left(\frac{u-v'}{N}-b+a\right)\right)\\
 &\quad=\frac1{\varphi(Q)}
 \sum_{c\in\mathcal C}\sum_{\chi\bmod Q}
 \overline{\chi(1+Nc)}\,\chi(u)\overline{\chi(v')}
 e\!\left(\frac{h_0}{q}(cv'-b+a)\right).
 \end{aligned}                                                    \tag{A}
\]
Indeed the character sum on the right tests $u\equiv(1+Nc)v'\pmod Q$ with one use of orthogonality on the full unit group. It does not separate characters of moduli $q$ and $N$. As a check take $N=18$, $q=12$, $u=131$, $v'=5$. Then $u(v')^{-1}\equiv199=1+18\cdot11\bmod216$ and $11\cdot5\equiv7=(u-v')/18\bmod12$. Here $\varphi(216)=72$, whereas $\varphi(12)\varphi(18)=24$. For $N=18,q=20$ the label $c=3$ is excluded since $55$ is a nonunit modulo $360$. The formulas cover $q=1$ as well.

The remaining periodic phase in (A) is a function of six units modulo $q$ of modulus one. Its normalized multiplicative Fourier coefficients have individual modulus at most one, hence total absolute mass at most $\varphi(q)^6\le q^6$. For each fixed $c$ and character sextuple the only dependence on the large character is through the scalar of modulus one and the two separated triples. This independence is needed in the moment calculation. Each small character lifts to modulus $Q$ by composition with reduction on units.

## 3. Continuous separation and normalization

The finite identity leaves
\[
 \psi_1((u-v')/(NY))
 e(\lambda(u-v')/(NY))\,e(\lambda(a-b)/Y).
\]
The last factor separates exactly with a plus sign on $a$ and a minus sign on $b$. Put $w=u/(YMT)$, $w'=v'/(YMT)$. Both are in $[1,16]$ with the dyadic ranges in the draft. Then $(u-v')/(NY)=(MT/N)(w-w')$ where $MT/N\asymp1$. In $(\log w,\log w')$, extend by fixed smooth compact cutoffs equal to one on the relevant rectangle. Every derivative of total order $j$ costs $O_j((1+|\lambda|)^j)$ and the support is fixed. The Fourier expansion consists of $w^{it_1}(w')^{it_2}$ with fixed scalar phases. Integration by parts in the larger frequency gives a density bounded by
\[
 C_j\min\{1,(C L^{A_0}/\max(|t_1|,|t_2|))^j\}.
\]
Its $L^1$ norm is $O(L^{2A_0})$ and the cost outside $\max(|t_1|,|t_2|)\le L^{A_0+2}$ is $O_j(L^{2A_0+4-2j})$ for $j>2$. No loss comparable with $N$ occurs in this separation.

Distinct reduced arc centers have distance at least $L^{-2A_0}$ on the circle, and $4L^{A_0}/Y=o(L^{-2A_0})$. The arc Jacobian is $d\lambda/Y$, with the arc around zero read on the circle. Multiplying out the two normalized triples gives the prefactor
\[
 \frac{(YMT)^2}{Y\varphi(Q)}
 \ll xY\,\frac{\log(2Q)}q
 \ll xY L^{O(1)}.
\]
Here $Q\ge2x$ and $Q\le x^2$ eventually. The number of arcs is $O(L^{2A_0})$, the length in $\lambda$ is $O(L^{A_0})$, and $\#\mathcal C\,q^6\le q^7$. All costs other than the displayed $xY$ are fixed logarithmic powers. For the retained frequencies the two twists of the respective Möbius variables are $v+t_1$ and $-v+t_2$, of modulus at most $2x^3$. For each fixed set of outer data the $b,m,k$ triple is $B_\chi M_\chi T_\chi$ as in the draft, and the $a,r,s$ triple has the analogous shape indexed by $\bar\chi$. Cauchy in the large character sum therefore requires only the two instances of (8).

## 4. The short polynomial and the exceptional characters

For (9) write $M_\chi T_\chi=(MT)^{-1}\sum_n c_n\chi(n)$ with coefficients independent of $\chi$. They satisfy $|c_n|\le2L\tau(n)$ and $n\in[MT,4MT]$. The interval contains $O(1)$ distinct integers in each class modulo $Q\ge N$, since $MT\asymp x$. This counts products, allowing all divisor representations inside $c_n$. Character orthogonality followed by Cauchy within each residue gives
\[
 \sum_{\chi\bmod Q}|M_\chi T_\chi|^2
 \ll \frac{\varphi(Q)}{(MT)^2}\sum_{n\asymp x}L^2\tau(n)^2
 \ll qL^5\ll L^{A_0+5}.
\]
The divisor bound follows from $\tau^2\le\tau_4$ and the elementary harmonic sum. This proof is independent of the twists. Since $|B_\chi|\ll1$ by its support, the estimate pays for the discarded Fourier tails, and the contribution to (8) from $|B_\chi|\le L^{-H_1}$ is $O(L^{A_0+5-2H_1})$.

For the other characters set $j=\lfloor\log(Q/2)/\log(4Y)\rfloor$. Eventually $1\le j\ll L^{1-\kappa}$ and $(4Y)^j\le Q/2$. Congruent products of $j$ band terms are equal as integers. Each product fixes the multiset of $j$ primes in each prescribed band. Assigning that multiset to the $j$ positions costs at most $j!$ per band, also in the presence of repeats across different positions. Thus with $|\eta_b|\le C$ the high moment is bounded by
\[
 \sum_{\chi\bmod Q}|B_\chi|^{2j}
 \le \frac{\varphi(Q)}{Y^{2j}}(4Y)^j C^{2j}(j!)^K
 \le QY^{-j}\exp(O_K(j\log(2j))).
\]
The floor gives $QY^{-j}\le 8Y\,4^j$. Both $\log Y$ and $j\log L$ are $o(L)$ uniformly in the allowed bands for fixed $\theta,\kappa,K$. Multiplication by $L^{2H_1 j}$ still gives $x^{o(1)}$ for fixed $H_1$. In particular the number of large characters is bounded by $x^{o(1)}$ even for arbitrarily chosen fixed outer phases. The set may change with those phases. No union over the continuous parameters is taken.

For a fixed small character $\chi_m\bmod q$, there is exactly one $\chi\bmod Q$ such that $\omega=\chi\chi_m$ is principal on the units modulo $Q$, namely the inverse of the lift. Its sum equals the untwisted-by-character sum of $\mu R_Z(m)m^{it}$ with primes of $Q$ excluded. Every prime of $q$ is already at most $Z$. After dividing by $M$, omitting the remaining exclusions changes the bound by at most
\[
 M^{-1}\sum_{\substack{p\mid N\\p>Z}}\lfloor 2M/p\rfloor \ll L/Z.
\]
Use Hughes Lemma 30 at $D=M$, $\delta=1/6$, $B=1$, $C=4$ with the character of modulus one. Its twist range includes $2x^3$. This gives every fixed inverse log power even after $|T_\chi|\ll L$. The large-modulus principal character itself need not satisfy the modulus restriction of Lemma 30, which is why removing these exclusions first matters.

## 5. Nonprincipal characters under GRH, (10)

Let $\omega$ be nonprincipal modulo $Q'\le x^2$, primitive or imprimitive. Its complete period sum is zero, so the partial sums are $O(Q')$. Partial summation gives $|L(s,\omega)|\ll Q'|s|/\Re s$ for $\Re s>0$. GRH for the inducing primitive nonprincipal character implies that there are no zeros in $\Re s>1/2$, since the finitely many removed Euler factors have zeros only on $\Re s=0$. There is no pole at 1. A holomorphic logarithm exists on the simply connected half-plane with its Euler value on $\Re s>1$.

On the disk of radius $1.46$ centered at $2+i t'$ the real part of that logarithm is bounded above by $O(\log(x(2+|t'|)))$, with center value absolutely bounded by the Euler series. Borel–Carathéodory on radius $1.43$ and Cauchy's derivative bound on radius $1.40$ therefore yield
\[
 |L'/L(\sigma+i t',\omega)|\ll \log(x(2+|t'|)),\qquad .60\le\sigma\le2 .
\]
The Euler series handles $\sigma\ge2$ directly. The argument controls the logarithmic derivative and requires no bound of this strength on the inverse $L$-function itself.

### 5.1. First Perron integral

Use a half-integer $H\ge2$, $c=1+1/\log H$, height $T_1=(xH)^{10}$, and $-L'/L(s+i t',\omega)$ with $|t'|\le x^6$. For clarity the absolute truncation error is bounded by a constant times
\[
 \sum_{n\ge1}\Lambda(n)(H/n)^c
       \min\{1,(T_1|\log(H/n)|)^{-1}\}.
\]
For $H/2<n<2H$, the log distance is $\gg |n-H|/H$. Summing the reciprocal half-integer distances costs $O(\log(2H))$. With $\Lambda(n)\le\log(2H)$ this gives $O(H\log^2(2H)/T_1)$. The complementary ranges satisfy the same bound by absolute convergence and $\sum_{n\ge2}(\log n)n^{-c}\ll \log^2(2H)$. Shifting to $.60$ crosses no pole. The horizontal integrals cost $O(H\log(xH)/T_1)$, and the vertical integral costs $O(H^{.60}\log^2(xH))$ including the integral of $1/|s|$. Therefore
\[
 \sum_{n\le H}\Lambda(n)\omega(n)n^{-it'}
        \ll H^{.60}\log^2(xH).
\]
At arbitrary heights $t'$ replace $T_1$ by $(xH(2+|t'|))^{10}$ and use $\log(xH(2+|t'|))$ in the estimate. Any real cut can be replaced by a half-integer with identical sum. Prime powers of exponent at least two cost $O(H^{1/2}\log^2(2H))$, so the same estimate holds for the corresponding log-weighted prime sum.

### 5.2. The rough product and second Perron integral

For $\sigma=\Re s>.60$, partial summation against $u^{-\sigma}/\log u$ gives locally uniform convergence of $\sum_{p>Z}\omega(p)p^{-s}$. The imaginary twist has already been included in the preceding prime sum. This avoids a factor $|\Im s|$ in the partial summation. In particular for $|\Im s|\le x^6$ and $\sigma=.90$, the boundary term and integral are bounded by
\[
 \ll Z^{-.30}\log^2(xZ)
       +\int_Z^\infty u^{-1-.30}\log^2(xu)\,du
 \ll L^2 Z^{-.30}.
\]
The same bound holds for partial tails, hence for all $\sigma\ge.90$ by an additional decreasing factor $p^{-(\sigma-.90)}$. The log terms of degree at least two converge absolutely on compact subsets of $\sigma>.60$ and cost $O(\sum_{n>Z}n^{-1.80})=O(Z^{-.80})$ for $\sigma\ge.90$. It follows by exponentiation that
\[
 F_Z(s)=\prod_{p>Z}(1-\omega(p)p^{-s})
\]
extends holomorphically to $\Re s>.60$, with $|F_Z(s)|\le2$ in the required rectangle for large $x$. On $\Re s>1$ its coefficients are exactly $\mu(m)R_Z(m)\omega(m)$. This identity uses the full rough Möbius sequence. An arbitrary weight supported on rough numbers would not have the needed product.

Write the interval sum as a difference at half-integer endpoints $H\asymp M$. Perron for $F_Z(s-it)$ at height $T_2=x^5$ has coefficients with modulus at most one. The preceding truncation calculation gives $O(M L/T_2)$. Since $T_2+2x^3\le x^6$, the shift to $\sigma=.90$ stays within the product bound. Its horizontal cost is $O(M/T_2)$ and its new vertical integral is $O(M^{.90} L)$. This proves (10) uniformly in the endpoints and in the twists coming from the two sides of the comparison form.

## 6. Closing the arc estimate and its precise scope

For large $B_\chi$ and nonprincipal $\omega$, (10) gives $|M_\chi|\ll M^{-1/10}L$. The total squared contribution in (8) from these characters is at most
\[
 x^{o(1)}M^{-1/5}L^4\le x^{-1/30+o(1)}.
\]
For the unique principal possibility choose the log saving of Lemma 30 sufficiently large. For the small $B_\chi$ terms choose $2H_1>H_0+A_0+5$. These choices prove (8) for each fixed $H_0$, uniformly across the retained frequencies and all finite outer data. Conjugating the character on the second triple is a permutation of the family, so Cauchy introduces no further family size factor. Choose $H_0$ and the Fourier tail order sufficiently large relative to the fixed outer powers and $2D_*+5$. Consequently
\[
 |Q_Y^{\rm maj}|\ll xY L^{-2D_*-5}.
\]
Given draft (7), the same bound follows for $Q_Y$. The stated Cauchy factor $x/Y$ in the squared linear form then yields $O(xL^{-D_*-5/2})$ per dyadic $Y$. The remaining fixed logarithmic costs of the original decomposition may be paid by increasing the fixed $D_*$ at the beginning. This implication is limited to the specified bands and true cofactor average. Neither a fixed positive exponent prime variable nor a prescribed single cofactor is supplied by the major-arc calculation.

Paper check only. No Lean execution or external submission.
