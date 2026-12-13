# R64 · One adaptive low erasure at the sharp residue scales

**Paper deduction.** Deep input as in [R57 §2](../../round57/correlation/interlaced.md): the *printed* second estimate of [Hughes v1, Theorems 12 and 36](https://arxiv.org/html/2612.15815v1#S10). Other inputs are classical prime estimates and the local positive-model calculations linked below. No arbitrary tensor extension is needed. The result concerns information loss from factor records. It is not an estimate for the intact pair, or for a prescribed deleted factor, and not a proof about twin primes.

## 1. Protocol and conclusions

Keep [R62 deterministic §1](../../round62/correlation/deterministic.md), restricted to \(0<\alpha<\theta<1/2\). In particular
\[
 L=\log X,\quad \ell=\log L,\quad W=\log U=L^\alpha,\quad
 V=\log Z=L^\theta,\quad \epsilon=W/V=e^{-s},\quad \delta=H/X\in[L^{-\beta},1].
\]
A uniform prime \(p\in(X,X+H]\) in any reduced class \(a\bmod m,\ m\le L^\tau\) gives \(n=p-h=BCT\) for fixed \(h\ne0\), the three factors containing exactly the primes in \([2,U],(U,Z],(Z,\infty)\), respectively, with all multiplicities. Write \(J=\Omega(C)\). The parameters \(\beta,\tau\ge0\) are fixed. On the independent side draw \(B_*\) with the local law in [R56 §1](../../round56/lead/exterior.md), and an ordinary uniform integer N in \(\mathcal J=(X-h,X+H-h]\).

Use the parameters of R57 §2: \(P=200(1+\beta+\tau)\), Hughes accuracy \(4P\), \(\theta<\vartheta<1/2\), \(0<\kappa<\min(\vartheta,(1-2\vartheta)/3)\), fixed tag count K, cutoff \(w=L^{B_2}\) with \(B_2\) sufficiently large depending on these data, then \(F>C_\flat+B_2+100P\). Use the low bands of [R63 one-low](../../round63/correlation/one-low.md):
\[
 P_i=L^{F16^{i-1}},\quad
 \mathcal T_i=(P_i,2^{\lfloor\log_2P_i\rfloor}P_i],\quad
 1\le i\le M,\quad 2\log P_M\le L^\sigma
\]
with M maximal and \(0<\sigma<\min(\alpha/2,1/8,1/(2K))\) fixed. Thus \(M\sim\sigma\ell/\log16\). Slot i is active if it contains exactly one prime factor, counting multiplicity. Let S be the active indices.

* For \(|S|<M/10\), flag failure and give B intact. Otherwise erase exactly one active prime, giving its index i, its dyad inside \(\mathcal T_i\), and the entire remaining integer \(B^-\). In both cases give **all of T**. On failure put \(B^-=B\). Call this visible record R.
* The real selector may use **the full input n**, including J, and may be designed using the law for the given parameters. It need not be efficient. The reference record \(R_*\) uses \(B_*,T(N)\), with the *uniform* active-index selector on success. The two policies are not required to be the same. No random seed or further dependent data are disclosed.

There exists a deterministic real selector such that simultaneously for \(d=2,3,4\), with \(U_d\) independent uniform modulo d, the following hold. Write
\[
 D_d^*={\rm TV}((R,J\bmod d),(R_*,U_d)),\qquad
 D_d^{\rm own}={\rm TV}((R,J\bmod d),\mathcal L(R)\otimes U_d).
\]
The second cost needs **no independent erasure policy**. With \(a_0=e^{-\gamma}\), \(\omega\) Buchstab's function, and \(b_{j,d}\) from [R60b (1)](../../round60/correlation/two-three.md), we have
\[
\begin{aligned}
 D_4^*,\ D_4^{\rm own}
   &=\frac{2}{\pi|\Gamma(i)|}s\epsilon+O(\epsilon),\\
 D_d^*&=(c_d+o(1))\epsilon,\quad
 c_d=1+\tfrac12a_0^2+\sum_{j\bmod d}\int_1^\infty (b_{j,d}(u)-a_0/d)_+\,du,\\
 D_d^{\rm own}&=(b_d+o(1))\epsilon,\quad
 b_d=1-1/d+\sum_{j\bmod d}\int_1^\infty (b_{j,d}(u)-\omega(u)/d)_+\,du
                   \qquad(d=2,3).
\end{aligned}                                                        \tag{1}
\]
Here \(c_2=1+a_0+a_0^2/2,\ b_2=1\). The own costs are minimal at the displayed orders among **all** these selectors, including randomized ones. Consequently the best parity guesser against the constructed record has success \(1/2+\epsilon+o(\epsilon)\). The result does not claim optimality among policies that reveal other kinds of information.

## 2. Two different uses of Hughes

Put \(g=(a-h,m),\ m'=m/g,\ G(v)=v/\varphi(v)\). Use measures on n with the common factor \(\varphi(m)/H\), interval \(\mathcal J\), class \(a-h\bmod m\), and respective weights
\[
  \Phi(n+h)=1_{n+h\ {\rm prime}}\log(n+h),\qquad
  \Lambda_w(n+h)=1_{P^-(n+h)>w}\prod_{l\le w}G(l)
\]
(l denotes a prime). Call these measures true and model. Conversion to uniform primes costs \(O(1/L)=o(\epsilon)\) at the end by Siegel–Walfisz. Work with \(J>0\) and \(t=T\ge\sqrt X\). The smaller T tail has arbitrarily high fixed log savings by Rankin applied to the smooth part \(BC\): use exponent \(1/V\) on its divisors, the multiple count \(O(X/v)\) up to \(3X\), and \(\prod_{l\le Z}(1-l^{-1+1/V})^{-1}\ll V\).

For the finite base measure use
\[
   \mu(b,t)=\pi'_b w_t,\quad
   w_t=\frac{\prod_{l\le Z}G(l)}{Vt}
          1_{\{\sqrt X\le t\le3X,\ P^-(t)>Z\}} .
\]
Here \(\pi'_b\) uses \(B_*\) with ordinary geometric exponents at \(w<l\le U\); its absolute difference from \(\pi_b=\Pr(B_*=b)\) totals \(O(1/w)\). This measure, of total mass \(O(L)\), dominates both tables and is uniform up to fixed factors on the reciprocal scale:
\[
                   \pi'_b\gg_h\frac{gG(m')}{bW}                       \tag{2}
\]
on the support. Indeed at \(l^e\Vert m\), with \(i=v_l(g)\), the local ratio to the geometric law on the support is \(l^iG(l)\) for \(i<e\), \(l^e\) otherwise. Away from m the lower ratios at \(l>2\) are at least \(1-1/(l-1)^2\), and at 2 the estimate holds on the allowed exponents. For the true and model laws the support restrictions follow from avoiding the primes through w in \(n+h\).

For each \(j\bmod 12\) denote by \(f_j,g_j\) the densities on \(\mu\) of the true and model \((B,T)\) tables restricted to \(J>0,\ J\equiv j\bmod12\). Thus \(\|f_j\|_\infty+\|g_j\|_\infty\ll L^{3+\tau+\beta}\), by the crude count \(3X/(bt)\) of possible C. Let \(\mathcal F\) be the high failure in R57 §2: in each color modulo four of the complete bands \((\exp(2^iF\ell),\exp(2^{i+1}F\ell)]\) wholly in \((U,Z]\), fewer than K bands have a prime divisor of C. Let \(D_j\) be the density of the true minus model difference restricted further to \(\mathcal F\), not the restriction of \(f_j-g_j\) to an observed event. Then
\[
             f_j-g_j=D_j+e_j,\qquad \|e_j\|_1\ll L^{-P/3}.           \tag{3}
\]
Indeed the successful part uses exactly R57 §2: test any sign on \((B,T,J)\), extract one prime from each of the first K occupied bands of the first successful color, and absorb all earlier rejection tests and inverse multiplicities on the remaining factor. The high square errors cost \(O(L^{1+\tau+\beta}/U)\).

Block the base by t, S, all active dyads, and the remaining b after removing **all** active factors. Conditional on a block, the active primes are independent with harmonic weights inside their dyads. Write \(E_i\) for averaging the i-th active prime and \(E_I\) for their product over I. We also have
\[
         \|E_I D_j\|_1\ll L^{-P/3},\quad
         \|E_I D_j\|_2^2\ll L^{-P/4}\qquad (|I|=K),                 \tag{4}
\]
on blocks with \(I\subset S\). In the dual sum fix only the K selected low dyads, \(O_K(L^{\sigma K})\) possibilities. Write n as the product of their K primes times v. The latter determines all other primes, all remaining blocks' conditions, the emptiness of these K bands after extraction, and **C itself**, hence j and the high failure. Thus an arbitrary sign on the retained coordinates is a coefficient on v. Apply the same printed estimate as for (3), now on the low bands with single-prime dyad coefficients, splitting the congruence by characters and using the half-integer Perron cut as there. The dyad expense fits the log surplus. This proves the first inequality in (4); contraction of the pointwise bound gives the second. In particular no product structure is demanded of the dual sign on *unselected* coordinates.

Two inexpensive exceptional sets will be used. Under either law the mass of
\[
   \mathcal F\cap\big(\{|S|<M/10\}\cup\{J>\sqrt{s}/4\}\big)
                    \quad\text{is }o(\epsilon).                     \tag{5}
\]
Indeed the simultaneous exponent list on the low and high bands, including the two possible high boundary pieces, may be replaced by independent Poisson variables of means \(1/l\) at absolute error \(O(L^{-5})\), as in [R62 §2](../../round62/correlation/deterministic.md) by factorial truncation, BV and the square tail above \(L^F\). Low activations then have probabilities \((\log2)/2+o(1)\) and fail the threshold with probability \(O(e^{-cM})\). On high failure the occupied set lies in at most \(A=4K+2\) bands, each of bounded harmonic mass. The Poisson cost at count k is \(\ll_K\epsilon(1+s)^A C_K^k/k!\), proving (5) by independence for the first event and a factorial tail for the second.

## 3. A localized second moment before any low deletion

Use \(y=\log(X/(bt))/W\), and \(\bar y\) defined by replacing every active log prime by its dyad's log midpoint. The latter is constant on a block and
\(|y-\bar y|\ll M/W\). For nonempty C actually present, \(|y-\log C/W|\ll 1/W\). Let \(\mathcal A_r\) consist of blocks with \(e^r\le\bar y<e^{r+1}\), \(r=0,1,\ldots\), adding \([1/2,1)\) to the first. These cover the support in question. We claim
\[
 \mu(\mathcal A_r)\ll\epsilon e^r,\qquad
 \int_{\mathcal A_r}|D_j|^2d\mu
 \ll \epsilon e^{-r}(1+r)^{2A}+L^{-P}.                              \tag{6}
\]
The mass bound follows from [R58 (5)](../../round58/correlation/exact-count.md) for \(x_t=\log(X/t)/V\) in the enlarged interval of length \(O(\epsilon e^r)\) at each b. Here and below the estimate holds on the finite t range of that quadrature. The second estimate requires the **same C-free integer** for both factors in the square.

Use the square inequality on the two nonnegative laws and write \(q=bt\); each q occurs for at most one pair. By (2) the required bound reduces to the two sums with \(\Psi=\Phi,\Lambda_w\)
\[
  \frac{\varphi(m)^2 W}{gG(m')H^2}
  \sum_{c,c'}\sum_q q\,\Psi(qc+h)\Psi(qc'+h),                       \tag{7}
\]
where c and \(c'\) are nonempty C values satisfying \(\mathcal F\),
\(\log c,\log c'\asymp W e^r,\ c,c'\le3\sqrt X\). Both \(qc,qc'\) lie in \(\mathcal J\) in the prescribed class and q has no prime in \((U,Z]\). The diagonal is \(O(L^{O(1)}/U)\) using \(\Psi\ll L\) and \(\sum_{c>U}c^{-2}\ll1/U\). Off it, \(c'\asymp c,\ |c'-c|\ll\delta c,\ c'\equiv c\bmod m'\) since \((q,m)=g\).

For such distinct values the inner sum is
\[
 \ll_h (X/c)^2 \frac{\delta}{m}\,G(m)^2\,\epsilon\,G_{(m)}(c-c'),
 \qquad G_{(m)}(u)=\prod_{l\mid u,\ l\nmid m}G(l).                 \tag{8}
\]
Indeed q is in one class modulo m, in a progression of enlarged length \(Y\asymp\delta X/(cm)\gg X^{.4}\) in progression units. Sieve \(qc+h,qc'+h\) up to \(Y^{1/100}\) for true primes or w for the model; also sieve q on \((U,Z]\) **in either case**. Skip primes dividing \(6hcc'm\). Otherwise the two affine roots are distinct unless \(l\mid c-c'\), and the zero root is separate. The number of roots is at most three, with all sieving primes \(\le Y^{1/100}\). As in [R62 (6)](../../round62/repository/two-erased.md), Selberg support \(Y^{1/8}\) suffices: the normalized full multiplicative denominator has expected log product at most \(3(\log Y)/100+O(1)\) by Mertens, so truncation retains a constant fraction. The floor errors are \(Y^{1/4+o(1)}\) by the divisor bound on the quadratic coefficients and CRT root counts. The product is bounded by the two usual one-root factors and the additional \(\prod_{U<l\le Z}(1-1/l)\ll\epsilon\). Coalescing roots cost one \(G(l)\) each up to a bounded product of \(1+O(l^{-2})\). Primes of m never cost the third root, and \(G(cc')=1+o(1)\) uniformly since their primes exceed U. The size of \(\Psi\) absorbs against the first two factors. This proves (8).

It remains to bound
\[
 \sum_c\frac1c
 \sum_{\substack{c'\ne c,\ c'\asymp c,\ |c'-c|\ll\delta c\\ c'\equiv c\ (m')}}
               \frac{G_{(m)}(c-c')}{c'}
 \ll \frac{\delta(1+r)^{2A}}{\varphi(m') W e^r},                     \tag{9}
\]
retaining the restrictions on c and \(c'\). Each uses at most A bands among \(O(1+r)\) possible since its log size is \(O(W e^r)\). Over one such band selection the reciprocal mass of all supported integers, even weighted by \(1+\Omega\), is \(O_K(1)\) by the Euler product and first moment. This pays the outer c sum.

For the inner sum write \(c'=v l\) with l its largest prime. Thus \(Y'=c/v\asymp l>U\) up to a fixed factor and
\(\log Y'\gg W e^r/(1+\Omega(v))\). Expand \(G_{(m)}(u)\) into \(1/\varphi(d)\) on squarefree divisors prime to m. The tail \(d>U^{1/5}\) is \(O_N(L^{-N})\) for any fixed N, uniformly for \(1\le |u|\le 3X\): the Rankin bound is
\[
 U^{-1/(5\ell)}\prod_{l\mid u}(1+l^{1/\ell}/(l-1))
 \le U^{-1/(5\ell)}\exp(O(\ell)),
\]
splitting at \(L^2\). This tail is harmless even in (9), by the same reciprocal bound and \(W e^r=O(L)\) on nonempty slabs. For smaller d we have \((cv,dm')=1\). The prime l is in one reduced class modulo \(dm'\) in an interval of length \(O(\delta Y')\); the enlarged length divided by this modulus is at least \((Y')^{1/2}\). Brun–Titchmarsh bounds the sum of \(1/l\) by
\(O(\delta/(\varphi(d)\varphi(m')\log Y'))\). Use \(\sum_d1/\varphi(d)^2<\infty\) and pay the v sum with weight \((1+\Omega(v))/v\). This proves (9); in (7)–(8) the remaining arithmetic multiplier is exactly
\(\varphi(m)^2 G(m)^2/(mgG(m')\varphi(m'))=1\), proving (6).

## 4. A positive selector

We prove that, on nonempty C, the selected true table including \(j\bmod12\) is within **absolute mass** \(o(\epsilon)\) of the *uniformly* erased positive model on nonempty C. For \(|S|<M/10\) this follows from (3),(5). Use uniform deletion on slabs with \(r>s+\frac12\log(1+s)+1\); there \(J>\sqrt{s}/4\) since \(\log C/W\le J/\epsilon\), so (3),(5) again suffice.

On each remaining success block put \(N_S=|S|\), \(P_S=N_S^{-1}\sum_{i\in S} E_i\). Suppress j temporarily and write \(F_1=f_j,\ G_1=g_j,\ D=D_j,\ e=e_j\). In the orthogonal product decomposition of D, \(P_S\) acts by \(k/N_S\) on a component constant in k coordinates and mean-zero in each other coordinate. Write \(D=D_0+D_1\) according as \(k\ge K\) or \(k<K\). The product projections (4) imply
\[
 \|D_0\|_2^2\le\sum_{|I|=K}\|E_I D\|_2^2\ll L^{-P/5},\qquad
 \|D_0\|_1=o(\epsilon).                                               \tag{10}
\]
The latter follows from the total base mass. Projection in the i-th coordinate is exactly the marginalization after disclosing i and deleting its prime: all block data are recovered from the retained product, i and its dyad.

Use uniform deletion also for \(0\le r\le R=\lfloor\log(2+s)\rfloor\). The integrated average residual from \(D_1\) on slab r is at most
\[
 \int_{\mathcal A_r}\frac1{N_S}\sum_i |E_iD_1|d\mu
 \le\sqrt{\mu(\mathcal A_r)\,\frac{10K}{M}\int_{\mathcal A_r}|D|^2d\mu},
\]
integrating only over success blocks. This uses \(N_S^{-1}\sum_i\|E_iD_1\|_2^2
=\langle D_1,P_SD_1\rangle\) on each block. By (6) the sum is \(O_K(\epsilon(1+R)^{A+1}/\sqrt M)+o(\epsilon)=o(\epsilon)\). The \(e,D_0\) terms are negligible by contraction.

For the intervening slabs set \(\psi=(I-P_S)^{-1}D_1\) in its own component space, of inverse norm at most two for large X. The proposed i-th density, with factor \(1/N_S\) not yet included, is
\[
     \theta_i=F_1+P_S\psi-E_i\psi
             =G_1+e+D_0+\psi-E_i\psi .                              \tag{11}
\]
Its average over i is \(F_1\), while \(E_i(\theta_i-G_1)=E_i(e+D_0)\). To make this a genuine policy it remains to pay for negative values.

Here are the lower floors used for clipping. For \(x_t=\log(X/t)/V\), \(r_b=\log b/W\), let
\(A_{j,12,\epsilon}(x)\) be the density of the positive part \(x>0\) of the Poisson sum on \((\epsilon,1]\) of intensity \(dy/y\), restricted to counts \(j\bmod12\). The **model-only** approximation is
\[
 \int|G_1-A_{j,12,\epsilon}(x_t-\epsilon r_b)|\,d\mu=o(\epsilon).
                                                                        \tag{12}
\]
Indeed [R60b (5)](../../round60/correlation/two-three.md) holds here before any simplification specific to roots of order 2,3,4. Equivalently use [R58 §§2–3](../../round58/correlation/exact-count.md) on nonempty C only, retaining the log b shift and inserting \(1_{k\equiv j(12)}\) in its highest-band marking. The sum of density variations \(O(1+s)\) suffices for removing the interval-origin shift at cost \(O((1+s)/V)=o(\epsilon)\). Replacing \(\pi\) by \(\pi'\) costs at most \(O((1+L)^2/w)\).

For \(R<r<s-2\), \(A_{j,12,\epsilon}(\epsilon y)\) is bounded below by an absolute \(a>0\). Indeed \(y\to\infty,\ \epsilon y<1\) and this is \(b_{j,12}(y)\to a_0/12\). To verify the limit use \(H_z=1\) on \([0,1]\), \(uH_z'(u)=zH_z(u-1)\) above 1, as in [R60a §3](../../round60/correlation/half-information.md). For \(z=1\) its derivative tends to \(a_0\) by Buchstab's estimate. For a nontrivial twelfth root, \(|H'_z|\le H'_1\le1\); integrating \((u^{-z}H_z)'=zu^{-1-z}(H_z(u-1)-H_z(u))\) gives \(H_z=O(u^{\max(0,\Re z)}\log(2u))\), so \(H'_z=o(1)\). Fourier inversion proves the limit. The same positive floor works for \(s-2\le r\le s+\frac12\log(1+s)+1\) as long as \(\epsilon y\le1\). Beyond 1 use the point-marking inequality
\[
 x A_{j,12,\epsilon}(x)\ge
       \int_{1/4}^{1/2} A_{j-1,12,\epsilon}(x-v)\,dv .
\]
Starting with \(1/2\le x\le1\), propagate an all-residue floor in steps of \(1/4\), up to \(x\ll\sqrt{1+s}\). This gives a floor \(a_r=\exp[-O(\sqrt{1+s}\log(2+s))]\) there; take \(a_r=a\) on the earlier slabs. Densities may use the indicated point-marking versions at discontinuities.

Pointwise
\[
 (-\theta_i)_+\le |e|+|D_0|+(a_r-G_1)_+
                              +|\psi-E_i\psi|^2/(4a_r).
\]
The third term integrates to \(o(\epsilon)\) over the union by (12). The averaged last term costs \(O(\int_{\mathcal A_r}|D|^2/a_r)\) on the slab. Its sum is \(o(\epsilon)\) by (6): up to \(s-2\) use the summable tail from \(r>R\), then \(e^{-r}/a_r\le e^{-s+o(s)}\). Replace each \(\theta_i\) by its positive part and multiply all at that input by the common factor making their average \(F_1\) (all zero when \(F_1=0\)). The averaged absolute cost is exactly twice the averaged negative mass. Thus the resulting densities divided by \(N_S F_1\) where \(F_1>0\) are probabilities, and projecting to the visible data proves the claim after summing over j. No signed density remains.

Finally choose the index independently at each true n using these probabilities, and then freeze the resulting lookup table. On \(J>0\) there are at most \((X/U)L^{O(1)}\) possible outputs including j: the retained product is \(\le3X/U\), splits uniquely into its low and high parts, and there are \(L^{O(1)}\) receipts. Each n has mass \(L^{O(1)}/X\) at most. By summing variances and applying Cauchy–Schwarz the expected absolute fluctuation of the output table is \(O(L^{O(1)}/\sqrt U)=o(\epsilon)\). Some deterministic choice therefore gives the same comparison. On \(J=0\) choose any eligible index if successful; nothing here identifies its detailed row law.

## 5. Cost calculation and the intrinsic lower bound

The observed value \(y'=\log(X/(B^-T))/W\) is within \(O(L^\sigma/W)\) of both \(\log C/W\) and y on the true law; take \(B^-=B\) on failure. Thus the empty count has a disjoint visible region \(y'<1/2\), of true mass \(\epsilon+o(\epsilon)\) by the classical full small-prime list calculation. Its contribution to the own positive discrepancy is exactly \(1-1/d\) times that mass. For the independent comparison the actual empty rows are in the much thinner range \(|y'|\ll L^\sigma/W\) having reference mass \(o(\epsilon)\), by [R60b (4)](../../round60/correlation/two-three.md) and t quadrature. Hence the empty part contributes \(\epsilon+o(\epsilon)\) to \(D_d^*\).

On \(J>0\) we have compared the output table with the uniformly erased model up to \(o(\epsilon)\). Marginalization multiplies this error by at most one; subtraction of the own comparison costs at most another copy. For the independent side use \(\pi'_b w_t f(x_t)\), with f the limiting Dickman probability density, at the same error by R60b (4). Both calculations can now be performed **before** uniform erasure: for each of the d residue densities in (12), replace the log of the deleted prime by the log midpoint of its disclosed dyad. This costs \(O((1+s)/V)+o(\epsilon)=o(\epsilon)\) in total by bounded variation and quadrature, first fixing b and the chosen index, then averaging. The modified density is constant on the erased fibers; \(f(x_t)\) does not change. Undo the replacement after taking positive parts. Thus the independent comparison gives exactly R60b (7) up to \(o(\epsilon)\); the evaluation in R62 §3 gives \(D_d^*\) in (1).

For the own comparison, the nonempty contribution up to \(o(\epsilon)\) is simply
\[
 \sum_{j\bmod d}\int_0^\infty
        (A_{j,d,\epsilon}(x)-g_{1,\epsilon}(x)/d)_+\,dx,             \tag{13}
\]
where \(g_{z,\epsilon}\) denotes the density on \(x>0\) with point-count weight \(z^{J_s}\) as in R60a. Quadrature precedes integration and the common \(\epsilon r_b\) shift translates out; the missing upper tails cost \(o(\epsilon)\) by the exponential moment of the sum and R60b (6). For \(d=2,3\) the nontrivial modes have absolute integral \(o(\epsilon)\) on \(x>1\) and integrable profiles \(H'_z(x/\epsilon)\) below 1 by R60b §3. This gives \(b_d\) in (1), since \(H'_1=\omega\) there. For \(d=2\), \(H'_{-1}=\rho'\le0\) of integral −1, so (13) gives \(\epsilon/2+o(\epsilon)\). For \(d=4\) only the two modes at \(\pm i\) contribute above order \(\epsilon\), with lower profile
\[
        H'_i(u)=e^{-i\gamma}u^{i-1}/\Gamma(i)+O(u^{-2})
\]
and upper tail \(O(\epsilon)\) in absolute integral by R60a and [R59b §2](../../round59/correlation/low-scales.md). Summing positive parts gives one half the sum of absolute sine and cosine times \(\epsilon\,du/(u|\Gamma(i)|)\) up to integrated \(O(\epsilon)\). The mean over \(\log u\) gives the first line of (1).

To see minimality of the own costs, **every** selector leaves \(y'\) with the same worst-case precision \(O(L^\sigma/W)\). The classical full small-prime list comparison, followed by Mertens with arbitrary fixed log accuracy at the lower endpoint U, gives the true \((\log C/W,J\bmod d)\) probabilities on any interval to error \(O_N(L^{-N})+O(1/L)\) against the stated Poisson law (the last error is a *single* log-weight conversion). For the Poisson comparison one may replace the prime-log intensity in successive coordinates of the iid expansion: after fixing the others the event is an interval, and summing the factorial series costs only a fixed log power. On the positive half-line the scaled density is bounded by \(\epsilon\) by point marking. Thus the uncertainty in each interval boundary away from the atom costs \(o(\epsilon)\), even for \(O(1+s)\) boundaries together. For \(d=2,3\), test the visible empty region and finite unions of residue-dependent intervals approximating the positive sets of \(b_{j,d}-\omega/d\) on a fixed compact subinterval of \([1,\infty)\), subtracting at each point the uniform-residue mean of the event. Let that compact increase and the approximation error decrease. This gives the matching lower limits by integrability. For \(d=4\) take the positive regions of the leading sine and cosine on \(2\le y'\le1/\epsilon\), separately for each residue. There are \(O(1+s)\) boundaries, and the discarded terms have cost \(O(\epsilon)\). This gives the required lower bound even if the policy is randomized or uses additional private information.

The low erasure serves only to control the joint table on its **original discrete output space**. No such step can be reversed by citing a small relative uncertainty in the sizes.
