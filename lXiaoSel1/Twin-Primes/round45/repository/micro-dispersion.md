# R45 · A subpower prime axis against an arbitrary long prime axis

**Paper lemma (distribution only).** This is the [R44 dispersion](../../round44/repository/powered.md) with the two long modulus factors, not the small prime variable, supplying the completion. It uses the multiplicative large sieve and the ordinary Weil bound (e.g. [Maynard I, Lemma 13.3, p. 37](https://arxiv.org/pdf/2006.06572#page=37)). In particular no variable-residue version of a Siegel–Walfisz or Pascadi theorem, and no relation of the sizes of the two long modulus factors to the small prime, are assumed. The subsequent upper sieve is separate.

## 1. Statement

Let \(NM\asymp x,\ L=\log x,\ 0<\delta<1\) fixed, and
\[
 c_0 L^\delta\le \log N\le C L^\delta,\qquad w=\exp(L^{\delta/10}).
\]
Here \(c_0>0\) and C are fixed; \(c_0=1/2\) is allowed and C can be \(16^{k+1}\) with k fixed. Write \(n\sim N,m\sim M\) for primes in the two intervals from one to two times the indicated scale. An external scale \(X=M\) is allowed: it is x, **not** \(ex\), that measures the product of the two prime axes. Fix an odd \(1\le e\le x^{.02}\) and \(a=\pm2\). For arbitrary complex 1-bounded weights define
\[
 R_T(b)=\sum_{n,m}\alpha_n\beta_m
 \left(1_{emn\equiv a\bmod b}-
 \frac1{\varphi(b)}\sum_{\substack{f\mid b\\f\le T}}
  \sum_{\chi\bmod f}^{*}\chi(emn)\overline{\chi(a)}\right).
\]
The star means primitive characters, including the conductor one character. For \(T=L^B\), each fixed A and all sufficiently large fixed B depending on A, we have
\[
 \sum_{j\le N^{.1},\ r\le x^{.36},\ s\le x^{.15}}
       \gamma_j\lambda_r\nu_s R_T(jrs)\ll_{A,B,c_0,C,\delta} x L^{-A}.     \tag{1}
\]
The three further coefficients are arbitrary complex 1-bounded; all five coefficients may depend on e and x. Restrict to \((jrs,2e)=1\); j has only primes \(<w\) while r and s have only primes \(\ge w\). No coprimality between r and s, squarefreeness, or explicit omission of primes in the n interval is required. Empty products are allowed. All restrictions to shorter subintervals of the axes are uniform by zero extension. In particular A may be taken larger than 5 by any fixed amount.

## 2. Projection with no power loss

Split into dyadic \(j\sim J,\ r\sim R,\ s\sim S\) (the unit cell may start at \(1/2\)); absorb the fixed powers of L by starting with a larger A. Write \(u=rs,\ \eta_u=\sum_{rs=u}\lambda_r\nu_s\) with these restrictions. The few primes \(n\mid e\) can be dropped initially: there are \(O(L)\) and for fixed n the uncentered count at b is at most \(M/b+1\) (zero if n is not a unit). The center costs at most \(M T^2/\varphi(b)\). Summing gives \(O(x L^{O_B(1)}/N)\). Below \(\alpha_n=0\) there. Every small conductor dividing \(ju\) divides j, hence the characters can be read modulo j. Replacing \(1/\varphi(ju)\) by \(1/(u\varphi(j))\) incurs relative \(O(L/w)\) per term before cancellation. This costs \(O(xL^{O_B(1)}/w)\).

Let
\[
 F_j(m)=\sum_{u,n}\eta_u\alpha_n1_{emn\equiv a\bmod ju},\qquad
 U_j(\chi)=\sum_{u,n}\frac{\eta_u}{ju}\alpha_n
           \overline{\chi(a\overline{en})},\qquad
 G_j(m)=\frac j{\varphi(j)}
      \sum_{\substack{\chi\bmod j\\\mathrm{cond}(\chi)\le T}}U_j(\chi)\chi(m).
\]
In \(U_j\) the inverse is modulo j. In \(F_j\) the progression exists only for \((n,u)=1\); this exception will be retained until the zero frequency is extended. The new center equals \(G_j\) on the original m support. By Cauchy on \((j,m)\) it suffices to prove arbitrary log saving relative to \(MN^2/J\) in
\[
   W=\sum_j\sum_{m\in\mathbb Z}\Phi(m/M)|F_j(m)-G_j(m)|^2
\]
where j retains its support and \(\Phi\) is a fixed smooth nonnegative Gevrey-2 majorant on \([1,2]\), supported in \([1/2,3]\). The smooth m sum is not a sum over multiples of e.

Poisson in the mixed and center squares gives, for each of
\(\sum F\overline G,\sum |G|^2\) with the smooth weight, up to arbitrary log savings,
\[
 \widehat\Phi(0) M \sum_j\frac j{\varphi(j)}
               \sum_{\mathrm{cond}(\chi)\le T}|U_j(\chi)|^2 .            \tag{2}
\]
Indeed \(M/(ju)\ge x^{.49-o(1)}\), and one uses the single progression or orthogonality on j. Completing the mixed main term to \(U_j\) costs \(O(MN^2 L^{O_B(1)}/(JN))\): for each n,
\(\sum_{r,s:n\mid rs}1/(rs)\ll1/n\) on these dyadics.

Here are precise raw-square exclusions. Use \(A_i=emn_i-a\), \(i=1,2\), and base tuples \((m,n_1,n_2,j)\) with \(j\mid A_1,A_2\). Multiplicities in the expansion are at most \(\tau(A_1)^2\tau(A_2)^2\); their squares sum to \(\ll (MN^2/J)L^{O(1)}\) over the base. Indeed bound the product by a sum of eighth powers; given \(m,n_i\), j has at most \(\tau(A_i)\) choices and the other prime has \(O(N/J)\) choices. Now use [R44 (3)](../../round44/repository/powered.md) on \(mn_i\asymp x\), with an additional \(\tau(mn_i)\) by Cauchy. This step is uniform in e: only divisors \(t\le x^{2/9}\) are needed there, each in a single invertible class for the product.

Discard \(n_1=n_2\), and discard \((u_1,u_2)>1\). The first event has \(O(MN L^{O(1)})\) base tuples. For the second choose a prime \(\ell\ge w\) dividing both u's, hence \(j\ell\mid A_1,A_2\); after \(m,n_1\) there are at most \(\tau(A_1)^2\) choices of \(j,\ell\) and then \(O(1+N/(Jw))\) possibilities for \(n_2\) by the residue class. Cauchy gives arbitrary log saving since \(N/J\) and w exceed every fixed log power. No nontrivial cancellation is used in these discards.

The remaining two progressions are compatible precisely for \(n_1\equiv n_2\bmod j\), and then give one class modulo \(j u_1u_2\). At frequency zero restore all discarded terms and all \((n_i,u_i)>1\) in the expression
\[
 \widehat\Phi(0) M
 \sum_j\sum_{u_1,u_2}\frac{\eta_{u_1}\overline{\eta_{u_2}}}{j u_1u_2}
       \sum_{n_1\equiv n_2\bmod j}\alpha_{n_1}\overline{\alpha_{n_2}}.
\]
The relative errors on the \(MN^2/J\) scale are \(O(J/N)\) for equality, \(O(\sum_{\ell\ge w}\ell^{-2})\) for a shared prime, and \(O(1/N)\) for the unit condition by the same dyadic harmonic bound. Orthogonality gives (2) with **all** conductors. Subtracting (2) leaves the high-conductor energy. The harmonic sum of \(|\eta_u|/u\) is bounded. A primitive conductor \(f\sim D>T/2\) occurs \(O(J/D)\) times, its induction losing no n since \(j<N\); the factor from e has modulus one. The multiplicative large sieve therefore bounds the remaining energy by
\[
 \ll \frac{M L^{O(1)}}{J^2}\sum_D\frac J D (N+D^2)N
 \ll \frac{MN^2}{J}L^{O(1)}(1/T+J/N).
\]
Here the sum is dyadic up to \(2J\); the log exponents in this last display are independent of B. There has been no power loss in e.

## 3. Completion on the large modulus factor

It remains to bound the nonzero frequencies of the compatible raw progressions before restoration. Put
\[
       c=n_1r_2s_2,\qquad f=(n_1-n_2)/j\ne0.
\]
Exactly as in [R44 (4)](../../round44/repository/powered.md), their simultaneous representative satisfies
\[
 \frac{m_0}{j u_1u_2}
 \equiv \frac{a}{e n_1 j u_1u_2}
     +\frac{a f\,\overline{e n_2 r_1s_1}}c
     -\frac{a\,\overline{j r_1s_1 c}}e\pmod1.                          \tag{3}
\]
Indeed \(e m_0 n_1=a+kju_1\) gives \(kn_2u_1\equiv af\bmod c\) and \(k\equiv-a\overline{ju_1}\bmod e\). These congruences and CRT for \(k/(ec)\) prove the formula; the last term is zero for \(e=1\). The inverses exist: \(n_1\ne n_2,\ (n_i,u_i)=1,\ (u_1,u_2)=1,\ (e,j u_1u_2 n_1n_2)=1\). In particular \(n_1\mid u_2\) or \(n_2\mid u_1\) does **not** invalidate (3). We require no squarefree condition on c.

Poisson with this representative has amplitude
\(M\widehat\Phi(h M/(j u_1u_2))/(j u_1u_2)\) and phase \({\rm e}(h m_0/(j u_1u_2))\), where \({\rm e}(t)=\exp(2\pi i t)\). By Gevrey decay the tail beyond
\[
             1\le |h|\le H=C_0 L^6 J R^2 S^2/M
\]
is negligible. If \(H<1\) there is no sum. Otherwise \(H\le x^{.02+o(1)}\). The first phase in (3) times h is \(O(L^6/(e x))\); dropping it is harmless even after multiplying the absolute pre-oscillation mass \(O(MN^2/J)\) by H.

Fix \(j,n_1,n_2,h\) for the next bound. Normalize the amplitude by \(M/(J R^2 S^2)\). As a function of \(s_1/S\) the remaining smooth factor and its derivative are bounded uniformly in the outer variables by rapid decay. Write it as a right endpoint value minus the integral of its derivative times a common cutoff \(s_1/S\le t\), \(1\le t\le2\). Thus it suffices at each t to handle any bounded outer weight and an inner coefficient \(\nu'_{s_1}\) of modulus at most a fixed constant, supported on the original s range and independent of \(r_1,r_2,s_2\). Split \(s_1\) into unit classes \(\rho\bmod e\). The third phase in (3) is constant in each such inner sum and leaves no trace in its squared modulus.

Write \(\mathcal U\) for the normalized oscillatory sum at these fixed parameters (the \(M/(JR^2S^2)\) is not included). Cauchy over at most \(O(e R^2 S)\) outer choices \(r_1,r_2,s_2,\rho\), putting \(b=r_1\), gives
\[
 |\mathcal U|^2
 \ll x^{o(1)}e R^2 S
 \sum_{\substack{c\asymp NRS\\(c,e n_2)=1}}
 \sum_{\substack{b\sim R\\(b,c)=1}}\sum_{\rho\bmod e}^{*}
 \left|\sum_{\substack{s\sim S,\ (s,c)=1\\s\equiv\rho\bmod e}}
  \nu'_s\,{\rm e}\!\left(\frac{a h f\,\overline{e n_2 b s}}c\right)
 \right|^2.                                                         \tag{4}
\]
The star now means unit residues. To justify enlarging the sum, the only coupling of the inner s to the outer factors besides its residue is precisely \((s,c)=1\): no requirement \((s,b)=1\) is inserted. The two factors \(r_2,s_2\) of \(c/n_1\) have multiplicity at most \(\tau(c)=x^{o(1)}\). All remaining restrictions are dropped on the nonnegative outer square. The exclusion \((c,e n_2)>1\) is kept and is independent of b.

The diagonal in the sum on the right is \(\ll x^{o(1)}R^2 S^2\), since each s lies in only one residue class. For two different inner variables \(s,t\) the b sum, by completing the interval modulo c, has absolute value at most
\[
 O\!\left(\tau(c)\log(2c)\sqrt{c\,(c,a h f(t-s))}\right).
\]
Indeed \(R\ll c\); the normalized interval Fourier coefficients have \(\ell^1\) norm \(O(\log(2c))\), the inverse coefficient of the Kloosterman sum is \(a h f(t-s)\overline{e n_2 s t}\) modulo c, and one applies the ordinary Weil bound. For fixed \(z=a h f(t-s)\ne0\) of polynomial size,
\(\sum_{c\asymp NRS}\sqrt{(c,z)}\ll NRS\,\tau(|z|)\) by the divisor bound. Summation over \(\rho\) counts each ordered inner pair at most once. Consequently the off-diagonal in the right hand sum is \(\ll x^{o(1)} S^2(RS)^{3/2}\).

There are \(O(N^2)\) choices of \(j,n_1,n_2\) under the congruence modulo j. Inserting (4), multiplying by H and the exterior amplitude, and squaring the ratio to \(MN^2/J\), yields
\[
 \frac{H^2\sup|\mathcal U|^2}{R^4S^4}
 \ll x^{o(1)} e H^2\left(\frac1S+\sqrt{\frac S R}\right)
 \ll x^{o(1)}e\left(\frac{R^4 S^3}{x^2}
                       +\frac{R^{7/2} S^{9/2}}{x^2}\right)
 \le x^{-.045+o(1)}.
\]
The exponents before e are respectively \(-.11,-.065\); both expressions increase with R and S. This power saving, unlike the high-conductor estimate, permits a single factor e in the square. It proves (1), including uniformity over independently colored prime subsets. It gives no removal of the small-conductor term.
