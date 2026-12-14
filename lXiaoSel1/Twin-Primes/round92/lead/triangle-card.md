# R92a reproduction card: a full transformed mode on the same arithmetic row

Run **py -3 -B round92/lead/triangle92.py** from the report root. Stdlib only; uses our [R87a integer lists and DFT setup](../../round87/lead/bias87.py). The eight tests at the start are exact identities **in finite splitting fields**: the trace computed from the original row Gram versus the dilation and coset split in [triangle §3](triangle.md), without \(p^{-3}\). The following are not a check of an implied asymptotic constant.

|p| \((u,v,r,s)\) | splitting prime | residue |
|---:|---|---:|---:|
|19|1,1,2,−2|2053|1815|
|37|1,2,−2,−1|6661|4779|
|41|3,2,−1,1|13121|10276|
|41|3,2,1,−2|13121|2926|
|37|1,3,−1,−2|6661|5047|
|37|1,2,1,−2|6661|2918|
|41|−1,−1,−2,−1|13121|1318|
|67|−2,3,4,−1|4423|722|

**Genuine row.** This part is a complex enclosure, not a congruence check. At \(X=2^{21}\), \(p=257\), \(\beta=0\), take the R87 lists \(P,2f'\), in \(X<n\le2X\) and remove both outside log factors. Use the same 3,968 edges as [R88](../../round88/lead/complete88.py), in particular the even quotient (this test does not charge the directed odd component), and the complete nonzero matching weight
\[
          s=2i+3j,\quad w_s=(4/256)\sum_{z\in G} e_p(1/z)\chi^s(z).
\]
Its transform is \(4e_p(1/z)/\sqrt m\). In §4 of the paper its exponents are \((3,2,-1,1)\); \(\|w\|_\infty=4\sqrt{257}/256<1\). The value of the weighted signed sum over these edges, **for each** \(h=\pm2\), is enclosed between
\[
    35834.792319416675\quad\text{and}\quad 35834.792319416676 .
\]
The common 257-integer list has SHA-256 da46518b44f0d5e95afe009bdcc3161b307c1043705728f15bae0cf06fdc8b4f (comma-separated decimal, including the 0-slot). This nonzero finite diagnostic checks the signs, the lifts, and use of the actual two lists. It is not a numerical estimate of the remaining global integral.

To justify integer recovery, write the unnormalized numerator per edge as
\[
 U_{ij}=\Big(\sum_{n,u\ne0}P(n)e_p(nu)\chi^{-i}(u)\Big)
   \Big(\sum_{r,v\ne0}2f'(r)e_p(-rv)\chi^j(v)\Big)
     \sum_{t\ne0}e_p(-ht)\chi^{i-j}(t),
\]
where n,r range over the integer window (the unit condition concerns u,v,t). Its denominator is \(2m^2\). Rescaling the three additive variables shows that each \(U_{ij}\) is fixed under every automorphism changing the pth root alone. For each prescribed z the coefficient \(A_{1/z}=\sum_{ij\in E}U_{ij}\chi^{2i+3j}(z)\) is invariant also under every automorphism of the mth root: the edge set E is stable under simultaneous multiplication of \(i,j\) by units. Thus this algebraic integer is an integer. Its modulus is bounded by \(m^5\|P\|_1\|2f'\|_1\), below half the splitting prime Q of R87, so the signed lift there is unique. As \(i,j\) are even here, \(A_n=A_{-n}\); the enclosure follows by cosine summation. The script uses Machin's identity for \(\pi\) with alternating remainders and a 96th-order Taylor remainder bound; neither recovery nor the enclosure uses floating decisions.
