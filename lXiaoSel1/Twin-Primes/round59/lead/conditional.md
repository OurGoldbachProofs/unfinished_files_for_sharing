# R59 · Conditioning on an unlikely small table and an exact middle count

**Inputs.** This uses the printed second estimate of [Hughes v1, Theorems 12 and 36](https://arxiv.org/html/2612.15815v1#S10), classical prime estimates, and the proofs (not just the stated error terms) of [R57 interlaced](../../round57/correlation/interlaced.md) and [R58 exact-count](../../round58/correlation/exact-count.md). The latter's unconditional error may be much larger than the probability of the event being conditioned on. We do not use the project's alterations to Hughes.

## 1. Statement

As in R58 exact-count, p is uniform among primes in \((X,X+H]\) in one reduced class \(a\bmod m\), with \(XL^{-\beta}\le H\le X,\ m\le L^\tau,\ L=\log X,\ \ell=\log L\). Fix \(h\ne0,\ 0<\alpha<\theta<1/2\), and set
\[
 U=\exp(L^\alpha),\quad Z=\exp(L^\theta),\quad V=\log Z,\qquad
 s=\log(\log Z/\log U)=(\theta-\alpha)\ell .
\]
In \(n=p-h=BCT\), the letters denote respectively the whole parts on primes \(\le U,\ (U,Z],\ >Z\), with multiplicities. Put \(J=\Omega(C)\). Let \(\pi\) be the explicit small-table law of [R56 §1](../../round56/lead/exterior.md), and \(\mathcal M\) the law of \(T(N)\) for a uniform ordinary integer in \(\mathcal J=(X-h,X+H-h]\). Use any set \(\mathcal E\) of small tables with
\[
            \pi(\mathcal E)\ge L^{-A}
\]
for arbitrary fixed \(A>0\). It may change with X. Write \(\pi_{\mathcal E}=\pi(\cdot\mid\mathcal E)\). Fix \(C_0>0\), put \(p_s(k)=e^{-s}s^k/k!\), and take integers \(k\to\infty,\ k\le C_0s\). All statements are uniform in these choices in the sequential sense. In particular k may grow arbitrarily slowly and need not be a typical count.

First, to every fixed inverse-log precision,
\[
    \Pr(B\in\mathcal E,J=k)
          =\pi(\mathcal E)p_s(k)+O_N(L^{-N}).                         \tag{1}
\]
Hence this probability is positive for sufficiently large X. Write \(\mathcal L_k\) for the conditional law of \((B,T)\) given that event. Let \(D_{s,k}\) be the sum of k independent variables with density \(1/(sy)\) on \(e^{-s}<y\le1\), and \(D_s\) the same sum with an independent Poisson(s) count. Then for every fixed \(M>0\),
\[
 \begin{split}
 d_{\rm TV}(\mathcal L_k,\pi_{\mathcal E}\otimes\mathcal M)
      &=d_{\rm TV}(\mathcal L(D_{s,k}),\mathcal L(D_s))+O_M(s^{-M}),\\
 \Pr_{\mathcal L_k}(x_T\le y)&=\Pr(D_{s,k}\le y)+O_M(s^{-M})
                  \quad\text{uniformly in real }y,\qquad
                     x_t=\log(X/t)/V .                              \tag{2}
 \end{split}
\]
The first assertion holds unchanged after discarding B on both sides. We give a stronger discrete conditional approximation in §3. In particular the conditional law is within \(O_M(s^{-M})\) of the product of \(\pi_{\mathcal E}\) and its actual conditional T marginal. In (2) the **comparison** T may also be replaced by its true prime-sample law conditional only on \(B\in\mathcal E\), as checked at the end of §3.

For \(k/s\) bounded away from zero, §4 gives a second-order description of (2). Write \(f_z\), for real \(z>0\), for the density of the sum of the points of a Poisson process of intensity \(z\,dy/y\) on \((0,1]\). A dot denotes a derivative in z, not in the argument of the density. With \(\rho=k/s\) we obtain
\[
 d_{\rm TV}(\mathcal L_k,\pi_{\mathcal E}\otimes\mathcal M)
  =\tfrac12\big\| f_\rho-f_1-\tfrac{\rho}{2s}\ddot f_\rho\big\|_1
      +O(s^{-2}).                                                     \tag{3}
\]
Here and below \(\|\cdot\|_1\) on measures is absolute mass. In particular:

* For \(k/s\to\rho_*>0\), \(\rho_*\ne1\), the limit is \(\tfrac12\|f_{\rho_*}-f_1\|_1>0\).
* For \(v=k-s=o(s)\) the distance is
\[
     \frac{1}{2s}\big\|v\dot f_1-\tfrac12\ddot f_1\big\|_1
                +O((1+v^2)/s^2)\asymp\frac{1+|v|}{s}.               \tag{4}
\]
Even conditioning on the nearest integer to the mean changes the outer record at order \(1/s\), **not** at a smaller order.
* For \(k=o(s)\), the distance in (2) tends to one, and
\[
            -\frac{k}{s}\log x_T\ \Longrightarrow\ {\rm Exp}(1)
                          \quad\text{under }\mathcal L_k,             \tag{5}
\]
defining the left side arbitrarily when \(x_T\le0\), an event of vanishing probability.

For instance one may impose \(B=1\) for \(h=2,m=1\), whose comparison probability is of order \(L^{-\alpha}\) by the Euler product. These statements concern many hidden factors; they do **not** condition on count zero.

## 2. Charging the error on the conditioning event

Here is a classical joint estimate on **all** primes through Z. Let \(\mathcal B_Z(n)\) denote the entire Z-smooth part. The law of \(\mathcal B_Z(p-h)\) differs by \(O_N(L^{-N})\) in absolute mass from the local product law \(\pi^{(Z)}\) of R56 with U replaced by Z. The same holds for the positive model measure
\[
 \frac{\varphi(m)}H 1_{n\in\mathcal J,\ n\equiv a-h\ (m)}\Lambda_w(n+h)
\]
provided \(w=L^{B_2}\) and \(B_2\) is sufficiently large after N. Here \(\Lambda_w(v)=1_{P^-(v)>w}\prod_{l\le w}(1-1/l)^{-1}\), with l prime.

For clarity, truncate the proposed smooth part b at \(Z^{C\ell}\) by the Rankin bound in R56 §3; it applies also to the true sample by counting multiples with the trivial extra factor \(O(L)\). For each retained b use
\[
 1_{\mathcal B_Z(n)=b}
      =\sum_{\substack{D\ {\rm squarefree}\\ P^+(D)\le Z}}
                            \mu(D)1_{bD\mid n}.
\]
Use adjacent upper and lower truncations in \(\Omega(D)\) at \(C'\ell+O(1)\). For a fixed D the compatible prime progression is reduced modulo \([m,bD]\), with main probability \(\varphi(m)/\varphi([m,bD])\); incompatible congruences or a nonunit give zero for large X since \([m,bD]=X^{o(1)}\). This is precisely the chance \(bD\mid B_*^{(Z)}\). Conditional on divisibility by b of positive probability, the further prime divisors required by D are independent; their probabilities sum to \(O_\tau(\ell)\), including at most \(\omega(m)\) forced factors. Thus the factorial truncation costs arbitrarily little in log powers after summing b, since \(\sum_{b:\,P^+(b)\le Z}\Pr(b\mid B_*^{(Z)})\ll m\log Z\) by the Euler factors. Use the prime number theorem for the one normalizing progression only after summing, or normalize all counts by \((\int_X^{X+H}dt/\log t)/\varphi(m)\). To sum progression errors, the multiplicity of a modulus \(q=[m,bD]\) is at most \(\tau(m)\tau(q)\): \(bD=q/d\) for some \(d\mid m\). Maximal Bombieri–Vinogradov with Cauchy and the trivial progression error \(O(XL/q)\) suffices since \(\sum_{q\le X}\tau(q)^2/q\ll L^4\).

For the model, first impose the given progression; then choose residues there independently at the other primes. In this local calculation conditioning on \(n+h\) avoiding primes through w and normalizing gives the displayed law through w, and independent ordinary geometric exponents thereafter. The latter cost \(O(1/w)\) in variation against \(\pi^{(Z)}\) by R57 §3. To realize this with integers, use the above adjacent truncations for bD and also for the exclusions at primes through w. For fixed bD the latter use, on its progression, zero or one forbidden residue at each unforced prime, and the fixed progression can be rejected outright at forced primes. Their factorial error is arbitrarily small in log powers using order \(C''\ell+O(1)\): the total **absolute** progression main weights before these exclusions are \(\ll m\,(\log Z)^2\) up to the fixed power prefactors, by \(\sum_{b,D}1/[m,bD]\le\sum_{b,D}1/(bD)\). All retained CRT floor errors sum to \(X^{o(1)}\) before normalization. This proves both assertions.

The independent exponents on \((U,Z]\) in \(\pi^{(Z)}\) (with the shifted-prime zero probabilities) couple to independent Poisson counts of means \(1/l\) with error \(O(\sum_{l>U}l^{-2})\), by comparing probabilities at 0 and 1. Their summed mean is \(s+O_N(L^{-N})\) by the prime number theorem. This proves (1), and the same proof keeps all the band counts. By Stirling there is a fixed \(A_1\) such that \(p_s(k)\ge L^{-A_1}\) throughout the specified range. Use the preceding estimates to arbitrary accuracy after fixing \(A+A_1\).

Now use R57 interlaced §2 with the full interval hidden, increasing its Hughes precision P to cover also \(A+A_1+100\) extra log powers and increasing \(B_2\) and the start constant afterwards. It matters that the number K of slots is fixed before k tends to infinity. On the conditioned event the omitted-weight cost is **not** estimated by the unconditional error of R57. Except for squares, omission requires all k occurrences to be in at most \(4(K-1)\) occupied retained bands and at most two boundary bands. Under the product law just proved, up to negligible errors, conditional on k they are independent marks in \(O(1+s)\) bands, each of probability at most \(C/s\). Consequently the relative omitted mass for both samples is
\[
       \ll (1+s)^{4K}(C_K/s)^k+O(L^{-10})=O_M(s^{-M}).                \tag{6}
\]
All true hidden squares cost \(O_N(L^{-N})\), and likewise for the model.

Thus for the conditional sample, and bounded tests of \(B,T\), we may use the model at the same event, normalized by \(\pi(\mathcal E)p_s(k)\), up to \(O_M(s^{-M})\). Indeed in the weighted comparison deleting K tagged primes sends k to \(k-K\) in the residual test, leaving B and T unchanged. The absolute comparison error before normalization in R57 with this weight can be made smaller than \(L^{-A-A_1-10}\). Replacing the prime logarithm by L and \(\int_X^{X+H} dt/\log t\) by \(H/L\) costs only a relative \(O(1/L)\) on the localized event, by (1).

## 3. Sampling the conditional density on the actual large records

Use the weights \(w_t\), argument \(x_t\), point-process densities \(h_{s,k}\), and bands \(I_i=(a_i,b_i]\) of exact-count §§1–3. The discrete statement is
\[
 \sum_{b,t}\left|
       \mathcal L_k(b,t)-\pi_{\mathcal E}(b)
                         w_t h_{s,k}(x_t)/p_s(k)\right|
                                \ll_M s^{-M}.                         \tag{7}
\]
The sampled masses need not sum to exactly one. We give details of the estimate sensitive to conditioning.

In R57 interlaced (3) the approximation by a moving prime in the highest occupied band now has no empty event to pay since \(k\ge1\). The dyadic maximal BV estimates there save arbitrary log powers for **any** bounded test; take the precision large before division by \(\pi(\mathcal E)p_s(k)\). Discard \(\log b>C\ell\log U\) by the same smooth tail estimate and discard \(t<\sqrt X\) as there. Keep the translation \((\log(z/X)-\log b)/V\) in the kernel for the moment, where \(z\in\mathcal J\). As in exact-count (6) and its coupling argument, one obtains for each retained b the weights \(w_t\) times \(\pi_b\), averaged in z, with densities
\[
   \sum_i b_i\,\mathbb E\left[
       \frac{1_{\{J^{(i)}=k-1\}}}{1+R_i}
       g_i\big(x_t+(\log(z/X)-\log b)/V-D^{(i)}\big)\right].
\]
Here \(g_i(y)=1_{I_i}(y)/y\); \(J^{(i)},R_i,D^{(i)}\) are the process count, top-band count, and sum on \((e^{-s},b_i]\). This step costs arbitrarily small log powers: the quadrature for the translated kernels is uniform in their shifts, and the geometric-to-Poisson coupling of that paper precedes any restriction on counts. In particular there is no conditional assumption on the convergence of a discrete t to a continuous variable.

Put \(u_i=s+\log b_i\in[0,s]\). Removing the translation costs in sampled absolute mass, after the normalizations and using \(b_i/a_i\le2\),
\[
 \ll\sum_i \frac{b_i p_{u_i}(k-1)}{p_s(k)}
              \frac{\ell e^{-s}}{a_i}+O(L^{-10})
 \ll \ell\frac{k}{s}\sum_i (u_i/s)^{k-1}e^{-u_i}+O(L^{-10}) .
\]
This follows by the translation estimate following (6) of exact-count. On \(u_i\le s/2\), write the summand as \(s^{-M-4}u_i^{M+4}e^{-u_i}(u_i/s)^{k-M-5}\) once \(k\ge M+5\). The other terms have \(e^{-u_i}\le e^{-s/2}\). There are \(O(1+s)\) bands, so the cost is \(O_M(s^{-M})\). Restoring the negligible b tail, using exact-count (4)–(5) also on \(h_{s,k}/p_s(k)\), proves (7).

The same quadrature gives (2): applying exact-count (4)–(5) to absolute differences costs an arbitrary inverse log power even with \(1/p_s(k)\le L^{A_1}\); the comparison in exact-count (2) has error \(O(e^{-s}(1+\ell)^{A_0})=O_M(s^{-M})\). Summing b in (7) gives the corresponding T approximation and proves the product assertion. To replace \(\mathcal M\) by the actual T law conditional on \(\mathcal E\), sum (7) against (1) for \(s/2\le k\le2s\), where all bounds are uniform, and use Poisson tails \(O(e^{-c s})\) outside; (1) with the full power-saving absolute error also holds for the event \(\mathcal E\) alone by §2. This recovers the sampled \(h_s\) law up to \(O_M(s^{-M})\).

## 4. A saddle point in the space of signed measures

We prove (3)–(5). In this section \(\rho\) stays in \([\delta,C_0]\) with fixed \(\delta>0\) until the final paragraph. For complex z and positive t define
\[
      \nu_{z,t}=e^{(1-z)t}\mathbb E[z^{J_t}\delta_{D_t}],
\]
where \(D_t,J_t\) are the sum and count in exact-count §1 with lower endpoint \(e^{-t}\). The family is entire in absolute mass by its power series. We need both analyticity near the positive axis and decay on the remainder of the coefficient contour. Uniformly for \(|z|\le C_0+2\),
\[
 \begin{split}
  \|\nu_{z,t+u}-\nu_{z,t}\|_1
      &\ll (1+t)\exp\{t(\max(0,|z|-1)-\Re z)\}\quad (0\le u\le1),\\
  \|\nu_{z,t}\|_1
      &\ll (1+t)^2\exp\{t\max(0,|z|-1-\Re z,-\Re z)\}.             \tag{8}
 \end{split}
\]
In fact the atom of \(\nu_{z,t}\) has modulus \(e^{-t\Re z}\); the variation of the remaining density is at most
\[
       C(1+t)e^{(1-\Re z)t}\max(1,e^{(|z|-1)t})
\]
by the marking formula (3) of exact-count: use \(O(1+t)\) bands of bounded ratio, with \(b_i/a_i\le 3\), weight \(z^{1+J^{(i)}}\), and \(\mathbb E |z|^{J^{(i)}}=e^{(|z|-1)u_i}\). Adding the next logarithmic strip convolves with a complex measure of mass one, bounded absolute mass, and first absolute moment \(O(e^{-t})\), all immediate from its Poisson series. The BV translation inequality followed by summation over unit strips proves (8).

In a fixed complex neighborhood of \([\delta,C_0]\) the first exponent in (8) is strictly negative. Thus \(\nu_{z,t}\) converges there exponentially fast in absolute mass to a measure with analytic \(L^1\) density \(f_z\): the atom vanishes, and the density subspace is closed. For real positive z this is precisely the point sum law in §1, by rescaling the intensity in the Poisson series and letting the lower cutoff go to zero (the mean omitted size is \(ze^{-t}\)). In particular, derivatives through any fixed order are uniformly bounded on a smaller neighborhood. On the circle \(z=\rho e^{iu},\ |u|\le\pi\), (8) gives
\[
 \|e^{s(z-\rho)}\nu_{z,s}\|_1
         \ll(1+s)^2 e^{-s\min(\rho(1-\cos u),1,\rho)} .              \tag{9}
\]

The conditional sum law is
\[
     \mathcal L(D_{s,k})
       =\frac{[z^k]\, e^{sz}\nu_{z,s}}{[z^k]\,e^{sz}} .
\]
On the circle just chosen, coefficient extraction normalized by the denominator amounts to integration in \(u\) with density
\[
             \frac{k! e^k}{2\pi k^k}e^{k(e^{iu}-1-iu)}.
\]
Its prefactor is \(O(\sqrt s)\). Outside a small fixed arc about zero the contribution is exponentially small by (9). On that arc replace \(\nu_{z,s}\) by \(f_z\,dx\), then expand through degree three about \(\rho\). The integrated absolute remainder is
\(O(\sqrt s\int_{\mathbb R}|u|^4e^{-c s u^2}du)=O(s^{-2})\).
The polynomial may be integrated on the full circle since its off-arc contribution is exponentially small. The normalized coefficients of \((z-\rho)^j e^{sz}\) for \(j=0,1,2,3\) are respectively
\[
                  1,\quad 0,\quad-\rho/s,\quad 2\rho/s^2 ,
\]
by the exact formula for powers \(z^j\), namely \((k)_j/s^j\) with falling factorial. Thus the conditional law in absolute norm is
\[
          \mathcal L(D_{s,k})=
        \left(f_\rho-\frac{\rho}{2s}\ddot f_\rho\right)dx+O(s^{-2}).
\]
Using \(\mathcal L(D_s)=f_1\,dx+O((1+s)e^{-s})\) proves (3). The positive-axis limit laws with different parameters are distinct, for example by their means.

Expanding at 1 gives the first equality in (4). For the comparability claim observe that the two derivative densities are linearly independent. Their Laplace transforms for \(t>0\) are \(A(t)e^{A(t)}\) and \(A(t)^2 e^{A(t)}\), respectively, where \(A(t)=\int_0^1(e^{-ty}-1)\,dy/y\) is strictly decreasing. This follows from the Poisson series and the \(L^1\) derivative convergence. Equivalence of norms on the resulting two-dimensional space proves the claim.

Finally let \(k=o(s)\), still \(k\to\infty\). Write \(M_k\) for the largest of the k summands, whose negative logarithms are independent uniforms on \([0,s]\). For each fixed \(y\ge0\),
\[
 \Pr\!\left(-\frac{k}{s}\log M_k>y\right)=(1-y/k)^k\to e^{-y}.
\]
Given \(-\log M_k=t\), the mean of \(D_{s,k}/M_k-1\) is at most \((k-1)/(s-t)\), by the conditional uniform law of the remaining logarithms. This averages to \(k/s\). The same limit therefore holds for the sum, and (2) transfers it to \(x_T\), proving (5). Since \(\mathbb E D_{s,k}\le k/s\to0\) whereas \(D_s\) tends to a law with density, their TV distance tends to one by testing a small neighborhood of zero.
