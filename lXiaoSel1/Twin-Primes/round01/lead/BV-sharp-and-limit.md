# R1 / lead — sharpening the literal annulus and testing a variable-cutoff escape

**Scope.** Independent check of [R1-BV](../sieve/r1-bv.md) and [the root's recurrence](../root/annulus-budget.py), followed by a paper strengthening and an iterated-limit diagnostic. Uses the [finite contract](B1-contract.md) notation, in particular \(t=\mathfrak S_2/\log X\), \(M_0=X/\log X\), \(H=tM_0\). No RCI or twin-prime assumption.

## A. Classical sieve inputs and cross-check

I checked [Motohashi, Lectures on Sieve Methods and Prime Number Theory](https://www.math.utoledo.edu/~codenth/Spring_13/3200/NT-books/Lectures_on_Sieve_Methods_and_Prime_Number_Theory-Motohashi.pdf#page=90), printed pp. 45, 58, 71, 78, (2.2.1), (3.1.1)–(3.1.2), (3.2.10)–(3.2.12) and Theorem 9, and the ordinary Bombieri–Vinogradov statement in [Pascadi (1.1)](https://arxiv.org/html/2505.00653v2#S1.E1). The latter is an absolute-value sum for a fixed coprime residue; no exponent exceeding \(1/2\) is being imported. The former normalizes the multiplicative local density by \(g(d)=\delta(d)/d\), so the dimension-one requirement is a bounded discrepancy for \(\sum g(p)\log p\) from the logarithmic interval length. The shifted sequence \(m=p-2\) gives \(g(d)=1/\varphi(d)\) for odd \(d\), zero on even \(d\); this is nonnegative and multiplicative, \(g(p)\le1/2\), and differs from \(1/p\) at odd primes by \(1/(p(p-1))\). The interval count \(Y=\pi(2X+2)-\pi(X+2)\) is used in the progression main term. The sum of absolute remainders follows by subtraction of endpoint errors in (1.1) at residue 2. The entire interval of integers instead uses \(Y=X\), \(g(d)=1/d\) and \(O(1)\) error per modulus.

Set \(z=\lfloor X^h\rfloor+1\). At depth \(y=X^\theta/\log^B X\), \(s=\log y/\log z\to\theta/h\); all applications below have \(\theta/h>2\). Fix sufficiently large \(B\) to make both remainder sums \(o(H)\): take \(\theta=1/2\) on the shifted-prime sequence, \(\theta=1\) on the integer sequence, and apply (1.1) with exponent 4 plus margin in \(B\). Mertens' product and the ratio of the two local products, namely \(2\prod_{2<q<z}(1-(q-1)^{-2})\to\mathfrak S_2\), give the same formula in normalized units:
\[
 \frac{e^{-\gamma}}h f(\theta/h)+o(1)
 \le Q_h\le
 \frac{e^{-\gamma}}h F(\theta/h)+o(1),\qquad
 Q_h=\begin{cases}N(R_h)/H &\theta=1/2,\\ |R_h|/M_0 &\theta=1.\end{cases}
\]
Here \(f=\varphi_0\) is increasing on \([2,\infty)\), \(F=\varphi_1\) decreasing, and \(f\le1\le F\). This also verifies the sieve seat's intentionally shorter depths \(y_h=X^{4h}/\log^B X\), \(h=1/8,1/32\), since they are admissible for both sequences. I checked the factor \(1/2\) in the integral for \(e^{-\gamma}F(4)\): \(2\log u\le u-1/u\) gives \(\int_1^2\log u/(u+1)\,du\le (1-\log 2)/2\). Subtraction signs and rate denominators in that seat's .12 gate are valid.

For the root's independent grid implementation let \(A=s e^{-\gamma}F(s)\), \(B_-=s e^{-\gamma}f(s)\) and \(W=s\omega(s)\) where \(\omega\) is the Buchstab function. All three are nondecreasing; for \(s>2\), the derivative of each is its partner's value at \(s-1\) divided by \(s-1\), the partners being \(B_-,A,W\) respectively. \(W=(A+B_-)/2\) by the same initial data and recurrence. For step \(i\) on grid \(Q\), \(j=i-Q\), the increment is bounded below by the partner at \((j-1)/Q\) divided by \(j\), above by the partner at \(j/Q\) divided by \(j-1\). Integer floors and ceilings in the script go outwards. Initial values match at \(s=2\), and \(A=2\) through 3. The common .499 depth and the normalization by division by .499 are correct. The independent bounds below do not need a numerical grid or a Buchstab asymptotic.

## B. Direct scalar sharpening

Let \(\rho(u)=1\) on \([0,1]\) and \(u\rho'(u)=-\rho(u-1)\) on \(u>1\). The sieve differential equations and initial data give, by successive unit intervals,
\[
 s e^{-\gamma}(F(s)-f(s))=2\rho(s-1)\qquad(s\ge1).
\]
Indeed the left side starts at 2 on \([1,2]\), and its derivative for \(s>2\) is the negative of its value at \(s-1\) divided by \(s-1\). Positivity follows from \(F>f\). Thus \(\rho\) decreases, and \(\rho\) is convex on \([1,\infty)\) because \(-\rho'(u)=\rho(u-1)/u\) decreases there. The identity \(u\rho(u)=\int_{u-1}^{u}\rho(v)\,dv\) for \(u\ge1\) follows by differentiating and checking the starting value. For integers \(j\ge2\), the trapezoidal upper bound gives \((2j-1)\rho(j)\le\rho(j-1)\); in particular \(\rho(7)\le1/135135\). Consequently
\[
 0.56145<e^{-\gamma} f(s)\le e^{-\gamma} F(s)<0.56147\quad(s\ge8).
\]
For a reproducible elementary rounding certificate, put \(n=256\), \(G=H_n-\log n-1/(2n)\), where \(H_n\) is the harmonic number (not the count scale). Trapezoidal errors for \(1/u\) on the intervals of integers starting at \(n\) give
\(0<\gamma-G<1/(12n^2)+1/(6n^3)\) by summing the individual bounds \(1/(6k^3)\). Use \(\log n=8\log 2\), where \(\log 2=2\sum_{j=0}^{9}(1/3)^{2j+1}/(2j+1)+r,\ 0<r<2(1/3)^{21}/(21(1-1/9))\). The alternating exponential series through degrees 11 and 12 at these endpoint bounds gives \(0.561458<e^{-\gamma}<0.561461\). The width at 8 is at most \(1/(4\cdot135135)\). Similarly \(4\log3>4.3944\) by the first ten terms of the logarithm series with \(1/2\) in place of \(1/3\).

Apply A with \(a=1/8\), \(b=1/32\), \(c=a\). In the first lower bound use \(8e^{-\gamma}f(4)=4\log3\); for the other three inputs all limiting sieve arguments are at least 8. Strict slack absorbs every \(o(1)\). For all sufficiently large \(X\),
\[
 \begin{array}{rl}
 T/H&>4.3944,\\
 N(R_b)/H&<32\cdot0.56147=17.96704,\\
 Z/H&<17.96704-4.3944=13.57264,\\
 0<C/M_0&<8\cdot0.56147-1=3.49176,\\
 D/M_0&>32\cdot0.56145-8\cdot0.56147=13.47464 .
 \end{array}
\]
Prime subtraction uses the ordinary prime number theorem and strict slack; \(C>0\) also follows from \(8\cdot0.56145>1\). With these \(L,U\),
\[
 g/t>4.3944/3.49176-13.57264/13.47464>0.2512 .
\]
Thus a one-sided \(\Delta\le0.25t\) would imply \(B>0.0043H\). Equivalently as an alternative sufficient test, for the simple signed composite sum \(\mathcal J\) in [the finite contract](B1-contract.md),
\[
 B\ >\ 1.00124H-\mathcal J.
\]
**Proving \(\mathcal J\le H\) on an unbounded set of scales would suffice. This last estimate is not established.** It is stronger than infinitude; this statement is a paper-level reduction, not a verified prime-pair lower bound.

## C. Why a shrinking roughness threshold can give a misleading advantage

Take a separate family \(a=1/(2n)\), \(b=a/2\), \(c=a\), for integers \(n\ge4\), first holding \(n\) fixed as \(X\to\infty\). Write \(b_X=B/H\) for the normalized twin count (the subscript distinguishes it from the exponent \(b\)). One has \(0\le b_X\le 4+o(1)\): for example upper-sieve \(R_{1/5}\) on shifted primes at \(s\to 5/2\), using \(F(s)=2e^\gamma/s\) in this range. Set
\[
 q_h=|R_h|/M_0,\quad e_h=N(R_h)/H-q_h,\quad \pi_I=|P|/M_0 .
\]
Use the common shifted-prime depth \(\theta=1/2\) also for integers. Both \(q_h\) and \(N(R_h)/H\) are in the same interval of Part A, up to \(o_X(1)\). Thus
\[
 |e_a|\le4\rho(n-1)+o_X(1),\quad |e_b|\le4\rho(2n-1)+o_X(1);
\]
the same bounds apply to \(|q_h-e^{-\gamma}/h|\) since \(f\le1\le F\). Exact subtraction gives
\[
 \frac{\Delta}{t}=\frac{\pi_I-b_X+e_a}{q_a-\pi_I}
                       -\frac{e_b-e_a}{q_b-q_a}.
\]
Here \(\pi_I=1+o_X(1)\), and the denominators multiplied by \(a\) converge to \(e^{-\gamma}\) in the nested-limit sense. Hence
\[
 \boxed{\lim_{n\to\infty}\ \limsup_{X\to\infty}
 \left|\frac{\Delta}{a t}-e^\gamma(1-b_X)\right|=0.}
\]
No monotonicity or convergence of \(b_X\) is assumed. No interchange of limits or theorem uniform in an arbitrarily varying \(n(X)\) is being used. Three consequences:

1. \(\lim_{n\to\infty}\limsup_X |\Delta|/t=0\) **already follows from the classical sieve**, even without any positive lower bound for \(b_X\). Merely reducing the raw normalized advantage by diluting the prime mass cannot solve the problem.
2. \(\lim_n\liminf_X\Delta/(a t)=e^\gamma(1-\limsup_X b_X)\). A fixed gain below the coefficient \(e^\gamma\) in this criterion is equivalent to a positive subsequential lower bound of order \(H\) for twins, not merely to an unscaled small advantage.
3. \(\lim_n\limsup_X|\Delta|/(a t)=0\) is equivalent to \(b_X\to1\), the dyadic Hardy–Littlewood asymptotic in these units. Asking for that much cancellation silently raises the target.

**Decision:** retain the explicit fixed-cutoff one-sided test. A different mechanism must estimate signed, prime-sensitive information on the all-large-factor set; unit conversions and population dilution do not pay that debt.
