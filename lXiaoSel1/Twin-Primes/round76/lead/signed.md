# R76 · One signed term at the same cut, including a positive real-root test

**What is and is not proved.** These are inequalities on genuine prime samples. In particular the one-sided tests in §§2–4 below are *sufficient conditions*, not estimates proved for those signed sums. In these tests the same cutoff is imposed on both sides. We make no assertion that a small-cutoff multiplicative-correlation theorem reaches this cutoff.

## 1. The ledger

Let \(H=2\prod_{\ell>2}(1-(\ell-1)^{-2})X/\log^2 X\) with primes in the product. Write
\[
 [A,B]=\frac1{2H}\sum_{X<n\le2X}
   \{A(n)B(n+2)+B(n)A(n+2)\}.
\]
This is symmetric **bilinear**, with *no conjugation*. Put \(Y(n)=1_{P^-(n)>X^{.265}}\), and \(P,F,G\) its parts with \(\Omega=1,2,3\). Thus \(Y=P+F+G\) on the range, and \(P\) there is the unrestricted prime indicator. Squares and repeated factors retain their multiplicities in this identity. Translating the dyad endpoints by 2 costs \(O(1/H)\) here. Use
\[
 B=[P,P],\quad T=[P,Y],\quad U=[G,Y],\quad J=[F+G,Y],\quad N=[Y,Y]=T+J.
\]
The three arithmetic inputs are
\[
 \liminf T>t=.91644309296,\qquad \limsup U<g=.316254,\qquad
 \limsup J<j=3.570733.                                             \tag{1}
\]
The first is [R75](../../round75/lead/rolling.md), separately on either orientation. The last is the **joint** bound [R27 §3](../../round27/lead/endpoints.md) with only one multiple-mark error. For the middle use the universal upper price in R76c (replay) with a true three-prime input. The least true prime gives an SW axis of exponent in \([.265,1/3+o(1)]\); the two actual remaining primes give a bounded convolution. The opposed upper test sifts only to .2, so it majorizes \(Y\), not just the primes. This is the same extension as [R28 §2](../../round28/lead/triple.md). The product of the [R27](../../round27/lead/gate.py) upper mass .09750953 with
\[
 10/3-(.014699938849160+.052407103242165+.016631354715032+.006285022905990)
\]
is below .316254. No cap on the *surviving* two-prime count has been subtracted from a different dyad or cutoff. Numerical consequences are replayed by [signed.py](signed.py).

In particular \(a=t-g=.60018909296\). The exact count [P,P+F] is \(T-[P,G]\ge T-U\); either orientation separately obeys this lower estimate in the limit using (1)'s two separate bounds. On that **same** sample
\[
 S=[P,F-P]=[P,P+F]-2B,\quad
 S_{\rm raw}=[P,\lambda Y]=T-2[P,G]-2B,\qquad
 \lambda(n)=(-1)^{\Omega(n)} .
\]
Hence \(\liminf S< a\) or \(\liminf S_{\rm raw}<t-2g=.28393509296\) suffices for \(\limsup B>0\). The former also works for a single orientation. At threshold .302 the analogous first test follows from R75 with .03650 instead of a. These different inequalities are not interchangeable: the signs in the added range matter.

## 2. Removing the prime in the test itself

Write \(f_z(n)=Y(n)z^{\Omega(n)}\), completely multiplicative on the positive integers for each fixed X, with \(f_z(1)=1\); no averaging in h or auxiliary dilate. In the dyad \(\Im f_i=P-G,\ f_{-1}=F-P-G\). Set \(A=\Im[f_{-1},f_i]\). By symmetry,
\[
 A=[P,F]-B-[F,G]+[G,G],\qquad T-U-A=2(B-[G,G]).                 \tag{2}
\]
Only **one mixed phase**, averaged over the two orientations, remains. The unproved estimate \(\liminf A\le .60\) would give \(\limsup B>.0000945\). Equivalently, in the absence of positive-density subsequences the necessary saturation is \(\liminf A>.600189\). One may replace the absolute bound by \(\liminf A/N\le .13375\), since \((T-U)/N\ge (T-g)/(T+j)\) eventually, the right side increases with T, and \(N\ge T>t\). This is not a statement on either phase separately.

Here is an identical-input variant with no mixed pair. Let \(H_j\) count the double-rough dyads with \(\Omega(n)+\Omega(n+2)\equiv j\bmod 3\), divided by H. For \(\zeta=\exp(2\pi i/3)\),
\[
 H_0-H_2=\Re\{(1-i/\sqrt 3)[f_\zeta,f_\zeta]\}
       =2(T-U)-3(B-[G,G]).                                      \tag{3}
\]
In fact the frequencies on the three residues are \(1,0,-1\); \(H_0=2[P,F]+[G,G]\), \(H_2=B+2[F,G]\). Thus \(H_0-H_2\le 1.20\) along an unbounded sequence suffices, as does \((H_0-H_2)/N\le .2675\) on such a sequence. No termwise cancellation hypothesis on a Fourier basis is needed.

## 3. One real completely multiplicative weight on both endpoints

For \(0<r\le1\) let \(Q_r=[f_{-r},f_{-r}]\). Expanding by the six symmetric entries and eliminating \([P,F]\) and \([F,F]\) by T,J gives the **identity**
\[
 \begin{split}
 Q_r/r^2={}&(1+r)^2B-(2r+r^2)T+r^2J+2r(1+r)[P,G]\\
           &-2r^2(1+r)[F,G]-r^2(1-r^2)[G,G].
 \end{split}
\]
The last two terms are nonpositive. Consequently, with \(b=j+2g-t=3.286797\ldots\), eventually
\[
                   Q_r \le r^2(1+r)^2 B-r^3(2a-br).             \tag{4}
\]
Simultaneity in r here is literal: (1) has no r dependence. Thus if \(B=o(1)\) **this whole arc of real correlations must be negative**, uniformly bounded away from zero on compact subintervals of \(0<r<2a/b=.365212\ldots\). Either of the following would suffice, without proving an asymptotic:
* \(\limsup Q_{.274}\ge-.006167\);
* \(\limsup Q_{.154}\ge0\), which would give \(\limsup B>.08027\).

The former r nearly maximizes the absolute tolerance \(r^3(2a-br)\), attained at \(3a/(2b)\). The latter nearly maximizes the guaranteed B bound under nonnegativity, \(r(2a-br)/(1+r)^2\), attained at \(a/(a+b)\) with value \(a^2/(t+j)\). These are optima of **this three-input inequality**, not of all possible tests. In particular positivity of an autocorrelation at a *nonzero* displacement is not automatic.

## 4. Scale check only

In a heuristic with normalized two-end class masses equal to products of the ordinary one-end masses \(1,\ c=\log(147/53)\simeq1.02014,\ d\simeq .09751\), one predicts \(S\simeq c-1,\ S_{\rm raw}\simeq c-1-d,\ A\simeq(c-1-d)(1-d)\simeq-.0698\), and \(H_0-H_2\simeq.851\). The real moment would be \(r^2(1-cr+dr^2)^2\). This is a scale check only: none of those factorisations is used in (1)–(4). In particular the proof still lacks a lower bound for even one indicated real correlation at displacement 2.
