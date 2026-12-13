## Verdict

**PASS with repairs for the stated nonzero arithmetic packet.**

- The proposed rectangle-lattice estimate (3) is **false**; the supplied example is decisive.
- The author’s proof of the averaged lemma therefore fails as written.
- The shorter direct argument—fiber multiplicity times an unsquared tuple count—does prove the required averaged lemma, with no rectangle-lattice input.
- The gcd-layer and \(f\)-divisor arguments then give exactly
  \[
  \sum_z\sum_{u\ne0}\operatorname{bcount}(z,\nu u)^2
  \ll_\epsilon x^\epsilon
  \left(1+\frac HS\right)(HS)^2\frac F\nu.
  \]
- The W4 correction is valid: after squaring, the \(c\)-coprimality is a condition on \(z=s_1s_2\), hence belongs in the outer kernel. No Möbius pull-out is needed.
- The proof does **not** automatically control the actual \(y=0\) diagonal. The author’s all-\(y\) coefficient-norm claim must therefore be restricted to the nonzero packet unless a separate zero-diagonal estimate is supplied.

---

## 1. The rectangle estimate (3) is false

Take
\[
r=3M+1,\qquad t=2M+1,\qquad H=\lfloor M^{1/3}\rfloor,
\]
and \(I=J=[-H,H]\cap\mathbb Z\). First,
\[
2r-3t=2(3M+1)-3(2M+1)=-1,
\]
so \((r,t)=1\).

In (3), take \(a=r\) and \(b=-t\). For every \(x=y=q\in I\),
\[
ax+by=rq-tq=(r-t)q=Mq\equiv0\pmod M.
\]
Thus the left side is at least
\[
2H+1\asymp M^{1/3}.
\]

The claimed right side is
\[
\frac{(2H+1)^2}{M}
+\frac{2H+1}{2M+1}
+\frac{2H+1}{3M+1}
+1
=O(1).
\]
Indeed, the three nonconstant terms are respectively
\[
O(M^{-1/3}),\qquad O(M^{-2/3}),\qquad O(M^{-2/3}).
\]
Hence no universal implied constant can make (3) true.

Deleting \((0,0)\) does not help: there remain \(2H\) points \(x=y\ne0\), and their linear-form values are \(Mx\ne0\). Thus the reflection/nonzero-value discussion cannot rescue (3).

This invalidates the author’s proof of Lemma 2, but it does not by itself contradict the averaged estimate.

---

## 2. Direct proof of the required averaged lemma

Let
\[
\mathcal I_U=[U,2U)\cap\mathbb N,\qquad U\ge \frac12,
\]
and define
\[
A_{r,t}(\ell)
=
\#\{(h_1,h_2)\in\mathbb Z^2:
0<|h_1|,|h_2|\le H,\ rh_1-th_2=\ell\}.
\]

We claim
\[
\sum_{\substack{r,t\in\mathcal I_U\\(r,t)=1}}
\sum_{\substack{\ell\ne0\\M\mid\ell}}
A_{r,t}(\ell)^2
\ll_\epsilon x^\epsilon
\frac{U^2H^2+UH^3}{M},                                      \tag{2'}
\]
provided the relevant parameters are polynomially bounded.

### 2.1. Uniform fiber multiplicity

Fix coprime \(r,t\) and \(\ell\). If \((h_1,h_2)\) and \((h_1',h_2')\) are two solutions, then
\[
r(h_1-h_1')=t(h_2-h_2').
\]
Since \((r,t)=1\),
\[
h_1-h_1'=jt,\qquad h_2-h_2'=jr
\]
for a unique \(j\in\mathbb Z\).

Fixing one solution, all possible \(h_1\)-coordinates form an arithmetic progression of spacing \(t\) inside \([-H,H]\). Ignoring the deletion of \(0\) can only increase the count, so
\[
A_{r,t}(\ell)\le 1+\frac{2H}{t}\ll 1+\frac HU,
\]
because \(t\ge U\). Therefore
\[
\max_{r,t,\ell}A_{r,t}(\ell)\ll 1+\frac HU.                     \tag{2.1}
\]

No symmetry of the signed support is needed here; deleting \(h_i=0\) only decreases the fiber.

### 2.2. The unsquared tuple count

Let
\[
T(U,H,M)
=
\sum_{\substack{r,t\in\mathcal I_U\\(r,t)=1}}
\sum_{\substack{\ell\ne0\\M\mid\ell}}A_{r,t}(\ell).
\]
We may drop the coprimality and the restrictions on \(t,h_2\) when proving an upper bound.

Every valid tuple determines
\[
\ell=rh_1-th_2.
\]
Choose first:

1. \(r\in\mathcal I_U\): since \(U\ge1/2\),
   \[
   \#\mathcal I_U\ll U+1\ll U.
   \]
2. \(h_1\) with \(0<|h_1|\le H\): \(O(H)\) choices. If \(H<1\), the sum is empty.
3. A nonzero multiple \(\ell\) of \(M\) with
   \[
   |\ell|<4UH.
   \]
   The number of signed nonzero multiples is at most
   \[
   2\left\lfloor\frac{4UH}{M}\right\rfloor
   \le \frac{8UH}{M}.                                      \tag{2.2}
   \]
   There is no \(+1\): these are nonzero multiples in an interval centered at the origin. In particular, if \(M>4UH\), there are none.

For fixed \(r,h_1,\ell\), put
\[
N=rh_1-\ell.
\]
The remaining equation is
\[
th_2=N.
\]
If \(N=0\), there is no valid solution because \(t>0\) and \(h_2\ne0\). If \(N\ne0\), the number of integer factor pairs with \(t>0\) is at most
\[
\tau(|N|).
\]
There is no extra factor \(2\): once \(N\) and the positive divisor \(t\) are fixed, the sign of \(h_2=N/t\) is fixed.

Moreover,
\[
0<|N|\le |rh_1|+|\ell|<6UH.
\]
Thus \(\tau(|N|)\ll_\epsilon x^\epsilon\) on polynomial support. Consequently,
\[
T(U,H,M)
\ll_\epsilon
x^\epsilon
\cdot U\cdot H\cdot\frac{UH}{M}
=
x^\epsilon\frac{U^2H^2}{M}.                                \tag{2.3}
\]

This enumeration is injective at the tuple level: every tuple gives its unique \((r,h_1,\ell)\), and then its unique factor pair \((t,h_2)\). No \(t\)-variable has been discarded without being paid for.

### 2.3. Squaring by the fiber maximum

Using (2.1) and (2.3),
\[
\begin{aligned}
\sum_{r,t}\sum_{\ell\ne0,M\mid\ell}A_{r,t}(\ell)^2
&\le
\left(\max_{r,t,\ell}A_{r,t}(\ell)\right)
T(U,H,M)\\
&\ll_\epsilon
x^\epsilon\left(1+\frac HU\right)\frac{U^2H^2}{M}\\
&\ll_\epsilon
x^\epsilon\frac{U^2H^2+UH^3}{M}.
\end{aligned}
\]
This proves (2′), without any rectangle-lattice estimate.

The endpoints are harmless:

- If \(H<1\), there are no admissible \(h_i\).
- If \(U<1/2\), the positive-integer interval is empty; in the gcd application one always has \(U=S/g\ge1/2\) under closed endpoints and \(U>1/2\) under half-open endpoints.
- Signed \(h_i\) and signed \(\ell\) are included.
- The only no-\(+1\) multiple count is (2.2), where the interval is centered at zero.

---

## 3. Reduction of `bcount` to the averaged lemma

For positive \(s_1,s_2\), put
\[
A_{s_1,s_2}(k)
=
\#\{(h_1,h_2):0<|h_i|\le H,\ h_1s_1-h_2s_2=k\}.
\]
For \(y\ne0\),
\[
\operatorname{bcount}(z,y)
=
\sum_{\substack{s_1s_2=z\\s_i\sim S}}
\sum_{\substack{fk=y\\F\le |f|<2F}}
A_{s_1,s_2}(k).
\]
There are at most \(\tau(z)\) positive factorizations \(s_1s_2=z\), and at most \(2\tau(|y|)\) signed factorizations \(fk=y\). Hence Cauchy gives
\[
\operatorname{bcount}(z,y)^2
\le
2\tau(z)\tau(|y|)
\sum_{\substack{s_1s_2=z}}
\sum_{\substack{fk=y}}
A_{s_1,s_2}(k)^2.                                      \tag{3.1}
\]

Summing over \(z\) and \(u\ne0\), the variables \(z,u\) are recovered uniquely from \(s_1,s_2,f,k\), so
\[
\sum_z\sum_{u\ne0}\operatorname{bcount}(z,\nu u)^2
\ll_\epsilon x^\epsilon
\sum_{s_1,s_2\sim S}
\sum_{f\sim F}
\sum_{\substack{k\ne0\\\nu\mid fk}}
A_{s_1,s_2}(k)^2.                                      \tag{3.2}
\]

The support is
\[
|h_1s_1-h_2s_2|
\le H(s_1+s_2)<4HS,
\]
and therefore
\[
|y|<8FHS.                                                \tag{3.3}
\]
Thus if \(\nu\ge8FHS\), the left side is zero because \(u\ne0\) implies
\[
|\nu u|\ge\nu\ge8FHS.
\]
It remains to consider \(\nu<8FHS\), so \(\nu\), and hence all divisor factors below, are polynomially bounded.

---

## 4. Gcd layers

Let
\[
g=(s_1,s_2),\qquad s_1=gr,\qquad s_2=gt,\qquad (r,t)=1.
\]
Then
\[
U=\frac Sg,\qquad U\le r,t<2U.
\]
Since \(s_i<2S\), one has \(g<2S\), hence \(U>1/2\).

Write
\[
k=g\ell,\qquad \ell=rh_1-th_2.
\]
For a fixed integer \(n\ge1\), let
\[
\delta=(g,n),\qquad M=\frac n\delta.
\]
Then
\[
n\mid g\ell
\iff
M\mid\ell.
\]
Also \(k\ne0\iff\ell\ne0\). Applying (2′) gives
\[
\begin{aligned}
\sum_{\substack{s_1,s_2\sim S\\(s_1,s_2)=g}}
\sum_{\substack{k\ne0\\n\mid k}}
A_{s_1,s_2}(k)^2
&\ll_\epsilon
x^\epsilon\frac{U^2H^2+UH^3}{M}\\
&=
x^\epsilon\frac{\delta}{n}
\left(\frac{H^2S^2}{g^2}+\frac{H^3S}{g}\right).       \tag{4.1}
\end{aligned}
\]

Now use
\[
(g,n)=\sum_{\substack{d\mid n\\d\mid g}}\varphi(d).
\]
For the \(g^{-2}\)-part,
\[
\begin{aligned}
\sum_{g<2S}\frac{(g,n)}{g^2}
&=
\sum_{d\mid n}\frac{\varphi(d)}{d^2}
\sum_{m<2S/d}\frac1{m^2}\\
&\ll
\sum_{d\mid n}\frac1d
\ll \tau(n).
\end{aligned}
\]
For the \(g^{-1}\)-part,
\[
\begin{aligned}
\sum_{g<2S}\frac{(g,n)}g
&=
\sum_{d\mid n}\frac{\varphi(d)}d
\sum_{m<2S/d}\frac1m\\
&\ll
\tau(n)\bigl(1+\log(2S+2)\bigr).
\end{aligned}
\]
Both are \(x^\epsilon\) on polynomial support. Therefore
\[
\sum_{s_1,s_2\sim S}
\sum_{\substack{k\ne0\\n\mid k}}
A_{s_1,s_2}(k)^2
\ll_\epsilon
x^\epsilon\frac{H^2S^2+H^3S}{n}.                           \tag{4.2}
\]

The ordered nature of \((s_1,s_2)\) is retained: the lemma sums ordered coprime pairs \((r,t)\).

---

## 5. Paying the \(1/\nu\) factor

To avoid confusing this divisor variable with the W4 kernel modulus \(c\), write
\[
q=(|f|,\nu),\qquad n=\frac{\nu}{q}.
\]
Then
\[
\nu\mid fk
\iff
n\mid k,
\]
because \((|f|/q,n)=1\).

The number of signed \(f\) with \(F\le|f|<2F\) and \(q\mid f\) is
\[
\ll \frac Fq.
\]
Indeed, the number of positive multiples in \([F,2F)\) is at most \(F/q+1\). If it is nonzero, then \(q<2F\), so \(1\ll F/q\). The signed count only contributes a fixed factor \(2\).

Using (4.2), and overcounting by all \(q\mid\nu\) with \(q\mid f\),
\[
\begin{aligned}
\sum_{f\sim F}
\sum_{\substack{k\ne0\\\nu\mid fk}}
A_{s_1,s_2}(k)^2
&\ll_\epsilon
x^\epsilon
\sum_{q\mid\nu}
\frac Fq
\frac{H^2S^2+H^3S}{\nu/q}\\
&\ll_\epsilon
x^\epsilon\tau(\nu)
\frac F\nu(H^2S^2+H^3S).
\end{aligned}
\]
Since only \(\nu<8FHS\) needs consideration, \(\tau(\nu)\ll_\epsilon x^\epsilon\). Thus
\[
\boxed{
\sum_z\sum_{u\ne0}\operatorname{bcount}(z,\nu u)^2
\ll_\epsilon
x^\epsilon
\frac F\nu(H^2S^2+H^3S)
=
x^\epsilon
\left(1+\frac HS\right)(HS)^2\frac F\nu.
}
\]

The two terms are structurally natural: for \(U=M=1\), the equation \(h_1-h_2=\ell\) has fibers of size comparable to \(H\), giving an \(H^3\) collision scale; when \(H\ll U\), fibers are essentially singleton and the unsquared count gives the \(U^2H^2/M\) scale.

---

## 6. W4: the \(c\)-coprimality belongs to the kernel

Suppose opening the W4 square gives two factors
\[
1_{(s_1,ac)=1}1_{(s_2,ac)=1}.
\]
Then, prime by prime,
\[
\begin{aligned}
1_{(s_1,ac)=1}1_{(s_2,ac)=1}
&=
1_{(s_1s_2,ac)=1}\\
&=
1_{(z,ac)=1}\\
&=
1_{(z,a)=1}1_{(z,c)=1},
\qquad z=s_1s_2.                                      \tag{6.1}
\end{aligned}
\]
No assumption \((a,c)=1\) is needed. If the displayed W4 variable \(s\) is already the product \(s_1s_2\), the first equality is simply tautological.

The stated kernel has
\[
(c,bz)=1.
\]
This already implies
\[
(c,z)=1.
\]
Consequently the \(1_{(z,c)=1}\) factor in (6.1) may remain in—or be regarded as redundant in—the outer kernel. The beta coefficient needs only the factor
\[
1_{(z,a)=1}.
\]

Schematically, one may form
\[
\beta_{a,\boldsymbol\lambda}(y,z)
=
\sum_{\substack{s_1s_2=z\\
f(h_1s_1-h_2s_2)=y}}
\boldsymbol\lambda(s_1,s_2,h_1,h_2,f)\,
1_{(z,a)=1},
\]
where the original coefficients are one-bounded. The relevant kernel phase is
\[
e\!\left(
\frac{a\,y\,\overline{bz}^{\, (c)}}{c}
\right),
\qquad y=f(h_1s_1-h_2s_2),
\]
and it is defined precisely on
\[
(c,bz)=1.
\]
Thus the phase depends only on \(y,z,b,c\), not on the individual factorization \(z=s_1s_2\). It can therefore be grouped outside beta. A minus sign is handled by conjugating the bounded coefficients; an inverse/index rename remains entirely in the kernel.

In particular:

- no \(c\)-dependent coefficient enters beta;
- no Möbius label \(d\mid ac\) is needed;
- no inverse is evaluated at a nonunit argument;
- no later Poisson frequency is inserted into beta.

The Möbius identity
\[
1_{(s,ac)=1}
=
\sum_{\substack{d\mid s\\d\mid ac}}\mu(d)
\]
is itself valid. However, the author’s proposed pull-out is unnecessary. Moreover, after any reindexing such as \(c=d_0c_0\), the inverse must be recomputed modulo the new modulus and the support condition \((c,bz)=1\) must be retained. The author’s short discussion does not establish that bookkeeping. The exact product-indicator move avoids the issue altogether.

There is also no \(\tau(ac)\) cost in the corrected argument.

---

## 7. The actual \(y=0\) diagonal is separate

The counting argument above uses \(k\ne0\), equivalently \(y\ne0\). At \(y=0\), because \(f\ne0\), one has
\[
h_1s_1-h_2s_2=0.
\]
This is not a “nonzero multiple of \(M\)” and cannot be inserted into the preceding tuple count.

The phase itself is harmless at \(y=0\), since it is \(1\), but the arithmetic multiplicity is different. A bounded-coefficient example shows why the author’s all-\(y\) extension is not automatic: take \(S=H=1\), so \(s_1=s_2=1\), and choose all coefficients equal to \(1\). Then \(h_1=h_2=\pm1\) gives two \(h\)-tuples, while there are \(O(F)\) signed \(f\)'s, so a counting beta can have
\[
\beta(0,1)\asymp F,
\qquad
|\beta(0,1)|^2\asymp F^2.
\]
The nonzero-packet scale at \(S=H=1\) is only \(O_\epsilon(x^\epsilon F)\). Thus an all-\(y\) norm requires a separate zero-diagonal argument or an explicit convention that beta excludes \(y=0\).

This does not affect the requested \(u\ne0\) estimate.

---

## 8. Exact independence and cost ledger

### Independence

- **Summed inside beta:** \(s_1,s_2,h_1,h_2,f\), producing
  \[
  z=s_1s_2,\qquad y=f(h_1s_1-h_2s_2).
  \]
- **Allowed beta labels:** \(a\), through \(1_{(z,a)=1}\), and any original fixed bounded-coefficient labels.
- **Retained in the outer kernel:** \(b,c\), the condition \((c,bz)=1\), the redundant condition \((z,c)=1\), the inverse \(\overline{bz}^{\, (c)}\), the additive phase, and any later Poisson frequency.
- **Not present in beta:** the W4 modulus \(c\), \(b\), any inverse modulo \(c\), or the norm frequency \(\nu\).
- **Arithmetic-only divisor labels:** \(\delta=(g,n)\) and \(q=(|f|,\nu)\). These are introduced only to bound `bcount`; they are not beta coefficients. In particular, \(q\) is not the W4 kernel modulus.

### Divisor and logarithmic costs

The complete list is:

1. Cauchy:
   \[
   \tau(z)\tau(|y|).
   \]
2. Direct unsquared count:
   \[
   \tau(|rh_1-k|),\qquad |rh_1-k|<6UH.
   \]
3. Gcd-layer sums:
   \[
   \tau(n)\bigl(1+\log(2S+2)\bigr).
   \]
4. The \(f\)-divisor sum:
   \[
   \tau(\nu).
   \]

All are \(x^\epsilon\) after the support cutoff. No \(\tau(ac)\) factor is incurred in the corrected W4 formulation.

### Ordered/sign audit

- \((s_1,s_2)\), \((r,t)\), and the two \(h\)-tuples in \(A^2\) remain ordered.
- \(h_1,h_2,k,y,u,f\) are signed.
- \(s_i,r,t,z,\nu\) are positive.
- The direct count chooses signed \(h_1\) and signed nonzero multiples \(k\); the sign of \(h_2\) is then determined by \(th_2=rh_1-k\).
- No zero-\(h\) tuple is admitted.
- No factorization variable is silently fixed or identified: the \(s\)- and \(f\)-factorizations are paid by Cauchy, and the \(h\)-fiber is paid by the direct maximum.

## Scope

This verifies the **nonzero arithmetic packet norm** and the stated W4 independence mechanism. It does not verify Parent \(G(a)\), the pre-W4 dispersion argument, the ABL packet, any spectral estimate, the original E3 reduction, or the full Chan theorem.
