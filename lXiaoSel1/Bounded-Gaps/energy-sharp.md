# Short numerators, sharp rational energy and a four-factor residual

**Internal argument for review.** We strengthen [energy.md](energy.md), obtaining an input for a larger mixed collection than the trial requires. This does not settle the actual signed estimate for primes. In this note the specialized analytic ingredient for the one-free-factor proof remains just the prime-modulus Weil bound as used in kl1-mobius.md. The two-free-factor subtraction still invokes kl2-hb.md.

## 1. Sharp multiplicity for fractions with short numerators

For positive integers $m\asymp M$, $1\le h\le Z$, assume $1\le Z\le M^{2/3}$ and $M\le X^{O(1)}$. Then
\[
 \#\left\{\frac{h_1}{m_1}-\frac{h_2}{m_2}
       =\frac{h_3}{m_3}-\frac{h_4}{m_4}\right\}\ll (MZ)^2 X^{o(1)}.                \tag{1}
\]
The count is of ordered tuples of pairs, **including unreduced multiples**.

First restrict to reduced fractions $y/d$ where $d\asymp B$, $1\le y\le Y\le B^{2/3}$. Put $L=\operatorname{lcm}(d_1,d_2,d_3,d_4)$. By the maximum-valuation argument of energy.md §1, $L^2\mid\prod_j d_j$ and $L\ll B^2$. More precisely,
\[
 \prod_{i<j}(d_i,d_j)\ \le\
 L\left(\frac{\prod_jd_j}{L^2}\right)^3 .
\]
At a prime the sorted valuations are $a\le b\le c=c'$, and the exponents on the two sides are $3a+2b+c$ and $3a+3b+c$. Consequently some pair, say $i,j$, has gcd $G\ll B^2 L^{-5/6}$. For fixed $L$ the denominator tuple has at most $\tau(L)^4=X^{o(1)}$ possibilities. Fix the two other numerators. Any two solutions for $y_i$ differ by a multiple of $d_i/G$, and $y_i$ fixes $y_j$. Thus the total is
\[
 \ll X^{o(1)}Y^2\sum_{L\ll B^2}(1+YB L^{-5/6})
 \ll X^{o(1)}Y^2(B^2+YB^{4/3})\ll X^{o(1)}(BY)^2 .
\]
For unrestricted fractions group by the exact gcd $g=(m,h)$. Each group has $B=M/g,\ Y=Z/g$ and still $Y\le B^{2/3}$. On a common circle with denominator-clearing integer $P=\operatorname{lcm}_{m\asymp M}m$, the fourth power of the $L^4$ norm of $\sum_{m,h}\exp(2\pi i(P h/m)x)$ is the desired count by orthogonality. The triangle inequality over $g$ costs at most $\sum_{g\le Z} X^{o(1)}\sqrt{MZ}/g$, proving (1). The large size of $P$ is irrelevant to this exact orthogonality.

Inserting (1) in the **zero** case of energy.md §1 and keeping the nonzero case unchanged gives, in exactly the same notation and for $Z^3\le M^2$,
\[
 \sum_{Q\in\mathcal Q}|S_Q|\ll X^{o(1)} RMNZ\,
    N^{-1/4}(1+R/(MZ)^2)^{1/4}.                                                \tag{2}
\]

## 2. A one-free-factor estimate up to $X^{.515}$

Let $\mathcal Q$ be **any** subset of the squarefree moduli in $[X^{.4999},X^{.53992}]$. Put $D_*=.515$. Let $c(r)$ be supported on $r\ll X^{.03}$ with $|c(r)|\ll\tau(r)^C(\log X)^C$ and consider a convolution in $t=rb\ell$ with weights $c(r)\mu(b)$, restricted to $rb\ll X^{D_*}$, and a free variable $\ell$. Fixed interval restrictions on $b$ and on $rb$ are permitted. Either $b$ or $\ell$ may carry a logarithm. A bounded smooth upper- or lower-end transition in $\ell$, such as $\chi(\ell/X^{.485})$ where $\chi$ vanishes on $(0,1]$ and equals one on $[2,\infty)$, is allowed. Write $F$ for any such convolution. For all fixed $C,J>0$,
\[
 \sum_{Q\in\mathcal Q}\tau(Q)^C\max_{(a,Q)=1}
      |\Delta_Q(F;a)|\ll_{C,J,\chi} X(\log X)^{-J}.                               \tag{3}
\]

Use kl1-mobius.md §§2–3 with dyadic exponent $D=\log_X(rb)+o(1)$, now up to $.515+o(1)$. The cutoff in $b$ is treated as a product order test once $b$ is split. In addition to the outer Mellin transform, a product cutoff can be separated by the finite order kernel on integers: if comparing $ij$ to $K$ write $i\le\lfloor K/j\rfloor$ with the right-hand quotient clipped above the full $i$-range. The Fourier series of that inequality on the difference, modulo more than twice the range, has variation $O(\log X)$ by the geometric progression bound. Use the same procedure for both endpoints, or the half-integer sine kernel from kl1-mobius.md. Such tests or logarithms on these variables only modify the arbitrary coefficients; the Mellin twist on a remaining smooth variable has log-power frequency. In the short-short case below, restrictions on the last variable are simply interval endpoints, so no large-frequency derivative is needed. Endpoint smoothing for $t$ and its sharp restoration are unchanged because the multiplicity is still bounded by a fixed divisor power.

As before $D\le.459$ is elementary and the Ramanujan means are negligible. Otherwise take $U=X^{.06}$ in the decomposition of $\mu(b)$. Since $b\gg X^{.459-.03}$ the initial term is absent. The part with two short Möbius variables costs total exponent at most
\[
    .03+2(.06)+1.5(.53992)+(.515-.4999)=.97498
\]
including all choices of $r$ and the split of a possibly long interval into full-modulus lengths. The other part splits $b=b_1b_2$ with weights $\mu_1(b_1)(\mu_1*\mathbf1)(b_2)$, both $b_j>U$. Group $r$ with $b_2$; after order tests the coefficient at $rb_2$ is subpower by divisor counting. Let $v$ be the shorter log scale of the resulting two arguments, so $.059\le v\le D/2+o(1)$.

* When $v\le.135$, use kl1-mobius.md (5) with $f=1$ and $m$ the shorter side. The long side has exponent at most $.515-.059<.4999$. Total powers from (6) there are at most $.99796,.99990$.
* For $v\ge.135$, again take $M=X^v$ and $N\asymp X^{D-v}$; this time use (2). In the notation of energy.md §2, take one common integer upper bound $Z$ for the nonempty ranges in the dyadic modulus block, using $Z\asymp X^{s+D-1+\varepsilon}$ up to absolute constants when any frequency survives. Here $s$ is the log scale of that block. Clearly $Z^3\le M^2$ for small enough $\varepsilon$, since $3(.53992+.515-1)<2(.135)$. The total exponents, omitting $O(\varepsilon)+o(1)$, are
\[
 s+3D/4+v/4\le.990545,\qquad
 (3s+D+2-v)/4\le.99994 .
\]
The latter follows from the $(MZ)^{-1/2}$ saving in (2), including the $H^{-1}$ in the Poisson formula. This proves (3). No specific intermediate divisor of a modulus was used in this proof.

## 3. Removing both large free arguments in the signed residual

Use $z=\sqrt{2X}$, $Y=X^{.235}$, $L=X^{.485}$ and $\chi$ as specified above, writing $\chi_h=\chi(h/L)$. The signed replacement for $\Lambda$ in trial37.md (9) may be taken to be
\[
 \boxed{\displaystyle
 \mathcal R_4(t)=-
   \sum_{\substack{d e u v=t\\d,e\le z,\ de>Y}}
   \mu(d)\mu(e)\log u\,(1-\chi_u)(1-\chi_v).}                                    \tag{4}
\]
In particular all four factors are now at most $z$ for large $X$, and $u,v<2X^{.485}$. The argument does not insert a sharp new cutoff into any smooth estimate.

Start from energy.md (3). On $de>Y$, $\chi_u\chi_v=0$ because $YL^2>2X$. Consider each of the two single cutoffs, ignoring the overall minus sign. For the $\chi_u$ term momentarily remove $d,e\le z$ and fix $u$; the complementary product $m=t/u\le 2X^{.515}$. Its full coefficient without the $de>Y$ restriction is $(\mu*\mu*\mathbf1)(m)=\mu(m)$ and is paid by (3) with $r=1$. Subtracting $de\le Y$ is paid by kl2-hb.md with the extra smooth factor in $u$ (all scaled derivatives stay bounded). Restore $d,e\le z$ by subtracting the disjoint events $d>z$ and $e>z$, in each of which $de>Y$ is automatic. For $d>z$ the sum over $ev=t/(du)$ is $\mu*\mathbf1=\epsilon$, leaving just the coefficient $\mu(d)$ with $d=m>z$, paid again by (3). The case $e>z$ is identical.

For the $\chi_v$ term set $m=t/v\le2X^{.515}$. The full coefficient is $(\mu*\mu*\log)(m)=(\mu*\Lambda)(m)=-\mu(m)\log m$, by logarithmic differentiation of the convolution identity. Again use (3) and subtract $de\le Y$ by kl2-hb.md. Now the $d>z$ correction sums over $eu=r=t/(dv)$ with weight $(\mu*\log)(r)=\Lambda(r)$. Here $r\le 2X^{.515}/z\ll X^{.015}$, so (3) handles $c(r)=\Lambda(r)$ with $b=d>z$; similarly for $e>z$. These identities explain why the extra small factor was retained in §2.

Consequently the surviving sequence in (4) vanishes whenever the largest prime factor of $t$ exceeds $\sqrt{2X}$. This is a property of the **signed discrepancy replacement**, not a statement about what fraction of the primes possess such a divisor; the coprime mean must be changed to the same sequence. The necessary correlation of the remaining rough signs is open. Run **py -3 -B energy_sharp_check.py** to check the rational powers, denominator inequality and overlap identities on small samples.
