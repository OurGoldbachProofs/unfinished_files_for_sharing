# R17c — Which part of the composite payment distinguishes parity?

**Model calibration only.** We test the [M4](../../community/batch03/M4-two-composites.md) quantities on the two exact continuous couplings. They are not integer sequences, and neither predicts a theorem for integer primes. The purpose is to avoid promoting a residual lower bound which even the independent model does not meet.

## 1. Inputs

Take the measure \(P=P_\alpha\) and function g of [R17b](finite-cycles.md), at \(\alpha=1/500000\). Use brackets for integration against either \(\nu_+=P\otimes P\) or \(d\nu_0=(1-g(U)g(V))d\nu_+\), with matching subscripts. Thus the twin atom has mass 1 or 0 respectively. For arbitrary integrable tests,
\[
 \langle f,h\rangle_0=\langle f,h\rangle_+
     -\left(\int fg\,dP\right)\left(\int hg\,dP\right).
\]
For a sum selecting parts of total mass at most .92 the signed integral is zero. The marginal measure P is not normalized to mass 1.

Write A for the **upper** polynomial at level .531 of M4 (not the fast density of R17b), evaluated with log-products replaced by sums of parts, and disallowing primes above .25 in its divisor expansion. Every configuration is already presieved at \(\alpha\). Let \(P_1\) be the one-part atom, \(R=A-P_1\), \(Y=1_{\min u_i>.2}\), and \(F=1_{\min u_i\in(.2,.4],\ k=2,3}\). Ties and cutoff boundaries are null. On Y the first odd test fails for every nonempty choice, so A=1. Therefore M4's \(PR\), using its **low** indicator, equals \(A-Y\). We compare
\[
 J=\langle F,A-Y\rangle+\langle A-Y,F\rangle,\qquad
 C=\langle R,R\rangle-J.
\]
Write \(m=\int A\,dP\). Exactly as in R17b §4 the complementary mass is \(\ge.469\) in every selected term, so \(|m-G|<10^{-30}\), with G now from M4. Its §3 gives \(3.718<m<3.767\). We also have \(\int Ag\,dP=0\) exactly, while \(\int P_1g\,dP=-1\).

## 2. Numbers

By M4 §4 let \(c_3=\int_1^3\log z\,dz/(1+z)\) be the three-part mass on Y. Let \(c_4\) be its four-part mass. There are no longer lists on Y. The simplex volume gives
\(0\le c_4\le(.2)^3/(6\cdot24\cdot(.2)^4)=5/144\).
For a quick positive series put \(t=(z-1)/(z+1)\); then
\[
 c_3=2\sum_{j,n\ge0}\frac{2^{-(2j+n+2)}}{(2j+1)(2j+n+2)}.
\]
The sum over \(j,n<20\) misses at most \((4/3)(4^{-20}+2^{-20})\), so \(.4060<c_3<.4062\).
On Y the error \(|g-(-1)^k|\) is at most
\[
  \frac{4(.8)^{500}+5\cdot10^{-16}+2\cdot10^{-15}(2.12)^4}{.60}
       < 7\cdot10^{-14}
\]
by R17b §§1–3: every part has \(u/.04>5\). Thus
\[
\begin{array}{ll}
 f=\int F\,dP=\log(8/3)+c_3\in(1.386,1.388),&
 r=\int Y\,dP=1+\log4+c_3+c_4\in(2.792,2.828),\\
 \phi=\int Fg\,dP=\log(8/3)-c_3+e_1\in(.574,.576),&
 \psi=\int Yg\,dP=-1+\log4-c_3+c_4+e_2\in(-.021,.016)
\end{array}
\]
where \(|e_i|<10^{-12}\). See [rational replay](m4_constants.py).

## 3. Effect on proposed measurements

One obtains
\[
 J_+=2f(m-r)\in(2.467,2.707),\quad
 C_+=(m-1)^2-2f(m-r)\in(4.816,5.054).
\]
For the C interval keep the same m in both terms (the expression increases in m). In the second coupling
\[
 J_0=J_++2\phi\psi,\quad |J_0-J_+|<.025,\qquad
 C_0=C_+-1-2\phi\psi\in(3.791,4.079).
\]
Hence asking for \(C\ge5.47\) as the sole completion of the certified M4 payment overshoots even the independent model. This does **not** disprove the arithmetic inequality. It means one should not rely on a heuristic of independence to justify this choice of target. For example the pair of targets \(J\ge2.21,\ C\ge4.46\) is met in the independent model. In the zero-twin coupling **only the second fails**. If proved simultaneously in the integer problem at arbitrarily large scales, these bounds would put \(b_X>.016\) there by M4 (2), since \(2.21+4.46-(2/.531)(2/.531-2)>.016\). Neither new lower bound is asserted here. Another genuine model discriminator inside C is the double-F test: its loss is exactly \(\phi^2\in(.329,.332)\), but measuring that loss alone does not close the arithmetic identity.

## 4. Paying a linear difference only

More generally let \(A'\) be another selection polynomial at level \(\le.92\), with **the same presieve**. Then for every fixed integrable H, the two orientations of \(\langle H,A-A'\rangle\) agree exactly between the two couplings. Removing just such terms from \(\langle R,R\rangle\) leaves a residual whose value is larger by **exactly one** in the independent model. This also holds on removing the difference of squares
\[
 \langle A-Y,A-Y\rangle-\langle A'-Y,A'-Y\rangle
  =\langle A-Y,A-A'\rangle+\langle A-A',A'-Y\rangle.
\]
Each summand has one selection side. This is a statement about the continuous couplings only, not permission to transfer either expression arithmetically without the required distribution estimates, or to add overlapping payments twice. In particular a mixed transfer in which the other side is F does not itself establish the same transfer for \(A'-Y\).
