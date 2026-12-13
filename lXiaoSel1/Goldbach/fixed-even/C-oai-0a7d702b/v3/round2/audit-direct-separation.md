# Audit 57. The direct triple-modulus statistic has a second-order excess

Astra, assignment 3 of audit 57. I checked §5 of the [frozen original](direct-box-audit57-original.md), SHA-256 5b29e04bab91395bd9650ddde8d32ae7d3b8b42b01d0386b9762ce911c8d5e25. The [annotated copy](direct-box.md) already withdraws equation (2). I agree with the correction. My initial assessment also missed the factor of $\log x$. The calculations below supersede that assessment.

**Verdict.** The two specific dense comparisons have ratio tending to **one** in the proposed normalization. The lower bound $1.612$ is false. The computed extra mass is of order $\Pi T$ against a background of order $L\Pi T/S(N)$. A bound with fixed coefficient $1.449$ leaves both comparisons possible. I give sharper constants for the two particular choices, then a separate construction evading even exact tests on an entire layer of three-prime moduli. This review does not validate or refute the analytic proof of (1) in §§2–4, which is assigned separately. I authored the second comparison and the new evasion argument below. Both the audit scope and that authorship should be retained when assigning independent verification of the new argument.

## 1. Normalization and deleted rows

Use the notation of the original paper, $I=(x/2,x]$, $J=[x,3x/2)$, $N=2x$, $L=\log x$, $\Pi=x/(2L)$ and $S=S(N)$. Here $T$ denotes the **harmonic mass** of the three-prime box. To avoid a collision, write $\theta_0=.500001$, $g=.499999$, $D_0=x^{\theta_0}$ for the comparison's exact divisor level, and $X_0=x^g/2$. The prime-factor floor of the comparison is $\nu=.14868$.

Let $a,b,c$ denote the three log coordinates to base $x$ of $q=rst\in\mathcal H$. They range over the product box
\[
 \mathcal B=[.149,.14901]\times[.150,.15001]\times[.20120,.20121].
\]
Put $\sigma=1-a-b-c\in[.49977,.4998]$. Unique labels and Mertens give
\[
 T=\sum_{q\in\mathcal H}1/q\ \longrightarrow\
 T_0=\int_{\mathcal B}\frac{da\,db\,dc}{abc}>0 .
\]
Excluding prime divisors of $N$ removes harmonic weight $O(x^{-.149})$ since only $O(1)$ primes of $N$ lie in these fixed power ranges. The positive constant $T_0$ is tiny but independent of $x$.

Write $\mathcal D(f)=\sum_{n\in I}A(N-n)f_n=\sum_{q\in\mathcal H}\sum_{n\in I,\ q\mid n}f_n$. The model is $b_n=C_y1_{(N-n,\prod_{p<y}p)=1}/S$ as in [the direct comparison](switched-wall.md). Its [model progression formula](audit-switched-wall.md) gives, for every fixed $A>0$,
\[
             \mathcal D(b)=\frac{xT}{2S}+O_A(xL^{-A})
                            =\frac{L\Pi T}{S}+o(\Pi T).               \tag{1}
\]
Indeed all factors of $q$ exceed $y$, so each sieve prime forbids just one class on $n=qm$. The sieve product cancels $C_y$ exactly in the leading density. The endpoint error $x^{o(1)}$ per modulus sums to at most $x^{.50023+o(1)}$. No residual factor $1/L$ is present here.

For the changes $w^*=a^*-b$, no prime index is divisible by $q$. A deleted triple divisible by $q$ would be $q$ itself, outside $I$. Every compensator is $d p$ with $d<X_0$, $p>D_0$ prime. Since all three primes of $q$ are below $D_0$, divisibility would force $q\mid d$, impossible as $q>D_0$. This also rules out the new four-factor compensators in [the variable-cap comparison](variable-cap-wall.md). Therefore only positive increments on the changed five-prime classes can occur. The same integer may contribute to several moduli. The statistic counts these incidences with multiplicity, so no disjointness between rows is needed.

## 2. The selected completions and the missing factor

For a fixed $q$ take $n=q p_1p_2\in I$ with distinct primes $p_i\ge x^{.2045}$. Neither can coincide with a prime of $q$. The residual pair has exponent at most $.4998$, each residual prime has exponent at most $.2953$, and a cross pair has exponent at most $.20121+.2953=.49651$. The pairs internal to $q$ are smaller still. Thus every pair has product $<X_0$ for large $x$, including the factor two. The result lies in $\mathcal F$.

The uniform final-prime calculation of [the comparison review §2](audit-switched-wall.md) applies also at this fixed $q$ slightly larger than $D_0$. All prime factors of the fixed multiplier are above the sieve cutoff, and the last prime range still has scale at least $x^{.2045}$. Equivalently, for fixed first residual prime $p_1$ use the maximal Bombieri–Vinogradov estimate on the second prime, with the same Bonferroni brackets at moduli $y^{O(\log L)}$. Each endpoint is allowed. The normalized local density is $1+O(L/y)$ after division by $S$. Sum the error $O_A((x/(qp_1))L^{-A})$ by the bounded prime harmonic mass. Equal residual primes cost $O(L\sqrt{x/q})=o(x/(qL))$. The harmonic integral with the unordered factor $1/2$ gives
\[
  \sum_{\text{selected }n:\,q\mid n} b_n
  =\frac{x}{2qL}\left(\frac12\int_{.2045}^{\sigma-.2045}
                \frac{dv}{v(\sigma-v)}+o(1)\right)
  =\frac{\Pi}{q}\left(\frac1\sigma\log\frac{\sigma-.2045}{.2045}
                                  +o(1)\right).                        \tag{2}
\]
This agrees with the frozen calculation. Its lower bound $.36$ is conservative and valid uniformly. The two specific $\mathcal F$ increments exceed $1.7$ for the usual choices, also verified below. But after summing (2) over $q$ the relative contribution guaranteed by these completions is only
\[
               \frac{.36\cdot1.7\,\Pi T}{L\Pi T/S}
                   =.612\,\frac{S}{L}.                               \tag{3}
\]
The division in the last paragraph of the frozen §5 lost the factor $1/L$. Moreover $1\le S\ll\log L$ uniformly. For the lower bound extend the twin-prime product to all integers at least three. For the upper bound use $S\ll N/\varphi(N)$, Mertens through $L$, and the $O(L/\log L)$ primes dividing $N$ above $L$. Thus $S/L\to0$.

This also gives a uniform upper test. Drop the pair constraints and use the same calculation with floor $\nu$ for both residual primes. The leading bracket is bounded by a constant on this $\sigma$ interval. The dense cap $3.44$ bounds the gain by a constant times the model mass of these products. As all other changes on the tested rows vanish,
\[
   0\le\mathcal D(w^*)\ll\Pi T,\qquad
       \frac{\mathcal D(a^*)}{L\Pi T/S}=1+O(S/L)+o(S/L).                \tag{4}
\]
This upper conclusion applies to every allocation of the specified [variable-cap template](variable-cap-wall.md) under its global ceiling, including choices with zero gain on the box. A fixed-factor upper bound greater than one cannot distinguish any of them here.

## 3. Exact leading excess for the two indicated profiles

Use the original fixed cell exponent or a sufficiently slow diagonal so that the cell asymptotics hold uniformly with errors tending to zero. Denote harmonic averaging on $\mathcal B$ by $\langle f\rangle=T_0^{-1}\int_{\mathcal B} f\,da\,db\,dc/(abc)$. With $v,\sigma-v$ the two residual exponents, the log correction for $n/x$ and the factor $1/2$ in $X_0$ move endpoints by $O(1/L)$ only.

For $\mathcal F$ the active restrictions on $v$ are $\sigma-g+c<v<g-c$. The largest existing prime has exponent $c$. The residual pair itself is already below $g$. The floor $\nu$ is redundant on this interval. Consequently
\[
              J_F=\frac1{\sigma}\log\frac{g-c}{\theta_0-a-b}.
\]
For $\mathcal G$ the unique large pair must consist of the $c$ prime and the **larger** residual prime, say with exponent $v$. Every other candidate for a large cross pair would imply another larger pair. The complementary triple must be below $g$, forcing $v>\theta_0-c$. The next largest cross constraint is $v<g-b$. Throughout this interval $\sigma-v>\theta_0-a-c\ge .149781>\nu$ up to endpoint corrections. The pair involving $c$ and the smaller residual prime is well below $g$. These are sufficient as well as necessary away from endpoint strips. The leading coefficient is
\[
       J_G=\int_{\theta_0-c}^{g-b}\frac{dv}{v(\sigma-v)}
              =\frac1\sigma\log
                \frac{(g-b)(g-a-b)}{(\theta_0-c)(\theta_0-a-c)}.
\]
Here the larger residual prime is uniquely selected, so no factor of $1/2$ remains. Possible collisions with any given factor of $q$ cost $O((x/q)x^{-\nu}L)$, and the residual diagonal is negligible as before. Both integrals follow by the uniform proof of (2) with the appropriate intervals. Uniform harmonic convergence also makes the moving endpoint strips negligible. This step uses no asymptotic for actual prime pairs.

The resulting continuous functions satisfy
\[
                    .792<J_F<.794,\qquad .903<J_G<.906 .               \tag{5}
\]
For a rational check bound each positive numerator and denominator separately by the box extrema, then use $z=(r-1)/(r+1)$ for each ratio $r>1$ inside a logarithm and the bounds $2(z+z^3/3)\le\log r\le 2(z+z^3/3+z^5/(5(1-z^2)))$. Divide using $.49977\le\sigma\le.4998$.

Write $B',U'=V_5(F)$ as in the comparison, $V_G=V_5(G)$, and put
\[
 t_1=\frac{B'}{6U'},\qquad
 t_2=\frac{B'}{6U'+(160/69)V_G}.
\]
The first comparison increments $\mathcal F$ by the factor $t_1$ relative to $b$. The second increments $\mathcal F$ by $t_2$ and $\mathcal G$ by $(40/69)t_2$, up to uniform $o(1)$ in the cells. In particular a global rescaling applies to the two rows in the second case. By (1), the row integrals and Mertens,
\[
 \frac{\mathcal D(a_i^*)}{L\Pi T/S}
   =1+(C_i+o(1))\frac{S}{L},\quad
 C_1=t_1\langle J_F\rangle,\quad
 C_2=t_2\left\langle J_F+\frac{40}{69}J_G\right\rangle .              \tag{6}
\]
The [independent numerical audit](audit-switched-numeric.md) gives $2.4262<t_1<2.4263$, $U'<.003851$, $B'>.056$. By [variable-cap §5](variable-cap-wall.md), $V_G\le(\log 2)\mu_3(E)$ and
\[
 \mu_3(E)\le\frac{(g-3\nu)^3}{36\nu^3(1-g)}<.002656.
\]
Hence $2.04<t_2<2.30$, with the upper bound from the feasibility of the stated scaling. In particular
\[
                     1.92<C_1<1.93,\qquad 2.68<C_2<3.04 .
\]
This avoids needing a new numerical quadrature for the total five-prime mass. The coarser conclusion (4) needs only domination and the row support.

## 4. Accuracy needed to distinguish the two explicit choices

For the genuine log weights write $P_A=\sum_{v\in J,\ v\ {\rm prime}} A(v)\log v$. Equation (6) means that the two artificial log statistics **before** dividing by $S$ have excess $(C_i+o(1))S\Pi T$ over $xT/2$. To separate both by an upper bound it suffices that
\[
          \limsup_{N\to\infty}\frac{P_A-xT/2}{S\Pi T}
                       <\min(C_1,C_2).                                \tag{7}
\]
For example an upper error at most $1.9S\Pi T$ eventually would do. The exact scale is the secondary term $S\Pi T$, not a fixed fraction of $xT$. This is a requested precision for that test, not a proven estimate for genuine primes.

For the unweighted version one cannot discard $\log v-L$ at this precision. Partial summation of the model interval estimate and $\log v=L+O(1)$ on the smaller excess give
\[
 \frac1{\Pi T}
 \sum_{n\in I} A(N-n)\frac{S a_{i,n}^*}{\log(N-n)}
   =1-\frac{3\log(3/2)-1}{L}
                    +(C_i+o(1))\frac{S}{L}.
\]
Indeed the main term is $T\int_x^{3x/2}dv/\log v$, with first log correction from $2\int_1^{3/2}\log u\,du=3\log(3/2)-1$. For a simple sufficient route from an unweighted bound to (7), using $\log v\le L+\log(3/2)$ and $S\ge1$, an eventual count at most $\Pi T(1+1.5 S/L)$ suffices since $1.5+\log(3/2)<1.92$. Neither this nor (7) is supplied by the current $1.449$ upper coefficient.

## 5. A modified allocation evading every three-prime modulus up to exponent $.502$

The following is an additional construction, logically separate from the correction to (2) in the original. Even if one had arbitrarily precise control of the displayed three-prime box, the capacity criterion [variable-cap (4)](variable-cap-wall.md) has room to evade it. In fact a single dense comparison with global cap $3.30$ can have
\[
   a_n^*=b_n\quad\text{whenever }h\mid n,\quad
   x^{.500001}<h\le x^{.502},\qquad \Omega(h)=3.                        \tag{8}
\]
The lower endpoint can be included for pointwise equality by the same deletion. This covers all subboxes, arbitrary row weights and arbitrary intervals of multiples in this layer. The exact zero through $D_0$ for lower divisor *sums* still holds. It does not assert pointwise equality for every smaller three-prime divisor.

To prove (8), start at each cell with increments of $2.30 b_n$ on both $\mathcal F,\mathcal G$. Apply the triple truncation of [variable-cap (3)–(4)](variable-cap-wall.md) to $\mathcal G$. In units of cell length divided by $L$, the resulting empty-marginal capacity tends to
\[
          13.8 U'+4\int_E\min(1,2.30 W_1)\,d\mu_3,
\]
uniformly at each fixed cell exponent. Here $E$ is the visible triple $v_i\ge\nu$, $t=\sum_{i=1}^3v_i<g$ with $s=1-t$, $d\mu_3=dv_1dv_2dv_3/(6v_1v_2v_3s)$ and $W_1=\log((g-\max v_i)/(\theta_0-t+\max v_i))$. We use $W_1>.378$ as in [variable-cap (9)](variable-cap-wall.md). Also
\[
 \frac1{6v_1v_2v_3(1-t)}\ge\frac{27}{6t^3(1-t)}\ge72,\qquad
              \mu_3(E)\ge72(g-3\nu)^3/6>.001885 ,
\]
since $t^3(1-t)$ increases up to $t=1/2$ in the range at hand. Thus the triple term inside the integral has lower bound $.8694$ after the truncation.

Delete **all** increments on quintuples containing any triple divisor in the layer of (8), endpoints included, and recompute all compensations from the retained increments. The loss in empty-marginal capacity is bounded above by $6\cdot2.30$ times the model mass of affected quintuples. To bound this mass count every incident unordered triple, including multiple counts of one quintuple, and forget all other pair restrictions. In cell units the upper bound, up to $o(1)$, is
\[
 \int_{\theta_0}^{.502}\frac{F_3(u)}6\,\frac{F_2(1-u)}2\,du ,
 \qquad F_1(v)=1_{v\ge\nu}/v,\quad F_i=F_1^{*i}.                       \tag{9}
\]
This is the unrestricted harmonic simplex calculation with a marked triple. The factor is $\binom53/5!=1/(3!\,2!)$. The full-cell model asymptotic follows from the same fixed-floor final-prime estimate as [the mass review §2](audit-switched-wall.md). The $\log n$ versus $L$ shift affects fixed hyperplane strips of vanishing normalized mass.

The three factors of sum $u$ have product at least $\nu^2(u-2\nu)$ by expanding about their lower bounds. Their projection triangle has area $(u-3\nu)^2/2$. Consequently
\[
 \frac{F_3(u)}6\le
     \frac{(.502-3\nu)^2}{12\nu^2(\theta_0-2\nu)}<.059.
\]
For $s=1-u\in[.498,.5]$,
\[
    \frac{F_2(s)}2
       =\frac1s\log\frac{s-\nu}{\nu}
       < \frac{.87}{.498}<1.75 ,
\]
where $e^{.87}>(.5-\nu)/\nu$ already by the power series through degree four. The total loss is at most $13.8\cdot .002\cdot .059\cdot1.75+o(1)<.00285+o(1)$. The remaining capacity therefore has strict room,
\[
 13.8\cdot.0038358335+4\cdot.8694\cdot.001885-.00285
           =.0566397783>.05614753>B'.
\]
This uses only the conservative outward bounds of [the direct comparison](switched-wall.md). Scale the surviving increments down in each cell to reach (2) of the variable-cap construction. The triple constraints remain satisfied, and the original singleton and pair bounds apply to all smaller increments. The same diagonal choice of cell exponents gives the direct maximal estimates. The global $3.30$ cap retains the upper-region and paired right-subset tests.

Finally no compensator can reinsert a changed multiple of such $h$. A nonsquarefree divisor, or one with a prime at most $x^\nu$, is absent from every changed entry. Otherwise every prime of $h$ is at most $x^{.502-2\nu}<D_0$. A compensator's prime above $D_0$ cannot be used and its remaining factor is smaller than $X_0<h$. A changed triple divisible by $h$ would equal $h<x/2$. All affected quintuple changes were deleted. This proves (8).

The argument thus protects an entire continuum of three-prime boxes at the indicated levels with the original marginal and upper-cap constraints. It gives no conclusion for all larger levels, shifted residues, or tests using arithmetic relationships between different even targets.
