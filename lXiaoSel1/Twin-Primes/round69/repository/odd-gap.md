# R69 · Five, seven or nine small prime factors with a strict half-product gap

**Status.** Internal paper deduction using the new line-frame argument [disjoint-step](../../round67/correlation/disjoint-step.md) and the prerequisite proof-level modifications through [small-balanced](../../round66/lead/small-balanced.md). It is not an application of a printed small-k theorem. The gap below is real. This does not cover equal-height five-, seven- or nine-slot boxes, nor a coefficient of one.

## 1. Parameters and result

Retain the notation and the three populations in [small-balanced §1](../../round66/lead/small-balanced.md): \(Y<q\le2Y,\ L=\log Y,\ \ell=\log L,\ U=\exp(L^{1/4000})\), shift \(h=\pm2\). The populations, of size \(\asymp YL^{-\delta}\), are odd integers, primes, and products of two primes respectively, the latter with factors in \((Y^{.4},1.1Y^{.4}]\) and \((Y^{.6},1.1Y^{.6}]\).

Use \(k=2s+1=5+2\delta\). Divide the range \((U,U^C]\) of each factor into cells of ratio \(1.1^{1/k}\), as in small-balanced §2. For a cell tuple with lower endpoints \(P_i\), product \(D_*=\prod_i P_i\), use **s**, not \(s+1\), largest anchors. Call this tuple admissible when
\[
 D_*^{.03}\le P_i,\qquad 2P_i\le D_*^{.27}\quad(1\le i\le k),
 \qquad \frac{\prod_{i\in{\rm anchors}}P_i}
             {\prod_{i\notin{\rm anchors}}P_i}\ge L^{10^6}.        \tag{1}
\]
The first two tests allow the reserve primes as well. We do not require the intervals for different positions to be disjoint.

The **second line** of [small-balanced (1)](../../round66/lead/small-balanced.md), including its whole adaptive output class, holds at these k with (1) on each contributing cell. More explicitly, outside \(O(L^{-.05})\) of the population, for every shift, intervals \(V_i\subset(U,U^C]\), \(I\subset(D,2D]\), and partition into j nonempty blocks, one may count ordered prime tuples with \(p_i\in V_i,\ d=\prod p_i\in I,\ qd+h\) prime. Allow prescribed unit residues \(r_i\) of the j block products mod \(m\le L^{.01}\), with \((q\prod_i r_i+h,m)=1\); distinctness of all primes may be imposed. Provided all contributing cells satisfy (1), the count is
\[
 \frac{\mathfrak S(q)}{\varphi(m)^{j-1}J(q,m)}
   \int_{\substack{v_i\in V_i\\\prod v_i\in I}}
       \frac{\prod_i(dv_i/\log v_i)}{\log(q\prod v_i+h)}
       +O_C\left(\frac{D}{L^{1.10}\log U}\right),                   \tag{2}
\]
where
\[
 \mathfrak S(q)=2\prod_{p>2}(1-(p-1)^{-2})
                  \prod_{\substack{p\mid q\\p>2}}\frac{p-1}{p-2},
 \qquad J(q,m)=\prod_{p^e\Vert m}p^{e-1}(p-1-1_{p\nmid 2q}).
\]
All choices may be made after seeing q; the exceptions are common.

For example take the first s factor centers at \(U^{13/8}\), the rest at \(U\), with intervals directly above each center of relative width \(L^{-.005}\). Here \(D=U^{1+21s/8}\), the gap ratio is \(\asymp U^{5s/8-1}\), and the largest individual exponent relative to D is at most \(13/50=.26\). All these examples work with \(C=3,\ I=(D,2D]\) and admit separate unit classes modulo any \(m\le L^{.005}\) with the displayed coprimality. The main term is \(\gg_k D L^{-1-.010 k}/(\log U)^k\), so the relative error is \(O(L^{-.10+.010 k+(k-1)/4000})=o(1)\), even for the nine-factor example.

## 2. Proof audit

Use \(x=.95QD_*\) for a q piece of ratio 1.1 with lower endpoint Q and put \(w=(\log x)^{B_0}\) for sufficiently large fixed \(B_0\). With arbitrary 1-bounded complex weights on **whole ordered distinct tuples** in one cell and separately on the q population in this piece, the sum R of their products against \((\Lambda-\Lambda_w)(qd+h)\) satisfies
\[
                       |R|\ll_C\frac{YD_*}{(\log U)^k}
                                   L^{-\delta-.188}.                 \tag{3}
\]
To check this, use the coloring and zero-weight reserves of small-balanced §2 and denote the harmonic masses by \(V_i^*\asymp_C1/\log U\). Each is at least \((\log x)^{-.001}\) eventually. Use the parameters \(j_0=.98,\ r_0=.986,\ J=\lfloor(\log x)^{j_0}\rfloor,\ R_*=\lceil(\log x)^{r_0}\rceil,\ B=kR_*\). Here J refers to the list size minus one, not the local factor in (2).

1. Use [compact-registers §§2–3](../../round57/repository/compact-registers.md) on all proper nonempty sectors. These require one free slot of small maximum atom, not any height ordering. Retain the source first goodness test and [two-step (2)](../../round67/repository/two-step.md), and **add** [disjoint-step (1)](../../round67/correlation/disjoint-step.md) for every omission product with its own \(Y=D_*\). The stated failed measures and boundary counts there are sufficient since \(D_*^{10^{-10}}\) dominates every fixed power of L. This new condition does not follow from the weaker lower bound in two-step (2). The clean and comparison estimates and the actual-to-continuous path comparison are those of small-balanced, since \(\log D_*\ll_{C,k} L^{.00025}\); these changes only add slope tests and the following grouped raw deletion.
2. For a fully excited side with fixed arriving anchor primes and their lines, use [opposite-counts §2](../../round58/repository/opposite-counts.md) for this anchor set. In the comparison of alternatives the number of unanchored integer products is at most \(2^k\prod_{i\notin{\rm anchors}}P_i\) and the tolerance is \(32/\prod_{i\in{\rm anchors}}P_i\). The fixed-draw union over omissions costs \(O_k((J+1)^k L^{-10^6})\); the same two-endpoint mask and Markov threshold \(L^{-10^6/3}\) as in two-step apply. Hence on two fully excited sides there are at most \(B^s\) tuple transfers per frame state and only bounded position multiplicity. Each Schur direction costs \(O_k(L^{.001k}B^s/(J+1)^k)\).
3. The one-full, one-empty block uses [two-step §§2–5](../../round67/repository/two-step.md) **and** [disjoint-step §§1–4](../../round67/correlation/disjoint-step.md). All primes, also the reserves, lie in \([D_*^{.03},D_*^{.27}]\) by (1); \(\log D_*/\log\min P_i\) is bounded. At a full-side endpoint the two estimates for shared and disjoint omissions, respectively, leave at most one pair of transferred tuples on the good part. Both estimate discarded transfers from the opposite end with summable negative powers of \(D_*\); the extra masks can only decrease these counts. Thus the single-full norm is \(O_k(L^{.001k/2}(J+1)^{-k/2})\), up to errors smaller than any prescribed fixed inverse log in this split.

The exponents saved are
\[
\begin{array}{c|ccc}
 k&5&7&9\\\hline
 .979k-.986s&2.923&3.895&4.867\\
 .979k/2&2.4475&3.4265&4.4055\\
 E_k&2.40&3.40&4.38 .
\end{array}
\]
Both costs beat the last line. Hence [few-tags §§1–2](../../round50/repository/few-tags.md), with the same single-rectangle and tensor readout as small-balanced, gives the factor \(L^{1+.001-\delta/2-E_k/2}\) relative to \(YD_*\prod V_i^*\). Its exponent is at most \(-\delta-.189\), proving (3).

Finally [small-balanced §3](../../round66/lead/small-balanced.md) applies to exactly these cells: tensor signs on factor intervals, block residues and the extra product axis; cost \(L^{o(1)}\) for all the interval grids; \((\log U)^k\) cells against (3); \(m\le L^{.01}\); and the same model estimate by the final prime, with \(D_* L^{-20}\) error. For clarity the exponent lost by Markov in (2) is at most \(-.188+.01+.00025+.10+o(1)<-.05\), since \(D_*\asymp D\) on contributing cells. Higher prime powers and repeated factors are negligible by the same elementary counts. This proves (2).

The **strict** imbalance in (1) cannot simply be removed by this proof. With equal heights the s anchors leave \(s+1\) free coordinates, not s, so the elementary union bound in step 2 loses a full prime size rather than a logarithm. Using \(s+1\) anchors instead saves only \(.979k-.986(s+1)\), i.e. \(1.937,2.909,3.881\), respectively, below even the break-even \(2.002+\delta\). This identifies a shortfall of the proof, not a counterexample.
