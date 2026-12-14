# R88 · A signed smooth-only twin tester by composite-label inversion

**Precise claim.** We give a second transfer on the *same* rough sample as [R87 (10)](../../round87/literature/edge-mix.md) and [LD7](../../round87/long-divisors/complementary.md). Here the short side is calibrated by a delay integral, and **every term left in the signed test has no prime divisor exceeding \(X^{.5127}\) on the whole \(dm\)**. The terminal \(d=n\) is absent. The weight depends only on d before multiplying by the rough cut and \(\log m\); on squarefree d its sign is \(-\mu(d)\). We have not bounded that signed sum by the twin threshold. This is not additive to another transfer that removes the giant-prime arm by a one-sided inequality.

## 1. The test, including its norm

Keep \(I=(X,2X],\ h=\pm2\) **separately**, \(P=1_{\mathbb P}\), \(L=\log X,\ v(t)=\log_X t,\ \mathfrak S=2\prod_{p>2}(1-(p-1)^{-2}),\ H=\mathfrak S X/L^2\). Put
\[
 [F]=H^{-1}\sum_{n\in I}F(n)P(n+h),\quad
 w(x)=\tfrac12 1_{(.161,.170]\cup(.206,.46]}(x)+1_{(.46,\infty)}(x),
 \quad f'(n)=-P(n)+\sum_{n=pq,\ p<q\ {\rm prime}} w(v(p)).
\]
Use \(m_*=-1+\int_0^{1/2}w(x)\,dx/(x(1-x))\) and \(R=[f']-m_*+o(1)\) from [R86b](../../round86/lead/fixed-axis.md). Set
\[
 u=10000,\quad\delta=1/u,\quad r_*=20,\quad s=4913,\quad j=4873,
 \quad \theta=j/u,\quad Y=X^\delta,\quad B=X^\theta,\quad D=Y^s,\quad U=X/B,\quad J(n)=1_{P^-(n)>Y}.
\]
Here B denotes a **cutoff**, not a twin count. Write \(\mathbf1\) for the constant arithmetic function. Let \(b(1)=-1,\ b(p)=w(v(p))\) on primes, zero otherwise. On \(a\le B\), define
\[
 a_0(a)=\frac{(\mu*b)(a)}{1-v(a)},\qquad c_0(a)=(\mathbf1*a_0)(a).
\]
We retain composite labels; the rule below has **signed**, not probabilistic, edge shares. For a scalar \(\lambda\) defined in (9), let
\[
 c(a)=
 \begin{cases}
 c_0(a),&a\le B,\\
 \lambda/(1-v(a)),&B<a\le\sqrt X,\ a\ \text{prime},\\
 (1-\lambda)/(1-v(a)),&\sqrt X<a\le U,\ a\ \text{prime},\\
 0,&\text{otherwise}.
 \end{cases}
 \qquad A(d)=1_{P^+(d)\le U}(\mu*c)(d).
\]
Then, with \(P^+(1)=1\),
\[
 \boxed{\;
 E_{\rm sm}=\frac{1}{HL}
 \sum_{\substack{dm\in I,\ d>D,\ m>Y\\P^+(dm)\le U}}
 J(dm)\,P(dm+h)\, A(d)\log m,\qquad
 \limsup_X |R-E_{\rm sm}|<5\cdot10^{-42}.
 \;}                                                               \tag{1}
\]
The tiny constant is a **replacement** budget, not a bound for \(E_{\rm sm}\). For example \(\liminf E_{\rm sm}\le.71512-5\cdot10^{-42}\) would suffice by R86b; this upper bound remains unproved. Since \(m<2X/D<U\) eventually, the smooth cut in (1) may be implemented by the displayed d-only cut. Also \(J(dm)=J(d)J(m)\).

## 2. Why the vanished terms need no repayment

The arithmetic identity used in [LD4](../../round86/long-divisors/factor-block.md), in the opposite direction, gives
\[
 (1-v)c_0+c_0*(\Lambda/L)=b.                                        \tag{2}
\]
Indeed \(v(f*g)=(vf)*g+f*(vg)\) and \(v\mathbf1=\mathbf1*(\Lambda/L)\). Conversely if \(\sum_{d\mid t}A(d)(1-v(d))=b(t)\) is imposed for **every** \(t\le B\), ordinary Möbius inversion forces the displayed \(a_0(t)\); this does not force the edge extension. For p prime \(c_0(p)=(w(v(p))+v(p))/(1-v(p))<3\); \(c_0(1)=-1\). At a composite a the recursion has total absolute coefficient \(v(a)/(1-v(a))<1\) on proper divisors. Thus \(|c_0|\le3\) even on powers. For squarefree a every such predecessor is \(a/p\), so \(c_0(a)\) has sign \(-\mu(a)\). The edge shares below satisfy \(-.13816<\lambda<0\); hence \(|c|\le3\), and
\[
  .447< -\mu(d) A(d)\le3\tau(d)
       \quad(d\le 2X,\ P^+(d)\le U,\ \mu^2(d)=1)                       \tag{3}
\]
eventually. The unit contributes 1; at most two primes in \((B,\sqrt X]\) each cost at most \(2|\lambda|\); every other term is nonnegative after this sign change. If desired, rows with a square divisor \(p^2,\ p>Y\) in n cost \(o(H)\): use \(X\sum_{p>Y}p^{-2}+O(\sqrt X)\) and \(\tau(n)=O_u(1)\) on J.

Consider the full expression \(F(n)=\sum_{d\mid n} A(d)v(n/d)\). We prove \([JF]=[f']+o(1)\).
* If \(q=P^+(n)>U\), put \(t=n/q<2B\). Then q occurs once and the allowed d's are exactly the divisors of t. For \(t\le B\) this gives **pointwise**
\[
 F(n)=\sum_{d\mid t}a_0(d)(1-v(d))+(v(n)-1)c_0(t)
      =b(t)+(v(n)-1)c_0(t).                                        \tag{4}
\]
Here \(b(t)=f'(n)\), including \(t=1\) and every composite t. At \(B<t<2B\), both sides are \(O_u(1)\) on J and the count weighted by \(P(n+h)\) is \(o(H)\). Indeed, for each rough t the two-form upper sieve on q and \(tq+h\) costs \(O_u(H/t)\); the local factor \(\prod_{p\mid t}(p-1)/(p-2)\) is bounded because \(\Omega(t)\le u+O(1)\). By the dyadic argument of [R87 §1 (2)](../../round87/literature/rough-labels.md) at fixed \(\alpha=\delta\), the rough reciprocal mass of this strip is \(O_u(1/L)\), and of the whole range \(t\le2B\) is \(O_u(1)\). The same bound thus pays the \(O(1/L)\) error in (4). This is why one cannot simply delete all terms containing a giant prime at the old coefficients. Equivalently extend c on \(qt\) by \(c(qt)=c_0(t)\) for \(q>U,t\le B\): \((\mu*c)(qt)=0\) there by pairing opposite divisors, and (4) is unchanged.
* If \(P^+(n)\le U\), all divisors are allowed, so \(F(n)=\sum_{a\mid n} c(a)\Lambda(n/a)/L\). For \(a\le B\) a prime quotient would exceed U, impossible. Higher powers over all labels cost \(O(L\sum_{a\le U}\sqrt{X/a})=O(LX^{.75635})=o(H)\), and squares may also be charged separately. A genuine prime quotient against a larger label requires \(n=pq,\ p<q\) with \(p>B\). If \(p\le\sqrt X\), the two marked terms add to \(1+O(1/L)\), since \(1-v(q)\ge\theta\). If both exceed \(\sqrt X\), the smaller p is in a single dyadic band and its mass is \(O(H/L)\). All such rows together cost \(O(H)\) by the same upper sieve. No prime n occurs here.
* All nonzero \(f'\) rows satisfy J for large X. The long split gives \(F=F_{\le D}+F_{>D}\). On J, \(m=1\) contributes exactly zero, and all other m exceed Y. In particular \(m<2X/D<U\) when \(d>D\), so \(F_{>D}\) is **identically zero** when n has a giant prime; there is no conditional selection on the sign of that arm. Thus \([JF_{\le D}]+E_{\rm sm}=[f']+o(1)\).

## 3. Many-label short cost

Use [LD2 (5)–(8)](../../round86/long-divisors/rough.md) with the same \(u,s,r_*\), and [R87 (6)](../../round87/literature/rough-labels.md) with the following necessary multiplicity modification. Put
\[
 k(z)=e^{-\gamma}\left((u-s)\rho(s-z)+\int_0^{s-z}\rho(v)\,dv\right),\quad
 b_*=\frac{2(.7)^{2r_*}}{(2r_*)!}\bigg(1-\frac{.49}{(2r_*+1)(2r_*+2)}\bigg)^{-1}
\]
for \(0\le z\le s\), where \(\rho\) is Dickman's function and \(\gamma\) Euler's constant. Then
\[
 \limsup_X\left|[JF_{\le D}]
 -\sum_{a\le D}\frac{J(a)c(a) k(uv(a))}{\varphi(a)}\right|
 \le T=3us^2\,b_* /(1-b_*).                                         \tag{5}
\]
Indeed in the post-sieve BV terms \(d=at\) is recovered from \(de\) by deleting all primes \(\le Y\), and \(de\le X^{.4997}\) since \(e\le Y^{84}\). The multiplicity at fixed d is at most \(3\tau(d)\le3\cdot2^s\), a **fixed** constant, so the total BV discrepancy is \(o(1)\). But using this crude multiplicity in the surviving model gap would ruin (5). Instead sum the numerical error over d using
\[
  \sum_{d\le D}J(d)\frac{\tau(d)}{\varphi(d)}
 \le\prod_{Y<p\le D}\left(1+\sum_{l\ge1}\frac{l+1}{\varphi(p^l)}\right)
 =(1+o(1))\prod_{Y<p\le D}(1-1/p)^{-2}=(1+o(1))s^2.
\]
This gives (5) by the same upper/lower bracketing, since \(0\le v(n/d)\le1+o(1)\). Removing the repeated-prime discrepancy in \(\varphi(at)\) costs \(o(1)\), uniformly by \(\prod_{p\mid(at)}(1-1/p)^{-1}=1+O_u(1/Y)\); the total model mass is bounded at fixed u. The Dickman approximation is uniform through s, and \(\sum_{a\le D}J(a)/\varphi(a)\le s+o(1)\). The single-prime edge terms in (5) have limit \(\lambda C_*\), \(C_*=\int_{\theta}^{s/u}k(ux)\,dx/[x(1-x)]\) from [R87 (11)](../../round87/literature/edge-mix.md).

## 4. Delay integral and an X-independent calibration

Let \(C_X(x)=\sum_{a\le X^x}J(a)c_0(a)/\varphi(a)\) on \(0\le x\le\theta\), with \(C_X(x)=0\) for \(x<0\). Write \(B_w(x)=-1+\int_0^x w(t)dt/t\). The limiting cumulative function C satisfies
\[
 (1-x)C(x)+\int_0^x C(t)\,dt+\int_0^{(x-\delta)_+} C(t)\,dt=B_w(x).   \tag{6}
\]
**Both** displayed integrals carry a plus sign. To prove uniform convergence, sum (2) after multiplication by \(J/\varphi\). The first term gives \((1-x)C_X(x)+\int_0^x C_X(t)dt\), keeping the atom \(-1\) at 0. In the convolution replace \(\varphi(ab)\) by \(\varphi(a)\varphi(b)\) as in (5). The prime-power measure for \(\Lambda/L\) on rough arguments up to \(X^x\) has uniform cumulative value \((x-\delta)_++o(1)\) by Mertens and partial summation; powers of degree at least two give \(O(1/Y)\) at fixed u. Thus convolution contributes \(\int_0^{(x-\delta)_+}C_X(t)dt+o(1)\) uniformly since \(\sum J|c_0|/\varphi\) on this domain is bounded. Mertens also gives the right side uniformly. This proves (6) for \(C_X\) up to \(o(1)\).

Define operators on bounded functions on this interval by
\[
 (UF)(x)=\frac{F(x)}{1-x}-2(1-x)\int_0^x\frac{F(t)}{(1-t)^3}dt,\qquad
 (VF)(x)=\int_{(x-\delta)_+}^x F(t)dt .
\]
Here \(U\) used as an operator is distinct from the prime cutoff. Differentiating the primitive shows U inverts \(F\mapsto(1-x)F+2\int_0^x F\); the formula holds for a bounded measurable right side by absolute continuity of the primitive. Since \(2/(1-x)-(1-x)\le7/2\), the sup-norm bound is \(\|UV\|\le\kappa=7\delta/2\). Thus \(C_X\to C\) uniformly and
\[
 C=\sum_{i\ge0}(UV)^i C_0,\qquad C_0=UB_w
   =(1-x)\left[-1+\int_0^x\frac{w(t)}{t(1-t)^2}dt\right].             \tag{7}
\]
In particular \(\|C_0\|_\infty\le1\) by evaluating the increasing bracket at both ends. The limit is absolutely continuous on \([0,\theta]\), with the extra atom \(C(0)=-1\) when viewed from the left, and \((1-x)C'=w(x)/x-C(x-\delta)\) a.e. Since \(w(x)/x\le1/(2\cdot .161)\) on the first two bands and \(\le1/.46\) on the last, \(\|C\|_\infty\le1/(1-\kappa)\) gives total variation including that atom \(<7\). The finite sum in (5) over \(a\le B\) therefore tends to \(\int_{[0,\theta]}k(ux)dC(x)\) by partial summation against the fixed BV function k. By [LD2 §3](../../round86/long-divisors/rough.md), \(|k(ux)-1|\le(u-s+2)/40!\) throughout. Hence
\[
 \left|\int_{[0,\theta]}k(ux)dC(x)-C(\theta)\right|
       \le 7(u-s+2)/40!.                                            \tag{8}
\]

Use the **finite integral prescription**
\[
 C_{11}=\sum_{i=0}^{11}(UV)^i C_0,\qquad
 \lambda=\frac{m_*-C_{11}(\theta)}{C_*}.                              \tag{9}
\]
It depends neither on X nor on empirical twin counts. Combining (5), (7), (8), (9) proves (1) because
\[
 T+\frac{7(u-s+2)}{40!}+\frac{\kappa^{12}}{1-\kappa}
 <4.555\cdot10^{-42}.
\]
The broad numerical bracket below is only for sign and size; **its midpoint is not the calibration in (9)**.

## 5. Reproduction, scope and source comparison

Run **py -3 -B composite_check.py**, retaining [edge_mix.py](../../round87/literature/edge_mix.py) with prefix 8641C9D2. For \(\lambda\), the script brackets \(C_{11}(\theta)\) around \(C_0(\theta)+\delta(UC_0)(\theta)\). The error is at most
\[
 \frac{\kappa^2}{1-\kappa}+\tfrac72\cdot5\delta^2
 +\frac{2\delta^2}{(1-\delta)^3}.
\]
Indeed \(\|C_0'\|_\infty\le10\), whence \(|VC_0-\delta C_0|\le5\delta^2\) for \(x\ge\delta\); on the missing initial interval use the additional \(\delta\). For \(B_0=C_0/(1-x)\) integration by parts gives \(UC_0=-B_0+2(1-x)(\int_0^x w(t)\,dt/[t(1-t)^3]-1)\). The script evaluates the logarithms by enclosed rational atanh series. Results:
\[
  C_0(\theta)\simeq .0706629662,\quad
  C_{11}(\theta)=.0707305823\pm .000000319,\quad
  -.13815758<\lambda<-.13815724.
\]
On \(X=2^{18}\), with floors \(B,D,\sqrt X,U=(436,459,512,599)\), both orientations have more than 6,600 composite interior cofactor rows even with the giant prime present. All such rows have zero long contribution and satisfy (4) to absolute error \(<1.3\cdot10^{-15}\) in the full replay. For this X the nominal Y is below 2; the script independently screens to \(Y_{\rm demo}=X^{.14}\). This checks finite algebra, not an effective bound for the asymptotic errors.

The inversion in (2), the elementary prime-power convolution and the block sieve are existing ingredients; [R86 smooth-bridge](../../round86/literature/smooth-bridge.md) already contains an unweighted smooth correction. The point here is to put the composite marks into the **same log-divisor statistic** before truncating, derive the two-plus-sign control (6), pay their full multiplicity in (5), and calibrate a smooth-only bilinear target without a true-prime cofactor condition. This is a project-specific derivation, not a claim of first discovery. [LD6](../../round87/long-divisors/rough-prefix.md)'s single-mark prefix prices must **not** be copied onto (1): multiple low labels can divide one d and even a very small t can enter them.
