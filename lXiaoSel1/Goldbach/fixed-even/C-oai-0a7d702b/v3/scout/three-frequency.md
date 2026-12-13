# A signed three-frequency bound for the corrected window

12 December 2026. Increment to [short-spectrum-v2.md](../short-spectrum-v2.md), source SHA-256 3d1c3fcef81977eb51b099af5a26bf8eb1b33be972818cc6bf053dd8078c85c2. This paper argument assumes the V2 smooth explicit formula estimates under Dirichlet GRH. It does not prove the required signed lower bound for the truncated zero statistic. Independent review is pending.

## Fixed V2 parameters

Retain V2 notation. Write $L=\log N$, $\ell=\log L$ and fix $B$ as in that note. The absolute contribution of the terms with $m+n=jN$, $j\ge3$, in $B_N$ is
\[
 \gg_B \frac{L^{-3(\pi-3)/2}}{\ell}.
\]
Here $3(\pi-3)/2=0.21238898\ldots$. This uses $K=C_B L^3$ with a sufficiently large **fixed** $C_B$. The key is to minorize the oscillatory weight with a signed function whose Mellin transform is a sum of three translates of one rapidly decreasing function. No sum over a partition of the interval is needed.

Take $g_0\in C_c^\infty((1,2))$, $0\le g_0\le1$, $\int g_0>0$. Put
\[
 \tau_0=\tfrac12\log(K/a),\quad
 \phi(\tau)=\tau\log(2/b)+\arg\Gamma(1+i\tau),\quad
 \phi_0=\phi(\tau_0),\qquad \omega=\tfrac12\log(2\tau_0/b).
\]
Choose a continuous argument at positive heights. The [digamma asymptotic](https://dlmf.nist.gov/5.11#E2) gives $\phi'(\tau)=\log(2\tau/b)+O(1/\tau)$. Integrating over the bounded interval implies
\[
 \phi(\tau_0+\tfrac12\log u)=\phi_0+\omega\log u+O_B(1/\tau_0)
 \qquad(1\le u\le2).
\]
Set
\[
 h_K(u)=g_0(u)\big(\sin^2(\phi_0+\omega\log u)-\tfrac14\big).
\]
Its integral tends to $\tfrac14\int g_0>0$ by integration by parts in $\log u$, since $\omega\to\infty$. On $h_K>0$ the approximating sine has modulus larger than $1/2$. The Bessel asymptotic in V2 §4, obtained from the [series](https://dlmf.nist.gov/10.25#E2) and [connection formula](https://dlmf.nist.gov/10.27#E4), gives $W(Ku)\gg_B K^{-(1+\pi)/2}/\log K$ there. Elsewhere $W(Ku)\ge0$ suffices.

Fix $0\le f\le1$, a nonzero smooth bump compactly supported in $(0,1)$ where $W$ has a positive lower bound. For every pair counted on the residue class, write $x=m/N$ and $u=n/(KN)$. We have the pointwise inequality
\[
 1_{j\ge3}(j-2)W(x)W(Ku)
 \ \ge\ c_B\frac{K^{1-(1+\pi)/2}}{\log K} f(x)h_K(u).
\]
For a positive right side both weights have the lower bounds and $j=x+Ku\ge K$. For a nonpositive right side the inequality is automatic. In particular, no signed test is multiplied by a varying lower bound without splitting according to its sign.

Use the V2 character sums $M_\chi$ and $H_\chi$ with $h=h_K$. The Mellin transform, with exponent $s-1$, is exactly
\[
 h_K^*(s)=\tfrac14 g_0^*(s)
   -\tfrac14 e^{2i\phi_0}g_0^*(s+2i\omega)
   -\tfrac14 e^{-2i\phi_0}g_0^*(s-2i\omega).
\]
Every translate is rapidly decreasing about its own center on each fixed vertical line. For $\lambda=0,\pm2\omega$, the usual zero count on unit intervals gives uniformly for $d\mid N$
\[
 \sum_\rho (1+|\Im\rho+\lambda|)^{-3}
 \ll \sum_{k\in\mathbb Z}\frac{\log(2d(2+|\lambda|+|k|))}{(1+|k|)^3}
 \ll \log(2N(2+|\lambda|))\ll_B L.
\]
The same estimate bounds the contour at $-1/4$ with the functional equation. For each $N$ the horizontal limits can be taken after choosing the three translates. The finitely many trivial terms are bounded and omission of prime powers over $p\mid N$ costs $O(L)$ since $KN<n<2KN$. Thus the V2 contour proof gives
\[
 H_\chi=1_{\chi=\chi_0}\,KN\int h_K +O_B(\sqrt{KN}\,L)
\]
with constants independent of $C_B$ once $N$ is sufficiently large in terms of $C_B$. For example, then $\log K\le4\ell$.

Now $M_{\chi_0}\gg_B N$ and $\sum_\chi |M_\chi|^2\ll_B\varphi(N)NL$ by orthogonality on one period and Chebyshev. Hence
\[
 \frac1{\varphi(N)}\sum_{\chi\bmod N}\chi(-1)M_\chi\overline{H_\chi}
 \ \ge\ c'_B KN^2/\varphi(N)-O_B(N\sqrt K L^{3/2}).
\]
The ratio of the error to the displayed main term is at most a fixed constant times $1/\sqrt{C_B}$, so one fixed choice makes it less than $1/2$. Apply the pointwise inequality with normalization $\varphi(N)/N^2$. The resulting lower bound for the absolute size of the negative terms is $\gg_B K^{(3-\pi)/2}/\log K$, proving the claim. This estimate concerns the forced off-target mass. It does not by itself force target pairs.

## Parameter variant

Replace $\cosh(2t)$ by $\cosh(\beta t)$ with fixed $2\le\beta<2\pi/3$, leaving the spatial factor $V(x)=(1-x)W(x)$ and the normalization by $M(1/2), M(3/2)$ unchanged. The [Bessel integral](https://dlmf.nist.gov/10.32#E9) and convolution give
\[
 g(y)=\frac{K_{iy/\beta}(b)}{\pi\beta},\quad
 M(s)=\frac{K_0(2b\cos(\beta s/2))}{\pi\beta},
 \qquad |\Re s|<\pi/\beta.
\]
Both normalizing moments remain finite. For $W^*(s)$ and $W^*(s+1)$ use a right contour at $1+\varepsilon$ with $0<\varepsilon<\pi/\beta-3/2$ and left contour $-1/4$. Translate the Fourier line by a fixed distance $r$ with $3/4<r<\pi/(2\beta)$. This gives a spatial bound $W(x)\ll_{B,\beta}x^{-1/2-2r}$ for large $x$. For the average argument of V2 §3, integration by parts on that line gives the extra factor $B^{-1}$ when $x\ge3/2$. Its exponent exceeds 2. The main central convolution is still $\gg_\beta B$ because $g(y)=\sin(By/\beta)/(\pi y)+O_\beta(1)$ and $a=1/2+O_\beta(B^{-1})$. Thus the same mean test works for sufficiently large $B$ fixed after $\beta$.

On the critical line the vertical tail is bounded by a constant times $\exp(-b\cos(\beta/2)e^{\beta |t|/2})$. Use $T=(2/\beta)(B+\log(8\ell))$. The V2 truncation error remains $o_{B,\beta}(L^{-2})$ because $8\cos(\beta/2)>4$. The phase calculation now has $\tau_0=\log(K/a)/\beta$ and $\omega=\log(2\tau_0/b)/\beta$. The amplitude exponent is $1/2+\pi/\beta$ instead of $(1+\pi)/2$. The same three translates therefore give forced negative mass
\[
 \gg_{B,\beta} \frac{L^{-3(\pi/\beta-3/2)}}{\ell}.
\]
For any fixed $\eta>0$, choose $\beta<2\pi/3$ sufficiently close to that endpoint that $3(\pi/\beta-3/2)<\eta$. Then a lower bound $Q_N\ge-1-L^{-\eta}$ for the resulting weight at this height suffices for eventual prime representations, by the sign and prime-power estimate of V2. This is a family of different fixed weights. No uniform limit as $\beta$ tends to the endpoint, or as $\eta$ tends to zero, is asserted. At $\beta=2\pi/3$ the normalizing moment $M(3/2)$ diverges.
