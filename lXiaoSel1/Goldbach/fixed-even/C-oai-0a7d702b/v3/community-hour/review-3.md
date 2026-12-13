# Independent decomposition review of family 3

12 December 2026. Reviewer synthesis_audit. The plan was written by lean_check, as identified for group 3 in audit 99. I checked all 35 nodes of [the JSON](3.json), SHA-256 19e3917e0d228bd173c805463f107b05c90b429bcb1cf6c6efee4cffcbc616c9, against [the note](3.zh.md), SHA-256 c1d08801a0191ccf604a9014cf2402dac9d0dcd4563e454f8c182b3c4f1fb636. Each target, use and test occurs in the corresponding section. All twelve audit bindings and all local references matched and the graph is acyclic.

**Verdict.** The conditional chain through 3.4 passes with the scale convention below. The full-frequency finite tools 3.3.1 and 3.3.2 repair the denominator problem. They preserve a twist that prevents the earlier unweighted grouping argument. Nodes 3.5 and 3.5.1 remain open. The separate calculation at the end gives a smaller cost at small nonzero determinants. That calculation is a reviewer proposal awaiting its own independent check. It does not solve either open node.

**Independence.** I authored the underlying [mixed-cusp paper](../round2/mixed-cusp.md). I checked its use and the nonauthor's decomposition of it against [the independent review by dioph](../round2/audit-mixed-cusp.md). The present note confers no second independent certification of my own paper. I use (M) with its stated spectral inputs. I also checked the interfaces against [moving dispersion](../round2/moving-dispersion.md), [the corrected pair calculation](../round2/pair-dispersion-corrected.md) and [its weighted version](../round2/pair-dispersion-weight.md). Their digests agree with the respective reviews [80](../round2/audit-moving-dispersion.md), [92](../round2/audit-pair-dispersion-corrected.md) and [93](../round2/audit-pair-dispersion-weight.md). The historical uncorrected pair proof is excluded.

**Scale qualification.** In 3.2.4 and 3.3.5, read the constant-factor comparisons of geometric lengths using $H_0=QT^2/M$ before Fourier truncation. With $H=20H_0Y_0$ the ratio $AV_iK_0/(C^2r_0)$ in 3.2.4 acquires the factor $H/H_0$. The reciprocal ratios in 3.3.5 acquire $H_0/H$. The transform cutoff $Y_0=x^{o(1)}$ need not be bounded. Literal two-sided constant comparability at the enlarged lengths would be unjustified. All the required estimates tolerate $x^{o(1)}$ here, in particular $Y\le x^{o(1)}$ in (M). All exponents below keep this convention.

## 3 and the spectral input

**3.** Conditional pass. The parent unites three estimates on each fixed even $N$. It supplies the integral-residue discrepancy of 3.2, the conditional divisor incidence of 3.3, and a single opened product in 3.4. There is no conclusion for two genuine prime indicators.

**3.1.** Interface passes. The first index is $An$ with $A$ prime to the squarefree level, while $n,k$ may share factors with it. The change between $m\bar v+nv$ and $mv+n\bar v$ is inversion of the unit. The second array is unit-bounded and neither array may vary with the running modulus $c$. These are indispensable in every use. The dyadic high spectrum has growth $R^{2+o(1)}$ against fourth-power decay. The exceptional exponent is $7/64$ on the geometric ratio and $7/32$ after squaring.

**3.1.1.** Pass against Kıral–Young (2.13)–(2.14) as used in the independent review. In the source's variables the coprime pair is $(u,r)$. The congruence $rad\equiv1\bmod c$ gives the inverse of $r$, with no additive shift. The factor $\sqrt{\alpha\beta}/z=c/C$ recovers the unweighted geometric sum after multiplying by $C\sqrt r$. The two integrations by parts of order three and five scaled derivatives use at most eleven derivatives.

**3.1.2.** Pass on the stated transform input. For the opposite sign, take the contour shift as a limit from inside the strip after testing in $y$. The integrated majorant is proportional to $\min(1,(Y|\sinh v|)^{-1})$. The two self-adjoint Bessel operators under $dy/y$ can be moved twice. The regular estimate needs no division at $R=0$. For exceptional parameters the order derivative removes the apparent pole at $\lambda=0$ and the power is $Y^{-2\theta}$ at the original indices.

**3.1.3.** Pass. The normalization is the nonaveraged Petersson one, including $1/\cosh(\pi\tau)$ for the Maass pairing, with parity signs for negative indices. The four coefficients of $1,\sqrt A,VK,\sqrt A\,VK$ in the left squared cost are $d^2i/D^2,di/D^2,d/(jD^2),1/(jD^2)$. Each is bounded by the corresponding coefficient on the right from $di\le D$ and $j\ge1$.

**3.1.3.1.** Reuse passes. The absolute square of a primitive sequence can be embedded into the full spectrum at its own level. The singleton input uses $(A/z,d)=1$, whereas the short-sum input allows ramified indices $h$. Keep the coefficients of that sum independent of the form and include exceptional spectrum at the bounded cutoff.

**3.1.3.2.** Reuse passes. The relation in item 79 is an assumption at all indices. Its inversion at the unramified $A$ follows since the coefficient at a common divisor $h$ reduces to $\sum_{z\mid h}\mu(z)$. After the substitutions $a_{izl},b_{jv}$, item 80 bounds the combined norm with divisor powers on both inputs. Only the $b$ column can be counted by density, giving $\sqrt{K/j}$. No gain in $iz$ is licensed.

**3.1.3.3.** Reuse passes. Use the explicit Atkin–Lehner action of Kıral–Young Lemma 2.5, (2.11), together with the JEMS basis bound. The action toggles the dilation prime outside the primitive level. Two independent indices $i,j$ remain, each carrying its own square root in the coefficient. A bare Gram matrix estimate would omit the second-cusp identification.

**3.1.4.** Pass. For squarefree $D$ the matching primes give $H$ in the continuous column. The local factor at $\ell\mid H,\ell\nmid m$ after removing its constant term is $-\ell^{-2z}$. Together with $J^{-z}$ this gives $(H,m)/\sqrt{DH}$ up to divisor and inverse-zeta factors. At $\tau=0$ the reciprocal zeta factor has a zero. The sum of $(H,n)^2$ is at most $\sum_{d\mid H}d^2 O(V/d)\ll VH\tau(H)$, and $(A,H)=1$. Thus the stated $R\sqrt{VK}/D$ cost relative to $\|a\|_2\sqrt K$ is covered by 3.1.3.

## 3.2 and the integer center

**3.2.** Conditional pass. The original modulus arrays must be independent and $(qs,A)=1$. The small-conductor assumption is needed on the actual cut of $\alpha$. The final saving is arbitrary logarithmic, as the centering estimate may limit the power. In particular arbitrary bounded $\alpha$ is insufficient under these hypotheses.

**3.2.1.** Pass. If $s\mid q$, $\varphi(qs)=s\varphi(q)$ and the $q$ incidence forces $n$ a unit at $s$. Otherwise unit densities differ by $1/(s(s-1)\varphi(q))$. Nonunits occur with cost $O(PM/s)$ per pair before the $1/(s\varphi(q))$ charge, and the removed $q$ incidences with $s\mid n$ cost $O((P/s)(M/q+1)/s)$. These sum to $x^{1-t+o(1)}$. Truncating $\gamma_q$ is justified by $M\gg QT$ and the harmonic divisor moments. For $q=bd'$ the induced character retains both $b$-unit masks even when $(b,d')>1$. Roughness controls removal of the first mask at small conductor. For large conductor the primitive large sieve at fixed $b$ gives up to logs $x/U+\sqrt x(\sqrt P+\sqrt M+U)$, summable with $1/\varphi(b)$ for the claimed logarithmic saving. Items 41 and 63 are comparison points only.

**3.2.2.** Pass. Use one prime $e$ per $P$ block, smaller than every prime factor of $n$ and than $s$. Removing $n\mid A$ prevents the zero argument of the divisor bound even after extending $m$. First Cauchy is over $q,m$ and the residue of $n\bmod e$. Its cost times $X_1$ is $(PM)^2$. The repeated-$n$ term has relative size $QE/P$. For distinct $n,y$, a common prime must divide $f$, impossible by the strict roughness gap. For $i=s$ the simultaneous incidence forces $s\mid f$, and the other three terms cost $O(X_1/T)$. Nonzero $(n-y)/e$ has only a divisor power of signed choices for $f$. Thus the outer count is $P^2T x^{o(1)}/E$ before the second Cauchy, and $Z_0=P^2T^3/E$ gives exactly $X_1$ on substitution.

**3.2.2.1.** Pass on paper. The frozen item 76 is still marked open. Multiplying $Xyi\equiv A\delta\bmod ns$ by $q$ proves $y(A+qiX)\equiv An\bmod qns$. Cancel the unit $y$ modulo $n$ for integrality before dividing by $n$. The four complete progressions contribute the same phase times $1,-1_{s\mid h},-1_{i\mid h},1_{is\mid h}$. This covers $h=0$ and $is\mid q$.

**3.2.2.2.** Pass. Separate the real phase without discarding it. In the pair version $\kappa=(N/(MP))(1-(a/B)/(b/B))$, which has bounded normalized derivatives. Polynomial derivative costs in $h/H_0$ are absorbed by the transformed Schwartz function. Integrating by parts twice per variable gives an integrable product majorant. The sharp frequency cut stays in the array. The scale qualification above applies.

**3.2.3.** Pass. At $c=ns$ the original restriction $(n,e)=1$ is $(c,e)=1$ since $s\ne e$. Use the exact transform there first. The two extensions at $e\mid c$ cancel termwise because the extended phase has no inverse of $e$ modulo $c$. The two (M) levels are $r_0s$ and $r_0se$, squarefree, coprime to $A$, with the residual $e_e(k\bar s)$ independent of $c$. No new unit assumptions on $n,s$ or $y,i$ are inserted.

**3.2.3.1.** Reuse passes. Item 77 matches after setting $y\equiv ev\bmod c$ and $y\equiv n\bmod e$. The second additive factor uses $n\bar c\equiv\bar s\bmod e$ for the positive Fourier convention. A repeated prime cancels only when invertible at $c$.

**3.2.4.** Pass with the scale qualification. The determinant zero relative cost is $FH/T$. For the separate zero frequency with $m_0=Af\Delta\ne0$, summing $(m_0,s)$ over primes costs $T x^{o(1)}$ and summing $(m_0,n)$ costs $P x^{o(1)}$, giving $FH^2/(PT)$. These are unsquared exponents. The last two spectral exponents are squared. Replaying the extreme vertices gives $-1/200,-151/500,-3/256,-93/500$. Taking half of each of the latter two still permits any $\eta<.005$ for $Z/Z_0$. Two further square roots occur on the way back to the original sum.

**3.2.4.1.** Pass. For fixed unequal primes, reduction modulo them recovers both signed $h,h'$ since $2H<\min(i,i')$. There are at most two orders for fixed $r_0$, and signed divisors recover $gf$ and its split up to subpower multiplicity. At a repeated prime only a difference is fixed, costing $O(H)$ representations. Item 78 gives the one-multiplier statement. Remove $\Delta=0$ before either count. A further estimate for the unequal case appears below.

## 3.3 and the denominator

**3.3.** Conditional pass for the three boxes. In the grouped version one sums absolute values by absorbing the pair signs into an outer array before Cauchy. For each fixed $b$ the $\lambda_s$ array and its zero-extended support must be common to all $a$. The estimate is $x^{1-\delta}B$ on that sum, versus $x^{1-\delta}/a$ for one pair in the fixed box. No individual bound follows on the larger family. The lower bound $u_0>0$ gives a power from discarding $b\mid f$.

**3.3.1.** Pass including composite parameters allowed in the finite statement. Put $q'=aD,q=q'j,c=bns$. One has $z\equiv y\bmod ns$ and $z\equiv-qf\bmod b$. Thus $zi$ is a unit modulo $c$ even if $b^2\mid n$, and $cDi$ is a unit modulo $j$. For $X=jU+cV$ and $T_*=A+q'iX$ the identity
\[
 zT_*\equiv A n(1-sl)\pmod{q'c}
\]
implies $bn\mid T_*$ by cancellation modulo $bn$. Adding $nsl T_*$ gives $yT_*\equiv An\bmod q'ns$, since $T_*-A$ is a multiple of $q'$. Division now proves both slope conditions on $\mu=T_* /(bn)$. The first row condition follows from $b(n\mu-N)=a(DiX-N)$ and $(b,aj)=1$, the second from $aj\mid n-y$. The combined difference modulus is $\operatorname{lcm}(aj,aDi,aDs)=aDjis$ even if $a$ shares a factor with $j$. This proves the exact class, hence the four centered progressions. The two lifts contribute $U/(bns)$ and $V/j$ to $\mu/(qis)$. Only the centered transform vanishes for $i\mid h$ or $s\mid h$. The individual character is a unit. Item 76 applied directly to $bn,by$ would require $(bn,by)=1$.

**3.3.2.** Pass. Choose $u_*$ inverse to $s\bmod Jb$. Then $y=Jv+nsu_*\bmod Jc$ is bijective onto the class $n\bmod J$ and $z\equiv Jv\bmod c$. It preserves the weight and gives the residual factor $e_{Jb}(k u_*)$ with the positive sign. For inverse weights, the alternative use of 77 is valid since the prescribed congruences on $v_0$ give $b\bar s_J-v_0\equiv\bar s_{Jb}\bmod Jb$. Absorb the auxiliary $c$-dependent multiplier back into the inverse of $Jr_0$ before invoking (M). At $J=1$ the $b$ twist remains.

**3.3.3.** Pass. Insert $(n,s)=1$ only at the stated center cost. For the row case the common base is the CRT solution modulo $aDj$ and is a unit by $(aDs,bA)=(j,N)=1$. It may use a nonunit $A$ modulo $j$. This still forces $n-y=qf$. Since $b\nmid A$, $bnm-A$ never vanishes, and divisor counting controls the repeated-$n$ term by the relative $Q/P$. For $b\mid f$ the nonzero differences cost $O(P^2/(bQ))$ pairs per modulus even if $P/Q<b$, when the count is zero up to endpoint constants. Charge $O(M/Q)$ progression values and divisor powers. Equal distinguished primes force $s\mid f$ in the double incidence. For distinct primes the zero terms cancel and the remaining single-progression frequencies decay with $M/(QT)$. In the weighted application this step imports the cleaning argument of 3.4.1 as a hypothesis. If listing a literal proof dependency, link 3.3.3 also to 3.4.1 for that use only.

**3.3.4.** Pass. The fixed and grouped outer counts are $P^2T/a$ and $BP^2T$ up to subpowers. Pair each with its corresponding $Z_*$ and the factor $M/(QT^2)$ before comparing with the first-square targets. Split by $(j,l_*)$ only on the nonnegative square. For fixed $j,n,y,f,a$, $D$ is then determined by $n-y=aDjf$. Thus summing the costs of enlarging the segments uses $\sum j\ll x^{2\ell}$, with no additional multiplicity. Keep $J=a$ for a fixed pair and $J=1$ for grouping. In the latter case $i,s>2B$ allows removal of $a$ from their exclusions. Grouping $gf$ requires the common $\lambda_i$. For each $b$, the residual twist belongs to the $k$ column. Collecting all $b\mid c/s$ as though that column were independent of $c$ would invalidate (M).

**3.3.5.** Pass with the scale qualification. The spectral level is $Jr_0bs$, squarefree from the exclusions and the size gaps. The multiplier is $|N(b-a)|$ for a fixed pair and $N$ for grouping. In both cases it is a unit at that level. Repeated prime factors in the running modulus $c$ are permitted. The zero-frequency estimate uses $(Af\Delta,bns)\le bs(Af\Delta,n)$ only after removal of the determinant zero. The per-$b$ triangle sum cancels the external $B$ in the grouped target, leaving no $B^{-2}$ gain. After adding $2\ell$ to the two direct exponents and $4\ell$ to the squared spectral exponents, I obtained the following exact maxima using the author's script.

| Case | Zero determinant | Zero frequency | Distinct squared | Repeated squared |
|---|---:|---:|---:|---:|
| Fixed | $-149/2500$ | $-3989/10000$ | $-4477/80000$ | $-17679/80000$ |
| Narrow | $-31081/300000$ | $-20263/75000$ | $-18877/4800000$ | $-65531/150000$ |
| Wide | $-1577/15000$ | $-8053/30000$ | $-143/60000$ | $-1309/3000$ |
| Weighted grouped | $-11/2000$ | $-971/5000$ | $-2359/160000$ | $-1383/5000$ |
| Weighted fixed | $-537/10000$ | $-1951/5000$ | $-4449/320000$ | $-11211/64000$ |

The formulas are sums of affine functions and maxima of affine functions after $d=d_0+\ell$, so box vertices suffice. The roughness and frequency inequalities use strict gaps, including the narrow range $f_*\ge1/75000$. Bounds for zero terms and the squared spectral terms must be compared only after taking the corresponding square roots.

## 3.4 and actual row factors

**3.4.** Conditional pass. The two weighted boxes are separate applications of the general proof of 3.3.3–3.3.5 with $d=d_0+\ell$. Neither follows from a bare substitution into the numerical boxes of 3.3. Fixed-pair summation over $O(B^2)$ choices with $x/a$ per pair and grouped summation at $xB$ each return to scale $x$ after the common $O(L^4/B)$ envelope. Log powers are absorbed into a fixed margin for the truncated piece. Use one fixed band $k\ge2$ for Selberg. For Jordan fix sufficiently large $\sigma$ first and only then take the limsup in $N$. The bound assumes fixed overlap independent of $\sigma$ and only one $\log v/S_N$.

**3.4.1.** Pass. The exact identity is $bv-A=aw$, so dividing a multiple of $aDs$ by $a$ is legitimate even if $a\mid D$. A divisor $j\mid r$ stipulates $v\equiv N\bmod aj$ independently of this identity. At $u_r\ge\eta$ exceptional slopes dividing $N$ have $O_\eta(1)$ choices per scale. A forbidden common prime of $v,N$ or of $Ds,A$ in a hit is at least $x^{.04}$ and fixes one class of $r$ for each pair, using $(a,A)=1$ in the second case. A hit cannot have $b\mid w$. In the center $D\mid w$ remains, and an exceptional $s\mid abA$ carries $1/s$. In the hit $s=a$ instead fixes $r\bmod a$. A common prime of $j,N$ or $j,D$ is excluded by $j\mid r$, $(v,N)=1$, $D\mid w$. No exclusion $(j,b-a)=1$ is made.

**3.4.2.** Pass. Use the prime counts at both moving endpoints on the real interval of $r$ before restricting to the progression. Each count has variation $O(B)$, and $m_r\gg B/L$ there by the prime number theorem. The reciprocal variation is $O(L^2/B)$. The two slope indicators, interval and bounded monotone factor, then the single logarithm, allow total variation $O(L^3/B)$. Midpoint interpolation followed by sufficiently narrow smoothing preserves each integer value. The second derivative costs $O(x)$ times the variation in $L^1$. The common Fourier envelope is summable with total $O(L^4/B)$. Pair-dependent coefficients can enter $\alpha_n$, leaving $\lambda_s$ common.

**3.4.3.** Pass. For the Selberg square the linear coefficient bound follows by disjoint expansion over divisors of squarefree $e$. In the lcm each distinct prime can enter the left side, right side or both, giving $3^{\omega(j)}$. The largest allowed $\beta$ is $.0207875$, below the row cutoff $.0208$. Bands 0 and 1 are excluded. The Jordan coefficient includes $\mu(j)$ and hence counts distinct prime factors even for nonsquarefree rows. Items 39 and 66 are comparisons, not the tail bound.

**3.4.4.** Pass on the compact two-root sieve. Roughness implies an absolute bound on the number of $n,m$ factorizations of $v$ and rough marked divisors of $w$. The center sums $1/s$ over the fixed exponent range of primes, bounded by Mertens. Bounded overlap leaves a constant before averaging $b$ with $1/m_r$. For $u_r\le\eta$ the remaining slope factor is at most $\sigma\log(2a)/L$ and the sieve with $e=a$ gives $O(\sigma(1+\sigma)(\eta+1/L))$ after normalization. For larger rows the greedy packing of middle primes gives a subset containing at least a quarter of them. Its divisor expansion with coefficient $15^{\omega(e)}$ costs $O(R^{15})$, and $1/\log U$ contributes the additional $R$. When $U<2$, $R\gg L$ absorbs the elementary divisor sum. In the omitted kernel the product over distinct primes of $r$ loses at most $2/\eta$ to pass to $ar$, with another $2/\eta$ for multiplicity. Then $R^{16}R^{-20}$ is integrable. With $\eta=e^{-.0005\sigma}$, the exponential on the tail is $e^{-.0015\sigma}\eta^{-2}=e^{-.0005\sigma}$. No uniform power saving as $\sigma$ varies is asserted.

## 3.5 and the failed routes

**3.5.** Open. At $(p,d,t,u)=(1/3,.50005,.168,.150)$ the determinant zero exponent $-23/1500$ is safe. The original distinct-prime squared upper exponent $68287/384000$ is positive. A positive upper exponent alone is no counterexample to the desired power saving.

**3.5.1.** Open as an estimate, valid as a sufficient condition for 3.5. The singleton and length costs are subpowers at this point since $3t+u=.654>1/2$ and $2p+t+u-1<0$. With the older 3.2.4.1 bound, $E_*$ peaks at $K=BT$ and $V=BFH^2$ up to subpowers. Below $-.001$ the squared ratio already saves a power. Above this cut the requested extra $.09$ in the unsquared ratio beats $68287/768000$. The first column must retain the actual determinant indices and the second the $b$ twist. Even the improved estimate below leaves a positive upper exponent in part of the proposed region.

**3.5.2.** Pass. Inverses divided by their distinct denominators are reduced and spaced at least $1/(4B^2)$ around the circle. At most two neighbors at each distance rank contribute $2B^2/j$ apiece by the geometric sum. Hence $\|T\|_{\rm op}^2\le K+4B^2(1+\log H_b)$. Test the decomposition in Frobenius inner product against $T$ and bound the perturbation entrywise. The result is the stated lower bound, including the factor $1-\epsilon$. On the prime submatrix $c=bns$ with fixed prime $n\asymp P\gg B$ the only eligible prime divisor of $c/s$ is $b$. This rules out a low-cost uniform pointwise separation, without excluding cancellation after summing against the spectral kernel. Items 18–19 have separate real-matrix hypotheses.

**3.5.3.** Exclusion passes. The old representatives fail with remainders $2$ and $933$. The corrected representatives give $12846$ and $11916$ for $\mu$. Hence the old grouping proof cannot be reused. This exclusion does not disprove a larger range by other means.

**3.5.4.** The direct-substitution exclusion passes. The [local ABL comparison](../scout/audit-four-mark-alternative.md) retains $D_A^2N_A R_A$ without $1/S_A$, an inverse-fraction phase and two smooth slots. It does not supply (M) for two arbitrary separated sequences after Poisson. I also checked the three named frozen moving-residue statements in the offline archive. The two stronger-level prime clauses require every indicated two- or three-way factorization. The Chen-type statement uses a level below the square root. This is a direct applicability test only.

**3.5.5.** Exclusion passes. A genuine prime $v$ has no indicated two-factor decomposition, and for a genuine prime $w$, the divisors satisfy $1<D<Ds<w$. The marked difference is then zero. With the three proposed factors any two give $p+d>1$. For a singleton, $t>d-p$ gives $D_0>7d-5p-2+(3-\rho)u$. Thus the lower bounds $.097$ for fixed and $.198$ for the smaller two grouped singletons are correct. At $p=.37$ the grouped determinant zero exponent exceeds $u+p+d-1\ge.019$. The obstruction concerns this method and this marked test. It makes no assertion about all decompositions of primes.

## Additional reviewer calculation for 3.2.4.1 and 3.3.5

This section is separate from the frozen verdict. It needs independent checking before integration. It keeps the original conditional inputs, including (M). The only change is a count of nonzero small determinants before applying the spectral bound.

Take distinct primes $i,i'\asymp T$, $0<|h|,|h'|\le H$ with $2H<\min(i,i')$. The first label in the piece of scale $V$ has $|gf(hi'-h'i)|\asymp V$, with $g=1$ or $0<|g|\ll R$ and $0<|f|\ll F$. As in the existing grouping, fix $b$ in the grouped case and fix all extra row segments. For fixed $r_0=ii',s$ and signed first index, the multiplicity is $x^{o(1)}$ by signed divisor counting of $g,f$, two orders for $i,i'$, and determination of $h,h'$ modulo the two primes. Thus it suffices to bound the aggregate number of tuples over $r_0,s$. With $a_{r_0,s}$ denoting the first coefficient vector,
\[
 \boxed{\displaystyle
 \sum_{r_0,s}\|a_{r_0,s}\|_2^2\ll x^{o(1)} T^2 H V .}                \tag{R}
\]
For a proof fix $g,f,h,h'$. Write $d_h=(|h|,|h'|)$ and $M_h=\max(|h|,|h'|)$. The nonzero integer $\Delta=hi'-h'i$ is a multiple of $d_h$. The number of possibilities with $|\Delta|\ll V/|gf|$ is $O(V/(|gf|d_h))$ with no additive constant, precisely because zero has been excluded. For each possibility the integral pairs $(i,i')$ lie on a translate of the lattice generated by $(h/d_h,h'/d_h)$. Restricting the longer coordinate to a fixed proportional interval of size $T$ allows at most
\[
 O(1+Td_h/M_h)=O(Td_h/M_h)
\]
pairs, since $H\ll T$. Dropping primality only enlarges the count. Multiply the two bounds and use $\sum_{0<|h|,|h'|\le H}1/M_h\ll H$ by shells of constant maximum. The sums over $g,f$ are harmonic, and there are $O(T)$ choices for $s$. This proves (R). It applies to the distinct-prime case only.

In the distinct-prime squared ratio this replaces $\min(RFH^2,V)$ by $HV/T$. At $V_0=RFHT$ the latter equals $RFH^2$. Therefore the normalized cost of short $V$ is bounded, up to subpowers, by
\[
 \frac{V}{V_0}\left(1+\frac{VK_0}{D_{\rm sp}}\right)
          (V_0/V)^\vartheta
 \ll 1+\frac{V_0K_0}{D_{\rm sp}} .
\]
Here $V\ll V_0$ and $\vartheta=7/32<1$. The same monotonicity in $K$ as before puts its maximum at $K_0$ up to the truncation factors. The distinct-prime entry of 3.3.5 then admits the exponent
\[
 D_0+U_0+(1-\rho)\vartheta u+(m_*)_++4\ell .                      \tag{R1}
\]
Nothing changes for the repeated prime or either zero term. There is no change to the $b$ triangle cost or to the modulus dependence allowed by (M).

For unweighted grouped slopes, put $\rho=1,\ell=0$. In the narrow and wide boxes $3t>.5$ and $m_*<0$ at the endpoints below. Thus (R1) is $p+d+6t-2+2u$. Its strict upper cutoffs from the two boxes are $12479/150000$ and $47/600$ respectively. These are **open** upper endpoints for this budget. The following closed test ranges keep fixed power margins, with $u\ge u_0>0$, all other restrictions unchanged.

| Case | Tested upper $u$ | Determinant zero | Zero frequency | Distinct squared | Repeated squared |
|---|---:|---:|---:|---:|---:|
| Narrow | $.082$ | $-25381/300000$ | $-9419/37500$ | $-179/75000$ | $-62681/150000$ |
| Wide | $.078$ | $-323/3750$ | $-7483/30000$ | $-1/1500$ | $-313/750$ |

For these tests $t>u$ still holds with room and $Q/B$ grows by a fixed power. Neither $f_*$ nor $h_*$ changes with $u$. The estimate on $b\mid f$ uses $u_0>0$ as before. The zero and repeated terms in the table use the old formulas on the enlarged $u$ intervals. Hence, conditional on the same analytic inputs, the reviewer calculation would yield the grouped estimate in these ranges.

At the open point 3.5 the resulting squared cost is still $8483/60000>0$ and the corresponding unsquared deficit is $8483/120000$. This differs from the older $68287/768000$ because the peak is now at $V_0$ rather than $BFH^2$. To assess 3.5.2, even a hypothetical gain of $B$ from merging the $b$ sum, followed by pointwise separation of the twist and termwise triangle estimates costing at least $B^{1/2-o(1)}$, would leave $10687/768000$ in the **older** unsquared budget. That numerical obstruction no longer follows from the lower bound on the separation cost alone with (R1). A merger still needs an admissible running-modulus weight, control of the changed spectral level, and control of the dependence of $\xi_b$ on $b$. No merger or uniform saving at $u=.150$ is proved here.

### Reproducible additional arithmetic

The vertices below also include $u=0$ merely for maximizing convex costs. The proof requires $u\ge u_0>0$.

~~~python
from fractions import Fraction as F
from itertools import product
for name,rad,dlo,dhi,tlo,thi,umax in [
    ('narrow','.00001','.500002','.500010','.16670','.16671','.082'),
    ('wide','.0005','.50005','.50030','.168','.1682','.078')]:
    corners=[]
    for p,d,t,u in product([F(1,3)-F(rad),F(1,3)+F(rad)],
                             map(F,[dlo,dhi]),map(F,[tlo,thi]),[0,F(umax)]):
        f=p-d+t
        h=p+d+t-1
        assert 0<f<F('.02') and 0<h<t and u<t and d-t>u
        m=2*p+t+u-1
        U0=max(0,F(1,2)-3*t-u)
        U1=max(0,F(1,2)-2*t-u)
        D0=p+d+6*t-2+2*u
        D1=2*p+2*d+4*t-3+2*u
        corners.append([m,u+f+2*h-p,D0+U0+max(0,m),D1+U1+max(0,m)])
    peak=[max(q) for q in zip(*corners)]
    assert max(peak)<0
    print(name, (2-F(1,3)-F(rad)-F(dhi)-6*F(thi))/2, *peak)
p,d,t,u=F(1,3),F('.50005'),F('.168'),F('.15')
D0=p+d+6*t-2+2*u
old=D0+F(7,32)*(1-p-d)
print('point',old/2,D0/2,(old-u)/2)
~~~

## Verification scope and extra stress tests

I replayed [3-check.py](3-check.py), SHA-256 095f1a7da74646bba907acb57e59c6ae9a4e05d5d4564fe470548e7838b63b10, with assertions enabled. It returned the displayed five-row table and integer endpoints, 13,336 accepted first lifts, 2,528 rejected differences and 215,932 second-transform classes. I checked the old statements from the local snapshot, including exact hashes for 18, 19, 32, 39, 41, 63, 66, and 76–80. No old formal proof or import was replayed.

The additional local test below independently compares the first lift against every residue, checks the second identity for arbitrary input tables by equality of the pairs of residue indices, and verifies the integral lattice spacing in (R). It returned 2,336 first cases, including 287 with a common factor of $a,j$, 1,211 with $N\le0$, and 6 with $f=0$. There were 1,269 second cases and 48,838 nonzero determinant fibers. These finite tests supplement the mathematical checks and do not evaluate an infinite spectral sum.

~~~python
from random import Random
from math import gcd,prod
from collections import Counter
from itertools import product
r=Random(991405)
summ=Counter()
for _ in range(130000):
 a,b,D,j,i,s,n=(r.randrange(1,h) for h in [9,12,5,8,8,9,45])
 N=r.randrange(-15,16); f=r.randrange(-4,5)
 q0=a*D;q=q0*j
 y=n-q*f
 if y<=0 or any(gcd(x,y)>1 for x,y in [(i,s),(b,q*i*s),(j,D*i*s),(n,y),(n,q*i),(y,q*s),(f,b)]): continue
 l=pow(s,-1,b)+r.randrange(-4,5)*b
 z=y-n*s*l;c=b*n*s;A=N*(b-a)
 U=(A*f*pow(z*i,-1,c))%c+r.randrange(-3,4)*c
 V=(N*pow(c*D*i,-1,j))%j+r.randrange(-3,4)*j
 mu,rr=divmod(A+q*i*U+q0*i*c*V,b*n); assert rr==0
 W=q*i*s
 R=[x for x in range(W) if (n*x-N)%(a*j)==(y*x-N)%(a*j)==(b*n*x-A)%(q0*i)==(b*y*x-A)%(q0*s)==0]
 assert R==[mu%W],(a,b,D,j,i,s,n,N,f,R,mu)
 summ['first']+=1;summ['j shares a']+=gcd(j,a)>1;summ['A nonunit']+=gcd(A,W)>1;summ['N nonpositive']+=N<=0;summ['f zero']+=f==0;summ['negative sign']+=z<0
for J,b,n,s in product(range(1,9),range(1,10),range(1,10),range(1,8)):
 c=b*n*s
 if gcd(J,c)>1 or gcd(b,s)>1: continue
 w=pow(s,-1,J*b)
 l=pow(s,-1,b)-b
 U={((y-n*s*l)%c,y) for y in range(n%J,J*c,J) if gcd(y-n*s*l,c)==1}
 V={((J*v)%c,(J*v+n*s*w)%(J*c)) for v in range(c) if gcd(v,c)==1}
 assert U==V
 summ['second']+=1;summ['second terms']+=len(V)
for T in [12,19,35]:
 for H in [2,4,5]:
  for h,k in product([v for v in range(-H,H+1) if v],repeat=2):
   d=gcd(h,k);M=max(abs(h),abs(k))
   counts=Counter(h*j-k*i for i,j in product(range(T+1,2*T+1),repeat=2))
   for delta,c in counts.items():
    if not delta:continue
    assert delta%d==0 and M*(c-1)<=T*d
    summ['determinants']+=1
print(summ)
~~~
