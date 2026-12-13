# R3 red: preserving the rotated mixed terms while violating the sharp kernel constant

**Paper draft.** This supplements [the independent audit](kernel-audit.md) and [the original marginal construction](marginal-countermodel.md). Use the [sieve seat's rotated notation](../sieve/r3-kernel.md): the small label is now \(h\) and the row is \(q=m/h\). All inputs and candidate sets are the real integers and real primes. Only the **output** primality labels are changed. Thus this is a counterexample to a specified inference from partial data, NOT to the genuine arithmetic estimate, and NOT a result about how many twins exist.

## Claim

Set \(L=\log X,\ a=.175,\ \sigma=1/3200,\ n=m+2,\ X<m\le2X\). Write \(\mathcal H=(X^{.175},X^{.49}]\cap\mathbb P\). Fix a precision \(A>0\), a fixed even modulus \(W_0\), and partition the \(m\) interval into \(B=\lceil L^F\rceil\) equal real-length blocks, \(F>A+10\) fixed, \(M=X/B\). There are Boolean labels \(a^\#(m)\), differing from \(a_0(m)=1_{\mathbb P}(n)\) at \(O_{W_0,A}(X/L^2)\) points, with these properties:

1. No prime \(m\) changes. Every positive output \(n\) passes the presieve to \(Z=\exp(\sqrt L)\). Every changed \(m\) is \(X^\gamma\)-rough for some small fixed \(\gamma>0\). Consequently all \(d\mid m,\ 2\le d\le X^\gamma\) data are preserved pointwise on their supports.
2. In each block and each fixed class \(n\bmod W_0\), the **total count** and every count with the additional condition \(hd\mid m,\ h\in\mathcal H,\ 1\le d\le X^{.005}\) are exactly preserved. The latter assertions include the \(h\)-only progressions. They do not claim preservation for arbitrary moduli up to \(X^{.495}\).
3. Define \(\Lambda^\#(n)=\Lambda(n)+\log n\,(a^\#(n-2)-a_0(n-2))\) on this interval. Proper prime powers are unchanged. In each block of **rows** \(Q<q\le2Q,\ Y=X/Q\) from the kernel note, set \(A_q^\#=\sum_{h\in\mathcal H(q)}\Lambda^\#(qh+2)\). Then, uniformly for both all integer rows \(\mathcal Z\) and the rough rows \(\mathcal R\),
\[
 \left|\sum_{q\in\mathcal U} T(q)(A_q^\#-A_q)\right|+
 \left|\sum_{q\in\mathcal U} M_q(A_q^\#-A_q)\right|
 \ll_{W_0,A} QY^2/L^A\quad(\mathcal U=\mathcal Z,\mathcal R).
 \tag{1}
\]
The \(T(q)^2,M_q^2\) terms are untouched. One can also retain the crude orders \(K^\#(\mathcal R)\ll QY^2/L^3,\ K^\#(\mathcal Z)\ll QY^2/L^2\).
4. Nevertheless at least one of the rotated blocks in the positive exponent range \(X^{.81}/2\le Q\le 2X^{.82}\) violates the sharp (K) with these labels. The comparison is with the **same** model, intervals and denominators.

The construction is scale-dependent. It makes no claim of polynomial-time generation or consistency with the identities of the genuine von Mangoldt function.

## A. Primary change: transfer inside each small-label progression

Use primary labels \(h\in\mathcal P=(X^{.18},X^{.19}]\cap\mathbb P\). Let
\(H_h=\#\{t\ {\rm prime}:X<ht\le2X\}\sim X/(h\log(X/h))\) uniformly. Each fixed admissible class \(b\bmod W_0\) has \(\gcd(b(b-2),W_0)=1\); write \(J>0\) for their number. For all good \(h\) (defined below) and every block and admissible class we add and remove the same number
\[
 c_h=\lceil 6 H_h/(JLB)\rceil \ \le\ 8M/(JhL^2)
\]
eventually. Add at \(m=ht\) with \(t\) a true prime \(>X^{.81}\), \(n\) composite but free of all prime divisors up to \(Z\), not a prime power. Remove at true prime \(n\) with \(h\mid m\), satisfying
\[
 X^{.005}<P^-(m)\le X^{.03},\quad
 h^2\nmid m,\qquad
 p\nmid m\quad\big(p\in\mathcal H,\ p\le X^{.20},\ p\ne h\big).
 \tag{2}
\]
The corresponding removed row \(q=m/h\) is rough at \(X^\sigma\) but not at \(X^{.175}\). In particular it is not a true prime row. The restrictions in (2) ensure unique ownership by \(h\).

**Additions.** Uniformly for **all** labels \(h\in\mathcal H\) the pool in the block and class satisfies
\[
 \#\{t\ {\rm prime}:m=ht,\ n\equiv b\bmod W_0,\ n\text{ composite},\
      P^-(n)>Z,\ n\text{ not a prime power}\}
 \gg_{W_0} M/(h L^{3/2}). \tag{3}
\]
This is the prime-variable lower sieve in §2 of [the prior construction](marginal-countermodel.md), now with \(X/h\ge X^{.51}\). Namely \(t\equiv (b-2)/h\bmod W_0\) is reduced and BV on \(t\) with cut \(Z\), depth \((\lfloor Z\rfloor+1)^3\) and density \(1/\phi(d)\) away from \(W_0\) yields the stated order. For \(n\) prime an upper sieve with \(z=X^{.025}, D=z^3\) gives \(O(M/(hL^2))\). The global count \(O(\sqrt X L)\) of higher prime powers is negligible even at the shortest row here. These comparisons are uniform for any fixed \(F\), by taking enough log savings in BV. The large prime \(t>X^{.51}\) cannot be a second small label; pools for distinct \(h\) are disjoint.

**Removals.** For a fixed admissible class, the fixed-modulus correction for the roughness product is particularly simple: with the reduced class fixed and \(m\) a unit there,
\[
 \frac1{\phi(W_0)}\prod_{\substack{p\le X^\delta\\p\nmid W_0}}
           \left(1-\frac1{p-1}\right)
 \sim\frac{S e^{-\gamma_E}}{J\delta L}, \qquad
 S=2\prod_{p>2}(1-(p-1)^{-2}).
 \tag{4}
\]
Indeed \(J/\phi(W_0)=\prod_{2<p\mid W_0}(p-2)/(p-1)\), and the remaining product has the usual Mertens normalization. For \(n\) prime with \(h\mid m\) and \(n\equiv b\bmod W_0\) the mass before sifting is the block prime count divided by \((h-1)\phi(W_0)\). Apply the ordinary lower sieve for \(P^-(m)>X^{.005}\) at depth \(X^{.05}\) (\(s\to10\)). Subtract by the upper sieve at the same depth every extra \(p\mid m\) from the forbidden label window in (2), and the upper sieve for \(P^-(m)>X^{.03}\) at depth \(X^{.09}\) (\(s\to3\)). The main coefficient in units \(M/(J hL^2)\) is bounded below, up to \(o(1)\), by
\[
 \frac{S e^{-\gamma_E}}{.005}
 \left[f(10)-F_{\rm lin}(10)\log(.20/.175)-\tfrac16 F_{\rm lin}(3)\right] > 45.
\]
For the last inequality use \(f(10)\ge f(3)=2e^{\gamma_E}\log2/3,\ F_{\rm lin}(10)\le F_{\rm lin}(3)=2e^{\gamma_E}/3,\ S\ge1\). Removing \(h^2\mid m\) costs at most \(M/h^2+1=o(M/(hL^2))\).

Every remainder above is controlled in sum over \(h\) by ordinary maximal-residue BV: the moduli \(W_0hpd\) are at most \(W_0X^{.19+.20+.05}\), or \(W_0hd\) at most \(W_0X^{.19+.09}\); the small sieve factors are disjoint from the label windows and interchange of \(h,p\) gives at most multiplicity 2. Standard linear sieve coefficients are bounded in modulus by 1. By giving BV any sufficiently high fixed exponent, the sum of the reciprocal weights \(1/h\) of labels failing the lower supply \(8M/(JhL^2)\) in any block or class is \(o(1)\), as in §3 of the prior construction. Leave those bad \(h\)'s untouched. Select the removals before selecting the additions. One can use the same \(f,F_{\rm lin}\) and BV references as in the [prior note](marginal-countermodel.md); all depths are on the short side of the ordinary square-root boundary.

## B. Secondary compensation for every remaining medium label

A removed \(m\) in (2) may have extra *distinct* labels \(h'\in\mathcal H,\ h'>X^{.20}\). For each such label add one new composite output at \(m'=h't\) from the pool (3) for the **same block, same \(b\)**. Each new \(t\) is prime \(>X^{.51}\), so there is no further label to repair. Multiplicity of \(h'\) in the original integer matters only once for the condition \(h'\mid m\). All new and removed points carrying any label have no prime factor \(\le X^{.005}\) in \(m\), so counts at \(h'd\) with \(2\le d\le X^{.005}\) are already preserved pointwise on those supports.

The number required in any secondary pool is \(O(M/(h'L^2))\): bound all removed \(m=h'v\) in that block by sieving the two linear forms \(v,h'v+2\) on an interval of length \(M/h'\), requiring roughness of \(v\) at \(X^{.005}\) and primality of the output. For example use the dimension-two elementary Selberg square in [the kernel proof, §6](../sieve/r3-kernel.md), on primes \(\ge5\) up to \(X^{.005/8}\) with square index bound \(X^{.005}\). The two roots are distinct and \(h'\) exceeds this cutoff. The endpoint error \(O(X^{.03})\) is negligible compared with \(M/(h'L^2)\). Thus (3) suffices uniformly. No primary and secondary pool collides.

## C. Restoring the total with unlabelled removals

For every secondary addition delete one true output in its block and class with **no** label \(h\in\mathcal H\), \(X^\gamma<P^-(m)\le X^{.03}\). This avoids changing any other data above and ensures the deleted \(m\) is composite. The number needed per block is \(O(M/L^2)\): the primary counts sum to this order and any \(m\le2X\) has at most 5 distinct labels, since \(6(.175)>1\).

Here is a quantitative supply proof. Among primes \(n\) in the block and class with \(P^-(m)>X^\gamma\), let \(k\le5\) count distinct \(\mathcal H\)-labels of \(m\). Pointwise
\[
 1_{k=0}\ \ge\ 1-k+\tfrac25\binom{k}{2}.
\]
In the positive pair term keep just unordered distinct pairs with both exponents in \((.175,.245]\), or the first in \((.175,.22]\) and the second in \((.245,.27]\). Their products are at most \(X^{.49}\). For the three terms apply lower, upper and lower linear sieves at \(X^\gamma\) and depth \(X^{.005}\), with fixed \(\gamma\le1/3200\). All moduli are \(W_0\) times a label product of size at most \(X^{.49}\) times a small sieve divisor of size at most \(X^{.005}\). Factors are identifiable, giving bounded multiplicity, so ordinary BV gives arbitrary log savings including the block endpoints. The density of each additional prime label is \(1/(h-1)\). Mertens and (4) show that the resulting lower bound, in units \(S e^{-\gamma_E} M/(J\gamma L^2)\), is at least
\[
 f(16)\left[1+\tfrac25\Big(\tfrac12\log^2(.245/.175)
                 +\log(.22/.175)\log(.27/.245)\Big)\right]
       -F_{\rm lin}(16)\log(.49/.175)+o(1)>.0018
\]
eventually. Indeed with both sieve functions replaced by 1 the expression is \(0.001917338\ldots\); their individual differences from 1 are bounded by \(2e^{\gamma_E}/(16\cdot15!)\) as in [the kernel audit](kernel-audit.md). The logarithms can be checked by \(2\sum_{j=0}^{n}v^{2j+1}/(2j+1)\) for \(\log x,\ v=(x-1)/(x+1)\) with remainder at most \(2|v|^{2n+3}/((2n+3)(1-v^2))\); \(n=24\) suffices.

The portion with \(P^-(m)>X^{.03}\) costs \(O_{W_0}(M/L^2)\) independently of \(\gamma\) by ordinary upper sieve at depth \(X^{.09}\). Thus a sufficiently small fixed \(\gamma\) supplies the deletions, since the positive coefficient grows as \(1/\gamma\). No assumption that the unlabelled primes \(m\) are rare is needed. All changes are in this way on composite \(m\). This finishes properties 1 and 2.

## D. Mixed terms and the level of the error

Each occurrence of a deleted label \(h\) has been paired with an addition at that same label in the same block. The complementary rows \(q=m/h,\ q'=m'/h\) are both \(X^{.005}\)-rough. Thus both have \(C_w=S_w\) and belong to \(\mathcal R\). Unlabelled cleanup does not affect rows. For a fixed dyadic \(Q\), only \(h\in(Y/2,2Y]\) are relevant to any pair touching this row block. In each such label the number of changed occurrences in one block is \(O(M/(hL^2))\). For any given \(h\), at most two blocks cross one of the dyadic boundaries \(Qh,2Qh\); their total changes over all relevant labels are \(O(X/(BL^2))\), using even the coarse reciprocal sum \(O(1)\). Their cost in the first mixed term is \(O(XY/(BL^2))\) since \(T\ll Y/L\).

In the other blocks both rows of an included pair are in the same dyad, \(|q-q'|\ll Q/B\), and their logs of \(n\) differ by \(O(1/B)\). Moving the two endpoints of the clipped interval defining \(T\) costs \(O(Y/B+1)\) even by integer counts. There are \(O(X/L^2)\) changed label occurrences in total. Hence their cost is \(O(XY/(BL)+X/L)\), and (1) follows since \(XY=QY^2\), \(Y\gg X^{.175}\), and \(F>A+10\). For the second term use the actual model identity \(M_q=S_wT(q)+O_C(Y/L^C)\) at the affected rows, with \(C>A+4\). This proof matches the mixed terms after summation; it does not match every individual \(A_q\).

## E. Retaining the order bounds

For each pool in (3) choose the required additions uniformly without replacement, independently across disjoint pools. Their sizes are fixed after selecting the primary removals. The chance for any individual pool point to be used is \(O(L^{-1/2})\). For fixed **prime** \(q\sim Q\), the number of prime labels \(h\in\mathcal H(q)\) with \(P^-(qh+2)>Z\) is \(O(Y/L^{3/2})\) by the same one-dimensional upper sieve on \(h\), uniformly in \(q\), now at scale \(Y\gg X^{.175}\). Different possible \(h\)'s for this \(q\) use independent pools, one point per pool. The expected number of additions in that row is \(O(Y/L^2)\); the elementary exponential moment bound for independent indicators gives a probability at most \(\exp(-cY/L^2)\) of exceeding a sufficiently large constant times \(Y/L^2\). Since \(Y\gg X^{.175}\), the union bound over at most \(2X\) rows proves the existence of choices with all these caps at once. Unlabelled cleanup can then be made deterministically.

Only prime rows receive additions. On them \(A_q\ll Y/L\) already by the uniform upper sieve at cutoff \(X^{.02}\), depth \(X^{.06}\) on \(h\); for \(q>X^{.51}\) prime the proper prime powers cost \(O(L^3)\) in a single row because a base \(v\le\sqrt{2X+2}<q\) with \(v^r\equiv2\bmod q\) has at most \(r\) choices for each \(r\ge2\). Thus \(A_q^\#\ll Y/L\) for those rows. There are \(O(Q/L)\) such prime rows in each dyad. All other rows can only decrease in nonnegative weights. It follows that the increase in either kernel is \(O(QY^2/L^3)\), preserving both of the [unconditional orders](../sieve/r3-kernel.md). This does not preserve an arbitrary explicit upper-sieve coefficient or a joint arithmetic identity.

## F. Why the sharp coefficient fails

Let \(\mathfrak Q\) be the dyads \(X^{.81}/2\le Q\le 2X^{.82}\). Every primary addition is in a **prime** complementary row in these dyads. No deletion carrying a label hits a prime row, because its cofactor has a prime \(\le X^{.03}\). No secondary addition is needed for the lower bound. By Mertens and PNT,
\[
 I=\int_{.18}^{.19}\frac{du}{u(1-u)}
   =\log\frac{.19\cdot.82}{.81\cdot.18}>.066,
 \qquad \sum_{h\in\mathcal P}H_h=(I+o(1))X/L.
\]
Bad labels have reciprocal mass \(o(1)\). Consequently the sum of \(A_q^\#\) over prime rows in these dyads is at least \((6I+o(1))X/L\). The sum of \(M_q\) over the same prime rows is at most \((SI+o(1))X/L\): any contributing small label lies between \(X^{.18}/4\) and \(4X^{.19}\), whose extra endpoint windows have reciprocal-prime mass \(o(1)\), and the model estimate in §D applies. The excess is at least \(((6-S)I+o(1))X/L>(.26+o(1))X/L\).

If (K) held on all those dyads, (1), the model-square identity and the true rough mixed-term estimates give \(V_Q^\#\le .0001 QY^2/L^3\) for large \(X\), just as in [the audit](kernel-audit.md). The diagonal remains negligible by \(\Lambda^\#(n)\le\log n\). Cauchy on the prime rows only, using \(\#\{q\sim Q:q\text{ prime}\}\le5Q/L\) and fewer than \(2L\) blocks, bounds the same excess in absolute value by \(2\sqrt{5\cdot.0001}\,X/L<.045X/L\), a contradiction. This proves the claim.

**Decision.** Deterministic row length, the local presieve, the specific single-label marginals through \(hd\), and even the crude kernel order do not force the sharp (K). A genuine two-label estimate exploiting the actual von Mangoldt outputs, or a new one-sided input for the selected rows, is still essential. A scheme using the full BV data for other moduli beyond those stated, true prime identities, or a sharper upper-sieve coefficient is not tested by this construction.
