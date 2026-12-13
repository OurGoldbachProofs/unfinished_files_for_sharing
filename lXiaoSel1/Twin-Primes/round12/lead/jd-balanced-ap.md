# R12 · Balanced character transport for genuinely joint residue classes

**Paper deduction using the pinned lower lemmas, not a new Lean statement.** Read with [fixed-gap-dickman](../repository/fixed-gap-dickman.md) and [the source ledger](../repository/jd-source.md). Pin: openai/math@0a7d702ba75db81ba09de7600adeefcd637588c1. The end theorem OAI.JointDickmanPaper.joint_law (lean/OAI/NumberTheory/JointDickman/PaperMain.lean:13–18) concerns consecutive integers. The argument here needs its internal arithmetic inputs, not just the end theorem. Neither those inputs nor this extension have been independently kernel-replayed here.

## 1. Statement

Retain the vector \(b_X\) counting prime factors with multiplicity in
\((X^{j/J},X^{(j+1)/J}]\), \(1\le j<J\), and its one-axis limit law \(\nu_J\). Let \(h,d,J\) be fixed positive integers with \(J\ge2\); let \(r\bmod d\) be **any** residue class, even if it or \(r+h\) is not a unit. Suppose \(|f_X|\le1\), and for every fixed positive \(a\) coprime to \(d\), eventually in X we have \(f_X(am)=f_X(m)\) for all \(1\le am<X\). For each fixed event E of the vector,
\[
  \sum_{\substack{1\le n<X\\ n\equiv r\bmod d}}
      \overline{f_X(n)}\left(1_{b_X(n+h)\in E}-\nu_J(E)\right)=o(X).
  \tag{A}
\]
This is stronger in the AP coordinate than the two separate gcd tests. The rate and second-axis resolution are not strengthened.

## 2. Why two identical characters, not one arbitrary modulation

In the finite Fourier expansion of E write \(z_X-\mu\) for the bare centered bin character. Let D be a fixed multiple of d, and let \(u_1,u_2\) be bounded by 1, periodic modulo D, satisfying
\(u_i(ak)=\chi(a)u_i(k)\) for \((a,D)=1\), **with the same** unit character \(\chi\) (not necessarily primitive). Use
\[
 F_X=u_1 f_X,\qquad G_X=u_2(z_X-\mu)
\]
in the argument of fixed-gap-dickman, §§2–5. For all sufficiently large B the auxiliary pool avoids the primes of Dh. For fixed B the pool is finite and all multipliers are eventually below the first prime cutoff; hence \(G_X(ak)=\chi(a)G_X(k)\), and the analogous identity holds for \(F_X\) in its range. The lower-profile estimate applies to the bounded array \(\overline F_X(n)G_X(n+h)\) with no multiplicative hypothesis. Active volume and the diagonal cap are unchanged.

In the inner sum of (4) there is now a factor \(\overline{\chi(a)}\), from extracting \(\overline{F_X(m)}\) at \(n=am\). For the off-diagonal a,b, put \(v=b(am+h)/c,\ v+hj=a(bm+h)/c,\ j=(a-b)/c\). The first factor is
\[
 \overline{\chi(a)}\,G_X(am+h)
 =\overline{\chi(a)}\,\chi(c)\,\overline{\chi(b)}\,G_X(v).
\]
The corresponding b factor before conjugating is
\(\overline{\chi(b)}\chi(c)\overline{\chi(a)}G_X(v+hj)\).
The two prefactors agree and have modulus one. Thus the graph is exactly unchanged after conjugating the second factor. This would not follow if only one endpoint had the character.

In branch \(v=h x+s_j'\), where \(s_j'\) denotes the fixed translation for a class modulo h, the transported input is \(G_{hM}(hx+s_j')\); the proof in §5 requires the short mean for this input. Split by classes modulo \(\operatorname{lcm}(hq,D)\) instead of \(\operatorname{lcm}(hq,d)\). The periodic factor \(u_2\) is constant on each class; only finitely many occur. The upstream lemma OAI.JointDickman.all_residues_coarse_shifted_short_proved (Counting/CoarseShiftedShortDischarge.lean:11–24) allows this fixed modulus and any prescribed shift bound as a function of B. The remaining steps use the sup norm and this short mean, ending in OAI.JointDickman.arithmetic_block_energy_approximation (Counting/BlockEnergyApproximation.lean:11–21) with its arbitrary 2-bounded test. In particular no mean value of an uncentered twisted bin is postulated. This proves the centered correlation with periodic multiplier \(\overline{u_1(n)}u_2(n+h)\) is \(o(X)\) by the same contradiction.

## 3. Resolving nonunits without a tail

Work modulo \(p^k\Vert d\), \(v=v_p(h)\). If \(p^k\mid r\), impose just \(p^k\mid n\) by the first weight. Otherwise if \(p^k\mid r+h\), impose just \(p^k\mid n+h\) by the second. These weights are invariant under p-units. In all other cases let \(\alpha=v_p(r)<k,\ \beta=v_p(r+h)<k\) for any fixed positive representative r. Restrict the respective axes to these exact valuations. Write \(a_n=n/p^\alpha,\ b_n=(n+h)/p^\beta\) and
\[
 t=k+v-\alpha-\beta,\qquad R(n)=b_n/a_n\bmod p^t.
\]
Since \(\min(\alpha,\beta)\le v\) and \(\max(\alpha,\beta)<k\), t is positive. On the restricted axes the exact rational identity
\[
 \frac{b_n}{a_n}-\frac{b_r}{a_r}
 =\frac{h(r-n)}{p^{\alpha+\beta}a_n a_r}
\]
shows that equality of the two ratios modulo \(p^t\) is **equivalent** to \(n\equiv r\bmod p^k\). Expand its indicator as
\[
 \frac1{\varphi(p^t)}\sum_{\chi_p\bmod p^t}
   \overline{\chi_p(R(r))}\;\overline{\chi_p(a_n)}\chi_p(b_n).
\]
Restricting the valuation first gives bounded periodic weights even on original nonunit arguments. Their periods divide \(p^{k+v}\) since \(\alpha+t,\beta+t\le k+v\), and both have the same covariance. Multiplying the finite expansions over \(p\mid d\) proves (A) by §2 with e.g. \(D=dh\). No prime dividing h causes a singular quotient.

Checks: at \(h=2,d=5\), the unit-unit cases \(n=1,2,4\bmod5\) give ratios 3,2,4 respectively, separating the three cases that two gcd tests merge. At \(h=2,d=8\), for odd n the ratio needs \(t=4\), not 3. For \(n\equiv2\bmod8\) the valuations are 1 and 2; \(t=1\), and both valuations alone already fix the class.

## 4. Real gap-two consequence and boundary

Taking the first label to be the phase of its row indexed by the unique prime \(Q\in(X^{.55},X^{.70}]\) dividing n, and zero when there is no such prime, gives
\[
 \sum_{Q\ \mathrm{prime},\,X^{.55}<Q\le X^{.70}}
 \left|\sum_{\substack{u\ge1,\ Qu<X\\ Qu\equiv r\bmod d}}
    \left(1_{b_X(Qu+2)\in E}-\nu_J(E)\right)\right|=o(X).
\]
The phase is arbitrary for each Q, since any fixed multiplier eventually avoids the entire band. The tested mass is \(X\log(.70/.55)/d+o(X)\) by Mertens, with the one-per-row boundary cost \(O(X^{.70})\). For \(J=2\), E the zero bin, the density is \(1-\log 2\); e.g. \(d=30,r=11\) tests the progression \(30j+11,30j+13\). Taking \(f_X\) instead to be a first-bin indicator and using the one-axis AP consequence from fixed-gap-dickman gives independence of the two fixed-bin events on each fixed AP.

This is not a prime-pair estimate: no rate relative to \(X/\log^2X\), no moving d or J, and no first-axis indicator that u is prime. The proof is conditional on the source inputs being mathematically valid, not on a new unproved prime correlation.
