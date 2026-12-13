# R4: real E₂ pair bounds, fixed differences, and the least costly square

**Scope.** Here q is the actual smaller prime; h is prime, \(qh+2\) is tested for actual primality. No model substitution in the claimed upper bounds. This compares methods, **not** the true unknown correlation with its asymptotic prediction. Use \(a=7/40,\ L=\log X,\ S=\mathfrak S_2,\ M_0=X/L\). Put
\[
 {\cal H}_q=\{h\ge q:h\ {\rm prime},\ X<qh\le2X\},\quad
 H_q=|{\cal H}_q|,\quad A_q=\sum_{h\in{\cal H}_q}\Lambda(qh+2),\quad
 u=\log q/L .
\]
The ordered factorial moment divided by row lengths is \(\sum_q A_q^2/H_q+o(M_0)\), for \(X^a<q\le\sqrt{2X}\) prime, omitting empty rows. Indeed the weighted diagonal is \(O(\sqrt X L^2)\). This is the E₂ part **using its own denominator**; combining it with a separately estimated E₃ costs at most the sum of the two second moments by \((x+y)^2/(a+b)\le x^2/a+y^2/b\).

## 1. Strict saving without the new projection

Set \(b(u)=\min(1-u,(2+3u)/5)\). On any fixed interior band \(J\subset[a,1/2)\), the elementary interpolation yields
\[
 \limsup_{X\to\infty}\frac{1}{S^2M_0}\sum_{u\in J}\frac{A_q^2}{H_q}
       \le\int_J\frac{8}{b(u)}\frac{du}{u(1-u)}. \tag{1}
\]
This is strictly below the independent product-BV square \(16\int_J du/(u(1-u))\) on every positive-width band. It is not stronger than the subsequent weighted improvements of the [repository route](../repository/adaptive-double-hit.md) on their common range.

Here are details.

* The mass \(\sum_{u\in J}H_q\sim M_0\int_Jdu/(u(1-u))\) follows from PNT and the prime harmonic sum. On uncut rows \(q\le\sqrt X\), \(Y=X/q,\ H_q\asymp Y/L\) uniformly. A prime-h upper linear sieve on \(qh+2\), at \(D=Y^{.49},z=\sqrt D\), gives \(A_q\ll H_q\) uniformly. Use [Wu (2.1), Lemma 3.1](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/72EAECCAFD5999EB571250462322EF91/S144678871800023Xa.pdf/on-values-taken-by-the-largest-prime-factor-of-shifted-primes.pdf#page=3) with odd primes other than q, density \(1/(p-1)\); omitting q changes the product by \(1+O(1/q)\). Proper powers have per-row weight \(O(L^3(1+\sqrt X/q))\) since \(p^j=qh+2\) gives at most j residue classes mod q. On clipped rows \(\sqrt X<q\le\sqrt{2X}\) the same argument works if the h interval has length \(\ge Y/L^5\) (use maximal BV with surplus saving). Their total mass is \(O(X/L^2)\); shorter rows have total second moment \(\ll L^2\sum_q O(Y/L^5+1)=o(M_0)\). Hence the clipped edge can be omitted. Shifting the lower endpoint by one to handle equality is harmless.
* For any subset of the q's, [ordinary product BV and the linear upper sieve](../../round01/repository/two-shell.md) yield \(\sum_{q\ {\rm selected}}A_q\le 4S\sum_{\rm selected}H_q+o(M_0)\), uniformly in the selection. The large prime h pays the short characters, and the elementary large-sieve norms require only bounded q coefficients; the [lead's arbitrary-sign check](../../round03/lead/true-row-moment.md) applies. Use fixed separated product cells and include the entire boundary layer at negligible cost. Passing from prime counts to \(A_q\) uses \(L+O(1)\) on prime outputs and the negligible proper-power total. Selecting exactly \(A_q>4S H_q\) shows \(\sum(A_q-4S H_q)_+=o(M_0)\). The previous uniform cap therefore gives \(\sum A_q^2/H_q\le 4S\sum A_q+o(M_0)\).
* Without selection on q, [R2 two-factor estimate](../../round02/literature/pascadi-two-factor.md) uses q as the SW coordinate, so the first moment coefficient can be \(2/\inf_J b\) on J. Partition into finitely many subbands and let their mesh tend to zero after taking the limsup to prove (1). The endpoint \(u=1/2\) is treated by the uniform cap and a band shrinking in the second limit. On the full band the integral is \(22.19214\ldots\), versus \(16\log(33/7)=24.80955\ldots\): use antiderivatives \(20\log u-8\log(1-u)-12\log(2+3u)\) below \(3/8\) and \(8(\log(u/(1-u))+1/(1-u))\) above.

By the separate [projection argument](r4-sw-projection.md), if accepted, the *selected* first moment also allows \(2/\inf_J b\) for \(J\subset[1/3,1/2)\), giving \(4/b^2\) in place of \(8/b\) there by the identical positive-part argument. This is a transfer of an improved first moment, not a new direct double-hit distribution theorem.

## 2. Why a coupled square over two independent prime rows does not itself save

For a fixed q take the local measure on reduced h residues at the odd primes \(p\ne q\). The condition \(p\mid qh+2\) has probability \(g(p)=1/(p-1)\). For a finite divisor-closed set of squarefree indices d, form the positive definite Gram matrix \(G_{d,e}=g([d,e])\); the divisibility indicators are linearly independent on the product measure since both outcomes have positive mass at every prime. In the square-weight majorant the minimum expected cost over vectors \(v\) with \(v_1=1\) is \(1/(G^{-1})_{1,1}\) by Cauchy. On a rectangular support for two copies, **even an arbitrary nonseparable coefficient matrix** with top coefficient 1 has minimum cost \(1/((G\otimes G)^{-1})_{(1,1),(1,1)}=1/(G^{-1})_{1,1}^2\). The tensor of the one-row minimizers attains it. Restricting to a smaller support cannot improve it. This is a main-term obstruction for the stated divisor-square information; it is not a lower bound on the genuine pair count. A fixed extra modulus for the difference can be separated exactly first: conditioning on the two residues modulo it leaves the other local variables independent. Summing the allowed residue pairs restores the square of the single survival mass.

## 3. Direct fixed differences over integer h: a factor-six main-term loss

Consider \(q\le\sqrt X,\ Y=X/q\). Group ordered pairs by \(k=h'-h\ne0,\ |k|<Y\). In the interval of length \(Y-|k|\) count the simultaneous primality of
\[
 h,\quad h+k,\quad qh+2,\quad q(h+k)+2 .
\]
For each prime p let \(B_p\) be the forbidden residue set for the two unshifted forms; its size is 2 except at 2 and q, where it is 1. Put \(\nu_p(k)=|B_p\cup(B_p-k)|\) and
\[
 S_4(q,k)=\prod_p\frac{1-\nu_p(k)/p}{(1-1/p)^4},
 \qquad S(q)=\prod_p\frac{1-|B_p|/p}{(1-1/p)^2}
          = S\frac{q-1}{q-2}.
\]
If a factor vanishes no pair is possible, since the forms exceed every such p. Then, uniformly in our q,
\[
 Y^{-2}\sum_{0<|k|<Y}(Y-|k|)S_4(q,k)=S(q)^2+o(1). \tag{2}
\]
Indeed truncate at \(P=.01L\). For \(p>P\), except divisors of \(2qk(qk-2)(qk+2)\), the factor is \(1+O(p^{-2})\); the exceptional product is \(1+o(1)\) uniformly by \(\sum_{p>P,p\mid b}1/p\le\log|b|/(P\log P)\) and \(0<|b|\ll X^5\) for that discriminant. The truncated product has period \(\prod_{p\le P}p<X^{.02}\) by PNT, and supremum \(O((\log P)^4)\). Triangular averaging differs from its period average by \(o(1)\), including removal of \(k=0\), since \(Y\ge\sqrt X\). CRT and \(\sum_{k\bmod p}(p-\nu_p(k))=(p-|B_p|)^2\) give precisely the truncated square. This proves (2); local obstructions such as odd k do not yield a standalone saving.

For precision, the classical Selberg square on squarefree divisors through radius \(R=Y^{1/2}/L^{30}\) on each admissible k has optimal local cost \(G_k(R)^{-1}\) where
\[
 G_k(R)=\sum_{d\le R}\mu^2(d)\prod_{p\mid d}\frac{\nu_p(k)}{p-\nu_p(k)}
      =(1+o(1))\frac{\log^4 R}{24S_4(q,k)}.
\]
The diagonalization is as in [R3 section 6](../../round03/sieve/r3-kernel.md), now with \(g(p)=\nu_p(k)/p\). To check uniformity, factor the Dirichlet series of these coefficients as \(\zeta(1+s)^4\sum_v a_v v^{-s}\). At p the latter factor is
\((1+\nu_p(k)p^{-s}/(p-\nu_p(k)))(1-p^{-1-s})^4\).
The nonconstant absolute coefficient sum is \(O(p^{-2})\) at generic p and \(O(1/p)\) at primes dividing the discriminant. The product and its absolute logarithmic first moment thus give \(\sum_v|a_v|(1+\log v)\ll(\log L)^{O(1)}\): below L use Mertens, above L use the logarithm of the discriminant. Similarly \(S_4(q,k)^{\pm1}\ll(\log L)^{O(1)}\) for admissible k. Convolve with \(\sum_{d\le R}\tau_4(d)/d=\log^4 R/24+O((1+\log R)^3)\) (four harmonic sums), and use \(\sum_v a_v=1/S_4(q,k)\); truncation and translation cost \(O(L^3(\log L)^{O(1)})\). This proves the formula uniformly, also at \(R=\sqrt Y\).

The optimizing sieve coefficients satisfy \(|\lambda_d|\le\prod_{p\mid d}(1-g(p))^{-1}\le5^{\omega(d)}\) by inversion. Counting each forbidden joint class to unit accuracy costs \(O((\sum_{d\le R}20^{\omega(d)})^2)\ll R^2 L^{38}\) per difference. Thus after summing k the complete standard upper main term, including a negligible remainder, is
\[
 (384+o(1))S(q)^2 Y^2/\log^4 Y,
\]
since \(24\cdot2^4=384\). Even varying each radius up to \(\sqrt Y\) cannot lower this **main-term** constant within this square family by monotonicity of \(G_k\). For comparison, sieving \(h,qh+2\) directly in one integer variable gives one-row constant \(2!\,2^2=8\) by the same argument with dimension 2; squaring gives 64, six times smaller. The prime-h BV route improves on that again. All these counts concern prime pairs; proper powers in the moment conversion were addressed in section 1. The calculation isolates the loss of the fixed-difference re-sieve, not a universal impossibility for methods using signed inter-difference cancellation.
