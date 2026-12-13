# R60b · Exact two- and three-class costs for the modular exterior

This is a classical-input companion to [half-information §§1–4](half-information.md) with the same symbols. In particular \(\epsilon=W/V,\ W=L^\alpha,\ V=L^\theta,\ 0<\alpha<\theta<1\). Keep the **entire B**, and observe \(T\bmod q\) together with its size on any partition as there, now with maximum width \(o(\epsilon)\) in \(x_T=\log(X/T)/V\). For absolute clarity, this extra mesh assumption means that the bin uncertainty in \(\log T\) is \(o(\log U)\). The allowance for q and its exceptional set is unchanged.

## 1. Statement and constants

Let \(a_0=e^{-\gamma}\), where \(\gamma\) denotes Euler's constant, and put
\[
 b_{j,d}(u)=\sum_{\substack{k\ge1\\k\equiv j\ (d)}}
       \frac{(1_{(1,\infty)}(v)/v)^{*k}(u)}{k!},
 \qquad c_d=1+\frac{a_0^2}{2}+
       \sum_{j\bmod d}\int_1^\infty
                    (b_{j,d}(u)-a_0/d)_+\,du .                       \tag{1}
\]
The convolution is in the sum variable; it is a finite sum on each compact interval. Then for \(d=2,3\),
\[
 \begin{split}
 D_d(q,\mathcal P)&=(c_d+o(1))\epsilon,\qquad
                 D_d\ge(c_d-o(1))\epsilon,\\
 c_2&=1+a_0+a_0^2/2=1.71907\ldots,\\
 c_3&\ge\log 3+\gamma+a_0/3+a_0^2/2+\log 2-a_0>2.15.                \tag{2}
 \end{split}
\]
Here \(D_d\) without arguments uses the **unrestricted** exterior. Its inequality follows by projection, for instance at \(q=1\). In parallel, the optimal success probability for predicting \((-1)^J\) from the displayed modular and size information and B is \(1/2+\epsilon+o(\epsilon)\); this also gives a lower bound for the full-information optimum. None of this proves a matching upper bound for an observer given the exact T.

The three addends in (1) have different origins: no hidden point; a translation effect on the region \(x_T>1\); and the discrepancies at the lower edge \(x_T=O(\epsilon)\). Keeping B is essential to our separation of the first two payments.

## 2. Signed laws except at count zero

Use the discrete weights \(w_t\) and the finite-cutoff densities \(f_z\) in [half-information §3](half-information.md); to show the dependence on \(\epsilon\) write these densities here as \(g_{z,\epsilon}\). For \(z=1\) abbreviate \(g_\epsilon=g_{1,\epsilon}\). Write
\[
       F_\epsilon=\epsilon\delta_0+g_\epsilon(y)\,dy.
\]
Let f be the density of the sum D of a Poisson process of intensity \(dv/v\) on \((0,1]\). Its law is \(F_\epsilon*\nu_\epsilon\) where \(\nu_\epsilon\) is the law of \(\epsilon D\), independent of the truncated sum. Indeed the process splits at \(\epsilon\); convergence follows from finite mean \(\mathbb E D=1\). There is no atom, since the maximum point is uniform on \((0,1]\) and the sum divided by this point has the independent law of \(1+D\) by the exponential spacing on the log scale. In particular
\[
 f(y)=\mathbb E\big[(1+D)^{-1}1_{\{0<y\le1+D\}}\big],
 \qquad f(y)=a_0\quad(0<y\le1).
\]
For the value of the constant, compare the Laplace transform
\(\exp\int_0^1(e^{-tv}-1)\,dv/v\sim e^{-\gamma}/t\) as \(t\to\infty\), as in [R58 exact-count §5](../../round58/correlation/exact-count.md). Hence f is nonincreasing on the positive half-line and of bounded variation on the real line, extended by zero on the negative half-line. The point-marking identity \(y f(y)=\int_{(y-1)_+}^y f(v)\,dv\) follows either directly from the process or from the Laplace transform. In particular \(f'=-f(y-1)/y\) on \(y>0\), a.e., with f locally absolutely continuous there. We take \(f'=0\) on the nonpositive side when writing ordinary derivatives.

The bounded variation of \(g_\epsilon\) from half-information (7) and \(\mathbb E D=1\) imply
\[
                          \|g_\epsilon-f\|_1\ll\epsilon              \tag{3}
\]
by translation in the convolution formula, including the mass of the atom. Apply half-information (8) for **ordinary T** using the smaller auxiliary lower endpoint \(\exp(L^{\alpha/2})\), for which the cutoff ratio is \(o(\epsilon)\) and T and \(w_t\) are unchanged. By (3) with that smaller ratio, and quadrature (6) there,
\[
               \sum_t|\Pr(T(N)=t)-w_t f(x_t)|=o(\epsilon).          \tag{4}
\]

On the shifted-prime side work with the positive model after (2) of that file. The transfer to any stated coarsening costs \(o(\epsilon)\), also with the indicator of \(J\ge1\) or \(J=0\) inserted. Model mass is \(1+o(\epsilon)\), for example by the same transfer with \(q=1\). **Separate and keep** the mass with \(J=0\); it is \(\epsilon+o(\epsilon)\) by the full small-table calculation in [R59 conditional §2](../../round59/lead/conditional.md), which uses only \(Z^{O(\ell)}=X^{o(1)}\) here. Equivalently it follows by subtracting the nonempty approximation below from total mass.

For \(J\ge1\) all the costs of half-information (5) are \(o(\epsilon)\), since that proof then pays no empty-window error. Keep the shift by \(\log b\), abbreviating \(r_b=\log b/W\); removing just \(\log(u/X)/V\) costs \(O(1/V)=o(\epsilon)\) by (6)–(7) there. Thus on this part the Fourier-inverted model mass at \((b,t,j)\) is, in total absolute error \(o(\epsilon)\),
\[
     \pi_b w_t\, A_{j,\epsilon}(x_t-\epsilon r_b),\qquad
     A_{j,\epsilon}(y)=\frac1d\sum_{z^d=1}z^{-j}g_{z,\epsilon}(y).
                                                                        \tag{5}
\]
These are nonnegative densities in y. They vanish below \(\epsilon\). On \(0<y\le1\) the density is exactly \(b_{j,d}(y/\epsilon)\), by the Poisson expansion (values at endpoints can be specified by one-sided limits; finitely many changes here cost arbitrarily little by (6) of half-information).

We use the following uniform facts about \(r_b\) sampled from \(\pi\):
\[
                       r_b\Rightarrow D,\qquad
                        \mathbb E_\pi r_b^2\ll1 .                    \tag{6}
\]
Indeed the forced part contributes at most \((\log m)/W=o(1)\). By the explicit independent exponents in R56 exterior §1, all remaining expectations at primes l are \(O(1/l)\), and the second moments are \(O(1/l)\). Mertens' estimate for \(\sum_{l\le U}(\log l)/l\) gives the bound and expected weight \(O(\eta)+o(1)\) below \(U^\eta\), for fixed \(\eta>0\). Above it all the exponent laws differ from independent Poisson counts with means \(1/l\) by summed TV \(O(1/U^\eta)\), and their rescaled log intensity tends to \(dv/v\) on \((\eta,1]\) by the prime number theorem. Letting \(\eta\downarrow0\) proves (6).

It follows that
\[
 D_d(q,\mathcal P)
    =\epsilon+\mathbb E_\pi\sum_{j\bmod d}
       \int_{\mathbb R}\big(A_{j,\epsilon}(y-\epsilon r_b)-f(y)/d\big)_+dy
       +o(\epsilon).                                                   \tag{7}
\]
To see this rigorously, the empty-window mass is in cells intersecting
\(|x_t-\epsilon r_b|\le C_h/V\). The aggregate comparison mass in those cells is \(o(\epsilon)\) by (4) and quadrature (6) of half-information: every such cell lies within \(C_h/V+o(\epsilon)\), **over all classes combined**. Thus adding the nonnegative empty mass contributes its full value up to \(o(\epsilon)\) to the sum of positive parts. For the rest, use (4)–(5); the cost of summing by class and cell before taking positive parts is \(o(\epsilon)\) by the bounded-variation oscillation argument of half-information §4 with the smaller mesh. Quadrature then gives the stated integral. No lower tail of the integrand is missing. At the upper end \(y>L/(2V)\), the tails of f and of the unshifted point sum are exponentially small there since \(\mathbb E e^D<\infty\). The exceptional b with \(r_b>L/(4W)\) have probability \(O((W/L)^2)=o(\epsilon)\) by (6). This proves (7).

## 3. Interior and lower-edge payments

First record the unsigned expansion, for each fixed \(R>0\):
\[
 \sup_{0\le r\le R}\|
  g_\epsilon(\cdot-\epsilon r)-f-\epsilon(1-r)f'
          \|_{L^1((1,\infty))}=o(\epsilon).                         \tag{8}
\]
Indeed on \((1/2,\infty)\) the derivative measure of \(g_\epsilon\) satisfies
\[
 y\,dg_\epsilon(y)=
 [g_\epsilon(y-\epsilon)-g_\epsilon(y-1)-g_\epsilon(y)]\,dy
                  -\epsilon\delta_1 ,
\]
for \(\epsilon<1/2\), by differentiating the marking identity of half-information (7); the lower jump is outside the range. Hence
\(\|dg_\epsilon-f'\,dy\|_{(1/2,\infty)}=O(\epsilon)\) by the bounded variation, (3) and the formula for \(f'\). Integrating the translated derivative measures over \([0,\epsilon r]\), and using translation continuity of \(f'\) in \(L^1\), gives
\(g_\epsilon(\cdot-\epsilon r)-g_\epsilon=-\epsilon r f'+o(\epsilon)\) in the norm of (8), uniformly for bounded r. Average first with \(r=D\), allowed since the norm divided by \(\epsilon\) before subtracting the linear term is \(O(r)\) by global bounded variation. The omitted atom in \(f=g_\epsilon*\nu_\epsilon+\epsilon\nu_\epsilon\) costs \(o(\epsilon)\) on \((1,\infty)\) since \(\Pr(\epsilon D>1)=o(1)\). This gives \(g_\epsilon-f=\epsilon f'+o(\epsilon)\) there, proving (8).

For every nontrivial \(z^d=1\) here, \(H_z(u)\to0\) by half-information §3. Improve that note's \(O(\epsilon)\) tail for \(g_{z,\epsilon}\) to \(o(\epsilon)\): for almost every \(1<y<2\), the part of the point-marking integral with \(v\le1\), divided by \(\epsilon\), tends to zero. It is the difference of \(H_z\) at two endpoints tending to infinity, times z. Bounded convergence and the same \(\log2\) contraction apply. Also \(H_z'(u)\to0\), so translating by \(\epsilon r\) with bounded \(r\ge0\) still costs only \(o(\epsilon)\) on this tail. Thus for each residue, on \(y>1\) the integral in (7) contributes
\[
                 \frac{\epsilon}{d}(r_b-1)_+\,a_0+o(\epsilon)
\]
uniformly for bounded \(r_b\), because \(f'\le0\) and \(\int_1^\infty |f'|=a_0\). Globally, a bound \(O(\epsilon(1+r_b))\) on the entire positive-part integral follows from (3), BV and the nontrivial \(O(\epsilon)\) full \(L^1\) estimates of half-information §4. Consequently (6) permits averaging the compact-range expansion, with error \(o(\epsilon)\) after letting the compact range increase. Since
\[
      \mathbb E(D-1)_+=\mathbb E(1-D)_+=\int_0^1(1-y)a_0\,dy=a_0/2 ,
\]
the tail gives exactly the second addend in (1) after scaling.

For \(0<y\le1\), the integrand's positive part vanishes before \(y=\epsilon(1+r_b)\), and thereafter its integral is exactly
\[
            \epsilon\int_1^{1/\epsilon-r_b}
                          (b_{j,d}(u)-a_0/d)_+\,du,
\]
interpreted as zero when the upper limit is below one. The integral converges at infinity: the \(H_z'\) for nontrivial z are absolutely integrable by half-information §3, and \(H_1'-a_0\) is integrable by §4 below. Thus for bounded \(r_b\) it tends after scaling to the integral in (1); integrate in b as before. This proves the first line of (2).

## 4. Simplification at parity, and a three-class lower bound

Put \(\rho=H_{-1}\), \(\omega=H_1'\) on \((1,\infty)\). These functions need only the elementary delay identities from [R59b (2)](../../round59/correlation/low-scales.md). In particular \(\rho=1\) on \([0,1]\) and
\[
  -u\rho'(u)=\rho(u-1),\qquad
        u\rho(u)=\int_{u-1}^u\rho(v)\,dv\quad(u>1).
\]
The second follows by differentiating both sides and comparing at one. Hence \(\rho>0\) (a first zero is impossible), \(\rho\) is decreasing above one, and \(-\rho'(u)\ge\rho(u)\) there. Also \(\omega=1/u\) on \((1,2)\), and for \(u>2\),
\[
      u|\omega'(u)|=|\omega(u-1)-\omega(u)|
                 \le\int_{u-1}^u|\omega'(v)|\,dv .
\]
On \(1<u<2\), \(1/u^2\le1-\log u=\rho(u)\) by checking the two endpoints and the unique interior maximum of the difference. Thus
\(|\omega'|\le\rho\) a.e. above one: on \(u>2\) the positive excess is bounded by the integral of that excess from 2 to u, hence vanishes. Therefore \(\omega\) has a limit at infinity. It is \(a_0\), since \(g_\epsilon(y)=\omega(y/\epsilon)\) on \(\epsilon<y\le1\) and (3) holds. In particular
\[
       |\omega(u)-a_0|\le\int_u^\infty\rho(v)\,dv
                          \le\rho(u)\le-\rho'(u)\quad(u>1).
\]
It follows that \(b_{1,2}=(\omega-\rho')/2\) is always at least \(a_0/2\), and \(b_{0,2}=(\omega+\rho')/2\) never exceeds it, up to immaterial point values. Since \(H_1(u)=(u+1)\omega(u+1)=a_0(u+1)+o(1)\),
\[
       \int_1^\infty(\omega-a_0)=2a_0-1,\qquad
       \int_1^\infty(-\rho')=1.
\]
This proves the exact \(c_2\). For the parity prediction claim, the signed measure with weight \((-1)^J\) has absolute mass \(\epsilon+o(\epsilon)\) at the empty cells and \(\epsilon+o(\epsilon)\) from the nonempty density on \(y-\epsilon r_b\in(\epsilon,1]\), by the last integral. The rest is \(o(\epsilon)\) by §3. The cell approximation in §2 applies equally to absolute values. Optimal success is one half plus one half this total absolute mass.

For \(d=3\) use \(b_{1,3}(u)\ge1/u\) on \(1<u\le 3/a_0\), and independently \(b_{2,3}(u)\ge\log(u-1)/u\) on \(3<u<6\), by the twofold convolution. The latter lower estimate is at least \((\log2)/3\) throughout that interval (its derivative changes sign at most once, from positive to negative). Integrating and using (1) gives the stated bound. The payments may overlap in size because the residue labels are distinct.
