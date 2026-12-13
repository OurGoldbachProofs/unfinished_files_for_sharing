## Conclusion

Yes—conditionally on the stated Dirichlet GRH hypothesis, the supplied estimates give the required uniform character estimate with an explicit absolute constant. They therefore discharge the character-sum premise of the reviewed reduction for **one prime-periodic column**.

A valid nonoptimized constant is
\[
C=2{,}600{,}000.
\]
This conclusion is source-stage only: it is deduced from the supplied statements at commit `b4716680af9967d35c43fd2c4a7c54ee5be62c5a`, not from a local Lean replay. It does not prove \(G(1)\), an arbitrary Type II estimate, or the hard-Vaughan approximation statement.

---

## 1. Explicit uniform character estimate

### Conditional proposition

Assume GRHH as stated in the question. Let \(q\ge 3\) be an integer, let \(\chi\) be any Dirichlet character modulo \(q\), and let \(y\ge q\) be real. Put
\[
\psi(y,\chi):=\sum_{n\le y}\chi(n)\Lambda(n),
\]
and let \(\chi_0^{(q)}\) denote the principal character modulo \(q\). Then
\[
\boxed{
\left|
\psi(y,\chi)-\mathbf 1_{\chi=\chi_0^{(q)}}y
\right|
\le
2{,}600{,}000\,\sqrt y\,(\log(qy))^2.
}
\]
In particular,
\[
\psi(y,\chi)
=
\mathbf 1_{\chi=\chi_0^{(q)}}y
+
O\!\left(\sqrt y\,\log^2(qy)\right)
\]
with an absolute implied constant.

No automorphic \(L\)-function input is used.

### 1.1. Strict cutoff

Set
\[
X=\lfloor y\rfloor+1.
\]
Then
\[
0<X-y\le 1,
\]
and, since \(\Lambda(0)=0\),
\[
\sum_{0\le n<X}\chi(n)\Lambda(n)
=
\sum_{n\le y}\chi(n)\Lambda(n).
\]
This handles both integer and noninteger \(y\). In particular, when \(y\) is an integer, \(X=y+1\), so the source range includes \(n=y\), exactly as required.

Because \(q\) is integral and \(q\le y\),
\[
q\le \lfloor y\rfloor<X.
\]
Thus the modulus restrictions in the supplied source statements hold.

For \(y\ge16\),
\[
X\ge17,\qquad
X\le y+1\le \frac{17}{16}y.
\]
Also, since \(q\ge3\) and \(y\ge3\),
\[
X\le y+1\le qy,
\]
so
\[
\log X\le \log(qy).
\]

### 1.2. Nonprincipal characters, including imprimitive ones

Take \(\eta=0\) in `TwistedGRH.sharp_twisted_bound_explicit`. All its premises hold:
\[
X\ge17,\qquad q\le X,\qquad q\ge1,\qquad |\eta|=0\le1.
\]
It gives
\[
|\psi(y,\chi)|
\le
825004\,(\log X)^2\sqrt X.
\]
This applies directly to imprimitive nonprincipal characters; no reduction to the conductor is made. Using the preceding comparisons,
\[
|\psi(y,\chi)|
\le
825004\sqrt{\frac{17}{16}}\,
\sqrt y\,(\log(qy))^2.
\]
Since
\[
\sqrt{\frac{17}{16}}<1.031,
\]
the coefficient is less than
\[
825004(1.031)=850579.124<2{,}600{,}000.
\]

### 1.3. Principal characters

Let
\[
S(X):=\sum_{0\le n<X}\Lambda(n).
\]
We first estimate \(S(X)\) using the major-arc theorem at modulus \(1\).

#### Admissibility of \(q=1,a=0\)

Take
\[
q=1,\qquad a=0,\qquad \eta=0.
\]
Then
\[
0<1\le X,\qquad \gcd(0,1)=1,
\]
so the coprimality condition is satisfied. Moreover,
\[
\frac{\mu(1)}{\varphi(1)}=1,\qquad
\sqrt1+2=3,\qquad
e\!\left(n\left(\frac01+0\right)\right)=1.
\]
Thus `TwistedGRH.major_arc_explicit` gives
\[
|S(X)-W_m(X,\sqrt X,0)|
\le
3\cdot825004\,(\log X)^2\sqrt X.
\]

For `MajorArcGRH.norm_Wm_sub_TI`, take \(H=\sqrt X\). It is positive, and
\[
2+\sqrt X\le X
\]
holds for \(X\ge4\), since with \(t=\sqrt X\),
\[
X-(2+\sqrt X)=t^2-t-2=(t-2)(t+1)\ge0.
\]
Here \(X\ge17\). At \(\eta=0\),
\[
\sum_{0\le n<X}e(n\eta)=X,
\]
and hence
\[
|W_m(X,\sqrt X,0)-X|\le2+\sqrt X.
\]
Therefore
\[
|S(X)-y|
\le
3\cdot825004\,(\log X)^2\sqrt X
+2+\sqrt X+|X-y|,
\]
so
\[
|S(X)-y|
\le
2{,}475{,}012\,(\log X)^2\sqrt X+3+\sqrt X.
\]
For \(X\ge17\),
\[
3+\sqrt X\le2\sqrt X
\]
and \((\log X)^2\ge2\), giving
\[
|S(X)-y|
\le
(2{,}475{,}013)(\log X)^2\sqrt X.
\]

Now let \(\chi=\chi_0^{(q)}\). Then
\[
\psi(y,\chi_0^{(q)})
=
S(X)-
\sum_{\substack{0\le n<X\\(n,q)>1}}\Lambda(n).
\]
The supplied `TwistedGRHResidue.nonunit_part_le` gives
\[
\sum_{\substack{0\le n<X\\(n,q)>1}}\Lambda(n)
\le
\frac{\log q}{\log2}\log X
\le
\frac1{\log2}\,(\log(qy))^2.
\]
For \(y\ge16\),
\[
\frac1{\log2}<\sqrt y,
\]
so the nonunit contribution is at most
\[
\sqrt y\,(\log(qy))^2.
\]
Consequently,
\[
|\psi(y,\chi_0^{(q)})-y|
\le
\left(
2{,}475{,}013\sqrt{\frac{17}{16}}+1
\right)
\sqrt y\,(\log(qy))^2.
\]
Numerically,
\[
2{,}475{,}013\sqrt{\frac{17}{16}}+1
<
2{,}475{,}013(1.031)+1
=
2{,}551{,}739.403
<
2{,}600{,}000.
\]

This also avoids the incorrect identification warned about in the question: `residue_twisted_bound_explicit` is not used, and no unit mean is being identified with \(X/\varphi(q)\). The principal main term is obtained from the modulus-one full \(\Lambda\)-sum, followed by the explicit nonunit subtraction.

### 1.4. The range \(3\le y<16\)

Here no source estimate is needed. Since there are at most \(15\) positive integers below \(16\), and \(\Lambda(n)\le\log n\),
\[
|\psi(y,\chi)|
\le
\sum_{n\le y}\Lambda(n)
\le15\log16.
\]
For a principal character,
\[
|\psi(y,\chi_0^{(q)})-y|
\le15\log16+16<58.
\]
On the other hand, \(q\ge3\) and \(y\ge3\), so
\[
qy\ge9,\qquad \sqrt y\ge\sqrt3,\qquad \log9>2.
\]
Therefore
\[
2{,}600{,}000\sqrt y\,(\log(qy))^2
>
2{,}600{,}000\cdot4
>
58.
\]
Thus the same explicit constant covers \(3\le y<16\).

---

## 2. Exact conditional one-prime-column theorem

Taking the reviewed column reduction as supplied, one obtains the following source-stage theorem.

### Theorem

Assume GRHH. Let \(N\) be even, put
\[
x=\frac N2,\qquad I=\left(\frac x2,x\right],\qquad
Q=(\log x)^L,
\]
and define
\[
b_h=
\frac{N}{\varphi(N)}
\mathbf 1_{(h,N)=1}
\sum_{\substack{d\le Q\\(d,N)=1}}
\frac{\mu(d)c_d(N-h)}{\varphi(d)},
\qquad
w_h=\Lambda(N-h)-b_h.
\]

Fix
\[
u\ge0.24,\qquad \lambda>0,\qquad \delta>0,
\qquad
u+\frac{\lambda}{2}\le\frac12-\delta.
\]
Let
\[
M\asymp x^u,
\qquad
\ell\asymp x^\lambda
\]
with \(\ell\) prime and \(\ell\nmid N\). For a function \(K\) on \(\mathbf Z/\ell\mathbf Z\) satisfying
\[
|K|\le1
\]
and coefficients satisfying
\[
|\xi_m|\le\tau(m)^B,
\]
the reviewed reduction gives, for every interval \(J\),
\[
\boxed{
\sum_{\substack{
M<m\le2M\\
(x/2)^{0.24}<m\le x^{0.76}\\
mn\in I,\ n\in J
}}
\xi_m K(n\bmod\ell)\,w_{mn}
\ll_A
\frac{x}{(\log x)^A}.
}
\]
Here \(L\) is chosen sufficiently large once for the requested saving, as in the reviewed reduction. The theorem is for sufficiently large \(x\), with the dependency pattern of that reduction.

### Verification of the character interface

For a good row \((m,N\ell)=1\), the character modulus is
\[
q=m\ell.
\]
From
\[
u+\frac{\lambda}{2}\le\frac12-\delta
\]
we get
\[
\lambda\le1-2u-2\delta,
\]
hence
\[
u+\lambda\le1-u-2\delta\le0.76-2\delta<1.
\]
The comparison constants in \(M\asymp x^u\) and \(\ell\asymp x^\lambda\) give, for some fixed \(C_0\),
\[
m\ell\le2M\ell\le C_0x^{u+\lambda}.
\]
Since
\[
1-u-\lambda\ge u+2\delta>0,
\]
for
\[
x\ge C_0^{1/(1-u-\lambda)}
\]
we have
\[
m\ell\le x.
\]

For the reflected argument \(y=N-mn=2x-mn\), the interval
\[
mn\in(x/2,x]
\]
gives
\[
x\le y<\frac{3x}{2}.
\]
Thus
\[
m\ell\le x\le y.
\]
The lower endpoint is attained when \(mn=x\); the upper endpoint is not attained because \(mn>x/2\). Any integer rounding used by the reduction is harmless because the estimate above is valid for real \(y\) via \(X=\lfloor y\rfloor+1\). Eventually \(m\ell\ge3\), so the full premise
\[
y\ge q\ge3
\]
holds.

For \(q=m\ell\le x\) and \(y\in[x,3x/2]\),
\[
\sqrt y\ll\sqrt x,\qquad
\log(qy)\ll\log x.
\]
The supplied normalized character \(\ell^1\)-cost is at most
\[
\sqrt{\ell-1}\le\sqrt\ell.
\]
Summing the uniform character errors over \(m\asymp M\) therefore has exponent
\[
\frac12+u+\frac{\lambda}{2}.
\]
More explicitly, up to divisor-weight and other already-reviewed polylogarithmic factors,
\[
E_{\rm char}
\ll
x^{1/2}M\ell^{1/2}\log^{O_B(1)}x
\ll
x^{1/2+u+\lambda/2}\log^{O_B(1)}x.
\]
The parameter condition gives
\[
\frac12+u+\frac{\lambda}{2}\le1-\delta.
\]
Hence
\[
E_{\rm char}
\ll
x^{1-\delta}\log^{O_B(1)}x
\ll_A\frac{x}{(\log x)^A}.
\]
This is a genuine power saving, including at equality
\[
u+\frac{\lambda}{2}=\frac12-\delta.
\]

The remaining parts of the reviewed reduction were already paid:

- bad/nonunit rows \((m,N\ell)\ne1\);
- the principal missing-class defect, with
  \[
  a_m\equiv Nm^{-1}\pmod\ell;
  \]
- the same-\(Q\) comparator tail.

The principal estimate above has the correct main term \(y\), so no unexamined unit mean remains.

---

## 3. The two countercases

### Countercase 1: \(m\ell\) outside the character domain

If a proposed row has
\[
m\ell>y,
\]
the displayed uniform theorem does not apply. The raw `sharp_twisted_bound_explicit` statement requires \(q\le X\), where \(X=\lfloor y\rfloor+1\); it gives no estimate once \(q>X\). The one-unit edge \(q=X>y\) could only be handled by returning to the raw source statement, but it does not arise in the present reduction because the hypotheses eventually give the stronger inequality
\[
m\ell\le x\le y.
\]

Thus, if the range restrictions are relaxed so that \(m\ell\) can be large, the one-column conclusion does not follow without a separate estimate.

### Countercase 2: a multi-column linear combination

The bound
\[
\sqrt{\ell-1}
\]
is the reviewed normalized character cost for one prime-periodic column. For a linear combination of several prime-periodic columns, a triangle argument can introduce a sum of column costs, and combining several prime moduli can introduce additional character cost. The uniform \(\psi\)-estimate remains available character by character, but it does not by itself provide the required total \(\ell^1\) bound or preserve the exponent
\[
\frac12+u+\frac{\lambda}{2}<1.
\]
Therefore the theorem does not automatically extend to a multi-column linear combination; that requires its own estimate.

At \(u=0.35\), the known unweighted \(\ell^1\) approximation lower bound for the genuinely hard Vaughan column by interval/prime-periodic atoms is still
\[
\frac{x^{0.16}}{\log x}.
\]
Nothing in this character-estimate check changes that obstruction.

## Source-stage status

The supplied statements at commit `b4716680af9967d35c43fd2c4a7c54ee5be62c5a` are sufficient, under GRHH, to supply the reviewed reduction’s uniform character premise with the explicit constant \(2{,}600{,}000\). They close the source-to-consumer interface for the single prime-periodic column in the stated parameter range. No arbitrary Type II estimate, new \(G(a)\), local Lean replay, or proof of \(G(1)\) is claimed.
