# LD44 · Additional lower rows in the returned strip

Internal paper proof, the two shifts \(h=\pm2\) separately. The sample is always
\(X<n\le2X,\ n+h\) prime, with normalization \(H=\mathfrak S_2X/\log^2 X\). We keep [B32 §§1–3](../../community/batch32/descent.md), its p-selection convention, the extension [R97-L2](../literature/hinge.md) and both of their pair-only allowances. No change of quotient weight is required. This is an improvement of an **upper** bound on a composite sum; no positive lower bound on twins follows.

## 1. Old cost as a strip paid from farther left

Use B32 notation. Write
\[
 x=\log_X p\in[1/75,1/7],\quad d=.6-x,\quad
 a=d/4.2,\quad \ell=\max(.2-x,d/4),\quad b=.21(1-x),
 \qquad \sigma_p=((p-1)(1-x))^{-1}.
\]
For \(N_p(a)\) count n divisible by p, cofactor rough through \(X^a\), in H units. B32 gives the upper price \(k_{4.2}(x)\) in units \(\sigma_p\), with \(o(1)\) total positive error. For each \(a<v<b\), write
\[
 T_0=\begin{cases}.6&v<\ell,\\
 \min((1+x+v)/2,\,1-3(x+v)/2)&v\ge\ell,
 \end{cases}\qquad
 s_0=\max\{2,(T_0-x-v)/v\},\qquad f(s)=2\log(s-1)/s .
\]
Here f is the linear lower response with the Euler factor removed, used only at \(2\le s\le4\). Then
\[
 k_*(x)= k_{4.2}(x)-(1-x)\int_a^b f(s_0)\frac{dv}{v^2} .              \tag{1}
\]
On the first segment this follows by differentiating \(k_{d/v}\): the density in \(dv/v\) is \(2(1-x)\log(d/v-2)/(d-v)\). On the second segment the response stops at exactly B32's \(v_*=\min((1-x)/5,(2-5x)/9)\). In particular the first segment is **already included**, not a new benefit.

We need (1) also as a real lower sieve on each selected subinterval of the strip. Mark q, the least prime of \(m=n/p\), with \(v=\log_X q\). For \(v>\ell\) B32 (3) supplies the lower sieve of level \(T_0-x-v\) for \(P^-(m/q)>q\) when \(s_0>2\); for \(s_0=2\) simply use zero. For \(a<v<\ell\), append q as the **first** entry of the old upper list at level d. Indeed \(3v<d\), and a lower list at residual level \(d-v\), with entries no larger than v, gives precisely the remaining odd-position cubic tests after this insertion. Thus [R95-L1 §1](../../round95/literature/strong-quotient.md) applies if \(x\le2/15\) by \(2x+\ell\le.4\). For larger x, \(x+\ell,2\ell\le4/15\) and the square tests permit [square-cap §1](../../community/batch30/square-cap.md) as in B32. This is a packing argument, not an equality of actual rows drawn from different estimates. The coefficient selecting p stays in its own slot. Powers of a marked prime cost \(o(H)\) since both marks exceed a fixed power. The distribution, compact-cell reduction and limits of margins are as in B32. Mertens in q gives exactly the density in (1). Arbitrary fixed finite subintervals or boxes inside either segment can be used, by taking the same p selection throughout and summing the deficiencies. No leastness of p is imposed at any stage.

## 2. One new bid and a common allowance

On a fixed box on which [LD43 §§1–2](branch.md) certifies the two marks p,q and a lower list through q of residual level at least \(T-x-v>2v\), we can use \(s_1=(T-x-v)/v\) if \(s_1>s_0\), taking \(T\le.622\). This is a bid for that **whole** lower sieve on the given box. Both ratios are below 4 since \(v\ge d/4.2\). The residual rough integer \(m/q\) stays on the true shifted-prime input; there is no condition that it be prime. If \(\Delta(x)\) is any lower bound on the resulting extra integral
\[
  (1-x)\int_a^b [f(s_1)-f(s_0)]_+\frac{dv}{v^2}
\]
(put the integrand equal to zero where there is no bid), capped by .119, then
\(N_p(b)\) has upper price \(k_*-\Delta\). This follows by subtracting the disjoint true q rows from \(N_p(a)\); equality at the end faces has zero limiting price. In particular the same upper price applies to B32's cumulative \(A_p(t)\) on \(0\le t\le t_b=\log(79/21)\), because the smaller cofactor prime exponent there is at least b. We also have \(t_b<\log4<T_{\rm end}=\log((1-2x)/x)\).

In B32 (5), including the extension to \(0\le\lambda\le.72\) in R97-L2, the refund **per unit \(4dx\)** can be taken as
\[
 \Delta(x)\{g_x(.182)-g_x(t_b)\},\qquad
 g_x(t)=(\rho_x(t)-4\lambda u(1-u))_+,\quad u=1/(1+e^t).              \tag{2}
\]
Indeed we use only the closed interval \([.182,t_b]\) in the decreasing-weight Abel formula. There the old cap was flat at \(k_*\), since \(3.36<k_*<3.832\) and \(3.832/3.24331-1<.182\). The pair debit \(E_X\) is unchanged. The pair debit \(Q_X\) also survives because the lowered cap is still \(>3.24\) and B32's bound \(m_p+4t\) is independent of it. Thus on \([.25,.81]\) the simultaneous extra \( (3.24-m_p-4t)_+\) is still allowed (R97-L2 §1). Other parts of the old cap can simply be kept. The multiplier refunds of R97-L3d concern the quotient allowance, not this Abel term.

Put \(z=.091\). On \(i/N\le x\le(i+1)/N=:e\), the credit factor in braces in (2) is at least
\[
 h_i(\lambda)=1-z-\frac{(e-z(1-e))_+^2}{2e(1-e)}
                 -\lambda(1-z^2)-(.42-4\lambda\cdot .21\cdot .79)_+ .
 \tag{3}
\]
Indeed \(\tanh(.182/2)<z\), g decreases, and at fixed z the square penalty is increasing in x wherever nonzero (write \(x/(1-x)\) as a single variable). At \(t_b\) the penalty vanishes. Since (3) decreases in \(\lambda\), \(h_i(.72)\) works uniformly. A new optimization of the multiplier should use (3) **instead of** the uniform credit, not in addition to it.

## 3. Integer certificate

[Strip44.cs](Strip44.cs) uses the exact allows/explore routine of [Prefix43.cs](Prefix43.cs), now with depth three and up to five labels. For every x cell \([i'/1000,(i'+1)/1000]\), \(13\le i'\le142\), and v cell \([(q'-1)/1000,q'/1000]\), \(108\le q'\le205\), declare \(P=i'+1,\ Q=q'\). Search heights \(t=622,\ldots,570\) for which \(t-P-Q>2Q\), testing the lower list of level \(t-P-Q\) and cap Q. Save the first success, or zero. The extra one-label column is diagnostic only. The resulting [strip44.txt](strip44.txt) covers 50,259,398 calls.

For the lower integral [strip44.py](strip44.py) uses \(N=42000\) and \(L_0=10^9\) (Q in the code). An x tick i and v tick j stand for closed cells with lower endpoints \(i/N,j/N\). Start j at \(\lceil(3N/5-i)/4.2\rceil\); try through \(205N/1000-1\) and retain only positive extra heights. Take \(P=\lfloor i/42\rfloor+1,\ Q=\lfloor j/42\rfloor+1\). In units \(1/(2N)\), use
\[
 U=84t-2(42P-i+42Q-j).
\]
This subtraction is needed: the residue actually certified is only \((t-P-Q)/1000\), so we may take the *effective* T on this cell to be \(U/(2N)\), not necessarily \(t/1000\). Define H in the code (here a local integer only) by rounding \(2N\max(T_0,x+3v)\) **up** as follows. Use \(2(i+3j+4)\) for the second entry. For the first, use \(6N/5\) if the v cell ends no later than the smallest \(\ell\) in the x cell; \(2N-3(i+j)\) if it starts at or above the largest \(\ell\); otherwise \(5N/4\). At an exact jump ignore the null boundary. Keep \(U>H\); all retained cells end at or below the smallest b.

Write \(B=U+H-4(i+j),\ C=4j\). Then \(B/C\) bounds \((s_1+s_0)/2\) from above. On \([2,4]\),
\[
 f'(s)=2(s/(s-1)-\log(s-1))/s^2
\]
is positive, decreasing and convex: the two factors in this product are positive decreasing convex functions (for the numerator difference use derivative \(-s/(s-1)^2\)). The integral of \(f'\) on \([s_0,s_1]\) is at least the length times \(f'(B/C)\) by Jensen. Thus a lower bound for the extra integral in this cell is
\[
             f'(B/C)\,(N-i-1)(U-H)/(2(j+1)^3).
\]
The test \(2(B-2C)\le B\) verifies \(B/C\le4\). Use B32's atanh upper arithmetic for \(\log(B/C-1)=2\operatorname{atanh}((B-2C)/B)\), with the same 100-unit allowance at scale \(L_0\); the initial ratio is at most \(1/2\). Use floor divisions for the indicated derivative and cell price at the same scale. All Numpy products fit signed 64 bits: the odd-power step is bounded by \(10^9(45000)^2\), the slope numerator by \(4\cdot10^9(4\cdot8610)^2\), and the final multiply by \(4\cdot10^9\cdot42000\cdot(84000/18)\). The largest summed credit before (3) is .036152907, well below .119.

Run python -B strip44.py (add --replay to recompute the C# file). The code's build() returns the lower \(\Delta_i\) in \(10^{-9}\) units; credit(i,gain[i],lam) returns the rational amount to **subtract** inside the multiplier choice at tick i, i.e. before multiplying by \(4/N\). Uniformly using .72 instead, the following are safe upper prices for \(\limsup(U_{1/V_0}+E_X+Q_X)\) of B32 on squarefree two- and three-prime n, \(1/V_0<\log_X P^-(n)\le1/7\). Start from the respective right columns of [R97-L3d](../literature/reverse43.md) and subtract only whole x cells. Units \(10^{-10}\). M has no Li input; I and II have the respective separate preprint inputs of LD43.

| \(V_0\) | uniform credit | M | I | II |
|---:|---:|---:|---:|---:|
|75|11858540|19115092804|19100661100|19058307023|
|60|11488332|18593930375|18579845011|18537914316|
|55|11299976|18360108456|18346304707|18304804481|
|50|11059257|18074679199|18061301291|18020582292|
|45|10738126|17730382800|17717623196|17678177448|
|40|10297023|17297527483|17285674496|17248173971|

No full-sample signed statistic or large-least-factor remainder is repriced by this deduction.
