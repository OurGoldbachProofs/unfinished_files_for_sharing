## Decision card

**Local verdict: CONDITIONAL.**

- **Verified:** the odd-first-exit sign identity, causal parity rules, sign-dependent beta attachment, upper density projection, repeated-label/repeated-prime normalization, abstract three-factor tensor identity, \(C\ge1\) packing algebra, and square-collision estimate.
- **Failed as a proof, but not shown false:** the complete files do not give an exact expansion of the concrete finite causal coefficient \(a_N\) or \(\rho_N^{\rm up}\) into the signed slot-convolution atoms required by `coef:tensor-identity`. The finite-realization proposition assumes “coefficient factorization conditions”; that cannot itself certify the missing concrete factorization.
- **Conditional:** the meaning of \(p_3\), the \(C<1\) capacity reserves, the \(q_0<1\) endpoint case, the physical instantiation of the beta polynomials, and factorwise \((q_i,N)=1\) support.
- The source consistently intends to use the **same** \(\rho_N^{\rm up}\) for the majorant, density, and distribution. No replacement by a different distribution-friendly coefficient occurs. Distribution closure nevertheless inherits the missing atom-expansion interface.
- This is only a local physical/tensor judgment, not a verdict on the full paper or on \(G(a)\).

---

## 1. Source premises, proved deductions, and unproved interfaces

### Source premises or expressly allowed inputs

1. `sv:upper-cubes` and the following parity paragraphs prescribe odd-rank upper cube tests and causal cap changes.
2. `sv:finite-realization` explicitly assumes small-prime beta polynomials satisfying
   \[
   B^-\le I_0\le B^+.
   \]
3. `coef:full-squares` and `coef:selected-squares` supply the full and selected-complement square hypotheses at the auxiliary level.
4. The later prime-product proof supplies the medium-length range
   \[
   x^{2\zeta}\le U\le x^{1/3+\zeta/2}.
   \]
5. The `coef:medium-checks` table explicitly asserts residue-coprimality support for the three modulus factors.
6. The complete coefficient appendix contains explicit Brun polynomials in `coef:Brun-order`, with squarefree coefficients of absolute value at most one.
7. The permitted numerical and raw-density inputs \(E_{\rm up}+2u<K\) are taken as given.

### Proved deductions

- Odd first exits give a positive correction in the first-exit identity.
- Even/odd outer/inner rounding has the correct coefficientwise sign.
- The sign-dependent beta attachment gives the pointwise majorant.
- The upper projection has the required inequality direction.
- The label factorial identity and three-group convolution identity are exact under their stated conventions.
- The \(C\ge1\) packing and its three monomial estimates are algebraically correct.
- Squarefree removal is supported only on moduli with a repeated rough prime, apart from the separately treated exact-product endpoint.

### Unproved interfaces

- No displayed formula in the complete supplied files expands the actual finite tree coefficient as
  \[
  \rho_N^{\rm up}
  =\sum_\alpha c_\alpha\,\mathbf 1_{\rm sf}
     \frac{H_\alpha*N_{J_\alpha}*b_{\alpha}}{M_\alpha}.
  \]
- The symbol \(p_3\) in the \(W\)-alternative is not defined as a whole-box endpoint.
- The proof states, but does not fully derive, the \(C<1\) inequalities \(1<D/A\) and the combined \(AD\) reserve.
- The continuity statement is only for \(q_0\in[1,1+\kappa_*]\).
- The physical \(B^\pm\) are not explicitly identified with the later explicit Brun-polynomial construction specialized to \(P_N(w)\).
- The medium-check table states factorwise residue-coprimality, but the convolution construction does not explicitly enforce it factor by factor.

---

## 2. Finite causal tree, signs, and the physical coefficient

### 2.1 First exits and parity

For a prefix-closed squarefree tree \(\mathcal T\), write
\[
a(d)=\mu(d)\mathbf 1_{d\in\mathcal T}.
\]
The proof of `sv:first-exit` is exact. The complete Euler product is
\[
\prod_{p\in\mathcal P}(1-\xi(p)).
\]
Every excluded continuation has a unique first excluded prefix \(e\). Its complete continuation contributes
\[
\mu(e)\xi(e)\prod_{p<p_{\rm last}(e)}(1-\xi(p)).
\]
Subtracting it from the complete product gives the source identity. If every first exit has odd rank, then \(\mu(e)=-1\), so the correction is positive:
\[
\sum_{d\in\mathcal T}\mu(d)\xi(d)
=
\prod_p(1-\xi(p))
+
\sum_{e\text{ first exit}}
 \xi(e)\prod_{p<p_{\rm last}(e)}(1-\xi(p)).
\]
Taking \(\xi(p)=\mathbf 1_{p\mid n}\) proves the rough-indicator majorant. The identity is finite and therefore also valid for negative \(n\) and for \(n=0\).

The parity rules in the source are sufficient:

- ordinary upper exclusions occur at odd ranks;
- an even-prefix cap change occurs after admission and therefore creates no even exclusion;
- an odd-prefix cap change is made before its own odd cube test and is causally fixed;
- a retained odd cube implies its own square;
- ordering implies the following even square.

Thus coefficientwise rounding does not destroy the odd-first-exit property.

The “outer at even rank, inner at odd rank” rule also has the correct coefficientwise direction:

- at even rank, \(\mu(d)=+1\), so retaining an extra prefix changes \(0\) to \(1\);
- at odd rank, \(\mu(d)=-1\), so excluding an extra prefix changes \(-1\) to \(0\).

This gives \(a_N(d)\ge\lambda_N(d)\) as asserted. That inequality alone would not prove positivity; positivity uses the separate fact that \(a_N\) is itself the Möbius coefficient of an odd-exit tree. The source does retain that fact.

### 2.2 Physical \(\lambda\) versus auxiliary \(\ell_{\rm aux}\)

The two levels have different functions:

- The **physical level** \(\lambda\) controls membership in the actual upper tree, odd cube tests, residual levels, the integer coefficient, and its density.
- The **auxiliary level** \(\ell_{\rm aux}\) is used only for the full and selected square conditions needed to factor the coefficient. Near the three-slot \(W\)-branch it may exceed the physical cap.

The source explicitly says that the auxiliary cover “never replaces the physical cap in a density or residual level.” That separation is correct.

### 2.3 Sign-dependent beta attachment

Let \(a^+(d)=\max(a_N(d),0)\) and \(a^-(d)=\max(-a_N(d),0)\). Let \(b^\pm(e)\) be the coefficients of \(B^\pm\). If the small and rough prime universes are disjoint, the physical coefficient can be written exactly as
\[
\rho_N^{\rm up}
=
a^+*b^+-a^-*b^-.
\]
Equivalently, for each rough \(d\), attach \(b^+\) when \(a_N(d)>0\) and \(b^-\) when \(a_N(d)<0\).

Because every \(q\) has a unique small/rough factorization,
\[
\rho_N^{\rm up}(q)
=
a^+(d)b^+(e)-a^-(d)b^-(e),
\qquad q=de,
\]
with no multiple small/rough decompositions. Hence:

- squarefreeness follows if the rough and beta coefficients are squarefree;
- boundedness follows from the corresponding coefficient bounds;
- the sign of \(\rho_N^{\rm up}(q)\) need not be fixed.

For every integer \(n\),
\[
\begin{aligned}
R_N(n)
&=\sum_{d\mid n}a^+(d)B^+(n)
 -\sum_{d\mid n}a^-(d)B^-(n)\\
&\ge I_0(n)\sum_{d\mid n}\bigl(a^+(d)-a^-(d)\bigr)\\
&=I_0(n)\sum_{d\mid n}a_N(d).
\end{aligned}
\]
For negative coefficients the inequality reverses correctly because \(B^-\le I_0\). The rough-tree first-exit identity then gives
\[
R_N(n)\ge
\mathbf 1_{(n,P_N(N^{\rho_0}))=1}\ge0.
\]

Thus the majorant bridge is algebraically sound, subject to the actual beta polynomials having the stated ordering and disjoint support.

### 2.4 Density projection and the same coefficient

Let
\[
L^\pm=\sum_{e\text{ small}}\frac{b^\pm(e)}{\varphi(e)},
\qquad
V=V_N(w).
\]
The physical density is exactly
\[
\sum_q\frac{\rho_N^{\rm up}(q)}{\varphi(q)}
=
\sum_d\frac{a^+(d)}{\varphi(d)}L^+
-\sum_d\frac{a^-(d)}{\varphi(d)}L^-.
\]
Therefore
\[
\begin{aligned}
\sum_q\frac{\rho_N^{\rm up}(q)}{\varphi(q)}
-V\sum_d\frac{a_N(d)}{\varphi(d)}
&=
\sum_d\frac{a^+(d)}{\varphi(d)}(L^+-V)\\
&\quad-\sum_d\frac{a^-(d)}{\varphi(d)}(L^--V).
\end{aligned}
\]
This is controlled in the required upper direction by the absolute beta error
\[
\max_\pm |L^\pm-V|
\sum_d\frac{|a_N(d)|}{\varphi(d)}.
\]
Thus pointwise beta ordering alone is not being misused as a density estimate.

The projection in `sv:upper-projection` is also correct. In the decreasing-prime order, a first exit whose last prime is at least \(w\) has every small prime in its preceding continuation, so those terms factor out \(V_N(w)\). First exits whose last prime is below \(w\) give additional nonnegative terms. Hence
\[
V_N(w)\sum_{d\text{ rough}}\lambda_N(d)g_N(d)
\le
\sum_{d\text{ full}}\lambda_N(d)g_N(d).
\]
The source bridges the finite coefficient \(a_N\) and the ideal/raw coefficient \(\lambda_N\) by its asserted fine-box error. With the allowed beta and numerical density inputs, this yields the density bound for the same physical \(\rho_N^{\rm up}\), not for a replacement coefficient.

### 2.5 Missing concrete atom expansion

The complete source defines finite prefix policies, rational cells, parent labels, marked states, and abstract slot labels. It does **not** define the signed “atoms” of the physical coefficient or prove an identity such as
\[
a_N(d)
=
\sum_\alpha \epsilon_\alpha
\,\mathbf 1_{\rm sf}
\frac{H_\alpha*N_{J_\alpha}}{M_\alpha}.
\]
The coefficient appendix introduces \(N_J\), \(M\), \(M_j\), and “a signed atom” only after the physical tree has already been constructed. It never supplies the map from cap decisions to those atoms.

The sentence

> “There are finitely many atoms, with fixed total absolute scalar norm, before \(N\) grows”

is an assertion, not a derivation. Likewise, `sv:finite-realization` assumes the “coefficient factorization conditions”; even if those conditions mean only the square inequalities, they do not prove the missing signed-convolution expansion. If they mean the factorization itself, the use is circular.

This is the central proof-closure failure.

---

## 3. Tensor identity, multiplicities, signs, and squarefreeness

### 3.1 Repeated labels versus repeated primes

After refinement to disjoint half-open interval labels, let \(m_I\) be the number of slots carrying label \(I\), and
\[
M=\prod_I m_I!.
\]
If \(N_J\) is the unrestricted prime convolution of the slot list, then on its support
\[
N_J(n)=\frac{M}{\prod_p\nu_p(n)!},
\]
where \(\nu_p(n)\) is the number of slots choosing the same prime \(p\).

The two factorials have different meanings:

- \(m_I!\) counts permutations of slots carrying the same interval label;
- \(\nu_p(n)!\) counts slots that choose the same prime.

Disjoint labels are essential: a given prime can occur only in slots carrying the one label whose interval contains it.

For squarefree \(n\), every \(\nu_p(n)\in\{0,1\}\), so \(N_J(n)=M\). Therefore
\[
\frac{\mathbf 1_{\rm sf}N_J}{M}
\]
is the correctly normalized squarefree coefficient. One must not divide again by \(\prod_p\nu_p(n)!\) after squarefree restriction.

### 3.2 Three group coefficients

For a fixed partition \(J=J_1\sqcup J_2\sqcup J_3\), set
\[
M_j=\prod_I m_{I,j}!,
\qquad
\gamma_j=\frac{N_{J_j}}{M_j}.
\]
Then
\[
\gamma_j(n)=\frac1{\prod_p\nu_{p,j}(n)!}
\]
on support, so \(0\le\gamma_j\le1\). An empty group has \(M_j=1\) and \(\gamma_j=\delta_1\).

Since
\[
N_J=N_{J_1}*N_{J_2}*N_{J_3},
\]
division gives
\[
\boxed{
\frac{N_J}{M}
=
\frac{M_1M_2M_3}{M}
(\gamma_1*\gamma_2*\gamma_3).
}
\]
This abstract identity is correct.

For a signed residual atom
\[
\epsilon\,\mathbf 1_{\rm sf}\frac{N_{\rm all}}{M_{\rm res}},
\]
where only residual slots are factorial-normalized, the external scalar is
\[
\epsilon\frac{M_1M_2M_3}{M_{\rm res}}.
\]
The marked convolution is not to be divided again by residual label factorials. If the marked convolution is not itself one-bounded, its fixed multiplicity scalar must be extracted externally. The source states this principle, but does not define the marked convolution precisely enough to verify it for the concrete policy.

The beta factor can be attached to one group without losing one-boundedness because the small and rough prime universes are disjoint. At each integer there is only one small/rough factorization, so the convolution coefficient is a product of the two one-bounded coefficients.

### 3.3 Independence from future residue classes

If the group partition is fixed on a whole endpoint box, then \(\gamma_j\) depends only on:

- the fixed label multiset in group \(j\);
- the prime intervals;
- the presieve and the permitted exclusion of primes dividing \(N\).

It does not depend on the future modulus \(q=q_1q_2q_3\), the residue class \(N\bmod q\), or the sign of a progression discrepancy. This is exactly what the medium proposition requires. The unresolved issue is whether the \(W\)-branch construction really is endpoint-only.

### 3.4 Squarefree removal and collision count

Let \(D_*=N^{\theta_*}<N\) and \(w=N^{\eta_0}\). If the small beta part is squarefree and all marked/residual convolution primes are at least \(w\), then every integer created only by removing the global squarefree indicator has a repeated prime \(p\ge w\).

Write \(q=p^2m\). A union bound gives
\[
\sum_{\substack{q\le D_*\\p^2\mid q\text{ for some }p\ge w}}1
\le
D_*\sum_{p\ge w}\frac1{p^2}
\ll D_*w^{-1+o(1)}.
\]
Similarly,
\[
\sum_q\frac1q
\ll
\sum_{p\ge w}\frac1{p^2}
\sum_{m\le D_*/p^2}\frac1m
\ll w^{-1+o(1)},
\]
and, using \(1/\varphi(n)\le\tau(n)/n\) and
\(\tau(p^2m)\le3\tau(m)\),
\[
\sum_q\frac1{\varphi(q)}
\ll w^{-1+o(1)}.
\]
Thus
\[
\sum_{\substack{q\le D_*\\p^2\mid q\text{ for some }p\ge w}}
\left(\frac Nq+1+\frac N{\varphi(q)}\right)
\ll (N+D_*)N^{-\eta_0+o(1)}.
\]
This verifies `coef:collision`.

The three terms have distinct roles:

- \(N/q\): generic complete-tuple count;
- \(N/\varphi(q)\): exact coprime mean;
- \(1\): per-modulus endpoint contribution.

The exact complete product equal to \(N\) is also handled separately in the prime-product proof: the Fourier mixed-moment lemma excludes the zero difference, and the proof bounds the exact difference by \(N^{\theta_*+o(1)}\). No divisor function is evaluated at zero.

---

## 4. Three-factor packing and endpoint issues

Write
\[
q_0=\log_xN,\qquad
\theta_{\rm cov}=q_0\ell_{\rm aux}+2\zeta,\qquad
D=x^{q_0\ell_{\rm aux}},
\qquad
A_m=Ux^{-\zeta}.
\]
All slot exponents in this subsection are base-\(x\) exponents.

### 4.1 Case \(C\ge1\)

Let
\[
C=\frac{D}{A_mx^{b_I}}\ge1.
\]
The selected slots form group two, so \(B_2=x^{b_I}\). The remaining capacities are \(A_m,C\).

At a later unselected slot of exponent \(t\), the selected-square condition gives
\[
2t\le q_0\ell_{\rm aux}-b_I-\sum_{\text{previous unselected}}t_i.
\]
The product of the two remaining capacities has exactly this exponent. Hence the slot cannot exceed both capacities. The greedy insertion is valid, with
\[
B_1\le A_m,\qquad B_3\le C.
\]

The three monomial calculations are correct:

\[
A_m^2B_2B_3^2
\le D^2x^{-b_I}
\le x^{1-4\zeta}
\]
using \(b_I\ge v_0=2\theta_{\rm cov}-1\);

\[
N^\vartheta A_mB_1B_2^5B_3^2
\le x^{q_0\vartheta}D^2x^{3b_I}
\le x^{2-4\zeta}
\]
using the second branch of \(u_0\) and \(\alpha_0\ge q_0\);

and
\[
A_m^{1+2\vartheta}B_1B_2^{5-2\vartheta}
 B_3^{2+2\vartheta}
\le
D^{2+2\vartheta}x^{(3-4\vartheta)b_I}
\le x^{2-(4+4\vartheta)\zeta}
\]
using the first branch of \(u_0\).

The later medium-length range gives
\[
x^\zeta\le A_m\le x^{1/3-\zeta/2},
\]
so \(A_m>1\). Since \(C\ge1\), no nontrivial endpoint below one is introduced.

### 4.2 Case \(C<1\)

Here
\[
C<1\iff \frac D{A_m}<x^{b_I}.
\]
With capacities \(A_m,D/A_m\), the full-square greedy argument is valid: if the previous endpoint product is \(P\), then the next square satisfies \(t^2\le D/P\), exactly the product of the remaining capacities. Thus one of the two capacities accepts the slot.

The source sets the third group to the unit and uses
\[
B_1\le A_m,\qquad B_2\le D/A_m,\qquad B_3=1.
\]
For the last two monomial estimates, putting
\[
b'=\log_x(D/A_m)<b_I\le u_0
\]
is sufficient. No lower bound \(b'\ge v_0\) is needed for those two estimates, because the first estimate is handled separately.

The support claim requires
\[
\frac D{A_m}>1.
\]
The source states this as “Here \(1<D/A\)” but does not display its derivation. The later medium range gives
\[
\log_xA_m\le\frac13-\frac\zeta2.
\]
Therefore a sufficient condition is
\[
q_0\ell_{\rm aux}>\frac13-\frac\zeta2.
\]
This follows from a fixed lower reserve such as \(\ell_{\rm aux}>1/2\), provided the \(q_0\)-neighborhood is genuinely two-sided.

For the first monomial, the source uses
\[
A_m^2B_2\le A_mD
\le x^{23/24-5\zeta/2}.
\]
The complete files contain enough ingredients to reconstruct this, but the combined reserve is not written explicitly. It is enough to record
\[
q_0\ell_{\rm aux}\le\frac58-2\zeta,
\]
because then
\[
A_mD
\le
x^{1/3-\zeta/2}x^{5/8-2\zeta}
=
x^{23/24-5\zeta/2}.
\]
For the three-slot \(W\)-branch, the source’s constants give
\[
\Gamma\le \max\left\{\frac{1+\rho_0}{2},\Lambda_{\rm cap}\right\}
=\frac{115}{192}<\frac58,
\]
and the chosen auxiliary level is below \(\Gamma\), up to the fixed strict reserve. For the other high-rank branches, the source states that \(\Lambda_{\rm cap}\) bounds the high-rank levels. Choosing \(\kappa,\zeta\) inside those reserves supplies the required bound.

Thus the \(C<1\) algebra is sound, but its support and \(AD\) reserves should be stated as explicit hypotheses rather than left as “Here”.

For the \(W\)-initialization one also needs
\[
x^{v_0}\ge1,\qquad
\frac{D}{A_mx^{v_0}}\ge1.
\]
The latter is implied by
\[
q_0\ell_{\rm aux}\le\frac23-\frac72\zeta
\]
because
\[
\log_x\frac{D}{A_mx^{v_0}}
=
1-q_0\ell_{\rm aux}-\log_xA_m-4\zeta.
\]

### 4.3 The \(p_3\) endpoint

The \(W\)-branch says:

> “Its new product \(B\) lies in \((x^{v_0},x^{u_0}]\), since that slot is at most the third slot and \(p_3\le x^{u_0-v_0}\).”

No \(p_3\) is defined in the complete coefficient appendix. The sieve appendix defines actual ordered prefix primes \(p_i=N^{t_i}\), while its marked-family section also refers generically to “a bound \(c\) for a third slot not yet specified.” That generic convention is not connected explicitly to the displayed \(x^{u_0-v_0}\) bound.

A valid endpoint-only formulation would introduce a whole-box upper endpoint \(\bar p_3(\mathscr B)\) and assume
\[
\bar p_3(\mathscr B)\le x^{u_0-v_0}.
\]
If later slot upper endpoints are ordered decreasing, then each eligible failing endpoint \(c\) satisfies \(c\le\bar p_3\), and adjoining it to a group-two endpoint \(x^{v_0}\) gives
\[
x^{v_0}<x^{v_0}c\le x^{u_0}.
\]

If instead \(p_3\) and the tested “slot” are actual tuple primes, the partition can vary with the tuple. For example, one atom box can contain tuples on opposite sides of the threshold \(x^{u_0-v_0}\); one tuple would place the failing slot in group two and another would not. Then there is no single fixed \(M_1,M_2,M_3\) or fixed triple \(\gamma_1,\gamma_2,\gamma_3\) for that atom. The source’s final statement that the algorithm uses only whole-atom endpoint data is therefore a necessary interpretation, not yet a proved definition.

### 4.4 The \(q_0<1\) case

The complete-scale argument gives
\[
c_0x\le N\le x^{1+\kappa}.
\]
Thus
\[
1+\frac{\log c_0}{\log x}\le q_0\le1+\kappa.
\]
If \(x=CN\) with \(C>1\), then
\[
q_0=\frac{\log N}{\log N+\log C}
=1-O\!\left(\frac1{\log N}\right)<1.
\]
The coefficient appendix only states that strict reserves persist for
\[
q_0\in[1,1+\kappa_*].
\]
That does not textually cover the allowed upper endpoint \(x=CN\).

The repair is immediate: choose \(\kappa_->0\) by the same finite compactness argument and state
\[
q_0\in[1-\kappa_-,1+\kappa_*].
\]
For fixed \(c_0\), the lower deviation is eventually inside this interval. This is a fixed-order parameter choice; no endpoint constant is being moved into an \(o(1)\).

### 4.5 Direct \(A_m\to U\) reserve arithmetic

The source says that replacing \(A_m\) by \(U\) leaves savings
\[
\zeta,\qquad2\zeta,\qquad\frac9{16}\zeta.
\]
Direct substitution \(U=A_mx^\zeta\) gives instead
\[
2\zeta,\qquad3\zeta,\qquad(3+2\vartheta)\zeta
=\frac{55}{16}\zeta.
\]
Thus the stated smaller list is not a direct consequence of `coef:three-monomials`; it would require an additional, unshown endpoint/beta reserve ledger.

This is not a numerical obstruction. The directly calculable margins are much larger than \(8\sigma\) and \(15\sigma\), with \(\sigma=\zeta/2000\). A sufficiently small beta support and endpoint enlargement can be chosen before \(N\). The missing point is only that the stated numbers are not derived where they are used.

---

## 5. Corrected exact lemma

### Lemma: exact signed disjoint-universe tensorization

Let \(\mathcal S,\mathcal M,\mathcal R\) be pairwise disjoint prime sets. Let \(H\) be a one-bounded sequence supported on \(\mathcal M\)-smooth integers, and let \(b\) be a one-bounded squarefree sequence supported on \(\mathcal S\)-smooth integers. Assume all three supports exclude primes dividing \(N\).

Let \(\{I\}\) be a finite disjoint half-open alphabet of prime intervals contained in \(\mathcal R\). For a residual slot list \(J\), let \(m_I\) be the number of slots carrying label \(I\), set
\[
M=\prod_I m_I!,
\]
and let \(N_J\) be the unrestricted convolution of the corresponding prime-indicator sequences. For a fixed partition
\[
J=J_1\sqcup J_2\sqcup J_3,
\qquad
M_j=\prod_I m_{I,j}!,
\]
define
\[
\gamma_1=\frac{H*N_{J_1}}{M_1},\qquad
\gamma_2=\frac{N_{J_2}}{M_2},\qquad
\gamma_3=\frac{N_{J_3}}{M_3}*b.
\]
Then each \(\gamma_j\) is one-bounded and supported on integers coprime to \(N\), and
\[
\boxed{
\frac{H*N_J*b}{M}
=
\frac{M_1M_2M_3}{M}
(\gamma_1*\gamma_2*\gamma_3).
}
\]
Consequently, for a signed physical atom
\[
c=\epsilon\,\mathbf 1_{\rm sf}
\frac{H*N_J*b}{M},
\]
its analytic unrestricted replacement is exactly
\[
\widetilde c
=
\epsilon\frac{M_1M_2M_3}{M}
(\gamma_1*\gamma_2*\gamma_3).
\]
An empty residual group contributes \(\delta_1\). If the marked convolution has a fixed multiplicity scalar, that scalar may be absorbed into \(\epsilon\).

**Proof.** Disjoint labels give
\[
N_{J_j}(n)=\frac{M_j}{\prod_p\nu_{p,j}(n)!},
\]
so the residual factors are one-bounded. Disjointness of \(\mathcal M\) from the residual intervals and of \(\mathcal S\) from both makes the \(H\)- and \(b\)-convolutions unique factorizations, hence one-bounded. Coprimality with \(N\) is inherited from the prime supports. The displayed identity follows from
\[
N_J=N_{J_1}*N_{J_2}*N_{J_3}
\]
and division by the factorials. ∎

This lemma closes the algebraic tensor interface. It does **not** prove that the concrete finite causal tree has an expansion into finitely many such atoms.

---

## 6. Beta support, squarefreeness, and factorwise coprimality

The complete coefficient appendix does contain an explicit valid beta/Brun model:
\[
\lambda^+(d)=\mu(d)\mathbf 1_{d\mid P(z),\,\omega(d)\le h},
\qquad
\lambda^-(d)=\mu(d)\mathbf 1_{d\mid P(z),\,\omega(d)\le h+1}.
\]
These coefficients are squarefree and bounded by one, and `coef:Brun-order` proves
\[
L_z\le r_z\le U_z.
\]
Thus it would be valid to instantiate the physical beta polynomials with
\[
P_N(w)=\prod_{\substack{p<w\\p\nmid N}}p
\]
and an even truncation order. This would provide:

- support only on primes below \(w\);
- squarefree coefficients;
- one-boundedness;
- exclusion of primes dividing \(N\);
- the required pointwise ordering.

The missing source link is that the physical construction merely says “the dimension-one small-prime beta polynomials” and never explicitly identifies \(B^\pm\) with this \(P_N(w)\) specialization.

The complete source also explicitly states in the medium-check table that the three normalized group convolutions have “the residue-coprimality support retained.” Hence factorwise coprimality is not an omitted source claim. What is missing is an explicit construction of every factor sequence with \(p\nmid N\); the corrected lemma above supplies the exact condition needed.

---

## 7. Input ledger

### Inputs taken as allowed and not rederived

- The classical beta-sieve ordering and absolute beta-density error.
- The finite raw-density/numerical inequality \(E_{\rm up}+2u<K\).
- The restricted medium convolution proposition and its spectral inputs.
- The low-rank Bombieri–Vinogradov and one-/two-long-variable estimates.
- The support-inflation ledger yielding \(\theta_*=599/1000\).

### Still required inside this bridge

1. An exact finite signed-atom expansion of the concrete physical tree.
2. A definition of the \(W\)-branch third-slot bound as a whole-box endpoint.
3. Explicit two-sided \(q_0\) reserves.
4. Explicit \(C<1\) and \(W\)-capacity inequalities.
5. Explicit specialization of \(B^\pm\) to a squarefree \(P_N(w)\)-supported pair.
6. Factorwise construction of the \(\gamma_j\) with \((q_j,N)=1\).
7. A reserve ledger explaining the weaker \(A_m\to U\) savings quoted in the source.

### Outside this local audit

- The proof of the medium proposition itself.
- The numerical supplement and all arithmetic cells.
- The full geometric-domain and prime-product argument.
- The lower and marked branches except where they clarify the tensor construction.
- The final Goldbach subtraction and any claim about \(G(a)\).

---

## 8. Self-audit

### Factorials, multiplicities, signs, and square collision

Take one interval label \(I\), two residual slots, and groups
\[
(m_{I,1},m_{I,2},m_{I,3})=(1,1,0).
\]
Then
\[
M=2!,\qquad M_1=M_2=M_3=1.
\]
The empty third group is \(\delta_1\). For distinct primes \(p,q\) in \(I\),
\[
N_J(pq)=2,
\]
because the two labeled slots can be interchanged. For a repeated prime,
\[
N_J(p^2)=\frac{2!}{2!}=1.
\]
Hence
\[
\frac{N_J}{M}(pq)=1,\qquad
\frac{N_J}{M}(p^2)=\frac12.
\]
The physical squarefree coefficient is \(1\) at \(pq\) and \(0\) at \(p^2\). With external sign \(\epsilon=-1\), the analytic coefficients become \(-1\) and \(-\tfrac12\), while the physical coefficients are \(-1\) and \(0\). This simultaneously checks:

- a repeated label;
- a repeated prime;
- an empty tensor group;
- a negative external scalar;
- a hypothetical square collision.

If both repeated-label slots were in the same group, then \(M_1=2\) and
\[
\gamma_1(p^2)=\frac{N_{J_1}(p^2)}{2}=\frac12,
\]
again confirming that label factorials and repeated-prime factorials are not interchanged.

For beta polynomials at \(n=0\), choose an even truncation \(h\) and let \(s=\omega(P_N(w))>h\). Then
\[
\sum_{j=0}^{h}(-1)^j\binom{s}{j}
=\binom{s-1}{h}\ge0,
\]
while
\[
\sum_{j=0}^{h+1}(-1)^j\binom{s}{j}
=-\binom{s-1}{h+1}\le0.
\]
Thus the explicit beta choice also has the correct ordering at zero.

### Free-index audit

- First-exit identity: \(d\in\mathcal T\), first exits \(e\), primes \(p\in\mathcal P\), input integer \(n\).
- Causal policy: slot indices \(i,j,r\), selected subset \(I\), prefix rank \(r\).
- Physical convolution: rough divisor \(d\), small divisor \(e\), final modulus \(q=de\).
- Tensor labels: label \(I\), prime \(p\) in \(\nu_p\), groups \(j=1,2,3\), convolution moduli \(q_1,q_2,q_3\).
- Collision sum: modulus \(q\), repeated prime \(p\), cofactor \(m\) in \(q=p^2m\).
- Smooth prime-product discrepancy: original primes \(p_1,\ldots,p_k\), modulus \(q\).
- Medium proposition: convolution variables \(n,m\), modulus \(h\) (called \(\ell\) in the source), tensor moduli \(q_1,q_2,q_3\).
- Auxiliary Siegel–Walfisz: progression modulus \(q\), auxiliary divisor \(k\), primitive residue \(b_0\).
- The auxiliary exponent \(\ell_{\rm aux}\) and the discrepancy modulus called \(\ell\) are distinct objects and must not be conflated.

## Final dependency table

| Named dependency | Status | Reason |
|---|---|---|
| Odd-first-exit identity and causal parity signs | **PASS** | Exact finite identity; cap-change rules preserve odd first exclusions. |
| Even/odd outer–inner coefficient rounding | **PASS** | Correct sign direction; positivity uses the actual odd-exit tree, not coefficientwise order alone. |
| Sign-dependent beta majorant | **PASS** | Correct inequality reversal for negative rough coefficients, assuming the stated beta ordering. |
| Same physical coefficient in majorant and density | **PASS** | Unique small/rough convolution and absolute beta/box errors apply to the same \(\rho_N^{\rm up}\). |
| Concrete finite tree \(\to\) signed slot atoms | **FAIL** | No exact expansion or derivation is supplied; the finite-realization proposition assumes factorization conditions. |
| Repeated-label/repeated-prime tensor identity | **PASS** | Exact once labels are disjoint and residual factorial conventions are fixed. |
| Marked multiplicity normalization | **CONDITIONAL** | Formula is plausible and exact under a residual-slot convention, but the concrete marked convolution is not defined enough to verify one-boundedness. |
| Same physical coefficient in distribution | **CONDITIONAL** | No replacement weight is used, but closure requires the missing atom expansion, endpoint packing, and factor supports. |
| \(W\)-branch endpoint \(p_3\) | **CONDITIONAL** | Must mean a uniform whole-box endpoint; tuple-dependent use would invalidate a single fixed partition. |
| \(C\ge1\) packing and monomials | **PASS** | Greedy argument and all three displayed exponent calculations are correct. |
| \(C<1\) support and \(AD\) reserve | **CONDITIONAL** | Algebra is correct; \(D/A>1\) and the combined \(AD\) reserve need explicit fixed inequalities and a two-sided \(q_0\) reserve. |
| \(q_0<1\) | **CONDITIONAL** | The source proves only a one-sided neighborhood; strict compactness gives an immediate two-sided repair. |
| Beta support, squarefreeness, one-boundedness | **CONDITIONAL** | A valid explicit Brun specialization exists in the complete file, but is not explicitly identified with the physical \(B^\pm\). |
| Per-factor \((q_j,N)=1\) | **CONDITIONAL** | Explicitly asserted in the medium-check table, but not constructed factor by factor. |
| Square-collision and exact-product-\(N\) accounting | **PASS** | The collision sum is correct, and exact product \(N\) is separately bounded without \(\tau(0)\). |
| Quoted \(A\to U\) saving list | **CONDITIONAL** | Direct substitution gives \(2\zeta,3\zeta,55\zeta/16\); the weaker quoted list needs an unshown reserve ledger, though no numerical obstruction results. |
