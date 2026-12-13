# Dyadic Mangoldt sum and prime extraction

**PASS for kernel replay and mathematical fidelity.** For each integer \(n\ge1\), the checked consumer gives primes \(p,q\) with \(p+q=n\) under the strict hypothesis
\[
\sum_{n/4<k\le n/2}\Lambda(k)\Lambda(n-k)>4\sqrt n\,(\log n)^2 .
\]
Lean's natural divisions give exactly these integer endpoints. The consumer first proves the implication for every finite subset of \(\{0,\ldots,n\}\) by nonnegativity of each summand. It then applies that theorem to the dyadic interval. The conclusion gives existence of a prime pair with sum \(n\). Membership of either prime in the selected subset is outside the conclusion. The displayed lower bound remains an analytic obligation. Consumer

I matched the built source byte for byte to the archived toolkit source at commit `b4716680af9967d35c43fd2c4a7c54ee5be62c5a` and recomputed its Git blob `5a74a4454cfd007e4de5814860c9030a663a94fa`. The source SHA-256 is `449428a3ed7c8bb50772c7bb72ffe2e4e25659aea5393d05cda0131a00d45ec2` and the consumer SHA-256 is `0000498e603beb256ad524809a215445eec994afe5fb4f477476e382f4b65c49`. The bound source proves the full-convolution inequality and its strict-threshold prime-pair corollary. Toolkit source

Both Lean 4.36.0 processes exited zero with `--trust=0` using local Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. Both source, object and build-log hashes matched. Each of the four targets reports exactly `propext`, `Classical.choice`, and `Quot.sound`. The official runner recorded `SUCCEEDED`, exit zero, with matching request and log hashes. This replay establishes the conditional extraction interface. The numerical exponent \(a\) remains unchanged. Verification · Official receipt · Frozen hashes
