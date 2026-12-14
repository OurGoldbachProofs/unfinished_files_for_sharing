# LD41 · One controlled least factor inside each marked expansion

Internal paper derivation for the same actual signed quotient as [LD40](adaptive.md), both fixed shifts separately. This is an improvement of an upper bound, not a positive lower bound for twins. Neither a finite Boolean replacement nor the putative sign distribution of a fourth-order difference is used.

## 1. Which occurrence is being repriced?

Use \(h=\pm2,\ X< n=pm\le2X,\ p\) prime, \(H=\mathfrak S_2 X/\log^2 X\), and
\[
 [f]_p=H^{-1}\sum_{X<pm\le2X}1_{\mathbb P}(pm+h) f(m),\quad
 F(m)=\sum_{d\mid m}\mu(d)(1-2\log_m d)_+^2,\qquad
 \sigma_p=\frac1{(p-1)(1-x)},\quad x=\log_Xp.
\]
Write \(i=\lfloor1000x\rfloor\), \(W=X/p\). On \(75\le i\le142\), take
\[
 V=\max(7,\lceil1000/i\rceil-1),\quad U=V/2,\quad c=(1-x)/V,\quad Y=W^{1/V}.
\]
In particular \(Y\le p,\ 7\le V\le13\). **We pay for the enlarged positive part on \(P^-(m)>Y\)** at this V, not only the portion \(P^-(m)>p\). Keep all earlier legitimate alternatives, which need not use the same V. For \(i\ge120\) the earlier LD39 alternative is not used at all. In particular (with any of the three corresponding sets of inputs)
\[
 \sum_{.013\le x\le 1/7}
 \left([1_{P^-(m)>p} F_+(m)]_p-C_i\sigma_p\right)_+=o(1)
 \tag{1}
\]
for \(10^6 C_i\) in [child41.py](child41.py) --prices. There is no uniform assertion for one prescribed p.

On \(P^-(m)>Y\) we pay \(F_-=(-F)_+\) exactly as in LD40 §1. Extension to \(x\le1/7\) costs nothing in that argument: the least free prime in every charged product has exponent in \([(.857)/13,.2+o(1)]\). In the signed \(F\) price, \(m=dk\) and \(d\) is squarefree, \(P^-(d)>Y\), \(d\le\sqrt W\), with \(d=1\) included. In LD40 (5)–(6) keep the terms with at least two factors in d completely unchanged; the last six new i-rows use the same formulas with \(V=7\). Here \(x+c<4/15,\ 2c<4/15,\ (1/2)V\ge 3.5\); the original atom and the 1.836 bound apply as before. At \(i\ge137\) all branches of the original fallback level use ordinary BV, with lower ratios clipped as in LD40. The new estimates below replace only the terms \(d=1\) and \(d=q\) prime, and **do not provide a second credit on the same rows**.

## 2. A reciprocal-coordinate rule

Here is a general one-step inequality. On a fixed box with labels p and the primes of d, normalize a survival count \(P^-(k)>Y\) in units \(\sigma_p V/\phi(d)\). A statement about normalized boxes uses the summation convention of LD39: actual sums and model sums, against arbitrary \(0\le b_p\le1\), up to \(o(1)\) in fixed meshes with arbitrarily small limiting tolerances. It is not a pointwise bound on one individual d. Suppose for some \(t\ge1\) the coarser requirement \(P^-(k)>Y^{1/t}\) has normalized lower and upper bounds \(t l(t), t u(t)\). If the analogous bounds for a further label r at
\[
 v=\frac{\log Y}{\log r}\in[1,t],\qquad r\mid k,\quad P^-(k/r)>r
\]
are \(v l_1(v)/(r-1),v u_1(v)/(r-1)\), use
\[
 t l(t)-\int_1^t u_1(v)\,dv
 \quad\text{as a lower bound, or}\quad
 t u(t)-\int_1^t l_1(v)\,dv
 \quad\text{as an upper bound}.
 \tag{2}
\]
Only the data actually used in the chosen direction are required. Indeed the difference between the coarser and target survival counts has the **unique** least prime r of k in \((Y^{1/t},Y]\). Ties \(r^2\mid n\) are negligible for \(t\le3\), by the integer count \(O(X/Y^{1/3}+X^{1/2})\) and bounded multiplicity on the fixed ranges. The progression factor of each r is \(1/(r-1)\), and Mertens gives \(dv/v\), cancelling v. In particular there is **no** extra factor of the form \(1/(1-\log_W r)\). The indicator in the child uses a cutoff r, not Y. This proof applies as well to distinct t choices on every fixed original exponent box. That is sufficient to take the outer positive-excess selector in p.

## 3. The two replacements

Use \(\mathcal U,\mathcal L,\mathcal C\) and the packing lemma of LD40 §§2–3, including \(e^{-\gamma}\) in the sieve prices. Only use \(1\le t\le3\). In all these calls the expansion is of the original prime \(pdk+h\), with r only a forced factor of k. The compact cells and the actual coefficient \(b_p\) meet the same hypotheses as LD40.

* At the **unit d** the sign is positive. Take \(u(t)=\mathcal U(s_0t)\) at \(s_0=V(.6-\xi)/(1-\xi),\ \xi=(i+1)/1000\). This is the original square-cap price, now through a smaller cutoff. In a v cell with lower endpoint \(v_0\) put \(\bar r=(1000-i)/(1000Vv_0)\), \(b=\xi+\bar r\). When \(1/5<b<4/15\), group the two forced labels p and r in the middle at **declared** load b. This gives
\[
 l_1(v)=\mathcal L\left(\min(1-b,2-5b)/(2\bar r)\right).
\]
The residual level is \(>1/3\), also \(>2\bar r\), so LD40 (3) with empty left group covers the whole medium interval. Bounds use declared upper endpoints, not choices depending on the actual medium input after payment. Use the right-hand upper bound from (2); stop at or before the first unused v cell. Only the corresponding whole upper estimate replaces the original atom.
* At a **single prime \(d=q\)** the sign is negative. Use the lower bound in (2). At every t apply LD40 §2's cover anew with labels p,q and cutoff \(c/t\). Thus \(l(t)\) can be any certified \(\mathcal L\) price (0 if the ratio is \(\le2\)). On a v cell use labels p,q,r with the new label's declared exponent and sieve cutoff both majorized by \(\bar r\); take \(u_1(v)=\mathcal C(s_1)\) from the resulting upper placement, with \(s_1\) the residual level divided by the upper cutoff. If no level is available we still have \(1.836\). To justify that last plateau uniformly after adding r, only use this jump when \(V\ge8\) or when \(V=7\) and **the entire q cell has \(\log_Y q\le3\)**. The actual cofactor \(k/r\) then has Buchstab argument
\[
 \frac{\log(X/(pqr))}{\log r}=v(V-\log_Y q)-1\ \ge\ 3.
\]
Apply the ordinary upper product transfer to the new r as the genuine small prime input. Its exponent is bounded below by \(.857/(13\cdot3)\), above by \(1/7\), and the selector remains on p on the other side. With \(k/r\) expanded into its finitely many prime shapes, PNT in the largest remaining factor gives in the displayed child units \(K\omega(v(V-\log_Y q)-1)\le K\cdot.566<1.836\), \(K=3.24331\), as in [L5 §§2–3](../../round96/literature/directional.md). In particular we do **not** use the same .566 bound down to argument 2.5. The unchanged singleton option at \(t=1\) always remains available.

All cutoffs in these applications are bounded away from zero in X-exponents. First fix the displayed finite mesh including choice of t, then refine the p and all marked-prime boxes, using arbitrarily small slacks at their faces. For the child, r denominators are taken from its **actual** cutoff before passing to the reciprocal integral; only inequalities on the level ratio use a cell endpoint. The width of the enlarged boundary neighborhoods and all presieve reserves then go to zero in the original order, as in LD40 §§1–2. Finite variations of prime labels have bounded multiplicity since their exponents are bounded below. The real transition on discarded strips uses the same two-root integer upper sieve (the remaining variable has exponent at least \(.857/2-1/7>.28\)); a fixed power below all relevant cutoffs suffices. This verifies (2) in both applications. The replacement is before subtracting the original v-option in LD40 (6), not a further rebate for an independently selected d.

## 4. Exact endpoints and finite reproduction

Use [child41.py](child41.py), [Child41.cs](Child41.cs) and the raw [ledger](child41.txt). Run python -B child41.py or add --replay to regenerate the new rows using the system .NET C# compiler (x64, checked). The earlier multi-prime grids are read from the pinned LD40 and LD39 files. The last triple in each output line uses the new prices in (1). No new optimization of the outer four multipliers or extra forced-pair returns is included.

* The unit d uses \(B=2000\), \(v_0=j/B\), \(j=B,\ldots,3B-1\). A chosen endpoint \(t=h/B\) costs \(h\,u(t)/B-\sum_{j=B}^{h-1} l_1(j/B)/B\). Both sieve arguments are rounded **down** on LD40's S grid, clipping to 12, then the upper function uses its upper table and the lower function its lower table. Here only arguments \(>2\) are used. Subtracting the best numerator from the unchanged \(B\,\overline{\mathcal U}(s_0)\) before multiplying by \(V/B\) is exact replacement of the stored atom.
* Singleton d uses \(B=320\) with the same reciprocal endpoints. Use the old q grid of 3200 cells per Y-unit, the same M,C and subset algorithms as LD40 §4. The new integer cutoff is \(\lceil CB/j\rceil\), also the entire added load in the child. All arguments are again rounded down using this cutoff. The parent uses the lower table. The child calls the lower table of \(2-\mathcal C\), so \(2A\) minus this is an upper numerator for \(\mathcal C\) in \(A=10^{12}\) units. With parity argument 1 on every jump, the C# candidate is
\[
 \left\lfloor
   \big(h\,\underline{\mathcal L}_{h}-\sum_{j=B}^{h-1}\overline{\mathcal C}_{j}\big)/B
 \right\rfloor
\]
in these units. The maximum includes the previous nonnegative baseline, so division takes a floor even under truncation toward zero. Clipping a new lower bound to \(A\) keeps it valid. Compare its value against the **upper** numerator of the fallback, as in the previous (6). No increase in payment is used on the other d dimensions. For the last six rows they are computed directly by the copied LD40 algorithm at \(j=2,3\), without any new jump.
* Here \(M\le41{,}600{,}000,\ C\le 2{,}960{,}000\). Every size in the coverage test is at most \(M\); the auxiliary products \(SC,\,SMD_{\rm residual}\) and \(CB\) are promoted to 64-bit. Every jump sum is bounded in absolute value by \(12BA\); other accumulation and denominator bounds are as in LD40 §4. The numerator after each grid aggregation is held in decimal integers, not signed 64 bits. The pilot for a **linear** quotient in ratio41.py concerns a different response and is not imported; it did not pay the negative four-prime layer and is not a valid substitute.

There are 902,444 new cells and 196,491 strict jump improvements before the outer comparison. In units \(10^{-10}\) the resulting upper bounds on \(\limsup(U_{1/V_0}+E_X+Q_X)\), with **both** [B32](../../community/batch32/descent.md) pair-only additions and the four choices \(0,.54,.55,.56\), are as follows. U is the true \(H^{-1}\)-normalized sum of F(n) over squarefree n with two or three prime factors, \(1/V_0<\log_XP^-(n)\le1/7,\ n+h\) prime. As in LD40, M does not require the separate Li input; I and II require the corresponding preprint branches.

| \(V_0\) | M | I | II |
|---:|---:|---:|---:|
|75|19228190668|19213850644|19171605712|
|60|18705912325|18691910045|18650077656|
|55|18471559176|18457830517|18416415955|
|50|18185468626|18172152314|18131502362|
|45|17840341478|17827629614|17788234719|
|40|17406416625|17394598609|17357118861|

For \(V_0=75\) the M allowance was 1.9309462683 under LD40 with those same four choices, now 1.9228190668. Other λ envelopes must be recomputed at these prices. In particular, an externally chosen λ-floor cannot be asserted for the new minimizers merely because it held for the old ones.
