## Status of the proposed implication

There is a viable corrected proof, subject to the explicitly quoted Li–Liu theorem and the uniform row estimate described below. The important repair is:

> The proposed local residue-class count is valid for odd prime \(r\) with \((r,N)=1\), but not for \(r\mid N\). If \(r\mid N\), then at \(s=r\),
> \[
> N-rt\equiv0\pmod r
> \]
> for every \(t\), so the forbidden set is all residue classes, not one class. These rows should be removed before applying the sieve.

For \(r\mid N\), the row is trivial: if \(N=p+rq\) and \(p\) is prime, then \(r\mid p\), hence \(p=r\). Thus there is at most one representation for each such \(r\), namely
\[
q=\frac Nr-1.
\]

With this split, the finite kernel comparison proposed in the question works and gives the safe local coefficient
\[
(16+o(1))C_N\frac{r-1}{r-2}
\]
for \((r,N)=1\), uniformly in \(N,r\). No moving-prime distribution theorem or Lean finite identity is needed.

Until the uniform row estimate is independently joined, the final consequence should remain labeled conditional on that estimate. Once the elementary comparison below is accepted, the upper-sieve part is unconditional, and the only remaining conditional input is Li–Liu’s theorem under \(\operatorname{WEH}(0.999)\).

---

# 1. Exact uniform interface needed from M78

For an odd prime \(r\nmid N\), put
\[
T_r(N)
=
\#\left\{1\le t\le \left\lfloor\frac Nr\right\rfloor:
t,\ N-rt\ \text{are both prime}\right\}.
\]
Here \(N-rt\) is required to be a positive prime.

The exact uniform estimate needed is:

> For every \(\eta>0\), there is \(X_\eta\) such that, for every even \(N\), every odd prime \(r\nmid N\), and
> \[
> x=\frac Nr\ge X_\eta,
> \]
> one has
> \[
> T_r(N)
> \le
> (16+\eta)C_N\frac{r-1}{r-2}\frac{x}{(\log x)^2}.
> \tag{M78}
> \]

The quantifiers are uniform in \(N\) and \(r\); \(X_\eta\) does not depend on either. The numerical consumer below actually only needs \(\eta=1\), since \(17\) still leaves a positive rational margin.

Rows with \(r\mid N\) are not covered by (M78), and are handled exactly.

---

# 2. The representations which must be removed

Let
\[
\mathcal B_N
=
D_{1,1.4}(N)-D_{1,1.399}(N).
\]
Thus \(\mathcal B_N\) counts precisely the representations
\[
N=p+rq
\]
with \(p,q\) prime, \(r\) prime, and
\[
q^{399/1000}<r\le q^{2/5}.
\tag{2.1}
\]

The \(r=1\) representations are not in \(\mathcal B_N\), since \(q^{399/1000}>1\) for every prime \(q\).

## 2.1 Uniqueness for fixed \(p\)

For \(q\ge2\),
\[
r\le q^{2/5}<q.
\]
Therefore, for fixed \(p\), the factorization
\[
N-p=rq
\]
determines \(r\) uniquely as the smaller prime factor and \(q\) as the larger factor. If \(r=1\), then \(q=N-p\) is also unique. In particular:

- a prime square \(q^2\) cannot give two admissible choices, because \(r=q\) is impossible;
- \(q=2\) gives no removed representation, since \(2^{2/5}<2\);
- \(r=2\) is covered by the exact \(r\mid N\) argument below;
- \(p=2\) causes no uniqueness problem.

Thus representations are not duplicated when charged by \(p\) or by \(N-p\).

---

# 3. The small-\(rq\) part

Fix
\[
\delta=\frac1{100000}.
\]

If
\[
rq\le N^{1-\delta},
\]
then
\[
1\le N-p=rq\le N^{1-\delta}.
\]
By the uniqueness just proved, distinct representations have distinct values of \(N-p\). Therefore
\[
\#\{(p,q,r)\in\mathcal B_N:rq\le N^{1-\delta}\}
\le \lfloor N^{1-\delta}\rfloor.
\tag{3.1}
\]

This is charged once, not once for each \(r\).

Since \(C_N\ge C_2>0\),
\[
\frac{N^{1-\delta}}{H_N}
=
\frac{N^{-\delta}\log^2N}{C_N}
\le
\frac{N^{-\delta}\log^2N}{C_2}
=o(1).
\tag{3.2}
\]

---

# 4. The remaining \(r\)-range

Suppose now that
\[
rq>N^{1-\delta}.
\tag{4.1}
\]

From \(r>q^{399/1000}\), we have
\[
q<r^{1000/399}.
\]
Hence
\[
N^{1-\delta}<rq<r^{1+1000/399}
=r^{1399/399}.
\]
Therefore
\[
r>N^\alpha,
\qquad
\alpha=(1-\delta)\frac{399}{1399}.
\tag{4.2}
\]

From \(r\le q^{2/5}\), we have \(q\ge r^{5/2}\), so
\[
rq\ge r^{7/2}.
\]
Since \(rq=N-p<N\), it follows that
\[
r<N^{2/7}=N^\beta,
\qquad
\beta=\frac27.
\tag{4.3}
\]

Thus every remaining bad representation has
\[
N^\alpha<r\le N^\beta.
\tag{4.4}
\]

In particular, \(r=2\) cannot occur in this part for large \(N\). If it occurs in the small-\(rq\) part, it has already been charged once.

---

# 5. Exact treatment of \(r\mid N\)

Let \(r\) be prime and suppose \(r\mid N\). Then
\[
p=N-rq=r\left(\frac Nr-q\right).
\]
If \(p\) is prime, then necessarily
\[
p=r.
\]
Consequently,
\[
q=\frac Nr-1.
\]
Thus each prime divisor \(r\mid N\) gives at most one representation, regardless of whether \(r\) is below or above the sieve cutoff.

The number of prime divisors of \(N\) is at most
\[
\omega(N)\le \frac{\log N}{\log 3}.
\]
Therefore the total contribution from all \(r\mid N\) is
\[
O(\log N)=o(H_N).
\tag{5.1}
\]

This also handles:

- \(r=2\), since \(2\mid N\);
- the endpoint \(t=N/r\), where \(N-rt=0\);
- the degenerate local obstruction at \(s=r\).

No factor \((r-1)/(r-2)\) is used for these rows.

---

# 6. Uniform row estimate for \(r\nmid N\)

Now let \(r\) be an odd prime with \((r,N)=1\), and put
\[
H=\left\lfloor\frac Nr\right\rfloor,
\qquad
R=\left\lfloor\frac{\sqrt H}{\log^{10}H}\right\rfloor.
\]
For \(r\le N^\beta\),
\[
H\ge N^{1-\beta}-1=N^{5/7}-1,
\]
so \(H,R\to\infty\) uniformly over the remaining \(r\).

## 6.1 Endpoint audit

Since
\[
rH\le N<r(H+1),
\]
we have
\[
N-rH\ge0.
\]
If \(r\mid N\), equality can occur, but that case was removed. If \(r\nmid N\), then
\[
N-rH=N\bmod r\in\{1,\dots,r-1\}.
\]
Thus there are no negative values of \(N-rt\), and \(N-rt=0\) occurs only in the already-separated \(r\mid N\) case.

## 6.2 Forbidden classes

For a sieve prime \(s\le R\), forbid \(t\) whenever
\[
s\mid t
\quad\text{or}\quad
s\mid N-rt.
\]

Because \(r\) is odd and \(N\) is even:

- at \(s=2\), the two conditions coincide at \(t\equiv0\pmod2\), so there is one forbidden class;
- for odd \(s\nmid Nr\), there are two distinct classes;
- for odd \(s\mid N\), the second root is \(t\equiv0\pmod s\), so there is one class;
- for \(s=r\), the form \(N-rt\) is the nonzero constant \(N\pmod r\), so only \(t\equiv0\pmod r\) is forbidden.

Thus
\[
\nu(2)=1,
\qquad
\nu(s)=
\begin{cases}
1,&s\mid Nr,\ s>2,\\
2,&s\nmid Nr,\ s>2.
\end{cases}
\tag{6.1}
\]

The hypothesis \((r,N)=1\) is essential here. If \(r\mid N\), the class count at \(s=r\) would instead be \(r\), which is why those rows were handled separately.

Prime powers in \(N\) cause no additional factor: only the support of \(N\) matters, and both \(h\) and \(C_N\) contain one local factor per prime divisor.

## 6.3 CRT errors

For squarefree \(d\mid\prod_{s\le R}s\), let \(E_d\) be the intersection of the forbidden classes. CRT gives exactly
\[
\nu(d)=\prod_{s\mid d}\nu(s)
\]
residue classes modulo \(d\). Hence
\[
\#E_d=\frac{\nu(d)}dH+e_d,
\qquad
|e_d|\le \nu(d).
\tag{6.2}
\]

This is exact and uniform in \(N,r\).

Since \(d\) is squarefree,
\[
\tau_3(d)\nu(d)\le 3^{\omega(d)}2^{\omega(d)}
=6^{\omega(d)}.
\]
The standard fixed divisor-function moment gives
\[
\sum_{d\le R^2}\mu^2(d)6^{\omega(d)}
\ll R^2(\log R)^6.
\]
For example, this follows from Rankin's trick and
\[
\prod_p(1+6p^{-\sigma})
\ll (\log R)^6
\]
at \(\sigma=1+1/\log R^2\). Therefore
\[
\sum_{\substack{d\mid P^*\\d\le R^2}}
\tau_3(d)|e_d|
\ll
R^2(\log R)^6
\ll
\frac{H}{\log^{14}H}.
\tag{6.3}
\]

## 6.4 Small prime values

A prime value \(t\le R\) or \(N-rt\le R\) is normally already removed by the corresponding sieve prime. To make the upper bound completely explicit, add
\[
2\pi(R)\le2R
\]
for the two small-prime possibilities. This covers \(p=2\) and \(q=2\), with harmless double counting. Values \(N-rt=0\) are not prime and were handled above.

Thus the total non-main error is
\[
O\!\left(\frac{H}{\log^{14}H}+R\right)
=o\!\left(\frac{H}{\log^2H}\right).
\tag{6.4}
\]

---

# 7. The moving exceptional set in \(J(R)\)

Let
\[
g(s)=\frac{\nu(s)}s,
\qquad
h(s)=\frac{g(s)}{1-g(s)}
=\frac{\nu(s)}{s-\nu(s)}.
\]

For the fixed model,
\[
h_0(2)=1,
\qquad
h_0(s)=\frac2{s-2}\quad(s>2).
\]

For an exceptional odd prime \(s\mid Nr\),
\[
h(s)=\frac1{s-1}.
\]

Let \(E\) be the set of exceptional odd primes \(s\le R\). For a prime \(p\in E\), fix all other local factors and split
\[
J(R)=A+h(p)B,
\]
where
\[
A=\sum_{\substack{d\le R\\p\nmid d}}h(d),
\qquad
B=\sum_{\substack{e\le R/p\\p\nmid e}}h(e).
\]
Because the summation domain for \(B\) is contained in that for \(A\),
\[
0\le B\le A.
\]

Write
\[
h_1(p)=\frac1{p-1},
\qquad
h_0(p)=\frac2{p-2}.
\]
Since \(h_1<h_0\), the function
\[
x\longmapsto \frac{1+h_1x}{1+h_0x}
\]
is decreasing on \(0\le x\le1\). Hence
\[
\frac{A+h_1B}{A+h_0B}
\ge
\frac{1+h_1}{1+h_0}
=
\frac{p/(p-1)}{p/(p-2)}
=
\frac{p-2}{p-1}.
\tag{7.1}
\]

Changing the exceptional primes one at a time therefore gives
\[
J_E(R)
\ge
J_0(R)
\prod_{\substack{s\in E}}\frac{s-2}{s-1}.
\tag{7.2}
\]
Equivalently,
\[
\frac1{J_E(R)}
\le
\frac1{J_0(R)}
\prod_{\substack{s\in E}}\frac{s-1}{s-2}.
\tag{7.3}
\]

This is the desired orientation. It remains valid even if \(N\) is a primorial and \(E\) contains every odd prime up to \(R\); no fixed-dimension asymptotic for \(J_E\) is being assumed.

Primes dividing \(Nr\) but exceeding \(R\) do not occur in \(J(R)\). Their factors may nevertheless be inserted into the upper bound because every factor \((s-1)/(s-2)>1\).

Since \((r,N)=1\),
\[
\prod_{\substack{s\le R\\s\mid Nr,\ s>2}}
\frac{s-1}{s-2}
\le
\frac{C_N}{C_2}\frac{r-1}{r-2}.
\tag{7.4}
\]
The \(r\)-factor is harmless if \(r>R\); it is simply an upper-bound enlargement.

---

# 8. The coefficient \(16\)

The supplied fixed-model asymptotic is
\[
J_0(R)
=
\left(\frac1{2S_0}+o(1)\right)\log^2R,
\qquad
S_0=2C_2.
\]
Thus
\[
\frac1{J_0(R)}
=
\frac{4C_2+o(1)}{\log^2R}.
\]
Combining this with (7.3)–(7.4),
\[
\frac{H}{J_E(R)}
\le
(4+o(1))
C_N\frac{r-1}{r-2}
\frac{H}{\log^2R}.
\tag{8.1}
\]

Because
\[
R=\left\lfloor\frac{\sqrt H}{\log^{10}H}\right\rfloor,
\]
we have
\[
\log R
=
\frac12\log H-10\log\log H+O(1),
\]
and hence
\[
\frac4{\log^2R}
=
\frac{16+o(1)}{\log^2H}.
\]
Therefore
\[
T_r(N)
\le
(16+o(1))
C_N\frac{r-1}{r-2}
\frac{H}{\log^2H}.
\tag{8.2}
\]

The \(o(1)\) is uniform in \(N,r\), because it comes only from:

1. the fixed-model \(J_0(R)\) asymptotic;
2. \(R\to\infty\) uniformly;
3. the absolute CRT remainder estimate;
4. the fixed divisor-function moment;
5. the harmless floor conversions.

Finally, with \(x=N/r\),
\[
H=\lfloor x\rfloor,
\qquad
\frac{H}{\log^2H}
=
(1+o(1))\frac{x}{\log^2x}
\]
uniformly as \(x\to\infty\). This proves the stated interface (M78).

No short-interval PNT, moving-prime distribution estimate, GRH, or Lean identity is used.

---

# 9. Summing the row bounds

For the remaining \((r,N)=1\) rows, (M78) gives, uniformly,
\[
T_r(N)
\le
(16+o(1))
C_N\frac{r-1}{r-2}
\frac{N/r}{\log^2(N/r)}.
\]
Since \(r\le N^\beta\),
\[
\log(N/r)\ge(1-\beta)\log N.
\]
Therefore
\[
\sum_{\substack{N^\alpha<r\le N^\beta\\r\ {\rm prime}\\r\nmid N}}
T_r(N)
\le
(16+o(1))
C_N\frac{N}{\log^2N}
(1-\beta)^{-2}
\sum_{\substack{N^\alpha<r\le N^\beta\\r\ {\rm prime}}}
\frac{r-1}{r(r-2)}.
\tag{9.1}
\]

Now
\[
\frac{r-1}{r(r-2)}
=
\frac1r+\frac1{r(r-2)}.
\]
For \(r>N^\alpha\), the second sum is
\[
O(N^{-\alpha})=o(1).
\]
Mertens' theorem on the fixed exponent band gives
\[
\sum_{N^\alpha<r\le N^\beta}\frac1r
=
\log\frac{\beta}{\alpha}+o(1).
\]
Hence
\[
\sum_{\substack{N^\alpha<r\le N^\beta\\r\ {\rm prime}}}
\frac{r-1}{r(r-2)}
=
\log\frac{\beta}{\alpha}+o(1).
\tag{9.2}
\]

Combining (9.1) with the small-\(rq\) charge (3.1) and the \(r\mid N\) charge (5.1), we obtain
\[
|\mathcal B_N|
\le
\left(
16(1-\beta)^{-2}\log\frac{\beta}{\alpha}
+o(1)
\right)H_N.
\tag{9.3}
\]

---

# 10. Exact numerical comparison

Here
\[
\beta=\frac27,
\qquad
1-\beta=\frac57,
\qquad
(1-\beta)^{-2}=\frac{49}{25}.
\]
Also
\[
\alpha
=
\frac{99999}{100000}\frac{399}{1399},
\]
so
\[
\frac{\beta}{\alpha}
=
\frac{279800000}{279297207}
=
1+\frac{502793}{279297207}.
\tag{10.1}
\]

Using \(\log u\le u-1\),
\[
\log\frac{\beta}{\alpha}
\le
\frac{502793}{279297207}.
\]
Therefore
\[
16(1-\beta)^{-2}\log\frac{\beta}{\alpha}
\le
16\frac{49}{25}\frac{502793}{279297207}
=
\frac{394189712}{6982430175}.
\tag{10.2}
\]

The required source constant is
\[
0.062=\frac{31}{500}.
\]
The exact comparison is
\[
500\cdot394189712
=
197094856000
<
216455335425
=
31\cdot6982430175.
\]
Thus
\[
\frac{394189712}{6982430175}
<
\frac{31}{500}.
\tag{10.3}
\]
The rational surplus is
\[
\frac{31}{500}
-
\frac{394189712}{6982430175}
=
\frac{19360479425}{3491215087500}
>0.
\tag{10.4}
\]

Consequently, for all sufficiently large \(N\), the \(o(1)\) term in (9.3) is smaller than this fixed positive surplus.

In fact, the same crude logarithmic estimate supports any constant
\[
K<
\frac{31}{500}\frac{25}{49}
\frac{279297207}{502793}
=
\frac{8658213417}{492737140}
\approx17.5717.
\]
In particular, even \(K=17\) would suffice. Thus the consumer only needs the uniform M78 estimate with \(17\) in place of \(16\), although the supplied sieve argument yields \(16+o(1)\).

---

# 11. Consequence for \(G(1.39900)\)

The quoted Li–Liu theorem gives, under full \(\operatorname{WEH}(0.999)\), for every sufficiently large even \(N\),
\[
D_{1,1.4}(N)>0.062H_N.
\]
Subtracting (9.3) and using (10.3) gives
\[
D_{1,1.399}(N)
=
D_{1,1.4}(N)-|\mathcal B_N|
>0
\]
for every sufficiently large even \(N\).

Thus the proposed \(G(1.39900)\) positivity consequence is numerically consistent, and even has some slack.

## Final conditioning label

Until the uniform row estimate is independently joined, the precise statement should be labeled
\[
\boxed{
\operatorname{WEH}(0.999)
+\text{uniform M78 row estimate}
\ \Longrightarrow\
D_{1,1.399}(N)>0
\text{ for all sufficiently large even }N.
}
\]

The finite comparison in Sections 6–8 is a candidate unconditional proof of the required M78 estimate from the quoted classical sieve input. It does not use the Lean finite identity, Maynard/Chan weights, GRH, Möbius correlation, or any estimate for the full wide bad range.

### Self-audit summary

- \(r=1\): never removed.
- \(r=2\): divides even \(N\); at most one representation, and it cannot enter the remaining narrow band for large \(N\).
- \(q=2\): no removed representation.
- \(p=2\): included in the exact counting and small-prime charge.
- \(r\mid N\): handled exactly, not by the kernel comparison.
- \(r\nmid N\), including \(r<R\): one local exceptional factor at \(s=r\), with correct orientation.
- \(N-rt<0\): impossible for \(t\le\lfloor N/r\rfloor\).
- \(N-rt=0\): possible exactly when \(r\mid N\), already separated.
- Prime powers in \(N\): only prime support matters.
- Prime-square factorization ambiguity: excluded by \(r<q\).
- Primes beyond \(R\): absent from \(J(R)\), but their factors may safely be inserted into the upper bound.
- Arbitrary primorial \(N\): covered by the finite one-prime-at-a-time comparison.
- All \(o(1)\) terms are uniform over eligible \(r\); their thresholds may depend on the fixed \(\delta\), but not on \(r\).
- No unconditional record is claimed.
