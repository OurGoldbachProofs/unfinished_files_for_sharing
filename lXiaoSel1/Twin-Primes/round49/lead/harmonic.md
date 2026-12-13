# R49 · Positive harmonic mass of common multipliers near the square-root scale

**Scope and inputs.** This is a paper deduction conditional on the analytic estimates in the linked notes. In particular [the tensor row estimate](../repository/tensor-rows.md) §§1–2 changes the proof of [Hughes v1](https://arxiv.org/html/2612.15815v1); it is **not** the published wording of a theorem on arbitrary short-product weights. We use its absolute bound (1), the [near-half rectangle price](../correlation/near-half.md) and the elementary parts of [R46 growing-grid](../../round46/lead/growing-grid.md). No spectral extension in R46, slope-net change in R48, or optimized finite moment inequality is required. No novelty or formal verification is claimed.

## 1. Claim

Fix \(0<c<1/2,\ \beta>0\), and an integer \(K>10000\) with \(\beta\le .02K\). For every sufficiently large real Z put
\[
       J=(\log Z)^{1/20},\qquad H=Z/(\log Z)^\beta,\qquad I=(Z,Z+H).
\]
There is a finite set \(\mathcal D\) of odd squarefree integers \(a\), each with **exactly \(K+1\)** prime factors, such that
\[
 \sum_{a\in\mathcal D}\frac1a\gg 1,\qquad
 Z^c<a<Z^{1-c},\qquad P^-(a)>\exp(J/2).                         \tag{1}
\]
For **every** \(a\in\mathcal D\) and **both** signs \(h=\pm 2\) there are
\[
       \gg \frac{H}{a(\log Z)^2}
       \quad\text{primes }y,\quad Z^c<y<Z^{1-c},\quad y\nmid a,
       \qquad ay,\ ay+h\in I,\qquad ay+h\text{ prime}.         \tag{2}
\]
The lower bounds may depend on the three fixed parameters. Every a used here has exactly one factor of fixed power size; the other K are subpower. All partners at that a are in the same short interval, with opposite classes modulo 3 for the two signs. One may take \(c=.49,\ \beta=100,\ K=10001\) simultaneously. The endpoints \(c=1/2\) and a claim uniform in unbounded \(\beta\) are not included.

There are \(>Z^c\) different multipliers and \(>Z^c\) partners of each sign for each multiplier (we keep strict power slack). For each sign the different inputs \(ay\) in (2) number \(\gg H/(\log Z)^2\). These are **not twin primes**: the common multiplier cannot be canceled, the two partners differ, and the two inputs differ by at least a. No conclusion is drawn with \(a=1\), let alone \(y_+=y_-\).

## 2. All scales at once in harmonic measure

Let
\[
 x=Z+H/3,\quad L=\log x,\quad \Delta=L^{-\beta}/100,\quad
 0<t\le .04,\quad 1/2-2t>c.
\]
Write \(W=\prod_{\ell\le R_0}\ell,\ S_W=(W/\varphi(W))\prod_{\ell>R_0}(1-(\ell-1)^{-2})\), products over primes, with \(R_0\ge5\) a sufficiently large fixed constant to be chosen. Use all
\[
 A=\prod_{i=1}^K t_i,\qquad
    Y_i<t_i\le Y_i^2,\quad t_i\text{ prime},\quad t_i\equiv1\bmod W,
 \qquad \log Y_i=16^{i-1} L^{.05}.
\]
Then \(A=x^{o(1)}\), the products are distinct, and by prime counting at fixed W
\[
 V_i=\sum_{t_i}1/t_i\sim\log 2/\varphi(W),\qquad
                     V=\sum_A 1/A=\prod_i V_i\asymp1.           \tag{3}
\]
The assumptions of tensor-rows §1 hold, with \(w_1=L^{.05}\), \(2w_K\le L^{.10}\) eventually, and \(L^{-.005}\le V_i\le1\). In particular we use the **full logarithmic bands**, rather than the dyadic example of its §3.

Group A into cells \(C<A\le C(1+\Delta)\), where \(C=(1+\Delta)^i\) for integers \(i\ge0\). At most \(O_K(L^{.05+\beta})\) groups occur. Independently take all lower endpoints
\[
 P=x^{1/2-2t}(1+\Delta)^j,\quad j\ge0,\quad
 (1+\Delta)P\le x^{1/2-t}.
\]
There are \(M_0\asymp_t L^{1+\beta}\) such choices. For each \((C,P)\) let \(Q=x/(CP)\) and use the cells
\[
       P<p\le (1+\Delta)P,\quad Q<q\le(1+\Delta)Q
\]
of primes in classes \(s,u=\pm1\bmod W\), respectively. The p-cells are disjoint; for fixed C the q-cells are also disjoint, in reverse order, with one open endpoint. The p and q ranges are separated by a power, and both avoid all K short bands. The products satisfy \(x<Apq\le x(1+\Delta)^3\), so inputs and outputs with either shift are inside I.

Sample A with probability \(1/(VA)\) and P uniformly among its \(M_0\) possibilities. For a fixed class pair let
\[
 z_{su}(A,P)=\frac{L}{S_W}\Pr_{p,q}(Apq-2su\text{ prime}),
\]
using independent uniform primes in those cells. Then
\[
                  \mathbb E|z_{su}-1|=o(1).                    \tag{4}
\]
Indeed apply tensor-rows (1) at x, with shift \(\nu=2su\), for **one** \((C,P)\). The free coefficient is the indicator of the actual products pq in the selected cells, and the short-product coefficient is zero outside this C, the conjugate phase of its discrepancy inside. The sum of the absolute row discrepancies in log weights is \(\ll xL^{-A_*}\), \(A_*=.06K+60\). We do not use any gain from a small V. Each row has \(\asymp x/(C L^{2+2\beta})\) ordered pairs by prime counting, and the weight \(1/A\le1/C\) cancels the factor C in the inverse row size. Averaging over P costs nothing; summing over C now gives an error
\[
              O\big(L^{2+.05+3\beta-A_*}\big)=o(1).            \tag{5}
\]
Proper prime powers and changed endpoints cost \(O(\sqrt{x}\,L^2)\) in place of \(xL^{-A_*}\) in each application, by unique factorization, also negligible. Exactly as in tensor-rows §3, the model mean is \(S_W+o(1)\) uniformly: fix A and p, use prime BV at both q endpoints for the products of at most \(O(\log L)\) primes through the model cutoff \(L^{B_0}\) outside W, and apply two adjacent Bonferroni truncations. The modulus including W is \(x^{o(1)}\), \(Q\ge x^{1/2+t-o(1)}\), and all factors of Ap exceed that cutoff. The full shift is a unit modulo W. Finally the true prime logs equal \((1+o(1))L\) uniformly. These facts give (4), hence simultaneous error \(o(1)\) outside probability \(o(1)\) for the four rectangles. This step does not require any conclusion about an individual prescribed A.

## 3. Two signs at the same vertex

Set \(\kappa=2/(1/2+.05t)<4,\ \delta=1/\kappa-1/4>0\). For each legal class pair and arbitrary prime subsets of proportions b and f in their respective cells, the normalized score restricted by the two indicators satisfies
\[
                 z_{su}(\text{subsets})\le
                   \kappa\big(bf+1/(R_0-2)\big)+o(1).          \tag{6}
\]
This is near-half (3) with \(e=A,\ NM=PQ=x/C\), whose logarithm is \((1+o(1))L\). We have \(G(A)=1+o(1)\), uniformly by (3) and the lower size of the prime factors. Uniformity for P varying as above follows also by contradiction and a subsequence on which \(1/2-\log P/\log x\) tends to some \(t'\in[t,2t]\); the price there is at most \(\kappa\). The cell widths meet the lower bound with \(B_1=\beta+1\).

A vertex (a prime in one of the four cells) has two normalized degrees, the two prime-output probabilities over the opposite cells multiplied by \(L/S_W\), one of each sign. Fix \(1/(R_0-2)<\delta/16\), and \(0<\lambda<\delta/16\). We claim that whenever the four means in (4) are \(1+o(1)\), at least one of the four vertex cells has a fraction \(>\lambda\) of its primes with **both** degrees at least \(\lambda\). Otherwise color each vertex by its larger degree, breaking ties arbitrarily. In any rectangle the vertices at one end with the wrong color and not meeting both thresholds lose at most \(\lambda\) in score. The exceptional vertices there cost at most \(\kappa(\lambda+1/(R_0-2))+o(1)\) by (6) with the opposite set full. Apply this on both sides, then (6) again for the correctly colored sets. Their proportions must obey
\[
   bf\ge1/\kappa-2\lambda/\kappa-2\lambda-3/(R_0-2)-o(1)>1/4.
\]
Multiplication over the four legal class pairs contradicts the product of four factors \(v(1-v)\le1/4\): the two signs at each vertex cell alternate. In particular, we have not needed a separate bound on the second moment of individual degrees.

Choose one such cell per good \((A,P)\). For each successful vertex r in it put \(a=Ar\). In the opposite cells the two high degrees give at least a constant times the opposite scale times \(\Delta/L^2\) prime partners, which is (2) since the opposite scale is comparable with \(x/a\). For sufficiently large Z the size exponents of a and y lie between \(1/2-2t-o(1)\) and \(1/2+2t+o(1)\). Meanwhile \(Y_1>\exp(J/2)\). All size and coprimality conditions follow.

The selected a are distinct even across cells: factorization recovers A and the lone power-size prime, and then the position of that prime in the p- or q-range recovers P. Each good \((A,P)\) contributes \(\gg \Delta/(AL)\) to the harmonic sum. Since \(\sum_{\rm good}1/A=(1-o(1))VM_0\) over pairs, (1) follows. Summing (2) now gives the input count: the full product determines A,p,q, and we selected only one vertex-cell type for their \((A,P)\). Thus it is counted at most once for a given sign.

## 4. Optional growing configurations

The conclusion of [R46 growing-grid §§1–3](../../round46/lead/growing-grid.md) holds additionally with \(m=K+1,\ t_{\rm cube}=\lfloor\log_2 J/(2(m+2))\rfloor\), the new \(J,I,c\), and both partner sets enlarged to cardinality \(>Z^c\) in each layer. The step divisibility option remains any prescribed \(P_*\le\exp(J/5)\), not prescribed residue classes. Distinct layers are not mixed. This is an additional configuration, not a statement that every a in (1) is a grid origin.

For clarity, choose one P, C and successful vertex type retaining \(L^{-O_K(1+\beta)}\) of the short-product harmonic mass in (3); such a choice exists by (4), the group count and averaging. In each short band, split into dyadic pieces merging any last short fragment with its predecessor, so each piece has length comparable with its starting point. Choose a Cartesian tuple of pieces preserving at least that fraction, by weighted averaging over **all** pieces, counting products outside the chosen C as failures. On this box the ratio of the largest to smallest A is bounded in terms of K. The surviving fraction of short-prime tuples for ordinary counting is therefore still at least an inverse power of L. Include the vertex and the two partners as additional integer coordinates. Prime counting on every interval, the mixed fraction and the two degree bounds give inverse-log-power density in the full integer box. The fibers over each base are rectangles, since the two signs are tested separately. Every side has log-length \(>.9J\), and the vertex and both partner lengths exceed \(Z^{c'}\) for some fixed \(c'>c\). Apply the residue compression, translation and doubling argument there. Its final density and the period loss are \(\exp(-o(L))\), so power slack gives both \(>Z^c\) origins and \(>Z^c\) paired translates in each layer. As in that note the three-term summands are optional and use the separate progression input; omitting them makes the construction elementary after (1)–(2) and the box-density argument.
