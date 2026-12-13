# Independent audit of the finite imaginary displacements

12 December 2026. Reviewer lean_check. Paper only, with the primitive GRH and level-one RH input of [the base identity](ratios/small-box.md). The assignment fixes [the reviewed text](ratios/finite-shifts.md) at SHA-256 5cd7f3708f88aa08e5d603b6ed22162fedf068fc97d1f12cea3b96ce6ec5dd04. I also checked the cutoff calculation in [compact-transfer](scout/compact-transfer.md) at ba6d142a37e5c8a9025450725d42ab594abc0592661e2861816dea34ea9ccb78.

**Verdict.** I find (7) and (8) valid as conditional projection identities with their stated errors. The hypothesis changes from derivatives to values on a finite list of displacements. The signed combination recovers the same unknown correlation to within the stated remainder. The independent sample tolerance loses a factor of order $L^2$, and each sample still uses a continuous two-dimensional integral. I find no proof of either proposed ratios bound, of a strict weakening in mathematical difficulty, or of an unconditional prime-pair conclusion. The cutoff calculation also checks out. Sections 1–5 below are the review. Section 6 records a separate observation for possible further review.

## 1. Exact parity relation and directional coefficient

Write $a=s+iw$, $b'=t-iw$. From the functional equation in [GWX (3.3)–(3.4)](https://arxiv.org/html/2611.18825v1#S3.SS1), the actual parity sums multiply by $q^z H_e(a,b')$ on swapping and reflecting the numerators. The root numbers cancel. The two explicit parity terms swap by $X_{q,e}(a)X_{q,e}(1-a)=1$. Since $a+b'-1=z$ at every $w$, the factor $q^{-z}$ removes all conductor dependence in this multiplier. With $S_e=(2/N)\sum_{q\in\mathcal Q} E_{q,e}(a,b';s,t)$ we get
$$
 U_w=S_0+S_1,\qquad D_w=H_0 S_0+H_1 S_1,\qquad
 (2D_w-k_w U_w)/d_w=S_0-S_1.
$$
Taking coefficients on the right already accounts for variation of the determinant and the gamma multipliers. No separate first-derivative correction from (5) of the base identity survives this operation.

The determinant has the stated sign and factor $-4(2\pi)^{-1-z}$. On the closed disk $|w|\le1/32$ its gamma arguments have real parts strictly between zero and one, while $0<\Re z<1$ excludes all sine zeros. The two numerator zeta arguments $1\pm z$ stay fixed. The reciprocal zeta arguments are $1+z\pm iw$ or $1\pm iw$. RH and the removable zero of the reciprocal at one justify these throughout the disk. Deleted Euler factors have no zeros there. For both residual Euler products, the local difference from one in [GWX (2.1)](https://arxiv.org/html/2611.18825v1#S2.SS1) is $O(p^{-2+4\eta+2r})$, summable uniformly for large $N$. Denominator character values are nonzero by GRH. These bounds also hold on a slightly larger disk, sufficient for Cauchy's formula.

Multiplying the two Taylor expansions of the actual ratio gives exactly
$$
 [w^2]=Y_\chi(s)Y_{\bar\chi}(t)
 -\frac{L''(s,\chi)}{2L(s,\chi)}
 -\frac{L''(t,\bar\chi)}{2L(t,\bar\chi)}.
$$
The signs come from $i(-i)=1$ and $i^2=(-i)^2=-1$. On either numerator axis through $(s,t)$ the direct model equals one and the reflected model vanishes by a reciprocal zeta zero. Hence the pure derivatives vanish and the mixed model coefficient is $+M_q^-$ by the [base audit](audit-ratios.md). The exact residual vanishes at $w=0$. Conjugating the characters and reversing both Mellin heights proves $J(-w)=\overline{J(w)}$ for real $w$, so the even coefficients are real.

## 2. Single-variable terms

The coefficients of $L''/L$ are $\chi(m)g(m)$, where $g=\Lambda*\Lambda+\Lambda\log$ is nonnegative, $g(1)=0$, and $1*g=\log^2$ by differentiating the zeta series twice. In particular $g(m)\le\log^2 m$. Primitive orthogonality with the signed parity weight leaves progressions $m\equiv-1\bmod a_0$, $a_0\mid q$, for units, with nonunits contributing zero. On $\Re s=1.005$ the progression sum without its $\varphi(a_0)$ multiplier is
$$
 \ll a_0^{-1.005}\log^2(2a_0).
$$
For $a_0\ge3$ the first term is at least $a_0/2$, and for $a_0=1,2$ excluding one suffices. Multiplying by $\varphi(a_0)$ leaves a bounded cost. Moving the line is legitimate by GRH and Mellin decay. The full-line $2/N$ average costs at most $O_B(N^{-1+0.505}\sum_{q\mid N}\tau(q))=N^{-0.495+o(1)}$. The other full-line integral is $N^{-1/2}W(1/N)$ or $N^{-1/2}V(1/N)$, of order $O_B(N^{-1.54})$.

On the original line the local zero expansion and a radius $\eta/2$ Cauchy estimate give $|Y'+Y^2|\ll L^4(1+|x|)^2$. With $E_T=\exp(-0.51be^T)$ the rectangular cutoff therefore costs at most
$$
 O_B\big((N^{-0.495+o(1)}+L^4 E_T)(N^{-1.54}+E_T)\big)
$$
for the whole truncated product. The two factors separate exactly. At $be^T=8\ell$ the logarithmic term is $L^{-4.16}$. At $be^T=L$ the largest term is at most $N^{-1.005+o(1)}$. Both leave room for the errors in (4) of the base identity. This proves (8).

## 3. The moving denominator on the fixed disk

I checked the sinc-square argument including its normalization. With $D_0=\ell/2$, the Fourier transform in the stated convention is $(\pi/D_0)(1-|u|/(2D_0))_+$. A primitive character of conductor $q>1$ is nonprincipal. Its completed function has no principal pole. The functional equation on the left vertical line gives the conjugate of the right-line integral after reversing the height, also for complex characters. This produces the digamma real part with coefficient $1/(2\pi)$ and the prime sum with coefficient $-1/\pi$, phase $m^{-iv}$. The horizontal sides can avoid all zeros by distances $\gg 1/\log(q(2+|x|))$ along selected ordinates using the unit-strip count. The quadratic decay at fixed $N$ then suffices. On the initial right line the series is absolutely convergent. Each Fourier integral can subsequently be shifted before using its compact transform.

The digamma and conductor cost is $O_B(L/D_0)$ and the prime cost is $O(\sqrt L/D_0)$ by support $m\le e^{2D_0}=L$ and partial summation. Positivity on GRH gives the claimed short-interval count with multiplicity. In the horizontal integration of $\Re Y$, the innermost band costs $O((L/D_0)\log L)=O(L)$. Each outer shell has $O(L/D_0)$ zeros, and
$$
 \sum_{1\le j\le D_0}(1+\log(D_0/j))=O(D_0)
$$
by Stirling. The regular part costs $O_B(L)$. This gives a polynomial bound for the inverse even at the height of a multiple zero. The remaining numerator, reciprocal zeta, Euler and gamma estimates give $|J|\le N^{A_B}$ using the exact parity identity. This argument works for either height in the reviewed text and supplies no smallness of the residual.

## 4. Sampling and what its precision implies

For the variable $u=w^2$, the basis polynomial for $j\ge1$ has derivative at zero
$$
 \frac1{j^2h^2}\prod_{k\ne j}\frac{k^2}{k^2-j^2}
 =\frac{2(-1)^{j+1}}{j^2h^2}\frac{(n!)^2}{(n-j)!(n+j)!}.
$$
The even part divides the sum of opposite samples by two. The constant polynomial fixes the central term. As direct checks, $n=1$ gives $c_1=1/(2h^2)$, while $n=2$ gives $(2/3,-1/24)/h^2$, reproducing the quadratic and killing the quartic. In general
$$
 \frac{n}{n+1}h^{-2}\le\sum_{j=1}^n |c_j|\le(\pi^2/6)h^{-2}.
$$
The Taylor tail on $|w|\le nh=r/4$ is at most $(4/3)N^{A_B}4^{-(2n+1)}$. Thus the aggregate error is $O_B(n^2N^{A_B}4^{-2n})=O_B(N^{-1})$ for the stated choice of $C_B$. This proves (7), including its factor two. The largest imaginary displacement is exactly $1/128$.

The projected absolute criterion $o_B(L^{-2})$ per sample gives $o_B(1)$ in (7). The extra $\ell$ in the pointwise criterion comes from integrating $(\eta+|x+y|)^{-1}$ with the decaying envelope, uniform since $z$ is invariant. The one-sided test retains the previously checked margin because $3.01(\pi-3)/2<0.22$. A polynomial disk estimate alone supplies none of these inputs. Conversely a bound on a single coefficient cannot control higher even coefficients at finite displacements. The fixed-offset statement of GWX does not supply a uniform estimate at the moving denominators and displaced numerator lines here.

## 5. Comparison with the compact cutoff

For $E(x)=\exp(-1/x)$ at $x>0$, the circle of radius $x/2$ has $\Re(1/z)\ge 2/(3x)$. Cauchy gives $(3^n)(n!)^2$. The reciprocal recursion closes since $18\sum_{j\ge1}(3/57)^j=1$. Products and affine scaling give the successive pairs $(9,60)$ and $(81,1920)$ in the notation of [compact-transfer](scout/compact-transfer.md). The representative-per-block argument gives $S_2(n,k)\le\binom nk k^{n-k}$ and $k^{n-k}k!\le n!$. Dividing the composition estimate by $(n!)^2$ leaves at most $81\sum_k\binom nk 1920^k$. The final multiplier $e^{y/2}$ raises the base to at most 1922. The same bound holds with $e^{\sigma y}$ for $1/2\le\sigma\le1$ on the support.

The chosen integer order yields $81\cdot4^{-n}\le324 e^{-\kappa\sqrt{|t|}}$ with $\kappa=\log 2/\sqrt{1922}$. The support length is less than one. Summing the dyadic count against this decay gives $O(T\log(2NT)e^{-\kappa\sqrt T})$. The full sum is $O(L)$ by the same estimate from fixed height and the bounded-height zero count. At $4096L^2$ the square change is $O(L^4N^{-64\kappa})$ with $64\kappa>1$. The omitted conductors cost $O(L^2\sqrt N\,\tau(N)/\varphi(N))=N^{-1/2+o(1)}$. The calculation preserves central multiplicities and parity. This comparison checks the cutoff only. It does not certify a bound on the retained quadratic moment.

## 6. Separate reviewer derivation for further checking

**One displacement at higher precision.** For the logarithmic-scale target take $r_0=1/(10L^2)$ and $h_0=L^{-6}$. In fact $J$ stays bounded on this smaller disk. Use $S_0-S_1$ first, so no absolute determinant loss occurs in the disk bound. For $|w|\le r_0$, every segment from $s$ to $s+iw$ and from $t$ to $t-iw$ stays at distance $\ge\eta/2$ from nontrivial zeros. The unit-strip count and local expansion give $|Y|\ll L^2$ for heights up to $4096L^2+1$. Integrating along the segments bounds each ordinary actual ratio by $\exp(O(r_0 L^2))$.

For the direct model, $\zeta_q(1+z)/\zeta_q(1+z\pm iw)$ is bounded by integrating its logarithmic derivative of size $O(L)$ in $\Re s\ge1+\eta$. For the reflected model the two reciprocals at $1\pm iw$ are each $O(|w|\ell^C)$ by the simple pole and the finite factors. Splitting primes dividing $q$ at $L$ gives $\exp(O(\sum_{p\mid q}1/p))\ll\ell^C$, since $p^{2\eta+r_0}=O(1)$ there. The product at $1\pm z$ is $O(L^2\ell^C(1+|x|+|y|)^C)$. Both residual products are bounded, and the direct $X_{q,e}(a),X_{q,e}(b')$ stay bounded by Stirling. Thus the integrated parity difference is $O_B(1)$, using $\sum_{q\mid N}\varphi^*(q)=\varphi(N)$ and rapidly decreasing weights. By the even Taylor part,
$$
 \left|\frac{\Re J(h_0)}{h_0^2}-[w^2]J\right|
 \ll_B h_0^2 r_0^{-4}=O_B(L^{-4}).
$$
This replaces the finite linear combination in (7) by $\Re J(h_0)/h_0^2$ to its logarithmic precision. An independent $o_B(1)$ error target now asks for $\Re J(h_0)=o_B(L^{-12})$. The sample count shrinks at a substantial precision cost.

**Compact common weight.** Keep the $2/N$ in $U_w,D_w$ and call the integral with two compact $W$ factors $J_{WW}$. Use $q>\sqrt N$ and $T=4096L^2$. Combining the stated compact arithmetic transfer with the [single-product normalization](audit-ratios.md) gives the candidate identity
$$
 \frac{\varphi(N)}N(cL+M-K_{\rm cut})
 =\frac{\varphi(N)}N\mathfrak S(N)c
 +\sum_{j=1}^n c_j\Re J_{WW}(jh)+O(N^{-1/2+o(1)}).
$$
Indeed only the multiple $1$ lies inside the convolution support and $(W*W)(1)=c$ by symmetry. The principal mass $(\int W)^2$ cancels its completion residue. The coefficient in front of the signed projection is $1/2$ because the arithmetic statistic is normalized with $1/N$. In the parity form of (4) all full-line model factors grow at most polynomially in the heights. The cutoff of §5 beats the polynomial factors at $T=4096L^2$, and the complementary full-line integral of §2 vanishes since $W(1/N)=0$. The inverse-denominator proof of §3 still applies because $\log(q(2+T))=O(L)$. This argument uses the parity identity before contour estimates. Separate polynomial pointwise bounds on $U,D$ do not absorb the inverse determinant near $x=-y$ for this long compact box.

For logarithmic accuracy only, keep $K_{\rm cut}$ as given and reduce the ratios box to $T_0=65536\ell^2$. Here $\kappa\sqrt{T_0}=256\kappa\ell>4.047\ell$. Summing the Mellin tails over unit bands incurs a polynomial in $\ell$. For the actual factors the unit-band $L^1$ bound for $Y$ from the base identity is $O((L+\log(3+|v|))\ell)$. Thus the double-line truncation is $O(L^2\ell^C e^{-\kappa\sqrt{T_0}})=o(L^{-2})$, including the explicit terms. In §2 the complementary integral vanishes on the full line, so the purely truncated product costs $O(L^4\ell^C e^{-2\kappa\sqrt{T_0}})$. The single displacement then replaces the sum by $\Re J_{WW}(h_0)/(2h_0^2)$ with total remainder $o(L^{-2})$. On this shorter box the absolute inverse loss is at most $L(1+T_0)^C e^{\pi(T_0+1)}=N^{o(1)}$. A uniform fixed power saving on both aggregated errors there would suffice. No such estimate has been obtained. This section is a reviewer proposal requiring a separate non-author check before reuse.
