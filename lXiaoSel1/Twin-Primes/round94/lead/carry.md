# R94a · One additive line, all characteristics: the Witt carry is the extra obstruction

**Candidate paper proof.** We determine when an arbitrary constructible trace multiplier in one additive direction can destroy square-root operator cancellation for a rational Artin–Schreier phase. Unlike the affine part of [R93b](../../round93/lead/sylow.md), this does not assume a degree less than the characteristic. The change of method matters: even the test by all three-direction differences misses some admissible phases. No priority claim.

## 1. Statement

Let \(q\) be any power of p, \(k=\overline{\mathbb F}_p\), and put
\[
 \psi(t)=\exp(2\pi i\operatorname{Tr}_{q/p}(t)/p),\quad
 \wp W=W^p-W,\qquad
 C_p(X,Y)=\frac{X^p+Y^p-(X+Y)^p}{p}\pmod p .
\]
The last quotient is taken **over the integers first**. Put \(z=x+y\). For \(F=P/Q\) with \(P,Q\in\mathbb F_q[x,y]\), \(Q\ne0\), total degrees at most H, H at least one, consider the rational-function test
\[
 \boxed{\quad F\ \in\ k(x)+k(y)+k(z)+k\,C_p(x,y)+\wp k(x,y)\ ?\quad}       \tag{1}
\]
The sum is additive, not a vector-space sum over k. Use the phase with the chosen additive frequency already included in F. The domain for the matrix is the whole affine line over the finite field. Values at \(Q=0\) are zero even at removable singularities.

* **No** in (1). For any ordinary constructible sheaves \(L,L^\dagger\) on \(\mathbb A^1\), mixed of weights at most zero, with conjugate traces,
\[
 \left\|\left(q^{-1/2}1_{Q\ne0}\psi(F(x,y))t_L(x+y)\right)_{x,y}\right\|_{2\to2}
       \ll (1+H)^4\sqrt{c(L)c(L^\dagger)}.                             \tag{2}
\]
Here and below use counting norms. The implied constant is absolute. Alternatively take \(L,L^\dagger\) in the complex class \(\mathscr C\) of [R92b §2](../../round92/lead/iteration.md) and **omit** \(q^{-1/2}\). One may replace \(x+y\) by \(x+a y,\ a\ne0\), by the corresponding substitution in (1).
* **Yes** in (1). A rank-one multiplier on its lisse open, extended by zero, of complexity bounded in terms of H alone, and of order dividing \(p^2\) there, attains norm at least \((q-H)/\sqrt q\) in the ordinary normalization. This is a sharp distinction for fixed H and growing q, not a claim that cancellation fails for *every* multiplier. It concerns a prescribed algebraic phase, not arbitrary functions on one finite grid.

We use the geometric coefficient and complexity conventions of R92b: an auxiliary prime different from p (take 2, or 3 when \(p=2\)), finite coefficient extensions as needed, and the [Sawin–Forey–Fresán–Kowalski complexity](https://javier.fresan.perso.math.cnrs.fr/conductors.pdf). Constant scalar twists by \(q^{-1/2}\) are allowed since q is an auxiliary-adic unit.

## 2. Three projections turn arbitrary rank into rank one

For a field K write \(G_K\) for its absolute Galois group. Use a common algebraic closure of \(k(x,y)\), and write
\[
 \mathcal G=G_{k(x,y)},\qquad
 \mathcal N=G_{\overline{k(y)}(x)}\triangleleft\mathcal G.
\]
Purely inseparable parts of these extensions do not affect the Galois actions. The quotient \(\mathcal G/\mathcal N\) is \(G_{k(y)}\). The three restriction maps to \(G_{k(x)},G_{k(y)},G_{k(z)}\) are **pairwise** jointly surjective. Indeed each pair of coordinates is an invertible linear change of variables. Any finite Galois extensions of the two separate rational function fields become linearly disjoint over the two-variable field: the product of their corresponding integral curves over the algebraically closed field k is integral, generically of the product degree. Pass to the limit by compactness. We do **not** assume triple independence.

Let \([F]\) denote the order-dividing-p character of \(\mathcal G\) determined by the Artin–Schreier equation \(W^p-W=F\), in additive character notation; choose the compatible sign throughout. Suppose for some finite-dimensional continuous representations \(E_x,E_z\) in the indicated coordinates the representation
\[
                       [F]\otimes E_x\otimes E_z
\]
has nonzero \(\mathcal N\)-coinvariants V. Since \(\mathcal N\) is normal, V is a representation of \(G_{k(y)}\); adjoining \(E_y=V^\vee\) gives a nonzero \(\mathcal G\)-invariant functional on the tensor of all four factors, by evaluation.

Fix i amongst \(x,y,z\), the other two called j and l. Given arbitrary \(g,h\in G_{k(i)}\), choose a lift of g trivial on j, and a lift of h trivial on l. Their commutator projects to \([g,h]\) on i, is trivial on both other coordinates, and acts trivially on the rank-one phase. Thus the functional factors through the commutator coinvariants of **each** \(E_i\). No semisimplicity of these representations is needed. The resulting three actions are abelian. Triangularize each over the algebraic closure of the coefficient field and take constituents. We obtain a relation of continuous characters
\[
                        [F]=\alpha(x)+\beta(y)+\gamma(z).              \tag{3}
\]
The inverses have been absorbed into the names. We can take all three characters of finite p-power order: their compact images are in the units of a common finite auxiliary-adic extension, and projection to the p-primary part of the residue multiplicative group, followed by Teichmüller lifting, preserves (3) and is the identity on p-power roots of unity. This uses the reduction kernel being pro-auxiliary-prime.

## 3. What can the abelian relation say?

Multiplication by p in (3) gives
\[
                      (p\gamma)(x+y)=-(p\alpha)(x)-(p\beta)(y).
\]
These three finite characters are lisse on some dense opens. The generic relation holds on the common lisse open in the plane: the Galois group of the function field surjects onto the étale fundamental group of a normal connected open. For every h outside a finite set, restrict to \(y=h\). The character \((p\gamma)(x+h)\) equals \(-(p\alpha)(x)\) generically, since constants over k have trivial Galois action. Their finite ramification sets on the affine line coincide. A finite nonempty set cannot have the same translate for all such h, so neither has a finite ramification point. Interchanging x and y gives this for \(p\beta\) too. The three therefore extend over \(\mathbb A^1\), and restriction at zero shows \(p\gamma=-p\alpha=-p\beta\) as one-variable characters. In particular \(\xi=p\gamma\) satisfies \(\xi(x+y)=\xi(x)+\xi(y)\). Pull back by repeated addition to obtain \(p\xi=0\).

By the [Artin–Schreier sequence](https://stacks.math.columbia.edu/tag/0A3J) on the affine line, \(\xi=[A]\) for a polynomial A. Reduce powers divisible by p via \([aT^{pj}]=[a^{1/p}T^j]\), dropping constants. Then necessarily \(A=cT\). Indeed a term of degree \(j>1,\ p\nmid j\) contributes a nonzero coefficient at \(x^{j-1}y\) to \(A(x+y)-A(x)-A(y)\). All nonconstant monomials here have total degree prime to p. Such a nonzero polynomial cannot be \(\wp W\): no finite pole of W is possible, and the top degree of \(\wp W\) would be divisible by p.

We spell out the length-two Witt step to see the exceptional term and its sign. On pairs in characteristic p use the abelian group law
\[
             (r,s)+(t,u)=(r+t,s+u+C_p(r,t)).
\]
Associativity follows by telescoping the integer polynomial before reduction. The p-fold multiple of \((r,s)\) is \((0,r^p)\), by the same telescoping. Coordinatewise p-th power Fr is an endomorphism, and \(\mathrm{Fr}-1\) gives a finite étale cover with kernel the pairs over \(\mathbb F_p\), cyclic of order \(p^2\) generated by \((1,0)\). In fact one first solves an ordinary Artin–Schreier equation for the first coordinate, then another for the second with a known correction. Take the faithful character of the kernel restricting on \((0,s)\) to the chosen order-p character. Denote the induced character for a right hand side \((cT,0)\) by \(B_c(T)\). Linearity of the connecting map and the pair law give
\[
 pB_c(T)=[(cT)^p]=[cT],\qquad
 B_c(x)+B_c(y)-B_c(x+y)=[c^p C_p(x,y)].
\]
Since \(p\gamma=[cT]\), the characters \(\alpha+B_c,\beta+B_c,\gamma-B_c\) have order dividing p. Each is an Artin–Schreier character of a rational function in its own variable by [Artin–Schreier theory over fields](https://stacks.math.columbia.edu/tag/09I7). Equation (3) now gives (1), with carry coefficient \(-c^p\). This proves the necessary condition.

## 4. Canonical data, descent and the large example

Normalize each one-variable summand in (1) over k by partial fractions: drop constants, reduce positive polynomial exponents and finite principal-part orders divisible by p by taking p-th roots of monomials. This is modulo \(\wp\); combine like terms at each step. Move any linear term in z to x and y. The three resulting fractions and the carry coefficient are unique. Indeed:

1. A remaining pole along \(x=b,y=b\) or \(z=b\) belongs to exactly one fraction, at order prime to p, impossible for a pure \(\wp\)-difference. In a representation of F each such divisor must occur in Q with at least that multiplicity: otherwise the largest pole in that difference still has order prime to p.
2. In a polynomial relation modulo constants and \(\wp\), all surviving monomials have at least one exponent not divisible by p. Such a polynomial must be constant: a rational W with no pole off infinity is a polynomial, and its leading homogeneous part in \(\wp W\) would consist solely of p-th powers. For \(j>1,\ p\nmid j\) the coefficient of \(x^{j-1}y\) now selects the term of degree j from the z-summand. The carry, at degree p, is distinguished by the same mixed monomial at that degree, of coefficient \(-1\). Finally read off both pure terms.
3. The polynomial parts have degrees at most H and a nonzero carry requires \(p\le H\). To see this, expand at generic infinity \(x=T,\ y=tT\). Proper fractions decay and F has pole order at most H. If the largest remaining homogeneous degree \(j>H\) is not p, then p does not divide j, impossible for \(\wp\). When \(j=p\) the leading coefficient is a nonzero multiple of \(C_p(1,t)\), not a p-th power in \(k(t)\) by its linear term. This too is impossible. In particular the one-variable degrees are bounded by \(2H\).

The canonical data descend to \(\mathbb F_q\) by uniqueness under q-Frobenius on coefficients. If the remaining difference equals \(\wp W\) over k, Frobenius sends W to \(W+b\) for a constant \(b\in\mathbb F_p\). Adjust W by a constant over k to descend it, allowing a constant remainder in \(\mathbb F_q\). At every rational point with \(Q\ne0\), W is regular: it satisfies a monic equation over the normal local ring there. Thus this Artin–Schreier difference has field trace zero.

These data give a finite test: the poles come from Q, the polynomial and carry bounds are as above, and the remaining \(\wp\)-equation can be checked modulo constants. For example the denominator of W divides Q up to a scalar after cancellation (all affine pole orders of the remainder are bounded by the corresponding orders of Q); at generic infinity W has pole order at most H. One can therefore try numerators of degree at most \(2H\) over the finite field after using common denominator Q. This is not an efficiency assertion.

For the large example choose \(c\in\mathbb F_q\) so the carry coefficient is \(-c^p\). The rank-one sheaf for \(B_c\) is defined over \(\mathbb F_q\) by the displayed cover, using the character sign giving the desired trace. Its rational-point value is the character on \(\sum_{j=0}^{\log_p q-1}\mathrm{Fr}^j(ct,0)\), with the sum taken in the pair law. This follows by telescoping Frobenius on a lift. The same identities therefore hold as trace identities, not just geometric isomorphisms. With carry present p is at most H, so these rank-one sheaves have complexity \(O_H(1)\), for instance by bounded algebraic families of finite covers and taking a character summand of the pushforward (quantitative sheaf theory, Theorem 6.8 and Proposition 6.19). When the carry vanishes no such cover is needed. Use the inverse of the combined z-character on the extra line, zero at its poles; the two pure phases can be removed by row and column unitaries. The matrix becomes \(q^{-1/2}1_{Q\ne0}\) up to a constant phase. Test constant unit vectors and use at most Hq rational zeros of Q.

## 5. Operator consequence and boundary cases

If (1) fails, §2–3 give zero geometric generic top compact cohomology in x with **any** two ordinary factors from x and \(x+y\), not just rank-one factors. Indeed top cohomology is given by the coinvariants above up to twist, by deleting finitely many points from the curve and using [Weil I, 2.10(ii)](https://www.numdam.org/item/PMIHES_1974__43__273_0.pdf#page=11). Constructibility gives finite exceptional y. Swapping x and y gives the same in the other direction. Apply [R92b §§1–2](../../round92/lead/iteration.md) as in [R93b §5](../../round93/lead/sylow.md), with \(q^{-1/2}\) in place of \(p^{-1/2}\). In the ordinary case use the normalized shift \([1] (1/2)\) per step, and in the complex version no shift or twist. In the latter case the only possibly generic ordinary degree zero comes from \((2,-1,-1)\); the two ordinary degree-zero factors are punctual and \(x\mapsto x+y\) has singleton fibres. The top vanishing just proved applies to the two degree-minus-one sheaves. Quantitative sheaf theory Theorem 6.8, Corollary 7.7 and Proposition 6.19 bound the transfer cost at each step by \(O((1+H)^4)c(L)\), respectively its conjugate cost. This proves (2) by alternating and taking even roots at fixed q.

* \(F=C_p\) is not a sum of the three ordinary rational phases modulo \(\wp\), but a single order-\(p^2\) multiplier suffices. For \(p=2\) this is \(xy\).
* \(F=x^p y\) passes the small-norm test **against arbitrary trace multipliers on \(x+y\)**. Its only term has degree \(p+1\), and the mixed part of \(z^{p+1}\) has two distinct terms \(x^p y+xy^p\); the second could not disappear. In contrast all three-direction additive differences vanish because the phase is biadditive. Thus the higher-difference obstruction alone is not exact here.
* At degrees below p, (1) reduces to the ordinary ridge test: if \(\wp W\) still has a pole anywhere, its order is at least p, excluded by the same pole bounds. There is no contradiction with \(x^p y=xy\) on the prime grid. The gain for this family is at fixed p as q grows, not a uniform improvement with H as large as q.

No conversion of an arbitrary integer prime mask to a trace multiplier is inferred. The three-projection argument cannot be repeated verbatim for four additive coordinates: on three other coordinates the Galois projections need not be jointly surjective.
