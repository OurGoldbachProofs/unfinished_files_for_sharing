# R57 · Full hidden count jointly with the two exterior records

This is a companion to [interlaced §§1–4](interlaced.md), with exactly the same hypotheses and analytic inputs. Strengthen the interval assumption to \(N_i\le N_0\) for a fixed constant. We do **not** assume the harmonic mass of a nonempty band is bounded below. With \(\Pi\) Poisson of mean \(\sigma=\sum_{l\in S}1/l\), independent of \(B_*,N\),
\[
 \mathrm{TV}\big((B(p-h),T(p-h),K_S(p-h)),(B_*,T(N),\Pi)\big)
                    \ll_{N_0} (1+\sigma)^{-1/2}.                      \tag{1}
\]
Other constants depend on the fixed exponents and h. This is the integer count **with multiplicities**. Distinct-prime count may replace it at a negligible cost. It is a weaker bound for just the parity, for which interlaced (1) is preferable.

## 1. Removing B

In interlaced (4) use \(e^{-\sigma}(1+\sigma)^{4K}\ll_K (1+\sigma)^{-1/2}\). In removing \(\log b\) from the kernel, do not pay \(e^{-\sigma}\) separately for each full or nearly empty band. From interlaced (5) the actual cost is
\[
 \ll_{N_0}\sum_i e^{s_i-\sigma}\frac{\log U}{W_i}
 \ll e^{-\sigma/2}\sum_i\sqrt{\frac{\log U}{W_i}}
 \ll e^{-\sigma/2},                                                     \tag{2}
\]
using \(s_i\le\sigma,\ e^{s_i}\ll W_i/\log U\). This applies also to the ordinary law. All that remains is to replace the third argument in \(\mathcal I_\mu^0(F)\) by an independent Poisson count, uniformly for all \(|F|\le1\). The remaining b and t law is the independent comparison of interlaced §4 with the improved cost (2).

## 2. Separating labels from sizes

Fix the highest marked band i in that integral. Normalize \(\sum_v1/v\) to probability, retaining its outside factor \(\asymp e^{s_i}\). Each lower hidden prime l independently contributes an integer \(J_l\) with \(\Pr(J_l=k)=(1-1/l)l^{-k}\), both to the **label** \(\Omega(v)=\sum J_l\) and to the **size** \(\log v=\sum J_l\log l\). In increasing order of l replace only the label variable by an independent copy. The kernel continues to use the original sizes.

At the step for l, the preceding labels are already independent of every size. Their sum differs from Poisson of mean \(s(l)=\sum_{q\in S,\ q<l}1/q\) in TV by \(O(1/U)\): for one geometric variable the TV cost versus Poisson of mean \(1/q\) is \(O(1/q^2)\), and independent products add these bounds. A Poisson variable of mean s differs from its translate by one by at most \(O(1/\sqrt{1+s})\) in TV by unimodality and the maximal atom (Stirling). Thus after averaging all earlier labels, changing the current label k to \(k'\) changes the test by at most
\[
                         O\big(|k-k'|/\sqrt{1+s(l)}\big).              \tag{3}
\]
This is exact zero for equal labels, and otherwise uses \(s(l)\le O(\ell)\).

Freeze b,t,r,z and all remaining variables except \(k=J_l\) and its copy \(k'\), with the earlier labels already averaged. Write \(A(k)\) for this averaged test as a function of the label, \(D(k)=g_i(y-k\log l)\) for the size kernel (y contains \(-\log t\) and all other frozen sizes). The cost of this swap is the integral of
\[
              \tfrac12\mathbb E[(A(k)-A(k'))(D(k)-D(k'))].
\]
In particular, it is **not** necessary to charge the full sensitivity of the size kernel alone. Sum t with weight \(1/t\) using interlaced (5) after (3); for \(k\ne k'\), \(1+|k-k'|\log l\ll |k-k'|\log l\), and \(\mathbb E|k-k'|^2\ll1/l\). Together with \(D_U\asymp\log U\) and the bounded r sum, the total price of these swaps is at most
\[
  O_{N_0}\!\left(
   \sum_i e^{s_i-\sigma}
   \sum_{j<i}\sum_{l\in S_j}\frac{\log l}{W_i l\sqrt{1+s(l)}}\right).   \tag{4}
\]

To sum even when nonempty bands are very thin, note that
\[
 e^{s_i-\sigma}\le e^{(s_i-\sigma)/2}
 \ll e^{(s(l)-\sigma)/2}\sqrt{W_i/\log l}\qquad(l\in S_j,\ j<i)
\]
by Mertens. The remaining factor \(\sqrt{\log l/W_i}\) sums to \(O(1)\) over \(i>j\). Thus (4) is
\[
 \ll_{N_0} \sum_{l\in S}\frac{e^{-(\sigma-s(l))/2}}{l\sqrt{1+s(l)}}
 \ll (1+\sigma)^{-1/2}.                                                 \tag{5}
\]
For the last estimate use unit slices in \(\sigma-s(l)\), each with harmonic mass \(O(1)\), and \(1+\sigma\le (1+s(l))(1+\sigma-s(l))\).

## 3. Restoring the top-band count

The now independent lower labels give Poisson of mean \(s_i\) up to \(O(1/U)\). At fixed r their shift by \(1+\Omega(r)\) can be replaced by an independent Poisson shift of mean \(\sigma-s_i\). By the same translation bound the total conditional TV cost is
\[
 \ll 1/U + \frac{1+\Omega(r)+\sigma-s_i}{\sqrt{1+s_i}} .
\]
Here the factor \(1/(1+\Omega(r))\) in interlaced (3) cancels any growth with r. Use the first line of interlaced (5) rather than the bound for a whole band. Since \(\sum_r1/r\ll1\), the integral of this error is
\[
 \ll_{N_0} 1/U+
 \sum_i e^{s_i-\sigma}\big(\sigma_i+1/W_i\big)
        \frac{1+\sigma-s_i}{\sqrt{1+s_i}}
 \ll (1+\sigma)^{-1/2}.                                                 \tag{6}
\]
Indeed the \(\sigma_i\) sum is again a unit-slice sum because \(s_{i+1}-s_i=\sigma_i=O(1)\); and \(\sum_i1/W_i\ll1/\log U\). Equations (2), (5), (6) prove (1) for all tests simultaneously. There is no averaging over a random choice of S.
