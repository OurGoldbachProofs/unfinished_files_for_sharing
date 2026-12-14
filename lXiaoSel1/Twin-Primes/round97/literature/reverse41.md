# R97-L3b · Apply the reverse payment to LD41 separately

Same true-prime sample, signs, H normalization, observable \(U+E_X+Q_X\), and overlapping-price cautions as [L3](reverse.md). Replace **only** the LD40 quotation by [LD41](../long-divisors/child.md), which expressly keeps the enlarged positive support of L3 (1) for every new option used on the reverse strip \(.025<x,y<.132\). Old options were checked in L3 §1. Recompute the L2 net prices before deducting any reverse amount. For \(137\le i\le142\) the new LD41 quotation is available, hence its nonzero options are also included; all other B32 charges and L2 formulae are unchanged. The original four choices at V75 gave M 1.9228190668.

The new chosen multipliers on the 4494 cells now reach .720 in all three branches, so **do not** substitute .598 from the old run. Run [reverse41.py](reverse41.py) here with Python 3.10+ and NumPy, retaining [reverse.py](reverse.py), its pinned predecessors and LD41 inputs. For each piece in (3) of L3, take the same area and endpoints \(x_0,z,w\) as there. In the positive y terms use the minimum actual \(\lambda_y\) in that 42-cell millistrip. For the positive x term take the minimum \(\lambda_x\) and for the negative term the maximum over all millistrips from \(\lfloor1000x_0\rfloor\) through i **inclusive**, a cover of \(x_0\le x<w\). There are 185 nonzero pieces and the forward remainders still test positive. M/I/II minimum multipliers are .568/.568/.570; the respective floors in units \(10^{-12}\) of the full return are 1149296878/1148884338/1148726132. Use only the corresponding \(10^{-10}\) floors once.

Bounds for the same limsup, all in \(10^{-10}\) units. Left triple uses L2 with LD41, right triple includes L3 with LD41.

|V|M|I|II|M reverse|I reverse|II reverse|
|--:|--:|--:|--:|--:|--:|--:|
|75|19185386541|19170713116|19127258595|19173893573|19159224273|19115771334|
|60|18663853903|18649526819|18606495680|18652360935|18638037976|18595008419|
|55|18429843628|18415798159|18373197488|18418350660|18404309316|18361710227|
|50|18144173652|18130554024|18088734581|18132680684|18119065181|18077247320|
|45|17799556123|17786554798|17746008606|17788063155|17775065955|17734521345|
|40|17366259702|17354164995|17315564026|17354766734|17342676152|17304076765|

The table is a replacement certificate, not an independent deduction from L3 and not a bound on the signed test in L4. The LD41 upstream is taken as a paper input, not a new distribution theorem proved here.
