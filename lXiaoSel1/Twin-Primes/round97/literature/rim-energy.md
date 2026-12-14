# R97-L40 · Both parities in the actual moving rim: a signed second-moment law

**Claim and limits.** This is on the actual shifted-prime sample of [L39](rim.md), not on integers sampled by a random sieve. Its only deep inputs are the same [Hughes v1 Thms 12/36](https://arxiv.org/html/2612.15815v1#S10) and maximal Möbius BV as [L37](prime-peak.md), treated as paper inputs. We also use ordinary PNT and the elementary two-root sieve. The two new steps are four-way factor selection and the comparison of a pair of Euler spectral integrals. This computes the true quadratic price of the **already charged** signed rim. It gives no new credit against its complement.

## 1. Statement

Fix \(h=\pm2\) separately, \(L=\log X,\ell=\log L,\mathfrak S=2\prod_{p>2}(1-1/(p-1)^2)\), \(H=\mathfrak S X/L^2\), \(P=1_{\mathbb P}\), and
\[
 [F]=H^{-1}\sum_{X<n\le 2X}P(n+h)F(n),\quad
 A(n)=\sum_{a\mid n,\ a<\sqrt n}\mu(a),\qquad \lambda=(-1)^\Omega .
\]
Fix \(0<\beta<1/2,\ T=L^\beta\) and use the **same** rim
\[
 \mathcal B=\{0<\log(\sqrt n/P^+(n))\le T\}.
\]
Then for two absolute constants \(0<C<D\) explicitly given in (8),
\[
 \boxed{\begin{aligned}
 [1_{\mathcal B}A^2]&=(4D/\mathfrak S+o(1))T,\\
 [1_{\mathcal B}\lambda(n)A^2]&=(-4C/\mathfrak S+o(1))T,\\
 [1_{\mathcal B}1_{\lambda(n)=\mp1}A^2]
       &=(2(D\pm C)/\mathfrak S+o(1))T.
 \end{aligned}}                                                    \tag{1}
\]
In particular the even side has positive linear price, although a squarefree nonsquare of even order has \(A=0\). One must not discard the repeated **small** prime factors. The signed *first* price here is \(-2+o(1)\) by L39, not the second line of (1).

## 2. Four factors with a selectable occupied leg

Write \(d\) for a prime in \((\sqrt X e^{-T},\sqrt{2X}]\), \(m=n/d,\ v=\log(\sqrt n/d)\). Sum with the label \(d\mid n,\ 0<v\le T\) first, not requiring the label to be maximal. As in L39 (4), up to an error \(X^{1/2+o(1)}\) in raw units from the terms \(d^2\mid n\) before and after expanding, use
\[
 A(n)=-(T_0(m,v)+T_1(m,v)),\qquad
 T_j(m,v)=\sum_{e\mid m,\ e<e^v}
             \begin{cases}\mu(e)&j=0,\\ \mu(m/e)&j=1.\end{cases}     \tag{2}
\]
Here the exponential in the cutoff is the ordinary exponential. For \(i,j,\epsilon\in\{0,1\}\) take the weight
\(\lambda(m)^\epsilon T_i(m,v)T_j(m,v)\), so the sign for \(\lambda(n)\) is the **negative** of the sign for \(\lambda(m)\). Given the two short divisors \(e,f\), set
\[
  e=ga,\quad f=gb,\quad (a,b)=1,\quad w=gab,\quad m=wr.
\]
The four factors \(g,a,b,r\) are all odd. The first three are at most \(\exp T\), \(w\le\exp(2T)\) and \(r>X^{.49}\). For the four choices of labels the untwisted coefficients are
\[
 \mu(ga)\mu(gb),\quad\mu(ga)\mu(ar),\quad
 \mu(br)\mu(gb),\quad\mu(br)\mu(ar),                                \tag{3}
\]
including all collisions between g and a or b.

We may replace \(P(n+h)\) here by \(\Lambda_z(n+h)/\log(n+h)\), \(z=L^{B_0}\) for sufficiently large fixed \(B_0\), with normalized error \(O(L^{-c})\) for some \(c=c(\beta)>0\). This holds even with an arbitrary phase and one interval in n per d. Here \(\Lambda_z(n')=1_{P^-(n')>z}\prod_{p\le z}(1-1/p)^{-1}\).

* Fix \(\beta<\theta<1/2\), and \(0<\kappa<\min(\beta,(\theta-\beta)/8,(1-2\theta)/3)\). Use all full octaves \(2^lL^\kappa<\log p\le2^{l+1}L^\kappa\le L^\theta,\ l\ge0\), obtained with the four starts \(2^{-j'}L^\kappa,\ j'=0,1,2,3\) of Hughes Thm 36. Call a factor rich if one of the four classes of octaves modulo 4 has at least the required fixed \(K_0\) occupied bands. Select the first rich factor in the order \(g,a,b,r\) and the first class that works. Remove the product u of one prime from each of its first \(K_0\) occupied bands.
* As in L39 §2, omit repeated primes above \(\exp(L^\kappa)\) and impose \(\tau(n)\le L^{C_0}\). Fixed divisor moments and Cauchy justify this before choosing \(K_0\); the raw coefficient per n before selection is \(O(\tau(n)^3)\). After selection restore the accidental high-square tuples at negligible cost (at most \(L^{O(K_0)}\tau(n)^{O(1)}\) choices). For \(G=n/u\), sum over the factorizations of G into d and the four residual factors. The occupancies and the inverse multiplicity \(\prod_{l\ {\rm chosen}}(1+\omega_l(\text{residual of chosen factor}))^{-1}\) are read on G. The test \(2^{K_0}\tau(G)\le L^{C_0}\) and \(\tau_5(G)\le\tau(G)^4\) bound its external coefficient by \(O(L^{4C_0})\) before Fourier integration. Each selected prime occurs with the same multiplicity in (3); each affected Möbius factor acquires \((-1)^{K_0}\), as does the Liouville factor if present. This is valid since at these primes there are no collisions.
* Smooth the two inequalities \(\log m-\log d-2\log(ga)>0,\ \log m-\log d-2\log(gb)>0\) and the n interval on the log scale at width \(L^{-J}\), \(J\) a sufficiently large constant, with each individual Fourier \(L^1\) cost \(O_J(1+\ell)\) as in L39. Upper truncations may be placed outside all relevant log ranges. The smoothing loss before normalizing is bounded by log powers times
\[
   \sum_{d,\ g,a,b\le 2\exp T}
       (XL^{-J}/(dgab)+1)
   \ll L^{3\beta+O(1)-J}X+X^{1/2+o(1)}.
\]
Here d runs over its stated range, **not** the short range, and the estimate uses a unit bound per expanded tuple on the original side. Both sharp and smoothed constraints force the three small factors into the indicated range; neither adds a new sharp restriction in the Fourier sum. Treat \(L/\log(n+h)\) as a smooth weight there. On u only \(u^{i\xi}\) with a common frequency remains, so the second estimate of Hughes Thm 12 with shift \(-h\) applies. Choose enough log saving after \(C_0\) is fixed but before \(K_0\); there are \(O_{K_0}((1+\ell)^{K_0})\) choices of indices. Shifted prime powers and the two shifted dyad endpoints are negligible.
* If no factor is rich, omit \(\Omega(n)>C_1\ell\) first as in L37, by Rankin on odd n and Cauchy. Put \(r=qR\), q its largest prime, so \(\log q\gg L/\ell\). Each of \(g,a,b\) has allowed prime harmonic sum \(\le\kappa\ell+O_{K_0}(1)\), and R has at most \((1-\theta+\kappa)\ell+O_{K_0}(1)\). Indeed the occupied full bands number at most \(4K_0\) on each leg, and all three small factors end below the last full band. Summing over \(L^{o(1)}\) patterns, the two-root upper sieve for \(q,dgabRq+h\), or the one-prime bound for q in the model, gives exactly the same estimate as L39 with two more small factors:
\[
 \ll L^{\beta-1}L^{3\kappa} L^{1-\theta+\kappa+o(1)}
      = L^{\beta-\theta+4\kappa+o(1)} .
\]
The Euler bounds use the full geometric series at the allowed primes. The singular series and all sieve losses in \(\ell\) are \(L^{o(1)}\). This proves the replacement.

## 3. Arithmetic model for the four terms

For \(Z\ge3\) let \(N_Z=\prod_{2<p\le Z}p^{k_p}\) with independent nonnegative exponents
\[
  {\bf P}(k_p=0)=1-\frac1{p-1},\qquad {\bf P}(k_p=j')=p^{-j'}\quad(j'\ge1).
\]
In particular the probability that an odd w divides this integer, once Z contains its primes, is \(1/\phi(w)\). Define
\[
 Q_{ij,\epsilon}(v)=\lim_{Z\to\infty}
 {\bf E}\{\lambda(N_Z)^\epsilon T_i(N_Z,v)T_j(N_Z,v)\}.               \tag{4}
\]
If \(i+j+\epsilon\) is odd this limit is zero: for fixed \(e,f\), each prime \(p>\exp v\) contributes \(1-2/p+O(p^{-2})\). If even, it exists by an absolutely convergent tail on each pair. The bound \(O(\sum_{e,f\le\exp T}1/\phi([e,f]))\ll (1+T)^3\) controls their suprema and total variation on \([0,T]\), by \(1/\phi(gab)\le1/(\phi(g)\phi(a)\phi(b))\).

We claim that the main term per d, before division by H, on any interval I as above is
\[
                 \int_I Q_{ij,\epsilon}(\log(\sqrt t/d))
                                      \frac{dt}{d\log(t+h)}.        \tag{5}
\]
The normalized sum of the absolute errors over d is \(O(L^{-c})\). Here are the details for the model in §2.

Fix d,g,a,b. The remaining r is in an interval of scale \(W=X/(dw)>X^{.49}\); the two cutoffs also impose just one interval. In (3), remove the factors independent of r. The r-dependent input is one of
\(1,\lambda(r),\mu(r),\mu^2(r)\), with a possible condition \((r,k)=1\) where \(k\mid w\). This follows from \(\lambda\mu=\mu^2,\ \lambda\mu^2=\mu\) and \(\mu(cr)=\mu(c)\mu(r)1_{(r,c)=1}\). The odd cases of (4) give the two oscillatory inputs and the even cases the nonnegative inputs up to the fixed coefficient.

For the two oscillatory inputs the interval cost against \(\Lambda_z(dwr+h)\) is \(O_A(W L^{-A})\) for arbitrary prescribed A. Expand its odd-prime exclusions as in L37 §3 through \(2\lceil\ell^2\rceil\) factors. The omitted absolute error is controlled by the next elementary symmetric sum of local densities and the \(X^{o(1)}\) rounding cost; if a tested prime divides dw its intersection is empty. For \(\mu(r)\), in a formal inclusion-exclusion on \((r,k)=1\), **one cannot just replace** \(\mu(l r')\) by \(\mu(l)\mu(r')\). Instead use the exact identity
\[
  \mu(r)1_{(r,k)=1}
    =\sum_{\substack{l\mid r\\p\mid l\Rightarrow p\mid k}}\mu(r/l),
\]
by local multiplication; this replaces the preceding formal inclusion-exclusion. The total harmonic cost in l is \(\le k/\phi(k)\ll L\), and \(l\ge\exp(L^{\beta'})\), for any \(\beta<\beta'<1\), has negligible tail by tilting the exponent by \(1/L^\beta\), since \(\log k\le2T\) and the tilted geometric product is \(L^{O(1)}\) by Mertens (separate a fixed finite set of primes first). The cutoff \(l\le 2W\) gives a bound \(O(W/l)\) per l also on the tail. For \(\lambda(r)\) there is no extra k in (3); write \(r=l^2 r'\) with weight \(\mu(r')\), discarding \(l>L^{A+10}\) trivially. Thus only Möbius sums on intervals of scale \(>X^{.48}\) remain. For each l apply maximal Möbius BV as in L37 to moduli \(2q\), \(q\le\exp(O_{B_0}(\ell^3))\) from the expanded intersections: if \((q,dwl)>1\) the intersection is empty, otherwise the odd condition and the translated condition give one reduced class. All the claimed log savings are available before summing in d,g,a,b.

For the other two inputs, at each odd \(p\le z\) the normalized local weight of the translated prime is \(p/(p-1)\) times avoidance of its zero class. If \(p\mid w\) there is no forbidden class; multiplying by \(1/w\) gives \(1/\phi(w)\) up to arbitrary log savings on taking \(B_0\) large. Conditional on \(p^j\parallel w\) with \(j>0\), the remaining valuation of r has the ordinary uniform law on integers, i.e. exactly \(k_p-j\) given \(k_p\ge j\). At \(p\nmid w\), the forbidden class is nonzero and the valuation has exactly the law in (4). At 2 oddness cancels the model factor 2. All these statements concern bounded valuation tests (excluding a prime or its square), not independence assumed on the true primes. Indeed truncate their joint exclusions together through \(2\lceil\ell^2\rceil\) different primes, as above: at most two classes or a class and a square per prime, total local bad density \(O(1/p)\), total rounding \(X^{o(1)}\). Primes \(>z\) in k and repeated primes \(>z\) cost \(O((1+\log w)/z+1/\sqrt W)\) relative to W by the elementary sum over multiples, before the \(O(\log z)\) model bound; the corresponding product tails obey the same bound. This proves (5) by partial summation, since \(\sum_{g,a,b\le e^T}1/(gab)\ll(1+T)^3\).

## 4. Log-integrated quadratic densities

Set \(s=\sigma/2+i\xi\), \(\sigma>0\), \(b_p=1-1/(p-1)\), and
\[
 \begin{array}{rl}
  Z_p(s)&=|1-p^{-1-s}|^2/(1-p^{-1-\sigma}),\\
  W_{p,-}(s)&=b_p+|1-p^{-s}|^2/(p-1),\\
  W_{p,+}(s)&=b_p+|1-p^{-s}|^2/(p-p^{-\sigma}),\\
  W_{p,\times}(s)&=b_p+|1-p^{-s}|^2/(p+p^{-\bar s}),\\
  G_j(s)&=Z_2(s)^{-1}\prod_{p>2} W_{p,j}(s)/Z_p(s)
                     \quad(j=-,+,\times).
 \end{array}                                                       \tag{6}
\]
Here \(Z_p\) is defined also at 2. For \(j=-,+,\times\) let \(Q_j=Q_{00,0},Q_{11,0},Q_{01,1}\), respectively. Then
\[
 \int_0^\infty e^{-\sigma v} Q_j(v)\,dv
   =\int_{\mathbb R}\frac{\zeta(1+\sigma)G_j(s)}
     {|s|^2|\zeta(1+s)|^2}\,\frac{d\xi}{2\pi}.                     \tag{7}
\]
To check this, first keep the finite set of primes in \(N_Z\). Plancherel applies to the two step functions with damping \(\exp(-\sigma v/2)\). Their transforms are \(1/s\) times their weighted divisor polynomials. The p factors for \(k_p=0\) are 1; for \(k_p=k\ge1\) they are \(1-p^{-s}\) and \(-p^{-(k-1)s}(1-p^{-s})\). At such p the cross product uses \((-1)^k\) from \(\lambda(N_Z)\); its average gives the last denominator in (6). The finite Euler averages can be interchanged with the integral as the polynomials are bounded at fixed Z independently of the exponents. For fixed \(\sigma>0\) the finite products converge absolutely and uniformly in \(\xi\), since each local difference from 1 is \(O(p^{-1-\sigma/2}+p^{-2})\). On the left, the absolute expectations at each v are \(\ll(1+v)^3\) by the same pair-of-divisors bound as in §3 (absence of a prime in the finite set can only lower the divisibility probability). Dominated convergence proves (7). The cross integral is real by conjugation symmetry.

The ratios in (6) are \(1+O(p^{-2})\) uniformly up to \(\sigma=0\), by matching the first-order term \((p^{-\sigma}-p^{-s}-p^{-\bar s})/p\). At the boundary \(G_-=G_+\). Define
\[
  D=\int_{\mathbb R}\frac{G_-(i\xi)}
        {\xi^2|\zeta(1+i\xi)|^2}\,\frac{d\xi}{2\pi},\quad
  C=\int_{\mathbb R}\frac{\Re G_\times(i\xi)}
        {\xi^2|\zeta(1+i\xi)|^2}\,\frac{d\xi}{2\pi}.                \tag{8}
\]
Here and below a removable point at zero is taken by continuity. Multiply (7) by \(\sigma\) and let it decrease to zero. Domination follows exactly as in L39 §4 by the pole of \(\zeta\) at 1 and by the PNT bound \(|1/\zeta(1+s)|\ll(2+|\xi|)^{1/3}\) for \(|\xi|\ge 1/10\). The limits are \(D,D,C\).

In fact \(0<C<D\). Pointwise \(|W_{p,\times}(i\xi)|\le W_{p,-}(i\xi)\), strictly when \(p^{i\xi}\notin\{1,-1\}\), a full-measure condition at 3. The argument of \(W_{p,\times}\) is bounded in absolute value by \(\arcsin(1/p)\), since a nonnegative real number is added to a positive multiple of \(1/(p+p^{i\xi})\). For \(p\ge7\) we can instead bound it by \(4/((p-1)(p-2))\), using the imaginary part and the lower bound \(b_p\) for the real part. Thus their sum of absolute arguments is at most
\(\arcsin(1/3)+\arcsin(1/5)+\sum_{n\ge7}4/((n-1)(n-2))<1.35<\pi/2\).
There is no zero Euler factor and the infinite tail of ratios converges absolutely. This gives strict positivity.

To pass to sharp v endpoints, both \(F_\pm=Q_-+Q_+\pm 2Q_\times\) are nonnegative by the finite model and (4): they are the limiting expectations of \((T_0\pm\lambda(N_Z)T_1)^2\). From (7),
\[
                \int_0^T F_\pm(v)\,dv
                     =(2D\pm2C+o(1))T.                              \tag{9}
\]
Indeed the measures \(e^{-u}F_\pm(Tu)du\) on \(u\ge0\), pushed forward under \(y=e^{-u}\), have moments of order \(k\ge0\) tending to \((2D\pm2C)/(k+1)\) by taking \(\sigma=(k+1)/T\). Polynomial approximation on \([0,1]\) gives weak convergence to the constant density, so integrate \(1_{y\ge e^{-1}}/y\) (its discontinuity has limiting measure zero). No unsigned Tauberian theorem is applied to the cross term itself.

## 5. From the model to one price per n

Use (5) with the full intervals. At each t the harmonic prime sum on d may be integrated with arbitrary log saving by ordinary PNT with its classical remainder and the polynomial variation in §3. Put \(d=\sqrt t e^{-v}\) in this integral. Since \(\log d=L/2+O(1+T)\) and \(\log(t+h)=L+O(1)\), the normalized price per \(Q_j\) is
\[
       \frac{2}{\mathfrak S}\int_0^T Q_j(v)\,dv+O(T^2/L+L^{-c}).
\]
Here \(\int_0^T |Q_j|\ll T\) by (9) and Cauchy. The other indices in (4) contribute \(O(L^{-c})\). Thus (9) proves (1) with all labels d counted. It remains essential to remove smaller d when there is a second prime \(p>d\).

As in L39 §4 write \(n=dpE\), \(E\le2e^{2T}\), \(u=\log(\sqrt n/d)\), and
\(D_E(v)=\sum_{a\mid E,\ \log a<v}\mu(a)\). For E=1, \(A=0\); otherwise
\[
 A(n)=-D_E(u)-D_E(\log E-u),\quad
 \sum_{1<E\le 2e^{2T}}\frac{\mathcal S(E)}E\int_{\mathbb R}|D_E(v)|^2dv
             \ll T^2,\qquad \mathcal S(E)=\prod_{p>2,p\mid E}(p-1)/(p-2),
\]
by L39 (6)–(7). For this **quadratic** cost, using a full unit jump allowance at every d would not suffice. Partition \(0<u\le T\) into cells of width \(\eta=L^{-10}\), extending the last cell to a full one. For given E,d and such a cell meeting the permitted range, p lies in an interval of length \(\asymp\eta X/(dE)\) and size \(\asymp X/(dE)=X^{1/2+o(1)}\), since \(p=d e^{2u}/E\). The two-root upper sieve costs
\[
              \ll \mathcal S(E)\eta X/(dE L^2)
\]
for \(p,dEp+h\) both prime. This uses the same elementary sieve as L37: sieve the two roots up to the interval length to a fixed small power; the count per squarefree sieve modulus is the interval length times its root density plus \(O(2^{\omega})\), regardless of its starting point. The factor \(\mathcal S(d)\) is bounded. For any cell the possible d are in an interval of bounded multiplicative ratio around \(\sqrt X e^{-u}\), of prime harmonic mass \(O(1/L)\). The sum of cell widths times the supremum of the square in each of the two arguments is bounded by a constant times \(\int |D_E|^2+\eta\tau(E)^2\), by its jump variation. Since \(\sum_{E\le 2e^{2T}}\mathcal S(E)\tau(E)^2/E\ll T^4\) by Euler products, the total normalized extra price even in absolute value is
\[
                        \ll (T^2+\eta T^4)/L=o(1).
\]
This finishes (1). These constants describe the second moment on a composite rim, not the number of twins there (which is zero). No sign estimate on the remaining smooth composites follows.

Finite checks in [rim-energy97.py](rim-energy97.py) test the true two-shift decompositions, nonmaximal labels and the local spectral factors, not the asymptotic.
