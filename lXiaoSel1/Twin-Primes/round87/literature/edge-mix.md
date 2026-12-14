# R87 · Endpoint mixing on the fixed-power rough signed list

**Purpose.** The W strip in [rough-labels (9)](rough-labels.md) was genuine. To retain **all** of the signed list with a genuinely fixed cutoff, we use the long-divisor seat's complementary large-prime mark for a fraction of that strip and pay the original small-prime mark for the rest, calibrating that fraction by an incomplete Dickman integral. This appendix specifies the calibration and an independent algebra check. It is not a positive bound on the remaining signed statistic. The small number below bounds only the loss in **replacing one residual by another**.

## 1. Exact residual to be tested

Use the notation of [rough-labels §§1,3–4](rough-labels.md), including \(l(v)=\log_X v,\ P=1_{\mathbb P},\ H=\mathfrak S X/\log^2 X,\ h=\pm2\) separately. Fix
\[
 u=10000,\quad r=20,\quad s=u/2-4r-7=4913,\quad g=40,\quad j=s-g=4873,
 \quad Y=X^{1/u},\quad D=Y^s,\quad J(n)=1_{P^-(n)>Y}.
\]
For \(0\le\lambda\le1\) let \(b(1)=-1\); on primes p use
\[
 b(p)=w(l(p))1_{p\le Y^j}
    +\lambda\,1_{Y^j<p\le\sqrt X}
    +(1-\lambda)\,1_{\sqrt X<p\le Y^{u-j}},
 \qquad
 w(t)=\tfrac12 1_{(.161,.170]\cup(.206,.46]}(t)+1_{(.46,\infty)}(t).
\]
Set b=0 otherwise. Define \(a_\lambda(d)=\sum_{a\mid d,\,b(a)\ne0}\frac{b(a)}{1-l(a)}\mu(d/a)\). The sum includes 1. Put
\[
 {\cal E}_\lambda=
 \frac1{HL}\sum_{\substack{X<dm\le2X\\d>D,\ m>Y}}
       J(dm)\,P(dm+h)\,a_\lambda(d)\log m .
\]
For the rational
\[
 \lambda_0=\frac{24773277327036991668622603815959384680789}{10^{42}}
            =0.024773277327036991668622603815959384680789,
\]
our bridge is
\[
 \boxed{\displaystyle \limsup_{X\to\infty}|R-{\cal E}_{\lambda_0}|<10^{-40}.}   \tag{10}
\]
This is on the \(R=[f']-m_{f'}+o(1)\) scale of [R86b](../../round86/lead/fixed-axis.md), where
\(f'=-P+\sum_{n=pq,\,p<q}w(l(p))\) with both p and q prime and \(m_{f'}=-1+\int_0^{1/2}w(t)dt/[t(1-t)]\).
The decimal .71512 is **a sufficient benchmark**, not an established upper bound on either side. For example \(\liminf {\cal E}_{\lambda_0}\le .71512-10^{-40}\) would imply that benchmark. The remaining support is genuinely rough on both factors d,m with \(d>X^{.4913}\) and \(X^{.0001}<m<2X^{.5087}\). In particular both ends of the original full Möbius expansion have not been added back.

## 2. Why neither the balanced strip nor a terminal correction is missing

Before cutting at D, summing over the full divisor lattice gives exactly
\[
 \sum_{d\mid n} a_\lambda(d)\,l(n/d)
    =\sum_{a\mid n,\,b(a)\ne0}\frac{b(a)}{1-l(a)}
       \frac{\Lambda(n/a)}{L}.
\]
The account of [rough-labels (1)](rough-labels.md) works through \(a\le X^{.5127}\) for the displayed prime labels: higher powers cost \(O(X^{.75635}L)\) in number before normalization, and for \(a\) in support a genuine prime \(n/a\) is \(>Y\). Consequently multiplying by J is harmless on the prime quotient. The weight ratio on such terms is \(l(n/a)/(1-l(a))=1+O(1/L)\), since \(1-l(a)\ge .4873\). All genuine semiprime incidences have upper bound \(O(H)\) by the two-form sieve in [R86 §2](../../round86/literature/smooth-bridge.md), summing over the smaller factor \(\gg X^{.161}\). On prime n the weight is \(-l(n)\). Squares cost \(O(\sqrt X/H)\) after normalization.

For \(n=pq,\ p<q\) prime with \(p\le\sqrt X\), the smaller label for the high strip is selected exactly when \(p>X^{.4873}\). The complementary larger label is selected when \(q\le X^{.5127}\), or \(p\ge n/X^{.5127}\). The discrepancy lies in \([X^{.4873},2X^{.4873}]\). If both factors exceed \(\sqrt X\), charge that dyadic strip separately. The reciprocal mass of each such prime interval is \(O(1/L)\), so the two-form sieve costs \(O(H/L)\). Off these strips the two coefficients add to 1 on every high semiprime, and no extra large mark occurs elsewhere. Thus the full form equals \([f']+o(1)\), uniformly for the mixing fraction. On the long side \(m=1\) costs exactly zero, otherwise \(J(dm)=1\) implies \(m>Y\). Every mark \(a>D\) occurs **only** on this side. No part of a short term with \(d\le D\) is silently placed in the long sum.

## 3. Evaluating the short side

Write \(\gamma\) for Euler's constant, \(\rho\) for the Dickman function, and
\[
 k(v)=e^{-\gamma}\left((u-s)\rho(s-v)+\int_0^{s-v}\rho(t)\,dt\right)
      \qquad(0\le v\le s).
\]
By the short-C estimate proved in [rough-labels §3](rough-labels.md), the limsup error of the short side against its model is at most
\(T=16us\,b_r/(1-b_r)\).
Indeed only \(a\le D\) enter here; \(|b(a)/(1-l(a))|\le2\) on this range. The model is the limit of \(\sum b(a)k(\log_Y a)/((1-l(a))\phi(a))\), namely, by ordinary Mertens on the fixed prime intervals,
\[
 \begin{aligned}
 C_{\rm lo}&=-k(0)+\int_{\alpha u}^{j} w(v/u)\frac{k(v)}{v(1-v/u)}\,dv,
     \qquad \alpha=.161,\\
 C_{\rm edge}&=\int_{j}^{s}\frac{k(v)}{v(1-v/u)}\,dv,\qquad
 C(\lambda)=C_{\rm lo}+\lambda C_{\rm edge}.
 \end{aligned}                                                       \tag{11}
\]
Thus \(\limsup |R-{\cal E}_\lambda-(C(\lambda)-m_{f'})|\le T\). Use \(N=m_{f'}-C_{\rm lo}\). The integrand in \(C_{\rm edge}\) is positive, so the unique exact model-matching choice is \(\lambda_*=N/C_{\rm edge}\). This does not condition on any real prime-pair count. It remains to check \(0<\lambda_*<1\) and (10).

## 4. Rational intervals using only Dickman moments

For \(v\le j\) the bound in LD2 §3 gives \(|k(v)-1|\le (u-s+2)/g!\). Since \(\int_\alpha^{1/2}dt/(t(1-t))=\log(.839/.161)<2\), this shows
\[
 |N-\log((u-j)/j)|\le 3(u-s+2)/g!.
\]
Enclose the logarithm by \(2\sum_{i<20}z^{2i+1}/(2i+1)\), \(z=(u-2j)/u\), with remainder at most \(2z^{41}/(41(1-z^2))\).

Set \(h_0=u-s\) (not the prime shift). For \(t=s-v\in[0,g]\) expand
\[
 \frac1{v(1-v/u)}=\frac1{s-t}+\frac1{h_0+t}
      =\sum_{i=0}^{22} c_i t^i+\text{tail},\qquad
 c_i=s^{-i-1}+(-1)^i h_0^{-i-1}>0.
\]
The integrated tail costs at most \(2(h_0+g)s^{-1}(g/s)^{23}/(1-g/s)\), since \(\int_0^g k(s-t)dt\le h_0+g\). Write \(M_i=e^{-\gamma}\int_0^\infty t^i\rho(t)\,dt\). These are rational: \(M_0=1\), and integration by parts in \(t\rho'(t)=-\rho(t-1)\) for \(t>1\) (zero derivative below 1) gives \(iM_i=\sum_{a<i}\binom{i}{a}M_a\) for \(i>0\). For \(0\le i\le23\) their missing tails beyond g are bounded by \(E_i=2(g+1)^i/g!\), because the successive ratios of \((n+1)^i/n!\) for \(n\ge g\) are below 1/2. Integrating the inner primitive in (11) in reversed order now gives
\[
 \left|\int_0^g t^i k(s-t)dt-
       \left(h_0 M_i+\frac{g^{i+1}-M_{i+1}}{i+1}\right)\right|
 \le h_0E_i+\frac{g^{i+1}E_0+E_{i+1}}{i+1}\quad(0\le i\le22).
\]
All arithmetic bounds above are checked as fractions in **py -3 -B edge_mix.py**, yielding
\(N=0.05081092894019\ldots,\ C_{\rm edge}=2.05103782876319\ldots\),
\(T<1.23\cdot10^{-45}\) and \(0<\lambda_*-\lambda_0<3.0\cdot10^{-44}\).
More precisely the script bounds \(T+(\lambda_*-\lambda_0)C_{\rm edge}<10^{-40}\), as required. There is no asymptotic rate claimed for the \(o(1)\) parts of the argument. In particular a finite dyad need not exhibit this precision.

**Overlap rule.** This supersedes a W-strip accounting only on the *mixed* test. Unmixed, guarded, sparse-n and double-wall alternatives must not be combined by adding their prices. On any disjoint LD3 prefix with largest marked prime exponent below .208, the weight on every allowed prime is unchanged; using that price after imposing J still needs a separate rough-prefix argument. A partial Fourier or modulus restriction is not part of (10).
