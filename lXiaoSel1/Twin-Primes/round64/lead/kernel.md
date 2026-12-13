# R64 · A sharp separable majorization for the Dickman kernel

This is a real-variable lemma, independent of the arithmetic transfer. Let \(c=e^\gamma,\ b=c-1,\ \phi=e^\gamma f\), where f is the probability density in [R63](../../round63/lead/overlap.md). Thus \(\phi=1\) on \([0,1]\), zero to the left, nonincreasing to the right, and \(\int\phi=c\). The point-marking identity \(x\phi(x)=\int_{x-1}^x\phi\) gives \(x\phi'(x)=-\phi(x-1)\) for \(x>1\).

For any nonnegative integrable A,B on the real line,
\[
 \boxed{\quad \iint \min(\phi(y-x),A(x)B(y))\,dx\,dy
                 \ \le\ c\sqrt{\int A\,\int B} .\quad}                 \tag{1}
\]
The constant is sharp by \(A=B=1_{[0,R]}\), \(R\to\infty\), and dominated convergence. In contrast applying \(\min(u,v)\le\sqrt{uv}\) directly need not yield this constant.

## 1. Certificates at one lag

For \(0\le r\le1,\ a=9/4\), set
\[
 p(r)=\max(r^2,1-c(1-r)),\quad
 h(r)=\max\left(r^2,\ \sup_{r\le t\le1,\ t>0}
       \{1-a(1-t)^2/t-2+2r/t\}\right).
\]
Both are nondecreasing, between \(r^2\) and 1, and satisfy
\[
     H(v)-H(r)\le2(1-r/v)\qquad(0\le r\le v\le1,\ v>0).               \tag{2}
\]
For p this follows from the Lipschitz bound 2. For h use that bound for the square branch, and for a candidate at v use the same t at r, paying \(2(v-r)/t\).

At lag z with \(q=\phi(z)>0\), define
\[
 D_z(u)=
 \begin{cases}
 p(u),&q=1,\quad 0\le u\le1,\\
 q\,h(\min(1,u/q)),&0<q<1,\quad 0\le u\le1,\\
 2q-D_z(q/u),&u>1.
 \end{cases}
\]
For \(q=0\) use zero. Then \(D_z(u)+D_z(v)\ge2\min(q,uv)\). If \(u,v\le q\), use the squares; if \(q\le u,v\le1\) both values are q. If \(u<q\le v\le1\) use \(q+u^2/q\ge2u\). Both values for arguments above 1 are at least q. Finally if \(u\le1<v\) we need \(D_z(u)\ge D_z(q/v)-2(q-uv)_+\). This follows by monotonicity or (2) with arguments \(u/q,1/v\).

We will prove
\[
                         \int D_z(u)\,dz \le c u .                    \tag{3}
\]
Rescale A,B reciprocally to equalize their integrals. The preceding pair inequality integrated in x and \(z=y-x\) proves (1) by (3). A zero integral is trivial.

## 2. Elementary bounds for h

Use \(1.780<c<1.782\). For example \(H_{100}-\log100-1/200<\gamma<H_{100}-\log100-1/202\), by summing the successive differences of \(H_n-\log n\) between \(1/(2(n+1)^2)\) and \(1/(2n(n+1))\); \(H_n=\sum_{j=1}^n 1/j\). Exponentiation gives the indicated bounds.

On the three intervals with endpoints \(0,1/2,13/20,1\) respectively, upper bounds for h are
\[
                  r^2,\qquad (11/5)r-17/20,\qquad
                  1-(9/4)(1-r)^2/r.                                 \tag{4}
\]
Indeed the maximized expression is \(2a-1-at-(a-2r)/t\). Its optimum is at \(t=\max(r,\sqrt{1-2r/a})\). When the square root is used its value is \(2a-1-2a\sqrt{1-2r/a}\), at most \(r^2\) on \([0,1/2]\) since \(4a(1-r)^2\ge(1+r^2)^2\). The unrestricted square-root formula upper-bounds the constrained maximum also up to \(13/20\). Its maximum with \(r^2\) is convex and at the two endpoints of the middle interval is at most \(1/4,29/50\), giving its chord in (4). On the last interval \(t=r\) and the displayed formula dominates \(r^2\). In particular \(h(r)\le(3/2)r^2\): on the middle interval subtract the chord, and on the last use \(6r^3+9r^2-22r+9>0\) (the minimum at \((\sqrt{1908}-18)/36\) exceeds .06).

## 3. Integrating the certificate

For \(u>1\), put \(v=1/u\). Since \(p(v)\ge1-c(1-v)\) and \(h(v)\ge1-a(1-v)^2/v\), the left side of (3) is
\[
  2c-p(v)-b h(v)\le c+c(1-v)+ba(1-v)^2/v\le c/v,
\]
as \(ba\le c\). For \(b\le u\le1\), \(p(u)=1-c(1-u)\) and the integral from \(z>1\) is at most b, also sufficient.

If \(0<u\le4/25\), use \(p(u)=u^2\). On \([1,2]\), \(\phi(z)=1-\log z\) and \(a_0=\phi(2)\in(.30,.31)\). The integral of \(1/\phi\) there is at most \((1+1/.30)/2\) by convexity. Thus the cost through 2 is at most \(4.25u^2\), by (4). For \(z\ge1\), \(-\phi'(z)\ge\phi(z)\) on the right by monotonicity and the integral identity; hence on \(z>2\),
\[
 \phi(z)/(-\phi'(z))=\int_{z-1}^z\phi(t)\,dt/\phi(z-1)\le1-e^{-1}<.633 .
\]
Change variable to \(\phi(z)\) on this tail. Its contribution is at most
\[
 .633 u\left(1+\int_{u/a_0}^1 h(r)dr/r^2\right)
            \le .633u(2.25-u/.31),
\]
using \(h=r^2\) up to \(1/2\) and \(h\le1.5r^2\) elsewhere. The combined bound divided by u is below 1.78. At zero (3) is immediate.

For \(4/25\le u\le b\) it remains to check
\[
       \int_{z>1} \phi(z)[1-h(\min(1,u/\phi(z)))]\,dz
                          \ge(1-u)(b-u).                             \tag{5}
\]
For \(u\ge13/20\) integrate only on \(v=\phi(z)\in[u,1]\), where \(dz=-e^{1-v}dv\). Equation (4) gives at least \(3(1-u)^3/(4u)\), enough since \(1.75u^2-2.282u+.75>0\).

For \(4/25\le u\le13/20\) we include the short rational verification explicitly. Restrict to \(31/100\le v\le1\), replace \(e^{1-v}\) by \(P(v)=2-v+(1-v)^2/2\), and use (4). A lower bound for u times the excess in (5) is the polynomial by pieces
\[
 \sum_{j=1}^3\int_{[31/100,1]\cap I_j} P(v)Q_j(u,v)\,dv
          -u(1-u)(391/500-u),                                      \tag{6}
\]
where the successive intervals \(I_j\) have endpoints \(u,20u/13,2u,1\) (empty when reversed), and
\[
 Q_1=\tfrac94(v-u)^2,\quad Q_2=u(37v/20-11u/5),\quad Q_3=u(v-u/2).
\]
For \(Q_3\) we used \(u^2/v\le u/2\). On the four pieces with endpoints
\(4/25,403/2000,31/100,1/2,13/20\), substitute \(u=l+(r-l)x\) for each adjacent pair. If (6) becomes \(\sum_{j=0}^5 c_j x^j\), the six numbers
\(\sum_{j=0}^i c_j\binom ij/\binom5j\) for \(0\le i\le5\) are all greater than the following rational lower bounds, by piece:
\[
          9/10000,\quad 75/10000,\quad 177/10000,\quad 51/10000.
\]
These are the coefficients in the nonnegative degree-five Bernstein basis, whose sum of basis functions is 1; see [kernel_check.py](kernel_check.py) for an exact-arithmetic replay. This proves (5), (3) and (1).
