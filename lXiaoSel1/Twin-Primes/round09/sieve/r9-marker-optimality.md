# R9: an optimality certificate for the large labels at the ordinary BV ceiling

**Status: paper argument for independent audit.** This is a restricted no-improvement result, not a barrier to all twin-prime approaches. It sharpens the observation about dilution in [r9-compensated-marker.md](r9-compensated-marker.md): in the stated single-label class the integer side of that construction is already optimal up to an **additive** \(o(1)\). The odd-parity comparison is classical sieve logic. The point here is to make it work with positivity assumed only on the actual cofactor interval, while allowing q-dependent labels and a separate exact presieve.

## 1. Class and conclusion

Use \(I=(X,2X], L=\log X, j=\log L, M_0=X/L,\ M(F)=\sum_I F\),
\[
 8\le T=T_X\le j,\quad b=.5-1/T,\quad z=X^{1/6}e^{-\sqrt L},\quad
 y=L^8,\qquad c_T=\log((T+2)/(T-2)).
\]
For each prime \(z<q\le X^b\) put \(R=X/q,\ D=X^{1/2}/q\). Allow any real divisor kernel
\[
 A_q(h)=1_{P^-(h)>y_q}\sum_{\substack{d\mid h\\ d\le D}} a_{q,d},
 \qquad 1\le y_q\le y,\qquad
 a_{q,1}=1,\quad \sum_{d\le D}|a_{q,d}|/d\le L^C,                  \tag{1}
\]
with C fixed. One may drop indices having a prime divisor \(\le y_q\). No squarefreeness, sign pattern, factorability or algorithm generating these coefficients is required. Assume:
* \(A_q(h)\ge0\) for integers \(R<h\le2R\) (nowhere else is positivity assumed).
* For the **nonleast** formulation only, require \(P^+(d)<q\) for every contributing d, with \(P^+(1)=1\). This ensures \(A_q(h)=1\) if \(P^-(h)\ge q\), so there it suffices to impose nonnegativity when \(P^-(h)<q\).

For the full labeled sum \(W_A(m)=\sum_{z<q\le X^b,\ q\mid m} A_q(m/q)\), q prime, we prove
\[
 \boxed{\displaystyle\frac{M(W_A)}{M_0}\ge 4\log(T-2)-o(1).}       \tag{2}
\]
Keep the compensated small part \(U_z(m)(\omega_z(m)-1)_+\) exactly as in the [companion note](r9-compensated-marker.md), add the above large-label sum restricted to \(q>P^-(m)\), and call this test \(Q_A\). Under the nonleast hypothesis,
\[
 \boxed{\displaystyle\frac{M(Q_A)}{M_0}\ge 1+c_T+4\log(T-2)-o(1).} \tag{3}
\]
Both are attained to additive \(o(1)\) by the companion construction. Indeed \(z_q^2\le D\), its divisors consist of primes below q and the square expansion has \(\sum |a_{q,d}|/d\le\prod_{p\le z_q}(1+3/p)\ll L^3\). For \(T\to\infty\), \(c_T=o(1)\). The proof is on **integers**: (1) alone does not supply a BV theorem with arbitrary coefficients on shifted primes. It follows that replacing just the large kernels within the subclass whose shifted main terms are also paid to absolute \(o(1)\) cannot reduce the common base by a fixed amount either.

## 2. Embedding the short odd model into the actual interval

Fix q and let \(\rho=\log D\), so \(L/j\le\rho\le L/3+\sqrt L\). Take a prime
\[
 \ell\in [R/(D e^{\sqrt\rho}),\, 2R/(D e^{\sqrt\rho})],\qquad Y=R/\ell.
\]
Bertrand's theorem or the PNT supplies such a prime, with \(\ell>D\) since \(R/D=\sqrt X\) and \(q>z\). We have \(\log Y=\rho+\sqrt\rho+O(1)\). Thus for every integer \(Y<n\le2Y\),
\[
 A_q(n)=A_q(\ell n)\ge0;
\]
neither the presieve nor any divisor in (1) sees \(\ell\). In particular \(A_q(n)=1\) for primes in that short interval, since \(Y>D\). For \(\lambda(n)=(-1)^{\Omega(n)}\) it follows from the quantitative PNT that
\[
 \frac1Y\sum_{Y<n\le2Y}(1-\lambda(n))A_q(n)
 \ \ge\ \frac{2(\pi(2Y)-\pi(Y))}{Y}
 \ =\ \frac2\rho+O(\rho^{-3/2}).                                  \tag{4}
\]
The prime \(\ell\) is **only** for transferring nonnegativity. It is not inserted into the signed summation, and no primality assumption on \(q\ell n+2\) is used.

## 3. Uniform transfer of the two divisor means

Write \(V(w)=\prod_{p\le w}(1-1/p)\). For any fixed B the two means below agree with the same functional to \(O_{B,C}(L^{-B})\):
\[
 \frac1R\sum_{R<h\le2R} A_q(h),\qquad
 \frac1Y\sum_{Y<n\le2Y}(1-\lambda(n))A_q(n)
 \quad=\quad V(y_q)\sum_{d\le D}\frac{a_{q,d}}d+O_{B,C}(L^{-B}).     \tag{5}
\]
Here and below we have removed d with primes \(\le y_q\).

Indeed, for \(W=R\) with weight \(w=1\), or \(W=Y\) with weight \(w=1-\lambda\), and \(k\le D\exp(O_{B,C}(j^2))\),
\[
 \frac1W\sum_{\substack{W<n\le2W\\ k\mid n}}w(n)
 =\frac1k\left(1+O_{A,B,C}(L^{-A})\right)
\]
for every fixed A. In both cases \(W/k\ge\exp(\sqrt\rho/2)\) for large X. For the signed case use complete multiplicativity and \(\sum_{n\le v}\lambda(n)\ll_M v/\log^M v\) for all fixed M. The latter follows from \(\lambda(n)=\sum_{a^2\mid n}\mu(n/a^2)\) and the classical Mertens-function estimate, e.g. [Lee–Leong, Theorem 1.1, (9)](https://arxiv.org/pdf/2208.06141v5#page=2): split at \(a=v^{1/4}\) and bound the large-a tail by \(O(v^{3/4})\). The lower bound on \(W/k\) lets M exceed any fixed multiple of A.

For each individual d, use the two adjacent Bonferroni polynomials of orders \(2J,2J+1\), \(J=\lceil c j\rceil\), to impose the presieve. The pointwise multiplier \(w(n)1_{d\mid n}\) is nonnegative for either measure. Each small-prime product e is \(\le\exp(O_c(j^2))\), is coprime to d and contributes a divisor mean with \(k=de\). The absolute harmonic mass of all such e is \(O(1+\log y)=O(j)\); the gap in the main term is bounded by \((\sum_{p\le y}1/p)^{2J+1}/(2J+1)!\), smaller than \(L^{-B-C-2}\) for suitably large c. Taking \(A>B+C+3\), the presieved mean for fixed d is \(d^{-1}(V(y_q)+O_{B,C}(L^{-B-C}))\). Only **now** multiply by the possibly signed \(a_{q,d}\), paying (1). This proves (5).

Combining (4)–(5) yields the pointwise-in-q lower estimate
\[
 \frac1R\sum_{R<h\le2R} A_q(h)\ \ge\ \frac2{\log D}-O_C((\log D)^{-3/2}).  \tag{6}
\]

## 4. Summation and exact nonleast transfer

Set \(u=\log_X q\). The weighted error in (6) after normalization is at most \(O_C(L(L/j)^{-3/2}\sum_{z<q\le X^b}1/q)=o(1)\). Mertens with remainder \(O(1/\log x)\) and partial summation (variation \(O(j)\)) give
\[
 \frac{M(W_A)}{M_0}
 \ge \sum_{z<q\le X^b}\frac{2}{q(.5-u)}-o(1)
 =\int_{1/6}^b\frac{2\,du}{u(.5-u)}-o(1)
 =4\log(T-2)-o(1).
\]
This proves (2). For (3), observe the exact identity \(Q_A-Q=W_A-W_l\), where Q and \(W_l\) are the companion test and its full large-label sum. The deleted least-label terms are **identical** on both sides because \(P^-(m)=q\) forces \(P^-(m/q)\ge q\); this includes \(q^2\mid m\). Apply (2) and the companion mass calculations.

Consequently removing the logarithmic dilution requires a genuine change of class, e.g. extra distribution beyond the ordinary product-modulus ceiling with useful q weights, or labels whose signed compensation is only global and whose individual terms need not be nonnegative. This argument does not settle the correlation of the positive test with prime outputs.
