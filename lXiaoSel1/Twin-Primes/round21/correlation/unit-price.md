# R21 · Unit price on each mark for the **combined** signed upper

**Paper argument.** This is a replacement for the joint estimate in [R21](../lead/joint.md), not a second saving from its right side. It is not a one-direction prime count. We keep \(P,F,G,Y,I=P+F,b,Q,Z,\bar D,\bar T,H,c_2\) as in that note. The useful feature here is that the signed mean costs \(1+c_2\), whereas a single estimate on a real clipping correction suffices for the two inputs **together**.

## 1. Polynomial and support

Use \((a,h)=(.132,.245)\). Below we also record \((.130,.265),(.132,.265)\). Put
\[
 T_a=1_{P^->X^a},\qquad k=\#\{p\mid n:\ X^a<p\le X^h\},
 \quad E_{a,h}=T_a(k-1)_+ .
\]
Thus \(T_a(1-k)+E_{a,h}=T_h\ge Y\). The **unit** price is charged on each distinct prime, not once per integer. Upper-bound \(T_a(1-k)\) with the signed polynomial W of [CI §2](../../round20/sieve/CI-folded.md) using these thresholds and the unit price instead of \(1/2\). Explicitly use the true small survival factor, the large upper test through a and, with a minus sign, one lower test through a for each marked p. The latter tests are on factors smaller than p; the p may be any mark and need not be the least. Combining and refining them by signed first-failure identities as below preserves the upper comparison. On \(T_a\) the signed polynomial is \(1-k\). Outside \(T_a\) it is nonnegative. Hence \(Y\le W+E_{a,h}\) even on squareful integers.

Use the same total levels \(d_0(v)=\max(.6,\theta(v))\) and \(\theta(t)=\min((1+t)/2,1-3t/2)\) as [R16](../../round16/lead/folded-upper.md). For the first selected prime of exponent v the cutoff on later factors is now \(\min(v,a)\) and the price is 1 everywhere. Below a every first prime passes the cube test. For \(a<v<.2\) the marked prime can still be inserted at the start of a lower tuple, producing an upper-support tuple; for \(.2<v\le h\) the unmarked level \(t(v)=d_0(v)-v\) is at least .3375, strictly greater than \(1/3\) and \(2a\). The usual detached slot 2 therefore fits. Take compact cells first; an arbitrarily thin neighborhood of .2 on the marked branch may use the detached choice on both sides and tends to zero in the coefficient.

For positions two and three use exactly the replacements and placement tests of R16 §§1–3, with \(q<\min(v,a)\) as second exponent. For the positive fourth positions use [R20 test B](../../round20/correlation/fourth.md) with the same new second cutoff. At each improved level the detached product has exponent in \((.2,4/15)\), its residual level exceeds \(1/3\), all intervening square-prefix tests are unchanged, and the total level is at most \(5/8\). The fourth certificate only uses the old strict interior \(v+q+3r<.6\). Thus no omitted third branch is opened by the fourth replacement. The transfer with input I follows from [CI §3](../../round20/sieve/CI-folded.md): a bounded factor of two on the old marked price does not change any error estimate, and the fixed exponents are all positive. In particular no switched test requires uniform distribution on arbitrary moduli through \(5/8\). The polynomial is tested against the true prime or prime-product input in each orientation, with the stated order of limits in CI. The ordinary mean of I tends to \(1+c_2\).

## 2. A simple reverse estimate

The mass \(e_{a,h}\) of \(E_{a,h}\) in \(X/L\) units is given exactly by [the Buchstab recurrence](e-mass.md):
\[
 e_{a,h}=\sum_{k\ge2,\ 3\le k+l\le7}(k-1)f_{k,l}(1)
\]
using the new endpoints a,h. Here \(2h<1,\ 8a>1,\ 2a+4h>1\), so \(l\le3\). This equals \(m(T_h)-m(T_a)+m(T_a k)\) by the pointwise identity. In the **reverse** direction \(E_{a,h}\) consists of bounded true product boxes with a prime of exponent at most h and at least a, providing a true medium SW axis. Thus, test the opposite integer by [R20 test A](../../round20/correlation/fourth.md). Its upper polynomial through .2 contains all of Y; its distribution proof uses the same shift residue, the true SW axis above and the unaltered signed modulus support. Repetitions and cell boundaries are negligible by CI §3. Hence
\[
 \limsup\langle I,E_{a,h}\rangle\le\limsup\langle Y,E_{a,h}\rangle
              \le (10/3-.06501144)e_{a,h}.
\]
This uses no hypothesis on the distribution of a specified opposite prime or prime pair. It works in either direction. It is essential not to charge E separately on the two disjoint classes of I.

## 3. Directed computation and result

With the old compact-cell and small-cutoff limits, the initial coefficient before the improvements is
\[
 g_0=\frac{10}3\left(1+\int_1^{.6/a-2}\frac{\log z}{1+z}\,dz\right)
       -\int_a^h\frac{2}{v\,t(v)}\log\frac{t(v)-a}{a}\,dv .
\]
Indeed \(3<.6/a<5\), giving the displayed first integration by the linear-sieve differential equation, and \(2<t(v)/a<4\) throughout the second integration. The upper-tail and lower-tail changes are **differences of exact limiting coefficients**, with the same partial derivative lower profiles as R16 §4. The unit weights multiply even the marked changes by one.

Run [unit_price.py](unit_price.py) with Python 3 and NumPy, assertions enabled. The components in order are the directed recurrence of [e_mass.py](e_mass.py) with the new factorial weights; the first two integrals from [R15](../../round15/lead/parity_budget.py) with 40,000 integration steps and mark mesh \(1/200000\); the two corrections of [R16](../../round16/lead/prefix_budget.py) on mesh \(1/3000\); and the [fourth](../../round16/repository/fourth_check.py) on mesh \(1/1400\). The R16 check drops first cells touching .2. The last mesh uses the floor for the second cutoff, deletes the cell indexed by that floor on the first coordinate as well as cells touching .2, and rounds h down for the first endpoint. Discarded gains are nonnegative. The recurrence arrays retain the checked \(90Q\) entry bound; each stage uses at most two predecessors, as before. For the log upper, the 21-term positive atanh sum on a ratio in \([1,2]\) loses fewer than 1024 units at scale \(10^{14}\), even summing up to six dyadic reductions: \(z^2\le1/9\) bounds propagation of flooring errors geometrically, and the series tail is less than one unit per reduction.

For .132/.245 the directed initial coefficient is at most 1.99860396947259. The certified reductions are .027425389090574 and .008306376197978, and the correction mass is at most .668974196160932. The following upper bounds are rounded **after** computing the whole right side \(J=(1+c_2)g+(10/3-.06501144)e_{a,h}\), not by substituting the printed rounded columns:

| a | h | signed g | mass | J |
|---:|---:|---:|---:|---:|
| .132 | .245 | 1.962873 | .668975 | 6.151701 |
| .130 | .265 | 1.649023 | .874671 | 6.189963 |
| .132 | .265 | 1.723964 | .828563 | 6.190660 |

Using the first row gives \(\limsup\langle I,Y\rangle<6.151701\). With the **single** [paired-price](../repository/paired-price.md) debit of .00027510 for \(Z+\langle F,G\rangle\), we have
\[
 \limsup \{Q+\tfrac12 b+\tfrac12\langle F,F\rangle\}<3.075713,
 \qquad \limsup(\bar D-.26346\bar T)/H<2.265386 .
\]
This remains far above a sufficient nonpositive bound. The mean absolute and signed estimates are comparisons only; the two prime classes of the output have not been separated.
