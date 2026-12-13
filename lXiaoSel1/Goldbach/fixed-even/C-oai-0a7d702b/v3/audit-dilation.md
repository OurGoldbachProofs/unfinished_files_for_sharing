# Independent paper audit of the fixed dilation filter

12 December 2026. Reviewer ratios. I did not author the multiplier or [the fixed-filter paper](dilation-filter.md) by /root. I **am the author of [small-box.md](ratios/small-box.md)**. Its independent review belongs to another reviewer. This audit checks the fixed-filter extension, including the normalization with which it consumes that calculation. My separate varying-filter candidate is outside this review.

The SHA-256 of the file reviewed is 63B4E436009A27E0CFF2837AFF34E359DFAD160CC37AEECD59EE12B7BAF5DAF8, matching audit-07.json. The underlying C1 version 2 and small-box hashes at review are 3D1C3FCEF81977EB51B099AF5A26BF8EB1B33BE972818CC6BF053DD8078C85C2 and 98EBC79605429C264BF9AE5E407DD435FA45656A7D5ADE802B4558B488DA62AF.

**Verdict.** The fixed-filter implication passes at paper level, given the stated primitive Dirichlet GRH input and the two-derivative calculation. I found no gap in (1)–(5) or the two sufficient conditions. No estimate of (P) or (C) is obtained. The review gives no Lean, submission or priority verdict.

## 1. Multiplier and exchanges, lines 7–29

The branch with positive square root on the real interval works throughout the disk because $\Re(1-w)>0$. For each fixed derivative order, the apparent powers of $|1-w|^{-1}$ are dominated by $\exp(-|1-w|^{-1/2}/\sqrt2)$. This proves boundary smoothness including all derivatives at the exceptional point. Taking radial limits in the coefficient formula and integrating by parts on the circle gives the stated superpolynomial coefficient decay, including an absolutely summable majorant independent of $B,N$. No analytic continuation across $w=1$ is being assumed.

On $\Re z\ge0$ the integral formula $1-2^{-z}=z\int_0^{\log2}e^{-tz}dt$ proves the required inequality. At periodic preimages of $w=1$ the multiplier vanishes by continuity. At $z=0$ interpret the displayed bound by its limit. These points cause no contour crossing since every contour in §3 has strictly positive real part in $z$.

Changing variables separately gives the transform factor $2^j2^{-j(s+t)}=2^{-jz}$. Tonelli applies to the series of absolute Mellin integrals since $W\ge0$ and $\Re z\ge0$ throughout the stated strip. For the additive convolution, the substitution $x=2^ju$ cancels the outside $2^j$, giving $F(2^jr)$ without a leftover Jacobian. The $F$ terms are bounded by $\|W\|_\infty\int W$, uniformly in $r$. Boundedness of $H$ at the joint origin is unnecessary. For contour use it is legitimate to work throughout with partial sums before taking limits.

## 2. Upper sieve and model, lines 31–52

The source statements match the consumer. Uniform pairs has the constant and common starting scale before the even target. Prime pairs counts first coordinates, hence ordered representations, and the sieve factor is $X/\varphi(X)$. Taking the scale equal to the target works for every $X=kN$ in the sum. This was a source read only.

For an independent paper check of the upper bound, let $X$ be even and large, $Z=X^{1/12}$. Sieve $m(X-m)$ for $1\le m<X$. For squarefree $d$ the number of forbidden residues is multiplicative, $\nu(p)=1$ at $p\mid X$ and $2$ elsewhere. Thus $g(p)=\nu(p)/p<1$ including at two, and the count for $d$ is $(X-1)g(d)+O(\nu(d))$. Put $h(p)=g(p)/(1-g(p))$, extend multiplicatively on squarefree numbers, and $G=\sum_{d\le Z}^{\rm sf}h(d)$. Choose the unique squarefree weights supported through $Z$ by
$$
 \sum_{\substack{d\le Z\\l\mid d}}^{\rm sf}\lambda_d g(d)=\mu(l)h(l)/G\qquad(l\le Z,\ l\text{ squarefree}).
$$
Inversion gives $\lambda_1=1$ and $|\lambda_d|\le h(d)/g(d)\le d$ since $(1-g(p))^{-1}\le p$. Squaring the divisor sum majorizes the sifted indicator. Its main quadratic form is $1/G$, by
$g([d,e])=g(d)g(e)\sum_{l\mid(d,e)}1/h(l)$. The total remainder is $O((\sum_{d\le Z}^{\rm sf}|\lambda_d|\nu(d))^2)=O(Z^6)$.

For a sufficiently large fixed $K$ let $Y=Z^{1/K}$. Under the weights $h(d)$ on squarefree products of primes through $Y$, the normalized expectation of $\log d$ is $\sum_{p\le Y}g(p)\log p\ll \log Y$ by Chebyshev and partial summation. At least half the mass is therefore at $d\le Z$. Consequently
$$
 G\ge\tfrac12\prod_{p\le Y}(1-g(p))^{-1}
 \ge \tfrac12\frac{\varphi(X)}X \prod_{p\le Y}(1-1/p)^{-2}
 \gg \frac{\varphi(X)}X\log^2 X,
$$
using the harmonic sum up to $Y$. At most $2Z$ prime pairs have a small prime coordinate missed by the sieve. This proves $r_2(X)\ll X^2/(\varphi(X)\log^2 X)$ with an absolute constant. Weighting by $\log^2 X$ and adding $O(\sqrt X\log^3 X)$ for proper powers gives the claimed $\Lambda$ bound.

The weight bounds needed in (3) are uniform for large $B$. In particular $a\to1/2$ puts $u\ge1$ strictly inside the integration-by-parts range $\log(u/a)\ge1/2$. At least one argument in (3) is that large, so the $B$ loss on the other cancels. The arithmetic normalization of the sieve bound is
$$
 \frac{\varphi(N)}{N^2}\frac{(kN)^2}{\varphi(kN)}
 = k\frac{(kN)/\varphi(kN)}{N/\varphi(N)}
 \le k\frac{k}{\varphi(k)}.
$$
This gives an absolutely summable majorant after (3) since $k/\varphi(k)\ll\log\log(3k)$ for large $k$. On $(j,k)=(0,1)$ the higher-power allowance is $O_B(N^{-1/2}L^3)$. Taking absolute values only for the discarded terms is valid even though $p_j$ changes sign. Deleting nonunits creates no problem for an upper bound by the full nonnegative convolution.

For the deterministic estimate the extra local ratios for $p\mid k,\ p\nmid N$ are $(p-1)/(p-2)$. Dividing these by $p/(p-1)$ gives factors $1+1/(p(p-2))$ with bounded product over odd primes. Thus $\mathfrak S(kN)/\mathfrak S(N)\ll k/\varphi(k)$ uniformly. The normalized baseline $(\varphi(N)/N)\mathfrak S(N)$ lies between the positive product $\prod_{p>2}(1-1/(p-1)^2)$ and one. The nonleading terms of $P_N$ contribute $O(1)$ in absolute value by integration over length $k$ in (3). C1's $F(1)\gg B$ then gives $P_N\ge c_1 B$, reducing $c_1$ once if necessary. Both $c_1$ and the arithmetic contamination constant $C_1$ can be fixed before choosing $B$.

## 3. Normalization and termwise passage, lines 54–69

Set $X_j=N/2^j$. The exact character expression for a single dilation is
$$
 \frac1N\sum_{\chi\bmod N}\chi(-1)
 \left|X_j^{-1/2}\sum_m\Lambda(m)\chi(m)W(m/X_j)\right|^2.
$$
Indeed $\varphi(N)/(NX_j)=2^j\varphi(N)/N^2$. There is no factor two from symmetrization here. The two height integrals have product $X_j^z=N^z2^{-jz}$ and the conjugate becomes the character $\bar\chi$ at an independent height. Since $U,D$ use $2/N$, the prefactor $1/(2(2\pi)^2)$ in the projection is correct. The reflected factor $q^{-z}$ in $D$ is unchanged. The external multiplier depends only on the denominator variables $s,t$, hence the two numerator derivatives in the parity relation do not differentiate it. The first-derivative correction is multiplied by the identical factor $A_J(z)/2$. In particular [GWX (3.3)–(3.4)](https://arxiv.org/html/2611.18825v1#S3.SS1) uses $q^{z}$ in the determinant before extracting $d$.

For $X_j\ge1$ the geometric prime-power sum at each bad prime is bounded absolutely by the power bounds at zero and infinity, yielding $O_B(L/\sqrt{X_j})$ after normalization. For $X_j<1$, $W(m/X_j)\ll_B X_j^{2.04}m^{-2.04}$ gives the stated stronger decay. The retained primitive nonprincipal terms are $O_B(L\ell)$ since $X_j^\eta\le e$. For $X_j\ge\sqrt N$ replacing a product is therefore $O_B(N^{-1/4}L^2\ell)$ after character normalization. For the rest the bound $O_B(L^2\ell^2)$ times the coefficient tail is $o_B(1)$. For the single principal character, the pole at one gives $\sqrt{X_j}$, with error $O_B(L\ell)$ for $X_j\ge1$ including omitted factors. Dividing its square by $N$ gives main term $2^{-j}$ with error $O_B(N^{-1/2}L\ell+N^{-1}L^2\ell^2)$. For $X_j<1$ the main and actual terms are $O_B(1/N)$. Thus the principal term for partial sums is $A_J(1)+o_B(1)$ uniformly in $J$.

For the model, $\widetilde F(1)=(\int W)^2=1$. Scaling gives $\widetilde F(z)A_J(z)$ and the subtracted conductor-one residue is precisely $A_J(1)$, with opposite sign. The common bound $\sum|p_j|$ for $A_J$ holds all along the $z$ shift from $2\eta$ to $1.02$ and back to $1/4$, as well as along the first-derivative correction shifts in $s,t$. The original convolution $F$ has rapid Mellin decay there by the power bounds and logarithmic derivatives of $W$. Thus the contour moves require no regularity of $A$ in a left half-plane. The upper sieve majorant in §2 controls the arithmetic limit. On the contour side the same bounds as in the two-point calculation times $\sum|p_j|$ are integrable and independent of $J$. These facts justify the exchanges and the uniform $o_B(1)$ in (4). No unsupplied ratios bound is used.

## 4. Full omitted band and sufficient conditions, lines 71–99

Since $2/L=o(\ell^{-2})$, every point of the omitted band satisfies $|z|\le2\beta/\ell^2$ eventually, including its endpoints. The constant is $c_0/\sqrt{2\beta}=1/\sqrt{4\beta\log 2}>18$ for $\beta=10^{-3}$. Hence $|A(z)|\le eL^{-18}$ uniformly there. One must estimate the combined derivative through its exact identity before separating the two unknown errors. The unit-interval zero bound gives $O_B(L^2)$ per logarithmic derivative on the box. The normalized product then costs $O_B(L^4)$, and the explicit terms $O_B(L^2\ell^{O(1)})$. Stirling gives the one-derivative coefficient at most $O_B(L(1+T)^C e^{\pi T}(1+\eta^{-1}))$ including the conductor logarithm, with $e^{\pi T}=O_B(\ell^\pi)$. Multiplying by the derivative bound and using the character counts costs at most $O_B(L^4\ell^{O(1)})$. The area is at most $4T^2$, $|N^z|=e^2$, and the weight transforms are bounded. The omitted integral is consequently $O_B(L^{-14}\ell^{O(1)})=o_B(1)$. This verifies removal of the stated whole band, with no claim of a fixed-width deletion.

Away from the deleted band the same multiplier bound also gives $\sup |A(z)|/|z|<\infty$ uniformly near zero. The ordinary gamma growth at opposite heights is integrable against the two fixed double-exponential transforms. Thus the norm in (C) controls the integral by a finite $C_{B,M}\epsilon_{B,M}$ independent of $N$. Its possible large dependence on $B,M$ matters. Taking the prescribed small constant proves (P). Combining (P), (2) and (5) yields
$$
 C_2 B^2\frac{\varphi(N)L^2}{N^2}r_2(N)\ \ge\ c_1B/2-C_1+o_B(1).
$$
The choice $c_1B>4(C_1+1)$ leaves a fixed positive margin. This establishes the conditional implication only. In particular, neither the positive model nor GRH has established the needed pointwise control of the actual aggregated errors.
