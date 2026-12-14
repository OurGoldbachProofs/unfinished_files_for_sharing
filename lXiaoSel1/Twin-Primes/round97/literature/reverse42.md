# R97-L3c · Reverse receipt for a partly retained test

Use exactly [R97-L3](reverse.md)'s true sample, h fixed at either sign, normalization, U and both pair-only payments. This is a replacement for [L3b](reverse41.md). The new input [LD42 (1)–(2)](../long-divisors/partial.md) does **not** pay the whole \(F_+(m)\). We check the individual surviving lower claims, instead of assuming that dropping a positive cost is free.

* The B32 target has two or three input primes; its quotient has one or two, so no change. L2 and L3's forced **prime** k rows likewise have two primes in the marked quotient and are unchanged. The support expansion (1) in L3 is still available for the smaller test by LD42 §1, and by domination for the old options.
* In L2, a first mark p eligible for any of the positive forward receipts has \(x<.125\) by \(\beta<.25,\ q>p\). In L3, either mark has exponent \(<.132\). In each forced **semiprime** k case let u be the exponent of the other mark to base m, \(z\) the exponent of the smaller factor of k. Here \(u\le .153+o(1)\) and \(z\ge a(1-u)+o(1)\) with \(.17\le a\le.19\) as in L3 (including its extra .25–.263 piece). The other mark is the smallest factor of m. If the largest factor of m is at most \(\sqrt m\), LD42 does nothing. Otherwise \(F(m)=8uz\), and LD42 retains at least \(8u\min(z,.19(1-u))\) in the limiting shapes, hence the full \(8ua(1-u)\) used in L3. This also pays the weaker L2 requirement. Cut faces cost vanishing mass by the compact product upper transfer; no deletion from an observed semiprime-vs-prime shortfall term is separately booked.

[reverse42.py](reverse42.py) is [the L3b replay](reverse41.py) with only the cost source and hash changed to partial42. Run it in Python 3.10+ with NumPy. The 4494 choices in each branch on \(.025\le x<.132\) have lower multipliers .568/.568/.570 and upper .720. The same 185 pieces in L3b with their new local multipliers give floors in \(10^{-12}\) units 1150796613/1150664115/1150421949. Only the floors in \(10^{-10}\) units are deducted. The frozen LD42 ledger is read; generation of that ledger is separate.

Upper bounds for \(\limsup(U+E_X+Q_X)\), units \(10^{-10}\). Left triple uses L2 with LD42; right triple adds the compatible reverse payment once. M is the original Maynard branch; I and II are the separate Li preprint paths. No lower bound on twins is implied.

|V|M|I|II|M reverse|I reverse|II reverse|
|--:|--:|--:|--:|--:|--:|--:|
|75|19143330155|19128897150|19086541199|19131822189|19117390509|19075036980|
|60|18621797518|18607710853|18565778284|18610289552|18596204212|18554274065|
|55|18387787242|18373982193|18332480092|18376279276|18362475552|18320975873|
|50|18102117267|18088738058|18048017185|18090609301|18077231417|18036512966|
|45|17757499737|17744738832|17705291210|17745991771|17733232191|17693786991|
|40|17324203316|17312349029|17274846630|17312695350|17300842388|17263342411|
