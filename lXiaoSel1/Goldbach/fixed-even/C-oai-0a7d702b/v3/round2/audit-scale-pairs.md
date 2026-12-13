# Audit 84. Positive pair statistic at all prime scales

Astra, lean_check, 12 December 2026. The five frozen hashes of audit 84 match. The [reviewed note](scale-pairs.md) has SHA-256 56130c0ef720857c50f359582958a8270e63aa1b4e3d6c35b768b3bb9ef2efec. This is a paper review of the deduction from its stated inputs. I did not run Lean.

**Verdict.** The main term, ordered-pair variance bound, transfer of each signed test, uniform limiting dual norm and final quantifiers pass. No fixed-$J$ small error needs to be summed through a growing number of bands. The upper bound for the positive pair statistic remains open. Section 4 slightly improves the norm constant. Section 5 adds a separate conditional-expectation calculation for bounding pairs on the tail, unnecessary for the lower implication.

## 1. Two upstream tests and their order of limits

Use $N=2x$, $L=\log x$, $\Pi=x/(2L)$ and $a,b,w=a-b$ as in the [ordinary signed window](../scout/ford-window.md). The deterministic model $b_n$ is unrelated to a band parameter $b_j$.

* For $.1663$ take equation (1) of [the ordinary compact argument](ford-compact.md) as checked in [its review](audit-ford-compact.md). The large divisor coefficient is exactly $g$ of the original signed window, including the size cut on pairs. It is bounded by one. The shift is $t(d_+)$. The margin on misses is $.00102$ **before** discretizing the least-prime scale. There is no need for the weaker finite-band margin or for a mixed-cusp estimate.
* For $.14970$ and $.14956$ take (4)–(5) of [the full layer](full-layer.md) with the analytic hypotheses of [audit 81](audit-full-layer.md). The large coefficients are $\mu(h)1_{h\le Y}(1+1_{\Omega(h)=3})$ and $(3/2)\mu(h)1_{h\in\mathcal Q}$, with shifts $t(h)$ and zero. The second coefficient is negative on its support. All membership and size cuts depend on $h$ and the external data. A prime below $z$ does not alter them. These margins are $.00145$ and $.000081$, respectively, conditional on those inputs including the extended (T).

In each case fix sufficiently small $\varepsilon$, $\zeta=\nu-2\varepsilon>1/7$ and the smooth functions once. The deletion loss is $O_{\Phi_i}(\eta)\Pi$ plus vanishing terms at fixed $\eta$, with strict slack to the displayed rounded constants. Consequently each miss forces the corresponding signed sum to be at least $c\Pi$ for **every sufficiently small fixed** $\eta$ and $N$ sufficiently large depending on it. There is no change of smooth functions as $J$ increases. This is the quantifier needed for $\eta=b_{J-1}$.

## 2. Mean and first moments

Write $b=b_j$ within one band, $R=x^{b/2}$ and $I_b=[x^{1-2b},x^{1-b})$. Expanding the unsquared Ramanujan polynomial gives coefficients
\[
 \gamma_d=\frac{\mu(d)d}{G(R)\varphi(d)}
             \sum_{h\le R/d,\ (h,d)=1}\frac{\mu^2(h)}{\varphi(h)} .
\]
For squarefree $d$, adjoining every divisor of $d$ to each admissible $h$ injects the resulting pairs into squarefree integers at most $R$. The factor $d/\varphi(d)$ is the sum of the reciprocal totients of these divisors. Hence $|\gamma_d|\le1$ and $\gamma_1=1$. Orthogonality of the local functions $\ell 1_{\ell\mid r}-1$ gives complete square mean $1/G(R)$. Expanding in the $\gamma_d$ gives interval sum $|I|/G(R)+O(R^2)$ with an absolute constant. The convolution in [the earlier variance review §1](audit-ford-variance.md) gives $G(R)=\log R+O(1)$ for all $R\ge1$, hence $G(R)\gg1+\log R$ since $G(R)\ge1$.

For fixed $b$ the exact switched interval for $r$ at prime $p$ is $I_b\cap(x/(2p),x/p]$. Its length is $x/(2p)$ on $x^b\le p\le x^{2b}/2$, and is zero except possibly on $x^b/2\le p\le x^{2b}$. The two transition strips contribute $O_b(1/L)$ to the reciprocal prime sum, endpoint ties included. The sum of lengths is therefore $(x/2)(\log 2+o_b(1))$. Rounding costs $O(x^{2b}R^2)=O(x^{3b})$. Thus
\[
  \Pi^{-1}\sum_{r\in I_b}W_j(r)m_r=2\log 2/b+o_b(1).
\]
This also checks the factor two from the chosen radius.

For the true first moment expand $W_j$ and set $n=pr$. The modulus is $p[d,e]\le x^{3b}$ and the subinterval is $(x/2,x]\cap p I_b$. There are at most $\tau(m)^3$ representations per modulus $m$. The maximal distribution estimate checked in [the preceding review §3](audit-ford-variance.md) handles these losses by Cauchy, using $3b\le.24945<.34$. This gives an arbitrary-log small difference between the weighted first moments of the true and model weights on each fixed band. For a row with $P^-(r)\ge y=\exp(L^{1/10})$, the model row is $(1+o_b(1))m_r$ uniformly. Its prime variable has scale $X_r>x^b$ and the sieve products in the two alternating brackets are $y^{O(\log L)}=x^{o(1)}$. The reduced-class prime estimate applies with arbitrary logarithmic accuracy. The local correction is the singular series below $y$, with omitted relative error $O(L/y)$.

The model replacement cannot be made on every row pointwise. For $\ell<y$ prime the interval sum conditioned by $\ell\mid r$ has main coefficient at most
\[
 \frac{G(R)-G(R/\ell)}{\ell G(R)^2}
\]
by cancellation of the indices $h,\ell h$ for $(h,\ell)=1,\ h\le R/\ell$. The rounding error is again $O(R^2)$. Sum over $p,\ell$ as above. The total mass $W_jm_r$ on the excluded rows is $O_b(\Pi\log y/L+x^{3b}y)=o_b(\Pi)$. It remains negligible after the factor $O(\log y)$ bounding $b_n$. Therefore the weighted true first moment agrees with $\sum W_jm_r$ up to $o_b(\Pi)$, although a one-sided bound would suffice.

At fixed $b$, $m_r\gg_b x^b/L$ eventually throughout $I_b$. The deleted diagonal is at most $O(L^2)\sum W_j(r)=o_b(\Pi)$. Expanding the square with **ordered** pairs gives equality in (2) up to $o_J(\Pi)$ after summing the fixed first $J$ bands.

For the tail use only the absolute interval mean and the elementary prime upper bound. Uniformly in $b$,
\[
 \sum_{r\in I_b}W_j(r)/r
   \ll (1+bL)/G(R)+x^{3b-1}\ll1.
\]
This follows by partial summation from the lower endpoint of $I_b$. A nonempty row has $X_r\ge2$, so $m_r\ll X_r/(bL)$ there, including the very last nonempty band. The normalized weighted mass of one band is $O(\sqrt b)$ with absolute constant. Hence the tail of $V_N/\Pi$ tends to zero uniformly and the limit is
\[
  2\log2\sum_{j\ge0}\sqrt{b_j}
     =2\log2\,\sqrt{\nu}/(\sqrt2-1).
\]
Rows with $m_r=0$ have no mass. No diagonal estimate at vanishing $b$ was used.

## 3. Passing from the least prime to a whole row

On the compact squarefree support put $n=pr$ with $p=P^-(n)$. Then $p\in(X_r/2,X_r]$ and $P^-(r)>p$. Requiring $P^-(r)>X_r$ instead removes only cases with another prime $p'$ of $r$ between $p$ and $2p$. This is a loss in the signed transfer, not a restriction on the final positive statistic.

For fixed $\eta=b_{J-1}$ apply the two-root estimate [(A) of the compact audit](audit-ford-compact.md#3-the-fractional-sieve-including-true-prime-weights) with all omission factors set to zero at $U=x^{\min(.01,\eta/2)}$. On multiples of $e=1,p,pp'$ with no primes up to $U$, the total $a+b$ mass is $O_J(\Pi/e)$ since $(e/\varphi(e))^2$ is bounded here. In particular $pp'\le2x^{2\zeta}<x^{.34}$ eventually even at the largest floor. The narrower general estimate in that audit suffices. The inner sum of $1/p'$ for $p'\in[p,2p]$ is $O_J(1/L)$, while $\sum_{x^\eta\le p<x^\zeta}1/p=O_J(1)$. This pays for all collisions.

The support $\eta<u<\zeta$ on whole rows introduces or deletes only primes in fixed-ratio neighborhoods of $x^\eta$ and $x^\zeta$. In particular it may add primes **below** $x^\eta$ on a retained lower-edge row. They are still above $x^\eta/2>U$ eventually. The same single-prime estimate gives $o_J(\Pi)$ for both boundary corrections. Bounded multiplicity and divisor counts at fixed $J$ allow these absolute estimates. On retained whole rows each prime gives the unique least prime and preserves squarefreeness. Replacing $t(p)$ by $u$ inside the smooth differences now costs $O_J(1/L)$ pointwise and $o_J(\Pi)$ in mass by the estimate at $e=1$.

The resulting $A(r)$ depends on $r$ and external data only. Its support has $P^-(r)>X_r>R_j$ and hence $W_j(r)=1$. Its row mass $\sum m_r$ is $O_J(\Pi)$ since it is bounded by the fixed prefix of the unweighted band sums. Therefore the uniform model replacement in §2 gives (3). No bound on any of these error constants uniform in $J$ is needed.

## 4. Dual norm and the order of limits

For one branch the pairing of $d$ and $pd$ supplies the factor $1-e^{i\xi u}$. The remaining distinct small primes supply $\prod_{\ell\mid r,\ \ell<z}(1-e^{i\xi t(\ell)})$. The large part contributes at most $2\cdot2^{\omega(r_+)}$ in modulus, even with arbitrary admissible large-part cuts. Thus the squared frequency norm, excluding $\widehat\Phi_i/(2\pi)$ and divided by $\Pi$, is bounded by
\[
 (1+o_J(1))\,4\cdot2^{3/2}\xi^2
     \sum_r\frac1{r\sqrt u}\prod_{\ell\mid r}D_\xi(t(\ell)).
\]
Indeed $m_r/\Pi=(1+o_J(1))/(ru)$ by PNT, $|1-e^{i\xi u}|\le|\xi|u$ and $b_j^{-3/2}\le(2/u)^{3/2}$. The sum is only over retained $r$. It is legitimate to enlarge it **after** this positive majorization.

At fixed $J$, each prime exponent is at least $\eta$, and $k=\omega(r)\ge1$ is bounded. Use ordered lists and divide by $k!$ for squarefree products. The repeated-label diagonals have vanishing harmonic weight. Mertens on $[\eta,1]$ and products of these finite measures give the displayed integrals of the manuscript, since the integrands are bounded for fixed $J,\xi$ and all boundary faces have measure zero. Dropping $t_i>u$ while keeping $t_i\ge\eta$ is an upper bound.

One can save a factor in the manuscript's estimate. On the retained integral insert
\[
             1\le\frac{\sum_i t_i}{1-\nu}.
\]
For each of the $k$ summands the selected factor $t_i$ cancels its denominator. Change variables from $t_i$ to $u=1-\sum_i t_i$ with absolute Jacobian one, bound $D_\xi(t_i)\le4$, and integrate $u^{-1/2}$ from zero to $\nu$. Dropping the other constraints now costs at most
\[
 \frac{8\sqrt\nu}{1-\nu}
       \sum_{k\ge1}\frac{k U_\xi^{k-1}}{k!}
   =\frac{8\sqrt\nu}{1-\nu} e^{U_\xi}.
\]
Thus the manuscript's larger bound with $(1+U_\xi)e^{U_\xi}$ is valid. In its $B$ one may omit the factor $1+U_\xi$ under the square root. The bound $U_\xi\le 1/2+4\log^+|\xi|+4\log(1/\zeta)$ follows by splitting at $1/|\xi|$ on the small-prime range and using $\min(4,\xi^2 t^2)$. Use zero for $\log^+0$.

Apply the norm triangle inequality to the Fourier integrals first. At fixed $J$ the frequency norms have a majorant $O_J(|\xi|)$ by $D_\xi\le4$ and the bounded reciprocal prime mass on $[\eta,1]$. Rapid decay permits passage of the limsup under the integral **for this fixed $J$**. The resulting upper bound $B$ is independent of $J$. This proves (4) without asserting a simultaneous estimate as $\eta$ tends to zero with $x$.

Finally Cauchy uses factors $\sqrt{m_r} A(r)/b_j^{3/4}$ and $b_j^{3/4}\sqrt{W_j(r)}(F_r-m_r)/\sqrt{m_r}$. Their product is correct because $W_j=1$ on the support of $A$. For each sufficiently large fixed $J$, along any unbounded sequence of misses, (2)–(4) give
\[
 \liminf Q_N/\Pi\ \ge\
       2\log 2\sum_{j<J}\sqrt{b_j}+c^2/B^2
\]
by nonnegativity of all omitted pairs. Only the right side now depends on $J$. Taking its supremum proves (1), regardless of the onset of the fixed-$J$ estimates. The three floors correspond to different inputs and possibly different positive increments.

## 5. Supplementary local calculation for a tail upper bound

This section is independent of the preceding proof. It records a way to combine the Ramanujan square and an upper sieve for the two prime forms without an absolute expansion of the first weight's main term. Fix distinct primes $p,q$ and a row interval $I$ in one band, restricted so both reflected forms have size at least $x$. Use the prime set $\mathcal L=\{\ell\le x^{.01}:\ell\nmid Npq\}$. Write $I_\ell$ for the indicator that $(N-pr)(N-qr)$ vanishes modulo $\ell$, and let $\rho_\ell=1$ if $\ell\mid p-q$ and 2 otherwise. All roots are nonzero. Under complete CRT expectation the indicators are independent with means $g_\ell=\rho_\ell/\ell<1$.

Condition on the entire vector of indicators. For $\ell\le R$ write $c_\ell=\ell 1_{\ell\mid r}-1$. In the double Ramanujan expansion, after taking local expectations the absolute sum can be enlarged to all squarefree indices supported below or at $R$. Thus
\[
 {\bf E}(W_j\mid I_\ell,\ \ell\in\mathcal L)
 \le G(R)^{-2}\prod_{\ell\le R}
 \left(1+\frac{2|{\bf E}c_\ell|}{\ell-1}
               +\frac{{\bf E}c_\ell^2}{(\ell-1)^2}\right),
\]
where the inner expectations are conditional. An unconditioned factor is $\ell/(\ell-1)$. At a hit the factor is its square. At a non-hit the probability of zero residue is $1/(\ell-\rho_\ell)$, and the factor divided by $\ell/(\ell-1)$ is
\[
      1+\frac{\rho_\ell(3\ell-4)}{\ell(\ell-1)(\ell-\rho_\ell)}
        =1+O(1/\ell^2).
\]
Mertens therefore gives the uniform majorant
\[
  {\bf E}(W_j\mid I_\ell,\ \ell\in\mathcal L)
   \ll G(R)^{-1}\prod_{\ell\in\mathcal L}
                (\ell/(\ell-1))^{I_\ell}.
\]
Including the hit factors for $\ell>R$ only enlarges it.

Set $Z_\ell=1+g_\ell/(\ell-1)$ and use a second Selberg square of radius $D=x^{.07}$ for the **tilted** probabilities $g'_\ell=g_\ell\ell/((\ell-1)Z_\ell)$. For any nonnegative function of the indicators the preceding product changes their independent law to these probabilities, with factor $\prod Z_\ell$. The expected log divisor under the Selberg Euler weights is $\sum g'_\ell\log\ell\le .021L$ eventually. The finite-radius square therefore has expectation $\ll\prod(1-g'_\ell)$ under the tilted law, by retaining a fixed fraction of the full Euler mass. Multiplication by $\prod Z_\ell$ gives exactly $\prod(1-g_\ell)$ for the product part.

For precision, use $h_\ell=g'_\ell/(1-g'_\ell)$ multiplicatively on squarefree products of the active primes. With $H=\sum_{d\le D}h_d$ take the divisor coefficients
\[
 \lambda_d=\frac{\mu(d)}H\prod_{\ell\mid d}(1+h_\ell)
        \sum_{l\le D/d,\ (l,d)=1}h_l
\]
on that support. They have modulus at most one by the same divisor injection as in §2. Möbius inversion gives $\sum_{d:\,l\mid d}\lambda_d g'_d=\mu(l)h_l/H$ and hence square expectation $1/H$. In passing to the actual interval, the four divisor sums for the two squares cost at most $O(R^2D^2\log^2(2D))$ in rounding since $[d,e]$ on the second square has at most $\tau(d)\tau(e)$ allowed residues and joint congruences only decrease this number. Consequently, for $\kappa_h=h/\varphi(h)$,
\[
 \sum_{r\in I} W_j(r)a_{pr}a_{qr}
  \ll \frac{|I|}{G(R)}\kappa_{|p-q|}
     + O(R^2D^2 L^4).
\]
Indeed the upper sieve product is $\ll L^{-2}(N/\varphi(N))^2\kappa_{|p-q|}$ by comparison with the two ordinary Mertens products, allowing absolute factors at $p,q$. The two prime log weights and $S^{-2}$ absorb the other factors. The rounding term summed even over all $O(x^{4b})$ candidate pairs of a band has power at most $5b+.14\le .55575$ before logs. This local upper bound is only of sieve quality. It gives no main-term constant one for the fixed bands.
