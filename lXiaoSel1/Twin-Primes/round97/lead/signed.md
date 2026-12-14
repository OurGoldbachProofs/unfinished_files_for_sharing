# R97a · A signed fixed-shift test: what the interpolated rows actually exclude

**Status.** Paper transfer under the cited arithmetic inputs. The signed estimates in §3 are **open**, not a proof that any twin lower bound is positive. Neither upper budget below is itself a signed estimate. No extra credit from changing the test is claimed.

## 1. One sequence, two alternative charges

Fix **one** sign \(h=2\) or \(-2\), and use one sequence \(X=2^j\to\infty\) throughout. The true inequalities also work for general \(X\to\infty\); the common interpolated table is asserted only on the dyads. Use
\[
 H=\mathfrak S_2 X/\log^2 X,\quad \mathfrak S_2=2\prod_{p>2}(1-(p-1)^{-2}),\qquad
 [f]=H^{-1}\sum_{X<n\le2X}f(n)1_{\mathbb P}(n+h).
\]
Write \(x=\log_X P^-(n)\), \(B_X=[1_{\mathbb P}]\), \(\lambda(n)=(-1)^{\Omega(n)}\), and
\[
 F(n)=\sum_{d\mid n}\mu(d)(1-2\log_n d)_+^2,\quad
 G_t=[1_{x>t}F],\quad L_t=[1_{x>t}\lambda F],\quad
 V_j(I)=[1_{\{\mu^2(n)=1,\,\Omega(n)=j,\,x\in I\}}F].
\]
A bare interval \((t,\infty)\) on V is abbreviated \(>t\). Put \(c=1/100\). The M column of [R96-L3 (1)](../../round96/literature/staircase.md) at \(V=100\), not either Li branch, gives
\[
 \liminf G_c\ge g_*:=4-.08-.003040092009=3.916959907991                \tag{1}
\]
because its Dickman correction is nonnegative. The following two upper charges apply on **this same sample**, either sign, no optional minus-direction improvement:
\[
\begin{array}{c|c|c|l|l}
 &a&b&\text{charged mass }P&\text{upper }K\text{ for }\limsup P\\ \hline
 W&.182&.206& V_2((a,b])+V_3(>a)&.371881891+.66913022357346=1.04101211457346\\
 D&1/7&2/7& J_2(\psi)+V_3(>a)&1.298995947446
\end{array}
\]
The first uses [batch 30](../../community/batch30/SUPPLEMENT.zh.md) for the two- and three-prime layer **together** in \((a,b]\), then the empty-selection bill [R96a §5](../../round96/lead/quantile.md) for triples **above b**. The second uses [R96d §4](../../round96/lead/complementary.md) once, with \(J_2(\psi)=[1_{\mu^2(n)=1,\,\Omega(n)=2}\psi(\log_n P^-(n))]\), \(\psi(t)=1_{a<t\le b}\min(4t^2,.26)\); there is **no extra F** in this term. These alternatives cannot be added. The residual in the original notation is respectively
\[
 W_c=V_2(>c)-V_2((a,b])+V_3((c,a]),\qquad
 R_c=V_2(>c)-J_2(\psi)+V_3((c,a]).
\]

## 2. The precise weight and its prime component

In either row set \(\Sigma_X=[1_{x>c}Fu(x,n)]\) with the following multipliers:
\[
\begin{array}{c|c|c|c}
 & c<x\le a & a<x\le b & x>b\\ \hline
 W&1&-2&(3\lambda(n)-1)/2\\
 D&1&(5\lambda(n)-3)/4&(3\lambda(n)-1)/2.
\end{array}                                                        \tag{2}
\]
Thus \(\Sigma^W=G_c-3G_a+\tfrac32(G_b+L_b)\), while
\(\Sigma^D=G_c-\tfrac74G_a+\tfrac14G_b+\tfrac54 L_a+\tfrac14 L_b\).
Only true \(P(n+h)\) is used in each bracket.

The even squarefree layers of order at least four vanish in F by complementary divisors and the vanishing higher differences of a quadratic. On five distinct primes the sign is nonpositive by the centered-box convolution in [LD12 §4](../../round89/long-divisors/riesz.md), not an assertion about seven. For \(x>a\) there are at most six factors, except for the possible seventh at \(a=1/7\); in that case all seven would be in \((X^{1/7},2X^{1/7}]\), giving \(O(X/\log^7 X)=o(H)\) products. Higher orders cannot occur for large X. On \(x>c\) all repetitions contribute \(o(1)\): the count is \(O(X^{1-c}+\sqrt X)\), the number of divisors is bounded in terms of c. Hence \(\mu\) can replace \(\lambda\) in (2) at cost \(o(1)\).

With \(J'=V_2((a,b])\) in W and \(J'=V_2((a,b])/6\) in D, the exact algebra up to those negligible exceptions is
\[
 \boxed{\Sigma_X=G_c-3\{B_X+J'+V_3(>a)+V_5(>a)\}+o(1).}                 \tag{3}
\]
Indeed primes carry \(F=1,u=-2\); all other odd high rows have \(u=-2\); the only surviving even high order is two with loss \(3\) or \(1/2\) in the middle and none beyond b. Thus the **net** coefficient of twins in \(\Sigma\) is **\(-2\)**, not \(-3\), because \(G_c\) contains \(+B_X\).

For D, \(4t(1-t)/6\le\min(4t^2,.26)\) on \((1/7,2/7]\). The left side is exactly one sixth of F on semiprimes at \(t=\log_n P^-(n)\). Replacing the two endpoints in x by those in t costs \(o(1)\) by the fixed product-box caps used in [batch 31](../../community/batch31/reroute.md): contain the differing points in fixed strips of width \(\epsilon\), then send \(\epsilon\downarrow0\). Thus \(J'\le J_2(\psi)+o(1)\). In W there is no comparison loss. More explicitly let \(Z=W_c\) or \(R_c\), \(Q=P-V_3(>a)-J'\), and \(T=V_5((c,a])+\sum_{j\ge7,\ j\ {\rm odd}}V_j(>c)\). Then
\[
 \Sigma_X=3Z-2G_c+3T+3Q+o(1).
\]
In W, \(Q=0\); in D it is asymptotically nonnegative. This displays the same W/H or R/H accounting: the low fifth and all higher odd terms are retained with their signs. There is no addition of a separate high-layer estimate.

## 3. The conditional thresholds

Equations (1)–(3), \(V_5(>a)\le0\) and the indicated **one** charge yield
\[
 \liminf_X(3B_X+\Sigma_X)\ge g_*-3K =
 \begin{cases}
 .79392356427062 & (W),\\
 .019972065653 & (D).
 \end{cases}                                                       \tag{4}
\]
If \(s=\liminf_X\Sigma_X\), choose a subsequence of the **same** X with \(\Sigma_X\to s\); on it (4) gives \(\liminf_{\rm subseq}B_X\ge(g_*-3K-s)/3\), hence also this lower bound on the full \(\limsup B_X\). Finiteness can also be seen from the compact fixed product bounds for \(x>c\). In W the **weak** open target \(s<.79392356\) already suffices for a positive result; in D it is \(s<.01997206\). Under the **stronger** open target \(s<0\), one obtains respectively \(\limsup B_X>.26464118\) or \(>.00665735\). No uniform-in-X twin lower bound is inferred.

These are **not** statistically independent observations of B. They are attackable without inserting an indicator \(1_{\mathbb P}(n)\) into an estimate: all the new signed terms have the explicit fixed-shift sum
\[
 H L_t=\sum_{\substack{d\le\sqrt{2X}\\P^-(d)>X^t}}\mu^2(d)
 \sum_{\substack{X<dm\le2X\\P^-(m)>X^t}}
 \lambda(m)(1-2\log_{dm}d)^2\,1_{\{d\le\sqrt{dm}\}}\,1_{\mathbb P}(dm+h),
\]
with \(P^-(1)=\infty\); \(HG_t\) replaces \(\mu^2(d)\lambda(m)\) by \(\mu(d)\). One may therefore try a joint signed estimate on these divisor sums, or on the same sums grouped by the true least prime. The cutoff \(d\le\sqrt{dm}\) is genuine. The term \(d=1\) is **not** negligible, and no cancellation of any one isolated component is taken to settle the combination. An argument assuming a positive B to control this sum would be circular.

## 4. Exact elimination test on the R96e family

Use **the construction** of [R96e §§1–2](../../round96/lead/interpolate.md), not just its listed moment equalities. Keep the genuine n, its prime factors, the cutoffs, F and the normalization; replace only \(1_{\mathbb P}(n+h)\) by the resulting common Boolean A. Its dyadic buffers ensure the same output block. The neighbor not chosen by the construction is divisible by 3; the filler neighbor has a prime factor at most \(Y=X^{1/(\log\log X)^2}<X^c\) eventually. The only contributing n are therefore genuine semiprimes \(pq\) with \(v=\log_Xp\in(.206,.25]\), \(q>p\). On these rows \(\lambda=1\), \(u_W=1,\ u_D=1/2\); the prime input count \(B_X^A\) is zero. Consequently for **all** allowed profiles, on both signs,
\[
 G_c^A=\Sigma_W^A=2\Sigma_D^A
 = \sum_{p\ {\rm in\ band}}4v(1-v)\sigma_pm_{p,h}+o(1),\qquad
 \sigma_p=((p-1)(1-v))^{-1},\quad 0\le m_{p,h}\le4.                   \tag{5}
\]
Indeed the rounded row quotas cost \(O(X^{.25}/H)\), and \(\log_n p=v+O(1/\log X)\) uniformly. The prime number theorem yields \(\sum4v(1-v)\sigma_p\to4(.25-.206)=.176\).

* The **actual negative tests** \(s<0\) both fail on every profile, including all-zero. Taking \(m=1\) everywhere gives limits .176 and .088; in particular it fails the weak D test too.
* In W, even the largest profile gives only .704: **every** interpolated profile passes the weak W test. This family does **not** rule out obtaining that weaker estimate by different arguments.
* No profile satisfies (1), since \(G_c^A\le.704+o(1)\). The W bill P is zero here, while the D bill is at most \(\sum 4v^2 \sigma_p \cdot 4+o(1)\le(.25/.75)\cdot.704+o(1)\), well inside the caps. Some positive lower-witness assertions used to derive those caps also fail here. Thus the separation only concerns Gram plus the listed R96e tests. It is **not** an impossibility theorem about the full true inputs, nor evidence that either signed estimate holds for primes.

See [signed97.py](signed97.py) for rational threshold arithmetic and a finite identity check, not a computation of any limiting statistic.
