# Independent check of the projected ratios identity

12 December 2026. Reviewer lean_check, separate from author ratios. Input [ratios/small-box.md](ratios/small-box.md), SHA-256 98ebc79605429c264bf9ae5e407dd435fa45656a7d5ade802b4558b488da62af, matched audit-05.json. References below are to [Gou–Wang–Xu, arXiv:2611.18825v1](https://arxiv.org/html/2611.18825v1) (GWX). Paper check only. No Lean was run.

**Verdict.** The projection (1), product correction (5), and the conditional sufficient inequalities survive the checks below. One precision claim in the introduction needs qualification. The full-line correction is $N^{-0.495+o(1)}$. For the short box the proved additional truncation cost is $O_B(L^{-2.08}\ell^2)$, which suffices for (1) but is not an $N$-power saving. The longer box in the last paragraph permits an $N$-power saving. Neither the one-sided bound (2) nor a two-sided replacement has been obtained. I did not audit the separate finite-shift argument.

## 1. Kernels, axes, and holomorphy

Use [GWX (2.1)–(2.7)](https://arxiv.org/html/2611.18825v1#S2.SS1). Write $a=s+u$, $b'=t+v$, $z=s+t-1$, and hold $s,t$ in the denominator fixed. For $p\nmid q$ put $r=p^{-s-t}$. The direct local factor of $Z_q$ is exactly
$$
 1+\frac{r(1-p^{-u})(1-p^{-v})}{1-rp^{-u-v}}.
$$
Thus the direct kernel is one on either axis, with vanishing first derivatives at the origin. The mixed derivative sums $(\log p)^2r/(1-r)$ over $p\nmid q$, giving $P_q(z)$ including all powers. In the reflected kernel the zeta quotient is
$$
 \frac{\zeta_q(1-z-u-v)\zeta_q(1+z)}
 {\zeta_q(1-u)\zeta_q(1-v)}.
$$
Each reciprocal in the denominator contributes $-(q/\varphi(q))$ times its shift at first order. The product has positive $uv$ coefficient. At zero the infinite part of $\zeta_q(1+z) A_q$ has factors $F_p(z)$, and $\zeta_q(1-z)=\zeta(1-z)\prod_{p\mid q}(1-p^{z-1})$. Consequently the mixed derivative is exactly $C_q(z)$. A derivative on a gamma prefactor instead leaves a zero.

On $|u|,|v|<\eta/4$ the direct numerator zeta stays to the right of one. The reflected numerator argument has real part at most $1-3\eta/2$. The reciprocals near one are holomorphic, with zeros at the shifts zero, since $\zeta$ has an isolated simple pole there and the deleted Euler factors have no zeros in positive real part. To check normal convergence of $A_q$ put $X=p^{-a-t}$, $Y=p^{-b'-s}$ with the actual numerator arguments of each kernel. Its local factor minus one is $-(r-X)(r-Y)/((1-X)(1-Y))$. On either disk this is $O(p^{-2+\eta/2})$. This also checks the reflected kernel where the direct Euler expansion of $Z_q$ itself need not converge. The actual denominators are nonzero at $\Re s=\Re t=1/2+\eta$ by primitive GRH. The Gamma factors in these disks are regular. The argument uses no uniform radius for a conjectural error bound.

## 2. Parity and differentiation

The actual sums and the two subtracted terms in [GWX (3.2)–(3.4)](https://arxiv.org/html/2611.18825v1#S3.SS1) satisfy the same linear relation. The functional equation swaps and reflects the two numerator arguments. Conjugate root numbers cancel. In the explicit main terms multiplication by $h_e=q^{z+u+v}H_e(s+u,t+v)$ interchanges the two kernels by $X_{q,e}(w)X_{q,e}(1-w)=1$. Thus, as an identity defining the residuals,
$$
 E^\vee=\sum_e h_e E_e,\qquad E=\sum_e E_e.
$$
At zero $E_e=0$, $(E_e)_u=B_{q,e}(s)$ and $(E_e)_v=B_{q,e}(t)$. The latter equality uses closure of a parity family under conjugation. Put $A_e=(E_e)_{uv}(0,0)$. The two minus signs in the reflected mixed derivative cancel, with no residual swap of derivative order. Direct expansion gives
$$
 q^{-z}(E^\vee)_{uv}
 =\sum_e\left[H_e A_e+
 (H_{e,s}+H_e\log q)B_{q,e}(t)+
 (H_{e,t}+H_e\log q)B_{q,e}(s)\right].
$$
Here $q^{-z}$ is outside differentiation. A term $(h_e)_{uv}E_e$ vanishes. Subtracting $k_0\sum_e A_e$ from twice this identity leaves $d(A_0-A_1)$ and twice the first-derivative terms. Applying $2/N$ gives exactly $4/N$ in the correction. This confirms (5), including the sign and the indispensable conductor weight. The parity-weighted mixed main terms then equal [GWX (3.9)–(3.10)](https://arxiv.org/html/2611.18825v1#S3.SS3).

## 3. Evaluation of the two unprojected pieces

**Actual piece.** The full Mellin integral of each minus logarithmic derivative equals the corresponding normalized primitive weighted sum after moving from $1.02$ to $1/2+\eta$. No pole is crossed for $q>1$ primitive. The two minus signs cancel. Conjugating the second factor changes the character and reverses its integration height, so the resulting phase uses $x+y$, not $x-y$. The zero-side shift and substitution estimates are those of the [V1 audit](audit-short-spectrum.md) with the [fixed V2 parameter](audit-short-spectrum-v2.md). Using primitive characters accounts once for each inducing conductor. No imprimitive pole enters the shift. Counting multiplicities, the integral of the local zero singularities over a unit segment costs $O((L+\log(3+|v|))\ell)$, by integrating $1/\sqrt{\eta^2+(x-\gamma)^2}$. Hence truncating the two lines costs $O_B(L^{2-4.24}\ell^2)$ since $be^T=8\ell$. The total primitive multiplicity is at most $\varphi(N)$.

**Explicit piece.** By Chebyshev and partial summation $P_q(z)=O(L^2)$. Formula (2.6) of GWX gives $C_q(z)\ll L^2\ell^{O(1)}(1+|\Im z|)^{O(1)}$. Indeed the infinite product costs $O(\zeta(1+2\eta))$, the zeta pole costs at most $O(L)$ times polynomial height growth, and $\prod_{p\mid q}(1+p^{2\eta-1})(q/\varphi(q))^2$ is at most $\exp(O(\sum_{p\mid q}1/p))\ll\ell^{O(1)}$. Here $p^{2\eta}\le e^4$ for $p\mid q\mid N$. Stirling bounds the gamma products on the unshifted lines. The parity count difference from primitive orthogonality is $\sum_{a\mid(q,2)}\mu(q/a)\varphi(a)$, bounded by two. Both $\Delta$ terms thus contribute $N^{-1+o(1)}$ after summation. The conductor complement costs $L^{-3+o(1)}$ by the previously checked Rankin estimate. The explicit tails retain decay at coefficient $0.51b$, sufficient even after the powers of $L$ and $\ell$.

For the remaining difference of gamma products, the factor $\varphi^*(q)/2$ in the parity decomposition combines with [GWX (3.11)](https://arxiv.org/html/2611.18825v1#S3.SS3) to give
$$
 \varphi^*(q)q^{-z}D_q(z)
 \frac{\Gamma(1-s)\Gamma(1-t)}{\Gamma(1-z)}.
$$
The factor 2 in $2/N$ goes into the transform $2V^*(s)W^*(t)$. Its additive convolution is $F(v)=(2-v)F_B(v)$ and $\widetilde F(1)=1$. For the Mellin–Barnes step $0<2\eta<\Re s<1$ ensures $\Re(s-z)>0$ and $\Re(1-s)>0$. The products of Mellin moments of the absolute weights are finite there. The gamma quotient has at most polynomial growth times $\exp(-\pi(|x|+|y|-|x+y|)/2)$. This justifies interchanging the lines and using (3.13).

The V2 logarithmic derivatives of the weight have the stated endpoint decay by the translated Fourier integral. For the additive convolution put $u=vw$ and split at $w=1/2$. Each logarithmic derivative of $F_B$ is $O_B(v^{3.08})$ near zero and $O_B(v^{-2.04})$ at infinity, using integrability of the small-coordinate factor at infinity. Multiplication by $2-v$ leaves $O_B(v^{-1.04})$. Thus the required strip of $\widetilde F$ includes $0\le\Re z\le1.02$. The argument legitimately uses a narrower strip than GWX (3.12).

The explicit integral is now
$$
 \frac1N\sum_{\substack{q\mid N\\q>1}}\varphi^*(q)
 \frac1{2\pi i}\int_{(2\eta)}(N/q)^zD_q(z)\widetilde F(z)\,dz.
$$
For each fixed $N$ move to $1.02$. The pole at 1 cancels for every $q>1$. Complete the sum there. By [GWX (2.11)–(2.12)](https://arxiv.org/html/2611.18825v1#S2.SS2), $(N/q)^z(h/q)^{-z}=(N/h)^z$. The sum over $q$ enforces $N\mid h$ and contributes exactly $\varphi(N)\mathfrak S(h)$. This gives $\mathcal P_N$. In subtracting the $q=1$ term, move its line to $1/4$. All local factors $F_p(1)=1$, and the residue including $1/N$ is $+1$. Thus the explicit piece to subtract from the actual nonprincipal part is $\mathcal P_N-1+o_B(L^{-2})$, as required. The resulting sign in (4) is positive before the ratio error.

## 4. The first-derivative correction and the precision budget

The determinant is $-4(2\pi)^{-z-1}\Gamma(s)\Gamma(t)\sin(\pi z/2)$. In the term involving $B_{q,e}(t)$ move only $t$ to $1.005$. Then $0<\Re z\le0.505+\eta<1$. The determinant has no zero in this strip. The even reciprocal gamma at $t=1$ vanishes harmlessly. The logarithmic derivative is holomorphic throughout this move, and $W^*(t)$ and $V^*(s)$ absorb all vertical growth. Interchange the roles of $s,t$ for the other term.

On the new line, primitive orthogonality with the parity projector gives the bound in the draft after taking absolute values. The progression $+1\bmod a$ starts at $1+a$ after exclusion of $m=1$. For $-1\bmod a$ and $a\ge3$, the positive terms start at $a-1\ge a/2$. Hence each progression costs $\ll a^{-1.005}\log(2a)$, including $a=1,2$ via an enlarged absolute constant. Multiplication by $\varphi(a)$ costs only $O(1)$ for each divisor. Since $\sum_{q\mid N}\tau(q)\le\tau(N)^2=N^{o(1)}$, the full-line power $N^{-1+0.505+\eta+o(1)}=N^{-0.495+o(1)}$ is valid.

Returning to the short box, the near singularity comes from $\sin(\pi z/2)$. For fixed $y$ its reciprocal envelope integrated in $x$ costs $O(\log(2/\eta))=O(\ell)$ near $x=-y$. The remaining weighted $Y$ integral costs $O_B(L\ell)$ per character. The coefficient derivative contributes another $O(L)$. After extracting $L^{-4.08}$ the residual decay is integrable independently of $N$. This establishes precisely $O_B(L^{-2.08}\ell^2)$ for the discarded piece. It explains the qualification at the beginning of this review.

The power-box variant also works since $1/L\le\eta\le2/L$, $be^T=L$, and the three cut losses are respectively $N^{-0.51+o(1)}$, $N^{-1/2+o(1)}$ and $N^{-0.495+o(1)}$, each smaller than $N^{-0.49}$. On the short box, condition (3) pays the $O(\ell)$ inverse loss, and (6) pays directly by $|N^z|\le e^4$. The lower threshold (2) implies the count via the forced negative mass with exponent $0.21309694\ldots<0.22$ and the already checked proper-power term. I used none of the hypothesized ratios savings for the moving denominator shift.

## 5. Same-weight coefficients and dilation rule

This section specifies the requested variant. Keep $U,D,d,k_0$ in their original normalizations and put $\mathcal R=(2D-k_0U)/d$. Let $\mathcal I_{WW}$ use $W^*(s)W^*(t)$ in the original integral. For the V2 weight $\int W=1$, define the **single** product normalization
$$
 C_N(W)=\frac1N\sum_{\chi\bmod N}\chi(-1)|A_W(\chi)|^2,\qquad
 Q_N(W)=\frac1N\sum_{q\in\mathcal Q}\sum_\chi^*\chi(-1)|Z_W(\chi,T)|^2 .
$$
Then
$$
\begin{aligned}
 C_N(W)
 &=\frac{\varphi(N)}{N^2}\sum_{k\ge1}
   \sum_{\substack{m+n=kN\\(mn,N)=1}}\Lambda(m)\Lambda(n)W(m/N)W(n/N)\\
 &=1+Q_N(W)+o_B(L^{-2})\\
 &=\frac{\varphi(N)}N\sum_{k\ge1}\mathfrak S(kN)F_B(k)
 +\frac12\mathcal I_{WW}(\mathcal R)+o_B(L^{-2}).
\end{aligned}
$$
With the draft's $2/N$ convention on **both** character sums, double every displayed term. The principal term becomes $2$, each model coefficient is $2F_B(k)$ and the projection coefficient is $1$. There is no factor $2-k$ in either same-weight normalization. All spatial multiples are nonnegative, so the earlier lower test for the target line does not follow from this substitution. If an unnormalized common weight has mass $m$, its single-product principal term is $m^2$. A compactly supported common weight does not automatically inherit the short Mellin cutoff or the absolute determinant estimate.

For $W_\lambda(x)=W(x/\lambda)$ one has
$$
 W_\lambda^*(s)=\lambda^s W^*(s),\quad
 F_\lambda(k)=\lambda F_B(k/\lambda),\quad
 Z_{W_\lambda}=\sqrt\lambda\sum_{|\gamma|\le T}
 W^*(1/2+i\gamma)(\lambda N)^{i\gamma}.
$$
The principal coefficient is $\lambda^2$ and the projection coefficient inside $\frac12\mathcal I_{WW}$ is $\lambda^{1+z}$. If the weight is normalized instead as $\lambda^{-1}W(x/\lambda)$, multiply these **quadratic** coefficients by $\lambda^{-2}$.

For a finite real signed combination $d\mu(\lambda)$ the corresponding coefficients are
$$
 \int\lambda^2d\mu,\qquad
 \int\lambda F_B(k/\lambda)d\mu,\qquad
 J(z)=\int\lambda^{1+z}d\mu.
$$
These rules concern a linear combination of products of two equally dilated weights. Squaring a linear combination of weights would introduce cross terms. The same formulas and uniform little-oh hold for families of measures with $\int (1+\lambda^2)d|\mu|=O(1)$. Here are details to avoid extending the $1.02$-line integral outside its moment budget.

* Perform the contour shift for each fixed $\lambda$ first. In the completion residue the factor is $\lambda^2$ and the remaining $1/4$-line cost acquires $\lambda^{5/4}$. On the original and first-derivative shifted lines the exponents of $\lambda$ are between one and two. Thus all estimated remnants cost at most $1+\lambda^2$ times the previous bounds.
* The completed model sum is absolutely integrable in $\lambda$ under this moment condition. One has $(\varphi(N)/N)\mathfrak S(kN)\ll k/\varphi(k)$ for even $N$. The average of $k/\varphi(k)$ up to $X$ is bounded by expanding $\sum_{d\mid k}\mu_{\rm Mob}(d)^2/\varphi(d)$ and summing $1/(d\varphi(d))$ over squarefree $d$. Apply this on dyadic intervals to the bounds $F_B(u)\ll_B\min(u^{3.08},u^{-2.04})$. For $\lambda\ge1$ the model sum is $O_B(\lambda^2)$, and for $\lambda<1$ it is $O_B(\lambda^{3.04})$.
* The inducing correction is still $O_B(N^{-1/2}L)$ by geometric summation around $\lambda N$. For $\lambda N\ge1$ the primitive left-line remainder is $O_B(N^{-1/2}(\lambda N)^{-1/4}L)$. For $\lambda N<1$ direct decay gives an arithmetic sum $O_B(N^{-1/2})$ and the zero sum is $O_B(\sqrt\lambda L)$. The principal product has main term $\lambda^2$ and normalized cross error $O_B((1+\lambda^2)N^{-1/2}L^2)$. These bounds justify integrating the truncation and substitution estimates. Absolute integrability on the arithmetic side for each fixed $N$ follows directly from $\sum_m\Lambda(m)W(m/(\lambda N))\ll_B\lambda N$ by Chebyshev.

**Additional reviewer observation.** If $\int\lambda\,d\mu=0$, then $|J(z)|\ll\min(1,|z|)$ on $0\le\Re z\le1/2$ under the same variation bound. Subtract one inside $\int\lambda(\lambda^z-1)d\mu$ and bound $\lambda|\log\lambda|\max(1,\lambda^{1/2})\ll1+\lambda^2$. This cancels the singular factor $1/(\eta+|x+y|)$, reducing the absolute-value requirement in (3) to $o_B(1)$ for this particular projected combination. For example $\mu=\delta_1-2\delta_{1/2}$ gives $J(z)=1-2^{-z}$ and principal mass $1/2$. This additional observation does not certify any spatial sign, any uniform estimate on $U,D$, or any conclusion for representations. It requires a separate non-author check if adopted as a new route.
