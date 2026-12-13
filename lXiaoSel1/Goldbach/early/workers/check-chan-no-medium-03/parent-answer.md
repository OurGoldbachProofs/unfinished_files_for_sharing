## Decision card

| Item | Independent decision |
|---|---|
| Scoped no-medium branch | **PASS, conditional on the supplied source premises.** The one- and two-long-variable estimates are algebraically compatible with the exact normalized coprime mean. |
| Prior PASS card’s “actual prime support” sharpening | **REJECT.** It silently retains prime support inside individual Heath–Brown convolution terms. Composite complete products occur termwise and cancel only after the signed Heath–Brown terms are recombined. |
| Effect on the source proof | **None.** The source’s six-variable count, \(K\le2\) deduction, and rounded complementary bounds \(M\le x^{20\zeta}\), \(x^{40\zeta}\) do not require termwise prime support. |
| Mean normalization | The exact mean has **exactly one** factor \(1/\varphi(q)\), even for two long variables. The raw coprime identities retain \(\varphi(q)/q\) per variable and must then be divided once by \(\varphi(q)\). |
| Fourier/Kloosterman algebra | Verified: both axes cancel for moving primitive \(b=a\bar m\), and the per-modulus bound is \(O(\tau(q)\sqrt q+\tau(q)^2/\varphi(q))\). The Weil bound is an external input. |
| Brun restoration | Verified: signs, density gap, \(y=z^{h+1}=x^{o(1)}\), divisor-pair count, product comparison, and sharp-interval restoration are consistent. |
| Actual scoped source error | **None found.** The phrase “exact coprime sums” should not be read as the normalized mean; if it were, the one-variable claim would be false. The two-variable Poisson formula and the definition of \(E_q\) force the normalized reading. |
| Scope | No verdict on the medium branch, low-rank BV/SW branch, unrestricted prime-product mean replacement, the whole proposition, or \(G(a)\). |

---

## 1. Critical issue: prime support is not inherited by an HB summand

The invalid step in the prior PASS card is the assertion that, after deleting proper prime powers, each expanded Heath–Brown term has complete product equal to a prime \(p\), so all convolution variables except the \(\log\)-variable must equal \(1\).

That is true only if one evaluates the identity pointwise at an already restricted prime argument. It is not true in the sequence-level expansion used to obtain nontrivial convolution slots. The prime indicator is represented over all integers by
\[
\mathbf 1_{\mathbb P}(n)
=
\frac{\Lambda(n)}{\log n}
-\text{proper-prime-power correction}.
\]
After expanding \(\Lambda\), an individual convolution term can be nonzero at a composite \(n\) which is not a prime power. Those composite contributions cancel only after the signed \(j=1,2,3\) terms are added.

### Finite counterexample to termwise prime support

Take
\[
R=8,\qquad Z=(2R)^{1/3}=16^{1/3}\in(2,3),
\]
so
\[
\mu_Z(1)=1,\qquad \mu_Z(2)=-1,
\]
and \(\mu_Z\) vanishes otherwise. The source’s identity is valid below \(2R=16\). At the non-prime-power composite \(n=6\),
\[
\begin{aligned}
(\mu_Z*\log)(6)&=\log 2,\\
(\mu_Z^{*2}*1*\log)(6)&=2\log 2,\\
(\mu_Z^{*3}*1^{*2}*\log)(6)&=3\log 2.
\end{aligned}
\]
Since the coefficients in the displayed HB identity are \(3,-3,1\), the right side at \(6\) is
\[
3\log2-3(2\log2)+3\log2=0=\Lambda(6).
\]
Thus every individual \(j\)-term is nonzero at \(6\), while their signed sum vanishes. Deleting proper prime powers does not remove this example, because \(6\) is not a proper prime power.

If one instead restricts the complete convolution product to a prime \(p\) before classifying slots, then the rigidity claim is tautologically true, but the Heath–Brown decomposition collapses: the only nonzero factorizations have the prime in the \(\log\)-factor and all other factors \(1\). That cannot simultaneously be used to justify the source’s nontrivial six-slot classification.

Therefore the following prior-card claims must be deleted:

- “one original group cannot have two long slots”;
- “the surviving arithmetic factor in each group is necessarily the \(\log\)-slot”;
- “the outer \(\log p\) cancels because the \(\log\)-slot carries the prime.”

The source’s loose argument does not make these claims. It only uses the scale of the complete convolution argument in the retained original chart, which may be composite termwise.

---

## 2. Actual six-variable product and complementary exponents

For one original group, the order-three identity is
\[
\Lambda
=
3\mu_Z*\log
-3\mu_Z^{*2}*1*\log
+\mu_Z^{*3}*1^{*2}*\log.
\]

The free-variable count is:

\[
\begin{array}{c|c|c|c|c}
j&\mu_Z\text{-variables}&1\text{-variables}&\log\text{-variable}&\text{total}\\ \hline
1&1&0&1&2\\
2&2&1&1&4\\
3&3&2&1&6
\end{array}
\]

Thus six is the correct maximum. The two \(1\)-variables in the \(j=3\) term are separate convolution variables.

### 2.1 Truncated Möbius slots cannot be long

For a group at scale \(R_i\),
\[
Z_i=(2R_i)^{1/3}.
\]
Since \(R_i\le X=\prod_iR_i\),
\[
Z_i\le (2X)^{1/3}<X^{1/3+\zeta/4}
\]
for sufficiently large \(X\). Hence a \(\mu_{Z_i}\)-slot cannot be long. In the no-medium branch it must therefore lie below the lower medium threshold \(X^{3\zeta}\).

The possible long slots are consequently \(1\)- and \(\log\)-slots. A \(\log n\) factor is harmless: on a dyadic scale,
\[
\log n=\log U+\log(n/U),
\]
so it is absorbed into a smooth profile at the cost of a fixed logarithmic factor.

### 2.2 Every original group has a long slot

Suppose one original group had no medium and no long slot. Every one of its at most six variables would then have scale below \(X^{3\zeta}\), so its complete convolution argument \(n_i\) would satisfy
\[
n_i\ll X^{18\zeta}.
\]
The retained original smooth chart gives
\[
n_i\asymp R_i,
\]
while the source premise on original prime scales gives
\[
R_i\gg N^{a_*}.
\]
Also \(X\asymp x\ll N\). Since
\[
18\zeta<\frac{18}{100}a_*<a_*,
\]
the bound \(X^{18\zeta}\) is incompatible with \(n_i\asymp R_i\). Thus every original group has at least one long slot.

No primality of \(n_i\) is used here.

### 2.3 At most two long slots globally

A long slot has scale
\[
U>X^{1/3+\zeta/4}.
\]
Three long slots would have product
\[
>X^{1+3\zeta/4}.
\]
But the complete local scale satisfies
\[
x\le 2^{6K-1}X^+=2^{7K-1}X
\]
for fixed \(K\). For sufficiently large \(X\),
\[
X^{3\zeta/4}>2^{7K-1},
\]
so three long slots cannot fit. Hence there are at most two long slots globally.

### 2.4 Number of original groups and complementary products

Let \(K\) be the number of labelled original-prime groups.

- If \(K\ge3\), each group needs a long slot, giving at least three long slots. Thus the no-medium branch is empty.
- If \(K=2\), each group has exactly one long slot.
- If \(K=1\), there can be one or two long slots.

The actual loose counts are:

\[
\begin{array}{c|c|c|c}
K&\text{long slots}&\text{maximum short slots}&M\text{ bound}\\ \hline
1&1&5&M\ll X^{15\zeta}\\
1&2&4&M\ll X^{12\zeta}\\
2&2&10&M\ll X^{30\zeta}
\end{array}
\]

Since \(x\asymp_K X\), fixed endpoint constants can be absorbed into the positive exponent reserves. Therefore the source’s rounded estimates
\[
M\le x^{20\zeta}\qquad\text{(one long slot)}
\]
and
\[
M\le x^{40\zeta}\qquad\text{(two long slots)}
\]
are valid and conservative.

The prior card’s conclusion that \(K\ge3\) is empty is therefore correct, but it follows from the loose product count, not from prime-support rigidity.

### 2.5 \(X\), local \(x\), raised endpoints, and \(z\)

From
\[
2^{-7K-1}X\le x\le 2^{6K-1}X^+,
\qquad X^+=2^KX,
\]
one gets
\[
2^{-7K-1}X\le x\le 2^{7K-1}X.
\]
Thus
\[
x\asymp_K X,\qquad \log x=\log X+O_K(1).
\]

The threshold is
\[
z=f(2^{6k_*+2}X^+).
\]
Because the upper complete-scale endpoint is at most \(2^{6k_*-1}X^+\), and \(f\) is eventually increasing,
\[
f(x)\le z.
\]
Also, with \(L=\log\log x\),
\[
\log z
=
\frac{\log(CX)}{(\log\log(CX))^3}
\le \frac{2\log x}{L^3}
\]
eventually, for the fixed constant \(C=2^{6k_*+2+k}\). Hence
\[
z\le x^{2/L^3}=x^{o(1)}.
\]
The raised smooth endpoints change only fixed powers of \(2\), not exponents. The common roughness projector therefore has the required scale.

---

## 3. Exact normalized coprime means

The definition
\[
E_q(N;W)
=
\sum W(\cdots)
\left(
\mathbf 1_{\prod p_i\equiv N\!\!\!\pmod q}
-
\frac{\mathbf 1_{(\prod p_i,q)=1}}{\varphi(q)}
\right)
\]
shows that the exact mean is the raw coprime sum divided by exactly one \(\varphi(q)\).

For one long variable,
\[
M_q^{(1)}(f)
=
\frac1{\varphi(q)}
\sum_{(n,q)=1}f(n/U).
\]
For two long variables,
\[
M_q^{(2)}(f,g)
=
\frac1{\varphi(q)}
\sum_{\substack{(n_1,q)=1\\(n_2,q)=1}}
f(n_1/U)g(n_2/V).
\]
There is not a factor \(1/\varphi(q)^2\): one is averaging over a single primitive product residue, not independently averaging two primitive residues.

### 3.1 Finite normalization counterexample

Let \(q=3\), \(b=1\), and choose nonnegative \(f\in C_c^\infty((1,2))\) with \(\int f=1\). Then
\[
\sum_{n\equiv1\!\!\!\pmod3}f(n/U)
=
\frac U3+O(N_1(f)),
\]
whereas the raw coprime sum is
\[
\sum_{(n,3)=1}f(n/U)
=
\frac{2U}{3}+O(N_1(f)).
\]
Their discrepancy is \(U/3+O(1)\), not
\[
O\!\left(\left(1+\frac{\tau(3)}{\varphi(3)}\right)N_1(f)\right).
\]
After the correct normalization,
\[
\frac1{\varphi(3)}
\sum_{(n,3)=1}f(n/U)
=
\frac U3+O(N_1(f)),
\]
and the claimed bound holds.

Thus, if the source’s phrase “exact coprime sums” were interpreted as the raw sums, the one-variable statement would be false. The two-variable Poisson formula and \(E_q\) make the normalized interpretation unambiguous.

### 3.2 One-variable core

For primitive \(b\),
\[
\sum_{n\equiv b\!\!\!\pmod q}f(n/U)
=
\frac Uq\int f+O(N_1(f)).
\]
Möbius inversion gives
\[
\sum_{(n,q)=1}f(n/U)
=
U\frac{\varphi(q)}q\int f+O(\tau(q)N_1(f)).
\]
Dividing by \(\varphi(q)\),
\[
M_q^{(1)}(f)
=
\frac Uq\int f
+
O\!\left(\frac{\tau(q)}{\varphi(q)}N_1(f)\right).
\]
Therefore, for
\[
b\equiv a\bar m\pmod q,\qquad (m,q)=1,
\]
the discrepancy between \(mn\equiv a\pmod q\) and its normalized mean is
\[
O\!\left(
\left(1+\frac{\tau(q)}{\varphi(q)}\right)N_1(f)
\right).
\]
It is uniform in the moving primitive residue \(b\).

If \((m,q)>1\) and \((a,q)=1\), both the congruence sum and the exact mean vanish.

---

## 4. Two-variable Poisson, axes, and divisor accounting

For primitive \(b\), double periodization gives
\[
\begin{aligned}
&\sum_{n_1n_2\equiv b\!\!\!\pmod q}
f(n_1/U)g(n_2/V)\\
&\quad-
\frac1{\varphi(q)}
\sum_{\substack{(n_1,q)=1\\(n_2,q)=1}}
f(n_1/U)g(n_2/V)\\
&=
\frac{UV}{q^2}
\sum_{j,k\in\mathbb Z}
\widehat f(jU/q)\widehat g(kV/q)
\left(
S(bj,k;q)-\frac{c_q(j)c_q(k)}{\varphi(q)}
\right).
\end{aligned}
\]

One way to see the mean coefficient is to average over primitive \(b\):
\[
\frac1{\varphi(q)}
\sum_{b\bmod q}^{*}S(bj,k;q)
=
\frac{c_q(j)c_q(k)}{\varphi(q)}.
\]

### 4.1 Both axes cancel

Because \(b\) is a unit,
\[
S(0,k;q)=c_q(k),
\]
and
\[
S(bj,0;q)=c_q(bj;q)=c_q(j).
\]
Since \(c_q(0)=\varphi(q)\),
\[
\frac{c_q(0)c_q(k)}{\varphi(q)}=c_q(k),
\qquad
\frac{c_q(j)c_q(0)}{\varphi(q)}=c_q(j).
\]
At the origin,
\[
S(0,0;q)=\varphi(q)
=
\frac{\varphi(q)^2}{\varphi(q)}.
\]
Thus all terms with \(j=0\) or \(k=0\) cancel identically. This remains true for
\[
b=a\bar m\pmod q
\]
because \(a\) and \(m\) are units modulo \(q\).

### 4.2 Kloosterman part

For \(jk\ne0\), use the supplied external Weil bound
\[
|S(bj,k;q)|
\le
\tau(q)\sqrt q\,(bj,k,q)^{1/2}
=
\tau(q)\sqrt q\,(j,k,q)^{1/2}.
\]
Put
\[
H_f=\frac qU,\qquad H_g=\frac qV.
\]
For \(d\mid q\), the restricted Fourier sums satisfy
\[
\sum_{\substack{j\ne0\\d\mid j}}
\left(1+\frac{|j|}{H_f}\right)^{-2}
\ll \frac{H_f}{d},
\]
and similarly for \(k\). Decomposing according to
\[
d=(j,k,q)
\]
and dropping the remaining coprimality restriction gives
\[
\sum_{j,k\ne0}
\left(1+\frac{|j|}{H_f}\right)^{-2}
\left(1+\frac{|k|}{H_g}\right)^{-2}
(j,k,q)^{1/2}
\ll
H_fH_g\sum_{d\mid q}d^{-3/2}.
\]
Since
\[
\sum_{d\mid q}d^{-3/2}\le\zeta(3/2),
\]
the prefactor gives
\[
\frac{UV}{q^2}H_fH_g=1.
\]
Therefore the Kloosterman contribution is
\[
\ll N_2(f)N_2(g)\tau(q)\sqrt q.
\]

### 4.3 Ramanujan part

Using
\[
|c_q(j)|\le(j,q)
=
\sum_{d\mid(j,q)}\varphi(d),
\]
one obtains, with the zero frequency already removed by axis cancellation,
\[
\sum_{j\ne0}|c_q(j)|
\left(1+\frac{|j|}{H_f}\right)^{-2}
\ll
H_f\sum_{d\mid q}\frac{\varphi(d)}d
\ll H_f\tau(q).
\]
The analogous bound holds for \(k\). Hence the Ramanujan contribution is
\[
\frac{UV}{q^2}\frac1{\varphi(q)}
H_fH_g\tau(q)^2
\ll
\frac{\tau(q)^2}{\varphi(q)}.
\]

Thus the per-modulus error is
\[
E_q^{(2)}
\ll
N_2(f)N_2(g)
\left(
\tau(q)\sqrt q+
\frac{\tau(q)^2}{\varphi(q)}
\right).
\]
No factor of \(U\) or \(V\) remains. For \(q=1\), the discrepancy is zero.

### 4.4 Modulus summation

Under the supplied finite-weight hypotheses,
\[
|\rho_N(q)|\le \tau(q)^J(\log x)^B,\qquad q\le D,
\]
one has, for fixed \(K\),
\[
\sum_{q\le D}\tau(q)^K\ll D(\log x)^{C_K},
\]
\[
\sum_{q\le D}\tau(q)^K\sqrt q
\ll D^{3/2}(\log x)^{C_K},
\]
and
\[
\sum_{q\le D}\frac{\tau(q)^K}{\varphi(q)}
\ll(\log x)^{C_K}.
\]
Therefore, if
\[
\sum_m|\alpha_m|\ll M(\log x)^C,
\]
the summed core errors are
\[
O(MD(\log x)^{C'})
\]
for one long variable and
\[
O(MD^{3/2}(\log x)^{C'})
\]
for two. No cancellation in \(\rho_N(q)\) is used.

---

## 5. Brun polynomials, signs, and density gap

Let
\[
L=\log\log x,\qquad h=2\lfloor L^2\rfloor,\qquad r=h+1.
\]
Then \(h\) is even and \(r\) is odd.

For squarefree \(d\mid P(z)\),
\[
\lambda^+(d)-\lambda^-(d)
=
-\mu(d)\mathbf 1_{\omega(d)=r}
=
\mathbf 1_{\omega(d)=r},
\]
because \(r\) is odd. Hence
\[
G_z(n)
=
\sum_{\substack{d\mid n\\d\mid P(z)\\\omega(d)=r}}1
=
\binom{\omega_{\rm pf}((n,P(z)))}r
\ge0.
\]
Also
\[
L_z\le r_z\le U_z,\qquad U_z\ge0.
\]
The lower polynomial \(L_z\) need not be nonnegative; no product of two lower polynomials is used.

For
\[
A_q=\sum_{(d,q)=1}\frac{\lambda^+(d)}d,
\qquad
g_q=\sum_{(d,q)=1}\frac{\lambda^+(d)-\lambda^-(d)}d,
\]
and
\[
V_q=\prod_{\substack{p\le z\\p\nmid q}}\left(1-\frac1p\right),
\]
Bonferroni inclusion-exclusion gives
\[
0\le A_q-V_q\le g_q
\le
\frac{\left(\sum_{p\le z}1/p\right)^r}{r!}
=:\epsilon_x.
\]
Since
\[
\sum_{p\le z}\frac1p\ll L,\qquad r\asymp L^2,
\]
Stirling’s lower bound gives
\[
\epsilon_x\le \exp(-cL^2\log L).
\]
This is smaller than every fixed negative power of \(\log x\).

### 5.1 Support of the Brun divisors

Every divisor in \(\lambda^+\) has at most \(h\) prime factors, and every divisor in \(\lambda^-\) or \(G_z\) has at most \(r=h+1\) prime factors. Thus all divisor supports are at most
\[
y=z^r.
\]
Using
\[
\log z\le \frac{2\log x}{L^3},
\qquad
r\le2L^2+1,
\]
one gets
\[
\log y
\le
\left(\frac{2}{L^3}\right)(2L^2+1)\log x
=
\left(\frac4L+\frac2{L^3}\right)\log x.
\]
Therefore
\[
y=x^{o(1)}.
\]

---

## 6. Raw Brun identities versus the exact mean

The source’s identities
\[
\sum_{(n,q)=1}F(n/U)U_z(n)
=
U\frac{\varphi(q)}qA_q\int F
+
O(y\tau(q)N_1(F))
\]
and
\[
\sum_{(n,q)=1}F(n/U)G_z(n)
=
U\frac{\varphi(q)}qg_q\int F
+
O(y\tau(q)N_1(F))
\]
are correct as raw coprime sums.

For the normalized mean they become
\[
M_q^{(1)}(FU_z)
=
\frac UqA_q\int F
+
O\!\left(\frac{y\tau(q)}{\varphi(q)}N_1(F)\right),
\]
\[
M_q^{(1)}(FG_z)
=
\frac Uqg_q\int F
+
O\!\left(\frac{y\tau(q)}{\varphi(q)}N_1(F)\right).
\]

Thus the raw factor \(\varphi(q)/q\) is retained, followed by the single global \(1/\varphi(q)\).

For two variables, the raw factors give \(\varphi(q)^2/q^2\), and the exact product-residue mean contributes one further \(1/\varphi(q)\). The net main factor is therefore
\[
\frac{\varphi(q)}{q^2},
\]
not \(\varphi(q)^2/q^2\) and not \(1/q^2\).

For example, the normalized mean of a typical gap term is
\[
\frac1{\varphi(q)}
\left(\sum_{(n_1,q)=1}F(n_1/U)G_z(n_1)\right)
\left(\sum_{(n_2,q)=1}G(n_2/V)U_z(n_2)\right).
\]
Its main term is
\[
\frac{UV\varphi(q)}{q^2}g_qA_q
\]
times the two profile integrals. Its error is bounded by
\[
\ll
\frac{y\tau(q)}q(U+V)
+
\frac{y^2\tau(q)^2}{\varphi(q)}
\]
up to fixed profile norms.

The modulus sums remain logarithmic because
\[
\sum_{q\le D}|\rho_N(q)|\frac{\varphi(q)}{q^2}
\ll
\sum_{q\le D}\frac{\tau(q)^J}{q}
\ll(\log x)^C
\]
and
\[
\sum_{q\le D}|\rho_N(q)|
\frac{\tau(q)^K}{\varphi(q)}
\ll(\log x)^C.
\]

---

## 7. Product comparison and divisor-pair count

Write
\[
U_i=U_z(n_i),\qquad r_i=r_z(n_i),\qquad G_i=G_z(n_i).
\]
Then
\[
0\le U_1U_2-r_1r_2
\le G_1U_2+U_1G_2.
\]
Indeed,
\[
U_1U_2-r_1r_2
=
(U_1-r_1)U_2+r_1(U_2-r_2),
\]
and
\[
0\le U_i-r_i\le G_i,\qquad 0\le r_i\le U_i.
\]
This avoids multiplying the possibly negative lower polynomials.

For complex profiles, choose nonnegative smooth majorants. If \(C_q\) is the positive congruence functional and \(M_q\) the positive normalized mean, then
\[
|(C_q-M_q)H|
\le
|(C_q-M_q)(|H|)|+2M_q(|H|).
\]
The first term is treated by the progression/Kloosterman core; the second by the normalized Brun means.

Expanding
\[
G_1U_2+U_1G_2
\]
introduces one divisor in each long variable:
\[
d_1,d_2\le y.
\]
The quotient profiles are
\[
f\!\left(\frac{n_1}{U/d_1}\right),
\qquad
g\!\left(\frac{n_2}{V/d_2}\right).
\]
Their \(N_1,N_2\) norms are unchanged. The primitive residue multiplier changes from \(m\) to \(md_1d_2\); if this is not coprime to \(q\), both count and mean vanish. Otherwise the core estimate is uniform in the new primitive residue.

There are at most \(y\) possible divisors in each variable, hence at most \(y^2\) divisor pairs, not \(y^4\).

The resulting errors are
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

---

## 8. Power- and log-loss table

Let
\[
x\asymp MU
\]
in the one-long case and
\[
x\asymp MUV
\]
in the two-long case. Suppose
\[
M\le x^{20\zeta}\quad\text{or}\quad M\le x^{40\zeta},
\]
\[
D\le x^{\Theta_{\rm loc}},\qquad \Theta_{\rm loc}<\frac35,
\]
and
\[
\min(U,V)\ge x^\nu
\]
for fixed \(\nu>0\).

\[
\begin{array}{c|c|c}
\text{Term}&\text{Size up to fixed log powers}&\text{Saving condition}\\ \hline
MU\epsilon_x&x\epsilon_x&\epsilon_x\ll_A(\log x)^{-A}\\
My&x^{20\zeta+o(1)}&20\zeta<1\\
MyD&x^{20\zeta+\Theta_{\rm loc}+o(1)}
&20\zeta+\Theta_{\rm loc}<1\\
MUV\epsilon_x&x\epsilon_x&\text{density gap}\\
M(U+V)y&x^{1-\nu+o(1)}&\nu>0\\
My^2&x^{40\zeta+o(1)}&40\zeta<1\\
My^2D^{3/2}
&x^{40\zeta+\frac32\Theta_{\rm loc}+o(1)}
&40\zeta+\frac32\Theta_{\rm loc}<1
\end{array}
\]

The source conditions
\[
20\zeta+\Theta_{\rm loc}<1,
\qquad
40\zeta+\frac32\Theta_{\rm loc}<1
\]
are sufficient. Since \(\Theta_{\rm loc}<3/5\), the second leaves a positive interval for \(\zeta\). It is compatible with choosing \(\zeta<a_*/100\) and with the other fixed reserves.

The density gap is much smaller than every fixed logarithmic loss, while \(y=x^{o(1)}\) is placed only beside fixed positive power savings.

Finally,
\[
x\le CN,\qquad \log x\asymp\log N,
\]
so
\[
O_A(x(\log x)^{-A})
=
O_A(N(\log N)^{-A}).
\]

---

## 9. Sharp individual intervals

Let
\[
\delta=(\log x)^{-B}.
\]
An individual interval can be replaced by a smooth profile whose pointwise error is bounded by nonnegative smooth endpoint strips of normalized width \(O(\delta)\). If the interval is shorter than \(\delta\), one strip covers it.

For such strips:

- \(\|\chi\|_1\ll\delta\);
- \(\|\chi'\|_1\ll1\);
- \(\|\chi''\|_1\ll\delta^{-1}\).

The mean contribution is bounded using the strip integral, giving
\[
x\delta
\]
rather than a quantity involving \(\delta^{-1}\). The derivative loss affects only the already power-saving progression/Kloosterman terms.

Thus the sharp-interval mean errors are bounded by
\[
(\log x)^{C'}
\{x\delta+M(U+V)y+My^2\}
\]
in the two-variable case and
\[
(\log x)^{C'}
\{x\delta+My\}
\]
in the one-variable case, with the corresponding fixed-power core errors carrying at most fixed powers of \(\log x\) depending on \(B\).

There is no circularity:

1. Fix the requested logarithmic accuracy \(A\).
2. Choose \(B>A+C\), with \(C\) absorbing all fixed divisor, chart, Fourier, and profile losses.
3. The fixed power savings absorb the resulting \(\log^{O(B)}x\) factors.

This treats endpoint-crossing individual intervals. It does not assert an estimate for an arbitrary sharp coupled domain.

---

## 10. Residual self-audit

### Zero frequency

The \((0,0)\) term cancels:
\[
S(0,0;q)=\varphi(q)
=
\frac{c_q(0)^2}{\varphi(q)}.
\]
Both axes cancel separately, so no main term is counted as error.

### Moving residue \(a=N\)

For every primitive modulus, \((N,q)=1\). If \((m,q)=1\), then
\[
b=N\bar m\pmod q
\]
is a unit. If \((m,q)>1\), both count and mean vanish. The same applies after replacing \(m\) by \(md_1d_2\). No estimate depends on the numerical size or fixed value of \(b\), so the moving physical residue causes no singularity.

If an intermediate integer product is exactly \(N\), that does not invalidate the modular estimate. It may create a zero difference in the separate Mellin/Fourier profile separation; the source explicitly removes that case before applying the mixed-divisor moment. The local progression/Kloosterman argument itself remains uniform.

### Mixed Fourier frequencies

After axis cancellation, only \(jk\ne0\) remains. Since \(b\) is a unit,
\[
(bj,k,q)=(j,k,q).
\]
The divisor decomposition contributes
\[
\sum_{d\mid q}d^{-3/2}\le\zeta(3/2),
\]
with no residual \(j,k\) sum.

### Remaining free indices

- Original HB choices \(j_i\in\{1,2,3\}\): finitely many choices for fixed \(K\).
- Dyadic charts: logarithmically many.
- Short convolution variables: absorbed into \(\alpha_m\), with \(\sum|\alpha_m|\ll M\log^C x\).
- \(m\): paid by the absolute mass of \(\alpha\).
- \(q\): costs \(D\) in the one-variable core and \(D^{3/2}\) in the two-variable core.
- One Brun divisor: at most \(y\) choices.
- Two Brun divisors: at most \(y^2\) pairs.
- Fourier indices \(j,k\): absolutely convergent after the \(N_2\) bounds.
- Divisors of \(q\): absorbed into \(\tau(q)\) or \(\zeta(3/2)\).
- Endpoint strips: fixed logarithmic derivative losses.

No unweighted error over all original primes is introduced.

---

## 11. Corrected local theorem

Under the source’s supplied hypotheses on the finite modulus weights, complete scales, smooth-profile separation, short-coefficient mass, and the standard Weil bound:

> Every nonempty no-medium Heath–Brown rectangle has at most two original groups and at most two long slots. For one or two long slots, with the exact mean normalized by exactly one factor \(1/\varphi(q)\), the signed modulus sum of the one- or two-variable rough progression discrepancy is
> \[
> O_A\!\left(x(\log x)^{-A}\right)
> \]
> for every fixed \(A>0\), uniformly in every primitive moving residue, including \(a=N\), and uniformly in the retained individual interval restrictions. The proof uses no assertion that an individual Heath–Brown convolution summand has prime complete product.

This is the appropriate replacement for the prior PASS card’s local theorem. Its “one group cannot have two long slots” strengthening should not be included.

### Status classification

**Verified algebra/deductions**

- Six variables per original group.
- At least one long slot per group in the no-medium branch.
- At most two long slots globally.
- \(K\ge3\) gives an empty branch.
- Complementary bounds \(x^{20\zeta}\), \(x^{40\zeta}\).
- Exact one-\(1/\varphi(q)\) mean normalization.
- One-variable progression core.
- Both Fourier axes and the moving residue.
- Kloosterman gcd/divisor accounting.
- \(D\) and \(D^{3/2}\) modulus costs.
- Brun parity, density gap, divisor support, and product comparison.
- Sharp individual intervals and power/log savings.

**False prior-auditor claim**

- Termwise prime support after the HB expansion.
- Its consequences that a single original group cannot have two long slots and that the prime must occur in the \(\log\)-slot.

**External input**

- The complete Kloosterman/Weil bound, including its gcd factor.
- The supplied smooth-profile separation and Mellin-tail moment assumptions.
- The supplied finite modulus-weight bounds and parameter construction.
- Siegel–Walfisz/BV inputs are not used in this one/two-long core; they belong to other branches.

**Not established here**

- The current-medium spectral branch.
- The low-rank BV/SW branch.
- The actual upper-coefficient tensor estimate.
- Replacement of the exact coprime mean by an unrestricted prime-product mean.
- The complete prime-product proposition or any whole-paper/\(G(a)\) conclusion.
