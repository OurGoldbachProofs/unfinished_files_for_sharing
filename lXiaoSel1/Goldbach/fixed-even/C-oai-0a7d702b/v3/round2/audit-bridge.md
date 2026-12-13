RIGOROUS_PARTIAL_RESULT

# Audit 75. Signed criterion on the reflected prime sequence

12 December 2026. Independent paper review by synthesis_audit. All six inputs of audit 75 matched their SHA-256 bindings. The assignment hashes to `82772e0992ef4c4abe3df39f9b198e37f4649c701f859b0b0fd4bd588d809b7d`, the [reviewed proof](bridge.md) to `9233e3bc9aebf60f21faf015793da78815393334c5ef88f4f845f6977f007ca5` and [the marking rule](bridge-price.py) to `096118aba1a2f054d8c1ab44974d0263446b34dd15dd003b3de5f56eb5b8f121`.

**PASS as a sufficient criterion at each sufficiently large even integer.** The stated constants use the separately checked numerical enclosures as inputs. I checked their use, including the lower floor and their directions, and did not enumerate the entire grid. Mathematical inputs include the stated preprint estimates of [Karalis–Cleveland, Propositions 5.3 and 7.1](https://zenodo.org/records/24956994/files/A-prime-plus-a-product-of-two-or-three-large-primes.pdf#page=18), [Assing–Blomer–Li, Theorem 2.3](https://arxiv.org/pdf/2005.13915v1#page=4) and the sieve results in the linked deductions. This review assumes these external results as stated. No GRH, adaptive cap, compensator or assertion about a prime-free model enters this proof.

## 1. Sign test before discarding anything

Put $P=\{p\in I:p\text{ prime}\}$, $U=\{n\in I:P^-(n)<z\}$ and $C=I\setminus(P\cup U)$ on integer indices. Write $h=H-G$. On $P$ one has $H=1$ and $G=0$. An exact identity is
\[
 \sum_P a+\sum_U wh=\sum_P b+\sum_I wH-\sum_I wG-\sum_C wh .
\]
This fixes both signs. The required global estimate on $\sum_I wG$ is an **upper** estimate. On $C$ the inequality $-wh=bh-ah\ge bh-ah_+$ is one-sided and uses $a\ge0$. On $U$ a deficit in the marked discrepancy increases the witness, since
\[
 \mathcal M_{\rm new}=\sum_U wH-\sum_U wG .
\]
There is no use of $\Lambda=1$ on $U$.

For $w=a-b$ with both sequences divided by the same $S(N)$, [the absolute Type I estimate and the prime-index model estimate](../scout/ford-window.md) apply. The coefficient of $1_{d\mid n}$ in $H$ has modulus at most two and depends only on $d$ and the chosen cutoffs. For reduced classes the prime and model main terms before normalization are $x/(2\phi(d))$. The prime-power error per modulus $O(\sqrt x L^2)$ is affordable through $D=x^{1/2-\varepsilon}$. On nonreduced classes the prime term vanishes and the surviving model moduli have harmonic cost $O(L^2/y)$ with $y=\exp(L^{1/10})$. On prime indices the sieve model has its additional residue factors at primes dividing $N$, which cancel with $S(N)$ up to a vanishing tail. Thus $\sum_I wH=o_\varepsilon(\Pi)$ and $\sum_P b\sim\Pi$.

No squarefreeness of $n$ was needed here. If $p=P^-(n)<z$ then pairing $d,pd$ for $p\nmid d$ cancels the terms with $d\le D/p$ even when $p^2\mid n$. The factor $d_+$ and its triple multiplier are unchanged, and higher powers of $p$ in the divisor have zero coefficient. The residual interval for $d$ is $(D/p,D]$. This verifies compatibility with the old signed sum including endpoint conventions. It gives no corresponding reduction for $G$.

## 2. Squarefree part and the two floors

Choose $0<\varepsilon<10^{-5}$ and then decrease it if needed. Both floors have $\nu-2\varepsilon>.148>1/7$. On $C$, every marked cofactor has no prime below $x^{.0135}$, so $\Lambda=1$ exactly. There are at most six prime factors with multiplicity, $|H|\le128$ and $0\le G\le(3/2)\binom63=30$. The cost of a repeated factor here is $O(xL\sum_{j\ge z} j^{-2})=o_\varepsilon(\Pi)$. A prime factor $\ge z$ dividing $N$ costs $o_\varepsilon(\Pi)$ by counting its multiples and summing over the bounded number of such primes. These two deletions apply only on $C$.

Use $t_i=\log p_i/\log n$ and $dV_k=dt_1\cdots dt_{k-1}/(k!\prod t_i)$. The [model and general upper estimates](../scout/mu-window.md) extend to fixed symmetric finite unions of polytopes with $t_i\ge.148$, as used in [the five-factor deduction](../scout/k5-window.md). Enlarged factor boxes have primes above $x^{.14}$ for large $x$, and the model's final prime variable has scale at least $x^{.14}$. The auxiliary sieve and prime-distribution estimates therefore still have a fixed positive margin. For moving cuts one first bounds the two weights on fixed strips along $t_i=\nu$, proper subset sums $1/2$, order planes and mark faces. There are finitely many faces, including after permutation. Changing the log denominator moves coordinates by $O(1/L)$ and changing the two old thresholds costs $O(\varepsilon+1/L)$ in exponent. The strip loss is $O(\varepsilon)\Pi+o_\varepsilon(\Pi)$ by the bounded density and the fixed-region estimates. A marked triple is always a proper subset since $q\le x^{.520}<x/2$ eventually. Its total-exponent faces are genuine codimension-one cuts. Constants may depend on the fixed grid.

On the limiting squarefree simplex, $d=d_+$ and the effective size cutoff is $Y$. Outside the discarded strips the old doubled rule gives the following values.

| $k$ | Value of $H$ |
|---:|---|
| 2 | $0$ |
| 3 | $-2$ if every coordinate is below half, otherwise $0$ |
| 4 | $-1$ if the largest coordinate exceeds half, otherwise $0$ |
| 5 | $6-3R$ for $R$ pairs above half |
| 6 | $-10$ |

Indeed no four-factor divisor qualifies. With five factors all singles qualify and the eligible pairs and triples number $10-R$ and $R$, respectively. With six factors all pairs qualify and exactly ten triples qualify. The four-factor negative row has three eligible singles, three pairs and one doubled triple. These counts concern the limiting domain, since at finite $x$ even a pair just below half can fail the $Y$ test.

Two heavy pairs cannot be disjoint. A triangle would use more than $3/4$ of the total and leave less than $1/4$ for the last two coordinates. Hence heavy pairs form a star and $R\le4$. In the notation of [the old paper audit](audit-paired-boxes-paper.md), with $k_0=3.443$, the constant-price functional before either improvement is
\[
 C_2=B_3+(k_0-1)(-6I_5+3J_{\rm pair}/2)-3k_0T_3+6k_0T_4-W_4-W_6 .
\]
In fact $J_{\rm pair}=2\int R\,dV_5$, $T_3=V_5(R=3)+4V_5(R=4)$ and $T_4=V_5(R=4)$. The correction $H_+-H$ is three on $R=3$ and six on $R=4$, which gives precisely the two star terms. The same derivation applies at $.14964$. One must use index 1 of [the baseline](paired-baseline.py) and recompute [the paired boxes](paired-boxes.py) at that floor. There is no use of the extra local multiplier at $.14965$.

## 3. Envelopes and the global arithmetic cost

Only five-factor rows can have $H_+>0$. Use $K'=K(t)$ of [the chosen-pair cap](../scout/paired-prime-cap.md) on $R=0$ and $K'=k_0$ elsewhere on the five-factor simplex. The bounds on fixed symmetric polytopes apply to $(H-G)_+$ by partitioning according to all incidences. This is a fixed nonnegative step function after removal of the thin strips. In particular, the price is available on the refined pieces, which is essential. Let $g$ now denote the limiting value of $G$ on $C$. The identity of charged upper bounds is
\[
 k_0H_+-K'(H-g)_+
   =(k_0-K')H_++K'\min(g,H_+).
\]
The first term gives exactly $6(k_0-K)$ on $R=0$ and zero elsewhere. Its integral dominates the prior certified paired-box gain. The second term prices the saving after that improvement. Its coefficient is at least $512/153>3.34$, by maximizing $\min(1-p,57/160+3p/5)$ at $p=103/256$. This argument also covers complete removal of the positive part on a previously improved box. It never assumes actual prime mass attains either cap. The model decrement is always $g$ in density units, including the four- and six-factor cases.

For any accepted box of [the program](bridge-price.py), $\nu\le a\le\alpha=A/10^5\le.154$, $a\le b\le c$, $a+b<.33330$, $c<.21550$, $.50001\le s\le.520$. Endpoint faces can be excluded. A fixed larger cell width than $10^{-5}$ is permitted by [the asymmetric identity review](audit-asym-four.md), since only $a\le\alpha\le.156$ and fixed cell parameters are needed. The Rosser array is independent of the modulus labels within each box. The [actual common center and joint estimate](audit-variable-rosser.md) at $E=.027$ and radius $.065$ therefore apply with the [arithmetic proof](asym-separation.md). In particular the full divisor exponent is bounded by $3(.15401)+.130<.5981$. The $S$ on the discrepancy side cancels the $S$ in the bound on the center and in the joint estimate. Using $d\mu=da\,db\,ds/(abc)$,
\[
  \frac{1}{\Pi}\sum_I wG
  \le \frac32\sum_{\mathcal B}\int_{\mathcal B}
           \frac{2}{E}(B_{13}(\alpha)+B_3(\alpha))\,d\mu+o(1).
\]
The boxes here retain their actual cuts in the harmonic integrals. The earlier enlarged total volume and the capacity multiplier six are absent. The primes of $q$ are ordered once. The arithmetic estimate keeps $(q,N)=1$ and omitting these excluded labels in the harmonic integral costs $o(1)$. The finite set of boxes can be summed with absolute errors for each sufficiently large even $N$.

## 4. Incidences, including a stress test for triple overlap

For the model integral choose the marked coordinates and sort those three. The measure coefficient is $\binom{k}{3}3!/k!=1/(k-3)!$, with unit Jacobian for the change from $c$ to $s$. Put $r=1-s$. For a singleton remainder the density is $1/r$. For two remaining factors sort them as $y\le r-y$, giving density $dy/[y(r-y)]$ on $[\nu,r/2]$. Three remaining factors occupy a projected triangle of area $(r-3\nu)^2/2$ and have product at least $\nu^2(r-2\nu)$ by concentrating all excess in one coordinate. Paying $1/6$ here gives
\[
 J_{\rm all}=\frac{1+\log((r-\nu)/\nu)}{r}+
              \frac{(r-3\nu)^2}{12\nu^2(r-2\nu)}
\]
as an upper bound. No other residual count occurs.

Call a marked five-factor incidence good if $y\ge\max(\nu,r-.5+b)$. Then $b+(r-y)\le.5$, $c+y<.5$, all internal triple pairs are light, and $r<.5$. Only $c+(r-y)$ can exceed half. Let $B$ count good incidences and $M$ count all incidences on a five-factor row, so $g=(3/2)M$. Let $E_*$ be the indicator that $R=1$ and all three of $124,134,234$ are marked in sorted coordinates. I obtain the pointwise inequality
\[
 \min(g,H_+)\ \ge\ \tfrac32(B-E_*).
\]

* The largest coordinate is at least $r/2\ge.24$ on any marked row. It cannot be marked since $c<.21550$. Thus $M\le4$ and the assertion holds for $R=0$.
* On $R=1$, $t_4+t_5>.5$ forces the sum of $123$ below half, ruling out that mark. Only the three listed triples can remain. At most two units of incidence fit when $H_+=3$. Subtracting $E_*$ suffices even if a selected incidence fails the good test.
* On $R\ge2$, $B=0$.

When $E_*=1$, map the row to its unique mark $124$. Then $a=t_1$, $b=t_2$, $c=t_4$, $y=t_3$. The mark $234$ forces $b\le.154$ and $y\le.520-b-c=.520-s+a$. The heavy pair gives $y<.5-a-b$, and $y\ge b$. Thus the integral of $E_*$ is bounded above by the sum over selected boxes of
\[
 \int_{\mathcal B}1_{b\le.154}
       \left(\int_b^{\min(.5-a-b,\ .520-s+a)}
                \frac{dy}{y(r-y)}\right)d\mu
\]
with empty intervals zero. This is $J_{\rm tr}$ integrated once, with the same incidence normalization. Enlarging the penalty to rows lacking another required mark is conservative. No independence assumption on the selected subset occurs.

For a direct check, the simplex point $(14982,15033,15523,20500,33962)/10^5$ has only pair $45$ heavy. Its three triples $124,134,234$ have totals $.50515,.51005,.51056$. All three are good and pass the positive-cell test. In this order the program's integer net values for these individual boxes were $(701827016,1571679166,1502739660)$ at $.14964$ and $(692353002,1561952345,1491896543)$ at $.14970$. Their raw charge $4.5$ would exceed the available three. The removed mark $124$ has $y=.15523$ in $[.15033,.16467]$, exactly where the penalty applies. This is a test of the geometry and the rule, with no assertion of primality at a particular integer.

## 5. Certificate interface and claim boundary

Putting these bounds together gives the additional lower density
\[
 \tfrac32\{3.34(J_{\rm good}-J_{\rm tr})-J_{\rm all}-c_{\mathcal B}\}.
\]
On a fixed box with $t\le r\le T$, using $T$ in increasing numerators and $t$ in denominators gives an upper bound for $J_{\rm all}$. Raising the lower endpoint of $J_{\rm good}$ to $\max(\nu,T-.5+B_{\rm box})$, using $t$ in its nonnegative logarithm and dividing by $T$ gives a lower bound. For $J_{\rm tr}$ enlarge the interval at both ends and use $t$ in place of $r$ in the decreasing integrand. The $b=.154$ face has zero measure. Only a positive net can be multiplied by the lower bound for the box's harmonic measure. These directions agree with the code.

Using the supplied lower numerators and rounding the new gain down to $10^{-15}$ gives

| Floor | Doubled baseline plus prior gain | After the additional gain | Safe constant | Proposed upper threshold |
|---|---:|---:|---:|---:|
| $.14970$ | $.000171448024899$ | $.000689777002348$ | $.00068977$ | $.000680$ |
| $.14964$ | $-.000446334270411$ | $.000082965909801$ | $.00008296$ | $.000080$ |

For either floor take $\varepsilon$ small enough and fixed, then $N$ large enough that the two normalized losses together are smaller than the corresponding strict gap. Every genuine miss would force $\mathcal M_{\rm new}/\Pi$ strictly above the proposed threshold. Proving the stated upper bound for every sufficiently large candidate miss at **one** such floor and fixed $\varepsilon$ would suffice. Both such upper bounds remain open. A bound on the old witness alone would leave the signed mark contribution on $U$ uncontrolled. The constants do not compare the difficulty of the two witnesses.

~~~json
{
  "verdict": "PASS",
  "critical_errors": [],
  "gaps": [],
  "repair_hints": "",
  "covered_scope": "Audit 75. Genuine fixed-even signed implication at the two specified floors, with the doubled fixed rule, the actual Rosser polynomial and the separately supplied numerical lower enclosures.",
  "residual_risk": "External preprint, spectral and sieve results taken as stated. Full numerical enumeration is separately reviewed. No small-factor upper bound, Goldbach proof, Lean run or priority claim."
}
~~~
