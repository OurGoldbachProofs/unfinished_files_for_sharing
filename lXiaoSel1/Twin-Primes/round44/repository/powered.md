# R44 · A powered fixed multiplier on two arbitrarily selected prime axes

**Paper derivation.** Keep the small-conductor projection of [R43 boosted](../../round43/repository/boosted.md) and [R4](../../round04/sieve/r4-sw-projection.md), but replace the nonzero-frequency input by elementary completion after a complementary-divisor substitution. The arrangement is inspired by the square preceding (4.6) in [Pascadi v2](https://arxiv.org/html/2505.00653v2#S4); no variable-residue version of his lemma is assumed. We use the ordinary Kloosterman bound as stated in [Maynard I, Lemma 13.3, p. 37](https://arxiv.org/pdf/2006.06572#page=37), the multiplicative large sieve and Iwaniec's linear sieve. No independence of arbitrary selectors is assumed. This is a prime **upper** bound, not an asymptotic.

## 1. Statement

Let \(L=\log X,\ a=\pm2,\ N=X^{.35},\ M=X^{.65}\), and \(1\le e\le X^{.02}\) be any odd integer. Use \(p\sim N,\ q\sim M\) prime, with \(\sim\) denoting the interval from one to two times the scale. Either coefficient may select an arbitrary subset depending on e, or more generally be in \([0,1]\). Use exactly \(S,G(e),\mathcal M_T\) of [R43 (1)](../../round43/repository/boosted.md), with \(T=L^B\) for B a sufficiently large fixed constant, and with these new prime ranges. Then uniformly
\[
 \sum_{p,q}\alpha_p\beta_q\,1_{\mathbb P}(epq-a)
 \le (200/51+o(1))\,\frac{S G(e)}{L}\mathcal M_T+o(X/L^3).            \tag{1}
\]
The additive error may be replaced by \(O_\eta(X/L^{A_0})\) for any fixed \(A_0>3\) upon increasing B and replacing the coefficient by \(200/51+\eta\) at fixed \(\eta>0\). Throughout \(X\) measures **pq**, not epq. In particular the log in (1) does not include e.

## 2. Large conductors and zero frequency

Define \(R_T(b)\) as in R43 §2, with arbitrary complex 1-bounded weights on both prime axes. We show for each A and all sufficiently large fixed B
\[
 \sum_{j\le X^{.346},\,v\le X^{.165}}\gamma_j\nu_v R_T(jv)
                              \ll_A X L^{-A},                         \tag{2}
\]
where both 1-bounded modulus weights vanish off integers coprime to \(2e\). Use the **original** long prime variable \(m=q\), not \(eq\). The target congruence is \(emn\equiv a\bmod jv,\ n=p\). Thus in the R4 argument each occurrence of the target class is \(a\bar e\) at the relevant modulus.

Here are the zero-frequency changes explicitly. Use dyadic \(j\sim J\) and \(v=d r\), where d is its part composed of primes \(<z_0=X^{1/(\log\log X)^3}\). The cost of \(d>y_0=X^{1/\log\log X}\) is negligible by R43 §2: now \(mn\), not \(emn\), is distinct and lies in a single residue class, so the uncentered bound is \(O(X/(jv))\), **without e**. Write \(d\sim D,\ r\sim R,\ s=jd,\ S_0=JD\), with the separated coefficient of r at fixed d denoted by \(\eta_{d,r}\), retaining the v restrictions. Then
\[
 S_0\le X^{.346+o(1)},\quad R\ll X^{.165},\quad S_0 R\ll X^{.511}.
\]
As in R43, conductors \(f\le T\) dividing sr all divide s and \(1/\varphi(sr)=(1+O(L/z_0))/(r\varphi(s))\). In R4 §2 use the character expression
\[
 U_{s,d}(\chi)=\sum_{r\sim R}\frac{\eta_{d,r}}{sr}
                          \sum_n\alpha_n\overline{\chi(a\overline{en})}
\]
on classes modulo s. The smooth square is taken over all m, **not** a sparse set of multiples of e. In the enlargement keep only j coprime to \(2e\). The single smooth progression is uniform since \(M/(sr)\gg X^{.139}\), and the full raw zero frequency is still (6) of R4: the compatibility condition is \(n_1\equiv n_2\bmod s\). The factor \(\chi(e)\) has modulus one, so the subtraction of the low energy and the entire large-sieve estimate (8) of R4 are unchanged. In particular after discarding high-divisor s as in that proof, the relative large-conductor cost in the square is
\(L^{O_A(1)}(1/T+S_0/N)\), with no power of e.

For clarity, the raw-square discards (5) of R4 still apply uniformly. For the needed integer divisor moments let \(u=mn\asymp X,\ B_u=eu-a\). For each fixed k,
\[
         \sum_{u\asymp X}\tau(B_u)^k\ll_k X L^{O_k(1)}.               \tag{3}
\]
Indeed \(B_u\le X^{1.03}\) eventually. Remove the at most nine prime factors \(>X^{1/9}\) counted with multiplicity. Group all others consecutively by multiplying until each block first exceeds \(X^{1/9}\), retaining a last shorter block. There are at most ten blocks, each \(\le X^{2/9}\). By submultiplicativity \(\tau(B_u)^k\ll_k\sum_{t\mid B_u,\ t\le X^{2/9}}\tau(t)^{10k}\). Every t here is coprime to e; each occurs on one residue class modulo t, proving (3) by the usual divisor moment bound. Cauchy with \(\sum\tau(u)^2\) covers the multiplicity of mn. All tuple weights in the discard proof are bounded by \(\tau(s)\tau(B_{mn_1})\tau(B_{mn_2})\) as before. Close pairs and common factors of \(r_1,r_2\) reduce the other congruence count in the same manner, since e is invertible. In the remaining discard a prime \(\ell\ge z_0\) divides \(s,r_2\) and \(\ell^2\mid B_{mn_2}\); necessarily \(\ell\ll X^{.165}\), so the count of possible u is \(O(X/z_0)\) by summing \(O(X/\ell^2)\) per prime. This establishes the same log savings as R4 before and after restoring the zero frequency.

## 3. Elementary bound for the nonzero frequencies

Off the discarded sets, \(n_1\ne n_2\), \(n_1\equiv n_2\pmod{s}\), \((r_1,r_2)=(r_2,s)=1\). The required simultaneous progressions determine \(m_0\bmod sr_1r_2\). Write \(c=n_1r_2,\ f=(n_1-n_2)/s\), allowing signed f. Then
\[
 \frac{m_0}{s r_1r_2}\equiv
 \frac{a}{e n_1s r_1r_2}
 +\frac{a f\,\overline{e n_2 r_1}}{c}
 -\frac{a\,\overline{s r_1 c}}{e}\pmod1 .                          \tag{4}
\]
The last fraction is zero modulo 1 when e is 1. In fact \(e m_0 n_1=a+k s r_1\) implies
\(k n_2 r_1\equiv a f\bmod c,\ k\equiv-a\overline{s r_1}\bmod e\).
The first congruence imposes integrality at \(n_1\) and the second progression; the second imposes integrality at e. All inverses exist by the discards, by coprimality with e and by prime sizes. Applying CRT to \(k/(e c)\) gives (4). There is no need for \((e,f)=1\).

Use the Poisson expansion of R4 §3 with a Gevrey-2 cutoff for the m sum. Frequencies are restricted to
\[
       1\le |h|\le H,\qquad H=L^6 O(S_0R^2/M);
\]
if the upper bound is below 1 there is no sum. Constants in H can be fixed large. The first phase of (4) may be dropped: per h the absolute phase error is \(O(|h|/(eNs r_1r_2))\ll L^6/(eX)\), against a pre-oscillation absolute mass \(O(MN^2/S_0)\) per h; even \(H\le X^{.026+o(1)}\) is harmless. The smooth transform \(\widehat\Phi(hM/(s r_1 r_2))\) has bounded supremum and bounded total variation in \(r_1\sim R\) uniformly in the outer variables and h, by rapid decay. Partial summation can be done by writing it as its right endpoint value and an integral of its derivative in \(r_1/R\); the derivative is bounded uniformly. Thus at fixed d,h we need only a common cutoff \(r_1\le tR\), independent of the other variables, with any remaining outside weight bounded. Factors \(1/(sr_1r_2)\) are normalized by \(1/(S_0R^2)\).

For each fixed h split \(r_1\) into unit classes \(\rho\bmod e\). The last phase in (4) now depends only on the outer variables and \(\rho\), so remove it by Cauchy. We spell out the resulting loss. Write \(\mathcal U_h\) for the normalized sum (without the outside \(M/(S_0 R^2)\)) at fixed d, h and cutoff. There are
\[
      \ll J N (N/S_0+1)R\ll N^2R/D
\]
outer choices \(j,n_1,n_2,r_2\). They are recovered uniquely from \(b=n_2,\ c=n_1r_2,\ f\), since \(n_1\) is the unique prime divisor of c exceeding N and \(j=(n_1-n_2)/(d f)\). In particular the bound \(r_2<N\) is used here. Write \(F=O(N/S_0)\). Cauchy over these choices and the residue gives
\[
 |\mathcal U_h|^2\ll \frac{e N^2 R}{D}
  \sum_{\substack{c\asymp NR\\(c,e)=1}}\sum_{0<|f|\le F}
  \sum_{\substack{b\sim N\\(b,c)=1}}\sum_{\rho\bmod e}^{*}
  \left|\sum_{\substack{r_1\sim R,\ (r_1,c)=1\\r_1\equiv\rho\bmod e}}
     \lambda_{r_1}\,
     \exp\!\left(\frac{2\pi i a h f\,\overline{e b r_1}}{c}\right)\right|^2.  \tag{5}
\]
Here \(\lambda\) includes the cutoff and d-dependent restrictions, has bounded modulus, and is independent of b,c,f and the other outer data. Indeed the only restriction left coupling \(r_1\) to the others was \((r_1,r_2)=1\), equivalent to \((r_1,c)=1\). No condition \((r_1,s)=1\) was inserted. All restrictions dropped **after** Cauchy concern outer tuples; terms in the enlarged sum are nonnegative. The star here denotes unit residues, not characters.

The diagonal of the outer sum on the right of (5) is \(O(N^2 F R^2)\). Off the diagonal, let r,t be the two different inner variables. Completion of the b interval modulo c and the ordinary Weil bound give
\[
 \left|\sum_{\substack{b\sim N\\(b,c)=1}}
   \exp\!\left(\frac{2\pi i a h f(\bar r-\bar t)\overline{e b}}c\right)\right|
   \ll \tau(c)\log(2c)\sqrt{c\,\gcd(c,a h f(t-r))}.
\]
Indeed \(N\ll c\), the normalized interval completion has Fourier \(\ell^1\) cost \(O(\log(2c))\), and the complete Kloosterman gcd is at most the stated one. For fixed nonzero \(z=a h f(t-r)\) of polynomial size,
\(\sum_{c\asymp NR}\sqrt{(c,z)}\ll NR\,\tau(|z|)\), by summing divisors of z. Summing over \(\rho\) counts an ordered inner pair at most once. Thus the off-diagonal is \(O(X^{o(1)}F R^2 (NR)^{3/2})\). Since \(D\gg1\), the squared ratio of the total after summing frequencies to the target \(MN^2/S_0\) at fixed d is bounded by
\[
 \frac{H^2\sup_h|\mathcal U_h|^2}{N^4R^4}
   \ll X^{o(1)}e H^2 F\bigl(R^{-1}+\sqrt{R/N}\bigr)
   \ll X^{o(1)} e\left(\frac{S_0 N R^3}{M^2}
                   +\frac{S_0 N^{1/2} R^{9/2}}{M^2}\right).           \tag{6}
\]
The exponents inside the parentheses are at most
\(.346+.35+3(.165)-1.30=-.109\) and
\(.346+.175+4.5(.165)-1.30=-.0365\), up to \(o(1)\). Even \(e=X^{.02}\) leaves .0165 in the squared bound. Summing over d costs only \(X^{o(1)}\), since \(D\ll y_0\). This proves the required nonzero-frequency bound and hence (2). Crucially the factor e in (5) was **not** used for the large-conductor or zero-frequency bounds.

## 4. From (2) to the sieve

Use [R43 §§3–4](../../round43/repository/boosted.md) with \(D_{\rm sieve}=X^{.510},\ z=D_{\rm sieve}^{1/2}\), split at \(X^{.345},X^{.165}\), and \(w=\exp(L^{.01})\). In (4) there, first impose coprimality with e separately on j,v. The exact small presieve uses only odd primes below w not dividing e. The \(<w\) Bonferroni modulus u remains \(<X^{.001}\), so it can still be joined to j. Absolute bounds use the distinct products pq in a single residue class, not an interval of length eX. Since every conductor in the retained sum is \(\le T<w\), the same \(\mu(f)/\prod_{r\mid f}(r-2)\) calculation holds for \((f,2e)=1\).

Two details concern the larger multiplier. First, if a large sieve modulus shares a prime \(r\ge w\) with e the actual count vanishes, and its centering summed over j,v costs at most
\[
               X L^{O(1)}\sum_{r\mid e,\ r\ge w}1/r
                            \ll X L^{O(1)}/w
\]
by harmonic summation and \(A_1\ll X\). Thus one can again use the full g on all odd primes during the artificial small-prime insertion and well-factorable sieve. Second, \(V_e(w)=V(w)G(e)(1+O(L/w))\) instead of exact equality, a negligible cost since \(G(e)\ll L^{O(1)}\) and (1) of R43 has at most \(T^2+1\) characters. The resulting price \(2/.510=200/51\) proves (1).

For the fixed local classes of [R43 one-change §2](../../round43/lead/one-change.md), suppose in addition \(e\equiv\pm1\bmod W,\ G(e)=1+o(1)\). In each legal macro rectangle the same Bessel and finite Euler calculation gives
\[
 \frac L{S_W}\mathbb E_{p,q} A(p)B(q)1_{\mathbb P}(epq+h)
     \ \le\ \frac{200}{51}\left(a_0 b_0+\frac1{R_*-2}\right)+o(1),     \tag{7}
\]
where \(R_*\) defines W and \(a=-h\). The omission of conductors sharing a factor with e does not affect the W part of the calculation and only restricts the Bessel sum on the other part. The normalization is still \(\log X\), not \(\log(eX)\).
