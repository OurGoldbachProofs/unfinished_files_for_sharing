# R13 · All the bands for multiplicative complementary weights

**Scope.** New paper deduction using the *statement* (T) in [03, lines 310–346](https://github.com/OurGoldbachProofs/anon-manuscript/blob/ffde79a89b96c8f37aa0bcf49f5bcbf573722112/03-polylog-short-interval-elliott/paper/main.tex#L310-L346), [band parameters lines 114–126](https://github.com/OurGoldbachProofs/anon-manuscript/blob/ffde79a89b96c8f37aa0bcf49f5bcbf573722112/03-polylog-short-interval-elliott/paper/main.tex#L114-L126), OurGoldbachProofs/anon-manuscript at ffde79a89b96c8f37aa0bcf49f5bcbf573722112. Conditional on the mathematical validity of that estimate; neither a verification of its proof nor a new Lean theorem. This combines [the high-band argument](../literature/03-high-band-intersection.md) with the exact cutoff trick of [the Elliott note](small-complement-elliott.md). Its advantage requires multiplicative or otherwise separable coefficients; it does not supersede a result allowing arbitrary coefficients on **both** complementary divisors.

## 1. Statement

Let \(L=\log X,\ U=\log L\), with \(0<a,b<1\), \(C>0\) fixed. Let
\(1\le Y_a\le\exp(C L^a),\quad 1\le Y_b\le\exp(C L^b)\).
For complex multiplicative \(|\alpha|,|\beta|\le1\), possibly depending on X, define
\[
 C_{\alpha,a}(m)=1_{2\nmid m}
   \sum_{B\mid m,\ B\le Y_a}\alpha(B)\mu(m/B)\log B .
\]
Use \(C_{\beta,b}(n)\) analogously. Define \(r(a)=2a-\min(a,1/2)\). For \(n=m+2\), any interval \(I\subset(X,2X]\) and \(\eta>0\),
\[
 \left|\sum_{m\in I}C_{\alpha,a}(m)C_{\beta,b}(n)\right|
       \ll X L^{-1+r(a)+r(b)+\eta}. \tag{A}
\]
On either or both sides we can restrict the complementary divisor to \(\omega(B)\le J_X\), with \(1\le J_X=o(U)\); on each so restricted side replace \(r(a)\) by **a**. The threshold for this formulation can depend on the function \(J_X\). Subsets of the allowed degrees are equally permissible.

In particular, with Q a prime power and no restriction on \(\omega(B)\),
\[
 \boxed{\sum_{\substack{Q\le Y_b\\ Q=p^j,\ j\ge1}}
 \log Q\,\left|\sum_{\substack{m\in I,\ m\ {\rm odd}\\ Q\mid m+2}}
        \ \sum_{\substack{B\le Y_a\\ B\mid m}}
           \alpha(B)\log B\,\mu(m/B)\mu((m+2)/Q)\right|
 \ll X L^{-1+r(a)+b+\eta}.} \tag{B}
\]
Indeed any chosen signs on prime powers extend independently to a multiplicative coefficient, with the restriction \(\omega(Q)=1\). In (B) the **entire** Q-row appears inside one modulus; B cannot have a different coefficient for each row. Both formulas tolerate a fixed smooth \(V(m/X)\) by partial summation; for (B) first dualize and then use partial summation with those same phases.

Examples: (A) pays both recentered logarithms for \(a=b=.49\), saving \(L^{.02-\eta}\). With \(a=.10\) it allows all integer complements at \(b<.70\), and (B) gives the absolute prime-power rows at \(b=.89\) with saving \(L^{.01-\eta}\). Each fixed exponent here is strictly below 1; this does **not** reach \(Q\le X^\epsilon\). This is not an individual double-fiber estimate. A bound for a subrectangle is not an extra subtraction from a signed union already containing it.

## 2. Parameters and the exact source quantifiers

Choose \(\varepsilon>0\) sufficiently small, then \(\kappa>0\) sufficiently small, then \(c\ge2\) sufficiently large, all fixed. With the source's \(\delta_{\rm src}=1/2,\ \vartheta=1/2-\varepsilon/8\), take
\[
 0<\kappa<\min(\delta_{\rm src},\varepsilon/16,(1-2\vartheta)/3,a,b,1-a,1-b).
\]
Use **all** bands \(\mathcal P_i=(e^{w_i},e^{c w_i}]\cap\mathbb P\),
\(w_i=(8c)^{i-1}L^\kappa,\ cw_i\le L^\vartheta\).
Require line 124 of the source. In addition for a chosen small \(\zeta>0\), say less than \(\eta/10\), arrange
\[
 \gamma=(\vartheta-\kappa)\frac{\log c}{\log(8c)}>1/2-\zeta,\qquad
 \gamma_a=(\min(a,\vartheta)-\kappa)\frac{\log c}{\log(8c)}
           >\min(a,1/2)-\zeta
\]
and likewise for b. These choices are compatible by taking limits in the order specified. Mertens on each band, with summable \(O(1/w_i)\) error, gives total harmonic mass \(\gamma U+O(1)\). The mass contributed by bands contained in \([1,\exp(C L^a)]\) is at least \(\gamma_a U-O(1)\), even at the boundary band; C is fixed. Deleting \(O(1)\) entire bands changes each estimate by \(O(1)\).

In (T) choose \(A=100,\ B_{\rm shift}=1\) and take **its** fixed K. The theorem permits every K-subset of the full band list, each sign \(\nu=\pm2\), each interval in \([X/2,3X]\), all coefficients in the unit disk \(\xi_p,\Gamma(t)\), and the other endpoint \(G(v)=G_0(s(v))\mu(r(v))\) whenever \(r(v)\) is squarefree, with \(|G|,|G_0|\le1\). Here \(s(v)\) is the full \(Z=\exp(L^{1-\kappa})\)-smooth part of v, and \(r(v)=v/s(v)\). The threshold is uniform in those choices. The source requires the band parameters fixed **before K**. Since \(Y_a,Y_b\le Z\) eventually, both C functions, including the optional degree restrictions, have exactly this factorization **before clipping**, for all r. Oddness is decided by s. The event E that fewer than K bands are occupied also depends only on s; write \(H=1-E\).

## 3. Either heavy endpoint

Split \(1=H(n)+E(n)H(m)+E(n)E(m)\). Treat the first term using (T) with \(\nu=2,\ G(m)=C_{\alpha,a}(m)\) before clipping. Treat the second with the variables switched, \(\nu=-2,\ G(n)=E(n)C_{\beta,b}(n)\) on \(I+2\). We describe the shifted endpoint with b and \(\beta\); the other orientation is identical.

Let \(N=\lfloor Y_b\rfloor,\ R=\log(\exp(C L^b))=C L^b\). With a smooth step \(\psi\) as in [the exact cutoff proof](small-complement-elliott.md), set
\[
 w(v)=v\,\psi(v+1)\,[1-\psi(4e^R(v-\log N))].
\]
For integers Q it equals \(\log Q\,1_{Q\le N}\) at \(v=\log Q\) since the logarithmic spacing there exceeds \(1/(4e^R)\). The Fourier \(L^1\) cost is \(O(R^2)\): the norms of the function and its first two derivatives are respectively \(O(R^2),O(R),O(e^R R)\); integrate the minimum of these bounds after division by the appropriate frequency powers, splitting at 1 and \(e^R\). This is \(O_C(L^2)\).

For real s and angle \(\theta\) use the multiplicative function
\[
 D_{s,\theta}(t)=1_{2\nmid t}
 \sum_{Q\mid t,\ P^+(Q)\le N}\beta(Q)e^{i\theta\omega(Q)}Q^{is}\mu(t/Q).
\]
We include 1 with \(P^+(1)=1\). The unrestricted case takes \(\theta=0\); for a degree restriction extract coefficients in \(\theta\) by a finite Fourier sum under the integral, with total cost \(O(1+J_X)\). In either case, Fourier inversion in s recovers the desired sharp weighted cutoff, not merely a restriction on prime factors. Uniformly \(|D_{s,\theta}(t)|\le\tau(t)\). At an odd band prime p the local value is
\[
 D_{s,\theta}(p)=1_{p\le N}\,\beta(p)e^{i\theta}p^{is}-1,
\]
of modulus at most 2. This is why retaining primes **below** the complementary cutoff is legitimate.

For each K-selection \(\mathcal J\), let \(\omega_i(t)\) count distinct prime divisors from band i and let \(\mathcal J^-\) be the indices smaller than \(\max\mathcal J\) not in \(\mathcal J\). Choose
\[
 \xi_p=D_{s,\theta}(p)/2,\qquad
 \Gamma_{\mathcal J}(t)=D_{s,\theta}(t)
       1_{\omega_i(t)=0\ (i\in\mathcal J^-)}
       \prod_{i\in\mathcal J}(1+\omega_i(t))^{-1}.
\]
Then except when a band prime square divides n,
\[
 D_{s,\theta}(n)H(n)=
 2^K\sum_{\mathcal J}\sum_{\substack{ut=n\\u\in A_{\mathcal J}}}
        \xi(u)\Gamma_{\mathcal J}(t).
\]
Indeed u takes one prime from each of the **first** K occupied bands, so \((u,t)=1\), all the products recover the same value and the denominators exactly cancel the choices. The odd mask multiplies correctly because u is odd. No factor \(D_{s,\theta}(u)\) is divided out at its zeros.

For clarity on normalization, clip \(G_0\) and \(\Gamma\) radially at \(L^{20}\), extending the clipped first one by multiplication by \(\mu(r)\); divide each by \(L^{20}\). Away from the square exception, reconstruction is unchanged if \(\tau(m),\tau(n)\le L^{18}\). Even after clipping, before rescaling, its absolute shifted value at n is bounded by \(\tau(n)\) since every product had the same phase. The other endpoint is bounded by \(L\tau(m)\) for large X. For a tail on m, the total loss before inversion is therefore
\[
 \ll L^{1-18}\sum_{m\asymp X}\tau(m)^2\tau(m+2)\ll X L^{-8}
\]
by Cauchy and the usual divisor moments \(\sum_{v\le3X}\tau(v)^j\ll_j X L^{2^j-1}\); the n tail is identical. The moment bound follows from \(\tau(v)^j\le\tau_{2^j}(v)\) on prime powers (compare successive ratios), then divisor summation. Band squares occur on \(O(X e^{-L^\kappa})\) points. Even before clipping there are at most \(\tau(n)\) choices of u across all selections, each costing \(O_K(\tau(n))\); Cauchy and fixed divisor moments make the loss smaller than any log power. These bounds also cover the opposite orientation. Applying (T), restoring \(2^K L^{40}\), summing \(O_K((1+U)^K)\) selections and paying the Fourier costs gives \(O(XL^{-5})\) for the heavy terms. There is no change of G on its rough component except the permitted multiplication by \(\mu(r)\).

## 4. Both light endpoints

For \(E(m)E(n)\), enumerate up to \(2K-2\) occupied bands in their union, in \(L^{o(1)}\) ways. Let \(\mathcal P'\) be the primes in the remaining bands; then neither m nor n has a factor in \(\mathcal P'\). Each occurring \(B\mid m,\ Q\mid n\) avoids \(\mathcal P'\), and both are odd with \((B,Q)=1\). For fixed B,Q, the parity condition and divisibility fix one residue modulo \(2BQ\); every \(p\in\mathcal P'\) removes exactly two classes modulo p. Bonferroni through the least even \(k\ge100U\) gives the upper bound
\[
 \frac{|I|}{2BQ}
 \left(\prod_{p\in\mathcal P'}(1-2/p)
       +\frac{(2\sum_{p\in\mathcal P'}1/p)^{k+1}}{(k+1)!}\right)
 +O\left(\sum_{d\le\exp(kL^\vartheta)}2^{\omega(d)}\right).
\]
The factorial term is \(O(L^{-20})\); the product is \(O(L^{-2\gamma})\). Even after summing every B,Q with the two logarithms and all omissions the additive term is \(X^{o(1)}\).

Now exploit the otherwise unused restriction on **both divisors**:
\[
 \sum_{\substack{B\le Y_a\\ p\in\mathcal P'\Rightarrow p\nmid B}}\frac{\log B}B
  \le CL^a \prod_{\substack{p\le\exp(C L^a)\\p\notin\mathcal P'}}(1-1/p)^{-1}
  \ll L^{2a-\gamma_a}.
\]
Using the full upper envelope \(\exp(C L^a)\) here avoids claiming a lower harmonic mass to an arbitrarily reduced cutoff. With \(\omega(B)\le J_X=o(U)\), the Euler product after the log factor can instead be bounded by
\[
 \sum_{j=0}^{J_X}\frac{(\sum_{p\le\exp(C L^a)}1/(p-1))^j}{j!}
 \le \sum_{j=0}^{J_X}\frac{(aU+O_C(1))^j}{j!}=L^{o(1)},
\]
since \(J_X\log(eU/J_X)=o(U)\). The same estimates hold on the Q axis. Consequently the unrestricted exponent is at most
\(-2\gamma+2a-\gamma_a+2b-\gamma_b+o(1)
 \le -1+r(a)+r(b)+4\zeta+o(1)\),
and each restricted side costs only its own a or b. This proves (A) and its degree refinement, hence (B).

## 5. Exact scope of the overlap

For odd m, the equation behind (A) and (B) is \(Bd+2=Qe\), with signs \(\mu(d)\mu(e)\) and **original recentered** \(\log B\log Q\). Each of the rectangles lies in the actual long-long region for sufficiently large X: \(d,e=X^{1-o(1)}\). No estimates for lone strips against an unrestricted second cofactor have been inferred from (A). A separate prime-vs-model argument and cutoff-dependent Möbius BV check are necessary for that. In particular the mixed range \(a=.10,b=.89\) in (B) is not an assertion for all integers Q up to the same endpoint. The high-band estimate with arbitrary nonmultiplicative coefficients on both axes in [the companion](../literature/03-high-band-intersection.md) has a different contract.

## 6. Supplement: nonmultiplicative tags on either endpoint

For §3 take \(\beta(1)=1\) unless the multiplicative function vanishes identically, in which case the conclusion is immediate. The finite degree extraction means integration against \(\sum_{j\in\mathcal D}e^{-ij\theta}\,d\theta/(2\pi)\) on the full circle for the allowed degrees \(\mathcal D\subset[0,J_X]\), not sampling just \(J_X+1\) points where higher degrees might alias.

A complementary extension, using the quotient selection in [the prime-strip proof §2](../literature/03-all-band-prime-strip.md), allows independent **arbitrary** coefficients of modulus at most one on one or both axes of (A). On each arbitrary axis use cost \(2a\) instead of \(r(a)\), and cost a for \(\omega(B)\le J_X=o(U)\). For the latter, the harmonic restriction comes from the last Euler calculation of §4, not from interpolation. The form (B) follows for arbitrary B coefficients with the same indicated change of cost.

Here is the adjustment. On an arbitrary axis m use \(H(d)\) or \(E(d)\) **termwise**, \(d=m/B\), instead of the predicates on m. In the heavy reconstruction at \(m=ut\), take \(\xi_p=-1\) and
\[
 \Gamma_{\mathcal J}(t)=1_{2\nmid t}
   \sum_{\substack{B\mid t\\ B\le Y_a}}
      \alpha_B\log B\,\mu(t/B)\rho_{\mathcal J}(t/B),
\]
where \(\rho_{\mathcal J}\) is the omission indicator times the reciprocal multiplicity from §3, and impose any specified degree condition inside the sum. Off retained prime squares this selects exactly the first K occupied bands of d because \(u\mid d\) iff \(B\mid t\). For the opposite orientation the light factor is
\(1_{2\nmid m}\sum_{B\mid m,B\le Y_a}\alpha_B\log B\,\mu(m/B)E(m/B)\).
It factors as a function of the full Z-smooth part times Möbius of the complementary part, since all band primes and B are in the former. Clipping and tail estimates hold termwise by the same divisor bounds: radial clipping multiplies each constituent for a fixed t by a scalar in [0,1], and each B has total reconstruction multiplicity one. Even with two arbitrary axes the pre-inversion tail is at most \(O(L^{2-18}\sum\tau(m)^2\tau(n))=O(XL^{-7})\), with no need to pay any Fourier cost for an arbitrary axis.

For the double-light count use CRT as in §4. Each remaining band prime \(p\nmid BQ\) still forbids two residues. If \(p\mid B\) then in the progression \(m=m_0+2BQj\) the quotient \(d=m/B\) varies invertibly modulo p, so even on an arbitrary axis it forbids one residue. If the B axis was multiplicative and \(E(m)\) is imposed, such a B was excluded already. The analogous statement holds when \(p\mid Q\). In particular dropping **all** restrictions for \(p\mid BQ\) can only cost
\(\prod_{p\mid BQ,p\in\mathcal P'}(1-2/p)^{-1}=1+o(1)\)
uniformly, since there are \(O(L)\) divisors p and each exceeds \(\exp(L^\kappa)\). The unrestricted harmonic sum for an arbitrary B axis costs \(O(L^{2a})\), or \(L^{a+o(1)}\) with the degree restriction. This proves the extension without changing the other axis.
