# R39 · Exact Ω-slices, simultaneous alternatives and a signed-square test

**Status.** Paper consequences of [R37b](../../round37/correlation/exact-neighbours.md), hence of the stated estimates of [Hughes v1, Theorems 12 and 36](https://arxiv.org/html/2612.15815v1#S10); and, where specified, of [folded rows](../../round37/repository/folded-rows.md). The balanced table at the end is a counterexample to a proposed inference from first moments only, not a counterexample about integers. We do not infer a twin-prime estimate.

## 1. Conditioning the real row law on Ω, including beyond the repeated-3 transition

Retain all parameters and counts of R37b. Write \(\ell=\log\log X\), fix any \(C>0\) and let
\[
  \mathcal D_k=\{D<d\le 2D:\ d\ {\rm odd},\ \Omega(d)=k\},\qquad
               k\to\infty,\quad k\le C\ell .
\]
Here and below sums over d use counting measure, and \(\mathbb E_k\) denotes the normalized mean on this set. The conclusions hold along every such sequence, uniformly over the power-range dyads of R37b. For either fixed sign \(h=\pm2\), let \(Z_{2,h}\) be its normalized two-prime count \(Z_d\) in R37b, and \(Z_{1,h}\) the count for a single prime m in \(X<dm\le2X\), \(dm+h\) prime, with the same multiplier \(dW_d/(HG(d))\). Then
\[
       \mathbb E_k Z_{2,h}=c+o(1),\qquad
       \mathbb E_k Z_{1,h}=1+o(1).                                  \tag{1}
\]
For each count divided by its limiting mean the selected-row upper price is \(K_*=4\), improved to \(3.268322\) for the two-prime count when \(rW_0\le1/3\). More precisely, for every fixed \(\tau>0,\ J>0\), the mean positive part above \(K_*+\tau\) is \(O_{\tau,J,C}(L^{-J})\). Thus the >24% and >30% conclusions of R37b hold on every such **exact** Ω-layer, and within the prime-replacement neighbourhoods of all but \(o(|\mathcal D_k|)\) of its rows, at the respective prices. This does not give the property on every d in such a layer or on prime multipliers.

### Size and light rows, without a local limit theorem

Let \(n=k-1,\ j=\min(n,\lfloor 3\ell\rfloor)\). Uniformly for this range as \(k\to\infty\),
\[
 |\mathcal D_k|\ \gg_\delta\
 \frac D L\,3^{-(n-j)}\frac{\ell^j}{j!}\,(1+j)^{-O_\delta(1)}
 \ \ge D L^{-O_{\delta,C}(1)}.                                     \tag{2}
\]
To see this take \(m=3^{n-j}p_1\cdots p_j\), with distinct primes \(j^3<p_i\le D^{1/(3j)}\). Then \(m\le D^{1/3+o(1)}\). Append a prime in \((D/m,2D/m]\), the unique largest; PNT gives \(\gg D/(mL)\) choices. The sum of reciprocals of the permitted small primes is \(\ell-O_\delta(\log(2j))\) or larger. Repetitions in its j-fold power have relative cost \(O(j^2\sum_{p>j^3}p^{-2}/\ell^2)=o(1)\) by the union bound. Dividing by \(j!\) and using \(j\le3\ell\) proves (2). This argument explicitly allows many copies of 3 at the upper end.

The light count (fewer than K occupied bands in each colour, even allowing repetitions) among these d is \(\ll |\mathcal D_k|(1+k)^{O_{\delta,C,K}(1)}\exp(-(\theta-\alpha)j)\). Remove a largest prime p from d and put \(m=d/p\). Since \(\log p\ge(\log D)/k\), the number with any one residual m is \(O_\delta(kD/(mL))\) by the elementary prime upper bound. The residual m is light. In its reciprocal sum put
\[
                       t=\frac{j}{\ell}(1-1/k),\qquad 0<t<3.
\]
Weight odd m by \(t^{\Omega(m)}\), and recover the desired coefficient by \(t^{-n}\). Outside the retained bands the Euler product over primes \(\le2D\) is at most
\[
    O\!\left((1-t/3)^{-1}\exp(t(1-\theta+\alpha)\ell)\right).
\]
Indeed 3 is separated, all higher powers of primes at least 5 cost a bounded multiplier, and the retained bands have harmonic mass \((\theta-\alpha)\ell+O(1)\) by Mertens. In a retained band the sum for a nonempty choice is \(\prod(1-t/p)^{-1}-1=O(t)\). There are \(O(\ell)\) bands, at most \(4K\) occupied, so they cost \(O_K((1+t\ell)^{4K})\), **not** an uncontrolled power of \(\ell\) when k grows slowly. Now \(1/(1-t/3)\le k\), \(t\ell=j+O(1)\), and
\[
 t^{-n}e^j\ll_C (1+j)^{1/2} 3^{-(n-j)}\ell^j/j!
\]
by Stirling: if \(n>j\), then \((3\ell/j)^{n-j}=O_C(1)\). This proves the claimed ratio. As \(j\gg_C k\), it tends to zero for every indicated sequence. Repeated window primes cost \(O(D/z)\) and are negligible by (2).

### Transfer

Each fractional cell of R37b is contained in a single Ω-layer. Take the log exponents in its (4), (6), (7) sufficiently large compared with the fixed exponent in (2), increasing the starting Hughes A before fixing K, and raising the clipping and BV savings accordingly. The light ratio just proved still tends to zero for the resulting fixed K. In (7) the \(O(1/L)\) model and logarithm losses multiply the cell's own size. For the prime count use exactly the same argument: in (2) there is just the q-prime in \((X/d,2X/d]\), in (6) the decomposition is \(t'=bq\) with boundedly many q choices, and the two input axes in the ordinary convolution BV upper estimate are d and q. Both scales exceed a fixed power of X and q is the SW prime. Thus the price 4 is valid. These arguments, including the high-multiplicity discard via \(2^{\omega(d)}\le\tau(d)\), prove (1) and the stated upper tails. This use of Ω is on the multiplier, not a replacement for \(\Omega(m)=2\).

## 2. An unconditional joint alternative at the same multiplier

Suppose now \(2D\le X^{1/4}\) in addition and \(s=.2,\ r=1/3\). Write \(E_h=Z_{2,h}\) in this narrow strip, \(c=\log2\), \(F_h\) for the normalized **whole** exactly-two count with \(P^-(m)>(X/d)^{.2}\), and \(P_h=Z_{1,h}\). All pairs in the following claims may use **different** m for the two signs. By [folded rows (1)](../../round37/repository/folded-rows.md) and (2), \(F_h+P_h\ge .2459\) holds for both signs outside an arbitrarily small inverse-log fraction of \(\mathcal D_k\). Since \(E_h\le F_h\), over 30% of d in \(\mathcal D_k\) have
\[
 E_+>.013,\qquad F_->.122\quad\text{or}\quad
 E_+>.013,\qquad P_->.122 .                                        \tag{3}
\]
Indeed the strict lower fraction from R37b is \(.979/(3.268422-.019)>.301\), and \(.019\log2>.013\). Thus **at least one** of the two displayed alternatives holds on >15% of this layer. The same holds on exchanging signs. The chosen branch can depend on the scale and layer. There is also a true mixed first-times-first bound
\[
        \mathbb E_k E_+F_-+\mathbb E_k E_+P_-
            \ \ge\ .2459\log 2-o(1).
\]
This uses (1); the negligible exceptional fraction absorbs the trivial \(O(L^2)\) bound on a normalized count. Neither summand individually has been bounded below by this argument.

## 3. A single signed-square question that separates the alternatives

Normalize \(U=E_+/c,\ V=E_-/c\), or take any two of the counts in (1) divided by their respective means, including \(P_+\) and \(E_+/c\). Let \(K_U,K_V\) be their upper prices. Then
\[
 0\le\mathbb E_k (U-V)^2\le K_U+K_V+o(1).
\]
Use (1), the arbitrary inverse-log excess above \(K_i+\tau\), the trivial pointwise log-power bound, and then \(\tau\downarrow0\). For the two narrow strips the current cap is 6.536644. A bound by **\(4-\sigma\)** for any fixed \(\sigma>0\) on a subsequence would give a genuine simultaneous event there:
\[
   4\mathbb E_k UV=\mathbb E_k(U+V)^2-\mathbb E_k(U-V)^2
                    \ge \sigma-o(1).
\]
For example at least \(\sigma/200\) of the d eventually have both \(U,V>\sigma/100\): above 5 the two tails cost \(o(1)\) even in the product, outside the desired event the remaining product is at most \(5\sigma/100\), and otherwise it is at most 25. This is a **sufficient open estimate**, not a deduction of that saving.

## 4. Why the number four is sharp for the listed first moments

This section is a finite nonnegative **table**, not an integer construction. At each odd d independently take a symmetric random sign \(e_d\). In direction \(+\), multiply the ordinary normalized cofactor density of each j-prime stratum by \(1+(-1)^{j-1}e_d\); in direction \(-\) use \(-e_d\). The prescription applies to subintervals and fixed boxes of any stratum by the same multiplier. These entries obey every individual upper price in §1. The sums of the one- and two-prime strata also obey every individual lower inequality in R37 and folded rows at their advertised s: they are either 2 or \(2\log((1-s)/s)>2\). Even the preceding R37 rough-total lower prices are compatible: the latter are at most \(4\log((.5-s)/s)\), and at the smallest listed \(s=.17\) the odd branch already gives \(2+2m_3(.2)>2.8\) while the even branch gives \(2\log(.83/.17)>3\). Here \(m_3(.2)=\int_1^3\log u\,du/(1+u)>.4\) by [R38's mass series](../../round38/lead/rough-302.md) (the first 16 positive terms at \(z=2/3\) suffice). For \(s=.18,.20,.22\) the same comparisons follow directly, using \(m_3(.2)\) for \(s\le.2\), and the trivial 2 otherwise. No claim is made for arbitrary additional integer tests coupling two different d.

In particular U and V for the opposite strips have disjoint supports, as do the two prime rows and the two types on one sign. Yet \((U-V)^2=4\) identically. Replacing \(-e_d\) by \(e_d\) on the negative shift instead makes the **mixed** opposite types disjoint. Hence no one specified alternative in (3) follows from these margins. It remains to justify that the model can retain even the many neighbourhood averages; simply checking four global means would not suffice.

Here is a stronger first-moment test on the table. For any fixed parameters take \(K\ge2\) in R37b. If the input supplied only one band it suffices to use two: in applying the one-band bound absorb the second chosen prime into its free cofactor, summing over its prime divisors at the cost of at most L in the coefficient. This does not affect the arbitrary requested log savings. For each cell C allow an **independent** choice of arbitrary complex functions \(f_i\) of modulus at most 1 on the chosen primes, one per selected band. Then there are realizations with
\[
 \sum_C\pi_C \sup_{f_i}
      \left|\sum_{d\in C} e_d \prod_{i\in T} f_i(p_i(d/b))\right|
                   = o_J(D L^{-J})                                  \tag{4}
\]
for every fixed J, simultaneously for all \(j\le L^B\). The argument also permits restricting to any Ω-layer, since it is constant on each C. Here \(p_i(d/b)\) is the prime of \(d/b\) in band i.

For a proof split each of the K chosen prime intervals into dyads, at most \(O(L)^K\) tuples altogether per T. For a fixed tuple of scales \(P_i\), put \(P_*=\max_i P_i\), with endpoints \(P_i<p_i\le 2P_i\). There are \(O_K(P_*)\) phase variables on this tuple. Approximate the unit discs by nets of mesh \(X^{-3}\); their combined log-cardinality is \(O_K(P_* L)\). For a subcell with m rows the summands have independent signs. The elementary Rademacher tail for the real and imaginary parts, by \(\cosh t\le e^{t^2/2}\), bounds every net sum by \(O_K(\sqrt{mP_*}\,L)\) simultaneously with probability tending to one, even after a union over all subcells and all j (there are at most \(X^{O(1)}\) subcells). The net replacement costs \(O_K(mX^{-3})\).

For fixed T, tuple and j there are at most \(O(D L^{2B}/\prod P_i)\) subcells, by the choices of b, subinterval and residue. The sum of their m is \(O(DL)\) since each d has at most \(\tau(d)\) representations. By Cauchy, ignoring the factors \(\pi_C\le1\), their aggregate cost is at most
\[
       D L^{O_{B,K}(1)}\sqrt{P_*/\prod P_i}
       \ll_K D L^{O_{B,K}(1)}z^{-(K-1)/2}.
\]
Summing over the remaining log-power choices proves (4). Independently of this bound the whole-layer unweighted sign sums are \(O(\sqrt{|\mathcal D_k|}\,L)\) simultaneously for every \(k\le C\ell\) with probability tending to one, by the same planar tail (or its real version). Thus a common realization exists, and by (2) the first moments are preserved on those layers to every inverse-log power. This demonstrates the exact limitation of the quoted marginal and one-cell data. No conclusion is drawn about how an actual shifted-prime sequence must behave at the signed-square gate.
