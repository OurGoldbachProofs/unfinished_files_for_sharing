# R40 · A uniform progression lemma for a bounded family of prime tests

**Input beyond elementary sieve estimates.** Conlon–Fox–Zhao, [A relative Szemerédi theorem](https://arxiv.org/pdf/1305.5440#page=4), Definition 2.2 and Theorem 2.4. We give the divisor-sum computation below because the test coefficients grow and the factors on an individual vertex are parallel; one should not simply cite a fixed-system asymptotic for primes. This argument uses a majorant, not such an asymptotic.

## 1. Lemma

Let \(k\ge1,\ r\ge3\) be fixed integers. Work on an integer interval of length at most \(C Y\), \(Y\to\infty\). Let \(L_i(x)=a_i x+b_i\), \(1\le i\le k\), be integer affine forms with nonzero slopes, and
\[
 0<|E|=\left|\prod_{i<j}(a_i b_j-a_j b_i)\right|\le Y^C,\qquad
 D(E)=\exp\left(\sum_{p\mid E}1/p\right).
\]
Suppose the slopes are all units at primes \(p\le Y^\kappa\) for a fixed \(\kappa>0\). There are
\[
               O_{k,C,\kappa}(D(E)^k\,Y/(\log Y)^k)                      \tag{1}
\]
integers where all the forms are primes \(>Y^\kappa\). If \(D(E)\le M\), and a subset A of these integers has size \(\ge cY/(\log Y)^k\) for fixed \(c>0\), then A contains
\[
               \gg_{k,r,C,\kappa,c,M} Y^2/(\log Y)^{kr}                 \tag{2}
\]
increasing length-r arithmetic progressions. The counts are uniform as the forms vary. Enlarging C if necessary, we may translate the interval to start at zero, changing neither E nor the slopes.

## 2. Local average of a sieve square

Fix a real smooth function \(\chi\) supported in \((-1,1)\) with \(\chi(0)=1\), \(R=Y^\eta,\ 0<\eta<\min(\kappa,1/(10r2^r))\). Take w sufficiently large in terms of k,r, fixed as Y tends to infinity, and \(W=\prod_{p\le w}p\). Use either \(P(x)=\prod_i L_i(x)\) or \(P(x)=\prod_i L_i(Wx+b)\) for any b. Write
\[
 \Theta(x)=\left(\sum_{d\mid P(x),\ (d,W)=1}\mu(d)\chi(\log d/\log R)\right)^2.
\]
The sum has \(d<R\), even at a zero of P. On the relevant prime tuples \(\Theta=1\). Write \(\rho_p\) for the number of roots of the original product modulo p. For \(w<p\le R\) the root count for P is still \(\rho_p\le k\), equal to k unless \(p\mid E\). Define \(\delta_p=0\) for \(p\le w\), \(\delta_p=\rho_p/p\) for \(w<p\le R\), \(\delta_p=k/p\) for \(p>R\). Set
\[
  \mathcal A=\prod_p\frac{1-\delta_p}{(1-1/p)^k},\qquad
  I_k=\frac{1}{(k-1)!}\int_0^\infty x^{k-1}(\chi^{(k)}(x))^2\,dx,\qquad
  \mu_*=\frac{\mathcal A I_k}{(\log R)^k}.
\]
Here \(I_k>0\). By Mertens and the convergent generic factors,
\[
      (\log w)^k\ll_k\mathcal A\ll_k(\log w)^k D(E)^k.                 \tag{3}
\]
The upper estimate uses \(-k\log(1-1/p)\le k/p+O_k(p^{-2})\) at exceptional primes. Both implied constants are independent of w.

For the interval in (1), the sum of \(\Theta\) is its length times \(\mu_*(1+o(1))\) plus \(O(R^4)\). On a prime cyclic group of order N comparable with \(Y/W\) (constant factors allowed), evaluate \(\Theta\) on representatives in \([0,N)\). For **any** sublist of m forms in CFZ Definition 2.2 with parameter r,
\(\psi_{j,\omega}=\sum_{i\ne j}(i-j)x_i^{(\omega_i)}\), the average over all \(2r\) independent variables satisfies
\[
    \mathbb E\prod_{\psi}\Theta(\psi)
      =\mu_*^m\left(1+O_{k,r}(1/w)+o_{w,k,r,C,\eta}(1)\right).          \tag{4}
\]
For a singleton the \(O(1/w)\) can be dropped. We verify these statements next.

## 3. Verification of (4)

Represent the variables in the real cube \([0,N)^{2r}\). Split it by the wrap hyperplanes into a bounded number of polytopes where each argument equals its integral linear form minus a fixed multiple of N. Distinct forms have nonproportional linear parts (different missing index or different variable choices); for all primes above w their ranks in pairs are two. In expanding the squares there are \(O(R^{2m})\) divisor tuples of combined period \(Q\le R^{2m}\). Full Q-cubes give exact CRT averages; cubes meeting any boundary cost \(O_r(Q/N)\) in the normalized count per tuple. Thus total error \(O_{k,r,\chi}(R^{4m}/N)\) is negligible even after division by \(\mu_*^m\). The same argument for a single interval gives the stated absolute error. Empty and zero-volume cells create no additional cost.

For completeness take the Fourier representation
\(e^x\chi(x)=\int_{\mathbb R}g(t)e^{-itx}dt\) with g rapidly decreasing. Each divisor gives the factor \(d^{-z}\), \(z=(1+it)/\log R\). In the **CRT main sums only**, one may sum over unrestricted squarefree divisors with arbitrary extension at \(p>R\): at such p use independent Bernoulli hits of mean \(k/p\) for each distinct form. This extension cancels exactly on Fourier inversion since any divisor containing p has zero original weight. The products and inversion are absolutely convergent for this positive real part. At \(w<p\le R\), the local expectation is that of
\[
       \prod_{j=1}^m (1-B_j p^{-z_j})(1-B_j p^{-z'_j})
\]
where \(B_j\) is the indicator of a root on the j-th affine argument, on uniform variables modulo p. It has mean \(\delta_p\); any pair has joint probability \(\delta_p^2\) by rank two. These facts hold also in the artificial extension. Therefore the Euler product equals
\[
 \mathcal B(\mathbf z)\prod_{j=1}^m
 \left(\frac{\zeta(1+z_j+z'_j)}
 {\zeta(1+z_j)\zeta(1+z'_j)}\right)^k .
\]
Indeed the local factor before extraction is \(1-\delta_p\sum_j(p^{-z_j}+p^{-z'_j}-p^{-z_j-z'_j})+O_{k,r}(p^{-2})\) for \(p>w\). After extraction the factors of \(\mathcal B\) are \(1+O_{k,r}(p^{-2})\) off \(p\mid E,\ p\le w\) (that is, off their union); in the range \(w<p\le R,\ p\mid E\) they are \(1+O_{k,r}(1/p)\). Differentiating these bounds costs only \(O_{k,r}(\log p)\) as a multiplier, by the same expansion. At zero the local probability of avoiding every root is \(1-m\delta_p+O_{k,r}(1/p^2)\), so
\[
 \mathcal B(\mathbf0)=\mathcal A^m(1+O_{k,r}(1/w)).
\]
For \(m=1\) this is equality without the error. Since \(\sum_{p\mid E}(\log p)/p=O_C((1+\log\log Y)^2)\) by splitting at \((\log Y)^2\), the ratio \(\mathcal B(\mathbf z)/\mathcal B(\mathbf0)\) is \(1+o(1)\) uniformly for all frequencies \(\le\sqrt{\log R}\) in absolute value; the finitely many \(p\le w\) cause no difficulty. Outside that box the original Euler product is bounded by \((\log R)^{O_{k,r}(1)}\) using \(\sum_p p^{-1-1/\log R}\le\log\zeta(1+1/\log R)\), so the Fourier tails are negligible.

On the box, the Laurent expansion at 1 replaces each zeta ratio by
\[
  \frac{(1+it)(1+it')}{(2+i(t+t'))\log R}(1+o(1)).
\]
Rapid decay permits integrating the uniform error after extracting \((\log R)^{-km}\). The integral per pair with g on both frequencies is \(I_k\) after extracting this log factor: use the Gamma integral for the denominator to the k-th power, then differentiate \(\chi(x)=\int g(t)e^{-(1+it)x}dt\) k times in each factor. This proves (4), uniformly in the wrap offsets, and proves the single-interval estimate as well. In particular (1) follows from nonnegativity and (3) with w fixed in terms of k,r (use r=3 for (1)).

## 4. Positive relative density

All tuples in A are in admissible residues modulo W, of which there are at most
\[
 W\prod_{p\le w}(1-\rho_p/p)\ll_k W D(E)^k/(\log w)^k
\]
by the same comparison. Take the best such residue b. On writing \(x=Wu+b\), embed the resulting interval of u in the first third of a cyclic group of prime order \(N\asymp_C Y/W\) by Bertrand's postulate. Put \(\nu=\Theta/\mu_*\) with the substituted polynomial and \(f=1_{\{u:Wu+b\in A\}}/\mu_*\) on the representatives. Then \(0\le f\le\nu\) and
\[
                         \mathbb E f\ge\delta(k,r,C,\kappa,c,M)>0
\]
**independently of w** by (3), since \(\eta\) was fixed first. By CFZ, for these fixed r and δ it suffices to make the finitely many linear forms errors less than some fixed positive tolerance and take N large. Otherwise a sequence of counterexamples with errors tending to zero and \(N\to\infty\) contradicts Theorem 2.4. Choose w large for that tolerance, then Y large, using (4). We obtain \(\gg N^2\mu_*^r\) progressions in the support. Constant progressions cost at most N. Three consecutive representatives in the first third have integral second difference of magnitude below N, so a cyclic progression there is an ordinary one. Divide by two for the order and return to x. This gives (2) because w is now fixed.
