## Decision

**Literal verdict:** the submitted proof is invalid. Its choice \(\ell_\beta<\omega/10\) contradicts the compiler relation; equality on prime tuples is not the supplied modulus identity and does not justify branchwise replacement; the extension is incorrectly restricted to \(l\le D_*\); and both the \(\tau^C/\phi\) logarithm and low-rank power ledger are wrong.

**Corrected conditional verdict:** the join succeeds under the stated all-\(U\) premise. Enumerate every HB/\(U\)/dyadic branch, use one full Review13 extension only on its own branch, and write an exact add-subtract identity. The resulting error is supported on rough-square moduli up to the actual enlarged support. Summing genuine branch, convolution, congruence, and exact \(1/\phi\) multiplicities gives a fixed power saving. Correct Euler-product estimates and the reviewed below-half theorem then close the proof. No further coverage premise is used, and the final coefficient remains the physical signed \(\rho_N\).

---

# Corrected conditional proof

## 1. Fixed policy and common parameter order

Fix \(k\le k_*\), the labels, \(a_*>0\), the smooth family \(W_N\), and all source-policy constants. Let \(r_0\) dominate:

- \(J\);
- the complementary-sequence exponent \(B\);
- every fixed convolution-factor exponent;
- every divisor-function exponent introduced by the Review13 scalar expansion or HB factorizations.

Round all such exponents upward to integers and set
\[
K_{\rm mom}=2^{2r_0}.
\]

Choose, before \(N\),
\[
\zeta=10^{-4},\qquad \sigma=\frac{\zeta}{2000},
\]
and
\[
\kappa=\min\left\{\frac{\zeta}{400000},\frac1{4K_{\rm mom}}\right\}.
\]
Then
\[
\kappa<\frac{\sigma}{100},
\qquad
\kappa<\frac1{2K_{\rm mom}}.
\]

Let \(\eta_{24}>0\) be the reviewed shared-cutoff threshold. Choose
\[
0<\eta<\min\{10^{-2},\eta_{24}/2\},
\]
and then choose
\[
\nu_0=\min\left\{\eta,\frac{a_*}{4},10^{-4}\right\}.
\]
The compiler parameters are now defined by the required relation
\[
\boxed{\ell_\beta=\nu_0\eta,\qquad \omega=\nu_0\eta^2.}
\]
Thus
\[
\frac{\ell_\beta}{\omega}=\frac1\eta>1;
\]
in particular, no assertion such as \(\ell_\beta<\omega/10\) is made. Also
\[
\omega<\frac{a_*}{4},
\qquad
\ell_\beta\le 10^{-6}.
\]

Choose the remaining shared cutoffs sufficiently small that:

1. the actual full Review13 factor support, obtained from the ordered factor boxes including the \(\beta\)-factor, satisfies
   \[
   Q_{\rm ext}\le N^{\Theta_{\rm ext}},
   \qquad
   \Theta_{\rm ext}\le \frac{599}{1000}+10^{-4}
   =0.5991;
   \]
2. the low-rank inflation and reserve contribute at most
   \[
   \delta_{\rm lr}=10^{-2}.
   \]

This uses the reviewed uniformity of the coarse reserves for sufficiently small shared cutoff. It is not a new coverage premise. Importantly, the extension is not truncated at \(D_*=N^{0.599}\).

Set
\[
\kappa_0=
\min\left\{
\frac{\omega}{8},
\frac{\kappa}{8(1+\kappa)},
10^{-6}
\right\}.
\]
Then
\[
\kappa_0<\omega,\qquad
\kappa_0<\frac{\kappa}{4(1+\kappa)}.
\]
Moreover,
\[
\frac{0.5991}{1-\kappa_0}<0.5995=\frac{1199}{2000},
\]
and
\[
2\left(\frac{19}{48}+\delta_{\rm lr}\right)
=0.81166\ldots<1-\kappa_0.
\]
The no-medium reserves also hold:
\[
20\zeta+\Theta_{\rm loc}=0.6015<1,
\]
\[
40\zeta+\frac32\Theta_{\rm loc}=0.90325<1.
\]

For each requested \(A>0\), all theorem exponents and the Fourier cutoff exponent are chosen only after the fixed scalar-loss exponents are known, but before \(N\).

---

## 2. Two divisor estimates

The author’s estimate
\[
\sum_{l\le X}\frac{\tau(l)^C}{\phi(l)}
\ll \log^{C+1}X
\]
is not generally correct. The following is the required replacement.

### Lemma 1

For every fixed integer \(K\ge1\),
\[
\sum_{n\le X}\frac{\tau(n)^K}{\phi(n)}
\ll_K (\log(2X))^{2^K}.
\]
Also,
\[
\sum_{n\le X}\frac1{\phi(n)}\ll \log(2X),
\]
and
\[
\sum_{n\le X}\tau(n)^K
\ll_K X(\log(2X))^{2^K-1}.
\]

### Proof

The function \(\tau(n)^K/\phi(n)\) is multiplicative. For a prime \(p\),
\[
1+\sum_{a\ge1}\frac{(a+1)^K}{\phi(p^a)}
=
1+\frac{2^K}{p-1}+O_K(p^{-2})
=
1+\frac{2^K}{p}+O_K(p^{-2}).
\]
Therefore
\[
\log\left(
1+\sum_{a\ge1}\frac{(a+1)^K}{\phi(p^a)}
\right)
=
\frac{2^K}{p}+O_K(p^{-2}).
\]
The Euler product up to \(X\) is consequently bounded by
\[
\exp\left(
2^K\sum_{p\le X}\frac1p+O_K(1)
\right)
\ll_K(\log(2X))^{2^K}.
\]
This proves the first estimate directly, with no reversed Euler comparison.

For the second, use the multiplicative identity
\[
\frac n{\phi(n)}
=
\sum_{d\mid n}\frac{\mu^2(d)}{\phi(d)}.
\]
Hence
\[
\sum_{n\le X}\frac1{\phi(n)}
=
\sum_{d\le X}\frac{\mu^2(d)}{d\phi(d)}
\sum_{m\le X/d}\frac1m.
\]
Since
\[
\sum_{d\ge1}\frac{\mu^2(d)}{d\phi(d)}<\infty,
\]
the claimed logarithmic bound follows.

Finally, the Dirichlet series of \(\tau(n)^K\) has Euler factors
\[
1+\sum_{a\ge1}\frac{(a+1)^K}{p^{as}}
=
(1-p^{-s})^{-2^K}\left(1+O_K(p^{-2\Re s})\right).
\]
Thus it factors as
\[
\zeta(s)^{2^K}G_K(s),
\]
where \(G_K\) is absolutely convergent in a fixed half-plane \(\Re s>1/2\). Standard divisor-sum convolution gives
\[
\sum_{n\le X}\tau(n)^K
\ll_K X(\log(2X))^{2^K-1}.
\]
This is the average bound needed below; no \(N^{o(1)}\) factor is inserted into a Fourier-tail estimate. ∎

---

## 3. Original dyads, roughness, and the HB branches

Apply the reviewed smooth small-product trim. The discarded range
\[
b<2N^{1-\kappa_0}
\]
is already bounded by the reviewed trim estimate.

Let \(R_i\) be the original smooth dyadic ranges and put
\[
X=\prod_i R_i,\qquad X_+=2^kX.
\]
Before applying HB, fix
\[
z=f(2^{6k_*+2}X_+),
\qquad
f(s)=s^{1/(\log\log s)^3}.
\]
For every nonempty complete rectangle,
\[
2^{-7k-1}X\le x\le 2^{6k-1}X_+.
\]
For sufficiently large \(N\), \(f\) is increasing and the argument defining \(z\) exceeds \(x\), so
\[
f(x)\le z.
\]
Conversely, the argument of \(f\) differs from \(x\) by a fixed \(k_*\)-dependent factor. Therefore
\[
\log z
=
\frac{\log x+O_{k_*}(1)}
 {(\log\log x+O_{k_*}(1/\log x))^3}
\le
\frac{2\log x}{(\log\log x)^3},
\]
and hence
\[
z\le x^{2/(\log\log x)^3}.
\]
Since \(z=N^{o(1)}\), while \(w=N^\omega\) has fixed positive exponent,
\[
z<w<cN^{a_*}
\]
for sufficiently large \(N\). Thus every original labelled prime is rough at both levels.

For each original variable set
\[
Z_i=(2R_i)^{1/3}.
\]
On \(n_i<2R_i=Z_i^3\), the reviewed truncated identity is exact:
\[
\Lambda(n_i)
=
\sum_{j_i=1}^{3}
(-1)^{j_i-1}\binom3{j_i}
\mu_{Z_i}^{*j_i}*1^{*(j_i-1)}*\log(n_i).
\]
Its branch sign is
\[
\varepsilon_{\rm HB}(\mathbf j)
=
\prod_i(-1)^{j_i-1}\binom3{j_i}.
\]
The rough projector is imposed, using the same fixed \(z\), before the HB decomposition and factors over the individual convolution variables.

An individual medium factor in
\[
[X^{3\zeta},X^{1/3+\zeta/4}]
\]
lies, for sufficiently large \(N\), in
\[
[x^{2\zeta},x^{1/3+\zeta/2}],
\]
because \(x/X\) and \(X_+/X\) are bounded by fixed powers of \(2\). This is exactly the reviewed medium range.

The structural branch set \(\mathcal B_N\) consists of:

- retained labels and ordered masks;
- HB indices \(\mathbf j\);
- all complete \(U,V,Q_1,Q_2,Q_3\) dyads;
- all prescribed complementary \(m\)-splits;
- the finite proper-power and endpoint charts.

Every dyadic variable has \(O(\log N)\) possible ranges, and the number of labels, masks, HB indices and charts is fixed. Thus
\[
|\mathcal B_N|\le(\log N)^{C_B}
\]
for a fixed policy constant \(C_B\). Scalar integrals are not counted as discrete branches; their \(L^1\) mass is included in the scalar norm below.

The original HB \(\log\)-factor is retained exactly. For a dyadic variable \(r\asymp T\), with \(r=1\) isolated separately,
\[
\log r
=
(\log T)
\left(1+\frac{\log(r/T)}{\log T}\right).
\]
The first factor is an explicit scalar and the second is a bounded smooth/log-normalized factor. Likewise, for \(n\asymp R_i\),
\[
\frac1{\log n}
=
\frac1{\log R_i}
\left(1+\frac{\log(n/R_i)}{\log R_i}\right)^{-1}.
\]
Thus neither the HB logarithm nor the original \(1/\log n\) normalization is lost.

Let \(h_*\) bound the number of positive convolution variables in any branch. For a fixed integer \(b\), the number of ordered branch factorizations of \(b\) is at most
\[
\tau(b)^{h_*}.
\]
This records the genuine intermediate multiplicity, including possible \(b=N\) representations.

---

## 4. Branchwise coefficient extensions

For a high-rank retained label \(\lambda\) and structural branch \(\alpha\in\mathcal B_N\), the all-\(U\) premise supplies the corresponding whole-box partition. Choose all these partitions after the branch set is known but before Fourier expansion.

For each \(\alpha\), let \(\widetilde\rho_\alpha\) be the full Review13 right-hand side, with no artificial truncation at \(D_*\). In ordered-factor notation,
\[
\widetilde\rho_\alpha(l)
=
\sum_{\mathbf q:\,\prod q_i=l}
\widetilde c_\alpha(\mathbf q),
\]
where \(\widetilde c_\alpha\) is the full sum/integral of ordered products
\[
\gamma_1*\gamma_2*(\gamma_3*\beta^{\rm sign}).
\]
The causal sign in \(\beta^{\rm sign}\) is frozen before Fourier expansion.

For indistinguishable labels, retain exactly
\[
\frac{M_1M_2M_3}{M_{\rm all}},
\]
with the mask permuted together with the tuple. An empty group contributes \(\delta_1\). These are included in the scalar norm.

Every factor remains one-bounded, is supported on \((q_i,N)=1\), and has the reviewed support. Polynomial-frequency twists remain in the modulus variables. Since the number of convolution factors is fixed, ordered convolution gives
\[
|\widetilde\rho_\alpha(l)|
\le M_\alpha\,\tau(l)^K,
\]
where
\[
\sum_{\alpha\in\mathcal B_N}M_\alpha
\le(\log N)^{C_E}
\]
for a fixed \(C_E\). The \(\beta\)-factor remains supported on primes \(<w\) and \(e\le N^{\ell_\beta}\).

Define
\[
\mathcal R_w
=
\{l\ge1:\exists p\ge w,\ p^2\mid l\}.
\]
The reviewed Review13 identity is a modulus identity:
\[
\widetilde\rho_\alpha(l)=\rho_{N,\lambda}(l)
\qquad(l\notin\mathcal R_w).
\]
It is not being inferred from equality on original prime-counting tuples. Small-prime squarefreeness is retained by the \(\beta\)-factor; only rough-square terms are excluded from the exact identity.

Set
\[
\Delta\rho_\alpha
=
\widetilde\rho_\alpha-\rho_{N,\lambda}.
\]
Then
\[
\operatorname{supp}\Delta\rho_\alpha
\subseteq
\mathcal R_w\cap[1,Q_{\rm ext}],
\]
and, using \(|\rho_N|\le1\),
\[
|\Delta\rho_\alpha(l)|
\le
(1+M_\alpha\tau(l)^K)
\mathbf 1_{\mathcal R_w}(l)
\mathbf 1_{l\le Q_{\rm ext}}.
\]

After HB decomposition, write the original discrepancy as
\[
\mathscr D_N(c)
=
\sum_{\alpha\in\mathcal B_N}
\varepsilon_\alpha\,\mathscr D_\alpha(c),
\]
where \(\mathscr D_\alpha(c)\) is the linear branch functional with \(c\) in the modulus slot. The exact branch identity is
\[
\boxed{
\mathscr D_N(\rho_{N,\lambda})
=
\sum_\alpha
\varepsilon_\alpha\mathscr D_\alpha(\widetilde\rho_\alpha)
-
\sum_\alpha
\varepsilon_\alpha\mathscr D_\alpha(\Delta\rho_\alpha).
}
\]
No extension is switched inside a branch. Every extension is used only on the branch for which its Review13 partition was licensed.

---

## 5. Branchwise rough-square collision bound

We now bound the second sum in both channels, retaining all signs in the identity and taking absolute values only in the error estimate.

### Congruence channel

For a fixed branch, the number of ordered counting factorizations of \(b\) is at most \(\tau(b)^{h_*}\). Hence
\[
|\mathscr C_\alpha(\Delta\rho_\alpha)|
\le
M_\alpha
\sum_{\substack{l\le Q_{\rm ext}\\l\in\mathcal R_w}}
\tau(l)^K
\sum_{\substack{b\ll N\\b\equiv N\pmod l}}
\tau(b)^{h_*}.
\]
The bounded smooth and log-normalized factors are included in \(M_\alpha\). Since
\[
\tau(l)^K\tau(b)^{h_*}=N^{o(1)}
\]
uniformly for \(l,b\le O(N)\), this is
\[
\ll
M_\alpha N^{o(1)}
\sum_{\substack{l\le Q_{\rm ext}\\l\in\mathcal R_w}}
\left(\frac Nl+1\right).
\]

Writing \(l=p^ar\), \(p\ge w\), \(a\ge2\), gives
\[
\sum_{\substack{l\le Q\\l\in\mathcal R_w}}\frac1l
\ll
\log(2Q)\sum_{p\ge w}\sum_{a\ge2}\frac1{p^a}
\ll \frac{\log(2Q)}w,
\]
and
\[
\sum_{\substack{l\le Q\\l\in\mathcal R_w}}1
\le
\sum_{p\ge w}\left\lfloor\frac Q{p^2}\right\rfloor
\ll \frac Qw.
\]
Therefore
\[
\sum_\alpha
|\mathscr C_\alpha(\Delta\rho_\alpha)|
\ll
(\log N)^{C_E+C_B}N^{o(1)}
\left(
\frac{N\log N}{w}+\frac{Q_{\rm ext}}w
\right).
\]

### Exact principal channel

The branch principal term retains
\[
\frac{\mathbf 1_{(b,l)=1}}{\phi(l)}.
\]
Dropping only the indicator in the absolute error estimate gives
\[
|\mathscr P_\alpha(\Delta\rho_\alpha)|
\le
M_\alpha
\sum_{\substack{l\le Q_{\rm ext}\\l\in\mathcal R_w}}
\frac{\tau(l)^K}{\phi(l)}
\sum_{b\ll N}\tau(b)^{h_*}.
\]
By Lemma 1,
\[
\sum_{b\ll N}\tau(b)^{h_*}
\ll N(\log N)^{2^{h_*}-1}.
\]
Also, since \(\phi\) is multiplicative,
\[
\sum_{\substack{l\le Q\\l\in\mathcal R_w}}\frac1{\phi(l)}
\le
\sum_{p\ge w}\sum_{a\ge2}
\frac1{\phi(p^a)}
\sum_{r\le Q/p^a}\frac1{\phi(r)}.
\]
Using
\[
\frac1{\phi(p^a)}\ll p^{-a},
\qquad
\sum_{r\le Y}\frac1{\phi(r)}\ll\log(2Y),
\]
we obtain
\[
\sum_{\substack{l\le Q\\l\in\mathcal R_w}}\frac1{\phi(l)}
\ll
\frac{\log(2Q)}w.
\]
The extra \(\tau(l)^K\) is \(N^{o(1)}\), so
\[
\sum_\alpha
|\mathscr P_\alpha(\Delta\rho_\alpha)|
\ll
(\log N)^{C_E+C_B+2^{h_*}}
N^{1-\omega+o(1)}.
\]

Combining both channels,
\[
\mathcal E_{\rm rough}
\ll
(N+Q_{\rm ext})N^{-\omega+o(1)}.
\]
Here the \(N^{o(1)}\) consists only of:

- fixed divisor-function powers;
- the genuine \(\log^{O(1)}N\) branch and scalar multiplicities.

To control it explicitly, choose \(N\) sufficiently large that all these factors are at most \(N^{\omega/2}\). Then
\[
\mathcal E_{\rm rough}
\ll
N^{1-\omega/2}+N^{\Theta_{\rm ext}-\omega/2}.
\]
Since \(\Theta_{\rm ext}<1\) and \(\kappa_0\le\omega/8\),
\[
\boxed{\mathcal E_{\rm rough}\ll N^{1-\kappa_0}.}
\]
This is the allowed branchwise payment for U-dependent extensions. No \(N^{o(1)}\) factor is carried into the logarithmic Fourier tails.

---

## 6. Scale relation and local medium rectangles

For a nonempty complete rectangle, the trim gives
\[
x\gg_{k_*}N^{1-\kappa_0},
\]
while the original product support gives
\[
x\ll_{k_*}N.
\]
Choose the fixed local constant \(c_0>0\) sufficiently small. Then
\[
c_0x\le N.
\]
Also,
\[
\frac1{1-\kappa_0}<1+\kappa
\]
because
\[
\kappa_0<\frac{\kappa}{1+\kappa}.
\]
Thus, after absorbing the fixed constant,
\[
N\le x^{1+\kappa}.
\]
Therefore every complete medium rectangle satisfies
\[
\boxed{c_0x\le N\le x^{1+\kappa}.}
\]

For the actual extension support,
\[
Q_{\rm ext}
\le N^{\Theta_{\rm ext}}
\ll
x^{\Theta_{\rm ext}/(1-\kappa_0)}
\le x^{\Theta_{\rm loc}},
\]
because
\[
\frac{\Theta_{\rm ext}}{1-\kappa_0}
<
\frac{0.5991}{1-10^{-6}}
<0.5995.
\]
The strict exponent gap absorbs fixed constants.

The all-\(U\) premise supplies, for every retained high-rank branch, complete rectangles
\[
x=UV,\qquad Q_1,Q_2,Q_3
\]
satisfying all four reviewed inequalities, including the endpoint products containing \(\beta\). No coverage proof is repeated here.

---

## 7. Application of the reviewed medium estimate

For each branch and Review13 scalar atom, the factor sequences are among the reviewed types:

- \(1\) or \(\mu\), on its individual interval;
- a rough sequence \(P^-(n)>z\);
- a bounded smooth/log-normalized factor;
- a complementary \(m\)-sequence bounded by \(\tau(m)^B\);
- a modulus factor supported on \((q,N)=1\).

The ordered Review13 factors remain in their prescribed \(Q_1,Q_2,Q_3\) slots. The \(\beta\)-factor is not moved to an \(n\)-slot.

The factor supports \((q_i,N)=1\) provide the primitive-\(N\) hypothesis. Any local auxiliary-coprimality restriction is handled by the reviewed SW estimate
\[
O_H\!\left(U\tau(k')^C\log^{-H}x\right)
\]
with its true coprime mean. The fixed \(\tau(k')^C\) factors are absorbed into the branch scalar norm and \(r_0\).

The reviewed tensor estimate supplies the exact principal term
\[
\frac{\mathbf 1_{(nm,l)=1}}{\phi(l)}.
\]
After the fixed convolution variables are summed, their product is the original \(b\), so the coprimality condition is exactly
\[
\mathbf 1_{(b,l)=1}.
\]
No factorwise approximation to \(\phi(l)\), density, or majorant is introduced.

Polynomial-frequency twists in the Review13 factors remain modulus twists such as \(q^{iT}\). They are separate one-bounded modulus factors. They are not transferred to an \(n\)-sequence.

---

## 8. Log-coordinate Fourier expansion

Write the smooth weight in logarithmic product coordinates as
\[
W_N(\mathbf u)
=
\int_{\|\boldsymbol\xi\|_\infty\le H_A}
\widehat W_N(\boldsymbol\xi)
e(\boldsymbol\xi\cdot\mathbf u)\,d\boldsymbol\xi
+
E_{H_A}(\mathbf u).
\]
The reviewed Fourier bounds give
\[
\int |\widehat W_N(\boldsymbol\xi)|\,d\boldsymbol\xi
\ll D_W,
\]
\[
\|E_{H_A}\|_\infty
\ll \frac{D_W}{H_A},
\]
where
\[
D_W
=
\sum_S\|\partial_{2S}W_N\|_1
=
\log^{C_W}N.
\]
Choose
\[
H_A=(\log N)^{L_A}
\]
with \(L_A\) fixed after all scalar-loss exponents are known.

For a retained mode, a phase \(e(\xi\log n)\) becomes \(n^{it}\), with
\[
|t|\ll H_A=(\log N)^{L_A}.
\]
This is within the reviewed polylogarithmic \(n\)-frequency range. The polynomial-frequency coefficient twists remain in modulus slots and do not leak into \(n^{it}\).

Let \(C_0=C_E+C_B+C_W+O_{k_*}(1)\). The absolute scalar mass of:

- Review13 sums/integrals;
- symmetry factors;
- dyadic normalizations;
- Fourier coefficients;
- finite proper-power charts

is at most \(\log^{C_0}N\). Apply the reviewed medium theorem with exponent
\[
H_0=A+C_0+O(1).
\]
Each retained branch contributes
\[
O\!\left(
\frac{x\log^{C_0}N}{\log^{H_0}x}
\right).
\]
Since \(x\ll N\) and \(\log x\asymp\log N\), summing all branches gives
\[
O\!\left(\frac N{\log^A N}\right).
\]

---

## 9. Fourier tails

Remove the intermediate \(b=N\) term before applying the mixed-moment estimates. The remaining tails are bounded only after the full modulus sum.

### Congruence tail

For \(b\ne N\), the factorization of the counting variables contributes at most \(\tau(b)^{h_*}\). For the modulus expansion,
\[
\sum_{\substack{l\le Q_{\rm ext}\\l\mid b-N}}
\tau(l)^K
\le \tau(|b-N|)^{K+1}.
\]
Thus, after summing the branch scalars,
\[
\sum_\alpha\sum_l
|\widetilde\rho_\alpha(l)|
\mathbf 1_{b\equiv N\pmod l}
\ll
(\log N)^{C_E+C_B}
\tau(b)^{h_*}\tau(|b-N|)^{K+1}.
\]
The fixed exponent \(r_0\) was chosen to dominate \(h_*\) and \(K+1\). The reviewed shifted mixed-moment estimate therefore gives
\[
\sum_{\substack{b\asymp x\\b\ne N}}
\tau(b)^{r_0}\tau(|b-N|)^{r_0}
\ll x\log^{C_{\rm mom}}x.
\]
Consequently, the congruence tail is
\[
\ll
\frac{D_W}{H_A}
(\log N)^{C_E+C_B}
x\log^{C_{\rm mom}}N.
\]
Summing the finitely many original \(b\)-dyads changes only the logarithm power.

### Principal tail

For every branch,
\[
\sum_{l\le Q_{\rm ext}}
\frac{|\widetilde\rho_\alpha(l)|}{\phi(l)}
\ll
(\log N)^{C_E}
\sum_{l\le Q_{\rm ext}}
\frac{\tau(l)^K}{\phi(l)}.
\]
By Lemma 1,
\[
\sum_{l\le Q_{\rm ext}}
\frac{\tau(l)^K}{\phi(l)}
\ll
(\log N)^{2^K}.
\]
The counting-factor multiplicity contributes
\[
\sum_{b\ll N}\tau(b)^{h_*}
\ll N(\log N)^{2^{h_*}-1}.
\]
Hence the principal tail is
\[
\ll
\frac{D_W}{H_A}
N(\log N)^{C_E+C_B+2^K+2^{h_*}}.
\]

Choose \(L_A\) larger than
\[
A+C_W+C_E+C_B+C_{\rm mom}+2^K+2^{h_*}+O(1).
\]
Both Fourier tails are then
\[
O\!\left(\frac N{\log^A N}\right).
\]
No \(N^{o(1)}\) factor appears in either tail.

---

## 10. Intermediate \(b=N\)

Although the final physical prime product cannot equal even \(N\), individual HB convolution branches can produce \(b=N\). Their cancellation cannot be assumed before summation.

For each branch:

- the number of ordered counting factorizations of \(N\) is at most \(\tau(N)^{h_*}\);
- the modulus expansion contributes \(\tau(l)^K\);
- the structural branch and scalar multiplicities contribute \(\log^{O(1)}N\).

Thus the congruence-channel \(b=N\) contribution is at most
\[
(\log N)^{C_E+C_B}
\tau(N)^{h_*}
\sum_{l\le Q_{\rm ext}}\tau(l)^K
\ll
Q_{\rm ext}N^{o(1)}
=
N^{\Theta_{\rm ext}+o(1)}.
\]
The principal-channel contribution is at most
\[
(\log N)^{C_E+C_B}
\tau(N)^{h_*}
\sum_{l\le Q_{\rm ext}}\frac{\tau(l)^K}{\phi(l)}
\ll
N^{o(1)}(\log N)^{2^K+O(1)}.
\]
Both are below \(N/\log^A N\). The same argument, with the physical bound \(|\rho_N|\le1\), handles any low-rank or no-medium intermediate \(b=N\) terms.

---

## 11. Low ranks, no-medium branches, and reviewed remainders

### Low ranks \(0,1,2\)

The reviewed input applies to the actual physical upper coefficient with raw support exponent \(19/48\) and fixed pointwise logarithmic norm. The required support inequality is
\[
2\left(\frac{19}{48}+\delta_{\rm lr}\right)
<1-\kappa_0,
\]
which was verified above.

The conclusion supplied by the reviewed below-half theorem is
\[
O_{A,W}\!\left(\frac N{\log^A N}\right).
\]
The inequality on exponents is only a hypothesis of that theorem; it is not a claim that the low-rank contribution is bounded by the numerical power
\[
N^{2(19/48+\delta_{\rm lr})}.
\]

### No-medium one- and two-long branches

The physical coefficient satisfies
\[
|\rho_N(l)|\le1\le\tau(l)^J.
\]
The fixed scalar factorizations contribute at most \(\log^C N\). The reviewed no-medium estimate therefore applies, with the same signed coefficient in both channels. Its support and reserve conditions hold because
\[
\Theta_{\rm ext}<\Theta_{\rm loc},
\]
\[
20\zeta+\Theta_{\rm loc}<1,
\qquad
40\zeta+\frac32\Theta_{\rm loc}<1.
\]

### Other reviewed terms

The following are taken directly from the reviewed inputs:

- the smooth small-product trim;
- original proper-power correction;
- original Mellin tails;
- any endpoint charts not belonging to the medium rectangles;
- the exact product \(b=N\) estimates already incorporated above.

Their theorem exponents are chosen together with \(H_0\) and \(L_A\), so their total contribution is
\[
O_{A,W}\!\left(\frac N{\log^A N}\right).
\]

---

## 12. Completion

Combining:

1. the retained medium branches;
2. the branchwise rough-square collision error;
3. the low-rank contribution;
4. the no-medium contribution;
5. both Fourier tails;
6. intermediate \(b=N\);
7. trim, proper powers and original Mellin tails,

gives
\[
\boxed{
\sum_l \rho_N(l)
\left[
\sum_{b\equiv N\pmod l}W_N
-
\sum_{(b,l)=1}\frac{W_N}{\phi(l)}
\right]
=
O_{A,W}\!\left(\frac N{\log^A N}\right).
}
\]

The coefficient in this final formula is the original physical, signed, squarefree \(\rho_N\). The branch extensions occur only in an exact add-subtract identity and have been paid in both channels. The physical coefficient is not replaced by its majorant, and no density conclusion is inferred from the discrepancy estimate.

---

## Weight ledger

| Contribution | Bound | Channel |
|---|---:|---|
| Review13, branch, dyadic and Fourier scalar mass | \(\log^{C_0}N\) | Both |
| U-dependent rough-square extensions | \(O(N^{1-\omega/2})\) | Count and exact principal |
| Medium rectangles | \(O(N/\log^A N)\) | Both |
| Low ranks \(0,1,2\) | Reviewed below-half \(O_A(N/\log^A N)\) | Both |
| No-medium one/two-long | Reviewed \(O_A(N/\log^A N)\) | Both |
| Congruence Fourier tail | \(O(N/\log^A N)\) | Congruence |
| Principal Fourier tail | \(O(N/\log^A N)\) | Exact \(1/\phi\) |
| Intermediate \(b=N\) | \(N^{\Theta_{\rm ext}+o(1)}\) and \(\log^{O(1)}N\) | Count and principal |
| Trim, proper powers, Mellin tails | Reviewed \(O_A(N/\log^A N)\) | Both |

---

## Self-audit

- The compiler relation is respected:
  \[
  \ell_\beta=\nu_0\eta,\qquad \omega=\nu_0\eta^2.
  \]
  No incompatible \(\ell_\beta<\omega/10\) condition appears.
- Every label, ordered mask, HB index, \(U\)-branch, \(Q_i\)-slot, dyadic split, scalar integral, Fourier mode and modulus \(l\) is summed. No free index remains.
- HB signs, binomial factors, causal \(\beta\)-signs and the physical signs of \(\rho_N\) are retained. Absolute values occur only in error estimates.
- Each U-dependent extension is used only on its own branch. The exact identity is in terms of modulus coefficients, not equality on prime-counting tuples.
- The extension support is the actual \(Q_{\rm ext}\), not an unjustified restriction to \(D_*\).
- Rough-square errors are paid in both the congruence and exact \(1/\phi\) channels, with genuine branch and convolution multiplicities.
- The divisor estimate has the correct \(\log^{2^K}\) principal-channel exponent. No \(N^{o(1)}\) loss enters a logarithmic Fourier tail.
- The low-rank exponent inequality is used only to invoke the reviewed below-half theorem; no invented numerical power estimate is asserted.
- The scale relation \(c_0x\le N\le x^{1+\kappa}\) and the support relation \(Q_{\rm ext}\le x^{\Theta_{\rm loc}}\) are both verified.
- The same signed coefficient occurs in the congruence and principal channels, and the mean remains exactly \(1/\phi(l)\) with the correct coprimality indicator.
- The only conditional input is the explicitly stated all-\(U\) whole-box endpoint premise. No coverage proof, marked recurrence, numerical \(G(a)\), GRH, Lean verification, density theorem or unconditional prime-product conclusion is claimed.
