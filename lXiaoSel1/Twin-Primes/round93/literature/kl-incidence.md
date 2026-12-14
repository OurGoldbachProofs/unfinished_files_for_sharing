# R93d · Bilinear coupling: a square-root incidence bound in all degrees

**Proposed corollary.** Compare [Yao Zhi, arXiv:2610.03819v1 Thms 1.1–1.3](https://arxiv.org/pdf/2610.03819v1#page=3).
The display (18) in that preprint is exactly the useful interface; only after
that display do we depart from its proof. We do not assert priority. For
nonconstant \(F,G\in\mathbb F_q[T]\), degrees \(d,e\), \(D=d+e,\ \lambda\ne0\),
and **any** \(J:\mathbb F_q\to\mathbb F_q\), set
\[
 A_{(x,t),(a,b)}=1_{t=J(x)+aF(x)+bG(x)+\lambda ab}.
\]
Write \(\kappa\) for the largest rational joint fibre size of \((F,G)\),
at most \(\min(d,e)\). Then
\[
       \boxed{\ \|A-q^{-1}\mathbf1\mathbf1^*\|_{2\to2}
                  \le\sqrt{\kappa+6D+3}\,\sqrt q\ }.               \tag{1}
\]
In particular the same coefficient times \(\sqrt{|P||\Omega|}\)
bounds the incidence error, counting parameter multiplicities. This replaces
the \(q^{5/8}\) exponent in the cited general-degree theorem by \(q^{1/2}\);
the cited quadratic case already had square-root size. No symmetry,
separability of F,G or large characteristic is needed. If the constant exceeds
the trivial scale the assertion still holds.

## 1. The Kloosterman block

Use any nontrivial additive character \(\psi\) of the field, fix \(c\ne0\),
and let \(H(x,z)=(F(x)-F(z))(G(x)-G(z))\). Define, including the zero fibre,
\[
 K(x,z)=\sum_{s\ne0}\psi(s+cH(x,z)/s).
\]
The main step is
\[
                         \|K\|\le 3(1+2D)q.                      \tag{2}
\]
For each z the polynomial \(R_z(x)=cH(x,z)\) has degree D with constant
nonzero leading coefficient. Its zeros include \(x=z\). Work over an algebraic
closure with coefficients of auxiliary characteristic \(\ell\ne p\).
On the full parameter line use the ordinary sheaf
\[
 \mathcal B= R\pi_!\mathcal L_{\psi(s+u/s)}[1],
 \qquad \pi:\mathbf G_m\times\mathbb A^1\to\mathbb A^1_u .
\]
Indeed each fibre has compact cohomology only in degree 1: no compact sections,
and top coinvariants vanish because the pole at infinity has order one. This
also proves the assertion at zero, where the trace is \(1=-K(x,z)\) if \(H=0\).
On \(\mathbf G_m\) this is the classical rank-two Kloosterman sheaf, by
the defining multiplication pushforward and \(s'=u/s\).
By [Katz, *Gauss sums, Kloosterman sums, and monodromy groups*, Thm 7.4.3](https://web.math.princeton.edu/~nmk/Katz-GKM.pdf#page=58)
and [Thm 11.1](https://web.math.princeton.edu/~nmk/Katz-GKM.pdf#page=93)
its tame monodromy at zero is one nontrivial unipotent Jordan block and
its geometric monodromy is the connected group \(\mathrm{Sp}_2=\mathrm{SL}_2\).

The pullback by \(R_z\) is geometrically irreducible at the generic point.
For a separable map delete branch values and zero: the connected finite étale
cover gives a finite-index subgroup of the geometric fundamental group, still
Zariski dense in the connected monodromy group. For an inseparable polynomial
first factor off \(x\mapsto x^{p^a}\), a universal homeomorphism inducing an
equivalence on étale sites; the remaining polynomial is separable. The same
conclusion follows. Alternatively the image of the absolute Galois group of
any finite function-field extension has index at most its separable degree.
At every zero of multiplicity m the unipotent action becomes
\((1+N)^m=1+mN\ne1\), including \(p\mid m\) since the **coefficient**
field has characteristic zero. This is the tame pullback calculation on
prime-to-p roots of a uniformizer: units admit all such roots in the strict
henselization. Thus the generic representation is ramified at z. A fixed
generic local system on the line has only finitely many ramified points;
it can occur for only finitely many z. This is precisely the variation in
[R93c §1](incidence.md). The other orientation is identical, since H is
symmetric and the scalar sums are real by \(s\mapsto-s\). The separable
part of the argument also appears in [Zhi, Lemma 3.2](https://arxiv.org/pdf/2610.03819v1#page=9).

Apply the qualitative transformation of R93c §1 with this ordinary pulled-back
kernel. Start and finish at \(x_0=x_N\), \(N=2k\). Each step contributes one
shift from the transformation and one from \(\mathcal B\). Compact-support
Fubini identifies the resulting stalk with
\[
 R\Gamma_c\left(\mathbb A^{N-1}\times\mathbf G_m^N,\mathcal L_{\psi(W)}\right)[2N],
 \quad W=\sum_{i=1}^N\left(s_i+cH(x_{i-1},x_i)/s_i\right).
\]
Hence its underlying compact cohomology vanishes in degrees \(>2N\).
The trace of the **unshifted** path complex is \((K^N)_{x_0,x_0}\);
the per-edge minus signs cancel. By Weil II each Frobenius eigenvalue has
absolute value at most \(q^N\). Use this bound on the whole path, before
stratifying for total Betti numbers; we do not require the same vanishing
on an arbitrary stratum.

## 2. Quantitative cost with one new axis per edge

Choose any r of the \(N-1\) internal x-coordinates to be nonzero; set the rest to
zero. In \(n=N+r\) torus variables, the Newton polytope \(\Delta_\infty(W)\)
has full dimension: all \(s_i\) occur; for each remaining x, a neighboring edge
has monomial \(x^D/s_i\) with nonzero coefficient even if the other endpoint
is fixed. The variables \(s_i\) are distinct, so these terms cannot cancel.

Take S the simplex with vertices 0, the **negative** s-unit vectors and
the positive x-unit vectors. Both \(2S\) and the Newton polytope lie in R,
the convex hull of 0, the positive s-unit vectors, minus twice each s-unit
vector, and \(2D\) times each x-unit vector. Indeed \(s_i^{-1}\) consumes
one half of the intercept and the total degree at most D consumes at most
the other half. Splitting by the s-orthants gives \(n!\operatorname{vol}R
=3^N(2D)^r\). By [Wan–Zhang 1.3.5–6](https://arxiv.org/pdf/2501.12623v1#page=7)
and mixed-volume monotonicity, each term
\(2^{j-1}\Delta^{n-j}S^j\), \(1\le j\le n\), costs at most
\(\frac12 n!\operatorname{vol}R\); the initial term costs at most the
same volume without the half. This theorem does not require nondegenerate
faces. Summing strata by excision bounds total Betti by
\[
 (1+N)3^N(1+2D)^{N-1}.
\]
Since K is real symmetric, \(\|K\|^N\le\operatorname{tr}(K^N)\) for even N;
bound the trace by q times the diagonal bound from §§1–2. Taking N-th roots
at fixed q and sending N to infinity gives (2).

## 3. Substitution into the actual Gram matrix and expansion

Here is the normalization in [Zhi (14)–(19)](https://arxiv.org/pdf/2610.03819v1#page=12).
Fourier transforming the t-coordinate kills the zero block after centering.
The remaining matrix is \(q^{-1/2}S\) with
\(S_{(\xi,x),(a,b)}=\psi(-\xi(J(x)+aF(x)+bG(x)+\lambda ab))\),
\(\xi\ne0\). On equal frequencies \(SS^*\) has diagonal blocks unitarily
conjugate to \(q^2 1_{(F(x),G(x))=(F(z),G(z))}\), of norm at most
\(\kappa q^2\). On unequal frequencies, the complete sum in a,b eliminates
one variable. Conjugating off
\(\psi(-\xi(J(x)-F(x)G(x)/\lambda))\) and writing
\(\alpha=\xi^{-1},\beta=\eta^{-1}\) gives
\[
                    q\psi\left(\frac{-H(x,z)}{\lambda(\alpha-\beta)}\right).
\]
The unequal-frequency part divided by q is a compression of the same kernel
on all \(\alpha,\beta\), with zero on equal indices. Fourier transformation in
\(\alpha-\beta\) gives the blocks
\[
      \sum_{h\ne0}\psi(-\tau h-H(x,z)/(\lambda h)).
\]
When \(\tau\ne0\) this is exactly K with \(s=-\tau h,\ c=\tau/\lambda\).
At zero it is \(q1_{H=0}-1\) of norm at most \((D+1)q\) by row
and column counts. Assembling and dividing the Gram norm by q proves (1).
The finite-fibre pullback in Zhi §2 also applies independently to (1).

For nonempty \(X,Y,Z\subseteq\mathbb F_q\) take the rows X times the missing
values B of \(J(x)+yF(x)+zG(x)+\lambda yz\), and columns \(Y\times Z\).
Their incidence count vanishes, so
\[
            |B|\le(\kappa+6D+3)\frac{q^3}{|X||Y||Z|}.
\]
No individual size thresholds are used. The balanced scale is already
available by the argument in Zhi Remark 1.8; the specific comparison is with
the uniform arbitrary-set incidence bound and its unbalanced consequence.

**Limits.** (1) does not turn an arbitrary integer prime-indicator mask into a
finite-field Kloosterman kernel. We do not add its savings to the Arala–Chow
incidence bound or to the genuine twin-prime remainder. See kl_check.py for
exact finite tests of the two Fourier identities and grouped path sums.
