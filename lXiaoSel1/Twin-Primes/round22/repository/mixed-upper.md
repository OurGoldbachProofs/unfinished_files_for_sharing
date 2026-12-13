# R22 · A mixed upper on the two true correction terms

**Individual-orientation estimate.** Keep the true input $E=T_{.154}(k_m-2)_+/2$ of [e-mass](../../round21/correlation/e-mass.md), with $k_m$ counting distinct prime factors in $(X^{.154},X^{.26}]$ and $T_c$ denoting the indicator of no prime divisor through $X^c$. Its ordinary mass $e$ in $X/\log X$ units is $<.035174825$. Write
$$
 t(y)=\max(.6-y,\min((1-y)/2,1-5y/2)),\qquad \rho(y)=t(y)/k
$$
and let $B$ be the moving error
$$
 M(n)=\sum_{p\mid n,\ a<y=\log_Xp\le h} T_{\rho(y)}(n/p),\qquad B=T_h-T_a+M,
$$
where p runs over primes. With $H=\mathfrak S X/\log^2 X$ and $[E,B]_\pm=H^{-1}\sum_{X<m\le 2X}E(m)B(m\pm2)$, the following are upper bounds on the **limsup for each sign separately**, hence also on their mean:

| $a,h,k$ | §1 only | §§1–2 |
|---|---:|---:|
| $12/85,\ .26,\ 13/4$ | .070575 | .069901 |
| $1/7,\ .25,\ 16/5$ | .061417 | .060626 |

These **replace**, not supplement, the entire $[E,T_h]-[E,T_a]+[E,M]$ payment. The signs inside B are not used as signed distribution weights. In particular $[J-I,B]$ of [double refund](../../round21/repository/double-refund.md) is still available wherever the enclosing test is $W+E\ge J$.

## 1. Splitting at the natural cubic threshold

For these parameters $t=.6-y$ up to $1/5$, $t=(1-y)/2$ on $(1/5,1/4]$, and $t=1-5y/2$ above $1/4$. The relation $\rho(a)=a$ shows as in [double refund §2](../../round21/repository/double-refund.md) that B counts the labels
$$
 y\in(a,h],\quad x=\log_X P^-(n),\qquad \rho(y)<x<y             \tag{1}
$$
with the prime of exponent y dividing n. Repeated-prime exceptions in the rough boxes cost $O(X^{1-.107})=o(H)$ with bounded multiplicities. Crucially x is the actual least factor, and all eligible larger marks are counted; there is no pair multiplicity constant.

Use true E-product boxes with their least factor as SW axis of exponent u, so $.154\le u\le .25+o(1)$. The SW, coprimality, presieve, boundary handling and fixed input are those of [R17 §§1–2](../../round17/repository/product-refund.md); in particular use the opposite residue on the product m when switching the shift. All box estimates apply to either sign. As in [R2 §§2–5](../../round02/repository/pascadi-upper.md), freeze a placement on each occupied dyadic tuple of large factors, separate all signed cross-slot comparisons by finite Fourier, and reserve fixed positive level slack for the small modulus and the distribution estimate. Use small enough compact cells at that slack. Take X large before the small cutoff goes to zero; remove slack and refine the fixed cells last. Factors in the same small cell or at ordering boundaries are treated by the outer boxes as in R17. Fixed smooth mass-one cutoffs are allowed. The main densities of the marked primes are $1/(p-1)$ each, giving $dy/y$ and, when present, $dx/x$.

**Low y.** For $a<y<1/5$ retain both labels. Sieve the cofactor of their product from above with residual level $\Delta=.6-y-x=t(y)-x$ and cutoff slightly below $\min(x,\Delta/2)$. Its limiting ratio can be taken in $[2,3)$ since $\Delta/x\le k-1\le 9/4$; hence the cost per pair is $2/\Delta$. The residual primes in the modulus are all below x. Since $3y<.6$, prepending y and x in this order to a residual positive Rosser list gives a full positive list at .6: its first odd test is exactly $3y<.6$, and every later odd test follows from the shifted residual list, with level reduced by $x+y$. Thus [Pascadi v2, Props. 4.4 and 5.2](https://arxiv.org/html/2505.00653v2#S5) apply precisely as in R2, not as a bound for arbitrary moduli at .6. There is no first square restriction on the **two labels taken separately** beyond this support condition. On a thin strip just below .2, use the detached bound of the next paragraph with residual level $(1-y)/2$ instead of $.6-y$ to allow slack; the integrated cost there vanishes with strip width. Therefore the contribution divided by e is at most
$$
 A=\int_a^{.2}\int_{\rho(y)}^y \frac{2\,dx\,dy}{xy(t(y)-x)}
   =\int_a^{.2}\frac{2}{y\,t(y)}\log\frac{(k-1)y}{.6-2y}\,dy .            \tag{2}
$$

**High y.** Ignore $x<y$ and upper-test all of $T_{\rho(y)}(n/p)$ for a mark of exponent $y>.2$. Put p alone in slot 2 in Prop. 4.4 and use slots 1 and 3 of limiting capacities $u,t(y)-u$ for the residual upper list. Both $2t+y\le1$ and $2t+5y\le2$ hold and $t\ge.35>.25$. All square prefixes fit by the odd cubic tests, giving the two-slot split. The upper ratio is k, not 2. With $B_0(v)=\int_1^v\log r/(1+r)\,dr$, the cost from $g$ to h, $.2\le g\le.25$, divided by e is at most
$$
 U(g)=2(1+B_0(k-2))\int_g^h \frac{dy}{y\,t(y)}
 =2(1+B_0(k-2))\left(2\log\frac{1-g}{3g}+\log\frac{3h}{2-5h}\right).
$$
This works for marks on genuine three-, four-, or higher-factor integers; it includes extra rows, necessarily with nonnegative price. Taking $e(A+U(.2))$ proves the simple column.

## 2. Optional short transition using ordinary product BV

For $.2<y<g=83/400$ mark both factors as in (1), with $s=t(y)/2=(1-y)/4$. When $x<s$ still put y in slot 2. In the other two slots the singleton x fits the first square test $2x<t(y)$, and the residual positive Rosser list at level $t(y)-x$ has the other square tests. This gives $2/(t(y)-x)$ as above. For $s<x<y$ instead use ordinary product BV as in [R21 §2](../../round21/repository/paired-price.md) on the genuine E boxes with both prescribed labels and residual level $.5-y-x$; this exceeds .085 at interior points. The two marked primes are the largest two primes of the modulus, so the absolute coefficient on each squarefree modulus is at most one. This BV invocation is only at a fixed level strictly below $1/2$ before taking limits. In each branch use a cutoff just below the minimum of x and half the residual level. The strip of vanishing width at $x=s$ may all be paid by BV. The replacement for the cost from .2 to g is thus bounded by
$$
 C=\int_{.2}^g\left(\frac{2\log(k-1)}{y\,t(y)}
 +\frac{2}{y(.5-y)}\log\frac{y(.5-y-s)}{s(.5-2y)}\right)dy,
$$
giving $e(A+C+U(g))$ for the last column. In particular this improvement is not needed for the first column.

## 3. Directed certificate

[mixed_upper.py](mixed_upper.py) is standalone Python 3. Mesh denominator 238000 is divisible by all endpoint denominators. The integrals (2) and C use the left y in each denominator factor y and the right y in each decreasing level and each log: in the last ratio, $y/s$ increases, and $1+(y-s)/(.5-2y)$ also increases. Positive logs use the atanh series, with powers, terms and geometric tail rounded up. For $B_0$ substitute $z=1-1/r$ and bound the coefficient of $z^j$ in $-\log(1-z)/((1-z)(2-z))$ by j for the integrated tail. Integer/rational arithmetic gives the respective bounds in the table; printed decimals are diagnostic. These estimates do not control the sign of the shifted Liouville sum by themselves.
