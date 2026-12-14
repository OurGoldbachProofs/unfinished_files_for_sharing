# Paying one pair-of-marks block beyond the B41 cutoff

**Local signed payment.** In the actual B37 box I and with \(D=X^{.165}\) unchanged, we pay a two-mark product slice of the long-product correction in [B41 §5](../batch41/union.md). The result is a same-\(s\) norm estimate against a shared second leg. The slice has real signed contributions of main-term order on both sides; it is not empty and was not already negligible by absolute count. We do not pay the whole B41 correction.

## 1. The ordered two-band slice and its effect on the aggregate condition

Use the exact \(+2\) rows, prime label ranges \(p\in(X^{.15},X^{.16}]\), \(r\in(X^{.015},X^{.02}]\), ordinary \(s\) coprime to 6 and \(X<pq=rs-2\le2X\). Write \(L=\log X,\ H=\mathfrak S_2X/L^2\). Use the weights \(\omega_{pr}\), ordered star and form \(\mathcal C\) from [B40 §1](../batch40/wide-mark.md); \(\mathcal G\) restores the star exclusions and \(\|A\|_s^2=\mathcal G(A,A)\). Set \(B=\Lambda/\log-T_D\) with the same \(D=X^{.165}\). Let
\[
 \mathcal L=\mathbb P\cap(X^{.079},X^{.080}],\qquad
 \mathcal R=\mathbb P\cap(X^{.0835},X^{.084}],\qquad
 U_2(q)=\sum_{v\in\mathcal L,\ w\in\mathcal R}1_{vw\mid q}.
\]
Each product is counted once (the bands are disjoint). Every product \(f=vw\) satisfies \(X^{.1625}<f\le X^{.164}\), beyond the B41 cutoff \(F_0=X^{.162}\) but below \(D\). Write \(Z,B_0\) for the long marked-product correction and the unmarked part of \(B\), exactly as in B41 §5. The signed coefficient of \(U_2B\) in \(Z\) is **minus**, since \(\mu(vw)=1\). Put \(W_2=-U_2B\) and \(Z_*=Z-W_2\). We prove
\[
 \boxed{\quad
 \|W_2\|_s^2=O_A(X^2 L^{-A}),\qquad
 \mathcal C(Z,Z)+2\mathcal C(Z,B_0)
           =\mathcal C(Z_*,Z_*)+2\mathcal C(Z_*,B_0)+O_A(X^2L^{-A}) .
 \quad}                                                        \tag{1}
\]
Each \(A>0\) is fixed, and the estimates hold for every such \(A\). Thus the selected terms are paid including their cross terms with the entire remaining correction and the unmarked array. The reduction in support is real, but (1) gives no upper bound on the new right side. No change of cutoff on a masked array is made.

## 2. Same-\(s\) payment for a pair rather than a single tag

We give the parameter recheck of [B40 §2](../batch40/wide-mark.md). In a star pair, fixing \(f\mid q,\,g\mid q'\) with \(f,g\) of the chosen form is impossible if they share a prime: such a prime is \(>X^{.079}\) but then divides \(\Delta=r-r'\), with \(0<|\Delta|<X^{.02}\). All these tag primes are above \(r,r'\) and below \(p,p'\), and are coprime to 6. In a compatible pair the forced density relative to B37's unforced \(s\)-class is \(1/(fg)\). On each prime of \(f\) the conditional local polynomial of the two divisor sums is \(1-z_1\), not \((1-z_1)(1-z_2)\): the second divisibility is **impossible**, since otherwise the prime would divide \(\Delta\). The reverse statement holds for \(g\).

Expanding both \(T_D\)'s uses the classes at modulus \([p[f,d],p'[g,e],6]\), with at most two residues, and at most \(O(X/R_0)\) endpoint cost for fixed labels and factors in an \(r\)-dyad \(R_0\). Thus the total endpoint exponent on the entire original box is
\[
             1+.32+.02+2(.165+.164)=1.998.                    \tag{2}
\]
Let \(j_{f,g}(i,h)\) be the double convolution after extracting one factor \(\mu(n)/n\) per coordinate. The first-coordinate Rankin weight \(i^{1/8}\) costs at most \(C^{\omega(fg)} f^{1/8}\) at the forced primes, and \(h^{1/8}\) costs \(C^{\omega(fg)}g^{1/8}\), by the separate local factors above. At all other primes the product of weighted absolute norms is \(\exp(O(L^{1/4}))\) as in B40. Summing the density over \(f,g\) costs only \(L^{O(1)}\); in fact \(f,g\) each have two tags and \(\sum_f 1/f\ll1\). Truncate \(i,h\) at \(X^{.1645}\); the discarded norms save \(X^{-(.1645-.164)/8+o(1)}\). The inner Möbius-PNT sums still have length at least \(X^{.0005}\), so each with its logarithm contributes \(1+O_A(L^{-A})\) before division by its log denominator. The completed main term is zero by the forced factor on each axis. This gives the arbitrary-log bound on \(\mathcal C(U_2T_D,U_2T_D)\).

If \(U_2(q)>0\), \(q\) has two distinct true prime factors, so \(\Lambda(q)=0\) **exactly**. There is no proper-power exception to pay here. By the star restoration estimate of [B37 §3](../batch37/window.md), which costs \(X^{2-.0075+o(1)}\) for our divisor-bounded arrays, the same arbitrary-log bound holds for the restored \(\|U_2 B\|_s^2\). For the cross terms of (1), all of \(B_0,Z,Z_*\) are pointwise bounded by fixed powers of \(\tau(q)\) (up to a constant). They have \(\|\cdot\|_s\ll X L^C\) for some fixed \(C\) by [B40 (7)](../batch40/wide-mark.md) and the absolute divisor moments, using the \(O(1)\) possible r's for each \(p,q\). Cauchy in \(\mathcal G\) followed by the same star error proves (1). More generally the bound holds with any one common \(G\) satisfying the B40 sup and norm bounds, including the true test below.

## 3. A true signed cancellation, not a vanishing signed mass by default

Take two other disjoint prime bands, with exponents \((.070,.071]\) and \((.090,.091]\). For each sign let \(J_\pm(q)\) indicate a genuine product \(q=v w a u\), with \(v,w\) as above, \(a\) in the first band for \(J_-\) or the second for \(J_+\), and \(u\) prime exhausting the q-window. The primes are all distinct. For the negative test \(u>X^{.605}\); for the positive test \(u>X^{.585}\). In both cases \(U_2=1\) on the test. On \(J_-\) all three pairs from \(v,w,a\) are below \(D\) and the triple exceeds \(D\). On \(J_+\) only the \(vw\) pair is below \(D\), and the triple exceeds \(D\). In each case no divisor containing \(u\) is below \(D\). Substituting directly in \(B\) gives
\[
  B(q)=-1+\log_q(vwa)<-.72 \quad(J_-),\qquad
  B(q)=1-\log_q a>.89 \quad(J_+).
\]

The real test \(J_-\) has single-row weighted mass \(\gg X/L\). Fix \(p,v,w,a\). The first-row conditions leave the last prime \(u\) in a unit class modulo \(3r\) (one class mod \(r\) from \(pvwau+2\), and one of the two units mod 3 since \(s\) is a unit there). Parity holds automatically. There is no possible common prime between \(r\) and \(pvwa\). Sum over \(r\le X^{.02}\) by maximal prime-counting BV at \(u\)-length at least \(X^{.605}\). The row weights are bounded and the integral main terms sum to \(\gg X/L\) by the four fixed harmonic masses and that of \(r\); error is \(O_A(XL^{-A})\). This counts each such \(q\) without ambiguity in \(v,w,a,u\). By Cauchy on the actual \(s\)'s, using \(\sum_s 1/s\ll L\), followed by star restoration, \(\mathcal C(J_-,J_-)\gg X^2/L^3\asymp LH^2\). Take the single common second test \(G=J_-\). Nonnegativity gives \(\mathcal C(U_2 B_-,G)\ge .72\,\mathcal C(J_-,J_-)\); (1)–(2) give \(\mathcal C(U_2 B_+,G)=\mathcal C(U_2 B_-,G)+O_A(X^2L^{-A})\), where \(B_\pm=\max(\pm B,0)\). Thus both paid sides are at least of order \(LH^2\) on one common test. This does not assert that all the positive weight against \(J_-\) comes from the particular \(J_+\) shape.

## 4. What M6 does, and where it no longer pays the exact counts

Use the exact finite [M6 identity, locked Lean statement and proof](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/eb83616f8264f878ca7f3ef9354e797c99c694b9/lean/Conjectures/TwinPrimes/QuotientLabelOverlapTruncations.lean#L201), as recorded in the [old-41 audit](../../round97/repository/audit41/41.tsv); the arithmetic estimate in the older M6 application is not taken over. Let \(P_0=\mathcal L\cup\mathcal R\), and \(d(E)=\prod_{u\in E}u\). The indicator of **exactly one prime factor with multiplicity from each band** is
\[
 I_{1,1}(q)
   =\sum_{\substack{v\in\mathcal L\\w\in\mathcal R}}
        \sum_{E\subseteq P_0}(-1)^{|E|}1_{v w d(E)\mid q}.      \tag{3}
\]
This follows by testing the cofactor \(q/(vw)\) for any further prime from \(P_0\). Equivalently keep the exclusion set \(P=P_0\) in **all three** calls to M6 with \(k=2\). Vary only the selection set \(S\) among \(P_0,\mathcal L,\mathcal R\), and subtract the two monochrome identities from the first. Shrinking the exclusion set in a monochrome call would give a different identity. One must multiply \(vw\) and \(d(E)\), **not** take their lcm. The \(E=\varnothing\) term is exactly \(U_2\), the part paid here. The two witness shapes in §3 really have \(I_{1,1}=1\) for these bands, though they are not asserted to have only two tags in the entire broader band of B41.

If \(E\) reuses \(v\) or \(w\), a square of a prime \(>X^{.079}\) divides \(q\). Summing \(q\)'s divisible by such a square and using \(O(1)\) r's per \(p,q\) costs \(O(X^{1-.079+o(1)})\) at the level of actual rows; all expansion weights are bounded by fixed divisor powers. By B40 (7) this gives a power-saving squared norm. The first new **distinct** tag \(u_0\in E\), however, can force a product \(vwu_0>X^{.2415}\). This is outside (2) and the small-cost completed convolution. Such terms cannot merely be dropped before applying (3). For example take distinct \(v,u_0\) in \(\mathcal L\), \(w\in\mathcal R\), and \(u\) prime with \(q=vu_0wu\) in the actual row. All three pairs of the first three are below \(D\), the triple is above \(D\), and the last factor is \(>X^{.596}\). Thus \(B(q)=-1+\log_q(vu_0w)<-.70\). The same single last-prime BV and the same-\(s\) Cauchy lower bound as in §3 show an absolute cost \(\gg LH^2\) on this triple shape with itself on the other side. This is a check on the missed sector, not a bound on the sum of all its signed compensations.

In particular M6 supplies the **algebra** for the first overcount correction and for the true witness with fixed occupancies. An upper/lower Bonferroni inequality for the indicator cannot be multiplied by a signed \(B\) to conclude cancellation. The actual numerical gate remains the B41 one with \(Z\) replaced by \(Z_*\); no arbitrary \(q'\)-label adaptation and no new complete-band upper bound is obtained. The finite [pair_check.py](pair_check.py) checks the margins, real-root geometry, M6 distinction and the pointwise signs, not the arithmetic distribution.
