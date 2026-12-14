# R97c · A least-prime signed quotient, with exact semiprime cancellation

**Scope.** Fixed \(h=2,-2\) separately, under the cited inputs. Only the M (Maynard) distribution branch is used. This is a replacement test; none of the comparisons proves that the remaining signed test is small. All brackets are those of [R97a](signed.md), so the other argument is always the **true prime** \(n+h\).

## 1. Two different logarithms

Let \(c=.01,\ e=.02,\ x=\log_X P^-(n),\ p=P^-(n),\ m=n/p\), and write \(D_2(t)=4t(1-t)\). Use x to select \(I=(c,e]\) but \(\xi=\log_n p\) in the actual weight. Define
\[
 C_X=[1_{x\in I} D_2(\xi)F(m)],\qquad
 Z_X=[1_{x\in I}\{F(n)-D_2(\xi)F(m)\}]=G_c-G_e-C_X.
\]
Every semiprime n in this band vanishes **pointwise** in Z: m is prime, \(F(m)=1,\ F(n)=D_2(\xi)\). There are no prime n in I. We prove
\[
 .14932180 <\liminf C_X\le\limsup C_X<.16092642,\qquad
 \limsup Z_X<-.03172774.                                                \tag{1}
\]
In particular the signed lower-band discrepancy on true inputs with **at least three prime factors** has nonzero mass. This need not be odd order. On the [expanded Boolean table](../repository/wide.md), \(C_X^A\to.08,\ Z_X^A=0\) eventually for the second identity. In fact all its active rows in I are semiprimes; on the old [R96e](../../round96/lead/interpolate.md) table no row in I is active.

## 2. Two-sided transfer with the actual least mark

For each prime \(p\in(X^c,X^e]\) now denote \(x=\log_X p\), \(W=X/p\), \(a=\log_W p=x/(1-x)\), \(U=1/(2a)\), \(\sigma_p=((p-1)(1-x))^{-1}\). Let
\[
 T_p=[1_{p\mid n,\ P^-(n/p)>p}F(n/p)].
\]
The row estimate needed here is
\[
 \sum_{p}\left(|T_p-(4-8a)\sigma_p|-9.52a\sigma_p\right)_+=o(1).        \tag{2}
\]
This is a bound on the **sum of excesses**, not a pointwise asymptotic at a prescribed p. The signed part of [R96-L4 §2](../../round96/literature/right-min.md) is used in **both** directions, at the true p cutoff, with the following simpler level and error check. No upper estimate for \(F_+\) or separate absolute negative allowance is used.

Expand \(F(m)\) over squarefree \(d\mid m\) with all primes \(>p\), retaining \(d=1\). Write \(r=(1-x)/2-\log_Xd\); for \(r>0\) sieve \(m/d\) through p at any fixed exponent level \(z<r\). At fixed margins and on sufficiently fine p and d cells, take Maynard's first modulus to be p and second modulus \(dj\), j odd squarefree with prime factors \(\le p\), \(j\le X^z\). For the two modulus exponents \(x,w\), we have \(w<(1-x)/2\); therefore
\[
 x+2w<1,\quad 12x+7w<3.5+8.5x<4,\quad 20x+19w<9.5+10.5x<10.
\]
These are exactly the strict hypotheses (1.3)–(1.5) of [Maynard I v2, Theorem 1.1 p.3](https://arxiv.org/pdf/2006.06572v2#page=3). Use its **sum of absolute errors** at the two endpoints for residue h. Once p is given, d and j are recovered uniquely from the factors of \(dj\) above and below p. Exclude \(p\mid j\) when making this separation; the actual cases \(p^2\mid n\) are negligible, and omitting p from the sieving product costs \(1+O(1/p)\) on each model row. Thus the absolute discrepancy remains summable even after arbitrary row selection. Equivalently, the lower and upper sums can use the same actual d and p family with separate sign choices.

Here and in (2) one first fixes interior cutoffs. The fixed product boxes, the \(\log_m d\) replacement by \(\log_W d\), and the \(r\) edge tending to zero use [R96-L4 §2](../../round96/literature/right-min.md)'s integer cover. In detail the remaining integer \(m/d\) has length at least a constant times \(\sqrt W\) for all contributing d; up to \(W^{.249}\) take two local roots through the rough bound p and one beyond it, with the exceptions at prime divisors of pd. The resulting price is \(O(\sigma_p/(a\phi(d)))\) by that cover, uniformly since \(.249-a>.22\); the exceptions have bounded effect. It suffices for all vanishing fixed strips, including the possible \(d>\sqrt W\) and prime ties. One can bracket variable p cutoffs on a fixed narrow x-cell, using the opposite direction when a sign reverses, and refine after the X limit. Exclude the coincident d-prime strips before fixing the common j cutoff, or keep the exact split at p in the absolute remainder. The level z tends to r from below after taking the fixed-box limits. Replacing \(>\) by \(\ge\) at p in the original samples costs \(o(1)\) by \(\sum_{p>X^c}X/p^2\) and bounded multiplicities. This explains both the strict least condition and why no prime in a noncoprime modulus is being assigned a spurious main term.

For the normalized calculation put \(u=\log_p d,\ t=U-u=r/x\). The common factor per d after dividing by \(\sigma_p\) is \(1/(a\phi(d))\): the product across odd primes up to p contributes \(\mathfrak S_2 e^{-\gamma}/\log p\) before cancelling H and extracting \(e^{-\gamma}\). Thus the baseline is
\[
 \frac{e^{-\gamma}}a\int_{0^-}^U(1-2au)^2\,d\rho(u)
   =4-8a+4ae^{-\gamma}J(U),\quad
 J(U)=2\int_U^\infty(t-U)\rho(t)\,dt
\]
as in [LD32 §3](../../round95/long-divisors/coarse.md), with Dickman's function \(\rho\). The unweighted and signed limiting d densities away from 1 are respectively \(\omega(u)\) and \(\rho'(u)\), with Buchstab's \(\omega\). Hence **each** d sign has density \(\le1\) everywhere on \(u\ge1\) and \(\le.29\) for \(u\ge5\): use \(\omega\le.57\) for \(u\ge2\) as in [witness-credit §3](../../community/batch30/witness-credit.md), and \(|\rho'|\le\rho(4)/5\le1/120\) there for \(u\ge5\). The unit atom is separate.

Use the linear sieve with ratio t. For \(0<t\le1\) use zero lower and sieve only to the square root of the level for the upper bound. In the common normalization the two nonnegative directional errors about \(e^{-\gamma}\) sum to \(2g(t)\), where \(g(t)=1/t\) for \(t\le1\), \(g(t)=\rho(t-1)/t\) otherwise; see [R96-L3 §3](../../round96/literature/staircase.md). In the upper estimate the positive d sign takes the upper error, the negative d sign the lower; in the lower estimate they swap. In either direction one uses the maximum of the two d densities **once**, times their two different error costs summed. The weight is \(4a^2t^2\). Therefore the error coefficient in units of \(\sigma_p\), apart from the center correction, is at most
\[
 8a\left(U^2 g(U)+.29\int_0^\infty t^2g(t)\,dt
                   +\int_{19}^\infty t^2g(t)\,dt\right).
\]
Indeed \(U\in[24.5,49.5]\). The full integral is \(1/2+2e^\gamma<4.1\) by the first two Dickman moments. The atom, the last integral and \(J(U)\) each cost \(<10^{-12}\) by \(\rho(y)\le1/\lfloor y\rfloor!\). Thus \(8(.29)(4.1)=9.512\) leaves room for all tails and the nonnegative center correction. The elementary \(e^\gamma<1.8\) suffices. Testing separately the p rows with positive upper and positive lower excess gives (2); fixed mesh errors are uniform in this selection, since \(\sum_p\sigma_p=O(1)\).

## 3. Integrated pressure and replacement cost

The same integer cover summed absolutely over the rough d-lists gives \(\sum_p[1_{p\mid n,\ P^-(n/p)>p}|F(n/p)|]=O(1)\); the harmonic mass of d is bounded with the fixed positive cut. We may therefore replace \(D_2(\xi)\) by \(D_2(x)\) **in estimating C**, not in the definition of the cancelled row. Mertens and (2) give
\[
 .16-70.08J_0\ \le\liminf C_X\le\limsup C_X\le .16+6.08J_0,
 \quad J_0=\int_c^e\frac{x}{1-x}dx=\log(.99/.98)-.01.
\]
In fact \(D_2(x)d\sigma=4dx\); the two prices are \(4-17.52a\) and \(4+1.52a\) before this integration. With the M branch of [R96-L3 (1)](../../round96/literature/staircase.md) at \(V=100,50\),
\[
 \limsup(G_c-G_e)\le.08+.003040092009+.034553971768+10^{-12}.
\]
This proves (1) including the sign. No independence of the three sums is assumed.

For the particular replacement \(\Sigma^\circ=\Sigma_W-C_X\), one needs the **upper**, not the lower, endpoint for C. Thus
\[
 \liminf(3B_X+\Sigma^\circ)>.63299714.
\]
One can also omit [R97b](branch.md)'s disjoint middle band in this new statistic, obtaining \(>.63635146\) instead. In either case the open target is an upper bound for the **modified** signed statistic, not a free increase to the old bound. The expression on I is exactly Z. Alternatively if one simply omits the entire low band, direct calibration at \(G_e\) is available and one should not charge Z twice.

The magnitude of \(C_X\) does not come from the separate upper estimate on positive quotients or from [batch 33](../../community/batch33/center.md). L4's sieve mechanism is reused for the **signed** quotient, changing the cutoff, simplifying the level and taking both sides. Batch 33's linear ramp is on the **output** \(n+h\) over input semiprimes; here the quadratic ramp on \(m=n/p\) keeps output primality untouched. No other price on the replaced low interval is stacked. See [quotient97.py](quotient97.py) for the rational constants and a finite cancellation check.
