# A logarithmic error budget with no prescribed bad frequencies

12 December 2026. C1 and C3. Paper deduction from the [two-derivative identity](small-box.md), [its independent audit](../audit-ratios.md), and the [fixed-dilation estimates](../audit-dilation.md). Uses primitive Dirichlet GRH including the conductor-one case and the ordinary upper-bound sieve. The proposed bound on the actual errors is **open**. Neither a priority claim nor a formal verification.

## 1. A test on one real variable

Keep $B$ sufficiently large and fixed, the concentrated $W$ of [version 2](../short-spectrum-v2.md), $L=\log N$, $\ell=\log L$, $\eta=1/L$, $\alpha=2/L$, $T=B+\log(8\ell)$ and the same divisor cutoff $R$. In [the ratios notation](small-box.md#1-result-and-application) put
\[
 s=\tfrac12+\eta+ix,\quad t=\tfrac12+\eta+i(u-x),\quad z=\alpha+iu,\qquad
 f_N(u)=\frac{1-2^{-z}}{2(2\pi)^2}
 \int_{\substack{|x|\le T\\|u-x|\le T}}
 W^*(s)W^*(t)\frac{2D-k_0U}{d}\,dx .
\]
In particular $f_N=0$ outside $[-2T,2T]$. The determinant singularity is removable in this product near $z=0$. Keep complex phases in this inner integral. No bound on individual characters or separate conductors is imposed. Define
\[
 b_N(\epsilon)=\int_{\mathbb R}\log^+\!\left(
                 \frac{(1+u^2)|f_N(u)|}{\epsilon}\right)du ,
 \qquad \log^+(0)=0.
\]

**Claim.** There are fixed $\epsilon_B,c_B>0$ such that, for each sufficiently large even $N$,
\[
 b_N(\epsilon_B)\le c_B\quad\Longrightarrow\quad
 r_2(N)\gg_B\frac{N^2}{\varphi(N)L^2}.                              \tag{1}
\]
Here $r_2$ counts ordered prime pairs. A miss therefore forces a positive logarithmic budget. The location, number and shapes of exceptional frequency intervals need not be specified in advance. For example, if $(1+u^2)|f_N|\le\epsilon_B$ off any measurable set of length $o(1/\ell)$, the remaining values cost $o(1)$ because the crude bound in the box is $L^{O(1)}$ by (5) of the two-derivative calculation. A fixed small multiple of $1/\ell$ works as well. More generally a level of height $e^j$ times the tolerance costs its length times $j$. This is a sufficient input. A uniform small constant for the original derivative errors would more than cover it, but no corresponding estimate follows from a zero-location assertion here.

## 2. A one-sided Fourier norm, using all multiples explicitly

Write $f^\infty_N$ for the same function using the full $x$-line, with no restriction on $u-x$ and with the same conductors. Use
\[
 H(v,w)=W(v)W(w)-2W(2v)W(2w),\quad F_H(k)=\int_0^k H(v,k-v)\,dv ,
\]
\[
 \mathscr D(\tau)=
 \frac{\varphi(N)}{N^2}\sum_{\substack{m,n\ge1\\N\mid m+n\\(mn,N)=1}}
 \Lambda(m)\Lambda(n)e^\tau H(e^\tau m/N,e^\tau n/N),\qquad
 \mathscr P(\tau)=\frac{\varphi(N)}N\sum_{k\ge1}\mathfrak S(kN)F_H(e^\tau k).
\]
This two-term choice has transform $(1-2^{-z})W^*(s)W^*(t)$. For fixed $B$ one has
\[
 \mathscr P(0)\ge c_1 B,\qquad
 \mathscr D(0)\le C_1+C_2 B^2\frac{\varphi(N)L^2}{N^2}r_2(N)+o_B(1),
 \qquad
 |\mathscr P(\tau)|+|\mathscr D(\tau)|\ll_B e^{-1.04\tau}
 \quad(\tau\ge0).                                                   \tag{2}
\]
The first two constants $c_1,C_1$ can be taken independent of large $B$. For the decisive term $k=1$ the positive $F(1)$ is $\gg B$ and the dilation by 2 costs $O(1)$. For the remainder at zero apply [the estimate (3)](../dilation-filter.md#2-why-the-arithmetic-sign-is-affordable) separately to the two terms. For general $\tau\ge0$ at least one scaled argument is $\ge e^\tau k/2$, giving $O_B(e^{-1.04\tau}k^{-2.04})$ after including the factor $e^\tau$. Both sums cost at most the convergent series $\ll_B e^{-1.04\tau}\sum k^{-1.04} k/\varphi(k)$ by the same upper sieve and local bounds.

The critical additional assertion is
\[
 g(\tau)=\int_{\mathbb R}N^{\alpha+iu}f^\infty_N(u)e^{-iu\tau}\,du,\qquad
 g(0)=\mathscr D(0)-\mathscr P(0)+o_B(1),\qquad
 \int_0^\infty|g(\tau)|^2d\tau\le C_B^2 .                           \tag{3}
\]
Only the positive time half-line is needed. A trivial full Fourier norm bound would be much too expensive. All formulae below use the actual signed pair sum and no lower-bound sieve.

To check (3), insert [identity (5)](small-box.md#3-two-derivatives-with-a-power-saving-correction). For each of the two terms in $1-2^{-z}$ move the physical scale to $X=N e^{-\tau}$ or $X=N e^{-\tau}/2$. The factor $e^{-iu\tau}$ rather than $e^{-z\tau}$ introduces $e^{\alpha\tau}$. The integrated first-derivative corrections are $O_B(N^{-0.495+o(1)})$ uniformly for $\tau\ge0$, by shifting one line to 1.005 as in that identity. The extra factor on the shifted line has modulus at most one.

* For $0\le\tau\le L/2$, the actual $A_q^-$ terms give $e^{\alpha\tau}\mathscr D(\tau)$ minus $e^{(\alpha-1)\tau}(1-2^{-1})$ with error $O_B(L^{-3+o(1)})$. Indeed the character transforms at $X$ normalized by $\sqrt X$ are $O_B(L\ell)$ for nonprincipal primitive characters. Appending omitted conductors costs $O_B(L^2\ell^2\sum_{r\mid N,r>R}1/r)=O_B(L^{-3+o(1)})$ by the earlier Rankin bound. Restoring the imprimitive Euler factors costs $O_B(L/\sqrt X)$ per normalized transform by summing powers of primes dividing $N$, hence is negligible here. Orthogonality gives the displayed sum after adding the principal, whose normalized transform is $\sqrt X+O_B(L)$ by the smooth explicit formula. The factor $e^{\alpha\tau}$ is at most $e$ in this range.
* For $L/2\le\tau\le L^2$ shift both lines for the retained **actual** $A_q^-$ to 1.005. Primitive orthogonality bounds the double logarithmic derivative sum there by $O(\tau_0(q))$, with $\tau_0$ the divisor function. Indeed each divisor $d'\mid q$ contributes at most
\[
 \varphi(d')\sum_{j\ge1}\sum_{m+n=jd'}(\log m)(\log n)(mn)^{-1.005}\ll1.
\]
Split at $m=n$, sum the smaller coordinate absolutely and use $d'^{-0.005}\log(2d')\ll 1$. Coprimality restrictions may be dropped after taking absolute values. Thus the total is $O_B(N^{-1+o(1)}e^{\alpha\tau}(N e^{-\tau})^{1.01})\le N^{-0.495+o(1)}$. No uniform approximation by imprimitive characters at small $X$ is needed.
* On $0\le\tau\le L^2$ the explicit model $M_q^-$ terms give $e^{\alpha\tau}\mathscr P(\tau)-e^{(\alpha-1)\tau}(1-2^{-1})+O_B(L^{-3+o(1)})$. The discarded $\Delta(q)$ terms and conductor errors are estimated on the original lines where the new phase is unimodular. For the rest [the same Mellin inversion](small-box.md#2-reduction-to-the-signed-logarithmic-derivatives) inserts $(1-2^{-z})e^{(\alpha-z)\tau}$ in the integral with the undilated convolution. In the subtracted conductor-one term the residue is exactly the displayed exponential, and the shifted error is $O_B(N^{-3/4}e^{-(1/4-\alpha)\tau})$. The original strip and vertical decay still apply.
* For $\tau>L^2$, in (5) move **both** original lines to $1/2+2/L$. The resulting extra multiplier has modulus $e^{-2\tau/L}$. The local log-derivative, finite Euler product, gamma and Mellin bounds of [the two-point test](small-box.md) are polynomial in $L$ after integration on the new lines. No poles are crossed since $\Re z$ stays positive and below one. This gives an integrable squared tail $O_B(L^{O(1)}e^{-4L})$ after integration.

Together with (2), this proves (3). The error uniform on $[0,L^2]$ contributes $o(1)$ in $L^2$ norm. The estimates off the short box in the two-derivative calculation also give $\|f_N-f^\infty_N\|_1=o_B(1)$, since $|1-2^{-z}|\le2$ there.

## 3. Choosing an analytic multiplier after seeing the error

Let $b=b_N(\epsilon)$ and let $h(v)$ denote the nonnegative integrand defining $b$. It has compact support and is integrable. For $\delta>0$ set
\[
 A_\delta(u)=\exp\!\left(-\frac1\pi\int_{\mathbb R}
                   \frac{h(v)}{\delta+i(u-v)}\,dv\right).
\]
This has modulus at most one, tending to $e^{-h(u)}$ at Lebesgue points as $\delta\downarrow0$ by the Poisson approximate identity. There is an inverse kernel supported on $\tau\ge0$ with
\[
 A_\delta(u)-1=\int_0^\infty a_\delta(\tau)e^{-iu\tau}\,d\tau,\qquad
 \|a_\delta\|_2^2\le b/\pi .                                         \tag{4}
\]
Indeed the expression inside the exponential before the minus sign is the transform of $1_{\tau\ge0}e^{-\delta\tau}\pi^{-1}\int h(v)e^{iv\tau}dv$. This is in $L^1\cap L^2$ for each $\delta>0$, so the exponential series in convolution gives the representation in both spaces. For the bound let $F$ denote that transform. The identity $|1-e^{-F}|^2\le2\Re(1-e^{-F})$ holds as $\Re F\ge0$. Integrate the real part on symmetric intervals. The linear term tends to $\int\Re F=b$. For $n\ge2$, $\int F^n du=0$ by closing in the lower half-plane, where $F$ is analytic and $O_{h,\delta}(|u|^{-1})$ at infinity. The sum for $n\ge2$ is dominated by a constant times $|F|^2$ at each fixed $\delta$. Thus Plancherel gives (4). No boundary $L^1$ assumption on the inverse kernel is made.

Multiply the full integrand in (3) by $A_\delta$. Fubini at fixed $\delta$ and Cauchy on the positive half-line bound the change at zero by $C_B\sqrt{b/\pi}$. On the other hand the filtered integral itself has limiting upper bound in absolute value at most
\[
 e^2\int |f_N(u)|e^{-h(u)}du+o_B(1)\le e^2\pi\epsilon+o_B(1)
\]
by dominated convergence of the **modulus** and the short-box truncation. Consequently
\[
 \boxed{|\mathscr D(0)-\mathscr P(0)|
 \le C_B\sqrt{b_N(\epsilon)/\pi}+e^2\pi\epsilon+o_B(1).}              \tag{5}
\]
Take $B$ fixed with $c_1B>4(C_1+1)$, then choose $c_B,\epsilon_B$ small enough that the first two terms sum to less than $c_1B/2$. Equations (2) and (5) prove (1). This comparison controls the loss on the actual target line, although the multiplier is designed from the spectral error.

## 4. What remains

This test does not follow simply by knowing that the exceptional frequencies have measure tending to zero. They could have total logarithmic cost of order one or more. It tolerates tall, scattered exceptions without knowing where they are. In particular it does not show that the budget is small for any prescribed exceptional modulus. It may force additional regularity of other dilates, making the hypothesis stronger than the original single signed inequality. An independent estimate on the actual data or an obstruction is needed before using it as a route to a proof.
