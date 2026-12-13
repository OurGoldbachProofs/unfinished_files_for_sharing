# R22 · Two debits in the reverse step of the symmetric upper estimate

**Paper derivation.** Read with the sign conventions of [joint](../../round21/lead/joint.md) and the transfer conventions of [sliding](../../round21/lead/sliding.md). Nothing in the calculation changes the actual gap, the .265 least-factor condition, the mean over the two orientations, or the normalization H. In particular \(F\) here includes **all** semiprimes in the indicated population, not just the unbalanced ones. We retain the sufficiently rounded results of separate certificates below.

## 1. Accounting identity and signs

Let \(P,F,G\) denote primes, two- and three-prime products, respectively, with least prime factor exceeding \(X^{.265}\); put \(I=P+F,\ Y=P+F+G,\ Q=\langle F,P\rangle,\ b=[P,P]\), using average brackets as in [R21](../../round21/lead/joint.md). Write \(T_d=1_{P^->X^d}\), and put
\[
 a=\frac{12}{85},\quad h=\frac{13}{50},\quad
 t(v)=\max\{.6-v,\min((1-v)/2,1-5v/2)\},\qquad \rho(v)=4t(v)/13.
\]
Thus \(t(v)\) has successive pieces \(.6-v,(1-v)/2,1-5v/2\), switching at .2 and .25 on \([a,h]\). Use
\[
 M(n)=\sum_{p\mid n,\ a<v=\log_Xp\le h}T_{\rho(v)}(n/p),\quad
 K=T_a-M,\qquad B=T_h-K.
\]
Only primes are summed. As \(\rho(a)=a,\ \rho(v)<v\) above a, we have \(B\ge0\). Apart from repeated factors, B counts precisely choices of a **non-minimal** marked p with \(x=\log_X P^-(n)\) satisfying \(\rho(v)<x<v\). Its support is rough through \(X^{7/65}\). Coincidences there have negligible mass for either normalized pair estimate: \(O(X^{1-7/65})=o(H)\).

Keep the unaltered second arithmetic test of R20:
\(J=T_{.154}(1-k/2)_+,\ E=T_{.154}(k-2)_+/2,\ K_2=J-E\), with k the number of distinct prime factors in \((X^{.154},X^{.260}]\). Then \(I\le Y\le J\). Consequently
\[
 \begin{split}
 \langle I,Y\rangle
 &\le \langle I,K\rangle+\langle B,I\rangle\\
 &= \langle I,K\rangle+\langle B,K_2\rangle+\langle B,E\rangle
                     -\langle B,J-I\rangle.                         \tag{1}
 \end{split}
\]
Indeed \(Y\le T_h=K+B\); the second line is an exact replacement of the first right-hand side. We do **not** multiply the two signed sieve approximants. Each signed arithmetic term receives an upper test, each against genuine, nonnegative prime-product inputs. The last term is retained only on genuine subpopulations. In particular no assumption on the orientation of individual \(P,F\) correlations is used.

## 2. First signed term and ordinary mass

We redo [sliding §§2–3](../../round21/lead/sliding.md) with the new cutoffs. For \(v>.25\), slot 2 receives the marked prime; \(2t+5v=2\) and \(2t+v\le1\). The residual capacity satisfies \(t\ge.35>1/3\), \(2\rho<t\); the other two ranges use exactly the R21 assignments. At a transition take small slack and lower envelopes; the limiting profiles are continuous. The residual lower-sieve argument is \(t/\rho=13/4\); the upper one is \(.6/a=17/4\). With \(B_0(z)=\int_1^z(\log w)/(1+w)\,dw\) and
\[
 A=\int_a^h\frac{dv}{vt(v)}
   =\tfrac53\log(13/8)+2\log(4/3)+\log(39/35),
\]
we obtain
\[
 \limsup\langle I,K\rangle\le (1+c_2)g,\quad c_2=\log(147/53),\qquad
 g=\tfrac{10}3(1+B_0(9/4))-2\log(9/4)A-.036531016419201.             \tag{2}
\]
Here [raised_folds.py](raised_folds.py) recomputes the second, third and fourth positions, not the gains of the previous cutoff. Cells touching a, .2 or .25 are not charged an improvement. In mesh units let \(U=u+1\) be the upper endpoint index of the first cell and \(V\) the upper endpoint index of the second. In addition to the original decreasing test \(V<u\), require
\(13V<2\max(6R/5-2U,\min(R-U,2R-5U))\);
this is \(V/R<\rho(U/R)\). For first cells below a the latter is redundant. Otherwise the cell is inside the new residual list. The [R20 fourth-position](../../round20/correlation/fourth.md) subtractions use the full envelope of earlier choices, not the original level for the same prefix. Lower totals are \(57890522359128/(2\cdot10^{15})\) and \(7585755239637/10^{15}\). The transfer from genuine \(I\), including balanced-product axes, is the same as in [CI §3](../../round20/sieve/CI-folded.md).

Write \(f(u)=u\omega(u)\), with the Buchstab convention of R21. The actual ordinary mass \(m(B)=\lim (L/X)\sum_{X<n\le2X} B(n)\) obeys
\[
 m(B)= f(50/13)-f(85/12)
       +\frac{13}4\int_a^h \omega((1-v)/\rho(v))\frac{dv}{v t(v)}.
\]
The last argument increases from above 6 to below 7 (constant on the middle piece). raised_check.py takes the whole interval \([6,7]\) for its upper enclosure and rounds the two f arguments in opposite directions, using monotonicity of f. The bound on \(B_0\) is the R21 series with \(1-1/z\le5/9\): after the first 90 coefficients, the integrated tail coefficients are at most one. Thus \(g<1.567244,\ m(B)<.905732\).

## 3. Second signed term and genuine intersection

The separate bounds in this section use the same B.

* The adaptive cluster calculation in R22 correlation gives
\(\limsup\langle B,K_2\rangle\le3.09276\,m(B)-.01467544\).
This is an improvement **over** the old four-position support: a first-prime bucket is replaced only after charging the former lower certificate for all positions in that bucket. This step estimates \(K_2\), not \(I\) or \(J\).
* For \(\langle B,E\rangle\) we use the direct mixed estimate of R22 repository, rounded up to .072. This replaces, rather than supplements, the three-term overlap estimate of R21. The first-order upper on \(K_2\) did not estimate E.
* The nonnegative last term of (1) is bounded below by **.03549272**. Use the same genuine products on the \(J-I\) side as in [double-refund §§2–4](../../round21/repository/double-refund.md). For least exponent \(u\in(.154,.260]\) all companions exceed .260 and the price is one half. For \(u\in(.260,1/3]\) the price is one, with semiprimes only up to \(u=.265\); triples are allowed. On the B side only change the two-label domain to \(a<v\le h,\ \rho(v)<x<v\) and retain the same five level choices there with \(d>3x+v\). Thus the true least exponent x and genuine second label v leave the lower tail at x; in every retained cell \(2<(d-x-v)/x<4\). The script [sliding_refund.py](sliding_refund.py) uses mesh 6000 and all previous downward roundings. In the integer eligibility check use \(85q>12R\) and \(13p>2\max(6R/5-2q,\min(R-q,2R-5q))\), with p the lower x index and q the lower v index; \(\rho\) decreases. The four subtotals exceed .01423406, .01685870, .00167852 and .00272143, respectively. These are actual pairs in the signed subtraction, not lower estimates for a single type of prime hit.

In the last item it is essential to use I rather than the larger Y. The cost of the E correction is not diminished there. The whole argument can use a fixed nonnegative smooth weight of mass one and its translate, then pass to sharp endpoints by majorizing only the final nonnegative left side, as in [sliding §1](../../round21/lead/sliding.md).

## 4. Joint estimate

Combining (1)–(2), keeping unrounded values in raised_check.py, gives
\[
 \limsup\langle I,Y\rangle\le(1+c_2)g+3.09276\,m(B)-.01467544
                              +.072-.03549272<5.989093 .
\]
Expand \(\langle I,Y\rangle=b+2Q+\langle F,F\rangle+\langle I,G\rangle\).
The [paired-price](../../round21/repository/paired-price.md) lower debit \(\liminf\langle I,G\rangle>.00027510\) uses two .265-rough ends, disjoint from the double-refund population having B on one side. Therefore
\[
 \limsup\left\{Q+\tfrac12(b+\langle F,F\rangle)\right\}<2.994410,\qquad
 \limsup(\bar D-.26346\bar T)/H<2.205503.                            \tag{3}
\]
The latter uses \((1-.26346)Q-(1+.26346)(b+\langle G,P\rangle)\). These are symmetric arithmetic estimates, not an individual upper bound on either reflected sample. The actual signed upper would need to be nonpositive along an unbounded sequence; (3) still allows complete even concentration in the prime-conditioned samples.
