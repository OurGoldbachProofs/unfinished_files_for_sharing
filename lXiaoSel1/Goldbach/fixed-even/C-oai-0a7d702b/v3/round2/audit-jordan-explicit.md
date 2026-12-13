# Audit 95. Explicit 57-layer Jordan implication

12 December 2026. Independent paper review by spectral for audit 95. All six input digests matched. Reviewed [the explicit deduction](jordan-explicit.md), SHA-256 f060ef6dfa5be41fa95c7655ec580c705bd17a8ec064e2995a2b9d221cdcb081, and the rational script, SHA-256 d72cdf6d20016f30b8e1cf7b4c204b6ac255ddb40942109e176cef5ca378fdfc.

**Verdict.** Both implications in (1) pass for the true reflected-prime weights and the stated miss hypothesis. The first works also on the restricted squarefree rows, applying the same restriction to all three terms. The second uses unrestricted rows. Section 5 below separately gives a sharper lower bound by retaining the allocation denominator. This refinement is offered for a separate non-author check. Neither calculation yields the upper bound needed to exclude misses.

## 1. Fixed cutoff, arbitrary finite dimension

Fix $\eta>0$, then fix $k$. For $k\eta>1$ the region is empty. For $k\ge2$ even the lower-dimensional case $k\eta=1$ is covered by the outer-neighborhood upper estimate. With $v_i=\log p_i/\log n\ge\eta$ and $n\in(x/2,x]$, the factors exceed $x^{\eta/2}$ for sufficiently large $x$. Ordered tuples cost a factor of $k!$ on squarefree inputs. Repeats cost at most $O_k(xL^{O(1)}\sum_{m\ge x^{\eta/2}}m^{-2})=o(\Pi)$.

For the model fix the product $h$ of all but one factor. The last prime has scale $X=x/h\ge x^{\eta/2}$ on any contributing interval. Each linear simplex constraint becomes linear in its logarithm. At primes below $y=\exp(L^{1/10})$ there is no root in the reduced class when the prime divides $N$, and precisely one forbidden reduced residue otherwise. The alternating brackets of degree $O_A(\log L)$ use moduli $x^{o(1)}<X^{1/3}$. Maximal prime distribution gives the unrestricted prime count times
\[
 \frac{C_y}{S}\prod_{\ell<y,\,\ell\nmid N}(1-1/(\ell-1))=1+o(1)
\]
as the relative main multiplier, with additive $O_A(XL^{-A})$ error. The reciprocal sum over $h$ is bounded in terms of $\eta,k$. PNT for the last prime and harmonic prime summation in the others give the projection density $1/(k!\prod_i v_i)$. The same density holds **without any model weight**. The fixed polytope is squeezed between neighborhoods before letting their thickness decrease. This also justifies the $O(1/L)$ change to $\log p_i/L$ away from boundaries. For $k=1$ the unrestricted and model masses tend to 1. The true mass vanishes on the stipulated sequences.

I checked the extension of [the fourfold estimate](../scout/mu-window.md) to this cutoff. Enlarge to full boxes of ratio $1+1/L$, at most $O_k(L^{2k})$, with first-prime length $U$ and other-product length $V$, $UV\asymp x$ and both between $x^{\eta/2}$ and $O(x^{1-\eta/2})$. The enlarged total tuple count is at most $(k!\mu_k(\mathcal P)+o(1))\Pi$ by the same fixed-neighborhood squeeze. Only an upper bound on the enlarged count is required. The principal-character replacement costs $\ll_k XLx^{-\eta/2}$ for tuple count $X$, by summing $1/\varphi(d)$ on multiples of each prime factor.

For the other characters write the modulus as conductor times $h'$. Keep both coefficient arrays restricted to integers coprime to $h'$ before applying Cauchy. The primitive large sieve on conductor dyad $R$ yields, before the $1/\varphi(h')$ cost,
\[
 \ll_k R^{-1}\sqrt{UV(U+R^2)(V+R^2)}
 \ll_k x/R+x^{1-\eta/4}+x^{1-\delta}
\]
for $R\le x^{1/2-\delta}$. This uses $\varphi(rh')\ge\varphi(r)\varphi(h')$ even for overlapping factors. For $R\ge L^B$ choose $B$ after $A,k$. Below this range use Siegel–Walfisz on the first prime, losing at most $O(L)$ deleted primes for $h'$, harmless since $U$ is a fixed power. Summing over $h'$ costs $O(L)$. The discrepancy is therefore arbitrarily log-small. The upper linear sieve at level and sifting limit $x^{1/2-\delta}$ uses primes not dividing $N$, hence reduced residues. Its factor $2e^\gamma$ times the product $(1+o(1))S e^{-\gamma}/((1/2-\delta)L)$ gives $2/(1/2-\delta)$ after prime log normalization. This is the input at parameter one checked in [the earlier audit §2](../scout/audit-mu-window.md). Take the $x$ limsup before $\delta\downarrow0$.

Thus the limiting signed integral on any cell is bounded between $-\mu_k$ and $3\mu_k$ in the liminf and limsup sense. Finite cell sums and approximation using the positive $5\mu_k$ bound justify the signed constant 3 against the fixed weights. Incidences are summed symmetrically. This gives no pointwise or total-variation bound by 3. At fixed $\eta$ there are finitely many dimensions. The small-factor bound in [the compact proof §2](ford-compact.md) allows $\eta\downarrow0$ afterward for products dominated by $\min(2,Bt(\ell))$ at the small primes. Above $x^{.01}$ the number of factors is at most 100. The estimates with a selected prime at $t(p)\ge d/2$ may lose $(2/d)^2$, once for the missing majorant and once for multiplicity. Only domination at fixed $d$ uses this loss.

## 2. Incidences, sign and numerical replay

For the ideal marker let $b=(1-\nu)/2$ and let $N_b,N_+$ count pair sums below $b$ and above $1/2$. Off null faces the two-factor value is zero. For three factors the value is $-2$ if all are below half, and otherwise minus the indicator that the two smaller ones sum below $b$. With four factors it is $-N_b$ by complementation. With five it is $6-N_b-2N_+$, nonpositive since either the second and fifth or the third and fourth ordered coordinates sum to at most $b$, forcing at least six pairs below $b$. With six factors it is $-15$. Thus nonnegativity of $a_n$ and absence of actual primes $n$ on the hypothesized sequence bound the ideal signed mass above by minus the full model integral, including the prime.

In [the integer enclosure](../scout/ford-interval.py) the lower accumulation excludes cell $i-a$ and the upper includes it, the correct two directions for $F_k(t)=k t^{-1}\int^{t-\nu} F_{k-1}$. At 1 both include exactly the cells through $H-a-1$. Reflection is $H-1-i$ on open cells. The coefficients of $F_3(1),F_5(1),F_6(1)$ are $-1/3,1/20,-1/48$. The corresponding pair incidence coefficients for a designated variable split include $-6/4!=-1/4$ and $-10/5!=-1/12$, doubled to $-1/6$ for the five-factor upper pairs. The negative coefficients switch the enclosure endpoints. The lower bound $.001060188$ is rounded outward after exact summation.

For the changed cutoff the subset and complement each have between one and three entries, since $4\nu>.50001$. For sizes $i,j$ the factorial factor is $\binom{i+j}i/(i+j)!=1/(i!j!)$. The projected split at total $t$ has Jacobian one. For $.49999\le t\le.50001$,
\[
 F_1(t)+F_2(t)/2+F_3(t)/6
 \le \frac{1+.7}{.49999}
        +\frac{(.50001-3\nu)^2}{12\nu^3}.
\]
The logarithm in $F_2/2$ is bounded by $.7$ by the degree-six lower exponential series. The last term uses the triangle area divided by $6\nu^3$. The square is below 12. Consequently the absolute signed change is bounded by $3\cdot12h$, with no factor two for the one-sided strip or extra factorial. This proves (3) including its sign.

I ran the frozen script locally using the command below from the v3 directory, with exit code 0.

~~~powershell
py -3 -I -X utf8 -B round2/jordan-explicit.py
~~~

The $C$ endpoints in units of $10^{-9}$ were 1060188 and 1211902. The rounded diagnostics for the upper bounds on the strip integrand, Fourier error, damping error and large-count tail were $11.56061423$, $1.022352\cdot10^{-8}$, $4.929936\cdot10^{-33}$ and $1.735317\cdot10^{-5}$. The lower signal before rounding down was $.00068282461585$. The script uses rational comparisons, with floats only for display.

## 3. Fourier and factorial tails

The sum of the twenty uniform widths is $1/s$. With $w=s+i\xi$ and widths $c_i$, direct integration of the step inside the expectation gives
\[
 \widehat F(\xi)=\frac{e^{-w(\Delta-1/s)}}w
          \prod_i\frac{1-e^{-w c_i}}{w c_i}.
\]
Each quotient has modulus at most $\min(1,2/(|w|c_i))$. Keeping the first four powers and $\max(1,|\xi|)^2\le |w|^2$ gives $16^4s^2 e^{1-\Delta s}/\pi$, less than (4). All twenty give decay $O_s((1+|\xi|)^{-21})$, sufficient even for the small-factor bound of degree 17. Thus the upper limit can be passed under the integral with the indicated integrable majorant.

For a symmetric nonnegative product with $D\le K$, inserting $\sum_i v_i=1$ cancels one denominator and extends the remaining simplex to a box. This gives $K H^{k-1}/(k-1)!$ with $H=\int_0^1 D(v)\,dv/v$. For $D=\min(2,|\xi|v)$ below $\nu$, 1 above, $H=\log(1/\nu)$ plus $r=|\xi|\nu$ for $r\le2$, or plus $2+2\log(r/2)$ otherwise. Hence $e^H\le(e/\nu)\max(1,|\xi|)^2$. For real damping at $s_0$ the analogous $H$ is $1+\log s_0$ since $s_0\nu>1$. The retained part uses the unique large/small splitting, bounded coefficients and maximum modulus $x^{.49999+.000009}$. The maximal distribution estimate therefore applies with a fixed power gap. The Fourier remainder costs at most $25\cdot5\cdot2\cdot200\,\mathcal E_{s_0}(\Delta)$. The change to all-prime damping costs at most $25\cdot 6e^{-\nu s_0}\cdot5\cdot200s_0$ because there are at most six large factors. For $\omega(n)>58$ the factorial index starts at 58 and the ratio of consecutive upper terms is at most $17/59$. This verifies the errors and (5). The crude constants for small-factor deletion have disappeared by taking the cutoff limit.

For uncentering, the moduli are $p d'\le x^{.3663}$, including $p\mid d'$, and the row interval and the monotone damping cost bounded partial summation. The divisor multiplicity is absorbed by Cauchy using $\sum_m\tau(m)^2 E_m\ll xL^5$ for the maximal discrepancy $E_m\ll xL/m$ and arbitrary log savings on $\sum_m E_m$. At frequency $\xi$ on the discarded part, choose the distinguished coordinate in $k$ ways and cancel its denominator using $1-e^{-su}\le s v_i+o_s(1)$. The remaining product costs at most $5s H^{k-1}/(k-1)!$ now with $D=\min(2,|\xi|v)$ on the whole interval. Since $e^H\le e\max(1,|\xi|)^2$, the constant 15 suffices. No prime $n$ occurs in these rows. The numerical first-moment error is $<10^{-20}$ since the bound at $s_0$ passes the rational check and $s^3 e^{-s/5}$ decreases thereafter.

## 4. Actual rows and the short end

Fix $d>0$ before taking the scale limit. On squarefree $n=pr$ with $p<z$ write $k=\omega(n_-)=1+\omega(r_-)$. Its share is $1/k$. Then $R(r)=R(n)$ and $J_s(n)=J_s(r)(1-e^{-s t(p)})$. The missing small slopes cost $O_s(d)$ in units of $\Pi$ because their shares sum to at most one. For the retained range $|t(p)-u|\le\log 2/L$, and the fixed-ratio endpoint strips vanish by the simplex estimate after a fixed small-factor deletion followed by its removal. Reinserting $p\mid r$ costs $O_d(xL\sum_{p>x^d/2}p^{-2})=o(\Pi)$.

For the model, on $P^-(r)\ge y$ the same bracket over the slope prime gives $(1+o_d(1))m_r$ uniformly. On the remaining rows write $r=\ell^j r'$ with $\ell<y$ and exact exponent. The additional weight is $\le s t(\ell)$. For $\ell^j\le x^{.1}$ the complementary length is at least $x^{1-\nu-.1}/2$ and the [Jordan mean](jordan-tail.md) applies. For larger powers use the geometric tail. Thus $\sum J_s(r)m_r$ over these rows is $O_{s,d}(\Pi\log y/L)$, still negligible upon multiplying by $O(\log y)$ for the model cap. This justifies substitution also with the restricted row coefficient.

On reversing, each eligible $n$ has at most $k$ copies of $J_s(n)R(n)^2/k^2$. The crude cost is at most $(625s_0+o(1))\Pi$. Therefore the claimed centered gap is $.00067^2/(625s_0)=8.978\cdot10^{-17}$. The exact difference between the restricted ordered-pair centered quantity and the variance on $u>d$ is
\[
             -\sum_r\frac{A_s(r)}{m_r}\sum_p a_{pr}^2.
\]
Since $m_r\gg_d x^d/L$ this is $o_{s,d}(\Pi)$ by $a_{pr}\ll L$ and $V_s=O_s(\Pi)$. On $0<u\le d$ the three original sums have a joint absolute majorant $O(s^2d\Pi)$ by [the distinct-pair tail](jordan-tail.md), unchanged on restricting rows. No estimate of the coincident-pair tail is needed. Send $d\downarrow0$ after the scale limit. The variance on a fixed range is nonnegative and nondecreasing in $s$. This proves the extension to all rows and each fixed $s\ge s_0$. Finally $Q_s/\Pi-M_s$ equals the normalized centered sum plus $2(T_s-V_s)/\Pi+(V_s/\Pi-M_s)$. The two errors together have limiting absolute size at most $2\cdot10^{-20}$ on all rows.

## 5. Separate refinement using the same simplex and the actual multiplicity

This part uses the stronger numerical margin already present before rounding in (5) of the reviewed note. It is independent of the preceding verdict. In the reverse allocation keep $1/k$ and the limit of 58 factors. The dual mass divided by $\Pi$ has upper limit bounded by that of
\[
 \Pi^{-1}\sum_{\substack{n\in I\ {\rm squarefree}\\
                 k=\omega(n_-)\ge1,\ \omega(n)\le58}}
                    J_{s_0}(n)R(n)^2/k.                               \tag{A}
\]
All entries here are nonnegative and carry **no prime or model weight**. To pass to the unweighted simplex, the small-factor deletion in (A) is elementary. For $p<x^\eta$ dividing squarefree $n$ the extra factor is at most $s_0 t(p)$. Sum the Jordan mean for $n/p\le x/p$ and then use $\sum_{p<x^\eta}t(p)/p\ll\eta$. The cost is $O_{s_0}(\eta)$ in the upper limit, and the remaining fixed-cutoff assertion was checked in §1.

Put $j=\omega(n_+)\in\{0,\dots,6\}$ and $y_0=.49999$. In limiting coordinates a large factor has $v_i\ge\nu$. If $a$ large singletons are counted, each counted pair uses two of these $a$, so the positive side is at most $1-a+\binom a2$. The lower bound is $1-j$ in the absence of counted triples and $1-j-\binom j3$ in general. Thus one may bound $R^2$ by the following $M_j$, adding $B_j$ only when there is a counted triple:
\[
 (M_0,\ldots,M_6)=(1,1,1,4,9,36,100),\qquad
 (B_0,\ldots,B_6)=(0,0,0,5,40,160,525).
\]
A counted triple forces at least three coordinates into $[\nu,y_0-2\nu]$. Its harmonic width $W=\log((y_0-2\nu)/\nu)$ is below $.007$.

For $i$ large coordinates with sum at most $T$, their product harmonic measure divided by $i!$ is bounded by
\[
          L_i(T)=\frac{(i\log(T/(i\nu)))^i}{(i!)^2}
                        \qquad(T\ge i\nu).
\]
Take $L_0=1$, $L_{-1}=0$ and zero for empty regions. Indeed in coordinates $w_m=\log(v_m/\nu)\ge0$ the measure before division by $i!$ is Euclidean, and AM–GM gives $\sum_m w_m\le i\log(T/(i\nu))$. For each small component use $\min(1,s_0v)$ with harmonic integral $H=1+\log(s_0\nu)<15.11$ on $(0,\nu)$. Write
\[
      a_*=\sum_{k=1}^{58}\frac{H^{k-1}}{k!},\qquad
      b_*=\sum_{k=1}^{58}\frac{H^k}{k\cdot k!}.
\]
The separate small and large coordinate prefactor in (A) is $1/(k\,k!\,j!)$. Multiply by $\sum_i v_i=1$ and eliminate the chosen coordinate, dropping its damping. If it is small, the $k$ choices cancel the explicit $1/k$ and the remaining large coordinates have sum at most 1. If large, the $j$ choices reduce the large factorial to $(j-1)!$ and the remaining large coordinates have sum at most $1-\nu$. Dropping $k+j\le58$ in favor of $k\le58$ only enlarges the result. Hence the $M_j$ cost sums to at most
\[
     P_0=\sum_{j=0}^6 M_j\left(a_*L_j(1)+b_*L_{j-1}(1-\nu)\right).
\]
In the two respective eliminations at least three or at least two narrow coordinates remain whenever the triple surcharge applies. Enlarge the other $j-3$ large variables to the whole interval $[\nu,1]$ of harmonic width $L_*=\log(1/\nu)$. Choose the narrow subset in all possible ways, charging overlaps. The surcharge is at most
\[
     P_1=\sum_{j=3}^6 B_j\frac{L_*^{j-3}}{(j-3)!}
                      \left(a_*\frac{W^3}{6}+b_*\frac{W^2}{2}\right).
\]
This uses only necessary conditions for a triple. The original simplex counts are symmetric under changes of ordering within each group.

The rational replay below gives $P_0+P_1<3\,100\,000$, in place of $625s_0=5\,000\,000\,000$. It also checks a lower signal $>.000682$ directly from the original enclosure. Therefore the centered bound, including the indicated restricted rows at $s_0$, can be raised to at least
\[
                .000682^2/3\,100\,000=1.5004\cdot10^{-13}.
\]
The uncentered lower bound on all rows for each fixed $s\ge s_0$ is then strictly greater than $1.5\cdot10^{-13}$. These remain lower bounds under the same miss hypothesis.

The following standalone arithmetic was run with Python 3, assertions enabled and exit code 0. It reuses only the lower endpoint $.001060188$ verified in §2. The exponential partial sums are lower bounds at positive arguments. The displayed decimal diagnostics are not used for comparisons.

~~~python
from fractions import Fraction as Q
from math import factorial as f
nu=Q(1663,10_000)
y=Q(49999,100_000)
s=8_000_000
def P(t,m):
    return sum(t**i/f(i) for i in range(m+1))
def logCap(r,n):
    v=Q(n,1000)
    assert P(v,60)>r
    return v
H=1+logCap(s*nu,14110)
W=logCap((y-2*nu)/nu,7)
L=logCap(1/nu,1800)
u=[Q(1)]
v=[Q(0),Q(1)]
for j,c in enumerate((1794,1101,696,408,185,3),1):
    u.append((j*logCap(1/(j*nu),c))**j/f(j)**2)
for j,c in enumerate((1613,919,514,226,3),1):
    v.append((j*logCap((1-nu)/(j*nu),c))**j/f(j)**2)
a=sum(H**(k-1)/f(k) for k in range(1,59))
b=sum(H**k/(k*f(k)) for k in range(1,59))
p0=p1=Q(0)
for j,m in enumerate((1,1,1,4,9,36,100)):
    p0+=m*(u[j]*a+v[j]*b)
    if j>=3:
        p1+=((3,7,14,25)[j-3]**2-m)*L**(j-3)/f(j-3)*(W**3*a/6+W**2*b/2)
assert p0+p1 < 3_100_000
high=sum(125*Q(17)**k/f(k) for k in range(58,96))
high+=125*Q(17)**96/f(96)/(1-Q(17,97))
G=Q(16**4*s**2,3)
fourier=50_000*G/P(Q(71),160)
damping=150_000*s/P(nu*s,9)
first=15*s*G/P(Q(s,5)-1,11)
sig=Q(1060188,10**9)-Q(36,10**5)-high-fourier-damping
assert sig>Q(682,10**6) and first<Q(1,10**20)
c=Q(682,10**6)**2/3_100_000
assert c-2*Q(1,10**20)>Q(15,10**14)
print(float(a),float(b),float(p0),float(p1),float(p0+p1),float(sig),float(c))
~~~

The printed upper approximations to $P_0,P_1$ before outward rounding are about $3047249.744$ and $5408.028$. The lower approximation to the signal is about $.00068287044$ using a longer factorial sum and different exponential truncations.
