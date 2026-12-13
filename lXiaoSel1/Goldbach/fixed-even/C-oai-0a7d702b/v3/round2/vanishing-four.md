# A single short interval of bilinear estimates annihilates all four exceptional terms

12 December 2026. Batch 42. This is an implication. The [moving-level spectral proposal](../scout/three-sevenths-proposal.md) is not assumed verified here. The prior [asymmetric four-row identity](asym-four.md) and [its audit](audit-asym-four.md) use the stated K5 preprint and ABL inputs.

## 1. Required statement and consumer

Use precisely (1) of the asymmetric note, and first restrict the smallest exponent $a$ to $[.14868,.151]$. In the additional modulus array let $e\le x^{.027}$, $(e,N)=1$, with independent unit-bounded weights $\lambda_e$. Use $x=N/2$, $J=[x,3x/2)$, $L=\log x$. The following is a **sufficient** additional bilinear input. In it the single modulus prime is denoted $s$ to avoid confusion with its exponent $t=a$. The remaining modulus $q$ consists of $p_b p_c e$ with the corresponding independent boxed weights on $p_b,p_c,e$. Use the ordinary independent convolution weights on the $v$ side described below. For any fixed $C$ require
\[
 \sum_{s,q,n,m}\gamma_s\beta_q\alpha_n\delta_m
 \left(1_{mn\equiv N\bmod qs}-\frac{1_{(mn,qs)=1}}{\varphi(qs)}\right)
       \ll_C xL^{-C}.                                                \tag{T}
\]
Here $mn\asymp x$, $(qs,N)=1$, and for dyadic variables $s,q,n$ at exponents $t,d-t,p$ respectively require only
\[
 .14868\le t\le .151,\quad .500001\le d\le .547,\quad
 .5-t/2-.00002\le p\le .435.                                       \tag{1}
\]
A fixed multiplicative factor of two in dyadic endpoints is harmless under the strict margins established below. Each $\alpha_n$ is a convolution of **two or three** prime intervals with all labels of exponent at least $.0676$, and $\delta_m$ is a product convolution of the remaining primes. They are bounded by a fixed factorial. The logarithmic scale weights on $s,q$ can be kept in their original separated form. With (T), for any fixed $C$ we have
\[
 \sum_{p_a,p_b,p_c,e}\lambda_e
 \left(\sum_{\substack{v\in J\ {\rm prime}\\v\equiv N\bmod p_ap_bp_ce}}\log v
       -\frac{|J|}{\varphi(p_ap_bp_ce)}\right)
          \ll_C xL^{-C} .                                           \tag{2}
\]
Fixed further linear cuts on the three ordered primes are allowed. This is an averaged result on a specific family of moduli for each even target. It is not a pointwise bound on the error for one modulus.

## 2. A common small incidence

Use the upward grid $\alpha=10^{-5}\lceil10^5t\rceil$, $A=\alpha+.00001$ and $g=.5-\alpha/2-.00001$. In each of the four remaining rows $(i,j)=(1,3),(3,2),(5,1),(7,0)$ we have $i+2j=7$. All small labels $S$ have exponent at most $A$. Every pair of small labels has exponent in $M$, and each mixed pair and each triple of small labels has exponent at least $g$, by §5 of the asymmetric identity.

Pick one small label of exponent $h$. Partition the remaining $i-1$ small labels into pairs and leave the $j$ middle labels as singletons. This gives **three** disjoint blocks. Unite the distinguished label with each block in turn. The resulting three subproducts have exponents $p_1,p_2,p_3$ satisfying
\[
            g\le\min p_i\le\frac{p_1+p_2+p_3}{3}
                 =\frac{\log_x v+2h}{3}
                 \le\frac{1+2A+O(1/L)}3.
\]
Now $g\ge .5-t/2-.000015$, and $(1+2A)/3\le .434006\overline6<.435$. Thus at least one mixed pair or small triple is in (1), with a positive uniform margin on both sides. No simultaneous distribution estimate on three overlapping blocks is required. The use of a **single** choice of block prevents counting an entire row three times.

## 3. Separation and summation

For each ordered list of prime intervals on the $v$ side fix the distinguished label by index, partition by index, and choose a block with least midpoint exponent, resolving ties by index. On sufficiently fine product rectangles the whole selected block remains in (1), since the interval just proved is strictly interior. No tie hypersurface needs to be discarded. All modulus coordinates are separately boxed before grouping and so remain independent of this choice. Dyadically subdivide $e$, keeping the weight in the $q$ slot. On retained disjoint prime bins $p_b,p_c$ are recoverable as the two large primes of $q$ and $e$ is determined. The arrays for the selected $n$ satisfy the needed rough Siegel–Walfisz property by fixing all but one prime as in §4 of the asymmetric identity.

The same endpoint-strip, tie, subinterval, and repeated-factor estimates of that section apply to each of the four sums. In particular use a mesh $L^{-B}$ on prime intervals, where $B$ is fixed after choosing the desired error exponent. Discarded strips are paid by harmonic summation and Cauchy against divisor moments. In retained boxes the actual congruence is precisely the first term of (T). On all original rough rows $(e,v)=1$ automatically. Dropping the extra large-prime coprimality tests in the comparator and replacing $1/\varphi(p_ap_bp_c)$ by $1/(p_ap_bp_c)$ costs a power saving by counting multiples of each large prime, as in §3 of that note. Thus the model reduces to its $M_\lambda$. Requesting arbitrary log savings in (T) pays for the polynomial in $L$ number of boxes and partial summation. This annihilates each $D_{ij}$ separately. The four-row identity now gives (2), replacing the ordinary prime log mass by $|J|$ by the classical PNT and undoing the same large-prime approximation. The argument applies equally on any fixed union of admissible cells and with further independent bounded prime-label coefficients by the same separated proof.

## 4. What this would change

For these cells, the discrepancy in [the signed bridge](bridge.md) would cost zero in the main term, even with the unweighted cofactor choice $\lambda_1=1,\lambda_e=0$ otherwise. More generally its elementary model calculation in [the Rosser note](variable-rosser.md) applies to any fixed unit-bounded array here. The old positive charges for the other cells remain available. On an artificial distribution the discrepancy need not vanish. No inference about the entire small-factor signed sum follows from (2) without an additional argument.
