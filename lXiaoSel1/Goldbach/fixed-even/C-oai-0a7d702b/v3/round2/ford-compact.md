# A compact least-prime test with fixed real coefficients at each even integer

Batch 21. A paper argument using [the signed window](../scout/ford-window.md) and its adaptation of [Ford–Maynard, equation (8.5)](https://arxiv.org/pdf/2407.14368#page=65). No GRH input. The sought upper bound on the specific prime correlations has **not** been proved. The aim is to discard all subpower factors, the arbitrary test coefficients and the three Fourier logarithms in the sufficient Type II criterion.

## 1. Statement

Use $x=N/2$, $\Pi=x/(2L)$, $L=\log x$, $\nu=.1663$, $\varepsilon>0$ sufficiently small and fixed, $\zeta=\nu-2\varepsilon$, $z=x^\zeta$, $Y=x^{1/2-2\varepsilon}$, $Z=x^{(1-\nu)/2}$. Retain the measures $a_n,b_n,w_n=a_n-b_n$ and the coefficient $\lambda(d)=\mu(d_-)g(d_+)$ of [the signed window §1](../scout/ford-window.md) on $x/2<n\le x$. In particular $d_-$ uses primes $<z$ and the large part $d_+$ has nonzero coefficient only up to $Y$. Write $t(d)=\log d/L$.

Choose a fixed $C^\infty$ cutoff $\Phi$ equal to one on $[0,1/2-7\varepsilon/4]$, decreasing to zero by $1/2-5\varepsilon/4$, between zero and one on the positive axis. Extend smoothly with compact support on the real line. Write
\[
   H_\Phi(n)=\sum_{d\mid n}\lambda(d)\Phi(t(d)),\qquad
   \mathcal T_{\Phi,\eta}=\sum_{\substack{x/2<n\le x,\ n\ {\rm squarefree}\\
                              x^\eta\le P^-(n)<z}} w_n H_\Phi(n).
\]
For all sufficiently small fixed $\varepsilon$, then sufficiently small fixed $\eta>0$ (depending on $\Phi$), all sufficiently large even $N$ satisfy
\[
       \sum_{x/2<p\le x}a_p\ \ge\ .00102\,\Pi-\mathcal T_{\Phi,\eta}.     \tag{1}
\]
The constants here use only $C\ge .001060188$ in the signed-window calculation. The statement is also valid for any fixed cutoff of the stated quality, choosing $\eta$ after the cutoff. No cutoff depends on the observed prime data.

There is a finite partition $\eta=u_0<\cdots<u_h=\zeta$, independent of $N$, such that for
\[
 A_j(r)=\sum_{d\mid r}\lambda(d)
               [\Phi(t(d))-\Phi(t(d)+u_j)]
\]
the following implication holds for every sufficiently large even **miss**:
\[
 \boxed{\displaystyle
 \sum_{j=0}^{h-1}
 \sum_{\substack{x^{u_j}\le p<x^{u_{j+1}}\\p\ {\rm prime}}}
 \sum_{\substack{x/2<pr\le x,\ r\ {\rm squarefree}\\ P^-(r)\ge x^{u_{j+1}}}}
             A_j(r)\, w_{pr} \ \ge\ .001\,\Pi .}                        \tag{2}
\]
Each $A_j$ is bounded by a constant depending on $\eta$, and has no dependence on $p$. Thus a single signed upper bound $.0009\,\Pi$ on the displayed sum would suffice. Even a separate $o(x/\log x)$ estimate in each of the finitely many fixed bands is sufficient. Compared with [the general bound (3)](../scout/ford-window.md), only prime left variables are used, every right factor is rough on a fixed power scale, both sides have bounded coefficients and the requested accuracy is at the natural scale $x/\log x$. This statement does not supply the upper estimate.

## 2. A uniform small-factor estimate

Let $y=\exp(L^{1/10})$ and recall $S=S(N)$ in the original note. We prove
\[
 \sum_{\substack{x/2<n\le x\\P^-(n)<x^\eta}}
              (a_n+b_n)|H_\Phi(n)|\ll_\Phi\eta\,x/L                  \tag{3}
\]
for each sufficiently small fixed $\eta>0$ and all sufficiently large $N$. Both the sign cancellation before taking the absolute value and the product over **distinct** primes below are essential.

By Fourier inversion with $\widehat\Phi(\xi)=\int\Phi(t)e^{-i\xi t}dt$, at each $\xi$ the small-prime divisor sum is exactly
$\prod_{\ell\mid n,\ \ell<z}(1-e^{i\xi t(\ell)})$. The large-prime sum is bounded absolutely by $2^6$, since $n\le x$ and $\zeta>1/7$. It suffices to majorize the corresponding absolute product at each frequency by an estimate polynomial in $R=1+|\xi|$ and then integrate against $|\widehat\Phi|$.

Set $V=x^{1/100}$, $U=x^{1/(100R)}$. For $U\ge2$, each prime $\ell\le U$ dividing $n$ costs at most $r_\ell=R\log\ell/L\le .01$. Primes above $V$ cost a total factor at most $2^{100}$. For the distinct prime divisors in $(U,V]$, let their count be $m$. Split them greedily into at most four batches of product $\le x^{.30}$. Each closed batch except the last has product above $x^{.29}$, so four closed batches with another prime left are impossible. One batch has at least $m/4$ primes. Summing over its subsets gives
\[
  2^m\le
  \sum_{\substack{d\mid n,\ d\le x^{.30},\ d\ {\rm squarefree}\\
                   U<\ell\le V\ (\ell\mid d)}}
                            15^{\omega(d)}.                            \tag{4}
\]
The empty case is included. We may use this enlarged set of primes whether or not they enter $\lambda$.

Here is the needed sieve for each selected $d$. Let $e=d$ or $e=pd$ with $p\le U$ prime. Put $\kappa_e=e/\varphi(e)$. Uniformly,
\[
 \sum_{\substack{x/2<n\le x\\e\mid n}}(a_n+b_n)
       \prod_{\substack{\ell\mid n,\ \ell\le U\\\ell\nmid e}} r_\ell
       \ll\frac{x}{e\log U}\kappa_e^2.                               \tag{5}
\]
To verify it, for the prime weight sift $N-n$ at primes up to $V$ and charge $O(L)/S$. For the model sift $N-n$ at primes below $y$ and charge $C_y/S\ll\log(y)/S$. Denote the corresponding sieve endpoint by $V_1$ in either case. For $n=ej$ independently impose $n\not\equiv0\bmod\ell$ with probability $1-r_\ell$ for each $\ell\le U$ coprime to $e$. The expected survival factor is the displayed product. At any prime dividing $e$, discard all the sieve constraints. At every other prime the number $\rho_\ell$ of forbidden residues of $j$ is at most two. When both constraints occur they coincide exactly if $\ell\mid N$. Since $N$ is even there is no full obstruction at 2.

For a fixed realization, the Selberg upper square of level $x^{.07}$ gives an upper bound
\[
  \ll (x/e)\prod_{\ell}(1-\rho_\ell/\ell)+O(x^{.42}).
\]
Indeed the CRT remainder is bounded as in [the direct sieve §2](c3-direct.md), by the sixth power of the level. The expected logarithm under the Euler-product distribution for its diagonal mass is at most $2\sum_{\ell\le V}\log\ell/\ell\le .021L$ for large $x$, so keeping divisors up to the indicated level retains a fixed positive proportion. This argument is uniform in the choice of the random constraints.

Compare the expected product with $\prod_{\ell\le U}(1-1/\ell)\prod_{\ell<V_1}(1-1/\ell)$ (inclusion of the upper endpoint changes only an absolute constant). At $\ell\mid e$ the loss is at most $(1-1/\ell)^{-2}$. At other primes the common residue costs at most one extra factor $(1-1/\ell)^{-1}$ when $\ell\mid N$. For distinct residues the expected factor is $1-2/\ell+r_\ell/\ell$, and for the random constraint alone it is $1-1/\ell+r_\ell/\ell$. The extra cost from random omission is bounded by $\exp(O(\sum_{\ell\le U}r_\ell/\ell))\ll1$. As $N/\varphi(N)\ll S$, Mertens gives an expected product $\ll S\kappa_e^2/(\log U\log V_1)$. The rounding term after weighting is negligible because $e\le x^{.31}$. The two costs of the initial weights are absorbed, proving (5).

If $\eta\le1/(100R)$, sum over one prime $p<x^\eta$ forced to divide $n$. In (5) take $e=pd$, putting back the factor $r_p$ outside. This costs in addition
\[
       \ll\sum_{p<x^\eta}r_p/p\ll R\eta ,
\]
using $\kappa_{pd}\le2\kappa_d$. If $\eta>1/(100R)$ use $e=d$ and drop the least-factor constraint at relative cost $1\le100R\eta$. In both cases (4) costs
\[
 \sum_d 15^{\omega(d)}\kappa_d^2/d
 \le\prod_{U<\ell\le V}\left(1+15(1-1/\ell)^{-2}/\ell\right)
 \ll R^{15},
\]
by Mertens, since $\log V/\log U=R$. The frequency-wise bound is therefore $O(\eta R^{17}x/L)$. If $U<2$ then $R\gg L$, and the crude estimate $O(L\sum_{n\le x}\tau(n))\ll xL^2$ is within this bound eventually at each fixed $\eta$. Smooth compact support completes the integration and proves (3).

## 3. From the signed window to finitely many prime bands

The divisor estimate [window (4)](../scout/ford-window.md) gives $\sum w_n H_\Phi(n)=o_\varepsilon(\Pi)$ since the coefficients are bounded by one and supported below $D=x^{1/2-\varepsilon}$. When $P^-(n)\ge z$ every nonzero divisor term has $d=d_+\le Y$, so the entire rough-composite contribution and the prime value 1 are unchanged. Apply the proof of [window (2)](../scout/ford-window.md) verbatim on that part. First choose $\varepsilon$ so the thin-layer loss is below $.00001\,\Pi$. Use (3) to make the small-factor loss below another $.00001\,\Pi$ by fixing $\eta$. On the remaining support, nonsquarefree inputs are $O(x^{1-\eta})$ in count and each term costs $O_\eta(L)$ since the number of prime factors is bounded. The unused margin absorbs all vanishing errors and yields (1).

On the retained squarefree support, let $p=P^-(n)$ and $n=pr$. Pair $d\mid r$ and $pd$ to obtain the exact weight
\[
             H_\Phi(pr)=\sum_{d\mid r}\lambda(d)
                     [\Phi(t(d))-\Phi(t(d)+t(p))].
\]
Use a fixed partition of mesh $\Delta$. Replacing $t(p)$ by its left endpoint costs $O_{\eta,\Phi}(\Delta)$ pointwise. The retained mass is $O_\eta(\Pi)$ by sifting $n$ at $x^{\min(\eta/2,.01)}$ together with the same two choices for $N-n$ in (5), setting all random omission probabilities to zero. The error from discarding a second prime $p'$ in the very same band is also $O_\eta(\Delta)\Pi+o_{\eta,\Delta}(\Pi)$. To see this for at least three factors, fix all but a remaining prime other than $p,p'$. The two-root estimate in [the signed-window thin-layer proof](../scout/ford-window.md) applies with $.15$ replaced by any sufficiently small constant below $\eta$, taking a sufficiently short sieve level for the last variable. For the model use the same progression sieve with $y$ subpower. The resulting harmonic sum over the fixed primes has size $O_\eta(\Delta)+o_{\eta,\Delta}(1)$ by summing $p'$ in the band of $p$, then using Mertens on the remaining bounded number of factors. Two factors alone cannot both be below $z$. Choose $\Delta$ small enough for total cost below $.00002\Pi$, giving (2).

The right variable in (2) has size at least $x^{1-\zeta}/2$. The coefficient depends on its actual divisors. A result with an unrestricted free progression variable, or an average over $N$, cannot simply be inserted here. The required signed cancellation is not a consequence of the upper sieve used to prove (3).
