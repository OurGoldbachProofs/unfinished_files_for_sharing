## Decision card

- The two derivations are **not independent mechanisms**. The Lean assembly consumes two terminal upper bounds intended to encode the same half-level bilinear/sieve mechanism; it does not check that mechanism.
- The paper derivation’s Section 3.2 has a genuine normalization error:
  \[
  \|\alpha\|_2\|\beta\|_2\sqrt X\ll \frac{X}{\log X},
  \]
  not \(X/\log^2X\). Under the supplied BFI statement, this is nevertheless repairable because its logarithmic exponent \(A\) is arbitrary. One must invoke it with one extra logarithmic power and absorb the mesh count
  \[
  O\!\left(\frac{L^2}{\rho^2}\right),
  \qquad L=\log N,\quad \rho=L^{-C_0},
  \]
  not merely \(O(L^2)\).
- The small-\(p\) cutoff needs an explicit comparison with every local sieve level. Taking \(s_0=9/4\), \(B_0/s_0\ge20\), and
  \[
  Z=N^{2/9}L^{-10}
  \]
  is sufficient.
- The parent’s bound
  \[
  \frac{p-1}{p-2}\le \frac p{p-1}
  \]
  is false. A safe replacement is
  \[
  \frac{p-1}{p-2}\le \left(1-\frac1p\right)^{-2},
  \]
  giving \(C_N\ll(\log\log N)^2\), which is enough.
- The formal consumer argument is mathematically consistent with the two supplied declarations, but only for positive excess \(\delta>0\). Its endpoint split is exact, and its small-\(r\), square, and gcd cases are exhaustive.
- Neither the BFI transcription nor the Lean declarations were authenticated here. No Lean compilation or axiom check is claimed. The reported hosted CI is not a proof of the exact six-module closure.
- Conditional on the supplied analytic inputs, the corrected result remains
  \[
  B_b(N)\le \left(8\log(1/b)+o(1)\right)H_N
  \]
  for every fixed \(1/2<b<1\). The \(G(1.782)\) discussion is additionally conditional on Li’s quoted lower theorem and its normalization. It is not an unconditional record and says nothing about \(G(1)\).

---

# 1. Corrected conditional analytic \(K=8\) theorem

Assume the BFI convolution estimate exactly as transcribed in the task, including:

1. the dyadic power restrictions;
2. the auxiliary Siegel–Walfisz condition on the second sequence;
3. arbitrary logarithmic exponent \(A\);
4. the half-level range \(Q\le X^{1/2}/\log^B X\);
5. the stated sharp product cutoff.

Also assume the standard one-dimensional upper linear sieve, PNT, Mertens, and Siegel–Walfisz estimates.

Then, for every fixed \(1/2<b<1\),
\[
B_b(N)\le \left(8\log\frac1b+o(1)\right)
C_N\frac{N}{(\log N)^2}
\]
uniformly as even \(N\to\infty\), where
\[
C_N=C_2\prod_{\substack{\ell\mid N\\ \ell>2}}
\frac{\ell-1}{\ell-2},
\qquad
C_2=\prod_{\ell>2}\left(1-\frac1{(\ell-1)^2}\right).
\]

## 1.1 Parameters and cutoffs

Put
\[
L=\log N,\qquad \beta=\frac b{1+b}.
\]
Then
\[
\frac13<\beta<\frac12.
\]
The gap from \(1/3\) is positive for fixed \(b>1/2\); no uniformity as \(b\downarrow1/2\) is claimed.

Take
\[
s_0=\frac94,\qquad \rho=L^{-10},
\]
and discard products
\[
rq<\frac N{L^4}.
\]
Their number is at most \(N/L^4\), since the ordered prime factorization of a nonsquare semiprime is unique.

Choose the BFI exponent \(A=40\). Let \(B_{\rm BFI}(40)\) be the corresponding modulus exponent required by the quoted theorem, and take
\[
B_0\ge \max\{45,B_{\rm BFI}(40)\}.
\]
Thus
\[
\frac{B_0}{s_0}\ge20.
\]
For a local product scale \(X\), put
\[
D_X=\frac{X^{1/2}}{(\log X)^{B_0}},
\qquad
z_X=D_X^{1/s_0}
=X^{1/(2s_0)}(\log X)^{-B_0/s_0}.
\]
Since \(s_0=9/4\),
\[
z_X=X^{2/9}(\log X)^{-B_0/s_0}.
\]

Set
\[
Z=N^{2/9}L^{-10}.
\]
All retained local scales satisfy
\[
\frac N{L^4}\ll X\ll N.
\]
Hence \(\log X\ge L/2\) for large \(N\), while \(X^{2/9}\ll N^{2/9}\). Therefore
\[
z_X\ll N^{2/9}L^{-20}=o(Z).
\]
Thus \(Z\) dominates every \(z_X\), with room to spare. Cases \(p\le Z\) cost at most
\[
\pi(Z)\ll Z=o(N/L^2).
\]
For retained \(p>Z\), the product cutoff can be imposed as
\[
N-Z<rq<N-3.
\]
It is the difference of two sharp-cutoff convolutions.

## 1.2 Mesh count and the power restrictions

Partition the possible \(r\)- and \(q\)-ranges into relative intervals of ratio \(1+\rho\), refining at dyadic endpoints. Each factor range has logarithmic length \(O(L)\), hence
\[
O(L/\rho)
\]
intervals. The number of two-dimensional boxes is therefore
\[
\boxed{O\!\left(\frac{L^2}{\rho^2}\right)=O(L^{22}).}
\]
Boxes crossing \(r=q\) or \(r=q^b\) are treated separately. A product cutoff crossing a box does not create another family of boxes: count the sharp cutoff by a convolution at that cutoff, which is comparable to the box’s product scale whenever it intersects the box.

For an interior box, \(q^b<r<q\). If \(X\asymp rq\), then
\[
X<r^{1+1/b}\quad\Longrightarrow\quad r\gg X^\beta,
\]
and \(r<q\) gives \(q\gg X^\beta\). Also
\[
X=rq>q^{1+b}\quad\Longrightarrow\quad
q\ll X^{1/(1+b)}=X^{1-\beta},
\]
while \(r<q\) gives \(r\ll X^{1/2}<X^{1-\beta}\). Thus, up to fixed constants,
\[
r,q\in[X^\beta,X^{1-\beta}].
\]
This verifies the BFI power restriction with any fixed
\[
0<\varepsilon_B<\beta-\frac13<\beta.
\]

## 1.3 Norm correction and BFI summation

For a box contained in \([M,2M]\times[R,2R]\), let \(\alpha,\gamma\) be the prime indicators on its two intervals. Chebyshev gives
\[
\|\alpha\|_2^2\ll \frac M{\log M},
\qquad
\|\gamma\|_2^2\ll \frac R{\log R}.
\]
Because \(MR\asymp X\) and both logarithms are comparable to \(\log X\),
\[
\|\alpha\|_2\|\gamma\|_2\sqrt X
\ll \frac{X}{\log X}.
\]
This is the corrected count. Applying BFI with exponent \(A=40\) gives
\[
\sum_{d\le D_X}\max_{(a,d)=1}
|\Delta_{\alpha*\gamma}(d,a)|
\ll \frac{X}{L^{41}},
\]
not by pretending the norm contributes two logarithms, but by spending one additional power in the theorem’s arbitrary exponent.

There are \(O(L^{22})\) boxes, and at most two sharp-cutoff applications per box. Hence
\[
\sum_{\mathcal C}\sum_{d\le D_{\mathcal C}}
\max_{(a,d)=1}|\Delta_{\mathcal C}(d,a)|
\ll \frac N{L^{19}}.
\tag{1}
\]

For the auxiliary condition, impose it on the prime-indicator sequence \(\gamma\). For a progression and auxiliary \(e\), removing \((n,e)=1\) removes only prime divisors of \(e\), so the discrepancy is \(O(\omega(e))\). The unrestricted interval count is the difference of two classical Siegel–Walfisz estimates. Since
\[
\omega(e)\le\tau(e),
\]
the quoted \(\tau(e)^{O(1)}\) allowance absorbs the removal, including large \(e\). This verifies only the supplied formulation of (A2); it does not authenticate the transcription.

## 1.4 Sieve normalization

Let
\[
P_N(z)=\prod_{\substack{\ell<z\\ \ell\nmid N}}\ell.
\]
For every odd prime \(\ell\nmid N\), the congruence
\[
rq\equiv N\pmod\ell
\]
has one reduced solution for each nonzero residue of \(r\), giving
\[
g(\ell)=\frac1{\ell-1}.
\]
For \(\ell\mid N\), the congruence is impossible because \(rq\not\equiv0\pmod\ell\) once both factors exceed \(z\). Thus
\[
V_N(z)=\prod_{\substack{\ell<z\\\ell\nmid N}}
\left(1-\frac1{\ell-1}\right).
\]
Using
\[
1-\frac1{\ell-1}
=\left(1-\frac1\ell\right)
 \left(1-\frac1{(\ell-1)^2}\right),
\]
one obtains
\[
V_N(z)=\frac{2e^{-\gamma}C_N}{\log z}(1+o(1)).
\]
The factor \(2\) comes from omitting the prime \(2\).

The omitted \(N\)-dependent tail satisfies
\[
\log\prod_{\substack{\ell\mid N\\\ell\ge z}}
\frac{\ell-1}{\ell-2}
\le
\sum_{\substack{\ell\mid N\\\ell\ge z}}\frac1{\ell-2}
\le
\frac{\log N}{(z-2)\log z}=o(1)
\]
for all local \(z=z_X\). The absolute product tail is uniform.

The parent’s comparison with \(p/(p-1)\) is reversed. Instead,
\[
\frac{p-1}{p-2}\le\left(1-\frac1p\right)^{-2},
\]
and the standard divisor-product estimate gives
\[
C_N\ll(\log\log N)^2.
\tag{2}
\]

## 1.5 Applying the upper sieve

Every factor in an interior box is larger than \(z_X\), because
\[
r,q\gg X^\beta,\qquad \beta>\frac13>\frac29.
\]
Thus every convolution product is automatically coprime to each
\(d\mid P_N(z_X)\). Moreover, every prime divisor of \(d\) is coprime to \(N\), so
\[
(N,d)=1.
\]
The BFI maximum may therefore be specialized to the moving residue
\[
a=N.
\]

For a box, let \(A_{\mathcal C}\) be its prime-pair count in the annular product region. For squarefree \(d\mid P_N(z_X)\),
\[
\#\{(r,q)\in\mathcal C:rq\equiv N\pmod d\}
=\frac{A_{\mathcal C}}{\varphi(d)}
+\Delta_{\mathcal C}(d,N).
\]
The Rosser–Iwaniec upper weights satisfy
\[
|\lambda_d^+|\le1,\qquad d<D_X=z_X^{s_0},
\]
and
\[
\sum_d\lambda_d^+g(d)
\le V_N(z_X)\left(F(s_0)+o(1)\right),
\qquad
F(s_0)=\frac{2e^\gamma}{s_0}.
\]
Therefore
\[
S(\mathcal A_{\mathcal C},z_X)
\le
A_{\mathcal C}V_N(z_X)(F(s_0)+o(1))
+\sum_{d<D_X}|\Delta_{\mathcal C}(d,N)|.
\]
The total remainder is bounded by (1).

The main constant is
\[
\begin{aligned}
V_N(z_X)F(s_0)
&=\frac{2e^{-\gamma}C_N}{\log z_X}
  \frac{2e^\gamma}{s_0}(1+o(1))\\
&=\frac{4C_N}{s_0\log z_X}(1+o(1))
=\frac{4C_N}{\log D_X}(1+o(1)).
\end{aligned}
\]
Since \(X\ge N/L^4\),
\[
\log D_X=\frac12\log X-B_0\log\log X
=\left(\frac12+o(1)\right)L
\]
uniformly. Hence
\[
\boxed{V_N(z_X)F(s_0)=\frac{8C_N}{L}(1+o(1)).}
\]

## 1.6 Unsifted prime-pair count

For \(r\ge N^\beta\), the condition \(q<N/r\) implies
\[
q<N/r<r^{1/b},
\]
so \(q^b<r\) is automatic. Thus the main ordered region is
\[
N^\beta<r\le\sqrt N,\qquad r\le q<N/r.
\]
PNT and partial summation give
\[
\sum_{\substack{N^\beta<r\le\sqrt N\\r\ {\rm prime}}}
\pi(N/r)
=
(1+o(1))\frac NL
\int_\beta^{1/2}\frac{du}{u(1-u)}
+O\!\left(\frac N{L^2}\right).
\]
The integral is
\[
\int_\beta^{1/2}\frac{du}{u(1-u)}
=
\log\frac{1-\beta}{\beta}
=\log\frac1b.
\]
For \(r<N^\beta\), \(q<r^{1/b}\), and summing over prime \(r\) gives
\[
O_b\!\left(\frac{N^{1-\beta}}{L^2}\right)
=O_b\!\left(\frac N{L^2}\right).
\]
The boxes crossing \(r=q\) contribute
\[
O\!\left(\rho\frac N{L^2}+\frac{\sqrt N}{L}\right),
\]
and those crossing \(r=q^b\) contribute
\[
O_b\!\left(\rho\frac N{L^2}\right),
\]
by the short-interval form of Brun–Titchmarsh and partial summation. Both are \(o(N/L^2)\). There is no factor \(2\), because \(r\le q\) is already imposed.

Consequently,
\[
\sum_{\mathcal C}A_{\mathcal C}
\le
(1+o(1))\frac NL\log\frac1b
+O_b\!\left(\frac N{L^2}\right).
\]

Combining this with the sieve bound gives
\[
B_b(N)
\le
\left(8\log\frac1b+o(1)\right)C_N\frac N{L^2}.
\]
The discarded small products, small primes, diagonal, factor-\(2\) cases, and boundary boxes are all \(o(H_N)\). The convolution remainder is also \(o(H_N)\), using (2).

---

# 2. Conditional formal-consumer theorem

Assume the two supplied declarations `ChenG3SwitchedUpper` and `PandingEndpointBound` are available exactly as displayed. Then, for every fixed \(1/2<b<1\) and every \(\delta>0\), there is one threshold \(N_0\) such that every even \(N\ge N_0\) satisfies
\[
B_b(N)\le
\left(8\log\frac1b+\delta\right)\Theta(N).
\]

Set
\[
a=1+b,\qquad \beta=\frac b{1+b}.
\]
Choose \(\varepsilon>0\) first so that
\[
\varepsilon<
\min\left\{\frac1{10},\frac{\beta}{3},
\beta-\frac13\right\},
\]
and, with \(\tau=\beta-\varepsilon\),
\[
(8+9\varepsilon)\log\frac{1-\tau}{\tau}
<
8\log\frac1b+\frac{\delta}{4}.
\tag{3}
\]
This follows from continuity and
\[
\log\frac{1-\beta}{\beta}=\log\frac1b.
\]
The first source applies because \(1/3<\tau<1/2\). The endpoint source applies because
\[
\frac{a-1}{3a}=\frac{\beta}{3}.
\]
Set
\[
\eta=\frac{\delta}{8}.
\]

For a witnessing factorization \(N-p=rq\) with \(q^b<r\le q\):

1. If \(r<N^\tau\), then
   \[
   q<r^{1/b}<N^{\tau/b},
   \]
   so
   \[
   rq<N^{\tau(1+1/b)},\qquad
   \tau\left(1+\frac1b\right)
   =1-\varepsilon\left(1+\frac1b\right)<1.
   \]
   Thus the number of possible \(p\) is at most \(N^\kappa+O(1)\) for some fixed \(\kappa<1\).

2. If \(r=q\), then \(q^2<N\), giving at most \(\sqrt N+O(1)\) values.

3. If \(\gcd(rq,N)>1\), a prime divisor of the gcd divides both \(rq\) and \(p=N-rq\). Since \(p\) is prime, \(p\mid N\). Thus there are at most
   \[
   \omega(N)\le\frac{\log N}{\log2}
   \]
   such \(p\).

4. Otherwise \(r<q\), \(N^\tau\le r\), and \((rq,N)=1\). The exact split
   \[
   p<(1-\varepsilon)N
   \quad\text{or}\quad
   (1-\varepsilon)N\le p
   \]
   places \(p\) in exactly one of the two source sets.

The source bounds therefore give
\[
|U_C|+|U_P|
\le
\left((8+9\varepsilon)
\log\frac{1-\tau}{\tau}+2\eta\right)\Theta(N).
\]
Also
\[
\Theta(N)\ge C_2\frac N{(\log N)^2},
\qquad C_2>0,
\]
because every finite \(N\)-factor is \(>1\). Hence
\[
N^\kappa+\sqrt N+\log N=o(\Theta(N))
\]
uniformly, including primorial-like \(N\). Choose the elementary threshold so these terms are at most \(\delta\Theta(N)/4\).

Finally, take the maximum of:

- the threshold from `ChenG3SwitchedUpper`;
- the threshold from `PandingEndpointBound`;
- the elementary-error threshold;
- \(3\).

This is one all-even threshold. Equations (3), \(2\eta=\delta/4\), and the elementary estimate give the claimed positive-excess bound.

No mismatch was found in the strict/weak inequalities:
\[
q^b<r,\quad r\le q,\quad r<q\text{ in the sources},
\]
and the endpoint inequalities are exactly complementary. This is a paper proof conditional on the supplied declaration types, not a kernel check.

---

# 3. Conditional \(G(1.782)\) arithmetic

Take
\[
b=\frac{391}{500},\qquad 1+b=\frac{891}{500}=1.782.
\]
The bad condition is
\[
q^{391/500}<r,
\]
whose complement is
\[
r^{500}\le q^{391}.
\]

For a rational logarithm certificate, set
\[
x=\frac{500-391}{500+391}=\frac{109}{891}.
\]
Then
\[
\log\frac{500}{391}
=2\operatorname{arctanh}x
=2\sum_{k\ge0}\frac{x^{2k+1}}{2k+1}.
\]
Since \(2k+1\ge3\) for \(k\ge1\),
\[
\log\frac{500}{391}
\le
2x+\frac{2x^3}{3(1-x^2)}
=
\frac{257009029}{1045143000}
<
\frac{9859}{40000}.
\]
Therefore
\[
8\log\frac{500}{391}
<
8\frac{9859}{40000}
=1.9718.
\]
Choosing the formal excess
\[
\delta=\frac1{1000}
\]
gives
\[
8\log\frac{500}{391}+\delta<1.9728.
\]

Thus, conditional on Li’s quoted theorem
\[
D_{12}(N)\ge1.9728\,\Theta(N)
\]
in exactly the same distinct-first-prime, no-factor-two normalization, the residual is eventually positive. Prime remainders correspond to \(r=1\) and should not be subtracted from the bad semiprime class. A possible unit-remainder convention changes the count by at most one, which is harmless because \(\Theta(N)\to\infty\).

A reproducer, not claimed executed, is:

```python
from fractions import Fraction

x = Fraction(109, 891)
U = 2*x + 2*x**3 / (3*(1-x*x))
assert U == Fraction(257009029, 1045143000)
assert U < Fraction(9859, 40000)
assert 8*U + Fraction(1, 1000) < Fraction(1233, 625)
print(U)
print(Fraction(1233, 625) - 8*U - Fraction(1, 1000))
```

If the \(1.9728\) lower premise were replaced by the quoted old Chen constant \(0.899\), the upper argument would be unchanged. One would need
\[
8\log(1/b)<0.899
\iff
b>e^{-899/8000}\approx0.893709\ldots,
\]
so the corresponding rounded candidate would be \(G(1.8938)\), again only if that lower constant has the same normalization.

---

# 4. Dependency and authentication table

| Claim | Status | Dependencies / unresolved item |
|---|---|---|
| Norm is \(X/\log X\), not \(X/\log^2X\) | Exact consequence of Chebyshev bounds | No source authentication needed |
| Mesh count \(O(L^2/\rho^2)\) | Exact elementary count | Dyadic refinement included |
| Factor \(8\) | Exact conditional calculation | Odd-prime Mertens factor \(2\), sieve \(F(s)\), and \(\log D\sim L/2\) |
| Analytic \(K=8\) upper | Conditional theorem | Supplied BFI theorem, SW, PNT, Mertens, upper linear sieve |
| Formal positive-excess consumer | Conditional on two supplied Lean declaration types | No analytic replay; no local compilation |
| \(G(1.782)\) candidate | Conditional | One of the upper results plus Li’s quoted lower theorem and matching normalization |
| \(G(1.8938)\) replacement | Conditional | Same upper result plus quoted \(0.899\) lower constant |
| Strong \(G(1)\) | Not obtained | Remains outside the accepted scope |

No PDF, DOI record, repository commit, source hash, or Lean proof term was independently inspected here. The supplied hashes and hosted CI report are not authentication. The relevant kernel checks remain `#print axioms` on both declarations and on the assembled theorem. No theorem in this audit should be described as Lean-verified, and no new unconditional exponent or record is claimed.
