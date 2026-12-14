# A larger first label: count the occupied classes before applying the large sieve

**Supplement to [window.md](window.md).** This is a separate fixed box of the same \(+2\) sample, not a second saving to subtract from the first one. We keep the notation and the original \(w\) of B36. Replace the four exponent ranges and divisor cutoffs by
\[
 X^{.38}<p,p'\le X^{.40},\quad X^{.06}<r,r'\le X^{.10},
 \qquad D_0=X^{.02},\quad D_1=X^{.049}.
\]
All four labels are prime. Thus \(w(t)=4t(1-t)\) here for sufficiently large X. Neither s nor the second quotient \(q'=(r's-2)/p'\) is tested for primality in our mixed calculation. We retain the actual prime test on \(q=(rs-2)/p\).

On this box the conclusions (4), (6), (7) of window.md still hold. In particular
\[
             {\cal C}(P,T_{D_1})={\cal M}_X+O_A(X^2L^{-A})
                      \quad\text{for every fixed }A.                 \tag{1}
\]
Here P denotes the true prime indicator. Even the smallest row modulus \(rp'\) is larger than the ordinary square-root range for q: \(rp'>X^{.44}\) whereas \(q\ll X^{.62}\). Only a small-conductor projection will use Bombieri–Vinogradov. The other terms use the multiplicative large sieve and an elementary collision count.

## 1. All true classes and the split

Use dyadic boxes \(p\asymp P_0,\ p'\asymp P_1,\ r,r'\asymp R_0,\ Q=X/P_0\), truncating to the exact ranges. The two r-labels are comparable by the common s. In the Möbius sum take squarefree \(d\le D_0\). All its primes are smaller than **every** label. As in window.md §2 the congruences select at most one admissible unit class \(a\bmod m\), with
\[
  \Delta=r-r'\ne0,\quad b=[6,d]_{\rm lcm},\quad m=rp'b,\qquad
  pr'a\equiv 2\Delta\pmod{rp'd}.
\]
Indeed \(p,r'\) are units modulo \(rp'd\), \(p'\nmid\Delta\), \(r\nmid\Delta\), and \(q\gg X^{.60}>m\) for large X. The class must be odd; among the two unit residues modulo 3 only one makes \(s=(pq+2)/r\) coprime to 3. The extra d-condition is incompatible if \(2\mid d\), if \(3\mid(d,\Delta)\), or if any \(\ell>3\) divides \((d,\Delta)\), and otherwise the indicated unit class exists. This gives exactly \(g(d)\) and \(A_0\) of window.md. Intervals of q correspond to intervals of s; exclude \(p=p'\) and impose \(s\Delta^2>X\) before estimating them. Use any interval \(J'\subset[Q/2,3Q]\) covering the needed q-subinterval (we take a maximum over these subintervals).

Expand the unit-class indicator by characters modulo m. Conductors dividing b give **exactly**
\[
       \frac1{\phi(rp')}\sum_{\substack{q\in J'\ {\rm prime}\\q\equiv a\bmod b}}1.
\]
There is no lost nonunit correction since prime q exceeds every prime factor of m. These are the small conductors. For fixed four labels each b has at most four possible d. Maximal Bombieri–Vinogradov through \(6D_0\) costs \(O_A(QL^{-A})\) before the \(1/\phi(rp')\) factor. Within this box \(1/\phi(rp')\ll1/(R_0P_1)\). Summing labels and restoring the weight, of size plus variation \(O(X/R_0)\), costs
\[
    O_A\left(P_0P_1R_0^2\,\frac{X}{R_0}\frac{Q}{R_0P_1}L^{-A}\right)
          =O_A(X^2 L^{-A}).
\]
The main term is unchanged. All remaining primitive conductors divide m but do not divide b, and hence contain r or \(p'\); they are \(\gg R_0\).

## 2. A class occupancy estimate

Write \(\nu(m,a)\) for the number of label/divisor tuples in this box giving the class a, counting each tuple once regardless of its interval endpoint. Dropping interval restrictions may be done for an upper bound after fixing the compatible classes. Then
\[
        \sum_{m,a}\nu(m,a)^2
             \ll D_0\,P_0P_1 R_0^2(1+P_0/P_1).                     \tag{2}
\]
For fixed m, both r and \(p'\) are uniquely determined by their prime-factor ranges: \(b\le6D_0\), and \(r,p'\) are in disjoint larger ranges. There are at most four d, and summing the squares for fixed d costs only a factor four by Cauchy. These observations also handle a composite b, including any overlap of d with 6. In particular no repeated factor at \(p'\) can enter through d in this box.

Fix r,d and compare two choices \((p_1,t_1),(p_2,t_2)\) of \((p,r')\) giving the same class for the same \(p'\). Reduction modulo r gives \(p_1\equiv p_2\bmod r\). Reduction modulo \(p'\) gives
\[
 p'\mid N,\qquad
 N=(r-t_1)p_2t_2-(r-t_2)p_1t_1.                                     \tag{3}
\]
If \(p_1=p_2\), equality of classes forces \(p'\mid t_2-t_1\), hence \(t_1=t_2\). The diagonal costs \(O(D_0P_0P_1R_0^2)\). If \(p_1\ne p_2\), the first term of N is nonzero modulo \(p_1\), since \(0<|r-t_1|<p_1,\ t_2<p_1\) and the labels p are primes. This explicitly rules out \(N=0\) off the diagonal. The number of prime label choices \(p'\mid |N|\) is bounded by an absolute constant, as \(|N|\ll P_0R_0^2\) and \(p'>X^{.38}\); repeated prime factors count just once. We can now sum **without** a factor \(P_1\). The cost is
\[
        O(D_0 R_0 P_0(1+P_0/R_0)R_0^2)
                    \ll D_0 P_0^2 R_0^2 ,
\]
which proves (2). No uniform estimate for a single class of the modular hyperbola is asserted.

## 3. Large conductors

Let \(B(m,a;J')\) denote the discarded character projection (conductors not dividing b) of the count of primes q in \(J'\) in class a. Put \(M=O(P_1 R_0D_0)\) as an upper cutoff for m. Then
\[
 \sum_m\sum_{a\bmod m}^{\rm unit}\sup_{J'}|B(m,a;J')|^2
             \ll L^C(Q^2/R_0+MQ).                                  \tag{4}
\]
The m-sum is over the moduli occurring in this box. Split every interval into dyadic pieces before Parseval as in B36 §2, so the maximizing interval can vary by class. For a fixed piece, Parseval gives \(1/\phi(m)\) times the sum of the squares of the prime character sums in that projection. Every character of primitive conductor f gives the same sum as its inducing character, since the primes tested exceed m. Write \(m=fv\) and use \(1/\phi(m)\le1/(\phi(f)\phi(v))\). For \(f\asymp F\gg R_0\), the ordinary primitive large sieve bounds the sum with coefficient \(1/\phi(f)\) by
\[
         \ll (Q/F+F)\sum_{q\ {\rm in\ piece}} P(q)^2.
\]
Now sum over pieces at each scale, over the conductor dyads and over \(v\le M/F\) up to absolute factors. The latter costs \(O(L)\); Cauchy over the pieces and the number of scales cost only log powers. This proves (4).

By (2), (4) and partial summation the square of the large-conductor error divided by \(X^4\) is at most
\[
 \ll L^C\frac{(X/R_0)^2}{X^4}
       D_0P_0P_1R_0^2(1+P_0/P_1)(Q^2/R_0+MQ)
 \ll L^C D_0(1+P_1/P_0)(1/R_0+M/Q).
\]
Here \(P_1/P_0\ll X^{.02},\ 1/R_0\ll X^{-.06},\ M/Q\ll X^{-.08}\). The result is \(O(L^C X^{-.02})\), enough even after the dyads. A worst-class multiplicity bound \(O(1+P_0/R_0)\) in place of (2) would not close. This step uses absolute values of the **large-conductor errors**, not absolute values of the original two-prime cross products.

## 4. Returning to the centered box

Apply the convolution proof of window.md §§2–3 with discarded convolution indices above \(X^{.01}\) and inner summation lengths \(\ge X^{.01}\); these are still fixed powers. The simultaneous CRT endpoint exponent is \(1+.80+.10+2(.049)=1.998\). Restoration of the star costs \(O(X^{2-.03+o(1)})\), since \(U=X/s\gg X^{.06}\). Thus the same Gram argument proves (1). The sense of the estimate is the integrated mixed sum, not BV for every modulus up to \(X^{.549}\).

For completeness the other parts of window.md transfer without a new distribution hypothesis. Its P,R estimate uses §1–3 here with divisors up to Z, which are even smaller. The model averaging over \(r'\) in §4 there only costs log moduli; all prime labels here exceed \(X^{.06}\), and the same truncations at \(Z/6\) and \(L^{12}\) apply. The lower-size test for \({\cal M}_X\) may use \(X^{.07}<U<X^{.09}\). Proper powers on a q-leg now cost at most \(X^{.40+.31+.10+1+o(1)}=o(H^2)\). Consequently (1)–(2) of window.md apply to the new box as well, with the same baseline precision \(o(H^2)\). Only interactions **inside** this box have been transferred. Nothing here bounds the remaining product of two long signed divisor sums or the original total of B36.
