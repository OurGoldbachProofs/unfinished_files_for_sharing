# R13 | Paper 12: a fixed shift on FI primes is not a lower bound for twins

[12-fouvry-iwaniec-bombieri-vinogradov-and-artin/paper/main.tex](https://github.com/OurGoldbachProofs/anon-manuscript/blob/ffde79a89b96c8f37aa0bcf49f5bcbf573722112/12-fouvry-iwaniec-bombieri-vinogradov-and-artin/paper/main.tex#L40-L164), pinned ffde79a89b96c8f37aa0bcf49f5bcbf573722112. Paper-only; the local script and verification log do not constitute a proof. **Do not strip the hypotheses of this paper**: :164 invokes Dirichlet GRH and Dedekind ERH, used for the ray class and Perron inputs at :339,463,848,1323,1353 and Chebotarev at :1178–1197. The independent upper sieve in §3 below does not need them.

## 1. Input/output contract

Let \(F(u,v)=c_1u^2+c_2v^2\), coprime positive integers \(c_i\), \(D=c_1c_2\), \(u>0,v\in\mathbb Z\). Lines 41–76 define the local factors
\[
 r_F(p)=\#\{v:F(1,v)=0\bmod p\},\quad
 \Psi_F(q)=\prod_{p\nmid q}\frac{1-r_F(p)/p}{1-1/p},\quad
 H_F(q,a)=1_{(q,a)=1}\frac{\Psi_F(q)}{\varphi(q)^2}
 \sum_{b\in(\mathbb Z/q)^\times}\#\{v\bmod q:F(b,v)=a\bmod q\}.
\]
\(P_{1,F}\) counts **pairs** with \(\Lambda(u)\Lambda(F(u,v))\), compared with \(H_F\pi y/(2\sqrt D)\); \(P_{0,F}\) counts pairs with both u and the value prime, weight \(1/2\), compared with \(H_F I_F(y)/2\) for the two-log integral :61–63. Without F subscript, \(P_0\) counts **distinct** primes \(p=u^2+v^2\) with u prime (FI primes). Repeated/signed representations cannot just be counted as more distinct p.

* :79–88: for fixed \(\theta<1/8,\ J>0,C\ge0\), sum over every \(q\le x^\theta\) of \(\tau(q)^C\) times **max in a for each q** and sup in \(y\le x\) of absolute errors is \(O(x\log^{-J}x)\). Also for fixed diagonal F of any class number; uniform version \(u^2+Dv^2,\ D\le\log^{E_0}x\) gains \(D^{-1/2}\).
* :89–107: FI case \(1/8\le\theta<3/22,\ 4\theta-1/2<\sigma<1/4-3\theta/2\) with \(q=rs,\ r\le x^{\theta-\sigma},s\le x^\sigma\), count each q once. Now **sup in a is outside** the sum, though the y supremum stays inside. One may take \(\sigma=1/22\). A modulus with a divisor in a fixed closed subinterval of the allowed exponents is also covered. The fixed residues \(\pm2\) are permitted, but not arbitrary q-dependent choices of them without a separate split.

## 2. What +2 actually buys

For FI, \(\pi_F^*(X)=\Psi(1) M_0(X)\sim\kappa_0 X/L^2,\ L=\log X,\ \kappa_0=\pi\Psi(1)/2\). For a fixed even nonzero h use \(n=p+h,\ c=-h\). At odd primes \(r\nmid h\), \(h_r=g(r;c)=H(r,c)/\Psi(1)\) equals
\[
 \frac{r-1-\chi_4(r)-(c/r)}{(r-1)(r-1-\chi_4(r))}.
\]
Indeed there are \(r-\chi_4(r)\) norm-c pairs, and \(1+(c/r)\) with first coordinate zero. Here \(h_2=0\); \(h_3=1/3\) for h=+2 and \(2/3\) for h=-2. These are not the ordinary shifted-prime densities. With \(\mathfrak S(h)=\prod_r(1-h_r)/(1-1/r)\), :122–139 asserts at least \(5.27\,\mathfrak S(h)\pi_F^*(X)/L\) **squarefree \(P_6\)** values \(P^-(n)\ge X^{1/56}\) (at most six prime factors). The switched penalty :1404–1472 uses \(\Theta=1/8,Z=1/56,W=.102,Y=.30\), a limiting threshold below 6.3848 and the numerical enclosure via the delay equations. :1795 reports 5.275404469; we did not certify the numerics anew. The lower bound's scale is \(X/L^3\), not \(X/L^2\), and it need not contain one prime n. Example \(p=13=3^2+2^2,\ p+2=15\) is squarefree and composite, whereas \(p=29=5^2+2^2,\ p+2=31\) is prime. The examples only check the distinction. Infinitely many such true hits would suffice, but no such implication follows from \(P_6\).

The other tracks :113–161 concern primitive roots for nonsquare absolute base, relative order for \(|b|>1\), a larger prime factor \(P^+(p+h)>p^c\) on positive proportion for \(c<1/2-(3/8)e^{-7/8}\), a divisor sum with normalized limits in [0.25934,8.591] using both levels, and convergence in total variation of local divisibility profiles precisely when \(\log y=o(\log X)\). None asserts that n itself is prime. The primitive-root-one subfamily for 2 concerns \((p-1)/4\), not \(p+2\).

## 3. A separate unconditional consequence for the actual two-prime support

**Our elementary upper-bound transfer** combines the conic geometry of 12, the zero-frequency identity of [10](anon-matrix-08-12.md), and the elementary Selberg square displayed at [12:1374–1389](https://github.com/OurGoldbachProofs/anon-manuscript/blob/ffde79a89b96c8f37aa0bcf49f5bcbf573722112/12-fouvry-iwaniec-bombieri-vinogradov-and-artin/paper/main.tex#L1374-L1389). For \(h=\pm2\), unconditionally
\[
 \#\{p\in\mathcal P_{\rm FI}\cap(X,2X]:p+h\ \mathrm{prime}\}\ll X/L^3.
\]
Consequently terms with either endpoint FI can be dropped at \(o(X/L^2)\) in the standard true pair count. This gives **no** lower bound, no sign test on the other terms, and does not allow deleting all rough composites of this norm shape.

Bound by all pairs in a rectangle \(1\le u\le\sqrt{2X},\ |v|\le\sqrt{2X}\), dropping the lower/upper norm boundary after noting both prime values exceed \(z=X^{.003}\). The small coordinate \(u\le z\) costs \(O(z\sqrt X)\). For each odd prime \(r\le z\), forbid \(u=0\), \(u^2+v^2=0\) or \(u^2+v^2=-h\) modulo r. The respective counts are \(r,\ r+(r-1)\chi_4(r),\ r-\chi_4(r)\); the last follows by summing \(1+( (-h-u^2)/r)\), using the quadratic sum \(\sum_u\chi(u^2-d)=-1\) for \(d\ne0\). For general nonsquare d this last identity follows directly from the \(r-1\) solutions of \((u-w)(u+w)=d\), not by assuming d has a square root. The nonzero-norm and zero-norm conics are disjoint; their intersections with the line have size \(1+(-h/r)\) and 1. Thus
\[
 \rho(r)=3r+(r-2)\chi_4(r)-2-(-h/r),\qquad 0\le g(r)=\rho(r)/r^2<1.
\]
At r=3 the counts are 5 and 7 respectively for the two signs. For larger r the bound \(\rho(r)\le4r\) suffices. PNT in the two odd classes modulo 4 and Mertens give \(\prod(1-g(r))\asymp L^{-3}\), \(\sum g(r)\log r\le4\log z+O(1)\).

Use \(Y=X^{.05}\) in the [proof of (S)](03-extended-strip.md). The last log moment is below \(\frac12\log Y\), so its Selberg denominator G is at least half the reciprocal product. CRT modulo squarefree d gives error \(O(\rho(d)(\sqrt X/d+1))\) for the rectangular lattice count, \(\rho(d)\le 4^{\omega(d)}d\). The square uses lcm \(d\le Y^2\), multiplicity at most \(3^{\omega(d)}\), bounded weights. Its total error is at most
\[
 O\left(\sum_{d\le X^{.1}}12^{\omega(d)}(\sqrt X+d)\right)
 \ll X^{.6}L^{11}.
\]
The main mass is \(O(X/G)\ll X/L^3\). Counting representations in the upper bound only overcounts. The same estimate on a boundedly enlarged interval covers the other shifted endpoint.

**No structural shortcut.** The true pair mass supported on FI primes can be negligible relative to a putative full Hardy–Littlewood main term even if infinitely many such pairs exist. Conversely, a positive lower bound of the same smaller order for the \(P_6\) relaxation is compatible with zero prime hits. Neither observation repairs the RCI advantage inequality.
