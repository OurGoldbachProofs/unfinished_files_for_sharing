# R97-L3e · Optimize the strip return at the same time as the multipliers

On the **same** sum \(U_{1/V}+E_X+Q_X\) as [L3d](reverse43.md) we obtain the following upper prices (each fixed \(h=\pm2\) separately, \(H=\mathfrak S_2X/\log^2 X\)). In particular the first column of the right group is the M / Maynard price, with no Li input. The sum U includes only squarefree \(X<n\le2X,\ n+h\) prime with \(\Omega(n)=2,3,\ 1/V<\log_XP^-(n)\le1/7\), weighted by \(F=\sum_{d\mid n}\mu(d)(1-2\log_n d)_+^2\). E and Q are the additional nonnegative pair allowances of [B32 (6)](../../community/batch32/descent.md). The I and II columns use their respective separate Li preprint inputs.

This combines [LD44 §§1–3](../long-divisors/strip.md) and [L3d](reverse43.md), **replacing** their prices, not adding the new return to LD44's uniform one. Use strip44.py SHA256 prefix **0C9BFF6F** only: \(Q=\lfloor j/42\rfloor+1\) is the upper edge, so an array whose first column is \(Q=108\) requires offset \(\lfloor j/42\rfloor-107\). Use both upper-corner costs in LD44 §3.

More precisely, at every x-tick and each permitted \(\lambda\), **before** optimizing take the L2 hinge upper price (including LD43’s quotient price) minus the LD44 (3) credit \(\Delta_i h_i(\lambda)\). This return is for the common plateau of the **Abel excess** in the interval \([.182,\log(79/21)]\). On that plateau the reduced cap remains above 3.24, so the original Q allowance used in the L2 hinge proof remains available; the pair-atom E has not changed. The L1–3 deductions from the F-allowance use that it is partially unused on a true four-prime row or on a true triple with zero Abel excess there. The new return only replaces the *upper bound for the Abel part that is still charged*; it does not take any more value from the quotient allowance. For clarity the scalar split is \(U\le(\text{paid quotient allowance}-\text{unspent quotient})+\text{Abel excess}\), with E and Q coming from the **same** Abel estimate as before. Thus only one combined minimum over the prime/semiprime alternatives is still booked in L3; there is no second charge of the same spare term.

As in L3d use all intersecting cells for the price upper sums. For simplicity zero out the new returns at the two cells cut by either \(1/55\) or \(1/45\), for all V. Choose the least combined price on each cell, then **recompute** the reverse minimum using the new multipliers. [reverse44.py](reverse44.py) reads the LD43 and corrected LD44 ledgers. On \([.025,.132)\) it checks all \(4494\times3\) multipliers stay in the L3 range (actual minima .568/.568/.570 and maxima .720). The 185 clipped areas give respective lower receipts \(1147649509,1147522901,1147328551\) in units of \(10^{-12}\), booked downward at \(10^{-10}\). Left: after optimizing the forward price with the strip adjustment. Right: after taking the additional reverse minimum. All entries in \(10^{-10}\).

|V|M|I|II|M reverse|I reverse|II reverse|
|--:|--:|--:|--:|--:|--:|--:|
|75|19123111123|19108682170|19066339869|19111634628|19097206941|19054866584|
|60|18602155630|18588073018|18546153762|18590679135|18576597789|18534680477|
|55|18368434330|18354632586|18313143577|18356957835|18343157357|18301670292|
|50|18083138511|18069762105|18029054324|18071662016|18058286876|18017581039|
|45|17739014024|17726255922|17686821288|17727537529|17714780693|17675348003|
|40|17306402301|17294550816|17257059920|17294925806|17283075587|17245586635|

At V=75 the M cap is 1.9111634628 versus 1.9126951344 at L3d. This is an upper price on the stated **composite** statistic, not the cost of the actual signed remainder in [L9](sloping-square.md) and not a lower bound on twins.
