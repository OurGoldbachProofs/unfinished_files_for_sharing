# Finite versions and proof crosswalk

The local public-facing candidates are the four finite assertions below, not the full analytic papers silently relabelled as elementary formalization targets. Every fact used in the finite versions is stated here or in the indicated proof section. The separate unknown CN has no proof and is not an ordinary lemma.

## H2 — a weighted two-sided sieve sandwich

Fix positive integers \(X,R,J,P,\ J\le P\). Take all positive odd solutions \(Qe-Bd=2,\ X<Bd\le2X,\ B,Q\le R\), with point weights \(0\le w\le1\) (zero may restrict the rectangle). Let
\[
 E=\sum w|\mu^2(d)\mu^2(e)-s_J(d)s_J(e)|,\qquad
 s_J(d)=\sum_{k\le J:k^2\mid d}\mu(k).
\]
Let A be the weighted count of tuples with an extra label \(J<k\le2J\) satisfying \(d=k^2h,\ (k,h)=1,\ k,h,e\) squarefree. Let D be the sum of \(2\tau(m)^2\tau(m+2)^2\) over integers \(X<m\le2X\) for which m or m+2 has a square divisor \(r^2\) with \(r>P\). Then
\[
 A\le E\le D+2X(1+\log R)^2/J+R^2P^2 .
\]
For each labelled solution the label is unique by prime exponents, and the error is one by [H2 §3](H2-square-threshold.md). Removing squares beyond P costs at most D by §2: the number of B,Q for fixed m is at most \(\tau(m)\tau(m+2)\) and each truncated product plus the full one is bounded by twice that. For the crossed short labels use the modulo \(2BQk^2l^2\) count in §2. The reciprocal sum over \(\max(k,l)>J\) is bounded by \(2(1/J)\cdot 2\), since \(\sum_{i>J}1/i^2\le1/J\). Integer rounding costs \(R^2P^2\). This proves the displayed finite assertion. Applying it with weights rescaled by \(L^2\), and the separate counting arguments in the paper, gives the full moving-cutoff result.

## M2 — finite transfer of the two surviving windows

Take \(1\le y<Z\), primes \(y<p<q\le Z\), \(|F_{pq}|\le1\), and a finite signed measure \(\nu\) on positive integers. Use \({\cal D}_Z,\lambda_d,G_Z\) as in [M2 §1](M2-pair-kernel.md). Write \(f(m)=\sum_{d\mid m}\lambda_d\) without the roughness prefactor, \(R(m)=\sum_{p<q:pq\mid m}F_{pq}\), restricting primes throughout to the stated range. Let \(C\in\mathbb R,\ E_n=\sum_{n\mid m}\nu(m)-C/n\). With \(J_{pq}\) as in (2) there,
\[
 \left|\sum_m\nu(m)f(m)^2R(m)-C\sum_{p<q} F_{pq}J_{pq}\right|
 \le2\sum_{n\in{\cal N}}6^{\omega(n)}|E_n|,
 \quad {\cal N}=\{[p,q,d,d']:F_{pq}\ne0,\ d,d'\in{\cal D}_Z\}.
\]
Indeed expand both powers. Group terms of the same lcm. Replacing \(\sum_{n\mid m}\nu(m)\) by \(C/n\) gives exactly the independent-main-term identity proved in M2 §2 (including the lower window when \(pq>Z\)). The coefficient bound in §3 is at most \(16\binom{s}{2}3^{s-2}\le2\cdot6^s\), where \(s=\omega(n)\), by \(\binom{s}{2}\le2^s\). Take absolute values only after grouping. This finite statement makes no distribution assertion. The analytic paper pays the actual errors after controlling the small-prime cutoff separately.

## C2 — aggregate cost of removing an entire row

Take a finite collection of disjoint nonempty cells b of rows q, each of weight \(w_q>0\) and value \(0\le x_q\le A\). Use \(W_b,y_b,y_{b,-q},F_t\) and \({\cal J}\) from [C2 §1](C2-distinct-neighbors.md) for any \(t>0\). Then
\[
 0\le \sum_b W_b\psi_t(y_b)-{\cal J}\le A^2\sum_b\max_{q\in b} w_q,\qquad
 2t\sum_q w_qx_q-t^2\sum_q w_q\le\sum_bW_b\psi_t(y_b)\le\sum_q w_q\psi_t(x_q),
 \qquad\psi_t(v)=vF_t(v).
\]
The first chain follows from monotonicity and the 1-Lipschitz bound followed by \(\sum w_q^2/W_b\le\max w_q\), including singleton cells. The second follows from the tangent inequality and Jensen, proved in C2 §§2–3. These are deterministic statements. C2 §3 explains the additional inputs needed for primes and why moving to truly different nearby q is not a restatement of CB.

## M3 — a downward-closed family crossing the half-power level

Take real \(X>1,\ y\ge1\), prime \(X^{1/6}<q\le X^{3/10}\), \(R=(\sqrt X/q)^{1/2}\). Begin with all positive squarefree integers ≤R with no prime factor ≤y. Extend to \(R X^{.0095}\), requiring any extra integer to satisfy the same squarefree and roughness conditions and have a prime factor in \((X^{.04},X^{.072}]\). The resulting family is divisor closed and every prime occurring is below q. For d,d′ in the family, at least one new, put \(n=q[d,d']\). There is a prime p dividing n such that, with \(v=n/p\),
\[
 pv^2\le X^{.998},\qquad p^{12}v^7\le X^{3.993},\qquad p^{20}v^{19}\le X^{9.933}.
\]
Indeed a quotient from an added member to a divisor still above R is less than \(X^{.0095}\); the distinguished prime survives. It and every factor of the complementary quotient are below q, by \(R\le X^{1/6}\) and \(.0095<.04\). The added term supplies p. Since \(n\le X^{.519}\), the three claims follow from \(n^2/p,\ n^7p^5,\ n^{19}p\). This is the finite support portion of [M3 §§1–2](M3-expanded-square.md), with no exponential slack needed when e=1. The version with small e restores the exponential slack. No conclusion on shifted-prime averages is implicit in this finite lemma.
