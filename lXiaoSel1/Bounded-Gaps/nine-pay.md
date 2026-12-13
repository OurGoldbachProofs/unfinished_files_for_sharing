# The three-column scalar correction has a ninth-order cost

**A variational identity, an obstruction and a constructive bracket.**
No input from either long prime-gap proof is needed for the identity.
This note concerns the square norm of a **particular** unrestricted
three-column correction, not a lower bound for any unknown signed
prime correlation. In particular it does not rule out vector corrections,
a different signal, cancellation with other terms, or a better estimate
before projection.

## 1. What happens when the true multiplier is unmarked

Use $a=.42575,\ \ell=1-2a=.1485,\ v=.1255$ as in
[cross36.md](cross36.md), and put
\[
 R=(3a-1)/2=1109/8000,\qquad y=v/R=1004/1109.
\]
Thus the scalar range that can be treated in the three-smooth
input stops only $.013125$ short of the geometric endpoint. It is
tempting to remove the third line of (1) there by a switch with
three unrestricted slots and a multiplier of exponent at most $v$.
The coefficient of its square on the finer profiles matters.

Here is a model on **actual integers**, on the part relevant to the
obstruction. Write all exponents in base $m$, with $m$ squarefree,
and take $f\in C^9[0,R]$ with $f(0)=1$, zero on $[v,R]$.
Sum over $m=d\,n_1n_2n_3$; all primes of $d$ have exponent at most
$\ell$, $t=\log_m d\le v$ and the three slot exponents are strictly
between $\ell+t$ and $a-t$. Give a term the weight
\[
             \frac16\mu(d)3^{\omega(d)} f(t).
\]
Call the sum $V_f(m)$ and set it to zero off the squarefree support.
No equidistribution of this variation is presumed.

Restrict to three primes of exponents $x_1,x_2,x_3>\ell$ and $m'$
other primes with positive exponents $z_i$, total $T\le R$, and
$x_j+T<a$ on all three. Then each $x_j>\ell+T$ by adding the other
two inequalities, and any pair sum exceeds $1-a$. For every selection
of the multiplier from the $m'$ primes, each of the remaining small
primes can go in **any** of the three slots. Each slot has exactly
one large prime. The six permutations cancel $1/6$. Thus
\[
 V_f(m)=3^{m'}\Delta_{\bf z} f,\qquad
 \Delta_{\bf z} f=\sum_{J\subseteq[m']}(-1)^{\#J}
                         f\left(\sum_{j\in J}z_j\right).
\]
Here all $z_i\le R<\ell$. This is exactly one on unrefined triples;
the question is the additional charge for $m'\ge1$.

In the ordered-prime measure the area of the large variables at fixed
$T$ is $(R-T)^2/3$: the deficits from $a-T$ are nonnegative of sum
$2(R-T)$, with the order cost $1/3!$. The inverse product of the
three exponents is at least $27$ by AM–GM. Therefore the contribution
from $m'\ge1$ in this region is at least $9\mathcal E(f)$, where
\[
 \mathcal E(f)=\sum_{m'\ge1}\frac{9^{m'}}{m'!}
 \int_{\substack{z_i>0\\T=\sum z_i\le R}}
 (R-T)^2|\Delta_{\bf z}f|^2\prod_i\frac{dz_i}{z_i}.                    \tag{1}
\]
In particular the same lower bound holds for the lower limit of
$X^{-1}\sum_{X<m\le2X}|V_f(m)|^2\log m$ restricted to this region.
First keep finitely many $m'$ and all $z_i$ above a fixed positive
cutoff. For each such simplex the prime number theorem on the final
prime interval and partial summation on the others give the integral
with inverse exponent products, dividing by $m'!$ on the unsorted
small primes. More precisely, fix all primes but the largest of the
three, with product $u$. Its remaining interval is $(X/u,2X/u]$,
whose log-weighted prime count multiplied by $\log m/\log p$
contributes $(1+o(1))X/(u x_{\max})$ on closed subregions in the
interior, with the usual uniform one-dimensional prime theorem
since $p\gg X^\ell$. Use inner boxes and take the closure by null
boundaries. Then let both cutoffs tend to their limits by positivity.
This argument takes no uniform prime theorem over an increasing
number of factors. It also makes no assertion about sampling
$V_f^2$ with an additional shifted weight.

## 2. An exact evaluation of all label counts

The following diagonal form is useful for **arbitrary** $C^9$ cut
functions, not just our optimization:
\[
 \mathcal E(f)=\sum_{j=1}^9
 \frac{2\binom9j}{(j-1)!(j+2)!}
 \int_0^R u^{j-1}(R-u)^{j+2}|f^{(j)}(u)|^2\,du .                      \tag{2}
\]
More generally replace the 9 in (1) and in (2) by any positive
integer, and use that many derivatives.

To prove it, first polarize on the real functions $e^{-su},e^{-tu}$
with $s,t\ge0$, allowing $R$ to vary. At Laplace variable $\lambda>0$,
the transform of the left side in $R$ is
\[
 \frac{2}{\lambda^3}
 \left(\exp\Big(9\int_0^\infty e^{-\lambda z}
          (1-e^{-sz})(1-e^{-tz})\,\frac{dz}z\Big)-1\right)
 =\frac{2}{\lambda^3}
    \left(\left(1+\frac{st}{\lambda(\lambda+s+t)}\right)^9-1\right).
\]
Indeed each difference factors, all terms are nonnegative, and one
integrates the difference of two logarithms (or differentiates the
integral). The binomial expansion equals the transform of (2) term
by term. The two sides are continuous in $R$ by dominated convergence
on compact intervals; uniqueness of Laplace transforms proves the
identity for each $R$. Thus it holds on finite linear combinations.

Approximate $f(-\log x)$ in $C^9[e^{-R},1]$ by polynomials, by
approximating the ninth derivative uniformly and matching lower
initial data. This gives convergence of the exponential combinations
in $C^9[0,R]$. Identity (2) on differences makes their sequences of
finite differences Cauchy in the direct-sum measure of (1). At every
fixed count the pointwise limits are the finite differences of $f$,
so completeness and an almost-everywhere convergent subsequence
identify the norm of the limit. The real and imaginary parts may be
handled separately. In particular all small-label counts, not just
the first one or two, are accounted for.

## 3. A rational lower certificate

Set $g(u)=-R f'(Ru)$, so $\int_0^y g=1$ and $g$ and its first
seven derivatives vanish at $y$. Then (2) gives
\[
 \mathcal E(f)/R^2=\mathcal J(g)=
 \sum_{r=0}^{8} w_r\int_0^y u^r(1-u)^{r+3}|g^{(r)}(u)|^2\,du,\quad
 w_r=\frac{2\binom9{r+1}}{r!(r+3)!}.
\]
For polynomials $P_r$ satisfying
\[
           \sum_{r=0}^8(-1)^r(u^r P_r(u))^{(r)}=1,
\]
integrate against $g$ by parts. No boundary terms occur, by the
factor $u^r$ at zero and the specified vanishing at $y$. Weighted
Cauchy–Schwarz gives
\[
 \mathcal J(g)\ge1/\mathcal D,\qquad
 \mathcal D=\sum_{r=0}^8 \frac1{w_r}\int_0^y
                 \frac{u^r P_r(u)^2}{(1-u)^{r+3}}\,du .
\]
The eight rows of [nine_pay.txt](nine_pay.txt), in order $1,\ldots,8$,
are ascending-power coefficients of $P_r$ times $10^{25}$. The identity
determines $P_0$. Run **py -3 -B nine_pay.py** to check the identity and
the exact rational integrals apart from one logarithm. For the latter
split $\log(1/(1-y))=3\log2+\log(1/(8(1-y)))$ and use 130 terms of the
positive odd series with geometric upper tail. The program gives
$\mathcal D<.224569220032$ and
\[
 \mathcal J(g)>4.452970001238,\qquad
                       9\mathcal E(f)>.770150137231.                       \tag{3}
\]
It is the **additional** unshifted square on the indicated
refinements for a correction of amplitude one. Scale the last bound
by the squared amplitude for any scalar multiple. The auxiliary
nine_poly.py generates guesses only.

## 4. Constructive upper for the scalar variational problem

Separately run **py -3 -B nine_upper.py**. It writes nothing and
uses exact rational arithmetic. Use the 48 trial functions
$g_i(u)=y^{-1}(1-u/y)^{9+i}$ on $[0,y]$ and zero thereafter,
$i=0,\ldots,47$. Their integrals are $1/(10+i)$ and they vanish
to the required order. Form the Gram matrix $M$ of $\mathcal J$
and column $b$ of integrals. Each entry uses the finite binomial
expansion of $(1-yw)^{r+3}$ after $u=yw$, then
$\int_0^1 w^p(1-w)^q\,dw=p!q!/(p+q+1)!$. Since the functions are
independent and $w_0>0$, the matrix is positive definite. The code
computes $b^\top M^{-1}b$ by elimination with positive pivots.
The vector $M^{-1}b/(b^\top M^{-1}b)$ supplies the opposite bound:
\[
 4.452970001238<\inf\mathcal J\ \le\ (b^\top M^{-1} b)^{-1}
 \le 4.487503942907 .
\]
This upper bound is for the scalar functional with angular weight
$(R-T)^2$, **not** for the actual prime square that was bounded
below by AM–GM. Thus the small width near the top is not, by
itself, a small price in the most direct multiplier model. Any
improvement should exploit slot dependence or a cancellation before
taking the square.
