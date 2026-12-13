# R14 | A saturation example for the specific progression and band information

**Logical scope.** This is a nonnegative comparison weight on ordinary integers. It is **not** the von Mangoldt function; it does not have prime support, an explicit formula from actual L-zeros, or the joint two-sided arithmetic constraints of the primes. In particular it is not an impossibility theorem for a zero-based approach. It shows that the fixed-residue distribution, the indicated heavy-band estimate at shift 2, and the resulting sharp one-sided block constant in [top-rough](top-rough.md) by themselves cannot force the missing margin. It also tests the algebra against a case with a known answer.

## 1. Construction

Use the same notation \(L=\log N,\ Z=\sqrt L,\ z=e^Z,\ F=Y/z^2,\ m=n+2,\ \Theta(m)=2-\sum_{p\mid m,\ z<p\le z^2}(2-\log p/Z)\). Put
\[
 w=\exp((\log L)^2),\qquad
 M_0(n)=1_{P^-(n)>w}\prod_{p\le w}(1-1/p)^{-1},\qquad
 M(n)=M_0(n)\big[1+1_{P^-(m)>z}\mu(m)\operatorname{sgn}\Theta(m)\big].
\]
Set \(\operatorname{sgn}0=0\). Both weights are \(O((\log L)^2)\), nonnegative, and supported on odd n for large N. Whenever \(m>z^2\) is prime, \(\Theta(m)=2,\ \mu(m)=-1\), so M vanishes. All \(m\le z^2\) cost \(N^{o(1)}\). Proper prime powers cost \(N^{1/2+o(1)}\). Hence
\[
                      \sum_{n\le N} b(n)M(n)\Lambda(n+2)=o(N).     \tag{1}
\]

**The shifted-prime band test.** On any relevant dyad \(N/L^C\le x\le N\), fix any standard [Hughes v1 Theorem 12](https://arxiv.org/html/2612.15815v1#S1) parameters, especially \(\vartheta<1/2\), and a nonempty band selection J. In every term \(n=ut-2,\ u\in A_J\), m has a prime \(\le \exp((\log x)^\vartheta)<z\). Thus \(M(ut-2)=M_0(ut-2)\) **pointwise**. The second estimate with the input pair \(M,M_0\) at \(\nu=2\) has zero error for arbitrary allowed \(\xi\), and w lies in the intended range for large N. If the preprint theorem is accepted for the true primes, comparison to another admissible \(w'\) also follows for those same parameters by subtracting its two true estimates at w and \(w'\). No other shifts are claimed for the exact pointwise equality. Even against arbitrary one-bounded functions of m the full correction \(M-M_0\) costs \(O(N/Z)\) absolutely by the rough estimate below for \(M_0\).

## 2. Fixed-residue absolute distribution almost to N

Let
\[
              D_0=N\exp(-Z(\log L)^5).
\]
For \(N/L^D\le x\le N\) and any fixed A,D, both \(M_*=M_0,M\) satisfy
\[
 \sum_{d\le D_0,\ d\ {\rm odd}}
  \left|\sum_{\substack{n\le x\\n\equiv-2\bmod d}}M_*(n)-\frac{x}{\varphi(d)}\right|
                \ll_{A,D} NL^{-A}.                               \tag{2}
\]
Only this residue is asserted. In fact the per-d estimate below costs \(O_{A,D}(x/(d L^A))\) for any A, so the harmonic sum is harmless.

**Base model.** Set \(T=x/d\), so \(\log T\ge Z(\log L)^5-D\log L\). For \(M_0\) truncate the small-prime exclusion at \(k=\lfloor\log L\rfloor\) factors. Primes dividing d are automatically excluded by the class. The retained and next-level moduli \(e\le w^{k+1}=\exp(O((\log L)^3))\) cost that much in rounding; this is negligible compared with \(T L^{-A}\). The Bonferroni gap after normalization is also negligible by
\((\sum_{p\le w}1/p)^{k+1}/(k+1)!\) and \(\sum_{p\le w}1/p=O(\log\log L)\). The main term is
\[
  T\prod_{p\mid d,\ p\le w}(1-1/p)^{-1}
       = x/\varphi(d)+O_A(T L^{-A}),
\]
since omitted divisors have reciprocal prime sum \(O(L/w)\).

**Perturbation.** It vanishes unless \(P^-(d)>z\) and d is squarefree. In the remaining case \(m=dq\), and the signed factor including \(\mu\) is \(\mu(d)h_d(q)\), where
\[
 h_d(q)=\mu(q)1_{(q,d)=1}1_{P^-(q)>z}\operatorname{sgn}\Theta(dq).
\]
Although the sign function is **not multiplicative**, the exact convolution \(h_d=\mu*u_d\), \(u_d(r)=\sum_{t\mid r}h_d(t)\), has two useful properties:
\[
 |u_d(r)|\le 2^{\omega(r)},\qquad
 u_d(r)=0\text{ if any }p\mid r\text{ has }p>z^2,\ p\nmid d .
\]
The last follows by pairing squarefree t without p with pt; the sign is unaffected. Thus
\[
 \sum_{r\ge1}\frac{|u_d(r)|}{r^{1-1/(2Z)}}\ll L^{O(1)}.
\]
Indeed the Euler majorant up to \(z^2\) has log at most \(O(1+\sum_{p\le z^2}1/p)\); larger primes dividing d cost a bounded factor. The tail above \(T^{1/4}\) in the unshifted harmonic sum is
\[
 \ll L^{O(1)}e^{-\log T/(8 Z)}.
\]
This wins against even \(w^{k+1}\) copies and arbitrary log powers. This is why the fifth power in \(D_0\) is convenient.

For the factor \(M_0(dq-2)\) truncate at the same depth. Here \((d,e)=1\) since \(P^-(d)>z>w\). The variable q must be odd and any odd retained e imposes \(dq\equiv2\bmod e\). Bound the next Bonferroni level absolutely **before** convolution, using \(|h_d(q)|\le1\); as above the cost is \(O_A(T L^{-A})\). One may retain odd q in every sum because h already vanishes on even q. Write \(q=ru\). The range \(r>T^{1/4}\) is negligible even using \(O(T/r)\) choices of u per modulus and the tail above. For smaller r, if \((r,2e)>1\) no term occurs; otherwise u is in a reduced class modulo \(2e\) with a common upper endpoint \((x+2)/(dr)\). The harmless lower bound \(dq>2\) can be imposed first or removed at total cost \(N^{o(1)}\) here per d (in fact \(O(w^{k+1})\) before normalization and convolution). The [classical Möbius BV estimate used in R11 §4](../../round11/lead/paper-only-hughes-strips.md) at scale \(T/r\) gives arbitrary log savings after summing absolute values over e. Its logarithm is \(\gg\sqrt L\), so choosing twice the requisite log exponent or larger suffices. Multiplication by \(|u_d(r)|\) and summation cost only log powers in addition to the common scale T. This proves (2). The derivation does not insert an arbitrary sign into a theorem requiring multiplicative functions.

In particular the positive mark law and all errors in [top-rough §§2–3](top-rough.md) hold for both models, by (2) and partial summation. Initial intervals below \(N/L^D\) in these uses are negligible by taking D sufficiently large; equivalently the \(b\)-weighted progression errors have arbitrary log savings in sum using the divisor first moment.

## 3. A primitive-character functional, without a zero model

For a weight \(M_*\) above, write
\[
 U_f[M_*]=1_{f=1}K(1)-
  \sum_{\psi\bmod f}^{*}\bar\psi(-2)\sum_{n\le N} b(n)M_*(n)\psi(n).
\]
These are actual character sums on the model, **not** sums over actual or hypothetical critical zeros. For odd squarefree d one has
\[
 \sum_{f\mid d}U_f[M_*]=K(1)-\varphi(d)\sum_{n\equiv-2\bmod d} b(n)M_*(n)
                        +\mathcal E_d,\qquad
 \sum_{d\le Y,\ d\ {\rm odd\ squarefree}}|\mathcal E_d|/d\ll_A NL^{-A}.
\]
For a given n, let \(r=(d,n),\ e=d/r\). The summed character factor is \(\varphi(e)1_{e\mid m}\) by orthogonality, since primitive characters of conductors dividing d but not coprime to n vanish. This agrees with the d expression if \(r=1\); otherwise the d expression is zero. The weighted total difference is bounded by
\[
 \sum_{n\le N} b(n)M_*(n)\sum_{e\mid m}\frac{\varphi(e)}{e}
                         \sum_{r\mid n,\ r>1}\frac1r .
\]
As supported n have \(P^-(n)>w\), the last sum is \(O(L/w)\); the divisor first moment proves the assertion. This step avoids silently dropping imprimitive corrections for the model.

Consequently the same Euler functional in [top-rough (1)](top-rough.md) makes sense with \(M_*\) both in the arithmetic weights and in \(U_f[M_*]\). Write its terms as \(\mathcal C[M_*],\mathcal R[M_*]\). The same algebra gives
\[
 S\big[K(1)-\mathcal C[M_*]-\mathcal R[M_*]\big]
        =\sum_n b(n)M_*(n)\Lambda(n+2)+o(N).                       \tag{3}
\]
Moreover, for both models, with \(W_f\) of [R13c](../../round13/correlation/turan-low.md),
\[
 \sum_{f\le D_0,\ f\ {\rm odd\ squarefree}} |W_f U_f[M_*]|
                  \ll_A NL^{-A}.
\]
Indeed the grouped d bound in R13c §2 costs only \(O(L)\), and (2), after partial summation, has arbitrary log savings. Thus any non-negligible signed mass in the full primitive correction here lies above \(D_0\), well beyond all fixed powers \(N^\theta,\ \theta<1\), despite matching the indicated band test.

## 4. Exact saturation and the complement

By (3) of [top-rough](top-rough.md), the rough block for M equals
\[
 \frac ZS \sum_n b(n)M_0(n)1_{P^-(m)>z}
       \big[\mu(m)\Theta(m)+\mu(m)^2|\Theta(m)|\big]+o(N).
\]
The second term is \((c_*+o(1))N\) by the positive mark law applied to \(M_0\); square exceptions are negligible. The first term is \(o(N)\). For completeness, the latter cancellation follows from exactly the proof of (2) with \(d=1\), replacing \(h_1(q)\) by
\[
               \mu(q)1_{P^-(q)>z}\Theta(q).
\]
Its absolute value is \(O(L)\) and its convolution coefficient is bounded by \(O(L\,2^{\omega(r)})\) on the needed range \(r\le Y\), vanishing whenever r has a prime \(>z^2\). Use the moment bound truncated to \(r\le Y\), which suffices. The next Bonferroni gap pays an extra \(O(L)\) but arbitrary savings remain. This proves the asserted cancellation without ever assuming independence of parity and the marks.

Combining (1) and (3) now yields
\[
 \boxed{\displaystyle
    \mathcal C[M]/N=c_*+o(1),\qquad
    \mathcal R[M]/N=1-c_*+o(1).}
\]
In particular the block upper bound is sharp for these specified tests. The difference between the complement in this comparison and the threshold \(1-c_*\) is exactly zero in the limit. On rough squarefree m with \(\mu(m)\Theta(m)<0\), M actually vanishes, so the sign-opposition credit in [top-rough §4](top-rough.md) is zero here. A real-prime proof has to distinguish the actual weights from this case, for instance through information at other residues, a second independent arithmetic constraint on the weights, or nontrivial signed cancellation within the actual zero family. No such separation is proved by the construction.
