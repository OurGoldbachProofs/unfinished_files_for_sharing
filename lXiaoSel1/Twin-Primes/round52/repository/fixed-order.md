# R52 · Typical rows of fixed order, not just typical ordinary rows

**Paper deduction.** This uses the fixed-order modification in [few-tags, §§1–2](../../round50/repository/few-tags.md), including its changes to the proof of [Hughes v1](https://arxiv.org/html/2612.15815v1). The assertion for almost all ordinary d in [wide](../../round51/lead/wide.md) does not imply it: the proportion with any specified fixed number of prime factors tends to zero. Here \(\Omega\) counts with multiplicity.

## 1. Statements

Let \(L=\log Z,\ \ell=\log L,\ H=ZL^{-.04}\). Assume
\[
             \log D\le L^{.0009},\qquad
             \log\ell=o(\log\log D),\qquad D\longrightarrow\infty.       \tag{1}
\]
For instance \(D=\exp(L^\rho)\) with any fixed \(0<\rho\le .0009\) works. Below “almost all” means a proportion tending to one for **ordinary counting within the indicated layer** \(D<d\le 2D,\ \Omega(d)=K\); we can either restrict to odd d in advance or discard the even ones as exceptions.

* **K=8.** Almost all such d are odd and squarefree and simultaneously for \(s=\pm2,\ Q\le L^{.001},\ (r,Q)=(dr+s,Q)=1\), and every \((U,V]\subset(Z,2Z]\) of length at least H, satisfy
\[
 \#\{q\text{ prime}: U<dq\le V,\ q\equiv r\bmod Q,\ dq+s\text{ prime}\}
 =\left(1+O(L^{-.01})\right)\frac{\mathfrak S(dQ)}{\varphi(Q)}
       \int_{U/d}^{V/d}\frac{dt}{\log t\,\log(dt+s)},                   \tag{2}
\]
where \(\mathfrak S(k)=2\prod_{p>2}(1-(p-1)^{-2})\prod_{p>2,\ p\mid k}(p-1)/(p-2)\).
* **K=10.** Fix \(0<c<1/2\). Almost all such d are odd and squarefree and admit a family of primes r with \(\sum_r1/r\gg_c1\). At each \(a=dr\), for each sign \(s=\pm2\), one can take \(\gg_c H/(aL^2)\) prime partners y with
\[
 Z^c<a,y<Z^{1-c},\quad y\nmid a,\quad
 ay,ay+s\in(Z,Z+H),\qquad ay+s\text{ prime}.                         \tag{3}
\]
The \(a\)'s are squarefree of order eleven and the inputs may be taken distinct across the family for each sign. In particular using all disjoint dyads in \([\exp(L^{.0004}),\exp(L^{.0009})]\) gives
\[
         \sum_a1/a\gg_c\ell^{10},\qquad
         \#\{\text{distinct inputs per sign}\}\gg_c H\ell^{10}/L^2 .      \tag{4}
\]
No equation here requires both signs for a common partner. In particular the inputs are composite, not twins.

For **either** K, without the second condition in (1), we also obtain \(\gg D/\log D\) successful d provided \(L^{C_*}\le D\le\exp(L^{.0009})\) for a sufficiently large absolute fixed \(C_*\). This includes \(D=L^C\) for each fixed \(C\ge C_*\); we do **not** assert almost all in that case.

## 2. Log-power starts and coverage of the layer

The only change needed in [few-tags, (1)](../../round50/repository/few-tags.md) is that the first band may start at \(e^{w_1}\ge L^{2M_0}\) rather than beyond all powers of L. Here \(M_0,B_0\) may be chosen as in [ordinary, §§2–3](../../round50/lead/ordinary.md) for precision multiplier 1, increasing \(M_0\) as necessary. This observation concerns the error inputs only; **not** the growing-slot Schur gain of ordinary, which is unavailable at fixed order.

For detail, at analytic scales \(x\asymp Z\) put \(L_x=\log x,\ \mathfrak f=L_x^{M_0},\ w=L_x^{B_0}\). The Type I inequalities there hold with \(\mathfrak f\) this small, the same \(U=x^{1/5}\), and \(Z_*=\exp(L_x^{.999})\): the Rankin decay still has exponent \(\gg L_x^{.001}\). Use \(A_0=4000\) in the kernel and the major estimates there with target \(10^6\), hence only the finite log threshold in Hughes Lemma 34; the two costs from freezing all but one slot use \(1/V_1\le L_x^{.001}\). In the register argument of few-tags the clean exponent only improves with \(A_0\). For nonempty excitations the auxiliary inverse powers of \(\mathfrak f\) in the fixed-K proof need only beat \(L_x^{-20000}\), as do the rejected-root and collision costs *before* the \(L_x^{3A_0+1000}\) losses of ordinary §3. To see explicitly why finite starts suffice, the first bad measure is \(\ll_K(J+1)^K Y^{-1/2}\) with \(Y\ge\mathfrak f^K/4\); the second slope test and its Schur loss use fixed positive inverse powers of the largest excited start, after at most \(O_K((J+1)^K (KR)^K)\) choices (the other starts contribute at most \(2/15\) of its log). The comparison term has the full excited product saving. All comparison, collision and common-prime absolute estimates use \(V^{-2}\le L_x^{.02}\), \(4^K=O(1)\). Alternatively one can simply enlarge \(M_0\) to absorb the finitely many losses at K=8 and 10. Keep \(j=.98,\ r_*=.986,\ \vartheta=.002\); the path budget and state cost in few-tags use only the upper band bound. This verifies the claimed finite-start patch. For (1) alone one can avoid even this patch by using the starting log \(\ell^2\) below.

Write \(T=\log\log D\). Use complete logarithmic bands with starts \(w_i=2^i w_{\rm base}\), i nonnegative, ending at the first band whose upper endpoint reaches \(2D\); use \(w_{\rm base}=2M_0\ell\), or \(\ell^2\) in (1). Select K bands with indices differing pairwise by at least four. Each product has its unique ordered set of occupied bands. The number of choices is \(O_K((1+T)^K)\); the upper endpoint in log scale is \(<2\log(2D)\), so each set meets the few-tags size assumptions including the first-band upper bound. Use all primes in each selected band, \(V_i=\log 2+o(1)\), applying the actual restriction \(D<d\le2D\) and any extra masks in \(\xi(d)\).

For clarity we count the coverage without a uniform-in-K theorem. The number of integers of order K in this dyad is \(\asymp_K D T^{K-1}/\log D\). Indeed write \(d=p b\) with p its largest prime, so \(p>D^{1/K}\) and for each b the p-count is \(\ll_K D/(b\log D)\). Sum reciprocals on ordered tuples of \(K-1\) primes at most \(2D\) for the upper bound. For the lower bound use distinct primes up to \(D^{1/(4K)}\) in the tuple, discard repetitions by \(\sum_p p^{-2}<\infty\), divide by \((K-1)!\), and apply the prime number theorem to \(D/b<p\le2D/b\). Constants are uniform as \(D\to\infty\).

The number missed under (1) is
\[
   \ll_K \frac{D}{\log D}T^{K-2}\big(1+\log w_{\rm base}\big)
       =o(DT^{K-1}/\log D).
\]
For a prime below the start in b use Mertens. Two factors of b in equal or nearby bands have joint reciprocal cost \(O(1+T)\) instead of \(O((1+T)^2)\). If one factor of b is within three band indices of the largest p, it is at least \(D^{1/(16K)}\), again a bounded reciprocal cost. These exclusions include every repetition and the prime 2.

For the last, weaker assertion of §1 use just one separated family: take final start \(2\log D/3\), preceded by \(K-1\) starts decreasing successively by a factor of 16. For \(C_*\) large all starts meet the finite-start threshold. The lower products b are bounded by \(D^{4/45}\), the terminal interval \((D/b,2D/b]\) lies wholly in its band for large D, and \(\sum_b1/b\asymp1\), giving \(\gg D/\log D\) rows. These are selected bands, not necessarily part of the previous cover.

## 3. Eight selected factors

Fix one K-tuple of bands. In the chunk argument of few-tags §3 use only the groups meeting this particular dyad, so \(O(L^{.08})\) groups for d and \(O(L^{.06})\) chunks in \([Z,2Z]\). Apply (1) there to both common q intervals, now retaining the congruence \(q\equiv r\bmod Q\) in \(\gamma\) and the admissibility restriction in \(\xi\). The original support bound with \(\delta=1.06\) is sufficient; no saving from Q is needed. For each d and either q interval I the model is
\[
 \sum_{q\in I,\ q\text{ prime},\ q\equiv r\bmod Q}\Lambda_w(dq+s)
  =\frac{\mathfrak S(dQ)}{\varphi(Q)}\int_I\frac{dt}{\log t}
       +O((Z/D)L^{-10}).
\]
Indeed the moduli in the Bonferroni truncations are Q times squarefree products coprime to \(2dQ\); each occurs once per truncation. Prime Bombieri–Vinogradov with maximum over endpoints and classes and the absolutely convergent local tail give the stated error exactly as in [wide §5](../../round51/lead/wide.md). This is a rowwise model calculation and does not use growing k. Proper powers in the actual output cost \(O(\sqrt ZL^2)\) per row and test.

Give each row weight \(1/d\), divide each absolute log-weight discrepancy by \(ZL^{-1.06}/(d\varphi(Q))\), and sum over both tests, both signs, groups, chunks and admissible progressions. The total is
\[
 \ll L^{1+.001+.53-1.70+.08+.06+.003}=L^{-.026},
\]
where \(\sum_{Q\le L^{.001}}\varphi(Q)^2\ll L^{.003}\) pays both enumeration and normalization. The separate model and power errors are smaller. Summing over all band choices gives at most \(L^{-.026+o(1)}\). Markov at \(L^{-.01}\) discards at most \(D L^{-.016+o(1)}=o(D/\log D)\) rows. Outside this set every chunk obeys the claimed tolerance: the common-interval price differs by relative \(O(L^{-.02})\), and the log weight by relative \(O(L^{-1})\) from L. Bracketing arbitrary intervals by unions of full chunks costs relative \(O(L^{-.02})\), proving (2). This argument bounds the analytic exceptions, separate from coverage of the bands.

## 4. Ten selected factors

Use [harmonic §§2–3](../../round49/lead/harmonic.md) at \(x_H=Z+H/3,\ \Delta=(\log x_H)^{-.04}/100\), with the choice of \(t,W,S_W\) there for this c. One change is needed to avoid imposing residue restrictions on d. For each unit class \(d\equiv d_0\bmod W\) in turn, take the p-cell classes \(u=\pm1\) and q-cell classes \(d_0^{-1}v,\ v=\pm1\); test \(dpq-2uv\). All selected small factors exceed W, so d is a unit. Now \(dpq-2uv\equiv-uv\bmod W\), giving exactly the same complete local term \(S_W\), and both classes at either end have opposite signs against the two cells at the other end. The weighted model proof conditional on p and the arbitrary-subset price apply without change: the chosen classes are units satisfying the complete local condition, and \(G(d)=1+o(1)\) uniformly since K is fixed and the least factor tends to infinity. More explicitly [R51b §3](../../round51/correlation/harmonic-growth.md) uses \(S_W G(d)\) for this calculation: the full local sum for W depends only on avoiding the forbidden root at every W prime, while the omitted tails use absolute squares and are independent of the particular unit classes.

Use the same \(P\)-cells as harmonic §2 and \(Q_P=x_H/(C P)\) for d in a group \(C<d\le C(1+\Delta)\). For each class and each P the phase test of few-tags §4 has \(\delta=2.08\); there are now only \(O(L^{.04})\) groups. Consequently, writing
\[
 z_{uv}(d,P)=\frac{L}{S_WG(d)}
   \Pr_{p,q}(dpq-2uv\text{ prime}),
\]
with uniform independently chosen primes in the specified class cells, the total over covered d of \(d^{-1}\mathbb E_P\sum_{u,v}|z_{uv}(d,P)-1|\) is at most
\[
 L^{1+.001+1.04-2.19+.04+o(1)} + O(1/L)
      \ll L^{-.109+o(1)} .
\]
Here the \(L^{o(1)}\) includes the number of band tuples and the fixed W. The model costs more than ten inverse log powers after including \(G(d)\), with the proper-power error negligible; the displayed \(O(1/L)\) also permits the change of log weights. The average in P, **not a sum**, suffices.

Except for \(O(D L^{-.08+o(1)})=o(D/\log D)\) covered rows, this average is \(O(L^{-.029})\). For each retained d, at least half its P-cells therefore have all four normalized scores \(1+o(1)\). For each such cell use the four-color contradiction of harmonic §3, choosing one successful vertex class on one side only. Its contribution to \(\sum_r1/r\) is \(\gg_c\Delta/L\); there are \(\gg_c L/\Delta\) good P-cells. This proves (3). Factorization recovers d as the product of the ten small prime factors; the separated p,q scales then recover P from the smaller power-size prime. When considering a alone, the selected r determines its own side and hence P as well, since the Q cells are disjoint in reverse order at this d. This gives the stated distinctness also across disjoint d-dyads.

Finally, in the range of (4), \(T\asymp\ell\) uniformly. Sum the dyadic lower bounds \(\gg_c\ell^9/\log D\) for \(\sum_{d,r}1/(dr)\) over dyads \(D=2^j\) wholly inside that range. The reciprocal j sum is \(\gg\ell\), proving (4). The fixed order of a distinguishes this from the larger mass in [harmonic-endpoint](../../round51/correlation/harmonic-endpoint.md), where its order grows.
