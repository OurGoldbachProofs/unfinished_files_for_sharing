# R60 · A relative equivalent for the optimal error in a narrow gap

**Status and inputs.** The arithmetic reduction is [R59 narrow-risk](../../round59/repository/narrow-risk.md), including the modified register argument in its assumptions. Everything after that reduction below is real analysis and counting. Write \(L=\log X,\ U=\exp(L^\alpha),\ Z=U^{1+\varepsilon}\) and fix \(0<\alpha<1/3\), with the same shift, interval and progression as in R59. The two limits are X first at each sufficiently small fixed \(\varepsilon\), then \(\varepsilon\downarrow0\). No uniformity in a moving gap is asserted.

## 1. Result

Let \(R(\varepsilon)\) be the limiting least probability of error in predicting \(\lambda(p-h)\) given the full visible prime-factor record outside \((U,Z]\). With \(z=\log(1/\varepsilon)\), let \(w_*>0\) be the unique solution of
\[
        \frac1{w_*}=2z+\log 2-1+2\log(1+w_*)-\log w_* .             \tag{1}
\]
Then \(w_*\sim1/(2z)\) and
\[
 R(\varepsilon)\ \sim\
       \frac{(\varepsilon w_*)^{3/2}}{\sqrt{\pi e}}\,
                \exp\!\left(-\frac{1/w_*-w_*}{\varepsilon}\right).     \tag{2}
\]
The implicit \(w_*\), not its first approximation, belongs in the exponent. The **same equivalent** applies to predicting the exact hidden count, or its residue modulo any fixed integer \(d\ge2\), from those records. It concerns prediction optimized over all rules at the given height, not just over rules using the logarithmic size of the visible record.

To see the count extension, set \(\rho=1+\varepsilon,\ f=1_{(1,\rho]}/u\) as a function of u (zero off the interval) and \(a_k=f^{*k}/k!\). The minimum-error functional on a vector of masses is its sum minus its largest entry. It is stable to total absolute error, since the optimal error is the infimum of a subset of linear tests with coefficients in \([0,1]\). In R59 §3 replace the pointwise minimum by this functional, grouping the counts as required. The bounded ratio used there is still continuous wherever the summed density is positive, and the truncation argument is unchanged. This gives the risk for each of the new targets by integrating that functional on the \(a_k\)'s (grouped or not) with overall factor \(1/\rho\). The atom at zero is still isolated.

Put \(N=\lceil2/\varepsilon\rceil\). The entire \(k\ge N\) contribution is bounded by \(2(e\varepsilon/N)^N\), negligible compared with (2) by R59 (2) and \(w_*\sim1/(2z)\). Among \(k<N\) only adjacent counts can both have positive density at one point. Adjacent counts have distinct labels for all the specified targets. Hence up to the preceding additive error the risk is
\[
 \rho^{-1}\!\!\!\sum_{\substack{k+1<N\\w=k\varepsilon-1>0}}\!\!\! I_k,\qquad
 I_k=\int_0^w \min\{a_k(k+1+t),a_{k+1}(k+1+t)\}\,dt .              \tag{3}
\]

## 2. Two simplices with unequal heights

We work uniformly for \(|w/w_*-1|\le\varepsilon^{2/5}\). For \(0<t<w\) the excess of the \(k+1\) coordinates above 1 must total t; the deficit of the k coordinates below \(\rho\) must total \(w-t\). For either sum \(b\le w\) with \(r=k\) or \(k+1\), the fraction of the unrestricted nonnegative simplex lost by excluding an entry above \(\varepsilon\) is at most
\[
 r(1-\varepsilon/b)_+^{r-1}\le r\exp(-(r-1)\varepsilon/w)=o(1)
\]
because \((r-1)\varepsilon/w\sim2z\) and \(\log r=z+o(1)\). The reciprocal-density factors on the excess simplex have product between \(e^{-w}\) and one. On the deficit simplex the product is between \(\rho^{-k}\) and \(\rho^{-k}e^w\), by the derivative of the log on \([1,\rho]\); \(\rho^{-k}\sim e^{-1}\). The simplex density is \(b^{r-1}/(r-1)!\). Thus, uniformly up to relative \(o(1)\), the two functions under the minimum are
\[
       A (w-t)^{k-1},\quad B t^k,\qquad
       A=\frac{e^{-1}}{k!(k-1)!},\quad B=\frac1{(k+1)!k!}.             \tag{4}
\]
The boundary points need not be considered. In particular taking the minimum of these approximations incurs only a relative \(o(1)\) in \(I_k\).

Write the unique crossing of these two monomials as \(t_0=(w/2)(1+y)\), and their common value as V. At the midpoint their ratio is \(2k(k+1)/(ew)\), so
\[
 k\log(1+y)-(k-1)\log(1-y)=\log(2k(k+1)/(ew))=O(z).
\]
The left side is zero at zero with derivative at least \(k-1\) on \((-1,1)\), so \(y=O(z/k)\). In particular \(ky^2=o(1)\). Taking the geometric mean at the crossing gives
\[
 V=\sqrt{AB}(w/2)^{k-1/2}
          (1-y^2)^{(k-1)/2}(1+y)^{1/2}
        \sim e^{-1/2}\frac{(w/2)^{k-1/2}}{(k!)^2}.
\]
The integral of the smaller monomial is exactly
\(V(t_0/(k+1)+(w-t_0)/k)\sim Vw/k\). By Stirling, uniformly throughout the specified window,
\[
 \begin{split}
 I_k &\sim \frac{\sqrt{2w}}{2\pi\sqrt e\, k^2}
                          \exp(-F_z(w)/\varepsilon),\\
 F_z(w)&=(1+w)\{2z+2\log(1+w)+\log(2/w)-2\}.                         \tag{5}
 \end{split}
\]
Replacing the crossing by the midpoint before taking the minimum would generally lose the correct prefactor.

## 3. The lattice does not change the saddle constant

For \(w>0\),
\[
 F_z'(w)=2z+2\log(1+w)+\log(2/w)-1-1/w,\qquad
 F_z''(w)=\frac{1+w^2}{w^2(1+w)}>0.
\]
The derivative changes sign from negative to positive and (1) describes its sole zero. Testing \(w=(1\pm\eta)/(2z)\) with arbitrary fixed \(0<\eta<1\) proves \(w_*\sim1/(2z)\). At the zero,
\[
                         F_z(w_*)=1/w_*-w_* .
\]
In the range \(w_*/2\le w\le2w_*\), \(F_z''(w)\asymp1/w_*^2\), \(F_z'''(w)=O(1/w_*^3)\). For \(0<w<1\) outside the central window of §2 this and convexity give
\(F_z(w)-F_z(w_*)\gg\varepsilon^{4/5}\). The elementary half-interval estimate from [R59 §4](../../round59/repository/narrow-risk.md) is \(I_k\le2\exp(-F_z(w)/\varepsilon)\) throughout. Thus even after summing \(O(1/\varepsilon)\) terms, the omitted contribution is negligible relative to (2).

In the central window the cubic remainder in \(F_z/\varepsilon\) is \(O(\varepsilon^{1/5})\), and the prefactor of (5) is uniformly
\[
                 (1+o(1))\frac{\sqrt{2w_*}\,\varepsilon^2}{2\pi\sqrt e}.
\]
The variable
\[
       v_k=(k\varepsilon-1-w_*)\sqrt{F_z''(w_*)/\varepsilon}
\]
has mesh \(\sqrt{\varepsilon F_z''(w_*)}=o(1)\); the window extends to a diverging number of standard deviations on either side. Hence its Gaussian sum is
\[
          \sum_{\rm central} e^{-v_k^2/2}
                    \sim \sqrt{\frac{2\pi}{\varepsilon F_z''(w_*)}},
\]
uniformly in the fractional shift of the mesh, by Riemann sums on bounded intervals and monotonicity on each tail. Combining (3), (5), \(\rho\to1\), and \(F_z''(w_*)\sim w_*^{-2}\) gives (2).

**Where the errors occur.** After the first limit, the measure contributed by the ambiguity of k versus \(k+1\) in (3), normalized by the total error, has \(v_k\) tending to a standard normal in the second limit. The same is true for the actual hidden count on misclassified observations under any optimal rule: at each fixed \(\varepsilon\) the summed error on the interval \([k+1,k\rho]\) tends to \(\rho^{-1}I_k\) for \(k\) in the central window. Indeed its interior admits only these two counts (all other supports have a strictly positive gap there), so one can insert this interval into R59 (5); its endpoints have zero limiting mass by the weak law. For true samples, the \(O_h(1/\log U)\) uncertainty in log-size costs vanishing mass at fixed \(\varepsilon\). The difference between \(v_k\) and \(v_{k+1}\) is the vanishing mesh. Since the omitted error is negligible, bounded continuous tests of the standardized count on the misclassified observations therefore converge in the ordered-limit sense. More precisely any upper and lower subsequential limits in X have the same subsequent Gaussian limit; no tie-breaking convention is needed.
