## Verdict

Assuming the stated Dirichlet GRH hypothesis **GRHH**, the supplied toolkit estimates yield the required uniform character estimate with the absolute constant

\[
\boxed{C=2{,}600{,}000}.
\]

The endpoint, principal-character, imprimitive-character, nonunit-prime-power, and small-\(y\) cases all check out. This discharges the character-estimate interface for the reviewed reduction’s **single prime-periodic column**, but not a general Type II estimate, a multiple-column combination, or \(G(1)\). This is a source-stage check of the supplied statements at commit `b4716680af9967d35c43fd2c4a7c54ee5be62c5a`; no local Lean replay or successful build is asserted.

## 1. Uniform character estimate

Assume GRHH. Let \(q\ge3\), let \(\chi\) be any character modulo \(q\), and let \(y\ge q\) be real. Define

\[
\psi(y,\chi)=\sum_{n\le y}\chi(n)\Lambda(n).
\]

Set

\[
X=\lfloor y\rfloor+1.
\]

Then \(X\) is the least integer strictly larger than \(y\), so, using \(\Lambda(0)=0\),

\[
\sum_{0\le n<X}\chi(n)\Lambda(n)=\sum_{n\le y}\chi(n)\Lambda(n).
\]

This includes the integer endpoint: if \(y\in\mathbb Z\), then \(X=y+1\) and the source sum contains \(n=y\). Since \(q\) is integral and \(q\le y\),

\[
q\le\lfloor y\rfloor<X.
\]

For \(y\ge16\),

\[
X\ge17,\qquad X\le y+1\le \frac{17}{16}y,
\qquad X\le qy,
\]

and hence

\[
\sqrt X\le\sqrt{\frac{17}{16}}\sqrt y,
\qquad
\log X\le\log(qy).
\]

### Nonprincipal characters, including imprimitive ones

Apply `TwistedGRH.sharp_twisted_bound_explicit` with \(\eta=0\). Its conditions hold because \(X\ge17\) and \(q\le X\). It gives directly

\[
|\psi(y,\chi)|
\le825004(\log X)^2\sqrt X
\le825004\sqrt{\frac{17}{16}}\sqrt y(\log(qy))^2.
\]

No conductor reduction is made, so this includes every imprimitive nonprincipal character. Since

\[
\sqrt{17/16}<1.031,
\]

the coefficient is less than

\[
825004(1.031)=850579.124<2{,}600{,}000.
\]

### Principal character

Let

\[
S(X)=\sum_{0\le n<X}\Lambda(n).
\]

Apply `TwistedGRH.major_arc_explicit` with major-arc modulus \(1\), \(a=0\), and \(\eta=0\). This is admissible:

\[
0<1\le X,\qquad \gcd(0,1)=1,
\]

and

\[
\frac{\mu(1)}{\varphi(1)}=1,\qquad \sqrt1+2=3.
\]

Thus

\[
|S(X)-W_m(X,\sqrt X,0)|
\le3\cdot825004(\log X)^2\sqrt X.
\]

For `MajorArcGRH.norm_Wm_sub_TI`, take \(H=\sqrt X\). For \(X\ge17\),

\[
2+\sqrt X\le X,
\]

since \(X-(2+\sqrt X)=(\sqrt X-2)(\sqrt X+1)\ge0\). At \(\eta=0\), the comparison trigonometric sum is \(X\), so

\[
|W_m(X,\sqrt X,0)-X|\le2+\sqrt X.
\]

Because \(0<X-y\le1\),

\[
\begin{aligned}
|S(X)-y|
&\le 3\cdot825004(\log X)^2\sqrt X+2+\sqrt X+1\\
&=2{,}475{,}012(\log X)^2\sqrt X+3+\sqrt X.
\end{aligned}
\]

For \(X\ge17\),

\[
3+\sqrt X\le2\sqrt X\le(\log X)^2\sqrt X,
\]

so

\[
|S(X)-y|\le2{,}475{,}013(\log X)^2\sqrt X.
\]

For the principal character \(\chi_0^{(q)}\),

\[
\psi(y,\chi_0^{(q)})
=S(X)-
\sum_{\substack{0\le n<X\\(n,q)>1}}\Lambda(n).
\]

The supplied `nonunit_part_le` bounds the latter sum, which contains precisely the relevant prime-power contributions at primes dividing \(q\), by

\[
\sum_{\substack{0\le n<X\\(n,q)>1}}\Lambda(n)
\le\frac{\log q}{\log2}\log X
\le\frac1{\log2}(\log(qy))^2.
\]

Since \(y\ge16\) and \(1/\log2<\sqrt y\), this is at most

\[
\sqrt y(\log(qy))^2.
\]

Consequently,

\[
|\psi(y,\chi_0^{(q)})-y|
\le
\left(2{,}475{,}013\sqrt{\frac{17}{16}}+1\right)
\sqrt y(\log(qy))^2.
\]

Numerically,

\[
2{,}475{,}013\sqrt{\frac{17}{16}}+1
<2{,}475{,}013(1.031)+1
=2{,}551{,}739.403
<2{,}600{,}000.
\]

This argument does not use the separate unit-mean residue theorem and does not identify an untreated unit mean with \(X/\varphi(q)\).

### Range \(3\le y<16\)

There are at most \(15\) positive integers below \(16\), and \(\Lambda(n)\le\log n\). Therefore

\[
|\psi(y,\chi)|\le15\log16.
\]

For the principal character,

\[
|\psi(y,\chi_0^{(q)})-y|
\le15\log16+16<58.
\]

But \(q\ge3\) and \(y\ge3\) imply \(qy\ge9\), \(\sqrt y>1\), and \(\log9>2\). Hence

\[
2{,}600{,}000\sqrt y(\log(qy))^2
>2{,}600{,}000\cdot4>58.
\]

Thus, for every character modulo \(q\),

\[
\boxed{
\psi(y,\chi)
=
\mathbf 1_{\chi=\chi_0^{(q)}}y
+O\!\left(\sqrt y\,\log^2(qy)\right)
}
\]

for \(y\ge q\ge3\), with the explicit bound

\[
\boxed{
\left|\psi(y,\chi)-\mathbf 1_{\chi=\chi_0^{(q)}}y\right|
\le2{,}600{,}000\sqrt y\,\log^2(qy).
}
\]

## 2. Interface with the reviewed periodic-column reduction

For a good row, the character modulus is \(q=m\ell\). From

\[
u+\frac{\lambda}{2}\le\frac12-\delta
\]

we obtain

\[
u+\lambda\le1-u-2\delta,
\qquad
1-u-\lambda\ge u+2\delta>0.
\]

The constants implicit in \(M\asymp x^u\) and \(\ell\asymp x^\lambda\) give, for some fixed \(C_0\),

\[
m\ell\le2M\ell\le C_0x^{u+\lambda}.
\]

Therefore \(m\ell\le x\) for all sufficiently large \(x\). Moreover,

\[
N=2x,\qquad mn\in(x/2,x]
\]

gives

\[
x\le y=N-mn<\frac{3x}{2}.
\]

Thus eventually

\[
m\ell\le x\le y.
\]

The lower endpoint \(y=x\) is allowed, and any integer rounding at the upper endpoint is harmless because the estimate was proved for real \(y\) using \(X=\lfloor y\rfloor+1\). Since \(\lambda>0\), eventually \(\ell\ge3\), so \(y\ge q=m\ell\ge3\).

For \(q\le x\) and \(y\in[x,3x/2]\),

\[
\sqrt y\ll\sqrt x,\qquad \log(qy)\ll\log x.
\]

Using the reviewed normalized character \(\ell^1\)-cost

\[
\sqrt{\ell-1}\le\sqrt\ell,
\]

the summed character error is, up to the already-reviewed divisor and logarithmic factors,

\[
E_{\rm char}
\ll x^{1/2}M\ell^{1/2}\log^{O_B(1)}x
\ll x^{1/2+u+\lambda/2}\log^{O_B(1)}x.
\]

The parameter condition gives

\[
\frac12+u+\frac{\lambda}{2}\le1-\delta.
\]

Hence

\[
E_{\rm char}
\ll x^{1-\delta}\log^{O_B(1)}x
\ll_A\frac{x}{(\log x)^A},
\]

including equality in the parameter constraint. This is the required power saving.

## 3. Exact conditional conclusion

Taking the reviewed reduction as supplied, assume GRHH, let \(N\) be even, \(x=N/2\), \(I=(x/2,x]\), \(Q=(\log x)^L\), and

\[
b_h=\frac{N}{\varphi(N)}
\mathbf1_{(h,N)=1}
\sum_{\substack{d\le Q\\(d,N)=1}}
\frac{\mu(d)c_d(N-h)}{\varphi(d)},
\qquad
w_h=\Lambda(N-h)-b_h.
\]

Fix

\[
u\ge.24,\quad \lambda>0,\quad \delta>0,\quad
u+\lambda/2\le.5-\delta.
\]

Let \(M\asymp x^u\), let \(\ell\asymp x^\lambda\) be prime with \(\ell\nmid N\), let \(|K|\le1\) on \(\mathbb Z/\ell\mathbb Z\), and let \(|\xi_m|\le\tau(m)^B\). Then, for every interval \(J\), for sufficiently large \(x\),

\[
\boxed{
\sum_{\substack{
M<m\le2M\\
(x/2)^{.24}<m\le x^{.76}\\
mn\in I,\ n\in J
}}
\xi_mK(n\bmod\ell)\,w_{mn}
\ll_A\frac{x}{(\log x)^A}.
}
\]

Here \(L\) is chosen sufficiently large once for the requested saving, as in the reviewed reduction. Its bad/nonunit rows, principal missing-class defect with \(a_m\equiv Nm^{-1}\pmod\ell\), and same-\(Q\) comparator tail remain exactly as already paid there.

## 4. Countercases and status

1. **Very large \(m\ell\):** If a proposed row has \(m\ell>y\), the displayed uniform premise is not established. The raw sharp source requires \(q\le X=\lfloor y\rfloor+1\); a one-unit edge \(y<q\le X\) is source-admissible, but it does not arise here because the reduction eventually gives the stronger \(m\ell\le x\le y\). A genuinely larger modulus requires a separate estimate.

2. **Multiple prime-periodic columns:** The supplied \(\sqrt{\ell-1}\) cost is for one prime-periodic column. The uniform \(\psi\)-estimate remains characterwise, but it does not by itself supply the reviewed total normalized \(\ell^1\)-cost or preserve the same exponent for a multiple-column linear combination.

At \(u=.35\), the stated unweighted approximation obstruction of at least \(x^{.16}/\log x\) is unchanged. No general Type II estimate, new \(G(a)\), proof of \(G(1)\), or claim about local build success is made.
