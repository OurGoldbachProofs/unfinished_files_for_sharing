# Power-size marks on one leg of the common-quotient form

**Scope.** Fix box I of [B37](../batch37/window.md). We keep the actual \(+2\) rows, their common integer \(s\), both true label primes, the ordered star and the exact main term. Retuning the divisor cutoff permits cancellation for every first-leg prime-divisor label in a fixed power band. It also permits exact, unweighted deletion of a thin band centred at a positive power of \(X\). These are different conclusions: we do not delete the full fixed-band union. No long-long upper bound on the unmarked part is asserted.

## 1. Form, cutoff and claims

Write \(L=\log X,\ H=\mathfrak S_2X/L^2\), and \(\mathcal M_X\) for [B37 (3)](../batch37/window.md), with the actual interval endpoints and log weights. In particular \(\mathcal M_X\asymp LH^2\). The labels \(p,r\) are primes with \(X^{.15}<p\le X^{.16}\), \(X^{.015}<r\le X^{.02}\). At a positive integer \(s\) coprime to 6, a row exists if \(q=(rs-2)/p\) is an integer with \(X<pq\le2X\). In particular \(X^{.84}<q\le2X^{.85}\). Use the same \(s\), with \(q'=(r's-2)/p'\), on the second leg. The weight is the B37 weight \(\omega_{pr}=(2\log_{2X+2}r)\inf_{X\le y\le2X}w(\log_y p)\), where \(w(t)=4t(1-t)-1_{1/7<t\le2/7}\min(4t^2,.26)\). In this box the weights are bounded above and below by positive constants.

Let \(\mathcal C\) be the real bilinear form summing \(s\omega_{pr}\omega_{p'r'}F_{pr}(s)G_{p'r'}(s)\) on ordered row pairs under the star \(p\ne p',\ s(r-r')^2>X\). Denote by \(\mathcal C_{pr}\) its component with \((p,r)\) fixed on the first leg. Let \(\mathcal G\) restore the omitted pairs and write \(\|F\|_s^2=\mathcal G(F,F)\). This is the squared norm of the weighted sum in each \(s\)-row, not the sum of the squared values of separate entries. Let \(\mathcal E\) denote \(O_A(X^2L^{-A})\) for every fixed \(A>0\), allowing dependence on any fixed log exponent in the assumptions.

Use
\[
 D=X^{.165},\qquad
 T_D(q)=\frac{1}{\log q}\sum_{\substack{d\mid q\\d\le D}}\mu(d)\log(q/d),
 \qquad B(q)=\frac{\Lambda(q)}{\log q}-T_D(q).
\]
Here \(P=1_{\mathbb P}\), and \(R(q)=\frac{1}{\log q}\sum_{d\le\lfloor L\rfloor}\mu(d)c_d(q)/\phi(d)\) is the original B37 model (\(c_d\) is the Ramanujan sum). We have
\[
 \mathcal C(P-R,P-R)=\mathcal C(B,B)+o(H^2)
                    =\mathcal C(P,P)-\mathcal M_X+o(H^2).       \tag{1}
\]
Indeed B37 §2 applies to \(T_D\): the BV moduli are at most \(O(X^{.02+.16+.165})=O(X^{.345})\), whereas the worst square-root \(q\)-length is \(\gg X^{.42}\). B37 §3 with both cutoffs \(D\) has CRT endpoint exponent \(1+.32+.02+2(.165)=1.670\). Its Möbius convolutions can still be truncated at \(X^{.10}\), leaving long factors of length at least \(X^{.065}\). Thus both main terms are \(\mathcal M_X+\mathcal E\); the estimates for \(R\) are unchanged. Proper prime powers are negligible by the count in B37 §5. In particular (1) is the same unweighted residual as B37, not a claim that masking the old \(B_{X^{.329}}\) gives the same entrywise answer.

Put
\[
 \mathcal V=\mathbb P\cap(X^{.02},X^{.162}],\qquad
 \kappa=17/4000=.00425,\quad \gamma=49/100,\qquad
 \mathcal U=\mathbb P\cap(X^\kappa,X^{\kappa+L^{-\gamma}}].
\]
For a row \(q\), let \(\nu(q)=\#\{v\in\mathcal U:v\mid q\}\), and set \(B^{\mathcal U}=B\,1_{\nu\ge1}\), \(B^0=B-B^{\mathcal U}\). For every **one common** second array \(G\) with \(\max|G|\le X^{.0002}\), \(\|G\|_s\le XL^C\) for any fixed \(C\), we prove
\[
        \sum_{p,r}\sum_{v\in\mathcal V}
             |\mathcal C_{pr}(1_{v\mid q} B,G)|=\mathcal E.     \tag{2}
\]
For an unweighted deletion we prove
\[
 \begin{split}
  \|B^{\mathcal U}\|_s^2&\ll X^2L^{-13.17},\\
  |\mathcal C(B^{\mathcal U},G)|&\ll H^2L^{-.585}\quad
         \text{if also }\|G\|_s\le XL^2,\\
  \mathcal C(B^0,B^0)&=\mathcal C(P,P)-\mathcal M_X+o(H^2).       \tag{3}
 \end{split}
\]
Fixed constants in the upper bounds on \(G\) may be allowed. Neither (2) nor (3) discards a merely negligible absolute block. Section 4 gives the true-semiprime tests.

## 2. A coordinatewise tail bound for the forcing products

Consider a row multiplier \(\rho_{pr}(q)=\sum_{f\mid q}\lambda_{pr}(f)\) with coefficients independent of \(s\), supported on squarefree \(1<f\le F=X^{.162}\), and \(|\lambda_{pr}(f)|\le2^{\omega(f)}\) (\(\omega\) counts distinct primes). We use either of the following classes in a single application:

* **Single large tags:** \(f=v\in\mathcal V\), \(v\ne p\).
* **Thin-band products:** \(f\le X^{.140}\), all its prime factors in \(\mathcal U\).

In particular \(f\) has no factors among \(2,3,p,r,r'\) on a star pair, for \(X\) sufficiently large. Likewise \(g\) on the primed leg avoids \(2,3,p',r,r'\). If \(f\) contains \(p'\), then the forced conditions in the star are incompatible. In fact \(r's\equiv2\bmod p'\) and \(rs\equiv2\bmod p'\) would give \(r-r'\equiv0\bmod p'\), whereas \(0<|r-r'|<X^{.02}<p'\). The same observation applies to \(g\) containing \(p\). Thus in a compatible term the forcing primes are disjoint from all four label primes.

As in [B39 §2](../batch39/forced.md), expand both \(\rho\)'s and both \(T_D\)'s at fixed star labels. The conditions \(f,d\mid q,\ g,e\mid q'\) and \((s,6)=1\) give at most two residue classes modulo \([p[f,d],p'[g,e],6]\); square brackets here denote lcm. On a common \(s\)-interval with \(r,r'\asymp R_0\), the integral replacement costs \(O(X/R_0)\) per such set of indices by bounded variation of the two log weights and the factor \(s\). There are \(O(R_0^2)\) possible r-label pairs in such a dyadic block. Summing \(f,g,d,e\) and using \(\sum_{f\le F}2^{\omega(f)}\ll F(1+\log F)\) bounds the total endpoint error by
\[
                   X^{\,1+.32+.02+2(.165+.162)+o(1)}
                     = X^{1.994+o(1)}.                         \tag{4}
\]

For the main integrals, start from the density \(1/(3pp')\) of the unforced \(s\)-class from B37 §3. The simultaneous forcing has relative density \(\delta(f,g)=1/[f,g]\) if compatible, zero otherwise. A shared prime must divide \(\Delta=r-r'\). Crucially, conditional on \(\ell\mid q\) at a forced prime \(\ell\) outside the labels, the second local divisibility indicator is **deterministically** \(1_{\ell\mid\Delta}\), not an independent variable of mean \(1/\ell\); the converse is symmetric. Thus the local generating polynomial for the two signed squarefree divisor sums at a forced prime has the form
\[
 (1-z_1)^{e_1}(1-z_2)^{e_2},\qquad
 e_1=1_{\ell\mid f\ \mathrm{or}\ \ell\mid(g,\Delta)},\quad
 e_2=1_{\ell\mid g\ \mathrm{or}\ \ell\mid(f,\Delta)}.             \tag{5}
\]
At an unforced prime the table in B37 §3 is unchanged. Divide each polynomial by \((1-z_1/\ell)(1-z_2/\ell)\). This extracts \(\mu(n)/n\) on each axis; call the remaining double convolution coefficients \(j_{f,g}(i,h)\).

Use the Rankin weight on **one** coordinate at a time. The local absolute weighted sum at a forced prime is bounded by \(C_0\ell^{e_1/8}\) for \(i^{1/8}\), and \(C_0\ell^{e_2/8}\) for \(h^{1/8}\), by the geometric series in each axis. At the unforced primes the product of weighted norms is at most \(\exp(O(L^{1/4}))\), as in B37 §3; the unweighted product is \(O(L^{O(1)})\). It follows that
\[
 \begin{split}
  \sum_{i,h}|j_{f,g}(i,h)|i^{1/8}
    &\ll e^{O(L^{1/4})} C_0^{\omega([f,g])}\big(f(g,|\Delta|)\big)^{1/8},\\
  \sum_{i,h}|j_{f,g}(i,h)|h^{1/8}
    &\ll e^{O(L^{1/4})} C_0^{\omega([f,g])}\big(g(f,|\Delta|)\big)^{1/8}.  \tag{6}
 \end{split}
\]
Each bound follows because the product of primes with \(e_i=1\) divides the corresponding integer on the right; any double counting there only enlarges the bound. For the single large tags both extra gcds are 1, since \(|\Delta|<X^{.02}\). For the thin-band products the corresponding integers are at most \(X^{.140+.02}=X^{.160}\). Thus both classes allow truncation at \(i,h\le X^{.163}\), with tail \(X^{-(.163-.162)/8+o(1)}\) against the unforced total scale. To sum the bound with the \(\lambda\)'s, use
\[
  \sum_{f,g}
    |\lambda_{pr}(f)\lambda_{p'r'}(g)|\delta(f,g)C_0^{\omega([f,g])}
       \le \prod_{\ell\le F}(1+8C_0/\ell)\ll L^{O(1)}.
\]
The total base integral with no log denominators is \(O(X^2/L)\) by B37 §3. In the tail the inner finite Möbius sums cost at most \(O(L^2)\) per axis; these log costs do not affect the power saving in (6).

In the remaining convolution, \(D/i,D/h\ge X^{.002}\). With cutoffs in these ranges, the Möbius prime number theorem gives
\[
  \sum_{a\le D/i}\frac{\mu(a)}a\log\!\left(\frac{q}{ia}\right)
        =1+O_A(L^{-A})
\]
uniformly on the actual real interval, after increasing the internal log saving to absorb \(\log q\). Divide by \(\log q\); do the same on the other axis. The completed Euler coefficient is zero for every compatible \(f,g\) in either class, by (5) at \(z_1=z_2=1\). Thus \(\mathcal C(\rho T_D,\rho T_D)=\mathcal E\).

For restoration one uses the B37 §3 counts: there are \(O(X/s)\) rows and, per row, \(O((X/s)^{1/2}+1+(X/s)X^{-.15})\) omitted partners. For arrays bounded by \(X^{o(1)}\) this costs \(O(X^{2-.0075+o(1)})\), and remains power-small if one array is bounded by \(X^{.0002}\). In particular \(\|\rho T_D\|_s^2=\mathcal E\). Also
\[
                        \|A\|_s^2\ll X\sum_{s,p,r}|A_{pr}(s)|^2          \tag{7}
\]
on the actual rows, by Cauchy and \(s\,\#\{\text{rows at }s\}\ll X\). The \(\rho\Lambda/\log\) term is zero on primes \(q>F\), and the exceptional proper prime powers cost \(X^{1+.16+.425+o(1)}\) by (7): at most \(O(X^.425 L)\) powers \(q\), and each \(p,q\) allows only \(O(1)\) choices of the prime factor \(r\) of \(pq+2\). The pointwise factors are \(X^{o(1)}\) since \(|\rho(q)|\le3^{\omega(q)}\). We conclude
\[
                          \|\rho B\|_s^2=\mathcal E.                     \tag{8}
\]

For (2), choose \(\lambda_{pr}(v)\) to be the sign of \(\mathcal C_{pr}(1_{v\mid q}B,G)\) for \(v\ne p\). This choice is independent of \(s\), and leaves **one** common second array. Cauchy in \(\mathcal G\) with (8), followed by removing the star exclusions again, pays this sum of absolute values. The omitted case \(v=p\) requires \(p^2\mid pq\). It contains \(O(\sum_{p>X^{.15}}(X/p^2+1))=O(X^{.85})\) pairs \(p,q\), where the sum is only over the p-box. There are \(O(1)\) possible \(r\)'s for each pair; with the factor \(s\) the partner count costs \(O(X)\). Hence its absolute contribution is \(O(X^{1.85+.0002+o(1)})\). This also pays the contribution of \(v=p\) without conditions on the factorization of \(q'\).

## 3. An exact thin-window deletion at a fixed positive exponent

Use \(k=32\) and the Bonferroni polynomial
\[
                    \rho(q)=\sum_{j=1}^k(-1)^{j+1}\binom{\nu(q)}j .
\]
Every squarefree \(f\) occurring here lies below \(X^{.140}\) for sufficiently large \(X\): \(32\kappa=.136<.140\), and \(32L^{-\gamma}\to0\). Thus (8) applies to this \(\rho\). If \(E(q)=1_{\nu(q)\ge1}-\rho(q)\), then \(E=0\) for \(\nu\le k\); for \(\nu>k\), \(|E|=\binom{\nu-1}{k}\). Since \(\nu\le\log q/(\kappa L)\) is bounded by an absolute constant for our fixed \(\kappa\), \(E(q)^2\ll\binom{\nu(q)}{k+1}\). By (7), \(|B|\le2\tau\) and at most \(O(1)\) r's for any \(p,q\), it suffices to bound the unrestricted integer sum with \(Y=2X/p\):
\[
 \begin{split}
 \sum_{q\le Y}\tau(q)^2 E(q)^2
 &\ll \sum_{\substack{d\ {\rm product\ of}\ k+1\ {\rm distinct\ primes}\\
                             \text{of } \mathcal U}}
                  4^{k+1}\sum_{u\le Y/d}\tau(u)^2\\
 &\ll Y L^3 \left(\sum_{v\in\mathcal U}v^{-1}\right)^{k+1}
   \ll Y L^{\,3-33(.49)}=Y L^{-13.17}.                           \tag{9}
 \end{split}
\]
The first inequality uses submultiplicativity of \(\tau\); the second follows from the usual divisor moment bound (or \(\tau^2\le\tau_4\)). Mertens with the prime number theorem gives \(\sum_{v\in\mathcal U}1/v\sim L^{-\gamma}/\kappa\), since the endpoints are positive powers of \(X\) and the error in their difference can be taken \(O(L^{-1})\). Thus (7) with \(\sum_p1/p\ll1\) proves the same \(\ll X^2L^{-13.17}\) bound for \(\|BE\|_s^2\). Together with (8) this proves the first line of (3).

The norm of \(B\) or a pointwise restriction of it is \(\ll XL^{3/2}\) by (7) and the same divisor moment. With any admissible \(G\) as in (3), Cauchy gives \(X^2L^{-6.585+2}=X^2L^{-4.585}\), also after the power-small star adjustment. Apply this to \(G=B\) and \(G=B^0\) to prove the third line of (3) using (1). In fact all edges touching at least one marked row have this signed bound together. The exact deletion here is for \(B\) at the retuned cutoff: (1) lets us use it on the real residual of interest without interchanging masks with the old cutoff.

## 4. Same-\(s\) genuine tests, and the first unpaid block

For \(\mathcal W=\mathcal V\) or \(\mathcal U\), set
\[
     J_{\mathcal W}(q)=\sum_{\substack{q=vu,\ v\in\mathcal W\\u\ {\rm prime}}}
                                  \log_q v.
\]
For both bands \(v<D\) and \(u>D\); here the marked \(v\) is unique on each such semiprime. On this support \(B(q)=-\log_q v\). The number of rows with \(v=p\) is negligible as in §2; we may omit \(v=p\) from \(J_{\mathcal V}\) or retain it. The test \(G=J_{\mathcal W}\) is nonnegative and admissible. Its row mass has the asymptotic-scale lower bound
\[
        \sum_{s,p,r}\omega_{pr}J_{\mathcal W}(q)
                  \gg \frac{X}{L}\sum_{v\in\mathcal W}v^{-1}.          \tag{10}
\]
Indeed fix \(p,v\). In \(u\in(X/(pv),2X/(pv)]\), the condition \(r\mid pvu+2\) gives one unit class modulo \(r\), and \(s=(pvu+2)/r\) coprime to 6 gives one of the two unit classes modulo 3 (parity is automatic). Neither band contains a possible r-label. The \(u\)-length is at least \(X^{.678}\), so maximal prime-counting BV applies to \(3r\) with a fixed power margin. The total error over \(r\) is \(O_A((X/(pv))L^{-A})\); both \(\omega_{pr}\) and the log factor in \(u\) are admissible bounded-variation weights. The main term is the integral of \((\log_{vu}v)/\log u\) divided by \(2(r-1)\), times the row weight. The log factor is bounded below by a positive constant in either band. This proves (10) using the positive harmonic masses of the p- and r-bands; no two-prime progression result is needed. The same argument applies if the dyadic starting length \(X/(pv)\) is real.

All \(s\)'s lie between \(X^{.98}\) and \((2X+2)X^{-.015}\). Consequently Cauchy with \(\sum_s1/s\ll L\), followed by the star adjustment, gives
\[
       \mathcal C(J_{\mathcal W},J_{\mathcal W})
                  \gg \frac{X^2}{L^3}
                         \left(\sum_{v\in\mathcal W}v^{-1}\right)^2 . \tag{11}
\]
This square is on the actual common \(s\); it is not a product of independent \(s\)-samples. For the fixed broad band its size is \(\gg\mathcal M_X\), because the harmonic mass tends to \(\log(.162/.02)=\log(81/10)\). The negative contribution with first-leg incidences \(v\mid q\) and common \(G=J_{\mathcal V}\) is at least (11), and (2) matches it by the positive contribution within \(\mathcal E\). On a product of two primes \(B\le0\) (also for a square, since \(D^2<q\)). Thus the positive part needs actual \(\Omega(q)\ge3\). We do not claim individual asymptotics for these two contributions.

For the thin window, \(J_{\mathcal U}\le |B^{\mathcal U}|\) pointwise. It gives the actual absolute cost
\[
                   \mathcal C(|B^{\mathcal U}|,|B^{\mathcal U}|)
                          \gg H^2 L^{\,1-2\gamma}=H^2L^{.02}.
\]
Equivalently the negative and positive contributions on this true marked set against the common \(J_{\mathcal U}\) are each at least of this size: the negative contribution dominates (11) and the difference is bounded by (3). This deletion is beyond B39's \(X^{o(1)}\) window, even though its harmonic mass tends to zero.

**Two distinctions that limit the method.** First, in the broad band (2) pays incidences, not a union. For example let \(q=v_1v_2u\) with genuine \(v_1\) in the exponent band \((.101,.104]\), \(v_2\) in \((.121,.124]\), and \(u\) prime in the window imposed by the row. Both marks are below \(D\), their product is above \(D\), and \(u\ge X^{.612}\). Therefore \(B(q)=1-\log_q(v_1v_2)>.7\), but (2) counts it twice. Such rows have mass \(\gg X/L\) by (10) with \(v\) replaced by the product of the two fixed prime labels, allowing \(u\) to vary. Their restored same-\(s\) Gram square, and hence their starred absolute square, is \(\gg LH^2\). One cannot bound the pointwise correction between the incidence weight and the union by an \(o(H^2)\) absolute bound on this support. The first new forcing product is already as large as \(X^{.222}\), outside both the CRT and the one-coordinate tail bounds above. This does not rule out cancellation of that correction by another method.

Second, there are genuine untagged rows of both signs even outside the whole broad band and the thin window. For a semiprime with first factor in \((X^{.28},X^{.30}]\), both factors exceed \(D\) and \(B=-1\). For a three-prime product, take its first two factors in the disjoint exponent intervals \((.1625,.163]\) and \((.164,.1645]\), both outside the broad band and below \(D\). Their product exceeds \(D\) and the third factor must exceed \(X^{.512}\). These rows satisfy \(B=1-\log_q(v_1v_2)>.6\). Both signs occur on \(\gg X/L\) true rows by the same single-moving-prime BV count. Once both legs are untagged, (5) supplies no forced zero on either leg. The unconditioned Euler coefficient on the star with \(3\mid r-r'\) is the genuine nonzero B37 main term, not an error from the counting precision. To finish via (1) and (3) one still needs a signed upper bound on the untagged same-\(s\) double-long term (for a negligible box, \(o(H^2)\)); no result here supplies that bound.

See [wide_check.py](wide_check.py) for the exact parameter and finite CRT, collision, and Bonferroni checks. They are checks of the proof interfaces, not data giving the asymptotic lower or upper bounds.
