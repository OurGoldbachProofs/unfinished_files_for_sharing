# R4 addendum: remove the low-end exception by combining both shells

**Paper candidate.** This strengthens [adaptive-double-hit.md](adaptive-double-hit.md) for the **joint** $E_2\cup E_3$ population; it is not a sharper claim for $E_2$ alone.

Let $a=7/40$, $X^a<q\le\sqrt X$ prime and $X/q<h\le 2X/q$. Set $Z=(2X)^{1/3}$. Then
$$
1_{\mathcal H_q}(h)=1_{P^-(h)>Z}
+\sum_{\substack{rs=h,\ r,s\ {\rm prime}\\q\le r\le s,\ r\le Z}}1 .\tag{6}
$$
The first part has at most two factors since $h<Z^3$. For $q\le Z$ all its factors exceed $q$; for $q>Z$, $h<Z^2$ forces $h$ prime, and $h>X/q\ge q$. Conversely, a prime $h$ here exceeds $Z$; every admissible composite slope not in the first part has its unique ordered pair represented on the right. Equality at $Z$ belongs to the second part. The labels do not overlap and include repeated factors correctly.

Now repeat the proof of (3) in [§§2–5](adaptive-double-hit.md), but take levels
$$
1/2<\theta<\min(3/5,1-u_1),\qquad
0<\beta<\min(1/20,1-u_1-\theta),
$$
and $\delta,\eta$ as there, no longer using the margin to $(1+u_0)/2$. In the first part of (6) use the **same** identity (4), now only as a decomposition of roughness at this new $Z$, not as a claim that all such slopes are prime. The free arm is unchanged. At first crossing $r\le\max(Z,X^{2\beta})=Z$, and in the second part of (6) $r\le Z$ already. Thus every SW factor is at scale $X^{2\delta}\le N\le X^{1/3+\delta}$. Only the three-group branch of §3 using Pascadi Prop. 5.2 is required. All other estimates, including reinstating the principal term on the original shell, are unchanged. The earlier two-group branch was needed for the separate assertion about prime slopes.

Accordingly (1), for the joint moment only, holds with
$$
f_*(u)=\max(10/3,2/(1-u)).
$$
In (5) the surcharge is now supported only on $u>2/5$, where the slope can only be prime and the [unsigned high-band bound](../../round02/correlation/high-semiprime-band.md) has $g_2(u)=2/(1-u)$. No three-factor density or low-$q$ transfer is needed in this surcharge. With $y=u/(1-u)$,
$$
\int_{2/5}^{1/2} \Big(\frac2{1-u}-\frac{10}3\Big)\frac2{1-u}\frac{du}{u(1-u)}
=4\int_{2/3}^1(y-2/3)(1+y)\frac{dy}{y}
=\frac{14}{9}-\frac83\log(3/2)<.474316.
$$
The upper constant for the actual joint pair moment, still using the [same BFI rough upper cap](constant-bound.json), is therefore
$$
\limsup\frac{\mathcal F}{S^2M_0}
\le \frac{10}3 U_*+\frac{14}{9}-\frac83\log(3/2)<12.31512.
$$
An exact check uses $U_*<3.5522410602$ from the rational script and $\log(3/2)>2\sum_{j=0}^5(1/5)^{2j+1}/(2j+1)$. This estimate remains far above 3.25. Its point is that combining the two actual shell labels **before** applying a signed row sieve makes the SW range easier, not that a local-model bound evaluates either true moment.
