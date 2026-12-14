# R97-L1c · Replace the conditional price, not the sample

Keep [R97-L1b](return.md)'s fixed shifts separately, H, true weighted squarefree two and three prime sample \(1/V<x\le1/7\), and \(U+E_X+Q_X\) exactly as there. **Replace** the input upper price for the positive part of the actual quotient by [LD40](../long-divisors/adaptive.md) (table code CCF55E99). M is the first branch, I and II retain the respective additional preprint assumptions. No branch supplies a twin lower bound. Entries are limsup upper prices in units \(10^{-10}\). Within each branch, “old” here is LD40 **without** the receipt, “fix” adds it but keeps the old four choices, and “new” takes the eight choices below. This is not an additional subtraction from R97-L1b.

|V|M old|M fix|M new|I old|I fix|I new|II old|II fix|II new|
|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
|75|19309462683|19301813050|19288544299|19295122659|19287449267|19273910070|19252877502|19245184073|19230789648|
|60|18787184340|18780258939|18767011661|18773182060|18766239040|18752723774|18731349447|18724393891|18710026732|
|55|18552831190|18546233742|18533001386|18539102532|18532492440|18518995114|18497687746|18491072040|18476728541|
|50|18266740641|18260541936|18247331411|18253424328|18247220477|18233750979|18212774152|18206570301|18192265634|
|45|17921613492|17915891795|17902713881|17908901628|17903179931|17889751753|17869506510|17863784813|17849539659|
|40|17487688639|17482550340|17469417460|17475870623|17470732324|17457361950|17438390652|17433252352|17419095079|

[New replay](newprice.py): run `py -3 -B newprice.py` here. It imports LD40 and the R97-L1b return code. The choices of \(\lambda\) are now 0,.54,.55,.56,.564,.568,.570,.572 throughout the LD40 range. **The positive return is still used only for \(x\le.109\)**, so the range of (1) in [forced.md](forced.md) has not been extrapolated to any new mark. As \(2-.572(4-8\cdot .17)>.48\), the same proof supplies the return. The unbent clipping threshold \(1-1/(2\lambda)\) is at most \(18/143\) and the two lower grid tests (initial returned interval and endpoint of the moving bill) in the new script both exceed this, in the same u units. Thus the B32 post-bend quadrature is still linear until its own tail. In particular it is not enough for this extension to appeal to just .12 as in R97-L1b. The coefficient before the bend stays positive and, for the proof of the original B32 pair-only term \(Q_X\), \(.12<\tanh(t/2)<.463\) on \(1/4\le t\le1\) by \(e<2.72\). Now
\[
 (3-.572)\cdot .12(1-.463^2)>.18,\qquad
 (1-.463^2)(1-1.144\cdot.463)/2>.18 .
\]
Use the same summable-deficit receipt, integrate only on the eligible inner boxes, and subtract (1) of R97-L1b **before** choosing a row minimum. The V75 grid chooses the eight options respectively 435/0/0/0/196/504/126/4179 (M), 435/0/0/0/154/546/0/4305 (I), and 435/0/0/0/112/252/180/4461 (II). Above the last available table entry the no-label choice is forced. In particular the narrower bounds on the V75 M row cost .0007649633 less with the same options and .0020918384 less with the expanded options, relative only to LD40's certificate.
