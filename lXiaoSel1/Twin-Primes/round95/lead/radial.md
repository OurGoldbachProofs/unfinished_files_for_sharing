# R95b · One rough cap and a signed remainder on the original dyad

**Paper calculation.** Follow [R95a §1](overlap.md) with [LD30](../long-divisors/pairs.md), using its lower bound \(T=3.82100113\) for the liminf of \(B+V_2+V_3\), and the same sieve/distribution inputs. No formalization or priority claim. This note proves bounds for a **different test**, not that the test is passed. Unlike removing a further semiprime band, the correction has access to actual higher-factor rows that the old test did not use.

## 1. Which hits enter with minus signs?

Fix either \(h=+2\) or \(h=-2\), use \(X<n\le 2X,\ n+h\) prime, divide by \(H=\mathfrak S_2 X/\log^2X\), and denote the resulting sum by brackets. Let \(B=[1_{\mathbb P}]\), \(F(n)=\sum_{d\mid n}\mu(d)(1-2\log_n d)_+^2\), \(x_X=\log_XP^-(n)\), and \(V_j(I)=[F1_{\{\mu^2(n)=1,\,\Omega(n)=j,\,x_X\in I\}}]\). Put \(s=.12,\ a=.182,\ b=.206\),
\[
 P=V_2((a,b])+V_3((a,1]),\qquad W=V_2+V_3-P,\qquad U=[1_{\{x_X>s\}}].
\]
Here P means a weighted subtotal, not a prime indicator. Let R count **without F**, still normalized by H, the following squarefree composites:

* two primes, \(s<x_X\le a\) or \(x_X>b\);
* three primes, \(s<x_X\le a\);
* four to eight primes, \(x_X>s\).

Thus R excludes every paid hit (P), and contains no prime on the n side. For large X no ninth factor can occur and the entire nonsquarefree rough count is \(O(X^{1-s})=o(H)\). For the upper bound it need not even be discarded. For \(1/2\le\lambda\le2/3\), the pointwise partition gives
\[
 \lambda(B+R)+P\ \le\ \lambda U+
 [1_{\rm paid}(F-\lambda)_+].                                      \tag{1}
\]
The common mass on the right is spent just once. In particular the coefficient of B on the left after subtraction from LD30 will be \(1-\lambda\), **not** 1.

## 2. Two upper inputs

Use the uncorrected level .6 Rosser upper profile on the shifted prime, as in [R5 §§2–4](../../round05/repository/prime-support-transfer.md), [R80 clip](../../round80/lead/clip.md) and [R84c §1](../../round84/lead/joint.md):
\[
 \limsup U\ \le\ G=\frac{10}3\left(1+\int_1^3\frac{\log v}{1+v}\,dv\right)<4.68697211165008.       \tag{2}
\]
To specify the use of those inputs: use the sorted ordinary upper list of level \(.6-50\delta\) with the small-prime presieve of R5. The only change to the upper support is to stop at \(X^s\); the first cube passes and all subsequent odd prefix tests are unchanged. The medium-axis assignment applies to the actual labels; for no medium axis the same remainder proof works at this level. The residue in the prime at \(n+h\) is h, an odd-modulus unit, in each case. Move endpoints before inclusion at a cost \(O(1)\) hits. First take the large-X limit with auxiliary parameters fixed, then the small-prime and support margins to zero as there. For level/cut ratio \(u\le5,\ u\ge3\), the dimension-one coefficient is \(2/.6\) times \(1+\int_1^{u-2}\log(v)/(1+v)\,dv\) in this limit (the lower profile in the recursion is the elementary one through 4; see also [R13 §5](../../round13/sieve/rosser-sign.md)). Here \(u\uparrow5\). No gain from a *different* cut is inserted.

For the last term in (1) use the product-box bound \(K=3.243310\) per unit of ordinary mass from [batch30 §2](../../community/batch30/least-band.md), [R76c](../../round76/correlation/cap.md), [R84c §1](../../round84/lead/joint.md). The compact input boxes actually used are semiprimes with least exponent in \([a,b]\), and triples with least exponent in \([a,1/3]\). Their least prime is a genuine SW axis; the other fixed primes have bounded product multiplicity. The detached offers in the opposed .2 upper test need residual level above \(1/3\), not least axis above .2. For a shared prime on an input box the discarded principal terms are bounded per input by \(X^{-a+o(1)}\) after the divisor-modulus sum, as in batch30. Restrict on closed interior boxes and refine, using the coarse bound also on a slightly enlarged band for boundary strips. In particular changing \(\log_X\) to \(\log_n\) on these boxes costs \(o(1)\). These uses of upper bounds on opposite arguments require no independence.

## 3. A radial integral for positive excess

For two factors the weight is \(4x(1-x)\) with \(x=\log_n P^-(n)\); the density is \(dx/[x(1-x)]\). Set \(l=\max(a,(1-\sqrt{1-\lambda})/2)\). The excess integral is
\[
 J_2=\begin{cases}4(b-l)-\lambda\log\big(b(1-l)/(l(1-b))\big),&l<b,\\ 0,&l\ge b.\end{cases}
\]
For three, in increasing order \(x\le y\le z,\ x+y+z=1\), the weight is \(8xy\) when \(z\ge1/2\), hence at most \(1/2\) there. Otherwise it is \(2-4\sum x_i^2\), where \(x_i\) are the three exponents. Extend the nonnegative **reference integral**, not the assertion of a product cap, to the entire triple simplex. The excess is supported on the disk
\[
 r^2=\sum_i(x_i-1/3)^2\le(2/3-\lambda)/4\le1/24 ,
\]
since this disk lies inside \(\max x_i\le1/2\). Put \(x_j=1/3+\sqrt{2/3}\,r\cos(\theta+2\pi j/3)\). Then \(dx\,dy=r\,dr\,d\theta/\sqrt3\), and
\[
 xyz=1/27-r^2/6+\sqrt{2/3}\,r^3\cos(3\theta)/6.
\]
The angular integral of \(1/(xyz)\) is \(54\pi/((1-3r^2/2)\sqrt{1-6r^2})\), by the reciprocal-cosine integral and
\((1-9r^2/2)^2-(27/2)r^6=(1-3r^2/2)^2(1-6r^2)\).
The factor \(1/6\) for unordered triples is now necessary. With \(u=\sqrt{1-6r^2},\ u_0=\sqrt{3\lambda/2}\), the resulting excess and the mass of the superlevel set are exactly
\[
 \begin{split}
 J_3&=\frac{4\pi}{\sqrt3}\int_{u_0}^1\frac{u^2-u_0^2}{u^2+3}\,du\\
    &=\frac{4\pi}{\sqrt3}\left(1-u_0-\frac{u_0^2+3}{\sqrt3}
       \left(\frac\pi6-\arctan\frac{u_0}{\sqrt3}\right)\right),\\
 -J_3'&=2\pi\left(\frac\pi6-\arctan\frac{u_0}{\sqrt3}\right).
 \end{split}                                                       \tag{3}
\]
This calculation works for any nonnegative density dominated by a constant multiple of the ordinary measure on its actual domain. It can also price piecewise linear convex excesses by linear combination. At the first endpoint the disk does reach below a; that part is an overcharge.

## 4. Signed and adaptive consequences

Combine (1)–(3) with LD30. In both directions separately,
\[
 \liminf_X\{(1-\lambda)B+W-\lambda R\}>
 T-\lambda G-K(J_2+J_3)\ \ge b_\lambda.                              \tag{4}
\]
Here the last bound denotes the following **downward** rounded prices only for the four displayed parameters.

| \(\lambda\) | \(J_2\) upper | \(J_3\) upper | \(\lambda G+K(J_2+J_3)\) upper | \(b_\lambda\) |
|---:|---:|---:|---:|---:|
| .5 | .01917582146581 | .03030142697318 | 2.50395611045967 | 1.31704501 |
| .6 | .00383765414500 | .00465232991755 | 2.83971891719993 | .98128221 |
| .64 | .00026427605611 | .00073288592426 | 3.00289625687856 | .81810487 |
| 2/3 | 0 | 0 | 3.12464807443339 | .69635305 |

Use \(t_h=2.77713684\) either way or \(2.77741388\) for minus only, from [R95a (1)–(2)](overlap.md) with \(3.79095\) replaced by T. Put \(D_\diamond=W-W_\diamond\) from that paper. A single test without prime n is
\[
 \widehat W_h=W-\max\left(D_\diamond,\ \max_\lambda\{\lambda R-(t_h-b_\lambda)\}\right),\qquad
 \liminf (B+\widehat W_h)>t_h.                                      \tag{5}
\]
Indeed \(B\ge0\) and one may take the minimum of finitely many inequalities with fixed positive slack. Corrections are **not added**; one may observe the sample before choosing. A stronger normalized statement is
\[
 \liminf_X\left(B+\min\left\{W_\diamond-t_h,\ \min_\lambda
                \frac{W-\lambda R-b_\lambda}{1-\lambda}\right\}\right)>0 .
\]
Thus \(\liminf\widehat W_h\le t_h\) suffices for \(\limsup B>0\); no such bound is proved. Any independently improved global floor T shifts all thresholds equally, leaving the fees \(t_h-b_\lambda\) unchanged if both sides are shifted by the same amount.

## 5. Exact receipts and a failed diagnostic

Run [radial95.py](radial95.py) with Python 3. The integral in (2), by \(w=(v-1)/(v+1)\), uses
\(\sum_{k=1}^{75}(\sum_{j\le k,\ j\ {\rm odd}}1/j)/((k+1)2^k)\)
and tail \(\le2^{-75}\). Square roots are bracketed in steps of \(10^{-22}\); use the lower root for the lower endpoint of (3) and inside its integrand, which increases the price. For \(w=1-u<1/7\) expand \(1/(u^2+3)\) as a geometric series of ratio \((2w-w^2)/4<1/8\) through power 18 with a positive tail. Use Machin's formula with alternating brackets for \(\pi\), and the inherited directed log and layer routines from [R84a](../../round84/lead/threshold.py). The columns use the original rational bounds, not already rounded entries.

Write \(m_j(s)\) for the ordinary mass of the j-prime layer above s. On the ordinary profile of batch30 §4 we have \(W<2.746262020\) and
\[
 R=m_2(s)-\log\frac{(1-a)b}{a(1-b)}+\sum_{j=3}^8m_j(s)-m_3(a)>2.98208757329535 .
\]
Thus at .5 and .6 the respective ordinary gaps \(b_\lambda-(W-\lambda R)\) exceed .06182677 and .02427273. On the odd-empty, double-even shape input \(W=3.808,\ B=0\), the corresponding R is twice the sum over even j, with the same semiprime band removed before doubling. It lies in \((4.37153201831114,4.37153201831631)\). Here \(D_\diamond\le8\alpha(c-b)<.069\) using the notation of R95a, whereas the best new correction comes from .64. The minus-row \(\widehat W_h\) falls below 2.96952852, but still misses \(t_h\) by **between .19211463 and .19211464**. This is a change in the test's sensitivity on two abstract profiles, not a measurement on the primes and not a claim that either model satisfies the whole analytic input list.
