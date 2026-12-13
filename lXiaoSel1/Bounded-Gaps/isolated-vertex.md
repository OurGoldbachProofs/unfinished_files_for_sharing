# An isolated vertex and the first periodic factor

Paper candidate strengthening [smooth-numerator.md](smooth-numerator.md).
Use exactly its local inputs, hypotheses on the test sequences and
coherent residues. **No** conclusion for the whole 168 problem is drawn.
We narrow the transfer loss to explicit strict slack (not a claim of
uniformity in all parameters or of priority).

## 1. Level reached by this calculation

Put $\theta_*=1859/3540=.5251412429\ldots$. For
\[
      .525\le\theta<\theta_*,\qquad
      0<\delta\le\min(10^{-7},(\theta_*-\theta)/10)
\]
our candidate estimate is (2) of smooth-numerator for
\[
      l\ \text{squarefree},\quad l\le X^\theta,\quad
      \prod_{p\mid l,\ p>X^\delta}p\le X^{.2994}.                              \tag{1}
\]
In particular **$\theta=.52514,\ \delta=10^{-7}$** are allowed.
The rational number above is a boundary of this proof, not a
claimed limit on prime distribution by any technique.

Through $s=\log_X l\le.525-10\delta$ use packet-primes directly.
Above it take the same factors as smooth-numerator §2 with the new
$\delta$. Type III still works with divisor in $[.306-\delta,.306]$
since $4s-2+.2013\le.301865$ and $2-3s-.1008>.3237$.
The ordinary balanced bound at $\gamma\ge.4685$ still has
$6s-2.5\gamma+7\delta<1.98$; all floor exponents still save.
The old four-group test at $\gamma\ge.40060$ has
$G+10\delta\le2\gamma-.6-G-13\delta$, where now **$G=4s-2$**.
For the short corner $\gamma\in[.400,.40060]$ we have
\[
 \begin{split}
 .099996\le G<.100565,\qquad
 &G+10\delta\le\gamma-d\le G+12\delta,\\
 A:=\log_X(HV_*)&\le G+10\delta,\qquad A+d-\gamma\le-\delta .
 \end{split}                                                                \tag{2}
\]
All exponent formulas use the pre-transfer scales. Thus
$d\ge .4-G-12\delta>.2994$, as required for (1). The diagonal
and relative frequency conditions follow exactly as before.
We retain the entire reduction of smooth-numerator through its (7),
with its symbols $Q,t,f,w,w_2,g',z,K_0$. In particular all primes
of the completed modulus $Q$ are $X^\delta$-smooth in the sense
that they are at most $X^\delta$.

## 2. Keep one arbitrary periodic factor in the differencing

Set
\[
              b=(3G-.2)/30-3\delta\in(.00332,.00340).
\]
The exponent in (7) of smooth-numerator now satisfies
\[
          \mathcal R t^2\preceq
           X^{6G-.6+66\delta}/(z^2 g'f^2 w_2^2),\qquad
          b-(6G-.6+66\delta)=23.6(\theta_*-s)-69\delta>100\delta.            \tag{3}
\]
The axis cost from (6) still saves more than .098 in exponent.
When $\mathcal R t^2\le X^{-\delta}$ use this trivial estimate.
Otherwise the first formula of (7), and then (3), imply
\[
 Q\ge X^{.397},\quad Qg'\preceq X^{.2+2G+22\delta},\quad
 g'\le w_2\le X^{.0018},\quad
 X^{G+10\delta}\preceq K_0\preceq X^{.2012}.                                 \tag{4}
\]
Crucially the lower bound on $K_0$ has **no** $f$-loss, because
$f\mid w$. In the second upper bound use $Qg'=\mathfrak m$,
not a product of the individual upper bounds for $Q$ and $g'$.
Take all retreats in fixed power estimates much smaller than $\delta$.

Repeat §§4–5 of smooth-numerator discarding $d_*>X^{.005}$,
$d_1>X^{.005}$ and $ce>X^{.010}$ by exactly the same arguments.
The saving on each removed term is .005 in exponent, apart from
the already negligible axes. In the surviving terms
\[
 a_*=\operatorname{lcm}((2,Q),d_*,d_1,c,e)\,g' \le X^{.022}.
\]
**Do not** split into progressions modulo $a_*$. Instead take it
as the beginning of the first period. Append unused prime factors
of $Q$ to that period until it reaches exponent
$G-2b$. Then take two further disjoint periods by crossing
$G-4b,G-8b$. Let $q_1,q_2,q_3$ denote these full periods and put
$q_4=Qg'/(q_1q_2q_3)$. The periods are pairwise coprime; the first
carries all the correction factors and the $g'$ mask. Their product
as a function of $k$ there is bounded by $X^{o(1)}$. All other
local factors are genuine projective pullbacks with the finite
wild pole of smooth-numerator §7. Each overshoot is at most
$\delta$ and (4) supplies room, giving
\[
 X^{.13}\le q_4\preceq X^{.2-G+14b+22\delta},
 \qquad H_i'=\lfloor K_0/q_i\rfloor\gg X^{2^i b+8\delta}
       \quad (i=1,2,3).                                                      \tag{5}
\]
For the lower bound, the sum of the first three exponents is at
most $3G-14b+3\delta<.256$. The upper bound in (5) and (4) yield
\[
  \sqrt{q_4}/K_0\preceq X^{-8b-44\delta},
        \qquad 1/\sqrt{q_4}\ll X^{-.065}.
\]
Thus it remains to remove the $1/H_2'$ term in the last average
of smooth-numerator §7. Even though the $q_1$ factor is now
arbitrary, it disappears at the first Cauchy inequality.

## 3. The vertex can depend on the local prime

For each odd $p\mid q_4$ put $x=q_1h_1'$, $y=q_2h_2'$,
$z_3=q_3h_3'$ modulo $p$. Given $x,y\ne0$ the four entries
$0,x,y,x+y$ include at least one **simple** entry:
use 0 if $x+y\ne0$, and use $x$ otherwise since $x\ne -x$.
Choose such an entry by this rule, before choosing $h_3'$.
Unless it is hit by one of $z_3,z_3+x,z_3+y,z_3+x+y$, this gives
a simple vertex among all eight translations. At its finite pole
the corresponding sheaf (or its dual) is wild and irreducible,
while all other factors are tame. The proof of §7 thus gives the
same square-root bound, with no need for a common vertex across
different primes of $q_4$.

Group bad primes by $h_1'\equiv0$, then $h_2'\equiv0$, then one
of the four possible congruences on $h_3'$. Write $d_i$ for the
respective products; the third group can be kept in four labelled
parts. The first two satisfy $d_i\mid h_i'$ and hence
$d_i\le H_i'$ **both at once**. For each assignment of primes and
earlier differences, the constraints on $h_3'$ give at most
$4^{\omega(d_3)}$ residues modulo $d_3$. All assignment counts
are subpower. If $d_3\le H_3'$ the normalized count is
$\preceq1/(d_1d_2d_3)$, paying the square root loss as before.
Otherwise it is $\preceq1/H_3'$; use the trivial bound for the
correlation. Thus the eighth-root average before taking the root is
\[
       \preceq \sqrt{q_4}/K_0+1/\sqrt{q_4}+1/H_3'
          \preceq X^{-8b-8\delta}.
\]
The three diagonal charges in §7 save at least $b$ as well.
Consequently the nonzero frequencies save $b$ up to subpower and
arbitrarily small fixed losses. Equation (3) absorbs these losses.
All other summations and the zero mode proceed as in smooth-numerator
§6, retaining $1/t^2$ and $1/t$, respectively. This proves the
candidate (1) via the same Heath–Brown reduction.

Finite checks: [isolated_vertex.py](isolated_vertex.py). The program
uses exact affine corners and exhausts all residue triples for small
odd primes as a check on the vertex selection. It cannot prove the
analytic input or certify a prime-gap theorem.
