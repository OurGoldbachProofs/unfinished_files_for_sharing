# Returning a real overcount at the zero of the ordinary lower sieve

**A refinement on the original integers, not a new ID.** Keep the notation of [double-mark](double-mark.md), including \(a=1/7,\ \lambda(t)=1_{a<t\le2/7}\min(4t^2,.26)\), each fixed shift separately. No claim of a prime-pair lower bound. This uses the same distribution inputs as [fractional](fractional.md), the positive second-position idea of [R15](../../round15/lead/two-mark-gate.md), and the compact product-box price of [LD12 §3](../../round89/long-divisors/riesz.md). The new quantity being proved positive has **two external prime labels** and a cofactor, not a primality test on that cofactor.

## 1. An unconditional credit under the paper inputs

For a nonnegative function \(\psi\), let \(A(\psi)\) count, in the bracket
\([f]=H^{-1}\sum_{X<n\le2X}f(n)1_{\mathbb P}(n+h)\), the following incidences with weight \(\psi(t)\):
\[
 \begin{gathered}
 n=q p m,\qquad q,p\ \text{prime},\qquad
 t=\log_X q\in(.150,.206],\quad r=\log_X p,\\
 w=(1-t)/6,\qquad w<r<1/7,\qquad P^-(m)>p.
 \end{gathered}                                                     \tag{1}
\]
Here \(H=2X\prod_{\ell>2,\ \ell\ {\rm prime}}(1-(\ell-1)^{-2})/\log^2 X\). Thus p is the **unique** least divisor of \(n/q\); we count each pair \((n,q)\) at most once. This statement needs no uniqueness of q. With \(\alpha=.568,\ \psi_0(t)=4\alpha t(1-t)1_{t>.163}\), we get
\[
 \liminf A(1)>.00176003,\qquad
 \liminf A(\lambda)>.00020942,\qquad
 \liminf A(\psi_0)>.00041226.                                      \tag{2}
\]
Why this is a refund, not another possible model: each incidence was covered by the changed **upper** polynomial on \(n/q\) through w in double-mark §2. Its least exponent r is strictly below a, so was not charged as either an eligible semiprime or a triple of least exponent above a. Thus (2) permits subtracting .00020942 from the upper bill in double-mark (1) **without changing the test R**. Likewise in fractional §2 the marked row with \(t>.163\) was covered, but this extra incidence is not a row charged to the actual least coordinate. This returns .00041226 at the second test. The procedure is to enlarge the left side of the old joint inequality by precisely these disjoint incidences before applying it. The covered amount on the right stays the old polynomial mean, including the earlier positive upper-tail correction. Do not subtract the same witness a second time, e.g. if keeping these rows explicitly in a signed correction. Strict endpoints can first be separated by fixed margins.

| old test, same weight and directions | new lower bound for liminf, either sign | with R93r-A, minus sign only |
|---|---:|---:|
| \(B+R\), double-mark (1) | 2.54741036 | 2.54812769 |
| \(B+Z-J_2(\eta)\), double-mark (4) | 2.67239838 | 2.67267541 |
| \(B+V_2((.0075,1])-J_2(\lambda)+V_3((.0075,a])\), if using [LD32 §5](../../round95/long-divisors/coarse.md) | 2.48509642 | 2.48581342 |

These are **strict**. The last row uses LD32 **instead of** LD31's final lower bound before paying the same marked test; the small removed band cannot intersect (1). All upper conditions on the matching composite-only remainders remain open.

## 2. Start at level-to-cutoff ratio exactly two

Fix t and r on a compact subband of (1), in the sense of fixed exponent cells, **not** prescribed primes. Put
\[
  \varepsilon=r-w,\qquad d_0=(1-t)/2=3w,\qquad
  d=d_0-r=2w-\varepsilon,\qquad z=d/2=w-\varepsilon/2.
\]
First lower-bound the same count with \(P^-(m)>X^z\), a less restrictive condition. For \(X^\eta\) the small cutoff, use the R15 lower expression \(U_0 A^-_d+L_0-U_0\) on m, with the small pre-sieve upper and lower weights as in [R5](../../round05/repository/prime-support-transfer.md); all exponents denote limiting values. Take the cutoff just below half the reduced level, so before the modification the normalized lower price against \(dt\,dr/(tr)\) tends to **zero**, by \(f(2)=0\). The equality for these polynomial means follows by the even first-failure evaluation in R15 §3, not by subtracting two unrelated lower bounds. The prime at \(n+h\) is the true input.

For the old list, put t in slot 2 and place r first in the other two slots of total size \(d_0\). Indeed \(2r<d_0,\ z<r\), and the suffix at d satisfies square-prefix tests: twice its first entry is at most d and subsequent tests follow from the even cubics and descent. Use \(d_0>1/3,\ 2d_0+t=1,\ 2d_0+5t=1+4t<2\).

For each pair \(u>v\) of distinct eligible prime divisors of m below z, the second-position contribution has **positive sign**. If \(\beta=d-u-v>2v\), the old polynomial after them is the lower one at level \(\beta\), cutoff v. Otherwise the pair was not selected and the old debit is zero. This applies even if u,v were not consecutive divisors of m. In fact for k distinct eligible divisors the indicator of \(k=0\) is
\[
  1-k+\sum_{u>v\ {\rm eligible\ divisors}}1_{\text{no eligible divisor below }v}.
\]
The last sum equals \(k-1\) for \(k>0\). Replace selected terms by any permitted lower polynomials. Each is still a lower bound on its own indicator, which is the only sign assertion required. If the resulting large bracket is A, \(U_0 A+L_0-U_0\) is again a lower bound: use \(U_0\ge0\), and compare A with the actual large survivor, either 0 or 1.

Consider **one** placement of the following type per quadruple. The first column is the load in slot 2, the last two are the other labels, in the specified order:
\[
 (y,e,f)\in\{(t+u,r,v),(t+v,r,u),(r+u,t,v),(r+v,t,u),(u+v,t,r)\}.
\]
Put \(D=\min((1+y)/2,1-3y/2),\ s=D-y\). Require
\[
    s>1/3,\qquad s>2e,\qquad s>e+2f .                                \tag{3}
\]
These give the two square tests for the remaining labels. They are followed by a new lower tail of level \(E\le D-t-r-u-v\), cutoff v, with \(2v<E\le4v\); its first square test follows from \(2v<E\). Each tail prime is smaller than v. The total of the two free slots can stay s even when the new tail level is trimmed. For a medium HB3 input of exponent \(2\sigma\le l\le1/3+\sigma\), the slots \(l-\sigma,s-l-49\sigma\) fit the reduced square tests, with the small presieve factor appended to the first slot. The remaining large-modulus tests follow with slack from \(2s+y\le1,\ 2s+5y\le2\); \(D\le5/8\) before shrinkage works for the no-medium estimates. This is [fractional §2](fractional.md)'s distribution check with a second anchored prime. Both t and r exceed every u,v used below, and \(u>v\). The combined slot has distinct labels with at most bounded multiplicity, not an assumed new prime axis. At fixed presieve cutoff the lengths are bounded; ordered comparisons across slots use the same separation as in the cited arguments. Repeated cofactor factors do not invalidate the distinct-divisor identity. Large repeated factors in the target contribute \(o(H)\).

In the chosen cells \(\beta<4v\). Write
\[
 g(s,v)=\begin{cases}0&s\le2v,\\
     (2/s)\log(s/v-1)&2v<s\le4v.\end{cases}
\]
Consequently the improved lower bill per \(dt\,dr/(tr)\) includes
\[
     \iint_{\rm selected}\{g(E,v)-g(\beta,v)\}\frac{du\,dv}{uv}.        \tag{4}
\]
Every selected difference is positive by the cell tests in §4. The four prime factors supply \(dt\,dr\,du\,dv/(truv)\) from the distinct odd densities \(1/(p_i-1)\); the \(g\)'s are the actual residual polynomial means of [R15 §3](../../round15/lead/two-mark-gate.md). In particular selection of a pair with the old contribution **zero** does not require a distribution estimate for a fictitious old tail.

For (4), implement the cuts first on fixed closed inner cells, shaving equality surfaces such as \(u+3v=d\), and the lower list with the old cutoff slightly below the reduced \(d/2\). Refine the selected cells as needed for the principal integral. The new grid level can be approached from below. With auxiliaries fixed first take X large, then send the small sieve error to zero, then the reserves and cell margins to zero. The change of a shrinking cutoff in the target at z costs zero by the compact product-box argument of §3. The old joint witness is a true integer lower bound, so discarding strips in (1) is harmless.

## 3. Thin loss: the reason for the second true mark

To pass from \(P^-(m)>X^z\) to \(P^-(m)>p\), subtract rows containing an extra prime of exponent \(z< j\le r\) in m, with every other factor still above z. We may count all choices of that extra prime. The three specified labels t,r,j leave exponent \(s'=1-t-r-j\). Here \(z>.12,\ s'/z>2\): indeed \(s'>1-.206-2/7\) and \(z<1/7\). The remaining factors cost ordinary density
\[
      \frac1z\,\omega(s'/z),
\]
where \(\omega\) is the Buchstab function. To see the normalization directly, sum the cofactor product measures of dimension k with all coordinates above z, inserting \(1/k!\) for **only** those remaining k coordinates. For one factor the density at \(s'\) is \(1/s'\). For \(k\ge2\) multiplying the density by \(s'\) cancels one of k denominators; integrate the remaining \(k-1\) coordinates up to total \(s'-z\). Summing gives Buchstab's recurrence. Specifying t,r,j already counts all ordered choices of their labels, without a factorial for them. Only finitely many layers occur, and the least axis is above .12 and below \(1/3\). Use the fixed-box argument in [LD12 (6)](../../round89/long-divisors/riesz.md), as extended in [least-band §2](least-band.md), on the nonnegative counted boxes, with all restrictions then imposed by refinement. This gives the upper density K times the ordinary one, \(K=3.243310\), without requiring pointwise control at fixed q,p.

For \(v\ge2\), \(\omega(v)\le.57\): on \([2,3]\) maximize \((1+\log(v-1))/v\), using \(.57e^{.57}>1\); the remaining intervals follow by the delay equation. Hence the loss per \(dt\,dr/(tr)\) is at most
\[
 \frac{1.85}{z}\log(r/z)\le
 \frac{1.85}{z}\frac{3\varepsilon}{2w-\varepsilon}.                   \tag{5}
\]
There is no use of a lower bound on the three-prime layer in (1). The returning hits can be triples or have more factors. What matters is the actual limiting lower bound for their **sum**, with any positive cells of (4) and negative charge (5) combined first on the same band.

## 4. Integer ledger

Run `py -3 -B witness_credit.py` with NumPy. Use units \(1/N,\ N=120000\). Take t,u,v cells of width 60 and \(\varepsilon\) cells of width 30. Lower t from .15 to .206, u,v from .025 to .10, upper \(\varepsilon\) through .010; take only \(u>v\) at the lower edges. In this paragraph write \(t,u,v\) for lower **integer** coordinates, \(T,U,V\) for their upper edges, \(j\) for upper \(\varepsilon\). Then
\[
 w_-=(N-T)/6,\quad w_+=(N-t)/6,\quad r_-=w_-+j-30,\quad r_+=w_++j.
\]
Require \(7r_+<N,\ 2U<2w_--j\). We have \(dt\,dr=dt\,d\varepsilon\) in continuous units. For each of (3)'s possible placements let \(y_-,y_+,e_+,f_+\) denote the indicated extrema and set
\(P=\min(N+y_-,2N-3y_+),\ S=P-2y_+\).
Use the largest P passing \(3S>2N,\ S>4e_+,\ S>2e_++4f_+\), or zero if none. Then
\[
 B_+=2w_+-(j-30)-u-v,\qquad E_-=\min(4v,\lfloor P/2\rfloor-T-r_+-U-V).
\]
Test \(B_+<4v,\ E_->2V\). The function g is increasing in its first entry through four times the second, and nonincreasing in the second on this domain (\(s/(s-v)-\log(s/v-1)>0\)). Thus the lower difference used in (4) is
\[
  N\big(g(E_-,V)-g(\max(B_+,2v),v)\big).
\]
Choose only positive lower differences. Multiply by \(60^2/(UV)\) and sum. Charge (5) by
\( (3.7N/(2w_--j))\,3j/(2w_--j)\).
Only after subtracting this loss take the positive part per \((t,\varepsilon)\) cell, since otherwise its entire true witness count can be bounded below by zero. Multiply by \(60\cdot30/(T r_+)\) for the unweighted incidence count, or by
\(4t\cdot60\cdot30/(r_+N^2)\) at weight \(\lambda\), or by \(4\alpha(N-T)\cdot60\cdot30/(r_+N^2)\) on the cells with \(t\ge.163N\) at weight \(\psi_0\). The resulting prices are lower bounds.

For the log in g, use \(2\sum_{k=1,3,\ldots,17}b^k/k,\ b=1-2v/s\in[0,1/2]\), flooring each term and recursively each power at scale \(10^6\). The power error in grid units remains below \(4/3\) by contraction; the omitted tail is below one grid unit and total error below 100. Use opposite directions on the two contributions and then round the paid amount per u,v cell down at \(10^{-10}\). All signed 64-bit products stay safe: \(E_-,B_+\le4v<.4N\), the power numerator is at most \(10^6 N^2\), and the positive g difference at most 50 in ordinary units; before dividing by \(UV\) its scaled numerator is below \(1.81\cdot10^{15}\), after division below \(2.1\cdot10^8\) with at most 50,000 summands per row. The outer arithmetic uses fractions. The replay gives 2,554 retained parameter cells, 1,236 with positive net credit and 6,154,100 priced replacements in those cells. It checks (2) numerically by rational inequalities; the sieve transfer is a paper input.
