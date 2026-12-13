# R78 | A fixed one-sided test that fits the 11 twin wrapper

**Paper calculation, not a Lean build.** We supply both rate hypotheses of the upstream Pascadi-named implication on the same dyad, with slack that also gives a quantitative conditional output. Its distinguishing hypothesis remains open. In particular this is not a proof of indistinguishability, of twin primes, or of an algorithmic lower bound.

## 1. Which finite implication is actually usable?

[OurGoldbachProofs/anon-manuscript, 66d7489e, 11/ConservationBridge.lean](https://github.com/OurGoldbachProofs/anon-manuscript/blob/66d7489e5d813a3902999a437c9fa6b7950aa173/conditional-reductions/11-rci-hardness-implies-goldbach-and-hl/lean/ConservationBridge.lean#L54-L95) has two useful transfers under the namespace RciGoldbach. With disjoint P and C, a reference set D, and a test A, the wrapper **pascadi_twin_rci_implies_prime_hit** uses lower and upper bounds on the hits of the union and of D. Divided by **|C|**, respectively |D|, these bounds must be at least \(1.34453\delta\), respectively at most \(1.00001\delta\). Absolute advantage below \(.3445\delta\) then forces a hit on P. For a quantitative version, **rci_implies_hits_lower_bound** uses
\[
  B\ge L-|C|(U_{\rm rate}+e),                                       \tag{1}
\]
where \(B\) counts hits on P, L bounds the union hits from below, \(U_{\rm rate}\) bounds the reference rate from above and e bounds the absolute difference of the two rates. Only the one-sided inequality \(\Pr_C A-\Pr_D A\le e\) is used in its proof, by disjoint addition. We use that elementary variant too. No membership in a complexity class is required.

Fix \(X<n\le2X\), \(A(n)=1_{\mathbb P}(n+2)\), P all primes, \(C=\{n\notin P:P^-(n)>X^a\}\), \(a=.170\). No class of composites above this cut is excluded. D consists of all n there coprime to \(d=\prod_{p\le\log\log X}p\). Write \(\mathfrak S_2=2\prod_{p>2}(1-(p-1)^{-2})\), \(\delta=\mathfrak S_2/\log X,\ H=\delta X/\log X\). By PNT, \(d\le\log^2X\) eventually. As in [the independent fifth-cut instance](../../round76/repository/ogp/11-rci.md), CRT gives \(|D|=X\varphi(d)/d+O(d)\). For primes \(n+2\) one reduced class survives at 2, and \(p-2\) at odd \(p\mid d\). Siegel–Walfisz on these classes gives
\[
  \Pr_D A\sim\frac2{\log X}\prod_{2<p\le\log\log X}\frac{p(p-2)}{(p-1)^2}\sim\delta.
\]
The sizes are positive for large X. The signs can equally be reversed, one at a time.

## 2. Reprice the actual union, not a different composite population

For \(1/7<a\le1/5\) use [R77 §1](../../round77/lead/fifth.md) including all six retained increments, on exactly this gate. Before improvements we have \(\frac72\log3-4\log(6a/(1-a))\) in H units: on \(1/7<u<a\) the removed least-prime upper polynomial has level exponent \((1-u)/2\) and ratio in \([2,3]\). The initial lower trial for \(u\le1/7\) is unchanged. Keep a grid increment from R77 only for \(u_{\rm index}+1\le aR\), where R is that grid's mesh denominator and u is the largest selected exponent. This includes every parent needed in the continuous ordered expansion: refine the cuts across grids and on discarded boundary boxes retain the earlier lower estimate, not a new gain. The later comparisons use the same upper envelopes whether an earlier upgrade was taken or not. No separate rejection gain is used. For \(a=.170\) the increments, in R77 order, are
\[
  \Delta=\frac{61176905180238}{10^{15}}
 +\frac{3926224109544}{10^{14}}
 +\frac{2099532286014+510554881338}{10^{15}}
 +\frac{6983496106310}{3\cdot10^{15}}
 +\frac{11492478666014}{15\cdot10^{15}}.
\]

For the denominator use [R34](../../round34/correlation/rough-prices.md) and [R35](../../round35/lead/caps.md), with ordinary dyadic mass \(X/\log X\). In original exponent units put \(T_1(v)=1_{v\ge a}\) and \(T_{j+1}(v)=\int_a^{v-a}T_j(w)\,dw/w\) (zero for an empty interval). The ordinary j-prime density is \(T_j(1)\): the ordered convolution of \(1_{w\ge a}/w\), divided by \(j!\), is \(T_j(v)/v\), by symmetry after multiplying by the sum v. The PNT gives these masses by fixing all but the last prime; repeated factors contribute \(O(X^{1-a})\), and end slabs have vanishing volume. Thus
\[
  c_a=\lim\frac{|C|\log X}X=\sum_{j=2}^{\lfloor 1/a\rfloor}T_j(1).
\]
On the \(1/N\)-grid, \(N=300000\), store upper bounds on \(T_j(v)/v\) scaled by \(10^{14}\), using the numerator at the right endpoint, denominator at the left and rounding up. The index \(Na\) is integral in every test. gate.py uses exact fractions with directed logarithmic tails. Run **py -3 -B round78/lead/gate.py --replay** for the original six price grids or omit the flag for the stored integer certificate. The optional **--all** also prints trial cuts; no continuous optimizer is asserted.

## 3. What this pays, and what it cannot pay

Writing \(L_X\) for the actual hits on \(P\cup C\), the bounds are
\[
 \liminf L_X/H>3.126757419,\qquad c_a<2.302725969,\qquad
 \liminf L_X/(|C|\delta)>1.3578504.
\]
In particular the two rates and nonemptiness required by the named wrapper hold for all sufficiently large X. As a check, at \(1/6\) the corresponding ratio is \(>1.35758\); the fifth-cut certificate \(>1.31120\) alone did not reach the named gate. These are different tests because C changes. For the one chosen here, (1) yields
\[
 \begin{aligned}
 \liminf \frac{\Pr_C A-\Pr_D A}{\delta}\le .3445
      &\ \Longrightarrow\ \limsup B/H>.03074235,\\
 \liminf \frac{\Pr_C A-\Pr_D A}{\delta}\le .3578
      &\ \Longrightarrow\ \limsup B/H>.00011609 .
 \end{aligned}
\]
Take a subsequence realizing the liminf; the \(o(\delta)\) reference error is harmless. The same conclusions hold with absolute advantage. Neither premise has been established. Equivalently, a sequence on which \(B=o(H)\) has a positive signed excess with liminf \(>.3578504\) on that sequence, for this one genuine test. There is no claim for arbitrary discriminators or for the two-sided data required by the separate full-asymptotic bridge.
