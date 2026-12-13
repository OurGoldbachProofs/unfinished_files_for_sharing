# R68b · Few omission tuples outside a sparse family in the odd double-full block

**Status.** A local state test and finite combinatorics for the proof modification of [Hughes v1 §§4–8](https://arxiv.org/html/2612.15815v1). This stage does not bound the subgraphs where the omitted tuple is constant or nearly so. It is not a theorem about a multiplier of 1.

## 1. Interface

Take \(K=2s+1\in\{5,7,9\}\), \(J=\lfloor L^j\rfloor,\ B=K\lceil L^r\rceil,\ 0<j<r<1,\ L=\log x\). Use the raw transitions and line frame of [cycle-filter §1](../repository/cycle-filter.md), now for this odd K. We only need comparable prime sizes in this note:
\[
  P\ge L^{10^{15}},\qquad
  \text{each product in d distinct slots lies in }
  [P^d,P^{d+\eta}],\quad 1\le d\le K,\qquad\eta=10^{-5}.
\]
These assumptions include the equal dyadic scales. Retain the grouped raw tests in that §1 on **all** \(s+1\) slots: the anchor/rest ratio is \(\gg_K P^{1-\eta}\), so the same estimate applies also for these odd K. In particular any \(s+1\) indexed arrivals at a given line-frame state determine the whole transferred pair of tuples. We count tuples without multiplicity of positions; by the bounded position interval these cost only a constant factor.

Put
\[
   0<\delta<1/100,\qquad t=8K,\qquad
   \rho=\delta/(100K^2),\qquad \epsilon=\rho/(10t^2).
\]
There is an additional state mask depending only on the current lists G and slope v, of failed slope measure \(O_K(P^{-10^{-6}})\) and log complexity \(O_K((1+J)\log P+\log L)\), with the following consequence. At **every** surviving double-full endpoint, on removing at most \(K B^{s+1-\epsilon}\) transfers, all remaining transfers use at most \(B^\delta\) distinct **entire omitted tuples** at that endpoint. No condition depending on register labels or the excited set is imposed in the arithmetic model.

In particular the discarded arcs alone, treated one endpoint at a time, have Schur norm
\[
   O_K\big(V^{-1}(J+1)^{-K} B^{s+1-\epsilon/2}\big)
\]
using \(O_K(B^{s+1})\) at the opposite end. Here \(V=\prod_i V_i\) is the product of harmonic masses. At the limiting slope \(j,r\to1,\ V^{-1}=L^{o(1)}\) this saves strictly more than \(L^{-s}\); for a numerical application with \(V_i\ge L^{-\beta}\) one must charge \(K\beta\), choose j sufficiently near 1 and respect the remaining register parameters. We make no substitution of the old exponents .98 and .986 in this conclusion.

## 2. A test excluding a rainbow square

Fix an endpoint with lists G, \(M=\prod G,\ \theta=Mv=T+\phi,\ T\in\{0,\ldots,M-1\},\ 0\le\phi<1\) using the representative \(v\in[0,1)\). With v uniform on the circle, conditional on \(\phi\) the digits \(T\bmod p\) for \(p\in G\) are independent uniform. An omission a uses one prime per slot in G, and its arrival b one outside G. As in cycle-filter (2) the new position has coordinates \((h,M-(M/a)b)\) in the starting basis, with
\[
  |h+\theta-b\theta/a|\le16 .
\]
Each arriving prime q has a prescribed residue of h modulo q, the same for all incident transfers using q: the second coordinate is M modulo q. Thus \(h'=h+T\) has such a residue also. It will suffice to require that these latter residues **agree**, not to know their values. Given a,b, \(\phi\) and \(T\bmod a\), only \(O(1)\) values of \(h'\bmod b\) are possible because
\[
                          |h'+\phi-b\theta/a|\le16 .                \tag{1}
\]
The unknown multiple of a in T merely adds a multiple of b. This is why consistency doesn't require an extra prime-size payment for the new line at each step.

For every A from at most one G-prime in each slot (allow the empty product) require
\[
     \|\theta d/A\|\ge P^{-\eta}/d,\qquad
                     1\le d\le P^{K+1},\quad d\in\mathbb Z.            \tag{2}
\]
Failure has measure \(O_K((J+2)^K P^{-\eta}\log(2P))\) by the integer multiplier \(M/A\). The test for a given A is known from \(\phi\) and the digits indexed by A alone.

Fix \(s-1\) arrival coordinates H, and two more i and j'. A forbidden square consists of \(t^2\) transfers from this state arranged in a \(t\times t\) array, all with the same arrivals in H, with the i-th arrival fixed by the row, the j'-th by the column, and with the omitted primes in some **one common slot** pairwise distinct across all \(t^2\) entries. Only (1), common \(h'\) residues at any repeated arrivals, and list membership are required. Exclude any state admitting a square under (2), even if the arrival lists range through the entire prime pools, not a specific excited set.

Here is the cost of this test. Fix H, i, j', the omission slot and all omitted tuples, in \(O_K((J+1)^{Kt^2})\) ways. Fix the coincidence pattern of arriving primes, at constant cost depending on K, without specifying their values yet. Process the first row and first column (the \(2t-1\) seeds) and then all other entries, in a fixed order. At each step expose the not-yet-seen omission digits of T, the new arrivals and their possible common residues. Count all branches, conditioning on any fixed \(\phi\). For a seed, the choices of arrivals cost at most \(O_K(P^{K+\eta})\), and (1) determines their residues up to bounded multiplicity at every choice of the new digits. Sum with the uniform digit probabilities.

At a nonseed, write \(a=A A'\), where only the x digits of \(A'\) are new; write \(b=Q Z\), where only the y arrivals of Z are new. Here \(x\ge1\) by the distinct omission in a single slot and \(y\le s\) since \(H,i,j'\) are old. Slot alphabets are disjoint. The old arrivals prescribe \(h'\equiv\lambda\bmod Q\); use \(\lambda=0\) if \(Q=1\). Given prior choices, \(\theta/A\) modulo 1 is known, say \(\alpha\), and its integer part is uniform modulo \(A'\). More precisely the remaining lifts have \(\theta/A\equiv\alpha+u\bmod A'\) with \(u\) uniform modulo \(A'\). Necessarily
\[
 \left\|\frac{(\alpha+u)Z}{A'}-\frac{\lambda+\phi}{Q}\right\|
           \le16/Q,\qquad
 \left\|\alpha Z-\frac{A'(\lambda+\phi)}Q\right\|\le16A'/Q .        \tag{3}
\]
The second inequality follows by multiplication and is independent of u. By (2) its possible Z values lie at circle spacing at least \(P^{-y-2\eta}\) after multiplication by \(\alpha\). We only apply the instance of (2) already known on the current branch; the full condition is not used to alter any unseen digit probability.

If \(x+y<K\), (3) thus allows \(O_K(1+P^{x+2y-K+3\eta})\) possible Z, and each gives \(O_K(1)\) choices of u by the first inequality and \((Z,A')=1\). If \(x+y\ge K\), use the raw \(O_K(P^{y+\eta})\) choices for Z and \(O_K(1+P^{x+y-K+\eta})\) values of u for each. Each Z determines its fresh arrivals since their slots are disjoint, and (1) gives only boundedly many residue assignments. Dividing by \(A'\ge P^x\), both cases cost at most
\[
       O_K\big(P^{-\min(x,K-2y)+3\eta}\big)
                  \ll_K P^{-1+3\eta}                                \tag{4}
\]
per nonseed. This is a bound on the mean number of extensions, not an assertion of independence of the feasible assignments. Iterating the count of branches is legitimate because for each fixed prior branch all previously tested conditions only involved exposed digits.

Consequently, apart from the failure of (2), the entire probability paid is
\[
 O_K\left((J+1)^{Kt^2}
     P^{(K+\eta)(2t-1)-(1-3\eta)(t-1)^2}\right)=O_K(P^{-1}).
\]
This and (2) imply the stated mask price. For complexity, one may enumerate even all candidate tuples, all T and all integers \(h'\) in the bounded multiple of M required by (1), then check interval or congruence conditions on the slope. The logarithm of the total number of pieces and boundary sizes is \(O_K((1+J)\log P+\log L)\), as \(t^2\) is constant. Thus the extra mask uses the same type of comparison as the state tests in cycle-filter §4, whenever the other parameters permit that comparison.

## 3. Why a spread-out omission would create a forbidden square

The following argument is finite. Let \(\mathcal F\) be the family of distinct arriving K-tuples at the endpoint, each with its omitted tuple attached. Every projection to \(s+1\) arrival coordinates is injective; each arrival alphabet has at most B symbols. For each omission slot call its symbols of relative mass at least \(B^{-\delta/K}\) in \(\mathcal F\) heavy. They give at most \(B^\delta\) entire heavy tuples. Suppose that the subfamily \(\mathcal F_0\) using a nonheavy symbol in one particular slot has more than \(B^{s+1-\epsilon}\) members. Call that symbol the colour c. Then in \(\mathcal F_0\) each colour has relative mass at most \(B^{-\delta/K+\epsilon}\) since \(|\mathcal F|\le B^{s+1}\).

For each s-set of arrival coordinates S, classify each member by whether its colour has conditional mass at most \(B^{-\rho}\) among members of \(\mathcal F_0\) with that value of the S projection. Call such S light at this member. Pass to a common pattern, retaining a subfamily \(\mathcal F_1\) of at least \(c_K B^{s+1-\epsilon}\) members; the mass tests still refer to \(\mathcal F_0\). Use the uniform law on \(\mathcal F_1\), write \(X_i\) for the arrival at slot i, and use \({\rm H}\) for entropy in nats. Then
\[
 \begin{split}
 {\rm H}(c)&\ge(\delta/K-\epsilon)\log B-O_K(1),\\
 {\rm H}(X_C)&\ge (s+1-\epsilon)\log B-O_K(1)
                                         &&(|C|=s+1),\\
 {\rm H}(c\mid X_S)&\le \rho\log B &&(S\text{ not light}).
 \end{split}                                                         \tag{5}
\]
The last inequality holds because at most \(B^\rho\) colours can exceed the mass threshold for any given projection value.

Some two light S must have \(s-1\) coordinates in common. Otherwise for every C of size \(s+1\), at most one of its s-subsets is light. Choose \(i_0\in C\) so that \(C\setminus\{i\}\) is not light for any \(i\ne i_0\) in C. The chain rule gives
\[
 {\rm H}(c\mid X_{i_0})
 \le\sum_{i\in C\setminus\{i_0\}}
     \big[\log B-{\rm H}(X_i\mid c,X_{C\setminus\{i\}})\big]
     +{\rm H}(c\mid X_C)
 \le s(\rho+\epsilon)\log B+O_K(1).
\]
Indeed \({\rm H}(X_i\mid X_{C\setminus\{i\}})\ge(1-\epsilon)\log B-O_K(1)\) by (5), conditioning further on c costs at most \(\rho\log B\), and c is determined by \(X_C\). Take another C not containing \(i_0\) and obtain a different \(i_1\) with the same bound. Since any pair of arrival coordinates has mutual information at most \(\epsilon\log B+O_K(1)\), by extending it to an injective C, we get
\[
 {\rm H}(c)\le {\rm H}(c\mid X_{i_0})+{\rm H}(c\mid X_{i_1})
                 +I(X_{i_0};X_{i_1})
 \le [2s(\rho+\epsilon)+\epsilon]\log B+O_K(1).
\]
Here the first inequality follows from nonnegative conditional mutual information. This contradicts (5) for the chosen parameters.

Write the two light sets as \(H\cup\{i\},H\cup\{j'\}\). Freeze the values on H, retaining at least \(c_K B^{2-\epsilon}\) members for some choice. Their projections on i and \(j'\) form a simple bipartite graph with these members as edges. At each vertex each colour occurs on at most \(B^{1-\rho}\) edges: the corresponding s-coordinate fibre in \(\mathcal F_0\) has size at most B by injectivity on one additional coordinate, and the colour is light there.

Pad each part to size B. The number of ordered homomorphisms of \(K_{t,t}\) into this graph respecting the parts is at least
\(c_K^{t^2}B^{2t-\epsilon t^2}\): average the t-th power of common neighborhood size over t row choices with replacement, and apply Jensen again to the column degrees. Homomorphisms with a repeated vertex on either side number \(O_K(B^{2t-1})\). Those with a repeated colour at any two of the \(t^2\) edge positions number \(O_K(B^{2t-\rho})\). In fact fix the two positions and all vertices but a vertex of the second position not used in the first. Its opposite vertex and the colour are then fixed, leaving at most \(B^{1-\rho}\) choices. Since \(\epsilon t^2<\rho\), an injective square with all colours distinct exists, contradicting §2.

Thus every nonheavy subfamily in a given slot has size at most \(B^{s+1-\epsilon}\); taking their union gives §1. The endpoint splitting and its Schur estimate are one-sided. On edges surviving at **both** ends, fixing the omitted tuple at an endpoint fixes the product of the common sublists. A separate spectral or counting gain on such fixed products is still required.
