# Independent verdict

The conditional conclusion is correct, but the untrusted proof is not correct verbatim.

The root-reported small-conductor loss is real. After
\[
|T_r(f,k,\chi)|\ll_B \tau(r)^{C_0}\phi(f)U\tau(k)^{C_0}(\log x)^{-B},
\]
squaring contributes \(\phi(f)^2\), and summing over primitive characters contributes another factor
\[
\#\{\chi\bmod f\}^{*}=\varphi^*(f)\le \varphi(f).
\]
Thus the factor in candidate §5 is
\[
\frac{\varphi(f)^3}{\varphi(fk)},
\]
not \(\varphi(f)/\varphi(fk)\). Since
\[
\varphi(fk)\ge \varphi(f)\varphi(k),
\]
this is at most \(\varphi(f)^2/\varphi(k)\), and
\[
\sum_{f\le\Lambda}\varphi(f)^2\ll \Lambda^3.
\]
Therefore the small-conductor logarithmic exponent is \(3b+M-2B\), not \(b+M-2B\). This is a finite logarithmic repair, not a target-scale obstruction: one chooses the SW saving \(B\) after fixing \(b\).

There is also a harmless but genuine dummy-variable ambiguity in the candidate’s “equivalent” conductor display. It should use a conductor dummy \(f\) and put \(k=\ell/f\), or sum over distinct pairs \(f,k\) with \(\ell=fk\), rather than using \(f\) both as a fixed modulus and as a summation variable.

After these corrections, no further lost \(f,k,r,\ell\) factor appears. The full conditional bound follows.

---

## 1. Scope and inputs

The proof below is conditional on exactly:

1. the displayed auxiliary SW hypothesis;
2. the supplied primitive multiplicative large sieve;
3. the supplied fixed-power divisor-moment estimates.

The Chan release is used only for notation and for the source-shaped intermediate estimate. Its positive rough-slot SW assertion is not used as a proved theorem. Nothing here addresses S3 cleaning, E1, spectral theory, physical coefficients, or a general Goldbach argument.

For fixed \(r,\ell\), write
\[
\mathcal V_{r,\ell}
:=
\sum_{b\bmod\ell}^{*}|D_{r,\ell}(b)|^2.
\]

All constants below are uniform in the moving \(a\); the zero/support restrictions on \(\eta_d\) can only reduce the sums.

---

## 2. Elementary arithmetic inequalities

For positive integers \(m,n\),
\[
\tau(mn)\le \tau(m)\tau(n),
\qquad
\tau(\operatorname{lcm}(m,n))\le \tau(m)\tau(n).
\]
This is primewise, since
\[
a+b+1\le (a+1)(b+1),\qquad
\max(a,b)+1\le (a+1)(b+1).
\]

Also,
\[
\boxed{\varphi(mn)\ge \varphi(m)\varphi(n)}
\]
without any coprimality assumption. Indeed, for a prime occurring to positive exponents \(a,b\) in both,
\[
\frac{\varphi(p^{a+b})}{\varphi(p^a)\varphi(p^b)}
=\frac p{p-1}\ge1,
\]
and there is equality when the prime occurs in only one factor.

For example,
\[
\varphi(18)=6>\varphi(3)\varphi(6)=4.
\]
Likewise, with \((r,\ell)>1\),
\[
\varphi(60)=16>\varphi(6)\varphi(10)=8.
\]
Thus no false product formula will be used.

Finally,
\[
\frac n{\varphi(n)}
=\prod_{p\mid n}\frac p{p-1}
\le 2^{\omega(n)}
\le \tau(n),
\]
so
\[
\frac1{\varphi(n)}\le \frac{\tau(n)}n,
\qquad
\sum_{n\le T}\frac1{\varphi(n)}
\ll \log^2(2T).
\]

---

## 3. Inheritance of SW by the \(r\)-restricted sequence

Set
\[
\beta_r(n):=\tau(r)^{-C_0}\alpha(n)\mathbf 1_{(n,r)=1}.
\]
Let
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
The main terms also agree, because
\[
(n,fk)=1,\ (n,r)=1
\quad\Longleftrightarrow\quad
(n,fK)=1.
\]
Applying the assumed SW estimate with auxiliary modulus \(K\), and then dividing by \(\tau(r)^{C_0}\), gives
\[
\begin{aligned}
&\left|
\sum_{\substack{n\equiv b\pmod f\\(n,k)=1}}\beta_r(n)
-\frac1{\varphi(f)}
\sum_{(n,fk)=1}\beta_r(n)
\right|\\
&\qquad\ll_B
U\frac{\tau(\operatorname{lcm}(k,r))^{C_0}}
{\tau(r)^{C_0}}(\log x)^{-B}\\
&\qquad\le
U\tau(k)^{C_0}(\log x)^{-B}.
\end{aligned}
\tag{3.1}
\]

Now let \(f>1\), let \(\chi\) be primitive modulo \(f\), and define
\[
T_r(f,k,\chi)
:=
\sum_n\alpha(n)\mathbf 1_{(n,r)=1}\chi(n)\mathbf 1_{(n,k)=1}.
\]
Splitting modulo \(f\), only reduced classes contribute because \(\chi\) vanishes off the units. By (3.1),
\[
\begin{aligned}
\tau(r)^{-C_0}T_r(f,k,\chi)
&=
\sum_{b\bmod f}^{*}\chi(b)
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
Consequently,
\[
\boxed{
|T_r(f,k,\chi)|
\ll_B
\tau(r)^{C_0}\varphi(f)U\tau(k)^{C_0}(\log x)^{-B}.
}
\tag{3.2}
\]
There is no additional \(\tau(f)\)- or \(\tau(r)\)-loss.

---

## 4. Exact conductor expansion

For a character \(\xi\bmod\ell\), put
\[
S_{r,\ell}(\xi)
:=
\sum_n\alpha(n)\mathbf 1_{(n,r)=1}\xi(n).
\]
Finite orthogonality on \((\mathbb Z/\ell\mathbb Z)^\times\) gives
\[
A_r(b)
=
\frac1{\varphi(\ell)}
\sum_{\xi\bmod\ell}\overline{\xi(b)}S_{r,\ell}(\xi).
\]
The principal character \(\xi_0\bmod\ell\) satisfies
\[
\xi_0(n)=\mathbf 1_{(n,\ell)=1},
\]
and hence
\[
S_{r,\ell}(\xi_0)
=
\sum_{(n,\ell r)=1}\alpha(n)
=B_r.
\]
Therefore
\[
D_{r,\ell}(b)
=
\frac1{\varphi(\ell)}
\sum_{\substack{\xi\bmod\ell\\\xi\ne\xi_0}}
\overline{\xi(b)}S_{r,\ell}(\xi).
\]
Parseval gives
\[
\mathcal V_{r,\ell}
=
\frac1{\varphi(\ell)}
\sum_{\substack{\xi\bmod\ell\\\xi\ne\xi_0}}
|S_{r,\ell}(\xi)|^2.
\tag{4.1}
\]

Every character modulo \(\ell\) is induced from a unique primitive character. If its conductor is \(f\mid\ell\), put
\[
k=\frac{\ell}{f}.
\]
Then
\[
\xi(n)=\chi(n)\mathbf 1_{(n,k)=1},
\tag{4.2}
\]
where \(\chi\) is primitive modulo \(f\). This remains valid when \((f,k)>1\): the primitive character already vanishes at primes dividing \(f\), while the indicator supplies the required vanishing at primes dividing \(k\).

Thus the exact expansion is
\[
\boxed{
\mathcal V_{r,\ell}
=
\frac1{\varphi(\ell)}
\sum_{\substack{f\mid\ell\\f>1}}
\sum_{\chi\bmod f}^{*}
\left|
T_r\!\left(f,\frac{\ell}{f},\chi\right)
\right|^2.
}
\tag{4.3}
\]
Equivalently, using distinct summation variables,
\[
\boxed{
\sum_{\ell\le 8Y}\mathcal V_{r,\ell}
=
\sum_{\substack{fk\le8Y\\f>1}}
\frac1{\varphi(fk)}
\sum_{\chi\bmod f}^{*}
|T_r(f,k,\chi)|^2.
}
\tag{4.4}
\]

### Removal of the conductor-\(1\) mode

The primitive conductor-\(1\) character induces the principal character modulo \(\ell\), whose coefficient is exactly \(B_r\). Since
\[
\sum_{b\bmod\ell}^{*}A_r(b)=B_r,
\]
the subtraction \(B_r/\varphi(\ell)\) removes precisely this mode. This is why \(f=1\) does not occur in (4.3). It is not restored to a larger variance.

### Induced-character tests

For
\[
\ell=15,\qquad f=3,\qquad k=5,
\]
let \(\chi\) be the nontrivial primitive character modulo \(3\). Its induced character modulo \(15\) is
\[
\chi_{15}(n)=\chi(n)\mathbf 1_{(n,5)=1}.
\]
At \(n=5\),
\[
\chi(5)=\chi(2)=-1,
\]
but \(\chi_{15}(5)=0\). Thus dropping the induced coprimality filter changes an actual term.

For an overlapping example,
\[
f=3,\qquad k=6,\qquad \ell=18.
\]
Formula (4.2) remains
\[
\chi_{18}(n)=\chi_3(n)\mathbf 1_{(n,6)=1},
\]
while
\[
\varphi(18)=6\ne\varphi(3)\varphi(6)=4.
\]
No coprimality is being assumed.

---

## 5. Large conductors

Let
\[
\Lambda=(\log x)^b.
\]
Consider a dyadic block
\[
F<f\le2F,\qquad F>\Lambda.
\]
For fixed \(k\), use the sequence
\[
z_n=\alpha(n)\mathbf 1_{(n,r)=1}\mathbf 1_{(n,k)=1}.
\]
This sequence is fixed across all \(f\) in the block. Its support lies in at most \(U+O(1)\) consecutive integers, and
\[
\sum_n|z_n|^2\ll U.
\]
The supplied primitive multiplicative large sieve therefore gives
\[
\sum_{f\le2F}\frac f{\varphi(f)}
\sum_{\chi\bmod f}^{*}
\left|\sum_nz_n\chi(n)\right|^2
\ll U(U+F^2).
\]
Since
\[
\frac1{\varphi(fk)}
\le\frac1{\varphi(f)\varphi(k)}
=\frac{f/\varphi(f)}{f\varphi(k)}
\le \frac{f/\varphi(f)}{F\varphi(k)},
\]
we obtain
\[
\sum_{F<f\le2F}
\frac1{\varphi(fk)}
\sum_{\chi\bmod f}^{*}|T_r(f,k,\chi)|^2
\ll
\frac{U(U/F+F)}{\varphi(k)}.
\tag{5.1}
\]

For this block, \(fk\le8Y\) implies \(k\le8Y/F\). Hence
\[
\begin{aligned}
\mathcal L
&:=
\sum_{\substack{fk\le8Y\\f>\Lambda}}
\frac1{\varphi(fk)}
\sum_{\chi\bmod f}^{*}|T_r(f,k,\chi)|^2\\
&\ll
\sum_F
\left(\frac{U^2}{F}+UF\right)
\sum_{k\le8Y/F}\frac1{\varphi(k)}.
\end{aligned}
\tag{5.2}
\]

For the first term,
\[
\sum_F\frac{U^2}{F}
\sum_{k\le8Y/F}\frac1{\varphi(k)}
\ll
\frac{U^2\log^2x}{\Lambda}
=
U^2(\log x)^{2-b}.
\tag{5.3}
\]
For the second, writing the dyadic blocks from the top downward as \(F\asymp Y2^{-j}\),
\[
\begin{aligned}
\sum_F UF\sum_{k\le8Y/F}\frac1{\varphi(k)}
&\ll
U\sum_F F\log^2\left(2+\frac{8Y}{F}\right)\\
&\ll
UY\sum_{j\ge0}2^{-j}(1+j)^2\\
&\ll UY.
\end{aligned}
\tag{5.4}
\]
Thus
\[
\boxed{
\mathcal L\ll U^2(\log x)^{2-b}+UY.
}
\tag{5.5}
\]
Any cruder fixed logarithm on \(UY\) is also harmless, since
\[
UY\le U^2x^{-\delta}.
\]

---

## 6. Small conductors: corrected factor

For \(2\le f\le\Lambda\), use (3.2). Since
\[
\#\{\chi\bmod f\}^{*}\le\varphi(f),
\]
we have
\[
\begin{aligned}
&\sum_{\substack{fk\le8Y\\2\le f\le\Lambda}}
\frac1{\varphi(fk)}
\sum_{\chi\bmod f}^{*}|T_r(f,k,\chi)|^2\\
&\qquad\ll_B
U^2\tau(r)^{2C_0}(\log x)^{-2B}
\sum_{\substack{fk\le8Y\\2\le f\le\Lambda}}
\frac{\varphi(f)^3\tau(k)^{2C_0}}{\varphi(fk)}.
\end{aligned}
\tag{6.1}
\]
This is the factor missing from the candidate.

Using
\[
\varphi(fk)\ge\varphi(f)\varphi(k),
\]
we get
\[
\frac{\varphi(f)^3}{\varphi(fk)}
\le \frac{\varphi(f)^2}{\varphi(k)}.
\]
Let \(M=M(C_0)\) be a fixed exponent such that
\[
\sum_{k\le T}\frac{\tau(k)^{2C_0}}{\varphi(k)}
\ll (\log(2T))^M.
\]
Then
\[
\begin{aligned}
\mathcal S
&\ll_B
U^2\tau(r)^{2C_0}(\log x)^{M-2B}
\sum_{f\le\Lambda}\varphi(f)^2\\
&\ll
U^2\tau(r)^{2C_0}(\log x)^{M-2B}\Lambda^3.
\end{aligned}
\]
Therefore
\[
\boxed{
\mathcal S
\ll
\tau(r)^{2C_0}U^2
(\log x)^{3b+M-2B}.
}
\tag{6.2}
\]

Combining (5.5) and (6.2), for any prescribed fixed \(K>0\), choose
\[
b=K+3
\]
and then choose the SW saving \(B\) so that
\[
\boxed{
2B\ge 3b+M+K+1.
}
\tag{6.3}
\]
The order matters: \(b\) is fixed first, and the assumed arbitrary SW saving \(B\) is chosen afterward. Then
\[
2-b=-K-1,
\qquad
3b+M-2B\le-K-1,
\]
and \(UY\) is negligible. Hence
\[
\boxed{
\sum_{\ell\le8Y}\mathcal V_{r,\ell}
\ll_K
\tau(r)^{2C_0}\frac{U^2}{(\log x)^K}.
}
\tag{6.4}
\]

No extra \(\tau(r)\)-factor has entered.

---

## 7. Restoring \(\tau(\ell)^w\) without \(x^\varepsilon\)

Since
\[
\sum_{b\bmod\ell}^{*}A_r(b)=B_r,
\]
the vector \(D_{r,\ell}\) is the orthogonal projection of \(A_r\) away from its mean. Therefore
\[
\mathcal V_{r,\ell}
\le
\sum_{b\bmod\ell}^{*}|A_r(b)|^2.
\]
Each reduced residue class modulo \(\ell\) contains at most \(U/\ell+O(1)\) integers from the support interval. Cauchy in each class gives
\[
\sum_{b\bmod\ell}^{*}|A_r(b)|^2
\ll
\left(\frac U\ell+1\right)
\sum_n|\alpha(n)|^2
\ll
\left(\frac U\ell+1\right)U.
\]
In the actual range,
\[
\ell\le8Y\le8Ux^{-\delta},
\]
so
\[
\frac U\ell\ge \frac{x^\delta}{8}.
\]
Thus \(1\ll U/\ell\), and
\[
\boxed{
\mathcal V_{r,\ell}\ll\frac{U^2}{\ell}.
}
\tag{7.1}
\]
This is uniform in \(r\).

For fixed \(w>0\), Cauchy gives
\[
\left(
\sum_{\ell\le8Y}\tau(\ell)^w\mathcal V_{r,\ell}
\right)^2
\le
\left(\sum_{\ell\le8Y}\mathcal V_{r,\ell}\right)
\left(\sum_{\ell\le8Y}\tau(\ell)^{2w}\mathcal V_{r,\ell}\right).
\]
By (7.1) and partial summation of the fixed divisor moment,
\[
\sum_{\ell\le8Y}\tau(\ell)^{2w}\mathcal V_{r,\ell}
\ll
U^2\sum_{\ell\le8Y}\frac{\tau(\ell)^{2w}}{\ell}
\ll_w
U^2(\log x)^{N_w}
\tag{7.2}
\]
for a fixed \(N_w\).

Given a desired weighted saving \(H>0\), choose
\[
K=2H+N_w+1.
\]
Applying (6.4) with this \(K\) gives
\[
\sum_{\ell\le8Y}\tau(\ell)^w\mathcal V_{r,\ell}
\ll_{H,w}
\tau(r)^{C_0}U^2(\log x)^{-H}.
\]
Since \(\tau(r)\ge1\), this implies the requested form
\[
\boxed{
\sum_{\ell\le8Y}\tau(\ell)^w
\sum_{b\bmod\ell}^{*}|D_{r,\ell}(b)|^2
\ll_{H,w}
\tau(r)^{2C_0}\frac{U^2}{(\log x)^H}.
}
\tag{7.3}
\]
No \(x^\varepsilon\) has been inserted.

For completeness, the compatible conductor/SW order for (7.3) is
\[
K=2H+N_w+1,\qquad
b=K+3,\qquad
2B\ge3b+M+K+1.
\tag{7.4}
\]

---

## 8. Exact finite Gram identity and positivity

Fix \(\ell\) and the finite support of the \(r\)'s. Choose a common multiple \(L_0\) of all \(\ell r\) and \(\ell s\). Define
\[
g_r(v):=\frac{\mathbf 1_{(v,\ell r)=1}}{\varphi(\ell r)}.
\]
Then
\[
\begin{aligned}
\frac1{L_0}\sum_{v\bmod L_0}g_r(v)g_s(v)
&=
\frac1{\varphi(\ell r)\varphi(\ell s)}
\frac{\varphi(\operatorname{lcm}(\ell r,\ell s))}
{\operatorname{lcm}(\ell r,\ell s)}\\
&=
\frac1{\varphi(\ell r)\varphi(\ell s)}
\prod_{p\mid\ell rs}\left(1-\frac1p\right)\\
&=
\frac{\varphi(\ell rs)}
{\ell rs\,\varphi(\ell r)\varphi(\ell s)}\\
&=c_\ell(r,s).
\end{aligned}
\tag{8.1}
\]
Only the set of prime divisors matters, so repeated prime factors cause no problem.

For example, with \(\ell=4\) and \(r=s=2\),
\[
c_4(2,2)
=
\frac{\varphi(16)}{16\varphi(8)^2}
=\frac1{32},
\]
and averaging over \(v\bmod8\) gives
\[
\frac18\sum_{v\bmod8}
\left(\frac{\mathbf1_{(v,8)=1}}4\right)^2
=\frac1{32}.
\]

Now define
\[
K_{r,s}^{(\ell)}
:=
\sum_{b\bmod\ell}^{*}
D_{r,\ell}(b)\overline{D_{s,\ell}(b)}.
\]
The matrix \(c_\ell(r,s)\) is a Gram matrix by (8.1), and \(K^{(\ell)}\) is a Gram matrix. Equivalently, the vectors
\[
w_r(v,b):=g_r(v)D_{r,\ell}(b)
\]
have inner product
\[
\langle w_r,w_s\rangle
=
c_\ell(r,s)K_{r,s}^{(\ell)}.
\]
Therefore, for every complex sequence \(\eta(r)\),
\[
\sum_{r,s}
\eta(r)\overline{\eta(s)}
c_\ell(r,s)
\sum_{b\bmod\ell}^{*}
D_{r,\ell}(b)\overline{D_{s,\ell}(b)}
\ge0.
\tag{8.2}
\]
No condition \((r,s)=1\) or \(r=s\) has been imposed.

Since \(\psi\ge0\), \(h_0=\int\psi\ge0\), and \(\varphi(\ell)>0\), each \(q,d\) summand in \(P\) is nonnegative. Thus
\[
\boxed{P\ge0.}
\tag{8.3}
\]

---

## 9. Pricing \(P\)

First,
\[
\frac{\varphi(\ell rs)}{\ell rs}
\le \frac{\varphi(\ell)}{\ell},
\]
because the prime support of \(\ell rs\) contains that of \(\ell\). Together with
\[
\varphi(\ell r)\ge\varphi(\ell)\varphi(r),
\qquad
\varphi(\ell s)\ge\varphi(\ell)\varphi(s),
\]
this gives
\[
\boxed{
\varphi(\ell)c_\ell(r,s)
\le
\frac1{\ell\,\varphi(r)\varphi(s)}.
}
\tag{9.1}
\]

For fixed \(d,\ell\), Cauchy in the reduced residue variable gives
\[
\left|
\sum_{b\bmod\ell}^{*}
D_{r,\ell}(b)\overline{D_{s,\ell}(b)}
\right|
\le
\mathcal V_{r,\ell}^{1/2}\mathcal V_{s,\ell}^{1/2}.
\]
Consequently,
\[
\begin{aligned}
&\varphi(\ell)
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
\frac{|\eta_d(r)|}{\varphi(r)}
\mathcal V_{r,\ell}^{1/2}
\right)^2.
\end{aligned}
\tag{9.2}
\]

The given eta bound and divisor submultiplicativity imply
\[
|\eta_d(r)|
\le \tau(dr)^{b_0}
\le \tau(d)^{b_0}\tau(r)^{b_0}.
\]
Since \(r\sim R\) and \(1/\varphi(r)\le\tau(r)/r\),
\[
\begin{aligned}
\sum_{r\sim R}\frac{|\eta_d(r)|^2}{\varphi(r)^2}
&\le
\frac{\tau(d)^{2b_0}}{R^2}
\sum_{r\sim R}\tau(r)^{2b_0+2}\\
&\ll
\frac{\tau(d)^{2b_0}(\log x)^{C_\eta}}{R}
\end{aligned}
\tag{9.3}
\]
for a fixed exponent \(C_\eta\). Applying Cauchy in \(r\) to (9.2) gives
\[
\boxed{
\varphi(\ell)
\left|
\sum_{r,s}\cdots
\right|
\ll
\frac{\tau(d)^{2b_0}(\log x)^{C_\eta}}
{R\ell}
\sum_{r\sim R}\mathcal V_{r,\ell}.
}
\tag{9.4}
\]
Thus \(\eta_d\) is explicitly priced.

For fixed \(\ell=qd\), the number of possible factorizations is at most \(\tau(\ell)\), because \(d\mid\ell\). Also
\[
\tau(d)\le\tau(\ell).
\]
Hence
\[
\sum_{\substack{qd=\ell\\q\sim Q,\ d\sim D}}
\tau(d)^{2b_0}
\le \tau(\ell)^{2b_0+1}.
\tag{9.5}
\]
Supported gcd restrictions only reduce this count. Since \(\ell\asymp Y\), \(1/\ell\ll1/Y\), and \(\psi,h_0\) are fixed, summing \(q,d\) gives
\[
\boxed{
P
\ll
\frac{V(\log x)^{C_\eta}}{YR}
\sum_{r\sim R}
\sum_{\ell\le8Y}
\tau(\ell)^{2b_0+1}\mathcal V_{r,\ell}.
}
\tag{9.6}
\]
This retains both the original \(\eta_d\) cost and the multiplicity of the factorizations \(qd=\ell\).

Since \(\tau(r)^{2B_0}\ge1\), (9.6) also implies the source-shaped estimate
\[
\boxed{
P\ll
\frac{V(\log x)^{C_\eta}}{YR}
\sum_{r\sim R}\tau(r)^{2B_0}
\sum_{\ell\le8Y}
\tau(\ell)^{2B_0+1}
\sum_{b\bmod\ell}^{*}|D_{r,\ell}(b)|^2
}
\tag{9.7}
\]
for example with \(B_0=b_0\). A fixed logarithmic exponent \(C_\eta\) instead of the source’s \(2\) is immaterial.

---

## 10. Final combination and exact parameter order

Take
\[
w=2b_0+1,\qquad B_0=b_0.
\]
Let \(C_{\mathrm{div}}\) be a fixed exponent such that
\[
\sum_{r\sim R}\tau(r)^{2b_0+2C_0}
\ll R(\log x)^{C_{\mathrm{div}}}.
\]
Given the final target exponent \(A\), set
\[
H=A+C_\eta+C_{\mathrm{div}}+1.
\]
Apply (7.3) with this \(H\). Then
\[
\begin{aligned}
P
&\ll
\frac{VU^2(\log x)^{C_\eta-H}}{YR}
\sum_{r\sim R}\tau(r)^{2b_0+2C_0}\\
&\ll
\frac{VU^2}{Y}
(\log x)^{C_\eta+C_{\mathrm{div}}-H}\\
&\ll_A
\frac{VU^2}{Y(\log x)^A}.
\end{aligned}
\]
Together with (8.3),
\[
\boxed{
0\le P\ll_A\frac{VU^2}{Y(\log x)^A}.
}
\tag{10.1}
\]

For a completely explicit compatible order of parameters, let:

- \(M\) be the fixed exponent in
  \[
  \sum_{k\le T}\frac{\tau(k)^{2C_0}}{\varphi(k)}
  \ll(\log(2T))^M;
  \]
- \(N_w\) be the fixed exponent in
  \[
  \sum_{\ell\le T}\frac{\tau(\ell)^{2w}}{\ell}
  \ll_w(\log(2T))^{N_w}.
  \]

Then choose successively
\[
\begin{aligned}
H&=A+C_\eta+C_{\mathrm{div}}+1,\\
w&=2b_0+1,\\
K&=2H+N_w+1,\\
b&=K+3,\\
2B&\ge 3b+M+K+1.
\end{aligned}
\tag{10.2}
\]
This gives:

- large conductors: exponent \(2-b=-K-1\);
- small conductors: exponent \(3b+M-2B\le-K-1\);
- weighted Cauchy: exponent
  \[
  \frac{N_w-K-1}{2}\le-H-1.
  \]

Thus the stronger SW saving \(B\) is chosen after the conductor cutoff exponent \(b\), exactly as required.

---

## 11. Final audit and scope

The candidate’s only substantive analytic error is the missing primitive-character count in the small-conductor sum. The corrected factor is
\[
\frac{\varphi(f)^3}{\varphi(fk)}
\le \frac{\varphi(f)^2}{\varphi(k)},
\]
leading to \(\Lambda^3\). No analogous loss occurs elsewhere:

- large-conductor characters are already summed inside the supplied MLS;
- the \(k\)-dependence is retained through \(\tau(k)^{2C_0}\) and the weighted \(1/\varphi(k)\) sum;
- the \(r\)-dependence is normalized in the SW inheritance and appears as \(\tau(r)^{2C_0}\);
- the \(qd=\ell\) multiplicity is bounded by \(\tau(\ell)\);
- the \(\eta_d\)-factor is explicitly priced before summation.

The finite Gram identity, including repeated prime factors and non-coprime \(r,s,\ell\), is exact. The conductor-\(1\) character is removed exactly by the definition of \(D_{r,\ell}\); restoring a zero mode to a larger variance is a separate question.

Finally, the hypotheses prove nonnegativity and the upper bound, not strict positivity for every admissible numerical input: for example, \(\alpha\equiv0\) is allowed and gives \(P=0\). If “not identically zero” means that the formal expression is not the zero quadratic form, that is a separate and easy nonvanishing assertion; any nonzero statement for Chan’s actual coefficients must come from the surrounding application.

Therefore the earliest uncontrolled item without the exact SW premise remains the primitive-character contribution for
\[
2\le f\le(\log x)^b.
\]
Conditional on the stated SW, MLS, and divisor-moment inputs, the corrected proof closes at the required scale.
