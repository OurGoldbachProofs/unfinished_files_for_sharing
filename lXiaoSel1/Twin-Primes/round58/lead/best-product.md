# R58 · Best independent approximation, including a growing modulus

This uses [exact-count](../correlation/exact-count.md) §§1–5 and [cyclic](cyclic.md), hence the printed Hughes input there. The optimization is over **all product laws** on the observed exterior and the single hidden count (or residue). It is not an independence assertion about the hidden factorization itself.

## 1. The first-order constants

Take the full contiguous hidden interval of exact-count. Write \(s=\log(\log Z/\log U)=(\theta-\alpha)\log\log X\), with \(0<\alpha<\theta<1/2\) fixed. Let \(E=(B,T)\) or just \(T\), and \(M\) the corresponding exterior comparison law there. Let \(J\) be the number of hidden factors counted with multiplicity. For \(d=d(X)\to\infty\) use \(J_d=J\bmod d\), allowing also \(d=\infty\) for no reduction. Write \(p_{s,d}\) for the similarly reduced Poisson law of mean s,
\[
 v(r)=p_{s,d}(r-1)-p_{s,d}(r),\qquad
 b_s=\sum_r|v(r)|,\qquad m_0=\gamma-\log 2,
\]
using the integer line when \(d=\infty\). The letter \(\gamma\) denotes Euler's constant. With distances in TV (one half of absolute mass),
\[
 \begin{aligned}
 {\rm TV}(\mathcal L(E,J_d),M\otimes p_{s,d})&\sim e^{-\gamma} b_s,\\
 \inf_{Q,R}{\rm TV}(\mathcal L(E,J_d),Q\otimes R)
    &\sim\frac{1+\log2-\gamma}{2}\, b_s.                            \tag{1}
 \end{aligned}
\]
The second leading term is attained by \(M\otimes p_{s+m_0,d}\). The first line is unchanged if either or both comparison margins are replaced by the **actual** marginal laws. In particular, for the integer count the two distances are respectively
\[
 \frac{2 e^{-\gamma}+o(1)}{\sqrt{2\pi s}},\qquad
 \frac{1+\log 2-\gamma+o(1)}{\sqrt{2\pi s}} .
\]
The small improvement optimizes independence; a Poisson mean displaced by a constant is enough. This is not the distance to the **uniform** residue law studied in cyclic.

The scaling factor in (1) is as follows, with \(a_d=1-\cos(2\pi/d)\):
\[
 b_s\sim
 \begin{cases}
 (8/d)e^{-a_d s} & d=o(\sqrt s),\\
 d^{-1}\displaystyle\int_0^1|G_c'(u)|\,du
                         &d/\sqrt s\to c\in(0,\infty),\\
 2/\sqrt{2\pi s} &d/\sqrt s\to\infty ,
 \end{cases}                                                        \tag{2}
\]
where \(G_c(u)=\sum_{j\in\mathbb Z} e^{-2\pi^2j^2/c^2}e^{2\pi i j u}\).
In every case \(b_s\ge e^{-o(s)}\) and \(b_s=o(1)\). The passage to general sequences in (1) is by subsequences of \(d/\sqrt s\).

## 2. A rank-one signed measure, relative to its own small scale

Let \(D_s\) be the sum of points of a Poisson process on \((e^{-s},1]\) of intensity \(dy/y\), with count \(J_s\), and put \(\nu_s=\mathcal L(D_s)\). Use the limit density f and signed density g of exact-count §5:
\[
 g(x)=\int_0^1(f(x-y)-f(x))\,dy/y,\qquad
 f=e^{-\gamma},\quad g=e^{-\gamma}\log x\quad (0<x<1),\qquad
 g\ge0\quad(x>1).
\]
They have \(\int f=1,\int g=0,\|g\|_1=2e^{-\gamma}\). We will show
\[
 \begin{split}
 \mathcal L(D_s,J_s\bmod d)-\nu_s\otimes p_{s,d}
              &=g(x)\,dx\otimes v+o_{\|\cdot\|_1}(b_s),\\
               p_{s+m_0,d}-p_{s,d}&=m_0v+o_{\|\cdot\|_1}(b_s).
                                                                    \tag{3}
 \end{split}
\]
For \(d\gg\sqrt s\) the first assertion follows at once from exact-count §§4–5. Its low Poisson parameter is \(s-3\log s\); moving it to s in the first difference costs \(O((\log s)/s)\) because the derivative of the first difference is the second difference, of norm at most \(2/t\) at parameter t. The same bound for the second derivative of \(p_{t,d}\) gives the second assertion by Taylor. Reduction modulo d is contractive in absolute mass. Here \(b_s\asymp1/\sqrt s\) in either large-d limit by §3 below.

For \(d=o(\sqrt s)\) an absolute error of order \(1/s\) may be much too large. Define the analytic family of complex measures
\[
             \nu_{z,s}=e^{(1-z)s}\mathbb E[z^{J_s}\delta_{D_s}].
\]
For each finite s the defining Poisson series is entire in absolute mass. On \(|z-1|\le1/8\) these measures are bounded in absolute mass **uniformly in s**. Here are details of the cancellation that gives this bound. For \(n\) a nonnegative integer the density part of \(\nu_{z,n}\) has variation
\[
          \ll (1+n)\exp((1/8+|z|-\Re z)n).
\]
Indeed in (3)–(4) of exact-count take log-unit bands instead of ratio two (the identical estimate holds for ratio e). On the band \((a_i,b_i]\) multiply its term by \(e^{(1-z)n}z^{1+J^{(i)}}\); taking absolute values costs at most
\(C e^{(1-\Re z)n}\max(1,e^{(|z|-1)n})\). The asserted bound follows since \(1-|z|\le1/8\). The atom costs \(e^{-n\Re z}\). Adding the strip \((e^{-n-u},e^{-n}]\), \(0\le u\le1\), convolves this measure with a complex measure of mass one, absolute mass \(O(1)\) and first absolute moment \(O(e^{-n})\), directly by the Poisson series. The BV translation inequality and the atom bound thus give a summable bound
\[
            \|\nu_{z,n+u}-\nu_{z,n}\|_1\ll(1+n)e^{-n/2}.
\]
This proves uniform boundedness. Cauchy's inequality and the derivative at 1 now imply, for \(|z-1|\le1/16\),
\[
 \nu_{z,s}-\nu_s
          =(z-1)\{g(x)\,dx+O_{\|\cdot\|_1}((1+s)^2e^{-s})\}
                          +O_{\|\cdot\|_1}(|z-1|^2).                \tag{4}
\]
Indeed the derivative is \(\mathbb E[(J_s-s)\delta_{D_s}]\), evaluated in exact-count §5.

Use \(z_j=e^{2\pi i j/d}\), \(-d/2<j\le d/2\). For other unit-circle z we have the simple bound
\[
          \|\mathbb E[z^{J_s}\delta_{D_s}]\|_1
                     \ll(1+s)^2e^{-\min(1,1-\Re z)s}
\]
To see the cancellation, expand at the cutoffs \(n,n+u\) as above. The variation of the normalized density is now \(O((1+n)e^{(1-\Re z)n})\) and the normalized atom has absolute mass \(e^{-n\Re z}\). Summing the strip differences gives the displayed estimate.

Inverting all nonconstant frequencies, the coefficient of the first line of (3) is \(e^{(z_j-1)s}(\nu_{z_j,s}-\nu_s)\). The coefficient of v is \((z_j-1)e^{(z_j-1)s}\). The \(\ell^1\) error after inversion is at most the sum of the coefficient errors. With \(b=s/d^2\to\infty\), at the frequencies of (4) we use
\[
 \sum_{1\le|j|\le d/2}|z_j-1|^l e^{-s(1-\Re z_j)}
                 \ll_l d^{-l}e^{-a_ds}\quad (l=1,2).
\]
Indeed the ratio of all terms with \(|j|\ge2\) to \(d^{-l}e^{-a_ds}\) is \(O_l(\sum_{j\ge2}j^l e^{-(8j^2-2\pi^2)b})=o(1)\). The other frequencies contribute \(O(d(1+s)^2e^{-c_0s})\) for a fixed \(c_0>0\). This proves the first expansion up to \(o(d^{-1}e^{-a_d s})\); the second follows by expanding \(e^{m_0(z_j-1)}-1\) with the same frequency bounds.

## 3. Scale and signs of a cyclic first difference

In all the cases of (2) we also have
\[
             \sum_r p_{s,d}(r)\operatorname{sgn}v(r)=o(1),          \tag{5}
\]
where the sign at a zero can be set to zero.
For \(d=o(\sqrt s)\), the pair \(j=\pm1\) in the inverse transform of v gives a cosine with amplitude \(2|z_1-1|e^{-a_ds}/d\); the remaining terms are uniformly little-oh of that amplitude by the preceding sum. Uniform-in-phase Riemann sums give mean absolute cosine \(2/\pi\), proving (2), and vanishing average sign (discard a small neighborhood of its two zeros first). Also \(p_{s,d}(r)=(1+o(1))/d\) uniformly here.

At \(d/\sqrt s\to c\in(0,\infty)\), the same Fourier series give, uniformly in r with \(u=(s-r)/d\),
\[
          d p_{s,d}(r)=G_c(u)+o(1),\qquad
          d^2 v(r)=G_c'(u)+o(1).
\]
Here \(d(z_j-1)\to2\pi i j\) for fixed j, and a constant times \((1+|j|)e^{-c_1j^2}\) dominates both series. The nonzero real analytic periodic derivative has finitely many zeros per period. Now integrate its absolute value, or its sign against the even \(G_c\), to obtain (2) and (5).

If \(d\gg\sqrt s\) with \(d/\sqrt s\to\infty\), on the line \(v(j)=(j-s)p_{s,\infty}(j)/s\), and \(\|v\|_1=2\max_jp_{s,\infty}(j)\). For fixed \(A>1\), the integers \(|j-s|\le A\sqrt s\) occupy distinct residues eventually. The omitted absolute mass is at most \(1/(A\sqrt s)\) by the second central moment; their omitted Poisson probability is at most \(1/A^2\). On the central interval outside \(|j-s|<\delta\sqrt s\), any sign change after folding therefore affects probability at most \(1/(A\delta)\), by comparison with \(|v(j)|\ge\delta p_{s,\infty}(j)/\sqrt s\). Let A tend to infinity, then \(\delta\) to zero and use the Poisson central limit theorem. This proves (5), and Stirling gives (2).

## 4. Discrete transfer and optimization over both marginals

By exact-count (2) and (4)–(5), for **any** probability vector R on the residues, the distance to \(M\otimes R\) differs from the corresponding continuous sum-and-count distance to \(\nu_s\otimes R\) by \(O(e^{-s}(1+\log\log X)^{A_0})=o(b_s)\). Indeed grouping the count indices and multiplying the sum density by R costs no extra summed variation. The same passage holds for bounded tests which are arbitrary in the residues and are step functions with a single fixed threshold in \(x_t=\log(X/t)/\log Z\). This is quadrature of the sampled densities, **not** a TV identification of a discrete coordinate with a continuous one. Both actual margins are within \(o(b_s)\) of their references M and \(p_{s,d}\) by the same argument (or summation before taking norms).

The first line of (1) follows by (3). Taking \(R=p_{s+m_0,d}\) and \(Q=M\) gives the upper bound in the second line, with coefficient \(\frac12\|g-m_0f\|_1\), by (3) and exact-count §5. To evaluate that norm take
\[
                 A(x)=\operatorname{sgn}(x-e^{m_0}).
\]
As \(e^{m_0}=e^\gamma/2<1\), we have \(\int A f=0\) and \(A=\operatorname{sgn}(g-m_0 f)\) almost everywhere on the positive axis. Thus
\[
      \int A g=\|g-m_0 f\|_1=1-m_0:
\]
the negative part of \(g-m_0 f\) has mass
\(e^{-\gamma}\int_0^{e^{m_0}}(m_0-\log x)\,dx=1/2\), and its signed mass is \(-m_0\).

Finally it suffices to consider competitors within \(O(b_s)\) of the true joint law, since the upper bound has that size. Their own two marginals must then be within \(O(b_s)\) of M and \(p_{s,d}\). Under the true law the test
\[
                 A(x_T)\operatorname{sgn}v(J_d)
\]
has mean \((1-m_0)b_s+o(b_s)\) by (3) and the single-threshold quadrature above, since \(\nu_s=f\,dx+O_{\|\cdot\|_1}((1+s)e^{-s})\). Under any such independent competitor its mean factors as \(O(b_s)\cdot o(1)\), by (5) and the balanced choice of threshold. Dividing the difference by two proves the matching lower bound. This also explains why optimizing both arbitrary marginals at once gives no further first-order gain.
