# R24b · Both parity statistics with a window on only one endpoint

**Paper deduction for review; depends on [R24a](shift-two-coefficient.md), including its proof-level extension of Hughes v1.** In this note \(m+\nu\) is not required to be prime: we compare the three **actual** possibilities on its fixed-power rough support. The other endpoint m has the off-window restriction of [R23](../../round23/correlation/outer-matching.md). No conclusion on two fixed-power rough endpoints is inferred.

## 1. Statement and interpretation

Let \(L=\log X,\ S=2\prod_{p>2}(1-1/(p-1)^2),\ H=SX/L^2,\ a_0=.265\). Fix either \(\nu=2\) or \(-2\); fix \(0<\alpha<\theta<\vartheta<1/2\) and \(0<\kappa<\min(\alpha,\vartheta,(1-2\vartheta)/3)\). Allow
\[
 L^\alpha\le Z=\log z<Y=\log y\le L^\theta,\qquad M=Y/Z\longrightarrow\infty.
\]
In \(X<m\le2X\), write \(W_j(m)=1\) if \(m=hb\), every prime in b is in \((z,y]\), \(P^-(h)>X^{a_0}\) and \(\Omega(h)=j\); otherwise set it to zero. This is unique and **allows** \(b=1\). Set \(Y_k(n)=1_{P^-(n)>X^{a_0},\,\Omega(n)=k}\). For each \(j,k\in\{1,2,3\}\) and \(\epsilon=0,1\), we obtain
\[
 \sum_m W_j(m)\lambda(m)^\epsilon Y_k(m+\nu)
 =1_{\epsilon=0}\,c_jc_k HM+
 O\left(H\left((1+\log M)^C+M L^{-\kappa/2}\right)\right),                 \tag{1}
\]
where \(\lambda(m)=(-1)^{\Omega(m)}\),
\[
 c_1=1,\quad c_2=\log(147/53),\qquad
 c_3=\int_1^{1/a_0-2}\frac{\log u}{1+u}\,du
\]
and C is fixed. Only the aggregate statistics (1) are claimed for \(k=2,3\); rowwise absolute errors or adversarial h-coefficients are **not** covered by the evaluation below.

Thus for any j, or their union, condition on the edges \(m,m+\nu\) with \(W_j(m)=1\) and \(P^-(m+\nu)>X^{a_0}\). In the limit:
* the three probabilities for the unsoftened endpoint are \(c_k/(1+c_2+c_3)\);
* in each of those classes the actual other sign is half positive and half negative;
* the mean of \(\lambda(m+\nu)\) tends to \((c_2-1-c_3)/(1+c_2+c_3)=-.03653523\ldots\);
* the proportion of equal signs tends to \(1/2\), and the fraction of odd endpoints, counting both members of an edge, tends to \(.50913380\ldots\).

These are the two [rough-neighbour observables](../../community/batch04/rough-neighbours.md) on a changed sample. The fixed gap, the entire large-factor multiset on the window side, and the full roughness condition on the opposite endpoint are respected in defining the data. **Only the fixed number j, not the exact h, is fixed when estimating (1)**. The unwindowed case \(b=1\), including every hit of the original population, can fit completely inside the error. In particular the limit \(.5091\ldots\) need not hold on that case.

## 2. Label one genuine prime

For \(k=1\) this is [R23](../../round23/correlation/outer-matching.md). For the rest put
\[
 P_2=X^{1/2}\exp(-L^{1-\kappa/2}),\qquad P_3=X^{.37}.
\]
Use a prime p in \(X^{a_0}<p\le P_k\), and the functions \(J_k,U_k\) of [R24a §2](shift-two-coefficient.md). In the test on \(n=m+\nu\) use \(\sum_{pv=n} J_k(v)\), summing only those p. On triples with no repeated prime, at most one prime exceeds \(P_3\), since \(2(.37)+a_0>1\). With three eligible labels each weight is \(1/3\); with two each is \(1/2\). This is exact. Repeats among primes exceeding \(X^{a_0}\) cost \(O(X^{1-a_0})\). On two-prime products at most one label can be eligible, and the missed smaller prime is in \((P_2,\sqrt{2X+2}]\). For fixed missed p, upper-sieve \(v\) prime and \(pv-\nu\) with no prime divisor below \(X^{.01}\) outside \((z,y]\). There are two distinct forbidden classes at odd primes outside the window, one within it and one at 2. The Selberg argument of [R23 §2](../../round23/correlation/outer-matching.md) at level \(X^{.1}\) on length \(\asymp X/p\) costs \(O(X M/(pL^2))\), since the allowed window removes only one root there. By Mertens the p-reciprocals in the missed band sum to \(O(L^{-\kappa/2})\). This accounts for the wider error in (1).

Truncate \(b\le B_*=\exp(Y(\log L)^2)\) as in R23 with an arbitrary inverse-log error. Each integer n permits at most three distinct labels and all weights are bounded. We can use \(1/j!\) times the ordered multiplicity on h throughout: away from repeats this is the same; all repeats together cost \(O(X^{1-a_0})\) in the actual m sum. In particular this replacement is made **before** applying any progression theorem.

## 3. True labeled products to a single rough quotient

For each k we may replace \(J_k\) by \(U_k\) in the aggregate sum with error \(O(H(1+\log M)^C)\).

Indeed use the four band starts of R23 with \(\theta<\vartheta\) and [R24a](shift-two-coefficient.md) at \(C_{\rm source}=1,D_*=80\), taking its fixed K. On the first heavy color choose the first K occupied retained bands, one prime from each in a. Writing \(m=at\), t carries the exact h, all h restrictions, the inverse multiplicities and the roughness exclusions; with a sign use \(\lambda(m)=(-1)^K\lambda(t)\). The cutoff on b can be dispensed with for this step and put back after replacement by the absolute tail estimate. Thus \(\gamma(t)\) is bounded, and \(\xi=1\) suffices. Multiples of window-prime squares are negligible even after expansion: \(O(X/z)\) such m with multiplicity at most \(\tau(m)\) per selection, so Cauchy and the divisor-square moment suffice. In \(pv-\nu=at\) take the centered first axis \(J_k(v)-U_k(v)\), and \(1_{\mathbb P}(p)\) on the labeled range as second axis. All dyads meeting the product cutoff have both axes above \(X^{1/6}\), with the first scale between \(X^{.48}\) and \(X^{.76}\). The Perron argument in R24a retains the exact dyad of m. The log-power number of dyads, and \(O((1+\log M)^K)\) band choices, are absorbed. No empty marked product is used.

On the light region, the true opposite endpoint is \(X^{a_0}\)-rough, so the two-root upper sieve gives \(O(X/L^2)\) per list as in R23. For the model fix p and upper-sieve v through \(Z_*=\exp(L^{1-\kappa})\), and \(pv-\nu\) through \(X^{.01}\) outside the bounded list of allowed bands and fragments. The same square argument on length \(X/p\gg X^{.5}\) gives \(O(X/(pL\log Z_*))\): the allowed bands have bounded total harmonic mass, and \(Z_*<X^{.01}\) eventually. Multiply by \(O(\log Z_*/L)\) from \(U_k\), then sum \(1/p\ll1\) in the fixed-power range. Summing the exceptional lists proves the asserted error. These absolute estimates do **not** assert cancellation on any of the individual light lists.

## 4. An ordinary level-one-half calculation for the proxy

Set \(T=X/b\), with \(b\le B_*\) fixed. Denote by \(A_j(h)\) the ordered weight specified in §2 for \(P^-(h)>X^{a_0}\), \(\Omega(h)=j\), and \(T<h\le2T\); write \(N_j(T)=\sum A_j\). Now \(\lambda(m)^\epsilon=(-1)^{j\epsilon}\lambda(b)^\epsilon\) is fixed. Replacing \(d_k(\log_X v)\) in \(U_k\) by \(d_k(1-\log_Xp)\) costs \(O(HM L^{-\kappa})\) in total: use its uniform Lipschitz bound, \(1/(LV)\ll L^{-\kappa}\), at most three labels, and \(O(XM/L)\) total possible m by R23. Here \(V=\prod_{\ell\le Z_*}(1-1/\ell)\).

Truncate the rough quotient sieve by ordinary inclusion-exclusion to depth \(J=\lceil C_0\log L\rceil\) with \(C_0\) large. Only squarefree \(d\mid\prod_{2<\ell\le Z_*,\,\ell\nmid b}\ell\) enter: h and b are odd, and primes dividing b cannot divide \(hb+\nu\). Then
\[
   h\equiv-\nu\bar b\pmod{pd},\qquad
   pd\le P_k Z_*^{J+1}\le\sqrt T\,\exp(-\tfrac12L^{1-\kappa/2})              \tag{2}
\]
eventually, including the first omitted depth. This follows since \(L^{1-\kappa}\log L+Y(\log L)^2=o(L^{1-\kappa/2})\). The modulus determines p and d uniquely. The absolute remainder for each b is bounded by the first omitted elementary symmetric sum. In all included and remainder terms we use
\[
 \sum_{pd}\left|\sum_{h\equiv-\nu\bar b\ (pd)} A_j(h)
               -\frac{N_j(T)}{\varphi(pd)}\right|
      \ll_A T L^{-A}                                                     \tag{3}
\]
uniformly for the moduli (2) with d as above and any fixed A.

For \(j=1\) this is ordinary prime BV on a common dyad with its modulus-one term. For \(j\ge2\) here are the details. The principal contribution only differs by \(h\) divisible by p, since the prime factors in d are smaller than any prime factor of h. Separating all induced characters by their conductors f, we can likewise replace an induced character on h by its primitive version unless \(p\mid h\) and \(p\nmid f\). There are \(\varphi(d)\) such characters per \(pd\) before the \(p\mid h\) restriction. Including the principal adjustment this costs at most
\[
      O\left(\sum_{pd}\frac{T}{p(p-1)}\right)
          \ll T X^{-a_0+o(1)}
\]
since there are \(X^{o(1)}\) choices of d. For each remaining primitive character of conductor \(f>1\), coefficient costs summed over multiples of f are at most \(O(L/\varphi(f))\), by \(\sum_{r\le X}1/\varphi(r)\ll L\). For \(f\le L^{B_1}\), Siegel–Walfisz on a single prime variable, keeping the others fixed, gives any desired log saving, paying \(O(L^{B_1+1})\) for this range. Only \(O(1)\) reciprocal cost is needed to average the other prime coordinates, all above \(X^{a_0}\).

For \(f\sim R>L^{B_1}/2\), split h into one prime and the remaining ordered primes on dyads of scales \(H_1,H_2\), \(H_1H_2\asymp T\); both are \(\gg X^{a_0}\) and have bounded coefficients. Separate \(T<h\le2T\) by ordinary Perron at half-integers of height \(X^4\), costing \(O(L)\) and a negligible error even summed over conductors. Cauchy and the multiplicative large sieve on the two polynomials give, up to fixed log powers and dyad counts,
\[
 \frac1R\sqrt{(R^2+H_1)H_1(R^2+H_2)H_2}
 \ll R\sqrt T+\sqrt{TH_1}+\sqrt{TH_2}+T/R .
\]
The upper endpoint in (2) and a sufficiently large \(B_1\) prove (3). This proof would not permit an arbitrary extra coefficient on h.

Using (3), the discarded symmetric sum has relative bound at most
\((\log\log Z_*+O(1))^{J+1}/(J+1)!\) before normalization, which suffices by choosing \(C_0\) large. The correction after multiplying by \(1/V\) is
\[
 \frac1V\prod_{2<\ell\le Z_*,\ \ell\nmid b}
        (1-1/(\ell-1))= S(1+O(1/Z_*+L/z)).
\]
This uses \(\Omega(b)\le O(L)\) and \(P^-(b)>z\); the shift's only prime divisor is 2. Thus up to the accumulated errors the proxy sum for fixed b is
\[
        (-1)^{j\epsilon}\lambda(b)^\epsilon
        \frac{S N_j(T)}{L}
          \sum_{X^{a_0}<p\le P_k}\frac{d_k(1-\log_Xp)}{p-1}.              \tag{4}
\]
The reciprocal sum is \(c_k+O(L^{-\kappa/2})\). For \(k=2\) integrate \(du/(u(1-u))\) to \(1/2\), accounting for the removed strip. For \(k=3\), integrate \(d_3(1-u)\,du/u\) to .37. This is the symmetric three-factor simplex with one marked coordinate, divided by the number of eligible coordinates; summing these fractions gives one by §2. More explicitly the two remaining coordinates have an ordering factor \(1/2\), and symmetrization over the designated coordinate yields the usual \(1/6\). Mertens with the bounded-variation profiles suffices in both evaluations.

## 5. Recover the signs

By [R23 §5](../../round23/correlation/outer-matching.md),
\(N_j(T)=\frac{X}{bL}(c_j+O((1+\log b)/L))\). This aggregate proof needs no interval version of the signed law: including the truncated tail at negligible cost, the two reciprocal sums are
\[
 \sum_b\frac1b=M(1+O_A(L^{-A})),\qquad
 \sum_b\frac{\lambda(b)}b
  =\prod_{z<\ell\le y}(1+1/\ell)^{-1}\ll 1/M .
\]
Also \(M(1+\log B_*)/L=o(1)\). Summing (4) now proves (1). The stated endpoint statistics follow from \(Y_1+Y_2+Y_3=1_{P^->X^{a_0}}\) in range. In particular the mean sign at the fixed-power endpoint uses the three actual classes, not a parity assertion about a Cramér proxy. The step that lacks any analogue at \(b=1\) is §3.
