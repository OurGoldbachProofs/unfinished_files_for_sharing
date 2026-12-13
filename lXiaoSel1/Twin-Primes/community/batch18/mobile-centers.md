# Transporting an entire center, with a common set of two-position completions

This paper deduction uses [the previous transfer](../batch17/shared-center.md) with [Hughes v1, Theorems 12 and 36](https://arxiv.org/html/2612.15815v1#S10) as printed, as well as the [three-root estimate](../batch16/many-moduli.md). It is not an independent certification of that preprint. The new conclusion concerns **nonzero** changes, not a prime pair at gap two.

## 1. Sampling and theorem

Fix the same K≥3 as in [shared-center §2](../batch17/shared-center.md); **then** take \(0<A<1/(K+1)\). As there let \(L=\log X,\ B=X^{1/3},\ Y_i=\exp(16^{i-1}L^{1/m})\), and sample independent uniform primes
\[
     b\in(B,1.05B],\quad h\in(X,1.1X],\quad
     t_i\in(Y_i,e^\beta Y_i]\quad(1\le i\le m),\qquad
                         \beta=\log(1+.01/m).
\]
Write \(a=\prod_i t_i,\ N_\pm=6abh\pm1,\ F_\pm=(\log N_\pm)1_{\mathbb P}(N_\pm)\). For any deterministic \(1\le Q\le L^A\), use
\[
 V=1_{(N_+N_-,Q)=1},\quad D=3\prod_{p>3}(1-(p-1)^{-2}),\quad
 P_Q=\prod_{p\mid Q,p>3}(p-3)/(p-1),\qquad G=\prod_{p\mid Q,p>3}(p-1)/(p-2).
\]
The products run over primes. Let \(J=\lceil m L^A\rceil,\ H=J\varphi(Q)\). A cell retains both the residue modulo Q and the bin label
\[
        u_i=\log(t_i/Y_i)/\beta,\qquad a_i=\lceil Ju_i\rceil-1.
\]
Thus half-open bins are closed on the right. Denote by \(n_i\) the number of primes in the full interval for position i. We take integer \(X\to\infty\) first at fixed m, and only then \(m\to\infty\); errors \(o_m(1)\) refer to the first limit.

Choose in advance disjoint position sets I (the center, size \(k\ge K\)) and R (the leaves, size d). Use uniform initial records with \(N_-\) prime and \(V=1\). Fix a required fractional movement \(0\le\lambda<1\), possibly depending on m. Call a record eligible if the word of center labels admits a permutation of its entries moving every entry by at least
\[
                         g=\lceil\lambda J\rceil+1
\]
bins. The extra full bin accounts for unknown offsets inside the old and new bins: the displacement in normalized log is strictly above \((g-1)/J\ge\lambda\). For fixed m this choice eventually has \(g\le J\), and differs by at most one from the finite asymptotic convention. We use only parameters with positive limiting eligibility at each m; in particular k even always works. The exact asymptotics of this fraction are in §2. We do not assume an absolute lower bound as m increases.

For an eligible start, choose a new center word **uniformly among the distinct allowed words of that same multiset**. Keep each position's own residue. Redraw the k primes independently and uniformly in their new cells. All k actual factors move by more than \(\beta\lambda\) in absolute log distance; no interval or residue has been exchanged between positions. Only their bin numbers are reassigned.

For each \(\eta>0\), for sufficiently large m, \(d\ge d_\eta\) and then sufficiently large X:

* On at least a \(1-\eta\) fraction of eligible true starts, at least a \(1-\eta\) fraction in the just described distribution of the new center gives the following outcome.
* **With this same new center fixed** one can choose a subset \(R_0\subset R,\ |R_0|\ge c_\eta d\), with \(c_\eta>0\) independent of k,d,m,X. For **every** two distinct \(j,l\in R_0\), each sign separately has at least
\[
                        \frac{G n_j n_l}{32H^2 L}                    \tag{1}
\]
  choices for replacing both factors in those positions by other primes in their original cells, producing a prime \(6b h a'\pm1\). Here \(a'\) differs from a exactly on \(I\cup\{j,l\}\); no change in one such trial is carried over to the next. The final values may differ between signs.

The result also holds for any one prespecified doubly stochastic transport on each admissible multiset orbit, supported on allowed changes, in place of the uniform neighbor. This includes a fixed permutation matching, not an assertion that every matching simultaneously works at each start. The transport may depend on b,h, on all values off I and on the k original residues; **not** on the original finer prime values in I. This condition is on the kernel, not on the random input word.

Since the bin sum and individual residues are preserved,
\[
 |\log(a'/a)|\le (k+2)\beta/J\le .01/J,\qquad
 N_+(a')-N_-(a)-2\in 6bh Q\left(\prod_{i\notin I\cup\{j,l\}}t_i\right)
                  (\mathbb Z\setminus\{0\}).                        \tag{2}
\]
Indeed Q is coprime to the primes in the product and factorization distinguishes the different slots and forces a change. Changing many factors substantially need not change the total product much, but it also does **not** give an additive error below one.

## 2. A transition at one half of every log interval

Under the initial prime distribution, eligibility has the following law. At fixed m, its limiting probability is the chance that k independent variables of density
\[
                      w_\beta(u)=\frac{\beta e^{\beta u}}{e^\beta-1}
                            \quad(0<u\le1)
\]
can be matched within their multiset with all displacements at least \(\lambda\). The same law applies with only V required. To justify the latter, prime counting in each cell gives relative error \(o_m(1)\), uniformly in cells and slots, against the mass given by this density and the uniform unit residue. Indeed the length is comparable to \(Y_i\beta/J\), the log in the prime counting density is \(\log Y_i+O(1)\), and every power of L is bounded by a fixed power (depending on m) of \(\log Y_i\). Use the one-modulus estimate of [batch16 §4](../batch16/two-metrics.md) with sufficient fixed precision. The same estimate in h gives V probability \(P_Q(1+o_m(1))\) uniformly with all other values fixed. The true-prime replacement is justified in §3. Rounding a continuous word as in [MT §2](finite-interfaces.md) only affects pairs whose separation is within \(O(1/J)\) of the threshold, negligible at fixed m.

For \(k\to\infty\), if \(\sqrt k(1/2-\lambda)\to c\), the sequential probability tends to the function in [MT (6)](finite-interfaces.md), extended by zero for \(c\le0\) and by one at \(+\infty\). This follows because \(w_\beta=1+O(1/m)\), so the product likelihood ratio under independent uniforms has second moment \((1+O(1/m^2))^k=1+o(1)\).

For \(k=2r,\ \lambda\ge1/2\) we need a **relative** estimate instead. At fixed m the limiting probability is exactly
\[
  {\rm Cat}_r
   \left[e^{\beta\lambda}
     \left(\frac{e^{\beta(1-\lambda)}-1}{e^\beta-1}\right)^2\right]^r
    \sim \frac{[2(1-\lambda)]^{2r}}{\sqrt\pi r^{3/2}}                 \tag{3}
\]
as \(r\to\infty\), even for varying \(\lambda<1\). To see this, the two end intervals of length \(1-\lambda\) must contain r points apiece; after translation the conditional densities on them agree. The prefix ballot probability is therefore \(1/(r+1)\) as before. In the displayed brackets the ratio to \((1-\lambda)^2\) is \(1+O(\beta^2)\) uniformly by writing the exponentials using hyperbolic sines. This proves (3), and explains the order of the limits when eligibility is rare. With odd k and \(\lambda\ge1/2\) there are no eligible words.

## 3. The cost of conditioning on feasible words

Let \(\mathbb P\) denote unrestricted independent sampling, \(\mathcal A\) the eligibility event and \(P_j\) the conditional average over the **current cell** of slot j. Put \(P_S=\prod_{j\in S}P_j\) and \(f_\pm=V(F_\pm-DG)\). The projections commute. Recall \(D\ge9/4,\ 2/3\le G^2P_Q\le1\).

First, [shared-center (2)](../batch17/shared-center.md) gives
\[
                       \max_{|S|=K}\|P_S f_\pm\|_2^2=o_m(1).         \tag{4}
\]
Our extra factor m in J is harmless **in (4)** since \(H^K\ll_m L^{2AK}\) and the model errors use arbitrary fixed precision. In particular \(P_I\) is a contraction beyond one K-subset, and the same estimate holds for I. As \(P_I f_-\) vanishes off V,
\[
 \mathbb E|P_I(VF_-)-DG V|
      \le\sqrt{\mathbb P(V)}\,o_m(1)=o_m(P_QG).
\]
Replacing the logarithm by \(\log(6BX\prod Y_i)\) is a relative \(O(1/L)\) error. It follows that the law of the center cells, all values off I, b and h under true eligible-prime sampling **before** imposing \(\mathcal A\) differs in total variation by \(o_m(1)\) from their law under V. This proves the promised transfer of eligibility. It remains true after imposing \(\mathcal A\) at fixed m of positive limiting eligibility, since the limit X in (4) is taken first. There is no uniform rare-event assertion in X over m.

Second, for any j off I we have the uniform limiting bound
\[
          \mathbb E\big[\,|P_j f_\pm|^2\mid \mathcal A\,\big]\le C+o_m(1).
                                                                        \tag{5}
\]
It is essential not to divide a previously averaged O(1) by the eligibility probability. For the \(DG V\) term use the h argument of §2. For \(VF_\pm\) condition first on b and **all** small primes except the j-th. The three-root upper sieve in h and the progression sum in the j-th variable from [batch16 many-moduli §3](../batch16/many-moduli.md) are uniform in precisely these data. To spell out this use: the averaging kernel for two j-values of cell mass \(\mu\) is \(1_{\rm same\ cell}/\mu\le2H\) on its support. Use the congruence modulo Q and the enlarged window \(|\log(t'/t)|\le\tau=1/(mJ)\). At primes \(p>3\) of Q include the opposite exclusion in V to retain all three roots. Prime divisors of the frozen multiplier other than 2 and 3 have reciprocal sum \(O(m/Y_1+1/B)=o_m(1)\), regardless of the bin labels. Off Q and the multiplier, the exceptional product for unequal draws is controlled by the divisors of \(t'-t\) prime to Q as in that proof. Its main progression price uses
\[
                         Hm\tau/\varphi(Q)=1 ,
\]
so C is independent of m. Any added m in the remainder or in the equal-draw \(O(L^2H/n_j)\) is harmless at fixed m. Only now average these bounds over \(\mathcal A\). This proves (5).

## 4. The same new center for a whole set of leaf pairs

Use [ST (3)](../batch16/finite-interfaces.md) on the leaf coordinates. Conditioning on \(\mathcal A\) changes no within-cell leaf projection. For either sign, every \(j\in R\), and \(d\ge K\), this gives
\[
 \sum_{l\in R\setminus\{j\}}\mathbb E[|P_jP_l f_\pm|^2\mid\mathcal A]
       \le (K-2)\mathbb E[|P_j f_\pm|^2\mid\mathcal A]
             +\sum_{j\in S\subset R,\ |S|=K}
                    \mathbb E[|P_S f_\pm|^2\mid\mathcal A]
       \le C+o_m(1).                                                    \tag{6}
\]
Here \(S\subset R\) permits equality. Only the o-term from (4) is divided by the probability of \(\mathcal A\), in a finite sum for each m. Since \(P_jP_l f_\pm=V(P_jP_l F_\pm-DG)\), divide by \(D^2G^2\mathbb P(V\mid\mathcal A)\), bounded below uniformly in the limit. Mark an unordered pair bad if for at least one sign its conditional cell mean \(P_jP_l F_\pm\) falls below \(DG/2\). By (6) under \(\mathbb P(\cdot\mid V,\mathcal A)\) the expected number of bad pairs is at most \(C d+o_m(1)\).

After the prescribed transport and redraw, the law is still within \(o_m(1)\) in TV of this last one. Indeed before transport it suffices to retain only the original center cells, b,h and all values off I. Their TV estimate is in §3. Under the comparison law, at fixed center residues and multiset of labels and with those outside values fixed, V and \(\mathcal A\) do not depend on the arrangement. Its probability is proportional, up to \(1+o_m(1)\) uniformly by §2, to
\[
                \prod_{i\in I}\int_{a_i/J}^{(a_i+1)/J}
                                          w_\beta(u)\,du .
\]
This is constant over the orbit. The uniform law is preserved by the neighbor kernel by [MT §1](finite-interfaces.md), or by the stipulated doubly stochastic kernel. Independent uniform redraw in the resulting cells restores the remaining variables exactly. This use of a projected true starting density does **not** require independence of primality at two nearby integers.

Thus, except with probability at most \(\eta^2\) over starts and transport together, there are at most \(C_\eta d\) bad pairs after transport, by Markov with room for the TV error. The graph of bad pairs has an independent set of size at least \(d/(1+2C_\eta)\): take vertices preceding all their neighbors in a random order and use convexity. This gives a common set \(R_0\) for both signs. Every pair in it has both cell means at least \(DG/2\). In either sign the success fraction is at least \(DG/(4L)\), since \(\log N_\pm\le2L\) for X sufficiently large. The two cell sizes are at least \(n_j/(2H),n_l/(2H)\), and removing all choices with either prime unchanged costs a fraction at most \(2H/n_j+2H/n_l=o_m(1/L)\). This gives (1). Markov over starts finishes the claim.

A positive fraction of vertices is not the same as almost all of them. A perfect matching of bad pairs uses only \(d/2\) edges and already rules out more than \(d/2\) vertices in a good set. The [separate question](paired-obstruction.md) tests if actual prime labels can avoid that obstruction.
