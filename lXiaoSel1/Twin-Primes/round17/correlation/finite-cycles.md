# R17b · Finite precision at level .92, and a test the model fails

**Scope.** This is a continuous log-factor obstruction, never an arithmetic construction of primes. We use exactly the notation and orbit cancellation of [two-sided-cycles, §§1–3](two-sided-cycles.md). The constants below work for **every** \(0<\sigma\le1/500000\), unlike the asymptotic choice there. At \(\theta=.92\) we obtain all the exact projections (1) in both directions, exactly zero twin atom, and signed/unsigned ratio \(>1-10^{-13}\) at the .265 rough shell. At the R13 cutoff \(\sigma=1/500000\) this same measure has **\(J_{16}>.6448\)** for the continuous counterpart of the [R14 nonlinear test](../../round14/lead/overview.zh.md). Thus a true-prime upper estimate \(J_{16}\le.625\) would distinguish the two situations; this note does **not** prove such an estimate.

Use \(N=500,\ r=1/25,\ \delta=2r=.08,\ \theta=.92,\ \tau=.022,\ \varepsilon=2\cdot10^{-15}\). The scalar comparisons below are in [finite_constants.py](finite_constants.py), using rational arithmetic only.

## 1. Fast normalization without a loss of order \(N^2\sigma\)

Use the fast A in (3) there, and put \(z=A(\mathfrak p),\ z_0=(1-N\sigma)^{N-1},\ e_0=N\theta^{N-1}<5\cdot10^{-16}\). Thus \(z_0-e_0\le z\le z_0\) by the simplex shift and the upper tail. Crucially, when every part of U is at least \(N\sigma\),
\[
 0\le z_0-A(U)\le e_0+\sum_i(1-u_i)^N,\qquad
 z_0-A(U)\ge (1-u_i)(1-u_i-N\sigma)^{N-1}                       \tag{1}
\]
for each i of a split configuration.

Indeed, ignoring the upper cutoff, the occupied multinomial sum is
\[
 \sum_{\substack{\sum n_i=N\\ n_i>0}}
   \binom{N}{n_1,\ldots,n_k}
   \prod_i u_i(u_i-n_i\sigma)^{n_i-1}.
\]
This follows by translating the \(n_i\)-atom simplex of total mass \(u_i\) by the lower constraint \(\sigma\). Add the terms with some \(n_i=0\), taking that factor to be 1. The resulting sum is exactly \(z_0\) by the elementary Abel polynomial identity. To check it, write \(T=z'\exp(-\sigma T)\) as a formal series. Then for \(j\ge1\),
\[
 [z'^j]\exp(uT)=[x^j]\exp((u-j\sigma)x)(1+\sigma x)
                 =u(u-j\sigma)^{j-1}/j!.
\]
The first equality follows by changing formal residue variable \(z'=x\exp(\sigma x)\); it suffices to check Laurent monomials times \(dz'\), which are derivatives except the simple pole of residue one. Multiply the identities for all \(u_i\) and use \(\sum u_i=1\). For a specified empty bin i the extra terms sum by the same identity to the right side of the second inequality in (1). All terms are nonnegative under the present size restriction. The union bound and the upper loss from (3) of the first note now give (1).

If \(u_i<N\sigma\) for some i, the elementary occupancy bound \(A\le N u_i\le1/2\) suffices. Otherwise, for a nonatom with a part \(u_i<\tau\), we have \(z_0-A\ge(1-\tau)(1-\tau-N\sigma)^{N-1}>e_0+3\varepsilon\).

## 2. A compact slow kernel with exact renewal bounds

For \(h(x)=r^{-1}1_{[\sigma,r)}(x)\) take \(w=2h-h*h\). This is a signed density supported in \([\sigma,2r)\); the endpoint \(2r\) has value zero. The slow construction in (4) there gives \(C(U)=\prod_i a(u_i)\), with
\[
 a(u)=u\sum_{n\ge1}\frac{w^{*n}(u)}n
     =2u\sum_{n\ge1}\frac{h^{*n}(u)}n\ \ge0.                     \tag{2}
\]
The equality is the power-series identity \(-\log(1-2z'+z'^2)=-2\log(1-z')\) under convolution, finite on \([0,1]\). We will use
\[
 \begin{array}{ll}
 0\le a(u)\le86u &(0<u\le1),\\
 a(u)>1.42 &(u\ge\tau),\\
 a(u)>1.88 &(u\ge1/2),\qquad a(1)\le2.12.
 \end{array}                                                      \tag{3}
\]

For the details rescale \(x=u/r\), first with the full uniform density \(H=1_{[0,1)}\). Put \(f(x)=x\sum_{n\ge1}H^{*n}(x)/n\). The series converge on compact sets by simplex volumes. As in the first note \(f=xH+H*f\). Thus \(f=e^x-1\) for \(0<x<1\) and \(f(x)=\int_{x-1}^x f(s)\,ds\) for \(x\ge1\). For \(0\le y\le1\) this gives
\[
 f(1+y)=e^y(e-1-y)-1,\quad
 f(2+y)=e^y(e(e-2)-(e-1)y+y^2/2)-1.
\]
On \([1,2]\) it follows that \(e-2\le f\le e^{e-2}-1<1.06\) (the interior critical point is a maximum). The moving average keeps these bounds thereafter. In fact \(f>.95\) for \(x\ge1.5\). For \([1.5,2]\) use the two endpoint values and the same maximum. On \([2,2.5]\) the derivative multiplied by \(e^{-y}\) is decreasing, so it suffices to check the endpoints. Then propagate the bound from the full interval \([1.5,2.5]\) by averaging. The averaging principle follows on successive intervals by the integral inequality for a positive excess \(g(x)\le\int_{x_0}^x g(s)\,ds\) when the preceding interval of length one has zero excess.

Returning to \(H_\sigma=1_{[\sigma/r,1)}\), write \(f_\sigma\) for its analogous sum. The renewal density \(\sum_{n\ge1}H^{*n}(x)\) is \(e^x\) on \((0,1)\) and bounded by e everywhere by the same averaging principle. Telescoping each convolution in the difference gives, for \(0<x\le1/r\),
\[
 0\le f-f_\sigma\le x(H-H_\sigma)(x)
      +x\left((H-H_\sigma)*\sum_{n\ge1}H^{*n}\right)(x)
 \le (1+e/r)\sigma/r<.004.
\]
Since \(a(u)=2 f_\sigma(u/r)\) and \(\tau/r=.55\), these bounds give (3), using \(f(x)\le(e-1)x\) for \(0<x\le1\) by convexity and the left limit at 1. In particular
\[
 C(U)\le(86/k)^k\le e^{86/e}<8\cdot10^{13}.
\]
For \(c=a(1)\) and a split configuration with all \(u_i\ge\tau\), \(C(U)-c>.5\): for two parts one is at least \(1/2\); for three or more use \(1.42^3\).

## 3. The finite coupling and measurable distinctions

Now take \(g=\lambda(A-\varepsilon C)/(z-\varepsilon c)\) as in the first note. The denominator exceeds .60. The lower side \(A-\varepsilon C\ge-.16\) is immediate. For the upper side use §1 on small parts, and \(A-z\le e_0<\varepsilon(C-c)\) on the remaining nonatoms. This proves \(|g|\le1\) and \(g(\mathfrak p)=-1\). Both signed measures annihilate level .92 selections on the nose. Hence \(d\nu=(1-g(U)g(V))dP(U)dP(V)\) is a nonnegative measure with the required marginal and joint projections and no twin atom.

On every configuration with \(\min u_i>1/4\) there are at most three parts and \(u_i/r>2.5\). Thus \(C(U)\le2.12^3\) by §2. From (1),
\[
       0\le 1-\lambda(U)g(U)
          \le \frac{3(.75)^{500}+e_0+\varepsilon\,2.12^3}{.60}
          <4\cdot10^{-14}.                                         \tag{4}
\]
On the .265 shell at a prime in the other variable, the two-part mass is within \(4\cdot10^{-14}\log(147/53)\) of \(2\log(147/53)\). The three-part mass is at most \(4\cdot10^{-14}(1-3a)^2/(12a^3)\) at \(a=.265\), by the simplex area bound. This gives the stated ratio \(>1-10^{-13}\) in either orientation.

A joint same-parity test has an equally strong defect. Write \(E_2\) for the .265 two-part set. On \(E_2\times E_2\) the density in (2) of the first note is at most \(8\cdot10^{-14}\), so
\[
               \nu(E_2\times E_2)<10^{-13}.
\]
A genuine joint lower count for two .265-rough semiprimes at distance 2 above \(10^{-13}H\) would therefore separate this **particular** finite model. Such an estimate is not supplied here and would not by itself imply twins. Nor does the near-zero prediction cover semiprimes with arbitrary small factors. The hypotheses of this model do not include arithmetic residue profiles, multiplicity scales below \(\sigma\), or all statistics using different pairs simultaneously.

## 4. The nonlinear R14 sign test on the same measure

In this section set \(\sigma=1/500000\) exactly. Use [R13 §§1,2,5](../../round13/sieve/rosser-sign.md) with its \(\alpha\) equal to our \(\sigma\), cutoff \(\beta=1/4\), Rosser level \(\ell=.531\). Interpret the divisor tests on selected parts of U with sums replacing log-products. Let A' denote that lower polynomial (not the fast density A); \(P_1\) the prime atom indicator; C' the set of two or three parts all \(>\beta\), used as an indicator. Let \(B'\) count the failed even prefixes with their last part the **minimum of the full configuration**, including the preceding successful even tests. Write \(B'_{16}\) for the restriction to lengths \(\le16\). All these quantities are well-defined outside null sets of equal parts and boundaries. The subset cancellation from R13 gives \(B'-C'=P_1-A'\). Every selection in A' has mass \(\le\ell<.92\). Therefore with brackets now denoting integration against \(\nu\), \(m=\int A'\,dP\),
\[
 J=-\langle B'-C',B'-C'\rangle=2m-m^2 .                          \tag{5}
\]
This uses both exact mixed projections, the A'–A' projection and the exact zero at \(P_1,P_1\).

Here \(m\) differs by less than \(10^{-30}\) from the R13 constant \(G\). To see this, write \(a_s(x)=1_{x\ge s}/x\) and
\[
 \sum_{j\ge1}a_s^{*j}(x)/j!=b(x/s)/s,
\]
with Buchstab b as in R13 §5 (and zero below 1). Indeed multiplying the left side by x and using symmetry gives \(1+\int_s^{x-s} b(v/s)\,dv/s\) for \(x\ge s\), with empty integrals zero, which characterizes the function by successive intervals. When some parts are selected in the P integral, the remaining parts have precisely this density at the remaining mass x: choosing the selected subset cancels the corresponding factorials. For A' the remaining mass is \(\ge1-\ell=.469\), so there is no empty-complement atom. By the derivative bound of R13 §5, \(|b(u)-e^{-\gamma}|\le 2/j!\) for \(u\ge j\), integer \(j\ge2\). Replacing this density by \(e^{-\gamma}/\sigma\) gives the defining R13 harmonic integral G. Even using only \(j=40\), the error is bounded by \(2\beta/(40!\sigma^2)<10^{-30}\), since the total unsigned selected mass is at most \(\exp(\int_\sigma^\beta dv/v)=\beta/\sigma\). Thus \(.440<G<1.12\) there implies \(J>.6863\).

For \(W=B'-B'_{16}\) a selected list has length \(k\ge18\), last part \(u\le\ell/k\), total \(v\le\ell\). For the latter bound use the preceding even test and descending order. The requirement that u be the full minimum puts the cutoff of the remaining parts at u. As \((1-v)/u\ge.469\cdot18/.531>15\), their density is at most \(.57/u\), by the same derivative bound and \(e^{-\gamma}<.562\). Consequently
\[
 \int W\,dP\le\frac{.57}{\beta}\sum_{k>16,\ k\ {\rm even}}R_k(\ell/\beta)
              <\frac{.57}{\beta}\,.003028246
\]
using the [R14 red numerical certificate](../../round14/red/HANDOFF.md) on the unrestricted failed-prefix integral. Also \(\int C'\,dP\le\log 3+(1-3\beta)^2/(12\beta^3)<1.5\). Since \(0\le\nu\le2P\otimes P\), dropping favorable terms gives
\[
 J_{16}:=-\langle B'_{16}-C',B'_{16}-C'\rangle
 \ge J-\langle W,C'\rangle-\langle C',W\rangle
 >.6863-4\cdot1.5\cdot.57\cdot.003028246/\beta>.6448 .
\]
In particular the two adverse directions in the discarded tail cost less than .04143 here, below even the separate R14 arithmetic bound .060684. Thus the nonlinear target \(J_{16}\le.625\) is **not** a consequence of the enhanced linear projections plus that tail bound in the continuous model. Only using the short selected prefix would miss the minimum-of-the-full-configuration condition, which is why the very large selection budget .92 does not automatically settle it.
