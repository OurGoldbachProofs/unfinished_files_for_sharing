# Audit 97 · Compact Selberg square and tuple pressure

Independent reader dioph. All hashes in the packet match. My assignment is [jordan-kernel.md](jordan-kernel.md), SHA-256 b62006829257eff00d6f2e13520aa959d13be9c7637abb99823bcd9387ad5c09.

**PASS as a necessary pressure along any unbounded sequence of misses.** I recover (1), (3), (7), the signed arithmetic passage for every fixed integer depth \(K\ge3\), and all the stated numerical inequalities. A separate outward computation gives the slightly larger lower bounds .09957971, .24041965 and .27871290 for \(K=11,12,13\) respectively. Neither computation proves an upper pressure bound for the reflected primes. The argument leaves the original problem open.

I used only local texts and the Python standard library. This is a mathematical review with executable arithmetic. No theorem prover, publication or acceptance action is involved. I checked the inputs and their application below, taking ordinary maximal Bombieri–Vinogradov, Siegel–Walfisz, the multiplicative large sieve, the dimension-one upper linear sieve, the prime number theorem and Mertens' estimates as standard theorems. I did not reprove those theorems or revisit a public source. The separate countermodel uses the earlier unconditional rough Liouville estimate (C) as an input. It is unnecessary for the genuine-prime implication.

## 1. Reconstructing the two transforms

For Fourier variables \(\xi,\tau\), set \(s=-i\xi,r=-i\tau\) and \(D(v)=(1-e^{-sv})(1-e^{-rv})\). With the projection measure of the note the Laplace integral over the sum \(y\) and the \(k-1\) free coordinates has Jacobian one. It gives \(k!^{-1}(\int_0^\infty e^{-\lambda v}D(v)\,dv/v)^k\). In particular the one-label atom has weight \(1/y\). The additional empty configuration contributes a mass \(F(0)G(0)\) at zero, so its transform is independent of \(\lambda\).

For \(B=1+|\xi|+|\tau|\), bound \(|D(v)|\) by \(\min(4,B^2v^2)\). The exponentially weighted integral of its absolute value divided by \(v\) is \(O_\lambda(1+\log B)\). After summing the exponential series this requires only polynomial Fourier decay of sufficiently high degree for each fixed z. To control densities on \(c\le y\le C\), insert \(\sum_i v_i/y\) and use symmetry. The deleted label now has no denominator, the remaining \(k-1\) variables can be enlarged to \((0,C)^{k-1}\), and the sum costs at most
\[
 \frac{4z}{c}\exp\left(z\int_0^C |D(v)|\,dv/v\right).
\]
This is again polynomial in B. Scaling to a fixed simplex gives continuity termwise, with summable majorants locally in y. These bounds justify inversion at a specified \(y=1\).

Pairing exponentials in the integral gives
\[
 \log(\lambda+s)+\log(\lambda+r)-\log\lambda-\log(\lambda+s+r).
\]
All arguments have positive real part. For integer \(z\ge1\) exponentiate and expand \((1+sr/(\lambda(\lambda+s+r)))^z\). Inverting each term \(j\ge1\) gives a convolution of two gamma densities with denominator \(((j-1)!)^2\). The signs from \(s^j\) and \(r^j\) cancel. The constant term accounts exactly for the empty mass. This proves (1), including the factorials. A useful boundary check at \(z=1,y=U,m=1\) gives \(1/U\) entirely from the one-label term.

At \(m\ge z\) the cutoff power has an \(L^2\) weak derivative of order z on compact intervals, including the case \(m=z\). A delta at the cutoff could first enter at order \(m+1\). A left extension at zero avoids a boundary distribution there. Approximation in \(H^z\) and uniformly makes the image Cauchy by the diagonal identity (1). Each fixed component is identified by pointwise convergence of the finite difference, for example by taking an almost-everywhere convergent subsequence from its \(L^2\) limit. Polarization gives the mixed case.

For two powers m,n with \(U\le y\), differentiating j times gives a positive product of falling factorials times \(U^{-2j}(1-t/U)^{m+n-2j}\). Substitute \(t=Uu\), expand \((y-Uu)^{j-1}\), and use
\[
 \int_0^1u^{j+h-1}(1-u)^{m+n-2j}\,du
 =\frac{(j+h-1)!(m+n-2j)!}{(m+n-j+h)!}.
\]
The net prefactor has \(U^{-j}\), followed by the \(h\)-dependent \((-U)^h\). This proves (3) on setting \(n=m\) and verifies its use for mixed terms in the code. For the mixture of degrees 2 and 4 I also evaluated the moment directly as \(\int_0^U[2F'^2+t(1-t)F''^2]\,dt=2510176/841\).

### Unconditioned coefficients (7)

The cube transform has no Laplace variable for the sum. On the two inversion lines \(\Re s=\Re r=1\), the same split gives a bound \(4+4\log(1+|s|+|r|)\) for the absolute one-label integral. Thus for \(|z|<1/8\) the resulting power loss is at most \(1/2\), integrable against \(|s|^{-m-1}|r|^{-n-1}\) for \(m,n\ge2\). At positive real s,
\[
 \int_0^1(1-e^{-sv})\,dv/v=\gamma+\log s+E(s),\qquad
 E(s)=\int_1^\infty e^{-sv}\,dv/v .
\]
The derivatives agree. For the constant compare the left side at integer s with \(H_s\) by replacing \(e^{-t}\) with \((1-t/s)^s\) on \(0<t<s\) after scaling. The difference divided by t is bounded by 1 up to 1 and \(e^{-t}/t\) thereafter and tends to zero. Analytic continuation gives the identity on the right half-plane.

Using the identity at \(s,r,s+r\) produces exactly the three signed E terms of the note. For real \(0<z<1/8\) insert the gamma integral for \((s+r)^{-z}\). The powers of \(s,r\) after extracting \(s^zr^z\) are integrable on their lines, the gamma integral has exponential decay, and the absolute shift series is bounded by \(\exp(z(2E(1)+E(2)))\). Every nonconstant shift reduces at least one inverse argument from \(1-t\) by at least one. The resulting positive-part power vanishes also at zero. Only the constant term survives. Its integral is
\[
 \frac{e^{\gamma z}m!n!}{\Gamma(m+1-z)\Gamma(n+1-z)\Gamma(z)}
 \operatorname{Beta}(z,m+n+1-2z).
\]
This yields (7) near zero. In particular the linear log coefficient is \(H_m(1)+H_n(1)-H_{m+n}(1)\), agreeing with direct integration of the single difference. For \(h\ge2\) the gamma shifts give coefficient \(c_h/h\) with
\[
 c_h=(2^h-3)\zeta(h)+H_m(h)+H_n(h)-(2^h-1)H_{m+n}(h).
\]
There is no \(\zeta(1)\) term. Mixed coefficients need not be nonnegative. The certificate combines them with their positive mixing weights before any use of the supremum. This derivation also works at m=n=3 for the staged paper, whose subsequent arithmetic is separately assigned.

## 2. Arithmetic input on the same even integer

The conventions are \(N=2x,\ I=(x/2,x],\ L=\log x,\ \Pi=x/(2L)\). The real and model masses are the reflected prime log and the small-prime survival weight respectively, both divided by the same Goldbach singular series. I distinguish the marker exponent \(b=.4419\) from the model \(b_n\).

* [ford-window §2, (4)](../scout/ford-window.md) gives the sum of absolute discrepancies on multiples through \(x^{1/2-\epsilon}\) with arbitrary powers of log saved. On reduced moduli the reflected progression has residue N and maximal Bombieri–Vinogradov applies at this fixed N. Removing prime powers costs \(O(x^{1-\epsilon}L^2)\) in total. The truncated model brackets have moduli \(y^{O_A(\log L)}=x^{o(1)}\) for \(y=\exp(L^{1/10})\), with no lost main term from primes dividing the original modulus. In a nonreduced class the prime count vanishes and the model is zero unless the common primes all exceed or meet y. Their modulus harmonic cost is \(O(L^2/y)\). The factor \(1/S(N)\) is bounded.
* [jordan-explicit §2](jordan-explicit.md), [mu-window §2](../scout/mu-window.md) and [ford-window §3](../scout/ford-window.md) apply at each fixed lower exponent \(\eta>0\) and fixed number k. At \(k\ge2\) the model and unit counts have the same simplex density. To see the normalization, hold all but one prime fixed with product h. Its last scale \(X=x/h\) is at least \(x^{\eta/2}\). The model's reduced sieve progressions have moduli \(x^{o(1)}\) and the local factor is
\[
 \frac{C_y}{S(N)}\prod_{\ell<y,\ \ell\nmid N}(1-1/(\ell-1))=1+o(1).
\]
The Mertens measure on the first \(k-1\) primes and the PNT interval length of the last supply \(\Pi\,\prod_i v_i^{-1}\) in projection coordinates, divided by \(k!\) for distinct unordered products. At k=1 this calculation gives model mass \((1+o(1))\Pi\).
* For the upper true-prime mass, enlarge into the product boxes of mu-window, grouping the first prime against the rest. Both lengths are \(\gg x^{\eta/2}\) and \(\ll x^{1-\eta/2}\). For each fixed imprimitive multiplier h and conductor dyad R the large-sieve bound before the \(1/\varphi(h)\) factor is \(O_k(x/R+x^{1-\eta/4}+R\sqrt x)\). For \(L^B\le R\le x^{1/2-\delta}\), B large pays for the boxes, dyads and the \(O(L)\) harmonic cost in h. Small nontrivial conductors use Siegel–Walfisz on the first prime, with only \(O(L)\) primes lost on excluding divisors of h. Principal replacement costs \(O_k(X_{\rm tuples}Lx^{-\eta/2})\). The reduced-residue estimate is uniform in N. Sieve \(N-n\) away from primes not dividing N with density \(1/(\ell-1)\). At level and sieving limit \(x^{1/2-\delta}\) the upper constant \(2e^\gamma\) times the survival product \(S(N)e^{-\gamma}/((1/2-\delta)L)\), then the true normalization \((L+O(1))/S(N)\), gives \(2/(1/2-\delta)\) times the simplex mass. The scale limit precedes \(\delta\downarrow0\). Thus 4 is valid. There is no appeal here to a correlation bound after fixing all but one prime.
* For the applications, symmetric step approximations suffice. The difference between \(\log p/\log n\) and \(\log p/L\) is \(O(1/L)\), and the only sharp boundaries at fixed k are coordinate cuts of limiting measure zero. A bound on total variation of \(a-b\) by three times unit mass has not been used.

A smooth \(F_e\) with value one at zero can be obtained by extending on the left, mollifying and renormalizing. For \(0<e<.00004\) the modulus in a marked square is the lcm of two divisors and at most one prime. It has exponent at most \(.4419+2(.029+e)<.49998\). For a given modulus d the multiplicity is at most \(\tau(d)^2(1+\omega(d))\le\tau(d)^3\), allowing the prime to repeat a divisor factor. For the absolute discrepancy \(E_d\), Cauchy gives
\[
 (\sum_d\tau(d)^3 E_d)^2\le \sum_d E_d\ \sum_d\tau(d)^6 E_d.
\]
Use \(E_d\ll xL/d\) and \(\tau^6\le\tau_{64}\) in the second factor. For example, on a prime power of exponent a, six choices from \(0,\ldots,a\) encode a nested list of a subsets of six positions by thresholding. Its multiplicities among 64 subsets uniquely determine the choices. This proves the divisor inequality. Hence (5) costs \(o_e(\Pi)\).

On misses, \(W_e=-1\) at primes and \(a_n=0\), giving \(+\Pi+o(\Pi)\) in (5). Among distinct semiprimes, two factors below \(x^b\) are impossible since \(2b<1\), one gives zero, and none gives \(W_e=-1\). Their contribution is \(b_n-a_n\) on the balanced region. Its lower bound uses \(1-4=-3\) times
\[
 \tfrac12\int_b^{1-b}\frac{dv}{v(1-v)}=\log((1-b)/b).
\]
Prime squares are negligible. For \(\Omega(n)\ge3\), including repetitions, at least one factor is below \(x^b\) since \(3b>1\). Thus \(W_e\ge0\). Moving this entire side of (5) across gives pressure in \(b_n-a_n\). Omitting any part of it costs at most \(b_n W_e\) there by \(a_n\ge0\). This sign is essential for the unit coefficient in the high-depth debit.

## 3. Cutoffs and removal of the roughness condition

I checked the use of [audit-ford-compact §3, (A)](audit-ford-compact.md). For a fixed multiple d up to \(x^{.34}\), the bound is \(O(x(d/\varphi(d))^2/(d\log V_0))\) after retaining factors \(0\le r_\ell\le1\) through \(2\le V_0\le x^{.01}\) outside d with \(\sum r_\ell/\ell=O(1)\). The random exclusions target zero in the cofactor, with reflected exclusions at another root unless \(\ell\mid N\). Coincident roots cost at most \(N/\varphi(N)\ll S(N)\). At 2 there cannot be two distinct roots. Removing restrictions at divisors of d costs at most \((d/\varphi(d))^2\). The Selberg cutoff \(x^{.07}\) retains a fixed part of the Euler mass by the expected logarithm \(\le .021L\). Rounding \(O(x^{.42}L)\) is admissible uniformly for the indicated d. With no reflected exclusions the same argument gives the unit-measure version from just the zero roots. No \(S(N)\) divisor is then needed.

For smooth fixed e use two Fourier variables and \(B=1+|\xi|+|\tau|\). Each distinct prime contributes at most \(\min(8,4Bt(p))\) after absorbing \(1+\omega(n)\le2^{\omega(n)}\). Through \(V_0=x^{.01/(4B)}\) these factors are at most .01 and have bounded prime harmonic sum. Between \(V_0\) and \(x^{.01}\) partition the factors greedily into products at most \(x^{.30}\). Each nonterminal batch exceeds \(x^{.29}\), so there are at most four. The largest by count has at least one quarter of the labels. The sum of \(4095^{\omega(d)}\) on its subset products dominates the product of all middle factors. The Euler cost is \(O(B^{4095})\), using the Mertens ratio \(4B\) and a convergent higher-order correction. Above \(x^{.01}\) the count is bounded absolutely. Extracting \(p<x^\eta\le V_0\) restores its factor at a cost \(O(B\eta)\), with \(pd\le x^{.31}\). If \(x^\eta>V_0\), pay \(1\le400B\eta\) instead. If \(V_0<2\), use \(L\ll B,\ \eta L>\log 2\) on nonempty support and \(8^{\omega(n)}\le\tau_8(n)\). All costs are polynomial in B after factoring out \(\eta\Pi\). Fourier integration gives \(O_e(\eta\Pi)\). The constant here need not remain bounded as e tends to zero.

After deleting these small factors at fixed e and \(\eta\), there are at most \(1/\eta\) labels and repetitions contribute \(O_{\eta,e}(Lx^{1-\eta})\) by summing multiples of prime squares. At the fixed retained depths, pairing subsets on the least label gives \(|\Delta_v F_e|\ll_k\min v_i\) by the uniform first derivative bound, also valid for F. Hence its square is \(O_k(\prod_i v_i^{2/k})\). Taking \(r_\ell=t(\ell)^{2/k}\) in (A), with one extracted prime \(p<x^\eta\), costs \(O_k(\eta^{2/k}\Pi)\) for \(1+a+b\), uniformly in e. This follows from partial summation of \(\sum_{p\le x^\eta} t(p)^{2/k}/p\). The primality ceiling is used only as a bound on a *fixed*-depth nonnegative test away from tiny labels when passing from \(F_e\) back to F.

Thus one may take the limit in N at fixed e and \(\eta\), then let \(\eta\downarrow0\), then \(e\downarrow0\). At retained depths the limiting discrepancy between b and 1 vanishes, and \(F_e\) tends uniformly to F off the deleted sets. For the high-depth model cost use \(m_b-1\le k-1\) and positivity. Since \(k-1\le2^k\), (1) applied at z=2 to \(F_e-F\) gives convergence in the direct sum controlling \(D_K\). The resulting lower bound (6) holds for every fixed \(K\ge3\). This argument has no rate uniform in growing K. In particular it does not insert a count restriction into (5).

## 4. High-depth debit and arithmetic check

For \(k<30\), \(29U=.841<1\) ensures at least one large label. Large labels above U vanish from any nonempty subset term containing them. Choosing j small positions cancels \(1/k!\) down to \(1/(j!l!)\), \(l=k-j\). At large total length R, insert \(\sum v_i/R\) to cancel one label denominator. This gives the displayed recursion for \(L_l\) including the factor \(1/R\), with \(L_1(R)=1_{R>U}/R\). The remaining large length ranges from \(1-jU\) to 1. The small variables scaled by U carry \(dv/v\) with no remaining U factor. The combined square is nonnegative, so the supremum in (8) can bound the large-label sum before integration against \(B_j\). At \(k\ge30\) all-small configurations are possible in the far tail and are included by (1), since \((k-1)/2^k\) decreases there. More generally \(D_K\le K\,2^{-K-1}M_2\) for \(K\ge3\).

I inspected and executed the unique Python fence of the pinned note in memory with Windows py -3. The program's signed products use both endpoints of each interval. The zeta tails are bounded by decreasing integrals and each floored summand has a unit rounding allowance. In each cell \(i/N\le R\le(i+1)/N\), the cumulative numerator extends through cell \(i-J\), \(J=UN\), while the denominator is at least \(i/N\). Cells left of U contribute zero including the equality endpoint, and the maximization starts one cell early. All bounds point outwards. The semiprime series is \(6\operatorname{artanh}(1-2b)\) with a positive geometric tail. The computation rounds the total lower bound only after subtracting the rational upper bounds.

The original program printed \(M_2=2510176/841\), and ceilings 70036364 and 8062 in units \(10^{-8}\) for the balanced and high debits. The following rows give the middle debit rounded up and the final lower bound rounded down in the same units. Each pair is computed with its own unrounded debit.

| K | Pinned program | Independent 10000 cells | Independent 20000 cells |
|---:|---:|---:|---:|
| 11 | 20059096 / 9896479 | 20059089 / 9896486 | 19997604 / 9957971 |
| 12 | 5930255 / 24025320 | 5930252 / 24025323 | 5913610 / 24041965 |
| 13 | 2089237 / 27866338 | 2089236 / 27866339 | 2084285 / 27871290 |

My independent code below uses polynomial integration for \(M_2\) and multiplies the factors \(\exp(c_h z^h/h)\) one at a time, without the logarithmic derivative recurrence of the pinned code. For \(f(t)=t^{-h}\), convexity gives \(\int_T^\infty f-f(T)/2\le\sum_{j>T}f(j)\le\int_{T+1/2}^\infty f\) by trapezoids and midpoints. This explains the slightly tighter results even on the original grid. Both runs gave the same exact moment and two common rounded debit ceilings as the original. Change only N for the coarser check. Here N in the code denotes grid size.


~~~python
from fractions import Fraction as Q
from math import comb
from itertools import accumulate
M=10**44
N=20000
J=29*N//1000
u=Q(J,N)
b=Q(4419,10000)
w={2:Q(3,5),4:Q(2,5)}
f=[sum(a*comb(m,h)*(-1/u)**h for m,a in w.items()) for h in range(5)]
def diff(f): return [h*f[h] for h in range(1,len(f))]
def integ(f,r):
    return sum(x*y*u**(h+k+r+1)/(h+k+r+1)
               for h,x in enumerate(f) for k,y in enumerate(f))
d=diff(f)
dd=diff(d)
mom=2*integ(d,0)+integ(dd,1)-integ(dd,2)
def up(a,b=1): return -((-a)//b)
def mul(x,y):
    p=[s*t for s in x for t in y]
    return min(p)//M,up(max(p),M)
def div(x,i): return x[0]//i,up(x[1],i)
def zeta(h,T=10000):
    p=sum(M//(j**h) for j in range(1,T+1))
    return (Q(p,M)+Q(1,(h-1)*T**(h-1))-Q(1,2*T**h),
            Q(p+T,M)+Q(2,2*T+1)**(h-1)/(h-1))
Z={h:zeta(h) for h in range(2,29)}
def H(n,h):return sum(Q(1,j**h) for j in range(1,n+1))
def gamma(m,n):
    out=[(M,M)]+[(0,0)]*28
    for h in range(1,29):
        e=H(m,h)+H(n,h)-(2**h-1)*H(m+n,h)
        lo,hi=[(e+(2**h-3)*t)*M/h for t in Z.get(h,(0,0))]
        x=(lo//1,up(hi))
        new=list(out)
        p=(M,M)
        for i in range(1,28//h+1):
            p=div(mul(p,x),i)
            for j in range(i*h,29):
                a,b=mul(p,out[j-i*h])
                new[j]=(new[j][0]+a,new[j][1]+b)
        out=new
    assert out[1][0]<=M*(H(m,1)+H(n,1)-H(m+n,1))<=out[1][1]
    return out
B=[0]*29
for (m,n,c) in [(2,2,9),(2,4,12),(4,4,4)]:
    for j,(_,a) in enumerate(gamma(m,n)): B[j]+=c*a
assert min(B)>=0
Y=[None,[0 if i<J else up(M*N,i) for i in range(N)]]
for l in range(2,30):
    pref=list(accumulate(Y[-1]))
    Y.append([0 if i<J else up(pref[i-J],i) for i in range(N)])
q=1-2*b
semi=6*(sum(q**i/i for i in range(1,60,2))+q**61/(61*(1-q*q)))
hi=mom*29/2**30
print(N,mom,up(semi*10**8),up(hi*10**8))
for K in [11,12,13]:
    mid=0
    for j in range(29):
        start=max(0,N-1-j*J)
        mid+=B[j]*max(sum((k-1)*Y[k-j][i] for k in range(max(K+1,j+1),30))
                        for i in range(start,N))
    mid=Q(mid,25*M*M)
    print(K,up(mid*10**8),(1-hi-semi-mid)*10**8//1)
~~~

## 5. Logical boundary and model

The genuine complementary task is to bound \(\sum(1-a_n)W(n)\) above on exactly the squarefree 3–11 support. A uniform upper bound \(.0989\Pi\) even restricted to putative misses would contradict the liminf proved here. The same holds with any fixed constant strictly below the independent lower bound above. No sign condition on the full pressure for arbitrary N follows.

For the separate artificial sequence take \(1/10<\beta<1,\ B=\exp(L^\beta)\) and \(a^*=b_n(1+(-1)^{\Omega(n)}1_{P^-(n)>B})\) from [jordan-parity-pressure §§2–3](jordan-parity-pressure.md). [The earlier local estimate (C)](../scout/audit-unconditional-rough-parity.md) applies to \(a^*-b_n\) through \(x^{1-\epsilon}\) for fixed \(\epsilon>0\), which more than covers the marked moduli. Its log saving absorbs the divisor multiplicities. This model vanishes on the prime indices for large x, and \(0\le a^*\le2b_n\) supplies every simplex upper bound and the required deletions. Its balanced debit factor can be reduced from 3 to 1. Thus these linear tests alone cannot give the required complementary inequality. In fact let \(r>3\) run through primes and choose an even \(N\equiv1\bmod3\) within bounded distance of \(5r^2/3\). Then \(n=N-r^2\in I\) is a multiple of 3 and \(N-n=r^2\) is composite with no factor below y. Here \(a^*_n=b_n>0\) and \(a_n=0\). This illustrates the missing true support restriction without asserting that the example lies in the truncated tuple sum.

This audit does not assess the later all-small bound for the staged kernel, a separate assignment.
