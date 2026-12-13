# R24 · A lower bound for the actual joint sample with no double correction cost

**Paper deduction, both ends rough on the original integers.** We retain shifted pairs in the original dyad, no extra multiplier. The key is to use **different** tests on the two sides, keeping the first test everywhere nonnegative and using the signed test on its surplus. There is no estimate of a signed-sieve correlation by independent heuristic densities. We use the product-box transfer of [CI §3](../../round20/sieve/CI-folded.md), with its stated distribution inputs and order of limits.

## 1. Results and relation to parity

Put $L=\log X$, $S=2\prod_{p>2}(1-(p-1)^{-2})$, $H=SX/L^2$. For either shift $\nu=\pm2$ let
$$
 [A,B]_\nu=H^{-1}\sum_{X<m\le2X} A(m) B(m+\nu)
$$
and let angle brackets average the two orientations. Let $T_s=1_{P^->X^s}$, $a=.265$, $Y=T_a=P+F+G$, where $P,F,G$ are the actual prime, double and triple portions of Y (number of prime factors counted with multiplicity). Put $I=P+F$, $b=[P,P]$, $Q=\langle P,F\rangle$. We obtain, in each orientation,
$$
 \liminf[Y,Y]_\nu>3.27526,\qquad
 \liminf[I,Y]_\nu>2.95656,\qquad
 \liminf[I,I]_\nu>2.63787.                                                   \tag{1}
$$
Here and below a fixed smooth nonnegative weight of integral one supported in $(1,2)$ is also allowed. The normalization is per **one** orientation, not the sum. In particular
$$
 b+2Q+[F,F]>2.63787
$$
as a limiting lower bound. For example if both equal-parity terms here tend to zero, the mean mixed prime–double hit rate must have liminf at least $1.318935$. This does **not** force any equal-parity term to be positive. It is consistent with [the projection obstruction](../../round23/repository/strict-level.md).

## 2. Two tests and their joint transfer

Use the same small-prime cut $y=X^\eta$, slack and order of limits in both tests as in [CI §§2–3](../../round20/sieve/CI-folded.md). In particular multiply both by the **true** small survival indicator, zeroing them outside that support.

* U is [test A](../../round20/correlation/folded-semiprime.md) with its [fourth change](../../round20/correlation/fourth.md): a positive upper list through .2, prefix comparisons and replacements as there. Its pointwise property is $U\ge T_{.2}\ge Y$. The exact small survival choice preserves that inequality. It has normalized ordinary mean $u_X=(L/X)\sum U$ with limiting upper
$$
 U_*=3.268322>\frac{10}3-.065011441946548 .
$$
* W is test B in the same references and CI. Put
$$
 k=\#\{p\mid m:X^{.154}<p\le X^{.260}\},\quad
 E=T_{.154}(k-2)_+/2,\quad J=T_{.154}(1-k/2)_+.
$$
Then $W+E\ge J\ge Y$, and $w_X$ has limiting upper $W_*=3.09276$. By [e-mass](../../round21/correlation/e-mass.md), the ordinary limiting mass e of E is between $e_0=.03517188172$ and $e_1=.035174825$.

The masses of F,G,Y are $c=\log(147/53)$, $c_3=\int_1^{94/53}\log(t)/(1+t)\,dt$, and $m_0=1+c+c_3$, respectively. These are ordinary PNT product densities, not joint estimates; see [R23 §5](../../round23/correlation/outer-matching.md) with the multiplier set to one for the same simplex calculation (the Hughes input there is not used).

For $A\in\{U,W\}$ tested against any $B\in\{Y,I,G,U,W,E\}$, in either orientation,
$$
                        [A,B]=m_X(A)m_X(B)+\mathrm{err}.                        \tag{2}
$$
Here $m_X$ is the ordinary weighted mean above. Every error tends to zero in the successive sense of CI. To be explicit about extending that lemma: the actual input U, like W, is a bounded combination at fixed small cutoff of ordered prime-product cells with first-prime, order and prefix-sum comparisons, since the true small indicator forces every factor above $X^\eta$. Finitely many sorted prime factors are present at fixed $\eta$; repeated powers or boundary cells are handled as in CI. On the modulus side either test has one decision at each ordered prefix, the R5 positive support or a [R20 fourth §2](../../round20/correlation/fourth.md) replacement with marked exponent t in $(.2,4/15)$, or the single detached mark of CI. In the replacement case the residual slots have total capacity $\min((1-t)/2,1-5t/2)>1/3$ with strict margins on the retained cells; the U slots have no extra upper-bound requirement on a companion beyond the stated cube and square tests. Thus CI's medium product SW axis, or the simultaneous HB3 expansions of at most two long primes and the one/two-free-axis estimates, work unchanged. All retained modulus heights are below $X^{5/8}$ with slack. The recombined large coefficients are of modulus at most one and their absolute harmonic mass is $O(1/\eta)$ in either test. CI's small-presieve approximation on the **tested** side therefore gives the same vanishing error with the other side in genuine rough product boxes, including the input U. This is not an invocation of an AP estimate for arbitrary weights on both moduli.

For precision, one can first use fixed smooth weights and the above iterated limits, and then pass to sharp endpoints by minorizing the **nonnegative** left sides of (1) by smooth cutoffs of integrals tending to one. All comparisons take the same parameters, finite refinements and weight before any of the limits.

## 3. The arithmetic identity

A first lower bound comes from $[U-Y,U-Y]\ge0$, giving
$$
 \liminf[Y,Y]\ \ge\ 2U_*m_0-U_*^2>3.16039 .
$$
Here $u_X\ge m_X(Y)$ and (2) justify replacing the actual ordinary mean by an upper bound. A better bound comes by setting $V=U-Y\ge0$ and using the **other** majorant on its opposite side:
$$
 \begin{split}
 [Y,Y]&=[U,Y]-[V,Y]\\
       &\ge[U,Y]-[V,W]-[U,E]+[Y,E]\\
       &=u_Xm_X(Y)-(u_X-m_X(Y))w_X-u_Xm_X(E)+[Y,E]+\mathrm{err}.
 \end{split}                                                                  \tag{3}
$$
No $[E,E]$ or positive-overlap estimate occurs. No same-argument prescription is made on the prime-only subpopulation. The expression is nonincreasing in $w_X$ since $u_X\ge m_X(Y)$, and nonincreasing in $u_X$ since $w_X+m_X(E)\ge m_X(Y)$. Consequently even ignoring $[Y,E]$ gives a genuine lower $U_*m_0-(U_*-m_0)W_*-U_*e_1>3.24744$.

## 4. A positive part of the opposite E term

For completeness, without paying any E overlap, we prove
$$
 \liminf[Y,E]\ \ge\ e\,\mathcal L,\qquad
 \mathcal L=\frac{10}3\log3-4\log(17/9)-2\log(53/45)>.790827.                   \tag{4}
$$
Use either sign with the **genuine E rows as input**. Each has four to six prime factors, all above $X^{.154}$, hence the least genuine prime is an SW axis in $[.154,.25+o(1)]$. Choose any fixed $\beta$ just below .15. By the [R21 negative placement](../../round21/correlation/negative-placement.md) through $\beta$, at limiting level .6,
$$
             \liminf[E,T_\beta]\ge e\frac{10}3\log\frac{.6-\beta}{\beta}.
$$
This is a lower inequality beyond sieve ratio 4, not equality for the short formula. To reach Y, pay all outputs with a least prime of exponent $v\in(\beta,.265]$. Use this prime in slot 2 and a positive residual Rosser list at limiting level $t(v)=\min((1-v)/2,1-5v/2)$ through a cutoff slightly below $\min(v,t(v)/2)$. As in [R6 §1](../../round06/sieve/r6-parity-axis.md), $2t+v\le1$, $2t+5v\le2$ and $t\ge.3375$ leave the least SW axis in slot 1 and positive remaining capacity in slot 3. The upper residual passes all square tests, and the mark is the largest prime of the selected modulus. With $\beta>1/7$ the limiting ratio is at least 2 and strictly less than 3, so the price per $e\,dv/v$ is $2/t(v)$. No lower restriction on the other factors beyond the upper sieve is imposed. Thus the total price is
$$
 e\left(4\log\frac{1-\beta}{3\beta}
        +2\log\frac{(3/2)\cdot .265}{1-(5/2)\cdot.265}\right).
$$
Sending $\beta\uparrow .15$ **after** the fixed-cutoff estimates gives (4). This step involves a genuine joint count, not an improvement of the already fixed constant $W_*$.

## 5. Reproduction and remaining signs

[cross_lower.py](cross_lower.py) uses rational inequalities from the atanh series for the three logs and [R22 §2](../../round22/lead/combined.md)'s positive-coefficient expansion of the integral in $c_3$. Combining (3)–(4) gives the first bound in (1). For either shift $[Y,G]\le[U,G]$ and $[G,Y]\le[G,U]$, so each costs at most $U_*c_3$. Subtract once for the second bound and twice for the third, retaining $[G,G]\ge0$. This last use does not subtract anything from the upper bounds of R22; it gives a separate lower on the same symmetric joint count.

The result is an actual opposite-end roughness constraint. It leaves open whether the hits can concentrate on **different** parities, precisely the phenomenon of R23.
