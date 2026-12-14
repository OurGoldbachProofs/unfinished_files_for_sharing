# R93r-B · Move the switch, keeping the unmodified 3/20 source

Same conventions and inputs as [R93r-A §§1–4](lean-triangle.md). Use only (1) of that note for the large triples. No reliance on its §5 refinement. Only \(h=-2\), i.e. p and p+2, not p−2.

## 1. Trade

Put \(a=.279,\ x_0=.265\). Rather than peeling least factors to a, stop at \(c\in(x_0,a)\). The proof of [R38 §3](../../round38/lead/rough-302.md) is unchanged on this smaller range. Replace its entire debit .321932377354 by
\[
 2\log\frac{c(1-5x_0/2)}{x_0(1-5c/2)}+
 K\{m_2(c,a)+m_3(c,a)\}.                                      \tag{1}
\]
Indeed \(4c>1\); every n with least prime exponent in \((c,a]\) is in one of the two true product lists, up to negligible powers, and the whole interval is below beta. The second part must pay *both* lists. No part of the old .279-and-above payment is affected.

Take first \(c=.2785\) and \(K=3.243310\) from [R76c §1](../../round76/correlation/cap.md), expressly valid down to .265 for both lists. The three entries in (1) are less than .31009749807789, .00806599320973, .00372750061819, saving \(>.00004138544819\). Thus without any additional grids the R93r-A (2) row yields
\[
                    \liminf N_{.304472}/H>.00000633 .
\]
Dropping (2) throughout still gives \(\liminf N_{.30443}/H>.00002987\). This elementary option is independent of the extension in §2.

## 2. Extend exactly one third-position bin

Take \(c=.2781\), \(u\in(.2781,.279]\). With a true prime SW axis u the decisions of R71 §2, R72 §2, R74 §3 and R86b §§1–2 still hold on the whole bin \([.278,.279]\).

* Slot 2 groups still have \(\theta(t)-t>1/3>u\) at the improvements, and a remaining single mark is below \(.2<u\). Slot 3 improvement still requires \(1/3<u+t<.4\), so the second capacity \(D_3-u-t>.2\). Slot 1 retains .25, \(.375-u\) as open bins and is used strictly with \(t<u\). For two leftovers the identical placement tests in R72 §2 are used with the *new* endpoints; the square tests, open capacities and upper/lower residual tests do not use a hard .279 threshold. The fixed-axis subtraction through v=.206 applies unchanged since v<u, no HB3 substitution.
* The fourth enclosure in [R72](../../round72/lead/fourth-slots.md) includes every earlier decision just used. The first **stored** fourth bin is already \([111/400,112/400]=[.2775,.28]\), so use that entire worst-cell charge, not an extrapolation of a price valid just at u=.279. The first/second-position choice has no u dependence. For the third replace just the missing 278/1000 row by [R74 Selector74.cs](../../round74/lead/Selector74.cs) on the unchanged mesh 8000, c table down-rounded at scale \(10^4\), bins of width .001. The analytic and integer bounds of R74 §§1,3 apply with no change to the denominator or slope tables. This gives numerator 83944610933623.
* Thus take \(K=10/3-10^{-15}(14699938849160+83944610933623+2743638221021+\text{PRICE}[72])<3.227524682728\) for both lists, including the separate .2–.206 subtraction. This **replaces** the earlier K and (1) is paid only once.

Now the three debits are less than .30064935440981, .01445449653712, .00670323500056, respectively. The saving against R93r-A is \(>.00012529140651\), giving
\[
                 \boxed{\liminf N_{.304477}/H>.00001393.}
\]
The unrefined ledger is negative at .304478; that is a statement about the ledger, not the primes. Reproduce [switch93.py](switch93.py) with py -3 -B switch93.py --replay. It pins the project C# source and repeats the new bin only; ordinary mode takes its value as input. Other values are rational enclosures exactly as in R93r-A.
