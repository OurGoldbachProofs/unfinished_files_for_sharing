# R56 · The entire small- and large-factor records of a shifted prime, with parity

**Status.** Local paper deduction. The deep input is the second estimate of [Hughes v1, Theorems 12 and 36](https://arxiv.org/html/2612.15815v1#S10) **as printed**, not an extension to arbitrary tensor coefficients. The argument also uses the weak Liouville mean bound proved in [R55 §2](../../round55/lead/rough-parity.md) and ordinary elementary sieve bounds. We neither certify the upstream result nor claim priority.

## 1. Statement

Fix a nonzero integer h, exponents \(0<\alpha<\theta<1/2\) and fixed \(\beta,\tau\ge0\). Write
\[
 L=\log X,\quad \ell=\log L,\quad U=\exp(L^\alpha),\quad Z=\exp(L^\theta),
 \quad X L^{-\beta}\le H\le X.
\]
Let p be uniform among the primes in \((X,X+H]\) in **any** reduced class \(a\bmod m,\ 1\le m\le L^\tau\). For positive n put
\[
 B(n)=\prod_{l\le U}l^{v_l(n)},\qquad
 T(n)=\prod_{l>Z}l^{v_l(n)},\qquad
 \lambda(n)=(-1)^{\Omega(n)}
\]
where l runs over primes. These are the complete records, including the identities and multiplicities of the primes, not just sizes on a logarithmic scale.

Make three independent draws:

* a positive integer \(B_*=\prod_{l\le U}l^{V_l}\) with independent exponents specified below;
* a uniform **ordinary integer** N in \((X-h,X+H-h]\), using only \(T(N)\);
* an unbiased sign E.

For \(l\nmid m\), take \(V_l=0\) when \(l\mid h\). Otherwise take
\[
 \Pr(V_l=0)=1-\frac1{l-1},\qquad
 \Pr(V_l=j)=l^{-j}\quad(j\ge1).
\]
For \(l^e\Vert m\), let \(i=\min(e,v_l(a-h))\), with the usual infinite valuation of zero. If \(i<e\), take \(V_l=i\). If \(i=e\), take \(V_l=e+G_l\) with \(\Pr(G_l=j)=(1-1/l)l^{-j}\) for \(j\ge0\).

Then for every fixed \(\varepsilon>0\), uniformly in the displayed ranges,
\[
 d_{\rm TV}\bigl(\mathcal L(B(p-h),T(p-h),\lambda(p-h)),\
                 \mathcal L(B_*,T(N),E)\bigr)
       \ll L^{\alpha-\theta+\varepsilon}.                           \tag{1}
\]
Here total variation is the supremum over **all** events, which can change with X. In particular the best predictor of the parity from both exterior records has success probability at most \(1/2+O(L^{\alpha-\theta+\varepsilon})\). Equivalently the sign of the middle factors alone may replace the full sign: multiply both signs by the known \(\lambda(BT)\).

The large primes in \(T(N)\) are not modeled by independent draws. Their product is still constrained by N. The claim removes dependence between the two exterior records and the sign; it does not make the large factors mutually independent. It does not evaluate the individual event \(p-h\) prime, of expected probability about \(1/L\), below our error scale.

## 2. Testing an arbitrary function of both records

Write \(\mathcal J=(X-h,X+H-h]\), \(G(v)=v/\varphi(v)\), and \(w=L^{B_2}\) with fixed sufficiently large \(B_2\). For \(j=0,1\) and **any** complex function F of modulus at most one on pairs of positive integers, we have
\[
 \sum_{\substack{n\in\mathcal J\\ n\equiv a-h\ (m)}}
 F(B(n),T(n))\lambda(n)^j
     [\,1_{\mathbb P}(n+h)\log(n+h)-\Lambda_w(n+h)\,]
 \ll \frac H{\varphi(m)}L^{\alpha-\theta+o(1)} .                    \tag{2}
\]
Here \(\Lambda_w(v)=1_{P^-(v)>w}\prod_{l\le w}G(l)\).

Use the four starts and first successful color in [R54 reverse-moment §1](../../round54/correlation/reverse-moment.md). Choose the exponent in Hughes strictly between \(\theta\) and \(1/2\), then a legal fixed \(\kappa\), band parameter 2 and precision \(4P,\ P=200(1+\beta+\tau)\). Choose \(B_2\) larger than its model threshold and \(P+\tau+10\). The four starts are \(2^i C\ell,\ 0\le i<4\), with C a sufficiently large constant; concatenate the resulting bands, keeping **only complete bands between U and Z**. They cover from a starting logarithm between \(\log U\) and \(2\log U\) to a last endpoint of logarithm at least \((\log Z)/2\). This works even when \(\alpha>\kappa\): discard early indices, do not start the sequences at U. The weight W of that proof on n distinguishes the first color having K occupied retained bands, with K from Hughes. It is in \([0,1]\).

With W inserted the error in (2) is \(O(XL^{-P/2})\). Indeed if \(n=c v\) with the K tagged prime factors in c, both B and T are **unchanged** on deleting c. Thus F, however correlated between its two arguments, is just a bounded coefficient on v. The factor \(\lambda(c)^j\) is a product of individual prime coefficients. Earlier failed-color and skipped-index tests and the reciprocal multiplicity correction also depend only on v for each tag selection. The congruence splits using \(c\bmod m\), a unit, at cost at most m by characters. Cut the product \(cv\in\mathcal J\) on the original output dyad \(X<n+h\le2X\) by Perron at half-integers, as in [R53 §2](../../round53/lead/reverse.md), at cost \(O(L)\). The \(O_K((1+\ell)^K)\) choices cost \(L^{o(1)}\). In this application no divisor truncation is needed. Proper powers cost \(O(\sqrt X L^2)\).

If \(W(n)<1\), either a retained prime divides n twice, or at most \(4(K-1)\) retained bands are occupied. Squares cost \(O(L(H/(mU)+Z))\) even including the weights. For any allowed set of occupied indices, forbid the other bands' primes in n, contributing a survival factor
\[
             \ll_K \frac{\log U}{\log Z}.
\]
The number of index sets is \(L^{o(1)}\). For the true-prime bound, in the progression n also forbid roots of \(n+h\) up to a sufficiently small fixed power of X. At retained primes there are two distinct roots when both tests are made, since the primes exceed \(|h|\) and m. Their joint survival probability is no greater than the product. Elsewhere use the ordinary one-root sieve, with no root at primes of m. The dimension-at-most-two elementary bound [R53 (4)](../../round53/lead/reverse.md) gives, before the log weight,
\[
         \ll_K \frac{H}{m}\frac{G(m)}{L}\frac{\log U}{\log Z}.
\]
Only a fixed upper-bound sieve constant is needed. The model needs only the missing-band test and \(\Lambda_w\ll\ell\). This proves (2).

## 3. Cutting off very large smooth parts

Choose a sufficiently large constant C depending on the fixed exponents and put
\[
       A_1=U^{C\ell},\qquad A_2=Z^{C\ell},\qquad
       \pi_b=\Pr(B_*=b).
\]
We may restrict the model side of (2) to \(B(n)\le A_1,\ T(n)>X/(2A_2)\), and make the corresponding restrictions on the independent comparison. The discarded mass in each, after normalization, is \(O(L^{-5})\). Indeed, for \(y=U,Z\) and \(\delta_y=1/\log y\), the sum over y-smooth \(b>y^{C\ell}\) of \(1/b\) is
\[
 \le e^{-C\ell}\prod_{l\le y}(1-l^{-1+\delta_y})^{-1}
       \ll e^{-C\ell}\log y .
\]
For the last estimate compare at exponent 1 using
\(\sum_{l\le y}(\log l)/l\ll\log y\).
Counting all multiples up to \(3X\) is enough even after paying \(O(\ell\varphi(m)X/H)\) in the relative error. If \(T(n)\le X/(2A_2)\), the Z-smooth part of n exceeds \(A_2\) for large X. Also \(\pi_b\le m/b\) from the local rules, which proves the corresponding assertion for \(B_*\).

For each retained t with \(P^-(t)>Z\), count the remaining Z-smooth cofactor by the exact identity
\[
       1_{P^+(d)\le Z}=\sum_{\substack{r\mid d\\P^-(r)>Z}}\mu(r).
\]
Use \(P^-(1)=\infty,\ P^+(1)=1\). For the model in (2) set \(n=btrv\), \(P^+(b)\le U,\ P^-(v)>U\), imposing the identity on \(rv\). For the independent comparison set \(N=trv'\), imposing the identity on \(rv'\) **without** sifting \(v'\) by U. In either case \(r\le6A_2\); even without the sign,
\[
      \sum_{\substack{r\le 6A_2\\P^-(r)>Z}}\frac1r
       \le\prod_{Z<l\le6A_2}(1-1/l)^{-1}\ll_C 1+\ell.                 \tag{3}
\]
A repeated prime between t and r is allowed. We only used the identity inside the residual cofactor. In particular this sum does not have an exponential-in-the-number-of-factors loss.

## 4. The tiny residuals

Fix \(0<\eta<\min(\varepsilon/3,\theta-\alpha)\), and put
\[
        V_0=\exp(L^{\alpha+\eta}),\qquad V_1=A_1 V_0.
\]
Discard terms in both expansions with \(X/(tr)\le V_1\). On the model side write \(d=bv\le3V_1\). For fixed d there is **at most one** such split with b U-smooth and v U-rough. For each r the admissible t form a subset of the Z-rough numbers in an interval of length \(H/(rd)\). Put \(g=(a-h,m),\ m'=m/g\). As \((tr,m)=1\), necessarily \((d,m)=g\), and t is restricted to one reduced class modulo \(m'\). By R53 (4) the number of t is
\[
               \ll\frac{H}{r d\varphi(m')\log Z},
\]
since even after division by \(m'\) the interval has length \(X^{1-o(1)}\). Bound the model by \(O(\ell)\), use (3), and sum over multiples of g. This costs
\[
 \ll\frac{\ell(1+\ell)H}{g\varphi(m')\log Z}\log(3V_1)
 \ll\frac H{\varphi(m)}L^{\alpha+\eta-\theta+o(1)}                  \tag{4}
\]
since \(\varphi(m)\le g\varphi(m')\). The independent comparison needs the same bound without m or the model factor, summing \(\pi_b\) by 1. In normalized units its loss is also \(O(L^{\alpha+\eta-\theta+o(1)})\). In particular we need no assertion about primes on a specified tiny residual.

## 5. The central terms and their local constants

Now \(X/(tr)>V_1,\ b\le A_1\), so the v interval has endpoints comparable to \(D=X/(btr)\ge V_0\) and length \(H/(btr)\). For each b,t,r the unsigned model sum on v, including \(P^-(v)>U\) and the class of \(btrv\), is, with \(\pi_b'\) defined below,
\[
     \frac{H}{tr\,\varphi(m)}\,\pi_b'
                 +O_N\left(\frac{H}{btr}L^{-N}\right),              \tag{5}
\]
for any required fixed N. The corresponding sum with \(\lambda(v)\) is just the error. We justify the local calculation and uniformity.

The class is impossible unless \((b,m)=g\), as v is a unit at every prime of m. Otherwise v lies in one reduced class modulo \(m'\). For \(l^e\Vert m\) and \(j_b=v_l(b)\), if \(i=v_l(g)<e\), then \(j_b=i\) and v is fixed in one class modulo \(l^{e-i}\); \(btrv+h\) is a unit there. The factor including \(l^{-j_b}\) from \(1/b\) is \(l^{-e}G(l)=1/\varphi(l^e)\). For \(i=e\) we need \(j_b\ge e\), with v a unit. Its factor is \(l^{-j_b}\), equal to \(\Pr(V_l=j_b)/\varphi(l^e)\). These computations include the normalizer from \(\Lambda_w\), since \(m<w\).

At \(l\le w,\ l\nmid m\), demand v a unit, and that \(btrv+h\) is nonzero. If \(l\mid h\), this gives zero mass for \(j_b>0\) and factor 1 for \(j_b=0\). If \(l\nmid h\), a positive \(j_b\) gives \(l^{-j_b}\) while the zero exponent gives \(1-1/(l-1)\). This includes 2. At \(w<l\le U\) the actual model instead gives \((1-1/l)l^{-j_b}\), an ordinary geometric distribution. Denote the resulting product probability by \(\pi_b'\). Thus **first** use (5) with \(\pi_b'\); the total variation cost of returning to \(\pi_b\) is \(O(\sum_{l>w}l^{-2})=O(1/w)\), since \(l>|h|,m\). Summed absolutely on the central terms the normalized price is \(O(L(1+\ell)/w)\) by (3) and \(\sum_{t\le3X}1/t\ll L\); take \(B_2\) as large as needed. This is an aggregate replacement, not a relative estimate for every b.

For the error estimate in (5) with \(\pi_b'\), perform the two adjacent Bonferroni truncations at \(C_N\ell+O(1)\) in v as in [R55 §3](../../round55/lead/rough-parity.md), with \(C_N\) sufficiently large depending also on the fixed parameters. Each local condition is at most two roots: v zero or the one nonzero root of \(btrv+h\) if present, with the fixed primes of m already handled. An impossible constant makes the count zero. All product moduli are
\[
       \le m U^{C_N\ell+3}=D^{o(1)}
\]
uniformly since \(\log D\ge L^{\alpha+\eta}\). The factorial remainder and floor estimates from that argument give the unsigned assertion. For the signed version split each term into zero and nonzero roots. After extracting the product of zero-root primes from v, apply R55 (3) to the distinct moduli formed from \(m'\) and the nonzero-root part. For a prime of m not in \(m'\) the only remaining condition is v nonzero; it enters the zero-root part and is coprime to \(m'\). No divisor of \(m'\) is inserted by either part. The arbitrary power of \(\log D\) in (3) absorbs every fixed power of L, including the costs of interval width and \(\sum_{f\le U^{C_N\ell+3}}1/f\). This proves the stated errors with \(\pi_b'\).

In the independent comparison each central \(v'\) count is \(H/(tr)+O(1)\). The summed floor errors after normalizing by H are \(O(L^{1+\beta}/V_1)\) by \(tr<X/V_1\). In the model, summing the errors in (5) costs at most \(O_N(\varphi(m)L^{-N+3})\) in normalized units, using (3) and the harmonic sums in b,t. Consequently the unsigned main terms after the aggregate correction match exactly, and the signed model has zero main term. In the signed calculation the external factors \(\lambda(btr)\) have modulus one, so no cancellation from them was assumed.

## 6. Conclusion

Together (2)–(5) give, uniformly in \(|F|\le1\),
\[
 \frac{\varphi(m)}{H}\sum_{\substack{X<p\le X+H\\p\equiv a\ (m)}}
  F(B(p-h),T(p-h))\lambda(p-h)^j\log p
   =1_{j=0}\mathbb E F(B_*,T(N))+O(L^{\alpha-\theta+\varepsilon}).
\]
The harmless change between the integer interval's cardinality and H has relative cost \(O(1/H)\). Apply the formula also to \(F=1,j=0\), and use \(\log p=L+O(1)\). This yields the ordinary uniform-prime version, without a loss from the size of the joint state space. Every indicator of a triple is the sum of a bounded function of the first two records and the sign times another such function. This proves (1).

**Context.** The small-prime marginal is related to [Ford's work on valuations of shifted primes](https://arxiv.org/abs/2408.03803); the ordered log sizes of large factors for \(h=1\) are the subject of [the OpenAI preprint on the Poisson–Dirichlet law](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-Poisson-Dirichlet-Law-for-Prime-Predecessors-September-24-2026/build/sections/01-introduction.tex). Our comparison target for the large part is a finite-X integer law, and (1) is about jointly observing it and the small part and sign. These comparisons are not assertions about priority.
