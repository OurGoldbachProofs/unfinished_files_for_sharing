# How large a hidden prime surplus survives one exact column?

Proved extremal statement for the **shape test** in [center §5](center.md), not for shifted integers. No assumption about a prime tuple conjecture or any unproved upper price is needed here.

## A sharp partition inequality

Let \(f:(0,1/4]\to\mathbb R\) be bounded measurable and extend it by zero to \((1/4,1]\). Suppose for every finite list of positive numbers of sum 1, repetitions allowed,
\[
                            \sum_i f(t_i)\le 1.
\]
Then
\[
 \boxed{\quad \int_0^{1/4} f(t)\frac{dt}{1-t}
 \ \le\ C:=\log(4/3)-1/4 .\quad}                                      \tag{P}
\]
The upper bound is attained by \(f(t)=t\) on this interval. In fact equality entails this choice almost everywhere. For the upper bound only lists of lengths six and eight are needed; even there only repeated triples and repeated pairs are used.

**Proof.** For \(0<x<1\), put \(b(x)=f(x/4)-x/4\) and \(g(x)=1/(4-x)\). It suffices to prove \(\int_0^1 b(x)g(x)\,dx\le0\). Repeating the pair four times and the triple twice gives
\[
 b(x)+b(1-x)\le0,\qquad
 b(x)+b(y)+b(z)\le0\quad(0<x,y,z<1,\ x+y+z=2).                      \tag{1}
\]
A symmetric density in x can use the first inequality. We realize the nonsymmetric part of g as the marginal of a nonnegative symmetric density on triples.

For \(|s|\le1\) put
\[
 H_*(s)=\sum_{j=0}^\infty\frac{4(2j+1)}{49^{j+1}(2j+3)}s^{2j},\qquad
 h_*(x)=H_*(2x-1).
\]
The series converges uniformly, \(0<H_*\le 4/48\), and \(h_*(1-x)=h_*(x)\). Integrate on \(0<x<1,\ 1-x<y<1,\ z=2-x-y\) against \((h_*(x)+h_*(y)+h_*(z))\,dx\,dy\). Permuting coordinates has unit absolute Jacobian, so all three marginals equal
\[
 v(x)=x h_*(x)+2\int_{1-x}^1 h_*(y)\,dy\le x/4<g(x).
\]
With \(s=2x-1\), termwise integration gives
\[
 v(x)-v(1-x)=sH_*(s)+2\int_0^s H_*(t)\,dt
              =\frac{4s}{49-s^2}=g(x)-g(1-x).
\]
Thus \(g-v\) is nonnegative and symmetric about \(1/2\). Integrate the pair inequality against \((g-v)/2\) and the triple inequality against one third the displayed triple measure. Adding gives (P).

For equality, strict positivity on the open domains implies equality almost everywhere in both parts of (1). Substitute \((1-x,1-y,x+y)\) into the triple identity for \(x+y<1\). The pair identity and Fubini give \(b(x+y)=b(x)+b(y)\) for almost every such pair. On each interval \(0<x<1-\epsilon\), integration in \(0<y<\epsilon\) gives the continuous representative
\(\epsilon^{-1}\int_0^\epsilon (b(x+y)-b(y))dy\).
Take \(\epsilon=1/j\), \(j\ge2\); these representatives agree on overlaps by continuity. Additivity now holds everywhere on the open triangle, so the representative is linear through the origin. The pair equality forces its slope to vanish.

## Consequence for the two failures

In the shape law of center §5 allow the multiplier
\[
  1+(-1)^k\left(-\gamma+\sum_i F(x_i)\right),\qquad
 0\le\gamma\le1,\quad 0\le F,\quad F(t)=0\ \ (t>1/4).
\]
Require a density between 0 and 2 for **every** partition, not just for the prime atom. This is exactly the constraint in (P) for \(f=F/(1+\gamma)\). In particular \(F(t)\le(1+\gamma)/\lfloor1/t\rfloor\ll t\) by repeating t and using a final remainder if necessary. Hence the marked-mean preservation proof there applies unchanged through budget \(3/4\), including the dominated limit of small tags. With \(I_F=\int_0^{1/4} F(t)\,dt/(1-t)\),
\[
 \frac{W^*-W_0}{W_0}=\gamma,\qquad
 \frac{A_2^*-A_0}{2W_0}=I_F-\gamma\log 2,\qquad
 \frac{T^*-T_0}{2W_0}=\gamma(\log2-1/2)-I_F .
\]
The admissible values of \(I_F\) fill \([0,(1+\gamma)C]\) by (P) and scaling the optimizer. Therefore the **largest possible relative surplus** in this class when the indicated column is exactly ordinary is
\[
 \gamma_A=\frac{C}{\log2-C}=.05748905\ldots,\qquad
 \gamma_T=\frac{C}{\log2-1/2-C}=.24238282\ldots .
\]
Both are below 1 and are attained by \(F(t)=(1+\gamma)t\) on the allowed interval at the corresponding endpoint. In particular \(\gamma=1/18\) in the two separate examples of center §5 is feasible. These are sharp constants **only for this additive single-tag family**; the second requires exact equality in T, not a one-sided lower bound. The two equalities do not hold at the same maximizer.
