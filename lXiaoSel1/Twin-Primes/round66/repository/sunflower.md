# R66 · Pricing exceptional register sectors only on reachable prefixes

**Status.** Local paper modification of [Hughes v1 §§4–8](https://arxiv.org/html/2612.15815v1#S4), building on [R57 §§2–3](../../round57/repository/compact-registers.md), [R58b §2](../../round58/repository/opposite-counts.md), [R48](../../round48/lead/slope-net.md) and [R65 §1](../../round65/repository/colored-registers.md). This is *not* a substitution in a printed theorem. No external certification or claim on fixed-gap primes. The substantive new step is §§3–5. We only bound the contribution from a particular start vector, not the norm on the entire excited-register space.

## 1. Target and parameters

We prove input **IR** of R65 with
\[
                     0<\alpha<1/2
\]
instead of \(0<\alpha<1/3\). In particular the \(K\) disjoint prime sets, each of harmonic mass bounded below, may all be in \((U,U^{1+\eta}]\), where \(U=\exp(L^\alpha), L=\log x\); take \(\eta=1/20\). We need product coefficients, and no enlargement to joint coefficients.

Fix a desired power saving A in IR; take \(E_*=100(A+100)\) as in R58b, and use the same clean/comparison parameters, in particular the major-arc exponent \(A_0>E_*+10\). Write \(C=2E_*+10\). Choose
\[
 j=(1-2\alpha)/4,\qquad
 \vartheta=\alpha+j/20,\qquad r=\alpha+6j/5 .
\]
Then \(j+\vartheta<r<1-\vartheta\). Use \(J=\lfloor L^j\rfloor,\ R=\lceil L^r\rceil,\ B=KR\); choose the auxiliary cutoff \(\mathfrak f=\exp(L^\kappa)\) with sufficiently small \(\kappa>0\) as in R58b. Choose K sufficiently large at fixed parameters so that, with
\[
 s=\lceil 3K/5\rceil,\qquad D_{\rm cut}=L^{jK-C},
 \qquad                 (jK-C)/s> 7j/5,                            \tag{1}
\]
we have also \(jK-C>r+1\) and \(s<K\). Since \(s>(1+\eta)(K-s)\), we may use **all** subsets of s slots as anchor sets. We no longer require \(jK-rs>2E_*\).

Use the source definitions: a list \(G'\) has \(J+1\) primes per slot with product \(P'\). At a step toward a neighboring list, omit one per slot, product a, leaving product \(D=P'/a\); insert \(b_1,\ldots,b_K\), product b. For a state based at \(z'\) with slope \(v=\tau(w_{z'})/\tau(z')\), a raw neighbor is \(z=(P'-Db)w_{z'}+h_0z'\), for an integer \(h_0\). Thus
\[
           |(P'-Db)v+h_0|\le16 .                                 \tag{2}
\]
Here \(\det(z',w_{z'})=1\); the reverse description has the same property. Per determinant at most 16 positions occur by the source (4.2) (any absolute bound suffices). Only the case \(b_i\notin G'\) for each i occurs. A prescribed projective line \([z]_{b_i}=\lambda_{b_i}\) fixes \(h_0\bmod b_i\) or is impossible, since \(P'\not\equiv0\bmod b_i\). This residue does not depend on the other insertions.

## 2. Two masks on raw edges

Keep the first state test of the source and the nonempty proper-excitation state tests in R57 (2). Use also the following crowding tests as in R58b. None of these edge/state masks uses a register or a line label. Throughout, the slot draw law has weights \(1/(pV_i)\), \(V_i=\sum_{\mathcal P_i}1/p\).

* For each set of s anchor slots, let Z be the product of insertions outside the set. Delete a raw edge when there is a competing omission product \(D'\) (product remaining, from this same list) and competing \(Z'\) with \(DZ\ne D'Z'\) and \(\|(DZ-D'Z')v\|\le32/U^s\). This is exactly R58b. For every omission require the deleted draw mass to be at most \(U^{-\Delta/3}\), \(\Delta=s-(1+\eta)(K-s)>0\), as a state test. The measure of excluded slopes is \(O_K((J+1)^{2K}U^{-2\Delta/3})\).
* For each ordered pair of distinct slots i,j, put \(T=\prod_{l\ne i,j}b_l\). Delete the raw edge if
\[
 \#\{p\in\mathcal P_j:\ \|DT(p-b_j)v\|\le32/U\}>U^{1/3}.             \tag{3}
\]
For every omission and ordered pair require its deleted draw mass to be \(\le U^{-1/10}\) as a state test. At every fixed D and full draw the expected number in (3), integrating v on the circle, is at most \(1+64U^\eta\). Two uses of Markov show the measure of excluded slopes is \(O_K((J+1)^K U^{-1/3+\eta+1/10})\).

Impose each deletion in both directions and leave the comparison term unchanged. The one-step, clean-sector and arithmetic costs are addressed in §6. These tests give the following two deterministic properties at a fixed endpoint with a retained raw edge:

(i) Prescribing s arriving primes together with their lines allows **at most one** list transition (the location need not be unique). Indeed (2) and CRT at those primes put \(DZv\) within \(16/U^s\) of a common value mod 1, and \(DZ\) determines D by the factors in the original list, then Z by slot.

(ii) Fix D, all arrivals except \(b_j\), and the line at any one of the known arrivals \(b_i\). There are at most \(U^{1/3}\) possibilities for \(b_j\) on retained raw edges. Indeed dividing (2) by \(b_i\) shows that any two possibilities meet the circle condition (3), taking one as reference. No line at \(b_j\) is needed. This property is used even if the unknown prime is **one of several** appearing in a single step of a different path.

## 3. Bad frame rows, and the assertion needed about them

Use the line frame of Hughes (5.5), with \(|E|\le B\), and write \(F=\iota^*\) for its isometric analysis map (on those sectors). Thus a coordinate is \((z',G',E,\lambda)\), with \(E\cap G'=\emptyset\), and \(\lambda_p\) one line for each \(p\in E\). At this coordinate form the K-uniform hypergraph of all arriving tuples \(b_i\in E\) occurring in at least one retained raw edge at this endpoint with the prescribed lines. Take the union over the two orientations, or treat them separately. Use the latter convention and mark the coordinate **bad** if either count exceeds \(D_{\rm cut}\). This is a subset in the auxiliary *frame*, not a further mask inserted in the arithmetic operator. Denote coordinate projections in this frame by \(P_{\rm bad},P_{\rm ok}\).

Every s vertices belong together to at most one hyperedge by (i). A family of m distinct K-sets with this property contains a sunflower (sets having a common core and otherwise pairwise disjoint) of size at least \(c_K m^{1/s}\). For \(s=1\) they are disjoint. Otherwise take a maximal disjoint subfamily; if its size is less than \(m^{1/s}\), one of its at most \(Km^{1/s}\) vertices lies in at least \(m^{1-1/s}/K\) sets. Remove that vertex from its star, apply the assertion at \(s-1\), and put it back.

Write \(\mathbf A\) for the register operator with the new raw masks, fixing a real-root parameter and list/position domain as in the trace. We need the following **only on prefixes**. Let \(v_t\) be a word of \(0\le t\le R\) factors \(\mathbf A,\mathbf A^*\) applied to the vacuum start \(\mathbf u_G\) for a single initial list G in (8.8). Then for some fixed \(\zeta>0\), uniformly,
\[
             \|P_{\rm bad}F v_t\|^2\le \exp(-L^{r+\zeta}).            \tag{4}
\]
No unproved uniformity in the number of registers is assumed. We prove it by counting from the *endpoint* of the prefix.

## 4. Absolute paths at one exceptional endpoint

Expand the left side of (4) as two t-step walks from the start to the same terminal position and list, with the same terminal E and \(\lambda\). Do **not** insert intermediate frame projections. All walks are read below from the common terminal state back toward their starts. Write \(\mathcal U\) for the set of all primes on either walk. For a fixed pair of walks, if \(p\in E\), it must be visited on both walks. Let \(l_p\) be its projective line at its first visit when reading the first walk backwards. Up to the scalar kernel entries, the absolute contribution is at most
\[
        C_*^2\prod_{p\in\mathcal U}(p+1)^{-1}
                        \prod_{p\in E}|\langle\lambda_p|Q_p|l_p\rangle|. \tag{5}
\]
Indeed, in forward time the first occurrence on a walk costs \((p+1)^{-1/2}\), whether from the **initial list** normalization or by inserting from the vacuum. While retained, the line is unchanged, since the prime divides each shared determinant. Subsequent removals store that line and reinsertions contract with a unit line vector, with absolute factor at most 1; see Hughes Lemma 25. At the common end, primes in the list have occurred on both walks. If outside the list, a visited prime carries the last such vector. An unvisited prime is still in the vacuum and cannot appear in E. For a prime visited on just one walk the terminal vacuum component contributes the other \((p+1)^{-1/2}\); for a prime outside E visited on both, drop both terminal vacuum discounts. For \(p\in E\) keep the first \(Q\)-matrix entry and bound the second by 1. This proves (5), including primes visited at the original start alone. In the line basis \(\sum_\lambda|\langle\lambda|Q_p|l\rangle|\le2\) as \(Q_p=1-|0\rangle\langle0|\).

Here is an explicit enumeration bounding the sum of (5) times the scalar kernels.

* Enumerate the common terminal position and list, and bound \(C_*^2\), with total expense at most \(\exp(O_K((J+1)L^\vartheta+R\log L))\), allowing dependence on all fixed input constants. The position height in R48 is \(O_\nu(R d_0Y)\) with \(\log(d_0Y)=O_K((J+1)L^\vartheta)\); alternatively telescope determinants over the prefix starting at \(e_1\). The list has \(O_K(J+1)\) primes of size \(\le U^{1+\eta}\). Discard the weight of those terminal primes. On each reversed walk record omission indices, raw or comparison choices and the coincidence pattern of all appearances, including against the common list and the other walk. Also record the subset E of the distinct symbols. These combinatorial choices cost at most \(\exp(O_K((J+R)\log L))\), since there are \(O_K(J+R)\) symbols. No new integer prime value is specified by a symbol yet.
* At a step reveal the genuinely new prime values in that step, paying \(\sum 1/(p+1)=O(1)\) per fresh symbol, and using no fresh factor for a previously known prime. After these choices, determine the next position by summing absolute scalar weights, costing at most a fixed log power: raw has boundedly many positions, comparison has \(O(Y)\) each of weight \(O_K(L^{3A_0}/Y)\). After the step reveal each first-visit E-label in this step at total cost at most 2 per label by (5). Run the whole first walk before the second. All E-labels are thus revealed in the first walk, **even when their first visit in reverse is the last step**. There is no need for factors \(2^{B}\) at intermediate times. We may drop initial-list and initial-position closure requirements after (5).
* To get savings, for the bad orientation disregard the hyperedges whose K primes all first occur in one step on the first reversed walk. There are at most t such edges, since a step introduces at most K values. The remainder still has \(>D_{\rm cut}/2\) edges for large X. By §3 and (1) it contains a sunflower with exactly \(n=\lceil L^{7j/5}\rceil\) petals (discard excess petals). In particular, if there are too few symbols to contain the sunflower, no such walks exist. Specify the core and petals by their **symbol indices** and the omission indices of a witnessing raw edge at the terminal state for each petal. This costs at most \(\exp(O_K(R\log L))\) on nonempty families, because every petal has a nonempty disjoint part and \(|E|\le KR\). The witnessing edges are not required to be steps of either walk.
* Guess in advance the **values and line labels** of all core primes, at cost \(U^{O_K(1)}\), and enforce those guesses at first occurrence (or simply upper bound each subsequent factor for a guessed value and line by 1). For each petal designate one noncore prime whose first appearance in reverse on walk one is latest among its noncore primes. If tied, use a fixed ordering within that step. In this step draw the designated prime last among its own petal. Any other noncore primes of the petal in the same step can be drawn before it; their labels are **not** needed yet. At least one line at *another* prime of this petal's full edge is already available. For nonempty core this follows from the guesses; for empty core it follows from discarding the one-step edges. All other prime values of the full edge are now known. Distinct petals charge distinct symbols, and tied steps cause no conflict since the noncore parts are disjoint.
* Test possible values for the designated prime using the **common terminal state**, not the yet unknown next position. By (ii) at most \(U^{1/3}\) values can complete its witness. The original terminal slope, list and guessed omission already fix D in this use of (ii). Thus each such sum costs at most \(U^{-2/3}\) instead of \(O(1)\). Only after all new values at the step are chosen do we sum over the next positions and new line labels, as above. This order of summation is allowed because all terms have already been majorized in absolute value.

Together the estimate is
\[
 \exp\left(O_K((J+1)L^\vartheta+(J+R)\log L+L^\alpha)
                   -\tfrac23 L^{7j/5+\alpha}\right).
\]
Since \(j+\vartheta<r=\alpha+6j/5\), this proves (4), for example with \(\zeta=j/10\) (after increasing x). The estimate uses no entropy assumption about a freely chosen tuple of excited labels.

## 5. Use the two true prefixes, not repeated frame truncation

The clean term \(\mathcal S=I=\varnothing\) is unchanged in norm up to an arbitrarily small logarithmic perturbation (§6). For every other term use the line matrix \(\mathbf M=\mathbf M_B^{\mathcal S,I}\) in Hughes (5.5)–(5.6). Its unrestricted norm is \(L^{O_K(1)}\), since in (7.2) one may bound each excited choice by B, each free mass by 1, the omission by an average, and the absolute sum of the scalar kernel at each fixed transition by \(O_K(L^{3A_0})\). In particular the unmodified-by-frame-projection prefixes have norm at most \(L^{O_K(R)}\).

On the rectangular restriction \(P_{\rm ok}\mathbf M P_{\rm ok}\), use (7.2). Each raw empty side costs \(O_K(1)\), and each nonempty proper side has the arbitrary-log saving from R57 (2). On a fully excited side, each compatible arriving tuple in the hypergraph determines an omission by property (i) and has \(O(1)\) positions. So the corresponding forward or backward sum is
\[
              O_K\!\left(\frac{D_{\rm cut}}{(J+1)^K}\right)
                          \ll_K L^{-C}.
\]
The uniform comparison-term estimate of Hughes Lemma 27 uses only the first goodness test and still has arbitrary-log saving on a nonempty side. The geometric mean of the two prices gives \(O_K(L^{-E_*-5})\) for each dirty term.

Let \(v_{t+1}=\mathbf A^{(*)}v_t\) for the actual word, \(a_t=\|v_t\|\). In
\(a_{t+1}^2=\langle v_{t+1},\mathbf A^{(*)}v_t\rangle\) (or its conjugate) use the clean norm directly. Each dirty pairing is exactly the pairing of \(Fv_{t+1}\) and \(Fv_t\) through \(\mathbf M\) or its adjoint, since both prefixes lie in sectors of size at most B. Split each vector into its two coordinate parts **only in this pairing**. Terms with one or both bad endpoints cost at most \(\exp(-L^{r+\zeta}/3)\) in total by (4) and the crude bounds. For large x this yields
\[
 a_{t+1}^2\le L^{-E_*-2} a_t a_{t+1}+\exp(-L^{r+\zeta}/3),\quad
 a_{t+1}\le L^{-E_*-2}a_t+\exp(-L^{r+\zeta}/6).
\]
There is no assertion that \(P_{\rm ok}\) commutes with \(F F^*\), nor any need to multiply by such projections along a walk. Iterating, squaring at \(t=R\), and summing over the initial lists, we obtain the required bound in (8.8):
\[
        \sum_G M_R^{(G)}\le L^{-2RE_*}.
\]
Indeed the sum of the squared starting norms is at most 1 by Hughes Lemma 25, the number of lists is \(\exp(O_K((J+1)L^\vartheta))\) and the additive error absorbs that factor. All bounds are uniform at the fixed real root.

## 6. Costs outside the frame estimate

The additional deletions and slope probes affect the proof in the following ways.

1. In the clean term the state mask is a diagonal compression. Before the raw edge deletions the proof of Hughes Lemma 26, or R48 §2, gives \(O_K(L^{\vartheta-A_0})\) plus arbitrary inverse log powers. For deletions based at one endpoint, the absolute forward clean Schur bound is \(O_K(U^{-\Delta/3}+U^{-1/10})\), by averaging over the full independent slot draw and summing \(O(1)\) positions. The opposite bound is \(O_K(1)\). Interchange the endpoints for the other deletions. These bounds are valid also with an unchanged spectator sector; the clean term never promotes or inserts an excited register.
2. In the arithmetic operator retain these **same** state and raw edge masks, the latter in the original and reversed orientation. The first-test and proper-activation failures are as in R57–58. For state failures from §2, the one-step mass in (8.7) is at most the corresponding failed-slope measure times \(O_K(L^{3A_0})\) as in Hughes §8. For additional deleted edges between good states, root at the endpoint testing deletion. For each fixed list, omission and slope, the sum of deleted draw weights is bounded by its state test, since \(\prod_i1/((p_i+1)V_i)\) is dominated by the independent draw. There are \(O(1)\) raw positions per determinant, and normalized initial-list mass at most 1. Thus the additional cost there has arbitrary log saving. **No** register exceptional test occurs in the arithmetic operator, in the slope net or in this one-step estimate.
3. All slope and edge conditions used in this operator have boundaries among \(\exp(O_K((J+1)L^\vartheta))\) circle-distance test boundaries with multipliers of that size. They are unchanged on passing to a real root: the endpoint slope modulo 1 is the one from Hughes Lemma 31(iii), and the tests only inspect the list and insertions there. The one-step and path error estimates of R48 §§3–4 still apply: the net counts only paths with a common admissible slope, and fixing a determinant still leaves \(O(1)\) positions at its mesh point. Candidate prime and comparison choices over the path have log-size \(O_K((1+J+R)(L^\vartheta+\log L))=o(L)\). The masks introduce no congruences, and at most two raw/comparison choices per step. All claims here concern fixed K.
4. Consequently the input to Hughes (8.10) is exactly the diagonal estimate in §5 with the same power-saving transfer error. The passage to pairings and the major-arc and Type I steps are unaltered from R58b §2 and R65 §1: \(R\log L=o(L),\ \log(d_0Y)/R=O_K(L^{j+\vartheta-r}),\ J\log L=o(R)\). Each slot has mass bounded below, is above the auxiliary cutoff and below \(\exp(L^\vartheta)\); no new enlargement to \(\vartheta\ge1/2\) is used.

This establishes IR in the stated range as a proof-level variant. The deductions of R65 §§2–4 consequently apply for every fixed \(\alpha<1/2\), including its no-extra-erasure narrow-window relative law. They concern competition between large middle counts for one shifted prime, not two prescribed prime values. They still make no assertion for a prescribed record with no eligible inserted factors.
