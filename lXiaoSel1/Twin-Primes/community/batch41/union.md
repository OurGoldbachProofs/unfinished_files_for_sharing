# Exact incidence cancellation does not delete a high-mark union

**Local arithmetic result.** Use box I and the same \(+2\) rows, \(s\)-weight, star and cutoff \(D=X^{.165}\) as in [B40](../batch40/wide-mark.md). Take the fixed high subband \(\mathcal V_h=\mathbb P\cap(X^{.161},X^{.162}]\). The individual marked incidences in this subband cancel as in B40, but their **union** has a nonzero same-\(s\) signed term against one admissible common test. Its own signed square is at least of order the box main term. All integers and labels are genuine. This does not determine the union of the whole B40 band or the full unmarked double-long estimate.

## 1. Setup and conclusion

Write \(L=\log X,\ H=\mathfrak S_2 X/L^2\). The primes \(p,r\) lie in the exponent bands \((.15,.16]\) and \((.015,.02]\). At an integer \(s\) coprime to 6 there is a row if
\[
 X<pq=rs-2\le2X,\qquad q=(rs-2)/p\in\mathbb Z .
\]
There is no primality condition on \(s\). Use B40's positive weight \(\omega_{pr}\), the ordered star \(p\ne p',\,s(r-r')^2>X\), and its form \(\mathcal C\) on actual row pairs with this **same** \(s\) and factor \(s\omega_{pr}\omega_{p'r'}\). Write \(\mathcal G\) for the Gram form with the star restrictions restored, and \(\|\cdot\|_s^2=\mathcal G(\cdot,\cdot)\). Define
\[
 B(q)=\frac{\Lambda(q)}{\log q}
       -\frac{1}{\log q}\sum_{\substack{d\mid q\\d\le D}}\mu(d)\log(q/d),
 \quad
 \nu(q)=\#\{v\in\mathcal V_h:v\mid q\},\qquad F(q)=B(q)1_{\nu(q)\ge1}.
\]
We construct a nonnegative common test \(G\), depending **only on the shared \(s\)**, with \(\max G\ll1\) and \(\|G\|_s^2\ll X^2/L\), such that
\[
 \boxed{\quad
 \mathcal C(F,G)=-(c_*+o(1))\,d_*\,X^2/L^2,\qquad
                  \mathcal C(F,F)\gg X^2/L^3\asymp LH^2.
 \quad}                                                        \tag{1}
\]
The constants are
\[
 a=\log(162/161),\qquad c_*=\frac{a^2}{2}-\frac{a^3}{3}
                         +\frac{a^4}{8}-\frac{a^5}{30}>0,\qquad
 d_*=\frac{3}{1000}\left(\frac{2}{25}+4\log\frac{84}{85}\right)>0 .
\]
Numerically \(c_*\simeq .0000190912968,\ d_*\simeq .0000979865082\); the coefficient \(c_*d_*\simeq1.87068951\cdot10^{-9}\) uses \(X^2/L^2\), not \(H^2L^2\). In contrast \(\|\nu B\|_s^2=O_A(X^2 L^{-A})\) for every fixed \(A\) by [B40 §2 (8)](../batch40/wide-mark.md): the single large tags have no label collisions in this subband. Thus even the replacement of incidence weighting by the unique earliest mark within this subband is not valid at \(o(H^2)\) for all the common tests in B40.

## 2. Exact single-row evaluation, through four tags

Restrict first to the common real interval \(W=(X^{.981},X^{.984}]\). For fixed \(p,r\) let \(I_{pr}\) be the real interval of \(q\) with \(X<pq\le2X\) and \((pq+2)/r\in W\); it may be empty. Set
\[
 M=\sum_{p,r}\frac{\omega_{pr}}{2(r-1)}\int_{I_{pr}}\frac{dq}{\log q},
 \qquad
 e_k=\sum_{\substack{f\ {\rm product\ of}\ k\ {\rm distinct}\\
                          {\rm primes\ in}\ \mathcal V_h}}f^{-1}.
\]
For each \(1\le k\le5\) we will show
\[
    \sum_{\substack{s\in W\\(s,6)=1}}\ \sum_{(p,r)\ {\rm at}\ s}
               \omega_{pr} B(q)\binom{\nu(q)}{k}
           =(k-1)e_k M+O_A(X L^{-A}).                          \tag{2}
\]
Here and below \(A>0\) is arbitrary and fixed, with constants allowed to depend on it. The moment cannot be assumed zero by a formal Euler factor: after imposing two such tags their product exceeds \(D\), so the product term that would annihilate the constant is absent.

For any such fixed \(f\), on its support \(q\) is composite. The contribution of \(\Lambda(q)/\log q\) on proper prime powers is \(O(X^{.16+.425+o(1)})\), allowing all \(p\) and all powers \(q\le2X^{.85}\): each \(p,q\) fixes \(pq+2\), which has at most \(O(1)\) eligible prime factors \(r\) and hence possible \(s\)'s. There are no contributions from primes \(q\) in these moments. All weights are bounded since \(\nu\le5\) for large \(X\).

**Modulus and collisions.** Use \(q\) as variable. The condition \(r\mid pq+2\) selects a nonzero \(q\bmod r\). Given it, \((s,6)=1\) is equivalent to \(q\) odd and \(pq+2\ne0\bmod3\); this gives two classes mod \(6r\). Every prime of \(f\) is \(>p,r\), so none of the labelled-prime collisions can occur. The forcing \(f\mid q\) costs \(1/f\) in the density. A squarefree \(d\mid q\), conditional on \(f\mid q\), costs \(g_f(d)\), the product of the local \(g_f(\ell)\) over \(\ell\mid d\), where
\[
 g_f(v)=1\ (v\mid f),\qquad
 g_f(\ell)=g_0(\ell)\ (\ell\nmid f),\qquad
 g_0(2)=g_0(r)=0,\quad g_0(3)=1/2,\quad
 g_0(\ell)=1/\ell\ {\rm otherwise}.
\]
Thus the full density is \(g_f(d)/(3rf)\), not \(1/(3rfd)\); the same prime in \(d\) and \(f\) must be counted only once. For each \((p,r,f,d)\) there are at most two classes at modulus \([6r,f,d]\) (brackets denote lcm) and the weighted interval endpoint discrepancy is \(O(1)\), by bounded variation of \(\log(q/d)/\log q\). For \(k\le4\) summing these discrepancies costs
\[
         O(X^{.16+.02+.162k+.165+o(1)})\ll X^{.993+o(1)}.      \tag{3}
\]
Here there is no sum on the second row; §4 will restore the genuine coupled form without paying another endpoint per tag.

For real \(Q>0\), \(Y\ge X^{.003}\), and the log arguments used below, define
\[
 S_0(Q,Y)=\sum_{d\le Y}\mu(d)g_0(d)\log(Q/d).
\]
Uniformly for \(1\le Q\le3X\) and \(X^{.003}\le Y\le X^{.165}\), this is \(K_r+O_A(L^{-A})\) where
\[
     K_r=\prod_\ell\frac{1-g_0(\ell)}{1-1/\ell}
                   =\frac{3r}{2(r-1)} .
\]
Indeed extract \(\mu(n)/n\) by divisor convolution, with local correction coefficients \((1-\ell g_0(\ell))\ell^{-j}\) at \(\ell^j,\ j\ge1\), nonzero only at \(2,3,r\). Their norm with weight \(n^{1/8}\) is bounded absolutely. Truncate them at \(n\le X^{.001}\); the remaining Möbius length is at least \(X^{.002}\). The prime number theorem in its Möbius form gives \(\sum_{b\le Y/n}\mu(b)\log(Q/(nb))/b=1+O_A(L^{-A})\); the discarded indices cost a power saving even with the elementary \(O(L^2)\) log bound. This proves the uniform formula.

At \(v\mid f\), changing \(g_0(v)=1/v\) to \(1\) modifies the convolution by the local series \((1-z)/(1-z/v)\). No \(v^2\) or product of two distinct tags is \(\le D\). Consequently the full marked sum is exactly
\[
 \sum_{d\le D}\mu(d)g_f(d)\log(q/d)
       = S_0(q,D)-\sum_{v\mid f}(1-1/v)S_0(q/v,D/v)
       = K_r(1-k)+O_A(L^{-A}),                                \tag{4}
\]
where \(D/v\ge X^{.003}\); the small reciprocals \(1/v\) are absorbed. The divisor sum enters \(B\) with a minus sign. Equations (3)–(4) and the density \(1/(3rf)\) give (2) for \(k\le4\); the outside sum of integration weights before the \(1/\log q\) factor is \(O(X e_k)\). In particular the signed second factorial moment has main term \(+e_2M\).

## 3. The fifth tag, using BV on a marked prime rather than on the small cofactor

For \(k=5\), divide \(q=fm\). Here
\[
 X^{.030}<m\le2X^{.045},\qquad m<D,\qquad (m,f)=1 .
\]
The last two assertions hold since \(f\ge X^{5(.161)}\) and every prime in \(f\) is \(>X^{.161}\). Every divisor \(d\le D\) of \(q\) either divides \(m\), or is \(vd_0\) for exactly one \(v\mid f\) and \(d_0\mid m,\ d_0\le D/v\). Thus the exact expression on these rows is
\[
 B(q)= -\frac{\Lambda(m)}{\log q}
       +\frac1{\log q}\sum_{v\mid f}
           \sum_{\substack{d_0\mid m\\d_0\le D/v}}\mu(d_0)\log(q/(vd_0)).
                                                                  \tag{5}
\]
For the first term, \(\sum_{d\mid m}\mu(d)=0\) since \(m>1\); no untruncated \(\log f\) remains. These identities include repeated prime factors of \(m\).

The second term in (5) has density \(g_0(d_0)/(3rf)\) since \(d_0\le X^{.004}\) is coprime to \(f\). Its endpoint error is at most \(X^{.16+.02+.810+.004+o(1)}=X^{.994+o(1)}\). Applying \(S_0(q/v,D/v)\) above gives \(5e_5 M+O_A(XL^{-A})\). It remains to evaluate the term with \(\Lambda(m)\), whose sign is negative. Direct BV on the shortest \(m\) would require a false worst-case margin, since \(.030/2<.02\).

**Change the prime on which BV is used.** Proper powers \(m\ge X^{.030}\) contribute \(O(X^{1-.015+o(1)})\) by \(\sum_{m\ge X^{.030},\,m\ {\rm proper\ power}}1/m\ll X^{-.015+o(1)}\): choose \(p,m\), use at most \(2X/(pm)\) integer products \(f\), and then \(O(1)\) prime labels \(r\). We may now take \(m\) prime and weight it by \(\log m\).

Write the five tags as an ordered tuple, divided by \(5!\), and fix the first four with product \(b\), together with \(p,m\). Use the last tag \(v\) as the BV axis. Its \(v\)-interval is \((X^{.161},X^{.162}]\) intersected with \(bv m\in I_{pr}\). Omit the first four tag values by a union of at most five intervals. The condition \(r\mid pbvm+2\) is one unit \(v\)-class mod \(r\) because \(r<p,v,m\) and \(r\) is none of the four fixed primes. Parity is automatic, and coprimality of \(s\) to 3 allows exactly one of the two unit classes of \(v\bmod3\). Thus the true prime \(v\) is in one unit class mod \(3r\). For fixed \(p,b,m\) put \(Y=X/(pbm)\); if there is an interval to count then \(X^{.161}/2<Y<X^{.162}\). Maximal prime-counting BV applies to \(3r\le3X^{.02}\) with a power margin. Partial summation with \((\log m)/\log(bvm)\) costs a bounded factor. The sum of errors over \(r\) is \(O_A(YL^{-A})\). On summing over \(p,b,m\) this is \(O_A(XL^{-A})\) by bounded prime harmonic masses. In the main density \(1/(2(r-1)\log v)\), the dependence of the admissible class on \(m\) has disappeared.

Now exchange the \(v\)-integral and the sum over prime \(m\). For fixed \(p,b,r,v\), the \(m\)-interval \(bv m\in I_{pr}\) is in a dyadic scale \(X/(p b v)\ge X^{.030}\). All nonempty such intervals are within the former allowable \(m\)-range. The prime number theorem replaces the measure \(\sum_{m\ {\rm prime}}(\log m)\delta_m\) by \(dm\) under the weight \(1/\log(bvm)\), with error \(O_A((X/(pbv))L^{-A})\). The sum over fixed labels and the integral of \(dv/\log v\) give \(O_A(XL^{-A})\) total error. With \(q=bvm\), \(dm=dq/(bv)\), so the main term from \(\Lambda(m)\) before its minus sign is
\[
 M\ \frac1{5!}
    \sum_{\substack{\text{ordered distinct first four}\\
                    \text{tags with product }b}} b^{-1}
                  \int_{X^{.161}}^{X^{.162}}\frac{dv}{v\log v}.
\]
The integral equals \(\sum_{v\in\mathcal V_h}v^{-1}+O_A(L^{-A})\) by the prime number theorem. Excluding any of the four values in this last harmonic sum costs \(O(X^{-.161})\). This gives \(e_5 M+O_A(XL^{-A})\), and proves the \(+4e_5M\) price in (2). No prime-counting theorem with two prime tests on the same affine variable has been used.

## 4. The union and a common second-row test

The interval \(W\) gives a precise nonzero one-row constant. Apart from r-end bands of bounded multiplicative width, \(I_{pr}=(X/p,2X/p]\) for all \(r\in(X^{.016},X^{.019}]\), and is empty outside this interval. Indeed for the full interval it suffices that \((2X+2)/X^{.984}<r\le(X+2)/X^{.981}\); for a nonempty intersection it is necessary that \((X+2)/X^{.984}<r\le(2X+2)/X^{.981}\). The r-harmonic mass of the difference is \(O(L^{-1})\) by PNT. Uniformly on the full intervals, with \(t=\log_X p,\ u=\log_X r\), one has
\[
 \int_{I_{pr}}\frac{dq}{\log q}=(1+O(L^{-1}))\frac{X}{p(1-t)L},
 \qquad \frac{\omega_{pr}}2=u\big(w(t)+O(L^{-1})\big).
\]
It follows by Mertens, keeping the limiting r factor \(u\), that
\[
 M\sim\frac X L\int_{.016}^{.019}du\int_{.15}^{.16}\frac{w(t)}{t(1-t)}dt
      =d_*\,X/L ;
\]
the p-integrand is \(8-4/(1-t)\). Also \(e_k=a^k/k!+o(1)\) for each fixed \(k\), with repetitions costing \(O(X^{-.161})\) in the fixed harmonic products. There are at most five tags since \(6(.161)>.85\). Bonferroni is therefore exact through order five, and (2) yields
\[
  \sum_{\substack{s\in W\\(s,6)=1}}\sum_{(p,r)\ {\rm at}\ s}\omega_{pr}F(q)
      =(-e_2+2e_3-3e_4+4e_5)M+O_A(XL^{-A})
      =-(c_*+o(1))M .                                         \tag{6}
\]
This uses the actual third, fourth and fifth moments rather than neglecting them. The positive coefficient satisfies \(c_*>.49a^2\), since \(0<a<1/161\).

**Returning to the same \(s\) without adapting to either label.** Let \(N(s)=\sum_{(p,r)\ {\rm at}\ s}\omega_{pr}\) and
\[
 N_0(s)=\sum_{\substack{p,r\\ X<rs-2\le2X}}\frac{\omega_{pr}}p
                   \asymp \frac{X}{sL}\qquad(s\in W).
\]
The uniform estimate follows from the r-prime dyad and the p-harmonic mass. On \((S,2S]\cap W\), \(R_0=X/S\), the variance over \((s,6)=1\) satisfies
\[
       \sum |N(s)-N_0(s)|^2\ll S R_0+X^{.32} R_0^2\ll S R_0.   \tag{7}
\]
To see this expand the centered factors \(1_{rs\equiv2\,(p)}-1/p\) on the common real interval cut out by the two r-labels. For \(p\ne p'\) the product has mean zero by CRT; for equal p and distinct r,r' the roots are distinct, since \(|r-r'|<p\), so the mean is \(-p^{-2}\). These latter terms can be discarded in the upper bound because the row weights are nonnegative. Equal \(p,r\) has mean at most \(1/p\). Each product incurs \(O(1)\) endpoint error by expanding into progression indicators, also when restricting to the two units mod 6. The positive diagonal costs \(O(SR_0)\); the total endpoint costs \(O(X^{.32}R_0^2)\), which is smaller.

Call \(s\) good when \(s\in W,\ (s,6)=1,\ N(s)\ge N_0(s)/2\). The bad \(s\)'s in a dyad number \(O(S L^2/R_0)\), and there \(N(s)\ll R_0/L\). Since \(|F|\le2\tau(q)=X^{o(1)}\), their loss in (6) is at most \(X^{.984+o(1)}\). Now use on **every** second row at good \(s\) the same value
\[
               G_{p'r'}(s)=\frac{X}{L\,s\,N(s)};
 \qquad G_{p'r'}(s)=0\quad\text{otherwise}.
\]
Then \(\max G\ll1\) and \(\|G\|_s^2=(X/L)^2\sum_{\text{good }s}1/s\ll X^2/L\). By definition \(\mathcal G(F,G)=(X/L)\sum_{\text{good }s,p,r}\omega_{pr}F(q)\). Reimposing the star only costs \(X^{2-.0075+o(1)}\) by B37 §3, since \(G\) is bounded. This proves the first assertion of (1). By Cauchy, \(\|F\|_s^2\gg X^2/L^3\); applying the same star error to \(F,F\) proves the second assertion. In particular the chosen second array is not an individual best response to \((p,r,v)\): it only knows the row count at \(s\).

## 5. Stop criterion for the entire wide band

The variance lower bound is for the fixed subband \(\mathcal V_h\) and this \(B_D\). It rules out a lemma asserting that the unweighted union of **any** high subband inherits the B40 incidence saving against every common test. It also rules out negligible norm for this subband by itself. It does not rule out compensation from other bands or cross terms with unmarked rows.

For the full original band \(\mathcal V_0=\mathbb P\cap(X^{.02},X^{.162}]\), one can still pay all nonempty marked **products** up to \(F_0=X^{.162}\), not merely its first factorial layer. Set
\[
 \rho_0(q)=-\sum_{\substack{1<f\mid q,\ f\le F_0\\
              f\ {\rm squarefree},\ \ell\mid f\Rightarrow\ell\in\mathcal V_0}}
                        \mu(f),\qquad
 Z(q)=-B(q)\!\!\sum_{\substack{f\mid q,\ f>F_0\\
              f\ {\rm squarefree},\ \ell\mid f\Rightarrow\ell\in\mathcal V_0}}
                        \mu(f).
\]
The proof of B40 §2 applies to the first polynomial: in a compatible starred pair, no prime in \(f\) or \(g\) can divide \(\Delta=r-r'\) since it exceeds \(X^{.02}\). Thus its (6) costs at most \(f^{1/8}\) or \(g^{1/8}\), regardless of their tag counts. The CRT endpoint bound is still (4) of B40 because \(f,g\le F_0\); cross-label \(p'\mid f\) terms are empty and \(p\mid f\) terms are discarded first and then restored by \(p^2\mid pq\) and the bound (7) of B40. Consequently \(\|\rho_0 B\|_s^2=O_A(X^2L^{-A})\). The unweighted union of \(\mathcal V_0\) is \(\rho_0 B+Z\). The residual \(Z\) contains only products of at least two marks whose **product** exceeds \(F_0\), including third- and higher-order terms whenever their products are still too large. In the fixed subband of (1), every two-mark product already exceeds \(D\) and hence \(F_0\).

Let \(B_0=B1_{\{v\nmid q\ \forall v\in\mathcal V_0\}}\). To use the entire wide-band deletion for an **upper bound** on the real residual it is enough to prove, on the actual same-\(s\) form and with exactly this \(Z\),
\[
    \limsup_{X\to\infty}
       \frac{\mathcal C(Z,Z)+2\mathcal C(Z,B_0)}{H^2}\le0 .     \tag{8}
\]
This is a one-sided signed condition on the aggregate long products, not an \(o(H^2)\) estimate for each factorial layer, arbitrary common test, or any separate high subband. The B40 transfer and the new controlled short products already give \(\mathcal C(B,B)=\mathcal C(B_0+Z,B_0+Z)+o(H^2)\). The example (1) explains why forcing \(\|Z\|_s\) small by these subband estimates alone is not justified. The compensation required by (8) for the complete band has not been established. We stop here rather than inserting a second-leg weight depending on which first-row label happens to be minimal.

The finite [union_check.py](union_check.py) certifies the exponent margins, the collision identities, and rational enclosures of the constant. It is not a proof by numerical samples.
