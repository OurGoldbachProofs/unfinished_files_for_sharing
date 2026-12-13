# BM — Bonferroni errors for mixed colours

**Working solved candidate.** The two-colour case prices the excess of an occupied residue edge over a product count, when the numbers of prime representatives of the two classes need not be bounded. The many-colour extremal assertion is useful for grouping adjacent classes, not a theorem about how primes populate them.

## 1. Standalone problem

Fix integers \(k\ge2,\ n\ge k+1,\ 2\le r\le n\). A set of size n has r colours, each used; write \(x_1,\ldots,x_r\) for their multiplicities. Let \(B_j\) count the j-element subsets with at least two colours. Find the two sharp constants (including all equality cases) in
\[
 c B_{k+1} \le (-1)^k\left(\sum_{j=2}^{k}(-1)^j B_j-(r-1)\right)\le C B_{k+1}.
 \tag{1}
\]
If r may vary while n,k stay fixed, does amalgamating any two colours, with at least two remaining, ever increase the quotient? Determine every equality in this comparison as well.

## 2. Answer

Use \(C_s=\binom{s-1}k\) for positive s, with binomial coefficients zero outside their usual range. For the two constants take
\[
 R(x)=\frac{C_n-\sum_i C_{x_i}}
             {\binom n{k+1}-\sum_i\binom{x_i}{k+1}}
\]
respectively at \((n-r+1,1,\dots,1)\) and at the balanced list (all sizes differ by at most 1). If \(n-r+1\le k\), every list attains both. Otherwise the minimum requires the first list up to order; the maximum requires balance if \(n>rk\), and only \(\max x_i\le k\) if \(n\le rk\). Amalgamation cannot increase R, and preserves it exactly when the two amalgamated sizes sum to at most k.

Indeed \(B_j=\binom nj-\sum_i\binom{x_i}j\) for \(j\ge2\). The missing formal terms at j=0 and 1 of this difference are \(1-r\) and 0. Pascal telescoping proves the numerator formula; the denominator is positive by taking two differently coloured elements and extending them.

## 3. The pair calculation

For two colours of sizes x and \(y=s-x\), write E and B for numerator and denominator, with \(s\ge k+1\). At \(x=1\) the ratio is \(k/(s-1)\). As x increases from 1 to \(\lfloor s/2\rfloor\), the increments of E and B in one step are
\[
 \binom{y-2}{k-1}-\binom{x-1}{k-1},\qquad
 \binom{y-1}k-\binom xk.
\]
Both vanish iff \(y\le k\). The slope of any nonzero increment is
\[
 \frac{(k-1)\sum_{j=x}^{y-2}d_j}{\sum_{j=x}^{y-2}j d_j},\qquad
 d_j=\binom{j-1}{k-2}.
\]
The intervals are nested about the same centre. The \(d_j\)-weighted mean of j cannot increase on removing the two ends. In fact a symmetric pair at distance u from the centre c contributes its mass times the mean
\(c+u(d_{c+u}-d_{c-u})/(d_{c+u}+d_{c-u})\), nondecreasing in u when defined; the middle singleton, if present, has mean c. Dropping zero masses causes no problem. Thus the slopes are nondecreasing. When any increment is nonzero the first has slope \(k/(s-2)>k/(s-1)\). Each nonzero step therefore strictly raises the ratio (a weighted average of the starting ratio and the slopes to date). In particular
\[
 k/(s-1)\le R(x,y)\le k/\max(x,y).
 \tag{2}
\]
For the upper bound put \(y\ge x\), subtract \(yE\) from \(kB\), and use
\[
 kB-yE=\sum_{j=y}^{s-1}(j-y)\binom{j-1}{k-1}
               +(y-kx/(k+1))C_x\ge0.
\]

## 4. Beyond two colours

Start with any pair of sizes x,y of sum \(s\ge k+1\), and append the remaining colours one by one. When the previous total is m and the new colour has size h, the increases of E and B are exactly those quantities for the two-colour list (m,h), so their ratio by (2) is \(\le k/m\le k/s\), strictly below the original pair ratio. The full ratio is therefore at most the pair ratio, strictly so if there is a third colour. Merging the pair removes exactly its E and B, proving strict decrease; if \(s\le k\) both removed quantities vanish.

In balancing any unequal pair with \(y\ge x+2\), the changes are still those in §3. Thus the full ratio strictly increases when \(y>k\), and is unchanged otherwise. Repeated balancing gives the stated upper equality classification: whenever a nonbalanced list has maximum exceeding k, choose a largest and a smallest part first. Conversely one can pack all but one part down to 1 by transferring units to a largest part. Each reverse balancing decreases the quotient weakly, strictly once the enlarged part exceeds k. This gives exactly the lower equality cases in §2.

**Concrete link.** In two colours let \(x,y\ge0\), \(M=xy,\ T=1_{M>0}\). The cases \(k=2,3\) together give
\[
 0\le B_3-(M-T)\le B_4.
\]
Here for zero or very small counts use direct inspection; the right inequality also follows from \(R\le1\) since either the larger class has size at least k, or \(R=(k+1)/n\). For example a \(3+1\) split saturates the upper remainder. A global sum incurs the fourth-order bill only; no cut on unusually busy residue classes is needed.
