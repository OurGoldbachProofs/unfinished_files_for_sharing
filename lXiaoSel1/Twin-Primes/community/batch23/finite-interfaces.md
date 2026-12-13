# EN · Exact vertex rates from independent pairs

**Finite problem and internal proof.** A simple undirected graph on a finite nonempty vertex set has numbers \(a_v>0,\ \theta_e\ge0\). Give each edge a random pair of zero-one endpoint flags, allowing all dependence within a pair but independent pairs on distinct edges. Each vertex also has its own independent private flag, all independent of the pairs. A vertex fires iff every incident flag there and its private flag are one. Find the largest \(t>0\) with
\[
 {\bf P}(I_v=1)=t a_v,\qquad
 {\bf P}(I_u=I_v=1)=\theta_{uv} t^2a_u a_v\quad(uv\text{ an edge}).
\]
Give a computable simplex formula and characterize the maximizers, with sharp equal-rate regular examples. Can the value increase for general fire indicators for which nonadjacent vertex sets (disjoint, no edge between) are independent? The graph need not be connected. The question is about laws of flags, not uniqueness of their realization on a probability space.

## 1. The dual

Let \(G_-\) retain every vertex and only edges with \(\theta<1\). Put
\(b_v=\log a_v+\sum_{e\ni v:\theta_e\ge1}\log\theta_e\). For \(0\le\theta<1\) write
\[
 f_\theta(s)=\log\frac{1-\theta e^{-s}}{1-e^{-s}},\qquad
 H_\theta(c,d)=\inf_{s>0}\{cs+d f_\theta(s)\}.
\]
It is symmetric in \(c,d\) since f is its own inverse. It is zero when a weight vanishes; when both are positive use the unique \(0<x<1\) with
\[
 c(1-x)(1-\theta x)=d(1-\theta)x,\qquad s=-\log x.                 \tag{1}
\]
Indeed \(-f'=(1-\theta)x/((1-x)(1-\theta x))\) decreases strictly in s from infinity to zero. For each connected component C of \(G_-\) (including singletons) set
\[
 B_C=\max_{\substack{\alpha_v\ge0\\\sum_{v\in C}\alpha_v=1}}
    \left(\sum_{v\in C}\alpha_v b_v+
      \sum_{e=uv\in E(G_-[C])} H_{\theta_e}(\alpha_u,\alpha_v)\right).
\]
Then
\[
                         t_*=\exp(-\max_C B_C).                    \tag{2}
\]
The maximum exists by upper semicontinuity and compactness. The connected-component formula also avoids arbitrarily choosing a tied component.

## 2. Proof and all attaining laws

For a positive rate write \(x,y\) for an edge's endpoint probabilities. Its joint probability must be \(\theta xy\), because all other relevant flags are independent of each other across the edge. The four cells are nonnegative exactly if \(0<x,y\le1\), \(\theta x,\theta y\le1\), and \(x+y-\theta xy\le1\). For \(\theta\ge1\) this says independently \(x,y\le1/\theta\): the last expression is increasing on that rectangle and its maximum is \(1/\theta\). Thus these edges never force a trade. For \(\theta<1\), endpoint costs \(s=-\log x,\ t'=-\log y\) lie in the closed convex set \(s>0,\ t'\ge f_\theta(s)\); the vertical boundary at zero goes to infinity. The private flags supply arbitrary nonnegative costs. The sum of costs at vertex v must be \(-\log t-\log a_v\).

After taking minimal costs on \(\theta\ge1\), each component independently needs \((-\log t-b_v)_{v\in C}\) to belong to the sum of the embedded edge sets and the nonnegative orthant. This sum is convex and closed: in a converging sequence of sums each nonnegative summand stays bounded, so pass to a common subsequence. A point outside is strictly separated by a nonzero normal, necessarily nonnegative when taking an infimum over this upper set. Normalize to sum one. The infimum at that normal is the sum of the H terms, hence membership is exactly \(-\log t\ge B_C\). This proves (2), including attainability.

Each maximizing \(\alpha\) in one component is positive. Otherwise move a fraction \(\varepsilon\) of the vector onto a zero adjacent to a positive entry. Existing terms and the linear part lose at most \(O(\varepsilon)\) by homogeneity and nonnegativity of H. On this edge, putting the small entry first, the gain is at least
\(\inf_{s>0}(\varepsilon s+c_0 e^{-s})\)
for some fixed \(c_0>0\), by \(f_\theta(s)\ge (1-\theta)e^{-s}\). This is \(\varepsilon\log(1/\varepsilon)+O(\varepsilon)\), a contradiction. Uniqueness follows: equality in concavity for H on two positive pairs forces a common minimizing s and hence equal ratios by (1). Propagating on the connected graph and normalizing determines the vector. Both facts also hold for singletons.

At rate \(t_*\), on every component with maximal \(B_C\), equality holds in every edge infimum, no private cost is used, and every endpoint of a \(\theta\ge1\) edge there takes \(1/\theta\). Thus that component is forced by (1). On any other component independently choose any edge costs as in §2 with the total at each vertex at most \(-\log(t_* a_v)\), counting both the subunit and the remaining endpoint costs there. Fill each slack by its private cost. These are exactly all attaining laws; the four cells on any edge are uniquely specified by its two marginals and \(\theta\). Equivalently, for all finite vertex sets U the construction gives
\[
 {\bf P}(I_v=1\ \forall v\in U)=
                  \prod_{v\in U}(t_*a_v)\prod_{e\subset U}\theta_e.     \tag{3}
\]
The analogous formula holds for any feasible rate; (3) alone does not recover a flag law.

## 3. Sharpness and scope

For \(a_v=1\), positive common degree d and a common \(\theta<1\), take all endpoint marginals \(x=1/(1+\sqrt{1-\theta})\). This is feasible and optimal with rate \(x^d\), by the uniform dual vector and (1). For \(\theta\ge1\) the rate is \(\theta^{-d}\). Degree zero gives rate one. On the triangle with \(\theta=0\), the independent-edge optimum is \(1/4\), but choosing exactly one vertex uniformly attains \(1/3\) under the wider independence condition, which is vacuous on a clique. One can take disjoint copies independently to make that condition nonvacuous.

When every \(\theta_e=0\) the model means no adjacent pair can fire. Taking smaller probabilities via private flags does not change the prescribed pair ratios. This is the device for constructing sparse comparison labels in the arithmetic note, not an assertion of such a law for primes.
