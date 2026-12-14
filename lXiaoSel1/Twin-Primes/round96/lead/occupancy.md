# R96c · Least-prime occupancy and a clipped semiprime test

**Scope.** Same fixed sign \(h\in\{2,-2\}\) and dyad as [R96a](quantile.md) and [R96b](third.md). Paper proof with those inputs. The new test needs **no counts of rough cofactors or high triples**. It uses just the semiprime counts already entering the unpaid term, disaggregated by the actual prime, rather than assigning one fraction to a whole exponent cell. The residual itself still contains low triples. No positive twin lower bound and no claim of priority.

## 1. Statement

Use the exact \(H,[f],F,B,V_j,W\) of R96a §1; in particular \(H=\mathfrak S_2 X/\log^2 X,\ [f]=H^{-1}\sum_{X<n\le2X}f(n)1_{\mathbb P}(n+h)\), and \(W=V_2-V_2((.182,.206])+V_3((0,.182])\). Put \(W_0=W,\ W_c=W-V_2((0,c])-V_3((0,c])\) for \(c=1/75\). For each prime p with \(v=\log_Xp\in J=(.206,.25]\), write
\[
 M_p=[1_{\{n=pq,\ q\ {\rm prime}\}}],\quad
 \sigma_p=\frac1{(p-1)(1-v)},\quad m_p=M_p/\sigma_p,\quad
 L_v=\log\frac{1-2v}v,\quad k_v=4-P_3(v)-O_3(v).
\]
Here \(P_3,O_3\) are *deterministic* receipts of R96b §3. In the whole argument they may both be set to zero, giving \(k_v=4\). Define the simple test
\[
 T_X=\sum_{p}8v^2\sigma_p(m_p-k_v+3.233L_v)_+.
                                                                    \tag{1}
\]
For example, with no receipts and \(m_p=1\), the positive part is active precisely for \(v<(2+\exp(3/3.233))^{-1}\simeq .220786\). This is not an assertion that \(m_p=1\). In \(W_c-T_X\) the semiprime slope changes in *occupancy*, up to negligible normalization errors: at each fixed v it is \(4v(1-v)\) up to the row threshold and \(4v(1-3v)\) above it.

There is a stronger correction \(G_X^*\ge (T_X-\Delta_0)_+\), specified in §2 and requiring only the same observations, such that
\[
 \liminf_X (B+W_c-G_X^*)>A_c .
                                                                    \tag{2}
\]
Use one row of the table; each minus column additionally assumes R93r-A (1) as used in R96a §4. Entries are rounded down. Define
\(\Delta_0=.000170267201150,\ \Delta_1=.000249463880492\).

|total lower input| c | \(A_c\) either sign | \(A_c\) minus | either sign, subtract \(T_X\) with no allowance | minus, subtract \(T_X\) with no allowance |
|---|---:|---:|---:|---:|---:|
|LD31|0|2.80958783|2.80985963|2.80941756|2.80968936|
|LD35, LD33 front|1/75|2.76972482|2.76999662|2.76955455|2.76982635|
|LD35, M|1/75|2.77195166|2.77222346|2.77178139|2.77205319|
|LD35, I|1/75|2.77437783|2.77464963|2.77420757|2.77447937|
|LD35, II|1/75|2.77924792|2.77951972|2.77907765|2.77934945|

The last two columns come from subtracting \(\Delta_0\) **before** rounding. The [LD35](../long-divisors/cube.md) inputs use either LD33 or one of [R96-L1](../literature/two-sides.md)'s M (Maynard), I or II (Li v2 preprint), not their sum. No increase in the true empty-correction floor is being attributed to (1) itself.

## 2. The occupancy lemma

Here is a general device: if a family of nonnegative rows has, with summable positive errors, both a total cap \(b_j\) and upper tail envelopes \(\varphi_j(t)\) at each fixed height, the integrated cost uses the *minimum* of the two at every height. Relative to the tail bound it returns \(\int\sum_j(\varphi_j(t)-b_j)_+dt\). Indeed \(\min(\varphi,b)=\varphi-(\varphi-b)_+\), and for the actual tail \(C\),
\[
 C\le\min(\varphi,b)+(C-\varphi)_++(C-b)_+.
\]
On a bounded height interval with uniformly bounded total mass, dominated convergence applies to the integrated errors; a finite grid followed by refinement gives the same result for monotone tails. With fixed caps and nonincreasing right-continuous positive tail envelopes tending to zero at the upper endpoint, this is sharp as a problem about nonnegative measures: the truncated tail itself is such a tail (equivalently keep the heaviest \(b_j\) units of the envelope, splitting any final atom). This last sharpness does not assert realizability by primes.

Use ordered triple coordinates \(x\le y\le z,\ x+y+z=1\), \(d\tau=dx\,dy/(xyz)\). On \(x=v\in J\) put
\[
 r=\log(z/y),\quad y=(1-v)/(1+e^r),\quad 0\le r\le L_v,\qquad
 D(v,r)=8vy-2(1-2z)_+^2 .
\]
Then \(d\tau=d\xi(v)dr\) (absolute Jacobian), \(d\xi=dv/(v(1-v))\). D decreases from \(U_v=4v-6v^2\) to \(8v^2\). Indeed its y derivative is \(8v\) for \(z\ge1/2\) and \(8(z-y)\) otherwise. The corresponding semiprime weight is \(D_2(v)=4v(1-v)=U_v+2v^2\). As in R96a replacing \(\log_n\) by \(\log_X\) on these compact layers costs \(o(1)\); for the third coordinate take \(z=1-v-y\) in the limiting formulas.

Use \(\kappa_0,\kappa_1\) of R96a §4 on the **same** triangle: 0 unmarked, 1 with arbitrary bounded coefficient on the least prime, so \(\kappa_1\ge\kappa_0\). For \(0\le t\le2/3\), put
\[
 \Phi_v(t)=\int_0^{L_v}1_{D(v,r)>t}\kappa_1(v,y)\,dr,\qquad
 Z_p(t)=\sigma_p(m_p-k_v+\Phi_v(t))_+.
\]
Both \(\Phi\) and the integrals below are deterministic functions before the one observation \(M_p\) per p. Each superlevel set is an initial interval in r, so \(\Phi\) is a finite weighted log sum, not a new asymptotic correlation input. Use bins \(E_i=(i/R,(i+1)/R]\), \(R=18000,\ 3708\le i<4500\). With \(\int_{E_i}\) indicating \(x\in E_i\) in the triangle, define
\[
 \Delta_i(t)=\int_{E_i}1_{D>t}(\kappa_1-\kappa_0)d\tau,\qquad
 G_X=\sum_i\int_0^{2/3}
       \left(\sum_{p:v\in E_i} Z_p(t)-\Delta_i(t)\right)_+dt .          \tag{3}
\]
One harmless convention is to set \(Z_p(t)=0\) for \(t\ge U_v\); either choice changes (3) by \(o(1)\) as shown next.

Let \(C_p(t)\) count squarefree triples of least prime p in bracket units with \(D>t\). The finite-X boundary \(y>(1-v)/2\) is discarded at cost \(o(1)\) by the compact cap, not used as an extra saving. These rows and the semiprimes occupy **different** positions in the same rough count \(N_{p,3}\) since every remaining prime exceeds \(X^{(1-v)/6}\). Thus R96b (2) gives
\[
 \sum_p(C_p(0)+M_p-k_v\sigma_p)_+=o(1).
\]
This also controls the conventions when \(m_p>k_v\). For each fixed t,
\[
 \sum_p(C_p(t)-\Phi_v(t)\sigma_p)_+=o(1).
\]
This is R96a §§3–4 with x marked, restricting to the least coordinate, and cutting by \(D>t\). Such level boundaries are null, by strict monotonicity in the interior in r. Fixed interior boxes, the arbitrary coefficient selecting positive deviations on p, then the all-ones boundary cap and box refinement, justify the assertion without treating p as a Siegel–Walfisz axis. PNT on the two other axes gives the conditional integral in r, with no second incidence. All signs remain fixed.

Apply the lemma with \(b_p=k_v\sigma_p-M_p\); its negative part has negligible total, or use the displayed elementary inequality directly. For each fixed t and bin the marked cap and PNT give
\[
 \sum_{p:v\in E_i}(C_p(t)+Z_p(t))\le\int_{E_i}1_{D>t}\kappa_1\,d\tau+o(1).
\]
The all-ones unmarked estimate also gives the same inequality **without** \(Z_p\) and with \(\kappa_0\). Taking the smaller cost proves exactly the positive part in (3). The sums are uniformly bounded for large X by the two total caps and \(\sum_p\sigma_p=O(1)\); apply dominated convergence to the excess above zero, for the finite list of bins. Consequently
\[
 V_3(J)+G_X\le\int_{x\in J}D\,\kappa_0\,d\tau+o(1).                    \tag{4}
\]
This replaces only that sector of R96a §4 for empty S. Neither the low bill .371881891 nor the \(x>2/7\) source changes. This already yields (2) for the unrefined correction with the original unmarked cap .66913022357346 or .66885842356613 subtracted from the indicated lower input along with the low bill.

Writing \(Z_X=\sum_p\int_0^{U_v} Z_p(t)\,dt\), we also have \(G_X\ge Z_X-\Delta_1\) by §4. In terms of semiprimes, \(D_2(v)M_p-\int_0^{U_v} Z_p(t)dt\) equals
\[
 2v^2 M_p+\sigma_p\int_0^{U_v}\min(m_p,k_v-\Phi_v(t))\,dt.
\]
Thus the upper layers lower the eventual slope to \(2v^2\); no cutoff on prime observations is assumed. For the simpler (1), restrict the integrated **net** in (3) to heights \(t<8x^2\). These depend on x, so use the following convention throughout: split both the marked and unmarked bounds at **each** fixed t into \(8x^2>t\) and its complement. The new cuts depend only on x and have null boundaries. In (3) take the sum of the two positive parts computed with their respective p and integral restrictions, rather than a single positive part. Call this refinement \(G_X^*\); it is at least (3). On the first piece \(\Phi_v(t)=\Phi_v(0)\ge3.233L_v\) by §4. Its total allowance is at most \(\Delta_0\). This proves (2) and \(G_X^*\ge(T_X-\Delta_0)_+\). Equivalently keep the original definition (3) and replace the correction in (2) by \(\max(G_X,(T_X-\Delta_0)_+)\); both quantities have been proved simultaneously.

## 3. Optional simultaneous selection, without duplicate charging

The preceding test can stop at (1) or (3), with no other observations. To recover both of the old tests as special cases, permit also the earlier rough measurements. In R96a's notation let \(S\subset I\) range over the same unions of its 274 cells; write \(\lambda(v)=4\alpha v(1-v)\). Set
\[
 U_p^{\rm ext}=N'_{p,3}-C_p(0),\qquad
 D^\sharp(S)=D(S)+\sum_{v\in S}\int_0^{\lambda(v)}
 \big[\max\{U_p^{\rm ext},(4-\Phi_v(t))\sigma_p\}-M_p\big]\,dt.
\]
Discarded boundary triples are included in the extras, so this is at least \(D'(S)\) of R96b (7) up to negligible boundary errors. In the refined (3), intersect all p sums and integrals with \(x\notin S\) (for p use x=v) and call the result \(G^*_{S^c}\). Keep \(L(\nu'_S)\) and \(\eta\) from R96b §4. In place of \(G_X^*\) in (2) we may take
\[
 \max_S\left\{D^\sharp(S)+
       \max\big(G^*_{S^c},L(\nu'_S)-\eta\big)\right\}.                \tag{5}
\]
There is no implied addition of the two competing terms on the same unselected triples.

Indeed on \(x\in S\) and \(t<\lambda(v)\), the rough and marked inequalities give \(C_p(t)+\max\{U_p^{\rm ext},(4-\Phi_v(t))\sigma_p\}\le4\sigma_p\) with integrated, summable positive error. The \(M_p\) in the correction is exactly canceled by \(\alpha V_2(S)\), up to \(o(1)\). Charge the remaining \((D-\lambda)_+\) weight as in R96a, recovering precisely the old tariff \(t_i\) for each selected cell. The unselected weight uses either the restricted (4) or the R96b incidence estimate. The endpoint of the last partially selected cell lies on one more fixed face, and there are only finitely many choices. This proves (5), including joint selection after observation; overlapping extras are kept on the left of their own inequalities, not subtracted as independent fixed savings. Empty S recovers §2.

## 4. Directed arithmetic and a diagnostic

Run **py -3 -B round96/lead/crowd96.py --rows**, optionally with **--table**. It pins the two R96 inputs; comparing the file hashes is not a replay of their independent meshes. The current mesh has 792 rows and 2,250,864 full cells.

* Let \(i,j\), \(k=R-i-j\) and signed \(\omega^1\) be as in R96a §4. Denote \(10^{15}\) by N. For each i, bound the loss in \(\Phi_v(0)\) from \(K L_v\) by the sum over retained cells of
\[
 N^{-1}\left(\left\lceil\frac{a}{j}\right\rceil+
                   \left\lceil\frac{a}{k-2}\right\rceil\right),\quad
 a=N(\omega^1)_+ .
\]
Indeed \(|dr|=(1/y+1/z)dy\); on omitted cells the discount is nonpositive. Divide by the lower \(L_{(i+1)/R}\); the maximum is \(<.007313<K-3.233\). Use the log ratio with variable \((R-3i)/(R-i)\) in the atanh series through power 21, lower rounding at N, and bound the upper tail by twice the 23rd power divided by \(23(1-a_0^2)\) where \(a_0\) is that variable.
* To bound \(\int_{x\in J}w(\kappa_1-\kappa_0)d\tau\), use \(w=8x^2\) or \(D\). Round up \(N(\omega^0-\omega^1)R/(ij(k-2))\) first, then multiply by the upper weights at scale \(10^6\) and again round up. Upper weights before rounding are
\[
 \frac{8(i+1)^2}{R^2},\qquad
 \frac{\min(4(i+1)R-6(i+1)^2,\,8(i+1)(j+1)-2(R-2k)_+^2)}{R^2}
\]
respectively. Omitted cells can cost only at \(j\ge.375R\) as in R96a; use their full upper mass with \(10/3-K\), then the first weight or the upper \(U_{(i+1)/R}\). The resulting cost numerators are 170267201150 and 249463880492 over N, i.e. \(\Delta_0,\Delta_1\). Before multiplication by R, scaled rates are under \(2\cdot10^{14}\); mass integers after division are below \(10^8\), and row sums and the scaled weights fit signed 64-bit. Row digest 805ab2d68478242c2967757efb869c65aa670a2723749d94ec406ac24fb3d752.
* **Actual finite support check only**, \(X=2^{24}\). The eight primes in J are 31,37,41,43,47,53,59,61 by integer powers. The numerators \(H M_p\), counted by sieving q and \(pq+h\), are respectively (3149,2706,2454,2317,2099,1952,1728,1684) for +2 and (3218,2677,2454,2319,2192,1916,1745,1726) for −2. No asymptotic error estimate is inferred from this check.
* **Not prime observations.** Compare two hypothetical inputs with the same limiting mass on every fixed subinterval of J: \(m_p=1\) throughout, or alternating \(m_p=2,0\) on consecutive primes. The masses agree by PNT and the alternating-sum bound (the weights \(\sigma_p\) decrease for large X). With \(k_v=4\), limits of (1) in these two cases are the integrals
\[
 \int_J \frac{8f v}{1-v}(m-4+3.233L_v)_+\,dv,\quad
        (m,f)=(1,1),(2,1/2).
\]
Using v-endpoints on the increasing factor and opposite endpoints on the decreasing factor, the first lies in \([.00613819,.00618739]\), the second in \([.04101683,.04110552]\). This witnesses a distinction unavailable from weak interval limits of the semiprime masses alone. Even the all-2 stress gives only about .082 in (1), far from a parity resolution. Bounding any one of the **actual** corrected residuals above by its own sufficient threshold along a subsequence remains open.
