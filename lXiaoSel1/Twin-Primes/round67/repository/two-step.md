# R67 · An elementary two-step filter for a fully excited register side

**Status.** Local paper modification of [Hughes v1 §§4–8](https://arxiv.org/html/2612.15815v1#S7), using [R57](../../round57/repository/compact-registers.md), [R58b §2](../../round58/repository/opposite-counts.md) and the finite-start and price checks there. The new estimate in §§2–4 handles a single full excitation opposite an empty side. It imposes no dominance ordering whatsoever. For two full sides this first version retains a **half-product gap**; it is not a claim about equal-sized slots in that case.

## 1. Parameters and significance

Use the fixed-polylog setting of R57 with \(K=6,8,10\). To distinguish the row scale from product sizes use \(x\) for the total scale and \(L=\log x\), and put
\[
 P_i=L^{F_i},\quad F_i\ge F,\quad P_* = L^F,\qquad
                         Y=\prod_{i=1}^K P_i.
\]
Comparable replacements of each \(P_i\), including using the log of the row scale, make no difference. Use disjoint prime slots in \((P_i,2P_i]\), each of mass \(V_i\ge L^{-.001}\), and fixed \(F_i\), with F sufficiently large (at least \(10^9\) and large enough for the finite-start checks). Assume one set \(\mathcal H\) of \(K/2\) slots has
\[
         \sum_{\mathcal H}F_i-\sum_{i\notin\mathcal H}F_i\ge 10^6.       \tag{1}
\]
This permits half the slots all near \(L^F\), the rest all near \(L^{F+10^6}\), where F can be arbitrarily large. The product exponent in the six-slot theorem of R57 may thus be \(6F+3\cdot10^6\) instead of \(10F+10^6\), using the same F and short intervals as there. Its eight-slot prime-row version likewise admits \(8F+4\cdot10^6\) instead of \(14F+10^6\). These are comparisons at a chosen cost F, not claims of optimal absolute exponents. The R57 conclusion compares an average of prime values \(qd\pm2\) with the local density on almost every odd integer or prime row q, where d runs over products of the selected primes. In particular \(d\ne1\).

Set \(J=\lfloor L^{.98}\rfloor,\ R=\lceil L^{.986}\rceil,\ B=KR\), and retain the source first state test, the R57 (2) proper-excitation test, and R58b's raw deletion with \(\mathcal H\) as grouped anchor. For clarity, with (1) the R58b condition compares the product of the unanchored slots with a second such product for any other omission, at circle separation \(32/\prod_{\mathcal H}P_i\) after multiplication by the remaining lists and the slope. The expected deleted weight is \(O_K((J+1)^K L^{-10^6})\) by the count of products, so the corresponding \(L^{-10^6/3}\) test for the lost draw mass per omission has the same margins as R57. In the all-excited case the anchor primes and their lines then determine at most one transition of lists. This grouped deletion will only be needed in §5 for **two** full sides.

Impose also the following simple slope test at every position z with list G. Choose \(\det(z,w_z)=1\) and use \(v=\tau(w_z)/\tau(z)\) as a real number. For each product H of the list after deleting one or two members in each slot, require
\[
 \|H v h\|\ge P_*^{-1/20}/h\qquad(1\le h\le Y^3,\ h\text{ integer}). \tag{2}
\]
The definition is independent of the representative. Failure has measure \(O_K((J+1)^{2K}P_*^{-1/20}\log(2Y))\) on the slope circle. The number and the multipliers of the boundary tests are within \(\exp(O_{K,F_i}((J+1)\log L))\); this is an ordinary state mask in the clean and arithmetic steps. Unlike R66 no estimate on the distribution of reachable sectors is needed.

## 2. From the empty side to two competitors

We follow [Hughes (5.5), (7.1)–(7.2)](https://arxiv.org/html/2612.15815v1#S7). Consider the raw block with \(I=[K],\mathcal S=\varnothing\). From the **empty-choice** side, the backward sum, fix a starting state \((z,G,E,\lambda)\). This need not have empty E. Fix the omitted primes from G, product b, and let D be the product of what remains. For an insertion of new primes with product a, the new list \(G'\) has product Da, the excited set is
\(E'=E\cup\{p:p\mid b\}\), and its labels are the old labels and \([z]_p\) at the removed primes. All of these are fixed **independently of a**. The new primes are disjoint from \(G\cup E\). Write the new position as
\[
             z'=l z+D x_1 w_z,\qquad x_1=b-a .
\]
Here and below the sign is the source convention \(\det(z,z')=D(b-a)\); the same equation holds in reverse upon swapping the two lists. All positions have \(1/16\le\tau(z)/\tau(z')\le16\). Replacing 16 by a fixed larger constant would work as well.

From this new state consider another raw transition of the same block back to a possible starting state, using a **different pair of lists of primes transferred** but sharing at least one of the omitted primes from \(G'\) with the tuple a. The returning insertion \(b'\) is chosen from \(E'\) and has its projective labels prescribed there. Split
\[
     a=cA,\quad D=Ho,\qquad a'=oA,\quad D'=Hc .
\]
Here A consists of the primes of a omitted again, and is nonempty as a tuple. In slots where the omitted prime is instead an old one from D, record those old primes (product o) and the corresponding new primes that stay (product c). Thus after fixing the subset of slots, the old choices and \(b'\), H and o are fixed; the label conditions at \(b'\) do not vary with the choices of A and c. We have
\[
 b,b',a\asymp_K Y,\qquad c\asymp_K o,\qquad
               1\le o\ll_K Y/P_* .                                  \tag{3}
\]
The empty product 1 for c and o is allowed. These choices of slots and old primes cost \(O_K((J+1)^K)\), and \(b'\) has \(O_K((B+K)^K)\) possibilities.

Let \(z''\) denote the position after the second step. As H divides both determinants with the intermediate position, the lines modulo every prime of H persist, and
\[
             z''=(1+u)z+H y w_z,\qquad (y,1+u)=1 .
\]
The second determinant \(\det(z',z'')=Hc(a'-b')\) now gives
\[
                  ly-o u x_1+b'c=ob.                                \tag{4}
\]
The support gives with absolute or K-dependent constants
\[
 \begin{array}{ll}
 |x_1|\ll Y,& |l+Dv x_1|\ll1,\\
 |y|\ll Yo,& |1+u+Hv y|\ll1.                                       \tag{5}
 \end{array}
\]
For the y bound, telescope \(z_2/\tau(z)\) over the two steps using the determinants, or eliminate \(x_1\) from (4) with the two bounded linear forms; the intermediate ratio is bounded below.

We always have
\[
                 y\ne0,\qquad (y,oc)=1 .                           \tag{6}
\]
Indeed \(y=0\) would imply \(1+u=1\) by orientation and primitivity; then \(ob=cb'\). As \((c,ob)=1\), this forces \(c=o=1,\ b=b'\), hence precisely the excluded identical transfer. A prime dividing both o and y would divide \(b'c\), impossible. A prime dividing c and y would divide \(ob(1+u)\) by (4) and \(x_1=b-cA\); it divides none of these factors.

We prove that for each set of fixed choices above the number of possible products a admitting such a competitor is
\[
                            \ll_{K,F_i} Y P_*^{-1/3}.                  \tag{7}
\]
Two distinct positions realizing one and the same list transfer need not be declared competitors; their total number for that transfer is bounded independently of all parameters.

## 3. Counting second positions

Write \(w_1=1+u,\ \rho=Hv,\ \lambda_0=P_*^{-1/20}\). We use the following elementary area fact. Points of an affine planar lattice of covolume T in a convex region of area V, if not collinear, number at most \(2V/T+2\): triangulate their convex hull with the points as vertices (including subdivided boundary edges); there are at least the number of points minus two triangles, each of area at least T/2. For primitive integer vectors in a centered symmetric region and a linear sublattice the same estimate up to an absolute constant holds even if collinear, by adjoining the origin; a single line through the origin has at most two primitive vectors.

The given lines for \(b'\) require \((y,w_1)\) to lie in a linear sublattice of determinant \(b'\). For each prime of \(b'\), the map \((y,w_1)\mapsto w_1z+H y w_z\) is invertible modulo that prime. The line condition has index exactly that prime, and the indices multiply by CRT. Thus for any \(T>0\) there are
\[
                O_K(1+T/Y)                                           \tag{8}
\]
possible second positions with \(|y|\le T\), by the symmetric strip \(|w_1+\rho y|\ll1\) and primitivity. Define
\[
                  d=(y,o u,b')=(y,u,b').
\]
We need the stronger estimate
\[
        \sum_{z''} d\ll_{K,F_i} o+\sqrt{Yo/\lambda_0} .              \tag{9}
\]
For each \(d\mid b'\) count those positions with \(d\mid y,u\). Their congruences have affine index at least \(b'd\): modulo d both coordinates are fixed, and at the other primes of the squarefree \(b'\) we still have the lines. If noncollinear there are \(O_K(1+o/d)\) by area. The additive 1 is unnecessary in that case since one triangle alone forces \(o\gg_K d\). If collinear and numbering N at least two, some difference of distinct points has
\[
   0<|\Delta y|/d\ll_K Yo/(Nd),\qquad
        |\Delta w_1+\rho\Delta y|/d\ll_K 1/(Nd).
\]
Indeed order along the line in the rescaled box and use two consecutive neighbors. If their y coordinates agree, primitivity gives no direct spacing, but the line is then vertical in these coordinates; since \(d\mid\Delta w_1\), one has \(Nd\ll1\), already sufficient. For the nonvertical case apply (2) with \(h=|\Delta y|/d\), obtaining \(Nd\ll_K\sqrt{Yo/\lambda_0}\).

**Singleton issue.** When only one point has the prescribed congruences, we also have \(d\ll_K\sqrt{Yo/\lambda_0}\): use (2) directly with \(h=|y|/d\), which is nonzero by (6), and \(|u+\rho y|/d\ll1/d\). There are at most \(2^K\) divisors of \(b'\). This proves (9).

## 4. Counting first choices at fixed second position

For fixed \(u,y\), the unknown integer triple \((x_1,l,c)\) lies on plane (4). Apply the linear rescaling
\[
      (x_1,l,c)\longmapsto
        (x_1/Y,\ l+Dv x_1,\ c/o).
\]
The image lies in a fixed bounded box. The covolume of the planar affine lattice in these coordinates is at least \(b'/(Yd)\gg_K1/d\). Indeed the normal \((-ou,y,b')\) has content d; the cross product of two independent integer difference vectors is a nonzero integral multiple of the primitive normal. In the rescaling that cross product transforms by the inverse transpose times \(1/(Yo)\), and its third component has magnitude at least \(b'o/(Yod)\). Hence whenever the triples are not collinear they number \(O_K(d)\) by area. Summing these cases uses (9).

For the collinear cases, one point per second position costs \(O_K(1+o)\) by (8). Otherwise:

* If c varies and \(x_1\) is not of the form \(b-\text{constant}\cdot c\), take two points \((x_i,l_i,c_i)\) with different c. Every c divides the same nonzero integer
\[
                   (c_2-c_1)b-(c_2 x_1-c_1 x_2),
\]
because \(c\mid b-x_1\) for every actual choice. Its absolute value is \(O_K(Yo)\); it has \(P_*^{o(1)}\) divisors, since Y is a fixed power of \(P_*\). Each c fixes the point. The total is \(O_K((1+o)P_*^{o(1)})\), where plain o denotes the old-prime product.
* If c varies and \(x_1=b-Ac\) with A constant, then
\[
       ly=ob(1+u)-c(o A u+b').
\]
By (6) and \((y,1+u)=1\), one has \((y,o A u+b')=(y,b)\); this follows by taking the gcd with y on both sides after moving the term in c across. Thus c is restricted to one class modulo \(|y|/(y,b)\). The number at this position is \(O_K(1+o(y,b)/|y|)\), with \(o(y,b)\) denoting the **product** of o and the gcd. Use \((y,b)\le\min(|y|,O_K(Y))\). On each dyadic shell \(|y|\asymp T\) the second summand contributes \(O_K(o)\) after (8), both above and below \(T=Y\). The full price is \(O_K((1+o)\log(2Y))\).
* Finally suppose c fixed. Put \(g_1=(y,u)\), taking absolute gcds. Consecutive lattice differences have \(c\mid\Delta x_1\) and \(y\Delta l=o u\Delta x_1\). By (6), their step in \(x_1\) is a nonzero multiple of \(cy/g_1\), and the step in \(l+Dv x_1\) is the same multiple of \(oc(u+\rho y)/g_1\). If N points occur, \(N\ge2\), their extreme steps give
\[
          |y|/g_1\ll_K Y/(oN),\qquad
           |u+\rho y|/g_1\ll_K1/(o^2N).
\]
Apply (2) with \(h=|y|/g_1\), giving \(N\ll_K\sqrt{Y/(o^3\lambda_0)}\). Thus after (8) these multiple-point cases cost \(O_K(\sqrt{Y/(o\lambda_0)})\).

Since \(1\le o\ll_K Y/P_*\), all terms are \(O_{K,F_i}(Y P_*^{-1/3})\). Each a equals \(b-x_1\), proving (7). In particular the full count does not assume that a random residue constraint is typical of the given frame labels.

## 5. Norms and row price

In the raw block just treated, designate an edge bad if the second transition in §2 is possible, good otherwise. This is **only a matrix split on the line frame**, not an extra state restriction in arithmetic. From the fixed empty-choice side at fixed b, by (7) and the number of possibilities in §2, the total backward Schur mass of the bad edges is at most
\[
             O_{K,F_i}\left(V^{-1}(J+1)^K(B+K)^K P_*^{-1/3}\right),
                  \qquad V=\prod_i V_i,
\]
using at most a constant number of positions per a and \(\prod_i\nu_i(a_i)\ll_K 1/(VY)\). Average over b. The opposite sum is crudely \(O_K(B^K/V)\). Thus the bad block has negligible norm. For a fixed fully excited endpoint of the good block, the omitted tuples a for distinct list transfers are pairwise disjoint: shared prime would mark them bad. There are at most \(J+1\) such tuples, regardless of the number of excited registers. Therefore its forward Schur mass is \(O_K(V^{-1}(J+1)^{1-K})\); its backward mass is \(O_K(1)\). The same holds for the opposite orientation.

If either side is properly, nontrivially excited, use R57 as before, and for comparisons use Hughes Lemma 27. For both sides fully excited, the grouped mask of §1 allows at most \(B^{K/2}\) list transfers per side. The empty/empty sector retains the clean bound; the grouped edge deletion has the same negligible clean perturbation as R57. Combining these estimates the two relevant bounds for the norm are
\[
       O_K\big(L^{(.001K-.98(K-1))/2}\big),\qquad
       O_K\big(L^{.001K+.986K/2-.98K}\big).
\]
The savings exponents at K equal to \(6,8,10\) are respectively \(2.447,3.426,4.405\) on the first side and \(2.916,3.888,4.860\) on the second. Each exceeds the required \(E_*=2.40,3.40,4.38\) in that order. Thus the same prices hold as in R57. The same arithmetic slope-net argument applies with (2), its failed measure and test complexity from §1. In particular there is no cost from introducing frame-dependent tests in (8.7)–(8.9).

For completeness, in the R57 local mean-square check replace \(D_{\rm mult}\le P_K^2\) (here \(D_{\rm mult}=\prod P_i\)) by \(D_{\rm mult}\le(\max P_i)^K\) and use a largest slot in that argument. This still gives \(6^{\omega(|d-d'|)}=(\max P_i)^{o(1)}\) off diagonal. The Euler expansions, finite-height parameter checks, and slot-by-slot prime input apply unchanged. Thus with the short fixed intervals from R57 the six- and eight-factor row laws there hold under (1) without any larger single factor. This intermediate version makes no claim for two selected slots or for an exact Euler main term on every row.
