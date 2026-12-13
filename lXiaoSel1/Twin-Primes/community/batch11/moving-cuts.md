# Why moving the two cuts can erase the target

**Diagnostic, not a separate problem.** Use the true ordered composite pairs of [DT](two-colours.md). Replace its cuts by \(X^{1/(2k)}\) for survival and \(X^{1/k}\) for high. Write \(G_{X,k}\) for the same conditional difference. Here k is real, \(L=\log X,\ \ell=\log L,\ k\to\infty\) arbitrarily slowly, \(k\le L/\ell^3\). With exactly the same H and b as in DT,
\[
               4e^{-2\gamma}k^2 G_{X,k}=b-1+o(1).                 \tag{1}
\]
In particular \(G_{X,k}\to0\) unconditionally. Keeping a fixed negative tolerance on a moving sample is therefore uninformative. At natural scale a lower target of −1 on the left is just \(b\ge0\) asymptotically. Improving −1 by a fixed amount, even in upper limit, asks for a positive normalized twin-prime count. None of these statements replaces the fixed-cutoff DT comparison.

## 1. Genuine one-sided and two-sided survival

Write \(y_i=X^{1/i},\ i\in\{k,2k\},\ \kappa=e^{-\gamma},\ p_X=L(\pi(2X)-\pi(X))/X\). We claim
\[
 [Y_i,Y_j]=\kappa^2 ij+o(1),\qquad
 [P,Y_i], [Y_i,P]=p_X\kappa i+o(1)                                  \tag{2}
\]
where the second equality applies separately to either bracket. These are **absolute** errors in H units. To prove them let \(z=X^{1/k}\). In the first bracket restrict n to be odd, and at each odd prime \(r\le z\) exclude \(0\bmod r\) when \(r\le y_i\), and \(-2\bmod r\) when \(r\le y_j\). Let \(\nu_r\) count these distinct residues. On full periods the surviving fraction (including parity) is exactly
\[
 \tfrac12 \prod_{2<r\le z}(1-\nu_r/r)
      = S(\min(y_i,y_j))V(y_i)V(y_j),
\]
where \(V(y)=\prod_{r\le y}(1-1/r)\),
\(S(y)=2\prod_{2<r\le y}(1-1/(r-1)^2)\).
For prime input the other side has one forbidden reduced class modulo each odd \(r\le y_i\), hence model factor
\(\prod_{2<r\le y_i}(1-1/(r-1))=S(y_i)V(y_i)\).
The endpoints of a translated dyad account for \(O(1/H)\).

Here is the uniform passage to the actual counts, needed especially when k grows very slowly. Use odd-prime bands
\(z^{1/2^{j+1}}<r\le z^{1/2^j}\) for integers \(j\ge0\); empty bands do nothing. Within each band the sum of local hit probabilities, either \(\nu_r/r\) or \(1_{r\le y_i}/(r-1)\), is bounded by an absolute C from Mertens. Each probability is at most \(2/3\), so survival in a band is at least \(c=\exp(-3C)\). Let \(K=\lfloor k/100\rfloor\), eventually large. On the actual number of hits in band j take inclusion–exclusion through order \(2K+2j\) for \(U_j\), and one order more for \(L_j\). Thus \(L_j\le I_j\le U_j\), with \(I_j\) the no-hit indicator. Bound joint survival above by \(\prod U_j\) and below by
\[
      \prod U_j-\sum_j(U_j-L_j)\prod_{m\ne j}U_m.
\]
This follows by telescoping, using \(U_j\ge I_j\ge0\). Under the independent local model, the ratio of either bound to exact survival differs from 1 by
\[
 O\left(\sum_{j\ge0}\frac{C^{2K+2j+1}}{c(2K+2j+1)!}\right)=o(k^{-A})
\]
for each fixed A. Indeed the excess in any band is bounded by the expectation of the first extra binomial coefficient, and one can use the exponential of the sum to control the product.

Every divisor in either expansion is squarefree with log to base X at most
\((4K+6)/k<.1\) eventually. No divisor occurs twice within a bound: the band exceeding its ordinary upper order, if present, is unique. On integers the count for each compatible residue class has rounding error at most one; the total is \(O(\sum_{d\le X^{.1}}2^{\omega_{\rm pr}(d)})=o(H)\) by the divisor bound. On primes, each d specifies just **one** reduced class and ordinary prime Bombieri–Vinogradov at the two endpoints gives \(O_A(X/L^A)\), also using \(\pi/\varphi\) as the mean by PNT. No sum of absolute values with a rapidly growing multiplicity is needed.

Finally \(\log y_i\ge\ell^3/2\), so Mertens with the classical PNT error gives \(V(y_i)=\kappa i/L\,(1+O_A(L^{-A}))\) for every fixed A, and \(S(y_i)=\mathfrak S+O(1/y_i)\). The normalized model quantities grow at most as \(O(k^2)\), so these errors and the relative band errors give (2).

## 2. Determinant

Let \(a=\kappa k-p_X,\ c=2\kappa k-p_X,\ \Delta=b-p_X^2\). Then (2) gives
\[
 [C_k,C_k]=a^2+\Delta+o(1),\quad
 [C_k,C_{2k}], [C_{2k},C_k]=ac+\Delta+o(1),\quad
 [C_{2k},C_{2k}]=c^2+\Delta+o(1).
\]
The upper sieve gives \(b=O(1)\), also immediate from \(b\le[P,Y_{12}]\) and DT §2. It follows that the determinant of the actual high/low table is
\[
 (a^2+\Delta)(c^2+\Delta)-(ac+\Delta)^2+o(k^2)
    =\Delta\,\kappa^2 k^2+o(k^2).
\]
The product of its row sums is asymptotic to \(ac(c^2-ac)\sim4\kappa^4 k^4\); both rows are eventually present. Since \(p_X\to1\), this proves (1). The determinant is formed before taking limits and \(p_X\) was retained in the counts, not replaced by 1 inside a growing main term.

## 3. A separate warning at small X

Even at **fixed** cuts local obstacles dominate short numerical tests. For \(2^{22}\le X<5^{12}\) the only possible low prime is 3. Two entries differing by two cannot both have that label. Then the conditional rate of right high given left low is 1 whenever the low row is present. Just below \(2^{22}\) even pairs still qualify. [dt_check.py](dt_check.py) gives high/high, high/low, low/high, low/low respectively:
\[
\begin{array}{r|rrrr}
 X=4194303 &453478&564985&564899&2097152\\
 X=4194304 &453478&564986&564899&0.
\end{array}
\]
This jump does not imply either answer at infinity.
