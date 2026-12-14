# R97r · Companion checks for the smooth order bound

[Proof](smooth.md). Run py -3 -B smooth97.py from this directory.
The adjacent LD52 ledger reclaim52.py (0375B378) supplies the cumulative
inputs as before; only the algebra and directed constants are tested here.

* The 992 positive knots give, by directed recurrence at scale \(10^{25}\),
  \(S>.2057023672522516\) before smoothing, smoothing debit
  \(<202707\cdot10^{-16}\), and after also allowing the order tail the
  lower endpoint is \(>.2057023668519296\). The \(r=2\) caps for \(J=75,80,85,90\)
  rounded **up** to units \(10^{-18}\) are respectively
  \(353950334184244,3624451422047,37114382562,380051278\).
* At the lower-sieve step a lower sum for \(\log2\) gives the rejection
  coefficient below 11.463136 versus a starting factor above 115.500685.
  Odd CRT is checked on 1152 pairs with parameters, 820 compatible.
* Integer toy bands replace the infinite kernel by just the first two
  uniforms, of widths 1 and 2: twelve times the averaged ramp at x is
  \(x_+^3-(x-1)_+^3-(x-2)_+^3+(x-3)_+^3\).
  The isolated-edge restriction accepts 14584 label lists, 11820 with
  nonzero terminal difference, rejects 13712, and the exact signed
  integer identity has digest 1b0e58bb117ec606…
* The two actual signs at \(X=65536\), with toy rounded log labels and
  this finite surrogate, give 5708 rows each. The signed square totals
  before division by H are −265209604372/2462144400 and
  −287571740165/2462144400 at \(h=-2,+2\). The code uses signs with
  multiplicity, but truncation by **distinct** prime count. This is a
  support and sign check, not evidence for the missing limiting inequality.
  No rate of the BV or short-sieve error can be inferred here.
