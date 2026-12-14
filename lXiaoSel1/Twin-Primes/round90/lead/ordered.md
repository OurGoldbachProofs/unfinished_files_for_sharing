# R90b · Simultaneous slopes via quadratic orderings and adaptive end points

**What is added.** [R90](bare.md) bounds bare, not enlarged, matching bands at a single slope. It does not bound intersections of different slopes by assertion. Here we obtain a simultaneous exact deletion for one arbitrary list **and** many others at the same prime, provided the other lists come from intervals in quadratic orderings. We also obtain a per-label maximal inequality in which the interval cuts may vary arbitrarily with that label and the input vectors. Neither statement assigns arbitrary phases to individual edges.

## 1. One carry expansion, including nonunit slopes

Fix an odd prime p, \(m=p-1,\ \Gamma=\mathbb Z/m\). Write \(e_b(t)=\exp(2\pi i t/b)\). Use \(D(c)\), \(c\ne0\), as in [R90 §1](bare.md). Let \(\kappa_0,\gamma_0>0\) be valid exponents in that note, shrinking \(\gamma_0\) to \(<1/4\) as needed. Take
\[
       0<\kappa<\min(\kappa_0,\gamma_0/20),\qquad
       s=Ai+Bj,\quad
       \max_{a=A,B,A+B}\gcd(a,m)\le p^\kappa,\quad |S|\le p^{1/2+\kappa}.
\]
A simple change of phases gives, for **every** polynomial Q over \(\Gamma\) of total degree at most two and any complex \(w\) with \(|w|\le1_S\),
\[
 \left\|\big(D(c)_{ji}w(s)e_m(Q(i,j))\big)_{ji}\right\|_{\rm op}
     \le 2\gcd(A,m)\gcd(B,m)\ p^{-\gamma_0}.                         \tag{1}
\]
This includes the case \(2AB\) is not invertible, e.g. even the product slant \(A=B=1\) has this issue.

**Proof.** All terms except \(dij\) in Q give separate row/column phases. For each prime \(l\mid m\) choose an integer lift \(A'\equiv A\pmod m\) with
\(v_l(A')=\min(v_l(A),v_l(m))\).
Indeed when \(v_l(A)\ge v_l(m)\), avoid one residue of \((A'-A)/m\) modulo l, and use CRT. The analogous choice \(B'\) is independent. Put \(g=2\gcd(A,m)\gcd(B,m)\). Then \(t=2A'B'/g\) is integral and a unit modulo m; choose \(\lambda t\equiv d\bmod m\). Thus
\[
 e_m(dij)=e_{gm}\big(\lambda(A'i+B'j)^2\big)\,
          e_{gm}\big(-\lambda(A'i)^2\big)e_{gm}\big(-\lambda(B'j)^2\big).
\]
Use the representatives \(0\le i,j<m\). For each \(0\le s<m\) expand
\[
 e_{gm}(\lambda(s+mr)^2)=\sum_{k=0}^{g-1} b_s(k)e_g(kr),
 \qquad |b_s(k)|\le1,
\]
using normalized Fourier coefficients on \(\mathbb Z/g\). Here \(r=(A'i+B'j-s)/m\), so \(e_g(kr)=e_{gm}(k A'i)e_{gm}(k B'j)e_{gm}(-k s)\). The two outside quadratic terms were also separated. Thus every k costs at most \(p^{-\gamma_0}\) by R90, proving (1). No bound on the ordinary size of A,B,Q or their lifts was needed. ∎

## 2. Per-label maxima, not just fixed windows

Take \(J\ge 0\) fixed polynomials \(Q_1,\dots,Q_J\) of total degree at most two over \(\Gamma\), allowed to depend on the entire input row; here “fixed” means common to all labels on this slant. Suppose
\[
                          J\le\kappa\log p/\log\log p .
\]
For each s let \(I_{s,\nu}\) be an arbitrary cyclic interval of \(\Gamma\), full and empty allowed. Take any Boolean function \(B_s:\{0,1\}^J\to\{0,1\}\), also allowed to vary with s. For unit Hilbert-valued vectors a,b, write
\[
 Z_s(I,B)=\sum_{Ai+Bj=s} D(c)_{ji}\langle a_i,b_j\rangle
       B_s\big((1_{I_{s,\nu}}(Q_\nu(i,j)))_{\nu\le J}\big).
\]
In \(Ai+Bj\), B is the slant coefficient, not the Boolean function. Uniformly over all admissible choices,
\[
 \boxed{\quad\sum_{s\in S}\ \sup_{I,B}|Z_s(I,B)|\le p^{-\gamma_0/2}.\quad}      \tag{2}
\]
The supremum is inside the sum but outside the individual matching. Equivalently the corresponding masked operator with arbitrary scalar phases per retained matching has this norm bound. In particular along each matching one may truncate any second linear form \(Ci+Dj\), or its square, to differently placed intervals. There is **no gcd requirement on this second form** when used as a cut on a matching.

To prove (2), choose intervals, Boolean functions and aligning phases separately for each s; all choices are finite apart from the phases. Split each Boolean test as a disjoint sum over its at most \(2^J\) accepting patterns. Each variable takes its interval or the complementary interval. By the geometric series the normalized Fourier coefficient at k of **any** such interval is at most
\[
 b(k)=\begin{cases}
 1&k=0,\\1/(2\min(k,m-k))&1\le k<m.
 \end{cases}
\]
In particular \(\sum b(k)\le 3+\log m\). Expand the patterns, retaining the phase and the dependence of every coefficient on s. At fixed frequency tuple \(\mathbf k\) all polynomials have already combined into **one** \(Q=\sum k_\nu Q_\nu\), so (1) costs g just once, not \(g^J\). The remaining scalar coefficient on the matching has modulus at most \(2^J\prod b(k_\nu)\). Summing bounds the result by
\[
      2p^{2\kappa-\gamma_0}\big(2(3+\log m)\big)^J
              \le 2p^{4\kappa-\gamma_0}.
\]
This proves (2). The argument gives operator norm for arbitrary fixed tests, and hence the Hilbert version by tensoring. We never assign different operators to different labels on the passive space.

## 3. A multi-slant consequence on the genuine integer rows

On one prime-table factor take a list of at most \(1+\lfloor\kappa\log p/\log\log p\rfloor\) slants \(s_\nu=A_\nu i+B_\nu j\). Require the three gcd bounds and the \(p^{1/2+\kappa}\) label bound separately for each. All except possibly one prescribed list have the form
\[
            S_\nu=\{s:q_\nu(s)\in I_\nu\},\qquad \deg q_\nu\le 2
\]
with \(I_\nu\) a cyclic interval and the polynomial over \(\Gamma\). An affine shift can be absorbed into \(q_\nu\) or the arbitrary list. The union of the exact lists has norm at most \(p^{-\gamma_0/3}\), including arbitrary matching phases according to the **first** slant hit, ordering the unrestricted list last. Indeed apply (2) to each slant, excluding previous ones via their \(Q_\mu=q_\mu(A_\mu i+B_\mu j)\); the tests are complements of intervals, so no weighted overlap correction is needed. Sum over the slants. No assumption on pairwise determinants or overlap multiplicities occurs. The same proof works if each structured list is a Boolean combination of tests, counting the total number of earlier polynomials instead.

Take \(L=\log X,\ \ell=\log L,\ H=\mathfrak S_2 X/L^2,\ X<n\le2X,\ h=\pm2\), and exactly the old complete rows of [R90 §2](bare.md): true \(LP\) against \(Lf'\) with
\(f'=-P+\tfrac12 F_{(.161,.170]}+\tfrac12 F_{(.206,.46]}+F_{(.46,\infty)}\)
on distinct true prime products, cut by the smaller \(\log_X\) factor. At **every** \(p\parallel q,\ p>\exp(\ell^2)\) one may apply this multi-slant union, with all choices measurable in \(q,\beta\) and the vectors. Alternatively one may use a single S with the adaptive cuts of (2). Across primes and then across slants at the first prime hit, one may take absolute values of individual label totals **after** the other indices are summed. The integral of those first-hit absolute values costs \(o(X)\), equivalently \(o(H)\) in counts.

For clarity, in the [earlier CRT argument](../../round88/lead/multislant.md) the unforced old order intersections cost \(p^{o(1)}\) by the separated unit phases; the new local norm before them is at most \(p^{-\gamma_0/3}\). The survivors have norm \(\le1+O(p^{-c})\), c fixed. At forced primes charge \(8/(p-1)\) as before. The cumulative operator price is \(\ell^{O(1)} L \exp(-c'\ell^2)\) using \(c'>0\). The two integrated energies are \(O(XL)\) each; charge any optional sparse graph once on this same first-hit partition. This proves the stated scales in either direction without assuming an estimate on the other sign. The old projected table is essential: an arbitrary prior graph cut could break (1).

## 4. Why this does not follow by summing separate bounds

Here are examples at the local scale, not a statement about asymptotic signed mass.

* Let \(r=\lceil\sqrt p\rceil\). For \(s=i+j\in\{0,\ldots,r-1\}\), impose the additional test \(2i+j\in\{0,\ldots,r-1\}\). At i=0 there are r simultaneous hits, and at j=0 there are at least \(\lceil r/2\rceil\). The determinant is −1 and there are \(r^2\) simultaneous hits. Entrywise Hilbert–Schmidt and degree Schur pay order one, not a power saving. A single slant need not give the sum on this intersection; (2) does.
* A genuinely nonlinear cut is \(Q(i,j)=(2i+j)^2\bmod m\) in the half-interval \([0,m/2)\). As a function of the second label \(t=2i+j\) it need not be cheap to impose by ordinary linear Fourier expansion. In fact if \(f(t)=1_{[0,m/2)}(t^2\bmod m)\), then \(\sum|\widehat f|\gg\sqrt m\) as \(m\to\infty\) through even integers. The nonzero fixed Fourier modes of \(t^2/m\) average to zero since
\(\big|m^{-1}\sum_t e_m(k t^2+l t)\big|^2\le \gcd(2k,m)/m\)
by squaring and shifting. Continuous upper and lower approximation of the half-interval therefore gives \(m^{-1}\sum_t f(t)\sin(2\pi t^2/m)\to1/\pi\). Expand f in linear characters, apply the same bound at \(k=\pm1\) and conclude. The quadratic lifting in (1) avoids that cost. Here the half-interval is a **filter** in (2), not a second full-slope deletion of that density.
* One cannot allow arbitrary subsets of the edges of each matching: on \(r\) product labels, some common phase sector of opening \(\pi/3\) contains at least a sixth of the off-diagonal edges. Select only those edges and test with normalized constant vectors, rotating the sum by the centre of the sector. Since each product label has at most two diagonal entries the projection is \(\gg r/\sqrt p\). Nor does this proof cover two unrelated **arbitrary** sparse label lists at the same p, arbitrary changes of ordering per label, or all \(m\) product labels. The main scalar threshold .71512 remains unproved.
