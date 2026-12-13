## Narrow verdict

Sections 1–2 are correct **after two local repairs**. The claimed quantitative rates survive:

\[
O_A\!\left(\frac{U}{(\log x)^A}\right)
\]

for the signed Brun insertion,

\[
O\!\left(V_\ell^{7/8}\tau(\ell)^2\right)
\]

for each fixed squarefree \(\ell\), and

\[
O\!\left(U^{29/32}(\log U)^3\right)
\]

after summing over every free \(\ell\). The retained inner variable is \(>U^{9/16}\).

There are two false intermediate lines in the candidate:

1. The Rankin exponent in §2.2 is wrong: the valid exponent is \(1/2\), giving the Euler factors \((1-p^{-1/2})^{-1}\), not \((1-p^{-3/2})^{-1}\).
2. In §2.1, for \(p\mid\ell\),
   \[
   \sum_{j=0}^{a}\mu(p^{a-j})
   \neq \mu(p^a)+\mu(p^{a-1})
   \]
   in general. For \(a=2\), the left side is \(0\), while the stated right side is \(-1\). The correct surviving terms are \(\mu(1)+\mu(p)=0\). The convolution identity itself is nevertheless exact.

Thus this is not a verbatim verification of the candidate, but neither error changes the final rates.

---

## 1. Physical signed Brun insertion

Put

\[
L=\log\log x,\qquad h=2\lfloor L^2\rfloor
\]

and

\[
\mathcal E_h(z)=\{\ell:\ell\text{ squarefree},\ p\mid\ell\Rightarrow p\le z,\ \omega(\ell)\le h\}.
\]

Define

\[
S_h(n)=\sum_{\substack{\ell\in\mathcal E_h(z)\\\ell\mid n}}\mu(\ell).
\]

If

\[
r=\#\{p\le z:p\mid n\},
\]

then

\[
S_h(n)=\sum_{j=0}^{\min(h,r)}(-1)^j\binom rj.
\]

Hence \(S_h(n)=1\) for \(r=0\), and \(S_h(n)=0\) for \(1\le r\le h\). For \(r>h\),

\[
S_h(n)=(-1)^h\binom{r-1}{h}
      =\binom{r-1}{h},
\]

because \(h\) is even. Thus

\[
S_h(n)-\mathbf 1_{P^-(n)>z}
=
\binom{r-1}{h}\mathbf 1_{r>h}.
\]

Moreover,

\[
\binom{r-1}{h}
=\frac{h+1}{r}\binom r{h+1}
\le \binom r{h+1}.
\]

Therefore, pointwise,

\[
\left|S_h(n)-\mathbf 1_{P^-(n)>z}\right|
\le
\sum_{\substack{d\mid n\\d\text{ squarefree}\\p\mid d\Rightarrow p\le z\\\omega(d)=h+1}}1.
\tag{1}
\]

This is an absolute estimate, so multiplication by either signed \(\mu(n)\) or any complex weight of modulus at most \(1\) is allowed.

### Support

Every divisor in (1) satisfies \(d\le z^{h+1}\). Since

\[
h+1\le 2L^2+1,\qquad
\log z\le \frac{2\log x}{L^3},
\]

we have

\[
\log z^{h+1}
\le
\left(\frac4L+\frac2{L^3}\right)\log x.
\]

On the other hand,

\[
\log U^{1/4}\ge \frac{\zeta}{2}\log x.
\]

Thus, for sufficiently large \(x\), depending only on \(\zeta\),

\[
z^{h+1}<U^{1/4}.
\tag{2}
\]

### Endpoint \(+1\) and factorial

For any real subinterval \(I\subset[U,2U]\), its length is at most \(U\), and hence

\[
\#\{n\in I:d\mid n\}\le \frac Ud+1.
\]

By (2), \(d<U^{1/4}<U\), so \(1<U/d\), and therefore

\[
\frac Ud+1\le \frac{2U}{d}.
\]

Consequently, for any \(F\) with \(|F(n)|\le1\),

\[
\begin{aligned}
\sum_{n\in I}
\left|F(n)\left(S_h(n)-\mathbf1_{P^-(n)>z}\right)\right|
&\le
2U\sum_{\substack{d\text{ squarefree}\\p\mid d\Rightarrow p\le z\\\omega(d)=h+1}}\frac1d\\
&\le
\frac{2U}{(h+1)!}
\left(\sum_{p\le z}\frac1p\right)^{h+1}.
\end{aligned}
\]

Using

\[
\sum_{p\le z}\frac1p\le \log\log z+O(1)\le L+O(1)
\]

and \((h+1)!\ge ((h+1)/e)^{h+1}\),

\[
\sum_{n\in I}
\left|F(n)\left(S_h(n)-\mathbf1_{P^-(n)>z}\right)\right|
\le
2U\left(\frac{e(L+O(1))}{h+1}\right)^{h+1}.
\]

Since \(h=2\lfloor L^2\rfloor\), this is at most

\[
U\exp(-cL^2\log L)
\]

for large \(L\). Since \(L=\log\log x\), this is stronger than \(U(\log x)^{-A}=Ue^{-AL}\) for every fixed \(A\). Hence

\[
\boxed{
\sum_{n\in I}
\left|F(n)\left(S_h(n)-\mathbf1_{P^-(n)>z}\right)\right|
\ll_A \frac{U}{(\log x)^A}.
}
\tag{3}
\]

No positivity or squeezing of the signed weight is used.

### Strict versus non-strict prime cutoff

The exact cutoff for \(P^-(n)>z\) is \(p\le z\). If the source uses \(p<z\), the target indicators differ only when \(z\) is itself prime and \(z\mid n\). The extra physical error is at most

\[
\frac Uz+1.
\]

Since \(z\ge x^{1/L^3}\),

\[
\frac Uz+1
\le Ux^{-1/L^3}+1
\ll_A \frac{U}{(\log x)^A}.
\]

Thus either convention is acceptable, with \(p\le z\) being exact.

---

## 2. Exact Möbius convolution

For squarefree \(\ell\), the claimed identity is

\[
\mu(v)\mathbf1_{(v,\ell)=1}
=
\sum_{\substack{w\mid v\\p\mid w\Rightarrow p\mid\ell}}
\mu(v/w).
\tag{4}
\]

It is exact prime by prime.

If \(p\mid\ell\) and \(p^a\Vert v\), the local factor on the right is

\[
\sum_{j=0}^{a}\mu(p^{a-j}).
\]

For \(a=0\), this is \(1\). For every \(a\ge1\), the only nonzero terms have \(a-j=0,1\), so the sum is

\[
\mu(1)+\mu(p)=1-1=0.
\]

If \(p\nmid\ell\), only \(w\)-exponent \(0\) is allowed, and the local factor is \(\mu(p^a)\). These are precisely the local factors of the left side of (4). This includes arbitrary powers \(p^e\) in \(w\).

Now, for \(n=\ell v\),

\[
\mu(n)\mu(\ell)
=
\mu(v)\mathbf1_{(v,\ell)=1},
\]

because \(\ell\) is squarefree. Therefore

\[
\mu(n)S_h(n)
=
\sum_{\ell\in\mathcal E_h(z)}
\sum_{\substack{w\ge1\\\operatorname{rad}(w)\mid\ell}}
\mu(m)\mathbf1_{\ell wm=n}.
\tag{5}
\]

No squarefreeness restriction has been imposed on \(w\).

---

## 3. Full prime-power \(w\)-tail

Fix \(\ell\in\mathcal E_h(z)\), and write

\[
V_\ell=\frac U\ell,\qquad Y_\ell=V_\ell^{1/4}.
\]

For any \(F\) with \(|F|\le1\), the absolute contribution of the terms in (5) with \(w>Y_\ell\) is at most

\[
R_\ell
\le
\sum_{\substack{Y_\ell<w\le2V_\ell\\\operatorname{rad}(w)\mid\ell}}
\left(\frac{V_\ell}{w}+1\right).
\tag{6}
\]

The upper bound \(w\le2V_\ell\) follows whenever \(\ell wm\in I\subset[U,2U]\).

### The false line and its correction

The candidate claims

\[
\sum_{\substack{w>Y\\\operatorname{rad}(w)\mid\ell}}\frac1w
\le
Y^{-1/2}\prod_{p\mid\ell}(1-p^{-3/2})^{-1}.
\]

The pointwise inequality needed for that argument would be

\[
\frac1w\le Y^{-1/2}w^{-3/2},
\]

but for \(w>Y\) the direction is reversed:

\[
Y^{-1/2}w^{-3/2}<\frac1w.
\]

The displayed estimate is itself false as a general Rankin estimate. For example, take \(\ell=30\), \(U=30\cdot13^4\), so \(V_\ell=13^4\), \(Y_\ell=13\), and \(\ell<U^{1/4}\). Then

\[
\sum_{\substack{w>13\\\operatorname{rad}(w)\mid30}}\frac1w
=
\frac{15}{4}
-\left(1+\frac12+\frac13+\frac14+\frac15+\frac16+\frac18+\frac19+\frac1{10}+\frac1{12}\right)
=
\frac{317}{360},
\]

whereas

\[
13^{-1/2}\prod_{p\mid30}(1-p^{-3/2})^{-1}
\approx0.584.
\]

The valid Rankin inequality is

\[
\frac1w\le Y^{-1/2}w^{-1/2}\qquad(w>Y),
\]

and hence

\[
\sum_{\substack{w>Y\\\operatorname{rad}(w)\mid\ell}}\frac1w
\le
Y^{-1/2}
\prod_{p\mid\ell}(1-p^{-1/2})^{-1}.
\tag{7}
\]

For the \(+1\) part of (6),

\[
\sum_{\substack{Y<w\le2V\\\operatorname{rad}(w)\mid\ell}}1
\le
(2V)^{1/2}
\sum_{\operatorname{rad}(w)\mid\ell}w^{-1/2}
=
(2V)^{1/2}
\prod_{p\mid\ell}(1-p^{-1/2})^{-1}.
\tag{8}
\]

Every prime, including \(p=2\), satisfies

\[
(1-p^{-1/2})^{-1}<4.
\]

Since \(\ell\) is squarefree,

\[
\prod_{p\mid\ell}(1-p^{-1/2})^{-1}
<4^{\omega(\ell)}
=\tau(\ell)^2.
\]

Combining (6)–(8),

\[
\begin{aligned}
R_\ell
&\le
\left(V_\ell Y_\ell^{-1/2}+(2V_\ell)^{1/2}\right)\tau(\ell)^2\\
&\ll
\left(V_\ell^{7/8}+V_\ell^{1/2}\right)\tau(\ell)^2\\
&\ll V_\ell^{7/8}\tau(\ell)^2.
\end{aligned}
\]

Here \(V_\ell>1\), since \(\ell<U^{1/4}\). Thus

\[
\boxed{R_\ell\ll V_\ell^{7/8}\tau(\ell)^2.}
\tag{9}
\]

All prime powers are included through the full geometric Euler factors; there is no exceptional-small-prime correction.

### Sum over every free \(\ell\)

Every \(\ell\in\mathcal E_h(z)\) satisfies

\[
\ell\le z^h<U^{1/4}.
\]

Therefore, using the supplied estimate

\[
\sum_{n\le X}\tau(n)^2\ll X(\log(2X))^3,
\]

partial summation gives

\[
\sum_{n\le X}\tau(n)^2n^{-7/8}
\ll X^{1/8}(\log(2X))^3.
\]

Hence

\[
\begin{aligned}
\sum_{\ell\in\mathcal E_h(z)}R_\ell
&\ll
U^{7/8}
\sum_{\ell\le U^{1/4}}\tau(\ell)^2\ell^{-7/8}\\
&\ll
U^{7/8}U^{1/32}(\log(2U))^3\\
&=
U^{29/32}(\log(2U))^3.
\end{aligned}
\]

Thus

\[
\boxed{
\sum_{\ell\in\mathcal E_h(z)}R_\ell
\ll U^{29/32}(\log(2U))^3.
}
\tag{10}
\]

This is quantitatively negligible at the logarithmic scale, without any \(x^{o(1)}\) factor:

\[
U^{29/32}(\log U)^3
=
U\cdot U^{-3/32}(\log U)^3
\le
U\,x^{-3\zeta/16}(\log x)^3
\ll_A \frac{U}{(\log x)^A}.
\]

---

## 4. Retained inner scale

For a retained pair \((\ell,w)\),

\[
w\le V_\ell^{1/4}=(U/\ell)^{1/4}.
\]

Thus

\[
\ell w
\le
\ell\left(\frac U\ell\right)^{1/4}
=
U^{1/4}\ell^{3/4}.
\]

Since every free \(\ell<U^{1/4}\),

\[
\ell w<U^{1/4}U^{3/16}=U^{7/16}.
\]

If \(\ell wm=n\in I\), then \(n\ge U\), so

\[
m=\frac n{\ell w}>U^{9/16}.
\]

Therefore the smallest retained inner scale is

\[
\boxed{m>U^{9/16}.}
\]

This includes every retained \(\ell\), every retained prime-power \(w\), and arbitrary interval endpoints.

## Scope

This verifies only:

- the physical signed Brun insertion and its factorial decay;
- the strict/non-strict cutoff repair;
- the exact Möbius convolution, after correcting its local-factor explanation;
- the full \(\ell\)-supported prime-power \(w\)-tail;
- the sum over all free \(\ell\);
- the retained lower scale \(U^{9/16}\).

The corrected estimates are effective and do not use Green–Tao or any progression estimate. I do not audit the unrough SW estimates, the treatment of \(q\), the insertion of \(k\), or the variation consumer. Accordingly, this narrow check does not itself certify the final auxiliary-coprimality proposition or \(C_0=1\).
