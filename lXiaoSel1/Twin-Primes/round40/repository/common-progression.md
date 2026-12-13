# R40 · A common prime progression for both signs, with an arbitrary parent multiplier

The issue is **not** forcing the same residual quotient for both signs. Take [R39 §§1–2](../../round39/repository/paired-boxes.md), with its original exceptional set, \(Y=X/d,\ L=\log X\), and good dyads \(P<p\le2P\), \(U=Y/P\). Fix any integer \(s\ge3\) independently of X. Everything below is uniform in the retained odd d, not just at d=1.

For every one of those \(>.0013L\) dyads there are fixed disjoint pools of primes and a fixed choice of arities, one for each sign, as in R39. There are \(\gg_s P^2/L^s\) increasing s-term progressions of primes \(p_1,\ldots,p_s\) in the first pool with
\[
 D(\Delta)\ll_s 1,\qquad D(e)=\exp\left(\sum_{\ell\mid e}1/\ell\right)\ (e\ne 0),
\]
where \(\Delta\) is the common difference. For **each** such progression and **each** \(h=\pm2\), one of the following holds as dictated by those arities:

1. There are \(\gg_s G(d)^s U/L^{s+1}\) primes \(r\asymp U\) such that **all** \(dp_i r+h\) are prime.
2. For some scale Q fixed already for the dyad, there are \(\gg_s G(d)^s U/L^{s+2}\) pairs of primes \(q\asymp Q,\ r\asymp U/Q\) such that **all** \(dp_i qr+h\) are prime.

Here \(G(d)=\prod_{\ell\mid d}(\ell-1)/(\ell-2)\) for odd d. Every product before adding h is in \((X,2X]\), each variable prime exceeds \(Y^{.18}\), each p lies in \((Y^{.18},Y^{.181}]\), and primes within a quotient are distinct. The arities may differ. These are true prime tests, not predictions from independently sieving two signs. No congruence-cell assertion from R39 is imposed here.

## 1. Scaling the progression lemma at bad slopes

We need the following variation of the [uniform progression lemma](../lead/progression-lemma.md), using its CFZ input and notation. Let Z be the axis scale (denoted Y there). For j fixed, take the \(j+1\) forms
\[
             x,\qquad A b_i x+h_i,\quad 1\le i\le j ,
\]
where A is odd and positive, each \(h_i=\pm2\), and A and the positive \(b_i\) are at most \(Z^{C}\). All prime factors of the \(b_i\) exceed \(Z^\kappa\), for fixed \(0<\kappa<1\); allow \(b_i=1\). Assume
\[
             E_0=\prod_{i<i'}(b_i h_{i'}-b_{i'}h_i)\ne0 .
\]
Count x in an interval of length \(O(Z)\) on which all tests are primes \(>Z^\kappa\). The upper bound is
\[
     \ll D(E_0)^{j+1}G(A)^j Z/(\log Z)^{j+1}.                         \tag{1}
\]
If \(D(E_0)\le M\) and a subset of these x has size at least \(cG(A)^j Z/(\log Z)^{j+1}\), for fixed positive c and M, the number of increasing s-term progressions in that subset is
\[
              \gg G(A)^{js} Z^2/(\log Z)^{(j+1)s}.                    \tag{2}
\]
The constants are uniform in A. The same statements apply after translating the full interval and all the forms together.

Here is the modification, relevant when \(G(A)\) itself is unbounded. Use \(R=Z^\eta\) as in that lemma, fixed \(w\) large, and \(G_I(A)\) for the product over the prime divisors in I only. At odd primes \(\ell\le R\) dividing A there is **one** forbidden residue from x; all other forms there are nonzero constants. At odd primes not dividing A the forbidden count \(\rho_\ell\) is at most \(j+1\), equal to it off \(E_0\). Thus for \(w<\ell\le R,\ \ell\mid A\), the normalized local factor of \(\mathcal A\) in the lemma is \((1-1/\ell)^{-j}\), comparable in product to \(G_{(w,R]}(A)^j\) since the ratios are \(1+O_j(\ell^{-2})\). Therefore
\[
 (\log w)^{j+1} G_{>w}(A)^j
 \ll \mathcal A\ll
 (\log w)^{j+1}G_{>w}(A)^j D(E_0)^{j+1}.
\]
The omitted \(\ell>R\) part of \(G(A)\) is \(1+o(1)\) uniformly, since \(A\le Z^C\). The constants here are independent of w. In the CRT calculation the independent arguments at a pair of rank-two forms still see the product of the two hit probabilities, even when the hit set has one element. In the Euler derivative estimate one merely adds the exceptional prime divisors of A to those of \(2E_0\); their product is still of polynomial size. Thus the same normalized linear-forms estimates with error \(O_{j,s}(1/w)+o_w(1)\) hold, and the singleton calculation gives (1).

The admissible classes at \(W=\prod_{\ell\le w}\ell\) are at most
\[
    \ll W(\log w)^{-j-1}G_{\le w}(A)^j D(E_0)^{j+1}.
\]
Take a best class, as in the lemma. The relative-density lower bound after dividing by \(\mu_*\) is independent of A and w: the products at \(\ell\le w\) and \(\ell>w\) multiply back to \(G(A)^j\). The lemma's CFZ argument now gives \(\gg (Z/W)^2\mu_*^s\) ordinary progressions, and \(\mu_*\gg_w G(A)^j/(\log Z)^{j+1}\) since w has been fixed. This proves (2). In particular a common multiplier with many small prime factors does not incur an uncontrolled singular-series loss.

## 2. Starting density and the sum of the two quotients

Use R39 §2, increasing its per-sign supply to \(\gg G(d)U/L^2\): this factor was available there because \(G(dp)\ge G(d)\). Since \(G(d)\ge1\), the square and shared-prime exclusions remain negligible. Choose the arities, scales and disjoint prime pools by the pigeonholes and the random coloring in R39, **without** its later thinning by congruence cells. Write \(j_h=0\) for a single residual prime and \(j_h=1\) for a pair; \(b=j_++j_-\). Put \(m_h=r_h\) or \(q_h r_h\) respectively. The scales of the two residual sides multiply to \(U^2\), and are all \(\gg X^{.1728}\). The number of accepted tuples \((p,m_+,m_-)\) is
\[
                        \gg \frac{P U^2 G(d)^2}{L^{5+b}}.             \tag{3}
\]
Each quotient determines its coordinates by disjointness of pools. Put \(V=U^2/L^{2+b}\); there are \(O(V)\) ambient pairs of quotients by PNT.

For each fixed \(B>0\),
\[
         \sum_{m_+,m_-}D(m_++m_-)^B\ll_B V                            \tag{4}
\]
even on the ambient prime product. Indeed fix all but \(r_-\) of scale T. Write the sum of the quotients as \(M+ar_-\) with \(a=1\) or \(q_-\). Divisors of a cost a bounded D-factor. Expand the rest over squarefree \(n\mid M+ar_-\) coprime to a with coefficient \(\prod_{\ell\mid n}(e^{B/\ell}-1)\le C_B^{\omega(n)}/n\). For \(n>T^{1/4}\) the total per integer is \(T^{-1/4+o(1)}\) by the divisor bound on the nonzero integer of size \(T^{O(1)}\). At smaller n there is one residue, with at most
\[
                 \ll T D(n)/(n L)
\]
prime choices. This follows by the singleton upper calculation of the uniform progression lemma for the form x, restricting to the residue and omitting all sieve primes dividing n: the length is divided by n, the extra Euler correction is \(O(D(n))\) and the \(O(R^4)\) error is harmless for \(R=T^\eta,\ \eta<1/10\). Equivalently one may use Brun–Titchmarsh on a reduced class; a nonreduced class here has no prime of the required size. Summing uses convergence of \(\sum C_B^{\omega(n)}D(n)/n^2\), then PNT on the remaining axes. This proves (4).

For fixed quotients the three p tests are \(p,dm_+p+2,dm_-p-2\). Apply (1) with \(E_0=-2(m_++m_-)\), choosing \(\kappa\) small once for all axes. By (4) with \(B=4\), the part with \(D(m_++m_-)>M\) costs at most \(O(M^{-1}P V G(d)^2/L^3)\) in (3). Take M a sufficiently large fixed constant. By (1) again, \(\gg V\) retained pairs must have \(\gg P G(d)^2/L^3\) accepted p each. Apply (2) on that actual subset. The number of incidences of an increasing progression of s primes p with a common pair of quotients is consequently
\[
                   \gg V P^2 G(d)^{2s}/L^{3s}.                        \tag{5}
\]

## 3. Removing expensive common differences after the first progression

For an increasing prime progression \(\mathbf p\) with gap \(\Delta\), count all common quotients on one sign. If a q is present fix it provisionally, otherwise replace q by 1. In r the forms are \(r,dp_iqr+h\); the exceptional primes of \(E_0\) divide \(2 q\,s!\,\Delta\). Using (1) then PNT for q if present, the one-sign count is
\[
  \ll_s D(\Delta)^{s+1}\,G(d)^s U/L^{s+1+j_h}.                        \tag{6}
\]
This includes all edges subject to the original tests and pools. The count of joint pairs is at most the product of these bounds.

For every fixed B, the sum of \(D(\Delta)^B\) over increasing prime s-progressions in the p range is \(O_B(P^2/L^s)\). Indeed for a fixed \(\Delta>0\) the s tests \(x+i\Delta\) have upper price \(O_s(D(\Delta)^s P/L^s)\) by the original uniform progression lemma. Sum using \(\sum_{\Delta\ll P} D(\Delta)^{s+B}\ll_{B,s}P\) by squarefree expansion and counting multiples. With \(B=2(s+1)+1\), (6) bounds the part of (5) at \(D(\Delta)>M'\) by \(O_s(1/M')\) times its displayed scale. Fix \(M'\) large.

At most \(O_s(P^2/L^s)\) progressions remain (the moment at zero), each with \(O_s(V G(d)^{2s}/L^{2s})\) pairs by (6). Hence \(\gg_s P^2/L^s\) progressions each have \(\gg_s V G(d)^{2s}/L^{2s}\) common pairs. Dividing by (6) on the opposite side proves both asserted one-sign lower bounds for **the same** first progression. The two residual sides can now be treated separately. In particular the two signs do not require a common final argument, which would face a local obstruction when \(d=1\).

## 4. All used axes in true prime progressions

Fix any further integer \(t\ge3\). Write \(e_h=1+j_h\), the number of residual prime axes for sign h. Keep s and t fixed. In each good dyad there are at least
\[
       \gg_{s,t} \frac{P^2}{L^s}
          \prod_{h=\pm2}
          \frac{U^2 G(d)^{s t^{e_h}}}{L^{e_h t+s t^{e_h}}}            \tag{7}
\]
choices of a **common** increasing s-progression of p primes, and for each h one increasing t-progression per residual prime axis, with all entries of both complete arrays prime. The axis lengths are fixed, not the growing lengths of R39. The residual progressions for the two signs are separate; their common differences need not agree. All variable primes, scales and products obey the conditions above. The outputs across the two arrays are distinct by R39 §4.

To check (7), fix a first progression found in §3. For a single residual r apply (2) directly with \(A=d,\ b_i=p_i,\ h_i=h\), since \(D(E_0)\ll_s D(\Delta)\). This gives \(\gg U^2G(d)^{st}/L^{(s+1)t}\) choices.

For two residual axes use [progression-grids §§1–3](../lead/progression-grids.md) with anchors \(p_i\), q of scale Q, r of scale \(T=U/Q\), and the common multiplier d. We record why the d factors cancel as needed. For each fixed r, (1) gives degree \(O_s(G(d)^s Q/L^{s+1})\), since the determinant after removing d has primes only from \(2r\,s!\,\Delta\). Thus \(\gg T/L\) primes r have degree \(\gg G(d)^s Q/L^{s+1}\) by §3. By (2) this yields
\[
                   \gg Q^2T G(d)^{st}/L^{(s+1)t+1}
\]
incidences of a q-progression with one common r. The determinant for the subsequent r test, **excluding d**, is the product of \(h(p_iq_j-p_{i'}q_{j'})\) over distinct unordered position pairs; it is nonzero by the disjoint pools and unique factorization. Its D-weight has every fixed moment bounded in total by \(O(Q^2/L^t)\) over q-progressions by [progression-grids (5)](../lead/progression-grids.md), which has no d in its hypothesis or test. For a fixed q-progression the number of r is bounded by (1), namely \(O(D(E_0)^{st+1}G(d)^{st}T/L^{st+1})\). Thus, just as in §3, a fixed large determinant-weight cutoff retains a positive fraction of the incidences. There are \(\gg Q^2/L^t\) q-progressions each supporting \(\gg G(d)^{st}T/L^{st+1}\) common r and having bounded determinant weight. For each, (2) gives \(\gg G(d)^{st^2}T^2/L^{(st+1)t}\) final progressions of r. This proves the required factor of (7) since \(QT=U\). All scales are fixed powers of X or larger, so the parameters in (1)–(2) can be chosen uniformly. Finally the two sides can be combined freely after the shared first axis is fixed.

For d=1 this yields both signs on the same initial prime progression on every sufficiently large scale, with either a two-dimensional or three-dimensional array for each sign. It does **not** select one of those alternatives or give a progression of actual twin primes.
