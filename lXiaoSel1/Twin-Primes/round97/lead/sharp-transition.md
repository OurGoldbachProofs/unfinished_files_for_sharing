# R97p.2 · The sharp, degree-zero two-break transition

**Statement.** [R97p (1)–(2)](transition-kernel.md) hold also with \(r=0\), i.e. \((v)_+^0=1_{v>0},\ \alpha=1/2,\ \beta=2,\ \lambda=1,\ h_0=0\). In particular
\[
 B_0(a)=\frac1{\pi^2\sqrt{a(1-a)}},\qquad
 P_0(a,t)=\frac{1-t^2}3+\tfrac12\log(16a(1-a))-1.
\]
The normalized error is **additive** \(O_\delta(1/l)\), uniformly in both cut locations, including exponential approach to each other or a mirror. This adds a correction and remainder to the ordinary leading law of [L19](../literature/angular.md), by a different transform. For fixed orders the **upper** transfer to the genuine squarefree prime-neighbour square uses L19 §5; there is no summable absolute tail from a base of 2, and no actual signed asymptotic asserted. The proof below supplies the changes needed to R97p. Merely setting \(r=0\) there would involve nonabsolute integrals.

## 1. Start from a regularization

Use R97p notation, \(j=l-1\), \(u=\sum y_i\), \(d\nu_j=\prod_i dy_i/y_i\,/j!\). First,
\[
 \int_{\mathbb R}\!\int e^{-u}D_y(a)^2d\nu_j\,da
   =\frac1{\pi j!}\int_0^\infty\frac{\log^j(1+\xi^2)}{\xi^2}d\xi
   \ll 2^j,\qquad j\ge1.
\]
Indeed for fixed y the step difference has compact support and Fourier transform \(\prod(1-e^{-i y_i\xi})/(i\xi)\). Apply Plancherel and Tonelli; one y integral gives \(\log(1+\xi^2)\). On changing variables \(w=\log(1+\xi^2)\) the weight becomes \(\tfrac12e^{-w/2}(1-e^{-w})^{-3/2}\). For \(a>0\), scaling all coordinates by a rewrites the inner integral as \(\int e^{-a u}D_y(1)^2d\nu_j\); it is decreasing and hence bounded by \(O_\delta(2^j)\) when \(a\ge\delta/2\). It is continuous at every positive a by domination at half that a. Moreover \(D_y(a)\) is weakly continuous in \(L^2(e^{-u}d\nu_j)\) there: test first against bounded functions on compact boxes inside the positive orthant, using pointwise continuity off the null subset-sum planes, then use the uniform bound. Norm continuity now gives strong continuity.

Mollify \(D_y\) in its argument by an even nonnegative smooth probability of compact support, on scale \(\epsilon\downarrow0\). The two regularized factors give (3) of R97p with additional multipliers \(m(\epsilon\xi)m(\epsilon\tau)\), m the Fourier transform of the probability. Fourier inversion and the y integrations are justified absolutely on taking this regularization, since \(|1-e^{-iy\xi}|\le\min(2,y|\xi|)\) and m decreases rapidly. The transform converges to the required one by the strong continuity just proved. We use \(|m|\le1,\ |\partial_\xi m(\epsilon\xi)|\ll1/|\xi|\) with constants independent of the scale. Below we always take this limit for fixed l.

## 2. Off-diagonal estimates with the phase retained

Take \(s=1+i\sigma,\ |\sigma|\le l^4\). For (3) denote the smaller and larger absolute frequencies by q,T. In \(q\le l^{100}, T\le l^{150}\), direct absolute integration gives an error smaller than every fixed inverse power of l after normalization: \(|L_s|\ll q\min(1,T)\) for \(q\le1\), and otherwise it is \(O(\log l)\) in this range. If \(q\le l^{100}, T>l^{150}\), integrate by parts in the large frequency against its phase (coefficient at least \(\delta\) in magnitude), fixing the other. For example when \(T=|\xi|\),
\[
 |\partial_\xi L_s|=\frac{|\tau|}{|s+i\xi|\,|s+i(\xi-\tau)|}\ll q/T^2.
\]
Thus for each fixed smaller frequency, apart from its denominator, the large-frequency integral is bounded by
\[
 C_\delta l^{-150}(1+j)\big(C\log l\big)^j\min(1,q)
\]
for \(j\ge2\), including the boundary term. Integrate in \(dq/q\) and use \(2^{-j}/j!\).

It remains to bound \(q>l^{100},\ |\xi-\tau|>l^{40}\). Split signs, the two choices of large frequency, and unit log bands for T,q and \(|\xi-\tau|\) with left ends \(n,p,m_1\), respectively. Each fixed smaller frequency leaves a bounded number of intervals for the larger, of total length \(O(e^{m_1})\). On these intervals the derivative of \(L_s\) in the latter variable is \(O(e^{-m_1})\). Its real part is
\[
 n+p-m_1-\log |s|+O(1)>0,
\]
and the imaginary part is bounded. One integration by parts in the **larger** variable, including both boundaries, and then integration in the smaller, bound each box by
\[
  \ll_\delta \frac{2^{-j}e^{-n}}{j!}(P^j+jP^{j-1}),\qquad
 P=\begin{cases} p+C,&n\ge p+2,\\ 2n-m_1+C,&n<p+2 .\end{cases}
\]
Indeed the two denominators cost \(O(e^{-n-p})\), the smaller integration restores \(e^p\), and the integrated derivative of the remaining factors costs no length factor. In the first case \(m_1=n+O(1)\), so summing n then p gives \(O_\delta(2^{-j})\). In the second case first hold \(m_1\) fixed; summing \(n-m_1/2\) leaves \(O_\delta(e^{-m_1/2})\). In both uses the lattice sums of a translated \(e^{-x}x^j/j!\) over positive x of unit spacing are uniformly bounded by the integral plus twice the maximum, by unimodality. Summing over \(m_1\ge40\log l-O(1)\) gives \(O_\delta(l^{-20})\).

The remaining near-diagonal integral with \(|\theta|=|\xi-\tau|\le l^{40}\) and \(q>l^{100}\) is absolutely convergent for each l even without the mollifiers, since the decay at infinity is \(T^{-2}\) times a fixed log power. Remove them there by dominated convergence. The last bullet of R97p §2 applies unchanged, using \(e^{-v}\) in the log variable. This proves R97p (4) with an \(O_\delta(l^{-5})\) error, without interpreting the unmollified (3) as an absolute double integral.

## 3. Inversion with two separate gains

Use R97p (5) with \(\lambda=1,\alpha=1/2\). The estimate on its error \(E(z)\) is valid also in every radius-one disc about \(z=\log s+\log(s+i\theta)\), \(|\theta|\le l^{40}\). Indeed its proof there uses only \(|z|\le46\log l,\ |\Im z|\le\pi+1,\ \Re z\ge-1\), for large l. The integral in (5) is a polynomial in z, so Cauchy's estimate gives
\[
 |E(z)|+|E'(z)|\ll l^{-1} e^{-\Re z/2}(1+|z|)^2 .
\]
Integrate the error in (4) by parts against \(e^{ia\theta}\). Since \(dz/d\theta=i/(s+i\theta)\), the derivative integral is
\[
 \ll_\delta l^{-1}|s|^{-1/2}
  \int_\mathbb R \frac{(1+\log |s|+\log |1+iv|)^2}{|1+iv|^{3/2}}dv .
\]
The boundary terms cost \(O_\delta(l^{-20})\). The main integrals and their first exponent derivatives can be extended in \(\theta\) by the same integration by parts, costing \(O_\delta(l^{-19})\). The inversion identity for \((s+i\theta)^{-\zeta}\), now only conditionally integrable near \(\zeta=1/2\) at infinity, follows by smooth Fourier regularization or symmetric Fourier inversion at \(a>0\) of \(e^{-sa}a_+^{\zeta-1}/\Gamma(\zeta)\); integration by parts gives the same convergence for its logarithmic derivative.

We have obtained (7) of R97p with transform error
\[
 O_\delta\left(l^{-5}+\frac{(1+\log|s|)^2}{l\sqrt{|s|}}\right),
 \qquad |\sigma|\le l^4 .
\]
This time the error need not itself be integrable in \(\sigma\). But the scaled smooth tests \(e^u W_\pm\) of R97p §4 have uniformly bounded variation, so their Fourier transforms are \(O((1+|\sigma|)^{-1})\), in addition to \(O(l/\sigma^2)\) beyond \(l^4\). This gives total error \(O_\delta(l^{-1})\), with the high-frequency variation bound from §1. The density of (7) has an integrable singularity at \(u=a\), still uniformly bounded on the transition strip at \(u=1\). The same diagonal sandwich and Cauchy argument as in R97p now removes smoothing. The reflected subset identity needed in the last step holds away from finitely many subset-sum planes of measure zero for each pair a,b. This proves the statement.
