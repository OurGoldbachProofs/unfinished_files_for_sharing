# R14e · True absolute tail after the band deletion: one cheap endpoint forces very unequal factor counts

Read [the signed band deletion](central-band-rows.md). This note estimates an **unsigned** subpart of its unpaid cells; it must be taken after the signed removals, not added to a different kernel. It uses only a classical upper sieve for the count, not an unproved parity assumption.

Use \(D=4\) there. Apart from the previously deleted signed cells, if
\[
   p=P^-(m)\le \exp(\sqrt L),\quad R(m)R'(m+2)\ne0,
\]
then \(P^-(m+2)>Z_*\) and at most K bands are occupied by m. Take the fixed band constants so
\(\lambda=(\vartheta-\kappa)\log c/\log(8c)>.499\);
for example \(\vartheta=.4999,\ \kappa=.00001,\ c=\exp(3000)\). Here there is no assertion of numerical practicality. For these surviving constraints, the total absolute weighted contribution of
\[
                     \Omega(m)\le .18\log\log X
\]
is \(O(H L^{-.005})\); the reverse holds exchanging sides. Thus the remaining terms with an endpoint hit below \(\exp(\sqrt L)\) may be required to have **more than** \(.18\log\log X\) factors on that side, but at most \(O(\log\log X/\log\log\log X)=o(\log\log X)\) factors on the other side. This says nothing about the surviving terms with both least prime factors larger than \(\exp(\sqrt L)\).

## Proof

The opposite side's absolute residual weight is at most \(1+\tau(n)\le 1+2^{\log(3X)/\log Z_*}=L^{o(1)}\). On the small side \(m\) is squarefree composite and \(R(m)=-A(m)\). Pairing d with pd in its divisor sum yields
\[
 |R(m)|\le\sum_{m=pde}1_{c_0\sqrt X/p\le d\le c_1\sqrt X}
\]
for fixed positive \(c_0,c_1\), since the difference of the two cutoffs is bounded by 1 and vanishes outside this window. The sum counts all factorizations subject to the display. For each counted term d,e are of order \(X^{1/2+o(1)}\). We can also assume \(s(m)\le X^{.002}\), since the Rankin bound from [the joint proof](central-joint-rankin.md) and Cauchy make the exceptional original absolute contribution negligible. Write \(d=d_0D_1,\ e=e_0E_1\), where \(d_0=s(d),e_0=s(e)\) are coprime squarefree, whose product is \(\le X^{.002}\).

Fix \(p,d_0,e_0\). For \(D_1\) in
\([c_0\sqrt X/(p d_0),c_1\sqrt X/d_0]\)
with no prime factor \(\le Z_*\), the variable \(E_1\) is in
\((T,2T]\), \(T=X/(p d_0D_1e_0)\ge X^{.49}\) for large X. Both \(E_1\) and \(p d_0D_1 e_0 E_1+2\) have to avoid all primes through \(Z_*\). For odd sieve primes not dividing the coefficient this forbids two distinct classes and otherwise one. The elementary upper sieve [calculation (S)](../../round13/literature/03-extended-strip.md) (take sieve-square support \(X^{.04}\) and primes through \(Z_*=X^{o(1)}\)) gives at most
\[
 \ll {T\over(\log Z_*)^2}
       \prod_{\substack{q\mid p d_0e_0\\q>2}}\frac{q-1}{q-2}
        +X^{.08+o(1)}
       \ll T L^{-2+o(1)} .
\]
There is no small prime from \(D_1\). The displayed product is \(O(U)\) by splitting at L. All dyads for \(D_1\) have lower endpoints \(\gg X^{.49}\); the one-class sieve similarly bounds the sum of its reciprocals by \(O((1+\log p)L^{-1+o(1)})\). Consequently after summing p with \(\sum_{p\le \exp(\sqrt L)}(1+\log p)/p\ll\sqrt L\), the absolute contribution is
\[
             \ll X L^{-5/2+o(1)}\sum_{d_0,e_0}{1\over d_0e_0}.
\]

There are \(O_K((1+U)^K)=L^{o(1)}\) choices for at most K occupied bands. All other band primes are forbidden in both small parts. By Mertens the sum of \(1/q\) over allowed primes \(q\le Z_*\) is at most \((1-\lambda)U+O_K(1)\), since each full band contributes \(\log c+O(1/w_i)\), and the number of bands is \((\vartheta-\kappa)U/\log(8c)+O(1)\). For such a choice, since there are at most \(\rho U\) distinct factors altogether in the two small parts, \(\rho=.18\), their reciprocal sum is at most
\[
 \sum_{j\le \rho U}
   { (2(1-\lambda)U+O_K(1))^j\over j!}
 \le L^{\,\rho\log(2e(1-\lambda)/\rho)+o(1)}
 \le L^{.490+o(1)} .
\]
This follows by assigning each of j primes one of two sides and using Stirling; the rounded inequality uses \(.18\log(1.002e/.18)<.490\). Therefore the cost is at most \(H L^{-.010+o(1)}\), as claimed. All constants may depend on the profiles.

## Scope of the tail

More generally, for \(p\le\exp(L^\gamma)\) and \(0<\rho<2(1-\lambda)\), the proof gives \(H L^{-1+\gamma+\rho\log(2e(1-\lambda)/\rho)+o(1)}\). In particular every **fixed** upper bound on the number of factors costs \(o(H)\) for fixed \(\gamma<1\). But the bound with no factor cap replaces \(\rho\log(2e(1-\lambda)/\rho)\) by \(2(1-\lambda)>1\); the resulting estimate does not even give \(O(H)\). Thus this is a structural narrowing, not a positive lower bound, a constant for the whole remainder, or an estimate on fixed-power least-prime cutoffs.
