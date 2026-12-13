# R56b · All multiplier classes with the two prime biases retained

**Status.** Deduction from [the Gram correction](gram.md), including the project off-major estimate specified there and the coverage proof of [R55](../../round55/correlation/multiplier-moduli.md). This is a local paper argument, not a consequence claimed from the printed Hughes theorem alone. No conjectural zero-free strip is used. It matters that the formula below keeps the prime bias on **both** arguments.

## 1. Formula and order of quantifiers

Write \(L_0=\log Z,\ \ell_0=\log L_0\). Suppose
\[
 v_0=\log(\log D/\ell_0)\longrightarrow\infty,\qquad
 \log D=o(\sqrt{L_0}\,\ell_0),\qquad R\ge L_0,\quad
                          \log R=o(v_0\ell_0).
\]
Fix \(A\ge0\). For **each** interval \(I\subset(D,2D]\) of length at least \(D/R\), each \(m\le R\) and each class modulo m compatible with oddness, all but \(o(|I|/m)\) of its odd d in I obey (1) below simultaneously for
\[
  h=\pm2,\quad 1\le Q\le R,\quad r\bmod Q,\quad (r,Q)=(dr+h,Q)=1,
  \qquad Z\le U<V\le2Z,\quad V-U\ge Z/R.
\]
The assertion is uniform for prescribed rates in the three limits. There is **no omitted family of m**. The test of each multiplier progression has its own exceptional count; no rate on the proportion of uncovered d is claimed.

Use the single possible Page pair \((\chi_*,\beta)\) of [gram §1](gram.md), common to all tests at Z. Without one set \(f=1,\ \mathcal B(t)=1\). Otherwise f is the conductor, \(F'=[Q,f]\), and define
\[
 \mathcal C=\{c\bmod F':c\equiv r\bmod Q,\ (c(dc+h),F')=1\},
\qquad
 \mathcal B(t)=\mathbb E_{c\in\mathcal C}
 (1-\chi_*(c)t^{\beta-1})(1-\chi_*(dc+h)(dt+h)^{\beta-1}).
\]
The average is uniform. The set is nonempty: outside Q at most two residues are excluded at any odd prime, and at 2 the unit class is admissible. With
\(\mathfrak S(n)=2\prod_{p>2}(1-1/(p-1)^2)\prod_{p>2,\,p\mid n}(p-1)/(p-2)\),
we obtain
\[
 \#\{q\text{ prime}:q\equiv r\bmod Q,\ U<dq\le V,\ dq+h\text{ prime}\}
  =(1+O_A(R^{-A}))\frac{\mathfrak S(dQ)}{\varphi(Q)}
        \int_{U/d}^{V/d}\mathcal B(t)\frac{dt}{\log t\,\log(dt+h)} .       \tag{1}
\]
When a zero is present, omission of the correction in arbitrary classes would be unjustified. For example if f is odd, \(f\mid d,\ Q=1\), the factor is exactly \(1-\chi_*(h)(dt+h)^{\beta-1}\); q runs over all units at f. As in R55, this is not a result at the prescribed multiplier \(d=1\), and the signs do not require a common q.

## 2. Coverage and aggregated transfer

Take
\[
 H_{\rm base}=\sqrt{v_0}+\frac{\log(2D)}{\sqrt{L_0}}+
                   10(A+100)\frac{\log(2R)}{\ell_0},
 \quad H_i=B_1^{i-1}H_{\rm base},\quad z_i=L_0^{2 M_0 H_i}.
\]
Use the same finite trials, profile constraints and good colorings as in R55 §§2,6 and [moving-cover §§2–3](../../round52/correlation/moving-cover.md). These choices still have \(H_i\to\infty,\ H_i=o(v_0)\) and \(\log^2(2D)/(L_0\ell_0)=o(H_i)\). The small-modulus condition is now \([m,2]\le 2R\le L_0^{H_i/10}\). For any prescribed \(\epsilon>0\) a fixed finite number of trials and a suitable fixed \(B_1\) leave at most the fraction \(\epsilon+o(1)\) uncovered within each multiplier class and interval. To check the stronger d interval constraint in this assertion, the underlying scales satisfy
\[
 |I|/([m,2]\sqrt D\log z_{\rm last})\ge D^{1/2-o(1)},\qquad
 D^{.2}[m,2]/|I|\le D^{-.8+o(1)}.
\]
These are enough for the total-variation calculation on the small part and the four large-factor moments. The square tail has the same \(O(1/z_i+[m,2]\sqrt{2D}/|I|)\) bound. No union over all intervals or all m enters this assertion.

Fix a trial \(H=H_i\). Set \(q_0=3Z/D\) and for \(Z\le x\le8Z\) use \(\Lambda_{\mathcal P},g\) from gram at this x. In (1) of gram take \(\nu=-h\), write \(d=u a\), let \(\gamma(n)\) test \(n=u q\) with \(q\le q_0\) prime in the prescribed q progression, and choose the phase on the full a separately for each u. We may include the admissibility, interval and multiplier tests on that mask. Sum the absolute discrepancy over all successful d of one profile and coloring. There are at most \(L_0^H\) choices of u. Averaging over the good colorings, and then summing profiles, costs \(O(L_0^{2.21})\) as in moving-cover. In particular, for the d accepted at this trial the sum of absolute inner discrepancies
\[
 \sum_{d\ {\rm accepted}}
 \left|\sum_{\substack{q\le q_0\ {\rm prime},\ q\equiv r\bmod Q\\
                       x<dq+h\le2x}}
       \left\{\Lambda(dq+h)-\Lambda_{\mathcal P}(dq+h)
                  +g(dq+h)(dq+h)^{\beta-1}\right\}\right|
                     \ll Z L_0^{-490H}                                \tag{2}
\]
holds uniformly at each fixed sign, progression and x. The quantity inside braces is independent of the representation of d and of the color choice. In the no-zero case all terms with \(\chi_*\) are omitted.

## 3. The local computation for a prime input

For each single admissible d the corrected positive model in (2), i.e. \(\Lambda_{\mathcal P}(dq+h)-g(dq+h)(dq+h)^{\beta-1}\), has sum over those q equal to
\[
    \frac{\mathfrak S(dQ)}{\varphi(Q)}
       \int_{\substack{t\le q_0\\x<dt+h\le2x}}
                   \mathcal B(t)\frac{dt}{\log t}
             +O((Z/D)L_0^{-1000H}).                                  \tag{3}
\]
Indeed all q when present have size comparable with \(Z/D=Z^{1-o(1)}\). Use adjacent even/odd Bonferroni orders at \(J=\lceil\ell_0^3\rceil+O(1)\) at primes of \(\mathcal P\) outside \(2dQf\), first keeping the entire restriction \(q\bmod F'\in\mathcal C\) in the possible exceptional case (without it just use \(Q,r\)). All primes of Q are \(<w\). Primes dividing d or equal to 2 never exclude a prime q in this range. Each truncated term of modulus j and each allowed residue at \(F'\) prescribes one reduced progression modulo \(F'j\). These moduli are at most \(Q f w^J\): if there is no exceptional pair they are \(\le\exp(\ell_0^6)\); if there is one, they are \(\le\exp(2\ell_0^6)\). All q under consideration exceed these moduli.

Expand each progression in characters and apply gram (2), dropping higher prime powers with cost \(O((Z/D)^{1/2}L_0^2)\) per progression. By partial summation the prime density in the surviving class is
\[
   \frac{1-\chi_*(c)t^{\beta-1}}{\varphi(F'j)\log t},
\]
with the same convention if there is no exception. In particular a large f is **not** charged via a separate fixed-log saving for each residue: (2) there saves \(\exp(-\ell_0^{10})\), while even the number of all expanded progressions is \(\le\exp(3\ell_0^6)\). The additional factor \(1-\chi_*(dc+h)(dt+h)^{\beta-1}\) is bounded by 2 and has bounded variation. The main-term gap from truncation is \(O((Z/D)L_0^{-2000H})\) even after normalization: the remaining reciprocal mass is \(O(1+\log\ell_0)\), so use the factorial tail at J. The upper and lower comparison is legitimate since the model and both displayed density factors are nonnegative.

The unrestricted unit lifts of r at \(F'\) number \(\varphi(F')/\varphi(Q)\). The fraction surviving at primes \(p\mid f,\ p\nmid 2dQ\) is \(\prod(p-2)/(p-1)\), unaffected by lifting powers. The normalized remaining factors are \(p/(p-1)\) for \(p\mid 2dQ\) in \(\mathcal P\), and \(p(p-2)/(p-1)^2\) otherwise. The uniform average on the surviving residues is exactly \(\mathcal B(t)\). Completing this product outside \(\mathcal P\) costs relatively \(O((1+L_0)/w)\), by the reciprocal-square tail and the prime factors of d. This proves (3).

## 4. A lower scale for the bias and simultaneous estimates

Always \(0\le\mathcal B(t)\le4\). We show that in the range of (1) the lower bound \(\mathcal B(t)\ge R^{-24}\) holds eventually outside an additional \(o(D/R^2)\) d, uniformly over the entire q test list.

* If \(f\le R^{20}\), the real-zero lower bound \(1-\beta\gg f^{-1/2}(\log(2f))^{-2}\) recalled with [Landau–Page, Lemma 7.1, p.32](https://arxiv.org/pdf/1412.5029#page=32) suffices. Each density factor at an argument \(\ge e\) is at least \((1-\beta)/2\), proving the assertion.
* Otherwise delete the d with \((f,d)>f^{1/3}\). The count up to \(2D\) is at most \(2D\tau(f)f^{-1/3}=O(DR^{-5})\), by summing over divisors of f large enough; there is no floor cost for counting multiples from 1. At an odd prime \(p\mid f,\ p\nmid dQ\), the two local characters on \(c,dc+h\) are Legendre symbols. For uniform \(c\bmod p\) excluding \(0,-h/d\), their individual averages and the average of their product all have modulus \(1/(p-2)\). The first two follow by summing a character and removing one nonzero value; for the product use \(c\mapsto d+h/c\) bijective from nonzero residues onto all but d and note that the second excluded value contributes zero. The 2-part and all other factors cost at most one by CRT. Real primitivity gives f squarefree away from its 2-part of size at most 8. Consequently the product of these odd primes is \(\ge f/(8(f,d)Q)\ge f^{1-1/3-1/20}/8\). The three nonconstant terms in \(\mathcal B(t)\) are each bounded by \(f^{-1+1/3+1/20+o(1)}\) using \(\prod_{p\mid f,p>2}p/(p-2)=f^{o(1)}\). This proves the lower bound.

As in moving-cover §4, for every fixed \(s\in[Z,2Z]\) use (2) and (3) at \(s,2s,4s\) and telescope. The choice of the possible exceptional pair is independent of x. The endpoint change from \(dq+h>s\) to \(dq>s\) costs \(O(L_0)\) per d, and higher powers cost \(O(\sqrt Z L_0^2)\) over all d as the prime \(q>\sqrt{7Z}\) is uniquely recoverable from \(dq\). Thus the tail discrepancy
\[
 \sum_{\substack{s/d<q\le q_0,\ q\equiv r\bmod Q\\
                         q,\ dq+h\ \rm prime}}\log(dq+h)
   -\frac{\mathfrak S(dQ)}{\varphi(Q)}
             \int_{s/d}^{q_0}\mathcal B(t)\frac{dt}{\log t}
\]
has sum of absolute values \(\ll Z R^{-100(A+100)}\) on all accepted admissible d. With \(J'=A+40\), test a mesh of \(\lceil R^{J'}\rceil\) steps at threshold \((Z/D)R^{-J'}\) for all signs and \(O(R^2)\) q-progressions. Markov excludes at most
\(O(DR^{2J'+2-100(A+100)})=o(D/R^2)\) such d. Interpolate by monotonicity of both tails, since the density is nonnegative, bounded by \(O((1+\ell_0)/L_0)\) including the singular series, and each step costs \(O((Z/D)R^{-J'})\). Partial summation of the remaining log costs absolute \(O((Z/D)R^{-J'}/L_0)\) in the count. The right side of (1) without the error is at least a constant times \((Z/D)R^{-26}/L_0^2\) on the retained d by the preceding lower bound, sufficient for the claimed relative tolerance.

Take the union over the finite trials and add the uncovered fraction from §2. Let Z tend to infinity, then \(\epsilon\downarrow0\). The tolerances and mesh just used are independent of the number of trials. This proves (1).

**Interpretation.** A potential exceptional-zero term is a *local* correction after averaging on the small fixed or moving modulus, not a new method to force positive prime pairs in one prescribed row. Even if the local bias is tiny in almost every ordinary class, it need not be tiny under conditioning on a large common factor.
