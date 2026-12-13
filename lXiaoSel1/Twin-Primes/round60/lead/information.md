# R60 · How much the exterior tells us about the hidden count

**Paper deduction.** The input is [R59 conditional](../../round59/lead/conditional.md), hence [Hughes v1, Theorems 12 and 36](https://arxiv.org/html/2612.15815v1#S10) as printed, with the local derivations there. An absolute TV error alone would not suffice for the relative-entropy calculation. In particular, no finite-observation entropy bound proportional to the logarithm of the number of possible **exterior** records is used.

## 1. Statement

Keep R59 §1, including arbitrary small-table conditioning \(B\in\mathcal E,\ \pi(\mathcal E)\ge L^{-A}\) for fixed A. Thus \(p\) is drawn from the prescribed short prime interval and reduced progression and **then** conditioned on this event. In
\[
  p-h=BCT,\qquad
   U=e^{L^\alpha},\quad Z=e^{L^\theta},\quad
   L=\log X,\quad 0<\alpha<\theta<1/2,
\]
the products are over primes \(\le U,\ (U,Z],\ >Z\), respectively, with multiplicities. The shift h is a fixed nonzero integer. Write
\[
 J=\Omega(C),\qquad s=(\theta-\alpha)\log L,\qquad x_T=\log(X/T)/\log Z .
\]
All laws below use the conditional sample, without fixing J. Use natural logarithms for information. For the Poisson sum densities \(f_z\) of R59 (intensity \(z\,dy/y\) on \((0,1]\)), put \(f=f_1,\ g=\partial_z f_z|_{z=1}\) and
\[
                   \mathcal I=\int_0^\infty \frac{g(x)^2}{f(x)}\,dx .
\]
Then \(2+e^{-\gamma}/3<\mathcal I<\infty\), where \(\gamma\) is Euler's constant. For **any** of the following observations O the same two formulas hold:
* the full pair \((B,T)\);
* the large table T alone;
* the single rounded size \(x_T\) on a grid of mesh \(1/M\) inside \([-M,M]\), with overflow bins, for any integers \(M=M(X)\to\infty\), however slowly.
\[
 \begin{split}
  \inf_{\widehat J=\widehat J(O)}
      \mathbb E[(J-\widehat J)^2]&=s-\mathcal I+o(1),\\
  I(J;O)&=\frac{\mathcal I+o(1)}{2s}.                              \tag{1}
 \end{split}
\]
Predictions here are real-valued. The best constant-only squared error is \(s+o(1)\). Thus the improvement is bounded and nonvanishing, although the mutual information in nats tends to zero. The third observation needs only \(O(\log(2M))\) bits. Conversely seeing just the complete small record B gives \(I(J;B)=O_N(L^{-N})\) and a squared-error improvement \(O_N(L^{-N})\) for every fixed N, by R59 §2 and the finite-count bounds below. None of these statements decides whether \(p-h\) can itself be prime infinitely often.

## 2. Reducing the two losses without an enormous alphabet cost

Write \(\mathcal K_s=\{k:|k-s|\le\sqrt s\log s\}\). The true conditional count J and the Poisson(s) count have probabilities outside \(\mathcal K_s\) smaller than any fixed inverse power of s. For the Poisson law this follows by applying the exponential moment bound with parameters \(\pm(\log s)/(2\sqrt s)\). For the true law use R59 §2: even the pair B,J after conditioning differs by \(O_N(L^{-N})\) in TV from \(\pi_{\mathcal E}\otimes{\rm Pois}(s)\), by taking its working precision beyond A and N. The true count is at most \(2L\), while the Poisson tail above \(2L\) costs arbitrarily little even with any fixed polynomial factor in the count. This proves
\[
 \mathbb E J=s+O_N(L^{-N}),\quad {\rm Var}(J)=s+O_N(L^{-N}),\qquad
 \mathbb E[(J-s)^2\,1_{J\notin\mathcal K_s}]=O_b(s^{-b})
\]
for every fixed b. These observations also prove the assertions about B alone in §1 by clipping the independent Poisson count at \(\lfloor2L\rfloor\).

Here are the elementary comparisons we use. For two joint laws differing by TV \(\eta\), with count alphabet of size n, both entropy and conditional entropy of the count change by at most
\[
            h_2(\eta)+\eta\log n                                  \tag{2}
\]
where \(h_2\) is binary entropy. Decompose both laws into a common part of mass \(1-\eta\) and a remainder of mass \(\eta\). Revealing the component label reduces the conditional entropy by between 0 and \(h_2(\eta)\); the conditional entropies on each remainder lie in \([0,\log n]\). This proof applies to arbitrary extra observations. For squared error with \(|J-s|\le R\) the optimal risks differ by at most \(4R^2\eta\) since predictors may be clipped to this interval about s. The corresponding improvements over the best constant differ by at most twice this bound.

Thus one may condition on \(\mathcal K_s\) at cost \(o(1/s)\) in information and \(o(1)\) in risk. For information use (2), since \(\log(2L+1)=O(s)\); for risk the lower bound follows by discarding nonnegative off-set errors and the upper by using a clipped central predictor also outside, losing at most twice the discarded centered second moment plus \(2s\log^2s\) times the discarded probability. Both statements likewise hold for any coarsening of the observation.

On this central range replace the count probabilities by the conditioned Poisson(s) probabilities \(p_k\), and use R59 (7) separately for the conditional exterior laws. Up to TV \(O_b(s^{-b})\) for every fixed b, these give an independent B of law \(\pi_{\mathcal E}\), and conditional on k the weights
\[
              w_t\, h_{s,k}(x_t)/p_s(k)
\]
on T in the notation of [R58 exact-count](../../round58/correlation/exact-count.md); \(p_s(k)=e^{-s}s^k/k!\) is the untruncated Poisson probability. Their slight failure to sum to one is included in the absolute error. We make the reduction to continuous measurements explicit:

* Begin at \(-(\log3)/\log Z\), lay down disjoint consecutive intervals of lengths \(w_t\) in increasing order of \(x_t\), and given T choose a uniform point in its interval. Exceptional t outside this table may be encoded separately. T can be recovered a.s., and the within-interval randomization is independent given T, so neither loss changes for T or the full observation.
* By exact-count (5), both endpoints of each interval differ from \(x_t\) by \(O_N(L^{-N})\), and the final endpoint differs from \(L/(2\log Z)\) by this amount. The piecewise constant density \(h_{s,k}(x_t)/p_s(k)\) there differs from the continuous conditional density of the sum \(D_{s,k}\) by \(O_b(s^{-b})\) in absolute mass. Indeed a BV function sampled with displacement at most \(\delta\) incurs integral error at most \(2\delta\) times its variation, by integrating the variation measure on the intervening segments. Use exact-count (4), \(1/p_s(k)\le L^{O(1)}\) on this range, and \(D_{s,k}\le k\). There is no truncation near zero, and the right endpoint exceeds k.

Therefore (2) and the bounded central squared loss reduce both claims for T and the full pair to the experiment
\[
       k\sim p_k,\qquad x\mid k\sim D_{s,k}\quad(k\in\mathcal K_s). \tag{3}
\]
The extra independent small table plays no role. For any bounded Lipschitz function of \(x_T\), a centered first moment with factor \(J-s\) is transferred to this experiment with error \(o(1)\) as well, by the small displacements.

## 3. A common integrable envelope

The real density \(f\) is positive for all positive x with the version in exact-count §5: \(f(x)=\mathbb E[1_{0<x<1+D_\infty}/(1+D_\infty)]\), and \(D_\infty\) is unbounded since the number of points in \((1/2,1]\) is unbounded. R59 §4 proves analyticity of \(f_z\) into \(L^1\) near 1. Write \(q=\partial_z^2 f_z|_{z=1}\) and choose a nonnegative integrable envelope F such that
\[
        f+|g|+|q|\le F,\qquad g^2\le C f F .                          \tag{4}
\]
For a proof, write the Taylor series \(f_{1+t}=\sum_{j\ge0}a_j t^j\), choose a small \(r>0\) inside its convergence radius, and take F a sufficiently large constant times \(\sum_j |a_j|r^j\). For a.e. x the series is nonnegative at real rational t in \([-r,r]\), hence throughout by continuity. For \(|t|\le r/2\) its remainder after the linear term is bounded pointwise by \(C t^2 F\). Substitution of \(t=-c g/F\) for a small absolute c (zero where \(F=0\)) proves (4). In particular, (4) and the finite second moment of f imply \(\int x|g|<\infty\) directly.

In particular \(\mathcal I<\infty\). We have \(\int g=0,\ \int xg=1\) by differentiating the Laplace transform in R59 §4, then taking the right derivative of that derivative at zero. The sum law f has mean 1 and variance \(1/2\) from the same transform. Thus
\[
             \mathcal I=2+\int (g/f-2(x-1))^2 f(x)\,dx.
\]
On \(0<x<1\), \(f=e^{-\gamma}\) and \(g/f=\log x\) by exact-count §5, so this part of the integral is \(e^{-\gamma}/3\). The rest is strictly positive: the residual is orthogonal to x on the whole half-line, but its integral against \(xf(x)\) on \((0,1)\) is \(e^{-\gamma}/12\).

Put \(\bar k=\sum p_k k,\ a_k=(k-\bar k)/s,\ b_k=(a_k^2-\sum p_j a_j^2)/2\), with p as in (3). In that experiment replace the conditional densities by
\[
             r_k(x)=\frac{(f(x)+a_k g(x)+b_k q(x))_+}{Z_k},         \tag{5}
\]
where \(Z_k\) normalizes. R59 §4 gives the **norm** approximation \(f_{k/s}-(k/(2s^2))\ddot f_{k/s}\) with error \(O(s^{-2})\). Taylor expansion and the superpolynomially small Poisson tail moments imply that the unclipped numerator differs from the actual conditional density in \(L^1\) by \(O(s^{-3/2}\log^3 s)\) uniformly on the central range. Its integral is one because \(\int g=\int q=0\). Taking the positive part cannot increase the norm error, so \(1\le Z_k\le1+O(s^{-3/2}\log^3s)\). By (2) and the central risk bound this substitution costs \(o(1/s)\) in information and \(o(1)\) in risk.

Let \(u_k=(k-\bar k)/\sqrt s,\ R_s=\sum p_k r_k,\ B_s=\sum p_k(k-\bar k)r_k\) (the latter two are functions of x). In what follows constants are independent of s. By (4), positivity and the centering of \(a_k,b_k\),
\[
 \begin{aligned}
 |r_k-f-a_k g| &\le C(1+u_k^2) F/s,\\
 R_s&\ge f/\max Z_k,\qquad |R_s-f|\le C F/s,\qquad
 B_s=g+O(F/\sqrt s).
                                                                    \tag{6}
 \end{aligned}
\]
For the first estimate, clipping can cost at most \((|a_k g|-f)_++|b_k q|\), which is \(O((a_k^2+|b_k|)F)\) by completing a square in (4); normalization is smaller. The last identity uses \(\sum p_k u_k^2=1+O_b(s^{-b})\) and bounded centered standardized moments through order six, immediate from the Poisson moment generating function. These estimates hold a.e.

## 4. Computing the two improvements

For square loss the improvement over the best constant is the variance of the conditional mean, by orthogonal projection. In (5) it equals \(\int B_s^2/R_s\). The integrand tends to \(g^2/f\) and is bounded by a constant times F. Indeed on \(f\ge F/s\) use (4) and (6); on \(f<F/s\) use
\[
      B_s^2/R_s\le \sum_k p_k(k-\bar k)^2 r_k,\qquad
      r_k\le C(1+u_k^2)F/s
\]
there. Dominated convergence proves the first improvement \(\mathcal I+o(1)\).

For information, use the auxiliary positive density
\[
                      w_s=\frac{f+F/s}{1+\|F\|_1/s}.
\]
Write \(\psi(t)=t\log t-t+1\) for \(t\ge0\), taking \(0\log 0=0\). Then
\[
 s I(k;x)=
 \sum_k p_k\int s\,w_s\psi(r_k/w_s)
                       -\int s\,w_s\psi(R_s/w_s).                  \tag{7}
\]
This identity follows by expanding the integrands and summing; the bounds below ensure finiteness. The reference \(w_s\), rather than f, controls very small densities. By \(0\le\psi(t)\le(t-1)^2\) and (4),(6),
\[
       s\,w_s\psi(r_k/w_s)
              \le C\left(u_k^2\frac{g^2}{f+F/s}
                      +(1+u_k^4)\frac{F^2/s}{f+F/s}\right)
              \le C(1+u_k^4)F .
\]
For a.e. x, uniformly for bounded \(u_k\), the integrand differs from \(u_k^2g^2/(2f)\) by \(o(1)\) since \(\psi(1+t)=t^2/2+O(|t|^3)\) near zero. Use dominated convergence on \(|u_k|\le K\) (take the pointwise supremum of the error there), then let K increase, since sixth moments are bounded. The first term in (7) tends to \(\mathcal I/2\). The second has integrand tending to zero bounded by \(C F\), by (6). This proves (1) for the full table and T. All calculations in (7) are on small conditional perturbations; they do not assume that \(r_k/f\) is uniformly close to one on the entire half-line.

## 5. A coarse size reading suffices

For any bounded Lipschitz \(\phi\) of compact support inside \((0,\infty)\), (6) and the comparisons of §2 give under the original sample
\[
   \mathbb E[(J-s)\phi(x_T)]\longrightarrow\int g\phi,\qquad
   \mathbb E[\phi(x_T)^2]\longrightarrow\int f\phi^2 .
                                                                    \tag{8}
\]
Indeed the conditional TV replacement by (5) costs \(O(\sqrt s\log s\cdot s^{-3/2}\log^3s)=o(1)\) in the first formula; \(\bar k-s=o(1)\). Denote by \(\phi_M\) the same reading using a fixed representative of each rounded bin and zero at overflow, so \(\|\phi_M-\phi\|_\infty=o(1)\). In (8) **no rate of M is needed**: for the first formula project \(J-s\) on the full T observation before using this uniform bound. Its projected \(L^2\) norm is bounded by the just-proved prediction result and \(\mathbb E J-s=o(1)\).

The predictor \(s+\phi_M(x_T)\) has improvement over s tending to \(2\int g\phi-\int f\phi^2\). Its supremum in the limit over these functions is \(\mathcal I\), by density in \(L^2(f\,dx)\) and (4). The optimal risk cannot improve beyond that from the complete T. This proves the first claim for the rounded statistic.

For the mutual information lower bound, write \(U_s=(J-s)1_{J\in\mathcal K_s}\), and take the test \(W=U_s\phi_M(x_T)/s\). Against the product of the actual margins of J and the rounded statistic, denoted P, and the joint law Q, the elementary entropy bound gives
\[
        I(J;O)\ge \mathbb E_Q W-\log\mathbb E_P e^W .
\]
It follows by comparing Q to P reweighted by \(e^W/\mathbb E_P e^W\) and using nonnegativity of relative entropy. Here \(\|W\|_\infty=O_\phi(\log s/\sqrt s)\). By (8) and the tail bounds, \(s\mathbb E_Q W\to\int g\phi\). Under P the linear term is \(o(1/s)\), the quadratic term is \((\int f\phi^2+o(1))/(2s)\) by independence, and the remainder is \(o(1/s)\) by the uniform bound times the second moment. Optimizing \(\int g\phi-\tfrac12\int f\phi^2\) gives \(\mathcal I/2\). Coarsening T cannot increase information, by conditional entropy or Jensen, giving the matching upper bound.

The same argument describes an asymptotically optimal correction as bounded continuous approximations to the score \(g/f\), rather than plugging an unbounded function into discrete records. On \(0<x<1\) the limiting score is \(\log x\).
