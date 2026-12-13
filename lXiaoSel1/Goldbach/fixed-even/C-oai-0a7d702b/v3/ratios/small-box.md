# A two-point test for untwisted ratios at one even integer

12 December 2026. C3, paper derivation. The test below needs one signed projection of **two untwisted numerator derivatives at two specified points**. All first derivatives disappear to power precision after integration. No ratios estimate is assumed in deriving the test. Its required inequality remains open.

## 1. Result and application

Use the weights and notation of [C1 version 2](../short-spectrum-v2.md), with $B$ sufficiently large and fixed, $b=e^{-B}$, $L=\log N$, $\ell=\log L$, $T=B+\log(8\ell)$ and $R=\exp(10\ell^2/\log\ell)$. Use Dirichlet GRH for the primitive inducers, including RH at conductor one. Let
$$
 \mathcal Q=\{q>1:q\mid N,\ N/q\le R\},\qquad
 s=\tfrac12+\eta+ix,\quad t=\tfrac12+\eta+iy,\quad z=s+t-1.
$$
One may take just $\eta=1/L$. The estimates are uniform for $1/L\le\eta\le 2/L$. Define
$$
 \mathcal I(G)=\frac1{(2\pi)^2}\Re\int_{[-T,T]^2}
 N^z V^*(s)W^*(t) G(s,t)\,dx\,dy,\qquad
 \mathcal P_N=\frac{\varphi(N)}N\sum_{k\ge1}\mathfrak S(kN)(2-k)F_B(k),
 \quad F_B(v)=\int_0^v W(u)W(v-u)\,du .
$$
Here $V=(1-x)W$ in the spatial variable. The singular series is [Gou–Wang–Xu (GWX), (1.1)](https://arxiv.org/html/2611.18825v1#S1). Its use as a model imposes no prime-pair hypothesis. C1 §3 gives $\mathcal P_N\gg B$ for large fixed $B$. Indeed $F_B(1)\gg B$, the tail divided by $\mathfrak S(N)$ is $O(1/B)$ by $F_B(k)\ll B^{-1}k^{-2.04}$ for $k\ge3$ and $\mathfrak S(kN)/\mathfrak S(N)\ll k/\varphi(k)$, and $(\varphi(N)/N)\mathfrak S(N)=\prod_{p\nmid N}(1-1/(p-1)^2)$ is bounded below for even $N$.

Let $E_q(a,b';s,t)$ denote the **actual** sum of primitive untwisted ratios minus the two explicit main terms of [GWX (3.2)](https://arxiv.org/html/2611.18825v1#S3), using $b'$ for the second numerator argument. Define
$$
 U=\frac2N\sum_{q\in\mathcal Q} \partial_a\partial_{b'}E_q(s,t;s,t),\qquad
 D=\frac2N\sum_{q\in\mathcal Q}q^{-z}\partial_a\partial_{b'}E_q(1-t,1-s;s,t),
$$
where both denominator arguments stay fixed throughout differentiation. The weight $q^{-z}$ in the reflected average is essential. Put
$$
 H_e=X_{1,e}(1-s)X_{1,e}(1-t),\qquad
 d=H_0-H_1,\quad k_0=H_0+H_1,\qquad
 X_{q,e}(s)=(q/\pi)^{1/2-s}\frac{\Gamma((1-s+e)/2)}{\Gamma((s+e)/2)}.
$$

**Projection identity.** With $Q_N$ the truncated signed zero statistic in C1 version 2,
$$
 \tag{1} 1+Q_N=\mathcal P_N+\mathcal I\left(\frac{2D-k_0 U}{d}\right)+o_B(L^{-2}).
$$
In particular, the following single inequality for each sufficiently large even integer would suffice, via the forced negative off-target contribution of C1 §§4–5,
$$
 \tag{2} \mathcal I\left(\frac{2D-k_0 U}{d}\right)\ \ge\ -\mathcal P_N-L^{-0.22}.
$$
The $o_B(L^{-2})$ in (1) is absorbed by $L^{-\alpha}/(\ell\log\ell)$, $\alpha=3.01(\pi-3)/2<0.22$. Thus (2) gives $r_2(N)\gg_B N^2/(\varphi(N)L^{2+\alpha}\ell\log\ell)$ using that C1 bound. Without the negative-tail result, a fixed fractional loss such as $-\mathcal P_N/2$ would still give $\gg_B N^2/(\varphi(N)L^2)$ by the elementary sign argument.

A stronger, two-sided sufficient input is
$$
 \tag{3}
 \sup_{|x|,|y|\le T} (1+|x|+|y|)^{-A}(|U|+|D|)=o_B(1/\ell)
$$
for some fixed $A$. It gives an $o_B(1)$ projected error and needs no conductor-by-conductor power saving. A weighted integral version is in §4. [A companion derivation](finite-shifts.md) uses only ratios values on $O(\log N)$ pure imaginary displacements in one direction, in place of these derivatives.

## 2. Reduction to the signed logarithmic derivatives

Use [GWX (2.1)–(2.7)](https://arxiv.org/html/2611.18825v1#S2.SS1) for $Z_q,P_q,D_q,\Xi,C_q$ and [§3.3](https://arxiv.org/html/2611.18825v1#S3.SS3) for the parity counts $M_e(q)$, their difference $\Delta(q)$ and sum $\varphi^*(q)$. Thus $D_q$ here denotes their arithmetic factor, distinct from the aggregated derivative $D$. Write $Y_\chi=L'/L(\cdot,\chi)$ and
$$
 \begin{aligned}
 A_q^-&=\sum_{\chi\bmod q}^*\chi(-1)Y_\chi(s)Y_{\bar\chi}(t),\\
 M_q^-&=\Delta(q)P_q(z)+
 \big(M_0(q) X_{q,0}(s)X_{q,0}(t)-M_1(q)X_{q,1}(s)X_{q,1}(t)\big)C_q(z).
 \end{aligned}
$$
We first prove
$$
 \tag{4} 1+Q_N=\mathcal P_N+\mathcal I\left(\frac2N\sum_{q\in\mathcal Q}(A_q^--M_q^-)\right)+o_B(L^{-2}).
$$

**Actual terms.** For each nonprincipal primitive $\chi$, moving a Mellin line from $1.02$ to $1/2+\eta$ crosses no poles by GRH. Thus the full-line integral of $-N^{s-1/2} W^*(s)Y_\chi(s)$ with measure $dx/(2\pi)$ equals the normalized prime-power sum, and likewise with $V$. Complex conjugation on the second factor changes the character to $\bar\chi$ after reversing its height. By [C1 version 1 §§4–5](../short-spectrum.md) with version 2 weights, the full-line contribution of the retained $A_q^-$ with factor $2/N$ is $Q_N+o_B(L^{-2})$. This already pays the zero-height truncation and the even trivial zero. No principal character occurs among these primitive terms.

Here are uniform details for truncating the Mellin lines as well. For both transforms, on the moving line and for $N$ sufficiently large,
$$
 |W^*(s)|+|V^*(s)|\ll_B \exp(-0.53 b e^{|x|})
$$
since $\cos(1+\eta)>0.53$. For a nonprincipal primitive character and any real $v$ the local zero expansion gives
$$
 \int_v^{v+1}|Y_\chi(1/2+\eta+ix)|\,dx
 \ll (L+\log(3+|v|))\ell .
$$
Indeed the $O(L+\log(3+|v|))$ nearby zeros counted with multiplicity each cost $O(\log(2/\eta))$ by integrating $(\eta^2+(x-\gamma)^2)^{-1/2}$. The regular remainder is smaller. See also the [local expansion proof in the C1 audit](../audit-short-spectrum.md). For either variable, the weighted integral is $O_B(L\ell)$ and its part beyond $T$ is $O_B(L\ell e^{-0.53b e^T})$, by summing unit intervals starting at $T$ or $-T$ outwards. Since $\sum_{q\mid N}\varphi^*(q)=\varphi(N)$ and $|N^z|\le e^4$, truncating the double integral costs $O_B(L^2\ell^2 L^{-4.24})=o_B(L^{-2})$.

**Explicit terms.** At $\Re z=2\eta$ we have
$$
 |P_q(z)|\ll L^2,\qquad |C_q(z)|\ll L^2\ell^{C}(1+|\Im z|)^C,\qquad |X_{q,e}(s)|\ll 1.
$$
For $P_q$ use $\Lambda(n)^2\le\Lambda(n)\log n$ and Chebyshev. For $C_q$ use (2.6). The product of $F_p(z)$ over $p\nmid q$ is $O(\zeta(1+2\eta))$ by the local bound $1+p^{-1-2\eta}+O(p^{-2})$. The finite factors, including $(q/\varphi(q))^2$, cost at most $\exp(O(\sum_{p\mid q}1/p))\ll\ell^C$ since $p^{2\eta}\le e^4$, by splitting at $L$ and using Mertens. Finally $\zeta(1-z)\ll L(1+|\Im z|)^C$ by its pole and polynomial growth, and the gamma estimate follows by Stirling. The $\Delta(q)$ terms total $N^{-1+o(1)}$ after integration, since $|\Delta(q)|\le2$ and $\tau(N)=N^{o(1)}$. The height tail is $o_B(L^{-2})$ even if one reduces the decay coefficient to $0.51$ to absorb polynomial factors. The conductor tail costs at most
$$
 O_B\left(L^2\ell^C\sum_{r\mid N,\ r>R}r^{-1}\right)=L^{-3+o(1)}
$$
by the Rankin bound in C1 version 1 §5. It is therefore permissible to evaluate the explicit terms on both full lines for **all** $q>1$ dividing $N$.

**Evaluation and strip check.** Take $\mathcal W(s,t)=2V^*(s)W^*(t)$ and $F(v)=2\int_0^v V(u)W(v-u)\,du=(2-v)F_B(v)$. Its transform satisfies $\widetilde F(1)=1$. The strip up to $3/2$ in GWX's formulation is unnecessary and is not invoked. For fixed $B$, shifting the Fourier contour by $0.77$ gives $W(x)\ll_B \min(x^{1.04},x^{-2.04})$ and the same bound for any fixed number of logarithmic derivatives, by inserting powers of the Fourier variable. Hence $F(v)\ll_B \min(v^{3.08},v^{-1.04})$, with the same estimates after logarithmic differentiation, by writing the convolution on $[0,1]$ and splitting at $1/2$. Repeated integration by parts gives rapid vertical decay for $\widetilde F$ throughout $0\le\Re z\le1.02$. The double transform has rapid vertical decay for $1/2\le\Re s,\Re t\le1.02$, since $1.52<\pi/2$ in the shifted moment of $V^*$.

Now (3.11) and the absolutely convergent Mellin–Barnes identity (3.13), valid since $2\eta<\Re s<1$, turn the remaining terms into
$$
 \frac1N\sum_{\substack{q\mid N\\q>1}}\varphi^*(q)
 \frac1{2\pi i}\int_{(2\eta)} (N/q)^z D_q(z)\widetilde F(z)\,dz.
$$
For each fixed $N$, shift to $1.02$. The finite Euler factors cancel the pole at one for each $q>1$, and the other products converge absolutely for $\Re z>0$. Add and subtract the $q=1$ integral there. By [GWX Proposition 2.1](https://arxiv.org/html/2611.18825v1#S2.SS2) and absolute Mellin inversion the complete sum is $\mathcal P_N$. For the subtracted term shift to $1/4$, crossing only the residue $N\widetilde F(1)/N=1$. The new integral is $O_B(N^{-3/4})$. Thus the explicit contribution is $\mathcal P_N-1+o_B(L^{-2})$, proving (4). This calculation does not use the fixed-$\eta$ error constants of GWX (3.12).

## 3. Two derivatives with a power-saving correction

Write $a=s+u,\ b'=t+v$, and let $E_{q,e}$ be the error defined by restricting the actual ratios sum to parity $e$ and subtracting
$$
 M_e(q)\left(Z_q(a,b';s,t)+X_{q,e}(a)X_{q,e}(b')Z_q(1-b',1-a;s,t)\right).
$$
This is a definition and introduces no assumption about either parity separately. The two variables are holomorphic near $(u,v)=(0,0)$, for example for $|u|,|v|<\eta/4$. The direct kernel equals one on either axis by (2.1)–(2.2), and the reflected one vanishes on both because of $\zeta_q(1-u)^{-1}\zeta_q(1-v)^{-1}$. The other factors are regular on those disks. Thus $E_{q,e}(0,0)=0$, its two first derivatives are respectively
$$
 B_{q,e}(s)=\sum_{\chi\ {\rm primitive\ of\ parity}\ e}Y_\chi(s),\qquad B_{q,e}(t),
$$
where the family is invariant under conjugation. The mixed derivative of $E_{q,0}-E_{q,1}$ is $A_q^--M_q^-$ by [GWX (2.6)–(2.7), (3.9)–(3.10)](https://arxiv.org/html/2611.18825v1#S3.SS3). In particular the zeros of the reflected kernel kill derivatives of its prefactor.

The functional equations give the two exact error identities
$$
 E_q(a,b';s,t)=\sum_e E_{q,e},\qquad
 E_q(1-b',1-a;s,t)=\sum_e q^{a+b'-1}H_e(a,b')E_{q,e}
$$
where $H_e(a,b')$ replaces $s,t$ by $a,b'$ in $H_e$. They hold also for the subtracted main terms by $X_{q,e}(a)X_{q,e}(1-a)=1$. Differentiating the products gives
$$
 \tag{5}
 \frac{2D-k_0 U}{d}
 =\frac2N\sum_{q\in\mathcal Q}(A_q^--M_q^-)
 +\frac4N\sum_{q\in\mathcal Q}\sum_e
 \frac{ (\partial_s H_e+(\log q)H_e) B_{q,e}(t)
       +(\partial_t H_e+(\log q)H_e) B_{q,e}(s)}{d}.
$$
The two minus signs in the reflected mixed derivative cancel. This calculation accounts for differentiation of the whole parity relation. Simply differentiating its numerator while freezing the gamma coefficients would miss the second sum.

**Full-line correction.** In the term with $B_{q,e}(t)$ shift just $t$ from $1/2+\eta$ to $1.005$, keeping $s$ fixed. By [GWX (3.4)](https://arxiv.org/html/2611.18825v1#S3.SS1),
$$
 d=-4(2\pi)^{-z-1}\Gamma(s)\Gamma(t)\sin(\pi z/2).
$$
There is no zero of $d$ in this move since $0<\Re z<1$. The $H_e$ and their derivatives are regular even at $t=1$, by the reciprocal gamma zero there for $e=0$. GRH excludes poles of $B_{q,e}$, and vertical decay dominates the exponential gamma losses. On the new line $1/d$ has no small-real-part loss. Expanding the absolutely convergent logarithmic derivative and using primitive orthogonality gives, uniformly in $\Im t$,
$$
 |B_{q,e}(t)|\le
 \frac12\sum_{a_0\mid q}\varphi(a_0)
 \sum_{\pm}\sum_{\substack{m\ge2\\m\equiv\pm1\bmod a_0}}\frac{\log m}{m^{1.005}}
 \ll \tau(q).
$$
Indeed for $(m,q)=1$ Möbius inversion gives the signed sum over $a_0\mid q$ with primitive coefficient $\mu(q/a_0)$, and for nonunits the character sum vanishes. The point $m=1$ has zero von Mangoldt coefficient. Each remaining progression is bounded by a constant times $a_0^{-1.005}\log(2a_0)$, also for $a_0=1,2$. Thus after integrating and summing, the full correction costs
$$
 \ll_B N^{-1}N^{1/2+\eta+0.005} L\sum_{q\mid N}\tau(q)
 = N^{-0.495+o(1)} .
$$
Shift $s$ instead for the other term.

**Cutoff correction.** On the original lines, writing $\lambda=|x|+|y|$, Stirling and the exact formula for $d$ give
$$
 \frac{|\partial_s H_e|+|\partial_t H_e|+(1+\log q)|H_e|}{|d|}
 \ll L(1+\lambda)^C e^{\pi\lambda/2}
 \left(1+\frac1{\eta+|x+y|}\right).
$$
The two Mellin factors absorb the polynomial and exponential growth, leaving a bound
$$
 \ll_B L \exp\left(-0.52 b(e^{|x|}+e^{|y|})\right)
 \left(1+\frac1{\eta+|x+y|}\right).
$$
Off the box one may extract $e^{-0.51 b e^T}=L^{-4.08}$ and keep the remaining integrable factors. For a term with $B_{q,e}(t)$ integrate first in $x$. The singular factor costs $O(\ell)$ uniformly in $y$, by splitting at $|x+y|=1$. The other integral costs $O_B(M_e(q)L\ell)$ by the local zero estimate of §2. The total discarded part of the correction is $O_B(L^2\ell^2 L^{-4.08})=o_B(L^{-2})$. The other term is identical with the variables interchanged. This proves (1) by (4) and (5).

## 4. Precision and the unresolved sign

A direct two-sided sufficient condition, retaining cancellation within each conductor sum and between the two terms, is
$$
 \tag{6}
 \iint_{[-T,T]^2}
 \frac{|V^*(s)W^*(t)|}{|d|}\,|2D-k_0U|\,dx\,dy=o_B(1).
$$
The same proof works with a fixed upper bound strictly smaller than $(2\pi)^2 e^{-4}\mathcal P_N$ by a fixed fraction. For (3), the envelope
$$
 |V^*(s)W^*(t)|(1+|x|+|y|)^A\frac{2+|k_0|}{|d|}
 \ll_{A,B} e^{-0.51 b(e^{|x|}+e^{|y|})}
 \left(1+\frac1{\eta+|x+y|}\right)
$$
has integral $O_{A,B}(\ell)$. This proves (3) implies (6). One may instead require each aggregate to be bounded by $o_B(1)(1+|x|+|y|)^A\min(1,\eta+|x+y|)$ and avoid the logarithmic loss. A uniform pointwise $o(1)$ with no rate does not suffice by this absolute-value estimate alone. At $x+y=0$ the determinant is of order $\eta$ at bounded heights, so a uniform bounded-inverse argument would be incorrect.

The model has been evaluated and first-derivative pieces have been removed. Neither (2) nor (3) has been proved. In particular, the two untwisted derivatives contain the same parity information as (4) after the functional equations. An estimate obtained by inserting an unproved bound for that signed moment into the ratios is circular. GWX Hypothesis 1.1 assumes a power saving at each fixed denominator offset, with critical-line numerators. Its stated constants cannot be evaluated at a moving offset without further work. [GWX Appendix A](https://arxiv.org/html/2611.18825v1#A1) treats the qualitative moving-line hypotheses for other families. No such hypothesis or integer transfer from function fields is used here.

The same identity holds with $T=B+\log L$, $R=\sqrt N$ and remainder $o_B(N^{-0.49})$. Indeed $e^{-0.51be^T}=N^{-0.51}$, the conductor tail is $N^{-1/2+o(1)}$, and the correction is $N^{-0.495+o(1)}$ before the height cut. Use the corresponding power version of the C1 contour estimates. This second choice does not improve the one-sided threshold in (2).
