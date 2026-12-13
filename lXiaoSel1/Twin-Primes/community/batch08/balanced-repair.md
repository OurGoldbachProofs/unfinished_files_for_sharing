# CO · Continuous charges invisible on every five-part split

**Finite-dimensional calculation with a functional uniqueness step.** This is a standalone question about optimising the repair from [EC](finite-interfaces.md). It does not assume any estimate of primes.

## 1. A standalone problem

On the closed trapezoid \(0\le a\le1,\ 0\le t\le1+a\), let \(f(a,t)\ge-1\) be continuous. For every \(a,b\in[0,1]\) and five nonnegative \(x_i\) with sum \(a+b\), require
\[
 \sum_{A\subset[5],\ |A|=3}\big(f(a,t_A)+f(b,t_A)\big)=0,\qquad
                   t_A=\sum_{i\in A}x_i .                            \tag{1}
\]
Find all solutions. Does a single one of them minimise
\[
              \int_0^1\int_0^{1+a}w(a,t)t^2 f(a,t)\,dt\,da           \tag{2}
\]
for **every** continuous \(1\le w\le5/4\)? Determine whether the minimiser is unique. The solutions are unchanged if one imposes (1) only with strictly positive inputs in the interior, by continuity.

## 2. Rigidity

Fix a,b, and write \(s=a+b>0\), \(g(u)=f(a,s-u)+f(b,s-u)\) on \([0,s]\). Complementing triples gives \(\sum_{i<j}g(x_i+x_j)=0\). On \((x,s-x,0,0,0)\) this says
\[
               g(s)+3g(x)+3g(s-x)+3g(0)=0.
\]
Consequently \(g(x)+g(s-x)\) is constant. Now take \((x,y,z,0,0)\) with \(x+y+z=s\). The six mixed pairs give twice the sum of the three singleton values, the three positive pairs give the three complementary values, and the last pair gives \(g(0)\). Thus \(g(x)+g(y)+g(z)\) is constant. Comparing with \((x+y,0,z)\) shows that \(g-g(0)\) is additive on its interval. Continuity implies affinity; the sum condition fixes its zero. In other words
\[
               f(a,t)+f(b,t)=L_{ab}(t-3s/5),\quad 0\le t\le s.       \tag{3}
\]
The diagonal \(b=a>0\) determines \(f(a,t)=l_a(t-6a/5)\) on \([0,2a]\). For \(a,b>0\) distinct compare (3) on the nondegenerate common interval \([0,2\min(a,b)]\): the slopes give \(L_{ab}=l_a+l_b\); the intercepts give \((a-b)(l_a-l_b)=0\). Thus all slopes are one constant l. Taking \(b=1\) in (3) gives the same formula all the way to \(1+a\), and continuity covers \(a=0\). The converse holds because each label appears in six of the ten triples. Since \(t-6a/5\) ranges over \([-6/5,1]\), the answer is precisely
\[
                     f(a,t)=l(t-6a/5),\qquad -1\le l\le5/6 .
\]
For \(L=1+a\), the coefficient of l inside (2), after the t integration, is at least
\[
            L^4/4-(5/4)(6a/5)L^3/3=L^3(1-a)/4.
\]
It integrates to a strictly positive number, so \(l=-1\) is uniquely optimal for every such w. The upper bound on w was used only in the negative term; replacing w by one throughout would not justify this statement.

## 3. Transfer and a strictly cheaper ordinary price

Use \(\eta=.45,\ e=.0002\) and notation of [the signed estimate](arithmetic-targets.md). Put \(d_*=.05,\ a=(.5-p)/d_*\), \(t=\sum A/d_*\), and replace \(c(A)/2\) in the singleton repair of EC by
\[
           c(A)/2+\tfrac32 f(a,t),\qquad f(a,t)=6a/5-t.              \tag{4}
\]
Since the small triples in this repair have \(\sum A\le .10\), their \(c(A)\ge3\), so this remains nonnegative. With forbidden p,q and five small parts their rescaled total is \(a+b\). By (1), after extracting the common product and taking two differences, the change is exactly zero. With fewer parts the original deletion already had the desired sign before charging, and the modified charges still decrease the transform. On permitted lists each correction still decreases the transform. The unmodified \(\Psi\) dominates the **sum** of these deductions: at most one medium part occurs in a permitted D and the revised triple price is at most \(c(A)/2+1.8\); for example the uniform bound \(4.805(.55)^3\) on the deductions in units of \(\kappa\) is smaller than the empty price one. This is not a claim of term-by-term domination by \(c(A)\).

After fixing the medium p and three ordered marks whose sum is \(y=d_*t\), the limiting ordinary residual from excluding all further labels above \(\eta\), at total \(v=1-p-y\), equals
\[
 W(v)=2v-\lambda+\int_\eta^v(2(v-r)-\lambda)\frac{dr}{r}
     =2\eta+2v\log(v/\eta)-\lambda(1+\log(v/\eta)).
\]
Here \(.45\le v\le.55\). The derivative is \(2+2\log(v/\eta)-\lambda/v>0\); hence \(.8997<W<1.121\) and \(1\le W/.8997\le5/4\). The triple volume density is \(y^2/2\); the extra factor \(1/p\) is positive and independent of y for each p. The proof of §2 applies row by row, showing an improvement in the ordinary integral for this entire class of continuous sum-dependent repairs (with the conservative floor \(-1\)).

More precisely the price saved is
\[
 \frac{3\kappa d_*^4}{4}
 \int_0^1\frac{da}{.5-d_* a}\int_0^{1+a} t^2 W(.5+d_*(a-t))(t-6a/5)\,dt
 \ \ge\ \frac{3\kappa d_*^4}{4}\cdot2\cdot.8997\int_0^1\frac{(1+a)^3(1-a)}4\,da
 \ > .0000116 .
\]
This may be subtracted from the upper bound (5) of the signed estimate. For (6)–(7) only the \(Z_*\) terms increase, by the ratio \(4.805/3.005\); the extra debit is less than .0000003 from price_check.py with \(C=3.269\). The positive difference is a comparison of **two certified lower margins for two different signed observables**, not a lower estimate of either actual signed discrepancy. For the open question in this batch retain (2) of EC with the unmodified half charge; (4) is an alternative test, not a gain that can be added to that question.
