# R94b · A complete torus test by partial fractions over a perfected coefficient field

**Paper proposition.** This extends [R93b](../../round93/lead/sylow.md) to arbitrary characteristic and rational degree, on the torus and with any fixed finite list of monomial directions. The rational phase is reduced one variable at a time, over a *perfected* coefficient field. The extra term in the [one-additive-line theorem](carry.md) does **not** occur. No priority claim.

## 1. Statement and normalization

Let \(q\) be any power of p, \(k=\overline{\mathbb F}_p\),
\(\psi=e_p\circ\operatorname{Tr}_{q/p}\), and \(\wp W=W^p-W\). Let \(F=P/Q\)
over \(\mathbb F_q\), \(Q\ne0\), with both total degrees at most \(H\ge1\).
Put \(l_0=x\). Take distinct primitive directions \(l_j=x^{u_j}y^{v_j}\),
\(u_jv_j\ne0\), up to sign, \(1\le j\le J\); invert the argument if necessary
to make \(u_j>0\). Write \((u_0,v_0)=(1,0)\). Use actual integer exponents,
not residues modulo \(q-1\). Consider
\[
             F\stackrel{?}{\in}
                    k(y)+\sum_{j=0}^J k(l_j)+\wp k(x,y).            \tag{1}
\]
As in [R94a](carry.md), include the chosen additive frequency in F first.

For a **no**, the following holds for arbitrary ordinary constructible sheaves
\(L_j,L_j^\dagger\) on \(\mathbf G_m\) of weights at most zero with conjugate
traces, on counting spaces over \(\mathbb F_q^\times\):
\[
 \left\|\left(q^{-1/2}1_{Q\ne0}\psi(F(x,y))
               \prod_{j=1}^J t_{L_j}(l_j)\right)_{x,y}\right\|
   \ll (1+H)^4\prod_{j=1}^J C_{u_j,v_j}
                    \sqrt{c(L_j)c(L_j^\dagger)} .                   \tag{2}
\]
As in R93b, one may replace **one** of the additional slots by any pair in
the class \(\mathscr C\) with conjugate traces, dropping the normalization
\(q^{-1/2}\) in this version. Neither the ranks nor p are restricted.
A **yes** allows rank-one Artin–Schreier multipliers, extended by zero away
from their domains, of bounded complexity for fixed H, which make the norm in
the ordinary normalization at least
\[
                        \frac{q-1-H}{\sqrt q}.                     \tag{3}
\]
For \(q\le H+1\) the last bound can of course be trivial. This is a criterion
for uniform cancellation at fixed complexity as q grows, not an interpolation
criterion on the finite grid.

## 2. A canonical reduction in one variable

Let \(K=k(y)^{\mathrm{perf}}=\bigcup_{M\ge0}k(y^{1/p^M})\).
Over an algebraic closure of K expand F in partial fractions in x.
Discard the constant polynomial coefficient. In every other monomial of the
polynomial part, or a principal part at a finite pole \(\beta\), use
\[
       b\,X^{pi}\equiv b^{1/p}X^i\pmod{\wp},\qquad
            X=x\ \text{or}\ x-\beta,\quad i\ne0 .
\]
Combine like terms until all nonzero exponents are prime to p. The result R
belongs to \(K(x)\) by Galois equivariance over the perfect field K. Indeed,
with \(B_0(y)\) the discarded coefficient, one has
\[
                    F=R+B_0(y)+\wp W,\qquad W\in K(x).             \tag{4}
\]
For W one can just sum the corrections for all monomials over each complete
orbit of poles. A reduced expression cannot be nonzero and represent zero
modulo constants and \(\wp\) over \(\overline K(x)\): otherwise a pole of
order prime to p (possibly at infinity) would occur in an Artin–Schreier
difference. Thus R is unique. In particular this reduction is additive.

Use the commuting changes \(T_j(h):(x,y)\mapsto (xh^{-v_j},yh^{u_j})\),
parameters in \(k^\times\). They preserve the reduced form: x is merely
scaled, and the missing constant coefficient stays missing. With independent
parameters put
\[
                         \Delta R=\prod_{j=0}^J(T_j(h_j)-1)R .
\]
Use a common \(p^M\)-root of y and of every independent parameter when
necessary. Then we claim
\[
                   \boxed{\ \Delta R=0\ \Longleftrightarrow\ (1).\ } \tag{5}
\]
Indeed membership gives a zero reduced difference because each term is
killed by its own translation or is constant in x or an Artin–Schreier
difference. For the converse we will explicitly separate the terms.

## 3. Finite poles and the boundary

Write \(Y=y^{1/p^M}\) with M large enough that \(R,W\in k(Y)(x)\).
In these coordinates use independent parameters \(h_j=t_j^{p^M}\):
\[
                x\mapsto x t_j^{-p^M v_j},\qquad
                Y\mapsto Y t_j^{u_j}.
\]
Work first with the prime divisors of R in the two-dimensional torus which
depend on x. There are finitely many. A divisor not fixed by any of the
groups cannot occur: in \(\Delta R\) its untranslated copy can meet no
translated copy **as a prime divisor**, since independent variation of
any parameter in the translating vertex would force invariance. Each group
has invariant prime divisors only of the form
\[
  L_j=x^{u_j/g_j}Y^{p^M v_j/g_j}=\alpha,\qquad
         g_j=\gcd(u_j,p^M),\quad \alpha\in k^\times .
\]
Indeed the exponents are coprime, so one can complete them to a unimodular
coordinate system. The group scales the other coordinate through all
geometric points, and fixes \(L_j\). No such divisor is fixed by two groups.

For each j let \(R_j\) be the sum of the **whole proper partial fractions**
in x at all finite nonzero poles over divisors of this direction, including
all roots over \(k(Y)\). This grouping is defined over \(k(Y)\); to see it,
use partial fractions by irreducible denominators in \(k(Y)[x]\), or sum
the root fractions. Even if some denominator is inseparable, the former
definition works unchanged. Every \(R_j\) is regular at \(x=0\) and vanishes
at \(x=\infty\) over \(k(Y)\). On any one of the specified prime divisors
only the empty and the singleton j vertices can contribute to the principal
part of \(\Delta R\): other groups move the divisor, and no divisor depending
on Y alone can contribute there. Hence \(T_jR_j-R_j\) has no finite nonzero
pole in x. It is also regular at zero and vanishes at infinity, so it is zero.
The invariant field in the unimodular coordinates is \(k(L_j)\). Thus
\(R_j\in k(L_j)\) and
\[
                R_j^{p^M}\in k(l_j),\qquad L_j^{g_j}=l_j .
\]

After subtracting these terms the remainder is a Laurent polynomial in x
without a constant coefficient and with rational coefficients in Y. It still
has zero difference. If any coefficient had a pole at a nonzero finite
\(Y=\alpha\), the empty vertex would have a pole there, unlike all other
vertices since every \(u_j\ne0\). Hence the remainder is Laurent in both
variables. On \(x^bY^c,\ b\ne0\), the difference multiplies that monomial by
\[
                  \prod_{j=0}^J(t_j^{u_jc-p^M v_j b}-1).
\]
Thus a surviving monomial in the remainder has some
\(u_jc=p^M v_j b\). Its \(p^M\)-th power is a power of \(l_j\), since
\((p^M b,c)\) is an integral multiple of the primitive pair \((u_j,v_j)\).
This proves
\[
                       R^{p^M}=\sum_{j=0}^J A_j(l_j) .
\]
Raise (4) to \(p^M\), then replace \(F^{p^M}\) by F modulo \(\wp\), and
\(B_0^{p^M}\) by \(B_0\) likewise. All resulting corrections lie in
\(k(x,y)\), since \(B_0\in k(y)\) from polynomial division. This proves (5).

## 4. Heights, descent and the large branch

One can take \(M=2\lfloor\log_p H\rfloor\). In fact with
\(e=\lfloor\log_p H\rfloor\), each finite pole is a root of a polynomial
of degree at most H, hence separable after raising it to \(p^e\).
All its principal coefficients belong to the same splitting field. They
require at most e further p-th roots since their orders are at most H.
Explicitly, one starts in a finite separable extension E of \(k(y)\) after
raising the original roots to \(p^e\), so obtains R and W over \(E^{1/p^{2e}}\).
Galois invariance gives both over \(k(y^{1/p^{2e}})\). For \(F\) over
\(\mathbb F_q\) this argument, including the monomial corrections for W,
commutes with q-Frobenius on coefficients. The grouped expressions of §3
also commute with it, even when Frobenius permutes the scalar values of the
poles. Thus the \(A_j\) are rational functions over \(\mathbb F_q\), and the
remaining correction after (4) lies in \(\wp\mathbb F_q(x,y)\).

Each \(A_j\) has degree at most \(H p^M\le H^3\): the total number of poles
with multiplicity in x, including zero and infinity, before raising is at
most H; none has increased in the reduction. Grouping the proper fractions
does not introduce boundary poles; x-powers of each sign stay with a single
direction term by term. For the last bound one uses that the degree as a
rational map in x of \(A_j(l_j)\) is \(u_j\deg A_j\). The original \(B_0\)
has degree at most \(H(H+1)\), by ordinary polynomial long division in x
with coefficients of degree at most H: a common denominator is a power
\(\le H+1\) of the leading coefficient of Q. Now reduce each one-variable
fraction modulo \(\wp\) separately, including \(B_0\), to remove orders
divisible by p, retaining any constants. This procedure stays over
\(\mathbb F_q\) and does not increase the one-variable degrees.

Every resulting interior pole is on an actual pole of F. In the original
coordinates \(x,y\), all interior divisors \(l_j=\alpha\) are primitive
fibres, so a reduced pole there has geometric order prime to p. No other
direction has a pole on that divisor. The same applies to the y term on
horizontal fibres. If F were regular there the pole would have to come from
a \(\wp\)-difference, which is impossible. Therefore at every rational point
of the torus with \(Q\ne0\), all the terms and the final Artin–Schreier
correction are regular, the latter by normality of the local ring. Its
trace is zero. Invert the extra one-variable phases by ordinary
Artin–Schreier multipliers and remove pure phases by diagonal unitaries.
The remaining matrix has entries \(q^{-1/2}1_{Q\ne0}\). At most
\(H(q-1)\) points of the torus are excluded by the polynomial zero bound.
Constant unit vectors give (3).

## 5. Turning the test into a norm bound

If (1) fails, \(\Delta R\ne0\). For every fixed integer N there are N
parameters per slot with all choices of two distinct indices within each
slot giving nonzero
\[
                 \prod_j(T_j(h_{j,i_j})-T_j(h_{j,i'_j}))R .
\]
This is the finite intersection of nonempty open conditions, using the
change to \(t_j\) in §3 and independent ratios as in [R93b §4](../../round93/lead/sylow.md).
After specialization each sum is reduced in x, because every summand is:
all polynomial terms have no constant part and p-free exponents, and
principal parts at coincident poles can only add coefficients of already
p-free orders. The corresponding sum for F is therefore nontrivial modulo
\(\wp\) on \(\overline{k(y)}(x)\), by (4). This is precisely the nontrivial
order-p character required by R93b §§3–4, even when the original pole
orders exceed p. Use the same pro-p Sylow argument at fixed q: take
auxiliary prime 2 if p is odd and 3 otherwise. It gives generic top vanishing
for every collection of factors. Transposition preserves (1), allowing
inversion of any primitive direction. Consequently [R92b](../../round92/lead/iteration.md)
and [R93b §5](../../round93/lead/sylow.md) give (2) with the same complexity
costs over \(\mathbb F_q\); the two choices of auxiliary prime only require
two fixed families of morphisms for the quantitative bounds.

**Examples.** For a Laurent phase, first combine all monomials on each
simultaneous Frobenius chain:
\[
                  C_{r,s}=\sum_{b\ge0} c_{p^b r,p^b s}^{\,p^{-b}},
                   \qquad (r,s)\notin p\mathbb Z^2.
\]
Then (2) applies exactly when some nonzero \(C_{r,s}\) has \(rs\ne0\)
and \(u_j s-v_j r\ne0\) for all additional directions. Indeed after
one-variable x-reduction the corresponding term is
\(C_{r,s}^{p^{-i}} x^{r/p^i} y^{s/p^i}\), \(i=v_p(r)\);
distinct chains remain distinct. This permits \(p\mid u_j\) and
\(p\mid r\). For instance \(x^p y-xy^p\) survives as two chains unless
both slopes are covered; in contrast \((xy)^p-xy\) reduces to zero even
with no additional slots. The test is geometric, not a claim that a
particular tiny finite grid detects the obstruction. No unweighted integer
prime correlation estimate follows.
