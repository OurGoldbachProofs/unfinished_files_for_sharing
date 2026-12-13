# R71r-b · The output interval need not move

Use the conventions, printed input, fixed constants \(F,\rho\), four families, \(Y,D,L,\ell,\mu=\log(\log D/(F\ell))\) and local factors in [the first note](two-multipliers.md). In particular \(\ell=o(\log D)\), \(\log D\le L^\rho,\rho<1/2\), and the output primes are genuine. We do not invoke a strengthened tensor or register form of Hughes.

## 1. One output dyad, many ordinary rows

Allow any
\[
 (\log D)e^{-\sqrt\mu}\le H\le(\log D)/\mu,\qquad
 \mathcal Q=\{Y<q\le Ye^H:q\ {\rm odd}\},\qquad X=YD,\quad D_q=X/q.
\]
Define \(\mathcal D_q=\{D_q<d\le 2D_q:\Omega(d)=2,\ P^-(d)>L^F\}\), and \(E_\mu=\sqrt{\log\mu/(\mu\log\log\mu)}\). For \(h=2,-2\) we obtain
\[
 \frac1H\sum_{q\in\mathcal Q}\frac1q
 \left|\frac{\log D}{\mu D_q}\sum_{d\in\mathcal D_q}\Theta(qd+h)-\mathfrak S_2 G(q)\right|
 \ll_{\rho,F} E_\mu.                                                     \tag{1}
\]
In particular, outside a single \(o(H)\) set in reciprocal q-mass, separately for both signs, the number of successful d's is
\[
 (1+o(1))\,\frac{\mathfrak S_2G(q)\mu X}{q\log D\log X}.
\]
Here **every** sample has \(X<qd\le 2X\). No fixed dyad in q alone and no shared d across signs are asserted. The multiplier is not limited to a preselected finite list of small primes.

## 2. The common pivot survives the hyperbola cut

Take \(R=\exp(H/(8\mu))\). In the first note's notation, for each of the four families S within \((L^F,R]\),
\[
 \lambda=\frac14\log\frac{\log R}{F\ell}+O(1)
        =\tfrac14\mu+O(\sqrt\mu+\log\mu).
\]
Again \(R^m\le e^H\) when \(m\in[\lambda/2,2\lambda]\). Replace \(F_0\) in its (2)–(6) by
\[
 F_*(n)=\frac{n\log D}X
     \sum_{X/n<p\le2X/n}(\Theta-W)(pn+h),
\]
where p is prime. Crucially this depends only on n and **not** on which of its factors is viewed as inserted. Throughout \(Ye^{-2H}\le n\le Ye^{3H}R\), the endpoint \(X/n=D^{1+O(1/\mu)}\), so \(F_*=O(L)\) by the elementary prime count.

For each \(r\in S\), on a dyad \(Q'<q'\le2Q'\) in the enlarged window, set \(P=X/(Q'r)\). After majorizing the two positive parts separately we can replace the p-range by \((P/2,2P]\) and the weight by \(2\log D/P\). The diagonal in the normalized second moment costs \(O(L^2\log D/P)\). For two different primes \(p,p'\) the dimension-two upper sieve and the divisor expansion of \(G(|p-p'|)^2\) are exactly as in §2 of the first note, with cutoff \(P^{1/3}\) and with
\(\#\{p'\in(P/2,2P]:p'\equiv p\bmod b\}\ll P/(\varphi(b)\log P)\) below that cutoff. The exceptional local costs of p, \(p'\), r are absolutely bounded. Thus each dyad costs \(O(1)\) and the enlarged interval costs \(O(H)\). This verifies the only pivot-dependent ordinary input to (2)–(6) there.

Now apply its §3 unchanged to \(f(\mathbf r)=F_*(c\prod_i r_i)\). In projecting K distinct bands, the sign depends on c, the bands and the unaveraged primes only. The independent reciprocal distributions and the factorial cost for repeated primes in the unaveraged slots are unchanged. Put \(a=\prod_{i\le K}r_i,\ q_0=c\prod_{i>K}r_i,\ u=pq_0\). The factor \(n=c\prod_i r_i\) cancels **all** the reciprocal factors in the sum exactly. The normalized linearized expression for fixed selected bands is
\[
 \frac{\log D}{H X}
       \sum_{X<au\le2X}\xi(a)\gamma(u)(\Theta-W)(au+h),
       \qquad |\gamma|\ll_K L.                                         \tag{2}
\]
Indeed \(\binom mK(m-K)!/(\lambda(m-1)!)=m/(\lambda K!)\ll_K1\) and we sum over at most \(O(L)\) divisors \(p\mid u\). The condition that p lie in the moving pivot window is now **only** the displayed product cut; any p making the corresponding \(q_0\) admissible can enter \(\gamma\). No endpoint depending jointly on a and u is smuggled into a coefficient.

Pass from the cut in (2) to \(X<au+h\le2X\); this changes the sum on at most four integers and costs \(X^{-1+o(1)}\) after normalization, by the divisor bound. The passage from \(\Theta\) to \(\Lambda\) costs \(X^{-1/2+o(1)}\) in the same way. A **single** Hughes dyad with \(\nu=-h,\mathfrak a=1\) and the same band selectors as in the first note now suffices, without Mellin inversion. The outer losses are \(O(L^2\mu^K (\log D)/H)=L^{2+o(1)}\) including the square-to-absolute-value cost. Consequently its (3) holds with \(F_*\) in place of \(F_0\), with the same right side \(O(E_\mu)\).

## 3. Main term and long smaller factor

For \(q\in\mathcal Q\), \(r\in S\), put \(P=X/(qr)\). The model count with prime p satisfies
\[
 \frac{\log D}P\sum_{P<p\le2P}W(pqr+h)
 = (1+O(1/\mu))\mathfrak S_2G(q)+O(1/\mu).
\]
Here \(P\in[D^{.9},D]\) eventually and \(\log D/\log P=1+O(1/\mu)\). The two fundamental-lemma signs in [§5](two-multipliers.md) work with unweighted prime p, level \(D^{1/4}\) and the maximal ordinary Bombieri–Vinogradov estimate at size \(2P\); the local factors are identical. Multiplying the projected estimate by \(\lambda/\mu\) and summing the four families gives (1) for \(d=rp,\ r\le R\), since \(r<p\) automatically and \(\sum\lambda/\mu=1+O(1/\sqrt\mu)\).

Cut \(\mathcal Q\) into \(O(H)\) complete or partial dyads \(Q'<q\le2Q'\). The omitted products with smaller factor \(r>R\) all satisfy
\[
 X/(2Q')<d\le2X/Q',\quad R<r\le\sqrt{2X/Q'},\qquad p\ge r.
\]
Here the upper endpoint \(2X/(rQ')\) for p has logarithm \(\gg\log D\), so by the ordinary prime upper bound and Mertens the number of such products, allowing squares, is
\[
 \ll \frac X{Q'\log D}
       \sum_{R<r\le\sqrt{2X/Q'},\ r\ {\rm prime}}\frac1r
 \ll \frac{X(\sqrt\mu+\log\mu)}{Q'\log D}.
\]
For fixed odd d in this range, Brun–Titchmarsh gives
\(\sum_{q\sim Q'}\Theta(dq+h)\ll Q'd/\varphi(d)\ll Q'\).
Since \(qD_q=X\), the total normalized contribution of all omitted products is \(O(1/\sqrt\mu)\). This proves (1).

## 4. Aggregate count and its units

For each sign the unweighted **number of factorizations** is
\[
 \#\{(q,d):q\in\mathcal Q,\ d\in\mathcal D_q,\ qd+h\ {\rm prime}\}
    =(1+O(E_\mu))\frac{\mu H X}{\log D\log X}.
\]
Indeed \(\sum_{q\in\mathcal Q}G(q)/q=H/\mathfrak S_2+O(1)\). To verify this expand G on odd squarefree divisors b with coefficient \(k(b)=\prod_{l\mid b}(l-2)^{-1}\); for each \(b\le Ye^H\) the harmonic mass of odd multiples is \(H/(2b)+O(1/Y)\) (also for \(b>Y\), by comparing with the harmonic integral starting at \(Y/b\)). The summed error is \(Y^{-1+o(1)}\) by \(k(b)\ll b^{-1+o(1)}\), the Euler tail is negligible and \(\frac12\prod_{l>2}(1+1/(l(l-2)))=1/\mathfrak S_2\). Divide the total \(\Theta\)-mass by \(\log X+O(1)\).

The same input integer can occur in different rows with different divisors. This is not an asymptotic for distinct outputs, nor is the ordinary residual q itself required to be prime. No lower bound for \(\Theta(n)\Theta(n+2)\) follows.
