# R65 · Balanced multipliers on almost every prescribed large row

**Scope.** This is a deduction **conditional on the project estimate IR** in [colored-registers §1](../repository/colored-registers.md), hence contingent on the proof-level changes there. It does not follow by plugging adjacent prime bands into the [printed Hughes v1 Theorem 36](https://arxiv.org/html/2612.15815v1#S10). A separate, spaced version below uses only the printed result. No external certification is asserted. The point is simultaneous control of the shapes of the individual factors, not a claim for the factor count one or zero.

## 1. A box and congruence theorem

Let \(Y\to\infty,\ L=\log Y,\ 0<\alpha<1/3,\ U=\exp(L^\alpha),\ A,\tau\ge1\) fixed. Take the two shifts \(h=\pm2\). There are fixed \(K\ge2,\ \eta>0\) such that the following holds. Take **any fixed** \(k\ge K\) and \(C>1\); \(V_1,\ldots,V_k\) are intervals of reals in \((U,U^C]\). Require that some K of the intervals be contained in a common
\[
                (U^a,U^{a(1+\eta/2)}],\qquad 1\le a\le C .
\]
For this version one may fix the possible values of a to any finite list; §3 explains how to remove that qualification. In particular if \(C\le 1+\eta/2\), there is no extra restriction.

For all but \(O(YL^{-A})\) **odd integers** \(Y<q\le2Y\), the following estimate holds simultaneously for both signs, all such boxes, all \(1\le D\le U^{Ck}\), intervals \(I\subset(D,2D]\), all \(m\le L^\tau\), every partition into j nonempty blocks \(S_1,\ldots,S_j\) of the k positions, and all unit residues \(r_i\bmod m\). Put
\[
 \begin{split}
 \mathfrak S(q)&=2\prod_{\ell>2,\ \ell\ {\rm prime}}
              (1-(\ell-1)^{-2})\prod_{\ell\mid q,\ \ell>2}\frac{\ell-1}{\ell-2},\\
 J(q,m)&=\prod_{\ell^e\Vert m}\ell^{e-1}
                  (\ell-1-1_{\ell\nmid 2q}).
 \end{split}
\]
For \(r=\prod_i r_i\) assume \((qr+h,m)=1\); otherwise the count is zero. Count **ordered** prime tuples \(p_i\in V_i\), \(d=\prod_i p_i\in I\), for which \(qd+h\) is prime and \(\prod_{l\in S_i}p_l\equiv r_i\bmod m\) for every i. The count is
\[
 \boxed{\quad
 \frac{\mathfrak S(q)}{\varphi(m)^{j-1}J(q,m)}
 \int_{\substack{v_i\in V_i\\\prod_i v_i\in I}}
          \frac{\prod_i(dv_i/\log v_i)}{\log(q\prod_i v_i+h)}
       +O\!\left(D L^{-A-1}/\log U\right).
 \quad}                                                        \tag{1}
\]
One may require the \(p_i\) to be distinct. The error is **absolute**, not relative on arbitrarily small boxes. Constants may depend on all fixed parameters. The same exceptional set covers prime q; its proportion among primes is \(O(L^{1-A})\). Taking j equal to k imposes a separate class on every factor, while j equal to 1 only constrains d.

The hard input here and in §3 uses the following transparent scaling convention. At \(x\asymp YD\), one can run the estimate with base \(U^a\) instead of \(\exp((\log x)^\alpha)\). The exponent relative to \((\log x)^\alpha\) lies in \([1/2,2C]\); this just changes constant multiples of the log heights in the proof of IR, not any power inequality. In particular it never asks for an estimate passing from one fixed height to a nearby one by discarding an unchecked boundary layer.

**Printed-only option.** Replace the K-interval condition by requiring K positions inside K distinct bands \((U^{16^i},U^{2\cdot16^i}]\), \(i\ge0\). Then (1) holds for \(0<\alpha<1/2\) with K from the printed theorem, without IR. Indeed choose \(\vartheta>\alpha\) below \(1/2\), fix \(0<\kappa<\min(\alpha,\vartheta,(1-2\vartheta)/3)\), and go back enough factors 16 from \(\log U\) to put the starting height in \(((\log x)^\kappa/16,(\log x)^\kappa]\). This is legal by §2 and Theorem 36 of that version. The required K bands are present for large Y. No claim of balanced inputs is made for this alternative.

## 2. Signed comparison and simultaneous selection

First restrict the k slots to fixed ambient subintervals of the exponent range that identify the K selected positions in §1. On these slots let \(a_i(p)\) be arbitrary 1-bounded weights. Let \(D_0\) be a dyadic height up to \(4U^{Ck}\), and \(I_0\subset(D_0,2D_0]\) a fixed interval. Put \(W=\Lambda_w\) with \(w=L^{B}\), B sufficiently large in terms of the savings below. For IR, which can be taken at any sufficiently large fixed cutoff exponent as in [R58b §2](../../round58/repository/opposite-counts.md), one can instead use \(w=(\log x)^B\) on each output dyad separately.

Here and below we may work on each output dyad \(x<qd+h\le2x\), \(x\asymp Y D_0\), with at most four dyads required, so that W has a fixed cutoff. For each q let \(R_q\) be the tuple sum with these supports, the condition \(d\in I_0\), weights \(\prod a_i(p_i)\), and summand \((\Lambda-W)(qd+h)\). For any \(P\ge10\) choose the IR saving
\[
             A_{\rm in}=5P+100
\]
before fixing K. Then
\[
                 \sum_{q\ {\rm good}}|R_q|\ll YD_0L^{-P},             \tag{2}
\]
where good means odd, in the indicated dyad, and \(\tau_2(q)\le L^{P}\), with \(\tau_2\) the divisor count. The number removed is \(O(YL^{1-P})\) by the first divisor moment.

Indeed take the sign on q. To separate \(d\in I_0\), use half-integer Perron at its two endpoints at height \(Y^4\) with real part \(1/L\). For endpoints below 1 use the integer cutoff at \(1/2\). The total integral cost is \(O(L)\); as \(d\le U^{Ck}=Y^{o(1)}\), the pointwise error \(Y^{-4+o(1)}\) is negligible even summing trivially. The factors \(p_i^{-z}\) join the corresponding slot weights. For a residual integer \(n=q\prod_{i\ {\rm not\ selected}}p_i\) the cofactor coefficient is the sum over all its permitted decompositions, taking the phase on q and the appropriate weights. Its modulus is at most
\[
         (k-K)!\tau_2(n)\le (k-K)!\,2^{k-K}L^{P}
\]
whenever it is nonzero. This argument does not require a unique recovery of a composite q.

In the IR option color primes of the common subband independently with the K position labels. Add disjoint reservoirs from its unused upper half as in [colored-registers §2](../repository/colored-registers.md), with coefficient zero, and use \(\xi_i=a_i(p)p^{-z}\) on the color assigned to selected position i, subject to its slot support. Each ordered tuple distinct in the selected positions survives with probability \(K^{-K}\). Multiply by \(K^K\), which is fixed. In the printed option assign one distinct band to each marked position without coloring. The discrepancy from repeated factors in either argument, even if the repetition involves an unmarked slot, is \(O_k(YD_0 L/U)\) by counting products divisible by a prime square above U; each product occurs at most \(k!\) times. Repetitions can be kept or removed. Together these estimates give (2). The contributions of proper prime powers in the output can also be removed, since there are \(O(D_0\sqrt{YD_0} L^2)\) in total weight, even fixing d separately first.

For the same \(I_0\) and m, (2) controls the **sum of pointwise suprema** over boxes and class choices, at cost \(L^{o(1)}\) for boxes and no cost depending on m for the classes. Here are details to prevent a loss proportional to the number of prime coordinates in the saving exponent.

* First fix the partition. Expand its j block constraints in characters. For any fixed character tuple the resulting test has just one multiplicative twist per slot. Taking the maximum over \(r_i\) before summing q costs nothing, since the sum over characters has the prefactor \(1/\varphi(m)^j\).
* On each axis partition \([U,U^C]\) in **ordinary size**, starting at U with geometric ratio \(1+L^{-3P}\). This is a grid with \(O_C(L^{3P+1})\) cells. Approximating any subinterval by cells gives a deterministic boundary error \(O_k(D_0 L^{1-3P})\) per row: for fixed other product v one clips the endpoint cell to the interval \((D_0/v,2D_0/v]\), counting at most \(O(L^{-3P}D_0/v+1)\) choices. Sum \(1/v=O_{C,k}(1)\) by Mertens, and \(D_0/v\ge U/2\) whenever there is a choice. This bound includes the summand weights.
* Pad the grid length to a power of two. Fix a tuple of dyadic resolution levels of the k axes, and let \(e_q(\boldsymbol b)\) be the signed sums in the product cells at those levels. For independent random signs \(\sigma_{i,b}\) indexed by axis and cell,
\[
  \Big(\sum_{\boldsymbol b}|e_q(\boldsymbol b)|^2\Big)^{1/2}
   \ll_k \mathbb E\Big|\sum_{\boldsymbol b}e_q(\boldsymbol b)
                                   \prod_i\sigma_{i,b_i}\Big| .
\]
Indeed the second moment is exactly the square on the left, and the fourth moment is at most \(3^k\) times its square by conditioning successively on one axis and using the triangle inequality in \(L^2\) for sums of squares. Interpolate. Sum over q and invoke (2) inside the expectation, since each realization only changes the individual weights. Each grid box is a disjoint union with at most \(2^k\) cells per tuple of dyadic levels. There are \(O_{P,k}((1+\log L)^k)=L^{o(1)}\) such tuples. This proves the claimed maximal estimate. The colorings above are averaged only to prove (2); no coloring is part of this supremum.

The same argument gives a supremum over \(I_0\) as well: in (2) **choose the two integer cutoffs separately for each q**. In Perron's integral the endpoint factor at the fixed integration frequency is a bounded function of q alone (divide by an absolute constant if necessary), so joins its phase in the cofactor. The error bound and the integral of the absolute kernel are uniform. This also applies inside the random-sign estimate, as each row can choose its own maximizing cutoffs after the signs are drawn.

## 3. Local calculation and end of proof

For arbitrary \(a\in[1,C]\) use the finite geometric mesh \(a_0=(1+\eta/8)^i\) immediately below or at a. Then the K intervals fit inside
\((U^{a_0},U^{a_0(1+3\eta/4)}]\). The color reservoirs still have fixed positive mass in the final quarter of the enlarged exponent interval. Only finitely many choices of slots and ambient exponent ranges are needed; the argument of §2 applies on each. In particular the condition in §1 on a is unrestricted.

For each row, box and \(I_0\), the model sum (with \(\Lambda_w\), not divided by a logarithm) equals
\[
 \frac{\mathfrak S(q)}{\varphi(m)^{j-1}J(q,m)}
 \int_{\substack{v_i\in V_i,\ \prod v_i\in I_0\\
                         x<q\prod v_i+h\le2x}}\prod_i\frac{dv_i}{\log v_i}
             +O(D_0 L^{-2P}),                                     \tag{3}
\]
with B chosen sufficiently large before applying the transfer. To see this, first assign each prime an individual unit class, consistent with its block's class. Fix the other \(k-1\) primes and integrate the first prime. The endpoint restrictions form an interval at scale \(D_0/v\), where v is the product of the fixed primes. When nonempty this scale is at least \(U/2\); all fixed primes exceed w and m. For each prime \(\ell\le w,\ \ell\nmid m q h\), precisely one unit class is forbidden. At the primes in m the compatibility assumption suffices; at primes outside m dividing \(qh\) no unit is forbidden, since \((q,h)=1\). In particular 2 is not in the one-forbidden-unit list.

Use adjacent upper and lower Bonferroni orders \(2\lceil\log L\rceil\) and one larger on this list. Its total forbidden probability is \(O_B(1+\log\log L)\), so the absolute gap of the model Euler products is \(O_N(L^{-N})\) for every fixed N by factorial tails. The congruences involve moduli \(mf\) with f squarefree coprime to m, \(mf\le\exp(O_B((\log L)^2))\); distinct f give distinct moduli. Maximal prime Bombieri–Vinogradov at \(2D_0/v\) applies with room since \(\log U=L^\alpha\), paying \(O_N((D_0/v)L^{-N})\) for arbitrary N, even after the sieve normalization \(O(\log w)\). Thus the multiplier on the first prime integral is
\[
   \frac1{\varphi(m)}\prod_{\ell\le w}(1-1/\ell)^{-1}
                       \prod_{\substack{\ell\le w\\\ell\nmid m q h}}
                              (1-1/(\ell-1)).
\]
Replacing the remaining prime sums by integrals in their assigned classes costs \(O_N(D_0L^{-N})\), by applying Siegel–Walfisz one coordinate at a time. Indeed with the others fixed, whether real or prime, its allowed set is an interval at scale \(D_0/v\); the complementary integral or sum of \(1/v\) stays bounded as in §2. Taking N large absorbs \(\varphi(m)^k\) since k is fixed and these are classical estimates **after** selecting the register count. There are \(\varphi(m)^{k-j}\) compatible individual class vectors. Multiply the last display by their number and by \(\varphi(m)^{1-k}\). Completing the Euler product costs relative \(O((1+\log q)/w)\), by summing \(1/\ell^2\) and the exceptional \(1/\ell\) for \(\ell\mid q\). Its exact limit is the factor in (3); \(J(q,m)\) is the product of the numbers of admissible unit residues locally. Use \(B>3P+10+\tau\); a larger fixed B is harmless. This proves (3).

Take \(P=10(A+\tau+5)\). Sum the maximal discrepancy estimate from §2 over \(m\le L^\tau\) and the finitely many partitions, over the two signs, and over the \(O_{C,k}(1+L^\alpha)\) values of \(D_0\) (dividing by \(D_0\) first). Outside \(O(YL^{-A})\) rows, Markov gives simultaneous weighted discrepancies \(O(D_0 L^{-A-2})\). Here one can take the signed sum of the four dyads, using (3) per dyad. Split an arbitrary I across at most two dyadic ranges. Partial summation in d, possible with q and every other restriction fixed since subintervals were covered, gives (1). Endpoints of boxes cost nothing in this argument; the real integral ignores them and the discrete comparison was maximal.

## 4. Two examples

**Full rough layer.** For any fixed \(C_1>1,\delta>0\) and every sufficiently large fixed k (depending on the parameters, not on Y), simultaneously
\[
    k+\delta\le \lambda\le C_1 k,\quad D=U^\lambda,\quad
    I\subset(D,2D],\quad |I|\ge D/L^b,\quad m\le L^\tau ,
\]
the count on a row of d in I with \(P^-(d)>U,\ \Omega(d)=k,\ d\equiv r\bmod m,\ qd+h\) prime is
\[
   (1+O(L^{-A}))\,\frac{\mathfrak S(q)}{J(q,m)\log U}
        \int_I a_k(\log_U t)\frac{dt}{\log(qt+h)},
 \qquad a_k=\frac{(1_{(1,\infty)}(u)/u)^{*k}}{k!}.                    \tag{4}
\]
The same allowed residues and common \(O(YL^{-A})\) exceptional set convention apply. Indeed use (1) at accuracy \(A+b+\tau+5\) and one block. Partition the exponent variable into consecutive intervals of ratio \(1+\eta/2\) from 1 to \(C=C_1 k+1\). There are \(O_{\eta,C_1}(\log(2k))\) intervals, so when k is large one contains at least K positions in every assignment. Sum the finitely many ordered boxes and divide by \(k!\); squareful inputs cost \(O_k(D/U)\). Put \(u_i=\log_U v_i\) so \(dv_i/\log v_i=U^{u_i}du_i/u_i\); this gives (4). The function \(a_k\) is continuous and strictly positive on compact subsets of \((k,\infty)\), so the relative assertion follows. No threshold \(\lambda\) was fixed before the exceptional set. This improves the parameter range of [R61](../../round61/lead/prime-rows.md) in the *opposite*, non-dilute regime \(\log D/\log U=O_k(1)\), at the cost of the stronger input IR.

**Almost equal prime factors.** For a concrete, deliberately inefficient illustration of the IR implications, let
\[
 k=K=10^7,\qquad \alpha=1/(8K),\quad \Delta=L^{-\alpha}.
\]
For \(A=3,\tau=1\) we have \(P=90\); one may also take \(P=100\). Here the choices \(\vartheta=.10,\ j_{\rm op}=.32,\ r_{\rm op}=.47,\ \eta=.05,\ s_{\rm op}=.6K\) in [R58b §2](../../round58/repository/opposite-counts.md) and IR give
\[
 j_{\rm op}K-r_{\rm op}s_{\rm op}=.038K>2\cdot100(A_{\rm in}+100)
\]
even at \(P=100\), and \(s_{\rm op}>(1+\eta)(K-s_{\rm op})\). Choose the auxiliary exponent \(0<\kappa<\alpha/2\) sufficiently small as in that argument. This example uses precisely those **proof-level** parameters, not a numerical value for the K in the printed theorem.

For almost every prime q in \((Y,2Y]\), both \(q\prod p_i+2\) and \(q\prod p_i-2\) have the separate asymptotic counts (1) with **all** \(p_i\) distinct and in the very same interval \((U,U(1+\Delta)]\). Even each factor's residue can be prescribed independently modulo the same \(m\le L^\alpha\), subject to compatibility. Take \(D=U^k,\ I=(D,2D]\), which eventually contains every product. Each main term is
\[
 (1+o(1))\frac{\mathfrak S(q)}{\varphi(m)^{k-1}J(q,m)}
             \frac{(U\Delta/\log U)^k}{L}
             \gg U^k L^{-1-3/8} .
\]
The error in (1) is smaller. In fact the positions can have separate intervals of any widths between \(\Delta U/3\) and \(\Delta U\) inside that same band, replacing the volume by the product of widths. The exception probability among primes is \(O(L^{-2})\). The constant K is neither small nor optimized. The resulting shifted primes have a *common* dominant prime q; the smaller factors may differ between signs. Equating the two products, or setting them equal to 1, is not justified.
