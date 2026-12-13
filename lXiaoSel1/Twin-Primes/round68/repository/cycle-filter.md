# R68 · A cycle filter for the double-full register block

**Status.** Local paper proof, conditional on the earlier proof-level reconstruction of [Hughes v1 §§4–8](https://arxiv.org/html/2612.15815v1), not a quotation of a printed statement. We use the independently written [finite cycle lemma](../../round66/correlation/rainbow.md) and [two-step](../../round67/repository/two-step.md) for the single-full block. The new step is to delete two *arithmetic* families of rare, unlabelled witnesses before using that graph lemma. There is no assertion for a multiplier of one.

## 1. Scope and common tests

Take \(K=2s=6,8,10\), \(L=\log x,\ \ell=\log L\), \(P=\min P_i,\ Y=\prod P_i,\ T=\sqrt Y\). Each disjoint prime slot lies in \((P_i,2P_i]\) and has harmonic mass \(L^{-.001}\le V_i\le1\). Take \(J=\lfloor L^{.98}\rfloor,\ R=\lceil L^{.986}\rceil,\ B=KR\). We remove the group-gap requirement (3) from [small-balanced §2](../../round66/lead/small-balanced.md) for the even cases, with no change of the exponents \(E_*=2.40,3.40,4.38\), respectively. This also works in the fixed-power-of-log setting of R67 on increasing the common starting exponent to at least \(10^{15}\) and retaining the earlier initial-height requirements. In both applications the parameters satisfy
\[
 L^{10^{15}}\le P,\qquad P_i\le P^{O(1)},\qquad \log P\ll L^{.001}.
\]
Only the range not already treated is relevant. Sort \(P_1\ge\cdots\ge P_K\). If the product of the top s divided by that of the rest is at least \(L^{10^6}\), use R67 and small-balanced directly. Otherwise \(P_1/P_K\le L^{10^6}\); in what follows, with \(\eta=10^{-6}\), **any** product of d primes in distinct slots lies in
\[
                      [P^d,P^{d+\eta}]\qquad(1\le d\le K).            \tag{1}
\]

At a state \((z,G)\) write \(P_G=\prod G,\ v=\tau(w_z)/\tau(z)\), with \(\det(z,w_z)=1\). Every omission deletes one prime per slot, their product a; write \(D=P_G/a\). A raw transfer to a list containing the new primes of product b gives a primitive position
\[
             z'=(P_G-Db)w_z+h z,\qquad |(P_G-Db)v+h|\le16.             \tag{2}
\]
The primes of b are outside G. If a line at each such prime is prescribed, h is fixed modulo that prime or the transfer is impossible: the coefficient of \(w_z\) reduces to the unit \(P_G\). In particular for **two** transfers sharing a half Q of their arriving tuple and respecting the same prescribed lines, write their products \(b=Q Z,\ b'=Q Z'\). Then
\[
                  \|(DZ-D' Z')v\|\le32/Q.                            \tag{3}
\]
This uses neither the other lines nor the primitivity of the two positions. The same statement holds for larger shared sets.

Retain the state and edge tests in R67, except replace the half-product grouped test by the same grouped test on **all** sets of \(s+1\) slots. By (1) each such anchor/rest ratio is at least \(P^{2-\eta}\). Thus any given \(s+1\) arrivals and lines fix the omission and the rest of the arrivals, by [R58b §2](../../round58/repository/opposite-counts.md). Strengthen R67 (2) by replacing its \(P^{-1/20}\) by \(P^{-\eta}\); in particular,
\[
                  \|D v u\|\ge P^{-\eta}/u\qquad(1\le u\le Y^3).      \tag{4}
\]
The union bound in R67 gives failure measure \(O_K((J+1)^{2K}P^{-\eta}\log(2Y))\). Apply the additional deletions below at **both** ends and only to raw edges. We estimate their expected mass, for each fixed G and omission, over uniform v and the independent slot draw, restricting to valid fresh arrivals and (4). No frame labels occur in a deletion or state test.

## 2. A short conflict involving one omission prime

Fix a half partition into two s-subsets. Use either orientation. We first delete a raw draw \(QZ\) if for some competitor (3) holds with an omission \(D'\), a product \(Z'\ne Z\) on the same complementary slots outside G, and
\[
                  p\mid DZ-D'Z'
\]
for a prime p omitted by both transfers. Here and below “omitted by D” means \(p\mid P_G/D\). Both D and \(D'\) are units at p. Thus \(Z'\) is in one residue class modulo p, giving \(O_K(1+P^{s+\eta-1})\) possibilities. The coefficient \(DZ-D'Z'\) is nonzero by separation of G from the arrivals. The union costs \(O_K((J+1)^K P^{-1+\eta})\) in slope measure, uniformly for every actual draw.

A second deletion uses the following witness, with the given transfer first, \(Z_1=Z,\ D_1=D\). There are \(2\le h\le5000\), slot products \(Z_1,\ldots,Z_h\), and two omissions \(D_i,D'_i\) at each step, with \(Z_{h+1}=Z_1\), satisfying
\[
           C_i=D_i Z_i-D'_i Z_{i+1},\qquad
           \|C_i v\|\le32/P^s,\qquad
           p\nmid C_1,\quad p\mid D_i,\ p\mid D'_i\quad(2\le i\le h) . \tag{5}
\]
Here p is a prime omitted by \(D_1\). The other halves need not be specified at all. Whenever a simple cycle in the projection has an omitted prime occurring just once, or only twice at a common vertex, put that vertex on the Q side and order the cycle starting with one occurrence of p. At each successive Q-vertex compare its two incident edges by (3). At the first vertex either the other edge does not omit p (and the complementary product is a unit there), or it does and the first deletion ensures \(p\nmid C_1\). Thus (5) follows. This explains why the test suffices even though it makes no reference to other lines.

To pay (5), fix the omission pattern, p and \(Z_1\). Write \(v=(u+j)/p\), with u uniform on the circle represented in \([0,1)\) and j uniform on \(0,\ldots,p-1\). All comparisons except the first are independent of j. Starting with \(Z_{h+1}\), work backwards through steps h to 2. At each step the candidate points \(D_i Z_i v\) on the circle are separated by at least \(P^{-s-2\eta}\), by (4) and (1). This assertion can be made **before** selecting j: if there is a surviving lift use any one, since \(p\mid D_i\); otherwise there is nothing to count. Thus the number of candidates at each step is \(O_K(P^{2\eta})\). The first comparison now costs \(O(1/p+P^{-s})\) over j, since \(p\nmid C_1\). The union over all fixed patterns costs at most
\[
              O_K((J+1)^{10000 K} P^{-1+10000\eta}) .                 \tag{6}
\]
In particular the tests remove all cycles of the first kind in the finite lemma, yet are negligible even for the stated fixed starting exponent.

## 3. The high-multiplicity alternative

Apply [rainbow §4](../../round66/correlation/rainbow.md) with \(H=[s-1]\) and indices \(s,s+1\). The two left projections have nominal product at least T: for the smaller, compare \(P_1\) to \(P_s\), \(P_j\) to \(P_{s+j}\) for \(2\le j\le s-1\), and \(P_{s+1}\) to \(P_{2s}\). The complementary products are therefore at most \(2^s T\) in actual size.

Suppose that the high-multiplicity family in that lemma survives. Fix its common omission D and the common arriving H-symbols. Consider the lattice
\[
       \big\{(d,Dvd-n):d,n\in\mathbb Z\big\}
\]
of determinant one, in the rectangle \(|d|\le2^sT,\ |Dvd-n|\le32/T\). There are more than \(L^{.355}\) distinct points in it: fix any one left projection value and one incident transfer. Compare with the other transfers at that value using (3), taking the differences of the complementary products. These are distinct by disjointness and unique factorization. As the rectangle has bounded area, **all** its lattice points are collinear, by the triangulation bound of R67 §3. The origin is among them. They are thus integer multiples of a primitive lattice vector whose first coordinate q is positive. In particular
\[
             T P^{-\eta}/32\le q\le 2^s T,\qquad
                        \|Dqv\|\le32/T.                              \tag{7}
\]
Here the lower bound uses (4); any nonzero point has nonzero first coordinate. This argument uses the bounded area, not a uniform-spacing estimate with constant independent of P. It is the reason for selecting the two particular projections.

The graph of the last two distinguished coordinates given by the family has a simple cycle of length \(r=4\) or 6. Let \(W_i\) be the product of the \(s+1\) arriving primes off H on the i-th edge, and \(p_i\) the common distinguished prime at the intersection of edges i and \(i+1\), cyclically. The \(p_i\) are pairwise distinct. The two edges share **only** that one prime off H since \(s+1\) shared primes anywhere would force the whole tuple. Thus, by (3) and the common lattice just considered, there exist integers \(t_i\) with
\[
        W_{i+1}-W_i=q t_i p_i,\quad
        0<|t_i|\le 32\cdot2^s P^\eta,\qquad \sum_{i=1}^r t_i p_i=0. \tag{8}
\]
Moreover \((W_1,q)=1\): any prime dividing both would divide every \(W_i\), hence equal each of the distinct \(p_i\).

The final raw deletion forbids a witness to **only the following necessary conditions** on an actual draw. Use \(W_1\) from the draw off H, and require (7), primitivity \((W_1,q)=1\), distinct primes \(p_i\in[P,P^{1+\eta}]\), the bounds on the \(t_i\) and the zero sum in (8), and
\[
              W_1+q\sum_{j<i} t_j p_j\equiv0\pmod {p_i}
                     \qquad(1\le i\le r).                           \tag{9}
\]
No other transfers are needed for the predicate. The first edge of the postulated cycle would have been removed.

To pay it, there are \(O_K(P^{r\eta})\) choices of the nonzero coefficients \(t_i\), and at most \(P^{(r-1)(1+\eta)}\) times a constant choices of the primes: the last is forced by the zero sum. For each such choice, (9) defines a rank-two integer lattice in \((W_1,q)\) of determinant \(\prod_i p_i\ge P^r\) by CRT in the first coordinate. Count only primitive integer points in the symmetric rectangle
\[
          |W_1|\le P^{s+1+\eta},\qquad |q|\le 2^s T.
\]
They number \(O_K(1+P^{2s+1+2\eta-r})=O_K(P^{2s+1+2\eta-r})\), by triangulation again (a line through zero has at most two primitive points); here \(r\le6\le2s\). The total number of witness pairs is therefore \(\ll_K P^{2s+13\eta}\). Each fixes the entire off-H arrival, at probability at most \(L^{.001(s+1)}P^{-s-1}\); the H draw has total probability one. Each also confines v to a set of measure \(O(1/T)\) by (7). Thus for each omission this last deletion costs at most
\[
                           O_K(L^{.001(s+1)}P^{-1+13\eta}).            \tag{10}
\]
This step does not assume independence between a q found from a slope and the cycle: it sums a union bound over **all** integer pairs.

## 4. Integration into the estimate

For each omission make having deleted mass at most \(P^{-1/4}\) a state test, for the union of the §2 and §3 rules at that endpoint. From (6), (10), the first deletion estimate, Markov and the \((J+1)^K\) omissions, this test fails on slope measure \(O_K(P^{-1/2})\). All enumerations have logarithmic size \(O_K(\log P+\ell)\) before multiplying by the list product in the circle frequencies. Including frequencies the logarithmic complexity is \(O_K((1+J)\log P+\ell)\), because 10000 is fixed. The tests require no path congruences. Both one-step and trace comparisons in R57 §3 therefore still apply: the forward lost clean mass is \(O_K(P^{-1/4})\), the reverse is \(O_K(1)\) before interchanging orientations; arithmetic losses on states include the factor \(O_K(L^{12000})\), negligible even in (4). For the trace use \(J L^{.002}=o(R)\), \(R L^{.002}=o(L)\) and the same single-slope net. These tests are only on raw transfers; the major comparison is unchanged.

At a double-full endpoint take all compatible arriving tuples, labelled by the omitted tuple. They use at most B available primes per slot. Any arriving tuple has at most one omission and only boundedly many positions, by the \(s+1\) grouped test and (2). No two different tuples agree in \(s+1\) coordinates. In this graph §2 eliminates the marked-cycle alternative and §3 eliminates the high-multiplicity alternative. The finite lemma therefore bounds the total number of tuples by \(O_K(L^{.40}B^s)\). This works at either endpoint. The resulting Schur bound for the double-full block is
\[
               O_K\left(L^{.001K+.40}\frac{B^s}{(J+1)^K}\right).
\]
The exponents saved are \(2.516,3.488,4.460\). The single-full block opposite an empty side is still bounded by R67 §§2–5, with respective savings \(2.447,3.426,4.405\); the two-step proof disregards extra masks when counting bad edges. Proper excitations and comparisons remain as before. Both displayed lists strictly beat the required exponents in §1. Thus (4) of small-balanced holds on the former bad diagonal cells as well, using its product-tensor and output-rectangle argument. In particular **the second line of small-balanced (1) holds without the group gap**, including equal individual short intervals and individual admissible classes up to its stated absolute error. For a relative estimate, as always, the main term must exceed this error by a growing factor.
