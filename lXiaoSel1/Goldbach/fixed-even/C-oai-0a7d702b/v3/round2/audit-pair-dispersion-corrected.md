# Independent review of the corrected two-slope dispersion

Audit 92, assignment 1, dioph. All six audit digests and eleven batch 49 digests matched. Reviewed [pair-dispersion-corrected.md](pair-dispersion-corrected.md), SHA-256 f2539cf7d1a8ace0c776acc7e1ae408a918e0c144a1fb822daed95586bde3c52, and [its integer check](pair-dispersion-crt.py), digest b02c201d52d0ff3ebcb6d2cb93c68e632accea8fe768bfabd95b274fea57bb7f. This review uses the statement of [(M)](mixed-cusp.md) and the truncation convention of [moving-dispersion (7)](moving-dispersion.md). Those sources have digests 0dbd966458074b6846d7a8f8ce51459a6ec9d68a81fb83f2a9de2831f5090ccc and 7dfd4ddf3dd4ce40dcf429edc5499e1d05ef18a43b2a5d24c1c9c6bdc4282089. The shifted phase was also found during the earlier review of the abandoned derivation. I reconstruct it from the two congruences below.

**Verdict.** The corrected centered bilinear estimates pass conditional on (M). This includes the fixed pair, the grouped intervals through $.063$ and $.059$, and a common prime array for each fixed $b$. The old grouped conclusions through $.1663$ and $.150$ have no support from this argument. No upper estimate for the actual prime-pair statistic follows. The arithmetic correction concerns the denominator $b$ in this problem. It does not alter the integral-residue derivation in moving-dispersion.

## 1. Congruences, Cauchy and deletions

Let $a,b$ be the distinct slope primes with $(ab,N)=1$, $A=N(b-a)$ and $q$ a multiple of $a$ with $(qs,bA)=1$. We have $b\nmid A$ and $a\nmid A$. The congruence $aD\mid bv-A$ implies $v\equiv N\bmod a$ and for $r=(N-v)/a$ one has $bv-A=a(N-br)$. Thus $D\mid N-br$, even for $a\mid D$. I keep $b$ on the left in every congruence.

Use $P=x^p$, $PM\asymp x$, $Q=x^{d-t}$, $T=x^t$, $B=x^u$ and the dyads of the paper. Write $F=4P/Q$, $H_0=QT^2/M$, $H=H_0 x^{o(1)}$, where the multiplier is chosen to truncate a fixed Schwartz transform. The bounds below use the displayed dyads. If those are enlarged by arbitrary fixed factors, enlarge the constant in $F$ and the smooth majorants accordingly. The exponent $f_*=p-d+t$ is positive and below $.011$, $h_*=p+d+t-1>0$, and $H/T=x^{p+d-1+o(1)}$ tends to zero by a fixed power. The roughness restriction on $n$ exceeds $F$. All three boxes have $P\gg T$, $Q\gg B$, $P\gg B$ and $M\gg QT$ with power margins.

The condition $(n,s)=1$ can be imposed first. Indeed the double-modulus indicator vanishes at $s\mid n$, so the loss per fixed $q,s$ is bounded by
\[
  s^{-1}(P/s+1)(M/q+1).
\]
A progression exists only for $n$ a unit at $q$. Summation over $s$ and the $O(Q/a)$ values of $q$ gives $O(x/(aT))$ up to subpowers. All $q$ and $s$ unit conditions against $bA$ are separate. No condition $(s,q)=1$ was imposed.

Cauchy over $q,m$ costs $QM/a$ in the square. After smooth positive extension the preceding target is $X_1=MP^2/(aQ)$, since their product equals $(MP/a)^2$. Both copies obey $q\mid bn_i m-A$. They force $n_i,m$ to be units at $q$ and $n_1\equiv n_2\bmod q$. Since $b\nmid A$ we never have $bn_i m=A$, even after the smooth enlargement. The absolute inner sum over $s$ costs $x^{o(1)}$ on this congruence by divisor counting and the reciprocal sum. Accordingly $n_1=n_2$ costs at most
\[
 x^{o(1)}(Q/a)P(M/Q+1)\ll x^{o(1)} PM/a
     \ll X_1 x^{-f_*+o(1)} .
\]

Otherwise $n_1-n_2=q f$ with $0<|f|\le F$. A common prime of the two $n_i$ must divide $f$, which is excluded by the first-array roughness. **Delete $b\mid f$ at this point.** For fixed $q,n_1$ there are $O(P/(bq))$ possible nonzero multiples of $bq$ in the difference interval, with no extra 1 needed. If the interval is too short there is no nonzero multiple. Sum over $n_1,q$ and the $O(M/Q)$ common $m$ values, using the divisor bound for each copy. This gives $O(X_1 x^{o(1)}/b)$ and saves at least $u_0$ in the grouped first square. It is valid also for $b\le F$. This deletion leaves $b\mid n_1$ or $b\mid n_2$ individually possible.

For the other diagonal let $i=s$ denote the common prime in the two copies. The double incidence would imply $qs\mid n_1-n_2$, impossible because $0<|f|<s$. The remaining three terms total $O((M/(Qs)+1)/s+(M/Q+1)/s^2)$ per prime, hence $O(M/(QT))$ per $q,n_1,n_2$. Their total is $O(X_1/T)$. The use of modulus $qs$, including when $s\mid q$, is required in this count.

## 2. First Poisson sum with the rational residue

For distinct primes $i,s$, the gcd of $qi,qs$ is $q$, including when $is\mid q$. The two required $m$ residues agree at $q$. Their common class therefore has period $qis$, and the single-residue terms already enforce the other $q$ congruence. The zero modes have coefficients $1,-1,-1,1$ in units $M\widehat U(0)/(qis)$. Nonzero modes of all but the double incidence decay by any fixed power because $M/(QT)$ is large by a power.

For the double incidence let $c=bn_1s$. Solving the first condition as $bn_1 m=A+qiX$ and imposing the second one forces
\[
                  i n_2 X\equiv Af\pmod{n_1s}.
\]
Promoting this congruence to modulus $c$ would instead imply $n_2(A+qiX)\equiv A n_1\bmod b q n_1s$. When $b\nmid n_1 n_2$, this precludes $b\mid A+qiX$. This is exactly the obstruction in the historical draft.

Choose $l$ with $sl\equiv1\bmod b$, and write $L_0=n_1s l,\ z=n_2-L_0$. Then
\[
 (z,n_1s)=1,\qquad z\equiv-q f\pmod b,\qquad (i,bn_1s)=1.
\]
Here we used $(n_1,n_2)=1$, $(n_2,s)=1$, $(n_1,i)=1$ and the exclusion $b\nmid f$. We can now take $X\equiv Af\overline{zi}\bmod c$. Indeed,
\[
 z(A+qiX)\equiv A n_1(1-sl)\pmod{q c}.
\]
The right side and the modulus are divisible by $bn_1$ and $z$ is a unit at $bn_1$. This proves **full** divisibility, including every extra power of $b$ in $n_1$. Using $z\equiv n_2\bmod n_1s$ in $ziX\equiv Af$ and then multiplying by $q$ gives $n_2(A+qiX)\equiv A n_1\bmod q n_1s$. Consequently $\mu=(A+qiX)/(bn_1)$ is the required representative at both moduli. The class is unchanged when $l$ is altered by a multiple of $b$, or $X$ by a multiple of $c$. For $h\ne0$ we get exactly
\[
 \mathrm e_{qis}(h\mu)=
 \mathrm e_c(Ahf\overline{zi})\,
 \mathrm e\!\left(\frac{Ah}{bqis n_1}\right).                        \tag{A}
\]

The second factor cannot simply be deleted. Take $z_q=q/Q,\ z_n=n_1/P,\ z_i=i/T,\ z_s=s/T,\ y=h/H_0$. After extracting $M/(QT^2)$ the smooth weight includes
\[
 \frac1{z_q z_i z_s}\widehat U\!\left(\frac y{z_q z_i z_s}\right)
 \mathrm e\!\left(\frac{A}{bMP}\frac y{z_q z_i z_s z_n}\right).
\]
The additional cutoffs have fixed smooth compact support away from zero in the positive variables. The coefficient $A/(bMP)=(N/(MP))(1-(a/B)/(b/B))$ has uniformly bounded derivatives in both scaled slope variables. All derivatives in these variables, $z_q,z_n,z_i,z_s,y$ have rapid decay in $y$. Fourier inversion therefore separates the smooth part with bounded integral cost. At fixed Fourier parameters all dependence on $i,h$ apart from the first exponential of (A) and the unit conditions is a bounded array $\xi(h,i)$, common to the $a$'s at fixed $b$ in the grouped argument. The condition $q=(n_1-n_2)/f$ is wholly outside this inner sum. A uniform subpower truncation for $\widehat U$ follows by taking the threshold beyond which $|v^2\widehat U(v)|\le x^{-30}$ as in moving-dispersion (7). This threshold is below $x^\epsilon$ eventually for each $\epsilon>0$ by Schwartz decay. The second smooth transform admits the same choice with its own threshold.

## 3. The grouped extension and the missing twist

Before the second Cauchy step, at fixed slopes there are $\ll P^2T x^{o(1)}/a$ choices of $n_1,n_2,f,s$ because $a\mid n_1-n_2\ne0$ and $f$ is a signed divisor. For the absolute sum in (2) insert phases in $\gamma_q$ and take the first Cauchy over pairs as well. The first-square cost and target become $BQM$ and $BMP^2/Q$, and the count before the next square is $\ll BP^2T x^{o(1)}$. With the factor $M/(QT^2)$ from Poisson, the respective targets for the second squares are
\[
 Z_*^{\rm fixed}=P^2T^3/a,\qquad Z_*^{\rm grouped}=BP^2T^3.
\]
These identities follow by multiplying the square root of the count times $Z_*$ by $M/(QT^2)$. No independent $F$ is charged until the square is enlarged.

On this nonnegative square drop the $q$ constraints and let $f$ range freely over $0<|f|\le F$. This may restore labels divisible by $b$ **after** detaching them from $n_1-n_2$, since the inverse now uses $(z,c)=1$ explicitly. In the fixed case retain $j=a$, $(n_1,j)=1$ and $n_2\equiv n_1\bmod j$. In the grouped case put $j=1$, keep the prime $b$ with $b\nmid N$ and put $g=b-a$. For each $b,g$ there is at most one original $a$. We may extend $g$ to all nonzero integers of size $O(B)$ because $i,s\gg B$ by a power. Thus $(i,bAsn_1)=1$ reduces to $(i,Nsn_1)=1$, and the $s$ restriction is $(s,N)=1$. The common $\lambda_s$ for each fixed $b$ is essential for the first-index norm calculation below. The extension may introduce $b\mid g$. Kloosterman nonunit indices are permitted in (M), and its grouped multiplier is $N$.

Use smooth majorants $\Psi_1,\Psi_2$ for $n_1,n_2$, keeping $(z,c)=1$. This is exactly $(n_2,n_1s)=1$ and $(n_2-n_1,b)=1$. For the two copies of the inner sum set $r_0=ii'$ and $\Delta=hi'-h'i$. If $\Delta=0$, $2H<T$ forces $i=i', h=h'$. There are $O(T^2 H F)$ choices of the prime and frequency labels including $s,f$. The fixed square has $O(P^2/a)$ choices of $n_1,n_2$, the grouped square $O(B^2P^2)$ choices of $b,g,n_1,n_2$. Their ratios to $Z_*$ are $O(FH/T)$ and $O(BFH/T)$ respectively. If $i=i'$ but $\Delta\ne0$, cancel $i$ on the unit support and replace $r_0$ by $i$ and $\Delta$ by $h-h'$.

For $\Delta\ne0$, at each unit $v=z\bmod c$ take the residue of $n_2$ equal to $v+L_0\bmod c$ and $n_1\bmod j$. Here $(c,j)=1$ since $a,b$ are distinct and $a\ne s$ in the fixed case. With the Fourier convention of the paper its positive Poisson character is
\[
 \begin{aligned}
 &\mathrm e_c(k\bar j v)\mathrm e_c(k\bar j L_0)\mathrm e_j(k\bar c n_1)\\
 &\hspace{6mm}=\mathrm e_c(k\bar j v)\mathrm e_b(k\overline{js})
                                  \mathrm e_j(k\overline{bs})
  =\mathrm e_c(k\bar j v)\mathrm e_{jb}(k\bar s).
 \end{aligned}
\]
The middle equality uses $L_0/c=l/b$ and $(n_1,j)=1$. There is no CRT factorization of $c$ into $b$ and $n_1s$ in this calculation. In particular it is valid when $b^2\mid n_1$. Substituting $v=jv'$ in the unit sum now gives
\[
 \frac{P}{jc}\sum_k \widehat\Psi_2\!\left(\frac{kP}{jc}\right)
       \mathrm e_{jb}(k\bar s)
       S(Af\Delta\overline{jr_0},k;c).
\]
The two conventions for $S$ in the reviewed text and (M) agree by inversion. This proves the extra $\mathrm e_b(k\overline{as})$ twist for fixed slopes and $\mathrm e_b(k\bar s)$ in the grouped case. If $bn_1$ were collapsed to a free variable, the latter twist would depend on a chosen divisor of that variable and on $k$ jointly. There is no admissible separation of that type in the stated (M).

At $k=0$ put $m_0=A f\Delta\ne0$. The Ramanujan sum costs at most $(m_0,c)$ since $(c,jr_0)=1$. Summing over $n_1$ costs at most $bs\sum_{n_1\asymp P}(m_0,n_1)\ll bsP\tau(|m_0|)$. Write $C=BPT$. After the prefactor $P/(jC)$ the cost per remaining tuple is $O(Px^{o(1)}/j)$. Multiplying by $T^3FH^2$, and by $B^2$ in the grouped case for $b,g$, gives respectively $FH^2/P$ and $BFH^2/P$ relative to $Z_*$ up to subpowers. This term is separate from the zero determinant.

## 4. Spectral hypotheses and exponents

The nonzero $k$ lengths satisfy $K\le K_0 x^{o(1)}$ with $K_0=jBT$. At fixed $b,s,r_0$, the sum over $c$ is precisely over multiples of $bs$ with $(c,jr_0)=1$. Its smooth factor is $(C/c)\Psi_1(c/(bsP))\widehat\Psi_2(kP/(jc))$. On proportional dyads all scaled derivatives through order 15 are bounded by Schwartz decay. First-index and $k$ restrictions can be put into the arrays with auxiliary smooth cutoffs equal to one on their supports. The twist above depends on no running $c$ or first label. Separate the signs first, replacing both Kloosterman signs together when needed by negating the unit variable.

Use $r_{\rm sp}=jr_0>1,\ u_{\rm sp}=bs$ and $D=r_{\rm sp}u_{\rm sp}$. All factors of this level are distinct primes by the size gaps and the retained prime conditions, also after cancellation of a repeated prime. At fixed slopes $(D,|A|)=1$ uses $(ab,N)=1$, $(ab,b-a)=1$ and the exclusions on $i,i',s$. In the grouped estimate $(D,N)=1$ uses the same exclusions against $N$. There is no condition $(n_1,b)=1$ or $(n_1,s)=1$ in (M). In particular repeated factors of $c$ do not violate squarefreeness of $D$.

For a fixed pair use $J=1$, spectral multiplier $|A|$, first index $|f\Delta|$. For each fixed grouped $b$ use $J=B$, multiplier $N$, first index $|gf\Delta|$. The lengths before truncation losses are $V_0=JFHT$ for distinct primes and $V_1=JFH$ for a repeated prime. With $FH\asymp P^2T^2/x$ before truncation, the ratios $C^2r_{\rm sp}/(A_{\rm sp}V_i K_0)$ are comparable to $B/|b-a|$ and 1. Thus the Bessel argument is at most a subpower. At most two orders of the primes give each $r_0$. Signed divisors recover $f$ and, when present, $g$ up to subpower multiplicity. At distinct primes the reductions of $\Delta$ modulo $i,i'$ determine $h,h'$ because $2H<T$. At a repeated prime the difference has $O(H)$ representations. For the first array on length $V$ this gives
\[
 \sum_{r_0,s}\|\alpha_{\rm sp}\|_2^2
 \ \ll x^{o(1)}
 \begin{cases}
 T^3\min(JFH^2,V),\\
 T^2 H^2\min(JFH,V).
 \end{cases}
\]
For example in the first case the support at fixed $r_0,s$ has at most $JFH^2$ tuples and at most $O(V)$ possible first indices. The bounded second array may depend on $b,r_0,s$.

Sum (M) by Cauchy over $r_0,s$ and take the triangle inequality over $b$ in the grouped case. Write $\sigma=0$ for fixed, 1 for grouped. With the prefactor and $Z_*$ included the squared norm costs before the three spectral factors are
\[
 \frac{jT^2 K}{P^2}\min(JFH^2,V),\qquad
 \frac{jKH^2}{P^2T}\min(JFH,V).
\]
In the grouped case the $B$ from summing the bounds for $b$ cancels the $B$ in $Z_*$. **No $B^{-2}$ remains** in the squared expressions. At $K_0,V_i$ the powers of the two costs are therefore
\[
 D_0=p+d+6t-2+(3-\sigma)u,\qquad
 D_1=2p+2d+4t-3+(3-\sigma)u.
\]
The singleton loss is $U_i=(1/2-(3-i)t-(3-\sigma)u/2)_+$. Both length ratios $V_iK_0/D$ have exponent $E=2p+t+\sigma u-1$. The extreme small slope difference may add $(1-\sigma)\theta u$ to the exceptional loss, where $\theta=7/32$ after squaring. Since $1-\theta>0$, the dependence on $K$ increases up to $K_0$. With $Y=JFH^2$ the remaining expression for distinct primes is bounded by a constant times
\[
 \frac{\min(Y,V)}Y\left(1+\frac{VK_0}D\right)(V_0/V)^\theta
 \ll (V_0/Y)^\theta+V_0K_0/D .
\]
The two terms maximize at $Y$ and $V_0$ separately. At a repeated prime take $Y=V_1$. Thus the final losses add $\max(\theta(1-p-d),E)$ and $E_+$ respectively to $D_i+U_i+(1-\sigma)\theta u$. This is (6) of the corrected paper.

## 5. Independent endpoints and the scope of the result

I evaluated the expressions with rational inputs jointly at the 16 vertices of each $(u,p,d,t)$ box, using zero as a harmless lower endpoint for $u$ in the grouped numerical inequalities. Each expression is affine or convex piecewise affine, so these extrema suffice. The deletion $b\mid f$ still needs the actual fixed $u_0>0$. The paper takes separate worst endpoints in several factors and therefore obtains slightly looser upper bounds. Here $E$ also controls the zero determinant, and $R$ is the exponent of the zero-frequency ratio $x^{\sigma u}FH^2/P$.

| Box | Min $f_*$ | Min $h_*$ | Max $E$ | Max $R$ | Max distinct squared | Max repeated squared |
|---|---:|---:|---:|---:|---:|---:|
| Fixed | $6/625$ | $1/100$ | $-149/2500$ | $-3989/10000$ | $-4477/80000$ | $-17679/80000$ |
| Narrow | $1/75000$ | $19/750000$ | $-31081/300000$ | $-20263/75000$ | $-18877/4800000$ | $-65531/150000$ |
| Wide | $1/1875$ | $53/60000$ | $-1577/15000$ | $-8053/30000$ | $-143/60000$ | $-1309/3000$ |

The maxima of $f_*$ are $51/5000,77/1500000,119/60000$ respectively. In particular $1/75000>.000013$ in the narrow box. The first-square errors lose half their saving on returning to (1) and (2). A nonsquared ratio at the final square loses a factor four in its exponent, and the squared spectral bounds lose a factor eight. For example $\delta=\min(10^{-6},u_0/4)$ is safely within the grouped budgets and $10^{-6}$ works at fixed slopes, after sufficiently small subpower losses.

For the grouped boxes throughout $0<u\le .065$ the distinct-prime singleton exponent vanishes, the length exponent is negative, and the exceptional term $\theta(1-p-d)$ is the larger term. Thus the exact joint upper endpoint of the distinct loss is
\[
 (1-\theta)(p_{\max}+d_{\max})+6t_{\max}-2+\theta+2u .
\]
The other bounds above retain strict margins on this small extension. The same budgets work with any fixed upper endpoint **strictly below** $623677/9600000=.06496635416\ldots$ in the narrow box or $7223/120000=.06019166666\ldots$ in the wide box, subject to the same lower bound and array uniformity. Equality leaves no power saving in this test. In particular this does not justify the old large ranges.

At $u\ge .149,d\ge .5$, grouping a triple of exponents $(.31,.32,.37)$ permits only the singletons in $P$ if $p+d<1$. Under $t>d-p$, the fixed cost $D_0$ exceeds $7d-5p-2+3u\ge .097$. The grouped cost exceeds $7d-5p-2+2u\ge .198$ for the smaller two, and the grouped zero determinant exceeds $p+d+u-1\ge .019$ for the largest. This checks the stated limitation of those budgets. The centered subtraction for a true prime first coordinate would have reduced residue $A\bar b\bmod q$, $q\le x^{.43}$ for these boxes, with only divisor-many choices of $a\mid q$ and $O(B)$ choices of $b$. The maximal progression estimate can pay for this term, and $1/(s\varphi(q))$ equals $1/\varphi(qs)$ if $s\mid q$ with the remaining difference costing $O(1/(s^2\varphi(q)))$. This does not control the first term for every component in a decomposition of primes. The weights imposing divisibility of the actual row variable supply another independent congruence. There is no transfer here to the required ordered pair upper bound.

## 6. Local arithmetic evidence

I inspected and ran the supplied script from the v3 directory on local Windows.

~~~powershell
py -3 -X utf8 -B round2/pair-dispersion-crt.py
~~~

Exit code 0. The two historical numerator remainders were 2 modulo 7 and 933 modulo $7\cdot311$. The corrected representatives were 12846 and 11916. First-phase counts were $(24871,3562,3601,4756,10357,19022,11802)$ in the script's order, with the last entry counting excluded cases. Second-phase counts were $(94656,115968,48192,70208,115392)$. All three rows of the supplied endpoint table were reproduced. Those checks operate on algebraic inputs, some outside the eventual asymptotic ranges.

I also tested the first phase by searching the lifts of a direct solution of the first congruence, and the second by comparing multisets of the complete phases after clearing $jc$. The code below is independent of the supplied CRT routine. It returned first counts $(1973,621,193,676,118,95,268,538,441)$, with 193 accepted cases of $b^2\mid n_1$, 268 of $is\mid q$ and 441 extra rejected cases of $b\mid f$. The second counts were $(342,162,180,108,171,114)$, including 108 tests of $b^2\mid n_1$ and 114 tests after allowing $b\mid f$ in the detached second square. The algebra above supplies the general statements.

~~~python
from math import gcd
N,a,b,i,s=14,5,3,13,11
A=N*(b-a)
cnt=[0]*9
for t in [1,i,s,i*s,i*i,s*s]:
 q=a*t
 for y in range(1,141):
  if gcd(y,q*i)>1:continue
  for f in [-7,-4,-3,-2,-1,1,2,3,4,7]:
   n=y-q*f
   if n<=0 or gcd(n,q*s*y)>1:continue
   c=b*y*s
   z=n-y*s*pow(s,-1,b)
   if f%b==0:
    assert z%b==0
    cnt[-1]+=1
    continue
   r=A*pow(b*y,-1,q*i)%(q*i)
   solutions=[k for k in range(r,q*i*s,q*i) if (b*n*k-A)%(q*s)==0]
   assert len(solutions)==1
   m=solutions[0]
   X=A*f*pow(i*z,-1,c)%c
   assert (b*y*m-A-q*i*X)%(b*y*q*i*s)==0
   for idx,v in enumerate([True,y%b==0,y%(b*b)==0,n%b==0,y%s==0,n%i==0,t==i*s,t in (i*i,s*s)]):cnt[idx]+=v
print(cnt)
assert min(cnt)>0
cnt=[0]*6
for y in (1,2,3,4,5,9,11,27,33,54):
 c=b*y*s
 L=y*s*pow(s,-1,b)
 units=[r for r in range(c) if gcd(r,c)==1]
 for j in (a,1):
  if gcd(j,c)>1:continue
  origins=[n for n in range(y%j,j*c,j) if gcd(n-L,c)==1]
  for v in [13,17]:
   r,D=(i,2) if i==v else (i*v,i+v)
   for f in [-2,1,3]:
    m=A*f*D*pow(r,-1,c)%c
    for k in [-2,0,3]:
     left=sorted((j*m*pow(n-L,-1,c)+k*n)%(j*c) for n in origins)
     right=sorted((j*(m*pow(j*w,-1,c)+k*w)+k*y*s*pow(s,-1,j*b))%(j*c) for w in units)
     assert left==right
     for idx,ok in enumerate([True,j==a,j==1,y%(b*b)==0,v==i,f%b==0]):cnt[idx]+=ok
print(cnt)
~~~

The joint endpoint computation used the following rational code. The lower and upper values printed as fractions control the comparisons.

~~~python
from fractions import Fraction as F
from itertools import product
r=F(1,3)
theta=F(7,32)
boxes=[
 (0,('.149','.150'),('.4299','.4301'),('.50010','.50030'),('.080','.0802')),
 (1,('0','.063'),(r-F('.00001'),r+F('.00001')),('.500002','.500010'),('.16670','.16671')),
 (1,('0','.059'),(r-F('.0005'),r+F('.0005')),('.50005','.50030'),('.168','.1682'))]
for sg,U,P,D,T in boxes:
 arr=[]
 for u,p,d,t in product(*[map(F,b) for b in (U,P,D,T)]):
  f=p-d+t
  h=p+d+t-1
  l=1-p-d
  z=2*p+t+sg*u-1
  k=f+2*h-p+sg*u
  E=2*p+t+sg*u-1
  B=theta*(1-p-d)
  D0=p+d+6*t-2+(3-sg)*u
  D1=2*p+2*d+4*t-3+(3-sg)*u
  U0=max(F(0),F(1,2)-3*t-F(3-sg,2)*u)
  U1=max(F(0),F(1,2)-2*t-F(3-sg,2)*u)
  L0=D0+U0+(1-sg)*theta*u+max(E,B)
  L1=D1+U1+(1-sg)*theta*u+max(0,E)
  arr.append([f,h,l,z,k,E,B,D0,D1,U0,U1,L0,L1])
 for name,line in zip(('f','h','l','z','k','E','B','D0','D1','U0','U1','L0','L1'), zip(*arr)):
  print(name,str(min(line)),str(max(line)),float(min(line)),float(max(line)))
 if sg:
  print('u-max',str(u-L0/2),float(u-L0/2))
 print('---')
~~~
