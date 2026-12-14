# R97-L20 · The two-bin law of the actual label tests carried by angular squares

**Status.** Exact asymptotic on the ordinary simplex, upper transfer only at the genuine shifted prime. The center of a discontinuous divisor sum is included. This note takes [L19](angular.md) as input and uses its first-order formula, not the lead seat's sharper second-order correction. The result does not prescribe the unweighted factorization of a random integer or prove sign cancellation. No priority claim.

## 1. An ordinary positive measure and a mixed identity

Keep the notation of L19 §§1,5. Thus \(r\ge0\) is an integer, \(q=r+1/2,\ \beta=1/q,\ x_+^0=1_{x>0}\);
\(D_x(a)=\sum_{S\subseteq[l]}(-1)^{|S|}(a-\sum_{i\in S}x_i)_+^r\).
The measure on positive labelled coordinates of sum s is
\(d\mu_l^s=\prod_{i<l}dx_i/(l!\prod_{i\le l}x_i)\).
Write
\[
 \mathcal K_r(a)=\frac{(r!)^2[a(1-a)]^{q-1}}{2\pi(2r)!\,q\,{\rm B}(q,q)},\quad
 b_l(v)=\frac{2q\log(1/|v|)-l}{\sqrt l},\quad b_l(0)=+\infty .
\]
Take \(a_l\to a\in(0,1)\). We study the finite ordinary measures
\[
 dM_l(x)=\beta^{-l}D_x(a_l)^2d\mu_l^1(x),\qquad
 P_l=\mathcal K_r(a)\left\{1+(-1)^{l+r+1}\Phi(b_l(2a_l-1))\right\}.
\]
Here \(\Phi\) is the standard normal cdf; \(P_l\) denotes a mass, **not** a probability or primality. By L19 (1), \(\int dM_l=P_l+o(1)\), with an additive error even at a vanishing bracket.

We will use the following polarization, uniformly for \(b,c\) in a fixed compact interior interval:
\[
 \beta^{-j}K_j(b,c):=\beta^{-j}\int D_y(b)D_y(c)d\mu_j^1(y)
 =\mathcal K_r(b)\left\{\Phi(b_j(b-c))
 +(-1)^{j+r+1}\Phi(b_j(b+c-1))\right\}+o(1).                     \tag{1}
\]
Indeed eliminate the last reciprocal by symmetry as in L19 §4, using the difference on each leg separately. This gives
\[
 K_j(b,c)=J_{j-1}(b,c)+J_{j-1}(1-b,1-c)
  +(-1)^{j+r+1}\{J_{j-1}(b,1-c)+J_{j-1}(1-b,c)\}.
\]
Apply L19 (6); complementary first arguments collect the factors \(1-b\) and b to 1. Replacing \(j-1\) with j in either cdf costs \(o(1)\), including sequences where the argument goes to either infinity.

## 2. Pick labels successively by their logarithmic masses

Sample distinct indices without replacement according to their masses: the next has conditional probability \(x_i/(1-\sum_{\rm taken}x_j)\). For fixed \(m\ge1\), let \(z=(z_1,\dots,z_m)\) be the ordered masses picked. Compare this with the following **two-bin process**, defined here explicitly.

* The starting bins have sizes \(a,1-a\). At each step choose a bin proportionally to its remaining size.
* From the chosen bin remove and record a fraction V of what is left there; V has density \(q(1-v)^{q-1}\) on \((0,1)\), independently on each draw.

Let \(f_m\) be the joint probability density of these m records. Let \(g_l\) be the density of z from the finite measure \(M_l\) and the index choices. Then
\[
                     \boxed{\ \|g_l-P_l f_m\|_1=o(1).\ }                \tag{2}
\]
Thus the full fixed-m comparison holds in variation on the ordinary continuum. There is no division by a possibly small \(P_l\).

To prove it, put \(Z_i=z_1+\cdots+z_i\), \(Z_0=0,\ s=1-Z_m>0,\ j=l-m>r\). For a subset B of the m record positions let \(z_B=\sum_{i\in B}z_i\) and \(u_B=(a_l-z_B)/s\). By symmetry there are \(l!/j!\) choices of indices, exactly cancelling the factorial change, and the m picked masses cancel m reciprocal factors. Since \(\mu_j^s\) scales by \(s^{-1}\), the exact density is
\[
 g_l(z)=\frac{\beta^{-l}s^{2r-1}}{\prod_{i=1}^m(1-Z_{i-1})}
       \sum_{B,C}(-1)^{|B|+|C|}K_j(u_B,u_C).                          \tag{3}
\]
Here terms with either argument strictly outside \([0,1]\) vanish. Hyperplane equalities in z may be discarded for fixed l.

For almost every fixed z no limiting argument is 0 or 1 and no two distinct subsets have equal sum. A complementary resonance requires \(z_B+z_C-Z_m=2a-1\), again a null hyperplane except when \(a=1/2,\ C=B^c\) identically. For \(B=C\) the direct term of (1) contributes 1 times its density factor. If \(a=1/2,\ C=B^c\), both limiting arguments are in range whenever one is, and the reflected cdf is
\[
             \Phi\big(b_{l-m}((2a_l-1)/s)\big)
                       =\Phi\big(b_l(2a_l-1)\big)+o_z(1).
\]
For fixed s this follows by adding \(O_{m,s}(1)\) to the numerator before normalization; bounded and divergent standardized arguments obey the same conclusion. The sign in this term is \((-1)^{m+j+r+1}=(-1)^{l+r+1}\). All other terms of (1) vanish in the limit. As \(2r-1=2(q-1)\), the factor s cancels. This proves \(g_l(z)=P_l f_m(z)+o_z(1)\) with
\[
 f_m(z)=\frac{q^m}{\prod_{i=1}^m(1-Z_{i-1})}
  \sum_{\substack{B\subseteq[m]\\z_B<a,\ z_{B^c}<1-a}}
 \left(\frac{(a-z_B)(1-a-z_{B^c})}{a(1-a)}\right)^{q-1}.              \tag{4}
\]
The formula indeed integrates to 1: a chosen bin of current size b contributes density \(q(1-z_i/b)^{q-1}/(1-Z_{i-1})\) for the choice and the draw jointly. Along each of the two bins the powers telescope. Summing over the colors gives (4). Finally \(\min(g_l,P_l f_m)-P_l f_m\) tends to zero a.e. and is dominated by a constant times \(f_m\). The known total masses give (2) without any uniform endpoint approximation.

## 3. The entire sorted list

Sort the sizes in nonincreasing order, padding finite lists with zeros, in the \(\ell^1\) metric. Let \(\mathcal Z\) be the sorted union of **two independent** infinite stick partitions with initial sizes \(a,1-a\). In each partition use independent V as above, so the pieces are \(a V_1,a(1-V_1)V_2,\ldots\) in the first bin, and similarly in the second. For every bounded Lipschitz test T,
\[
           \int T(x^\downarrow)\,dM_l(x)
                     =P_l\,\mathbb E T(\mathcal Z)+o(1).                \tag{5}
\]
To see this, supply the independent streams of fractions in advance. With remaining sizes \(b_1,b_2\) of total h, the expected next piece is
\((b_1^2+b_2^2)/(h(q+1))\ge h/(2(q+1))\). The mean residual after m draws is thus at most \((1-1/(2(q+1)))^m\); in particular both bins are exhausted almost surely, and the full sorted list does not depend on the choice order. Deleting the residual from a sorted list changes it in \(\ell^1\) by just its deleted mass, by coordinatewise domination. Apply (2) to the first m sorted draws and to their residual mass, then let m grow. This proves (5).

For bounded nonnegative Lipschitz T there is also a **genuine** consequence. For each fixed \(h=\pm2\), write
\([F]=H^{-1}\sum_{X<n\le 2X}1_{\mathbb P}(n+h)F(n)\), \(H=2\prod_{p>2}(1-(p-1)^{-2})X/\log^2 X\) over primes. Write \(I_l=1_{\mu^2(n)=1,\ \Omega(n)=l}\), \(x_i=\log_n p_i\) for the true prime factors. With \(K=3.243310\),
\[
 \beta^{-l}\limsup_{X\to\infty}[I_l D_x(a_l)^2 T(x^\downarrow)]
        \ \le\ K P_l\,\mathbb E T(\mathcal Z)+o(1).                       \tag{6}
\]
Indeed (7) of L19 admits the extra bounded continuous factor by the same positive compact cap and the same endpoint exhaustion when \(r=0\); higher r use the compact cap and the smallest-coordinate bound \(D_x(a_l)\ll_{l,r}\min x_i\), with one largest-prime two-root sieve as in [R97m §2](../lead/moment.md). At fixed l, summing the marked smallest-prime reciprocal times its squared exponent has tail \(O_{l,r}(\epsilon^2(1+|\log\epsilon|)^l)\) by partial summation as in [L18 §2](low-pivots.md). Take X to infinity before letting l grow. Apply (5). Closed events in \(\ell^1\) admit the same upper comparison by bounded Lipschitz majorants \((1-\operatorname{dist}(\cdot,E)/\eta)_+\) and then \(\eta\downarrow0\), since \(P_l\) stays bounded. The ordinary law (5) extends to continuity sets by applying the closed-set bounds to the event and the closure of its complement. None of this is a variation estimate between a discrete prime table and a continuum.

## 4. Example: two or fewer factors larger than the three-eighths power

At \(r=0,\ a_l=a=1/2,\ l\) odd, \(P_l=4/\pi^2\). For \(1/4<c<1/2\), each limiting bin contains at most one piece greater than c. Such a piece occurs in either bin with probability
\[
        p_c=q\int_{2c}^1(1-v)^{q-1}\frac{dv}{v}
                     =\operatorname{atanh}\sqrt{1-2c}
                     \qquad(q=1/2).                                    \tag{7}
\]
In fact the number \(N_c\) of pieces larger than c on any finite list has mean given by weighting the first size pick z by \(1_{z>c}/z\), first integrating conditionally on the list. This test is bounded. Pass to the limit by (2) on the first pick, and by (5) on the list: \(N_c\) is bounded by \(1/c\), with discontinuity only at a piece equal to c, a null event by the continuous draws. The first limiting pick is \(V/2\). Its weighted mean is \(2p_c\), proving (7) by symmetry. Independence in §3 gives the binomial law with two trials.

In particular, writing \(A(n)=\sum_{d\mid n,\ d<\sqrt n}\mu(d)\) and \(N_{3/8}(n)=\#\{p\mid n:p^8>n^3\}\), for \(b=0,1,2\),
\[
 \limsup_{\substack{l\to\infty\\l\ {\rm odd}}}2^{-l}\limsup_X
    [I_l\,1_{N_{3/8}(n)=b} A(n)^2]
 \ \le\ \frac{4K}{\pi^2}\binom2b
    \left(\frac{\log3}2\right)^b\left(1-\frac{\log3}2\right)^{2-b}.      \tag{8}
\]
The ordinary analogue is equality with \(K=1\). This is a split of one upper bound, not a gain on its unrestricted sum. A signed cancellation or a further restriction on the true output sample would still be needed for the twin-prime objective.

Reproduction: palm97.py checks (3) before integration, (4) for ordered picks, and (7)–(8) with true finite-shift diagnostics separately.
