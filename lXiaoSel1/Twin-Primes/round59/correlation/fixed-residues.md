# R59 · The fourth residue and a profile for each fixed higher modulus

Keep the notation of [R58 cyclic](../../round58/lead/cyclic.md), in particular \(D_d\) is joint TV for the two visible records B,T and the hidden count J modulo d against \(M\otimes\mathrm{Unif}_d\). We continue to assume \(\sigma=\sum_{l\in S}1/l\to\infty\). A signed-measure norm below is absolute mass, not half that mass.

## 1. Modulo four: a lower obstruction with an extra factor \(\sigma\)

For **any deterministic set** S of hidden primes in \((U,Z]\), even when the intervals condition of R57 is dropped, and for **any** exterior comparison M independent of the uniform residue,
\[
                  D_4\ \ge\ \big(2/\pi-o(1)\big)\sigma e^{-\sigma}.  \tag{1}
\]
This part uses only classical prime estimates. It does not claim a matching upper constant. The disappearance of all hidden factors is not the only contribution at the exponential scale \(e^{-\sigma}\).

Write \(C=C(p-h),\ D=\log C\), and
\[
                    R(u)=\sum_{l\in S}l^{-1-u}\quad(u\ge0).
\]
Using the interpolation proof of [R57 count-obstruction (2)](../../round57/lead/count-obstruction.md), now with the phase i and an arbitrary parameter u, gives
\[
              \mathbb E[i^J e^{-uD}]
                    =e^{-\sigma+iR(u)}+O_A(L^{-A})                   \tag{2}
\]
uniformly for all \(u\ge0\), to every fixed A. Indeed the prime-by-prime multipliers \(i l^{-u}\) have modulus at most one throughout. The interpolation factors on the real unit interval therefore have modulus at most one, and Taylor coefficients at order k on squarefree moduli are bounded by \(2^k\). The two Euler-product errors from denominator replacement and taking logarithms sum to \(O(1/U)\); repeated hidden factors cost less than any fixed inverse log power as in [R57 sharp §2](../../round57/lead/sharp.md).

For \(D\ge0\), put
\[
 \Phi(D,J)=\int_0^\infty
 \big[-\operatorname{sgn}(\sin R(u))\,\Re(i^J)
      +\operatorname{sgn}(\cos R(u))\,\Im(i^J)\big]D e^{-uD}\,du .
\]
It is zero for \(D=0\), and has absolute value at most one since for each J only one of the two coordinates of \(i^J\) is nonzero. On the \(O(1+\sigma)\) intervals of constant signs, the integral of \(D e^{-uD}\) is a difference of its exponential primitives, also valid when \(D=0\) by taking endpoint limits. Thus (2) may be used at the endpoints without differentiating an error. It gives
\[
 \mathbb E\Phi(D,J)=e^{-\sigma}
       \int_0^\sigma(|\sin v|+|\cos v|)\,dv+O_A((1+\sigma)L^{-A})
       =e^{-\sigma}(4\sigma/\pi+O(1)).
\]
Here the derivative of the main exponential, with the minus sign from the primitive, contributes \(i(-R'(u))e^{-\sigma+iR(u)}\).

Only the exterior records, not D, can be tested. Put \(D'=\max(0,\log(X/(BT))-2)\). For large X this is zero when \(D=0\), and otherwise \(|D'-D|\le4\) with \(D\ge\log U\). The integrated absolute derivative in D of \(D e^{-uD}\) is \(O(1/D)\). Split the event \(C>1\) by the band \((e^W,e^{2W}]\) of its largest prime, \(W=2^j\log U\), covering the gap. Nonoccurrence of all S primes above that band has probability
\[
 \ll e^{-\sigma}\frac{W}{\log U}+O_A(L^{-A})
\]
by the \(z=0\) case of R57 sharp (3) and Mertens. Since \(D\ge W\) there, the total cost of using \(D'\) is \(O(e^{-\sigma}(1+\ell)/\log U)+O_A(L^{-A})=o(e^{-\sigma})\). The comparison mean of \(\Phi(D',J)\) is zero by averaging the residue, irrespective of M. Divide by two to get (1). The same test lower-bounds the TV for the count modulo any multiple of four, by projection.

## 2. Fixed \(d\ge5\), with the entire window hidden

Here and below the input is [exact-count §§1–3](../../round58/correlation/exact-count.md), thus also its printed Hughes hypothesis. Write \(s=\log(\log Z/\log U)\), with \(s-\sigma=O_A(L^{-A})\) for each fixed A. For \(z=e^{2\pi i/d}\), \(a=1-\Re z\), let \(f_z\) be the integrable complex density characterized by
\[
 \int_0^\infty e^{-u x}f_z(x)\,dx
        =\exp\left(z\int_0^1(e^{-uy}-1)\frac{dy}{y}\right),\qquad u\ge0 .
\]
Existence is proved below. Define the continuous \(2\pi\)-periodic functions
\[
 \begin{split}
 H_d(\phi)&=\frac1d\sum_{r=0}^{d-1}
        \int_0^\infty \big|\Re(e^{i(\phi-2\pi r/d)} f_z(x))\big|\,dx,\\
 h_d(\phi)&=\frac1d\sum_{r=0}^{d-1}|\cos(\phi-2\pi r/d)|.
 \end{split}
\]
Then for the independent record comparison M from R57,
\[
 \begin{aligned}
 D_d &= e^{-a\sigma}\big(H_d(\sigma\Im z)+o(1)\big),\\
 \mathrm{TV}(J\bmod d,\mathrm{Unif}_d)
       &=e^{-a\sigma}\big(h_d(\sigma\Im z)+o(1)\big),\\
 \inf_{\phi\in\mathbb R}\big(H_d(\phi)-h_d(\phi)\big)&>0 .             \tag{3}
 \end{aligned}
\]
Thus the full records give a strictly larger discrepancy at **leading order** than just the marginal count. Dropping B has no effect on this leading-order result. This is a phase-dependent formula; nonconstancy of the first profile is not needed.

## 3. Signed Poisson limit and inversion

Take the point count \(J_s\) and point sum \(D_s\) for the intensity \(dy/y\) on \((e^{-s},1]\) as in R58 exact-count. For \(|u|=1\) define
\[
 F_{u,s}=\mathbb E[u^{J_s}\delta_{D_s}],\qquad
 \nu_{u,s}=e^{(1-u)s}F_{u,s}.
\]
The unnormalized measure is a mass \(e^{-s}\) at zero plus a density of variation at most \(O(1+s)\), by exact-count (4) and the triangle inequality. Therefore
\[
 \|(\tau_{e^{-s}}-I)F_{u,s}\|_1\ll (1+s)e^{-s}.
\]
For any bounded continuous test the Poisson series gives the weak derivative
\[
          \partial_s\nu_{u,s}=u(\tau_{e^{-s}}-I)\nu_{u,s}.
\]
In fact the new infinitesimal band adds one point at the moving cutoff to first order in its logarithmic length, and the zero-point term cancels the normalization except for the \(-u\) term. Equivalently differentiate the absolutely convergent series on any compact s-interval. After integrating on such an interval take the supremum over these tests of modulus at most one, which computes absolute mass for finite complex Borel measures on the line. Thus
\[
 \|\nu_{u,t}-\nu_{u,s}\|_1
                  \ll\int_s^t (1+v)e^{-v\Re u}\,dv \qquad(t\ge s).   \tag{4}
\]
In particular
\[
 \|F_{u,s}\|_1\ll (1+s)^2 e^{-s\min(1,1-\Re u)} .
\]
For \(\Re u>0\), \(\nu_{u,s}\) converges in absolute mass with error \(O_u((1+s)e^{-s\Re u})\). Its atom has mass tending to zero in modulus, so the limit has an integrable density \(f_u\). The Poisson series gives the displayed Laplace transform of §2 and \(\int f_u=1\). This also shows \(f_{\bar u}=\overline{f_u}\).

On \(0<x<1\), the limit density satisfies
\[
               f_u(x)=\frac{e^{-\gamma u}}{\Gamma(u)}\,x^{u-1}
                    \quad \text{almost everywhere}.                  \tag{5}
\]
Indeed differentiation of its Laplace transform at positive arguments gives \(x f_u(x)=u\int_{(x-1)_+}^x f_u(t)\,dt\) by uniqueness of the Laplace transform (multiply by a fixed decaying exponential if necessary). On \((0,1)\) solve for the absolutely continuous primitive, obtaining a constant times \(x^{u-1}\) for the density. Multiply the Laplace transform at v by \(v^u\) and let \(v\to\infty\): its limit is \(e^{-\gamma u}\) by exact-count §5. This fixes the nonzero constant in (5).

To pass to the arithmetic TV, project exact-count (2) onto counts modulo d. Just as for (7) there, exact-count (4)–(5) apply to the absolute differences of the grouped densities, with summed suprema and variations \(O(1+s)\). The omitted atom and the transfer error together cost \(O(e^{-s}(1+\ell)^{A_0})\), which is \(o(e^{-as})\) since \(a<1\). The result is the distance of \((D_s,J_s\bmod d)\) to \(\mathcal L(D_s)\otimes\mathrm{Unif}_d\) up to that cost. The d Fourier measures are \(F_{z^j,s}\). The frequency zero cancels exactly; apart from \(j=1,d-1\) all remaining nonzero terms are \(o(e^{-as})\) in norm by (4) and the strict exponent gap. At residue r the two main terms give the density
\[
         \frac2d e^{-as}\Re\!\left(e^{i(s\Im z-2\pi r/d)} f_z(x)\right)
\]
up to \(o(e^{-as})\) in norm. This proves the first line of (3) after taking half the summed absolute mass; integrating before taking absolute values gives the second. The same argument summed over B at the start proves the version with just T. The replacement of s by \(\sigma\) uses \(s-\sigma=o(1)\) and continuity on the phase circle.

Finally, for any real phase \(\phi'\), (5) and \(\Im z>0\) imply that \(\Re(e^{i\phi'} f_z(x))\) has **both** signs on sets of positive measure inside \((0,1)\): the argument contains \((\Im z)\log x\). Thus
\(\int|\Re(e^{i\phi'}f_z)|>|\Re(e^{i\phi'}\int f_z)|=|\cos\phi'|\).
The difference is continuous and strictly positive on a compact circle, which proves the last line of (3).

**Endpoint caveat.** Formula (4) is not a convergence argument at \(\Re u=0\). In particular (3) was not used to assert an asymptotic constant at d=4. The lower estimate (1) is a separate arithmetic calculation.
