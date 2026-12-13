# A signed discrepancy representative avoiding two large prime factors

**Internal reduction, not a theorem about bounded gaps.** We use the hypotheses of [trial37.md](trial37.md), not the hypotheses of a gap preprint. The sequence below can replace $\Lambda$ **only inside the centered discrepancy**, never in the main term. Our estimates do not give the sign of that remaining discrepancy.

## 1. An extension with an arbitrary complementary weight

Let $D_*=.515$ and $\zeta=.056$. In [energy-sharp.md](energy-sharp.md) (3), the restriction $r\ll X^{.03}$ on the auxiliary coefficient may be replaced by **no size restriction except $rb\ll X^{D_*}$, provided $b>X^\zeta$**. All divisor and logarithm bounds on coefficients are unchanged.

Indeed, for $r\le X^\zeta$ use the same proof with $U=X^{.0565}$ and minimum short exponent $.056$ up to vanishing losses. The initial single term is absent since $D>.459$ implies $b\gg X^{.459-.056}$. The short-short exponent with interval splitting is
\[
 2(.0565)+.056+1.5(.53992)+.515-.4999=.99398.
\]
For $r>X^\zeta$ no Möbius decomposition is needed: $r$ and $b$ already form the two arbitrary coefficient sides, each above $X^{.056}$. In either case the first per-modulus exponent from kl1-mobius.md (6) is at most $(.53992+.515+1-.056)/2=.99946$ and the second is still at most $.99990$ for short exponent $v\le.135$. The energy argument for $v\ge.135$ is unchanged. This proves the extension including any order tests used there.

## 2. Exact restricted convolution

Put $L=X^{.485}$, $Y=X^{.235}$, $z=X^\zeta$, $k=18$, and let $\chi$ be a smooth function, zero on $(0,1]$ and one on $[2,\infty)$. For $t\in(X,2X]$, define
\[
 F(t)=\sum_{j=1}^{k}(-1)^{j-1}\binom{k}{j}
 \sum_{\substack{d_1\cdots d_j\,u_1\cdots u_j=t\\
                  d_i\le z\ \text{for all }i\\
                  t/(u_a u_b)>Y\quad(1\le a<b\le j)}}
 \left(\prod_i\mu(d_i)\right)
 \left(\prod_i(1-\chi(u_i/L))\right)\log u_1.                                    \tag{1}
\]
All variables are positive integers, and the pair test is vacuous if $j=1$. On the mixed moduli in energy.md (2) we claim for all fixed $J,C>0$ that
\[
 \sum_Q\tau(Q)^C\max_{(a,Q)=1}|\Delta_Q(\Lambda-F;a)|
       \ll_{w,C,J,\chi} X(\log X)^{-J}.                                          \tag{2}
\]

First omit the $\chi$ and pair restrictions. Then we have exactly $\Lambda$. This follows by expanding
$(\epsilon-\mu_z*\mathbf1)^{*k}*\Lambda$ where $\mu_z=\mu\mathbf1_{d\le z}$. That convolution vanishes through $2X$ since $z^{18}=X^{1.008}>2X$, and $\mathbf1*\Lambda=\log$. This is the elementary high-order Heath–Brown identity.

Next insert the smooth free-factor restrictions by inclusion-exclusion.

1. Fix one selected factor $u$ with weight $\chi(u/L)$, so $m=t/u<2X^{.515}$. If all $d_i$ cutoffs are first dropped, the coefficient of $m$ is $\mu(m)$ when $u=u_1$, by $\mu^{*j}*\mathbf1^{*(j-1)}=\mu$. If $u\ne u_1$ it is $(\mu*\Lambda)(m)=-\mu(m)\log m$. These are paid by energy-sharp.md (3).
2. Restore the omitted cutoffs by partitioning their complement according to the **first** $i$ with $d_i>z$. Then $m=br$, $b=d_i>z$ with weight $\mu(b)$, while $r$ carries the convolution of the remaining variables, retaining exactly the cutoffs $d_\ell\le z$ for $\ell<i$. Its coefficient is bounded by a fixed divisor power times a logarithm. No dependency on $b$ or $u$ remains in that coefficient. This is exactly §1. In particular there is no loss from overlaps of large Möbius arguments.
3. Two selected free variables $u,v>L$ force $m=t/(uv)<2X^{.03}\le Y$. The complementary weight is bounded by a divisor power times a logarithm. Both continuous factors are smooth on their dyadic scales, possibly carrying one logarithm. Thus kl2-hb.md §§2–5 apply, with order tests on the multiplier only. Three selected free factors are impossible since $L^3>2X$.

Finally insert the pair tests in (1). On the remaining support $u_i<2L$. If two different pairs both failed their tests then their products would each exceed $X^{.765}$. Disjoint pairs are impossible. If they share a factor, the product of the three arguments would exceed $X^{2(.765)}/(2L)=X^{1.045}/2>2X$. Thus these failures are disjoint for large $X$. In each failed pair the complementary product $m\le Y$ has an arbitrary divisor-bounded coefficient with at most one logarithm; the two free factors have smooth upper cutoffs. Another direct application of kl2-hb.md proves (2). The test on $m$ is exact: although it is written as $t/(u_a u_b)$, it is simply the product of the remaining integers. No additional sharp restriction on the two smooth variables is being assumed.

## 3. Consequence for the integers, and limitation

Let $P_1(t),P_2(t)$ denote the two largest prime factors counted with multiplicity, padding by $1$. Every surviving term in (1) satisfies
\[
        P_1(t)<2X^{.485},\qquad P_1(t)P_2(t)<2X^{.765}.                           \tag{3}
\]
Indeed each prime is in some argument. If both lie in one argument their product is bounded by that argument. If either is in a Möbius argument the product is $\le 2 X^{.056+.485}$. Otherwise they are in two distinct free arguments whose product is $<t/Y\le2X^{.765}$. All semiprimes and primes therefore disappear from this representative, as do integer triples with a sufficiently small least prime. This is not paradoxical: a signed weight on composite integers may have the same *centered* discrepancy without any equality of counts on primes.

The original test (9) of trial37.md has the same normalized threshold and signs with $\Delta_Q(F;a)$ replacing $\Delta_Q(\Lambda;a)$. The result is an exact contraction of the unresolved support, not a proof that its remaining mass is small. In particular it does not give a new bound on $H_1$. Run **py -3 -B smooth_residual_check.py** for the corners and a coefficientwise regression of the order-18 identity. The earlier energy and two-factor checks are separate.
