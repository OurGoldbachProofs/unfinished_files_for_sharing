# Audit 92, item 2. One-parameter Jordan rigidity

Independent paper review by route_design, 12 December 2026. I checked the six digests in audit 92 and the seven input digests in batch 50. The exact [reviewed paper](jordan-rigidity.md) has SHA-256 e982348d0d50e0076de09378a7dda1318436654a1416cc2deaf237ca87e07a31. The other assignment in audit 92 is outside this review.

**Verdict.** The implications pass for the stated arithmetic inputs. For every fixed $0<b\le .1663$ the comparison of limits and the equivalence of the two upper criteria hold. Their sufficiency for all sufficiently large even integers uses a positive missed-integer signal inside that interval. The paper supplies it at $b=.1663$ classically and at $b=.14970$ with the extra [full-layer inputs](audit-full-layer.md), including the extended (T). No sufficiency at arbitrary smaller $b$ follows from the comparison alone. Sections 1–4 below check the manuscript. Section 5 is a separate strengthening of the first moment. This is a local paper check with no proof build or new upper bound for the centered pair statistic.

## 1. Scale, centering and the small endpoint

Use $N=2x$, $L=\log x$, $\Pi=x/(2L)$, $a_n=1_{\mathbb P}(N-n)\log(N-n)/S(N)$, $u=\log_x(x/r)$, and retain $m_r>0$. The [arithmetic mass and tail](jordan-tail.md) with [its audit](audit-jordan-tail.md) apply to these precise $a_n$, $m_r$ and $A_s(r)$. At fixed lower exponent $d>0$ the factors in the mass are the Jordan mean $(s+o_s(1))/L$, the row size $(1+o_d(1))x/(2ruL)$ and $|dr|/r=L\,du$. After division by $\Pi$ the density is $s(1-e^{-su})/u$. Its integral from zero through $b$ is $M_s$, with no further factor of two. Empty rows contribute nothing. The endpoint $u=b$ has at most one row of size $\le x^b$ and any of $Q_s,T_s,V_s$ changes by $O(x^b L^2)=o(\Pi)$ if it is omitted.

Write $R_s(d,N)$ for the signed contribution of $0<u\le d$ to $Z_s$. For $d<u\le b$, expansion into ordered distinct pairs gives exactly
\[
 Z_s=E_s(d,N)-\Pi^{-1}\sum_{d<u\le b}\frac{A_s(r)}{m_r}
                  \sum_{p\in\mathcal P_r}a_{pr}^2+R_s(d,N).
\]
The subtracted term is $O(L^2 x^{1-d}/\Pi)=o_d(1)$ since $A_s\le1$ and $a_{pr}\ll L$. With $s_*=\max(1,s)$, monotonicity of each row weight bounds $|R_s|$ by $(Q_{s_*}+2T_{s_*}+V_{s_*})/\Pi$ on that tail alone, hence by $O(s_*^2d)$. This verifies (4) and gives boundedness on the complete interval by taking the tail bound through $b$. In particular the variance on the shortest rows never needs its diagonal controlled.

For either sign let $e_s^\pm(d)$ be the corresponding upper or lower limit of $E_s(d,N)$ on the given sequence. We have
\[
 |e_s^\pm(d)-Z_s^\pm|\ll s_*^2d,\qquad
 Z_s^\pm=\lim_{d\downarrow0} e_s^\pm(d).
\]
Thus both limiting functions are nonnegative and nondecreasing in $s$. They are also nondecreasing in $b$ at fixed $s$ when the same sequence is used. The latter observation matters when transporting the old criterion with endpoint $\zeta<b$.

## 2. Comparisons for both choices of limit

For $f(v)=1-e^{-v}$, concavity gives $f(sv)/f(tv)\le s/t$ if $s\ge t>0$ and $v>0$. On $\omega(r)\le k$ there are at most $k+1$ factors including the one for $u$. For the rest, each ratio at $2s$ versus $s$ is $1+e^{-sv}\ge2e^{-sv/2}$. The sum of $v$ over all factors is $u+\log_x\operatorname{rad}(r)\le1$, including repeated-prime rows. Therefore on $\omega(r)>k$ we may even use $A_s\le 2^{-k-2} e^{s/2} A_{2s}$ for integers $k\ge0$.

Apply the resulting split to the nonnegative terms of $E_s$. The upper limit of the sum is bounded by the sum of upper limits. For the lower limit one uses $\liminf(X+Y)\le\liminf X+\limsup Y$ for bounded sequences, by restriction to a subsequence attaining the lower limit of $X$. Taking $N$ first and $d\downarrow0$ at fixed $k,s,t$ proves both comparisons (5), including the upper sign on $Z_{2s}$ in the second one. If $Z_t^\pm=0$, finiteness of $Z_{2s}^+$ lets $k\to\infty$ for each fixed $s\ge t$. For $s<t$ monotonicity already gives zero. This proves the claimed dichotomy separately for each sign.

## 3. Returning to uncentered pairs

For fixed $s\ge1$ and $0<d<b$ the unrestricted first-moment argument of [the earlier audit §§3 and 5](audit-jordan-signal.md) works on $d<u\le b$. The row-model replacement there needs fixed positive lower exponent only. The product of the slope and the cutoff divisor is at most $x^{b+.25}\le x^{.4163}$, with multiplicity at most $\tau(m)$ per modulus $m$, including $p\mid d'$ for a cutoff divisor $d'$. The oscillatory remainder in units of $\Pi$ is $O(d^{-2}(1+s)^{20}e^{-.20s})$ after the $N$ limit. The short endpoint of $T_s-V_s$ costs $O(s^2d)$ by positivity. Choosing $d=s^{-D-4}$ for each sufficiently large fixed $s$ proves (6) for every fixed $D>0$. No threshold in $N$ uniform over $s$ or $d$ is needed.

The signed difference is exactly
\[
 Y_s-Z_s=2(T_s-V_s)/\Pi+(V_s/\Pi-M_s).
\]
The last term tends to zero for each fixed $s\ge1$. Thus $|Y_s^\pm-Z_s^\pm|\ll_D s^{-D}$, also when the individual $N$ limits fail to exist. Monotonicity of $Z_s^\pm$ gives (1) in the extended reals. On the sequence of all even integers (3) means $Z_1^+\le0$. By nonnegativity and the dichotomy this holds exactly when $\sup_s Z_s^+=0$, equivalently $\liminf_{s\to\infty}Y_s^+\le0$. A lower limit in $N$ here would not rule out a sparse exceptional sequence. Also $M_s=s\int_0^{sb}(1-e^{-v})\,dv/v=s\log s+O_b(s)$, so a bounded additive excess is compatible with relative convergence. None of these calculations evaluates $T_1$ by its proposed main term.

## 4. Signal and dual norm

Fix the admissible $\varepsilon$ and smooth cutoffs first. [Scale pairs §§3–4](scale-pairs.md) and [its review §§1, 3, 4](audit-scale-pairs.md) give the signed complete-row transfer for one sufficiently large fixed $J$ with $\eta=b/2^J$. On any sequence of misses,
\[
 \liminf_N \Pi^{-1}\sum B(r)(F_r-m_r)\ge c,\qquad
 \limsup_N \Pi^{-1}\sum m_r B(r)^2/b_j^{3/2}\le B_*^2,\quad
 b_j=b/2^{j+1}.
\]
Here $c=.00102$ or $.00145$ under the respective assumptions. These use exactly $F_r-m_r$ and $\Pi$ above. The coefficient can vary with $N$. Its support has $\eta<u<b-2\varepsilon$, $r$ squarefree and $P^-(r)>x/r$. Every prime exponent there exceeds $\eta$, so $\omega(r)\le\lfloor1/\eta\rfloor$. Each of the at most two branches has a multiplier at most two in modulus per divisor and a cutoff difference at most one, by the actual cutoffs on nonnegative arguments. Thus the stated $C_\eta=8\cdot2^{\lceil1/\eta\rceil}$ is ample. Put
\[
 h_\eta(s)=(1-e^{-s\eta})^{1+\lceil1/\eta\rceil}.
\]
On this support $A_s\ge h_\eta(s)>0$. For every $d<\eta$ weighted Cauchy gives
\[
 \left(\Pi^{-1}\sum B(F-m)\right)^2
 \le E_s(d,N)\, D_s(N),\qquad
 D_s(N)=\Pi^{-1}\sum_{B\ne0}m_r B(r)^2/A_s(r).
\]
At $s=1$, $D_1\le C_\eta^2 h_\eta(1)^{-2}V_1/\Pi$ by inserting $A_1/A_1$. Since $0<M_1<\infty$, the bound in (2) follows with $c^2h_\eta(1)^2/(C_\eta^2M_1)$ by taking $N$ first, then $d\downarrow0$ at fixed $\eta$. This positive constant is independent of the missed sequence. An infinite set of misses therefore contradicts (3) for a floor with the required signal.

The second dual estimate above gives a stronger direct comparison, valid for **each** fixed $s>0$ on misses,
\[
 \limsup_N D_s(N)\le \frac{(b/2)^{3/2}B_*^2}{h_\eta(s)},\qquad
 Z_s^-\ge \frac{c^2 h_\eta(s)}{(b/2)^{3/2}B_*^2}.
\]
Indeed $b_j\le b/2$ on every band. The dual estimate strips off the band weight in this direction. The fixed cutoff $\eta$ stays unchanged as $s\to\infty$, so $h_\eta(s)\to1$. Applying (1) proves (7). This is independent of the fallback argument. To make that fallback precise, first convert the prior $c'/s$ bound at endpoint $\zeta$ to a centered bound **at $\zeta$** using (6) and the mass limit. Then use the monotonicity in the endpoint from §1 to pass to $b$. Directly increasing the endpoint of the uncentered excess would also change the subtracted main term.

## 5. Additional first-moment estimate

The error in (6) in fact satisfies, for every fixed $0<\gamma<1/2-b$,
\[
 \limsup_{N\to\infty,\ 2\mid N}\frac{|T_s-V_s|}{\Pi}
        \ll_{b,\gamma} e^{-\gamma s}\qquad(s\ge1).
\]
This refinement uses the slope factor in the Fourier remainder. It does not improve the estimate for the centered variance.

Choose $\gamma<c_0<c_1<1/2-b$. On $d<u\le b$ with fixed $d>0$ repeat the earlier first-moment proof with a smooth divisor cutoff $\chi=1$ through $c_0$, zero from $c_1$ on the positive axis. The modulus bound is now $x^{b+c_1}$, still at a fixed power gap below $x^{1/2}$. In the maximal distribution proof the prime-power cost summed over moduli is $O(x^{b+c_1+1/2}L^2)=o(\Pi)$, the model endpoint errors sum to $x^{b+c_1+o(1)}$, and the divisor multiplicity argument is unchanged. Thus the cutoff part is $o_{s,d,b,\gamma}(\Pi)$. The model replacement is also at fixed $s,d$.

For the remainder let $t(j)=\log_x j$, $B=1+|\xi|$ and $D_\ell(B)=\min(2,Bt(\ell))$. At a row $n=pr$ we have $x/r<2p\le p^2$, hence $1-e^{-su}\le 2s t(p)$. If $p\nmid r$, then $D_p(B)\ge t(p)$ since $p\le x$, while if $p\mid r$ no factor is missing. Consequently
\[
 (1-e^{-su})\prod_{\ell\mid r}|1-e^{i\xi t(\ell)}|
 \le 2s\prod_{\ell\mid n}D_\ell(B).
\]
There are at most $\omega(n)$ choices of $p$. Put $k=\#\{\ell\mid n:Bt(\ell)\le1\}$, with prime indices. The others number at most $B$ since $\sum_{\ell\mid n}t(\ell)\le1$. On the $k$ small factors doubling $B$ doubles $D_\ell$, and on all others it only increases it weakly. Thus
\[
 \omega(n)\prod_{\ell\mid n}D_\ell(B)
 \le (B+k)2^{-k}\prod_{\ell\mid n}D_\ell(2B)
 \le (B+1)\prod_{\ell\mid n}D_\ell(2B).
\]
Apply [the absolute frequency bound (A)](audit-jordan-signal.md) over all prime divisors with parameter $2B$ to $a_n+b_n$, where $b_n$ denotes the model. The resulting bound at frequency $\xi$ is $O(s B^{17}\Pi)$ independently of $d$. No division by a possibly vanishing oscillatory product occurs.

Extend $(1-\chi(v))e^{-sv}$ from $[0,1]$ smoothly by zero on the left and a fixed cutoff on the right through $2$. Its Fourier transform is $O_{b,\gamma}((1+s)^{20}e^{-c_0s}B^{-20})$ by twenty integrations by parts and the trivial bound near zero. The remaining frequency integral of $B^{-3}$ converges. After $N\to\infty$ the normalized absolute error is bounded by
\[
 O_{b,\gamma}\big(s(1+s)^{20}e^{-c_0s}\big)+O(s^2d).
\]
Now send $d\downarrow0$ at fixed $s$, and absorb the polynomial using $c_0>\gamma$. This also bounds $|Y_s^\pm-Z_s^\pm|$ by $O_{b,\gamma}(e^{-\gamma s})$ in the same order of limits. It gives no vanishing bound at the fixed parameter $s=1$, no estimate with $s$ growing with $N$, and no conclusion about the parent problem by itself.
