# Independent review of the two dispersions at a moving residue

12 December 2026, spectral. Both audit 80 hashes matched. The [reviewed proof](moving-dispersion.md) hashes to 7dfd4ddf3dd4ce40dcf429edc5499e1d05ef18a43b2a5d24c1c9c6bdc4282089. I also read the interface in [mixed-cusp §§1,6–7](mixed-cusp.md), SHA-256 0dbd966458074b6846d7a8f8ce51459a6ec9d68a81fb83f2a9de2831f5090ccc.

**Pass through (13) and for the handoff to (M), including §8.** The spectral validity of (M) is a separate question. This review concerns dyadic independent arrays with the stated uniform character hypothesis on the rough sequence, or the large-prime alternative for $q$. It makes no assumption of a fixed residue. I used Li's CRT calculation, lines 678–703 as a cross-check. The phase deletion at lines 3618–3638 there is unavailable in this application.

## 1. Ranges, centering and exceptional moduli

Write $d=\lambda+t$ and $a=\epsilon_e$. Let $f_*=p-d+t-a$, $h_*=p+d+t-1$ be the exponents of $F,H_0$. The key extrema, ignoring $O(1/L)$, are

| range | $f_*$ | least $h_*$ | least $1-p-d$ | least $d+a-p$ | largest $f_*+h_*-t$ |
|---|---|---:|---:|---:|---:|
| §1 | [.00132,.059999] | .074321 | .018 | .091001 | −.005 |
| §8 | [.00268,.056999] | .074321 | .015 | .099001 | −.005 |

Indeed $p_{\min}=.5-t/2-.00002$ gives $h_{*,\min}=.14868/2-.000019$, and for §8 the expressions simplify to $f_*=.401+t-d$ and $f_*+h_*-t=p+t-.599$. All extrema follow by monotonicity. For §7 one gets $.06735<f_*<.067372$, $h_*<.077812$, $1-p-d>.07119$ and $f_*+h_*-t\le-.00384714$. In every case $H_0\gg1$, $F\ll x^{\rho-\delta}$, $H\ll T x^{-\delta}$ and $e<x^\rho$ for some fixed room. One prime $e$ coprime to $A$ can be fixed on each dyad. No sequence must be uniform in a congruence class modulo this growing $e$.

For $I_j=1_{j\mid mn-A}$ and $U_j=1_{(mn,j)=1}$ the exact residual after removing the two terms in (4) is
\[
 -1_{s\mid n}I_q/s+U_q/(s\varphi(q))-U_{qs}/\varphi(qs).
\]
It vanishes when $s\mid q$. Otherwise the first term costs $O(P(M/q+1)/s^2)$ and the other two together $O(PM/(s^2\varphi(q)))$ for fixed $q,s$. The total is $O(x^{1-t+o(1)})$. Even the row $mn=A$ is allowed in these progression counts. Before this step each pair costs $\ll x\tau(qs)/(qs)$ as $M\gg QT$. Thus removing $e\mid q$ and extending an initial $(q,s)=1$ restriction cost at most $x^{1-a+o(1)}$ and $x^{1-t+o(1)}$ respectively. For truncation at $L^B$, bound the discarded weight by $L^{-B}\tau(q)^{2C_0}$ and use fixed harmonic moments. All later log savings are chosen after $B$.

For the $q$ center, each nonprincipal character modulo $bd'$ has a unique inducing primitive character of conductor $d'>1$. The masks on $n,m$ are coprimality to $b$, even if $(b,d')>1$. The moving class contributes only a unit phase. Use $\varphi(bd')\ge\varphi(b)\varphi(d')$. For $d'\le L^J$, omitting the $n$ mask costs $\ll PLx^{-\rho}$ by summing multiples of primes dividing $b$ above the roughness cutoff. The weak character input now applies, paying at most $L^J$ after the $1/\varphi(d')$ factor and $O(L^2)$ from $b$. For larger conductors the two large sieves at fixed $b$, followed by Cauchy, cost on $d'\asymp D$
\[
 \ll D^{-1}\sqrt{PM(P+D^2)(M+D^2)}
 \ll x/D+\sqrt{x}(\sqrt P+\sqrt M+D).
\]
The second part saves a power because $D\ll Q\ll x^{.39832}$ and $P,M$ both have exponents bounded below. The first saves the desired logs by taking $J$ large. If all prime factors of $q$ exceed a fixed power, this latter argument suffices alone.

## 2. First square and full residue phase

Remove $n\mid A$ **before** extending $m$. Each such $n$ costs $O((M+QT)x^{o(1)})$ by the same progressions. This ensures every subsequent divisor count at $mn-A$ is at a nonzero argument. Cauchy in $(q,m,n\bmod e)$ costs $O(QME)$. Extending the nonnegative square keeps $(q,Ae)=1$. Every surviving term forces $m,n_1,n_2$ units at $q$, $n_1\equiv n_2\bmod qe$, and each $n_i$ a unit at $s_i$. Both $n_i$ are units at $e$ by roughness.

At $n_1=n_2$ the absolute $s$ sum is $\ll I_q(\tau(|mn-A|)+1)$, hence this part costs $PMx^{o(1)}$. Otherwise $n_1-n_2=qef$ with $0<|f|\le F$ and any common prime of the two $n_i$ would divide $f$, impossible. At $s_1=s_2=s$ a double incidence implies $qse\mid n_1-n_2$, also when $s\mid q$. The remaining terms sum over $s$ to $O(M/(QT))$ per $q,n_1,n_2$, giving $O(X_1/T)$.

For $i=s_1\ne s=s_2$, $\gcd(qi,qs)=q$ and the two residues agree there. In units $M\widehat U(0)/(qis)$ the four zero modes are $1,-1,-1,1$. Single-incidence and $q$-only nonzero modes decay by any fixed power since $M/(QT)$ has a fixed margin. Let $X=Aef\overline{n_2 i}\bmod n_1s$. This inverse uses precisely
\[
 (n_1,n_2)=(n_1,i)=(n_2,s)=(i,s)=1.
\]
Multiplication by $q$ gives $n_2(qiX+A)\equiv A n_1\bmod q n_1s$. Hence $\mu=(qiX+A)/n_1$ is integral, satisfies both congruences, and gives the positive phase in (8). In particular neither $(q,i)=1$ nor the crossed restrictions $(n_1,s)=(n_2,i)=1$ are necessary.

The second phase in (8) is exactly $\mathrm e(\kappa y/(zuvb))$ in §5. At $y\asymp1$ it need not be close to one. On the fixed compact positive support in the four other variables, all derivatives of the multiplier are rapidly decreasing in $y$, uniformly since $\kappa=A/(MP)\asymp1$. For example applying $(1-\Delta_{\mathbb R^5})^3$ before inversion gives an integrable Fourier majorant. Keep the sharp $h$ range outside this multiplier. The coefficients of $(h,i)$ after inversion are independent of $(n_1,n_2,q,f,s)$. The cut on $q$ and the phase in $q/Q$ are outer factors, even after solving for $q$.

For either Schwartz transform in the two Poisson steps choose a threshold $Y=x^{o(1)}$ as in (7). For every fixed $\delta>0$ the bound at $Y=x^\delta$ eventually suffices by a fixed high derivative. At spacing $\asymp1/H_0$ the first normalized absolute tail beyond $20H_0Y$ is $O(x^{-30}/Y)$ by summing inverse squares. The second spacing is $\asymp1/(ET)$, so the analogous bound beyond $20ET Y$ costs at most a further $O(c)$ from the complete sum. These constants cover the given supports, and the outer counts in both cases are below $x^4$ eventually. This leaves more than the stated $x^{-10}$ reserve.

## 3. Second square and the spectral input

For each pair $n_1\ne n_2$ congruent modulo $e$, $f$ is a signed divisor of $(n_1-n_2)/e$, determining $q$. Including $s$ gives at most $P^2T x^{o(1)}/E$ choices before Cauchy. Afterwards the square can be enlarged with $f$ ranging freely. The conditions involving $i$ are exactly $(i,Aesn_1)=1$ and its prime dyad. The inverse remains defined throughout (9). Extending the $n_i$ may now restore divisors of $A$, since the divisor count at $mn-A$ is finished. The scale checks are
\[
 \frac{M}{QT^2}\sqrt{\frac{P^2T}{E}X_2}=X_1,\qquad QME X_1=(PM)^2 .
\]
In particular there is no extra $F$ before taking the square root in (10).

Upon expansion $c=n_1s$, $r=ii'$, $\Delta=hi'-h'i$. The remaining unit condition on $n_2$ is exactly $(n_2,c)=1$. The separate $(r,c)=1$ holds, with $(e,c)=1$ retained at this stage. For $\Delta=0$, $H=o(T)$ forces $i=i',h=h'$, costing relative $FH/T$ as in (11). For $\Delta\ne0$ write $v=n_2\bmod c$. The CRT Fourier phase is
\[
 \mathrm e_c(k\bar e v)\mathrm e_e(k\bar c n_1)
  =\mathrm e_c(k\bar e v)\mathrm e_e(k\bar s).
\]
Changing $v=e v'$ in the complete sum cancels $e$ in **both** entries. Thus (12) has the denominator $ec$, the stated sign, and a twist depending only on $s,e,k$. Only now can one enforce $e\nmid c$ by subtracting $se\mid c$ from $s\mid c$, extending the identical simplified summand at excluded moduli. At $k=0$ the Ramanujan bound costs relatively $H^2F/P$, of exponent $2p+d+3t-2-a\le-.156$ in §1 and $\le-.146$ in §8. Averaging the gcd over $s$ as in the mixed-cusp note gives a further $T$ saving.

For repeated $i=i'$ cancel $i$ in $\Delta/r$ on the unit support, using $r=i$ and $\Delta=h-h'$ thereafter. In both cases $r>1$, the levels $rs,rse$ are squarefree and coprime to $A$. For fixed $r,s$, group by $n=|f\Delta|$ after splitting signs. The first array is independent of $c,k$, the second contains $\mathrm e_e(k\bar s)$ with the original signed $k$. Inversion of the complete-sum variable matches the convention of (M), and negating it transfers any minus sign in the first entry to the second. The smooth factor $(C/c)\Psi_1(c/(sP))\widehat\Psi_2(kP/(ec))$ has uniformly bounded scaled derivatives, since each power of $kP/(ec)$ is absorbed by Schwartz decay. Use fixed smooth cutoffs equal to one on the array dyads. For $n\asymp V, |k|\asymp K$, $AVK\ll C^2 r x^{o(1)}$ follows from $V\ll FHT$ or $FH$ respectively and $K\ll ET x^{o(1)}$. This verifies the small Bessel-parameter hypothesis.

For distinct primes each ordered pair is recovered up to two orders from $r$, and $\Delta$ determines $h,h'$ by reduction modulo $i,i'$. For repeated primes a fixed difference costs $O(H)$ choices. Counting signed divisors $f$ gives the respective norm squares summed over $r,s$ of at most $x^{o(1)}T^3\min(V,FH^2)$ and $x^{o(1)}T^2H^2\min(V,FH)$. Using (M) as an input, the squared relative exponents in §8 are bounded by
\[
 p+d+3t-1.5+(2p+t-1)_++7(1-p-d)/32\le-.01171875,
\quad
 2p+2d+2t-2.5+(2p+t-1)_+\le-.186 .
\]
The maxima occur at simultaneous upper endpoints. Thus the proposed terminal estimate fits without additional parameter losses. Applying this to actual prime products still requires the specified independent supports and uniform character bounds.

## 4. Exact residue stress tests

As an arithmetic check I ran the following integer-only calculation. The first output was $[15449,5810,5810,1630,1506,1508]$, including 1630 cases with both distinguished primes dividing $q$. The second was $[68868,22956,43140,27300,9756,13356]$, including negative frequencies, primes repeated in $r$, nonunits of $A$ modulo $c$, and permitted crossed common factors. These tests concern the algebra only.

~~~python
from math import gcd
from itertools import permutations, product
A = 26
pr = (5,7,11)
a = [0]*6
for e in (3,5):
 for i,s in permutations(pr,2):
  if e in (i,s): continue
  for q in (1,2,3,5,7,11,25,35,55,77):
   if gcd(q,A*e)>1:continue
   for j in range(1,230):
    if gcd(j,q*e*i)>1:continue
    for f in (-2,-1,1,2):
     l=j-q*e*f
     if l<1 or gcd(j,l)>1 or gcd(l,q*e*s)>1:continue
     u=A*pow(j,-1,q*i)%(q*i)
     v=A*pow(l,-1,q*s)%(q*s)
     assert (v-u)%q==0
     m=u+q*i*((v-u)//q*pow(i,-1,s)%s)
     X=A*e*f*pow(l*i,-1,j*s)%(j*s)
     assert (m*j-A-q*i*X)%(j*q*i*s)==0
     for k,w in enumerate((True,q%i==0,q%s==0,q%(i*s)==0,j%s==0,l%i==0)):
      a[k]+=w
print("first",a)
a=[0]*6
for e,s,j,b,d in product((3,5),pr,range(1,36),pr,pr):
 c,r=j*s,b*d
 if gcd(c,e*r)>1 or gcd(e,r)>1:continue
 for k in (-2,0,3):
  for vp in range(1,c):
   if gcd(vp,c)>1:continue
   v=e*vp%c
   y=v+c*((j-v)*pow(c,-1,e)%e)
   z=-2*(2*d+b)*A*pow(r,-1,c)
   assert (e*e*z*pow(v,-1,c)+k*y-e*(z*pow(vp,-1,c)+k*vp)-k*c*pow(s,-1,e))%(e*c)==0
   for t,w in enumerate((True,k<0,b==d,gcd(A,c)>1,j%s==0,gcd(y,r)>1)):
    a[t]+=w
print("second",a)
~~~
