## Decision

**Conditional join succeeds.** No additional premise is needed beyond the stated all-\(U\) whole-box endpoint packing and reviewed inputs. A single \(U\)-independent extension is unnecessary: enumerate all licensed \(U\)-branches before Fourier expansion, choose their Review13 extensions simultaneously, freeze every causal sign, and use each extension only on its own branch. Equality on physical prime tuples and linearity make this exact. The nonsquarefree remainders are uniformly \(O((N+D_*)N^{-\omega+o(1)})\), hence below \(N^{1-\kappa_0}\). The remaining medium, low-rank, no-medium, trim, proper-power, Mellin, and Fourier-tail terms close. The same signed \(\rho_N\) and exact \(1/\phi(l)\) mean remain throughout.

## 1. Quantifiers and fixed policy

Fix \(k\le k_*\), the labels, \(a_*>0\), the smooth family \(W_N\), and all policy constants. Let \(r_0\) dominate \(J\), the complementary-sequence exponent \(B\), and every fixed divisor-function exponent appearing in Review13. Put
\[
R=S=r_0,\qquad K_{\rm mom}=2^{2r_0}.
\]

Choose, before \(N\),
\[
\zeta=10^{-4},\qquad \sigma=\frac{\zeta}{2000},
\]
and
\[
\kappa=\min\!\left(\frac{\zeta}{400000},\frac1{4K_{\rm mom}}\right).
\]
Then \(\kappa<\sigma/100\) and \(\kappa<1/(2K_{\rm mom})\). Choose
\[
\omega=\min(a_*/4,10^{-4}),
\]
and
\[
\kappa_0=\frac12\min\!\left\{
\omega,\frac{\kappa}{4(1+\kappa)},10^{-4}
\right\}.
\]
Choose \(\ell_\beta>0\) sufficiently small, say
\[
\ell_\beta<\min(\omega/10,10^{-4}),
\]
and reserve total exponent loss \(\eta=10^{-2}\) for endpoint charts, scalar factorizations and complementary thresholds.

These choices give
\[
20\zeta+\Theta_{\rm loc}=0.6015<1,
\]
\[
40\zeta+\frac32\Theta_{\rm loc}=0.90325<1,
\]
and, since \(\kappa_0\le 5\cdot10^{-5}\),
\[
\frac{0.599}{1-\kappa_0}<0.5995=\Theta_{\rm loc}.
\]
They also give
\[
2\left(\frac{19}{48}+\eta\right)
=0.81166\ldots<1-\kappa_0.
\]
Thus all stated low-rank and no-medium budgets hold. For sufficiently large \(N\),
\[
z=N^{o(1)}<w=N^\omega<cN^{a_*},
\]
so every original labelled prime is rough at both levels.

For each requested \(A>0\), choose the Fourier cutoff exponent and the reviewed theorem exponent after all fixed scalar losses are known, but before \(N\). Constants may depend on \(A,W,k_*\), labels and the policy, never on \(N\).

## 2. Unrestricted coefficient extension and its rough-square remainder

Let \(\mathcal U\) be the finite family of all required complete \(U\)-dyads, including any prescribed complementary \(m\)-splits. The explicit all-\(U\) premise supplies, for every retained high-rank label \(\lambda\) and every \(U\in\mathcal U\), a whole-box partition independent of the individual tuple, Fourier mode, discrepancy and its sign.

Choose all these partitions first. For each \((\lambda,U)\), define \(\widetilde c_{\lambda,U}\) to be the full Review13 right-hand side on every integer tuple, without imposing squarefreeness. Thus:

- it agrees with the physical coefficient wherever no \(p^2\), \(p\ge w\), occurs in a rough convolution/modulus factor;
- its factors remain supported on \((q_i,N)=1\);
- the \(\beta\)-factor remains supported on primes \(<w\) and \(e\le N^{\ell_\beta}\);
- all other support restrictions are exactly those of the licensed Review13 factors;
- its nonsquarefree part is supported on the union of the fixed factor supports with some rough factor divisible by \(p^2\), \(p\ge w\).

The scalar sum/integral has absolute mass \(O_{\rm policy}(\log^C N)\). Convolution of the fixed number of one-bounded factors gives the pointwise bound
\[
|\widetilde c_{\lambda,U}|\ll_{\rm policy}
\log^C N\,\tau(\cdot)^C.
\]
For indistinguishable labels, retain exactly
\[
\frac{M_1M_2M_3}{M_{\rm all}},
\]
with the mask permuted together with the tuple. An empty group contributes \(\delta_1\). These factors are included in the scalar norm and are not approximated.

There is no need to identify \(\widetilde c_{\lambda,U}\) and \(\widetilde c_{\lambda,U'}\) off physical support. For every \(U\),
\[
\widetilde c_{\lambda,U}=c_\lambda
\]
on the original prime tuple. Hence, before any Heath–Brown expansion,
\[
\mathcal D(c_\lambda;W_N)
=\mathcal D(\widetilde c_{\lambda,U};W_N)
\]
for every branch. The extensions are therefore chosen simultaneously before Fourier expansion, and each is used only on its actual HB branch. This is the required payment for allowing \(U\)-dependence.

The physical \(\rho_N\) remains squarefree. Nonsquarefree moduli can nevertheless arise after convolution of its factor expansion. Their total count- and principal-channel cost is bounded by
\[
\mathcal S_w=
\sum_{\substack{l\le D_*\\ \exists p\ge w:\ p^2\mid l}}
\tau(l)^C\left(\frac Nl+1+\frac N{\phi(l)}\right).
\]
Write \(l=p^a r\), \(a\ge2\), \(p\ge w\), \((p,r)=1\). Uniformly for \(l\le D_*\),
\[
\tau(l)^C=N^{o(1)}.
\]
For the congruence-count term,
\[
\sum_{p,a,r}\frac1{p^a r}
\ll \log D_*\sum_{p\ge w}\frac1{p^2}
\ll \frac{\log D_*}{w},
\]
and
\[
\sum_{p,a}\left\lfloor\frac{D_*}{p^a}\right\rfloor
\ll \frac{D_*}{w}.
\]
For the principal term, using
\[
\sum_{r\le Y}\frac1{\phi(r)}\ll\log Y
\]
and
\[
\frac1{\phi(p^a)}\ll p^{-a},
\]
gives
\[
\sum_{p,a,r}\frac1{\phi(p^a r)}
\ll \frac{\log D_*}{w}.
\]
Consequently,
\[
\mathcal S_w\ll (N+D_*)N^{-\omega+o(1)}.
\]
Since \(\kappa_0<\omega\), the \(N^{o(1)}\) can be absorbed in the fixed gap, yielding
\[
\mathcal S_w\ll N^{1-\kappa_0}.
\]
Thus both channels are paid by the below-half ledger, not by replacing the signed coefficient with a majorant.

## 3. Original dyads, roughness and the HB identity

After the reviewed trim \(b<2N^{1-\kappa_0}\), retain the original smooth dyads \(R_i\). Put
\[
X=\prod_iR_i,\qquad X_+=2^kX,
\]
and fix
\[
z=f(2^{6k_*+2}X_+),\qquad
f(s)=s^{1/(\log\log s)^3},
\]
before applying the HB identity.

For every nonempty complete rectangle,
\[
2^{-7k-1}X\le x\le 2^{6k-1}X_+.
\]
Since \(k\le k_*\) and \(f\) is eventually increasing,
\[
f(x)\le z.
\]
Conversely, the argument of \(f\) differs from \(x\) by only a fixed multiplicative factor. Hence
\[
\log z
=\frac{\log x+O_{k_*}(1)}
       {(\log\log x+O(1/\log x))^3}
\le \frac{2\log x}{(\log\log x)^3},
\]
so
\[
z\le x^{2/(\log\log x)^3}.
\]

For each original variable set
\[
Z_i=(2R_i)^{1/3}.
\]
On its support \(n_i<2R_i=Z_i^3\), so the stated identity is exact:
\[
\Lambda(n_i)=
\sum_{j=1}^{3}(-1)^{j-1}\binom3j
\mu_{Z_i}^{*j}*1^{*(j-1)}*\log(n_i).
\]
The lowercase \(z\) is the roughness parameter; the uppercase \(Z_i\) is the HB truncation.

An individual medium factor in
\[
[X^{3\zeta},X^{1/3+\zeta/4}]
\]
lies in
\[
[x^{2\zeta},x^{1/3+\zeta/2}]
\]
for large \(N\), since \(x/X\) and \(X_+/X\) are bounded by fixed powers of \(2\). Thus it has exactly the interval range required by the reviewed medium estimate.

The original smooth geometric cutoffs remain attached to the product variables. Any dyadic partition needed to put a complementary convolution factor into a single \(m\)-dyad is chosen from the prelicensed finite family; it contributes only logarithmic scalar multiplicity. No original cutoff is replaced by a sharp interval.

For a nonempty complete rectangle, the trim gives
\[
x\gg_{k_*}N^{1-\kappa_0},
\]
while the original support \(b=O(N)\) gives \(x\ll_{k_*}N\). Therefore one may choose the fixed \(c_0\) so that
\[
c_0x\le N.
\]
Moreover,
\[
(1-\kappa_0)(1+\kappa)>1
\]
because \(\kappa_0<\kappa/[4(1+\kappa)]\), and hence, after absorbing the fixed constants,
\[
N\le x^{1+\kappa}.
\]
Thus every complete medium rectangle satisfies
\[
c_0x\le N\le x^{1+\kappa}.
\]
It also gives
\[
D_*=N^{0.599}
\ll x^{0.599/(1-\kappa_0)}
\le x^{\Theta_{\rm loc}},
\]
with the strict exponent gap absorbing constants.

## 4. Signed HB rectangles and normalization

Apply the identity independently to each labelled prime variable. If variable \(i\) uses HB index \(j_i\in\{1,2,3\}\), its exact sign is
\[
(-1)^{j_i-1}\binom3{j_i}.
\]
The causal sign in \(\beta^{\rm sign}\) is frozen before Fourier expansion. The Review13 factors
\[
\gamma_1\gamma_2(\gamma_3\beta^{\rm sign})
\]
are inserted into the exact tensor slots. No absolute value is taken in the main discrepancy.

The HB \(\log\)-factor is not discarded. If its convolution variable lies in a dyadic interval \(r\asymp T\), write exactly
\[
\log r=(\log T)\left(1+\frac{\log(r/T)}{\log T}\right).
\]
The first factor is an explicit scalar; the second is a bounded smooth/log-normalized factor. Similarly, on \(n\asymp R_i\), retain
\[
\frac1{\log n}
=\frac1{\log R_i}
 \left(1+\frac{\log(n/R_i)}{\log R_i}\right)^{-1}.
\]
Thus the original \(1/\log n\) normalization is never absorbed into an unrelated coefficient. The reviewed proper-power correction removes the weights \(1/r\) on \(n=p^r\), \(r\ge2\).

The explicit all-\(U\) endpoint premise supplies the complete rectangles
\[
x=UV,\qquad Q_1,Q_2,Q_3
\]
satisfying the four stated inequalities, including the upper-endpoint products containing \(\beta\). The factor sequences are precisely among the reviewed types:

- \(1\) or \(\mu\), with its individual interval;
- a rough sequence \(P^-(n)>z\);
- a bounded smooth/log-normalized factor;
- a complementary \(m\)-sequence bounded by \(\tau(m)^B\).

The factor supports \((q_i,N)=1\) also supply the primitive-\(N\) hypothesis.

For ranks \(0,1,2\), the coefficient is the actual physical upper coefficient off the already-paid rough-square set. Its Review13 scalar norm is logarithmic, so the stated raw support exponent \(19/48\) and pointwise norm apply. The inequality above places these terms in the reviewed below-half result.

For the no-medium one- and two-long branches, the actual coefficient satisfies
\[
|\rho_N(l)|\le 1\le \tau(l)^J,
\]
and the fixed scalar factorizations add at most \(\log^C N\). Hence the reviewed no-medium estimate applies with the same signed coefficient. No marked recurrence is used.

## 5. Medium estimate and Fourier expansion

On each complete rectangle, apply the reviewed tensor discrepancy estimate to every Review13/HB atom. Its auxiliary-coprimality SW estimate has the true coprime mean, and the tensor estimate supplies exactly
\[
\frac{\mathbf 1_{(nm,l)=1}}{\phi(l)}.
\]
After summing the fixed convolution factors, these coprimality conditions reconstruct
\[
\frac{\mathbf 1_{(b,l)=1}}{\phi(l)}.
\]
Thus the principal channel is never replaced by a density or by a majorant. The same signed \(\rho_N(l)\) multiplies both the congruence and principal channels.

In logarithmic product coordinates write
\[
W_N(\mathbf u)=
\int_{\|\boldsymbol\xi\|_\infty\le H_A}
\widehat W_N(\boldsymbol\xi)
e(\boldsymbol\xi\cdot\mathbf u)\,d\boldsymbol\xi
+E_{H_A}(\mathbf u),
\]
where
\[
\int|\widehat W_N|
\ll D_W,\qquad
D_W=\sum_S\|\partial_{2S}W_N\|_1
=\log^{O(1)}N,
\]
and
\[
\|E_{H_A}\|_\infty\ll D_W/H_A.
\]
Choose
\[
H_A=(\log N)^{L_A}
\]
with \(L_A\) sufficiently large and within the reviewed SW range.

For a retained Fourier mode, the phase on an integer factor is \(n^{it}\) with \(|t|\ll H_A\), hence of fixed polylogarithmic size. Review13 twists of possibly polynomial frequency remain exclusively in modulus slots. No such twist is moved to an \(n\)-sequence.

The total absolute mass of Review13 scalars, symmetry factors, dyadic scalars and Fourier coefficients is \(\log^{C_{\rm pol}}N\). Applying the reviewed estimate with exponent
\[
H_0=A+C_{\rm pol}+O_{k_*}(1)
\]
therefore gives
\[
O\!\left(\frac{x\log^{C_{\rm pol}}N}{\log^{H_0}x}\right)
=O\!\left(\frac N{\log^A N}\right),
\]
because \(x\le N/c_0\) and \(\log x\asymp\log N\).

### Fourier tail

After the full modulus sum, the congruence tail is bounded by
\[
\tau(b)^{r_0}\tau(|b-N|)^{r_0}.
\]
For \(b\ne N\), the supplied shifted mixed-moment estimate gives
\[
\sum_{b\asymp x}
\tau(b)^{r_0}\tau(|b-N|)^{r_0}
\ll x\log^C x.
\]
Hence the count-channel tail is
\[
\ll \frac{D_W}{H_A}x\log^C N.
\]

For the principal tail, absolute summation over the exact coprime mean gives
\[
\sum_{l\le D_*}\frac{\tau(l)^C}{\phi(l)}
\ll\log^{C+1}N,
\]
and therefore
\[
\sum_{l\le D_*}\frac{\tau(l)^C}{\phi(l)}
\sum_{(b,l)=1}|E_{H_A}(b)|
\ll \frac{D_W}{H_A}N\log^{C+1}N.
\]
The unshifted mixed-moment estimate is available if the tensor factorization introduces additional \(\tau(b)\)-losses. Choosing \(L_A\) large enough makes both tails
\[
O(N/\log^A N).
\]

The intermediate \(b=N\) term is not silently discarded. Its congruence-channel cost is at most
\[
D_*N^{o(1)}=N^{0.599+o(1)},
\]
and its principal-channel cost is
\[
\sum_{l\le D_*}\frac{\tau(l)^C}{\phi(l)}
\ll\log^{C+1}N.
\]
Both are admissible. In the final physical support, \(N\) is even while every labelled prime is eventually \(>2\), so the original prime product is odd and cannot equal \(N\); nevertheless the exact intermediate removal is retained.

No arbitrary logarithmic Fourier expansion is multiplied by \(N^\varepsilon\): every low-frequency scalar mass is logarithmic, while the only \(N^{o(1)}\) factors occur in separately quantified power-saving remainders.

## 6. Weight ledger

| Contribution | Bound/payment | Channel |
|---|---:|---|
| Review13 atoms, symmetry and dyadic scalars | \(\log^{C_{\rm pol}}N\) total absolute mass | Both, signs retained |
| Rough-square extension | \((N+D_*)N^{-\omega+o(1)}\le N^{1-\kappa_0}\) | Count and principal |
| Low ranks \(0,1,2\) | \(N^{2(19/48+\eta)}\le N^{1-\kappa_0}\) | Below-half result |
| No-medium one/two-long | Reviewed estimate using \(\Theta_{\rm loc}=1199/2000\) | Both |
| Complete medium rectangles | \(x\log^{C_{\rm pol}}N/\log^{H_0}x\) | Both |
| Fourier count tail | \(xD_W\log^C N/H_A\) | Congruence |
| Fourier principal tail | \(ND_W\log^C N/H_A\) | Principal |
| Intermediate \(b=N\) | \(N^{0.599+o(1)}\) and \(\log^{O(1)}N\) | Count and principal |
| Trim, proper powers, Mellin tails | Reviewed inputs | Both |

## 7. Self-check and status

- All indices—labels, HB indices, atoms, rectangles, \(U\)-branches, convolution factors and Fourier modes—are summed. No free index remains.
- The HB signs, binomial factors, causal \(\beta\)-signs and physical \(\rho_N\)-signs are unchanged. Absolute values occur only in error estimates.
- The factor \(M_1M_2M_3/M_{\rm all}\) is exact, masks are permuted with the tuple, and empty groups use \(\delta_1\).
- The HB \(\log\) and original \(1/\log\) factors remain explicit.
- The same \(\rho_N\) occurs in both channels, and the mean remains exactly \(1/\phi(l)\) with the correct coprimality condition.
- The scale relation \(c_0x\le N\le x^{1+\kappa}\) follows from trim, \(b=O(N)\), and \(\kappa_0<\kappa/[4(1+\kappa)]\).
- Pointwise positivity or upper-bound structure of the physical coefficient is not replaced by its majorant. No distribution statement is inferred.
- No marked descendant recurrence, numerical \(G(a)\), density theorem or unconditional prime-product declaration is used.

The first use of the explicit all-\(U\) premise is the simultaneous construction of the branchwise extensions. Without it, a concrete failure already occurs for two indistinguishable labels when changing \(U\) moves a factor between ordered slots and changes the licensed mask partition; an omitted \(U\)-branch would have no applicable tensor estimate. Under the stated premise, no further conditional input remains.
