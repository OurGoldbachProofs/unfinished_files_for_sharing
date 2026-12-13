# R66 · Nine prime factors in the same short box; eight in the whole layer

**Status.** Internal paper deduction. The hard input is the **proof modification** [two-step §§2–5](../../round67/repository/two-step.md) combined with [compact-registers](../../round57/repository/compact-registers.md), [few-tags §§1–2](../../round50/repository/few-tags.md), and the tensor edge from [tensor-rows §2](../../round49/repository/tensor-rows.md). The repository track numbered the two-step paper R67, one ahead of this track. Neither this estimate nor its register bounds are quoted as a theorem in [Hughes v1](https://arxiv.org/html/2612.15815v1). There is no claim of external or formal verification.

## 1. Statements

Set \(L=\log Y,\ \ell=\log L,\ \alpha=1/4000,\ U=\exp(L^\alpha)\). Use three separate populations of odd rows \(Y<q\le 2Y\):

* \(\delta=0\): all odd integers;
* \(\delta=1\): all primes;
* \(\delta=2\): products of two primes in \((Y^{.4},1.1Y^{.4}]\) and \((Y^{.6},1.1Y^{.6}]\), respectively.

Their sizes are \(\asymp Y L^{-\delta}\). Put \(k_o=7+2\delta,\ k_e=6+2\delta\). The subscripts refer to the parity of the number of *small* factors only. Fix any \(C>1\). We use both shifts \(h=\pm2\), and the row factors
\[
 \mathfrak S(q)=2\prod_{p>2}(1-(p-1)^{-2})
             \prod_{p\mid q,\ p>2}\frac{p-1}{p-2},
 \qquad
 J(q,m)=\prod_{p^e\Vert m}p^{e-1}(p-1-1_{p\nmid 2q})
\]
with prime products. Let \(N_q\) count ordered prime tuples \(p_i\in V_i\subset (U,U^C]\), the \(V_i\) arbitrary intervals, \(d=\prod_{i=1}^k p_i\in I\subset(D,2D]\), \(qd+h\) prime. For any partition of the k positions into j nonempty blocks we may require the block products to have prescribed unit classes \(r_i\bmod m\), with \((q\prod_i r_i+h,m)=1\). We may require distinct primes. Put
\[
 M_q=\frac{\mathfrak S(q)}{\varphi(m)^{j-1}J(q,m)}
       \int_{\substack{v_i\in V_i\\\prod_i v_i\in I}}
       \frac{\prod_i(dv_i/\log v_i)}{\log(q\prod_i v_i+h)}.
\]
Uniformly for the parameters above, including **all** signs, boxes, intervals I, D, partitions and classes **after** seeing q, we obtain
\[
 |N_q-M_q|\ll\frac{D}{L^{1+a}\log U}
 \quad(m\le L^{.01})
 \quad\text{apart from a fraction }O(L^{-b})\text{ of the population},       \tag{1}
\]
where
\[
 \begin{array}{c|ccc}
   k &a & b &\text{extra restriction}\\\hline
   k_o &.20&.16&\text{none}\\
   k_e &.10&.05&\text{group gap as in §2 on every contributing cell}\\
   k_e &.0002&.0002&\text{none}.
 \end{array}
\]
The last line is meaningful for a whole product layer, not a relative estimate on nearly identical small intervals.

For example, except for \(O(L^{-.16})\) of the prime q, one can specify the **nine** primes separately inside the same \((U,U(1+L^{-.01})]\), even prescribing an interval of width at least a third of this width and an admissible individual class mod the same \(m\le L^{.01}\) for each. Use \(D=U^9,\ I=(D,2D]\). Each main term is \(\gg U^9 L^{-1-.18}/(\log U)^9\), and the relative error is \(O(L^{-.018})\). Repeated factors may be excluded.

Alternatively let \(k=8,\ \zeta>0,\ k+\zeta\le\lambda\le C,\ D=U^\lambda,\ |I|\ge D L^{-.00001}\). Use \(m\le L^{.00001}\) and an admissible unit class r for the entire multiplier. Except for \(O(L^{-.0002})\) of the prime q, the count of **integers** \(d\in I,\ d\equiv r\bmod m,\ \Omega(d)=8,\ P^-(d)>U,\ qd+h\) prime is
\[
 \left(1+O(L^{-.00018})\right)
 \frac{\mathfrak S(q)}{J(q,m)\log U}
 \int_I a_8(\log_U t)\frac{dt}{\log(qt+h)},\qquad
 a_k=\frac{(1_{u>1}/u)^{*k}}{k!}.                                 \tag{2}
\]
Indeed use \(C+1\) as the outer exponent cap in (1), sum the ordered tuples, divide by \(k!\), and substitute \(u_i=\log_U v_i\). The convolution is continuous and strictly positive on the compact range used, while repetitions cost \(O_k(D/U)\). The two counts permit different d for different signs. Neither allows \(d=1\).

## 2. The register cost on one cell

Subdivide each ordinary small variable into geometric cells with ratio \(1.1^{1/k}\) starting at U, the last possibly cut short. Denote their lower endpoints by \(P_i\), and \(P_*=\min P_i,\ D_*=\prod P_i\). For odd k use as anchors the largest \(s=(k+1)/2\) slots, for even k the largest \(s=k/2\), with any tie order. The group gap used in the second line of (1) is
\[
                 \frac{\prod_{\rm anchors}P_i}{\prod_{\rm rest}P_i}
                                      \ge L^{10^6}.                  \tag{3}
\]
For odd k this holds automatically since the ratio is at least \(P_*\). The test concerns the cell lower endpoints, not arbitrarily selected input points. A cell contributes only if it intersects the requested ranges and product condition.

Split the q range at fixed ratio 1.1 as well. For a piece starting at Q put \(x=.95QD_*\), so every pair in the rectangle gives \(x<qd+h\le 2x\). For fixed arbitrary 1-bounded weights on ordered distinct small tuples and on the q population in this piece, write \(R\) for the sum of their products times \((\Lambda-\Lambda_w)(qd+h)\), where \(w=(\log x)^{B_0}\), \(B_0\) sufficiently large fixed. Under (3) we claim
\[
                 |R|\ll YD_* L^{-\delta-\nu}/(\log U)^k,
 \qquad \nu=.418\ (k_o),\quad \nu=.188\ (k_e).                      \tag{4}
\]

Color the relevant primes independently in k colors, keeping only the matching color in each position. Recover every ordered distinct tuple in expectation after multiplying by \(k^k\). Within a coloring the product determines the tuple. To ensure each slot mass lies between \((\log x)^{-.001}\) and \(O_C(1/\log U)\), use private reservoirs of zero weight in \((1.2P_i,2P_i]\). One way to do this, avoiding conflicts even with active supports for other slots, is to take a common enlarged factor 4 instead of 2, deleting the union of all active intervals before allocating disjoint fixed-length subintervals on log scale. In fact factor 2 already suffices: the union of the k active intervals has total log length at most \(\log 1.1\); previous reservoirs of log length \(1/(100k)\) each cost at most .01 in total and split the complement into at most \(2k+1\) intervals. Some interval of the required size remains. The prime number theorem gives the lower bound, and full dyadic harmonic mass gives the upper bound. The cutoff on the output is needed only for pairs with nonzero coefficient.

Here are the changes needed to use the indicated operator proofs, rather than their narrower stated parameter lists:

* Use \(J=\lfloor(\log x)^{.98}\rfloor,\ R_*=\lceil(\log x)^{.986}\rceil,\ \kappa=.001,\ \vartheta=.002\), first slope budget 4000, and \(B=kR_*\) line labels. In [two-step §§2–4](../../round67/repository/two-step.md) no use of k even occurs: the geometric estimate uses the fact that at least one prime is sent back and \(D_*\le P_*^{Ck}\). In particular the divisor bound for collinear points remains \(P_*^{o(1)}\), and \(o\ll_k D_*/P_*\) for the old-prime product denoted o there. All losses of \(\log D_*\) in that argument or in the first-section slope test are absorbed by \(P_*^{.01}\). This proves the same negligible bad-block estimate and \(\ll_k (L^{.001k}(J+1)^{1-k})^{1/2}\) for one full side opposite an empty side.
* For both sides full, the anchor comparison depends only on the number s of labels being fixed and the ratio (3), not equality of the two group sizes. For a fixed omission and actual unanchored arrival, the union over competing omissions and unanchored products in the crowding test costs \(O_k((J+1)^k L^{-10^6})\) in slope measure. Indeed the number of possible products costs \(O_k(\prod_{\rm rest}P_i)\) and the circle interval length is \(O_k(1/\prod_{\rm anchors}P_i)\). The retained grouped CRT bound of [opposite-counts §2](../../round58/repository/opposite-counts.md) leaves at most \(B^s\) transfers in each direction, giving norm \(\ll_k L^{.001k}B^s(J+1)^{-k}\).
* Proper excitations use the independent free-arrival test of [compact-registers §§2–3](../../round57/repository/compact-registers.md), with minimum prime \(P_*\). The clean edge perturbation and the one-step arithmetic cost are unchanged. All new slope predicates have at most \(\exp(O_{k,C}((1+J)L^\alpha))\) boundary complexity, including their frequencies. Indeed even the full enumeration of competing products and integers up to \(D_*^3\) has logarithm \(O_{k,C}(L^\alpha)\). The two-leg frame split does not add an arithmetic mask. The [single slope net](../../round48/lead/slope-net.md) counts paths of log cost \(O_{k,C}((1+J+R_*)(L^\vartheta+\ell))=o(L)\). The localization cost remains bounded after rooting since \(.98+\vartheta+\kappa<.986\).
* Thus take \(E_*=2.90,3.87,4.84\) for \(k=7,9,11\) respectively, and \(2.40,3.40,4.38\) for \(k=6,8,10\). Each is strictly below **both** \((.98(k-1)-.001k)/2\) and \(.98k-.986s-.001k\). The [few-tags §§1–2](../../round50/repository/few-tags.md) calculation outside the register needs one slot for the major arcs, freezing all others, and no spacing: \(\log P_i\asymp_C L^\alpha\) is below \((\log x)^\kappa\), and each \(P_i\) exceeds every fixed power of L. The ordered-list tensor argument therefore permits a bounded weight of the **whole** product. Both rough supports, summation of total endpoint mass before Hölder, and absence of a Perron cut give
\[
       |R|\ll x\big(\prod V_i^*\big)L^{1+\kappa-\delta/2-E_*/2},
\]
where \(V_i^*\) denotes the harmonic slot mass including its reservoir. This proves (4). In particular the cost would not follow from the same computation with an extra Perron loss L.

## 3. From a rectangle to all tests

Use the argument of [balanced §2](../../round65/lead/balanced.md) with one extra coordinate. Expand each block class in characters; the normalization cancels the number of characters in taking an upper bound for the supremum over residues. Fix the characters. Build ordinary grids of ratio \(1+L^{-30}\) in every cell, **also for the product** in \([D_*,1.1D_*]\). There are \(O(L^{30})\) grid intervals per axis, and arbitrary test boundaries cost \(O_k(D_*L^{-29})\) in the weighted discrepancy on a row. For a product boundary freeze the other \(k-1\) primes and count ordinary integers for the remaining coordinate in a range of length \(O(P_i L^{-30})\); the \(+1\) cost is smaller. Individual endpoints are simpler.

At fixed dyadic resolution on the \(k+1\) axes, put independent random signs on their cells. Each tuple has just one product cell, and orthogonality is on the **indices of cells**, not on the arithmetic values. The discrepancy array of rectangular cells on each row has Euclidean norm at most \(3^{(k+1)/2}\) times the first absolute moment of its signed contraction, by the second/fourth moment argument of R65. For each realization of the signs, the weight including the product sign is an admissible tensor in (4); the row sign is chosen after realization. Decomposing intervals into dyadic cells costs \(O_k((1+\ell)^{k+1})\). Thus (4) with a loss \(L^{o(1)}\) bounds the sum of the rowwise suprema at fixed m and partition.

Before merging cells, divide errors by \(D_*/\log U\). There are \(O_{k,C}((\log U)^k)\) cells; (4) pays back \((\log U)^{k-1}\). Sum over signs, partitions, and \(m\le L^{.01}\), with cost \(O_k(L^{.01})\). Repeated factors and output prime powers are negligible: repetitions cost \(O_k(D_*L/P_*)\) per row on one cell; fixing d, the output powers have total weight \(O(\sqrt{YD_*} L^2)\) even before restricting q. The model evaluation of [balanced §3](../../round65/lead/balanced.md) works separately on each cell with error \(\ll D_*L^{-20}\) by increasing \(B_0\): consecutive Bonferroni orders near \(2\ell\) use moduli \(\exp(O(\ell^2))\), within prime Bombieri–Vinogradov on a single slot, and the other primes use Siegel–Walfisz. Its local factor is exactly \(\mathfrak S(q)/(\varphi(m)^{j-1}J(q,m))\). The test extends to any product subinterval; partial summation removes \(\log(qd+h)\) at cost \(O(1/L)\).

Markov therefore discards a proportion \(\ll L^{-\nu+.01+\alpha+a+o(1)}\). In summing for any actual I, every contributing \(D_*\) is comparable with D. The indicated exponents give the first two lines of (1). Only the good cells have been used so far.

## 4. Why the even case does not require a group gap on a full layer

For even k, order the \(\log P_i\). Failure of (3) forces their maximum minus minimum to be at most \(10^6\ell\), by pairing the extreme terms first. For \(R<d\le2R\), all the primes in a bad cell are then in a log interval of length \(O_k(\ell)\) about \((\log R)/k\). The number of such ordered tuples is
\[
                \ll_{k,C} R(1+\ell)^{k-1}/(\log U)^k .                \tag{5}
\]
Indeed sum \(1/p\) for \(k-1\) variables over \(O_k(1+\ell)\) ordinary dyadic pieces apiece, using the prime number upper bound, then count the final prime using its upper endpoint \(2R/\prod_{i<k}p_i\) (necessarily at least U). The same reasoning with prime integrals proves the real-volume bound. Since \(\mathfrak S(q)\ll 1+\ell\), the unrestricted model on these cells is smaller than the error required. This also bounds every restricted model by positivity.

For each d from (5), the number of rows with \(qd+h\) prime is \(\ll_C Y/L^{\delta+1}\). For integer rows use Brun–Titchmarsh on \(dq+h\), noting \(d/\varphi(d)=1+o(1)\). For prime rows use the dimension-two upper-bound sieve on \(q,dq+h\): the product correction at odd primes divides into factors \(1+O(p^{-2})\) off d and \(1+O(1/p)\) at the at most k odd prime divisors of d. For product rows fix the prime \(r\asymp Y^{.4}\) first, sieve \(s,drs+h\) in the second prime interval (one more exceptional prime), and sum over r. In both uses the counting remainder on squarefree n is \(O(2^{\omega(n)})\), so a sufficiently small fixed power of the interval scale suffices; no conjecture on simultaneous primes is used.

For each dyadic R discard rows having more than \(R/(L^{1+.0002}\log U)\) true hits in the entire bad strip. By (5) and the preceding bound, after summing over \(O_{k,C}(\log U)\) choices of R the discarded fraction is
\[
                \ll L^{.0002-(k-2)\alpha+o(1)}=O(L^{-.0002}).
\]
An arbitrary I needs at most two such dyadics. There is no union cost for subboxes or residues, since even the full count on the strip was charged. This proves the last line of (1), without pretending that every thin box near the diagonal has a relative estimate at even k.
