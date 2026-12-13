# R2 / literature: two-factor remainder estimate for product shells

**Status:** paper derivation for independent checking, using the stated distribution and linear-sieve theorems below. A bound on a composite shell, *not* on the truth of twin primes. No use of a signed estimate for the true prime indicator. No novelty or verification claim.

## Consumer

Use the [lead's dyadic convention](../../round01/lead/B1-contract.md): \(I=(X,2X]\), \(L=\log X,\ M_0=X/L,\ S=2\prod_{\ell>2}(1-(\ell-1)^{-2}),\ t=S/L,\ H=tM_0\). Let \(E_k\subset I\) require exactly \(k\) prime factors with multiplicity, all \(>X^a\), \(a>0\) fixed. Let \(N(E)\) count \(m\in E\) with \(m+2\) prime. A subregion of a shell may be selected by fixed linear inequalities on the ordered factor exponents, with the usual null-boundary requirement for its limiting mass.

**Grouped shell bound.** Suppose the prime factors in a region of \(E_k\) can be partitioned into two nonempty groups such that the first product has exponent \(u=\log n/L\) satisfying
\[
   d_0\le\min\{1-u,\ (2+3u)/5\}+o(1) . \tag{G}
\]
Here \(0<d_0<1\) is fixed, the error is uniform, and the partition is allowed to **vary between boxes**. For the region \(E\) and its mass \(|E|=(c_E+o(1))M_0\),
\[
   \limsup_{X\to\infty}N(E)/H\le (2/d_0)c_E. \tag{U}
\]
For the applications in this note \(d_0\ge.55\). Smaller levels can of course be replaced by classical estimates where stronger.

### 1. Two exact literature inputs

* [Pascadi v2, Def. 4.3, Prop. 4.4, (4.15)](https://arxiv.org/html/2505.00653v2#S4) controls the signed residual for \(nm\equiv a'\pmod{q_1q_2q_3}\), centered by \(1_{(nm,q_1q_2q_3)=1}/\varphi(q_1q_2q_3)\), when \(NM\asymp X\), the \(n\)-coefficient is Siegel--Walfisz and supported on \(P^-(n)\ge X^{1/(\log\log X)^3}\), and the two product coefficients and three modulus coefficients have absolute value at most 1. The modulus coefficients must be supported on \((q_i,a')=1\). For \(\epsilon>0\) the conditions are
\[
 Q_1\le N X^{-\epsilon},\qquad N^2Q_2Q_3^2\le X^{1-15\epsilon},
 \qquad N^2Q_2^5Q_3^2\le X^{2-40\epsilon}.
\]
The error is \(O_{A,\epsilon,a'}(X/L^A)\) for each fixed \(A>0\). We use \(a'=-2\) (since the product **plus** two is being sifted) and \(Q_3=1/2\), \(\nu_1=1\): Pascadi's convention is \(Q<q\le2Q\), and \(Q_3\gg1\) means bounded below by a positive absolute constant. No large lower bound on \(Q_3\) occurs. This is a *progression residual for the product*, not a bound with \(\Lambda(nm+2)\) directly.
* [Lichtman, Def. 2.1 and Thm. 2.10, pp. 5, 8](https://arxiv.org/pdf/2109.02851#page=5), restating the Iwaniec linear sieve: for fixed small \(\eta>0\), \(D\) sufficiently large and \(s>1,\ z=D^{1/s}\), the upper estimate has main factor \(V(z)(F(s)+O(\eta))\) and a signed remainder with at most \(\exp(\eta^{-3})\) well-factorable pieces of level \(D\). Each piece can be written, for **every** positive split \(D=D_1D_2,\ D_i\ge1\), as \(\gamma_1*\gamma_2\), where \(|\gamma_i|\le1\) and \(q_i\le D_i\) on its support. In particular each piece is 1-bounded by using a trivial split. We need only **two** factors, and make no claim that the standard Rosser coefficients are triply well-factorable.

### 2. Prime boxes and Siegel--Walfisz

Partition \((X^a,2X]\) into geometric cells of ratio \(1+L^{-5}\) (clip the boundary cells). Discard all products with two primes in the same cell: even summing over integer candidates \(r,s\) with \(r\le s\le r(1+L^{-5})\), their count is at most
\[
 O\Bigl(X\sum_{X^a<r\le2X}(rL^{-5}+1)/r^2\Bigr)
 =O(XL^{-4}+X^{1-a})=o(H).
\]
This also discards repetitions. Order the remaining cells strictly and take outer boxes meeting the desired region, \(O_k(L^{6k})\) in number. For each nonempty intersection select a witness partition as in (G); the same partition works to \(o(1)\) on its entire box because the exponents vary by \(O_k(L^{-6})\). The cells are disjoint, so each product has a unique representation in this ordered box. The ordered outer boxes have total mass \((c_E+o(1))M_0\): their products lie in an \(O_k(XL^{-5})\) enlargement of \(I\), with the region expanded by \(o(1)\) in exponent coordinates. The latter costs \(o(M_0)\) by the reciprocal prime-measure argument in [the two-shell count, Sec. 2](../../round01/repository/two-shell.md) and the null-boundary hypothesis. For the full shell only the endpoint enlargement matters.

On one box let \(\alpha_n,\beta_m\) be the characteristic functions of the grouped products, supported respectively in \((N,2N]\) and \((M,2M]\) with \(NM\asymp X\). They are 1-bounded by unique factorization and disjointness of the prescribed prime cells; all factors are \(>X^a\). Write \(u=\log N/L\), changing the witness exponent by \(o(1)\) only.

For Def. 4.3 fix a modulus \(q\), a reduced class \(b\bmod q\), and an auxiliary coprimality restriction \((n,f)=1\). If \(q\ge(\log X)^{2A+6}\), the elementary bound \(O(N/q+1+N/\varphi(q))\), using \(\varphi(q)\gg\sqrt q\), suffices. Otherwise fix all but one of the prime factors of \(n\), with their product \(v\). Terms with \((v,fq)>1\) drop out of both class and reduced-class mean. The last prime runs over a fixed cell of size parameter \(P\gg X^a\) in a single reduced class modulo \(q\). The classical Siegel--Walfisz theorem at its two endpoints gives \(O_A(P L^{-A-2})\) discrepancy against the mean over reduced classes. Excluding primes dividing \(f\) costs at most \(O(\tau(f))\) per fixed product. There are \(O(N/P)\) choices for \(v\); hence the discrepancy is \(O_A(\tau(f)N L^{-A})\) uniformly over our boxes. This also covers single-prime \(n\). The theorem is applied with arbitrary fixed savings and a fixed log-power modulus range, never requiring a prime asymptotic on a vanishing relative interval. See e.g. [Zorin-Kranich, Thm. 5.4](https://arxiv.org/pdf/1403.4085#page=17) and partial summation.

### 3. Paying the signed remainder

Take \(d=d_0-\delta\) with any sufficiently small fixed \(\delta>0\), \(\epsilon=\delta/100,\ D=X^d,\ D_1=N X^{-2\epsilon},\ D_2=D/D_1\). If \(D_1>D\), replace \(D_1\) by \(D\) and \(D_2\) by 1: alternatively, at \(d_0\ge .55\) as used below, (G) already implies \(u\le.45+o(1)\), so this case is absent. In the general statement restrict to \(d_0>1/2\); for \(d_0\le1/2\) use the classical shell estimate [R1 Sec. 2](../../round01/repository/two-shell.md), whose proof applies unchanged on outer boxes. With \(d_0>1/2\) and small enough \(\delta\), we always have \(D_1\le D\). The first condition in (4.15) is immediate after dyadic subdivision. For the other two it suffices that
\[
  u+d+2\epsilon\le1-15\epsilon,\qquad
 5d-3u+10\epsilon\le2-40\epsilon,
\]
which hold with fixed slack by (G). Restrict dyadic blocks of each convolution factor using its own support; the last incomplete interval is handled by a zero extension. Each piece therefore has the desired \(O_A(X/L^A)\) discrepancy by Prop. 4.4, with the \(O(L^2)\) dyadic cost absorbed by increasing \(A\).

To see that restriction to divisors of the odd \(P(z)\) causes no hidden factorability assumption, impose oddness, squarefreeness of each \(q_i\), and the cutoff \(P^+(q_i)<z\) separately, then expand \(1_{(q_1,q_2)=1}=\sum_{j\mid q_1,j\mid q_2}\mu(j)\). For \(j\le L^J\) this is another factorwise restriction and costs at most \(L^J\) uses of the proposition. For larger \(j\), the discrepancy at modulus \(q=q_1q_2\) is bounded by \(O(XL/q)\) by distinctness of products in the box, \(q<X\), and \(q/\varphi(q)\ll\log(2q)\). Hence the discarded contribution is
\[
 \ll XL\sum_{j>L^J}\frac1{j^2}
    \biggl(\sum_{m\le D}\frac1m\biggr)^2
 \ll X L^{3-J}.
\]
Choose \(J>A+5\), then increase the savings requested in Prop. 4.4. Finally, replacing \(1_{(nm,q)=1}\) in its main term by 1 costs at most
\[
 O\biggl(\sum_{X^a<\ell\le D\ {\rm prime}}
 \frac X\ell \sum_{h\le D/\ell}\frac1{\varphi(\ell h)}\biggr)
 \ll X^{1-a} L,
\]
since each well-factorable piece is 1-bounded, each product occurs only once, \(\varphi(\ell h)\ge\varphi(\ell)\varphi(h)\), and \(\sum_{h\le D}1/\varphi(h)\ll\log(2D)\). All costs are per box and per fixed sieve piece, and the target \(A>6k+4\) absorbs summation over the boxes. The order of limits is fixed \(\delta,\eta\), then \(X\to\infty\), then \(\eta\downarrow0,\delta\downarrow0\). No uniformity in the number of sieve pieces as \(\eta\downarrow0\) is needed.

### 4. Sieve and compatible numerical budget

Sieve the distinct integers \(nm+2\) in each box by the odd primes below \(z=D^{1/2}\). For \(g(\ell)=1/(\ell-1)\) at odd primes the required dimension condition (2.3) follows from Mertens and the absolutely convergent correction \(\prod_{\ell>2}(1-(\ell-1)^{-2})\). In particular \(V(z)\sim S e^{-\gamma}/\log z\) and \(F(2)=e^\gamma\). Every prime \(nm+2\asymp X\) passes this sieve. For box mass \(Z\) its contribution is at most
\((2/d+O(\eta)+o(1))tZ+O_{A,\eta,\delta}(X/L^A)\). Summing and taking the above limits proves (U).

For \(a=.175,\ k=4,5\), use \(d_0=.55\). If there is a factor of exponent in \([.25,.45]\) take it. Otherwise at most one factor exceeds .45. If there is such a factor, take the smallest two from the others; their sum lies in \([.35,2(.55)/(k-1)+o(1)]\). If there is none, either \(k=5\) and the smallest two sum to at most \(.4+o(1)\), or \(k=4\) and the largest exponent is at least \(.25\) because the total exceeds 1. Thus a group in \([.25,.45]+o(1)\) always exists. The same argument works at \(a=.156\) including \(k=6\), with lower bound .312 in the two-factor case.

At .175, [the lead's checked constants](../lead/two-shell-independent.json) and [the BFI lower estimate](../sieve/r2-bfi.md) give for large \(X\)
\[
 N(R_{.175})>2.8618754H,\qquad |E_2\cup E_3|<2.15488383M_0,\qquad
 4(c_4+c_5)<.21383152.
\]
By (U), \(\limsup N(E_4\cup E_5)/H\le(10/11)(.21383152)<.194393\). Hence the still **unproved** bound \(N(E_2\cup E_3)\le1.237\,t\,|E_2\cup E_3|\) on an unbounded sequence would give \(N(E_1)>.00189H\) there, since \(2.8618754-.194393-1.237(2.15488383)=.00189110229\). The improvement here is only in the unconditional tail estimate. A better partition can use (G) piecewise.

**Failure boundary.** Neither Prop. 4.4 nor (U) is a true-primality correlation estimate on the remaining two shells. In particular a near-balanced product of two primes has no available partition away from \(u=1/2\), and upper sifting still does not distinguish the primes from the rough composites that survive.
