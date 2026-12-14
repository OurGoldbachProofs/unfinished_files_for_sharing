# R92b reproduction card: paths and a non-monomial weight

Run **py -3 -B round92/lead/iterate92.py** from the report root, with assertions enabled. This is a check of arithmetic identities and a finite signed input, not of Deligne's theorem, complexity, or any asymptotic constant.

## Path side

Take \(P(x,y)=x^3/y-y/x+2xy\) on the two tori. For every k from 1 to 6 and every listed p, the script counts integer paths of length \(2k\) starting and ending at the same node, taking exponents alternately from the phase matrix and its **negated transpose**. It records their histogram modulo p before inserting \(p^{-k}\). Independently it forms the row Gram matrix at each additive frequency in a collection of splitting fields and takes powers. All p frequencies agree in each field; the histogram is determined by Fourier inversion there, and the product of auxiliary primes exceeds the total number \(m^{12}\) of longest paths. Here are counts at the zero **accumulated exponent**, not the zero frequency.

| p | k=2 | k=4 | k=6 |
|---:|---:|---:|---:|
|5|140|18572|3726476|
|7|456|268360|314446644|
|11|2644|10014660|91513870084|
|13|4372|34911636|687385416592|
|17|11324|265773532|16589837176064|
|19|16948|607916708|60982107731044|

## Signed row

Use the same \(X=2^{21},p=257,\beta=0\) integer lists \(P,2f'\), old 3,968 even-quotient edges, denominator, characters and removal of both log factors as the [R92a card](triangle-card.md). Set \(m=p-1=256\), and use this **single** transformed matching mode:
\[
 s=2i+3j,\quad F(z)=z^3+2/z,\qquad
 w_s=\frac1m\sum_{z\in\mathbb F_p^\times}\chi^{m/2}(z)e_p(F(z))\chi^s(z).
\]
All 256 weights are nonzero (their reduction at the tested splitting prime is nonzero), and \(\|w\|_\infty\le1\) by averaging. The Laurent phase in [iteration §4](iteration.md) is \(c\rho x^3y^2+(x/y)^3+2y/x\), with three distinct mixed terms. The image of F has size 153. For each \(h=+2,-2\) the value of this signed observable on the given edges lies between
\[
                  861.307072605717\quad\text{and}\quad861.307072605718 .
\]
This is not a statement about the directed odd-quotient component or the integrated remainder.

As in R92a, each coefficient before grouping by F is an integer by joint character-ring invariance and has a unique signed lift, by the same magnitude bound. The extra modulation \(\chi^{m/2}(z)\) is exactly \(+1\) or \(-1\); the coefficients for z and \(-z\) coincide since \(2i+3j\) is even on these edges and \(\chi^{m/2}(-1)=1\). Group **after** lifting, using \(F(-z)=-F(z)\). The resulting 257-integer array, including zero slot, has SHA-256 b2a7a66cf5123954620558de01358515541eed438f3d24b97b54d565abb77296 (comma-separated signed decimals). The same cosine enclosures as in R92a give the stated interval.
