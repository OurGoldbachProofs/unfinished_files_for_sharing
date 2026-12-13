# Decision card

**PASS, with harmless bookkeeping completions.**

The two arguments join correctly and prove, for every fixed \(A>0\),
\[
\boxed{\left|
\sum_{\substack{h\in I\\P^-(h)\le z}}
\frac{(\mu_{>U}*\Lambda_{>V}*1)(h)}{\log x}\,w_h
\right|
\ll_{A,L}\frac{x}{(\log x)^A}}
\]
conditionally only on the already checked Type I estimate for the same \(w\) and the same fixed \(Q=(\log x)^L\).

The harmless corrections/completions are:

1. Rename Author A’s
   \[
   K\log\!\left(\frac K{4e}\right)
   \]
   to \(E\), reserving \(D\) for the integer Type I exponent.
2. Use Author A’s actual raw tail
   \[
   x(1+\log x)(\log x)^{-E}
   \]
   to obtain the stronger Bonferroni input with exponent \(A+L+4\), rather than relying on its weaker terminal wording.
3. Prove the pointwise bound for \(w_h\) from the standard Ramanujan-sum estimate for the actual \(c_d\), so it is not an additional hypothesis.
4. Author B’s estimate \((\mathrm B)\) is no longer conditional: it follows from Author A’s lemma with the parameters below.

There is no correction needed to the rows \([s,a]\) or \([s,ab]\), the \(\tau(d)^3\) bound, the partial summation, or the prime-power argument. The complementary sum over \(P^-(h)>z\) remains open.

---

# 1. Exact parameter order

Fix \(A>0\).

1. Choose the integer Type I exponent
   \[
   D=\left\lceil\max\{4,A+2\}\right\rceil.
   \]

2. Invoke the checked Type I premise: after fixing this \(D\), choose one sufficiently large fixed \(L\ge1\) for which, with
   \[
   Q=(\log x)^L
   \]
   and the corresponding actual sequence \(w_h\),
   \[
   \sum_{d\le x^{0.49}}\tau(d)^D
   \max_J\left|
   \sum_{\substack{dv\in(x/2,x]\\v\in J}}w_{dv}
   \right|
   \ll_D\frac{x}{(\log x)^D}.
   \tag{TI}
   \]
   Freeze this \(L\) and hence freeze \(Q\) and \(w\).

3. Now choose
   \[
   K=4e\exp\!\left(\frac{A+L+7}{4e}\right).
   \]
   Then \(K>4e\), and
   \[
   E:=K\log\!\left(\frac K{4e}\right)
   =(A+L+7)\exp\!\left(\frac{A+L+7}{4e}\right)
   >A+L+6.
   \tag{1}
   \]

4. Set
   \[
   c=\frac1{400K},\qquad
   q=\log\log x,\qquad
   k=\lceil Kq\rceil,\qquad
   z=x^{c/q}.
   \tag{2}
   \]

5. Keep
   \[
   U=V=x^{0.24},\qquad I=(x/2,x].
   \]

Neither \(L\) nor \(Q\) is changed after \(K,c\) are chosen. In fact, \(K,c\) enter only through \(k,z\); they do not alter \(w\), \(Q\), or the Type I estimate.

---

# 2. The pointwise bound for the actual \(w_h\)

For the Ramanujan sums \(c_d(n)\) occurring in the definition of \(b_h\),
\[
|c_d(n)|\le \varphi(d).
\]
Also,
\[
\frac N{\varphi(N)}\ll\log\log N.
\]
Consequently, uniformly for \(h\in I\),
\[
\begin{aligned}
|b_h|
&\le \frac N{\varphi(N)}
 \sum_{d\le Q}\frac{|c_d(N-h)|}{\varphi(d)}
 \le \frac N{\varphi(N)}\,Q\\
&\ll (\log\log N)(\log x)^L
\ll(\log x)^{L+1}.
\end{aligned}
\]
Since \(N=2x\) and \(N-h\asymp x\),
\[
|\Lambda(N-h)|\le \log(N-h)\ll\log x.
\]
Thus
\[
|w_h|\ll(\log x)^{L+1}\ll(\log x)^{L+2}.
\tag{3}
\]
So the “supplied” pointwise estimate is an elementary consequence of the actual definition, not an extra premise.

---

# 3. Uniform weighted Bonferroni estimate

Let
\[
t(n)=\#\{p\le z:p\mid n\},\qquad
F(n)=\mathbf 1_{t(n)>0},
\]
and
\[
H_k(n)=\sum_{j=1}^k(-1)^{j+1}\binom{t(n)}j
      =1-\sum_{j=0}^k(-1)^j\binom{t(n)}j.
\]

For \(t\ge1\), Pascal’s identity gives
\[
\sum_{j=0}^k(-1)^j\binom tj
=(-1)^k\binom{t-1}{k}.
\]
For \(t=0\), both \(F\) and \(H_k\) vanish. Therefore
\[
F(n)-H_k(n)=
\begin{cases}
0,&t(n)=0,\\[1mm]
(-1)^k\binom{t(n)-1}{k},&t(n)\ge1.
\end{cases}
\]
Hence, with the usual convention for binomial coefficients,
\[
|F(n)-H_k(n)|\le \binom{t(n)}k.
\tag{4}
\]

Let \(\mathcal S_k\) be the products of exactly \(k\) distinct primes not exceeding \(z\). Then
\[
\binom{t(n)}k=\sum_{\substack{s\in\mathcal S_k\\s\mid n}}1.
\]
Thus
\[
\begin{aligned}
\sum_{n\le x}\tau(n)\binom{t(n)}k
&=\sum_{s\in\mathcal S_k}\sum_{v\le x/s}\tau(sv)\\
&\le \sum_{s\in\mathcal S_k}2^k
   \sum_{v\le x/s}\tau(v).
\end{aligned}
\]
Here \(\tau(sv)\le\tau(s)\tau(v)=2^k\tau(v)\), and
\[
\sum_{v\le y}\tau(v)\le y(1+\log y).
\]
Therefore
\[
\sum_{n\le x}\tau(n)\binom{t(n)}k
\le
2^k x(1+\log x)
\sum_{s\in\mathcal S_k}\frac1s.
\tag{5}
\]

Writing
\[
R(z)=\sum_{p\le z}\frac1p,
\]
the expansion of \(R(z)^k\) counts every product of \(k\) distinct primes exactly \(k!\) times, while all repeated-prime terms are nonnegative. Hence
\[
\sum_{s\in\mathcal S_k}\frac1s\le \frac{R(z)^k}{k!}.
\tag{6}
\]
This is exact combinatorics, not an independence assumption.

Since \(c\) is fixed,
\[
\log\log z
=\log\left(\frac{c\log x}{\log\log x}\right)
=q+\log c-\log q,
\]
and the standard Mertens estimate gives, eventually,
\[
R(z)\le 2q.
\]
Also \(k!\ge(k/e)^k\). Since \(k\ge Kq\) and \(K>4e\),
\[
\begin{aligned}
\frac{(2R(z))^k}{k!}
&\le \left(\frac{4eq}{k}\right)^k\\
&\le \left(\frac{4e}{K}\right)^k\\
&\le \exp\!\left(-Kq\log\frac K{4e}\right)\\
&=(\log x)^{-E}.
\end{aligned}
\]
Combining this with (4)–(6),
\[
\sum_{n\le x}\tau(n)|F(n)-H_k(n)|
\le x(1+\log x)(\log x)^{-E}.
\tag{7}
\]

This is the required raw uniform tail. By (1), write
\[
E=A+L+6+\delta,\qquad \delta>0.
\]
For sufficiently large \(x\),
\[
\begin{aligned}
x(1+\log x)(\log x)^{-E}
&\le 2x(\log x)^{1-E}\\
&=
\frac{2x}{(\log x)^{A+L+4}}
\frac1{(\log x)^{1+\delta}}\\
&\le \frac{x}{(\log x)^{A+L+4}}.
\end{aligned}
\]
Thus the Bonferroni estimate is proved:
\[
\boxed{
\sum_{n\le x}\tau(n)|F(n)-H_k(n)|
\le \frac{x}{(\log x)^{A+L+4}}.
}
\tag{Bon}
\]

---

# 4. Exact signed Vaughan decomposition

Put
\[
M=\mu_{\le U}*\log,\qquad
R=\mu_{\le U}*\Lambda_{\le V}*1.
\]
The exact convolution identity is
\[
\Lambda=M-R+\Lambda_{\le V}
+\mu_{>U}*\Lambda_{>V}*1.
\tag{8}
\]
Indeed,
\[
M-R=\mu_{\le U}*\Lambda_{>V}*1,
\]
and, using \(\mu*1=\varepsilon\),
\[
\mu*\Lambda_{\le V}*1=\Lambda_{\le V},\qquad
\mu*\Lambda*1=\Lambda.
\]
Thus the right side of (8) equals
\[
\Lambda_{\le V}+\mu*\Lambda_{>V}*1=\Lambda.
\]

For \(h\in I\), one has \(h>V\), so \(\Lambda_{\le V}(h)=0\). Therefore, with
\[
B(h)=\frac{(\mu_{>U}*\Lambda_{>V}*1)(h)}{\log x},
\]
one has the exact signed identity
\[
\sum_{h\in I}F(h)B(h)w_h
=
\mathcal P-\mathcal T_1+\mathcal T_2+\mathcal E,
\tag{9}
\]
where
\[
\mathcal P=\sum_{h\in I}F(h)\frac{\Lambda(h)}{\log x}w_h,
\]
\[
\mathcal T_1=\sum_{h\in I}H_k(h)\frac{M(h)}{\log x}w_h,
\qquad
\mathcal T_2=\sum_{h\in I}H_k(h)\frac{R(h)}{\log x}w_h,
\]
and
\[
\mathcal E
=\sum_{h\in I}(F(h)-H_k(h))
\frac{R(h)-M(h)}{\log x}w_h.
\]

For \(M\),
\[
M(h)=\sum_{\substack{a\mid h\\a\le U}}\mu(a)\log(h/a),
\]
so
\[
|M(h)|\le \tau(h)\log h\le\tau(h)\log x.
\tag{10}
\]

For \(R\),
\[
R(h)=
\sum_{\substack{a\le U,\ b\le V\\ab\mid h}}
\mu(a)\Lambda(b).
\]
Therefore
\[
\begin{aligned}
|R(h)|
&\le
\sum_{\substack{b\mid h\\b\le V}}\Lambda(b)
\#\{a\mid h/b:a\le U\}\\
&\le \sum_{b\mid h}\Lambda(b)\tau(h/b)\\
&\le \tau(h)\sum_{b\mid h}\Lambda(b)
=\tau(h)\log h
\le\tau(h)\log x.
\end{aligned}
\tag{11}
\]
Using (3), (10), (11), and (Bon),
\[
\begin{aligned}
|\mathcal E|
&\ll(\log x)^{L+2}
\sum_{h\le x}\tau(h)|F(h)-H_k(h)|\\
&\ll \frac{x}{(\log x)^{A+2}}.
\end{aligned}
\tag{12}
\]

---

# 5. Expansion of \(H_k\) and the two Type I terms

Let
\[
\mathcal S=
\{s>1:s\text{ squarefree},\ p\mid s\Rightarrow p\le z,\ \omega(s)\le k\}.
\]
Then
\[
H_k(h)=\sum_{\substack{s\in\mathcal S\\s\mid h}}\varepsilon(s),
\qquad
\varepsilon(s)=(-1)^{\omega(s)+1}.
\tag{13}
\]
There is no binomial multiplicity in (13): each squarefree product \(s\) occurs once.

Moreover,
\[
\frac{\log(z^k)}{\log x}
=\frac{ck}{q}
\le \frac1{400}+\frac1{400Kq}
<\frac1{200}
\]
eventually. Hence
\[
s\le z^k\le x^{0.005}.
\tag{14}
\]

Define
\[
W(d)=
\max_J\left|
\sum_{\substack{v\in J\\dv\in I}}w_{dv}
\right|.
\tag{15}
\]
Then (TI) says
\[
\sum_{d\le x^{0.49}}\tau(d)^DW(d)
\ll_D\frac{x}{(\log x)^D}.
\tag{16}
\]

## 5.1. The \(M\)-term

Using (13),
\[
\mathcal T_1
=
\sum_{s\in\mathcal S}\sum_{\substack{a\le U}}
\varepsilon(s)\mu(a)
\sum_{\substack{dv\in I\\d=[s,a]}}
w_{dv}\frac{\log(dv/a)}{\log x}.
\tag{17}
\]
The physical row is exactly
\[
d=[s,a],
\]
because \(s\mid h\) and \(a\mid h\) are equivalent to \([s,a]\mid h\). By (14),
\[
d\le sa\le x^{0.005}x^{0.24}=x^{0.245}<x^{0.49}.
\tag{18}
\]

For fixed \(d,a\), put
\[
f_{d,a}(v)=\frac{\log(dv/a)}{\log x}.
\]
Since \(a\mid d\), this is nonnegative, increasing, and bounded by \(1\) on the row interval. If its integer points are \(m,\ldots,n\), then
\[
\frac nm<2,
\]
and hence
\[
f_{d,a}(n)+\sum_{v=m}^{n-1}
|f_{d,a}(v+1)-f_{d,a}(v)|
\le 1+\frac{\log2}{\log x}<2.
\]
Partial summation against the interval bounds defining \(W(d)\) therefore gives
\[
\left|
\sum_{v=m}^n w_{dv}f_{d,a}(v)
\right|\le 2W(d).
\tag{19}
\]

If \([s,a]=d\), then \(s\mid d\) and \(a\mid d\), so the number of possible pairs is at most \(\tau(d)^2\). Thus
\[
|\mathcal T_1|
\le 2\sum_{d\le x^{0.245}}\tau(d)^2W(d)
\le 2\sum_{d\le x^{0.49}}\tau(d)^DW(d)
\ll_D\frac{x}{(\log x)^D}.
\tag{20}
\]

## 5.2. The \(R\)-term

Here
\[
\mathcal T_2
=
\sum_{s\in\mathcal S}
\sum_{\substack{a\le U\\b\le V}}
\varepsilon(s)\mu(a)\frac{\Lambda(b)}{\log x}
\sum_{\substack{dv\in I\\d=[s,ab]}}w_{dv}.
\tag{21}
\]
The correct row is
\[
\boxed{d=[s,ab],}
\]
not \([s,a,b]\), because the convolution condition is \(ab\mid h\), not merely \(a\mid h\) and \(b\mid h\).

By (14),
\[
d\le sab\le x^{0.005+0.24+0.24}=x^{0.485}<x^{0.49}.
\tag{22}
\]
Writing
\[
C_d=
\frac1{\log x}
\sum_{\substack{s\in\mathcal S,\ a\le U,\ b\le V\\[s,ab]=d}}
\varepsilon(s)\mu(a)\Lambda(b),
\]
we have
\[
\mathcal T_2=\sum_{d\le x^{0.485}}C_d
\sum_{\substack{v\\dv\in I}}w_{dv}.
\tag{23}
\]

If \([s,ab]=d\), then \(s\mid d\), \(a\mid d\), and \(b\mid d\). Hence there are at most \(\tau(d)^3\) possible triples. This bound has no dependence on \(k\): the restriction \(s\in\mathcal S\) only selects a subset of the divisors of \(d\). Also, for \(b\le V<x\),
\[
0\le\frac{\Lambda(b)}{\log x}\le1.
\]
Therefore
\[
|C_d|\le\tau(d)^3.
\tag{24}
\]
Using (16), (22), and (24),
\[
|\mathcal T_2|
\le\sum_{d\le x^{0.485}}\tau(d)^3W(d)
\le\sum_{d\le x^{0.49}}\tau(d)^DW(d)
\ll_D\frac{x}{(\log x)^D}.
\tag{25}
\]

---

# 6. The retained \(F\Lambda\) term

If \(F(h)\Lambda(h)\ne0\), then \(h=p^m\) for a prime \(p\), and \(F(h)=1\) forces \(p\le z\). Since \(h>x/2\) and eventually \(z<x/2\), one cannot have \(m=1\). Thus every nonzero term is a proper prime power.

The number of proper prime powers up to \(x\) is at most
\[
\sum_{2\le m\le \log_2x}x^{1/m}
\le x^{1/2}+(\log_2x)x^{1/3}
\ll x^{1/2}.
\]
Since \(\Lambda(h)/\log x\le1\), the pointwise estimate (3) gives
\[
|\mathcal P|
\ll x^{1/2}(\log x)^{L+2}
\ll_{A,L}\frac{x}{(\log x)^A}.
\tag{26}
\]

---

# 7. Conclusion

Combining (9), (12), (20), (25), and (26),
\[
\left|\sum_{h\in I}F(h)B(h)w_h\right|
\ll_{A,L}
\frac{x}{(\log x)^A}
+\frac{x}{(\log x)^D}
+\frac{x}{(\log x)^{A+2}}.
\]
Because \(D\ge A+2\), this is
\[
\left|\sum_{h\in I}F(h)B(h)w_h\right|
\ll_{A,L}\frac{x}{(\log x)^A}.
\]
Finally,
\[
F(h)=1\iff P^-(h)\le z,
\]
so
\[
\boxed{
\left|
\sum_{\substack{h\in I\\P^-(h)\le z}}
\frac{(\mu_{>U}*\Lambda_{>V}*1)(h)}{\log x}\,w_h
\right|
\ll_{A,L}\frac{x}{(\log x)^A}.
}
\]

# Self-audit

- **Quantifiers:** \(A\) is fixed first; then the integer Type I \(D\); then one fixed \(L\) supplied by the checked premise; then \(K\), \(c\), and the growing \(k\). No later change of \(L\) or \(Q\) occurs.
- **Symbol collision:** \(E=K\log(K/(4e))\) is distinct from the Type I exponent \(D\).
- **Bonferroni:** It is proved, not assumed. The raw tail gives the exact required exponent \(A+L+4\).
- **No prime-factor independence:** The reciprocal-product bound comes from expanding a power of \(\sum 1/p\); repeated-prime terms are simply discarded.
- **Exact signs:** The Vaughan identity is used pointwise before absolute values. No positivity of \(B\), \(w\), \(M\), or \(R\) is invoked.
- **Long rows:** The \(\mu_{>U}\)-convolution is handled by an exact identity and is never truncated or expanded into an uncontrolled Type II sum.
- **Rows:** The first row is \([s,a]\); the second is \([s,ab]\), not \([s,a,b]\).
- **Multiplicity:** The grouped coefficient in the second term is bounded by \(\tau(d)^3\), independent of \(k\).
- **Logarithm:** The normalized logarithm has endpoint at most \(1\) and total variation at most \(\log2/\log x\); partial summation contributes only an absolute factor \(2\).
- **Prime-power exception:** Keeping \(F\) on the direct \(\Lambda(h)\) term restricts it to proper prime powers, whose count is \(O(x^{1/2})\) without any prime number theorem.
- **Scope:** No arbitrary Type II estimate is used. Nothing is proved for the complementary product-rough sum \(P^-(h)>z\), and no new parameter or estimate is introduced for it.
