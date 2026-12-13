# JO · How much simultaneous coverage do two rows force?

## 1. Finite question

Let \(d\ge2\) and \(0\le h<d\) be integers, \(0\le\lambda<1\) and \(-1<\rho<1\). Let \(x,y\) be two nonnegative real rows of length d, both of mean one. At most h positions may have **both** entries strictly greater than \(\lambda\). Find the minimum of
\[
   \mathcal E_\rho=\frac1d\sum_j
     ((x_j-1)^2+2\rho(x_j-1)(y_j-1)+(y_j-1)^2)
\]
and characterize all minimizing tables. Include h=0 and odd d. Are columns with one value strictly below the threshold ever necessary at a minimizer?

This is a sharp test for overlap of two outputs available at the same replacement position. No probabilistic independence between the rows or bounds on their individual entries are assumed.

## 2. A balancing principle with real group sizes

Put \(a=\lambda/(1-\lambda)\), \(X_j=(x_j-\lambda)/(1-\lambda)\), \(Y_j=(y_j-\lambda)/(1-\lambda)\). These new values still have means one, but either may be as small as \(-a\). Write
\[
 H_\rho(X,Y)=X^2+2\rho XY+Y^2,\qquad
 \mathcal E_\rho=(1-\lambda)^2\left(d^{-1}\sum_j H_\rho(X_j,Y_j)-2(1+\rho)\right).
 \tag{1}
\]
Allow h columns unrestricted above \(-a\), a group A of p remaining columns requiring \(Y\le0\), and a group B of \(q=d-h-p\) requiring \(X\le0\). This covers every admissible table: take all actual overlaps among the h unrestricted columns, padding them as needed, and assign double-low columns arbitrarily. For a fixed allocation, strict convexity forces constant values in each group at any optimum.

The minimum total uncentered cost as a function of p is convex, even allowing nonintegral group sizes. Given any two feasible triples of group means, mix the tables in the prescribed ratio, then average the values within each of the three groups with the resulting masses. This preserves both row sums and group constraints and can only decrease cost. Zero-sized groups are omitted, and infeasible costs interpreted as infinity. By symmetry interchanging X and Y, a minimum at integer sizes is obtained for
\[
                        p=\lfloor(d-h)/2\rfloor,\qquad q=\lceil(d-h)/2\rceil.
\]
Unless noted otherwise use this order. If a more unbalanced split shared this minimum, mix it with its reflected copy in strictly positive proportions giving this balanced split. By strict convexity, every constituent group of positive size must already equal the corresponding value in the unique balanced optimizer. Subtracting the two row-sum vectors for the original split and its reflection then forces the A and B vectors of the balanced optimizer to coincide. They do not, as seen below. When p=0 in the balanced split no more unbalanced choice exists.

## 3. General formula, except one boundary regime

If \(h\ge1\), or if \(h=0\) and \(\rho\le p/q\), put
\[
 M=\begin{pmatrix} p+h/(1-\rho^2)&-\rho h/(1-\rho^2)\\
               -\rho h/(1-\rho^2)&q+h/(1-\rho^2)\end{pmatrix},
 \qquad (\alpha,\beta)^t=dM^{-1}(1,1)^t .
\]
The positive definite matrix is a sum of the diagonal \((p,q)\) and h copies of the inverse form. The balanced minimizer in the transformed variables is
\[
       A=(\alpha,0),\quad B=(0,\beta),\quad
       Z=\frac{(\alpha-\rho\beta,\ \beta-\rho\alpha)}{1-\rho^2}
              \quad\text{on the h unrestricted columns}.
\]
Indeed \(\alpha,\beta\) are positive, proportional to \(q+h/(1-\rho),p+h/(1-\rho)\). The two numerators in Z are proportional to \(q-\rho p+h,p-\rho q+h\), positive if \(h\ge1\) as \(q-p\le1\), and nonnegative in the other stated case. Thus the unrestricted stationary point of
\(H_\rho(X,Y)-2\alpha X-2\beta Y\) is Z; on \(Y\le0\) its minimum is at A since the Y derivative there is nonpositive, and similarly for B. The lower bounds \(-a\) are respected. The matrix equation gives the row sums. Summing proves the claim, with minimum
\[
                  (1-\lambda)^2(\alpha+\beta-2(1+\rho)),               \tag{2}
\]
since each group's quadratic equals \(\alpha X+\beta Y\) at its minimizer. In particular at \(\rho=0\) one obtains
\((1-\lambda)^2(d/(p+h)+d/(q+h)-2)\). When \(p=q\), the balanced case follows directly from \(\alpha=\beta=d/(p+h/(1+\rho))\); simplifying gives
\[
          (1-\lambda)^2\frac{2(1-\rho^2)(d-h)}{d+h+\rho(d-h)} .
\]

## 4. The odd disjoint case

If \(h=0,\ \rho>p/q\), then \(d\) is odd, \(q=p+1,\ p\ge1\). Put
\[
      c=\rho q/p-1,\quad b=\min(a,c).
\]
The optimal transformed columns are
\[
                     A=(d/p,-b),\qquad B=(0,(d+p b)/q).
\]
To verify them, put \(u=d/p\), \(v=(d+p b)/q\), \(\alpha=u-\rho b,\ \beta=v\). At A the X derivative of the same penalized quadratic vanishes and the Y derivative divided by two is \(\rho u-b-v=d(c-b)/q\), zero unless the lower bound is attained, when it is nonnegative. At B the Y derivative vanishes and the X derivative divided by two is \(\rho v-\alpha\le0\), since \(b\le\rho q/p-1<q/(\rho p)-1\). This proves optimality, also if \(a=0\). Formula (1) gives
\[
     (1-\lambda)^2\left(\frac dp+\frac dq-2(1+\rho)
                                   -\frac pq(2bc-b^2)\right).         \tag{3}
\]
For instance \(d=3,h=0,\lambda=1/4,\rho=3/4\) gives \(b=1/3\), so one original entry must be zero even though the cutoff is positive. The simple practice of setting every low value to the threshold is not always sharp.

All minimizers in (2)–(3) arise by the indicated table, column permutations and interchanging the two rows if necessary, then undoing the affine transformation. The proof in §2 eliminates other allocations; Z, whenever present, strictly clears both thresholds. Equality at any threshold column is correctly treated as a failure of strict overlap.
