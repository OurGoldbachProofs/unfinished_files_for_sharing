# R97y · A long composite-modulus test for the smooth square

## 1. Claim, support, and price on the original sample

Use \(h=2\) or \(-2\) separately. Write \(L=\log X,\ \ell=\log L,\ v_u=\log_X u,\ P=1_{\mathbb P}\),
\(\mathfrak S=2\prod_{p>2}(1-(p-1)^{-2}),\ H=\mathfrak S X/L^2\), and
\([F]=H^{-1}\sum_{X<n\le2X}P(n+h)F(n)\). In particular \(B_X=[P(n)]\).
Take exactly the smooth f and the unchanged z in [R97r §§1–2](smooth.md),
\(f(0)=1,\ f|_{[.48,\infty)}=0,\ g=-f'\). Throughout, **use base X even at subarguments**. Put
\[
 R(r)=\sum_{e\mid r}\mu(e)f(v_e),\qquad U_X=[\lambda R^2],
 \quad \lambda=(-1)^\Omega,\qquad
 C^*(q)=\mu(q)\left(\sum_{r\mid q}R(r)^2-2\right).
\]
For any fixed \(0<\kappa,\beta<1/3\), put
\(Y=\exp(L^\kappa),\ D=\sqrt X\exp(L^\beta)\).
Write \(P^-(1)=\infty\). The **unpaid** sum is
\[
 M_X=\frac1H
 \sum_{\substack{X<qm\le2X,\ P^-(qm)>Y,\ \mu^2(qm)=1\\
                  q>D,\ q\ \mathrm{composite}}}
                C^*(q)\,P(qm+h).
\]
No q-prime term is hidden: for every prime \(q>D>X^{.48}\),
\(R(q)=f(0)-f(v_q)=1=R(1)\), so \(C^*(q)=0\) exactly. Thus n itself
is composite on every surviving row, even for **m=1**, which is allowed.
Always \(m<2\sqrt X\exp(-L^\beta)\). The other axis \(P(qm+h)\)
is still a genuine prime test, not estimated on the long side.

Here is the whole balance. Removing small primes and then repeated factors
from the original signed square costs respectively \(o(1)\) and
\(O_A(L^{-A})\) in H units before expanding. The short side of the expansion is
\[
 \left[1_{\{P^-(n)>Y,\ \mu^2(n)=1\}}\sum_{q\mid n,\ q\le D} C^*(q)\right]
    =-\mathcal K_f(1/2)+o(1),\qquad
 \mathcal K_f(u)=\int_0^u g(v)g(u-v)\,dv.
\]
Consequently, by [R97r (1)](smooth.md) using [LD52](../long-divisors/reclaim.md),
\[
 \boxed{\begin{split}
 M_X&=U_X+\mathcal K_f(1/2)+o(1),\\
 \liminf_X\{M_X+(1+z^2)B_X\}&>\mathcal K_f(1/2)+.20570236722
                    >2.17586184757 .
 \end{split}}                                                     \tag{1}
\]
In particular **\(\liminf_X M_X\le2.17586184757\) would suffice**, taking
a subsequence approaching this liminf and using the second line on the same
X. More precisely \(\limsup_X B_X\ge(\mathcal K_f(1/2)+.20570236722
-\liminf_X M_X)/(1+z^2)\). The sequences are bounded by R97m/LD12 and the
two-root upper sieve. We have **not** proved the sufficient bound.
Subtracting the integral does not earn another credit; (1) is a change
of observable. In particular the 90-order tail estimate for the combined
\(R(n)^2\) is not a tail estimate for the long part alone.

## 2. Exact inversion, pruning and the short moduli

For squarefree \(n>1\) we have
\[
 \sum_{q\mid n}C^*(q)=\mu(n)R(n)^2 ,
 \qquad \sum_{r\mid q\mid n}\mu(q)=1_{\{r=n\}}\,\mu(n)
 \quad\text{(the second sum is over q for fixed r).}               \tag{2}
\]
The constant 2 is free in (2); it annihilates every long prime in §1.
To pass from \(U_X\) to (2), first fix J. On \(\omega(n)\le J\) and
\(p=P^-(n)\le Y\), pairing terms with and without p gives
\(|R(n)|\le2^J\|f'\|_\infty v_p\) even for repeated p.
The PNT gives total square price \(O_{f,J}(L^{2\kappa-1})=o(1)\).
Next use the absolute tail \(E_J^+\to0\) in R97r, **after** taking the
limsup in X. Among the remaining n, those with \(p^2\mid n,\ p>Y\)
number \(O(X/Y)\). Cauchy with ordinary fixed divisor moments shows their
negligibility even with \(\sum_{q\mid n}|C^*(q)|\ll\tau(n)^4\).
Thus in just the short side the squarefree n condition may now be omitted.

Define
\[
 V(Y)=\prod_{2<p\le Y}\left(1-\frac1{p-1}\right),\qquad
 S(D)=\sum_{\substack{q\le D\\P^-(q)>Y}}\frac{C^*(q)}{\phi(q)}.
\]
The short price is
\[
       \frac{\pi(2X+h)-\pi(X+h)}H\, V(Y) S(D)+o(1).                \tag{3}
\]
Indeed restrict q first to \(P^-(q)>Y\), then expand the residual
roughness indicator as \(\sum_{k\mid n,\ P^+(k)\le Y}\mu(k)\),
including 1. Truncate at \(J_1=2\lceil\ell^2\rceil\) distinct primes.
The removed n have population at most \(2X(C\ell)^{J_1}/J_1!\), so
Cauchy with the same polynomial divisor weights (and another \(\tau(n)\)
for k) saves any log power. Only odd m' = qk occur because n is odd,
and m' determines q and k uniquely. In the model \(\phi(qk)=\phi(q)\phi(k)\);
restoring the k tail costs any log power by the same factorial estimate for
\(\sum 1/\phi(k)\) on squarefree k and fixed divisor moments on q.

For clarity on the distribution step, let \(E_{m'}\) be the absolute error
for primes \(X+h<p\le2X+h,\ p\equiv h\bmod m'\) against the model in (3)
with modulus m', divided by H. Take \(a\in(\max(\kappa,\beta),1/3)\).
We have \(m'\le Q=DY^{J_1}\le\sqrt X\exp(L^a)\) for large X. On odd m',
\[
                 \sum_{m'\le Q} E_{m'}\ll L^{-1+3a}.               \tag{4}
\]
Below \(\sqrt X L^{-B}\) this is classical BV for sufficiently large B.
Above it use BFI III as in [Fiorilli v1, Th. 1.2, pp. 1–2](https://arxiv.org/pdf/1108.0439v1#page=2)
at the two common endpoints only, as in [LD1 §2](../../round86/long-divisors/ledger.md).
The absolute error sum before division by H is
\(\ll X L^{-3+2a}\sum_{\sqrt X L^{-B}<m'\le Q}1/\phi(m')+O_A(XL^{-A})\),
and the harmonic sum is \(O(L^a)\). There is no supremum over different
prime endpoints per modulus.

A divisor bound alone would lose too much in (4). Instead for any fixed
\(p_0\ge1\) we have
\[
 \sum_{m'\le X}\frac{\max_{q\mid m'} |C^*(q)|^{p_0}}{m'}
                         \ll_{p_0,f} L.                            \tag{5}
\]
Use a compact smooth extension of f to the real line (cut off its linear
left extension). Fourier inversion and Cauchy give
\[
 |R(r)|^2\ll_f\int |\widehat f(t)|\prod_{p\mid r}M_t(p)\,dt,\qquad
 M_t(p)=\min(4,4\pi^2t^2 v_p^2).
\]
For squarefree \(q\mid m'\), summing over \(r\mid q\) and using Jensen
bounds \(|C^*(q)|^{p_0}\) by a fixed multiple of 1 plus the same integral
with \(\prod_{p\mid m'}(1+M_t(p))^{p_0}\) instead. The estimate is
independent of q; nonsquarefree q contribute zero. Summing with \(1/m'\)
costs at most
\[
 L\exp\left(O_{p_0}(1)\sum_{p\le X}\frac{M_t(p)}p\right)
 \ll_{p_0} L(2+|t|)^{O_{p_0}(1)}.
\]
For this, split at \(X^{1/\max(1,|t|)}\) and apply log-weighted and ordinary
Mertens respectively. Schwartz decay gives (5). Finally \(E_{m'}\ll L^3/m'\)
by direct counting and \(m'/\phi(m')\ll L\). Hölder in the measure
\(E_{m'}\) bounds the weighted error by
\(O_{p_0,f}(L^{(-1+3a)(1-1/p_0)+4/p_0})=o(1)\) for sufficiently large
fixed \(p_0\), proving (3).

## 3. Removing the roughness from the summatory Möbius kernel

Put \(H_0(T)=\sum_{d\le T,\ 2\nmid d}\mu(d)/\phi(d)\), zero below 1,
and define \(H_Y(T)\) by replacing oddness with \(P^-(d)>Y\).
By [LD1 (3)](../../round86/long-divisors/ledger.md), for \(T\ge1\)
\[
 H_0(T)\ll_A(1+\log T)^{-A},\qquad
 \int_1^\infty H_0(T)\frac{dT}{T}=\mathfrak S .
\]
Indeed the integral up to T is \((\log T)H_0(T)-\sum_{d\le T,\ 2\nmid d}
\mu(d)\log d/\phi(d)\). The inverse of the small-prime factors gives
\[
 H_Y(T)=\sum_k b(k) H_0(T/k),\quad
 b(1)=1,\quad b(p^j)=1_{\{2<p\le Y\}}(p-1)^{-j}\ (j\ge1),          \tag{6}
\]
with b multiplicative. In particular \(V(Y)\sum b(k)=1\) and
\(V(Y)\sum b(k) k^{1/\log Y}=O(1)\). For the latter, the tilted local
ratios \(p^{1/\log Y}/(p-1)\) stay uniformly below 1 as X grows,
and \(\sum_{2<p\le Y}(p^{1/\log Y}-1)/(p-1)\ll1\) by Mertens.
Thus \(k>\exp(L^a)\) has probability \(O_A(L^{-A})\) for every A,
and \(L V(Y) H_Y(D)\) is equally small. Replacing b by a squarefree
measure here would be incorrect.

Expand \(S(D)\) with \(q=rd\), where r is the subargument of \(R(r)^2\).
The constant term contributes \(-2 H_Y(D)\). After splitting the other
term, discard the coprimality condition on r and d: the reciprocal mass
of \(r,d\le D\) sharing a prime \(>Y\) is \(O(L^2/Y)\) and fixed
divisor moments absorb the weights by Cauchy. Also \(r/\phi(r)=1+O(L/Y)\)
on this rough support. We obtain
\[
 \begin{split}
 LV(Y) S(D)
 &= V(Y)\sum_{k\le\exp(L^a)} b(k)\,\mathcal I_X(D/k)+o(1),\\
 \mathcal I_X(Z)
 &=L\sum_{\substack{r\le Z\\P^-(r)>Y}}
       \frac{\mu(r)R(r)^2}{r}\,H_0(Z/r).                          \tag{7}
 \end{split}
\]
The truncation of k is harmless even with the trivial polylogarithmic
bound on the inner sum. The sign remaining in (7) is \(\mu(r)\);
it has not been discarded by the inversion.

## 4. Ordinary signed slice with a log-length-one window

We give the required local estimate, which concerns ordinary integers only.
For \(v_Z\to u\) in the interior of \([.2,.7]\) and fixed \(0\le A<B\),
\[
 L\sum_{\substack{Ze^{-B}<r\le Ze^{-A}\\ P^-(r)>Y}}
       \frac{\mu(r)R(r)^2}{r}
          \ \longrightarrow\ -(B-A)\mathcal K_f(u).              \tag{8}
\]
The absolute sum, still multiplied by L, on \(Z/e<r\le Z\) is \(O_f(1)\)
uniformly for \(v_Z\in[.2,.7]\), even without the roughness restriction.

First use the Fourier bound of §2. For squarefree r the reciprocal Euler
sum with \(\prod_{p\mid r}M_t(p)\) is \(\ll(2+|t|)^{O(1)}\).
On the unit log window insert \(1\ll v_r=\sum_{p\mid r}v_p\).
Deleting the marked prime, each remaining product confines it to a unit
log window, with \(\sum v_p M_t(p)/p\ll1/L\) there by Mertens.
This proves the absolute bound. In addition, rows with some
\(p\le X^\epsilon,\ 0<\epsilon<.05\), cost \(O_f(\epsilon^2)\) after
multiplication by L: mark that p first, use
\(\sum_{p\le X^\epsilon} M_t(p)/p\ll t^2\epsilon^2\) and apply the same
unit-window argument to \(r/p\), whose exponent is still bounded below.
The polynomial t losses are integrable against \(|\widehat f|\).

At fixed \(\epsilon\) there are finitely many remaining orders j.
For \(y_i>\epsilon,\ \sum y_i=u\), define
\[
 d\mu_j^u=\frac{dy_1\cdots dy_{j-1}}{j!\prod_i y_i},\qquad
 T_y g=\sum_{A'\subseteq[1,j]}(-1)^{|A'|}
                       \int_{\sum_{i\in A'}y_i}^u g(v)\,dv .
\]
The first measure has mass \(1/u\) at j=1 before the cutoff.
For r squarefree, \(R(r)=T_y g\) at \(y_i=v_{p_i}\) (the upper
endpoint can be chosen arbitrarily, since \(j>0\)).
The PNT on the last prime gives the factor \((B-A)/y_j\)
after multiplication by L, uniformly away from the cutoff
\(y_j=\epsilon\); truncated boundary intervals have a bounded cost and
a limiting null face. Use ordinary Mertens on the other \(j-1\) coordinates.
The diagonal of equal primes can be ignored by the reciprocal-square bound
\(O(X^{-\epsilon})\) up to log powers, and \(j!\) removes permutations.
The limit at this cutoff is therefore
\((B-A)\sum_j(-1)^j\int_{\min y_i>\epsilon}|T_y g|^2d\mu_j^u\).
By [R97m §3 (4)](moment.md) the unsigned series is finite.
Letting \(\epsilon\downarrow0\) and polarizing the slice isometry,
with \(T_y(g(u-\cdot))=(-1)^{j+1}T_y g\), gives (8).

For \(v_Z\to1/2\), \(H_0(e^w)\) is a finite step function on each
\(0\le w\le W\), so (8) gives its integral against the limit density
\(-\mathcal K_f(1/2)\,dw\); individual endpoints cost \(o(1)\).
For \(w>W,\ r\ge X^{.25}\), use the unit-window absolute bound and sum
\(O_A((1+W)^{1-A})\). Smaller r cost \(o(1)\) by the decay of \(H_0\)
and divisor moments. This proves
\(\mathcal I_X(Z)\to-\mathfrak S\mathcal K_f(1/2)\) for **every**
such sequence Z, hence uniformly in (7). Since \(V(Y)\sum b(k)=1\)
and \((\pi(2X+h)-\pi(X+h))/H\sim L/\mathfrak S\), (3) is the short
price asserted in §1. Equation (2) now gives the first line of (1).

## 5. Directed constant and finite checks

Let \(g_0=G_0'\) from R97r, right extended by zero at .48.
Before smoothing, the slope of the LD52 solution starts at 1,
drops by \(2w_iY_0(t_i)/K\) at each knot, then is divided by
\(Y_0(.48)\) to give \(g_0\). Here \(Y_0\) is the LD52 piecewise
linear function, not the roughness threshold. On the \(10^{-4}\)
grid the convolution at \(1/2\) pairs exactly cells j and \(4999-j\)
for \(200\le j<4800\). Directed rounding of the recurrence gives
\[
 1.9701594804097713\le\mathcal K_0(1/2)\le1.9701594804097714 .
\]
For \(\delta=10^{-12}\) we have \(g=\mathbb E g_0(\cdot+T)/(1-c_0\delta/2)\),
\(\mathbb E T=\delta/2,\ 0\le g_0\le c_0<5,\ \int_0^\infty g_0=1\).
Monotonicity bounds the translation loss in \(L^1(0,\infty)\) by
\(5\delta/2\); the normalization contributes at most as much before division.
Since the two sup norms sum to less than 11, the convolution changes by at most
\(55\delta/(1-5\delta/2)<5.50001\cdot10^{-11}\). The resulting lower
endpoint for the last gate of (1), rounded down at \(10^{-16}\), is
\(2.1758618475747713\).

Run **py -3 -B deconvolve97.py** here. It reuses the prices in
[reclaim52.py](../long-divisors/reclaim52.py) with a hash guard and
checks the directed bounds, 3,493 local inversions (263 non-squarefree
local terms generated), 79,689 squarefree identities, and 12,175 prime
nulls. In the exact small substitute from R97r (two uniforms and three
knots, \(X=65536,\ D=384,\ Y=7\)), the real shifts \(-2,+2\) have
1,632 and 1,679 long composite pairs, including 1,048 and 1,056 with m=1.
The ordered-pair digest is
68fe2cc35c8c722a92e482788c80fb13b86e24dcb4ade50db3536b679998da9f.
These are checks of the finite identities, not evidence for the missing
liminf or a new prime-pair lower bound.
