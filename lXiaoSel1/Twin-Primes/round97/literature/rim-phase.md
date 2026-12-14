# R97-L43 · Aligning the local phases: a power-sized cancellation on the actual shifted-prime sample

**Result and limitation.** The positive and the negative part of the sharp Möbius test each cost at least a **power of \(\log X\)** on a subpower-width slice where their signed difference is \(o(1)\) in H units. We prove this by computing a multiplicative test on the same integers. The growth rate for this class of tests is sharp, not claimed optimal for the absolute values of A themselves. No signed saving against the unpriced interior is taken. Dependencies for the prime transfer are [L39 §§2,4](rim.md), [L42 §2](rim-prefix.md), in particular **the preprint input** [Hughes v1, Theorem 12, second display, with the starts of Theorem 36](https://arxiv.org/html/2612.15815v1#S10), and maximal Möbius BV as in [L37](prime-peak.md).

## 1. Statement

Fix \(h=+2\) or \(-2\). Put \(L=\log X,\ell=\log L,\ H=\mathfrak S_2 X/L^2,\ \mathfrak S_2=2\prod_{p>2}(1-1/(p-1)^2)\),
\[
 [F]=H^{-1}\sum_{X<n\le2X}1_{\mathbb P}(n+h)F(n),\quad
 A(n)=\sum_{a\mid n,\ a<\sqrt n}\mu(a),\qquad
 v(n)=\log(\sqrt n/P^+(n)).
\]
Fix \(0<\alpha<\beta<1/2,\ U=L^\alpha,\ T=L^\beta,\ Y=e^U,\ Z=e^T,\ R=T/U\).
Allow arbitrary completely multiplicative \(\chi\) such that
\[
 \chi(p)=0\quad(p\le Y),\qquad |\chi(p)|\le1\quad(Y<p\le Z),\qquad
 \chi(p)=1\quad(p>Z).
\]
These are weights on the **input** n, not on \(n+h\). For a fixed smooth compactly supported test W in \((0,1)\) write
\[
 J(\chi,\xi)=[A(n)\chi(n) W(v/T)e^{-i\xi v}],\qquad
 \lambda_0=2/\pi,\qquad \nu=2\lambda_0-1=0.27323954\ldots .
\]
Then for any fixed \(C\ge0\)
\[
 \sup_{\chi,\ |\xi|\le L^C}|J(\chi,\xi)|\ll_W R^\nu.               \tag{1}
\]
For an explicit saturating choice on the middle primes let
\[
       \chi_*(p)=\frac{\overline{1-e^{-ix}}}{|1-e^{-ix}|},
       \qquad x=\frac{\log p}{U},
\]
taking \(i\) when the denominator vanishes. With \(\gamma\) Euler's constant, set
\[
 c_0=\int_1^\infty(2|\sin(x/2)|-4/\pi)\,\frac{dx}{x},\qquad
 c_*=\frac{2\exp(c_0-\gamma(1+\lambda_0))}{\Gamma(\lambda_0)}>0.
\]
The integral converges by periodicity and zero mean. We get
\[
 \boxed{\displaystyle
  R^{-\nu} J(\chi_*,1/U)
    \longrightarrow i c_*\int_0^1 W(u)u^{\lambda_0-1}\,du .}       \tag{2}
\]
Thus (1) is sharp for nonnegative nonzero W. For any \(0\le a<b\le1\) put
\[
 E_{a,b}=\{P^-(n)>Y,\ \mu^2(n)=1,\ \Omega(n)\text{ odd},\
                         aT<v(n)<bT\}, \qquad A_\pm=\max(0,\pm A).
\]
In particular
\[
 \boxed{\displaystyle
 \liminf_X R^{-\nu}[1_{E_{a,b}} A_\pm]\ \ge\
     \frac{c_*}{2\lambda_0}(b^{\lambda_0}-a^{\lambda_0}).}           \tag{3}
\]
The two signed parts have essentially the same mass: \([1_{E_{a,b}} A]=o(1)\) if \(a>0\), and \(-2+o(1)\) if \(a=0\). One can take \(\nu(\beta-\alpha)\) arbitrarily close to \(2/\pi-1/2=0.13661977\ldots\) from below. All powers are for fixed exponents; there is no limit exchange with X.

## 2. A true transfer with an arbitrary middle twist

Let \(V(Y)=\prod_{2<p\le Y}(1-1/(p-1))\). Define
\[
 \mathcal E_\chi=\prod_{Y<p\le Z}\frac{1-1/p}{1-\chi(p)/p},\qquad
 H_\chi(v)=\sum_{\substack{e<e^v\\P^-(e)>Y}}\frac{\mu(e)\chi(e)}e.
\]
We will use the following formula uniformly for the allowed tests:
\[
 J(\chi,\xi)=-\frac{2V(Y)}{\mathfrak S_2}\mathcal E_\chi
       \int_0^T W_X(v/T)e^{-i\xi v}H_\chi(v)\,dv+O(L^{-c}),         \tag{4}
\]
for some \(c>0\), where \(W_X=W\,d_X\),
\[
 d_X(u)=\frac1X\int_X^{2X}
 \frac{L^2\,dt}{2\log(t+h)(\tfrac12\log t-Tu)} .
\]
On \([0,1]\) we have \(d_X=1+O(T/L)\) with the same bound for any fixed positive order derivative of \(d_X-1\). We retain this factor until after the oscillatory calculation. Formula (4) also holds for interval indicators W with \(\xi=0\).

Here are the details of the transfer; in particular, neither \(Z\) nor an individual label of size Z needs to be a valid starting point in Hughes.

1. Let d first be any prime divisor in the rim, \(v=\log(\sqrt n/d)\). The cost of d not being the largest is \(\ll T^2/L\) **prior to** expanding A by [L39 §4](rim.md). Repeated factors on \(P^-(n)>Y\) cost any log saving. Use
\[
 A(n)=-\sum_{d e r=n,\ e<\exp v}(\mu(e)+\mu(r))
\]
for each fixed d. Here \(d>Z,\ e\le Z,\ r>X^{.49}\). Insert \(\chi(e)\chi(r)\), since \(\chi(d)=1\).
2. Choose \(\beta<\theta<1/2,\ 0<\kappa<\min(\alpha,\theta,(1-2\theta)/3)\), select the four starts \(2^{-j}L^\kappa,\ j=0,1,2,3\) as in L37 and use **all** complete octaves of log endpoints between U and \(L^\theta\). As in L39 §2 take the first rich leg among e,r and average one prime in each of its first \(K_0\) occupied eligible octaves of the first qualifying family. For selected product a and external integer \(G=der/a\), the extra factor is exactly \(\chi(G)\chi(a)\). The choice \(\xi_{\rm Hughes}(p)=\chi(p)p^{it}\) has modulus \(\le1\), where t is a common frequency after Fourier separation, depending on which leg was chosen. Importantly, \(\chi\) itself is fixed for the entire sum. The factor \(e^{-i\xi v}\) already separates, and W only costs polynomial variation; for a sharp interval use the smoothing in L42 §2. The same external factorization and multiplicity proof applies: account for \(1+\omega_i\), drop \(\tau(n)>L^{C_0}\) by fixed divisor moments before fixing \(K_0\), and charge accidental overlaps by \(p^2\mid n,\ p>Y\). Apply the prime transfer with \(\nu_{\rm Hughes}=-h\) and \(z=L^{B_0}\) sufficiently large, deleting prime powers and the shift of the endpoints as there.
3. For both sparse the fee is \(L^{\beta-\theta+o(1)}\). Indeed the e reciprocal prime mass is \(O_{K_0}(1)\) per sparse pattern and the r mass up to \(2X\) is \((1-\theta)\ell+O_{K_0}(1)\), with no primes below Y. As in L42 remove \(\Omega(n)>C_2\ell\), take the largest q of r, apply the terminal two-root sieve on \(q,der+h\) or prime counting with model weight \(O(\ell/L)\), and use the \(L^{\beta-1}\) harmonic d width. The factor \(\chi\) costs nothing, including on the sparse terms.
4. The resulting model is \(\Lambda_z(der+h)/\log(der+h)\) with \(\Lambda_z(w)=1_{P^-(w)>z}\prod_{p\le z}(1-1/p)^{-1}\). For fixed d,e set \(N=X/(de)=X^{1/2+o(1)}\), and suppose \(P^-(e)>Y\). The \(\mu(r)\chi(r)\) term contributes \(O_A(NL^{-A})\) for any requested A on each interval, before the \(1/\log\) factor. To see this, use \(\mu\chi=\mu*c\) in Dirichlet convolution notation with \(c(p^j)=1-\chi(p)\) for \(j\ge1\). It is supported on Z-smooth integers. Truncate the smooth variable at \(\exp(L^{(1+\beta)/2})\) by the harmonic Rankin tilt \(1/T\): its absolute Euler product after tilting is \(\le L^{O(1)}\), since on these primes \(p^{1/T}\le e^1\) and the finitely small primes are bounded away from the geometric singularity. Thus the discarded harmonic tail is \(O_A(L^{-A})\). As in L41 §3, oddness was imposed by the original \(\chi\), so first replace the 2 condition in \(\Lambda_z\) by the scalar 2 and only then convolve. Use the odd inclusion-exclusion through adjacent orders near \(2\lceil\ell^2\rceil\) and maximal Möbius BV on the remaining long variable. A shared odd prime of the conditioned modulus and the multiplier makes the corresponding hit empty. This gives arbitrary log saving even after partial summation with variation \(O(1+L^{C+\beta})\).
5. For the other term write \(\chi=1*\delta_\chi\) **only on primes above Y**, keeping \(1_{P^-(r)>Y}\) separately. Thus \(\delta_\chi(p^j)=\chi(p)^j-\chi(p)^{j-1}\) on \(Y<p\le Z\), zero at other prime powers. Use the same Rankin cut. With \(r=k l\), the smooth k has no prime \(\le Y\), so the two-root local calculation of L41 §3 with empty record applies on l unchanged. The density is \(V(Y)\) to the prescribed precision since the \((z,Y]\) factors change by \(O(1/z)\) in total. Summing \(\delta_\chi(k)/k\) gives \(\mathcal E_\chi\) exactly after restoring the negligible tail. Here \(|\mathcal E_\chi|\le1\).
6. Sum over e with \(\sum_{e\le Z}1/e\ll T\). PNT in the harmonic d variable replaces it by \(dv/(\tfrac12\log t-v)\) at \(t=der\); \(H_\chi\) has polynomial variation, as do the remaining factors. The density \(dt/\log(t+h)\), division by H and the minus sign give (4). All polynomial log losses are fixed before choosing the arbitrary savings.

For \(\chi=1_{P^->Y}\), \(H_\chi(v)=\rho(v/U)+O_A(L^{-A})\) on \(0<v\le T\), **uniformly** by the one-dimensional replacements in L42 §3. Equivalently, the signed sum by number j of distinct primes has discrepancy bounded by the single-interval Mertens discrepancy times \(\exp(\log R+O(1))\) after the \(1/j!\) sum, plus a negligible diagonal. Since \(\int_0^\infty\rho=e^\gamma\) and \(U V(Y)\to \mathfrak S_2 e^{-\gamma}\), (4) at \(\xi=0\) proves the signed assertions following (3).

## 3. The saturating test

Take \(\xi=1/U,\ \chi=\chi_*\). In (4), integrate first from \(\log e\) to T. Two integrations by parts and the common \(C^2\) bounds give
\[
 \int_{\log e}^T W_X(v/T)e^{-iv/U}\,dv
  ={U\over i}\,e^{-i\log e/U}W_X(\log e/T)+O(U^2/T).
\]
The sum of \(1/e\) over squarefree products of the available primes is at most \(\prod_{Y<p\le Z}(1+1/p)\ll R\), so the integrated remainder **after normalization** is \(O(1)\). Write \(x_p=\log p/U,\ t_p=\log p/T\). The phase is chosen so that
\[
       -\chi_*(p)e^{-ix_p}=\overline{\chi_*(p)},\qquad
       \chi_*(p)+\overline{\chi_*(p)}=2|\sin(x_p/2)|.
\]
Thus the leading term in J is
\[
 {2i U V(Y)\over\mathfrak S_2}\,\mathcal N
 \int_{\mathbb R}\frac{\widehat W_X(t)}{2\pi}
       \prod_{Y<p\le Z}\frac{1+\overline{\chi_*(p)}e^{it t_p}/p}
                            {1+\overline{\chi_*(p)}/p}\,dt ,
 \quad
 \mathcal N=\mathcal E_{\chi_*}\prod_{Y<p\le Z}(1+\overline{\chi_*(p)}/p),
                                                                    \tag{5}
\]
using \(\widehat W(t)=\int W(u)e^{-itu}du\). All products are finite; \(W_X\) automatically removes e with \(\log e>T\). The first order local term in \(\log\mathcal N\) is **real**, and the total quadratic error is \(O(1/Y)\). Hence
\[
 \log\mathcal N=\int_1^R(2|\sin(x/2)|-1)\,\frac{dx}{x}+o(1)
              =\nu\log R+c_0+o(1).
\]
For the normalized product under the integral in (5), its logarithm at fixed t tends to
\[
       \lambda_0\int_0^1(e^{itu}-1)\,\frac{du}{u}.
\]
Indeed the interval PNT discrepancy for the harmonic primes above Y is smaller than every log power; the multiplier as a function of x on \([1,R]\) has \(O_t(1+R)\) variation, including its jumps. Then \(\overline{\chi_*}\) as a periodic function of x has mean \(2/\pi\), and one integrates it at \(Ru\) against a continuous function of u. The product has modulus at most a fixed power of \(2+|t|\): use \(\sum_{Y<p\le Z}\min(2,|t|t_p)/p\ll1+\log(2+|t|)\), by splitting at \(\log p=T/|t|\). The transforms of \(W_X\) have common rapid decay. Dominated convergence applies.

For clarity, the limiting characteristic function is that of a positive variable D: sum a Poisson process on \((0,1]\) with intensity \(\lambda_0 du/u\), first truncating away 0 and then using finite expectation. Its Laplace transform \(F(z)\) satisfies
\[
  F(z)=\exp\left(\lambda_0\int_0^1(e^{-zu}-1)\frac{du}u\right),\qquad
   -F'(z)=\lambda_0 F(z)(1-e^{-z})/z .
\]
Thus \(x\,d\mathbb P_D(x)=\lambda_0(\mathbb P_D*1_{[0,1]})(x)\,dx\). There is no mass at 0, and the distribution function on \([0,1]\) is a constant times \(x^{\lambda_0}\). Since \(F(z)\sim e^{-\gamma\lambda_0}z^{-\lambda_0}\) on the positive real axis (integrate by parts and use \(\Gamma'(1)=-\gamma\)), its density there is \(e^{-\gamma\lambda_0}x^{\lambda_0-1}/\Gamma(\lambda_0)\). This proves (2), including its phase.

For (3) take \(0\le W\le1\) supported inside \((a,b)\), use the triangle inequality for \([W|A|1_{P^->Y}]\) against J, and the just proved signed formula or the difference of the signed interval estimates. Squarefree odd order is automatic for the nonnegligible A terms. Then exhaust the interval, with X tending to infinity first. As a scale illustration only, \(c_*\approx .78771\), giving a lower coefficient about .22073 for **each sign** at \((a,b)=(1/2,1)\). This can be placed entirely inside the unresolved odd smooth composite region in [L41 (3)](rim-record.md) by using its smaller outer exponent \(\beta_0\in(\alpha,\beta)\) and choosing \(\alpha\) small enough for that result. It provides no additional net debit there.

## 4. Matching upper bound for the class of tests

Write \(B_X(u)=e^u W_X(u)\) here solely in this paragraph's Fourier calculation. By Fourier inversion in (4), summing e over the full squarefree products of middle primes,
\[
 -\frac{2T V(Y)}{\mathfrak S_2}
 \int_{\mathbb R}\frac{\widehat B_X(t)}{2\pi}
    \frac{\mathcal E_\chi
       \prod_{Y<p\le Z}(1-\chi(p)e^{-(1+i\eta)t_p}/p)}{1+i\eta}\,dt,
 \qquad \eta=\xi T-t                                             \tag{6}
\]
equals J up to its transfer error. Indeed, the integral of \(\exp(-(1+i\eta)u)\) starts at \(\log e/T\); beyond 1 the original test is zero. For \(|t|>L^{C+3}\) the crude product bound \(O(R)\) and the common rapid decay suffice. Else the log modulus of the numerator is at most
\[
 \sum_{Y<p\le Z}\frac{|1-e^{-i\eta t_p}|-1}{p}+O(1)
    =\int_{1/R}^1(2|\sin(\eta u/2)|-1)\frac{du}{u}+O(1).
\]
Here removal of the damping costs \(O(\sum t_p/p)=O(1)\), and PNT is uniform since the multiplier has polynomial variation. With \(D=1+|\eta|\) this integral is at most
\[
         -\log^+(R/D)+\nu\log(\min(R,D))+O(1).
\]
Use \(2|\sin(\eta u/2)|\le|\eta|u\) below \(1/D\) and the bounded primitive of the mean-zero periodic part above. The prefactor \(T V(Y)\ll R\) and the denominator in (6) therefore leave
\[
 \ll\frac{R}{D}\min(1,D/R)\min(R,D)^\nu\ \le R^\nu.
\]
Integration proves (1). The usual prime power and model estimates from §2 were uniform in the entire dependence of \(\chi\) on X, but no adaptation to n beyond the stated multiplicative rule is required or asserted.

Finite checks: [rim-phase97.py](rim-phase97.py). This is a statement about the sharp test A. It does not replace the smooth square in R97y or contradict a small **signed** estimate on that different weight.
