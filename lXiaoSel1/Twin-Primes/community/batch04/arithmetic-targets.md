# Two open questions on the parity of rough neighbours

**Local exploration only.** Both statements concern true integers at distance 2. They are not known here, have no submitted proof, and are not ordinary proved-task candidates.

## Common sample

Fix a nonnegative smooth V supported in a compact subset of \((1,2)\), of integral one. Let integer X grow. Keep each ordered pair \(m,n=m+2\) for which **both** least prime factors exceed \(X^{53/200}\). Give it weight \(V(m/X)\). For a statistic on such pairs write \(\mathbb E_X\) for the weighted average with the observed total weight as denominator. This denominator is eventually positive by [the paper estimate](rough-neighbours.md); do not replace it by a model or by a prime-conditioned sample. Write \(\Omega(j)\) for the number of prime factors counted with multiplicity, \(s(j)=(-1)^{\Omega(j)}\).

## EQ · Joint parity on the two ends

For each fixed V as above, can one prove
\[
 \limsup_{X\to\infty}\mathbb P_X(\Omega(m)\equiv\Omega(n)\pmod 2)\ge .496?
\]
Equivalently \(\limsup \mathbb E_X\,s(m)s(n)\ge-.008\). This asks for an unbounded sequence, not a claim at each finite X.

**Attack.** Keep both roughness tests. On each genuine two- or three-prime input rectangle, expose one factor below \(X^{.4}\) where available and keep the parity on its cofactor. The arithmetic relation after exposing one prime in each coordinate is a determinant at difference 2, not a model of independent factors. Another exact route from [CH](finite-interfaces.md#ch--rigidity-and-gap-for-a-shifted-character-average) is to colour each endpoint by \(\epsilon(j)=(-1)^{\Omega_1(j)}\), counting only prime factors congruent to 1 modulo 3 with multiplicity. On these edges \(s(m)=-\epsilon(m),\ s(n)=\epsilon(n)\), so the target is a positive proportion of colour changes. Open the signed contribution by large-factor residues **before** estimating the absolute values. The finite character contraction applies only to a uniform auxiliary residue average and excludes the orientation characters; one must prove a quantitative estimate for any discrepancy from that auxiliary average.

**Useful progress.** Provide a signed lower estimate in H units on a fixed positive-width pair of exponent regions, together with a partition showing exactly which other signs remain and their allowable loss. A genuine lower estimate for two semiprimes with one fixed positive-width least-factor range on each side would cover an equal-parity cell. It is not by itself the required normalized bound. An unrestricted or log-averaged Liouville correlation without the two fixed-power cutoffs is not an estimate for this question.

## OE · Odd endpoint balance on the same edges

For each fixed V as above, can one prove
\[
 \liminf_{X\to\infty}
       \mathbb E_X\frac{1_{\Omega(m)\ {\rm odd}}+1_{\Omega(n)\ {\rm odd}}}{2}
       \ \ge .496?
\]
Equivalently \(\limsup\mathbb E_X(s(m)+s(n))/2\le .008\). The denominator for counting endpoints is twice the total edge weight.

**Attack.** In the same mod-3 colours, the requirement is
\(\liminf\mathbb E_X(\epsilon(m)-\epsilon(n))\ge-.016\). It is an imbalance of the two oriented changes, not a lower bound for their sum. A different route is to upper-bound the proportion of endpoints that are semiprimes by .504. Every retained composite is a product of two or three primes; expose the smaller prime of the two-prime input and retain the true opposite rough endpoint. Aim for a comparison against the **same measured population**, saving a signed term by pairing the two orientations before discarding the remaining factors. The [R22 comparison](../../round22/lead/combined.md) illustrates shared corrections on a different union of inputs. Its absolute bound cannot simply be inserted into this ratio.

**Useful progress.** An upper bound with a strict saving for a single band of genuine semiprime inputs and both orientations, retaining its corresponding lower denominator cost and a budget for the remaining bands. A result on a single subsequence only helps if the good scales are proved to meet those of EQ. Do not count a vice versa shift as an identical copy unless the two normalized terms are actually interchangeable.

## Why these are two separate tasks

Each target can hold without the other at the level of finite tables: if every edge has opposite parities then the odd fraction is \(1/2\) while the equality fraction is zero. If every edge is even-even the equality fraction is one and no endpoint is odd. The two inequalities refer to different observations. They do not require a new estimate for a list of many thresholds.

The joint implication is [rough-neighbours §6](rough-neighbours.md). With equality fraction A and odd endpoint fraction B on one table, the odd-odd fraction is \((A+2B-1)/2\). Thus the two estimates give at least \(.244-o(1)\) odd-odd on unbounded scales. In the normalization \(H=2\prod_{p>2}(1-(p-1)^{-2})X/\log^2 X\), the actual denominator exceeds \(2.61317H\) eventually. Each orientation containing a genuine triple costs under \(.318693H\). Hence the weighted normalized twin count would exceed .000227 on that sequence. This would be a proof of infinitely many twin primes, but **neither requested arithmetic estimate has been established**. EQ and OE are unlike [the earlier PB](../batch01/targets.md), where one endpoint must already be prime.

As a diagnostic only, ordinary exponent masses put odd endpoints at \(1+c_3\) and even at \(c_2\); multiplying independent masses would give \(B\approx .5183,\ A\approx .5007\). These are not bounds on shifted integers. The small integer check uses a sharp window, not the smooth V here. At \(X=8192\) it found only 266 equal edges out of 585, so a stronger claim for every finite sharp window is false. The checks test signs, weak endpoints and repeated factors, not eventual estimates.
