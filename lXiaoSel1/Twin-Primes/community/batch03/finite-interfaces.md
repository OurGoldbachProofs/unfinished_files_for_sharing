# Four finite interfaces for independent review

These are local proved candidates, not four new analytic theorems. The tasks ask for finite proofs without importing the conclusions under study. The two unknown arithmetic tests are separate. Throughout, a nonnegative matrix B on a finite set denotes \([f,g]=\sum_{x,y}B_{xy}f(x)g(y)\); it need not be symmetric or positive semidefinite.

## M4 · First failed odd tests

Let S be a finite set of primes, \(D>0\). For every subset list its elements \(p_1>\cdots>p_k\). Call it admissible if \(p_1\cdots p_i p_i^2<D\) at all odd i. Let N count **nonempty** subsets ending in the least prime of S whose first failed odd test occurs at the last position. For empty S put \(N=0\). Then
\[
    \sum_{A\subseteq S,\ A\ {\rm admissible}}(-1)^{|A|}
        =1_{S=\emptyset}+N.
\]
The omitted subsets have a unique first failed prefix P. For fixed P every extension by a subset of \(\{p\in S:p<\min P\}\) has exactly that prefix and the extensions exhaust the class. The sum of signs is \((-1)^{|P|}(1-1)^t\) with t the size of that smaller set, hence is \(-1\) precisely when \(t=0\), and zero otherwise. Subtract all omitted classes from the full alternating sum. Equality in a test counts as failure. This proves the nonnegative identity used in [M4](M4-two-composites.md), [M5](M5-switching.md) and the last step of [M6](M6-exact-low-factors.md). It does not say the sum decreases with D: on S={3,5,7} the values at D=343 and D=344 are 0 and 1. The singleton 7 and two pairs containing it become admissible, but the triple fails at the last position.

## M5 · Invisible mass on a union of two classes

On a finite set X let \(\mu\) be a nonnegative mass, \(m(f)=\sum\mu_x f(x)\). Take disjoint subsets P,C of masses 1 and \(c>0\), respectively. Require \([f,h]=[h,f]=m(f)m(h)\) whenever f is constant on the **whole union** \(P\cup C\), h arbitrary. Among all nonnegative matrices satisfying these requirements, the possible values \(t=[1_P,1_P]\) are precisely
\[
                \max(0,1-c^2)\le t\le 1+c.
\]
Indeed the two mixed masses are both \(1+c-t\) by testing the union against P, and the C by C mass is \(c^2+t-1\) by testing the union against C. Nonnegativity is necessary. For sufficiency set \(r=1_P-1_C/c\) and \(B_{xy}=\mu_x\mu_y(1+(t-1)r(x)r(y))\). The factors on the three block types are \(t,1-(t-1)/c,1+(t-1)/c^2\); they are nonnegative on exactly the stated interval, and every other factor is 1. For every allowed f, \(m(fr)=0\). This proves the transfer in both directions for all h and realizes t.

This calibrates the part of [M5](M5-switching.md) where every \(A_i\) is one on the primes and on \(C_0\). It does **not** match the full moment system of [R17](../../round17/correlation/finite-cycles.md); it cannot rule out a proof using individual prime labels, or extra integer information. The full interval, including \(0<c<1\), is essential; taking \(t=0\) for every c is false.

## M6 · Exact labels with a repeated prime

Fix \(n,k\ge1\), finite prime sets \(S\subseteq P\). For \(A\subseteq S,\ |A|=k\) let \(d_A=\prod_{p\in A}p\). For \(B\subseteq P\) let \(r_B=\prod_{p\in B}p\). Prove that
\[
          \sum_A\sum_B(-1)^{|B|}1_{d_A r_B\mid n}
\]
indicates precisely the event that n has exactly k prime factors in P counted with multiplicity, all distinct and in S. Also prove the pairwise Bonferroni truncations through any odd and even orders give lower and upper bounds respectively, **without** requiring \(A\cap B=\emptyset\).

For a fixed A with \(d_A\nmid n\) all inner terms vanish. Otherwise the inner sum is over subsets of the t primes of P dividing \(n/d_A\); the product divides n exactly for those subsets, even when the lists overlap. Thus the full sum is one if \(t=0\), zero otherwise. For \(t>0\) the truncation at s is \((-1)^s\binom{t-1}{s}\), taking an out-of-range binomial as zero, by Pascal telescoping. For \(t=0\) all truncations are 1. Summing over A preserves the one-sided bounds. A nonzero contribution forces precisely the declared exponents by uniqueness of factorization, so at most one A contributes to the full sum. Excluding overlap would give 1 instead of 0 at \(n=121,\ S=\{11\},\ P=\{3,5,7,11\},k=1\). This is the finite core of the quotient test in [M6 §§2–4](M6-exact-low-factors.md); the full argument additionally uses a Rosser lower sieve in the upper prime band.

## CI · Sharp cost of clipping a signed observable

Let J,E,D be nonnegative functions on a finite set with nonnegative mass m. Set \(K=J-E,\ W=K+D,\ e=m(E),\ d=m(D),\ z=m(K),\ g=z+d\). Assume \(z\ge0,\ z^2\ge d^2+e\), \(\varepsilon\ge0\), \([E,E]\le e\) and
\[
       |[K,W]-zg|,\ |[W,K]-zg|,\ |[W,W]-g^2|\le\varepsilon .
\]
Then \([J,J]\ge z^2-d^2-e-3\varepsilon\). For every such \(z,d,e\) with \(d,e\ge0\) this is sharp at \(\varepsilon=0\) among all choices of masses, functions, and nonnegative matrices, already on three points.

Indeed \([K,K]=[K,W]+[W,K]-[W,W]+[D,D]\), and \([J,J]=[K,K]+[J,E]+[E,J]-[E,E]\). The three dropped terms are nonnegative entry by entry. Since \(2zg-g^2=z^2-d^2\), this proves the bound. For sharpness take the three distinct singleton indicators \(J,E,D\) with masses \(z+e,e,d\) and let
\[
            B=\begin{pmatrix}
            z^2-d^2-e&0&dg\\
            0&e&0\\
            dg&0&0
            \end{pmatrix}.
\]
The matrix is nonnegative, \([K,K]=z^2-d^2\), \([K,D]=[D,K]=dg\), and all three transfers are exact. Thus the bound is attained. In particular \([D,D]\ge0\) is not an assertion that B is positive semidefinite on every signed function. The bound itself does not require \(z^2\ge d^2+e\); this hypothesis is for sharpness. The algebra is used with [R20b](../../round20/sieve/CI-observable.md): the positive contributions cannot be recovered from these transfer data alone. The example is finite and abstract, not a counterexample for integer shifts.
