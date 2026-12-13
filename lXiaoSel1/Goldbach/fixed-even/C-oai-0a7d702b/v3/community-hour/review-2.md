# Audit 99 • family 2 • Common cofactor pairs

Independent reviewer lean_check (Astra). Local paper review, 12 December 2026 UTC.

I checked both the targets and the direction of their uses for all 29 nodes. The frozen files are 2.json (SHA-256 989d20b34d77b508fb8c3091e48290159fce349e96e5fd40a08bf8cdd3f12ce7) and 2.zh.md (087c25054b66621fcc9ff998601b65c4eb5a46367b7c6f94263bfac4eff0a8f9). All named source paths resolve. Internal prerequisites are acyclic. I read and ran 2-check.py (dc463d39f05332c686dc3f292b1150b2803db2383c73f4d2dd3095ad3b1bf135) locally, exit 0. This is a check of the split and its consumers. The underlying analytic theorems, prior full mesh certificate, ordinary compact Ford bound and prior paper audits are inputs. I did not reproduce every upstream proof or the full mesh, verify imports, compile or make online queries.

**Verdict.** Accept the conditional arrows with the explicit correction at 2.1.3. The old roughness shorthand has two different thresholds. The finite packing and multiplicity problems both do useful work. The hardest missing estimate is still a nearly unit *upper bound after the rows have been selected*, at each even target. Neither the numerical improvement to 3.391153 nor the finite lemmas supply it. The positive-part equivalence locates the missing information. The finite-band alternative really drops some quantifiers but has an extremely narrow admissible error.

## 2 OPEN

On the specified ordered, distinct-prime pairs the proposed upper limit is $V(\nu)=2\log(2)\sqrt{\nu}/(\sqrt2-1)$ in units $\Pi$, about 1.36482594 at $\nu=.1663$. Coefficient one refers to division by $V_N$. The empty prerequisite list is appropriate for the open question. Node 2.3 proves sufficiency and 2.1 gives comparison and reformulation. They do not supply the desired upper bound. All statements about misses use any unbounded sequence with no representation on the tested interval.

## 2.1 CONDITIONAL EQUIVALENCE

Apply 2.1.4 on a fixed band before any limit in the band index. With 2.1.1 and 2.1.2 the lower limit is at least the baseline, and the bound $z^2\le Kz+z(z-K)_+$ gives upper factor $K>K_c$. Vanishing $H_{j,\tau}/\Pi$ for every fixed positive threshold gives upper factor $1+\tau$ by 2.1.4, hence 1. Conversely a positive excess on one fixed band along a subsequence cannot be hidden by other bands. Take a finite prefix containing it with omitted baseline less than half the excess. Use the lower bounds on each other fixed band and $Q_{\ge J}\ge0$. The reverse inequality in 2.1.4 then forces $H_{j,0}=o_j(\Pi)$. For the forward implication and the global coarse bound one needs 2.2, summability of $\sqrt{b_j}$, and the order of limits $x\to\infty$, $J\to\infty$, then infimum over fixed $K>K_c$. No uniformity of the fixed-band remainders in $j$ has been assumed.

## 2.1.1 CONDITIONAL FIRST MOMENT

The interior length after switching is $x/(2p)$ and the reciprocal prime mass is $\log 2+o_j(1)$. Thus $b^{3/2}L/G(x^{b/2})$ tends to $2\sqrt b$. Endpoint strips of multiplicative width two cost $O_j(1/L)$ in reciprocal mass. For fixed $b$ eventually every $\ell<y$ lies below $R$, so the forced losses sum using $\sum_{\ell<y}(1+\log\ell)/\ell\ll \log y$. This gives the stated relative $L^{-.9}$ loss and the crude interval error $x^{3b}y$. The moduli in the true first moment are at most $x^{.24945}$, leaving a fixed gap to half for maximal-interval BV with divisor losses. The tiny-prime model has its own truncated inclusion-exclusion error. On $P^-(r)\ge y$ the omitted fraction for a prime column is $1/(\ell-1)$ at $\ell\nmid N$, zero at $\ell\mid N$. Normalization by $S$ is necessary. The nonrough loss times $L^{.1}$ still tends to zero. For the diagonal $m_r\gg_j x^b/L$ absorbs the two logarithms. None of these estimates gives the absolute row discrepancy.

## 2.1.2 CONDITIONAL TRANSFER

Choose $K_c<K_1<K$. On each interval of ratio $1+O(L^{-3})$ the enlarged prime window contains each original window and its prime count divided by $m_r$ is $1+o_j(1)$ uniformly. Nonnegativity permits enlargement and a split into at most two dyads. The estimate of 2.4 must hold for the subset defined by the actual excess, with arbitrary inverse-log savings absorbing $O(L^4)$ pieces. Applying it to predetermined intervals alone would fail. With $E_r=(F_r-Km_r)_+$ one has $E_r^2/m_r\ll_j E_r\log L$ from the two-root bound. Weighted Cauchy then costs $(xL^{16}\log L\sum E_r)^{1/2}$ and one more $\log L$ for $R_{j,K}$. Choosing $A>24$ suffices. The nonrough contribution is bounded using 2.1.1 twice times logarithmic factors. No bound $W_j\le1$ on the selected set is needed. A threshold argument for bounded weights alone would leave this step open.

## 2.1.3 CORRECTION TO REUSE

In the prose replace “粗行 $W=1$” by “若 $P^-(r)>\lfloor R\rfloor$，则 $W_R(r)=1$。仅 $P^-(r)\ge y$ 不保证此等式。” Indeed for fixed $b$ choose $y<\ell\le R$ prime and $r=\ell r'$ with $P^-(r')>R$. Such rows occur even in the band by taking a prime $r'$ at the corresponding scale. In the normalized unsquared sum the only surviving divisor coefficients are $1$ and
\[
 \gamma_\ell=-\frac{\ell}{\ell-1}
 \frac{\sum_{d\le R/\ell,\,(d,\ell)=1}\mu^2(d)/\varphi(d)}{G(R)}.
\]
The denominator includes both $d$ and $\ell d$ for every contributing $d$, so $-1\le\gamma_\ell<0$ and $(1+\gamma_\ell)^2<1$. This has no effect on 2.1.2, which pays a weight moment, or 2.3.1, which imposes $P^-(r)>X_r>R$. The JSON target for 2.1.3 itself avoids the ambiguous abbreviation.

Old #38 supplies the complete-period calculation, #39 its interval implementation, #41 the $\tau^3$ modulus multiplicity. The #42 support premise concerns $W_j$, not $\alpha_r$. The other cited selection and sampling statements #11, #12, #16 and #32 have extra inputs or different conclusions. For fine-grained machine dependency accounting, 2.2's $V$ tail also reuses the interval mean from this node, and 2.3.1 reuses the rough model calibration within 2.1.1. Add those edges if the graph is intended to encode every reused subclaim, or mark them as direct source-level inputs.

## 2.1.4 FINITE PASS

For $u=\alpha m,z=F/m$ one has $\sum uz^2=Q+J$ and $\sum u|z-1|=2H_0-(T-V)$. Cauchy gives the first inequality including the sign of $J$. In the upper bound subtract $K(z-1-\tau)_+$ from $z(z-1-\tau)_+$ and bound the remainder by $z(z-K)_+$, also when $K<1+\tau$. The positive part is 1-Lipschitz. Empty or zero-mass rows cause no division once rows with $m=0$ are omitted. This is a valid two-way conversion, with the overshoot moment still required.

## 2.2 CONDITIONAL UNIFORM TAIL

On $P<X_r\le2P$, nonempty rows satisfy $1/m_r\ll\log(2P)/P$, including bounded $P$. Joint screening and averaging the local factor give $O(b^{3/2}x/(G(R)\log(2P)))$ per segment. The interval error costs at most $x^{.20+3b+o(1)}$ since $R^2=x^b$ and $P\le x^{2b}$. Every occupied band has $2bL\ge\log2$, giving $O(1)$ total reciprocal logarithms per band and $O(L)$ segments altogether. With $3b\le.24945$ the normalized remainder exponent is $-.55055$. The single-square interval mean yields $\sum W_j/r\ll1$ by partial summation and $m_r\ll x/(rbL)$ then gives the $V$ tail. These are uniform estimates even if $J$ varies, unlike 2.1.1.

## 2.2.1 FINITE PASS

For a squarefree frequency write its part on $d$ as $h$ and the rest as $a$. Under $r=dv$ we have $c_h(r)=\varphi(h)$ and $c_a(r)=c_a(v)$. Since $(a,d)=1$, the induced period on $v$ contains the needed frequencies and their lcm. Orthogonality retains only identical $a$'s. The inner signed divisor sum is bounded in modulus by $\tau(d)$, yielding exactly $\tau(d)^2/G(R)$. The test period 2310 includes all relevant squarefree divisors up to 10, although it is not divisible by every integer up to 10. A literal invocation of a stronger common-period premise can use a multiple instead.

## 2.2.2 CONDITIONAL TWO-ROOT BOUND

Away from primes dividing $Npq(p-q)$ and primes below 5, the conditional bad-event probability is $2/(\ell-1)$ on nonzero classes, zero on the zero class. Condition on the zero indicators before applying the nonnegative reference square. In the full product law the expected log of the selected divisor is at most $.02L+O(1)$, a fixed margin below $.10L$. The downward-closed truncation therefore preserves a constant fraction of the mass. Forcing no hit on a zero class costs $1+g_\ell$. Expansion, its $1/\ell$ incidence, and 2.2.1 cost at most $\prod(1+4g_\ell/\ell)=O(1)$ after retaining $1/G(R)$. The deleted primes give the displayed $S^2$ and collision product. Expanding on actual intervals costs $R^2 x^{.20+o(1)}$ by CRT with divisor-bounded multiplicity. If $p$ or $q$ divides $N$ the respective large reflected prime is impossible. Single-root rates cannot substitute for this argument.

## 2.2.3 CONDITIONAL COLLISION AVERAGE

The large-divisor contribution per distinct pair is bounded by $P^{-1/2}6^{\omega(|p-q|)}$. For $d\le\sqrt P$, the residue of $p$ is reduced whenever $q\ne p$ is prime and congruent to $p$. Brun–Titchmarsh and the convergent series with summand $\mu^2(d)5^{\omega(d)}/(d\varphi(d))$ give the second prime logarithm. Bounded $P$ is harmless. The diagonal is forbidden.

## 2.2.4 VALID EXCLUSION

For powers of two $S$ is constant. In $4<X_r<5$ only the column 3 occurs. The primes $N-3r$ in the required class modulo 3 on $(5x/4,7x/5)$ give $(3/40+o(1))x/L$ rows, necessarily with odd $r$. Since $R<\sqrt5$, the square weight is one. Here $b\asymp1/L$, hence the normalized diagonal grows at least as $\sqrt L$, while every distinct pair sum is zero. The true short-end issue is genuine.

## 2.3 CONDITIONAL SUFFICIENCY

For fixed $J$ the weighted variance is $\sum_{j<J}(Q_j+J_j-2T_j+V_j)$. The sign-sensitive complete-row signal and the inverse weighted norm give a lower bound $(c^2/B^2-o_J(1))\Pi$ by Cauchy. On the signal support the square weight equals one. Only now apply 2.1.1 and let $J$ increase after the lower limit. Nonnegative omitted $Q$ and the convergent series of fixed-band baselines suffice. Neither the upper tail for $Q$ nor 2.4 is used. An $O_J(1)$ bound for the dual norm with growth in $J$ would not prove a fixed positive gap.

## 2.3.1 CONDITIONAL COMPLETE ROWS

Pair $d$ and $pd$ for the least prime $p$ of a squarefree integer. Their small-prime Möbius factors have opposite signs and their large parts agree. The replacement $\log_x p\mapsto u$ costs at most $\log 2/L$ times a fixed derivative and a divisor count bounded for fixed $\eta$. Endpoint bands have reciprocal mass $O_J(1/L)$. A second prime in $[p,X_r]$ must lie in $[p,2p]$ and $pp'\le 2x^{2\zeta}$. The two-root input summed over such pairs loses $O_J(\Pi/L)$, since the inner reciprocal prime mass is $O_J(1/L)$. The model replacement uses the full rough-row estimate and bounded total signal-support mass. The stronger least-factor cutoff on $r$ ensures there is no tie in completing the whole variable column window.

## 2.3.2 CONDITIONAL UNIFORM DUAL NORM

At frequency $\xi$ the row difference contributes $|\xi|u$. Squaring and multiplying by $m_r/(\Pi b^{3/2})\sim 1/(ru b^{3/2})$ leaves at most $2^{3/2}|\xi|^2/(r\sqrt u)$. In the $k$-coordinate integral the largest coordinate is at least $(1-\nu)/k$. Choosing it costs $k$, changing it to $u$ costs $k/(1-\nu)$, its local weight is at most 4 and $\int_0^\nu du/\sqrt u=2\sqrt\nu$. The remaining sum uses $\sum_{k\ge1} k^2 U^{k-1}/k!=(1+U)e^U$. Thus the stated 32 in the envelope is ample. The logarithmic bound for $U$ gives only polynomial growth in $|\xi|$. Rapid Fourier decay and fixed-$J$ domination justify the indicated order of limits.

## 2.3.3 REUSE ONLY

The ordinary compact Ford statement in round2/ford-compact.md is the actual source of $.00102$ at $\nu=.1663$. Its signed cutoff and the order of fixed $\varepsilon,\Phi,\eta$ matter. A discretized bound of $.001$ or the old algebraic subclaims cannot pay $.00102$. The two smaller values of $\nu$ require the stated full-layer coefficient and additional (T) inputs. No transfer to them follows here.

## 2.3.4 FINITE-BAND CONSEQUENCE

On the signal support $|A|\le2^{\lfloor1/\eta\rfloor}$. Replacing the signed sum by the absolute sum now costs this finite constant. The first moment converts the absolute sum to twice the positive part up to $o_J(\Pi)$. The threshold change costs at most $\tau\sum b_j^{-3/2}V_j/\Pi\to \tau\,4\log(2)(2^J-1)/\nu=\delta/2$. The missing-target lower limit is therefore at least $\delta/2$ in the proposed normalization. This shortcut removes a real analytic dependency at the expense of very small tolerance.

## 2.3.5 OPEN

The supremum over subsets equals the sum of the positive terms, by selecting exactly those rows with positive excess. A bound $\delta/4$ for a single admissible fixed $J$ at every large even target would contradict 2.3.4. This does not imply the all-band asymptotic in 2. It is the most sharply specified residual test in the list. Maximal-interval BV supplies neither arbitrary postselection nor the required signed saving.

## 2.4 CONDITIONAL RECTANGLES

For an arbitrary subset of rows with $P^-(r)\ge y$, the crucial feature is uniformity in the subset with absolute error $O_A(xL^{-A})$. There is no relative estimate on tiny sets. The whole product rectangle must keep $N-pr$ comparable to $x$. Use 2.4.2 with the replacement distribution argument, 2.4.3 for signs, and 2.4.4 to leave a fixed constant margin for cutoff and logarithm errors. The precise endpoint $K_c$ is obtained by taking an infimum after limits, not as an estimate for each rectangle.

## 2.4.1 FINITE PASS

With $A_0=p_0-\delta$, the prescribed middle load $j$ leaves two outer capacities $A_0,D-A_0-j$ whose residual sum before each next term is at least twice that term. If the latter capacity is negative, discard the prescription and pack into the first and middle bins with capacities $A_0,D-A_0$, setting $k=0$. Then $D-A_0<U$ and the first nontrivial exponent including its margin is bounded by $p_0+D+7\delta<1$. For the second branch the third capacity $D-A_0-V$ is positive throughout the parameter box. The first two placements are possible by the hypotheses. At the first common overflow $t$ the new middle load is in $(V,V+c]\subseteq(V,U]$. As $i+t>A_0$ and $i+j+k+t\le D$ after placement, $k<D-A_0-j$ and the remaining two-bin argument is legal. Without overflow use $V$ as capacity. Substituting outer capacities reduces the three inequalities including margins to $2T-j\le1$, $2T+3j\le57/32$, $3T+j\le2$. The last follows from $3T+U\le509/256$. This result is genuinely finite and does not establish the admissibility of actual sieve support.

## 2.4.2 CONDITIONAL SUPPORT AND DENSITY

For a specified middle set, $T\le v(j)$ gives both bounds $V\le j\le U$, but omitted earlier terms still require the complement tests. Allowing the $H-3c/8$ alternative uses $U-V=c$. Work with strict margins before restoring small factors. The lower sieve needs the even-position projection and the special handling of the first term if the remaining sieve parameter is at most 2. The upper-only old #64 does not cover this. The same-sign omitted prefixes permit projection in the necessary direction. The restored divisor must go wholly into the first slot. Then the other two slots are rough and the small part is unique. Choose the restoration level before the roughness cutoff and mesh. The inequalities of 2.4.1 absorb the resulting errors with $(i,j,k)$ corresponding to $(Q,S_1,R)$, while $2/3-153/256>.069$ supplies the remaining total-size margin. Repeated large primes cost a power by summing over square multiples. The tiny-prime model and linear sieve density still need the named analytic inputs. For the unmarked level .49 only 2.5.1 is invoked.

## 2.4.3 CONDITIONAL SIGNS

Successive least-prime removal gives $+,-,+,-$. On splitting the negative third term the fourth contribution is positive, so increasing its level lowers its upper bound. The old-minus-new saving is nonnegative and must be subtracted. The strict region $T_3>a+b+3c$ is essential. Outside it one cannot charge the displayed gain. Normalizing by $2e^\gamma$ gives the leading $2F(\Theta/\rho)/\rho$. Keep the order $h\downarrow0$ then $\rho'\uparrow\rho$ and retain the independent tail estimate for the small third coordinate.

## 2.4.4 CERTIFICATE REUSE

Using the two previously certified rationals in scout/four-mark-row.md and its audit gives $K_3-G_4\le K_c$. The exact remaining gap to $3.391153$ is $167258478048555133/182633618300000000000000>0$. This use requires the stated outward rounding at the delay breakpoints, the separate small-$c$ tail and the strictly interior fourth cells. I checked the terminal arithmetic, not a new execution of the full grid.

## 2.5 CONDITIONAL RESTRICTED DISTRIBUTION

The first coefficient is a prime-interval indicator. Only the second sequence is arbitrary, and the three modulus coefficients must factor independently. Keep $(qrs,a)=1$, rough $rs$, $a\asymp X$, and all five strict inequalities. There is no application to an arbitrary weight on $qrs$ or the extra coupled congruence of family 3. The two Cauchy steps and the square in the spectral input take three successive square roots of the spectral saving. Other pieces can have only inverse-log savings.

## 2.5.1 CONDITIONAL CENTERING

Small conductors require Siegel–Walfisz only for the first sequence. For $q=ht$ fix $h$ and insert its coprimality into both sequences before the primitive large sieve at $t$. The cost after dividing by $X$ is $O(L(t^{-1}+P^{-1/2}+M^{-1/2}+t/\sqrt X))$ on a conductor dyad. No coprimality of $h,t$ is needed. The principal correction uses only primes of $\rho$ absent from $q$ in the Euler ratio. Removing primes $n\mid a$ costs $(M+QRS_1)X^{o(1)}$ separately and prevents $mn-a=0$ after enlargement. Retain the base $\Delta(q)/\rho$ term.

## 2.5.2 CONDITIONAL TWO SQUARES

The first square target is $MP^2/Q$. Equal labels cost $MPX^{o(1)}$. A common rough prime $\ell$ forces $q\ell$ to divide both $n_1-n_2$ and $mn_1-a$ for two genuine congruences, even if $\ell\mid q$. This gives a summable $\ell^{-2}$ loss. For mixed terms each modulus harmonic sum supplies $1/\ell$. In the coprime branch multiply the definition of $l$ by $q$ to get
\[
 n_2(a+q\rho_1 l)\equiv a n_1\pmod{qn_1\rho_2}.
\]
This proves integrality and both congruences without forbidding cross-divisibility. There is no need to assume #76 solved. The centered zero modes cancel. Keep $e(ha/(Dn_1))$ at nonzero frequency. The derivative cost is absorbed by rapid Fourier decay because $a/(Mn_1)=O(1)$. Partial summation can precede imposing the coupled index restrictions. If $H<1$ no double modes remain. Otherwise $FH/S_1\le X^{-9\delta/10}$. Count outer tuples with $f\mid n_1-n_2$ before the second Cauchy step. Only after forming the nonnegative square may one freely enlarge $(f,b,c)$ up to the remaining coprimalities and divisor multiplicities. The resulting target is $P^2 R^2 S_1^3$.

## 2.5.3 FINITE PASS

For nonzero output the first fiber bound is $2D_0^2$. For fixed $k=ht-js\ne0$ at most $(2F/d)\sum_{e\mid(d,k)}e$ signed $f$ are allowed. Fix $e,g=(s,t)$. Multiplying the counts for $k/g$, $(h,t/g)$, the factorization of $j(s/g)$, and the second solution gives at most $96D_0(HS_1)^2(e,g)/(ge)$. The $g$-sum loses $\tau(e)$ times a harmonic sum and the $e$-sum loses $\tau(d)$. This yields $384D_0^5$. For real scales keep the possible right endpoint beyond $2\lfloor S_1\rfloor$ and round the divisor cutoff up as in the note. The determinant-zero case $5\cdot77=7\cdot55$ shows why a distinct or coprime bases shortcut would fail.

## 2.5.4 CONDITIONAL SPECTRAL SUBSTITUTION

Retain $(b,p_0)=(c,p_1)=1$ on enlargement. Roughness gives $p_0\nmid z$, and $p_0,p_1$ are distinct and avoid $a$. Thus $(p_1zb,p_0c)=1$ is exactly the intended test. Reduction of the lifted phase modulo $c$ gives $e_c(aw\overline{zb})$. For $v\mid a^\infty$ divisibility is charged to $w$ alone and 2.5.3 saves $1/v$ in the squared norm. The resulting sum of $v^{-25/32}$ is subpower. The zero determinant costs at most $X^{o(1)}FH/S_1$ relative to the target. For nonzero determinants the two normalized terms carry $X^{3\delta/10-2+o(1)}$ times the last two size expressions, giving $X^{-7\delta/10+o(1)}$ before three roots, or $7\delta/80$ for this contribution only.

## 2.5.5 ANALYTIC INPUT

Use the archived ABL author version, Theorem 2.3 at auxiliary modulus 1, as specified in scout/audit-four-mark-alternative.md. Retain smooth compact support, $2\theta=7/32$, the final $D_A^2N_AR_A$ without division by $S_A$, and the application conditions $(r_As_A,a)=(s_A,r_A)=1$. These hold for this embedding. No journal-text comparison or independent proof of the spectral theorem is claimed here.

## 2.6 VALID EXCLUSION

Two equal rows with values 0 and 2 give $T=V$, $J/V=2/m$, $Q/V=2(1-1/m)$. This refutes the proposed implication from the coarse finite inequalities alone. It places no counterexample on the actual reflected prime support.

### Reproducible scope

The rerun included 1500 positive-part trials, 32 forced divisors, 192 projections, packing counts 20664, 9987, 660, 9 and fourth-mark counts 1431, 54, then 572 contraction tests and 7500 embeddings. These checks exercise branches. They cannot prove the uniform distribution inputs. The two finite tools have independent proof paths above, while the strongest arithmetic question remains open.
