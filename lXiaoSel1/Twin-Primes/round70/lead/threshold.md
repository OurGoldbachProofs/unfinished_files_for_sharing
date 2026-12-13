# R70b · A nonzero lower-tail threshold

Use [asymmetry](asymmetry.md) and every parameter there. Fix \(0<r<1\) with \(1/r\notin\mathbb Z\) and let \(n=\lfloor1/r\rfloor\). For either sign,
\[
 \sup_S\Pr_d(F\le1-r)
       \sim \frac{n}{\lambda}\log\left(1+\frac A{cnr}\right).          \tag{1}
\]
The leading constant is \(n\) times the single-class constant with the budget enlarged by \(1/(nr)\), **not** obtained by paying the full entropy of n completely fixed classes independently.

### Upper bound

Fix \(\gamma>0\) small enough that \(1/(r-\gamma)<n+1\). By [loss-list, (3)](../../round69/lead/loss-list.md) we can use \(V=\ell\lambda^6\) at a tolerance \(\gamma/4\). As in its §4, a deficit of at least r means that the summed class masses drawn at the low primes are at least \(r-\gamma/4\). If none drawn has mass \(\ge r-\gamma\), the sum of the ordered pair products is at least \((r-\gamma/4)3\gamma/4\). This has probability \(O_\gamma((\log\lambda/\lambda)^2)\).

Let \(n_l\) count nonzero classes of mass \(\ge r-\gamma\) at l. Then \(n_l\le n\) and by [asymmetry (4)](asymmetry.md),
\[
                  (r-\gamma)\sum_l n_l\log l\le(A+o(1))\ell.
\]
A union bound costs \(\sum_l n_l/(l-1)+o(1/\lambda)\). Filling up to n classes at each prime in increasing order as in R68 bounds the limsup of \(\lambda\) times this cost by \(n\log(1+A/(cn(r-\gamma)))\). Let \(\gamma\downarrow0\).

### Matching construction

Choose integers J, t with \(r<t/J<1/n\). Split the label set \(\{1,\ldots,J\}\) into n disjoint groups of t labels each and an unused remainder. For \(0<\xi<A\), use all primes
\[
                         z<l\le(c+(A-\xi)J/(nt))\ell.                \tag{2}
\]
At the i-th prime rotate each group by i labels cyclically, **before** reading off the group assignments at that prime. For every label in group a at this step require \(q\equiv a\bmod l\), \(1\le a\le n\); for unused labels there is no constraint. Different labels are also required to occupy different fixed unit residues at one fixed auxiliary prime \(>J\) below z.

Each label defines a progression, and all these progressions are disjoint. The log modulus of each is \((A-\xi+o(1))\ell\): in a period of J successive primes exactly nt obligations apply to each label, and (2) has \(\log l=\lambda+O(1)\), with \(O(\ell/\lambda)\) primes. By elementary counting or Siegel–Walfisz each progression supplies at least \(Y/L^b\) admissible members for Y large. Take the same integer number of members from each so \(|S|\ge Y/L^b\), for example \(\lceil Y/(JL^b)\rceil\) from each; no distribution within these selections is needed.

For each pair \((l,a)\), let E be the event \(d\equiv-h/(Wa)\bmod l\). The specified \(t/J\) fraction of S then has no hits. We verify that for all but a conditional probability \(o(1)\), the other members cannot make up the deficit. Let \(S'\) consist of the remaining labels for this event, with all their selected q. The full model on these members is **at most** \((1-1/l)^{-1}\) times the model omitting l. Conditionally on E, the latter average over \(S'\) is \(1+o(1)\) in mean square, uniformly in these choices. Indeed \(|S'|\gg_{J,t} Y/L^b\); in the first- and second-moment comparisons of R68 §3 add the fixed nonzero class mod l, costing a factor \(O(l)\) after conditioning, and omit that prime in the other local factors. The moduli remain \(\exp(O(\ell^2))\) and their multiplicity is unchanged. The exponential bound (5) there with \(T=c\ell\) gives an upper second moment \(1+o(1)\), and the one-point calculation gives mean at least \(1-o(1)\). Thus the total model for S is at most \(1-t/J+o(1)\) in conditional probability. The event E has probability \((1+o(1))/(l-1)\), so R68 (3) transfers this to F with negligible conditional error. This proves the claim since \(t/J>r\).

At each prime the n chosen d residues are distinct. The sum of joint probabilities at different primes is \(O_{J,t}(\lambda^{-2})\) by fixed-coordinate uniformity. The union therefore yields the constant \(n\log(1+(A-\xi)J/(cnt))\). Let \(\xi\downarrow0\) and \(t/J\downarrow r\), proving (1).

### A boundary that this does not settle

At \(r=1/n,\ n\ge2\), the liminf and limsup of \(\lambda\) times the displayed supremum lie between
\[
              (n-1)\log(1+nA/((n-1)c)),\qquad n\log(1+A/c)
\]
by neighboring thresholds. The strict slack \(t/J>r\) is impossible with n groups here. We do **not** infer equality at those discontinuities. At \(r=1\) the obstruction is complete killing, so the separate argument of R68 applies.
