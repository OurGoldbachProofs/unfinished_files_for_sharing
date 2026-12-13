## Scoped conclusion

The one-long and two-long alternatives both survive the local audit, provided “exact coprime mean” is normalized by exactly one factor \(1/\varphi(q)\). With that normalization, the progression, Kloosterman, Brun, and power-saving estimates are mutually compatible. The no-medium contribution is empty when there are three or more labelled original-prime groups.

There are two useful sharpenings/clarifications:

1. The six-variable count is correct, but after proper prime powers are removed, the actual prime support is much more rigid than the source’s loose slot argument: in each Heath–Brown group, the prime must occur in the \(\log\) convolution variable; all \(1\)- and \(\mu_Z\)-variables are \(1\). Thus two long variables cannot occur in one original group.
2. The distinction between the raw coprime sum and the normalized exact mean is essential. If the raw sum in the Brun equations were used as \(M_q\), the one-variable core claim would already be false. A concrete \(q=3\) example is given below.

This is only a local verification of the scoped no-medium branch. It does not verify the current-medium branch, the upper-coefficient tensor, the root replacement by an unrestricted prime-product mean, the whole proposition, or any \(G(a)\) claim.

---

## 1. Slot count, long slots, and complementary products

### 1.1 Number of variables in one order-three group

For the \(j\)-th term in
\[
\Lambda=\sum_{j=1}^3(-1)^{j-1}\binom3j
\mu_Z^{*j}*1^{*(j-1)}*\log,
\]
the variables are:

\[
\begin{array}{c|c|c|c|c}
j&\mu_Z\text{-slots}&1\text{-slots}&\log\text{-slot}&\text{total}\\ \hline
1&1&0&1&2\\
2&2&1&1&4\\
3&3&2&1&6
\end{array}
\]

Thus six is the correct maximum. In particular, the two \(1\)-variables in the \(j=3\) term must not be collapsed into one divisor-function slot for this count. The \(\log\) convolution variable is also a genuine variable.

A truncated Möbius variable is bounded by
\[
Z=(2R_i)^{1/3}\ll_k X^{1/3},
\]
because every original chart scale satisfies \(R_i\ll_k X\). Hence it cannot lie above
\[
X^{1/3+\zeta/4}
\]
for large \(X\), so a truncated Möbius slot cannot be long. In the no-medium branch it must therefore lie below \(X^{3\zeta}\).

The remaining possible long variables are consequently the \(1\)- and \(\log\)-slots. A logarithmic factor is harmless: at a dyadic scale it is a smooth twist, and in the actual prime support described below it cancels the outer \(\log p\).

### 1.2 Every original group has a long slot

If an original group had no medium or long slot, all of its at most six slots would be below \(X^{3\zeta}\), and therefore their product would be
\[
\ll X^{18\zeta}.
\]
On the other hand, that product is comparable to the original group scale \(R_i\). Since an original prime is at least \(N^{a_*}\) up to fixed constants and \(X\asymp_k x\ll N\),
\[
\frac{\log R_i}{\log X}\ge a_*-o(1).
\]
The hypothesis
\[
\zeta<\frac{a_*}{100}
\]
gives
\[
18\zeta<\frac{18}{100}a_*<a_*,
\]
so \(X^{18\zeta}\) cannot be comparable to \(R_i\) for large \(N\). Thus every original group has at least one long slot.

This is where the factor six matters: the required inequality is \(18\zeta<a_*\), and the stated \(\zeta<a_*/100\) is more than sufficient.

### 1.3 At most two long slots globally

A long slot has scale
\[
U>X^{1/3+\zeta/4}.
\]
Three long slots would have product
\[
>X^{1+3\zeta/4}.
\]
But
\[
x\le 2^{6k-1}X^+=2^{7k-1}X,
\]
where \(k\) is fixed. Therefore
\[
X^{3\zeta/4}>2^{7k-1}
\]
eventually, so three long slots cannot fit inside a complete product of scale \(x\). Hence there are at most two long slots.

### 1.4 Several labelled original primes

Let \(k\) be the number of labelled original-prime groups.

- If \(k=1\), there may be one or two long slots by the loose six-variable count.
- If \(k=2\), each group needs a long slot, so there is exactly one long slot in each group.
- If \(k\ge3\), each group would need a long slot, giving at least three long slots, which is impossible.

Therefore the no-medium branch is empty for \(k\ge3\). This is not an additional estimation case.

### 1.5 Complementary short products

The sharper slot counts are:

- One group, one long slot: at most five short slots, so
  \[
  M\ll X^{15\zeta}.
  \]
- One group, two long slots: at most four short slots, so
  \[
  M\ll X^{12\zeta}.
  \]
- Two groups, one long slot in each: at most ten short slots, so
  \[
  M\ll X^{30\zeta}.
  \]

Since
\[
2^{-7k-1}X\le x\le 2^{7k-1}X,
\]
we have \(X\ll_k x\), and fixed constants can be absorbed into a positive power of \(x\). Thus the source’s rounded bounds follow:
\[
M\le x^{20\zeta}
\]
in the one-long case and
\[
M\le x^{40\zeta}
\]
in the two-long case.

These bounds are conservative. The two-long bound is needed only for two original groups; the loose count allows ten short variables, not forty.

### 1.6 Actual prime support is sharper

After proper prime powers have been deleted, an original argument is a prime \(p\) on a chart \(p\asymp R\). For large \(R\),
\[
p>Z=(2R)^{1/3}.
\]
In any convolution factorization
\[
p=n_1\cdots n_s,
\]
exactly one factor is \(p\) and all others are \(1\).

A \(\mu_Z\)-factor cannot be \(p\), because \(p>Z\). If a \(1\)-factor were \(p\), then the \(\log\)-factor would be evaluated at \(1\), giving \(\log 1=0\). Therefore every nonzero term has \(p\) in the \(\log\)-slot and all other slots equal to \(1\).

Indeed, for each \(j\), the convolution at \(p\) is simply \(\log p\), and
\[
\sum_{j=1}^3(-1)^{j-1}\binom3j=3-3+1=1.
\]
Thus the actual surviving arithmetic factor in one original group is the \(\log\)-slot carrying the original prime. After division by the outer \(\log p\), it is genuinely unweighted.

Consequences:

- One original group cannot actually have two long slots.
- Two original groups have exactly one long \(\log\)-slot each in the no-medium branch.
- At the pure Heath–Brown-factor level, all complementary HB variables are \(1\). Any additional finite tensor/coefficient support must still be included in the short coefficient \(\alpha_m\), so the source’s more general \(x^{20\zeta}\) and \(x^{40\zeta}\) bounds remain safe.

This support observation strengthens, rather than invalidates, the source’s loose classification.

### 1.7 Local \(x\), raised endpoints, and the common roughness threshold

The complete-scale estimate gives
\[
x\asymp_k X.
\]
Thus the local medium bounds follow from the \(X\)-bounds. For example, a long slot satisfies
\[
U>X^{1/3+\zeta/4}\gg_k x^{1/3+\zeta/4},
\]
so one may choose any fixed
\[
\nu<\frac13+\frac{\zeta}{4}
\]
and obtain \(U\ge x^\nu\) eventually.

The raised smooth endpoints only alter fixed powers of \(2\). They do not alter any exponent. In particular:

- \(X^+=2^kX\);
- the endpoint mesh/support constants in \(2^{-7k-1}X\) and \(2^{6k-1}X^+\) are fixed;
- the argument \(2^{6k_*+2}X^+\) in the definition of \(z\) dominates the relevant smooth endpoint when \(k\le k_*\).

Since \(f\) is eventually increasing,
\[
f(x)\le z=f(2^{6k_*+2}X^+).
\]
Also, with \(L=\log\log x\),
\[
\log z\le \frac{2\log x}{L^3}
\]
eventually, because \(\log\log(CX)=\log\log x+o(1)\) for fixed \(C\). Hence
\[
f(x)\le z\le x^{2/L^3}.
\]

The trim \(\eta\) and the original smooth charts may couple the complete product, but the supplied smooth-profile separation and Mellin-tail moment assumptions allow the long profiles to be treated independently. No sharp coupled group boundary is introduced. The retained support is therefore the product of the original smooth chart supports, together with the complete-product trim, while individual interval restrictions remain individual restrictions.

---

## 2. Exact coprime means and progression cores

### 2.1 The exact mean has one \(1/\varphi(q)\), not zero and not two

For one long variable, the normalized exact coprime mean is
\[
M_q^{(1)}(f)
=
\frac1{\varphi(q)}
\sum_{(n,q)=1}f(n/U).
\]
For two long variables, it is
\[
M_q^{(2)}(f,g)
=
\frac1{\varphi(q)}
\sum_{\substack{(n_1,q)=1\\(n_2,q)=1}}
f(n_1/U)g(n_2/V).
\]
There is only one \(1/\varphi(q)\) in the two-variable mean, because the average is over one primitive product residue, not independently over two primitive residues.

#### Normalization test

Take \(q=3\), \(b=1\), and a fixed nonnegative smooth \(f\) with \(\int f=1\). Then
\[
\sum_{n\equiv1\pmod3}f(n/U)=\frac U3+O(N_1(f)),
\]
while the raw coprime sum is
\[
\sum_{(n,3)=1}f(n/U)=\frac{2U}{3}+O(N_1(f)).
\]
Their difference is
\[
\frac U3+O(N_1(f)),
\]
which is not
\[
O\!\left(\left(1+\frac{\tau(3)}{\varphi(3)}\right)N_1(f)\right)
\]
as \(U\to\infty\).

After normalization,
\[
\frac1{\varphi(3)}
\sum_{(n,3)=1}f(n/U)
=
\frac U3+O(N_1(f)),
\]
and the claimed bound is correct.

Thus the sentence following the one-variable core estimates is false if “exact coprime mean” is read as the raw coprime sum. The two-variable Poisson formula shows that the intended meaning is the normalized mean above.

### 2.2 One-variable core

For a primitive residue \(b\),
\[
\sum_{n\equiv b\pmod q}f(n/U)
=
\frac Uq\int f+O(N_1(f)).
\]
Möbius inversion gives
\[
\sum_{(n,q)=1}f(n/U)
=
U\frac{\varphi(q)}q\int f+O(\tau(q)N_1(f)).
\]
Dividing the second equation by \(\varphi(q)\) gives
\[
M_q^{(1)}(f)=\frac Uq\int f
+O\!\left(\frac{\tau(q)}{\varphi(q)}N_1(f)\right).
\]
Therefore, for
\[
b\equiv a\overline m\pmod q,\qquad (m,q)=1,
\]
the discrepancy is
\[
O\!\left(
\left(1+\frac{\tau(q)}{\varphi(q)}\right)N_1(f)
\right).
\]
This is uniform in the moving residue \(b\).

If \((m,q)>1\) while \((a,q)=1\), the congruence has no solution. The corresponding normalized mean term must also be omitted; this is the convention behind “both terms vanish.”

### 2.3 Two-variable periodization

Let
\[
C_{q,b}(f,g)
=
\sum_{n_1n_2\equiv b\pmod q}
f(n_1/U)g(n_2/V),
\qquad (b,q)=1.
\]
Parameterizing unit residue pairs by
\[
n_1\equiv b\overline u,\qquad n_2\equiv u\pmod q
\]
gives
\[
C_{q,b}(f,g)
=
\frac{UV}{q^2}
\sum_{j,k\in\mathbb Z}
\widehat f(jU/q)\widehat g(kV/q)S(bj,k;q).
\]
Averaging over \(b\in(\mathbb Z/q\mathbb Z)^\times\) gives
\[
\frac1{\varphi(q)}
\sum_{b\bmod q}^{*}S(bj,k;q)
=
\frac{c_q(j)c_q(k)}{\varphi(q)}.
\]
Hence the exact discrepancy is
\[
\frac{UV}{q^2}
\sum_{j,k\in\mathbb Z}
\widehat f(jU/q)\widehat g(kV/q)
\left(
S(bj,k;q)
-\frac{c_q(j)c_q(k)}{\varphi(q)}
\right).
\]

### 2.4 Zero and mixed frequencies

Because \(b\) is a unit,
\[
S(bj,0;q)=c_q(bj)=c_q(j),
\]
and
\[
S(0,k;q)=c_q(k).
\]
Moreover,
\[
\frac{c_q(j)c_q(0)}{\varphi(q)}=c_q(j),
\qquad
\frac{c_q(0)c_q(k)}{\varphi(q)}=c_q(k).
\]
Thus both axes cancel identically, including the zero frequency:
\[
S(0,0;q)=\varphi(q)
=\frac{\varphi(q)^2}{\varphi(q)}.
\]
This remains true when \(b=a\overline m\) moves with \(m\), because \(b\) remains a unit.

For \(jk\ne0\),
\[
|S(bj,k;q)|
\le \tau(q)\sqrt q\,(bj,k,q)^{1/2}
=
\tau(q)\sqrt q\,(j,k,q)^{1/2}.
\]
Writing
\[
H_f=\frac qU,\qquad H_g=\frac qV,
\]
the divisor-restricted Fourier sums satisfy
\[
\sum_{\substack{j\ne0\\d\mid j}}
\left(1+\frac{|j|}{H_f}\right)^{-2}
\ll \frac{H_f}{d},
\]
and similarly for \(k\). Expanding the common divisor gives
\[
\frac{UV}{q^2}
\tau(q)\sqrt q
\frac{q}{U}\frac{q}{V}
\sum_{d\mid q}d^{-3/2}
\ll \tau(q)\sqrt q.
\]
Thus the Kloosterman part contributes
\[
\ll N_2(f)N_2(g)\tau(q)\sqrt q.
\]

For the Ramanujan part, use
\[
|c_q(j)|\le(j,q)
=\sum_{d\mid(j,q)}\varphi(d).
\]
Then
\[
\sum_{j\in\mathbb Z}|c_q(j)|
\left(1+\frac{|j|}{H_f}\right)^{-2}
\ll
H_f\sum_{d\mid q}\frac{\varphi(d)}d
\ll H_f\tau(q).
\]
The two axes and prefactor give
\[
\frac{UV}{q^2}\frac1{\varphi(q)}
H_fH_g\tau(q)^2
=
\frac{\tau(q)^2}{\varphi(q)}.
\]
Therefore the per-modulus error is
\[
E_q^{(2)}
\ll
N_2(f)N_2(g)
\left(
\tau(q)\sqrt q+\frac{\tau(q)^2}{\varphi(q)}
\right).
\]
For \(q=1\), the discrepancy is identically zero.

### 2.5 Modulus summation

Under the supplied finite-weight hypothesis
\[
|\rho_N(q)|\le \tau(q)^J(\log x)^B,\qquad q\le D,
\]
standard divisor-sum estimates give, for fixed \(K\),
\[
\sum_{q\le D}\tau(q)^K\ll D(\log x)^{C_K},
\]
\[
\sum_{q\le D}\frac{\tau(q)^K}{q}\ll(\log x)^{C_K},
\]
and
\[
\sum_{q\le D}\frac{\tau(q)^K}{\varphi(q)}
\ll(\log x)^{C_K}.
\]
The last estimate follows from
\[
\frac1{\varphi(q)}
\ll \frac{\log\log(3q)}q.
\]

Hence
\[
\sum_{q\le D}|\rho_N(q)|\,|E_q^{(1)}|
\ll D(\log x)^{C'},
\]
and
\[
\sum_{q\le D}|\rho_N(q)|\,|E_q^{(2)}|
\ll
\left(D^{3/2}+(\log x)^{C'}\right)(\log x)^C
\ll D^{3/2}(\log x)^{C'}.
\]
No cancellation in \(\rho_N(q)\) is used.

If
\[
\sum_m|\alpha_m|\ll M(\log x)^C,
\]
the summed one- and two-variable core errors are therefore
\[
O(MD(\log x)^{C'})
\]
and
\[
O(MD^{3/2}(\log x)^{C'}).
\]

### 2.6 Brun divisor pairs and quotient scales

For one variable, expanding \(G_z(n)\) introduces one divisor \(d\le y\). Writing \(n=dn'\) changes
\[
f(n/U)
\quad\text{into}\quad
f\!\left(\frac{n'}{U/d}\right),
\]
so the normalized profile is at scale \(U/d\). The norm \(N_1(f)\) is unchanged.

For two variables, each term in
\[
G_1U_2+U_1G_2
\]
introduces a pair \(d_1,d_2\le y\), and the profiles move to scales
\[
U/d_1,\qquad V/d_2.
\]
The progression residue changes from
\[
a\overline m
\quad\text{to}\quad
a\overline{md_1d_2}
\]
when this product is coprime to \(q\). If a divisor shares a prime with \(q\), the primitive congruence term vanishes. The core estimates are uniform in the resulting primitive residue.

There are two terms in the product gap, but only a fixed factor \(2\), and each support has at most \(y\) possible divisors. Thus the divisor-pair cost is at most
\[
O(y^2),
\]
not \(y^4\) or a factor involving \(2^{\pi(z)}\).

---

## 3. Brun polynomials and restoration of roughness

### 3.1 Parity and signs

Here
\[
h=2\lfloor L^2\rfloor
\]
is even, and
\[
r=h+1
\]
is odd. Therefore
\[
\lambda^+(d)-\lambda^-(d)
=
-\mu(d)\mathbf 1_{\omega(d)=r}
=
\mathbf 1_{\omega(d)=r}.
\]
Consequently,
\[
G_z(n)
=
\sum_{\substack{d\mid n\\d\mid P(z)\\\omega(d)=r}}1
=
\binom{\omega_{\rm pf}((n,P(z)))}r
\ge0.
\]

The lower polynomial is
\[
L_z=U_z-G_z,
\]
so it need not be nonnegative. The order relation
\[
L_z\le r_z\le U_z
\]
is the usual Bonferroni ordering: \(h\) is even and \(h+1\) is odd.

The finite inclusion-exclusion gap is
\[
0\le A_q-V_q\le g_q.
\]
Because \(r\) is odd, the first omitted inclusion-exclusion term is positive. The bound
\[
g_q
\le
\frac{\left(\sum_{p\le z}1/p\right)^r}{r!}
\]
is uniform in the primes excluded by \(q\).

With \(L=\log\log x\),
\[
\sum_{p\le z}\frac1p\ll L,
\]
and
\[
r\asymp L^2.
\]
Thus
\[
\log \epsilon_x
\le
r(\log CL-\log r+1)
\le
-cL^2\log L
\]
eventually. Hence
\[
\epsilon_x\le \exp(-cL^2\log L),
\]
which is smaller than every fixed power of \(1/\log x\).

### 3.2 Support below \(y=z^{h+1}\)

Every divisor in \(\lambda^+\) has at most \(h\) prime factors, and every divisor in \(\lambda^-\) or \(G\) has at most \(h+1=r\) prime factors. Therefore all are bounded by
\[
z^r=y.
\]
Using
\[
\log z\le\frac{2\log x}{L^3},
\qquad
r\le2L^2+1,
\]
gives
\[
\log y
=r\log z
\le
\frac{4\log x}{L}
+\frac{2\log x}{L^3}.
\]
Thus
\[
y=x^{o(1)}.
\]
In particular, \(y\) is eventually smaller than \(x^\delta\) for every fixed \(\delta>0\).

### 3.3 Raw and normalized Brun means

The source’s equations
\[
\sum_{(n,q)=1}F(n/U)U_z(n)
=
U\frac{\varphi(q)}qA_q\int F
+O(y\tau(q)N_1(F))
\]
and
\[
\sum_{(n,q)=1}F(n/U)G_z(n)
=
U\frac{\varphi(q)}qg_q\int F
+O(y\tau(q)N_1(F))
\]
are correct as raw coprime-sum identities.

For the exact mean, one must divide by \(\varphi(q)\):
\[
M_q^{(1)}(FU_z)
=
\frac UqA_q\int F
+O\!\left(\frac{y\tau(q)}{\varphi(q)}N_1(F)\right),
\]
\[
M_q^{(1)}(FG_z)
=
\frac Uqg_q\int F
+O\!\left(\frac{y\tau(q)}{\varphi(q)}N_1(F)\right).
\]

For two variables, the normalized mean factorizes as
\[
M_q^{(2)}(F_1F_2)
=
\frac1{\varphi(q)}
\left(\sum_{(n_1,q)=1}F_1(n_1/U)\right)
\left(\sum_{(n_2,q)=1}F_2(n_2/V)\right).
\]
For example,
\[
M_q^{(2)}(FG_1U_2)
\]
has main term
\[
\frac{UV\varphi(q)}{q^2}g_qA_q
\]
and errors bounded by
\[
\ll
y\tau(q)\left(\frac{U+V}{q}\right)
+
\frac{y^2\tau(q)^2}{\varphi(q)},
\]
up to fixed profile norms. The other term \(U_1G_2\) is identical.

Thus:

- the raw coprime factors supply \(\varphi(q)/q\) twice;
- the exact product-residue mean supplies one further \(1/\varphi(q)\);
- the resulting main factor is \(\varphi(q)/q^2\), not \(\varphi(q)^2/q^2\) and not \(1/q^2\).

The modulus sums are logarithmic because
\[
\sum_{q\le D}|\rho(q)|\frac{\varphi(q)}{q^2}
\ll
\sum_{q\le D}\frac{\tau(q)^J}{q}
\ll(\log x)^C,
\]
and
\[
\sum_{q\le D}|\rho(q)|\frac{\tau(q)^K}{\varphi(q)}
\ll(\log x)^C.
\]

This is the normalization that yields the source’s final mean-error terms without an extra factor \(D\).

### 3.4 Product comparison

The valid pointwise comparison is
\[
0\le U_1U_2-r_1r_2
\le G_1U_2+U_1G_2.
\]
Indeed,
\[
U_1U_2-r_1r_2
=(U_1-r_1)U_2+r_1(U_2-r_2),
\]
and
\[
U_i-r_i\le U_i-L_i=G_i,\qquad r_i\le U_i.
\]
No product of the possibly negative lower polynomials is used.

For complex long profiles, choose nonnegative smooth majorants. If \(C_q\) is the positive congruence functional and \(M_q\) the positive normalized mean, then
\[
|(C_q-M_q)(H)|
\le
|(C_q-M_q)(|H|)|
+2M_q(|H|).
\]
The first term is handled by the progression/Kloosterman core after divisor expansion; the second by the normalized Brun means.

The resulting estimates are
\[
\ll(\log x)^{C'}
\left\{
MU\epsilon_x+My+MyD
\right\}
\]
for one long variable and
\[
\ll(\log x)^{C'}
\left\{
MUV\epsilon_x+M(U+V)y+My^2+My^2D^{3/2}
\right\}
\]
for two.

No factor \(UV\), \(U\), or \(V\) remains in the Kloosterman core because
\[
\frac{UV}{q^2}\cdot\frac qU\cdot\frac qV=1.
\]
The factors enter only through the exact mean and the size of the short coefficient.

---

## 4. Sharp individual intervals

Let
\[
\delta=(\log x)^{-B}.
\]
A sharp interval at scale \(U\) can be replaced by a smooth profile with endpoint error bounded by nonnegative strips of normalized width \(O(\delta)\). If the interval is shorter than \(\delta\), one strip covers it.

For such strips:

- integral: \(O(\delta)\);
- first-derivative \(L^1\)-norm: \(O(1)\);
- second-derivative \(L^1\)-norm: \(O(\delta^{-1})\).

The derivative loss is therefore only a fixed power of \(\log x\). It does not enter the main strip mean, which is bounded by \(x\delta\), because that term uses the strip integral rather than its derivative norm.

The density-gap contribution is harmless because, for every fixed \(B\),
\[
\epsilon_x
=
\exp(-cL^2\log L)
\ll
(\log x)^{-B}
=\delta
\]
eventually.

Thus the sharp-interval mean errors are bounded by
\[
(\log x)^{C'}
\{x\delta+M(U+V)y+My^2\}
\]
and
\[
(\log x)^{C'}\{x\delta+My\}
\]
in the two- and one-variable cases, respectively, with additional fixed logarithmic powers in the already power-saving terms.

There is no circular choice of \(B\):

1. First fix the desired logarithmic accuracy \(A\).
2. Choose \(B>A+C\), where \(C\) absorbs the chart, divisor, Fourier, and endpoint losses.
3. The fixed power savings absorb every resulting \(\log^{O(B)}x\) factor.

This handles endpoint-crossing individual intervals. It does not assert anything about arbitrary sharp coupled domains.

---

## 5. Power- and log-loss table

Let
\[
x\asymp MU
\]
in the one-long case and
\[
x\asymp MUV
\]
in the two-long case. Let
\[
D\le x^{\Theta_{\rm loc}},\qquad
\Theta_{\rm loc}<\frac35,
\]
and choose a fixed \(\nu>0\) with
\[
\min(U,V)\ge x^\nu.
\]

Then:

| Term | Size up to fixed powers of \(\log x\) | Required saving |
|---|---:|---|
| One: \(MU\epsilon_x\) | \(x\epsilon_x\) | \(\epsilon_x\ll_A(\log x)^{-A}\) |
| One: \(My\) | \(x^{20\zeta+o(1)}\) | \(20\zeta<1\) |
| One: \(MyD\) | \(x^{20\zeta+\Theta_{\rm loc}+o(1)}\) | \(20\zeta+\Theta_{\rm loc}<1\) |
| Two: \(MUV\epsilon_x\) | \(x\epsilon_x\) | density gap |
| Two: \(M(U+V)y\) | \(x^{1-\nu+o(1)}\) | \(\nu>0\) |
| Two: \(My^2\) | \(x^{40\zeta+o(1)}\) | \(40\zeta<1\) |
| Two: \(My^2D^{3/2}\) | \(x^{40\zeta+\frac32\Theta_{\rm loc}+o(1)}\) | \(40\zeta+\frac32\Theta_{\rm loc}<1\) |
| Sharp strips | \(x(\log x)^{-B}\) | choose \(B>A+C\) |

The source’s conditions
\[
20\zeta+\Theta_{\rm loc}<1,
\qquad
40\zeta+\frac32\Theta_{\rm loc}<1
\]
are sufficient. Since \(\Theta_{\rm loc}<3/5\), the second leaves a positive interval for \(\zeta\). It can also be combined with \(\zeta<a_*/100\) and the earlier finite reserve conditions.

The logarithmic losses are fixed:

- divisor functions in the short coefficient;
- \(\tau(q)^J\) in the modulus weights;
- logarithmically many dyadic charts;
- smooth Mellin/Fourier norms;
- endpoint-strip derivatives.

The density gap is much smaller than any fixed logarithmic loss.

Finally,
\[
x\le CN
\]
and \(\log x\asymp\log N\), so
\[
O_A(x\log^{-A}x)
=
O_A(N\log^{-A}N).
\]

The separately supplied trim, prime-power, and collision terms have their own fixed savings:
\[
N^{1-\kappa_0+o(1)},\qquad
N^{-a_*/2+o(1)},\qquad
N^{\theta_*+o(1)}.
\]
They are not consequences of the no-medium core calculation itself.

---

## 6. Residual self-audit

### Zero frequency

The two-variable zero-frequency term cancels:
\[
S(0,0;q)=\varphi(q)
=\frac{c_q(0)^2}{\varphi(q)}.
\]
Both axes cancel separately. No main term is inadvertently counted as error.

### Exact intermediate product equal to \(N\)

There are two distinct issues:

1. If a complete convolution product equals the coefficient argument \(N\), it is the exact-product collision in \(W_N\). The source separates it and bounds it by \(N^{\theta_*+o(1)}\). It should not be reintroduced into the generic progression estimate.
2. If an intermediate factor product happens to equal the physical residue \(a=N\), then for primitive moduli \((N,q)=1\), the residue
   \[
   b=N\overline m\pmod q
   \]
   remains a unit. The Kloosterman and progression estimates are uniform in this residue. No singular case occurs.

### Exclusion of \((m,q)>1\)

For primitive \(a\), a nonunit multiplier gives no congruence solution. The corresponding normalized mean term is defined to be absent. After Brun substitution \(m\mapsto md_1d_2\), any divisor sharing a prime with \(q\) similarly gives a vanishing term. This is why the exact means involve only \((d,q)=1\) and hence \(A_q,g_q\), not the unrestricted divisor sums.

### Lower Brun polynomial

The lower polynomial is not assumed nonnegative. Its sign is correctly avoided by using
\[
U_1U_2-r_1r_2\le G_1U_2+U_1G_2.
\]
The positivity of \(G_z\) depends on \(h\) being even and \(r=h+1\) odd; that parity is correct.

### Growth of \(z^{h+1}\)

\[
z^{h+1}=z^r=y=x^{o(1)}.
\]
The explicit upper bound is approximately
\[
y\le x^{4/L+2/L^3}.
\]
Thus it can be placed beside any fixed positive power saving.

### Mixed Fourier frequencies

The only Kloosterman terms are \(jk\ne0\). The common divisor is
\[
(bj,k,q)=(j,k,q)
\]
because \(b\) is a unit. The divisor sum contributes
\[
\sum_{d\mid q}d^{-3/2}\le\zeta(3/2),
\]
not an additional \(q^\epsilon\) or divisor-pair factor.

### Remaining free indices

- \(q\): costs \(D\) in the one-variable core and \(D^{3/2}\) in the two-variable core.
- \(m\): absorbed by \(\sum|\alpha_m|\ll M\log^C x\).
- One Brun divisor: costs at most \(y\).
- Two Brun divisors: cost at most \(y^2\).
- \(j,k\): absolutely convergent Fourier sums; no residual summation remains.
- Divisors \(d\mid q\): absorbed into \(\tau(q)\) or \(\zeta(3/2)\).
- Dyadic charts: logarithmically many.
- Mellin/Fourier separation: supplied fixed-norm/tail assumption.

No unaccounted summation over all original primes is introduced.

---

## Final local verdict

### Verified local facts

- The maximum of six HB variables per group is correct.
- No medium slots force at least one long slot per original group.
- There are at most two long slots globally.
- Three or more original-prime groups contribute nothing to this branch.
- The complementary-product bounds \(x^{20\zeta}\) and \(x^{40\zeta}\) follow, with sharper counts available.
- The actual prime support forces the surviving HB factor in each group to be the \(\log\)-slot.
- The exact one- and two-variable progression means have the stated error bounds when normalized by exactly one \(1/\varphi(q)\).
- Both Fourier axes cancel for moving primitive \(b\).
- The Kloosterman bound gives \(D^{3/2}\), with no lost \(U\) or \(V\).
- The Brun signs, density gap, divisor support, and roughness restoration are consistent.
- Both one-long and two-long alternatives attain the required fixed power/log savings.
- Sharp individual intervals can be restored without a circular choice of \(B\).

### Essential normalization clarification

The raw coprime identities retain \(\varphi(q)/q\), but the exact primitive-residue mean additionally has one factor \(1/\varphi(q)\). The \(q=3\) example shows that this cannot be omitted. With the normalization forced by the two-variable Poisson formula, the final Brun error estimates are correct.

### Supplied assumptions, not re-proved here

- The finite modulus-weight support and divisor bounds.
- The complete-product trim bound.
- Smooth original-profile separation and Mellin-tail moments.
- The short-coefficient absolute-mass estimate as realized by the actual tensor.
- The standard Weil bound, used above.
- The separately supplied collision and prime-power estimates.

### Not established by this audit

- The current-medium spectral branch.
- The actual upper-coefficient tensor estimate.
- Replacement of the exact coprime mean by an unrestricted prime-product mean.
- The complete prime-product proposition.
- Any whole-paper or \(G(a)\) acceptance.

Thus the correctly normalized one- and two-long no-medium branches are locally coherent; no compatible counterexample to their intermediate inequalities was found.
