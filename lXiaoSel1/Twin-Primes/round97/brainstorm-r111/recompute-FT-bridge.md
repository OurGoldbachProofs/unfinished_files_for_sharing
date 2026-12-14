# R111 | A direct BV-to-rectangle bridge for tools.md (1)

**New derivation for independent paper review.** This is not a check of
Fouvry–Tenenbaum Lemma 4.10, its SW definition, or its printed logarithmic
parameters. It avoids them for this particular consumer. Import only the
usual prime Bombieri–Vinogradov theorem at arbitrary large endpoints
already used in z.7 (with any fixed desired logarithmic saving); the
multiplicative large sieve estimate needed here is proved below.
The separate Selberg computation and any sign/lower-bound problem are
not replaced by this lemma.

## 1. Statement, including adaptive labels

Let X be large, L=log X. For any bounded (say |alpha_m|<=1) coefficients
supported on X^.412 < m <= X^.4998, let

$$
 D_d(a)=\sum_m\alpha_m
 \sum_{X<mr\le2X}1_{\mathbb P}(r)
 \left(1_{mr\equiv a\bmod d}
           -\frac{1_{(mr,d)=1}}{\phi(d)}\right).
$$

For each fixed A>0, B=A+5, C=A+B+8 and R<=sqrt(X)/L^C,

$$
 \sum_{d\le R}\max_{(a,d)=1}|D_d(a)|\ll_A X L^{-A}.                \tag{R}
$$

Constants are uniform over all one-dimensional choices of alpha. They
can depend on the data and X, **not** on the particular r or d in a
summand. For any fixed 0<eta<.01, X^(.5-2eta) is below this R ceiling
for large X. With m=pq, p<q, the label factorization is unique;
alpha_m=W(x_p,x_q) 1_A(p,q)/C0 is allowed for any selected label set A,
even after inspecting the real sample, with C0>=sup W. Its support is
exactly within the display. Restrict d to odd and take a=-h for either
fixed h in {+2,-2}. Thus (R) gives [tools.md](tools.md) 7C769D30
equation (1). It does not permit the joint shifted-prime indicator to be
absorbed in the coefficients.

## 2. Freeze the product endpoints without a loss of level

Work on one truncated dyad M<m<=2M, N=X/M. Here
M>=X^.412/2, M<=X^.4998, N>=X^.5002; MN=X.
Partition the m interval into O(L^B) pieces of length <=delta M,
delta=L^-B. On each piece replace the actual r interval (X/m,2X/m]
by the interval at its left endpoint. All endpoints lie in [N/2,2N]
and each changes by O(delta N). For fixed m the symmetric difference
is contained in two short intervals. If (m,d)>1, both discrepancy
terms for this m vanish for unit a. Otherwise discard primality and
count integers in a single residue class for the first term. The total
boundary error on the **whole dyad**, after summing d and maximizing a,
is

$$
 \ll M\sum_{d\le R}
  \left(\frac{\delta N}d+1+\frac{\delta N+1}{\phi(d)}\right)
 \ll X L^{1-B}+M(R+L).
$$

We used sum_{d<=R} 1/phi(d) << 1+log R, obtained by inserting
d/phi(d)=sum_{e|d} mu²(e)/phi(e) and the convergent product
prod_p(1+1/(p(p-1))). Each m is charged just once, not once per
rectangle. The second term is power-small since MR<=X^.9998. Summing
O(L) dyads is harmless. There are now O(L^(B+1)) complete rectangles.

## 3. Rectangle discrepancy

On one rectangle write beta_r for the prime indicator of its frozen
interval, and include the m-piece support in alpha. Every r in support
exceeds R. Orthogonality on the unit group, removal of the principal
character and the triangle inequality reduce the sum of discrepancies to

$$
 \sum_{\ell f\le R,\ f>1}\frac{1}{\phi(\ell f)}
 \sum_{\chi\bmod f}^{*}
 \left|\sum_m\alpha_m1_{(m,\ell)=1}\chi(m)\right|
 \left|\sum_r\beta_r\chi(r)\right|.                              \tag{1}
$$

The star means primitive; f is the conductor and d=f ell. Each character
is induced from a primitive one (reduce the exponents in each prime-power
component of the unit group until the character no longer descends).
A common factor of f and ell is harmless: chi already vanishes on
nonunits modulo f, and only the m sum needs an additional coprimality
indicator. Always phi(f ell)>=phi(f)phi(ell).

For f<=L^C apply prime BV at both frozen endpoints. For any fixed T,
its maximum error at each such modulus is O_T(N L^-T), by taking a
single nonnegative summand of the BV sum. The endpoints are both
comparable to N and L comparable to log N. On summing a nonprincipal
primitive character over the reduced classes the common main term
vanishes. Thus the r sum in (1) is O_T(f N L^-T). Trivial summation of m
and the characters, and the reciprocal-phi sum for ell, cost
O_T(X L^(2C+1-T)) per rectangle. Take T>A+B+2C+6.

For larger f split into dyads F<f<=2F, with F>=L^C (start at L^C)
and F<=R. At each ell, alpha_m 1_{(m,ell)=1} is one fixed sequence
of squared norm O(M). Cauchy and the primitive large sieve below on
both sequences give, after summing ell, the per-dyad bound

$$
 \ll \frac{L}{F}\sqrt{M N(M+F^2)(N+F^2)}
 \ \le\ O(XL)
 \left(\frac1F+\frac1{\sqrt M}+\frac1{\sqrt N}+\frac{F}{\sqrt X}\right).
$$

Indeed 1/phi(f) <= (f/phi(f))/F. One may enlarge the f range after
Cauchy since only nonnegative norms remain. The bracket is
O(L^-C + X^(-.206)). The factor L for ell was already included.
Summing O(L) conductor dyads, then O(L^(B+1)) rectangles, still gives
O_A(X L^-A), as claimed.

## 4. Large sieve used in §3, with proof

For a sequence c in an interval of length Y>=1, put
S(theta)=sum_n c_n e(n theta), with e(t)=exp(2 pi i t). For primitive
chi modulo f,

$$
 \sum_{u\bmod f}^{*}\overline{\chi(u)}e(nu/f)
    =\chi(n)\tau(\bar\chi),\qquad |\tau(\bar\chi)|^2=f .
$$

For a unit n permute u. For a nonunit, g=(n,f)>1, primitivity gives
a unit v=1 mod f/g with chi(v) not 1; otherwise chi descends modulo
f/g by the surjectivity of reduction on units. Multiplication by v
proves vanishing. Squaring and summing over all n modulo f by additive
orthogonality gives the norm formula. It follows, by enlarging the
squared character sum of S on the reduced classes to all characters,
that

$$
 \sum_{f\le 2F}\frac f{\phi(f)}\sum_{\chi\bmod f}^{*}
       \left|\sum_n c_n\chi(n)\right|^2
 \le \sum_{f\le2F}\sum_{u\bmod f}^{*}|S(u/f)|^2
 \ll (F^2+Y)\sum_n|c_n|^2 .
$$

For the last step the reduced fractions are spaced by at least
1/(4F²) on the circle. Take disjoint arcs of this length centered
at them, bounding each point value of |S|² by its arc average plus
the integral of its absolute derivative there. After harmless
demodulation the frequencies are between 0 and Y; Parseval and
Cauchy give integral |(|S|²)'| <= 4 pi Y sum |c_n|².

## 5. Interface and limits

One can keep tools.md's level X^(.5-2eta) and its stated order of limits;
no change to its threshold or sample is required. If using the log-margin
level instead, choose a fixed sufficiently large A **before** C and the
sieve radius. For example, the individual discrepancy is
O(X tau(d)/d) on the selected labels because the product pqr has only
one admissible decomposition (r>sqrt X). For coefficients O(tau(d)^4),
Cauchy leaves the square root of
O(X sum_{d<=R} tau(d)^9/d)=O(X L^512) times the square root of (R).
The logarithmic exponent follows by the Euler product: first prime
coefficient 2^9, tail O(p^-2), and Mertens. A=530 suffices for o(H).
This optional check is not a theorem controlling lower signs. There is
still no contradiction in taking V=0 merely under capacity inequalities.
