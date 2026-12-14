# R88e · A total-variation switch including the small and repeated labels, with no presieve

**Paper extension.** Combine the finite-difference mechanism of [LD10](../long-divisors/no-presieve.md) with the independent labels of [R88b](smooth-vector.md), in a different range. We can remove the roughness cutoff from both the labels and the test and keep a *growing* bound on the number of prime factors of a label. Neither d nor m is restricted by such a count. The short price is no longer simply \(2/a\): labels with small factors retain an Euler correction. This is a transfer, not a positive twin lower bound.

## 1. Statement and applications

Use \(I=(X,2X],L=\log X,\ell=\log L, v(t)=\log t/L,\ h=\pm2\) separately, \(P=1_{\mathbb P}\), \(H=\mathfrak S X/L^2\) and \([f]=H^{-1}\sum_{n\in I}P(n+h)f(n)\) as in LD10. Put
\[
 D=\sqrt X e^{L^{1/4}},\quad A=2X/D,\quad J_*=D/A,\quad
 k=\lfloor\ell/32\rfloor,\quad
 \mathcal L=\{1\le a\le A:2\nmid a,\ \Omega(a)\le k\}.
\]
All factorizations count repetitions. Define, with the first formula evaluated only on its support,
\[
\begin{split}
 c_a(t)&=1_{\{a\mid t,\ t\le D\}}\sum_{e\mid t/a}\frac{\mu(e)}{1-v(ae)},\quad W_a=\mu*c_a,\\
 E_a&=\frac1H\sum_{\substack{dm\in I,\ d>D,\ m>1\\P^+(dm)\le A}}P(dm+h)\,W_a(d)v(m),\\
 V_a&=\frac1H\#\{q\text{ prime}:a q\in I,\ a q+h\text{ prime}\},\\
 K_a&=\frac{2\,1_{\{a\le J_*\}}}{a}\prod_{p\mid a}\frac{p-1}{p-2}.
\end{split}
\]
Then
\[
 \boxed{\ \sum_{a\in\mathcal L}|E_a+K_a-V_a|=o(1).\ }                  \tag{1}
\]
The same estimate permits arbitrary adaptive complex scalar testing of the label vector, not a test chosen separately inside each residue class of n. Each d in \(E_a\) is composite and \(m<A\). Every q in \(V_a\) exceeds \(D/2>A\) eventually. For \(d/a\) squarefree and \(a\mid d\), \(\mu(d/a)W_a(d)\ge1/(1-v(a))\), by the finite-difference signs below. For the long sum no term by term sign is asserted on arbitrary d.

In particular \(\sum_{a>J_*}(E_a)_-=o(1)\) over these labels. For fixed \(a=1,3,9,15\), respectively, the eventual prices are \(2,4/3,4/9,16/45\). Dropping the 3-divisible or repeated labels would miss an order-one short entry. For the signed weight \(f'\) of [R88a](composite.md), the labels \(p>X^{.161}\) have zero K. Hence
\[
 B=2+E_1+o(1),\qquad
 R=-E_1+\sum_{p\le A,\ p\ {\rm odd\ prime}}w(v(p))E_p-2-m_*+o(1).
\]
For the latter, the balanced semiprime band \(A<p\le\sqrt{2X}\) costs \(O(L^{-3/4})\) by the two-form prime upper sieve, as in LD10. The vector is a different representation of the same budget. In particular the possibility \(E_1=-2+o(1)\) remains.

## 2. Uniform bookkeeping

Write \(b(a)\) for any complex weights of modulus at most one on \(\mathcal L\), extended by zero. Put \(c=\sum b(a)c_a,\ W=\sum b(a)W_a,\ z(n)=\prod_{p\le A}p^{\nu_p(n)}\) and \(F_b(n)=\sum_{d\mid z(n)}W(d)v(n/d)\). The identity of the short part is
\[
 W(d)=\frac{(\mu*b)(d)}{1-v(d)}\quad(d\le D),\qquad
 F_b(n)=b(z)+(v(n)-1)c(z)\quad (z=z(n)<n),                             \tag{2}
\]
since \(z\le D\) in the latter case and \(\mathbf1*W=c\). The inner finite difference has the integral
\[
 c_a(t)=\int_0^\infty
 e^{-(1-v(a\,\mathrm{rad}(t/a)))y}\prod_{p\mid t/a}(e^{-yv(p)}-1)\,dy
 \quad (a\mid t,\ t\le D).
\]
Consequently \(|c_a(t)|=O(1)\), or \(O(L^{-1/4})\) if any \(p\le Z_0=X^{L^{-1/4}}\) divides \(t/a\). The sign is \((-1)^{\omega(t/a)}\), giving the displayed sign bound in §1 by including \(t=a\) in the convolution. \(Z_0\) is a proof cutoff, not a test on \(E_a\).

We record three estimates, with constants independent of b.

* \(\sum_{a\in\mathcal L}1/\phi(a)\ll L^{.140}\). Rankin with \(s=1/32\) gives \(s^{-k}\prod_{2<p\le A}(1+\sum_{j\ge1}s^j/\phi(p^j))\ll L^{(1+\log 32)/32}\). Likewise \(\sum_{\Omega(a)\le k,\ a\le X,\ 2\nmid a}1/a\ll L^{.140}\).
* On \(\Omega(t)\le16\ell\), the number of labels dividing t is \(\ll L^{.227}\). Indeed it is at most \(\sum_{j\le k}{\lfloor16\ell\rfloor\choose j}\le512^k(1+1/512)^{16\ell}\le L^{(1+\log512)/32}\), using distinguishable prime occurrences. This estimate pays the **already combined** coefficient of a short d, not another label harmonic sum times that coefficient.
* For odd t, \(\sum_{t\le 2X,\Omega(t)>16\ell}\tau(t)/\phi(t)\ll L^{4-16\log2}\ll L^{-7}\). Indeed the Euler product for \(2^{\Omega(t)}\tau(t)/\phi(t)\) on odd primes is bounded by \(O(L^4)\), the \(p=3\) factor converging. This pays both the full-expression exception and any short coefficient discarded in BFI, since either \(X/t\) or \(X/\phi(t)\) costs at most the latter.

Here is the upper-sieve estimate used for at most k small factors. Let \(r\) be 1 or a prime \(A/2<r\le A\), and let t be an odd product of at most k factors \(\le Z_0\) so \(t\le Z_0^k=X^{o(1)}\). Then
\[
 \#\{l:rtl\in I,\ P^-(l)>Z_0,\ rtl+h\text{ prime}\}
 \ll\frac{H}{rt}L^{1/4+o(1)}.                                           \tag{3}
\]
Indeed up to \(X^{1/1024}\) exclude the root of \(rtl+h\) when it exists and up to \(Z_0\) also exclude 0. The two roots coincide only at 2; factors of rt cost at most \(O(\prod_{p\mid rt,p>2}(p-1)/(p-2))=L^{o(1)}\) by the usual primorial bound (or split the primes at L). The main product is thus \(O(L^{o(1)}/(L\log Z_0))\). To see that elementary upper sieving suffices, use the dyadic-log blocks and upper polynomial in [LD2 (5)](../../round86/long-divisors/rough.md) with \(r_0=6\), starting at \(X^{1/1024}\). Each block's sum of prohibited densities is at most 8 (separate 2), each survival product is bounded below by a positive constant, and the product of upper factors relative to survival is bounded by \(\exp(O(\sum_{i\ge0}8^{12+2i}/(12+2i)!))\). The total floor error is at most \(\sum_{d\le X^{28/1024}}2^{\omega(d)}=O(X^{.03})\), negligible compared with the required bound. The identical sieve with both roots active up to \(X^{1/1024}\) gives \(H L^{o(1)}/b_0\) for \(l,b_0l+h\) both prime and \(b_0\le X^{.51}\) odd.

## 3. Full sum

If \(z<n\), the q-prime terms of \(b(z)\) are exactly \(\sum_a b(a)V_a\) in the normalized sum. There can be at most two primes above A, with multiplicities. For the two-prime exception \(n=zpq\), \(A<p\le\sqrt{2X},\ z\le J_*\), (3)'s two-prime variant with \(b_0=zp\) and \(\sum1/z\ll L^{.140}\) bounds the total normalized price by \(O(L^{.140+o(1)}L^{-3/4})\).

For the last term in (2) it suffices to discard the odd tail \(\Omega(n)>16\ell\) by the third estimate in §2, since \(|c(z)|\ll\tau(n)\). When n has more than k prime factors \(\le Z_0\) counted with multiplicity, at least one remains in \(z/a\) for each contributing label. Thus \(|c(z)|\ll L^{.227-.25}\), which suffices by \([1]\ll L,\ |v(n)-1|\ll1/L\). Otherwise, write \(n=tl\) with t exactly the \(Z_0\)-smooth part of n. By (3) with \(r=1\) the normalized count is \(\ll L^{.25+.140+o(1)}\); multiply by \(O(L^{.227-1})\) for \(o(1)\).

If \(z=n\), then \(F_b(n)=\sum_{t\mid n}c(t)\Lambda(n/t)/L\). The contribution from higher powers is \(\ll L\sum_{t\le D}\tau(t)\sqrt{2X/t}\ll L^2\sqrt{XD}=o(H)\) in unnormalized counts. When \(n/t=p\) is prime, \(A/2<p\le A\); at most two such primes divide n, so the same high-\(\Omega(n)\) tail estimate suffices. If more than k small factors divide t, then \(|c(t)|\ll L^{.227-.25}\). Brun–Titchmarsh for \(pt+h\) in a fixed reduced class modulo p gives a normalized cost
\(\ll L^{.227-.25} L\sum_{A/2<p\le A}1/p=o(1)\).
On the remaining rows take out the \(Z_0\)-smooth part of t and apply (3) with \(r=p\). Their price is
\(\ll L^{.227+.25+.140+o(1)}\sum_{A/2<p\le A}1/p=o(1)\).
This proves \([F_b]=\sum b(a)V_a+o(1)\) uniformly.

## 4. The short price and its transition

Subtract \(\sum b(a)E_a\) from \([F_b]\). The remainder is exactly the portion \(d\le D,\ P^+(d)\le A\), since a long d forces \(m<A\). The \(d=n\) boundary is zero. In the short part \(W(d)v(n/d)=(\mu*b)(d)(1+(v(n)-1)/(1-v(d)))\). Discard the high-\(\Omega(d)\) tail as in §2. At each common endpoint the error of replacing the progression counts by \(1/\phi(d)\) times the full prime count is, after normalizing, at most
\[
 \ll L^{.227}\big(L^{-3} + L^{3/4-1}\big)=o(1)
\]
by [LD1 (4)](../../round86/long-divisors/ledger.md#2-true-short-side-main-term-and-moving-the-cut) (ordinary BV and [Fiorilli Thm 1.2](https://arxiv.org/pdf/1108.0439v1#page=2), BFI III). Partial summation uses the common variable for \(v(n)-1\), not separate maxima. Restore the discarded coefficients in the elementary model at negligible cost. No label harmonic factor is present in the preceding BFI error.

For odd \(a\le A\) put
\[
 \begin{split}
 M_a(T)&=\sum_{e\le T,\ 2\nmid e}\mu(e)\phi(a)/\phi(ae),\\
 M_{a,A}(T)&=\sum_{e\le T,\ 2\nmid e,\ P^+(e)\le A}\mu(e)\phi(a)/\phi(ae),\\
 N_{a,A}(D/a)&=\sum_{e\le D/a,\ 2\nmid e,\ P^+(e)\le A}
       \frac{\mu(e)\phi(a)}{(1-v(ae))\phi(ae)} .
 \end{split}
\]
The short model coefficient at \(b(a)\) is exactly
\[
       \frac{[1]M_{a,A}(D/a)+[v(n)-1]N_{a,A}(D/a)}{\phi(a)}.           \tag{4}
\]
For \(M=M_1\), [LD1 (3)](../../round86/long-divisors/ledger.md) gives rapid decay \(M(e^y)\ll_N(1+y)^{-N}\) and \(\int_0^\infty M(e^y)dy=\mathfrak S\). Inserting a replaces the local factor \(1-p^{-s}/(p-1)\) by \(1-p^{-s}/p\) precisely when \(p\mid a\). Thus
\[
 M_a(T)=\sum_{j\le T}R_a(j)M(T/j),\quad
 R_a(p^l)=\frac{1_{p\mid a}}{p(p-1)^l}\quad(l\ge1)
\]
for multiplicative \(R_a\). The product \(\sum R_a(j)j^{1/4}\ll1\) uniformly in all odd a, by \(p^{1/4}/(p-1)<1\) and summability of \(p^{-7/4}\). It follows by splitting at \(\sqrt T\) that \(M_a\) has the same arbitrary rapid decay uniformly, and its integral is
\[
 \int_0^\infty M_a(e^y)dy=\mathfrak S\prod_{p\mid a}\frac{(p-1)^2}{p(p-2)}.
\]
Since \(A^2>D\), for \(1\le T\le D\) exact exclusion of one large prime gives
\[
 M_{a,A}(T)=M_a(T)+\sum_{A<p\le T}\frac{M_a(T/p)}{p-1}
           =M_a(T)+\int_0^{(\log(T/A))_+}\frac{M_a(e^y)}{\log T-y}\,dy+O_N(L^{-N}).
\]
Take an empty integral as zero. The plus sign comes from removing a negative prime factor. PNT and partial summation are uniform since the variation of \(M_a\) up to T is at most \(\sum_{e\le T}1/\phi(e)=O(1+L)\). Consequently \(\int_0^{\log D}|M_{a,A}(e^y)|dy\ll1\) (the extra integral is uniformly \(O(1/L)\)). At \(T=D/a\ge J_*\) the first term is rapidly small and \(M_{a,A}(D/a)\ll1/L\), so Abel gives \(N_{a,A}(D/a)=O(1/L)\).

In the integral at \(D/a\), the denominator lies between \(\log A\) and \(\log D\). Using \([1]=L/\mathfrak S+O(1)\) from PNT and \([v(n)-1]=O(1)\), (4) is
\[
 \frac{2}{\mathfrak S\phi(a)}
 \int_0^{(\log(J_*/a))_+} M_a(e^y)\,dy
 +O\big(L^{-3/4}/\phi(a)\big).
\]
This is summable with \(o(1)\) total error. For \(a\le J_* e^{-L^{1/16}}\) extend to infinity by rapid decay; for \(a>J_*\) the integral vanishes. The transition costs \(o(1)\): for each remaining label write \(a=pr\) with p its largest prime. Then \(\log p\gg L^{1/4}/k\), and for fixed r the allowed log-p interval has length \(L^{1/16}\). PNT or dyadic upper bounds give
\[
 \sum_{J_* e^{-L^{1/16}}<a\le J_*,\,a\in\mathcal L}\frac1{\phi(a)}
 \le\sum_{r\in\mathcal L}\frac1{\phi(r)}
    O\!\left(\frac{k L^{1/16}}{L^{1/4}}\right)
 \ll k L^{.140-3/16}=o(1).
\]
Here \(1/\phi(pr)\le1/(\phi(p)\phi(r))\) even for \(p\mid r\). The extended integral now gives \(K_a\) exactly. Taking the dual supremum over b gives (1).

## 5. Arithmetic replay

Run **py -3 -B small_vector_check.py**. The finite diagnostic takes \(X=65536,D=2048,A=64,k=3\) (not the asymptotic cutoff), retaining all 32 odd labels with at most three prime factors. Prime logarithms are discretized once and extended completely additively, so every identity checked thereafter is rational. The script verifies the modified Euler coefficients including repeated primes, (2), the prime-power expression for the smooth part, \(m<A\), sign for squarefree quotients, the two-giant exception and the label prices. It checks 18,623 / 18,660 true shifted rows with label multiplicity; 10,231 / 10,060 nonzero long terms include 6,327 / 5,959 nonsquarefree d. The 704 / 718 double-giant rows are *not* suppressed in the finite test. It does not test the asymptotic distribution theorem.
