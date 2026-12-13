# R34 · Two labels on the sixth-root shell, with a no-two-large variant

**Paper reduction; no assertion of a positive value for the remaining signed sum.** Here a single label costs +1 and an unordered pair costs 0, −1 or −2. No three- or four-label divisors occur. In the first version no modulus with exponent strictly between \(1/2\) and \(2/3\) occurs either. In a separate version there is never a pair with both primes above \(X^{1/3}\). The two prices must not be mixed.

## 1. Exact samples, ordinary centering

Use the same smooth V, H and bracket as [batch 05 §1](../../community/batch05/arithmetic-targets.md), but at \(a=1/6\) write
\[
 Y(n)=1_{P^-(n)>X^a},\quad C(n)=Y(n)-P(n),\quad
 m_k=\lim_X\frac{\log X}{X}\sum_{n:\,\Omega(n)=k} V(n/X)Y(n),\quad
 c=\sum_{k=2}^5 m_k.
\]
P means prime and \(h=\pm2\) is fixed. The sixth-order endpoint has zero limiting mass, as noted below. For distinct primes with exponents \(x=\log_X p,\ y=\log_X q\) in \((a,1/2]\), take symmetric pair charges w and put
\[
 A_w(n)=\sum_{p\mid n,\ a<x\le1/2}1
  -\sum_{\substack{p,q\mid n,\ p>q\\a<y<x\le1/2}} w(x,y).
\]
Define the actual centered statistic
\[
 D_{h,w}=\sum_n V(n/X)Y(n) A_w(n)
          \left(\frac{C(n+h)}H-\frac{c\log X}{X}\right).             \tag{1}
\]
Thus for each label or pair the observation is the signed difference on **all multiples with the original \(X^{1/6}\) roughness retained**, not an approximation by \(1/\varphi(d)\). None of these conditions checks whether the original n is prime. We prove
\[
 \liminf_X\big([C,C]-D_{h,w}\big)\ \ge\ c^2-c\,b_w.               \tag{2}
\]
In (2) the charge \(b_w\) is given below. Either orientation, or their average at the same X, is legitimate.

## 2. Charge only the largest two when a triple is balanced

On the unit simplex take
\[
 w_0(x,y)=1_{x+y<1/2}+2\,1_{a<1-x-y<\min(x,y)}.                  \tag{3}
\]
The second arm forces \(2/3<x+y<5/6\). Restricting it to \(1-x-y>a\) has zero effect in the limit. In the notation of the heading, balanced here means **no prime above the square root**, not three equal exponents. Then \(b_{w_0}=6m_5\), giving \(c b_{w_0}<.012428557562\).

Indeed sort the prime exponents of n with sum 1. All exceed a. Off null equalities, the following holds:

* One part: there is no eligible index, hence the statistic is zero.
* Two: exactly one index is eligible, so the price is one.
* Three with a giant above \(1/2\): exactly two indices are eligible; they form a pair of sum below \(1/2\), yielding \(2-1=1\).
* Three without a giant: all pair sums exceed \(1/2\); exactly the largest pair has the omitted entry smaller than both. The price is \(3-2=1\).
* Four: no giant is possible. Complementary pairs give exactly three sums below \(1/2\). Each pair leaves mass exceeding \(2a=1/3\), so the second arm of (3) cannot apply. The price is \(4-3=1\).
* Five: every pair leaves mass exceeding \(3a=1/2\). The price is \(5-10=-5\).

Thus the actual nonnegative excess over \(Y A_{w_0}\) in C is exactly six times the five-part indicator. In particular its sign, not an unproved distribution of five-part rows, is used. In place of the second arm one can split total charge 2 on a three-part partition among the pairs omitting an entry below \(1/3\); any bounded nonnegative split depending on the completed partition works. The largest-pair rule is a convenient deterministic choice.

To pass from these identities to (2), multiply the minorant by the genuine \(C(n+h)\ge0\). The ordinary single-variable mean of \(Y A_{w_0}\) tends to \(c-6m_5\). Repeat primes are negligible by summing \(p^2\mid n,\ p>X^a\). At fixed cutoff the ordinary prime-factor boxes have the standard PNT density \(\prod_i dx_i/x_i\) on \(\sum x_i=1\), eliminating the last differential and dividing by the ordering factorial. Their shifted counts against \(C(n+h)\) are dominated in the limit by a constant times that same measure: [R31 §2](../../round31/repository/signed-second.md) gives arbitrary fixed box distribution up to \(1/2-\delta\); use a separate tiny output presieve and \(S_a^2/a^2\) as in [R32 ZZ §3](../../round32/correlation/zz-linear.md), since \(2a<1/2\). This argument can first use boxes with input threshold slightly below a so that the all-six-at-a face has zero limiting mass as well. A squarefree integer with more than six such factors at cutoff a is impossible for large X. These estimates justify null ties and boundaries, including \(\log_X n=1+O(1/\log X)\), and the endpoint \(1-x-y=a\). Translation by two of V costs \(o(1)\). Subtracting the ordinary centering proves (2).

## 3. No pair of large primes

For \(x>y\), start with \(w_0\), set the charge to zero if \(y>1/3\), and **add** 2 only on
\[
        x>1/3>y,\qquad 2x+y>1,\qquad x+y<2/3 .                    \tag{4}
\]
Call the result \(w_1\). Here \(x+y>1/2\) automatically, and the two positive arms are disjoint. On a no-giant three-part list with two large parts \(u>v>1/3>r\), the charged pair switches from \((u,v)\) to \((u,r)\): \(u>1-u-r=v>1/3\) is exactly the pair of inequalities in (4). All other three-part lists are unchanged. Five-part lists have no part above \(1/3\). On a four-part list at most one index can exceed \(1/3\). This time the additional debit on such a list is
\[
              2\sum_{x_i>1/3}\ \sum_{j\ne i} 1_{2x_i+x_j>1}.
\]
The remaining two parts ensure \(x_i+x_j<2/3\). This debit is nonnegative, so (2) holds with \(b_{w_1}=6m_5+B_4\), where \(B_4\) is its ordinary integral. It costs \(c b_{w_1}<.165578\) in all.

To calculate it, mark \(x=x_i,\ y=x_j\), let \(s=1-x-y\), and integrate the two other parts r and \(s-r\). Their factorial 2 cancels the charge 2. Their integral is \(2\log((s-a)/a)/s\). The domain is \(s>2a,\ x>s,\ x<1-a-s\). Substitute \(u=6x,\ v=6s\); integrate \(du/(u(6-v-u))\) on \(v<u<5-v\). This gives
\[
 B_4=12\int_{2}^{5/2}
    \frac{\log(v-1)\log((5-v)(6-2v)/v)}{v(6-v)}\,dv<.064654.     \tag{5}
\]

This choice also minimizes the **ordinary loss** among pointwise minorants with every single label priced 1, nonnegative pair charges and no two large primes in a pair. A pair summing to less than \(1/2\) must cost at least 1 by completing with the unique giant. Every remaining feasible pair completes to a specific three-part no-giant list; total charge on it must be at least 2. Its ordinary three-part loss is minimized at equality. The incidence cost of a unit of pair charge on four-part lists relative to its three-part cost is zero if the omitted mass s is at most \(2a\); above this point it is
\[
 \frac{s}{2}\int_a^{s-a}\frac{dr}{r(s-r)}=\log((s-a)/a).
\]
A high pair cannot occur in a five-part list. The relative cost increases with s, so put all 2 units on the admissible pair with smallest omitted mass. This is exactly (3) when the largest two are allowed and exactly (4) when not. The argument concerns ordinary cost only, not which signed sum is easier to estimate.

## 4. Ordinary certificate and conditional use

The exact-rational [two_label.py](two_label.py) has no external dependencies. For \(2\le k\le5\) set \(b=6-k\) and \(x_i=(1+bz_i)/6\) with \(\sum z_i=1\). Ordinary prime harmonic integration gives
\[
 m_k=\frac{6 b^{k-1}}{k!}
    \int_{\sum z_i=1,\ z_i>0}\prod_i(1+bz_i)^{-1}\,dz_1\cdots dz_{k-1}.
\]
Use the midpoint geometric expansion through \(N=88\) with ratio \(b(1-2z)/(2+b)\). Multiplying the polynomial by \(B=(2+b)^{N+1}\) gives the integer polynomial
\[
 P(z)=2\sum_{l=0}^N b^l(2+b)^{N-l}(1-2z)^l.
\]
Thus \(P(z)/(B+b^{N+1})\le(1+bz)^{-1}\le P(z)/(B-b^{N+1})\). To integrate the product, raise \(\sum_i i![z^i]P(z)\,T^i\) to the kth power and sum its degree-j coefficients divided by \((j+k-1)!\), by the simplex monomial integral. For (5) take \(1/20000\)-cells, upper endpoint for the first log and lower for the second and denominator, with \(\log r\) evaluated by 14 positive atanh terms at \((r-1)/(r+1)\le1/2\) plus its geometric tail. The certificate yields
\[
  2.36875810881013<c<2.36875810881014,\qquad
  .000874477749586<m_5<.000874477749587.
\]

For use with the separate R34 implication \(PP\ge[C,C]-cU+L-o(1)\) the following table lists **lower margins** \(c^2-cU+L-cb_w\) when \(U=3.545977\), using the stated prices alone. The numerical inputs to that implication are from [short.py](../lead/short.py); its shifted-sieve proof is separate. The undecorated column is for \(CC-c^2\) itself.

| L | undecorated | \(D_{h,w_0}\) | \(D_{h,w_1}\) |
|---|---:|---:|---:|
| 3.105561 | .317014 | .304585 | .151436 |
| 3.115856 | .327309 | .314880 | .161731 |

For instance, under the first row of that implication, \(\limsup_X D_{h,w_0}\ge-.3045\) would suffice with one fixed h and V. This signed lower bound has not been shown. Changing the ordinary debit never constitutes an estimate of the new discrepancy.
