## Verdict

The sharp multiplicity estimate is **true**, uniformly in the polynomial dyadic parameters and in \(\nu\), with the advertised cutoff under the standard half-open dyadic convention. No counterexample to the norm is known from the proposed shortcut.

The source shortcut is nevertheless incomplete. The first unsupported implication is the passage from the divisor count of \((s_1,s_2,f,k)\) to the squared tuple count: it suppresses the Diophantine \(h\)-solution line and does not justify making the two factorizations common. The missing multiplicity can be \(\asymp 1+Hg/S\), and can be \(\asymp H\) when \(S=1\). A Cauchy factorization, followed by the signed bilinear lattice count below, repairs this without losing the sharp \(H^2S^2+H^3S\) scale.

There is also a W4-interface caveat: literally expanding the displayed inner sum with \(1_{(s,ac)=1}\) gives a \(c\)-dependent beta. A positive-square Möbius pull-out repairs this; it is described below. Thus the spectral-ready beta must be understood after that standard repair.

---

## 1. The counting model

Use the standard conventions
\[
S\le s<2S,\qquad F\le |f|<2F,\qquad 0<|h|\le H.
\]
All estimates remain valid for any fixed positive multiples in place of \(1,2\). Enlarging the support of \(s,h,f\) can only increase the unsigned count.

For positive \(s_1,s_2\), put
\[
A_{s_1,s_2}(k)
 =
 \#\left\{(h_1,h_2):
 0<|h_1|,|h_2|\le H,\quad
 h_1s_1-h_2s_2=k
 \right\}.
\]
Then, after dropping any extra coprimality or coefficient-support restrictions,
\[
\operatorname{bcount}(z,y)
 =
 \sum_{\substack{s_1s_2=z\\s_i\sim S}}
 \sum_{\substack{fk=y\\f\sim F}}
 A_{s_1,s_2}(k),
\]
where \(f,k,y\) are signed and \(k\ne0\).

For fixed nonzero \(y\), the number of signed factorizations \(fk=y\) is at most \(2\tau(|y|)\), while the number of factorizations \(s_1s_2=z\) is \(\tau(z)\). Hence Cauchy gives
\[
\operatorname{bcount}(z,y)^2
 \le 2\tau(z)\tau(|y|)
 \sum_{\substack{s_1s_2=z\\s_i\sim S}}
 \sum_{\substack{fk=y\\f\sim F}}
 A_{s_1,s_2}(k)^2.
\]
This is the legitimate replacement for “making the factorizations common.” It retains every alternative factorization and charges only a divisor factor.

For polynomial support, \(\tau(z)\tau(|y|)\ll_\epsilon x^\epsilon\). Therefore
\[
\sum_z\sum_{u\ne0}\operatorname{bcount}(z,\nu u)^2
 \ll_\epsilon x^\epsilon
 \sum_{s_1,s_2\sim S}
 \sum_{f\sim F}
 \sum_{\substack{k\ne0\\ \nu\mid fk}}
 A_{s_1,s_2}(k)^2. \tag{1}
\]

### Why the source shortcut is not sufficient

The assertion that there are at most \(\tau(z)\tau(|y|)\) choices of \(s_1,s_2,f,k\) is correct for those four variables, but it is not a tuple count. For example, take \(S=F=1\), \(s_1=s_2=f=1\), and \(k=1\). Then
\[
h_1-h_2=1
\]
has \(2H-2\) ordered nonzero signed solutions for \(H\ge2\), although
\[
\tau(z)\tau(|y|)=\tau(1)^2=1.
\]
Thus the omitted factor is genuinely of order \(H\). More generally, for
\[
g=(s_1,s_2),\qquad s_1=gu_0,\quad s_2=gv_0,\quad (u_0,v_0)=1,
\]
a fixed admissible \(k\) has
\[
\ll 1+\frac{Hg}{S}
\]
ordered \(h\)-solutions. This does not contradict the final norm; it only invalidates the compressed proof.

---

## 2. Signed bilinear collision lemma

We use the following elementary lattice estimate.

### Lemma
Let \(U,H,M\ge1\), and let \(r,t\) run over a positive dyadic interval of scale \(U\), with \((r,t)=1\). Define
\[
A_{r,t}(\ell)
 =
 \#\{(h_1,h_2):0<|h_i|\le H,\ rh_1-th_2=\ell\}.
\]
Then
\[
\sum_{\substack{r,t\asymp U\\(r,t)=1}}
 \sum_{\substack{\ell\ne0\\M\mid\ell}}
 A_{r,t}(\ell)^2
 \ll_\epsilon
 (UHM)^\epsilon
 \frac{U^2}{M}\left(H^2+\frac{H^3}{U}\right). \tag{2}
\]
If \(M>4HU\), the left side is zero.

### Proof

Expanding the square, equality of the two linear forms gives
\[
r(h_1-h_1')=t(h_2-h_2').
\]
Since \((r,t)=1\),
\[
h_1-h_1'=jt,\qquad h_2-h_2'=jr
\]
for a unique integer \(j\). Thus write
\[
h_1=x+jt,\qquad h_2=y+jr.
\]
The admissible \(x\)'s form, up to deletion of at most two points,
\[
I_t(j)=\{x:x,x+jt\in[-H,H]\},
\]
and similarly \(y\in I_r(j)\). Both intervals have length
\[
\ll (H-|jt|)_+,\qquad \ll(H-|jr|)_+,
\]
respectively. The number of possible \(j\)'s is
\[
\ll 1+\frac{H}{U}.
\]

The congruence is
\[
rx-ty\equiv0\pmod M,
\]
and the nonzero condition is \(rx-ty\ne0\). The intervals are not being replaced by arbitrary translated intervals: reflection
\[
(x,y)\longmapsto(-jt-x,-jr-y)
\]
preserves \(I_t(j)\times I_r(j)\) and sends
\[
rx-ty\longmapsto -(rx-ty).
\]
Thus the set of linear-form values is centrally symmetric. Counting its nonzero multiples of \(M\) is counting from the origin, not in an arbitrary translated interval.

For completeness, the elementary rank-two lattice estimate used here is: for intervals \(I,J\) and coprime \(a,b\),
\[
\#\{(x,y)\in I\times J:ax+by\equiv0\pmod M\}
 \ll
 \frac{|I||J|}{M}
 +\frac{|I|}{|b|}
 +\frac{|J|}{|a|}
 +1. \tag{3}
\]
It follows by using the kernel basis \((b,-a)\) together with a Bezout vector for \(a,b\), or by dividing by \((a,b,M)\) first.

Applying (3) to the \((x,y)\)-rectangle gives the area contribution
\[
\frac1M
\sum_{r,t\asymp U}\sum_j
 |I_t(j)|\,|I_r(j)|
 \ll
 \frac{U^2}{M}
 \left(H^2+\frac{H^3}{U}\right). \tag{4}
\]
For the boundary terms in (3), one may instead solve the interval constraints for the still-free variables \(r,t\) and apply the same lattice estimate in the \((r,t)\)-variables. For \(j=0\), these are the original positive dyadic intervals; for \(j\ne0\), they are intersections with intervals of length \(\ll H/|j|\). The gcd factors are expanded by
\[
(a,b,M)=\sum_{d\mid(a,b,M)}\varphi(d),
\]
and all divisor/logarithmic sums are \((UHM)^\epsilon\). The resulting boundary contribution is bounded by the right side of (2). No \(+1\) has been discarded. Finally, \(|rx-ty|\le4HU\), so \(M>4HU\) gives zero. This proves (2).

The \(j=0\) part is exactly the identical-\(h\)-pair contribution; \(j\ne0\) is the unequal-pair contribution. The variables \(r,t\) and the surviving \(x,y\) remain summed throughout.

---

## 3. GCD layers

Return to (1). Write
\[
g=(s_1,s_2),\qquad s_1=gu_0,\quad s_2=gv_0,\quad (u_0,v_0)=1.
\]
Let
\[
n\ge1,\qquad b=(g,n),\qquad M=\frac{n}{b}.
\]
Since
\[
n\mid g(u_0h_1-v_0h_2)
\quad\Longleftrightarrow\quad
M\mid u_0h_1-v_0h_2,
\]
the lemma at scale \(U\asymp S/g\) gives
\[
\sum_{\substack{s_1,s_2\sim S\\(s_1,s_2)=g}}
 \sum_{\substack{k\ne0\\n\mid k}}
 A_{s_1,s_2}(k)^2
 \ll_\epsilon x^\epsilon
 \frac{b}{n}
 \left(
 H^2\frac{S^2}{g^2}
 +H^3\frac{S}{g}
 \right). \tag{5}
\]
Here \(u_0,v_0\) are the free coprime variables; no factor has been erased.

Summing over \(g\le2S\), use
\[
(g,n)=\sum_{\substack{d\mid n\\d\mid g}}\varphi(d).
\]
Then
\[
\sum_{g\le2S}\frac{(g,n)}{g^2}
 \ll
 \sum_{d\mid n}\frac{\varphi(d)}{d^2}
 \sum_{m\ll S/d}\frac1{m^2}
 \ll_\epsilon n^\epsilon,
\]
and
\[
\sum_{g\le2S}\frac{(g,n)}g
 \ll
 \sum_{d\mid n}\frac{\varphi(d)}d
 \sum_{m\ll S/d}\frac1m
 \ll_\epsilon n^\epsilon\log S
 \ll_\epsilon x^\epsilon n^\epsilon.
\]
For polynomial support this is \(x^\epsilon\). Hence
\[
\sum_{s_1,s_2\sim S}
 \sum_{\substack{k\ne0\\n\mid k}}
 A_{s_1,s_2}(k)^2
 \ll_\epsilon
 x^\epsilon\frac{H^2S^2+H^3S}{n}. \tag{6}
\]
This contains both the \(j=0\) and \(j\ne0\) pieces. In the source notation, the unequal part has the expected divisor sum
\[
\sum_{g\le2S}\frac{(g,n)}g,
\]
rather than a single compressed divisor factor.

---

## 4. Paying \(\nu^{-1}\)

For a term in (1), choose
\[
c=(|f|,\nu),\qquad n=\frac{\nu}{c}.
\]
Then
\[
c\mid\nu,\qquad c\mid f,\qquad n\mid k.
\]
It is enough to overcount by all \(c\mid\nu\) satisfying these conditions.

The number of signed \(f\) in a half-open dyadic interval with \(c\mid f\) is
\[
\ll \frac{F}{c}.
\]
Indeed, for positive magnitudes, the number of multiples of \(c\) in \([F,2F)\) is \(O(F/c+1)\); if it is nonzero then \(c\le2F\), so \(1\ll F/c\). This is a positive dyadic interval, not a count of multiples in an arbitrary translated interval.

Combining this with (6) gives
\[
\begin{aligned}
\sum_z\sum_{u\ne0}\operatorname{bcount}(z,\nu u)^2
&\ll_\epsilon x^\epsilon
 \sum_{c\mid\nu}\frac{F}{c}
 \frac{H^2S^2+H^3S}{\nu/c} \\
&\ll_\epsilon x^\epsilon
 \tau(\nu)\frac{F}{\nu}
 (H^2S^2+H^3S).
\end{aligned}
\]
In the nonzero support range \(\nu\ll FHS\), all parameters are polynomially bounded, so \(\tau(\nu)\ll_\epsilon x^\epsilon\). Therefore
\[
\boxed{
\sum_z\sum_{u\ne0}\operatorname{bcount}(z,\nu u)^2
 \ll_\epsilon
 x^\epsilon
 \left(1+\frac HS\right)(HS)^2\frac F\nu .
}
\]
This is the claimed sharp arithmetic multiplicity bound. The \(\nu^{-1}\) is on the squared norm, not on an individual coefficient.

---

## 5. Support cutoff

Under
\[
S\le s_i<2S,\qquad F\le |f|<2F,\qquad 0<|h_i|\le H,
\]
one has
\[
|h_1s_1-h_2s_2|<4HS
\]
and hence
\[
|y|=|f(h_1s_1-h_2s_2)|<8FHS.
\]
Thus
\[
\operatorname{bcount}(z,y)=0\qquad(|y|\ge8FHS),
\]
and consequently
\[
\operatorname{bcount}(z,\nu u)=0
\qquad(\nu\ge8FHS,\ u\ne0).
\]

If closed upper endpoints are used instead, the safe statement is \(|y|\le8FHS\), so only \(\nu>8FHS\) is automatically empty; a half-open dyadic partition restores the stated cutoff. More generally, if \(s\le c_sS\) and \(|f|\le c_fF\), the cutoff is \(2c_sc_fFHS\).

---

## 6. Independence of beta from \(b,c\)

The literal W4 inner sum contains \(1_{(s,ac)=1}\). If this is left inside the coefficient, the expanded beta is a beta depending on \(c\), so it cannot be pulled outside the \(c\)-kernel.

The positive-square repair is standard. Write
\[
1_{(s,ac)=1}
 =
 \sum_{\substack{d\mid s\\d\mid ac}}\mu(d),
\]
and, for fixed \(b,c\), let \(T_d\) be the inner sum restricted to \(d\mid s\). Then
\[
T_{b,c}=\sum_{d\mid ac}\mu(d)T_d,
\]
so Cauchy gives
\[
|T_{b,c}|^2
 \le \tau(ac)\sum_{d\mid ac}|T_d|^2. \tag{7}
\]
This is an upper bound on a positive square; it does not replace individual complex terms by absolute values.

For fixed \(d\), the coefficient
\[
\lambda'_{d,s}=\lambda'_s\,1_{d\mid s}
\]
is independent of \(b,c\). The remaining condition \(d\mid ac\) is moved to the outer \(c\)-sum: if \(d=d_a d_0\), with all prime factors of \(d_a\) supported on \(a\) and \((d_0,a)=1\), then \(d_0\mid c\). Writing \(c=d_0c_0\) and making the fixed finite dyadic subdivisions produces a divisor-bounded family of beta coefficients, each independent of \(b,c\). The cost is \(\tau(ac)\ll_\epsilon x^\epsilon\), plus the finite divisor labels.

Thus, after this pull-out, beta is also independent of every later nonzero Poisson frequency: no Poisson variable occurs in the \(s,h,f\) tuple count. If the beta in the question is already understood as this post-Möbius coefficient, no further action is needed.

---

## 7. Exact norms supplied to the conditional spectral endpoint

All coefficients occurring in beta are one-bounded up to fixed endpoint constants, so
\[
|\beta(y,z)|
 \ll \operatorname{bcount}(z,y)
\]
for each beta label. Therefore the multiplicity estimate gives
\[
\boxed{
B_\nu^2
 =
 \sum_{n,z}|\beta(\nu n,z)|^2
 \ll_\epsilon
 x^\epsilon
 \left(1+\frac HS\right)(HS)^2\frac F\nu
}
\]
for \(1\le\nu<8FHS\), and \(B_\nu^2=0\) for \(\nu\ge8FHS\). In particular,
\[
\boxed{
B_{\rm coef}^2
 =
 \sum_{y,z}|\beta(y,z)|^2
 \ll_\epsilon
 x^\epsilon
 \left(1+\frac HS\right)(HS)^2F .
}
\]
The same estimates hold after zero-extension to any signed \(y\)-dyad and \(z\)-dyad, since restriction only decreases the sums.

Thus the supplied spectral endpoint has exactly the required arithmetic input. Under the stated
\[
H/S\ll x^{o(1)},\qquad D_0=\frac{U^2R^2S}{x}<1,
\]
the factor \(1+H/S\) is absorbable. No property of the future Poisson frequency is used. The normalized unit phase in the transformed coefficient does not affect these norms.

---

## Audit accounting

- **Fixed while forming beta:** \(b,c,a,\xi\) and the coefficient label from the Möbius pull-out.
- **Summed inside beta:** \(s_1,s_2,h_1,h_2,f\), with \(z=s_1s_2\) and \(y=f(h_1s_1-h_2s_2)\).
- **Ordered pairs:** the square counts ordered \((h_1,h_2)\) and \((h_1',h_2')\); identical pairs are \(j=0\), unequal pairs are \(j\ne0\).
- **Free \(u_0,v_0,h\)-variables:** retained in the gcd-layer and lattice sums; no variable is fixed away.
- **Alternative factorizations:** charged by \(\tau(z)\tau(|y|)\) through Cauchy, not silently identified.
- **Translated intervals:** retained. The only no-\(+1\) multiple count uses the reflection of the paired signed intervals, which sends the linear form to its negative.
- **\(\tau(\nu)\):** paid by the \(c\mid\nu\) sum and the gcd sums; harmless in the polynomial support range.
- **Signs:** \(f,h,k,y,u\) remain signed; \(s,z,\nu\) remain positive.
- **\(1/\nu\):** obtained on the squared norm from the congruence \((\nu/c)\mid k\).
- **\(1/d\) and \(1/q\):** neither is used or silently lost here. The factor \(1/d\) remains exclusively in \(E_2\); the \(1/q\) weight was paid before W4.
- **Moving \(a\):** the unsigned multiplicity count is independent of \(a\); any \(a\)-dependent coprimality support only reduces it.
- **Scope:** this authenticates the pre-spectral arithmetic input only. It does not prove the conditional spectral endpoint, the E3-to-W4 reduction, or the full proposition.
