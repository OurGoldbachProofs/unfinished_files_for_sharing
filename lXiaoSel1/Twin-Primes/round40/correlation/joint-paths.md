# R40 · Two genuine semiprime cofactors, with opposite shifts at a common multiplier

**Status.** Analytic paper deduction. Inputs: the second estimates of [Hughes, arXiv:2612.15815v1, Theorems 12 and 36](https://arxiv.org/html/2612.15815v1#S10), ordinary prime Bombieri–Vinogradov, and the \((.25,.18,.3310)\) row of [R37 folded rows](../../round37/repository/folded-rows.md). We use the statements of those external inputs, not an independent replay. No formalization or priority claim. The proof genuinely uses links **between** rows \(d\) and \(dp\), absent in [R39 §4's marginal countermodel](../../round39/correlation/omega-joint.md).

## 1. Simultaneous conclusion, with a bounded number of medium-small factors

Write \(L=\log X,\ S=2\prod_{p>2}(1-(p-1)^{-2}),\ H=SX/L^2\). For odd d set
\[
 Y_d=X/d,\quad W_d=\log_X Y_d,\quad G(d)=\prod_{p\mid d}\frac{p-1}{p-2},\qquad
 M_d=HG(d)/(dW_d).
\]
Fix \(0<\alpha<1/2\). For \(h=\pm2\) let \(F_h(d)\) be the number, divided by \(M_d\), of products of **two distinct primes** \(m=pq,\ p<q,\ X<dm\le2X,\ dm+h\) prime, subject to either

* \(p>Y_d^{.18}\); or
* \(p\) belongs to a certain fixed finite collection of bands, each inside
\((z,\exp(C_*L^\alpha)]\), \(z=\exp(L^\alpha)\), with \(C_*\) fixed.

We say d succeeds if
\[
                       F_{+2}(d)\ge .30,\qquad F_{-2}(d)\ge .30.       \tag{1}
\]
The two m may differ. In particular both primes of each cofactor exceed z. The narrow-band alternative is essential; we do **not** infer simultaneous success with both smaller factors exceeding a fixed power.

There is a fixed integer \(K\ge1\) such that the following holds. Fix any integer \(R\ge0\). For all sufficiently large X there is a \(j\in\{0,\ldots,K-1\}\) and a set of \(R+j\) disjoint bands, one prime from each, whose products d satisfy
\[
 \sum_{\substack{d=\prod p_i\\ d\ {\rm succeeds}}}\frac1d
       >\frac{.23}{K}\prod_i\left(\sum_{p\in\mathcal P_i}\frac1p\right).
                                                                         \tag{2}
\]
Here \(C_*\) may depend on R, but K need not. Every such d is squarefree and \(\Omega(d)=R+j\). Empty product means d=1. In particular \(R=1\) avoids the empty product, gives at least a constant times z distinct successful multipliers, and places \(\Omega(d)\) in \([1,K]\). The successful row counts are actual integers, not averages over translations of a residue class.

A weighted consequence at the original scale is
\[
 \sum_{\substack{d=\prod p_i\\d\ {\rm succeeds}}}
 \min_{h=\pm2}\#\{m\ \text{as above for }(d,h)\}
        \ \ge\ \frac{.069}{K}\,(.69)^{R+j} H .                        \tag{3}
\]
Indeed \(M_d\ge H/d\). A weighted sum over d need not be a distinct count of the outputs. Here \(\Omega(dm)=R+j+2\); the multiplier has not been divided out of the prime \(dm+h\).

The same assertions hold with the window instead between \(L^{C_1}\) and \(L^{C_2}\), for sufficiently large fixed \(C_1\) and a fixed \(C_2>C_1\). Then all constructed d are at most a fixed power of L. A root-changing variant is in §6.

## 2. The paths and their probabilities

Take \(c=2,\ \alpha<\vartheta<1/2,\ 0<\kappa<\min(\alpha,\vartheta,(1-2\vartheta)/3)\) in Hughes 36, with A a sufficiently large fixed number, for example 50 here. Take its fixed \(K=K_0,B,C_\flat\), and \(M=2000K\). Use one colour of the bands
\[
             \mathcal P_i=(\exp(w_i),\exp(2w_i)]\cap\mathbb P,\qquad
             w_{i+1}=16w_i.
\]
Start at \(w_1=L^\kappa/2\) and take \(R+M\) consecutive eligible bands starting at the first \(w_i\ge L^\alpha\). All are eventually admissible since their largest log endpoint is \(O_{R,M}(L^\alpha)=o(L^\vartheta)\). In the log-power variant start instead at \(C_1\log L\) with \(C_1>C_\flat\) and use the first \(R+M\). Denote the mass \(b_i=\sum_{p\in\mathcal P_i}1/p=\log 2+o(1)>.69\). These statements are uniform over this finite list. The second bullet of §1 can use just the last M of these bands.

Pick one prime from each of the first R bands, independently with probability \(1/(p b_i)\), and let e be their product. From the remaining M bands take a uniformly random ordered list of K **different** bands. In each draw a prime independently by the same reciprocal law. Set \(d_0=e,\ d_j=e p_1\cdots p_j\). In particular every \(d_j=X^{o(1)}\). The fixed multiplicative factor \(M=2000K\) allows a loss at each transition without reducing (1) by a factor depending on K.

Write \(\Pi_h(d)\) for the number of primes q with \(X<dq\le2X\) and \(dq+h\) prime, divided by \(M_d\). We need three facts:

1. Apart from paths of probability \(o(1)\), for every intermediate row \(d_j\) and both signs,
\[
                         \Pi_h(d_j)+F_h(d_j)\ge .330 .              \tag{4}
\]
2. For either fixed sign, **and even for a sign prescribed as a function of the root e**, \(\mathbb E\Pi_h(d_K)=1+o(1)\).
3. Uniformly at the terminal rows, \(0\le\Pi_h(d_K)\le 4+o(1)\).

## 3. Proof of the three facts

For (4) use R37's lower bound .3310 and discard prime squares at cost at most \(O(\sqrt{Y_d}/M_d)=o(1)\). All allowed d eventually lie below \(X^{1/4}\). For a fixed list of bands and prefix length, the prefix products are uniquely labelled by their primes. The total reciprocal mass of exceptions is \(O_A(L^{1-A})\) by summing the dyads of R37, for every fixed A. The normalized probabilities cost only \(.69^{-R-K}\). There are finitely many choices of the list and prefix, so (4) follows. In the log-power variant every prefix is eventually good by the all-log-powers exception estimate.

For the terminal mean, first freeze the K selected bands T. Put \(a=\prod_{i\in T}p_i\), so \(d_K=ea\). In the normalized prime sums the path weights \(1/(ea)\) cancel the multiplier \(ea\) in \(1/M_{ea}\), leaving the constant product of the \(b_i^{-1}\), the normalizer \(1/H\), and \(W_{ea}/G(ea)=1+o(1)\) uniformly. We may first omit this last factor by positivity, proving an asymptotic before restoring it. For a root-dependent sign take the two classes of e separately. The second estimate of Hughes 12 as permitted by 36 gives
\[
 \sum_{e}\sum_{a}\ \sum_{\substack{q\ {\rm prime}\\X<eaq\le 2X}}
          (\Lambda-\Lambda_w)(eaq+h)=O(XL^{-A})+X^{o(1)},             \tag{5}
\]
where \(w\asymp L^{|B|+4}\) is nonintegral and admissible. In fact \(t=e q\) is the free cofactor, and q is its unique prime factor above \(\sqrt X\); hence e and all its constraints are recovered. Take \(\nu=-h\) and all band-prime weights 1. Moving the endpoints by h costs only a bounded number of integers, with divisor multiplicity; proper powers of the output cost \(O(X^{1/2+o(1)})\).

For each fixed \(d=ea\), the model \(\Lambda_w=1_{P^->w}/\prod_{\ell\le w}(1-1/\ell)\) on these primes q has sum
\[
 (1+o(1))\, S G(d)\frac X{d W_d L}.                                 \tag{6}
\]
Use ordinary prime BV on q, inclusion-exclusion through the two parities around \(100\log L\), and primes \(\ell\le w,\ \ell>2,\ \ell\nmid d\). Each removes a single reduced class, the other primes remove none. The squarefree moduli are \(\le\exp(O((\log L)^2))\), the factorial tail is negligible, and the local product is uniform since the primes of d exceeding w have reciprocal sum \(\ll L/w\); see [R37b §2](../../round37/correlation/exact-neighbours.md). In particular this argument also works when d shares primes with the model sieve. Equations (5)–(6), \(\log(eaq+h)=L+O(1)\) on prime outputs, and the exact reciprocal mass of the path yield the asserted mean. Average over T.

For fact 3 use ordinary prime BV **on q at scale \(Y_d\)** for each fixed d, sieving \(dq+h\) through \(Y_d^{.2}\), level \(Y_d^{1/2-\eta}\) for fixed small \(\eta>0\). The upper linear coefficient tends to 4; the local product on d contributes \(G(d)\). More precisely the normalized price is \((4+o(1))/W_d\) (limsup or with arbitrarily small fixed slack), hence at most \(4+o(1)\) here. The bound is uniform because the reduced-class discrepancy uses maximal residues and the sieve dimension estimate is dominated by its value at d=1. This is the prime case of [R17 §2](../../round17/lead/polylog-dilations.md), valid also at power-range d with \(Y_d\) a fixed power or larger, retaining \(1/W_d\).

## 4. The missing sign alternates until the last *edge*

Condition on all draws through level j, with \(j<K\). For either sign,
\[
 F_h(d_j)\ \ge\sum_{i\ {\rm unused}}\sum_{p\in\mathcal P_i}
       \frac{M_{d_jp}}{M_{d_j}}\,\Pi_h(d_jp)
 \ \ge\sum_{i\ {\rm unused}}\sum_{p\in\mathcal P_i}\frac{\Pi_h(d_jp)}p .
                                                                    \tag{7}
\]
In fact the counted prime q at the child gives the cofactor pq at the parent for the **same** output \(d_jpq+h\). Here \(q>\sqrt X\), p is its partner below \(\sqrt X\), and these are distinct primes. The unused bands are disjoint, so no two edges count the same m. Also \(G(dp)\ge G(d)\) and \(W_{dp}<W_d\). This is why adding the small bands to the admissible smaller factor is crucial.

If \(F_h(d_j)<.30\), the conditional probability that \(\Pi_h(d_{j+1})>.03\) is at most
\[
             \frac{.30}{.03\cdot.69(M-j)}
                    \le \frac{10}{.69\cdot1999K}.                    \tag{8}
\]
Indeed the next band is uniform among M-j possibilities, and within it the probabilities are \(1/(p b_i)\). This bounds the transition with **any** sign chosen before the next draw, not just an independently randomized sign.

For each root e which does not succeed, choose \(\sigma(e)\) to be a sign missing there, i.e. \(F_{\sigma(e)}(e)<.30\); use \(+2\) on successful roots. Put \(\sigma_j=(-1)^j\sigma(e)\). Remove the exceptional paths of (4), and for every \(0\le j<K\) remove the event
\[
       F_{\sigma_j}(d_j)<.30,\qquad \Pi_{\sigma_j}(d_{j+1})>.03 .
\]
The total probability removed is at most \(o(1)+10/(.69\cdot1999)\). Suppose none of \(d_0,\ldots,d_{K-1}\) succeeds on a remaining path. Inductively \(\sigma_j\) is missing at \(d_j\): if \(j<K-1\), the next prime count for this sign is at most .03, so (4) gives \(F_{\sigma_j}(d_{j+1})\ge .330-.03=.30\). Hence the sign missing there must be \(-\sigma_j\). At the final edge we only use
\(\Pi_{\sigma_{K-1}}(d_K)\le .03\); **no claim on \(F_h(d_K)\)** is needed. This argument includes \(K=1\).

But \(\sigma_{K-1}\) is a function of e only. By the terminal mean and upper bound,
\[
 \Pr(\Pi_{\sigma_{K-1}}(d_K)>.03)
             \ \ge\ \frac{1-.03-o(1)}{4-.03+o(1)} .
\]
After subtracting the removed probability we obtain
\[
  \Pr(\exists\, j<K:\ d_j\ {\rm succeeds})
    \ \ge\ \frac{.97}{3.97}-\frac{10}{.69\cdot1999}-o(1)>.23.      \tag{9}
\]
At some one level \(j<K\) the probability exceeds \(.23/K\). Average over the subset of j used bands: at least one such subset has conditional probability greater than \(.23/K\). Given that subset the product is distributed by the normalized reciprocal weights in (2), regardless of order. This proves (2) and (3).

## 5. What the count forces and what it does not

For a fixed sign, the integer \(n=dm\) can occur at most \(\binom{R+j+2}{2}\) times in (3), by choosing two of its prime factors with multiplicity. Thus for each sign there are \(\gg_{R,K}H\) **distinct** outputs \(n+h\) prime, with n supported on the same successful multipliers, \(P^-(n)>z\) and \(\Omega(n)=R+j+2\). Each successful d has \(\gg H/d\) choices on both sides, so the two m can also be required to be different. We do not ask for both shifts of a *single* m to be prime. No prescribed value of j, even its parity, follows; in particular choosing \(R=0\) permits but does not force d=1. The simultaneous conclusion is not an estimate of the original twin-prime count.

## 6. Root-wise form up to a fixed power

Fix \(J>0\). Now set \(R=0\), but replace the initial empty product by an arbitrary odd e in \(D<e\le 2D,\ e\le X^{.24},\ D\ge1/2\). Use Hughes with \(A=J+50\) before choosing K and M, and retain either small-band regime. For all but \(O_J(D/L^J)\) such e there are \(0\le j<K\) and j of the M bands, with
\[
   \sum_{\substack{a=\prod_{i=1}^j p_i\\ ea\ {\rm succeeds}}}\frac1a
         >\frac{.17}K\prod_{i=1}^j b_i,                             \tag{10}
\]
where the chosen bands are relabelled for this display. Constants may also depend on the fixed band parameters. The multiplier d now need not be squarefree, but \(\Omega(d)=\Omega(e)+j\) still holds. Taking \(J>B_0+1\) gives this for **every** odd \(e\le L^{B_0}\) eventually, with constants allowed to depend on \(B_0\).

Indeed \(ea_j\le X^{.25}\) eventually, where \(a_j=p_1\cdots p_j\). To bound the sum over e of the conditional probabilities of failures of (4), fix the ordered bands and j. For any bad \(d=ea_j\) there are \(O(L^K)\) ways of assigning the selected prime divisors of d to the specified bands, after which e is determined. Also \(1/a_j=e/d\le2D/d\). Thus the total is
\(O_{A'}(D L^{K+1-A'})\) by R37, taking \(A'>J+K+10\) **after** K is fixed. Finitely many prefix and band choices and Markov give conditional exception probability at most .001 outside the allowed root exceptions.

For each fixed terminal set of bands T and sign h, Hughes gives the stronger form of (5)
\[
 \sum_e\left|\sum_{a}\sum_{\substack{q\ {\rm prime}\\X<eaq\le 2X}}
          (\Lambda-\Lambda_w)(eaq+h)\right|\ll XL^{-A}+X^{o(1)} .
\]
This follows by the triangle inequality from the absolute value already present for each \(t=eq\), since q is still the unique prime factor of t above \(\sqrt X\). Count proper output powers with total divisor multiplicity \(X^{o(1)}\). For fixed e the path weights \(1/a\) cancel a in \(1/M_{ea}\); by positivity before the comparison replace \(W_{ea}/G(ea)\) by \((1+o(1))W_e/G(e)\) uniformly, since K is fixed and the band primes tend to infinity, including possible overlaps with e. Thus the summed errors of comparison, after normalization, are
\[
             \ll \frac{D}{HL}\bigl(X L^{-A}+X^{1/2+o(1)}\bigr),
\]
apart from uniformly vanishing relative errors on the two positive sums. Formula (6) holds uniformly as before since \(Y_d\ge X^{.75}\). Hence, outside \(O_J(DL^{-J})\) exceptional roots, the terminal mean conditional on e is at least .99 for both signs, first for fixed T and then averaged over T. The terminal cap is now \(4/.75+o(1)<5.34\). Using (7), unchanged even when p divides e, the path success probability for each surviving root exceeds
\[
             \frac{.99-.03}{5.34-.03}-.001-\frac{10}{.69\cdot1999}
                          >.17 .
\]
This proves (10). Neither this rooted result nor (9) replaces the successful descendant by its root.
