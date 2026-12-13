## Conditional signed regrouping lemma: exact scope

Let \(N\) be even, \(x=N/2\), and
\[
I=(x/2,x],\qquad U=V=x^{0.24},\qquad Q=(\log x)^L,
\]
where \(L\ge 1\) is fixed. For the actual comparator
\[
b_h=\frac{N}{\varphi(N)}\mathbf 1_{(h,N)=1}
\sum_{\substack{d\le Q\\(d,N)=1}}
\frac{\mu(d)c_d(N-h)}{\varphi(d)},
\qquad
w_h=\Lambda(N-h)-b_h,
\]
assume the supplied pointwise bound
\[
|w_h|\ll \log^{L+2}x\qquad(h\in I).
\]

Fix a desired \(A>0\). The parameter order is:

1. Choose an integer
   \[
   D\ge \max\{4,A+2\}.
   \]
2. Then fix \(L\ge1\) as required for the following Type I estimate for this same fixed sequence \(w\):
   \[
   \sum_{a\le x^{0.49}}\tau(a)^D
   \max_{\text{intervals }J}
   \left|
   \sum_{\substack{av\in I\\v\in J}}w_{av}
   \right|
   \ll_D \frac{x}{\log^D x}.
   \tag{TI}
   \]
3. With \(A,L\) now frozen, choose fixed \(K\) sufficiently large, set
   \[
   k=\lceil K\log\log x\rceil,\qquad
   c=\frac1{400K},\qquad
   z=x^{c/\log\log x}.
   \]
   Use, as a separate conditional input, the supplied Bonferroni estimate
   \[
   \sum_{h\le x}\tau(h)|F(h)-H_k(h)|
   \le \frac{x}{\log^{A+L+4}x},
   \tag{B}
   \]
   where
   \[
   t(h)=\#\{p\le z:p\mid h\},\qquad
   F(h)=\mathbf 1_{t(h)>0},
   \]
   \[
   H_k(h)=\sum_{j=1}^k(-1)^{j+1}\binom{t(h)}j.
   \]

Then, for sufficiently large \(x\),
\[
\boxed{
\sum_{\substack{h\in I\\P^-(h)\le z}}
B(h)w_h
\ll_{A,L}\frac{x}{\log^A x},
}
\tag{C}
\]
where
\[
B(h)=\frac{(\mu_{>U}*\Lambda_{>V}*1)(h)}{\log x}.
\]

This is conditional on \((\mathrm{TI})\) and the supplied input \((\mathrm B)\). It includes all rows in the long convolution defining \(B\), and uses no positivity of \(B\) or \(w\). It proves nothing about the complementary product-rough sum.

For later use, note that
\[
\frac{\log(z^k)}{\log x}
=\frac{ck}{\log\log x}
\le \frac1{400}+\frac{1}{400K\log\log x}
<0.005
\]
for sufficiently large \(x\), so
\[
z^k\le x^{0.005}.
\tag{1}
\]

---

## 1. Exact identity before taking absolute values

Write
\[
M(h)=(\mu_{\le U}*\log)(h),
\qquad
R(h)=(\mu_{\le U}*\Lambda_{\le V}*1)(h).
\]
The supplied identity is
\[
\Lambda=M-R+\Lambda_{\le V}
+\mu_{>U}*\Lambda_{>V}*1.
\]
Therefore, pointwise,
\[
B(h)=\frac{\Lambda(h)}{\log x}
-\frac{M(h)}{\log x}
+\frac{R(h)}{\log x}
-\frac{\Lambda_{\le V}(h)}{\log x}.
\tag{2}
\]
For \(h\in I\), \(h>V\), so \(\Lambda_{\le V}(h)=0\). Multiplying (2) by \(F(h)w_h\) and summing gives the exact identity
\[
\sum_{h\in I}F(h)B(h)w_h
=
\sum_{h\in I}F(h)\frac{\Lambda(h)}{\log x}w_h
-\sum_{h\in I}F(h)\frac{M(h)}{\log x}w_h
+\sum_{h\in I}F(h)\frac{R(h)}{\log x}w_h.
\tag{3}
\]

No absolute value has yet been taken, and the long \(\mu\)-term has not been expanded or truncated further.

### Bounds for the two short convolutions

For \(M\),
\[
M(h)=\sum_{\substack{a\mid h\\a\le U}}\mu(a)\log(h/a),
\]
hence
\[
|M(h)|
\le \sum_{a\mid h}\log h
\le \tau(h)\log h
\le \tau(h)\log x.
\tag{4}
\]

Because the final factor in \(R\) is the constant-one function,
\[
R(h)
=
\sum_{\substack{a\le U,\ b\le V\\ab\mid h}}
\mu(a)\Lambda(b).
\]
Thus
\[
\begin{aligned}
|R(h)|
&\le
\sum_{\substack{b\mid h\\b\le V}}
\Lambda(b)\,
\#\{a:a\mid h/b,\ a\le U\}\\
&\le
\sum_{b\mid h}\Lambda(b)\tau(h/b)\\
&\le
\tau(h)\sum_{b\mid h}\Lambda(b)
=\tau(h)\log h
\le \tau(h)\log x.
\end{aligned}
\tag{5}
\]
Here we used \(\sum_{b\mid h}\Lambda(b)=\log h\).

### Paying for \(F\mapsto H_k\)

Replace \(F\) by \(H_k\) only in the two short-convolution terms in (3). The resulting error is
\[
\mathcal E
=
\sum_{h\in I}
(F(h)-H_k(h))
\frac{R(h)-M(h)}{\log x}\,w_h.
\]
By (4), (5), the given bound on \(w\), and \((\mathrm B)\),
\[
\begin{aligned}
|\mathcal E|
&\le
\sum_{h\in I}
|F(h)-H_k(h)|
\frac{|M(h)|+|R(h)|}{\log x}|w_h|\\
&\ll
\log^{L+2}x
\sum_{h\le x}\tau(h)|F(h)-H_k(h)|\\
&\ll
\log^{L+2}x\,
\frac{x}{\log^{A+L+4}x}
=
\frac{x}{\log^{A+2}x}.
\end{aligned}
\tag{6}
\]

Thus, writing
\[
\mathcal P
=
\sum_{h\in I}F(h)\frac{\Lambda(h)}{\log x}w_h,
\]
and
\[
\mathcal T_1
=
\sum_{h\in I}H_k(h)\frac{M(h)}{\log x}w_h,
\qquad
\mathcal T_2
=
\sum_{h\in I}H_k(h)\frac{R(h)}{\log x}w_h,
\]
we have the exact signed decomposition
\[
\sum_{h\in I}F(h)B(h)w_h
=
\mathcal P-\mathcal T_1+\mathcal T_2+\mathcal E.
\tag{7}
\]

---

## 2. Expansion of \(H_k\)

Let
\[
\mathcal S
=
\left\{
s>1:
s\ \text{squarefree},\
p\mid s\Rightarrow p\le z,\
\omega(s)\le k
\right\}.
\]
Expanding the binomial coefficients gives
\[
H_k(h)
=
\sum_{\substack{s\in\mathcal S\\s\mid h}}
\varepsilon(s),
\qquad
\varepsilon(s)=(-1)^{\omega(s)+1}.
\tag{8}
\]
Indeed, \(\binom{t(h)}j\) counts the squarefree products of \(j\) distinct primes dividing \(h\). Thus each \(s\) occurs exactly once, with coefficient of absolute value \(1\). In particular, there is no factor depending on \(k\).

Also,
\[
s\le z^{\omega(s)}\le z^k\le x^{0.005}.
\tag{9}
\]

For the Type I hypothesis, define
\[
W(d)=
\max_{\text{intervals }J}
\left|
\sum_{\substack{v\in J\\dv\in I}}w_{dv}
\right|.
\tag{10}
\]
Then \((\mathrm{TI})\) says
\[
\sum_{d\le x^{0.49}}\tau(d)^D W(d)
\ll_D \frac{x}{\log^D x}.
\tag{11}
\]

---

## 3. First short term: physical row \(d=[s,a]\)

Using (8),
\[
\begin{aligned}
\mathcal T_1
&=
\sum_{h\in I}w_h
\sum_{\substack{s\in\mathcal S\\s\mid h}}\varepsilon(s)
\sum_{\substack{a\mid h\\a\le U}}
\mu(a)\frac{\log(h/a)}{\log x}.
\end{aligned}
\]
For fixed \(s,a\), every such \(h\) is divisible by
\[
d=[s,a].
\]
Conversely, \(s\mid h\) and \(a\mid h\) exactly when \([s,a]\mid h\). Hence
\[
\mathcal T_1
=
\sum_d
\sum_{\substack{s\in\mathcal S,\ a\le U\\[s,a]=d}}
\varepsilon(s)\mu(a)
\sum_{\substack{v\in\mathbb N\\dv\in I}}
w_{dv}\frac{\log(dv/a)}{\log x}.
\tag{12}
\]
The row satisfies
\[
d\le sa\le z^kU\le x^{0.005+0.24}=x^{0.245}<x^{0.49}.
\tag{13}
\]

If \([s,a]=d\), then \(s\mid d\) and \(a\mid d\). Therefore the number of factorizations in the inner sum is at most
\[
\tau(d)^2.
\tag{14}
\]

### Uniform partial summation

For a fixed factorization \((s,a)\), put
\[
f_{d,a}(v)=\frac{\log(dv/a)}{\log x}.
\]
Since \(a\mid d\),
\[
\frac{dv}{a}=\frac da\,v
\]
is a positive integer. On the interval
\[
J_d=\{v:dv\in I\}=(x/(2d),x/d],
\]
we have
\[
0\le f_{d,a}(v)\le 1.
\]
Moreover, \(f_{d,a}\) is increasing, and if \(m<n\) are the first and last integers in \(J_d\), then
\[
\frac nm<2,
\]
so
\[
0\le f_{d,a}(n)-f_{d,a}(m)
=\frac{\log(n/m)}{\log x}
\le \frac{\log 2}{\log x}.
\tag{15}
\]
Thus both the endpoint and total variation are bounded uniformly in \(d,a,s,x\).

If \(J_d\cap\mathbb N=\{m,\ldots,n\}\), summation by parts gives
\[
\left|
\sum_{v=m}^n w_{dv}f_{d,a}(v)
\right|
\le
W(d)\left(f_{d,a}(n)+
\sum_{v=m}^{n-1}|f_{d,a}(v+1)-f_{d,a}(v)|\right)
\le 2W(d).
\tag{16}
\]
This applies separately to every factorization; the factor \(\log(d/a)\) changes only the endpoint offset, not the variation, and the endpoint remains at most \(1\).

Using (12), (14), and (16),
\[
|\mathcal T_1|
\le
2\sum_{d\le x^{0.245}}\tau(d)^2W(d).
\]
Since \(D\ge4\),
\[
|\mathcal T_1|
\le
2\sum_{d\le x^{0.49}}\tau(d)^DW(d)
\ll_D\frac{x}{\log^D x}.
\tag{17}
\]

---

## 4. Second short term: physical row \(d=[s,ab]\)

Here the convolution with \(1\) is important. From (5),
\[
R(h)=
\sum_{\substack{a\le U,\ b\le V\\ab\mid h}}
\mu(a)\Lambda(b).
\]
Therefore
\[
\begin{aligned}
\mathcal T_2
&=
\sum_{h\in I}w_h
\sum_{\substack{s\in\mathcal S\\s\mid h}}\varepsilon(s)
\sum_{\substack{a\le U,\ b\le V\\ab\mid h}}
\mu(a)\frac{\Lambda(b)}{\log x}.
\end{aligned}
\]
For fixed \(s,a,b\), the conditions are \(s\mid h\) and \(ab\mid h\), so the correct physical row is
\[
d=[s,ab],
\]
not \([s,a,b]\). Indeed, \(h\) must be divisible by the entire product \(ab\). Thus
\[
\mathcal T_2
=
\sum_{d\le x^{0.485}}
C_d
\sum_{\substack{v\in\mathbb N\\dv\in I}}w_{dv},
\tag{18}
\]
where
\[
C_d
=
\frac1{\log x}
\sum_{\substack{s\in\mathcal S,\ a\le U,\ b\le V\\[s,ab]=d}}
\varepsilon(s)\mu(a)\Lambda(b).
\tag{19}
\]
The row cutoff is
\[
d=[s,ab]\le sab
\le z^kUV
\le x^{0.005+0.24+0.24}
=x^{0.485}<x^{0.49}.
\tag{20}
\]

If \([s,ab]=d\), then
\[
s\mid d,\qquad a\mid d,\qquad b\mid d.
\]
Consequently, the number of possible triples is at most
\[
\tau(d)^3.
\tag{21}
\]
This bound is independent of \(k\): the restriction \(s\in\mathcal S\) only selects a subset of the divisors of \(d\), and the Bonferroni expansion has already removed all binomial multiplicities.

Furthermore,
\[
0\le \frac{\Lambda(b)}{\log x}\le1.
\]
Therefore the actual grouped coefficient satisfies
\[
|C_d|
\le
\frac1{\log x}
\sum_{\substack{s,a,b\mid d\\ \text{with the restrictions}}}
\Lambda(b)
\le \tau(d)^3.
\tag{22}
\]
No cancellation among the signed terms is being used.

From (18), (20), and (22),
\[
|\mathcal T_2|
\le
\sum_{d\le x^{0.485}}\tau(d)^3W(d)
\le
\sum_{d\le x^{0.49}}\tau(d)^DW(d)
\ll_D\frac{x}{\log^D x},
\tag{23}
\]
again because \(D\ge4\).

---

## 5. The retained \(F\Lambda\) term

The direct term is
\[
\mathcal P
=
\sum_{h\in I}F(h)\frac{\Lambda(h)}{\log x}w_h.
\]
If \(F(h)\Lambda(h)\ne0\), then \(h=p^m\) for some prime \(p\), and \(F(h)=1\) implies \(p\le z\). For sufficiently large \(x\), \(z<x/2\), while every \(h\in I\) is \(>x/2\). Hence \(m\ne1\): every marked \(\Lambda(h)\) in \(I\) is a proper prime power.

The number of proper prime powers in \(I\) is bounded by
\[
\sum_{2\le m\le \log_2x}x^{1/m}
\le x^{1/2}+(\log_2x)x^{1/3}
\ll x^{1/2}.
\]
Also \(\Lambda(h)/\log x\le1\). Using the actual supplied bound for \(w_h\),
\[
|\mathcal P|
\ll
x^{1/2}\log^{L+2}x
\ll_{A,L}\frac{x}{\log^A x}.
\tag{24}
\]

---

## 6. Conclusion

Combining (6), (7), (17), (23), and (24),
\[
\begin{aligned}
\left|
\sum_{h\in I}F(h)B(h)w_h
\right|
&\le
|\mathcal P|+|\mathcal T_1|+|\mathcal T_2|+|\mathcal E|\\
&\ll_{A,L}
\frac{x}{\log^A x}
+\frac{x}{\log^D x}
+\frac{x}{\log^{A+2}x}.
\end{aligned}
\]
Since \(D\ge A+2\), this gives
\[
\sum_{\substack{h\in I\\P^-(h)\le z}}B(h)w_h
\ll_{A,L}\frac{x}{\log^A x}.
\]
This proves \((\mathrm C)\).

## Self-audit

- The Vaughan identity was applied pointwise before any absolute values, with the exact signs.
- \(F\) was retained on the direct \(\Lambda(h)\) term; only the two short convolution terms were replaced by \(H_k\).
- The short convolution bounds are genuinely \(\ll\tau(h)\log x\), including the convolution with \(1\).
- In the first regrouping, the row is exactly \(d=[s,a]\).
- In the second regrouping, the row is exactly \(d=[s,ab]\), which is necessary because \(R(h)\) contains the condition \(ab\mid h\).
- All rows satisfy \(d\le x^{0.485}<x^{0.49}\).
- The grouped triple coefficient is bounded by \(\tau(d)^3\), including the factor \(\Lambda(b)/\log x\), with no \(k\)-dependent multiplicity.
- The logarithm in the first term produces no unbounded factor: its normalized endpoint is at most \(1\), and its total variation on the row interval is at most \(\log2/\log x\).
- No cancellation beyond \((\mathrm{TI})\) is used.
- The parameter order is \(A\), then \(D\), then \(L\), then \(K,c\); neither \(D\) nor \(L\) is increased afterward.
- The Bonferroni estimate remains a conditional input and is not reproved.
- No estimate is obtained for the complementary product-rough signed sum, no improvement involving \(G(a)\) follows, and no Type II assertion has been used.
