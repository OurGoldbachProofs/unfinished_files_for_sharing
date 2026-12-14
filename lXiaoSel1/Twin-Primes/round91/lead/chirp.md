# R91b · Six dense quadratic tests: one leg prescribed, both other legs free

**Paper corollary of [the cyclic Sidon sixth moment](sidon.md).** Use
\(m=p-1,\ \Gamma=\mathbb Z/m,\ \chi(\xi)=e_m(1)\) as there. Put
\[
 g_c(x)=p^{-1/2}\sum_{v\bmod m}e_p(c\xi^v)e_m(xv),\qquad
 {\cal T}=\sum_{i,j}g_c(i-j)a_i b_j f_{Ai+Bj}.
\]
Here \(c\ne0\bmod p\), the three vectors are complex, counting 2-norm at most one, no implicit conjugation. Put \(C=A+B\) and
\(\widehat a(u)=m^{-1/2}\sum_i a_i e_m(iu)\); use the **negative** sign for \(\widehat b,\widehat f\). In particular
\[
 {\cal T}=\sqrt{m/p}\sum_{v,r\bmod m}e_p(c\xi^v)
                    \widehat a(v+Ar)\widehat b(v-Br)\widehat f(r).       \tag{1}
\]
For \(A=B=1\) this is the normalization of [six-axes (4)](../sieve/six-axes.md).

Take the absolute exponent \(\delta\) of sidon (1), reduced to at most \(1/10\). Put \(\kappa=\delta/1024\), \(\sigma=\delta/16\). If
\(\max_{Y=A,B,C}\gcd(Y,m)\le p^\kappa\), there is **one** exceptional set of at most \(O(p^{1-10\kappa})\) curvatures \(t\bmod m\), depending on p, the generator and the slant, with the following property for every other t. If **any one** of
\[
                a,b,f,\widehat a,\widehat b,\widehat f
\]
is \(\gamma_{t,l}(x)=m^{-1/2}e_m(t x^2+l x)\), then
\[
            \boxed{|{\cal T}|\ll p^{1/4-\sigma}.}                     \tag{2}
\]
Both other legs may be arbitrary unit-ball vectors chosen *after* t and l. The exception is simultaneous in l, the nonzero frequency c and the choice of leg. A supported sum on \(p^\sigma\) modulations of any one good t, with squared coefficient sum at most one, still costs \(O(p^{1/4-\sigma/2})\). These modulations are orthonormal. In particular, the three chirps in the necessary test in six-axes §4 need no longer occur together.

For orientation: the complete polynomial-log sum for the quadratic case has the pointwise exponent \(3/4\) in Banks–Shparlinski (2007), [Lemma 1, pp.68–69](https://cervantes.erdospublish.org/archive/2007/udt.2007.2.issue-2/UDT.2007.2.00005/BanShpa07.pdf#page=3). We use the new-to-this-chain average of sidon.md, **not** an improvement for every curvature. No priority claim.

## 1. Two complete sums, including the even and nonunit cases

For an integer \(D\ge1\), \(M=Dm\), define over the lifted cyclic group
\[
 S_D(k,l)=\sum_{v\bmod M} e_M(kv^2+lv)e_p(c\xi^v),\qquad
 G_D(k,l)=\sum_{x\bmod M} e_M(kx^2+lx)g_c(x).
\]
By the exact expansion in sidon §1, with all four indices \(h_1,h_2,x,y\) now lifted to modulus M, we have
\[
                \sum_{k,l\bmod M}|S_D(k,l)|^6
                 \ll D^7 p^{11/2-\delta}.                              \tag{3}
\]
Indeed the quadratic constraint reduces to its former one modulo m; each admissible old quadruple has at most \(D^4\) lifts; the inner sum over the common translate is \(D(p\,1_{\text{old additive equation}}-1)\). Drop the negative part and use the already proved positive count \(O(p^{5/2-\delta})\); orthogonality costs \(M^2\). As before translating v absorbs every nonzero c into the linear phase. Consequently the number of k for which \(\sup_{l,c\ne0}|S_D(k,l)|>p^{3/4-\delta/12}\) is \(O(D^7 p^{1-\delta/2})\), l always unrestricted.

For \(G_D\) put \(r=\gcd(2k,M), n=M/r,\ s=2k/r\); here k denotes any selected integer representative. For \(n>1\) choose \(s'\) inverse to s modulo n. Completing the quadratic Gauss sum
\(Q_k(b)=\sum_{x\bmod M}e_M(kx^2+bx)\)
gives support \(b=b_0\bmod r,\ b_0=-kn\) and modulus \(\sqrt{Mr}\) there. In fact squaring and differencing leaves only increments that are multiples of n, and \(k n^2(z^2-z)=0\bmod M\) for each integer z. Translation by \(s' y\) gives
\[
 Q_k(b_0+ry)=Q_k(b_0)e_M(-k(s')^2 y^2-b_0s'y).
\]
In \(G_D=p^{-1/2}\sum_{u\bmod m} e_p(c\xi^u)Q_k(l+Du)\), repeat this u-sum \(2rD\) times, dividing by the same factor. On the support take \(y=(l+Du-b_0)/r\), so the translation factor is
\[
 e_{2rM}\!\left(-s(s')^2(l+Du-b_0)^2-2b_0s'(l+Du-b_0)\right).
\]
Insert the support congruence by additive orthogonality at cost one in absolute coefficient sum. Hence
\[
 |G_D(k,l)|\le\frac1{\sqrt{rD}}\max_b
                 |S_{2rD}(-s(s')^2D^2,b)| .                           \tag{4}
\]
There is no division by a nonunit inside a phase.

Suppose \(D\le2p^{3\kappa}\). Values \(r>p^{20\kappa}\), including \(n=1\) for p large, account for at most \(2M\tau(M)p^{-20\kappa}\) k modulo M. For fixed smaller r the new quadratic argument reduces modulo n to \(-D^2s'\); any one resulting argument therefore has at most \(2D^2\) possible k, since \(s'\) determines s modulo n and \(2k\bmod M\) has at most two k-lifts. This counting is valid with any fixed choice of representatives and inverses. From (3)–(4) the number of k at modulus M for which either S or G exceeds the same threshold for some l or nonzero c is bounded by
\[
 \ll M\tau(M)p^{-20\kappa}
        +\tau(M)D^2(2Dp^{20\kappa})^7 p^{1-\delta/2}.
\]
In particular this is \(O(p^{1-16\kappa})\), since \(\tau(M)=p^{o(1)}\), \(1+3\kappa-20\kappa=1-17\kappa\), and \(167\kappa<\delta/2-16\kappa\).

## 2. One simultaneous lifting for all six choices

Choose lifts A,B of the slope residues and put \(C=A+B\). Arrange that
\[
 D=\prod_{r\mid m,\ r\ {\rm prime}} r^{v_r(ABC)}
      \ \le\ 2\gcd(A,m)\gcd(B,m)\gcd(C,m)\ \le 2p^{3\kappa}.
\]
Indeed at \(r^e\parallel m\), if just one of A,B,C is divisible by \(r^e\) we can make that valuation exactly e; if two are, all three are, and we take A and B both \(r^e\bmod r^{e+2}\). Then C has valuation e except for one extra power of 2 at \(r=2\). Use CRT. In particular each of A,B,C has gcd with \(M=Dm\) at most \(2p^\kappa\). Since \(ABC/D\) is a unit modulo m, choose
\(z\equiv t(ABC/D)^{-1}\bmod m\), so \(ABCz\equiv Dt\bmod M\).

Lift the two summation variables in the defining sum or (1) to modulus M, dividing by \(D^2\); do **not** take a new Gauss kernel modulo M. Absorb the linear modulation of the prescribed leg into the linear phase in the free variables. The two identities
\[
 (Ai+Bj)^2=ACi^2+BCj^2-AB(i-j)^2,\qquad
 B(v+Ar)^2+A(v-Br)^2=Cv^2+ABC r^2
\]
give the following table. Each line decomposes the prescribed numerator \(Dt\) times its argument squared, modulo M, into \(k x^2\) on the unpaired coordinate and separate quadratic phases on the two other legs. Write \(u=Ai+Bj,\ y=v+Ar,\ w=v-Br\).

| prescribed | x | k | other two arguments |
|---|---|---|---|
| \(a\) | \(i-j\) | \(AB^2 z\) | \(j,u\) |
| \(b\) | \(i-j\) | \(A^2B z\) | \(i,u\) |
| \(f\) | \(i-j\) | \(-A^2B^2C z\) | \(i,j\) |
| \(\widehat a\) | \(v\) | \(AC^2 z\) | \(w,r\) |
| \(\widehat b\) | \(v\) | \(BC^2 z\) | \(y,r\) |
| \(\widehat f\) | \(v\) | \(-C z\) | \(y,w\) |

For example \(Dt i^2=Bz(u^2-BCj^2+AB(i-j)^2)\), and \(Dt\,y^2=ACz(Cv^2+ABC r^2-Aw^2)\) modulo M.

Normalize each of the two other lifted vectors by \(D^{-1/2}\), so its counting norm is at most one; multiply it by its own quadratic phase. The prefactor remaining is \(1/(D\sqrt m)\) on the first three lines and \(1/(D\sqrt p)\) on the last three. Use \((x,j)\) (or \((x,i)\)) on the first three lines and \((v,r)\) on the last three. Expand the two normalized vectors in the unitary Fourier basis mod M. Summing the second independent variable imposes one affine equation on the two frequencies, canceling the \(1/M\) from the expansions. Each of its two coefficients is one of \(\pm1,\pm A,\pm B,\pm C\); the frequency graph therefore has row and column degree at most \(2p^\kappa\). Cauchy or Schur bounds the remaining bilinear sum by \(2p^\kappa\) times the maximum in l of \(|G_D(k,l)|\) or \(|S_D(k,l)|\) respectively.

The map from t modulo m to each k modulo M has fibres of size at most \(p^{5\kappa}\), already by reducing the table modulo m and counting the at most five possibly nonunit factors. The six bad preimages together have size \(O(p^{1-10\kappa})\). For every other t the total is \(O(p^{1/4-\delta/12+\kappa})\), proving (2).

## 3. Consequences and limits on the actual sign test

* A full dense weighted matching test in the [R90 §2 scalar](../../round90/lead/bare.md) is now inexpensive. Take **one** eligible \(p\parallel q\) per complete row, \(p>\exp((\log\log X)^2)\), as selected there, and any one allowed slant. On its local label choose a weight w which is a combination of the good chirps in the original or transformed label coordinate, with absolute coefficient sum at most \(p^{1/4+\sigma/2}\). Then
\[
       \left\|\left(D(c)_{ji} w(Ai+Bj)\right)_{ji}\right\|_{\rm op}
                      \ll p^{-\sigma/2},\qquad
       D(c)_{ji}=\frac{\sqrt p}{m}g_c(i-j).
\]
This follows by (2) with arbitrary a,b. In particular any single good chirp multiplied by \(p^{1/4+\sigma/2}\) qualifies. If intersecting with the inherited R83–R86 masks additionally require \(|w|\le1\). On the unforced factor, separated unit phases in the order restrictions cost \(p^{o(1)}\); a principal or diagonal forcing still uses its old \(8/(p-1)\) total bound. The old sparse graph correction is thus charged only once. With the R90 energy budget \(O(X\log X)\) this bounds the complete-row integral by \(o(X)\), equivalently \(o(H)\) after removal of the logarithmic weights. One may select the good test using the actual two vectors for \(LP,Lf'\) and the integration coordinate; c is the nonzero local frequency at either fixed shift. No statement about the complement follows. The scalar using the all-one label weight cannot be replaced by these small tests: the unmasked all-one matrix is unitary.
* A further exact reduction for the **full square** when \(A=B=1\): after the [six-axes clipping](../sieve/six-axes.md), smallness of all the above good chirp coefficients may be imposed simultaneously. More precisely there exist fixed \(\theta,\nu,\epsilon>0\) such that every unit-ball triple can be replaced by another unit-ball triple with the six sup norms \(\le p^{-1/4-\theta}\) and all good chirp inner products in any of the six domains \(\le p^{-\nu}\), changing \({\cal T}\) by \(O(p^{1/4-\epsilon})\). To justify simultaneous rather than successive hard cuts, for each vector project onto the intersection of these constraints (including the transformed ones). Put \(q_*=p^{-1/4-\theta}\), \(u_*=p^{-\nu}\). If x projects to y, the active-gradient argument of six-axes §4 gives
\(x-y=d+U^*e+R\), where d and e are supported on the respective active coordinates, U the corresponding unitary, and R is a phased sum of the active unit chirps or inverse-transformed unit chirps of total coefficient mass J. Hence
\(q_*(\|d\|_1+\|e\|_1)+u_*J=\operatorname{Re}\langle y,x-y\rangle\le1/4\).
Both supports have size at most \(q_*^{-2}\). Restricting this identity of vectors to either support gives
\(\|d\|_2,\|e\|_2\ll 1+1/(\sqrt m\,q_*^2)+J\ll p^{2\theta}+p^\nu\),
since \(\|U\|_{\max}=m^{-1/2}\). Thus six-axes (2) pays the two coordinate terms and (2) here pays R. If \(\rho,\gamma\) are the sparse parameters there, take \(2\theta<\min(\rho,\gamma/2)\) and \(\nu<\min(\gamma/2,\sigma/2)\); replace one leg at a time. The projected vectors retain norm at most one because zero is feasible.
* The above conclusions do not imply a gain for all k, all linear combinations of chirps, or all dense vectors. In particular no estimate of the whole remaining signed correlation, let alone a positive lower bound for fixed-gap prime pairs, follows.
