# R94c · An additive trace direction on two curves, with or without translation covers

**Paper candidate.** This extends the three-projection argument of
[R94a](../lead/carry.md), not a claim about priority or integer prime weights.
The new issues are failure of pairwise Galois independence, its removal by
a finite additive cover, and the non-cancellation of the main term on returning
to the original grid. The large branch is stated over extensions of **one
fixed, possibly enlarged**, finite ground field. There is no claim for every
small grid or for uniformity in a growing curve complexity.

## 1. Geometric test

Fix smooth projective geometrically integral curves C,D over a finite field
of characteristic p, nonconstant rational functions f on C and g on D,
and \(F\in k(C\times D)\) defined over the ground field, where
\(k=\overline{\mathbb F}_p\). Put \(\wp u=u^p-u\). Use affine opens on
which f and g are regular. The entries below are zero off a fixed dense open
where F is regular. Any such choice works. For finite extensions of cardinality q,
let \(\psi_q=e_p\circ\operatorname{Tr}_{q/p}\). Use counting norms.

For a function f define the \(\mathbb F_p\)-space
\[
 V_f=\{a\in k:a f\in\wp k(C)\}.
\]
Call f primitive when \(V_f=0\); one pole of order prime to p suffices.
Take \(V=V_f+V_g\) and let \(P:\mathbb A^1\to\mathbb A^1\) be the separable
additive isogeny corresponding to V in §2 (the identity for \(V=0\)).
Choose **one** geometric component apiece of
\[
   P(f')=f(x),\qquad P(g')=g(y),
\]
take smooth projective models \(C',D'\), and denote the maps back by
\(\pi_C,\pi_D\), of degrees \(d_C,d_D\). Write \(z'=f'+g'\), and
\(C_p(X,Y)=(X^p+Y^p-(X+Y)^p)/p\), over the integers before reduction.

The test is the following membership in an additive group of functions:
\[
 \boxed{\quad F\circ(\pi_C,\pi_D)
     \in k(C')+k(D')+k(z')+ k\,C_p(f',g')+\wp k(C'\times D').\quad} \tag{1}
\]
The alternatives are:

* **No.** For any ordinary constructible trace multiplier \(t_L\) on the
  additive line of weight at most zero, with an ordinary sheaf \(L^\dagger\)
  of weight at most zero giving its conjugate trace, one has
  \[
   \left\|\left(q^{-1/2}\psi_q(F(x,y))\,t_L(f(x)+g(y))\right)_{x,y}\right\|
       \ll_{C,D,f,g,F,\mathrm{opens}} \sqrt{c(L)c(L^\dagger)} .       \tag{2}
  \]
  Here c is the complexity of [R92b](../../round92/lead/iteration.md),
  with fixed embeddings; the estimate holds on every finite extension.
* **Yes.** There is a fixed such multiplier, of finite monodromy on its
  lisse open, after a fixed finite ground extension, making the norm at least
  \[
                   (1-o(1))\sqrt{q/(d_C d_D)}                        \tag{3}
  \]
  along all further extensions. Its generic rank is at most \(|V|\).
  For primitive f,g the multiplier is rank one.

This proves in particular that the yes/no test does not depend on the
components chosen: opposite outcomes would contradict each other over a
common field. Conditions on poles, functions and characters here are geometric,
not on the pointwise values of an arbitrary interpolating polynomial.

## 2. Removing the additive coverings

All function fields in §§2–4 are geometric. We use the
[Artin–Schreier sequence](https://stacks.math.columbia.edu/tag/0A3J) and
[degree-p cyclic extension criterion](https://stacks.math.columbia.edu/tag/09I7).
Over \(k(t)\), the classes \([a t]\) for \(\mathbb F_p\)-independent a
are independent: a nontrivial combination has a simple pole. Adjoining roots
of \(\wp u_i=a_i t\) gives a Galois extension with full translation group
\(\mathbb F_p^r\); a proper subgroup would be annihilated by a nonzero linear
functional, yielding a forbidden combination in \(\wp k(t)\).
For \(a_i\in V_f\) the extension embeds in \(k(C)\) via \(t=f\). Hence
\(|V_f|\le\deg f\), including the inseparable case; likewise for g.

For a basis \(a_1,\ldots,a_r\) of V the simultaneous affine equations give
a line and an additive polynomial \(t=P(T)\) of degree \(p^r\). Indeed
eliminate t via \(u_1\) and replace \(u_i\) for \(i>1\) by
\(u_i-(a_i/a_1)^{1/p}u_1\). The new coefficients
\((a_i/a_1)^{1/p}-a_i/a_1\) remain independent since the linear map
\(v\mapsto v^{1/p}-v\) has kernel \(\mathbb F_p\). Induct.
Conversely every index-p subfield (meaning degree p over the base) in
a separable additive polynomial cover \(t=Q(U)\) is of this type. Its
subgroup H in \(\ker Q\) is a hyperplane. The invariant monic polynomial
\(R(U)=\prod_{h\in H}(U-h)\) is additive by induction on the dimension,
using \(\prod_{i\in\mathbb F_p}(X-i b)=X^p-b^{p-1}X\). Thus Q is a nonzero
scalar times \(R^p-b^{p-1}R\) for some \(b\ne0\). So \(\wp(R/b)=a t\).

Put \(K=k(C)\) over \(k(t)\) via f, \(L=k(T)\) via P. Every lifted
component has field the compositum KL for an embedding in a common closure.
Suppose \(a T=\wp U\) in KL for some \(a\ne0\). Then \(L'=L(U)\subset KL\)
has degree p over L and is again an elementary abelian Galois extension
of \(k(t)\), from the separable additive polynomial \(P(\wp U/a)\).
Since \(KL'=KL\), the Galois degree formulas imply
\[
              [K\cap L':K\cap L]=p .
\]
But \(K\cap L'\) is generated by its degree-p subextensions. Each comes
from a class \([b t]\) with \(b\in V_f\), hence is contained in L, a
contradiction. Both lifted functions are therefore primitive.

## 3. Pairwise projections: the precise obstruction

Here C,D and f,g denote arbitrary curves and functions as at the start.
Write \(K=k(C\times D)\), \(z=f(x)+g(y)\); \(G_E\) means the absolute
Galois group of a field E. We prove
\[
    G_K\longrightarrow G_{k(C)}\times G_{k(z)}
             \text{ is onto}\quad\Longleftrightarrow\quad V_g=0.    \tag{4}
\]
Indeed if \(\wp u=a g,\ a\ne0\), the two pulled-back characters
\([a z],[a f]\) coincide, and the former is nontrivial on its own field.

For the converse write \(t=z-f(x)\) and \(B=k(C)(z)=k(C)(t)\).
Over B the two-coordinate product map is onto: finite Galois covers of C
and of the z-line are jointly independent by integrality of their product
over k and the product degree. Their compositum over all such covers is
a Galois extension \(\mathcal P/B\). If surjectivity fails over K, then
\(K\cap\mathcal P\ne B\) by the fixed-field theorem. This finite separable
intermediate extension is obtained by base change from an intermediate
extension of \(k(D)/k(t)\): take the Galois closure of the maximal separable
part and use regularity of B over \(k(t)\); the purely inseparable remainder
adds no separable intermediate fields. Since \(\mathcal P/B\) is normal,
the base change of the normal closure M of this intermediate field over
\(k(t)\) is also in \(\mathcal P\). Set \(G=\operatorname{Gal}(M/k(t))\).
Thus G is a quotient of \(G_{k(C)}\times G_{k(z)}\).

1. M is unramified at every finite t. A finite product cover containing its
   base change is unramified at the generic point of \(z=f(x)+t_0\), because
   both projections there are dominant. Ramification over \(t=t_0\) would
   persist: the completed base extension is from \(k((t-t_0))\) to
   \(k(C)((t-t_0))\); a ramified local extension is totally ramified over
   the former and its uniformizer's Eisenstein polynomial stays Eisenstein.
2. The z factor maps onto G, by geometric integrality of the cover after
   adjoining \(\overline{k(C)}\) and using \(t=z-f(x)\). Thus the first
   factor maps into the centre. The quotient cover with group
   \(G/Z(G)\) consequently comes from the z-line alone. On specializing
   \(x=x_0\) for all but finitely many points, the translate of that cover
   by \(f(x_0)\) is isomorphic to one fixed cover of the z-line. Indeed the
   two inverse function-field isomorphisms over \(k(C)(z)\) have finitely
   many coefficients and relations; exclude the poles and the finitely
   many specializations making a nonzero denominator identically zero.
   Since the allowable values of \(f(x_0)\) are cofinite, their differences
   are all k. **Every** translation therefore lifts to the smooth projective
   quotient cover.
3. Such a cover can have only a p-group as deck group. The lifts are
   infinitely many automorphisms preserving the nonempty fibre above infinity.
   For a smooth projective curve of genus at least one that stabilizer is
   finite: embed by a sufficiently large multiple of the reduced fibre;
   the projective stabilizer is of finite type and its tangent algebra
   injects into the vector fields vanishing there, of negative line bundle
   degree. Thus the curve is a projective line. Three or more points at
   infinity have finite stabilizer. For two points the stabilizer is
   \(k^\times\rtimes\{\pm1\}\) in suitable coordinates. In the group of lifts
   the index-at-most-two subgroup fixing them individually would still be
   infinite; each such element has order dividing p times the deck-group
   order (its p-th power is a deck transformation), impossible in
   \(k^\times\). For a singleton fibre the deck group is affine. Its
   linear-part quotient has order prime to p and is cyclic; it must be
   trivial, since there is no nontrivial cyclic prime-to-p cover ramified
   only at infinity (by Kummer or Riemann–Hurwitz). So only translations
   remain.
4. Hence \(G/Z(G)\) is a p-group. A Sylow p subgroup S maps onto it, so
   \(G=S Z(G)\), S is normal, and \(G/S\) is abelian of order prime to p.
   It again must be trivial by step 1. In a finite p-group every proper
   subgroup is contained in a normal subgroup of index p. The original
   nontrivial intermediate field therefore contains a cyclic degree-p
   subfield.

Its character \([A(t)]\) now comes, after pullback, from a sum of two
characters, one on C, one on z. Indeed the character factors through the
product quotient and is additive on the direct factors. Specializing the C
coordinate in the common lisse open shows that translates of \([A]\) by a
cofinite set are the same geometric character. The following elementary
observation shows \([A]=[a t]\) for some \(a\ne0\), contradicting
\(V_g=0\), and proving (4).

**Translation observation.** An order-p character on \(k(t)\) with finite
orbit under translations has no finite ramification points (otherwise the
union of those finite ramification sets would be an infinite finite set).
Represent it by a polynomial via Artin–Schreier on the affine line and reduce
degrees divisible by p; reduced coefficients of positive degree are unique
by the pole test. If the largest remaining degree is \(j>1\) with coefficient
b, the coefficient at t after translation by h and reduction contains
\(jb h^{j-1}\). All other terms involve strictly smaller rational powers of h:
a \(t^{p^i}\) contribution from degree r gives exponent \(r/p^i-1\).
After a common Frobenius root substitution this is a nonconstant polynomial,
contrary to finite orbit.

## 4. Necessity and the small branch

Work on \(C',D'\), now suppressing primes, with f and g primitive.
By (4) and its swap, and independence of the separate C and D coordinates,
the absolute Galois maps onto all three pairs of coordinates C, D, z.
The commutator argument of [R94a §2](../lead/carry.md) now applies verbatim:
if a rank-one phase \([F]\) tensored with an arbitrary representation from C
and one from z has nonzero \(G_{\overline{k(D)}(C)}\)-coinvariants,
their quotient is a \(G_{k(D)}\)-representation. Add its dual as third
factor. Lifting successive commutators with one other coordinate fixed
trivial forces the invariant functional to factor through all three
abelianizations. Taking constituents and the p-primary parts gives
\[
                     [F]=\alpha(x)+\beta(y)+\gamma(f(x)+g(y))
\]
for characters of finite p-power order. Neither irreducibility nor
semisimplicity of the input is needed.

Put \(\xi=p\gamma\). Restrict the multiplied relation to \(y=y_0\) at
all good points. It says \(\xi(f(x)+h)=-p\alpha(x)\) for all h in a
cofinite set. For any two such h the corresponding difference of translates
of \(\xi(T)\) lies in the finite kernel of restriction from \(k(T)\) to
\(k(C)\) (on characters), since the image subgroup has finite index.
Its translation orbit is finite too: all simultaneous translates except
finitely many remain in this kernel. A nonzero such character would give,
by a p-power multiple, an order-p character in the kernel with finite orbit,
contrary to primitivity by the translation observation. Thus \(\xi\) is
translation invariant, and \(p\alpha=-\xi(f),\ p\beta=-\xi(g)\).

In fact \(\xi(t+s)=\xi(t)+\xi(s)\) over \(k(t,s)\).
The difference becomes trivial after \(t=f(x),s=g(y)\) by the multiplied
relation. It therefore factors through the product of the two separate
normal closures of the separable coordinate extensions (purely inseparable
parts are immaterial). A character of this product splits into two
one-coordinate characters, and each is trivial by specializing the other
coordinate at a good constant and using translation invariance.
There are no finite ramification points of \(\xi\); the equality holds
on the whole plane. Pull back along repeated addition to get \(p\xi=0\).
Thus \(\xi=[cT]\) by the observation, allowing \(c=0\).
The computation of [R94a §3](../lead/carry.md) with length-two Witt
character \(B_c\) gives
\[
 pB_c(T)=[cT],\qquad
 B_c(f)+B_c(g)-B_c(f+g)=[c^p C_p(f,g)] .
\]
Then \(\alpha+B_c(f),\beta+B_c(g),\gamma-B_c\) all have order dividing p
and are ordinary Artin–Schreier characters of one-variable rational
functions. This yields (1), with carry coefficient \(-c^p\).

To apply this when the original curves were not primitive, a nonzero
generic top coinvariant quotient remains a nonzero quotient after restricting
to the lifted geometric generic curve group. The original z factor pulls
back by \(P(z')\). The same holds with the roles of C,D reversed.
Consequently failure of (1) rules out both top groups already downstairs.
Iterate the two transforms as in [R92b §§1–2](../../round92/lead/iteration.md):
after shift and half twist, ordinary cohomology is nonpositive with degree
zero of finite support; the only possible new generic degree zero is the
excluded top coinvariant in curve degree two. This uses compact base change
on the smooth input curve and constructibility on the other. All morphisms,
embeddings, additive phases and opens are fixed here. The complexity inequality
[Quantitative sheaf theory, Thm 6.8](https://javier.fresan.perso.math.cnrs.fr/conductors.pdf)
therefore costs a fixed multiple of \(c(L)\), respectively \(c(L^\dagger)\),
per step. Even powers and roots at fixed q give (2).

## 5. Returning the large branch to the original grid

Suppose (1) holds. Enlarge the finite base once for all data, components,
kernel points of P, representatives in (1), and the corresponding finite-order
characters. The Witt identity gives a rank-one separation of the phase on the
lifted product, say
\[
       \psi_q(F\circ(\pi_C,\pi_D))=a(x')b(y')r(f'+g'),
\]
with all factors unit phases on their lisse opens; the identity is exact on
further extensions by the Witt trace calculation in [R94a §4](../lead/carry.md).
Restrict to opens where the representatives are regular. This costs at most
\(O(q)\) pairs, by the fixed degrees of the exceptional subvarieties.
Extend the inverse of the z' sheaf by zero and push it forward by the
finite étale P, obtaining L on the original z-line. Its trace is a sum over
rational preimages, and its conjugate comes from pushing forward the opposite
character. They have bounded complexity independently of extension degree.

Use vectors downstairs obtained by summing \(\overline a,\overline b\)
respectively over rational preimages under \(\pi_C,\pi_D\). Cauchy on
fibres and the Weil estimates for the smooth curves bound the product of
their counting norms by \(\sqrt{d_C d_D}(q+O(\sqrt q))\). Before the matrix
normalization the bilinear pairing is
\[
  \sum_{e\in\ker P}\ \sum_{x',y'} r(f'+g')\overline{r(f'+g'+e)}
                          + O(q).                                  \tag{5}
\]
Terms where one of finitely many arguments is excluded affect at most
\(O(q)\) pairs. If \(r(T)\overline{r(T+e)}\) comes from a geometrically
trivial character, take a further fixed ground extension so that its
finite constant twist is 1. Such e, including zero, then each give
\(q^2+O(q^{3/2})\).

For every other e its bounded trace function R has \(\sum_T R(T)=O(\sqrt q)\)
by the curve Weil bound for a nontrivial rank-one character. For every
nonzero additive frequency h, both sums
\(\sum_{x'}\psi_q(h f'(x')),\ \sum_{y'}\psi_q(h g'(y'))\) are \(O(\sqrt q)\)
uniformly: primitivity rules out a geometric constant, and the conductor
is bounded by the fixed pole orders (alternatively apply quantitative
sheaf theory to this fixed one-parameter family). Expand \(R(f'+g')\) by
additive Fourier inversion. The zero frequency costs \(O(q^{3/2})\);
the rest costs \(q^{-1}O(q)\sum_h|\widehat R(h)|=O(q^{3/2})\)
by unnormalized Parseval and Cauchy. Thus (5) has magnitude at least
\(q^2-O(q^{3/2})\). This proves (3) without requiring a choice of a
rational lift above every original point and without assuming all deck
translates have the same phase.
