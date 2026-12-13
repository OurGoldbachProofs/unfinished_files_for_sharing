# R82b · A signed subprojection on arcs of limiting measure 6/π²

**Paper result.** The phase and both true lists retain the orientation \(n,n+2\) and the normalization of [R81 (1)](../../round81/lead/bridge.md). The result eliminates specified conductor pairs, not all frequencies in these arcs. In particular the arc measure below is **not** a percentage of the required cancellation. The independent analytic ingredients are [R82a](hybrid.md) and the complete-numerator calculation of [Fourier R2 §2](../../route-fourier/round2.md). The final comparison uses R81 as input; it does not revisit its ordinary candidate count.

## 1. True signs and the local erasure test

Write \(e(t)=\exp(2\pi i t),\ L=\log X,\ N=\sqrt X,\ H=\mathfrak S_2 X/L^2,\ \mathfrak S_2=2\prod_{p>2}(1-1/(p-1)^2)\). All unshifted lists are on \(X<n\le2X\). Use \(P(n)=1_{\mathbb P}(n)\) and write \(F_J(n)\) for the indicator of \(n=rs,\ r<s\) true primes, \(\log_X r\in J\). Take \(a=.161,\ b=.46,\ J_1=(a,b],\ J_2=(b,\infty)\). The positive part is
\(W_+=1_{P^-(n)>X^a}(1-k/2)_+\), with k the number of distinct prime divisors in \((X^a,X^b]\). Since \(a+2b>1,\ 2b<1\), up to repeated factors costing \(O(X^{1-a})=o(H)\),
\[
 f=\lambda W_+=-P+\tfrac12 F_{J_1}+F_{J_2}.
\]
Use the right side as the exact Fourier list; the negligible replacement is made **before**, not separately inside, the arc decomposition. For \(S_c(\alpha)=L\sum_{X<n\le2X}c(n)e(n\alpha)\), the original target satisfies
\[
 D_X=H^{-1}\sum_{X<n\le2X}\lambda(n)W_+(n)P(n+2)
    =\frac{\Re\int_{\mathbb T}e(-2\alpha)S_P(\alpha)\overline{S_f(\alpha)}\,d\alpha}{\mathfrak S_2 X}+o(1).                       \tag{1}
\]
The two top endpoints cost \(O(1/H)\). The constant L here is not \(\log p\). The estimates also hold separately for each displayed list and for any fixed subdivision of \(J_1,J_2\), including \(J_*=(.2,.222]\).

I checked the [community statement ThreePrimeSwitchLoss, lines 8–11](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b7915e0f7172b5a939700f953cc5a8b577d6841e/lean/Conjectures/TwinPrimes/ThreePrimeSwitchLoss.lean#L8-L11) on local pin b7915e0f, without running Lean. With \(U=\lfloor2X\rfloor,\ Y=\lfloor X\rfloor\) it prices \(p\) prime with \(p+2=rst,\ r<s<t\) primes, \(U^2\le r^7,\ rs^2<U\), at \((.15+o(1))H\). This is the reverse orientation, and even a reflected copy would hit **no term** in (1): such a triple in the left dyad cannot have at most one band divisor. Erasing it from the clipped list therefore saves zero. In the unclipped test with all three factors in band, \(\lambda(1-k/2)=+1/2\), not \(-1/2\); using a triple price there would be a different test.

## 2. The decomposition, including nonunits

For \(q\le N\), write \(\alpha=u/q+\beta\) with \((u,q)=1\). For a character modulo q of primitive conductor d write \(\chi^*\) for the underlying primitive character, and let \(\tau_q(\xi;j)=\sum_{u\bmod q}^*\xi(u)e(ju/q)\). Put
\[
 G_c=\frac1{\phi(q)}\sum_{\chi(q)}\tau_q(\bar\chi;1)\chi(u)
          L\sum_n c(n)\chi^*(n)e(n\beta).
\]
All n-sums are on the original dyad. In particular the inner sum uses **primitive**, not induced, values even off the units. For P the expansion is exact. For \(F_J\) there is a correction \(S_{F_J}=G_{F_J}+U_J\):
\[
 U_J=
 \sum_{\substack{r\mid q,\ r\ {\rm prime}\\ \log_X r\in J}}
 b(r,q)L\sum_{\substack{X/r<s\le2X/r\\s\ {\rm prime}}}
       e(sr\beta)e(su/v),\quad
 v=q/r,\qquad
 b(r,q)=
 \begin{cases}r/(r-1),&r\nmid v,\\1,&r\mid v.\end{cases}          \tag{2}
\]
Indeed the only possible nonunit prime factor is \(r\mid q\); then \(s>N\ge q\). When \(r\nmid v\), primitive evaluation at rs retains just the principal component at r, which has additive average \(-1/(r-1)\) on units there; at v the reconstructed phase is \(e(su/v)\) by CRT. When \(r\mid v\), the principal component on the full r-power has additive average zero. This proves (2), including repeated r in q. Expand \(e(su/v)\) on characters modulo v by the ordinary unit formula; this uses \(s>q\). The numerator characters are lifted to q; the conductor is still their primitive conductor \(d\mid v\). Factors \(r\in J_2\) need not be below \(\sqrt X\) in the original list; only the correction forces that inequality. There are at most four candidate r for each q, in fact at most three.

Let a superscript \(>\) on S retain precisely
* \(d>X^{.31}\) in G;
* \(d>X^{.24}\) in U.

Use these cuts on each list separately, and extend by linearity to f. They are not a cut on q or on n. A sharper version below permits smaller subsets **of discarded conductor pairs** to be discarded, provided the choice is independent of the reduced numerator.

## 3. Complete numerators and the common-divisor gain

The estimates here are at a fixed \(|\beta|\le L^{12}/X\); all fixed powers of L may be absorbed in \(L^{C_0}\) by increasing an absolute \(C_0\). The Gauss bounds are
\[
         |\tau_q(\xi;1)|\le\sqrt d,\qquad
         |\tau_q(\xi;-2)|\le3\sqrt q
\]
for conductor d. Indeed Möbius exclusion of the primes of q outside d leaves induced complete sums modulo \(q/c\); the surviving lift factor \(q/(cd)\) must divide the additive frequency and costs at most that factor times \(\sqrt d\). This is why even q are allowed, including powers of 2.

For G set \(R=1\); for U use \(R\le r<2R\) dyadic. Write \(M=X/R\). At each d, the sum of moduli of the coefficients multiplying numerator characters in the expansion is
\[
        \ll L^{C_0}\frac{X\sqrt d}{q}t_R(d),\qquad
        d\mid q,\quad d\ll q/R.                                   \tag{3}
\]
Here \(t_R(d)\) is \(1/M\) times the sum over primitive characters of conductor d of the largest interval modulus, using the list c on \((X,2X]\) for G, or the prime list on \((M/2,2M]\) for U. In the latter case the interval is split in two at M. Partial summation costs \(O(1+X|\beta|)\) since \(r\asymp R\); \(1/\phi(v)\ll L R/q\), and the same \(t_R(d)\) covers every admissible r in that dyad. There is **no external sum over r** beyond the bounded number dividing a given q. By (1) of R82a,
\[
   \sum_{d\asymp Z,\ g\mid d}t_R(d)\ll L^{C_0}\mathcal W(X/R;Z,g).    \tag{4}
\]
The ranges needed have \(Z\le N/R\) up to dyad factors, so are in scope even after splitting M.

Consider one pair of pieces (one from each S), with parameters \(R_1,R_2\), and dyads \(q\asymp Q,\ d\asymp D,\ e\asymp E\) for the modulus and the two conductors. Sum the product with \(e(-2u/q)\) over all reduced u **before** taking the absolute value for each q. Using (3) twice, the second Gauss bound on the product character, and counting multiples of \([d,e]\) up to \(2Q\), the sum over q of those absolute values divided by \(X^2\) is at most
\[
 L^{C_0}\sum_{\substack{d,e\\[d,e]\le 2Q\\eR_2\ll Q}}
        \frac{\sqrt{de}}{\sqrt Q[d,e]}\,t_{R_1}(d)t_{R_2}(e).       \tag{5}
\]
No positive-semidefinite comparison is involved. For fixed d and \(g=(d,e)\), we have \(g\ll E,\ E\ll Qg/d,\ E R_2\ll Q\). Apply (4) **restricted to multiples of g**. The inner cost without \(t_{R_1}(d)\) is bounded, up to log powers, by
\[
 \frac{g}{\sqrt{QdE}}\mathcal W(X/R_2;E,g)
 \ll Q^{-1/2}+\frac{Q}{\sqrt{Xd}}+
                     \frac{\sqrt Q}{X^{1/3}d^{1/6}}.               \tag{6}
\]
For the second term use \(E^{3/2}\sqrt{R_2}\ll E\sqrt Q\le O(Q^{3/2}g/d)\). For the third use \(E R_2^{1/3}g^{1/3}\ll Q(g/d)^{2/3}g^{1/3}\le Qd^{1/3}\). Summing over \(g\mid d\) and over d in turn costs at most
\[
 L^{C_0}\max_{d\asymp D}\tau(d)\mathcal W(X/R_1;D,1)
 \left(Q^{-1/2}+\frac Q{\sqrt{XD}}+\frac{\sqrt Q}{X^{1/3}D^{1/6}}\right).  \tag{7}
\]

For \(L^{B_0}<D\ll Q\le N\) the parenthesis is \(O(D^{-1/2}+X^{-1/12}D^{-1/6})\).
With \(R_1=1,\ D\le X^{.31}\), multiplying by \(\mathcal W\) gives \(O(D^{-1/2}+X^{-1/300})\); the tight exponent is \(4(.31)/3-5/12\). For U, \(R_1\ll Q/D\) gives
\(\mathcal W\ll 1+D^{3/2}X^{-1/4}+D^{7/6}X^{-1/6}\).
At \(D\le X^{.24}\) the product is \(O(D^{-1/2}+X^{-1/150})\). The divisor factor is \(\ll D^{.001}\). Thus a sufficiently large fixed \(B_0\) pays all log losses, the dyadic sums and the integration over \(|\beta|\le L^{12}/X\), giving \(o(X)\) before the normalization in (1).

For \(D\le L^{B_0}\), (4) on the first leg may instead be given any log saving after removing conductor 1, by Siegel–Walfisz on genuine primes. For \(F_J\), fix r and use the larger prime \(s\gg\sqrt X\), with endpoints depending on r including \(s>r\); summing \(1/r\) is harmless. For U, \(M\ge\sqrt X\). Conductor 1 is covered by (7) itself for \(L^C<q\le N/L^C\) with C sufficiently large after \(B_0\), as the first two terms of (6) then save \(L^{-C/2}\) up to constants. For \(4\mid q\) it vanishes in the expansion: \(\mu(q)=0\) and \(\mu(q/r)=0\) for every correction r, since r is odd. Thus in either modulus range the estimate is valid whichever leg is low, and for their union by partition. All losses here are independent of C except constants in fixed-range Siegel–Walfisz. One can pay a further prescribed fixed log power by starting with larger constants.

## 4. A positive-measure family and the residual

Fix C as above, \(C>30\). Take disjoint arcs on the circle, one at each reduced numerator for each indicated q:
\[
\begin{array}{c|c|c}
 & q & \text{half-width}\\\hline
 \mathfrak M &q\le L^C & L^{12}/X\\
 \mathfrak A &L^C<q\le N/L^C & L^{12}/X\\
 \mathfrak E &N/L^C<q\le N,\ 4\mid q
       &\min(L^{12}/X,\ 4/(qN)-2/X).
\end{array}
\]
Cross distances with either of the first two rows are at least \(L^C/X\). For two denominators in the last row distinct centers are at least \(4/(qq')\) apart, and the two half-widths sum to at most this by \((N-q)(N-q')\ge0\). Ignore endpoints. The first two rows have vanishing total measure. In the last row
\(\sum_{4\mid q,\ q\le N}\phi(q)/q\sim N/\pi^2\):
the mean is \(\sum_d\mu(d)/(d[4,d])=1/\pi^2\) by separating odd d and twice odd d. Partial summation gives \(\sum_{4\mid q,\ q\le N}\phi(q)\sim N^2/(2\pi^2)\). The discarded small q and width cap affect only \(q\ll N/L^{12}\), contributing \(o(1)\). Hence
\[
             |\mathfrak E|\longrightarrow 6/\pi^2.
\]
On \(\mathfrak A\cup\mathfrak E\), (5)–(7) prove that one may replace \(S_P\overline{S_c}\) by \(S_P^>\overline{S_c^>}\) in the signed integral to \(o(X)\), even after inserting any measurable bounded factor depending on \(q,\beta\) but not u. This is true separately for \(c=P,F_J,f\). For \(q\le X^{.31}\) in \(\mathfrak A\) the retained product is empty. No conclusion of this kind is asserted pointwise at one numerator.

On \(\mathfrak M\), for P and each \(F_J\) the principal approximation, with arbitrary log accuracy, is
\[
 \frac{\mu(q)}{\phi(q)}\int_X^{2X}e(x\beta)Lg_c(x)\,dx,\qquad
 g_P(x)=1/\log x,\quad
 g_{F_J}(x)=
 \int_{\log_X t\in J,\ t<\sqrt x}\frac{dt}{t\log t\log(x/t)}.
\]
Use Siegel–Walfisz on s for each fixed r, then on r by partial summation, or use the same two steps after the character expansion. All prime axes exceed \(X^a\) and lengths are taken as differences of prefix sums, not by short-interval PNT. For \(L^{12}/X\) twists and \(q\le L^C\), the total errors are absorbed by choosing the fixed log saving after C. On \([X,2X]\), \(Lg_c(x)=m_c+O(1/L)\), with bounded variation uniformly, where
\[
       m_P=1,\qquad m_{F_J}=\int_{J\cap(0,1/2)}\frac{du}{u(1-u)} .
\]
The integrals are \(O(X/(1+X|\beta|))\); extend \(\beta\) to the line and apply continuous Parseval with shift 2. The scalar sum over q is absolutely convergent, \(\sum_q \mu(q)^2 c_q(-2)/\phi(q)^2=\mathfrak S_2\) with \(c_q\) the Ramanujan sum; the factor at 2 is 2. This gives \((m_c+o(1))\mathfrak S_2 X\) for the unnormalized major integral. Only the prime or two-prime **single-axis** data went into this step.

Define \(\mathfrak C=\mathbb T\setminus(\mathfrak M\cup\mathfrak A\cup\mathfrak E)\) and
\[
 \mathcal R_c=\frac1{\mathfrak S_2 X}\Re\left\{
 \int_{\mathfrak C} e(-2\alpha)S_P\overline{S_c}\,d\alpha+
 \int_{\mathfrak A\cup\mathfrak E}e(-2\alpha) S_P^>\overline{S_c^>}\,d\alpha
 \right\}.
\]
In particular
\[
 \boxed{\ D_X=-1+\tfrac12\log(.839/.161)+\tfrac12\log(.54/.46)
                    +\mathcal R_f+o(1)=-.094425504221\ldots+\mathcal R_f+o(1).\ }       \tag{8}
\]
The surviving product still has two large conductors; for \(F_J\) it includes the stated nonunit correction. The complement still has the **full** test. With [R81 (2) and its last displayed bound](../../round81/lead/bridge.md), one sufficient remaining input is \(\liminf\mathcal R_f\le.59775\), since this gives \(\liminf D_X<.50333\). No such bound is assumed proved. On \(Q,D,E\asymp\sqrt X\) with \(R_1=1\), even the first term in parentheses times \(D^2/\sqrt X\) in (7) has size \(X^{1/4}\), and the full right side before divisor and log losses has order \(X^{1/3}\), not \(o(1)\); the double-large barrier has not been crossed. The separate [band estimate](band.md) bounds one genuine contribution to this residual.
