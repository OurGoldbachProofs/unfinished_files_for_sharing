# R95-L2. A signed true-prime law at the least-factor boundary

Paper derivation (classical inputs and [LD14](../../round90/long-divisors/linear.md) as below). This prices **all layers with their signs first**. It does not price just two and three primes at 8a; it does not assert a positive lower bound for twins. No formalization or priority claim.

## 1. Statements and use

For each \(h=2,-2\) separately write \(I=(X,2X], L=\log X,\ H=\mathfrak S X/L^2,\ \mathfrak S=2\prod_{p>2}(1-(p-1)^{-2})\), \(P=1_{\mathbb P}\) and \([g]=H^{-1}\sum_{n\in I}g(n)P(n+h)\). For \(m>1\) define
\[
  R_v(m)=\sum_{d\mid m}\mu(d)(v-\log_m d)_+,\quad
  J(m)=2R_{1/2}(m),\quad
  F(m)=\sum_{d\mid m}\mu(d)(1-2\log_m d)_+^2 .
\]
Thus J is LD14's normalized half ramp, not a Dirichlet series parameter. All marks p below are odd primes. Put \(x_p=\log_X p\). We obtain two different laws.

**Quotient half ramp (fixed powers).** For fixed \(0<l<b\le1/21\),
\[
 \sum_{X^l<p\le X^b}
 \left|\,[1_{p\mid n}J(n/p)]-\frac{2}{(p-1)(1-x_p)}\,\right|=o(1).         \tag{1}
\]
This allows arbitrary bounded tests depending on the mark p. It does not require the mark to be the least in n.

**Actual least prime (narrowing band).** For any \(0<\beta<3/2-\sqrt2\), uniformly in the constant on the right for fixed \(0<a\le1/21\),
\[
 \limsup_{X\to\infty}
 \sum_{p\le X^a}
 \left|\,[1_{P^-(n)=p}F(n)]-\frac{8 x_p}{p-1}\,\right|
         \ll_\beta a^{1+\beta}.                                         \tag{2}
\]
For example \(\lim_{a\downarrow0}\limsup_X|[1_{P^-(n)\le X^a}F(n)]/a-8|=0\). The order of limits is essential. The statements concern genuine shifted primality and marked integer samples, no independent model. They are compatible with the classical odd-layer-zero parity allocation.

**Direct use.** In an LD13/LD30 calculation, first delete \(P^-(n)\le X^a\) from the signed total \([F]=4+o(1)\). For the rest, upper-charge the positive part on odd layers \(k\ge7\) by its **entire** previous upper bound; even \(k\ge4\) vanish on squarefree rows and \(k=5\) is nonpositive. The negligible repeated factors may be discarded by [LD12 (1),(5)](../../round89/long-divisors/riesz.md). With \(B=[P]\) and \(V_j(I')\) as in [batch30 §1](../../community/batch30/least-band.md), using [LD30](../long-divisors/pairs.md)'s expense .178998867 gives
\[
 \liminf (B+V_2((a,1])+V_3((a,1]))
   \ \ge\ 3.821001133-8a-O_\beta(a^{1+\beta}).                           \tag{3}
\]
A replacement high-layer certificate may be used **instead**. Disjoint higher least-mark expenses are unaffected. In contrast, [R95-L1](strong-quotient.md) prices the small two/three layers separately from all the higher layers, with an explicit limiting upper certificate of about \(18.2a\) near zero.

The ordinary two/three sum removed from the benchmark in (3) is \((4+8\log2)a+o(a)\): in [R94d §3](../../round94/literature/least-low.md) integrate \(4(1+\int_0^T\rho_x(t)\,dt)\) using \(\rho_x\le 2/(1+e^t)\) and its pointwise limit as \(x\downarrow0\). Thus the sufficient margin **relative to that ordinary comparison only** increases at first order by \((8\log2-4)a>0\). No numeric cutoff is certified by an implicit \(O_\beta\), and no bound on the still unpaid part follows automatically. In particular the double-even model has the same \(8a\) boundary from doubled pairs alone.

## 2. A uniform transfer of LD14, with one or two fixed marked primes

Here is the precise variation needed; it avoids applying LD14 to an arbitrary coefficient on n. Fix an odd integer \(D\le X^{1/5}\) with at most two distinct prime factors, \(Y=X/D\), and write
\[
     \mathcal N_D(f)=\frac{\log^2Y}{Y}\sum_{Y<m\le2Y}|f(m)|P(Dm+h).
\]
For any maps \(v(m),w(m)\in[1/3,2/3]\), each of range diameter at most \(C/\log Y\), with \(\sup_m |v(m)-w(m)|\le\tau\le1\),
\[
 \mathcal N_D(R_v)\ll_C1,\qquad
 \mathcal N_D(R_v-R_w)\ll_{\beta,C}\tau^\beta.                           \tag{4}
\]
The estimates are uniform over such D. Here \(R_v\) on an individual m has its own stated parameter; this is not the larger assertion with unconstrained ranges.

To verify (4), run [LD14 §§2–4](../../round90/long-divisors/linear.md) with Y in place of X, \(z=1\), cutoff margin \(1/3\) and a fixed \(z_1>1\) as in its (2). All exception estimates for \(k=\omega(m)>20\log\log Y\) and \(m/\operatorname{rad}(m)>Y^{1/10}\) are absolute on m, and their differences have an extra factor \(\tau\) by the elementary \(2^k\) Lipschitz bound. For \(k=1\) the prime-power exceptions are negligible and the prime row uses the two-root sieve below.

For the final prime q on \(m=Mq\), LD14 (3) holds unchanged: the forms now are \(q,DMq+h\), q in \((Y/M,2Y/M]\), \(Y/M\gg Y^{1/(2k)}\). At odd sieve primes not dividing DM there are two distinct roots. At those dividing DM only one remains, contributing a loss bounded by
\[
 \prod_{\ell\mid DM,\ \ell>2}(\ell-1)/(\ell-2)
 \le 3\prod_{\ell\mid M,\ \ell>2}(\ell-1)/(\ell-2)\ll k.
\]
Ignore 2 for the upper test. The integer congruence errors count residue classes, independent of the size of DM. Thus the bound \(O(k^3Y/(M\log^2Y))\) with the same absolute sieve argument in LD12 is uniform. This is the only transfer of the prime input required.

After that step the oscillatory integrals, Euler sums and their derivatives in LD14 (5)–(7) are directly the same. In (8) the outer frequency \(b_\sigma=(2v(m)-1+\sigma)(1+\log(m/Y)/\log Y)\), \(\sigma=\pm1\), has magnitude at least \(2/3\), and lies in an interval of length \(O_C(1/\log Y)\). The proof takes a supremum over this very interval **before** summing the coefficients; the estimates are independent of its center in the allowed range. This proves the single cutoff version of LD14 (9). For the difference, use the same estimate for each endpoint or interpolate \(v_s=(1-s)v+sw,\ 0\le s\le1\). At each fixed s its range still has the stated diameter; the derivative multiplies the oscillatory integrand by \(2it(1+\log(m/Y)/\log Y)(w-v)\). Apply the \(j=1\) version of (8) for that s after bounding \(|v-w|\le\tau\), then integrate in s. This gives the same extra factor \(O(\min(1,T\tau))\) on each frequency block of length T. Low and very high frequencies use the absolute bounds in LD14 §2 with \(\min(1,t\tau)\le(t\tau)^\beta\). The same dyadic sum, using its strict parameter inequality (2), proves (4). Multiplying (4) by \(Y/(H\log^2Y)\ll1/D\) returns to our normalization.

## 3. The divisor just reaching the quotient midpoint

Use [Maynard, *Primes in arithmetic progressions to large moduli I*, v2 Theorem 1.1, p.3, (1.3)–(1.5)](https://arxiv.org/pdf/2006.06572v2#page=3). The sum there is of absolute errors over two modulus variables at a **common endpoint** and fixed residue. Take \(\alpha=1/2-\delta,\ 0<\delta<1/10\) fixed. First replace J by \(2R_\alpha\). Split \([l,b]\) into fixed narrow cells; for a cell \([u,v]\), the two modulus ranges are \(Q_1=X^v\) for p and \(Q_2=(2X^{1-u})^\alpha\) for \(d\mid n/p\). The limiting exponents of the three left sides at zero cell width are
\[
 x+2\alpha(1-x),\quad 12x+7\alpha(1-x),\quad20x+19\alpha(1-x).
\]
At \(\alpha=1/2\) they are \(1,3.5+8.5x,9.5+10.5x\); **not** strictly admissible. For fixed \(\delta>0,\ x\le1/21\), all three are strictly below \(1,4,10\), respectively. Choose cell widths and Maynard's positive \(\epsilon\) small enough, retaining the \(100\epsilon\) margins, at every endpoint \(y+h\) for \(X\le y\le2X\). Both variables are odd; the residue is h and no coprimality between p and d is assumed.

Expand \(2R_\alpha\) and apply that theorem at each common end before integrating the weights by parts. The positive-part cut at \(d=(y/p)^\alpha\) is continuous, and the derivative is \(O(1/y)\) wherever it exists. The absolute errors after summation are \(O_{\delta,l,A}(XL^{-A})\), so one may sum absolute values over p **outside** the d sum. Replace \(1/\phi(pd)\) by \(1/((p-1)\phi(d))\): the discrepancy only for \(p\mid d\) costs \(O(XL^{O(1)}\sum_{p>X^l}p^{-2})\). The odd Möbius moments [LD1 (3)](../../round86/long-divisors/ledger.md) yield, uniformly in the cell,
\[
 \sum_{d\ {\rm odd}}\frac{\mu(d)}{\phi(d)}\,2(\alpha-\log_{y/p}d)_+
  =\frac{2\mathfrak S}{\log(y/p)}+O_A(L^{-A}).
\]
PNT and \(\log(y/p)=(1-x_p)L+O(1)\) now give the main term in (1). Finally (4) with \(D=p\) costs \(O_\beta(\delta^\beta\sum_{X^l<p\le X^b}1/p)\) for returning to J. Take the limit in X first, then \(\delta\downarrow0\). This proves (1); it does not require any uniformity in Maynard's constants as the margin shrinks.

## 4. The least marker versus an available marker

Let \(x=x_p,\ \xi=\log_n p,\ m=n/p\). On \(p\nmid m\), pair the divisors with and without p to obtain exactly
\[
 F(n)=4\xi(1-\xi)\int_0^1
        2R_{(1/2-s\xi)/(1-\xi)}(m)\,ds.                                 \tag{5}
\]
Indeed the difference of two squared positive parts is the integral of twice the linear positive part. For \(p\le X^a\), the parameters in (5) lie in the interval in (4), vary over \(O(1/L)\) for a fixed p and s, and are within \(O(x)\) of \(1/2\). Since \(|\xi-x|\ll x/L\), (4) bounds the cost on this p row of replacing (5) by \(4x(1-x)J(m)\) by \(O_\beta(x^{1+\beta}/p)\). Discard the original rows \(P^-(n)=p,\ p^2\mid n\) with F by LD12's absolute repeated-factor estimate, at total cost \(o(1)\).

We still need to extend the **approximating** rows to all \(p\mid n\), including \(p^2\mid n\) and rows with smaller marks. This is where a second, possibly equal, marked prime matters. If \(q\le p\) divides m, write \(m=q^j w,\ q\nmid w,\ j\ge1\). For \(q^j\le X^{1/10}\) let \(\theta=\log_m w\); pairing once more gives
\[
 J(m)=2\theta\left(R_{1/(2\theta)}(w)
                  -R_{1/(2\theta)-\log_w q}(w)\right).                  \tag{6}
\]
Indeed the Möbius term includes q once or not at all, regardless of j. Both parameters stay in \([1/3,2/3]\) on the stated ranges and have diameter \(O(1/L)\) for fixed \(p,q,j\); their difference is \(O(\log_X q)\). Use (4) with \(D=pq^j\), extending the nonnegative majorant of the exact-\(j\) rows if needed. This bounds the extra cost by
\[
 O_\beta\left(\sum_{p\le X^a}\frac{x_p}{p}
              \sum_{q\le p,\ j\ge1}\frac{x_q^\beta}{q^j}\right)
 \ll_\beta \sum_{p\le X^a}\frac{x_p^{1+\beta}}p
 \ll_\beta a^{1+\beta}.                                                  \tag{7}
\]
The prime harmonic estimates follow by partial summation. The omitted \(q^j>X^{1/10}\) have \(\sum_{q\le X^a,j:q^j>X^{1/10}}q^{-j}\ll X^{a-1/10}\). The number of n divisible by such \(pq^j\), summed with multiplicity, is \(O(X^{1+a-1/10}(1+\log L))\); the divisor bound \(|J|\le2^{\omega(n)}\ll_\epsilon X^\epsilon\) absorbs them. This includes \(q=p\).

Use (1) on \(X^l<p\le X^a\), now with factor \(4x_p(1-x_p)\). For \(p\le X^l\), summing the approximants in absolute value costs \(O(\sum x_p/p)=O(l)+o(1)\) by (4), and likewise for their proposed mains. Let \(l\downarrow0\) after the X limit. Equations (5)–(7) now give (2). In particular no factor of \(\log\log X\) was spent on the second marker. This would not follow from just dropping the least-prime condition in a signed sum.

**Replay.** [marker_tv.py](marker_tv.py) tests 1,844 exact rational (5) identities, 5,532 prime-power (6) identities, and the exact pairing pattern numerically on 26,796 / 26,757 actual composite rows with a nonrepeated least factor at \(X=2^{19}\), \(h=-2,+2\). The last sample deliberately covers all least-prime sizes, not a purported numerical test of the limiting \(1/21\) range. It also shows thousands of negative F entries; taking a positive two-layer subtotal in (2) would not be justified.
