# After B51: an actual unmarked semiprime slice and its first unpaid term

Work on the fixed \(+2\), common ordinary \(s\), ordered-star sample of [B37 box I](../batch37/window.md), with the original \(\omega_{pr}\) and \(H=\mathfrak S_2X/(\log X)^2\). Put \(D=X^{.165}\), \(B=\Lambda/\log-T_D\), and write \(\mathcal M=\mathcal M_X\) for the exact nonnegative integral in B37 (3). We do not claim a bound for the whole [B36 test](../batch36/coupled.md#1-a-test-with-no-primality-restriction-on-s). The local results below pay the *short comparison part* of one real unmarked semiprime block, not the block itself. All references to B51 below use its accepted paper estimate, not a conjectural input.

## 1. Debit and credit on the original rows

Use \(B_0\) (no prime factor from \((X^{.02},X^{.162}]\)) and the uncropped long marked correction \(Z\) of [B41 §5](../batch41/union.md#5-stop-criterion-for-the-entire-wide-band). Let \(W_2\) be the exact [B42](../batch42/pair-payment.md) slice and \(W_3\) the exact [B43](../batch43/third-dispersion.md) slice. Define
\[
                  Y=B_0+Z-W_2-W_3 .
\]
The short marked-product polynomial and \(W_2\) have negligible restored Gram norm; [B51](../batch51/bilinear-residual.md) gives \(\mathcal C(W_3,B)=o(H^2)\), **not** \(\|W_3\|_s=o(H)\). Thus, for box I,
\[
 \mathcal V_I
 =\mathcal C(Y,Y)-\mathcal C(W_3,W_3)+o(H^2)
 =\mathcal C(B_0,B_0)+\mathcal Q(Z-W_2-W_3)-\mathcal C(W_3,W_3)+o(H^2),       \tag{1}
\]
where \(\mathcal Q(A)=\mathcal C(A,A)+2\mathcal C(A,B_0)\). The negative credit is charged exactly once, and cannot be spent on unrelated cross terms. This uses the exact B41 decomposition, without further intersecting any Gram-small array with an arbitrary mask. The micro/thin deletions are not a second credit in (1).

The second B37 box keeps its original long remainder. Also these two boxes have genuinely disjoint \(s\)-supports for large \(X\): box I requires \(s>X^{.98}\), whereas box II has \(s\le(2X+2)X^{-.06}\). Hence their pairwise cross term vanishes even in the full B36 sample. They need not be orthogonal to the **rest** of that sample. More precisely, in the full restored Gram form split the outside row sum according as \(s\) lies in the box-I range, the box-II range, or neither. Denote the \(H\)-normalised limsup norms of these three actual outside sums by \(e_{oI},e_{oII},e_{o0}\), and of the two actual box sums by \(e_I,e_{II}\). The B36 star-restoration bound and the triangle inequality on each disjoint \(s\)-range give the sufficient budget
\[
             (e_I+e_{oI})^2+(e_{II}+e_{oII})^2+e_{o0}^2\le .000046.             \tag{2}
\]
Here \(e_I\) must be measured from (1) or a valid bound on it, not credited a second time. Neither the box-II estimate nor the three outside prices are supplied here.

## 2. The true unmarked slice and its known part

Use the genuine first shape tested in [B40 §4](../batch40/wide-mark.md#4-same-s-genuine-tests-and-the-first-unpaid-block):
\[
 \mathcal U=\mathbb P\cap(X^{.28},X^{.30}],\quad
 J(q)=\sum_{\substack{u\in\mathcal U\\u\mid q}}P(q/u),\quad
 J_E(q)=\sum_{\substack{u\in\mathcal U\\u\mid q}}T_E(q/u),\quad E=X^{.10}.
\]
In a true \(J\) event \(q=uv\), \(v\) is a genuine prime in \((X^{.54},2X^{.57}]\), and \(u\) is unique. Both factors exceed \(D\); no wide, micro, or thin label occurs, and \(B_0=-1\) there. Thus \(-J\) is an actual piece of \(B_0\). The proxy \(J_E\) is a **sum over incidences**, not an indicator of exactly one possible \(u\); keep it unmasked. Only \(J\) is removed from the unmarked row array. For proper prime powers \(v\) the discrepancy between \(P(v)\) and \(\Lambda(v)/\log v\) is negligible even with the other row: for fixed \(p,u,v\) only \(O(1)\) labels \(r\) occur, and summing the powers \(v\) over \(p,u\) costs \(X^{.5+.08+.15+o(1)}\) real rows. This proves also that \(J-J_E\) is the corresponding *long* cofactor sum up to \(o(H^2)\) in the tested mixed form.

Let \(\mathcal K(p,r,p',r')\) be the local factor in B37 (3), \(I\) its actual common \(s\)-interval. Define the exact real integral
\[
  \mathcal M_J
   =\sum_{p,r,p',r'}^{*}\frac{\omega_{pr}\omega_{p'r'}}{pp'}
         \mathcal K(p,r,p',r')
       \sum_{u\in\mathcal U}\frac1u
          \int_I\frac{s\,ds}{\log(q(s)/u)\log q'(s)} .                        \tag{3}
\]
The summation notation here means differing labels and the star included in \(I\); it does not introduce an independent \(s\)-sample. This is \(\asymp LH^2\) by positivity of the same local factor and Mertens. In fact \(\mathcal M_J/\mathcal M< .11\) for all sufficiently large \(X\), using \((.85+o(1))/.54\) and \(\sum_{u\in\mathcal U}1/u\longrightarrow\log(15/14)\). We will keep (3), not replace it by an asymptotic multiple of \(\mathcal M\).

**First comparison: the short right weight while \(v\) is truly prime.** Set \(D_-=X^{.08}\). The calculation of B37 §3 gives
\(\|T_D-T_{D_-}\|_s=O_A(XL^{-A})\): its largest \(DD'\) endpoint price is \(X^{1+.32+.02+.33}\); for the Rankin correction one may cut at \(X^{.04}\) in each coordinate, leaving inner Möbius-PNT lengths at least \(X^{.04}\). Thus only \(\mathcal C(J,T_{D_-})\) is needed. After fixing \(p,u,r'\), count \(v\) truly prime in the linear congruence
\[
                 r'puv\equiv 2(r-r')\pmod{r p'd},
                 \qquad d\mid q',\quad d\le D_-,
\]
together with \((s,6)=1\). The resulting reduced modulus is \([6,r p'd]\ll X^{.26}\), while the shortest \(v\)-length is \(X^{.54}\). Every occurring modulus has bounded label multiplicity: \(p'\) is the only possible prime factor above \(X^{.15}\), the possible \(r\)'s are among \(O(1)\) factors above \(X^{.015}\), and the \(2,3\) fold costs at most four choices. Incompatible classes are discarded. Maximal prime BV therefore applies on \(v\); after multiplying by the \(O(X/R_0)\) original variation and summing the \(O(R_0)\) outer \(r'\), \(\sum_{p,u}X/(pu)\) is only \(XL^{O(1)}\).

For every \(d\le D_-\) the fixed \(u\) is a unit away from all modulus factors and only scales the true counting variable \(v=q/u\). In the local factors of B37 (3) the finite divisibility prices for \(d\) are unchanged. Completion by the same Möbius-PNT convolution (Rankin cut at \(X^{.04}\)) gives (3), with the literal Jacobian \(dv=r\,ds/(pu)\). If a local factor at \(u\) is isolated in this completion instead, the relative \(O(1/u)\) change summed over \(u\) is power-small. We obtain
\[
     \mathcal C(J,T_D)=\mathcal M_J+o(H^2),\qquad
     \mathcal C(J,J)\ge \mathcal M_J^2/\mathcal M-o(H^2).                      \tag{4}
\]
The latter follows by Cauchy in the restored Gram form and the exact denominator \(\mathcal G(T_D,T_D)=\mathcal M+o(H^2)\).

**Reverse comparison: keep \(q'\) truly prime and pay only \(J_E\).** In the left product \(z=rs\) the expansion of \(J_E\) imposes fixed class \(z\equiv2\bmod K\) with \(K=pue\), \(e\le E\) odd squarefree. Fix \(r'\) and use the same true \(A_{r'}(r)\) and true \(B_{r'}(s)=1_{(s,6)=1,\,X<r's-2\le2X}\sum_{p'}\alpha_{p'}1_{p'\mid r's-2}P((r's-2)/p')\) as in B51. Use the two modulus slots
\[
                 R=u e\le X^{.40},\qquad S=p\le X^{.16},\qquad N\ll X^{.02}.
\]
The three powers in Fouvry's published [case (C.4)](https://www.numdam.org/article/ASENS_1987_4_20_4_617_0.pdf#page=4) are at most \(.960,.850,.945\), so the same signed estimate applies. Keep 3 in \(K\) for true short SW. The coefficient to restore, besides the original label weights, is
\[
                \mu(e) \frac{z}{r'}\left(1-\frac{\log e}
                                     {\log(z-2)-\log(pu)}\right).
\]
As in B51, separate by a geometrically convergent expansion with ratio at most \(.46\). In each power expand \((\log p+\log u)^j\) binomially into the two modulus slots. Their absolute coefficients (with logs divided by \(L\)) sum to at most \(.46^j\); a polylogarithmic truncation restores arbitrary log accuracy. Only the \(z/r'\) times functions of \(\log(z-2)\) stay for partial summation, and the product-endpoint grid and star edge are as in B51. Precisely, the \(+1\) endpoint cost in a grid before weights is \(O(X^{.02+.56})\); after multiplying by \(X/R_0\) and summing \(r'\) it remains power-small. No cofactor \(v\) primality is claimed at this step.

The calibration in B50 §3 applies with the additional genuine label \(u\): it exceeds all \(p,r,p',r',e\), so \(p',r'\) have exactly the same possible unit collisions as before. The \(u\)-labels have bounded multiplicity in \(K\). The \(k\le L^B\) BV on \(q'\) still uses modulus \(6r'k\); the short SW still tests \(r\equiv r'\bmod k\), and also \(r\equiv2r'\bmod 3\) when \(3\mid e\), with the same \(\phi(3)\) reconciliation. Larger \(k\)'s and the \(r'^2\) lift are charged as in B50; \(\sum_K1/\phi(K)\) grows only logarithmically. Thus the transfer yields the original right prime integral, not one sampled separately. At the forced prime \(u>|\Delta|\), the residue on \(q'\) is automatically a unit, at density \(1/(u-1)\), and the \(e\)-sum excludes \(u\). Completing the short logarithmic sum as in B43 gives the relative \(1/(u-2)\) price; using \(1/u\) instead costs a power by \(\sum_u u^{-2}\ll X^{-.28}\). The inner completed-variable length is at least \(X^{.06}\) when the Rankin index is cut at \(X^{.04}\). We conclude
\[
                 \mathcal C(J_E,P)=\mathcal M_J+o(H^2).                       \tag{5}
\]
All of (4)–(5) have the same row windows, \(s\) and \(\mathcal K\). This is an actual use of the fixed class and both modulus slots with the second row prime kept. It pays an estimator for \(v\), not the shortage in identifying a genuine \(v\) prime.

## 3. Keep the previously charged W3 term separate

In exploiting (4)–(5) **after** (1), \(\mathcal C(J,W_3)\) is not covered merely by the small B51 value \(\mathcal C(B,W_3)\). This one bookkeeping bridge can be evaluated with the same theorem on the *same* \(W_3\) support; no new three-tag box or new cutoff is being added. Write \(\mathcal M_{\circ,J}'\) for (3) with the \(u\)-sum on the **second** quotient and with the first-row \((p,r)\) in the original B43 cell. Put
\[
        \mathcal M_{3,J}=\xi_3\,\mathcal M_{\circ,J}',\qquad
        \xi_3=\sum_{f\in\mathcal F}\prod_{\ell\mid f}\frac1{\ell-2}
\]
exactly with B43's \(\mathcal F\). In particular \(0\le\mathcal M_{3,J}\le \xi_3\mathcal M_J\) by symmetry of the uncut box. Then
\[
                              \mathcal C(W_3,J)=-\mathcal M_{3,J}+o(H^2).     \tag{6}
\]
Here is the transfer of the earlier dispersion estimate needed to justify (6). Change only the long coefficient of B50/B51 to the bounded genuine sequence counting \(r's-2=p'u'v'\) with \(u'\in\mathcal U\) and \(p',v'\) prime, preserving \(\alpha_{p'}\). Its nonzero representation is unique: its short, medium, and long prime ranges are disjoint. The fixed left class, the SW short sequence, and all four tag/label weights in \(pfe\) stay unchanged. On \(M\le X^{.502}\) use the absolute B50 left estimate for all the small \(e\)'s, also \(e\le X^{.009}\): the B50 proof bounds that very left sequence for every odd \(K\le3X^{.502}\), with at most eight bounded-variation terms in \(\kappa_f\). It does not need a lower bound for \(e\) there. On \(M>X^{.502}\) use exactly the B51 signed estimate. Return to the original right integral by fixing \(p',u'\) and taking BV over \(r'\) at length \(X/(p'u')\gg X^{.54}\), at the same small moduli \(6r'k\ll X^{.016}L^B\). The factor \(1/u'\) comes from \(dv'=dq'/u'\); no \(\alpha_{p'}\) or prime axis is averaged away.

All prime factors of the high original \(m\) are \(\le X^{.165}\), so even where \(m>v'\) a nonunit class cannot contain this \(v'>X^{.54}\). The extra \(u'>X^{.28}\) is a unit at \(m\). If \(p'\mid K\), the true star is empty as in B51; before comparing principal integrals remove at most \(O(1)\) such \(p'\)'s per modulus by \(O((X/R_0)/p'+1)\) integer \(s\)'s, independently of \(u'\). Accordingly the finite local calculation for \(e,f\) is the same as B43 (3): relative \(1/(\ell-2)\) for forced tags, one-dimensional Möbius-PNT and \(1-3+3=1\) for the full sum over \(S\) in \(\kappa_f\). The prime integral carries the genuine \(p',u',v'\). This proves (6), not a general theorem for arbitrary second arrays.

## 4. The first unpaid test, and why the reverse split stops

Write \(\mathcal D_J=\mathcal C(J-J_E,P)\), with the original common \(s\) and both the prime tests in its definition exactly as above. Equations (4)–(6), and the already negligible short products and \(W_2\), give
\[
 \mathcal C(Y,Y)-\mathcal C(Y+J,Y+J)
        =-2\mathcal D_J-2\mathcal M_{3,J}-\mathcal C(J,J)+o(H^2).              \tag{7}
\]
Thus an explicit sufficient next research test (not a required identity or a proved bound) is
\[
 \boxed{\quad
 \liminf_{X\to\infty}
    \frac{\mathcal D_J+\mathcal M_{3,J}+\mathcal M_J^2/(2\mathcal M)}{H^2}
       \ge0 .
 \quad}                                                                     \tag{8}
\]
This would pay removal of one actual unmarked negative piece \(-J\) from the post-B51 residual; it spends no second \(W_3\) credit. The **exact** stop test for this proposed deletion is a negative fixed gap, on an unbounded sequence, for the same quantity with \(\mathcal C(J,J)/2\) in place of the explicit lower price. Such a gap would reject this deletion, not B36 (4) or the \(A_2\) target. Equivalently the unestimated genuine mixed count in (8) is \(\mathcal C(J,P)\) with its explicit model \(\mathcal M_J\) removed. Taking \(\mathcal C(J,P)\ge0\) does not suffice even with the lower-price term in (8).

A reverse factorisation must still preserve the actual primes \(v\) and \(q'\) on the same \(s\). At fixed labels \(p,r,p',r',u\) these are two linked prime variables:
\[
                  r p' q'-r' p u v=-2(r-r').
\]
Taking \(v\) as a new formal variable inside the long coefficient now makes that coefficient depend on the short prime \(r\) and the modulus labels. A single-sequence Fouvry statement does not give such a coupled count. If instead one expands \(P(v)\) into its actual von Mangoldt divisor sum, the generic remaining modulus is \(K=pue\). For a candidate exponent \(\theta=\log_XK\), let \(a_1+a_2=\theta\) be any two-slot split and let \(\nu=\log_XN\). Even before matching the actual label sizes, the first and third inequalities of (C.4) force
\[
 2a_1+a_2\le1,\qquad (3/2)a_1+2a_2+(5/4)\nu\le1
   \quad\Longrightarrow\quad \theta\le .6-\nu/2 .                            \tag{9}
\]
The full exponent requirement has further strict margins. For example take \(p=.159,\ u=.299,\ e=.170\) in fixed small right-hand bands of **prime** exponents, and let \(v=e\,w\) with \(w\) a genuine prime at exponent \(.372+O(10^{-6})\) in the actual product window. Here \(K\) has exponent \(.628+O(10^{-6})\), so (9) fails for *every* split, not just for the short comparison's split. Switching \(e\) to \(w\) would make the modulus exponent about \(.830\), not less. This is a nonzero long-divisor coefficient since \(1-\log e/\log v>0\). These are genuinely unmarked integers: all three factors \(u,e,w>D\), and \(T_E(v)=1\) while \(P(v)=0\). They occur on \(\gg X/L\) actual first rows: fix \(p,u,e\) and use the ordinary BV on true \(w\) against moduli \(3r\), well below its half length. The resulting nonnegative row indicator has restored Gram square \(\gg LH^2\) by Cauchy in the common \(s\) (and the usual star error). This is **not** a lower bound after requiring the second quotient to be prime. It does show why this unpaid cofactor is not an automatically small absolute deletion on the actual table.

The pinned [M6 finite identity](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/eb83616f8264f878ca7f3ef9354e797c99c694b9/lean/Conjectures/TwinPrimes/QuotientLabelOverlapTruncations.lean#L188) has a fixed prime exclusion table and \(k>0\). With the new \(u\)-band as selection table and the union of that band with B41's band as exclusion table, its exact \(k=1\) test returns 1 both on a true \(q=uv\) and on the displayed fake cofactor \(q=uew\). The wide-label table alone is empty for both; its empty product is just elementary inclusion–exclusion, not the \(k>0\) lemma. Repeated labels require the product, not lcm, in the finite identity. Even perfect deduplication preserves the same \(s\) and \(q'\) but cannot resolve primality of \(v\). This is a boundary of the tested method, not a contradiction to a different signed dispersion estimate.
