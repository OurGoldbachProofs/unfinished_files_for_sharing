# R47 · Transferring the thin-band moment into the shifted-prime estimate

**Status.** Paper extension, not an application of the printed theorem as
stated. In particular this is **not** a claim about the scope of an accompanying
Lean proof. The external reference throughout is
[Hughes, arXiv:2612.15815v1](https://arxiv.org/html/2612.15815v1);
line numbers below denote that version's text extraction, with section,
lemma and formula numbers as the primary locators. We use the modified
compressed operator bound in the [companion sparse-operator note](../lead/sparse-operator.md), not the printed
Theorem 24 for a different band mass.

## 1. Parameters and assertion

Use the notation of [Hughes §2, (2.1)–(2.2)](https://arxiv.org/html/2612.15815v1#S2)
(lines 196–222). Let \(K>10000\) be a fixed integer, \(x\) large,
\(L=\log x,\ \nu=\pm2,\ \mathfrak a=1\). Fix
\[
 c=2,\quad \vartheta=.10,\quad\kappa=.05,\quad
 Z=\exp(L^{1-\kappa}),\quad U=x^{1/5},\quad E=x^{1/100},
 \quad Q=x^{9/20}.
\]
Here Z is Hughes's sifting parameter, **not** the center of the final
application. Select K disjoint sets of primes \(\mathcal P_i\subset
(e^{w_i},e^{2w_i}]\) where \(w_{i+1}\ge16w_i,\ 2w_K\le L^{.10}\).
Suppose \(\mathfrak f=e^{w_1}\) exceeds all fixed powers of L eventually,
\(w_1\le L^{.05}\), and
\[
             L^{-.005}\le V_i=\sum_{p\in\mathcal P_i}1/p\le1 .
\]
It suffices throughout to use the first band-start of the ambient family as the
lower cutoff \(\log\mathfrak f\), even when the first selected cell starts
higher. Let \(\mathcal A\) consist of the K-fold products of one prime
per cell, \(|\xi(p)|\le1,\ \xi(a)=\prod_{p\mid a}\xi(p)\), and let
\(|\gamma(h)|\le1\) be arbitrary. Put
\[
 A=.06K+60,\quad D_*=A+6,\quad C=2,\quad E_*=.12K+150,
 \quad A_0=K+E_*+10,\quad
 J=\lfloor L^{.32}\rfloor,\quad R=\lceil L^{.47}\rceil .
\]
Take \(w=L^{B_0}\) with \(B_0\) sufficiently large and fixed after K.
Write \(\Lambda_w(n)=\prod_{p\le w}p/(p-1)\cdot1_{P^-(n)>w}\).
Then the estimate to be used is
\[
 \sum_{\substack{a\in\mathcal A,\ h\ge1\\x<ah-\nu\le2x}}
    \xi(a)\gamma(h)(\Lambda-\Lambda_w)(ah-\nu)
                      \ll xL^{-A}.                                     \tag{1}
\]
Taking the conjugate phase in h gives the absolute-row version, as for
[the second estimate in Hughes Theorem 12](https://arxiv.org/html/2612.15815v1#S1).
No Möbius-type conclusion for general inputs is needed.

The exact moment input used below is that in the geometry of
[§§4–7](https://arxiv.org/html/2612.15815v1#S4), for the parameters
above, the register operator compressed to at most KR excited registers
has norm \(\le L^{-E_*}\) for all sufficiently large x. It is enough
instead to know the resulting bound
\(\sum_G M_R^{(G)}\ll L^{-2RE_*}\)
on the **diagonal** moments in §8 (lines 870, 909). A bound only on
one arbitrary superposition of the starting vectors would not justify
this substitution. The operator bound gives the diagonal estimate by
(5.4) separately from each starting list and by Lemma 25;
\(\sum_G\|\mathbf u_G\|^2\le1\) is unchanged since
\(\sum_{p\in\mathcal P_i}(V_i(p+1))^{-1}\le1\).

## 2. Type I terms: no new normalization is needed

Throughout this section the test \(\mathfrak F(N)=\sum_{ah=N}
\xi(a)\gamma(h)\) is **unnormalized**. One may therefore simply use the
broad ambient bands in [Hughes §3](https://arxiv.org/html/2612.15815v1#S3),
putting zero coefficients off the selected sets, when the centers are
chosen from the original geometric progression. More generally the proof
uses only \(\#\mathcal A=x^{o(1)},\ \min\mathcal A\ge\mathfrak f,\ 
\sum_{a\in\mathcal A}1/a\le1\) and the disjointness of the bands for
these estimates. For example, at a modulus \(y\le Q\), (3.1) bounds
the absolute mass on \(N\equiv\nu\bmod y\) by
\(\sum_a(O(x/(ay))+1)\ll x/y\). Lemma 21 uses the multiplicative
large sieve on the dyadic **1-bounded** a- and h-sequences; deleting
allowed terms cannot spoil the norm bounds in its proof. Thus Lemma 22
(lines 510–522) gives the same \(O(xL^{C_2}R_0^{-1/3})\) error for
\(1\le R_0\le\mathfrak f^{1/10}\), with \(C_2\) independent of K.
The symbol \(V_r(N)\) there is a sum of modulus coefficients, unrelated
to the band masses \(V_i\).

For specificity, take the shifted Λ proof of §3, (3.2) and the paragraph
following it (lines 567–605). Write \(R_Z(n)=1_{P^-(n)>Z}\); the
powers of primes at most Z discarded from Λ cost \(x^{o(1)}\) by
\(|\mathfrak F(N)|\le\tau(N)\) and \(Z=x^{o(1)}\).
On the rest the rough Vaughan identity gives \(T_1-T_2+T_3\).
Only odd n contribute, which is absorbed by restricting h to be odd.
In \(T_1,T_2\) expand the rough factor on the free cofactor by
inclusion-exclusion through \(e\le E\) on odd primes below or equal to Z.
The negligible tail can also be seen by requiring a Z-smooth part
larger than E, using Rankin with exponent \(1/\log Z\), and then
Cauchy with fixed divisor moments of n and \(n+\nu\). The largest
modulus is \(\le U^2 E<Q\). In \(T_1\) the log on the free cofactor
is \(\log(ah)-\log d+O(1/x)\); the two logs on a or h cost only
\(O(L)\) outside the 1-bounded forms. A coefficient \(\xi(a)\log a\)
need not be multiplicative here: Lemma 22 does not ask for this.

As in Lemma 23, the rough Möbius sum \(D(N)\) with weights
\(1/\varphi(d)\) has exponential decay, and the sum \(E(N)\)
with \(-\log d/\varphi(d)\) gives the Euler factor
\(\prod_{p\le Z}p/(p-1)\) up to relative \(O(L/Z)\) and an exponentially
small additive error. The terms with \(D(N)\) thus contribute negligibly
to the low modes of Lemma 22; in \(T_2\) the collision \( (d,\ell)>1\)
of rough indices costs \(O(L^{O(1)}/Z)\) inside the main coefficient.
The remaining low modes from \(E(N)\) match (3.2) with ratio
\[
  1+O\left(w^{-1}+L/Z+\sum_{\substack{p\mid N\\p>w}}1/p\right)
\]
when nonzero, apart from exponentially small errors. This follows by
separating \(w<p\le Z\) into primes dividing N and the rest; both sides
vanish for the same excluded conductors at the main-term level.
For \(R_0=L^{3A+3C_2+12}\), \(w\ge R_0^2\), the last prime sum
is even pointwise \(O(L/w)\), which is enough after summing over
\(r\le R_0\) and their primitive characters: the price is
\(O(xR_0 L^{1+o(1)}/w+xR_0 L^{1+o(1)}/Z)\). The bound
\(|V_r^{\rm mod}(N)|\ll L^{o(1)}/\varphi(r)\) used here is exactly
the one at the end of §3. The Type I remainder
\(O(xL^{C_2+1}R_0^{-1/3})\) is acceptable. This argument does not
require any amplification by \(\prod_iV_i^{-1}\) in the Type I theorem.
The lower bound on \(\mathfrak f\) permits this \(R_0\) after K is fixed.

## 3. Type II budget and the short-axis normalization

Here only \(T_3\) in §3, lines 574–583, is left. The unsmoothed
coefficients on dyadic \(m\sim M,\ k\sim N'\) are
\[
  \alpha_m=\mu(m)R_Z(m)1_{m>U},
  \quad \beta_k=R_Z(k)c_U(k),\qquad
  c_U(k)=\sum_{\substack{b\mid k\\b>U}}\Lambda(b)\le\log k .
\]
Keep \(k>U\). All nonempty dyadics satisfy \(MN'=X\asymp x\) and
\(M,N'\ge x^{1/6}\) for x large. The sharper amplitude bound
\(|\beta_k|\le L^2\) is crucial. The large divisor cutoff in lines
563–566 of the *first* half of the argument is not used. The product
restriction \(x<mk\le2x\) can be imposed by the elementary truncated
Perron formula at height x, with endpoints placed at half-integers.
For products \(mk\asymp x\), the pointwise error at either endpoint H
is \(O(\min(1,1/|mk-H|))\); the total cost is \(x^{o(1)}\) by the
divisor bound on both \(mk\) and \(mk+\nu\). The difference kernel
has \(L^1\) norm \(O(L)\), with factors \(m^{iv},k^{iv}\),
\(|v|\le x\). Thus it suffices to prove the bilinear bound
\(O(xL^{-D_*})\) on each twisted rectangle, uniformly. There are
\(O(L^2)\) pairs of dyadics. The twisted \(\alpha\) is admissible in
[Hughes §8, Theorem 28](https://arxiv.org/html/2612.15815v1#S8)
with the smooth part restricted to 1.

In lines 810–813 of §8 put \(V=\prod_iV_i\). For the part \(T_Y\)
with smooth cutoff \(\psi_0(a/Y)\), use the normalized quadratic sum
\(Q_Y^\xi\) of that proof, with the factor **\(V^{-2}\)**.
Then
\[
  |T_Y|^2\ll (x/Y)\,V^2 Q_Y^\xi.                                   \tag{2}
\]
This follows by Cauchy in h before opening the square; the factor
\(V^2\) can harmlessly be dropped here. All uses of \(V^{-2}\le
L^{.010K}\) on the collision, zero-determinant or omitted-list errors
below are paid by a negative fixed power of \(\mathfrak f\), not by
\(E_*\). The main target is
\[
      Q_Y^\xi\ll XY L^{-2D_*-5}.                                    \tag{3}
\]
There are \(O(L)\) choices of Y, and (2)–(3) suffice.

### 3.1. Real-root comparison, with J and R reset

We detail the size checks for [§8, requirements (U1)–(U5)](https://arxiv.org/html/2612.15815v1#S8)
and Lemmas 31–32 (lines 760–780, 828–908). The proofs of the CRT
and determinant identities of Lemma 31 are unchanged. In (U1) use
the new mass hypothesis in place of \(V_i\asymp1\); the probabilities
in (U4) still have total 1, or at most 1 for \(\nu_i\).
The spacing (U5) is unchanged. We have
\[
 \log Y\ll_K L^{.10},\quad \log d_0\ll_K JL^{.10}\ll_K L^{.42},
 \qquad \log(d_0Y)/R=O_K(L^{-.05}),\qquad J\log L=o(R).
\]
Thus (U2) holds. For a length \(2R\) path the product S of **distinct**
primes encountered has
\(\log S=O_K((J+1+2R)L^{.10})=O_K(L^{.57})\).
The logarithm of the total absolute path mass, including the
normalization and allowing even \(O_K(J+1)\) prime choices at
each step, is
\[
 O_K\!\left(R\log(Rd_0Y)+R(J+1)L^{.10}
      +R(J+1)\log L+(J+R)\max_i|\log V_i|\right)=o(L).
\]
The largest power in the first two terms is .89. This last display
follows by counting \(O((Rd_0Y)^2)\) candidate positions at each
step, all lists, and the weights in (4.4) and \(C_*^2\) absolutely.
The extra log-mass terms are only \(O_K((J+R)\log L)\).
In particular (U3) holds with the new parameters.

For good-state exclusions (8.5) the factors \((J+1)^K\) are absorbed by
\(\mathfrak f^{1/30}\). For the second test the sum of all preceding
log-prime bounds through \(i_*-1\) is \(\le2w_{i_*}/15\); adding
\(K\log(J+1)\) gives \(\le w_{i_*}/6\) for large x. The exceptional
mass in the proof of (8.5) is estimated in the normalized harmonic
law, whose total is 1. Thus the same Markov estimate applies. The
number and size of boundary multipliers used to pass from the real
root to the arithmetic trace in Lemma 32 are still \(\exp(o(L))\):
the tests range over at most \(\exp(O_K(L^{.42}))\) combinations and a
fixed path has \(O(R)\) positions. Lemma 35 applies because
\(S=x^{o(1)}\) and both rectangular lengths in (8.9) are
\(\ge x^{1/6}\). The summation over residue classes costs at most
\(S^2\) classes, the boundary partition still gives
\(x^{-1/3600+o(1)}\) relative error per path, and the absolute
path mass above preserves \(x^{-1/4000}\). For the rejected endpoints
in (8.7) the real-root sum over \(G\) has mass \(\le1\),
the omissions form an average, and the new labels have total
\(\prod_i\sum\nu_i(p)\le1\). Thus (8.6)–(8.7) remain valid with
these constants.

### 3.2. Restoring the arithmetic quadratic sum

Apply the companion compressed norm bound at each real root as in §1.
Since \(R\log L=o(L)\), (8.6) gives (8.10) with the prescribed \(E_*\).
The endpoint norm (8.4) is unchanged because
\[
 C_*^2=\prod_i (J+1)!\,V_i^{-(J+1)},\qquad
 C_*^2\sum_G\frac1{\prod G}\le1 .
\]
For a slope interval in lines 912–920 there are at most
\(O(d_0Y)L^{O_K(J)}\) states. Its \(1/(2R)\)-th power is bounded by
the size checks above. The factors \(C_*^2\) in the trace are already
included in (8.10); even their \(1/(2R)\)-th powers are bounded here.
Hence the same localized Hölder estimate (8.11) gives
\(O(d_0YXL^{2C-E_*})\) before summation over \(d_0\). Removing
goodness costs the (8.7) error times \(L^{2C}\), as in (8.12).

The passage from (8.12) to (8.1) at lines 926–932 uses the exact equality
\[
 C_*^2\prod_i(V_i(J+1))^{-1}=\prod_i J!\,V_i^{-(J+2)} .
\]
After division by \(d_0\) the J common primes in each band are *ordered*
draws of mass \(1/(pV_i)\), leaving precisely \(V^{-2}\) on the two
active products. The probability the shared draws collide or meet a
specified active prime is
\(O_K((J+1)^2 L^{.005}/\mathfrak f)\) by a union bound. The excluded
pairs \((a,b)>1\), the \(t=0\) comparison and the replacement of this
probability by zero on the collision event can each use the full
loss \(L^{.010K}\) on the old absolute estimates (lines 814–825,
861–863 and 928). They, and the discarded endpoints, are bounded by
\[
 XY L^{O_K(1)+3A_0+2C}\big(\mathfrak f^{-1/3}+x^{-1/4000}\big).
\]
Here the \(O_K(1)\) can depend on the fixed band-loss bound but is
independent of x. Arbitrary fixed powers are harmless in this display.
The unimodular randomization in line 826 and the unitary placement of
the coefficients in (8.3) use no lower bound on V. Thus we obtain
\[
 |Q_Y^\xi-Q_Y^{\xi,\mathrm{maj}}|\ll XY L^{2C+1-E_*}
                            \ll XY L^{-2D_*-5}.
\]
The first extra power of L pays for the number of dyadic \(d_0\);
there is **no** residual factor \(L^{.010K}\) on this leading term.

### 3.3. Major arcs

Use lines 933–964 of [§8, (8.13)–(8.15)](https://arxiv.org/html/2612.15815v1#S8).
Here all four multiplicative variables are Z-rough, so in that proof
\(s_0=s'_0=1\). The major denominators \(\ll_\nu L^{A_0}\) are below
\(\mathfrak f\) and arcs disjoint. The normalized short polynomial
has \(|B_\lambda(t)|\ll1\) by the harmonic normalization. On extracting
one prime band by Mellin inversion as in lines 957–959 its extra price
is **only** \(V_1^{-1}\le L^{.005}\), not \(V^{-1}\).
The remaining harmonic polynomial is bounded by 1. The extraction
and dyadic splitting cost \(O(L^{2A_0+1+.005})\) in norm, so increase the
required exponent in (8.15) for the extracted polynomial by
\(2A_0+3\). This does not change K or \(E_*\).
Indeed [§9, Lemma 34](https://arxiv.org/html/2612.15815v1#S9)
(lines 977–984) permits arbitrary prime subsets and bounded
coefficients; its fixed lower bound on \(C_\flat\) is met since
\(\log\mathfrak f/\log L\to\infty\). The small-value part follows
from (8.14). In the large-value part
[Lemma 30](https://arxiv.org/html/2612.15815v1#S8) gives arbitrary
log savings on \(\alpha_m=\mu(m)R_Z(m)m^{iv}\) at the requisite
frequencies \(\ll x^3\), while Lemma 34 pays the \(\beta\) mean square.
Thus (8.15) holds to any fixed prescribed precision. This pays the
Fourier cutoffs, character expansions and all arcs in (8.13), proving
(3) also for the major term.

This proves the required Type II estimate. The two dyadic costs and
Perron loss in §3 fit inside \(D_*-A=6\), so (1) follows. No large
exponent here has been fed back into K: after K the operator precision
is fixed, the Type I parameters and major-arc thresholds may grow, and
the minimum prime eventually dominates every log power.

## 4. Application window and optional sparse gain

For the application take \(n=14K\) cells centered at
\(Y_i=\exp(16^{i-1}(\log X)^{.0005})\), each of relative width
\(\Delta\asymp_n(\log X)^{-.004}\) in a prescribed fixed reduced
residue class. Here \(x\) is comparable to the product scale
\(X^{1+\delta}\prod_iY_i\), with \(\delta\) fixed. The fixed constants
\(16^{n-1}\) and W do not affect exponents. Each harmonic mass is
\(\asymp_{n,W}L^{-.0045}\) by prime counting at relative width a fixed
inverse power of \(\log Y_i\), so the claimed lower bound holds.
The band and spacing requirements hold for any chosen K of the n.
If a lower endpoint equals a prime use the interval open at that
endpoint. With additional large and auxiliary prime cells of the same
relative width the total tuple count divided by the product scale is
\(\gg_{n,W,\delta}L^{-2-.008-.0045n}\).

**Important extra factor in this application.** At \(n=14K\) the preceding
density alone has exponent \(.063K+2.008\), not \(.056K+2.008\).
Retain \(V\) in (2): the Type II part of (1) then has the stronger
bound \(O(VxL^{-A})\), and the independent Type I precision may be
increased to \(A+.005K+2\) by increasing \(B_0\) alone. Hence
\(O(VxL^{-A})\) holds for (1) itself; now
\(V\ll_{n,W}L^{-.0045K}\) and \(.0645K+60>.063K+2.008\).
This avoids any restriction on the upper size of the fixed K.
Alternatively use \(13K\) in place of \(14K\) in this application.

For later use: if the supporting h in each nonempty Y block number at
most \(O(H_*x/Y)\), \(0<H_*\le1\), (2) saves one additional
\(H_*^{1/2}\) in the Type II answer. For example, if h must be divisible
by a product with one prime from each unused cell, their reciprocal
masses multiply to an admissible \(H_*\) by the union bound on multiples.
One can again raise the Type I precision externally for a fixed
logarithmic gain. This is a support gain, not a replacement for proving
the thin-band moment.
