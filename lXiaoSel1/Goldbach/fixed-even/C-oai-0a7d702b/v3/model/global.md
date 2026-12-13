# One sequence with infinitely many empty even sums

12 December 2026. V3, internal mathematical draft. The examples below are weights on integers. They have no asserted Euler product, zero process or prime support. This is a limitation of specified inputs to the two-prime problem. The prime problem stays open.

## 1. Statement

Write $P(x)=1_{\mathbb P}(x)\log x$, $\lambda(x)=(-1)^{\Omega(x)}$ with multiplicity, $R_t(x)=1_{p\mid x\Rightarrow p>t}$ with $p$ prime, $C_t=\prod_{p\le t}(1-1/p)^{-1}$ and
$$
D(m)=\prod_{p>2,\ p\mid m}\frac{p-1}{p-2},\qquad
S_N=2D(N)\prod_{p>2}\left(1-\frac1{(p-1)^2}\right).
$$
At scale $N$ set $L=\log N$, $\ell=\log L$, $z=\exp(L/\ell^\nu)$ for any one fixed $\nu>1$. Choose either $y=1$ throughout (full parity) or $y=z$ throughout (localized parity).

For each choice there is **one** $A:\mathbb N_{>0}\to\mathbb R_{\ge0}$ with $A(x)\in\{0,\log x\}$ and an increasing infinite sequence of even $N$ with the following properties. All parameters called fixed below may be chosen after the construction. All interval errors refer to absolute length budgets on $(0,N)$, not relative errors on short intervals.

* For each selected $N$, $A(x)A(N-x)=0$ for every $1\le x<N$. On the central half every selected point is coprime to $N$ and $z$-rough. Globally, each sufficiently large selected composite $x$ has least prime factor exceeding $\exp(\log x/(\log\log x)^\nu)$.
* For every fixed modulus $W$ and reduced class $r$, at **all real scales** $X\to\infty$,
$$
 \sum_{x\le X,\ x\equiv r\bmod W} A(x)
 = X/\varphi(W)+O_{W,B}(X/\log^B X)
 \quad(B>0).
 \tag{1}
$$
* Fix $0<\delta<1/2$, $B>0$ and $W\ge1$. Take $\mathcal B=\{1\}\cup\{b\le z:b\ {\rm prime},\ b\nmid NW\}$. With $x$ summed over integers in an interval $I\subset(0,N)$, the following holds along the selected sequence:
$$
\sum_{b\in\mathcal B}\sup_{a,r,I}\frac aN
\left|\sum_{\substack{x\in I,\ a\mid N-x\\ x\equiv r\bmod Wb}} A(x)
-\frac{|I|}{\varphi([a,Wb])}\right|\ll_{W,B,\delta,\nu} L^{-B}.
\tag{2}
$$
Here $a\le N^{1-\delta}$, $(a,Nb)=1$, $r$ is a unit modulo $Wb$ with $r\equiv N\bmod(a,W)$, and $r\not\equiv N\bmod b$ if $b>1$. Brackets denote lcm. This is a sum of suprema.
* For the slope test take $W=1$ in $\mathcal B$, $N^\delta\le k\le N^{1-\delta}$, $(k,Nb)=1$, and, for $b>1$, $r\not\equiv 0,N\bmod b$. Then
$$
\sum_{b\in\mathcal B}\ \sup_{k,r,I}\frac{k}{N}
\left|\sum_{\substack{q\ge1,\ x=N-kq\in I\\ x\equiv r\bmod b}}
 A(q)A(x)
 - (1-\lambda(k)R_y(k))\frac{S_N D(k)D(b)|I|}{k\varphi(b)}
\right|\ll_{B,\delta,\nu}L^{-B}.
\tag{3}
$$
The same estimate holds with $P(q)A(x)$. For prime $b>1$ the factor $D(b)/\varphi(b)=1/(b-2)$ matters even when $b=3$. In particular $b=1$ gives the full interval and all subintervals, with one sequence on both axes. Both versions have twice the benchmark for every prime slope $k$ in range coprime to $N$. In the localized version slopes with a factor at most $z$ have the ordinary benchmark. The unrestricted full-parity row formula is asserted only in the full-parity version. No claim for unweighted counts uses this log-weighted normalization.
* For every fixed real smooth $W_0$ compactly supported in $(0,1)$,
$$
 \frac1N\sum_{x<N}A(x)^2 W_0(x/N)^2
 = L\int W_0^2+\int W_0(u)^2\log u\,du+O_{W_0,B}(L^{-B}).
\tag{4}
$$
Here and below the implicit constants can also depend on the fixed construction. Equation (4) follows from (2) with $a=b=W=1$ by partial summation, paying one logarithm, since $A(x)^2=(\log x)A(x)$. On this support the nonunits vanish for large $N$.

The [arithmetic estimates](means.md) and [separating tests](separators.md) form part of the proof. The original single-$N$ comparison is [endpoint-test, §3](../../endpoint-test.md). The [rough integer example](../../../C-complete-rough.zh.md) already treats a single scale, sparse log weights and growing progressions. We reuse its analytic ingredients. We need mutual exclusion, a frozen prefix, and the inner row coordinate from that same frozen sequence.

## 2. One extension without changing earlier choices

Take an already fixed prefix $1\le x\le M$ with binary log weights, initially $M=1$ and $A(1)=0$. At stage $i\ge4$ choose a sufficiently large even $N$, with $M<\exp(L^{1/3})<z$, and put
$$
 H=\lfloor N/L^i\rfloor .
$$
Impose $z<H<N/4$ and $N^{1-1/i}<H$. The large thresholds may depend on $i$. A precise diagonal selection is given below. Between $M$ and $H$ set $A(x)=P(x)$. The intended means on the remaining range are
$$
 F(x)= C_z\,R_z(x)\,1_{(x,N)=1}
       \big(1+\lambda(N-x)R_y(N-x)\big),\qquad 1\le x<N.
\tag{5}
$$
By Mertens, $F(x)\le 2C_z\ll L/\ell^\nu=o(L)$. On $x>H$, each nonzero draw is $\log x$ and $\log H\sim L$ at the chosen thresholds.

If $H<x<N$ has a partner $s=N-x\le H$ already selected, set $A(x)=0$ deterministically. For $M<s\le H$ such a partner is a true prime. For $s>z$ formula (5) is already zero at $x$ because $\lambda(s)=-1$. Thus **every forced alteration of a high marginal lies in $N-z\le x<N$**, including all old positive composites. No primality of the frozen prefix is used. The midpoint has zero mean by noncoprimality. For two distinct partners above $H$, choose left, right or neither, with the two selection probabilities $F(x)/\log x$ at their respective points. Their sum is less than one. A remaining singleton gets its own marginal. Use independent choices across these orbits. Set $A(N)=0$. Two low points cannot add to $N$, so the desired exclusion is exact. Every selected composite created now lies above $H$ and is $z$-rough. Monotonicity of $\log x/(\log\log x)^\nu$ for large $x$ proves the global assertion about composites.

## 3. A single choice for all tests

Use every set $E$ obtained by intersecting an interval with one progression in $(0,N)$. The following coefficients are deterministic: $1$, $P((N-x)/k)$ for all $k\le N$ (zero at nonintegers), $\lambda(N-x)$, $R_t(N-x)$ and $\lambda(N-x)R_t(N-x)$ for $1\le t\le z$. We may also include $R_t(x)$ for $1\le t\le N$ and $1_{\mathbb P}(x)$. There are only $N^{O(1)}$ tests, since a progression of larger step than $N$ contributes at most one point and real cutoffs have discrete changes. On $x>H$ a test is the sum of at most $|E|$ independent orbit variables each with range at most $2L^2$, including deterministic zeros. Hoeffding and a union bound give one outcome with all deviations from their actual means at most
$$
 L^4\sqrt{|E|}.
\tag{6}
$$
For nonempty $E$ the individual failure probability is at most $2\exp(-L^4/2)$. This choice does not depend on the later accuracy parameters.

For (2) or the $P(q)$ version of (3), write $j=a$ or $k$. The step is at least $jb$. The changed low prefix costs $O(L^2(H/(jb)+1))$ per test. The deleted high marginals cost $O(L^2(z/(jb)+1))$. After multiplying by $j/N$ and summing over $b$, the total of these errors and (6) is
$$
 \ll L^2\left(\frac{H+z}{N}(1+\log L)+zN^{-\delta}\right)
      +L^4 zN^{-\delta/2}.
\tag{7}
$$
Here $\sum_{b\in\mathcal B}1/b\ll1+\log L$ and $|E|\le N/j+1$. Every fixed inverse log saving follows as $i\to\infty$. In particular one must use the progression spacing at the low end when summing up to $z$.

For the actual two-axis sum, eventually $q<N/k\le N^{1-\delta}<H$. Thus $A(q)=P(q)$ **only when $q>M$ is guaranteed**. Bounding all old $q\le M$ trivially costs at most $ML^2$ per row and at most $zMN^{-\delta}L^2$ in the normalized sum of suprema. This also covers old selected composites. It proves the transfer from the deterministic estimates in [means.md](means.md). For the additional sign and roughness tests without AP summation the same calculation costs $O(L^2(H+z+1)+L^4\sqrt N)$.

## 4. Why the global fixed-modulus law has no gaps

An error $O_B(NL^{-B})$ at a large endpoint cannot by itself be divided by an arbitrarily small intermediate $X$. The choice of $H$ and a diagonal construction address that issue. At each fixed stage $i$ require the deterministic estimate (2) for (5) with $a=b=1$, every $W\le i$, all reduced classes, all intervals and numerical error at most $NL^{-4i}$. This holds for all sufficiently large even $N$ by [means.md](means.md) applied at precision $4i+2$ before increasing $i$. Also require $L^4\sqrt N+2L^2(z+M+1)\le NL^{-4i}$ and $\log H\ge L/2$. All requirements are finite at that stage. If desired choose $N$ from any prescribed unbounded set of even integers.

For fixed $W$ and $B$, using the true prime number theorem in fixed progressions on $(M,H]$ costs $O_{W,B}(H/\log^{B+2}H)$ for the upper endpoint and $O(M\log(2M))$ for everything frozen. For $H\le X\le N$ add the random part on $(H,X]$ using the deterministic bound just imposed and (6). The endpoint $N$ costs $O(1)$. As $H\asymp NL^{-i}$, the error is $O_{W,B}(X/\log^B X)$ uniformly on that upper segment. In particular it holds at the next frozen boundary $M$. On the **next** true-prime segment $(M,H_{\rm next}]$, use that boundary estimate and the prime number theorem at the two endpoints. Monotonicity of $u/\log^B u$ for large $u$ gives the same bound. There is no accumulation from stage to stage, since on each upper segment the older prefix was bounded trivially afresh. This proves (1). The sequence is fixed once all stages have been made. Empty sums and all statistics at earlier selected scales are undisturbed.

The chosen scales can be arbitrarily sparse. There is no uniform claim here for (2)–(4) at every even $N$, or for all AP classes beyond the explicit ranges.
