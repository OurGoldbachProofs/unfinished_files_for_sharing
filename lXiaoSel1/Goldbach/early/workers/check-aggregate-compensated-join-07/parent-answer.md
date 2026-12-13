## Checker verdict

**Conditional pass after two concrete repairs; no certification of \(S\).**

1. The algebra candidate’s unmarked cutoff replacement is essentially correct. The old \(B_{.24}\) theorem can be joined to the \(B_\kappa\) rough sum using only unmarked estimates and one fixed \(Q=W^L\). No marked \(B_{.24}\leftrightarrow B_\kappa\) comparison is needed.
2. The analytic candidate’s finite convolution reductions in §§10.1–10.5 are correct in substance:
   - the exact Vaughan identity is used before absolute values;
   - the logarithmic term is handled by partial summation;
   - the two-small-factor term uses \(\operatorname{lcm}(s,ab)\), not the insufficient \(\operatorname{lcm}(s,a,b)\);
   - the grouped divisor weights are fixed powers of \(\tau(d)\);
   - \(\Lambda(h)M(h)\) vanishes on primes and leaves only proper prime powers.
3. Section 10.6 is **not valid as written** because the displayed tail sums omit the essential qualifier “\(s\) squarefree.” The identity
   \[
   \tau(s)^r=2^{r\omega(s)}
   \]
   and the distinct-prime symmetric-sum argument apply only to squarefree \(s\). The asserted lcm-weighted estimates are also not proved there. A direct weighted tail proof below repairs this completely, without lcm estimates and without any factor depending on \(k\).
4. The algebra candidate contains two explicit wording errors:
   - \(M_J(h)\) **is** a pointwise lower bound for \(M(h)\) on the stated window; it is not a useful upper bound or uniform surrogate.
   - In the \(p^2\) discussion, the correct factorization is
     \[
     h=p^2=p\cdot p\cdot1,
     \]
     not \(p=p\cdot p\cdot1\).
   Neither error invalidates the formulas or AM.
5. After AM, the actual residual coefficient is
   \[
   1-M(h)=2-\frac{\tau(h)}2.
   \]
   It vanishes on distinct semiprimes; \(B_\kappa\) vanishes on primes; squareful \(z\)-rough terms are absolutely negligible by a fixed second divisor moment. The squarefree \(\omega(h)\ge3\) remainder remains signed and unpaid. No semiprime-subfamily cancellation, positive minorant, \(G(a)\), or numerical \(a\) follows.

I do not audit or endorse the analytic candidate’s proof of \(S\) or its ABL mapping; \(S\) is treated below as an explicit premise.

---

# 1. Joined conditional theorem

## 1.1. Premise \(S\)

Assume that for some fixed
\[
0<\eta<0.49
\]
the following holds for the same \(N,Q,b_h,w_h\): for every fixed \(C_0,R>0\), after taking \(L\) sufficiently large,
\[
\sum_{d\le x^\eta}\tau(d)^{C_0}
\sup_{H\subset I}
\left|
\sum_{\substack{h\in H\\d\mid h}}w_h\tau(h)
\right|
\ll_{C_0,R}\frac{x}{W^R}.
\tag{S}
\]
This is the only substantive marked analytic premise used here.

The allowed Type I estimate and the old small-factor theorem are also assumed.

## 1.2. Consistent parameter order

Fix a desired final logarithmic saving \(R>0\).

1. Choose fixed
   \[
   0<\kappa<\frac{\eta}{2},
   \qquad
   0<\epsilon<
   \min\left\{\eta-2\kappa,\frac1{100}\right\}.
   \]
   Then
   \[
   \epsilon+\kappa<\eta,\qquad
   \epsilon+2\kappa<\eta,
   \]
   and, for the old cutoff,
   \[
   \epsilon+0.24<0.49,\qquad
   \epsilon+0.48<0.49.
   \]

2. Take a fixed divisor exponent \(C_0=4\), which is enough for all grouped rows below. Choose the Type I exponent \(D\) sufficiently large compared with \(C_0,R\).

3. Choose one fixed \(L\) large enough for:
   - \(S\) at \((C_0,R+2)\);
   - Type I at the required divisor exponent;
   - the existing \(B_{.24}\) small-factor theorem at logarithmic saving \(R+2\).

   This fixes, once and for all,
   \[
   Q=W^L,\qquad b_h,\qquad w_h.
   \]

4. Choose \(K>4\) sufficiently large after \(L\), and put
   \[
   k=\left\lceil K\log W\right\rceil
   =\left\lceil K\log\log x\right\rceil.
   \]

5. Let \(c_{\rm old}>0\) be an admissible constant in the old small-factor theorem. Choose
   \[
   0<c<\min\left\{c_{\rm old},\frac{\epsilon}{2K},1\right\},
   \qquad
   z=x^{c/\log W}.
   \]
   Decreasing \(c\) is allowed by the old theorem without changing \(Q\). For large \(x\),
   \[
   z^k
   =\exp\left(\frac{ck}{W}\log x\right)
   \le x^{cK+O(c/\log W)}
   \le x^\epsilon.
   \tag{1}
   \]

Thus the order is
\[
D\longrightarrow L\longrightarrow K\longrightarrow c,
\]
with one and the same \(Q=W^L\).

---

# 2. Squarefree rough-inclusion tail

Define
\[
\mathcal S_{k,z}
=
\left\{
s:\ s\text{ squarefree},\ P^+(s)\le z,\ \omega(s)\le k
\right\},
\]
including \(s=1\), and
\[
\Phi_{k,z}(h)
=
\sum_{\substack{s\mid h\\s\in\mathcal S_{k,z}}}\mu(s).
\]
If \(\rho_z(h)=1_{P^-(h)>z}\), then
\[
\left|\Phi_{k,z}(h)-\rho_z(h)\right|
\le
\sum_{\substack{s\mid h\\s\text{ squarefree}\\P^+(s)\le z\\\omega(s)>k}}1.
\tag{2}
\]

For fixed \(j=1,2\), the required weighted tail satisfies
\[
\begin{aligned}
&\sum_{h\le x}\tau(h)^j
\sum_{\substack{s\mid h\\s\text{ squarefree}\\P^+(s)\le z\\\omega(s)>k}}1\\
&\le
\sum_{\substack{s\text{ squarefree}\\P^+(s)\le z\\\omega(s)>k}}
\tau(s)^j
\sum_{m\le x/s}\tau(m)^j\\
&\ll_j
xW^{2^j-1}
\sum_{\substack{s\text{ squarefree}\\P^+(s)\le z\\\omega(s)>k}}
\frac{2^{j\omega(s)}}s.
\end{aligned}
\tag{3}
\]
Here squarefreeness is essential, since it gives
\[
\tau(s)^j=2^{j\omega(s)}.
\]

For any fixed \(\lambda>1\),
\[
1_{\omega(s)>k}\le \lambda^{\omega(s)-k},
\]
and hence
\[
\begin{aligned}
\sum_{\substack{s\text{ squarefree}\\P^+(s)\le z\\\omega(s)>k}}
\frac{2^{j\omega(s)}}s
&\le
\lambda^{-k}
\prod_{p\le z}\left(1+\frac{2^j\lambda}{p}\right)\\
&\ll_{j,\lambda}
\lambda^{-k}(\log z)^{2^j\lambda}.
\end{aligned}
\tag{4}
\]
Since
\[
\log\log z=\log W+O_c(1),
\]
taking \(\lambda=K\) and \(k=\lceil K\log W\rceil\) gives
\[
(4)\ll_j
W^{-K\log K+2^jK+O_{j,K,c}(1)}.
\tag{5}
\]
Choosing \(K\) after \(L\) makes this smaller than any prescribed \(W^{-B}\). The argument is uniform in the growing \(k\), and no factor \(2^k\) or \(k!\) enters any physical multiplicity.

This single lemma handles both:

- the unmarked cutoff replacement, with \(j=1\);
- the marked \(S\Rightarrow AM\) tail, with \(j=2\).

---

# 3. Unmarked cutoff replacement

For \(t>0\), set \(v_t=x^t\) and
\[
\mathcal R_t
=
\mu_{\le v_t}*\log
-\mu_{\le v_t}*\Lambda_{\le v_t}*1
+\Lambda_{\le v_t}.
\]
The exact identity is
\[
\Lambda=W B_t+\mathcal R_t.
\tag{6}
\]

For \(h\in I\) and fixed \(t<1/2\), the stand-alone term vanishes:
\[
\Lambda_{\le v_t}(h)=0.
\]
Before taking absolute values, the exact difference is therefore
\[
\begin{aligned}
\sum_{h\in I}\rho_z(h)w_h\mathcal R_t(h)
={}&
\sum_{h\in I}\rho_z(h)w_h
\sum_{\substack{a\mid h\\a\le v_t}}
\mu(a)\log\frac ha\\
&-
\sum_{h\in I}\rho_z(h)w_h
\sum_{\substack{ab\mid h\\a,b\le v_t}}
\mu(a)\Lambda(b).
\end{aligned}
\tag{7}
\]
Moreover,
\[
|\mathcal R_t(h)|\ll W\tau(h).
\tag{8}
\]

## 3.1. Finite inclusion

Replacing \(\rho_z\) by \(\Phi_{k,z}\) in (7) produces:

### Logarithmic term

For fixed \(s,a\), put
\[
d_1=\operatorname{lcm}(s,a).
\]
Then
\[
s\mid h,\ a\mid h\quad\Longleftrightarrow\quad d_1\mid h,
\]
and
\[
d_1\le sa\le x^{\epsilon+t}.
\]
For fixed \(d_1\), the number of pairs \((s,a)\) is at most
\[
\tau(d_1)^2,
\]
because both \(s\) and \(a\) divide \(d_1\). There is no factor depending on \(k\).

For fixed \(a,d_1\), partial summation gives
\[
\left|
\sum_{\substack{h\in I\\d_1\mid h}}
w_h\log\frac ha
\right|
\ll
W\sup_{H\subset I}
\left|
\sum_{\substack{h\in H\\d_1\mid h}}w_h
\right|.
\tag{9}
\]
Thus the grouped logarithmic row is bounded by Type I.

If one instead expands \(\log=\Lambda*1\), the physical divisibility condition is
\[
s\mid h,\quad ab\mid h,
\]
hence the correct modulus is
\[
\operatorname{lcm}(s,ab),
\]
not \(\operatorname{lcm}(s,a,b)\).

### Two-small-factor term

For fixed \(s,a,b\), put
\[
d_2=\operatorname{lcm}(s,ab).
\]
Then
\[
d_2\le sab\le x^{\epsilon+2t}.
\]
For fixed \(d_2\), \(s\mid d_2\) and \(ab\mid d_2\). The weighted multiplicity is bounded by
\[
\begin{aligned}
\sum_{\substack{s\mid d_2\\ab\mid d_2}}\Lambda(b)
&\le
\tau(d_2)
\sum_{b\mid d_2}\Lambda(b)\tau(d_2/b)\\
&\le
\tau(d_2)^2\log d_2
\ll W\tau(d_2)^2.
\end{aligned}
\tag{10}
\]
Again Type I applies, with no \(k\)-dependent multiplicity.

The rough-truncation error is bounded by (3) with \(j=1\), (8), and \(|w_h|\ll W^{L+2}\). Consequently, for \(t=\kappa\) and also for \(t=.24\),
\[
\sum_{\substack{h\in I\\P^-(h)>z}}w_h\Lambda(h)
=
W\sum_{\substack{h\in I\\P^-(h)>z}}w_hB_t(h)
+O_R\!\left(\frac{x}{W^R}\right).
\tag{11}
\]

## 3.2. Global \(B_{.24}\) relation

No sieve is needed for the global relation. The logarithmic term is handled directly by partial summation with modulus \(a\le x^{.24}\). In the two-small-factor term, the exact condition is \(ab\mid h\), so one may group by \(d=ab\le x^{.48}\), not by \(\operatorname{lcm}(a,b)\). Hence Type I gives
\[
\sum_{h\in I}w_h\Lambda(h)
=
W\sum_{h\in I}w_hB_{.24}(h)
+O_R\!\left(\frac{x}{W^R}\right).
\tag{12}
\]

The old small-factor theorem, at saving \(R+2\), gives
\[
W\sum_{\substack{h\in I\\P^-(h)\le z}}w_hB_{.24}(h)
\ll_R\frac{x}{W^R}.
\tag{13}
\]
Combining (11)–(13),
\[
\boxed{
\sum_{h\in I}w_h\Lambda(h)
=
W\sum_{\substack{h\in I\\P^-(h)>z}}w_hB_\kappa(h)
+O_R\!\left(\frac{x}{W^R}\right).
}
\tag{14}
\]

This is the correct old-\(.24\) join. It uses only unmarked cutoff replacements. No marked comparison
\[
B_{.24}\longleftrightarrow B_\kappa
\]
is asserted or needed.

---

# 4. From \(S\) to AM

Set
\[
M(h)=\frac{\tau(h)-2}{2}.
\]
From \(S\) and Type I,
\[
\sum_{d\le x^\eta}\tau(d)^C
\sup_{H\subset I}
\left|
\sum_{\substack{h\in H\\d\mid h}}w_hM(h)
\right|
\ll_{C,R}\frac{x}{W^R}.
\tag{15}
\]
Indeed,
\[
w_hM(h)=\frac12w_h\tau(h)-w_h,
\]
and the two terms are controlled by \(S\) and Type I respectively.

Use the exact identity
\[
WB_\kappa
=
\Lambda-\mu_{\le v}*\log
+\mu_{\le v}*\Lambda_{\le v}*1
-\Lambda_{\le v},
\qquad v=x^\kappa.
\tag{16}
\]
The last term is zero on \(I\).

## 4.1. The \(\Lambda M\) term

If \(\Lambda(h)\ne0\), then \(h=p^j\). For \(j=1\),
\[
M(p)=0.
\]
For \(j\ge2\),
\[
M(p^j)=\frac{j-1}{2}.
\]
Thus only proper prime powers remain. Counting integer bases, without any prime-density input,
\[
\sum_{j\ge2}x^{1/j}\ll \sqrt x\,\log x.
\]
Therefore
\[
\frac1W
\sum_{\substack{h\in I\\P^-(h)>z}}
w_h\Lambda(h)M(h)
\ll
x^{1/2}W^{L+O(1)}
\ll_R\frac{x}{W^R}.
\tag{17}
\]

## 4.2. Finite marked logarithmic term

After inserting \(\Phi_{k,z}\), the term is
\[
-\frac1W
\sum_{s\in\mathcal S_{k,z}}\mu(s)
\sum_{a\le v}\mu(a)
\sum_{\substack{h\in I\\d_1\mid h}}
w_hM(h)\log\frac ha,
\qquad
d_1=\operatorname{lcm}(s,a).
\]
Since
\[
d_1\le x^{\epsilon+\kappa}<x^\eta,
\]
and the fixed-\(d_1\) multiplicity is at most \(\tau(d_1)^2\), partial summation and (15) give the required saving.

## 4.3. Finite marked two-small-factor term

The term is
\[
\frac1W
\sum_{s\in\mathcal S_{k,z}}\mu(s)
\sum_{\substack{a,b\le v}}
\mu(a)\Lambda(b)
\sum_{\substack{h\in I\\d_2\mid h}}w_hM(h),
\qquad
d_2=\operatorname{lcm}(s,ab).
\]
Here
\[
d_2\le x^{\epsilon+2\kappa}<x^\eta.
\]
The weighted fixed-\(d_2\) multiplicity is bounded by
\[
\tau(d_2)^2\log d_2\ll W\tau(d_2)^2.
\]
The \(1/W\) normalization absorbs this logarithm, and (15) applies. Again the correct lcm is \(\operatorname{lcm}(s,ab)\), not \(\operatorname{lcm}(s,a,b)\).

## 4.4. Marked rough tail

Let
\[
\mathcal R_\kappa
=
\mu_{\le v}*\log
-\mu_{\le v}*\Lambda_{\le v}*1
+\Lambda_{\le v}.
\]
On \(I\),
\[
|\mathcal R_\kappa(h)|\ll W\tau(h),
\qquad
|M(h)|\le\tau(h).
\]
Therefore the error from replacing \(\rho_z\) by \(\Phi_{k,z}\) in the two marked convolution terms is
\[
\begin{aligned}
&\ll
\frac1W
\sum_{h\in I}|w_hM(h)\mathcal R_\kappa(h)|
\sum_{\substack{s\mid h\\s\text{ squarefree}\\P^+(s)\le z\\\omega(s)>k}}1\\
&\ll
W^{L+2}
\sum_{h\le x}\tau(h)^2
\sum_{\substack{s\mid h\\s\text{ squarefree}\\P^+(s)\le z\\\omega(s)>k}}1.
\end{aligned}
\]
By (3)–(5) with \(j=2\), this is
\[
\ll xW^{L+O(1)-B}
\]
for any prescribed fixed \(B\), after choosing \(K\). Thus it is \(O_R(x/W^R)\).

Combining §§4.1–4.4 proves
\[
\boxed{
\sum_{\substack{h\in I\\P^-(h)>z}}
w_hB_\kappa(h)M(h)
\ll_R\frac{x}{W^R}.
}
\tag{AM}
\]

This conclusion is conditional on \(S\), not an independent certification of \(S\).

---

# 5. The actual compensated residual

Let
\[
\mathcal T_z
=
\sum_{\substack{h\in I\\P^-(h)>z}}w_h\Lambda(h).
\]
By the unmarked cutoff replacement and AM,
\[
\begin{aligned}
\mathcal T_z
&=
W\sum_{\rho_z(h)=1}w_hB_\kappa(h)+O_R(x/W^R)\\
&=
W\sum_{\rho_z(h)=1}w_hB_\kappa(h)M(h)\\
&\quad+
W\sum_{\rho_z(h)=1}w_hB_\kappa(h)(1-M(h))
+O_R(x/W^R).
\end{aligned}
\]
Hence
\[
\boxed{
\mathcal T_z
=
W\sum_{\substack{h\in I\\P^-(h)>z}}
w_hB_\kappa(h)
\left(2-\frac{\tau(h)}2\right)
+O_R\!\left(\frac{x}{W^R}\right).
}
\tag{18}
\]
Using the old-\(.24\) join, the same right side equals the original all-\(h\) signed target
\[
\sum_{h\in I}w_h\Lambda(h)
\]
up to the same error.

This is the actual remaining coefficient. It is not \(1-M(h)\) with any further marker, and it is not a positive minorant.

---

# 6. Pointwise audit

For \(h\in I\), \(h>v=x^\kappa\).

| \(h\) | \(M(h)\) | \(WB_\kappa(h)\) |
|---|---:|---:|
| \(p\) | \(0\) | \(0\) |
| \(pq,\ p\ne q\) | \(1\) | \(-\mathbf1_{p>v}\mathbf1_{q>v}(\log p+\log q)\) |
| \(p^2\) | \(1/2\) | \(-\mathbf1_{p>v}\log p\) |
| \(p^j\) | \((j-1)/2\) | \(-\mathbf1_{p>v}(j-1)\log p\) |
| \(pqr\), distinct | \(3\) | formula below |
| \(pq^2,\ p\ne q\) | \(2\) | formula below |

For \(pqr\), define
\[
F(u,w)
=
-\mathbf1_{u>v}
-\mathbf1_{w>v}
+\mathbf1_{uw>v}.
\]
Then
\[
\begin{aligned}
WB_\kappa(pqr)
={}&
\mathbf1_{p>v}\log p\,F(q,r)\\
&+\mathbf1_{q>v}\log q\,F(p,r)\\
&+\mathbf1_{r>v}\log r\,F(p,q).
\end{aligned}
\tag{19}
\]

For \(pq^2\),
\[
\begin{aligned}
WB_\kappa(pq^2)
={}&-\mathbf1_{p>v}\mathbf1_{q>v}\log p\\
&+\mathbf1_{q>v}\log q
\left(
-\mathbf1_{p>v}
-\mathbf1_{q>v}
+\mathbf1_{pq>v}
\right)\\
&-\mathbf1_{p>v}\mathbf1_{q^2>v}\log q.
\end{aligned}
\tag{20}
\]

For squarefree
\[
h=p_1\cdots p_r,
\]
the exact ordered expansion is
\[
\boxed{
WB_\kappa(h)
=
\sum_{\substack{1\le i\le r\\p_i>v}}
\log p_i
\sum_{\substack{S\subseteq [r]\setminus\{i\}\\
\prod_{j\in S}p_j>v}}
(-1)^{|S|}.
}
\tag{21}
\]
Here the distinguished \(\Lambda\)-factor is \(p_i\), the \(\mu\)-factor is the product indexed by \(S\), and the remaining factor is the untwisted \(1\)-factor. There is no division by two.

If every \(p_i>v\) and \(r\ge2\), the inner sum is \(-1\), so
\[
WB_\kappa(h)=-\log h.
\]
This simplification cannot be imposed globally: roughness only gives \(p_i>z\), while \(v=x^\kappa\) is much larger than \(z\) for large \(x\).

The candidate’s \(p^2\) formula is correct; only its displayed factorization is mistyped. The correct statement is
\[
p^2=p\cdot p\cdot1.
\]

---

# 7. Squareful removal and the squarefree higher-factor remainder

Since
\[
|WB_\kappa(h)|
\le
\sum_{a\mid h}\sum_{b\mid h/a}\Lambda(b)
=
\sum_{a\mid h}\log\frac ha
\ll W\tau(h),
\]
we have
\[
|B_\kappa(h)|\ll\tau(h).
\tag{22}
\]
Also
\[
\left|2-\frac{\tau(h)}2\right|\ll\tau(h).
\]

If a \(z\)-rough \(h\) is not squarefree, then \(p^2\mid h\) for some \(p>z\). Writing \(h=p^2m\),
\[
\tau(p^2m)\le3\tau(m),
\]
and therefore
\[
\begin{aligned}
&W\sum_{\substack{h\in I,\ P^-(h)>z\\h\text{ not squarefree}}}
\left|w_hB_\kappa(h)\left(2-\frac{\tau(h)}2\right)\right|\\
&\ll
W^{L+3}
\sum_{p>z}\sum_{m\le x/p^2}\tau(m)^2\\
&\ll
xW^{L+6}\sum_{p>z}\frac1{p^2}
\ll
\frac{xW^{L+6}}z.
\end{aligned}
\tag{23}
\]
Here
\[
\frac1z=\exp\left(-\frac{cW}{\log W}\right)
\ll_R W^{-R}
\]
for every fixed \(R\). No unspecified \(x^{o(1)}\) factor has been inserted.

For squarefree \(h=p_1\cdots p_r\),
\[
2-\frac{\tau(h)}2
=
2-2^{r-1}.
\]
Thus:

- \(r=1\): coefficient \(1\), but \(B_\kappa(p)=0\);
- \(r=2\): coefficient \(0\), so distinct semiprimes vanish;
- \(r\ge3\): a nonzero signed higher-factor coefficient remains.

Consequently the actual reduced residual is
\[
\boxed{
\begin{aligned}
\sum_{h\in I}w_h\Lambda(h)
={}&
\sum_{\substack{h\in I,\ P^-(h)>z\\
h=p_1\cdots p_r\ {\rm squarefree}\\r\ge3}}
w_h\bigl(2-2^{r-1}\bigr)\\
&\quad\times
\sum_{\substack{1\le i\le r\\p_i>v}}
\log p_i
\sum_{\substack{S\subseteq[r]\setminus\{i\}\\
\prod_{j\in S}p_j>v}}
(-1)^{|S|}
+O_R\!\left(\frac{x}{W^R}\right).
\end{aligned}
}
\tag{24}
\]
The same formula holds with the left side replaced by the rough target \(\mathcal T_z\).

This is an exact reduction. It is not a positive minorant.

---

# 8. Correction of the \(M_J\) claim

Let
\[
J=(x^{.49},x^{.495}],
\qquad
M_J(h)=\#\{q\mid h:q\in J\}.
\]
For sufficiently large \(x\),
\[
x^{.495}<\sqrt{x/2}\le\sqrt h.
\]
Thus every divisor counted by \(M_J\) is a nontrivial divisor strictly below \(\sqrt h\). Since \(M(h)\) counts the lower member of every nontrivial factor pair, with half weight for the square-root divisor, one has pointwise
\[
\boxed{M_J(h)\le M(h).}
\tag{25}
\]
So the algebra candidate’s sentence “\(M_J\) is not a lower bound” is false.

What fails is the converse or any uniform comparability. The candidate’s examples illustrate this correctly:

- \(990133=877\cdot1129\), and
  \[
  877\in J,\qquad M_J(990133)=1=M(990133).
  \]
- \(988667=773\cdot1279\), and
  \[
  773<x^{.49},\qquad1279>x^{.495},
  \]
  so
  \[
  M_J(988667)=0<1=M(988667).
  \]

Thus \(M_J\) is a lower bound but not a surrogate. Even a pointwise lower bound gives no implication for signed sums, because \(w_h\), \(\mu\)-factors and the Vaughan decomposition are signed. This is not a refutation of AM.

---

# 9. Minimal two-short-convolution formulation

The exact high/low Vaughan split is
\[
\Lambda
=
\Lambda_{\le v}
+\mu_{\le v}*\Lambda_{>v}*1
+\mu_{>v}*\Lambda_{>v}*1.
\]
On \(I\), the first term vanishes. Define
\[
\mathcal U_M
=
\sum_{\substack{h\in I\\P^-(h)>z}}
w_hM(h)
\sum_{\substack{ab\mid h\\a\le v,\ b>v}}
\mu(a)\Lambda(b),
\]
and
\[
\mathcal V_M
=
\sum_{\substack{h\in I\\P^-(h)>z}}
w_hM(h)
\sum_{\substack{ab\mid h\\a>v,\ b>v}}
\mu(a)\Lambda(b).
\]
Then
\[
\mathcal V_M
=
W\sum_{\substack{h\in I\\P^-(h)>z}}
w_hM(h)B_\kappa(h),
\]
and exactly
\[
\mathcal V_M
=
\sum_{\substack{h\in I\\P^-(h)>z}}
w_hM(h)\Lambda(h)-\mathcal U_M.
\tag{26}
\]
Moreover,
\[
\mathcal U_M
=
\sum_{\rho_z(h)=1}w_hM(h)
\left[
\sum_{\substack{a\mid h\\a\le v}}\mu(a)\log\frac ha
-
\sum_{\substack{ab\mid h\\a,b\le v}}\mu(a)\Lambda(b)
\right].
\tag{27}
\]
So an estimate for these two genuine short convolutions, together with the elementary proper-prime-power bound for \(\Lambda M\), is sufficient for AM. The signs \(\mu(a)\) are part of the expressions. No arbitrary Type II coefficient has been introduced.

---

# 10. Error and parameter ledger

| Item | Bound or constraint |
|---|---|
| Unmarked rough tail | \(xW^{L+O(1)-B}\), \(j=1\) |
| Marked rough tail | \(xW^{L+O(1)-B}\), \(j=2\) |
| Marked logarithmic lcm | \(\operatorname{lcm}(s,a)\le x^{\epsilon+\kappa}<x^\eta\) |
| Marked two-factor lcm | \(\operatorname{lcm}(s,ab)\le x^{\epsilon+2\kappa}<x^\eta\) |
| Old \(.24\) logarithmic lcm | \(\operatorname{lcm}(s,a)\le x^{\epsilon+.24}<x^{.49}\) |
| Old \(.24\) two-factor lcm | \(\operatorname{lcm}(s,ab)\le x^{\epsilon+.48}<x^{.49}\) |
| Fixed log multiplicity | \(\le\tau(d)^2\) |
| Fixed two-factor multiplicity | \(\ll W\tau(d)^2\) |
| \(\Lambda M\) term | \(x^{1/2}W^{L+O(1)}\) |
| Squareful residual | \(xW^{L+O(1)}/z\) |
| \(z^k\) | \(\le x^\epsilon\) |
| \(Q\) | One fixed \(W^L\) throughout |

The squarefree qualifier is mandatory in every tail sum over \(s\). The lcm multiplicities contain no factor depending on \(k\).

A short hand check is consistent with the formulas. For \(N=400\), \(x=200\), \(\kappa=.2\), \(v\approx2.885\), \(z=2.5\):
\[
\begin{array}{c|c|c}
h&M(h)&WB_\kappa(h)\\ \hline
101&0&0\\
143=11\cdot13&1&-\log143\\
121=11^2&1/2&-\log11\\
125=5^3&1&-2\log5\\
105=3\cdot5\cdot7&3&-\log105\\
147=3\cdot7^2&2&-\log147.
\end{array}
\]
These are only pointwise factorizations; they say nothing about the unknown signed \(w_h\)-sums.

## Remaining obligation

The unpaid object is precisely the signed squarefree \(\omega(h)\ge3\) sum in (24). Neither \(S\), AM, Type I, nor the old \(B_{.24}\) small-factor theorem bounds that remainder. Its vanishing on semiprimes is an exact coefficient identity, not a proof that the semiprime subfamily has small signed mass. No conclusion about \(G(a)\) or any numerical \(a\) follows.
