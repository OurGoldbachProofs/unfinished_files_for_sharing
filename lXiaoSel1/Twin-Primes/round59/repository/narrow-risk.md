# R59 · Optimal prediction from the exterior in a narrow fixed-ratio gap

**Scope.** A local paper deduction using [R58b §2](../../round58/repository/opposite-counts.md), including its proof-level changes to [Hughes v1](https://arxiv.org/html/2612.15815v1). The ordinary marginal calculations below use only classical prime estimates. This is not a deduction from the printed Hughes theorem alone. No formalization or external verification is claimed.

## 1. Risk and result

Fix \(0<\alpha<1/3,\ \beta,\tau\ge0\) and a nonzero integer h. Choose \(p\) uniformly among primes in \((X,X+H]\) satisfying \(p\equiv a\pmod m\), with \(m\le L^\tau,\ (a,m)=1,\ XL^{-\beta}\le H\le X,\ L=\log X\). Put \(U=\exp(L^\alpha),\ Z=U^\rho\), where \(\rho=1+\varepsilon>1\) is fixed as \(X\) tends to infinity. Hide all prime factors of \(p-h\) in \((U,Z]\). The visible record, with full multiplicities, is equivalent to their complementary product c. The hidden count K includes multiplicities. Predicting \(\lambda(p-h)\) from c is equivalent to predicting K modulo two, since \(\lambda(p-h)=\lambda(c)(-1)^K\).

Write \(P_i(c)=\Pr\{c\text{ is the record},\ K\equiv i\ (2)\}\). Then the optimal error probability (even allowing randomized predictors) is
\[
                    R_X=\sum_c\min(P_0(c),P_1(c)).
\]
There is a fixed \(\varepsilon_0>0\), depending only on the fixed parameters above, such that for each \(0<\varepsilon<\varepsilon_0\), uniformly over the allowed intervals and progressions,
\[
 \lim_X R_X=R(\varepsilon):=
 \rho^{-1}\int_{\mathbb R}
 \min\left\{\sum_{\substack{k\ge1\\ k\ {\rm even}}}\frac{f^{*k}(x)}{k!},
            \sum_{\substack{k\ge1\\ k\ {\rm odd}}}\frac{f^{*k}(x)}{k!}\right\}\,dx,
 \qquad f(u)=\frac{1_{(1,\rho]}(u)}{u}.                              \tag{1}
\]
The count-zero atom contributes no error. In particular, with \(z=\log(1/\varepsilon)\),
\[
          -\varepsilon\log R(\varepsilon)
                   =2z+\log z+\log 4-1+o(1)\qquad(\varepsilon\downarrow0).
                                                                         \tag{2}
\]
The limits are **ordered**; this gives no moving-\(\varepsilon\) statement. The count of hidden factors at the ambiguity threshold grows like \(1/\varepsilon\). The formulas concern all exterior records in aggregate, not a specified record, and do not force twin primes.

## 2. Common discrete row weights

Choose the parameters \(\vartheta,j,r\) of R58b §2 with \(j/r>1/2\), possible by \(\alpha<1/3\). Choose \(1/2<\gamma<j/r\). Use the fixed precision \(A=100(\tau+\beta+10)\) and \(E_*\) there. Take \(k_0\ge2\) so large that for all \(k\ge k_0\), \(s=\lceil\gamma k\rceil<k,\ jk-rs>2E_*\), and the other fixed lower bounds on k in that proof hold. Take \(\varepsilon_0<\min(1,1/k_0)\) with \((1+\varepsilon_0)(1-\gamma)<\gamma\). Then **any** k disjoint fixed intervals strictly inside \((1,\rho)\), \(k\ge k_0\), meet R58b (2)–(3), using any s of them as anchors: \(s>(k-s)\rho\). The comparison is applied separately with fixed k and intervals. The exponent defining \(w=L^{B_2}\) may be chosen sufficiently large in common for any finite family, as in the Type I/model cutoff of R58b.

Let \(\mathcal I=(I_1,\ldots,I_k)\) be such intervals with positive lengths, \(f_i=1_{I_i}f,\ F_{\mathcal I}=f_1*\cdots*f_k\). Denote by \(p_{\mathcal I}(c)\) the true probability mass at c when the hidden part consists of exactly one prime from each \(U^{I_i}\) and nothing else. Set
\[
 x_c=\log_U(X/c),\quad g=(a-h,m),\quad m'=m/g,\quad G(n)=n/\varphi(n).
\]
On records with no hidden prime divisor, \((c,m)=g,\ (c,h)=1,\ c+h\) odd, set
\[
 W_X(c)=\frac{gG(m')}{c\log U}
 \prod_{\substack{l\le w\\l\nmid m\\l\ {\rm prime}}}
 \frac{1-\nu_l(c)/(l-1)}{1-1/l},\qquad
 \nu_l(c)=\#\{u\in(\mathbb Z/l)^\times:cu+h\equiv0\pmod l\}.
\]
Set it to zero elsewhere. The important point is that \(W_X(c)\) depends on **neither the count nor the slots**. We claim
\[
             \sum_c|p_{\mathcal I}(c)-W_X(c)F_{\mathcal I}(x_c)|=o(1).
                                                                         \tag{3}
\]
The product in \(W_X\) is at most \(O(\log w)\). On any fixed bounded range of \(x_c\), summing over multiples of g gives \(\sum W_X(c)\ll (1+\log L)^2\).

First replace the prime test by \(\Lambda_w(cd+h)\), with normalization \(\varphi(m)/H\), d the product of the k hidden primes. The total absolute error over c is \(o(1)\) by R58b (4), exactly the argument of its (7): take the absolute phase on c, use characters on d modulo \(m'\), a multiplicative twist for the product cutoff, and charge prime powers using uniqueness of d. The argument works on any c subset with the displayed conditions; there are no other true or model contributions for large X. Prime sampling uses the prime number theorem in the given progression, uniformly in H.

Now freeze the product \(d'\) of the first \(k-1\) primes. At the last prime \(l'\) the required progression is a single unit class modulo \(m'\). Primes dividing m contribute the full \(G(m)\); the other local exclusions have exactly the displayed \(\nu_l(c)\), since \(d'\) is a unit at all \(l\le w\). With \(\mathcal J=(X-h,X+H-h]\), changing variables to \(t=cd'l'\) in the last-prime integral gives the following contribution, after normalization:
\[
       \frac{W_X(c)}{H d'}\int_{\mathcal J}
                     f_k(\log_U(t/c)-\log_U d')\,dt .
\]
Indeed \(\varphi(m)G(m)/\varphi(m')=gG(m')\). Uniformity even for a sliver of the last slot follows from the maximal Bombieri–Vinogradov estimate exactly as in R58b §4. In detail, for relevant tuples \(Y=X/(cd')\) has \(\log Y\asymp\log U\); the excluded-unit Bonferroni moduli \(m'd''\) are distinct and at most \(\exp(O((\log L)^2))\). For any fixed B one gets unnormalized absolute error \(O_B(YL^{-B})\) using maximal endpoints and residues, with adjacent Bonferroni orders \(C_B\log L+O(1)\). The product \(cd'\) determines its split, since c has no hidden factors, so summing \(X/(cd')\) costs at most \(O(XL)\); this error is negligible after normalization.

Finally, summing with \(1/d'\) replaces each of the first \(k-1\) prime distributions by \(f_i(u)\,du\), to arbitrary log-power precision by Mertens with the prime number theorem remainder and partial summation. This works with other variables fixed, since the shifted last-slot kernel has bounded variation. The resulting convolution is Lipschitz by bounded variation of one factor and boundedness of another, \(k\ge2\). Thus replacing \(\log_U(t/c)\) by \(x_c\) costs \(O_{\mathcal I}(1/\log U)\) against \(W_X\); both arguments have bounded support in \(x_c\). This proves (3).

## 3. Identifying the optimal risk, not just a particular prediction rule

For every fixed family \(\mathcal I\) as in §2 the ordinary weak limit is
\[
                 \sum_c p_{\mathcal I}(c)\,\delta_{x_c}
                  \ \Longrightarrow\ \rho^{-1}F_{\mathcal I}(x)\,dx.     \tag{4}
\]
To check it without any new analytic input, take arbitrary fixed subintervals of \((1,\rho]\) forming a finite partition. The distinct prime counts in them converge jointly to independent Poisson variables with means \(\int_I du/u\). Indeed for any fixed mixed factorial moment, the specified distinct hidden primes have product \(d\le Z^{O(1)}=X^{o(1)}\) coprime to mh. The simultaneous conditions give a single unit class modulo md. Maximal Bombieri–Vinogradov, with at most a fixed factorial multiplicity at each modulus, gives after normalization the product sums with weights \(\prod_{l\mid d}1/(l-1)\); by Mertens these converge to the claimed mixed factorial moments. These determine the Poisson law, and the count of repeated prime divisors in the hidden band is negligible even by direct integer counting. Refining the fixed partition approximates every continuous test of the sum of the selected exponents, since \(x_c\) differs from their sum by \(O_h(1/\log U)\). Exactly one occurrence in each designated interval and no other occurrences costs the common factor \(e^{-\int_1^\rho du/u}=1/\rho\), proving (4). This holds along any allowed sequence of intervals and progressions.

Counts \(k<k_0\) never contribute to the error for sufficiently large X. Their possible \(x_c\)'s lie in \([k,k\rho]\) up to \(O_h(1/\log U)\), separated by a fixed gap from all other counts. Fix a large integer M and provisionally keep only \(k_0\le k\le M\). Subdivide a closed interior subinterval of \((1,\rho)\) into finitely many disjoint half-open cells, discarding the end strips. Keep only configurations with all points in distinct cells and none in discarded strips. For each subset of k cells take **one** ordering of those cells. Write \(F_0,F_1\) for the sums of \(F_{\mathcal I}\) over the retained even and odd families respectively, and \(P_i^r(c)\) for their true masses. By (3), the two masses differ in summed absolute norm from \(W_X(c)F_i(x_c)\) by \(o(1)\). Define
\[
       b(x)=\frac{\min(F_0(x),F_1(x))}{F_0(x)+F_1(x)}
\]
with value zero at a zero denominator. Then
\[
 \sum_c\min(P_0^r(c),P_1^r(c))
     =\sum_c b(x_c)(P_0^r(c)+P_1^r(c))+o(1)
     \ \longrightarrow\ \rho^{-1}\int\min(F_0,F_1)\,dx .             \tag{5}
\]
Indeed the equality is exact on the common model weights, and discontinuities of the bounded function b lie where the limiting measure in (4), summed over the families, gives zero mass. This avoids any uniform lower bound for a density at its endpoints or any claim of TV convergence from a discrete variable to a continuous one.

The risk changes by at most the mass dropped. The large-count tail is \(O_\rho(1/M)\) in the limit by the first moment. The discarded end strips cost at most their harmonic mass; cell collisions cost at most \(\frac12\sum_I(\int_Idu/u)^2\) by the second factorial moments. Both vanish on refining and extending the partition. For the limit densities the same estimates apply by the Poisson law; summing all unordered assignments of k distinct cells tends in \(L^1\) to \(f^{*k}/k!\), since the k ordered coordinates give \(k!\) copies off collisions. This proves (1).

## 4. The small-gap exponent, including its constant term

Write \(a_k=f^{*k}/k!\) for \(k\ge1\). Its support is \([k,k\rho]\). Let \(N=\lceil2/\varepsilon\rceil\). The mass of \(k\ge N\) is at most
\[
 \sum_{k\ge N}\frac{(\log\rho)^k}{k!}
     \le 2(e\varepsilon/N)^N.
\]
Below N, overlapping supports with distinct counts can only be adjacent, since \(k\varepsilon<2\). For \(k,k+1\) put \(w=k\varepsilon-1\); only \(0<w<1\) matters. Their overlap is \([k+1,k+1+w]\). On its left half integrate the \(k+1\) density, on its right half the k density. Since \(1/u\le1\), the former is bounded by the volume for the sum of \(k+1\) excesses over 1 to be \(\le w/2\), divided by \((k+1)!\); the latter uses k deficits below \(\rho\). Thus the integrated minimum is at most
\[
       \frac{(w/2)^k}{(k!)^2}+\frac{(w/2)^{k+1}}{((k+1)!)^2}
                 \le 2(e^2w/(2k^2))^k .
\]
For every such k,
\[
\begin{split}
 \varepsilon k\log\!\frac{2k^2}{e^2w}
 &= (1+w)\big(2z+2\log(1+w)+\log(2/w)-2\big)\\
 &\ge 2z+\log 2-2+2zw+\log(1/w)
 \ \ge\ 2z+\log z+\log4-1 .
\end{split}
\]
Here \(2(1+w)\log(1+w)\ge2w\), and \(2zw+\log(1/w)\) is minimized at \(1/(2z)\). Summing \(O(1/\varepsilon)\) bounds and including the tail yields the lower bound in (2) up to \(o(1)\).

For the reverse, choose \(k=\lceil(1+1/(2z))/\varepsilon\rceil\); then \(w=1/(2z)+O(\varepsilon)\). Restrict x to the interval about \(k+1+w/2\) of radius \(w/(4k)\). For \(r=k,k+1\), the corresponding deficit or excess t has
\[
            (w/2)(1-1/(2k))\le t\le(w/2)(1+1/(2k)).
\]
The unrestricted nonnegative simplex of r coordinates summing to t has density \(t^{r-1}/(r-1)!\) in the sum variable. The fraction lost to a coordinate exceeding \(\varepsilon\) is at most \(r(1-\varepsilon/t)_+^{r-1}=o(1)\), since \((r-1)\varepsilon/t=(4+o(1))z\). The product density is at least \(\rho^{-r}\) on what remains. Consequently on this whole interval,
\[
                a_r(x)\gg\frac{(w/2)^{r-1}}{r!(r-1)!}
                      \quad (r=k,k+1)
\]
with absolute constants. Integrating the smaller bound over length \(w/(2k)\) in (1) gives a lower bound of \((w/2)^k/(k!)^2\) times at least a fixed constant times \(w/k^2\). Stirling's formula and the chosen w then give
\[
 -\varepsilon\log R(\varepsilon)
    \le (1+w)(2z+2\log(1+w)+\log(2/w)-2)+o(1)
    =2z+\log z+\log4-1+o(1),
\]
as required. This last calculation concerns the normalized optimum, not the success of the simpler rule based only on whether any middle prime occurs.
