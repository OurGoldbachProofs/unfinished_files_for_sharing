# A check on the closest earlier question

The cached English trigram score of HG against [SP](../batch17/shared-partner.md) is .296. A similar sampling description does not mean that the two questions test the same thing. Here we separate them on **binary labels**. The intervals, integer arguments and successive limits are genuine; these are not counterexamples to a statement about primes or proofs of independence over the integers.

Use \(J=\lceil\log L\rceil\) for the HG log bins. Write \(q=2^{\lfloor\log_2\log L\rfloor}\) for the SP modulus, and \(P_{i,q}\) for averaging within the original residue at position i, without imposing a bin. Let \(P_i\) retain the HG bin instead, without imposing a residue. Uniformly in the choice of bin and residue, the model mean is \(D+o_m(1)\) in one coordinate with **both** restrictions. Indeed this is [batch17 §2](../batch17/shared-center.md) with \(Q=q\), the present J and \(G=1\). The maximal prime progression proof only needs \(J,\varphi(q)\) bounded by a fixed power of L. The mass of each bin within a fixed residue is at most \(2/J\).

## 1. HG succeeds, SP fails

Use the construction in SP §§2–3, giving all m positions distinct labels in a vector space of cardinality the next power of two at least m. For each distinct i,j the squared norm of \(P_iP_j(\widetilde F_\pm-W_\pm)\) has expectation \(o_m(1)\). Two redraws differing at both positions give independent color states, and all other draws cost \(O_m(L^2J/\min n_i)\). Since m is fixed first, Markov and a union bound give all edges with probability tending to one under the sample of records, for some realizations with the SP obstruction. The conversion from mean to edge uses [HG §2](paired-obstruction.md); it removes the unchanged choices. Thus the expected normalized clique number tends to one. On the other hand every single-coordinate line in the SP residues is still monochrome except for double activations. The single-coordinate fractions for at least one sign are therefore below \(1/(32L)\) on every line.

## 2. SP succeeds, HG fails

Modify the random matching construction of [HG §3](paired-obstruction.md) by taking independent matching and vector tables at each b,h **and each entire tuple of HG bins**. Retain the independent activations per integer position. For odd m use a singleton in addition to the pairs and one extra distinct vector label, enlarging the power of two if necessary. All paired HG rectangles on a record stay in its one bin tuple. The same argument as there gives \(\omega\le\lceil m/2\rceil\) simultaneously on every record with probability tending to one.

By contrast a residue-only redraw in SP can go between different bins. Two such draws at a single position have independent labels except when they land in the same bin. Conditional on distinct primes in that bin, the covariance of their same-sign log-weighted labels is at most the model product as in HG §3. Consequently
\[
   \mathbb E_{\rm lab}\|P_{i,q}(\widetilde F_\pm-W_\pm)\|_2^2
       \le (2/J)(D+o_m(1))^2+O_m(L^2\varphi(q)/n_i)=o_m(1).
\]
Indeed the same-bin terms carry the sum of **squared** relative bin masses times the squared bin-residue model means. Equal draws require the final term. At fixed m all these norms can therefore be made small at once together with the matched-pair obstruction.

The chance of an original minus label one is \((D+o_m(1))/\log(6BX\prod_i Y_i)\), using any one of the projections in the last display and \(\log N_-=\log(6BX\prod_iY_i)+O(1)\). After conditioning on that starting label and redrawing the first prime in its residue, initially allowing equality, the sample density relative to unrestricted records is
\[
    P_{1,q}(1_{\text{minus label one}})/
                       \Pr(\text{minus label one}).
\]
This tends to one in \(L^1\) by the same estimate. Hence on all but vanishing probability in the new sample all \(P_{j,q}\widetilde F_\pm,\ j\ne1\), exceed \(D/2\). Removing unchanged choices at either stage costs \(o_m(1)\) in the sampling probability or \(o_m(1/L)\) in a success fraction. Both SP fractions then exceed \(1/(32L)\). Thus the scaled SP probability tends to \(3D/4>0\) in the iterated order whereas HG does not clear one half.

The two tests can therefore ask for different additional information even on the same underlying positions and with model marginals. These synthetic realizations are for comparing semantics, not candidates to publish as prime examples.
