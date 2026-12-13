# R62 · Exact residue costs with full T and deterministic sparse erasure below U

**Inputs and scope.** A paper deduction from the **printed** second estimate of [Hughes v1, Theorems 12 and 36](https://arxiv.org/html/2612.15815v1#S10), [R57 interlaced](../../round57/correlation/interlaced.md), the positive-model parts of [R60a](../../round60/correlation/half-information.md) and [R60b](../../round60/correlation/two-three.md), and classical prime estimates. No proof-level extension of Hughes and no random choice of a slot are used. This does not cover the intact two-table upper bound, or the fixed-gap problem.

## 1. Statements

Keep [R57 §1](../../round57/correlation/interlaced.md) with the whole hidden interval, now for
\[
  0<\alpha<\theta<1,\qquad \theta-\alpha<1/2.
\]
Thus for fixed nonzero integer h the sample is a uniform prime \(p\in(X,X+H],\ p\equiv a\bmod m,\ (a,m)=1,\ X/L^\beta\le H\le X,\ m\le L^\tau\), with fixed nonnegative \(\beta,\tau\), \(L=\log X,\ell=\log L\). Write
\[
 n=p-h=BCT,\quad W=\log U=L^\alpha,\quad V=\log Z=L^\theta,
 \quad \epsilon=W/V=e^{-s},\quad J=\Omega(C).
\]
The three parts contain respectively all prime powers with underlying primes \(\le U,\ (U,Z],\ >Z\). Let \(B_*\) have the local law in [R56 §1](../../round56/lead/exterior.md), N be uniform on the integers in \(\mathcal J=(X-h,X+H-h]\), and \(U_d\) be uniform on residues modulo d; the three are independent.

There is an explicit deterministic record \(\mathcal E(B)\) defined below which on success erases exactly K low prime identities and retains the entire remainder with multiplicities. On failure it retains B intact. K is sufficiently large and fixed. It also reveals the slots and can reveal a prescribed \(L^{o(1)}\)-valued label of each missing prime. For each fixed \(\eta>0\), with probability at least \(1-\eta\) under either law for all sufficiently large X, the product erased is \(\le L^{C_\eta}\) for some constant \(C_\eta\); failure counts as product 1. In particular the typical missing length is \(O_\eta(\ell)\) bits. Uniformly, the worst-case missing log size is \(o(W)\); if \(\theta<1/2\) it is \(O_K(\ell^{4K+5})\).

Define
\[
 D_d^-=\mathrm{TV}\big((\mathcal E(B),T,J\bmod d),(\mathcal E(B_*),T(N),U_d)\big),
 \qquad
 D_d^T=\mathrm{TV}\big((T,J\bmod d),(T(N),U_d)\big).
\]
Here both include **all bits of the integer T**. With the constants \(c_d\) of [R60b (1)](../../round60/correlation/two-three.md),
\[
 \begin{aligned}
 D_4^- =\frac{2s\epsilon}{\pi|\Gamma(i)|}+O(\epsilon),&\qquad
 D_4^T =\frac{2s\epsilon}{\pi|\Gamma(i)|}+O(\epsilon),\\
 D_d^-=(c_d+o(1))\epsilon,&\qquad
 D_d^T=(c_d^T+o(1))\epsilon\quad(d=2,3),\\
 c_2=1+e^{-\gamma}+\tfrac12 e^{-2\gamma},&\qquad
 c_2^T=2e^{-\gamma}(\sqrt e-1).
 \end{aligned}                                                     \tag{1}
\]
For d=3 see (7) for a convergent integral. Optimal success in predicting \((-1)^J\) is \(1/2+\epsilon+o(\epsilon)\) with the erased record and \(1/2+c_2^T\epsilon+o(\epsilon)\) with T alone. For the latter a rule attaining the leading term guesses even for \(\log(X/T)<\sqrt e\log U\), odd otherwise.

## 2. Deterministic slots and transfer below the empty-window cost

Use four colors as in R57 §2. The following choices give strict slack.

* For \(\theta<1/2\), use all complete bands inside \((U,Z]\) on the high side. Use only the first \(M=\lceil(4K+4)\log_2\ell\rceil\) bands on the low side.
* For \(\theta\ge1/2\), choose \(\theta-\alpha<\lambda<1/2\), avoiding equality with \(\alpha\). Use complete bands on either side of U up to \(\exp(L^\lambda)\). When \(\lambda>\alpha\), also shorten the low side to end at \(\exp(L^{\alpha-\delta})\) with any fixed \(0<\delta<\min(\alpha,\lambda-(\theta-\alpha))\). When \(\lambda<\alpha\) set \(\delta=0\). Skip bands crossing any endpoint. There are no high bands if \(\lambda<\alpha\).

In the first case take \(\theta<\vartheta<1/2\), in the second \(\lambda<\vartheta<1/2\). All other fixed parameters \(P,\kappa,K,B_2,F_0\), in that order apart from the independent choice of \(\kappa\), are as in R57 §2: \(P=200(1+\beta+\tau)\), Hughes precision \(4P\), \(w=L^{B_2}\), and \(F_0>C_\flat+B_2+20\). Enlarge \(B_2\) before \(F_0\) if needed for the positive-model estimates below. The bands are \((e^{W_i},e^{2W_i}]\), \(W_i=2^i F_0\ell,\ i\ge0\), colored modulo four, so same-color starts advance by 16. The first case has all M low bands below U eventually.

Subdivide each used band into \(\lceil\ell^2\rceil\) equal intervals in log size. Activate a band if at least one of its subintervals contains exactly one prime factor **with multiplicity**. On the low side choose the first color with K active bands, the first K such indices therein, and in each the first subinterval containing exactly one prime factor. Erase those K primes, one per chosen band, disclosing their interval names and optionally one of the labels above (fixed as a function of that prime and slot, possibly X-dependent). Output the product \(B^-\) left, with the names and labels. If the low selection fails, flag this and output B itself, \(B^-=B\). This procedure is a function of B alone. The same deterministic selection on the high side is used in the proof only, **not** disclosed.

Write \(\Phi(p)=(\log p)1_{p\ {\rm prime}}\), and take \(\mu_w\) on the same n and progression with weight \(\varphi(m)\Lambda_w(n+h)/H\), as in R57. For every bounded test of absolute value at most one on the observed record and the **entire count**,
\[
 \mathbb E F(\mathcal E(B),T,J)
   =\int F(\mathcal E(B),T,J)\,d\mu_w+o(\epsilon).                  \tag{2}
\]
To prove this, whenever the low side succeeds, apply Hughes with the product of its K erased primes. When it fails but the high side succeeds, use the K high primes instead. For a fixed list of slots and subintervals, put \(n=cv\) with c their extracted product. On the complementary v test every skipped activation, including earlier colors, the emptiness of each chosen subinterval after extraction, and the lack of an earlier singleton in each chosen band. These tests characterize the choice exactly, even for a repeated prime elsewhere. In the low case \(B^-=B(v),\,T=T(v),\,J=J(v)\), and after fixing the labels the test depends only on v. In the high case the low failure is read from v, \(B=B(v),\,T=T(v),\,J=J(v)+K\). Membership in the chosen subintervals and label conditions are single-prime coefficients. The list, subinterval and label cost together is \(L^{o(1)}\), since K is fixed. Apply precisely R57 §2 to \(\Lambda-\Lambda_w\), with characters costing at most m and the half-integer Perron cutoff \(O(L)\); removing higher prime powers and normalizing as there gives \(O(L^{-10})\) here for the difference of the two log-weighted successful-selection parts. Converting from \(\Phi\) to uniform primes costs \(O(1/L)=o(\epsilon)\).

For the simultaneous failure cost, the joint list of divisibility indicators above \(L^{F_0}\) and through the used bands, under either measure, differs by \(O(L^{-5})\) in absolute mass from independent indicators of probabilities \(1/p'\) at those primes \(p'\), with repetitions negligible. Indeed use the list interpolation of [R59 conditional §2](../../round59/lead/conditional.md) just on these primes. The joint inclusion of a squarefree product v of at most \(C\ell\) hits has main probability \(1/\varphi(v)\) under log-prime weight, \(1/v\) in the model, since \(v\) is prime to \(mh\) and supported above w. The combined modulus \(mv=X^{o(1)}\) identifies v. Thus maximal prime BV pays arbitrary fixed log savings after the \(2^{C\ell}\) coefficient cost. In the model use adjacent Bonferroni orders \(O(\ell)\) through w; floor costs are \(X^{-1+o(1)}\) in total. Since the reciprocal sum is \(O(\ell)\), the factorial remainder with the same coefficient bound is \(O(L^{-10})\) for C large. The repeated-prime and probability-replacement errors are \(O(L^{1+\beta+\tau-F_0})\) by the multiple count and \(\sum_{j>L^{F_0}}j^{-2}\). This argument is for log weights; the \(O(1/L)\) conversion need be made only once after all estimates.

Under the independent law, in one band the probability of no active subinterval is
\[
 \exp\{-\textstyle\sum_{p'\ {\rm in\ band}}1/p'\}
   \big(1+O(\ell^{-2}+1/\exp W_i)\big).
\]
In fact each subinterval has reciprocal sum \(O(\ell^{-2})\) by Mertens (the error can be made \(O(1/W_i^2)\) by the classical prime number theorem). In its no-singleton probability the correction relative to no hit is \(O((\sum 1/p')^2)\) from two or more hits. Errors over all \(O(\ell)\) bands give a bounded factor. The probability of no selection on either side is therefore
\[
 \ll_K (1+M)^{4K}2^{-M}(1+\ell)^{4K}\epsilon
          \quad(\theta<1/2),\qquad
 \ll_K (1+\ell)^{8K+1}L^{-\lambda+\delta}
          \quad(\theta\ge1/2).
\]
Indeed at most \(4(K-1)\) bands per side can be active, allowing all corresponding subsets, with bounded loss per band removed; the missing end bands cost bounded factors. In the second bound the combined reciprocal sum is \((\lambda-\delta)\ell-\log\ell+O(1)\). Both costs are \(o(\epsilon)\). This proves (2). The same argument on any fixed initial N bands gives probability \(O_K(2^{-N}(1+N)^{4K})+o(1)\) that they do not suffice for **some** color. For the stated typical size with the first-color rule, it suffices to apply the same estimate separately to the first color alone, with \(2^{-\lfloor N/4\rfloor}\) in place of \(2^{-N}\). The independent calculation applies also to \(B_*\), directly by its local factors. Finally \(\log(B/B^-)\le K2^MF_0\ell\) in the first case. In the second it is \(O_K(L^{\min(\alpha-\delta,\lambda)})=o(W)\).

## 3. Transferring the two-table constants

Apply (2) with the record as stated, retaining \(J=0\) separately. The model has mass \(1+o(\epsilon)\). For \(J>0\) its Fourier-inverted table on the **unprojected** b,t and residue j is, in total absolute error \(o(\epsilon)\), by [R60b (5)](../../round60/correlation/two-three.md),
\[
 \pi_b w_t A_{j,\epsilon}(x_t-\epsilon r_b),\quad
 A_{j,\epsilon}(y)=d^{-1}\sum_{z^d=1}z^{-j}g_{z,\epsilon}(y),\quad
 x_t=\log(X/t)/V,\quad r_b=\log b/W .                              \tag{3}
\]
Here \(\pi_b=\Pr(B_*=b)\),
\(w_t=t^{-1}V^{-1}\prod_{l\le Z}(1-1/l)^{-1}\) on \(Z\)-rough \(t\in[\sqrt X,3X]\) and zero otherwise, and \(g_{z,\epsilon}\) denotes the density off the atom of the Poisson sum over \((\epsilon,1]\) with intensity \(dy/y\) weighted by z to its count. The comparison uses \(w_t f(x_t)\) by R60b (4), with f the density of the full sum over \((0,1]\), extended by zero to the left.

By R60a (6)–(7), quadrature for \(w_t\) and uniformly bounded variation, replace \(r_b\) by \(r_{b^-}\) in (3) at absolute cost \(o(\epsilon)\): the shift is at most \(\log(b/b^-)/V=o(\epsilon)\). Thus after summing over b with the same record, the only remaining dependence on b in the unaveraged product comparison is via its mass and \(r_{b^-}\). The empty part has mass \(\epsilon+o(\epsilon)\) and lies in \(|x_t-\epsilon r_{b^-}|=o(\epsilon)\), where the aggregate comparison mass is \(o(\epsilon)\) by the same quadrature. The integral of positive parts in R60b (7) therefore applies unchanged: \(r_{b^-}\) can even be replaced again by \(r_b\) **inside that scalar integral** by translation continuity with the same cost. This proves (1) for the two erased-record costs at d=2,3. The argument with absolute values of the signed parity measure gives the prediction claim as in R60b §4.

At d=4 remove the entire shift at cost \(O(\epsilon)\) using \(\mathbb E_\pi r_b\ll1\). This makes the leading signed densities independent of b. Hence [R60a §4](../../round60/correlation/half-information.md) gives both the erased-record and T-alone assertions at d=4.

## 4. T alone for d=2,3

Here the empty atom cannot simply be charged its full mass because b is no longer observed. Instead use (2) once with the T-only observation. In the **model only**, extend the hidden range down to \(U'= \exp(L^{\alpha/2})\), but weight points in the new portion by 1 and those in the original portion by z. Put \(\epsilon'=\log U'/V=o(\epsilon)\). For \(z^d=1\),
\[
 \sum_t\left|\mu_{w,z}(t)-w_t a_{z,\epsilon,\epsilon'}(x_t)\right|
            =o(\epsilon),                                          \tag{4}
\]
where the left measure denotes the T table with weight \(z^J\), and \(a_{z,\epsilon,\epsilon'}\) is the density off the atom of the weighted Poisson sum on \((\epsilon',1]\).

For clarity, the proof of R60a (5) in this case uses [R58 exact-count (3)–(6)](../../round58/correlation/exact-count.md) with the one extra split at \(\epsilon\). Mark the point of the highest occupied band with inverse band count, subdividing first at \(\epsilon\); its weight is constant in that band. The coupling within bands then preserves the two counts and hence the weight. The bound on the sum of norms and variations there is still \(O(1+\log(1/\epsilon'))\), since all inserted weights have modulus one. All marked-prime BV costs are still available since \(\log U'=L^{\alpha/2}\). Removing the interval and small-factor shifts thus costs \(O((1+\ell)\epsilon')=o(\epsilon)\), and the zero-count atom of the extended window costs \(O(\epsilon')\). This proves (4).

Let D have density f. Now extend the process to zero, independently adding \(\epsilon'D\). The resulting signed law has density
\[
 a_{z,\epsilon}(x)\,dx=
      (\epsilon\delta_0+g_{z,\epsilon}(x)\,dx)*\mathcal L(\epsilon D). \tag{5}
\]
The two densities differ in \(L^1\) by \(O((1+\ell)\epsilon')\) by translation and the mass of the dropped atom. This bound transfers to the sampled table by R60a (6); indeed the new density has bounded variation \(O(1/\epsilon)\) by (5), and all tails beyond \(\log X/(2V)\) are exponentially small by the unweighted exponential moment. For \(z=1\) (5) equals f exactly. For the other roots let \(H_z=1\) on \([0,1]\), \(u H'_z(u)=zH_z(u-1)\) above 1, and set
\[
                 a_z(u)=f(u)+\int_1^u H'_z(v)f(u-v)\,dv              \tag{6}
\]
with integral zero for \(u\le1\). By R60a §3 and R60b §3, \(H'_z\) is integrable, \(g_{z,\epsilon}(x)=H_z'(x/\epsilon)\) for \(0<x\le1\), and its absolute integral on \(x>1\) is \(o(\epsilon)\). Thus \(\|a_{z,\epsilon}-a_z(\cdot/\epsilon)\|_1=o(\epsilon)\), directly by (5). Fourier inversion against the unmarked comparison, then quadrature **before** this final continuous substitution, proves
\[
             c_d^T=\frac1{2d}\sum_{j\bmod d}\int_0^\infty
                 \left|\sum_{\substack{z^d=1\\z\ne1}}
                           z^{-j}a_z(u)\right|\,du .                 \tag{7}
\]
This is positive, since on \(0<u<1\) all \(a_z=e^{-\gamma}\).

## 5. Exact parity cost with just the full large-prime record

For \(z=-1\), \(f=e^{-\gamma}H_{-1}\) on the positive half-line by the delay identity. Including its jump at zero gives, in (6),
\[
              a_{-1}=e^\gamma (f*f)' .
\]
Let \(f_2=f*f\). By the point-marking identity applied to the doubled intensity, \(u f_2'= f_2-2f_2(u-1)\) on \(u>0\). For \(0<u\le1\) we have \(f_2=e^{-2\gamma}u\), and for \(1\le u\le2\)
\[
              f_2(u)=e^{-2\gamma}(3u-2u\log u-2).
\]
The unique maximum is at \(u=\sqrt e\). In fact at a first stationary point after 2, if \(u-1\le\sqrt e\) then \(2f_2(u-1)\ge2e^{-2\gamma}>f_2(\sqrt e)\); otherwise \(2f_2(u-1)>f_2(u)\) by strict decrease from the maximum. Both contradict stationarity. The derivative is continuous above 2, and the decreasing tail tends to zero. Hence
\[
        \tfrac12\|a_{-1}\|_1=e^\gamma f_2(\sqrt e)
                          =2e^{-\gamma}(\sqrt e-1).
\]
This gives (1) and the optimal prediction gain by the same signed measure. The sign change gives the stated rule: in (4)–(5) the test by one half-line has the same quadrature estimate, and equality at the threshold has negligible weight.

The complete T-only formula uses no missing bits of T and no random erasure. The much stronger record \(\mathcal E(B),T\) gives a larger parity gain. Removing the erasure while keeping both original records would require controlling the unresolved signed discrepancy in R60a §5; monotonicity alone gives only the lower bounds.
