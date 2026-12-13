# 00: exact fixed-gap transfer and boundary of the available proof

This is a source-level audit, not a Lean rerun or an independent proof of the upstream theorem. [Pin](https://github.com/OurGoldbachProofs/anon-manuscript/tree/66d7489e5d813a3902999a437c9fa6b7950aa173/00-all-scales-eps-elliott/lean/AllScalesEPSElliott) = OurGoldbachProofs/anon-manuscript **66d7489e5d813a3902999a437c9fa6b7950aa173**. Below each relative Lean path starts at **00-all-scales-eps-elliott/lean/AllScalesEPSElliott/**. Prefix **A.** denotes **AllScalesEPSElliott.**, **E/** denotes **Stage2Elliott/**. The mathematical transfer in §1 is ours, not a statement found in 00.

## 1. The correct sample; an exact three-correlation bridge

Use [R75's definition](../../../round75/repository/local-prediction.md) with \(h=+2\), \(X<n\le2X,\ z=X^{.302}\), \(N=B+C\), \(S=C-B=2C-N\), and \(H=\mathfrak S_2 X/\log^2X,\ \mathfrak S_2=2\prod_{p>2}(1-(p-1)^{-2})\). The [R75 project lower bound](../../../round75/lead/overview.zh.md) is \(\liminf N/H>.03650\); a one-sided \(\liminf S/H<.03650\) would already give a positive subsequential lower bound for \(B/H\). This last comparison is **not proved**. The [R76c one-sided bound](../../correlation/cap.md) \(C/H<2.717220\) is much too large for this argument by itself.

In the following sums take the **same** two rough gates \(P^-(n),P^-(n+2)>z\). For large \(X\), \(X^{4\cdot.302}>2X+2\); hence \(k=\Omega(n),l=\Omega(n+2)\) are 1,2 or 3, including repeated primes. The target summand is \(F(k)G(l)\), \(F(1,2,3)=(-1,1,0),\ G(1,2,3)=(1,0,0)\). With \(\zeta=e^{2\pi i/3}\), \(R_{u,v}=\sum\zeta^{u k+v l}\), one has exactly
\[
 F(k)=-2\Im(\zeta^k)/\sqrt3,\qquad G(l)=(1+\zeta^{l-1}+\zeta^{1-l})/3,\qquad
 S=-\frac{2}{3\sqrt3}\Im\{R_{1,0}+\zeta^{-1}R_{1,1}+\zeta R_{1,-1}\}.
\]
Both arguments of each R are actual completely multiplicative functions on positive integers of modulus one (set value at zero to zero), including the constant 1 on the right in the first term. There is no need to insert a nonmultiplicative prime signal. For \(h=-2\), shift to \(m=n-2\), transpose the two roles, and change the exact prefix endpoints; if these are rounded back, at most four integers are affected.

A second exact check uses fourth roots. Extend \(F(0)=0, G(0)=-1\) on \(\mathbb Z/4\); both have mean zero. With \(K_{j,t}=\sum i^{jk+tl}\),
\[
 S=\sum_{j,t=1}^3 \frac{i^{-2j}-i^{-j}}4\,\frac{i^{-t}-1}4\,K_{j,t}.
\]
But \(\sum_{j=1}^3 i^{jk}=\sum_{t=1}^3i^{tl}=-1\), so \(\sum K_{j,t}\) equals the full double-rough count. This is \(\gg H\) even by restriction to [R24's .357 sample](../../../round24/lead/rough-pairs.md), or just by the stated R75 lower bound. **It would be contradictory to seek nine individual \(o(H)\) estimates.** A centered linear combination, not uncentered cancellation of every mode, is called for.

For orientation only, the unproved independent-local prediction for \(K_{j,t}/H\) is \((\sum_{a=1}^3 i^{ja}m_a)(\sum_{b=1}^3i^{tb}m_b)\) with \(m=(1,\log(.698/.302),\int_1^{1/.302-2}\log w/(1+w)\,dw)\). It predicts \(S/H\simeq-.16220791\); the single singular series is already in H. One finite count at \(X=10^7\) reported by the project (not a limit) gives \(C=41408,\ C_{r\le X^{.45}}=29826,\ B=48427\). No sampling result is used above.

## 2. Which Lean theorem actually takes those exact inputs?

Definitions: **A.IsOneBoundedMultiplicative** E/SignZeroAndDefect.lean:39 (1 at 1, coprime multiplicativity on positive integers, modulus at most one), **A.ElliottMultiplicative** E/MainTheorem.lean:24 (also permits the zero function); **A.roughIndicator**, **A.roughRestrict**, **A.roughElliottProgressionSum** E/RoughNumberElliott.lean:24,28,33–38. The last is the sum of \(f(n)g(n+h)\) for \(1\le n\le\lfloor T\rfloor,\ n\equiv b\bmod l\), with both strict rough cutoffs \(>z\). Thus for each mode take the difference of its two prefix values \(T=2X,X\), **same z**, \(h=2,l=1,b=0\).

Let \(M^*(f,T)\) be the infimum of the squared pretentious distance through \(T/2\) to \(\chi(p)p^{it}\) over \(1\le q\le(\log(2T^2))^{1/125}\), Dirichlet characters modulo q and \(|t|\le T^2\); let \(L=\min((\log T)^{1/A},\exp(M^*/40))\) and \(\mathcal E=\exp(-\beta M^*/40)+(\log T)^{-\beta/A}\) (E/ElliottScale.lean:12–18, E/MainTheorem.lean:55). Use the restricted first input \(f_z=f1_{P^->z}\).

* **A.unconditional_superpolynomial_rough_binary_elliott**, [UnconditionalMain.lean:80–91](https://github.com/OurGoldbachProofs/anon-manuscript/blob/66d7489e5d813a3902999a437c9fa6b7950aa173/00-all-scales-eps-elliott/lean/AllScalesEPSElliott/UnconditionalMain.lean#L80-L91): there are \(A\ge1000,\epsilon_0,\beta,C>0\) for **all** \(T\ge3,z\ge2\), both Elliott inputs, \(1\le h\le L^{.01}\), \(1\le l\le L^{\epsilon_0}\), every integer b. Its RHS is \(C(\log z)^2\mathcal E\), its LHS \(l(\log z)^2|R|/T\). Both logarithms **cancel**. Since \(M^*(f_z,T)\ge\sum_{p\le z}1/p\to\infty\), h=2 is eventually permitted. The actual proof supplies \(\beta/A\le1/200000\); the displayed bound is not \(o(T/\log^2T)\) and the triangle inequality cannot pay the target. **Legal instance; wrong error.**
* Body at :88–91 calls **A.Community.harvest_superpolynomial_rough_binary_elliott** Community/HarvestAssembly.lean:73,83–86, calling **A.superpolynomial_rough_binary_elliott** E/RoughNumberElliott.lean:146,155–168 → **A.uniform_quantitative_binary_elliott_normalized** E/MainTheorem.lean:88,95–97 (uses \(\epsilon_0=\lambda/4,\beta=\lambda/2\)) → **A.uniform_quantitative_binary_elliott_joint** :59,68–77 → **A.stage2_unnormalized_rate** :14–20, \(\lambda\le1/100\), from **A.small_defect_elliott_estimate** E/SmallDefectRate.lean:16 and **A.rate_of_small_defect_estimate** E/RateAssembly.lean:14. **A.ElliottUnnormalizedRate** E/UniformRate.lean:12–16 controls the absolute unnormalized progression sum divided by T by \(C L^{-\lambda}\), not a relative saving on a sieve-sized population.
* **A.unconditional_superpolynomial_rough_liouville_mobius**, UnconditionalMain.lean:105–118: there are \(c_z,\theta_h,\theta_l,c,B>0\) such that eventually, all \(2\le z\le \exp((\log T)^{c_z})\), every one-bounded multiplicative g, every positive \(h\le(\log T)^{\theta_h}, l\le(\log T)^{\theta_l}\), every b satisfy
\[
 l(\log z)^2 (|R_\lambda|+|R_\mu|)/T\le B(\log T)^{-c}.
\]
Here \(\lambda\) in the subscript is Liouville. :114–118 → **A.Community.harvest_superpolynomial_rough_liouville_mobius** Community/HarvestAssembly.lean:102,113–117 → **A.superpolynomial_rough_liouville_mobius_vs_arbitrary_multiplicative** E/RoughNumberElliott.lean:172,183–193,223–225,235–238. It uses the stage-2 rate, **A.proved_mertens_input**, **A.classical_pnt_prime_sum_of_mod_five**, **A.elliott_high_frequency_distance** (E/ElliottScale.lean:113). With \(\lambda\) now the rate exponent, it sets \(\sigma=\min(1/A,1/5120),\ c_z=\min(1/256,\sigma\lambda/8),\theta_h=\sigma/100,\theta_l=\sigma\lambda/4,c=\sigma\lambda/2,B=2C\). **Actual normalized saving, incompatible cutoff, and only the fourth-root index j=2 is Liouville.** No inference against possible stronger future choices of exponents.
* **A.unconditional_moving_liouville_mobius** UnconditionalMain.lean:93–103 → **A.Community.harvest_moving_liouville_mobius** Community/HarvestAssembly.lean:88,96–100 → **A.moving_liouville_mobius_vs_arbitrary_multiplicative** E/Corollaries.lean:28,36–38 → **A.moving_liouville_mobius_of_rate** E/MixedLiouvilleMobius.lean:85. Unrestricted numbers, no z; positive log-power decay with small moving powers for h and l, not the above double-rough relative assertion.

## 3. The proof bodies really supply the harvest assumptions

Each entry below is a named declaration with body, not just an import. The proposition aliases in Community/HarvestStatements.lean are **types**, not proofs. The generic endpoint supplies the mod-5, MRT, trace bodies at UnconditionalMain:89–91; the Liouville endpoints additionally supply Coleman–VK at :102,117. None of the four propositions is a fixed-scale prime-pair claim.

1. **A.Community.CommunityModFiveThetaStmt** :28–34; **A.AntBridge.communityModFiveThetaStmt_proved** Community/AntBridge/ModFiveThetaBridge.lean:125–126 calls siegelWalfisz_thetaAP and siegelWalfisz at 1. There exist \(c,B>0\) so eventually for either the class 1 mod 5 or its complement the prime log sum through x differs from \(x/4\) or \(3x/4\), respectively, by \(\le Bx e^{-c\sqrt{\log x}}\). This is distribution of individual primes, not of prime values of p+2.
2. **A.Community.CommunityMRTShortExpStmt** :37–52; **A.Community.proved_mrt_short_exp_stmt** Community/MrtFullBridge.lean:20–21 → **Conjectures.Erdos.EpsMrtShortExponential** ../Vendor/GoldbachProofs/Conjectures/Erdos/EpsMrtShortExponential.lean:492–507, via BridgeCheck.bridge_from_mrt on **OAI.TwoPointCorrelations.mrtShortExponentialInput**, adjacent EpsMrtShortExponential/P056.lean:589. Some \(B>0\) works for \(10\le H'\le T\), any 1-bounded multiplicative f, any real \(\alpha\):
\[
 \int_0^T\Big|\sum_{\max(1,\lceil x\rceil)\le n\le\lfloor x+H'\rfloor}f(n)e(\alpha n)\Big|dx
 \le BH'T(e^{-M/20}+\log\log H'/\log H'+(\log T)^{-1/700}).
\]
Distance M runs through T with \(q\le\min((\log T)^{1/125},(\log H')^5)\), \(|t|\le T\). The L¹ average over x, fixed frequency, and unrestricted main scale are essential. There is no second shifted input here.
3. **A.Community.CommunityColemanVKStmt** :55–65; **A.AntBridge.communityColemanVKStmt_proved** Community/AntBridge/ColemanVKBridge.lean:780–782 uses norm_psiChar_siegelWalfisz at 1 and abs_psi_sub_id_le_exp. There exists \(B>0\) such that eventually for all \(q,\chi,t\) as in \(M^*\), if \(\chi\ne1\) or \(|t|\ge 2\log\log T\), then \(|\sum_{\exp((\log T)^{3/4})\le p\le T/2}\chi(p)p^{it}/p|\le B\). This high-frequency input and **A.proved_mertens_input** Community/MertensBridge.lean:22–27 (uses abs_mertens_two_sub_le) control distances, not a shifted correlation with genuine prime support.
4. **A.Community.CommunityOAI007WordwiseTraceStmt** :68–157; **A.Community.proved_oai007_wordwise_trace** Community/Oai007FullBridge.lean:21–22 → **Conjectures.Erdos.EpsOai007WordwiseTrace** ../Vendor/GoldbachProofs/Conjectures/Erdos/EpsOai007WordwiseTrace.lean:47,136 → **EpsOai007Trace.Graph.eventually_bound** (adjacent EpsOai007WordwiseTrace/TraceBound.lean:234). The conversion **A.Community.oai007Input_of_wordwiseTrace** Community/Oai007CutAndSiteBridge.lean:31–34 additionally uses oai007Input_of_community with proved_oai007_deleted_envelope :25 and proved_oai007_truncated_site_weight :21; see Community/GoldbachProofs/EpsOai007DeletedEnvelope.lean:362 and ../Vendor/GoldbachProofs/Conjectures/Erdos/EpsOai007TruncatedSiteWeight.lean:195.

Precisely for 4: some \(C_1,C_2>0\), all \(A\ge1000,\ A>C_1+20,\ W\ge10\), then eventually in L all \(T\ge\exp(L^A),1\le h\le L^{.01},1\le l\le e^L,b\in\mathbb Z\); \(1\le J\le\log L/(1200W)\) disjoint bands of primes \(1\bmod5\) with reciprocal mass in \([W,2W]\) each, \(L^{199/200}\le\log p\le\min(L,Y_i)\), \(\sum Y_i<2L\), and Q exactly the primes in \((L^{100},e^L]\) not \(1\bmod5\). All band and Q primes must be coprime to \(lh\). Choose d from one prime per band; pad by q formed from at most \(100\log L\) distinct Q primes. For each log-bin of width \(e^{-J}\) in :79–87, the paired length \(k=\lfloor L\rfloor\) signed nonbacktracking word matrices B of :131–149 (forward displacement hqd, unit and site tests exactly as there) satisfy
\[
 \sum_{i,i',w,v} \left|N^{-1}\sum_{t=0}^{N-1}
 B^w_t(i,i')\overline{B^v_t(i,i')}\right|
 \le [e^{4J}(C_2\sqrt W)^J]^{2k},\qquad N=\lfloor T e^{j e^{-J}}\rfloor.
\]
The sum of absolutes is **after** averaging the starting location, not a pointwise bound on the dyadic OR of fixed shifts. All labels have size \(\le e^L\le e^{(\log T)^{1/1000}}\); they cannot be required divisors on our .302-rough gate. There is no inference from this trace alone that the three uncentered R in §1 cancel at scale H.

### Evidence level

There are visible proof terms at the named bridges and endpoints. No claim that checking the text alone verifies a kernel judgement or proves the mathematics. 00 README.md:110–112 reports an earlier check at c0eb4c8; 00's VerifyAll.lean:33,37,42–44 contains axiom-print commands, not output for this pin. No project Lean, tactic, build or fetched audit script was executed.
