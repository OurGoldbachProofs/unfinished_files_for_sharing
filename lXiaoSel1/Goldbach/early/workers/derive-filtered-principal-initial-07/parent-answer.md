## Conditional status and scope

The bound is provable from the exact SW hypothesis stated in the question. No target-scale failure appears. The result is therefore:

\[
\boxed{0\le P\ll_A \frac{VU^2}{Y(\log x)^A}}
\]

for every fixed \(A>0\), uniformly in the moving \(a\), conditional on the displayed SW input.

The quoted Chan release is used only as the source of the notation and the intermediate target being audited. I do not treat its positive rough-slot SW claim as proved. The only analytic inputs used below are:

1. the exact SW hypothesis in the question;
2. the supplied primitive multiplicative large sieve;
3. the supplied fixed-power divisor-moment estimates.

The Gram identity is proved directly, so the coefficient appendix is not needed as an authority for it. Nothing below addresses S3′, E1, spectral theory, physical coefficients, or a general Goldbach argument. The conductor-\(1\) mode is removed exactly from \(D_{r,\ell}\); it is not restored to a larger variance.

---

## 1. Preliminary arithmetic inequalities

For all positive integers \(m,n\),

\[
\tau(mn)\le \tau(m)\tau(n),\qquad
\tau(\operatorname{lcm}(m,n))\le \tau(m)\tau(n).
\]

These follow prime by prime from

\[
a+b+1\le (a+1)(b+1),\qquad
\max(a,b)+1\le (a+1)(b+1).
\]

We also need

\[
\phi(mn)\ge \phi(m)\phi(n).
\]

Indeed, if \(p^a\parallel m\), \(p^b\parallel n\), then for \(a,b>0\),

\[
\frac{\phi(p^{a+b})}{\phi(p^a)\phi(p^b)}
=\frac{p}{p-1}\ge 1,
\]

and equality holds when one exponent is zero. No coprimality assumption is involved.

A useful consequence is

\[
\frac{n}{\phi(n)}
=\prod_{p\mid n}\frac p{p-1}
\le 2^{\omega(n)}
\le \tau(n),
\]

so

\[
\frac1{\phi(n)}\le \frac{\tau(n)}n.
\]

In particular, by the assumed divisor moments,

\[
\sum_{n\le T}\frac1{\phi(n)}
\ll \log^2(2T).
\]

The direction of the \(\phi\)-inequality is important. For example,

\[
\phi(3\cdot 6)=\phi(18)=6
\quad\text{but}\quad
\phi(3)\phi(6)=4.
\]

Likewise, with \((r,\ell)>1\),

\[
\phi(6\cdot 10)=\phi(60)=16
\quad\text{but}\quad
\phi(6)\phi(10)=8.
\]

Thus neither the conductor calculation nor the later Gram pricing may replace \(\phi(fk)\) or \(\phi(\ell r)\) by a false product formula.

---

## 2. Inheritance of SW by the \(r\)-restricted sequence

Put

\[
\beta_r(n):=\tau(r)^{-C_0}\alpha(n)\mathbf 1_{(n,r)=1}.
\]

We claim that \(\beta_r\) has the same SW estimate, uniformly in \(r\), with auxiliary modulus \(k\):

\[
\left|
\sum_{\substack{n\equiv b\pmod f\\(n,k)=1}}\beta_r(n)
-\frac1{\phi(f)}
\sum_{(n,fk)=1}\beta_r(n)
\right|
\ll_B U\tau(k)^{C_0}(\log x)^{-B}.
\tag{1}
\]

To prove this, let

\[
K=\operatorname{lcm}(k,r).
\]

Then

\[
\sum_{\substack{n\equiv b\pmod f\\(n,k)=1}}
\alpha(n)\mathbf 1_{(n,r)=1}
=
\sum_{\substack{n\equiv b\pmod f\\(n,K)=1}}\alpha(n).
\]

The corresponding main terms also agree, because

\[
(n,fk)=1,\ (n,r)=1
\quad\Longleftrightarrow\quad
(n,fK)=1.
\]

Applying the assumed SW input with auxiliary modulus \(K\), and then dividing by \(\tau(r)^{C_0}\), gives an error bounded by

\[
C_BU
\frac{\tau(\operatorname{lcm}(k,r))^{C_0}}{\tau(r)^{C_0}}
(\log x)^{-B}
\le
C_BU\tau(k)^{C_0}(\log x)^{-B}.
\]

This proves (1).

Now let \(f>1\), let \(\chi\) be a primitive character modulo \(f\), and set

\[
T_r(f,k,\chi)
:=
\sum_n \alpha(n)\mathbf 1_{(n,r)=1}
\chi(n)\mathbf 1_{(n,k)=1}.
\]

Splitting modulo \(f\), only reduced classes contribute because \(\chi\) vanishes off the units. Using (1),

\[
\begin{aligned}
\tau(r)^{-C_0}T_r(f,k,\chi)
&=
\sum_{b\bmod f}^{*}
\chi(b)
\sum_{\substack{n\equiv b\pmod f\\(n,k)=1}}\beta_r(n)\\
&=
\sum_{b\bmod f}^{*}\chi(b)E_{r,f,k}(b),
\end{aligned}
\]

because the main term is independent of \(b\) and

\[
\sum_{b\bmod f}^{*}\chi(b)=0
\qquad(f>1).
\]

Therefore

\[
\boxed{
|T_r(f,k,\chi)|
\ll_B
\tau(r)^{C_0}\phi(f)U\tau(k)^{C_0}(\log x)^{-B}
}
\tag{2}
\]

for every primitive \(\chi\bmod f\), \(f>1\).

There is no \(\tau(f)\) or \(\tau(r)\)-loss beyond the displayed factors.

---

## 3. Exact conductor expansion of the unweighted variance

Write

\[
\mathcal V_{r,\ell}
:=
\sum_{b\bmod\ell}^{*}|D_{r,\ell}(b)|^2.
\]

For reduced \(b\bmod\ell\), finite character orthogonality gives

\[
A_r(b)
=
\frac1{\phi(\ell)}
\sum_{\chi\bmod\ell}
\overline{\chi(b)}
\sum_n\alpha(n)\mathbf 1_{(n,r)=1}\chi(n).
\]

Every character modulo \(\ell\) is induced from a unique primitive character. If its conductor is \(f\mid\ell\), put \(k=\ell/f\). Then

\[
\chi(n)=\chi^*(n)\mathbf 1_{(n,k)=1}.
\tag{3}
\]

This remains true when \((f,k)>1\): the primitive character already vanishes on primes dividing \(f\), while the factor \(\mathbf 1_{(n,k)=1}\) supplies the additional vanishing on primes dividing \(k\).

For reduced \(b\bmod\ell\), \(\mathbf 1_{(b,k)=1}=1\), so the lifted character is simply \(\chi^*(b)\) on the unit group modulo \(\ell\). Orthogonality therefore yields the exact identity

\[
\boxed{
\mathcal V_{r,\ell}
=
\frac1{\phi(\ell)}
\sum_{\substack{f\mid\ell\\f>1}}
\ \sum_{\chi\bmod f}^{*}
\left|
\sum_n
\alpha(n)\mathbf 1_{(n,r)=1}
\chi(n)\mathbf 1_{(n,\ell/f)=1}
\right|^2.
}
\tag{4}
\]

Equivalently, writing \(\ell=fk\),

\[
\mathcal V_{r,fk}
=
\frac1{\phi(fk)}
\sum_{\substack{f\mid fk\\f>1}}
\sum_{\chi\bmod f}^{*}
|T_r(f,k,\chi)|^2,
\]

with the understanding that the conductor and complementary factor are uniquely determined.

### Why \(f=1\) disappears

The unique primitive character of conductor \(1\) induces the principal character modulo \(\ell\):

\[
\chi_{\ell,0}(n)=\mathbf 1_{(n,\ell)=1}.
\]

Its coefficient is

\[
\sum_n\alpha(n)\mathbf 1_{(n,r)=1}\mathbf 1_{(n,\ell)=1}
=B_r.
\]

But

\[
\sum_{b\bmod\ell}^{*}A_r(b)=B_r,
\]

so subtracting \(B_r/\phi(\ell)\) removes exactly this character. Thus the \(f=1\) term is not estimated and does not appear in (4). This is the precise zero-mode cancellation in \(D_{r,\ell}\).

### Requested induced-character test

Take

\[
\ell=15,\qquad f=3,\qquad k=5.
\]

Let \(\chi\) be the nontrivial primitive character modulo \(3\). The induced character modulo \(15\) is

\[
\chi_{15}(n)=\chi(n)\mathbf 1_{(n,5)=1}.
\]

At \(n=5\),

\[
\chi(5)=\chi(2)=-1,
\]

whereas the induced character modulo \(15\) must vanish because \((5,15)>1\). Dropping \(\mathbf 1_{(n,5)=1}\) would therefore change an actual term in the conductor expansion.

For an overlapping-conductor example, take \(f=3\), \(k=6\), \(\ell=18\). Formula (3) is still

\[
\chi_{18}(n)=\chi_3(n)\mathbf 1_{(n,6)=1},
\]

and

\[
\phi(18)=6\ne \phi(3)\phi(6)=4.
\]

No coprimality or product equality is being assumed.

---

## 4. Large conductors

Let

\[
\Lambda=(\log x)^b.
\]

Consider a dyadic block \(F<f\le 2F\), with \(F>\Lambda\). For fixed \(k\), apply the supplied primitive multiplicative large sieve to

\[
z_n=\alpha(n)\mathbf 1_{(n,r)=1}\mathbf 1_{(n,k)=1}.
\]

Its support lies in an interval of length at most \(U+1\), and

\[
\sum_n|z_n|^2\ll U.
\]

Using

\[
\frac1{\phi(fk)}
\le \frac1{\phi(f)\phi(k)}
=
\frac{f/\phi(f)}{f\phi(k)}
\le
\frac{f/\phi(f)}{F\phi(k)},
\]

we obtain

\[
\begin{aligned}
\sum_{F<f\le 2F}
\frac1{\phi(fk)}
\sum_{\chi\bmod f}^{*}|T_r(f,k,\chi)|^2
&\le
\frac1{F\phi(k)}
\sum_{f\le 2F}\frac f{\phi(f)}
\sum_{\chi\bmod f}^{*}
\left|\sum_nz_n\chi(n)\right|^2\\
&\ll
\frac{U(U+F^2)}{F\phi(k)}.
\end{aligned}
\tag{5}
\]

Thus the fixed-\(k\) cost is indeed

\[
\boxed{
\ll \frac{U(U/F+F)}{\phi(k)}.
}
\]

There is no SW factor and no \(\tau(k)\)-factor in this large-conductor estimate.

Now sum over \(k\le 8Y/F\). From \(\sum_{k\le T}1/\phi(k)\ll\log^2(2T)\),

\[
\sum_{F<f\le 2F}\sum_{k\le 8Y/F}
\frac{U^2}{F\phi(k)}
\ll
\frac{U^2\log^2 x}{F}.
\]

Summing the dyadic \(F\)-blocks gives

\[
\ll \frac{U^2\log^2 x}{\Lambda}
=
U^2(\log x)^{2-b}.
\tag{6}
\]

For the second term,

\[
\sum_F
UF\sum_{k\le 8Y/F}\frac1{\phi(k)}
\ll
U\sum_F F\log^2\left(2+\frac{8Y}{F}\right).
\]

Writing the blocks from the top downward as \(F\asymp Y2^{-j}\), the logarithm is \(O(1+j)\), so

\[
\sum_F F\log^2\left(2+\frac{8Y}{F}\right)
\ll
Y\sum_{j\ge0}2^{-j}(1+j)^2
\ll Y.
\]

Hence the large-conductor total is

\[
\boxed{
\ll U^2(\log x)^{2-b}+UY.
}
\tag{7}
\]

This verifies the printed scale. If one instead estimates the second term more crudely and gets \(UY(\log x)^C\) for a fixed \(C\), it is still harmless because

\[
UY(\log x)^C
\le U^2x^{-\delta}(\log x)^C
\ll_A \frac{U^2}{(\log x)^A}.
\tag{8}
\]

---

## 5. Small conductors

For \(2\le f\le\Lambda\), use (2). The number of primitive characters modulo \(f\) is at most \(\phi(f)\), so

\[
\begin{aligned}
&\sum_{f\le\Lambda}
\sum_{k\le 8Y/f}
\frac1{\phi(fk)}
\sum_{\chi\bmod f}^{*}|T_r(f,k,\chi)|^2\\
&\qquad\ll_B
U^2\tau(r)^{2C_0}(\log x)^{-2B}
\sum_{f\le\Lambda}
\sum_{k\le 8Y/f}
\frac{\phi(f)\tau(k)^{2C_0}}{\phi(fk)}.
\end{aligned}
\]

Again using \(\phi(fk)\ge\phi(f)\phi(k)\),

\[
\frac{\phi(f)}{\phi(fk)}
\le \frac1{\phi(k)}.
\]

Thus

\[
\begin{aligned}
&\ll_B
U^2\tau(r)^{2C_0}(\log x)^{-2B}
\sum_{f\le\Lambda}
\sum_{k\le 8Y/f}
\frac{\tau(k)^{2C_0}}{\phi(k)}\\
&\ll
U^2\tau(r)^{2C_0}
(\log x)^{M-2B}\Lambda,
\end{aligned}
\tag{9}
\]

where \(M=M(C_0)\) is a fixed exponent supplied by the divisor moments. For example, one may use

\[
\frac{\tau(k)^{2C_0}}{\phi(k)}
\le \frac{\tau(k)^{2C_0+1}}k.
\]

Therefore the small-conductor contribution is

\[
\boxed{
\ll
\tau(r)^{2C_0}U^2
(\log x)^{b+M-2B}.
}
\tag{10}
\]

There is no additional \(\tau(r)\)-loss.

Let \(K>0\) be the desired unweighted log saving. One compatible choice is:

1. choose \(b=K+3\);
2. choose the SW saving \(B\) so that
   \[
   2B>b+M+K+1.
   \]

Then (7), (8), and (10) give

\[
\boxed{
\sum_{\ell\le 8Y}\mathcal V_{r,\ell}
\ll_K
\tau(r)^{2C_0}\frac{U^2}{(\log x)^K}.
}
\tag{11}
\]

---

## 6. Restoring \(\tau(\ell)^w\)

First, a pointwise bound in the actual range. Since

\[
\sum_{b\bmod\ell}^{*}A_r(b)=B_r,
\]

the vector \(D_{r,\ell}\) is the orthogonal projection of \(A_r\) away from its mean. Hence

\[
\mathcal V_{r,\ell}
\le \sum_{b\bmod\ell}^{*}|A_r(b)|^2.
\]

Every reduced class contains at most \(U/\ell+1\) integers from the support interval. Therefore

\[
\begin{aligned}
\sum_{b\bmod\ell}^{*}|A_r(b)|^2
&\le
\left(\frac U\ell+1\right)
\sum_n|\alpha(n)|^2\\
&\ll
\left(\frac U\ell+1\right)U.
\end{aligned}
\]

Since

\[
\ell\le 8Y\le 8Ux^{-\delta},
\]

we have \(U\ll U^2/\ell\), and consequently

\[
\boxed{
\mathcal V_{r,\ell}\ll \frac{U^2}{\ell}.
}
\tag{12}
\]

This bound is independent of \(r\).

For fixed \(w>0\), Cauchy gives

\[
\left(
\sum_{\ell\le8Y}\tau(\ell)^w\mathcal V_{r,\ell}
\right)^2
\le
\left(\sum_{\ell\le8Y}\mathcal V_{r,\ell}\right)
\left(\sum_{\ell\le8Y}\tau(\ell)^{2w}\mathcal V_{r,\ell}\right).
\]

By (12) and partial summation of the divisor moment,

\[
\sum_{\ell\le8Y}\tau(\ell)^{2w}\mathcal V_{r,\ell}
\ll
U^2\sum_{\ell\le8Y}\frac{\tau(\ell)^{2w}}{\ell}
\ll_w U^2(\log x)^{N_w}
\tag{13}
\]

for a fixed \(N_w\). Applying (11) with saving \(2A+N_w\) yields

\[
\sum_{\ell\le8Y}\tau(\ell)^w\mathcal V_{r,\ell}
\ll_{A,w}
\tau(r)^{C_0}U^2(\log x)^{-A}.
\]

Since \(\tau(r)\ge1\), this implies the requested, slightly weaker form

\[
\boxed{
\sum_{\ell\le8Y}\tau(\ell)^w
\sum_{b\bmod\ell}^{*}|D_{r,\ell}(b)|^2
\ll_{A,w}
\tau(r)^{2C_0}\frac{U^2}{(\log x)^A}.
}
\tag{14}
\]

No \(x^\varepsilon\) has been inserted.

---

## 7. Gram positivity

For fixed \(\ell\), choose a finite common multiple \(L_0\) of all \(\ell r\) and \(\ell s\) in the support. For

\[
g_r(v):=\frac{\mathbf 1_{(v,\ell r)=1}}{\phi(\ell r)},
\]

one has

\[
\begin{aligned}
\frac1{L_0}\sum_{v\bmod L_0}g_r(v)g_s(v)
&=
\frac1{\phi(\ell r)\phi(\ell s)}
\prod_{p\mid\operatorname{lcm}(\ell r,\ell s)}
\left(1-\frac1p\right)\\
&=
\frac{\phi(\ell rs)}
{\ell rs\,\phi(\ell r)\phi(\ell s)}
=c_\ell(r,s).
\end{aligned}
\tag{15}
\]

The last equality uses only that \(\phi(m)/m\) depends on the set of prime divisors. Repeated prime factors are therefore harmless.

For example, take \(\ell=4\) and \(r=s=2\). Then

\[
c_4(2,2)
=
\frac{\phi(16)}
{16\phi(8)^2}
=
\frac8{16\cdot4\cdot4}
=\frac1{32}.
\]

On the other hand, averaging over \(v\bmod8\),

\[
\frac18\sum_{v\bmod8}
\left(\frac{\mathbf1_{(v,8)=1}}4\right)^2
=
\frac18\cdot4\cdot\frac1{16}
=\frac1{32}.
\]

Now define

\[
K_{r,s}:=\sum_{b\bmod\ell}^{*}
D_{r,\ell}(b)\overline{D_{s,\ell}(b)}.
\]

The matrices \((c_\ell(r,s))\) and \((K_{r,s})\) are both Gram matrices. Their entrywise product is the Gram matrix of the tensor-product vectors, hence is positive semidefinite. Therefore, for every complex sequence \(\eta(r)\),

\[
\sum_{r,s}
\eta(r)\overline{\eta(s)}
c_\ell(r,s)
\sum_{b\bmod\ell}^{*}
D_{r,\ell}(b)\overline{D_{s,\ell}(b)}
\ge0.
\tag{16}
\]

No coprimality of \(r\) and \(s\), and no equality \(r=s\), has been inserted. Since \(\psi\ge0\), \(\phi(\ell)>0\), and \(h_0=\int\psi\ge0\), (16) gives

\[
\boxed{P\ge0.}
\]

---

## 8. Pricing \(P\)

First,

\[
\frac{\phi(\ell rs)}{\ell rs}
\le \frac{\phi(\ell)}{\ell}.
\]

Together with

\[
\phi(\ell r)\ge\phi(\ell)\phi(r),\qquad
\phi(\ell s)\ge\phi(\ell)\phi(s),
\]

this gives

\[
\boxed{
\phi(\ell)c_\ell(r,s)
\le
\frac1{\ell\,\phi(r)\phi(s)}.
}
\tag{17}
\]

For fixed \(\ell,d\), put \(\mathcal V_{r,\ell}\) as above. By Cauchy in the reduced residue variable,

\[
\left|
\sum_{b\bmod\ell}^{*}
D_{r,\ell}(b)\overline{D_{s,\ell}(b)}
\right|
\le
\mathcal V_{r,\ell}^{1/2}\mathcal V_{s,\ell}^{1/2}.
\]

Hence (17) gives

\[
\begin{aligned}
&\phi(\ell)
\left|
\sum_{r,s}
\eta_d(r)\overline{\eta_d(s)}
c_\ell(r,s)
\sum_b D_{r,\ell}(b)\overline{D_{s,\ell}(b)}
\right|\\
&\qquad\le
\frac1\ell
\left(
\sum_{r\sim R}
\frac{|\eta_d(r)|}{\phi(r)}
\mathcal V_{r,\ell}^{1/2}
\right)^2.
\end{aligned}
\tag{18}
\]

Now use the stated pointwise bound:

\[
|\eta_d(r)|
\le \tau(dr)^{b_0}
\le \tau(d)^{b_0}\tau(r)^{b_0}.
\]

Since \(r\sim R\) and \(1/\phi(r)\le\tau(r)/r\),

\[
\frac{|\eta_d(r)|}{\phi(r)}
\ll
\frac{\tau(d)^{b_0}\tau(r)^{b_0+1}}R.
\]

Therefore

\[
\begin{aligned}
\sum_{r\sim R}
\frac{|\eta_d(r)|^2}{\phi(r)^2}
&\ll
\frac{\tau(d)^{2b_0}}{R^2}
\sum_{r\sim R}\tau(r)^{2b_0+2}\\
&\ll
\frac{\tau(d)^{2b_0}(\log x)^{C_{\rm av}}}{R}.
\end{aligned}
\tag{19}
\]

Applying Cauchy in \(r\) to (18), using (19), gives

\[
\phi(\ell)
\left|
\sum_{r,s}\cdots
\right|
\ll
\frac{\tau(d)^{2b_0}(\log x)^{C_{\rm av}}}
{R\ell}
\sum_{r\sim R}\mathcal V_{r,\ell}.
\tag{20}
\]

This explicitly prices \(\eta_d\); it is not placed in an implicit constant.

For a fixed \(\ell=qd\), the number of possible factorizations is at most \(\tau(\ell)\), and \(d\mid\ell\) implies \(\tau(d)\le\tau(\ell)\). Consequently,

\[
\sum_{\substack{qd=\ell\\q\sim Q,\ d\sim D}}
\tau(d)^{2b_0}
\le \tau(\ell)^{2b_0+1}.
\tag{21}
\]

Supported gcd restrictions can only reduce this count. Since \(\ell\asymp Y\) in the stated support,

\[
\frac1\ell\ll\frac1Y.
\]

Thus, after summing \(q,d\), retaining the multiplicity of factorizations,

\[
P
\ll
\frac{V(\log x)^{C_{\rm av}}}{YR}
\sum_{r\sim R}
\sum_{\ell\le8Y}
\tau(\ell)^{2b_0+1}\mathcal V_{r,\ell}.
\tag{22}
\]

If desired, insert any fixed power \(\tau(r)^{2B_0}\ge1\). Taking, for example, \(B_0=b_0\), this implies the source-shaped estimate

\[
\boxed{
P\ll
\frac{V(\log x)^{C_{\rm av}}}{YR}
\sum_{r\sim R}\tau(r)^{2B_0}
\sum_{\ell\le8Y}
\tau(\ell)^{2B_0+1}
\sum_{b\bmod\ell}^{*}|D_{r,\ell}(b)|^2.
}
\tag{23}
\]

The source's exponent \(2\) on the logarithm can be replaced by the fixed exponent \(C_{\rm av}\) coming from the chosen divisor-moment estimate. This is only a fixed-log difference.

---

## 9. Final combination

Apply (14) with

\[
w=2B_0+1.
\]

For any \(A'>0\),

\[
\sum_{\ell\le8Y}
\tau(\ell)^{2B_0+1}\mathcal V_{r,\ell}
\ll_{A'}
\tau(r)^{2C_0}\frac{U^2}{(\log x)^{A'}}.
\]

Substituting into (23),

\[
P
\ll
\frac{VU^2(\log x)^{C_{\rm av}-A'}}{YR}
\sum_{r\sim R}\tau(r)^{2B_0+2C_0}.
\]

The divisor mean gives

\[
\sum_{r\sim R}\tau(r)^{2B_0+2C_0}
\ll R(\log x)^{C_{\rm div}}.
\]

Therefore

\[
P
\ll
\frac{VU^2}{Y}
(\log x)^{C_{\rm av}+C_{\rm div}-A'}.
\]

Given any target exponent \(A\), choose

\[
A'>A+C_{\rm av}+C_{\rm div}.
\]

Then

\[
\boxed{
0\le P\ll_A \frac{VU^2}{Y(\log x)^A}.
}
\]

All constants are uniform in the moving \(a\); the only \(a\)-dependence in the displayed data is through supported gcd conditions and the bounded sequence \(\eta_d\), which was explicitly priced.

---

## Conclusion and earliest uncontrolled item

Under the exact auxiliary SW hypothesis, the full positive principal-variance estimate follows. The conductor expansion, large-conductor MLS estimate, small-conductor SW estimate, divisor-weight restoration, Gram positivity, and the \(r,q,d\) pricing all close at the required scale.

The fixed-log discrepancies are minor:

- the large-conductor sum is \(U^2(\log x)^{2-b}+UY\), with any extra fixed log on \(UY\) absorbed by \(Y/U\le x^{-\delta}\);
- the divisor Cauchy in \(r\) may give a fixed power of \(\log x\) instead of the source's \((\log x)^2\);
- both are absorbed by the arbitrary SW saving \(B\).

Without the SW hypothesis, the earliest uncontrolled contribution is precisely the small-conductor character sum for

\[
2\le f\le(\log x)^b.
\]

That is the conditional input, not a newly proved source theorem. The conductor-\(1\) mode has been removed exactly by the definition of \(D_{r,\ell}\); restoring it to a different “full variance” is outside this argument.
