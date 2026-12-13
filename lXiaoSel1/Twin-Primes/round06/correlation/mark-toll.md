# R6. Pay only the true excess on multiply marked inputs

Paper calculation for independent review. This **replaces**, not supplements, the debit in [the stacked mark proof](../repository/stacked.md) §§3–4. It is conditional on the earlier sieve transfers and gives no twin-prime lower bound. The point here is to distinguish a second or third *available* mark from an actual expense above the row budget.

## 1. Same test, modified debit

Use the notation and hypotheses of [stacked §1](../repository/stacked.md): $a=.175,\ b=.20,\ c=.25$; rows with least prime r of exponent $v=\log_X r$; mass $w_r=M_r/M_0$ from $E_2\cup E_3$; normalized shifted-prime hits x on that shell and y on all rough inputs with that minimum, with $x\le y,\ x\le f(v)$ and $y\ge\ell(v)$ on low rows $a<v\le b$. Here the latter two bounds are only in aggregate positive part. The row levy j on **distinct** primes of exponent $u\le c$ dividing each hit is the sum of prices $\min(W(v),V(u))$, using $L/(S M_r)$ per prime hit. Then $\sum w_r j_r$ is the total price divided by H. The normalized $\Lambda$ and prime-indicator versions differ by $o(1)$ in the totals as explained there.

Keep (3) of that proof intact, including the endpoint price. Take its step functions W,V at one of the price ceilings P certified below. In particular on low rows $V+W+f+\ell\le K$, on high rows $2V+f\le K$, and $5P\le K$. On each low cell choose **only for the accounting**, not in the sieve, either
$$
 \beta(v)=\max(W(v),\ell(v))\quad\text{(A)},\qquad
 \beta(v)=\ell(v)\quad\text{(B)}.
$$
Every hit pays $V(v)$ on its minimum. A hit in $E_2\cup E_3$ has at most one further mark by $b+2c<1$; an $E_4$ hit has at most two by $b+3c<1$. Every further price is at most W. On $E_4$ only if two more marks have exponents $s\le t\le c$, charge a surcharge
$$
 e_4(v,s,t)=\big(\min(W(v),V(s))+\min(W(v),V(t))-W(v)-\beta(v)\big)_+.
$$
On $E_5$ allow the surcharge $e_5(v)=(3W(v)-\beta(v))_+$. There are no further shells ($6a>1$). Multiplicities in these upper bounds can only overcharge; repeated factors can also be discarded by $\ll X\sum_{n>X^a}n^{-2}=O(X^{1-a})$ inputs. Let $z_4,z_5$ be the row sums of the surcharges in the same units as j. Consequently
$$
 j\le (V+W)y+\beta(y-x)+z_4+z_5 .
$$
Choice A sets $e_4=0$; choice B often pays less even with its $e_4$ term.

Since $K\ge V+W+\beta$ (the certificate checks $3P+\ell\le K$), minimize the right side of
$$
 Ky-x^2-j+z_4+z_5\ \ge\ (K-V-W-\beta)y+\beta x-x^2
$$
first at $y=\max(x,\ell)$, then at $x=0,\ell,f$ by piecewise concavity. The value at f exceeds that at $\ell$ by $(f-\ell)(K-V-W-f-\ell)\ge0$. Comparing the other two gives the lower bound
$$
 \ell(K-\ell)-V\ell-\ell\big(W+(\beta-\ell)_+\big).
$$
The same bounded-slope error argument as in stacked §3 applies. High rows are unmodified. Summing, the term $V\ell$ cancels the endpoint of the **joint** levy lower bound, and $\ell(K-\ell)$ is already counted in [R5](../../round05/lead/adaptive-debit.md). Thus the additional saving from the entire levy is at least
$$
 G_K=I_{\rm low}+I_{\rm high}
 -\int_a^b\ell(v)\big(W(v)+(\beta(v)-\ell(v))_+\big)g(v)\,\frac{dv}{v}
 -C_4-C_5 .
$$

## 2. Paying the actual excess support

In the following formulas C's are upper budgets. Apply the [Pascadi shell upper transfer](../../round02/repository/pascadi-upper.md) on fixed boxes of the ordered prime-exponent simplex. The smallest exponent v is at most .2, in the allowable range. The SW prime axis has no arbitrary prime-dependent coefficient: the upper majorants on boxes are constants, and the boxes may be refined **after** the large-X limit. Ordered disjoint exponents give the usual measure $\prod_{i<k}dv_i/\prod_{i\le k}v_i$, with $v_k=1-\sum_{i<k}v_i$; no second factorial on an ordered region. Thus one may take
$$
 C_4=\frac{10}{3}\int_a^b\frac{dv}{v}
 \int_{v\le s\le t\le c}\frac{e_4(v,s,t)}{st(1-v-s-t)}\,ds\,dt .
$$
The fourth factor has exponent at least $1-b-2c=.30>c$. For $E_5$ the four remaining exponents are each at least v and sum to $1-v$. Their sorted simplex has volume $(1-5v)^3/(3!\,4!)$ by translation, and their product is at least $v^3(1-4v)$ by successively moving excess to the largest factor. Therefore take
$$
 C_5=\frac{10}{3}\int_a^b e_5(v)\frac{(1-5v)^3}{144v^4(1-4v)}\,dv.
$$
The dyadic top changes the exponent sum by $O(1/L)$; the compact positive denominator and measure-zero faces allow the large-X limit. The formulas debit only the extra price, not the entire four- or five-prime population.

## 3. Exact replay

Run **py -3 -B check_mark_toll.py**. Certificate imports the [repository arithmetic](../repository/stacked.py) for the same N=512, D=40N, scale $10^{14}$ grid and levy. For $C_5$ the cell majorant uses the left endpoint of v except inside $1-4v$, where it uses the right endpoint. For $C_4$ cover s,t by bins of 32 cells, allowing the first bin to extend below v. Use bin maxima for V, left endpoints for the v,s,t denominator factors and right endpoints inside the last denominator. Use the full bin square off the diagonal and half of it for a diagonal bin by symmetry. Round all positive costs up, including the decrement from rounding $\ell$ down inside surcharges. For each low v cell use the cheaper of the two **upper** budgets including both surcharges. That choice does not alter W,V or the levy lower certificate.

| K | P | B cells | upper integral | upper $C_4$ | upper $C_5$ | lower $G_K$ |
|---|---|---:|---:|---:|---:|---:|
| 12/5 | .17 | 95 | .01719870058083 | .00015329280178 | .00003686476229 | .01976590902464 |
| 10/3 | .57 | 408 | .06899757356876 | .00763479731200 | .00117765121418 | .09233511966802 |
| 12/5 | .18 | 107 | .01778144299971 | .00017907965546 | .00004390283531 | .01981059320763 |
| 10/3 | .64 | 446 | .07718191042384 | .00842289342380 | .00138121353173 | .09496508204309 |

The last two choices separately improve their respective moment bounds. With the independent pooled-cap reduction $d=.017040237880311631$ from [the folded prefix calculation](whole-prefix-fold.md), the projected upper constants relative to $S^2M_0$ are
$$
 8.04951-.01981059320763-(12/5)d < 7.98881,\qquad
 11.63494-.09496508204309-(10/3)d < 11.48318.
$$
These are the capped and raw moments respectively, still far from 3.25. If a competing pooled-cap estimate is used, **replace d**, and do not add any separate stacked-mark improvement. Neither this modification nor stacking itself estimates cancellation between two genuine shifted-prime outputs.
