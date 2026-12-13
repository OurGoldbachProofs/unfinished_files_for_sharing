# Audit 56b — the 3.30 realization and upper excess tests

**Verdict.** The concrete construction in [variable-cap-wall, §§2,5–6](variable-cap-wall.md) passes. The hypotheses used by this version hold with strict slack. In particular the same choices can ensure in **every** spatial cell \(J\), for all sufficiently large \(x\),
\[
 M_J(\mathcal F)>.0038 H/L,\qquad \omega_J>.94,\qquad
 w_n^*\ge 2.16 b_n\ (n\in\mathcal F),\qquad
 w_n^*\ge 1.25 b_n\ (n\in\mathcal G).
\]
A point of zero model weight has zero increment. The upper excess estimates hold even with the extra interval choices below. These are artificial data at each even \(N\), with no assertion that \(N-n\) is prime.

All three audit-56 inputs matched. I used the fixed-divisor argument of [audit-switched-wall, §§2–4](audit-switched-wall.md) and the numerical input [audit-switched-numeric, §§2–3](audit-switched-numeric.md), SHA-256 `dc576b051ac27544a18f4a967056009dba91a7e5df417102cc55cb9e791949d8`. I reran [switched-wall-certificate.py](switched-wall-certificate.py), SHA-256 `551840dbed788512b4ea6f5da4fd2aac4d65c80f605a4a894ae1f377b185fd1a`, with additional rational comparisons in memory. No Lean run or external write. The general necessity and sufficiency assertions for arbitrary measurable profiles are a separate review.

## 1. The two ceilings for the new class

Let \(\nu=.14868\), \(g=.499999\), \(\tau_0=1-g\), \(r=g-3\nu=.053959\). In the triple domain \(E\) write \(t=a+b+c<g\), \(w=t-3\nu\), \(s=1-t\), \(m=\max(a,b,c)\). For a specified triple \(d\) below \(X_0=x^g/2\), the two remaining prime logs on the limiting slice run through \((\tau_0-t+m,g-m)\) and its reflection about \(s/2\). The interval has positive length since \(m\le t-2\nu\) and \(4\nu>g+2\cdot10^{-6}\). Its lower endpoint exceeds \(\nu\). The unordered pair count divided by the prime-compensator density is
\[
 W_1=\frac s2\int_{\tau_0-t+m}^{g-m}\frac{dv}{v(s-v)}
     =\log\frac{g-m}{\tau_0-t+m}.
\]
This is the ratio \(M_{d(n)=d}(\mathcal G)/M(\mathcal U_d)\) up to a uniform \(o(1)\). For fixed \(d\), count the final prime in the cell, then sum harmonically over the other prime, dividing by two. The final prime has scale at least \(x^\nu\), and the two interval endpoints move by \(O(1/L)\) in the exponent. Uniform Mertens bounds on the resulting strips give \(o(1)\) in this ratio. An equality with one of the three prescribed primes costs \(O(L^{O(1)}(x/d)x^{-\nu})\) in mass, while equal residual primes cost \(O(L^{O(1)}\sqrt{x/d})\). Both are \(o(H/(dL))\) since \(x/d>x^{1/2}\) and \(H=x/(2\lceil L^j\rceil)\) for fixed \(j\). The model calculation on the final prime is detailed in §4. Summing over unordered triples contributes \(1/6\), giving \(V_5(G)=\int_E W_1\,da\,db\,dc/(6abc\,s)\).

The minimum at fixed \(t\) occurs at \(m=t-2\nu\), so \(W_1\ge\log(2\nu/(\tau_0-2\nu))\ge 2(4\nu-\tau_0)/\tau_0=63146/166667>.378\). The maximum occurs at \(m=t/3\). Its ratio increases to \(2g/(3\tau_0-2g)<2\). The positive series \(2\operatorname{atanh}(1/3)\) gives \(\log 2\le25/36\) by bounding all denominators after the first by three. Thus the proposed triple removal has relative cost at most \(25/27+o(1)<.93\). The draft's lower volume bound is
\[
 V_5(G)\ge\frac{.378 r^3}{36(1/6)^3(1-3\nu)}
      >.00064321>.00064.
\]

For a bound in the opposite direction, the uniform triangle at fixed \(w\) has \(\mathbb E[m-t/3]=5w/18\). Indeed on the unit triangle the tail of the maximum is \(3(1-u)_+^2-3(1-2u)_+^2+(1-3u)_+^2\) by inclusion-exclusion, with integral \(11/18\). The two positive arguments in \(W_1\) sum to \(s\), so \(\partial_m W_1\le-4/s\). Also
\[
 \frac d{dt}W_1(t,t/3)
 =\frac2{3\tau_0-2t}-\frac1{3g-t}
 \ge\frac2{3\tau_0-6\nu}-\frac1{2g}>2 .
\]
Hence the unweighted conditional mean at \(w\) satisfies
\[
 \mathbb E[W_1\mid w]\le\frac{25}{36}-2(r-w)
              -\frac{10w}{9(1-3\nu)}
 \le\frac{25}{36}-2r<.587 .
\]
Before applying this bound remove the density factors by the uniform estimates
\[
 abc\ge\nu^2(\nu+w),\qquad
 \frac{\nu}{\nu+w}\le1-\frac{w}{\nu+r},\qquad
 \frac{\tau_0}{s}\le1-\frac{r-w}{1-3\nu}.
\]
They depend only on \(w\), and \(W_1\ge0\). The uniform three-dimensional simplex has \(\mathbb E w=3r/4\), \(\mathbb E w^2=3r^2/5\). Integration gives
\[
 V_5(G)\le\frac{.587 r^3}{36\nu^3\tau_0}
 \left(1-\frac{3r}{4(\nu+r)}-\frac{r}{4(1-3\nu)}
             +\frac{3r^2}{20(\nu+r)(1-3\nu)}\right)
 <.001216 .
\]
The rational expression is between .00121561 and .00121562.

## 2. Feasibility and the multiplier on every cell

For each fixed \(j\) the cellwise mass vector after division by \(H/L\) converges uniformly to
\[
 (B_J,M(\mathcal F),M(\mathcal G))/(H/L)
      =(B',U',V_5(G))+o(1).
\]
This uses only finitely many hyperplane cuts at fixed positive coordinate floors. The finite threshold \(X_0\) gives \(O(1/L)\) displacements, handled by fixed enlargements and contractions. The same argument for the cell prime mass and triple mass gives \(B_J=M(\mathcal P)-2M(\mathcal C)\) with the stated limit.

The rerun gives \(B'\ge B>.05600534\), \(B'<.05614753\), \(U'>.0038358335\). Therefore the proposed capacity divided by \(H/L\) has limit
\[
 13.8 U'+(16/3)V_5(G)>13.8(.0038358335)+(16/3)(.00064)
 =1690435069/30000000000>.05634783 .
\]
The gap gives \(0<\omega_J<1\) uniformly. For the lower bound use the independently enclosed shifted row \(B'\ge.056052483052,\ U'\le.003850423594\) in the numerical audit, §3. Then
\[
 \liminf_{x\to\infty}\inf_J\omega_J
 \ge\frac{.056052483052}{13.8(.003850423594)+(16/3)(.001216)}
 >.94014
\]
at fixed \(j\). This proves the claimed .94 after increasing the threshold. Multiplying by \(2.30\) and \(4/3\) gives the two lower increment bounds in the verdict. The full coefficients on \(\mathcal F,\mathcal G\) are respectively \(1+2.30\omega_J\) and \(1+(4/3)\omega_J\), relative to \(b_n\). In particular \(\mathcal F\) has positive model mass in every cell, and every member of positive model mass receives the stated increment.

As a check not requiring the sharper shifted row, the coarser certificate also gives \(\omega_J>.934\) eventually. For the unshifted bound \(U'\le U\), take the upper endpoint of \(F_5(1)/120\), subtract the lower pair integral \(\int_{1/2}^{1-3\nu}F_2(v)F_3(1-v)\,dv/12\) and add \(T_2^+-T_3^-+T_4^+\). At a center \(c\in[1/4,1-4\nu]\) write \(b=\max(\nu,1/2-c)\), \(d_i=(1-c-ib-(4-i)\nu)_+\), \((a_2,a_3,a_4)=(24,36,144)\). Use \(d_i^3/(a_i c b^{i-1}\nu^{4-i}(b+d_i))\) as an upper integrand and \(256d_i^3/(a_i c(1-c)^4)\) as a lower one. The former follows by expanding the product about the four leaf floors, the latter by AM–GM. With adverse endpoints on each cell of the same 400000 mesh and outward rounding of each cell at \(10^{-15}\), I get \(U'<.003872397\). Together with \(B>.05600534\) and the volume bound above this gives the coarser lower estimate independently of the tight shifted integration.

## 3. Other compensators and the test at three primes

The pair and singleton checks require a bound valid up to increment \(2.44\), not just up to the earlier ratio \(B'/(6U')\). I substituted \(2.44\) in the upper endpoint arrays of the rerun. With \(s_2=1-2\nu,\ s_1=1-\nu\), the rational upper bounds give
\[
 \frac{2.44s_2F_3(s_2)}6<.808838,\qquad
 s_1\left(\frac{F_2(s_1)}2+\frac{3\cdot2.44F_4(s_1)}{24}\right)<1.948327.
\]
In the certificate these are the entries of the upper arrays at \(400000s_i\), divided by \(10^{15}\) before applying the factors. The endpoints suffice since \(sF_i(s)\) increases. For fixed pair the charged products form a subset of five-prime multiples with three residual factors. Each is charged at most once, including the cross pairs on \(\mathcal G\). For a singleton the factor three also upper-bounds the factor two on \(\mathcal G\). One counts the union of the two classes, without duplicating the residual full-product bound. These estimates give uniform nonnegativity at each pair compensator and total multiplier below \(2.949\) at each singleton compensator. The triple check in §1 gives nonnegativity there. All changed classes respect \(3.30\).

At fixed \(j\) all gaps are strict. Increase \(j\) only after the new fixed-\(j\) estimates hold for all larger \(x\), including the lower bounds in the verdict. As in [the earlier review, §3](audit-switched-wall.md), two partial cells cost \(O(L(H/h+1))\) at \(h\le T\). This suffices on the same slow diagonal for all fixed log and divisor powers, using exact cancellation in the complete cells. The direct well-factorable and coprime main-term arguments still use precisely the same support.

One consequence for testing this particular realization is useful. Let \(T<h<x/2\) be a product of three distinct primes each at most \(T\). On multiples of \(h\) in \(I\) the discrepancy is nonnegative. Neither erased class can occur, since an erased triple would equal \(h\). A compensator has form \(dq\) with \(q>T\) and \(d<X_0<h\), so \(h\mid dq\) would force \(h\mid d\), impossible even with the new triple compensator. Only the two upward changes can survive. A positive-volume box of \(\mathcal F\) whose three designated prime factors form such moduli therefore gives positive aggregate discrepancy, with the factor in the verdict. This statement about the artificial weights does not give a corresponding genuine-prime estimate.

## 4. The row-positive test

For fixed \(v,r\), let \(I_1\subset(H_1,2H_1]\) be the smaller-prime interval intersected with \(q<r\) and \(qrv\in I\). Let \(m=rv\). All its prime factors exceed \(x^{.14}>y\). At a sieve prime \(\ell\mid N\) the forbidden residue of \(q\) would be zero, which never occurs. At every other \(\ell<y\) it is the single unit class \(N\bar m\bmod\ell\). The moduli from the consecutive Bonferroni brackets of orders around \(C_A\log L\) are squarefree, at most \(y^{O_A(\log L)}=x^{o(1)}\), each occurring at most once per bracket. The main-term gap can be made smaller than any fixed log power using the factorial tail and \(\sum_{\ell<y,\ell\nmid N}1/(\ell-1)=O(\log L)\).

I checked the original [Sedunova, Theorem 1.1, p. 636](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.1098.pdf#page=3), PDF SHA-256 `45f6fe6061be96d5c375f1061876b425ad8315ba24b8578874d76b2f6a9f8722`. It takes maxima over endpoints and reduced residues before summing over moduli. At scale \(2H_1\), the bracket moduli are below \(H_1^{1/3}\). Removing prime powers costs \(O(H_1^{1/2}L^2)\) per modulus and then partial summation gives the required prime counts. The normalization is
\[
 \frac{C_y}{S(N)}
 \prod_{\ell<y,\ \ell\nmid N}\left(1-\frac1{\ell-1}\right)
 =1+O(L/y).
\]
Taking sufficiently large initial log savings absorbs both \(C_y/S(N)\ll L^{1/10}\) and the cost of converting the main integral to the ordinary prime count. This proves
\(\sum_{q\in I_1,\ q\ {\rm prime}} b_{mq}=\#\{q\in I_1:q\ {\rm prime}\}+O_A(H_1L^{-A})\)
uniformly, including empty and very short intervals. No relative error on the interval length is needed.

Summing over at most \(2P/H_1\) possible \(r\) and using the pointwise cap gives \(B_v^*\le3.30A_0+O_A(PL^{-A})\) separately for each \(v\). Zero extension outside \(I\) only lowers the count. There are at most \(2M\) distinct \(v\), so the positive excess sums to \(O_A(PM L^{-A})\). This also covers choosing up to \(L^J\) partner intervals for each \(r\) in the stronger test of [audit-paired-prime-cap, §5](audit-paired-prime-cap.md), by initially saving \(A+J+2\) log powers. In the model these intervals can even be chosen separately per row with the corresponding row-specific ordinary count on the right.

Finally \(3.30<512/153\le K(t)\), and the fixed-region model mass formula gives the claimed integrated upper envelope. These conclusions do not transfer the switched distribution law or any lower bound on genuine primes to the model.
