RIGOROUS_PARTIAL_RESULT

# Independent audit of common primes in high rows

12 December 2026. Reviewer model_review. Author slopes. The SHA-256 of [common-prime.md](slopes/common-prime.md) is 12719AF32818A7716D2F78237723F62537939CEF1E0CCE2D0AACDFD9703FCD74, matching audit-08.json. Paper review only.

**PASS for the stated necessary conditions.** One class and one set of slopes work for every fixed order, with the threshold in $N$ allowed to depend on the order. At growing order the proof guarantees existence and an absolute count only. No contradiction with the absence of a representation follows. Section 4 gives a separate stress test with prime inputs and substitute outputs.

## 1. From a full miss to the same residue class

I used the [split-weight proof, §§4–5](../../C-complete-split.zh.md) and [its independent review](../../C-split-review.zh.md). The split paper and its certificate match the hashes stated in that review. At the lower endpoint $t=.016$, inserting $g=.75t+.000513$ in $4-t-1.33356(3-g)$ gives $.00000683628$. The slope in $t$ is positive. This leaves a fixed margin before choosing the mesh. The actual argument can be repeated with the fixed $\sigma=10^{-5}$ because both summands remain comparable to $N$ and the miss is over the full range.

In a fixed interior box use [the slope calculation](../../C-whole-review.zh.md), with weight $D(k)/(k(1-\log k/L))$. The last prime remains largest after replacing $\log(N-p)$ by $L$, up to a boundary loss $o(1)$. A fixed positive excess of the weighted average and the uniform two-form upper sieve force fixed positive weight above (3). The weights are $\asymp_a1/k$ there. This yields $h_0\gg K/L$ after splitting into $O_\eta(L)$ intervals. The mere existence of polynomially many high slopes would not suffice.

The chosen prime interval contains all the used $q$ before removing divisors of $N$. It guarantees $N-kq\ge(\sigma-\eta(1-\sigma))N>0$. Removing $O(L)$ primes per row is negligible. Since $k<(1+\eta)K$, $\log(N/k)\le\log Q$ and $M\le(1+o(1))Q/\log Q$, the constant in (4) is at least $1.3335333288/1.000001-o(1)>1.3335$.

For each rough $k$, every $p\le w$ outside $N$ forbids exactly one of $p-1$ unit classes, and a divisor of $N$ forbids none. Thus $\sum_b h_b=h_0\varphi(W)/D_W$. The [Siegel–Walfisz estimate](https://scholar.harvard.edu/files/pspark/files/bv.pdf#page=2) is uniform here because $W=\exp(O(w))=L^{o(1)}$ and $Q\ge N^a$. It gives $\sum_b\mu_b=1+o(1)$. The identity $\sum_b\mu_bT_b=LE/(SMh_0)$ is exact. The small classes in line 85 have aggregate weight $\le D_W/(\log w)^2=o(1)$ and bounded ratios by the one-row sieve below. This proves (6). If $C_a$ caps individual normalized rows, the retained fraction is at least $(1.33345-1.3334)/(C_a-1.3334)$. Neither choice uses $r$.

## 2. Normalization and uniform upper bound for fixed order

Write $s_p$ for the local factor of $S$. At $p\mid N$ it is $p/(p-1)$, including 2. At other primes it is $p(p-2)/(p-1)^2$. For $p\le w$ the factor of $SD_W$ is therefore always $p/(p-1)$. For $p>w$, $p\nmid N$, conditioning on a unit $q$ leaves passing probability $1-\nu_p/(p-1)$. Dividing by $(1-1/p)^r s_p^r$ gives (2). Primes dividing $N$ impose no more restrictions. Thus $G_1=D(k)$ and no additional $D(k_i)$ belongs outside $G_r$.

For $q=b+Wz$ the sieve has zero excluded classes at $p\le w$, and $\omega_p=1$ or $1+\nu_p$ otherwise. In the Selberg denominator the fraction retained at $d\le R_1$ is the probability that the independent product with inclusion probabilities $g(p)$ is at most $R_1$. Its expected logarithm is at most $(\log R_1)/20+O_r(1)$, so more than half is retained. The bound $|\lambda_d|\le 2^{\omega(d)}$ follows from the diagonal inverse formula. The CRT remainder is $\le R_1^{2+o(1)}$. Inserting $(1-1/p)^{r+1}$ over **all** $p\le Y_1$ produces the multiplier
$$
\frac{W}{\varphi(W)}(SD_W)^rG_r\, (1+o_{a,r}(1)).
$$
The first factor comes from the prime input. The omitted tail has log size $O_r((1+L)/Y_1)$ by separating divisors of the nonzero discriminant product in line 76. Each factor of $G_r$ is at least $1-O_r(p^{-2})$ eventually, so the power-saving remainder is absorbed uniformly. With $\log Y_1\gg_{a,r}L$ this proves (5). None of these estimates is uniform when $r$ approaches $L/\log L$.

## 3. Selected tuples and growing order

For fixed $r$ the small-divisor collision probability at $1<d\le L^8$ is $\ll_{a,c}(\log w)^2/\varphi(d)$. Indeed all slopes are units modulo $d$. Fixing all but the largest prime factor gives a last prime at scale $\gg N^a$ in one unit class. The reciprocal sum over the fixed products is bounded by a finite sum of powers of $\sum_{N^a<p\le N}1/p$. Hence even a selected subset has the stated cap. For $d>L^8$, excluding equality gives at most $2K/d$ neighbors per slope. The two errors in the expansion of $\mathbb E F^{\binom r2}$ are consequently $O_{a,c,r}((\log w)^2/w+L^{-3}(\log w)^2)$. Hölder and the uniform lower bound $G_r\ge1-O_r(1/w)$ imply (7), with no distribution assumption on the selected slopes.

The repeated-slot loss in the normalized mean is $\le\binom r2/(h d_*^r)=o(1)$ for fixed $r$. The tuple cap (5) and (7) make the exceptional tuples contribute $o(1)$ even to the first moment. On the rest the strict gap $1.3334^r-\tau^r$ forces a positive fraction above (1). For $r=\lfloor\gamma L/\log L\rfloor$, convexity of $(d-r)_+^r$ instead gives a mean at least $M_b(T_+d_*-r/h)^r$. Since $r/h=o(1/L)$ and $T_+d_*\gg1/L$, the log of this lower bound is at least $(a-\gamma-o(1))L$. This supplies one tuple. Growing-order tuples can have a vanishing local factor, so the fixed-order exceptional-set proof cannot be substituted here.

## 4. Reviewer stress test for elementary set and multilinear bounds

Even the prime input, the exact map $x=N-kq$, the indicated roughness and the fixed-order local products allow large clusters if the output prime indicator is replaced by the [global rough model](model/global.md). The following selection augments its construction, with $\nu=2$. It makes no claim about every previously chosen realization.

At its selected $N$ take $K=N^{1/3}$ and all primes $K\le k<(1+\eta)K$ outside $N$. There are $\asymp K/L$ such slopes. By compatibility some $b$ retains at least a fraction $1/D_W$. Both $k$ and the primes $q\asymp N^{2/3}$ lie on the fresh prime segment. The global row formula with $b=1$ on $[\sigma N,(1-\sigma)N]$, divided by the maximum log product $L\log(N/k)$, gives the individual high-row bound with constant $2(1-2\sigma)-o(1)$ for selected outputs.

Put $z=\exp(L/(\log L)^2)$ and $C_z=\prod_{p\le z}(1-1/p)^{-1}$. For a fixed compatible tuple, the number of $q\in\mathcal Q_b$ with all $x_i=N-k_iq$ free of prime divisors $\le z$ is
$$
(1+o_r(1))M_b
\prod_{\substack{w<p\le z\\p\nmid N}}(1-\nu_p/(p-1))
=(1+o_r(1))M_b(SD_W/C_z)^rG_r.
$$
For the first equality truncate inclusion-exclusion at $J=\lceil C_r'\log L\rceil$. Each squarefree product $d$ has at most $r^J$ reduced progressions modulo $Wd\le W z^J=N^{o(1)}$. The order-$J$ density tail is bounded by $(\sum_{w<p\le z}r/(p-1))^J/J!$. Taking $C_r'$ large followed by sufficiently strong [maximal BV](https://scholar.harvard.edu/files/pspark/files/bv.pdf#page=3) and partial summation pays arbitrary fixed log losses, including the progression multiplicity. Removing $q\mid N$ once is harmless. The second equality uses the same tail estimate as §2.

For surviving $q$, $\lambda(k_iq)=1$ and both partners lie above the fresh prime cutoff. Each output is chosen with probability $2C_z/\log x_i$. Within a column the reflected orbits are distinct since $q(k_i+k_j)=N$ would force $q\mid N$. The expected common count is therefore $(2^r+o_r(1))M_b d_*^rG_r$. Across columns each output has a unique factorization $N-x=kq$ with $k<q$ prime. The dependence graph on columns for this tuple has degree at most $r$ by reflection. Color it with $r+1$ colors. Hoeffding on each independent color gives total deviation at most $M_b^{3/4}$ except with probability $\le 2(r+1)\exp(-2\sqrt{M_b}/(r+1)^2)$. The union over all tuples and classes still succeeds. Include orders up to the stage index in the finite selection, increasing the stage threshold as needed. Thus a single empty-sum sequence realizes this ratio simultaneously for every fixed order. The growing-order conclusion follows from the same convexity argument.

This excludes a contradiction based solely on those set sizes, incidences, residue tests and fixed-order local upper bounds. For example the centered incidence matrix of the selected rows has operator norm at least $(T_+-1)d_*\sqrt{hM_b}$ by the constant vectors. Its elementary Frobenius bound has scale $\sqrt{hM_b d_*}$, larger by order $d_*^{-1/2}$. Any sharper obstruction must use additional information, such as output primality beyond the rough cutoff. The example does not rule out such an arithmetic estimate.

~~~json
{"verdict":"PASS","first_error":null,"critical_errors":[],"gaps":[],"repair_hints":"","covered_scope":"Frozen common-prime.md, using the prior reviewed split input. Fixed and growing orders assessed separately.","residual_risk":"No independent rerun of the earlier numerical certificate. No Lean check, parent proof or priority claim. Section 4 is a separate reviewer deduction awaiting independent review."}
~~~
