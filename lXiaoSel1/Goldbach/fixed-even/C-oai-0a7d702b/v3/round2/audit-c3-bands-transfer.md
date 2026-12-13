# Independent review of the logarithmic Mellin box and the negative-time transfer

12 December 2026, dioph. Audit 27, paper review only, no Lean execution.

**Verdict.** The four displayed estimates in [the bands note](c3-bands.md) hold under the stated primitive Dirichlet GRH including RH and the classical upper sieve. In the sufficient test, the chosen interval must lie inside the indicated interior box with fixed $\delta>0$. Outside the box the cutoff itself would give an empty exceptional set. Section 5 of this review gives a separate strengthening to an interval of **fixed length**, using an interval version of the upper sieve. This last deduction is a proposal for independent checking. I have no matching upper estimate for the true error.

| Input | SHA-256 checked |
|---|---|
| [Bands](c3-bands.md) | 968f8a53ece9637a186dbce42fc2d3e60f9be47453b281a51e50242acd8a9666 |
| [Moving test](c3-moving.md) | 9a26eb3e26542674c5f9a767b72c4bd4375cabe5aaadf52dcfaca4dd5e668f2c |
| [Rate](c3-rate.md) | 0677b17f891f0c57999c274749dddd7b5b09e847864c1a79d879c0aeef61aa2a |
| [Two-point calculation](../ratios/small-box.md) | 98ebc79605429c264bf9ae5e407dd435fa45656a7d5ade802b4558b488da62af |
| [Adaptive test](../ratios/adaptive-budget.md) | 5b2581c03cfddf335fea1e644535d921285628994cee4e493161461c3e2ab54a |

## 1. Bounds on the full section and the hard cutoff

Use $B=L/100$, $L=\log N$, $\alpha=2/L$, $T=B+\log(100B)$, $c=\log(4/3)$. The omitted-conductor bound used at $B=\log L$ would not pay for arbitrary powers of this new $B$. Here all divisors $q>1$ of $N$ are retained. The algebra of [small-box (5)](../ratios/small-box.md) holds termwise. Its $2/N$ factor combined with $1/(2(2\pi)^2)$ leaves $1/N$ under double Mellin measure $dx\,dy/(2\pi)^2$ for the signed pair terms.

In the notation of [the profile calculation](audit-c3-moving.md), the moment $M_B(z)=(2\pi)^{-1}K_0(2e^{-B}\cos z)$ gives
\[
 W^*(s)=2^{1-s}M_B(s-1/2)/M_B(1/2),\qquad W^*(1)=1,\qquad W^*(0)=2 .
\]
For $0\le\Re s\le1.02$ the real part of the Bessel argument is at least $\cos(0.52)e^{|\Im s|-B}$. The normalized transform therefore has the quoted double-exponential decay with constant $0.8$. For fixed $A\ge0$, $b_0>0$,
\[
 \left\|(1+|x|)^A e^{\pi |x|/2-b_0 e^{|x|-B}}\right\|_{1,\infty}
 \ll_{A,b_0}(1+B)^A e^{\pi B/2},
\]
where the notation bounds both norms. Translate $|x|$ by $B$ to see this. Products in $x,u-x$ give $e^{\pi B}$ times a polynomial in both sectional supremum and total integral by convolution. Without the gamma exponential only polynomial losses occur.

On the original lines the local zero expansion gives $|Y_\chi|\ll L(L+\log(3+|x|))$ because the critical line is at distance $1/L$. The explicit terms have polynomial growth uniformly by [GWX (2.3)–(2.7)](https://arxiv.org/html/2611.18825v1#S2.SS1). In particular the product for $p\nmid q$ costs $O(\zeta(1+\alpha))$, and the factors at $p\mid q$ cost at most $\exp(O(\sum_{p\mid q}1/p))$ since $p^\alpha\le e^2$. The ordinary gamma ratios on these lines cost at most polynomial factors. Use $\sum_{q\mid N}\varphi^*(q)=\varphi(N)\le N$.

For the correction with $B_{q,e}(t)$, take the indicated partial derivative of $H_e$ **before** substituting $s=1+z-t$. Keep $z=\alpha+iu$ fixed and move $t$ to $1+1/L$. Then $\Re s=1/L$. The only logarithmic derivative involved is that of $t$ with a primitive nonprincipal character. The reciprocal gamma at $t=1$ for even parity has a zero. There is no singularity from that point or from $\Gamma(s)\Gamma(t)\sin(\pi z/2)$ in the denominator. Endpoint distances of order $1/L$ cause at most polynomial losses. By primitive orthogonality and parity the progressions are $\pm1\bmod d'$ for $d'\mid q$, with $m=1$ omitted. Each costs at most
\[
 C (d')^{-1/L}\{L^2+L\log(2d')\}\ll L^2
\]
after multiplication by $\varphi(d')$, bounding the progression terms by $(j d')^{-1-1/L}\log(2jd')$ up to an absolute factor. For $d'=1,2$ begin at the first integer above one. The other correction interchanges $s,t$. Thus $\sum_{q\mid N}\tau(q)\le\tau(N)^2=N^{o(1)}$ and the corrected full section costs $N^{-1+\pi/100+o(1)}$ in both norms. The full $G$ is polynomially bounded in $B$ in these norms, hence in $L^2$ as well.

For the cutoff one must return to the original lines. Extract $e^{-50B}$ from a discarded Mellin factor, retaining $b_0\ge0.3$ in the preceding envelope. The total and sectional errors are $B^{O(1)}e^{-(50-\pi)B}=O(N^{-1/3})$. Here $(50-\pi)/100>1/3$. This proves (2) using cancellation prior to the cutoff estimate.

## 2. Transfer and principal subtraction

In fact for each fixed $M>0$ I obtain the following version of (3) with a longer negative interval:
\[
 \int_{-M\log B}^{\infty}
 |g(\tau)-e^{\alpha\tau}(\mathscr D(\tau)-\mathscr P(\tau))|\,d\tau
 \ll_M N^{-1/8}.                                                     \tag{A}
\]
This includes the required fixed negative interval. No miss assumption enters (A).

For $-M\log B\le\tau\le L/2$ let $X_j=Ne^{-\tau}/j$, $j=1,2$, so $\sqrt N/2\le X_j\le NB^M$. With sign $+,-$ respectively the transform includes $e^{\alpha\tau} X_j^z$. The factor $X_j^{1/L}$ is bounded. On passing from $1.02$ to $1/2+1/L$ each nonprincipal normalized sum
\[
 A_\chi(X)=X^{-1/2}\sum_{m\ge1}\Lambda(m)\chi(m) W(m/X)
\]
is the integral of $-X^{s-1/2}W^*(s)Y_\chi(s)$ with measure $dx/(2\pi)$, hence polynomial in $B$ for the primitive character. The second factor uses $\bar\chi$ and produces the conjugate. For each $p\mid N$, $\sum_{h\ge1}W(p^h/X)\ll B$ by geometric summation using the global bound $W(v)\ll B\min(v^{1.04},v^{-2.04})$. The passage to induced characters thus costs $O(BL/\sqrt X)$ per transform. After division by $N$ and summation the product error is $N^{-1/4+o(1)}$. Every nonprincipal character modulo $N$ occurs exactly once.

The missing principal transform by RH is $\sqrt X+O_M(B^{O(1)})$ from the zeta pole and the same moving line, including the omitted Euler factors. Its square divided by $N$ has main term $X/N$ and error $N^{-1/2+o(1)}$. With all characters included the exact sum for dilation $j$ before the outer factor $e^{\alpha\tau}$ is
\[
 \frac{\varphi(N)}{NX_j}\!
 \sum_{\substack{m,n\ge1\\N\mid m+n\\(mn,N)=1}}
 \Lambda(m)\Lambda(n)W(m/X_j)W(n/X_j).
\]
This checks both the factor $j$ and the unit condition in $\mathscr D$. Removing the principal gives the subtraction $e^{\alpha\tau}(X_1-X_2)/N=e^{(\alpha-1)\tau}/2$.

For $L/2\le\tau\le L^2$ move only the actual primitive pair terms to $\Re s=\Re t=1.005$. Their signed orthogonality enforces $m+n\equiv0\bmod d'$ rather than equality of residues. Splitting at $m=n$ bounds the sum for $m+n=jd'$ by $O((jd')^{-1.005}\log(2jd'))$. After summing $j$ and multiplying by $\varphi(d')$ the cost is bounded uniformly. The double integral therefore costs
\[
 N^{-1+o(1)}e^{\alpha\tau}(Ne^{-\tau})^{1.01}
 \le N^{-0.495+o(1)} .
\]
The arithmetic and principal terms here are exponentially small by the spatial tails and the upper sieve.

For the model the parity discrepancy has modulus at most two per $q$, with total cost $N^{-1+o(1)}$ on the original lines where $|e^{(\alpha-z)\tau}|=1$. By [GWX (3.10)–(3.13)](https://arxiv.org/html/2611.18825v1#S3.SS3) the gamma difference with its factor $1/2$ and $\Xi(z)$ gives $q^{-z}\Gamma(1-s)\Gamma(1-t)/\Gamma(1-z)$. The beta integral for $0<\alpha<\Re s<1$ now yields, writing $\widetilde F$ for the Mellin transform of $F=W*W$,
\[
 \frac1N\sum_{q\mid N,\ q>1}\varphi^*(q)
 \frac1{2\pi i}\int_{(\alpha)}
 (N/q)^zD_q(z)\widetilde F(z)(1-2^{-z})e^{(\alpha-z)\tau}\,dz.
\]
Here $D_q(z)$ is the arithmetic factor of GWX. The shifted Fourier bounds with finitely many inserted powers give polynomial-in-$B$ bounds for fixed logarithmic derivatives of $W$. Splitting the convolution at half its argument gives $O(B^{O(1)}\min(v^{3.08},v^{-2.04}))$ for the corresponding derivatives of $F$. Thus $\widetilde F$ decays rapidly with polynomial costs in the needed strip through $1.02$. No uniform moving-line ratios conjecture is used.

Move to $1.02$ for each $q>1$ where the finite Euler factors cancel the pole at one. Complete at $q=1$ on that line. [GWX Proposition 2.1](https://arxiv.org/html/2611.18825v1#S2.SS2) gives $(N/q)^z(h/q)^{-z}=(N/h)^z$, and the conductor sum imposes $h=kN$ with coefficient $\varphi(N)\mathfrak S(kN)$. Inversion gives precisely $e^{\alpha\tau}\mathscr P(\tau)$. In subtracting the conductor-one integral the pole contributes
\[
 \widetilde F(1)(1-2^{-1})e^{(\alpha-1)\tau}=e^{(\alpha-1)\tau}/2 .
\]
The $1/4$-line error is $O(N^{-3/4}B^{O(1)} e^{(\alpha-1/4)\tau})=N^{-3/4+o(1)}$ even on the extended negative interval. The actual and explicit principal terms therefore cancel in their difference. The first-derivative correction from §1 costs $N^{-1+\pi/100+o(1)}$ uniformly by its frequency $L^1$ bound. All finite-interval costs survive multiplication by $O_M(L^2)$.

For $\tau>L^2$ move both full lines to $1/2+2/L$ using the parity identity. The resulting absolute envelope $B^{O(1)}e^{\pi B-2\tau/L}$ integrates to $N^{-2+\pi/100+o(1)}$. The spatial tails of both comparison expressions decay exponentially. This proves (A). For fixed $N$ a shift in the other direction to $1/2+1/(2L)$ is also allowed by GRH and $\Re z>0$. It gives $O_N(e^{\tau/L})$ for $\tau<0$, sufficient for absolute inversion if desired. This last estimate has no useful uniform constant for the negative-time analysis.

## 3. The $L^1$ cost of the negative gap and the limiting profile

For clarity, write both expressions with measures on $0<r<1$. Set $R=kN$ and
\[
 d\mu_k(r)=\frac{\varphi(N)}{N^2}
   \sum_{\substack{m+n=R\\(mn,N)=1}}\Lambda(m)\Lambda(n)\,\delta_{m/R}(dr),
 \qquad d\nu_k(r)=k a_k\,dr,\qquad
 a_k=\frac{\varphi(N)}N\mathfrak S(kN).
\]
With either measure $\omega_k$ the unsigned term indexed by $k,j$ is
\[
 j e^{(1+\alpha)\tau}\int W(br)W(b(1-r))\,d\omega_k(r),\qquad
 b=jk e^\tau.                                                     \tag{B}
\]
For the integral model this follows by substituting $v=br$ into $F(b)$. Both measures have total mass $O(k^2/\varphi(k))$ by [the upper sieve and local product](../audit-dilation.md). For $jk\ge2$ and $\tau\ge-c$, $b/2\ge3/4$. The larger coordinate contributes $O(B^{-1}b^{-2.04})$, including on the interval from $3/4$ to one. For the other use $\int_{\mathbb R}W(xe^\tau)d\tau=W^*(0)=2$ for every $x>0$. The remaining factor $e^{(\alpha-1.04)\tau}$ is bounded. Therefore the integral of all these contributions is
\[
 \ll B^{-1}\sum_{k\ge1} k^{-1.04} k/\varphi(k)\ll B^{-1}.
\]
This uses positivity only for the absolute majorants. On a miss, the case $j=k=1$ for $\mu_1$ costs $O(B^2L^3/\sqrt N)$ on $[-c,\log2]$ by proper powers. The same large-coordinate argument works thereafter.

The only remaining term is $-a_1 e^{\alpha\tau}F(e^\tau)$. Put $t=B\tau$, $s=B(e^\tau-1)$ and $w_B(s)=W(1/2+s/B)/B$ extended by zero. The local proof in [the rate review](audit-c3-rate-transfer.md) gives $w_B-w=O(B^{-1/2})$ for $|s|\le B^{1/4}$ and $|w_B|+|w|\ll(1+s^2)^{-1}$ everywhere, where $w=\pi^{-1}\operatorname{sinc}^2$. These facts depend on $B$ alone. Thus $\|w_B-w\|_1\ll B^{-1/4}$, and Young gives the same for $w_B*w_B-H$ with $H=w*w$. The exact identity $F(e^\tau)/B=(w_B*w_B)(s)$ and
\[
 e^{\alpha t/B}dt=(1+s/B)^{\alpha-1}ds,\qquad 1+s/B\ge3/4
\]
show the convolution error is still $O(B^{-1/4})$ on the whole enlarged side $\tau\ge-c$.

For $|t|\le A_0=B^{1/4}$, $|s-t|\ll t^2/B$ and $H'$ is bounded. The substitution error is $O(A_0^3/B)$, and the exponential multiplier error on $H(t)$ is $O(\alpha A_0/B)$ by integrability. For $|t|>A_0$ in this range, $|s|\ge3|t|/4$ by the mean value theorem. Use the weighted Jacobian on $H(s)$ and ordinary integration on $H(t)$ for total $O(A_0^{-1})$. The omitted tail $t<-cB$ costs $O(B^{-1})$. This proves (4) without using a positive-time norm for the negative side.

## 4. Check of the frequency conclusion

Use $g(\tau)=\int G(u)e^{-iu\tau}du$. The inversion factor $1/(2\pi)$ and evenness of $H$ give exactly $P(u)=-a_1(1-|u|/(2B))_+^2/(2\pi)$. Since $a_1$ is bounded below uniformly for even $N$, $|P(u_0)|\gg\delta^2$ at all the stated centers. The inverse transform on $\tau<-c$ has multiplier $e^{Y\tau}$ at $u_0-iY$. Hence the continuation is in the lower half-plane and its point bound is $O(B^{C_1}e^{-cY}/\sqrt Y)$ by Plancherel and Cauchy. The boundary supremum follows by subtracting $P$ and the uniform $L^1$ inversion error from $G$. The fixed-$N$ contour observation in §2 even permits continuous representatives.

With $Y=C_2\log B$ the center value of $Q=1+J/P(u_0)$ has modulus at least $1/2$. Its logarithm obeys the subharmonic Poisson inequality since the $H^2$ part has a harmonic squared majorant. For example, pull back by $u_0-iY(1+w)/(1-w)$ to the disk, apply Jensen and use bounded positive logarithms and Fatou for the negative parts. The assumed small values of $f_N$ in the interval imply $|Q|\ll_\delta B^{-\epsilon}+B^{-1/4}+MY/B$ because $|N^{\alpha+iu}|=e^2$ and $\operatorname{Lip}(P)=O(1/B)$. With $\rho=\min(\epsilon,1/4)/2$, let $p$ be the Poisson mass of the rest of the line. Then
\[
 -\log2\le ((D+\rho)p-\rho)\log B .
\]
Thus $p\ge\rho/(2(D+\rho))$ eventually. Choose $M$ so that $1-(2/\pi)\arctan M<\rho/(4(D+\rho))$. The Poisson density is at most $1/(\pi Y)$, yielding the claimed fraction $\pi\rho/(8M(D+\rho))$ on the interval of length $2MY$. All constants are uniform in its center. This proves the frozen (1), and partition proves the stated longer-interval consequence inside the box.

## 5. Further deduction with a fixed depth

The same proof yields (1) for every interval of some **constant** length $A=A(\delta,\epsilon)>0$ inside the indicated box, with a constant positive fraction. It suffices to show
\[
 \int_{-\infty}^{-c}|g(\tau)| e^{2\tau}\,d\tau\ll1.                       \tag{C}
\]
Indeed for $Y>2$, (C) gives $|J(x-iY)|\ll e^{-c(Y-2)}$ uniformly in $x,N$. Choose a fixed $Y$ large enough in terms of $\delta$ to obtain the same center bound as in §4. The rest of that argument still works, with $A=2MY$ fixed. The polynomial threshold $B^{-\epsilon}$ is retained.

Here is a proof of (C). For any interval $I_0\subset(0,1)$ of length at most $1/B$, the two measures of §3 satisfy
\[
 \mu_k(I_0)+\nu_k(I_0)\ll\frac{k^2}{B\varphi(k)}.                         \tag{D}
\]
For $\mu_k$ apply [the Selberg calculation](../audit-dilation.md#2-upper-sieve-and-model-lines-3152) to $m(R-m)$ on the interval $m/R\in I_0$, $R=kN$. For each squarefree modulus the forbidden-class count has the same remainder $O(\nu(d))$, where $\nu(p)=1$ at primes dividing $R$ and $2$ elsewhere. The quadratic form and the lower bound for its denominator are unchanged, while the main count is at most $R/B+1$. With radius $Z=R^{1/12}$ this yields at most
\[
 O\left((R/B+1)\frac{R}{\varphi(R)\log^2 R}+Z^6+2Z\right)
\]
prime pairs, including the small-prime endpoints. Weight by $\log^2 R$ and add $O(\sqrt R\log^3 R)$ for higher powers. As $B\le\log R$, these errors are absorbed by $O(R^2/(B\varphi(R)))$ uniformly in $k$. Multiplying by $\varphi(N)/N^2$ proves (D). The model is immediate from $a_k\ll k/\varphi(k)$. This argument only uses an upper sieve on intervals with ambient length $R/B$, allowing any smaller intervals by majorization.

For each $j,k$ integrate (B) against $e^{2\tau}d\tau$ on negative time. If $b=jk e^\tau$ is outside $[1/4,2]$, the product of weights is $O(b^{-2.04})$. At $b>2$ use the larger coordinate and $\|W\|_\infty\ll B$. At $b<1/4$ both coordinates are small, where $W(v)\ll B^{-1}v^{1.04}$. This part therefore costs
\[
 \ll j(jk)^{-2.04}\frac{k^2}{\varphi(k)}
 \int_{-\infty}^{0}e^{(3+\alpha-2.04)\tau}d\tau ,
\]
summable over $k$ and $j=1,2$.

For $1/4\le b\le2$ at least one of $br,b(1-r)$ is at distance at least $b|r-1/2|$ from $1/2$. Using the common spatial envelope on that factor and $W^*(0)=2$ on the other gives
\[
 \int_{\{1/4\le b\le2\}} W(br)W(b(1-r))\,d\tau
       \ll\frac{B}{1+B^2(r-1/2)^2}.
\]
If the more distant factor switches, bound by this pointwise envelope times the sum of the two remaining possible factors before integrating. Partition $r$ into intervals on either side of $1/2$ at distances between $n/B$ and $(n+1)/B$. By (D) the integral of the last display against either measure is $O(k^2/\varphi(k))$ since $\sum_{n\ge0}(1+n^2)^{-1}<\infty$. On this portion with $\tau\le0$ the remaining factor $j e^{(3+\alpha)\tau}$ is at most $8j/(jk)^3$, so the total is bounded by a constant times $\sum_{k\ge1}1/(k\varphi(k))<\infty$.

Consequently the weighted arithmetic and model integrals over the entire negative axis are absolutely bounded by a common constant. Apply (A) on $[-M_0\log B,-c]$ with fixed $M_0$ chosen after the exponent in (2). For $\tau<-M_0\log B$ use
\[
 \int_{-\infty}^{-M_0\log B}|g(\tau)| e^{2\tau}d\tau
 \le \tfrac12 B^{-2M_0}\|g\|_2\ll B^{C-2M_0}
\]
by Plancherel, taking $2M_0>C$. This proves (C) and the fixed-length deduction. The argument is conditional on the original GRH input, and supplies no upper estimate for the frequency set needed to rule out a miss.
