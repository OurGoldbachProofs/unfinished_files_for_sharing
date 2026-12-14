# R94d. A moving quotient sieve on the small least-prime part of LD13

Internal paper derivation. The cited transfer inputs retain their paper/source status. No Lean build, unconditional twin claim, priority claim or publication. Not a strengthening of the independent prime-or-semiprime *lower* bound.

## 1. Price and provenance

Retain [batch30](../../community/batch30/least-band.md) §§1–2,4: \(X<n\le2X\), \(h=+2,-2\) **separately**, \(P=1_{\mathbb P}\),
\(H=2\prod_{\ell>2}(1-1/(\ell-1)^2)X/\log^2 X\), \([g]=H^{-1}\sum_n g(n)P(n+h)\), \(B=[P]\).
Write \(F(n)=\sum_{e\mid n}\mu(e)(1-2\log_n e)_+^2\),
\(V_j(I)=[F1_{\mu^2(n)=1,\Omega(n)=j,\log_X P^-(n)\in I}]\), \(U(I)=V_2(I)+V_3(I)\).
With \(a=.182,\ b=.206,\ e=3/100000\),
\[
 \limsup U((0,a])<3.049925,\qquad \limsup U((0,e])<.000559594.      \tag{1}
\]
The separate product boxes for the first quantity would cost \(>5.0928465\), since their price is \(K=3.243310\) times the ordinary mass in \((1.570262019,1.570262020)\) (batch30 §4 less \(4(.5-b)\)). These are **alternative upper prices**, not a drop in the number of actual hits, and (1) alone still overspends the total target for W.

* **Direct for a subterm:** [Lichtman, Def. 2.1 and Thm 2.2](https://arxiv.org/pdf/2109.02851#page=5), [Thm 2.10, (2.3)–(2.5)](https://arxiv.org/pdf/2109.02851#page=8), BFI and Iwaniec respectively. Insert the marker before applying the signed estimate, use *several* quotient cutoffs rather than demanding the quotient be only p-rough. Intersect with the slot-2 cap and the product price as measures, not as independent estimates of disjoint errors.
* **Direct inputs from earlier papers here:** [LD12 §2 (5), §3](../../round89/long-divisors/riesz.md), [R84c §1](../../round84/lead/joint.md), and batch30 §2. [Pascadi v2 Prop. 4.4](https://arxiv.org/pdf/2505.00653v2) is used through the earlier HB3 routing, not claimed for every arbitrary weight.
* **No direct Lean substitute on this band:** [R93r-A §§1–2](../../round93/repository/lean-triangle.md) reads [TriangleBudget.lean:635–643](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b7915e0f7172b5a939700f953cc5a8b577d6841e/lean/Conjectures/TwinPrimes/ThreePrimeSwitchLoss/TriangleBudget.lean#L635-L643), a true unweighted \(-2\) price on \(x>2/7\). Its least-prime restriction already fails here. That result only enters via the previously paid far-band part of batch30; it is not credited twice. Neither a Liouville estimate on an unconditioned dyad nor a lower bound for a union of layers is an upper bound for the needed marked quotient.

## 2. Conditional cumulative prices, without fixing a prime individually

On any compact subband of \(0<x\le a\) write \(x=\log_n p\) for the least exponent, \(x\le y\le z,\ x+y+z=1\) in a triple, \(t=\log(z/y)\), \(T(x)=\log((1-2x)/x)\), \(d\xi=dx/(x(1-x))\). By the first two product tests in batch30 §2, subsequential hit measures **before weighting** have densities \(0\le u_2(x),u_3(x,t)\le K\) relative to \(d\xi\) and \(d\xi\,dt\). The argument there extends to every such compact band: the actual SW axis lies in \([\epsilon,1/3+o(1)]\), multiplicity is bounded, and the gcd correction is \(O(L^{C'}X^{-\epsilon+o(1)})\), \(L=\log X\). Fixed-cell refinement and these bounds deal with \(\log_n\) versus \(\log_X\), ordering and boundary sets. LD12 (5) removes the lower truncation **after** the limiting estimates.

Set
\[
 A_x(t)=u_2(x)+\int_0^{\min(t,T)}u_3(x,v)\,dv,\quad
 d=\max(4/7-x,(1-x)/2),\quad c=d/(1-x),\quad t_s=\log(s/c-1).
\]
For almost all x and all \(3\le s\le4\),
\[
 A_x(t_s)\le \frac2c\left(1+\int_3^s\frac{\log(v-2)}{v-1}\,dv\right).       \tag{2}
\]
Indeed \(y=(1-x)/(1+\exp t)\ge d/s\) is precisely \(t\le t_s\). The two-prime quotient also meets the cutoff. Count the true prime \(n+h\) first, mark \(p\mid n\), sieve **the quotient** \(n/p\) to exponent \(d/s\). This majorant includes the specified squarefree hits even when \(d/s>x\). It may also count additional hits, or mark an additional divisor; those are allowable. First use fixed cells and rational s, then refine, disintegrate and extend by continuity.

For \(x\ge1/7\), \(d=(1-x)/2\) and \(d/3\le x\), so \(t_3\ge T\); only \(s=3\) is needed. Use the slot-2 routing of [batch30 §2](../../community/batch30/least-band.md), [R84a §2](../../round84/lead/threshold.md), [CI §3](../../round20/sieve/CI-folded.md): the genuine prime input has an HB3 medium axis \(2\sigma\le v\le1/3+\sigma\) or the long-axis case of [R27 §3](../../round27/correlation/axis-lower.md). Place p alone in slot 2; the upper list fits the remaining two slots \(v-\sigma,d-v-49\sigma\) by its square prefixes after reducing the level. Indeed \(d\ge.409,\ 2d+x=1,\ 2d+5x=1+4x<2,\ d+x\le.591<5/8\). The small presieve and slack are taken as there. The cutoff \(d/3\) approached from below has upper coefficient \(2/d\), giving \(2/c\) relative to \(d\xi\).

For \(0<l<x\le u\le1/7\), fix the mark cell and \(D=X^{4/7-u-\delta}\) for a small fixed \(\delta>0\), \(Z=D^{1/s}\). Use the Iwaniec upper sieve at \(D,Z\) on the indexed sequence of quotients, with multiplicity in p (equivalently sum the same universal upper polynomial over each mark), sieving only odd primes. Its dimension-one density \(g(r)=1/\varphi(r)\) on odd squarefree r satisfies (2.3) by [R2-BFI §2](../../round02/sieve/r2-bfi.md). Put \(P_X=\pi(2X+h)-\pi(X+h)\). The total count before sieving differs from \(P_X\sum_{X^l<p\le X^u}1/(p-1)\) by \(O_A(X L^{-A})\) for every A by BV; this error can also be summed with \(1/\varphi(r)\) over \(r\le D\). When \(p\mid r\), replacing \(1/\varphi(pr)\) by \(1/((p-1)\varphi(r))\) costs \(O(X L^{O(1)}\sum_{p>X^l}p^{-2})=o(H)\).

For each well-factorable summand \(\lambda\) of the signed remainder one therefore needs the sum of \(\lambda(r)\) times the fixed-residue π-discrepancy at modulus pr, at both endpoints. Before imposing \(r\mid P(Z)\), the new weight \(1_{\mathbb P\cap(X^l,X^u]}*\lambda\), divided by a constant depending only on l, is well-factorable at level \(DX^u\): in **any** split, the larger slot \(D_i\) is at least \(X^u\); split \(\lambda\) at \(D_i/X^u,D_{3-i}\) and attach p to the former. A coefficient has \(O_l(1)\) possible marked divisors. For the restriction on r only, first twist \(\lambda\) completely multiplicatively for its allowed primes, then enforce squarefreeness by the valuation Fourier argument in R2-BFI §2. Explicitly, the terms \(j^2\mid r,\ j\le L^8\) cost at most \(3^{\omega(j)}\le j^2\) in absolute coefficients of completely multiplicative twists *before* attaching the marker. The tail costs \(O_l(X L^2/L^8)\) from the trivial \(O(X L/(pr))\) and the bounded marker harmonic sum. BFI with A=30 covers all twists and both signs of the fixed residue, with level slack, and Iwaniec has only \(O_\eta(1)\) summands for fixed sieve accuracy \(\eta\). No absolute BFI remainder at level \(4/7\) was used.

After dividing by H, Mertens and (2.5) give the upper coefficient
\(s e^{-\gamma}F_{\rm sieve}(s)/(4/7-u-\delta)\) against \(dx/x\), with an error tending to zero with \(\eta\). On \([3,4]\) the numerator equals \(2(1+\int_3^s\log(v-2)\,dv/(v-1))\). Remove the margins and refine the cells, which proves (2).

## 3. Intersect prices before integrating

The weight of a pair is \(4x(1-x)\); in a triple divide by this to get, from batch30 (2),
\[
 \rho_x(t)=
 \begin{cases}
 1-x/(2(1-x))-(1-x)\tanh^2(t/2)/(2x),& t\le t_1=-\log(1-2x),\\
 2/(1+e^t),&t\ge t_1 .
 \end{cases}
\]
It is nonnegative and decreasing in t, and nonincreasing in x at fixed t (use \(\tanh(t/2)\le x/(1-x)\) on the first branch). Set \(r=2/(cK)-1\), so \(0<r<1/4<\min(T,t_3)\) here. Bound A by \(K(1+t)\) to r, \(2/c\) from r to \(t_3\), (2) from \(t_3\) to \(t_4\), and its last value plus \(K(t-t_4)\) subsequently, truncating every interval at T. Integrate against \(\rho_x\) by parts, retaining the original pair weight on the atom at zero. This uses nonnegative \(-\rho'_x\) and \(\rho_x(T)\), **not** an assertion that the derivative of A is bounded by the derivative of (2). Since \(d/s\le4/21\) on the moving portion, \(z>1/2,\ \rho_x(t_s)=2c/s\) there. Thus the total upper price is \(4\int_0^a P(x)\,dx\) with
\[
 P(x)=K\left(1+\int_0^r\rho_x(t)\,dt\right)
 +\int_3^{\min(4,d/x)}\frac{4\log(s-2)}{s(s-1)}\,ds
 +2K\log^+\!\frac{1-2x}{1-x-d/4}.                                       \tag{3}
\]
Here the second term is zero for \(d/x\le3\); the last term uses a clipped positive logarithm. For \(0<r\le t_1\) the integral is
\((1-x)\tanh(r/2)/x-(1-2x)^2r/(2x(1-x))\); for \(r>t_1\) evaluate this at \(t_1\), then add \(2\log(2(1-x)/(1+e^{-r}))\).

[least_low.py](least_low.py) uses an upper grid in x of spacing \(1/350000\): left x in \(\rho\), right x in r, left x for the decreasing tail log, supported up to \(4/35\). Fubini converts the middle price to \((64/7)\int_3^4\log(s-2)\,ds/(s(s-1)(s+1))\), since \(x\le4/(7(s+1))\); take the right numerator and left denominator with spacing \(1/56000\). Directed integer bounds give the three prices \(<2.726219638,.081265711,.242438722\). The \(10^{24}\) grid uses 24 terms of the atanh series (\(u\le1/3\), series tail \(<10^{-24}\); successive fixed-point power errors \(<5\) units), and the positive exponential through degree 24 at argument \(\le1/2\) (tail \(<10^{-24}\); each term loses \(<2\) units). Pads of 300 and 100 units suffice respectively. At \(X=2^{19}\) a separate integer check of weights and moving cutoffs passed on 5,085/8,521 pair/triple hits for \(-2\), 5,096/8,429 for \(+2\). These samples do not estimate the asymptotic remainder.

## 4. One smaller sufficient test, still open

For \(0<x\le e\) replace the central term of (3) by \(2/c(e)\), integrate the entire middle term to 4, and take the tail at zero, \(2K\log(7/6)\). This proves the second part of (1). The ordinary contribution there is \(> .000286340922\), by integrating just the pair and the triple portion \(t\ge t_1\), at least \(4e(1+2\log(2(1-2e)))\).
For \(W^*=U((e,a])+V_2((b,1])\) subtract **only** the tiny-band price from batch30 (7). Then
\[
 \liminf(B+W^*)>
 \begin{cases}2.74606650& h=-2,\\ 2.74600610& h=+2.\end{cases}
\]
Its ordinary benchmark is \(<2.745975680\). Thus \(\liminf W^*\) not exceeding the corresponding threshold suffices; this has not been proved. In particular \(u_2=2,\ u_3=0\) obeys both (2) and the box bounds, so even the full moving family does not exclude the old \(B=0,\ W^*=3.808-8e\) parity test. The missing input must distinguish actual two-prime quotient hits from this allocation. Later improvements to the *same* cumulative prices, e.g. [square-cap (3)](../../community/batch30/square-cap.md), must enter through an intersection, not by simply adding single-cap rebates.
