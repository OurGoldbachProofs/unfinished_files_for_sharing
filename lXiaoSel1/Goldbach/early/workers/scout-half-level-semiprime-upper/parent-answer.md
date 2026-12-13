## Decision card

**Complete upper-bound proof at \(K=8\), conditional only on the stated BFI convolution theorem.** No beyond-half distribution, no positive majorant, and no lower construction is used.

More precisely, for every fixed \(1/2<b<1\),
\[
B_b(N)\le \bigl(8\log(1/b)+o(1)\bigr)H_N
\]
uniformly over even \(N\to\infty\), where
\[
H_N=C_N\frac{N}{(\log N)^2}.
\]
The \(o(1)\) can be made uniform in even \(N\). The factor \(8\) comes from
\[
2\quad\text{in the odd-prime Mertens product}
\]
and
\[
4/\log D\sim 8/\log N
\]
from the half-level linear sieve. There is no additional factor from ordering \(r\le q\).

The proof below uses the convolution theorem only through its maximum over reduced residue classes. In particular, the moving residue is \(a=N\), and every sieve modulus is coprime to \(N\).

---

# 1. Sieve normalization and the singular product

Put
\[
P_N(z)=\prod_{\substack{\ell<z\\ \ell\nmid N}}\ell ,
\]
where the product is over primes. Since \(N\) is even, \(2\nmid P_N(z)\). After discarding the finitely many cases in which \(r=2\) or \(q=2\), both factors are odd.

For an odd prime \(\ell\nmid N\), the condition
\[
\ell\mid N-rq
\]
is
\[
rq\equiv N\pmod\ell.
\]
The factor primes will be larger than \(z\), so both are nonzero modulo \(\ell\). The convolution theorem therefore gives density
\[
g(\ell)=\frac1{\ell-1}.
\]
For \(\ell\mid N\), one has
\[
N-rq\equiv-rq\not\equiv0\pmod\ell,
\]
so no local sieve factor is needed. Thus
\[
V_N(z)
 =\prod_{\substack{\ell<z\\ \ell\nmid N}}
 \left(1-\frac1{\ell-1}\right).
\]

For odd \(\ell\),
\[
1-\frac1{\ell-1}
 =\frac{\ell-2}{\ell-1}
 =\left(1-\frac1\ell\right)
  \left(1-\frac1{(\ell-1)^2}\right).
\]
Hence
\[
\begin{aligned}
V_N(z)
={}&
\prod_{3\le \ell<z}\left(1-\frac1\ell\right)
\prod_{3\le \ell<z}\left(1-\frac1{(\ell-1)^2}\right)\\
&\times
\prod_{\substack{\ell\mid N\\3\le \ell<z}}
\frac{\ell-1}{\ell-2}.
\end{aligned}
\]
Mertens gives
\[
\prod_{3\le \ell<z}\left(1-\frac1\ell\right)
=\frac{2e^{-\gamma}+o(1)}{\log z}.
\]
The factor \(2\) is obtained by removing the \(2\)-factor from the usual Mertens product.

The omitted part of the finite \(N\)-factor is uniformly negligible. Indeed,
\[
\log
\prod_{\substack{\ell\mid N\\ \ell\ge z}}
\frac{\ell-1}{\ell-2}
\le
\sum_{\substack{\ell\mid N\\ \ell\ge z}}\frac1{\ell-2}
\le
\frac{\omega_{\ge z}(N)}{z-2}
\le
\frac{\log N}{(z-2)\log z}.
\]
All the \(z\) used below satisfy \(z\ge N^{c-o(1)}\), so this is \(o(1)\), uniformly in \(N\). The tail of the absolutely convergent product
\[
\prod_{\ell>2}\left(1-\frac1{(\ell-1)^2}\right)
\]
is also uniform. Therefore
\[
\boxed{
V_N(z)=\frac{2e^{-\gamma}C_N}{\log z}(1+o(1))
}
\]
uniformly in even \(N\).

We will also use the elementary uniform bound
\[
C_N\ll \log\log N.
\]
Indeed, apart from a convergent product, the factors \((p-1)/(p-2)\) are bounded by \(p/(p-1)\), and the product over prime divisors of \(N\) is maximized by taking the smallest primes; their product is at most \(N\), so only primes up to \(O(\log N)\) can occur.

---

# 2. Truncations and factor boxes

Write
\[
L=\log N,\qquad \beta=\frac{b}{1+b}.
\]
Since \(b>1/2\),
\[
\frac13<\beta<\frac12.
\]

## 2.1 Small products and small prime values

Choose a fixed \(K>2\). If
\[
rq<\frac{N}{L^K},
\]
then \(m=rq\) is a semiprime. Its ordered factorization with \(r\le q\) is unique, and \(p=N-m\) is then determined. Thus there are at most \(N/L^K=o(N/L^2)\) such triples. They may be discarded.

We will similarly discard all cases
\[
p=N-rq<Z,
\qquad
Z=N^{1/(2s_0)}L^{-10},
\]
where \(s_0\) is a fixed number in \((2,3)\), say \(s_0=9/4\). Since \(p\) determines \(N-p=rq\), and the prime factorization of \(rq\) is unique, the number of such triples is at most
\[
\pi(Z)\ll Z=o(N/L^2).
\]

The cases \(r=q\) contribute at most \(\pi(\sqrt N)\), and the cases involving the factor \(2\) contribute \(O(1)\).

## 2.2 Relative-mesh boxes

Choose
\[
\eta=L^{-C_0}
\]
with \(C_0\) fixed but sufficiently large. Partition the possible \(r\)- and \(q\)-ranges into multiplicative intervals of ratio \(1+\eta\). Refine at dyadic endpoints, so every interval is contained in some \([M,2M]\).

A box \(I\times J\) is retained only if the two inequalities
\[
q^b<r,\qquad r<q
\]
hold throughout the box. Boxes crossing either boundary will be treated separately below. This avoids counting both orderings of a product near \(r=q\).

For a retained box choose dyadic \(M,L_1\) such that
\[
I\subset[M,2M],\qquad J\subset[L_1,2L_1],
\]
and put
\[
X=ML_1.
\]
The product cutoff \(rq<N-3\) is handled as follows:

* if all products in the box exceed \(N-3\), discard the box;
* if all products are below \(N-3\), use the convolution theorem at a cutoff comparable to \(X\);
* if the cutoff intersects the box, use the theorem at the exact cutoff \(N-3\), which is then comparable to \(X\).

Thus no smooth product cutoff is needed.

## 2.3 The power cap

For a retained box, up to harmless factors \(e^{O(\eta)}\),
\[
q^b<r\le q.
\]
Since \(X\asymp rq\), these imply
\[
X\asymp rq<r^{1+1/b},
\]
and hence
\[
r\gg X^\beta.
\]
Also \(r\le q\) gives
\[
r\ll X^{1/2}.
\]
Similarly, \(r>q^b\) gives
\[
X=rq\gg q^{b+1},
\]
so
\[
q\ll X^{1/(b+1)}=X^{1-\beta},
\]
while \(q\ge r\) gives
\[
q\gg X^\beta.
\]
Consequently
\[
M,L_1\in[X^\beta,X^{1-\beta}]
\]
up to fixed constants. Since \(\beta>1/3\), this verifies condition (A1) with any fixed
\[
0<\varepsilon<\beta.
\]

This is the point at which \(b>1/2\) supplies the necessary margin.

---

# 3. Verification of the BFI convolution hypothesis

For a box define
\[
\alpha_m=
\begin{cases}
1,&m\in I,\ m\text{ prime},\\
0,&\text{otherwise},
\end{cases}
\qquad
\gamma_n=
\begin{cases}
1,&n\in J,\ n\text{ prime},\\
0,&\text{otherwise}.
\end{cases}
\]
The convolution count is taken with the exact product cutoff just described.

## 3.1 The auxiliary Siegel–Walfisz condition

The prime-interval sequence \(\gamma\) satisfies the required (A2).

For any auxiliary divisor \(e\), imposing \((n,e)=1\) removes only the prime divisors of \(e\). Thus
\[
\sum_{\substack{n\in J\\n\equiv a\pmod k\\(n,e)=1}}1_{\mathbb P}(n)
=
\sum_{\substack{n\in J\\n\equiv a\pmod k}}1_{\mathbb P}(n)
+O(\omega(e)).
\]
The unrestricted progression sum is the difference of two classical Siegel–Walfisz estimates at the endpoints of \(J\). The same is true for the corresponding coprime main term. Since
\[
\omega(e)\le \tau(e),
\]
the permitted \(\tau(e)^{O(1)}\) loss absorbs the direct removal. This also covers the case where \(e\) itself is large: no large-modulus prime theorem is being invoked, only removal of the primes dividing \(e\).

Thus the auxiliary condition is satisfied uniformly in the freely varying small moduli appearing in the theorem.

## 3.2 Norms

Chebyshev's bound gives
\[
\|\alpha\|_2^2\ll \frac{M}{\log M},
\qquad
\|\gamma\|_2^2\ll \frac{L_1}{\log L_1}.
\]
Since \(ML_1\asymp X\) and both logarithms are comparable to \(\log X\),
\[
\|\alpha\|_2\|\gamma\|_2\sqrt X
\ll
\frac{X}{\log^2 X}.
\]
The stated BFI theorem therefore gives, for any prescribed \(K_1\),
\[
\sum_{d\le D_X}\max_{(a,d)=1}
|\Delta_{\alpha*\gamma}(X;d,a)|
\ll_{K_1}\frac{X}{L^{K_1}}
\]
for the retained range, after increasing the theorem's logarithmic exponent.

There are only
\[
O_b(L^{2C_0+2})
\]
factor boxes. Choosing the BFI logarithmic exponent larger than the mesh loss gives
\[
\boxed{
\sum_{\mathcal C}
\sum_{d\le D_{\mathcal C}}
\max_{(a,d)=1}
|\Delta_{\mathcal C}(d,a)|
\ll_{b,K} \frac{N}{L^K}
}
\]
for any fixed \(K\).

This includes all boxes, the exact product cutoff, and the endpoint boxes. No product annulus is being silently omitted.

---

# 4. The sieve level and the factor primes

Fix \(s_0=9/4\). For each retained product scale \(X\), choose
\[
D_X=\frac{X^{1/2}}{(\log X)^{B_0}},
\]
with \(B_0\) large enough for the BFI theorem, and put
\[
z_X=D_X^{1/s_0}.
\]
Thus
\[
D_X=z_X^{s_0},\qquad 2<s_0<3.
\]
Also
\[
z_X=X^{1/(2s_0)}(\log X)^{-B_0/s_0}.
\]
Since
\[
\frac1{2s_0}<\frac14<\beta,
\]
the factor bounds above give
\[
r,q\gg X^\beta>z_X
\]
for all sufficiently large \(N\). Hence every raw factor prime is larger than every prime dividing a sieve modulus. No small-factor truncation is needed inside the convolution argument.

For a sieve modulus \(d\mid P_N(z_X)\), every convolution product is automatically coprime to \(d\). Therefore the BFI main term is exactly
\[
\frac{1}{\varphi(d)}
\#\{(r,q)\in\mathcal C: rq<N-3\}.
\]
There is no residual coprimality factor.

Moreover, because \(d\mid P_N(z_X)\), every prime divisor of \(d\) is coprime to \(N\), so
\[
(N,d)=1.
\]
Thus the BFI maximum can be specialized to the moving residue
\[
a=N.
\]
No fixed-residue theorem is being used.

---

# 5. Applying the classical upper linear sieve

For one retained box, let
\[
A_{\mathcal C}
=
\#\{(r,q)\in\mathcal C:r,q\text{ prime},\ rq<N-3\},
\]
and let
\[
\mathcal A_{\mathcal C}
=
\{N-rq:(r,q)\text{ counted by }A_{\mathcal C}\}.
\]
Set
\[
S(\mathcal A_{\mathcal C},z_X)
=
\#\{a\in\mathcal A_{\mathcal C}:(a,P_N(z_X))=1\}.
\]

For squarefree \(d\mid P_N(z_X)\),
\[
\#\{a\in\mathcal A_{\mathcal C}:d\mid a\}
=
\#\{(r,q)\in\mathcal C:rq\equiv N\pmod d\}.
\]
The convolution theorem gives
\[
\#\{(r,q)\in\mathcal C:rq\equiv N\pmod d\}
=
\frac{A_{\mathcal C}}{\varphi(d)}
+\Delta_{\mathcal C}(d,N).
\]

Take the standard one-dimensional Rosser–Iwaniec upper-bound weights
\(\lambda_d^+\). They satisfy
\[
d\mid P_N(z_X),\qquad d<D_X,\qquad |\lambda_d^+|\le1,
\]
and their fundamental-lemma estimate is
\[
\sum_{d\mid P_N(z_X)}
\lambda_d^+g(d)
\le
V_N(z_X)\bigl(F(s_0)+o(1)\bigr),
\]
with
\[
F(s_0)=\frac{2e^\gamma}{s_0}.
\]
No special coefficient tree or nonnegative majorant is involved.

Therefore
\[
S(\mathcal A_{\mathcal C},z_X)
\le
A_{\mathcal C}V_N(z_X)
\bigl(F(s_0)+o(1)\bigr)
+
\sum_{d<D_X}
|\lambda_d^+|\,|\Delta_{\mathcal C}(d,N)|.
\]
The second term is bounded by the convolution theorem, uniformly after summing over boxes.

Using the Mertens estimate,
\[
\begin{aligned}
V_N(z_X)F(s_0)
&=
\frac{2e^{-\gamma}C_N}{\log z_X}
\frac{2e^\gamma}{s_0}(1+o(1))\\
&=
\frac{4C_N}{s_0\log z_X}(1+o(1))\\
&=
\frac{4C_N}{\log D_X}(1+o(1)).
\end{aligned}
\]
Every retained product box has
\[
X\gg \frac{N}{L^K},
\]
so
\[
\log D_X
=
\frac12\log X+O(\log\log N)
=
\left(\frac12+o(1)\right)L
\]
uniformly. Hence
\[
\boxed{
V_N(z_X)F(s_0)
=
\frac{8C_N}{L}(1+o(1))
}
\]
uniformly over all retained boxes.

This verifies the factor \(8\) independently:
\[
2e^{-\gamma}\times \frac{2e^\gamma}{s_0}
\times \frac{s_0}{\log D_X}
=
\frac4{\log D_X}
\sim \frac8{\log N}.
\]

---

# 6. The unsifted prime-pair count

It remains to bound the sum of the \(A_{\mathcal C}\). The main region is governed by
\[
r\ge N^\beta.
\]
For such \(r\),
\[
\frac Nr\le r^{1/b},
\]
so the condition \(q^b<r\) is automatic once \(q<N/r\). Thus, apart from the negligible lower boundary \(q=r\),
\[
N^\beta<r\le \sqrt N,\qquad r\le q<\frac Nr.
\]
Ignoring the lower restriction only adds at most
\[
\sum_{r\le\sqrt N}\pi(r)\ll \frac{N}{L^2}.
\]
By the prime number theorem and partial summation,
\[
\begin{aligned}
\sum_{\substack{N^\beta<r\le\sqrt N\\r\ {\rm prime}}}
\pi(N/r)
&\le
(1+o(1))
\sum_{\substack{N^\beta<r\le\sqrt N\\r\ {\rm prime}}}
\frac{N}{r\log(N/r)}\\
&=
(1+o(1))
N\int_{N^\beta}^{\sqrt N}
\frac{dt}{t\log t\,\log(N/t)}\\
&=
(1+o(1))\frac{N}{L}
\int_\beta^{1/2}\frac{du}{u(1-u)}.
\end{aligned}
\]
The integral is
\[
\int_\beta^{1/2}\frac{du}{u(1-u)}
=
\left[\log\frac{u}{1-u}\right]_\beta^{1/2}
=
-\log\frac{\beta}{1-\beta}
=
\log\frac1b.
\]

For \(r<N^\beta\), the bad-factor condition gives
\[
q<r^{1/b}<\frac Nr.
\]
Thus this part contributes at most
\[
\sum_{\substack{r<N^\beta\\r\ {\rm prime}}}\pi(r^{1/b})
\ll
\int_2^{N^\beta}\frac{t^{1/b}}{(\log t)^2}\,dt
\ll_b
\frac{N}{L^2}.
\]

Therefore
\[
\#\{(r,q):q^b<r\le q,\ rq<N,\ r,q\text{ prime}\}
\le
(1+o(1))\frac{N}{L}\log\frac1b
+O_b\!\left(\frac{N}{L^2}\right).
\]

## Boundary boxes

The factor boxes crossing \(r=q\) lie in
\[
q=r e^{O(\eta)}.
\]
Brun–Titchmarsh gives, after summing over prime \(r\le\sqrt N\),
\[
O\!\left(\eta\frac{N}{L^2}+\frac{\sqrt N}{L}\right)
=o(N/L^2).
\]

The boxes crossing \(r=q^b\) lie in
\[
q=r^{1/b}e^{O(\eta)}.
\]
The product cutoff implies \(r\ll N^\beta\). Brun–Titchmarsh and partial summation give
\[
O\!\left(
\eta\sum_{r\le N^\beta,\ r\ {\rm prime}}
\frac{r^{1/b}}{\log r}
\right)
\ll_b
\eta\frac{N}{L^2}
=o(N/L^2).
\]
Thus neither boundary changes the positive constant.

There is no factor \(2\) here: the region is already ordered by \(r\le q\), and its logarithmic integral is exactly \(\log(1/b)\).

---

# 7. Summation and conclusion

Summing the sieve estimates over all retained boxes gives
\[
B_b(N)
\le
\frac{8C_N}{L}(1+o(1))
\sum_{\mathcal C}A_{\mathcal C}
+
O\!\left(\frac{N}{L^K}\right)
+O(Z)
+O\!\left(\frac{N}{L^K}\right),
\]
where the final terms are respectively:

* the summed convolution remainder;
* small prime values \(p<Z\);
* small products and boundary boxes.

Using the prime-pair estimate,
\[
\sum_{\mathcal C}A_{\mathcal C}
\le
(1+o(1))\frac{N}{L}\log\frac1b.
\]
Since \(C_N\ll\log\log N\), the convolution error can be made
\[
o\!\left(C_N\frac{N}{L^2}\right)
\]
by choosing the theorem's logarithmic exponent sufficiently large. Consequently
\[
B_b(N)
\le
\left(8\log\frac1b+o(1)\right)
C_N\frac{N}{L^2}.
\]
Therefore
\[
\boxed{
\limsup_{\substack{N\to\infty\\N\ {\rm even}}}
\frac{B_b(N)}{H_N}
\le
8\log\frac1b.
}
\]

No support restriction on \(p\) remains: small \(p\), products near \(N\), products below \(N/\log^K N\), the diagonal, both factor-boundary strips, and all factor boxes have been included or paid separately.

---

# 8. Consequences for \(G(1.782)\) and the old Chen constant

The upper-bound argument above is independent of any lower theorem.

Assuming the cited D12 result in the stated normalization,
\[
\frac{D_{12}(N)}{H_N}\ge1.9728
\]
for every sufficiently large even \(N\), take
\[
b=\frac{782}{1000}.
\]
Then
\[
8\log\frac1b
=
8\log\frac{1000}{782},
\]
and the numerical margin is
\[
1.9728-8\log\frac{1000}{782}
\approx 0.00559569>0.
\]
Thus the D12 lower count cannot be entirely contained in the bad region \(q^b<r\le q\). This gives the proposed
\[
G\!\left(1+\frac{782}{1000}\right)=G(1.782),
\]
subject only to the conventions in the cited lower theorem. This is not a claim of a record.

## Replacing the new lower premise by Chen's \(0.899\)

The premise that can be replaced is the **D12 lower-count constant \(1.9728\)**, not the convolution-BV hypothesis or the linear-sieve upper bound.

If the old Chen lower constant \(0.899\) is available in the same normalization, then one uses
\[
8\log\frac1b<0.899.
\]
This requires
\[
b>e^{-0.899/8}
=
0.893709\ldots.
\]
Therefore the same upper proof would retain
\[
G(1.8938)
\]
after rounding upward, but would not reach \(G(1.782)\). Everything in Sections 1–7 remains unchanged; only the lower-count input changes.

A direct numerical reproducer is:

```python
from math import log, exp

b = 782/1000
print(8*log(1/b))
print(1.9728 - 8*log(1/b))
print(exp(-0.899/8))
```

## Dependency ledger

**Upper bound \(8\log(1/b)\):**

1. The stated BFI convolution theorem at moduli
   \(D\ll X^{1/2}/\log^B X\);
2. classical Siegel–Walfisz for the prime-interval auxiliary sequence;
3. the classical one-dimensional upper linear sieve;
4. PNT, Mertens, and Brun–Titchmarsh for positive counts and boundary losses.

**Existence conclusion:**

* Either the cited D12 lower bound \(1.9728\), giving \(G(1.782)\);
* or the old Chen lower constant \(0.899\), retaining \(G(1.8938)\).

No beyond-half uniformity, no positive majorant, and no proprietary coefficient tree is used.
