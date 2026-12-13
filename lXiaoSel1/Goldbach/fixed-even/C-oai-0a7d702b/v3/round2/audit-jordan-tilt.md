# Audit 97, item 3. The count tilt through thirteen factors

12 December 2026, erh, independent local mathematical review of [jordan-tilt.md](jordan-tilt.md). All eight fixed inputs in audit 97 agree with the declared hashes. The target SHA-256 is fcdf1149469b29b0d29b5cffa0cfb8567e1203e60b7ecab31270ae6f4b894a8f, and the author's script is 89f2754d73b7a97f73acdbb5546fb184be7517da73467f6489a5cc11d7a778b7.

**Verdict.** The four sufficient conditions pass as classical paper implications using the specified arithmetic inputs. The small margin in the thirteen-factor row survives independent rational upper bounds on each debit. I read a limit along misses as \(N\to\infty\) through the set of such even integers. Parameters \(b,s,K\) are fixed first. No upper estimate on the target deficit for genuine primes follows here. There was no Lean execution, external search or publication.

## 1. Arithmetic inputs and the centered limit

Take \(x=N/2,\ I=(x/2,x],\ L=\log x,\ \Pi=x/(2L)\). Write \(a_n,b_n\) for the normalized log prime and sieve model weights of the target, \(w_n=a_n-b_n\), and \(t(d)=\log_x d\). The normalization by \(S(N)\) is present on **both** terms. Two different bounds matter.

1. For the sum over all of \(I\), [the maximal discrepancy calculation, (C)](audit-jordan-improvement.md) gives
\[
 \sum_{d\le x^{1/2-\delta}}\tau(d)
       \sup_{J\subset I}\left|\sum_{n\in J,\ d\mid n}w_n\right|=o_\delta(\Pi)
 \qquad(\delta>0\text{ fixed}),
\]
where \(J\) denotes an interval. Indeed maximal Bombieri–Vinogradov and the model expansion in [the signed window §2](../scout/ford-window.md) give the sum without \(\tau\) to arbitrary log precision. For \((d,N)=1\) the model must allow all residues at the primes of \(d\) in the reflected sieve. Its total density in the interval coordinate is \((1+O(L/y))/\varphi(d)\) before division by \(S\), since omitted prime divisors \(\ge y\) contribute \(O(L/y)\). For \((d,N)>1\), the true prime cannot divide \(d<x\) and also be \(\ge x\). Surviving model terms require a shared prime \(\ge y\), with reciprocal modulus sum \(O(L^2/y)\). Prime powers can be discarded at total cost \(O(x^{1-\delta}L^2)\). If \(E_d\) denotes the displayed supremum, then \(E_d\ll xL/d\), so \(\sum \tau(d)^2 E_d\ll x L^5\), using \(\tau^2\le\tau_4\). Cauchy recovers the claimed weighted version. No level beyond \(1/2\) enters.
2. On fixed \(k\ge2\) with every prime exponent \(v_i=\log p_i/\log n\ge\eta>0\), use the [simplex comparison §2](jordan-explicit.md) and its [product and linear sieve proof §2](../scout/mu-window.md). The unweighted and model measures divided by \(\Pi\) have limit \(\mu_k\) of density \(1/(k!\prod_i v_i)\) in projection coordinates. The true measure is nonnegative with upper limit on each symmetric polytope at most \(4\mu_k\) there. To check the minimum-exponent substitution, group the first prime against the remaining factors in each multiplicative box. Both lengths lie between \(x^{\eta/2}\) and \(O_k(x^{1-\eta/2})\). The primitive large-sieve cost at conductor \(R\) is \(O_k(x/R+x^{1-\eta/4}+R\sqrt x)\), allowing \(L^B\le R\le x^{1/2-\delta}\). For smaller conductors the first prime uses Siegel–Walfisz. Excluding divisors of the auxiliary conductor costs \(O(L)\) primes per first-prime sum, and the principal-character correction costs \(O_k(XL x^{-\eta/2})\) for ordered tuple count \(X\). Fixed \(k,\eta,\delta\) allow the polylogarithmic number of boxes and conductor losses. The dimension-one upper sieve on \(N-n\) uses \(F(1)=2e^\gamma\) and product \((1+o(1))S(N)e^{-\gamma}/((1/2-\delta)L)\). Hence the coefficient after division by \(S\), multiplication by \(L+O(1)\) and removal of ordering is \(2/(1/2-\delta)\). Send \(N\) to infinity before \(\delta\downarrow0\). For \(k=1\) the model and count give a unit atom at 1 and the actual prime weight is zero along misses. This is exactly where the boundary estimate on the bare transform uses the assumed misses.

On every fixed symmetric cell \(C\) the upper and lower limits of \(\Pi^{-1}\sum_C(a_n-2b_n)\) lie in \([-2\mu_k(C),2\mu_k(C)]\). For a fixed complex step test sum the cell estimates after multiplying by the moduli of the step values. Bounded piecewise continuous tests with null boundaries follow by upper-step approximation of the absolute error under \(a_n+2b_n\), with constant 6. Symmetrize the cells by sorting the exponents or by taking disjoint unions of their permutations. The shift from \(v_i\) to \(t(p_i)\) is \(O(1/L)\) for \(n\in I\). A shrinking strip about each fixed boundary handles it. This proves the needed estimate for the **signed sum after taking the limit**. It gives no finite-\(N\) estimate with constant 2 for \(\sum |a_n-2b_n|\). All tests used here have bounded restrictions on every such truncated simplex.

## 2. Removing small factors and locating the transform support

For \(D_p(R)=\min(2,Rt(p))\) and \(R\ge1\) I checked the uniform bounds (2) against [the absolute majorant (A)](audit-jordan-signal.md) and [the fractional sieve §§3–4](audit-ford-compact.md). At \(U=x^{.01/R}\ge2\), primes in \((U,x^{.01}]\) split into at most four batches of product \(\le x^{.30}\). Four completed batches each exceeding \(x^{.29}\) could not occur. In the largest batch expansion \(16^{\#\text{batch}}\) pays for the product of twos throughout, using squarefree weights \(15^{\omega(d)}\). The sieve for multiples of \(d\) uses one random excluded zero residue, omitted with probability \(Rt(\ell)\) for \(\ell\le U,\ell\nmid d\), and the reflected prime exclusion for \(a,b\). For the integer term one simply drops the reflected exclusion. The random Euler product is then \(O((d/\varphi(d))/\log U)\) since \(\sum_{\ell\le U}Rt(\ell)/\ell=O(1)\). This is also bounded using the weaker squared totient ratio. The \(x^{.42}\) rounding is absorbed before summing over \(d\le x^{.31}\). The remaining Euler product is \(O(R^{15})\) and \(L/\log U=100R\). To count a factor \(p<x^\eta\le U\), take \(pd\) instead and restore \(Rt(p)\) once. The additional harmonic sum is \(O(R\eta)\). If \(x^\eta>U\), use \(R\eta>.01\). When \(U<2\) the trivial \(O(xL^2)\) sum suffices since \(R\gg L\), with \(\eta L>\log2\) in every nonempty restricted sum.

For \(h=\#\{p\mid n:Rt(p)\le1\}\), doubling \(R\) doubles the corresponding factors. At most \(R\) other distinct primes divide \(n\). The cost of \(1+\omega(n)\) is at most \((1+R+h)2^{-h}\le R+2\) against the doubled product. This controls all counts simultaneously when deleting a small exponent at fixed \(s\). At fixed minimum exponent, repeated primes cost \(O_\eta(x^{1-\eta}L)\) by summing over squares \(p^2\mid n,\ p\ge x^\eta\), with a harmless halving of \(\eta\) when using \(\log n\) in the exponent. Hence model weight can be replaced in sums of \(H_{b,s}=(m_b-1)J_s\) by the integer weight 1 with error \(o_s(\Pi)\) even before the count cutoff, taking \(\eta\downarrow0\) last.

On a fixed mark interval \(B=[a,c)\) with \(0<a<c\le b\), \(t(p)\in B\) costs at most \(1/a\) choices and the missing \(D_p(R)\) can be restored for a further \(1/a\). For \(p\mid n/p\) no factor needs restoring. The local bound for complex \(z\) uses \(|1-e^{-zv}|\le e^{\max(0,-\Re z)v}\min(2,|z|v)\) and \(\sum_{p\mid n}t(p)\le1\). Each family has locally uniformly convergent subsequences by normality. At \(z=s\) the real marked coefficient stays \(1-e^{-st(p)}\). Summing over marks reconstructs \(m_bJ_s\), with repeated marked primes negligible for fixed \(a\) and \(t(p)<a\) negligible as \(a\downarrow0\).

Set \(\Delta=1/2-c\) for the marked family, \(1/2\) for the bare one. In the expansion of \(J_z(n/p)\) a cutoff vanishing from \(\Delta-\epsilon/2\) uses modulus \(pd\le x^{1/2-\epsilon/2}\). This is \(pd\), even when \(p\mid d\), because \(d\mid n/p\). At most \(\tau(pd)\) such ordered representations occur and the coefficients have modulus \(\le1\) in the closed right half-plane. The first bound of §1 applies, also for the bare modulus \(d\). For the complementary cutoff supported on \([\Delta-\epsilon,2]\), derivatives through order 20 give Fourier decay
\[
 O_{\epsilon,B}\big((1+|z|)^{20}e^{-(\Delta-\epsilon)\Re z}
                            (1+|\xi|)^{-20}\big).
\]
The Fourier product obtained by summing \(\mu(d)\) is bounded by the product of \(D_\ell(1+|\xi|)\), with loss at most \(a^{-2}\) for the marked case. Thus the residual exponent on \((1+|\xi|)\) is \(-4\). For each subsequential limit, (3) follows with the polynomial constant uniform in \(z\) for fixed \(\epsilon,B\). No assumption of uniform cancellation at the endpoint \(1/2\) is required.

## 3. Centered angular estimate

Divide \(F(z)e^{(\Delta-\epsilon)z}\) by \((1+z)^{21}\) and pull back by \(z=s(1+w)/(1-w)\). The result is bounded analytic in the disk. Apply subharmonicity of the log modulus and reverse Fatou with the constant upper majorant. The boundary point \(w=1\) has zero measure. If \(F(s)=0\) the claim is immediate. For nonzero \(F(s)\) the log inequality also controls the negative part of the boundary mean. The average of \(\log|1+i sT|\) is \(\log(1+s)\) for the positive half-Cauchy \(T\), by factoring out \(1+s\) in the Möbius numerator and using the zero average of \(\log|1-e^{i\theta}|\). This cancels the denominator. Jensen applied to \(M/g\), then \(\epsilon\downarrow0\), gives (4).

Write \(f_z(v)=(1-e^{-zv})/v\). For \(\tau\ne0\), its transform at \(\lambda>0\) for \(z=i\tau\) is the continuous branch \(\log(1+i\tau/\lambda)\) starting at zero. Exponentiating and removing the unit atom gives \(i\tau/\lambda\). Consequently the signed convolution density at any positive argument is \(i\tau\). The absolute convolution density is \(|\tau|A(|\tau|w)\) since \(|f_{i\tau}(v)|=|\tau|\,d(|\tau|v)\). The local bound by the simplex volume series \(\sum_{k\ge1}|\tau|^k w^{k-1}/(k!(k-1)!)\) permits identification at every \(w>0\). For a mark \(v\), the sum over its positions changes \(1/k!\) to \(1/(k-1)!\), the remaining argument is \(w=1-v>0\), and the coefficient on the mark is the real \(f_s(v)\), independent of \(\tau\). The signed transform is applied to \(b_n\), the absolute transform with coefficient 2 to \(a_n-2b_n\). This yields exactly (5) and the bare analogue. The direction would be different if the outer modulus were taken before the centering.

The cosine coefficient formula for \(2|\sin(v/2)|\) is \(2\alpha\sum_{j\ge1}(1-\cos jv)/(4j^2-1)\), \(\alpha=4/\pi\). The positive summands and the integral \(\log(1+j^2/\lambda^2)/2\) for each divided by \(v\) give (6). In particular \(\sum(4j^2-1)^{-1}=1/2\), so the remaining power is \((1+\lambda^{-2})^{\alpha/2}\le1+\lambda^{-\alpha}\). Integrating against the gamma density at \(q=1+\alpha\), with \(\lambda=t/Y\), preserves the subtracted unit atom as \(-1\). This gives \(C Y^\alpha/\Gamma(1+\alpha)+C-1\) in (7). It proves the required integrability for \(g(T)=T(1+T)^q/(1+T^2)\).

With \(T=\tan\theta\), the mean of \(\log(1+T)\) is \(h=\log(2)/2+2G/\pi\) by shifting \(\cos\theta+\sin\theta\) by \(\pi/4\). Also \(\mathbb E\log g=qh-2\log2\). Substituting into (4), including the density \(2/\pi\), gives the factor
\[
 \frac{e^{qh}}{2\pi}
 \left(\frac{s}{\alpha}+\frac{2C}{\Gamma(1+\alpha)}s^\alpha(1-v)^{\alpha-1}
                    +\frac{2(C-1)}{1-v}\right).
\]
For the gamma lower bound, the probability density \((1+1/n)t(1-t/n)^{n-1}\) on \((0,n)\) has log mean \(\log n+1-H_{n+1}\) and is bounded by \(2t e^{-t/2}\) for \(n\ge2\). Thus the limiting mean is \(1-\gamma\). Applying \(e^u\ge1+u\) to \(u=(\alpha-1)\log t\) gives the claimed lower bound. The independent constants below justify \(1.273<\alpha<1.274,\ C<1.85,\ \Gamma(1+\alpha)>1.11,\ e^{qh}/(2\pi)<1.35\). The first multiplier is then \(\le1.35/1.273<1.07\), the second \(\le2(1.35)(1.85)/1.11=4.5\), the last \(\le2(1.35)(.85)<2.3\). Concavity gives \((1-v)^{\alpha-1}\le1-.273v\). The use of \(s^{1.274}\) is valid for \(s\ge1\), including every tested row.

For each finite partition, apply the marked bound with endpoint \(c\), the bare bound with \(\Delta=1/2\), then refine after the upper limit. Since \(f_s(t)e^{st}=(e^{st}-1)/t\) extends continuously to zero, the resulting integral converges as \(a\downarrow0\). This recovers exactly \(\mathcal E(s,b)\) of (9). No constants depending on \(a\) enter the limiting angular majorant.

## 4. Signs and independent rational certificate

The all-count deficit equals \(-\Pi^{-1}\sum w_nH_{b,s}(n)+o(1)\). On a miss the prime layer has limit \(-(1-e^{-s})\). For squarefree semiprimes eventually both factors cannot be below \(x^b\). The single-small-factor region gives zero and the central region contributes \((a_n-1)J_s\), whose limiting **upper** cost by §1 is at most \(3\log((1-b)/b)\). For every \(k\ge3\) the multiplier is nonnegative by \(3b>1\), and at most \((k-1)J_s\). Thus removing high counts only needs their integer upper mass. Nonsquarefree terms vanish by §2. Combining these one-sided estimates gives the direction and all signs in (11).

I reran the author's [rational program](jordan-tilt.py) with assertions enabled. It returned 0 and its floors in millionths were 46412, 249362, 409492, 535319, as recorded. My separate computation below uses a positive series for (9) and rounds **all** cycle count probabilities upward. It uses neither a subtraction of the first \(K\) coefficients nor the author's angular difference of two exponential integrals. For \(R(t)=A-Bt,\ z=sb\), the bracket in (9) is
\[
 A+\sum_{j\ge1}\frac{z^j}{j!}\left(\frac{A}{j}-\frac{Bb}{j+1}\right).
\]
All these terms are positive. Rounding the common coefficient of \(1-.273t\) upward increases every bracket. The first omitted term is bounded by \(A z^{M+1}/((M+1)!(M+1))\), with subsequent geometric ratio \(\le z/(M+2)\) for the majorant.

For (10) the transform identity \((1+s/\lambda)^u=(1-s/(\lambda+s))^{-u}\) and inversion of each positive term at argument 1 give \(e^{-s}\sum_{n\ge1}n w_n P_n(u)\), now writing \(w_n=s^n/n!\) within this paragraph only. Here \(P_0=1,\ P_n=P_{n-1}(u)(u+n-1)/n\), with nonnegative coefficients summing to one. Local convergence on the time side follows from factorials and \(f_s\le s\), so equality holds at positive arguments. The script rounds its coefficients upward on a \(10^{-22}\) grid. The numerator after index \(M\) is at most \(\sum_{n>M}n(n-1)w_n=s\sum_{j\ge M}jw_j\le sM^2 w_M/(M-s)\). A partial exponential sum at \(M\) suffices in the denominator.

The following entries are integer upper bounds per billion, then the integer lower bound obtained by subtracting **these rounded debits** from one billion.

| \(K\) | Prime debit | Semiprimes | Angular error | High counts | Lower | Margin over claimed threshold |
|---:|---:|---:|---:|---:|---:|---:|
| 13 | 1 | 662681495 | 127877157 | 163028658 | 46412689 | 412689 |
| 14 | 1 | 529369313 | 83978436 | 137289458 | 249362792 | 362792 |
| 15 | 1 | 420688024 | 69646470 | 100172879 | 409492626 | 492626 |
| 16 | 1 | 336351895 | 48256904 | 80071536 | 535319664 | 319664 |

The following exact Python was executed separately, exit 0. The independent bound for the tail of the series defining \(C\) uses partial fractions and \(\sum_{j>m}1/(4j^2)\le1/(4m)\). All real logarithms called in the code have argument at least 1.

```python
from fractions import Fraction as F
from math import factorial as fac
def logint(q):
    q=F(q)
    assert q>=1
    k=0
    while q>=2:
        q/=2
        k+=1
    def unit(t):
        v=(t-1)/(t+1)
        u=sum(2*v**i/i for i in range(1,49,2))
        return u,u+2*v**49/(49*(1-v*v))
    return tuple(a+k*b for a,b in zip(unit(q),unit(F(2))))
def arc(n,m):
    return sum(F((-1)**i,n**(2*i+1)*(2*i+1)) for i in range(m))
p=16*arc(5,8)-4*arc(239,9)
P=16*arc(5,9)-4*arc(239,8)
a,b=4/P,4/p
assert F(1273,1000)<a<b<F(1274,1000)
# Tail by partial fractions: sum_{j>m} log(j)/(4j^2-1)
# = log(m+1)/(4m+2) + sum_{j>m} log(1+1/j)/(4j+2)
m=96
Z=sum(logint(j)[1]/(4*j*j-1) for j in range(1,m+1))
Z+=logint(m+1)[1]/(4*m+2)+F(1,4*m)
assert 2*b*Z<logint(F(185,100))[0]
G=sum(F((-1)**j,(2*j+1)**2) for j in range(21))
h=logint(2)[1]/2+2*G/p
assert (1+b)*h<logint(2*p*F(135,100))[0]
ga=sum(F(1,j) for j in range(1,513))-9*logint(2)[0]
assert 1+(a-1)*(1-ga)>F(111,100)
def exptr(y,m):
    r=w=F(1)
    for k in range(1,m+1):
        w*=F(y,k)
        r+=w
    return r
def angle(s,b):
    M=2*s+10
    l=0
    h=s*s*10**5
    goal=s**637*10**2500
    while l+1<h:
        t=(l+h)//2
        if t**500>=goal: h=t
        else: l=t
    assert h**500>=goal
    U=F(9*h,2*10**5)
    A=U+F(107*s,100)+F(23,10)/(1-b)
    B=F(273,1000)*U
    z=s*b
    val=A
    w=F(1)
    for i in range(1,M+1):
        w*=z/i
        val+=w*(A/i-B*b/(i+1))
    val+=A*w*z/(M+1)**2/(1-z/(M+2))
    return val/exptr(F(s,2),M)
def tail(s,K):
    M=3*s+20
    Z=10**22
    p=[Z]+[0]*M
    d=fac(M)
    mass=d
    r=0
    for n in range(1,M+1):
        d*=s
        assert d%n==0
        d//=n
        mass+=d
        for k in range(n,0,-1):
            p[k]=(p[k-1]+(n-1)*p[k]+n-1)//n
        p[0]=0
        r+=n*d*sum((k-1)*p[k] for k in range(K+1,n+1))
    return F(r,Z*mass)+F(M*M*s*d,(M-s)*mass)
def ceil(u): return -((-u*10**9)//1)
for k,t,s,target in [(13,445,102,46),(14,456,138,249),
                     (15,465,180,409),(16,472,240,535)]:
    b=F(t,1000)
    debits=[1/exptr(s,3*s),3*logint((1-b)/b)[1],
            angle(s,b),tail(s,k)]
    vals=list(map(ceil,debits))
    lower=10**9-sum(vals)
    print(k,vals,lower)
    assert lower>target*10**6
```

~~~json
{"verdict":"PASS","critical_errors":[],"gaps":[],"repair_hints":"","covered_scope":"The signed limit, marked support, angular average, high-count series and all four constants in jordan-tilt.md. Both the author's and an independent rational check ran locally.","residual_risk":"Uses the stated classical distribution and sieve inputs as paper results. Only the implication on unbounded misses with fixed parameters is established. The matching upper estimate for actual reflected primes is open. No formal verification."}
~~~
