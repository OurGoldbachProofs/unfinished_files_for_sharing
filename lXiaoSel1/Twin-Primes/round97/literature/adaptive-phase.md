# R97-L47 · A frequency selected by the unmarked primes: a larger absolute obstruction for A

**Scope.** This is a paper consequence of [L46](layer-phase.md)
(in particular its §2 transfer using [Hughes v1, Theorem 12, second
display and Theorem 36](https://arxiv.org/html/2612.15815v1#S10)),
not a reproof of the preprint. We work with the same true
\(P(n+h)\), each \(h=\pm2\) separately, \(H=\mathfrak S_2 X/L^2\),
\([F]=H^{-1}\sum_{X<n\le2X}P(n+h)F(n)\), \(L=\log X,\ell=\log L\).
Here \(A(n)=\sum_{d\mid n,d<\sqrt n}\mu(d)\) and
\(A_\pm=(|A|\pm A)/2\). The proof concerns **both** absolute signs on
the *same* odd orders; it is not a lower bound for the signed sum or a
saving on R97y's smooth M.

## 1. Statement

Use the parameters of L46:
\[
 0<\alpha<\theta<\min(\beta,1/2),\quad\beta<1,\quad
 U=L^\alpha,\ T_0=L^\theta,\ T=L^\beta,\quad
 Y=e^U,\ Z_0=e^{T_0},\ Z=e^T,\quad R=T/U,\ S=L/(2T).
\]
Write \(v=\log(\sqrt n/P^+(n)),\ u=v/T,\ y_p=\log p/T,\ x_p=R y_p\),
\(d_0=\log(T_0/U),\ K=\lfloor\log(T/T_0)-4\log\ell\rfloor,\ b=\log S\).
For a fixed real \(s>3\) put
\[
 g(x)=|1-e^{-ix}|,\quad C_s=\int_0^{2\pi}g(x)^s\frac{dx}{2\pi},
 \quad\mu_s=(\log C_s)',\quad I_s=s\mu_s-\log C_s .
\]
Fix \(\sigma>0\) with \(\sigma I_s<1\) and let \(a=4/\pi\).
Let \(J\) be any open subinterval of \((0,1)\), \(J_*\) a fixed
nonempty subinterval compactly inside J. For each X impose the following
cell \(\mathcal C\):

* n squarefree with \(P^-(n)>Y,\ u\in J\);
* exactly \(j_0=a d_0+O(\sqrt\ell)\) primes in \((Y,Z_0]\);
* exactly \(j=\sigma K+O(\sqrt\ell)\) primes with
  \(\log x_p\in(d_0,d_0+K]\); call these the high list;
* one macro prime with \(y_*\in J_*\); no other primes through Z;
* exactly \(k+1\) primes above Z, \(k=b+O(\sqrt\ell)\).
  Require \(j_0+j+k+1\) even, so \(\Omega(n)=j_0+j+k+2\) is odd.

All the constraints are compatible for large X. For any fixed window
constants, uniformly on these orders, we claim
\[
 \boxed{\quad [1_{\mathcal C}A_\pm]\ \ge\
  L^{(a-1)(\theta-\alpha)+
        \sigma(1+\mu_s-\log\sigma)(\beta-\theta)-(\beta-\theta)-o(1)}.\quad}       \tag{1}
\]
In particular there are fixed choices giving **each sign**
\(\gg L^{.8112}\) on each such order triple. This improves the exponent
available by using the same deterministic frequency on both bands. In
contrast, for every fixed smooth W supported in J and constant on a
neighborhood of \(\overline J_*\), we have
\[
                 [1_{\mathcal C}A W(u)]\ll_{W,N}L^{-N}
                 \qquad(N>0).                                         \tag{2}
\]
All conclusions hold separately for h, without requiring joint distribution
in the two directions.

## 2. A high-list maximum with entropy charged only up to the last resonance

Let \(x_i\) be independent with \(\log x_i\) uniform on
\((d_0,d_0+K]\), \(1\le i\le j\). For any sufficiently small fixed
\(\varepsilon>0\), with probability \(1-o(1)\) there is \(1\le t\le2\)
such that
\[
 \prod_i g(t x_i)\ge e^{j(\mu_s-\varepsilon)},\qquad
 \min_i g(t x_i)\ge 1/\ell .                                           \tag{3}
\]
Here is a proof, including the treatment of near-rational frequency ratios.

First reveal only the bins \(h_i=\lceil \log x_i-d_0\rceil-1\),
\(0\le h_i<K\). With probability \(1-o(1)\), simultaneously for all
\(0\le l\le K\),
\[
       N_l=\#\{i:h_i<l\}\le(\sigma+\varepsilon)l+\varepsilon d_0 .
\]
Indeed the means are \(jl/K\), and the additive slack at least
\(\varepsilon d_0\) allows a binomial exponential bound and a union
bound. Fix such bins. All remaining conditional coordinates are independent
on log intervals of length 1. Put \(F=g^s/C_s\), \(I=I_s\).
Its uniform circle mean is 1, and the mean of \(F\log F\) is I.
On bin h and at any \(1\le t\le2\), integration against \(dx/x\)
of \(F(tx)\), \(F(tx)\log F(tx)\), or \(F(tx)(\log F(tx))^2\)
gives the corresponding circle mean plus \(O_s(e^{-d_0-h})\);
integrate the bounded periodic primitive after removing the mean.
Values at zeros in these weighted moments are zero.

For fixed t tilt the independent distributions by \(F(tx_i)\),
normalizing each coordinate. The product of the normalizers is \(1+o(1)\)
uniformly. Under this tilt, the variables \(\log F(tx_i)\) have uniformly
bounded variances and means \(I+O_s(e^{-d_0-h_i})\).
Thus with probability \(1-o(1)\) we have (3), as well as
\[
          \sum_{h_i<l}\log F(tx_i)\le I N_l+\varepsilon d_0
                          \quad(0\le l\le K).                         \tag{4}
\]
For (3) use \(\log g=(\log F+\log C_s)/s\), Chebyshev, and the
bound \(O_s(\ell^{-s})\) for the tilted mass of \(g<1/\ell\)
per coordinate. For (4) apply the maximal variance inequality to the
centered independent variables ordered by bins; \(j/d_0^2=o(1)\).
Let \(Z_t\) be the product of the F's set to zero unless (3),(4)
both hold, and \(Z_*=\int_1^2 Z_t\,dt\). Under the **original**
conditional distribution \({\bf E}Z_*=1+o(1)\).

Choose \(0<\eta<(\theta-\alpha)/4\). For \(t,t'\in[1,2]\)
let l be the first index in \(0,\ldots,K-1\) at which
\[
  |mt+nt'|\ge L^\eta e^{-d_0-l}\qquad
   (|m|,|n|\le \ell^2,\ (m,n)\in\mathbb Z^2\setminus\{(0,0)\}),
\]
putting \(l=K\) if no such index exists. For \(h_i\ge l\) the
conditional mean of \(F(tx_i)F(t'x_i)\) is \(1+o(1/\ell)\)
uniformly. Indeed F is \(C^3\), so the Fourier tail beyond
\(\ell^2\) costs \(O_s(\ell^{-4})\) in absolute norm, and every
remaining mixed nonconstant phase costs \(O(L^{-\eta})\) by one
integration by parts. For \(h_i<l\), keep only the t factors in the
expectation and bound the t' product on those bins by (4). This gives
\[
       {\bf E}(Z_t Z_{t'})\le(1+o(1))
                \exp\{I N_l+\varepsilon d_0\}
\]
for \(l\ge1\), and \(1+o(1)\) for \(l=0\).
For \(l\ge1\) the area of the pairs in question is at most
\(O(\ell^4 L^\eta e^{-d_0-l})\) by failure at \(l-1\).
Their total contribution is
\[
 \ll \ell^4 L^\eta e^{-[1-(1+I)\varepsilon]d_0}
     \sum_{l\ge1}\exp\{-[1-(\sigma+\varepsilon)I]l\}=o(1).
\]
Choose \(\varepsilon\) small enough for both strict inequalities.
Consequently \({\bf E}Z_*^2\le1+o(1)\); Cauchy proves (3).
All estimates are uniform in the good bins. This argument does not
assert independence of a grid of frequencies.

For the transfer choose t by the following **finite** rule instead.
Round all high \(x_i\) down to mesh \(L^{-5}\). On the same mesh
of \([1,2]\) choose the first t giving the bounds (3) on the rounded
list with \(\varepsilon\) replaced by \(2\varepsilon\) and \(1/\ell\)
by \(1/(2\ell)\). Include both endpoints. If there is none declare
failure. Since \(x_i\le R<L\) and g is Lipschitz, (3) implies success
of this rule for large X. On success the actual values satisfy
\[
      |B_t|=\prod_i g(tx_i)\ge e^{j(\mu_s-3\varepsilon)},\qquad
      \min_i g(tx_i)\ge1/(3\ell),\quad
      B_t=\prod_i (1-e^{-it x_i}).                                   \tag{5}
\]
Use the rounded product \(\widetilde B_t\) for selecting its unit phase:
\(B_t\overline{\widetilde B_t}/|\widetilde B_t|
=(1+o(1))|B_t|\), with uniform complex error.

## 3. The actual test and its transfer

Take \(0\le W\le1\) smooth supported in J, identically one on a
neighborhood of \(\overline J_*\). Use the multiplier, zero on failure,
\[
       \Xi=i\,e^{itR y_*}\frac{\overline{\widetilde B_t}}{|\widetilde B_t|}
           e^{-itR u}\prod_{p\ {\rm low}}\chi_0(tx_p),\qquad
       \chi_0(w)=\frac{\overline{1-e^{-iw}}}{g(w)}
\]
with value i at a removable choice of phase when \(g=0\).
Here low means \(Y<p\le Z_0\). The list used to determine t is
**disjoint** from every Hughes mark.

In (5) of [L46](layer-phase.md) use the phase \(\Xi\) in place
of \(e^{-irRu}\prod\chi_0(R y_i)^r\). The middle measure is now
\[
 d\mu=\frac{dy_*}{y_*}
 \frac1{j_0!}\prod_{\rm low}\frac{dy_i}{y_i}
 \frac1{j!}\prod_{\rm high}\frac{dy_i}{y_i},
\]
with ranges as in §1 and with \(y_*\) also included in the argument
of \(J_k\) and in the subset sum \(D_{\mathbf y}(u)\).
The error is still \(O_N(L^{-N})\). To check this explicitly:

* The marked prime d on the rim is unique by \(k\ge3\), and
  \(A=-2D_{\mathbf y}(u)\) by L46 (4). The same small occupation
  error \(L^{O(1)}O(1)^{j_0}/j_0!\) applies with the extra prime.
* Split into \(O(L^5)\) possible t's **before** invoking Hughes, and
  increase the requested saving by a fixed power before fixing the
  number of marks. With t fixed, the test of its selection, the rounded
  phase and the macro phase are all external on the unmarked integer.
  A marked prime sees only \(\chi_0(tx_p)\) times the common
  archimedean twists of L46 §2. The dyad, cutoff and squarefree
  corrections have the same bounds there.
* For the model use [L31 §3](occupied.md). All high-list boxes
  on the \(L^{-5}\) grid have a constant selection and rounded phase.
  Only polynomially many **individual** additional coordinate planes
  need to be covered, since there are \(O(R L^5)\) high cutpoints
  per coordinate. The low phases have polynomially many jumps as well.
  Use the finer unscaled log grid of L31, discarding boxes touching
  any of these planes at arbitrary log precision. BV on a last large
  prime and PNT on the others give uniform errors relative to each
  full box volume, so their sum is governed by the same factorial
  volume bound, not a count of all possible high lists.
  The same transfer applies without \(\Xi\).

In particular no adaptive weight is assumed on the marked primes.
Both uses first fix \(s,\sigma,\varepsilon\) and the exponents, then
let X tend to infinity.

## 4. Which jumps survive

Fix a high list on which the rule succeeds, and fix \(y_*\).
The total y mass of all low and high coordinates is
\(O(\ell T_0/T+j\ell^{-4})=o(1)\). Thus every subset not containing
the macro label lands in the open region where W is zero, and every
one containing it lands on the plateau \(W=1\). This extra coordinate
is essential: a test supported away from 0 would otherwise see none
of these jumps.

For clarity, at the outer integration variable \(X<N\le2X\) let
\[
  \mathcal J=S^{-1}b^k/k!,\qquad
  D_N(u)=\frac{L}{\frac12\log N-Tu}
     J_k\!\left(S+u+\frac{\log(N/X)}{2T}-\sum_i y_i\right).
\]
Here the sum includes the macro. By L46 (6) every fixed derivative
of order l is \(O_l(\mathcal J S^{-l})\) on \([0,1]\).
Moreover the main constant in the joint Taylor expansion in u and
\(\sum_i y_i\) is \(2 J_k(S)(1+o(1))\), and every coefficient of
positive total degree l is \(O_l(\mathcal J S^{-l})\). The remainder
after degrees \(<l_0\) is \(O_{l_0}(\mathcal J S^{-l_0})\) since
\(\sum_i y_i=O(1)\); likewise for differentiated expansions.
We use these expansions at fixed but sufficiently large order only.

Inside each subset integral, integrate \(W(u)D_N(u)e^{-itRu}\)
from its jump \(y_I\) to infinity on the support of W.
The boundary terms are the successive derivatives of \(WD_N\)
evaluated at \(y_I\) times \(e^{-itR y_I}/(itR)^{l+1}\).
The remainder after any desired fixed number of integrations is
bounded by the corresponding inverse power of R times \(O(\mathcal J)\).
The Taylor and integration remainders summed absolutely over subsets
and integrated over all labels are negligible to arbitrary fixed log
accuracy on choosing the orders large: \(2^{j+j_0}\) and the harmonic
volumes after factorials cost fixed log powers, \(1-\beta>0\),
\(\beta-\alpha>0\).

For the surviving boundary terms \(I\ni *\) we have the **extra minus**
from inclusion of the macro coordinate. In the constant term the
subset sum on the high list gives exactly \(B_t\), and the low
product integrated with its phases is
\[
      \frac{M(t)^{j_0}}{j_0!},\qquad
      M(t)=\int_1^{e^{d_0}} g(tx)\frac{dx}{x}
                 =a d_0+O(1)
\]
uniformly for \(1\le t\le2\). In particular \(M(t)^{j_0}\asymp
(a d_0)^{j_0}\). Higher Taylor terms do not spoil this product estimate:
a monomial in \(y_I,\sum y_i\) of total degree l selects at most l
indices, with \(O_l((1+j+j_0)^l)\) choices. At a selected high index
the two choices cost at most \(2\cdot3\ell\) relative to its factor by
(5). At a selected low index the absolute integral costs at most
\(2d_0\) instead of \(M(t)\). The remaining coordinates retain their
exact factors. Thus each nonconstant Taylor order costs at most
\(O_l((1+\ell)^{2l} S^{-l})=o(1)\) relative; derivatives of positive
order in the integration by parts have the further inverse R factors.

Since \(L/\log(N+h)=1+o(1)\), after the exterior \(-2\), the macro
minus and the i in \(\Xi\), the real part of the constant contribution
per high configuration and macro coordinate is
\[
    (4+o(1))\frac{J_k(S)}{tR}\,|B_t|\,\frac{M(t)^{j_0}}{j_0!}.
\]
The sign is positive. Integrate with \(dy_*/y_*\), and with the
successful high-list volume \((1-o(1))K^j/j!\) by §2. This gives
\[
 \Re[1_{\mathcal C}A W\Xi]\gg
    \frac{1}{RS}\frac{b^k}{k!}\frac{(a d_0)^{j_0}}{j_0!}
                       \frac{K^j}{j!}\exp((\mu_s-3\varepsilon)j).     \tag{6}
\]
For (2) there is no oscillatory weight. Replace \(D_N\) by its Taylor
polynomial to any fixed degree. Each primitive of \(W D_N\) from a
jump to the upper end is constant near the low jumps and polynomial
of bounded degree on the plateau. The alternating sums over the
\(j+j_0\) small coordinates vanish identically in each case, since
that count exceeds the degree. Coefficients depending on the total
\(\sum y_i\) are common to all subsets. The same remainder estimate
proves (2).

By \(|\Xi|\le1\) and (2), each unweighted sign on the cell dominates
half of (6) up to negligible errors. Stirling and then
\(\varepsilon\downarrow0\) give (1); the cell does not depend on
\(\varepsilon\). For an explicit strict exponent take
\(s=5,\ \sigma=1.5891\).
The beta integral gives \(C_s=\Gamma(1+s)/\Gamma(1+s/2)^2\);
\(C_5=512/(15\pi)\), \(\mu_5=2\log2-47/60\).
Then \(\sigma I_5<.99996\) and
\(\sigma(1+\mu_5-\log\sigma)-1>.811245\).
Take for instance
\((\alpha,\theta,\beta)=(.00001,.00002,.99999)\).
The resulting exponent in (1) is strictly above .8112.
The small exponents indicate the order of limits, not a practical
finite-X rate. See adaptive-phase97.py for directed constant checks
and finite sign tests.

**Limit of this use.** The test selects a frequency from the actually
available high labels. It forces both signs of a sharp divisor sum.
Nothing bounds the signed remainder after replacing it by a smooth
square or summing over unrelated shapes. It would be incorrect to
charge (6) to the original M budget as a credit.
