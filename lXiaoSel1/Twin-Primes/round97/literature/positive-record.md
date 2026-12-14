# R97-L35 · A positive record polynomial, and a true prime row with a moving rough quotient

**Inputs.** [BFI III via Fiorilli v1, Theorem 1.2, pp.1–2](https://arxiv.org/pdf/1108.0439v1#page=2), ordinary BV, PNT, Mertens and Brun–Titchmarsh. There is **no** use of a shrinking-power variant of LD57, or of Hughes. This is a paper calculation. The parameter below is a sufficient budget, not an optimality or priority claim. Distinguish large prime divisor d from a prime **cofactor**.

## 1. Two budgets

Write \(L=\log X,\ \ell=\log L,\ h=\pm2,\ H=\mathfrak S_2 X/L^2,\ Y=\exp(L^\kappa),\ \kappa>0\). For odd n let \(b(n)=n_{\le Y}\) contain all prime powers up to Y by **base prime**, and \(\pi_Y(b)\) be the complete small-part model of [L34 §1](maximal.md). Use
\[
 \mathcal D\subset\{d\le\sqrt X\,\exp(L^\lambda):P^-(d)>Y\},\
 \lambda\ge0,\quad Z=\sum_{d\in\mathcal D}\frac1{\phi(d)},\
 \beta=\max(\lambda,\kappa).
\]
For \(X\le t\le2X\) define
\[
 C_{d,b}(t)=\sum_{X<n\le t,\ d\mid n,\ b(n)=b}1_{\mathbb P}(n+h),
 \qquad M_{d,b}(t)=\frac{\pi_Y(b)}{\phi(d)}(\pi(t+h)-\pi(X+h)).
\]
The primes in \(\mathcal D\) may be selected arbitrarily; composite d with no prime factor \(\le Y\) are allowed too. Define
\[
 \varphi_*=(1+\sqrt5)/2,\quad
 C_*=(1+\varphi_*)\log(1+\varphi_*)-(2-\varphi_*)\log(2-\varphi_*)+2-2\varphi_*
 =1.65120297\ldots .
\]
For some fixed \(\delta>0\) depending on the exponent slack:
\[
 \boxed{\ \sum_{d\in\mathcal D}\sum_b \sup_t |C_{d,b}(t)-M_{d,b}(t)|
       \ll L^{-\delta}\,(H+XZ/L)\quad\text{if}\quad3\beta+C_*\kappa<1.\ }       \tag{1}
\]
Thus for \(\lambda\le\kappa\), the entire record works for \(\kappa<1/(3+C_*)=.21499814\ldots\). All b, all d, all their separately chosen endpoints occur in this one total variation. For \(b=1\) alone we have a stronger, **relative-to-rough** estimate:
\[
 \boxed{\ \sum_{d\in\mathcal D}\sup_t |C_{d,1}(t)-M_{d,1}(t)|
        \ll L^{-\kappa-\delta}(H+XZ/L)\quad\text{if}\quad3\beta+\kappa<1.\ }     \tag{2}
\]
In particular \(\kappa<1/4\) works for (2) if \(\lambda\le\kappa\).

For example use \(\mathcal D=\{d\text{ prime}:\sqrt X<d\le2\sqrt X\}\), \(\lambda=0\); \(Z\sim 2\log2/L\). By Mertens,
\(\pi_Y(1)=\prod_{2<p\le Y}(1-1/(p-1))\sim e^{-\gamma}\mathfrak S_2 L^{-\kappa}\).
Thus the number of pairs \(d,m\) with **d prime** in that interval, \(X<dm\le2X,\ dm+h\) **prime**, \(P^-(m)>Y\) is
\[
                 (2e^{-\gamma}\log2+o(1))\,H L^{-\kappa}.          \tag{3}
\]
Formula (3) counts labelled pairs only. In fact uniqueness does not follow merely from both d exceeding \(\sqrt X\) when \(n\) can be \(2X\). The statement (2) keeps the row errors absolute, not only their sum with signs. These are genuine true-shift prices, but the remaining m can be composite. For a larger family \(\mathcal D\), the factor \(1+LZ\) in H units must be retained.

## 2. A positive upper polynomial for each exact record

For b odd and Y-smooth condition on \(b\mid n\) and on \(d\mid n\) in the model. Their combined mass is \(1/(\phi(d)\phi(b))\). The events \(p\mid n/b\) for \(2<p\le Y\) become independent with conditional probabilities
\[
 w_p=\frac{\phi(b)}{\phi(bp)}=\begin{cases}1/p,&p\mid b,\\1/(p-1),&p\nmid b.\end{cases}
\]
Let \(K=\sum_{2<p\le Y}1_{p\mid n/b},\ G(z)=\prod_{2<p\le Y}(1-w_pz)^{-1},\
 \mu_0=\kappa\ell,\ N=\lceil(1+\xi)\mu_0\rceil\), for fixed small \(\xi>0\).
Here \(\sum w_p=\mu_0+O(1),\ \sum w_p^2=O(1),\ w_p\le1/2\) uniformly, even for repeated primes in b. Write
\[
 G_N=[z^N]G(z)/(1-z),\quad
 P_N(v)=\frac{[z^N] (1-z)^v G(z)/(1-z)}{G_N},\quad U_{b}(v)=P_N(v)^2.
\]
The displayed coefficient brackets apply to the entire following product. For nonnegative integer v this satisfies \(U_b(v)\ge1_{v=0}\) identically. In the model,
\[
 \mathbb E\,U_b(K)=G_N^{-2}[z^N w^N]\frac1{(1-z)(1-w)}
 \prod_p\left(1+\frac{w_p(1-w_p)zw}{(1-w_pz)(1-w_pw)}\right).
\]
Here and below the product runs over the specified odd primes. The product has nonnegative coefficients and sum \(G(1)\); thus the expectation is at most \(G(1)/G_N^2\). The coefficient sequence of \(G(z)/G(1)\) is a probability law with exponential moment at \(z=1+t,\ 0<t<1/2\) at most \(\exp(t\mu_0+O_t(1))\). By choosing t small in terms of \(\xi\),
\[
  1-G_N/G(1)\ll L^{-c_\xi},\qquad
  \mathbb E\,U_b(K)=(1+O(L^{-c_\xi}))/G(1),\qquad
  \frac1{\phi(b)G(1)}=\pi_Y(b)                                     \tag{4}
\]
for some \(c_\xi>0\). Only a positive upper polynomial is needed: after summation the total true mass has a separate direct estimate.

## 3. Two circles for the Newton weights

Write \(U_b(K)=\sum_{j=0}^{2N}a_{b,j}\binom Kj\). The binomial expansion of \(((1-z)(1-w))^K\) gives
\[
 a_{b,j}=(-1)^j G_N^{-2}[z^N w^N]
          \frac{G(z)G(w)}{(1-z)(1-w)}(z+w-zw)^j.                    \tag{5}
\]
Let \(v=j/N\). Uniformly in b and j,
\[
 |a_{b,j}|\le \exp\{N F(v)+O(\xi\mu_0+\log(2+\mu_0))\},\qquad
 F(v)=\begin{cases}
 0,&0\le v\le1,\\
 -(2-v)\log(2-v)+v\log v+2-2v,&1<v\le2,
 \end{cases}                                                        \tag{6}
\]
with \(0\log0=0\). The O constant can be taken absolute once X is sufficiently large in terms of \(\xi,\kappa\). Indeed use \(|z|=|w|=t\le1-1/N\), write \(u=(\Re z+\Re w)/(2t)\). Then
\[
 |G(z)G(w)|/G_N^2\le\exp(2\mu_0(tu-1)+O(1)),\qquad
 |z+w-zw|^2\le t^2(4+t^2-4tu).
\]
Replace \(\mu_0\) by N in the first bound at cost \(O(\xi\mu_0+1)\) in the exponent. Cauchy gives, per N except for these errors and \(2\log N\),
\[
       (v-2)\log t+2(tu-1)+\tfrac v2\log(4+t^2-4tu).
\]
Take \(t=1-1/N\) for \(v\le1\), \(t=2-v\) for \(1<v<2\), and \(t=1/N\) at \(v=2\). In each case \((2-t)^2\ge v\); derivative in u is nonnegative for \(u\le1\). At \(u=1\) the expression is \((v-2)\log t+v\log(2-t)+2t-2\), giving (6) including the endpoints. In particular \(F\le0\) since \(F'=\log(v(2-v))\) for \(v>1\).

Retain \(b\le K_X=\exp(L^{\kappa+\xi}),\ \omega(b)\le N\). For each \(b\mid n\) expanding \(\binom Kj\) means choosing squarefree k with \(P^+(k)\le Y,\ \omega(k)=j,\ bk\mid n\); k may share primes with b. With arbitrary coefficient of modulus \(\le1\) per b,d, group by \(m=dbk\). Then \(d=m_{>Y}\) is determined. For \(u=m_{\le Y}\) the number of possibilities for k of order j is \(\le\binom{N+j}j\), since \(\omega(u)\le N+j\) whenever one such k exists. This counts overlap and powers without any coprimality assumption on b,k. The coefficient of m thus has modulus at most
\[
             L^{\kappa C_*+O(\xi)+o(1)}.                            \tag{7}
\]
Indeed add \(H(v)=(1+v)\log(1+v)-v\log v\) to F by the elementary binomial entropy bound. H increases on \([0,1]\); the derivative of \(H+F\) on \([1,2)\) is \(\log((1+v)(2-v))\), so the maximum is at \(\varphi_*\). For the **single row b=1**, k is determined and (7) improves to \(L^{O(\xi)+o(1)}\).

## 4. Turning upper estimates into total variation

At any common \(t\in[X,2X]\), define \(C^U_{d,b}(t)\) as \(C_{d,b}(t)\) with \(1_{b(n)=b}\) replaced by \(1_{b\mid n}U_b(K)\), and \(M^U_{d,b}(t)\) using the conditional expectation in (4). Both dominate their row and both are nondecreasing in t. Throughout this paragraph sum over the retained b of §3 and \(d\in\mathcal D\). The model of every expanded term is exactly \(1/\phi(dbk)\). Taking arbitrary phases **after t is fixed**, (7) implies
\[
 H^{-1}\sum_{d,b}|C^U_{d,b}(t)-M^U_{d,b}(t)|
             \ll L^{-1+3\beta+\kappa C_*+O(\xi)+o(1)}.             \tag{8}
\]
Use ordinary BV up to \(\sqrt X L^{-A}\) with A large enough. The rest has upper endpoint \(Q=Q_* K_XY^{2N}\), \(Q_*=\sqrt X\exp(L^\lambda)\), so \(\log_X Q-.5\ll L^{\beta+\xi-1}\) and its \(1/\phi\)-mass is \(O(L^{\beta+\xi})\). The common-endpoint BFI bound gives \(H L^{-1+3\beta+3\xi+o(1)}\) before coefficient costs, exactly as in [L33 §3](sharp-record.md), at both X and t. In particular the total over d alone with no conditions on b has discrepancy \(\ll H L^{-1+3\beta+o(1)}\) by the same theorem. Take \(\xi\) small enough for a power saving in (8).

For the omitted b the true and model masses at \(2X\) are \(\ll(XZ/L)L^{-c}\) with some \(c>0\). For the model this follows from the Euler product for \(b^{1/\log Y}\) and the exponential moment for \(\omega(b)\), of logarithm \((R-1)\mu_0+O_R(1)\) at \(R>1\), taking R sufficiently near 1. On the true side the \(b>K_X\) tail costs even \(O_A(X L^{-A})\) by the same Rankin bound of [L31 §2](occupied.md), including all divisor choices. For the other omitted b expand
\(R^{\omega(b)}=\sum_{k\mid b}\mu^2(k)(R-1)^{\omega(k)}\), with \(k\le K_X\). For each d,k Brun–Titchmarsh on \(dk\le X^{.6}\) costs \(O(X/(L\phi(d)\phi(k)))\). The k sum costs \(\ll_R\exp((R-1)\mu_0)\). This proves the stated bound with the harmless additional \(O_A(XL^{-A})\) for very thin families.

Now the **true** excess \(\sum(C^U-C)(2X)\) over retained rows is nonnegative. Its upper bound follows by subtracting the independently estimated full d mass, restoring the omitted b and using (4),(8):
\[
  \sum_{d,b}(C^U-C)(2X)\ll (H+XZ/L)L^{-c'}
\]
for some \(c'>0\). This also dominates the sum of the suprema of those excesses by termwise positivity. Model excesses obey the same bound by (4). To take separate endpoints in (8), use a common grid of \(O(L^\nu)\) equal subintervals of \([X,2X]\), \(\nu>0\) sufficiently small. By monotonicity of the two U sums, charge each grid discrepancy at most once in the total over all endpoints of the grid and add the sum over rows of their **largest model increment**. This last cost is \(O((XZ/L)L^{-\nu})\) by (4) and the PNT. This proves (1) with a possibly smaller \(\delta\).

For (2) alone one does not need positivity or a tail balance: expand
\(1_{b(n)=1}=\sum_{k\mid n,\ P^+(k)\le Y}\mu(k)\)
and cut \(k\le K_X\). True tail is \(O_A(XL^{-A})\) by the above moment, model tail likewise by \(\sum_{k} \mu^2(k)k^{1/\log Y}/\phi(k)\ll L^{O(1)}\) over Y-smooth k. Since d is Y-rough the coefficient at \(dk\) has modulus at most 1. The common t cost is therefore \(H L^{-1+3\beta+3\xi+o(1)}\). Apply the same grid argument directly to the nonnegative C and M, using the factor \(\pi_Y(1)\ll L^{-\kappa}\) in the increments. This gives (2).

**Verification.** [positive-record97.py](positive-record97.py) tests conditional moments, overlapping powers, aggregated Newton coefficients, both prime directions and the two-circle budgets. The finite sample verifies identities, not error estimates.
