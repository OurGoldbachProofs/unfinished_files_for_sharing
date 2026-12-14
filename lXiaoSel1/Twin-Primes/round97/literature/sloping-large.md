# R97-L10 · A sloped recursion past the square root; halve the linear charge

**Claim.** Use the real sample of [L9](sloping-square.md) for each fixed \(h=\pm2\) separately:
\(X<n\le2X,\ L=\log X,\ H=\mathfrak S_2 X/L^2,\ [g]=H^{-1}\sum1_{\mathbb P}(n+h)g(n),\ B_X=[1_{\mathbb P}]\), and \(F(n)=\sum_{d\mid n}\mu(d)(1-2\log_n d)_+^2\).
With the different coefficients below,
\[
 B_X-\widetilde D_k+\widetilde T_k=4+o_X(1),\qquad
 \limsup_X|\widetilde D_k-2k|+\limsup_X|\widetilde T_k-2k|\ll\sqrt k .  \tag{1}
\]
The first assertion is for each integer \(k\ge4\) fixed; then send \(k\to\infty\). Here
\(\widetilde D_k=[1_{\Omega(n)\le k+1}\widetilde N_k]\ge0,\
\widetilde T_k=[1_{\Omega(n)\ge k+2}(F-\widetilde M_k)]\).
The additional input beyond L9 is [Maynard I, v2 Theorem 1.1 (1.3)–(1.5), p.3](https://arxiv.org/pdf/2006.06572v2#page=3), on both the centered recursions and the uncentered squares. This changes **both** charges, not their difference. It does not give a positive twin-prime lower bound.

## 1. Two slacks, with an extra collar for the recursion

Let \(v_d=\log_X d,\ 1000\log L/L\le\delta=\delta_X\to0,\ D=X^{1/2-\delta}\).
For prime q put \(y=v_q,\ r=1/2-y\). Call q selected if
\[
                   e^{-2k}\le r\le 1/50.
\]
This lower endpoint stays **fixed in the X limit**. Use [L9 §1](sloping-square.md) with one change: for selected q replace \(\sigma_0=(1-1/k)/2\) in (3) there by \(\sigma_1=1-1/k\), so \(Z=X^{\sigma_1r}\). These squares still use only primes \(<q\). As there write \(\widetilde U_q(n)=\sum_{e\mid n}u_q(e)\),
\[
 \xi(1)=1,\qquad \xi(qe)=-u_q(e)\quad(q\le\sqrt X\text{ greatest prime of }qe,\ q\nmid e),
\]
with all unassigned coefficients zero; \(\widetilde A_k=\sum_{d\mid n}\xi(d)\),
\(\widetilde N_k=\sum_{q\mid n,\ P^-(n)<q\le\sqrt X}\widetilde U_q(n)\) over primes q. The sign identity
\(\widetilde A_k=1_{\mathbb P}(n)-\widetilde N_k(n)\)
holds except for the same negligible balanced semiprimes of L9. In particular the positive charge has not been inferred from a signed upper bound.

The enlarged divisor domain \(\mathcal B\) consists of odd \(d>1,\ \Omega(d)\le k\) satisfying:
* for d with no selected factor, \(h_d=1/2-v_d\ge\delta\);
* otherwise \(d=qe\) with selected q and
\[
 h_d=\tfrac12(\lambda r-v_e)\ge\delta,\qquad \lambda=2-1/k.             \tag{2}
\]
Such a q is unique since \(v_e<.04\). In this domain d has exponent at most \(.52\). The ordinary domain \(d\le D\) is contained in the enlargement under the same size and parity restrictions: if selected, \(v_e\le r-\delta\) and \((\lambda-1)r\ge\delta\) eventually. The new support of \(\xi(qe)\) for selected q has \(v_e\le 2\sigma_1 r=\lambda r-r/k\), leaving a fixed collar of width \(r/k\). If the greatest prime is not selected, \(\xi\) is supported below \(\sqrt X\); moreover a smaller selected factor would force the product above \(\sqrt X\). The enlarged domain with 1 adjoined is downward closed. Slacks never decrease when passing to nontrivial divisors: after dropping a selected q one has ordinary slack at least .46.

Use the exact [R97g (4)](../lead/recursive.md) kernels \(C_d(m)=\sum_{j\mid m}c_{d,j}\) on this enlarged domain, with **their** square radius \(Z_d=X^{h_d/4}\), not Z in the target square. Put \(f_w(d)=(1-2\log_w d)_+^2\), including its zero extension beyond the root. For \(X\le w\le2X\), form
\[
 a_d(w)=\mu(d) f_w(d)-\xi(d)-
               \sum_{\substack{b\mid d\\1<b<d}}a_b(w)c_{b,d/b},
 \qquad \widetilde M_k(n)=\sum_{d\mid n,\ d\in\mathcal B}a_d(n) C_d(n/d).
                                                                    \tag{3}
\]
Repeated-factor coefficients still vanish. Uniformly \(|a_d|\ll_k1,\ |a'_d|\ll_k1/X\) by finite induction; the positive-part square is continuously differentiable. For every \(p>P_k\) dividing d, with \(P_k\) the \((k+1)\)-th odd prime,
\[
                   |a_d|\ll_k\min(1,v_p/h_d).                        \tag{4}
\]
Indeed the divisor-pair identity of [L9 §2](sloping-square.md) for \(\xi\) is unchanged: in (2) one has \(h_d\le r\) and when the paired prime is q it has exponent at least .48. For divisors without a selected prime use L9 as stated. The f difference is uniformly \(O(v_p)\), including across the root. Collapse the divisor recurrence as in [L7 (3)](sloping.md); the opposite branch in [R97g (8)](../lead/recursive.md) and monotone slack then prove (4).

## 2. Actual arithmetic transfer

All expansion factors j in (3) have \(j\le P_k X^{h_d/2}\) and are odd. On ordinary d use R97g §3 without alteration, restricting to d without selected factors. On selected \(d=qe\), take the two Maynard modulus factors
\[
                         q_1=ej,\qquad q_2=q .
\]
If \(w=v_{q_1}\), then \(w\le\lambda r-\tfrac32 h_d+O_k(1/L)\le\lambda r+o(1)\).
The same bound covers the uncentered target-square moduli \(qe\) and their conditioned variants \(q[e,\ell]_{\rm lcm}\) from L9 (7), now for \(\ell\le X^\epsilon\) with \(0<\epsilon<e^{-2k}/(4k)\), by the fixed collar. In all these uses the three upper exponent budgets are
\[
 w+2y\le1-e^{-2k}/k+o(1),\quad
 12w+7y\le 3.5+17/50+o(1),\quad
 20w+19y\le 9.5+21/50+o(1).
\]
Thus on dyadic blocks meeting the ranges the three requirements of Maynard I have a fixed positive margin at fixed k, e.g. use his \(\varepsilon=e^{-2k}/(500k)\). Each factor is coprime to h. The constant implicit in the estimate need **not** be uniform in k.

Maynard I gives the absolute discrepancy sum for \(\pi(s;q_1q_2,h)\) against \(\pi(s)/\phi(q_1q_2)\), at each common endpoint \(s\asymp X\), \(\ll_{A,k} XL^{-A}\) for arbitrary A, after absorbing the dyadic count. It does **not** assert a separately maximized endpoint in each row. We do not require one. At a fixed s write E for the nonnegative discrepancy. The number of preimages of a modulus \(l\) in the recursion is \(O_k(\tau(l)^3)\) by R97g §3, and in the conditioned square estimate \(O_k(\tau(l)^4)\) suffices. Since the large prime q is unique, the sum over distinct l is no larger than the given absolute pair sum. By \(E\ll X\tau(l)/l\) and \(\sum_{l\le X}\tau(l)^9/l\ll L^{512}\), Cauchy gives
\(\sum_l\tau(l)^4 E=o(H)\) on these sets, uniformly in s; for instance take \(A=600\). To insert \(a_d(n)\) or its absolute value, first use partial summation at the two common endpoints \(X+h,2X+h\), then apply the same bound **inside** the absolute integral with density \(O_k(1/X)\) furnished by (3). This works for either fixed h and every choice of an outer bounded coefficient per d.

Consequently the signed true means satisfy \(\sum_{d\in\mathcal B}|[1_{d\mid n}a_d(n)C_d(n/d)]|=o(1)\), because each model residue pair cancels as in R97g §3. The sum with absolute values **inside** is
\[
       \ll_k\sum_{d\in\mathcal B}\frac{\sup_w |a_d(w)|}{\phi(d) h_d}
                    +o(1) \ll_k (1+\log(1/\delta))^k.
\]
For the second inequality only the selected part is new. On a slice \(t\le h_d\le2t\), \(t\ge\delta/2\), fixing e in (2) confines the prime q to an interval of \(v_q\)-length at most \(2t/\lambda\); its reciprocal sum costs \(O(t)\) since \(v_q\ge.48\). Apply (4) with power \(1/k\) to each of the remaining at most \(k-1\) factors above \(P_k\), and bound the reciprocal sums as in R97g (10). Sum the dyadic slices.

## 3. Low-order rows and the new thin band

On \(\Omega(n)\le k+1\), expanding \(\widetilde M_k\) gives proper divisors \(b=dj\) only. In fact \(b\le\sqrt X\) for the ordinary parents, while for the selected parents \(v_b\le .52+o(1)\) as above. Each such b has order at most k counting multiplicity. The coefficient of every b in \(\mathcal B\) collapses exactly to \(\xi(b)\) in \(F-\widetilde M_k\), by (3); the unit term is 1. A missing proper divisor of a relevant order can only lie on one of these two edges:
\[
 \begin{array}{ll}
 \text{ordinary:}&D<b\le\sqrt{2X},\\
 \text{selected:}& b=qE,\quad q\text{ selected},\qquad
                   \lambda r-2\delta<v_E\le\lambda r .
 \end{array}                                                        \tag{5}
\]
Indeed F on a selected divisor satisfies \(v_E\le r+O(1/L)\) and the new square has the fixed collar above. An ordinary parent's j is at most \(P_k X^{1/4}\), so cannot create a selected prime. On a selected parent's expansion (2) gives \(v_{ej}\le\lambda r-3h_d/2+O_k(1/L)\le\lambda r\). All these statements hold eventually for fixed k. On the ordinary edge the low-order estimates of L9 and R97g apply verbatim to the modified coefficients: they use only the uniform bound and the small-prime estimate \(|F-\widetilde M_k|\ll_k\min(1,v_p/\delta)\) for any \(p>P_k\) dividing n. This follows from (4) if \(p\mid d\) and from R97g (8) with the current radii if \(p\nmid d\); pair directly for F.

Here is the corresponding estimate for the second edge. The marked q has \(v_q\ge .48\) and \(n/b\ge X^{.47}\) eventually, so choose a prime s of the latter of exponent at least \(.47/(k+1)\). Discard repetitions of either large prime by elementary integer counting. Fix **all** other primes with multiplicity, and their assignment to E or to the remaining factors of \(n/b\), of combined product R. Then (5) confines q to a \(v_q\) interval of length \(2\delta/\lambda\), hence reciprocal price \(O(\delta)\). With q and R fixed the two-root upper sieve for \(s,qRs+h\) costs \(O_k(1/(qR))\) in H units, as in [R97g §4](../lead/recursive.md). Thus the weight \(|F-\widetilde M_k|\) on each edge has total price
\(O_k(\delta (1+\log(1/\delta))^{k-1})=o(1)\)
by distributing its small-prime bound over the at most \(k-1\) primes in R as in R97g. For \(\widetilde N_k\) first hold the least-prime exponent above a fixed \(\epsilon>0\), using the same unweighted count on both edges; then remove this cut by [L9 (5)](sloping-square.md), which applies unchanged since \(\sigma\ge3/8\). The unit price of balanced semiprimes with both factors above \(\sqrt X\) is already \(o(1)\). Hence \(F-\widetilde M_k=\widetilde A_k\) on low orders up to \(o(1)\) **in absolute price**. Combining with §2 and \([F]=4+o(1)\) proves the identity in (1).

## 4. New asymptotic and what it does not measure

The main region \(e^{-k}\le r\le1/4\) splits into \([e^{-k},1/50]\) and \((1/50,1/4]\). On the first use the Maynard estimate of §2 instead of BV for both (6) and (7) of L9. On the second use ordinary BV. The full price of these squares tends to
\[
 \frac1{\sigma_1}\int_{e^{-k}}^{1/50}\frac{dr}{r(1/2-r)}
  +\frac1{\sigma_0}\int_{1/50}^{1/4}\frac{dr}{r(1/2-r)}
                   = 2k+O(1).
\]
The least-prime subtraction and \(y<1/4\) cost \(O(1)\). The proof of [L9 (8)–(9)](sloping-square.md) works piecewise with \(A=\sigma r,\ 3/8\le\sigma\le1\) and the same absolute constants, since it uses only \(A^{-z}\ll r^{-z}\), the tent integral, and \(s=1/2+r\). This keeps the high orders on the main window and low orders on the complementary small-r interval each within \(O(\sqrt k)\), even though the latter crosses \(r=e^{-2k}\). Compact limits are still taken at fixed k. Use \(B_X=O(1)\) in the identity (1) to finish.

The slope \(2r\) here is the limit **for this use** of Maynard I (1.3) with the intact large prime q in the second factor. A square with full upper support \(2\sigma r\) there requires \(\sigma<1\) before taking limits. Neither the tower’s change of leading coefficient from 4 to 2 nor the Selberg minimum at a fixed allowed radius is an impossibility theorem for other transfers. In particular the question still concerns the bounded difference of the two true growing prices in (1), not either alone.

[sloping_large97.py](sloping_large97.py) checks the two capacities, sloped edge, and finite divisor recursions. See also L9's conditioned Gram and tent replay.
