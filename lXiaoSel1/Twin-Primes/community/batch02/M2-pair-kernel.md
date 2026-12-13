# M2 · Two distinct input labels in one Selberg square

**Local candidate for non-author review.** This computes a genuine pair statistic, not the square of a one-label mean. It isolates part of the positive small-input term in [R9](../../round09/sieve/r9-compensated-marker.md). It neither treats the large nonleast marker of [MB](../batch01/targets.md) nor recovers a twin lower bound. This is not the earlier routing of two **output** primes in [R9b](../../round09/sieve/r9-second-label.md).

## 1. A single theorem with two cutoffs

Let \(I=(X,2X]\cap\mathbb Z,\ L=\log X,\ j=\log L,\ y=L^8,\ Z=X^\alpha e^{-\sqrt L}\), with fixed \(0<\alpha\le 1/6\). Write \(M_0=X/L,\ H=\mathfrak S_2 X/L^2\) with \(\mathfrak S_2=2\prod_{p>2}(1-(p-1)^{-2})\). Set \(M(F)=\sum_I F(m)\), \(N(F)=\sum_I F(m)1_{m+2\ {\rm prime}}\). The prime indicator is on the **actual** shift by two. Use \(P^-(1)=\infty\), and for any \(W>0\) put
\[
 {\cal D}_W=\{d\le W:\ d\ge1,\ \mu^2(d)=1,\ P^-(d)>y\},
 \quad G_W=\sum_{d\in{\cal D}_W}1/\varphi(d).
\]
For \(d\in{\cal D}_Z\) let
\[
 \lambda_d=\frac{\mu(d)d}{\varphi(d)G_Z}
     \sum_{\substack{h\in{\cal D}_{Z/d}\\(d,h)=1}}1/\varphi(h),\quad
 U_Z(m)=1_{P^-(m)>y}\left(\sum_{d\in{\cal D}_Z,\ d\mid m}\lambda_d\right)^2.
\]
The coefficients vanish off \({\cal D}_Z\). They are bounded by one since the terms for \(h\) times all divisors of d occur disjointly in \(G_Z\).

Use a bounded real-valued weight F on \(0<a<b\le1\), Riemann integrable on every closed truncation \(a\ge\epsilon>0\) after extension by zero to the diagonal. Impose
\[
 F(a,b)=0\quad\hbox{when}\quad \alpha(2+a+b)>1/2.
\]
For distinct primes put \(a=\log p/\log Z,\ b=\log q/\log Z\), and define
\[
 R_F(m)=\sum_{\substack{y<p<q\le Z\\pq\mid m}}F(a,b),\qquad
 D(a,b)=a+\min(a,1-b).
\]
Then
\[
 \boxed{\quad
 \frac{M(U_ZR_F)}{M_0},\ \frac{N(U_ZR_F)}H
 \ \longrightarrow\ \frac1\alpha
 \int_{0<a<b\le1}F(a,b)D(a,b)\frac{da\,db}{ab}.\quad}                 \tag{1}
\]
Cases that will be useful:

* At \(\alpha=1/6\), retain only pairs \(pq\le Z\) and weight each by \(\log(pq)/\log(2X)\). Both normalized sums tend to **\(\log 2\)**.
* At \(\alpha=1/8\) all pairs fit. For the same weight with no product restriction both normalized sums tend to **\(5/4\)**. With weight one, both tend to **\(8(1+\pi^2/12)\)**. In particular after dividing by \(M(U_Z)\) or \(N(U_Z)\) instead, the respective averages of \(\binom{\omega_Z}{2}\) tend to \(1+\pi^2/12\), where \(\omega_Z(m)=\#\{y<p\le Z:p\mid m\}\).

## 2. The two surviving windows

Use independent Bernoulli variables \(X_p\) of means \(1/p\) for \(y<p\le Z\), \(X_d=\prod_{p\mid d}X_p\), and \(f=\sum_d\lambda_d X_d\). Expanding the defining coefficients gives
\[
 f=G_Z^{-1}\sum_{k\in{\cal D}_Z}\frac{\mu(k)k}{\varphi(k)}
                 \prod_{r\mid k}(X_r-1/r).
\]
For distinct p<q, condition on \(X_p=X_q=1\). On the basis vector indexed by k coprime to pq the contributions from k,kp,kq,kpq multiply the original coefficient by
\[
 c_k=1-1_{k\le Z/p}-1_{k\le Z/q}+1_{k\le Z/(pq)}.
\]
Thus \(c_k^2=1\) exactly in the two windows \(Z/p<k\le Z\) and \(Z/(pq)<k\le Z/q\). Elsewhere it vanishes. Orthogonality yields
\[
 J_{pq}:=\mathbb E[X_p X_q f^2]
   =\frac1{pqG_Z^2}\sum_{k\in{\cal D}_Z,\ (k,pq)=1}\frac{c_k^2}{\varphi(k)}.       \tag{2}
\]
The second window persists when \(pq>Z\), but the lower cutoff is now below one. Missing that change gives the wrong constant. Repeating p is *not* this calculation: \(X_p^2=X_p\) and only the one-label window remains.

Let \(V(y)=\prod_{p\le y}(1-1/p)\). The elementary harmonic convolution in [R9 §2](../../round09/sieve/r9-compensated-marker.md) gives
\[
 G_W=V(y)(\log W)_++O((\log y)^2)
\]
uniformly for \(0<W\le Z\), taking \(G_W=0\) when \(W<1\). For clarity, after factoring off the harmonic series, the local polynomials in the formal prime-power variable \(t\) are \(1-t/r\) for \(r\le y\) and \(1+(t-t^2)/(r(r-1))\) otherwise. Their coefficient product has total absolute mass \(O(\log y)\), first absolute log moment \(O((\log y)^2)\), and total signed mass \(V(y)\); comparison with harmonic sums proves the estimate. In (2) the coprimality removal costs at most \(G_Z(1/(p-1)+1/(q-1))\) inside the sum. Thus uniformly
\[
 J_{pq}=\frac1{pqG_Z}\left(D(a,b)+O_\alpha(j^3/L+1/y)\right).       \tag{3}
\]
The error still tends to zero after summing the harmonic weights of all pairs, which total \(O(j^2)\).

On \(a\ge\epsilon\), prime Mertens gives the limiting product measure \(da\,db/(ab)\) on rectangles, hence for the bounded Riemann integrand there. The omitted piece tends uniformly to zero: \(D\le2a\) and, for \(p\le Z^\epsilon\), \(\sum_{p<q\le Z}1/q\ll 1+\log(1/a)\). On successive bins \(2^{-i-1}\epsilon<a\le2^{-i}\epsilon\), \(\sum \log p/(p\log Z)\ll2^{-i}\epsilon\) by Mertens (empty bins contribute zero). The tail is \(O(\epsilon(1+|\log\epsilon|))\), as is its integral. The missing diagonal has no limiting mass.

## 3. Why these are actual sums over integers and shifted primes

Split F into nonnegative parts. Apply consecutive even and odd Bonferroni cuts of orders \(2J,2J+1,\ J=\lceil Cj\rceil\), to the roughness test, **before** expanding the nonnegative square and pair marking. Include 2 on the integer side, omit it on the true side since \(m+2\) is an odd prime. A small-prime modulus e has size \(\exp(O_C(j^2))\); the other modulus is \(k=[p,q,d,d']\). The product condition gives
\[
 ek\le \exp(O_C(j^2)) Z^{2+a+b}\le X^{1/2}\exp(-2\sqrt L+O_C(j^2)).
\]
The full modulus determines e and k separately. For \(s=\omega(k)\) the absolute coefficient of k is bounded by
\[
 \|F\|_\infty \binom{s}{2}\,4^2 3^{s-2}\ll_F 6^s.
\]
For a marked prime there are **four** memberships in d and d′ since neither is possible as well; each unmarked prime needs at least one membership. This also explains why p or q dividing d or d′ must not be discarded.

Integer rounding costs \(O_F(X^{1/2}L^{O(1)})\). For true primes the residue is 2 modulo ek and is reduced. Apply ordinary [Bombieri–Vinogradov](https://personal.science.psu.edu/rcv4/Bombieri.pdf) to prime counts at \(2X+2,X+2\) with savings \(L^{-A}\) for arbitrarily large fixed A, within the stated support. For discrepancies \(E_n\), Cauchy bounds the weighted sum by
\[
 \left(\sum_n|E_n|\right)^{1/2}
 \left(\sum_n36^{\omega(n)}|E_n|\right)^{1/2}
 \ll_A (X L^{-A})^{1/2}(XL^{38})^{1/2},
\]
using \(|E_n|\ll X L^2/n\) and \(\sum_{n\le X}36^{\omega(n)}/n\ll L^{36}\). Take A>50. The Bonferroni main-term tails on the small primes are negligible after choosing C large: their elementary symmetric sums of order h are at most \((O(j))^h/h!\), whereas the outer harmonic divisor cost is \(O_F(L^6)\). The large-prime denominator \(1/\varphi(k)\) in the true main term can be replaced by \(1/k\): the cost before the normalizing prefactor \(O(L V(y))\) is
\[
 \ll_F \prod_{y<p\le Z}(1+6/(p-1))-\prod_{y<p\le Z}(1+6/p)\ll L^6/y
\]
by telescoping. The independent-model sum is now precisely \(\sum FJ_{pq}\). Its prefactor is \(LV(y)\) for M, and \(LV(y)(1+O(1/L)+O(1/y))\) for N by the small-prime product identity and the prime counting main term. Since \(LV(y)/G_Z\to1/\alpha\), (3) proves (1).

## 4. The constants and what can be subtracted

On \(a+b\le1\), \(D=2a\). For the log weight the extra factor is \((a+b)\log Z/\log(2X)\), and \(\log Z/\log(2X)\to\alpha\). Integrating first in a gives the triangular value
\[
 \int_0^{1/2}3b\,db+\int_{1/2}^1(1/b-b)\,db=\log2 .
\]
On the entire region, the a part of D contributes \(3/4\) to the log-weighted integral. The other part contributes \(\tfrac12\log2\) below \(a+b=1\) and
\[
 \int_{1/2}^1(1-b)(\log(b/(1-b))+2-1/b)\,db
   =\tfrac12-\tfrac12\log2
\]
above it. Thus the sum is \(5/4\). With unit weight the first part contributes 1, and the second contributes
\[
 \log2+\int_{1/2}^1(1/b-1)\log(b/(1-b))\,db=\pi^2/12
\]
using \(v=(1-b)/b\) in the \(1/b\) term, \(\int_0^1(-\log v)/(1+v)\,dv=\sum_{n\ge1}(-1)^{n-1}/n^2\), and the elementary log integral for the other. The unmarked normalization \(1/\alpha\) follows by the same proof without labels, using \(\mathbb Ef^2=1/G_Z\).

Let W be the log-weighted pair sum at either cutoff with its allowed pair set. For \(m\in I\),
\[
 0\le W(m)\le
 \frac{(\omega_Z(m)-1)_+}{\log(2X)}
       \sum_{\substack{y<p\le Z\\p\mid m}}\log p
 \le(\omega_Z(m)-1)_+.
\]
The first inequality uses **all** distinct pairs to dominate the retained pairs; the second uses the squarefree radical dividing m. At \(\alpha=1/6\), subtracting \(U_ZW\) therefore leaves a pointwise nonnegative residual in the small term of R9 and removes the same \(\log2+o(1)\) from both normalizations. No second refund may be added to an earlier estimate already covering the small term. In particular this removes **zero net discrepancy**. It identifies a strictly smaller unresolved population rather than solving MB. The \(5/4\) evaluation uses a different square and cannot be subtracted from the original R9 cutoff.

Boundary and exact small-model tests: m2_check.py. This is not an empirical claim about the asymptotic rate of convergence.
