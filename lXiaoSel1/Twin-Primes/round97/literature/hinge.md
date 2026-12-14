# R97-L2 · Keep the hinge where the strip turns

The support, normalization and three inputs are those of [R97-L1c](newprice.md), [LD40](../long-divisors/adaptive.md) and [B32](../../community/batch32/descent.md). At each fixed shift \(h=\pm2\) separately, use \(X<n\le2X\), true \(n+h\) prime and \(H=\mathfrak S_2X/\log^2X\). The target U counts squarefree n with two or three prime factors, \(1/V<x=\log_X P^-(n)\le1/7\), using \(F(n)=\sum_{d\mid n}\mu(d)(1-2\log_n d)_+^2\) divided by H. Keep both B32 pair-only additions \(E_X,Q_X\) on the left. M does not need Li; I and II do, separately. This is paper pricing, **not** an estimate for a signed replacement or a twin lower bound.

## 1. Two places where truncation matters

Take \(\lambda=0\) or any \(.54\le\lambda\le.72\) on each fixed pricing cell where a genuine quotient price is supplied. In B32 write \(t=\log((1-u)/u),\ w=\tanh(t/2)=1-2u\), and charge
\[
 g(t)=(\rho_x(t)-4\lambda u(1-u))_+,\qquad
 u_0=1-1/(2\lambda)
\]
with \(u_0=0\) for \(\lambda=0\). After the bend this is \((2u-4\lambda u(1-u))_+\). We must take its positive part not only in the final tail but already when returning the first strip, and when moving the sieve ratio up to 4.2. The corrected integrand remains nonincreasing in t, including at its zero endpoint.

The existing B32 Abel calculation still applies with its pair-only refunds **unchanged**. The point is that \(3.24-m_p-4t\le0\) at \(t\ge.81\), since \(m_p\ge0\). Thus the proof for \(Q_X\) needs the negative derivative only on \([.25,.81]\), not through 1. There \(.12<w<.385\) by the exponential series. Before the bend \(w\le x/(1-x)\), hence \(\rho\ge1-x/(1-x)\ge5/6\); the subtracted price is \(\le.72\). After the bend \(w<1/.72-1\), so g is still positive. The two lower bounds for \(-g'\) are
\[
 (3-.72)\cdot .12(1-.385^2)>.18,\qquad (1-.385^2)(1-1.44\cdot.385)/2>.18.
\]
In particular the entire initial central interval \([0,k_*/K-1]\subset[0,.25]\) is untruncated. No such assumption on subsequent pieces is made.

In [R97-L1 §4](forced.md) take \(p<q,\ u=\log_{X/p}q\le.14,\ \beta=x+(1-x)u<.25\) wherever eligible, without the former convenience cut \(x\le.109\). In fact these requirements imply \(x<.125\); the bound \(\beta<.25\) is enforced separately in every integral. Thus \(q<(X/(pq))^a\) and the same true residual hits are eligible. In the comparison of the three- and four-prime slack we have \(s_3-s_2\ge.099u\), using \(2-.72(4-8\cdot.17)>.099\) in the positive case and the old .54 test otherwise. We only use the non-observational part \(c\,s_2\) from that proof, so a positive gap suffices. Pay this credit by the inner-box integral [R97-L1b (1)](return.md) with its original support clipped by \(\beta\) as stated. Only then minimize the bill. In particular, “wide” below can be used if **none** of the R97-L1 receipts is desired.

## 2. Outward integration

[hinge.py](hinge.py) imports the former frozen costs, with the upstream arithmetic status unchanged. Run `py -3 -B hinge.py` here. The exact grid is the one used by LD40 and R97-L1b. We explain the three changes to the B32 numerical envelope.

1. In the returned strip at cell i put \(e=N-i-1,\ N=42000\). For integration cell j the upper bound \((j+1)/e\) on u is below \(1/2\), and g is increasing as a function of u wherever positive on this unbent part (the occupied strip has \(u\le1/5+o(1)\)). Retain exactly those cells \(j\ge\lfloor eu_0\rfloor\); all previous ones have zero charge. The two suffix sums use B32's nonnegative directed upper D costs (array debit), the ceiling of \(2u\) and floor of \(4u(1-u)\) at the same upper u. Thus subtraction of the latter with coefficient \(\lambda\) is still outward. Products fit signed 64 bits by the old bounds and sums have \(<4000\) terms. Verify the full sums against B32 every cell.
2. Let \(C_i=(.6-i/N)/(1-i/N)\), the upper endpoint of C on the cell, and \(M=20000\). For the moving strip the integrand as a function of s is
\[
 \frac{4\log(s-2)}{s(s-1)}\big(1-2\lambda+2\lambda C/s\big)_+,\qquad 3\le s\le4.2.
\]
Use \(C_i\) inside. For a nonzero multiplier put the extra upper cutoff at \(\lceil MC_i/u_0\rceil/M\), taking the smaller of this and the original rounded bound. Compute the **signed** primitive on the resulting mesh interval using the same fup, flo, fu1 tables as B32. If the new cutoff binds, add \(1/M^2\) to cover the possible negative final slice: its width is at most \(1/M\), the first factor is \(<1\), and the absolute derivative of the parenthesis before clipping is at most \(2\cdot.72\cdot.6/9<1\). An empty interval costs zero. The final tail already has the exact clipping rule in B32.
3. Use the choices in thousandths \(0,540,550,560,564,568,570,572,575,578,580,582,584,586,588,590,592,595,598,600,603,605,608,610,615,620,625,720\); for the last column subtract the return before selecting, as in §1. Force the no-label result beyond the LD40 table. The threshold \(u_0\) for the receipt can now exceed .14, so apply the direct log expression truncated first by the eligible inner box. No angular grid is used for the q integration. The partly covered bottom cell is paid as in R97-L1b §2.

The following bound is for \(\limsup(U+E_X+Q_X)\) in \(10^{-10}\) units. For each branch “old” = LD40, “wide” = larger multiplier set with **no** R97-L1 lower input, “net” = larger set plus the new forced receipt before row selection.

|V|M old|M wide|M net|I old|I wide|I net|II old|II wide|II net|
|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
|75|19309462683|19293228862|19281104572|19295122659|19278803004|19266431147|19252877502|19236026340|19222964462|
|60|18787184340|18770950519|18759571934|18773182060|18756862405|18745244851|18731349447|18714498285|18702201547|
|55|18552831190|18536597370|18525561659|18539102532|18522782877|18511516190|18497687746|18480836584|18468903355|
|50|18266740641|18250506820|18239891684|18253424328|18237104674|18226272055|18212774152|18195922990|18184440448|
|45|17921613492|17905379671|17895274154|17908901628|17892581973|17882272830|17869506510|17852655348|17841714473|
|40|17487688639|17471454818|17461977733|17475870623|17459550968|17449883026|17438390652|17421539490|17411269893|

The 5,440 V75 cells choose nonzero options on 5,005 cells in each branch, none above .598. On M, 712 choose .598. The V75 M comparison improves the upper certificate by .0028358111 versus LD40, not a direct estimate of the size of any actual omitted sum. The unproved high semiprime and signed gates are unaffected as hypotheses. Do not stack the difference with B32, LD39, L1b, L1c or another use of the same quotient rows.
