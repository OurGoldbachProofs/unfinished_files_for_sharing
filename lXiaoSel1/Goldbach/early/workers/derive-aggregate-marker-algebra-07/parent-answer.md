## Verdict

The unmarked change of cutoff is valid: for every fixed \(A>0\) and fixed \(0<\kappa<.24\), one can choose the parameters in the order
\[
D\ \longrightarrow\ L\ \longrightarrow\ K\ \longrightarrow\ c
\]
and obtain
\[
\sum_{\substack{h\in I\\P^-(h)>z}}w_h\Lambda(h)
=
W\sum_{\substack{h\in I\\P^-(h)>z}}w_hB_\kappa(h)
+O_A\!\left(\frac{x}{W^A}\right).
\]
The old \(B_{.24}\) small-factor theorem then gives the corresponding unmarked all-\(h\) join. The logarithmic convolution must be treated by partial summation, while the stand-alone \(\Lambda_{\le v}(h)\) term is identically zero on \(I\).

The analogous marked comparison does **not** follow from the stated Type I input: inserting \(M(h)\) produces divisor-weighted sums for which the allowed unweighted interval estimate is inapplicable. A balanced-divisor short-convolution estimate is missing.

Assuming (AM) controls only the \(M\)-marked aggregate. It does not by itself isolate distinct semiprimes. Repeated-prime terms can, however, be removed absolutely with a genuine log-saving estimate. No conclusion about \(G(a)\) follows.

---

# 1. The unmarked \(B_\kappa\) replacement

Put
\[
\rho_z(h)=1_{P^-(h)>z},\qquad v=x^\kappa,
\]
and, for \(t>0\),
\[
R_t(h)
=
(\mu_{\le x^t}*\log)(h)
-(\mu_{\le x^t}*\Lambda_{\le x^t}*1)(h)
+\Lambda_{\le x^t}(h).
\]
The supplied identity is exactly
\[
\Lambda(h)=WB_t(h)+R_t(h). \tag{1}
\]

Since \(\log=\Lambda*1\), it also has the useful equivalent form
\[
R_t
=
\mu_{\le x^t}*\Lambda_{>x^t}*1+\Lambda_{\le x^t},
\]
and hence
\[
\Lambda
=
\mu_{>x^t}*\Lambda_{>x^t}*1
+\mu_{\le x^t}*\Lambda_{>x^t}*1
+\Lambda_{\le x^t}. \tag{2}
\]

For \(h\in I=(x/2,x]\), and for every fixed \(t<.5\),
\[
h>x/2>x^t
\]
for all sufficiently large \(x\). Therefore the stand-alone function \(\Lambda_{\le x^t}(h)\) vanishes. This does not apply to the convolution
\(\mu_{\le x^t}*\Lambda_{\le x^t}*1\).

Thus the exact difference, before any absolute values, is
\[
\begin{aligned}
&\sum_{h\in I}\rho_z(h)w_h\Lambda(h)
-
W\sum_{h\in I}\rho_z(h)w_hB_\kappa(h)
\\
&=
\sum_{h\in I}\rho_z(h)w_h
\sum_{\substack{a\mid h\\a\le v}}\mu(a)\log\frac ha
\\
&\quad-
\sum_{h\in I}\rho_z(h)w_h
\sum_{\substack{ab\mid h\\a\le v,\ b\le v}}
\mu(a)\Lambda(b)
+
\sum_{h\in I}\rho_z(h)w_h\Lambda_{\le v}(h),
\end{aligned} \tag{3}
\]
and the last sum is exactly zero. Notice that the logarithmic factor in the first line is essential.

## 1.1. Bonferroni approximation

Let
\[
\mathcal S_{k,z}
=
\left\{
s:\ s\ \text{squarefree},\ p\mid s\Rightarrow p\le z,\ \omega(s)\le k
\right\},
\]
and
\[
\eta_{k,z}(h)=\sum_{\substack{s\mid h\\s\in\mathcal S_{k,z}}}\mu(s).
\]
If
\[
r=\#\{p\le z:p\mid h\},
\]
then
\[
\eta_{k,z}(h)=\sum_{j=0}^{\min(k,r)}(-1)^j\binom rj.
\]
Consequently,
\[
\eta_{k,z}(h)=\rho_z(h)
\]
if \(r\le k\), while for \(r>k\),
\[
|\eta_{k,z}(h)-\rho_z(h)|
\le
\sum_{\substack{s\mid h\\p\mid s\Rightarrow p\le z\\\omega(s)>k}}1. \tag{4}
\]

Every \(s\in\mathcal S_{k,z}\) satisfies
\[
s\le z^k. \tag{5}
\]

Choose later
\[
k=\lfloor K\log W\rfloor=\lfloor K\log\log x\rfloor.
\]
If
\[
z=x^{c/\log W},
\]
then
\[
\log(z^k)\le cKW+O\!\left(\frac{cW}{\log W}\right).
\]
Thus choosing \(cK<\epsilon\) gives
\[
z^k\le x^\epsilon. \tag{6}
\]

## 1.2. The truncation error

On \(I\), using \(\sum_{b\mid n}\Lambda(b)=\log n\),
\[
\begin{aligned}
|R_t(h)|
&\le
\sum_{a\mid h}\log\frac ha
+
\sum_{a\mid h}\sum_{b\mid h/a}\Lambda(b)
\\
&\ll W\tau(h). \tag{7}
\end{aligned}
\]
Therefore, by (4), the error caused by replacing \(\rho_z\) by \(\eta_{k,z}\) is at most
\[
\ll W^{L+3}
\sum_{h\in I}\tau(h)
\sum_{\substack{s\mid h\\p\mid s\Rightarrow p\le z\\\omega(s)>k}}1. \tag{8}
\]
Using \(\tau(sm)\le\tau(s)\tau(m)\) and the standard fixed divisor moment,
\[
\sum_{m\le y}\tau(m)\ll y\log(2y),
\]
the sum in (8) is
\[
\ll xW
\sum_{\substack{s\ \mathrm{sqfree}\\p\mid s\Rightarrow p\le z\\\omega(s)>k}}
\frac{2^{\omega(s)}}s. \tag{9}
\]

For a fixed \(\lambda>1\),
\[
1_{\omega(s)>k}\le \lambda^{\omega(s)-k},
\]
so
\[
\sum_{\substack{s\ \mathrm{sqfree}\\p\mid s\Rightarrow p\le z\\\omega(s)>k}}
\frac{2^{\omega(s)}}s
\le
\lambda^{-k}\prod_{p\le z}\left(1+\frac{2\lambda}{p}\right).
\]
The elementary prime reciprocal bound
\[
\sum_{p\le z}\frac1p\ll\log\log z
\]
gives
\[
\prod_{p\le z}\left(1+\frac{2\lambda}{p}\right)
\ll_\lambda(\log z)^{2\lambda}.
\]
Taking \(\lambda=K\), \(k=K\log W+O(1)\), and observing that
\[
\log\log z=\log W+O_c(\log\log W),
\]
the bound is
\[
\ll W^{-K\log K+2K+o(1)}. \tag{10}
\]
Thus, after \(L\) has been fixed, \(K\) may be chosen so large that (8) is
\[
\ll_A x/W^A.
\]
The estimate is uniform in the admissible \(k\): no factor \(2^k\) enters the later lcm multiplicities.

## 1.3. The two lcm sums

After replacing \(\rho_z\) by \(\eta_{k,z}\), the logarithmic term in (3) is
\[
\begin{aligned}
E_{\log}
&=
\sum_{s\in\mathcal S_{k,z}}\mu(s)
\sum_{a\le v}\mu(a)
\sum_{\substack{h\in I\\s\mid h,\ a\mid h}}
w_h\log\frac ha
\\
&=
\sum_{s\in\mathcal S_{k,z}}\mu(s)
\sum_{a\le v}\mu(a)
\sum_{\substack{m\ge1\\r m\in I}}
w_{rm}\log\frac{rm}{a},
\qquad r=\operatorname{lcm}(s,a). \tag{11}
\end{aligned}
\]
For fixed \(s,a\), partial summation in \(m\) gives
\[
\left|
\sum_{\substack{m\ge1\\rm\in I}}
w_{rm}\log\frac{rm}{a}
\right|
\ll W
\sup_{\mathcal J}
\left|
\sum_{\substack{m\in\mathcal J\\rm\in I}}w_{rm}
\right|. \tag{12}
\]
For fixed \(r\), every pair in (11) satisfies \(s\mid r\) and \(a\mid r\), so the number of pairs is at most
\[
\tau(r)^2.
\]
Moreover, by (5)–(6),
\[
r\le sa\le x^{\epsilon+\kappa}<x^{.49}. \tag{13}
\]
Hence the allowed Type I estimate, with divisor exponent at least \(2\), bounds (11) by
\[
\ll W\sum_{r\le x^{\epsilon+\kappa}}\tau(r)^2
\sup_{\mathcal J}\left|\sum_{rm\in I,\ m\in\mathcal J}w_{rm}\right|. \tag{14}
\]

The second convolution is
\[
\begin{aligned}
E_{\le}
&=
\sum_{s\in\mathcal S_{k,z}}\mu(s)
\sum_{a\le v}\mu(a)
\sum_{b\le v}\Lambda(b)
\sum_{\substack{h\in I\\s\mid h,\ ab\mid h}}w_h
\\
&=
\sum_{s\in\mathcal S_{k,z}}\mu(s)
\sum_{a,b\le v}\mu(a)\Lambda(b)
\sum_{\substack{m\ge1\\rm\in I}}w_{rm},
\qquad r=\operatorname{lcm}(s,ab). \tag{15}
\end{aligned}
\]
Here
\[
r\le sab\le x^{\epsilon+2\kappa}<x^{.49}. \tag{16}
\]
For fixed \(r\), the actual \(\Lambda\)-weight contributes
\[
\begin{aligned}
\sum_{\substack{a,b\\ab\mid r}}\Lambda(b)
&=
\sum_{b\mid r}\Lambda(b)\tau(r/b)
\\
&\le \tau(r)\sum_{b\mid r}\Lambda(b)
=\tau(r)\log r.
\end{aligned}
\]
There are at most \(\tau(r)\) possible \(s\mid r\). Thus the total fixed-\(r\) multiplicity is at most
\[
\tau(r)^2\log r\ll W\tau(r)^2. \tag{17}
\]
This again reduces directly to the allowed Type I estimate. No factor depending on \(k\) has been introduced.

Combining (8)–(17), for any required \(A\),
\[
\sum_{h\in I}\rho_z(h)w_hR_\kappa(h)
\ll_A \frac{x}{W^A}. \tag{18}
\]
Therefore
\[
\boxed{
\sum_{\substack{h\in I\\P^-(h)>z}}w_h\Lambda(h)
=
W\sum_{\substack{h\in I\\P^-(h)>z}}w_hB_\kappa(h)
+O_A\!\left(\frac{x}{W^A}\right).
} \tag{19}
\]

## 1.4. Parameter order

For completeness, the quantifiers are as follows.

1. Fix \(A>0\), \(0<\kappa<.24\), and \(0<\epsilon<.01\). Then
   \[
   2\kappa+\epsilon<.49.
   \]

2. Choose a Type I exponent, say
   \[
   D=A+4.
   \]

3. Choose \(L=L(D)\) sufficiently large for the Type I estimate and for the existing small-factor theorem. This fixes once and for all
   \[
   Q=W^L
   \]
   and therefore fixes the same \(b_h,w_h\).

4. Choose \(K\), depending on \(A,L,\kappa,\epsilon\), so large that
   \[
   K\log K-2K
   \]
   exceeds the fixed logarithmic loss in the Bonferroni tail.

5. Choose \(c>0\) so small that
   \[
   cK<\epsilon
   \]
   and so that the existing small-factor theorem is valid. Decreasing \(c\) does not change \(Q\).

Then (19) holds for all sufficiently large \(x=N/2\).

## 1.5. The unmarked \(B_{.24}\) join

The same proof applies with \(t=.24\), because
\[
\epsilon+2(.24)<.49.
\]
Thus
\[
\sum_{\rho_z(h)=1}w_h\Lambda(h)
=
W\sum_{\rho_z(h)=1}w_hB_{.24}(h)+O_A(x/W^A). \tag{20}
\]
Globally, no sieve is needed at \(t=.24\):
\[
\sum_{h\in I}w_h\Lambda(h)
=
W\sum_{h\in I}w_hB_{.24}(h)+O_A(x/W^A), \tag{21}
\]
since the two remaining convolution factors have product at most \(x^{.48}\).

The existing small-factor theorem gives
\[
\sum_{\substack{h\in I\\P^-(h)\le z}}w_hB_{.24}(h)
\ll_A x/W^{A+1}.
\]
Combining this with (20)–(21) gives the unmarked aggregate relation
\[
\boxed{
\sum_{h\in I}w_h\Lambda(h)
=
W\sum_{\substack{h\in I\\P^-(h)>z}}w_hB_\kappa(h)
+O_A\!\left(\frac{x}{W^A}\right).
} \tag{22}
\]

This is the only use made of the old \(.24\) cutoff.

## 1.6. Why the marked comparison is different

For a marker \(M\), the analogue of (11) contains
\[
\sum_{m:\,rm\in I}w_{rm}M(rm)\log\frac{rm}{a}, \tag{23}
\]
and the analogue of (15) contains
\[
\sum_{m:\,rm\in I}w_{rm}M(rm). \tag{24}
\]
The allowed Type I estimate controls only unweighted sums over intervals in \(m\). It does not control (23)–(24).

Expanding
\[
M(h)=\frac12\sum_{q\mid h}1-1
\]
introduces a further divisor \(q\), leading to
\[
\operatorname{lcm}(s,a,q)
\quad\text{and}\quad
\operatorname{lcm}(s,ab,q).
\]
These are Type I terms only while the lcm remains below \(x^{.49}\). The balanced divisor range near \(x^{1/2}\) is not covered. Nor may one replace \(M(rm)\) by \(x^{o(1)}\): that loses the requested arbitrary logarithmic saving.

Thus a claimed marked comparison
\[
\sum_{\rho_z(h)=1}w_hM(h)B_{.24}(h)
\approx
\sum_{\rho_z(h)=1}w_hM(h)B_\kappa(h)
\]
requires an additional marked short-convolution estimate. It is not a consequence of the stated inputs.

---

# 2. Consequences of the assumed marked estimate

Let
\[
\mathcal T_z
=
\sum_{\substack{h\in I\\P^-(h)>z}}w_h\Lambda(h).
\]
The exact replacement is
\[
\begin{aligned}
\mathcal T_z
={}&
W\sum_{\rho_z(h)=1}w_hB_\kappa(h)M(h)
\\
&+
W\sum_{\rho_z(h)=1}w_hB_\kappa(h)(1-M(h))
\\
&+
\sum_{\rho_z(h)=1}w_hR_\kappa(h). \tag{25}
\end{aligned}
\]
By part 1, the last line is \(O_A(x/W^A)\). If (AM) is assumed at exponent \(A+1\), then
\[
\boxed{
\mathcal T_z
=
W\sum_{\rho_z(h)=1}w_hB_\kappa(h)(1-M(h))
+O_A\!\left(\frac{x}{W^A}\right).
} \tag{26}
\]
Using the unmarked \(.24\) join, the same formula holds with \(\mathcal T_z\) replaced by the all-\(h\) target
\[
\sum_{h\in I}w_h\Lambda(h).
\]

## 2.1. Pointwise values

For \(h\in I\), note that \(h>x/2>v\).

### Prime \(h=p\)

\[
M(p)=\frac{2-2}{2}=0,
\qquad
WB_\kappa(p)=0.
\]

Indeed, no factorization \(p=abc\) has both \(a,b>v\).

### Two distinct primes \(h=pq\)

\[
M(pq)=\frac{4-2}{2}=1,
\]
and
\[
WB_\kappa(pq)
=
-\mathbf 1_{p>v}\mathbf 1_{q>v}(\log p+\log q).
\]
Thus
\[
WB_\kappa(pq)=
\begin{cases}
-\log(pq),&p,q>v,\\
0,&\min(p,q)\le v.
\end{cases}
\]

### \(h=p^2\)

\[
M(p^2)=\frac{3-2}{2}=\frac12.
\]
The only admissible convolution factorization is
\[
p=p\cdot p\cdot1
\]
when \(p>v\), so
\[
WB_\kappa(p^2)=-\mathbf 1_{p>v}\log p.
\]

### \(h=p^j\)

\[
M(p^j)=\frac{j-1}{2}.
\]
Since \(\mu(p^r)\ne0\) only for \(r=0,1\), the only possible \(\mu\)-factor is \(a=p\). Hence
\[
WB_\kappa(p^j)
=
-\mathbf 1_{p>v}\sum_{\beta=1}^{j-1}\log p
=
-\mathbf 1_{p>v}(j-1)\log p. \tag{27}
\]

### \(h=pqr\), three distinct primes

Define
\[
F(u,w)
=
-\mathbf 1_{u>v}
-\mathbf 1_{w>v}
+\mathbf 1_{uw>v}.
\]
Then
\[
\begin{aligned}
WB_\kappa(pqr)
={}&
\mathbf 1_{p>v}\log p\,F(q,r)
\\
&+\mathbf 1_{q>v}\log q\,F(p,r)
\\
&+\mathbf 1_{r>v}\log r\,F(p,q).
\end{aligned} \tag{28}
\]
If all three primes exceed \(v\), each \(F\) equals \(-1\), and therefore
\[
WB_\kappa(pqr)=-\log(pqr).
\]
The marker is
\[
M(pqr)=\frac{8-2}{2}=3.
\]

### Squareful mixed \(h=pq^2\), \(p\ne q\)

The possible squarefree \(\mu\)-factors are \(p,q,pq\), while the possible \(\Lambda\)-factors are \(p,q,q^2\). Thus
\[
\begin{aligned}
WB_\kappa(pq^2)
={}&
-\mathbf 1_{p>v}\mathbf 1_{q>v}\log p
\\
&+\mathbf 1_{q>v}\log q
\left(
-\mathbf 1_{p>v}
-\mathbf 1_{q>v}
+\mathbf 1_{pq>v}
\right)
\\
&-\mathbf 1_{p>v}\mathbf 1_{q^2>v}\log q.
\end{aligned} \tag{29}
\]
If \(p,q>v\), this simplifies to
\[
WB_\kappa(pq^2)=-\log p-2\log q=-\log h.
\]
Also
\[
M(pq^2)=\frac{(1+1)(2+1)-2}{2}=2.
\]

### General squarefree \(h\)

Let
\[
h=p_1\cdots p_r
\]
with distinct primes. Then
\[
M(h)=2^{r-1}-1, \tag{30}
\]
and the exact ordered convolution expansion is
\[
\boxed{
WB_\kappa(h)
=
\sum_{\substack{1\le i\le r\\p_i>v}}
\log p_i
\sum_{\substack{S\subseteq [r]\setminus\{i\}\\
\prod_{j\in S}p_j>v}}
(-1)^{|S|}.
} \tag{31}
\]
The empty product is \(1\), so it never satisfies \(1>v\).

If all \(p_i>v\) and \(r\ge2\), then for each \(i\),
\[
\sum_{\varnothing\ne S\subseteq[r]\setminus\{i\}}(-1)^{|S|}
=-1,
\]
and hence
\[
WB_\kappa(h)=-\log h. \tag{32}
\]
For \(r=1\), the sum is empty and \(WB_\kappa(p)=0\).

The orientations in (31) are ordered:

- \(p_i\) is the distinguished \(\Lambda\)-factor \(b\);
- \(S\) is the distinguished \(\mu\)-factor \(a\);
- its complement is the untwisted \(1\)-factor \(c\).

There is no division by two. By contrast, \(M(h)\) counts nontrivial unordered divisor pairs, with half weight for the diagonal square-root pair.

## 2.2. Removal of repeated-prime terms

The pointwise bound
\[
|WB_\kappa(h)|
\le
\sum_{a\mid h}\sum_{b\mid h/a}\Lambda(b)
\le \tau(h)W
\]
gives
\[
|B_\kappa(h)|\le \tau(h). \tag{33}
\]
Also
\[
|M(h)|\le \tau(h),\qquad |1-M(h)|\le 1+\tau(h).
\]
If \(h\) is \(z\)-rough and not squarefree, then \(p^2\mid h\) for some prime \(p>z\). Therefore
\[
\begin{aligned}
&\sum_{\substack{h\in I,\ P^-(h)>z\\h\ \mathrm{not\ squarefree}}}
|w_hB_\kappa(h)M(h)|
\\
&\ll
W^{L+2}
\sum_{p>z}\sum_{m\le x/p^2}\tau(p^2m)^2
\\
&\ll
W^{L+2}
\sum_{p>z}\sum_{m\le x/p^2}\tau(m)^2
\\
&\ll
xW^{L+5}\sum_{p>z}\frac1{p^2}
\ll \frac{xW^{L+5}}z. \tag{34}
\end{aligned}
\]
Here \(\tau(p^2m)\le3\tau(m)\) and
\[
\sum_{m\le y}\tau(m)^2\ll y(\log(2y))^3.
\]
No unspecified \(x^{o(1)}\) factor is present. Since
\[
\frac1z=\exp\!\left(-\frac{cW}{\log W}\right),
\]
the bound (34) is smaller than \(x/W^A\) for every fixed \(A,L,c>0\), once \(x\) is sufficiently large. The same argument removes repeated-prime terms from the residual \(1-M\) in (26).

## 2.3. What does and does not follow for semiprimes

After removing repeated primes, the marked sum is
\[
\sum_{\substack{h\in I,\ P^-(h)>z\\h\ \mathrm{squarefree}}}
w_hB_\kappa(h)(2^{\omega(h)-1}-1).
\]
For a distinct semiprime, \(2^{\omega(h)-1}-1=1\). Thus the squarefree marked sum is
\[
\sum_{\substack{h=pq\\P^-(pq)>z}}w_hB_\kappa(pq)
+
\sum_{\substack{h\ \mathrm{squarefree}\\\omega(h)\ge3}}
w_hB_\kappa(h)\bigl(2^{\omega(h)-1}-1\bigr). \tag{35}
\]
A bound for the total in (35) does not bound the first sum: the second sum is signed and may cancel it.

Equivalently, in (26), the coefficient \(1-M(h)\) is zero on distinct semiprimes. That only says that their \(B_\kappa\)-contribution lies entirely in the marked aggregate. It does **not** say that the semiprime subfamily has small signed mass. One would need either:

- a separate estimate for the \(\omega(h)\ge3\) remainder in (35), or
- a marker which is exactly \(1\) on semiprimes and zero on all other squarefree products.

Neither is supplied. No arbitrary \(\mu\)-weight or arbitrary pair coefficient may be inserted to manufacture such an isolation.

If one restricts to squarefree products with at least three primes, the surviving exact integrand is
\[
\frac{w_h}{W}
\bigl(2^{r-1}-1\bigr)
\sum_{\substack{i\\p_i>v}}\log p_i
\sum_{\substack{S\subseteq[r]\setminus\{i\}\\\prod_{j\in S}p_j>v}}
(-1)^{|S|}. \tag{36}
\]
If all \(p_i>v\), this becomes
\[
-\frac{w_h\log h}{W}\bigl(2^{r-1}-1\bigr).
\]
The residual coefficient in (26) is
\[
1-M(h)=2-2^{r-1}. \tag{37}
\]

---

# 3. The analytic input still required

The exact two-convolution form of the Vaughan split is
\[
\Lambda(h)
=
\Lambda_{\le v}(h)
+
(\mu_{\le v}*\Lambda_{>v}*1)(h)
+
(\mu_{>v}*\Lambda_{>v}*1)(h). \tag{38}
\]
On \(I\), the first term is zero. Define
\[
\mathcal U_M
=
\sum_{\substack{h\in I\\P^-(h)>z}}
w_hM(h)
\sum_{\substack{abc=h\\a\le v,\ b>v}}
\mu(a)\Lambda(b), \tag{39}
\]
and
\[
\mathcal V_M
=
\sum_{\substack{h\in I\\P^-(h)>z}}
w_hM(h)
\sum_{\substack{abc=h\\a>v,\ b>v}}
\mu(a)\Lambda(b). \tag{40}
\]
Then
\[
\mathcal V_M=W\sum_{\rho_z(h)=1}w_hB_\kappa(h)M(h),
\]
and (38) gives the exact identity
\[
\boxed{
\mathcal V_M
=
\sum_{\rho_z(h)=1}w_h\Lambda(h)M(h)
-
\mathcal U_M.
} \tag{41}
\]

Thus a minimal independent sufficient input for (AM) is a logarithmic-saving estimate for the genuine marked short convolution \(\mathcal U_M\). The \(\Lambda M\) term is elementary.

Indeed, \(\Lambda(h)M(h)\ne0\) only when \(h=p^j\). For \(j=1\), \(M(p)=0\), while for \(j\ge2\),
\[
\Lambda(p^j)M(p^j)=\frac{j-1}{2}\log p.
\]
Ignoring primality,
\[
\begin{aligned}
\left|
\sum_{\rho_z(h)=1}w_h\Lambda(h)M(h)
\right|
&\ll
W^{L+3}\sum_{j\ge2}j\,x^{1/j}
\\
&\ll W^{L+5}x^{1/2}
\ll_A \frac{x}{W^A}. \tag{42}
\end{aligned}
\]
Therefore, if for every required \(R\),
\[
\mathcal U_M\ll_R\frac{x}{W^R}, \tag{43}
\]
then (41) proves (AM).

Equivalently, without combining the logarithmic terms, the supplied identity gives
\[
W\mathcal A_M
=
P_M-\mathcal C_{\log}+\mathcal C_{\le}, \tag{44}
\]
where
\[
\mathcal C_{\log}
=
\sum_{\rho_z(h)=1}w_hM(h)
\sum_{\substack{a\mid h\\a\le v}}\mu(a)\log\frac ha,
\]
and
\[
\mathcal C_{\le}
=
\sum_{\rho_z(h)=1}w_hM(h)
\sum_{\substack{ab\mid h\\a,b\le v}}\mu(a)\Lambda(b).
\]
Bounds for these two marked short-factor sums are also sufficient. Their difference is exactly \(\mathcal U_M\), because
\[
\log\frac ha=\sum_{b\mid h/a}\Lambda(b).
\]

## 3.1. The divisor marker creates the missing terms

For any fixed arithmetic function \(F\),
\[
\sum_h w_hM(h)F(h)
=
\frac12
\sum_{q\ge1}
\sum_{\substack{h\\q\mid h}}w_hF(h)
-
\sum_h w_hF(h). \tag{45}
\]
After Bonferroni insertion, the two nontrivial marked families are therefore
\[
\sum_{s\in\mathcal S_{k,z}}\mu(s)
\sum_q
\sum_{a\le v}\mu(a)
\sum_{\substack{h\in I\\
\operatorname{lcm}(s,a,q)\mid h}}
w_h\log\frac ha, \tag{46}
\]
and
\[
\sum_{s\in\mathcal S_{k,z}}\mu(s)
\sum_q
\sum_{a,b\le v}\mu(a)\Lambda(b)
\sum_{\substack{h\in I\\
\operatorname{lcm}(s,ab,q)\mid h}}
w_h. \tag{47}
\]
These are the two genuine divisor-weighted short convolutions generated by the marker. The Type I estimate applies only when the relevant lcm is at most \(x^{.49}\). For example,
\[
\operatorname{lcm}(s,a,q)\le x^{\epsilon+\kappa}q,
\]
so the safe range is
\[
q\le x^{.49-\kappa-\epsilon},
\]
and similarly the second family is safe for
\[
q\le x^{.49-2\kappa-\epsilon}.
\]
Because the smaller member of a divisor pair is at most \(\sqrt h\le x^{1/2}\), a narrow balanced range remains. It is not covered by the allowed Type I estimate.

The signs
\[
\mu(s)\mu(a),\qquad \mu(s)\mu(a)\Lambda(b)
\]
are part of the sums. Replacing them by absolute values would produce a different, stronger Type II problem. No such estimate is available.

## 3.2. The \(M_J\) precursor

Let
\[
J=(x^{.49},x^{.495}],\qquad
M_J(h)=\#\{q\mid h:q\in J\}.
\]
For large \(x\), every \(q\in J\) is below \(\sqrt h\), since
\[
x^{.495}<\sqrt{x/2}.
\]
Thus \(M_J\) counts only one narrow slice of the nontrivial factor pairs counted by \(M\).

A concrete semiprime example can be checked by hand. Take \(x=10^6\). Then
\[
x^{.49}=10^{2.94}\approx870.96,\qquad
x^{.495}=10^{2.97}\approx933.25.
\]

- \(877\) and \(1129\) are prime, and
  \[
  877\cdot1129=990133\in(500000,10^6].
  \]
  Its divisors are \(1,877,1129,990133\), so
  \[
  M_J(990133)=1,\qquad M(990133)=1.
  \]

- \(773\) and \(1279\) are prime, and
  \[
  773\cdot1279=988667\in(500000,10^6].
  \]
  Here \(773<870.96\) and \(1279>933.25\), so
  \[
  M_J(988667)=0,\qquad M(988667)=1.
  \]

Thus \(M_J\) is not a lower bound or surrogate for \(M\): it misses semiprimes whose factor pair is unbalanced. An estimate for an \(M_J\)-marked sum does not automatically estimate the global \(M\)-marked sum.

Finally, positivity of \(\tau\), \(M\), or \(M_J\) does not make the signed estimate positive. It only expands the sum over more factorizations. The quantities
\[
w_{abc}\mu(a)\Lambda(b)
\]
remain signed. Neither a “cone” of divisor pairs nor positivity of the marker supplies cancellation or an estimate for the resulting short interval sums. ABL’s unweighted first moment therefore does not prove (AM).

---

# Index ledger

| Symbol | Role | Range/constraint |
|---|---|---|
| \(d\) | divisor in the definition of \(b_h\) | \(d\le Q=W^L,\ (d,N)=1\) |
| \(h\) | target integer | \(h\in I=(x/2,x]\) |
| \(s\) | Bonferroni squarefree divisor | \(z\)-smooth, \(\omega(s)\le k\), \(s\le z^k\) |
| \(a\) | \(\mu\)-convolution factor | \(a\le v\) in remainders; \(a>v\) in \(B_\kappa\) |
| \(b\) | \(\Lambda\)-convolution factor | \(b\le v\) or \(b>v\), according to the term |
| \(c\) | untwisted \(1\)-factor | unrestricted |
| \(r\) | Type I lcm factor | \(\operatorname{lcm}(s,a)\) or \(\operatorname{lcm}(s,ab)\) |
| \(q\) | divisor introduced by \(M\) or \(M_J\) | unrestricted for \(\tau\); \(q\in J\) for \(M_J\) |
| \(p_i\) | distinct prime factors in pointwise tests | \(h=\prod p_i\) |
| \(m\) | remaining Type I cofactor | \(h=rm\) |
| \(\kappa\) | fixed \(B\)-cutoff exponent | \(0<\kappa<.24\) |
| \(\epsilon\) | sieve-support exponent | \(0<\epsilon<.01\), \(2\kappa+\epsilon<.49\) |

---

# Logarithmic parameter ledger

\[
W=\log x,\qquad z=x^{c/\log W},\qquad Q=W^L.
\]

1. \(A,\kappa,\epsilon\) are fixed first.
2. Choose the Type I exponent \(D=D(A)\).
3. Choose \(L=L(D)\), fixing one \(Q=W^L\).
4. Choose \(K\) to absorb the fixed \(W^{L+O(1)}\) loss in the Bonferroni tail, and set
   \[
   k=\lfloor K\log W\rfloor=\lfloor K\log\log x\rfloor.
   \]
5. Choose \(c>0\) last so that
   \[
   cK<\epsilon
   \]
   and so that the existing small-factor theorem applies.
6. Then
   \[
   s\le z^k\le x^\epsilon,
   \quad
   \operatorname{lcm}(s,a)\le x^{\epsilon+\kappa}<x^{.49},
   \quad
   \operatorname{lcm}(s,ab)\le x^{\epsilon+2\kappa}<x^{.49}.
   \]

---

# Hand factorization sanity check

Take \(N=400\), \(x=200\), \(\kappa=.2\), and \(z=2.5\). Then
\[
I=(100,200],\qquad v=200^{1/5}\approx2.885,
\]
so every prime \(\ge3\) exceeds \(v\). All the following \(h\) are \(z\)-rough.

- \(101\) is prime:
  \[
  M(101)=0,\qquad WB_\kappa(101)=0.
  \]

- \(143=11\cdot13\):
  \[
  M(143)=1,\qquad WB_\kappa(143)=-\log143.
  \]

- \(121=11^2\):
  \[
  M(121)=\frac12,\qquad WB_\kappa(121)=-\log11.
  \]

- \(125=5^3\):
  \[
  M(125)=1,\qquad WB_\kappa(125)=-2\log5.
  \]

- \(105=3\cdot5\cdot7\):
  \[
  M(105)=3,\qquad WB_\kappa(105)=-(\log3+\log5+\log7)=-\log105.
  \]

- \(147=3\cdot7^2\):
  \[
  M(147)=2,\qquad WB_\kappa(147)=-\log3-2\log7=-\log147.
  \]

With \(W=\log200\approx5.2983\), the corresponding normalized values are approximately
\[
B_\kappa(143)\approx-.937,\quad
B_\kappa(121)\approx-.453,\quad
B_\kappa(125)\approx-.608,
\]
\[
B_\kappa(105)\approx-.879,\quad
B_\kappa(147)\approx-.942.
\]

These checks agree with the ordered factorizations in (27)–(32). They say nothing about the unknown signed sums over \(w_h\), and no conclusion about \(G(a)\) is drawn.
