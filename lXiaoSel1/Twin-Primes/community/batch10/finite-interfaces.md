# CY · When tensorizing the cheapest cylinder expansion works

## 1. Question and formula

Let \(E_i\) be nonempty finite sets for \(1\le i\le k\) and \(f_i:E_i\to[0,\infty)\) nonzero. A cylinder prescribes one value in each of any chosen subset of coordinates; the other coordinates are free. The empty prescription is allowed. For nonnegative F on the product, let \(b(F)\) be the least sum of coefficients of an exact representation of F by a nonnegative linear combination of cylinder indicators. Such a minimum exists by using singletons and then compactness. Determine precisely when
\[
                  b\left(\prod_i f_i\right)=\prod_i b(f_i).
\]
Can checking each pair replace checking the full product?

Put \(q_i=|E_i|,\ m_i=\min f_i,\ s_i=|\{f_i>m_i\}|\). **Answer:** for every pair \(i\ne j\) with both minima positive one must and need only have
\[
        (s_i-1)_+(s_j-1)_+\ \le\ (q_i-s_i)(q_j-s_j).                  \tag{1}
\]
In particular the pair test is exact. The minimum values matter through their vanishing; the actual positive increments above them do not enter the test.

## 2. Proof

In one coordinate the optimum is \(b(f_i)=m_i+\sum_x(f_i(x)-m_i)\): one may pay for a constant through \(m_i\), and each remaining singleton must be paid separately. Multiplying expansions gives the upper bound.

If \(m_i=0\), a cylinder with positive coefficient cannot leave i free: it would be positive at a point where the product must vanish. Thus each slice with \(f_i(x)>0\) must pay its own cost and \(b\) factors exactly in that coordinate by homogeneity. Remove such coordinates. Constants are included in the argument below.

Write \(A_i=\{f_i>m_i\}\). If (1) fails, the two-dimensional product expansion includes a positive constant and has positive coefficients at every point of \(A_i\times A_j\). Replace an equal small amount of both, using
\[
      1+1_{A_i}1_{A_j}=1_{A_i}+1_{A_j}+1_{A_i^c}1_{A_j^c}.
\]
Each finite set on the right is expanded by its values, not taken as a single allowed prescription. The old cost \(1+s_i s_j\) exceeds the new cost \(s_i+s_j+(q_i-s_i)(q_j-s_j)\). Tensor with the other optimal expansions to get strict improvement.

Conversely assume (1). Define signed point weights \(y_i=1\) on \(A_i\), \(y_i=(1-s_i)/(q_i-s_i)\) on its complement, having sum 1. Let y be their product. Its mass on any cylinder is the product of the point weights on the prescribed coordinates. Every nonnegative point weight is at most 1. An odd number of strictly negative point weights gives mass at most zero; for an even number group them in pairs, each product at most 1 by (1). Hence every cylinder has y-mass at most 1. Testing any admissible expansion against y proves its cost is at least \(\prod_i\sum_x y_i(x)f_i(x)=\prod_i b(f_i)\), as required. The argument allows **one** negative weight of arbitrarily large magnitude if every possible partner compensates it. Bounding each absolute value by 1 instead would lose the sharp criterion.

For example two copies of \((1,2,2,2)\) admit the strict replacement above; together with \((1,2,2)\) instead of the second copy there is still strict improvement, since \(2\cdot1>1\). But \((1,2,2,2)\) paired with \((1,1,2,2)\) gives equality at the boundary. A zero minimum changes the situation even if the number of elevated points is unchanged.

## 3. Application to two hits in the same congruence row

For two distinct large primes p and q, choose \(n_0\equiv0\bmod p,\ n_0\equiv-2\bmod q\), and \(n=n_0+pqk\). For n to have least prime factor p and \(n+2\) to have least prime factor q, the forbidden residues of k at \(\ell\) are the roots of \(n=0\bmod\ell\) if \(\ell<p\), and of \(n+2=0\bmod\ell\) if \(\ell<q\). These are exact simultaneous tests, not two independent sieves. Call this union \(A_\ell\), of size r. At 2 it has one member, at odd primes below both p and q it has two, between them one, at p and q themselves none (the second form is a nonzero constant at p and vice versa when tested). Other primes have no condition.

For the gap d between two **k indices** let
\[
 K_\ell(d)=\frac{1-|A_\ell\cup(A_\ell-d)|/\ell}{(1-r/\ell)^2},
 \qquad K(d)=\prod_{\ell\le\max(p,q)} K_\ell(d).
\]
This local function has mean 1 over d mod \(\ell\). It is nonnegative. For \(r=2,\ell\ge5\), exactly three classes have elevated weight: 0 and \(\pm2(pq)^{-1}\) mod \(\ell\). For r=1 only 0 has elevated weight. At 2 and 3 the kernels are respectively \(2\,1_{2\mid d}\) and \(3\,1_{3\mid d}\); checking just a zero gap misses these obstructions. For \(\ell\ge5\), \(K_\ell\) has minimum \(m_\ell=\ell(\ell-2r)/(\ell-r)^2\), by disjointness on at least one shift, and
\[
                   b(K_\ell)=1+\frac{r^2(\ell-1)}{(\ell-r)^2}.
\]
Thus (1) holds (at most 3 high points and at least 2 low ones when r=2 and \(\ell\ge5\)). By the Chinese remainder theorem each cylinder is exactly one residue class for a **divisor** of the squarefree full period. Consequently
\[
           b(K)=\prod_\ell b(K_\ell)\ll(\log X)^4
                 \qquad (p,q\le\sqrt X)
\]
by Mertens' product formula, since the large factors are at most \(1+4/\ell+O(\ell^{-2})\). Counting each residue class over any interval I of consecutive integers costs strictly less than one in absolute rounding, independently of where I starts. Therefore
\[
                   \left|\sum_{d\in I} K(d)-|I|\right|\le b(K).             \tag{2}
\]
It is the **nonnegative cylinder coefficient cost** that was proved optimal, not the discrepancy itself. Equation (2) applies to local densities over a full translation period. It does not estimate a specific incomplete arithmetic row.
