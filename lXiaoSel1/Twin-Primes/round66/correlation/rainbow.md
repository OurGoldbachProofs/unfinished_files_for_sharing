# R66b · From large double-full rows to a short marked cycle

**Scope.** Finite combinatorial lemma only, for the fully excited–fully excited raw block in the [two-step](../../round67/repository/two-step.md) and subsequent register arguments. This proof does not assert the arithmetic exclusion of the cycles it finds. It does not rely on a rainbow Turán theorem, and it may be applied separately at each state.

## 1. A one-sided colour test

Let \(L\to\infty\), and let a simple bipartite graph have \(N\le L^6\) vertices in total and at least \(NL^{.40}\) edges. Each edge carries a K-tuple b of colours, where \(1\le K\le10\). At each **left** vertex, suppose any given whole b labels at most \(L^{.355}\) incident edges. There exists a simple cycle of length \(10000\) and a coordinate i with one of these properties:

* the i-colours of the edges are all distinct;
* the edges at each right vertex of the cycle have the same i-colour and the resulting colours at different right vertices are all distinct.

In particular a selected colour in this coordinate appears just once or just twice at one vertex. This is a statement for all sufficiently large L, with no constraint on the number of different colours.

To prove it, first prune vertices of degree below \(L^{.40}/2\). At least half the edges remain. In the remaining graph, call an i-colour small on the left at a particular edge if its local fraction there is at most \(L^{-\delta}\), \(\delta=.03/K\). At a left vertex the edges small in no coordinate use at most \(L^{\delta K}\) whole colours, so they number at most \(L^{.385}\). Thus at least half of all remaining edges are small in some coordinate for large L. Keep a positive fraction small in one common coordinate i. On the right split those edges by whether their i-colour has fraction at most \(L^{-\delta/2}\), measuring all fractions in the graph just after initial pruning, and take the larger class.

In the small-right case retain these edges. In the other case retain only the most frequent remaining i-colour at each right vertex, breaking ties arbitrarily. This costs at most a factor \(L^{\delta/2}\), since only colours with fraction above \(L^{-\delta/2}\) could be present there. Prune again, using a threshold \(c_K\) times the post-initial-pruning degree of each vertex in the first case and \(c_K L^{-\delta/2}\) times that degree in the second. For sufficiently small fixed \(c_K>0\) the total loss is less than half the current count, by summing the thresholds over all vertices. In the resulting graph of minimum degree \(d_*\gg_K L^{.40-\delta/2}\), either every local i-colour fraction on **both** sides is at most \(\kappa\ll_K L^{-\delta/2}\), or each right vertex is monochromatic and each left fraction is at most this \(\kappa\).

## 2. The closed-walk count

Use the normalized adjacency matrix \(A=D^{-1/2}A_{\rm graph}D^{-1/2}\), where D is the final degree matrix. All closed walks of length \(2r\), \(r=5000\), are weighted by the product of their normalized edge entries, so their total weight is \({\rm tr}\,A^{2r}\ge1\). In particular
\[
 {\rm tr}\,A^{2r-2}\le N^{1/r}({\rm tr}\,A^{2r})^{1-1/r}
                   \le N^{1/r}{\rm tr}\,A^{2r}.
\]
Here \(N^{1/r}\le L^{.0012}\) and \(\delta/2\ge.0015\).

In the first case write \(A_p\) for A restricted to edges of i-colour p. Row Cauchy gives
\[
 \sum_p \|A_p v\|^2
 \le\sum_{x,p}\frac{\deg_p(x)}{\deg(x)}
               \sum_{y\sim_p x}\frac{|v_y|^2}{\deg(y)}
 \le\kappa\|v\|^2.
\]
The total weight having the same i-colour at two specified edge positions is
\[
 \sum_p {\rm tr}(A_p A^a A_p A^b)
 \le {\rm tr}\big((\textstyle\sum_p A_p^2) A^{2r-2}\big)
 \le\kappa\,{\rm tr}\,A^{2r-2},\quad a,b\ge0,\ a+b=2r-2.
\]
The first inequality follows in an eigenbasis of A by bounding \(|\lambda_j|^a|\lambda_k|^b\) by the corresponding weighted arithmetic mean of the \(2r-2\) powers and using symmetry of \(A_p\).

In the second case let \(B=A^2|_{\rm right}\), a positive semidefinite matrix, and let \(P_p\) project onto the right vertices of i-colour p. Then \(\sum_p P_p BP_p\le\kappa I\) by the same row Cauchy estimate on the left applied to \(A P_p\). For two specified positions of right vertices on the walk the collision weight is bounded by
\[
 \sum_p{\rm tr}(P_p B^a P_p B^b)
 \le {\rm tr}\big((\textstyle\sum_p P_p BP_p)B^{r-1}\big)
 \le \kappa\,{\rm tr}\,B^{r-1}
 \le \kappa\,{\rm tr}\,A^{2r-2},\qquad a,b\ge1,\quad a+b=r.
\]
Indeed \(x^a y^b\) for \(x,y\ge0\) is bounded by the weighted arithmetic mean of \(x y^{r-1},y x^{r-1}\), with weights \((b-1)/(r-2),(a-1)/(r-2)\). The same proof with singleton projections on either side bounds the weight of a repeated vertex in any two distinct positions modulo \(2r\) by \(d_*^{-1}{\rm tr}\,A^{2r-2}\) per side (opposite parities cannot coincide). A union bound over the fixed number of positions proves that all forbidden walks together carry \(o({\rm tr}\,A^{2r})\). This proves §1, including simplicity.

## 3. The second alternative for K-tuples

Take \(K=2s\) with \(s=3,4,5\). Let \(\mathcal H\) be a set of distinct tuples of K symbols, one from each of K disjoint alphabets of size at most \(B_0\le C_K L^{.986}\). Equip each tuple with a second K-tuple b of labels. Suppose that for fixed b any two distinct tuples agree in **at most s** coordinates. Consider the bipartite graph for any half partition: each side records the s symbols on its side and each tuple gives one edge, labelled b. One of the following holds:

1. Some such graph has a cycle as in §1 (the ordering of sides may be chosen).
2. After fixing \(s-1\) symbols in fixed coordinates, a nonempty family with a **single common b** has on its remaining \(s+1\) coordinates a simple Berge cycle of length \(3\le t\le6\): distinct tuples \(T_1,\ldots,T_t\) and distinct symbols \(p_i\) with \(p_i\in T_i\cap T_{i+1}\) cyclically, the intersections taken on the remaining coordinates. Moreover, in the family used every occurring symbol there belongs to more than \(L^{.355}\) tuples and two tuples sharing one symbol share no other on those coordinates.
3. \(|\mathcal H|\ll_K L^{.40} B_0^s\), allowing a fixed constant in the bound for \(B_0\).

For the proof, as long as possible delete a tuple for which some s-coordinate projection, together with its whole b, has current multiplicity at most \(L^{.355}\). Assign the deleted tuple to one witnessing projection. The graph of **all** tuples assigned to a given projection, with that projection on the left, satisfies the whole-colour bound of §1. Indeed for each projection value and b, its first assigned deletion already sees every later assigned tuple of this type. Thus if alternative 1 fails, each such graph has fewer than \(2 B_0^s L^{.40}\) edges, since \(2 B_0^s\le L^6\) eventually. This proves alternative 3 if the family becomes empty.

Otherwise fix any surviving tuple, its b and its first \(s-1\) symbols, retaining all survivors with these data. Each occurring symbol in any remaining coordinate has degree above \(L^{.355}\) by the stopping rule on the resulting s-projection. Two tuples share at most one such symbol by hypothesis. In the incidence graph from these symbols to the remaining tuples there are no 4-cycles. If no Berge cycle of length through 6 exists, all non-backtracking paths of six incidence edges from an arbitrary symbol have distinct terminal symbols: a repeated vertex on one path or the divergence and meeting of two distinct paths gives a cycle of length at most 12. There are \(\gg_s L^{3\cdot.355}\) such terminal symbols, impossible since \(3\cdot.355=1.065>.986\). This proves alternative 2.

For the raw application at a state, the first symbols are arriving primes and b lists the outgoing ones. The “at most s” hypothesis, and uniqueness of the b for a given arriving tuple, require the retained grouped test on **every** anchor of size \(s+1\). Multiple positions for the same transfer cost only the bounded factor in Hughes (4.2), not graph edges. If the two cycle exclusions are independently supplied, the resulting absolute sum is \(O_K(V^{-1}(J+1)^{-K}L^{.40}B_0^s)\), for \(J=\lfloor L^{.98}\rfloor,\ V_i\ge L^{-.001},\ V=\prod_i V_i\). The exponent of saving is at least \(.98K-.001K-.40-.986s\), i.e. \(2.516,3.488,4.460\), respectively. These exceed the required \(2.40,3.40,4.38\). This final numerical substitution is conditional on those arithmetic exclusions.


## 4. Two projections are enough

In §3 the assertion can be restricted to just **two** oriented half projections as follows. Fix any set H of \(s-1\) coordinates and two distinct other coordinates i,j. Alternative 1 only tests the left projections \(H\cup\{i\}\) and \(H\cup\{j\}\); in alternative 2 we claim high degree only for the i,j symbols, and the cycle must use only these two coordinates for its successive intersections. Indeed run the deletion rule using just these two projections. If a tuple survives, fix its b and its H coordinates. The ordinary bipartite graph on i- and j-symbols given by the survivors with these fixed data is simple (two tuples with the same i,j would agree in \(s+1\) places), and both endpoint degrees exceed \(L^{.355}\). Non-backtracking paths of three edges from a fixed vertex now force an ordinary 4- or 6-cycle as \(L^{1.065}\gg B_0\). Lifting its edges gives the asserted tuples; extra intersections off these two coordinates do not affect the cycle identity. In fact this argument uses only uniqueness for \(H\cup\{i,j\}\) at the fixed b.

If positive slot sizes are ordered \(P_1\ge\cdots\ge P_{2s}\), one can take \(H=[s-1], i=s, j=s+1\). Both left products are then at least \((\prod P_i)^{1/2}\): for the smaller, pair \(P_1\) with \(P_s\), pair \(P_a\) with \(P_{s+a}\) for \(2\le a\le s-1\), and pair \(P_{s+1}\) with \(P_{2s}\). This conclusion refers to the nominal sizes; bounded dyadic factors are separate.
