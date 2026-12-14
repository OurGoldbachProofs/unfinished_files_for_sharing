# R93b · A Sylow criterion for rational phases with several line twists

**Paper proposition for review.** This extends the argument of [R93a](wild.md) from Laurent polynomials to rational phases. Instead of a wild inertia group at a single fixed place, use **one pro-p Sylow of the geometric generic Galois group**. Moving poles are then admissible. Substitutions commute on traces; the chosen lifts need not commute on the group. We also give an additive version, where a single translation has order p and cannot generate arbitrarily long progressions at fixed p.

## 1. A dichotomy for two families

Take an odd prime p, \(k=\overline{\mathbb F}_p\), and either

* the affine plane, axes \(U=\mathbf A^1\), additional forms \(l_j=x+a_jy\) with distinct nonzero \(a_j\in\mathbb F_p\); or
* the two-dimensional torus, axes \(U=\mathbf G_m\), additional forms \(l_j=x^{u_j}y^{v_j}\), where the integer pairs are primitive, \(u_jv_j\ne0\), and distinct up to sign.

These alternatives are **not** mixed. Put \(l_0=x\). For each additional form take an ordinary constructible sheaf \(L_j\) on U, mixed of weights \(\le0\), together with \(L_j^\dagger\) of the same kind realizing the complex conjugate trace. Conventions on coefficients, traces, complexity c and the class \(\mathscr C\) are those of [R92b §§1–2](../../round92/lead/iteration.md). Fix \(F=P/Q\) over \(\mathbb F_p\), with \(Q\ne0\) and numerator and denominator of total degrees at most \(H<p\). Use literal zero at \(Q=0\), even if factors can be cancelled.

The test is rational-function membership, **not** equality of functions on the finite point set:
\[
             F\ \stackrel{?}{\in}\ \mathscr R
                   :=k(y)+\sum_{j=0}^J k(l_j).                     \tag{1}
\]
If \(F\notin\mathscr R\), then, with counting norms on \(U(\mathbb F_p)\),
\[
  \left\|\left(p^{-1/2}1_{Q\ne0}\,e_p(F(x,y))
                         \prod_{j=1}^J t_{L_j}(l_j(x,y))\right)_{x,y}\right\|
   \ \ll\ (1+H)^4\prod_{j=1}^J C_j \sqrt{c(L_j)c(L_j^\dagger)}.       \tag{2}
\]
Here \(C_j\) are absolute for the affine forms, and depend only on \((u_j,v_j)\) on the torus. In one chosen slot we can instead take complexes \(L_j,L_j^\dagger\in\mathscr C\) with conjugate trace functions, **omitting** \(p^{-1/2}\) in that variant. Constants do not require p larger than the ranks, nor any invertibility of a torus exponent modulo \(p-1\). For a nonprimitive pair, use the primitive form and pull back the weight first by the appropriate power map.

If \(F\in\mathscr R\), then there are ordinary rank-one Artin–Schreier weights (extended by zero at poles), of bounded complexity for fixed degrees and slopes, making the norm at least
\[
                        (|U(\mathbb F_p)|-O(H))/\sqrt p .             \tag{3}
\]
In particular for bounded H and a bounded list of slopes this is a sharp distinction for estimates uniform in the weights. The numerical constants in (2) are not claimed optimal. This concerns trace weights, not arbitrary phases specified separately at every element of the base field.

## 2. Elementary rational-function test

For each j including 0 let \(T_j(h)\) substitute

* \((x-a_jh,y+h)\), with \(a_0=0\), on the affine plane;
* \((h^{-v_j}x,h^{u_j}y)\), with \((u_0,v_0)=(1,0)\), on the torus.

The parameters range over k or \(k^\times\), respectively. These commuting changes of variables fix \(l_j\) individually. For independent parameters \({\bf h}\) we claim
\[
  \Delta F:=\prod_{j=0}^J(T_j(h_j)-1)F
        \text{ is independent of x}\quad\Longleftrightarrow\quad
                               F\in\mathscr R.                     \tag{4}
\]
Membership clearly suffices. For the converse first work with the polar divisors **inside** the plane or torus. A prime divisor not fixed by any of these one-parameter groups has distinct translates at the different cube vertices, disjoint as prime divisors also from translates of all other components. Indeed an equality at two distinct vertices, varying just one parameter in their symmetric difference, forces invariance under that whole group. A fixed prime divisor for a group is a fibre \(l_j=\alpha\): use \((l_j,y)\) as affine coordinates, or complete \((u_j,v_j)\) to a unimodular integer matrix giving coordinates \((l_j,w)\) on the torus. The group translates or scales the second coordinate transitively on each fibre. Distinct directions share no invariant prime divisor. Thus if \(\Delta F\) is independent of x, no pole outside these fibres and the horizontal fibres \(y=\beta\) can occur.

On a pole \(l_j=\alpha\) expand the principal part using \(l_j-\alpha\) and the second coordinate just chosen. Each coefficient must be constant in the second coordinate. In fact at the untranslated divisor only the empty and the singleton j vertices can contribute. Subtracting those terms kills a coefficient exactly when it is invariant under all translations or all dilations of the second coordinate. Any surviving pole here is x-dependent. Subtract these constant principal parts. At a horizontal pole \(y=\beta\) only the empty vertex contributes, since every y-change is nontrivial with its own independent parameter. The principal part in \(y-\beta\) must likewise have constant coefficients, now in x. Subtract them too.

What remains is regular on the plane or torus. On the torus, a Laurent monomial \(x^r y^s\) survives differencing precisely when every \(u_js-v_jr\ne0\). If r is nonzero this contradicts x-independence. Every other monomial is on an allowed primitive ray (either sign), or depends only on y. This proves (4) on the torus.

On the plane the remaining polynomial has total degree \(\le H\): the subtracted proper fractions decay under generic simultaneous scaling of x,y. The coefficient of \(\prod h_j\) in the difference, then differentiated once in x, gives
\[
                       \partial_x\prod_{j=0}^J
                                   (\partial_y-a_j\partial_x)F_{\rm pol}=0. \tag{5}
\]
For binary forms of degree \(d<p\) its kernel has dimension \(\min(d+1,J+2)\). Indeed when \(d\ge J+2\) the transpose under the perfect ordinary differential pairing is multiplication by a nonzero binary form; in the other case the operator is zero. The d-th powers of the \(J+2\) distinct forms \(y,l_0,\ldots,l_J\) lie in that kernel and span the required dimension by Vandermonde, since the binomial coefficients do not vanish. Apply this in each degree. This proves (4) in the affine case and gives a direct test (5) after the finite-pole check.

The constant principal parts in allowed variables are unique and permuted within each direction by Frobenius, so their sums descend to \(\mathbb F_p\). The same holds for the Laurent coefficients, and the linear systems for the affine polynomial are over \(\mathbb F_p\). The one-variable fractions have bounded degrees: each original pole contributes at most its multiplicity and the sum of those multiplicities is at most H. For the Laurent remainder the individual pole orders at \(x=0,\infty\) and \(y=0,\infty\) are at most H: subtracting the proper fractions at nonzero torus parameters adds no pole at any such generic boundary. This bounds each remaining Laurent exponent. Choose the weights cancelling the additional one-variable phases; free row and column phases cancel the rest. Everywhere \(Q\ne0\) the individual terms are defined, since the finite poles retained above were genuine divisors of Q. The resulting nonnegative matrix equals \(p^{-1/2}1_{Q\ne0}\). Testing constant unit vectors and using at most \(Hp\) zeroes of Q gives (3).

## 3. One common compact group

Here is the part needed to use (4) with arbitrary constructible factors. Let \(B\) on U and \(E_j\) on U be ordinary constructible sheaves, without weight hypotheses in this step. Put \(E_0=B\). We assert that for \(F\notin\mathscr R\) the geometric y with
\[
     H_c^2\!\left(U,\ \mathcal L_{e_p(F(\cdot,y))}
                               \otimes\bigotimes_{j=0}^J l_{j,y}^*E_j\right)
                                  \ne0                              \tag{6}
\]
form a finite set. The exponential sheaf is extended by zero at the excluded points. If not, constructibility and compact base change give nonvanishing at the geometric generic y. As in R92b §2, excision and top compact cohomology on a curve give a nonzero trivial quotient of the generic tensor as a representation of
\[
  \mathcal N=\operatorname{Gal}(\overline{k(x,y)}/\overline{k(y)}(x))
           \ \triangleleft\
  \mathcal G=\operatorname{Gal}(\overline{k(x,y)}/k(x,y)).
\]
Use a single algebraic closure and take the algebraic closure of \(k(y)\) inside it. Purely inseparable extensions cause no change to the Galois actions. All the representations here are restrictions from \(\mathcal G\), by taking the geometric generic point of the plane or torus. All have positive rank in this case.

Choose a pro-p Sylow \(\mathcal P\) of \(\mathcal N\), i.e. with Sylow image in every finite quotient. We recall the argument (cf. [Kedlaya, Class field theory, §3.5, Exercise 4](https://kskedlaya.org/cft/sec_profinite.html)). Compatible choices in all finite quotients exist by compactness: a common finer quotient handles each finite list by the finite Sylow theorem. The resulting inverse limit subgroup surjects onto those choices. The same compactness applied to the closed conditions on a conjugating element proves conjugacy. In particular a nontrivial order-p character of \(\mathcal N\) is nontrivial on \(\mathcal P\).

Each substitution above preserves \(k(y)\) setwise and extends to an automorphism of the algebraic closure. It normalizes \(\mathcal G,\mathcal N\), and its action can be adjusted by conjugacy in \(\mathcal N\) so that it preserves \(\mathcal P\). Use this to pull back functions of g in \(\mathcal P\), with the convention that a phase R is changed to its substituted phase. All functions we use are restrictions of \(\mathcal G\)-class functions or are formed from these by multiplication and complex conjugation. On this algebra the changes preserve Haar integrals, are independent of the lift, and commute: any discrepancy between two lifts of the same substitution acts by inner conjugation in \(\mathcal G\). Moreover \(T_j(h)\) fixes the trace of the j-th factor, since it fixes \(l_j\); the possible ambiguity on a separable closure of \(k(l_j)\) is again an inner conjugation in that factor's Galois group.

On \(\mathcal P\) all these initial representations have finite image: their 2-adic realizations over finite coefficient extensions admit a stable lattice and the reduction kernel is pro-2. Write \(f_j\) for their normalized traces (of \(E_j\) pulled back by \(l_j\)), of modulus \(\le1\), and \(\theta\) for the Artin–Schreier character of F. By the trivial quotient and finite-group averaging, with probability Haar measure
\[
               \int_{\mathcal P}\theta(g)\prod_j f_j(g)\,dg
                        \ \ge\ 1/\prod_j\operatorname{rank}(E_j)>0. \tag{7}
\]

## 4. Erasing the unknown factors

For any positive integer N choose N constants \(h_{j,i}\) for each j so that *every* choice of two distinct indices in each slot gives a nonconstant rational function of x
\[
           R=\prod_{j=0}^J (T_j(h_{j,i_j})-T_j(h_{j,i'_j}))F.         \tag{8}
\]
Indeed the two-term differences equal common substitutions times the differences in (4), with independent differences or ratios of the parameters. Nonconstancy as a rational function of x over \(k(y)\) is a nonempty open condition (compare the cross product at two independent x-variables after clearing denominators). Take the finite intersection of these dense opens over the infinite algebraically closed field k. This works at fixed p including the additive case; there is no long cyclic progression assumption.

Every pole of (8) in x has order at most H. Each summand has that property before adding, since the changes in x are translations or dilations, and y remains in the coefficient field. Hence one pole has order in \([1,H]\), proving the Artin–Schreier character of R nontrivial on \(\mathcal N\), and thus on \(\mathcal P\). The integral of that last character vanishes.

In (7), first average the integrand over the N substitutions fixing \(f_0\), then apply Cauchy in g to remove \(f_0\). The diagonal in the resulting double sum costs at most \(1/N\). Each off-diagonal term has the phase difference of the two substitutions and each remaining function is still bounded by one and invariant under its own family, by commutation. Repeat for the remaining slots. More explicitly, if the absolute integral after r off-diagonal choices is at most \(b_r\) uniformly, one may take \(b_{J+1}=0\) by (8) and \(b_r=(1/N+b_{r+1})^{1/2}\). Thus (7) is impossible for arbitrarily large N. This proves (6).

This argument also tests phases without the degree hypothesis if one separately verifies that every last character in (8) is geometrically nontrivial. Mere formal nonconstancy then need not suffice; e.g. \((x^p-x)y\) vanishes on the rational grid.

## 5. Iteration and examples

The test transposes: after swapping x,y rescale the affine forms or permute the torus exponent pairs. Apply [R92b §2](../../round92/lead/iteration.md) on U to the ordinary kernel in (2), with its stated shift and twist. Its only potentially generic top term is (6) with \(B=\mathcal H^{-1}\) of the current input. For the variant with one complex slot, use the unshifted transform of [R92c §2](../../round92/lead/transverse.md); (6) now uses \(\mathcal H^{-1}\) in that slot as well. All maps in the additional slots have finite fibres separately in x,y, so the analysis of \(\mathcal H^0\) is unchanged. [Quantitative sheaf theory](https://javier.fresan.perso.math.cnrs.fr/conductors.pdf), Corollary 7.7, Theorem 6.8 and Proposition 6.19 give the transfer cost \(O((1+H)^4)\prod C_j c(L_j)\) per step, with matching conjugate cost, exactly as in R93a. Taking high even roots at fixed p proves (2).

* With twists in \(x+y,x-y\), \(x^2 y^2\) fails for \(p>4\): \(\partial_x\partial_y(\partial_y^2-\partial_x^2)\) annihilates \(x^2y^2\). Indeed \(12x^2y^2=(x+y)^4+(x-y)^4-2x^4-2y^4\). In contrast \(x^3y\) has derivative \(-6\), hence is admissible. This illustrates why a mixed monomial alone cannot be a test for additive lines.
* For twists at \(x+y\), \(x/(x+y)\) is admissible: on \(x+y=0\) the coefficient \(-y\) is nonconstant. \(1/(x+y)\) fails by exact cancellation.
* On the torus with a factor at \(x/y\), \((x+y)/(x-y)\) fails: it is \((z+1)/(z-1)\) at \(z=x/y\). In contrast \(x/(x-y)^2\) passes since its polar coefficient in \(z-1\) is \(1/y\).
* In the matching coordinates of R93a §5 this permits **rational** replacement phases whenever the resulting coset kernels pass (1) at the indicated complexity budget. It does not turn a general input into a trace function, nor bound the unweighted fixed-gap remainder.
