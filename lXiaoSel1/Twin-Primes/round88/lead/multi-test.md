# R88b / Simultaneous slants: a finite diagnostic

[Run multicheck.py](multicheck.py) with Python 3 and assertions enabled; SHA-256 starts 56967664. It imports [complete88.py](complete88.py) and [bias87.py](../../round87/lead/bias87.py); all three use only the standard library. Follow [R88a's convention for finite rows](completion-test.md), \(X=2^{21}\), \(p=257\), \(m=p-1\), \(\beta=0\), true prime and signed semiprime transforms, without the factor \(L^2\). Keep the earlier illustrative 64-order cuts, small graph exclusion and even quotient (3968 available edges). The even quotient contribution agrees for both \(h=\pm 2\), and gives their average. No claim of zero odd contribution in a single direction.

Use, respectively,
\[
 (i+j,\pm\{10,22,66,98\}),\quad
 (i+2j,\pm\{12,16,48,80\}),\quad
 (2i-3j,\pm\{10,18,38,102\}).
\]
The three pairs of congruences all have kernel size 1. The first and second individual forms do **not** meet every possible invertibility shortcut: respectively \(g(A+B)=2\), \(g(B)=2\). The script checks two expansions of the unscaled fourth trace on each full band modulo the certified large prime of R87a: first via the Gram matrix, then via the sums twisted by \(l(s+Bx)/g(A+B)\) in [R88b §2](multislant.md). The fourth traces are residues, not real-number bounds. On full bands before all cuts, the union has 5960 edges, with multiplicities 1,2,3 on respectively 5784,168,8 edges.

The actual signed row totals are independently identified in the real cyclotomic field by coefficient lifting and the cosine intervals of R88a. Each entry below has absolute error below 0.000001, and the final check uses all 128 basis coefficients, not this display precision.

|Band or intersection|Retained edges|Raw total|
|---|---:|---:|
|0|496|372157.807121|
|1|508|−120504.222252|
|2|496|−77259.662881|
|0 ∩ 1|64|13524.466811|
|0 ∩ 2|62|453.182156|
|1 ∩ 2|62|−31305.285354|
|0 ∩ 1 ∩ 2|8|8101.810522|
|Union|1320|199823.368896|

The exact union lies in \([199823368896207512,199823368896207513]10^{-12}\). The signed sum of the three lines alone would be about 174393.922, different even at the scale of tens of thousands. This checks the need for joint accounting and the concrete variables in the fourth-moment identity. It does not instantiate the large-p hypothesis of R88b or identify the additional operator-completion edges.
