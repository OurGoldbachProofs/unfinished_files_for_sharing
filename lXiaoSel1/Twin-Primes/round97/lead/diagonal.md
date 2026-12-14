# R97z.7 · A divisibility-line test with neither the prime nor the three-prime row

**An explicit sufficient condition, not a proof of that condition.**
Work in either original direction \(h=\pm2\), separately. Normalize by
\[
 P=1_{\mathbb P},\quad L=\log X,\quad x_d=\log_X d,\quad
 \mathfrak S=2\prod_{\ell>2}(1-(\ell-1)^{-2}),\quad
 H=\mathfrak S X/L^2,\quad [A]=H^{-1}\sum_{X<n\le2X}P(n+h)A(n).
\]
Keep [R97r](smooth.md)'s f, \(G=1-f,\ R(d)=\sum_{e\mid d}\mu(e)f(x_e)\).
In [AL](../repository/parity-partners.md), [AM](../repository/negative-pair-gate.md),
[LD70](../long-divisors/partners.md) write
\(p_0=P^-(n),\ V_*(n)=\sum_{u\mid n/p_0}R(p_0u)^2,\quad
 V_j=1_{\mu^2(n)=1,\,p_0>X^{.206},\,\Omega(n)=j}V_*\).
The two original long-modulus records \(m=1,p_0\) on these \(j=3,4\) rows
give exactly \([V_4]-[V_3]\). Here \(\Omega\) counts with multiplicities.
Neither a negative price for that pair alone nor the conditional bound at the
end would imply a twin-prime lower bound.

## 1. Buy the short identity before removing the target rows

Use the fixed triangle and weight
\[
 T=\{.206<x<y,\ x+y\le .4998\},\quad t=1-x-y,\qquad
 W(x,y)=2G(x)^2+2(G(x)+G(y)-G(x+y))^2 .
\]
Take a fixed real smooth compact cutoff \(\psi\) with \(\psi=1\) on
\([-1/40000,1/40000]\), \(\psi=0\) off \((-1/10000,1/10000)\).
For \(t\) as above put
\[
 F_t(v)=(1-v/t)\psi(v),\quad T_t(u)=\sum_{d\mid u}\mu(d) F_t(x_d).
\]
The remaining signed statistic is
\[
 \mathcal C_X=\left[\sum_{\substack{p q\mid n,\ p,q\ {\rm prime}\\(x_p,x_q)\in T}}
        W(x_p,x_q)\,T_t(n/(pq))\,1_{n/(pq)\ {\rm composite}}\right].           \tag{1}
\]
In each summand use the t belonging to its pair. Repeats in the quotient
are **allowed**. If wanted, for \(u>1\) the composite restriction is just
\(\sum_{1<e\mid u,\,e<u}1/\max(1,\tau(u)-2)\).
Only rows of \(\Omega(n)\ge4\) occur in (1), with no assumption on their
small-prime part and no character or sieve proxy in place of \(P(n+h)\).
In particular, p need **not** be the least prime here.

Let \(V_3^T\) be \(V_3\) restricted by the first two primes lying in T.
The following statements are unconditional on the indicated earlier inputs:
\[
 \begin{split}
 \mathcal C_X+[V_3^T]&=I+o(1),\qquad
 I=\int_T W(x,y)\frac{dx\,dy}{x y(1-x-y)}>.0333500166172245,\\
 \limsup [V_4]&<.0327315451223668,\qquad
 \liminf\big([V_3]-[V_4]+\mathcal C_X\big)>.00061847149 .           \tag{2}
 \end{split}
\]
Thus \(\limsup\mathcal C_X\le .000618\) suffices to make the AM pair
strictly negative in limsup. It does **not** follow just from
\(\limsup\mathcal C_X\le I\) by positivity of \(V_3^T\).

Indeed \(u=n/(pq)>X^{.5002}\). On prime u the two smaller primes p,q
are uniquely determined, and \(T_t(u)=1\). All divisors involving u
are off the support of f; thus \(R(pu)=R(p), R(n)=R(pq)\),
and \(W=V_*\) exactly. To evaluate (1) without the composite restriction,
expand the short d. The modulus \(pqd\le X^{.4999}\) is odd (even d give
zero) and determines p,q,d since the support of d lies below either prime.
Classical Bombieri–Vinogradov at both fixed endpoints gives total error
\(o(H)\); no absolute progression estimate for prime u was used.
The remaining main term before division by H is
\[
 \pi_h \sum_{p,q:T}\frac{W}{\phi(pq)}
       \sum_{d\ {\rm odd}}\frac{\mu(d)F_t(x_d)}{\phi(d)},
 \qquad \pi_h=\sum_{X<n\le2X}P(n+h).
\]
The inner sum is \(\mathfrak S/(tL)+o(1/L)\) uniformly. In fact its bare
coefficients are the convolution of \(\mu(k)/k\) with a sequence w
whose Dirichlet product is
\[
 (1-2^{-1-s})^{-1}\prod_{\ell>2}
    \frac{1-\ell^{-s}/(\ell-1)}{1-\ell^{-1-s}} .
\]
This product has absolutely summable coefficients even with a fixed
small positive power weight: each prime \(\ell>2\) contributes differences
\(O(\ell^{-j-1})\) in degree \(j\ge1\). Its value at zero is \(\mathfrak S\).
Discard \(a>X^{1/100000}\) in w by that bound. For smaller a replace
\(F_t(x_{ak})\) by \(1-x_{ak}/t\) in the k sum; the difference starts
at \(k>X^{1/100000}\), and its sum is smaller than any fixed negative log
power by partial summation and the classical zero-free-region PNT for \(\mu\)
(the linear tail at infinity is summed, not integrated absolutely).
Use \(\sum\mu(k)/k=0,\ \sum\mu(k)\log k/k=-1\).
Now \(\pi_h\sim X/L\) and prime Mertens on the fixed triangle prove the
first identity of (2). The same argument gives vanishing total variation
on **grouping errors by p**, retaining the discrete \(q\)-sum in the main term:
BV was absolute and the uniform model error multiplies a bounded harmonic mass.

## 2. Which line must fail if all odd rows disappear?

Translate (1) to the actual line of [L45](../literature/projection.md),
with p a **label**, not a constraint on the least factor of every row.
Put
\[
 a_{p,k}=P(pk+h)\sum_{\substack{q\mid k,\ q\ {\rm prime}\\(x_p,x_q)\in T}}
    W(x_p,x_q)T_t(k/q)1_{k/q\ {\rm composite}},\quad X<pk\le2X .
\]
Use disjoint consecutive dyads \((Q,2Q]\) starting at \(Q=X^{.206}\)
and ending as soon as \(X^{.2499}\) is covered; p outside T gives zero.
For each prime \(\ell\sim Q\) use the **same** block
\[
 S_\ell(c,d)=\sum_{p\sim Q,k}a_{p,k}e_\ell(d(pk+h)-cp),\quad
 v_\ell(c,d)=e_\ell(dh)+1/(\ell-1),\quad
 Z_\ell=\frac{\langle S_\ell,v_\ell\rangle}{\ell(\ell-2)}
\]
with \(e_\ell(b)=\exp(2\pi i b/\ell)\), both frequencies nonzero and
counting inner product linear in its first argument. Sum only those
\(\ell\le X^{.2499}\) when measuring the line. Then
\[
 \boxed{\quad
  \mathcal C_X=H^{-1}\sum_\ell Z_\ell+o(1),\qquad
  \mathcal E_X=H^{-2}\sum_\ell \ell\,(Z_\ell)_+^2 .
 \quad}                                                        \tag{3}
\]
The coefficients \(Z_\ell\) are real. In particular, the one-sided
**unproved** condition
\[
                     \limsup_X\mathcal E_X\le .00000196           \tag{4}
\]
suffices for the full pair conclusion in (2): Cauchy and
\(\sum_\ell 1/\ell\to\log(.2499/.206)<.194\)
give \(\limsup\mathcal C_X<.000618\).
In the other direction, along any sequence on which \([V_3^T]\to0\),
\[
                    \liminf\mathcal E_X\ \ge I^2/.194>.005733 .    \tag{5}
\]
The same summation is across **all** the stated dyads. No free choice
of an exceptional dyad is made after seeing the rows.

Here are details of the analytic bounds used for (3). For each p,
\(\sum_k(|a_{p,k}|+|a_{p,k}|^2)\ll_{f,\psi} H/p\).
There are boundedly many eligible q per k. For each p,q, apply
the two-root argument of L45 §2 to \(u=k/q\in(X/(pq),2X/(pq)]\).
If \(u/\operatorname{rad}(u)>X^{.1}\), u is divisible by a square
\(>X^{.1}\); the integer count and any fixed divisor-power loss
give a power saving relative to \(X/(pq)\). Otherwise choose the largest
exponent-one prime r of u; it satisfies \(r\ge X^{.3/\omega(u)}\), since
the repeated-prime part is \(\le X^{.2}\). For \(u=br\), the ordinary
two-root upper sieve on \(r,pqbr+h\) costs
\(\ll (1+\omega(b))^2 H/\phi(pqb)\). In this bound b includes any repeats
of p or q. Fourier inversion for \(F_t\), followed by Hölder, bounds
\(|T_t(u)|^j,\ j=1,2\), by a constant times the integral of
\(\prod_{\ell\mid b}\min(2,|\xi|x_\ell)^j\) against a fixed Schwartz
majorant (pay the r factor by 2). Use
\(1/\phi(pqb)\le1/(\phi(pq)\phi(b))\), absorb the polynomial in \(\omega(b)\)
by \(O(2^{\omega(b)})\), and sum the Euler product on primes up to \(2X\).
It grows at most polynomially in \(2+|\xi|\), by splitting the prime
sum at \(x_\ell=(2+|\xi|)^{-1}\) and using weighted Mertens.
Integration gives \(\ll H/\phi(pq)\); then sum \(1/\phi(q)\) on the fixed band.

Set \(D_\ell=\sum_k a_{\ell,k}\), A the block sum and \(C_\ell\) its
restriction to \(\ell\mid pk\). Orthogonality gives exactly
\[
 Z_\ell=D_\ell+\frac{(A-D_\ell)/(\ell-1)-(C_\ell-D_\ell)}{\ell-2}.
\]
Summing absolute errors over a block costs
\(O(Q^{-1}\sum_{p\sim Q,k}|a_{p,k}|)\), since pk has boundedly many
prime factors in that block. Summing proves (3). Also
\(\max_\ell\ell(|D_\ell|+|Z_\ell|)\ll H\), so replacing \(Z_\ell\)
by \(D_\ell\) in (4) costs \(o(1)\). The p-wise total variation in §1
therefore shows that even changing the fixed cutoff \(\psi\) within
its class changes the normalized energy by \(o(1)\).

Exactly as in L45, the complement of the d-row mean and the displayed line
has summed squared norm \(\ll_{f,\psi}(X+Q^3)H\) on each block:
remove \(p=\ell\), sum over **all** c, separate the p's by orthogonality,
permute the nonzero d by p, and apply the additive large sieve to k.
This estimate does not pay (4). Unlike a bound on full signed mass
derived by dropping a positive or negative part, (4) has to control
the surviving positive line on composite quotients themselves.

## 3. Exact shape mismatch, not an assertion about integer fake tables

For the even-only table of [LD69](../long-divisors/even-slice.md), after
labelling p,q in T, the remaining total exponent \(s\) is near t. Its
density on j residual coordinates is
\((1+(-1)^j)d\mu_j^s\), \(d\mu_j^s=dy_1\cdots dy_{j-1}/(j!\prod_i y_i)\).
Write \(\Delta_y F=\sum_{A\subseteq\{1,\ldots,j\}}(-1)^{|A|} F(\sum_{i\in A}y_i)\).
For any of our smooth \(F=F_t\) one has
\[
 \sum_{j\ge1}\int \Delta_y F\, d\mu_j^s=-F'(0),\qquad
 \sum_{j\ge1}(-1)^j\int \Delta_y F\, d\mu_j^s=F'(s).               \tag{6}
\]
Indeed for \(F(v)=e^{i\xi v}\) the positive-s Laplace transform of the
series with multiplier \(z^j,\ z=\pm1\), is
\[
 \exp\left(z\int_0^\infty e^{-a u}(1-e^{i\xi u})\,du/u\right)-1
    =((a-i\xi)/a)^z-1,\quad a>0.
\]
For \(z=1,-1\) the respective inverse transforms are \(-i\xi\) and
\(i\xi e^{i\xi s}\). The interchanges are absolutely justified for the
exponential by using \(\min(2,|\xi|u)\) in the integral, giving polynomial
growth in \(1+|\xi|\) for fixed a. On compact positive s intervals the
same bound holds pointwise: multiply by \(s=\sum y_i\), eliminate one
coordinate paying 2, and sum the exponential series on the others.
This also gives continuity by uniform convergence for bounded frequencies
and justifies inversion against the Schwartz transform of F.
As \(F'_t(s)=0\), the full even-table charge is \(1/t\), **entirely on
composite quotients**. In particular the same signed functional (1)
has limiting price I there, not \(\le .000618\); its j=1 part is zero.
The p,q tagging has measure \(dx\,dy/(xy)\) once in the ordered triangle.
This verifies failure of the signed criterion within the listed shape data.
There is no claim that the shape table represents actual prime labels or
satisfies an integer Fourier theorem. Statement (5) is the corresponding
necessity on genuine sequences.

## 4. Directed prices

Use the same LD65 grid y with \(0\le G(i/10^4)-y_i<3\cdot10^{-10}\)
below .48 and exact G=1 thereafter. At grid points take integer lower and
upper values in units \(10^{-10}\), \(l_i=\lfloor10^{10}y_i\rfloor\)
and \(h_i=\min(10^{10},l_i+4)\), continued by \(10^{10}\).
The enlargement follows [LD70 §3](../long-divisors/partners.md).
The standard-library **py -3 -B diagonal97.py** performs:

* For I, \(N=10000,\ 2060\le i\le j,\ i+j+2\le4998\).
  Lower-bound W by twice the sum of squares of \(l_i\) and
  \((l_i+l_j-h_{i+j+2})_+\) after removing their scale. Multiply by
  \(N/((i+1)(j+1)(N-i-j))\), halve for \(i=j\), and floor each cell
  to \(10^{-18}\). The 192721 cells give 33350016617224573 units.
* For four primes apply the **same** ordered fixed-box upper transfer
  \(K=3.243310\) as [AL §2](../repository/parity-partners.md), to
  the nonnegative original \(V_*\). In the limiting simplex \(s=1\)
  subdivide **all four** coordinates at \(n_0=2000\), with sorted bin
  indices \(412\le i\le j\le k\le r\), sum \(n_0-b\) for \(b=1,2,3\).
  The measure \(dx_1dx_2dx_3\) of the bin before ordering is exactly
  \((1,4,1)_b/(6 n_0^3)\): the sum of the first three unit offsets
  lies in \([b-1,b]\). Divide by the factorial of each group of tied
  indices, since even permutations with the last coordinate preserve that
  measure. Other bins are null or empty. Bound the density by
  \(n_0^4/(ijkr)\). For each of eight sublists C containing the least
  coordinate use
  \[
     R(C)=1-|C|+\sum_{x\in C}G(x)+\sum_{\{x,y\}\subset C}(1-G(x+y)),
  \]
  since \(3\cdot.206>.48\). Use the coordinate endpoints to enclose this
  signed quantity, then square the larger absolute endpoint. Sum, multiply
  by the volume and density bounds, and ceil each cell to \(10^{-18}\).
  The 932008 cells give 10092018685345152 units, **before** multiplication
  by K. This replaces the .035072963856 cap only; it does not alter the
  actual pair, and it uses no subtraction of upper bounds.
* The finite test at \(X=2^{18}\) uses genuine \(P(n+h)\) and labels,
  a gridded f and a deliberately wider toy auxiliary filter on u.
  The exact pairing identity and projection are rechecked, including
  multiple labels per n. It tests algebra, not an asymptotic bound.

As a scale check, using **only** LD70 (1), first line, with (2), an
unconditional consequence on the stated inputs is
\[
 \limsup_X\big(M_X+1.36067 B_X-.175\mathcal C_X\big)
       \le 4.753045909558-.175 I .
\]
Here \(B_X=[P(n)]\) and \(M_X\) is [R97y](deconvolve.md)'s original long
composite-modulus sum including \(m=1\). Under (4) this gives
\(\limsup(M_X+1.36067 B_X)<4.74731780665\). It does not reach
\(2.17586184757\). The new assertion needing proof is the upper estimate
on the **composite** line (or its signed flux), not another estimate on
the orthogonal complement.
