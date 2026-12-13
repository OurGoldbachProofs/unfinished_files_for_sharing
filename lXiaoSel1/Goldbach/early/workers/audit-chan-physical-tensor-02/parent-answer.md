## Scope and notation

I use only the supplied mathematical text. I do not recompute the 22 arithmetic cells, \(K\), or the medium-convolution proposition.

The excerpts overload several symbols, so I normalize them locally:

- \(L_{\rm aux}\): the auxiliary covering exponent called \(\ell\) in the sieve appendix;
- \(h\): the modulus called \(\ell\) in \(\Delta_\ell\);
- \(\mathcal A(t)=(1+t)/2\) and \(\mathcal W(z)=\Lambda_{\rm cap}-3z/8\): the functions called \(A,W\) in the three-slot cap discussion;
- \(A_m=Ux^{-\zeta}\): the packing capacity called \(A\) in the three-factor section;
- \(c_N(d)\): a raw tree coefficient, to avoid confusing it with the physical level \(\lambda\).

The symbols \(\mathcal A,\mathcal W\) in the cap construction are unrelated to \(A_m\) and to the smooth weights \(W_N\).

# 1. First odd exits, the physical coefficient, and density

## 1.1 Finite even/odd endpoint choices

Let \(\mathcal T\) be a finite prefix-closed squarefree tree over an ordered finite prime set \(\mathcal P\), and put
\[
c(d)=\mu(d)\mathbf 1_{d\in\mathcal T}.
\]
The finite-realization construction has to produce such a tree whose first excluded prefixes all have odd rank.

The logically necessary endpoint directions are:

- At an even rank, \(\mu(d)=+1\). To obtain the quoted coefficientwise comparison
  \[
  c_{\rm fin}(d)\ge c_{\rm ideal}(d),
  \]
  the finite tree should retain at least every even prefix retained by the ideal policy. Thus the even-rank test uses the retaining or “outer” endpoint envelope.
- At an odd rank, \(\mu(d)=-1\). To have \(c_{\rm fin}(d)\ge c_{\rm ideal}(d)\), the finite tree should retain no odd prefix that the ideal tree excludes. Thus the odd-rank test uses the more restrictive or “inner” endpoint envelope.
- A cap change at an even prefix occurs only after that prefix has been admitted, so it creates no even-rank exclusion.
- At an odd prefix, the cap may be chosen before its own odd cube test, but only from the prefix and previously fixed policy, never from a later prime.
- Half-open refinement boxes give a unique box assignment. Equality/inherit regions must be retained rather than discarded as walls. Proper walls may be trimmed only after their mass has been fixed small.

The excerpt does not define the precise “outer” and “inner” envelopes. Their existence and the coefficientwise inequality are therefore finite-realization inputs, not consequences of an algebraic identity.

More importantly, coefficientwise \(c_{\rm fin}\ge c_{\rm ideal}\) does **not** by itself imply a divisor-sum majorant. Positivity requires the additional fact that \(c_{\rm fin}\) is itself the Möbius coefficient of a prefix-closed tree with only odd first exits.

For an odd-rank ordinary upper test, the physical condition is
\[
S_{j-1}+3t_j<\lambda.
\]
It implies its own square because \(t_j>0\), and the next even square follows from decreasing slot exponents:
\[
S_j+2t_{j+1}
 =S_{j-1}+t_j+2t_{j+1}
 \le S_{j-1}+3t_j<\lambda.
\]
Thus the parity of first exits persists through descendants.

The parity hypothesis is essential. For example, over \(\mathcal P=\{2,3\}\), take
\[
\mathcal T=\{1,2,3\}
\]
and exclude \(6\). The first exit \(6\) has even rank, and
\[
\sum_{\substack{d\mid6\\d\in\mathcal T}}\mu(d)
=1-1-1=-1<0.
\]
So the first-exit lemma cannot be replaced by a generic coefficientwise approximation argument.

## 1.2 First-exit identity and pointwise comparison

For multiplicative \(\xi\), \(0\le \xi(p)\le1\), the first-exit identity is
\[
\sum_{d\in\mathcal T}\mu(d)\xi(d)
=
\prod_{p\in\mathcal P}(1-\xi(p))
+
\sum_{e\text{ first exit}}
 \xi(e)\prod_{\substack{p\in\mathcal P\\p<p_{\rm last}(e)}}(1-\xi(p)).
\]

The proof is exact: every excluded continuation has a unique first excluded prefix. Its complete continuation contributes
\[
\mu(e)\xi(e)\prod_{p<p_{\rm last}(e)}(1-\xi(p)).
\]
Since a first exit has odd rank, \(\mu(e)=-1\), and subtracting the excluded continuation gives the displayed positive term.

Taking
\[
\xi(p)=\mathbf 1_{p\mid n}
\]
gives
\[
\sum_{\substack{d\mid n\\d\in\mathcal T}}\mu(d)
\ge
\prod_{p\in\mathcal P}(1-\mathbf 1_{p\mid n})
=
\mathbf 1_{(n,\prod_{p\in\mathcal P}p)=1}.
\]
The argument is unchanged for negative \(n\). At \(n=0\), every positive integer divides \(0\), but the tree and all attached beta polynomials have finite support, so the same finite identity remains meaningful.

For the stated rough threshold, the residual prime set must be chosen so that its complete Euler product is the indicator for the remaining rough primes. With
\[
w=N^{\eta_0},\qquad
P_N(y)=\prod_{\substack{p<y\\p\nmid N}}p,
\]
the natural endpoint convention is:

- small-prime beta part: \(p<w\), \(p\nmid N\);
- rough tree part: \(p\ge w\), with the sieve threshold ending at \(p<N^{\rho_0}\), \(p\nmid N\).

Thus the two indicators multiply to
\[
\mathbf 1_{(n,P_N(w))=1}
\mathbf 1_{(n,\prod_{w\le p<N^{\rho_0},\,p\nmid N}p)=1}
=
\mathbf 1_{(n,P_N(N^{\rho_0}))=1}.
\]
The strict \(p<w\) convention in \(P_N(w)\) and the “primes at least \(w\)” convention in the rough part are disjoint. If the source uses a different residual prime universe, the equality of the two resulting indicators must be checked explicitly.

## 1.3 Sign-dependent small-prime attachment

Write the two finite beta polynomials as
\[
B_N^\pm(n)=\sum_{e\mid n}b_N^\pm(e),
\]
with small-prime support and
\[
B_N^-(n)\le I_w(n)\le B_N^+(n),
\qquad
I_w(n)=\mathbf 1_{(n,P_N(w))=1}.
\]
Let \(a_N(d)\) be the finite rough-tree coefficient. The physical coefficient is obtained by the unique small/rough factorization:
\[
\rho_N^{\rm up}(q)
=
\sum_{\substack{de=q\\d\ {\rm rough},\,e\ {\rm small}}}
a_N(d)\,
b_N^{\operatorname{sgn}a_N(d)}(e),
\]
with zero coefficients ignored.

Because the prime universes are disjoint, the decomposition \(q=de\) is unique. Hence squarefreeness and boundedness reduce to the corresponding properties of the rough coefficient and the selected beta coefficient.

For every integer \(n\),
\[
\begin{aligned}
R_N(n)
&=\sum_{q\mid n}\rho_N^{\rm up}(q)\\
&=\sum_{\substack{d\mid n\\d\ {\rm rough}}}
 a_N(d)\,
 B_N^{\operatorname{sgn}a_N(d)}(n).
\end{aligned}
\]
If \(a_N(d)>0\), then
\[
a_N(d)B_N^+(n)\ge a_N(d)I_w(n).
\]
If \(a_N(d)<0\), multiplying \(B_N^-\le I_w\) by the negative number reverses the inequality:
\[
a_N(d)B_N^-(n)\ge a_N(d)I_w(n).
\]
Therefore
\[
R_N(n)
\ge
I_w(n)\sum_{d\mid n}a_N(d).
\]
The odd-first-exit property of the finite rough tree gives
\[
\sum_{d\mid n}a_N(d)
\ge
\mathbf 1_{\text{no rough sieve prime divides }n},
\]
and consequently
\[
R_N(n)\ge
\mathbf 1_{(n,P_N(N^{\rho_0}))=1}\ge0.
\]

This proves the intended pointwise bridge, but it depends on the following finite-realization facts, not merely on an algebraic identity:

1. \(a_N\) is exactly the Möbius coefficient of a finite prefix-closed rough tree;
2. all its first exits are odd;
3. the beta polynomials have the stated ordering, small-prime support, squarefree support, and one-bounded coefficients;
4. the beta ordering is also valid at \(n=0\), if \(R_N(0)\) is included;
5. all prime supports omit primes dividing \(N\).

The signs of individual \(\rho_N^{\rm up}(q)\) are unrestricted, as required.

## 1.4 Presieve projection for the density

Let \(g_N\) be multiplicative with \(0\le g_N(p)\le1\), and define
\[
V_N(w)=
\prod_{\substack{p<w\\p\nmid N}}(1-g_N(p)).
\]
For the density application one takes, up to the source’s normalization,
\[
g_N(d)=\frac1{\varphi(d)}.
\]

Assume the full finite tree is the ordered union of the small and rough prime parts. Splitting the first-exit identity according to whether the last prime of a first exit is below or at least \(w\) gives
\[
\begin{aligned}
\sum_{d\text{ full}}c_N(d)g_N(d)
&=
V_N(w)\sum_{d\text{ rough}}c_N(d)g_N(d)\\
&\quad+
\sum_{\substack{e\text{ first exit}\\p_{\rm last}(e)<w}}
g_N(e)
\prod_{p<p_{\rm last}(e)}(1-g_N(p)).
\end{aligned}
\]
Every first exit has odd rank, so every term in the second line is nonnegative. Hence
\[
V_N(w)\sum_{d\text{ rough}}c_N(d)g_N(d)
\le
\sum_{d\text{ full}}c_N(d)g_N(d).
\]
This is the source’s upper projection.

The proof uses the ordering convention in the first-exit lemma: when \(p_{\rm last}(e)\ge w\), every prime below \(w\) occurs in the preceding Euler product and factors out as \(V_N(w)\). It also uses the fact that restriction to the rough primes gives the corresponding rough first-exit tree. Neither fact is automatic for an arbitrary finite approximation.

For the physical coefficient, let
\[
L_N^\pm=\sum_{e\text{ small}}\frac{b_N^\pm(e)}{\varphi(e)}.
\]
Since small and rough prime factors are coprime,
\[
\sum_q\frac{\rho_N^{\rm up}(q)}{\varphi(q)}
=
\sum_{d\text{ rough}}
\frac{a_N(d)}{\varphi(d)}
L_N^{\operatorname{sgn}a_N(d)}.
\]
Thus
\[
\sum_q\frac{\rho_N^{\rm up}(q)}{\varphi(q)}
-
V_N(w)\sum_{d\text{ rough}}\frac{a_N(d)}{\varphi(d)}
=
\sum_{d\text{ rough}}
\frac{a_N(d)}{\varphi(d)}
\left(L_N^{\operatorname{sgn}a_N(d)}-V_N(w)\right).
\]
This is bounded in the required upper direction by
\[
\max_\pm |L_N^\pm-V_N(w)|
\sum_{d\text{ rough}}\frac{|a_N(d)|}{\varphi(d)}.
\]
The absolute beta-error estimate is important. Pointwise ordering \(B_N^-\le I_w\le B_N^+\) does not, by itself, supply an upper density estimate.

Combining:

1. this absolute beta error;
2. the finite-box error between the ideal and finite raw coefficients;
3. the upper projection;
4. the allowed raw-density input \(E_{\rm up}+2u<K\),

gives
\[
\sum_q\frac{\rho_N^{\rm up}(q)}{\varphi(q)}
\le
(K+o(1))\frac{C_N}{\log N}.
\]
The quoted choice order—first \(\eta,\eta_0\), then the mesh \(\tau\), all before \(N\)—is necessary. The errors
\[
O\!\left(e^{-c/\eta}\eta_0^{-2}
+C_{\rm policy}\tau\eta_0^{-5}\right)
\]
are fixed-policy errors, not constants to be silently moved into the \(o(1)\) after \(N\) has begun to vary.

## 1.5 Physical \(\lambda\) versus auxiliary \(L_{\rm aux}\)

The two exponents have genuinely different roles.

### Physical level \(\lambda\)

The physical cap \(\lambda\) controls:

- the actual retained upper tree;
- odd cube tests and therefore first exits;
- the physical coefficient and its density;
- residual levels and physical support.

At the three-slot alternative, with
\[
\mathcal A(t)=\frac{1+t}{2},
\qquad
\mathcal W(z)=\Lambda_{\rm cap}-\frac38z,
\]
and on a coarse box \(\mathscr B\),
\[
\Gamma_{\mathscr B}
=\inf_{\mathscr B}\max(\mathcal A,\mathcal W),
\qquad
\lambda_{\mathscr B}=\Gamma_{\mathscr B}-2e.
\]
The source assumes \(\chi<e/10\) and
\[
0\le L_{\rm end}-\lambda_{\mathscr B}\le4e+6\chi.
\]

### Auxiliary level \(L_{\rm aux}\)

The auxiliary covering level is used only to prove the square conditions needed for factorization:
\[
S_{j-1}+2t_j\le L_{\rm aux},
\]
together with the selected-square inequalities. It may be slightly larger than the physical cap, but it does not admit additional physical tree nodes and does not replace \(\lambda\) in density or residual estimates.

The supplied choice is:

- If
  \[
  \inf_{\mathscr B}\mathcal A\ge\lambda_{\mathscr B}+\frac e2,
  \]
  take
  \[
  L_{\rm aux}=\lambda_{\mathscr B}+\frac e4.
  \]
- Otherwise
  \[
  \sup_{\mathscr B}\mathcal A
  <\lambda_{\mathscr B}+\frac{11e}{20}.
  \]
  Since \(\Gamma_{\mathscr B}=\lambda_{\mathscr B}+2e\), \(\mathcal A<\Gamma_{\mathscr B}\) throughout the box, so \(\mathcal W\ge\Gamma_{\mathscr B}\) there. Take
  \[
  L_{\rm aux}=\lambda_{\mathscr B}+e
  =\Gamma_{\mathscr B}-e.
  \]
  This is at least \(e\) below \(\mathcal W\), with the stated lower reserve.

The later packing parameter is
\[
\theta_{\rm cov}=q_0L_{\rm aux}+2\zeta,
\qquad
D=x^{\theta_{\rm cov}-2\zeta}
=x^{q_0L_{\rm aux}}
=N^{L_{\rm aux}}.
\]
Thus \(D\) is an auxiliary packing capacity, not a replacement of the physical cap.

# 2. Tensor identity, factorials, signs, and squarefreeness

## 2.1 Repeated labels versus repeated primes

Refine all interval labels to a common disjoint half-open alphabet. Suppose the slot list has \(m_I\) slots carrying label \(I\), and set
\[
M=\prod_I m_I!.
\]

Let \(N_J(n)\) be the unrestricted prime convolution of the slot list. If the integer \(n\) has \(\nu_p(n)\) slots assigned to the same prime \(p\), then:

- the \(m_I!\) factors count permutations of slots carrying the same interval label;
- the factors \(\nu_p(n)!\) count permutations of slots that choose the same prime.

Because the interval labels are disjoint, a prime can occur only among slots having one label, so no cross-label ambiguity occurs. Therefore
\[
N_J(n)=\frac{M}{\prod_p\nu_p(n)!}
\]
on its support.

For squarefree \(n\), every \(\nu_p(n)\) is \(0\) or \(1\), so
\[
N_J(n)=M.
\]
Consequently the sorted squarefree coefficient is
\[
\frac{\mathbf 1_{\rm sf}N_J}{M}.
\]
This is the correct normalization. One must not divide by the prime factorials again after imposing squarefreeness: they are already encoded in \(N_J/M\).

## 2.2 Three fixed group coefficients

For a fixed partition of the slots into groups \(j=1,2,3\), let \(m_{I,j}\) be the number of label-\(I\) slots in group \(j\), and put
\[
M_j=\prod_I m_{I,j}!,
\qquad
\gamma_j=\frac{N_{J_j}}{M_j}.
\]
Then
\[
N_{J_j}(n)=\frac{M_j}{\prod_p\nu_{p,j}(n)!},
\]
so
\[
\gamma_j(n)=\frac1{\prod_p\nu_{p,j}(n)!}
\]
on support. Hence
\[
0\le\gamma_j(n)\le1.
\]

An empty group has no slots, so its convolution is the Dirichlet unit mass
\[
\gamma_j=\delta_1,
\]
and its label factorial is the empty product \(1\).

Since Dirichlet convolution over the three slot groups counts exactly the same ordered slot assignments as the original list,
\[
N_J=N_{J_1}*N_{J_2}*N_{J_3}.
\]
Dividing by the respective factorials gives the exact identity
\[
\boxed{
\frac{N_J}{M}
=
\frac{M_1M_2M_3}{M}
(\gamma_1*\gamma_2*\gamma_3).
}
\]
Thus the tensor identity itself is algebraically correct.

## 2.3 Marked multiplicities and the one signed scalar

A marked convolution already contains its marked multiplicities. It must not be renormalized a second time as though all marked slots were ordinary residual slots.

With the source’s convention, a signed atom has the form
\[
\epsilon\,
\mathbf 1_{\rm sf}\frac{N_{\rm all}}{M_{\rm res}}.
\]
Regrouping only the ordered residual slots gives the external scalar
\[
c_{\rm atom}
=
\epsilon\frac{M_1M_2M_3}{M_{\rm res}}.
\]
It is one scalar per atom:

- its sign is the atom’s sign;
- the gamma factors need not carry that sign;
- the marked convolution remains in the group factor in which the source places it;
- the scalar is fixed before the progression moduli are summed;
- it need not be bounded by one under the marked/residual normalization.

If there were no marked multiplicities and \(M_{\rm res}=M\), then \(M_1M_2M_3/M\) would be a reciprocal multinomial. The marked normalization is why the source’s more general warning is appropriate.

When the small-prime beta sequence is attached to group three, disjointness of the small and rough prime universes makes the small/rough factorization unique. If \(|b_N^\pm(e)|\le1\), then the attached factor remains one-bounded. This would fail if two different factors both had unrestricted small-prime support, because their convolution could have several divisor decompositions.

## 2.4 Removing squarefreeness only on the analytic side

The physical atom contains \(\mathbf 1_{\rm sf}\). The tensor expansion is applied to the unrestricted convolution, so the analytic expansion can contain squareful moduli. The difference is supported on integers having a repeated rough prime.

Let
\[
D_*=N^{\theta_*},
\qquad
\theta_*=\frac{599}{1000},
\qquad
w=N^{\eta_0},
\]
and define
\[
\mathcal B
=
\left\{
q\le D_*:
\exists p\ge w,\ p^2\mid q
\right\}.
\]
For every \(p\ge w\) with \(p^2\le D_*\), write
\[
q=p^2m,\qquad m\le \frac{D_*}{p^2}.
\]

Using
\[
\frac1{\varphi(n)}\le\frac{\tau(n)}n
\]
and \(\tau(p^2m)\le3\tau(m)\), one obtains
\[
\sum_{q\in\mathcal B}1
\le
\sum_{p\ge w}\frac{D_*}{p^2}
\ll D_*w^{-1+o(1)},
\]
\[
\sum_{q\in\mathcal B}\frac1q
\le
\sum_{p\ge w}\frac1{p^2}
\sum_{m\le D_*/p^2}\frac1m
\ll w^{-1+o(1)},
\]
and
\[
\sum_{q\in\mathcal B}\frac1{\varphi(q)}
\ll
\sum_{p\ge w}\frac1{p^2}
\sum_{m\le D_*/p^2}\frac{\tau(m)}m
\ll w^{-1+o(1)}.
\]
Therefore
\[
\sum_{q\in\mathcal B}
\left(\frac Nq+1+\frac N{\varphi(q)}\right)
\ll
(N+D_*)N^{-\eta_0+o(1)}.
\]

The three terms have distinct roles:

- \(N/q\): the generic count of complete tuples in a residue class;
- \(N/\varphi(q)\): the main-term normalization;
- \(1\): the endpoint count, including a possible exact complete product equal to \(N\).

For an exact product \(p_1\cdots p_k=N\), there is no need to estimate it by \(N/q\); after the tuple factorial normalization it contributes only the bounded endpoint term represented by \(1\). It is included in the sum over the bad moduli. No divisor function is evaluated at zero.

Since \(D_*<N\),
\[
(N+D_*)N^{-\eta_0+o(1)}
\ll N^{1-\eta_0+o(1)}
=O_A\!\left(N(\log N)^{-A}\right)
\]
for every fixed \(A>0\).

This estimate requires that all square collisions below \(w\) have already been excluded. In particular, the beta coefficients must be squarefree, and every marked convolution that can repeat a prime must use primes at least \(w\). The source’s choice of \(w\) below every marked-prime exponent is exactly the relevant hypothesis.

## 2.5 Dependence of the \(\gamma_j\)

The endpoint packing in the quoted proof is intended to choose the three slot groups before any individual tuple or progression modulus is considered. Under that reading:

- \(\gamma_j\) depends on the fixed label multiset in group \(j\);
- it may depend on \(N\) through exponent intervals, the presieve, and the allowed exclusion of primes dividing \(N\);
- it does not depend on the future modulus \(q=q_1q_2q_3\);
- it does not depend on the residue class being tested;
- it does not depend on the sign of a progression discrepancy;
- any beta choice is made per fixed signed atom, or after a finite positive/negative decomposition, not per future \(q\).

The support condition
\[
(q_j,N)=1
\]
must be built into every factor. It does not follow merely from the fact that the final summed coefficient has support coprime to \(N\): cancellation among several atoms could otherwise conceal a factor containing a prime divisor of \(N\).

There is one concrete ambiguity in the quoted \(W\)-alternative proof. It says that a failing slot may be adjoined to group two because
\[
p_3\le x^{u_0-v_0}.
\]
The symbol \(p_3\) is not defined in the supplied subsection.

- If \(p_3\) is a fixed box endpoint or endpoint cap, the argument can be endpoint-only.
- If \(p_3\) is the actual third prime of an arithmetic tuple, then the group assignment depends on the tuple. In that case there is no single fixed partition, no fixed \(M_1,M_2,M_3\), and no single triple \(\gamma_1,\gamma_2,\gamma_3\) representing the whole atom. The claim that the algorithm “never uses the individual arithmetic tuple” would then be false.

A legitimate repair would be to replace \(p_3\) by a uniform endpoint bound for the entire refined box, or to split the atom into finitely many endpoint subatoms before fixing the partition. The supplied text does not show which interpretation is intended.

# 3. Three-factor packing and the four medium tests

Let
\[
q_0=\log_xN,\qquad
\theta_{\rm cov}=q_0L_{\rm aux}+2\zeta,
\qquad
D=x^{\theta_{\rm cov}-2\zeta}=N^{L_{\rm aux}},
\qquad
A_m=Ux^{-\zeta}.
\]
Slot exponents in this subsection are measured to base \(x\), so a previous base-\(N\) exponent is multiplied by \(q_0\). The square conditions are therefore bounded by \(q_0L_{\rm aux}\).

Set
\[
b=b_I,
\qquad
C=\frac{D}{A_mx^b}.
\]

## 3.1 Case \(C\ge1\)

The selected slots go in group two, so
\[
B_2=x^b.
\]
The remaining capacities are \(A_m\) and \(C\), and the remaining slots are inserted greedily. If the remaining capacities have logs \(a_{\rm rem},c_{\rm rem}\), then the selected-square condition gives
\[
2t\le a_{\rm rem}+c_{\rm rem}.
\]
If the slot fitted neither capacity, one would have
\[
t>a_{\rm rem},\qquad t>c_{\rm rem},
\]
hence \(2t>a_{\rm rem}+c_{\rm rem}\), a contradiction. Thus
\[
B_1\le A_m,\qquad B_3\le C.
\]

The three displayed monomial bounds follow as follows.

### First monomial
\[
A_m^2B_2B_3^2
\le
A_m^2x^bC^2
=
D^2x^{-b}.
\]
Since
\[
b\ge v_0=2\theta_{\rm cov}-1,
\]
and \(D=x^{\theta_{\rm cov}-2\zeta}\),
\[
D^2x^{-b}
\le
x^{2\theta_{\rm cov}-4\zeta-(2\theta_{\rm cov}-1)}
=
x^{1-4\zeta}.
\]

### Second monomial
Using \(B_1\le A_m\) and \(B_3\le C\),
\[
\begin{aligned}
N^\vartheta A_mB_1B_2^5B_3^2
&\le
x^{q_0\vartheta}A_m^2x^{5b}C^2\\
&=
x^{q_0\vartheta}D^2x^{3b}.
\end{aligned}
\]
Since \(\alpha_0\ge q_0\) and
\[
b\le
\frac{2-2\theta_{\rm cov}-\alpha_0\vartheta}{3},
\]
this is at most
\[
x^{2-4\zeta}.
\]

### Third monomial
\[
\begin{aligned}
A_m^{1+2\vartheta}
B_1B_2^{5-2\vartheta}B_3^{2+2\vartheta}
&\le
A_m^{2+2\vartheta}
x^{(5-2\vartheta)b}
C^{2+2\vartheta}\\
&=
D^{2+2\vartheta}
x^{(3-4\vartheta)b}.
\end{aligned}
\]
The first branch of the definition of \(u_0\) gives
\[
(3-4\vartheta)b
\le
2-(2+2\vartheta)\theta_{\rm cov},
\]
and hence
\[
A_m^{1+2\vartheta}
B_1B_2^{5-2\vartheta}B_3^{2+2\vartheta}
\le
x^{2-(4+4\vartheta)\zeta}.
\]

Thus the \(C\ge1\) algebra is correct.

## 3.2 Case \(C<1\)

Here
\[
C<1
\iff
\frac D{A_m}<x^b.
\]
The source inserts all slots into capacities
\[
A_m,\qquad \frac D{A_m},
\]
using the full-square greedy argument, and assumes
\[
1<\frac D{A_m}<x^b.
\]
Set
\[
b'=\log_x\frac D{A_m}.
\]
Then \(0<b'<b\), and one may take
\[
B_1\le A_m,\qquad B_2\le x^{b'},\qquad B_3=1.
\]
For the last two monomial estimates, this is the boundary case \(C'=1\), because
\[
\frac D{A_mx^{b'}}=1.
\]
Since \(b'\le b\le u_0\), the same second and third calculations apply with \(b'\) in place of \(b\).

The first bound becomes
\[
A_m^2B_2\le A_mD.
\]
The source asserts the additional endpoint input
\[
A_mD\le x^{23/24-5\zeta/2},
\]
which gives the stronger first estimate. This bound is not derived in the supplied text. It is therefore an additional whole-atom/medium-length hypothesis, not a consequence of \(C<1\) alone.

The condition \(D/A_m>1\) is also essential. If it failed, the proposed second capacity would be below one, contrary to the requirement that no nontrivial group endpoint be below one.

## 3.3 The \(W\)-alternative

Initialize capacities
\[
A_m,\qquad x^{v_0},\qquad
\frac D{A_mx^{v_0}}.
\]
Their product is \(D\). The product of the two residual capacities after putting one of the first two slots in group two is
\[
A_m\frac D{A_mx^{v_0}}
=
\frac D{x^{v_0}}
=
x^{\theta_{\rm cov}-2\zeta-v_0}
=
x^{1-\theta_{\rm cov}-2\zeta},
\]
using \(v_0=2\theta_{\rm cov}-1\). The full-square condition therefore guarantees that the other initial slot fits one of the two residual capacities.

If no later slot fails all capacities, the original capacities give the three-factor partition directly.

If a slot of endpoint \(c\) fails the first remaining capacity, while the current group-two product is \(B\), the full-square condition gives
\[
c^2\le \frac DB.
\]
Failure of the first capacity means \(c>A_m\), hence
\[
A_mBc<D.
\]
Thus after adjoining \(c\) to group two, the residual capacities
\[
A_m,\qquad \frac D{A_mBc}
\]
are both at least one. This part of the greedy argument is sound.

To keep the new group-two product inside the admissible interval, one needs
\[
x^{v_0}<Bc\le x^{u_0}.
\]
This is where the quoted \(p_3\) bound is invoked. The packing is verified only if that bound is a uniform endpoint datum for the whole atom. If it is tuple-dependent, the \(W\)-alternative does not supply one fixed tensor factorization.

## 3.4 The actual four medium tests

The medium proposition requires
\[
Q_1<Ux^{-\sigma},
\]
\[
U^2Q_2Q_3^2<x^{1-8\sigma},
\]
\[
N^\vartheta UQ_1Q_2^5Q_3^2<x^{2-15\sigma},
\]
and
\[
U^{1+2\vartheta}
Q_1Q_2^{5-2\vartheta}Q_3^{2+2\vartheta}
<x^{2-15\sigma}.
\]

With
\[
A_m=Ux^{-\zeta},
\qquad
\sigma=\frac{\zeta}{2000},
\]
the first endpoint bound gives
\[
Q_1\ll A_m=Ux^{-\zeta},
\]
so fixed dyadic comparability constants are absorbed by
\[
\zeta-\sigma>0.
\]
One must also ensure \(Ux^{-\sigma}>1\) when the group is empty and \(Q_1=1\).

For the other three bounds, direct substitution in the displayed inequalities gives, before beta attachment,
\[
U^2B_2B_3^2
\le x^{1-2\zeta},
\]
\[
N^\vartheta UB_1B_2^5B_3^2
\le x^{2-3\zeta},
\]
and
\[
U^{1+2\vartheta}
B_1B_2^{5-2\vartheta}B_3^{2+2\vartheta}
\le
x^{2-(3+2\vartheta)\zeta}.
\]
Here \(B_1\le A_m\) is retained in the second and third estimates.

If the small-prime beta factor has base-\(x\) support exponent \(L_\beta\) and is attached only to group three, it multiplies the three bounds by approximately
\[
x^{2L_\beta},\qquad
x^{2L_\beta},\qquad
x^{(2+2\vartheta)L_\beta}.
\]
Thus it is enough to choose \(L_\beta\) so that
\[
2\zeta-2L_\beta>8\sigma,
\]
\[
3\zeta-2L_\beta>15\sigma,
\]
and
\[
(3+2\vartheta)\zeta-(2+2\vartheta)L_\beta>15\sigma,
\]
with an additional fixed reserve for dyadic endpoint constants.

For \(C<1\), the source’s stronger \(A_mD\) input gives
\[
U^2B_2
=
x^{2\zeta}A_m^2B_2
\le
x^{23/24-\zeta/2}
\]
before beta attachment, so the first medium test has a large fixed power reserve.

There is a bookkeeping discrepancy in the supplied prose: it says that replacing \(A_m\) by \(U\) leaves savings
\[
\zeta,\quad 2\zeta,\quad \frac{9\zeta}{16}.
\]
Directly from the displayed equations, the remaining exponents are
\[
2\zeta,\qquad 3\zeta,\qquad (3+2\vartheta)\zeta
=\frac{55}{16}\zeta,
\]
before any omitted beta or endpoint reserves. Thus the quoted saving list is not a direct consequence of the displayed formulas. It may incorporate an omitted reserve calculation, but that calculation is not present here. The direct margins are nevertheless much larger than the required \(8\sigma\) and \(15\sigma\), so this discrepancy is not a numerical obstruction by itself.

Fixed endpoint multiples must be handled in the fixed-order ledger: a factor \(2^{O(1)}\) changes a power exponent by \(O(1/\log x)\). Choose all fixed positive reserves first, then choose a fixed \(N_0\) after which those endpoint factors are absorbed. They should not be treated as arbitrary \(o(1)\) terms before the parameter order is fixed.

## 3.5 \(x\) differing from \(N\) by a fixed factor

If \(x=cN\) with \(c\) in a fixed compact subset of \((0,\infty)\), then
\[
q_0=\log_xN
=
\frac{\log N}{\log N+\log c}
=
1+O\!\left(\frac1{\log N}\right).
\]
For \(c>1\), \(q_0<1\); for \(c<1\), \(q_0>1\).

All displayed packing expressions are continuous in \(q_0\):
\[
\theta_{\rm cov}=q_0L_{\rm aux}+2\zeta,
\]
\[
v_0=2\theta_{\rm cov}-1,
\]
and both branches of \(u_0\) are continuous. Therefore, if every relevant inequality has a genuinely strict fixed reserve at \(q_0=1\), there is a two-sided interval
\[
1-\kappa_-<q_0<1+\kappa_+
\]
on which all inequalities persist. A fixed-factor deviation \(O(1/\log N)\) eventually lies in that interval.

The quoted proof, however, only states preservation for
\[
q_0\in[1,1+\kappa_*].
\]
That is one-sided and does not textually cover \(x>N\). The precise missing edge is:

> The strict-reserve continuity argument must be stated on a two-sided neighborhood of \(q_0=1\), including the admissible lower range coming from \(c_0x\le N\).

This is repairable if the inequalities really are strict at \(q_0=1\). If one of the relevant inequalities is only non-strict there, the proof does not cover the \(q_0<1\) side.

# 4. Same-coefficient closure and verdict

The correct analytic closure has the form
\[
\rho_N^{\rm up}
=
\sum_{\alpha}
c_\alpha
\bigl(\gamma_{\alpha,1}*
      \gamma_{\alpha,2}*
      \gamma_{\alpha,3}\bigr)
+
E_N^{\rm sf},
\]
where:

- the sum over atoms is fixed before \(N\);
- \(c_\alpha\) is the one signed external scalar;
- the chosen beta factor is included in one of the gamma factors;
- \(E_N^{\rm sf}\) is supported only on the square-collision set;
- dyadic restrictions are exact decompositions, not changes of coefficient.

Then
\[
\sum_q\rho_N^{\rm up}(q)\Delta(q)
=
\sum_\alpha c_\alpha
\sum_{q_1,q_2,q_3}
\gamma_{\alpha,1}(q_1)
\gamma_{\alpha,2}(q_2)
\gamma_{\alpha,3}(q_3)
\Delta(q_1q_2q_3)
+
\sum_qE_N^{\rm sf}(q)\Delta(q).
\]
The first term is handled by the supplied medium proposition. The second is bounded by the collision estimate. This is a legal use of the same integer coefficient: it is not a replacement by a different distribution-friendly sieve weight.

If dyadic subdivision produces \(O(\log N)\) pieces per group, the \(O((\log N)^3)\) resulting pieces are harmless by applying the medium estimate with a larger logarithmic exponent. This should be stated in the application, but it does not change the coefficient.

## Overall status: **CONDITIONAL**

### Algebraically verified

- The first-exit identity is correct under the odd-first-exit hypothesis.
- The sign-dependent beta attachment gives the pointwise majorant, assuming the beta ordering and finite rough-tree properties.
- The upper projection is correct under the ordered small/rough tree and multiplicative \(g_N\).
- The repeated-label/repeated-prime factorial formula is correct.
- The three-group tensor identity is exact.
- The \(C\ge1\) monomial calculations are correct.
- The squarefree collision estimate is correct under the stated support and beta-squarefreeness assumptions.

### Conditional or incomplete in the supplied bridge

1. The excerpts do not formally show that the actual finite physical coefficient is a finite sum of exactly the label-convolution atoms used in the tensor appendix. The finite-realization proposition assumes the coefficient factorization conditions, so this is an input rather than a consequence of the displayed first-exit algebra.
2. The \(C<1\) estimate uses the unproved endpoint input
   \[
   A_mD\le x^{23/24-5\zeta/2}
   \]
   and the condition \(D/A_m>1\).
3. The \(W\)-alternative uses the undefined \(p_3\). If it is an actual tuple prime, that subbridge is **FAILED** as written; if it is a fixed box endpoint, the argument can be completed.
4. The quoted continuity statement covers only \(q_0\ge1\), while fixed-factor endpoint choices can give \(q_0<1\).
5. The beta polynomials must be shown to be squarefree, one-bounded, supported on the disjoint small-prime universe, and to have the weighted density errors used above.
6. Each factor must individually satisfy the allowed \((q_j,N)=1\) support condition.
7. The prose list of power savings does not follow directly from the displayed equations, though the directly calculable reserves are stronger.

Thus there is no incompatibility or numerical contradiction in the supplied bridge, but it is not fully certified by the quoted text alone.

## Input ledger: what remains outside this brief

The following are not proved here and remain necessary inputs:

- the precise definitions of the finite-policy atoms, marked slots, residual labels, and signed atom decomposition;
- the endpoint definitions of “outer” and “inner” tests;
- the uniform endpoint interpretation of \(p_3\);
- the endpoint proof of \(A_mD\le x^{23/24-5\zeta/2}\);
- the ranges \(A_m\ge1\), \(D/A_m>1\), \(v_0\ge0\), \(v_0<u_0\), and the remaining \(W\)-branch reserves;
- the beta-sieve support, squarefreeness, one-boundedness, and weighted Euler-sum estimates;
- the support-inflation ledger yielding \(D_*\le N^{599/1000}\);
- the two-sided \(q_0\) reserve;
- the auxiliary-coprimality Siegel–Walfisz hypotheses for every \(\alpha\)-family;
- the proof of the medium convolution proposition itself;
- the supplied numerical input \(E_{\rm up}+2u<K\), which is taken as allowed here;
- the full geometric-domain, prime-product, progression, and even-target Goldbach argument.

# Self-check

Take one interval label \(I\), two residual slots, and the partition
\[
(m_{I,1},m_{I,2},m_{I,3})=(1,1,0).
\]
Then
\[
M=2!,\qquad M_1=M_2=1!,\qquad M_3=0!=1.
\]
The empty third group is \(\gamma_3=\delta_1\).

For two distinct primes \(p,q\) in the label interval,
\[
N_J(pq)=2,
\]
because the two labelled slots can be interchanged. For a repeated prime,
\[
N_J(p^2)=\frac{2!}{2!}=1.
\]
Thus
\[
\gamma_1*\gamma_2
\]
has value \(2\) at \(pq\) and \(1\) at \(p^2\), while
\[
\frac{M_1M_2M_3}{M}=\frac12.
\]
Hence the unrestricted tensor coefficient is \(1\) at \(pq\) and \(1/2\) at \(p^2\). The physical squarefree coefficient is \(1\) at \(pq\) and \(0\) at \(p^2\). If the atom sign is \(\epsilon=-1\), these become \(-1\) and \(-1/2\) before squarefree removal, while the physical coefficient is \(-1\) and \(0\). This simultaneously checks:

- a repeated label;
- a repeated prime;
- an empty tensor group at \(1\);
- a negative external scalar;
- a hypothetical square collision.

Within the quoted displays, the bound indices are consistently:

- \(d,q,n\) in divisor and coefficient sums;
- \(e\) or a small-factor index in convolution/first-exit sums;
- \(p\) in Euler products and collision sums;
- \(m\) in \(q=p^2m\);
- \(I\) for labels and selected subsets;
- \(i,j,r\) for slots and prefix ranks;
- \(p_1,\ldots,p_k\) for smooth-weight tuples;
- \(q_1,q_2,q_3\) for tensor moduli;
- \(n,m\) again in the medium convolution, in a separate scope;
- \(k,q,b_0\) in the auxiliary Siegel–Walfisz statement;
- \(h\) for the discrepancy modulus, called \(\ell\) in the source.

The only conspicuous undefined index-like object in the supplied factorization text is \(p_3\). Also, the source’s auxiliary exponent \(\ell\) and discrepancy modulus \(\ell\) are different objects and should be distinguished in a rigorous proof.
