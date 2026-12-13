# Two slope primes in the moving dispersion estimate

12 December 2026. spectral, batch 45, second assignment. All eight frozen hashes matched. This is a paper deduction using [(M) and its coefficient bounds](mixed-cusp.md), [their review](audit-mixed-cusp.md), and the elementary steps of [moving dispersion](moving-dispersion.md). I take (M) as an input. The conditional bilinear estimates below concern one marked divisor on the second form. The [genuine prime-pair upper bound](scale-pairs.md) remains open.

**Results.** A rational residue gives a fixed-pair estimate when a bilinear factor of the first form has exponent near $.43$. Summing over the two slopes before extending the second square gives a different estimate, including an interval about $1/3$ at slope exponents through $.1663$. Both reach total moduli strictly above $x^{1/2}$. Section 6 exhibits a triple sector missed by both calculations and explains the additional problem in using the pair weight.

## 1. Precise centered estimates

Let $N=2x$ be an even integer. Denote the two distinct slope primes by $a,b\asymp B=x^u$ with $(ab,N)=1$. All dyads have fixed proportional endpoints, normally $(Y,2Y]$. Use
\[
 v=N-ar,\qquad A=N(b-a),\qquad
             bv-A=a(N-br).
\]
For integer $v$, the congruence $bv\equiv A\bmod aD$ is equivalent to $r=(N-v)/a$ integral and $D\mid N-br$. This holds even if $a\mid D$. The denominator $b$ is essential.

Write $n\asymp P=x^p$, $m\asymp M$, $PM\asymp x$, $q\asymp Q=x^{d-t}$, $s\asymp T=x^t$ prime. Use $(qs,bA)=1$ and $a\mid q$. Put
\[
 \mathcal D_{a,b}=\sum_{q,s,n,m}\gamma_q\lambda_s\alpha_n\beta_m
       \left(1_{qs\mid bnm-A}-s^{-1}1_{q\mid bnm-A}\right).       \tag{1}
\]
Thus the first form has been opened as $v=nm$. The second form carries the marked divisor $(q/a)s$. Take independent arrays bounded by one, with $P^-(n)\ge x^{.02}$ on the first support. Fixed divisor powers are also allowed by scaling. No cancellation condition on the first sequence is needed for this **difference**.

For some fixed $\delta>0$ the following hold for sufficiently large $x$.

* **Fixed slopes.** For $.149\le u\le.150$, $.50010\le d\le.50030$, $.080\le t\le.0802$, $.4299\le p\le.4301$, one has $|\mathcal D_{a,b}|\ll(x/a)x^{-\delta}$ separately for every pair. All four arrays may depend on the pair.
* **Grouped slopes.** For a fixed lower bound $u_0>0$ with $u_0\le u\le.1663$, $.500002\le d\le.500010$, $.16670\le t\le.16671$, $|p-1/3|\le10^{-5}$,
\[
                \sum_{a,b}|\mathcal D_{a,b}|\ll xB x^{-\delta}.       \tag{2}
\]
  The same conclusion holds for $u_0\le u\le.150$, $.50005\le d\le.50030$, $.168\le t\le.1682$, $|p-1/3|\le.0005$. The $s$ array is common to the slopes and supported on $(s,N)=1$. Here $s>2B$ eventually, so this includes every required exclusion. The other arrays can vary with both slopes.

The fixed result implies (2) on its box. In particular one may handle a first-form product of three primes near equal size by using one in $\alpha$ and the other two in $\beta$, with constant rescaling. This addresses a bilinear term of a prime decomposition. On fixed bands multiplication by $1/m_r\asymp_u (\log x)/B$ in the pair problem would make a power saving in (2) smaller than every required logarithmic error. Smooth product partitions or the original interval restrictions must still be checked in using (2).

## 2. Common steps before extending the second square

Take no auxiliary congruence prime. Put
\[
 F=4P/Q,\quad H_0=QT^2/M,\quad H=H_0x^{o(1)},\quad
 f_*=p-d+t,\quad h_*=p+d+t-1.
\]
In all three boxes $0<f_*<.011<.02$, $h_*>0$, $1-p-d>0$ and $H=o(T)$ with strict power margins. The smallest $f_*$ in the narrow grouped box exceeds $.000013$. In that box $h_*>.000025$. All estimates below absorb fixed logarithmic factors in subpowers.

Fix $a,b$ temporarily. Delete $b\mid n$ at cost $\ll x^{1+o(1)}/(ab)$, counting the progressions of $m$ and using $M\gg QT$. Insert $1_{(n,s)=1}$ inside (1) at cost $\ll x^{1+o(1)}/(aT)$ by counting $s\mid n$ in its second term. There is no issue at $bnm=A$ even after enlargement since $b\nmid A$. The first Cauchy inequality in $q,m$ costs $O(QM/a)$, extending smoothly and keeping $a\mid q$, $(q,bA)=1$. Its square target is
\[
                    X_1=MP^2/(aQ).
\]
For the $n_1=n_2$ diagonal, the $s$ sum is bounded by $1_{q\mid bnm-A}x^{o(1)}$ by divisor counting. Its cost is $PMx^{o(1)}/a$, of relative size $x^{-f_*+o(1)}$. Otherwise $n_1-n_2=q f$, $0<|f|\le F$. Both $n_i$ are units modulo $q$, so their common primes would divide $f$, impossible. The equal-prime double incidence would imply $s\mid f$. The other centered terms on that diagonal sum to $O(M/(QT))$ per $q,n_1,n_2$, hence $O(X_1/T)$ in total.

Write $i=s_1$, $s=s_2$ for the remaining distinct primes. The simultaneous residue $\mu$ of $m$ is determined modulo $qis$. Poisson as in [the elementary proof §§4–5](moving-dispersion.md) cancels the four zero terms. The single and no-prime nonzero frequencies decay by any power since $M/(QT)$ grows by a power. For the double term take
\[
 X n_2 i\equiv A f\bmod b n_1s,\qquad
                       \mu=(qiX+A)/(b n_1).
\]
The inverse exists by the preceding exclusions. Multiplying the congruence by $q$ gives $n_2(qiX+A)\equiv A n_1\bmod b q n_1s$, so the representative is integral and solves both original congruences. The phase at frequency $h$ is exactly
\[
 \mathrm e_{b n_1s}(A h f\,\overline{n_2 i})
             \,\mathrm e\!\left(\frac{Ah}{b q i s n_1}\right).
\]
Here $\mathrm e(z)=\exp(2\pi i z)$ and $\mathrm e_j(z)=\mathrm e(z/j)$. With $y=h/H_0$ the second exponential has a smooth phase linear in $y$ with coefficient proportional to $A/(bMP)=O(1)$. For the grouped case also separate $a/B,b/B$ in the Fourier inversion, keeping these extra phases outside the $i,h$ sum. Indeed $A/(bMP)=N(1-(a/B)/(b/B))/(MP)$, smooth on the two compact positive intervals. All derivatives have rapid decay in $y$ from the Fourier transform of the smooth $m$ weight. Thus the integral of absolute Fourier coefficients is uniformly bounded, and truncation at $H$ with the subpower choice in [dispersion (7)](moving-dispersion.md) suffices. There is a common inner coefficient $\xi(h,i)$ bounded by one at each Fourier parameter. The negative sign of $A$ is harmless.

After factoring $M/(QT^2)$, use Cauchy over $n_1,n_2,f,s$. At fixed slopes there are $\ll P^2T x^{o(1)}/a$ choices since $a\mid n_1-n_2\ne0$ and $f$ is a divisor. This leaves a square with target
\[
                         Z_*=P^2T^3/a.                              \tag{3}
\]
For the grouped case sum the first squares over the pairs, and take this second Cauchy over all pairs as well. The first Cauchy then costs $\ll BQM$, the target for its square is $BMP^2/Q$, and the count for the second Cauchy is $\ll BP^2T x^{o(1)}$. The target replacing (3) is
\[
                         Z_*=BP^2T^3 .                              \tag{4}
\]
In both cases a power saving relative to $Z_*$ suffices, with two square roots to return to (1). The absolute values in (2) are legitimate by Cauchy over the pair index at the first step.

## 3. Two different extensions by positivity

The common inner sum to be squared is
\[
 \sum_{\substack{i\asymp T\ {\rm prime}\\(i,bAsn_1)=1}}
       \sum_{1\le|h|\le H}\xi(h,i)
        \mathrm e_{b n_1s}(A h f\overline{n_2 i}).                    \tag{5}
\]
All conditions on $q$ are outside, in particular there is no $(i,q)=1$ condition. In the square put $r_0=ii'$, $\Delta=hi'-h'i$. For $\Delta\ne0$ and $i=i'$ simplify to $r_0=i$, $\Delta=h-h'$. Use smooth positive majorants on the enlarged integer ranges.

**Fixed slopes.** Keep $n_1\equiv n_2\bmod a$, $(n_1,a)=1$ and $(n_2,b n_1s)=1$. Drop the original supports and $q$ constraints, and allow all $0<|f|\le F$. Put $c=b n_1s$, $C=BPT$. The determinant zero costs relative $FH/T$. For the other terms Poisson in $n_2$ gives
\[
 \frac{P}{ac}\sum_k \widehat\Psi\!\left(\frac{kP}{ac}\right)
    \mathrm e_a(k\overline{bs})\,S(A f\Delta\overline{a r_0},k;c),
 \qquad (c,a r_0)=1.                                                \tag{6}
\]
Indeed $n_1\bar c\equiv\overline{bs}\bmod a$. Changing the complete residue variable by a factor $a$ leaves an inverse $a$ in the first entry since there is no numerator factor $a$. Use (M) with $r_{\rm sp}=a r_0$, $u_{\rm sp}=bs$, multiplier $|A|$, and length $K_0=B^2T x^{o(1)}$ for $k$. The level is squarefree and coprime to $A$ by construction. The twist depends only on $a,b,s,k$.

**Grouped slopes.** In the nonnegative square put $w=b n_1$ and $g=b-a$. For fixed $w,g$ there are at most $\tau(w)$ choices of $b$ and then $a,n_1$ are determined. Here $i,s>2B$ and $0<|g|\le 2B$. Therefore (5) at a fixed Fourier parameter depends only on $w,g,n_2,f,s$, with $(i,Nsw)=1$. Replace the multiplicity by its uniform subpower bound. Allow all integers $w\asymp BP$, $0<|g|\le 2B$, $0<|f|\le F$, retaining $(n_2,ws)=1$ and dropping the congruence modulo $a$. This incurs a genuine loss on the determinant zero, now of relative size
\[
             \frac{B F T^2 H\cdot BP^2}{BP^2T^3}=\frac{B FH}{T}.      \tag{7}
\]
For $\Delta\ne0$ put $c=ws$. Poisson in $n_2$ gives
\[
 \frac{P}{c}\sum_k \widehat\Psi\!\left(\frac{kP}{c}\right)
                    S(Ng f\Delta\overline{r_0},k;c),\quad (c,r_0)=1.   \tag{8}
\]
Use $r_{\rm sp}=r_0$, $u_{\rm sp}=s$, multiplier $N$, and $K_0=BT x^{o(1)}$. The slope difference now enters the first frequency array. This gain requires that the original $s$ sequence be common. A different choice for each slope pair would survive inside the absolute square and invalidate the multiplicity reduction.

For either Poisson sum the $k=0$ cost relative to $Z_*$ is $\ll x^{o(1)} F H^2/P$. For fixed slopes use $\sum_{n_1\asymp P}(z,b s n_1)\ll bsP\tau(|z|)$ with $z=A f\Delta\ne0$, then multiply by $P/(aC)$. For grouped slopes use $\sum_{w\asymp BP}(z,s w)\ll sBP\tau(|z|)$, $z=Ng f\Delta$, and $P/C$. This estimate saves a fixed power in all boxes. The nonzero frequency tails can be cut at the indicated lengths by the same Schwartz argument as for $h$.

## 4. Spectral budget

Use $J=1$ for fixed slopes and $J=B$ for grouped slopes, $K\asymp |k|$ and $V$ the dyadic size of $|f\Delta|$ or $|gf\Delta|$ respectively. Put $\theta=7/32$, the exponent after squaring (M). In either case
\[
 \begin{array}{c|c|c}
 &V_{\max}&\text{upper bound on }\sum_{r_0,s}\|\alpha_{\rm sp}\|_2^2
                         \text{ up to subpowers}\\ \hline
 i\ne i'& V_0=JFHT &T^3\min(JFH^2,V)\\
 i=i'& V_1=JFH&T^2 H^2\min(JFH,V).
 \end{array}
\]
Indeed there are at most two orders at fixed $r_0$ and the signed factors $f,g$ are recovered up to divisor multiplicity. For distinct primes $\Delta$ determines $h,h'$ by reduction modulo $i,i'$ since $2H<T$. For a repeated prime the difference has $O(H)$ representations. Split signs first. The second array is bounded. All remaining factors, including $C/c$ and the transformed weight, have bounded scaled derivatives on proportional boxes since the transformed weight is Schwartz. In the fixed case the geometric ratio $C^2 r_{\rm sp}/(|A|V_jK_0)$ is comparable to $B/|b-a|$ before truncation losses. In the grouped case $C^2r_{\rm sp}/(NV_jK_0)$ is comparable to one. Hence the Bessel parameter is always at most subpower as required.

Apply (M), sum over $r_0,s$ by Cauchy, multiply by the prefactor $P/(aC)$ or $P/C$ and divide by (3) or (4). For clarity the **squared** relative cost before the three spectral factors is at most the respective norm-free expression below, up to subpowers.
\[
\begin{array}{c|cc}
 & i\ne i' & i=i'\\ \hline
 {\rm fixed}
 &a T^2 K\min(FH^2,V)/P^2
 &a K H^2\min(FH,V)/(P^2T)\\
 {\rm grouped}
 &T^2 K\min(BFH^2,V)/(B^2P^2)
 &K H^2\min(BFH,V)/(B^2P^2T)
\end{array}
\]
Let $\sigma=0$ for fixed slopes and $1$ for grouped slopes. At $K_0,V_j$ these expressions have exponents
\[
 D_0=p+d+6t-2+3(1-\sigma)u,\qquad
 D_1=2p+2d+4t-3+3(1-\sigma)u.
\]
For $j=0,1$ the singleton loss contributes at most
\[
 U_j=(1/2-(3-j)t-\tfrac32(1-\sigma)u)_+ .
\]
For the fixed case this takes the worst $|A|\ll xB$ and we may also allow $(1-\sigma)\theta u$ for the opposite extreme of the exceptional factor. Write $D_{\rm sp}=r_{\rm sp}u_{\rm sp}$. Then $V_jK_0/D_{\rm sp}$ has exponent $2p+t+2\sigma u-1$.

The length and exceptional losses can be maximized **together**. The dependence on $K$ increases up to $K_0$. For distinct primes set $Y=JFH^2$. The remaining part is bounded by a constant times
\[
 \frac{\min(Y,V)}Y\left(1+\frac{VK_0}{D_{\rm sp}}\right)
       (V_0/V)^\theta
 \ \ll\ (V_0/Y)^\theta+\frac{V_0K_0}{D_{\rm sp}}.
\]
The constant term is largest at $V=Y$, while the term linear in $V$ increases through $V_0$. For repeated primes $Y=V_1$ and the same proof applies. Thus it suffices for the squared ratios to have negative exponents
\[
 \begin{split}
 &D_0+U_0+(1-\sigma)\theta u+
        \max\{\theta(1-p-d),\,2p+t+2\sigma u-1\},\\
 &D_1+U_1+(1-\sigma)\theta u+(2p+t+2\sigma u-1)_+.                 \tag{9}
 \end{split}
\]
The determinant-zero exponent is $2p+t-1+\sigma u$.

Here are upper bounds with outward slack. The table uses the top endpoints in every increasing term and bottom endpoints for the decreasing terms separately.

| case | determinant zero | first line of (9) | second line of (9) |
|---|---:|---:|---:|
| fixed | −.0595 | −.053 | −.219 |
| grouped through $.1663$ | −.00030 | −.00038 | −.33 |
| grouped through $.150$ | −.0141 | −.0207 | −.35 |

For example in the narrow grouped range $D_0\le-.1663866$, $U_0=0$, and the maximum term is below $.1659967$. Taking the product of the two worst losses would obscure this saving. This proves the assertions of §1.

## 5. Actual prime center and the remaining two restrictions

The $q$ term in (1) can be evaluated for the **genuine** first prime $v$ by maximal Bombieri–Vinogradov after summing the slopes. For each $q$ its residue is $A\bar b\bmod q$ and is reduced. There are at most $\tau(q)$ possible slopes $a\mid q$, $O(B)$ choices of $b$, and the $s^{-1}$ sum costs $O(1)$. The maximal progression error over reduced classes and subintervals of $[x,3x/2)$ summed with any fixed divisor power over $q\le x^{.43}$ is $O_C(xL^{-C})$ for every $C$, by [the divisor-moment argument](ford-variance.md). Consequently for any common interval per tuple the total error is $O_C(BxL^{-C})$. The model $1/(s\varphi(q))$ can be replaced by $1/\varphi(qs)$ at total cost $O(Bx^{1+o(1)}/T)$ since the two agree for $s\mid q$. This identifies the relevant center. Replacing the product $nm$ in the **first** term by primes still needs a decomposition whose every term is controlled.

Further, $W_j(r)$ in [scale-pairs](scale-pairs.md) entails divisors $h\mid r$. Simply adjoining $h$ to $q$ would impose $h\mid N-br$, which is a different condition. For example a prime $h\nmid bN$ dividing $r$ cannot divide $N-br$. The condition $h\mid r$ is $v\equiv N\bmod ah$ and requires its own CRT treatment. Taking $\beta_m$ in (1) equal to a function of the old row would depend on $r=(N-nm)/a$, hence generally on both arrays. The simultaneous constraints on complete rows are outside (1). The hard version $P^-(r)>x/r$ has the same issue.

## 6. Explicit limits of the two estimates

Even ignoring $W_j$ and assuming enough freedom to assign any exponent $t$ to the extracted prime, take $u\ge.149$, $d\ge.500$ and a first-form factorization with exponents $(.31,.32,.37)$ summing to one. The following concerns the direct grouping of these factors. Since $M/(QT)$ needs a positive margin, only $p=.31,.32,.37$ can work. The first diagonal needs $t>d-p$. Thus in the fixed-slope budget
\[
 D_0>7d-5p-2+3u\ \ge\ .097 .
\]
In the grouped budget, for $p\le.32$ the first exponent of (9) is at least
\[
 D_0+2p+t+2u-1>8d-4p-3+2u\ \ge\ .018 .
\]
At $p=.37$ the determinant-zero exponent exceeds $u+p+d-1\ge.019$. The inequalities persist on an open neighborhood. For the grouped case the latter argument even grants the same cost formula for $t\le u$, where exclusion of common factors would require additional work. This is a failure of these upper estimates for a whole sector. It is not a lower bound for the true error or a statement about all prime identities.

Finally consider using the least prime itself as the first sequence of the original [moving estimate](moving-dispersion.md), with the entire row in the second sequence. For a modulus of exponent $d\ge.5$ and least-prime exponent $p\le.1663$, the condition $F\gg1$ requires $t>d-p$ even without the auxiliary exponent. Already the distinct-prime squared cost before singleton, length and exceptional losses has exponent
\[
                     p+d+6t-2>7d-5p-2\ge .6685.
\]
An auxiliary prime increases the required $t$ and cancels out of this initial cost. Thus the direct small-factor placement in this calculation cannot supply the missing signed estimate. Neither the positive windows above nor these obstructions determine the genuine prime-pair variance.
