# R97-L37 · An actual negative block of the sharp kernel, including both parity classes

**Paper dependency.** Use the prime estimate of [Hughes v1, Theorems 12 and 36](https://arxiv.org/html/2612.15815v1#S10), explicitly the second display of Theorem 12, and classical maximal Möbius BV in the form [recalled at (3.1) here](https://arxiv.org/html/2610.20242v1#S3). We use no conclusion on shifted primes from the latter article. Other inputs are PNT/Mertens and the elementary two-root upper sieve. This does not require LD57, BFI III, an assumption of uniformity in a vanishing fixed-power parameter, or the twin conjecture.

## 1. Exact event and theorem

Fix \(h=+2\) or \(-2\), \(L=\log X,\ \ell=\log L,\ H=\mathfrak S_2X/L^2,\ \mathfrak S_2=2\prod_{p>2}(1-1/(p-1)^2)\), and
\([f]=H^{-1}\sum_{X<n\le2X}1_{\mathbb P}(n+h)f(n)\).
Fix \(0<\beta<1/2\). Write \(d=P^+(n)\), \(m=n/d,\ u=\log(\sqrt n/d)\). Define
\[
 \mathcal E=\{d^2\nmid n,\quad 0<u\le L^\beta,\quad P^-(m)>e^u\},
 \qquad A(n)=\sum_{a\mid n,\ a<\sqrt n}\mu(a).
\]
This is a set of **composites**, selected by the actual largest prime, not by a model or by the sign of A. On this set
\[
               A(n)=-1-\mu(m).                                    \tag{1}
\]
Indeed \(m>\sqrt n\), all its proper divisors are strictly below the cut, d is below, and d times any nonidentity divisor of m is strictly above. Coprimality prevents a duplicate d. A sign is decided exactly: A is \(-2\) for squarefree m of even order, 0 for squarefree m of odd order and \(-1\) on the rest.

Put
\[
 V(v)=\prod_{2<p\le e^v}\left(1-\frac1{p-1}\right),\quad
 V_2(v)=V(v)\prod_{p>\max(e^v,2)}\left(1-\frac1{p(p-1)}\right).
\]
For \(J=V,V_2\) put
\[
 \mathcal C(J)=\frac{2}{\mathfrak S_2}\left(\int_0^1 J(v)\,dv+
      \int_1^\infty (J(v)-\mathfrak S_2e^{-\gamma}/v)\,dv\right),
\]
where \(\gamma\) is Euler's constant. Both integrals converge by Mertens with the PNT remainder. For some \(c=c(\beta)>0\),
\[
\boxed{\begin{aligned}
 [1_{\mathcal E}]&=2\beta e^{-\gamma}\ell+\mathcal C(V)+O(L^{-c}),\\
 [1_{\mathcal E}\mu^2(m)]&=2\beta e^{-\gamma}\ell+\mathcal C(V_2)+O(L^{-c}),\\
 [1_{\mathcal E}\mu(m)]&=O(L^{-c}),\\
 [1_{\mathcal E}A]&=-2\beta e^{-\gamma}\ell-\mathcal C(V)+O(L^{-c}).
\end{aligned}}                                                    \tag{2}
\]
In particular each squarefree parity has exactly half the second line up to \(O(L^{-c})\). The growing term does not come from a multiple count on the same n. Restricting further to \(L^\alpha<u\le L^\beta\) for \(0<\alpha<\beta\) gives the same formulas with \(\beta\) replaced by \(\beta-\alpha\) and both constants removed (adjust c).

**Interpretation.** This prices a genuine signed component at a fixed shift. It is not a saving against the whole signed sum. In view of [L33](sharp-record.md), the missing complement, **including primes**, must give the opposite main term. Its nonprime part is not known to be smaller by a positive constant. One cannot add the negative line of (2) to the lower bound for any different sieve measure.

## 2. Transfer for a prime divisor near the square root

Temporarily sum over all prime d in
\[
       \mathcal D=(\sqrt X\,e^{-L^\beta},\sqrt{2X}],
       \qquad \sum_{d\in\mathcal D,\ d\ {\rm prime}}1/d\ll L^{\beta-1}.
\]
For each d allow an arbitrary interval \(I_d\subset(X,2X]\) and \(1\le y_d\le\exp(L^\beta)\). For \(f(m)=1,\mu^2(m),\mu(m)\) take
\(J_f=V,V_2,0\) respectively. We prove
\[
 \frac1H\sum_{d\in\mathcal D,\ d\ {\rm prime}}
 \sup_{I_d,y_d}
 \left|\sum_{dm\in I_d}1_{\mathbb P}(dm+h)1_{P^-(m)>y_d}f(m)
    -\frac{J_f(\log y_d)}{d}\int_{I_d}\frac{dt}{\log(t+h)}\right|
                  \ll L^{-c}.                                     \tag{3}
\]
No y-dependent prime weights will be placed on a selected band prime.

Take \(\beta<\theta<1/2\), and \(0<\kappa'<\min(\beta,(\theta-\beta)/4,(1-2\theta)/3)\). Use all complete octaves
\(2^iL^{\kappa'}<\log p\le2^{i+1}L^{\kappa'},\ i\ge0,\ 2^{i+1}L^{\kappa'}\le L^\theta\).
For a given d only use octaves whose lower log endpoint is \(\ge\log y_d\), called eligible. To obtain the four classes modulo 4, start the Hughes bands (ratio 2, step 16) at
\(2^{-v}L^{\kappa'},\ v=0,1,2,3\).
All starts are above \(C_{\flat}\log L\) for large X. Thus [Theorem 36](https://arxiv.org/html/2612.15815v1#S10) with parameter **\(\kappa'\)** gives the four families after ignoring earlier bands. Using \(\beta\) as the start exponent of Theorem 12 itself would not justify the whole range.

Call m rich if at least one class has at least \(K_0\) occupied eligible octaves. On this part replace \(1_{\mathbb P}(dm+h)\) by \(\Lambda_z(dm+h)/\log(dm+h)\) at cost \(O_A(H L^{-A})\) for any prescribed fixed A, \(z=L^{B_0}\) sufficiently large. Here \(\Lambda_z(t)=\prod_{p\le z}(1-1/p)^{-1}1_{P^-(t)>z}\). To spell out the application:
* As in [L34 §3](maximal.md), choose a phase and an interval independently per d, and select one prime from each of the first \(K_0\) occupied eligible octaves in the first qualifying class. If \(dm=ag\) with a the selected product, \(d\mid g\) and \(\#\{d\in\mathcal D:d\mid g,\ d\text{ prime}\}\le2\) for large X. On the squarefree part of n above \(\exp(L^{\kappa'})\) the counts of m are read on \(g/d\) with one added in the selected octaves. The factor \(\prod_{i\in T}(1+\omega_i(g/d))^{-1}\) averages the choices, T being the indices of the selected octaves. Dropping squares above \(\exp(L^{\kappa'})\), or allowing overlaps with a when imposing the condition only on g, costs \(O(XL^{O_{K_0}(1)}/\exp(L^{\kappa'}))\) in unnormalized terms, by counting multiples of prime squares. No square condition was imposed on smaller primes.
* The y condition depends only on \(g/d\). The selected factors multiply f by \(1,1,(-1)^{K_0}\) respectively. Smooth the interval endpoints in \(\log n\) to width \(L^{-D}\) first, with D large in terms of A; the integer price per d is \(O(XL^{-D}/d+1)\). The two steps have Fourier \(L^1\) cost \(O_D(1+\ell)\) on the dyad by the tent cutoff in [L31 §2](occupied.md); \(L/\log(n+h)\) with a compact extension costs \(O(1)\). Endpoint phases, the chosen signs, and the divisor sum over \(d\mid g\) are external at g. Only a common character \(p^{i\xi}\) is needed on a. There are \(O_{K_0}((1+\ell)^{K_0})\) possible T. Apply the prime estimate with \(\nu=-h\) and sufficiently large saving, remove prime powers and the \(O(1)\) shifted endpoints, and undo the smoothing. The preprint is invoked only for its printed transfer, not to prescribe \(g\) individually.

For nonrich m at most \(4(K_0-1)\) complete eligible octaves are occupied. There are \(L^{o(1)}\) such patterns. After discarding \(\Omega(n)>C\ell\) at negligible cost on both sides (odd Rankin with \(2^{\Omega(n)}\), as in [L32 §2](exceptional.md)), write \(m=rE,\ r=P^+(m)>X^{.3/(C\ell)}\). Then E uses primes of reciprocal mass at most \((1-\theta+\kappa')\ell+O_{K_0}(1)\) up to \(2X\): the primes below \(y_d\) are forbidden, those between \(y_d\) and the first eligible octave cost at most \(\kappa'\ell+O(1)\), and the range beyond the last complete octave costs \((1-\theta)\ell+O(1)\). With \(W=X/(dE)\), the upper sieve on r and \(dEr+h\) costs
\(O(W\ell^2\mathcal S(dE)/L^2)\), \(\mathcal S(t)=\prod_{p>2,p\mid t}(p-1)/(p-2)\).
The model has the same bound by \(\Lambda_z/\log(n+h)\ll\ell/L\) and the prime upper bound for r. Therefore even the **absolute** cost on the untransferred part, divided by H, is
\[
   \ll L^{\beta-1} L^{1-\theta+\kappa'+o(1)}
   =L^{\beta-\theta+\kappa'+o(1)}
\]
by the Euler product summing \(\mathcal S(E)/E\) on each pattern. This argument uses only one sparse prime list, not a pair of sparse lists.

## 3. The model, including the signed row

Take \(W=X/d\). For \(z=L^{B_0}\) with \(B_0\) sufficiently large, uniformly per d, y and interval I as in (3),
\[
 \sum_{dm\in I}1_{P^-(m)>y}f(m)\Lambda_z(dm+h)
    =\frac{|I|}{d}J_f(\log y)+O_A(W L^{-A}).
                                                               \tag{4}
\]
For 1 and \(\mu^2\), take m odd and count both the density \(1/2\) and the local normalization 2. At odd primes exclude divisibility \(p\mid m\) for \(p\le y\), and independently exclude \(p\mid dm+h\) for \(p\le z\). For the squarefree version additionally exclude \(p^2\mid m\) for \(p>y\), truncating this last list at \(p\le L^{A+6}\), since even the unweighted tail costs \(O(W/L^{A+6}+\sqrt W)\) before multiplication by \(O_{B_0}(\ell)\). Bonferroni at consecutive orders near \(2\ell^2\) over the individual forbidden events is sufficient. Each joint probability is zero or given by CRT with \(O(1)\) rounding on the full sum. The number of retained tests is at most \(\exp(O_A(L^\beta\ell^2))=X^{o(1)}\); the independent local total intensity is \(O_A(\ell)\), so the factorial remainder is smaller than any negative log power. Here \(d>z\), and the two forbidden events at an odd prime on different legs are disjoint. After normalizing, their factor when \(p\le z\) is \(1-1/(p-1)\) for a p-hit forbidden, \(1-1/(p(p-1))\) for a square-hit forbidden, and 1 otherwise. For \(p>z\) replacing the independent \(1-1/p\) or \(1-1/p^2\) by these factors changes the product by \(O(1/z)\); omission of square factors past the truncation costs \(O(L^{-A-6})\).

For \(\mu\), absorb the mandatory odd condition into \(y'=\max(2,y)\) and keep the factor 2 in the normalization. Use the **exact** convolution
\[
 \mu(m)1_{P^-(m)>y'}=\sum_{\substack{bj=m\\P^+(b)\le y'}}\mu(j).
\]
The term \(b=1\) is included. Discard \(b>\exp L^{(1+\beta)/2}\) **before** inclusion-exclusion on \(dm+h\): the elementary bound by \(2W/b\) times \(O_{B_0}(\ell)\) and Rankin at \(1/L^\beta\) cost \(WL^{O(1)}\exp(-L^{(1-\beta)/2})\). Indeed the tilted product \(\prod_{p\le y'}(1-p^{-1+1/L^\beta})^{-1}\) is \(L^{O(1)}\). Now restrict \(dbj+h\) at odd primes \(p\le z\) as above. With a fixed retained b the signed Bonferroni remainder is bounded by the unsigned sum at the first omitted degree, using \(|\mu(j)|\le1\). For an odd squarefree product q of tested primes the count is zero if \((b,q)>1\), otherwise at most \(O(W/(bq)+1)\) on an invertible j class. The factorial calculation and the total \(X^{o(1)}\) rounding cover this error. Each retained \(q\le\exp O_{B_0}(\ell^3)\) lies in the maximal Möbius BV range at \(2W/b>X^{.45}\). That input bounds the sum **over the moduli** of the absolute values of the signed interval sums, even with the class chosen per q, by \(O_{A'}(WL^{-A'}/b)\). Summing b costs \(O(L^{O(1)})\), proving (4). This does not need pointwise cancellation at each subexponential modulus.

By partial summation on I insert \(1/\log(dm+h)\). Summing d, choosing A sufficiently large and applying §2 proves (3), with any fixed \(c_0<\theta-\beta-\kappa'\) in place of c.

## 4. Moving cut, unique label, and constants

Restrict each d to \(I_d=(X,2X]\cap(d^2,d^2\exp(2L^\beta)]\) and now set \(y_d(t)=\sqrt t/d\). Divide \((X,2X]\) into \(\lceil L^\eta\rceil\) equal intervals with \(0<\eta<c_0/2\), and intersect with \(I_d\). Freeze y at either endpoint on each nonempty piece. The cost of (3) summed over the pieces is \(O(L^{\eta-c_0})\). For the signed row its freezing error is bounded by the difference of the two **positive** rows for \(f=1\). The same comparison works for the other rows by monotonicity; use the limit from within the open end when necessary. The summed main-term error divided by H is at most
\[
 \ll L^{-\eta} L\sum_{d\in\mathcal D,\ d\ {\rm prime}}
            V(\max(0,\log(\sqrt X/d)))/d
 \ll L^{-\eta}(1+\ell).
\]
Indeed each row's variation telescopes, \(V_2\le V\) is also decreasing, and a unit bin of \(\log d\) has prime harmonic mass \(O(1/L)\), with \(V(v)\ll1/(1+v)\). This step would not follow from a uniform loss of 1 per d.

Removing records with \(d^2\mid n\) costs \(X^{1/2+o(1)}\) unnormalized. If \(r>d\) is another prime divisor, write \(m=rE\) and \(u_0=\max(0,\log(\sqrt X/d))\). Then \(E\le2e^{2u_0}\) and \(P^-(E)>e^{u_0}\), so \(\sum_E \mathcal S(E)/E\ll1\) uniformly by Mertens on this bounded-ratio log range (include \(E=1\)). With d and E fixed, r and \(dEr+h\) both prime cost \(O(X\mathcal S(dE)/(dE L^2))\) by the two-root upper sieve since \(X/(dE)\ge X^{1/2-o(1)}\). Thus all labels which are not largest cost \(O(H L^{\beta-1})\). Remaining labelled n are exactly the event in §1, each counted once.

For the main term interchange t and d. Uniform weighted PNT on
\([\sqrt t\exp(-L^\beta),\sqrt t)\) replaces the prime reciprocal sum by its logarithmic integral to \(O_A(L^{-A})\) by partial summation (bounded monotone weight). In v-coordinates this gives, for \(J=V,V_2\),
\[
 \frac1H\int_X^{2X}\frac{dt}{\log(t+h)}
       \int_0^{L^\beta}\frac{J(v)\,dv}{\log(\sqrt t)-v}
      =\frac{2}{\mathfrak S_2}\int_0^{L^\beta}J(v)\,dv
                  +O(L^{\beta-1}(1+\ell)).
\]
Finally \(V(v)=\mathfrak S_2 e^{-\gamma}/v+O_A(v^{-A})\) at infinity by Mertens and the absolutely convergent twin product; \(|V_2-V|\ll e^{-v}\). This proves (2) including the constants and an absolute log-power error.

**Reproduction.** Run the sibling script prime-peak97.py. It exhausts small CRT examples, the rough Möbius convolution, row-wise band eligibility and the exact identity on both shifted true-prime samples. No finite check is used as an asymptotic premise.
