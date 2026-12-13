# The signed bound (G) fails for the V1 weights

2026-12-12. This argument concerns the weight and the two numerical targets in [short-spectrum.md](../short-spectrum.md), SHA-256 01a3cf0cefe5c7f4947922b016c120739f29287d638ebb0d63b8b5e6212499ef. It leaves the conditional implications proved there intact. It does not apply to a different spatial weight or to a different multiple selector.

## A finite necessary sign test

For the exact V1 weight $W$, put
\[
  F(j)=\int_0^j W(u)W(j-u)\,du,\qquad
  A_{j,N}=\frac1N\sum_{\substack{m+n=jN\\(mn,N)=1}}
  \Lambda(m)\Lambda(n)W(m/N)W(n/N).
\]
The arithmetic identity in V1 gives $C_N=(N/\varphi(N))B_N=\sum_{j\ge1}(2-j)A_{j,N}$. Since $A_{j,N}\ge0$, truncation at any fixed $J\ge2$ gives an upper bound.

For each fixed $j$ the mean of $A_{j,N}$ over the even integers in $[X,2X]$ tends to
\[
                    \frac{2j}{\varphi(2j)}F(j).
\]
To see this, $N=(m+n)/j$ is even exactly when $m+n\equiv0\bmod 2j$. The unit condition costs $o(1)$ in each normalized sum. If a prime divides $m$ and $N$, then it divides $n$ as well, and both nonzero von Mangoldt weights require powers of the same prime. For each $p\mid N$ there are $O_j(\log X)$ choices for $m=p^k\le2jX$ and at most one $n$ per choice. The total normalized cost is $O_j(X^{-1}\log^4 X)$.

For each reduced class $r\bmod 2j$, the measures $X^{-1}\sum_{m\equiv r}\Lambda(m)\delta_{m/X}$ converge on bounded intervals to $du/\varphi(2j)$ by the prime number theorem in fixed arithmetic progressions. Nonunit classes have zero limiting mass. A matching statement is [OAI.SevenEighths.PNT.residueClass_ratio_tendsto, lines 30–40](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/DirichletL/PrimeCounting/Progressions.lean#L30-L40). Take product measures in classes $r,-r$ and sum over the $\varphi(2j)$ classes. Bounded weights and a boundary of area zero justify passage to the limit by rectangle approximation. In coordinates $x=m/X=vu$, $y=n/X=v(j-u)$, the Jacobian is $jv$, $v=N/X\in[1,2]$ and $0<u<j$. The factor $1/N=1/(Xv)$ cancels $v$. Division by the even count $X/2+O(1)$ gives the claimed factor. No pair conjecture is needed.

The certificate below gives
\[
 F(1)<0.254,\qquad
 \sum_{j=3}^{4096}(j-2)\frac j{\varphi(2j)}F(j)>0.284.
\]
Consequently
\[
 \limsup_{X\to\infty}\ \operatorname{Avg}_{X\le N\le 2X,\ 2\mid N} C_N
 \ \le\ 2\left(F(1)-\sum_{j=3}^{4096}(j-2)\frac j{\varphi(2j)}F(j)\right)<-0.060.
\]
In particular, arbitrarily large even $N$ have $B_N<0$. This sign obstruction is unconditional for the arithmetic sum. Under the Dirichlet GRH input and the transfer estimates of V1, either proposed lower bound on $Q_N(T,R)$ would instead imply eventual $B_N>0$. Thus both proposed versions of (G) fail in that setting. No negative conclusion follows about binary Goldbach.

## Ball arithmetic certificate

The [integral for $K_\nu$](https://dlmf.nist.gov/10.32#E9) gives, with V1 normalization,
\[
 g(y)=\frac{K_{iy/2}(1)}{2\pi},\quad
 M(s)=\frac{K_0(2\cos s)}{2\pi},\quad
 a=\frac{M(1/2)}{2M(3/2)},\quad
 W(u)=\frac{g(\log(u/a))^2}{M(1/2)\sqrt{au}}.
\]
The formula for $M$ follows by convolution at imaginary $s$ and analytic continuation to $|\Re s|<\pi/2$. All powers of $2$ and $\pi$ are included. In particular $a=0.0369853089973448804\ldots$.

Set $b=5/8$, $c=\cos(2b)>0$, $G=K_0(c)/(2\pi)$ and $D=bG+e^{-c}/(4\pi c)$. On translating the defining Fourier line by $-i\operatorname{sgn}(y)b$ we obtain
\[
 |g(y)|\le G e^{-b|y|},\qquad |g'(y)|\le D e^{-b|y|}.
\]
For the derivative, use $|t\pm ib|\le |t|+b$ and $t\le\sinh(2t)/2$ for positive $t$. Every interval $[l,r]$ of positive $u$ is enclosed by evaluating $g$ at the midpoint of $[\log(l/a),\log(r/a)]$, then adding the derivative bound on that whole interval times its half-length. Bounds on the positive denominator use its two endpoints. There is no quadrature assumption on values between nodes.

The script uses 512 equal subintervals of each dyadic band $[2^{-k},2^{1-k}]$, $1\le k\le18$. It bounds $F(1)$ from above using twice the integral on $[0,1/2]$. On the omitted band $[0,\delta]$, $\delta=2^{-18}<a$, the mass of $W$ is at most
\[
 \frac{G^2}{M(1/2)}\frac{(\delta/a)^{2b+1/2}}{2b+1/2}.
\]
Multiply by the upper bound on $W$ on $[1-\delta,1]$. For the lower bounds on $F(j)$, $j\ge3$, use the disjoint pieces $[\delta,1]$ and $[j-1,j-\delta]$ and ignore the rest. The first interval's mass is collected in bins of width $1/32$. On each bin use the reflected interval lower bound on $W(j-u)$. For $j>64$ a single reflected interval $[j-1,j]$ suffices. Negative terms beyond the fixed integer cutoff are discarded before any limit is taken.

Script · [Default enclosures](alias-cert.json) · [Finer grid](alias-cert-refined.json). Both runs used python-flint 0.9.0 with 112-bit Arb enclosures. The default signed upper bound inside the parentheses is below $-0.03097$ and the finer one is below $-0.03338$. These are upper bounds, not approximations to the full infinite sum. The [floating-point exploration](alias-test.py) is separate and carries no certificate value.

Run from this directory with the included isolated dependency directory, or install python-flint 0.9.0 into a local Python environment. The script uses no network access.

    py -3 -I -B -X utf8 alias-cert.py
    py -3 -I -B -X utf8 alias-cert.py 1024 64 4096 20

Both runs asserted the displayed rational inequalities before writing the values. This is a paper proof with a finite computer-assisted interval check. It has not been translated to Lean.
