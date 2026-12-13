# Fixed-depth tests on the original and longer C3 sections

Batch 17. Paper deduction for the two critical sections. Retains the primitive Dirichlet GRH inputs of [the band test](c3-bands.md) for both of them. Only the [right-hand absolute estimate](c3-direct.md) in isolation is unconditional. No conclusion on the conjecture follows without an upper estimate for the true data.

Let $L=\log N$ and $\ell=\log L$. Use the two-derivative section of [the moving test](c3-moving.md) with $\alpha=2/L$ and exact center $1/2$. Consider the choices
\[
 (i)\quad B=\ell,\ R=\exp(10\ell^2/\log\ell),\qquad
 (ii)\quad B=L/100,\ R=N.
\]
In both cases $T=B+\log(100B)$. Let $0<\delta<2$ be fixed, $D_\delta=[-(2-\delta)B,(2-\delta)B]$. All sufficient tests in this note and in [the preceding band calculation](c3-bands.md) use intervals **inside this band**, including the test of length $(\log B)^2$ there. No test is proposed outside the support.

## 1. A local geometric mean bounded away from zero

On every sufficiently large miss, there exist positive constants $Y,C$ depending only on $\delta$, uniform in the choice of $N$ and $u_0\in D_\delta$, such that
\[
 K_Y(x)=\frac{1}{2Y\cosh(\pi x/(2Y))},\qquad
 \int_{\mathbb R}K_Y(u-u_0)\log\left(|f_N(u)|+B^{-1/4}\right)\,du\ge -C.    \tag{1}
\]
The offsets, phase and section are the actual ones, with no adjustment based on prime data. Three consequences are useful.

1. In (ii) the positive-fraction conclusion [of the band test](c3-bands.md) with threshold $B^{-\epsilon}$ holds in **every interval of a fixed length** $A_{\epsilon,\delta}$ in $D_\delta$, independent of $N$.
2. In **either** case and for every $p>0$, every interval $I\subset D_\delta$ of length at least $A_\delta\log\log L$ has
\[
                 \frac1{|I|}\int_I |f_N(u)|^p\,du\gg_{\delta,p}1 .     \tag{2}
\]
In particular, in the original case (i) a single such interior interval with $o(1)$ mean square for each sufficiently large even $N$ would suffice. Its length need only be a large constant times $\log B$, not the entire $4T$. No such estimate has been proved.
3. For each $0\le\theta<2$, either section on misses satisfies
\[
 \liminf \frac{1}{B\log B}\int_{\mathbb R}
    \log^+\left((1+u^2)|f_N(u)|/B^\theta\right)du\ \ge\ 8-4\theta.       \tag{3}
\]
Here the integrand is zero for $f_N=0$. This is a lower bound only. In case (i), using the previously established [bound (1)](c3.md) for the original height gives for the set $E$ on which this integrand is positive
\[
                       \liminf |E|/\log B\ge 4-2\theta.                \tag{4}
\]
This holds with $B=\log\log N$ and does not say that a positive proportion is required in this case.

## 2. The two sides of the time gap

For $G=N^{\alpha+iu}f^\infty(u)$, $g=\widehat G$ with Fourier phase $-iu\tau$, and $c=\log(4/3)$, we have on misses
\[
  N^{\alpha+iu} f_N(u)=P(u)+J(u)+O(B^{-1/4}),\quad
  P(u)=-\frac{a_1}{2\pi}(1-|u|/(2B))_+^2,\quad
  J(z)=\frac1{2\pi}\int_{-\infty}^{-c}g(\tau)e^{iz\tau}\,d\tau ,        \tag{5}
\]
and $\|G\|_2+\|J\|_{L^\infty(\mathbb R)}+\|f_N\|_\infty\ll L^D$ for an absolute $D$. Here $a_1=(\varphi(N)/N)\mathfrak S(N)\asymp1$. For (ii) these are [§§2–4 of the band test](c3-bands.md). We justify (i) and the extension into more negative times needed next.

In both cases on $-L/100\le\tau\le L/2$,
\[
 g(\tau)=e^{\alpha\tau}(\mathscr D-\mathscr P)(\tau)
       + O(N^{-1/5})+O(L^{-3+o(1)})\,1_{\text{case (i)}} .              \tag{6}
\]
Indeed the scales $X=Ne^{-\tau}$ and $X/2$ now lie between $\sqrt N/2$ and $N^{1.01}$, with $X^{1/L}\ll1$ and $e^{\alpha\tau}\ll1$. The normalized primitive transforms are $\ll L^{O(1)}$ in both cases and $\le L^{1+o(1)}$ in (i) by the unit-interval integral bound. The imprimitive replacements cost $L^{O(1)}/\sqrt X$ each. The principal product after division by $N$ has error $O(\sqrt X L^{O(1)}/N)$. It still cancels the model residue exactly. The conductor-one shifted model remainder is $O(N^{-3/4}L^{O(1)}e^{(\alpha-1/4)\tau})$, and the fixed-sum corrections have bound $N^{-1+o(1)}e^{\pi B}$ before multiplication by the unimodular time phase. These are within (6). In (i) the omitted actual conductors cost at most $L^{2+o(1)}L^{-5+o(1)}$ and the omitted model terms obey the same bound on the original contours. For later times in (i) use [the finite interval and tail estimates](c3-moving.md) up to $L^2$ and beyond respectively, with total $L^1$ error $O(L^{-1+o(1)})$ on $[L/2,\infty)$. The truncation in (i) costs $O(L^{-50+4+\pi+o(1)})$ in supremum and integral by the stated extraction argument. The physical estimates in [the band test, §3](c3-bands.md) only use $B\to\infty$, $B\le L$ and the above transfer on $[-c,\infty)$, so (5) follows in (i) too.

We now use the extra negative-time range. Take $\beta=1.01$. The [absolute estimate (1) of the direct transform](c3-direct.md) gives
\[
 \int_{-\infty}^0 e^{\beta\tau}|(\mathscr D-\mathscr P)(\tau)|\,d\tau\ll1
\]
for either $B$. To see the uniformity explicitly, the remainder in the local upper sieve for $X=kN$ is $O(X^{-1/2}\log^3 X)=o(1/L)$, valid for all $k\ge1$. Thus the same estimate on intervals of length $1/B$ applies to (ii) too. Its bound for the $k$-th term after time integration is $O(k^{-\beta}k/\varphi(k))$, summable. Inserting (6) on $[-L/100,-c]$ and using Plancherel and Cauchy–Schwarz on the rest gives
\[
 \int_{-\infty}^{-c}e^{\beta\tau}|g(\tau)|\,d\tau
 \ll 1+L^D e^{-\beta L/100}\ll1,\qquad
 |J(x-iy)|\ll e^{-c(y-\beta)}\quad(y\ge\beta).                         \tag{7}
\]
Nothing was moved through the line $\Re z=1$. The right-hand spectrum only supplied an absolute bound with the same spatial weight.

## 3. Strip argument

Fix $u_0\in D_\delta$. The function $Q(z)=1+J(z)/P(u_0)$ is bounded analytic in the lower half-plane for each $N$, by (5) and the Poisson extension of its $H^2$ part. By (7), take $Y>\beta$ independent of $N$ so that $|Q(u_0-iY)|\ge1/2$ and $|Q(x-2iY)|\le2$ on the entire lower boundary. Apply the subharmonic inequality for $\log|Q|$ in the strip $-2Y<\Im z<0$ at its midpoint above $u_0$. The map $z\mapsto \exp(\pi(z-u_0)/(2Y))$ takes the strip to the lower half-plane and the point to $-i$. Each boundary has harmonic density $K_Y/2$ in the displaced real coordinate. By the disk Jensen inequality for bounded analytic functions,
\[
                   \int K_Y(u-u_0)\log|Q(u)|du\ge-3\log 2 .
\]
Zeros on a boundary do not invalidate this inequality. The Lipschitz bound for $P$ and (5) give
\[
 |Q(u)|\ll_\delta |f_N(u)|+B^{-1/4}+|u-u_0|/B
 \le C_\delta (|f_N(u)|+B^{-1/4})(1+|u-u_0|).
\]
The logarithm of the last factor is integrable against $K_Y$. This proves (1).

## 4. Consequences

Put $m(u)=\log(|f_N(u)|+B^{-1/4})$, so $-\frac14\log B\le m\le D'\log L$. For (ii) the upper bound is $\le D''\log B$. Outside the event in consequence 1, $m\le-\frac12\min(\epsilon,1/4)\log B$ eventually. Hence a fixed positive $K_Y$ mass is in that event, uniformly over centers. Pick a fixed radius so the two tails combined carry less than half this mass and use the bounded density.

For (2) choose a margin $d=C_\delta\log\log L$ so that $D'\log L\int_{|x|>d}K_Y(x)dx\le1$. At each point $u_0$ of $I$ at distance at least $d$ from its endpoints, the restricted integral of $m$ over $I$ is at least $-C-1$. If $|I|\ge4d$, the restricted kernel has mass between $1/2$ and 1. Normalizing and applying Jensen to $\exp(pm)$ gives a positive lower bound for the restricted integral of $(|f_N|+B^{-1/4})^p$. Integrate in $u_0$ and use $\int K_Y=1$ to bound this by the unweighted integral over $I$. The floor contributes at most $O_p(|I|B^{-p/4})$ by the elementary power-sum bound. This proves (2).

For (3) the floor in (1) is too large. It could contribute when $f_N$ vanishes. We use an analytic function with a smaller boundary error.

## 5. Exact right-line continuation after a time cut

Use the boundary function and its extension
\[
 V(u-iy)=\frac1{2\pi}
 \left(\int_{-\infty}^{-L/100}g(\tau)e^{(iu+y)\tau}\,d\tau
 +\int_{-L/100}^{\infty}(\mathscr D-\mathscr P)(\tau)
                             e^{(\alpha+iu+y)\tau}\,d\tau\right).
\]
For $0<y<1.04-\alpha$ this is holomorphic in $u-iy$. For each fixed $N$ the extension is bounded on the closed strip up to $y=1.02-\alpha$. The positive tail is $O_N(e^{-1.04\tau})$ before multiplication, and the first integral has a bounded continuous extension at $y=0$ by subtracting the inverse integral over $[-L/100,\infty)$ from the bounded continuous $G$ there, then using the Poisson representation. By (6), its stated later-time bounds, and truncation, for sufficiently large $N$,
\[
 \sup_u|V(u)-N^{\alpha+iu}f_N(u)|\ll B^{-3}.                          \tag{8}
\]
Indeed the errors in (i) are $O(L^{-1+o(1)})$ and in (ii) they are $O(N^{-1/8})$, and $B$ has different meanings here.

For $1<\Re z<1.04$ put
\[
 D_N(z)=\frac{1-2^{-z}}{2\pi}\sum_{k\ge1} k^{-z}
 \int_0^\infty v^z\int_0^1 W(vr)W(v(1-r))\,d\nu_k(r)\,dv ,
\]
with the signed measures of [the direct section, §2](c3-direct.md). For every compact subinterval of $(1,1.04)$, uniformly in $\sigma$ there and all real $u$,
\[
 V(u-i(\sigma-\alpha))=D_N(\sigma+iu)+O(N^{-\eta})                     \tag{9}
\]
for some $\eta>0$ depending on that subinterval. Indeed the first integral is exponentially small by Plancherel. For the removed arithmetic tail use the direct absolute integral bound at a fixed exponent strictly between 1 and the left endpoint of the subinterval. The proof of that bound applies throughout this range since the large-$v$ integrand costs $v^{\sigma-2.04}$. This also gives $|V|\ll1$ on $y=1.02-\alpha$.

We show on every unit interval $J_0$ in $D_\delta$ that on misses
\[
       \int_{J_0}\log|V(u-i(1.01-\alpha))|du\ge-C_\delta.             \tag{10}
\]
Otherwise take a contradicting sequence with centers $u_N$. Consider the functions of $z$ given by $V(u_N-i(z-\alpha))$ on $1<\Re z<1.04$. By (9) and the direct absolute estimates they are locally uniformly bounded. Extract a subsequence so $u_N/B$ and $a_1$ converge, and for each positive integer $k$ so do $2^{-iu_N}$ and the coefficients
\[
  k^{-iu_N}\int_0^\infty v^{1.01+iu_N}
           \int_0^1 W(vr)W(v(1-r))\,d\nu_k(r)\,dv .
\]
Call the limits $\xi$ and $b_k$, respectively. The estimates in [the direct section (5)–(7)](c3-direct.md) imply $|b_k|\ll k/\varphi(k)$ and $b_1\ne0$ by the missing target and the fixed distance $\delta$ from the edges. For $z$ in compact subsets the change from $1.01$ to $z$ in the coefficient integral costs $O_\mathrm{compact}((k/\varphi(k))\log B/B)$ by inserting $|\log v|$. Dominated convergence in the series then gives locally uniform convergence to
\[
       \frac{1-\xi 2^{-z}}{2\pi}\sum_{k\ge1} b_k k^{-z}.
\]
This is not identically zero, since it extends to $\Re z>1$ and tends to $b_1/(2\pi)$ as $z$ tends to positive infinity. Along the segment $[1.01-i/2,1.01+i/2]$, the logarithms of the absolute values thus have uniformly bounded negative integrals. Indeed cover the finitely many zeros meeting the segment by disjoint small disks with zero-free boundaries. In each disk factor out the finitely many zeros of each approximant, counted by Rouché. The remaining factor is bounded below by the minimum modulus principle and the lower bound on the boundary divided by an upper bound on the product there. Each zero gives a uniformly bounded integral of $\log^-$ along the segment by projection to the line. Away from the disks there is uniform convergence to a nonvanishing function. This contradicts failure of (10).

## 6. Counting the logarithmic cost without losing the leading constant

Apply the strip Poisson inequality to $V$ at depth $1.01-\alpha$ in the strip of depth $1.02-\alpha$. The top density, normalized to have mass 1, is a probability kernel $K$ with uniformly exponential tails. Explicitly if $b=1.02-\alpha$ and $r=(1.01-\alpha)/b$, the unnormalized density is
\[
 \frac{\sin(\pi r)}{2b(\cosh(\pi x/b)-\cos(\pi r))},
\]
of mass $1-r$ bounded away from zero. This follows by the same exponential map as in §3. The bottom logarithm is bounded above by (9). Integration over a unit interval $J_0\subset D_\delta$ using (10) proves
\[
 \int_{J_0}\!\!\int K(u-u_0)\log|V(u)|\,du\,du_0\ge-C_\delta .
\]
Let $h_\theta(u)=\log^+((1+u^2)|f_N(u)|/B^\theta)$. For $|u|\le3B$, (8) gives
\[
 \log|V(u)|\le h_\theta(u)-\log((1+u^2)/B^\theta)+O(1).
\]
The cost of extending this inequality under the kernel to other $u$ is $o(1)$ uniformly over the indicated centers. Indeed $\log^+|V|\ll\log L=O(B)$ in both cases, and $\log(1+u^2)$ grows at most linearly. The function $\log(1+u^2)$ has bounded derivative, so its convolution differs from its value by $O(1)$. Tile $D_\delta$ up to a remainder of length below 1 with unit intervals. By nonnegativity of $h_\theta$ and the unit mass of $K$,
\[
 \int_{\mathbb R} h_\theta\ \ge\
       (4-2\delta)(2-\theta)B\log B-O_\delta(B).
\]
Sending $\delta$ to zero after the liminf proves (3). In (i) if $m=|E|$ the integral is at most $m\log(1+L^{2+o(1)}/(m B^\theta))$ by Jensen and the original $L^1$ estimate in [C3 (1)](c3.md). This expression increases in $m$. Testing it at $m=(4-2\theta-\epsilon)\log B$ for arbitrarily small fixed $\epsilon>0$ contradicts (3), proving (4).

These tests give no bound on the frequency distribution for an arbitrary individual even integer. A large value of the logarithmic integral is allowed even if there are representations. Excluding every miss remains an arithmetic problem.
