# R65 · How often must a one-slot selector read the hidden count?

**Paper deduction and a separate finite obstruction.** The arithmetic direction uses [R64 adaptive-one](../../round64/correlation/adaptive-one.md), with exactly its scope and printed Hughes input. The finite construction tests the strength of certain estimates, not the law of primes. It is not a proof of any obstruction for genuine primes.

## 1. A protocol with rare private reads

Keep all notation in R64, in particular \(0<\alpha<\theta<1/2,\ s=(\theta-\alpha)\log\log X,\ \epsilon=e^{-s}\) and \(A=4K+2\), where K is fixed. Use the same visible data, including the entire T, and the same uniform rule in the independent baseline. For any fixed
\[
                 0<\xi<\xi_0=\frac{1}{2(A+1)},\qquad
                 \eta=\exp(-s^\xi),
\]
the simultaneous conclusions (1) there still hold when the real selector has the following restrictions.

* It first reads **only** \(B,T\) and uses a private coin with probability \(p_{bt}\le\eta\) to request \(J\bmod12\). Without a request it uses the uniform active-index rule. No register except this one residue is requested, even on a positive coin flip. The request and the coin are not disclosed.
* Averaged over the true law, \(\Pr(\mathrm{request})\le \epsilon(1+s)^{O_K(1)}\). The output index I conditional on \(B,T,J\) has every allowed probability within a factor \(1\pm\eta\) of uniform. In natural log units, writing \(Q_{bt}\) for the uniform rule, one even has
\[
        I(I;J\mid B,T)\le
        \mathbb E\,D_{\rm KL}(\mathcal L(I\mid B,T,J)\Vert Q_{BT})
                  =o(\epsilon\eta^2).                                \tag{1}
\]
On failure use a fixed null index. A joint law on \((B,T,J)\) with *exactly the same* first two coordinates need not have the same conditional small cost if the count law changes.

We use a probabilistic selector throughout. Freezing all random choices as in R64 is **not** asserted to preserve this protocol. It is not a selector depending on \(B,T\) alone. In §§3–4 we explain the difficulty of getting the latter by the projection and second-moment bounds alone.

## 2. Proof of the arithmetic assertion

Use uniform deletion outside successful blocks with
\[
       R=\lfloor5s^\xi\rfloor<r\le s+\log J_*+1,\qquad
       J_*=\left\lceil\frac{10(A+10)\log(2+s)}
                                   {\log\log(10+s)}\right\rceil .      \tag{2}
\]
The high-failure bound in R64 (5) still works for this upper cutoff: an omitted block above it has \(J>J_*/2\), and
\((1+s)^A\sum_{k>J_*/2}C_K^k/k!=o(1)\). The small-r uniform deletion term is
\(O_K(\epsilon(1+R)^{A+1}/\sqrt M)+o(\epsilon)=o(\epsilon)\) by the choice of \(\xi\). The upper floor propagation in R64 §4 now needs to go only to \(x\ll J_*\), giving a reciprocal floor \(1/a_r\le (1+s)^{O_K(1)}\). For every j, on the union of retained blocks,
\[
 \sum_r\int_{\mathcal A_r}(a_r-g_j)_+d\mu=o(\epsilon),\qquad
 \sum_r\int_{\mathcal A_r}|D_j|^2/a_r\,d\mu=o(\epsilon\eta^3).          \tag{3}
\]
Here and below restrict all such integrals to the stated blocks. These follow from R64 (12),(6) since \(\exp(-R)\) wins against every fixed power of \(1+s\) times \(\eta^3\) in the sense \((1+s)^C e^{-R}=o(\eta^3)\).

Fix j. Use the notation of R64 (10)–(11), with
\(F_1=f_j,\ G_1=g_j,\ z=e_j+D_0,\ F_1=G_1+z+D_1\), and
\(c_i=P_S\psi-E_i\psi\). With an overline for the index average,
\[
 \overline c=0,\qquad
 \int\big(|D_1|^2+\overline{|c|^2}\big)/a_r\,d\mu=o(\epsilon\eta^3),
 \qquad \int |z|d\mu=o(\epsilon).
\]
Use the corrected, not yet divided densities
\[
    d_i=F_1+l_i-\overline l,\qquad
    l_i=\max(-\eta F_1/2,\min(c_i,\eta F_1/2)).
\]
They have average \(F_1\) and lie between \((1\pm\eta)F_1\). We claim
\[
 \int\overline{|d_i-F_1-c_i|}d\mu=o(\epsilon),\qquad
 \int\overline{(d_i-F_1)^2}/F_1\,d\mu=o(\epsilon\eta^2),              \tag{4}
\]
taking zero at zero denominators in the second integral.

Indeed, on \(F_1<a_r/2\), we have
\(a_r\le2((a_r-G_1)_++|z|+|D_1|)\), so
\[
          \int_{F_1<a_r/2}a_r\,d\mu=o(\epsilon)
\]
by (3) and \(2|D_1|\le a_r/2+2|D_1|^2/a_r\). On this exceptional set the absolute clipping cost is bounded by twice the integral of \(\overline{|c|}\), which is \(o(\epsilon)\) by weighted Cauchy–Schwarz; the quadratic cost is bounded by \(\eta^2\int F_1=o(\epsilon\eta^2)\) there. Elsewhere the absolute cost is at most \(8\overline{|c|^2}/(\eta a_r)\) pointwise and the quadratic cost at most \(2\overline{|c|^2}/a_r\). This proves (4).

The probabilities \(d_i/(|S|F_1)\) may thus replace the proposed assignments in R64 (11), preserving the table comparison. At any \((b,t,j)\) with \(F_1=0\) set the adjustment to zero. Apply the same probabilities to \(J=0\) as for \(J>0,\ J\equiv0\bmod12\); this has no effect on the costs because its visible support is separated. In fact such input blocks lie entirely outside (2), as \(|y|\ll1/W\). The inequality \(\log v\le v-1\) bounds the true conditional divergence by the quadratic term in (4), proving (1) after the usual change from log weight to uniform (the pointwise bound is \(O(\eta^2)\)). The first inequality in (1) is the conditional chain rule.

To implement the probabilities define \(p_{bt}=\max_{i,j}|d_i/F_1-1|\), using all twelve residue tables, with the convention above. These are functions of the **unconditioned input pair**, computed from the known table of laws, not by reading the input J. With probability \(1-p_{bt}\) draw uniformly, otherwise ask for the residue and use probabilities
\[
          \frac{1+(d_i/F_1-1)/p_{bt}}{|S|}.
\]
This is nonnegative and gives the required mixture. To bound the mean request rate note that the union over j of the bad sets \(F_1<a_r/2\) has \(\mu\)-mass at most \(\epsilon(1+s)^{O_K(1)}\) by the reciprocal floor bound. On its complement use
\[
 p_{bt}\le 4\max_j a_r^{-1}\max_i |c_i|.
\]
On each retained slab the integral of \(\max_i|c_i|\) for a given j is bounded by \(O(\sqrt{M\mu(\mathcal A_r)}\|D_j\|_{2,\mathcal A_r})\), by Cauchy–Schwarz and the blockwise inverse bound. Thus (6) of R64 gives
\(\int p_{bt}d\mu\le\epsilon(1+s)^{O_K(1)}\). To replace \(\mu\) by the true table, its density summed over j differs in absolute mass from a bounded density by at most \(\epsilon(1+s)^{O_K(1)}\): use (12),(3) of R64 and the whole high-failure price, and the bounded total Poisson density. This proves the asserted mean rate, including the \(O(1/L)\) conversion. The selection receipt is exactly the one in R64, not the internal coin or request indicator.

## 3. The exact missing condition for a B,T-only parity rule

For this section consider only the intrinsic parity cost. The following criterion is valid for *any* finite genuine law. At each full visible input \(x=(b,t)\) put
\[
  d_x=\Pr(x,\ J\text{ even})-\Pr(x,\ J\text{ odd}).
\]
Build a bipartite graph with positive and negative vertices according to \(d_x\). Connect a positive and a negative vertex when they can make the **same** visible output, including the receipt (or both null outputs). Let \(M_*\) be the maximum flow matching the positive and negative masses, with capacities \(|d_x|\) on the vertices. Then the best possible intrinsic cost among randomized selectors that read only x is
\[
            \inf D_2^{\rm own}
              =\frac12\left(\sum_x|d_x|-2M_*\right).                  \tag{5}
\]
Indeed any such selector splits each signed mass among eligible receipts without changing its sign. Any cancellation made at one receipt is a feasible matching on its positive and negative contributors, so cannot exceed the indicated maximum. Conversely assign the matched pieces to any common receipts and place leftovers at arbitrary eligible outputs, using splitting probabilities proportional to the matched amounts. This realizes the maximum. Real randomization, not a deterministic policy, is allowed in (5).

Equivalently the unmatched positive mass is
\[
  \sup_{\mathcal A\subset\{x:d_x>0\}}
     \left(\sum_{x\in\mathcal A}d_x-\sum_{y\in N(\mathcal A)}|d_y|\right)
\]
by the finite capacitated minimum cut, with an analogous expression of opposite sign. Here \(N(\mathcal A)\) is the **union**, not a sum over adjacent fibers. For the true setup the total signed mass is \(o(\epsilon)\) by the C-list law and the Poisson characteristic \(e^{-2s}\). Thus a uniform bound \(\le(1+o(1))\epsilon\) for this supremum on the actual signed masses is precisely the outstanding upper estimate for a B,T-only own parity rule at sharp cost. It needs joint information about the **sign neighborhoods** of rows, not just their average over fixed slots. This criterion does not by itself settle several residues at once or the independent-fabrication comparison.

## 4. A projection-level obstruction, including factorized tests

Here is a separate sequence of finite experiments, not a law of integers. It explains why the inequalities of R64 used in §2 alone cannot yield a blind rule. It even matches the stretched-exponent threshold of that argument. Fix any \(\xi'>\xi_0\) and choose
\(\xi_0<\lambda<\min(1/2,\xi')\). Let \(s\to\infty,\ \epsilon=e^{-s},\ m=\lceil s\rceil\) (m is now a dimension), \(R_0=\lfloor s^\lambda\rfloor\). For each integer \(R_0\le r\le2R_0\) include a separate visible block of mass
\(\mu_r=\epsilon e^r\), retaining its name after erasure. Put the remaining probability on a neutral block with an independent fair sign. The sum of the specified masses tends to zero. In each specified block use m independent uniform symbols and a public auxiliary coordinate T, never erased. All m slots are eligible; both the name of the erased slot and every other symbol are disclosed.

Take a prime \(4m<q<8m\), \(a=\lfloor\sqrt q/8\rfloor\). In \(\mathbb F_q^2\) take the squares
\[
         A_+=[0,a)^2,\qquad A_-=A_++(2a,0)
\]
using integer coordinates. No difference of a point in each has zero first coordinate for large m. The cross-difference set has at most \((2a-1)^2<q/16\) slopes. Choose m distinct \(t_i\) outside those slopes. Initially let the m symbols \(x_i\) lie in \(\mathbb F_q\). Define
\[
       Z=\sum_i (x_i,t_i x_i),\qquad
       D=\frac{q}{\sqrt2\,a}(1_{Z\in A_+}-1_{Z\in A_-}).
\]
Every two-coordinate average is zero since the two columns are independent. We have
\[
  \mathbb E D^2=1,\qquad \mathbb E|D|=\sqrt2\,a/q\asymp m^{-1/2}.
\]
No one-coordinate fiber carries opposite nonzero signs since its image has one of the avoided slopes. These properties persist with arbitrary balanced maps from larger alphabets onto each \(x_i\) at every fixed public T.

Let the real binary sign have conditional probabilities
\((1\pm b_rD)/2\), \(b_r=e^{-r}(1+r)^A\); in the model take a fair sign. These are positive for large s. The signed discrepancy on each block is orthogonal to **every** deletion of two or more coordinates, its integral square is
\(\mu_r b_r^2=\epsilon e^{-r}(1+r)^{2A}\), and the entire sum of its absolute masses is \(O(\epsilon(1+s)^A)\) since \(\lambda<1/2\). In fact the sum is \(O(\epsilon R_0^{A+1}/\sqrt s)\). One may put all differences in a nonnegative exceptional subpopulation of that order: on either side give it conditional mass \(b_r|D|\); there the real sign equals the sign of D, the model sign is fair. Outside it both signs are fair. Thus the model floor is available and the absolute signed errors and second moments obey the estimates used in §2. These properties refer to those bounds only, not every auxiliary arithmetic assertion about the hidden labels.

By (5), **every** selector blind to the sign has intrinsic cost at least
\[
              \gg \epsilon R_0^{A+1}/\sqrt{s}\quad\text{with ratio to }\epsilon\text{ tending to infinity},            \tag{6}
\]
If the probability of consulting the sign at each input is at most \(\exp(-s^{\xi'})\), replace each consultation in these blocks by an independent fair answer. This changes TV by at most \(O(\epsilon R_0 e^{2R_0-s^{\xi'}})=o(\epsilon)\), and the intrinsic cost by at most twice this amount. Block names are retained, so behavior outside them cannot cancel (6). Thus the threshold cannot be increased to any \(\xi'>\xi_0\) by relying on just these types of bounds.

For completeness we can also ensure very small correlations against arbitrary bounded **separate** weights on K fixed coordinates and an arbitrary bounded weight on T and all remaining symbols. Enlarge the alphabet size to a multiple N of q with \(N\ge e^{s^2}\). Let T consist of independent uniform balanced maps \(\pi_i:[N]\to\mathbb F_q\), publicly visible, and set \(x_i=\pi_i(v_i)\) for independent uniform \(v_i\in[N]\). For a fixed \(|a_i(v)|\le1\), write \(A_i(x)\) for its mean on the fiber of \(\pi_i\) over x, \(\bar a_i\) for its global mean. Sampling without replacement gives
\[
          \mathbb E_{T,x}|A_i(x)-\bar a_i|^2\le q/N .
\]
For a test with at least two fixed separately weighted slots, integrate their v's first. Replace their \(A_i\)'s by \(\bar a_i\)'s; by telescoping and Cauchy–Schwarz the absolute cost against D is at most \(K\sqrt{q/N}\), uniformly even after taking absolute values over the remaining coordinates and T. With the replacements the answer is zero. Conditional means with just one erased slot need not vanish. The free weight may depend on T, but the separate weights on the chosen slots must not. The construction therefore survives a very strong *factorized* test budget as well as zero many-slot projections. It says nothing against a future estimate exploiting additional arithmetic of the visible rows.
