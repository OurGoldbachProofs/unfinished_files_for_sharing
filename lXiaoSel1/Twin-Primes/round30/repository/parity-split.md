# R30 · Near-full factor observations force a four-factor alternative

This note is a theorem about **positive measures with prescribed projections**. Its transfer to integers under a stated, presently unavailable distribution hypothesis is separate. No positive twin-prime count is asserted.

Use the four-factor event \(F\) of [batch 05](../../community/batch05/arithmetic-targets.md), **not** the two-factor notation of R29/lead. It has three parts in \(I=(a,b]=(.144,.272]\) and the fourth above \(b\). Write \(f=\mu_{\sigma,1}(F)\in(.10639,.10642)\) for \(\sigma<a\) and \(P=\{(1)\}\). The following one-row statement applies after fixing the opposite row at \(P\) in [R29](../../round29/repository/zero-joint.md).

## 1. A one-sided selection hypothesis

An unordered partition of \(\rho>0\) has \(k\ge1\) parts \(u_i\ge\sigma\), with \(\sum u_i=\rho\). Its ordinary measure \(\mu_{\sigma,\rho}\) has density \(1/(k!\prod u_i)\) in the first \(k-1\) coordinates after eliminating the last, including the singleton mass \(1/\rho\). Let \(0<\epsilon\le.001\) be fixed. Require a positive row measure \(\nu=\nu_\sigma\) at total one to agree with \(\mu_{\sigma,1}\) on
\[
 \sum_{T\subseteq U,\ \sum T\le1-\epsilon} \Phi(T)
\]
for every bounded measurable kernel (allowed to depend on \(\sigma\)), including empty selection. Subsets here and throughout are by index. Then
\[
  \liminf_{\sigma\downarrow0}\{2\nu(F)+120\nu(P)\}\ \ge\ 4f-4400\epsilon. \tag{1}
\]
In two orientations this reads \(PF+120[P,P]\ge4f-4400\epsilon-o(1)\), where \(PF=[P,F]+[F,P]\). For example at \(\epsilon=.00005\), zero twin mass forces \(PF>.205\) in the limit. The [R29 counterexample](../../round29/repository/zero-joint.md) was at a substantially lower level. At levels tending to one and vanishing twin mass, PF tends to \(4f\): the matching upper follows from (3) below by omitting the largest part. These conclusions do **not** force a twin atom.

For an ordered selection \(A=(x_1,\dots,x_j)\) write \(\rho=1-\sum A\ge\epsilon\). Disintegrate its remaining measure as \(H_A\) against \(\prod_i dx_i/x_i\): that is, integrate the sum over ordered distinct selected indices with the rest kept as a partition. For \(j=0\) take \(H_\varnothing=\nu\). The ordinary residual measure is \(\mu_{\sigma,\rho}\) by factorial cancellation. The hypothesis applied to the selected indices and any further selected subset says that \(H_A\) has the ordinary projections through \(\rho-\epsilon\), including total mass. These are unnormalised positive measures. Disintegration and the compatibility of appending one more part \(t\) with measure \(dt/t\) hold almost everywhere: test against arbitrary indicators of the first selection and a countable generating algebra for the remaining selections, then extend by monotone class. At fixed cutoff only finitely many lengths occur.

Write \(\delta_A=H_A-\mu_{\sigma,\rho}\), and
\[
  b(A)=\rho\,\delta_A(\{(\rho)\}),\qquad b(\varnothing)=\nu(P)-1.
\]
Thus \(1+b(A)\) is the relative density of the complete configuration when the last part \(\rho\) is omitted. It is the same when another part exceeding \(\epsilon\) is omitted: both choices describe the same fully labelled measure, with absolute Jacobian one. Any almost-everywhere assertions below are against the ordinary coordinates.

## 2. A smoothed test with a small deletion cost

Put \(\lambda(U)=(-1)^{\#U}\) and
\[
 S_r(U)=\sum_{T\subseteq U}(-1)^{\#T}(r-\textstyle\sum T)_+,\qquad
 B(U)=\epsilon^{-1}\int_\epsilon^{2\epsilon}S_r(U)\,dr .
\]
Set \(S_r=0\) for \(r\le0\). For \(r,s\ge0,\ r+s\le\rho-\epsilon\), under \(H_A\) or the ordinary residual measure,
\[
      \int S_rS_s=\min(r,s)+o(1),\qquad
      \int S_r^2\le20r\quad(2r\le\rho-\epsilon).                    \tag{2}
\]
Errors are uniform in the indicated parameters at fixed \(\epsilon\) as \(\sigma\downarrow0\).

Here are details extending [R23 §4](../../round23/repository/strict-level.md). Use the additive convolution exponentials
\(N=\exp_*(1_{u\ge\sigma}du/u)\), \(M=\exp_*(-1_{u\ge\sigma}du/u)\), each with atom one at zero. Off zero the density of \(N\) is \(n(t)=\omega(t/\sigma)/\sigma\), Buchstab with zero below argument one, and \(M([0,t])=\mathcal D(t/\sigma)\), Dickman. R23 proves \(0\le\omega\le1\), convergence to \(d\) faster than any power, \(1/2\le d\le1\), and \(d\int_0^\infty\mathcal D=1\). In a product of selections the two exclusive groups have measures \(M,M\), the intersection \(N\), and the unselected remainder density \(n\) at an argument \(\ge\epsilon\). Replacing this last by \(d/\sigma\) costs \(O_{\epsilon,h}(\sigma^h)\) for every fixed h, since the absolute masses of the three groups are \(O(\sigma^{-3})\) in product on bounded intervals. With \(G(v)=\sigma\int_0^{v_+/\sigma}\mathcal D(t)dt\) this gives
\[
 \int S_r S_s={d\over\sigma}\int G(r-z)G(s-z)\,dN(z)+O_{\epsilon,h}(\sigma^h).
\]
The atom costs \(O(\sigma)\); on the rest use \(G(v)\le\min(v_+,2\sigma)\), \(G(v)/\sigma\to1/d\) for \(v>0\), \(\sigma n(z)\to d\) for \(z>0\), uniformly off arbitrarily short endpoint intervals. This also gives the crude second bound for \(r\ge\sigma\); below \(\sigma\), \(S_r=r\) and total mass is at most \(1/\sigma\). In particular
\[
 0\le 1+b(A)\le {2\rho\over\rho-\epsilon}+o(1),                   \tag{3}
\]
uniformly when \(\rho-\epsilon\) is bounded below, by using \(r=(\rho-\epsilon)/2\) and the singleton value r. The mass with all parts \(\ge u\) is \(\le20/u\) when \(2u\le\rho-\epsilon\), and \(\le1/u+o(1)\) for fixed such u, by testing \(S_u^2\).

Let \(\Delta_u S_r=S_r-S_{r-u}\) and extend by linearity to B. Appending a part \(u\) to the argument partition has exactly this action. When the residual total is at least \(5\epsilon\), for \(0<u\le t\le2\epsilon\) one has
\[
   \|\Delta_u B\|_2\le(1+o(1))u/\sqrt\epsilon,\qquad
   \|\Delta_t\Delta_u B\|_2\le(2+o(1))u/\sqrt\epsilon.             \tag{4}
\]
Indeed the limiting Gram kernel in (2) identifies \(S_r\) with \(1_{(0,r]}\) in ordinary \(L^2(0,\infty)\). The B profile is constant one through \(\epsilon\), then decreases linearly to zero; substituting \(r-u\) translates the profile to the left, a contraction with difference norm at most \(u/\sqrt\epsilon\) by the derivative bound. A second difference costs at most twice this. Uniformity even at very small u follows since the difference of the two radius integrals reduces to two boundary intervals of length u (negative radii give zero). The error in its squared norm is \(o(1)O((u/\epsilon)^2)\), and likewise for two differences.

## 3. An approximate parity recurrence

For a nonempty partition of total \(\rho\), taking complements of subsets and using \(x_+=x+(-x)_+\) gives
\[
  S_{\rho-r}(U)=\rho\,1_{\#U=1}+\lambda(U)S_r(U)\quad(0\le r\le\rho).
\]
Hence \(\int\lambda B\,d\delta_A=-b(A)\) for \(\rho\ge2\epsilon\): the reflected left hand side is a selection within the allowed budget. For \(A\in I^j,\ j=0,1,2\), one has \(\rho\ge .456\). We claim
\[
 \left|\rho b(A)+\int_{2\epsilon}^{\rho-2\epsilon} b(A,t)\,dt\right|
       \le 30\epsilon+o(1).                                        \tag{5}
\]
Multiply the integral of \(\lambda B\) by \(\rho=\sum t\) and select that part t. For interior t as in (5), removal of t leaves B unchanged and reverses parity. The factor t cancels against \(dt/t\); applying the reflected identity to the remaining partition gives the integral in (5) with the displayed sign.

**Small selected t.** Bound the error separately in each of the two positive measures. If \(t\le2\epsilon\) is minimum, the rest has minimum at least t; (2), (4) and Cauchy–Schwarz bound the integrand against dt by \((1+o(1))\sqrt{t/\epsilon}\) at fixed t. Otherwise select the minimum \(u<t\) also, keeping all remaining parts \(\ge u\); the integrand against \(dt\,du/u\) is bounded by \((2+o(1))\sqrt{u/\epsilon}\). Ties can only increase an upper count. Integrate the latter from 0 to t first. Dominated convergence for these upper bounds follows from \(20/u\) and (4), including when \(u\asymp\sigma\). Thus both measures together cost at most
\[
     10\int_0^{2\epsilon}\sqrt{t/\epsilon}\,dt+o(1)
       ={20\over3}2^{3/2}\epsilon+o(1).
\]

**Large selected t.** For \(t>\rho-2\epsilon\) select instead the unordered list W of **all** other parts of the residual partition. Their sum is \(<2\epsilon\); requiring the final remainder to be a singleton recovers the term exactly. By (3), after removing t the marked factor t cancels its reciprocal and the signed density has modulus at most \(1+2\epsilon/(\rho-3\epsilon)+o(1)<1.01\) against the ordinary free-list measure \(\mathcal N\) whose total-size pushforward is N. This argument includes the empty W. The free-list integral of \(|B(W)|\) over this region is at most
\[
  \left(\tfrac32+\sqrt{80}\right)\epsilon+o(1). 
\]
Indeed the empty W costs \(3\epsilon/2\). Otherwise distinguish its minimum u. The remaining list \(W'\) with parts \(\ge u\) and sum \(\le2\epsilon-u\) has mass \(\le2\epsilon/u\) by \(\omega\le1\) at cutoff u, including the empty list. Also
\[
 \int_{\sum W'\le 2\epsilon-u} |\Delta_u B(W')|^2\,d\mathcal N(W')
   \le 5\epsilon\int |\Delta_u B|^2\,d\mu_{\sigma,5\epsilon}.
\]
Append a unique large part \(5\epsilon-\sum W'>2\epsilon\), invisible to the test. Its reciprocal in the fixed-total integral is at least \(1/(5\epsilon)\). Cauchy–Schwarz and (4) now give \(\sqrt{10u\epsilon}(1+o(1))\) before integrating \(du/u\) to \(2\epsilon\). The two ends cost less than \(30\epsilon+o(1)\) in total. This proves (5).

## 4. From the singleton to the four-part event

Write \(d_A=1-(-1)^{j+1}b(A)\) so \(d_\varnothing=\nu(P)\). By (5)
\[
 \int_{2\epsilon}^{\rho-2\epsilon} d_{A,t}\,dt\le \rho d_A+26\epsilon+o(1).
\]
A possibly negative integrand cannot simply be discarded. Use (3) on the larger of t and \(\rho-t\) as omitted part. The negative part has integral at most \(2\rho\epsilon/(\rho/2-\epsilon)+o(1)<5\epsilon+o(1)\). It follows that
\[
 \int_I(d_{A,t})_+\,dt\le\rho(d_A)_++31\epsilon+o(1).
\]
Here \(I\subset(2\epsilon,\rho-2\epsilon)\). Iterating with **Lebesgue** measure on the marks, \(W=b-a,\ B_0=(1-a)(1-2a)\), gives
\[
 \int_{I^3}(d_{xyz})_+\,dx\,dy\,dz
 \le B_0\nu(P)+31\big(B_0+(1-2a)W+W^2\big)\epsilon+o(1).
\]
The residual \(v=1-x-y-z>b\) on F is largest. Thus \(xyzv\ge a^3(1-3a)\) by moving weight from each smaller coordinate to v until each equals a. The density there is \(1+b(x,y,z)=2-d_{xyz}\) against \(dx\,dy\,dz/(6xyzv)\). Subtracting twice the possible deficit proves (1): after division by \(3a^3(1-3a)\) the two coefficients above are less than 120 and 4400, respectively. [split_constants.py](split_constants.py) checks all the numerical inequalities with rational arithmetic.
