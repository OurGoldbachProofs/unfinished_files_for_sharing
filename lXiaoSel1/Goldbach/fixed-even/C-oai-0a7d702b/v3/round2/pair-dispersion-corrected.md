# Corrected two-slope dispersion with the denominator residue retained

12 December 2026, spectral. Batch 49, second assignment. All eleven bound inputs matched. The [historical draft](pair-dispersion.md), SHA-256 6d60940c769b04140a4d5e311da24756a3b00cd8c4cb388ecbaaa58cbd129afe, is preserved as a failed derivation from its §2 onward. This replacement uses [mixed-cusp estimate (M)](mixed-cusp.md) as reviewed in [audit 81](audit-mixed-cusp.md). The estimates are conditional on that paper input. The elementary [moving calculation](moving-dispersion.md) applies to an integral residue and supplies the smoothing argument.

**Scope.** The original fixed-slope box survives. For a bilinear length near $x^{1/3}$ I prove two shorter grouped ranges, through slope exponents $.063$ and $.059$ respectively. I withdraw the old grouped ranges through $.1663$ and $.150$. No assertion here establishes the prime-pair upper bound.

## 1. Statement and the failed congruence

Let $N=2x$ be even. Use distinct primes $a,b\asymp B=x^u$ with $(ab,N)=1$, and $A=N(b-a)$. Set $P=x^p$, $PM\asymp x$, $Q=x^{d-t}$, $T=x^t$. Use dyads $(Y,2Y]$, allowing bounded proportional changes. Take integers $n\asymp P$, $m\asymp M$, $q\asymp Q$ with $a\mid q$, and primes $s\asymp T$. Require $(qs,bA)=1$. Define
\[
 D_{a,b}=\sum_{q,s,n,m}\gamma_q\lambda_s\alpha_n\beta_m
       \left(1_{qs\mid bnm-A}-s^{-1}1_{q\mid bnm-A}\right).              \tag{1}
\]
The four arrays are independent, bounded by one, with $P^-(n)\ge x^{.02}$ on the first sequence. Fixed divisor powers are harmless by scaling. The identity $bv-A=a(N-br)$ for $v=N-ar$ explains why the denominator is present. In (1) the first form $v$ has been opened as $nm$, while the second form carries a divisor test.

| Case | $u$ | $p$ | $d$ | $t$ |
|---|---|---|---|---|
| fixed | $[.149,.150]$ | $[.4299,.4301]$ | $[.50010,.50030]$ | $[.080,.0802]$ |
| narrow grouped | $[u_0,.063]$ | $1/3\pm .00001$ | $[.500002,.500010]$ | $[.16670,.16671]$ |
| wide grouped | $[u_0,.059]$ | $1/3\pm .0005$ | $[.50005,.50030]$ | $[.168,.1682]$ |

For some fixed $\delta>0$ the fixed case gives $|D_{a,b}|\ll (x/a)x^{-\delta}$ with all four arrays allowed to depend on the pair. In the grouped cases take $u_0>0$ fixed. Then
\[
                 \sum_{a,b}|D_{a,b}|\ll xB x^{-\delta},                 \tag{2}
\]
where $\delta$ may depend on $u_0$. For each $b$ the array $\lambda_s$ is common to the $a$'s and supported on $(s,N)=1$. The other arrays may vary with the pair. Here $s>2B$ eventually, so the $s$ exclusions are independent of $a$.

After the first square write $n_1-n_2=qf$, with distinct primes $i,s$ in the two copies. Put $c=b n_1s$. The old choice $X=Af\overline{n_2 i}\bmod c$ gave only
\[
 n_2(A+qiX)\equiv A n_1\pmod{b q n_1s}.
\]
The right side need not be divisible by $b$. Thus division of the numerator by $b n_1$ was unjustified. For $N=26,a=5,b=7,q=55,i=19,s=23,n_1=1,n_2=166$ one has $f=-3$, $X=17$ and $A+qiX=17817\equiv2\bmod7$. The corrected $X=86$ gives the representative $12846$. For comparable primes $n_1=311,n_2=421$ and the same other data, the old numerator has remainder $933$ modulo $7\cdot311$. The repaired $X=24824$ gives the representative $11916$. These are counterexamples to the algebraic rule.

## 2. First square and exclusions

Put $F=4P/Q$, $H_0=QT^2/M$, $H=H_0 x^{o(1)}$ with the truncation of [moving dispersion (7)](moving-dispersion.md). In all boxes
\[
 0<f_*=p-d+t<.011<.02,\quad h_*=p+d+t-1>0,\quad
 1-p-d>0,\quad H=o(T)
\]
with fixed power margins. Inserting $(n,s)=1$ into (1) costs $O(x^{1+o(1)}/(aT))$ by counting the second term over $s\mid n$ in progressions of $m$. Cauchy over $(q,m)$ costs $O(QM/a)$ in the square. Extend the nonnegative square by fixed smooth majorants on $q,m$, supported in $(1/2,5/2)$ on their normalized scales, retaining $a\mid q$ and $(q,bA)=1$. The target for the extended square is
\[
                              X_1=MP^2/(aQ).
\]
The common $q$ condition forces $n_1,n_2,m$ to be units there, with $n_1\equiv n_2\bmod q$. For each $n,m,q$ the absolute inner sum over $s$ is bounded by $1_{q\mid bnm-A}x^{o(1)}$ by counting divisors of $|bnm-A|$, a nonzero integer since $b\nmid A$. The equal-$n$ contribution is therefore $\ll PMx^{o(1)}/a$, of relative size $x^{-f_*+o(1)}$.

On the other terms $0<|f|\le F$ and $(n_1,n_2)=1$ since a shared prime would divide $f$ and exceed $F$. **Discard $b\mid f$ here.** For fixed $q$ such pairs number $O(P^2/(bQ))$ by the nonzero difference condition. For each pair count $O(M/Q)$ values of $m$ in the common progression, charging the divisor bound twice for the two inner sums. This costs $O(X_1 x^{o(1)}/b)$. This works even when $b<F$. There is no need to exclude $b\mid n_1$ or $b\mid n_2$.

At $i=s$ the double incidence would force $s\mid f$, impossible. The three other terms cost $O(M/(QT))$ per pair and $q$ after summing $s$, hence $O(X_1/T)$. For $i\ne s$, Poisson in $m$ has zero terms in the proportions $1,-1,-1,1$ in units $M\widehat U(0)/(qis)$, by $\gcd(qi,qs)=q$. Here $U$ is the smooth weight and $\widehat U(y)=\int U(t)\mathrm e(-yt)\,dt$ with $\mathrm e(t)=\exp(2\pi i t)$. The single-incidence and $q$-only nonzero modes decay by any power since $M/(QT)$ grows by a power.

## 3. Correct first phase

Take an integer $l$ inverse to $s\bmod b$ and set
\[
 L_0=n_1s l,\qquad z=n_2-L_0,\qquad c=b n_1s,\qquad
                X=Af\,\overline{zi}\pmod c .                            \tag{3}
\]
Indeed $z\equiv n_2\bmod n_1s$ is a unit there, while $z\equiv n_2-n_1=-qf\bmod b$ is a unit by the deletion. Also $(i,c)=1$. Multiplying the inverse congruence by $q$ gives
\[
 z(A+qiX)\equiv A n_1(1-s l)\pmod{b q n_1s}.
\]
The right side is divisible by $b n_1$ and $z$ is a unit modulo $b n_1$. Thus $\mu=(A+qiX)/(b n_1)$ is integral even when $b\mid n_1$. It solves $bn_1\mu\equiv A\bmod qi$ directly. Since $z\equiv n_2\bmod n_1s$, one also has $n_2(A+qiX)\equiv A n_1\bmod q n_1s$, giving $bn_2\mu\equiv A\bmod qs$. The phase at frequency $h$ is exactly
\[
 \mathrm e_{qis}(h\mu)
     =\mathrm e_c(Ahf\,\overline{zi})\,
        \mathrm e\left(\frac{Ah}{bqis n_1}\right),\qquad
                     \mathrm e_j(y)=\mathrm e(y/j).                      \tag{4}
\]
Changing the lift $l$ preserves (4).

Factor $M/(QT^2)$ out of Poisson. The last phase in (4) is retained. Fourier-separate the smooth amplitude in $q/Q,n_1/P,i/T,s/T,h/H_0$, including $a/B,b/B$ in the grouped case. The phase depends on the last two through $A/(bMP)=(N/(MP))(1-(a/B)/(b/B))$. This has bounded derivatives on the compact support. The Schwartz factor from $U$ absorbs each power of $|h|/H_0$, so the Fourier $L^1$ cost is bounded. At a fixed Fourier parameter the common part in $i,h$ is an array $\xi(h,i)$ of modulus at most one. The sharp range $0<|h|\le H$ stays inside. All restrictions on $q$ are outer.

For fixed slopes the second Cauchy count over $n_1,n_2,f,s$ is at most $P^2T x^{o(1)}/a$ by $a\mid n_1-n_2\ne0$ and divisor counting. The target for the last square is $Z_*=P^2T^3/a$. In (2) use the first Cauchy over pairs too, putting their phases into $\gamma_q$. Its cost is $O(BQM)$ and the target replacing $X_1$ is $BMP^2/Q$. Then use the second Cauchy over pairs as well, with count $\ll BP^2T x^{o(1)}$. This gives $Z_*=BP^2T^3$. For each normalization the factor $M/(QT^2)$ times the square root of the count times $Z_*$ under the same root gives the preceding target up to subpowers.

## 4. Second square and Poisson

Before expansion the inner sum is
\[
       \sum_{\substack{i\asymp T\ {\rm prime}\\(i,bAsn_1)=1}}
          \sum_{0<|h|\le H}\xi(h,i)\,\mathrm e_c(Ahf\overline{zi}).
\]
For fixed slopes take $j=a$. Retain $(n_1,a)=1$ and $n_2\equiv n_1\bmod a$. In the grouped proof take $j=1$, **keep $b$ fixed** and extend $g=b-a$ to arbitrary integers $0<|g|\le 2B$. Here $A=Ng$, all distinguished primes exceed $2B$, and the exclusion on $i$ reduces to $(i,Ns n_1)=1$. These enlargements are made on a nonnegative square. In both cases allow all $0<|f|\le F$ independently, extend $n_1,n_2$ with smooth majorants $\Psi_1,\Psi_2$ at scale $P$, and keep $(z,c)=1$. This last condition encodes exactly $(n_2,n_1s)=1$ and $(n_2-n_1,b)=1$. All original rows pass it. The original relation $q=(n_1-n_2)/f$ has now disappeared.

For two copies of the inner sum use $r_0=ii'$ and $\Delta=hi'-h'i$. At $\Delta=0$ necessarily $i=i',h=h'$ by $2H<T$, so the relative costs are $FH/T$ for fixed and $BFH/T$ for grouped slopes. When $i=i'$ and $\Delta\ne0$ cancel $i$ and reset $r_0=i,\Delta=h-h'$. The phase is $\mathrm e_c(Af\Delta\overline{r_0 z})$.

At each unit residue $v=z\bmod c$, Poisson in $n_2$ uses the residue $v+L_0\bmod c$ and $n_1\bmod j$. Its Fourier character at $k$ is
\[
 \mathrm e_c(k\bar j v)
 \mathrm e_b(k\overline{js})
 \mathrm e_j(k\overline{bs})
       =\mathrm e_c(k\bar j v)\,\mathrm e_{jb}(k\bar s).
\]
The convention at $j=1$ is a trivial character. Substituting $v=jv'$ gives the full sum
\[
 \frac{P}{jc}\sum_{k\in\mathbb Z}
   \widehat\Psi_2\!\left(\frac{kP}{jc}\right)
   \mathrm e_{jb}(k\bar s)\, S(A f\Delta\overline{j r_0},k;c),
 \qquad (c,j r_0)=1.                                                    \tag{5}
\]
Here $S(m,n;c)=\sum_{v\bmod c}^*\mathrm e_c(m\bar v+nv)$. The missing factor in the old fixed-slope formula was $\mathrm e_b(k\overline{as})$. For grouped slopes the full twist is $\mathrm e_b(k\bar s)$. Replacing $b n_1$ by a free integer before this Poisson step would lose the shift $L_0$ in $z$. After Poisson the twist still depends on $b$, and a sum over prime divisors $b\mid c/s$ would be a weight depending jointly on $c,k$. The old grouped argument cannot use (M) on that weight.

Write $C=BPT$. For fixed $b,s$, sum the moduli $c$ divisible by $bs$ in (5) with $\Psi_1(c/(bsP))$. The transformed $k$ length is $K_0=jBT$ up to subpowers. Both Poisson tails are negligible by the threshold construction in [moving dispersion §§4,6](moving-dispersion.md), since the number of outer indices is polynomial. For $k=0$ and $m_0=A f\Delta\ne0$, the gcd sum over $n_1$ is at most $O(bsP\,\tau(|m_0|))$. With prefactor $P/(jC)$ and counts of $f,h,h',i,i',s$, the relative cost is at most $x^{o(1)}FH^2/P$ for fixed and $x^{o(1)}BFH^2/P$ for grouped slopes. Both save a power.

## 5. Corrected spectral budget

Use (M) on the two signs after splitting $k$ and the first index by sign. For fixed slopes its data are
\[
 r_{\rm sp}=a r_0,\quad u_{\rm sp}=bs,\quad
 A_{\rm sp}=|A|,\quad V\asymp|f\Delta|,\quad J=1.
\]
For the grouped case, for **each $b$** take
\[
 r_{\rm sp}=r_0,\quad u_{\rm sp}=bs,\quad
 A_{\rm sp}=N,\quad V\asymp|g f\Delta|,\quad J=B .
\]
The levels $D=r_{\rm sp}u_{\rm sp}$ are squarefree and coprime to the corresponding multiplier. For fixed $r_0,s$ the twist is in the $k$ array. The remaining smooth weight is $(C/c)\Psi_1(c/(bsP))\widehat\Psi_2(kP/(jc))$, with bounded proportional derivatives by Schwartz decay. A smooth factor equal to one on the chosen first dyad suffices there.

The first lengths $V$ are bounded up to constants by $V_0=JFHT$ for distinct primes or $V_1=JFH$ after cancellation for repeated primes. Before subpower truncation the ratio $C^2r_{\rm sp}/(A_{\rm sp}V_iK_0)$ is comparable to $B/|b-a|$ in the fixed case and to one for grouping. This verifies the Bessel condition. For each fixed $b$ the squared norms of the first arrays summed over $r_0,s$ are bounded up to subpowers by
\[
         T^3\min(JFH^2,V),\qquad T^2H^2\min(JFH,V),
\]
respectively. Indeed $f$ and, where applicable, $g$ are signed divisors of the first index. For each of the at most two orders of distinct primes, $\Delta$ determines $h,h'$ by reduction modulo those primes. For repeated primes their difference costs at most $O(H)$ choices.

Sum (M) over $r_0,s$ by Cauchy and in the grouped case sum the resulting bounds over $O(B)$ choices of $b$. Multiply by $P/(jC)$ and divide by $Z_*$. Before the spectral factors the **squared ratios** on $|k|\asymp K$ are bounded by

| Case | Distinct primes | Repeated prime |
|---|---|---|
| Fixed | $aT^2 K\min(FH^2,V)/P^2$ | $a K H^2\min(FH,V)/(P^2T)$ |
| Grouped | $T^2 K\min(BFH^2,V)/P^2$ | $K H^2\min(BFH,V)/(P^2T)$ |

For example the distinct grouped numerator before division and squaring costs at most $B(P/C) C T\sqrt K\, T^3\sqrt{\min(BFH^2,V)}$ up to subpowers. Thus the $B^2$ denominator of the old grouped line is lost.

Take $\sigma=0$ for fixed, $\sigma=1$ for grouped and $\theta=7/32$ after squaring. The two exponents at $K_0,V_i$ are
\[
 D_0=p+d+6t-2+(3-\sigma)u,\qquad
 D_1=2p+2d+4t-3+(3-\sigma)u .
\]
The singleton factor adds $U_i=(.5-(3-i)t-(1.5-.5\sigma)u)_+$. The factor $V_iK_0/D$ has exponent $2p+t+\sigma u-1$. The exceptional factor allows an extra $(1-\sigma)\theta u$ for a small $|b-a|$. The dependence on $K$ increases up to $K_0$. For distinct primes take $Y=JFH^2$ and use
\[
 \frac{\min(Y,V)}{Y}\left(1+\frac{VK_0}D\right)(V_0/V)^\theta
      \ll (V_0/Y)^\theta+ V_0K_0/D.
\]
The two terms are maximized at $Y$ and $V_0$ respectively. For repeated primes use $Y=V_1$. Consequently the two upper exponents are
\[
 \begin{split}
 &D_0+U_0+(1-\sigma)\theta u+\max\{\theta(1-p-d),2p+t+\sigma u-1\},\\
 &D_1+U_1+(1-\sigma)\theta u+(2p+t+\sigma u-1)_+ .                  \tag{6}
 \end{split}
\]
The determinant-zero exponent is $2p+t+\sigma u-1$. Taking separate worst endpoints gives the following exact upper bounds.

| Case | Minimum $f_*$ | Determinant zero | Distinct squared | Repeated squared |
|---|---:|---:|---:|---:|
| Fixed | $6/625$ | $-149/2500$ | $-2151/40000$ | $-17527/80000$ |
| Narrow grouped | $1/75000$ | $-31081/300000$ | $-47119/12000000$ | $-28039/75000$ |
| Wide grouped | $1/1875$ | $-1577/15000$ | $-4051/1920000$ | $-2827/7500$ |

The first-square errors and all spectral terms thus save fixed powers. Taking the two Cauchy square roots leaves the assertions of §1. At $u=.1663$ in the earlier narrow box, already $D_0> .165$ at $p=1/3,d=.500002,t=.16670$. At $u=.150$ in the wide box, $D_0>.14$ at $p=1/3,d=.50005,t=.168$. The former grouped conclusions are unsupported by these estimates.

## 6. Checks and outstanding obligations

Run [the integer checks](pair-dispersion-crt.py) from the v3 directory using the local command below. The script uses only the standard library and has SHA-256 b02c201d52d0ff3ebcb6d2cb93c68e632accea8fe768bfabd95b274fea57bb7f.

~~~powershell
py -3 -X utf8 -B round2/pair-dispersion-crt.py
~~~

I obtained exit code zero. The script reproduces both failures and checks (4) against direct CRT in 24,871 admissible cases, including 3,562 with $b\mid n_1$ and 4,756 with $is\mid q$. Another 11,802 cases verify the required exclusion $b\mid f$. The second phase is checked after clearing denominators at 94,656 fixed and 115,968 grouped inputs, including negative $k$ and repeated primes. The table uses rational arithmetic. These finite checks supplement the derivations.

For genuine first primes the $q$-only term still admits the maximal Bombieri–Vinogradov argument in [the earlier §5](pair-dispersion.md), independent of the failed phase. One must still control the full first-prime decomposition and the dual primality restriction. Even a triple of exponents $(.31,.32,.37)$ at $u\ge.149,d\ge.5$ fails the direct budgets. Indeed $t>d-p$ and $p+d<1$ leave those three singletons, and $D_0>7d-5p-2+3u\ge.097$ for the fixed estimate. In the grouped calculation the two smaller singletons give $D_0>7d-5p-2+2u\ge.198$, and the last violates the determinant bound by at least $.019$. This is a limit of the displayed method only. The actual row weights and their extra congruences are separate from (1).
