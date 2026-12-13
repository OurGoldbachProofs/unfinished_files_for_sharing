# R2 audit: Ratliff's quotient-weighted argument

**Scope.** This is a Working source/application audit. It tests a broadly stated raw moment and the proposed application, not the truth of any conjecture on actual primes. It is not an accusation and not a public review. No Lean run.

Source: Marshall Ratliff, [Zenodo 20287705](https://zenodo.org/records/20287705), v1, 19 May 2026. Both files were read and matched to their published MD5 values. Printed statements checked against PDF and TeX. No separate coefficient certificate is attached to this record.

| File | MD5 | SHA-256 |
|---|---|---|
| paperB_analytic_reductions_v2_8.tex | dd88ae260d2af5ae9307baeff053a330 | c1925a3c7f919bfd914940c1e01201738dd3d8c5cc28c1c4d39a78a94c47a308 |
| paperB_analytic_reductions_v2_8.pdf | fe1c14bd3c2f179940100f10dc0e3e50 | 2ef3af2a8cf69ab2ea895009ef369817426e709888bcca32f14f5ea0c5499112 |

## What is and is not proved in this source

1. Section 2.1, TeX 141–237: SPP, QP2 and QP2BDH are hypotheses. For the actual quotient prime weight $w(r)=\Lambda(r)/\log r$ the proposed main term is
$$M_q=\mathfrak S_2(q)\frac{1_{(q,2)=1}q}{\varphi(q)\log y}\sum_r w(r)\psi(qr/y),\qquad
\mathfrak S_2(q)=2C_2\prod_{\ell\mid q,\ell>2}\frac{(\ell-1)^2}{\ell(\ell-2)}.$$
Lines 240–290 transfer a moment *if supplied* to a first moment and a semiprime-prime bound, not an independent proof. This is distinct from the raw block below. Lines 291–305 explicitly separate §2.2 from the main theorem and distinguish a smooth-weight AP main term from the prime-like one.
2. Section 2.2, 366–458: the signed Type I step concerns $r=dm$ with a smooth $m$ weight and $QD\le y^{1/2-\epsilon}$. The prime quotient itself is not a smooth variable. An unrestricted transfer would need all Type II terms, their local main terms, and control of boundary cells; neither BV on $q$ nor this smooth estimate supplies them.
3. Proposition 2.11 (PDF p. 8), lines 460–542: the coefficients preceding the proposition are described as divisor-bounded, with no Siegel–Walfisz, local balance, or prime-like restriction in this displayed raw block. The quantity given in lines 466–469 and the target in lines 534–536 are
$$E_q^{II}=\sum_{m\sim M,n\sim N}\alpha_m\beta_n\left(\Lambda(qmn+2)-q/\varphi(q)\right)W(qmn/y),\qquad
\sum_{q\sim Q}|E_q^{II}|^2=o(y^2/(Q\log y)).$$
Here the subtracted density depends on $q$ but **not** on the local distribution of $\alpha_m,\beta_n$; it is not the $M_q$ displayed above. The proposition talks of a block as above rather than quantifying all possible sequences in a separate theorem. Under the literal broad interpretation the displayed target fails, as follows.
4. Proposition 2.12 (PDF p. 9), 552–570 explicitly assumes the Type I results and Proposition 2.11. For $\theta\le1/3-\eta$ and $M\le N$ the inequality $QM\le (Qy)^{1/2}\le y^{2/3-\eta/2}$ is correct. The size calculation alone does not remove the missing coefficient theorem.

## A direct test of the raw target

Take $y=2^{5j}$, $Q=2^j$, $M=N=2^{2j}$, so $QMN=y$, $QM=y^{3/5}<y^{2/3-\epsilon}$ for any fixed $0<\epsilon<1/15$. Here $\theta=.2$ lies in $[.156,1/3-.1]$ and $M\le N$ holds with equality. Let $W$ be smooth compactly supported in $(0,\infty)$ and identically one on $[1,8]$ (or use shorter subintervals where one chosen nonnegative cutoff is positive). On the two dyadic ranges let $\alpha_m=1_{m\equiv1\bmod30}$, $\beta_n=1_{n\equiv1\bmod30}$. These are 1-bounded. Restrict the outer sum to primes $q\in(Q,2Q]$, $q\equiv13\bmod30$. The normalized $\Lambda(q)/\log q$ would also equal one here.

On every selected tuple, $qmn+2\equiv15\bmod30$ has two distinct prime divisors 3 and 5. Its von Mangoldt weight is exactly zero, including prime powers. Therefore
$$|E_q^{II}|=\frac{q}{\varphi(q)}(M/30+O(1))(N/30+O(1))\gg MN.$$
The PNT in the fixed reduced class 13 mod 30 gives $\gg Q/\log Q$ such primes. Their squares alone contribute $\gg Q(MN)^2/\log Q\asymp y^2/(Q\log y)$, contradicting little-oh. A dyadic normalizer $W$ supported nearer $[1,2]$ works as well by restricting $m,n,q$ to fixed shorter subintervals where the product is internal to its positive region; all summands on the selected supports have the same sign.

This disproves only an estimate for the stated broad coefficient class. It **does not** disprove the prime-weight claim, the corrected $M_q$ hypothesis, or the companion conditional criterion. If Proposition 2.11 is read more narrowly as a statement only about nonsingular off-diagonal blocks produced by a particular identity, the required reduction of the full raw moment to those blocks remains an additional obligation.

## What a repair must supply

Excluding the biased coefficients by requiring actual primitive prime factors or a uniform local Siegel–Walfisz condition removes this example; it does not prove the estimate. For instance in $ab=qmn+2$, summing over $a,b$ leaves the factor $\beta_{(ab-2)/(qm)}$ on the congruence. Lines 483–525 do not explain its separation or why two general Vaughan coefficient sequences have effective frequency lengths $qm/B$ and $qm/A$. Parseval controls an entire transform, not its concentration on those truncated ranges. The usual Weil estimate also carries a common-divisor factor for singular frequencies; a separate treatment is needed unless coprimality is established. A proof for true prime factors must retain the correct local normalization, resolve these issues and justify the recombined main term. A fixed local correction by itself gives no control of the long shifted convolution.

## Exact triple factors

Lines 651–703 are explicit hypotheses. The later three-piece sector is only $66/107<u+v\le5/8$, with ordered prime exponents $u\le v\le1-u-v$. Lines 1110–1138 replace a second prime by a sieve majorant without exhibiting all the required quotient-prime coefficients in a valid convolution estimate. Counting divisibility $p_1p_2\mid p-2$ does not count the primality of $(p-2)/(p_1p_2)$. For $u>1/4$ the proposed special level $\theta(u)=(2-3u)/2$ and support $2u\le\theta(u)$ indeed require $u\le2/7$ before epsilon losses. But [Pascadi Thm 5.4](https://arxiv.org/html/2505.00653v2#S5.SS2) controls specific signed sieve weights on moduli $d=bc$ with $c\mid P(p_r)$, not arbitrary prime-product quotient weights. This passage lacks an applicable weight identity for our unweighted full shell. The upper bad wedge at $u>2/7$ gives factor 4 by convolution BV, consistent with [our independent calculation](../../round01/repository/two-shell.md), not an improvement. The paper's $1.086$ concerns an allowable factor in a *different*, weighted residual program with cutoff $39/500$, not a measured bound on our $E_2\cup E_3$ at $39/250$.

**Disposition:** do not admit a sub-third asymptotic or the claimed special-factor constants from this source for the present consumer. A separate compatible transfer is developed in [pascadi-upper.md](pascadi-upper.md).
