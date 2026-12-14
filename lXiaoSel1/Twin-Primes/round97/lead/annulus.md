# R97ℓ · A finite rough window on actual composites, with no trigger primes

**Result type.** This is a reduction and a signed localization estimate, not a positive lower bound on twins. The proof uses the fixed-shift quadratic estimate [LD12 §1](../../round89/long-divisors/riesz.md), ordinary BV and the elementary two-root upper sieve through [R97g](recursive.md), [R97j §§2,4](volterra.md) and [R97k §§2–5](bulk.md). It uses neither a conjectured ordinary shape law nor analytic continuation in the number of factors. No priority claim.

## 1. A statistic of finitely many actual factor shapes

Fix \(h\in\{2,-2\}\) throughout. As before let
\[
 H=\mathfrak S_2 X/(\log X)^2,\quad
 \mathfrak S_2=2\prod_{\ell>2\;\rm prime}(1-(\ell-1)^{-2}),\quad
 [f]=H^{-1}\sum_{X<n\le2X}1_{\mathbb P}(n+h)f(n),\quad B_X=[1_{\mathbb P}].
\]
Take \(k\) a sufficiently large integer, fixed as \(X\to\infty\). For a squarefree composite n use **only** the vector \(x=(\log_n p:p\mid n)\), on the simplex of sum one. Its length is \(l=\Omega(n)\). Use \(x_S=\sum_{i\in S}x_i,\ x|_S=(x_i)_{i\in S}\), and define
\[
 \Delta_x f(v)=\sum_{S\subseteq[l]}(-1)^{|S|} f(v+x_S),\quad
 {\cal W}_a(x)=|\Delta_x(1-\cdot/a)_+(0)|^2,\qquad
 A(x)=\sum_{x_S<1/2}(-1)^{|S|}.
\]
The empty-vector square is 1. For any nonempty positive vector z with sum \(\beta<1/2\), use exactly [R97j (4)](volterra.md):
\[
 b(z)=g(z)-\sum_{\emptyset\ne E\subsetneq[\#z]}
 b(z|_E){\cal W}_{(1/2-z_E)/4}(z|_{E^c}),
 \qquad
 g(z)=\begin{cases}4z_1(1-z_1)&\#z=1,\\8z_1z_2&\#z=2,\\0&\#z>2.\end{cases}
\]
Set
\[
 u_S=1/2-x_S,\quad w_S=\log(1/(2u_S))\quad (x_S<1/2),\qquad
 L_k=k/25,\quad U_k=16k/5,\quad \epsilon_k=e^{-14k}.
\]
For \(I\subseteq[0,\infty)\) let
\[
 {\cal P}_I(x)=\sum_{\substack{\emptyset\ne S\subsetneq[l]\\
                           x_S<1/2,\ w_S\in I}}
        b(x|_S){\cal W}_{u_S/4}(x|_{S^c}).
\]
Write \(Q_k(n)=0\) unless n is squarefree composite and \(\min x_i>\epsilon_k\). On this support use
\[
 Q_k(n)=
 \begin{cases}
 A(x),&3\le l\le k+1,\ l\text{ odd},\\
 -{\cal P}_{(L_k,U_k]}(x),& k+2\le l\le80k,\\
 0,&\text{otherwise}.
 \end{cases}
\]
Then, with absolute implied constant,
\[
 \boxed{\qquad
    \limsup_{X\to\infty}|B_X+[Q_k]|\ll e^{-k/80}.\qquad}              \tag{1}
\]
In particular \(\lim_k\liminf_X[Q_k]=-\limsup_X B_X\). A strictly negative value, still **not known**, would suffice. The statistic in (1) has no prime n, no semiprime n, no repetitions, no fixed trigger, no unbounded cofactor order and no divisor threshold depending on X except through the actual shape of n. The complementary integer \(n+h\) must still be genuinely prime. The annular restriction applies to the higher orders only. Neither (1) nor any bound below makes the displayed signed statistic negative.

## 2. Exact incidence and passage to slices

Write \(F(n)=\sum_{d\mid n}\mu(d)(1-2\log_n d)_+^2\). For every squarefree n, including a prime, we have the **pointwise** identity
\[
                       F(n)-A(x)={\cal P}_{[0,\infty)}(x).            \tag{2}
\]
Indeed expand each square on its two subsets, and assign the term to their union with its b-subset. If that subset has sum \(\beta\), the union has sum at most \(\beta+(1/2-\beta)/2<1/2\). For nonempty E below the middle, the sum of the assigned coefficients on all subsets of E is \(g(x|_E)\) by the recursion. The latter is the mixed difference of the full polynomial \((1-2v)^2\) at zero, or equivalently
\(\sum_{T\subseteq E}(-1)^{|T|}((1-2x_T)^2-1)\). The empty assignment is zero. Möbius inversion on the subsets proves (2). This argument does not expand the last-order arrows of R97i or transfer a parent cutoff to a child.

Use \(d\mu_i^\beta\) as in R97j, the slice of \(1/(i!\prod x_r)\) with the last coordinate eliminated by \(\sum x_r=\beta\). For \(u=e^{-w}/2,\ \beta=1/2-u\) let
\[
 A_i(w)=\int b\,d\mu_i^\beta,\quad E_i(w)=\int |b|\,d\mu_i^\beta,\quad
 C_j(u)=\int{\cal W}_{u/4}\,d\mu_j^{1/2+u}.
\]
Use \(\langle\cdot\rangle_{i,j;I}\) to denote the bracket on squarefree n, summing the indicated function of the two subvectors over the subsets in \({\cal P}_I\) with \(|S|=i,\ |S^c|=j\). Each of i,j is positive. We use two consequences of the real-axis estimates, with the justifications recorded to specify the limiting norms.

**Absolute upper price.** For intervals I contained in \([\log2,\infty)\),
\[
 \limsup_X\langle |b|{\cal W}\rangle_{i,j;I}
          \ll i^2\int_I E_i(w) C_j(u) u\,dw.                          \tag{3}
\]
On \(I\subset[0,\log2]\) the same holds with \(j^2\) instead. It also holds with either integrand restricted to a coordinate below a fixed cutoff, or with a nonnegative continuous extra weight, by compact exhaustion in the cases below. This is the two-root argument of R97j (13) and R97k §5: choose the largest prime on the first side for \(w\ge\log2\), hence of exponent at least \(1/(4i)\), and on the other side otherwise, of exponent at least \(1/(2j)\). With the other factors fixed, upper-sieve that prime and its linear translate at the genuine shift h. On compact cuts all local factors are \(1+o_X(1)\), so the implied constant after extracting \(i^2\) or \(j^2\) is absolute. The eliminated prime has reciprocal density factor missing; insert \(1/x_{\max}\ge1\) since its exponent is at most one, and the largest restriction restores the factorial by symmetry. On these cuts using \(\log_n\) instead of \(\log_X\) is a uniformly vanishing displacement. The exact lower cut \(w=0\) cannot occur for nonempty S.

For precision about exhaustion, at **fixed** i,j there is a uniform bound
\[
 |b(x|_S){\cal W}_{u_S/4}(x|_{S^c})|
      \ll_{i,j} \min(1,x_r/u_S) \quad\text{for each coordinate r}.
\]
Pair subsets at r in the ramp if on the complement; otherwise induct in the recursion for b, using \(u_E\ge u_S\) and the same ramp bound. For \(u_S\ge 1/\log X\), apply the harmonic slicing proof of R97i (5), with no trigger primes to exclude: for \(u_S\asymp v\le1/4\) a large factor on the first side has reciprocal cost \(O_i(v+1/\log X)\) after the others are fixed, and the remaining factors use the geometric mean of these minima. A complementary large prime pays the two-root price. For \(0<u_S<1/\log X\), even the unweighted sum is \(O_{i,j}((1+\log\log X)^{i+j}/\log X)\) by the same large-factor choice. Thus one may discard \(u_S\) near zero and then any small coordinates in (3), before taking open-simplex bounds. This also permits the use of (3) on unbounded intervals. No statement uniform in i,j is needed for convergence to the limiting upper **integrals**. All subsequent comparisons of these integrals have absolute constants.

**Full square.** For any fixed positive i and finite W, the portion with unrestricted complementary order and \(w\le W\) has signed reference value
\(4\int_0^W A_i(w)\,dw\). More precisely for every integer \(N\ge i\),
\[
 \limsup_X\left|
 \sum_{1\le j\le N-i}\langle b{\cal W}\rangle_{i,j;[0,W]}-
     4\int_0^W A_i(w)\,dw\right|
 \ll\sum_{j>N-i}\int_0^W d_{i,j}(w)E_i(w)C_j(u)u\,dw,                \tag{4}
\]
where \(d_{i,j}(w)=i^2\) above \(\log2\), \(j^2\) below. To see this, start with the **arithmetic square** \(G_t\) in R97j (11)–(12) with \(\Omega(t)=i\), not an infinite-order pointwise approximation by the continuous square. Choose the auxiliary fixed order in that proof larger than \(i+W+2\), so the entire needed w-interval is covered. Remove primes below \(X^\eta\) first from t and then from the cofactor by that proof's conditional Gram estimate, at \(o_{\eta\downarrow0}(1)\) limiting cost. Repetitions above \(X^\eta\) are negligible. On the remaining compact cuts all orders are bounded in terms of \(\eta\); the square converges uniformly to the continuous one and the coefficients to b by R97j (4). Endpoint strips have zero limiting cost by the same compact two-root upper estimate. Discarding the orders \(j>N-i\) costs (3) on this cut; extend its nonnegative upper integral to all those orders before sending \(\eta\downarrow0\). The fixed finite orders retained on the left of (4) exhaust as just proved. This proves (4) without exchanging an infinite order sum with the X limit.

## 3. The outside cutoff and both inside completions

Use \(K_j(t)=\int{\cal W}_{1/4}\,d\mu_j^t,\ \kappa_\rho(w)=\sum_{j\ge1}\rho^j K_j(1-e^{-w})\). We need a small-radius estimate in addition to R97k:
\[
  \rho=1/10,\quad s=4/25:\qquad
       \int_0^\infty e^{-sw}\sum_{i\ge1}\rho^i E_i(w)\,dw \ll 1.         \tag{5}
\]
Indeed \(\kappa_\rho\le\rho(1-\rho) K_1(1-e^{-w})+\rho^2\kappa_1\). By R97k (4), \(\kappa_1\le4\); \(K_1(t)=\min(16t,1/t)\). Its weighted integral is bounded by \(1/s+9/24+\log4\): above the constant 1 use \((1-t)^{s-1}\le1/(1-t)\), the triangle on \([1/16,1/4]\) of area \(9/32\) times \(4/3\), and \(1/t\) on the remaining interval. Thus the weighted kernel norm is at most
\[
 \rho(1-\rho)(1/s+9/24+7/5)+4\rho^2/s <1 .
\]
The positive majorant of R97j (7) proves (5). For the cofactor slices we use
\[
 \sum_{j\ge1}\rho^{j-1} C_j(u)\ll_\rho u^{-\rho},
                    \quad \rho\in\{1/10,4/3,7/5\}.                   \tag{6}
\]
The two larger values are R97k (11). The small one follows from exactly R97j §2's two-tent majorant: for comparable frequencies of dyadic size T its integral is \(O(T^{2\rho-3}\int_0^{4T}(1+w)^{-\rho}dw)=O(T^{\rho-2})\); the separated-size part is summable by the same displayed bound there.

Define
\[
 P_{N,I}=[\,1_{\mu^2(n)=1,\ 2\le\Omega(n)\le N}{\cal P}_I(x)\,].
\]
At \(\rho=1/10\), on \(i+j\le k+1\) we can insert the multiplier \(\rho^{i+j-1-k}\ge1\). By (3), (5) and (6) the total limsup absolute incidence cost of the **outside** is
\[
 \begin{split}
 \limsup_X |P_{k+1,(U_k,\infty)}|
 &\ll k^2 \rho^{-k}
   \int_{U_k}^\infty e^{-(1-\rho)w}\sum_i\rho^i E_i(w)\,dw\\
 &\ll k^2\exp\!\big(k\log10-(1-\rho-4/25)U_k\big)
   \ll e^{-k/80}.
 \end{split}                                                        \tag{7}
\]
The asserted bound is valid also with the absolute value inside each incidence. This cuts an extremely small but potentially expensive neighborhood of the middle.

At \(\rho=4/3\), equations (4), (6) and R97k (8) give, for any fixed \(W,N\ge1\),
\[
 \limsup_X\left|P_{N,[0,W]}-4\int_0^W A_*(w)dw\right|
        \ll (1+N)^2 \rho^{1-N}\exp((13/2+1/3)W),
        \qquad A_*=\sum_{i\ge1}A_i.                                  \tag{8}
\]
Indeed missing orders have \(i+j>N\) and \(\rho^{i+j-1-(N-1)}\ge1\); for \(w<\log2\) absorb \(j^2\rho^{j-1}\ll(7/5)^{j-1}\), for larger w use \(i^2\le N^2\) for retained i. Orders \(i\ge N\) of the full integral cost \(O(\rho^{-N}e^{13W/2})\). These are the same prices as R97k §5, with an independent upper order N.

Apply (8) at \((N,W)=(80k,U_k)\). Here \(80\log(4/3)>(41/6)(16/5)+1\); R97k (9) now gives \(P_{80k,[0,U_k]}=4+O(e^{-k/80})\) in limiting error. At \(w\le L_k\), the cost of removing the actual orders \(k+2\le i+j\le80k\) is \(O(e^{-k/80})\) by the same estimate from (3) with \(N=k+1\), since \(\log(4/3)>41/150+1/80\). Equivalently subtract (8) at \(N=80k\) and \(N=k+1\) with \(W=L_k\). Thus
\[
 P_{k+1,[0,\infty)}
   =4-[\,1_{\mu^2(n)=1,\ k+2\le\Omega(n)\le80k}
               {\cal P}_{(L_k,U_k]}(x)\,]+O(e^{-k/80})               \tag{9}
\]
in limsup absolute error. In the direct absolute argument for the last removal, take \(i^2\le (80k)^2\), including when \(i>k+1\).

By LD12, the F mass removed outside the squarefree orders \(\le k+1\) has limiting cost \(O(k^5(2/3)^k)\); the full F mass tends to 4. Substituting (2) and (9) cancels the two 4's. Since A vanishes on squarefree even orders by the complementary involution, this proves (1) **before** the least-factor cut.

## 4. A uniform marked isometry to remove tiny factors

This part concerns the two finite lists of orders, without any residue triggers. First take \(a>0,\ f_a(x)=(1-x/a)_+\). The isometry R97k (3) by Laplace uniqueness gives, for every compactly supported Lipschitz f,
\[
 \sum_{j\ge1}\int |\Delta_y f(0)|^2\,d\mu_j^t
             \le\int_0^t |f'(v)|^2dv\quad (t>0),                     \tag{10}
\]
with equality almost everywhere in t. The inequality holds at every t since the left side is lower semicontinuous: scale to the unit simplex, use continuity of each finite integrand and apply Fatou. This direction avoids exceptional-slice issues when parameters vary.

For \(0<d<s,\ d<a\), marking one slot \(y\le d\) gives
\[
  \sum_{j\ge1}\int 1_{\min y_i\le d}\,{\cal W}_a\,d\mu_j^s
   \ \le\ \int_0^d \frac{dy}{y}\int_0^{s-y}
              |(f_a-f_a(\cdot+y))'(v)|^2\,dv
   \ \le\ \frac d{a^2}.                                               \tag{11}
\]
The mark cancels one factorial and the remaining order is positive since \(d<s\). The derivative lives only on an interval of length y. In particular, (10) gives \(\sum_j C_j(u)\le4/u\), and (11) gives \(\le16d/u^2\) with the mark.

For the first subvector put \(\nu=9/10\) and define
\[
 E^\nu(w)=\sum_{i\ge1}\int |b(x)|\sum_{r=1}^i x_r^{-\nu}d\mu_i^{1/2-u},\quad
 E(w)=\sum_i E_i(w),\quad
 K^\nu(t)=\sum_{j\ge1}\int{\cal W}_{1/4}(y)\sum_{r=1}^j y_r^{-\nu}d\mu_j^t .
\]
We claim
\[
     \int e^{-3w}E(w)\,dw+\int e^{-(3+\nu)w}E^\nu(w)\,dw\ll1,           \tag{12}
\]
over the positive half-line. The first follows from R97j (7) since
\[
 \int e^{-3w}\kappa_1(w)dw=16(1-(3/4)^4)/(3\cdot4)<1.
\]
For the second, \(K^\nu\) is integrable against \(e^{-t}dt\): mark one variable y and use R97k (3) on \(f_{1/4}-f_{1/4}(\cdot+y)\), including its constant-at-zero term. The resulting bound is a constant times \(\int_0^\infty e^{-y}\min(1,y)y^{-1-\nu}dy\). Hence the kernel \(\kappa^\nu(w)=K^\nu(1-e^{-w})\) is integrable against \(e^{-(3+\nu)w}dw\). The recurrence bounds the marked density by its initial term plus
\[
          E^\nu *\kappa_1 + \big(2^\nu e^{\nu\cdot} E\big)*\kappa^\nu.
\]
The exponential in the second summand comes from scaling by the slack **before** deletion. The initial term is integrable with the stated weight by \(g_1=O(x),\ g_2=8xy\) and \(\nu<1\). Apply the inequality first to finite order sums and absorb the first convolution. This proves (12).

For k large the annulus starts above \(\log2\). In (3) use \(i^2\le(80k)^2\), first on a complementary coordinate below \(\epsilon_k\), then on a first coordinate that small. By (10)–(12) the combined limsup absolute incidence cost is
\[
 \ll k^2\big(\epsilon_k e^{4U_k}+
                  \epsilon_k^\nu e^{(3+\nu)U_k}\big)\ll e^{-k/80}.    \tag{13}
\]
Indeed \(\epsilon_k<u/4\) throughout and the exponent losses are only \(12.8k\) and \(12.48k\) against \(14k\) and \(12.6k\), respectively.

## 5. The sharp low rows

For completeness we price the same deletion in the low sharp statistic with a constant uniform in k. For squarefree \(n\) of order \(l\ge3\) with least prime p, pairing at p gives
\[
               |A(n)|\le\#\{b\mid n/p:\sqrt n/p\le b<\sqrt n\}.
\]
If \(\log_n p\le\epsilon_k\) we may assume \(v_p=\log_Xp\le2\epsilon_k\). Both b and \(n/(bp)\) have a prime of exponent \(\ge1/(3l)\). Choose their largest primes r and s, respectively. Fix p and the other \(l-3\) factors; their product with p is R. Each of the \(l-3\) factors has two possible assignments. For r the interval \([\sqrt X/p,\sqrt{2X}]\) on b has reciprocal prime cost \(O(l v_p)\) by the elementary prime upper bound and partial summation. With r fixed, sieve \(s,rRs+h\) by two roots as in R97g §4. The exceptional product at the primes of rR is \(\le l+1\) by comparison with \(\prod_{a=3}^{l+2}(a-1)/(a-2)\). Thus after division by H this costs \(O(l^3/(rR))\), with absolute constant as X tends to infinity at fixed k. Summing r and the unordered remaining factors gives
\[
 [1_{\mu^2(n)=1,\ \Omega(n)=l,\ \log_n P^-(n)\le\epsilon_k}|A(n)|]
 \ll l^4\sum_{p\le X^{2\epsilon_k}}\frac{v_p}p\,
       \frac{(2\log(1/v_p)+C)^{l-3}}{(l-3)!}
 \ll l^4\,4^l\sqrt{\epsilon_k}.
\]
The first bound uses Mertens above p and distinctness. For the second use \(z^j/j!\le4^j e^{z/4}\) and \(\sum_{p\le X^{2\epsilon_k}}v_p^{1/2}/p\ll\sqrt{\epsilon_k}\) by log-dyads. Summing \(l\le k+1\) costs \(O(e^{-k/80})\), completing (1).

The critical order of limits is k fixed, then X large, then k increased. Formula (1) replaces an infinite-order test by finite, positive-exponent shapes on the actual composite sample. It provides no uniform approximation of those shapes by their ordinary densities; in particular its signed error is measured against the **unknown** \(B_X\).
