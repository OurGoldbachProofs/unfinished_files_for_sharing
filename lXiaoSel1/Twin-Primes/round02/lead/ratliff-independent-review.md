# R2 / lead — independent review of a proposed shortcut below the one-third split

**Decision:** reject the general raw Type II estimate as printed. This does not refute the actual prime-quotient asymptotic, and does not adjudicate unrelated statements in the preprint.

**Source and scope.** Marshall Ratliff, [Quotient-Weighted Type II Reductions and Product-Modulus Targets](https://zenodo.org/records/20287705), Zenodo record 20287705. I independently checked the local TeX MD5 dd88ae260d2af5ae9307baeff053a330 against the Zenodo listing. The record says v1, the filename says v2_8 and the embedded date says v2.7. This audit attaches to the bytes and the source line numbers, not the version label.

* Lines 122–129 and 165–233 distinguish the actual two-prime quotient main term, with oddness of \(q\) and a residual singular series. Lines 293–305 distinguish a smooth, single-prime quotient main term. Lines 382–385 have an oddness condition on \(qd\) for signed Type I. The author is aware of differing local factors.
* But the **separate** Type II block at lines 460–470 specifies divisor-bounded coefficients and subtracts \(q/\varphi(q)\) from \(\Lambda(qmn+2)\) in every term, with no projection of the joint residue classes of \(m,n\). Lines 493–542 state the completion range and explicitly write a small-o second-moment target for this raw error. No local renormalization of these general weights is stated there. Line 293 warns this subsection is not used for the paper's main theorem; this review addresses the proposed transfer from it to our lower-\(q\) semiprime band, not the entire manuscript.

## Counterexample to the broad reading

Choose \(Q=y^{1/4}, M=N=y^{3/8}\) and the usual dyadic ranges \((Q,2Q],(M,2M],(N,2N]\). Thus \(QMN=y\), \(QM=y^{5/8}<y^{2/3-\varepsilon}\) for \(\varepsilon=1/48\), and \(M\le N\). Let \(W\) be nonnegative, smooth, compactly supported on the positive axis, equal to one on \([1,8]\). If a narrower cutoff is required, shrink all three dyadic ranges to a positive-width subinterval in its positive interior; the same lower bound follows. Take
\[
 \alpha_m=1_{m\equiv1\bmod6},\qquad\beta_n=1_{n\equiv1\bmod6}.
\]
For prime \(q\equiv1\bmod6\) all selected arguments \(qmn+2\) are odd multiples of 3. Nonzero von Mangoldt terms require \(qmn+2=3^j\). For fixed \(q,m\) there are at most \(O(\log y)\) such \(n\), the total weighted contribution for fixed \(q\) being \(O(M\log^2 y)=o(MN)\). Meanwhile the subtracted term is \(\gg MN\). The prime number theorem modulo 6 gives \(\gg Q/\log y\) such primes \(q\). Therefore, even when the outer sum is restricted to prime \(q\),
\[
 \sum_{q\sim Q}|E_q^{\rm II}|^2\gg \frac{Q M^2 N^2}{\log y}=\frac{y^2}{Q\log y},
\]
contrary to the displayed little-o target. All three input variables are odd. Merely enforcing oddness would not repair this. Nor would multiplying the same unprojected main term by a bounded positive singular factor. The example exploits a local obstruction that a completely projected model \(\Lambda_w(qmn+2)\) with \(w\ge3\) would correctly suppress. We claim no counterexample to that new model.

## What fails to transfer

If “Type II” is instead intended to stand only for particular coefficient systems in a specific identity, the counterexample does not automatically apply to that smaller family. However, the proof would then have to use their extra structure: \(n=(ab-2)/(qm)\) inside the completion retains its coefficient \(\beta_n\); generic divisor-bounded coefficients do not furnish the short smooth Fourier ranges asserted at lines 502–508. The displayed arithmetic inequality \((QM)^3<y^2\) correctly compares scales **if** the preceding estimate is valid; it does not prove the missing completion or remove local bias. Lines 552–570 explicitly assume that step before treating \(q<y^{1/3}\). Accordingly we cannot import a constant-one asymptotic there. This blocks the offered proof, not the arithmetic conclusion and not the RCI conservation identity.

**Repair tested next:** use actual prime coefficients or rough products, keep the local correction, and seek only the one-sided aggregate required by [the two-shell test](two-shell-audit.md).
