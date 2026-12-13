# Finite arithmetic checks for the distinct-slope note

Run `py -3 -I -B check_joint.py` in this directory. The captured standard output is check_joint.json. The script exits 0 on the saved run.

The exact rational tests use 2,917 choices of a prime, the residue of the target (zero or one) and two slope residues. They check the root count and the local correction in §5 of [the paper](joint.md). The zero target residue admits only unit slopes. A nonzero target can be scaled to one for this check. Further rational assertions check the Selberg diagonalization, the expectation after changing the Bernoulli probabilities and the prime-support equality.

For $N=256,514,1090,1778,2050,4096$ the finite parameters are $a=1/20$, $\rho=1/5$, $B_0=0$. The latter choice is solely for checking algebra at small integers. The common positive scaling by $1/S$ is omitted. The 85-digit decimal checks use the actual log profile and compare centered sums, direct ordered distinct-slope products and Gram expansion minus the diagonal. They cover 44 common-prime rows and 265,428 ordered pairs, once for each of the three bilinear forms. The largest observed absolute discrepancy was $5.7\cdot10^{-80}$ under the stated finite convention. Decimal arithmetic here is a consistency check only.

These tests do not check a limiting estimate or the existence or nonexistence of any missed even integer. The growing-order result in [the second paper](common-prime.md) is a separate analytic deduction.

The final support remark of the frozen first paper should be read with all primes **at most** $R$ excluded, including a possible integer prime cutoff. The surrogate comparison there uses exactly $U$ as defined and does not rely on this informal remark.
