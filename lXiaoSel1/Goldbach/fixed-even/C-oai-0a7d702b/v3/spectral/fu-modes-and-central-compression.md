# Opposite shifts and the central Li–Liu quadratic form

12 December 2026 · C2 · Paper derivation for batch 02. The all-even problem remains open. This note uses Dirichlet GRH as an input and the indicated analytic estimates at their stated strength. No Lean build, independent acceptance, or priority claim is made.

## Result and scope

Fix $0<\epsilon<1$, $0<\rho<1/4$ and $D>0$. Subject to the inputs below, for every sufficiently large $Y$ there are at least
$$
Y\exp(-(\log Y)^\epsilon)
$$
even $N\in[Y,2Y]$ such that **both**
$$
\sqrt N\,\|P_F T_N P_F\|>(\log N)^D,
\qquad
\|P_C T_N P_C\|_{\rm HS}\le N^{-\rho}. \tag{1}
$$
Here $C$ is the closed span of *all* physical test vectors supported on $[N/3,2N/3]$, $F$ is the closed span of Fu's opposite-shift test vectors at modulus $N$, and $P_C,P_F$ are orthogonal projections. The spans vary with $N$. They satisfy
$$
P_C P_F=0,\qquad P_C T_N P_F=0. \tag{2}
$$
The first inequality in (1) violates each fixed inverse-logarithmic width prescription if $D$ is chosen sufficiently large for that prescription. The second yields the additive weighted Goldbach asymptotic on the same moduli, with power saving, simultaneously for bounded central test energy. Even the first physical scale $(0,N)$ has small compressed operator norm there, as shown below. The lower bound $(\log N)^D/\sqrt N$ on the unscaled norm is smaller than $N^{-\rho}$ for large $N$. There is no claim of a ratio gap between the actual norms.

The quantitative input behind the second assertion is a dyadic bound
$$
\sum_{\substack{Y\le N\le 2Y\\ N\ {\rm even}}}\|P_C T_N P_C\|_{\rm HS}^2
 \ll Y^{1/2}\log^3(2Y). \tag{3}
$$
The same bound holds for the squared $L^2(0,1)$ discrepancy of the normalized weighted Goldbach prefixes. A uniform prefix bound with two additional logarithms in the squared estimate follows separately. These estimates allow exceptions. In particular, (3) cannot exclude a single large positive quadratic form at a prescribed even integer.

### Exact inputs and quantifiers

Use the revised [Li–Liu preprint, (1.3)–(1.7), (2.28), (7.15)–(7.17)](https://hexagonmath.org/pdf/2612.01076v1), 59 pages, SHA-256 `0aceed91d457c9050bbe224ecab3a43cd89501f40cddd7f7dfb5dd98633457d3`. For even $N>e^{10}$ assume GRH for every primitive character of conductor dividing $N$. The Hardy strip is $1/\log N<\Re s<1/8$. The inner product is linear in the first variable. For fixed nonzero symmetric $0\le\phi\le1$ smooth and supported on $[1/3,2/3]$, set $c_\phi=\int\phi^2$, $S_N=\mathfrak S(N)$, and
$$
dA_N(u)=\frac1N\sum_{\substack{0<m<N\\(m,N)=1}}
 \Lambda(m)\Lambda(N-m)\,\delta_{m/N}(du),\qquad
\nu_N=dA_N-S_N\,du,\quad H_N(t)=\nu_N([0,t])\quad (0\le t\le1).
$$
All measures here are on $[0,1]$. Li–Liu's identity is
$$
\langle T_Nv_N,v_N\rangle=-\int \phi^2\,d\nu_N
=c_\phi S_N-\int\phi^2\,dA_N.
$$
In particular the all-even Goldbach conclusion would follow, for one such fixed $\phi$, from an upper bound $c_\phi S_N-N^{-0.49}$ for every sufficiently large even $N$. Removing proper prime powers costs $O(N^{-1/2}\log^2 N)$, since there are $O(\sqrt N)$ such integers below $N$. The particular bound would give $\gg N^{0.51}/\log^2 N$ ordered prime pairs. This is a sufficient test.

Hypothesis S fixes a positive divergent $h$ with $\eta=h(N)^2\log^3N/(NS_N)\le1/4$ eventually, and excludes zeros for $\Re q>1-\eta$ at every sufficiently large eligible even $N$. Equivalently
$$
4\eta(1-\eta)N\|T_N\|^2\le S_N\log^3N.
$$
For $\eta=1/(4\log^jN)$ and fixed integer $j\ge0$, $S_N\ll\log^2N$ makes $2D>j+5$ sufficient for violation in (1). The [pinned public statement](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/27e2eee7093776069bc4424a6689aaebe1b8a89c/lean/Conjectures/Goldbach/LiLiuHypothesisSRefutation.lean#L14662) uses $j=1$, a prescribed width varying with $N$. [Lines 14408–14427](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/27e2eee7093776069bc4424a6689aaebe1b8a89c/lean/Conjectures/Goldbach/LiLiuHypothesisSRefutation.lean#L14408-L14427) cover general fixed $j$ under global GRH. This leaves $h=\log N$ and existence of some successful $h$ undecided. See [Fu's S paper, lines 43–65 and 113–136](https://github.com/RaymondVoldemortFu/li-liu-spectral-hypotheses-lean/blob/56090686f4dcc16147ea74548d52184b2cfa89cb/paper/S/hypothesis-S.tex#L43-L136) for the separate sparse prescriptions. We do not assert that any particular sequence of *least* records avoids exceptions.

The averaging steps use global Dirichlet GRH, including conductors unrelated to the represented integer. All estimates using that input below are conditional on it. A local GRH assumption at a single $N$ would be insufficient for those arguments.

## 1. Exact removal of the two test directions

For a real smooth compactly supported weight $f$ in $(0,1)$ and scale $M$ let $x_{M,f}$ be the Riesz vector of the functional in [Fu's R paper, lines 87–117](https://github.com/RaymondVoldemortFu/li-liu-spectral-hypotheses-lean/blob/56090686f4dcc16147ea74548d52184b2cfa89cb/paper/R/refutation-of-R.tex#L87-L117). Its Fourier–Laplace density has support where $e^{-\tau}/M\in\operatorname{supp}f$. With $a=1/\log N$, $b=1/8$, $Df=f/2-uf'$, the norm is
$$
\|x_{M,f}\|^2=\frac1{2\pi}\int_0^1
 W(Mu)|Df(u)|^2\,du,\qquad
 W(y)=\frac{y^{2a}}{1+y^{-2(b-a)}} .
$$
Here $v_N=x_{N,\phi}=x_{2N,\sqrt2\,\phi(2\,\cdot)}$, by a change of variables in the Mellin functional. This factor $\sqrt2$ keeps the normalizations of the two scales consistent. In physical coordinates $y=e^{-\tau}$, the supports for Fu's two tests at $M=2N$ are
$$
A=[P,2P]\subset(0,N/10),\quad B=[3N/4,5N/4].
$$
The first test has $1\le H\le P<N/20$, lies in a subinterval of length $H$, and has amplitude and $H$ times derivative bounded by one. The second is a symmetric bump about $N$, equal to one on $[7N/8,9N/8]$. Compare [the imported support and transfer](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/27e2eee7093776069bc4424a6689aaebe1b8a89c/lean/Conjectures/Goldbach/LiLiuHypothesisSRefutation.lean#L11643-L11780).

Set $d(y)=\min_{k\in\mathbb Z}|y-kN|$. For $y$ in $A\cup B$ one has $d(y)\le N/4$. For $y$ in the central band one has $d(y)\ge N/3$. Ordinary orthogonality follows from the density supports. For $T_N$-orthogonality polarize Fu's displayed pairing at scale $2N$. After exact diagonal subtraction the character part samples $y-z=kN$ or $y+z=kN$ on units. The beta model integrates over the same translates and reflections, as seen by setting the argument of $J_f$ to $k/2$. Either equation forces $d(y)=d(z)$. Thus both mixed terms vanish separately. For real weights the matrix elements are real by the real arithmetic pairing, or by conjugation symmetry of the kernel and the defining functionals. Extending by complex linearity and closure gives (2).

Consequently the compression to $C\oplus F$ is block diagonal. Removing $F$ exactly preserves the central form. The full operator need not preserve either space. Even a real symmetric matrix with zero $(1,2)$ entry can couple the first two coordinates through a third. For example, the matrix with rows $(0,0,1),(0,0,1),(1,1,0)$ has simple eigenvalues $\pm\sqrt2$ whose eigenvectors have both first coordinates nonzero. One cannot infer orthogonality to the full operator's large-eigenvalue spectral projection from (2).

For tests at $M=N$ compactly supported in $(0,1)$, only one reflected pairing survives. Polarization gives
$$
\langle T_N x_{N,f},x_{N,g}\rangle
 =-\int f(u)\overline{g(1-u)}\,d\nu_N(u). \tag{4}
$$
The complex notation extends the map from real tests complex linearly. This follows also from [Fu's first-scale identity](https://github.com/RaymondVoldemortFu/li-liu-spectral-hypotheses-lean/blob/56090686f4dcc16147ea74548d52184b2cfa89cb/paper/S/hypothesis-S.tex#L211-L236). For symmetric tests, the form is at most $S_N\int |f|^2$ by positivity. If there were no central prime pairs, proper powers would be the only difference from this upper bound, within $O(N^{-1/2}\log^2N)\|x_{N,f}\|^2$ by the central Sobolev estimate below. Projecting away $F$ alone supplies no strict saving.

## 2. Uniform frequency shifts in the public arc estimate

Write $X=3\lceil Y\rceil$, $L=\log(2X)$, $e(t)=e^{2\pi i t}$, and sum over even $N\in[X/4,3X/4]$ unless specified otherwise. Take
$$
J=\lfloor X^{1/4}/4\rfloor,\qquad
F_X(\alpha)=\sum_{n\ge1}\Lambda(n)e^{-n/X}e(n\alpha),\qquad Z(\beta)=(X^{-1}-2\pi i\beta)^{-1}.
$$
The analytic input is [GoldbachSquareRootLog.rational_arc_log, lines 140–154](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/27e2eee7093776069bc4424a6689aaebe1b8a89c/lean/Conjectures/Goldbach/LiLiuSquareRootExceptionalSet.lean#L140-L154). For $(r,q)=1$, $1\le q\le\sqrt X$, $|\beta|\le 2/(q\sqrt X)$, it states
$$
F_X(r/q+\beta)=\frac{\mu(q)}{\varphi(q)}Z(\beta)+O(X^{3/4}L). \tag{5}
$$
Here $\mu$ is the Möbius function. The notation follows the pinned definitions of the [positive frequencies](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/27e2eee7093776069bc4424a6689aaebe1b8a89c/lean/Conjectures/Goldbach/GrhGoldbachExceptionDensity.lean#L3114-L3115), [exponential weight](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/27e2eee7093776069bc4424a6689aaebe1b8a89c/lean/Conjectures/Goldbach/GrhGoldbachExceptionDensity.lean#L3207-L3208) and [major profile](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/27e2eee7093776069bc4424a6689aaebe1b8a89c/lean/Conjectures/Goldbach/GrhGoldbachExceptionDensity.lean#L4838-L4839). Its hypothesis includes imprimitive characters, which inherit GRH in the open critical strip since removed Euler factors have zeros only at real part zero. The source derives (5) using the [primitive smoothed twist estimate](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/27e2eee7093776069bc4424a6689aaebe1b8a89c/lean/Conjectures/Goldbach/GrhGoldbachExceptionDensity.lean#L6037-L6044). We use that estimate at its stated strength. No conclusion about sharp prefixes has been assumed.

For integers $|j|\le J$ define
$$
d_j(N)=\int_0^1 e(jNu/X)\,d\nu_N(u).
$$
We claim
$$
\left(\sum_N|d_j(N)|^2\right)^{1/2}\ll X^{1/4}L^{3/2} \quad (|j|\le J). \tag{6}
$$

**Product estimate.** On disjoint arcs $|\alpha-r/q|\le 2J/X$ about reduced fractions with $q\le J$, write $\beta=\alpha-r/q$ and put $M_j(\alpha)=\mu(q)Z(\beta+j/X)/\varphi(q)$. Extend $M_j$ by zero elsewhere. Work on the circle, including the fraction zero. Disjointness holds since the center spacing is at least $J^{-2}$. The shifted arguments remain in (5) since $3J/X\le 2/(q\sqrt X)$. Thus, writing $F_j(\alpha)=F_X(\alpha+j/X)$, on the union
$$
\|F_j-M_j\|_\infty\ll X^{3/4}L.
$$
On the complement only the **unshifted** factor needs a pointwise bound. Dirichlet approximation gives $q\le\sqrt X$ and $|\beta|\le2/(q\sqrt X)$. If $q>J$, use $1/\varphi(q)\ll L/q$. If $q\le J$, use $|\beta|>2J/X$. In either case (5) gives $|F_0|\ll X^{3/4}L$. Parseval and Chebyshev's bound for $\sum_{n\le x}\Lambda(n)$ give $\|F_j\|_2\ll (XL)^{1/2}$. Also
$$
\|M_0\|_2^2\ll X\sum_{q\le J}1/\varphi(q)\ll XL.
$$
For the last inequality, $A(n)=(n/\varphi(n))^2$ satisfies $\sum_{n\le U}A(n)\ll U$. Indeed $A(n)=\sum_{d\mid n}a(d)$, where $a$ is nonnegative multiplicative supported on squarefree integers with $a(p)=A(p)-1=O(1/p)$, and $\sum a(d)/d<\infty$. Partial summation now suffices. Splitting the difference into $(F_0-M_0)F_j+M_0(F_j-M_j)$ proves
$$
\|F_0F_j-M_0M_j\|_2\ll X^{5/4}L^{3/2}. \tag{7}
$$
No bound on a shifted minor arc was needed.

**Main coefficient.** For $c_q(N)=\sum_{r\bmod q}^{*} e(-Nr/q)$ the $N$th coefficient of $M_0M_j$ is
$$
\left(\sum_{q\le J}\frac{\mu(q)^2c_q(N)}{\varphi(q)^2}\right)
 \int_{-2J/X}^{2J/X}Z(\beta)Z(\beta+j/X)e(-N\beta)\,d\beta .
$$
Extending the integral to the real line costs $O(X/J)$, since $|\beta+j/X|\ge |\beta|/2$ on the omitted region. The full integral equals
$$
e^{-N/X}\int_0^N e(jx/X)\,dx
$$
by convolution of one-sided exponentials.

For squarefree $q$, $|c_q(N)|\le(q,N)$ by multiplication of the prime factors. The absolutely convergent full coefficient sum equals $S_N$ by its Euler product. Separating divisors $d\mid N$ in $(q,N)$ and using $\varphi(dm)\ge\varphi(d)\varphi(m)$ gives
$$
\sum_{q\ge1}\frac{\mu(q)^2|c_q(N)|}{\varphi(q)^2}\ll B(N)=\sum_{d\mid N}A(d)/d,\qquad
\sum_{q>J}\frac{\mu(q)^2|c_q(N)|}{\varphi(q)^2}\ll J^{-1}C(N),\qquad C(N)=\sum_{d\mid N} A(d).
$$
Indeed $\sum_{m>u}1/\varphi(m)^2\ll(1+u)^{-1}$ by the preceding average bound. We have
$$
\sum_{N\le X} B(N)^2\ll X,\qquad \sum_{N\le X} C(N)^2\ll XL^3.
$$
For $B$ use the triangle inequality in $\ell^2$ and $\sum_d A(d)d^{-3/2}<\infty$. For $C$ let $\tau_4$ count ordered four-factor decompositions. Since $C(p^v)=1+vA(p)$ and $(v+1)^2\le {v+3\choose3}$, $C(n)^2\le\tau_4(n)A(n)^2$. Expand $A(n)^2$ by the same squarefree argument as above with coefficients $a_2(p)=A(p)^2-1=O(1/p)$. Then $\tau_4(dm)\le\tau_4(d)\tau_4(m)$, $\sum_{m\le U}\tau_4(m)\ll U\log^3(2U)$ by the harmonic sum, and $\sum_d a_2(d)\tau_4(d)/d<\infty$.

Thus extending both the integral and series costs $O(X^{5/4}L^{3/2})$ in $\ell^2_N$. The $N$th coefficient of $F_0F_j$ is $e^{-N/X}\sum_{m<N}\Lambda(m)\Lambda(N-m)e(jm/X)$. Nonunit $m$ with positive weight are powers of primes dividing $N$, giving at most $O(L^4)$ per coefficient. Bessel's inequality in (7), followed by division by $Ne^{-N/X}\asymp X$, proves (6).

## 3. From (6) to two compressed operator bounds

Write $h_N=N/X$ and extend $K_N(t)=H_N(t/h_N)$ from $[0,h_N]$ to $[0,1]$ by the constant $d_0(N)$. Symmetry of $\nu_N$ about $1/2$ gives $\int K_N=(1-h_N/2)d_0(N)$. For $j\ne0$ integration by parts on $[0,1]$ gives
$$
\int_0^1 e(jt)K_N(t)\,dt=\frac{d_0(N)-d_j(N)}{2\pi i j},
$$
extending the definition of $d_j$ to all integers. The frequencies $|j|\le J$ contribute $\ll X^{1/2}L^3$ to the sum over $N$ of the squared Fourier coefficients by (6). Beyond $J$, the continuous component of $d_j$ is $O(S_N/|j|)$ and $\sum_N S_N^2\ll X$ by the bound for $B$. For the atomic component $b_j(N)$, the integer choice of $X$ gives period $X$ in $j$. Discrete Parseval gives
$$
\sum_N\sum_{j=0}^{X-1}|b_j(N)|^2
 \le \sum_N \frac X{N^2}\sum_{m<N}\Lambda(m)^2\Lambda(N-m)^2
 \ll X^{-1}\left(\sum_{m<X}\Lambda(m)^2\right)^2\ll XL^2 .
$$
Weight the first period past $J$ by $J^{-2}$ and subsequent periods by $(rX)^{-2}$ for $r\ge1$. The sum over both tails is $\ll XL^2/J^2+X/J^3+X^{1/2}L^3/J$, including the boundary term $d_0$. Since $h_N\ge1/4$, Parseval now gives
$$
\sum_N \|H_N\|_{L^2(0,1)}^2\ll X^{1/2}L^3. \tag{8}
$$

**Central Hilbert–Schmidt estimate.** On $I=[1/3,2/3]$ the weight $W(Nu)$ is bounded above and below by positive absolute constants. Integration by parts gives $\int |Df|^2=\int u^2|f'|^2+(3/4)\int |f|^2$. Therefore the map $x_{N,f}\mapsto f$ on central tests extends boundedly into $H^1_0(I)$ with a uniform norm. In particular evaluation at every $u\in I$ has uniformly bounded norm by the fundamental theorem of calculus. Integration by parts in (4) gives
$$
\int_I H_N(u)\bigl(f'(u)\overline{g(1-u)}
            -f(u)\overline{g'(1-u)}\bigr)\,du.
$$
The derivative and reflected derivative maps into $L^2(I)$ are bounded. The maps to $H_N f$ and $H_N f(1-\,\cdot)$ are Hilbert–Schmidt with norms $\ll\|H_N\|_2$. Indeed, sum the squared norms over an orthonormal basis of $C$ and interchange sum and integral. The pointwise sum of squared evaluations is the squared evaluation norm. Each term of the last display factors through a bounded map and a Hilbert–Schmidt map. This proves
$$
\|P_C T_NP_C\|_{\rm HS}\ll\|H_N\|_2
$$
and (3) by (8). This bound controls all signed central vector combinations, including non-symmetric functions. No passage from small individual matrix entries to an operator bound via a dimension-dependent constant has been used.

**Uniform prefix estimate.** We also have
$$
\sum_N\|H_N\|_\infty^2\ll X^{1/2}L^5. \tag{9}
$$
For details, approximate $\mathbf1_{[0,s]}$ on the unit circle, $0\le s\le h_N$, by its convolution with the nonnegative integral-one kernel proportional to $(\sin(\pi m t)/\sin(\pi t))^4$, $m=\lfloor J/2\rfloor$. This trigonometric polynomial has degree at most $J$. Its coefficients after convolution are $\ll (1+|j|)^{-1}$ uniformly in $s$, by integrating the indicator. The normalization integral of the fourth power is $\asymp m^3$ by splitting at distance $1/m$ from zero and using the lower bound on $|t|\le 1/(2m)$. The pointwise approximation error is $\ll (1+Jd)^{-3}$ where $d$ is circular distance to the nearer endpoint. This follows by integrating the kernel outside distance $d$ using its $O(m^{-3}\|t\|_{\mathbb R/\mathbb Z}^{-4})$ bound. The estimate includes endpoints by an absolute bound of one.

Integrate against the pushforward of $\nu_N$ via $u\mapsto h_Nu$. The grid spacing of atoms is $1/X$ and their individual weights are $\le L^2/N$, so the endpoint error is $\ll L^2(1+X/J)/N+S_N/J\ll L^2/J$. The sum of the kernels $(1+Jd)^{-3}$ over all grid points is $O(1+X/J)$ by monotonicity. Thus
$$
\|H_N\|_\infty\ll L^2/J+\sum_{|j|\le J}\frac{|d_j(N)|}{1+|j|}.
$$
The triangle inequality in $\ell^2_N$ and (6) prove (9).

**First scale.** Let $P_1$ project onto the closed span of $x_{N,f}$ with $f\in C_c^\infty(0,1)$. The endpoint argument of [Fu, lines 283–300](https://github.com/RaymondVoldemortFu/li-liu-spectral-hypotheses-lean/blob/56090686f4dcc16147ea74548d52184b2cfa89cb/paper/S/hypothesis-S.tex#L283-L300) gives
$$
\|P_1T_NP_1\|\ll \|H_N\|_\infty+ S_N/N. \tag{10}
$$
To verify the uniformity, put $v(t)=1-e^{-Nt}$, $g=vf$ and $E=\int|vDf|^2$. Since $v^2\le2W(Nt)$, $E\ll\|x_{N,f}\|^2$. Expanding the square and integrating by parts gives $E\ge\|vtf'\|_2^2+3\|g\|_2^2/4$ because $v'\ge0$. Also $tv'\le v$, so $\|(tg)'\|_2\ll\sqrt E$ and Hardy's inequality at 1 gives $\|g/(1-t)\|_2\ll\sqrt E$. Put $R(t)=f(t)\overline{f(1-t)}$. Cauchy–Schwarz after reflection now yields $\int v(t)v(1-t)|R'|\ll E$ and $\int|R|\ll E$. For the latter use $v(t)\ge t/2$ and $1/(t(1-t))=1/t+1/(1-t)$. The function $H_N(t)-td_0(N)$ is bounded in absolute value by $O((\|H_N\|_\infty+S_N/N)v(t)v(1-t))$, since it vanishes at both endpoints and is linear within $1/N$ of each endpoint. Integrating (4) by parts, the remaining term is $-d_0(N)\int R$. Selfadjointness and density give (10).

Consequently $\|P_1 T_NP_1\|>N^{-\rho}$ or $\|P_C T_NP_C\|_{\rm HS}>N^{-\rho}$ occurs for at most $O(Y^{1/2+2\rho}\log^5(2Y))$ eligible even integers in $[Y,2Y]$ under the global input. For a fixed Li–Liu weight, (3) alone gives $O_\phi(\sqrt Y\log^3(2Y))$ exceptions to $\int\phi^2\,dA_N\ge c_\phi S_N/2$ since $S_N\gg1$ and $\|v_N\|\ll_\phi1$.

## 4. Keeping many of the opposite-shift witnesses

[Yilin Liu, Theorem 1.1](https://hexagonmath.org/pdf/2611.00788v1#page=1) already gives the stated type of dyadic abundance for the **full** norm, together with many representations having a polylogarithmically small summand. Here we retain enough witnesses in Fu's specific subspace $F$ and can require good central and first-scale estimates at the same $N$. We vary the outer scale in [Fu's inclusion–exclusion and transfer, lines 120–191](https://github.com/RaymondVoldemortFu/li-liu-spectral-hypotheses-lean/blob/56090686f4dcc16147ea74548d52184b2cfa89cb/paper/R/refutation-of-R.tex#L120-L191). The following details check this variation.

Take $\theta=\epsilon/8$, $t=\lfloor(\log X)^\theta\rfloor$, and fix an odd positive integer $k$ with $k\theta>D$. Set
$$
z=8t^4,\quad H=t^{4k},\quad P=32\cdot16^k H,\quad
\mathcal P=\{p\ {\rm prime}:z<p\le2z\},\quad Q=2\prod_{p\in\mathcal P}p .
$$
Then $P$ grows at most polylogarithmically and $\log Q\ll z\ll(\log X)^{\epsilon/2}$. For some even $a_0\in[0,2P]$ there is a smooth $b_0$ with $0\le b_0\le1$ supported on $[P,2P]\cap[a_0+H,a_0+4H]$, with $\|b_0'\|_\infty\ll1/H$, satisfying
$$
R=\sum_m\Lambda(m)b_0(m)
\left(\mathbf1_{(a_0-m,Q)=1}-\mathbf1_{(a_0+m,Q)=1}\right)\gg_k t^{3k}. \tag{11}
$$
For a check of the sign and scale, take $b_a(m)=u((m-a)/H)v(m/P)$ with smooth unit-height cutoffs on $[1,4]$ and $[1,2]$ having plateaus $[2,3]$ and $[7/5,8/5]$. Sum the rows over even $a$, put $h=m-a$, and restrict to odd $m,h$. Expand the two coprimality tests on $h$ and $2m-h$ by inclusion–exclusion. Below layer $k$, the difference of the two weighted counts of $h$ per subset per $m$ is $O(1)$ by bounded variation and residue counts modulo twice the subset product. No product of $k$ band primes divides $h$ and no product of $k+1$ divides $2m-h$ for large $t$. Thus the remaining layer $k$ has positive sign. Each product $d$ there is $\le P/32$. Choose an odd multiple $y$ of $d$ within $d$ of $3P$ and count primes in $((y+2H)/2,(y+3H)/2]$. Both plateaus apply. The prime number theorem gives weight $\gg H$ uniformly for fixed $k$ since $H/P$ is fixed. For $s=|\mathcal P|\gg t^3$ the resulting sum is $\gg_k s^kH-O_k((s+1)^{k-1}P\log P)$. Division by the number of rows proves (11).

Define
$$
B_N=\sum_{(m,N)=1}\Lambda(m)b_0(m)\big(\Lambda(N-m)-\Lambda(N+m)\big).
$$
Use the same broad bump $g$ on $[3/8,5/8]$ as in Fu's transfer. The centers with $g(N/X)>0$ lie in $[Y,2Y]$ for large $Y$. With $U=\varphi(Q)^{-1}\sum_{(n,Q)=1}\Lambda(n)g(n/X)\gg X/Q$, Fu's translated progression estimate gives
$$
\sum_{N\equiv a_0\bmod Q} g(N/X)B_N
=UR+O_g\!\left(P\log(2P)\big(X^{3/4}Q^2+\sqrt X\log X+P\log(2X)\big)\right)
\gg_k XR/Q. \tag{12}
$$
Indeed for fixed $m$ the translates $N\pm m$ land in classes $a_0\pm m$. Moving the bump costs $O_g(P\log(2X))$ for each sign. Nonunit classes or violations of $(N,m)=1$ among contributing translates require proper prime powers because $m,Q=o(X)$, costing $O(\sqrt X\log X)$. The unit classes have the common average $U$ to within $O_g(X^{3/4}Q^2)$ using the nonprincipal character estimate under GRH at $Q$. These bounds hold for every sufficiently large $X$ in the present range and their combined error is $X^{3/4+o(1)}=o(X/Q)$. This is the point where changing Fu's chosen outer scale is justified.

There are at most $2X/Q$ possible centers, all even. From (12) the contribution of $B_N\le cR$ can be discarded for a small fixed $c>0$, leaving $\gg_k XR/Q$. Since $|B_N|\ll P\log X$ by Chebyshev's bound, the number with $B_N>cR$ in the bump support is
$$
\gg_k \frac{XR}{QP\log X}
\ \ge\ X\exp\{-O_k((\log X)^{\epsilon/2}+\log\log X)\}.
$$
At each such $N$ the mixed matrix element of the two Fu tests has absolute value $B_N/(2N)$ before constant normalization. The product of the two vector norms is $\ll P/\sqrt{NH}$ by the norm formula in Section 1 and the support and derivative bounds. Dividing $b_0$ by an absolute constant meets the original test bound with length $3H$ and cancels from the normalized quotient. Both vectors lie in $F$, so
$$
\sqrt N\,\|P_F T_NP_F\|\gg B_N\sqrt H/P\gg_k t^k>(\log N)^D
$$
for all sufficiently large $X$, absorbing the fixed constants by the strict inequality $k\theta>D$. Subtracting the exceptions from Section 3 leaves at least $Y\exp(-(\log Y)^\epsilon)$ such integers. This proves (1), also with $\|P_1 T_NP_1\|\le N^{-\rho}$. For any fixed $\phi$ the same integers have
$$
\int\phi^2\,dA_N=c_\phi S_N+O_\phi(N^{-\rho}),
$$
and hence $\gg_\phi S_NN/\log^2 N$ ordered prime representations in the central band.

## 5. What remains at a prescribed modulus

The test was whether the large entries in the refutation could force the wrong sign or size at the central vector. Their support makes the mixed entries zero, and the construction admits many witnesses even after a power-saving estimate on the entire central compression is imposed. This rules out a uniform implication from those large entries to a central Goldbach failure. It leaves the signed projection of general eigenvectors at an individually specified $N$ open.

In particular [the public positive-rank implication](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/27e2eee7093776069bc4424a6689aaebe1b8a89c/lean/Conjectures/Goldbach/LiLiuMissPositiveRankSqrtLower.lean#L291-L310) assumes small central prime mass to force a lower bound on the number of positive eigenvalues. [The signed-tail implication](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/27e2eee7093776069bc4424a6689aaebe1b8a89c/lean/Conjectures/Goldbach/LiLiuMissSignedTailBumpReduction.lean#L570-L596) starts with a large arithmetic bump mass. Neither provides the missing all-even upper bound. A lower bound on the global absolute norm cannot reverse either implication.

The concrete obstacle in (7) is the passage from a mean square to a single coefficient. At $j=0$, Cauchy–Schwarz alone permits an error $O(X^{5/4}L^{3/2})$, while positivity requires saving below the main term on scale $X$. On the minor arcs an $L^1$ argument using Parseval alone allows $O(XL)$. Further improvement would have to exploit cancellation at that coefficient or a restriction specific to the exceptional moduli. Counting more witnesses for the global norm does not address either input. The next distinct test would require a mechanism forcing a single central failure to propagate to more than $O_\phi(\sqrt Y\log^3(2Y))$ comparable central discrepancies. No such propagation is established here.
