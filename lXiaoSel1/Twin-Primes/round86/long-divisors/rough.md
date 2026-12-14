# R86 LD2 · A rough cofactor switch with a finite signed tail

**A different cut from [LD1](ledger.md), not an additional gain.** Same \(I=(X,2X], h=\pm2\) separately, \(P,L,\ell,H,B,\mathfrak S_2\). This argument uses ordinary Bombieri–Vinogradov (BV), PNT and Mertens, not Hughes, a near-full Fourier hypothesis or a distribution assertion on signed long moduli. The conclusion is a reduction; the new signed inequality remains open.

## 1. Result

For \(Y=X^{1/u}\), write \(R(a)=1_{P^-(a)>Y}\), including \(R(1)=1\). Take an integer \(r\ge1\), \(s=u/2-4r-7>1,\ D=Y^s\). Consider **only** the genuine displaced-prime sum
\[
 E_h(u,r)=-\frac1{HL}\!
  \sum_{\substack{d>D,\ m>Y\\ X<dm\le2X}}
        R(d)R(m)\mu(d)\log m\,P(dm+h).                                   \tag{1}
\]
There is no primality substitution on either axis. The minus sign makes a prime d a positive debit. Put
\[
 b_r=\frac{2(7/10)^{2r}}{(2r)!}
       \bigg/\left(1-\frac{(7/10)^2}{(2r+1)(2r+2)}\right),
\quad
 Q(u,s)=e^{-\gamma}\left((u-s)\rho(s)+\int_0^s\rho(v)\,dv\right),
\]
where \(\rho\) is the Dickman function, \(\gamma\) is Euler's constant.

* For fixed \(u,r\) with \(b_r<1\),
\[
 \limsup_{X\to\infty}|B+E_h(u,r)-1|
 \le us\,b_r/(1-b_r)+(u-s+2)/\lfloor s\rfloor !.                         \tag{2}
\]
In particular \(u=200,r=6\) gives \(Y=X^{.005},D=X^{.345}\), error less than \(8\cdot10^{-7}\). A **sufficient, not proved**, bound \(\liminf E_h(200,6)\le .999999\) would imply \(\limsup B>2\cdot10^{-7}\).
* For **any** \(u=u(X)\to\infty\) with \(u\le\ell\), take \(r=\lceil\log u\rceil\). Then
\[
 B=1-E_h(u,r)+o(1),\quad d>X^{1/2-O((\log u)/u)},\quad
 X^{1/u}<m<2X^{1/2+O((\log u)/u)}.                                         \tag{3}
\]
The sum (1) with the signs replaced by absolute values is \(O(u^2)\). Thus its absolute envelope can be made to grow arbitrarily slowly, by shrinking the allowed rate of u. This does **not** make the signed tail \(o(1)\).

For fixed \(u=200\) and large X the surviving \(dm\) have at most 200 prime factors with multiplicities. In contrast to the full count B the tail contains **no** prime \(dm\); in particular it has no \(m=1\) row. The opposite argument is still a true prime, not a sieve weight.

## 2. Why the signed short-side error is controllable

Multiplying (1) of LD1 by \(R(n)\) only removes prime powers from the von Mangoldt total, with negligible normalized cost. Thus \(B+E_h\) equals up to \(o(1)\)
\[
 \frac1{HL}\sum_{d\le D}R(d)\mu(d)
   \sum_{\substack{n\in I\\d\mid n}} R(n)P(n+h)\,\log(n/d).                \tag{4}
\]
In the inner sum only odd n occur. Sieve out odd primes \(p\le Y\) in blocks
\((Y^{1/2^{i+1}},Y^{1/2^i}]\), \(i=0,1,\dots\), ignoring empty blocks. For a fixed n let \(U_i\) be inclusion-exclusion through even order \(k_i=2(r+i)\) in block i, and \(L_i\) through \(k_i-1\). Write \(D_i=U_i-L_i\), the number of \(k_i\)-element subsets of its prime divisors. The block zero-hit indicator \(I_i\) satisfies \(0\le I_i\le U_i,\ 0\le U_i-I_i\le D_i\). By telescoping,
\[
 U-\sum_i D_i\!\!\prod_{j\ne i}U_j\le R(n)\le U=\prod U_i.                  \tag{5}
\]
No positivity of the \(L_i\) is assumed. Use the lower or upper expression according to the sign of \(\mu(d)\), reversing choices for an upper bound; \(\log(n/d)\ge0\).

For each term the modulus is \(d q\), with q squarefree, Y-smooth, odd, and
\[
 q\le Y^{\sum_i k_i/2^i}=Y^{4r+4}\le Y^{4r+6},\qquad dq\le\sqrt X/Y .
\]
Crucially \(dq\) determines both d and q uniquely since \(R(d)=1\). Its coefficient for each side of (5) has size \(O(1+\ell)\), counting the possible singled-out blocks, since there are \(O(1+\ell)\) nonempty blocks. The residue of \(n+h\) is the unit h. As \(Y\gg_A L^A\), classical BV for \(\pi(y+h;dq,h)-\pi(y+h)/\varphi(dq)\) uniformly at common \(X\le y\le 2X\), followed by partial summation of \(\log(n/d)\), gives a total normalized \(o(1)\). There is **no** assertion of BV on \(\mu(d)\) after an unrestricted extra large factor q.

For independent block probabilities \(g_p=1/(p-1)\), put \(V_i=\prod_{p\text{ in }i}(1-g_p),\ V=\prod V_i\) and \(a_i=e_{k_i}(g_p:p\text{ in }i)/V_i\), with \(e_k\) the elementary symmetric sum. The two expectations in (5) differ by at most
\[
 V\,a\,e^a,\qquad a=\sum_i a_i.                                            \tag{6}
\]
Indeed the expectation of \(U_i\) is at most \(V_i(1+a_i)\). For fixed i, \(\sum g_p\to\log 2\) and \(V_i\to1/2\). For uniform domination write the upper endpoint as \(v^2\), \(N=\lfloor v^2\rfloor\). Since \(\log N!\ge\sum_{v<p\le N}\lfloor N/p\rfloor\log p\), the odd primes here have \(\sum 1/p\le4\), hence \(\sum g_p\le 6,\ V_i\ge e^{-12}\). Thus
\(a_i\le e^{12}6^{k_i}/k_i!\). Dominated summation proves \(\limsup a\le b_r\) for fixed r, using \(\log2<.7\) and the ratio of consecutive even factorial terms. For growing \(r=\lceil\log u\rceil\) the uniform bound instead gives \(a\ll_A u^{-A}\) for every A.

As \(V=(1+o(1))\mathfrak S_2 e^{-\gamma}/\log Y\) by Mertens, and
\[
 \sum_{d\le D}R(d)|\mu(d)|/\varphi(d)
 \le\prod_{Y<p\le D}(1-1/p)^{-1}\le (1+o(1))s ,
\]
the normalized price (6) is at most \((1+o(1))us\,a\,e^a\). The exact central expression after BV is
\[
 \frac{V}{HL}\sum_{n\in I}P(n+h)\sum_{d\le D}
      R(d)\frac{\mu(d)}{\varphi(d)}\,\log(n/d).                             \tag{7}
\]
Replacing \(\log n\) by L costs \(O(s/\log Y)=o(1)\); using the ordinary PNT in the remaining product is valid even with \(us=O(1+\ell^2)\). Mertens here also has error \(O(1/\log Y)\) relatively, more than sufficient.

## 3. Dickman term and endpoint

For \(0\le t\le s\),
\[
 F_Y(t)=\sum_{d\le Y^t} R(d)\mu(d)/\varphi(d)
     =\rho(t)+O\!\left(\frac{(1+s)^2}{\log Y}\right).                       \tag{8}
\]
Here are the details. Expand into k ordered primes with weight \((-1)^k/k!\) on the additive coordinate \(v=\log_Y p\); the measure of each prime is \(1/(p-1)\). Allowing repeats costs \(O((1+s)/Y)\), by the sum of squared atomic masses times the exponential of the total mass. Replacing the prime measure on \((1,s]\) by \(dv/v\) has uniform cumulative error \(O(1/\log Y)\) by Mertens. In the k-fold cumulative integral, telescope one measure at a time holding all other variables fixed; each section is an initial interval. Summing \(k(\log s+O(1/\log Y))^{k-1}/k!\) yields \(O(1+s)\). The continuous expansion, extended to all t, equals 1 for \(0\le t\le1\); differentiating its convolution sums and multiplying by t gives \(t\rho'(t)=-\rho(t-1)\) for \(t>1\), since summing the k possible \(v_j\)'s cancels one denominator. This proves (8) without a rough-Möbius asymptotic assumption.

Partial summation in (7) now gives \(Q(u,s)+o(1)\) since the inner sum with L instead of \(\log n\) equals
\(\log Y((u-s)F_Y(s)+\int_0^sF_Y(t)\,dt)\). The Dickman normalization \(\int_0^\infty\rho(t)dt=e^\gamma\) also follows by integrating the expansion against \(e^{-\lambda t}\): the transform is \(\lambda^{-1}\exp(-\int_1^\infty e^{-\lambda v}dv/v)\), tending to \(e^\gamma\) at zero. The equation \(t\rho(t)=\int_{t-1}^t\rho(v)\,dv\) for \(t\ge1\) gives positivity, monotonicity and \(\rho(t)\le1/\lfloor t\rfloor !\) by induction. Therefore \(|Q(u,s)-1|\le (u-s+2)/\lfloor s\rfloor !\), proving (2)–(3) with \(a e^a\le b_r/(1-b_r)+o(1)\) for fixed r. The tail of the integral was bounded by the sum of reciprocal factorials.

## 4. Absolute envelope of the remaining *true* bilinear form

For (3) take \(u\to\infty\), so eventually \(Y<X^{1/1024}\) and \(D>X^{.4}\). For fixed rough \(Y<m\le 2X/D\), sieve d in its whole interval of length \(X/m\) with \(p\le X^{1/1024}\): prohibit \(p\mid md+h\), and for \(p\le Y\) also \(p\mid d\). These roots are distinct for odd \(p\le Y\) and coincide at 2. For larger p dividing m the first prohibition is absent. The survival product is \(O(1/(L\log Y))\), since \(m/\varphi(m)\le(1-1/Y)^{-L(1+o(1))/\log Y}=1+o(1)\). This is a genuine upper sieve: one can use (5)'s upper product at these new blocks with r replaced by 32. The sum of prohibited fractions in each block is bounded by 8, each fraction at most \(2/3\); the relative errors like (6) are summable. Expanded squarefree moduli are at most \(X^{134/1024}\), each contributes at most q residue classes of unit floor error, hence the total \(O(X^{268/1024})\) is negligible compared with \(X/(mL\log Y)\). Thus the absolute numerator of (1) is at most
\[
 \ll \frac{X}{L\log Y}\sum_{Y<m\le2X/D} R(m)\frac{\log m}{m}
 \ll \frac{X}{L\log Y}\,L\,u .
\]
The last bound uses the product over primes \(Y<p\le 2X/D\). Division by \(HL\) proves the envelope. The residual has both signs; this upper sieve is not a proof of the needed cancellation.

Reproduction: **py -3 -B rough_check.py** (imports only the local LD1 sieve). It checks (2)'s rational constants, the finite inequalities (5) on 1728 triples and exact prime-log coefficients for two small dyadic ledgers. No equivalence of these finite examples with the asymptotic hypothesis is asserted.
