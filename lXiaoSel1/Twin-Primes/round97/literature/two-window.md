# R97-L24 · The fixed smoothed square attains its tail scale already in two consecutive orders

**Paper deduction.** Retain the exact f, signs, X-normalization and inputs of [R97r](../lead/smooth.md). Neither the signed price nor its comparison with the twin atom is changed here. The additional arithmetic ingredient is [L1 (1), branch D](forced.md) on the same true prime row at either fixed \(h=\pm2\). It is a summed deficit for a **prime or semiprime**, not a prescribed parity of the remaining factor.

## 1. Bound with uniform positive constant

Write \(v_d=\log_X d\), \(H=\mathfrak S_2X/\log^2 X\), \([g]=H^{-1}\sum_{X<n\le2X}1_{\mathbb P}(n+h)g(n)\), and \(I_l=1_{\mu^2(n)=1,\,\Omega(n)=l}\). In §2 of R97r one can take any fixed probability \(\nu\) on \([0,\delta]\), \(\delta=10^{-12}\), with its own mean s. Put \(R_f=\sum_{d|n}\mu(d)f(v_d)\) with that smoothing at every knot and let
\[
       B_j(X)=[(I_{j+2}+I_{j+3})R_f^2],\qquad
       B_j^\pm=\limsup_X B_j(X),\ \liminf_X B_j(X)\quad\text{respectively}.
\]
With the same \(\mathcal E_j\) as R97r §4, every fixed \(j\ge2\) satisfies
\[
                 B_j^-\ \ge\  0.000025332467819\,\mathcal E_j.             \tag{1}
\]
Consequently, for the specified smooth test of R97r,
\[
                \lim_{j\to\infty}\frac{j}{\log\log j}(B_j^\pm)^{1/j}=2e .
                                                                    \tag{2}
\]
Indeed the previous upper bound for the full tail \(E_j^+\) still applies, and R97r §5 (7) and the sinc estimate supply the lower bound. For any of the other fixed probabilities the limsup of the minus expression in (2) is at least \(2e\), by the same §5 log-integral argument. A fixed offset of j in the asymptotic normalization has no effect. No assertion about an individual exact order follows.

## 2. Force a light knot rather than the last knot

In [LD52 §3](../long-divisors/reclaim.md), \(K=3.243310\), \(a=.48\), knots \(b_i=i/10000\) for \(2057\le i\le3048\) have downward slope jumps \(c_i=2w_iG_0(b_i)/K>0\); the last knot a has jump \(g_0(a-)\). Use only labels \(2057\le i\le2499\). For fixed \(0<\epsilon<\delta/j\), select unordered products T of j distinct primes with \(y=(v_p:p|T),\ y_i>\epsilon,\ r=\sum y_i<\delta\). Mark one further prime q by
\[
     b_i-r-\delta<z=v_q<b_i,\quad d=Tq,\quad
     W=|D_y^\nu(b_i-z)|^2,\quad
     D_y^\nu(v)=\int\sum_{A\subseteq[j]}(-1)^{|A|}(v-y_A-t)_+\,d\nu(t).
\]
These are disjoint labels **as functions of d**: the unique large prime of d recovers q, the knot is determined by z, and its complement is T. Put \(\beta=r+z\) and \(n=dm\). Then
\[
 .2057-2\delta<\beta<.2499+\delta,\quad
 \eta=.135<.18(1-\beta),\qquad 1-\beta>.48 .
\]
Require \(m\) squarefree, coprime to d, \(P^-(m)>(X/d)^{.18}\), \(\Omega(m)=1,2\). For each i the W-weighted normalized total of these labelled rows has lower limit at least
\[
  \frac{.336}{1-.2057+2\delta}\ \mathcal H_{j,i}(\epsilon),\qquad
  \mathcal H_{j,i}(\epsilon)=\int W\,\frac{dz}{z}\frac1{j!}\prod_h\frac{dy_h}{y_h}
\]
over exactly this domain. Apply L1 (1) with bounded weight at fixed j and \(\epsilon\); use \(1/\phi(d)\ge1/d\) and Mertens on the compact lists. This weights the deficit, **not** a difference of two lower bounds. All errors vanish in X before the other limits.

## 3. Exclude every competing divisor on the same rows

Reject a labelled row if for any nonempty proper divisor u of m other than 1 and any knot b (including a) one of
\[
                v_u,\qquad z+v_u
                 \quad\text{lies in }[b-r-\delta,b].                      \tag{3}
\]
Only \(m=uv\) with u,v prime can enter, at \(v_u,v_v>\eta\). The compact genuine-prime cap of [LD12 (6)](../../round89/long-divisors/riesz.md) on the \(j+3\) prime list bounds the limsup of this rejected W-weight by
\[
      \frac{K\cdot 2\cdot993\cdot 2\delta}{\eta^2}
             \,\mathcal H_{j,i}(\epsilon)<7.1\cdot10^{-7}\mathcal H_{j,i}(\epsilon).
\]
Indeed first choose *which* prime u witnesses rejection; its free coordinate has interval length at most \(2\delta\) for each b and each of the two tests, and the other coordinate is \(1-r-z-v_u\) in the limiting simplex. Summing both choices uses up the exact \(2!\) of the unlabelled pair; T still has \(1/j!\). The compact boxes admit W by continuity and the linear boundaries by exhaustion. Thus at least \(.422\mathcal H_{j,i}(\epsilon)\) survives in the lower limit.

For \(j\ge2\), \(D_y^\nu\) vanishes outside \([0,r+\delta]\), including its endpoints. Expand \(1-G_0\) into the jumps times left ramps and sum first over \(e|T\). The outer divisor 1 is too small; m and qm are too large. The only possible contribution after (3) is q at the specified knot, and on that row
\[
             R_f(n)=-\frac{c_i}{1-c_0s}D_y^\nu(b_i-z),\qquad c_0=g_0(0+).
\]
Every retained row is unique: the primes below \(X^\eta\) recover T, and a second q in *any* selected window would be a proper divisor of m violating (3) (m itself is too large). No second count is billed between knots or between orders.

Let \(\epsilon\downarrow0\). By \(1/z\ge1/b_i\) and the support of \(D_y^\nu\), \(\mathcal H_{j,i}(0)\ge\mathcal E_j/b_i\). Also \(G_0(b_i)\ge b_i/a\) by concavity and \(1-c_0s\in(0,1]\). Thus the combined coefficient in (1) is at least
\[
      .422\left(\frac{2}{Ka}\right)^2
                   \sum_{i=2057}^{2499} b_i w_i^2 .
\]
The downward truncation to \(10^{-15}\) is exactly the value in (1); the coefficient does not depend on j. Run `py -3 -B two-window97.py` in this folder for the rational bound (imports LD52) and a finite outer-divisor diagnostic with two-point smoothing: 7088 isolated, 3544 rejected, 5316 nonzero. The diagnostic uses formal exponent lists, not a distribution assumption.
