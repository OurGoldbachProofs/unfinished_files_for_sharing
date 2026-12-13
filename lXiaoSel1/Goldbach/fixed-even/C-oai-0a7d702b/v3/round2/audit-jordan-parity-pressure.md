# Audit 94, item 1. The constant Chebyshev example

12 December 2026. Independent reviewer lean_check (Astra). The four input digests in audit 94 match. The [reviewed note](jordan-parity-pressure.md) has SHA-256 4f072da8edeca34b5c4caaafa0ffd506aabfc7febda20c0adb7c99d8b07f6e33. This is a local paper and numerical review.

**Verdict.** The three example calculations, their common divisor evidence, the constant limit (13) for both excesses and the scope stated for (14) pass. Independent interval arithmetic below narrows all three numerical brackets. Section 6 adds a lower bound of positive order from a nonzero compact signed signal, even without pointwise equality on the rough part. It gives a different and generally smaller constant. These are artificial nonnegative sequences indexed by $N$. They have no reflected-prime support requirement. The argument supplies neither a minimum numerical constant nor the prime-pair upper bound for actual primes.

## 1. Feasibility and the moving degree cost

Use the notation in §§1–2 of the note. At a cubic critical point $v=(25\pm\sqrt{145})/48$, the identity $48v^2=50v-10$ gives $g(v)=(145v-53)/72$. These two values lie in $[-1,1]$, and the endpoint values are 1 and 0. For the count construction $b_j/4=1/K_j$, so $k_j<K_j$ on lists of total length at most one. In particular the entire integer range used in the Newton coefficients is feasible for the *polynomial bound*, even at $K_j$ where the count cannot actually occur. For $1\le k\le K_j$ the numerator has modulus at most one and the denominator is
\[
      \cosh(2d_j\operatorname{artanh}(K_j^{-1/2}))
           \ge \tfrac12 e^{(9+4j)/8}.
\]
Thus the factors have modulus at most one, including $k=0$, and their squares on positive counts are bounded by $a_j=4e^{-9/4-j}$. On $P^->x^c$, $c=.14950$, the counted bins are empty, the cubic argument is zero and $H=1$ in all cases. Each prime index in $(x/2,x]$ has this property for large $x$ and has Liouville sign $-1$. Hence $0\le a_H\le2b$ and the prime entries vanish. On indices hit by any prime $\le B$ we have $a_H=b$.

The sole Type I input needed for the original perturbation $w^*$ is [the unconditional multiples estimate (C)](../scout/audit-unconditional-rough-parity.md) for intervals inside $(x/2,x]$. It permits each $d\le x^{1-\epsilon}$ at fixed $\epsilon>0$ since $L^{\beta+\delta}=o(L)$ for a fixed $0<\delta<1-\beta$. It is uniform in $d$ without a coprimality condition with $N$. This review reuses that result and checks its transfer.

* Cubic expansion selects at most three new distinct primes. Old primes cost at most $\sum_{p\mid d}t(p)\le1$. New ones cost $O(1)$ per position by $\sum_{p\le x^c}t(p)/p=O(1)$ after grouping repeated positions. The combined divisor exponent is at most $.547+3c=.99550$.
* In a Chebyshev bin freeze $v=k_j(d)$ first. The Newton identity for new count $k$ involves $i\le\min(d_j,K_j-v)$, since $k\le K_j-v$. Its coefficient has magnitude at most $2^i$ by the binomial formula for $\Delta^i h_j(v)$. The constant coefficient is $h_j(v)$ even if $d$ has repeated factors. Each selected set of new primes determines the squarefree product $e$ uniquely, $(d,e)=1$. The zero-count bins cause no multiplicity. In particular no factor exponential in $\omega(d)$ is introduced.
\[
       \sum_j b_jd_j=(9\cdot2+4\cdot2)/64=13/32,\qquad
       .547+13/32=.95325.
\]
  Therefore the original estimate applies to $de$ with a fixed power gap. Summing costs at most $\sum_{e\le x}\tau(e)/e\le(1+L)^2$. This bound includes all selected degrees at once. The saving $A+3$ more than suffices.

Hence (3) holds, including its interval supremum. Fixed divisor-function powers in a subsequent sum over $d$ are absorbed by increasing the chosen logarithmic saving. This argument says nothing about arbitrary residue classes for the transformed weights. At any fixed sufficiently small smoothing parameter with $\zeta>c$, the full smooth marker has divisor level at most $.547$, and the rough discrepancy agrees pointwise. As $|a_H-b|\le b$, the small-prime deletion costs $O_{\Phi,\psi}(\eta)\Pi$ by the positive product bound and repeated factors above $x^\eta$ cost $o_\eta(\Pi)$ by multiple counting. This proves equality in the successive limits of [the compact comparison §6](model-pair-signal.md). It gives no equality at an arbitrary fixed lower cutoff.

## 2. Checking both row statistics

Take $s$ fixed, then $N\to\infty$. All sums below use the $m_r>0$ rows. Write $Y_r=F_r(a_H)/m_r$. The full centered expression before taking limits is
\[
 \frac{Q_s-2T_s+V_s}{\Pi}
 =\frac1\Pi\sum_r A_s(r)m_r(Y_r-1)^2
  -\frac1\Pi\sum_r\frac{A_s(r)}{m_r}\sum_{p\in\mathcal P_r}a_H(pr)^2 .
\]
Ordered distinct pairs require exactly this diagonal. The second term tends to zero for every $0\le a\le 2b$. On $u\le L^{-1/2}$ the mass bound [Jordan tail (2)](jordan-tail.md) pays $O_s(L^{-1/2})$, and the squared multiplier costs at most $O(L^{1/5})$. Elsewhere division by $m_r\gg e^{\sqrt L}/L$ pays for that same multiplier against $V_s/\Pi=O_s(1)$. The behavior of actual reflected-prime weights on the shortest rows is outside this inference.

For $P^-(r)<y$ interchange $p,r$ in the row mass and apply [Jordan tail (9)](jordan-tail.md) with $Y=x/p\ge x^{.8337}$. The normalized cost is $O_s(L^{-9/10}\log L+Lyx^{-.35}\log L)$, still negligible after multiplying by $L^{1/5}$. On $P^-(r)\ge y$, $u>L^{-1/2}$, the [model row estimate](audit-model-pair-signal.md) remains uniform. The logarithm of $X_r$ is at least $\sqrt L$ and the auxiliary modulus has log $O_A(L^{1/10}\log L)=o(\sqrt L)$. Thus $F_r(b)/m_r=1+o(1)$ with the singular series already canceled. In particular $0\le Y_r\le2+o(1)$. This proves that $u\le a$ costs $O_s(a)+o_s(1)$ for both moments.

Now fix $a>0$ and then $0<\xi<\min(.1,a/2)$. The same small-factor estimate with $y$ replaced by $x^\xi$, using the bounded prime harmonic sum on $u>a$, costs $O_{a,s}(\xi)+o_{a,s}(1)$ after the previously exceptional rows have been removed. Multiples of $\ell^2$ for $\ell>x^\xi$ are negligible by $\sum_{\ell>x^\xi}\ell^{-2}\ll x^{-\xi}$. In a remaining row at most $1/\xi$ slopes can coincide with a factor of $r$ and their contributions are negligible even with the pointwise ceiling. Every prime in the list now exceeds $B$. The endpoint strips where the leading prime could change a bin are finite at fixed $a$, and have limiting mass zero by [Jordan tail (5)](jordan-tail.md) on fixed neighborhoods followed by shrinking. The cubic argument has the same threshold issue and a bounded derivative elsewhere. Thus with $k=\omega(r)$ the limiting bias on retained rows is $-(-1)^k H(u,t_1,\ldots,t_k)$. The minus sign comes from the leading prime.

Here $m_r/\Pi=(1+o_a(1))/(ru)$ uniformly. A cofactor with $k$ distinct prime factors has the harmonic label density $\prod_i dt_i/t_i$ divided by $k!$ after ordering. Substituting $u=1-\sum_i t_i$ gives unit absolute Jacobian. Multiplication by $A_s$ yields exactly (5) of the note. At fixed $s$, $f_s\le s$ and the simplex volumes give a summable majorant $s^{k+1}/(k!(k-1)!)$ after integrating over $u$. Thus one can remove the cutoffs in the order $\xi\downarrow0$, $a\downarrow0$. In the notation of the paper this proves
\[
     \lim_N T_s/\Pi=M_s-\mathcal A_s^-(H),\qquad
     C_s=\mathcal A_s^+(H^2),\qquad P_s=C_s-2\mathcal A_s^-(H).
\]
There is no unproved decorrelation of two prime arguments in this step. It uses the artificial row means and the exact diagonal identity.

## 3. Convolution, signs and the Poisson shortcut

The transform of $f_s(t)dt$ at $w>0$ is $\log(1+s/w)$. The positive and alternating convolution exponentials therefore have atoms of mass 1 at zero and respective densities $s$ and $-s e^{-st}$ on $t>0$. Absolute convergence of the Laplace series and continuity of the densities on positive compact intervals follow from the preceding simplex bound, with the interval length included in the volume. For $H=1$ this directly gives $C_s=M_s$ and $\mathcal A_s^-(1)=-s\int_0^\nu f_s(u)e^{-s(1-u)}du$.

The key point for a general multiplier is the support of its subset differences **after fixing $u$**. A label outside a relevant bin has zero difference. Inside bin $j$ the product formula gives the finite difference of $h_j$ with initial count $1_{u\in I_j}$, so at most $d_j$ labels can be selected in the bin. For the cubic the total selected degree is at most three. Thus the selected sums are respectively at most $\Theta=13/32$ and $3c=.4485$. Every sublist used to evaluate a nonzero difference is within total length one, giving the bound $2^m$ at order $m$. This applies to the square with doubled degree as well, provided the residual length is positive.

Selecting $m$ positions leaves the factor $1/m!$ and the convolution exponential for the other positions. At the residual length $1-u-\sum t_i$ the atom is absent. For the first moment we obtain
\[
 |\mathcal A_s^-(H)|\le
 M_s e^{-s(1-\nu-\theta)}\exp(2\int_0^1 f_s(t)\,dt)
 \ll (1+s)^4e^{-s(1-\nu-\theta)}
\]
with $\theta=0,3c,\Theta$ respectively. Replacing the residual density by its positive counterpart first gives absolute summability for these rearrangements. Hence $P_s-C_s=o(1)$ for each of the examples.

For the Chebyshev square, $1-\nu-2\Theta\ge.0212>0$. For the cubic square one needs the truncated interval $u\le.05$, with margin $.95-6c=.053$. On the valid ranges the residual density is exactly $s$. The selected-label sum then equals the expectation under independent Poisson counts of intensity $f_s(t)dt$ on the marked sets. Indeed the expected sum over unordered $m$-subsets is the $m$-fold intensity integral divided by $m!$. This is an identity for these polynomials under a support budget. It would be invalid to assume independence of the actual factor counts without that argument.

For the cubic, putting $U$ equal to the sum of the Poisson labels in $(0,c]$, the $h$-th cumulant is $\int_0^c t^h f_s(t)\,dt=c^h/h+O_h(s^{-h})$. Raw moments through order six converge with error $O(1/s)$ by the elementary moment recurrence. The distinguished label shifts $g(U)^2$ to $g(U+u)^2$ at expectation cost $O(u)$ by the bounded moments. The $u$ and $1/s$ errors cost $O_\nu(s)$ in the integral, as does the omitted upper interval by $|H|\le1$ on actual lists. This proves $C_s=\mathfrak c M_s+O_\nu(s)$ with the exact rational coefficient independently recovered below.

## 4. Count polynomial tails and limiting constant

In each bin the local Poisson expectation of the square is $e^{-z}L_j(z)$ without the distinguished label and $e^{-z}L'_j(z)$ with it. For finitely many active bins this proves the product and derivative rule immediately. For infinitely many bins it is important that the Poisson distribution can see counts larger than $K_j$.

Newton expansion at zero gives $|h_j(k)|\le3^k$ for all $k\ge0$ because $d_j<K_j$ and $|\Delta^i h_j(0)|\le2^i$ throughout the used degrees. With $q=\log4<1.4$, a common tail majorant for the series and its derivative at $0\le z\le q$ is $9(12.6)^k/k!$ at $k\ge K_j$. The first term is bounded by $9\cdot6^{-K_j}$ using $12.6e/256<1/6$, and the successive ratio is below $.05$. This proves the $18\cdot6^{-K_j}$ allowance in (12). At feasible positive counts the squared bound $a_j$ gives $3a_j$ in $L_j-1$ and $4a_j$ in $L'_j$. Both are summable. Since $L_j\ge1$, the logarithmic derivatives and product converge with bounds independent of $s$. In passing from a finite number of active bins to all bins, the distinguished labels below the last active bin have total mass tending to zero at fixed $s$ by $f_s\le s$. On the simplex the finite products are bounded by one. This justifies both sides of the infinite product identity (10).

Finally the integral through $\delta$ is $\log(s\delta)+\gamma+o(1)$, obtained by comparison with $H_n$ as in the paper. For the difference the numerator $(e^{-t}-(1-t/n)^n)$ on $0<t<n$ is nonnegative and bounded by $t$ on $(0,1)$ and by $e^{-t}$ above 1. Thus the prefactor tends to $e^{-\gamma}/\delta$, and each bin intensity tends to $q$ with the restricted one tending to $q_j^\nu$. This proves (13). Positivity follows even for $\nu\le\delta$ from $h_j(1)^2>0$ in each included bin. Both limits are taken with the **same** multiplier. The result is $N\to\infty$ first at each fixed $s$, then $s\to\infty$.

## 5. Independent numerical enclosure

The source's recurrence for the Chebyshev expansion agrees with the differential equation. For its stated indices the absolute step ratio from order 128 onward is bounded by $(60\cdot69^2/255)/(129\cdot257)<.04$. The outward denominator and numerator rules preserve the inequalities. The omitted feasible series terms are bounded by $2(1.4)^{31}/31!$ and the infeasible terms by (12). The omitted $a_j$ sum from $j=16$ equals $4e^{-18.25}/(1-e^{-1})<8\cdot10^{-8}$. These bounds suffice for the allowances used there.

I instead used 200-bit fixed-point intervals, consecutive-polynomial doubling, 25 bins and 37 terms. The script below runs with only the Python standard library. Its $T$ returns a squared interval by $T_{2k}=2T_k^2-1$ and $T_{2k+1}=2T_kT_{k+1}-x$. For the harmonic constant,
\[
  \frac1{2(n+1)}\le H_n-\log n-\gamma\le\frac1{2n}
\]
follows by summing $\int_0^1(1-v)/((m+v)(m+1))\,dv$ over $m\ge n$. Round each harmonic term down with one last-bit allowance, then bracket $e^{-\gamma}$ by alternating Taylor partial sums. For $j\ge J$ the sum of $a_j$ is at most $(4/9)(3/8)^J(8/5)$ by $e^{9/4}>9$, $e>8/3$. An allowance $10^{-60}$ covers the sum of infeasible tails there. Calling this total $b$, the upper product multiplier is at most $(1-3b)^{-1}\le1+8b$ and the omitted derivative sum is at most $4qb\le8b$.

| $\nu$ | Independent lower | Independent upper |
|---|---:|---:|
| .1663 | 291.8888559 | 291.8888561 |
| .14970 | 282.9354215 | 282.9354216 |
| .14956 | 282.8557601 | 282.8557602 |

The cubic coefficient equals $7052168083357364051/45000000000000000000$. These intervals and the fraction were checked by the following independent calculation.

~~~python
from fractions import Fraction as F
from math import factorial, comb
M=2**200
def rnd(lo,hi):
    return lo*M//1,-((-hi*M)//1)
def mul(X,Y):
    V=[x*y for x in X for y in Y]
    return min(V)//M,-((-max(V))//M)
def sq(X):
    a,b=X
    t=min(a*a,b*b) if a*b>0 else 0
    return t//M,-((-max(a*a,b*b))//M)
def T(n,z):
    # Keep consecutive T_k,T_{k+1} in outward fixed-point arithmetic.
    x=rnd(z,z)
    a,b=(M,M),x
    for bit in bin(n)[2:]:
        A,B,C=sq(a),mul(a,b),sq(b)
        even=(2*A[0]-M,2*A[1]-M)
        mid=(2*B[0]-x[1],2*B[1]-x[0])
        high=(2*C[0]-M,2*C[1]-M)
        a,b=(even,mid) if bit=='0' else (mid,high)
    return sq(a)
def logI(v):
    w=(v-1)/(v+1)
    assert 0<=w<=F(1,3)
    l=2*sum(w**(2*i+1)/(2*i+1) for i in range(54))
    return rnd(l,l+3*w**109)
l2=logI(F(2))
q=tuple(2*x for x in l2)
n=2**20
H=sum(M//k for k in range(1,n+1))
ga=F(H-20*l2[1],M)-F(1,2*n)
gb=F(H+n-20*l2[0],M)-F(1,2*n+2)
assert 0<ga<gb<1
def expminus(x,m):
    return sum((-x)**h/factorial(h) for h in range(m+1))
E=rnd(expminus(gb,31),expminus(ga,32))
assert E[0]>F('.56145948356')*M and E[1]<F('.56145948358')*M
P=(M,M)
D=(0,0)
J=25
assert 2*F(7,5)**37/factorial(37)+F(18,6**256)<F(1,10**34)
for j in range(J):
    K=256*4**j
    d=(9+4*j)*2**j
    A=[T(d,F(K+1-2*k,K-1)) for k in range(38)]
    assert A[0][0]>0 and all(a<=b for a,b in A)
    B=[rnd(F(a,A[0][1]),F(b,A[0][0])) for a,b in A]
    def series(shift):
        Z=[]
        for i in range(2):
            s=sum(F(B[k+shift][i])*F(q[i],M)**k/factorial(k)
                  for k in range(37))
            Z.append(s//1 if i==0 else -((-s)//1)+M//10**34+1)
        return tuple(Z)
    l0,l1=series(0),series(1)
    assert l0[0]>0
    P=mul(P,l0)
    R=mul(q,rnd(F(l1[0],l0[1]),F(l1[1],l0[0])))
    D=(D[0]+R[0],D[1]+R[1])
b=F(4,9)*F(3,8)**J*F(8,5)+F(1,10**60)
P=mul(P,rnd(F(1),1+8*b))
D=(D[0],D[1]+int(8*M*b)+1)
print("P,D",[(a/M,b/M) for a,b in [P,D]])
for nu in map(F,['.1663','.14970','.14956']):
    t=logI(8*nu)
    R=tuple(D[i]+3*l2[i]+t[i] for i in range(2))
    z=mul(E,mul(P,R))
    print(nu,(64*z[0]*10**7)//M,-((-64*z[1]*10**7)//M))
c=F(299,2000)
g=[1,-10,25,-16]
mom=[F(1)]
for i in range(1,7):
    mom.append(sum(comb(i-1,j)*mom[j]*c**(i-j)/(i-j) for j in range(i)))
C=sum(a*b*mom[i+j] for i,a in enumerate(g) for j,b in enumerate(g))
assert C==F(7052168083357364051,45000000000000000000)
print("cubic",C)
~~~

## 6. Scope of optimality, with a separate strengthening

Write $C_{s,N}=(Q_s-2T_s+V_s)/\Pi$ and $P_{s,N}=Q_s/\Pi-M_s$ even when no limit exists. Under $0\le a\le2b$ and pointwise agreement with the original on $P^->x^c$, retain only prime $r$ and $c+\epsilon<u<\nu$. Every slope is $>x^c$ for large $x$, and $t(r)=1-u>c$. Thus $Y_r=2+o(1)$ uniformly. The centered square is nonnegative and its diagonal vanishes as proved in §2. Mertens for $r$ gives the density $f_s(u)f_s(1-u)$ in its contribution. Letting $\epsilon\downarrow0$ yields (14) for each fixed $s$. Its limit is $\log(\nu(1-c)/(c(1-\nu)))$ for $\nu>c$. One could also keep every rough cofactor, since the centered mean on those rows is $-(-1)^{\Omega(r)}+o(1)$ with square tending to one. The prime rows alone suffice. Equation (14) by itself does not give a lower bound of this size for $P_{s,N}$ when the first moment is uncontrolled.

The following two observations go beyond the literal conclusion of the reviewed note.

**A positive compact signal already forces positive centered order.** Let $0\le a_n\le2b_n$. Suppose at some fixed $\varepsilon,\eta$ the signed compact statistic of [scale-pairs §3](scale-pairs.md) against $a-b$ has limiting lower bound $c_*>0$ in units of $\Pi$, on the stated squarefree support, with $\eta<\zeta\le\nu$. A nonzero limit of opposite sign can be treated by negating the marker. A strictly positive successive limit as in [the common comparison §6](model-pair-signal.md) gives such fixed cutoffs by taking them in the specified order.

For clarity, the complete-row passage there only needs the model majorant in this setting. Pair each divisor with its multiple by the least prime $p$, replace $t(p)$ by $u$ at cost $O_{\varepsilon,\eta}(1/L)$ per unit mass, and retain $\eta<u<\zeta$, $P^-(r)>X_r$ for squarefree $r$. The total rough $b$ mass is $O_\eta(\Pi)$ by the fractional sieve at $e=1$. The two endpoint prime intervals cost $O_\eta(\Pi/L)$ using the same estimate at $e=p$ and the harmonic prime bound. Each omitted second factor $p'\in[p,2p]$ costs $O_\eta(\Pi/(pp'))$ at $e=pp'\le 2x^{2\zeta}<x^{.34}$, summed at cost $O_\eta(\Pi/L)$. These applications use [the extended sieve (A)](audit-ford-compact.md) with all other primes through $x^{\min(\eta/2,.01)}$ forbidden. All errors apply absolutely to $a-b$ since $|a-b|\le b$. The retained model mean is uniformly $1+o(1)$. The resulting coefficient $A(r)$ therefore satisfies
\[
            \sum_r A(r)(F_r(a)-m_r)\ge(c_*-o(1))\Pi .
\]
Set $K=\lfloor1/\eta\rfloor$ and $d_\eta=(1-e^{-\eta})^{K+1}$. The retained cofactors have at most $K-1$ factors. The two marked branches are disjoint in the large divisor, their coefficients are bounded by 2, and each cutoff difference has modulus at most one. Thus $|A(r)|\le 2^K$ in either version. On these rows $A_s(r)\ge d_\eta$ for $s\ge1$, and
\[
 \frac1\Pi\sum_{\operatorname{supp} A}m_r
 \le\frac{2}{\eta}\sum_{r\le x,\ P^-(r)>x^\eta}\frac1r
 \le (2+o(1))/\eta^2
\]
by the uniform prime number theorem and Mertens' product. Cauchy and the diagonal estimate now give
\[
 \liminf_N C_{s,N}\ \ge\
       \frac{c_*^2\eta^2 d_\eta}{2\,4^K}>0
      \qquad\text{for every fixed }s\ge1 .                           \tag{A}
\]
This bound does not need rough pointwise agreement or Type I. If only successive limits are specified, the fixed cutoffs and hence the constant can depend on the artificial sequence. Uniformity over a family requires common fixed cutoffs and a common signal bound. Formula (A) does not prove the specific numerical lower bound (14) from the linear tests.

**With (3), the uncentered excess has the same large-parameter lower order.** Still assume $0\le a\le2b$, and additionally assume (3) for $a-b$. Then
\[
 \limsup_N\left|\frac{T_s(a)}{\Pi}-M_s\right|
       \ll s^{-22}+s^{48}(1+s)^{20}e^{-.20s}
\]
for sufficiently large fixed $s$. Indeed use $\eta'=s^{-24}$. The part $u\le\eta'$ costs $O(s^2\eta')$ in this limsup by the mass bound and the artificial row estimates of §2, with a numerical multiplier $2+o_s(1)$ on the good rows. On the complement the model can be replaced by one with $o_s(1)$ normalized error. For the signed part expand $J_s(r)$ into $\mu(d)d^{-s/L}$ on divisors and retain a smooth cutoff equal to one through $.20$, zero from $.25$. The modulus $pd\le x^{.4163}$ is well within (3). The interval restriction and monotone weight $1-e^{-su}$ cost a bounded factor by partial summation, and summing $1/(pd)$ costs $O(L^2)$. Thus the cut part is negligible. In the remaining Fourier integral use [the first-moment check §5](audit-jordan-signal.md) with $|a-b|\le b$. Every slope has $t(p)\ge\eta'/2$ eventually, giving at most $2/\eta'$ choices on each $n$ and a factor at most $2/\eta'$ for a possibly missing positive majorant at $p$. The absolute product bound costs $(1+|\xi|)^{16}$, canceled by the integrable decay after 20 integrations by parts. This proves the displayed error, with $N$ tending to infinity before $s$.

Since $P_{s,N}-C_{s,N}=2(T_s/\Pi-M_s)+(V_s/\Pi-M_s)$, both (14) under its hypotheses and (A) under its hypotheses transfer in the large-$s$ limit when (3) is also imposed. In particular, a positive compact signal, the ceiling and (3) suffice for a positive order lower bound for both excesses. The Chebyshev example gives a finite matching upper **order** with those same inputs. Nothing here determines the best finite value, or supplies an analogous artificial ceiling for the genuine reflected primes.
