# XP. Matchings with a prescribed cut at every threshold

**Finite theorem and proof.** No integer equidistribution or prime theorem is claimed. The objects are distinguished, including inside one class.

## 1. Statement

Two sets of n objects are split into the same ordered list of k classes; class i has \(a_i\) left, \(b_i\) right objects. Empty classes are allowed. Fix integers \(d_1,\ldots,d_k\), and quotas \(0\le l_i\le u_i\). Count bijections from left to right for which

* at cut i exactly \(d_i\) pairs have **one endpoint, but not both**, in the first i classes;
* at least \(l_i\) and at most \(u_i\) pairs have both endpoints in class i.

Give a product formula using at most one free summation index per factor **in the no-diagonal case** \(u_i=0\), and at most two for general quotas. Prove a necessary and sufficient feasibility criterion requiring only a bounded number of integer comparisons and arithmetic operations per class, irrespective of class sizes. Decide whether feasibility at every cut separately under the same quotas suffices.

## 2. Product formula

Let \(F_i=\sum_{j\le i}a_j,\ G_i=\sum_{j\le i}b_j,\ H_i=(F_i+G_i-d_i)/2\). Use \(F_0=G_0=H_0=d_0=0\). Necessarily \(H_i\) is the number of pairs entirely inside cut i. Return zero unless \(d_k=0\), all \(H_i\) are integers between 0 and \(\min(F_i,G_i)\), and they are nondecreasing.

For each i abbreviate
\[
 a=a_i,\quad b=b_i,\quad L=F_{i-1}-H_{i-1},\quad R=G_{i-1}-H_{i-1},
 \qquad r=H_i-H_{i-1}.
\]
Put \(M(c,d,t)=\binom ct\binom dt\,t!\), zero outside \(0\le t\le\min(c,d)\). Then the answer is the product over i of
\[
 \sum_{z=l_i}^{\min(u_i,a,b,r)}
  M(a,b,z)
  \sum_{x=0}^{r-z}M(L,b-z,x)\,M(R,a-z,r-z-x).                    \tag{1}
\]
An empty sum is zero. First form z same-class pairs. From the old L unmatched left objects, send x into the remaining new right pool. Match \(r-z-x\) old right objects to new left ones. These choices are independent given the selected z pairs. There are no old–old pairs to add: every pair is formed exactly when its later class arrives. Remaining objects need not have a designated future partner. At the next step only their numbers, not their names, affect the number of extensions. This proves (1) by induction; \(H_k=n\) leaves no unmatched objects. When all \(u_i=0\), z is forced to zero.

## 3. Linear-time feasibility, and incompatible cuts

Test the preliminary conditions and the nonemptiness of \(I=[l_i,\min(u_i,a,b,r)]\) at each class. The local factor is positive precisely if
\[
               \max_{z\in I\cap\mathbb Z}
             \big\{z+\min(L,b-z)+\min(R,a-z)\big\}\ge r.          \tag{2}
\]
Indeed for fixed z the two old-to-new counts fill **all integers** between zero and their summed capacities. The expression in braces is affine between its integer breakpoints \(b-L,\ a-R\), so testing the two endpoints and either breakpoint in I suffices. This proves the stated feasibility bound in the arithmetic operation model; it is not a bit-complexity claim for the generally enormous count.

Separate feasibility can fail to imply joint feasibility even with one object per class on each side and all diagonals forbidden. For \(n=k=6\) use
\(d=(2,0,2,0,2,0)\) but change just the third entry to 6. The original vector arises from \((12)(34)(56)\) in cycle notation. The modified third entry alone is attained by \((14)(25)(36)\). But after cut 2 no old object is left and the third entry can be at most 2. This example already violates a preliminary monotonicity check. For a stronger obstruction with monotone integral \(H_i\), take **n=k=5**, again all singleton classes and forbidden diagonals, and \(d=(2,0,0,2,0)\). Every cut by itself is feasible: the zero at 2 by \((12)(345)\), the zero at 3 by \((123)(45)\), and the outer cuts by either. Here \(H=(0,2,3,3,5)\), so at class 3, \(L=R=0,\ r=1\). The needed pair is forbidden.

## 4. How to use, and not use, this count

For a list of genuine pairs of composites with least prime factors above 2, order the possible prime tags. Left and right endpoints are labelled by their occurrences. An equal tag across a pair would divide 2, so use \(u_i=0\) if each class is one prime. When grouping several tags, same-class pairs can occur and (1) with loose quotas gives only a relaxation: separate checks for the exact tags are lost. At any cut the \(2\times2\) table in **low, high** order is
\[
  \begin{pmatrix}H_i&F_i-H_i\\G_i-H_i&n-F_i-G_i+H_i\end{pmatrix}.
\]
Thus the high-given-high minus high-given-low difference of [DT](two-colours.md) is \((nH_i-F_iG_i)/(F_i(n-F_i))\) if both rows are present. Changing \(d_i\) by two changes \(H_i\) by one in the opposite direction. For four distinct singleton odd primes, \((12)(34)\) gives +1 at cut 2, whereas \((13)(24)\) gives −1, with identical marginal tag counts and no fixed point. Pairwise congruence compatibility (CRT) is not an arithmetic matching theorem.

One may compute the full null distribution at chosen thresholds by summing (1) over the unspecified cuts. This is a useful adversarial check on what follows from label inventories; **the actual pairing by the shift 2 is not sampled uniformly**. In particular the finite theorem is not a proof of (DT).
