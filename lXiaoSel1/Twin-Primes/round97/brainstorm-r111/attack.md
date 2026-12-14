# R111 attack — reversing the z.7 composite line onto even composites, with absolute tails

**RIGOROUS_PARTIAL_RESULT (paper argument for review); signed bound still OPEN.**
First fix \(h=+2\). For \(h=-2\) repeat every formula with that sign only;
all residue classes below change accordingly. There is no averaging in h.
Inputs are [z.7](../lead/diagonal.md) D4BFBB25 and the one-axis
Fourier moment in [LD14](../../round90/long-divisors/linear.md)
749E6411, §§2–4. The present transfer uses the latter *after* proving
a replacement of its free-prime majorant; LD14 by itself does not
give a two-composite tail. No changed parent weight, moving auxiliary
width, or new distribution conjecture is used.

## 1. Contract and outcome

Let \(n\in(X,2X]\), \(m=n+h\), \(P=1_{\mathbb P}\), \(L=\log X\),
\(\mathfrak S=2\prod_{\ell>2}(1-1/(\ell-1)^2)\), \(H=\mathfrak S X/L^2\).
Put \(v_d=\log_X d\). Use **exactly** z.7's \(p<q\) primes, \(u=n/(pq)\),
\(x=v_p>.206,\ y=v_q>x,\ x+y\le.4998,\ t=1-x-y\).
For the original \(G=1-f\), the original fixed smooth \(\psi\) supported
in \((-10^{-4},10^{-4})\) and equal to 1 near 0, write
\[
 W=2G(x)^2+2(G(x)+G(y)-G(x+y))^2,\quad
 T_t(u)=\sum_{e\mid u}\mu(e)(1-v_e/t)\psi(v_e),\qquad
 A(n)=\sum_{pq\mid n} W T_t(u)1_{u\ {\rm composite}}.
\]
Here and below each label sum is restricted to that triangle. In
particular the p-label need not be the least prime. The original quantity
is \(\mathcal C_X=H^{-1}\sum_n A(n)P(m)\). Define the auxiliary **right**
ramp with base **m** (not the parent's f or R)
\[
 D_a(m)=\sum_{d\mid m}\mu(d)(1-\log_m d/a)_+,\quad  .45\le a\le .5.
\]
Let \(\omega\) count distinct primes and let
\[
 J_{k,X}=H^{-1}\!\!\sum_{\substack{X<n\le2X,\ n\ {\rm odd}\\
                           \mu^2(m)=1,\ \omega(m)=k}} A(n)D_{1/2}(m).
\]
Then
\[
 \boxed{\ \mathcal C_X=-\sum_{k\ge2,\ k\ {\rm even}}J_{k,X}+o(1).\ }       \tag{1}
\]
On the right **both u and m are composite**, and only even m-orders
survive. All labels and the signs \(T_t(u)\) are retained. More strongly,
the sum of absolute errors of (1) **after grouping by the individual
pair** \(p,q\) is \(o(1)\). This is not an absolute error before grouping
the u-rows. With \(z=1.01\) the absolute incidence cost on
\(\omega(n)+\omega(m)>K\) on the right is \(O_{f,\psi}(z^{-K})\)
uniformly for large X, including absolute values *inside* the label sum.
The dyad and m in (1) are at the original X. This is an identity for
testing \(\mathcal C_X\), not a replacement of a prime hypothesis by an
assumed average.

For \(\mu^2(m)=1\) write its ordered prime exponents **in base m**
as \(b_1\le\cdots\le b_k\). For \(k=2\), \(D_{1/2}=2b_1\); for \(k=4\),
\(D_{1/2}=-4\min(b_1,(1/2-b_4)_+)\). For all \(k\ge3\) the ramp is
zero if \(b_k\ge1/2\): the remaining subset sum is a full difference
of a linear function. For \(k\ge3\) odd it vanishes everywhere, by
pairing complementary subsets and using
\((1-2s)_+-(2s-1)_+=1-2s\). The four-factor formula follows by
ordering the three smaller complementary pair sums as
\(b_1+b_2,b_1+b_3,\min(b_1+b_4,b_2+b_3)\) when \(b_4<1/2\)
(the order of these three is immaterial).

Thus one concrete test is the lower bound
\[
 \liminf_X\left\{J_{2,X}+J_{4,X}
                    +\sum_{k\ge6,\ k\ {\rm even}}J_{k,X}\right\}
                   \ \ge\ -.000618 .                                \tag{2}
\]
It is **not proved**. The location of the first unpaid term and the
envelope implication are in §5. This test does not estimate the
orthogonal complement of a line already discarded by a projection.

## 2. Two equal main terms, including arbitrary bounded label phases

Multiply W by any \(c_{pq}\) of modulus at most 1, which may depend on
X and both labels but is **constant along u**. Decorate A and all label
sums accordingly. Retain the discrete number
\(I_{c,X}=\sum_{p,q} c_{pq}W/(pqt)\). For \(c=1\) this tends by
Mertens to \(I=\int_T W\,dx\,dy/(xyt)\). No convergence is assumed for
varying c. For each fixed \(a<1/2\) we claim
\[
\begin{split}
 H^{-1}\!\!\sum_{n\ {\rm odd}}D_a(m)\sum_{pq\mid n} c_{pq} W T_t(u)
  &=I_{c,X}/a+o(1),\\
 H^{-1}\!\!\sum_{n\ {\rm odd}}D_a(m)\sum_{pq\mid n} c_{pq} W P(u)
  &=I_{c,X}/a+o(1).
\end{split}                                                        \tag{3}
\]
Every outer sum here is on the specified dyad. Since \(u>X^{.5002}\)
and \(T_t=1\) on prime u, subtraction is precisely \(H^{-1}\sum A_cD_a\).

**First line.** Expand e and d. On odd n the congruences are soluble
exactly for odd e,d and \((pqe,d)=1\), and give one class modulo
\(2pqed\). At real \(r\in[X,2X]\) write \(\gamma=\log_X(r+h)\).
Replace the progression count by the integral of
\(B_{a,\gamma}(v_d)=(1-v_d/(a\gamma))_+\) with density \(1/(2pqed)\).
The BV-norm (supremum plus total variation) in r of this factor is
bounded. Rounding costs \(O(X^{.4999+a+o(1)})=o(H)\) on all labels.
Removing \((d,pq)=1\) from the main term costs at most a fixed log
power times \(X^{-.206}\) after normalization by harmonic summation.
For \(F_t(v)=(1-v/t)\psi(v)\) the remaining inner sum is uniformly
\[
 \sum_{\substack{e,d\ {\rm odd}\\(e,d)=1}}
     \frac{\mu(e)\mu(d)}{ed} F_t(v_e)B_{a,\gamma}(v_d)
     =\frac{2\mathfrak S}{ta\gamma L^2}+o(L^{-2}).                  \tag{4}
\]
Indeed factor off \(\mu(j)/j\) in both variables. The correction has
Euler factors
\[
 \frac{1-\ell^{-1-s}-\ell^{-1-w}}
      {(1-\ell^{-1-s})(1-\ell^{-1-w})}\quad(\ell>2),
 \qquad \frac{1}{(1-2^{-1-s})(1-2^{-1-w})}\quad(\ell=2).
\]
Its coefficients are absolutely summable with a fixed small positive
power of the product of their indices, since the odd corrections
start with a product of the two inverse powers. Its value at 0 is
\(2\mathfrak S\). Discard indices \(>X^{10^{-6}}\) by that moment,
paying only \(O(L^2)\) for the inner absolute sums. For smaller indices
use the affine continuations at 0 in both Möbius sums; each difference
starts above a fixed power of X, with negligible signed sum by partial
summation and the zero-free-region PNT for \(\mu\), also for the
infinite linear tail. The identities
\(\sum\mu(j)/j=0,\ \sum\mu(j)\log j/j=-1\) give (4); the translated
intercepts disappear. The odd density \(1/2\) cancels the 2 in (4).
Here \(1/\gamma=1+O(1/L)\) **after** evaluating the signed sum.

**Second line.** Now \(u\) is a prime. We need the product \(pqu\)
in the fixed class \(-h\bmod d\), not a BV estimate for primes u
alone to level \(X^a\). The coefficient on \(j=pq\) is bounded:
the ordering determines the labels uniquely. On dyads \(j\asymp J\),
\(u\asymp U\) with \(JU\asymp X\), one has
\(X^{.412}\ll J\ll X^{.4998}\), \(X^{.5002}\ll U\ll X^{.588}\).
The following proof gives arbitrary log savings for the **sum of
absolute errors over odd d** up to \(3X^a\), uniformly at a common
upper endpoint in \([X,2X]\).

On rectangles use multiplicative character orthogonality, grouping
nonprincipal characters by primitive conductor \(r\sim R,\ d=kr\).
For fixed k the coprimality with k is placed on both sequences.
Cauchy and the multiplicative large sieve, using
\(\phi(kr)\ge\phi(k)\phi(r)\), bound a conductor dyad by
\[
 \ll \frac{\sqrt X}{R\phi(k)}
        \sqrt{(J+R^2)(U+R^2)}
 \ll\frac{X/R+X^{.794}+R\sqrt X}{\phi(k)} .
\]
Sum over \(k\le3X^a/R\), costing a logarithm. For \(R>L^B\) this
suffices with B large, since a is fixed below \(1/2\). Small conductors
use Siegel–Walfisz on the **u** interval; the coprimality with k
excludes \(O(L)\) primes. No SW condition on the coefficient \(c_{pq}\)
is needed. To recover product endpoints use j cells of ratio
\(1+L^{-D}\), cutting u by the endpoint at a representative j.
Boundary rows lie in intervals of total length \(O(XL^{-D})\) at the
two common endpoints and have bounded multiplicity. Their actual
sum over d costs at most \(\tau(n+h)\) per row, and the model costs
\(O(L)\). Cauchy and the ordinary divisor second moment suffice.
Choose D first, then B and the SW saving for the polylogarithmic
cell count. Partial summation for \(B_{a,\gamma}\) is valid with a
common integration variable since the derivatives are \(O(1/X)\)
uniformly in d off the single break. There is no supremum over
different endpoints after taking a signed sum.

Replacing the coprime principal by the unrestricted one costs a
power since the three primes exceed \(X^{.206}\) and
\(\sum_{d\le3X^a,\ \ell\mid d}1/\phi(d)\ll L/(\ell-1)\).
The odd Möbius model
\(\sum_{d\ {\rm odd}}\mu(d)B_{a,\gamma}(v_d)/\phi(d)
=\mathfrak S/(a\gamma L)+o(1/L)\)
follows by the one-variable convolution of z.7 §1. The u prime
count at each pair is \((1+o(1))X/(pqtL)\) uniformly by PNT. This
proves (3), including its uniformity in the phases.

## 3. Absolute tails and continuity: getting to the exact half

Let \(j=\omega(n),\ k=\omega(m)\), n odd. For
\(D_n^*=\sum_{pq\mid n}W|T_t(u)|\), **without** the composite cut,
\[
 D_n^*\ll_f |{\textstyle\sum_{e\mid n}}\mu(e)\psi(v_e)|
       +|{\textstyle\sum_{e\mid n}}\mu(e)v_e\psi(v_e)|.
\]
Indeed p,q exceed the short support, so either short divisor sum
on u equals that on n, **including repeats**. There are boundedly
many labels and \(1/t\le2\). This step is used only after taking
absolute values. We prove, with \(z=1.01,\ \beta=.01\), uniformly for
\(a,b\in[.45,.5]\),
\[
 \frac1H\sum_{n\ {\rm odd}} z^{j+k} D_n^* |D_a(m)|\ll1,\qquad
 \frac1H\sum_{n\ {\rm odd}} z^{j+k} D_n^* |D_a(m)-D_b(m)|
                     \ll |a-b|^\beta .                              \tag{5}
\]
Constants may depend on \(f,\psi\). Two complementary ranges are
important; a crude absolute Fourier bound on the linear ramp in
the entire sum would not be summable.

### 3a. When \(j\ge k/100\)

We use the following elementary bound for arbitrary \(0\le f_\ell,g_\ell
\le B,\ B\ge2\), on odd primes:
\[
 \sum_{n\ {\rm odd}}\prod_{\ell\mid n}f_\ell\prod_{\ell\mid m}g_\ell
 \ll_B \frac X{L^2}
     \exp\left(\sum_{2<\ell\le X^\rho}
                     \frac{f_\ell+g_\ell}{\ell}\right),\quad \rho=10^{-4}.       \tag{6}
\]
Here and below the elementary upper sieve used is the two-root bound
of [LD12 §2](../../round89/long-divisors/riesz.md): on an interval of
length V after fixing the progression, excluding two distinct residues
at every odd prime through \(Z\le V^{1/1024}\) except primes dividing d
costs \(\ll V(\log Z)^{-2}\prod_{\ell\mid d,\ell>2}(1-2/\ell)^{-1}\).
One can see the uniformity directly by Selberg's upper-bound sieve
with divisor radius \(V^{1/8}\): its denominator contains the sum
of squarefree products of \(2/(\ell-2)\) up to the radius. This is
a fixed fraction of the full product, by taking the first moment of
\(\log d'\) in the product measure, at most \(2\log Z+O(1)\).
The rounding term is \(O(V^{1/4+o(1)})\) by divisor bounds on the
lcm multiplicities and on the number of forbidden classes. Bounded Z
is harmless.

To prove (6), take the distinct odd primes of \(nm\) up to \(X^\rho\)
in increasing order until their product d exceeds \(X^{.1}\), or
exhaust them. Thus \(d\le X^{.1+\rho}\). Each chosen prime is assigned
to exactly one of n and m since the shift is 2 in absolute value.
The prescribed congruences put n in one class mod \(2d\). Sieve the
remaining small primes through \(Z=X^\rho\) on exhaustion, or through
the last selected prime on crossing. On exhaustion the factors above Z
cost only \(O_B(1)\). Summing over d and assignments gives the Euler
product with local term
\(1+(f_\ell+g_\ell)/(\ell-2)\), bounded by the right exponential
times a constant. On crossing, take \(\log_X Z\in(r,2r]\), with r
decreasing dyadically from \(\rho/2\). The factors above Z cost
\(\le B^{3/r}\). Insert
\(1\le e^{-.1C/(2r)}d^{C/(2rL)}\)
and sum the Euler product up to \(X^{2r}\). Its extra cost is \(O_{B,C}(1)\)
multiplicatively since
\(\sum_{\ell\le X^{2r}}(\ell^{C/(2rL)}-1)/\ell\ll_C1\)
by weighted Mertens. Take C sufficiently large depending only on B,
so the remaining \(r^{-2}\exp(-1/r)\) is summable. This proves (6)
also when the last selected prime is bounded.

Put \(\lambda=1/4,\ \sigma=z(z/\lambda)^{100}\), fixed constants.
Then \(z^{j+k}\le\sigma^j\lambda^k\) here. Fourier inversion on the
two smooth functions of n gives a Schwartz majorant at frequency \(\xi\)
times \(\prod_{\ell\mid n}\min(2,|\xi|v_\ell)\). For m take the even
extension \((1-|v|/(a\log_X m))_+\). Its Fourier transform in radians
has magnitude \(\ll(1+|\eta|)^{-2}\), uniformly in m. The difference
at a,b is
\(\ll |a-b|^\beta(1+|\eta|)^{-2+\beta}\)
by differentiating the transform of the triangle and interpolating.
After absolute values (6) with the corresponding local factors times
\(\sigma,\lambda\) costs, in H units, at most
\[
 C_\sigma (2+|\xi|)^{2\sigma}(2+|\eta|)^{2\lambda}.
\]
This follows by splitting each prime sum at \(v_\ell=(2+|\xi|)^{-1}\)
or its \(\eta\) analogue. Both integrals converge since
\(2\lambda+\beta<1\). Truncating \(\sigma\) at a smaller variable
value in this argument is not necessary.

### 3b. When \(j<k/100\)

Let \(B_3(n)\) be the product of \(\min(1,v_\ell)\) at the first
three distinct primes of n, or all of them if fewer. Pairing the
divisors in each smooth sum at these primes (bounded derivatives
through order three) gives \(D_n^*\ll 2^j B_3(n)\). Thus it suffices
to prove the LD14 estimates for the m ramp with the multiplier
\(B_3(m-h)\) in place of \(P(m-h)\), and order weight at most
\(w^k,\ w=z(2z)^{1/100}<1.018\).

Here are the changes to that proof. Discard \(k>20\log L\) via
\(\sum_{m\le3X}(4w)^{\omega(m)}\ll X L^{4w-1}\)
and \(2^{-20\log L}\), and discard \(m/\operatorname{rad}(m)>X^{.1}\)
by a square divisor \(>X^{.1}\) and Cauchy. Both costs tend to zero
even using the trivial Lipschitz bound \(O(2^k|a-b|)\) for differences.
The two O(1)-length endpoint changes to the m dyad are harmless for
the same reason. Choose r the largest exponent-one prime of m, so
\(m=Mr\), \(r\nmid M\), \(Y=X/M\gg X^{1/(2k)}\). It is enough to show
\[
 \sum_{\substack{r\sim Y\\ r\ {\rm prime},\ Mr-h\ {\rm odd}}}
          B_3(Mr-h)\ll k^3 Y/L^2 .                                \tag{7}
\]
Take \(Z=Y^\rho\). When there are \(i<3\) distinct prime factors of
\(Mr-h\) through Z, fix their product d. It is coprime to M. Count r
on this progression by sieving \(r,Mr-h\) through Z except for factors
of d and M. The cost is \(\ll kY/(d\log^2 Z)\): d has bounded order
and the product for the omitted primes of M is \(O(k)\), by ordering
the distinct odd primes and using \(\ell_i\ge 2i+1\).
Now multiply by \(\prod_{\ell\mid d}v_\ell\) and sum, using
\(\sum_{\ell\le Z}v_\ell/\ell\ll\log Z/L\).
If there are at least three, fix the first three
\(\ell_1<\ell_2<\ell_3\). Sieve only to \(\ell_3\), excluding the same
exceptions, and multiply by their three exponents. The total is
\[
 \ll\frac{kY}{L^3}\sum_{\ell_3\le Z}
 \frac{1}{\ell_3\log\ell_3}
 \left(\sum_{\ell<\ell_3}\frac{\log\ell}{\ell}\right)^2
 \ll\frac{kY\log Z}{L^3}.
\]
All the sieves have progression lengths \(\gg Y^{1-3\rho}\)
and \(Z\le (Y^{1-3\rho}/3)^{1/1024}\) eventually. This proves (7).
Using just two smallest factors with a common sieve limit in the
last sum would lose a \(\log\log Z\).

In LD14 §2 (3), (7) therefore gives exactly the same majorant over M:
for any bound \(A_M\) uniform in the free r, after normalization
the cost is \(\ll\sum_M z_1^{\omega(M)}A_M/M\), \(z_1=1.03\),
since \(k^3w^k\ll z_1^{k-1}\). No factor \(B_3\) remains in the
Fourier argument. The two phases there are those of the **m-based**
ramp: \(|2a-1\pm1|\ge .9\); the \(O(1/L)\) shift
\(\log_X m-1\) stays inside the permitted supremum. Hence LD14
§§3–4 (5)–(9) apply unchanged with \(\sqrt2 z_1+\beta<1.5\).
Explicitly the frequency dyad T is bounded before the Hölder factor
by \(Q^{\sqrt2z_1-3/2+\epsilon}(T/Q)^{-1/2}\),
\(Q=\min(T,L)\), summable also after \(T^\beta\).
The order-one prime m case is absent in this range. This proves (5).

### 3c. Repetitions, the exact endpoint and grouping

At bounded \(j,k\), the cost of a prime \(\le X^\epsilon\) on either
side is \(O_{j,k}(\epsilon^{1/4})\) in H units. To see this in the
same proof as §3a, take both order multipliers \(1/4\) (bounded orders
permit this at a constant cost). At the affected frequency \(\xi\)
replace the product of the factors \(b_\ell=\min(2,|\xi|v_\ell)\)
by
\[
 2^{j/4}(\epsilon|\xi|)^{1/4}\prod_{\ell\mid n} b_\ell^{3/4}
\]
or use the m analogue. The prime sums in (6) grow by at most
\((2^{3/4}/4)\log(2+|\xi|)+O(1)\) on that axis, still integrable
even for the triangular transform. Above the small-prime cutoff,
repeated factors on either side cost \(O_{j,k}(X^{1-\epsilon}/H)\)
by the square count. Apply (5) first to truncate orders, then fix the
cut and take \(X\to\infty\), then remove the cut and the order bound.
This proves negligible repeated-m cost; no repetition of u was deleted
in (3).

By the difference part of (5), (3) gives
\(\limsup_X \sup_{|c|\le1}|H^{-1}\sum A_cD_{1/2}|
 \ll |.5-a|^\beta\) for each fixed \(a<.5\).
Only now let a increase to .5. This is total variation in the label
pairs by duality. The squarefree parity identities of §1, (5), and
the negligible repeated-m bound give (1). The argument does **not**
pass the BV estimates to a variable endpoint at level \(X^{1/2}\).

## 4. A check on the main term: the first nonzero even layer

Let \(b_r=\log r/\log m\), and on \(m=rs,\ r<s\) both prime define
\[
 \mathcal L_{2,X}=\frac1H\!\!\sum_{\substack{p,q,u\ {\rm prime}\\
         X<pqu\le2X,\ m=pqu+h=rs,\ r<s\ {\rm prime}}}2b_r W .
\]
Then
\[
                 J_{2,X}=2(\log 2)I-\mathcal L_{2,X}+o(1).          \tag{8}
\]
This also holds on each fixed \(b_r\)-interval in \((0,.5)\), with
\(2\log 2\) replaced by the integral of \(2/(1-b)\) on that interval.

Proof: first fix \(b_r\ge\epsilon>0\). In \(A_{\rm full}\) expand e,
but do **not** reveal u beyond this. The right side \(m=rs\) is a
true product of two primes on a fixed positive-power box. Its
progression modulus \(pqe\le X^{.4999}\) is odd and determines
p,q,e uniquely (all factors of e are smaller than p). It has class h,
with no condition on the free quotient u. Apply the rectangle proof
of (3) to r,s instead of j,u. At a dyad \(r\asymp R_0\) both axes
are \(\gg X^{\epsilon/2}\), so the middle term in the large sieve is
\(O(X^{1-\epsilon/4})\); use SW on s. The ordering, fixed ratio cut
\(b_r\in[\epsilon,b]\), and weight \(2b_r\) are allowed by small
multiplicative rectangles: a boundary or diagonal strip has
\(O_\epsilon(XL^{-D+O(1)})\) integer pairs by fixing one variable and
counting the other in an interval of relative width \(O_\epsilon(L^{-D})\)
plus one endpoint. There are \(O(X^{1-\epsilon/2})\) endpoint losses.
Each true product has bounded multiplicity; pay \(\tau(m-h)+O(L)\)
by Cauchy. Freezing the bounded Lipschitz weight costs the same
log savings. Dropping shared primes from the unit principal has power
cost as before. Thus the unconditioned m total times
\[
 \sum_{p,q}\frac{W}{\phi(pq)}
       \sum_{e\ {\rm odd}}\frac{\mu(e)F_t(v_e)}{\phi(e)}
       =(\mathfrak S/L)(I+o(1))
\]
is the main term before H normalization. By PNT on the last prime
and Mertens on the first, that m total is
\((X/L)(\int 2\,db/(1-b)+o(1))\). Strict versus weak faces have
zero limiting cost by the same argument or shrinking the fixed box.
The tail \(b_r<\epsilon\) can be removed by (5) and §3c on the
full T side, and likewise on the u-prime side since \(T_t(u)=1\)
there. Let \(\epsilon\downarrow0\). Subtraction proves (8).

The same calculation works on fixed compact boxes of any fixed m-order
\(k\ge2\), with one prime as SW axis and the other \(k-1\) as bounded
multiplicity coefficients after sorting. The signed ordinary factor
there is \(\int D_{1/2}(b)\,db_1\cdots db_{k-1}/\prod_i b_i\) on the
ordered simplex \(\sum b_i=1\). Only the **full** T price is accounted
for by these separate BV steps.

## 5. First mismatch, sufficiency and accounting

Already in (8), e.g. on \( .30<b_r<.35\), the composite restriction
cannot be reinstated using the same theorem. Modulus \(pqe\) sees
\(m\equiv h\bmod pqe\) with unit principal. Testing
\((m-h)/(pq)\) for primality on that progression depends on the actual
r,s and the labels, not just on the modulus. Absorbing it into the
r or s sequence destroys the independent-coefficient step in the
rectangle proof. Conversely, fixing p,q and treating u as the SW
axis does not make \((pqu+h)/r\) a free variable. The needed gain
is on the **signed total** (2); estimating (8) alone would not remove
the other even layers. The tail bound is not a small numerical error
at \(k=6\). No sign has been obtained for that total.

In particular z.7 gives, on each sign,
\(\mathcal C_X+[V_3^T]=I+o(1)\), \(I>.0333500166172245\), so that
(1) is equivalently
\(\sum_{k\ge2,\ k\ {\rm even}}J_{k,X}=[V_3^T]-I+o(1)\).
By [L48](../literature/pair-square.md) CA0530E0 (first line only),
\[
 \limsup_X\left\{M_X+1.36067B_X
              +.175\sum_{k\ge2,\ k\ {\rm even}} J_{k,X}\right\}
       \le 4.75196507610-.175 I .
\]
If (2) were proved, it would give
\(\limsup(M_X+1.36067 B_X)<4.74623697320\); no portion is booked here.
Unconditional parent cap still \(4.75196507610\), sufficient
\(\liminf M_X\le2.17586184757\) still open. This is a one-time change
of the test, not a second credit for [V3], for an even-layer partner,
or for a collar. No new Lean check, no external release.
