# A sparse positive comparison on the actual quotient rows

**Local calculation for B36–37.** We remove the centered error on certain individual quotients, not the variance of the remaining rows. The auxiliary positive weight is supported on integers with a growing number of prime factors. Its unweighted support has power-small density, but omitting its contribution gives an error too large by a factor of order \(\log X\) on the squared scale.

## 1. Fixed boxes and a positive table

Use exactly the two boxes of [B37](../batch37/README.zh.md), **one at a time**, on the \(+2\) sample at \(V=75\). Let \(L=\log X,\ H=\mathfrak S_2 X/L^2\), where \(\mathfrak S_2=2\prod_{\ell>2\ {\rm prime}}(1-(\ell-1)^{-2})\). Exponents are to base X, intervals left open, right closed. For every positive integer s coprime to 6 we take pairs of prime labels \((p,r)\) with \(X<pq=rs-2\le2X,\ q\in\mathbb Z\). The two cases are
\[
\begin{array}{c|c|c|c|c|c}
 &\log_X p&\log_X r&\text{range containing }q
   &D_0&D\\\hline
 I & (.15,.16]&(.015,.02] &(X^{.84},2X^{.85}] &X^{.23}&X^{.329}\\
 II& (.38,.40]&(.06,.10] &(X^{.60},2X^{.62}] &X^{.02}&X^{.049}.
\end{array}
\]
There is no primality condition on s. Use the weights
\(\omega_{pr}=(2\log_{2X+2} r)\inf_{X\le y\le 2X} w(\log_y p)\)
of [B36](../batch36/coupled.md) with \(w(t)=4t(1-t)-1_{1/7<t\le 2/7}\min(4t^2,.26)\).
For a real function F write
\[
  \|F\|_s^2=\mathcal G(F,F)=\sum_{(s,6)=1}s
        \left(\sum_{(p,r)\ {\rm at}\ s}\omega_{pr}F(q)\right)^2 .
\]
This is a seminorm of F, and a norm of the weighted row sums. Let \(\mathcal C(F,G)\) be the corresponding ordered bilinear form restricted to \(p\ne p'\), \(s(r-r')^2>X\); the remaining label inequalities are automatic. The positive term \(\mathcal M_X\) is the exact main term [B37 (3)](../batch37/window.md), not just its order \(X^2/L^3\). Write \(P(v)=1_{\mathbb P}(v)\) and
\[
 R(v)=\frac{1}{\log v}\sum_{d\le\lfloor L\rfloor}
       \frac{\mu(d)}{\phi(d)}\sum_{j\mid(d,v)}j\mu(d/j).
\]

Set \(z=L^{3/4},\ W=\prod_{\ell\le z\ {\rm prime}}\ell\).
Choose the marks among the primes \(\mathcal P=(L^{12},L^{13}]\cap\mathbb P\);
\(k=\lfloor10^{-4}L/\log L\rfloor\). Let \(\mathcal A\) be the set of products of k **distinct** marks, without ordering, and \(c=\sum_{a\in\mathcal A}1/a\). Define
\[
 U_0(v)=\frac{W}{\phi(W)\log v}\,1_{(v,W)=1},\qquad
 U(v)=U_0(v)\frac{\#\{a\in\mathcal A:a\mid v\}}{c},\qquad
 A_D(v)=\sum_{\substack{d\mid v\\d\le D}}\mu(d).
\]
In particular \(U\ge0\), while \(A_D\) is signed. The result is
\[
 \begin{split}
 \|U-R\|_s^2&\ll_\epsilon X^2 L^{-9/2+\epsilon}=o(H^2)
       \quad(0<\epsilon<1/2),\\
 \|A_D\|_s^2&\ll_B X^2L^{-B}\quad(B>0), \\
 \boxed{\ \mathcal C(P-R,P-R)
    =\mathcal C(P-A_D-U,P-A_D-U)+o(H^2)\ }.                     \tag{1}
 \end{split}
\]
We prove the norm comparison without any new distribution estimate for actual primes q. The last assertion about **squares**, without a bound on the unknown variance, needs a separate mixed estimate in §4. The first two lines alone give a comparison of norms to \(o(H)\), not automatically of their squares to \(o(H^2)\).

## 2. Sufficiently many marks, with a small overlap cost

Let \(S=\sum_{\ell\in\mathcal P}1/\ell\sim\log(13/12)\) by Mertens. Give each mark probability \(1/(\ell S)\). The probability of a collision in k independent draws is \(O(k^2\sum_{\ell\in\mathcal P}\ell^{-2})=O(L^{-10})\). Thus
\[
 c=(1+O(L^{-10}))\, S^k/k!=X^{-.0001+o(1)},\qquad
 \max_{a\in\mathcal A}a\le X^{.0013}.                            \tag{2}
\]
Here the exponent of c follows from \(\log k!=k\log k+O(k)\). For any \(Y>0\) the count of integers \(v\le Y\) with \(U(v)>0\) is at most \(cY\), by summing \(Y/a\). On our q ranges every a is smaller than q, so \(U(q)>0\) forces \(\Omega(q)\ge k+1\). It need not force more than k **distinct** prime divisors.

Under the probability \(\Pr(a)=1/(ac)\) on \(\mathcal A\), the product a is distributed as the unordered draws above conditioned on no collision. For a squarefree product f of j eligible marks,
\[
            \Pr(f\mid a)\le 2(k/S)^j/f ,
\]
by assigning j draw positions and using the collision bound. Take independent \(a,b\) of this law and write \(g=(a,b)\). For nonzero \(\Delta=r-r'\) set
\(\Pi(\Delta)=\mathbb E[g\,1_{g\mid\Delta}]\). Uniformly for our labels,
\[
 \begin{split}
 |\Pi(\Delta)-1|
 &\le \Pr(g>1)+
     \sum_{\substack{f\mid\Delta\\f>1}}\phi(f)\Pr(f\mid a)^2
 \ll L^{-9}.                                                     \tag{3}
 \end{split}
\]
Indeed \(\Pr(g>1)\ll k^2\sum_{\ell\in\mathcal P}\ell^{-2}\ll L^{-10}\).
For \(g\mid\Delta\) expand \(g-1=\sum_{f\mid g,f>1}\phi(f)\); the resulting sum is at most
\(4\{\prod_{\ell\in\mathcal P,\ \ell\mid\Delta}(1+(k/S)^2/\ell)-1\}\).
There are \(O(L)\) such prime divisors and all are \(>L^{12}\). This is where separation from the diagonal matters.

## 3. The norm at a common s

All weights \(U_0,R,P\) are bounded; \(U\ll X^{.0001+o(1)}\) by (2) and the divisor bound. In either box we may switch between \(\mathcal C\) and \(\mathcal G\) at a cost \(O(X^{2-.0075+.0002+o(1)})\), by the row counts in [B37 §3](../batch37/window.md) and [its supplement §4](../batch37/collision.md). This holds also with one or two occurrences of \(A_D\), bounded by \(X^{o(1)}\).

On a fixed pair of rows in the star, use the real s-interval J in B37 (3). Integrality fixes one class modulo \(pp'\). Every mark and every prime of W is smaller than every label for all sufficiently large X. The two exclusions at the primes of W and \((s,6)=1\), together with the two factors \(W/\phi(W)\), contribute
\[
       K_W=\frac32\,1_{3\mid\Delta}
            \prod_{3<\ell\le z\ {\rm prime}}
            \left(1+\frac{\ell1_{\ell\mid\Delta}-1}{(\ell-1)^2}\right)
                 \ll \log L.                                     \tag{4}
\]
At 2 only odd s remain. At 3 the two tests and the exclusion of zero leave one residue precisely when \(3\mid\Delta\); the combined normalization is \(3^2/6\). The bound follows from Mertens. Given \(a,b\in\mathcal A\), \(a\mid q,\ b\mid q'\) cost
\[
                    \frac{(a,b)1_{(a,b)\mid\Delta}}{ab}.
\]
At each shared mark the two prescribed roots \(2/r\) and \(2/r'\) must agree; that costs one reciprocal rather than two. For a single mark product a on one side the cost is \(1/a\). All these are exact complete-period proportions on the progression modulo \(pp'\).

Expand \(\mathcal C(U-U_0,U-U_0)\) accordingly. Relative to the nonnegative base integral
\[
       \frac{\omega_{pr}\omega_{p'r'}}{pp'}\int_J
                  \frac{s\,ds}{\log q\,\log q'},
\]
the density factor is \(K_W(\Pi(\Delta)-1)\). By B37 §3 the sum of the base integrals is \(O(X^2/L^3)\). The CRT endpoint costs are power-small: on \(r,r'\asymp R_0\) and \(p,p'\ll X^{.40}\) each selected class costs at most \(O(X/R_0)\) by partial summation. There are at most W choices before imposing the marks; \(W=X^{o(1)}\), and \(\#\mathcal A/c\le\max a\). Hence over all labels, products and dyads the error is
\[
            \ll X^{1+.80+.10+2(.0013)+o(1)} .
\]
Using (3)–(4) and restoration,
\[
                    \|U-U_0\|_s^2\ll X^2 L^{-12}\log L .           \tag{5}
\]
The density \(1/c\) does not get charged a second time in the endpoint count.

To compare \(U_0\) to R, expand
\[
    \frac W{\phi(W)}1_{(v,W)=1}
     =\sum_{d\mid W}\frac{\mu(d)c_d(v)}{\phi(d)},\qquad
    c_d(v)=\sum_{j\mid(d,v)}j\mu(d/j).
\]
After subtraction, each remaining squarefree denominator has part f coprime to 6 with \(f>z\). Indeed \(6z\le\lfloor L\rfloor\) eventually, so every \(f\le z\) and its multiples by factors of 6 occur on both sides. In a product on two rows the f-parts must agree for a nonzero complete mean. Endpoint costs remain \(X^{1.90+o(1)}\), since denominators are at most \(\max(W,L)=X^{o(1)}\) with subpower coefficients and number of terms. The parts dividing 6 only give bounded coefficients depending on \(f,X,r,r'\bmod3\) (the f and X dependence is through truncation). For the remaining factor
\[
 h_f(\Delta)=\prod_{\ell\mid f}\frac{\ell1_{\ell\mid\Delta}-1}{(\ell-1)^2},
\]
apply [B37 §4](../batch37/window.md): above \(L^{12}\) the absolute sum gives
\(O_\epsilon((X^2/L)(L^{12})^{-1+\epsilon})\).
On \(z<f\le L^{12}\), first fix s and r in the integral and average the prime \(r'\) over units modulo \(3f\). Siegel–Walfisz gives arbitrary log saving in the error as there, and the conditional mean of \(h_f\) is \(\phi(f)^{-3}\). Thus the cost is
\[
    \ll_\epsilon (X^2/L^3)\,z^{-2+\epsilon}
                  \ll_\epsilon X^2 L^{-9/2+\epsilon}.
\]
Together with (5) this proves the first bound of (1). No prime-distribution theorem with modulus W is being applied in this norm computation.

For \(A_D\), repeat the two-variable convolution of B37 §3 without either \(\log(q/d)/\log q\) weight. The CRT endpoint exponent stays 1.998. After the same truncation of the auxiliary convolution, both inner sums are now \(\sum_{n\le Y}\mu(n)/n\), with \(Y\ge X^{.13}\) in I and \(Y\ge X^{.01}\) in II. Both have arbitrary fixed log saving by the Möbius prime number theorem. Discarded indices still have power-small cost. This proves the second bound in (1).

## 4. Returning to the actual prime and to the square

The factor \(1/c=X^{.0001+o(1)}\) is not a log-power loss. We never put U directly into the Bombieri–Vinogradov summation. Instead, for \(U_0\) use
\(1_{(v,W)=1}=\sum_{d\mid W,\ d\mid v}\mu(d)\).
Every d is squarefree and \(d\le W=X^{o(1)}<D_0\). The coefficients apart from \(W/\phi(W)\ll\log L\) are bounded. The division by \(\log q'\) is included by partial summation. Thus the mixed distribution calculation in B37 applies: in I the moduli are \(O(X^{.18+o(1)})\); in II use [the split and collision estimate](../batch37/collision.md) with the d-set restricted to divisors of W. In both cases the summed error is \(O_B(X^2L^{-B})\). There is no multiplication by the number of divisors of W: the BV and large-conductor bounds already sum over d, and the absolute counting estimates in the latter only decrease on restricting d.

Relative to the base integral, the resulting mixed local factor is
\[
       A_0 \prod_{\ell\le z}\frac{1-g_\ell}{1-1/\ell}
          =\frac{rp'}{(r-1)(p'-1)}K_W,
\]
where \(A_0,g_\ell\) are the factors in B37 (3). The ratio in front of \(K_W\) is \(1+O(X^{-.015})\). The complete density for the \(U_0,U_0\) calculation is just \(K_W\). To replace \(K_W\) by the full local factor of B37 (3), use B37 (9). Besides its power-small correction from the four labels, only f with a prime factor exceeding z are missing. The same middle and large tail estimates as in §3 apply, with the same \(O_\epsilon(X^2L^{-9/2+\epsilon})\) total error. This proves
\[
     \mathcal C(P,U_0)=\mathcal M_X+o(H^2),\qquad
     \mathcal C(U_0,U_0)=\mathcal M_X+o(H^2).                         \tag{6}
\]
Now \(\|P\|_s\ll X\sqrt L\) by integer counting. Cauchy in the restored form gives
\[
  |\mathcal G(P,U-U_0)|\ll X^2 L^{-11/2}\sqrt{\log L}=o(H^2)
\]
by (5). The same estimate suffices against \(U_0\) by (6), and (5) controls the square term. Consequently (6) holds with U in place of \(U_0\), unconditionally. By the second bound in (1) we may also add \(A_D\) to U there. Expand the square and use B37 (8) for the two R terms to conclude (1).

## 5. Exact zeros, and why rarity is not a bound

Put \(F=P-A_D-U\). For all sufficiently large X, k is at least two. On any prime q in these ranges, \(A_D(q)=1,\ U(q)=0\), so \(F(q)=0\) exactly. If \(q=uv\) with primes \(u\le v\), the marked term is again zero. Both prime factors cannot be short: \(D^2=X^{.658}<X^{.84}<q\) in I, or \(D^2=X^{.098}<X^{.60}<q\) in II. Hence
\[
  F(uv)=
   \begin{cases}
     0,& u\le D,\\
    -1,& u>D .
   \end{cases}                                                    \tag{7}
\]
The second line includes squares. Outside the stated ranges, if \(u<v\le D<uv\), then \(A_D(uv)=-1\), not zero. The claim for semiprimes cannot be used without the length condition. A further exact zero is available for any composite q with \(1<q/P^+(q)\le D<P^+(q)\) and \(U(q)=0\): the short divisors then sum over all divisors of \(q/P^+(q)\), giving zero. No primality approximation is involved.

The new remainder can have positive values. On products of three distinct primes of exponents near .28 in I, with total exponent in \((.84,.85)\), every singleton but no pair lies below D; thus \(F=2\). These examples specify values of a function, not a claim that the indicated products occur at any specified s.

Here is a quantitative obstruction to a tempting further deletion, on the **same actual rows**. Let \(\mathcal B=\{v:U(v)>0\}\), \(Y=(P-A_D)1_{\mathcal B^c}\) and \(N=(U+A_D-P)1_{\mathcal B}\). Then \(F=Y-N\), with \(N\ge0\) eventually, since \(U(v)\ge1/(c\log v)\) on its support in our ranges whereas \(|A_D(v)|\le\tau(v)=X^{o(1)}\). We do not assume \(Y\ge0\). For fixed p there are at most \(2Xc/p\) marked q in the range. Each resulting \(pq+2\) admits \(O(1)\) eligible r, and Mertens gives \(\sum_p1/p\ll1\). There are therefore \(O(Xc)\) marked rows, and by Cauchy in each s and \(s\#\mathcal R_s\ll X\),
\[
        \|(P-A_D)1_{\mathcal B}\|_s^2
                  \ll X^{2+o(1)}c .
\]
Consequently \(Y=P+\text{error}\) and \(N=U+\text{error}\) in the restored norm with errors \(O_B(XL^{-B})\) for every fixed B. After restoring and removing the star as needed, we have
\[
 \mathcal C(N,N)=\mathcal M_X+o(H^2),\qquad
 \mathcal C(Y,N)=\mathcal M_X+o(H^2),\qquad
 \mathcal C(Y,Y)=\mathcal C(P,P)+o(H^2)\ge\mathcal M_X-o(H^2).
                                                                    \tag{8}
\]
The last lower bound is [B37 (2)](../batch37/window.md). The two supports are disjoint. Hence the star sum of the absolute values of the **new** products is at least
\[
      |\mathcal C(Y,Y)|+2|\mathcal C(Y,N)|+|\mathcal C(N,N)|
                     \ge 4\mathcal M_X-o(H^2).                       \tag{9}
\]
In particular neither omitting N nor taking separate absolute values handles even one box at scale \(H^2\). This concerns the artificially marked comparison U, not a sign obstruction asserted for every possible comparison. No upper bound at the required scale for the remaining signed square has been obtained. Bounds within a box do not automatically control interactions between boxes.

See [sparse_check.py](sparse_check.py) for finite arithmetic checks, not estimates of the missing limit.
